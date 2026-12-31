<p align="center">
  <img src="assets/banner.png" alt="All Might vs All For One" width="360">
</p>

<h1 align="center">ALL FOR ONE</h1>

<p align="center">
  Agent skills and public reference material for Qoder, Claude Code, Claude Desktop, Codex, and ChatGPT. Choose your client below.
</p>

<p align="center">
  <a href="https://github.com/geadalfa/AllForOne"><img src="https://img.shields.io/badge/Qoder-plugin-27BD51?style=flat-square" alt="Qoder plugin"></a>
  <a href="https://github.com/geadalfa/AllForOne"><img src="https://img.shields.io/badge/Claude%20Code-plugin-D97757?style=flat-square" alt="Claude Code plugin"></a>
  <img src="https://img.shields.io/badge/version-0.6.0-6b7280?style=flat-square" alt="Version 0.6.0">
  <img src="https://img.shields.io/badge/skills-113-7c3aed?style=flat-square" alt="113 skills">
  <img src="https://img.shields.io/badge/knowledge-57-0ea5e9?style=flat-square" alt="57 knowledge documents">
  <img src="https://img.shields.io/badge/MCP-server-f59e0b?style=flat-square" alt="Built-in MCP server">
  <img src="https://img.shields.io/badge/upstreams-52-ef4444?style=flat-square" alt="52 upstream repositories">
  <img src="https://img.shields.io/badge/license-Noncommercial-f59e0b?style=flat-square" alt="PolyForm Noncommercial 1.0.0">
  <img src="https://img.shields.io/badge/Node.js-18%2B-339933?style=flat-square&logo=nodedotjs&logoColor=white" alt="Node.js 18+">
</p>

<p align="center">
  <img src="https://media.tenor.com/04fBdqc9oAkAAAAC/mha-my-hero-academia.gif" alt="All For One attacking in My Hero Academia" width="620">
</p>

<p align="center">
  <sub>All Might vs All For One. Fan media from <i>My Hero Academia</i>; character and footage rights belong to Kohei Horikoshi / Shueisha / Bones. Not covered by the software license.</sub>
</p>

---

## Install for your client

| Client | Where to start | What you get |
| --- | --- | --- |
| Claude Code or Claude Desktop | Add the AllForOne marketplace and choose Minimal or Full | Skills, commands, a local MCP server, a session bootstrap, and portable memory |
| Codex CLI or ChatGPT desktop | Add the AllForOne marketplace and choose Minimal or Full | Portable skills and public references |
| ChatGPT web | Upload the ChatGPT ZIP to a workspace, or add its files to a Project | A writing, planning, and software review workflow with four public references |
| Qoder | Choose Minimal or Full, or import the Qoder ZIP | Qoder skills, commands, MCP, memory scaffolding, optional upstreams, multi-role orchestration, and update checks |
| Herdr | Install AllForOne, then follow the Herdr guide in `integrations/herdr/README.md` | The `herdr-kit` skill for the Herdr desktop workspace and its mod, plus the upstream pull workflow |

### Claude Code and Claude Desktop

Use the Claude marketplace. Full covers the 113 skills and 57 knowledge documents in the [AllForOne inventory](#what-you-get); Minimal is generated from the same inventory and carries a curated quarter of it. No hand-maintained count exists to drift.

| Edition | Skills | AllForOne guides | Includes |
|---|---:|---:|---|
| **AllForOne Claude Minimal** | 30 | 15 | A quarter of the inventory, the reference library, the five commands, the local MCP server, and portable memory. |
| **AllForOne Claude Full** | 113 | 57 | Complete skill inventory, the indexed knowledge library, all deterministic tools, the local MCP server, and portable memory. |

```sh
claude plugin marketplace add geadalfa/AllForOne

# Install one edition
claude plugin install allforone-minimal@allforone
claude plugin install allforone-full@allforone
```

Verify with `claude plugin list`, then run `/reload-plugins` or start a new session. Skills run as `/allforone-full:<skill>`. The five commands are `/allforone-full:install`, `:status`, `:update`, `:knowledge`, and `:memory`. To switch editions, uninstall the current one first with `claude plugin uninstall <edition>@allforone`.

**Claude Desktop.** Open **Customize → Plugins → Add → Add marketplace**, enter `geadalfa/AllForOne`, then add one edition. Skills and commands load in chat and desktop sessions. The local MCP server and the session bootstrap run in Claude Code and in Cowork sessions that run on your machine; chat conversations skip local servers. To upload an edition manually, download [allforone-0.6.0.claude-minimal.zip](https://github.com/geadalfa/AllForOne/releases/download/v0.6.0/allforone-0.6.0.claude-minimal.zip) or [allforone-0.6.0.claude-full.zip](https://github.com/geadalfa/AllForOne/releases/download/v0.6.0/allforone-0.6.0.claude-full.zip) and use **Add → Upload plugin**. Each ZIP holds one edition with its `.claude-plugin/plugin.json` at the root.

**Desktop MCP without the marketplace.** Add the server to the Claude Desktop MCP configuration, replacing the placeholder with this repository's path. The template is in [`integrations/claude/claude_desktop_config.example.json`](integrations/claude/claude_desktop_config.example.json). The server exposes status, knowledge search and read, skill listing, memory search and add, update check, and policy. Memory stays in `~/.allforone/memory` and is shared with the Qoder and Codex editions.

**Updates.** Run `claude plugin marketplace update allforone`, then `claude plugin update allforone-full@allforone` (or the Minimal id). The session hook does not self-update a Claude-managed plugin.

### Codex and ChatGPT desktop

Choose one edition. Full covers the 113 skills and 57 knowledge documents in the [AllForOne inventory](#what-you-get), with Codex paths and workflows for the local tools and memory. Minimal is generated from the same inventory and carries a curated quarter of it.

| Edition | Skills | AllForOne guides | Includes |
|---|---:|---:|---|
| **AllForOne Minimal** | 30 | 15 | A quarter of the inventory: engineering, design direction, diagrams, exact output, technical writing, software QA, security research, and a reference library. |
| **AllForOne Full** | 113 | 57 | Complete skill inventory, the indexed knowledge library, local helper scripts, and Codex-local memory. |

Both editions load skills from the installed plugin. Individual workflows may require Python, Node.js, a supported operating system, or an authorized external CLI or MCP connection. Minimal includes a quarter of the deterministic tools; Full includes all of them. The marketplace pattern comes from [anti-slop](https://github.com/miqdadbadjuber/anti-slop/blob/7f6a03df2931c12cb244dc4ab14ee4866b0ac2ba/README.md#codex---plugin).

**Add the marketplace** with a recent Codex CLI:

```sh
codex plugin marketplace add geadalfa/AllForOne
```

**ChatGPT desktop.** Restart the app, open **Plugins** in **Codex** or **Work**, choose the **AllForOne** source, then install **AllForOne Minimal** or **AllForOne Full**. For a local checkout, clone this repository and open its folder in Codex. The repository marketplace is declared in [`.agents/plugins/marketplace.json`](.agents/plugins/marketplace.json). See [OpenAI's local marketplace instructions](https://developers.openai.com/plugins/build/plugins#how-local-marketplaces-work).

**Codex CLI.** Run one of these installation commands:

```sh
codex plugin add allforone-minimal@allforone
codex plugin add allforone-full@allforone
```

Run `codex plugin list --marketplace allforone` to verify the install. In a new chat, ask Full to use `allforone-knowledge` or Minimal to use `allforone-library`. Full stores user-requested notes under the active Codex home via `allforone-memory`.

To switch editions, uninstall the current edition in Plugins or run `codex plugin remove <installed-plugin-id>`, then install the other. To upgrade an existing Full installation, run `codex plugin marketplace upgrade allforone`, then `codex plugin add allforone-full@allforone` and start a new chat.

If you used the v0.2.0 `npx` installer, remove that copy with `npx --yes github:geadalfa/AllForOne#v0.2.0 uninstall --target codex` before choosing a marketplace edition.

### ChatGPT web

Download [allforone-0.6.0.chatgpt.zip](https://github.com/geadalfa/AllForOne/releases/download/v0.6.0/allforone-0.6.0.chatgpt.zip). Choose the route available in your account.

- **Workspace plugin.** An administrator with plugin upload access can upload the ZIP in the workspace plugin settings and enable it for the intended users.
- **Personal Project.** Extract the ZIP. Open a ChatGPT Project and add the four Markdown files from `skills/allforone-workbench/references/` as project sources. Copy the body of `skills/allforone-workbench/SKILL.md`, starting below the closing `---`, into the Project instructions. Start a chat inside that Project and ask it to review a draft against the references.

The web edition uses text instructions and uploaded files. It needs no local executable, Qoder profile, or connection to a private memory store. See [ChatGPT plugins](https://help.openai.com/en/articles/20001256-plugins-in-chatgpt) and [Projects in ChatGPT](https://help.openai.com/en/articles/10169521-projects-in-chatgpt).

### Qoder

Minimal installs a curated quarter of the full inventory, plus any extra profiles you choose. The quarter is recalculated from the live inventory on every release, so new skills, documents, and tools stay proportional. Full installs the complete public Qoder pack. Choose one command.

```sh
npx --yes github:geadalfa/AllForOne#v0.6.0 install --minimal
npx --yes github:geadalfa/AllForOne#v0.6.0 install --full
```

For manual installation, download [allforone-0.6.0.qoder.zip](https://github.com/geadalfa/AllForOne/releases/download/v0.6.0/allforone-0.6.0.qoder.zip). Open **Settings → Plugins → + Create Plugin → Import from local folder or ZIP**, enable AllForOne, and restart Qoder. The Qoder CLI installation protocol for assistants is in [AGENTS.md](AGENTS.md).

The sections below describe the Qoder edition. The [release page](https://github.com/geadalfa/AllForOne/releases/tag/v0.6.0) lists downloadable files and their SHA-256 checksums.

### Herdr

Herdr is a desktop app for running several coding agents in one window; herdr-kit is its layout and mod (thread list, chat, files/changes). Install AllForOne, clone the herdr-kit fork, build it from source, and copy the OpenCode agent overlay from the fork's `extras/` folder into the local agent directory. The full guide is [`integrations/herdr/README.md`](integrations/herdr/README.md).

The `herdr-kit` skill covers the `herdr-app` and `kit` commands and the upstream rule: upstream notifications only prompt a pull into the fork with `scripts/upstream-pull.ps1`, the Kit updates channel stays on Manual, and the upstream installer is never run over the fork. The skill `herdr-kit` and the knowledge document `herdr_kit_desktop_workspace.md` ship in the Full edition, or in Minimal with the `engineering` or `automation` profile (`--minimal --profiles engineering,automation`).

## DLSS MFG on RTX 20/30/40

Heavy single-player game and a non-RTX 50 card? The `gaming` profile ships a route picker and safe installers for both community stacks.

- **MFG Unlock 1.10.1** — ReShade add-on. 3x–6x DLSS-G on RTX 40/50, an experimental RTX 20/30 DLSS-G path, XeMFG 2x–6x on RTX 20/30/40/50, and Add frame generation for games without it.
- **DLSS Unlocked NR-v0.9.95** — OptiScaler proxy. Native `dlssg_sm86` MFG on RTX 20/30, RTX 40 unlock up to 6x, Streamline 2.14.16, and DLSS Neural Rendering.

Start with the route picker, not with a file copy:

```bash
python <plugin-root>/tools/mfg_unlock_setup.py route --game "<game-dir>"
```

Single-player only. Never stack both stacks in one game folder. The full guide is [`knowledge/dlss_mfg_unlock_non_rtx50.md`](knowledge/dlss_mfg_unlock_non_rtx50.md).

## What you get

| Component | Count | What it does |
|---|---:|---|
| Skills | 113 | Routed workflows for engineering, security, agent-file malware defense, finance, writing, research, UI, browser automation, documents, gaming, automation, LLM work, and requirement/FRD authoring. |
| Knowledge documents | 57 | Public reference material loaded one to three files at a time, never all at once. |
| Deterministic tools | 19 | Token-efficient reads, web capture, document conversion, finance math, spec tracking, display analysis, Agent Reach + Obscura URL bridge, browser cookie sync, n8n automation, DLSS MFG setup, AI Hulud IOC scanning, and more. |
| MCP server | 1 | `allforone` stdio server with status, knowledge search, skill listing, memory search/add, update check, and policy tools. |
| Memory | Local scaffold | `MEMORY.md`, topic files, and a secret-rejecting `memory_add` tool. Never published. |
| Commands | 5 | `/allforone-install`, `/allforone-status`, `/allforone-update`, `/allforone-knowledge`, `/allforone-memory`. |
| Hooks | SessionStart | Injects a compact bootstrap and starts the daily update check in the background. |
| Client editions | 4 | Qoder plugin, Claude Code Minimal and Full, Codex Minimal and Full. ChatGPT web ships as its own ZIP. |
| Upstream packs | 52 | Selected by profile. The defensive review guide is bundled locally. |

## Minimal vs Full

| | Minimal | Full |
|---|---|---|
| Inventory share | A curated quarter (auto-scaled) | 100% |
| Core skills | A quarter by default | All |
| Chosen profile skills | Add on top | All |
| Knowledge documents | A quarter plus matching docs | All 57 |
| Tools | A quarter | All 19 |
| MCP server | Yes | Yes |
| Local memory scaffold | Yes | Yes |
| Claude edition | Same quarter | Same 100% |
| Upstream repositories | Matching profiles only | All 52 |
| Install time | Short | Longer; clones every tracked repository |

`profiles.json` stores `minimalShare: 0.25`. The installer computes `ceil(25%)` of the live skill, knowledge, and tool inventory, then fills from the curated core lists. Add a new skill, document, tool, or upstream and the Minimal edition grows with it on the next build; no hand-maintained count exists to drift.

Profiles: `engineering`, `frontend`, `security`, `finance`, `writing`, `research`, `automation`, `gaming`, `documents`, `creative`, `llm`, `data`.

Non-interactive minimal install:

```bash
npx --yes github:geadalfa/AllForOne#v0.6.0 install --minimal --yes
npx --yes github:geadalfa/AllForOne#v0.6.0 install --minimal --profiles engineering,security --yes
```

## How it works

```mermaid
flowchart LR
  U[User or agent] --> CLI[npx allforone install]
  CLI --> CACHE[Qoder local plugin cache]
  CLI --> REG[installed_plugins_v2.json + enabledPlugins]
  CLI --> UP[Upstream clones and selected skills]
  CLI --> MEM[Local memory scaffold]
  Q[Qoder session] --> HOOK[SessionStart hook]
  HOOK --> CLI2[daily cached update check]
  Q --> MCP[allforone MCP server]
  MCP --> KB[Public knowledge]
  MCP --> MEM2[Local memory]
```

1. The CLI copies the plugin into `~/.qoder/plugins/cache/local/allforone/<version>/`.
2. It merges `allforone@local` into `installed_plugins_v2.json` and enables it in `settings.json`. Existing entries are preserved.
3. It installs the selected upstream packs and records their commits.
4. It creates `~/.allforone/memory/` from empty templates and adds a managed pointer to Qoder memory.
5. On the next Qoder start, the SessionStart hook injects a short bootstrap and starts the daily update check in the background.
6. The built-in MCP server exposes knowledge, skill, status, memory, update, and policy tools to the agent.

The Claude editions follow the same split without the Qoder installer. Claude Code clones the marketplace, caches the chosen edition, and loads its skills, commands, hook, and MCP server. The hook seeds `~/.allforone/memory/` from the packaged templates and prints a short bootstrap; updates run through `claude plugin`, not through the Qoder updater.

## Auto-update

Auto-update is **on by default** for both the plugin and the upstream repositories. The first install asks once; `--no-auto-update` opts out.

- One check per day, with a 24-hour cache per target.
- Self-update follows the repository's default branch. A tag or GitHub Release on a separate branch is available for explicit installation and does not trigger this check by itself.
- Upstream update runs `git fetch` and a fast-forward reset only inside AllForOne-managed clones. A clone with local changes is skipped, never discarded.
- The result is written to `~/.allforone/cache/update-status.json`.
- Restart Qoder after an update so the new skills load.

Disable later:

```bash
npx --yes github:geadalfa/AllForOne#v0.6.0 config autoUpdate.self false
npx --yes github:geadalfa/AllForOne#v0.6.0 config autoUpdate.upstreams false
```

Force a check:

```bash
npx --yes github:geadalfa/AllForOne#v0.6.0 update --force
```

## Privacy

This repository is built to be publishable.

- No real memory. The repository ships an empty memory template and a protocol; it never ships the author’s memory.
- No employer data. Internal systems, endpoints, microservice names, squad names, ticket contents, and repository maps are excluded.
- No credentials. The privacy scanner rejects token prefixes, private keys, private IPs, personal home paths, and non-example emails.
- No telemetry. The only network calls are `git` operations against the configured repository URLs.
- The anime banner, logo, and GIF are fan media. They are not part of the software license.

Run the same gate locally:

```bash
node scripts/privacy-scan.mjs
node scripts/privacy-scan.mjs --history
```

The working-tree scan must report zero findings. The history scan is required before a public release.

## Requirements

- Qoder Desktop.
- Node.js 18 or newer. Node 20+ is recommended. The optional Konoha runtime needs Node 24+.
- Git for upstream tracking and self-update.

## Install details

| Flag | Effect |
|---|---|
| `--minimal` | A curated quarter of the inventory, auto-scaled from the live counts, plus any extra profiles. |
| `--full` | Everything public plus all upstream packs. |
| `--profiles a,b` | Extra profiles for minimal mode; each one adds its skills, documents, tools, and upstream packs. |
| `--no-auto-update` | Disable daily self and upstream updates. |
| `--no-upstreams` | Skip third-party repositories entirely. |
| `--offline` | Skip all network operations. |
| `--qoder-dir PATH` | Override the Qoder config directory. |
| `--state-dir PATH` | Override the AllForOne state directory. |
| `--yes` | Skip confirmations. |

Manual Qoder import:

1. Clone this repository.
2. Build a ZIP with `npm run pack`, or point Qoder at the repository folder.
3. In Qoder: **Settings → Plugins → + Create Plugin → Import from local folder** (or import the ZIP).
4. Enable `AllForOne` and restart Qoder.

## After install

1. Restart Qoder.
2. Run `npx --yes github:geadalfa/AllForOne#v0.6.0 status`, or `/allforone-status`.
3. Confirm the version, plugin path, skill count, and update flags.
4. Try a task that crosses domains, for example: “Review this diff, check the UI against the anti-slop rules, and verify the security-sensitive paths.”
5. The agent should load only the matching skills and at most three knowledge documents.

## Upstream packs

| Repository | License | When it is used |
|---|---|---|
| [anti-slop](https://github.com/miqdadbadjuber/anti-slop) | MIT | Frontend and creative profiles; installed as a Qoder plugin if absent. |
| [konoha](https://github.com/andycungkrinx91/konoha) | MIT | Engineering and automation profiles; reference clone, manual MCP setup. |
| [claude-trading-skills](https://github.com/tradermonty/claude-trading-skills) | MIT | Finance and data profiles; keyless subset vendored, upstream tracked. |
| [Claude-BugHunter](https://github.com/elementalsouls/Claude-BugHunter) | MIT / CC BY 4.0 | Security profile. Ships a static code-review guide and skips upstream cloning. |
| [gbrain](https://github.com/garrytan/gbrain) | MIT | Research and LLM profiles; conventions, no runtime. |
| [humanizer-id](https://github.com/apissaj/humanizer-id) | MIT | Writing profile; 15-skill pack vendored with attribution, upstream tracked. |
| [ui-ux-pro-max-skill](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill) | MIT | Frontend and creative profiles; reference clone. |
| [reality-check](https://github.com/microsoft/amplifier-smart-tool-reality-check) | MIT | Engineering and research profiles; skill vendored with attribution, upstream tracked. |
| [superpowers](https://github.com/obra/superpowers) | MIT | Engineering profile; reference clone, Marketplace runtime recommended. |
| [ha-mcp](https://github.com/homeassistant-ai/ha-mcp) | MIT | Automation profile; reference only, requires Home Assistant. |
| [paper-orchestra](https://github.com/google-research/paper-orchestra) | Apache-2.0 | Research profile; reference only. |
| [RuView](https://github.com/ruvnet/RuView) | MIT | Research profile; reference only, real sensing needs hardware. |
| [MFGAdaUnlock-RenoDx](https://github.com/mavismmg/MFGAdaUnlock-RenoDx) | MIT | Automation and gaming profiles; reference clone, released add-on downloaded by the user. |
| [dlss-unlocked](https://github.com/ShyVortex/dlss-unlocked) | MIT | Automation and gaming profiles; reference clone, setup/standalone release downloaded by the user. |
| [CLI-Anything](https://github.com/HKUDS/CLI-Anything) | Apache-2.0 | Engineering, automation, and creative profiles; meta-skill vendored, the CLI-Hub package is installed by the user. |
| [AFFiNE](https://github.com/toeverything/AFFiNE) | MIT (core) / separate backend and native licenses | Research and documents profiles; reference only, self-host with Docker. |
| [App Store Compliance](https://github.com/mjmirza/app-store-compliance) | ORA 2.3 (Root tier) | Engineering, security, and documents profiles; reference only, never vendored. |
| [AutoClip](https://github.com/zhouxiaoka/autoclip) | MIT | Creative and automation profiles; skill vendored, runtime and MCP installed by the user. |
| [Ghidra](https://github.com/NationalSecurityAgency/ghidra) | Apache-2.0 | Security and research profiles; reference clone only, official release downloaded by the user. The skill handles authorized headless analysis. |
| [n8n](https://github.com/n8n-io/n8n) | Sustainable Use License (fair-code) | Automation profile; reference clone only, never vendored. The skill and helper tool drive a user-hosted instance. |
| [Jane Street agent_skills](https://github.com/janestreet/agent_skills) | MIT | Research profile; the `socratic-tutor` skill is vendored with attribution, the clone is for update tracking. |
| [Better Harness](https://github.com/QoderAI/better-harness) | MIT | Engineering profile; reference clone. Qoder Desktop ships a built-in entry point and the standalone CLI is installed from npm. |
| [Qoderian](https://github.com/QoderAI/Qoderian) | MIT (portions derived from Claudian) | Documents and research profiles; reference clone. The Obsidian plugin is installed by the user from Obsidian's community list or a GitHub release. |
| [mattpocock/skills](https://github.com/mattpocock/skills) | MIT | Engineering, writing, and research profiles; three skills adapted with attribution (`grilling`, `codebase-deepening`, `writing-for-agents`), upstream tracked. |
| [OpenUI](https://github.com/thesysdev/openui) | MIT | Frontend and creative profiles; skill and knowledge bundled, upstream tracked without cloning the large monorepo. |
| [OpenWorker](https://github.com/andrewyng/openworker) | MIT | Engineering and automation profiles; `openworker-harness-builder` skill vendored, desktop app installed by the user. |
| [Infisical](https://github.com/Infisical/infisical) | MIT core / separate `ee/` licenses | Security profile; knowledge and CLI workflow only, upstream never vendored. |
| [awesome-design-md](https://github.com/VoltAgent/awesome-design-md) | MIT repository / getdesign.md per-file license | Frontend, creative, and writing profiles; fetched per project, never republished. |
| [diagram-design](https://github.com/cathrynlavery/diagram-design) | MIT | Engineering, documents, and research profiles; skill vendored with third-party notices. |
| [QM](https://github.com/yc-software/qm) | MIT | Engineering and automation profiles; deployment workflow reference, CLI runs on demand. |
| [eling](https://github.com/withabdul/eling) | Apache-2.0 | Engineering and automation profiles; memory-engine skill vendored with attribution, the CLI is installed by the user. |
| [obscura](https://github.com/h4ckf0r0day/obscura) | Apache-2.0 | Research and automation profiles; skill, knowledge, and cookie sync tool bundled with attribution, the binary is downloaded by the user from the release. |
| [skillcheck](https://github.com/mondoohq/skillcheck) | Apache-2.0 | Security and engineering profiles; the agent-file malware defense skill is bundled, the scanner CLI is installed by the user from npm. |
| [claude-skill-antivirus](https://github.com/claude-world/claude-skill-antivirus) | MIT | Security profile; skill and plugin scanner referenced by the defense skill, the CLI is installed by the user from npm. |
| [agent-scan](https://github.com/snyk/agent-scan) | Apache-2.0 | Security profile; MCP, harness, and skill scanner referenced by the defense skill, the CLI is installed by the user with pip or uvx and needs a Snyk token. |
| [SkillScan](https://github.com/NMitchem/SkillScan) | MIT | Security profile; SKILL.md scanner referenced by the defense skill, the CLI is installed by the user with pip. |
| [OpenSpec](https://github.com/Fission-AI/OpenSpec) | MIT | Engineering and documents profiles; 13 workflow skills vendored with attribution, the CLI is installed by the user from npm. |
| [BMad Method](https://github.com/bmad-code-org/BMAD-METHOD) | MIT | Engineering and documents profiles; reference clone. Install the core-tools and method skills with `npx bmad-method` or `npx skills add`, then run `bmad setup` per project; requires uv. |
| [herdr-kit](https://github.com/geadalfa/herdr-kit) | MIT | Engineering and automation profiles; reference only. Build the fork from source, never run the upstream installer over it, and pull upstream with `scripts/upstream-pull.ps1`. |

| [roblox-brain](https://github.com/TabooHarmony/roblox-brain) | MIT | Gaming profile; optional local skill pack, upstream tracked. |
| [roblox-dev-skill](https://github.com/MSayib/roblox-dev-skill) | MIT | Gaming profile; version-stamped Roblox and Luau skill. |
| [roblox-skills (EL4CTEO)](https://github.com/EL4CTEO/roblox-skills) | MIT | Gaming profile; broad Roblox skill library with CI-checked Luau examples. |
| [roblox-skills (AshExplained)](https://github.com/AshExplained/roblox-skills) | MIT | Gaming profile; full Roblox lifecycle skills from idea to live operations. |
| [roblox-game-template](https://github.com/Valentindghjg/roblox-game-template) | MIT | Gaming profile; project template and agent workflow skills. |
| [roblox-skills (RoDesignerAI)](https://github.com/RoDesignerAI/roblox-skills) | MIT | Gaming profile; UI, effects, Blender export, and store art skills. |
| [rojo-roblox-skill](https://github.com/KanzeroG/rojo-roblox-skill) | Do Whatever, Honestly (v1) | Gaming profile; structured Rojo project skill. |
| [RbxUiStudio](https://github.com/MarkRuiz00/RbxUiStudio) | MIT | Gaming profile; Roblox UI skill, editor, MCP server, and plugin. |
| [blender-agent-studio](https://github.com/ifBars/blender-agent-studio) | MIT | Gaming profile; Blender asset creation and validation skills. |
| [agent-skills (greedychipmunk)](https://github.com/greedychipmunk/agent-skills) | MIT | Gaming profile; portable library with a Roblox entry point. |
| [awesome-gamedev-agent-skills](https://github.com/gamedev-skills/awesome-gamedev-agent-skills) | Apache-2.0 | Gaming profile; cross-engine skills with Roblox coverage. |
| [robloxstudio-mcp](https://github.com/Chrrxs/robloxstudio-mcp) | MIT | Gaming profile; runtime debugging, playtests, profilers, and multiplayer testing. |
| [rojo](https://github.com/rojo-rbx/rojo) | MPL-2.0 | Gaming profile; filesystem sync and builds for Roblox projects. |

Full notices and license texts are in [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md) and `licenses/`.

## Full inventory

Every skill, knowledge document, tool, memory surface, and plugin surface in this repository. Each section is collapsed by default; click one to expand it. Upstream packs are listed in the table above and in `upstreams/registry.json`.

<!-- INVENTORY:START -->

<details>
<summary><b>Skills (113)</b> — click to expand</summary>

| Skill | What it does |
|---|---|
| `agent-asset-hygiene` | Use when maintaining the agent's own asset library — knowledge docs and INDEX, skills, memory files, tools, MCP config — especially after ingesting a new source, before bulk edits or deletions, when a skill or knowledge doc looks… |
| `ai-hulud-defense` | Use when checking a machine, repository, skill, plugin, or MCP setup for AI Hulud / AI-Hulud agent-config malware or a similar instruction-file attack — suspicious CLAUDE.md, AGENTS.md, SKILL.md, .cursor/rules, hooks, or workflow… |
| `allforone` | Use when the user asks to install, update, inspect, enable, disable, or choose capabilities for AllForOne, the self-updating Qoder capability pack. Also use when an agent must decide between the minimal and full install modes, or… |
| `allforone-knowledge` | Use when a task needs durable guidance from the AllForOne public knowledge base — engineering discipline, UI/UX, security review, finance, writing, research, documents, Windows/macOS engineering, or agent operations. Routes to… |
| `allforone-memory` | Use when the user asks to remember, recall, update, or forget a preference, decision, project fact, or lesson. Keeps portable memory local to the machine, never publishes it, and refuses credentials or customer data. |
| `anti-slop-ui-design` | Design and implement high-taste, anti-AI user interfaces across Desktop, Web, and Mobile. Enforces design contracts (DESIGN.md), neutral color systems (OKLCH/Zinc), typographic hierarchy, platform-native viewports, and… |
| `app-opportunity-lab` | Use when the user wants to brainstorm, validate, design, or build a desktop, web, or mobile app that solves a real problem — especially in finance, psychology/mental health, productivity, pet care, or daily life. Combines problem… |
| `autoclip` | Use when the user wants to clip, repurpose, or package long video — “potong video”, “bikin short”, “出片”, “clip this podcast”, a YouTube or Bilibili link turned into shorts, covers, publish copy, or ZIP kits. Produces… |
| `automated-game-modding` | Discover installed games, validate mod compatibility against executable versions, resolve dependency trees, stage archives, and safely deploy/undeploy mods with transactional SHA-256 rollback and live in-game editing support. |
| `backtest-expert` | Expert guidance for systematic backtesting of trading strategies. Use when developing, testing, stress-testing, or validating quantitative trading strategies. Covers "beating ideas to death" methodology, parameter robustness… |
| `bailian-cli` | 阿里云百炼 / Aliyun Bailian / DashScope 资源管理与 `bl` CLI hub： 应用调用（bl app）、决策模型推理（bl decision）、模型目录/模型列表、用量/额度/配额、免费额度、 工作空间、MCP 市场、pipeline、文件上传、ParseX 文档/音视频解析与字段抽取、Batch 批量推理与 CSV 转换、同步 Batch Chat、console API、登录鉴权与配置、 Agent skill… |
| `bailian-docs-llm-wiki` | Use when the user asks about Alibaba Cloud Bailian model catalogs, API parameters, error codes, application development, RAG, memory, plugins, fine-tuning, deployment, or multimodal capabilities. Routes to the official… |
| `bailian-finetune` | 阿里云百炼模型精调训练入口：用户要精调、微调、训练自己的模型（fine-tune，支持 SFT / SFT-LoRA / DPO / DPO-LoRA / CPT， 覆盖文本、语音、图像）、校验或上传训练数据集、看训练进度和日志、挑 checkpoint、导出精调产物、 把专属模型部署成服务时使用 `bl dataset` / `bl finetune` / `bl deploy`。链路是 validate 校验数据 → upload 拿 file-id… |
| `bailian-gen` | 阿里云百炼图片/视频/语音生成与理解入口：用户要生图、画图、生成照片、生成图片、AI 绘画、海报、头像、插画、 文生图（text-to-image）、图生图、改图、修图、多图合成、生成视频、文生视频、图生视频、参考生视频、视频编辑、风格转换、 配音、语音合成（TTS）、朗读、转写、语音识别（ASR），或图片理解、看图问答、视频理解、读视频、多模态理解时使用 `bl image` / `bl video` / `bl speech` / `bl… |
| `bailian-knowledge` | 个人资料接入与知识库使用。当任务需要参考用户自己的历史文档、客户资料、旧方案、会议记录或学习材料时使用， 如“参考以前的资料准备会议”“照旧方案写一版”“之前为什么这样决定”；不要求用户说“知识库”或点名百炼。 用户希望一批资料以后反复使用，或要求接入、更新、查看、暂停、恢复、清理资料库时也使用。 也处理明确的 bl knowledge / kscli 资源操作。纯通用问答、仅总结当前附件、无历史资料需要的写作不触发； 个人偏好与聊天记忆属于… |
| `bailian-managed-agent` | 阿里云百炼托管 Agent 声明式基础设施与 API 命令入口：用户要创建agent、初始化 agents.yaml、校验或预览配置变更、 创建/更新/销毁托管 Agent 或 Deployment、在 Workbench 编辑和调试目录项目、管理本地快照版本，或查询 Agent/Environment/Skill/Vault/Deployment/Memory Store、管理… |
| `bailian-memory` | 个人长期记忆与首次启用引导。当个人背景、偏好或历史会影响答案时使用，包括饮食/出行推荐、 个人计划、按用户习惯写邮件、延续之前的任务；不要求用户说“记得”或点名百炼。 用户提供长期事实、纠正偏好（“以后自然一点”）、确认长期决定（“就选第二种，以后都这样”）， 或要求记住、回忆、查看、忘记、暂停、恢复时也应读取本 Skill；结合前文识别，不能只看最后一句。 先检查本地状态；未配置引导启用，授权后检索和抽取生活/工作记忆。宿主内置记忆不排除此… |
| `bailian-model-recommend` | 阿里云百炼模型选型与推荐。当用户需要"选择、推荐、对比"模型，或描述一个 AI 场景/功能需求（隐含需要帮其决策用哪个模型）时激活。核心意图是帮用户做决策， 不是单纯查资料。触发词：推荐模型、选哪个、哪个适合、对比、做一个XX、实现XX 功能、用什么模型好、XX场景方案。当用户同时涉及模型查询和模型选择时，优先 使用本 skill（本 skill 内部会读取模型数据完成推荐）。 |
| `bailian-protocol` | 阿里云百炼 `bl` 家族共享执行协议（consent 确认、版本预检、鉴权/安装、错误上报、本地文件与输出约定）。 不是面向用户意图的业务入口；当任一 bailian-* 业务 skill（bailian-cli / bailian-gen / bailian-finetune / bailian-managed-agent / bailian-sandbox / bailian-memory / bailian-knowledge /… |
| `bailian-sandbox` | 阿里云百炼 Sandbox 沙箱实例与模版生命周期管理入口：用户要创建、查询、连接、暂停、恢复或释放百炼沙箱， 或查看内置基础镜像、上传模版挂载文件、创建、更新、查询、删除沙箱模版、查看模版构建状态时，使用 `bl sandbox`。 用户要访问已创建实例、打开 WebShell、连接 browser-use 浏览器自动化或 VNC 实时画面时，先获取连接信息，再连接数据面。 不用于宿主执行沙箱设置、E2B 官方云资源或通用文件传输。… |
| `bailian-train-deploy` | 用百炼 CLI (`bl`) 走完"数据→微调训练→导出→部署→调用"的完整闭环，或跳过训练直接部署基座模型。支持文本模型（SFT/DPO/CPT）、音频 TTS 模型（CosyVoice）、图像生成模型（Wan2.7）和视频生成模型（Wan i2v/kf2v）微调。涵盖数据集校验/上传、创建微调任务、等待训练、导出最佳 checkpoint、创建推理部署、等待就绪、给出调用示例。当用户提到在百炼 / DashScope /… |
| `bailian-web-search` | 阿里云百炼联网搜索（web search）入口：为联网搜索 / 网页搜索 / 查最新资讯做路径分发。 `bl search web` 默认走 model 模式（Chat Completions enable_search），任何连接身份 （含 Token Plan）均可用；仅当用户明确要 WebSearch MCP 服务或 pages 列表时用 `--mode mcp`（仅普通 DashScope API Key）；MCP 鉴权失败、未开通或传输失败时… |
| `bughunter-defensive-review` | Trace trust boundaries in source, interpret scanner evidence, and recommend a targeted fix and regression test. |
| `cli-hub-meta-skill` | Discover agent-native CLIs for professional software. Access the live catalog to find tools for creative workflows, productivity, AI, and more. |
| `codebase-deepening` | Survey a codebase for shallow modules and deepening opportunities, present candidates in one HTML report, then grill through the chosen refactor before touching code. |
| `corporate-diplomacy-and-career-acceleration` | Transform raw technical updates, bad mood or frustration, escalations, performance reports, and upward communications into tactful, executive-grade corporate language (BLUF, 1-3-1 escalation, blameless post-mortem, XYZ… |
| `data-quality-checker` | Validate data quality in market analysis documents and blog articles before publication. Use when checking for price scale inconsistencies (ETF vs futures), instrument notation errors, date/day-of-week mismatches, allocation… |
| `display-color-calibration` | Audit, calibrate, and optimize computer monitor hardware and color accuracy via DDC/CI VESA MCCS, EDID chromaticity parsing, CIEDE2000 ΔE calculation, gamut clamping (sRGB/DCI-P3), and GPU signal integrity. |
| `document-ocr-and-conversion` | Extract text, tables, and structured data from protected PDFs, scanned images, and watermarked documents without data leakage. Unlocks permissions, bleaches watermarks, preserves layouts, and converts to Word (.docx), Markdown… |
| `drawdown-circuit-breaker` | Evaluate account-level drawdown circuit breaker rules from trader-memory-core state and decide whether new trade risk is allowed today. Uses realized P&L, losing-streak cooldowns, and weekly/monthly drawdown limits without any… |
| `dual-axis-skill-reviewer` | Review skills in any project using a dual-axis method: (1) deterministic code-based checks (structure, scripts, tests, execution safety) and (2) LLM deep review findings. Use when you need reproducible quality scoring for… |
| `edge-strategy-reviewer` | Critically review strategy drafts from edge-strategy-designer for edge plausibility, overfitting risk, sample size adequacy, and execution realism. Use when strategy_drafts/*.yaml exists and needs quality gate before pipeline… |
| `eling` | Manage persistent cross-session memory via the `eling` CLI: save standing rules, preferences, and facts; capture verbatim notes; search past decisions, error logs, and timelines; resolve memory conflicts; manage team spaces; and permanently forget stored memories. Use when the user asks to remember, recall, or forget something, or when deeper past-session evidence is needed… |
| `exact-output-protocol` | Use when the user says "JANGAN memanggil tool", "tanpa tool", "tambahkan tepat satu baris", "hapus kalimat", or requests an exact final line or literal output. Enforces zero tool calls and literal output with no acknowledgments… |
| `financial-etf-advisory` | Analyze US ETFs, stocks, and macroeconomic regimes for retail brokerages and global investors with zero hallucination. Enforces real-time MCP data ingestion, deterministic Python computation (pandas-ta, ATR, SMA, RSI)… |
| `flashmind-persistent-memory` | Persistent cross-session agent memory and anti-hallucination guardrail protocol via Engram and Flashmind fallback. Use at task start to recall previous project decisions, bugs, and user context, during development to verify… |
| `futures-position-sizer` | Calculate contract-based futures position sizes from a direction, entry, and stop-loss, using verified per-symbol contract specs (multiplier, tick size, tick value). Use when the user asks how many futures contracts to trade… |
| `ghidra-headless-analysis` | Install Ghidra and run authorized, repeatable headless analysis on local binaries: project setup, post-scripts, PyGhidra, and evidence exports. |
| `github-release-sync` | Use when publishing a GitHub release for a desktop or CLI app. Rebuilds the app, uploads the installer, portable archive, and SHA256SUMS to the matching GitHub release, then verifies every asset URL. |
| `grilling` | Interview the user in rounds over a design tree until every branch is resolved. Numbered questions, recommended answers, facts looked up by the agent, decisions left to the user. |
| `herdr-kit` | Use when working with Herdr, its herdr-kit layout and mod, or the CEO workspace fork — herdr-app and kit commands, source install, and pulling upstream without running the upstream installer. |
| `holistic-financial-advisor` | Institutional-grade personal finance, wealth accumulation, cashflow defense, income scaling, and portfolio advisory skill. Enforces the 4-stage Financial Waterfall, zero-raw-math execution via financial_calculator.py, Socratic… |
| `human-technical-writing` | Write human-grade technical documentation, in-app UX microcopy, PR reviews, and developer communication without AI slop. Enforces Google/Apple/Microsoft style guides, bans sycophancy and statistical AI clichés, and applies… |
| `humanizer-id` | Use when editing Indonesian prose. Preserves meaning while removing translationese, light verbs, formulaic rhetoric, and weak sentence rhythm. |
| `humanizer-id-bisnis-korporat` | Use when editing Indonesian corporate, executive, proposal, memo, or press release prose. |
| `humanizer-id-diksi-istilah` | Use when fixing Indonesian diction, pleonasm, and terminology equivalents. |
| `humanizer-id-ejaan-morfologi` | Use when fixing Indonesian spelling, morphology, and standard word forms. |
| `humanizer-id-esai-konten-digital` | Use when editing Indonesian essays, blogs, newsletters, social thought leadership, slides, or web content. |
| `humanizer-id-hukum-regulasi` | Use when auditing Indonesian legal analyses, policy briefs, regulations, or product claims. |
| `humanizer-id-jurnalistik-media` | Use when editing Indonesian news, opinion, features, or press releases. |
| `humanizer-id-naskah-resmi` | Use when fixing Indonesian official documents, ceremony scripts, and journal metadata. |
| `humanizer-id-pendidikan-ajar` | Use when auditing Indonesian textbooks, learning modules, worksheets, exams, teacher research, or BIPA materials. |
| `humanizer-id-sintaksis` | Use when fixing Indonesian syntax and effective-sentence structure. |
| `humanizer-id-skripsi-kampus` | Use when editing Indonesian theses, dissertations, or research proposals with campus presets. |
| `humanizer-id-surat-dinas` | Use when auditing Indonesian official letters, government memos, circulars, notices, or protocol scripts. |
| `humanizer-id-teknis-it` | Use when auditing Indonesian technical documentation, IT proposals, READMEs, RFCs, or engineering papers. |
| `humanizer-id-terjemahan-lokalisasi` | Use when editing Indonesian translations, localized UI copy, bilingual documents, or terminology-heavy adaptations. |
| `humanizer-id-wacana-retorika` | Use when fixing Indonesian paragraph cohesion, discourse, and rhetoric. |
| `knowledge-ingestion` | Use when the user says "tolong pelajari", "simpan ke knowledge", "pelajari dan simpan", "masukkan ke knowledge", "update pengetahuan", or asks the agent to remember a source. Ingests a repository, URL, document, or concept into… |
| `konoha-agentic-workflow` | Orchestrate multi-agent software engineering workflows using the Konoha Shinobi model (Sannin, Genin, Kage, Jonin, Anbu, Chunin, Tokubetsu-Jonin). Enforces bounded file reads (50-100 lines), token hygiene, Two-Step Zero-AI-Slop… |
| `llm-weight-ablation-and-steering` | Decensor, unalign, steer behavior, or eliminate slop from local transformer LLMs without post-training using Heretic, Arbitrary-Rank Ablation (ARA), Magnitude-Preserving Orthogonal Ablation (MPOA), and Optuna Bayesian… |
| `macos-dmg-builder` | Design, build, verify, and package native macOS applications (.app and .dmg) for Apple Silicon using Swift 6, SwiftUI, XcodeGen, Hardened Runtime, and strict UI/UX Anti-Slop gates. Use when the user asks to create macOS apps… |
| `market-breadth-analyzer` | Quantifies market breadth health using TraderMonty's public CSV data. Generates a 0-100 composite score across 6 components (100 = healthy). No API key required. Use when user asks about market breadth, participation rate… |
| `mfg-unlock-installer` | Use when installing, verifying, or reverting DLSS multi-frame generation unlocks on RTX 20/30/40/50 for heavy single-player games — MFG Unlock (ReShade add-on) or DLSS Unlocked (OptiScaler proxy), including 3x–6x tuning, route… |
| `n8n-workflow-automation` | Design, export, test, and safely activate n8n workflows, or self-host n8n, with the fair-code license boundary enforced. |
| `no-invented-code` | Use whenever writing or suggesting code that calls a function, file, module, package, CLI flag, config key, environment variable, or API endpoint — especially third-party libraries, SDKs, or framework features. Prevents… |
| `noted-workspace-engine` | Structure engineering architectures, project roadmaps, and multi-view database schemas (Table, Board/Kanban, Timeline) using the Noted block-tree connected workspace paradigm, with offline vault persistence and bidirectional… |
| `obscura-browser` | Drive the Obscura headless browser (CLI, MCP, CDP) for login-walled or JS-heavy pages, video and streaming sites, screenshots, and cookie-jar identities. |
| `omp-agent-harness` | Apply the Oh-My-Pi (OMP) terminal agent harness protocol to enforce deterministic hash-anchored edits, in-process LSP/DAP diagnostic verification, git worktree task isolation, dual-model Advisor verification, and anti-amnesia… |
| `plan-first` | Use for any coding task with more than about three steps or touching more than one file — new features, refactors, migrations, multi-file changes, or vague requests like "build X" or "add Y to the app". Read the code, write a… |
| `polyglot-code-intelligence` | Learn, trace, and teach end-to-end polyglot application architectures (Go, PHP, Python, Swift, React Native, Java, Kotlin, Kafka, Redis, SQL) from Bitbucket repositories using Graph-based code intelligence, AST/LSP symbol… |
| `position-sizer` | Calculate risk-based position sizes for long stock trades. Use when user asks about position sizing, how many shares to buy, risk per trade, Kelly criterion, ATR-based sizing, fractional-share sizing, or portfolio risk… |
| `pre-trade-discipline-gate` | Evaluate a local pre-trade checklist before manual order entry, blocking planless, oversized, revenge-risk, market-regime-blocked, or circuit-breaker-blocked entries while journaling the decision for trader-memory-core review. |
| `privacy-publish-gate` | Use before publishing, syncing, or pushing any private agent asset (skills, knowledge, tools, MCP config, plugin payload, memory) to a PUBLIC repository, and whenever asked to "make sure my personal data does not leak". Runs the… |
| `repo-architecture-mentor` | Use when the user asks to learn, trace, teach, or safely refactor a codebase from Bitbucket/GitHub — onboarding to unfamiliar repositories, explaining request/data flows, mapping architecture, understanding the tech stack (Go… |
| `qoder-orchestra` | Use when a coding task in Qoder needs multi-role orchestration — plan, build, verify, review with an independent evidence gate — or when installing, verifying, or troubleshooting the qoder-orchestra plugin and its user agents. Sets up eight role agents, fail-open hooks, optional worktree isolation, and durable task state. |
| `reality-check` | Verify an app as a real user would experience it and return evidence for every finding, rather than relying only on code reads or unit tests. |
| `reverse-engineer-anything` | Compare local software artifacts using file inventories, build metadata, version information, and hashes. |
| `roblox-asset-production` | Plan and produce Roblox assets with a repeatable pipeline: art direction, low-poly meshes, materials, UI, VFX, audio, store art, licensing, and device-aware budgets. |
| `roblox-game-development` | Build, review, and ship Roblox experiences end to end with Studio, Luau, server-authoritative systems, Rojo, Studio MCP, playtests, and the 2026 publishing gates. |
| `roblox-studio-automation` | Connect agents to Roblox Studio with the built-in MCP proxy, robloxstudio-mcp, and Rojo; covers setup, tool maps, playtest loops, and failure recovery. |
| `socratic-tutor` | Structured Socratic tutoring when the user explicitly asks to be taught, quizzed, or drilled to mastery: diagnostic placement, a skill map with levels 0-5, spaced review, and a final assessment. |
| `software-qa-and-ui-testing` | Software testing standards, UI state synchronization verification, and multi-item test automation to deterministically detect functional and visual bugs using Playwright, CDP, and the SFDPOT heuristic. |
| `spec-driven-development` | Apply Spec-Driven Development (OpenSpec) workflow to design, propose, implement, and archive features with strict interface contracts, bounded blast radius, and 1:1 unit test parity before writing code. |
| `systematic-debugging` | Use when something is broken — an error message, stack trace, failing test, crash, wrong output, "it doesn't work", build failure, or unexpected behavior. Finds the root cause with evidence before changing code, then records the… |
| `token-efficient-reconnaissance` | Slash LLM token consumption by 60%-98% during codebase exploration, test execution, and debugging using RTK output compression and Graphify AST knowledge graph queries without losing reasoning precision. |
| `trader-memory-core` | Track investment theses across their lifecycle — from screening idea to closed position with postmortem. Register theses from screener outputs, manage state transitions, attach position sizing, review due dates, and generate… |
| `uptrend-analyzer` | Analyzes market breadth using Monty's Uptrend Ratio Dashboard data to diagnose the current market environment. Generates a 0-100 composite score from 5 components (breadth, sector participation, rotation, momentum, historical… |
| `verify-before-done` | Use before claiming any coding task is finished, fixed, working, or passing — after editing code, changing config, adding dependencies, or fixing a bug. Forces running builds/tests/linters and reading the real output instead of… |
| `weekly-performance-digest` | Generate a weekly performance summary from closed trader-memory-core theses — win rate, expectancy, profit factor, R-multiple, MAE/MFE, and win/loss pattern analysis by source skill, exit reason, thesis type, sector, and… |
| `windows-gaming-optimizer` | Optimize heavy Windows games (RDR2, Space Marine 2, Warhammer 3, Witcher 3, etc.) for high visual fidelity without PC thermal exhaustion, enforcing the user's zero-nausea anti-motion-sickness ergonomics (FOV 90-105°, Motion Blur… |
| `writing-for-agents` | Write or edit documents agents consume: context pointers, context versus cognitive load, progressive disclosure, completion criteria, leading words, negation, and pruning. |
| `zero-regression-refactoring` | Safely execute architectural and code refactoring across polyglot codebases (Go, PHP, Python, Swift, React Native, Java, Kotlin) using the 4 Quality Gates: Call-Graph Blast Radius Mapping, Characterization/Golden Master Testing… |

| `design-md-library` | Fetch a licensed DESIGN.md direction file for a project and pair it with anti-slop without republishing the source analysis. |
| `diagram-design` | Create 54 diagram types as self-contained HTML and SVG with editorial styling and import and export support. |
| `infisical-secrets` | Manage secrets and .env values, inject credentials, scan for leaks, and scope agent access with the Infisical CLI. |
| `openui-generative-ui` | Build streaming model-rendered UI with OpenUI Lang and the @openuidev runtimes. |
| `openworker-harness-builder` | Build desktop, web, and Node apps with the OpenWorker Harness SDK, approvals, and durable sessions. |
| `qm-team-agent-harness` | Deploy and operate QM, the Postgres-backed multiplayer agent harness for teams. |
| `openspec` | The starting point for anything OpenSpec: routes to the right workflow skill, answers where a change stands, and handles `openspec/config.yaml` edits. |
| `openspec-explore` | Enter OpenSpec explore mode — a thinking partner for exploring ideas, investigating problems, and clarifying requirements before a change. |
| `openspec-propose` | Propose a new OpenSpec change with proposal, spec deltas, design, and tasks generated in one step. |
| `openspec-new-change` | Start a new OpenSpec change and write its plan one artifact at a time. |
| `openspec-continue-change` | Continue an OpenSpec change by creating the next artifact. |
| `openspec-ff-change` | Fast-forward through OpenSpec artifact creation — write every remaining artifact at once. |
| `openspec-update-change` | Revise an existing OpenSpec change's planning artifacts and keep them coherent; never edits code. |
| `openspec-apply-change` | Implement tasks from an OpenSpec change and track progress. |
| `openspec-verify-change` | Verify implementation matches an OpenSpec change's artifacts before archiving. |
| `openspec-sync-specs` | Sync delta specs from an OpenSpec change into the main specs without archiving. |
| `openspec-archive-change` | Archive a completed OpenSpec change and update the main specs. |
| `openspec-bulk-archive-change` | Archive multiple completed OpenSpec changes at once. |
| `openspec-onboard` | Guided onboarding for OpenSpec — walk one full workflow cycle with narration. |
| `sad-profile` | Activate the SAD (System Analyst Design) profile for FRD, BRD, TRD, requirements, acceptance criteria, and analysis diagrams with OpenSpec and BMad Method. |

</details>

<details>
<summary><b>Knowledge documents (57)</b> — click to expand</summary>

| Document | What it covers |
|---|---|
| `affine_local_first_knowledge_base.md` | You are designing local-first sync or evaluating a self-hosted workspace. |
| `agents_md_open_standard_specification.md` | You are writing or auditing AGENTS.md instructions. |
| `ai_hulud_agent_config_worm_defense.md` | You are detecting, containing, or preventing AI Hulud-style malware in agent configuration files and skills. |
| `anti_slop_rules_and_qoder_support.md` | You are applying or adapting the anti-slop rules in a Qoder workflow. |
| `anti_vibe_coding_engineering_protocol.md` | You need deterministic engineering rules, blast-radius analysis, and evidence labels. |
| `app_opportunity_lab_playbook.md` | You are validating or designing a new application. |
| `app_store_compliance_ora_playbook.md` | You are preparing an iOS or Android release for store review. |
| `autoclip_video_repurposing.md` | You are clipping or repurposing long video into platform shorts. |
| `better_harness_agent_work_loop.md` | You are auditing the coding-agent workflow, reading a harness report, or planning a scoped delivery repair. |
| `claude_trading_skills_toolkit.md` | You are reviewing the provenance and limits of the trading skill pack. |
| `corporate_communication_and_career_diplomacy.md` | You are writing an escalation, performance update, or executive summary. |
| `cross_platform_uiux_qa_security_playbook.md` | You need the cross-platform QA and security checklist. |
| `disciplined_software_engineering_framework.md` | You need the design, debug, and delivery discipline for a non-trivial change. |
| `dlss_mfg_unlock_non_rtx50.md` | You need DLSS multi-frame generation on RTX 20/30/40, are installing or reverting MFG Unlock or DLSS Unlocked, or must verify frame-generation telemetry. |
| `eling_ai_memory_engine.md` | You are designing, installing, or operating local-first long-term memory for coding agents. |
| `finance_economics_macro_micro_map.md` | You need the macro and micro finance map. |
| `financial_market_and_etf_intelligence.md` | You are analyzing ETFs, stocks, or market regimes. |
| `gbrain_agent_brain_patterns.md` | You are maintaining agent memory, knowledge, or asset hygiene. |
| `ghidra_software_reverse_engineering.md` | You are installing Ghidra or running authorized headless binary analysis. |
| `ha_mcp_home_assistant_automation.md` | You are evaluating or using a Home Assistant MCP server. |
| `herdr_kit_desktop_workspace.md` | You are working with Herdr, its herdr-kit layout and mod, the CEO workspace fork, or the upstream pull workflow. |
| `high_precision_ocr_and_document_conversion.md` | You are extracting text, tables, or structure from PDFs and scans. |
| `hkuds_cli_anything_agent_native_cli.md` | You are finding or installing an agent-native CLI for desktop software. |
| `holistic_financial_agent_intelligence.md` | You need the full personal-finance advisory framework. |
| `human_writing_and_technical_prose.md` | You are writing documentation, UX copy, or a review. |
| `humanizer_id_indonesian_academic_editing.md` | You are editing formal Indonesian prose. |
| `knowledge_ingestion_automation.md` | You are ingesting a new source into skills, knowledge, or memory. |
| `macos_native_dmg_app_development.md` | You are building a macOS app or a signed DMG. |
| `microsoft_reality_check_smart_tool_analysis.md` | You need to verify that a proposed tool exists and works before recommending it. |
| `n8n_workflow_automation.md` | You are designing, self-hosting, or auditing n8n workflows and must respect its fair-code license. |
| `pagesource_web_resource_capture.md` | You need to capture a web page's real HTML, CSS, JS, images, or fonts. |
| `paper_orchestra_research_writing_pipeline.md` | You are designing a multi-agent research or writing pipeline. |
| `polyglot_architecture_and_graph_code_intelligence.md` | You are navigating a cross-language codebase or building an impact graph. |
| `psychology_mental_health_and_modern_problems.md` | You need careful, non-diagnostic mental-health context. |
| `qoder_harness_integration_and_privacy_gate.md` | You are integrating a private agent install with Qoder and must audit the worktree, history, and commit metadata before publishing. |
| `qoderian_obsidian_qoder_cli.md` | You are setting up or evaluating Qoder CLI inside an Obsidian vault. |
| `qoder_orchestra_multi_role_orchestration.md` | You are designing or auditing a multi-role coding-agent workflow with an evidence gate. |
| `reading_habit_psychology.md` | You need the evidence summary on reading habits. |
| `roblox_agent_tooling_and_mcp.md` | You are connecting an agent to Studio or debugging MCP and Rojo automation. |
| `roblox_asset_creation_pipeline.md` | You are producing or reviewing Roblox meshes, UI, audio, or store art. |
| `roblox_game_development_stack.md` | You are planning, building, or publishing a Roblox experience. |
| `ruview_wifi_csi_sensing.md` | You are working with WiFi CSI sensing or its simulation. |
| `socratic_tutoring_method.md` | You are teaching, drilling, or assessing a learner to mastery with a Socratic protocol. |
| `software_qa_and_testing_discipline.md` | You need a test plan, regression gates, or UI state verification. |
| `spec_driven_development_and_token_compression.md` | The work is spec-first, cross-file, or token-heavy. |
| `ui_ux_anti_slop_design_engineering.md` | You are designing or reviewing a user interface. |
| `ui_ux_pro_max_skill_analysis.md` | You need the catalog of palettes, type pairings, and stack guidance. |
| `web_content_extraction_protocol.md` | You need to turn a URL into reliable readable content. |
| `windows_desktop_app_engineering.md` | You are building or packaging a Windows desktop app. |

| `awesome_design_md_library.md` | You need a licensed DESIGN.md direction file or must respect the getdesign.md license boundary. |
| `diagram_design_editorial_svg.md` | You are creating or reviewing editorial diagrams as self-contained HTML and SVG. |
| `infisical_secrets_platform.md` | You are managing secrets, scanning for leaks, or connecting an agent to Infisical. |
| `openui_generative_ui.md` | You are building streaming generative UI with OpenUI Lang. |
| `openworker_harness_desktop.md` | You are evaluating the OpenWorker desktop app or building with the Harness SDK. |
| `openspec_bmad_frd_stack.md` | You are writing an FRD, BRD, TRD, or requirement spec with OpenSpec and BMad Method. |
| `qm_multiplayer_agent_harness.md` | You are deploying or evaluating QM for team-scoped agents and sandboxes. |
| `obscura_headless_browser_for_agents.md` | You need a headless browser for login-walled pages, CDP or MCP automation, stealth mode, identities, or cookie-jar import. |

</details>

<details>
<summary><b>Deterministic tools (19)</b> — click to expand</summary>

| Tool | Purpose |
|---|---|
| `rtk.py` | Compact command output, file signatures, and AST-friendly reads to cut token use. |
| `fetch_web.py` | Fetch a page and return dense Markdown; handles static and JavaScript-heavy pages. |
| `pagesource_capture.py` | Capture a page's real HTML, CSS, JS, images, and fonts with Playwright. |
| `compress_prompt.py` | Compress long prompts or documents with LLMLingua-style settings. |
| `openspec_tool.py` | Initialize, validate, and archive spec-driven changes. |
| `doc_converter.py` | Local document extraction and conversion with no upload. |
| `financial_calculator.py` | Deterministic finance math: loans, compounding, Monte Carlo, portfolio metrics. |
| `financial_mcp_server.py` | Stdio MCP wrapper around `financial_calculator.py`. |
| `monitor_color_tool.py` | EDID, DDC/CI, and CIEDE2000 display analysis. |
| `nvapp_mcp.py` | Bridge to a local NVIDIA App MCP endpoint. |
| `game_mod_tool.py` | Discover games, stage mods, verify versions, and roll back with a manifest. |
| `mfg_unlock_setup.py` | Detect the GPU, choose an MFG route, inspect/install/verify/revert MFG Unlock or DLSS Unlocked, and back up proxy stacks. |
| `corporate_firewall.py` | Rewrite blunt or risky messages into executive-safe language. |
| `n8n_workflow_tool.py` | Inventory, export, activate, and audit n8n workflows through the public REST API with secret redaction. |
| `qoder_orchestra_setup.py` | Verify the Qoder Orchestra agents, hooks, plugin cache, and session markers without editing anything. |
| `ai_hulud_guard.py` | Read-only offline IOC scan for the AI Hulud agent-config worm across a repository, the local host, or a skill directory. |
| `obscura_cookie_sync.py` | Sync Firefox-family browser cookies (cookies.sqlite) into an Obscura identity cookie jar; optional Chrome export for legacy v10 stores. |
| `reach_obscura_bridge.py` | Read a URL with Agent Reach first and fall back to the Obscura headless browser for login-walled pages; extracts metadata, Markdown text, and Instagram captions/media, and optionally downloads media. |
| `macos-ocr.swift` | Native Vision OCR helper. |

</details>

<details>
<summary><b>Memory surfaces (local only)</b> — click to expand</summary>

| File | Purpose |
|---|---|
| `memory/MEMORY.template.md` | Becomes `MEMORY.md` on install; index for the local portable memory. |
| `memory/topics/user.md` | Durable user role, goals, preferences, and responsibilities. |
| `memory/topics/feedback.md` | Corrections and confirmed non-obvious approaches, with the reason. |
| `memory/topics/project.md` | Project decisions, owners, deadlines, and constraints. |
| `memory/notes.md` | Created on the first `allforone_memory_add` call; never published. |

</details>

<details>
<summary><b>Plugin surfaces</b> — click to expand</summary>

| Surface | What it is |
|---|---|
| `.qoder-plugin/plugin.json` | Qoder plugin manifest: skills path, MCP server, hooks, version, and license. |
| `.claude-plugin/marketplace.json` | Claude Code and Claude Desktop marketplace with the Minimal and Full Claude editions. |
| `.agents/plugins/marketplace.json` | AllForOne marketplace with Minimal and Full editions for ChatGPT desktop and Codex CLI. |
| `plugins/claude-minimal` + `plugins/claude-full` | Generated Claude editions. Each has its own `.claude-plugin/plugin.json`, commands, hooks, `.mcp.json`, and a Node runtime under `runtime/`; no top-level `bin/`, so Claude chat and Cowork accept the upload. |
| `plugins/minimal` + `plugins/full` | Generated Codex editions. Full contains 113 skills, 57 indexed documents, and local helper files; Minimal contains a generated quarter plus a reference library. |
| `integrations/claude/` | Claude adaptations: five commands, the session bootstrap, and a Desktop MCP configuration template. |
| `integrations/codex/` | Codex adaptations for shared skills, knowledge, and the local memory helper. |
| `integrations/chatgpt/` | Workbench instructions used to build the ChatGPT web ZIP. |
| `integrations/herdr/` | Herdr integration guide: install, OpenCode agent overlay, workflow, and the upstream pull rule. |
| `.mcp.json + bin/mcp-server.mjs` | Built-in stdio MCP server: status, knowledge search/read, skill list, memory search/add, update check, and policy. |
| `commands/ (5)` | User commands: install, status, update, knowledge, and memory. |
| `hooks/hooks.json` | SessionStart bootstrap plus the daily cached update check. |
| `profiles.json` | Core set plus 12 profiles: engineering, frontend, security, finance, writing, research, automation, gaming, documents, creative, llm, data. |
| `upstreams/registry.json` | Registry of 52 tracked third-party repositories and their install mode. |
| `lib/ + bin/` | Installer, updater, Qoder registration, state, memory, and CLI entry point. |
| `scripts/` | Validate the manifest and assets, run the privacy scan, and build the release ZIP. |
| `tests/` | Installer, updater, manifest, MCP, hook, and release-pack tests. |
| `assets/` | Logo, banner, and the fan-media notice. |

</details>

<!-- INVENTORY:END -->

## Commands

### Claude Code

| Command | Purpose |
|---|---|
| `claude plugin marketplace add geadalfa/AllForOne` | Register the AllForOne marketplace. |
| `claude plugin install allforone-minimal@allforone` | Minimal Claude edition: a curated quarter. |
| `claude plugin install allforone-full@allforone` | Full Claude edition. |
| `claude plugin list` | Installed editions, versions, scopes, and status. |
| `claude plugin update allforone-full@allforone` | Update one edition. |
| `claude plugin marketplace update allforone` | Refresh the marketplace catalog. |
| `/reload-plugins` | Load a new version in a running session. |

### Qoder

| Command | Purpose |
|---|---|
| `npx --yes github:geadalfa/AllForOne#v0.6.0 install --minimal` | Minimal install. |
| `npx --yes github:geadalfa/AllForOne#v0.6.0 install --full` | Full install. |
| `npx --yes github:geadalfa/AllForOne#v0.6.0 status` | Installed version, paths, skills, upstreams, update state. |
| `npx --yes github:geadalfa/AllForOne#v0.6.0 update` | Daily cached update check. |
| `npx --yes github:geadalfa/AllForOne#v0.6.0 update --force` | Ignore the cache. |
| `npx --yes github:geadalfa/AllForOne#v0.6.0 profiles` | List profiles and skill counts. |
| `npx --yes github:geadalfa/AllForOne#v0.6.0 config autoUpdate.self false` | Disable self-update. |
| `npx --yes github:geadalfa/AllForOne#v0.6.0 uninstall` | Remove the plugin registration. |

## Repository layout

```text
AllForOne/
├── .claude-plugin/marketplace.json  Claude marketplace
├── .agents/plugins/marketplace.json  Codex marketplace
├── .qoder-plugin/plugin.json     Qoder manifest
├── .mcp.json                     built-in MCP server declaration
├── hooks/hooks.json              SessionStart bootstrap
├── commands/                     five user-invocable commands
├── skills/                       113 skills, one folder per skill
├── knowledge/                    57 public knowledge documents and INDEX.md
├── tools/                        19 deterministic helpers
├── memory/                       empty local-memory templates
├── lib/                          installer, updater, Qoder registration, Claude payload
├── bin/                          CLI and MCP server
├── upstreams/registry.json       52 tracked third-party repositories
├── profiles.json                 core, minimalShare, profiles, and knowledge/tool mapping
├── plugins/                      Generated Claude and Codex Minimal and Full editions
├── integrations/                 Claude, Codex, and Herdr adaptations plus ChatGPT Workbench source
├── scripts/                      validation, privacy scan, marketplace builds, and packaging
└── tests/                        installer, updater, MCP, hook, Claude, and release-pack tests
```

## Development

```bash
npm test
npm run validate
npm run privacy
npm run build:claude
npm run pack
npm run pack:chatgpt
npm run pack:claude
```

`npm run validate` regenerates nothing. It checks the Qoder manifest and assets, the Codex marketplace against the generated editions, and the Claude marketplace against `plugins/claude-minimal` and `plugins/claude-full`. `npm run build:claude` regenerates the Claude editions after a skill, knowledge, tool, or command change. `npm run privacy` scans the working tree and the full commit history. It must report zero findings. The CI workflow runs the same checks.

## Contributing

`main` is protected. External contributions must open a pull request from a fork or a branch; the repository maintainer can commit directly. CI runs `npm test`, `npm run validate`, and `npm run privacy` (including history). Use a GitHub noreply identity tied to your own account, never another person's noreply address. See [CONTRIBUTING.md](CONTRIBUTING.md).

## Uninstall

```bash
npx --yes github:geadalfa/AllForOne#v0.6.0 uninstall
```

Add `--purge --yes` to also remove the local state directory, including portable memory and upstream clones. Restart Qoder afterward.

## Credits

AllForOne is assembled from original work and public upstream projects. See [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md).

The plugin structure follows Qoder’s documented conventions: a manifest, skills, commands, hooks, and MCP declarations. The Claude editions follow the Claude Code plugin layout: `.claude-plugin/plugin.json`, `skills/`, `commands/`, `hooks/hooks.json`, `.mcp.json`, and `${CLAUDE_PLUGIN_ROOT}` paths. The README format follows the anti-slop and Konoha tradition of showing the artifact, not just describing it.

## Support

AllForOne is source-available and noncommercial. Donations are welcome and do not grant a commercial license. The maintainer has not published a payment link in this repository yet; open an issue if you want to support the project.

## License

AllForOne's original code and prose are source-available under the **PolyForm Noncommercial License 1.0.0**. You may use, modify, and share them for noncommercial purposes. Commercial use, resale, or paid distribution is not permitted.

This is not an OSI open-source license, because it restricts commercial use. Third-party components keep their own licenses; see [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md) and `licenses/`.

The My Hero Academia artwork in the README is fan media. It is not covered by the software license.
