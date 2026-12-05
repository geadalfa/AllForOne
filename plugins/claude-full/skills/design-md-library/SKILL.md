---
name: design-md-library
description: Use when a UI needs an explicit DESIGN.md direction or a brand-derived design system, or when anti-slop needs a visual direction file. Fetches a getdesign.md analysis for local use without republishing it.
---

# DESIGN.md Library

## When to activate

- A project has no visual direction and the user wants a concrete starting point.
- The user asks what a site's design language is made of: palette, type scale, spacing, radius, components.
- Anti-slop needs a `DESIGN.md` before UI work can be shippable.
- Not for copying a brand's site or implying affiliation. The library supplies direction, not a clone kit.

## Non-negotiables

- The DESIGN.md files are licensed by getdesign.md, not by the repository's MIT license. Personal and internal project use is allowed. Public republication, resale, sublicensing, dataset inclusion, and model training are not.
- Never commit a fetched DESIGN.md to a public repository. Add it to `.gitignore` in public projects.
- Keep the `analyzedBy`, `source`, and `license` front matter lines in any private share.
- Do not use a file to imitate a brand closely enough to confuse users, or to claim the file is the brand's official system.
- Fonts named in a file may be proprietary. Use the substitutes the file suggests or obtain a license.

## Workflow

1. Choose a brand slug. Run `python scripts/fetch_design_md.py --list` to read the current catalog from upstream, or use a known slug such as `anthropic`, `linear`, `stripe`, `vercel`, `notion`, or `apple`.
   Completion: the slug matches a `design-md/<slug>/DESIGN.md` path upstream.
2. Fetch it for the current project.
   - `python scripts/fetch_design_md.py <slug> --out DESIGN.md`
   - The script refuses to overwrite unless `--force` is passed.
   Completion: the file exists and its front matter contains `analyzedBy: getdesign.md` and the getdesign license line.
3. Read the direction, then extract fields: palette, typography, spacing, radius, shadow, motion, component rules, and the do/don't notes. Write a one-line reason for each field you keep.
   Completion: the project has a direction file with an explicit identity, not a list of copied colors.
4. Adapt to the product. Replace brand-specific names, proprietary font families, and copy. Keep the structural lessons.
   Completion: swapping the logo and product name still leaves a coherent, distinct interface.
5. Hand off to the anti-slop skill for the build and the delivery gate.
   Completion: the anti-slop gate passes with the direction file present.
6. Protect the file. In a public repository, confirm `DESIGN.md` is ignored and not in git history.
   Completion: `git check-ignore DESIGN.md` succeeds and `git log -- DESIGN.md` is empty.

## Script

- Path: `scripts/fetch_design_md.py`
- Uses only the Python standard library.
- Accepts slugs that match `[a-z0-9][a-z0-9-]*` and fetches only the raw GitHub path for that slug.
- Verifies the license front matter before writing.
- `--list` parses the upstream README catalog.
- `--out` defaults to `DESIGN.md`.

## References

- `knowledge/awesome_design_md_library.md`
- https://github.com/VoltAgent/awesome-design-md (repository MIT; per-file getdesign.md License)
- https://getdesign.md/license