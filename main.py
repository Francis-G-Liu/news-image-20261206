#!/usr/bin/env python3
"""make.fun entrypoint for news-image-20261206 (v21).

Validates the bundled entry.png against the competition gate
(whole PNG, at most 1 MiB, at most 1024x1024) and copies it to
the output directory. Standard library only, no network.
"""
import os
import shutil
import struct
import sys
import zlib

PNG_SIG = b"\x89PNG\r\n\x1a\n"
MAX_BYTES = 1048576
MAX_DIM = 1024


def check_png(data):
    if not data.startswith(PNG_SIG):
        raise ValueError("not a PNG")
    pos = len(PNG_SIG)
    width = height = None
    seen_iend = False
    idat = b""
    while pos + 8 <= len(data):
        (length,) = struct.unpack(">I", data[pos:pos + 4])
        ctype = data[pos + 4:pos + 8]
        body = data[pos + 8:pos + 8 + length]
        (crc,) = struct.unpack(">I", data[pos + 8 + length:pos + 12 + length])
        if zlib.crc32(ctype + body) & 0xFFFFFFFF != crc:
            raise ValueError("bad CRC in chunk %r" % ctype)
        if ctype == b"IHDR":
            width, height = struct.unpack(">II", body[:8])
        elif ctype == b"IDAT":
            idat += body
        elif ctype == b"IEND":
            seen_iend = True
            break
        pos += 12 + length
    if not seen_iend or width is None:
        raise ValueError("truncated PNG")
    zlib.decompress(idat)  # image data must decode
    if width > MAX_DIM or height > MAX_DIM:
        raise ValueError("image too large: %dx%d" % (width, height))
    return width, height


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    with open(src, "rb") as fh:
        data = fh.read()
    if len(data) > MAX_BYTES:
        raise ValueError("entry.png exceeds 1 MiB")
    width, height = check_png(data)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")
    with open(dst, "wb") as fh:
        fh.write(data)
    print("entry.png ok: %dx%d, %d bytes -> %s" % (width, height, len(data), dst))


if __name__ == "__main__":
    sys.exit(main())
