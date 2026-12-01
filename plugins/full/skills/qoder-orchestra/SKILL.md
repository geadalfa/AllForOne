---
name: qoder-orchestra
description: Use when a coding task in Qoder needs multi-role orchestration — plan, build, verify, review with an independent evidence gate — or when installing, verifying, or troubleshooting the qoder-orchestra plugin and its user agents. Sets up eight role agents, fail-open hooks, optional worktree isolation, and durable task state.
---

# Qoder Orchestra

Qoder Orchestra is a Qoder Desktop plugin that turns a single chat into a small
engineering team: a lead plans, specialists build, an independent verifier proves,
and reviewers audit. Everything runs locally with the conversation model, so BYOK
sessions stay off the Qoder credit meter.

Use this skill when a task spans multiple files or subsystems, needs independent
verification or review, or when the user asks to install or repair the plugin.

## What it installs

| Part | Content |
| --- | --- |
| Plugin | Skill `orchestrate`, five fail-open hooks, worktree helper, installer, ZIP packager |
| User agents | `orchestrator`, `architect`, `explorer`, `executor`, `tester`, `verifier`, `reviewer`, `security-reviewer` |
| State | `.qoder/orchestra/state.json`, stage handoffs, subagent audit log |

## Install

1. Get the plugin archive (`qoder-orchestra-0.3.0.zip`) from the project build or
   build it yourself:

   ```bash
   node setup/package.mjs
   ```

2. Install the plugin: Qoder → Settings → Plugins → Install from ZIP. Alternatively
   use the `qoder-settings` MCP tool `install_extension` with
   `{ "source": "local", "kind": "plugin", "filePath": "<absolute zip path>" }`.

3. Install the user agents:

   ```bash
   node setup/install-agents.mjs
   ```

   Files carry a `qoder-orchestra:managed` sentinel. Foreign files with the same
   name are never overwritten unless `--force` is passed.

4. Optional hook fallback when plugin-bundled hooks do not fire:

   ```bash
   node setup/install-agents.mjs --register-hooks
   ```

   Registration is idempotent and upgrade-safe; remove with `--remove-hooks`.

5. Restart Qoder, then verify (see below).

## Pipeline

1. Plan: acceptance criteria, file map with one owner per path, interface order,
   risks, rollback.
2. Build: one writer per path; parallel only for disjoint paths.
3. Verify: fresh build/test/lint commands; PASS, FAIL, or INCOMPLETE.
4. Review: defects and risks; add the security reviewer for auth, input, secrets,
   or data boundaries.
5. Fix: maximum three rounds; stop when a round makes no progress.
6. Integrate: report changes, evidence rows, residual risks, open questions.

Role boundaries are enforced with tool allow-lists: the lead and all reviewers are
read-only, testers touch test files only, and executors edit only owned paths.

Default skills per role (v0.3.1): the lead has every available skill and routes
process work through superpowers (`brainstorming`, `writing-plans`,
`executing-plans`, `test-driven-development`, `systematic-debugging`,
`requesting-code-review`, `verification-before-completion`). The executor ships
with an allow-list of `antislop`, `antislop-code`, `konoha-agentic-workflow`, and
`no-invented-code`. The lead names the skills a child should apply in the
delegation contract, and never claims a skill ran unless the child's report shows
it.

Approvals are required per action for commit, push, pull request, dependency
changes, destructive commands, migrations, and secret handling.

## Team templates

| Template | Members |
| --- | --- |
| feature-team | orchestrator + architect + executor + verifier |
| bug-team | orchestrator + explorer + executor + tester |
| review-team | orchestrator + reviewer + security-reviewer + verifier |

A team holds a lead plus four members; other roles run ad hoc as subagents.
Subagent-only dispatch is equally valid and needs no team setup.

## Verify

```bash
python tools/qoder_orchestra_setup.py verify
```

The verifier checks the eight user agents, the five hook events in
`~/.qoder/settings.json`, the plugin cache, and session markers. It prints PASS or
FAIL per check and exits non-zero on failure. Add `--json` for machine output.

Expected runtime signals after a successful install:

- `SessionStart` injects the orchestration policy once per session.
- `UserPromptSubmit` adds one short hint on the first prompt of a session.
- `SubagentStart`/`SubagentStop` append rows to `.qoder/orchestra/events.jsonl`.
- `Stop` blocks once when files changed without any build, test, or lint command;
  `stop_hook_active` and a per-session marker prevent loops. Disable per session
  with `QODER_ORCHESTRA_GATE=off`.

## Uninstall

```bash
node setup/install-agents.mjs --remove
node setup/install-agents.mjs --remove-hooks
```

Then remove the plugin in Settings → Plugins. Delete `~/.qoder/orchestra/` markers
and any `.qoder/orchestra/` project state you no longer need.

## Boundaries

- Never claim a delegation that did not spawn a real subagent.
- Never claim a command ran unless it ran in this session.
- The lead does not edit; read-only roles do not edit; one writer per path.
- Worktree merges and commits always wait for explicit approval.