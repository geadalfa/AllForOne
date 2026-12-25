# Third-Party Notices

AllForOne's original code and prose are licensed under the PolyForm Noncommercial License 1.0.0. The following components keep their own licenses.

## Vendored skills

| Component | License | Attribution |
|---|---|---|
| `claude-trading-skills` subset | MIT | Copyright (c) Tradermonty. See `licenses/claude-trading-skills-LICENSE.txt`. |
| `bughunter-defensive-review` | MIT (code), CC BY 4.0 (prose) | Sachin Sharma / Claude-BugHunter. See `skills/bughunter-defensive-review/LICENSE`, `LICENSE-CONTENT`, and `NOTICE`. |
| `agent-asset-hygiene` GBrain conventions | MIT | Copyright (c) Garry Tan. See `licenses/gbrain-LICENSE.txt`. |
| `cli-hub-meta-skill` | Apache-2.0 | HKUDS / CLI-Anything. See `licenses/cli-anything-LICENSE.txt`. |
| `autoclip` | MIT | Copyright (c) 2024 AutoClip Team. See `licenses/autoclip-LICENSE.txt`. |
| `socratic-tutor` | MIT | Copyright (c) 2026 Jane Street Group, LLC. See `skills/socratic-tutor/LICENSE.md` and `licenses/janestreet-agent-skills-LICENSE.txt`. |
| `humanizer-id` and 14 sub-skills | MIT | Copyright (c) 2026 Hafizh Muzani. See `skills/humanizer-id/LICENSE` and `licenses/humanizer-id-LICENSE.txt`. |
| `reality-check` | MIT | Copyright (c) Microsoft Corporation. See `licenses/reality-check-LICENSE.txt`. |
| `grilling`, `codebase-deepening`, `writing-for-agents` (adapted) | MIT | Copyright (c) 2026 Matt Pocock. See `licenses/mattpocock-skills-LICENSE.txt`. |
| `diagram-design` | MIT; bundled icons and fonts keep their own licenses | Copyright (c) Cathryn Lavery / LittleMight. See `licenses/diagram-design-LICENSE.txt` and `licenses/diagram-design-THIRD_PARTY_LICENSES.md`. |
| `openworker-harness-builder` | MIT | Copyright (c) 2024 Andrew Ng. See `licenses/openworker-LICENSE.txt`. |
| `eling` and its references | Apache-2.0 | Copyright (c) 2026 withabdul. See `licenses/eling-LICENSE.txt` and `licenses/eling-NOTICE.txt`. |
| `obscura-browser` and `obscura_cookie_sync.py` (adapted) | Apache-2.0 | Copyright (c) h4ckf0r0day and Obscura contributors. See `licenses/obscura-LICENSE.txt`. |
| `openspec` and its 12 workflow skills | MIT | Copyright (c) FISSION AI INC. See `licenses/openspec-LICENSE.txt`. |

The defensive security subset is included for static review. Offensive-only classes and any material requiring a live target are not included.

## Repositories cloned by the installer

These are cloned into the AllForOne state directory when the matching profile or a full install is selected. They are not relicensed by AllForOne.

| Repository | License | Use |
|---|---|---|
| [miqdadbadjuber/anti-slop](https://github.com/miqdadbadjuber/anti-slop) | MIT | Qoder plugin installed when selected. |
| [andycungkrinx91/konoha](https://github.com/andycungkrinx91/konoha) | MIT | Reference clone; MCP runtime is manual. |
| [tradermonty/claude-trading-skills](https://github.com/tradermonty/claude-trading-skills) | MIT | Upstream tracking for the vendored subset. |
| [elementalsouls/Claude-BugHunter](https://github.com/elementalsouls/Claude-BugHunter) | MIT / CC BY 4.0 | Attribution for the earlier defensive review collection. The current guide is bundled locally. |
| [garrytan/gbrain](https://github.com/garrytan/gbrain) | MIT | Reference clone; runtime is not installed. |
| [apissaj/humanizer-id](https://github.com/apissaj/humanizer-id) | MIT | Upstream tracking for the vendored Humanizer ID skill pack. See `licenses/humanizer-id-LICENSE.txt`. |
| [nextlevelbuilder/ui-ux-pro-max-skill](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill) | MIT | Reference clone; the Qoder Marketplace plugin is the supported runtime. |
| [microsoft/amplifier-smart-tool-reality-check](https://github.com/microsoft/amplifier-smart-tool-reality-check) | MIT | Upstream tracking for the vendored `reality-check` skill. See `licenses/reality-check-LICENSE.txt`. |
| [obra/superpowers](https://github.com/obra/superpowers) | MIT | Reference clone; the Qoder Marketplace plugin is the supported runtime. |
| [homeassistant-ai/ha-mcp](https://github.com/homeassistant-ai/ha-mcp) | MIT | Reference clone only; requires Home Assistant and a token. |
| [google-research/paper-orchestra](https://github.com/google-research/paper-orchestra) | Apache-2.0 | Reference clone only. |
| [ruvnet/RuView](https://github.com/ruvnet/RuView) | MIT | Reference clone only; real sensing needs hardware. |
| [mavismmg/MFGAdaUnlock-RenoDx](https://github.com/mavismmg/MFGAdaUnlock-RenoDx) | MIT | Reference clone only; the released ReShade add-on is downloaded by the user, not redistributed. See `licenses/MFGAdaUnlock-RenoDx-LICENSE.txt`. |
| [ShyVortex/dlss-unlocked](https://github.com/ShyVortex/dlss-unlocked) | MIT | Reference clone only; the setup and standalone packages are downloaded by the user, not redistributed. See `licenses/dlss-unlocked-LICENSE.txt`. |
| [HKUDS/CLI-Anything](https://github.com/HKUDS/CLI-Anything) | Apache-2.0 | Upstream tracking for the vendored meta-skill; the hub package is installed by the user. See `licenses/cli-anything-LICENSE.txt`. |
| [toeverything/AFFiNE](https://github.com/toeverything/AFFiNE) | MIT (core) / separate backend and native licenses | Reference clone only; not vendored. |
| [mjmirza/app-store-compliance](https://github.com/mjmirza/app-store-compliance) | LicenseRef-OpenRoots-ORA-2.3 | Reference clone only; intentionally not vendored because ORA 2.3 restricts AI-training use and redistribution. |
| [zhouxiaoka/autoclip](https://github.com/zhouxiaoka/autoclip) | MIT | Upstream tracking for the adapted skill; the runtime is installed by the user. See `licenses/autoclip-LICENSE.txt`. |
| [NationalSecurityAgency/ghidra](https://github.com/NationalSecurityAgency/ghidra) | Apache-2.0 | Reference clone only; the official release is downloaded by the user, not redistributed. |
| [n8n-io/n8n](https://github.com/n8n-io/n8n) | Sustainable Use License (fair-code) | Reference clone only; never vendored. The license restricts use to internal, personal, or non-commercial purposes, and `.ee` files require an enterprise license. |
| [janestreet/agent_skills](https://github.com/janestreet/agent_skills) | MIT | Upstream tracking for the vendored `socratic-tutor` skill. See `licenses/janestreet-agent-skills-LICENSE.txt`. |
| [QoderAI/better-harness](https://github.com/QoderAI/better-harness) | MIT | Reference clone only. Qoder Desktop bundles an entry point; the standalone CLI is the npm package `@qoder-ai/better-harness`, not redistributed here. |
| [QoderAI/Qoderian](https://github.com/QoderAI/Qoderian) | MIT (portions derived from Claudian, MIT) | Reference clone only. The Obsidian plugin is installed by the user from Obsidian's community list or a GitHub release, not redistributed here. |
| [mattpocock/skills](https://github.com/mattpocock/skills) | MIT | Upstream tracking for three adapted skills (`grilling`, `codebase-deepening`, `writing-for-agents`). See `licenses/mattpocock-skills-LICENSE.txt`. |
| [bmad-code-org/BMAD-METHOD](https://github.com/bmad-code-org/BMAD-METHOD) | MIT | Reference clone only. The BMad v7 skills are installed by the user with `npx bmad-method` or `npx skills add`; no BMad code is vendored. |

## Bundled references (not cloned)

These repositories are registered for update tracking. Their skills or knowledge are bundled in AllForOne; the installer does not clone them.

| Repository | License | Use |
|---|---|---|
| [thesysdev/openui](https://github.com/thesysdev/openui) | MIT | Knowledge and skill bundled; upstream is not cloned. |
| [Fission-AI/OpenSpec](https://github.com/Fission-AI/OpenSpec) | MIT | The 13 OpenSpec workflow skills are vendored with attribution; the CLI is installed by the user from npm and the upstream is not cloned. |
| [andrewyng/openworker](https://github.com/andrewyng/openworker) | MIT | `openworker-harness-builder` vendored; desktop app installed by the user. |
| [Infisical/infisical](https://github.com/Infisical/infisical) | MIT core; `ee/` directories have a separate enterprise license | Reference and skill only; `ee/` code is never vendored. |
| [VoltAgent/awesome-design-md](https://github.com/VoltAgent/awesome-design-md) | MIT repository; each DESIGN.md uses the getdesign.md License | Fetched per project by the user; the files are not republished or used for model training. |
| [cathrynlavery/diagram-design](https://github.com/cathrynlavery/diagram-design) | MIT with third-party asset licenses | `diagram-design` vendored with the upstream third-party notices. |
| [yc-software/qm](https://github.com/yc-software/qm) | MIT | Deployment reference and skill; the CLI runs on demand and no server is deployed. |
| [withabdul/eling](https://github.com/withabdul/eling) | Apache-2.0 | `eling` skill and knowledge vendored with attribution; the memory-engine CLI is installed by the user. |
| [mondoohq/skillcheck](https://github.com/mondoohq/skillcheck) | Apache-2.0 | The `ai-hulud-defense` skill and knowledge reference this scanner; the CLI is installed by the user. |
| [claude-world/claude-skill-antivirus](https://github.com/claude-world/claude-skill-antivirus) | MIT | The `ai-hulud-defense` skill and knowledge reference this scanner; the CLI is installed by the user. |
| [snyk/agent-scan](https://github.com/snyk/agent-scan) | Apache-2.0 | The `ai-hulud-defense` skill and knowledge reference this scanner; the CLI is installed by the user and needs a Snyk API token. |
| [NMitchem/SkillScan](https://github.com/NMitchem/SkillScan) | MIT | The `ai-hulud-defense` skill and knowledge reference this scanner; the CLI is installed by the user. |

## Roblox upstreams

These repositories informed the Roblox skills and knowledge documents. No third-party Roblox skill text is vendored in AllForOne; the three AllForOne Roblox skills are original summaries that cite these sources.

| Repository | License | Use |
|---|---|---|
| [TabooHarmony/roblox-brain](https://github.com/TabooHarmony/roblox-brain) | MIT | Reference skill pack. |
| [MSayib/roblox-dev-skill](https://github.com/MSayib/roblox-dev-skill) | MIT | Reference skill. |
| [EL4CTEO/roblox-skills](https://github.com/EL4CTEO/roblox-skills) | MIT | Reference skill pack. |
| [AshExplained/roblox-skills](https://github.com/AshExplained/roblox-skills) | MIT | Reference skill pack. |
| [Valentindghjg/roblox-game-template](https://github.com/Valentindghjg/roblox-game-template) | MIT | Reference template and skill pack. |
| [RoDesignerAI/roblox-skills](https://github.com/RoDesignerAI/roblox-skills) | MIT | Reference asset and UI skill pack. |
| [KanzeroG/rojo-roblox-skill](https://github.com/KanzeroG/rojo-roblox-skill) | Do Whatever, Honestly (v1) | Reference Rojo skill. |
| [MarkRuiz00/RbxUiStudio](https://github.com/MarkRuiz00/RbxUiStudio) | MIT | Reference UI skill, editor, and MCP server. |
| [ifBars/blender-agent-studio](https://github.com/ifBars/blender-agent-studio) | MIT | Reference Blender skill pack. |
| [greedychipmunk/agent-skills](https://github.com/greedychipmunk/agent-skills) | MIT | Reference skill library with a Roblox entry point. |
| [gamedev-skills/awesome-gamedev-agent-skills](https://github.com/gamedev-skills/awesome-gamedev-agent-skills) | Apache-2.0 | Reference cross-engine skill library. |
| [Chrrxs/robloxstudio-mcp](https://github.com/Chrrxs/robloxstudio-mcp) | MIT | Reference MCP server and Studio plugin; installed by the user. |
| [rojo-rbx/rojo](https://github.com/rojo-rbx/rojo) | MPL-2.0 | Reference tool; installed from the official release, not redistributed. |

## Media

The README uses two pieces of fan media:

- `assets/banner.png` and `assets/logo.png`, edited from “Armored All Might vs. All For One” on the My Hero Academia Fandom wiki: <https://static.wikia.nocookie.net/bokunoheroacademia/images/0/0e/Armored_All_Might_Vs._All_For_One.png>. The edit adds a dark gradient, a split accent line, the ALL FOR ONE wordmark, and a square crop.
- A GIF embedded from Tenor: <https://media.tenor.com/04fBdqc9oAkAAAAC/mha-my-hero-academia.gif>.

Character and footage rights belong to Kohei Horikoshi / Shueisha / Bones. The media is used for identification and is not covered by the PolyForm Noncommercial license. If the rights holder objects, the media will be removed.

## Community skills

Some skills were adapted from the public agent-skill ecosystem. If you recognize your work and the attribution is incomplete, open an issue with the source and license, and it will be corrected or removed.
