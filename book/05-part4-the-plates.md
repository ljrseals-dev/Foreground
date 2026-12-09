# Part Four — The Plates

## 12. Region Maps

Claude Code cannot literally see pixels. It can reason about regions, and it can reason about them very well if you give it a grid.

Before generating any foreground sprite, the agent should write out a region map in text. This is not ceremony — it forces the opening pattern to be a decision rather than an accident.

```
┌─────────────────────────────────┐
│  TOP EDGE — opaque mass allowed │
│                                 │
│   ┌───────────┐ ┌───────────┐   │
│   │  OPEN     │ │  OPEN     │   │  sky / midground visible
│   └───────────┘ └───────────┘   │
│                                 │
│   ┌────┐            ┌────┐      │  structural elements
│   │    │            │    │      │  (trunk, pier, post)
│   │    │            │    │      │
│   │ ACTION CORRIDOR │  │  │      │  ← MUST REMAIN ≥80% CLEAR
│   │    │            │    │      │
│   └────┘            └────┘      │
│                                 │
│  BOTTOM EDGE — opaque base      │
└─────────────────────────────────┘
```

The agent should state, explicitly: where the mass is, where the openings are, what percentage of the corridor is transparent, and which edge is anchored. Only then does it generate.

## 13. The Plates

This chapter is a working review gallery, not a catalogue of attractive examples. A student should be able to look at a failed composition, name the failure, explain what it does to the player's view, and specify a correction that can be tested.

The plates are read as pairs: **failure on the left, correction on the right**. Unless a plate says otherwise, both sides use the same scene, camera, light, scale, and background. Only the foreground mass changes. This isolates the design decision instead of letting a different scene disguise the result.

### The six-type diagram

The reference plate renders six anchored types at a common scale, with the sprite silhouette in near-black, a checkerboard indicating transparency, and a dashed red rectangle marking the action corridor.

![Foreground sprite design plate](../docs/foreground-sprite-plate.svg)

The diagram is a layout reference, not a substitute for testing the sprite in a real scene. The checkerboard represents genuine alpha; it must never be painted into the image. The action corridor is a deliberate opening in the composition, not leftover space.

**Review question:** if the checkerboard were replaced by the game scene, would the player, jump arc, and route remain immediately readable?

### The photographic plates

The SVG plate expresses the law as geometry. These photographic plates express it as a scene:

![Plate 1: tree silhouette](../docs/images/plates/01-tree.jpg)

**Plate 1 — Type 1, Tree Silhouette.** The mass lives at the top and bottom edges. The centre is a hole, and the hole is the design.

![Plate 2: hanging foliage](../docs/images/plates/02-hanging-foliage.jpg)

**Plate 2 — Type 2, Hanging Foliage.** Mass attaches to the top edge and ends in ragged tips in the upper third. The lower two-thirds remains open.

![Plate 3: broken arch](../docs/images/plates/03-arch.jpg)

**Plate 3 — Type 3, Broken Arch.** Two piers support an incomplete span. The break prevents the structure from promising a doorway that the gameplay cannot use.

![Plate 4: fence](../docs/images/plates/04-fence.jpg)

**Plate 4 — Type 4, Fence.** A low, sparse ground line, not a wall. It ends before the frame edge.

![Plate 5: rock](../docs/images/plates/05-rock.jpg)

**Plate 5 — Type 5, Rock.** Heavy on the anchored side, with an open, angular silhouette. No enclosed negative shape suggests a passage.

![Plate 6: grass](../docs/images/plates/06-grass.jpg)

**Plate 6 — Type 6, Grass.** One isolated tuft left of centre. Fine blade detail is allowed because it forms the silhouette; a continuous lawn is not.

### Law Four, demonstrated

![Plate 7: frame versus block](../docs/images/plates/07-frame-vs-block.jpg)

**Plate 7 — Frame vs. Block.** Same path, same light, same figure. The left composition buries the figure under a closed canopy. The right moves the same mass to the corners and leaves the action corridor readable.

![Plate 8: the removal test](../docs/images/plates/08-removal-test.jpg)

**Plate 8 — The Removal Test.** Without foreground, the valley reads flat. With one edge-anchored tree, the scene gains depth without losing the open centre. The foreground earns its place only if the second version is deeper and not less clear.

### The seven failure modes: learn from the rejected version

![F2–F7 failure-mode atlas: each pair shows the failed composition on the left and the correction on the right](../docs/images/failure-plates/f2-f7-failure-atlas.jpg)

**Reading the atlas:** F2 Curtain, F3 Doorway, F4 Barrier, F5 Cave Mouth, F6 Lawn, and F7 Debris Storm. Read each pair from left to right: identify the obstruction or false visual promise first, then compare the correction. The individual tests and explanations follow below. **This contact sheet is an overview only; it is not a substitute for seven separately exported diptychs.** F2–F7 individual photographic files remain production deliverables and must not be marked complete until each file exists and is reviewed.

The failure side is not a straw man. Each example is a plausible mistake that can look attractive in an isolated asset preview. It fails when placed over the gameplay scene.

#### F1 — Canopy Closure (Type 1)

![Failure plate F1: canopy closure](../docs/images/failure-plates/f1-canopy-closure.jpg)

- **What goes wrong:** overlapping branches seal the sky-gaps and close over the centre.
- **Why it fails:** the canopy becomes a dark lid; the path and player lose their visual breathing room.
- **Test:** at 25% scale, identify at least three distinct openings through the canopy. Then overlay the sprite on the gameplay screenshot and verify that the central action corridor remains open.
- **Correction:** pull the canopy toward the top corners and restore three visible sky-gaps. Do not solve closure by adding detail or brightening the leaves.

#### F2 — Curtain (Type 2)

- **What goes wrong:** hanging vines form an unbroken vertical screen across the corridor.
- **Why it fails:** the foliage stops framing the scene and starts behaving like a translucent wall. The player must visually parse the vines before reading the route.
- **Test:** inspect the lower two-thirds of the sprite and the full action corridor. No continuous curtain may cross the corridor; the tips must stop above its upper boundary.
- **Correction:** shorten the vines and terminate them in irregular, separated tips in the upper third. Preserve open gaps between strands.

#### F3 — Doorway (Type 3)

- **What goes wrong:** a complete, close-set, symmetrical arch reads as a walk-through portal.
- **Why it fails:** it makes a gameplay promise. The player expects an opening with a usable route, but the decorative sprite has no corresponding collision or passage.
- **Test:** show the silhouette without context and ask what movement it appears to invite. If it reads as a doorway, it fails.
- **Correction:** break the span at the top centre and push the piers toward the frame margins. The opening should read as distant scenery, not an entrance.

#### F4 — Barrier (Type 4)

- **What goes wrong:** a dense, tall fence runs across the frame like an obstructive wall.
- **Why it fails:** repeated posts and rails create a strong horizontal stop, consuming the lower gameplay view and competing with terrain.
- **Test:** measure the fence against the full frame height. Keep it below one-sixth of the frame (preferably about 15%), sparse, and short of the far edge.
- **Correction:** lower the fence to the ground line, remove posts, break the run, and end it early.

#### F5 — Cave Mouth (Type 5)

- **What goes wrong:** the boulder arrangement encloses a dark arch-shaped negative space.
- **Why it fails:** the eye reads the hole as a tunnel, cave, or passage. The composition creates a false route and pulls attention into a feature that is not part of the level.
- **Test:** reduce the sprite to a black silhouette. If any enclosed negative shape reads as an opening a character could enter, reject it.
- **Correction:** break the loop with a clear notch. Use a broken, angular cleft between separate masses rather than a closed arch.

#### F6 — Lawn (Type 6)

- **What goes wrong:** tall grass becomes a continuous band from one side of the frame to the other.
- **Why it fails:** the ground anchor becomes a foreground wall. Repetition removes the visual pause that makes a single tuft useful.
- **Test:** inspect the entire bottom edge. There must be a substantial uninterrupted stretch of empty ground line; the tuft must remain isolated and visibly narrower than the frame.
- **Correction:** retain one ragged tuft left of centre and remove the repeated grass elsewhere.

#### F7 — Debris Storm (Type 7)

- **What goes wrong:** many leaves or particles cross the frame together.
- **Why it fails:** the whip layer reads as weather, noise, or a particle-system fault. The viewer notices the effect instead of the scene.
- **Test:** count the moving elements in a single frame and in the full crossing. The layer must remain sparse and instantly countable; the reference correction uses one leaf under 10% of the frame.
- **Correction:** reduce the crossing to one isolated leaf in the upper-right region, with only a faint directional trail. Leave the rest of the frame still.

### The removal test: a required scene comparison

Render the same scene twice from the same camera position:

1. **A — no foreground:** retain the gameplay plane and background layers; remove the near foreground and whip layers.
2. **B — proposed foreground:** add the proposed sprite without changing the scene, lighting, camera, actor, or background.

Ask two separate questions:

- **Depth:** does B feel deeper than A?
- **Readability:** is the player, route, and action corridor at least as easy to read in B as in A?

A sprite passes only when B gains depth without making the scene harder to read. If A is clearer and B does not provide a compelling depth gain, remove the sprite. Do not keep it merely because the artwork is attractive.

### The region map and the action-corridor test

Use the Chapter 12 region map to name where every opaque mass and every opening sits before generation. The map divides the image into a 3×3 grid and marks the central Action Corridor. Record the anchor, opening pattern, and expected transparent coverage.

The acceptance test is not simply a percentage. At least 80% of the action corridor must remain transparent, and that transparent area must be contiguous and centred. Two disconnected transparent strips do not satisfy the law. Check the rendered composite, not just the isolated PNG.

![80/20 action-corridor coverage diagram](../docs/80-20-corridor.svg)

The diagram is a measurement aid: the green central opening represents the contiguous transparent region, while the dark edge bands represent permitted near-layer mass. It is not a replacement for measuring the actual alpha channel against the scene.

### Type 7 Whip: the correct single-element plate

The correct whip reference is one isolated leaf in the upper-right third, occupying under 10% of the frame, with a faint directional motion blur trailing into the mist. Everything else remains still.

The leaf is a motion event, not decoration. It has no permanent anchor and must leave the frame. Do not turn it into a loop of repeated particles. In a live scene, keep the layer sparse enough that a viewer can count its elements at a glance.

### Law Three: scroll-factor motion test

A near element moving faster than the gameplay plane must visibly behave as near. Compare the foreground motion with the background: the closest element may show tracking blur while the distant valley remains sharp and readable. If the whole image smears, the result reads as camera shake rather than relative motion.

For a controlled test, hold the camera path and background constant, then compare the foreground at its assigned scroll factor with the same element at 1.0. The faster layer should show a clear relative-motion difference without obscuring the action corridor. Do not infer a numeric blur amount from a still image; validate it in motion in the target engine.

### Student rejection checklist

Reject the plate or scene if any of these is true:

- [ ] The silhouette cannot be named at 25% scale.
- [ ] The action corridor is less than 80% transparent or its transparent area is not contiguous and centred.
- [ ] The canopy closes, vines curtain, arch promises a false doorway, fence becomes a wall, rock forms a cave mouth, grass becomes a lawn, or whip becomes a debris storm.
- [ ] The sprite contains a painted checkerboard or an opaque background instead of genuine alpha.
- [ ] The foreground attracts more attention than the player or the route.
- [ ] Removing the sprite makes the scene clearer without a meaningful loss of depth.
- [ ] The element has no defined absence condition.

**The lesson:** do not ask only whether the foreground looks good. Ask what it hides, what it falsely promises, where it steals attention, and whether the scene is better when it leaves.
