<p align="center">
  <img src="docs/cover/foreground-cover.png" alt="FOREGROUND: The Design Law of the Near Layer, book cover" width="380">
</p>

# FOREGROUND — The Design Law of the Near Layer

**Lewis James Seals Jr. · Chris Johnson (Airwindows)** · Lewis Seals Publishing L3C · PIXEL DSP · *Airwindows Classroom* series

A field manual for parallax foreground sprites, written for humans and for Claude Code. It exists because the near layer was the only part of a parallax stack with no law, and an undocumented layer gets filled with whatever is easiest to make.

> The best processing is the one you don't hear. The best foreground is the one you don't see.

Built from the ParallaxForge V2 seven-layer framework. The book is short on purpose: six laws, seven sprite types, a rejection list.

## The law in one screen

1. **Silhouette before detail** — readable at 25% scale in pure black.
2. **Transparency is structural** — alpha is the medium, not the background.
3. **The scroll factor is a promise** — above 1.0 means near foreground, and it must behave like it.
4. **Frame, don't block** — at least 80% of the action corridor transparent, contiguous and centred.
5. **Sparingly, darker, simpler** — one dominant element, low contrast budget.
6. **The sprite must be able to leave** — every element has a defined absence condition.

## Read it

| | |
|---|---|
| [`BOOK.md`](BOOK.md) | the whole book in one file (generated) |
| [`book/`](book) | chapters, one file per part |
| `FOREGROUND.epub` | built by `tools/build.sh` when pandoc is installed |

## Repo map

```
book/                      manuscript (front matter, preface, Parts 1-7, appendices)
docs/cover/                foreground-cover.svg (source) + .png (preview); lewis-seals-publishing-logo.svg + .png
docs/foreground-sprite-plate.svg   six-type diagram: checkerboard = alpha, red dashes = corridor
docs/80-20-corridor.svg             contiguous action-corridor coverage diagram
docs/images/plates/        Plates 1-8, photographic
docs/images/failure-plates/ F1 diptych + F2–F7 overview atlas (individual F2–F7 pending)
docs/image-prompts.md      Gemini/Imagen kit: style block, plates, failure plates, sprite extraction
.claude/skills/            foreground-sprite-design and foreground-cover skills for Claude Code
tools/                     validate_sprite.py, silhouette_to_alpha.py, build.sh
tests/run_tests.py         self-test for the tools
```

## Use it with Claude Code

Clone the repo, or copy `.claude/skills/` into your project. The sprite skill makes the agent write the pre-generation checklist (type, anchor, scroll factor, corridor, opening pattern, absence condition, attention report) before it generates anything, and reject on the book's criteria instead of repairing.

## Tools

```bash
pip install -r requirements.txt

# black-on-white generation -> real RGBA sprite (soft edges kept)
python tools/silhouette_to_alpha.py plate-tree.png sprite-tree.png

# the book's automated checks; exit 1 on any REJECT
python tools/validate_sprite.py sprite-tree.png --corridor 0.2,0.25,0.6,0.6

python tests/run_tests.py     # self-test
./tools/build.sh              # BOOK.md (+ FOREGROUND.epub with pandoc)
```

The validator implements opaque-canvas, painted-checkerboard, corridor-coverage/contiguity and flat-fill rejections, plus a warning for hard 0/255 alpha edges. It cannot judge silhouette quality or enclosed "cave mouth" shapes; those stay a human (or agent) call.

## Status

Done: manuscript Parts 1-7 and appendices, cover SVG, sprite plate SVG, 80/20 corridor diagram, Plates 1–8, F1 diptych, F2–F7 overview atlas, both skills, validator and converter.

Still to do (tracked in `docs/image-prompts.md`):

- Individual F2–F7 failure-plate exports (the combined atlas is an overview only)
- Whip plate, Law 3 motion-blur plate, photographic region map
- Chapter 21 frame-strip illustrations
- Photographic sibling composite, Chapter 21 frame strips, and three additional photographic plates (whip, scroll-factor motion, region map)
- Track B sprite extractions for all seven types

## Publisher

<p align="center">
  <img src="docs/cover/lewis-seals-publishing-logo.png" alt="Lewis Seals Publishing L3C" width="560">
</p>

Published by **Lewis Seals Publishing L3C** under the **PIXEL DSP** series imprint. The publisher mark is a decaying pixel waveform: mass at the left edge, the rest left quiet, which is the book's own law applied to a logo.

## Licence

Not yet chosen. Add a `LICENSE` before making the repo public (the ParallaxForge repo is MIT; the book text and images may warrant a different licence such as CC BY-NC-SA).
