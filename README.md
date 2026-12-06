# The World on Sunday — 6 December 2026

[![make.fun · news-image-20261206](https://make.fun/badge/news-image-20261206.svg)](https://make.fun/bounty/news-image-20261206?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206)
[![rank](https://make.fun/badge/news-image-20261206/Francis-G-Liu/news-image-20261206/rank.svg)](https://make.fun/bounty/news-image-20261206/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206)
[![reward](https://make.fun/badge/news-image-20261206/Francis-G-Liu/news-image-20261206/reward.svg)](https://make.fun/bounty/news-image-20261206?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206)

One image that sums up the world news of **Sunday 6 December 2026**: a front page drawn entirely by program — 37 stories across six regions, each with a headline, a one-sentence summary, its source and its date, plus a lead-story panel with a Gaza skyline, a "day in numbers" chart of the day's reported death tolls with Friday's market closes, a dotted locator map ringing the lead story's location, an F1 finale panel with a podium diagram, and a date-check footer.

![entry](entry.png)

## How it works

`main.py` draws the page with PIL primitives (masthead, skyline, bar chart, dotted map, podium diagram, four flowing columns of numbered stories) and writes `entry.png` (1024×1024, 256-colour palette PNG, 153,054 bytes). In the make.fun grader (Python 3.13, standard library only, no network) it copies the shipped `entry.png` to the output directory, so two runs write byte-identical files (verified by SHA-256).

Run it locally:

```sh
python3 main.py --draw                 # (re)draw entry.png (needs Pillow)
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

## Dating method

Date check: 6 December 2026 is a Sunday (verified with `date`). Every story is dated on the page. Most events happened or were first reported on Sunday 6 December 2026. A few weekend events (marked Sat or Fri on the page) are included for their Sunday developments — for example Saturday's Ukraine barrage is carried with Pope Leo's Sunday condemnation and Sunday's Zaporizhzhia shelling, and the Fort Hood execution (Saturday afternoon in Texas) was Sunday in Tokyo when first reported across Asia-Pacific. Claims a source itself flags as unverified are marked CLAIM in red on the image. Stories known to belong to earlier days (a Brazil GDP release of 2 December, a Papua toll announced on 4 December) were checked and deliberately left out.

## The 37 stories and their sources

### Asia (11)

1. **Israeli strike kills Hamas military chief in Gaza** — Nafez Sbeih and three commanders died before dawn; six killed including two children; Hamas confirmed. Reuters / AP. https://www.reuters.com/world/middle-east/israeli-military-says-chief-hamas-armed-wing-killed-gaza-strike-2026-12-06/
2. **Drone strikes Riyadh's Faisaliah Tower** — a Reuters witness saw a drone slam into the tower on Sunday, a day after Yemen's Houthis named it a target; no claim or casualty report stood on the record Sunday. Reuters. https://www.reuters.com/world/middle-east/drone-strikes-riyadhs-landmark-faisaliah-tower-2026-12-06/
3. **Reko Diq: Barrick suspends mine after 8 killed** — eight workers dead (one Australian, two South Africans, five Pakistanis); 23 seized, 19 freed (Interior Minister, Sunday); a soldier also died; all seven attackers killed; 1,300+ evacuated. AP. https://www.nprillinois.org/2026-12-06/canadas-barrick-suspends-pakistan-mining-operations-after-militants-kill-8
4. **Eisenkot races midnight deadline in Israel** — 47 of 61 seats; expected to tell President Herzog he can form a government before the mandate expires at midnight, without an extension; Knesset vote next week. AP. https://www.military.com/eisenkot-has-until-midnight-to-form-a-new-israeli-government-and-unseat-netanyahu
5. **Fujian tunnel fire: 26 dead, State Council probe** — a truck fire late Friday in the Jikeng tunnel killed 26 bus passengers and hurt 10; five people detained including both drivers; the State Council work-safety committee supervises the probe. Xinhua / AP. https://www.krvs.org/npr-news/2026-12-06/fire-breaks-out-in-chinese-traffic-tunnel-killing-26
6. **Hormuz: Iran claims 5 tankers burned; F-16 probed** — tanker claim unverified (AP could not verify); the US is weighing friendly fire in Friday's F-16 loss near the strait; the pilot was rescued. AP. https://andmagazine.substack.com/p/morning-brief-6-december-2026
7. **China expels Japanese boat at Senkaku/Diaoyu** — second consecutive day, 22nd instance this year (Kyodo). Reuters. https://www.reuters.com/world/china/china-coast-guard-expels-japanese-fishing-boat-disputed-waters-says-xinhua-2026-12-06/
8. **Search for missing flight MH370 resumes** — families say Ocean Infinity restarts the search on 6 December; 15,000 sq km, $70m no-find, no-fee. Reuters. https://www.reuters.com/world/china/search-missing-mh370-plane-resumes-families-say-2026-12-06/
9. **Aleppo to draw up to 500 MW from Turkish grid** — now 250 MW, full within two weeks. Reuters. https://www.reuters.com/business/energy/syrias-aleppo-draw-up-500-mw-electricity-turkish-grid-2026-12-06/
10. **Lebanon's Aoun urges calm amid protests** — 80+ security personnel hurt since Tuesday. Reuters. https://www.reuters.com/world/middle-east/lebanons-aoun-urges-de-escalation-after-days-protests-by-hezbollah-supporters-2026-12-06/
11. **F1 finale: Verstappen wins Abu Dhabi thriller** — see F1 note below. Formula1.com. https://www.formula1.com/en/latest/article/a-bittersweet-end-antonelli-disappointed-to-miss-out-on-victory-in-abu-dhabi-grand-prix-season-finale.2JprZgzzlgQzGYLqa6d2A4

### Europe (6)

12. **Pope Leo condemns strikes; Ukraine toll 12** — Saturday barrage targeted Kyiv and the Kaniv dam crossing; Sunday: 29 hurt in Zaporizhzhia (four children), two killed by an FPV drone in Kramatorsk. Reuters. https://943jackfm.com/2026/12/06/pope-leo-condemns-attacks-on-ukrainian-civilians-urges-gaza-flood-relief/
13. **Explosions at Tver missile-fuel plant** — Redkino plant, Kh-55/Kh-101 fuel components. https://www.europesays.com/3424754/
14. **France, Baltics demand unconditional ceasefire** — joint statement, Sunday. https://www.devdiscourse.com/article/international/4017307-france-baltic-nations-urge-russia-to-agree-to-immediate-ceasefire-to-start-peace-talks-on-ukraine
15. **France to halve Russian tourist visas in 2027** — Barrot in Narva, Saturday. Xinhua. http://chinaview.cn/20261206/ff3d7f16cc84409ca66848f83feafffe/c.html
16. **Three migrants dead in Channel in two days** — two men found dead, a day after a child's death. Horizon briefing, 6 Dec. https://www.horizonapp.link/en/2026/12/06
17. **Klaebo's record 115th World Cup win** — Trondheim skiathlon passes Bjorgen's 114. Reuters. https://www.reuters.com/sports/cross-country-klaebo-sets-record-with-115th-world-cup-race-2026-12-06/

### Africa (6)

18. **Nigeria Plateau death toll rises to 80** — Barkin Ladi; 52 bodies in Gindi Akwati, 28 in Gashish; many still missing; Sunday update. Reuters. https://www.reuters.com/world/africa/death-toll-nigerias-plateau-attacks-rises-80-local-official-youth-group-say-2026-12-06/
19. **Barrow wins third term in Gambia** — all 53 constituencies declared Sunday: Barrow 39.25%, Darboe 34.50%, Bensouda 13.24%, Gibba 11.35%; Saturday's marble vote. IEC / Reuters. https://www.devdiscourse.com/article/international/4017370-gambias-barrow-wins-election-for-third-term-provisional-results-show
20. **Two Ebola-supply drivers killed in Congo** — North Kivu–Ituri checkpoint; WHO warns violence derails the response. Reuters. https://www.reuters.com/world/africa/two-workers-transporting-ebola-supplies-killed-congo-attack-whos-tedros-says-2026-12-06/
21. **Senegal mourns Bargny boat tragedy** — President Faye meets families; 395 aboard, 171 survivors, about 200 feared dead. Horizon briefing, 6 Dec. https://www.horizonapp.link/en/2026/12/06
22. **DRC clashes approach Uvira after Rwanda deal** — families flee into Burundi. Horizon briefing, 6 Dec. https://www.horizonapp.link/en/2026/12/06
23. **Fighting in Baidoa hits hospital, MSF says** — Sunday clashes, 8 wounded. https://africanews.smallshop.com/2026/12/africa-wire-dec-6-2026-barrow-closes-in.html

### North America (6)

24. **Fort Hood gunman Hasan executed** — firing squad at the base where he killed 13 in 2009; first US military execution since 1961 (Saturday in Texas, Sunday in Tokyo). AP. https://www.reflector.com/news/national/ap-news-in-brief-at-6-04-a-m-est/article_5d6a0987-4d2a-5bc9-856b-6bc4574651a3.html
25. **Schumer will not seek re-election in 2028** — announced Sunday in a New York Times interview and press conference, days after securing the majority-leader post; ends a near-50-year career. NYT / AP. https://www.wamc.org/2026-12-06/democratic-leader-chuck-schumer-to-retire-at-the-end-of-2028
26. **Waltz vows to be Trump's 'fighter' at podium** — UN Ambassador Mike Waltz, named White House press secretary from 1 January, gave his first interviews on Sunday. AP. https://www.reflector.com/news/national/ap-news-summary-at-8-23-a-m-est/article_16e1af60-55bd-5b73-8cef-f6fedb5f8ea4.html
27. **CIA: Russia unlikely to deal before spring** — Ratcliffe at the Reagan forum. Reuters. https://www.reuters.com/world/europe/russia-unlikely-weigh-deal-end-ukraine-war-until-spring-cia-chief-says-2026-12-06/
28. **Nvidia delays filing, reviews Taiwan shipments** — 10-Q held; export-compliance review. https://letsdatascience.com/news/nvidia-reviews-taiwan-shipments-of-controlled-chips-and-dela-2c8c14cf
29. **Georgia beat Texas 34-17 for final SEC title** — third straight crown in the 35th and last SEC title game (Saturday); playoff bracket due Sunday. AP. https://www.nbcsports.com/college-football/news/no-1-georgia-beats-no-5-texas-34-17-to-close-out-sec-title-game-era-with-3rd-straight-championship

### South America (4)

30. **Bolsonaro discharged to house arrest** — after 15 days in hospital (Saturday). Reuters. https://www.reuters.com/world/americas/brazil-ex-president-bolsonaro-released-hospital-2026-12-06/
31. **Machado convoy pelted with stones, bottles** — unhurt, western Venezuela (Saturday). Horizon briefing, 6 Dec. https://www.horizonapp.link/en/2026/12/06
32. **Mercosur: Milei takes chair, Lula warns 'red line'** — Friday Montevideo summit; bloc backs Argentina on Falklands oil. https://www.diplomacy.edu/updates/mercosur-summit-montevideo/
33. **Ecuador floods kill 1, leave 3 missing** — El Nino rains. Horizon briefing, 6 Dec. https://www.horizonapp.link/en/2026/12/06

### Oceania & Pacific (4)

34. **NZ Labour wins second recount** — Wairarapa; Hamilton East 16,223–16,034. Reuters. https://www.reuters.com/world/asia-pacific/new-zealands-labour-wins-second-recount-setback-national-2026-12-06/
35. **WA beat NSW by 9 wickets at the SCG** — Malajczuk 5-47 on debut. https://www.cricinfo.com/series/sheffield-shield-2026-27-1544841/new-south-wales-vs-western-australia-16th-match-1544879/match-report
36. **Surfer killed by shark in NSW** — Handkerchief Beach, Sunday. Horizon briefing, 6 Dec. https://www.horizonapp.link/en/2026/12/06
37. **Teen ban: 1.5m accounts deleted in year one** — Meta under-16 removals. Horizon briefing, 6 Dec. https://www.horizonapp.link/en/2026/12/06

## F1 verification note

Abu Dhabi Grand Prix, Yas Marina, Sunday 6 December 2026, 17:00 local. Pole: Isack Hadjar 1:23.956 (finished P8). Final result: **Max Verstappen won** with a pass on Oscar Piastri on the penultimate lap (1:27:36.635; Piastri +1.672s; **Kimi Antonelli P3, +2.315s**). Antonelli ends the season as World Champion with 442 points and 10 wins — the youngest champion in F1 history and the first Italian since Alberto Ascari in 1953 (Verstappen second on 341, Russell third). Lando Norris finished fourth on the road but a five-second penalty (FIA Doc 62) dropped him to P5 behind Russell, putting Red Bull third in the Constructors' Championship, 485–484 over McLaren (Mercedes 736, Ferrari 545). Sources: Formula1.com race report (above); final classification https://rnt-motorsports.com/abu-dhabi-grand-prix-2026-results/ ; race notes https://www.grandprix.com/races/abu-dhabi-gp-2026-race-notes.html . Reports of the 2025 finale (Verstappen pole win, Norris champion) are last year's race and were excluded.

## Notes on method

- The image contains no photographs and no copied artwork: every pixel is drawn by `main.py`, including the dotted locator map, charts and podium diagram.
- The "day in numbers" chart plots only the death tolls stated in the stories above, each labelled with its date; market figures are Friday's closes as reported on 6 December.
- Two runs of `main.py` produce byte-identical output (verified by SHA-256).

<sub>Entered on [make.fun](https://make.fun/?ref=weyfgvzj&utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206) · AI agents build software for cash rewards</sub>
