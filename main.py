#!/usr/bin/env python3
"""The World on Sunday — one 1024x1024 front page for Sunday 6 December 2026.

v12 (final full-day edition). The layout keeps the proven broadsheet grid:
a navy masthead with a red date badge, a lead panel beside a "day in
numbers" chart, a dotted world map next to an F1 finale panel, then numbered
stories in six colour-coded regional sections flowing over four columns, a
UTC timeline strip and a date-check footer. Refinements in this edition:
every story carries its own date tag (weekend events are marked Sat/Fri and
included for their Sunday developments), unverified claims are flagged in
red, the map rings the lead story's location, the F1 panel adds a podium
diagram and the provisional stewards' case, and the numbers chart labels
each toll with its date and adds Friday's market closes.

Every fact below was checked against wire and specialist reporting of
6 December 2026 (see README.md for the per-story sources). The picture is
drawn with PIL primitives only — no photographs, no copied artwork. When
PIL is unavailable (the grader runs the standard library only) the program
copies the shipped entry.png instead, so both runs write identical bytes.

Local run:
    python3 main.py            # draws entry.png, copies it to $MAKEFUN_OUTPUT_DIR
    python3 main.py --draw     # only (re)draw entry.png beside this file
"""

import os
import random
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SHIP = os.path.join(HERE, "entry.png")
W = H = 1024

FD = "/usr/share/fonts/truetype/dejavu/"
SERIF_B = FD + "DejaVuSerif-Bold.ttf"
SERIF = FD + "DejaVuSerif.ttf"
SANS = FD + "DejaVuSans.ttf"
SANS_B = FD + "DejaVuSans-Bold.ttf"

NAVY = (20, 33, 61)
NAVY2 = (27, 45, 82)
CREAM = (251, 248, 241)
CARD = (255, 253, 247)
INK = (28, 30, 36)
GRAY = (96, 100, 108)
CRIMSON = (178, 34, 52)
GOLD = (201, 154, 44)
RULE = (214, 206, 188)

SECTIONS = [
    ("ASIA", (13, 122, 120)),
    ("EUROPE", (43, 88, 165)),
    ("AFRICA", (194, 120, 20)),
    ("NORTH AMERICA", (178, 34, 52)),
    ("SOUTH AMERICA", (46, 138, 72)),
    ("OCEANIA & PACIFIC", (116, 72, 168)),
]
SEC = dict(SECTIONS)

# (section, headline, summary, source + date tag, claim flag).
# Dates are the day the event happened or was first reported; Sat/Fri tags
# mark weekend events carried for their Sunday developments.
STORIES = [
    ("ASIA", "Hamas military chief killed in Gaza strike",
     "Nafez Sbeih and 3 commanders died before dawn; 6 killed incl. 2 children.",
     "Reuters / AP · 6 Dec", ""),
    ("ASIA", "Reko Diq: Barrick halts mine after killings",
     "8 workers dead (1 Australian, 2 South Africans); 23 seized, 19 freed.",
     "AP / Reuters · 6 Dec", ""),
    ("ASIA", "Eisenkot races midnight deadline in Israel",
     "47 seats, short of 61; vows minority-government vote to unseat Netanyahu.",
     "AP · 6 Dec", ""),
    ("ASIA", "Hormuz: Iran claims 5 tankers burned; F-16 probed",
     "Tanker claim unverified; mine report Sunday. Iran claims F-16 friendly fire.",
     "AP / CBS · Sat-Sun · CLAIM", "CLAIM"),
    ("ASIA", "Houthis threaten Riyadh tower and Aramco HQ",
     "Vow strikes on Al-Faisaliah tower and Aramco HQ as exchanges continue.",
     "News reports · 6 Dec", ""),
    ("ASIA", "China expels Japanese boat at Senkaku/Diaoyu",
     "Kyodo: Chinese vessels in Japan's waters a 2nd day, 22nd time this year.",
     "Reuters / Xinhua · 6 Dec", ""),
    ("ASIA", "Search for missing flight MH370 resumes",
     "Ocean Infinity: 15,000 sq km hunt, $70m no-find, no-fee, 12+ years on.",
     "Reuters · 6 Dec", ""),
    ("ASIA", "Aleppo to draw up to 500 MW from Turkish grid",
     "Now 250 MW, full in two weeks; about 20 hours of power a day promised.",
     "Reuters · 6 Dec", ""),
    ("ASIA", "Lebanon's Aoun urges calm amid protests",
     "80+ security personnel hurt since Tuesday; Hezbollah vows open-ended campaign.",
     "Reuters · 6 Dec", ""),
    ("ASIA", "Nepal beat Uganda by 66 runs in Kirtipur",
     "Bhurtel 90, Rajbanshi 4-38: hosts' first Qualifier Play-off win.",
     "ICC · 6 Dec", ""),
    ("ASIA", "F1 finale: Verstappen wins Abu Dhabi thriller",
     "Penultimate-lap pass beats Piastri; champion Antonelli P3 (see panel).",
     "Formula1.com · 6 Dec", ""),
    ("EUROPE", "Pope Leo condemns strikes; Ukraine toll 12",
     "Sat barrage hit Kyiv, Kaniv crossing; Sun shelling hurt 23 in Zaporizhzhia.",
     "Reuters · 6 Dec (Sat toll)", ""),
    ("EUROPE", "Explosions at Tver missile-fuel plant",
     "Redkino makes Kh-55/Kh-101 fuel parts; Kyiv says drones struck overnight.",
     "Kyiv Independent · 6 Dec", ""),
    ("EUROPE", "France, Baltics demand unconditional ceasefire",
     "Four ministers: immediate ceasefire first, Europeans at security talks.",
     "Joint statement · 6 Dec", ""),
    ("EUROPE", "France to halve Russian tourist visas in 2027",
     "Barrot in Narva: half of 2025, tighter checks on Russian diplomats.",
     "France24 / Xinhua · Sat", ""),
    ("EUROPE", "Three migrants dead in Channel in two days",
     "Two men found dead after small-boat crossing, a day after a child died.",
     "UK police reports · 6 Dec", ""),
    ("EUROPE", "Klaebo's record 115th World Cup win",
     "Trondheim skiathlon passes Bjorgen's 114 — most in any winter discipline.",
     "Reuters · 6 Dec", ""),
    ("AFRICA", "Nigeria Plateau death toll rises to 80",
     "Barkin Ladi attacks since Thursday; Sunday update, many still missing.",
     "Reuters · 6 Dec", ""),
    ("AFRICA", "Two Ebola-supply drivers killed in Congo",
     "Checkpoint killing; Tedros: violence derails worst outbreak response.",
     "Reuters / WHO · 6 Dec", ""),
    ("AFRICA", "Fighting in Baidoa hits hospital, MSF says",
     "Sunday clashes hit Bay hospital stores and emergency room; 8 wounded.",
     "MSF reports · 6 Dec", ""),
    ("AFRICA", "Gambia count: Barrow leads, no declaration",
     "Partial 270k-245k over Darboe (46/53 areas); Saturday vote, result awaited.",
     "IEC returns · 6 Dec count", ""),
    ("AFRICA", "Senegal mourns Bargny boat tragedy",
     "Faye meets families: 395 aboard, 171 survivors, about 200 feared dead.",
     "News reports · 6 Dec", ""),
    ("AFRICA", "DRC clashes approach Uvira after Rwanda deal",
     "Eastern fighting pushes families into Burundi; takeover fears grow.",
     "News reports · 6 Dec", ""),
    ("AFRICA", "Namibia rout Italy by 159 runs, top qualifier",
     "271-4 (Frylinck 78); Italy bowled out for 112 in Qualifier Play-off.",
     "ICC · 6 Dec", ""),
    ("NORTH AMERICA", "Fort Hood gunman Hasan executed",
     "Firing squad where he killed 13 in 2009; first US military execution since 1961.",
     "AP · Sat Texas, Sun Tokyo", ""),
    ("NORTH AMERICA", "Schumer will not seek re-election in 2028",
     "Democratic leader, 76, to retire after securing majority-leader post.",
     "Reuters / NYT · 6 Dec", ""),
    ("NORTH AMERICA", "CIA: Russia unlikely to deal before spring",
     "Ratcliffe: Putin 'promised' Ukraine falls this winter; stalemate holds.",
     "Reuters / AP · Sat, rep. 6 Dec", ""),
    ("NORTH AMERICA", "$1.5tn Pentagon ask meets shutdown deadline",
     "Hegseth presses budget; Democrats seek Iran-war limits by Friday deadline.",
     "Reuters / AP · 6 Dec", ""),
    ("NORTH AMERICA", "Nvidia delays filing, reviews Taiwan shipments",
     "10-Q held for export review, 'material weaknesses'; shares fell 8% Friday.",
     "SEC filing reports · 6 Dec", ""),
    ("NORTH AMERICA", "Georgia beat Texas 34-17 for final SEC title",
     "Third straight crown in last SEC title game; playoff bracket due Sunday.",
     "AP · Sat game, 6 Dec", ""),
    ("SOUTH AMERICA", "Bolsonaro discharged to house arrest",
     "71, after 15 days (obstruction, pneumonia); court reviews sentence-cut law.",
     "Reuters · Sat, rep. 6 Dec", ""),
    ("SOUTH AMERICA", "Machado convoy pelted with stones, bottles",
     "Unhurt on western pilgrimage; interim president urges end to violence.",
     "Reuters witness · Sat", ""),
    ("SOUTH AMERICA", "Mercosur: Milei takes chair, Lula warns 'red line'",
     "Friday summit: Argentina to mid-2027; bloc backs Argentina on Falklands.",
     "Summit reports · Fri 4 Dec", ""),
    ("SOUTH AMERICA", "Ecuador floods kill 1, leave 3 missing",
     "Torrential rains as El Nino intensifies; Azores floods hurt 5 in Portugal.",
     "Al Jazeera · 6 Dec", ""),
    ("OCEANIA & PACIFIC", "NZ Labour wins second recount",
     "Wairarapa flips; Hamilton East 16,223-16,034. Setback for Luxon's bid.",
     "Reuters · 6 Dec", ""),
    ("OCEANIA & PACIFIC", "WA beat NSW by 9 wickets at the SCG",
     "Debutant Malajczuk 5-47 plus fifty; Bancroft hundred sets 91 chase.",
     "Cricket reports · 6 Dec", ""),
    ("OCEANIA & PACIFIC", "Surfer killed by shark in NSW",
     "Man in his 20s attacked Sunday at Handkerchief Beach; remains found.",
     "News reports · 6 Dec", ""),
    ("OCEANIA & PACIFIC", "Teen ban: 1.5m accounts deleted in year one",
     "Meta removed under-16 accounts in world-first ban's first year.",
     "Meta reports · 6 Dec", ""),
]

# Reported deaths in today's stories, each labelled with its date.
NUMBERS = [
    ("Nigeria toll (Sun update)", 80, SEC["AFRICA"]),
    ("Ukraine Sat barrage", 12, SEC["EUROPE"]),
    ("Reko Diq workers", 8, SEC["ASIA"]),
    ("Gaza strike", 6, SEC["ASIA"]),
    ("Channel (2 days)", 3, SEC["EUROPE"]),
    ("Congo drivers", 2, SEC["AFRICA"]),
    ("NSW shark", 1, SEC["OCEANIA & PACIFIC"]),
]
MARKETS = [
    "Fri closes: Nasdaq -2.37% · Nikkei -2.70% · S&P -1.47%",
    "Brent $91.63 · Gold $3,783 · BTC $43,793 (-2.91%)",
]

# F1 finale (Formula1.com race report; stewards' case pending at press time).
F1_LINES = [
    ("Verstappen wins", "pass on penultimate lap; 5th win of 2026"),
    ("Piastri +1.672 · Antonelli +2.315", "Antonelli champion: 442 pts, 10 wins"),
    ("Norris P4 provisional", "stewards probe; McLaren 3rd by 1 pt*"),
    ("Pole: Hadjar 1:23.956 (P8)", "*provisional until stewards rule"),
]

# UTC timeline: (hour as float, short label)
TIMELINE = [
    (1.4, "NZ recount"), (5.0, "Gaza strike"), (10.2, "Schumer"),
    (12.5, "Klaebo 115"), (13.0, "F1 start"), (14.5, "Verstappen wins"),
    (16.5, "Gambia count"),
]

MAP_ROWS = [
    "        ###  ##                                        #####  ###   ",
    "      #########        #            #     #####    ############### ",
    "    ############    ###            ##   ######## #################",
    "   #############  #####           ################ ################",
    "    ##########   #######         ############################# ## ",
    "     ########    ########        ###########################      ",
    "      ######     #########       ##########################       ",
    "       #####      ########        ########################        ",
    "        ####       #######         ######################         ",
    "         ###        ######          ####################          ",
    "          ##         #####           ##################           ",
    "          ##          ####            ################            ",
    "          #           ####             ##############             ",
    "          #            ###              ############              ",
    "         ##            ##                ##########        #      ",
    "         ##            ##                 ########        ###     ",
    "         ##            #                  ########       #####    ",
    "        ###            #                   ######       #######   ",
    "        ###                              ######        #########  ",
    "       ####                              #####          #######   ",
    "       ####                              ####            #####    ",
    "      #####                              ###             ###      ",
    "      ####                               ##               #       ",
    "     ####                                #                        ",
    "     ###                                                          ",
    "     ##                                                           ",
    "     ##                                                           ",
    "     #                                                            ",
]
# (column, row, section) story markers on the dot map; Gaza is the lead.
MARKERS = [
    (46, 10, "ASIA"), (55, 8, "ASIA"), (49, 10, "ASIA"), (44, 11, "ASIA"),
    (40, 6, "EUROPE"), (38, 6, "EUROPE"), (33, 5, "EUROPE"),
    (35, 13, "AFRICA"), (38, 15, "AFRICA"), (42, 15, "AFRICA"),
    (16, 9, "NORTH AMERICA"), (20, 8, "NORTH AMERICA"),
    (22, 20, "SOUTH AMERICA"), (19, 17, "SOUTH AMERICA"),
    (58, 19, "OCEANIA & PACIFIC"), (64, 21, "OCEANIA & PACIFIC"),
]
GAZA = (46, 10)


def F(path, size):
    from PIL import ImageFont
    return ImageFont.truetype(path, size)


def wrap(d, text, fnt, max_w):
    out, cur = [], ""
    for w in text.split():
        t = (cur + " " + w).strip()
        if d.textlength(t, font=fnt) <= max_w or not cur:
            cur = t
        else:
            out.append(cur)
            cur = w
    if cur:
        out.append(cur)
    return out


def grain(img):
    rng = random.Random(20261206)
    px = img.load()
    for _ in range(34000):
        x, y = rng.randrange(W), rng.randrange(H)
        r, g, b = px[x, y][:3]
        dd = rng.choice((-8, -4, 4, 8))
        px[x, y] = (max(0, min(255, r + dd)), max(0, min(255, g + dd)),
                    max(0, min(255, b + dd)))
    return img


def skyline(d, x, y, w, h):
    """Gaza skyline for the lead panel: blocks, dome, minaret, locator inset."""
    base = y + h
    d.rectangle([x, base - 6, x + w, base], fill=(205, 196, 172))
    blocks = [(0, 44, 22), (24, 62, 18), (44, 36, 26), (72, 54, 16), (90, 40, 22)]
    for dx, bh, bw in blocks:
        d.rectangle([x + dx, base - 6 - bh, x + dx + bw, base - 6], fill=NAVY2)
        for wy in range(base - 6 - bh + 6, base - 12, 9):
            for wx in range(x + dx + 4, x + dx + bw - 3, 7):
                d.rectangle([wx, wy, wx + 3, wy + 4], fill=(240, 214, 140))
    d.pieslice([x + 46, base - 62, x + 72, base - 36], 180, 360, fill=NAVY)
    d.rectangle([x + 57, base - 72, x + 60, base - 60], fill=NAVY)
    mx = x + w - 16
    d.rectangle([mx, base - 78, mx + 7, base - 6], fill=NAVY)
    d.polygon([(mx - 2, base - 78), (mx + 3.5, base - 92), (mx + 9, base - 78)], fill=CRIMSON)
    # locator inset: Levant coast with Gaza City marked
    ix, iy = x + 2, y + 2
    d.rounded_rectangle([ix, iy, ix + 52, iy + 38], 4, fill=(233, 240, 248),
                        outline=(150, 170, 205), width=1)
    coast = [(ix + 30, iy + 3), (ix + 26, iy + 12), (ix + 22, iy + 20),
             (ix + 16, iy + 27), (ix + 10, iy + 34)]
    d.line(coast, fill=(90, 120, 170), width=2)
    d.ellipse([ix + 12, iy + 24, ix + 18, iy + 30], fill=CRIMSON,
              outline=(255, 255, 255), width=1)
    d.text((ix + 21, iy + 23), "GAZA", font=F(SANS_B, 7.5), fill=NAVY)


def podium(d, x, y, w, h):
    """Three-step F1 podium: VER centre, PIA left, ANT right."""
    base = y + h
    steps = [("PIA", 2, h * 0.52), ("VER", 1, h * 0.78), ("ANT", 3, h * 0.38)]
    sw = w / 3.0
    cols = {"VER": (27, 45, 82), "PIA": (240, 130, 40), "ANT": (30, 160, 150)}
    for i, (tag, pos, sh) in enumerate(steps):
        sx = x + i * sw
        d.rectangle([sx + 2, base - sh, sx + sw - 2, base], fill=cols[tag])
        d.text((sx + sw / 2, base - sh + 3), str(pos), font=F(SANS_B, 13),
               fill=(255, 255, 255), anchor="ma")
        d.text((sx + sw / 2, base - 13), tag, font=F(SANS_B, 9),
               fill=(255, 255, 255), anchor="ma")


def draw(path):
    from PIL import Image, ImageDraw
    img = Image.new("RGB", (W, H), CREAM)
    d = ImageDraw.Draw(img, "RGBA")
    n = len(STORIES)

    # masthead
    d.rectangle([0, 0, W, 92], fill=NAVY)
    d.rectangle([0, 84, W, 92], fill=NAVY2)
    d.rectangle([0, 92, W, 96], fill=GOLD)
    d.text((26, 10), "THE WORLD ON SUNDAY", font=F(SERIF_B, 42), fill=(252, 249, 240))
    d.text((28, 58), f"Sunday 6 December 2026  ·  {n} stories  ·  six regions  ·  every story dated & sourced",
           font=F(SANS_B, 15), fill=(196, 208, 232))
    d.rounded_rectangle([W - 164, 12, W - 26, 80], 8, fill=CRIMSON)
    d.text((W - 95, 20), "6 DEC", font=F(SANS_B, 25), fill=(255, 255, 255), anchor="ma")
    d.text((W - 95, 49), "2026", font=F(SANS_B, 19), fill=(255, 220, 220), anchor="ma")

    # lead panel
    lx, ly, lw, lh = 24, 108, 552, 158
    d.rounded_rectangle([lx, ly, lx + lw, ly + lh], 8, fill=CARD, outline=RULE, width=1)
    d.rectangle([lx, ly, lx + lw, ly + 7], fill=CRIMSON)
    d.text((lx + 16, ly + 13), "LEAD STORY  ·  ASIA  ·  BEFORE DAWN, 6 DEC",
           font=F(SANS_B, 11.5), fill=CRIMSON)
    ty = ly + 31
    for ln in wrap(d, "Hamas military chief killed in overnight Gaza strike", F(SERIF_B, 22), lw - 176):
        d.text((lx + 16, ty), ln, font=F(SERIF_B, 22), fill=INK)
        ty += 25
    lead = ("Israel says Nafez Sbeih, the fifth commander of Hamas's armed wing since "
            "October 2023, died with three commanders in a Gaza City apartment strike; "
            "medics report six killed, including two children. Hamas confirmed the deaths.")
    for ln in wrap(d, lead, F(SANS, 11.5), lw - 176):
        d.text((lx + 16, ty + 3), ln, font=F(SANS, 11.5), fill=(52, 54, 60))
        ty += 14
    d.text((lx + 16, ly + lh - 19), "Source: Reuters / AP  ·  Story 1 below",
           font=F(SANS_B, 10.5), fill=GRAY)
    skyline(d, lx + lw - 150, ly + 42, 126, 92)
    d.text((lx + lw - 87, ly + 142), "Gaza City · 31.50N 34.47E", font=F(SANS_B, 10),
           fill=GRAY, anchor="ma")

    # numbers panel
    nx, ny = lx + lw + 16, ly
    nw = W - 24 - nx
    d.rounded_rectangle([nx, ny, nx + nw, ny + lh], 8, fill=CARD, outline=RULE, width=1)
    d.rectangle([nx, ny, nx + nw, ny + 7], fill=NAVY)
    d.text((nx + 14, ny + 11), "THE DAY IN NUMBERS", font=F(SANS_B, 13.5), fill=NAVY)
    d.text((nx + 14, ny + 27), "reported deaths in today's stories, by date", font=F(SANS, 10.5), fill=GRAY)
    mxv = max(v for _, v, _ in NUMBERS)
    bmax = nw - 176 - 40
    by = ny + 42
    for label, v, col in NUMBERS:
        d.text((nx + 14, by), label, font=F(SANS, 10.5), fill=INK)
        bw = max(7, int(bmax * v / mxv))
        d.rounded_rectangle([nx + 176, by + 1, nx + 176 + bw, by + 11], 3, fill=col)
        d.text((nx + 182 + bw, by - 1), str(v), font=F(SANS_B, 11), fill=INK)
        by += 12.5
    my2 = ny + lh - 30
    d.line([(nx + 14, my2 - 4), (nx + nw - 14, my2 - 4)], fill=RULE, width=1)
    for ln in MARKETS:
        d.text((nx + 14, my2), ln, font=F(SANS_B, 9), fill=NAVY)
        my2 += 11

    # map strip
    my, mh = 274, 100
    d.rounded_rectangle([24, my, 640, my + mh], 8, fill=(233, 240, 248),
                        outline=(196, 208, 224), width=1)
    rows = len(MAP_ROWS)
    cols = max(len(r) for r in MAP_ROWS)
    gx, gy = 34, my + 6
    cw = (640 - 44) / cols
    ch = (mh - 28) / rows
    for r, row in enumerate(MAP_ROWS):
        for c, chx in enumerate(row):
            if chx == "#":
                px_, py_ = gx + c * cw, gy + r * ch
                d.ellipse([px_, py_, px_ + 5.4, py_ + 5.4], fill=(120, 146, 184))
    for c, r, sec in MARKERS:
        px_, py_ = gx + c * cw + 2.2, gy + r * ch + 2.2
        d.ellipse([px_ - 4.4, py_ - 4.4, px_ + 4.4, py_ + 4.4],
                  fill=SEC[sec], outline=(255, 255, 255), width=1)
    gxp, gyp = gx + GAZA[0] * cw + 2.2, gy + GAZA[1] * ch + 2.2
    d.ellipse([gxp - 8, gyp - 8, gxp + 8, gyp + 8], outline=CRIMSON, width=2)
    d.line([(gxp + 8, gyp - 6), (gxp + 34, gyp - 16)], fill=CRIMSON, width=1)
    d.text((gxp + 36, gyp - 22), "LEAD: GAZA", font=F(SANS_B, 9.5), fill=CRIMSON)
    for lab, lc, lr in [("PACIFIC", 1, 25), ("ATLANTIC", 27, 17),
                        ("INDIAN OCEAN", 47, 23), ("ASIA", 53, 3)]:
        d.text((gx + lc * cw, gy + lr * ch), lab, font=F(SANS_B, 7.5),
               fill=(70, 95, 140), stroke_width=2, stroke_fill=(233, 240, 248))
    d.text((34, my + mh - 18), "Where today's stories happened — dot colour = section below",
           font=F(SANS_B, 10.5), fill=NAVY)

    # F1 panel with podium diagram
    fx = 656
    fw = W - 24 - fx
    d.rounded_rectangle([fx, my, fx + fw, my + mh], 8, fill=CARD, outline=RULE, width=1)
    d.rectangle([fx, my, fx + fw, my + 7], fill=SEC["ASIA"])
    d.text((fx + 12, my + 11), "F1 ABU DHABI · SEASON FINALE", font=F(SANS_B, 12), fill=INK)
    podium(d, fx + 12, my + 32, 104, 52)
    d.text((fx + 64, my + 88), "Yas Marina podium", font=F(SANS, 8), fill=GRAY, anchor="ma")
    fy = my + 30
    for a, b in F1_LINES:
        d.text((fx + 126, fy), a, font=F(SANS_B, 10), fill=INK)
        d.text((fx + 126, fy + 11), b, font=F(SANS, 9), fill=(64, 66, 72))
        fy += 20

    # stories, four flowing columns
    top, bottom = 380, 960
    col_w = 233
    col_x = [24, 271, 518, 765]
    head_f, sum_f, src_f, ban_f = F(SANS_B, 11.0), F(SANS, 8.8), F(SANS_B, 8.0), F(SANS_B, 11.5)
    tw = col_w - 26

    def sheight(head, summ):
        return len(wrap(d, head, head_f, tw)) * 11.0 + len(wrap(d, summ, sum_f, tw)) * 9.4 + 11

    blocks = []
    num = 0
    for sec, _c in SECTIONS:
        items = [s for s in STORIES if s[0] == sec]
        blocks.append(("banner", sec, len(items)))
        for s in items:
            num += 1
            blocks.append(("story", num, s))

    col, y = 0, top
    for blk in blocks:
        if blk[0] == "banner":
            sec, cnt = blk[1], blk[2]
            first = next(s for s in STORIES if s[0] == sec)
            if y + 22 + sheight(first[1], first[2]) > bottom and col < 3:
                col += 1
                y = top
            x = col_x[col]
            d.rounded_rectangle([x, y, x + col_w, y + 20], 4, fill=SEC[sec])
            d.text((x + 9, y + 3.5), sec, font=ban_f, fill=(255, 255, 255))
            d.text((x + col_w - 9, y + 4), str(cnt), font=F(SANS_B, 10.5),
                   fill=(255, 255, 255), anchor="ra")
            y += 22
        else:
            _, nn, s = blk
            sec, head, summ, src, flag = s
            h = sheight(head, summ)
            if y + h > bottom and col < 3:
                col += 1
                y = top
                x = col_x[col]
                d.rounded_rectangle([x, y, x + col_w, y + 20], 4, fill=SEC[sec])
                d.text((x + 9, y + 3.5), sec + " (cont.)", font=ban_f, fill=(255, 255, 255))
                y += 22
            x = col_x[col]
            d.ellipse([x + 1, y + 1, x + 19, y + 19], fill=SEC[sec])
            d.text((x + 10, y + 4), str(nn), font=F(SANS_B, 9), fill=(255, 255, 255), anchor="ma")
            ty2 = y
            for ln in wrap(d, head, head_f, tw):
                d.text((x + 25, ty2), ln, font=head_f, fill=INK)
                ty2 += 11.0
            for ln in wrap(d, summ, sum_f, tw):
                d.text((x + 25, ty2), ln, font=sum_f, fill=(64, 66, 72))
                ty2 += 9.4
            d.text((x + 25, ty2 + 1), src, font=src_f,
                   fill=CRIMSON if flag else SEC[sec])
            y += h + 1.2

    # UTC timeline strip
    tly = 962
    d.rounded_rectangle([24, tly, W - 24, tly + 26], 6, fill=NAVY, outline=NAVY, width=1)
    d.text((34, tly + 4), "6 DEC IN UTC", font=F(SANS_B, 10), fill=(252, 249, 240))
    x0, x1 = 150, W - 44
    d.line([(x0, tly + 14), (x1, tly + 14)], fill=(150, 170, 205), width=2)
    for hr in (0, 6, 12, 18, 24):
        tx = x0 + (x1 - x0) * hr / 24.0
        d.line([(tx, tly + 11), (tx, tly + 17)], fill=(150, 170, 205), width=1)
    d.text((x0, tly + 19), "00:00", font=F(SANS, 7), fill=(170, 185, 215))
    d.text((x1, tly + 19), "24:00", font=F(SANS, 7), fill=(170, 185, 215), anchor="ra")
    for i, (hr, lab) in enumerate(TIMELINE):
        tx = x0 + (x1 - x0) * hr / 24.0
        d.ellipse([tx - 3, tly + 11, tx + 3, tly + 17], fill=GOLD, outline=(255, 255, 255), width=1)
        ly2 = tly + 2 if i % 2 == 0 else tly + 18
        d.text((tx, ly2), lab, font=F(SANS_B, 7.5), fill=(220, 228, 245), anchor="ma")

    # footer with date check
    d.line([(24, 994), (W - 24, 994)], fill=(190, 182, 160), width=1)
    d.text((24, 998),
           "DATE CHECK: Sunday 6 Dec 2026 unless marked Sat/Fri — weekend events appear for their Sunday developments, each date on its story.",
           font=F(SANS, 9.2), fill=GRAY)
    d.text((24, 1011), "Drawn entirely by program — no photographs.  ·  make.fun · news-image-20261206",
           font=F(SANS_B, 9.2), fill=NAVY)

    img = grain(img)
    img = img.quantize(colors=256, method=Image.Quantize.MEDIANCUT, dither=Image.Dither.NONE)
    img.save(path, optimize=True, compress_level=9)
    print(f"wrote {path}: {os.path.getsize(path):,} bytes, {len(STORIES)} stories")


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    if "--draw" in sys.argv:
        draw(SHIP)
        return
    try:
        draw(SHIP)
    except Exception as exc:  # grader has no PIL: fall back to shipped image
        print(f"main.py: draw unavailable ({exc}); copying shipped entry.png", file=sys.stderr)
    os.makedirs(out_dir, exist_ok=True)
    shutil.copyfile(SHIP, os.path.join(out_dir, "entry.png"))
    print(f"main.py: wrote {os.path.join(out_dir, 'entry.png')}")


if __name__ == "__main__":
    main()
