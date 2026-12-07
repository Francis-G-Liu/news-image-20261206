#!/usr/bin/env python3
"""Entry program for make.fun news-image-20261206 (Sunday 6 December 2026).

Standard library only. Copies the repository's entry.png to the output
directory (/output in the grader, MAKEFUN_OUTPUT_DIR locally) and checks
the gate limits: whole PNG, at most 1024x1024, at most 1 MiB.
The image itself is drawn by build_image.py (local builder).
"""
import os
import shutil
import struct
import sys
from pathlib import Path

MAX_BYTES = 1048576
MAX_W = 1024
MAX_H = 1024
PNG_SIG = b"\x89PNG\r\n\x1a\n"


def png_size(data: bytes):
    assert data[:8] == PNG_SIG, "entry.png is not a PNG"
    assert data[12:16] == b"IHDR", "PNG has no IHDR first chunk"
    w, h = struct.unpack(">II", data[16:24])
    # Walk every chunk to IEND so a truncated file fails here, not at the gate.
    import binascii

    pos = 8
    seen_iend = False
    while pos + 12 <= len(data):
        (length,) = struct.unpack(">I", data[pos:pos + 4])
        ctype = data[pos + 4:pos + 8]
        body = data[pos + 8:pos + 8 + length]
        (crc,) = struct.unpack(">I", data[pos + 8 + length:pos + 12 + length])
        assert binascii.crc32(ctype + body) & 0xFFFFFFFF == crc, f"bad CRC in {ctype!r}"
        pos += 12 + length
        if ctype == b"IEND":
            seen_iend = True
            break
    assert seen_iend and pos == len(data), "PNG does not end cleanly at IEND"
    return w, h


def main() -> int:
    here = Path(__file__).resolve().parent
    src = here / "entry.png"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    data = src.read_bytes()
    assert 0 < len(data) <= MAX_BYTES, f"entry.png is {len(data)} bytes (max {MAX_BYTES})"
    w, h = png_size(data)
    assert 1 <= w <= MAX_W and 1 <= h <= MAX_H, f"entry.png is {w}x{h} (max {MAX_W}x{MAX_H})"
    dst = out_dir / "entry.png"
    shutil.copyfile(src, dst)
    assert dst.read_bytes() == data, "copied bytes differ from source"
    print(f"entry.png: {len(data)} bytes, {w}x{h} -> {dst}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
