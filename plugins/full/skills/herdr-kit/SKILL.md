---
name: herdr-kit
description: Use when working with Herdr, its herdr-kit layout and mod, or the CEO workspace fork — driving the desktop app through the herdr-app and kit CLIs, installing or updating herdr-kit from source, and pulling upstream changes into the fork without ever running the upstream installer.
---

# Herdr Kit

Herdr is a desktop app for running several coding agents side by side in one window. herdr-kit is the layout and mod that turns it into a workspace: a Rust engine plus a JS mod that provides a thread list, chat, and a files/changes panel.

The active checkout is the CEO workspace fork of herdr-kit (`geadalfa/herdr-kit`, branch `main`, MIT). In that fork a single thread is led by a PM agent, team members run as OpenCode subagents inside the same thread, the sidebar splits Active and History, threads that are working or waiting on subagents show an animated loading icon, and agents batch a few tool calls before writing one longer progress update: a summary of what just finished plus the next step.

## When to activate

- The user asks about Herdr, herdr-kit, the thread/chat/files layout, or the CEO workspace fork.
- The user wants to check app status, take a screenshot, inspect threads, switch layout, or validate a mod folder.
- The user asks to install or update herdr-kit from source, or to pull upstream commits into the fork.

## Commands

```bash
herdr-app ls                         # list app surfaces and available commands
herdr-app status                     # connection and app state
herdr-app do <command>               # run one app command (for example layout.switch)
herdr-app do layout.switch --name kit  # switch to the herdr-kit layout
herdr-app shot                       # capture the current window
herdr-app check <mod-folder>         # validate a mod folder
kit threads                          # list threads through the kit CLI
```

- Read `herdr-app ls` output before guessing a command name; do not invent commands.
- `herdr-app check` reports mod folder problems without changing the install.

## Install and update

From the fork checkout:

- Windows: `.\install.ps1 -FromSource`
- Linux and macOS: `./install.sh`

Install builds the fork on the machine. Updating means pulling into the fork first, then re-running the source install from the fork folder.

## Upstream rule

- The app notifies the user when the central upstream `KirillSachkov/herdr-kit` `main` has new commits: a badge, a toast, and the Kit updates dialog.
- Pull upstream into the fork with `scripts/upstream-pull.ps1`. It fetches and merges into `main` and does not install into Herdr.
- Never run the upstream installer or setup over the fork. It would replace the fork layout and the fork's agents.
- Set the Kit updates channel to Manual so updates are pulled deliberately, then install from source.
- After a merge, re-run the source install and confirm with `herdr-app status` and `herdr-app check <mod-folder>`.

## Related

- Integration guide: `integrations/herdr/README.md`
- Public reference: `knowledge/herdr_kit_desktop_workspace.md`
