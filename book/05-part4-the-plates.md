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

### The six-plate diagram

The reference plate renders six of the seven types at a common scale, with three layers of information visible at once: the sprite silhouette in near-black, a checkerboard indicating transparency, and a dashed red rectangle marking the action corridor.

![Foreground sprite design plate](../docs/foreground-sprite-plate.svg)

The plate exists so that Claude Code has a described layout to generate against, and so that a human reviewer has a single image that contains the whole law at a glance.

**How to use it.** Keep the SVG in `docs/`. When generating raster sprites, pass the plate as the layout reference and require that each sprite's opaque mass land only where the plate's mass lands.

**What the plate teaches without words.** That transparency is most of the picture. That the corridor is a hole in the design, not a leftover. That six completely different objects can share one composition, because they share one law.

### The photographic plates

The SVG plate is the law as a diagram. These are the law as weather. Every plate obeys the same rule the book does: the subject sits at the edge and the centre is left alone.

![Plate 1: tree silhouette](../docs/images/plates/01-tree.jpg)

**Plate 1 — Type 1, Tree Silhouette.** The mass lives at the top and bottom edges. The centre is a hole, and the hole is the design.

![Plate 2: hanging foliage](../docs/images/plates/02-hanging-foliage.jpg)

**Plate 2 — Type 2, Hanging Foliage.** Mass attached to the top edge, ragged tips ending in the upper third. The lower two-thirds is the corridor, and it is clear.

![Plate 3: broken arch](../docs/images/plates/03-arch.jpg)

**Plate 3 — Type 3, Broken Arch.** Two piers, a span that has given up. The gap in the top is composition, and it is why this is a frame and not a doorway.

![Plate 4: fence](../docs/images/plates/04-fence.jpg)

**Plate 4 — Type 4, Fence.** A ground line, not a barrier. Low, sparse, and ending before the right edge.

![Plate 5: rock](../docs/images/plates/05-rock.jpg)

**Plate 5 — Type 5, Rock.** Heavy on the left, one flat face, the right two-thirds left to the mist. No enclosed shape, so no cave mouth.

![Plate 6: grass](../docs/images/plates/06-grass.jpg)

**Plate 6 — Type 6, Grass.** The only plate where fine detail is the point, because the detail is the silhouette. One tuft, left of centre. Not a lawn.

### Law Four, demonstrated

![Plate 7: frame versus block](../docs/images/plates/07-frame-vs-block.jpg)

**Plate 7 — Frame vs. Block.** Same path, same light, same figure. On the left the canopy closes over the centre and buries him. On the right the identical foliage has moved to the corners, and the figure stands in clear air. Only the mass moved.

![Plate 8: the removal test](../docs/images/plates/08-removal-test.jpg)

**Plate 8 — The Removal Test.** Left: no foreground, and the valley reads flat. Right: one tree at the edge, the centre untouched, and the scene is deeper without being busier. This is what passing looks like.

### A failure, shown

![Failure plate F1: canopy closure](../docs/images/failure-plates/f1-canopy-closure.jpg)

**Plate F1 — Canopy closure (Type 1).** Left: the branches seal the sky-gaps and the path is buried in dark mass. Right: the canopy pulled back, three sky-gaps open, the centre clear. The six remaining failure plates are specified in [`docs/image-prompts.md`](../docs/image-prompts.md) and are still to be generated.
