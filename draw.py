#!/usr/bin/env python3
"""Draw the 6 December 2026 broadsheet front page (1024x1024 PNG).

Local build script (PIL). The shipped entrypoint main.py copies the
resulting entry.png, per the kit's simplest-entry form.
"""
import textwrap
from PIL import Image, ImageDraw, ImageFont

W = H = 1024
PAPER = (247, 242, 231)
INK = (26, 23, 18)
MUTED = (96, 88, 74)
RED = (163, 22, 33)
NAVY = (29, 53, 87)
TEAL = (23, 107, 115)
GOLD = (176, 124, 32)
RULE = (60, 54, 44)
BOXBG = (240, 233, 216)
BOXBG2 = (232, 236, 238)

FDIR = "/usr/share/fonts/truetype/noto/"
def font(name, size):
    return ImageFont.truetype(FDIR + name, size)

DISPLAY_BLACK = "NotoSerifDisplay-Black.ttf"
DISPLAY_BOLD = "NotoSerifDisplay-Bold.ttf"
SERIF_B = "NotoSerif-Bold.ttf"
SERIF_SB = "NotoSerif-SemiBold.ttf"
SERIF_R = "NotoSerif-Regular.ttf"
SERIF_I = "NotoSerif-Italic.ttf"
SANS_B = "NotoSans-Bold.ttf"
SANS_R = "NotoSans-Regular.ttf"
SANS_SB = "NotoSans-SemiBold.ttf"

img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img)
M = 36  # margin
CW = W - 2 * M  # content width


def text_w(s, f):
    return d.textlength(s, font=f)


def centered(y, s, f, fill=INK):
    d.text(((W - text_w(s, f)) / 2, y), s, font=f, fill=fill)


def wrap(s, f, max_w):
    words, lines, cur = s.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if text_w(t, f) <= max_w:
            cur = t
        else:
            lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def para(x, y, s, f, max_w, lh, fill=INK, max_lines=None):
    lines = wrap(s, f, max_w)
    if max_lines:
        lines = lines[:max_lines]
    for ln in lines:
        d.text((x, y), ln, font=f, fill=fill)
        y += lh
    return y


def rule(y, wdt=2, x0=M, x1=W - M, fill=RULE):
    d.line([(x0, y), (x1, y)], fill=fill, width=wdt)


def kicker(x, y, s, fill=RED):
    f = font(SANS_B, 13)
    d.text((x, y), s.upper(), font=f, fill=fill)
    return y + 19


def brief(x, y, lead, body, max_w, body_size=15, lh=19):
    """One brief: bold lead-in run into regular text, wrapped as a unit."""
    fb = font(SERIF_B, body_size)
    fr = font(SERIF_R, body_size)
    # Build wrapped lines of (text, is_bold) segments word by word.
    words = [(w, True) for w in lead.split()] + [(w, False) for w in body.split()]
    lines, cur, cur_w = [], [], 0
    space_w = text_w(" ", fr)
    for w, bold in words:
        ww = text_w(w, fb if bold else fr)
        add = ww if not cur else ww + space_w
        if cur_w + add > max_w and cur:
            lines.append(cur)
            cur, cur_w = [(w, bold)], ww
        else:
            cur.append((w, bold))
            cur_w += add
    if cur:
        lines.append(cur)
    for line in lines:
        cx = x
        for w, bold in line:
            f = fb if bold else fr
            d.text((cx, y), w, font=f, fill=INK)
            cx += text_w(w, f) + space_w
        y += lh
    return y


# ---------------- masthead ----------------
centered(20, "THE SUNDAY WORLD", font(DISPLAY_BLACK, 58))
rule(92, 3)
rule(98, 1)
f_date = font(SANS_SB, 16)
d.text((M, 106), "Sunday, 6 December 2026", font=f_date, fill=INK)
tag = "30 dated stories · date-checked · world edition"
d.text((W - M - text_w(tag, f_date), 106), tag, font=f_date, fill=MUTED)
rule(132, 1)

# ---------------- headline + illustration ----------------
HX = M
HW = 560
y = kicker(HX, 144, "The strait crisis · Washington")
hl = font(DISPLAY_BLACK, 37)
y = para(HX, y + 2, "US probes ‘friendly fire’ in F-16 loss over Hormuz", hl, HW, 42)
deck = font(SERIF_R, 16)
y = para(HX, y + 5,
         "Investigators examine whether another American jet downed the F-16 "
         "near the Strait of Hormuz; an uncrewed drone boat pulled the pilot, "
         "recovering well, from the sea. The inquiry, reported Sunday, "
         "deepens questions over the nine-month Iran war as Tehran claims "
         "its air-defence data points to a US missile.",
         deck, HW, 20)
d.text((HX, y + 1), "WSJ · CNN · CENTCOM", font=font(SANS_SB, 12), fill=MUTED)

# illustration panel (right): stylised strait scene
IX, IY, IW, IH = 620, 144, 368, 196
d.rectangle([IX, IY, IX + IW, IY + IH], fill=(203, 220, 224), outline=RULE, width=2)
# sea
d.rectangle([IX + 2, IY + 118, IX + IW - 2, IY + IH - 2], fill=(94, 143, 160))
# far coast (Iran side, top-left) and near coast (Oman side, bottom-right)
d.polygon([(IX + 2, IY + 118), (IX + 2, IY + 66), (IX + 90, IY + 84),
           (IX + 150, IY + 102), (IX + 190, IY + 118)], fill=(196, 164, 110))
d.polygon([(IX + IW - 2, IY + IH - 2), (IX + IW - 2, IY + 152),
           (IX + 300, IY + 164), (IX + 250, IY + IH - 2)], fill=(178, 146, 96))
d.text((IX + 14, IY + 74), "IRAN", font=font(SANS_B, 12), fill=(90, 70, 40))
d.text((IX + IW - 62, IY + IH - 24), "OMAN", font=font(SANS_B, 12), fill=(90, 70, 40))
# strait label
d.text((IX + 196, IY + 126), "Strait of Hormuz", font=font(SERIF_I, 14), fill=(240, 246, 248))
# jet silhouette
jx, jy = IX + 120, IY + 38
d.polygon([(jx, jy), (jx + 66, jy + 10), (jx + 78, jy + 18), (jx + 40, jy + 20),
           (jx + 34, jy + 34), (jx + 24, jy + 34), (jx + 26, jy + 20),
           (jx + 6, jy + 22)], fill=(40, 48, 60))
d.line([(jx - 26, jy + 8), (jx - 4, jy + 6)], fill=(255, 255, 255), width=3)
# parachute + pilot
px, py = IX + 196, IY + 74
d.pieslice([px - 20, py - 14, px + 20, py + 18], 180, 360, fill=RED)
d.line([(px - 18, py + 2), (px, py + 26)], fill=INK, width=2)
d.line([(px + 18, py + 2), (px, py + 26)], fill=INK, width=2)
d.ellipse([px - 4, py + 24, px + 4, py + 32], fill=INK)
d.line([(px, py + 32), (px, py + 44)], fill=INK, width=3)
# drone boat
bx, by = IX + 150, IY + 150
d.polygon([(bx, by + 16), (bx + 84, by + 16), (bx + 72, by + 30), (bx + 10, by + 30)],
          fill=(52, 60, 72))
d.rectangle([bx + 30, by + 2, bx + 56, by + 16], fill=(52, 60, 72))
d.line([(bx + 43, by + 2), (bx + 43, by - 10)], fill=(52, 60, 72), width=3)
d.ellipse([bx + 39, by - 16, bx + 47, by - 8], fill=GOLD)
for i in range(3):
    d.arc([bx - 12 - i * 8, by + 24, bx + 96 + i * 8, by + 46], 15, 165,
          fill=(220, 236, 240), width=2)
d.text((IX + 8, IY + IH + 6),
       "A drone boat reached the downed pilot first. (Illustration)",
       font=font(SERIF_I, 12), fill=MUTED)

# ---------------- secondary row: three stories ----------------
SY = 386
rule(SY - 14, 2)
col_w = (CW - 2 * 24) / 3
secondaries = [
    ("Pakistan · Balochistan",
     "Mine siege ends: eight hostages killed",
     "Gunmen at Barrick’s Reko Diq copper-gold camp killed eight "
     "hostages — an Australian, two South Africans, five Pakistanis — "
     "before troops killed all seven attackers. Over 950 staff "
     "evacuated; mine suspended.",
     "CNN · AP · Barrick"),
    ("China · Fujian",
     "Tunnel blaze kills 26; Beijing orders probe",
     "A semi-trailer’s burning tyres filled the Jikeng tunnel with "
     "smoke, trapping a bus behind it. Twenty-two died at the scene, "
     "four in hospital; the driver is detained, the State Council "
     "oversees the inquiry.",
     "CCTV · Xinhua · Reuters"),
    ("The Gambia · Banjul",
     "Barrow leads Sunday count; result due tonight",
     "President Adama Barrow held 49.0% of votes counted by 03:00 GMT "
     "Sunday, ahead of Ousainou Darboe (29.8%) and Talib Bensouda "
     "(15.1%), with 18.9% in. Gambians voted Saturday by dropping "
     "glass marbles into drums.",
     "Alkamba Times · Reuters"),
]
sec_end = SY
for i, (kick, head, body, src) in enumerate(secondaries):
    cx = M + i * (col_w + 24)
    if i:
        d.line([(cx - 12, SY), (cx - 12, SY + 158)], fill=(190, 180, 160), width=1)
    yy = kicker(cx, SY, kick, fill=NAVY)
    yy = para(cx, yy + 1, head, font(DISPLAY_BOLD, 18), col_w, 21)
    yy = para(cx, yy + 3, body, font(SERIF_R, 12), col_w, 16)
    d.text((cx, yy + 3), src, font=font(SANS_SB, 11), fill=MUTED)
    sec_end = max(sec_end, yy + 18)

# ---------------- section briefs: three columns ----------------
BY = sec_end + 14
rule(BY - 10, 2)
bcol_w = (CW - 2 * 22) / 3
for i in (1, 2):
    lx = M + i * (bcol_w + 22) - 11
    d.line([(lx, BY), (lx, 848)], fill=(190, 180, 160), width=1)


def section(x, y, title, items, wdt):
    f = font(SANS_B, 14)
    d.text((x, y), title.upper(), font=f, fill=RED)
    d.line([(x, y + 16), (x + wdt, y + 16)], fill=RED, width=1)
    y += 21
    for lead, body in items:
        y = brief(x, y, lead, body, wdt, 11.5, 13) + 1
    return y


c1 = section(M, BY, "Middle East & world", [
    ("Sanaa struck, Riyadh threatened.",
     "Saudi-led jets hit a Sanaa fuel depot after an evacuation "
     "warning; Houthis vowed to hit Riyadh’s Al Faisaliah Tower and "
     "Aramco offices."),
    ("Guterres floats a Hormuz bargain.",
     "In Doha, the UN chief said Iran could reopen the strait if "
     "the US accepts enrichment to 3.75% under inspection."),
    ("Eisenkot’s Sunday deadline.",
     "Israel’s ex-military chief must name a government by Sunday "
     "night or seek 14 more days; his bloc holds 47 seats."),
], bcol_w)
c1 = section(M, c1 + 2, "Europe", [
    ("No Ukraine deal before spring.",
     "CIA director Ratcliffe said Putin is unlikely to consider a "
     "diplomatic end to the war until next spring."),
    ("Spy chief warns on AI disinformation.",
     "MI6 head Metreweli cited AI-amplified Russian misinformation "
     "and put Russian troop deaths above 600,000."),
    ("Envoys summoned over leaked call.",
     "Moscow called in the British and French ambassadors over an "
     "alleged Macron–Burnham Ukraine transcript."),
], bcol_w)

c2x = M + bcol_w + 22
c2 = section(c2x, BY, "Asia-Pacific", [
    ("‘Brazen’ orbital test.",
     "Admiral Paparo said China’s first weapon fired from an "
     "orbiting satellite lifts the veil on space warfare."),
    ("Labour wins second NZ recount.",
     "A Wairarapa recount went to Labour, setting back caretaker PM "
     "Luxon’s bid to form a National-led government."),
    ("Taipei countersignature row.",
     "Premier Cho refused an 11th countersignature, calling "
     "legislative rises above NT$1 trillion unconstitutional."),
    ("Shark kills surfer.",
     "A man in his 20s died in a shark attack off Narooma, New "
     "South Wales, on Sunday morning."),
    ("Papua toll reaches 62.",
     "Deaths from unrest in Indonesia’s Papua region reached 62 as "
     "the ULMWP condemned the crackdown."),
    ("Solidigm drops NY plant.",
     "SK hynix’s Solidigm reportedly scrapped a $45bn New York NAND "
     "plant as Dalian licences stall."),
    ("Taipei courts Rome.",
     "Taiwan’s foreign minister urged closer cooperation with Italy "
     "on chips and drones."),
], bcol_w)

c3x = M + 2 * (bcol_w + 22)
c3 = section(c3x, BY, "Americas", [
    ("$1.5 trillion Pentagon ask.",
     "Hegseth urged Congress to fund Trump’s $1.5tn 2027 defence "
     "budget, up from $901bn for 2026."),
    ("First firing-squad execution since WWII.",
     "The Army executed ex-Major Nidal Hasan at Fort Hood, where he "
     "shot 13 people in 2009."),
    ("Bolsonaro home from hospital.",
     "Brazil’s ex-president, 71, left a Brasília hospital to recover "
     "at home under house arrest."),
    ("300% tariff warning.",
     "Trump warned firms not building in the US could face tariffs "
     "of 300%."),
], bcol_w)
c3 = section(c3x, c3 + 2, "Africa & culture", [
    ("Ethiopia rewrites its constitution.",
     "The 1995 charter’s first amendment makes Abiy Ahmed executive "
     "president from April 2027 and drops secession."),
    ("Henna joins heritage list.",
     "UNESCO’s Xiamen session inscribed 60 new elements; India’s "
     "mehndi joined the henna listing as its 17th entry."),
], bcol_w)
print("briefs end:", c1, c2, c3, "sec_end", sec_end)

# ---------------- markets + sport boxes ----------------
BOX_Y = 864
BOX_H = 120
mw = 540
d.rectangle([M, BOX_Y, M + mw, BOX_Y + BOX_H], fill=BOXBG, outline=RULE, width=1)
d.rectangle([M, BOX_Y, M + mw, BOX_Y + 24], fill=NAVY)
d.text((M + 8, BOX_Y + 4), "MARKETS · SUNDAY — EXCHANGES CLOSED",
       font=font(SANS_B, 14), fill=PAPER)
market_items = [
    ("Bitcoin $44.4k Sunday.",
     "BTC steadied near $44,400 early Sunday after Friday’s $42,000 "
     "flash low; $3.6bn liquidated in 24 hours."),
    ("Friday closes.",
     "Gold $3,787, silver $46.23. Payrolls fell 6,000 against "
     "+86,000 expected; the Fed decides Wednesday."),
    ("Nvidia delays filing.",
     "Nvidia postponed its 10-Q over control weaknesses; TSMC broke "
     "ground on a fifth Arizona fab."),
    ("23-hour trading begins.",
     "US equities trade 23 hours a day, five days a week, from "
     "21:00 ET Sunday."),
]
cell_w = (mw - 30) / 2
for i, (lead, body) in enumerate(market_items):
    cx = M + 10 + (i % 2) * (cell_w + 10)
    cy = BOX_Y + 30 + (i // 2) * 46
    brief(cx, cy, lead, body, cell_w, 11.5, 14)

sx = M + mw + 20
sw = W - M - sx
d.rectangle([sx, BOX_Y, sx + sw, BOX_Y + BOX_H], fill=BOXBG2, outline=RULE, width=1)
d.rectangle([sx, BOX_Y, sx + sw, BOX_Y + 24], fill=TEAL)
d.text((sx + 8, BOX_Y + 4), "SPORT", font=font(SANS_B, 14), fill=PAPER)
sy = BOX_Y + 30
for lead, body in [
    ("F1 finale today.",
     "Abu Dhabi: Hadjar on pole, Antonelli champion; Russell, "
     "Hamilton and Norris fight for 3rd."),
    ("NBA Cup semis set.",
     "Grizzlies 102–88 Trail Blazers; Celtics 117–103 Pistons."),
    ("NHL record.",
     "Brind’Amour fastest to 400 coaching wins (Carolina 4–3 "
     "Toronto, OT); Ullmark shut out Tampa Bay 4–0."),
]:
    sy = brief(sx + 10, sy, lead, body, sw - 20, 11.5, 14) + 2

# ---------------- footer ----------------
rule(992, 1)
d.text((M, 998),
       "Reporting: Reuters · AP · CNN · WSJ · CCTV · Xinhua · UNESCO · RNZ · Alkamba Times — every story dated to 6 December 2026 reporting.",
       font=font(SANS_R, 11), fill=MUTED)

# subtle newsprint grain on paper pixels, then palette-quantise:
# keeps text crisp while landing near the 200-230KB broadsheet weight.
import random
px = img.load()
rng = random.Random(20261206)
for yy in range(H):
    for xx in range(W):
        if px[xx, yy] == PAPER and rng.random() < 0.13:
            n = rng.randint(-3, 3)
            px[xx, yy] = (PAPER[0] + n, PAPER[1] + n, PAPER[2] + n)
img = img.quantize(colors=256, method=Image.MEDIANCUT, dither=Image.NONE)
img.save("entry.png", optimize=True)
print("saved entry.png")
