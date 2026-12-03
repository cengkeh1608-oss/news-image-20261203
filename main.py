#!/usr/bin/env python3
"""Entry for news-image-20261203: copy the committed broadsheet image to the output dir.

Self-checks the competition gate before copying: PNG magic bytes, size at most
1 MiB, and width/height at most 1024 pixels (read from the PNG IHDR chunk).
Exits nonzero if any check fails.
"""
import os
import shutil
import struct
import sys

MAX_BYTES = 1048576
MAX_DIM = 1024
PNG_MAGIC = b"\x89PNG\r\n\x1a\n"


def check_image(path):
    with open(path, "rb") as fh:
        data = fh.read()
    if len(data) > MAX_BYTES:
        print(f"image too large: {len(data)} bytes", file=sys.stderr)
        return False
    if not data.startswith(PNG_MAGIC):
        print("image is not a PNG", file=sys.stderr)
        return False
    if len(data) < 24 or data[12:16] != b"IHDR":
        print("PNG missing IHDR chunk", file=sys.stderr)
        return False
    width, height = struct.unpack(">II", data[16:24])
    if width > MAX_DIM or height > MAX_DIM:
        print(f"image dimensions too large: {width}x{height}", file=sys.stderr)
        return False
    return True


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        print("MAKEFUN_OUTPUT_DIR is not set", file=sys.stderr)
        return 1
    src = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
    if not check_image(src):
        return 1
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")
    shutil.copyfile(src, dst)
    return 0


if __name__ == "__main__":
    sys.exit(main())
