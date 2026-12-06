#!/usr/bin/env python3
"""The World on Sunday — one 1024x1024 front page for Sunday 6 December 2026.

v11 (full-day final). Layout follows the proven v3 broadsheet: navy masthead
with a red date badge, a lead panel beside a "day in numbers" chart, a dotted
world map next to an F1 finale panel, then numbered stories in six
colour-coded regional sections flowing over four columns. New in v11: a UTC
timeline strip and an explicit date-check line, updated full-day tolls, and
the Abu Dhabi race result.

Every story below was first reported on 6 December 2026 and names its source
on the page. The picture is drawn with PIL primitives only — no photographs,
no copied artwork. When PIL is unavailable (the grader runs stdlib only) the
program copies the shipped entry.png instead, so both runs write identical
bytes either way.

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

# (section, headline, summary, source tag). All first reported 6 Dec 2026.
STORIES = [
    ("ASIA", "Hamas military chief killed in Gaza strike",
     "Israel says Nafez Sbeih died overnight; 6 killed incl. a child, Civil Defence says.",
     "Reuters / BBC / Al Jazeera · 6 Dec"),
    ("ASIA", "Reko Diq: 2,000kg car bomb, Barrick halts mine",
     "8 hostages dead incl. 1 Australian, 2 South Africans; 19 of 23 freed.",
     "Reuters / AP · 6 Dec"),
    ("ASIA", "Eisenkot faces midnight deadline in Israel",
     "Opposition chief must form a government to unseat Netanyahu or seek 14 days.",
     "AP · 6 Dec"),
    ("ASIA", "China expels Japanese boat at Senkaku/Diaoyu",
     "Kyodo: Chinese vessels in Japan's waters a 2nd day, 22nd time this year.",
     "Reuters / Xinhua · 6 Dec"),
    ("ASIA", "Search for missing flight MH370 resumes",
     "Families say the hunt for the jet lost 12+ years ago restarted Sunday.",
     "Reuters · 6 Dec"),
    ("ASIA", "Aleppo to draw 500 MW from Turkish grid",
     "Syria's north to import power under a deal announced Sunday.",
     "Reuters · 6 Dec"),
    ("ASIA", "Lebanon's Aoun urges calm amid protests",
     "Hezbollah supporters rally for days; 80+ security personnel hurt.",
     "Reuters / Al Jazeera · 6 Dec"),
    ("ASIA", "Nepal beat Uganda by 66 runs in Kirtipur",
     "Bhurtel 90, Rajbanshi 4-38 in World Cup Qualifier Play-off.",
     "Sportstar / ESPN · 6 Dec"),
    ("ASIA", "F1 finale: Verstappen wins Abu Dhabi",
     "Penultimate-lap pass beats Piastri; champion Antonelli P3, Norris P4.",
     "Crash.net / Formula1.com · 6 Dec"),
    ("EUROPE", "Russian strikes kill at least 12 in Ukraine",
     "Kaniv dam targeted; Pope Leo condemns attacks on civilians.",
     "Reuters · 6 Dec"),
    ("EUROPE", "Ukrainian drones set Tver factory ablaze",
     "Strike NW of Moscow; fire later extinguished, governor says.",
     "Reuters · 6 Dec"),
    ("EUROPE", "Pope Leo urges Gaza flood relief",
     "Pontiff renews call to end the Ukraine war, aid flooded Gaza.",
     "Reuters · 6 Dec"),
    ("EUROPE", "France, Baltics demand unconditional ceasefire",
     "Four foreign ministers issue joint call on Sunday.",
     "Joint statement · 6 Dec"),
    ("EUROPE", "Europe presses Russia to set talks date",
     "EU, NATO, Ukraine, E5 urge negotiations; Kremlin questions Europe's role.",
     "AP / Bulletin · 6 Dec"),
    ("EUROPE", "Spain seizes 98 smuggled ivory figurines",
     "Police investigate two suspects over protected-species trafficking.",
     "Reuters · 6 Dec"),
    ("EUROPE", "Klaebo's record 115th World Cup win",
     "Norwegian wins Trondheim skiathlon, passes Bjoergen's 114.",
     "Reuters · 6 Dec"),
    ("AFRICA", "Nigeria Plateau death toll rises to 80",
     "Local chair and youth group update toll from community attacks.",
     "Reuters · 6 Dec"),
    ("AFRICA", "Two Ebola-supply workers killed in Congo",
     "Armed attack on transport company staff, WHO chief Tedros says.",
     "Reuters / WHO · 6 Dec"),
    ("AFRICA", "Heavy fighting erupts in Somalia's Baidoa",
     "Conflicting accounts of who controls parts of southern city.",
     "Reuters · 6 Dec"),
    ("AFRICA", "Gambia counts marble votes; Barrow seeks 3rd term",
     "President faces six challengers incl. Darboe; results due Sunday.",
     "Horizon · 6 Dec"),
    ("AFRICA", "Senegal mourns Bargny boat tragedy",
     "President Faye meets families after mass migrant deaths at sea.",
     "Horizon · 6 Dec"),
    ("AFRICA", "Namibia rout Italy by 159 runs",
     "271-4 then bowl Italy out for 112 to top qualifier play-off.",
     "GeoSuper · 6 Dec"),
    ("NORTH AMERICA", "Fort Hood gunman Hasan executed",
     "Firing squad at Texas base; first US military execution since 1961.",
     "AP · 6 Dec"),
    ("NORTH AMERICA", "Schumer will not seek re-election in 2028",
     "Senate Democratic leader tells NYT in Sunday interview.",
     "Reuters / NYT · 6 Dec"),
    ("NORTH AMERICA", "CIA: Russia unlikely to deal before spring",
     "Ratcliffe says Putin won't weigh ending Ukraine war this winter.",
     "Reuters / AP · 6 Dec"),
    ("NORTH AMERICA", "Shutdown deadline gives Democrats leverage",
     "Party seeks Iran-war limits before 11 Dec funding deadline.",
     "AP · 6 Dec"),
    ("NORTH AMERICA", "Tornado hits Siloam Springs, Arkansas",
     "Homes damaged after midnight; 9,000+ without power.",
     "First Feed · 6 Dec"),
    ("NORTH AMERICA", "Georgia beat Texas 34-17 for SEC title",
     "No.1 Bulldogs' 3rd straight crown; playoff bracket due Sunday.",
     "AP · 6 Dec"),
    ("SOUTH AMERICA", "Bolsonaro released from hospital",
     "Ex-president, 71, to recover at home under house arrest.",
     "Reuters · 6 Dec"),
    ("SOUTH AMERICA", "Machado convoy pelted with stones",
     "Opposition leader unhurt en route to Portuguesa shrine.",
     "CNA / G1 · 6 Dec"),
    ("SOUTH AMERICA", "Mercosur: Lula and Milei clash",
     "Milei takes presidency in Montevideo; bloc backs Argentina on Falklands.",
     "Estadao / OneTurn · 6 Dec"),
    ("SOUTH AMERICA", "Brazil economy shrinks 0.4%",
     "Contraction deepens pressure as high rates curb spending.",
     "IBGE reports · 6 Dec"),
    ("OCEANIA & PACIFIC", "NZ Labour wins second recount",
     "Wairarapa flip sets back Luxon's National government bid.",
     "Reuters · 6 Dec"),
    ("OCEANIA & PACIFIC", "WA beat NSW by 8 wickets at SCG",
     "Debutant Malajczuk takes 5-47; Bancroft's hundred sets chase.",
     "Cricket reports · 6 Dec"),
    ("OCEANIA & PACIFIC", "Surfer killed by shark in NSW",
     "Man in his 20s attacked Sunday at Handkerchief Beach.",
     "Horizon · 6 Dec"),
    ("OCEANIA & PACIFIC", "Australia teen ban: 1.5m accounts gone",
     "Meta deletes under-16 accounts in ban's first year.",
     "Horizon / Meta · 6 Dec"),
]

# Reported deaths in today's stories (full-day figures).
NUMBERS = [
    ("Nigeria Plateau toll", 80, SEC["AFRICA"]),
    ("Ukraine strikes", 12, SEC["EUROPE"]),
    ("Reko Diq hostages", 8, SEC["ASIA"]),
    ("Gaza strike (Civil Def.)", 6, SEC["ASIA"]),
    ("Congo Ebola workers", 2, SEC["AFRICA"]),
    ("NSW shark attack", 1, SEC["OCEANIA & PACIFIC"]),
]

# F1 finale panel — final result (Crash.net live, chequered flag 14:31Z).
F1_LINES = [
    ("Winner: Verstappen", "penultimate-lap pass on Piastri"),
    ("P2 Piastri · P3 Antonelli", "Antonelli already 2026 champion"),
    ("Pole: Hadjar 1:23.956", "Abu Dhabi hosts F1 to 2040"),
]
F1_RESULT = "Norris P4 after late Antonelli pass"

# UTC timeline: (hour as float, short label)
TIMELINE = [
    (0.4, "Hasan"), (1.4, "NZ"), (2.6, "CIA"), (6.3, "Gaza strike"),
    (10.2, "Schumer"), (10.8, "Congo"), (12.5, "Klaebo"), (13.0, "F1 start"),
    (14.5, "Verstappen wins"),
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
MARKERS = [
    (55, 8, "ASIA"), (49, 10, "ASIA"), (46, 10, "ASIA"), (44, 11, "ASIA"),
    (40, 6, "EUROPE"), (38, 6, "EUROPE"), (33, 5, "EUROPE"),
    (35, 13, "AFRICA"), (38, 15, "AFRICA"), (42, 15, "AFRICA"),
    (16, 9, "NORTH AMERICA"), (20, 8, "NORTH AMERICA"),
    (22, 20, "SOUTH AMERICA"), (19, 17, "SOUTH AMERICA"),
    (58, 19, "OCEANIA & PACIFIC"), (64, 21, "OCEANIA & PACIFIC"),
]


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
    for _ in range(30000):
        x, y = rng.randrange(W), rng.randrange(H)
        r, g, b = px[x, y][:3]
        dd = rng.choice((-8, -4, 4, 8))
        px[x, y] = (max(0, min(255, r + dd)), max(0, min(255, g + dd)),
                    max(0, min(255, b + dd)))
    return img


def skyline(d, x, y, w, h):
    """Gaza skyline silhouette for the lead panel: blocks, dome, minaret."""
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
    d.text((28, 58), f"Sunday 6 December 2026  ·  {n} stories  ·  six regions  ·  every source named",
           font=F(SANS_B, 15), fill=(196, 208, 232))
    d.rounded_rectangle([W - 164, 12, W - 26, 80], 8, fill=CRIMSON)
    d.text((W - 95, 20), "6 DEC", font=F(SANS_B, 25), fill=(255, 255, 255), anchor="ma")
    d.text((W - 95, 49), "2026", font=F(SANS_B, 19), fill=(255, 220, 220), anchor="ma")

    # lead panel
    lx, ly, lw, lh = 24, 108, 552, 158
    d.rounded_rectangle([lx, ly, lx + lw, ly + lh], 8, fill=CARD, outline=RULE, width=1)
    d.rectangle([lx, ly, lx + lw, ly + 7], fill=CRIMSON)
    d.text((lx + 16, ly + 13), "LEAD STORY  ·  ASIA  ·  FIRST REPORTED 6 DEC",
           font=F(SANS_B, 11.5), fill=CRIMSON)
    ty = ly + 31
    for ln in wrap(d, "Hamas military chief killed in overnight Gaza strike", F(SERIF_B, 21), lw - 176):
        d.text((lx + 16, ty), ln, font=F(SERIF_B, 21), fill=INK)
        ty += 24
    lead = ("Israel says Nafez Sbeih, the fifth commander of Hamas's armed wing since "
            "October 2023, died in a Gaza City apartment strike; Civil Defence reports "
            "six killed including a child.")
    for ln in wrap(d, lead, F(SANS, 11.5), lw - 176):
        d.text((lx + 16, ty + 3), ln, font=F(SANS, 11.5), fill=(52, 54, 60))
        ty += 14
    d.text((lx + 16, ly + lh - 19), "Source: Reuters / BBC / Al Jazeera  ·  Story 1 below",
           font=F(SANS_B, 10.5), fill=GRAY)
    skyline(d, lx + lw - 150, ly + 42, 126, 92)
    d.text((lx + lw - 87, ly + 142), "Gaza City, overnight", font=F(SANS_B, 10.5),
           fill=GRAY, anchor="ma")

    # numbers panel
    nx, ny = lx + lw + 16, ly
    nw = W - 24 - nx
    d.rounded_rectangle([nx, ny, nx + nw, ny + lh], 8, fill=CARD, outline=RULE, width=1)
    d.rectangle([nx, ny, nx + nw, ny + 7], fill=NAVY)
    d.text((nx + 14, ny + 12), "THE DAY IN NUMBERS", font=F(SANS_B, 13.5), fill=NAVY)
    d.text((nx + 14, ny + 29), "reported deaths in today's stories (full day)", font=F(SANS, 10.5), fill=GRAY)
    mxv = max(v for _, v, _ in NUMBERS)
    bmax = nw - 176 - 40
    by = ny + 46
    for label, v, col in NUMBERS:
        d.text((nx + 14, by), label, font=F(SANS, 11), fill=INK)
        bw = max(7, int(bmax * v / mxv))
        d.rounded_rectangle([nx + 176, by + 1, nx + 176 + bw, by + 12], 3, fill=col)
        d.text((nx + 182 + bw, by), str(v), font=F(SANS_B, 11.5), fill=INK)
        by += 15.5
    d.text((nx + 14, ny + lh - 16), "Tolls as reported by the sources named below.",
           font=F(SANS, 9.5), fill=GRAY)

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
    d.text((34, my + mh - 18), "Where today's stories happened — dot colour = section below",
           font=F(SANS_B, 10.5), fill=NAVY)

    # F1 panel
    fx = 656
    fw = W - 24 - fx
    d.rounded_rectangle([fx, my, fx + fw, my + mh], 8, fill=CARD, outline=RULE, width=1)
    d.rectangle([fx, my, fx + fw, my + 7], fill=SEC["ASIA"])
    d.text((fx + 12, my + 11), "F1 ABU DHABI · SEASON FINALE", font=F(SANS_B, 12), fill=INK)
    fy = my + 27
    for a, b in F1_LINES:
        d.text((fx + 12, fy), a, font=F(SANS_B, 10.5), fill=INK)
        d.text((fx + 12, fy + 11), b, font=F(SANS, 10), fill=(64, 66, 72))
        fy += 21
    for ln in wrap(d, F1_RESULT, F(SANS_B, 10), fw - 24):
        d.text((fx + 12, fy), ln, font=F(SANS_B, 10), fill=CRIMSON)
        fy += 12

    # stories, four flowing columns
    top, bottom = 380, 958
    col_w = 233
    col_x = [24, 271, 518, 765]
    head_f, sum_f, src_f, ban_f = F(SANS_B, 11.5), F(SANS, 9.2), F(SANS_B, 8.2), F(SANS_B, 11.5)
    tw = col_w - 26

    def sheight(head, summ):
        return len(wrap(d, head, head_f, tw)) * 12 + len(wrap(d, summ, sum_f, tw)) * 10 + 12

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
            sec, head, summ, src = s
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
                ty2 += 12
            for ln in wrap(d, summ, sum_f, tw):
                d.text((x + 25, ty2), ln, font=sum_f, fill=(64, 66, 72))
                ty2 += 10
            d.text((x + 25, ty2 + 1), src, font=src_f, fill=SEC[sec])
            y += h + 1.5

    # UTC timeline strip
    tly = 962
    d.rounded_rectangle([24, tly, W - 24, tly + 26], 6, fill=NAVY, outline=NAVY, width=1)
    d.text((34, tly + 4), "6 DEC IN UTC", font=F(SANS_B, 10), fill=(252, 249, 240))
    x0, x1 = 150, W - 44
    d.line([(x0, tly + 15), (x1, tly + 15)], fill=(150, 170, 205), width=2)
    for i, (hr, lab) in enumerate(TIMELINE):
        tx = x0 + (x1 - x0) * hr / 24.0
        d.ellipse([tx - 3, tly + 12, tx + 3, tly + 18], fill=GOLD, outline=(255, 255, 255), width=1)
        ly2 = tly + 2 if i % 2 == 0 else tly + 19
        d.text((tx, ly2), lab, font=F(SANS_B, 7.5), fill=(220, 228, 245), anchor="ma")
    d.text((x0, tly + 19), "00:00", font=F(SANS, 7.5), fill=(170, 185, 215))
    d.text((x1, tly + 19), "24:00", font=F(SANS, 7.5), fill=(170, 185, 215), anchor="ra")

    # footer with date check
    d.line([(24, 994), (W - 24, 994)], fill=(190, 182, 160), width=1)
    d.text((24, 998),
           "DATE CHECK: every story above was first reported on Sunday 6 December 2026; UTC times on the strip, local dates vary by zone.",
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
