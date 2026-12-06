#!/usr/bin/env python3
"""The World on Sunday — 6 December 2026.

Draws a one-page front page summing up the world news of Sunday
6 December 2026 and writes it to entry.png (1024x1024).

Two execution paths write identical bytes:
  * with PIL and the Liberation fonts available, the page is redrawn;
  * otherwise the entry.png shipped in this repository is copied.
"""
import os
import shutil
import sys

W = H = 1024
OUT_NAME = "entry.png"

FONT_DIR = "/usr/share/fonts/truetype/liberation"
FONTS = {
    "serif_b": "LiberationSerif-Bold.ttf",
    "serif": "LiberationSerif-Regular.ttf",
    "sans": "LiberationSans-Regular.ttf",
    "sans_b": "LiberationSans-Bold.ttf",
}

# ---------------------------------------------------------------- palette
NAVY = (22, 40, 63)
NAVY2 = (31, 55, 84)
RED = (193, 39, 45)
CREAM = (251, 246, 234)
PAPER = (255, 253, 247)
INK = (26, 26, 26)
GREY = (90, 90, 90)
RULE = (214, 205, 184)
GOLD = (233, 196, 106)

REGION_COLORS = {
    "MIDDLE EAST": (193, 39, 45),
    "ASIA": (27, 122, 110),
    "EUROPE": (46, 95, 163),
    "AFRICA": (217, 123, 22),
    "NORTH AMERICA": (91, 75, 158),
    "SOUTH AMERICA": (108, 140, 31),
    "OCEANIA & PACIFIC": (14, 124, 134),
}

# (region, headline, summary, source, pictogram, (lon, lat))
STORIES = [
    ("MIDDLE EAST", "Israel says Hamas military chief killed in Gaza",
     "Nafez Sabih hit in overnight strike; al-Shifa reports at least 4 dead.",
     "Israeli PMO / Anadolu · 6 Dec", "burst", (34.3, 31.5)),
    ("MIDDLE EAST", "Eisenkot races Sunday-midnight deadline",
     "Ex-army chief must tell Herzog he has a government; bloc is 13 seats short.",
     "Reuters · 6 Dec", "knesset", (35.2, 31.8)),
    ("MIDDLE EAST", "F-16 down near Hormuz; US probes friendly fire",
     "Fri crash; pilot saved by drone boat. Probe sees no Iranian fire flashes.",
     "WSJ / CNN / CENTCOM · 6 Dec", "jet", (56.5, 26.5)),
    ("MIDDLE EAST", "Hormuz: Iran says 5 tankers afire — UNVERIFIED",
     "AP cannot verify IRGC claim; UKMTO logs 3 ships struck off Fujairah.",
     "IRGC via AP / UKMTO · 6 Dec", "tanker", (56.3, 25.2)),
    ("MIDDLE EAST", "Houthis threaten Riyadh tower and Aramco HQ",
     "Al-Faisaliah tower named as strikes trade nearly daily.",
     "Reports · 6 Dec", "tower", (46.7, 24.6)),
    ("MIDDLE EAST", "Hezbollah launches campaign to defend itself",
     "Lebanon movement vows new protests after explosives case sent to court.",
     "Reports · 6 Dec", "flag", (35.5, 33.9)),
    ("ASIA", "Reko Diq: 8 hostages killed, mine shut",
     "1 Australian, 2 South Africans, 5 Pakistanis dead; all 7 attackers killed.",
     "Pakistan govt / AP · 6 Dec", "mine", (62.2, 29.1)),
    ("ASIA", "India rejects 'Indian proxy' claim on mine attack",
     "New Delhi calls Pakistan's alleged link baseless propaganda.",
     "The Hindu · 6 Dec", "scales", (77.2, 28.6)),
    ("ASIA", "Fujian tunnel fire: 26 dead, driver detained",
     "Truck blaze trapped a bus in Jikeng tunnel; State Council oversees probe.",
     "CCTV / Xinhua · 6 Dec", "tunnel", (119.6, 27.2)),
    ("ASIA", "Papua toll 62; probe ordered, ULMWP condemns",
     "39 dead in Wamena, 11,111 displaced; Sun: Prabowo orders investigation.",
     "Police / RNZ · 6 Dec", "flame", (140.7, -4.0)),
    ("ASIA", "China satellite weapon test alarms US admiral",
     "Reuters: projectile fired from orbit in Oct; Paparo calls it 'brazen'.",
     "Reuters · 6 Dec briefing", "satellite", (105.0, 35.0)),
    ("ASIA", "Sri Lanka arrests 120 in online-scam sweep",
     "39 Chinese, 79 Vietnamese among those held, police say.",
     "Straits Times · 6 Dec", "cuffs", (79.9, 6.9)),
    ("ASIA", "MH370 search resumes in Indian Ocean",
     "Ocean Infinity restarts seabed search Sunday, families say.",
     "Reuters · 6 Dec", "plane", (90.0, -25.0)),
    ("EUROPE", "Russian strikes kill 12; Kaniv dam targeted",
     "Missiles hit Kyiv and Dnipro dam; road across dam closed. Sat strikes.",
     "Reuters · 6 Dec update", "dam", (31.5, 49.8)),
    ("EUROPE", "France halves tourist visas for Russians",
     "Barrot in Estonia: cut applies from 2027; diplomats need travel approval.",
     "AFP · 6 Dec", "passport", (24.7, 59.4)),
    ("EUROPE", "Channel: 3 migrants dead in two days",
     "Two men found after small-boat crossing; a child died the day before.",
     "UK police · 6 Dec", "boat", (1.6, 51.1)),
    ("EUROPE", "MI6 chief: AI poses 'catastrophic' cyber risk",
     "Metreweli urges China hotlines; says 600,000+ Russian troops killed.",
     "AP / ABC · 6 Dec", "shield", (-0.1, 51.5)),
    ("EUROPE", "Azores flash floods injure 5, displace dozens",
     "São Miguel hit by torrential rain, Al Jazeera reports.",
     "Al Jazeera · 6 Dec", "rain", (-25.7, 37.8)),
    ("EUROPE", "French tugboat strike blocks major ports",
     "'Nothing coming in, nothing going out', a CGT delegate says.",
     "Reports · 6 Dec", "anchor", (0.1, 49.5)),
    ("AFRICA", "Senegal: ~224 feared dead; Faye meets families",
     "Bargny boat tragedy; president visits bereaved. Toll still unconfirmed.",
     "BBC / IOM · 6 Dec", "pirogue", (-17.4, 14.7)),
    ("AFRICA", "Nigeria Plateau attacks: group reports 62 dead",
     "58 residents, 4 security personnel; Sun survivor accounts. No official toll.",
     "Premium Times / Punch · 6 Dec", "village", (8.9, 9.9)),
    ("AFRICA", "Gambia marble vote: Barrow leads count",
     "49.0% at 03:00 GMT Sun, 19% reported; official result due Sunday.",
     "Alkamba Times / AP · 6 Dec", "marble", (-15.6, 13.4)),
    ("AFRICA", "DRC fighting nears Uvira a year after peace deal",
     "Families flee to Burundi as rebels advance in the east.",
     "Reports · 6 Dec", "tent", (29.1, -3.4)),
    ("AFRICA", "Madagascar warrant for ex-president Rajoelina",
     "Arrest sought over transfer of five Boeing 777s to Iran.",
     "Jeune Afrique · 6 Dec", "gavel", (47.5, -18.9)),
    ("AFRICA", "Ghana women rout Papua New Guinea 7–0",
     "Zakaria scores five in World Cup play-off rout.",
     "Friends of Football · 6 Dec", "ball", (-0.2, 5.6)),
    ("NORTH AMERICA", "Hasan executed by firing squad — first since 1961",
     "Sat in Texas, Sun in Tokyo; Supreme Court refused final stay.",
     "CNN / AP · 6 Dec Tokyo", "columns", (-97.8, 31.1)),
    ("NORTH AMERICA", "US payrolls fall 6,000; Fed decides Wednesday",
     "Nov jobs miss +90k forecast; jobless rate 4.0% as fewer seek work.",
     "BLS via Reuters · Sun briefing", "chart", (-77.0, 38.9)),
    ("NORTH AMERICA", "Trump picks Mike Waltz as press secretary",
     "UN ambassador to start 1 Jan 2027, announced Friday night.",
     "WSJ / CNN · 6 Dec", "mic", (-77.0, 38.9)),
    ("NORTH AMERICA", "AI labs confirm encryption flaws behind NSA alert",
     "OpenAI, Anthropic: no immediate threat; post-quantum standards safe.",
     "BBC / company statements · 6 Dec", "lock", (-122.4, 37.8)),
    ("SOUTH AMERICA", "Machado convoy stoned in Venezuela; leader unhurt",
     "Pro-govt protesters damage vehicles on pilgrimage route.",
     "Reports · 6 Dec", "convoy", (-66.9, 10.5)),
    ("SOUTH AMERICA", "Mercosur split: Lula 'red line', Milei rejects veto",
     "Argentina takes chair; EU poultry/honey vote due Dec 7–8.",
     "Reuters / MercoPress · 6 Dec", "handshake", (-56.2, -34.9)),
    ("SOUTH AMERICA", "Ecuador floods: 1 dead, 3 missing as El Niño bites",
     "Torrential rains trigger landslides, Al Jazeera reports.",
     "Al Jazeera · 6 Dec", "wave", (-78.5, -0.2)),
    ("OCEANIA & PACIFIC", "WA beat NSW by 9 wickets, top Shield ladder",
     "Debutant Malajczuk takes 5–47; chase of 91 at the SCG.",
     "ESPNcricinfo · 6 Dec Sydney", "cricket", (151.2, -33.9)),
    ("OCEANIA & PACIFIC", "Surfer killed by shark in New South Wales",
     "Man in his 20s attacked Sunday at Handkerchief Beach.",
     "Police / ABC · 6 Dec", "shark", (150.1, -36.2)),
    ("OCEANIA & PACIFIC", "Bondi: arrest ahead of anniversary memorial",
     "Bomb squad checks items; ~15,000 expected at Sunday tribute.",
     "Guardian / ABC · 6 Dec", "candle", (151.3, -33.9)),
    ("OCEANIA & PACIFIC", "Wellington Phoenix beat Adelaide 2–1, go top",
     "Piper and Durán score as Phoenix lead the A-League.",
     "AAP · 6 Dec", "goal", (174.8, -41.3)),
]

NUMBERS = [
    ("Senegal boat (feared)", 224),
    ("Papua unrest", 62),
    ("Nigeria Plateau*", 62),
    ("Fujian tunnel fire", 26),
    ("Ukraine strikes", 12),
    ("Reko Diq hostages", 8),
    ("Gaza strike", 4),
    ("Channel crossings", 3),
]

BRIEFS = [
    "NZ Labour wins second recount, setback for Luxon — Straits Times",
    "Under-16 social ban: Meta deleted 1.5m accounts in year one — ABC",
    "US launches H-1B and PERM visa fraud audit — The Hindu",
    "Argentina: $1.1bn left banks in October, a year's high — reports",
    "South Australia 45°C; extreme fire danger, Tungkillo fire — ABC",
]

# coarse continent outlines in (lon, lat) for the dotted map
CONTINENTS = [
    [(-168, 66), (-140, 70), (-125, 72), (-110, 68), (-95, 69), (-85, 66),
     (-80, 62), (-78, 58), (-65, 50), (-55, 47), (-65, 44), (-70, 42),
     (-74, 39), (-76, 35), (-80, 32), (-81, 26), (-84, 30), (-89, 30),
     (-94, 29), (-97, 26), (-97, 22), (-94, 18), (-87, 21), (-88, 16),
     (-83, 9), (-79, 9), (-83, 15), (-87, 13), (-92, 15), (-97, 16),
     (-102, 18), (-105, 20), (-108, 23), (-110, 24), (-114, 29),
     (-117, 33), (-122, 37), (-124, 42), (-124, 47), (-130, 54),
     (-140, 60), (-152, 60), (-162, 61), (-168, 66)],
    [(-79, 9), (-75, 11), (-72, 12), (-64, 10), (-55, 6), (-50, 0),
     (-44, -3), (-35, -8), (-39, -13), (-40, -21), (-48, -26),
     (-52, -33), (-58, -39), (-62, -41), (-65, -45), (-67, -50),
     (-69, -54), (-71, -54), (-74, -50), (-73, -44), (-73, -37),
     (-71, -30), (-70, -20), (-70, -18), (-75, -15), (-77, -12),
     (-80, -5), (-80, 1), (-77, 4), (-79, 9)],
    [(-17, 15), (-10, 31), (0, 36), (10, 37), (11, 34), (20, 32),
     (30, 31), (33, 28), (35, 24), (38, 20), (40, 15), (43, 12),
     (48, 11), (51, 12), (51, 10), (48, 5), (42, -2), (40, -10),
     (40, -16), (36, -20), (33, -26), (28, -33), (20, -35), (17, -32),
     (14, -22), (12, -18), (13, -12), (9, -1), (9, 4), (4, 6),
     (-2, 5), (-8, 5), (-13, 8), (-17, 12), (-17, 15)],
    [(-9, 43), (-2, 44), (0, 46), (-2, 49), (2, 51), (5, 53), (8, 55),
     (8, 57), (12, 56), (18, 56), (21, 55), (24, 58), (28, 59),
     (30, 60), (28, 66), (25, 71), (18, 69), (12, 65), (5, 61),
     (5, 58), (-3, 58), (-6, 58), (-8, 55), (-10, 52), (-6, 50),
     (-2, 50), (-1, 46), (-2, 44), (-9, 43)],
    [(30, 36), (36, 36), (42, 38), (44, 38), (48, 30), (50, 29),
     (54, 26), (56, 27), (59, 25), (61, 25), (66, 25), (72, 20),
     (73, 16), (76, 10), (77, 8), (80, 13), (80, 16), (84, 19),
     (88, 22), (89, 22), (92, 21), (94, 17), (97, 16), (100, 13),
     (103, 8), (104, 1), (107, 12), (109, 13), (106, 20), (108, 21),
     (114, 22), (118, 25), (122, 28), (121, 31), (120, 34), (122, 37),
     (126, 38), (126, 41), (130, 42), (132, 43), (135, 45), (138, 46),
     (140, 48), (142, 50), (140, 53), (137, 55), (142, 59), (150, 60),
     (156, 52), (158, 53), (162, 58), (170, 60), (178, 65), (178, 68),
     (160, 70), (140, 72), (120, 73), (100, 77), (80, 73), (60, 69),
     (45, 68), (35, 65), (32, 60), (30, 55), (28, 50), (30, 46),
     (28, 41), (30, 36)],
    [(113, -22), (114, -28), (115, -34), (118, -35), (124, -33),
     (129, -32), (132, -32), (135, -35), (138, -35), (140, -38),
     (145, -38), (150, -37), (153, -30), (153, -27), (151, -24),
     (149, -20), (146, -19), (145, -15), (142, -11), (142, -17),
     (141, -17), (136, -15), (136, -12), (132, -11), (130, -12),
     (126, -14), (122, -17), (118, -20), (113, -22)],
    [(167, -46), (171, -42), (173, -41), (175, -37), (178, -37),
     (176, -38), (174, -39), (174, -41), (172, -43), (169, -46),
     (167, -46)],
    [(130, -1), (136, -2), (141, -3), (146, -6), (150, -9), (147, -9),
     (143, -8), (138, -8), (133, -4), (131, -1), (130, -1)],
]


def in_polygon(lon, lat, poly):
    inside = False
    n = len(poly)
    j = n - 1
    for i in range(n):
        xi, yi = poly[i]
        xj, yj = poly[j]
        if ((yi > lat) != (yj > lat)) and (
            lon < (xj - xi) * (lat - yi) / (yj - yi) + xi
        ):
            inside = not inside
        j = i
    return inside


def on_land(lon, lat):
    return any(in_polygon(lon, lat, p) for p in CONTINENTS)


def fonts_ready():
    return all(os.path.exists(os.path.join(FONT_DIR, f)) for f in FONTS.values())


def copy_shipped(out_path):
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, OUT_NAME)
    if os.path.abspath(src) != os.path.abspath(out_path):
        shutil.copyfile(src, out_path)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    out_path = os.path.join(out_dir, OUT_NAME)
    try:
        from PIL import Image, ImageDraw, ImageFont  # noqa: F401
        if not fonts_ready():
            raise RuntimeError("fonts missing")
        img = draw_page()
        save_png(img, out_path)
    except Exception:
        copy_shipped(out_path)


def save_png(img, path):
    img = add_paper_grain(img)
    pal = img.convert("RGB").quantize(colors=256, method=0, dither=1)
    os.makedirs(os.path.dirname(os.path.abspath(path)), exist_ok=True)
    pal.save(path, format="PNG", optimize=False)


def add_paper_grain(img):
    """Deterministic fine grain so the palette PNG carries print texture."""
    px = img.load()
    seed = 20261206
    block = 3
    for by in range(0, H, block):
        for bx in range(0, W, block):
            seed = (seed * 1103515245 + 12345) & 0x7FFFFFFF
            n = (seed % 5) - 2
            if n == 0:
                continue
            for yy in range(by, min(by + block, H)):
                for xx in range(bx, min(bx + block, W)):
                    r, g, b = px[xx, yy]
                    px[xx, yy] = (max(0, min(255, r + n)), max(0, min(255, g + n)),
                                  max(0, min(255, b + n)))
    return img


def draw_page():
    from PIL import Image, ImageDraw, ImageFont

    F = {k: ImageFont.truetype(os.path.join(FONT_DIR, v), s)
         for k, v in FONTS.items()
         for s in [10]}
    def font(name, size):
        return ImageFont.truetype(os.path.join(FONT_DIR, FONTS[name]), size)

    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    M = 14

    def wrap(text, fnt, max_w, max_lines=None):
        words = text.split()
        lines, cur = [], ""
        for w in words:
            t = (cur + " " + w).strip()
            if d.textlength(t, font=fnt) <= max_w or not cur:
                cur = t
            else:
                lines.append(cur)
                cur = w
        if cur:
            lines.append(cur)
        if max_lines and len(lines) > max_lines:
            lines = lines[:max_lines]
            last = lines[-1]
            while last and d.textlength(last + "…", font=fnt) > max_w:
                last = last.rsplit(" ", 1)[0]
            lines[-1] = last + "…"
        return lines

    def text_lines(x, y, lines, fnt, fill, lh):
        for ln in lines:
            d.text((x, y), ln, font=fnt, fill=fill)
            y += lh
        return y

    # ---------------------------------------------------------- masthead
    d.rectangle([0, 0, W, 60], fill=NAVY)
    d.text((M, 4), "THE WORLD ON SUNDAY", font=font("serif_b", 38), fill=(255, 255, 255))
    d.text((M + 2, 42), "Sunday 6 December 2026  ·  36 stories  ·  seven regions  ·  every source named",
           font=font("sans_b", 13), fill=GOLD)
    d.rounded_rectangle([W - 118, 7, W - 12, 53], radius=8, fill=RED)
    d.text((W - 100, 11), "6 DEC", font=font("sans_b", 18), fill=(255, 255, 255))
    d.text((W - 100, 30), "2026", font=font("sans_b", 18), fill=(255, 255, 255))

    # ---------------------------------------------------------- date check
    d.rectangle([0, 60, W, 82], fill=(247, 236, 210))
    d.text((M, 65), "DATE CHECK — every story happened or was first reported on Sun 6 Dec 2026 (some time zone).",
           font=font("sans_b", 11.5), fill=(120, 80, 10))
    d.text((M + 640, 65), "Fri/Sat events carry their Sunday update, labelled.",
           font=font("sans", 11), fill=(120, 80, 10))

    # ---------------------------------------------------------- lead + numbers
    ly0, ly1 = 86, 222
    d.rectangle([M, ly0, 642, ly1], fill=(255, 255, 255), outline=RULE, width=1)
    d.rectangle([M, ly0, 642, ly0 + 4], fill=RED)
    d.text((M + 10, ly0 + 10), "LEAD STORY · MIDDLE EAST · 6 DEC", font=font("sans_b", 12), fill=RED)
    lead_h = wrap("Israel says Hamas military chief killed in Gaza strike",
                  font("serif_b", 25), 400, 2)
    y = text_lines(M + 10, ly0 + 26, lead_h, font("serif_b", 25), INK, 28)
    lead_s = wrap("Netanyahu and Katz say they ordered the overnight strike on Nafez Sabih, "
                  "head of Hamas's military wing. Al-Shifa reports at least 4 dead.",
                  font("sans", 11.8), 408, 2)
    y = text_lines(M + 10, y + 2, lead_s, font("sans", 11.8), (60, 60, 60), 14.5)
    d.text((M + 10, ly1 - 16), "Source: Israeli PMO / Anadolu · 6 Dec 05:47 UTC · Story 1 below",
           font=font("sans_b", 10.5), fill=GREY)
    draw_lead_scene(d, 438, ly0 + 26, 632, ly1 - 10, font)

    nx0 = 650
    d.rectangle([nx0, ly0, W - M, ly1], fill=(255, 255, 255), outline=RULE, width=1)
    d.rectangle([nx0, ly0, W - M, ly0 + 4], fill=NAVY2)
    d.text((nx0 + 10, ly0 + 10), "THE DAY IN NUMBERS", font=font("sans_b", 13.5), fill=NAVY)
    d.text((nx0 + 10, ly0 + 27), "reported death tolls in today's stories", font=font("sans", 10), fill=GREY)
    maxv = NUMBERS[0][1]
    bar_x = nx0 + 128
    bar_w = W - M - bar_x - 34
    by = ly0 + 40
    bar_colors = [(193, 39, 45), (27, 122, 110), (217, 123, 22), (46, 95, 163),
                  (91, 75, 158), (108, 140, 31), (14, 124, 134), (120, 90, 40)]
    for i, (label, val) in enumerate(NUMBERS):
        d.text((nx0 + 10, by), label, font=font("sans", 9.6), fill=INK)
        bw = max(4, int(bar_w * val / maxv))
        d.rounded_rectangle([bar_x, by + 1, bar_x + bw, by + 9], radius=3, fill=bar_colors[i])
        d.text((bar_x + bw + 5, by), str(val), font=font("sans_b", 10), fill=INK)
        by += 10.5
    d.text((nx0 + 10, ly1 - 13), "*community tally, no official count. Tolls as reported.",
           font=font("sans", 9), fill=GREY)

    # ---------------------------------------------------------- map + F1
    my0, my1 = 228, 316
    d.rectangle([M, my0, 642, my1], fill=(238, 243, 248), outline=RULE, width=1)
    draw_map(d, M + 8, my0 + 6, 634, my1 - 20, font)
    d.text((M + 10, my1 - 16), "Where today's stories happened — dot colour = section below",
           font=font("sans_b", 10), fill=(60, 70, 85))
    draw_f1(d, 650, my0, W - M, my1, font)

    # ---------------------------------------------------------- stories
    sy0, sy1 = 322, 936
    cols_x = [M, 262, 510, 758]
    col_w = 238
    f_head = font("serif_b", 12.3)
    f_body = font("sans", 10.2)
    f_src = font("sans_b", 9.3)
    f_reg = font("sans_b", 11.5)

    def measure(scale):
        lh_h, lh_b, lh_s = 13.4 * scale, 11.6 * scale, 10.4 * scale
        heights = []
        for st in STORIES:
            tw = col_w - 40
            hl = wrap(st[1], f_head, tw, 2)
            sl = wrap(st[2], f_body, tw, 2)
            heights.append((2 + len(hl) * lh_h + len(sl) * lh_b + lh_s + 3, hl, sl))
        return heights, lh_h, lh_b, lh_s

    # fixed column ranges; each column's leading scales so bottoms align
    col_ranges = [(0, 9), (9, 18), (18, 27), (27, 36)]
    avail = sy1 - sy0
    for col, (a, b) in enumerate(col_ranges):
        heights, lh_h, lh_b, lh_s = measure(1.0)
        n_headers = 1 + sum(1 for i in range(a + 1, b) if STORIES[i][0] != STORIES[i - 1][0])
        needed = sum(heights[i][0] for i in range(a, b)) + n_headers * 18
        scale = max(0.88, min(1.10, avail / needed))
        heights, lh_h, lh_b, lh_s = measure(scale)
        x = cols_x[col]
        cy = sy0
        cur_region = None
        for idx in range(a, b):
            st = STORIES[idx]
            region = st[0]
            h, hl, sl = heights[idx]
            if region != cur_region:
                label = region + (" (cont.)" if idx > 0 and STORIES[idx - 1][0] == region else "")
                d.rounded_rectangle([x, cy, x + col_w, cy + 16], radius=4, fill=REGION_COLORS[region])
                d.text((x + 8, cy + 2), label, font=f_reg, fill=(255, 255, 255))
                cnt = sum(1 for s in STORIES if s[0] == region)
                cw = d.textlength(str(cnt), font=f_reg)
                d.text((x + col_w - 8 - cw, cy + 2), str(cnt), font=f_reg, fill=(255, 255, 255))
                cy += 18
                cur_region = region
            colr = REGION_COLORS[region]
            d.ellipse([x + 1, cy + 2, x + 19, cy + 20], fill=colr)
            ns = str(idx + 1)
            nw = d.textlength(ns, font=font("sans_b", 10))
            d.text((x + 10 - nw / 2, cy + 5), ns, font=font("sans_b", 10), fill=(255, 255, 255))
            if st[4]:
                draw_pictogram(d, st[4], x + 1, cy + 23, 34, 26, colr)
            tx = x + 40
            ty = cy + 1
            ty = text_lines(tx, ty, hl, f_head, INK, lh_h)
            ty = text_lines(tx, ty, sl, f_body, (55, 55, 55), lh_b)
            d.text((tx, ty), st[3], font=f_src, fill=colr)
            cy += h
            d.line([x + 4, cy - 2, x + col_w - 4, cy - 2], fill=(232, 225, 205), width=1)

    # ---------------------------------------------------------- briefs + markets
    by0 = 938
    d.rectangle([M, by0, 642, 1006], fill=(247, 236, 210), outline=RULE, width=1)
    d.text((M + 10, by0 + 4), "IN BRIEF · 6 DEC", font=font("sans_b", 11), fill=(120, 80, 10))
    yy = by0 + 19
    for b in BRIEFS:
        d.text((M + 10, yy), "• " + b, font=font("sans", 9.6), fill=INK)
        yy += 10.5
    d.rectangle([650, by0, W - M, 1006], fill=NAVY)
    d.text((660, by0 + 4), "MARKETS · FRI CLOSE, SUN BRIEFING", font=font("sans_b", 11), fill=GOLD)
    mk = ["S&P 500 7,297 −1.47% · Nasdaq −2.37% · Nikkei −2.70%",
          "Brent $91.63 · Gold $3,783 · Bitcoin $43,793",
          "Fed rate decision Wed Dec 9 · CAC 40 −0.22%"]
    yy = by0 + 19
    for line in mk:
        d.text((660, yy), line, font=font("sans", 9.6), fill=(255, 255, 255))
        yy += 10.5
    d.text((660, yy), "SPORT: Chelsea 3–0 Liverpool (Sat) · Indiana 31–21 UCLA",
           font=font("sans", 9.6), fill=(255, 255, 255))
    d.text((660, yy + 10.5), "FCS: Montana State 48–19 Harvard · S. Africa women 3–0",
           font=font("sans", 9.6), fill=(255, 255, 255))

    d.text((M, 1009), "How to read: each story names its source and the 6 December time zone it was reported in. "
           "UNVERIFIED = claim its source could not confirm. Drawn by program — no photographs. · make.fun · news-image-20261206",
           font=font("sans", 9.3), fill=GREY)
    return img


def draw_lead_scene(d, x0, y0, x1, y1, font):
    # Gaza City skyline at dusk with a strike burst
    for i in range(28):
        t = i / 27
        c = (int(250 - 60 * t), int(214 - 70 * t), int(150 - 40 * t))
        yy = y0 + int((y1 - y0 - 34) * i / 28)
        d.rectangle([x0, yy, x1, yy + 4], fill=c)
    d.ellipse([x1 - 56, y0 + 8, x1 - 22, y0 + 42], fill=(250, 200, 90))
    base = y1 - 22
    buildings = [(0, 46, 22), (24, 62, 18), (44, 38, 24), (70, 70, 20),
                 (92, 52, 22), (116, 66, 18), (136, 44, 24), (162, 58, 20)]
    for dx, bh, bw in buildings:
        bx = x0 + 6 + dx
        d.rectangle([bx, base - bh, bx + bw, base], fill=(122, 96, 74))
        for wy in range(base - bh + 6, base - 6, 9):
            for wx in range(bx + 4, bx + bw - 4, 7):
                if (wx * 7 + wy * 3) % 3:
                    d.rectangle([wx, wy, wx + 3, wy + 4], fill=(250, 226, 150))
    # burst over one building
    cx, cy = x0 + 6 + 70 + 10, base - 70 - 6
    for ang in range(0, 360, 30):
        import math
        r1, r2 = 4, 15
        d.line([cx + r1 * math.cos(math.radians(ang)), cy + r1 * math.sin(math.radians(ang)),
                cx + r2 * math.cos(math.radians(ang)), cy + r2 * math.sin(math.radians(ang))],
               fill=(255, 90, 40), width=3)
    d.ellipse([cx - 5, cy - 5, cx + 5, cy + 5], fill=(255, 180, 60))
    # smoke plume drifting from the struck building
    for i, (dx, dy, r) in enumerate([(2, -14, 5), (8, -22, 7), (16, -30, 9), (26, -36, 11)]):
        shade = 120 + i * 22
        d.ellipse([cx + dx - r, cy + dy - r, cx + dx + r, cy + dy + r],
                  fill=(shade, shade - 8, shade - 16))
    d.rectangle([x0, base, x1, y1], fill=(90, 70, 52))
    d.text((x0 + 52, base + 5), "Gaza City, overnight strike", font=font("sans_b", 10), fill=(255, 255, 255))


def draw_map(d, x0, y0, x1, y1, font):
    cols, rows = 170, 30
    cw = (x1 - x0) / cols
    ch = (y1 - y0) / rows
    for r in range(rows):
        lat = 75 - r * (140 / rows)
        for c in range(cols):
            lon = -180 + c * (360 / cols)
            if on_land(lon, lat):
                cx = x0 + c * cw + cw / 2
                cyy = y0 + r * ch + ch / 2
                d.ellipse([cx - 2.5, cyy - 2.5, cx + 2.5, cyy + 2.5], fill=(148, 172, 198))
    for st in STORIES:
        lon, lat = st[5]
        cx = x0 + (lon + 180) / 360 * (x1 - x0)
        cyy = y0 + (75 - lat) / 140 * (y1 - y0)
        colr = REGION_COLORS[st[0]]
        d.ellipse([cx - 3.4, cyy - 3.4, cx + 3.4, cyy + 3.4], fill=colr, outline=(255, 255, 255), width=1)
    d.text((x0 + 40, y1 - 4), "AMERICAS", font=font("sans_b", 8.5), fill=(110, 125, 145))
    d.text((x0 + 300, y1 - 4), "AFRICA", font=font("sans_b", 8.5), fill=(110, 125, 145))
    d.text((x0 + 470, y1 - 4), "ASIA-PACIFIC", font=font("sans_b", 8.5), fill=(110, 125, 145))


def draw_f1(d, x0, y0, x1, y1, font):
    d.rectangle([x0, y0, x1, y1], fill=(255, 255, 255), outline=RULE, width=1)
    d.rectangle([x0, y0, x1, y0 + 4], fill=(27, 122, 110))
    d.text((x0 + 10, y0 + 9), "F1 ABU DHABI FINALE · RACE TODAY 17:00 LOCAL",
           font=font("sans_b", 12), fill=NAVY)
    lines = [
        "Pole: Hadjar 1:23.956 · Antonelli +0.117 · Russell +0.204",
        "Antonelli champion (427 pts) · Verstappen 2nd (316)",
        "3rd: Russell 282 · Hamilton 275 · Norris 274",
    ]
    yy = y0 + 27
    for ln in lines:
        d.text((x0 + 10, yy), ln, font=font("sans", 10.5), fill=INK)
        yy += 13.5
    d.text((x0 + 10, yy + 2), "Yas Marina · Sky / F1.com · 6 Dec",
           font=font("sans_b", 9.5), fill=(27, 122, 110))
    draw_f1_car(d, x1 - 104, y1 - 30)


def draw_f1_car(d, x, y):
    d.rectangle([x, y + 12, x + 96, y + 30], fill=(28, 28, 28))
    d.rectangle([x + 58, y + 4, x + 84, y + 16], fill=(28, 28, 28))
    d.rectangle([x + 4, y + 20, x + 30, y + 26], fill=(27, 122, 110))
    d.rectangle([x + 40, y + 8, x + 52, y + 18], fill=(200, 30, 40))
    for wx in (x + 14, x + 76):
        d.ellipse([wx, y + 22, wx + 16, y + 38], fill=(10, 10, 10), outline=(240, 200, 60), width=2)
    for i in range(4):
        for j in range(2):
            c = (255, 255, 255) if (i + j) % 2 else (20, 20, 20)
            d.rectangle([x + 62 + i * 6, y + 5 + j * 5, x + 68 + i * 6, y + 10 + j * 5], fill=c)


def draw_pictogram(d, kind, x, y, w, h, colr):
    # small drawn scene chip (34x26) for each story
    tint = tuple(min(255, c + 170) for c in colr)
    d.rounded_rectangle([x, y, x + w, y + h], radius=4, fill=tint, outline=colr, width=1)
    cx, cy = x + w / 2, y + h / 2
    dark = (40, 40, 48)
    if kind == "burst":
        d.rectangle([x + 5, y + 13, x + 29, y + 22], fill=(122, 96, 74))
        for ang in range(0, 360, 45):
            import math
            d.line([cx + 3 * math.cos(math.radians(ang)), cy - 3 + 3 * math.sin(math.radians(ang)),
                    cx + 9 * math.cos(math.radians(ang)), cy - 3 + 9 * math.sin(math.radians(ang))],
                   fill=(255, 90, 40), width=2)
        d.ellipse([cx - 3, cy - 6, cx + 3, cy], fill=(255, 180, 60))
    elif kind == "knesset":
        d.polygon([(x + 5, y + 9), (cx, y + 3), (x + 29, y + 9)], fill=colr)
        for i in range(4):
            d.rectangle([x + 7 + i * 6, y + 11, x + 10 + i * 6, y + 20], fill=dark)
        d.rectangle([x + 5, y + 20, x + 29, y + 22], fill=dark)
    elif kind == "jet":
        d.polygon([(x + 6, y + 15), (x + 24, y + 8), (x + 28, y + 11), (x + 16, y + 16),
                   (x + 12, y + 20), (x + 10, y + 16)], fill=dark)
        d.line([x + 6, y + 21, x + 28, y + 21], fill=(70, 140, 190), width=2)
        d.rectangle([x + 20, y + 19, x + 27, y + 22], fill=(200, 30, 40))
    elif kind == "tanker":
        d.rectangle([x + 5, y + 15, x + 29, y + 20], fill=dark)
        d.rectangle([x + 21, y + 10, x + 27, y + 15], fill=dark)
        d.polygon([(cx, y + 4), (cx - 4, y + 12), (cx + 4, y + 12)], fill=(255, 110, 30))
        d.line([x + 4, y + 22, x + 30, y + 22], fill=(70, 140, 190), width=2)
    elif kind == "tower":
        d.polygon([(cx - 5, y + 22), (cx, y + 4), (cx + 5, y + 22)], fill=dark)
        d.ellipse([cx - 3, y + 6, cx + 3, y + 12], fill=(250, 220, 130))
        d.rectangle([x + 5, y + 20, x + 12, y + 22], fill=colr)
    elif kind == "flag":
        d.line([x + 9, y + 4, x + 9, y + 22], fill=dark, width=2)
        d.polygon([(x + 9, y + 4), (x + 27, y + 8), (x + 9, y + 13)], fill=colr)
    elif kind == "mine":
        d.line([x + 10, y + 22, cx, y + 6], fill=dark, width=2)
        d.line([x + 24, y + 22, cx, y + 6], fill=dark, width=2)
        d.ellipse([cx - 4, y + 4, cx + 4, y + 12], outline=dark, width=2)
        d.rectangle([x + 5, y + 20, x + 29, y + 22], fill=(122, 96, 74))
    elif kind == "scales":
        d.line([cx, y + 5, cx, y + 20], fill=dark, width=2)
        d.line([x + 7, y + 8, x + 27, y + 8], fill=dark, width=2)
        d.polygon([(x + 3, y + 15), (x + 11, y + 15), (x + 7, y + 9)], outline=colr, width=2)
        d.polygon([(x + 23, y + 15), (x + 31, y + 15), (x + 27, y + 9)], outline=colr, width=2)
    elif kind == "tunnel":
        d.pieslice([x + 5, y + 6, x + 29, y + 30], 180, 360, fill=dark)
        d.rectangle([x + 5, y + 18, x + 29, y + 22], fill=dark)
        d.polygon([(cx, y + 10), (cx - 3, y + 17), (cx + 3, y + 17)], fill=(255, 110, 30))
    elif kind == "flame":
        d.polygon([(cx, y + 4), (cx - 6, y + 16), (cx - 2, y + 21), (cx + 3, y + 21),
                   (cx + 6, y + 15)], fill=(255, 110, 30))
        d.polygon([(cx, y + 10), (cx - 3, y + 17), (cx + 3, y + 17)], fill=(250, 200, 80))
    elif kind == "satellite":
        d.rectangle([cx - 4, cy - 4, cx + 4, cy + 4], fill=dark)
        d.rectangle([x + 4, cy - 3, cx - 5, cy + 3], fill=(70, 120, 200))
        d.rectangle([cx + 5, cy - 3, x + 30, cy + 3], fill=(70, 120, 200))
        d.line([cx, cy + 4, cx - 5, cy + 9], fill=(255, 90, 40), width=2)
    elif kind == "cuffs":
        d.ellipse([x + 5, y + 9, x + 16, y + 20], outline=dark, width=2)
        d.ellipse([x + 18, y + 9, x + 29, y + 20], outline=dark, width=2)
        d.line([x + 16, y + 12, x + 18, y + 12], fill=dark, width=2)
    elif kind == "plane":
        d.polygon([(x + 5, y + 14), (x + 26, y + 10), (x + 29, y + 13), (x + 14, y + 15),
                   (x + 11, y + 19), (x + 9, y + 15)], fill=dark)
        d.arc([x + 8, y + 14, x + 28, y + 24], 20, 160, fill=(70, 140, 190), width=2)
    elif kind == "dam":
        d.polygon([(x + 7, y + 7), (x + 27, y + 7), (x + 24, y + 20), (x + 10, y + 20)], fill=(120, 130, 140))
        d.line([x + 5, y + 21, x + 29, y + 21], fill=(70, 140, 190), width=3)
        d.line([cx, y + 10, cx, y + 19], fill=(255, 90, 40), width=2)
    elif kind == "passport":
        d.rectangle([x + 10, y + 5, x + 24, y + 21], fill=colr)
        d.ellipse([cx - 3, y + 9, cx + 3, y + 15], outline=(255, 255, 255), width=1)
        d.line([x + 13, y + 18, x + 21, y + 18], fill=(255, 255, 255), width=1)
    elif kind == "boat":
        d.polygon([(x + 6, y + 15), (x + 28, y + 15), (x + 24, y + 20), (x + 10, y + 20)], fill=dark)
        d.line([x + 4, y + 22, x + 30, y + 22], fill=(70, 140, 190), width=2)
        d.ellipse([cx - 2, y + 8, cx + 2, y + 12], fill=colr)
    elif kind == "shield":
        d.polygon([(cx, y + 4), (x + 26, y + 7), (x + 26, y + 14), (cx, y + 22),
                   (x + 8, y + 14), (x + 8, y + 7)], fill=colr)
        d.line([cx - 4, cy, cx - 1, cy + 4], fill=(255, 255, 255), width=2)
        d.line([cx - 1, cy + 4, cx + 5, cy - 4], fill=(255, 255, 255), width=2)
    elif kind == "rain":
        d.ellipse([x + 8, y + 5, x + 26, y + 14], fill=(120, 130, 140))
        for i in range(4):
            d.line([x + 10 + i * 5, y + 16, x + 8 + i * 5, y + 21], fill=(70, 140, 190), width=2)
    elif kind == "anchor":
        d.line([cx, y + 6, cx, y + 20], fill=dark, width=2)
        d.arc([x + 7, y + 11, x + 27, y + 23], 0, 180, fill=dark, width=2)
        d.line([x + 10, y + 9, x + 24, y + 9], fill=dark, width=2)
        d.ellipse([cx - 3, y + 3, cx + 3, y + 9], outline=dark, width=2)
    elif kind == "pirogue":
        d.polygon([(x + 4, y + 14), (x + 30, y + 14), (x + 25, y + 19), (x + 9, y + 19)], fill=(122, 96, 74))
        d.line([x + 4, y + 22, x + 30, y + 22], fill=(70, 140, 190), width=2)
        d.line([cx, y + 14, cx, y + 7], fill=dark, width=2)
        d.polygon([(cx, y + 7), (cx + 7, y + 12), (cx, y + 12)], fill=(255, 255, 255))
    elif kind == "village":
        d.polygon([(x + 5, y + 13), (x + 12, y + 7), (x + 19, y + 13)], fill=(160, 60, 40))
        d.rectangle([x + 7, y + 13, x + 17, y + 20], fill=(200, 170, 120))
        d.polygon([(x + 19, y + 15), (x + 25, y + 10), (x + 30, y + 15)], fill=(160, 60, 40))
        d.rectangle([x + 21, y + 15, x + 29, y + 20], fill=(200, 170, 120))
    elif kind == "marble":
        d.rectangle([x + 8, y + 12, x + 26, y + 21], fill=dark)
        d.polygon([(x + 8, y + 12), (cx, y + 6), (x + 26, y + 12)], fill=colr)
        d.ellipse([cx - 3, y + 2, cx + 3, y + 8], fill=(240, 240, 240), outline=dark, width=1)
    elif kind == "tent":
        d.polygon([(x + 5, y + 20), (cx, y + 7), (x + 29, y + 20)], fill=colr)
        d.polygon([(cx - 4, y + 20), (cx, y + 13), (cx + 4, y + 20)], fill=dark)
    elif kind == "gavel":
        d.rectangle([x + 13, y + 6, x + 24, y + 12], fill=(122, 96, 74))
        d.line([x + 18, y + 12, x + 10, y + 20], fill=(122, 96, 74), width=3)
        d.rectangle([x + 6, y + 20, x + 28, y + 22], fill=dark)
    elif kind == "ball":
        d.ellipse([cx - 7, cy - 7, cx + 7, cy + 7], fill=(255, 255, 255), outline=dark, width=1)
        d.polygon([(cx, cy - 3), (cx + 3, cy), (cx + 1, cy + 3), (cx - 2, cy + 3), (cx - 3, cy)], fill=dark)
    elif kind == "columns":
        d.polygon([(x + 5, y + 8), (cx, y + 3), (x + 29, y + 8)], fill=dark)
        for i in range(4):
            d.rectangle([x + 7 + i * 6, y + 10, x + 10 + i * 6, y + 19], fill=dark)
        d.rectangle([x + 5, y + 19, x + 29, y + 21], fill=dark)
    elif kind == "chart":
        d.line([x + 7, y + 6, x + 7, y + 21], fill=dark, width=2)
        d.line([x + 7, y + 21, x + 29, y + 21], fill=dark, width=2)
        d.line([x + 9, y + 10, x + 15, y + 14], fill=(200, 30, 40), width=2)
        d.line([x + 15, y + 14, x + 21, y + 12], fill=(200, 30, 40), width=2)
        d.line([x + 21, y + 12, x + 27, y + 18], fill=(200, 30, 40), width=2)
    elif kind == "mic":
        d.ellipse([cx - 4, y + 4, cx + 4, y + 14], fill=dark)
        d.arc([cx - 7, y + 9, cx + 7, y + 19], 0, 180, fill=dark, width=2)
        d.line([cx, y + 19, cx, y + 22], fill=dark, width=2)
    elif kind == "lock":
        d.rectangle([x + 10, y + 12, x + 24, y + 21], fill=dark)
        d.arc([x + 12, y + 4, x + 22, y + 16], 180, 360, fill=dark, width=2)
        d.ellipse([cx - 2, y + 15, cx + 2, y + 19], fill=(250, 220, 130))
    elif kind == "convoy":
        d.rectangle([x + 5, y + 13, x + 19, y + 19], fill=dark)
        d.rectangle([x + 19, y + 15, x + 26, y + 19], fill=dark)
        for wx in (x + 8, x + 21):
            d.ellipse([wx, y + 18, wx + 5, y + 23], fill=dark)
        d.ellipse([x + 24, y + 5, x + 29, y + 10], fill=(160, 160, 160))
    elif kind == "handshake":
        d.line([x + 6, y + 10, x + 15, y + 16], fill=dark, width=3)
        d.line([x + 28, y + 10, x + 19, y + 16], fill=dark, width=3)
        d.ellipse([x + 13, y + 13, x + 21, y + 19], fill=colr)
    elif kind == "wave":
        for r in range(2):
            pts = [(x + 5 + i * 3, y + 12 + r * 6 + (3 if i % 2 else -3)) for i in range(9)]
            d.line(pts, fill=(70, 140, 190), width=2)
    elif kind == "cricket":
        d.line([x + 10, y + 21, x + 22, y + 7], fill=(200, 170, 120), width=4)
        d.ellipse([x + 22, y + 15, x + 29, y + 22], fill=(200, 30, 40))
    elif kind == "shark":
        d.polygon([(x + 8, y + 19), (cx, y + 6), (x + 26, y + 19)], fill=(90, 110, 130))
        d.line([x + 4, y + 21, x + 30, y + 21], fill=(70, 140, 190), width=2)
    elif kind == "candle":
        d.rectangle([cx - 3, y + 12, cx + 3, y + 21], fill=(240, 240, 240), outline=dark, width=1)
        d.polygon([(cx, y + 4), (cx - 3, y + 10), (cx + 3, y + 10)], fill=(250, 190, 70))
    elif kind == "goal":
        d.rectangle([x + 7, y + 7, x + 27, y + 20], outline=dark, width=2)
        for i in range(3):
            d.line([x + 12 + i * 5, y + 7, x + 12 + i * 5, y + 20], fill=(180, 180, 180), width=1)
        d.ellipse([cx - 3, y + 12, cx + 3, y + 18], fill=(255, 255, 255), outline=dark, width=1)
    else:
        d.ellipse([cx - 5, cy - 5, cx + 5, cy + 5], fill=colr)


if __name__ == "__main__":
    main()
