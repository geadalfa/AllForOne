# Diagram Design: Editorial HTML and SVG Diagrams

Source: cathrynlavery/diagram-design · MIT plus third-party licenses · verified 2026-12-05 · `main` HEAD `8a6398c954b6` · skill version 2.6 · about 42 MB checkout, 6.1 MB skill folder
Repository: https://github.com/cathrynlavery/diagram-design · Gallery: https://cathrynlavery.github.io/diagram-design/

## What it is

An agent skill that draws diagrams as one self-contained HTML plus SVG file in a chosen brand style. The README advertises 54 diagram types, no shadows, and no Mermaid slop. It explicitly lists Qoder among supported hosts.

## Why it matters

- One portable file, openable by double-click, with editable SVG output.
- Editorial art direction instead of default diagram-tool aesthetics.
- Importers for Draw.io, Mermaid, Excalidraw, and PlantUML; exporters for PNG, SVG, and PDF.
- It complements the system-analyst workflow: evidence and structure first, presentation second.

## Coverage

The skill description lists architecture, architecture delta, current-state IT, flowchart, sequence, state machine, ER and data model, steps, timeline, git graph, swimlane, quadrant, radar, polar, loop, nested, tree, org chart, layer stack, axonometric plan, Venn, pyramid, treemap, unit grid, heatmap, bar, dumbbell, waterfall, line variants, Gantt, scatter variants, process, medallion, data flow, DP integration, DP security matrix, Sankey, fishbone, Wardley map, kanban, user journey, service blueprint, deployment, dependency arc, UML class, story map, database schema, SBGN, requirement traceability, event modeling, schedule network, packet structure, and procedure charts.

## Verified behavior

- The repository is MIT licensed and archived as false at verification time.
- The skill lives at `skills/diagram-design/` with `SKILL.md`, `assets/`, `references/`, and `scripts/`.
- The folder contains 340 files and about 6.1 MB, including example HTML files and reference documents for each diagram family.
- The repository README documents installation through `npx skills add cathrynlavery/diagram-design`, a Claude Code marketplace, and manual host-specific routes.
- The skill was vendored verbatim into AllForOne and `~/.qoder/skills/diagram-design` on 2026-12-05. No diagram was generated during verification.

## Third-party assets

The skill bundles Tabler Icons (MIT), Simple Icons (CC0), log-z logos (MIT), Devicon (MIT), and Instrument Serif (OFL-1.1). The upstream `THIRD_PARTY_LICENSES.md` is copied to `licenses/diagram-design-THIRD_PARTY_LICENSES.md`. An independent audit flagged the Stata icon provenance as unstated; avoid redistributing that icon outside the skill's own assets.

## Limitations

- PDF and PNG export scripts may need local dependencies; test before promising an export.
- The skill is large because it ships examples and references. It is not a lightweight prompt.
- Visual quality still depends on the brand direction supplied to it.
- Do not present generated diagrams as official brand collateral.
- The repository's trademark notice still applies to third-party logos.

## How the assistant should use it

- Use the `diagram-design` skill directly for diagrams and the `system-analyst-diagramming` skill for evidence and structure.
- State the diagram type and the brand direction before generating.
- Verify the output file opens and the SVG geometry is valid.
- Keep the upstream notices with any copied skill folder.

## References

- https://github.com/cathrynlavery/diagram-design
- https://cathrynlavery.github.io/diagram-design/
- https://github.com/cathrynlavery/diagram-design/blob/main/LICENSE
- https://github.com/cathrynlavery/diagram-design/blob/main/THIRD_PARTY_LICENSES.md