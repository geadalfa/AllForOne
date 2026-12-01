# Qoder Orchestra: Multi-Role Orchestration on Qoder

Reference for running a plan → build → verify → review workflow inside Qoder
Desktop with role agents, fail-open hooks, and evidence-based completion. The
companion plugin ships as one portable ZIP for macOS and Windows.

## Problem

A single model session that plans, writes, and grades its own work hides its
mistakes: verification becomes a claim, delegation becomes narration, and
ownership blurs when several edits touch the same file. The fix is structural,
not rhetorical: separate roles, explicit ownership, and an evidence gate that
does not accept model claims.

## Design principles

1. Native Qoder only. No external runtime, no background server.
2. One portable ZIP. Scripts are Node ESM with `node:fs` and `node:path`; no
   `cat`, `jq`, or `mkdir -p`; UTF-8 explicit; `path.join` everywhere.
3. Fail-open hooks. Any hook error exits 0 so a broken hook never locks a session.
4. Evidence over claims. A verifier runs the commands and returns PASS, FAIL, or
   INCOMPLETE with exact output.
5. One writer per path. Read-only roles are enforced by tool allow-lists.
6. Approvals are per action and per session: commit, push, pull request,
   dependency changes, destructive commands, migrations, secrets.
7. Minimal first. Start with the smallest slice that proves the mechanics, then add
   roles and hooks.

## Role catalog

| Role | Purpose | Edits |
| --- | --- | --- |
| orchestrator | lead: intake, split, dispatch, reconcile, report | no |
| architect | plan, file map, interfaces, risks, rollback | no |
| explorer | map flows, callers, tests, safe edit points | no |
| executor | implement owned paths only | owned paths |
| tester | reproduce and pin behavior with tests | test files |
| verifier | run fresh build/test/lint commands, return verdict | no |
| reviewer | defect and risk audit | no |
| security-reviewer | trust boundaries, authorization, injection, secrets | no |

Children do not spawn further agents; they return findings to the lead.

## Pipeline

1. Plan — freeze acceptance criteria, a file map with one owner per path, shared
   interfaces and their order, risks, and rollback.
2. Build — executors work in disjoint paths in parallel; overlapping paths are
   serialized.
3. Verify — the verifier runs the relevant commands after the last edit.
4. Review — reviewers look for what commands cannot catch; security review is
   added for auth, input, secrets, or data boundaries.
5. Fix — maximum three rounds; stop when a round makes no progress and escalate.
6. Integrate — report changes, exact commands and results, residual risks, and
   open questions.

Stage handoffs of 10–20 lines (decided, rejected, risks, files, remaining) keep
the next stage from re-reading everything. Durable state lives in
`.qoder/orchestra/state.json`; resume only on explicit user request.

## Qoder hook contract

Qoder loads hook configs at startup from `~/.qoder/settings.json`,
`.qoder/settings.json`, `.qoder/settings.local.json`, and plugin
`hooks/hooks.json`. Hooks receive JSON on stdin with `session_id`, `cwd`,
`hook_event_name`, `transcript_path`, and event-specific fields.

- Exit 0 continues and parses stdout JSON; exit 2 blocks and injects stderr for
  blockable events; other codes are non-blocking errors.
- `SessionStart` injects `hookSpecificOutput.additionalContext`.
- `UserPromptSubmit` injects `additionalContext` before the prompt is processed.
- `SubagentStart` and `SubagentStop` provide `agent_id`, `agent_type`,
  `last_assistant_message`, and `agent_transcript_path`.
- `Stop` receives `stop_hook_active`; a script must exit 0 when it is true or the
  agent can be trapped in a loop. A block returns `decision: "block"` with a
  `reason`, or exits 2.

The orchestrator's evidence gate reads the session transcript JSONL: records of
type `assistant` contain `message.content[]` entries of type `tool_use` with a
`name` and `input`. Write tools are `Write`, `Edit`, `MultiEdit`, `NotebookEdit`,
`create_file`, `search_replace`, `edit_file`, `delete_file`; command tools are
`Bash` and `run_in_terminal`. Verification evidence is any command matching the
project test, build, lint, or type-check patterns. The gate blocks at most once
per session and writes a marker so the retry passes.

## Runtime discovery on macOS

Qoder injects `QODER_NODE_RUNTIME` pointing at its Electron binary, not at Node.
Running that binary as Node requires `ELECTRON_RUN_AS_NODE=1`; on Qoder 0.6.1 it
reports Node 24.22.1. The plugin launcher therefore tries, in order: the Qoder
runtime in Node mode, `node` on PATH, then common install locations. If none is
available it exits 0 silently. On Windows the same launcher runs from cmd.exe and
never depends on Git Bash.

## Agent Team versus subagents

Agent Team in Qoder holds one lead plus up to four members, created in Settings.
Plugin-provided agents are read-only and cannot join a team, so the roles are
installed as user agents with `usageScopes` including `collaboration` and explicit
tool allow-lists. Subagent-only dispatch is equally valid and needs no setup; the
pipeline and evidence rules are identical. Use a saved team for a recurring
workflow, and ad hoc subagents for one-off composition.

## Isolation and approvals

Optional git worktree isolation keeps risky or parallel work out of the main
tree: `setup/worktree.mjs create <task-id>` creates
`.qoder/orchestra/worktrees/<task-id>` on branch `orchestra/<task-id>`; removal
refuses dirty worktrees unless forced. Merging is a lead decision after
verification, never automatic.

Approval gates are manual because local Qoder work has no native approval card.
Record approvals per action in `state.approvals` before committing, pushing,
opening a pull request, changing dependencies, running destructive commands,
migrating data, or handling secrets.

## Verification checklist

1. `python tools/qoder_orchestra_setup.py verify` passes.
2. A new chat shows the injected policy once; a `session-start` marker appears
   under `~/.qoder/orchestra/sessions/`.
3. The first prompt of a session adds one hint; a `prompt-hint` marker appears.
4. A subagent dispatch appends rows to `.qoder/orchestra/events.jsonl`.
5. Editing a file without any build/test/lint command blocks the stop once, and
   the following stop is not blocked. `QODER_ORCHESTRA_GATE=off` disables it.
6. BYOK sessions keep model usage on the provider account; hooks never call a
   model, so gating adds no credit cost.

## Pitfalls

- Omitting `stop_hook_active` in a Stop hook creates infinite loops.
- Plugin-bundled hooks and settings-registered hooks may both fire; dedupe by
  session marker and make every hook idempotent.
- Hook config changes do not hot-reload on every build; restart Qoder or verify
  with `--register-hooks`.
- `model: inherit` behavior: omit the `model` field in agent frontmatter so the
  agent follows the conversation model, including BYOK.
- The Stop gate is intentionally conservative. If a legitimate verification
  command is not recognized, extend the pattern instead of disabling the gate.