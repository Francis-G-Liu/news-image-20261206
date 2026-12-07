# Sunday 6 December 2026 — The World in One Day

make.fun entry for competition `news-image-20261206` (v20).

One 1024x1024 image summing up the world's news of Sunday
6 December 2026: a newspaper front page with 51 stories across six
continents — an illustrated Gaza lead story, the Abu Dhabi F1 finale,
The Gambia election result, the Hormuz tanker attacks and Ukraine's
barrage/IMF deal as lead panels, a numbers band, a sport strip, 18
regional briefs and 24 one-line reports. Every story happened, or was
first reported, on 6 December 2026 (any time zone); Saturday events
and Friday market closes are labelled as such.

## Run

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

`main.py` (stdlib only) validates `entry.png` against the gate
(whole PNG, ≤1 MiB, ≤1024×1024) and copies it to the output
directory. `build_image.py` (Pillow, local helper) regenerates the
image deterministically from the story data in the script.

## License

MIT — see LICENSE.
