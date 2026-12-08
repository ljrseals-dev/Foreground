#!/usr/bin/env python3
"""Validate a foreground sprite against the FOREGROUND laws (book ch. 5, 7, 16, 20).

    python tools/validate_sprite.py sprite.png [--corridor x,y,w,h]

--corridor is the action corridor as FRACTIONS of the canvas (default 0.2,0.25,0.6,0.6).
Exit status 1 if any REJECT fires. WARN never fails the run.

REJECT  opaque canvas             alpha has no genuine transparency
REJECT  painted checkerboard      repeating alternating luminance tiles in RGB
REJECT  corridor coverage         corridor < 80% transparent, or transparency not contiguous
REJECT  flat fill in corridor     one opaque colour covers > 5% of the corridor
WARN    hard alpha edge           no partial-alpha pixels on the boundary (cut-out, not drawn)
"""
import argparse
import sys
from collections import deque

import numpy as np
from PIL import Image

TRANSPARENT = 16          # alpha below this counts as transparent
OPAQUE = 200


def corridor_box(shape, frac):
    h, w = shape
    x, y, cw, ch = frac
    x0, y0 = int(x * w), int(y * h)
    return x0, y0, min(w, x0 + max(1, int(cw * w))), min(h, y0 + max(1, int(ch * h)))


def largest_region_fraction(mask: np.ndarray) -> float:
    """Fraction of True cells that sit in the single largest 4-connected region (on a <=96px grid)."""
    h, w = mask.shape
    step = max(1, max(h, w) // 96)
    m = mask[::step, ::step]
    if not m.any():
        return 0.0
    seen = np.zeros_like(m, dtype=bool)
    best = 0
    for sy, sx in zip(*np.nonzero(m)):
        if seen[sy, sx]:
            continue
        q, n = deque([(sy, sx)]), 0
        seen[sy, sx] = True
        while q:
            y, x = q.popleft()
            n += 1
            for ny, nx in ((y + 1, x), (y - 1, x), (y, x + 1), (y, x - 1)):
                if 0 <= ny < m.shape[0] and 0 <= nx < m.shape[1] and m[ny, nx] and not seen[ny, nx]:
                    seen[ny, nx] = True
                    q.append((ny, nx))
        best = max(best, n)
    return best / float(m.sum())


def looks_like_checkerboard(lum: np.ndarray) -> bool:
    """Tile means alternate across both neighbours and match diagonally, at 8/10/16/20/32 px."""
    for p in (8, 10, 16, 20, 32):
        th, tw = lum.shape[0] // p, lum.shape[1] // p
        if th < 4 or tw < 4:
            continue
        M = lum[: th * p, : tw * p].reshape(th, p, tw, p).mean(axis=(1, 3))
        horiz = np.abs(M[:, :-1] - M[:, 1:])
        vert = np.abs(M[:-1, :] - M[1:, :])
        diag = np.abs(M[:-1, :-1] - M[1:, 1:])
        hit = (horiz[:-1, :] > 6) & (vert[:, :-1] > 6) & (diag < 3)
        if hit.mean() > 0.30:
            return True
    return False


def validate(img: Image.Image, frac=(0.2, 0.25, 0.6, 0.6)):
    rgba = np.asarray(img.convert("RGBA"))
    rgb, a = rgba[..., :3].astype(np.float32), rgba[..., 3]
    lum = rgb @ np.array([0.299, 0.587, 0.114], dtype=np.float32)
    results = []

    if a.min() > 0:
        results.append(("REJECT", "opaque canvas", "alpha minimum is %d; no genuine transparency" % a.min()))
    # checkerboard: look at RGB where the sprite claims to be transparent AND where it is opaque
    if looks_like_checkerboard(lum):
        results.append(("REJECT", "painted checkerboard", "alternating luminance tiles found in RGB"))

    x0, y0, x1, y1 = corridor_box(a.shape, frac)
    c = a[y0:y1, x0:x1]
    transparent = c < TRANSPARENT
    cover = transparent.mean()
    contig = largest_region_fraction(transparent) * cover
    if cover < 0.80:
        results.append(("REJECT", "corridor coverage", "corridor is %.0f%% transparent (need >= 80%%)" % (cover * 100)))
    elif contig < 0.80:
        results.append(("REJECT", "corridor split", "only %.0f%% of the corridor is one contiguous opening (need >= 80%%)" % (contig * 100)))

    opaque_px = rgba[y0:y1, x0:x1][c > OPAQUE][:, :3]
    if len(opaque_px):
        _, counts = np.unique((opaque_px // 4).reshape(-1, 3), axis=0, return_counts=True)
        if counts.max() / c.size > 0.05:
            results.append(("REJECT", "flat fill in corridor", "one colour covers %.0f%% of the corridor" % (counts.max() / c.size * 100)))

    edge = (np.abs(np.diff(a.astype(np.int16), axis=1)) > 0).sum() + (np.abs(np.diff(a.astype(np.int16), axis=0)) > 0).sum()
    partial = ((a > 0) & (a < 255)).sum()
    if a.min() == 0 and edge > 0 and partial < 0.01 * edge:
        results.append(("WARN", "hard alpha edge", "no partial-alpha pixels; reads as a cut-out, not a drawn silhouette"))

    if not any(r[0] == "REJECT" for r in results):
        results.insert(0, ("PASS", "sprite", "corridor %.0f%% transparent, %.0f%% contiguous" % (cover * 100, contig * 100)))
    return results


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("sprite")
    ap.add_argument("--corridor", default="0.2,0.25,0.6,0.6")
    a = ap.parse_args()
    frac = tuple(float(v) for v in a.corridor.split(","))
    if len(frac) != 4:
        ap.error("--corridor needs x,y,w,h")
    res = validate(Image.open(a.sprite), frac)
    for level, name, msg in res:
        print(f"{level:6} {name}: {msg}")
    sys.exit(1 if any(r[0] == "REJECT" for r in res) else 0)


if __name__ == "__main__":
    main()
