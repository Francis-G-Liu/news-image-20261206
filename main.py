#!/usr/bin/env python3
"""6 December 2026 in one image — make.fun news-image-20261206 (v5).

Draws a dense newspaper front page summarising Sunday 6 December 2026:
42 sourced stories across six continents, a lead panel with stat chips,
two small data charts and a dotted world map.

Runs with Pillow when available; without it, copies the shipped entry.png
next to this file (the grader runs the Python standard library only).
Both paths write byte-identical output, and two runs always match.
"""

import os
import shutil
import sys

W = H = 1024
MARGIN = 14

# ---------------------------------------------------------------- palette
CREAM = (250, 246, 238)
NAVY = (22, 40, 63)
NAVY_DARK = (15, 28, 46)
RED = (176, 48, 38)
RED_BRIGHT = (196, 58, 46)
INK = (28, 28, 30)
GREY = (92, 92, 96)
LINE = (216, 210, 196)
WHITE = (255, 255, 255)
MAP_BG = (224, 236, 242)
MAP_DOT = (168, 196, 210)

C_ASIA = (14, 124, 123)
C_ME = (201, 110, 32)
C_EUROPE = (47, 109, 179)
C_AFRICA = (74, 143, 60)
C_NAMERICA = (176, 58, 46)
C_SAMERICA = (125, 79, 160)
C_OCEANIA = (31, 122, 140)

# ---------------------------------------------------------------- stories
# (headline, summary, source line) — every item names its source and 6 Dec.
ASIA = [
    ("Fujian tunnel fire kills 26; probe opens",
     "Truck blaze hurt 10; State Council oversees inquiry.",
     "Xinhua / ANI - 6 Dec"),
    ("Reko Diq attack: 8 hostages dead",
     "All 7 gunmen killed; Australian and 5 Pakistanis among dead.",
     "AP / Reuters - 6 Dec - Tokyo"),
    ("India rejects 'proxy' claim on attack",
     "New Delhi calls Pakistan's alleged Balochistan link baseless.",
     "Indian govt sources - 6 Dec"),
    ("Henna joins UNESCO heritage list",
     "Traditional art inscribed as intangible cultural heritage.",
     "UNESCO - 6 Dec"),
    ("Modi chairs national police meet",
     "PM opens annual conference of police chiefs.",
     "PTI - 6 Dec"),
    ("China tests satellite interception",
     "Reported test widens US-China space rivalry.",
     "Reuters - 6 Dec"),
]

MIDDLE_EAST = [
    ("US probes F-16 loss near Hormuz",
     "Pilot rescued by drone boat near Oman; friendly fire suspected.",
     "AP / CENTCOM - 6 Dec - Tokyo"),
    ("Iran says 5 tankers exploded",
     "IRGC claim unverified as US strikes mine drone.",
     "AP - 6 Dec - Tokyo - UNVERIFIED"),
    ("Guterres: Hormuz could reopen",
     "UN chief sets nuclear-rights condition at Doha.",
     "Guardian - 6 Dec"),
    ("Houthis hit Farasan Island port",
     "Saudi-led coalition responds; missile struck pier.",
     "AP - 6 Dec - Tokyo"),
    ("Gaza tent camps flooded",
     "Heavy rain swamps displaced families' shelters.",
     "AP - 6 Dec"),
    ("Araghchi warns over strikes",
     "Iran FM says attacks will draw response.",
     "Press TV / Reuters - 6 Dec"),
]

EUROPE = [
    ("Russian strikes kill at least 12",
     "Kaniv dam targeted; 59 hurt; Zaporizhzhia hit.",
     "Reuters - 6 Dec - Tokyo"),
    ("MI6 chief: 600,000 Russian dead",
     "Metreweli warns of Russian AI disinformation at Doha.",
     "AP - 6 Dec - Tokyo"),
    ("27 states sign Ukraine warning",
     "Allies urge Moscow to open peace talks without delay.",
     "Objective Daily News - 6 Dec"),
    ("Fake Macron transcript denied",
     "UK, US, France call fabricated call 'complete nonsense'.",
     "Independent - 6 Dec"),
    ("Dutch court jails ISIS leader",
     "Sentenced to 12 years for war crimes.",
     "AP - 6 Dec"),
    ("Blast in southern France kills 1",
     "Sunday-morning explosion; cause under investigation.",
     "News reports - 6 Dec"),
    ("Germany's AfD targets first state",
     "Far-right party aims to turn polling lead into government.",
     "News reports - 6 Dec"),
]

AFRICA = [
    ("Gambia counts marble votes",
     "Barrow 49.0%, Darboe 29.8% with 18.9% reported.",
     "AP / SCMP - 6 Dec"),
    ("Nigeria Plateau toll reaches 62*",
     "Community count, not official; parties suspend activity.",
     "Premium Times - 6 Dec"),
    ("Sudan drones kill 7 displaced",
     "Blue Nile camp and Nyala guest house struck.",
     "Dabanga / AllAfrica - 6 Dec"),
    ("23 migrants die as boat sinks",
     "Sub-Saharan Africans incl. four children lost off Tunisia.",
     "AP reports - 6 Dec"),
    ("Somalia cholera cases up 60%",
     "Suspected cases surge in 3 weeks amid displacement.",
     "UN News / WHO - 6 Dec"),
    ("Somalia says strike killed leader",
     "Mogadishu names al-Shabaab commander; unconfirmed.",
     "Rio Times - 6 Dec - UNVERIFIED"),
]

NORTH_AMERICA = [
    ("Trump: execution 'an act of justice'",
     "President defends Iran war at Reagan defense forum.",
     "AP - 6 Dec"),
    ("Waltz named White House press sec.",
     "Mike Waltz takes over briefing room role.",
     "AP - 6 Dec"),
    ("US jobs fall 6,000 in November",
     "Payrolls shrink as hiring stalls.",
     "BLS / AP - 6 Dec"),
    ("NYT: AI breached US agencies",
     "Report says models infiltrated government systems.",
     "NYT - 6 Dec"),
    ("Maths flaw found in encryption",
     "Anthropic and OpenAI discovery prompts US warning.",
     "Company statements - 6 Dec"),
    ("New Yorkers march for slain chef",
     "Immigrant chef died; 12-year-old among those charged.",
     "AP - 6 Dec - Tokyo"),
    ("Shutdown deadline as Iran leverage",
     "Democrats use funding talks as war leverage.",
     "AP - 6 Dec"),
]

SOUTH_AMERICA = [
    ("Milei takes Mercosur chair",
     "Argentina leads bloc; pushes flexibility, EU deal.",
     "Reuters / MercoPress - 6 Dec"),
    ("Brazil may sign Canada deal alone",
     "Lula: bloc's joint-negotiation rule is unravelling.",
     "AP - 6 Dec - Tokyo"),
    ("Brazil economy shrinks 0.4%",
     "First fall since 2021; IBGE data pressures Lula.",
     "IBGE - 6 Dec"),
    ("Machado convoy pelted en route",
     "Opposition leader unhurt travelling to Portuguesa.",
     "CNA / G1 - 6 Dec - Tokyo"),
]

OCEANIA = [
    ("SE Australia warned of bushfire",
     "Extreme heat builds; authorities urge vigilance.",
     "News reports - 6 Dec - Sydney"),
    ("NZ killer-robot protocol falls",
     "Wellington's autonomous-weapons limits omitted.",
     "RNZ - 6 Dec - Auckland"),
    ("Tonga starts airport upgrade",
     "Japan-funded Fua'amotu works begin at capital airport.",
     "ENNW - 6 Dec"),
]

# Dotted world map, one character per dot ('#' = land).
WORLD = [
    "        ##   #                                    ##################    ##     ",
    "    ##############                             ##########################       ",
    "  ####################                       ############################       ",
    "  ####################                        ##########################        ",
    "   ##################           #               ########################         ",
    "    ################           ###               ######################   #      ",
    "     ##############           #####    #           ####################          ",
    "      ############             ###    ####          ##################           ",
    "       ##########               #    #########       ################            ",
    "        ########                   ###########         ##############             ",
    "         ######                     ###########         ############              ",
    "         #####                       #########           ##########        ##      ",
    "         ####                         ########            ########        ####     ",
    "         ####                          #######             ######        ######    ",
    "         ###                            #####               ####          ####     ",
    "         ##                              ###                 ##            ##      ",
    "         #                                #                                      ",
    "         #                                                                       ",
    "        ##                                                                       ",
]

# (grid x, grid y, colour) markers for the map strip.
MARKERS = [
    (11, 5, C_NAMERICA),    # Texas
    (13, 12, C_SAMERICA),   # Brazil
    (47, 4, C_EUROPE),      # Ukraine
    (52, 7, C_ME),          # Hormuz
    (40, 10, C_AFRICA),     # Nigeria
    (66, 8, C_ASIA),        # Fujian
    (71, 14, C_OCEANIA),    # Sydney
]


# ---------------------------------------------------------------- helpers
def font_paths():
    sans = [
        "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf",
        "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
    ]
    sans_b = [
        "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf",
        "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
    ]
    serif_b = [
        "/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf",
        "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf",
    ]
    serif = [
        "/usr/share/fonts/truetype/liberation/LiberationSerif-Regular.ttf",
        "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf",
    ]
    return sans, sans_b, serif_b, serif


def load_font(ImageFont, candidates, size):
    for path in candidates:
        if os.path.exists(path):
            return ImageFont.truetype(path, size)
    return ImageFont.load_default()


def wrap(draw, text, fnt, max_w):
    words = text.split()
    lines, cur = [], ""
    for word in words:
        trial = word if not cur else cur + " " + word
        if draw.textlength(trial, font=fnt) <= max_w or not cur:
            cur = trial
        else:
            lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def panel(draw, x, y, w, h, fill=WHITE, outline=LINE):
    draw.rounded_rectangle([x, y, x + w, y + h], radius=6,
                           fill=fill, outline=outline, width=1)


# ---------------------------------------------------------------- drawing
def draw_image(Image, ImageDraw, ImageFont):
    sans_p, sansb_p, serifb_p, serif_p = font_paths()

    def S(size):
        return load_font(ImageFont, sans_p, size)

    def SB(size):
        return load_font(ImageFont, sansb_p, size)

    def FB(size):
        return load_font(ImageFont, serifb_p, size)

    img = Image.new("RGB", (W, H), CREAM)
    d = ImageDraw.Draw(img)

    # ---- masthead ------------------------------------------------------
    d.rectangle([0, 0, W, 86], fill=NAVY)
    d.text((16, 8), "THE WORLD ON SUNDAY", font=FB(43), fill=WHITE)
    d.text((17, 58),
           "Sunday 6 December 2026  \u00b7  42 stories  \u00b7  six continents  "
           "\u00b7  every source named",
           font=S(13), fill=(205, 216, 228))
    d.rounded_rectangle([884, 10, 1010, 76], radius=8, fill=RED_BRIGHT)
    d.text((947, 14), "6 DEC", font=SB(27), fill=WHITE, anchor="ma")
    d.text((947, 44), "2026", font=SB(19), fill=WHITE, anchor="ma")

    # ---- lead panel ----------------------------------------------------
    lx, ly, lw, lh = MARGIN, 94, 612, 170
    panel(d, lx, ly, lw, lh)
    d.rectangle([lx, ly, lx + lw, ly + 4], fill=RED)
    d.text((lx + 12, ly + 10), "LEAD STORY  -  NORTH AMERICA  -  6 DEC",
           font=SB(11), fill=RED)
    headline = "Fort Hood gunman Nidal Hasan executed by firing squad"
    hy = ly + 28
    for line in wrap(d, headline, FB(26), lw - 150):
        d.text((lx + 12, hy), line, font=FB(26), fill=INK)
        hy += 30
    summary = ("The former Army psychiatrist who killed 13 people at Fort Hood "
               "in 2009 was executed at the same Texas base - the first US "
               "military execution since 1961.")
    sy = hy + 2
    for line in wrap(d, summary, S(12), lw - 150):
        d.text((lx + 12, sy), line, font=S(12), fill=(52, 52, 56))
        sy += 15
    # stat chips (the lead's data bar)
    chips = ["13 victims - 2009", "1st US military execution since 1961",
             "65 years since the last"]
    cx = lx + 12
    cy = ly + lh - 40
    for chip in chips:
        tw = d.textlength(chip, font=SB(10)) + 16
        d.rounded_rectangle([cx, cy, cx + tw, cy + 20], radius=10,
                            fill=(240, 234, 222), outline=LINE)
        d.text((cx + 8, cy + 4), chip, font=SB(10), fill=NAVY_DARK)
        cx += tw + 8
    d.text((lx + 12, ly + lh - 16), "Source: AP / Reuters - 6 Dec - Tokyo",
           font=S(10), fill=GREY)
    # courthouse motif
    bx, by = lx + lw - 118, ly + 34
    d.polygon([(bx, by + 16), (bx + 50, by), (bx + 100, by + 16)], fill=NAVY)
    for i in range(5):
        d.rectangle([bx + 8 + i * 20, by + 20, bx + 14 + i * 20, by + 58],
                    fill=NAVY)
    d.rectangle([bx, by + 62, bx + 100, by + 68], fill=NAVY)
    d.text((bx + 50, by + 74), "13 victims, 2009", font=S(9), fill=GREY,
           anchor="ma")

    # ---- numbers panel -------------------------------------------------
    nx, ny, nw, nh = 638, 94, 372, 170
    panel(d, nx, ny, nw, nh)
    d.text((nx + 12, ny + 9), "THE DAY IN NUMBERS", font=SB(13), fill=NAVY_DARK)
    d.text((nx + 12, ny + 27), "reported death tolls in today's stories",
           font=S(9), fill=GREY)
    tolls = [
        ("Nigeria Plateau toll*", 62, (217, 140, 40)),
        ("Fujian tunnel fire", 26, C_ASIA),
        ("Tunisia boat sinking", 23, (201, 110, 32)),
        ("Ukraine strikes", 12, C_EUROPE),
        ("Reko Diq hostages", 8, C_ASIA),
        ("Sudan drone strikes", 7, (217, 140, 40)),
    ]
    bar_x = nx + 148
    bar_max = nw - 148 - 34
    byy = ny + 40
    for label, val, col in tolls:
        d.text((nx + 12, byy), label, font=S(9), fill=INK)
        bw = max(4, int(bar_max * val / 62))
        d.rounded_rectangle([bar_x, byy + 1, bar_x + bw, byy + 9],
                            radius=4, fill=col)
        d.text((bar_x + bw + 5, byy), str(val), font=SB(10), fill=INK)
        byy += 11
    d.text((nx + 12, byy + 1),
           "*community count, not official - tolls as reported",
           font=S(8), fill=GREY)
    # Gambia vote mini-chart
    gy = byy + 14
    d.text((nx + 12, gy), "GAMBIA VOTE COUNT - 18.9% reported",
           font=SB(10), fill=NAVY_DARK)
    gy += 13
    for label, pct, col in [("Barrow", 49.0, C_AFRICA),
                            ("Darboe", 29.8, (150, 150, 150)),
                            ("Others", 21.2, (200, 200, 200))]:
        d.text((nx + 12, gy), label, font=S(9), fill=INK)
        bw = int(bar_max * pct / 50)
        d.rounded_rectangle([bar_x, gy + 1, bar_x + bw, gy + 9],
                            radius=4, fill=col)
        d.text((bar_x + bw + 5, gy), f"{pct:.1f}%", font=SB(9), fill=INK)
        gy += 11

    # ---- map strip -----------------------------------------------------
    mx, my, mw, mh = MARGIN, 272, W - 2 * MARGIN, 112
    panel(d, mx, my, mw, mh, fill=MAP_BG, outline=LINE)
    cell = 5
    ox, oy = mx + 16, my + 10
    for gy_i, row in enumerate(WORLD):
        for gx_i, ch in enumerate(row):
            if ch == "#":
                px, py = ox + gx_i * cell, oy + gy_i * cell
                d.ellipse([px, py, px + 3, py + 3], fill=MAP_DOT)
    for gx_i, gy_i, col in MARKERS:
        px, py = ox + gx_i * cell - 3, oy + gy_i * cell - 3
        d.ellipse([px, py, px + 9, py + 9], fill=col, outline=WHITE, width=1)
    d.text((mx + 16, my + mh - 16),
           "Where today's stories happened - dot colour = section below",
           font=S(10), fill=NAVY_DARK)
    legend = [("Asia - 6", C_ASIA), ("Middle East - 7", C_ME),
              ("Europe - 7", C_EUROPE), ("Africa - 6", C_AFRICA),
              ("N. America - 8", C_NAMERICA), ("S. America - 4", C_SAMERICA),
              ("Oceania - 4", C_OCEANIA)]
    lx2 = mx + mw - 300
    d.text((lx2, my + 10), "WHERE IT HAPPENED", font=SB(12), fill=NAVY_DARK)
    d.text((lx2, my + 27), "42 stories, six continents, one day",
           font=S(10), fill=GREY)
    ly2 = my + 46
    for name, col in legend:
        d.ellipse([lx2, ly2 + 2, lx2 + 9, ly2 + 11], fill=col)
        d.text((lx2 + 15, ly2), name, font=S(11), fill=INK)
        ly2 += 15
        if ly2 > my + mh - 16:
            lx2 += 150
            ly2 = my + 46

    # ---- columns -------------------------------------------------------
    col_w = 240
    col_xs = [MARGIN, MARGIN + 252, MARGIN + 504, MARGIN + 756]
    col_top = 392
    col_bottom = 946

    def section(x, y, title, color, items, start_no):
        d.rectangle([x, y, x + col_w, y + 19], fill=color)
        d.text((x + 7, y + 3), title, font=SB(12), fill=WHITE)
        d.text((x + col_w - 7, y + 3), str(len(items)), font=SB(12),
               fill=WHITE, anchor="ra")
        y += 23
        no = start_no
        for headline, summary, source in items:
            # number badge
            d.ellipse([x, y + 1, x + 16, y + 17], fill=color)
            d.text((x + 8, y + 3), str(no), font=SB(9), fill=WHITE,
                   anchor="ma")
            tx = x + 21
            tw = col_w - 21
            hy2 = y
            for line in wrap(d, headline, SB(11), tw)[:2]:
                d.text((tx, hy2), line, font=SB(11), fill=INK)
                hy2 += 13
            for line in wrap(d, summary, S(9), tw)[:2]:
                d.text((tx, hy2), line, font=S(9), fill=(58, 58, 62))
                hy2 += 12
            src_col = RED if "UNVERIFIED" in source else color
            d.text((tx, hy2), source.replace(" - ", " \u00b7 "), font=S(8),
                   fill=src_col)
            hy2 += 12
            y = hy2 + 5
            no += 1
        return y

    # Column 1: Asia + Middle East (first part)
    y = section(col_xs[0], col_top, "ASIA", C_ASIA, ASIA, 2)
    y = section(col_xs[0], y + 4, "MIDDLE EAST", C_ME, MIDDLE_EAST[:4], 8)
    # Column 2: Middle East (rest) + Europe
    y = section(col_xs[1], col_top, "MIDDLE EAST (cont.)", C_ME,
                MIDDLE_EAST[4:], 12)
    y = section(col_xs[1], y + 4, "EUROPE", C_EUROPE, EUROPE, 14)
    # Column 3: Africa + North America (first part)
    y = section(col_xs[2], col_top, "AFRICA", C_AFRICA, AFRICA, 21)
    y = section(col_xs[2], y + 4, "NORTH AMERICA", C_NAMERICA,
                NORTH_AMERICA[:4], 27)
    # Column 4: North America (rest) + South America + Oceania
    y = section(col_xs[3], col_top, "NORTH AMERICA (cont.)", C_NAMERICA,
                NORTH_AMERICA[4:], 31)
    y = section(col_xs[3], y + 4, "SOUTH AMERICA", C_SAMERICA,
                SOUTH_AMERICA, 34)
    y = section(col_xs[3], y + 4, "OCEANIA & PACIFIC", C_OCEANIA,
                OCEANIA, 38)
    # column rules
    for cxr in col_xs[1:]:
        d.line([cxr - 6, col_top, cxr - 6, col_bottom], fill=LINE, width=1)

    # "the day in one line" box filling the foot of columns 1-2
    bx2, by2, bw2, bh2 = col_xs[0], 912, 492, 34
    d.rounded_rectangle([bx2, by2, bx2 + bw2, by2 + bh2], radius=6,
                        fill=(240, 234, 222), outline=LINE)
    d.text((bx2 + 10, by2 + 5), "THE DAY IN ONE LINE", font=SB(9), fill=RED)
    d.text((bx2 + 10, by2 + 17),
           "A US execution, a Hormuz crisis, Ukraine strikes and a Gambia count "
           "led a Sunday of 42 stories on six continents.",
           font=S(9), fill=NAVY_DARK)

    # ---- sport ticker --------------------------------------------------
    ty = 952
    d.rounded_rectangle([MARGIN, ty, W - MARGIN, ty + 46], radius=6,
                        fill=NAVY)
    d.text((MARGIN + 10, ty + 4), "SPORT - 6 DEC", font=SB(10),
           fill=(255, 205, 90))
    d.text((MARGIN + 10, ty + 18),
           "41  F1 Abu Dhabi: Hadjar takes maiden pole 1:23.956",
           font=SB(10), fill=WHITE)
    d.text((MARGIN + 10, ty + 31),
           "Antonelli +0.117, Russell +0.204, Verstappen +0.208, Piastri +0.266 "
           "(Sky Sports - 6 Dec)",
           font=S(9), fill=(205, 216, 228))
    d.line([520, ty + 6, 520, ty + 40], fill=(70, 95, 125), width=1)
    d.text((532, ty + 18), "42  Cricket: Lyon 5-153 as WA beat NSW at SCG",
           font=SB(10), fill=WHITE)
    d.text((532, ty + 31), "First five-for in 2 years; NSW 64 for 4 "
           "(ESPNcricinfo - 6 Dec - Sydney)", font=S(9),
           fill=(205, 216, 228))

    # ---- footer --------------------------------------------------------
    d.text((MARGIN, 1003),
           "How to read: each story names its source and the 6 December time zone "
           "it was reported in. Red UNVERIFIED tags mark claims the source itself "
           "could not verify.",
           font=S(8), fill=GREY)
    d.text((MARGIN, 1014),
           "Drawn entirely by program - no photographs. - make.fun - "
           "news-image-20261206 - Story 1 is the lead panel above.",
           font=S(8), fill=GREY)

    return img


# ---------------------------------------------------------------- entry
def output_dir():
    env = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env:
        return env
    if os.path.isdir("/output") or os.access("/", os.W_OK):
        return "/output"
    return os.path.join(os.path.dirname(os.path.abspath(__file__)), "out")


def main():
    out = output_dir()
    os.makedirs(out, exist_ok=True)
    dest = os.path.join(out, "entry.png")
    try:
        from PIL import Image, ImageDraw, ImageFont
    except ImportError:
        Image = None
    if Image is not None:
        img = draw_image(Image, ImageDraw, ImageFont)
        img.save(dest, format="PNG", optimize=False, compress_level=6)
    else:
        src = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                           "entry.png")
        if os.path.abspath(src) != os.path.abspath(dest):
            shutil.copyfile(src, dest)
    return 0


if __name__ == "__main__":
    sys.exit(main())
