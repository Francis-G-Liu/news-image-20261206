#!/usr/bin/env python3
"""Build entry.png for news-image-20261206 (v22).

A 1024x1024 newspaper front page for Sunday 6 December 2026.
Deterministic: fixed data in, identical bytes out.
Local helper only (Pillow); the submitted main.py is stdlib-only.
"""
from PIL import Image, ImageDraw, ImageFont

W = H = 1024
MARGIN = 24
CONTENT_W = W - 2 * MARGIN

PAPER = (247, 243, 233)
INK = (26, 28, 34)
MUTED = (96, 93, 86)
RULE = (70, 67, 60)
HAIR = (206, 199, 182)
RED = (165, 28, 32)
NAVY = (20, 38, 74)
TEAL = (16, 92, 86)
GOLD = (138, 96, 16)
PLUM = (92, 36, 72)
SLATE = (52, 64, 78)
DARK = (24, 27, 36)
PANEL = (240, 234, 220)
CREAM = (250, 246, 236)
AMBER = (242, 194, 92)

SERIF_B = "/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf"
SANS_B = "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"
SANS = "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf"
MONO_B = "/usr/share/fonts/truetype/liberation/LiberationMono-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap_lines(draw, text, fnt, width):
    lines, cur = [], ""
    for word in text.split():
        trial = word if not cur else cur + " " + word
        if draw.textlength(trial, font=fnt) <= width:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def draw_wrapped(draw, x, y, text, fnt, width, fill=INK, leading=1.12):
    step = int(fnt.size * leading)
    for line in wrap_lines(draw, text, fnt, width):
        draw.text((x, y), line, font=fnt, fill=fill)
        y += step
    return y


def bullet_list(draw, x, y, items, fnt, width, color, gap=2):
    for item in items:
        draw.rectangle([x, y + 4, x + 6, y + 10], fill=color)
        y = draw_wrapped(draw, x + 13, y, item, fnt, width - 13)
        y += gap
    return y


def section_bar(draw, x, y, label, color, width):
    draw.rectangle([x, y, x + width, y + 20], fill=color)
    draw.text((x + 8, y + 4), label, font=font(SANS_B, 11.5), fill=(255, 255, 255))
    return y + 24


def lead_art(draw, x, y, w, h):
    """Dawn rooftops: flat blocks, water tanks, one smoke plume."""
    bands = [(52, 60, 88), (84, 78, 98), (128, 102, 96), (178, 132, 92), (214, 166, 104)]
    band_h = h / len(bands)
    for i, c in enumerate(bands):
        draw.rectangle([x, y + i * band_h, x + w, y + (i + 1) * band_h + 1], fill=c)
    draw.ellipse([x + w - 80, y + 6, x + w - 40, y + 44], fill=(240, 200, 124))
    base = y + h
    blocks = [(0.02, 0.46, 0.16), (0.20, 0.66, 0.15), (0.37, 0.38, 0.14),
              (0.53, 0.74, 0.16), (0.71, 0.52, 0.13), (0.86, 0.34, 0.12)]
    for fx, fh, fw in blocks:
        bx = x + int(w * fx)
        bw = int(w * fw)
        by = base - int(h * fh)
        draw.rectangle([bx, by, bx + bw, base], fill=(34, 35, 44))
        draw.rectangle([bx + bw // 3, by - 6, bx + bw // 3 + 11, by], fill=(34, 35, 44))
        for wy in range(by + 8, base - 9, 13):
            for wx in range(bx + 6, bx + bw - 7, 12):
                lit = (wx * 11 + wy * 7) % 6 == 0
                draw.rectangle([wx, wy, wx + 5, wy + 6],
                               fill=(234, 194, 112) if lit else (74, 78, 92))
    sx = x + int(w * 0.53)
    sy = base - int(h * 0.74)
    draw.rectangle([sx + 10, sy + 16, sx + int(w * 0.16) - 10, sy + 40], fill=(14, 14, 17))
    draw.ellipse([sx + 18, sy + 26, sx + 38, sy + 39], fill=(226, 120, 52))
    for i in range(6):
        r = 7 + i * 4
        cx = sx + 24 + i * 12
        cy = max(y + 9, sy - 3 - i * 6)
        draw.ellipse([cx - r, cy - r // 2, cx + r, cy + r // 2], fill=(116, 112, 108))
    draw.rectangle([x, base - 3, x + w, base], fill=(26, 27, 34))
    draw.rectangle([x, y, x + w, y + h], outline=INK, width=2)


def f1_art(draw, x, y, w, h):
    """Chequered strip above three podium steps."""
    draw.rectangle([x, y, x + w, y + h], fill=DARK)
    sq = 11
    for r in range(2):
        for c in range(w // sq + 1):
            if (r + c) % 2 == 0:
                draw.rectangle([x + c * sq, y + r * sq, x + c * sq + sq, y + r * sq + sq],
                               fill=(246, 246, 246))
    steps = [(0.30, 0.55, "2"), (0.44, 0.32, "1"), (0.58, 0.66, "3")]
    base = y + h - 5
    for fx, top_frac, num in steps:
        sx = x + int(w * fx)
        sw = int(w * 0.13)
        sy = y + int(h * top_frac)
        draw.rectangle([sx, sy, sx + sw, base], fill=(58, 64, 82), outline=(150, 156, 172))
        tw = draw.textlength(num, font=font(SANS_B, 13))
        draw.text((sx + (sw - tw) / 2, sy + 2), num, font=font(SANS_B, 13), fill=AMBER)
    draw.ellipse([x + int(w * 0.44) + 9, y + int(h * 0.32) - 17,
                  x + int(w * 0.44) + 27, y + int(h * 0.32)], fill=GOLD,
                 outline=(255, 255, 255), width=2)
    draw.rectangle([x, y, x + w, y + h], outline=INK, width=2)


LEAD_ITEMS = [
    "Israel says an overnight airstrike in Gaza City killed Nafez Sabih, head of "
    "Hamas's military wing — a joint IDF–Shin Bet operation ordered by PM "
    "Netanyahu and Defence Minister Katz.",
    "Hamas says three senior commanders also died. Palestinian officials said "
    "six people were killed in all, including children aged 6 and 17; Shifa "
    "Hospital reported eight wounded.",
    "Sabih was the fifth military-wing head killed since October 2023. The "
    "strike came during the US-brokered ceasefire in force since October 2025.",
    "Katz said Israel holds nearly 70% of Gaza as a security zone; Palestinian "
    "authorities put deaths since the ceasefire at more than 1,700.",
]

F1_ITEMS = [
    "Max Verstappen passed Oscar Piastri on the penultimate lap to win by "
    "1.672s — his 5th win of 2026, 76th in F1.",
    "Champion Kimi Antonelli (442 pts, 10 wins) took his 18th podium. Title "
    "locked 1 Nov in Mexico City: youngest champion at 20y 68d, first Italian "
    "champion since Ascari (1953).",
    "A 5-second penalty dropped Lando Norris to 5th, behind George Russell (4th).",
    "Constructors' P3 by one point: Red Bull 485, McLaren 484 — subject to "
    "McLaren's notice of intention to appeal.",
    "Drivers' top six: Antonelli 442 · Verstappen 341 · Russell 294 · Norris "
    "284 · Hamilton 283 · Leclerc 262. Teams: Mercedes 736, Ferrari 545.",
]

MIDDLE_EAST = [
    "HORMUZ (Sat): Iran's IRGC Navy says 5 oil tankers caught fire after "
    "explosions in the eastern strait; claim unverified.",
    "The US probes whether friendly fire downed a US F-16 near the strait Friday.",
    "LEBANON: PM Salam says 80+ soldiers/security personnel were hurt in "
    "Hezbollah supporters' Beirut protests (Sat).",
    "President Aoun warned against escalation; Hezbollah vows open-ended "
    "protests over an explosives-truck case.",
    "ISRAEL: Eisenkot's mandate expired Sunday night; expected to tell "
    "President Herzog he can form a coalition. UTJ undecided on draft bill.",
    "DOHA FORUM: six regional ministers urged diplomacy. Iran's FM Araghchi: "
    "“an absence of trust” blocks a US deal; Qatar: progress, no deal yet.",
]

EUROPE = [
    "Russia launched 127 drones overnight into Sunday (54 jet Shaheds); Ukraine "
    "says 117 shot down/suppressed, hits at 6 locations.",
    "Attacks Fri–Sat killed at least 12; four died in Zaporizhzhia Saturday.",
    "IMF deal: $8.1bn programme could unlock $1.6bn ($3.9bn total) if the "
    "Board approves.",
    "Zelenskyy (Newsmax, 6 Dec): Ukraine already lacks anti-ballistic missiles; "
    "urged stronger US pressure on Moscow.",
    "Army chief Drapatyi (6 Dec): 13+ ballistic launchers hit since Aug; "
    "over half of refining crippled; losses down 25%.",
    "Upgraded Ruta missiles due by year's end. EU weighs €45bn more aid; "
    "Zelenskyy: 29 warplanes destroyed in 2026.",
    "MI6 chief Metreweli (Doha, Sat): AI poses “potentially catastrophic "
    "risks”; flagged Russian sabotage in Europe.",
]

APAC_OCEANIA = [
    "MH370: seabed search resumed Sunday 6 Dec — Armada 86-05 works the "
    "southern Indian Ocean for 60 operational days.",
    "Malaysia confirmed the restart Monday. The 777 vanished 8 Mar 2014 with "
    "239 aboard.",
    "Families say the renewed search brings fresh hope; Chinese families in "
    "March criticised the lack of information last phase.",
    "BALOCHISTAN (Sat): militants killed 8 hostages at a mining camp — 3 "
    "foreign nationals, 5 Pakistanis, officials said.",
    "OCEANIA — SYDNEY: thousands gathered at Bondi Beach one year after the "
    "Hanukkah celebration mass shooting.",
]

AFRICA = [
    "GAMBIA: Sunday results gave President Barrow a third term (~39%), ahead "
    "of ex-VP Darboe (>34%); six challengers beaten, no run-off.",
    "Saturday's first-past-the-post vote uses coloured marbles in metal drums; "
    "counting ran overnight into Sunday.",
    "Early tallies (8/53 constituencies): Barrow ~50%, Darboe ~29%; margin "
    "narrowed. "
    "Inflation 6.3% in October (central bank).",
    "SOUTH AFRICA: Transnet declared force majeure Sunday after Friday malware "
    "forced its NAVIS port system offline.",
    "All 5 TPT container terminals disrupted; Durban Gateway (own system) "
    "unaffected. Threat contained, no data compromised in first checks; "
    "refrigerated boxes prioritised.",
]

AMERICAS = [
    "SOUTH — MERCOSUR, MONTEVIDEO: leaders clashed 6–7 Dec on joint vs "
    "bilateral deals; Argentina took rotating presidency.",
    "Milei attacked Lula Sunday (CNN en Español), pushing solo deals; Lula "
    "rejected unilateral talks, warned Brazil may go bilateral.",
    "SOUTH — BRAZIL: Supreme Court 6-of-10 majority Sunday upheld the "
    "Dosimetry Law; could shorten Bolsonaro's 27-year sentence.",
    "Dino cast the 6th vote; four justices have until 15 Dec. Cuts not "
    "automatic (Moraes). Lula opposes the law.",
    "NORTH — MEXICO: thousands marched Sunday (Mexico City + 45 cities, 5 "
    "abroad) for an independent electoral institute (INE).",
    "They oppose INE rules for 200 proportional seats, said to favour "
    "Morena; ex-chief Taddei quit in Oct amid graft claims.",
    "NORTH — US (Sat): Army executed Nidal Hasan by firing squad, first US "
    "military execution since 1961. Trump: “an Act of Justice.”",
]

TECH_MONEY = [
    "AI CRYPTO FLAWS (Sat): OpenAI + Anthropic say unreleased models found "
    "internet-cryptography weaknesses; “no immediate public threat.” US "
    "government informed.",
    "Both firms moved post-quantum migration forward to H1 2027.",
    "BITCOIN < $41,000 Sat (low $40,833), lowest since Jan 2024; $3.62bn "
    "liquidations. $43,728 Sunday morning.",
    "Standard Chartered paused online banking in several markets.",
    "WEEK AHEAD: Fed rate decision Wed 9 Dec; US Nov CPI Thu 10 Dec, Nobel day.",
    "Reports: Bank of Japan may raise 1.25% → 1.5%.",
]

NFL_LINES = [
    "Patriots 26–24 Bills · Cardinals 39–38 Eagles",
    "Titans 27–20 Commanders · 49ers 33–23 Giants",
    "Bears 27–9 Jaguars · Broncos 41–10 Dolphins",
    "Steelers 13–10 Texans · Lions 20–12 Falcons",
    "Browns 27–10 Bengals · Packers 33–20 Saints",
    "Vikings 30–17 Panthers · Bucs 20–12 Chargers",
    "DeVito 2 TDs ends Buffalo streak · Purdy 4 TDs (SF 11–1)",
]

EURO_LINES = [
    "Tottenham 1–1 Arsenal · Newcastle 0–1 Sunderland",
    "Everton 2–2 Fulham · Brentford 1–1 Man City (Sat)",
    "Atlético 5–6 Real Betis · Athletic 1–1 Real Madrid",
    "Osasuna 2–0 Elche · Getafe 0–3 Valencia",
    "Barcelona 4–1 Celta Vigo (Sat) · Juventus 4–0 Udinese",
    "AC Milan 1–0 Parma · Lazio 2–2 Atalanta",
    "Genoa 2–2 Torino · Dortmund 1–0 Schalke",
    "11-goal Madrid thriller · Tyne-Wear derby upset",
]

MORE_SPORT = [
    "F1: Hadjar pole, finished 8th.",
    "Not classified: Bortoleto, Bottas, Lindblad.",
    "Verstappen on uncle Johan, who died in race week: “I promised my family "
    "I was going to win for him.”",
    "Indonesia: Persib 3–1 Persebaya · PSS 3–2 Persita.",
    "Monday: Cowboys at Seahawks closes Week 13.",
]


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    M = MARGIN
    CW = CONTENT_W

    # ---------------- masthead ----------------
    d.rectangle([0, 0, W, 70], fill=DARK)
    d.text((M, 6), "THE WORLD FRONT PAGE  ·  SIX REGIONS  ·  80+ ITEMS",
           font=font(SANS_B, 10.5), fill=AMBER)
    d.text((M, 20), "Sunday 6 December 2026", font=font(SERIF_B, 28), fill=CREAM)
    d.text((M, 54), "Every item happened, or was first reported, on 6 Dec 2026 "
           "(any time zone) unless tagged (Sat).",
           font=font(SANS, 9.5), fill=(206, 203, 194))
    right = "Day 340 of 2026"
    d.text((W - M - d.textlength(right, font=font(SANS_B, 11.5)), 20), right,
           font=font(SANS_B, 11.5), fill=CREAM)
    right2 = "ASIA · EUROPE · AFRICA"
    d.text((W - M - d.textlength(right2, font=font(SANS, 9.5)), 37), right2,
           font=font(SANS, 9.5), fill=(206, 203, 194))
    right3 = "N. AMERICA · S. AMERICA · OCEANIA"
    d.text((W - M - d.textlength(right3, font=font(SANS, 9.5)), 50), right3,
           font=font(SANS, 9.5), fill=(206, 203, 194))

    y = 78
    # ---------------- lead + F1 ----------------
    lead_w = 556
    f1_x = M + lead_w + 20
    f1_w = CW - lead_w - 20

    d.text((M, y), "LEAD STORY · GAZA CITY", font=font(SANS_B, 11.5), fill=RED)
    y += 16
    y = draw_wrapped(d, M, y, "Gaza strike kills Hamas military chief Sabih",
                     font(SERIF_B, 25), lead_w, leading=1.05)
    y += 2
    lead_art(d, M, y, lead_w, 42)
    y += 45
    d.text((M, y), "Dawn over Gaza City: an Israeli strike hit a residential tower "
           "in the al-Sahaba district.", font=font(SANS, 9), fill=MUTED)
    y += 14
    lead_bottom = bullet_list(d, M, y, LEAD_ITEMS, font(SANS, 11), lead_w, RED, gap=2)

    fy = 78
    fy = section_bar(d, f1_x, fy, "FORMULA 1 · ABU DHABI FINALE", NAVY, f1_w)
    f1_art(d, f1_x + 10, fy, f1_w - 20, 34)
    fy += 38
    fy = draw_wrapped(d, f1_x + 10, fy, "Verstappen wins finale; Antonelli "
                      "ends champion on 442", font(SERIF_B, 16), f1_w - 20, leading=1.08)
    fy += 3
    podium = ["1  Verstappen (Red Bull) — win by 1.672s",
              "2  Piastri (McLaren)  +1.672",
              "3  Antonelli (Mercedes)  +2.315"]
    for row in podium:
        d.text((f1_x + 10, fy), row, font=font(MONO_B, 10), fill=NAVY)
        fy += 14
    fy += 2
    fy = bullet_list(d, f1_x + 10, fy, F1_ITEMS, font(SANS, 10), f1_w - 20,
                     NAVY, gap=2)
    d.rectangle([f1_x, 78, f1_x + f1_w, fy + 4], outline=RULE, width=1)

    y = max(lead_bottom, fy + 4) + 6
    d.line([(M, y), (W - M, y)], fill=RULE, width=2)
    y += 7

    # ---------------- numbers band ----------------
    stats = [("442", "Antonelli pts"), ("1.672s", "F1 win margin"),
             ("127", "drones, 117 down"), ("$1.6bn", "IMF tranche"),
             ("45+5", "Mexico march cities"), ("5", "S. Africa terminals hit")]
    d.rectangle([M, y, W - M, y + 34], fill=DARK)
    cell_w = CW / len(stats)
    for i, (num, label) in enumerate(stats):
        cx = M + i * cell_w
        nw = d.textlength(num, font=font(SERIF_B, 15))
        d.text((cx + (cell_w - nw) / 2, y + 2), num, font=font(SERIF_B, 15), fill=AMBER)
        lw = d.textlength(label, font=font(SANS, 8.5))
        d.text((cx + (cell_w - lw) / 2, y + 21), label, font=font(SANS, 8.5),
               fill=(222, 219, 209))
        if i:
            d.line([(cx, y + 5), (cx, y + 29)], fill=(84, 88, 102), width=1)
    y += 40
    d.line([(M, y), (W - M, y)], fill=RULE, width=2)
    y += 7

    # ---------------- regional grid ----------------
    col_w = (CW - 2 * 20) // 3
    brief_font = font(SANS, 10)
    rows = [
        [("MIDDLE EAST · ASIA", RED, MIDDLE_EAST),
         ("EUROPE · UKRAINE WAR", NAVY, EUROPE),
         ("ASIA-PACIFIC & OCEANIA", TEAL, APAC_OCEANIA)],
        [("AFRICA", GOLD, AFRICA),
         ("AMERICAS · NORTH & SOUTH", PLUM, AMERICAS),
         ("TECH · MONEY · WEEK AHEAD", SLATE, TECH_MONEY)],
    ]
    for row in rows:
        bottoms = []
        for ci, (label, color, items) in enumerate(row):
            cx = M + ci * (col_w + 20)
            cy = section_bar(d, cx, y, label, color, col_w)
            cy = bullet_list(d, cx, cy, items, brief_font, col_w, color, gap=2)
            bottoms.append(cy)
            if ci:
                d.line([(cx - 10, y), (cx - 10, cy)], fill=HAIR, width=1)
        y = max(bottoms) + 5
        d.line([(M, y), (W - M, y)], fill=RULE, width=2)
        y += 7

    # ---------------- sports strip ----------------
    sy = section_bar(d, M, y, "SPORT · SUNDAY SCOREBOARD", NAVY, CW)
    sport_cols = [("NFL · WEEK 13 (N. AMERICA)", NFL_LINES),
                  ("FOOTBALL · EUROPE", EURO_LINES),
                  ("MORE SPORT", MORE_SPORT)]
    bottoms = []
    for ci, (label, lines) in enumerate(sport_cols):
        cx = M + ci * (col_w + 20)
        d.text((cx, sy), label, font=font(SANS_B, 10), fill=NAVY)
        cy = sy + 14
        for ln in lines:
            cy = draw_wrapped(d, cx, cy, ln, font(SANS, 9.5), col_w, leading=1.1)
            cy += 1
        bottoms.append(cy)
    y = max(bottoms) + 4

    # ---------------- footer ----------------
    d.line([(M, H - 38), (W - M, H - 38)], fill=RULE, width=2)
    d.text((M, H - 32), "Sources: Reuters · AP · Al Jazeera · BBC · France 24 · "
           "Bloomberg · Formula1.com/FIA · CNN en Español · LA NACION · Moneyweb · "
           "Field Level Media · LiveScore.",
           font=font(SANS, 8.5), fill=MUTED)
    d.text((M, H - 19), "“Says” = attributed claim · (Sat) = Saturday event · "
           "Sunday 6 December 2026 — the world in one day · make.fun entry",
           font=font(SANS_B, 9.5), fill=INK)
    print("content bottom y =", y, " footer rule at", H - 38)

    img.save("entry.png", format="PNG", optimize=False)


if __name__ == "__main__":
    main()
