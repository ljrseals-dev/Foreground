---
name: foreground-sprite-design
description: Design, generate and validate foreground (near-layer) sprites for a parallax scene, including trees, hanging foliage, arches, fences, rocks, grass and whip elements. Use when a parallax plan calls for a near_foreground or whip layer, or when a scene's depth reads flat and the fix is a framing element.
---

# Skill: Foreground Sprite Design (Parallax)

Source of truth: the book in `book/` (see Part Two for the laws, Part Three for the catalog).

## When to use
When a parallax plan calls for a `near_foreground` or `whip` layer,
or when a scene's depth reads flat and the fix is a framing element.

## The five laws (non-negotiable)
1. Silhouette before detail — must read at 25% scale in pure black.
2. Transparency is structural — alpha is the medium, not the background.
3. Scroll factor is a promise — >1.0 means near foreground, full stop.
4. Frame, don't block — ≥80% of the action corridor contiguous and clear.
5. Sparingly, darker, simpler — one dominant element, low contrast budget.

## The sixth law
Every element needs a defined condition under which it is absent.
No element is permanent.

## Pre-generation checklist (write this out before generating)
1. Type: one of {tree, hanging foliage, arch, fence, rock, grass, whip}
2. Anchor edge: {top, bottom, left, right, none}
3. Scroll factor: [value ≥ 1.0]
4. Action corridor: [x, y, w, h]
5. Opening pattern: [where the transparency lives, in words]
6. Corridor transparency: [target %, ≥80]
7. Absence condition: [how and when this element leaves]
8. Attention report: "This sprite will draw the eye to ___." The blank must be the frame edge, never the corridor.

## Generation prompt pattern
"Create a single [TYPE] foreground sprite for a side-view parallax
scene. Full rectangular canvas. Native transparent alpha channel —
no painted checkerboard, no filled background.
Silhouette mass concentrated at the [EDGE].
Leave a clear opening through the [LOCATION] of the canvas,
at least [N]% of the central area fully transparent.
Ragged, simplified contour. No interior detail beyond the silhouette.
Pure black shape on transparency. Do not include sky, midground,
terrain, actors, or UI."

If the generator cannot produce real alpha, generate pure black on pure white and convert with
`tools/silhouette_to_alpha.py`.

## Validation (run before accepting)
Run `python tools/validate_sprite.py SPRITE.png --corridor x,y,w,h` (fractions of the canvas).
- [ ] Alpha channel contains genuine transparency
- [ ] Opaque area over corridor < 20%
- [ ] Corridor transparency is contiguous and centred
- [ ] No painted checkerboard in the RGB channels
- [ ] Silhouette identifiable at 25% scale
- [ ] At least three sky-gaps visible through the mass, where applicable
- [ ] Scroll factor > 1.0 confirmed in the layer config
- [ ] Absence condition defined

## Rejection criteria (reject, do not repair)
- Fully opaque canvas → reject
- Painted checkerboard → reject
- Sprite covers or splits the corridor → reject
- Interior detail competes with silhouette → reject
- Enclosed dark negative shape reading as a passage → reject
- Scroll factor ≤ 1.0 → reclassify as midground, do not accept as foreground
