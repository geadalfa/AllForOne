# OpenUI: Generative UI Standard and Runtime

Source: thesysdev/openui · MIT · verified 2026-12-05 · `main` HEAD `1d0c9f5625ea` · about 489 MB checkout
Repository: https://github.com/thesysdev/openui · Docs: https://openui.com · Playground: https://www.openui.com/playground

## What it is

OpenUI is a framework-agnostic generative UI framework built around OpenUI Lang, a compact streaming-first language for model-generated interfaces. The model emits components in a terse program; a renderer parses the stream and updates the interface as tokens arrive. First-party runtimes exist for React, Vue, Svelte, and Angular, with built-in React component libraries and chat surfaces.

## Why it matters

- It turns model output into structured, allowlisted UI instead of untrusted HTML.
- The component library is the contract: the same definitions generate the model prompt and the renderer surface.
- Streaming is native, so partial output can render progressively.
- The upstream README reports OpenUI Lang uses up to 67% fewer tokens than JSON. That is an upstream benchmark, not a guarantee for a specific prompt.

## Key concepts

- **OpenUI Lang**: compact language for UI programs, designed for streaming.
- **Component library**: the allowed components, props, and limits. It is both the prompt source and the render boundary.
- **Prompt generation**: the library produces the system instructions given to the model.
- **Renderer**: parses OpenUI Lang and mounts allowed components.
- **Chat surfaces**: prebuilt or headless React shells for assistants and copilots.
- **A2UI**: optional protocol client for A2UI v1.0 payloads.

## Workflow

1. Define or reuse a component library.
2. Generate a system prompt from that library.
3. Send the prompt to the model.
4. Stream OpenUI Lang output back to the client.
5. Render progressively with the framework runtime.

## Packages verified from the README

| Package | Use |
| --- | --- |
| `@openuidev/lang-core` | Framework-agnostic parser, prompt generation, runtime evaluation, types |
| `@openuidev/react-lang` | React component libraries, prompt generation, streaming renderer |
| `@openuidev/react-ui` | Prebuilt React chat layouts and component libraries |
| `@openuidev/react-headless` | Headless chat state and streaming adapters |
| `@openuidev/react-email` | React Email component definitions and HTML export |
| `@openuidev/langchain` | LangChain and LangGraph agent transformer and AG-UI helpers |
| `@openuidev/vue-lang`, `@openuidev/svelte-lang`, `@openuidev/angular-lang` | Framework bindings |
| `@openuidev/browser-bundle` | Prebuilt CDN, iframe, and no-build embed |
| `@openuidev/a2ui` | A2UI v1.0 client and optional React renderer |
| `@openuidev/server` | Server utilities and OpenUI Gateway |
| `@openuidev/observability-cloud` | Optional hosted observability sink |
| `@openuidev/cli` | Project scaffolding and prompt generation |

## Verified behavior

- The README documents the scaffold command `npx @openuidev/cli@latest create --name genui-chat-app`.
- The README documents the component library to prompt to stream to render loop and the package split above.
- The repository is MIT licensed and archived as false at verification time.
- No app was scaffolded or executed during verification; the runtime behavior is documented from the README and package list, not from a local build.

## Limitations

- The API surface is moving. Verify installed package versions before copying examples.
- The token-saving figure depends on the component library and prompt shape.
- Generative UI shifts trust to the renderer allowlist. A permissive component set can expose actions the app did not intend.
- The repository is large. Do not clone it for reference when the package versions and README are enough.

## How the assistant should use it

- Use the `openui-generative-ui` skill for implementation.
- Keep the allowlist narrow and validate props.
- Test unknown-component, partial-stream, empty, and parser-error states.
- Record the exact `@openuidev` versions in the app.

## References

- https://github.com/thesysdev/openui
- https://openui.com
- https://www.openui.com/playground
- https://github.com/thesysdev/openui/blob/main/LICENSE