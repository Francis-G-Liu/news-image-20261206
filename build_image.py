#!/usr/bin/env python3
"""Render the 6 December 2026 front page (local build helper).

Draws a dense broadsheet sheet: masthead, three lead panels, a
day-in-numbers strip, continent chips, then a 4x12 card grid.
Every text block is wrapped by measured width and asserted to fit
its box, so an overflowing headline fails the build instead of
shipping a garbled sheet. Output is deterministic: fixed fonts,
fixed geometry, no timestamps in the PNG.
"""

from PIL import Image, ImageDraw, ImageFont

W = H = 1024
MARGIN = 14
GUTTER = 6

PAPER = (247, 243, 234)
INK = (20, 24, 31)
MUTED = (92, 98, 108)
NAVY = (18, 36, 59)
GOLD = (201, 162, 39)
CARD = (255, 255, 255)
RULE = (214, 208, 194)

REGION_COLORS = {
    "ASIA": (179, 64, 46),
    "EUROPE": (46, 95, 163),
    "AFRICA": (176, 125, 30),
    "N. AMERICA": (30, 122, 79),
    "S. AMERICA": (122, 61, 153),
    "OCEANIA": (23, 128, 138),
}

FONT_DIRS = [
    "/usr/share/fonts/truetype/noto/",
    "/usr/share/fonts/truetype/liberation/",
    "/usr/share/fonts/truetype/dejavu/",
]


def load_font(names, size):
    for name in names:
        for folder in FONT_DIRS:
            try:
                return ImageFont.truetype(folder + name, size)
            except OSError:
                continue
    raise SystemExit(f"no font found among {names}")


def serif_black(size):
    return load_font(["NotoSerif-Black.ttf", "DejaVuSerif-Bold.ttf"], size)


def serif_bold(size):
    return load_font(["NotoSerif-Bold.ttf", "LiberationSerif-Bold.ttf"], size)


def sans_bold(size):
    return load_font(
        ["NotoSansCondensed-Bold.ttf", "LiberationSans-Bold.ttf",
         "NotoSans-Bold.ttf"], size)


def sans(size):
    return load_font(
        ["NotoSansCondensed-Regular.ttf", "LiberationSans-Regular.ttf",
         "NotoSans-Regular.ttf"], size)


def wrap(draw, text, font, max_width):
    lines, current = [], ""
    for word in text.split():
        trial = f"{current} {word}".strip()
        if draw.textlength(trial, font=font) <= max_width:
            current = trial
        else:
            if current:
                lines.append(current)
            current = word
    if current:
        lines.append(current)
    return lines


def draw_block(draw, text, font, x, y, max_width, leading, fill,
               max_lines, label):
    lines = wrap(draw, text, font, max_width)
    assert len(lines) <= max_lines, (
        f"{label}: {len(lines)} lines > {max_lines}: {text!r}")
    for line in lines:
        draw.text((x, y), line, font=font, fill=fill)
        y += leading
    return y


# ---------------------------------------------------------------- stories
# (region, kicker, headline, dek) — every item happened or was first
# reported on Sunday 6 December 2026; Saturday items carry SAT in the
# kicker, Friday market data carries FRI CLOSE.

GRID = [
    # ---- Asia (11 grid cards; F1 and Gaza are leads) ----
    ("ASIA", "RIYADH, SAUDI ARABIA",
     "Houthi drone hits Faisaliah Tower",
     "Drone struck the tower's east facade Sunday; Houthis claimed it after Saturday's threat. No injuries."),
    ("ASIA", "BEIRUT, LEBANON",
     "Airport road blocked for sixth day",
     "Hezbollah supporters shut Beirut's airport highway Sunday; 80+ soldiers and police hurt in six days of clashes."),
    ("ASIA", "JERUSALEM, ISRAEL",
     "Eisenkot tells president: government formed",
     "Told Herzog Sunday he can oust Netanyahu; Knesset confidence vote due within days."),
    ("ASIA", "STRAIT OF HORMUZ",
     "Iran: five tankers hit and ablaze",
     "IRGC says tankers on an unauthorised route were struck, tracking off. Not independently confirmed."),
    ("ASIA", "HORMUZ / CENTCOM",
     "'Incorrect targeting' forced F-16 out",
     "CENTCOM Sunday: a US jet's targeting forced Friday's ejection near Hormuz; pilot rescued, well."),
    ("ASIA", "ALEPPO, SYRIA",
     "Turkey-Syria 500MW link switched on",
     "750MW flowing now, 500MW more within two weeks; Aleppo supply to reach ~20 hours a day."),
    ("ASIA", "BALOCHISTAN, PAKISTAN",
     "Reko Diq halted; 8 hostages killed",
     "Militants killed eight hostages at the copper-gold site; Barrick halted work, AP said Sunday."),
    ("ASIA", "STOCKHOLM / BEIJING",
     "China defence revenue turns corner",
     "SIPRI Top-100: 8 Chinese firms +3.2% to $98bn in 2025; Japan, Korea rose faster."),
    ("ASIA", "JAVA SEA, INDONESIA",
     "Deep M5.6 quake under Java Sea",
     "598km deep, 198km NNE of Bangkalan, Sun 06:03 UTC; USGS said damage unlikely."),
    ("ASIA", "KUALA LUMPUR / S. INDIAN OCEAN",
     "MH370 search resumes after 12 years",
     "Ocean Infinity back at sea Sun; 'no find, no fee' ($70m if found), ~7,500 sq km."),
    ("ASIA", "SINGAPORE / HONG KONG",
     "StanChart restores digital banking",
     "Security halt hit Asia, Africa Sunday; most mobile banking restored same day."),
    # ---- Europe (9) ----
    ("EUROPE", "KYIV / ZAPORIZHZHIA, UKRAINE",
     "Russian barrage: 12 dead",
     "123 drones + 25 missiles into Saturday; Kaniv dam targeted; Zaporizhzhia wounded 29-40."),
    ("EUROPE", "VILNIUS / PARIS",
     "France, Baltics demand ceasefire",
     "Ministers Sunday: full ceasefire now, Europe at table. No Kaliningrad blockade."),
    ("EUROPE", "BRUSSELS, EU",
     "EU clash over budget, Ukraine aid",
     "2028-34 budget: Greece resists farm cuts; Austria says volume too high. Summit looms."),
    ("EUROPE", "PARIS, FRANCE",
     "Poll: Le Pen leads, Lisnard surges",
     "Toluna Harris Sun: Le Pen 31-33%, Melenchon 2nd, Lisnard 16-18%. Vote 18 April."),
    ("EUROPE", "ROME, ITALY",
     "Meloni, Le Pen mend ties in Rome",
     "First one-on-one in a decade Sunday; Le Pen addressed Atreju rally, eyes 2027 vote."),
    ("EUROPE", "FRANKFURT, ECB",
     "Moulin: ECB hike may be needed",
     "Said Sunday ECB may raise again this month; inflation still 3.7%, above 2% target."),
    ("EUROPE", "ENGLISH CHANNEL",
     "Two held after Channel deaths",
     "Girl, 11, died Fri; two men Sat. Police Sun: two held on suspicion of manslaughter."),
    ("EUROPE", "LONDON",
     "Spurs 1-1 Arsenal; Sunderland win",
     "Kudus overhead kick; Gabriel levelled. Arsenal stay 4 clear; Sunderland beat Newcastle 1-0."),
    ("EUROPE", "MADRID, SPAIN",
     "Betis beat Atletico 6-5 thriller",
     "Abde winner 90+4 after Atletico led 2-0, 5-4. Real drew 1-1, 6 behind Barca."),
    # ---- Africa (6 grid cards; Gambia is a lead) ----
    ("AFRICA", "BARKIN LADI, NIGERIA",
     "Plateau attacks: toll rises to 80",
     "Official Sunday put central Nigeria deaths at 80, weeks before 2027 elections."),
    ("AFRICA", "BARGNY, SENEGAL",
     "Bargny mourns as 28 flown home",
     "Faye met families Sat, pledged action; 224 of 395 feared dead (local, unconfirmed)."),
    ("AFRICA", "BAIDOA, SOMALIA",
     "Heavy fighting erupts in Baidoa",
     "Sunday clashes in southern city; state, local media dispute who holds ground."),
    ("AFRICA", "GOMA, DR CONGO",
     "WHO warns Ebola fight at risk",
     "WHO Sunday: escalating eastern fighting could make containing Ebola near-impossible."),
    ("AFRICA", "TUNIS, TUNISIA",
     "23 die as boat sinks off Tunis",
     "At least 23 drowned in latest Mediterranean crossing attempt, reported Sunday."),
    ("AFRICA", "BLUE NILE, SUDAN",
     "50,000 families displaced, Blue Nile",
     "Emergency Lawyers Sunday: 50,000 families displaced as fighting spreads in Blue Nile."),
    # ---- North America (10) ----
    ("N. AMERICA", "FORT HOOD, TEXAS - SAT",
     "Hasan executed, first since 1961",
     "Sat 1:17pm CST firing squad executed 2009 gunman (13 killed). First since 1961."),
    ("N. AMERICA", "WASHINGTON, DC",
     "Schumer to retire in 2028",
     "Leader, 76, told NYT Sunday he will not run again; near-50-year run ends."),
    ("N. AMERICA", "WASHINGTON, DC",
     "Lawmakers grill Lutnick on Nvidia",
     "Sunday shows: did Nvidia chips reach China despite ban? Huang claims aired."),
    ("N. AMERICA", "NEW YORK - SAT",
     "Mangione asks 25 years, not life",
     "Lawyers filed Sat seeking 25 years; he apologised, said 'not a hero'. Sentencing 18 Dec."),
    ("N. AMERICA", "SILOAM SPRINGS, ARKANSAS",
     "EF3 tornado devastates Siloam Springs",
     "Overnight: 29 treated, 200+ buildings damaged, no deaths. Emergency declared."),
    ("N. AMERICA", "US SOUTH / DENVER",
     "Storms shift east; Denver in snow",
     "Level 3/5 risk Kentucky-Alabama Sun; flash floods. Denver 5-10in snow, +70 hits."),
    ("N. AMERICA", "NEW YORK - FRI CLOSE",
     "S&P 500 falls 1.47% Friday",
     "Friday close stated Sunday: 7,297.07, down 1.47% on day, flat on week."),
    ("N. AMERICA", "NFL WEEK 13",
     "Patriots edge Bills; Broncos rout",
     "Patriots 26-24 Bills; Denver 41-10 Miami; 49ers 33-23 Giants; Cardinals 20-18 Eagles."),
    ("N. AMERICA", "MEXICO CITY, MEXICO",
     "Thousands march on election rules",
     "Sunday protests in capital, dozens of cities; rules favour Morena before 2027 vote."),
    ("N. AMERICA", "CARIBBEAN SEA - SAT",
     "US strike on drug boat kills two",
     "Saturday strike reported Sunday; US hit alleged drug vessel; two dead."),
    # ---- South America (6) ----
    ("S. AMERICA", "BRASILIA, BRAZIL",
     "Court backs Bolsonaro sentence cut",
     "Dino joined five others Sunday to uphold law cutting ex-president's term."),
    ("S. AMERICA", "QUITO, ECUADOR",
     "Opposition suspension extended",
     "Court: Citizen Revolution off register 15 more months; 5 Dec order reported Sun."),
    ("S. AMERICA", "CARACAS, VENEZUELA",
     "Machado convoy stoned; calm urged",
     "Acting President Rodriguez urged calm Sun after attack on opposition convoy."),
    ("S. AMERICA", "SANTIAGO, CHILE",
     "Kast approval falls to 22%",
     "Criteria poll 6 Dec; 74% doubt radical change; minister forced out."),
    ("S. AMERICA", "ECUADOR",
     "Landslide kills five children",
     "Five children died in landslide reported Sunday; Manabi flooding hit coast."),
    ("S. AMERICA", "ESMERALDAS, ECUADOR",
     "El Nino floods: shelters open",
     "Weekend deluge: 1 dead, 3 missing; 119 floods logged since Aug alert; 144,000 affected."),
    # ---- Oceania (6) ----
    ("OCEANIA", "SYDNEY, AUSTRALIA",
     "Thousands mark Bondi anniversary",
     "'We Are One' vigil Sun; ~15,000 expected. Albanese attended; 15 killed Dec 2025."),
    ("OCEANIA", "NAROOMA, AUSTRALIA",
     "Surfer killed in shark attack",
     "Surfer in 20s died Sun at Handkerchief Beach; remains, board found. Beaches shut."),
    ("OCEANIA", "CANBERRA, AUSTRALIA",
     "Meta: 1.54m teen accounts cut",
     "Sunday tally: 1,536,000 under-16 accounts barred in ban's first year; watchdog still probing."),
    ("OCEANIA", "WHEATBELT, WESTERN AUSTRALIA",
     "Bushfire emergency in wheatbelt",
     "Emergency warning issued Sunday as fire threatened farmland east of Perth."),
    ("OCEANIA", "OLYMPIC DAM, AUSTRALIA",
     "Olympic Dam hits 114F Sunday",
     "114F (45.6C) Sunday, planet's hottest; Siberia's Kerbo logged -58F same day."),
    ("OCEANIA", "PACIFIC OCEAN",
     "El Nino to persist into 2027",
     "Reuters Sunday: strong El Nino runs into 2027; drought, flood risks Pacific-wide."),
]

assert len(GRID) == 48, f"grid holds {len(GRID)} stories, want 48"

NUMBERS = [
    ("442", "champion's points"),
    ("485-484", "Red Bull-McLaren"),
    ("80", "dead, Plateau attacks"),
    ("224", "feared dead, Bargny boat"),
    ("50,000", "families displaced, Blue Nile"),
    ("1.54m", "teen accounts cut, Meta"),
    ("15,000", "expected at Bondi vigil"),
]

REGION_COUNTS = [
    ("ASIA", 13), ("EUROPE", 9), ("AFRICA", 7),
    ("N. AMERICA", 10), ("S. AMERICA", 6), ("OCEANIA", 6),
]


# ---------------------------------------------------------------- drawing

def masthead(draw):
    draw.rectangle([0, 0, W, 50], fill=NAVY)
    draw.rectangle([0, 50, W, 53], fill=GOLD)
    date_font = serif_black(34)
    draw.text((MARGIN, 6), "SUNDAY 6 DECEMBER 2026",
              font=date_font, fill=(255, 255, 255))
    right = "51 STORIES - SIX CONTINENTS"
    rf = sans_bold(18)
    rw = draw.textlength(right, font=rf)
    draw.text((W - MARGIN - rw, 4), right, font=rf, fill=GOLD)
    sub = "happened or first reported this day"
    sf = sans(10.5)
    sw = draw.textlength(sub, font=sf)
    draw.text((W - MARGIN - sw, 28), sub, font=sf, fill=(205, 214, 228))
    y = 58
    draw.text((MARGIN, y), "THE WORLD IN ONE DAY",
              font=sans_bold(11), fill=INK)
    note = "every story below happened, or was first reported, on Sunday 6 December 2026 (any time zone)"
    draw.text((MARGIN + 150, y + 1), note, font=sans(10.5), fill=MUTED)
    return y + 17


def lead_panel(draw, x, y, w, h, region, kicker, headline, dek,
               footer, bars=None):
    color = REGION_COLORS[region]
    draw.rectangle([x, y, x + w, y + h], fill=CARD, outline=RULE)
    draw.rectangle([x, y, x + w, y + 4], fill=color)
    inner_x, inner_w = x + 9, w - 18
    cy = y + 8
    draw.text((inner_x, cy), kicker, font=sans_bold(9), fill=color)
    cy += 12
    cy = draw_block(draw, headline, serif_bold(19), inner_x, cy,
                    inner_w, 20, INK, 3, kicker)
    cy += 2
    cy = draw_block(draw, dek, sans(9.5), inner_x, cy,
                    inner_w, 10.5, (58, 64, 74), 3, kicker)
    if bars:
        cy += 2
        bar_w = inner_w - 128
        for label, frac, bar_color in bars:
            draw.rectangle([inner_x, cy + 1, inner_x + bar_w * frac,
                            cy + 8], fill=bar_color)
            draw.text((inner_x + bar_w + 6, cy - 1), label,
                      font=sans_bold(9), fill=INK)
            cy += 10.5
    fy = y + h - 17
    assert cy <= fy - 2, f"{kicker}: body overflows into footer"
    draw.line([inner_x, fy - 3, inner_x + inner_w, fy - 3], fill=RULE)
    draw.text((inner_x, fy), footer, font=sans_bold(9.5), fill=INK)


def leads(draw, y):
    h = 146
    total_w = W - 2 * MARGIN
    f1_w = int(total_w * 0.44)
    side_w = (total_w - f1_w - 2 * GUTTER) // 2
    lead_panel(
        draw, MARGIN, y, f1_w, h, "ASIA",
        "ABU DHABI, UAE - F1 FINALE - LEAD STORY",
        "Verstappen wins finale; Antonelli caps title season P3 on 442 pts",
        "Turn 9 pass on Piastri, penultimate lap: +1.672s, 1:27:36.635, 76th win. "
        "Crown locked 1 Nov in Mexico City; P3 only caps the season. Norris 5s "
        "penalty P4 to P5; Red Bull 485-484 McLaren for third, appeal notice filed.",
        "POINTS  Antonelli 442 - Verstappen 341 - Russell 294",
        bars=[("1 VERSTAPPEN", 1.0, (179, 64, 46)),
              ("2 PIASTRI +1.672", 0.82, (46, 95, 163)),
              ("3 ANTONELLI +2.315", 0.7, (23, 128, 138))])
    x2 = MARGIN + f1_w + GUTTER
    lead_panel(
        draw, x2, y, side_w, h, "ASIA",
        "GAZA CITY - CEASEFIRE STRAINED",
        "Israel kills Hamas military chief in overnight strike",
        "Nafez Sabih killed before dawn in Gaza City strike, Israel and Hamas "
        "said. Six dead incl. two boys; 8-12 wounded. Hamas confirmed "
        "Sabih's death; funerals held Sunday.",
        "TOLL  6 dead incl. 2 children - 8-12 wounded")
    x3 = x2 + side_w + GUTTER
    lead_panel(
        draw, x3, y, total_w - (x3 - MARGIN), h, "AFRICA",
        "BANJUL, THE GAMBIA - ELECTION",
        "Barrow holds off six challengers for third term",
        "Commission Sunday: Barrow re-elected, 39.3%; ex-VP Darboe 34.5%. "
        "Turnout 68.8%, final results at 100% reporting. Voters cited "
        "prices, joblessness driving crossings.",
        "RESULT  Barrow 39.3% - Darboe 34.5%")
    return y + h


def numbers_strip(draw, y):
    h = 38
    draw.rectangle([MARGIN, y, W - MARGIN, y + h], fill=NAVY)
    draw.text((MARGIN + 8, y + 2), "THE DAY IN NUMBERS",
              font=sans_bold(8.5), fill=GOLD)
    cell_w = (W - 2 * MARGIN - 16) / len(NUMBERS)
    num_font = serif_bold(18)
    cap_font = sans(7.6)
    for i, (num, cap) in enumerate(NUMBERS):
        cx = MARGIN + 8 + i * cell_w
        draw.text((cx, y + 11), num, font=num_font, fill=(255, 255, 255))
        lines = wrap(draw, cap, cap_font, cell_w - 6)
        assert len(lines) <= 1, f"number caption wraps: {cap!r}"
        draw.text((cx, y + 29), cap, font=cap_font, fill=(205, 214, 228))
    return y + h


def chips(draw, y):
    x = MARGIN
    font = sans_bold(10)
    for name, count in REGION_COUNTS:
        color = REGION_COLORS[name]
        draw.ellipse([x, y + 2, x + 9, y + 11], fill=color)
        label = f"{name} {count}"
        draw.text((x + 13, y), label, font=font, fill=INK)
        x += 13 + draw.textlength(label, font=font) + 16
    note = "cards run Asia to Oceania; colour = continent"
    nf = sans(9.5)
    draw.text((W - MARGIN - draw.textlength(note, font=nf), y + 1),
              note, font=nf, fill=MUTED)
    return y + 16


def card(draw, x, y, w, h, region, kicker, headline, dek):
    color = REGION_COLORS[region]
    draw.rectangle([x, y, x + w, y + h], fill=CARD, outline=RULE)
    draw.rectangle([x, y, x + w, y + 3], fill=color)
    ix, iw = x + 6, w - 12
    cy = y + 4
    draw.text((ix, cy), kicker, font=sans_bold(7.4), fill=color)
    cy += 8.5
    cy = draw_block(draw, headline, sans_bold(10.6), ix, cy, iw, 11.2,
                    INK, 2, kicker)
    cy += 0.5
    end = draw_block(draw, dek, sans(7.5), ix, cy, iw, 8.5,
                     (58, 64, 74), 2, kicker)
    assert end <= y + h - 1.5, f"{kicker}: dek overflows card"


def grid(draw, y, bottom):
    cols, rows = 4, 12
    total_w = W - 2 * MARGIN
    card_w = (total_w - (cols - 1) * GUTTER) / cols
    card_h = (bottom - y - (rows - 1) * GUTTER) / rows
    for i, story in enumerate(GRID):
        r, c = divmod(i, cols)
        x = MARGIN + c * (card_w + GUTTER)
        yy = y + r * (card_h + GUTTER)
        card(draw, x, yy, card_w, card_h, *story)
    return bottom


def footer(draw, y):
    draw.line([MARGIN, y, W - MARGIN, y], fill=RULE)
    text = ("Saturday events labelled SAT - US markets = Friday close - "
            "Compiled from Reuters / AP / AFP / BBC reports of 6 Dec 2026 - "
            "No story is dated before 6 Dec 2026.")
    draw.text((MARGIN, y + 4), text, font=sans(8.6), fill=MUTED)


def main():
    img = Image.new("RGB", (W, H), PAPER)
    draw = ImageDraw.Draw(img)
    y = masthead(draw)
    y = leads(draw, y + 2)
    y = numbers_strip(draw, y + 4)
    y = chips(draw, y + 4)
    grid_bottom = H - 20
    grid(draw, y + 2, grid_bottom)
    footer(draw, grid_bottom + 3)
    img.save("entry.png", format="PNG", optimize=True)
    print("wrote entry.png")


if __name__ == "__main__":
    main()
