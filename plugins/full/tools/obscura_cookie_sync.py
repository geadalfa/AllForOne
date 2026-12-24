#!/usr/bin/env python3
"""Sync Zen Browser (and optionally Chrome) cookies into an Obscura identity cookie jar.

Zen cookies are read from a copy of cookies.sqlite. Chrome cookies are exported
through a throwaway copy of the profile driven by Chrome's own DevTools
endpoint. That only works for legacy DPAPI (v10) cookie stores: profiles using
App-Bound Encryption (v20) refuse to decrypt in a copied profile and Chrome
drops those rows from the copy. Cookie values are never printed to stdout.
"""
from __future__ import annotations

import argparse
import json
import os
import shutil
import sqlite3
import subprocess
import sys
import tempfile
import time
from pathlib import Path

MAX_NAME_VALUE = 4096
MAX_ATTR = 1024

CDP_SCRIPT = r"""
const [, , wsUrl, outPath] = process.argv;
const ws = new WebSocket(wsUrl);
let nextId = 0;
const pending = new Map();
function send(method, params = {}) {
  return new Promise((resolve, reject) => {
    const id = ++nextId;
    pending.set(id, { resolve, reject });
    ws.send(JSON.stringify({ id, method, params }));
  });
}
ws.addEventListener("message", (ev) => {
  const msg = JSON.parse(ev.data);
  if (msg.id && pending.has(msg.id)) {
    const p = pending.get(msg.id);
    pending.delete(msg.id);
    if (msg.error) p.reject(new Error(JSON.stringify(msg.error)));
    else p.resolve(msg.result);
  }
});
ws.addEventListener("open", async () => {
  try {
    const r = await send("Storage.getCookies");
    const fs = await import("node:fs");
    fs.writeFileSync(outPath, JSON.stringify(r.cookies), "utf8");
    console.log("cookies:" + r.cookies.length);
  } catch (e) {
    console.error("CDP error: " + e.message);
    process.exitCode = 1;
  } finally {
    await Promise.race([
      send("Browser.close").catch(() => {}),
      new Promise((resolve) => setTimeout(resolve, 1500)),
    ]);
    ws.close();
  }
});
ws.addEventListener("error", () => {
  console.error("CDP websocket error");
  process.exit(2);
});
"""


def now_ts() -> int:
    return int(time.time())


def canon_domain(domain: str) -> str:
    return domain.strip().lstrip(".").lower()


def keep_cookie(c: dict) -> bool:
    if not c.get("name") or not c.get("domain"):
        return False
    if len(c["name"]) + len(c.get("value", "")) > MAX_NAME_VALUE:
        return False
    if len(c.get("path", "/")) > MAX_ATTR or len(c["domain"]) > MAX_ATTR:
        return False
    if c.get("same_site") == "None" and not c.get("secure"):
        return False
    expires = c.get("expires")
    if expires is not None and expires > 0 and expires <= now_ts():
        return False
    return True


def normalize(name, value, domain, path, secure, http_only, same_site, expires, host_only):
    return {
        "name": name,
        "value": value or "",
        "domain": canon_domain(domain),
        "path": path or "/",
        "secure": bool(secure),
        "httpOnly": bool(http_only),
        "sameSite": same_site if same_site in ("Strict", "Lax", "None") else "Lax",
        "expires": int(expires) if expires and expires > 0 else None,
        "hostOnly": bool(host_only),
    }


def find_chrome_exe() -> Path | None:
    roots = [
        Path(os.environ.get("ProgramFiles(x86)", r"C:\Program Files (x86)")),
        Path(os.environ.get("ProgramFiles", r"C:\Program Files")),
        Path(os.environ.get("LOCALAPPDATA", "")),
    ]
    for root in roots:
        candidate = root / "Google" / "Chrome" / "Application" / "chrome.exe"
        if candidate.is_file():
            return candidate
    return None


def export_chrome_cookies(user_data: Path, chrome_exe: Path, timeout: int = 45) -> list[dict]:
    cookies_db = user_data / "Default" / "Network" / "Cookies"
    local_state = user_data / "Local State"
    if not cookies_db.is_file() or not local_state.is_file():
        raise FileNotFoundError(f"Chrome profile not found under {user_data}")
    tmp = Path(tempfile.mkdtemp(prefix="obscura-chrome-"))
    copy_root = tmp / "user-data"
    (copy_root / "Default" / "Network").mkdir(parents=True)
    shutil.copy2(local_state, copy_root / "Local State")
    shutil.copy2(cookies_db, copy_root / "Default" / "Network" / "Cookies")
    journal = cookies_db.with_name("Cookies-journal")
    if journal.is_file():
        shutil.copy2(journal, copy_root / "Default" / "Network" / "Cookies-journal")
    script = tmp / "cookies.mjs"
    script.write_text(CDP_SCRIPT, encoding="utf-8")
    out = tmp / "cookies.json"
    proc = subprocess.Popen(
        [
            str(chrome_exe),
            "--headless=new",
            "--disable-gpu",
            "--no-first-run",
            "--no-default-browser-check",
            "--disable-extensions",
            "--remote-debugging-port=0",
            f"--user-data-dir={copy_root}",
            "about:blank",
        ],
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL,
    )
    try:
        port_file = copy_root / "DevToolsActivePort"
        deadline = time.time() + timeout
        lines: list[str] = []
        while time.time() < deadline:
            if port_file.exists():
                lines = [ln.strip() for ln in port_file.read_text(encoding="utf-8").splitlines() if ln.strip()]
                if len(lines) >= 2:
                    break
            time.sleep(0.25)
        if len(lines) < 2:
            raise TimeoutError("Chrome DevTools endpoint did not appear")
        ws_url = f"ws://127.0.0.1:{lines[0]}{lines[1]}"
        subprocess.run(["node", str(script), ws_url, str(out)], check=True, timeout=60)
        return json.loads(out.read_text(encoding="utf-8"))
    finally:
        pattern = str(copy_root).replace("'", "''")
        kill = (
            "Get-CimInstance Win32_Process -Filter \"Name='chrome.exe'\" "
            f"| Where-Object {{ $_.CommandLine -like '*{pattern}*' }} "
            "| ForEach-Object { Stop-Process -Id $_.ProcessId -Force -ErrorAction SilentlyContinue }"
        )
        try:
            subprocess.run(["powershell", "-NoProfile", "-Command", kill], capture_output=True, timeout=30)
        except Exception:
            pass
        shutil.rmtree(tmp, ignore_errors=True)


def export_zen_cookies(profiles_dir: Path) -> list[dict]:
    cookies: list[dict] = []
    dbs = sorted(profiles_dir.glob("*/cookies.sqlite"))
    if not dbs:
        raise FileNotFoundError(f"No Zen cookies.sqlite under {profiles_dir}")
    for db in dbs:
        tmp = Path(tempfile.mkdtemp(prefix="obscura-zen-"))
        try:
            copy = tmp / "cookies.sqlite"
            shutil.copy2(db, copy)
            wal = db.with_name("cookies.sqlite-wal")
            if wal.is_file():
                shutil.copy2(wal, tmp / "cookies.sqlite-wal")
            con = sqlite3.connect(str(copy))
            cur = con.cursor()
            cur.execute(
                "select host, name, value, path, expiry, isSecure, isHttpOnly, sameSite "
                "from moz_cookies where originAttributes = '' and isPartitionedAttributeSet = 0"
            )
            for host, name, value, path, expiry_ms, secure, http_only, same_site in cur.fetchall():
                if not name or value is None:
                    continue
                expires = int(expiry_ms // 1000) if expiry_ms and expiry_ms > 0 else None
                ss = {1: "Lax", 2: "Strict"}.get(same_site, "Lax")
                cookies.append(
                    normalize(name, value, host, path, secure, http_only, ss, expires, not host.startswith("."))
                )
            con.close()
        finally:
            shutil.rmtree(tmp, ignore_errors=True)
    return cookies


def from_cdp(raw: list[dict]) -> list[dict]:
    out = []
    for c in raw:
        if c.get("partitionKey"):
            continue
        same_site = c.get("sameSite") or "Lax"
        out.append(
            normalize(
                c.get("name", ""),
                c.get("value", ""),
                c.get("domain", ""),
                c.get("path", "/"),
                c.get("secure", False),
                c.get("httpOnly", False),
                same_site,
                c.get("expires"),
                not str(c.get("domain", "")).startswith("."),
            )
        )
    return out


def merge(zen: list[dict], chrome: list[dict]) -> list[dict]:
    merged: dict[tuple, dict] = {}
    for source in (zen, chrome):
        for c in source:
            if not keep_cookie(c):
                continue
            key = (c["domain"], c["name"], c["path"])
            prev = merged.get(key)
            if prev is None:
                merged[key] = c
                continue
            prev_exp = prev.get("expires") or 0
            new_exp = c.get("expires") or 0
            if new_exp > prev_exp:
                merged[key] = c
    return list(merged.values())


def summarize(cookies: list[dict]) -> dict:
    hosts: dict[str, int] = {}
    for c in cookies:
        hosts[c["domain"]] = hosts.get(c["domain"], 0) + 1
    targets = ["instagram.com", "youtube.com", "nexusmods.com", "aliyun.com", "alibabacloud.com", "google.com", "github.com"]
    return {
        "total": len(cookies),
        "domains": len(hosts),
        "sessions": sum(1 for c in cookies if not c.get("expires")),
        "targets": {t: sum(n for h, n in hosts.items() if h == t or h.endswith("." + t)) for t in targets},
        "top": sorted(hosts.items(), key=lambda kv: -kv[1])[:12],
    }


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--identity", default=os.environ.get("OBSCURA_IDENTITY") or "default", help="Obscura identity name (default: $OBSCURA_IDENTITY or 'default')")
    ap.add_argument("--chrome-user-data", default=os.path.expandvars(r"%LOCALAPPDATA%\Google\Chrome\User Data"))
    ap.add_argument("--zen-profiles", default=os.path.expandvars(r"%APPDATA%\zen\Profiles"))
    ap.add_argument("--no-zen", action="store_true")
    ap.add_argument("--with-chrome", action="store_true", help="Also export Chrome cookies (legacy v10 stores only; v20 App-Bound returns 0)")
    ap.add_argument("--apply", action="store_true", help="Write the merged jar into the identity storage")
    ap.add_argument("--json", action="store_true")
    args = ap.parse_args()

    zen_raw, chrome_raw = [], []
    if not args.no_zen:
        zen_raw = export_zen_cookies(Path(args.zen_profiles))
    if args.with_chrome:
        exe = find_chrome_exe()
        if exe is None:
            raise SystemExit("Chrome executable not found")
        chrome_raw = from_cdp(export_chrome_cookies(Path(args.chrome_user_data), exe))

    merged = merge(zen_raw, chrome_raw)
    report = {
        "zen_raw": len(zen_raw),
        "chrome_raw": len(chrome_raw),
        "kept": len(merged),
        "zen": summarize(zen_raw),
        "chrome": summarize(chrome_raw),
        "merged": summarize(merged),
    }

    if args.apply:
        identities = Path(os.environ.get("APPDATA", "")) / "obscura" / "identities"
        storage = identities / args.identity / "storage"
        storage.mkdir(parents=True, exist_ok=True)
        jar = storage / "cookies.json"
        if jar.exists():
            backup = storage / f"cookies.json.bak-{time.strftime('%Y%m%d-%H%M%S')}"
            shutil.copy2(jar, backup)
            report["backup"] = str(backup)
        jar.write_text(json.dumps(merged, ensure_ascii=False, indent=1), encoding="utf-8")
        report["written"] = str(jar)

    if args.json:
        print(json.dumps(report, ensure_ascii=False, indent=1))
    else:
        print(f"zen raw={report['zen_raw']} chrome raw={report['chrome_raw']} kept={report['kept']}")
        print("merged targets:", report["merged"]["targets"])
        print("merged top:", report["merged"]["top"])
        if "written" in report:
            print("written:", report["written"])
    return 0


if __name__ == "__main__":
    sys.exit(main())
