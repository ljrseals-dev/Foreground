# FOREGROUND

## The Design Law of the Near Layer

**Lewis James Seals Jr. · Chris Johnson (Airwindows)**

*Lewis Seals Publishing L3C · PIXEL DSP · Airwindows Classroom*

*A field manual for parallax foreground sprites, written for humans and for Claude Code*

---

> The best processing is the one you don't hear. The best foreground is the one you don't see.
> — C.J.

> Every layer needs an owner. The near layer has had none. This book is the owner.
> — L.S.

---


# Preface: Two Kinds of Invisible

**L.S.** — When we shipped the seven-layer framework in ParallaxForge V2, the backgrounds worked. The midground worked. The terrain generator worked. Then we added foreground images and the whole thing fell apart in a way that took me a week to name.

The scenes got worse when we added more art. Not uglier — worse. Harder to read. The knight disappeared behind a bush. The procedural castle became a dark smear. Players stopped seeing depth and started seeing stickers. We had built a camera and then glued cardboard to the lens.

The problem was not the sprites. The problem was that nobody had written down what a foreground sprite is. Background layers have conventions inherited from a hundred years of animation. The near layer has none. It is the last undocumented position in the stack, and because it is undocumented, every artist re-invents it badly.

**C.J.** — I spent thirty years building audio processors where the interface is deliberately almost nothing. No meters, no graphs, no glowing knobs. You put the thing on a track and you listen, and if it sounds worse you take it off. The whole design philosophy reduces to one sentence: *the tool must be able to leave.*

That sentence is the entire reason I'm in this book. A foreground sprite is a tool. It sits on top of your scene the way a compressor sits on top of a vocal. If the listener notices it working, it has failed. If the viewer notices the sprite as a sprite, it has failed. Depth is not something you add. Depth is what remains when every layer does its job and then gets out of the way.

**L.S.** — So this is a book of laws and a book of types. The laws say what the near layer is for. The types say what it looks like when it's doing that job. And because we built ParallaxForge to be driven by Claude Code, every law and every type is written to be machine-readable — a spec an agent can hold in context, check against, and reject work that violates.

It is a short book. The subject doesn't deserve a long one.


# Part One — The Problem of the Near Layer

## 1. The Sprite Nobody Designed

A parallax scene is a stack of planes at different depths, scrolling at different rates. The math is trivial: a layer with scroll factor *s* moves *s* pixels for every one pixel the camera moves. *s* < 1 is far away. *s* = 1 is the gameplay plane. *s* > 1 is in front of the player.

Most of the stack is well understood.

| Position | Scroll factor | Convention |
|---|---|---|
| Far sky / atmosphere | 0.05 – 0.2 | Flat color or gradient, no detail |
| Far background | 0.2 – 0.4 | Silhouettes, low contrast |
| Mid background | 0.4 – 0.7 | Muted detail, atmospheric haze |
| Near background | 0.7 – 0.95 | Near-full contrast, most detail |
| Gameplay plane | 1.0 | Actors, terrain, collision |
| **Near foreground** | **1.0 – 1.5** | **← undefined territory** |
| **Whip / overlay** | **1.5+** | **← undefined territory** |

Look at that bottom band. Every other row has a tradition behind it — atmospheric perspective, silhouette value scales, haze curves. The near foreground has a number and nothing else.

This is why foreground layers fail in almost the same way everywhere. The artist, asked for a foreground sprite, does the only thing the medium has taught them: they draw a background and put it in front. More detail. More color. More shape. Because in every other layer of the stack, more is more.

**In the near layer, more is less.**

The near layer inverts the rules of every other layer. That inversion is the whole subject of this book.

## 2. The Airwindows Principle

**C.J.** — Here's the thing about audio processing that nobody tells you. When you build a reverb, you have two dials: one for how much reverb, one for how much of the reverb you let the listener notice. The second dial is the real one. A great room is a room you don't think about. You just hear the singer and somehow they sound like they're standing somewhere.

The same is true of visual composition. When a scene works, you don't see the layers. You see distance. You see that the tree is close and the mountain is far and the knight is in the middle where you need him. You never think about the tree. The moment you think "that's a nice tree sprite" the illusion has broken and something else has taken its place — you are now looking at a picture of a scene instead of being inside one.

So the design target is not "good sprite." The design target is "sprite that has already been forgotten by the time the player looks at it."

This is a strange target because you cannot test for it directly. You cannot look at a sprite and ask "is this forgettable?" You have to test the scene and ask whether the sprite has disappeared into it.

**L.S.** — In engine terms: the near layer passes when removing it makes the scene feel *shallower*, and fails when removing it makes the scene feel *clearer*. That's a measurable thing. We build it into the validator.

## 3. What the Near Layer Costs

Before the laws, the cost. Every foreground sprite spends three currencies and there is no free lunch in any of them.

**Currency one: read space.** The near layer occludes. Every opaque pixel in the near layer is a pixel of gameplay the player cannot see. This is not a small cost. In a side-scroller the action corridor is where the player's attention is anchored, and the near layer's job is to be *next to it*, not over it.

**Currency two: contrast budget.** A scene has a finite amount of contrast it can spend before it becomes noise. The near layer, being closest, naturally wants the most contrast. Spending it there means spending it nowhere else. If the foreground is the darkest, sharpest thing on screen, the eye goes to the foreground — and the foreground is not the game.

**Currency three: attention.** The eye is drawn to motion, contrast, and edges. The near layer has all three, magnified by its scroll speed. Every foreground element is a small bid for the player's focus. Three bids is a crowd. One bid is a frame.

**C.J.** — This is the part I want tattooed on every art director. You are not adding a tree. You are spending attention and you are buying depth. If the trade isn't favourable, don't make the trade. A forest scene with no foreground at all is better than a forest scene with a foreground that eats the knight.


# Part Two — The Law

## 4. Law One: Silhouette Before Detail

**The law.** A foreground sprite must be identifiable as a simple, high-contrast shape at 25% scale with all interior detail removed.

**Why.** The near layer passes the eye quickly. It scrolls fastest, it's often partially offscreen, and it is never the subject. The viewer gets perhaps a quarter second of exposure. Fine detail in a quarter-second read does not register as detail — it registers as texture noise, and texture noise at the front of the stack reads as damage.

Silhouette is the only channel that survives a fast read. This is why every successful foreground vocabulary in the medium — theatre flats, paper cutouts, shadow puppets, the foreground rocks in a dozen classic side-scrollers — is a silhouette vocabulary.

**The test.** Export at 25% scale. Desaturate to pure black on white. If you cannot name the object in under a second, the silhouette has failed and no amount of detail will save it.

**The failure mode.** *Botanical illustration.* The artist draws a tree with individual leaves, bark texture, dappled light. At 25% it's a grey smear. At 100% it's beautiful and it's still wrong, because it competes with the midground tree that is supposed to carry the leaf detail.

**C.J.** — There is a version of this in every plugin I've ever built. People ask for more features, more controls, more visual feedback. What they actually want is for the thing to sound good, and the controls were getting in the way of that. Detail in the near layer is a control the player never asked for.

## 5. Law Two: Transparency Is Structural

**The law.** The alpha channel is the primary design medium of the near layer. A foreground sprite's shape is defined by where it is *transparent*, not where it is opaque. Opaque mass is the exception; transparency is the rule.

**Why.** A foreground sprite that is opaque across its canvas is not a foreground sprite. It is a wall. Walls are a legitimate element in games — but they belong to the gameplay plane, they have collision, and they are a design decision made by the level designer, not a decorative asset dropped in by the artist. Confusing the two is the single most common foreground failure.

**The measured form.** Over the action corridor — the screen region the player occupies and reads — the near layer should be at least 80% transparent. Not 80% of the sprite. 80% of the corridor. The sprite can be 90% opaque if all of that mass lives at the extreme top, bottom, or side edges of the frame.

**The checkerboard trap.** When an artist is asked for "transparent background," image generators frequently return a sprite with a painted checkerboard, or a sprite composited onto a white or sky-filled canvas with no alpha at all. This output is unusable and must be rejected at the door. There is no recovery step; repainting the alpha channel of a generated sprite by hand costs more than regenerating it, and the anti-aliased edges will be wrong forever.

**Machine rule.** Alpha channel must contain genuine transparency. Any output where the alpha channel is fully opaque is rejected without review.

**C.J.** — The alpha channel is the noise floor. You don't get to have a signal without it. A sprite with no transparency has no floor to sit on, so it just sits on top of everything, loudly, forever.

## 6. Law Three: The Scroll Factor Is a Promise

**The law.** Any layer with scroll factor greater than 1.0 must be classified as near foreground and must obey the rest of these laws. Any layer below or at 1.0 is not near foreground regardless of how it was drawn.

**Why.** Scroll factor is not a stylistic choice, it's a perceptual contract. The eye infers depth from relative motion, and it does so with brutal precision. When you set *s* = 1.25, you have told the viewer "this object is roughly a quarter of the way between the screen and the player's nose." The viewer will believe you. And a viewer who believes an object is that close will expect it to behave like something that close: partially out of frame, moving fast, occluding briefly, and never sitting still in the centre of vision.

A detailed, fully-visible, centred sprite scrolling at 1.25 reads as an object flying at the camera. That is a jump-scare, not a framing device.

**The standard values.**

| Role | Scroll factor | Behaviour |
|---|---|---|
| Near foreground frame | 1.15 – 1.30 | Edges of frame, brief occlusion, rhythmic |
| Fast foreground | 1.4 – 1.6 | Short appearances, high motion |
| Whip layer | 1.8 – 2.5 | One or two frames of presence, pure motion |

**The failure mode.** *The floating poster.* Scroll factor is set to 1.25 for a large detailed sprite anchored to the centre of the frame. It never leaves. It never occludes briefly. It just hangs there, moving slightly faster than the world, reading as a rendering bug.

## 7. Law Four: Frame, Don't Block

**The law.** The near layer composes the player's view inward. It may occupy edges, corners, top and bottom bands, and brief crossings. It may not occupy the centre of the action corridor for more than a transient moment.

**Why.** This is the law that everyone agrees with in principle and violates in practice, because the violation is invisible when you're making the asset and obvious when you're playing the game. You generate a beautiful tree, you place it, it looks great in the still. Then someone plays and the tree sits over the jump arc and the game is unplayable in that room.

**The composition vocabulary.** The near layer has four legitimate compositional moves:

1. **Edge anchor** — mass rising from one side, opening toward the far side.
2. **Overhead span** — canopy, arch, or vine mass across the top, action corridor clear below.
3. **Ground anchor** — low mass along the bottom edge, everything above it readable.
4. **Transient crossing** — a fast element that passes through the corridor briefly and is gone.

Everything else is a wall in disguise.

**The 80/20 rule, restated.** At least 80% of the corridor must be transparent, *and that 80% must be contiguous and centred.* Two thin opaque bands down the middle of the screen technically leave 80% transparency and are a total failure.

**C.J.** — Framing is a mixing concept too. You carve space around a vocal so it can sit there. You don't put a wall of guitars in the middle of the frequency range the voice needs. Foreground design is carving space, in a different medium, for the same reason.

## 8. Law Five: Sparingly, Darker, Simpler

**The law.** The near layer should contain, at most, one dominant element per frame at a time, and that element should be darker and simpler than the midground, not brighter and more detailed.

**Why darker.** Atmospheric perspective normally lightens distant things and darkens close things. The near layer is closest, so it trends dark. Dark reads as solid and near. This is free depth, and it's the only free depth in the whole system.

**Why simpler.** Because the midground carries the detail. If the near layer is also detailed, you have two detail layers competing, and the eye resolves the competition by looking at whichever is closer — the foreground — which is exactly what you don't want.

**Why sparingly.** Because each near element costs attention, and attention is the scarcest resource in the scene. A single strong tree frame in a forest path is worth more than five bushes. This is not a stylistic preference, it's an accounting fact.

**The failure mode.** *The hedge maze.* The artist generates eight foreground plants because the framework supports eight layers, and the scene becomes a corridor of leaves with no game in it. Support for a feature is not an instruction to use it.

## 9. The Sixth Law: The Sprite Must Be Able to Leave

**C.J.** — I said the philosophy reduces to one sentence and here it is, as a law of art rather than audio.

**The law.** Every foreground element must have a defined condition under which it is not present.

That condition can be spatial (it scrolls off and doesn't come back), rhythmic (it appears every eighth step), or probabilistic (it appears in 40% of screens). What it cannot be is *never*. A near element that is always present, always centred, and always the same is not a framing device. It's furniture, and the viewer will eventually perceive the screen as a frame around furniture rather than a window into a world.

The ability to leave is what makes presence mean something.

**L.S.** — In ParallaxForge terms, this is why the whip layer exists and why it's separate from the near foreground layer. The whip layer is the mechanism for departure: fast, sparse, unpredictable. It resets the eye between the more stable framing elements. A scene with a stable frame and no whip eventually feels static. A scene with a whip and no frame feels chaotic. You need both.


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

![Foreground sprite design plate](docs/foreground-sprite-plate.svg)

The diagram is a layout reference, not a substitute for testing the sprite in a real scene. The checkerboard represents genuine alpha; it must never be painted into the image. The action corridor is a deliberate opening in the composition, not leftover space.

**Review question:** if the checkerboard were replaced by the game scene, would the player, jump arc, and route remain immediately readable?

### The photographic plates

The SVG plate expresses the law as geometry. These photographic plates express it as a scene:

![Plate 1: tree silhouette](docs/images/plates/01-tree.jpg)

**Plate 1 — Type 1, Tree Silhouette.** The mass lives at the top and bottom edges. The centre is a hole, and the hole is the design.

![Plate 2: hanging foliage](docs/images/plates/02-hanging-foliage.jpg)

**Plate 2 — Type 2, Hanging Foliage.** Mass attaches to the top edge and ends in ragged tips in the upper third. The lower two-thirds remains open.

![Plate 3: broken arch](docs/images/plates/03-arch.jpg)

**Plate 3 — Type 3, Broken Arch.** Two piers support an incomplete span. The break prevents the structure from promising a doorway that the gameplay cannot use.

![Plate 4: fence](docs/images/plates/04-fence.jpg)

**Plate 4 — Type 4, Fence.** A low, sparse ground line, not a wall. It ends before the frame edge.

![Plate 5: rock](docs/images/plates/05-rock.jpg)

**Plate 5 — Type 5, Rock.** Heavy on the anchored side, with an open, angular silhouette. No enclosed negative shape suggests a passage.

![Plate 6: grass](docs/images/plates/06-grass.jpg)

**Plate 6 — Type 6, Grass.** One isolated tuft left of centre. Fine blade detail is allowed because it forms the silhouette; a continuous lawn is not.

### Law Four, demonstrated

![Plate 7: frame versus block](docs/images/plates/07-frame-vs-block.jpg)

**Plate 7 — Frame vs. Block.** Same path, same light, same figure. The left composition buries the figure under a closed canopy. The right moves the same mass to the corners and leaves the action corridor readable.

![Plate 8: the removal test](docs/images/plates/08-removal-test.jpg)

**Plate 8 — The Removal Test.** Without foreground, the valley reads flat. With one edge-anchored tree, the scene gains depth without losing the open centre. The foreground earns its place only if the second version is deeper and not less clear.

### The seven failure modes: learn from the rejected version

![F2–F7 failure-mode atlas: each pair shows the failed composition on the left and the correction on the right](docs/images/failure-plates/f2-f7-failure-atlas.jpg)

**Reading the atlas:** F2 Curtain, F3 Doorway, F4 Barrier, F5 Cave Mouth, F6 Lawn, and F7 Debris Storm. Read each pair from left to right: identify the obstruction or false visual promise first, then compare the correction. The individual tests and explanations follow below. **This contact sheet is an overview only; it is not a substitute for seven separately exported diptychs.** F2–F7 individual photographic files remain production deliverables and must not be marked complete until each file exists and is reviewed.

The failure side is not a straw man. Each example is a plausible mistake that can look attractive in an isolated asset preview. It fails when placed over the gameplay scene.

#### F1 — Canopy Closure (Type 1)

![Failure plate F1: canopy closure](docs/images/failure-plates/f1-canopy-closure.jpg)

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

![80/20 action-corridor coverage diagram](docs/80-20-corridor.svg)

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


# Part Five — Claude Code

## 14. The Skill File

Drop this in as a skill. It is the book compressed into something an agent can hold. The canonical copy lives at [`.claude/skills/foreground-sprite-design/SKILL.md`](.claude/skills/foreground-sprite-design/SKILL.md).

```markdown
# Skill: Foreground Sprite Design (Parallax)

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
```

*(Checklist, prompt pattern, validation and rejection criteria are in the skill file itself.)*

## 15. Generation Prompts by Type

The generic prompt works, but type-specific prompts work better. These are the seven to keep on hand.

- **Tree.** Silhouette of a single tree for a parallax foreground. Trunk rising from the bottom edge, canopy mass reaching the top corners. Wide clear opening through the centre of the canvas between the branches. Ragged leaf contour. No interior detail. Transparent alpha.
- **Hanging foliage.** Descending vine and leaf mass attached to the top edge, terminating in irregular ragged tips in the upper third. Lower two-thirds of the canvas fully transparent. Transparent alpha.
- **Arch.** Broken stone arch, two piers rising from the bottom edge, span incomplete with a deliberate gap at the centre of the top. Full-width opening beneath the span. Transparent alpha.
- **Fence.** Low wooden fence, posts and two rails, occupying the bottom 15% of the canvas only. Everything above transparent. Transparent alpha.
- **Rock.** Angular boulder silhouette anchored to the left edge, occupying the left third of the canvas, wide base, asymmetric top, one vertical face. Right two-thirds transparent. Transparent alpha.
- **Grass.** Sparse tuft of tall grass along the bottom edge, feathery tips, not spanning the full width. Everything above transparent. Transparent alpha.
- **Whip.** A single falling leaf, small, occupying under 10% of a rectangular transparent canvas. Pure black silhouette. Transparent alpha.

For image generators that cannot produce real alpha, use the two-track kit in [`docs/image-prompts.md`](docs/image-prompts.md).

## 16. Validation and Rejection

**C.J.** — Here's the thing about validation: it has to be able to say no. A validator that only measures and reports is a suggestion engine. A validator that rejects is a design law.

The distinction matters because agents are agreeable. Ask a model to generate a foreground sprite and it will generate one, and it will be pleased with itself, and if the only feedback loop is "does it exist" then you'll get a hundred sprites and a broken scene. The rejection list is what turns the loop into a design process.

The three hard rejections, in order of frequency:

1. **Opaque canvas.** Roughly half of naive generations. Non-negotiable.
2. **Painted checkerboard.** A quarter of them. Non-negotiable, and it will look fine in a thumbnail, which is exactly why it must be an automated check.
3. **Corridor coverage.** The interesting failure, because it's the one that looks beautiful. A gorgeous dense canopy that closes over the centre of the screen. Reject it. The scene will be worse for having it.

The one soft rejection. Interior detail competing with silhouette. This one you can argue about. But the argument should be won by the silhouette, because the silhouette is the part the player actually sees.

The hard rejections are implemented in [`tools/validate_sprite.py`](tools/validate_sprite.py).

## 17. The Agent’s Eye

The agent has no eye. What it has is a description of what an eye does.

Give it the description. Tell it that the human eye resolves motion and contrast first, that it will be drawn to the closest high-contrast element whether or not that element is the subject, that it processes the near layer in roughly a quarter-second, and that it will remember the scene's composition and not the sprite's detail.

Then ask it to predict what the viewer will notice. This is a cheap trick and it works remarkably well. An agent that has been told what attention does will usually design for attention.

**L.S.** — The version of this we use in ParallaxForge: the agent writes a one-sentence "attention report" for each foreground element before generating it. "This sprite will draw the eye to the upper-left corner and hold it there for roughly half a second as it crosses." If the report describes the corridor as the attention target, the sprite is wrong and you haven't drawn it yet.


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

All five are implemented in [`tools/validate_sprite.py`](tools/validate_sprite.py). To turn a black-on-white generation into a real alpha sprite, use [`tools/silhouette_to_alpha.py`](tools/silhouette_to_alpha.py).

## 21. Animation and the Whip Layer

Foreground elements animate differently from everything else in the stack, because they're the closest and the fastest.

The near foreground should have small, low-frequency motion: a canopy sway at maybe 0.5–1 Hz, amplitude under 2% of the sprite's width. Larger than that and it reads as wind in a storm rather than a breeze.

The whip layer should have no loop at all. Elements cross, and then they're gone. The failure mode of an animated whip layer is a loop short enough that the viewer perceives the period, at which point it becomes a metronome.

**Frame counts.** Near foreground: 2–4 frames, looped, is plenty. Nobody has ever complained that a foreground tree swayed in only three frames. Whip: as many frames as it takes to cross, no more.

**Minimum frame-strip deliverables.** Build two strips against the same locked camera and background:

- **Sway strip:** 2–4 frames of one canopy or grass tuft. Keep the anchor and silhouette footprint fixed; move only the outer tips. The first and last frames must join without a visible pop. The motion stays below 2% of sprite width.
- **Whip strip:** a single leaf crossing the upper-right region. Show the approach, crossing, and exit; use only as many frames as needed for a readable crossing. The final frame contains no leaf. Do not tile the strip into a loop.

For each strip, include a contact sheet and the individual numbered frames. Label frame order outside the artwork in the documentation, not inside the rendered image. Keep the scene, lighting, camera, and background identical across frames so the motion can be judged independently.

**The absence condition again.** Every animated foreground element must still have one. An element that sways forever in the same place is furniture that happens to move.

## 22. Worked Scene Build — From Empty Plane to Accepted Foreground

This is the production sequence for one complete scene. It is deliberately ordered so the foreground cannot hide a weak gameplay composition.

1. **Lock the gameplay plane.** Choose the target resolution and camera bounds. Place terrain, collision, player start, hazards, and the complete jump route. Save a screenshot before adding any parallax foreground.
2. **Draw the action corridor.** Mark the player envelope, jump arc, landing zone, and route continuation. Use the same corridor coordinates for every comparison render.
3. **Build the distant stack.** Add sky, far background, mid background, and near background. Keep their values muted and their scroll factors below 1.0. Render and save this as Scene A.
4. **Run the no-foreground review.** A reviewer must be able to identify the player, route, hazards, and landing zone. If not, repair the gameplay plane or background; do not add a foreground asset.
5. **Select one foreground type.** Record its anchor, opening pattern, scroll factor, absence condition, and attention report before generation. Generate a silhouette-first asset and validate genuine alpha.
6. **Composite one element.** Add it at its intended scroll factor. Render Scene B from the exact same camera and frame as Scene A. Do not adjust exposure, contrast, actor placement, or background between A and B.
7. **Measure the corridor.** Compute opaque coverage inside the marked corridor and verify at least 80% transparency. Confirm that the transparent region is contiguous and centred; a passing percentage with a broken central opening is still a failure.
8. **Run the removal test.** Compare A and B at native size and 25% scale. B must feel deeper while preserving or improving readability. If A is clearer and B adds no meaningful depth, remove the asset.
9. **Add motion only after the still passes.** Test 2–4 sway frames or a one-time whip crossing. Keep the camera and distant background fixed while checking relative movement.
10. **Record the result.** Store the source image, RGBA export, validation output, scene A/B screenshots, corridor measurement, and reviewer decision together. Mark every unrun engine test as NOT RUN.

The scene is accepted only when its evidence bundle can reproduce the decision. A beautiful isolated sprite is not acceptance evidence.

## 23. Scroll-Factor Math — Relative Motion Made Explicit

Let camera displacement be \\(\\Delta x_c\\), and let a layer's scroll factor be \\(s\\). The layer's screen displacement is:

\\[
\\Delta x_l = s \\cdot \\Delta x_c
\\]

Relative to the gameplay plane, whose factor is 1.0:

\\[
\\Delta x_{relative} = (s - 1) \\cdot \\Delta x_c
\\]

For a camera move of 100 pixels:

- Gameplay plane, \\(s=1.00\\): 100 px of layer movement.
- Near foreground, \\(s=1.25\\): 125 px; 25 px of relative lead.
- Fast foreground, \\(s=1.50\\): 150 px; 50 px of relative lead.
- Whip layer, \\(s=2.00\\): 200 px; 100 px of relative lead.

The sign depends on the engine's coordinate convention; the magnitude is the important comparison. A factor of 1.25 does not mean “25% larger” or “25% closer” in a physical measurement. It means the layer moves 25% farther than the gameplay plane for the same camera displacement. Treat the factor as a visual contract, then validate the resulting motion in the target engine.


# Part Seven — The Work

## 22. Exercises

**Exercise 1 — The 25% Test.** Take every foreground sprite in an existing project. Downscale each to 25%, desaturate to black on white. Name them. Count the failures.

**Exercise 2 — The Removal Test.** For each foreground element, render the scene twice: with and without. Ask a person who hasn't seen either which is *clearer*, and a different person which is *deeper*. If the clearer one is the one without, the element is a liability.

**Exercise 3 — Corridor Coverage.** Mark the action corridor on ten screenshots. Measure the opaque foreground coverage. Most projects fail the 80% rule on at least half their screens, and almost nobody knows this before they measure.

**Exercise 4 — The Empty Foreground.** Build a scene with no near layer at all and a whip layer only. See how much depth you can get from motion alone. This calibrates how little the near layer actually needs to do.

**Exercise 5 — The Attention Report.** Before generating anything, write the one-sentence attention report. Then generate. Then check the report against what the image actually does. Repeat until they match.

## 23. The Final Test

**C.J.** — Here's how you know it's done.

You show someone the scene. They play for a minute. Then you ask them about the tree.

They don't remember the tree. They remember the path, and the light, and the fact that they nearly fell off the ledge. The tree was there the whole time, doing its job, and it never once asked to be looked at.

That's the whole book. The rest is tables.

## 24. Closing

**L.S.** — We wrote this because the near layer was the only part of the stack without a law, and an undocumented layer gets filled with whatever is easiest to make. The law is short. It fits on one page, and it's in Appendix A. Everything else here is the working-out.

**C.J.** — And the working-out is worth doing, because the difference between a scene that feels like a place and a scene that feels like a picture of a place is almost always a single element, in the wrong place, that nobody had the rules to reject.

Put the tree at the edge. Leave the middle alone. Let it leave.


# Appendices

## Appendix A — The Master Checklist

One page. Print it. Tape it to the monitor.

```
BEFORE GENERATING
[ ] Type chosen from the catalog
[ ] Anchor edge chosen
[ ] Action corridor defined
[ ] Scroll factor set and > 1.0
[ ] Opening pattern described in words
[ ] Absence condition defined

AFTER GENERATING
[ ] Genuine alpha, not opaque, not checkerboard
[ ] Corridor ≥80% transparent, contiguous, centred
[ ] Silhouette reads at 25% scale
[ ] No enclosed dark shape reading as a passage
[ ] Interior detail does not compete with silhouette
[ ] Attention report points at the frame, not the corridor

IN SCENE
[ ] Scene reads without it (it should)
[ ] Scene reads deeper with it (it must)
[ ] At most one dominant near element per screen
[ ] Whip layer countable on one hand
```

## Appendix B — Glossary

**Action corridor** — the screen region containing the player and the readable gameplay. The near layer's obligation is defined relative to this.

**Absence condition** — the defined circumstance under which a foreground element is not present. Required for every element.

**Contiguous transparency** — transparent area that forms a single connected region. Two bands of transparency separated by opaque mass do not count as 80%.

**Near layer** — any layer with scroll factor greater than 1.0. Requires the full law.

**Opening pattern** — the deliberate arrangement of transparency within a sprite's canvas, described in words before generation.

**Scroll factor** — pixels of layer movement per pixel of camera movement. 1.0 is the gameplay plane.

**Silhouette-first** — designing the contour and the holes before any interior detail, on the assumption that the interior will not be read.

**Whip layer** — the fastest layer, containing sparse motion elements with no anchoring and no loop.

## Appendix C — The Plate Source

The reference plate lives at [`docs/foreground-sprite-plate.svg`](docs/foreground-sprite-plate.svg). It renders the six anchored types at common scale with checkerboard transparency and a dashed action-corridor rectangle overlaid. It is both a review artifact and the layout reference passed to Claude Code during generation.

The plate is deliberately monochrome. Colour in a law diagram is a distraction; the whole point is that the composition survives without it.

## Appendix D — Colophon

This book was written to be read by two kinds of reader: a human deciding where to put a tree, and a model deciding whether to reject one.

The laws were derived from the ParallaxForge V2 development process, where the seven-layer framework was built before anyone wrote down what the sixth and seventh layers were supposed to be. The philosophical frame — that a tool must be able to leave — comes from thirty years of building audio processors that deliberately refuse to announce themselves.

Published by Lewis Seals Publishing L3C under the PIXEL DSP series imprint. The cover and the publisher mark are both SVG and both obey the book: mass at the left edge, the centre left empty.

If there is an argument in here, it is this: the near layer is not a place to put extra art. It is the frame, and a frame that draws attention to itself is no longer a frame.


## Appendix E — Index

**Absence condition** — Part One, §9; Part Six, §§21–22; Appendix A  
**Action corridor** — Part One, §5; Part Four, §§12–13; Part Six, §22; Appendix B  
**Alpha channel / genuine transparency** — Part One, §5; Part Six, §20; Appendix A  
**Animation / frame strips** — Part Six, §21  
**Barrier (F4)** — Part Four, §13  
**Canopy closure (F1)** — Part Three, §11; Part Four, §13  
**Cave mouth (F5)** — Part Three, §11; Part Four, §13  
**Checkerboard trap** — Part One, §5; Part Six, §20  
**Curtain (F2)** — Part Three, §11; Part Four, §13  
**Debris storm (F7)** — Part Three, §11; Part Four, §13  
**Doorway (F3)** — Part Three, §11; Part Four, §13  
**Frame, don't block** — Part One, §7; Part Four, §13  
**Grass / lawn (F6)** — Part Three, §11; Part Four, §13  
**Near layer** — Part One, §§1–3; Appendix B  
**Removal test** — Part Four, §13; Part Six, §22  
**Scroll factor** — Part One, §6; Part Six, §§18, 21, 23; Appendix B  
**Silhouette-first** — Part One, §4; Part Three, §10; Appendix B  
**Sprite validation** — Part Six, §20; Appendix A  
**Whip layer** — Part One, §9; Part Three, §11; Part Six, §21; Appendix B


