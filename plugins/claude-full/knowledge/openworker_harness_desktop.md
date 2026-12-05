# OpenWorker: Desktop Coworker and Harness SDK

Source: andrewyng/openworker · MIT · verified 2026-12-05 · `main` HEAD `83dc779b6e6f` · about 50 MB checkout
Repository: https://github.com/andrewyng/openworker · Product: https://openworker.com

## What it is

OpenWorker is two products in one repository:

1. **OpenWorker Desktop App**: an AI coworker for everyday work that runs on the user's machine, brings its own model key or a local model through Ollama, and connects to tools through MCP.
2. **OpenWorker Harness SDK**: a TypeScript SDK and Rust engine for building agentic desktop, web, and local apps with an agent loop, tool calls, approvals, streaming, and durable sessions.

The README states the desktop app is in open beta. The Windows build is not yet code-signed, so SmartScreen warns.

## Why it matters

- The governance model is explicit: approvals, an audit trail, earned autonomy, and a sandbox are architecture, not prompt instructions.
- The Harness SDK lets an application keep its own UI and lifecycle while the harness owns the agent loop.
- The repository ships an agent skill, `openworker-harness-builder`, that documents the SDK contract and examples for coding agents.

## Governance model

- **Hard floors**: dangerous and irreversible operations are always human-only.
- **Earned autonomy**: actions are approval-gated by default; one-off approvals can become standing rules or config allowlists, each revocable.
- **Audit trail**: every tool call is recorded with approval provenance and persisted with the conversation.
- **Sandbox**: commands and file tools can run in an NVIDIA OpenShell container, the macOS sandbox, or a hidden Windows local account that cannot see the user profile. The agent loop, model keys, and connectors stay outside the wall.

## Harness SDK

- TypeScript package: `@openworkerai/harness-sdk` (npm version observed 2026-12-05: 0.1.0-beta.6).
- TypeScript starts a managed Rust subprocess in Electron's main process or an application server.
- Browser and renderer code use the application's API or narrow IPC.
- Agent definitions are immutable within durable state. Changing instructions, tools, or approval mode requires a new agent name.
- The bundled skill covers SDK integration, tools, approvals, memory, Node scripts, runtime options, sub-agents, observability, desktop, web, and Railway deployment.

## Verified behavior

- The README documents the desktop download paths, model providers, MCP integrations, Slack delegation, scheduling, and approval model.
- The README documents the SDK package name and the governance model.
- `skills/openworker-harness-builder/SKILL.md` exists with front matter and references for the SDK.
- `skills/LICENSE` is MIT, Copyright (c) 2024 Andrew Ng, and is byte-identical to the root license according to an independent audit on 2026-12-05.
- No desktop app or SDK demo was installed or executed during verification.

## Limitations

- The Windows desktop build is unsigned and in beta.
- The desktop app is not installed by this knowledge pack. Installation is a user action from the official download page.
- The SDK is beta; pin versions and read the installed TypeScript declarations.
- Sandbox claims depend on the platform backend actually enabled. `workspace` mode is not an OS sandbox.

## How the assistant should use it

- Use the vendored `openworker-harness-builder` skill for integration work.
- Do not install the desktop app silently or run its installer without the user's explicit approval.
- Keep model keys in the trusted process; never in the renderer.
- For app packaging, test streaming, cancellation, restart, and the packaged runtime path.

## References

- https://github.com/andrewyng/openworker
- https://openworker.com
- https://github.com/andrewyng/openworker/blob/main/harness/README.md
- https://github.com/andrewyng/openworker/blob/main/LICENSE