#!/usr/bin/env python3
"""Build entry.png for news-image-20261206 v20 (local helper, Pillow).

Clean newspaper front page for Sunday 6 December 2026: masthead,
illustrated lead panels, numbers band, sport strip, 18 regional
briefs and a 24-line "also on Sunday" list. 51 stories in all.
Deterministic: same data -> same PNG bytes.
"""
from PIL import Image, ImageDraw, ImageFont

W = H = 1024
BG = (247, 243, 234)
INK = (20, 24, 29)
MUT = (92, 98, 106)
NAVY = (18, 42, 74)
RED = (176, 42, 32)
CREAM = (252, 249, 242)
RULE = (196, 188, 172)
BODY = (52, 58, 66)
SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"

REGIONS = {
    "ASIA": (190, 60, 44),
    "EUROPE": (38, 92, 160),
    "AFRICA": (196, 124, 22),
    "N. AMERICA": (36, 128, 86),
    "S. AMERICA": (128, 66, 160),
    "OCEANIA": (20, 130, 140),
}

img = Image.new("RGB", (W, H), BG)
d = ImageDraw.Draw(img)


def F(path, size):
    return ImageFont.truetype(path, size)


def tw(text, font):
    return d.textlength(text, font=font)


def wrap(text, font, width):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if tw(t, font) <= width or not cur:
            cur = t
        else:
            lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def text_block(x, y, text, font, width, fill=INK, lh=None, max_lines=None):
    lh = lh or int(font.size * 1.22)
    lines = wrap(text, font, width)
    if max_lines:
        assert len(lines) <= max_lines, f"overflow {len(lines)}>{max_lines}: {text[:70]}"
    for ln in lines:
        d.text((x, y), ln, font=font, fill=fill)
        y += lh
    return y


def panel(x, y, w, h):
    d.rounded_rectangle([x, y, x + w, y + h], 6, fill=CREAM, outline=RULE, width=1)


def kicker(x, y, text, color=RED):
    d.text((x, y), text, font=F(SANS_B, 10.5), fill=color)
    return y + 16


MX = 22
CW = W - 2 * MX
BF = F(SANS, 12)

# ---------- masthead ----------
d.text((MX, 10), "THE WORLD IN ONE DAY", font=F(SANS_B, 12.5), fill=NAVY)
r = "51 STORIES · SIX CONTINENTS"
d.text((W - MX - tw(r, F(SANS_B, 12.5)), 10), r, font=F(SANS_B, 12.5), fill=RED)
date = "SUNDAY 6 DECEMBER 2026"
df = F(SERIF, 50)
d.text(((W - tw(date, df)) / 2, 27), date, font=df, fill=INK)
sub = "Every story happened, or was first reported, on Sunday 6 December 2026 (any time zone)"
d.text(((W - tw(sub, F(SANS, 12.5))) / 2, 86), sub, font=F(SANS, 12.5), fill=MUT)
d.line([MX, 104, W - MX, 104], fill=INK, width=3)
d.line([MX, 109, W - MX, 109], fill=RED, width=1)

# ---------- lead row: Gaza ----------
GY, GH, GW = 114, 190, 566
panel(MX, GY, GW, GH)
x, y = MX + 14, GY + 9
y = kicker(x, y, "GAZA CITY · LEAD STORY")
y = text_block(x, y, "Strike kills Hamas military chief", F(SERIF, 26), GW - 28, lh=30, max_lines=1)
bullets = [
    "Pre-dawn strike killed Nafez Sabih and three commanders, Israel and Hamas said.",
    "Six dead, including boys aged 6 and 17; 8-12 wounded. Funerals on Sunday.",
    "In post 6 months; third chief killed since Sinwar's death (Oct 2024, AP).",
    "Israel says Hamas is rebuilding despite the Oct 2025 ceasefire.",
]
for b in bullets:
    d.rectangle([x, y + 5, x + 5, y + 10], fill=RED)
    y = text_block(x + 12, y, b, BF, GW - 40, lh=15, max_lines=1)
    y += 3
sy = GY + GH - 40
d.text((MX + 14, sy - 15), "Gaza City skyline; strike hit a residential apartment before dawn", font=F(SANS, 9.5), fill=MUT)
d.rectangle([MX + 10, sy, MX + GW - 10, GY + GH - 8], fill=(30, 38, 52))
heights = [16, 24, 12, 28, 18, 10, 22, 14, 26, 13, 20, 16, 24, 11, 18, 22, 14, 26, 12, 20]
bx = MX + 16
for i, hh in enumerate(heights):
    col = (210, 110, 40) if i == 9 else (58, 70, 92)
    d.rectangle([bx, GY + GH - 8 - hh, bx + 24, GY + GH - 8], fill=col)
    if i == 9:
        d.ellipse([bx + 3, GY + GH - 8 - hh - 12, bx + 21, GY + GH - 8 - hh - 2], fill=(120, 120, 128))
    bx += 27

# ---------- right column: F1 + Gambia ----------
RX, RW = MX + GW + 12, CW - GW - 12
panel(RX, GY, RW, 110)
x, y = RX + 12, GY + 8
y = kicker(x, y, "ABU DHABI · F1 FINALE", color=(150, 30, 90))
y = text_block(x, y, "Verstappen wins finale; Antonelli third", F(SERIF, 15.5), RW - 24, lh=18, max_lines=1)
y = text_block(x, y + 1, "Passed Piastri on the penultimate lap (+1.672s). Antonelli P3 ends on 442 pts; crown locked 1 Nov.", BF, RW - 24, lh=15, max_lines=2)
d.text((x, y + 3), "VER 1:27:36.635 · PIA +1.672 · ANT +2.315", font=F(SANS_B, 10), fill=NAVY)
d.text((x, y + 17), "Constructors P3: Red Bull 485, McLaren 484 (Norris 5s penalty)", font=F(SANS, 10), fill=BODY)

GY2 = GY + 118
panel(RX, GY2, RW, GH - 118)
x, y = RX + 12, GY2 + 6
d.text((x, y), "BANJUL · THE GAMBIA ELECTION", font=F(SANS_B, 10.5), fill=REGIONS["AFRICA"])
y += 13
y = text_block(x, y, "Barrow wins third term", F(SERIF, 15.5), RW - 24, lh=16, max_lines=1)
y += 1
for name, pct in [("Barrow", 39.3), ("Darboe", 34.5)]:
    d.text((x, y), name, font=F(SANS, 10), fill=INK)
    d.rectangle([x + 56, y + 2, x + 56 + int(pct * 3.2), y + 9], fill=REGIONS["AFRICA"])
    d.text((x + 62 + int(pct * 3.2), y), f"{pct}%", font=F(SANS_B, 10), fill=INK)
    y += 10.5
d.text((x, y + 1), "Bensouda 13.2% · turnout 68.8% (Sunday results)", font=F(SANS, 10), fill=BODY)

# ---------- row 2: Hormuz + Ukraine ----------
HY, HH = GY + GH + 8, 116
panel(MX, HY, GW, HH)
x, y = MX + 14, HY + 9
y = kicker(x, y, "STRAIT OF HORMUZ · GULF OF OMAN", color=(150, 30, 90))
y = text_block(x, y, "Six tankers hit off UAE in 48 hours", F(SERIF, 21), GW - 28, lh=24, max_lines=1)
hb = [
    "Six attacks off UAE east coast in ~48h (Marisks); Alexandra hit Sunday, crew safe.",
    "US disabled LPG Fogas Sunday; Iran claims two mine strikes - unverified.",
    "CENTCOM: Friday's F-16 downed by incorrect US targeting; pilot safe.",
    "India: Desh Viraat's 33 crew safe after Saturday's Fujairah hit.",
]
for b in hb:
    d.rectangle([x, y + 5, x + 5, y + 10], fill=RED)
    y = text_block(x + 12, y, b, BF, GW - 40, lh=15, max_lines=2)
    y += 2

panel(RX, HY, RW, HH)
x, y = RX + 12, HY + 9
y = kicker(x, y, "KYIV · UKRAINE WAR", color=REGIONS["EUROPE"])
y = text_block(x, y, "Barrage toll 12; Kyiv loses power", F(SERIF, 15.5), RW - 24, lh=18, max_lines=1)
y = text_block(x, y + 1, "Fri-Sat barrage killed 12 (reported Sunday). Drones hit a DTEK plant Sunday; parts of Kyiv lost power, heat.", BF, RW - 24, lh=15, max_lines=2)
d.line([x, y + 4, RX + RW - 12, y + 4], fill=RULE, width=1)
text_block(x, y + 8, "$8.1bn IMF deal agreed Sunday - ~$1.6bn more if board approves.", F(SANS_B, 11), RW - 24, fill=NAVY, lh=14, max_lines=2)

# ---------- numbers band + sport strip ----------
NY = HY + HH + 6
d.rounded_rectangle([MX, NY, W - MX, NY + 42], 6, fill=NAVY)
nums = [("442", "Antonelli pts"), ("485-484", "Red Bull-McLaren"), ("6", "dead, Gaza strike"),
        ("39.3%", "Barrow vote"), ("12", "barrage deaths"), ("$8.1bn", "IMF programme"),
        ("1.54m", "Meta accounts"), ("80", "Plateau toll")]
cell = CW / len(nums)
for i, (n, lab) in enumerate(nums):
    cx = MX + i * cell
    nf = F(SERIF, 18)
    d.text((cx + (cell - tw(n, nf)) / 2, NY + 5), n, font=nf, fill=(255, 255, 255))
    lf = F(SANS, 8.5)
    d.text((cx + (cell - tw(lab, lf)) / 2, NY + 28), lab, font=lf, fill=(190, 205, 225))
SY = NY + 48
sport = "SPORT SUNDAY:  London derbies - Arsenal held, Sunderland 1-0 Newcastle   ·   Betis 6-5 at Atletico   ·   NFL: Patriots edge Bills"
d.text((MX, SY), sport, font=F(SANS_B, 11), fill=INK)
d.line([MX, SY + 17, W - MX, SY + 17], fill=RULE, width=1)

# ---------- tier A briefs ----------
AY = SY + 20
d.text((MX, AY), "AROUND THE WORLD", font=F(SERIF, 15), fill=INK)
leg = "spine colour = continent"
d.text((W - MX - tw(leg, F(SANS, 10)), AY + 3), leg, font=F(SANS, 10), fill=MUT)
AY += 18

tier_a = [
    ("ASIA", "RIYADH", "Drone strikes Faisaliah Tower", "Houthi drone hit the east face Sunday after Saturday's threat. No injuries."),
    ("ASIA", "BEIRUT", "Airport highway shut a sixth day", "Hezbollah supporters blocked the airport road Sunday; 80+ security hurt."),
    ("ASIA", "REKO DIQ, PAKISTAN", "Two-ton bomb hits mine project", "Minister: 2,000kg bomb Saturday killed foreign workers; 23 seized, 19 freed."),
    ("ASIA", "S. INDIAN OCEAN", "MH370 search resumes, 12 years on", "Ocean Infinity sailed Sunday to re-scan 7,000 sq km; no fee unless found."),
    ("ASIA", "TAIPEI", "Taiwan joins US AI-server probe", "Ministry aiding US probe into AI servers allegedly routed to China."),
    ("EUROPE", "KYIV", "Zelenskyy urges US tactics shift", "Newsmax Sunday: Russia stalled, now hits infrastructure; send air defence, tighten sanctions."),
    ("EUROPE", "BRUSSELS", "Budget fight clouds Ukraine aid", "Farm-cut fears against calls the total is too high; summit ahead."),
    ("EUROPE", "FRANKFURT", "ECB hints at December rate rise", "Moulin: a hike this month will 'probably' be needed; inflation 3.7%."),
    ("EUROPE", "ENGLISH CHANNEL", "Two arrested after Channel deaths", "Girl, 17, died Friday, two men Saturday; two held Sunday over manslaughter."),
    ("AFRICA", "PLATEAU, NIGERIA", "Death toll reaches 80", "Officials raised the toll from attacks on central Nigerian villages."),
    ("AFRICA", "BARGY, SENEGAL", "Bargny grieves; 28 flown home", "Faye pledged action Saturday; 224 of 395 feared dead (local, unconfirmed)."),
    ("AFRICA", "BLUE NILE, SUDAN", "50,000 families flee Blue Nile", "Emergency Lawyers: 50,000 families displaced as fighting spreads."),
    ("N. AMERICA", "FORT HOOD · SAT", "Hasan executed by firing squad", "First US military execution since 1961; Hasan killed 13 in 2009."),
    ("N. AMERICA", "WASHINGTON", "Schumer will retire in 2028", "Senate leader, 76, told the NYT he will not run again."),
    ("N. AMERICA", "ARKANSAS", "EF3 tornado tears through town", "Siloam Springs: 200+ homes damaged; no deaths reported."),
    ("S. AMERICA", "BRASILIA", "Court upholds Bolsonaro term cut", "Court refused to overturn the law shortening his sentence."),
    ("OCEANIA", "SYDNEY", "Bondi vigil marks a year on", "A year since the Hanukkah attack killed 15; organizers expected ~15,000."),
    ("OCEANIA", "CANBERRA", "Meta cuts 1.54m under-16 accounts", "1,536,000 accounts (not people) barred in the ban's first year."),
]

cols = 3
colw = (CW - (cols - 1) * 12) / cols
rows = (len(tier_a) + cols - 1) // cols
rowh = 50.5
hf, bdf, kf = F(SANS_B, 12.5), F(SANS, 10.5), F(SANS_B, 8.5)
for idx, (region, place, head, body) in enumerate(tier_a):
    c, r = idx // rows, idx % rows
    x = MX + c * (colw + 12)
    y = AY + r * rowh
    d.rectangle([x, y + 2, x + 4, y + rowh - 7], fill=REGIONS[region])
    tx = x + 10
    d.text((tx, y), place, font=kf, fill=REGIONS[region])
    hy = text_block(tx, y + 11, head, hf, colw - 12, lh=14.5, max_lines=1)
    text_block(tx, hy + 1, body, bdf, colw - 12, fill=BODY, lh=12, max_lines=2)

# ---------- tier B ----------
BY = AY + rows * rowh + 6
d.line([MX, BY, W - MX, BY], fill=INK, width=2)
d.text((MX, BY + 5), "ALSO ON SUNDAY", font=F(SERIF, 13.5), fill=INK)
BY += 18

tier_b = [
    ("ASIA", "JERUSALEM", "Eisenkot tells Herzog he can form a government"),
    ("ASIA", "ALEPPO", "Turkish power link opens; up to 500MW more from Turkiye's grid"),
    ("ASIA", "JAVA SEA", "M5.6 Java Sea quake 00:03 UTC Sunday; little damage expected"),
    ("ASIA", "SINGAPORE", "StanChart restores mobile banking Sunday after a precautionary halt"),
    ("ASIA", "GULF MARKETS", "Gulf shares mostly fell Sunday; Brent Fri $91.63, -1.4%"),
    ("EUROPE", "VILNIUS/PARIS", "France, Baltics urge ceasefire and a European seat at talks"),
    ("EUROPE", "ROME", "Meloni hosts Le Pen - first one-on-one in a decade"),
    ("AFRICA", "BAIDOA, SOMALIA", "Troops, militias clash Sunday over who holds the city"),
    ("AFRICA", "GOMA, DRC", "WHO warns fighting could make containing Ebola near-impossible"),
    ("AFRICA", "TUNIS", "23 drown as a migrant boat sinks off Tunis, reported Sunday"),
    ("N. AMERICA", "WASHINGTON", "Lutnick pressed Sunday over whether Nvidia chips reached China"),
    ("N. AMERICA", "NEW YORK · SAT", "Mangione lawyers seek 25 years, not life; sentencing 18 Dec"),
    ("N. AMERICA", "US SOUTH/DENVER", "Storms in the east; Denver under 3-10in of snow"),
    ("N. AMERICA", "NEW YORK · FRI", "S&P 500 fell 1.47% Friday to 7,297.07, flat on week"),
    ("N. AMERICA", "MEXICO CITY", "Crowds march against election-rule changes favouring Morena"),
    ("N. AMERICA", "CARIBBEAN · SAT", "US hits alleged drug boat Saturday, two dead (confirmed Sun)"),
    ("S. AMERICA", "QUITO", "Opposition ban extended 15 months; 3 Dec order reported Sunday"),
    ("S. AMERICA", "CARACAS", "Calm urged after an attack on Machado's convoy"),
    ("S. AMERICA", "SANTIAGO", "Kast approval slides to 22%; a minister change is forced"),
    ("S. AMERICA", "MANABI, ECUADOR", "Landslide kills five children Sunday amid coastal flooding"),
    ("S. AMERICA", "ESMERALDAS", "El Nino floods force shelters open; 178 floods since August"),
    ("OCEANIA", "NAROOMA", "Surfer in his 20s killed in suspected shark attack"),
    ("OCEANIA", "WA WHEATBELT", "Emergency bushfire warning Sunday east of Perth"),
    ("OCEANIA", "OLYMPIC DAM", "114F (45.6C): Sunday made it the planet's hottest spot"),
]
bcols = 2
bcolw = (CW - 16) / bcols
brows = (len(tier_b) + bcols - 1) // bcols
blh = 11.6
pf, tf = F(SANS_B, 10), F(SANS, 10.5)
for idx, (region, place, fact) in enumerate(tier_b):
    c, r = idx % bcols, idx // bcols
    x = MX + c * (bcolw + 16)
    y = BY + r * blh
    d.rectangle([x, y + 3, x + 6, y + 9], fill=REGIONS[region])
    tx = x + 11
    d.text((tx, y), place + " - ", font=pf, fill=INK)
    off = tw(place + " - ", pf)
    assert tw(fact, tf) + off <= bcolw - 11, f"tierB overflow: {place}"
    d.text((tx + off, y), fact, font=tf, fill=BODY)

# ---------- footer ----------
FY = BY + brows * blh + 7
d.line([MX, FY, W - MX, FY], fill=RULE, width=1)
foot = "Sources: Reuters / AP / AFP / BBC reports of Sunday 6 December 2026 · SAT = Saturday event reported Sunday · FRI = Friday close · 51 stories"
ff = F(SANS, 9.5)
d.text(((W - tw(foot, ff)) / 2, FY + 5), foot, font=ff, fill=MUT)
total = 6 + len(tier_a) + len(tier_b) + 3
print(f"footer bottom: {FY + 20} / {H}; stories: leads 6 + A {len(tier_a)} + B {len(tier_b)} + sport 3 = {total}")
img.save("entry.png", optimize=True)
print("wrote entry.png")
