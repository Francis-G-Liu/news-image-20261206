#!/usr/bin/env python3
"""The World on Sunday — one 1024x1024 front page for Sunday 6 December 2026.

v15 (full-day final edition). The v3 broadsheet grid is kept exactly: a navy
masthead with a red date badge, a lead panel beside a "day in numbers"
chart, a dotted locator map next to an F1 finale panel, then 38 numbered
stories in six colour-coded regional sections flowing over four columns,
and a footer with the date check. Only the content changed: the day has
ended everywhere, so every result is final (F1 classification and title,
Gambia declaration, Sunday-night government announcement in Israel).
Every story carries its source and the date it happened or was first
reported; weekend events carried for their Sunday developments are tagged
Sat/Fri, and the one claim its source could not verify is flagged CLAIM.

Every fact below was checked against wire and specialist reporting of
6 December 2026 (see PROGRESS.md for the per-story verification record).
The picture is drawn with PIL primitives only — no photographs, no copied
artwork. In the make.fun grader (Python 3.13, standard library only) PIL is
unavailable, so the program copies the shipped entry.png to the output
directory instead and checks the gate's limits; both runs write
byte-identical files.

Local run:
    python3 main.py --draw                 # (re)draw entry.png (needs Pillow)
    mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
"""

import os
import random
import shutil
import struct
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SHIP = os.path.join(HERE, "entry.png")
W = H = 1024
MAX_BYTES = 1048576

FD = "/usr/share/fonts/truetype/dejavu/"
SERIF_B = FD + "DejaVuSerif-Bold.ttf"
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

# (section, headline, one-sentence summary, source + date tag, claim flag)
STORIES = [
    ("ASIA", "Israeli strike kills Hamas military chief in Gaza",
     "Sbeih, 3 commanders died pre-dawn; 6 dead incl. 2 children; Hamas confirms.",
     "Reuters / AP · 6 Dec", ""),
    ("ASIA", "Eisenkot forms government to oust Netanyahu",
     "Told Herzog Sun night: emergency government; Knesset vote within a week.",
     "WSJ / Reuters · 6 Dec", ""),
    ("ASIA", "US: own jet downed F-16; tanker disabled",
     "CENTCOM: 'incorrect targeting' Fri; tanker Fogas disabled Sun; Iran claim unverified.",
     "AP / CENTCOM · 6 Dec", "CLAIM"),
    ("ASIA", "Drone strikes Riyadh's Faisaliah Tower",
     "Witness saw a fireball Sunday; Houthis had named the tower a target.",
     "Reuters · 6 Dec", ""),
    ("ASIA", "Reko Diq: Barrick suspends mine after 8 killed",
     "1 Australian, 2 South Africans, 5 Pakistanis dead; 1,300+ evacuated.",
     "AP · 6 Dec", ""),
    ("ASIA", "Fujian tunnel fire: 26 dead, State Council probe",
     "Truck blaze late Fri killed 26 bus passengers; 5 detained incl. both drivers.",
     "Xinhua / AP · 5-6 Dec", ""),
    ("ASIA", "Search for missing flight MH370 resumes",
     "Families: Ocean Infinity restarts the 15,000 sq km hunt; $70m no-find, no-fee.",
     "Reuters · 6 Dec", ""),
    ("ASIA", "Pope urges urgent aid as floods hit Gaza",
     "Angelus appeal for displaced Gazans as winter flooding worsens conditions.",
     "Reuters / Vatican · 6 Dec", ""),
    ("ASIA", "F1 finale: Verstappen wins Abu Dhabi thriller",
     "Penultimate-lap pass beats Piastri by 1.672s; his 76th career win (see panel).",
     "Formula1.com · 6 Dec", ""),
    ("ASIA", "Antonelli crowned F1 champion on 442 points",
     "P3 seals youngest-ever title, first Italian since Ascari (1953); 10 wins.",
     "Formula1.com · 6 Dec", ""),
    ("EUROPE", "Ukraine: 29 hurt in Zaporizhzhia, 2 killed",
     "Zelensky: 7 bombs on homes; Kramatorsk drone killed 2; energy sites hit.",
     "Reuters · 6 Dec", ""),
    ("EUROPE", "Pope Leo condemns attacks on Ukrainian civilians",
     "Angelus: 'no reason can justify' violence; Russia denies targeting civilians.",
     "Reuters · 6 Dec", ""),
    ("EUROPE", "Explosions at Tver missile-fuel plant",
     "Redkino makes Kh-55/Kh-101 fuel parts; Kyiv says drones struck overnight.",
     "Kyiv Independent · 6 Dec", ""),
    ("EUROPE", "France, Baltics demand unconditional ceasefire",
     "Four ministers: immediate ceasefire first, Europeans at the security talks.",
     "Joint statement · 6 Dec", ""),
    ("EUROPE", "France to halve Russian tourist visas in 2027",
     "Barrot in Narva: half the 2025 level, tighter checks on Russian diplomats.",
     "Xinhua · Sat", ""),
    ("EUROPE", "Channel: record 823 crossings; 2 arrested",
     "Saturday set 2026 high; 3 dead in 2 days incl. girl, 11; arrests Sunday.",
     "Home Office / Kent Police · 6 Dec", ""),
    ("EUROPE", "Klaebo's record 115th World Cup win",
     "Trondheim skiathlon passes Bjorgen's 114 — most in any winter discipline.",
     "Reuters · 6 Dec", ""),
    ("AFRICA", "Nigeria Plateau death toll rises to 80",
     "Barkin Ladi attacks since Thursday; 52 bodies in Gindi Akwati, 28 in Gashish.",
     "Reuters · 6 Dec", ""),
    ("AFRICA", "Barrow wins third term in Gambia",
     "39.25% beats Darboe's 34.50%; all 53 areas declared Sunday; marble voting.",
     "IEC / AP · 6 Dec", ""),
    ("AFRICA", "Two Ebola-supply drivers killed in Congo",
     "Checkpoint killing; Tedros: violence derails the worst outbreak response.",
     "Reuters · 6 Dec", ""),
    ("AFRICA", "Ebola scale: 12,550 cases, 6,209 deaths",
     "WHO toll to 2 Dec; containment 'nearly impossible' amid fighting, UN says.",
     "WHO / UN News · 6 Dec", ""),
    ("AFRICA", "Fighting in Baidoa hits hospital, MSF says",
     "Sunday clashes hit Bay hospital stores and emergency room; 8 wounded.",
     "MSF · 6 Dec", ""),
    ("NORTH AMERICA", "Fort Hood gunman Hasan executed",
     "Firing squad where he killed 13 in 2009; first US military execution since 1961.",
     "AP · Sat TX, Sun Tokyo", ""),
    ("NORTH AMERICA", "Schumer will not seek re-election in 2028",
     "Democratic leader, 76, ends near-50-year career; announced Sunday in New York.",
     "AP / NYT · 6 Dec", ""),
    ("NORTH AMERICA", "Waltz vows to be Trump's 'fighter' at podium",
     "UN ambassador named press secretary from 1 Jan; first interviews Sunday.",
     "AP · 6 Dec", ""),
    ("NORTH AMERICA", "CIA: Russia unlikely to deal before spring",
     "Ratcliffe: Putin counting on a winter offensive; stalemate holds.",
     "Reuters · 6 Dec", ""),
    ("NORTH AMERICA", "Nvidia delays filing, reviews Taiwan shipments",
     "10-Q held for export review; shares fell 7.8% Friday as Nasdaq slid 2.4%.",
     "SEC filing reports · Fri", ""),
    ("NORTH AMERICA", "Bitcoin rebounds from 2024 low near $41,000",
     "AI labs: flaws 'always existed', no immediate threat; post-quantum by 2027.",
     "WSJ / company statements · Sat-Sun", ""),
    ("NORTH AMERICA", "US lost 6,000 jobs in November, data show",
     "Surprise fall vs +90,000 expected; Friday selloff deepened before Fed meeting.",
     "Labor Dept via WSJ · Fri", ""),
    ("NORTH AMERICA", "Playoff bracket set: Georgia No. 1 seed",
     "Utah, Notre Dame, Wake Forest get byes; Texas hosts Boise State; USC first out.",
     "NCAA · 6 Dec", ""),
    ("SOUTH AMERICA", "Bolsonaro discharged to house arrest",
     "71, after 15 days in hospital; court reviews the sentence-cut law.",
     "Reuters · Sat, rep. 6 Dec", ""),
    ("SOUTH AMERICA", "Machado convoy pelted with stones, bottles",
     "Unhurt on a western pilgrimage; interim president urges an end to violence.",
     "Reuters · Sat", ""),
    ("SOUTH AMERICA", "Mercosur: Milei takes chair, Lula warns 'red line'",
     "Argentina chairs to mid-2027; bloc backs it on the Falklands.",
     "Summit reports · Fri 4 Dec", ""),
    ("SOUTH AMERICA", "Ecuador floods kill 1, leave 3 missing",
     "Torrential rains as El Nino intensifies on the coast.",
     "Al Jazeera · 6 Dec", ""),
    ("OCEANIA & PACIFIC", "NZ Labour wins second recount",
     "Wairarapa flips; Hamilton East 16,223-16,034. Setback for Luxon's bid.",
     "Reuters · 6 Dec", ""),
    ("OCEANIA & PACIFIC", "WA beat NSW by 9 wickets at the SCG",
     "Debutant Malajczuk 5-47 plus fifty; Lyon's 5-153 his 200th NSW wicket.",
     "ESPNcricinfo · 6 Dec", ""),
    ("OCEANIA & PACIFIC", "Surfer killed by shark in NSW",
     "Man in his 20s attacked Sunday at Handkerchief Beach; remains found.",
     "News reports · 6 Dec", ""),
    ("OCEANIA & PACIFIC", "Teen ban: 1.54m accounts barred in year one",
     "Meta removed under-16 accounts in the world-first ban's first year.",
     "Reuters / Meta · 6 Dec", ""),
]

# Reported deaths in today's stories, each labelled with its span.
NUMBERS = [
    ("Nigeria Plateau toll", 80, SEC["AFRICA"]),
    ("Fujian tunnel fire", 26, SEC["ASIA"]),
    ("Ukraine Sat-Sun", 14, SEC["EUROPE"]),
    ("Reko Diq (8 + soldier)", 9, SEC["ASIA"]),
    ("Gaza strike", 6, SEC["ASIA"]),
    ("Channel (2 days)", 3, SEC["EUROPE"]),
]
MARKETS = "Fri closes: Nasdaq -2.4% · S&P -1.2% · Nvidia -7.8% · Bitcoin $40.8k Sat low"

# F1 finale, final classification (Formula1.com; stewards' penalty applied).
F1_ROWS = [
    ("Verstappen (Red Bull) 1:27:36.635", 0.000),
    ("Piastri (McLaren)", 1.672),
    ("Antonelli (Mercedes) CHAMPION", 2.315),
    ("Russell (Mercedes)", 9.533),
    ("Norris (McLaren)*", 13.790),
]
F1_FOOT = ["Antonelli 442 · Mercedes 734 · Red Bull 485-484",
           "*Norris 5s penalty; McLaren appeal notice filed"]

# Coarse dotted world map: '#' = land.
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

# (map col, map row, section) markers; LEAD_MARK is ringed.
MARKERS = [
    (46, 10, "ASIA"), (49, 11, "ASIA"), (55, 8, "ASIA"), (52, 9, "ASIA"),
    (40, 6, "EUROPE"), (38, 6, "EUROPE"),
    (35, 13, "AFRICA"), (38, 15, "AFRICA"), (42, 15, "AFRICA"),
    (16, 9, "NORTH AMERICA"), (20, 8, "NORTH AMERICA"),
    (22, 20, "SOUTH AMERICA"), (19, 17, "SOUTH AMERICA"),
    (58, 19, "OCEANIA & PACIFIC"), (64, 21, "OCEANIA & PACIFIC"),
]
LEAD_MARK = (45, 10)  # Gaza


def font(path, size):
    from PIL import ImageFont
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if draw.textlength(t, font=fnt) <= max_w or not cur:
            cur = t
        else:
            lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def paper_texture(img):
    """Subtle warm paper grain so flat areas still feel printed."""
    rng = random.Random(20261206)
    px = img.load()
    for _ in range(32000):
        x, y = rng.randrange(W), rng.randrange(H)
        r, g, b = px[x, y][:3]
        d = rng.choice((-9, -5, 5, 9))
        px[x, y] = (max(0, min(255, r + d)), max(0, min(255, g + d)),
                    max(0, min(255, b + d)))
    return img


def draw_skyline(d, x, y, w, h):
    """Tiny pre-dawn skyline with a smoke plume — the lead-story motif."""
    night = (24, 30, 52)
    block = (44, 52, 78)
    lit = (244, 205, 110)
    d.rectangle([x, y, x + w, y + h], fill=night)
    d.ellipse([x + w - 26, y + 8, x + w - 10, y + 24], fill=(240, 238, 220))
    base = y + h - 10
    heights = [38, 52, 30, 60, 44, 34, 50]
    bw = w // len(heights)
    for i, bh in enumerate(heights):
        bx = x + 4 + i * bw
        d.rectangle([bx, base - bh, bx + bw - 5, base], fill=block)
        for wy in range(base - bh + 6, base - 6, 9):
            for wx in range(bx + 4, bx + bw - 9, 7):
                if (wx * 7 + wy * 13) % 5 == 0:
                    d.rectangle([wx, wy, wx + 3, wy + 4], fill=lit)
    # smoke plume over the middle block
    cx = x + 4 + 3 * bw + bw // 2
    for r, dy in ((7, 0), (10, -9), (13, -19)):
        d.ellipse([cx - r, base - 60 + dy - r, cx + r, base - 60 + dy + r],
                  fill=(120, 124, 140))
    d.rectangle([x, base, x + w, y + h], fill=(16, 20, 36))


def draw():
    from PIL import Image, ImageDraw
    img = Image.new("RGB", (W, H), CREAM)
    d = ImageDraw.Draw(img, "RGBA")

    # ---------- masthead ----------
    d.rectangle([0, 0, W, 92], fill=NAVY)
    d.rectangle([0, 84, W, 92], fill=NAVY2)
    d.rectangle([0, 92, W, 96], fill=GOLD)
    d.text((26, 10), "THE WORLD ON SUNDAY", font=font(SERIF_B, 42), fill=(252, 249, 240))
    d.text((28, 58), "Sunday 6 December 2026  ·  38 stories  ·  six continents  ·  final results  ·  every source named",
           font=font(SANS_B, 15), fill=(196, 208, 232))
    d.rounded_rectangle([W - 164, 12, W - 26, 80], 8, fill=CRIMSON)
    d.text((W - 95, 20), "6 DEC", font=font(SANS_B, 25), fill=(255, 255, 255), anchor="ma")
    d.text((W - 95, 49), "2026", font=font(SANS_B, 19), fill=(255, 220, 220), anchor="ma")

    # ---------- lead row ----------
    lead_x, lead_y, lead_w, lead_h = 24, 108, 552, 158
    d.rounded_rectangle([lead_x, lead_y, lead_x + lead_w, lead_y + lead_h], 8,
                        fill=CARD, outline=RULE, width=1)
    d.rectangle([lead_x, lead_y, lead_x + lead_w, lead_y + 7], fill=CRIMSON)
    d.text((lead_x + 16, lead_y + 13), "LEAD STORY  ·  ASIA  ·  6 DEC, BEFORE DAWN",
           font=font(SANS_B, 11.5), fill=CRIMSON)
    ly = lead_y + 31
    for ln in wrap(d, "Israeli strike kills Hamas military chief in Gaza City",
                   font(SERIF_B, 21), lead_w - 176):
        d.text((lead_x + 16, ly), ln, font=font(SERIF_B, 21), fill=INK)
        ly += 24
    lead_sum = ("Nafez Sbeih, head of Hamas's armed wing, and three commanders were killed "
                "before dawn on Sunday. Six people died, including two children; Hamas "
                "confirmed the deaths.")
    for ln in wrap(d, lead_sum, font(SANS, 11.5), lead_w - 176):
        d.text((lead_x + 16, ly + 3), ln, font=font(SANS, 11.5), fill=(52, 54, 60))
        ly += 14
    d.text((lead_x + 16, lead_y + lead_h - 19), "Source: Reuters / AP  ·  Story 1 below",
           font=font(SANS_B, 10.5), fill=GRAY)
    draw_skyline(d, lead_x + lead_w - 148, lead_y + 38, 124, 96)
    d.text((lead_x + lead_w - 86, lead_y + 142), "Gaza City, pre-dawn",
           font=font(SANS_B, 10.5), fill=GRAY, anchor="ma")

    # numbers chart
    nx, ny, nw = lead_x + lead_w + 16, lead_y, W - 24 - (lead_x + lead_w + 16)
    d.rounded_rectangle([nx, ny, nx + nw, ny + lead_h], 8,
                        fill=CARD, outline=RULE, width=1)
    d.rectangle([nx, ny, nx + nw, ny + 7], fill=NAVY)
    d.text((nx + 14, ny + 12), "THE DAY IN NUMBERS", font=font(SANS_B, 13.5), fill=NAVY)
    d.text((nx + 14, ny + 29), "final reported death tolls in today's stories", font=font(SANS, 10.5), fill=GRAY)
    maxv = max(v for _, v, _ in NUMBERS)
    bar_max = nw - 150 - 36
    by = ny + 46
    for label, v, col in NUMBERS:
        d.text((nx + 14, by), label, font=font(SANS, 11), fill=INK)
        bw = max(8, int(bar_max * v / maxv))
        d.rounded_rectangle([nx + 150, by + 1, nx + 150 + bw, by + 12], 3, fill=col)
        d.text((nx + 156 + bw, by), str(v), font=font(SANS_B, 11.5), fill=INK)
        by += 15.5
    d.text((nx + 14, ny + lead_h - 16), MARKETS, font=font(SANS_B, 9.5), fill=NAVY)

    # ---------- map strip + F1 ----------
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
    lc, lr = LEAD_MARK
    px_, py_ = gx + lc * cw + 2.2, gy + lr * ch + 2.2
    d.ellipse([px_ - 8, py_ - 8, px_ + 8, py_ + 8], outline=CRIMSON, width=2)
    d.text((34, my + mh - 18), "Where today's stories happened — ring marks the lead story (Gaza)",
           font=font(SANS_B, 10.5), fill=NAVY)

    fx, fw = 656, W - 24 - 656
    d.rounded_rectangle([fx, my, fx + fw, my + mh], 8, fill=CARD,
                        outline=RULE, width=1)
    d.rectangle([fx, my, fx + fw, my + 7], fill=SEC["ASIA"])
    d.text((fx + 12, my + 11), "F1 ABU DHABI FINALE · FINAL GAPS (s)", font=font(SANS_B, 12), fill=INK)
    fy = my + 29
    for label, gap in F1_ROWS:
        d.text((fx + 12, fy), label, font=font(SANS, 10), fill=INK)
        bw = 6 + int(74 * gap / 13.790)
        d.rounded_rectangle([fx + 216, fy + 1, fx + 216 + bw, fy + 9], 2,
                            fill=SEC["ASIA"] if gap == 0 else (150, 178, 200))
        d.text((fx + 221 + bw, fy), "WIN" if gap == 0 else f"+{gap:.3f}",
               font=font(SANS_B, 9.5), fill=INK)
        fy += 11
    for i, ln in enumerate(F1_FOOT):
        d.text((fx + 12, fy + 1 + i * 10), ln, font=font(SANS_B, 8.5), fill=NAVY)

    # ---------- stories: flowing 4 columns ----------
    top, bottom = 380, 996
    col_w = 233
    col_x = [24, 271, 518, 765]
    head_f, sum_f, src_f, ban_f = font(SANS_B, 12), font(SANS, 9.5), font(SANS_B, 8.5), font(SANS_B, 11.5)
    text_w = col_w - 26

    def story_height(head, summ):
        hl = len(wrap(d, head, head_f, text_w))
        sl = len(wrap(d, summ, sum_f, text_w))
        return hl * 12.5 + sl * 10.5 + 9.5

    blocks = []
    num = 0
    for sec, _col in SECTIONS:
        items = [s for s in STORIES if s[0] == sec]
        blocks.append(("banner", sec, len(items)))
        for s in items:
            num += 1
            blocks.append(("story", num, s))

    col = 0
    y = top
    for blk in blocks:
        if blk[0] == "banner":
            sec, cnt = blk[1], blk[2]
            first = next(s for s in STORIES if s[0] == sec)
            need = 22 + story_height(first[1], first[2])
            if y + need > bottom and col < 3:
                col += 1
                y = top
            x = col_x[col]
            d.rounded_rectangle([x, y, x + col_w, y + 20], 4, fill=SEC[sec])
            d.text((x + 9, y + 3.5), sec, font=ban_f, fill=(255, 255, 255))
            d.text((x + col_w - 9, y + 4), f"{cnt}", font=font(SANS_B, 10.5),
                   fill=(255, 255, 255), anchor="ra")
            y += 22
        else:
            _, n, s = blk
            sec, head, summ, src, flag = s
            h = story_height(head, summ)
            if y + h > bottom and col < 3:
                col += 1
                y = top
                x = col_x[col]
                d.rounded_rectangle([x, y, x + col_w, y + 20], 4, fill=SEC[sec])
                d.text((x + 9, y + 3.5), sec + " (cont.)", font=ban_f, fill=(255, 255, 255))
                y += 22
            x = col_x[col]
            d.ellipse([x + 1, y + 1, x + 19, y + 19], fill=SEC[sec])
            d.text((x + 10, y + 4), str(n), font=font(SANS_B, 9.5),
                   fill=(255, 255, 255), anchor="ma")
            ty = y
            for ln in wrap(d, head, head_f, text_w):
                d.text((x + 25, ty), ln, font=head_f, fill=INK)
                ty += 12.5
            for ln in wrap(d, summ, sum_f, text_w):
                d.text((x + 25, ty), ln, font=sum_f, fill=(64, 66, 72))
                ty += 10.5
            tagtxt = src + (" · CLAIM" if flag else "")
            d.text((x + 25, ty + 1), tagtxt, font=src_f,
                   fill=CRIMSON if flag else SEC[sec])
            y += h + 1
    assert col == 3 and y <= bottom, f"layout overflow: col={col} y={y}"

    # ---------- footer ----------
    d.line([(24, 996), (W - 24, 996)], fill=(190, 182, 160), width=1)
    d.text((24, 1001),
           "Date check: 6 December 2026 was a Sunday. Weekend events carried for Sunday "
           "developments are tagged Sat/Fri; CLAIM marks an unverified claim.",
           font=font(SANS, 9.5), fill=GRAY)
    d.text((24, 1013), "Drawn entirely by program — no photographs.  ·  make.fun · news-image-20261206",
           font=font(SANS_B, 9.5), fill=NAVY)

    img = paper_texture(img)
    img = img.quantize(colors=256, method=Image.Quantize.MEDIANCUT,
                       dither=Image.Dither.NONE)
    img.save(SHIP, optimize=True, compress_level=9)
    print("wrote entry.png")


def png_size(head):
    """(width, height) from a PNG IHDR, else None."""
    if len(head) >= 24 and head[:8] == b"\x89PNG\r\n\x1a\n" and head[12:16] == b"IHDR":
        return struct.unpack(">II", head[16:24])
    return None


def jpeg_size(head):
    """(width, height) from the first JPEG frame header, else None."""
    if len(head) < 3 or head[0] != 0xFF or head[1] != 0xD8 or head[2] != 0xFF:
        return None
    at = 2
    while at + 9 <= len(head) and head[at] == 0xFF:
        marker = head[at + 1]
        if marker == 0xFF:
            at += 1
        elif marker == 0x01 or 0xD0 <= marker <= 0xD8:
            at += 2
        elif 0xC0 <= marker <= 0xCF and marker not in (0xC4, 0xC8, 0xCC):
            height, width = struct.unpack(">HH", head[at + 5:at + 9])
            return width, height
        elif marker in (0xD9, 0xDA):
            return None
        else:
            at += 2 + struct.unpack(">H", head[at + 2:at + 4])[0]
    return None


def refusals(path):
    """Gate limits this picture is past, one line each (empty when valid)."""
    nbytes = os.path.getsize(path)
    with open(path, "rb") as fh:
        head = fh.read(min(nbytes, 4 * 1024 * 1024))
    size = png_size(head) or jpeg_size(head)
    found = []
    if nbytes > MAX_BYTES:
        found.append(f"picture cap: entry.png is {nbytes:,} bytes (max {MAX_BYTES:,})")
    if size is None:
        found.append("picture: entry.png is neither a PNG nor a JPEG whose size can be read")
    elif size[0] > 1024 or size[1] > 1024:
        found.append(f"picture cap: entry.png is {size[0]}x{size[1]} pixels (max 1024x1024)")
    return found


def main():
    if "--draw" in sys.argv:
        draw()
        return
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    shutil.copyfile(SHIP, os.path.join(out_dir, "entry.png"))
    bad = refusals(SHIP)
    if bad:
        print(f"main.py: copied entry.png, but the gate refuses it ({len(bad)} "
              f"{'reason' if len(bad) == 1 else 'reasons'}):", file=sys.stderr)
        for line in bad:
            print(f"  {line}", file=sys.stderr)


if __name__ == "__main__":
    main()
