# Infisical: Secrets, Certificates, and Agent Access

Source: Infisical/infisical · MIT core with separate `ee/` directories · verified 2026-12-05 · `main` HEAD `bcaa9eb00f76` · about 2.1 GB checkout
Repository: https://github.com/Infisical/infisical · Docs: https://infisical.com/docs

## What it is

Infisical is an open-source security infrastructure platform for secrets, certificates, key management, privileged access management, and AI agent access. It ships a dashboard, a CLI, SDKs, and self-hosting options.

## Why it matters

- It centralizes environment secrets with versioning, rotation, dynamic secrets, and leak detection.
- It can inject secrets into a process without modifying application code.
- It exposes a local secret scanner and a pre-commit hook.
- Its PAM workflows are designed to let agents reach databases, servers, and clusters without holding long-lived credentials.

## License boundary

- The root `LICENSE` states that content outside `ee/` directories is MIT Expat.
- Every `ee/` directory is governed by the enterprise license. An independent audit found the root pointer to `ee/LICENSE` stale and roughly 1,600 nested `ee/` paths without local license text. Treat every `ee/` path as unlicensed for redistribution.
- Do not copy `ee/` code into another repository, public or private.
- Reference-only integration is the safe default for this capability pack.

## Features verified from the README

- Secrets management: projects and environments, secret syncs, versioning, point-in-time recovery, rotation, dynamic secrets, sharing, Kubernetes operator, agent, honey tokens.
- Secret scanning: repository scanning for GitHub, GitLab, and Bitbucket; local scanning; pre-commit hook.
- Certificate management: private and external CA, lifecycle, discovery, syncs, code signing.
- KMS: keys, rotation, encrypt/decrypt, sign/verify, MAC, KMIP, Kubernetes encryption, Sigstore Cosign.
- PAM: policy-based access to critical infrastructure with approvals and session visibility.
- AI agent access: PAM for AI agents and a documented agent integration path.

## CLI install and use (verified 2026-12-05)

Installed on the Windows workstation: version 0.45.19 via `winget install infisical`.

Install options:

```text
winget install infisical
npm install -g @infisical/cli
```

Core commands:

```text
infisical --version
infisical login
infisical login status
infisical secrets-manager run --env dev -- <command>
infisical run --env dev -- <command>
infisical scan
infisical scan git-changes
```

The CLI help confirms `run` injects an environment's secrets as environment variables and that `scan` covers git history, directories, files, and uncommitted changes.

## Verified behavior

- The official install page lists winget, Scoop, npm, and Linux package managers.
- The official quickstart documents `infisical login`, `infisical login status`, and machine-identity login with `--method=universal-auth`.
- The local CLI reports version 0.45.19 and lists `login`, `scan`, and `secrets-manager`.
- No Infisical account, project, or secret was created during verification.

## Limitations

- The full platform is heavy to self-host; this pack does not deploy it.
- No official Infisical MCP server was verified on 2026-12-05. Do not invent one.
- The enterprise carve-out blocks redistribution of `ee/` code.
- A machine identity needs the correct domain for self-hosted or EU deployments.
- Secret scanning produces false positives; tune confidence or baselines rather than disabling the gate.

## How the assistant should use it

- Use the `infisical-secrets` skill.
- Never print or store secret values.
- Prefer machine identities with minimal scope for automation.
- Scan repositories before public release.
- Keep the capability reference-only; do not vendor Infisical source.

## References

- https://github.com/Infisical/infisical
- https://infisical.com/docs/cli/overview
- https://infisical.com/docs/cli/install
- https://infisical.com/docs/cli/usage
- https://infisical.com/docs/documentation/platform/pam/ai-agents/overview