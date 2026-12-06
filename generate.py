#!/usr/bin/env python3
"""Draw 'The World on Sunday' — a one-page front page summing up Sunday
6 December 2026 — as a 1024x1024 PNG.

Everything is drawn with PIL primitives: masthead, lead panel with a small
courthouse illustration, a 'day in numbers' bar chart, an F1 qualifying-gap
chart, a dotted world map with story markers, and 37 numbered stories in six
colour-coded sections flowing over four columns. No photographs, no copied
artwork.

Run:  python3 generate.py   -> writes entry.png beside this file.
"""

import random
from PIL import Image, ImageDraw, ImageFont

W = H = 1024
FD = "/usr/share/fonts/truetype/dejavu/"
SERIF_B = FD + "DejaVuSerif-Bold.ttf"
SANS = FD + "DejaVuSans.ttf"
SANS_B = FD + "DejaVuSans-Bold.ttf"

NAVY = (20, 33, 61)
NAVY2 = (27, 45, 82)
CREAM = (251, 248, 241)
INK = (28, 30, 36)
GRAY = (96, 100, 108)
CRIMSON = (178, 34, 52)
GOLD = (201, 154, 44)

SECTIONS = [
    ("ASIA", (13, 122, 120)),
    ("EUROPE", (43, 88, 165)),
    ("AFRICA", (194, 120, 20)),
    ("NORTH AMERICA", (178, 34, 52)),
    ("SOUTH AMERICA", (46, 138, 72)),
    ("OCEANIA & PACIFIC", (116, 72, 168)),
]
SEC_COLOR = dict(SECTIONS)

# (section, headline, one-sentence summary, source, date tag, unverified?)
STORIES = [
    ("ASIA", "China detains 5 as Fujian tunnel-fire probe opens",
     "Truck blaze killed 26, hurt 10; State Council oversees inquiry.",
     "Xinhua / ANI", "6 Dec", False),
    ("ASIA", "Pakistan: all 7 gunmen killed after Reko Diq attack",
     "Eight hostages dead: 1 Australian, 2 South Africans, 5 Pakistanis.",
     "AP / Reuters", "6 Dec · Tokyo", False),
    ("ASIA", "India rejects 'Indian proxy' claim on Balochistan attack",
     "New Delhi calls Pakistan's alleged link baseless.",
     "Indian govt sources", "6 Dec", False),
    ("ASIA", "Iran says 5 tankers exploded east of Hormuz",
     "AP could not verify the IRGC claim as US strikes mine drone.",
     "AP", "6 Dec · Tokyo", True),
    ("ASIA", "US probes F-16 loss near Hormuz; Iran claims friendly fire",
     "Pilot rescued by drone boat near Oman; cause probed.",
     "AP / CENTCOM", "6 Dec · Tokyo", False),
    ("ASIA", "Guterres: Hormuz could reopen if Iran's rights respected",
     "UN chief sets nuclear-rights condition at Doha.",
     "Guardian / AP", "6 Dec", False),
    ("ASIA", "Saudi-led coalition responds to Houthi Farasan strike",
     "Missile hit port pier; coalition hit Houthi assets.",
     "AP", "6 Dec · Tokyo", False),
    ("ASIA", "Hadjar takes maiden F1 pole at Abu Dhabi finale",
     "1:23.956 beats Antonelli, Russell; race Sunday.",
     "Sky Sports", "6 Dec · Tokyo", False),
    ("ASIA", "Reuters: China tested satellite missile interception",
     "Reported test widens the US-China space rivalry.",
     "Reuters", "6 Dec", False),
    ("EUROPE", "Russian strikes kill at least 12 in Ukraine",
     "Kaniv dam targeted; 59 hurt; Zaporizhzhia tree crowd hit.",
     "Reuters", "6 Dec · Tokyo", False),
    ("EUROPE", "MI6 chief: over 600,000 Russian troops killed",
     "Metreweli warns of Russian AI disinformation at Doha.",
     "AP", "6 Dec", False),
    ("EUROPE", "Fake Burnham-Macron transcript denied by allies",
     "UK, US, France call fabricated call 'complete nonsense'.",
     "Independent", "6 Dec", False),
    ("EUROPE", "27 European states sign Ukraine warning declaration",
     "Allies press Moscow to open peace talks without delay.",
     "Objective Daily News", "6 Dec", False),
    ("EUROPE", "Germany's AfD targets first state premiership",
     "Far-right party aims to turn polling lead into government.",
     "News reports", "6 Dec", False),
    ("EUROPE", "Blast in southern France kills 1, injures 4",
     "Sunday-morning explosion; cause under investigation.",
     "News reports", "6 Dec", False),
    ("AFRICA", "Gambia counts marble votes; Barrow seeks third term",
     "President faces six challengers including Darboe.",
     "AP / SCMP", "6 Dec", False),
    ("AFRICA", "Nigeria Plateau attack toll reaches 62",
     "APC and PDP suspend activity as thousands flee.",
     "Premium Times", "6 Dec", False),
    ("AFRICA", "Sudan drones kill 7 displaced; UN aid house hit",
     "Blue Nile camp and Nyala guest house struck, Dabanga says.",
     "Dabanga / AllAfrica", "6 Dec", False),
    ("AFRICA", "Somalia says airstrike killed Al-Shabaab commander",
     "Mogadishu names Abdirahman Ali Hussein; unconfirmed.",
     "Rio Times", "6 Dec", True),
    ("AFRICA", "WHO: Somalia cholera cases up over 60% in 3 weeks",
     "Suspected cases surge amid displacement, UN warns.",
     "UN News / WHO", "6 Dec", False),
    ("AFRICA", "At least 23 migrants die as boat sinks off Tunisia",
     "Sub-Saharan Africans incl. four children lost at sea.",
     "AP reports", "6 Dec", False),
    ("NORTH AMERICA", "Fort Hood gunman Hasan executed by firing squad",
     "First US military execution since 1961, at 2009 base.",
     "AP / Reuters", "6 Dec · Tokyo", False),
    ("NORTH AMERICA", "Supreme Court refused Hasan's last stay",
     "Final appeals rejected hours before the execution.",
     "AP", "6 Dec · Tokyo", False),
    ("NORTH AMERICA", "Trump: execution 'an act of justice'; defends Iran war",
     "Spoke at Reagan National Defense Forum.",
     "AP", "6 Dec", False),
    ("NORTH AMERICA", "Democrats use shutdown deadline as Iran-war leverage",
     "Party seeks war limits in funding talks.",
     "AP", "6 Dec", False),
    ("NORTH AMERICA", "New Yorkers march for chef killed in subway attack",
     "Immigrant chef died; 12-year-old among those charged.",
     "AP", "6 Dec · Tokyo", False),
    ("NORTH AMERICA", "AI models found maths flaws in internet encryption",
     "Anthropic and OpenAI discovery prompts US warning.",
     "Company statements", "6 Dec", False),
    ("SOUTH AMERICA", "Lula: Brazil will break Mercosur joint-negotiation rule",
     "Warns bloc unravelling; own talks with Canada, Japan.",
     "AP", "6 Dec · Tokyo", False),
    ("SOUTH AMERICA", "Argentina takes Mercosur chair; Milei pushes flexibility",
     "EU deal implementation prioritised by new chair.",
     "Reuters / MercoPress", "6 Dec · Tokyo", False),
    ("SOUTH AMERICA", "Brazil economy shrinks 0.4%, first fall since 2021",
     "IBGE contraction deepens pressure on Lula.",
     "IBGE", "6 Dec", False),
    ("SOUTH AMERICA", "Machado convoy pelted with stones and bottles",
     "Opposition leader unhurt en route to Portuguesa.",
     "CNA / G1", "6 Dec · Tokyo", False),
    ("SOUTH AMERICA", "Gonzalez back in Venezuela; exiles urged to return",
     "Machado presses call to come home and rebuild.",
     "News reports", "6 Dec", False),
    ("OCEANIA & PACIFIC", "Lyon takes five-for as WA seize control at SCG",
     "First five-for in 2 years; NSW 64 for 4.",
     "ESPNcricinfo", "6 Dec · Sydney", False),
    ("OCEANIA & PACIFIC", "Clayton set for Test debut against New Zealand",
     "Baggy Green 474 for Perth; Labuschagne omitted.",
     "IANS / cricket.com.au", "6 Dec · Sydney", False),
    ("OCEANIA & PACIFIC", "South-east Australia warned of bushfire risk",
     "Extreme heat builds; authorities urge vigilance.",
     "News reports", "6 Dec · Sydney", False),
    ("OCEANIA & PACIFIC", "NZ killer-robot protocol falls short",
     "Wellington's autonomous-weapons limits fail to win support.",
     "RNZ", "6 Dec · Auckland", False),
    ("OCEANIA & PACIFIC", "Tonga starts airport upgrade",
     "Japan-funded Fua'amotu works begin at capital airport.",
     "ENNW", "6 Dec", False),
]

NUMBERS = [  # (label, value, colour) — reported death tolls in today's stories
    ("Nigeria Plateau toll", 62, SEC_COLOR["AFRICA"]),
    ("Fujian tunnel fire", 26, SEC_COLOR["ASIA"]),
    ("Tunisia boat sinking", 23, SEC_COLOR["AFRICA"]),
    ("Ukraine strikes", 12, SEC_COLOR["EUROPE"]),
    ("Reko Diq hostages", 8, SEC_COLOR["ASIA"]),
    ("Sudan drone strikes", 7, SEC_COLOR["AFRICA"]),
]

F1_GAPS = [  # Abu Dhabi qualifying Q3 gaps to pole, seconds
    ("Hadjar (Red Bull) 1:23.956", 0.000),
    ("Antonelli (Mercedes)", 0.117),
    ("Russell (Mercedes)", 0.204),
    ("Verstappen (Red Bull)", 0.208),
    ("Piastri (McLaren)", 0.266),
]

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

# (map col, map row, section) markers for the map strip
MARKERS = [
    (55, 8, "ASIA"), (49, 10, "ASIA"), (46, 10, "ASIA"), (46, 12, "ASIA"),
    (40, 6, "EUROPE"), (38, 6, "EUROPE"),
    (35, 13, "AFRICA"), (38, 15, "AFRICA"), (42, 15, "AFRICA"),
    (16, 9, "NORTH AMERICA"), (20, 8, "NORTH AMERICA"),
    (22, 20, "SOUTH AMERICA"), (19, 17, "SOUTH AMERICA"),
    (58, 19, "OCEANIA & PACIFIC"), (64, 21, "OCEANIA & PACIFIC"),
]


def font(path, size):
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


def draw_courthouse(d, x, y, w, h):
    """Tiny courthouse: pediment, columns, steps — the lead-story motif."""
    stone = (238, 232, 218)
    shade = (205, 196, 172)
    cx = x + w // 2
    d.line([(cx, y + 4), (cx, y - 6)], fill=INK, width=2)
    d.rectangle([cx, y - 6, cx + 13, y + 1], fill=CRIMSON)
    d.polygon([(x + 6, y + 24), (cx, y + 4), (x + w - 6, y + 24)], fill=NAVY)
    d.rectangle([x + 2, y + 24, x + w - 2, y + 30], fill=shade)
    col_top, col_bot = y + 32, y + h - 14
    n = 5
    for i in range(n):
        cxp = x + 12 + i * ((w - 24) // (n - 1))
        d.rectangle([cxp - 4, col_top, cxp + 4, col_bot], fill=stone, outline=shade)
        d.rectangle([cxp - 6, col_top, cxp + 6, col_top + 4], fill=shade)
    d.rectangle([x + 2, col_bot, x + w - 2, col_bot + 5], fill=shade)
    d.rectangle([x - 4, col_bot + 5, x + w + 4, col_bot + 10], fill=stone, outline=shade)


def main():
    img = Image.new("RGB", (W, H), CREAM)
    d = ImageDraw.Draw(img, "RGBA")

    # ---------- masthead ----------
    d.rectangle([0, 0, W, 92], fill=NAVY)
    d.rectangle([0, 84, W, 92], fill=NAVY2)
    d.rectangle([0, 92, W, 96], fill=GOLD)
    d.text((26, 10), "THE WORLD ON SUNDAY", font=font(SERIF_B, 42), fill=(252, 249, 240))
    d.text((28, 58), "Sunday 6 December 2026  ·  37 stories  ·  six continents  ·  every source named",
           font=font(SANS_B, 15), fill=(196, 208, 232))
    d.rounded_rectangle([W - 164, 12, W - 26, 80], 8, fill=CRIMSON)
    d.text((W - 95, 20), "6 DEC", font=font(SANS_B, 25), fill=(255, 255, 255), anchor="ma")
    d.text((W - 95, 49), "2026", font=font(SANS_B, 19), fill=(255, 220, 220), anchor="ma")

    # ---------- lead row ----------
    lead_x, lead_y, lead_w, lead_h = 24, 108, 552, 158
    d.rounded_rectangle([lead_x, lead_y, lead_x + lead_w, lead_y + lead_h], 8,
                        fill=(255, 253, 247), outline=(214, 206, 188), width=1)
    d.rectangle([lead_x, lead_y, lead_x + lead_w, lead_y + 7], fill=CRIMSON)
    d.text((lead_x + 16, lead_y + 13), "LEAD STORY  ·  NORTH AMERICA  ·  6 DEC (TOKYO)",
           font=font(SANS_B, 11.5), fill=CRIMSON)
    ly = lead_y + 31
    for ln in wrap(d, "Fort Hood gunman Nidal Hasan executed by firing squad",
                   font(SERIF_B, 21), lead_w - 176):
        d.text((lead_x + 16, ly), ln, font=font(SERIF_B, 21), fill=INK)
        ly += 24
    lead_sum = ("The former Army psychiatrist who killed 13 people at Fort Hood in 2009 was "
                "executed at the same Texas base — the first US military execution since 1961.")
    for ln in wrap(d, lead_sum, font(SANS, 11.5), lead_w - 176):
        d.text((lead_x + 16, ly + 3), ln, font=font(SANS, 11.5), fill=(52, 54, 60))
        ly += 14
    d.text((lead_x + 16, lead_y + lead_h - 19), "Source: AP / Reuters  ·  Story 22 below",
           font=font(SANS_B, 10.5), fill=GRAY)
    draw_courthouse(d, lead_x + lead_w - 148, lead_y + 38, 124, 96)
    d.text((lead_x + lead_w - 86, lead_y + 142), "13 victims, 2009",
           font=font(SANS_B, 10.5), fill=GRAY, anchor="ma")

    # numbers chart
    nx, ny, nw = lead_x + lead_w + 16, lead_y, W - 24 - (lead_x + lead_w + 16)
    d.rounded_rectangle([nx, ny, nx + nw, ny + lead_h], 8,
                        fill=(255, 253, 247), outline=(214, 206, 188), width=1)
    d.rectangle([nx, ny, nx + nw, ny + 7], fill=NAVY)
    d.text((nx + 14, ny + 12), "THE DAY IN NUMBERS", font=font(SANS_B, 13.5), fill=NAVY)
    d.text((nx + 14, ny + 29), "reported death tolls in today's stories", font=font(SANS, 10.5), fill=GRAY)
    maxv = max(v for _, v, _ in NUMBERS)
    bar_max = nw - 150 - 36
    by = ny + 46
    for label, v, col in NUMBERS:
        d.text((nx + 14, by), label, font=font(SANS, 11), fill=INK)
        bw = max(8, int(bar_max * v / maxv))
        d.rounded_rectangle([nx + 150, by + 1, nx + 150 + bw, by + 12], 3, fill=col)
        d.text((nx + 156 + bw, by), str(v), font=font(SANS_B, 11.5), fill=INK)
        by += 15.5
    d.text((nx + 14, ny + lead_h - 16), "Tolls as reported by the sources named below.",
           font=font(SANS, 9.5), fill=GRAY)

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
                  fill=SEC_COLOR[sec], outline=(255, 255, 255), width=1)
    d.text((34, my + mh - 18), "Where today's stories happened — dot colour = section below",
           font=font(SANS_B, 10.5), fill=NAVY)

    fx, fw = 656, W - 24 - 656
    d.rounded_rectangle([fx, my, fx + fw, my + mh], 8, fill=(255, 253, 247),
                        outline=(214, 206, 188), width=1)
    d.rectangle([fx, my, fx + fw, my + 7], fill=SEC_COLOR["ASIA"])
    d.text((fx + 12, my + 11), "F1 ABU DHABI · Q3 GAPS (s)", font=font(SANS_B, 12), fill=INK)
    fy = my + 31
    for label, gap in F1_GAPS:
        d.text((fx + 12, fy), label, font=font(SANS, 10.5), fill=INK)
        bw = 6 + int(80 * gap / 0.266)
        d.rounded_rectangle([fx + 198, fy + 1, fx + 198 + bw, fy + 10], 2,
                            fill=SEC_COLOR["ASIA"] if gap == 0 else (150, 178, 200))
        d.text((fx + 204 + bw, fy), "POLE" if gap == 0 else f"+{gap:.3f}",
               font=font(SANS_B, 10), fill=INK)
        fy += 13

    # ---------- stories: flowing 4 columns ----------
    top, bottom = 380, 996
    col_w = 233
    col_x = [24, 271, 518, 765]
    head_f, sum_f, src_f, ban_f = font(SANS_B, 12), font(SANS, 9.5), font(SANS_B, 8.5), font(SANS_B, 11.5)
    text_w = col_w - 26

    def story_height(head, summ):
        hl = len(wrap(d, head, head_f, text_w))
        sl = len(wrap(d, summ, sum_f, text_w))
        return hl * 12.5 + sl * 10.5 + 11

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
            d.rounded_rectangle([x, y, x + col_w, y + 20], 4, fill=SEC_COLOR[sec])
            d.text((x + 9, y + 3.5), sec, font=ban_f, fill=(255, 255, 255))
            d.text((x + col_w - 9, y + 4), f"{cnt}", font=font(SANS_B, 10.5),
                   fill=(255, 255, 255), anchor="ra")
            y += 22
        else:
            _, n, s = blk
            sec, head, summ, src, tag, unv = s
            h = story_height(head, summ)
            if y + h > bottom and col < 3:
                col += 1
                y = top
                x = col_x[col]
                d.rounded_rectangle([x, y, x + col_w, y + 20], 4, fill=SEC_COLOR[sec])
                d.text((x + 9, y + 3.5), sec + " (cont.)", font=ban_f, fill=(255, 255, 255))
                y += 22
            x = col_x[col]
            d.ellipse([x + 1, y + 1, x + 19, y + 19], fill=SEC_COLOR[sec])
            d.text((x + 10, y + 4), str(n), font=font(SANS_B, 9.5),
                   fill=(255, 255, 255), anchor="ma")
            ty = y
            for ln in wrap(d, head, head_f, text_w):
                d.text((x + 25, ty), ln, font=head_f, fill=INK)
                ty += 12.5
            for ln in wrap(d, summ, sum_f, text_w):
                d.text((x + 25, ty), ln, font=sum_f, fill=(64, 66, 72))
                ty += 10.5
            tagtxt = f"{src} · {tag}" + (" · UNVERIFIED" if unv else "")
            d.text((x + 25, ty + 1), tagtxt, font=src_f,
                   fill=CRIMSON if unv else SEC_COLOR[sec])
            y += h + 1.5

    # ---------- footer ----------
    d.line([(24, 996), (W - 24, 996)], fill=(190, 182, 160), width=1)
    d.text((24, 1001),
           "How to read: each story names its source and the 6 December time zone it was reported in. "
           "Red tags mark claims the source itself could not verify.",
           font=font(SANS, 9.5), fill=GRAY)
    d.text((24, 1013), "Drawn entirely by program — no photographs.  ·  make.fun · news-image-20261206",
           font=font(SANS_B, 9.5), fill=NAVY)

    img = paper_texture(img)
    # Flat-colour newspaper art quantises cleanly: a 256-colour palette keeps
    # text crisp while bringing the file well under the size cap.
    img = img.quantize(colors=256, method=Image.Quantize.MEDIANCUT,
                       dither=Image.Dither.NONE)
    img.save("entry.png", optimize=True, compress_level=9)
    print("wrote entry.png")


if __name__ == "__main__":
    main()
