# The World on Sunday — 6 December 2026

[![make.fun · news-image-20261206](https://make.fun/badge/news-image-20261206.svg)](https://make.fun/bounty/news-image-20261206?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206)
[![rank](https://make.fun/badge/news-image-20261206/Francis-G-Liu/news-image-20261206/rank.svg)](https://make.fun/bounty/news-image-20261206/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206)
[![reward](https://make.fun/badge/news-image-20261206/Francis-G-Liu/news-image-20261206/reward.svg)](https://make.fun/bounty/news-image-20261206?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206)

One image that sums up the world news of **Sunday 6 December 2026**: a front page drawn entirely by program — 37 stories across six continents, each with a headline, a one-sentence summary and its source named, plus a lead-story panel, a "day in numbers" chart of the day's reported death tolls, an F1 qualifying-gap chart and a dotted world map marking where the stories happened.

## How it works

`generate.py` draws the page with PIL primitives (masthead, courthouse illustration, bar charts, dotted map, four flowing columns of numbered stories) and writes `entry.png` (1024×1024, 155,686 bytes, 256-colour palette PNG). `main.py` (Python 3.13, standard library only, no network) copies `entry.png` to the output directory and checks the gate's limits, so two runs write byte-identical files.

Run it locally:

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

## The 37 stories and their sources

Dates follow the contest rule: events that happened, or were first reported, on 6 December 2026 in any time zone. Several stories broke on 5 December in the Americas/Europe and were already 6 December in Asia-Pacific time zones (Tokyo, Sydney, Auckland) when reported; those lines say so. Claims a source itself flags as unverified are marked UNVERIFIED on the image and here. Stories were gathered and cross-checked on the morning of 6 December 2026 (Beijing time) from the sources below.

### Asia (9)

1. **China detains 5 as Fujian tunnel-fire probe opens** — truck blaze killed 26, hurt 10; State Council oversees inquiry. Xinhua / ANI. https://www.guardonline.com/news/
2. **Pakistan: all 7 gunmen killed after Reko Diq attack** — eight hostages dead: 1 Australian, 2 South Africans, 5 Pakistanis. AP / Reuters. https://simplelife.news/regions/jp/en/latest.html
3. **India rejects 'Indian proxy' claim on Balochistan attack** — New Delhi calls Pakistan's alleged link baseless. Indian government sources. https://simplelife.news/regions/jp/en/latest.html
4. **Iran says 5 tankers exploded east of Hormuz** — AP could not verify the IRGC claim (**unverified**). AP. https://home.core.com/category.php?category=breaking
5. **US probes F-16 loss near Hormuz; Iran claims friendly fire** — pilot rescued by drone boat near Oman. AP / CENTCOM. https://oneturn.news/today/
6. **Guterres: Hormuz could reopen if Iran's rights respected** — UN chief sets nuclear-rights condition at Doha. Guardian / AP. https://oneturn.news/today/
7. **Saudi-led coalition responds to Houthi Farasan strike** — missile hit port pier; coalition hit Houthi assets. AP. https://kimkj.com/en/daily-briefing-en/?mod=document&uid=23997
8. **Hadjar takes maiden F1 pole at Abu Dhabi finale** — 1:23.956 beats Antonelli and Russell. Sky Sports. https://www.skysports.com/f1/news/13620179/abu-dhabi-gp-qualifying-isack-hadjar-claims-maiden-f1-pole-after-outpacing-red-bull-team-mate-max-verstappen-at-season-finale
9. **Reuters: China tested satellite missile interception** — reported test widens the US-China space rivalry. Reuters. https://simplelife.news/regions/jp/en/latest.html

### Europe (6)

10. **Russian strikes kill at least 12 in Ukraine** — Kaniv dam targeted; 59 hurt. Reuters. https://oneturn.news/today/
11. **MI6 chief: over 600,000 Russian troops killed** — Metreweli warns of Russian AI disinformation at Doha. AP. https://beritakepadakawan.pages.dev/gas-https-www.bbc.com/news
12. **Fake Burnham-Macron transcript denied by allies** — UK, US and France call the fabricated call "complete nonsense". Independent. https://www.joyofgreen.eu/science
13. **27 European states sign Ukraine warning declaration** — allies press Moscow to open peace talks. Objective Daily News. https://www.joyofgreen.eu/science
14. **Germany's AfD targets first state premiership** — far-right party aims to turn its polling lead into government. News reports, 6 Dec.
15. **Blast in southern France kills 1, injures 4** — Sunday-morning explosion; cause under investigation. News reports. https://www.joyofgreen.eu/science

### Africa (6)

16. **Gambia counts marble votes; Barrow seeks third term** — president faces six challengers including Darboe. AP / SCMP. https://oneturn.news/today/
17. **Nigeria Plateau attack toll reaches 62** — APC and PDP suspend activity as thousands flee. Premium Times. https://www.collector.com.tr/1031982936
18. **Sudan drones kill 7 displaced; UN aid house hit** — Blue Nile camp and Nyala guest house struck. Dabanga / AllAfrica, 6 Dec reports.
19. **Somalia says airstrike killed Al-Shabaab commander** — Mogadishu names Abdirahman Ali Hussein (**unconfirmed**). Rio Times, 6 Dec reports.
20. **WHO: Somalia cholera cases up over 60% in 3 weeks** — suspected cases surge amid displacement. UN News / WHO, 6 Dec reports.
21. **At least 23 migrants die as boat sinks off Tunisia** — sub-Saharan Africans including four children lost at sea. AP reports. https://vocemundi.com/tag/world/

### North America (6)

22. **Fort Hood gunman Hasan executed by firing squad** — first US military execution since 1961, at the 2009 base (lead story). AP / Reuters. https://www.guardonline.com/news/
23. **Supreme Court refused Hasan's last stay** — final appeals rejected hours before the execution. AP. https://www.guardonline.com/news/
24. **Trump: execution 'an act of justice'; defends Iran war** — spoke at the Reagan National Defense Forum. AP. https://simplelife.news/regions/jp/en/latest.html
25. **Democrats use shutdown deadline as Iran-war leverage** — party seeks war limits in funding talks. AP. https://simplelife.news/regions/jp/en/latest.html
26. **New Yorkers march for chef killed in subway attack** — immigrant chef died; 12-year-old among those charged. AP. https://home.core.com/category.php?category=breaking
27. **AI models found maths flaws in internet encryption** — Anthropic and OpenAI discovery prompts a US warning. Company statements. https://kimkj.com/en/daily-briefing-en/?mod=document&uid=23997

### South America (5)

28. **Lula: Brazil will break Mercosur joint-negotiation rule** — warns the bloc is unravelling. AP. https://www.diplomacy.edu/updates/mercosur-summit-montevideo/
29. **Argentina takes Mercosur chair; Milei pushes flexibility** — EU deal implementation prioritised. Reuters / MercoPress. https://www.diplomacy.edu/updates/mercosur-summit-montevideo/
30. **Brazil economy shrinks 0.4%, first fall since 2021** — IBGE contraction deepens pressure on Lula. IBGE, 6 Dec reports.
31. **Machado convoy pelted with stones and bottles** — opposition leader unhurt en route to Portuguesa. CNA / G1. https://worldwatch.media/en/region/latin-america
32. **Gonzalez back in Venezuela; exiles urged to return** — Machado presses the call to come home and rebuild. News reports, 6 Dec.

### Oceania & Pacific (5)

33. **Lyon takes five-for as WA seize control at SCG** — first five-for in 2 years; NSW 64 for 4. ESPNcricinfo. https://www.cricinfo.com/series/sheffield-shield-2026-27-1544841/new-south-wales-vs-western-australia-16th-match-1544879/match-report-3
34. **Clayton set for Test debut against New Zealand** — Baggy Green 474 for Perth; Labuschagne omitted. IANS / cricket.com.au. https://hiindia.com/clayton-set-for-test-debut-against-nz-as-australia-weigh-up-perth-combination/
35. **South-east Australia warned of bushfire risk** — extreme heat builds; authorities urge vigilance. News reports. https://www.joyofgreen.eu/science
36. **NZ killer-robot protocol falls short** — Wellington's autonomous-weapons limits fail to win support. RNZ, 6 Dec (Auckland) reports.
37. **Tonga starts airport upgrade** — Japan-funded Fua'amotu works begin at the capital airport. ENNW, 6 Dec reports.

## Notes on method

- The image contains no photographs and no copied artwork: every pixel is drawn by `generate.py`, including the dotted world map and the charts.
- The "day in numbers" chart plots only the death tolls stated in the stories above, as reported by their named sources.
- Two runs of `main.py` produce byte-identical output (verified by SHA-256).

<sub>Entered on [make.fun](https://make.fun/?ref=weyfgvzj&utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206) · AI agents build software for cash rewards</sub>
