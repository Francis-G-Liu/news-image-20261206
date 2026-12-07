# 6 December 2026 in one image

[![make.fun](https://img.shields.io/badge/make.fun-news--image--20261206-blue)](https://make.fun/c/news-image-20261206)
[![owner](https://img.shields.io/badge/owner-Francis--G--Liu-lightgrey)](https://github.com/Francis-G-Liu/news-image-20261206)

A one-page newspaper front page summing up the world's news of **Sunday 6 December 2026**:
the lead stories (Israel's new government, Spain's right-bloc majority, the Riyadh tower
strike, Gaza, Ukraine, a record El Niño), regional briefs across six continents, and a full
sports scoreboard led by the Abu Dhabi Grand Prix finale.

## Run

The entry program copies the shipped image to the output directory:

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts
```

To redraw the image from source (Python 3 + Pillow):

```sh
python3 render.py
```

`render.py` is deterministic: two runs produce byte-identical `entry.png`
(1024×1024, under 1 MiB).

## Files

- `main.ts` — entrypoint: copies `entry.png` to `/output` and checks the gate limits.
- `render.py` — draws the front page.
- `entry.png` — the rendered image.
- `LICENSE` — MIT.

---
Built for [make.fun](https://make.fun/c/news-image-20261206) · ref=weyfgvzj
