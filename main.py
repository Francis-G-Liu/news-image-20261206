#!/usr/bin/env python3
"""news-image-20261206 v20 entry program (Python 3.13, stdlib only).

The repository holds the finished front-page image; this program
checks it against the competition gate (whole PNG, at most 1 MiB,
at most 1024x1024) and copies the identical bytes to the output
directory, so both grader runs write the same file.
"""
import os
import struct
import sys
import zlib
from pathlib import Path

MAX_BYTES = 1048576
MAX_W = 1024
MAX_H = 1024
PNG_SIG = b"\x89PNG\r\n\x1a\n"


def check_png(data):
    """Return a list of gate problems found in the PNG bytes."""
    problems = []
    if len(data) > MAX_BYTES:
        problems.append(f"entry.png is {len(data)} bytes (max {MAX_BYTES})")
    if not data.startswith(PNG_SIG):
        return problems + ["entry.png does not start with the PNG signature"]
    pos = len(PNG_SIG)
    width = height = None
    seen_iend = False
    while pos + 8 <= len(data):
        (length,) = struct.unpack(">I", data[pos:pos + 4])
        ctype = data[pos + 4:pos + 8]
        end = pos + 8 + length + 4
        if end > len(data):
            problems.append(f"chunk {ctype!r} runs past the end of the file")
            break
        body = data[pos + 8:pos + 8 + length]
        (crc_stored,) = struct.unpack(">I", data[pos + 8 + length:end])
        if zlib.crc32(ctype + body) & 0xFFFFFFFF != crc_stored:
            problems.append(f"chunk {ctype!r} has a bad CRC")
        if ctype == b"IHDR" and length >= 8:
            width, height = struct.unpack(">II", body[:8])
        if ctype == b"IEND":
            seen_iend = True
            if end != len(data):
                problems.append("bytes follow the IEND chunk")
            break
        pos = end
    if not seen_iend:
        problems.append("no IEND chunk")
    if width is None:
        problems.append("no IHDR chunk")
    elif not (1 <= width <= MAX_W and 1 <= height <= MAX_H):
        problems.append(f"image is {width}x{height} (max {MAX_W}x{MAX_H})")
    return problems


def main():
    here = Path(__file__).resolve().parent
    data = (here / "entry.png").read_bytes()
    problems = check_png(data)
    if problems:
        for p in problems:
            print(f"gate: {p}", file=sys.stderr)
        return 1
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.png").write_bytes(data)
    print(f"wrote entry.png ({len(data)} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
