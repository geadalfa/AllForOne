# Awesome DESIGN.md: A Licensed Design-Direction Library

Source: VoltAgent/awesome-design-md · repository MIT, per-file getdesign.md License · verified 2026-12-05 · `main` HEAD `dd50aa800805` · about 2 MB checkout
Repository: https://github.com/VoltAgent/awesome-design-md · License: https://getdesign.md/license

## What it is

A curated collection of 134 `DESIGN.md` analyses of public websites. Each file describes a site's visual language as design tokens and prose: color roles, typography, spacing, radii, shadows, components, layout patterns, and do/don't notes. The intended use is to drop one into a project so a coding agent generates a consistent interface.

## Why it matters

- `DESIGN.md` is a plain-text design contract that coding agents can read without a design tool.
- It gives anti-slop a real direction file instead of forcing the agent to invent a style.
- The collection covers many product categories, so a relevant starting point usually exists.

## The license is not the repository license

The repository's `LICENSE` is MIT, but the `DESIGN.md` files carry their own front matter:

```yaml
analyzedBy: getdesign.md
source: "https://getdesign.md/design-md/<brand>"
license: "getdesign.md License — https://getdesign.md/license"
# Third-party analysis, not affiliated with <Brand>. Keep the analyzedBy, source and license lines when copying or sharing this file.
```

The getdesign.md License permits personal, internal, commercial, and client project use, modification, and delivery of finished work. It prohibits:

- resale, redistribution, sublicensing, or public republication of the file alone or as part of a collection, template pack, marketplace listing, dataset, or public repository;
- using the files, alone or in bulk, to train or fine-tune machine learning models;
- building a competing DESIGN.md directory or generator;
- removing the attribution lines from shared copies;
- presenting the analysis as the user's own or as the brand's official system.

The root MIT badge does not cure the per-file notice. An independent audit found about 50 of the 134 files carrying the getdesign.md marker; the rest still belong to the same collection and should be treated with the same caution.

## File shape

- YAML front matter: version, name, analyzedBy, license, description, color tokens, typography scale.
- Body sections: layout, components, spacing, radius, shadow, motion, imagery, do/don't rules, and brand-specific notes.
- The analysis is a snapshot. The live site may have changed.

## How the assistant should use it

- Use the `design-md-library` skill, which fetches one file for the current project and verifies the license front matter.
- Never commit a fetched file to a public repository or add it to a public AllForOne release.
- Treat the file as direction, not a clone kit. Replace brand names, proprietary fonts, and copy.
- Pair it with the anti-slop skill and keep the delivery gate.
- Do not use the corpus for model training or to build a competing directory.

## Limitations

- The analyses are third-party interpretations, not official brand systems.
- Brand names and fonts remain the property of their owners.
- Some fonts are proprietary; use the suggested substitutes or obtain a license.
- The catalog can change; read the README or run the fetch script's `--list`.

## References

- https://github.com/VoltAgent/awesome-design-md
- https://getdesign.md/license
- https://getdesign.md/