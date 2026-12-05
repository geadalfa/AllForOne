# QM: Multiplayer Agent Harness for Teams

Source: yc-software/qm · MIT · verified 2026-12-05 · `main` HEAD `5a7cfdd2b23c` · about 316 MB checkout
Repository: https://github.com/yc-software/qm · Docs: https://labs.ycombinator.com/qm/ · npm CLI: `@yc-software/qm` (0.1.18 observed)

## What it is

QM is a multiplayer agent harness for teams, available in Slack and on the web. It runs in the operator's cloud with the operator's models and keys. Each person and each room gets its own scoped memory, files, keychain view, permissions, crons, web apps, and durable sandbox. Agents are always on and continue on schedules and webhooks.

## Why it matters

- It is designed for teams, not a single personal assistant.
- It separates personal and shared scopes while keeping one identity across Slack and web.
- It supports background work, shared skills, internal web apps, and per-scope sandboxes.
- It is self-hosted, so model and data choices stay with the operator.

## Architecture

- Postgres stores sessions, memory, and the queue.
- A headless core owns the API, identity, policy, scheduler, and agent loop.
- The agent loop uses Pi and can switch models across providers.
- Each scope gets a durable sandbox with its files, tools, and logged-in services.
- Slack is an optional in-process plugin; the web UI is a static release that `qm ui publish` can update without restarting core.

## Deployment CLI (verified from `cli/README.md`)

Docker test drive:

```text
npm exec --yes --package=@yc-software/qm@latest -- qm init . --org <org> --target docker
npm install
npm exec qm -- setup
npm exec qm -- check
npm exec qm -- plan
npm exec qm -- up --yes
npm exec qm -- admin-login
```

Render:

```text
npm exec qm -- init . --org <org> --target render --repo <url> --branch <branch>
npm install
npm exec qm -- setup
npm exec qm -- check
npm exec qm -- plan
npm exec qm -- up
npm exec qm -- check --live
```

The CLI deploys long-running services. It is not the runtime. Docker serves the web UI and sign-in at `http://localhost:8082` and the API at `http://localhost:8080` for a local test drive.

## Verified behavior

- The README documents the team model, Slack and web surfaces, admin controls, shared skills, background work, and the Postgres-backed architecture.
- The README states Node 24.15+ for the core and the npm package lists Node 24+ for the CLI.
- The CLI README documents `init`, `setup`, `check`, `plan`, `up`, `admin-login`, `check --live`, and `ui publish`.
- Deployment targets include Docker, Fly, AWS, Render, DigitalOcean, E2B, and Superserve.
- No QM instance was deployed during verification.

## Security and secrets

- Keep model keys, Slack credentials, and database URLs in the deployment secret mechanism.
- `ADMIN_GRANTS` defines the first administrator and the allowed email gate.
- Unattended runs do not self-approve. Their requests wait for a human.
- Each scope has its own sandbox; verify the backend you enable.
- Never commit a populated `qm.config.jsonc` or `.env`.

## Limitations

- It is a server product, not a desktop assistant. It needs Postgres and an operator.
- Slack deployment needs a Slack app and credentials.
- Hosted targets cost money; run a plan and cost review before `up`.
- The codebase is heavy; use the published CLI and deployment templates instead of a source fork unless customization requires it.
- The project is young; pin a version and read the release notes.

## How the assistant should use it

- Use the `qm-team-agent-harness` skill.
- Start with the Docker target only when the user wants a local test drive.
- Never deploy to a cloud target without explicit approval and a cost estimate.
- Treat it as reference architecture for team-scoped agents and sandboxes.

## References

- https://github.com/yc-software/qm
- https://github.com/yc-software/qm/blob/main/cli/README.md
- https://labs.ycombinator.com/qm/
- https://github.com/yc-software/qm/blob/main/LICENSE