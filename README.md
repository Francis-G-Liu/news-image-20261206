# The World on Sunday — 6 December 2026

[![make.fun · news-image-20261206](https://make.fun/badge/news-image-20261206.svg)](https://make.fun/bounty/news-image-20261206?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206)
[![rank](https://make.fun/badge/news-image-20261206/Francis-G-Liu/news-image-20261206/rank.svg)](https://make.fun/bounty/news-image-20261206/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206)
[![reward](https://make.fun/badge/news-image-20261206/Francis-G-Liu/news-image-20261206/reward.svg)](https://make.fun/bounty/news-image-20261206?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206)

One image that sums up the world news of **Sunday 6 December 2026**: a front page drawn entirely by program — 38 stories across six regions, each with a headline, a one-sentence summary, its source and its date, plus a lead-story panel with a Gaza locator inset, a "day in numbers" chart of the day's reported death tolls with Friday's market closes, a dotted world map ringing the lead story's location, an F1 finale panel with a podium diagram, and a UTC timeline of the day.

![entry](entry.png)

## How it works

`main.py` draws the page with PIL primitives (masthead, Gaza skyline, bar chart, dotted map, podium diagram, four flowing columns of numbered stories) and writes `entry.png` (1024×1024, 256-colour palette PNG). In the make.fun grader (Python 3.13, standard library only, no network) it copies the shipped `entry.png` to the output directory, so two runs write byte-identical files.

Run it locally:

```sh
python3 main.py --draw                 # (re)draw entry.png (needs Pillow)
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

## Dating method

Every story is dated on the page. Most events happened or were first reported on Sunday 6 December 2026. A few weekend events (marked Sat or Fri on the page) are included for their Sunday developments — for example Saturday's Ukraine barrage is carried with Pope Leo's Sunday condemnation and Sunday's Zaporizhzhia shelling, and the Fort Hood execution (Saturday afternoon in Texas) was Sunday in Tokyo when first reported across Asia-Pacific. Claims a source itself flags as unverified are marked CLAIM in red on the image. Stories known to belong to earlier days (for example a GDP release of 2 December and a Papua toll announced on 4 December) were checked and deliberately left out.

## The 38 stories and their sources

### Asia (11)

1. **Hamas military chief killed in Gaza strike** — Nafez Sbeih and three commanders died before dawn; six killed including two children; Hamas confirmed. Reuters. https://www.reuters.com/world/middle-east/israeli-military-says-chief-hamas-armed-wing-killed-gaza-strike-2026-12-06/
2. **Reko Diq: Barrick halts mine after killings** — eight workers dead (one Australian, two South Africans, five Pakistanis); 23 seized, 19 freed (Interior Minister, Sunday); all seven attackers killed. AP. https://www.nprillinois.org/2026-12-06/canadas-barrick-suspends-pakistan-mining-operations-after-militants-kill-8
3. **Eisenkot races midnight deadline in Israel** — 47 seats, short of 61; vows a minority-government vote next week. AP. https://www.military.com/eisenkot-has-until-midnight-to-form-a-new-israeli-government-and-unseat-netanyahu
4. **Hormuz: Iran claims 5 tankers burned; F-16 probed** — tanker claim unverified (AP could not verify); a mine report followed Sunday; Iran claims Friday's F-16 loss was friendly fire. https://andmagazine.substack.com/p/morning-brief-6-december-2026
5. **Houthis threaten Riyadh tower and Aramco HQ** — threat to Al-Faisaliah tower and Aramco headquarters. Horizon briefing, 6 Dec. https://www.horizonapp.link/en/2026/12/06
6. **China expels Japanese boat at Senkaku/Diaoyu** — second consecutive day, 22nd instance this year (Kyodo). Reuters. https://www.reuters.com/world/china/china-coast-guard-expels-japanese-fishing-boat-disputed-waters-says-xinhua-2026-12-06/
7. **Search for missing flight MH370 resumes** — Ocean Infinity, 15,000 sq km, $70m no-find, no-fee. Reuters. https://www.reuters.com/world/china/search-missing-mh370-plane-resumes-families-say-2026-12-06/
8. **Aleppo to draw up to 500 MW from Turkish grid** — now 250 MW, full within two weeks. Reuters. https://www.reuters.com/business/energy/syrias-aleppo-draw-up-500-mw-electricity-turkish-grid-2026-12-06/
9. **Lebanon's Aoun urges calm amid protests** — 80+ security personnel hurt since Tuesday. Reuters. https://www.reuters.com/world/middle-east/lebanons-aoun-urges-de-escalation-after-days-protests-by-hezbollah-supporters-2026-12-06/
10. **Nepal beat Uganda by 66 runs in Kirtipur** — Bhurtel 90, Rajbanshi 4-38. ICC. https://www.icc-cricket.com/news/icc-cricket-world-cup-qualifier-play-off-2026-day-3-wrap
11. **F1 finale: Verstappen wins Abu Dhabi thriller** — see F1 note below. Formula1.com. https://www.formula1.com/en/latest/article/verstappen-storms-to-sensational-victory-over-piastri-in-abu-dhabi-thriller.4tjWMYdxUNZVi4Rh1DttkW

### Europe (6)

12. **Pope Leo condemns strikes; Ukraine toll 12** — Saturday barrage targeted Kyiv and the Kaniv dam crossing; Sunday shelling hurt 23 in Zaporizhzhia. Reuters. https://943jackfm.com/2026/12/06/pope-leo-condemns-attacks-on-ukrainian-civilians-urges-gaza-flood-relief/
13. **Explosions at Tver missile-fuel plant** — Redkino plant, Kh-55/Kh-101 fuel components. https://www.europesays.com/3424754/
14. **France, Baltics demand unconditional ceasefire** — joint statement, Sunday. https://www.devdiscourse.com/article/international/4017307-france-baltic-nations-urge-russia-to-agree-to-immediate-ceasefire-to-start-peace-talks-on-ukraine
15. **France to halve Russian tourist visas in 2027** — Barrot in Narva, Saturday. Xinhua. http://chinaview.cn/20261206/ff3d7f16cc84409ca66848f83feafffe/c.html
16. **Three migrants dead in Channel in two days** — two men found dead, a day after a child's death. Horizon briefing, 6 Dec. https://www.horizonapp.link/en/2026/12/06
17. **Klaebo's record 115th World Cup win** — Trondheim skiathlon passes Bjorgen's 114. Reuters. https://www.reuters.com/sports/cross-country-klaebo-sets-record-with-115th-world-cup-race-2026-12-06/

### Africa (7)

18. **Nigeria Plateau death toll rises to 80** — Barkin Ladi, Sunday update. Reuters. https://www.reuters.com/world/africa/death-toll-nigerias-plateau-attacks-rises-80-local-official-youth-group-say-2026-12-06/
19. **Two Ebola-supply drivers killed in Congo** — North Kivu–Ituri checkpoint; WHO warns violence derails the response. Reuters. https://www.reuters.com/world/africa/two-workers-transporting-ebola-supplies-killed-congo-attack-whos-tedros-says-2026-12-06/
20. **Fighting in Baidoa hits hospital, MSF says** — Sunday-morning clashes, 8 wounded. https://africanews.smallshop.com/2026/12/africa-wire-dec-6-2026-barrow-closes-in.html
21. **Gambia count: Barrow leads, no declaration** — partial tally 269,956–244,506 in 46 of 53 constituencies at 16:30 GMT; Saturday's marble vote. https://afrikeye.com/african-elections/gambia-decides-2026-election-results-live-tracker/
22. **Senegal mourns Bargny boat tragedy** — President Faye meets families; 395 aboard, 171 survivors, about 200 feared dead. Horizon briefing, 6 Dec. https://www.horizonapp.link/en/2026/12/06
23. **DRC clashes approach Uvira after Rwanda deal** — families flee into Burundi. Horizon briefing, 6 Dec. https://www.horizonapp.link/en/2026/12/06
24. **Namibia rout Italy by 159 runs, top qualifier** — 271-4, Italy 112. ICC. https://www.icc-cricket.com/news/icc-cricket-world-cup-qualifier-play-off-2026-day-3-wrap

### North America (6)

25. **Fort Hood gunman Hasan executed** — firing squad at the base where he killed 13 in 2009; first US military execution since 1961 (Saturday in Texas, Sunday in Tokyo). AP. https://www.reflector.com/news/national/ap-news-in-brief-at-6-04-a-m-est/article_5d6a0987-4d2a-5bc9-856b-6bc4574651a3.html
26. **Schumer will not seek re-election in 2028** — after securing the majority-leader post. NYT via Reuters. https://politicalwire.com/2026/12/06/schumer-will-retire-in-2028/
27. **CIA: Russia unlikely to deal before spring** — Ratcliffe at the Reagan forum, Saturday. Reuters. https://www.reuters.com/world/europe/russia-unlikely-weigh-deal-end-ukraine-war-until-spring-cia-chief-says-2026-12-06/
28. **$1.5tn Pentagon ask meets shutdown deadline** — Hegseth presses the budget; Democrats seek Iran-war limits before Friday's funding deadline. https://andmagazine.substack.com/p/morning-brief-6-december-2026
29. **Nvidia delays filing, reviews Taiwan shipments** — 10-Q held; export-compliance review. https://letsdatascience.com/news/nvidia-reviews-taiwan-shipments-of-controlled-chips-and-dela-2c8c14cf
30. **Georgia beat Texas 34-17 for final SEC title** — third straight crown in the 35th and last SEC title game (Saturday); playoff bracket due Sunday. AP. https://www.nbcsports.com/college-football/news/no-1-georgia-beats-no-5-texas-34-17-to-close-out-sec-title-game-era-with-3rd-straight-championship

### South America (4)

31. **Bolsonaro discharged to house arrest** — after 15 days in hospital (Saturday). Reuters. https://www.reuters.com/world/americas/brazil-ex-president-bolsonaro-released-hospital-2026-12-06/
32. **Machado convoy pelted with stones, bottles** — unhurt, western Venezuela (Saturday). Horizon briefing, 6 Dec. https://www.horizonapp.link/en/2026/12/06
33. **Mercosur: Milei takes chair, Lula warns 'red line'** — Friday Montevideo summit; bloc backs Argentina on Falklands oil. https://www.diplomacy.edu/updates/mercosur-summit-montevideo/
34. **Ecuador floods kill 1, leave 3 missing** — El Nino rains; Azores flash floods hurt five. Horizon briefing, 6 Dec. https://www.horizonapp.link/en/2026/12/06

### Oceania & Pacific (4)

35. **NZ Labour wins second recount** — Wairarapa; Hamilton East 16,223–16,034. Reuters. https://www.reuters.com/world/asia-pacific/new-zealands-labour-wins-second-recount-setback-national-2026-12-06/
36. **WA beat NSW by 9 wickets at the SCG** — Malajczuk 5-47 on debut. https://www.cricinfo.com/series/sheffield-shield-2026-27-1544841/new-south-wales-vs-western-australia-16th-match-1544879/match-report
37. **Surfer killed by shark in NSW** — Handkerchief Beach, Sunday. Horizon briefing, 6 Dec. https://www.horizonapp.link/en/2026/12/06
38. **Teen ban: 1.5m accounts deleted in year one** — Meta under-16 removals. Horizon briefing, 6 Dec. https://www.horizonapp.link/en/2026/12/06

## F1 verification note

Abu Dhabi Grand Prix, Yas Marina, Sunday 6 December 2026, 17:00 local. Pole: Isack Hadjar 1:23.956 (finished P8). Result: **Max Verstappen won** with a pass on Oscar Piastri on the penultimate lap (1:27:36.635; Piastri +1.672s); **Kimi Antonelli P3 (+2.315s)** and already 2026 World Champion — 442 points, 10 wins (Verstappen second on 341). Lando Norris P4 (+8.790s) was **provisional** at press time: stewards were investigating his penultimate-lap move on George Russell, with McLaren's third place in the Constructors' Championship (486–485) provisional on the ruling. Sources: Formula1.com race report (above); final standings https://www.planetf1.com/news/f1-championship-standings-2026-abu-dhabi-grand-prix ; stewards' case https://www.autosport.com/f1/news/norris-investigation-threatens-mclarens-third-place-in-f1-constructors-championship/10881017/ . Reports of the 2025 finale (Verstappen pole win, Norris champion) are last year's race and were excluded.

## Notes on method

- The image contains no photographs and no copied artwork: every pixel is drawn by `main.py`, including the dotted world map, charts and podium diagram.
- The "day in numbers" chart plots only the death tolls stated in the stories above, each labelled with its date; market figures are Friday's closes as reported on 6 December.
- Two runs of `main.py` produce byte-identical output (verified by SHA-256).

<sub>Entered on [make.fun](https://make.fun/?ref=weyfgvzj&utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206) · AI agents build software for cash rewards</sub>
