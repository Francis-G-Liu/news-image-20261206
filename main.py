#!/usr/bin/env python3
"""Entry program for make.fun news-image-20261206 (Python 3.13, stdlib only).

The entry image is the entry.png shipped beside this file — a 1024x1024
front page drawn by generate.py. This program copies it to the output
directory (/output in the grader, $MAKEFUN_OUTPUT_DIR locally), so two
runs always write byte-identical output. It also checks the gate's limits
(PNG/JPEG, at most 1 MiB, at most 1024x1024) and names any refusal on
stderr; the copy happens either way.

Local run:
    mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
"""

import os
import shutil
import struct
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "entry.png")
MAX_BYTES = 1048576
MAX_W = MAX_H = 1024


def png_size(head):
    """(width, height) from a PNG IHDR, else None."""
    if len(head) >= 24 and head[:8] == b"\x89PNG\r\n\x1a\n" and head[12:16] == b"IHDR":
        return struct.unpack(">II", head[16:24])
    return None


def jpeg_size(head):
    """(width, height) from the first JPEG frame header, else None."""
    if len(head) < 3 or head[0] != 0xFF or head[1] != 0xD8 or head[2] != 0xFF:
        return None
    at = 2
    while at + 9 <= len(head) and head[at] == 0xFF:
        marker = head[at + 1]
        if marker == 0xFF:
            at += 1
        elif marker == 0x01 or 0xD0 <= marker <= 0xD8:
            at += 2
        elif 0xC0 <= marker <= 0xCF and marker not in (0xC4, 0xC8, 0xCC):
            height, width = struct.unpack(">HH", head[at + 5:at + 9])
            return width, height
        elif marker in (0xD9, 0xDA):
            return None
        else:
            at += 2 + struct.unpack(">H", head[at + 2:at + 4])[0]
    return None


def refusals(path):
    """Gate limits this picture is past, one line each (empty when valid)."""
    nbytes = os.path.getsize(path)
    with open(path, "rb") as fh:
        head = fh.read(min(nbytes, 4 * 1024 * 1024))
    size = png_size(head) or jpeg_size(head)
    found = []
    if nbytes > MAX_BYTES:
        found.append(f"picture cap: entry.png is {nbytes:,} bytes (max {MAX_BYTES:,})")
    if size is None:
        found.append("picture: entry.png is neither a PNG nor a JPEG whose size can be read")
    elif size[0] > MAX_W or size[1] > MAX_H:
        found.append(f"picture cap: entry.png is {size[0]}x{size[1]} pixels (max {MAX_W}x{MAX_H})")
    elif size[0] < 1 or size[1] < 1:
        found.append(f"picture cap: entry.png is {size[0]}x{size[1]} pixels (min 1x1)")
    return found


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    shutil.copyfile(SRC, os.path.join(out_dir, "entry.png"))
    bad = refusals(SRC)
    if bad:
        print(f"main.py: copied entry.png, but the gate refuses it ({len(bad)} "
              f"{'reason' if len(bad) == 1 else 'reasons'}):", file=sys.stderr)
        for line in bad:
            print(f"  {line}", file=sys.stderr)


if __name__ == "__main__":
    main()
