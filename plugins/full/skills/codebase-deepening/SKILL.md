---
name: codebase-deepening
description: Survey a codebase for deepening opportunities — shallow modules turned into deep ones — present candidates in one HTML report, then interview the user through the chosen refactor. Use when the user asks where the codebase hurts, wants refactor candidates, says "improve architecture", "find refactor opportunities", "where is the complexity", or a feature run made the code harder to navigate. A survey, not a rescue; no code edits until a candidate is agreed.
---

# Codebase Deepening

Find where the code fights its readers, then deepen it: more behaviour behind a smaller interface. Deepening pays off twice: testability and navigability for humans and agents.

## Vocabulary (use these words, not synonyms)

- **Module**: any unit with an interface and an implementation (function, class, package, service).
- **Interface**: everything a caller must know — signature, invariants, ordering, errors.
- **Depth**: behaviour per unit of interface. Deep means a lot behind a small interface; shallow means the interface is nearly as complex as the implementation.
- **Seam**: a place where behaviour can be substituted without editing callers.
- **Adapter**: an implementation behind a seam. One adapter is a hypothetical seam; two make it real.
- **Leverage**: how much of the system a change reaches through one interface.
- **Locality**: how much of a change lives in one place. Bugs hide when related code is scattered.

In the report, do not substitute "component", "service", "boundary", or "API" for these terms.

## 1. Scope before scanning (YAGNI)

Deepening pays off where code changes. If the user named a module or pain point, take it. Otherwise walk recent history (`git log --oneline -n 200`) and weight the hot spots — the files and areas that keep appearing. Read the project glossary and ADRs first; do not re-propose what an ADR rejected unless the friction is real, and then say so explicitly.

## 2. Scan for friction

Dispatch a read-only sub-agent with fresh context. Walk the codebase organically and note where understanding falters:

- One concept requires bouncing between many small modules (no locality).
- Interfaces nearly as complex as their implementations (shallow).
- Pure functions extracted only for tests while real bugs live in how callers use them.
- Coupled modules leaking across seams.
- Untested code, or code hard to test through its current interface.

Apply the **deletion test** to each suspect: if deleting the module concentrates complexity, it is deep; if deletion only moves complexity around, it is shallow or worse.

## 3. Report candidates in one HTML file

Write one self-contained HTML file to the OS temp directory (`%TEMP%` on Windows, `/tmp` elsewhere), named `deepening-review-<timestamp>.html`. Never write it into the repo. Inline CSS and system fonts only, no network dependency; draw diagrams with inline SVG or CSS rather than a CDN renderer.

Each candidate card carries:

- Files involved.
- Problem: the friction, in the project's domain language.
- Solution in plain English.
- Benefits in terms of depth, locality, leverage, and testability.
- Before/after visual.
- Recommendation strength: `Strong`, `Worth exploring`, or `Speculative`.

End with a **Top recommendation** and a one-line reason. Open the file for the user (`start <path>` on Windows, `open` on macOS, `xdg-open` on Linux) and print its absolute path.

## 4. Deepen the chosen candidate

Do not design interfaces up front. Ask which candidate to explore, then run the `grilling` skill on it: constraints, seams, what sits behind the interface, which tests survive. Only after those decisions settle, write the interface (types, signatures, invariants) and the migration order. Keep execution behind `plan-first` or `zero-regression-refactoring`.

Side effects:

- Name the deepened module after a concept. If the term is missing, add it to the project glossary.
- When the user rejects a candidate for a durable reason, offer an ADR so future surveys do not re-suggest it.

## Guardrails

- A survey, not a rescue: do not untangle all the mud in one pass.
- No refactor edits during the survey phase.
- Do not re-litigate recorded ADRs; surface conflicts explicitly.
- Prefer deletion over abstraction; fewer concepts is also deeper.

_Informed by Matt Pocock's `codebase-design` and `improve-codebase-architecture` skills (mattpocock/skills, MIT) and John Ousterhout's A Philosophy of Software Design. See THIRD_PARTY_NOTICES.md._