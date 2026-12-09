# Image Prompts for FOREGROUND — Gemini / Imagen Production Kit

Gemini and Imagen cannot reliably produce true alpha channels. Any prompt that asks for "transparent background" gives you a painted checkerboard, a flat white field, or a grey card. So the kit has two tracks:

- **Track A — Book plates.** Photoreal scenes that demonstrate each law. Printed in the book. No alpha needed.
- **Track B — Sprite extractions.** Pure black silhouette on pure white, converted to real alpha with `tools/silhouette_to_alpha.py`, then checked with `tools/validate_sprite.py`.

Both tracks share one Global Style Block so the set reads as one book.

## Status

| Asset | Status | File |
|---|---|---|
| Plates 1–8 | generated | `docs/images/plates/` |
| Cover art (photographic alt.) | generated | `docs/images/cover-art.jpg` |
| F1 canopy closure | generated | `docs/images/failure-plates/f1-canopy-closure.jpg` |
| F2–F7 combined atlas | generated | `docs/images/failure-plates/f2-f7-failure-atlas.jpg` (overview only) |
| F2–F7 individual diptychs | **to do** | prompts below |
| Whip (correct), Law 3 motion plate, region-map photo | **to do** | prompts below |
| 80/20 corridor diagram | source added | `docs/80-20-corridor.svg` |
| Chapter 21 sway/whip frame strips | **to do** | frame-strip brief below |
| Six-plate photographic composite | **to do** | composite brief below |
| Track B sprite extractions (all seven types) | **to do** | template below |

## 1. The Global Style Block

Paste at the start of every prompt in both tracks. Do not paraphrase it.

```
GLOBAL STYLE — apply to every image in this series:
Photorealistic cinematic render, shot on a 35mm lens at f/4,
shallow but not extreme depth of field. Natural overcast light,
no lens flare, no god rays, no HDR bloom. Muted desaturated
palette: charcoal, slate, moss, weathered stone, cold daylight.
Fine film grain, no digital sharpening. No text, no watermarks,
no UI elements, no logos. Composition is wide and quiet — the
subject sits at the frame edge, never the centre.
```

Overcast light kills the god-ray temptation. The muted palette preserves "darker and simpler". 35mm at f/4 separates the near element without stock-photo bokeh. "Subject at the frame edge" is the entire law, baked into the style.

## 2. Track A — Book Plates

### Master template

```
[GLOBAL STYLE BLOCK]

SUBJECT: [TYPE DESCRIPTION]
FRAMING: A side-view game-like composition, seen straight-on
as if through a camera that tracks horizontally. [EDGE] of the
frame is filled with [FOREGROUND ELEMENT] in near-silhouette,
dark and slightly soft-focus as the closest object to the lens.
The centre and [OPPOSITE SIDE] of the frame are open, showing
[AIR / SKY / MIST] and a distant [MIDGROUND] at lower contrast.
The middle of the frame is deliberately empty and readable.

RENDER NOTES: The foreground element reads as a single mass.
Its contour is ragged and irregular. It is not detailed — it is
a shape with light falling on it. Nothing in the centre competes
for attention.
```

### Plate 1 — Tree Silhouette

```
[GLOBAL STYLE BLOCK]
SUBJECT: A single bare winter tree, seen from the trunk up.
FRAMING: A side-view composition. The tree's trunk enters from
the bottom edge and its canopy spreads into the top corners of
the frame, dark and heavy. A wide clear gap opens through the
centre between the trunk and the canopy — the middle third of
the frame is empty air. Beyond the tree, a pale misty valley
and a distant treeline sit at low contrast. The tree is the
darkest thing in the picture and occupies only the edges.
RENDER NOTES: The canopy reads as a silhouette mass, not
individual leaves. Three or more distinct sky-gaps are visible
through it. The trunk is a strong vertical, off-centre.
```

### Plate 2 — Hanging Foliage

```
[GLOBAL STYLE BLOCK]
SUBJECT: Hanging ivy and thin vines descending from above.
FRAMING: Side-view. The top quarter of the frame is filled with
dark trailing foliage, thinning into ragged irregular tips that
terminate well above centre. The lower two-thirds of the frame
is entirely clear — pale mist and a low stone wall in the
distance. The foliage never crosses the middle of the image.
RENDER NOTES: The tips are irregular and pointed, not a straight
line. Nothing descends past the upper third. No curtain effect.
```

### Plate 3 — Broken Arch

```
[GLOBAL STYLE BLOCK]
SUBJECT: A ruined stone gateway, two thick piers with a broken span.
FRAMING: Side-view, head-on. Two weathered stone piers rise from
the bottom edge at the left and right thirds. The span between
them is broken — a deliberate gap at the top centre where stone
has fallen away, showing pale sky through it. The full width
beneath the span is open and empty, misty ground receding.
RENDER NOTES: The arch does not read as a doorway — the gap in
the span prevents it. Weathered, irregular, not symmetrical.
```

### Plate 4 — Fence

```
[GLOBAL STYLE BLOCK]
SUBJECT: A low weathered wooden fence.
FRAMING: Side-view. The fence occupies only the bottom sixth of
the frame — a dark horizontal line of posts and two rails. The
upper five-sixths is open, showing an empty field and pale
overcast sky. The fence does not span the full width; it ends
before the right edge.
RENDER NOTES: Low, sparse, broken in places. It reads as a
ground line, not a barrier.
```

### Plate 5 — Rock

```
[GLOBAL STYLE BLOCK]
SUBJECT: A single angular boulder.
FRAMING: Side-view. A dark jagged rock mass anchors the left
third of the frame, rising from the bottom edge with one strong
vertical face and a wide irregular base. The right two-thirds
of the frame is completely open — pale mist, distant flat
terrain. There is no enclosed dark shape in the rock.
RENDER NOTES: Heavy, asymmetric, one flat face catching light.
The silhouette does not suggest a cave mouth or passage.
```

### Plate 6 — Grass

```
[GLOBAL STYLE BLOCK]
SUBJECT: A sparse tuft of tall dry grass.
FRAMING: Side-view. A single loose cluster of grass occupies the
bottom edge of the frame, feathery and thin, roughly a third of
the frame width, positioned left of centre. Everything above it
is empty — pale field, low mist. The tuft does not continue
across the frame.
RENDER NOTES: Fine detail in the blades is the point here — the
texture is the silhouette. Sparse, not a lawn.
```

### Plate 7 — Law Four: Frame vs. Block

```
[GLOBAL STYLE BLOCK]
SUBJECT: Two versions of the same scene, side by side.
FRAMING: A pale misty forest path with a small human figure
standing at centre, small in frame, slightly off-centre.
On the LEFT half, a dense dark canopy of foreground foliage
closes over the centre of the frame, burying the figure in
shadow. On the RIGHT half, the identical scene and identical
foliage, but the canopy mass has moved to the top corners only,
leaving the centre completely open and the figure clearly
visible against pale mist.
RENDER NOTES: The two halves are the same scene, same light,
same figure position. Only the foreground mass has moved.
No dividing text or labels.
```

### Plate 8 — The Removal Test

```
[GLOBAL STYLE BLOCK]
SUBJECT: Two versions of the same empty landscape, side by side.
FRAMING: A flat misty valley with a distant treeline. The LEFT
half has no foreground element at all — the frame is entirely
open and reads flat. The RIGHT half is the identical valley with
a single dark tree silhouette framing the left edge, its canopy
reaching the top corner, the centre still completely open.
RENDER NOTES: Identical camera position, identical light,
identical distance haze. The only difference is the presence of
the tree at the edge. The right half must read as noticeably
deeper without being busier.
```

### Cover art (photographic alternative; `--aspect-ratio 2:3`)

The shipped cover is the SVG at `docs/cover/foreground-cover.svg`. Type cannot be set reliably in a generated image, so use this only for promo shots, and composite the SVG text layer over it.

```
[GLOBAL STYLE BLOCK]
SUBJECT: Book cover artwork for a design manual on foreground composition.
FRAMING: A wide misty forest path at dusk, seen straight-on.
A single large dark tree trunk and canopy frame the extreme left
edge and top corner only. The centre of the frame is completely
open — a pale receding path, low mist, a distant treeline. The
composition is mostly empty and very quiet.
RENDER NOTES: The empty centre is the subject. Leave clear space
in the upper third and lower third for title and byline
typography. No text in the image.
```

## 3. Failure-Mode Plates

The book names a failure mode per type and, until these exist, never shows them. Each is a diptych: failure left, correction right, same scene, same light; only the foreground mass moves. Use the Global Style Block verbatim.

**F1 — Canopy closure (Type 1)** — *generated.*
```
SUBJECT: Two versions of one forest path, side by side.
LEFT: a foreground tree whose branches close densely over the centre of the frame, sealing the sky-gaps, burying the path in dark mass.
RIGHT: the identical tree with the canopy pulled back to the top corners, three clear sky-gaps visible, the centre completely open.
RENDER NOTES: Same trunk, same light. Only the canopy mass has moved. No labels, no divider.
```

**F2 — Curtain (Type 2)**
```
SUBJECT: Two versions of a jungle corridor, side by side.
LEFT: hanging vines descending all the way to the bottom edge, forming an unbroken translucent curtain across the frame.
RIGHT: the identical vines terminating in ragged tips in the upper third, lower two-thirds entirely clear.
```

**F3 — Doorway (Type 3)**
```
SUBJECT: Two versions of a ruined stone arch, side by side.
LEFT: a complete, symmetrical arch with close-set piers, reading as a walkable doorway that has no path through it.
RIGHT: the same arch with the span broken at the top centre and the piers pushed wide, showing open mist through the gap.
```

**F4 — Barrier (Type 4)**
```
SUBJECT: Two versions of a field, side by side.
LEFT: a tall dense fence with close posts filling a third of the frame height, reading as a wall.
RIGHT: the identical fence at under a sixth of frame height, sparse, broken in two places, ending before the right edge.
```

**F5 — Cave mouth (Type 5)**
```
SUBJECT: Two versions of a canyon, side by side.
LEFT: a boulder whose silhouette accidentally encloses a dark arched negative shape, reading as a passage.
RIGHT: the identical boulder with a notch cut through the enclosed shape so no passage is suggested.
```

**F6 — Lawn (Type 6)**
```
SUBJECT: Two versions of a meadow, side by side.
LEFT: a continuous unbroken band of tall grass spanning the full frame width along the bottom edge.
RIGHT: the same grass in one sparse tuft left of centre, a third of the width, the rest of the bottom edge empty.
```

**F7 — Debris storm (Type 7)**
```
SUBJECT: Two versions of an open sky scene, side by side.
LEFT: a dozen leaves and debris crossing the frame at once, reading as a particle bug or weather.
RIGHT: one single leaf, small, in the upper right, everything else empty.
```

## 4. Remaining Single Plates

**Whip layer, correct (Type 7)**
```
SUBJECT: A single falling leaf, very small in frame.
FRAMING: Side-view, wide. One dark leaf in the upper right third with a faint motion streak behind it. The entire remainder of the frame is empty pale mist. Nothing else moves.
RENDER NOTES: Under 10% of the frame. Countable on one hand.
```

**Law 3 — the scroll factor, shown**
```
SUBJECT: A near foreground element caught mid-motion.
FRAMING: Side-view. A dark tree at the extreme left edge, its trunk and canopy smeared horizontally with realistic motion blur as the fastest object in frame. Behind it, sharp: a misty valley and a distant treeline. The blur on the foreground and the sharpness behind it are the entire subject.
RENDER NOTES: The blur reads as correct, not as camera shake.
```

**Region map, photographic**
```
SUBJECT: Annotated composition reference for a parallax scene.
FRAMING: A completed misty forest path scene from Plate 1, overlaid with thin clean white drafting lines dividing the frame into nine zones, and a single dashed white rectangle marking the central action corridor. The annotation is minimal, technical, drafting-style — not decorative.
RENDER NOTES: The underlying scene is identical to Plate 1. Lines are thin, white, 1px, no glow.
```

## 5. Track B — Sprite Extraction

Template:

```
[GLOBAL STYLE BLOCK]
SUBJECT: [TYPE] rendered as a pure flat black silhouette.
BACKGROUND: Pure white, completely uniform, edge to edge.
No gradient, no shadow on the background, no grey.
COMPOSITION: Full rectangular canvas. The black mass occupies
only [REGION] of the canvas. The remaining [PERCENT]% is pure
white and completely empty.
CONTOUR: Ragged, irregular, organic. Hard crisp edges with no
soft focus, no glow, no blur, no drop shadow.
FORBIDDEN: grey pixels, gradients, painted checkerboard, texture
inside the black, any colour, any background scenery.
```

| Type | Region | Percent white |
|---|---|---|
| Tree | bottom edge + top corners | 70 |
| Hanging foliage | top edge, upper third | 70 |
| Arch | left and right thirds + broken top span | 65 |
| Fence | bottom 15% only, not full width | 85 |
| Rock | left third | 65 |
| Grass | bottom edge, left-of-centre, one third wide | 88 |
| Whip (leaf) | small, centred, under 10% of canvas | 92 |

Extract and check:

```bash
python tools/silhouette_to_alpha.py plate-tree.png sprite-tree.png
python tools/validate_sprite.py sprite-tree.png --corridor 0.2,0.25,0.6,0.6
```

## 6. Generation Notes

- **Aspect ratios.** 16:9 for interior plates, 2:3 or 3:4 for the cover. Gemini handles wide better than tall; generate wide and crop if you need tall.
- **Consistency.** Imagen does not accept seeds in the consumer interface. Use the verbatim style block, identical phrasing of the framing clause, and generate the whole set in one chat session.
- **Negative prompting.** No separate field. Put prohibitions in the prompt body, capitalised: no god rays, no lens flare, no bokeh, no drop shadow, no text, no checkerboard, no gradient background.
- **It will centre the subject.** Every prompt fights this with an explicit "edge" clause and a "centre is empty" clause. Expect two to four regenerations per plate; the centre-empty clause needs the most insistence.
- **Detail creep.** Keep "reads as a single mass, not individual leaves" in the prompt and reject anything that ignores it. That rejection is Law One.
- **Resolution.** Generate at the largest size available, then upscale once with a mild sharpener. Do not let the generator upscale: it invents detail, which is exactly the failure the book is against.
- **The attention report.** Before accepting a plate, write: "This image will draw the eye to ___ and hold it there." If the blank is not the frame edge, regenerate.


## 7. Additional production plates and animation strips

The combined F2–F7 atlas is a review overview only. Export each failure mode as its own 16:9 diptych file; do not crop all six pairs out of a single low-resolution contact sheet. Every diptych uses the Global Style Block above verbatim, identical scene/camera/light on both sides, and changes only the foreground mass.

**Required individual files**

- `f2-curtain.jpg`
- `f3-doorway.jpg`
- `f4-barrier.jpg`
- `f5-cave-mouth.jpg`
- `f6-lawn.jpg`
- `f7-debris-storm.jpg`

The F2–F7 scene descriptions in Section 3 are the approved subject prompts. Do not simplify away their failure/correction contrast. F1 already has its own file.

**Six-plate photographic composite — photographic sibling of the SVG plate**

Use six separate photographic scene crops in one consistent wide contact sheet, one per anchored type (tree, hanging foliage, broken arch, fence, rock, grass). Each crop must show the type integrated into a muted, misty game-like scene, not a cut-out sprite on a checkerboard. Keep the scale and tonal treatment consistent. The existing SVG remains the geometric reference; this composite is its photographic companion, not a replacement.

**Chapter 21 sway strip**

Generate a 2–4 frame horizontal strip of the same foreground canopy. Keep trunk, anchor, camera, lighting, background, and silhouette footprint fixed. Only the outer canopy tips move slightly between frames; total displacement stays below 2% of sprite width. The first and final frames must loop without a visible pop. No labels or frame numbers inside the art.

**Chapter 21 whip crossing strip**

Generate a short non-looping horizontal strip showing one small leaf entering, crossing the upper-right region, and leaving the frame. Keep the background and camera fixed. The final frame contains no leaf. The leaf remains under 10% of the frame and is the only moving object. No labels or frame numbers inside the art.

All generated strips must also be exported as individual numbered frames. The contact strip is for review; the numbered frames are the engine inputs.
