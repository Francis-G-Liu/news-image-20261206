# news-image-20261206

[![make.fun](https://make.fun/badge/Francis-G-Liu/news-image-20261206.svg)](https://make.fun/c/news-image-20261206)

make.fun live badge: owner=Francis-G-Liu, repository news-image-20261206.
Competition: https://make.fun/c/news-image-20261206

One image summing up the world's news of **Sunday 6 December 2026**:
55 stories across six continents (Asia 15, Europe 11, Africa 7,
North America 10, South America 6, Oceania 6), each of which
happened or was first reported on that day. Saturday events are
labelled SAT; US and oil markets are labelled FRI CLOSE (Friday's
close, stated whole on Sunday).

## Run

```sh
python3 main.py
```

`main.py` (standard library only) validates `entry.png` chunk by
chunk — PNG signature, per-chunk CRCs, IHDR dimension caps
(at most 1024x1024), the 1 MiB size cap, and IEND with no trailing
bytes — then writes the identical bytes to the output directory
(`$MAKEFUN_OUTPUT_DIR`, else `/output`, else beside `main.py`).
Two runs write byte-identical files.

`build_image.py` (Pillow, local build helper only) renders the sheet
with measured wrap and overflow assertions on every text block.

## Files

- `main.py` — submitted entrypoint (no arguments)
- `entry.png` — the 1024x1024 news sheet
- `build_image.py` — local renderer that produced `entry.png`
- `PROGRESS.md` — story list, fact checks, and build notes
- `LICENSE` — MIT

---
ref=weyfgvzj
