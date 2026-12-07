# Sunday 6 December 2026 — The World in One Day

![make.fun](https://img.shields.io/badge/make.fun-news--image--20261206-red)
![owner](https://img.shields.io/badge/owner-Francis--G--Liu-blue)
![license](https://img.shields.io/badge/license-MIT-green)
![image](https://img.shields.io/badge/image-1024x1024_PNG-orange)

make.fun entry for competition `news-image-20261206` (v21).

One 1024x1024 image summing up the world's news of Sunday
6 December 2026: a newspaper front page with 60+ stories across
six continents — the Gaza strike that killed Hamas's military
chief as the lead, the Abu Dhabi F1 finale (Verstappen's win,
champion Antonelli's 442 points, Red Bull 485 vs McLaren 484),
the Hormuz tanker claims, Ukraine's drone barrage and IMF deal,
The Gambia's election result, the MH370 search resuming, the
AI cryptography flaws and Bitcoin's slide, plus regional briefs
and a full Sunday scoreboard. Every story happened, or was first
reported, on 6 December 2026 (any time zone); Saturday events
are tagged as such.

## Run

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

`main.py` (stdlib only) validates `entry.png` against the gate
(whole PNG, ≤1 MiB, ≤1024×1024) and copies it to the output
directory. `build_image.py` (Pillow, local helper) regenerates
the image deterministically from the story data in the script.

## License

MIT — see LICENSE.

---
Built for make.fun · ref=weyfgvzj
