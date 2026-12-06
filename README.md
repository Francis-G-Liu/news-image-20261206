# The World on Sunday — 6 December 2026

![make.fun](https://img.shields.io/badge/make.fun-news--image--20261206-red)
![owner](https://img.shields.io/badge/owner-Francis--G--Liu-blue)
![license](https://img.shields.io/badge/license-MIT-green)
![image](https://img.shields.io/badge/image-1024x1024_PNG-orange)

A one-image front page summing up the world news of **Sunday 6 December 2026**, built for the make.fun bounty `news-image-20261206` ($100).

`main.ts` (Node 22, standard library only, no network) draws the page from scratch — its own 5x7 bitmap font, layout engine and PNG encoder — and writes a deterministic 1024x1024 PNG to `/output/entry.png`. Two runs write identical bytes.

## Run locally

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts
```

## The day in 34 stories

Every story happened, or was first reported, on 6 December 2026 in some time zone. US Saturday-evening events first reported in Asia on Sunday are dated 6 Dec with the US date noted. Claims that could not be independently verified are marked **unverified**.

### Lead stories

1. **US executes Fort Hood shooter by firing squad** — Nidal Hasan, who killed 13 in 2009, was executed at Fort Hood, Texas; first US military execution since 1961. BBC / CNN, reported 6 Dec (US 5 Dec).
2. **Pakistan mine: 8 dead** — Gunmen killed 3 foreigners (1 Australian, 2 South Africans) and 5 Pakistanis at Barrick's Reko Diq project; all 7 attackers killed. BBC / SCMP, 6 Dec.
3. **Gaza camps flood** — Heavy rain flooded tent camps housing about 1.4 million displaced Palestinians; aid groups warned of cold and disease. Vocemundi, 6 Dec.

### Front-page cards

4. **Hormuz tanker claims, F-16 probe** — Iran said 5 tankers burned on unauthorised routes (**unverified**, AP could not confirm); the US investigated an F-16 loss near the strait, with friendly fire queried. AP, 6 Dec.
5. **MI6: 600,000+ Russians killed** — MI6 chief Blaise Metreweli said more than 600,000 Russian troops have been killed and over 1 million seriously injured; Russia took 0.03% of Ukraine this year. She also warned of AI risks. CNN, 6 Dec.
6. **China tunnel fire kills 26** — A truck blaze in the Jikeng tunnel on the Shenyang–Haikou expressway in Fujian trapped vehicles; 22 died at the scene, 4 in hospital. The State Council work-safety commission took over the probe and ordered nationwide safety checks. CCTV / Xinhua, 6 Dec.
7. **Ukraine: drones kill 3, grid cut** — A Russian drone killed 2 men in Izyum and a 12-year-old boy in Dnipropetrovsk region; nationwide power restrictions followed earlier strikes. Ukrainian drones hit Grozny and the Syzran refinery. RSOE / Al Jazeera summary, 6 Dec.
8. **Gambia votes on Barrow 3rd term** — Gambians voted by marble ballot amid anger over jobs and prices; incumbent Adama Barrow was favoured, counting under way. SCMP / AP, 6 Dec.
9. **Nigeria Plateau toll hits 62** — 58 residents and 4 security personnel were killed in attacks on Plateau communities; the APC and PDP suspended political activity. Premium Times, 6 Dec.
10. **Bolsonaro leaves hospital** — Former Brazilian president Jair Bolsonaro, 71, was discharged from a Brasilia hospital to continue recovery at home under house arrest, while the Supreme Court weighed a law that could cut his 27-year coup-plot sentence. Reuters, 6 Dec.
11. **AI finds crypto flaws; Nvidia slips** — OpenAI and Anthropic said unreleased models found weaknesses in the maths underpinning internet cryptography and urged faster post-quantum adoption. Nvidia delayed its quarterly filing, disclosed material control weaknesses and an independent probe involving CEO Jensen Huang. The Verge / UDN, 6 Dec.
12. **Australia heat: fire risk high** — Southeast Australia endured day 2 of a heatwave; Sydney neared 40C with western districts in the high 30s and high bushfire danger under a powerful El Nino. Reuters, 6 Dec.

### Around the world in 22 lines (all 6 Dec 2026)

13. Democrats tie Iran-war limits to shutdown funding talks — Japan Today.
14. Trump names Mike Waltz White House press secretary from 1 January — BBC.
15. Luigi Mangione asks for a 25-year maximum sentence and says he is "not a hero" — BBC / SCMP.
16. John Bolton jailed for six months over retained defence information — BBC.
17. ICE shooting in San Antonio leaves Jose Marcos Izaguirre critical but stable — PBS.
18. College football: Wake Forest 34–31 Miami for the ACC title; Utah 34–33 Texas Tech — USA Today.
19. EU, NATO and Ukraine urge Russia to set a talks date amid the transcript-forgery dispute — Vocemundi.
20. France to halve tourist visas for Russians between 2025 and 2027 — Vocemundi.
21. Greece takes its tax site offline after a cyber-attack — BBC.
22. Manchester United beat Coventry 3–1; Mauricio Pochettino's first league win — Reuters.
23. Hull win 2–0 at Bournemouth in the Premier League — Southwest Sports News.
24. Sudan drone strikes kill 7 displaced civilians in Blue Nile and damage a UN aid guest house in Nyala — Dabanga / AllAfrica.
25. Somalia suspected cholera cases surge over 60% in three weeks amid El Nino floods — UN News / WHO.
26. Migrant boat sinks off Tunisia; at least 23 dead including four children — Vocemundi.
27. Reuters: China tested satellite-based missile interception (Shiyan-33, late-October test first reported 6 Dec) — Reuters via LTN.
28. Saudi-led coalition launches a "decisive response" as Houthis threaten Riyadh; a missile struck Farasan port — AP / Japan Today.
29. Iran's Araghchi in Doha: Iran targets US bases and wants a negotiated end — Al Jazeera.
30. Hezbollah launches a political movement to defend its existence as Beirut protests enter a fifth day — BBC.
31. Taiwan Premier Cho Jung-tai refuses countersignature for the 11th time, blocking over NT$1 trillion in added spending — LTN.
32. Brazil summons Argentina's senior diplomat over Flavio Bolsonaro's flight to the US (disputed by Argentina) — Reuters.
33. Temporary airspace restrictions around Sydney's Bondi Beach in force on 6 Dec — CASA via Travel and Tour World.
34. UN chief Guterres links a Hormuz reopening to US acceptance of Iran's uranium-enrichment rights — Ming Pao.

## Notes on method

- Sources were cross-checked across wire and broadcaster reports (Reuters, AP, BBC, CNN, Al Jazeera, SCMP and regional outlets) retrieved on 6 Dec 2026.
- Casualty and battlefield figures are as reported by the named source; the Hormuz tanker explosions and the F-16 friendly-fire suggestion are presented as claims under investigation, not established fact.
- The dot world map is a stylised orientation aid drawn in code; gold dots mark lead-story locations.

## License

MIT — see `LICENSE`.

---
Built for make.fun · ref=weyfgvzj
