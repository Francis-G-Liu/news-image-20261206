#!/usr/bin/env python3
"""make.fun entrypoint for news-image-20261206 (v22).

Standard-library only. Checks that the bundled entry.png is a
complete, decodable 1024x1024 PNG within the 1 MiB gate, then
copies it into the output directory. No network access.
"""
import os
import struct
import sys
import zlib

SIGNATURE = b"\x89PNG\r\n\x1a\n"
EXPECTED_W = 1024
EXPECTED_H = 1024
MAX_BYTES = 1048576


def inspect_png(data):
    if data[:8] != SIGNATURE:
        raise ValueError("entry.png: bad PNG signature")
    offset = 8
    width = height = None
    compressed = bytearray()
    finished = False
    while offset + 12 <= len(data):
        (chunk_len,) = struct.unpack(">I", data[offset:offset + 4])
        chunk_type = data[offset + 4:offset + 8]
        chunk_body = data[offset + 8:offset + 8 + chunk_len]
        (stored_crc,) = struct.unpack(
            ">I", data[offset + 8 + chunk_len:offset + 12 + chunk_len])
        if zlib.crc32(chunk_type + chunk_body) & 0xFFFFFFFF != stored_crc:
            raise ValueError("entry.png: CRC mismatch in %r" % chunk_type)
        if chunk_type == b"IHDR":
            width, height = struct.unpack(">II", chunk_body[:8])
        elif chunk_type == b"IDAT":
            compressed += chunk_body
        elif chunk_type == b"IEND":
            finished = True
            break
        offset += 12 + chunk_len
    if not finished or width is None:
        raise ValueError("entry.png: truncated file")
    zlib.decompress(bytes(compressed))
    if (width, height) != (EXPECTED_W, EXPECTED_H):
        raise ValueError(
            "entry.png: expected %dx%d, got %dx%d"
            % (EXPECTED_W, EXPECTED_H, width, height))
    return width, height


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "entry.png")
    with open(source, "rb") as handle:
        payload = handle.read()
    if len(payload) > MAX_BYTES:
        raise ValueError("entry.png: %d bytes exceeds 1 MiB gate" % len(payload))
    width, height = inspect_png(payload)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.png")
    with open(target, "wb") as handle:
        handle.write(payload)
    print("entry.png ok: %dx%d, %d bytes -> %s"
          % (width, height, len(payload), target))
    return 0


if __name__ == "__main__":
    sys.exit(main())
