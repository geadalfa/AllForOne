# Roblox Agent Tooling and MCP

Verified 2026-12-05 with a live Studio 0.749 install, a built-in MCP handshake, and a Chrrxs v3.6.0 handshake.

## Purpose

Explain how an AI coding agent can inspect and change a live Roblox Studio session, run playtests, and keep a filesystem project in sync, without exposing secrets or corrupting a place.

## The two servers

### Built-in Studio MCP

- Binary: `StudioMCP.exe` inside the active `C:\Program Files\Roblox\Versions\<version>` folder.
- Transport: stdio. It is a proxy between the MCP client and the open Studio session.
- Enable in Studio: **Assistant → … → Manage MCP Servers → Enable Studio as MCP server**.
- Stable client command on Windows: `cmd.exe /c %LOCALAPPDATA%\Roblox\mcp.bat`.
- If `mcp.bat` is absent, create a wrapper that finds the newest `StudioMCP.exe` and runs it with `--stdio`.

Handshake probe:

```text
initialize → {"serverInfo":{"name":"RobloxStudio","version":"1.0.0"}}
```

Tools, grouped by job:

| Job | Tools |
| --- | --- |
| Scripts | `script_read`, `multi_edit`, `script_search`, `script_grep` |
| Data model | `search_game_tree`, `inspect_instance`, `subagent explore` |
| Luau | `execute_luau` in Edit, Client, or Server context |
| Playtest | `start_stop_play`, `get_studio_state`, `get_console_output`, `subagent playtest` |
| Observation | `screen_capture`, video capture during playtest |
| Input | `character_navigation`, `user_keyboard_input`, `user_mouse_input` |
| Generation | `generate_mesh`, `generate_material`, `generate_animation`, `generate_avatar`, `generate_procedural_model` |
| Assets | `search_asset`, `insert_asset`, `upload_image`, `store_image` |
| Save | `save_place` (never publishes) |
| Multi-instance | `list_roblox_studios`, `studio_id` on every call |

### robloxstudio-mcp (Chrrxs)

- Package: `@chrrxs/robloxstudio-mcp`, verified version 3.6.0.
- Transport: stdio server plus a local HTTP bridge for the Studio plugin.
- Default bridge: `127.0.0.1:58741`.
- Auth token: `%USERPROFILE%\.robloxstudio-mcp\auth-token`. Treat it as a secret.
- Studio plugin: `MCPPlugin.rbxmx` in `%LOCALAPPDATA%\Roblox\Plugins`. Restart Studio after installing or updating.
- Place requirement: **Experience Settings → Security → Allow HTTP Requests**.
- Client command: `cmd.exe /c npx -y @chrrxs/robloxstudio-mcp@latest --auto-install-plugin`.

Tools, grouped by job:

| Job | Tools |
| --- | --- |
| Inspect | `get_place_info`, `get_project_structure`, `search_objects`, `get_instance_properties`, `grep_scripts` |
| Scripts | `get_script_source`, `set_script_source`, `edit_script_lines`, `insert_script_lines`, `delete_script_lines`, `find_and_replace_in_scripts` |
| Luau runtime | `execute_luau`, `eval_server_runtime`, `eval_client_runtime` |
| Playtest | `solo_playtest`, `multiplayer_playtest`, `get_runtime_logs`, `breakpoints` |
| Observe | `capture_screenshot`, `capture_video`, `selection`, `capture_device_matrix` |
| Performance | `capture_script_profiler`, `capture_micro_profiler`, `get_memory_breakdown`, `get_scene_analysis` |
| Assets | `search_assets`, `get_asset_details`, `get_asset_thumbnail`, `preview_asset`, `insert_asset`, `upload_asset`, `generate_model`, `export_rbxm`, `import_rbxm` |
| Input | `simulate_keyboard_input`, `simulate_mouse_input` |
| Settings | `manage_instance`, `manage_experience`, `manage_monetization`, `set_device_simulator`, `set_network_profile` |
| Status | `get_connected_instances`, `get_request_status` |

Use the built-in server for authoring. Use Chrrxs for runtime evidence, multiple clients, performance captures, and experience settings.

## Safety model

- **Explicit targets.** Built-in calls take `studio_id`; Chrrxs calls take `instance_id` from `get_connected_instances`.
- **Read before write.** Inspect the tree and the current source first.
- **Revision checks.** Pass `expected_revision` when a write tool accepts it; pass `operation_id` for retry-safe writes.
- **No blind retries.** A timeout is not proof of failure. Query `get_request_status` with the request ID.
- **Save, not publish.** `save_place` creates a version. Publishing is a separate, human-approved action with eligibility checks.
- **Untrusted assets.** Preview, strip scripts, then insert. Generated assets are still assets: budget and inspect them.
- **Secrets.** Never paste Open Cloud keys, bearer tokens, or private paths into a place, a prompt, or a public repository.

## Rojo

Rojo turns the filesystem into the source of truth.

```bash
rojo init
rojo serve
rojo build -o build/game.rbxlx
rojo sourcemap -o sourcemap.json
```

- Install `Rojo.rbxm` in `%LOCALAPPDATA%\Roblox\Plugins`.
- Keep `default.project.json` explicit for `src/server`, `src/client`, `src/shared`, and `assets`.
- Commit `wally.toml` and the lock file; use Wally for packages.
- Do not edit the same script in Studio and on disk without deciding the direction of sync first.

## Multi-agent rules

- One agent owns one place at a time.
- Two agents may read the same place only with an explicit read-only boundary.
- A migration, a publish, or a destructive bulk edit needs a human approval step.
- Keep a short operation log: target instance, tool, revision, result, and artifact path.

## Failure handling

| Symptom | Check | Fix |
| --- | --- | --- |
| `mcp.bat` not found | Studio version folder | Recreate the stable wrapper; verify `StudioMCP.exe` exists |
| Handshake fails | Client command and path | Run the probe; confirm stdio and `--stdio` |
| Built-in tools empty | Studio MCP setting | Enable Studio as MCP server; keep Studio open |
| Chrrxs waits for plugin | Plugin folder and Studio restart | Install `MCPPlugin.rbxmx`; restart Studio |
| Chrrxs connects but calls time out | HTTP bridge, token, place security | Check `127.0.0.1:58741`, the auth token, and Allow HTTP Requests |
| Long Chrrxs call pending | Request ID | Poll `get_request_status`; do not repeat the write |
| Multiple Studio windows confused | Instance list | Call `list_roblox_studios` or `get_connected_instances` and target explicitly |

## Verified references

- Built-in MCP documentation: https://create.roblox.com/docs/studio/mcp
- Assistant skills: https://create.roblox.com/docs/assistant/skills
- Chrrxs server: https://github.com/Chrrxs/robloxstudio-mcp
- Rojo: https://github.com/rojo-rbx/rojo
- Rojo plugin release: https://github.com/rojo-rbx/rojo/releases
- Roblox Studio download: https://www.roblox.com/download/studio