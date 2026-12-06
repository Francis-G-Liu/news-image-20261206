#!/usr/bin/env python3
"""Entrypoint: write the front-page image to the output directory.

The image itself is drawn by draw.py (PIL, local build) and shipped as
entry.png; this stdlib-only program copies it byte for byte, which is
the kit's simplest-entry form. Both grader runs therefore write
identical bytes.
"""
import os
import sys

MAX_BYTES = 1048576  # kit gate: at most 1 MiB


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")
    with open(src, "rb") as f:
        data = f.read()
    if len(data) > MAX_BYTES:
        raise SystemExit("entry.png exceeds the 1 MiB gate")
    with open(dst, "wb") as f:
        f.write(data)
    return 0


if __name__ == "__main__":
    sys.exit(main())
