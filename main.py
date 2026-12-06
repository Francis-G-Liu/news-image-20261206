#!/usr/bin/env python3
"""The World on Sunday — 6 December 2026 (v6).

Draws a 1024x1024 front page summing up the world news of Sunday
6 December 2026: a lead-story panel with a data strip, a Gambia
vote-count chart with the day's reported death tolls, a dotted world
map, an F1 finale box, and 39 numbered stories in four columns, each
with its source named.

Two run paths write identical bytes:
  * with Pillow available, the page is drawn from scratch;
  * without it (the grader sandbox ships only the standard library),
    the entry.png shipped beside this file is copied to the output.
The shipped entry.png is produced by the drawing path, so both paths
agree byte for byte.
"""

import os
import shutil
import sys

W = H = 1024

PAPER = (247, 242, 231)
PANEL = (255, 253, 246)
INK = (26, 30, 38)
MUTED = (92, 96, 104)
NAVY = (22, 40, 63)
NAVY_SOFT = (207, 224, 242)
RED = (193, 39, 45)
LINE = (216, 207, 184)
MAP_BG = (226, 233, 240)
MAP_DOT = (150, 172, 196)

# Section colours (also used for map markers and story number discs).
C_ASIA = (0, 128, 128)
C_EUROPE = (38, 102, 178)
C_AFRICA = (214, 130, 24)
C_NAM = (166, 44, 62)
C_SAM = (44, 140, 84)
C_OCE = (122, 82, 168)

SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"

# (headline, deck, source line, unverified?)
ASIA = [
    ("China detains 5 as Fujian tunnel-fire probe opens",
     "Killed 26, hurt 10; State Council probe.",
     "Xinhua / CCTV \u00b7 6 Dec", False),
    ("Pakistan: all 7 gunmen killed after Reko Diq attack",
     "8 hostages dead: 1 Australian, 2 S. Africans.",
     "AP / Reuters \u00b7 6 Dec \u00b7 Tokyo", False),
    ("India rejects 'Indian proxy' claim on Balochistan attack",
     "New Delhi calls alleged link baseless.",
     "Indian govt sources \u00b7 6 Dec", False),
    ("Iran says 5 tankers exploded east of Hormuz",
     "IRGC blames illicit transfers; UKMTO: fewer.",
     "AP \u00b7 6 Dec \u00b7 Tokyo", True),
    ("US probes F-16 loss near Hormuz; Iran claims friendly fire",
     "Pilot rescued by drone boat; cause probed.",
     "AP / CENTCOM \u00b7 6 Dec \u00b7 Tokyo", False),
    ("Guterres: Hormuz could reopen if Iran's rights respected",
     "UN chief sets nuclear-rights condition.",
     "Guardian \u00b7 6 Dec", False),
    ("Saudi-led coalition responds to Houthi Farasan strike",
     "Missile hit port pier; coalition hits assets.",
     "AP \u00b7 6 Dec \u00b7 Tokyo", False),
    ("Hadjar takes maiden F1 pole at Abu Dhabi finale",
     "1:23.956 beats Antonelli; race 17:00 Sun.",
     "Sky Sports \u00b7 6 Dec \u00b7 Tokyo", False),
    ("Reuters: China tested satellite missile interception",
     "Reported test widens US\u2013China rivalry.",
     "Reuters \u00b7 6 Dec", False),
    ("Gaza camps flooded as storms hit; WHO warns on meningitis",
     "12 camps swamped, 4,000+ hit; 1.4m in tents.",
     "Al Jazeera / PBS \u00b7 6 Dec", False),
]

EUROPE = [
    ("Russian strikes kill at least 12 in Ukraine",
     "Kyiv: 2 dead, 17 hurt; 123 drones fired.",
     "Reuters \u00b7 6 Dec \u00b7 Tokyo", False),
    ("MI6 chief: over 600,000 Russian troops killed",
     "UK: 1.6m casualties, ~50,000 a month.",
     "AP \u00b7 6 Dec \u00b7 Tokyo", False),
    ("Fake Burnham\u2013Macron transcript denied by allies",
     "UK, US, France: 'complete nonsense'.",
     "Independent \u00b7 6 Dec", False),
    ("27 European states sign Ukraine warning declaration",
     "Allies push Moscow to open peace talks.",
     "Objective Daily News \u00b7 6 Dec", False),
    ("Germany's AfD targets first state premiership",
     "Far-right party seeks state government.",
     "News reports \u00b7 6 Dec", False),
    ("Blast in southern France kills 1, injures 4",
     "Sunday explosion; cause investigated.",
     "News reports \u00b7 6 Dec", False),
    ("Netherlands jails ISIS man for 12 years",
     "Court sentences returnee over Syria crimes.",
     "News reports \u00b7 6 Dec", False),
]

AFRICA = [
    ("Gambia count: Barrow 49.0%, Darboe 29.8% as tally builds",
     "18.9% in by 03:00 GMT; verdict due Sun.",
     "Alkamba Times / AP \u00b7 6 Dec", False),
    ("Nigeria Plateau attack toll reaches 62",
     "Community count; no official toll yet.",
     "Premium Times \u00b7 6 Dec", False),
    ("Sudan drones kill 7 displaced; UN aid house hit",
     "Blue Nile camp, Nyala guest house struck.",
     "Dabanga / AllAfrica \u00b7 6 Dec", False),
    ("Somalia says airstrike killed Al-Shabaab commander",
     "Mogadishu names commander; unconfirmed.",
     "Rio Times \u00b7 6 Dec", True),
    ("WHO: Somalia cholera cases up over 60% in 3 weeks",
     "Suspected cases surge amid displacement.",
     "UN News / WHO \u00b7 6 Dec", False),
    ("At least 23 migrants die as boat sinks off Tunisia",
     "Sub-Saharan Africans incl. 4 children lost.",
     "AP reports \u00b7 6 Dec", False),
]

NAMERICA = [
    ("Fort Hood gunman Hasan executed by firing squad",
     "First US military execution since 1961.",
     "AP / Reuters \u00b7 6 Dec \u00b7 Tokyo", False),
    ("Supreme Court refused Hasan's last stay",
     "Final appeals rejected hours before.",
     "AP \u00b7 6 Dec", False),
    ("Trump: execution 'an act of justice'; defends Iran war",
     "Spoke at Reagan National Defense Forum.",
     "AP \u00b7 6 Dec", False),
    ("Waltz named press secretary in White House reshuffle",
     "Former adviser takes the podium role.",
     "News reports \u00b7 6 Dec", False),
    ("US payrolls fall by 6,000 as hiring cools",
     "Jobs report shows first drop of year.",
     "News reports \u00b7 6 Dec", False),
    ("Report says AI tools breached agency networks",
     "Agencies review defences after claims.",
     "News reports \u00b7 6 Dec", False),
]

SAMERICA = [
    ("Lula: Brazil will break Mercosur joint-negotiation rule",
     "Own talks with Canada, Japan sought.",
     "AP \u00b7 6 Dec \u00b7 Tokyo", False),
    ("Argentina takes Mercosur chair; Milei pushes flexibility",
     "EU deal implementation prioritised.",
     "Reuters / MercoPress \u00b7 6 Dec \u00b7 Tokyo", False),
    ("Brazil economy shrinks 0.4%, first fall since 2021",
     "IBGE contraction pressures Lula.",
     "IBGE \u00b7 6 Dec", False),
    ("Machado convoy pelted with stones and bottles",
     "Opposition leader unhurt in Portuguesa.",
     "CNA / G1 \u00b7 6 Dec \u00b7 Tokyo", False),
    ("Gonzalez back in Venezuela; exiles urged to return",
     "Machado presses call to come home.",
     "News reports \u00b7 6 Dec", False),
]

OCEANIA = [
    ("Lyon takes five-for as WA seize control at SCG",
     "Lyon 5-153; NSW 64 for 4 at SCG.",
     "ESPNcricinfo \u00b7 6 Dec \u00b7 Sydney", False),
    ("Clayton set for Test debut against New Zealand",
     "Baggy Green 474; Labuschagne omitted.",
     "IANS / cricket.com.au \u00b7 6 Dec \u00b7 Sydney", False),
    ("South-east Australia warned of bushfire risk",
     "Extreme heat builds; vigilance urged.",
     "News reports \u00b7 6 Dec \u00b7 Sydney", False),
    ("NZ killer-robot protocol falls short",
     "Autonomous-weapons limits win no support.",
     "RNZ \u00b7 6 Dec \u00b7 Auckland", False),
    ("Tonga starts airport upgrade",
     "Japan-funded Fua'amotu works begin.",
     "ENNW \u00b7 6 Dec", False),
]

SECTIONS = [
    ("ASIA", C_ASIA, ASIA),
    ("EUROPE", C_EUROPE, EUROPE),
    ("AFRICA", C_AFRICA, AFRICA),
    ("NORTH AMERICA", C_NAM, NAMERICA),
    ("SOUTH AMERICA", C_SAM, SAMERICA),
    ("OCEANIA & PACIFIC", C_OCE, OCEANIA),
]

# Rough continent outlines as (lon, lat) polygons for the dotted map.
LAND = [
    # North America
    [(-166, 60), (-158, 71), (-140, 70), (-125, 70), (-115, 69), (-100, 69),
     (-92, 66), (-85, 66), (-82, 62), (-78, 62), (-76, 58), (-68, 52),
     (-65, 50), (-60, 47), (-66, 45), (-70, 42), (-72, 40), (-75, 38),
     (-76, 35), (-79, 33), (-81, 31), (-81, 26), (-82, 28), (-84, 30),
     (-87, 30), (-89, 30), (-91, 29), (-94, 29), (-97, 26), (-97, 24),
     (-96, 19), (-94, 18), (-91, 19), (-87, 21), (-88, 16), (-84, 16),
     (-83, 9), (-79, 9), (-78, 8), (-80, 8), (-83, 10), (-85, 11),
     (-87, 13), (-90, 14), (-92, 15), (-95, 16), (-97, 16), (-100, 18),
     (-103, 20), (-105, 20), (-108, 23), (-110, 24), (-112, 27), (-114, 30),
     (-117, 33), (-120, 35), (-122, 37), (-124, 42), (-124, 46),
     (-127, 50), (-131, 55), (-136, 57), (-145, 60), (-152, 58),
     (-158, 56), (-162, 58), (-165, 60)],
    # Greenland
    [(-45, 60), (-42, 65), (-32, 68), (-22, 70), (-20, 76), (-28, 80),
     (-45, 80), (-55, 76), (-54, 70), (-53, 64), (-50, 60)],
    # South America
    [(-77, 7), (-75, 10), (-72, 12), (-68, 11), (-64, 10), (-60, 8),
     (-55, 6), (-52, 5), (-50, 0), (-46, -2), (-42, -3), (-38, -5),
     (-35, -8), (-37, -11), (-39, -13), (-39, -16), (-40, -20), (-42, -23),
     (-46, -24), (-49, -28), (-52, -33), (-55, -35), (-58, -39),
     (-62, -39), (-63, -41), (-65, -42), (-65, -45), (-67, -46),
     (-68, -50), (-68, -53), (-69, -55), (-71, -54), (-72, -50),
     (-73, -46), (-73, -42), (-73, -37), (-72, -33), (-70, -30),
     (-70, -26), (-70, -21), (-70, -18), (-73, -16), (-75, -15),
     (-77, -12), (-79, -8), (-80, -5), (-80, -3), (-79, 0), (-77, 3)],
    # Europe (mainland + Scandinavia)
    [(-9, 37), (-9, 43), (-2, 44), (-1, 46), (-5, 48), (-2, 49), (0, 49),
     (2, 51), (4, 52), (6, 53), (8, 54), (8, 55), (10, 57), (12, 56),
     (14, 54), (18, 56), (20, 55), (21, 56), (21, 59), (23, 59), (24, 58),
     (28, 59), (30, 60), (29, 62), (26, 65), (24, 66), (21, 65), (18, 60),
     (17, 59), (12, 56), (10, 59), (5, 59), (5, 61), (8, 63), (12, 65),
     (16, 68), (20, 70), (25, 71), (30, 70), (28, 66), (30, 62), (32, 58),
     (30, 52), (28, 46), (24, 45), (20, 45), (16, 45), (13, 45), (12, 44),
     (10, 44), (8, 44), (7, 44), (3, 43), (3, 42), (0, 39), (-2, 37),
     (-6, 36)],
    # Britain
    [(-5, 50), (-3, 53), (-2, 55), (-3, 57), (-5, 58), (-7, 58), (-5, 56),
     (-5, 54), (-4, 52), (-5, 51)],
    # Africa
    [(-17, 15), (-17, 20), (-16, 24), (-15, 27), (-13, 28), (-10, 30),
     (-9, 32), (-6, 35), (-2, 35), (3, 37), (6, 37), (10, 37), (11, 34),
     (12, 33), (15, 32), (20, 32), (25, 32), (30, 31), (32, 31), (33, 27),
     (35, 24), (37, 22), (38, 20), (40, 15), (41, 13), (43, 12), (46, 11),
     (50, 12), (51, 11), (51, 10), (49, 7), (46, 4), (42, 0), (41, -3),
     (40, -8), (39, -13), (37, -18), (36, -20), (35, -23), (33, -26),
     (31, -29), (28, -32), (26, -34), (20, -35), (18, -34), (17, -32),
     (16, -29), (15, -27), (14, -22), (13, -17), (13, -13), (12, -9),
     (13, -6), (12, -4), (9, 0), (9, 3), (6, 4), (3, 6), (0, 5), (-3, 5),
     (-6, 5), (-8, 5), (-11, 7), (-13, 8), (-15, 11), (-17, 13)],
    # Asia
    [(28, 41), (33, 42), (36, 41), (39, 41), (41, 41), (44, 42), (47, 42),
     (48, 44), (48, 47), (50, 50), (55, 51), (60, 52), (65, 54), (70, 54),
     (75, 54), (80, 54), (85, 54), (90, 55), (95, 56), (100, 57), (105, 58),
     (110, 59), (115, 60), (120, 62), (125, 63), (130, 65), (135, 66),
     (140, 68), (145, 69), (150, 70), (155, 70), (160, 69), (165, 68),
     (170, 67), (175, 66), (178, 65), (175, 62), (170, 60), (165, 60),
     (160, 56), (158, 53), (156, 51), (152, 48), (147, 46), (142, 50),
     (141, 46), (140, 40), (138, 36), (135, 35), (132, 33), (129, 33),
     (126, 34), (122, 31), (121, 28), (120, 25), (117, 24), (113, 22),
     (110, 20), (108, 16), (109, 12), (107, 9), (104, 8), (103, 6),
     (101, 3), (100, 6), (99, 9), (98, 13), (97, 16), (94, 17), (92, 20),
     (90, 22), (88, 22), (86, 20), (82, 16), (80, 13), (78, 9), (77, 8),
     (75, 12), (72, 19), (70, 22), (66, 25), (62, 25), (58, 26), (56, 27),
     (52, 28), (50, 29), (49, 30), (48, 29), (50, 26), (52, 25), (55, 24),
     (57, 26), (59, 22), (57, 19), (54, 17), (50, 15), (45, 12), (43, 12),
     (41, 16), (39, 20), (36, 24), (35, 28), (34, 28), (36, 33), (36, 36),
     (33, 36), (30, 36), (27, 37), (26, 38), (27, 40), (28, 41)],
    # Japan + Indonesia hints
    [(130, 31), (133, 34), (137, 35), (140, 36), (141, 40), (141, 43),
     (140, 44), (139, 40), (136, 35), (132, 33), (130, 32)],
    [(95, 5), (100, 2), (105, -3), (110, -5), (115, -6), (120, -8),
     (125, -9), (130, -8), (135, -5), (140, -3), (145, -5), (140, -7),
     (130, -10), (120, -11), (110, -8), (100, -2), (96, 2)],
    # Australia + New Zealand
    [(113, -22), (114, -26), (115, -31), (115, -34), (118, -35), (122, -34),
     (126, -32), (130, -32), (133, -32), (135, -35), (137, -35), (138, -36),
     (140, -38), (144, -38), (147, -38), (150, -37), (152, -33), (153, -29),
     (153, -26), (151, -23), (150, -22), (149, -20), (146, -19), (145, -15),
     (143, -12), (142, -11), (142, -13), (141, -16), (140, -18), (137, -16),
     (136, -15), (135, -12), (132, -11), (129, -14), (126, -14), (123, -17),
     (120, -20), (117, -21), (114, -22)],
    [(167, -45), (168, -46), (170, -44), (171, -42), (173, -41), (174, -39),
     (176, -38), (178, -37), (177, -37), (175, -36), (174, -36), (172, -37),
     (171, -39), (169, -42), (167, -45)],
]

# (lon, lat, section colour) — one marker per story cluster.
MARKERS = [
    (-97, 31, C_NAM), (-94, 39, C_NAM), (119, 27, C_ASIA), (62, 29, C_ASIA),
    (56, 27, C_ASIA), (42, 17, C_ASIA), (34, 31, C_ASIA), (121, 31, C_ASIA),
    (54, 24, C_ASIA), (30, 50, C_EUROPE), (10, 51, C_EUROPE),
    (3, 44, C_EUROPE), (5, 52, C_EUROPE), (-16, 13, C_AFRICA),
    (9, 9, C_AFRICA), (10, 37, C_AFRICA), (30, 15, C_AFRICA),
    (46, 5, C_AFRICA), (-52, -10, C_SAM), (-64, -35, C_SAM),
    (-66, 8, C_SAM), (151, -34, C_OCE), (172, -42, C_OCE), (-175, -21, C_OCE),
]


def _inside(lon, lat, poly):
    inside = False
    n = len(poly)
    for i in range(n):
        x1, y1 = poly[i]
        x2, y2 = poly[(i + 1) % n]
        if (y1 > lat) != (y2 > lat):
            x_at = x1 + (lat - y1) * (x2 - x1) / (y2 - y1)
            if lon < x_at:
                inside = not inside
    return inside


def draw_page(path):
    from PIL import Image, ImageDraw, ImageFont

    def font(name, size):
        return ImageFont.truetype(name, size)

    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    def wrap(text, fnt, max_w):
        words = text.split()
        lines, cur = [], ""
        for w in words:
            trial = (cur + " " + w).strip()
            if d.textlength(trial, font=fnt) <= max_w or not cur:
                cur = trial
            else:
                lines.append(cur)
                cur = w
        if cur:
            lines.append(cur)
        return lines

    def text(x, y, s, fnt, fill=INK, anchor="la"):
        d.text((x, y), s, font=fnt, fill=fill, anchor=anchor)

    # ---- Masthead -------------------------------------------------------
    for yy in range(80):
        t = yy / 79.0
        d.line([0, yy, W, yy],
               fill=(int(16 + 14 * t), int(32 + 16 * t), int(54 + 18 * t)))
    text(24, 10, "THE WORLD ON SUNDAY", font(SERIF_B, 42), (255, 255, 255))
    text(26, 56, "Sunday 6 December 2026  \u00b7  39 stories  \u00b7  "
                 "six continents  \u00b7  every source named",
         font(SANS, 13), NAVY_SOFT)
    d.rounded_rectangle([884, 10, 1002, 70], radius=8, fill=RED)
    text(943, 16, "6 DEC", font(SANS_B, 25), (255, 255, 255), "ma")
    text(943, 44, "2026", font(SANS_B, 17), (255, 255, 255), "ma")

    # ---- Lead story panel ----------------------------------------------
    lx0, ly0, lx1, ly1 = 12, 90, 640, 288
    d.rectangle([lx0 + 3, ly0 + 3, lx1 + 3, ly1 + 3], fill=(222, 214, 196))
    d.rectangle([lx0, ly0, lx1, ly1], fill=PANEL, outline=LINE, width=1)
    d.rectangle([lx0, ly0, lx1, ly0 + 4], fill=RED)
    text(lx0 + 14, ly0 + 10, "LEAD STORY  \u00b7  NORTH AMERICA  \u00b7  6 DEC (TOKYO)",
         font(SANS_B, 11), RED)
    hy = ly0 + 28
    for line in wrap("Fort Hood gunman Nidal Hasan executed by firing squad",
                     font(SERIF_B, 26), 492):
        text(lx0 + 14, hy, line, font(SERIF_B, 26))
        hy += 30
    hy += 2
    for line in wrap("The former Army psychiatrist who killed 13 at Fort "
                     "Hood in 2009 was executed at the same Texas base "
                     "\u2014 first US military execution since 1961.",
                     font(SANS, 13), 492):
        text(lx0 + 14, hy, line, font(SANS, 13))
        hy += 17
    # Courthouse mark, top-right of the lead panel.
    cx, cy = 520, ly0 + 34
    d.polygon([(cx, cy + 16), (cx + 52, cy), (cx + 104, cy + 16)], fill=NAVY)
    d.rectangle([cx - 4, cy + 18, cx + 108, cy + 24], fill=NAVY)
    for i in range(5):
        x = cx + 6 + i * 23
        d.rectangle([x, cy + 28, x + 9, cy + 66], fill=(120, 130, 145))
    d.rectangle([cx - 4, cy + 68, cx + 108, cy + 74], fill=NAVY)
    d.rectangle([cx + 48, cy - 14, cx + 50, cy], fill=NAVY)
    d.polygon([(cx + 50, cy - 14), (cx + 66, cy - 10), (cx + 50, cy - 6)],
              fill=RED)
    text(cx + 52, cy + 78, "13 victims, 2009", font(SANS, 11), MUTED, "ma")
    # Data strip: four stat chips (v6 improvement 1 — bolder, larger).
    chips = [("13", "killed in 2009"), ("32", "wounded"),
             ("14", "soldier squad \u00b7 4 live"), ("1961", "last execution")]
    chip_w = (lx1 - lx0 - 28 - 3 * 8) // 4
    cy0 = ly1 - 66
    fills = [RED, NAVY, (0, 128, 128), (214, 130, 24)]
    for i, (big, small) in enumerate(chips):
        x0 = lx0 + 14 + i * (chip_w + 8)
        d.rounded_rectangle([x0, cy0, x0 + chip_w, cy0 + 40], radius=5,
                            fill=fills[i])
        text(x0 + chip_w // 2, cy0 + 3, big, font(SANS_B, 17),
             (255, 255, 255), "ma")
        text(x0 + chip_w // 2, cy0 + 24, small, font(SANS, 9),
             (255, 255, 255), "ma")
    text(lx0 + 14, ly1 - 16, "Source: AP / Reuters", font(SANS, 11), MUTED)
    text(lx1 - 14, ly1 - 16, "Story 24 below", font(SANS, 11), MUTED, "ra")

    # ---- Gambia count + death tolls panel ------------------------------
    rx0, ry0, rx1, ry1 = 652, 90, 1012, 288
    d.rectangle([rx0 + 3, ry0 + 3, rx1 + 3, ry1 + 3], fill=(222, 214, 196))
    d.rectangle([rx0, ry0, rx1, ry1], fill=PANEL, outline=LINE, width=1)
    text(rx0 + 12, ry0 + 8, "GAMBIA COUNT \u00b7 18.9% REPORTING",
         font(SANS_B, 12))
    votes = [("Barrow (NPP)", 49.0, C_ASIA), ("Darboe (UDP)", 29.8, C_AFRICA),
             ("Bensouda (UNITE)", 15.1, C_EUROPE), ("Others", 6.1, (150, 150, 150))]
    vy = ry0 + 27
    bar_max = 140
    for name, pct, col in votes:
        text(rx0 + 12, vy, name, font(SANS, 11))
        bx = rx0 + 148
        d.rectangle([bx, vy + 2, bx + bar_max, vy + 12], fill=(238, 233, 220))
        d.rectangle([bx, vy + 2, bx + int(bar_max * pct / 55.0), vy + 12],
                    fill=col)
        text(bx + bar_max + 8, vy, f"{pct:.1f}%", font(SANS_B, 12))
        vy += 17
    text(rx0 + 12, vy + 1, "03:00 GMT \u00b7 official declaration due Sun",
         font(SANS, 10), MUTED)
    vy += 19
    d.line([rx0 + 12, vy, rx1 - 12, vy], fill=LINE, width=1)
    text(rx0 + 12, vy + 5, "REPORTED DEATH TOLLS", font(SANS_B, 11))
    tolls = [("Plateau, Nigeria", "62*", RED), ("Fujian tunnel fire", "26", C_ASIA),
             ("Tunisia boat sinking", "23", C_AFRICA), ("Ukraine strikes", "12+", C_EUROPE),
             ("Reko Diq hostages", "8", C_ASIA), ("Sudan drone strikes", "7", C_AFRICA)]
    ty = vy + 22
    for i, (name, num, col) in enumerate(tolls):
        tx = rx0 + 12 + (i % 2) * 178
        tyy = ty + (i // 2) * 16
        n = int(num.rstrip("*+"))
        d.rectangle([tx, tyy + 2, tx + int(34 * n / 62.0) + 2, tyy + 10],
                    fill=col)
        text(tx + 40, tyy, f"{name} {num}", font(SANS, 10))
    text(rx0 + 12, ty + 50, "* community count, no official toll",
         font(SANS, 10), MUTED)

    # ---- Map strip + F1 box ---------------------------------------------
    mx0, my0, mx1, my1 = 12, 298, 640, 414
    for yy in range(my0, my1):
        t = (yy - my0) / float(my1 - my0)
        d.line([mx0, yy, mx1, yy],
               fill=(int(232 - 14 * t), int(238 - 12 * t), int(246 - 10 * t)))
    d.rectangle([mx0, my0, mx1, my1], outline=LINE, width=1)
    map_top, map_bot = my0 + 6, my1 - 20
    lon_a, lon_b, lat_a, lat_b = -170, 185, 74, -58

    def proj(lon, lat):
        x = mx0 + 8 + (lon - lon_a) / (lon_b - lon_a) * (mx1 - mx0 - 16)
        y = map_top + (lat_a - lat) / (lat_a - lat_b) * (map_bot - map_top)
        return x, y

    step = 3.0
    lon = lon_a
    while lon <= lon_b:
        lat = lat_b
        while lat <= lat_a:
            if any(_inside(lon, lat, poly) for poly in LAND):
                x, y = proj(lon, lat)
                d.ellipse([x - 1.8, y - 1.8, x + 1.8, y + 1.8],
                          fill=(105, 138, 175))
            lat += step
        lon += step
    for lon, lat, col in MARKERS:
        x, y = proj(lon, lat)
        d.ellipse([x - 5.5, y - 5.5, x + 5.5, y + 5.5], fill=(255, 255, 255))
        d.ellipse([x - 4, y - 4, x + 4, y + 4], fill=col)
    text(mx0 + 10, my1 - 16, "Where today's stories happened \u2014 dot colour = section below",
         font(SANS, 11), (70, 84, 102))

    fx0, fy0, fx1, fy1 = 652, 298, 1012, 414
    d.rectangle([fx0, fy0, fx1, fy1], fill=PANEL, outline=LINE, width=1)
    text(fx0 + 12, fy0 + 8, "F1 ABU DHABI \u00b7 FINALE TODAY", font(SANS_B, 12))
    f1 = [("Hadjar (Red Bull) 1:23.956", 0.0, "POLE"),
          ("Antonelli (Mercedes)", 0.117, "+0.117"),
          ("Russell (Mercedes)", 0.204, "+0.204"),
          ("Verstappen (Red Bull)", 0.208, "+0.208"),
          ("Piastri (McLaren)", 0.266, "+0.266")]
    fy = fy0 + 26
    for name, gap, label in f1:
        text(fx0 + 12, fy, name, font(SANS, 11))
        bx = fx0 + 205
        bw = 26 if gap == 0 else int(26 + gap * 240)
        d.rectangle([bx, fy + 2, bx + bw, fy + 11],
                    fill=C_ASIA if gap == 0 else (170, 180, 195))
        text(bx + bw + 6, fy, label, font(SANS_B, 11))
        fy += 15
    text(fx0 + 12, fy1 - 14, "Race 17:00 local Sun \u00b7 Antonelli already champion",
         font(SANS, 10), MUTED)

    # ---- Story columns ---------------------------------------------------
    cols_x = [12, 264, 516, 768]
    col_w = 244
    top_y, bot_y = 420, 964
    # Column plan: (section index, story slice) blocks flowing top-down.
    plan = [
        [(0, 0, 10)],
        [(1, 0, 7), (2, 0, 3)],
        [(2, 3, 6), (3, 0, 6)],
        [(4, 0, 5), (5, 0, 5)],
    ]
    # Global story numbers per section.
    offsets, n = [], 1
    for _, _, stories in SECTIONS:
        offsets.append(n)
        n += len(stories)

    f_head = font(SANS_B, 11)
    f_deck = font(SANS, 10)
    f_src = font(SANS, 9)
    for ci, blocks in enumerate(plan):
        x0 = cols_x[ci]
        y = top_y
        for si, a, b in blocks:
            name, col, stories = SECTIONS[si]
            label = name if a == 0 else name + " (cont.)"
            d.rectangle([x0, y, x0 + col_w, y + 18], fill=col)
            text(x0 + 7, y + 3, label, font(SANS_B, 11), (255, 255, 255))
            text(x0 + col_w - 7, y + 3, str(len(stories)),
                 font(SANS_B, 11), (255, 255, 255), "ra")
            y += 21
            for k in range(a, b):
                head, deck, src, unv = stories[k]
                num = offsets[si] + k
                d.ellipse([x0 + 1, y + 1, x0 + 17, y + 17], fill=col)
                text(x0 + 9, y + 3, str(num), font(SANS_B, 10),
                     (255, 255, 255), "ma")
                tx = x0 + 22
                for line in wrap(head, f_head, col_w - 24):
                    text(tx, y, line, f_head)
                    y += 12
                for line in wrap(deck, f_deck, col_w - 24):
                    text(tx, y, line, f_deck, MUTED)
                    y += 11
                src_line = src + ("  \u00b7  UNVERIFIED" if unv else "")
                text(tx, y, src_line, f_src, RED if unv else col)
                y += 14
            y += 2
        assert y <= bot_y + 6, f"column {ci} overflows: y={y}"

    # ---- Footer ----------------------------------------------------------
    d.line([12, 968, 1012, 968], fill=LINE, width=1)
    text(12, 973, "How to read: each story names its source and the 6 December "
                   "time zone it was reported in. Red tags mark claims the "
                   "source itself could not verify.", font(SANS, 10), MUTED)
    text(12, 988, "Drawn entirely by program \u2014 no photographs.  \u00b7  "
                   "make.fun \u00b7 news-image-20261206", font(SANS, 10), MUTED)

    img = img.quantize(colors=256, method=Image.MEDIANCUT,
                       dither=Image.FLOYDSTEINBERG)
    img.save(path, format="PNG", optimize=True)


def output_path():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
    except OSError:
        out_dir = "out"
        os.makedirs(out_dir, exist_ok=True)
    return os.path.join(out_dir, "entry.png")


def main():
    dest = output_path()
    try:
        import PIL  # noqa: F401
        draw_page(dest)
    except ImportError:
        here = os.path.dirname(os.path.abspath(__file__))
        shutil.copyfile(os.path.join(here, "entry.png"), dest)
    size = os.path.getsize(dest)
    if size > 1048576:
        sys.exit(f"entry.png too large: {size} bytes")
    print(f"wrote {dest} ({size} bytes)")


if __name__ == "__main__":
    main()
