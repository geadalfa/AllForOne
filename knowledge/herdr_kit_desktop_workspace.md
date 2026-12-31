# Herdr and herdr-kit: Desktop Workspace for Coding Agents

Source: `geadalfa/herdr-kit` (fork, branch `main`, MIT). Upstream: `KirillSachkov/herdr-kit`. Scope: public.

## What it is

Herdr is a desktop app for running multiple coding agents in one window. herdr-kit is the layout and mod for Herdr: a Rust engine plus a JS mod that gives the app a thread list, chat, and a files/changes panel.

## CEO workspace fork

The fork used for team work keeps the upstream engine and changes the workspace layer:

- One thread is led by a PM agent, and team members join as OpenCode subagents in the same thread.
- The sidebar is split into Active and History.
- Agents batch a few tool calls first, then post one longer progress update: a summary of what just finished plus the next step.
- Threads that are working, or waiting on subagents or background jobs, show an animated loading icon in the sidebar; OpenCode wake turns (a subagent finishes and the agent goes on by itself) stay visible as working.

## Commands

| Command | Purpose |
|---|---|
| `herdr-app ls` | List app surfaces and available commands. |
| `herdr-app do <command>` | Run one app command, such as `layout.switch --name kit`. |
| `herdr-app status` | Show connection and app state. |
| `herdr-app shot` | Capture the current window. |
| `herdr-app check <mod-folder>` | Validate a mod folder without changing the install. |
| `kit threads` | List threads through the kit CLI. |

## Install and update

- Build and install from a checkout: `.\install.ps1 -FromSource` on Windows, `./install.sh` on Linux and macOS.
- The OpenCode agent overlay ships in the fork's `extras/` folder and is copied into the local agent directory.

## Upstream rule

- The app shows a badge, a toast, and the Kit updates dialog when the central upstream `KirillSachkov/herdr-kit` on `main` has new commits.
- Pull upstream into the fork with `scripts/upstream-pull.ps1`, which fetches and merges into `main` without installing into Herdr.
- Never run the upstream installer or setup over the fork; it would replace the fork layout and agents.
- Keep the Kit updates channel on Manual, pull deliberately, then install from source and verify with `herdr-app status` and `herdr-app check`.

## Related

- Skill: `skills/herdr-kit/SKILL.md`
- Integration guide: `integrations/herdr/README.md`
