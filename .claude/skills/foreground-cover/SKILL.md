---
name: foreground-cover
description: Generate or regenerate the FOREGROUND book cover in the PIXEL DSP sticker series (Airwindows Classroom). Use when asked for a book cover, a cover variant, a series sticker, or a thumbnail of the FOREGROUND manual.
---

# Skill: FOREGROUND Book Cover (Sticker Series)

Canonical source: `docs/cover/foreground-cover.svg` (PNG preview alongside).

## Series contract (invariant across every variant)
- Imprint: PIXEL DSP — bottom right, letter-spaced 8px, 21px, #8a969c
- Publisher line: LEWIS SEALS PUBLISHING L3C — directly under the imprint, right-aligned, 15px/600/+4ls, #6f7b80. Full lockup: `docs/cover/lewis-seals-publishing-logo.svg`
- Series badge: "AIRWINDOWS CLASSROOM" — top left, pill, 2px stroke
- Byline: LEWIS JAMES SEALS JR / with CHRIS JOHNSON · AIRWINDOWS
- Sticker treatment: die-cut white border, 40px, rounded 72px,
  rotated -2deg, single soft drop shadow, on neutral #e8e6e2 sheet
- Palette: bg #14171a · daylight #dfe4e6 · muted #8a969c · moss #5c6e52
- Type: Helvetica-family, title 112/800/+4ls, subtitle 33/400/+2.4ls

## The cover obeys the book (non-negotiable)
1. Opaque mass lives at the LEFT EDGE and TOP-LEFT CORNER only.
2. The centre and right two-thirds must remain open and readable.
3. Exactly one dominant silhouette element. Never two.
4. Title sits in the open upper-right, right-aligned. Never centred.
5. Foreground mass is DARKER than the field behind it (#0b0d0f on #14171a).

## Generation order
1. Draw the art field rounded rect and its clipPath first.
2. Place mist and path gradients — the empty centre exists before the tree.
3. Place the canopy, then the trunk, then one bare branch.
4. Place vignette.
5. Place text last, in the open areas only.

## Validation (reject, do not repair)
- [ ] Title or byline overlaps the opaque mass → reject
- [ ] Centre third of the art field is more than 15% opaque → reject
- [ ] More than one dominant silhouette → reject
- [ ] Tree lighter than the field behind it → reject
- [ ] Badge, imprint, publisher line, or byline missing or restyled → reject
- [ ] Sticker border under 30px or rotation not -2deg → reject
- [ ] Any text baked into the art field rather than placed as SVG text → reject

## Variants (permitted)
- `--mood dusk|dawn|winter` : shift field #14171a → #1a1518 / #181a16 / #131820
- `--ratio 2:3|16:9` : 2:3 for cover (default), 16:9 for banner/social
- `--imprint-only` : sticker badge alone on transparent, for merch

## Forbidden
- Photoreal raster generation for the final cover. SVG only.
- Adding a second tree "for balance."
- Centring the title.
- Any checkerboard, any gradient mesh, any glow, any lens flare.

## Attention report (write before generating)
"This cover will draw the eye to ___ ." Expected answer: the left
edge. If the answer is the title, the composition has failed.

## Render to print
`magick -density 300 docs/cover/foreground-cover.svg foreground-cover.png` gives roughly 6600×9900, fine for a 6×9 trade paperback wrap.
