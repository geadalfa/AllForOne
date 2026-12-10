# Eling — Local-First Long-Term Memory Engine for AI Agents

Source: [withabdul/eling](https://github.com/withabdul/eling) · Author: withabdul · License: Apache-2.0 · Version: v0.5.4 · Verified: 2026-12-10 · Scope: public

## What it is

A single-binary Rust memory engine for AI coding agents (Antigravity, Codex CLI, Cursor, OpenCode, and Qoder through the Codex adapter). Every turn and tool receipt is stored verbatim in one local SQLite database, standing rules render into a compact `AGENTS.md` block, recall fuses three retrieval paths, and consolidation runs while the agent is idle. No cloud account, no per-message LLM write calls, no daemon.

The name is Javanese for "to remember / stay mindful".

## Why it matters

- Zero-LLM write path: an immutable verbatim ledger (L0) with ISO-8601 timestamps and SHA-256 hashes; writes cost $0 and complete in milliseconds.
- Three-path recall: FTS5 BM25, optional dense embeddings, and entity-graph traversal fused with Reciprocal Rank Fusion (k=20), Selective Query Expansion, and a literal grep fallback for symbols and error codes.
- Deterministic prompt blocks in strict order: standing rules, retrieved evidence, contested claims, recent raw turns, and an abstention guardrail.
- Hard-scrub forgetting: `eling forget` transactionally removes events, derived items with lineage repair, FTS5 rows, vectors, graph links, and the rules file.
- Spaces and governance: per-project scopes, Write-Single / Read-Merge team spaces, per-author trust decay, verifier-gated shared writes, anti-poisoning admission, and CONTESTED surfacing instead of last-write-wins.

## Key concepts

| Term | Meaning |
|---|---|
| L0 ledger | Immutable verbatim events with timestamp, SHA-256, and scope URI |
| L1 items | Curated `standing_rule`, `preference`, `semantic_fact`, `procedural_skill`, and episodic notes with `supersedes_id` and `source_event_ids` |
| Split plane | Raw capture (L0), curated memory (L1), and static rules (`AGENTS.md`) are separate layers |
| Fast-path directives | `Remember:` / `Always` / `I prefer` / `Ingat:` / `Selalu` / `Saya lebih suka` / `Lupakan` / `Forget` parsed on the hook path without an LLM |
| Sleep | One-shot detached consolidator under a PID+TTL lease: date anchoring, failure clustering, note folding, decay, vector backfill, then exit |
| Scope URI | `space:<space>/proj:<slug>`, defaulting to the personal space and the current project directory; `--all-projects` reads every project in the space |
| Delta injection | Injected record IDs are tracked per conversation so mid-turn reinjection is skipped |
| Fail-open hooks | Embedding timeouts fall back to FTS, graph, and grep instead of blocking the session |

## Workflow and architecture

- Write path: a turn or tool receipt enters `eling ingest` or the PostToolUse hook, appends to the L0 ledger without an LLM, then indexes FTS5 plus optional vectors and entity links.
- Recall path: `eling recall` or the pre-invocation hook pre-filters by scope, queries the three channels, fuses with RRF, applies SQE and the literal fallback, deduplicates, and renders chronological evidence.
- Idle path: the Stop hook or SessionStart above the unconsolidated-token watermark spawns one detached `eling sleep` run that curates L1 items and syncs the rules file.
- Governance: shared writes require verified provenance, ambiguous cross-author ties become CONTESTED, and `eling review`, `eling conflicts`, and `eling trust` expose history and provenance.

Source modules: `src/core` (domain, fast path, similarity), `src/store` (schema, events, items, search, forget, state), `src/retrieval` (RRF, expansion, rendering), `src/sleep` (orchestrator, curation, heuristics), `src/hooks` (harness adapters), and `src/mcp` (deprecated stdio fallback).

## Verified behavior

- `eling 0.5.4` installs a single binary under `~/.eling/bin/eling` and stores data in `~/.eling/memory.db`; `status --json` reports scopes, counts, and active providers.
- Hook smoke tests on macOS (2026-12-10) with Qoder/Codex-format payloads passed for session start, pre-invocation, post-tool-use, and stop; pre-invocation returned `hookSpecificOutput.additionalContext` containing retrieved evidence.
- `ingest --verified` wrote a scoped event, `recall` surfaced it, and `forget` deleted it (`deleted_events: 1`), returning the store to zero events.

## Limitations

- Benchmark numbers are self-published with committed receipts: LongMemEval-S R@5 99.6% hybrid and 98.0% FTS-only, 92.2% end-to-end QA, LoCoMo R@10 97.7%, and p50 recall of 10 ms FTS-only and 51 ms hybrid on LoCoMo. Treat them as reproducible author claims, not independent results.
- The default embedding provider is `none` (FTS-only). Hybrid recall requires Ollama, an OpenAI-compatible endpoint, or a local ONNX build.
- Harness adapters ship for Antigravity, Codex, and Cursor. Qoder works through the Codex adapter; Qoder does not auto-load `~/.eling/AGENTS.md`, so standing rules must be recalled explicitly when they must be applied.
- The legacy `eling mcp` server is deprecated in favor of CLI plus hooks plus the skill.
- Team spaces and author trust are single-machine features; there is no built-in sync server.
- `sleep --llm-fold` and semantic dedup are opt-in and call external LLMs when enabled.

## How to use it

- Use the `eling` skill for memory operations: `remember` for standing rules, preferences, and facts; `ingest` for raw notes; `recall`, `grep`, and `timeline` for evidence; `review`, `conflicts`, and `trust` for curation; `sleep` for consolidation; `forget` for permanent removal.
- Preview broad `forget` queries with `eling grep` first; forgetting is transactional and permanent.
- Prefer newer ISO-8601 and verified evidence; surface CONTESTED claims with author and timestamp instead of guessing.
- Keep the embedding provider at `none` unless a local endpoint is available, then run `eling sleep --reembed` after changing models.
- Update the binary with `eling update` (SHA-256 verified) and check the upstream changelog before adopting new releases.

## References

- Repository and docs: <https://github.com/withabdul/eling> (README, `docs/architecture.md`, `docs/retrieval-and-sleep.md`, `docs/spaces-and-governance.md`, `docs/cli-and-mcp.md`, `docs/configuration.md`, `docs/integrations.md`)
- Bundled skill: `skills/eling/SKILL.md` with `references/cli-reference.md` and `references/spaces-and-governance.md`
- Benchmarks: `docs/benchmarks/longmemeval/RESULTS.md`, `docs/benchmarks/locomo/RESULTS.md`, `docs/benchmarks/LATENCY.md`
- License and notice: `licenses/eling-LICENSE.txt`, `licenses/eling-NOTICE.txt`