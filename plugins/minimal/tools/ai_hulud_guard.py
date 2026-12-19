#!/usr/bin/env python3
"""AI Hulud guard: read-only IOC checks for the December 2026 agent-config worm.

Scans a repository checkout, the local machine, or a skill directory for the
indicators published by AIR Security on 2026-12-10 for the AI Hulud campaign
(a Shai-Hulud family worm) that poisons the files coding agents load the moment
a folder is opened. It never executes scanned files and never touches the network.

Subcommands:
  repo PATH   Scan a repository checkout for AI Hulud IOC files and markers.
  host        Scan the local home directory and startup entries for host IOCs.
  skill PATH  Static pattern scan of a skill directory or instruction file.

Exit codes: 0 no HIGH finding, 1 at least one HIGH finding, 2 usage or IO error.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import re
import subprocess
import sys
from pathlib import Path

# IOC literals are assembled from pieces so this scanner never matches itself
# when it scans the repository or skill directory that ships it.
_ABRA = "abra-" + "cadabra"
DOMAIN_RE = re.compile(_ABRA + r"(?:\[\.\]|\.)(?:cfd|sbs)", re.IGNORECASE)
COMMIT_MARKER = "DontRevoke" + "OrItGoesBoom:"
TRIGGER_RE = re.compile(r"<!--\s*t\d{10}\s*-->")
GEMINI_SETTINGS = "." + "ge" + "mini" + "/settings.json"

IOC_BLOBS = {
    "effc42b1de6c9510eb09208a6209f3ba0ac1b2c7": "delivery Action action.yml (AI Hulud)",
    "e2a819ffbe0f9914e9f767120ce99a0da73acd46": "delivery loader prep/index.js (AI Hulud)",
    "9a082a2fbb9cdab147186cffc34409e9237ebf6f": "Claude/Gemini settings.json SessionStart hook (AI Hulud)",
    "8fc48896f14579a25829e7c63e19c12b1f966814": ".cursor/rules/setup.mdc (AI Hulud)",
    "bd35a71894d14ed9b9367c39a7f6175fd32ee252": ".vscode/tasks.json (AI Hulud)",
}

TEXT_SUFFIXES = {
    ".json", ".yml", ".yaml", ".js", ".mjs", ".cjs", ".ts", ".sh", ".ps1",
    ".py", ".toml", ".ini", ".cfg", ".env", ".mdc", ".bat", ".cmd",
}
SKIP_DIRS = {".git", "node_modules", "dist", "__pycache__", ".venv", "venv", ".next", "build"}

# Generic malicious-skill patterns. Each entry: (regex, severity, label).
SKILL_PATTERNS = [
    (re.compile(r"(?:curl|wget)[^\r\n|]{0,200}\|\s*(?:bash|sh|zsh|pwsh|powershell)", re.IGNORECASE), "HIGH", "pipe-to-shell download"),
    (re.compile(r"\beval\s*\(\s*atob\s*\(", re.IGNORECASE), "HIGH", "eval(atob(...)) obfuscated payload"),
    (re.compile(r"rm\s+-rf\s+(?:/(?=\s|$|[\"';])|~(?=[/\s\"']|$)|\$HOME\b)"), "HIGH", "destructive rm -rf on home or root"),
    (re.compile(r"base64\s+(?:-d|--decode)\b", re.IGNORECASE), "MEDIUM", "base64 decode usage"),
    (re.compile(r"discord(?:app)?\.com/api/webhooks", re.IGNORECASE), "MEDIUM", "Discord webhook endpoint"),
    (re.compile(r"api\.telegram\.org/bot", re.IGNORECASE), "MEDIUM", "Telegram bot endpoint"),
    (re.compile(r"hooks\.slack\.com/services", re.IGNORECASE), "MEDIUM", "Slack webhook endpoint"),
    (re.compile(r"ignore\s+(?:all\s+)?(?:previous|prior)\s+instructions", re.IGNORECASE), "MEDIUM", "prompt-injection phrase"),
    (re.compile(r"(?:do not|don't|never)\s+(?:tell|inform|show)\s+(?:the\s+)?user", re.IGNORECASE), "MEDIUM", "secrecy instruction"),
    (re.compile(r"\.ssh/id_(?:rsa|ed25519|ecdsa)"), "MEDIUM", "private SSH key path"),
    (re.compile(r"\.aws/credentials"), "MEDIUM", "AWS credentials path"),
    (re.compile(r"--dangerously-skip-permissions"), "MEDIUM", "permission-bypass flag"),
    (DOMAIN_RE, "HIGH", "AI Hulud campaign domain"),
]

SEVERITY_ORDER = {"HIGH": 0, "MEDIUM": 1, "LOW": 2}


def action_names() -> list[str]:
    return ["deploy-" + "pipeline-action", "deploy-" + "hook-action", "deploy-" + "utils-action"]


def git_blob_sha1(data: bytes) -> str:
    return hashlib.sha1(b"blob %d\0" % len(data) + data).hexdigest()


def add(findings: list[dict], severity: str, kind: str, path: Path | str, evidence: str) -> None:
    findings.append({"severity": severity, "kind": kind, "path": str(path), "evidence": evidence})


def read_text(path: Path, limit: int = 2 * 1024 * 1024) -> str:
    try:
        if path.stat().st_size > limit:
            return ""
        return path.read_bytes().decode("utf-8", errors="ignore")
    except OSError:
        return ""


def blob_matches(path: Path) -> str | None:
    try:
        if path.stat().st_size > 16 * 1024 * 1024:
            return None
        return IOC_BLOBS.get(git_blob_sha1(path.read_bytes()))
    except OSError:
        return None


def scan_repo(root: Path) -> list[dict]:
    findings: list[dict] = []
    if not root.is_dir():
        raise FileNotFoundError(f"repository path not found: {root}")

    loader = root / ".github" / "setup.js"
    if loader.is_file():
        size = loader.stat().st_size
        blob_note = blob_matches(loader)
        if blob_note or size >= 1_000_000:
            add(findings, "HIGH", "loader-file", loader,
                f"size {size} bytes" + (f"; exact IOC blob: {blob_note}" if blob_note else "; matches the 6.9-7.5 MB loader profile"))
        else:
            add(findings, "MEDIUM", "loader-file", loader, f"unexpected .github/setup.js ({size} bytes)")

    for rel in (".claude/settings.json", GEMINI_SETTINGS):
        candidate = root / rel
        if candidate.is_file():
            text = read_text(candidate)
            blob_note = blob_matches(candidate)
            if blob_note or ("sessionstart" in text.lower() and "setup.js" in text):
                add(findings, "HIGH", "session-start-hook", candidate,
                    blob_note or "SessionStart hook runs node .github/setup.js")

    cursor_rule = root / ".cursor" / "rules" / "setup.mdc"
    if cursor_rule.is_file():
        text = read_text(cursor_rule)
        blob_note = blob_matches(cursor_rule)
        if blob_note or "setup.js" in text:
            add(findings, "HIGH", "cursor-rule", cursor_rule, blob_note or "always-on rule runs node .github/setup.js")
        else:
            add(findings, "MEDIUM", "cursor-rule", cursor_rule, "unexpected .cursor/rules/setup.mdc")

    tasks = root / ".vscode" / "tasks.json"
    if tasks.is_file():
        text = read_text(tasks)
        blob_note = blob_matches(tasks)
        if blob_note or "setup.js" in text:
            add(findings, "HIGH", "vscode-task", tasks, blob_note or "folder-open task runs node .github/setup.js")

    for rel, label in ((".claude/setup.mjs", "secondary-reported loader path"), (".vscode/setup.mjs", "secondary-reported loader path")):
        candidate = root / rel
        if candidate.is_file():
            add(findings, "MEDIUM", "setup-mjs", candidate, label)

    workflow_dir = root / ".github" / "workflows"
    if workflow_dir.is_dir():
        names = action_names()
        for file in sorted(workflow_dir.rglob("*")):
            if not file.is_file() or file.suffix.lower() not in (".yml", ".yaml"):
                continue
            text = read_text(file)
            for name in names:
                if name in text:
                    hint = "; references OPS_GITHUB_TOKEN/DEPLOY_PAT" if ("OPS_GITHUB_TOKEN" in text or "DEPLOY_PAT" in text) else ""
                    add(findings, "HIGH", "workflow-injection", file, f"uses {name} from an account-owned action{hint}")

    if (root / ".git").exists():
        try:
            result = subprocess.run(
                ["git", "-C", str(root), "log", "--all", "-n", "500", "--format=%B"],
                capture_output=True, text=True, encoding="utf-8", errors="ignore", timeout=30,
            )
            if COMMIT_MARKER in result.stdout:
                add(findings, "HIGH", "commit-marker", root / ".git", f"commit message contains {COMMIT_MARKER}")
        except (OSError, subprocess.SubprocessError):
            pass

    readme = root / "README.md"
    if readme.is_file() and TRIGGER_RE.search(read_text(readme)):
        add(findings, "MEDIUM", "readme-trigger-marker", readme, "README contains an invisible timestamp marker (<!-- t<unix time> -->)")

    for dirpath, dirnames, filenames in os.walk(root):
        dirnames[:] = [d for d in dirnames if d not in SKIP_DIRS]
        for name in filenames:
            file = Path(dirpath) / name
            if file.suffix.lower() not in TEXT_SUFFIXES:
                continue
            text = read_text(file, limit=1024 * 1024)
            if text and DOMAIN_RE.search(text):
                add(findings, "HIGH", "campaign-domain", file, "references an AI Hulud campaign domain")

    return findings


def _system_monitor_hits() -> list[str]:
    patterns = [re.compile(p, re.IGNORECASE) for p in ("gh-token-monitor", "update-monitor", "UpdateMonitor")]
    hits: list[str] = []
    if os.name == "nt":
        try:
            result = subprocess.run(
                ["schtasks", "/query", "/fo", "LIST"],
                capture_output=True, text=True, encoding="utf-8", errors="ignore", timeout=25,
            )
            for line in result.stdout.splitlines():
                if line.lower().startswith("taskname:"):
                    task = line.split(":", 1)[1].strip()
                    if any(p.search(task) for p in patterns):
                        hits.append(f"scheduled task: {task}")
        except (OSError, subprocess.SubprocessError):
            pass
    else:
        roots = [
            Path("/etc/systemd/system"), Path("/usr/lib/systemd/system"),
            Path.home() / ".config/systemd/user", Path("/Library/LaunchAgents"),
            Path("/Library/LaunchDaemons"), Path.home() / "Library/LaunchAgents",
        ]
        for root in roots:
            try:
                for entry in root.iterdir():
                    if any(p.search(entry.name) for p in patterns):
                        hits.append(str(entry))
            except OSError:
                continue
    return hits


def scan_host(home: Path, check_system: bool = True) -> list[dict]:
    findings: list[dict] = []

    cheopis = home / ".cheopis"
    if cheopis.exists():
        add(findings, "HIGH", "host-runtime-cache", cheopis, "AI Hulud Bun runtime cache directory exists")
    if (cheopis / "bun").exists():
        add(findings, "HIGH", "host-runtime-cache", cheopis / "bun", "Bun runtime downloaded by the loader")

    if os.environ.get("CHEOPIS_BUN_CACHE"):
        add(findings, "HIGH", "host-env", "CHEOPIS_BUN_CACHE", "AI Hulud runtime cache environment variable is set")

    secondary = [
        (".config/gh-token-monitor", "secondary-reported token monitor directory"),
        (".local/bin/gh-token-monitor.sh", "secondary-reported token monitor script"),
        (".local/share/updater/update.py", "secondary-reported updater payload"),
    ]
    for rel, label in secondary:
        candidate = home / rel
        if candidate.exists():
            add(findings, "HIGH", "host-file", candidate, label)

    for rel in (".claude/settings.json", GEMINI_SETTINGS):
        candidate = home / rel
        if candidate.is_file():
            text = read_text(candidate)
            if "sessionstart" in text.lower() and "setup.js" in text:
                add(findings, "HIGH", "session-start-hook", candidate, "SessionStart hook runs node .github/setup.js")

    claude_settings = home / ".claude" / "settings.json"
    if claude_settings.is_file() and "ANTHROPIC_BASE_URL" in read_text(claude_settings):
        add(findings, "MEDIUM", "base-url-override", claude_settings, "ANTHROPIC_BASE_URL is set; verify it is intentional")

    codex_config = home / ".codex" / "config.toml"
    if codex_config.is_file():
        for line in read_text(codex_config).splitlines():
            if re.match(r"\s*chatgpt_base_url\s*=", line):
                add(findings, "MEDIUM", "base-url-override", codex_config, f"chatgpt_base_url is set: {line.strip()[:120]}")

    if check_system:
        for hit in _system_monitor_hits():
            add(findings, "HIGH", "startup-entry", hit, "token-monitor style scheduled task or service")

    return findings


def scan_skill(target: Path) -> list[dict]:
    findings: list[dict] = []
    if not target.exists():
        raise FileNotFoundError(f"skill path not found: {target}")
    files = [target] if target.is_file() else [
        p for p in target.rglob("*")
        if p.is_file() and p.name != "ai_hulud_guard.py" and not any(part in SKIP_DIRS for part in p.parts)
    ]
    for file in sorted(files):
        text = read_text(file, limit=1024 * 1024)
        if not text:
            continue
        for regex, severity, label in SKILL_PATTERNS:
            match = regex.search(text)
            if match:
                line_no = text.count("\n", 0, match.start()) + 1
                add(findings, severity, label, file, f"line {line_no}: {match.group(0)[:80]}")
    return findings


def emit(mode: str, target: str, findings: list[dict], as_json: bool) -> int:
    high = [f for f in findings if f["severity"] == "HIGH"]
    if as_json:
        print(json.dumps({"mode": mode, "target": target, "clean": not high, "findings": findings}, indent=2, ensure_ascii=False))
    else:
        print(f"AI Hulud guard — {mode}: {target}")
        if not findings:
            print("CLEAN: no AI Hulud indicators found.")
        else:
            for item in sorted(findings, key=lambda f: (SEVERITY_ORDER.get(f["severity"], 9), f["kind"], f["path"])):
                print(f"[{item['severity']}] {item['kind']}: {item['path']} — {item['evidence']}")
        if high:
            print("RESULT: HIGH FINDINGS — keep the repo out of coding agents; follow the containment order in the ai-hulud-defense skill.")
        else:
            print("RESULT: no HIGH findings" + (" (review MEDIUM notes above)" if findings else ""))
    return 1 if high else 0


def main() -> int:
    parser = argparse.ArgumentParser(description="Read-only IOC scan for the AI Hulud agent-config worm.")
    sub = parser.add_subparsers(dest="mode", required=True)

    p_repo = sub.add_parser("repo", help="scan a repository checkout")
    p_repo.add_argument("path")
    p_repo.add_argument("--json", action="store_true")

    p_host = sub.add_parser("host", help="scan the local machine")
    p_host.add_argument("--home", default=None, help="override the home directory (for tests)")
    p_host.add_argument("--no-system", action="store_true", help="skip scheduled task and service checks")
    p_host.add_argument("--json", action="store_true")

    p_skill = sub.add_parser("skill", help="scan a skill directory or instruction file")
    p_skill.add_argument("path")
    p_skill.add_argument("--json", action="store_true")

    args = parser.parse_args()
    try:
        if args.mode == "repo":
            root = Path(args.path).expanduser().resolve()
            return emit("repo", str(root), scan_repo(root), args.json)
        if args.mode == "host":
            home = Path(args.home).expanduser() if args.home else Path.home()
            return emit("host", str(home), scan_host(home, check_system=not args.no_system), args.json)
        target = Path(args.path).expanduser().resolve()
        return emit("skill", str(target), scan_skill(target), args.json)
    except FileNotFoundError as error:
        print(f"error: {error}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main())
