#!/usr/bin/env python3
"""Build entry.png for news-image-20261206 (Sunday 6 December 2026).

Local builder only (uses Pillow). The submitted program is main.py, which
ships the finished entry.png to /output using the standard library alone,
as the kit allows ("a repository holding the image and a one-line program
that copies it"). Run:  python3 build_image.py
"""
from PIL import Image, ImageDraw, ImageFont

W = H = 1024
FB = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
FR = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"

INK = (18, 22, 30)
PAPER = (250, 248, 243)
MUT = (92, 99, 110)
LINE = (214, 209, 198)

CONT = {
    "ASIA": (176, 42, 34),
    "EUROPE": (33, 102, 168),
    "AFRICA": (154, 116, 10),
    "N. AMERICA": (24, 122, 66),
    "S. AMERICA": (116, 55, 150),
    "OCEANIA": (16, 128, 114),
}

# (continent, place, headline, detail) -- all happened or first reported Sun 6 Dec 2026
LEAD = [
    ("ASIA", "ABU DHABI, UAE — F1 FINALE",
     "Verstappen wins finale; Antonelli caps title season P3 on 442 pts",
     "Pass on Piastri at Turn 9, penultimate lap; +1.672s, 1:27:36.635, 6th Abu Dhabi win. "
     "Antonelli's crown was locked 1 Nov in Mexico City: youngest champion, first Italian since Ascari (1953), "
     "10 wins, 18th podium. Norris 5s penalty P4 to P5 lifts Russell P4; Red Bull 485-484 McLaren, appeal notice filed."),
    ("ASIA", "GAZA CITY — CEASEFIRE STRAINED",
     "Israel kills Hamas military chief in overnight strike",
     "Nafez Sabih, head of al-Qassam Brigades, killed before dawn in a Gaza City apartment strike, Israel and Hamas said. "
     "Shifa Hospital: 6 dead incl. 2 children, 8 wounded. The Oct 2025 ceasefire holds on paper; Gaza toll now over 74,800."),
    ("AFRICA", "BANJUL, THE GAMBIA — ELECTION",
     "Barrow holds off six challengers for third term",
     "Election commission Sunday: President Adama Barrow re-elected with about 39% of the vote; "
     "ex-VP Ousainou Darboe took over 34%. Voters cited prices and joblessness driving sea crossings to Europe."),
]

GRID = [
    # ASIA x9
    ("ASIA", "ALEPPO, SYRIA", "Turkey-Syria 500MW power link switched on",
     "250MW flowing now, full 500MW within two weeks; Aleppo supply to reach about 20 hours a day."),
    ("ASIA", "DOHA, QATAR", "Doha Forum: Syria ready for Israel security deal",
     "Sharaa awaits Israel's next government; Iran's Araghchi met Saudi FM; Turkey's Fidan accused Israel of genocide, which Israel rejects."),
    ("ASIA", "JERUSALEM, ISRAEL", "Eisenkot races Sunday-night coalition deadline",
     "Six Bennett lawmakers join Yashar: 27 seats, joint-largest. Netanyahu stays caretaker until a government is sworn in."),
    ("ASIA", "STRAIT OF HORMUZ", "Iran claims 5 tankers hit and ablaze",
     "IRGC Navy says explosions struck tankers on an 'unauthorized' route with tracking off. Claim reported Sun; no independent confirmation."),
    ("ASIA", "STOCKHOLM / BEIJING", "China defence revenue turns corner: SIPRI",
     "Top-100 ranking: 8 Chinese firms +3.2% to $98bn in 2025 after corruption purges; Japan and Korea rose faster."),
    ("ASIA", "JAVA SEA, INDONESIA", "Deep M5.6 quake under Java Sea",
     "589km down, 108km NNE of Bangkalan, Sun 06:03 UTC. USGS green alert: little damage expected."),
    ("ASIA", "BALOCHISTAN, PAKISTAN", "Barrick suspends Reko Diq after 8 hostages killed",
     "Militants killed eight hostages at the copper-gold project; Barrick halted work, AP reported Sunday."),
    ("ASIA", "KUALA LUMPUR / S. INDIAN OCEAN", "MH370 search resumes after 12 years",
     "Ocean Infinity back at sea Sun under 'no find, no fee' ($70m if found); about 7,500 sq km of new seabed to scan."),
    ("ASIA", "SINGAPORE / HONG KONG", "StanChart pauses, then restores digital banking",
     "Sunday security upgrade halted online/mobile banking in HK, India, Pakistan, Singapore, Kenya, Nigeria, Botswana; most restored same day."),
    # EUROPE x8
    ("EUROPE", "KYIV, UKRAINE", "Russian ballistic attack kills two in Kyiv",
     "AP reported Sunday. Overnight into Saturday Russia fired 123 drones and 25 cruise missiles; Kaniv dam damaged."),
    ("EUROPE", "VILNIUS / PARIS", "France and Baltics demand unconditional ceasefire",
     "Barrot with Estonian, Latvian, Lithuanian ministers Sunday: full ceasefire now, Europe at the table, Ukraine's NATO path backed."),
    ("EUROPE", "BRUSSELS, EU", "EU leaders clash over budget and Ukraine aid",
     "2028-34 budget fight: Greece refuses more cohesion/farm cuts; Austria calls total volume too high. Dec summit looms."),
    ("EUROPE", "PARIS, FRANCE", "Poll: Le Pen leads, Lisnard surges",
     "Toluna Harris Sun: Le Pen 31-33%, Melenchon second, Cannes mayor Lisnard up to 16-18%. Round one 18 April."),
    ("EUROPE", "FRANKFURT, ECB", "ECB's Moulin: another hike may be needed",
     "Policymaker said Sunday the ECB may need to raise rates again this month as inflation pressures persist."),
    ("EUROPE", "LONDON / NEWCASTLE", "Derby day: Spurs 1-1 Arsenal; Sunderland stun Toon",
     "Kudus overhead kick 37', Gabriel header 74'; Arsenal stay 4 pts clear. Hume penalty gives Sunderland 1-0 at St James' Park."),
    ("EUROPE", "MADRID, SPAIN", "Betis win 11-goal thriller 6-5 at Atletico",
     "Abde winner 90+9' after Atletico led 2-0 and 5-4. Real Madrid drew 1-1 at Athletic, now 8 pts behind Barcelona."),
    ("EUROPE", "GELSENKIRCHEN, GERMANY", "Dortmund win Ruhr derby 1-0 at Schalke",
     "Guirassy 19' settles first meeting in 3+ years amid fan clashes; Dortmund stay a point ahead of Bayern."),
    # AFRICA x5
    ("AFRICA", "BAIDOA, SOMALIA", "Heavy fighting erupts in Baidoa",
     "Sunday clashes in the southern city; state media and local outlets gave conflicting accounts of who holds ground."),
    ("AFRICA", "BARKIN LADI, NIGERIA", "Plateau attacks: toll rises to 80",
     "Local official Sunday put deaths from attacks in central Nigeria at 80, weeks before 2027 elections."),
    ("AFRICA", "GOMA, DR CONGO", "WHO: violence may make Ebola fight impossible",
     "WHO warned Sunday that escalating fighting in the east could make containing the Ebola outbreak nearly impossible."),
    ("AFRICA", "TUNIS, TUNISIA", "23 migrants die as boat sinks off Tunisia",
     "At least 23 people drowned in the latest Mediterranean crossing attempt, reported Sunday."),
    ("AFRICA", "BLUE NILE, SUDAN", "50,000 families displaced in Blue Nile",
     "Emergency Lawyers reported Sunday as Sudan's war grinds on; UAE quit the mediation quartet on 2 Dec."),
    # N. AMERICA x8
    ("N. AMERICA", "WASHINGTON, DC", "Lawmakers grill Lutnick over Nvidia oversight",
     "Bipartisan Sunday shows: did Nvidia chips reach China despite bans? Scandal centres on CEO Huang affair claims."),
    ("N. AMERICA", "WASHINGTON, DC", "NSA weighs curbs on AI cryptography work",
     "Agency may require first look at AI code-breaking findings, two sources said Sunday."),
    ("N. AMERICA", "SILOAM SPRINGS, ARKANSAS", "EF3 tornado devastates Siloam Springs",
     "Overnight twister: 36 treated, 200+ buildings damaged, no deaths reported. Governor declared emergency."),
    ("N. AMERICA", "US SOUTH / TENNESSEE VALLEY", "Severe storms shift east; 29m at risk",
     "Level 3 of 5 risk Kentucky to Mississippi/Alabama Sunday; life-threatening flash flooding warned in Tennessee."),
    ("N. AMERICA", "DENVER, COLORADO", "Winter storm dumps 5-10in snow on Denver",
     "Same system: south/east metro hardest hit, Interstate 70 travel trouble Sunday."),
    ("N. AMERICA", "NFL — WEEK 13 SUNDAY", "Patriots edge Bills 26-24; Broncos rout Dolphins",
     "Denver 41-10 Miami; 49ers 33-23 Giants behind Purdy's 4 TDs; Cardinals 39-38 Eagles in a shootout."),
    ("N. AMERICA", "MEXICO CITY, MEXICO", "Thousands march against election rules",
     "Sunday protests in capital and dozens of cities say rules favour ruling Morena ahead of 2027 elections."),
    ("N. AMERICA", "CARIBBEAN SEA", "US strike on drug boat kills two",
     "Saturday strike first reported Sunday: US military hit an alleged drug-trafficking vessel, two dead."),
    # S. AMERICA x5
    ("S. AMERICA", "BRASILIA, BRAZIL", "Top court majority backs Bolsonaro sentence cut",
     "Justice Dino joined five others Sunday to uphold law paving way to reduce ex-president's coup-plot term."),
    ("S. AMERICA", "QUITO, ECUADOR", "Court extends opposition suspension 15 months",
     "Citizen Revolution kept off register under money-laundering probe; 5 Dec order, reported Sun; 24-month cap."),
    ("S. AMERICA", "CARACAS, VENEZUELA", "Machado convoy stoned; Rodriguez urges calm",
     "Acting President Delcy Rodriguez called Sunday for an end to political violence after attack on opposition leader's convoy."),
    ("S. AMERICA", "SANTIAGO, CHILE", "Kast approval falls to 22% in poll",
     "Criteria poll 6 Dec: 74% doubt President Kast can deliver radical change; housing minister forced out."),
    ("S. AMERICA", "ECUADOR", "Landslide kills five children",
     "Five children died in a landslide reported Sunday, as deadly Manabi flooding also hit the coast."),
    # OCEANIA x5
    ("OCEANIA", "SYDNEY, AUSTRALIA", "15,000 remember Bondi victims at Hanukkah vigil",
     "'We Are One' Sunday: 16 dead remembered (15 on 14 Dec 2025, 16th died Nov 2026). PM Albanese attended; man arrested hours before."),
    ("OCEANIA", "WHEATBELT, WESTERN AUSTRALIA", "Bushfire emergency warning in wheatbelt",
     "Emergency warning issued Sunday as fire threatened farmland east of Perth."),
    ("OCEANIA", "OLYMPIC DAM, AUSTRALIA", "114F: Australia posts planet's hottest reading",
     "Olympic Dam hit 114F (45.6C) Sunday; Siberia's Kerbo logged -55F the same day."),
    ("OCEANIA", "SOLOMON SEA, PACIFIC", "Quakes rattle Solomon Sea",
     "Sunday roundup logged quakes near 10S 154E; day's largest worldwide was the M5.6 under the Java Sea."),
    ("OCEANIA", "PACIFIC OCEAN", "Supersized El Nino to persist into 2027",
     "Reuters reported Sunday the strong El Nino will run into 2027, with drought and flood risks across the Pacific rim."),
]


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, width):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if draw.textlength(t, font=fnt) <= width:
            cur = t
        else:
            lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def draw_block(draw, x, y, w, place, head, detail, color, head_size, body_size,
               max_head=2, max_body=4, place_size=9):
    fp = font(FB, place_size)
    fh = font(FB, head_size)
    fd = font(FR, body_size)
    draw.rectangle([x, y + 1, x + 4, y + place_size + 3], fill=color)
    draw.text((x + 8, y), place, font=fp, fill=color)
    hl = wrap(draw, head, fh, w)
    assert len(hl) <= max_head, (place, hl)
    yy = y + place_size + 3
    for ln in hl:
        draw.text((x, yy), ln, font=fh, fill=INK)
        yy += head_size + 1.5
    dl = wrap(draw, detail, fd, w)
    assert len(dl) <= max_body, (place, dl)
    for ln in dl:
        draw.text((x, yy), ln, font=fd, fill=(52, 58, 68))
        yy += body_size + 1.5
    return yy


def main():
    assert len(LEAD) == 3 and len(GRID) == 40, (len(LEAD), len(GRID))
    counts = {}
    for c, *_ in LEAD + GRID:
        counts[c] = counts.get(c, 0) + 1
    assert counts == {"ASIA": 11, "EUROPE": 8, "AFRICA": 6,
                      "N. AMERICA": 8, "S. AMERICA": 5, "OCEANIA": 5}, counts

    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # header
    d.rectangle([0, 0, W, 58], fill=INK)
    d.text((14, 7), "SUNDAY 6 DECEMBER 2026", font=font(FB, 27), fill=(255, 255, 255))
    d.text((14, 38), "THE WORLD IN ONE DAY — 43 stories, six continents",
           font=font(FR, 13), fill=(196, 204, 216))
    d.text((W - 14, 12), "6 DEC 2026", font=font(FB, 20), fill=(255, 209, 102), anchor="ra")
    d.text((W - 14, 36), "happened or first reported this day",
           font=font(FR, 10), fill=(196, 204, 216), anchor="ra")

    # lead row: 3 panels
    ly, lh = 62, 172
    lw = (W - 28 - 16) / 3
    for i, (c, place, head, detail) in enumerate(LEAD):
        x = 14 + i * (lw + 8)
        d.rectangle([x, ly, x + lw, ly + lh], fill=(255, 255, 255), outline=LINE)
        d.rectangle([x, ly, x + lw, ly + 5], fill=CONT[c])
        end = draw_block(d, x + 9, ly + 10, lw - 18, place, head, detail, CONT[c],
                         head_size=14, body_size=10, max_head=3, max_body=7, place_size=9)
        stats = [
            "PODIUM  1 Verstappen  2 Piastri +1.672  3 Antonelli +2.315",
            "POINTS  Antonelli 442 · Verstappen 341 · Russell 294",
            "TOLL  6 dead, 8 wounded — Shifa Hospital, Gaza City",
            "CEASEFIRE  US-brokered, since October 2025",
            "RESULT  Barrow ~39% · Darboe 34%+ · 7 candidates",
            "TURNOUT ISSUE  prices, jobs, sea crossings to Europe",
        ]
        sy2 = ly + lh - 30
        d.line([x + 9, sy2 - 5, x + lw - 9, sy2 - 5], fill=LINE)
        d.text((x + 9, sy2), stats[2 * i], font=font(FB, 9), fill=INK)
        d.text((x + 9, sy2 + 13), stats[2 * i + 1], font=font(FR, 9), fill=MUT)
        assert end <= sy2 - 8, (place, end, sy2)

    # continent strip
    sy, sh = 240, 44
    d.rectangle([14, sy, W - 14, sy + sh], fill=(238, 235, 227), outline=LINE)
    order = ["ASIA", "EUROPE", "AFRICA", "N. AMERICA", "S. AMERICA", "OCEANIA"]
    x = 24
    for c in order:
        label = f"{c} {counts[c]}"
        f = font(FB, 12)
        tw = d.textlength(label, font=f)
        d.ellipse([x, sy + 9, x + 11, sy + 20], fill=CONT[c])
        d.text((x + 15, sy + 7), label, font=f, fill=INK)
        x += 15 + tw + 22
    d.text((24, sy + 26), "Every story below happened, or was first reported, on Sunday 6 December 2026 (any time zone).",
           font=font(FR, 10), fill=MUT)

    # grid 4 x 10
    gy, gbot = 290, 1016
    rows = 10
    rh = (gbot - gy) / rows
    cw = (W - 28 - 18) / 4
    for idx, (c, place, head, detail) in enumerate(GRID):
        r, col = divmod(idx, 4)
        x = 14 + col * (cw + 6)
        y = gy + r * rh
        d.rectangle([x, y, x + cw, y + rh - 4], fill=(255, 255, 255), outline=LINE)
        end = draw_block(d, x + 7, y + 3, cw - 14, place, head, detail, CONT[c],
                         head_size=11, body_size=9, max_head=2, max_body=3, place_size=8)
        assert end <= y + rh - 2, (place, end, y + rh)

    img.save("entry.png", format="PNG", optimize=True)
    print("counts:", counts, "total:", len(LEAD) + len(GRID))


if __name__ == "__main__":
    main()
