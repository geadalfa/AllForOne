---
name: roblox-studio-automation
description: Connect AI agents to Roblox Studio safely with the built-in Studio MCP proxy, robloxstudio-mcp (Chrrxs), and Rojo. Covers setup, tool selection, playtest loops, file sync, multi-instance targeting, and failure recovery. Use when automating Studio edits, playtests, screenshots, or Rojo builds.
---

# Roblox Studio Automation

Use this skill when an agent needs to inspect or change a live Roblox Studio session, run a playtest, or keep a filesystem project in sync.

## Two servers, different jobs

| Server | Transport | Best for |
| --- | --- | --- |
| Built-in Studio MCP (`StudioMCP.exe --stdio`) | stdio proxy to Studio | Script read/edit, Luau in Edit/Client/Server, playtest, screenshots and video, input simulation, asset generation, save place, documentation lookup |
| robloxstudio-mcp (Chrrxs) v3.6+ | stdio server + local HTTP bridge to a Studio plugin | Live runtime eval, breakpoints, solo and multiplayer playtests, profilers, memory breakdown, asset catalog, monetization and experience settings |

Use the built-in server for general authoring. Use Chrrxs when you need runtime evidence, multiple clients, performance captures, or experience settings.

## Built-in Studio MCP setup (Windows)

1. Confirm Studio is installed and open.
2. Enable the server in Studio: **Assistant → … → Manage MCP Servers → Enable Studio as MCP server**.
3. Point the client at the stable launcher:

```json
{
  "mcpServers": {
    "Roblox_Studio": {
      "command": "cmd.exe",
      "args": ["/c", "%LOCALAPPDATA%\\Roblox\\mcp.bat"]
    }
  }
}
```

When `mcp.bat` is missing, create a stable wrapper that finds the newest `StudioMCP.exe` under `C:\Program Files\Roblox\Versions` and runs it with `--stdio`. Do not pin a version hash: Studio updates replace it.

```bat
@echo off
setlocal EnableExtensions
set "MCP_EXE="
for /f "delims=" %%D in ('dir /b /ad /o-d "C:\Program Files\Roblox\Versions" 2^>nul') do (
  if not defined MCP_EXE if exist "C:\Program Files\Roblox\Versions\%%D\StudioMCP.exe" set "MCP_EXE=C:\Program Files\Roblox\Versions\%%D\StudioMCP.exe"
)
if not defined MCP_EXE exit /b 1
"%MCP_EXE%" --stdio
```

Verify the proxy without Studio UI:

```bash
printf '%s\n' '{"jsonrpc":"2.0","id":1,"method":"initialize","params":{"protocolVersion":"2025-06-18","capabilities":{},"clientInfo":{"name":"probe","version":"0.1"}}}' \
  | cmd /c "%LOCALAPPDATA%\Roblox\mcp.bat"
```

A valid response contains `serverInfo.name = RobloxStudio`.

## robloxstudio-mcp (Chrrxs) setup

```bash
npx -y @chrrxs/robloxstudio-mcp@latest --auto-install-plugin
```

Or register it in the client:

```json
{
  "mcpServers": {
    "robloxstudio-mcp": {
      "command": "cmd.exe",
      "args": ["/c", "npx", "-y", "@chrrxs/robloxstudio-mcp@latest", "--auto-install-plugin"]
    }
  }
}
```

Requirements:

- The Studio plugin must be installed in `%LOCALAPPDATA%\Roblox\Plugins` (`.rbxmx`). Restart Studio after installing or updating.
- The place must allow HTTP requests: **Experience Settings → Security → Allow HTTP Requests**.
- The server binds a local HTTP bridge (default `127.0.0.1:58741`) and stores a bearer token under `%USERPROFILE%\.robloxstudio-mcp\auth-token`. Treat the token as a secret and never paste it into a place, a prompt, or a public repository.
- One agent session should own the server; multiple clients sharing one instance is supported by the server’s instance targeting rules.

## Built-in tool map

| Goal | Tools |
| --- | --- |
| Read and edit scripts | `script_read`, `multi_edit`, `script_search`, `script_grep` |
| Explore the data model | `search_game_tree`, `inspect_instance`, `subagent explore` |
| Run code | `execute_luau` with `datamodel_type` Edit, Client, or Server |
| Playtest | `start_stop_play`, `get_studio_state`, `get_console_output`, `subagent playtest` |
| Observe | `screen_capture`, video recording during playtest |
| Drive the player | `character_navigation`, `user_keyboard_input`, `user_mouse_input` |
| Generate assets | `generate_mesh`, `generate_material`, `generate_animation`, `generate_avatar`, `generate_procedural_model` |
| Assets | `search_asset`, `insert_asset`, `upload_image`, `store_image` |
| Save | `save_place` (never publishes) |
| Multiple Studio windows | `list_roblox_studios`, pass `studio_id` on every call |

## Safe automation loop

1. **Inspect first.** Read the tree, the relevant scripts, and the current properties. Do not edit blind.
2. **Plan the smallest change.** One system or one behavior per pass.
3. **Edit through the narrowest tool.** `multi_edit` or `edit_script_lines` for focused changes; whole-source replacement only when intended.
4. **Playtest.** Start a solo session, reproduce the action, read output, capture a screenshot, then stop.
5. **Use evidence.** A green console is not proof that gameplay works. Check state, logs, and pixels.
6. **Save, never publish.** `save_place` creates a version; publishing is a human decision with the publishing gates applied.
7. **Record the revision.** For Chrrxs writes that accept `expected_revision` or `operation_id`, pass them so stale or repeated writes are refused.

## Rojo workflow

```bash
rojo init
rojo serve
rojo build -o build/game.rbxlx
rojo sourcemap -o sourcemap.json
```

- Install `Rojo.rbxm` in `%LOCALAPPDATA%\Roblox\Plugins`, or use the Rojo plugin bundled with the release.
- Keep `default.project.json` small and map `src/server`, `src/client`, `src/shared` explicitly.
- Use Wally for packages; commit `wally.toml` and the lock file.
- Treat the filesystem as the source of truth. Do not edit the same script in Studio and on disk without syncing one direction first.

## Multi-instance and multi-client rules

- Every built-in tool call takes a `studio_id`; list instances first and target explicitly.
- For Chrrxs, call `get_connected_instances` and pass the returned instance ID; role-suffixed IDs select a server or a client.
- Do not run two agents against the same place without an ownership rule. Conflicting writes are the most common cause of lost work.

## Security and failure handling

- Open Cloud API keys: use the minimum scopes, store them outside the place, and rotate them if exposed.
- Untrusted Creator Store assets: preview, strip scripts, then insert.
- Plugin supply chain: prefer signed or source-available plugins; never run an obfuscated plugin with place access.
- `mcp.bat` missing: create the stable wrapper above and verify the handshake.
- Studio not connected: confirm Studio is open, the MCP setting is enabled, and the plugin shows Connected; restart Studio after plugin changes.
- Chrrxs connects but tools time out: check the local bridge port, the auth token, and whether the place allows HTTP requests.
- A long Chrrxs call returns pending: poll `get_request_status` with its request ID; never repeat the write.

## Done criteria

- [ ] The client handshake returns the expected server name and version.
- [ ] Studio is open and the plugin or built-in server reports connected.
- [ ] A read-only tool call succeeds before any write.
- [ ] A playtest starts, produces logs or a screenshot, and stops cleanly.
- [ ] The place is saved as a new version, not published.
- [ ] No token, API key, or private path appears in the place or in the chat transcript.