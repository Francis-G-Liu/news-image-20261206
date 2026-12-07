#!/usr/bin/env python3
"""Render the Sunday 6 December 2026 one-day world news sheet (1024x1024).

Local build helper only (Pillow). The submitted entrypoint is main.py,
which validates and copies entry.png with the standard library alone.
Every text block is measured with the real font and asserted to fit
its box before anything is drawn, so overflow fails the build loudly.
"""
from PIL import Image, ImageDraw, ImageFont

W = H = 1024
MARGIN = 14
INNER_W = W - 2 * MARGIN  # 996

PAPER = (247, 243, 232)
INK = (20, 33, 61)
NAVY = (15, 32, 64)
GOLD = (201, 162, 39)
WHITE = (255, 255, 255)
CARD_BG = (255, 253, 247)
RULE = (196, 188, 168)
MUTED = (92, 96, 104)

CONT = {
    "ASIA": (190, 44, 44),
    "EUROPE": (36, 92, 160),
    "AFRICA": (176, 124, 18),
    "N. AMERICA": (34, 128, 72),
    "S. AMERICA": (122, 64, 160),
    "OCEANIA": (16, 138, 138),
}

FD = "/usr/share/fonts/truetype/dejavu/"
F_SERIF_B = FD + "DejaVuSerif-Bold.ttf"
F_SANS = FD + "DejaVuSans.ttf"
F_SANS_B = FD + "DejaVuSans-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def text_w(draw, s, fnt):
    return draw.textlength(s, font=fnt)


def wrap(draw, s, fnt, max_w):
    """Greedy word wrap measured with the real font."""
    words = s.split()
    lines, cur = [], ""
    for w in words:
        trial = w if not cur else cur + " " + w
        if text_w(draw, trial, fnt) <= max_w:
            cur = trial
        else:
            assert cur, f"single word too wide: {w!r}"
            lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def draw_block(draw, x, y, s, fnt, fill, max_w, max_lines, lh, tag):
    lines = wrap(draw, s, fnt, max_w)
    assert len(lines) <= max_lines, (
        f"{tag}: needs {len(lines)} lines, box allows {max_lines}: {s!r}")
    for ln in lines:
        assert text_w(draw, ln, fnt) <= max_w + 0.5, f"{tag} overflow: {ln!r}"
        draw.text((x, y), ln, font=fnt, fill=fill)
        y += lh
    return y, len(lines)


# ---------------------------------------------------------------- stories
# (continent, location, headline, body) — all happened or first reported
# Sunday 6 Dec 2026; SAT = Saturday event, FRI CLOSE = Friday market close.
GRID = [
    ("ASIA", "RIYADH, SAUDI ARABIA", "Houthi drone hits Faisaliah Tower",
     "Drone hit tower's east facade Sunday; Houthis claimed it after threatening it Sat. No injuries."),
    ("ASIA", "JERUSALEM, ISRAEL", "Eisenkot: government formed",
     "Told Herzog Sunday he can oust Netanyahu; Knesset confidence vote due within days."),
    ("ASIA", "STRAIT OF HORMUZ", "Iran claims 5 tankers hit, ablaze",
     "IRGC: tankers hit on 'unauthorised route', tracking off. Not independently confirmed."),
    ("ASIA", "STRAIT OF HORMUZ / CENTCOM", "'Incorrect targeting' forced F-16 out",
     "CENTCOM Sunday: US jet's targeting forced pilot out Friday; rescued, in good condition."),
    ("ASIA", "ALEPPO, SYRIA", "Turkey-Syria 500MW link switched on",
     "250MW flowing now, 500MW within two weeks; Aleppo supply to reach ~20 hours a day."),
    ("ASIA", "BALOCHISTAN, PAKISTAN", "Reko Diq halted; 8 hostages killed",
     "Militants killed eight hostages at copper-gold site; Barrick halted work, AP said Sun."),
    ("ASIA", "STOCKHOLM / BEIJING", "China defence revenue turns corner",
     "SIPRI Top-100: 8 Chinese firms +3.2% to $98bn in 2025; Japan, Korea rose faster."),
    ("ASIA", "JAVA SEA, INDONESIA", "Deep M5.6 quake under Java Sea",
     "598km deep, 108km NNE of Bangkalan, Sun 06:03 UTC, USGS said; damage unlikely."),
    ("ASIA", "KUALA LUMPUR / S. INDIAN OCEAN", "MH370 search resumes after 12 years",
     "Ocean Infinity back at sea Sun; 'no find, no fee' ($70m if found); ~7,500 sq km."),
    ("ASIA", "SINGAPORE / HONG KONG", "StanChart restores digital banking",
     "Security halt hit Asia, Africa Sunday; most mobile banking restored same day."),
    ("EUROPE", "KYIV / ZAPORIZHZHIA, UKRAINE", "Russian barrage: 12 dead",
     "123 drones + 25 missiles into Saturday; Kaniv dam hit; Zaporizhzhia wounded 29-40."),
    ("EUROPE", "VILNIUS / PARIS", "France, Baltics demand ceasefire",
     "Ministers Sunday: full ceasefire now, Europe at table. No Kaliningrad blockade."),
    ("EUROPE", "BRUSSELS, EU", "EU clash over budget, Ukraine aid",
     "2028-34 budget: Greece resists farm cuts; Austria says volume too high. Summit looms."),
    ("EUROPE", "PARIS, FRANCE", "Poll: Le Pen leads, Lisnard surges",
     "Toluna Harris Sun: Le Pen 31-33%, Melenchon 2nd, Lisnard 16-18%. Vote 18 April."),
    ("EUROPE", "FRANKFURT, ECB", "Moulin: ECB hike may be needed",
     "Said Sunday ECB may raise again this month; inflation still 3.7%, above 2% target."),
    ("EUROPE", "ENGLISH CHANNEL", "Two held after Channel deaths",
     "Girl, 11, died Fri; two men Sat. Police Sun: two held on suspicion of manslaughter."),
    ("EUROPE", "LONDON / NEWCASTLE", "Spurs 1-1 Arsenal; Sunderland win",
     "Kudus overhead kick; Gabriel levelled. Arsenal stay 4 clear; Sunderland beat Newcastle 1-0."),
    ("EUROPE", "MADRID, SPAIN", "Betis beat Atletico 6-5 thriller",
     "Abde winner 90+4' after Atletico led 2-0, 5-4. Real drew 1-1, 8 behind Barca."),
    ("AFRICA", "BARKIN LADI, NIGERIA", "Plateau attacks: toll rises to 80",
     "Official Sunday put central Nigeria deaths at 80, weeks before 2027 elections."),
    ("AFRICA", "BARGNY, SENEGAL", "Bargny mourns as 28 flown home",
     "Faye met families Sat, pledged action; 224 of 395 feared dead (local, unconfirmed)."),
    ("AFRICA", "BAIDOA, SOMALIA", "Heavy fighting erupts in Baidoa",
     "Sunday clashes in southern city; state, local media dispute who holds ground."),
    ("AFRICA", "GOMA, DR CONGO", "WHO warns Ebola fight at risk",
     "WHO Sunday: escalating eastern fighting could make containing Ebola near-impossible."),
    ("AFRICA", "TUNIS, TUNISIA", "23 die as boat sinks off Tunis",
     "At least 23 drowned in latest Mediterranean crossing attempt, reported Sunday."),
    ("AFRICA", "BLUE NILE, SUDAN", "50,000 families displaced, Blue Nile",
     "Emergency Lawyers Sunday: 50,000 families displaced as fighting spreads in Blue Nile."),
    ("N. AMERICA", "FORT HOOD, TEXAS - SAT", "Hasan executed, first since 1961",
     "Sat 1:17pm CST: firing squad executed 2009 gunman (13 killed). First since 1961."),
    ("N. AMERICA", "WASHINGTON, DC", "Schumer to retire in 2028",
     "Leader, 76, told NYT Sunday he will not run again; near-50-year run ends."),
    ("N. AMERICA", "WASHINGTON, DC", "Lawmakers grill Lutnick on Nvidia",
     "Sunday shows: did Nvidia chips reach China despite bans? Huang claims aired."),
    ("N. AMERICA", "SILOAM SPRINGS, ARKANSAS", "EF3 tornado devastates Siloam Springs",
     "Overnight: 39 treated, 200+ buildings damaged, no deaths. Emergency declared."),
    ("N. AMERICA", "US SOUTH / DENVER", "Storms shift east; Denver in snow",
     "Level 3/5 risk Kentucky-Alabama Sun; flash floods. Denver 5-10in snow, I-70 hit."),
    ("N. AMERICA", "NEW YORK - FRI CLOSE", "S&P 500 falls 1.47% Friday",
     "Friday close stated Sunday: 7,297.07, down 1.47% on day, flat on week."),
    ("N. AMERICA", "NFL WEEK 13", "Patriots edge Bills; Broncos rout",
     "Patriots 26-24 Bills; Denver 41-10 Miami; 49ers 33-23 Giants; Cardinals 20-18 Eagles."),
    ("N. AMERICA", "MEXICO CITY, MEXICO", "Thousands march on election rules",
     "Sunday protests in capital, dozens of cities; rules favour Morena before 2027 vote."),
    ("N. AMERICA", "CARIBBEAN SEA - SAT", "US strike on drug boat kills two",
     "Saturday strike reported Sunday: US hit alleged drug vessel; two dead."),
    ("S. AMERICA", "BRASILIA, BRAZIL", "Court backs Bolsonaro sentence cut",
     "Dino joined five others Sunday to uphold law cutting ex-president's term."),
    ("S. AMERICA", "QUITO, ECUADOR", "Opposition suspension extended",
     "Court: Citizen Revolution off register 15 more months; 5 Dec order reported Sun."),
    ("S. AMERICA", "CARACAS, VENEZUELA", "Machado convoy stoned; calm urged",
     "Acting President Rodriguez urged calm Sun after attack on opposition convoy."),
    ("S. AMERICA", "SANTIAGO, CHILE", "Kast approval falls to 22%",
     "Criteria poll 6 Dec: 74% doubt radical change; minister forced out."),
    ("S. AMERICA", "ECUADOR", "Landslide kills five children",
     "Five children died in landslide reported Sunday; Manabi flooding hit coast."),
    ("OCEANIA", "SYDNEY, AUSTRALIA", "Thousands mark Bondi anniversary",
     "'We Are One' vigil Sun; ~15,000 expected. Albanese attended; 15 killed Dec 2025."),
    ("OCEANIA", "NAROOMA, AUSTRALIA", "Surfer killed in shark attack",
     "Surfer in 20s died Sun at Handkerchief Beach; remains, board found. Beaches shut."),
    ("OCEANIA", "WHEATBELT, WESTERN AUSTRALIA", "Bushfire emergency in wheatbelt",
     "Emergency warning issued Sunday as fire threatened farmland east of Perth."),
    ("OCEANIA", "OLYMPIC DAM, AUSTRALIA", "Olympic Dam hits 114F Sunday",
     "114F (45.6C) Sunday, planet's hottest; Siberia's Kerbo logged -58F same day."),
    ("OCEANIA", "PACIFIC OCEAN", "El Nino to persist into 2027",
     "Reuters Sunday: strong El Nino runs into 2027; drought, flood risks Pacific-wide."),
]

assert len(GRID) == 43, len(GRID)
_counts = {}
for _c, *_ in GRID:
    _counts[_c] = _counts.get(_c, 0) + 1
# leads add Asia x2 (F1, Gaza) and Africa x1 (Gambia)
assert _counts == {"ASIA": 10, "EUROPE": 8, "AFRICA": 6, "N. AMERICA": 9,
                   "S. AMERICA": 5, "OCEANIA": 5}, _counts

NUMBERS = [
    ("442", "champion's points"),
    ("485-484", "Red Bull-McLaren"),
    ("80", "dead, Plateau attacks"),
    ("224", "feared dead, Bargny boat"),
    ("50,000", "families displaced, Blue Nile"),
    ("15,000", "expected at Bondi vigil"),
]

# coarse dot-map blobs: (continent, [(col,row),...]) on a 46x10 grid
MAP_DOTS = {
    "N. AMERICA": [(2, 1), (3, 1), (4, 1), (5, 1), (2, 2), (3, 2), (4, 2), (5, 2), (6, 2), (3, 3), (4, 3), (5, 3), (4, 4)],
    "S. AMERICA": [(6, 5), (7, 5), (6, 6), (7, 6), (7, 7), (7, 8), (6, 8)],
    "EUROPE": [(20, 1), (21, 1), (22, 1), (20, 2), (21, 2), (22, 2), (21, 3)],
    "AFRICA": [(20, 4), (21, 4), (22, 4), (20, 5), (21, 5), (22, 5), (21, 6), (21, 7), (22, 6)],
    "ASIA": [(26, 1), (28, 1), (30, 1), (32, 1), (34, 1), (27, 2), (29, 2), (31, 2), (33, 2), (35, 2), (28, 3), (30, 3), (32, 3), (29, 4), (31, 4), (33, 5)],
    "OCEANIA": [(38, 6), (39, 6), (40, 6), (38, 7), (39, 7), (42, 8)],
}


def lead_panel(draw, x, y, w, h, cont, kicker, headline, body, footer,
               head_size, podium=False):
    col = CONT[cont]
    draw.rectangle([x, y, x + w - 1, y + h - 1], fill=CARD_BG, outline=RULE, width=1)
    draw.rectangle([x, y, x + w - 1, y + 5], fill=col)
    pad = 9
    iw = w - 2 * pad
    cy = y + 11
    kf = font(F_SANS_B, 9)
    assert text_w(draw, kicker, kf) <= iw, f"kicker overflow {kicker!r}"
    draw.text((x + pad, cy), kicker, font=kf, fill=col)
    cy += 13
    hf = font(F_SERIF_B, head_size)
    cy, _ = draw_block(draw, x + pad, cy, headline, hf, INK, iw, 3,
                       head_size + 3, f"lead head {headline[:20]}")
    cy += 2
    bf = font(F_SANS, 10)
    body_max = 4 if not podium else 3
    body_lh = 12 if podium else 13
    cy, _ = draw_block(draw, x + pad, cy, body, bf, (40, 44, 54), iw,
                       body_max, body_lh, f"lead body {headline[:20]}")
    foot_h = 18
    if podium:
        cy += 2
        rows = [("1  VERSTAPPEN", 1.00, (190, 44, 44)),
                ("2  PIASTRI  +1.672", 0.82, (90, 110, 140)),
                ("3  ANTONELLI  +2.315", 0.66, (36, 92, 160))]
        bar_max = iw - 150
        lf = font(F_SANS_B, 9)
        for label, frac, bc in rows:
            assert cy + 10 <= y + h - foot_h - 2, "podium bars hit footer"
            draw.rectangle([x + pad, cy, x + pad + int(bar_max * frac), cy + 8], fill=bc)
            draw.text((x + pad + bar_max + 6, cy - 1), label, font=lf, fill=INK)
            cy += 11
    fy = y + h - foot_h
    draw.rectangle([x, fy, x + w - 1, y + h - 1], fill=(238, 232, 214))
    draw.line([x, fy, x + w - 1, fy], fill=RULE, width=1)
    ff = font(F_SANS_B, 9)
    assert text_w(draw, footer, ff) <= iw, f"lead footer overflow {footer!r}"
    draw.text((x + pad, fy + 4), footer, font=ff, fill=INK)
    assert cy <= fy - 1, f"lead content hits footer: {headline[:24]}"


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # masthead
    d.rectangle([0, 0, W - 1, 54], fill=NAVY)
    d.rectangle([0, 54, W - 1, 57], fill=GOLD)
    tf = font(F_SERIF_B, 33)
    title = "SUNDAY 6 DECEMBER 2026"
    assert text_w(d, title, tf) <= 620
    d.text((MARGIN, 9), title, font=tf, fill=WHITE)
    rf = font(F_SANS_B, 16)
    rt = "46 STORIES - SIX CONTINENTS"
    d.text((W - MARGIN - text_w(d, rt, rf), 8), rt, font=rf, fill=(240, 214, 130))
    sf = font(F_SANS, 10)
    st = "happened or first reported this day"
    d.text((W - MARGIN - text_w(d, st, sf), 30), st, font=sf, fill=(190, 200, 220))

    # standfirst
    y = 62
    d.text((MARGIN, y), "THE WORLD IN ONE DAY", font=font(F_SANS_B, 10), fill=INK)
    s2 = "every story below happened, or was first reported, on Sunday 6 December 2026 (any time zone)"
    d.text((MARGIN + 158, y), s2, font=font(F_SANS, 10), fill=(60, 64, 74))
    assert MARGIN + 158 + text_w(d, s2, font(F_SANS, 10)) <= W - MARGIN

    # leads
    ly, lh_ = 80, 166
    lead_panel(
        d, MARGIN, ly, 470, lh_, "ASIA",
        "ABU DHABI, UAE - F1 FINALE - LEAD STORY",
        "Verstappen wins finale; Antonelli caps title season P3 on 442 pts",
        "Turn 9 pass on Piastri, penultimate lap: +1.672s, 1:27:36.635, 76th win. "
        "Crown locked 1 Nov in Mexico City; P3 only caps the season. Norris 5s "
        "penalty P4 to P5; Red Bull 485-484 McLaren, appeal notice filed.",
        "POINTS  Antonelli 442  -  Verstappen 341  -  Russell 294",
        21, podium=True)
    lead_panel(
        d, MARGIN + 475, ly, 268, lh_, "ASIA",
        "GAZA CITY - CEASEFIRE STRAINED",
        "Israel kills Hamas military chief in overnight strike",
        "Nafez Sabih killed before dawn in Gaza City strike, Israel and Hamas "
        "said. Six dead incl. two boys; 8-12 wounded. Funerals held Sunday.",
        "TOLL  6 dead incl. 2 children  -  8-12 wounded",
        17)
    lead_panel(
        d, MARGIN + 748, ly, 248, lh_, "AFRICA",
        "BANJUL, THE GAMBIA - ELECTION",
        "Barrow holds off six challengers for third term",
        "Commission Sunday: Barrow re-elected, 39.3%; ex-VP Darboe 34.5%. "
        "Turnout 68.8%. Voters cited prices, joblessness driving crossings.",
        "RESULT  Barrow 39.3%  -  Darboe 34.5%",
        17)

    # numbers strip
    ny, nh = 250, 48
    d.rectangle([MARGIN, ny, W - MARGIN - 1, ny + nh - 1], fill=NAVY)
    d.text((MARGIN + 8, ny + 4), "THE DAY IN NUMBERS", font=font(F_SANS_B, 8),
           fill=(240, 214, 130))
    cell_w = INNER_W // 6
    for i, (num, lab) in enumerate(NUMBERS):
        cx = MARGIN + i * cell_w + 8
        nf = font(F_SANS_B, 24)
        assert text_w(d, num, nf) <= cell_w - 12, f"number overflow {num}"
        d.text((cx, ny + 14), num, font=nf, fill=WHITE)
        lf = font(F_SANS, 8)
        assert text_w(d, lab, lf) <= cell_w - 10, f"number label overflow {lab}"
        d.text((cx, ny + 39), lab, font=lf, fill=(190, 200, 220))
        if i:
            d.line([MARGIN + i * cell_w, ny + 8, MARGIN + i * cell_w, ny + nh - 8],
                   fill=(70, 88, 120), width=1)

    # continent chips + dot map
    cy = 306
    chips = [("ASIA", 12), ("EUROPE", 8), ("AFRICA", 7), ("N. AMERICA", 9),
             ("S. AMERICA", 5), ("OCEANIA", 5)]
    cx = MARGIN
    cf = font(F_SANS_B, 11)
    for name, n in chips:
        d.ellipse([cx, cy + 3, cx + 9, cy + 12], fill=CONT[name])
        label = f"{name} {n}"
        d.text((cx + 13, cy), label, font=cf, fill=INK)
        cx += 13 + int(text_w(d, label, cf)) + 16
    map_x, map_y, cell = 700, 302, 6
    for name, pts in MAP_DOTS.items():
        for (gx, gy) in pts:
            px, py = map_x + gx * cell, map_y + gy * 3
            d.ellipse([px, py, px + 5, py + 5], fill=CONT[name])
    note = "(dots = regions covered)"
    d.text((cx + 2, cy + 2), note, font=font(F_SANS, 8), fill=MUTED)

    # card grid: 4 x 11 (43 stories + legend)
    gy0, gy1 = 336, 1004
    cols, rows, gap = 4, 11, 5
    col_w = (INNER_W - (cols - 1) * gap) // cols
    row_h = (gy1 - gy0 - (rows - 1) * 4) // rows
    loc_f = font(F_SANS_B, 8)
    head_f = font(F_SANS_B, 11)
    body_f = font(F_SANS, 8)
    cells = list(GRID) + [None]  # legend last
    assert len(cells) == 44
    for idx, cell in enumerate(cells):
        r, c = divmod(idx, cols)
        x = MARGIN + c * (col_w + gap)
        y = gy0 + r * (row_h + 4)
        if cell is None:
            d.rectangle([x, y, x + col_w - 1, y + row_h - 1], fill=NAVY)
            d.text((x + 7, y + 4), "HOW TO READ THIS PAGE",
                   font=font(F_SANS_B, 9), fill=(240, 214, 130))
            draw_block(d, x + 7, y + 16,
                       "Top: the day's three biggest stories. Cards run Asia to "
                       "Oceania; colour = continent. SAT = Saturday event first "
                       "reported Sunday. FRI CLOSE = Friday market close, stated Sunday.",
                       font(F_SANS, 8), WHITE, col_w - 14, 4, 9, "legend")
            continue
        cont, loc, head, body = cell
        col = CONT[cont]
        d.rectangle([x, y, x + col_w - 1, y + row_h - 1], fill=CARD_BG,
                    outline=RULE, width=1)
        d.rectangle([x, y, x + col_w - 1, y + 3], fill=col)
        pad = 7
        iw = col_w - 2 * pad
        yy = y + 5
        assert text_w(d, loc, loc_f) <= iw, f"loc overflow {loc!r}"
        d.text((x + pad, yy), loc, font=loc_f, fill=col)
        yy += 10
        yy, hlines = draw_block(d, x + pad, yy, head, head_f, INK, iw, 2, 12,
                                f"head {head[:24]}")
        max_body = 3 if hlines == 1 else 2
        yy, _ = draw_block(d, x + pad, yy, body, body_f, (52, 56, 66), iw,
                           max_body, 9, f"body {head[:24]}")
        assert yy <= y + row_h, f"card overflow {head[:24]}: {yy} > {y + row_h}"

    # footer
    fy = 1007
    foot = ("Saturday events labelled SAT - US markets = Friday close - Compiled from "
            "Reuters / AP / AFP / BBC reports of 6 Dec 2026 - No story is dated before 6 Dec 2026.")
    ff = font(F_SANS, 8)
    assert text_w(d, foot, ff) <= INNER_W, "footer overflow"
    d.text((MARGIN, fy), foot, font=ff, fill=MUTED)

    img.save("entry.png", format="PNG")
    print("wrote entry.png")


if __name__ == "__main__":
    main()
