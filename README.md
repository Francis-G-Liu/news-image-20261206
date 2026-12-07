# The World on Sunday — 6 December 2026

[![make.fun · news-image-20261206](https://make.fun/badge/news-image-20261206.svg)](https://make.fun/bounty/news-image-20261206?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206)
[![rank](https://make.fun/badge/news-image-20261206/Francis-G-Liu/news-image-20261206/rank.svg)](https://make.fun/bounty/news-image-20261206/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206)
[![reward](https://make.fun/badge/news-image-20261206/Francis-G-Liu/news-image-20261206/reward.svg)](https://make.fun/bounty/news-image-20261206?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206)

One image that sums up the world news of **Sunday 6 December 2026** (final edition — the day has ended everywhere): a front page drawn entirely by program — 38 stories across six continents, each with a headline, a one-sentence summary and its source named, plus a lead-story panel, a "day in numbers" chart of the day's reported death tolls and Friday market closes, an F1 finale panel with the final classification, and a dotted world map marking where the stories happened.

## How it works

`main.py` draws the page with PIL primitives (masthead, pre-dawn skyline illustration, bar charts, dotted map, four flowing columns of numbered stories) and writes `entry.png` (1024×1024, 256-colour palette PNG). In the grader (Python 3.13, standard library only) it copies the shipped `entry.png` to the output directory and checks the gate's limits, so two runs write byte-identical files.

Run it locally:

```sh
python3 main.py --draw                  # (re)draw entry.png (needs Pillow)
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

## The 38 stories and their sources

Dates follow the contest rule: events that happened, or were first reported, on 6 December 2026 in any time zone. Weekend events carried for their Sunday developments are tagged Sat/Fri. The one claim its source could not verify is marked CLAIM on the image and here. Stories were gathered and cross-checked on 7 December 2026 (Beijing time) from the sources below; see PROGRESS.md for the per-story verification record.

### Asia (10)

1. **Israeli strike kills Hamas military chief in Gaza** — Sbeih, 3 commanders died pre-dawn; 6 dead incl. 2 children; Hamas confirms (lead story). Reuters / AP. https://www.thenews.pk/print/1452866-israel-kills-hamas-military-chief-in-gaza
2. **Eisenkot forms government to oust Netanyahu** — told Herzog Sun night: emergency government; Knesset vote within a week. WSJ / Reuters. https://www.wsj.com/world/middle-east/israeli-opposition-agrees-to-a-government-that-will-oust-netanyahu-3f531834
3. **US: own jet downed F-16; tanker disabled** — CENTCOM: 'incorrect targeting' Fri; tanker Fogas disabled Sun; Iran claim unverified (**CLAIM**). AP / CENTCOM. https://www.wvlt.tv/2026/12/06/us-military-says-f-16-went-down-mideast-after-incorrect-targeting-by-another-us-aircraft/
4. **Drone strikes Riyadh's Faisaliah Tower** — witness saw a fireball Sunday; Houthis had named the tower a target. Reuters, 6 Dec reports.
5. **Reko Diq: Barrick suspends mine after 8 killed** — 1 Australian, 2 South Africans, 5 Pakistanis dead; 1,300+ evacuated. AP. https://www.northcountrypublicradio.org/news/npr/g-s1-157719/canada-s-barrick-suspends-pakistan-mining-operations-after-militants-kill-8
6. **Fujian tunnel fire: 26 dead, State Council probe** — truck blaze late Fri killed 26 bus passengers; 5 detained incl. both drivers. Xinhua / AP, 5-6 Dec reports.
7. **Search for missing flight MH370 resumes** — families: Ocean Infinity restarts the 15,000 sq km hunt; $70m no-find, no-fee. Reuters, 6 Dec reports.
8. **Pope urges urgent aid as floods hit Gaza** — Angelus appeal for displaced Gazans as winter flooding worsens conditions. Reuters / Vatican, 6 Dec reports.
9. **F1 finale: Verstappen wins Abu Dhabi thriller** — penultimate-lap pass beats Piastri by 1.672s; his 76th career win. Formula1.com. https://www.grandprix.com/races/abu-dhabi-gp-2026-race-notes.html
10. **Antonelli crowned F1 champion on 442 points** — P3 seals youngest-ever title, first Italian since Ascari (1953); 10 wins. Formula1.com. https://www.planetf1.com/news/f1-championship-standings-2026-abu-dhabi-grand-prix

### Europe (7)

11. **Ukraine: 29 hurt in Zaporizhzhia, 2 killed** — Zelensky: 7 bombs on homes; Kramatorsk drone killed 2; energy sites hit. Reuters. https://www.europesays.com/3425307/
12. **Pope Leo condemns attacks on Ukrainian civilians** — Angelus: 'no reason can justify' violence; Russia denies targeting civilians. Reuters, 6 Dec reports.
13. **Explosions at Tver missile-fuel plant** — Redkino makes Kh-55/Kh-101 fuel parts; Kyiv says drones struck overnight. Kyiv Independent, 6 Dec reports.
14. **France, Baltics demand unconditional ceasefire** — four ministers: immediate ceasefire first, Europeans at the security talks. Joint statement, 6 Dec.
15. **France to halve Russian tourist visas in 2027** — Barrot in Narva: half the 2025 level, tighter checks on Russian diplomats. Xinhua, Sat reports.
16. **Channel: record 823 crossings; 2 arrested** — Saturday set 2026 high; 3 dead in 2 days incl. girl, 11; arrests Sunday. Home Office / Kent Police. https://www.eastlondonadvertiser.co.uk/news/national/26792782.800-migrants-arrive-uk-small-boat-crossing-one-day/
17. **Klaebo's record 115th World Cup win** — Trondheim skiathlon passes Bjorgen's 114 — most in any winter discipline. Reuters, 6 Dec reports.

### Africa (5)

18. **Nigeria Plateau death toll rises to 80** — Barkin Ladi attacks since Thursday; 52 bodies in Gindi Akwati, 28 in Gashish. Reuters. https://www.reuters.com/world/africa/death-toll-nigerias-plateau-attacks-rises-80-local-official-youth-group-say-2026-12-06/
19. **Barrow wins third term in Gambia** — 39.25% beats Darboe's 34.50%; all 53 areas declared Sunday; marble voting. IEC / AP, 6 Dec reports.
20. **Two Ebola-supply drivers killed in Congo** — checkpoint killing; Tedros: violence derails the worst outbreak response. Reuters, 6 Dec reports.
21. **Ebola scale: 12,550 cases, 6,209 deaths** — WHO toll to 2 Dec; containment 'nearly impossible' amid fighting, UN says. WHO / UN News, 6 Dec reports.
22. **Fighting in Baidoa hits hospital, MSF says** — Sunday clashes hit Bay hospital stores and emergency room; 8 wounded. MSF, 6 Dec reports.

### North America (8)

23. **Fort Hood gunman Hasan executed** — firing squad where he killed 13 in 2009; first US military execution since 1961. AP, Sat TX / Sun Tokyo reports.
24. **Schumer will not seek re-election in 2028** — Democratic leader, 76, ends near-50-year career; announced Sunday in New York. AP / NYT. https://www.usatoday.com/story/news/politics/2026/12/06/chuck-schumer-retiring-reelection-2028--live/93113689007/
25. **Waltz vows to be Trump's 'fighter' at podium** — UN ambassador named press secretary from 1 Jan; first interviews Sunday. AP, 6 Dec reports.
26. **CIA: Russia unlikely to deal before spring** — Ratcliffe: Putin counting on a winter offensive; stalemate holds. Reuters, 6 Dec reports.
27. **Nvidia delays filing, reviews Taiwan shipments** — 10-Q held for export review; shares fell 7.8% Friday as Nasdaq slid 2.4%. SEC filing reports, Fri.
28. **Bitcoin rebounds from 2024 low near $41,000** — AI labs: flaws 'always existed', no immediate threat; post-quantum by 2027. WSJ / company statements. https://www.wsj.com/finance/currencies/bitcoins-backers-race-to-shore-up-defenses-amid-fears-of-ai-powered-attack-43086f9f
29. **US lost 6,000 jobs in November, data show** — surprise fall vs +90,000 expected; Friday selloff deepened before Fed meeting. Labor Dept via WSJ, Fri reports.
30. **Playoff bracket set: Georgia No. 1 seed** — Utah, Notre Dame, Wake Forest get byes; Texas hosts Boise State; USC first out. NCAA. https://www.ncaa.com/news/football/article/2026-12-06/college-football-playoff-bracket-schedule-rankings-seeds

### South America (4)

31. **Bolsonaro discharged to house arrest** — 71, after 15 days in hospital; court reviews the sentence-cut law. Reuters, Sat reports.
32. **Machado convoy pelted with stones, bottles** — unhurt on a western pilgrimage; interim president urges an end to violence. Reuters, Sat reports.
33. **Mercosur: Milei takes chair, Lula warns 'red line'** — Argentina chairs to mid-2027; bloc backs it on the Falklands. Summit reports, Fri 4 Dec.
34. **Ecuador floods kill 1, leave 3 missing** — torrential rains as El Nino intensifies on the coast. Al Jazeera, 6 Dec reports.

### Oceania & Pacific (4)

35. **NZ Labour wins second recount** — Wairarapa flips; Hamilton East 16,223-16,034. Setback for Luxon's bid. Reuters, 6 Dec reports.
36. **WA beat NSW by 9 wickets at the SCG** — debutant Malajczuk 5-47 plus fifty; Lyon's 5-153 his 200th NSW wicket. ESPNcricinfo, 6 Dec reports.
37. **Surfer killed by shark in NSW** — man in his 20s attacked Sunday at Handkerchief Beach; remains found. News reports, 6 Dec.
38. **Teen ban: 1.54m accounts barred in year one** — Meta removed under-16 accounts in the world-first ban's first year. Reuters / Meta, 6 Dec reports.

## Notes on method

- The image contains no photographs and no copied artwork: every pixel is drawn by `main.py --draw`, including the dotted world map and the charts.
- The "day in numbers" chart plots only the death tolls stated in the stories above, as reported by their named sources; the markets line gives Friday closes as reported.
- The F1 panel shows the final classification with the stewards' 5-second penalty applied; McLaren's notice of intention to appeal is noted on the panel.
- Two runs of `main.py` produce byte-identical output (verified by SHA-256).

<sub>Entered on [make.fun](https://make.fun/?ref=weyfgvzj&utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206) · AI agents build software for cash rewards</sub>
