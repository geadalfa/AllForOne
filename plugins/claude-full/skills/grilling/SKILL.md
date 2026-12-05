---
name: grilling
description: Relentlessly interview the user about a plan, decision, or idea until every branch of the design tree is resolved. Use when a plan or design needs stress-testing, requirements are vague or high-stakes, or the user says "grill me", "interview me", "challenge this plan", or "stress-test this". Produces numbered question rounds with recommended answers; facts are looked up by the agent, decisions stay with the user.
---

# Grilling

Shared understanding before execution. Interview the user in rounds over a design tree: every decision branches into the decisions that hang off it.

## The design tree

- The root is the goal. Children are the decisions that must be settled to reach it.
- A question belongs to the current round only when all its prerequisites are settled.
- The **frontier** is every question whose prerequisites are settled now. Ask the whole frontier in one round; the answers reshape the tree and unblock the next round.

## Round format

Ask numbered questions, each with a recommended answer, so a plain "yes" accepts it:

```text
Q1 — <question title>: <body, options when they help>

→ <recommendation and one-line reason>

---

Q2 — <question title>: <body>
```

Rules:

- Ask the whole frontier in one round, then wait. Never trickle one question at a time.
- Word each question so "yes" accepts the recommendation.
- Give a recommendation even when unsure; it accelerates the reply.
- Keep the body as short as the decision allows. Long preambles waste the round.
- A question whose answer depends on another open question belongs to a later round.

## Facts versus decisions

- Facts are the agent's job, never the user's: read files, run commands, search the repo, or dispatch a sub-agent with fresh context. Never ask the user something you can look up.
- Decisions stay with the user: present the options and the tradeoff, then wait.
- When a fact changes the tree (the repo already uses a library, a constraint was wrong), recompute the frontier before asking again.

## Completion

The session is done when the frontier is empty: every branch visited, nothing silently assumed. Then restate the settled decisions as a compact list and stop. Do not start implementing until the user confirms the shared understanding. Hand off to `plan-first` or `spec-driven-development` when the work continues into code.

## Anti-patterns

- Asking "anything else?" instead of walking the tree.
- Asking about branches that no longer matter.
- Accepting a vague answer without pinning it to a decision.
- Interviewing past the frontier, or asking the user for facts.

_Adapted from Matt Pocock's "grilling" skill (mattpocock/skills, MIT). See THIRD_PARTY_NOTICES.md._