# Part Three — The Catalog

## 10. How to Read a Type

Each type below is described on five axes. Claude Code should be given all five before generating.

- **Shape logic** — what the opaque mass actually is, geometrically.
- **Opening pattern** — where the transparency must live and why.
- **Anchor** — which frame edge the mass is attached to.
- **Scroll band** — the range of scroll factors that suit it.
- **Failure mode** — the specific way this type goes wrong in practice.

Every type in this catalog is a silhouette-first type. None of them require interior detail to read.

## 11. The Seven Types

### Type 1 — Tree Silhouette

**Shape logic.** A vertical structural core (trunk) rising from the bottom edge, terminating in a spreading mass (canopy) that reaches toward the top edge. Ragged contour at the canopy, sharper at the trunk.

**Opening pattern.** A wide central gap between the trunk and the canopy mass, plus open space on the far side of the trunk. The gameplay corridor passes *through* the tree's silhouette rather than behind it.

**Anchor.** Bottom edge.

**Scroll band.** 1.15 – 1.35.

**Failure mode.** *Canopy closure.* The branches are drawn densely enough that the gaps disappear and the tree becomes an arch with a solid centre. Test: can you see the sky through the canopy in at least three places, at 25% scale?

**Note.** This is the archetype. The tree in the ParallaxForge V2 announcement is a correct Type 1: dark mass at the top, trunk at the bottom, and a deliberate wide opening through the middle that the player reads the scene through. When in doubt about any foreground decision, ask what the tree would do.

### Type 2 — Hanging Foliage / Vines

**Shape logic.** A descending mass attached to the top edge, with ragged trailing tips. The mass thins as it descends and terminates in irregular points rather than a straight line.

**Opening pattern.** The lower centre and lower sides of the canvas are fully transparent. The corridor runs beneath the foliage, clear.

**Anchor.** Top edge.

**Scroll band.** 1.2 – 1.4.

**Failure mode.** *Curtain.* The foliage descends far enough that its tips approach the bottom edge, forming a translucent curtain over the corridor. The tips must terminate above the corridor's upper bound.

### Type 3 — Arch / Ruined Gateway

**Shape logic.** Two vertical piers connected by a span, with the span deliberately broken or incomplete. The break is not damage, it's composition — it prevents the arch from reading as a closed frame.

**Opening pattern.** Full-width opening beneath the span, plus an opening through the break itself.

**Anchor.** Bottom edge (both piers) or side edge (single pier, cantilevered).

**Scroll band.** 1.1 – 1.3.

**Failure mode.** *Doorway.* The span is complete and the piers are close together, so the arch reads as a doorway the player should be able to walk through but cannot, because it has no collision and is decorative. Any shape that looks enterable and isn't is a usability error.

### Type 4 — Fence / Railing

**Shape logic.** Repeated vertical elements with horizontal connective elements, low in frame.

**Opening pattern.** Above the top rail, entirely open. Between posts, open.

**Anchor.** Bottom edge.

**Scroll band.** 1.2 – 1.5.

**Failure mode.** *Barrier.* The fence is tall enough and the posts close enough that it reads as a wall. Keep total fence height under roughly 15% of frame height in the near layer.

### Type 5 — Rock / Boulder

**Shape logic.** Irregular angular mass with at least one strong vertical face and one strong horizontal face. Silhouette should read as heavy — wide base, asymmetric top.

**Opening pattern.** Open on the side away from the anchor. A rock anchored to the left must leave the right two-thirds clear.

**Anchor.** Bottom edge or side edge.

**Scroll band.** 1.15 – 1.35.

**Failure mode.** *Cave mouth.* The rock's silhouette accidentally forms an enclosed dark shape that reads as an opening, drawing the eye to a passage that doesn't exist. Break enclosed negative shapes with a notch.

### Type 6 — Grass / Fern Cluster

**Shape logic.** A low tuft or cluster along the bottom edge with fine, feathery tips. The only type in the catalog where fine detail is permitted, because the fine detail *is* the silhouette.

**Opening pattern.** Everything above the tuft is clear. Sparse coverage — the tuft should not span the full width.

**Anchor.** Bottom edge.

**Scroll band.** 1.3 – 1.6.

**Failure mode.** *Lawn.* The tuft is repeated across the full width of the frame, forming an unbroken band. Grass is the fastest-scrolling type and should be the least continuous.

### Type 7 — Whip Layer

**Shape logic.** A single small element — a passing leaf, a bird, a blade, a glint — occupying under 10% of the canvas. Not a scene element at all; a motion element.

**Opening pattern.** Near-total transparency.

**Anchor.** None. It crosses.

**Scroll band.** 1.8 – 2.5.

**Failure mode.** *Debris storm.* Too many whip elements at once, or whip elements with too much visual weight, so the layer reads as weather or as a particle bug. A whip layer should be countable — one to three elements at a time, maximum.
