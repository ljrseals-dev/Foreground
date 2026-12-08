# Part Six — Production

## 18. The ParallaxForge V2 Layer Stack

The engine's seven-layer framework, with the near layers now specified:

| # | Layer | Scroll | Contents |
|---|---|---|---|
| 1 | Sky / atmosphere | 0.10 | Gradient, celestial bodies |
| 2 | Far background | 0.30 | Mountain silhouettes, distant structures |
| 3 | Mid background | 0.55 | Treeline, city mass, haze |
| 4 | Near background | 0.80 | Individual structures, detailed foliage |
| 5 | Gameplay plane | 1.00 | Terrain, actors, props, collision |
| 6 | Near foreground | 1.25 | Types 1–6, framing elements |
| 7 | Whip | 2.00 | Type 7, motion elements |

Layers 1–5 inherit their conventions from the medium. Layers 6–7 inherit them from this book.

## 19. The Order of Operations

The single most common production error is building the foreground first, because it's the most fun to build.

Correct order:

1. **Compose the gameplay plane.** Terrain, actor, jump arcs, camera bounds.
2. **Mark the action corridor.** Literally, on a reference image. This is the contract.
3. **Build layers 1–4.** Depth behind the corridor.
4. **Test the scene with no foreground at all.** It should read as a complete, if slightly flat, scene. If it doesn't, the foreground cannot fix it and you should not try.
5. **Add one foreground element.** Test. Does the scene get deeper or worse?
6. **Add a second, only if the first passed.** Test again.
7. **Add the whip layer last.** It's the seasoning, not the meal.

**The rule that follows from the order.** You may never add a foreground element to solve a composition problem in the gameplay plane. Foreground fixes depth. It does not fix layout.

## 20. Compositing, Alpha, and the Checkerboard Trap

**C.J.** — In audio, a sample rate mismatch doesn't sound like an error. It sounds like *slightly wrong*. You mix on it for six hours and then someone points it out and you can never unhear it.

The checkerboard is the same. A sprite composited onto a painted checkerboard looks approximately fine in a viewer and is catastrophically wrong in an engine, because the checkerboard becomes opaque pixels and the sprite becomes a square. It will only reveal itself when it's in front of your game and it looks like a screenshot of a sprite sheet has been pasted over the level.

Checks worth automating:

- Alpha min value across the canvas must be 0.
- Alpha must not be constant anywhere over the corridor.
- No 8×8 or 16×16 repeating luminance pattern in the RGB channels (checkerboard detection).
- No single-colour fill occupying more than 5% of a region that should be transparent.
- Edge pixels must have partial alpha — a hard 0/255 alpha boundary indicates a cut-out, not a drawn silhouette.

That last one is subtle and it matters. A real silhouette has soft, slightly irregular edges. A cut-out has a mathematical boundary. The eye reads the second as pasted, even when it can't say why.

All five are implemented in [`tools/validate_sprite.py`](../tools/validate_sprite.py). To turn a black-on-white generation into a real alpha sprite, use [`tools/silhouette_to_alpha.py`](../tools/silhouette_to_alpha.py).

## 21. Animation and the Whip Layer

Foreground elements animate differently from everything else in the stack, because they're the closest and the fastest.

The near foreground should have small, low-frequency motion: a canopy sway at maybe 0.5–1 Hz, amplitude under 2% of the sprite's width. Larger than that and it reads as wind in a storm rather than a breeze.

The whip layer should have no loop at all. Elements cross, and then they're gone. The failure mode of an animated whip layer is a loop short enough that the viewer perceives the period, at which point it becomes a metronome.

**Frame counts.** Near foreground: 2–4 frames, looped, is plenty. Nobody has ever complained that a foreground tree swayed in only three frames. Whip: as many frames as it takes to cross, no more.

**The absence condition again.** Every animated foreground element must still have one. An element that sways forever in the same place is furniture that happens to move.
