"""The shared look of every render, animation, thumbnail and idea image: one background colour
and rounded corners. The other scripts import it.

BACKGROUND: #1A1A1A
In Blender, set the World or compositor background to hex 1A1A1A, with Color Management
View Transform Standard and Look None, so the render keeps that exact colour.

Usage: python style.py <in.png|webp|gif> <out.png|webp>
Restyles a finished image or animation whose source is gone: its background (its most common
colour) becomes BACKGROUND and its corners are rounded.
Needs: pip install pillow numpy
"""
import sys

import numpy as np
from PIL import Image, ImageDraw, ImageSequence

BACKGROUND_HEX = "#1A1A1A"
BACKGROUND = tuple(int(BACKGROUND_HEX[i : i + 2], 16) for i in (1, 3, 5))
RADIUS = 0.04  # corner radius, as a fraction of the image width
TOLERANCE = 60  # how far a colour can be from the old background and still move with it


def recolour(image, old):
    """image (RGB) with colour `old` moved to BACKGROUND. Colours near it move in part, so
    anti-aliased edges keep their blend; anything farther than TOLERANCE stays as it is."""
    a = np.asarray(image.convert("RGB"), float)
    old = np.array(old, float)
    w = np.clip(1 - np.abs(a - old).max(axis=2, keepdims=True) / TOLERANCE, 0, 1)
    shifted = a + (np.array(BACKGROUND, float) - old) * w
    return Image.fromarray(np.clip(np.rint(shifted), 0, 255).astype(np.uint8), "RGB")


def corner_mask(size):
    """An L mask of the given size with rounded, anti-aliased corners."""
    w, h = size
    s = 4
    big = Image.new("L", (w * s, h * s), 0)
    ImageDraw.Draw(big).rounded_rectangle([0, 0, w * s - 1, h * s - 1], round(w * RADIUS * s), fill=255)
    return big.resize(size, Image.LANCZOS)


def round_corners(image, mask=None):
    """image as RGBA with transparent rounded corners (pass a corner_mask to reuse it)."""
    out = image.convert("RGBA")
    alpha = np.minimum(np.asarray(out.getchannel("A")), np.asarray(mask or corner_mask(out.size)))
    out.putalpha(Image.fromarray(alpha))
    return out


def main_colour(image):
    """The most common colour of an image: its background."""
    return max(image.convert("RGB").getcolors(image.width * image.height))[1]


if __name__ == "__main__":
    src, dst = sys.argv[1], sys.argv[2]
    source = Image.open(src)
    first = source.convert("RGB")
    old, mask = main_colour(first), corner_mask(first.size)
    frames, durations = [], []
    for frame in ImageSequence.Iterator(source):
        frames.append(round_corners(recolour(frame, old), mask))
        durations.append(frame.info.get("duration", 50))
    if len(frames) == 1:
        frames[0].save(dst, quality=90) if dst.lower().endswith(".webp") else frames[0].save(dst)
    else:
        frames[0].save(dst, save_all=True, append_images=frames[1:], duration=durations, loop=0, quality=90, method=6)
    print(f"{dst}: {len(frames)} frame(s), background #{bytes(old).hex().upper()} -> {BACKGROUND_HEX}")
