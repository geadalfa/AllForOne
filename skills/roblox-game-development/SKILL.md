---
name: roblox-game-development
description: Build, review, and ship Roblox experiences end to end with Roblox Studio, Luau, server-authoritative systems, Rojo, Studio MCP automation, playtesting, and the 2026 publishing gates. Use for any Roblox game plan, prototype, script, refactor, security review, or release.
---

# Roblox Game Development

Use this skill when the task touches a Roblox experience: a new game or prototype, a Luau system, a data or economy design, a security review, a playtest, or a release decision.

## Non-negotiables

1. **Server authority.** The client sends intent; the server validates distance, cooldown, ownership, currency, and state. Never trust a client-supplied price, reward, stat, or teleport target.
2. **Persistent data is a transaction.** Use `DataStoreService` with `UpdateAsync`, retry with backoff, save on `PlayerRemoving` and `BindToClose`, and use session locking through ProfileStore or an equivalent module. Never overwrite a profile with a stale in-memory copy.
3. **Remote contracts are APIs.** Validate every argument type and range, rate-limit per player, and keep one documented contract per remote. Prefer `RemoteEvent` for fire-and-forget and `RemoteFunction` only when a response is required.
4. **Mobile first.** Most players are on phones. Test the HUD, text size, tap targets, and camera at phone resolution before polishing desktop.
5. **Measure, then optimize.** Use MicroProfiler, script profiler, and memory breakdown from Studio MCP or the Studio tools. Do not guess at a bottleneck.
6. **No hidden client code paths.** Client scripts may present state and request actions; they must not decide rewards, damage, or ownership.

## Default stack

| Layer | Choice | Notes |
| --- | --- | --- |
| Editor | Roblox Studio 0.749+ | Required for playtest, uploads, and the built-in MCP proxy. |
| Language | Luau | Typed Luau, `task` library, strict mode on new modules. |
| File workflow | Rojo 7.7+ | `src/server`, `src/client`, `src/shared`; sync into Studio. |
| Packages | Wally | Pin versions; avoid unmaintained packages. |
| Studio automation | Built-in Studio MCP | `StudioMCP.exe --stdio`; script edits, Luau eval, playtest, screenshots, input, asset generation. |
| Runtime debugging | robloxstudio-mcp (Chrrxs) | Live server/client eval, multiplayer playtests, profilers, memory breakdown. Optional but recommended for debugging. |
| Optional | roblox-ts + Flamework | Only when the team already uses TypeScript. |

## Workflow

### 1. Intake

Write down, before code:

- the core loop in one sentence;
- the target device and age band;
- the server size and whether multiplayer is required;
- the progression and monetization source;
- the first 10 minutes of play;
- what is explicitly out of scope for the first slice.

### 2. Vertical slice

Build one playable loop end to end: spawn, one action, one reward, one save, one UI, one failure state. Do not build a framework before the slice is playable.

### 3. Systems

Implement systems behind clear modules:

- player lifecycle and character spawning;
- data/profile persistence;
- currency and inventory with server-owned ledgers;
- match or session flow;
- UI state driven by server events;
- analytics events named before the economy ships.

### 4. Content and feel

Add assets, animation, audio, and VFX only after the loop is fun without them. Use the `roblox-asset-production` skill for the asset pipeline and budgets.

### 5. Hardening

- Exploit review: every remote, every client-writable value, every teleport, every purchase.
- Data-loss review: rejoin during a transaction, server shutdown, failed save, version migration.
- Performance review: server CPU per player, replication bandwidth, instance count, particle and texture cost.
- Mobile pass: safe areas, touch controls, readability, low-end device profile.

### 6. Release

Follow the current publishing gates in `roblox_game_development_stack.md`, then run the checklist below.

## Publishing gates (verified November 2026)

Roblox changed publishing rules on 19 May 2026:

- **Personal use:** anyone may publish a game for personal use.
- **16+ and Trusted Friends:** the owner needs an age check, an account in good standing, and an account at least two days old.
- **All ages:** the owner also needs ID verification, 2FA, and an active Roblox Plus or Premium subscription, **or** the one-time refundable 1,000 Robux per-game publishing fee; the game must pass the new evaluation process before it reaches users under 16.

Groups are judged by the group owner. Check the live eligibility page before promising a launch date: `https://create.roblox.com/settings/eligibility/publishing-permissions`.

## Project layout

```text
src/
  server/      server scripts and services
  client/      local scripts and controllers
  shared/      modules, types, remotes contracts, config
assets/        source art, audio, and exported models
tests/         headless or in-Studio checks
default.project.json
wally.toml
```

## Verification checklist

- [ ] The core loop is playable from a fresh server with no admin commands.
- [ ] Rejoining restores the correct state; a failed save cannot erase progress.
- [ ] Every remote rejects malformed and out-of-range input.
- [ ] The server owns all currency, inventory, rewards, and damage.
- [ ] Phone layout has no clipped text and all primary actions are reachable.
- [ ] MicroProfiler shows no unexplained spike during the busiest minute.
- [ ] Analytics events fire once and use bounded string values.
- [ ] The place saves through `save_place`; publishing is a separate, reviewed action.
- [ ] The publishing tier and all-age requirements are confirmed for the owner account.

## References

- `roblox_asset_creation_pipeline.md` for meshes, UI, audio, and store art.
- `roblox_agent_tooling_and_mcp.md` for Studio MCP, Chrrxs, and Rojo commands.
- `roblox_game_development_stack.md` for the ecosystem map and publication rules.