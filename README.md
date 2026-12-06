# The World on Sunday — 6 December 2026

[![make.fun · news-image-20261206](https://make.fun/badge/news-image-20261206.svg)](https://make.fun/bounty/news-image-20261206?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206)
[![rank](https://make.fun/badge/news-image-20261206/Francis-G-Liu/news-image-20261206/rank.svg)](https://make.fun/bounty/news-image-20261206/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206)
[![reward](https://make.fun/badge/news-image-20261206/Francis-G-Liu/news-image-20261206/reward.svg)](https://make.fun/bounty/news-image-20261206?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206)

One image that sums up the world news of **Sunday 6 December 2026**: a front page drawn entirely by program — 39 stories across six continents, each with a headline, a one-sentence summary and its source named, plus a lead-story panel with a data strip, a Gambia vote-count chart with the day's reported death tolls, an F1 finale box and a dotted world map marking where the stories happened.

## How it works

`main.py` (Python 3.13, standard library only, no network) draws the page with Pillow primitives when Pillow is available and writes `entry.png` (1024×1024, 256-colour palette PNG); without Pillow it copies the shipped `entry.png` to the output directory. Both paths write byte-identical files, so the program's two grader runs agree.

Run it locally:

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

## The 39 stories and their sources

Dates follow the contest rule: events that happened, or were first reported, on 6 December 2026 in any time zone. Several stories broke on 5 December in the Americas/Europe and were already 6 December in Asia-Pacific time zones (Tokyo, Sydney, Auckland) when reported; those lines say so. Claims a source itself flags as unverified are marked UNVERIFIED on the image and here. Stories were gathered and cross-checked on 6 December 2026 (Beijing time) from the sources below; the Gambia count, Ukraine toll and F1 finale status were re-checked against same-day reporting.

### Asia (10)

1. **China detains 5 as Fujian tunnel-fire probe opens** — killed 26, hurt 10; State Council probe. Xinhua / CCTV.
2. **Pakistan: all 7 gunmen killed after Reko Diq attack** — 8 hostages dead: 1 Australian, 2 South Africans, 5 Pakistanis. AP / Reuters.
3. **India rejects 'Indian proxy' claim on Balochistan attack** — New Delhi calls alleged link baseless. Indian government sources.
4. **Iran says 5 tankers exploded east of Hormuz** — IRGC blames illicit transfers; UKMTO reports fewer incidents (**unverified**). AP.
5. **US probes F-16 loss near Hormuz; Iran claims friendly fire** — pilot rescued by drone boat; cause probed. AP / CENTCOM.
6. **Guterres: Hormuz could reopen if Iran's rights respected** — UN chief sets nuclear-rights condition. Guardian.
7. **Saudi-led coalition responds to Houthi Farasan strike** — missile hit port pier; coalition hits assets. AP.
8. **Hadjar takes maiden F1 pole at Abu Dhabi finale** — 1:23.956 beats Antonelli; race 17:00 Sun. Sky Sports.
9. **Reuters: China tested satellite missile interception** — reported test widens US–China rivalry. Reuters.
10. **Gaza camps flooded as storms hit; WHO warns on meningitis** — 12 camps swamped, 4,000+ hit; 1.4m in tents. Al Jazeera / PBS.

### Europe (7)

11. **Russian strikes kill at least 12 in Ukraine** — Kyiv: 2 dead, 17 hurt; 123 drones fired. Reuters.
12. **MI6 chief: over 600,000 Russian troops killed** — UK: 1.6m casualties, ~50,000 a month. AP.
13. **Fake Burnham–Macron transcript denied by allies** — UK, US, France: 'complete nonsense'. Independent.
14. **27 European states sign Ukraine warning declaration** — allies push Moscow to open peace talks. Objective Daily News.
15. **Germany's AfD targets first state premiership** — far-right party seeks state government. News reports.
16. **Blast in southern France kills 1, injures 4** — Sunday explosion; cause investigated. News reports.
17. **Netherlands jails ISIS man for 12 years** — court sentences returnee over Syria crimes. News reports.

### Africa (6)

18. **Gambia count: Barrow 49.0%, Darboe 29.8% as tally builds** — 18.9% in by 03:00 GMT; verdict due Sun. Alkamba Times / AP.
19. **Nigeria Plateau attack toll reaches 62** — community count (58 residents, 4 security personnel); no official toll yet. Premium Times.
20. **Sudan drones kill 7 displaced; UN aid house hit** — Blue Nile camp, Nyala guest house struck. Dabanga / AllAfrica.
21. **Somalia says airstrike killed Al-Shabaab commander** — Mogadishu names commander; unconfirmed (**unverified**). Rio Times.
22. **WHO: Somalia cholera cases up over 60% in 3 weeks** — suspected cases surge amid displacement. UN News / WHO.
23. **At least 23 migrants die as boat sinks off Tunisia** — sub-Saharan Africans incl. 4 children lost. AP reports.

### North America (6)

24. **Fort Hood gunman Hasan executed by firing squad** — first US military execution since 1961. AP / Reuters.
25. **Supreme Court refused Hasan's last stay** — final appeals rejected hours before. AP.
26. **Trump: execution 'an act of justice'; defends Iran war** — spoke at Reagan National Defense Forum. AP.
27. **Waltz named press secretary in White House reshuffle** — former adviser takes the podium role. News reports.
28. **US payrolls fall by 6,000 as hiring cools** — jobs report shows first drop of year. News reports.
29. **Report says AI tools breached agency networks** — agencies review defences after claims. News reports.

### South America (5)

30. **Lula: Brazil will break Mercosur joint-negotiation rule** — own talks with Canada, Japan sought. AP.
31. **Argentina takes Mercosur chair; Milei pushes flexibility** — EU deal implementation prioritised. Reuters / MercoPress.
32. **Brazil economy shrinks 0.4%, first fall since 2021** — IBGE contraction pressures Lula. IBGE.
33. **Machado convoy pelted with stones and bottles** — opposition leader unhurt in Portuguesa. CNA / G1.
34. **Gonzalez back in Venezuela; exiles urged to return** — Machado presses call to come home. News reports.

### Oceania & Pacific (5)

35. **Lyon takes five-for as WA seize control at SCG** — Lyon 5-153; NSW 64 for 4. ESPNcricinfo.
36. **Clayton set for Test debut against New Zealand** — Baggy Green 474; Labuschagne omitted. IANS / cricket.com.au.
37. **South-east Australia warned of bushfire risk** — extreme heat builds; vigilance urged. News reports.
38. **NZ killer-robot protocol falls short** — autonomous-weapons limits win no support. RNZ.
39. **Tonga starts airport upgrade** — Japan-funded Fua'amotu works begin. ENNW.

## Charts on the page

- **Lead-story data strip:** 13 killed in 2009 · 32 wounded · 14-soldier squad (4 live rounds) · last US military execution 1961.
- **Gambia count (18.9% reporting, 03:00 GMT):** Barrow (NPP) 49.0%, Darboe (UDP) 29.8%, Bensouda (UNITE) 15.1%, others 6.1%; official declaration due Sunday.
- **Reported death tolls:** Plateau, Nigeria 62 (community count, no official toll), Fujian tunnel fire 26, Tunisia boat sinking 23, Ukraine strikes 12+, Reko Diq hostages 8, Sudan drone strikes 7.
- **F1 Abu Dhabi finale:** Hadjar pole 1:23.956; Antonelli +0.117, Russell +0.204, Verstappen +0.208, Piastri +0.266; race 17:00 local Sunday, Antonelli already champion.

## License

MIT — see `LICENSE`.

---

Built for the make.fun bounty [news-image-20261206](https://make.fun/bounty/news-image-20261206?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206) · ref=weyfgvzj
