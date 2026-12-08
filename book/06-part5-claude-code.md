# Part Five — Claude Code

## 14. The Skill File

Drop this in as a skill. It is the book compressed into something an agent can hold. The canonical copy lives at [`.claude/skills/foreground-sprite-design/SKILL.md`](../.claude/skills/foreground-sprite-design/SKILL.md).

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

For image generators that cannot produce real alpha, use the two-track kit in [`docs/image-prompts.md`](../docs/image-prompts.md).

## 16. Validation and Rejection

**C.J.** — Here's the thing about validation: it has to be able to say no. A validator that only measures and reports is a suggestion engine. A validator that rejects is a design law.

The distinction matters because agents are agreeable. Ask a model to generate a foreground sprite and it will generate one, and it will be pleased with itself, and if the only feedback loop is "does it exist" then you'll get a hundred sprites and a broken scene. The rejection list is what turns the loop into a design process.

The three hard rejections, in order of frequency:

1. **Opaque canvas.** Roughly half of naive generations. Non-negotiable.
2. **Painted checkerboard.** A quarter of them. Non-negotiable, and it will look fine in a thumbnail, which is exactly why it must be an automated check.
3. **Corridor coverage.** The interesting failure, because it's the one that looks beautiful. A gorgeous dense canopy that closes over the centre of the screen. Reject it. The scene will be worse for having it.

The one soft rejection. Interior detail competing with silhouette. This one you can argue about. But the argument should be won by the silhouette, because the silhouette is the part the player actually sees.

The hard rejections are implemented in [`tools/validate_sprite.py`](../tools/validate_sprite.py).

## 17. The Agent’s Eye

The agent has no eye. What it has is a description of what an eye does.

Give it the description. Tell it that the human eye resolves motion and contrast first, that it will be drawn to the closest high-contrast element whether or not that element is the subject, that it processes the near layer in roughly a quarter-second, and that it will remember the scene's composition and not the sprite's detail.

Then ask it to predict what the viewer will notice. This is a cheap trick and it works remarkably well. An agent that has been told what attention does will usually design for attention.

**L.S.** — The version of this we use in ParallaxForge: the agent writes a one-sentence "attention report" for each foreground element before generating it. "This sprite will draw the eye to the upper-left corner and hold it there for roughly half a second as it crosses." If the report describes the corridor as the attention target, the sprite is wrong and you haven't drawn it yet.
