#!/usr/bin/env python3
"""Entry program for news-image-20261205 (Python 3.13, stdlib only).

The finished picture lives beside this file as entry.png: a 1024x1024
front page for Saturday 5 December 2026 ("THE WORLD IN ONE DAY",
evening edition), drawn at build time by render.py with Pillow. This
program copies those bytes unchanged to /output/entry.png. For a local
check outside the grader container, point MAKEFUN_OUTPUT_DIR at a
scratch folder:

    mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
"""

import os
import shutil
import struct
import sys

BYTE_CAP = 1048576
SIDE_CAP = 1024


def png_dimensions(path):
    with open(path, "rb") as fh:
        head = fh.read(24)
    if len(head) < 24 or head[:8] != b"\x89PNG\r\n\x1a\n":
        return None
    if head[12:16] != b"IHDR":
        return None
    return struct.unpack(">II", head[16:24])


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "entry.png")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    shutil.copyfile(source, os.path.join(out_dir, "entry.png"))

    size = os.path.getsize(source)
    dims = png_dimensions(source)
    notes = []
    if size > BYTE_CAP:
        notes.append("entry.png is %d bytes; the cap is %d" % (size, BYTE_CAP))
    if dims is None:
        notes.append("entry.png does not read as a PNG with an IHDR header")
    elif dims[0] > SIDE_CAP or dims[1] > SIDE_CAP:
        notes.append("entry.png is %dx%d; each side caps at %d"
                     % (dims[0], dims[1], SIDE_CAP))
    for note in notes:
        print("picture cap: " + note, file=sys.stderr)
    if not notes:
        print("entry.png copied: %d bytes, %dx%d" % (size, dims[0], dims[1]),
              file=sys.stderr)


if __name__ == "__main__":
    main()
