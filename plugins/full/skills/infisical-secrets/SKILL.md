---
name: infisical-secrets
description: Use when managing secrets or .env values, injecting credentials into commands, scanning repositories for leaked secrets, or connecting an agent or CI job to Infisical. Produces a safe secret-handling workflow with the Infisical CLI.
---

# Infisical Secrets

## When to activate

- An application needs environment secrets without committing `.env` files.
- A command, test run, or MCP server needs credentials injected at runtime.
- A repository or working tree must be scanned for leaked secrets before a commit or release.
- An agent or CI job needs scoped machine-identity access.

## Non-negotiables

- Never print, log, or paste secret values. Show names and scopes only.
- Never place secrets in command arguments, source files, chat transcripts, or knowledge documents.
- Keep `INFISICAL_TOKEN` in the process environment. Do not write it to a repository file.
- Prefer short-lived machine identities over personal logins for automation.
- Do not claim an official Infisical MCP server. None was verified on 2026-12-05; use the CLI or the documented PAM access path.

## Workflow

1. Verify the CLI.
   - Check: `infisical --version` (verified 0.45.19 on 2026-12-05).
   - Install on Windows: `winget install infisical` or `npm install -g @infisical/cli`.
   Completion: the version command exits 0 from a clean shell.
2. Authenticate.
   - Interactive: `infisical login`.
   - Check: `infisical login status`.
   - Machine identity: `infisical login --method=universal-auth --client-id=<id> --client-secret=<secret> --silent --plain`, then store the result in `INFISICAL_TOKEN` for that process only.
   Completion: status reports the expected account or identity and domain.
3. Inject secrets into a command.
   - `infisical secrets-manager run --env dev -- <command>`
   - Short form accepted by the CLI: `infisical run --env dev -- <command>`
   Completion: the child process receives the variables; its output contains no secret values.
4. Scan before commit or release.
   - Working tree or path: `infisical scan`
   - Uncommitted changes only: `infisical scan git-changes`
   Completion: the scan exits 0 or every finding is resolved and documented.
5. For agent access, use a machine identity with the smallest project and environment scope. The PAM workflow can broker database, server, and cluster access without giving the agent long-lived credentials.
   Completion: the agent cannot read environments outside its assigned scope.

## Failure modes

- `401` or rejected token: the token expired or belongs to another domain. Re-authenticate; do not retry with the same value.
- Wrong instance: self-hosted and EU deployments need `INFISICAL_DOMAIN` or the `--domain` flag.
- Scan noise: raise `--confidence` or add a baseline instead of suppressing the gate.
- Secret leaked into a shell history or log: rotate it first, then remove the exposure.

## References

- `knowledge/infisical_secrets_platform.md`
- https://infisical.com/docs/cli/overview
- https://github.com/Infisical/infisical (MIT core; `ee/` directories are separate)