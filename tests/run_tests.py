#!/usr/bin/env python3
"""Self-test for the tools. Builds synthetic sprites and checks the validator says the right thing."""
import os, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFilter

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "tools"))
from validate_sprite import validate          # noqa: E402
from silhouette_to_alpha import convert       # noqa: E402

W, H = 800, 600


def tree(closed=False):
    """Edge-anchored tree: canopy in the top corners, trunk at the left, soft edges."""
    m = Image.new("L", (W, H), 0)
    d = ImageDraw.Draw(m)
    d.polygon([(0, 0), (260, 0), (200, 120), (90, 180), (0, 220)], fill=255)
    d.polygon([(W, 0), (560, 0), (620, 110), (720, 170), (W, 210)], fill=255)
    d.rectangle([60, 180, 130, H], fill=255)
    if closed:
        d.rectangle([0, 60, W, 340], fill=255)        # canopy closes over the corridor
    m = m.filter(ImageFilter.GaussianBlur(1.2))
    img = Image.new("RGBA", (W, H), (20, 20, 20, 0))
    img.putalpha(m)
    return img


def check(name, ok):
    print(("ok   " if ok else "FAIL ") + name)
    return ok


def codes(img):
    return {r[1] for r in validate(img) if r[0] == "REJECT"}


def main():
    good = []
    good.append(check("good tree passes", not codes(tree())))
    good.append(check("closed canopy rejected", "corridor coverage" in codes(tree(closed=True))))
    opaque = Image.new("RGBA", (W, H), (30, 30, 30, 255))
    good.append(check("opaque canvas rejected", "opaque canvas" in codes(opaque)))
    chk = np.zeros((H, W, 4), np.uint8)
    yy, xx = np.mgrid[0:H, 0:W]
    chk[..., :3] = np.where(((yy // 10 + xx // 10) % 2)[..., None] == 0, 247, 227)
    chk[..., 3] = 255
    good.append(check("painted checkerboard rejected", "painted checkerboard" in codes(Image.fromarray(chk, "RGBA"))))
    split = tree()
    a = np.asarray(split).copy()
    a[:, 380:420, 3] = 255                                # a wall down the middle
    good.append(check("split corridor rejected", bool(codes(Image.fromarray(a, "RGBA")))))
    sil = Image.new("L", (W, H), 255)
    ImageDraw.Draw(sil).ellipse([20, 300, 200, 580], fill=0)
    out = convert(sil.filter(ImageFilter.GaussianBlur(1)))
    ar = np.asarray(out)[..., 3]
    good.append(check("silhouette_to_alpha: white->0, black->255, soft edge", ar[10, 780] == 0 and ar[440, 110] == 255 and ((ar > 0) & (ar < 255)).any()))
    sys.exit(0 if all(good) else 1)


if __name__ == "__main__":
    main()
