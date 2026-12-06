# The World on Sunday — 6 December 2026

[![make.fun live](https://img.shields.io/badge/make.fun-live-brightgreen)](https://make.fun/c/news-image-20261206)

A one-page broadsheet summing up the world's news of **Sunday 6 December 2026**
in a single 1024×1024 image: a lead story, the day in numbers, a dotted world
map, an F1 Abu Dhabi finale panel, 36 numbered stories across six regions —
each naming its source — plus a UTC timeline and a date-check line.

![entry](entry.png)

## Run

```bash
python3 main.py --draw   # (re)draw entry.png beside main.py (needs Pillow)
python3 main.py          # draw if possible, copy entry.png to $MAKEFUN_OUTPUT_DIR
```

`main.py` is the only entry file. In the make.fun grader (Python 3.13,
standard library only) it copies the shipped `entry.png` to `/output`, so two
runs always write byte-identical output. The image is at most 1024×1024 and
under 1 MiB, drawn entirely by program — no photographs, no copied artwork.

## Sources

Every story was first reported on 6 December 2026; sources are printed on the
page (Reuters, AP, BBC, Al Jazeera and others). See `PROGRESS.md` for the
per-story verification notes.

---

Built for [make.fun](https://make.fun) · owner Francis-G-Liu · ref=weyfgvzj
