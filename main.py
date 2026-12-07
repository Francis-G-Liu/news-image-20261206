#!/usr/bin/env python3
"""Entry point for news-image-20261206 (Python 3.13, standard library only).

Validates the shipped entry.png chunk by chunk (signature, CRCs, IHDR
caps, IEND with no trailing bytes) and writes the identical bytes to
the output directory. Two runs therefore write byte-identical files.
"""
import binascii
import os
import struct
import sys

MAX_BYTES = 1048576
MAX_DIM = 1024
PNG_SIG = b"\x89PNG\r\n\x1a\n"


def validate(data):
    assert len(data) <= MAX_BYTES, f"entry.png is {len(data)} bytes, over 1 MiB"
    assert data[:8] == PNG_SIG, "missing PNG signature"
    pos = 8
    seen_ihdr = False
    seen_iend = False
    width = height = None
    while pos < len(data):
        assert pos + 8 <= len(data), "truncated chunk header"
        length = struct.unpack(">I", data[pos:pos + 4])[0]
        ctype = data[pos + 4:pos + 8]
        end = pos + 8 + length + 4
        assert end <= len(data), f"truncated chunk {ctype!r}"
        payload = data[pos + 8:pos + 8 + length]
        crc_stored = struct.unpack(">I", data[pos + 8 + length:end])[0]
        crc_actual = binascii.crc32(ctype + payload) & 0xFFFFFFFF
        assert crc_actual == crc_stored, f"CRC mismatch in chunk {ctype!r}"
        if not seen_ihdr:
            assert ctype == b"IHDR", "first chunk must be IHDR"
            assert length == 13, "IHDR must be 13 bytes"
            width, height = struct.unpack(">II", payload[:8])
            assert 0 < width <= MAX_DIM and 0 < height <= MAX_DIM, (
                f"dimensions {width}x{height} exceed 1024x1024")
            seen_ihdr = True
        if ctype == b"IEND":
            assert length == 0, "IEND must be empty"
            seen_iend = True
            pos = end
            break
        pos = end
    assert seen_ihdr, "no IHDR chunk"
    assert seen_iend, "no IEND chunk"
    assert pos == len(data), "trailing bytes after IEND"
    return width, height


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    with open(src, "rb") as fh:
        data = fh.read()
    width, height = validate(data)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        out_dir = "/output" if os.path.isdir("/output") else here
    os.makedirs(out_dir, exist_ok=True)
    out = os.path.join(out_dir, "entry.png")
    with open(out, "wb") as fh:
        fh.write(data)
    print(f"entry.png OK: {width}x{height}, {len(data)} bytes -> {out}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
