#!/usr/bin/env python3
"""Turn a black-on-white silhouette generation into a real RGBA sprite.

Image generators cannot return true alpha. Generate pure black on pure white
(see docs/image-prompts.md, Track B), then run this. Darkness becomes opacity,
so anti-aliased edges stay soft (the book, ch. 20: a hard 0/255 edge reads as pasted).

    python tools/silhouette_to_alpha.py plate-tree.png sprite-tree.png
"""
import argparse
import numpy as np
from PIL import Image


def convert(src: Image.Image, white_cut: int = 6) -> Image.Image:
    lum = np.asarray(src.convert("L"), dtype=np.float32)
    alpha = 255.0 - lum
    alpha[alpha < white_cut] = 0          # kill near-white halo / JPEG noise
    alpha = np.clip(alpha * (255.0 / max(1.0, alpha.max())), 0, 255).astype(np.uint8)
    out = np.zeros((*alpha.shape, 4), dtype=np.uint8)   # RGB = black
    out[..., 3] = alpha
    return Image.fromarray(out, "RGBA")


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("src")
    ap.add_argument("dst")
    ap.add_argument("--white-cut", type=int, default=6, help="alpha values below this become 0 (default 6)")
    a = ap.parse_args()
    convert(Image.open(a.src), a.white_cut).save(a.dst)
    print(f"wrote {a.dst}")


if __name__ == "__main__":
    main()
