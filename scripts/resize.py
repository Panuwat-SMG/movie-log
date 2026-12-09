#!/usr/bin/env python3
"""Resize an image to a max width and save as JPEG (needs Pillow).

Usage:
  python3 scripts/resize.py in.png out.jpg 400   # posters
  python3 scripts/resize.py in.jpg out.jpg 240   # people photos
"""
import sys
from PIL import Image


def resize(src: str, dst: str, max_w: int, quality: int = 85) -> tuple:
    im = Image.open(src)
    im = im.convert("RGBA") if im.mode in ("P", "LA") else im
    if im.mode == "RGBA":  # flatten transparency onto white
        bg = Image.new("RGB", im.size, (255, 255, 255))
        bg.paste(im, mask=im.split()[-1])
        im = bg
    im = im.convert("RGB")
    if im.width > max_w:
        im = im.resize((max_w, round(im.height * max_w / im.width)), Image.LANCZOS)
    im.save(dst, "JPEG", quality=quality, optimize=True, progressive=True)
    return im.size


if __name__ == "__main__":
    if len(sys.argv) != 4:
        raise SystemExit(__doc__)
    print(resize(sys.argv[1], sys.argv[2], int(sys.argv[3])))
