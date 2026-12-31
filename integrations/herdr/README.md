# Herdr integration

Herdr is a desktop app for running several coding agents in one window. herdr-kit is the layout and mod for it: a Rust engine plus a JS mod that adds a thread list, chat, and a files/changes panel.

The workspace checkout used here is the CEO workspace fork of herdr-kit (`geadalfa/herdr-kit`, branch `main`, MIT). In that fork one thread is led by a PM agent, team members run as OpenCode subagents inside the same thread, the sidebar splits Active and History, threads that are working or waiting on subagents show an animated loading icon, and agents batch a few tool calls before writing one longer progress update: a summary of what just finished plus the next step.

## Install

1. Install AllForOne so the `herdr-kit` skill is available to the agents in Herdr:

   ```sh
   npx --yes github:geadalfa/AllForOne#v0.6.0 install --full
   ```

2. Clone the fork:

   ```sh
   git clone https://github.com/geadalfa/herdr-kit
   ```

3. Build and install the fork from source inside the checkout:

   ```powershell
   # Windows
   .\install.ps1 -FromSource
   ```

   ```sh
   # Linux and macOS
   ./install.sh
   ```

4. Copy the OpenCode agent overlay from the fork's `extras/` folder into the local agent directory, for example `~/.config/opencode/agents/` (on Windows, under the OpenCode config directory). Keep the files as shipped; they define the PM agent and the team subagent roles that the layout expects.

5. Open Herdr, switch to the kit layout (`herdr-app do layout.switch --name kit`), and confirm with `herdr-app status`.

## Workflow

- One thread per task. The PM agent leads the thread; team members run as subagents in the same thread.
- The sidebar shows Active threads and History. Use the `kit` CLI to list threads when needed.
- Every agent runs a few tool calls first, then posts one progress update that summarizes what just finished and states the next step, so the thread stays readable without a message per command.
- A thread that is working, or waiting on subagents or background jobs, shows an animated loading icon in the sidebar. OpenCode wake turns (a subagent finishes and the agent goes on by itself) stay visible as working.
- The `herdr-kit` skill carries the command list and the upstream rule.

## Upstream updates

Upstream is the central `KirillSachkov/herdr-kit` repository on `main`. The app shows a badge, a toast, and the Kit updates dialog when upstream has new commits.

- Set the Kit updates channel to **Manual** so updates are deliberate.
- Pull upstream into the fork with `scripts/upstream-pull.ps1` from the fork checkout. It fetches and merges into `main` and does not install into Herdr.
- Never run the upstream installer or setup over the fork; it would replace the fork layout and agents.
- After a pull, re-run the source install from the fork folder and check the mod folder with `herdr-app check <mod-folder>`.

## References

- Skill: [`skills/herdr-kit/SKILL.md`](../../skills/herdr-kit/SKILL.md)
- Knowledge: [`knowledge/herdr_kit_desktop_workspace.md`](../../knowledge/herdr_kit_desktop_workspace.md)
