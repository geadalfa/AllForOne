# Roblox Game Development Stack

Verified 2026-12-05 against Roblox documentation, release metadata, and a clean Windows install.

## What this is

A practical map of the tools, rules, and workflow for building a Roblox experience with an AI coding agent. It covers the engine, the external toolchain, the two MCP servers that connect agents to Studio, and the publishing gates that apply in 2026.

## Platform model

- **Roblox Studio** is the editor. It runs on Windows and macOS. The installed build used for this document is `0.749.0.7491426`.
- **Luau** is the language. It is Lua with typing, performance work, and sandboxed APIs.
- **Experiences are server-authoritative.** The client renders and sends intent; the server owns state, currency, damage, inventory, and persistence.
- **Publishing is account-bound.** A game belongs to a user or a group, and the owner’s eligibility is checked on every publish.
- **Assets come from the Creator Store, uploads, or generation.** Every imported asset must be license-checked and script-audited.

## Toolchain

| Tool | Verified version | Role |
| --- | --- | --- |
| Roblox Studio | 0.749.0.7491426 | Editor, playtest, uploads, built-in MCP proxy |
| Rojo | 7.7.1 | Filesystem project sync and place builds |
| Wally | 0.3.2 | Package manager for Luau projects |
| roblox-ts | 3.0.0 | Optional TypeScript-to-Luau compiler |
| Built-in Studio MCP | `StudioMCP.exe` | stdio proxy for script edits, Luau, playtest, screenshots, input, asset generation |
| robloxstudio-mcp (Chrrxs) | 3.6.0 | Runtime eval, breakpoints, multiplayer playtests, profilers, memory, monetization |
| Blender | 4.x or 5.x | Mesh, rig, animation, and render pipeline |
| Roblox Blender plugin | Current release | Upload Blender assets through Open Cloud |

Optional helpers: Aftman or Rokit for toolchain pinning, Selene and Luau LSP for static checks, TestEZ for in-engine tests.

## Recommended workflow

1. **Define the loop.** One sentence, target device, server size, progression, and the first ten minutes.
2. **Build a vertical slice.** One action, one reward, one save, one UI, one failure state.
3. **Externalize the code.** Move to Rojo early: `src/server`, `src/client`, `src/shared`, `assets`, `tests`.
4. **Automate the loop.** Connect Studio MCP, inspect, edit, playtest, screenshot, read logs, fix.
5. **Harden.** Exploit review, data-loss review, performance pass, mobile pass.
6. **Ship.** Apply the publishing gates, then monitor analytics and live operations.

## Publishing gates (effective 19 May 2026)

Roblox introduced three publishing levels. The owner’s eligibility is checked at publish time.

| Level | Requirements |
| --- | --- |
| Personal use | Any Roblox account may publish for personal use. |
| 16+ and Trusted Friends | Age check, account in good standing, account at least two days old. |
| All ages (including Roblox Kids and Roblox Select) | The above, plus ID verification, 2FA, and an active Roblox Plus or Premium subscription **or** a one-time refundable 1,000 Robux per-game fee. The game must also pass the new evaluation process. |

Additional facts:

- The 1,000 Robux fee is a one-time, refundable alternative to the subscription requirement for reaching all ages.
- For group-owned games, the group owner must meet the requirements.
- Games that meet the all-ages requirements are first trialed with age-checked users over 16. Roblox analyzes engagement signals and moderation reports, then opens the game to younger users when the evaluation passes.
- The old “Robux spent” requirement was removed. Premium remains accepted during the transition, but Roblox Plus is the long-term subscription path.
- Check the live eligibility page before planning a launch: `https://create.roblox.com/settings/eligibility/publishing-permissions`.

Sources: Roblox DevForum announcement, 13 April 2026; alternate requirements update, 11 May 2026.

## Data and economy rules

- Use `DataStoreService` with `UpdateAsync`, retries with backoff, `PlayerRemoving`, and `BindToClose`.
- Use a session-locking profile module (ProfileStore, or ProfileService in legacy projects) to prevent two servers writing the same profile.
- Keep a server-owned ledger for currency and inventory. The client displays values; it never authors them.
- Version your data schema and write a migration before changing saved shapes.
- Log economy events with bounded names and values. Never put free text or personal data in analytics fields.
- Test rejoin, shutdown, failed save, and duplicate purchase before launch.

## Security baseline

- Treat every remote as a public API: validate type, range, ownership, distance, cooldown, and rate.
- Keep secrets out of the place. Open Cloud keys live outside the project and use minimum scopes.
- Preview Creator Store assets and remove scripts before inserting them.
- Audit plugins before granting place access; obfuscated plugins are a supply-chain risk.
- Review teleports, trades, marketplace purchases, and admin commands as privileged paths.

## Asset pipeline summary

- Lock an art bible before producing assets.
- Blockout with primitives, validate scale against an R15 avatar, then model.
- Use the Studio MCP generation tools for blockouts and variants; use Blender for production meshes.
- Export with correct scale, axis, pivot, and collision; re-import into a fresh Studio session to verify.
- Build UI with scale-based layout and mobile-first constraints.
- Record the license and source for every asset.
- See `roblox_asset_creation_pipeline.md` for the full checklist.

## MCP and agent tooling

Two servers cover different needs:

- **Built-in Studio MCP** for authoring: scripts, Luau, playtest, screenshots, input, asset generation, save.
- **robloxstudio-mcp (Chrrxs)** for runtime evidence: server/client eval, breakpoints, multiplayer, profilers, memory, experience settings.

See `roblox_agent_tooling_and_mcp.md` for setup, tool maps, and failure handling.

## Skill packs used in this stack

| Pack | Role |
| --- | --- |
| TabooHarmony/roblox-brain | Curated, benchmarked Roblox knowledge skills |
| MSayib/roblox-dev-skill | Version-stamped Roblox and Luau expert skill |
| EL4CTEO/roblox-skills | Broad Roblox skill library with CI-checked Luau examples |
| AshExplained/roblox-skills | Full lifecycle skills from idea to live operations |
| Valentindghjg/roblox-game-template | Project template plus agent workflow skills |
| RoDesignerAI/roblox-skills | UI, effects, Blender export, store art |
| MarkRuiz00/RbxUiStudio | Roblox UI skill, editor, MCP server, and plugin |
| ifBars/blender-agent-studio | Blender modeling, validation, rendering, and simulation skills |
| greedychipmunk/agent-skills | General agent skills, including a Roblox entry point |
| gamedev-skills/awesome-gamedev-agent-skills | Cross-engine game development skills with Roblox coverage |

These packs are optional references. Their licenses stay with their authors; do not redistribute a pack without its license and attribution.

## Verified references

- Studio MCP: https://create.roblox.com/docs/studio/mcp
- Assistant skills: https://create.roblox.com/docs/assistant/skills
- Publishing requirements: https://devforum.roblox.com/t/new-publishing-requirements-evaluation-process-for-games/4573166
- Alternate requirements and fee: https://devforum.roblox.com/t/alternate-publishing-requirements-for-roblox-kids-and-select/4630944
- Rojo: https://github.com/rojo-rbx/rojo
- Chrrxs MCP: https://github.com/Chrrxs/robloxstudio-mcp
- Roblox Cube: https://github.com/Roblox/cube