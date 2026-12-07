#!/usr/bin/env python3
"""Build entry.png for news-image-20261206 (v21).

Draws a 1024x1024 newspaper front page summing up Sunday
6 December 2026. Deterministic: same input data, same bytes.
Local helper only (Pillow); the submitted main.py is stdlib-only.
"""
from PIL import Image, ImageDraw, ImageFont

W = H = 1024
PAPER = (247, 243, 234)
INK = (24, 24, 28)
MUTED = (92, 90, 86)
RULE = (60, 58, 54)
RED = (168, 30, 34)
NAVY = (22, 42, 78)
GOLD = (176, 128, 28)
TEAL = (18, 96, 92)
PANEL = (238, 232, 218)
DARK = (28, 30, 38)

SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
MONO = "/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf"


def F(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, font, width):
    words, lines, cur = text.split(), [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if draw.textlength(trial, font=font) <= width:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def text_block(draw, x, y, text, font, width, fill=INK, leading=1.22):
    for line in wrap(draw, text, font, width):
        draw.text((x, y), line, font=font, fill=fill)
        y += int(font.size * leading)
    return y


def bullets(draw, x, y, items, font, width, gap=5, bullet_fill=RED):
    for it in items:
        draw.rectangle([x, y + 5, x + 6, y + 11], fill=bullet_fill)
        y = text_block(draw, x + 14, y, it, font, width - 14)
        y += gap
    return y


def section_head(draw, x, y, label, color, width):
    f = F(SANS_B, 15)
    draw.rectangle([x, y, x + width, y + 22], fill=color)
    draw.text((x + 8, y + 3), label.upper(), font=f, fill=(255, 255, 255))
    return y + 27


def draw_gaza_art(draw, x, y, w, h):
    """Simple dawn skyline: apartment towers, one struck, smoke."""
    sky_top, sky_bot = (64, 74, 104), (196, 150, 108)
    for i in range(h):
        t = i / h
        c = tuple(int(sky_top[k] + (sky_bot[k] - sky_top[k]) * t) for k in range(3))
        draw.line([(x, y + i), (x + w, y + i)], fill=c)
    draw.ellipse([x + w - 120, y + 18, x + w - 62, y + 76], fill=(238, 196, 120))
    base = y + h
    towers = [(0.04, 0.52), (0.20, 0.72), (0.38, 0.44), (0.55, 0.80),
              (0.74, 0.58), (0.88, 0.40)]
    for fx, fh in towers:
        tw = int(w * 0.13)
        tx = x + int(w * fx)
        ty = base - int(h * fh)
        draw.rectangle([tx, ty, tx + tw, base], fill=(38, 38, 46))
        for wy in range(ty + 10, base - 12, 16):
            for wx in range(tx + 7, tx + tw - 8, 13):
                lit = (wx * 7 + wy * 3) % 5 == 0
                draw.rectangle([wx, wy, wx + 6, wy + 8],
                               fill=(232, 190, 110) if lit else (70, 74, 88))
    # struck tower: dark gash + smoke
    sx = x + int(w * 0.55)
    sy = base - int(h * 0.80)
    draw.rectangle([sx + 8, sy + 26, sx + int(w * 0.13) - 8, sy + 74], fill=(12, 12, 14))
    for i in range(7):
        r = 10 + i * 6
        cx = sx + 26 + i * 14
        cy = max(y + 16, sy - 2 - i * 8)
        draw.ellipse([cx - r, cy - r // 2, cx + r, cy + r // 2], fill=(120, 116, 112))
    draw.rectangle([x, base - 4, x + w, base], fill=(30, 30, 36))
    draw.rectangle([x, y, x + w, y + h], outline=INK, width=2)


def draw_f1_art(draw, x, y, w, h):
    """Chequered flag strip over a simple track curve."""
    draw.rectangle([x, y, x + w, y + h], fill=DARK)
    sq = 14
    for r in range(3):
        for c in range(w // sq + 1):
            if (r + c) % 2 == 0:
                draw.rectangle([x + c * sq, y + r * sq, x + c * sq + sq, y + r * sq + sq],
                               fill=(245, 245, 245))
    pts = []
    for i in range(41):
        t = i / 40
        px = x + 18 + t * (w - 36)
        py = y + h - 26 - 46 * (1 - (2 * t - 1) ** 2)
        pts.append((px, py))
    draw.line(pts, fill=(220, 60, 60), width=7)
    draw.line(pts, fill=(245, 245, 245), width=2)
    draw.ellipse([pts[30][0] - 9, pts[30][1] - 9, pts[30][0] + 9, pts[30][1] + 9],
                 fill=GOLD, outline=(255, 255, 255), width=2)
    draw.rectangle([x, y, x + w, y + h], outline=INK, width=2)


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    M = 28  # margin
    CW = W - 2 * M

    # ---------- masthead ----------
    d.rectangle([0, 0, W, 88], fill=DARK)
    d.text((M, 8), "THE WORLD IN ONE DAY", font=F(SERIF_B, 32), fill=(250, 246, 236))
    d.text((M, 46), "SUNDAY  6  DECEMBER  2026", font=F(SANS_B, 24), fill=(244, 196, 92))
    tag = "Every story happened, or was first reported, on 6 Dec 2026 (any time zone)."
    d.text((M, 74), tag, font=F(SANS, 11), fill=(205, 203, 196))
    d.text((W - M - d.textlength("No. 340", font=F(SANS, 13)), 12), "No. 340",
           font=F(SANS, 13), fill=(205, 203, 196))

    y = 100
    # ---------- lead + F1 row ----------
    lead_w = 596
    f1_x = M + lead_w + 20
    f1_w = CW - lead_w - 20

    d.text((M, y), "GAZA STRIKE KILLS HAMAS MILITARY CHIEF", font=F(SERIF_B, 21), fill=INK)
    y += 32
    draw_gaza_art(d, M, y, lead_w, 62)
    d.text((M, y + 66), "Dawn over Gaza City: an Israeli strike hit a residential tower in the "
           "al-Sahaba district.", font=F(SANS, 10.5), fill=MUTED)
    y += 82
    lead_items = [
        "Israel says an overnight airstrike in Gaza City killed Nafez Sabih, head of Hamas's "
        "military wing — a joint IDF–Shin Bet operation ordered by PM Netanyahu and "
        "Defence Minister Katz.",
        "Hamas says three senior commanders also died. Palestinian officials said six people "
        "were killed in all, including two children aged 6 and 17; Shifa Hospital reported "
        "eight wounded.",
        "Sabih was the fifth head of the military wing killed since October 2023. The strike "
        "came during the US-brokered ceasefire in force since October 2025.",
        "Katz said Israel holds nearly 70% of Gaza as a security zone; Palestinian authorities "
        "put the toll since the ceasefire at more than 1,700 killed.",
    ]
    y = bullets(d, M, y, lead_items, F(SANS, 12), lead_w, gap=2)
    lead_bottom = y

    # F1 panel
    fy = 100
    d.rectangle([f1_x, fy, f1_x + f1_w, fy + 350], fill=PANEL, outline=RULE, width=1)
    fy = section_head(d, f1_x, fy, "Formula 1 · Abu Dhabi finale", NAVY, f1_w) - 8
    draw_f1_art(d, f1_x + 10, fy, f1_w - 20, 60)
    fy += 68
    fy = text_block(d, f1_x + 10, fy,
                    "Verstappen wins the finale from 4th on the grid",
                    F(SERIF_B, 19), f1_w - 20)
    f1_items = [
        "Max Verstappen (Red Bull) passed Oscar Piastri on the penultimate lap to win by "
        "1.672s — his 5th win of 2026, 76th in F1.",
        "Podium: 1 Verstappen · 2 Piastri +1.672 · 3 Kimi Antonelli +2.315. Antonelli's 18th "
        "podium of the year.",
        "Champion Antonelli ends on 442 points with 10 wins. His title was already locked on "
        "1 Nov in Mexico City, where at 20 he became F1's youngest champion.",
        "Lando Norris's 5-second penalty dropped him to 5th, behind George Russell (4th).",
        "Constructors' P3 by one point: Red Bull 485, McLaren 484 — subject to McLaren's "
        "notice of intention to appeal.",
        "Final drivers' top 6: Antonelli 442 · Verstappen 341 · Russell 294 · Norris 284 · "
        "Hamilton 283 · Leclerc 262. Teams: Mercedes 736, Ferrari 545.",
    ]
    fy = bullets(d, f1_x + 10, fy + 4, f1_items, F(SANS, 11), f1_w - 20, gap=3,
                 bullet_fill=NAVY)

    y = max(lead_bottom, 100 + 350) + 6
    d.line([(M, y), (W - M, y)], fill=RULE, width=2)
    y += 10

    # ---------- numbers band (one line) ----------
    band = ("442 Antonelli pts  ·  1.672s winning margin  ·  127 drones, 117 down  ·  "
            "$1.6bn IMF tranche  ·  <$41k Bitcoin low  ·  60d MH370 search")
    d.rectangle([M, y, W - M, y + 26], fill=DARK)
    d.text((M + 10, y + 5), band, font=F(SANS_B, 12.5), fill=(244, 196, 92))
    y += 32
    d.line([(M, y), (W - M, y)], fill=RULE, width=2)
    y += 6

    # ---------- regional briefs: 3 columns ----------
    col_w = (CW - 2 * 16) // 3
    cols = [
        ("Middle East", RED, [
            "HORMUZ: Iran's IRGC Navy says 5 oil tankers caught fire after explosions in the "
            "eastern strait (Sat); claim unverified. US probes whether friendly fire downed "
            "a US F-16 near the strait Friday.",
            "LEBANON: PM Salam says 80+ soldiers and security personnel were hurt in "
            "Hezbollah supporters' Beirut protests (Sat). President Aoun warned against "
            "escalation; Hezbollah vows open-ended protests over an explosives-truck case.",
            "ISRAEL: Eisenkot's mandate expired Sunday night; he was expected to tell "
            "President Herzog he can form a coalition. UTJ rabbis undecided on his "
            "draft-exemption bill.",
            "DOHA FORUM: six regional ministers urged diplomacy; Iran's FM Araghchi: "
            "“an absence of trust” blocks a US deal; Qatar: progress, no deal yet.",
        ]),
        ("Europe · Ukraine war", NAVY, [
            "Russia launched 127 drones overnight into Sunday (54 jet-powered Shaheds); "
            "Ukraine says 117 were shot down or suppressed, hits at 6 locations. Attacks "
            "Fri–Sat killed at least 12; 4 died in Zaporizhzhia Saturday.",
            "IMF: staff-level deal on Ukraine's $8.1bn programme could unlock $1.6bn "
            "(total $3.9bn) if the Executive Board approves.",
            "Zelenskyy (Newsmax, 6 Dec): Ukraine already lacks anti-ballistic missiles; "
            "urged stronger US pressure on Moscow.",
            "Army chief Drapatyi (Armed Forces Day, 6 Dec): 13+ Russian ballistic launchers "
            "hit since August; over half of Russia's refining crippled; losses down 25%. "
            "Ukraine expects upgraded Ruta missiles by year's end.",
            "MI6 chief Metreweli warned at Doha (Sat) AI poses “potentially catastrophic "
            "risks”; flagged Russian sabotage in Europe. EU weighs €45bn more aid for "
            "2027; Zelenskyy: 29 Russian warplanes destroyed in 2026.",
        ]),
        ("World · Tech · Money", TEAL, [
            "AI CRYPTO FLAWS: OpenAI and Anthropic said (Sat) unreleased models separately "
            "found weaknesses in internet cryptography; “no immediate public threat.” Both "
            "told the US government and moved post-quantum migration to H1 2027.",
            "BITCOIN fell below $41,000 Saturday (low $40,833), lowest since Jan 2024, amid "
            "$3.62bn of liquidations; $43,728 Sunday morning. Standard Chartered paused "
            "online banking in several markets.",
            "Week ahead: Fed's final 2026 rate decision Wed 9 Dec; US November CPI Thu "
            "10 Dec, Nobel Prize day. Reports: Bank of Japan may raise 1.25% → 1.5%.",
            "US: Army executed Fort Hood gunman Nidal Hasan by firing squad Saturday — "
            "first US military execution since 1961; Trump: “an Act of Justice.”",
            "Bondi Beach: thousands gathered in Sydney one year after the Hanukkah "
            "celebration mass shooting.",
        ]),
    ]
    col_bottoms = []
    for ci, (label, color, items) in enumerate(cols):
        cx = M + ci * (col_w + 16)
        cy = section_head(d, cx, y, label, color, col_w)
        cy = bullets(d, cx, cy, items, F(SANS, 10), col_w, gap=2, bullet_fill=color)
        col_bottoms.append(cy)
        if ci:
            d.line([(cx - 8, y), (cx - 8, max(col_bottoms))], fill=(210, 204, 190), width=1)
    y = max(col_bottoms) + 8
    d.line([(M, y), (W - M, y)], fill=RULE, width=2)
    y += 10

    # ---------- Africa + Asia-Pacific row ----------
    half = (CW - 16) // 2
    ay = section_head(d, M, y, "Africa · The Gambia votes", GOLD, half)
    africa = [
        "Results announced Sunday: President Adama Barrow won a third term with about 39% "
        "of the vote, ahead of ex-VP Ousainou Darboe (>34%) — six challengers beaten in "
        "Saturday's first-past-the-post vote (no run-off).",
        "Votes are cast with coloured marbles into metal drums; counting ran "
        "overnight into Sunday.",
        "Early tallies (8 of 53 constituencies) had Barrow near 50%, Darboe near 29%; the "
        "margin narrowed as counting finished. Inflation: 6.3% in October (central bank).",
    ]
    ay = bullets(d, M, ay, africa, F(SANS, 10), half, gap=2, bullet_fill=GOLD)

    bx = M + half + 16
    by = section_head(d, bx, y, "Asia-Pacific", TEAL, half)
    asia = [
        "MH370: the seabed search resumed Sunday, 6 Dec — Ocean Infinity's Armada 86-05 "
        "will work the southern Indian Ocean for 60 operational days; Malaysia confirmed "
        "the restart Monday. The 777 vanished 8 Mar 2014 with 239 aboard.",
        "BALOCHISTAN: militants killed 8 hostages at a mining camp in Pakistan's "
        "southwest on Saturday — 3 foreign nationals and 5 Pakistanis, officials said.",
        "Families of MH370 victims said the renewed search brings fresh hope; Chinese "
        "families in March criticised the lack of information from the last phase.",
    ]
    by = bullets(d, bx, by, asia, F(SANS, 10), half, gap=2, bullet_fill=TEAL)
    y = max(ay, by) + 4
    d.line([(M, y), (W - M, y)], fill=RULE, width=2)
    y += 6

    # ---------- sport strip ----------
    sy = section_head(d, M, y, "Sport · Sunday scoreboard", NAVY, CW)
    score_cols = [
        ("NFL · Week 13", [
            "Patriots 26–24 Bills · Cardinals 39–38 Eagles",
            "Titans 27–20 Commanders · 49ers 33–23 Giants",
            "Bears 27–9 Jaguars · Broncos 41–10 Dolphins",
            "Steelers 13–10 Texans · Lions 20–12 Falcons",
            "Browns 27–10 Bengals · Packers 33–20 Saints",
            "Vikings 30–17 Panthers · Bucs 20–12 Chargers",
            "DeVito 2 TDs ends Buffalo's streak; Purdy 4 TDs (SF 11–1).",
        ]),
        ("Football · Europe", [
            "Tottenham 1–1 Arsenal · Newcastle 0–1 Sunderland",
            "Everton 2–2 Fulham · Brentford 1–1 Man City (Sat)",
            "Atlético 5–6 Real Betis · Athletic 1–1 Real Madrid",
            "Osasuna 2–0 Elche · Getafe 0–3 Valencia",
            "Barcelona 4–1 Celta Vigo (Sat) · Juventus 4–0 Udinese",
            "AC Milan 1–0 Parma · Lazio 2–2 Atalanta",
            "Genoa 2–2 Torino · Dortmund 1–0 Schalke",
            "11-goal thriller in Madrid; Tyne-Wear derby upset.",
        ]),
        ("More sport", [
            "F1: Hadjar pole, finished 8th; Bortoleto, Bottas, Lindblad NC.",
            "Antonelli: youngest champion ever (20y 68d); first Italian since Ascari (1953).",
            "Verstappen's tribute to uncle Johan, who died in race week: “I promised "
            "my family I was going to win for him.”",
            "Indonesia: Persib 3–1 Persebaya; PSS Sleman 3–2 Persita. Monday: "
            "Cowboys at Seahawks closes Week 13.",
        ]),
    ]
    for ci, (label, lines) in enumerate(score_cols):
        cx = M + ci * (col_w + 16)
        d.text((cx, sy), label.upper(), font=F(SANS_B, 11), fill=NAVY)
        cy = sy + 14
        for ln in lines:
            cy = text_block(d, cx, cy, ln, F(SANS, 8.5), col_w, leading=1.05)
            cy += 1
        col_bottoms.append(cy)
    y = max(col_bottoms[-3:]) + 6

    # ---------- footer (fixed at page foot) ----------
    d.line([(M, H - 40), (W - M, H - 40)], fill=RULE, width=2)
    foot = ("Sources: Reuters · AP · Al Jazeera · BBC · France 24 · Bloomberg · Formula1.com/FIA · "
            "Field Level Media · LiveScore. “Says” = attributed claim; (Sat) = Saturday event.")
    d.text((M, H - 34), foot, font=F(SANS, 9), fill=MUTED)
    d.text((M, H - 19), "Sunday 6 December 2026 — the world in one day · make.fun entry",
           font=F(SANS_B, 10.5), fill=INK)

    img.save("entry.png", format="PNG", optimize=False)


if __name__ == "__main__":
    main()
