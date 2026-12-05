---
name: qm-team-agent-harness
description: Use when deploying, evaluating, or operating QM, the multiplayer agent harness for teams with Slack and web surfaces. Plans a Postgres-backed self-host with per-scope sandboxes and verified qm CLI steps.
---

# QM Team Agent Harness

## When to activate

- A team wants an always-on agent that works in Slack channels and on the web with per-person and per-room memory.
- A self-hosted alternative to vendor-hosted team agents is required.
- An internal app, scheduled job, or webhook should run inside a scoped sandbox.
- Not for a single-user local assistant or a quick chat wrapper.

## Non-negotiables

- QM is a server deployment, not a desktop app. It needs Postgres, secrets, and an owner.
- Never run `qm up`, `qm deploy`, or any infrastructure mutation without explicit approval and a cost review.
- Keep model keys, Slack credentials, and database URLs in the deployment's secret mechanism, never in the repository.
- Set `ADMIN_GRANTS` deliberately. The first administrator controls organization policy.
- Do not present QM as a managed service. The repository ships a control-plane CLI and deployment templates; the operator owns the infrastructure.

## Workflow

1. Confirm the target and the owner. Choose `docker` for a local test drive, or `render`, `aws`, or `fly` for hosted deployments. The repository also documents DigitalOcean, E2B, and Superserve deployment paths.
   Completion: target, domain, and budget are written down.
2. Scaffold the deployment directory.
   - `npm exec --yes --package=@yc-software/qm@latest -- qm init . --org <org> --target docker`
   - Add `--repo <url> --branch <branch>` for Render.
   Completion: `qm.config.jsonc` and its deployment guide exist in the directory.
3. Install and configure.
   - `npm install`
   - `npm exec qm -- setup`
   Completion: `setup` asks for `ADMIN_GRANTS` and generates the sign-in secrets.
4. Validate before creating anything.
   - `npm exec qm -- check`
   - `npm exec qm -- plan`
   Completion: both commands pass and the plan shows the expected services.
5. Deploy, only after approval.
   - `npm exec qm -- up --yes`
   - `npm exec qm -- check --live`
   Completion: the live check passes; the web UI answers at the configured `publicUrl` (Docker default `http://localhost:8082`).
6. Sign in as the first administrator.
   - `npm exec qm -- admin-login`
   Completion: a sign-in link is issued and the admin can configure models and policies.

## Architecture

- Postgres stores sessions, memory, and the queue.
- A headless core owns the API, identity, policy, scheduler, and the agent loop.
- Each person, room, and project gets a scoped memory, files, keychain view, permissions, crons, web apps, and a durable sandbox.
- Slack is an optional in-process plugin; the web UI ships as a static release that `qm ui publish` can update.

## Failure modes

- Node below 24: the CLI refuses to run. The core badge states Node 24.15+.
- Missing Postgres: core cannot start. `DATABASE_URL` is mandatory.
- Wrong `publicUrl`: sign-in links point to the wrong host. Loopback HTTP is accepted only for local test drives.
- Slack misconfiguration: the plugin fails without valid app credentials.
- Upgrade of an old multi-container deployment: follow the documented `web-ui` and `portal` migration before `qm down` and `qm up`.

## References

- `knowledge/qm_multiplayer_agent_harness.md`
- https://github.com/yc-software/qm (MIT)
- https://labs.ycombinator.com/qm/