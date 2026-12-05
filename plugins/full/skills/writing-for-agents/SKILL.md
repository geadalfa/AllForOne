---
name: writing-for-agents
description: Write or edit documents that agents consume — skills, AGENTS.md, CLAUDE.md, knowledge docs, and anything reached by a pointer. Use when creating or revising a skill, trimming a bloated instruction file, deciding what belongs behind a reference link, or when agent instructions are ignored. Covers context pointers, context versus cognitive load, progressive disclosure, completion criteria, leading words, and pruning.
---

# Writing For Agents

An agent follows the process a document encodes, not its prose. Every line spends attention; write for reliable execution, not for readers.

## Context pointers

A pointer names out-of-context material and encodes when to reach it. A skill description is a pointer; a line in `AGENTS.md` naming a doc is the same object. The pointer's wording, not its target, decides whether the material is ever used.

- Front-load the leading word; triggers live at the start.
- One trigger per branch. Collapse synonyms that rename the same branch.
- Do not repeat identity the target already carries.
- A must-have target behind weak wording is a variance bug: sharpen the pointer before inlining the material.

## Two loads

- **Context load**: always-loaded material (AGENTS.md lines, skill descriptions). It costs tokens and attention every turn.
- **Cognitive load**: which documents exist and when to reach for each. The human is the index. Do not minimise it blindly; spend it where human judgement matters.

Material behind a pointer escapes context load at the price of the pointer's own line. Material with no pointer at all rides entirely on cognitive load.

## Information hierarchy

Rank material by how immediately it is needed:

1. In-file steps: what the agent does, in order.
2. In-file reference: flat rules consulted on demand.
3. Disclosed reference: pushed behind a pointer into another file.

**Progressive disclosure** moves material down the ladder so steps stay visible. Branch test: inline what every branch needs; disclose what only some branches reach.
**Co-location** keeps a concept's definition, rules, and caveats under one heading.
**Sprawl** is the failure mode: too long even when every line is live. Split by sequence or by branch.

## Steps and completion criteria

Every step ends with a completion criterion: the condition that says done.

- **Clarity**: checkable. A vague bound invites premature completion.
- **Demand**: "every modified endpoint accounted for" forces legwork; "list the changes" does not.

The strongest criteria are both checkable and exhaustive.

## When to split

Split by sequence when later steps tempt rushing the current one (the pull of post-completion steps). Hide later steps only across a real context boundary — a hand-off or a sub-agent dispatch. An inline call leaves the later steps in context and clears nothing.

## Leading words

A leading word is a compact concept the model already owns (lesson, fog of war, tracer bullet, red loop). Repeat the token, never the sentence; it anchors behaviour in few tokens and recruits prior knowledge. Prefer pretrained words over coined ones: a made-up word pays definition tokens for priors it cannot recruit.

## Negation

Steering by prohibition drags the forbidden behaviour into context and makes it more available. State the positive target ("write one-line comments"). A ban earns its place only as a hard guardrail, paired with the positive form.

## Pruning

- Keep one meaning in a single source of truth. Duplication costs maintenance and inflates a meaning's prominence.
- The environment (package scripts, configs, `--help`) is a source of truth. Restating it is a cache: cache only what the agent cannot look up — unwritten conventions, reasons, gotchas.
- Hunt no-ops sentence by sentence: a line the model already obeys changes nothing. Test against the default; if it fails, delete the sentence.
- Sediment is the default fate: stale layers settle because adding feels safe and removing feels risky. Prune on every edit.

## Checklist before shipping a skill or instruction doc

- [ ] Description names the branches that trigger it, front-loaded.
- [ ] Steps in order, each with a checkable completion criterion.
- [ ] Reference only some branches need sits behind a pointer.
- [ ] No duplicated meaning, no restated environment, no no-op lines.
- [ ] Leading words used where they compress and anchor.
- [ ] Positive phrasing; prohibitions only as paired guardrails.

_Adapted from Matt Pocock's "writing-for-agents" skill (mattpocock/skills, MIT). See THIRD_PARTY_NOTICES.md._