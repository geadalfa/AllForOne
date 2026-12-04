# Roblox Asset Creation Pipeline

Verified 2026-12-05 against Roblox creator documentation and the installed Studio MCP tool set.

## Goal

Produce Roblox assets that look intentional, run on phones, and can be audited: meshes, materials, UI, VFX, audio, and store art. The pipeline is deliberately front-loaded: decide the look before modeling, block out before detailing, and measure before polishing.

## Stage 0: Art bible

Write five decisions and keep them visible:

1. **Silhouette** — chunky, sharp, rounded, or intricate?
2. **Palette** — base, accent, warning, reward, and neutral colors.
3. **Material language** — matte, painted, metallic, neon, or stylized PBR.
4. **Lighting mood** — time of day, contrast, fog, bloom.
5. **UI tone** — playful, technical, premium, or minimal.

Every asset review starts with “does this match the five decisions?” If not, fix the direction before adding detail.

## Stage 1: Blockout

- Build with primitives at the intended gameplay scale.
- Place an R15 avatar beside the blockout; verify door heights, camera framing, and interaction reach.
- Test on a phone viewport. A shape that reads on a 27-inch monitor may be invisible on a phone.
- Keep a simple collision proxy from the start.

## Stage 2: Mesh production

### Blender settings

- Unit scale: keep 1 Blender unit mapped to the intended stud size; verify on import.
- Axis: Roblox expects the standard forward/up mapping from the Blender plugin. Verify once, then keep it fixed.
- Pivot: place at the attachment point (grip, foot, hinge), not at the world origin.
- Apply transforms before export; avoid negative scale.
- Triangulate at export; do not rely on n-gons.

### Mesh budgets

Starting targets; measure on the lowest target device.

| Class | Triangles | Texture |
| --- | --- | --- |
| Small prop | 300–2,000 | 256–512 px |
| Hero prop | 2,000–10,000 | 512–1,024 px |
| Character or creature | 8,000–25,000 | 1,024 px |
| Kit piece | 500–5,000 | 512–1,024 px |
| Background piece | Under 1,500 | 256–512 px |

- Reuse a trim sheet or atlas across a kit. Draw calls and texture memory usually matter more than triangle count on mobile.
- Separate render mesh and collision mesh. Collision should be boxes, hulls, or a simplified mesh.
- Generate LODs for repeated or distant assets when the scene exceeds the device budget.

### Materials

- Use Roblox-compatible PBR inputs: base color, roughness, metalness, normal, and occlusion where supported.
- Bake small details into the texture only when lighting is stable.
- Keep one material per asset where possible; split only when the material response differs.
- Verify how the material reads under the game’s actual lighting, not Blender’s default studio light.

## Stage 3: Import and validate

- Import into a fresh Studio session.
- Check scale against an R15 avatar.
- Check pivot and orientation.
- Check collision.
- Check texture compression and memory.
- Check that the mesh has no hidden scripts or packages.
- Keep the `.blend`, exported mesh, textures, and a short source note together.

The Roblox Blender plugin can upload selected assets through Open Cloud. Preview the uploaded asset before inserting it into a live place.

## Stage 4: UI

### Layout rules

- Use `UDim2` scale for layout and constraints for density.
- Respect safe areas and the top bar.
- Test phone, tablet, and desktop with the device emulator.
- Primary touch targets: 44–48 px minimum at phone scale.
- Text: one display size, one heading, one body, one caption; at most two font families.
- Do not encode state in color alone; pair color with icon, label, or shape.

### Screen order

1. HUD that proves the loop.
2. One menu with a clear close action.
3. One reward or purchase popup.
4. Settings and accessibility.
5. Decoration last.

### Tooling

- RbxUI Studio: skill, editor, MCP server, and Studio plugin. It renders a JSON tree of real Instances and installs the result.
- RoDesigner UI skills: genre references and layout guidance. Use them as references, not as assets to copy.
- Studio MCP `generate_material` and `generate_procedural_model` for quick variants and blockouts.
- Studio MCP `screen_capture` for visual review at device resolutions.

## Stage 5: VFX and audio

### VFX

- Every effect must communicate a state: hit, reward, danger, cooldown, success.
- Budget particle counts per device class.
- Clean up emitters and trails; leaking effects are a memory and frame-time bug.
- Test with several players and effects active at once.

### Audio

- Normalize loudness across music, UI, and gameplay.
- Duck music under dialogue and critical cues.
- Spatialize world sounds; keep UI and reward sounds non-spatial.
- Clean loop points; no click at the seam.
- Record the license and source for every track and sample.

## Stage 6: Store art

- Icon: one subject, one silhouette, one accent; readable at 150 px.
- Thumbnail: show gameplay, not a logo collage.
- Keep title treatment and logo placement consistent across releases.
- Do not use text that becomes illegible on a phone store card.
- Do not use assets you cannot license for marketing.

## Stage 7: QA and evidence

- [ ] Art bible match confirmed.
- [ ] Scale against R15 and camera framing verified.
- [ ] Pivot, orientation, and collision verified in a fresh session.
- [ ] Triangle, texture, material, and particle budgets measured on the low device profile.
- [ ] UI readable and reachable on phone, tablet, and desktop.
- [ ] No hidden scripts or packages in imported assets.
- [ ] License and source recorded.
- [ ] Store art readable at small size.
- [ ] Before/after screenshots captured for review.

## Licensing

- Creator Store: verify the license, inspect the hierarchy, remove scripts you did not author, and record the asset ID and source.
- Generated assets: record the prompt, model, date, and output.
- Third-party art: store the license text with the asset. If the license is unclear, do not ship it.
- Never insert an untrusted model with scripts into a live place.

## Related skills

- `roblox-asset-production` — the operational checklist.
- `roblox-game-development` — how assets fit the game loop and release.
- `roblox-studio-automation` — how to inspect, generate, and verify assets through MCP.