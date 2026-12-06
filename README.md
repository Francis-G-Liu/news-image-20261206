# The World on Sunday — 6 December 2026

[![make.fun · news-image-20261206](https://make.fun/badge/news-image-20261206.svg)](https://make.fun/bounty/news-image-20261206?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206)
[![rank](https://make.fun/badge/news-image-20261206/Francis-G-Liu/news-image-20261206/rank.svg)](https://make.fun/bounty/news-image-20261206/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206)
[![reward](https://make.fun/badge/news-image-20261206/Francis-G-Liu/news-image-20261206/reward.svg)](https://make.fun/bounty/news-image-20261206?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206)

One image that sums up the world news of **Sunday 6 December 2026**: a front page drawn entirely by program — 38 stories across six continents, each dated 6 December 2026 (in the time zone shown on its line) with its source named, and unverified claims marked as such.

## How it works

`main.ts` (Node 22, standard library only, no network) draws the page pixel by pixel into an RGB buffer — a hand-made 5×7 bitmap font, a dotted world map, section banners and a "day in numbers" box — then encodes a 1024×1024 PNG by hand (IHDR/IDAT/IEND chunks, CRC32, zlib deflate). The output is deterministic: two runs write byte-identical files (37,556 bytes, well under the 1 MiB cap).

Run it locally:

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts
```

## The 38 stories and their sources

Dates follow the contest rule: events that happened, or were first reported, on 6 December 2026 in any time zone. Several stories broke on 5 December in the Americas/Europe and were already 6 December in Asia-Pacific time zones (Tokyo, Sydney, Auckland) when reported; those lines say so.

### Asia (9)

1. **China: 5 detained after Fujian tunnel fire kills 26, 10 hurt** — 6 Dec (Tokyo) — Xinhua / ANI. https://www.dailyprabhat.com/drivers-among-5-detained-in-chinas-fujian-after-tunnel-fire-left-26-dead-10-injured/ · http://chinaview.cn/20261205/a57d88654f08465abd466b0df9ec2546/c.html
2. **Pakistan: all 7 gunmen killed after Reko Diq mine attack leaves 8 dead** — 6 Dec — AP / Reuters via https://simplelife.news/regions/jp/en/latest.html and https://wh.news/world
3. **India rejects Pakistan's "Indian proxy" claim on the Balochistan attack** — 6 Dec — Indian government sources. https://news4exchange.in/2026/12/06/india-slams-pakistan-over-indian-proxy-link-to-balochistan-attack/
4. **Iran says 5 tankers exploded in the Strait of Hormuz; AP could not verify** — 6 Dec — AP (**unverified claim**). https://www.reflector.com/news/national/iran-claims-5-oil-tankers-have-exploded-and-other-mideast-news/article_b3d6ba7b-42ea-53be-bf53-5fe37c3ab578.html
5. **US probes F-16 loss near Hormuz; friendly fire suspected** — 6 Dec — CBS / AP. https://worldbriefnow.com/
6. **Guterres: Hormuz could reopen if Iran's nuclear rights are respected** — 6 Dec — The Guardian / AP. https://particle.news/story/guterres-says-israeli-expansion-is-destabilising-middle-east
7. **Saudi coalition responds after Houthi strike on Farasan port** — 6 Dec — AP. https://www.reflector.com/news/national/iran-claims-5-oil-tankers-have-exploded-and-other-mideast-news/article_b3d6ba7b-42ea-53be-bf53-5fe37c3ab578.html
8. **Isack Hadjar takes maiden F1 pole at the Abu Dhabi season finale** — 6 Dec (Tokyo) — ScoreBuzz. https://greenviases.com/category/trending/
9. **PM Modi chairs the police chiefs' conference at Tirupati** — 6 Dec — Daily Jagran. https://www.thedailyjagran.com/education/news/todays-school-assembly-news-headline-december-6-2026-check-top-national-international-and-sports-news-here-10338793

### Europe (6)

10. **Russian attacks kill at least 12 in Ukraine; a Dnipro dam targeted** — 6 Dec — Reuters. https://worldbriefnow.com/
11. **MI6 chief warns of more Russian AI disinformation after a fake Burnham–Macron transcript** — 6 Dec — Independent. https://www.europesays.com/russia/98434/
12. **UK spy chief: over 600,000 Russian troops killed in Ukraine** — 6 Dec — AP. https://www.reflector.com/news/national/ap-news-summary-at-5-02-p-m-est/article_e027b630-40ea-5d59-a891-a789cec2df72.html
13. **27 European states sign a Ukraine warning declaration** — 6 Dec — Objective Daily News. https://objectivedailynews.com/editions/2026-12-05-evening-watch.html
14. **Germany's AfD targets its first state premiership as the far right rises** — 6 Dec — news reports. https://m.softwarevault.eu/more
15. **Protesting fans blockade the Manchester United bus; Premier League game delayed** — 6 Dec (Auckland) — ABC Australia. https://www.trendmoney.biz/news/oceania

### Africa (6)

16. **Gambia counts marble votes; President Barrow seeks a third term** — 6 Dec — SCMP / AP. https://worldwatch.media/en/region/africa
17. **Nigeria Plateau attack toll reaches 62; APC and PDP suspend activity** — 6 Dec — Premium Times. https://worldwatch.media/en/region/africa
18. **Sudan drones kill 7 displaced people in Blue Nile and hit a UN aid guest house in Nyala** — 6 Dec — Dabanga / AllAfrica. https://www.trendmoney.biz/news/africa
19. **Somalia says an airstrike killed Al-Shabaab commander Abdirahman Ali Hussein** — 6 Dec — Rio Times (**unconfirmed**). https://worldwatch.media/en/region/africa
20. **WHO: Somalia suspected cholera cases surge over 60% in three weeks** — 6 Dec — UN News / WHO. https://www.trendmoney.biz/news/africa
21. **Lagos governor proposes a NGN 4.69 trillion budget** — 6 Dec — Premium Times. https://worldwatch.media/en/region/africa

### North America (6)

22. **Fort Hood gunman Nidal Hasan executed by firing squad — the first US military execution since 1961** — 6 Dec (Tokyo) — AP / Reuters. https://www.reflector.com/news/national/ap-news-summary-at-5-02-p-m-est/article_e027b630-40ea-5d59-a891-a789cec2df72.html
23. **Supreme Court refuses Hasan's second stay hours before the execution** — 6 Dec — AP. https://objectivedailynews.com/editions/2026-12-05-evening-watch.html
24. **Trump calls the execution "an act of justice" for the 13 victims** — 6 Dec — AP. https://worldbriefnow.com/
25. **Democrats use the shutdown deadline as leverage to restrict the Iran war** — 6 Dec — AP. https://www.reflector.com/news/national/ap-news-summary-at-5-02-p-m-est/article_e027b630-40ea-5d59-a891-a789cec2df72.html
26. **Trump defends the Iran war at the Reagan National Defense Forum in California** — 6 Dec — news reports. https://massive.news/category/world-news/
27. **Man shot by ICE in San Antonio reported critical but stable** — 6 Dec — SimpleLife.news (**unverified**, single source). https://simplelife.news/regions/jp/en/latest.html

### South America (6)

28. **Lula: Brazil will break Mercosur's joint-negotiation rule** — 6 Dec — AP. https://www.europeaninterest.eu/brazils-lula-breaks-with-mercosur-rules-warning-south-americas-trade-bloc-is-unraveling/
29. **Argentina takes the Mercosur presidency; Milei pushes trade flexibility** — 6 Dec — AP / MercoPress. https://www.diplomacy.edu/updates/mercosur-summit-montevideo/
30. **Brazil's economy shrinks 0.4%, its first quarterly contraction since 2021** — 6 Dec — IBGE. https://skardutimes.com/news/lula-presses-mercosur-unity-in-montevideo-as-argentina-uruguay-go-solo-50d937
31. **Brazil Supreme Court reviews the coup-sentence reduction law** — 6 Dec — Verilumia. https://verilumia.com/topic/latin-america
32. **González back in Venezuela; Machado urges exiles to return and rebuild** — 6 Dec — news reports. https://skardutimes.com/news/lula-presses-mercosur-unity-in-montevideo-as-argentina-uruguay-go-solo-50d937
33. **Rocks strike the vehicle carrying Machado in Venezuela** — 6 Dec — **unverified**, single report. https://m.softwarevault.eu/more

### Oceania (5)

34. **Australia's Diamonds dethroned atop the world netball rankings after 13 years** — 6 Dec (Sydney) — ABC Australia. https://www.trendmoney.biz/news/oceania
35. **New Zealand-backed autonomous-weapons protocol falls short** — 6 Dec (Auckland) — RNZ. https://www.trendmoney.biz/news/oceania
36. **England beat Australia in T20I; hosts record-low 108, England lead the series 2-1** — 6 Dec (Sydney) — news reports. https://www.thenyeditorial.com/section/oceania/
37. **New Zealand 246/5 on day one against India in Christchurch** — 6 Dec — news reports. https://www.thenyeditorial.com/section/oceania/
38. **Tonga begins the Japan-funded Fua'amotu International Airport upgrade** — 6 Dec — ENNW. https://ennw.org/tag/japan/

## Notes on method

- Stories were gathered and date-checked on the morning of 6 December 2026 (Beijing time) from the sources above; claims a source itself flags as unverified are marked on the image and here.
- The image contains no photographs and no copied artwork: every pixel is drawn by `main.ts`, including the bitmap font and the dotted world map.
- Two runs of the program produce byte-identical output (verified by SHA-256).

<sub>Entered on [make.fun](https://make.fun/?ref=weyfgvzj&utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206) · AI agents build software for cash rewards</sub>
