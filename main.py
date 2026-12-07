#!/usr/bin/env python3
"""Entrypoint for the Sunday 6 December 2026 news-sheet entry.

The finished sheet travels with the repository as entry.png. At run
time this script proves the file is a complete PNG inside the
competition limits (no wider or taller than 1024 pixels, no larger
than 1 MiB) and then copies those exact bytes to the output folder,
so back-to-back runs always agree byte for byte.
"""

import os
import struct
import sys
import zlib

SIGNATURE = b"\x89PNG\r\n\x1a\n"
BYTE_CAP = 1024 * 1024
PIXEL_CAP = 1024


class BadPicture(Exception):
    pass


def inspect_png(blob):
    """Return (width, height) or raise BadPicture with the reason."""
    if len(blob) > BYTE_CAP:
        raise BadPicture(f"{len(blob)} bytes, over the 1 MiB cap")
    if blob[:8] != SIGNATURE:
        raise BadPicture("first eight bytes are not the PNG signature")

    width = height = None
    cursor = 8
    while True:
        if cursor + 8 > len(blob):
            raise BadPicture("file ends inside a chunk header")
        size = struct.unpack(">I", blob[cursor:cursor + 4])[0]
        kind = blob[cursor + 4:cursor + 8]
        stop = cursor + 8 + size + 4
        if stop > len(blob):
            raise BadPicture(f"chunk {kind.decode('latin1')} overruns the file")
        body = blob[cursor + 8:cursor + 8 + size]
        stored_crc = struct.unpack(">I", blob[cursor + 8 + size:stop])[0]
        if zlib.crc32(kind + body) & 0xFFFFFFFF != stored_crc:
            raise BadPicture(f"CRC mismatch in chunk {kind.decode('latin1')}")
        if kind == b"IHDR":
            if width is not None:
                raise BadPicture("second IHDR chunk")
            width, height = struct.unpack(">II", body[:8])
            if not (1 <= width <= PIXEL_CAP and 1 <= height <= PIXEL_CAP):
                raise BadPicture(f"IHDR says {width}x{height}, outside 1..1024")
        cursor = stop
        if kind == b"IEND":
            break

    if width is None:
        raise BadPicture("no IHDR chunk found")
    if cursor != len(blob):
        raise BadPicture("extra bytes trail after IEND")
    return width, height


def pick_output_folder():
    named = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if named:
        return named
    if os.path.isdir("/output"):
        return "/output"
    return os.path.dirname(os.path.abspath(__file__))


def run():
    folder = os.path.dirname(os.path.abspath(__file__))
    with open(os.path.join(folder, "entry.png"), "rb") as handle:
        blob = handle.read()
    try:
        width, height = inspect_png(blob)
    except BadPicture as problem:
        print(f"entry.png refused: {problem}", file=sys.stderr)
        return 1
    out_folder = pick_output_folder()
    os.makedirs(out_folder, exist_ok=True)
    destination = os.path.join(out_folder, "entry.png")
    with open(destination, "wb") as handle:
        handle.write(blob)
    print(f"entry.png {width}x{height}, {len(blob)} bytes -> {destination}")
    return 0


if __name__ == "__main__":
    sys.exit(run())
