#!/usr/bin/env python3
"""Entry point for the 6 December 2026 one-image news sheet.

The sheet itself ships in the repository as entry.png. This program
checks that the file is a complete, well-formed PNG inside the
competition limits (at most 1024x1024 pixels, at most 1 MiB) and
then writes those exact bytes to the output directory, so two runs
always produce identical output.
"""

import os
import struct
import sys
import zlib

PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"
MAX_BYTES = 1024 * 1024
MAX_DIMENSION = 1024


def fail(message):
    raise SystemExit(f"entry.png rejected: {message}")


def check_png(data):
    if len(data) > MAX_BYTES:
        fail(f"{len(data)} bytes exceeds the 1 MiB cap")
    if not data.startswith(PNG_SIGNATURE):
        fail("missing PNG signature")

    pos = len(PNG_SIGNATURE)
    saw_ihdr = False
    saw_iend = False
    while pos < len(data):
        if pos + 8 > len(data):
            fail("truncated chunk header")
        length = struct.unpack(">I", data[pos:pos + 4])[0]
        kind = data[pos + 4:pos + 8]
        end = pos + 8 + length + 4
        if end > len(data):
            fail(f"chunk {kind!r} runs past end of file")
        payload = data[pos + 8:pos + 8 + length]
        crc_stored = struct.unpack(">I", data[pos + 8 + length:end])[0]
        if zlib.crc32(kind + payload) & 0xFFFFFFFF != crc_stored:
            fail(f"bad CRC in chunk {kind!r}")
        if kind == b"IHDR":
            if saw_ihdr:
                fail("duplicate IHDR")
            saw_ihdr = True
            width, height = struct.unpack(">II", payload[:8])
            if width > MAX_DIMENSION or height > MAX_DIMENSION:
                fail(f"dimensions {width}x{height} exceed 1024x1024")
            if width == 0 or height == 0:
                fail("zero dimension in IHDR")
        elif kind == b"IEND":
            saw_iend = True
            pos = end
            break
        pos = end

    if not saw_ihdr:
        fail("no IHDR chunk")
    if not saw_iend:
        fail("no IEND chunk")
    if pos != len(data):
        fail("trailing bytes after IEND")


def output_dir():
    env = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env:
        return env
    if os.path.isdir("/output"):
        return "/output"
    return os.path.dirname(os.path.abspath(__file__))


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "entry.png")
    with open(source, "rb") as fh:
        data = fh.read()
    check_png(data)
    target_dir = output_dir()
    os.makedirs(target_dir, exist_ok=True)
    target = os.path.join(target_dir, "entry.png")
    with open(target, "wb") as fh:
        fh.write(data)
    print(f"wrote {target} ({len(data)} bytes)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
