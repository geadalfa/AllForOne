#!/usr/bin/env python3
"""Verify a Qoder Orchestra installation for Qoder Desktop.

Checks the eight user agents, the five hook events in settings.json, the plugin
cache, and session markers. Prints PASS/FAIL per check and exits non-zero when a
check fails. Read-only: it never edits files.
"""
from __future__ import annotations

import argparse
import json
import os
import sys
from pathlib import Path

AGENTS = [
    "orchestrator",
    "architect",
    "explorer",
    "executor",
    "tester",
    "verifier",
    "reviewer",
    "security-reviewer",
]
EVENTS = ["SessionStart", "UserPromptSubmit", "SubagentStart", "SubagentStop", "Stop"]
SENTINEL = "qoder-orchestra:managed"


def qoder_home(explicit: str | None) -> Path:
    if explicit:
        return Path(explicit).expanduser()
    env = os.environ.get("QODER_CONFIG_DIR")
    if env:
        return Path(env).expanduser()
    return Path.home() / ".qoder"


def check(checks: list[dict], ok: bool, label: str, detail: str = "") -> None:
    checks.append({"ok": ok, "label": label, "detail": detail})


def verify(home: Path) -> list[dict]:
    checks: list[dict] = []

    agents_dir = home / "agents"
    missing = []
    for name in AGENTS:
        file = agents_dir / f"{name}.md"
        try:
            text = file.read_text(encoding="utf-8")
        except OSError:
            missing.append(name)
            continue
        if SENTINEL not in text:
            missing.append(f"{name} (foreign file)")
    check(
        checks,
        not missing,
        f"agents: {len(AGENTS)} user agents installed",
        ", ".join(missing) if missing else str(agents_dir),
    )

    settings_file = home / "settings.json"
    settings: dict = {}
    settings_error = ""
    try:
        settings = json.loads(settings_file.read_text(encoding="utf-8"))
    except OSError as error:
        settings_error = f"{settings_file}: {error}"
    except json.JSONDecodeError as error:
        settings_error = f"{settings_file}: invalid JSON ({error})"
    if settings_error:
        check(checks, False, "hooks: settings.json readable", settings_error)
    else:
        hooks = settings.get("hooks") if isinstance(settings, dict) else None
        missing_events = []
        for event in EVENTS:
            groups = hooks.get(event) if isinstance(hooks, dict) else None
            found = False
            if isinstance(groups, list):
                for group in groups:
                    if not isinstance(group, dict):
                        continue
                    for hook in group.get("hooks", []) or []:
                        if isinstance(hook, dict) and "qoder-orchestra" in str(hook.get("command", "")):
                            found = True
            if not found:
                missing_events.append(event)
        check(
            checks,
            not missing_events,
            f"hooks: {len(EVENTS)} events registered",
            ", ".join(missing_events) if missing_events else str(settings_file),
        )

    cache_dir = home / "plugins" / "cache" / "local" / "qoder-orchestra"
    versions = []
    if cache_dir.is_dir():
        versions = sorted(
            (entry.name for entry in cache_dir.iterdir() if (entry / ".qoder-plugin" / "plugin.json").is_file()),
            key=lambda value: [int(part) if part.isdigit() else part for part in value.replace("-", ".").split(".")],
        )
    check(
        checks,
        bool(versions),
        "plugin: qoder-orchestra cache present",
        f"versions: {', '.join(versions)}" if versions else f"nothing under {cache_dir}",
    )

    sessions_dir = home / "orchestra" / "sessions"
    markers = list(sessions_dir.glob("*.session-start")) if sessions_dir.is_dir() else []
    latest = max((marker.stat().st_mtime for marker in markers), default=None)
    detail = f"{len(markers)} session marker(s)"
    if latest is not None:
        from datetime import datetime, timezone

        detail += f", latest {datetime.fromtimestamp(latest, timezone.utc).isoformat()}"
    check(checks, True, "hooks: session markers (informational)", detail)

    return checks


def main() -> int:
    parser = argparse.ArgumentParser(description="Verify a Qoder Orchestra installation.")
    parser.add_argument("command", nargs="?", default="verify", choices=["verify"], help="Action to run (default: verify).")
    parser.add_argument("--qoder-home", default=None, help="Override the Qoder config directory (default: QODER_CONFIG_DIR or ~/.qoder).")
    parser.add_argument("--json", action="store_true", help="Print machine-readable JSON.")
    args = parser.parse_args()

    home = qoder_home(args.qoder_home)
    checks = verify(home)
    failed = [item for item in checks if not item["ok"]]

    if args.json:
        print(json.dumps({"qoder_home": str(home), "checks": checks, "ok": not failed}, indent=2))
    else:
        for item in checks:
            status = "PASS" if item["ok"] else "FAIL"
            print(f"{status}  {item['label']}" + (f" — {item['detail']}" if item["detail"] else ""))
        print(f"\n{'All checks passed.' if not failed else f'{len(failed)} check(s) failed.'}")

    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())