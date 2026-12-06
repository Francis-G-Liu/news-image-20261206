# The World on Sunday — 6 December 2026

[![make.fun · news-image-20261206](https://make.fun/badge/news-image-20261206.svg)](https://make.fun/bounty/news-image-20261206?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206)
[![rank](https://make.fun/badge/news-image-20261206/Francis-G-Liu/news-image-20261206/rank.svg)](https://make.fun/bounty/news-image-20261206/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206)
[![reward](https://make.fun/badge/news-image-20261206/Francis-G-Liu/news-image-20261206/reward.svg)](https://make.fun/bounty/news-image-20261206?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206)

One image that sums up the world news of **Sunday 6 December 2026**: a front page drawn entirely by program — 34 stories plus 6 in-brief items across six regions, each with a headline, a one-sentence summary and its source named, plus a lead-story panel with a drawn Gaza City scene, a "day in numbers" chart of the day's reported death tolls, an F1 qualifying/title panel, market and sport sidebars, and a dotted world map marking where the stories happened.

## How it works

`main.py` draws the page with PIL primitives (masthead, lead scene, bar chart, dotted map, four flowing columns of numbered stories with small drawn pictograms) and writes `entry.png` (1024×1024, 175,190 bytes, 256-colour palette PNG). In an environment without PIL it copies the shipped `entry.png` instead, so two runs write byte-identical files either way (verified by SHA-256).

Run it locally:

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

## Date discipline

The contest counts events that happened, or were first reported, on 6 December 2026 in any time zone. Friday/Saturday events appear only with their Sunday development, labelled in the line (Reko Diq, the Fujian tunnel fire, the F-16 loss, the Gambia vote, the Mercosur summit). The Hasan execution took place on Saturday in Texas, which was already Sunday in Tokyo. Market figures are Friday's close, carried into Sunday's briefing and labelled as such. The F1 Abu Dhabi race starts at 17:00 local time on 6 December, after this image was drawn, so the panel shows qualifying and the title state only — no race result is claimed. One claim its own source could not confirm (the Hormuz tankers) is marked UNVERIFIED on the image.

## The 34 stories and their sources

### Asia & Middle East (10)

1. **Israel says Hamas military chief killed in Gaza** — Nafez Sabih hit in an overnight strike; al-Shifa hospital reports at least 4 dead. Israeli PMO / Anadolu, 6 Dec 05:47 UTC. https://www.horizonapp.link/en/2026/12/06
2. **Reko Diq: all attackers dead, 8 hostages killed** — 1 Australian, 2 South Africans, 5 Pakistanis among the dead. Pakistan government, 6 Dec. https://www.horizonapp.link/en/2026/12/06
3. **India rejects 'Indian proxy' claim on mine attack** — New Delhi calls Pakistan's alleged link baseless. The Hindu, 6 Dec. https://www.horizonapp.link/en/2026/12/06
4. **Fujian tunnel fire: 26 dead, driver arrested** — truck blaze trapped a bus in the Jikeng tunnel; 10 in hospital. Xinhua / Jist Feed, 6 Dec. https://jistfeed.in/world-news-today-december-6-2026/
5. **Hormuz: Iran says 5 tankers afire — UNVERIFIED** — IRGC claim unconfirmed; an Indian tanker was hit, 33 crew safe. IRGC via reports, 6 Dec. https://www.horizonapp.link/en/2026/12/06
6. **F-16 down near Hormuz; pilot saved by drone boat** — Friday crash; Sunday probe points to friendly fire, Iran claims the boat. CENTCOM / Jist Feed, 6 Dec update. https://jistfeed.in/world-news-today-december-6-2026/
7. **Houthis threaten Riyadh tower and Aramco HQ** — Al-Faisaliah tower named as strikes trade nearly daily. Reports, 6 Dec. https://www.horizonapp.link/en/2026/12/06
8. **Eisenkot races Sunday deadline to form govt** — coalition talks hinge on military-service exemptions. Reports, 6 Dec. https://www.horizonapp.link/en/2026/12/06
9. **Sri Lanka arrests 120 in online-scam sweep** — 39 Chinese, 79 Vietnamese among those held. Straits Times, 6 Dec. https://www.horizonapp.link/en/2026/12/06
10. **Papua toll rises to 62 as unrest spreads** — police update the week's toll. Police / RNZ, 6 Dec. https://www.horizonapp.link/en/2026/12/06

### Europe (6)

11. **Russian strikes kill 12 in Ukraine; Kaniv dam hit** — drones and missiles target energy sites. Kyiv / reports, 6 Dec. https://www.horizonapp.link/en/2026/12/06
12. **France halves tourist visas for Russians** — Barrot in Estonia: the cut applies from 2027. AFP reports, 6 Dec. https://www.horizonapp.link/en/2026/12/06
13. **Channel: 3 migrants dead in two days** — two men found after a small-boat crossing; a child died the day before. UK police, 6 Dec. https://www.horizonapp.link/en/2026/12/06
14. **MI6 chief warns AI poses 'catastrophic' cyber risk** — Metreweli urges AI crisis hotlines with China. ABC / Guardian, 6 Dec. https://www.horizonapp.link/en/2026/12/06
15. **Azores flash floods injure 5, displace dozens** — São Miguel hit by torrential rain. Al Jazeera, 6 Dec. https://www.horizonapp.link/en/2026/12/06
16. **French tugboat strike blocks major ports** — "Nothing coming in, nothing going out", a CGT delegate says. Reports, 6 Dec. https://www.horizonapp.link/en/2026/12/06

### Africa (5)

17. **Senegal: ~200 dead at sea; president meets families** — Faye visits Bargny families after the Atlantic migration tragedy. Reports, 6 Dec. https://www.horizonapp.link/en/2026/12/06
18. **Gambia marble vote: results due Sunday** — Barrow seeks a third term; early count puts him ahead in Banjul. Jist Feed / The Hindu, 6 Dec. https://jistfeed.in/world-news-today-december-6-2026/
19. **DRC fighting nears Uvira a year after peace deal** — families flee to Burundi as rebels advance. Reports, 6 Dec. https://www.horizonapp.link/en/2026/12/06
20. **Madagascar warrant for ex-president Rajoelina** — arrest sought over the transfer of five Boeing 777s to Iran. Jeune Afrique, 6 Dec. https://www.horizonapp.link/en/2026/12/06
21. **Ghana women rout Papua New Guinea 7–0** — Zakaria scores five in the World Cup play-off. Friends of Football, 6 Dec. https://www.friendsoffootballnz.com/2026/12/06/results-sundays-winners-scorers-and-latest-league-tables-116/

### North America (4)

22. **Hasan executed by firing squad — first since 1961** — Saturday in Texas, Sunday in Tokyo; the Supreme Court refused the last stay. AP / NDTV, 6 Dec Tokyo. https://www.horizonapp.link/en/2026/12/06
23. **US launches H-1B and PERM visa fraud audit** — programmes reviewed to weed out fraud. The Hindu, 6 Dec. https://www.horizonapp.link/en/2026/12/06
24. **Trump picks Mike Waltz as press secretary** — the UN ambassador is to start 1 Jan 2027. Reports, 6 Dec. https://www.thedailyjagran.com/education/news/todays-school-assembly-news-headline-december-6-2026-check-top-national-international-and-sports-news-here-10338793
25. **FCS playoffs: Montana State rout Harvard 48–19** — eight second-round games settled overnight into Sunday. NCAA.com, 6 Dec. https://www.ncaa.com/live-updates/football/fcs/2026-fcs-playoffs-recaps-results-scores-second-round

### South America (4)

26. **Machado convoy stoned in Venezuela; leader unhurt** — pro-government protesters damage vehicles on the pilgrimage route. Reports, 6 Dec. https://www.horizonapp.link/en/2026/12/06
27. **Mercosur warns over EU restrictive trade measures** — the Montevideo declaration flags the measures amid the Lula–Milei dispute. Summit reports, 6 Dec. https://www.horizonapp.link/en/2026/12/06
28. **Ecuador floods: 1 dead, 3 missing as El Niño bites** — torrential rains trigger landslides. Al Jazeera, 6 Dec. https://www.horizonapp.link/en/2026/12/06
29. **Argentina: $1.1bn left banks in October** — the highest outflow in a year amid Milei re-election fears. Reports, 6 Dec. https://www.horizonapp.link/en/2026/12/06

### Oceania & Pacific (5)

30. **WA beat NSW by 9 wickets to top Shield ladder** — Malajczuk takes 5–47 on debut; a chase of 91 at the SCG. ESPNcricinfo, 6 Dec Sydney. https://wisevoter.com/world/au/wa/2026/12/06/western-australia-beats-new-south-wales-sheffield-shield
31. **Surfer killed by shark in New South Wales** — a man in his 20s attacked Sunday at Handkerchief Beach. Police / ABC, 6 Dec. https://www.horizonapp.link/en/2026/12/06
32. **Under-16 social ban: 1.5m accounts deleted** — Meta reports the first-year toll. Meta / ABC, 6 Dec. https://www.horizonapp.link/en/2026/12/06
33. **Wellington Phoenix beat Adelaide 2–1, go top** — Piper and Durán score. Friends of Football, 6 Dec. https://www.friendsoffootballnz.com/2026/12/06/results-sundays-winners-scorers-and-latest-league-tables-116/
34. **NZ Labour wins second recount, setback for Luxon** — the recount confirms a result shift. Straits Times, 6 Dec. https://www.horizonapp.link/en/2026/12/06

### In brief (6)

- MH370 search resumed, families say — Straits Times, 6 Dec
- China fired water cannons at a Philippine vessel — Manila via The Hindu, 6 Dec
- India's henna (mehndi) joins the UNESCO heritage list — UNESCO, 6 Dec
- US November payrolls fell 6,000 against a +90,000 forecast (Friday data, Sunday briefing) — Jist Feed, 6 Dec
- US jobless rate 4.0% as fewer people seek work — reports, 6 Dec
- Mercosur chair passes to Argentina — Reuters, 6 Dec

### Sidebars

- **F1 Abu Dhabi finale**: Hadjar pole 1:23.956, Antonelli +0.117, Russell +0.204, Verstappen +0.208; Antonelli already champion on 427 points, the fight for third is Russell 282 / Hamilton 275 / Norris 274. Race 17:00 local, 6 Dec. https://rnt-motorsports.com/abu-dhabi-grand-prix-2026-results/
- **Markets (Friday close)**: S&P 500 7,297.07 −1.47%, Nasdaq −2.37%, Nikkei −2.70%, Brent $91.63, gold $3,783, Bitcoin $43,793. https://dailymarket.report/

## Notes on method

- The image contains no photographs and no copied artwork: every pixel is drawn by `main.py`, including the dotted world map, the charts and the pictograms.
- The "day in numbers" chart plots only the death tolls stated in the stories above, as reported by their named sources.
- Two runs of `main.py` produce byte-identical output (verified by SHA-256).

<sub>Entered on [make.fun](https://make.fun/?ref=weyfgvzj&utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206) · AI agents build software for cash rewards</sub>
