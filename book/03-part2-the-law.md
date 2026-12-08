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
