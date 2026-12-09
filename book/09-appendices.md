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

The reference plate lives at [`docs/foreground-sprite-plate.svg`](../docs/foreground-sprite-plate.svg). It renders the six anchored types at common scale with checkerboard transparency and a dashed action-corridor rectangle overlaid. It is both a review artifact and the layout reference passed to Claude Code during generation.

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
