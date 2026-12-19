# Agent-File Scanner Commands

Commands were verified on 2026-12-19 on Windows 11 with Node.js 24, Python 3.11, and uv 0.12. The four scanner projects exist and the npm and PyPI package names below match their repositories.

## 1. Bundled IOC tool (offline)

```bash
python tools/ai_hulud_guard.py repo "<repo-path>" --json
python tools/ai_hulud_guard.py host --json
python tools/ai_hulud_guard.py skill "<skill-dir>"
```

- Read-only, no network, Python 3.10+ standard library only.
- Exit code 1 when at least one HIGH finding is present.
- `host --no-system` skips scheduled-task and service checks (useful for tests).

## 2. skillcheck (mondoohq/skillcheck, Apache-2.0)

```bash
npx @mondoohq/skillcheck                 # scan every detected agent
npx @mondoohq/skillcheck --verbose       # include hashes and report URLs
npx @mondoohq/skillcheck --project .     # scan a checkout's skills and instruction files
npx @mondoohq/skillcheck --json --no-color
npm i -g @mondoohq/skillcheck            # optional global install
```

- Covers 25 agents: Claude Code, Codex, Cursor, Gemini CLI, Copilot, Windsurf, and others.
- Computes a SHA-256 of each skill and looks the hash up in the Mondoo AI Agent Security database (1,200+ analyzed skills, 25+ threat categories). Only hashes leave the machine.
- A skill not in the database shows as `unknown` and does not fail the run (fails open). Exit code 1 means a critical or high-risk skill was found.
- `skillcheck validate .` checks a skills repository against the Agent Skills and AGENTS.md specifications.

## 3. claude-skill-antivirus (claude-world/claude-skill-antivirus, MIT)

```bash
npx claude-skill-antivirus ./path/to/skill --scan-only
npx claude-skill-antivirus https://github.com/user/skill-repo --scan-only
claude-skill-antivirus ./path/to/skill --scan-only -v
npm i -g claude-skill-antivirus          # installs claude-skill-antivirus, claude-skill-av, skill-install
```

- Scans the whole skill directory, including `scripts/` and nested files, with multiple engines: dangerous command patterns, allowed-tools permissions, data exfiltration, prompt injection and obfuscation, MCP, npm/typosquatting dependencies, binaries.
- Without `--scan-only` it also installs the skill after review.
- Medium findings can be false positives in documentation; read the finding before judging.

## 4. skillscan (NMitchem/SkillScan, MIT)

```bash
pip install skillscan
skillscan audit path/to/SKILL.md            # static audit, 59 YAML rules, YARA
skillscan audit ./skills/ --dir --format json
skillscan predict path/to/SKILL.md          # LLM behavioral dry run (needs a provider)
skillscan scan path/to/SKILL.md             # full pipeline
skillscan test path/to/SKILL.md             # Docker sandbox with canary files
```

- Three stages: audit (static), predict (LLM), test (Docker microVM with honeypot canary credentials).
- Exit code is non-zero when the risk score crosses `--threshold` (default 6.0).
- Windows note: if the text output crashes with `UnicodeEncodeError: 'charmap' codec`, set `PYTHONUTF8=1` or `PYTHONIOENCODING=utf-8` before running. `--format json` also avoids the box-drawing characters.

## 5. snyk-agent-scan (snyk/agent-scan, Apache-2.0)

```bash
pip install snyk-agent-scan                # or: uvx snyk-agent-scan@latest
snyk-agent-scan                            # scan known MCP configs and skills
snyk-agent-scan path/to/SKILL.md
snyk-agent-scan path/to/mcp.json --json
```

- Requires `SNYK_TOKEN` (free tier available from the Snyk account page). Without it the CLI exits immediately and prints the token prompt.
- Scans MCP servers, harnesses, and skills for prompt injection, tool poisoning, malware payloads, and credential handling.
- By default it asks for consent before contacting a discovered MCP server. Do not pass `--dangerously-run-mcp-servers` on untrusted input.

## 6. Skillgate (Mitiga Labs, web service)

- `https://skillgate.mitiga.ai` scans a public GitHub URL (SKILL.md, CLAUDE.md, hooks, Cursor/Continue/Cline rules, MCP) with signature, AST, and LLM-as-a-judge checks without executing code.
- Free via browser; a free account is required to submit a new scan. This is a web service, not a repository.

## Layer reminder

Static scanners prove only that their pattern sets did not match. They do not execute the sample. A clean verdict from one tool is one layer; combine the IOC tool, at least one skill scanner, and manual review of the diff for `.claude/`, the Gemini CLI config directory, `.cursor/`, `.vscode/tasks.json`, and workflow files.
