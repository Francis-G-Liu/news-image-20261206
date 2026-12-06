# 6 December 2026 in one image

[![make.fun · news-image-20261206](https://make.fun/badge/news-image-20261206.svg)](https://make.fun/bounty/news-image-20261206?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206)
[![rank](https://make.fun/badge/news-image-20261206/Francis-G-Liu/news-image-20261206/rank.svg)](https://make.fun/bounty/news-image-20261206/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206)
[![reward](https://make.fun/badge/news-image-20261206/Francis-G-Liu/news-image-20261206/reward.svg)](https://make.fun/bounty/news-image-20261206?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206)

A broadsheet front page summing up the world's news of **Sunday, 6 December 2026**
in a single 1024×1024 PNG: a masthead and date line, one lead story with a drawn
Strait of Hormuz scene, three secondary stories, nineteen dated briefs across five
sections, and Sunday markets and sport boxes. Thirty stories in all, each checked
against reporting dated to 6 December 2026 (events of the day or first reported
that day, per the competition rules).

- `draw.py` — the PIL build script that draws the page and writes `entry.png`
  (210,961 bytes, palette PNG, all chunk CRCs valid).
- `main.py` — the stdlib-only entrypoint; it copies `entry.png` to the output
  directory, so both grader runs write identical bytes.

## The thirty stories, with sources

**Lead**
1. US probes possible "friendly fire" in F-16 loss near Hormuz; a drone boat
   rescued the pilot — WSJ, CNN, CENTCOM (reported 6 Dec).

**Secondary**
2. Reko Diq mine siege ends: eight hostages killed, seven attackers dead,
   Barrick suspends the mine — CNN, AP (6 Dec).
3. Fujian Jikeng tunnel blaze kills 26; State Council oversees the probe —
   CCTV, Xinhua, Reuters (toll confirmed 5–6 Dec).
4. Gambia: Barrow leads the Sunday count (49.0% at 03:00 GMT, 18.9% in),
   official result due Sunday night — Alkamba Times, Reuters (6 Dec).

**Middle East & world**
5. Saudi-led jets strike a Sanaa fuel depot; Houthis threaten Riyadh towers —
   Reuters (5–6 Dec).
6. Guterres in Doha: reopen Hormuz if the US accepts Iran's enrichment right
   to 3.75% under inspection — Guardian, Press TV (5–6 Dec).
7. Eisenkot faces a Sunday-night deadline to form an Israeli government —
   Reuters (6 Dec).

**Europe**
8. CIA chief Ratcliffe: Putin unlikely to weigh a Ukraine deal before spring —
   Reuters (6 Dec).
9. MI6 chief Metreweli warns on AI-amplified Russian misinformation; puts
   Russian troop deaths above 600,000 — Reuters (6 Dec).
10. Moscow summons British and French envoys over an alleged Macron–Burnham
    transcript — Reuters (6 Dec).

**Asia-Pacific**
11. Admiral Paparo calls China's orbital-satellite weapon test "brazen" —
    Reuters (5–6 Dec).
12. NZ Labour wins a second recount (Wairarapa), setting back Luxon — Reuters
    (6 Dec).
13. Taiwan Premier Cho refuses an 11th countersignature over NT$1tn spending —
    CNA reports (6 Dec).
14. Surfer killed in a shark attack off Narooma, NSW, Sunday morning —
    Reuters (6 Dec).
15. Papua unrest death toll reaches 62 — RNZ (6 Dec).
16. SK hynix's Solidigm reportedly scraps a $45bn New York NAND plant —
    reports (6 Dec).
17. Taiwan's foreign minister urges Italy cooperation on chips and drones —
    reports (6 Dec).

**Americas**
18. Hegseth urges Congress to fund a $1.5tn 2027 Pentagon budget — Reuters
    (6 Dec).
19. Army executes Nidal Hasan by firing squad, first since WWII — Reuters
    eyewitness (6 Dec).
20. Bolsonaro discharged from a Brasília hospital to house arrest — Reuters
    (6 Dec).
21. Trump warns non-US builders could face 300% tariffs — reports (5–6 Dec).

**Africa & culture**
22. Ethiopia's first constitutional amendment makes Abiy Ahmed executive
    president from April 2027 — The Conversation, Ethiopian Tribune (5–6 Dec).
23. UNESCO's Xiamen session inscribes 60 new elements; India's mehndi joins
    the henna listing — UNESCO (session closed 5 Dec, reported 6 Dec).

**Markets (Sunday: exchanges closed)**
24. Bitcoin steadies near $44,400 Sunday after Friday's $42,000 flash low;
    $3.6bn liquidated in 24 hours — Coinbase, CoinGlass data (6 Dec).
25. Friday closes: gold $3,787, silver $46.23; November payrolls −6,000 vs
    +86,000 expected; Fed decides Wednesday — BLS, market data.
26. Nvidia delays its 10-Q over control weaknesses; TSMC breaks ground on a
    fifth Arizona fab — company statements, reports (5–6 Dec).
27. US equities begin 23-hour trading from 21:00 ET Sunday — exchange
    reports (6 Dec).

**Sport**
28. F1 Abu Dhabi finale today: Hadjar on pole, Antonelli already champion,
    Russell/Hamilton/Norris fight for 3rd — Formula 1, RNT (6 Dec).
29. NBA Cup semi-finals set: Grizzlies 102–88 Trail Blazers, Celtics 117–103
    Pistons — Reuters (6 Dec).
30. NHL: Brind'Amour fastest coach to 400 wins; Ullmark shutout — Reuters
    (6 Dec).

## Run it

```
python3 draw.py            # rebuild entry.png (needs Pillow, local only)
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

Entry by Francis-G-Liu for make.fun `news-image-20261206` · ref=weyfgvzj
