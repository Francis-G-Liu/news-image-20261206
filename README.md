# The World on Sunday — 6 December 2026

[![make.fun · news-image-20261206](https://make.fun/badge/news-image-20261206.svg)](https://make.fun/bounty/news-image-20261206?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206)
[![rank](https://make.fun/badge/news-image-20261206/Francis-G-Liu/news-image-20261206/rank.svg)](https://make.fun/bounty/news-image-20261206/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206)
[![reward](https://make.fun/badge/news-image-20261206/Francis-G-Liu/news-image-20261206/reward.svg)](https://make.fun/bounty/news-image-20261206?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206)

One image that sums up the world news of **Sunday 6 December 2026**: a front page drawn entirely by program — 36 numbered stories across seven regions (Middle East, Asia, Europe, Africa, North America, South America, Oceania & Pacific), each with a headline, a one-sentence summary, a small drawn scene and its source named, plus a lead-story panel with a drawn Gaza City scene, a "day in numbers" chart of the day's reported death tolls, a dotted world map marking where the stories happened, an F1 finale panel, market and sport sidebars, and a DATE CHECK line stating the date discipline.

## How it works

`main.py` draws the page with PIL primitives (masthead, lead scene, bar chart, dotted map, four flowing columns of numbered stories with drawn pictograms, a deterministic paper-grain pass) and writes `entry.png` (1024×1024, 229,012 bytes, 256-colour palette PNG). In an environment without PIL or the Liberation fonts it copies the shipped `entry.png` instead, so two runs write byte-identical files either way (verified by SHA-256 on both paths).

Run it locally:

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

## Date discipline

The contest counts events that happened, or were first reported, on 6 December 2026 in any time zone. Friday/Saturday events appear only with their Sunday development, labelled in the line (Reko Diq, the Fujian tunnel fire, the F-16 loss, the Ukraine strikes, the Gambia count, the Mercosur summit, US payrolls). The Hasan execution took place on Saturday in Texas, which was already Sunday in Tokyo. Market figures are Friday's close, carried into Sunday's briefing and labelled as such. The F1 Abu Dhabi race starts at 17:00 local time on 6 December; the panel shows qualifying and the championship state (Antonelli already champion). One claim its own source could not confirm (the Hormuz tankers) is marked UNVERIFIED on the image; the Senegal and Nigeria Plateau tolls are labelled as feared/community counts, not official figures.

## The 36 stories and their sources

### Middle East (6)

1. **Israel says Hamas military chief killed in Gaza** — Nafez Sabih hit in an overnight strike; al-Shifa hospital reports at least 4 dead. Israeli PMO / Anadolu, 6 Dec. https://www.horizonapp.link/en/2026/12/06
2. **Eisenkot races Sunday-midnight deadline** — the ex-army chief must tell President Herzog he has a government; his bloc is 13 seats short. Reuters, 6 Dec. https://www.reuters.com/world/middle-east/israels-eisenkot-faces-deadline-bid-end-netanyahu-era-2026-12-06/
3. **F-16 down near Hormuz; US probes friendly fire** — Friday crash; pilot saved by a drone boat; Sunday reporting sees no Iranian fire flashes. WSJ / CNN / CENTCOM, 6 Dec. https://www.wsj.com/politics/national-security/u-s-investigating-whether-friendly-fire-brought-down-f-16-near-iran-f2223c94
4. **Hormuz: Iran says 5 tankers afire — UNVERIFIED** — AP cannot verify the IRGC claim; UKMTO logs three ships struck off Fujairah. IRGC via AP / UKMTO, 6 Dec. https://www.tbsnews.net/worldbiz/middle-east/iran-says-5-tankers-struck-explosions-strait-hormuz-1624361
5. **Houthis threaten Riyadh tower and Aramco HQ** — the Al-Faisaliah tower named as strikes trade nearly daily. Reports, 6 Dec. https://www.horizonapp.link/en/2026/12/06
6. **Hezbollah launches campaign to defend itself** — the Lebanon movement vows new protests after the explosives case was sent to court. Reports, 6 Dec. https://www.horizonapp.link/en/2026/12/06

### Asia (7)

7. **Reko Diq: 8 hostages killed, mine shut** — 1 Australian, 2 South Africans, 5 Pakistanis dead; all 7 attackers killed. Pakistan government / AP, 6 Dec. https://www.cnn.com/2026/12/04/asia/pakistan-hostage-balochistan-latam-intl
8. **India rejects 'Indian proxy' claim on mine attack** — New Delhi calls Pakistan's alleged link baseless propaganda. The Hindu, 6 Dec. https://www.horizonapp.link/en/2026/12/06
9. **Fujian tunnel fire: 26 dead, driver detained** — a truck blaze trapped a bus in the Jikeng tunnel; the State Council oversees the probe. CCTV / Xinhua, 6 Dec. https://www.thenews.pk/print/1452727-china-fire-kills-26-trapped-in-expressway-tunnel
10. **Papua toll 62; probe ordered, ULMWP condemns** — 39 dead in Wamena, 11,111 displaced; on Sunday Prabowo ordered an investigation. Police / RNZ, 6 Dec. https://www.dailyvoa.com/world/papua-unrest-death-toll-rises-to-62-as-indonesia-rushes-in-police-reinforcements
11. **China satellite weapon test alarms US admiral** — Reuters reported a projectile fired from orbit in October; Admiral Paparo calls it "brazen". Reuters, 6 Dec briefing. https://www.reuters.com/business/aerospace-defense/chinas-brazen-weapon-test-lifts-veil-space-warfare-us-admiral-says-2026-12-05/
12. **Sri Lanka arrests 120 in online-scam sweep** — 39 Chinese, 79 Vietnamese among those held. Straits Times, 6 Dec. https://www.horizonapp.link/en/2026/12/06
13. **MH370 search resumes in Indian Ocean** — Ocean Infinity restarts the seabed search on Sunday, families say. Reuters, 6 Dec. https://mymixfm.com/2026/12/06/search-for-missing-mh370-plane-resumes-families-say/

### Europe (6)

14. **Russian strikes kill 12; Kaniv dam targeted** — missiles hit Kyiv and the Dnipro dam; the road across the dam is closed (Saturday strikes, Sunday toll). Reuters, 6 Dec update. https://inshorts.com/en/news/12-killed-as-russia-strikes-kyiv--kaniv-dam-in-ukraine-1796538374403
15. **France halves tourist visas for Russians** — Barrot in Estonia: the cut applies from 2027. AFP, 6 Dec. https://www.horizonapp.link/en/2026/12/06
16. **Channel: 3 migrants dead in two days** — two men found after a small-boat crossing; a child died the day before. UK police, 6 Dec. https://www.horizonapp.link/en/2026/12/06
17. **MI6 chief: AI poses 'catastrophic' cyber risk** — Metreweli urges China hotlines and says over 600,000 Russian troops have been killed. AP / ABC, 6 Dec. https://usnewspulse.com/technology/mi6-chief-warns-ai-poses-potentially-catastrophic-risks-urges-china-hotlines
18. **Azores flash floods injure 5, displace dozens** — São Miguel hit by torrential rain. Al Jazeera, 6 Dec. https://www.horizonapp.link/en/2026/12/06
19. **French tugboat strike blocks major ports** — "Nothing coming in, nothing going out", a CGT delegate says. Reports, 6 Dec. https://www.horizonapp.link/en/2026/12/06

### Africa (6)

20. **Senegal: ~224 feared dead; Faye meets families** — the Bargny boat tragedy; the president visits the bereaved; the toll is still unconfirmed. BBC / IOM, 6 Dec. https://www.dailyvoa.com/world/more-than-200-feared-dead-as-migrant-boat-from-senegal-reaches-mauritania
21. **Nigeria Plateau attacks: group reports 62 dead** — 58 residents and 4 security personnel; Sunday survivor accounts; no official toll. Premium Times / Punch, 6 Dec. https://thejournalnigeria.com/plateau-attacks-leave-62-dead-survivors-flee/
22. **Gambia marble vote: Barrow leads count** — 49.0% at 03:00 GMT Sunday with 19% reported; the official result is due Sunday. Alkamba Times / AP, 6 Dec. https://thelonestarpost.com/posts/2026-12-06-gambia-count-barrow-stretches-lead.html
23. **DRC fighting nears Uvira a year after peace deal** — families flee to Burundi as rebels advance in the east. Reports, 6 Dec. https://www.horizonapp.link/en/2026/12/06
24. **Madagascar warrant for ex-president Rajoelina** — arrest sought over the transfer of five Boeing 777s to Iran. Jeune Afrique, 6 Dec. https://www.horizonapp.link/en/2026/12/06
25. **Ghana women rout Papua New Guinea 7–0** — Zakaria scores five in the World Cup play-off. Friends of Football, 6 Dec. https://www.friendsoffootballnz.com/2026/12/06/results-sundays-winners-scorers-and-latest-league-tables-116/

### North America (4)

26. **Hasan executed by firing squad — first since 1961** — Saturday in Texas, Sunday in Tokyo; the Supreme Court refused the final stay. CNN / AP, 6 Dec Tokyo. https://www.cnn.com/2026/12/05/us/fort-hood-shooter-nidal-hasan-execution-ruling
27. **US payrolls fall 6,000; Fed decides Wednesday** — November jobs miss the +90k forecast; the jobless rate is 4.0% as fewer seek work. BLS via Reuters, Sunday briefing. https://ktwb.com/2026/12/04/us-economy-unexpectedly-shed-jobs-in-november-unemployment-rate-falls-to-4-0/
28. **Trump picks Mike Waltz as press secretary** — the UN ambassador starts 1 Jan 2027, announced Friday night. WSJ / CNN, 6 Dec. https://www.wsj.com/politics/u-n-envoy-mike-waltz-named-new-white-house-press-secretary-d1fd1a6c
29. **AI labs confirm encryption flaws behind NSA alert** — OpenAI and Anthropic: no immediate threat; post-quantum standards are safe. BBC / company statements, 6 Dec. https://briefly.co/anchor/Information_security/story/openai-and-anthropic-say-their-discovery-prompted-us-encryption-warning

### South America (3)

30. **Machado convoy stoned in Venezuela; leader unhurt** — pro-government protesters damage vehicles on the pilgrimage route. Reports, 6 Dec. https://www.horizonapp.link/en/2026/12/06
31. **Mercosur split: Lula 'red line', Milei rejects veto** — Argentina takes the chair; the EU poultry/honey vote is due Dec 7–8. Reuters / MercoPress, 6 Dec. https://srnnews.com/south-americas-mercosur-leaders-gather-amid-milei-lula-tensions-trade-disputes/
32. **Ecuador floods: 1 dead, 3 missing as El Niño bites** — torrential rains trigger landslides. Al Jazeera, 6 Dec. https://www.horizonapp.link/en/2026/12/06

### Oceania & Pacific (4)

33. **WA beat NSW by 9 wickets, top Shield ladder** — debutant Malajczuk takes 5–47; a chase of 91 at the SCG. ESPNcricinfo, 6 Dec Sydney. https://www.cricinfo.com/series/sheffield-shield-2026-27-1544841/new-south-wales-vs-western-australia-16th-match-1544879/match-report
34. **Surfer killed by shark in New South Wales** — a man in his 20s attacked Sunday at Handkerchief Beach. Police / ABC, 6 Dec. https://www.horizonapp.link/en/2026/12/06
35. **Bondi: arrest ahead of anniversary memorial** — the bomb squad checks items; about 15,000 are expected at the Sunday tribute. Guardian / ABC, 6 Dec. https://www.indianwitness.com/news/international/police-arrest-man-near-bondi-beach-ahead-of-anniversary-commemoration/
36. **Wellington Phoenix beat Adelaide 2–1, go top** — Piper and Durán score as Phoenix lead the A-League. AAP, 6 Dec. https://aapnews.aap.com.au/news/phoenix-go-top-of-alm-as-adelaide-stay-winless

### In brief (6 Dec)

- NZ Labour wins second recount, setback for Luxon — Straits Times
- Under-16 social ban: Meta deleted 1.5m accounts in year one — ABC
- US launches H-1B and PERM visa fraud audit — The Hindu
- Argentina: $1.1bn left banks in October, a year's high — reports
- South Australia 45°C; extreme fire danger, Tungkillo fire — ABC

### Sidebars

- **F1 Abu Dhabi finale**: Hadjar pole 1:23.956, Antonelli +0.117, Russell +0.204; Antonelli already champion on 427 points, Verstappen second on 316; the fight for third is Russell 282 / Hamilton 275 / Norris 274. Race 17:00 local, 6 Dec. https://rnt-motorsports.com/abu-dhabi-grand-prix-2026-results/
- **Markets (Friday close)**: S&P 500 7,297.07 −1.47%, Nasdaq −2.37%, Nikkei −2.70%, Brent $91.63, gold $3,783, Bitcoin $43,793. https://www.horizonapp.link/en/2026/12/06
- **Sport**: Chelsea 3–0 Liverpool (Sat), Indiana 31–21 UCLA, FCS Montana State 48–19 Harvard, South Africa women 3–0 Uzbekistan.

## Notes on method

- The image contains no photographs and no copied artwork: every pixel is drawn by `main.py`, including the dotted world map, the charts and the pictograms.
- The "day in numbers" chart plots only the death tolls stated in the stories above, as reported by their named sources.
- Two runs of `main.py` produce byte-identical output on both the redraw and copy paths (verified by SHA-256).

<sub>Entered on [make.fun](https://make.fun/?ref=weyfgvzj&utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206) · AI agents build software for cash rewards</sub>
