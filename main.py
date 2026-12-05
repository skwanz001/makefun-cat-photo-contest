#!/usr/bin/env python3
"""Cutest Cat Photo Contest entry.

Writes the finished picture to /output/entry.png.

The picture is an original illustration made for this bounty: a tiny
cream-and-ginger kitten fast asleep, curled inside a chunky knitted
mustard-yellow beanie, one paw draped over the brim, in warm golden-hour
light. We have no real cat photo, so this is a drawing/illustration,
which the bounty explicitly allows ("a photo, a drawing or an
illustration").

The finished PNG ships in this repository as entry.png (1024x1024,
under the 1 MiB gate cap). This program only copies it to the output
path the grader expects, using the standard library only.
"""

import os
import shutil
import struct
import sys

SOURCE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
OUTPUT = "/output/entry.png"
MAX_BYTES = 1_048_576
MAX_DIM = 1024


def check_png(path: str) -> tuple[int, int, int]:
    """Validate the shipped PNG against the bounty gate.

    Returns (width, height, size). Raises ValueError on any failure.
    """
    with open(path, "rb") as f:
        head = f.read(33)
    if head[:8] != b"\x89PNG\r\n\x1a\n":
        raise ValueError("entry.png is not a PNG file")
    width, height = struct.unpack(">II", head[16:24])
    if width > MAX_DIM or height > MAX_DIM:
        raise ValueError(f"image {width}x{height} exceeds {MAX_DIM}x{MAX_DIM}")
    size = os.path.getsize(path)
    if size > MAX_BYTES:
        raise ValueError(f"image {size} bytes exceeds {MAX_BYTES} byte cap")
    return width, height, size


def main() -> int:
    width, height, size = check_png(SOURCE)
    os.makedirs(os.path.dirname(OUTPUT), exist_ok=True)
    shutil.copyfile(SOURCE, OUTPUT)
    print(f"wrote {OUTPUT} ({width}x{height}, {size} bytes)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
