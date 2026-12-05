---
name: openui-generative-ui
description: Use when building generative UI, streaming model-rendered components, OpenUI Lang renderers, or chat and copilot surfaces with the @openuidev packages. Produces a component-library to prompt to stream to render implementation plan.
---

# OpenUI Generative UI

## When to activate

- A model must return structured UI, not only text.
- A chat, copilot, or assistant surface needs progressive rendering as tokens arrive.
- One component library must drive prompts and rendering in React, Vue, Svelte, Angular, or plain browser code.
- Not for static page design (use the design skills) or ordinary React state work.

## Non-negotiables

- The allowed component library is the contract. Render only components in the allowlist, with validated props.
- Treat model output as untrusted data. Parse it; never evaluate it as code.
- Verify the installed `@openuidev` package versions before copying examples. The API surface moves.
- Keep model keys server-side. The browser receives the stream, not the key.

## Workflow

1. Scaffold or attach.
   - New app: `npx @openuidev/cli@latest create --name genui-chat-app` (OpenUI README, verified 2026-12-05).
   - Existing app: add only the packages the surface needs (table below).
   Completion: `package.json` lists the packages and the app builds once before any model code is added.
2. Define the component library. List each component the model may emit, its props, and its limits. Exclude actions that touch credentials, files, or payments unless the app enforces its own approval.
   Completion: every component named in the generated prompt exists in the renderer allowlist.
3. Generate the prompt from the library with the OpenUI CLI or the library API. Do not hand-maintain a second prompt.
   Completion: the prompt regenerates from the library with no stale component names.
4. Send the prompt to the model and stream OpenUI Lang back through the app's server route.
   Completion: the stream survives cancellation and reconnect without duplicating messages.
5. Render progressively. Handle partial programs, unknown components, invalid props, empty output, and parser errors without blanking the chat.
   Completion: empty, loading, partial, error, and complete states are exercised.
6. Verify. Run the app. Send one prompt that forces a nested layout and one that emits an unknown component. The first renders; the second is rejected safely.
   Completion: both cases behave as specified with no console errors.

## Package routing

| Need | Package |
| --- | --- |
| Framework-agnostic parser and prompt generation | `@openuidev/lang-core` |
| React component libraries and renderer | `@openuidev/react-lang` |
| Full React chat experience | `@openuidev/react-ui` |
| Bring-your-own React chat UI | `@openuidev/react-headless` |
| Vue, Svelte, Angular bindings | `@openuidev/vue-lang`, `@openuidev/svelte-lang`, `@openuidev/angular-lang` |
| LangChain or LangGraph agents | `@openuidev/langchain` |
| Email output | `@openuidev/react-email` |
| No-build embed | `@openuidev/browser-bundle` |
| A2UI payloads | `@openuidev/a2ui` |

## Failure modes

- Unknown component: reject it and show a safe fallback. Log the component name, not the payload.
- Partial program: keep the last valid tree visible.
- Prompt drift: regenerate after any library change.
- Token claims: the upstream README reports up to 67% fewer tokens than JSON for OpenUI Lang. Treat that as an upstream benchmark, not a guarantee for your prompt.

## References

- `knowledge/openui_generative_ui.md`
- https://github.com/thesysdev/openui (MIT)
- https://www.openui.com