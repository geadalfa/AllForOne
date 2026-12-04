---
name: roblox-asset-production
description: Plan and produce Roblox game assets with a repeatable pipeline: art direction, low-poly meshes in Blender, materials, UI, VFX, audio, store art, licensing checks, and device-aware budgets. Use for any Roblox model, texture, UI, icon, thumbnail, or asset-quality review.
---

# Roblox Asset Production

Use this skill when the task is to make, import, validate, or review assets for a Roblox experience.

## Pipeline

1. **Art bible.** Lock the style in five references: silhouette, palette, material language, lighting mood, and UI tone. Write one paragraph of rules. Every later asset is checked against it.
2. **Blockout.** Build the playable shape with primitives first. Validate scale against an R15 avatar, camera distance, and mobile screen before detailing.
3. **Mesh and material.** Model in Blender, export game-ready meshes, then assign materials. Keep the source `.blend` and the exported `.fbx` or `.glb` beside each other.
4. **UI.** Design the smallest complete screen first: HUD, one menu, one reward popup. Prove it at 360p-wide phone view before adding decoration.
5. **VFX and audio.** Add only the effects that communicate state: hit, reward, danger, cooldown, success. Remove effects that only add noise.
6. **Store art.** Produce the icon and thumbnail from the same art bible, then test them at small size.
7. **QA.** Run the validation checklist below and record evidence.

## Tool map

| Need | Tool | Rule |
| --- | --- | --- |
| Procedural blockout, generated mesh, material variants | Studio MCP `generate_mesh`, `generate_material`, `generate_procedural_model` | Inspect and budget the result before accepting it into the place. |
| Custom meshes and characters | Blender + Roblox Blender plugin | Export scale, axis, pivot, and collision intentionally. |
| Repeatable Blender workflows | Blender Agent Studio skills | Use the modeling, validation, and rendering workflows rather than ad-hoc scripts. |
| UI screens as real Instances | RbxUI Studio skill and editor | Build from tokens and constraints, not pixel offsets. |
| UI genre references | RoDesigner UI skills | Use genre teardown only as a reference; do not copy protected art. |
| Imported marketplace assets | Creator Store + asset preview | Remove scripts, verify ownership and license, preview before insert. |
| Store icon and thumbnail | Image generation plus a fixed typography system | Keep the same framing, palette, and logo placement across releases. |

## Geometry and texture budgets

Treat these as starting targets, not engine limits. Measure on the target device and adjust.

| Asset class | Starting triangle target | Texture guidance |
| --- | --- | --- |
| Small prop | 300–2,000 | 256–512 px, trim sheet when repeated |
| Hero prop or weapon | 2,000–10,000 | 512–1,024 px, one material where possible |
| Character or creature | 8,000–25,000 | 1,024 px, shared atlas for variants |
| Environment kit piece | 500–5,000 | 512–1,024 px, tileable materials |
| Background or skyline | Under 1,500 per piece | 256–512 px, aggressive LOD |

Rules that matter more than the numbers:

- One asset, one purpose. Split a mesh when only part of it needs a high-resolution material.
- Reuse materials and textures across a kit. Draw calls and memory matter more than raw triangle count on mobile.
- Keep collision simple. Use box or hull collision for props; never ship a render mesh as collision.
- Bake lighting into the scene, not into every texture, when the style allows it.
- Test at the lowest device profile before approving the asset.

## Blender-to-Roblox checklist

- [ ] Unit scale matches Roblox studs; the asset is the intended size beside an R15 avatar.
- [ ] Forward axis and up axis are correct for the Roblox importer.
- [ ] Pivot is at the intended attachment point, not the world origin.
- [ ] Transforms are applied; no negative scale.
- [ ] UVs do not overlap unless intentional; texture resolution is power-of-two.
- [ ] Mesh is triangulated where required; no n-gons survive export.
- [ ] Collision mesh is simple and separate from the render mesh.
- [ ] Materials use Roblox-compatible PBR inputs; no unsupported shader nodes.
- [ ] The exported file opens in a fresh Studio session with the expected scale and orientation.
- [ ] Source `.blend`, export, and texture files are stored together.

## UI rules

- Use `UDim2` scale for layout and `UIScale` or constraints for density; avoid fixed offsets for anything that must survive phone, tablet, and desktop.
- Respect safe areas and the top bar; test with the device emulator.
- Primary touch targets should be at least 44–48 px at phone scale.
- Text needs a clear hierarchy: one display size, one heading, one body, one caption. Do not use more than two font families.
- State must be visible without color alone: pair color with icon, label, or shape.
- Menus must close with one obvious action and must not trap the player.
- Drive HUD values from events or attributes; do not poll every frame.

## Audio rules

- Normalize loudness across music, UI, and effects; music must duck under dialogue or critical cues.
- Spatialize only sounds that exist in the world. UI and reward sounds stay non-spatial.
- Loop points must be clean; no click at the seam.
- Record the license and source for every track and sample.

## Store art rules

- The icon must read at 150 px: one subject, one silhouette, one accent color.
- The thumbnail must show gameplay, not a collage of logos.
- Keep the logo position and title treatment consistent across releases.
- Do not use text that becomes illegible on a phone store card.
- Do not use assets you cannot license for marketing.

## Licensing and security

- Creator Store assets: verify the license, inspect the hierarchy, remove scripts and packages you did not author, and keep a record of the asset ID and source.
- Generated assets: keep the prompt, model, date, and output for reproducibility.
- Third-party art: store the license text with the asset. If the license is unclear, do not ship it.
- Never insert an untrusted model with scripts into a live place. Preview it, strip scripts, then insert.

## Done criteria

- [ ] The asset matches the art bible and reads correctly at gameplay distance.
- [ ] The asset is inside the device budget and does not spike memory or frame time.
- [ ] Scale, pivot, orientation, collision, and materials are verified in a fresh Studio session.
- [ ] UI works on phone, tablet, and desktop without clipped text or unreachable actions.
- [ ] License and source are recorded.
- [ ] Store art is readable at small size and consistent with the release.