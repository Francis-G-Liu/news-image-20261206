#!/usr/bin/env python3
"""Render the 6 December 2026 one-image world-news front page (1024x1024 PNG).

Deterministic: fixed layout, fixed content, seeded decorative dots only.
Run: python3 render.py  -> writes entry.png beside this file.
"""
import random
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

HERE = Path(__file__).resolve().parent
W = H = 1024

PAPER = (250, 248, 243)
INK = (24, 24, 28)
MUTED = (92, 92, 98)
RULE = (24, 24, 28)
ACCENT = (158, 28, 32)      # deep red for kickers
PANEL = (240, 236, 226)     # warm panel fill
PANEL_LINE = (196, 188, 168)
NAVY = (22, 44, 82)

SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_C = "/usr/share/fonts/truetype/noto/NotoSans-Condensed.ttf"
SANS_CB = "/usr/share/fonts/truetype/noto/NotoSans-CondensedBold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if draw.textlength(t, font=fnt) <= max_w:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def kicker(d, x, y, text, color=ACCENT, size=13):
    d.text((x, y), text, font=font(SANS_CB, size), fill=color)
    return y + size + 3


def para(d, x, y, text, fnt, max_w, leading, fill=INK):
    for ln in wrap(d, text, fnt, max_w):
        d.text((x, y), ln, font=fnt, fill=fill)
        y += leading
    return y


def brief(d, x, y, max_w, lead, text, fnt, fnt_b, leading=12):
    """One brief: bold lead-in then wrapped text; returns new y."""
    full = lead + " " + text
    lines = wrap(d, full, fnt, max_w)
    # draw first line with bold lead portion
    first = lines[0]
    if first.startswith(lead):
        d.text((x, y), lead, font=fnt_b, fill=INK)
        rest = first[len(lead):]
        d.text((x + d.textlength(lead, font=fnt_b), y), rest, font=fnt, fill=INK)
    else:
        d.text((x, y), first, font=fnt, fill=INK)
    y += leading
    for ln in lines[1:]:
        d.text((x, y), ln, font=fnt, fill=INK)
        y += leading
    return y + 2


def section_head(d, x, y, max_w, title):
    d.text((x, y), title, font=font(SANS_CB, 14), fill=NAVY)
    y += 18
    d.line([(x, y), (x + max_w, y)], fill=PANEL_LINE, width=1)
    return y + 5


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    rng = random.Random(20261206)
    for _ in range(260):  # faint paper grain, seeded -> deterministic
        x, y = rng.randrange(W), rng.randrange(H)
        d.point((x, y), fill=(238, 234, 224))

    # ---- masthead ----
    d.text((512, 12), "THE WORLD IN ONE DAY", font=font(SERIF_B, 46), fill=INK, anchor="ma")
    d.text((512, 66), "Sunday 6 December 2026  ·  the day's world news on one page",
           font=font(SANS, 15), fill=MUTED, anchor="ma")
    d.line([(28, 94), (996, 94)], fill=RULE, width=3)
    d.line([(28, 99), (996, 99)], fill=RULE, width=1)

    # ---- lead (left) ----
    lx, lw = 28, 572
    y = kicker(d, lx, 108, "ISRAEL  ·  GOVERNMENT FORMED")
    y = para(d, lx, y, "Eisenkot forms a government to oust Netanyahu",
             font(SERIF_B, 30), lw, 33)
    y = para(d, lx, y + 2,
             "Opposition leader Gadi Eisenkot told President Isaac Herzog on Sunday that he has "
             "formed a government, moving to end Benjamin Netanyahu's premiership. A Knesset "
             "confidence vote is expected within days.",
             font(SERIF, 14), lw, 17)
    y += 4
    d.line([(lx, y), (lx + lw, y)], fill=PANEL_LINE, width=1)
    y = kicker(d, lx, y + 6, "SPAIN  ·  RIGHT BLOC HOLDS ITS MAJORITY")
    y = para(d, lx, y, "Feijóo's PP and Vox command 184 of 350 seats",
             font(SERIF_B, 21), lw, 24)
    y = para(d, lx, y + 1,
             "The People's Party (132 seats) and Vox (52) clear the 176-seat majority line as the "
             "definitive count runs to 7 December. Pedro Sánchez has conceded and stays caretaker; "
             "Vox, eyeing its first place in government since democracy returned, opens coalition "
             "talks this week. Congress meets 23 December.",
             font(SERIF, 13), lw, 16)
    lead_bottom = y

    # ---- F1 panel (right) ----
    px, pw, py = 620, 376, 108
    d.rectangle([px - 8, py - 4, px + pw + 8, 388], fill=PANEL, outline=PANEL_LINE, width=1)
    y = kicker(d, px, py, "FORMULA 1  ·  ABU DHABI GP, SEASON FINALE", size=12)
    y = para(d, px, y, "Verstappen steals the finale; a penalty flips third",
             font(SERIF_B, 19), pw, 22)
    f1 = [
        "Max Verstappen passed Oscar Piastri at Turn 9 on the penultimate lap to win by 1.672s — his fifth victory of 2026, in his last race with engineer Gianpiero Lambiase.",
        "Piastri's second place ends his season winless. Champion Kimi Antonelli was third (+2.315s), ending the year on 442 points; his title was locked in Mexico City on 1 November — Abu Dhabi did not decide it.",
        "Lando Norris crossed fourth, then took a five-second penalty for leaving the track and gaining an advantage against George Russell. Dropped to fifth, he cost McLaren third in the constructors' table: Red Bull 485, McLaren 484.",
        "McLaren has lodged notice of intent to appeal. Time penalties cannot be appealed, so a Right of Review is its only route — petition due by Tuesday 8 December. Russell's fourth seals third in the drivers' standings (294).",
    ]
    for t in f1:
        y = para(d, px, y + 2, t, font(SANS_C, 12), pw, 15)
    y = para(d, px, y + 3, "Hadjar took a first pole. Racing Bulls keep fifth; Haas seventh. Fastest lap: Verstappen 1:27.335.",
             font(SANS_C, 11), pw, 14, fill=MUTED)

    # ---- secondary row ----
    sy = 398
    d.line([(28, sy - 6), (996, sy - 6)], fill=RULE, width=1)
    cols3 = [(28, 316), (356, 316), (684, 312)]
    sec = [
        ("SAUDI ARABIA", "Drone hits Riyadh's Faisaliah Tower",
         "A drone slammed into the landmark tower a day after Yemen's Houthis threatened it and Aramco's HQ. The Saudi-led coalition confirmed the hit; no injuries were initially reported."),
        ("GAZA", "Israel says Hamas military chief killed",
         "Israel said a pre-dawn strike on a Gaza City tower killed Nafez Sabih, head of Hamas's military wing in Gaza, with three commanders. Hospitals put the toll at at least four."),
        ("CLIMATE", "Strongest El Niño on record, UN warns",
         "The WMO calls the 2026–27 El Niño the strongest since 1950, peaking this winter and near-certain to last through March 2027; 49 million more people could face acute food insecurity."),
    ]
    for (cx, cw), (kick, head, body) in zip(cols3, sec):
        yy = kicker(d, cx, sy, kick, size=12)
        yy = para(d, cx, yy, head, font(SERIF_B, 16), cw, 19)
        para(d, cx, yy + 1, body, font(SANS_C, 12), cw, 14)

    # ---- briefs grid ----
    gy = 500
    d.line([(28, gy - 6), (996, gy - 6)], fill=RULE, width=1)
    fnt = font(SANS_C, 11)
    fnt_b = font(SANS_CB, 11)
    colw = 316
    colx = [28, 356, 684]
    coly = [gy, gy, gy]
    grid_bottom = 872

    def add(ci, lead, text):
        coly[ci] = brief(d, colx[ci], coly[ci], colw, lead, text, fnt, fnt_b)
        if coly[ci] > grid_bottom:
            print(f"OVERFLOW col {ci} at '{lead}' y={coly[ci]}")

    def head(ci, title):
        coly[ci] = section_head(d, colx[ci], coly[ci], colw, title)

    # column 1: Europe + Middle East & Asia
    head(0, "EUROPE")
    add(0, "Ukraine.", "Russian strikes killed five and injured 40 in Zaporizhzhia region — 724 strikes on 57 settlements, officials said.")
    add(0, "Peace framework.", "The US, five European powers, NATO, the EU and Ukraine finalised a talks structure — including a path to ease sanctions — and called on Moscow to set a date.")
    add(0, "Baltic.", "Polish jets intercepted a Russian Il-20 reconnaissance plane near Ustka — the fourth such interception in under a week.")
    add(0, "France.", "Paris has halved the tourist visas it grants to Russians.")
    add(0, "Sweden.", "New foreign minister Iba Busch, a vocal supporter of Israel, takes office amid pressure over Gaza.")
    add(0, "Vatican.", "Pope Leo XIV called for an end to the Ukraine war and urgent aid for flood-hit Gaza.")
    add(0, "EU budget.", "Leaders left Brussels without a 2028–34 budget or €45bn Ukraine loan deal; talks resume this month.")
    head(0, "MIDDLE EAST & ASIA")
    add(0, "Lebanon.", "Hezbollah launched a campaign to defend its existence; HRW documented 23 Israeli white-phosphorus uses there (Mar–May).")
    add(0, "Hormuz.", "Iran said five tankers were on fire in the strait, as tensions with the UAE rose.")
    add(0, "Pakistan.", "Militants killed eight hostages — an Australian, two South Africans, five Pakistanis — at Barrick's Reko Diq camp; seven attackers and a soldier died, work suspended.")
    add(0, "China.", "A truck fire in Fujian's Jikeng tunnel trapped a bus and killed 26; ten treated, driver detained, state media reported.")
    add(0, "India–US trade.", "New Delhi and Washington committed to a balanced bilateral trade deal.")

    # column 2: Africa + Americas
    head(1, "AFRICA")
    add(1, "Nigeria.", "The Plateau toll rose to 80 by local counts (AP: at least 72). Tinubu ordered troops and an inquiry, calling for “order and sanity”; 1,000+ displaced.")
    add(1, "South Africa.", "Transnet declared force majeure after malware hit the Navis system at five container terminals; Durban Gateway unaffected. Recovery began Sunday night.")
    add(1, "Hunger warning.", "UN agencies say acute hunger will worsen in 16 countries, famine threatening parts of Sudan and South Sudan.")
    head(1, "AMERICAS")
    add(1, "US Senate.", "Chuck Schumer announced he will not seek re-election in 2028, ending nearly 50 years in Congress.")
    add(1, "Tornadoes.", "Severe storms struck the South; a tornado hit Siloam Springs, Arkansas.")
    add(1, "F-16 loss.", "The US military blamed “incorrect targeting” for an F-16 loss.")
    add(1, "Fed week.", "President Trump pressed for a “giant” rate cut ahead of the Federal Reserve meeting; a government funding deadline also looms.")
    add(1, "Markets.", "23/5 trading begins on Nasdaq/NYSE. Closes: S&P 500 7,297 (−1.5%), Nasdaq −2.4%, Nikkei −2.7%, FTSE +0.5%, Brent $91.63, gold $3,783.")
    add(1, "Execution.", "The US military executed Nidal Hasan by firing squad in Texas — the first such execution since 1961.")
    add(1, "Mangione.", "Luigi Mangione's lawyers asked for 25 years rather than life over the 2024 killing of a UnitedHealth executive.")
    add(1, "Canada.", "Winds forced a ground-delay programme at Toronto Pearson: arrivals capped at 36/hour, delays averaging 70 minutes.")

    # column 3: Americas cont. + Oceania & World
    head(2, "AMERICAS, CONTINUED")
    add(2, "Mexico.", "Thousands marched in Mexico City and 44 other cities (plus five abroad) demanding an independent electoral institute, the INE, ahead of the 2027 elections.")
    add(2, "Brazil.", "A sixth Supreme Court justice backed the Dosimetry Law that could cut Bolsonaro's 27-year coup-plot sentence; votes close 15 December, law suspended meanwhile.")
    add(2, "Mercosur.", "The Montevideo summit split over joint versus bilateral trade deals; Brazil warned it will negotiate alone if the bloc cannot agree.")
    add(2, "Ecuador.", "El Niño downpours flooded the coast: one dead, three missing in floods and landslides.")
    add(2, "Rescue.", "A missing six-year-old boy was found safe near Tucson, Arizona.")
    add(2, "Nvidia.", "Attorney General Todd Blanche addressed the Nvidia matter as scrutiny of AI chips continued.")
    head(2, "OCEANIA & WORLD")
    add(2, "Australia.", "A surfer in his twenties was killed by a white shark (2.8–3.2 m) at Handkerchief Beach, Narooma; nearby beaches closed.")
    add(2, "Social media ban.", "Meta says it deleted 1.5 million accounts in the first year of Australia's under-16 ban; the minister says too many children remain online.")
    add(2, "Climate record.", "Provisional data make November the first month above 2°C over pre-industrial levels.")
    add(2, "Science.", "Weill Cornell found a shared BAF mechanism behind about one in five cancers — a possible common weakness.")
    add(2, "Encryption.", "Browsers are dropping P-256 certificates after cryptanalysis warnings; Chrome distrusts P-256 CAs from 15 March 2027.")

    # ---- sports strip ----
    spy = 880
    d.line([(28, spy - 6), (996, spy - 6)], fill=RULE, width=2)
    d.text((28, spy), "SPORTS SCOREBOARD — SUNDAY 6 DECEMBER", font=font(SANS_CB, 14), fill=NAVY)
    sy2 = spy + 20
    sf = font(SANS_C, 11)
    scols = [
        (28, 316, [
            "CFP bracket set: 1 Georgia, 2 Utah, 3 Notre Dame, 4 Wake Forest (byes); Indiana 9th, on the road at BYU. USC first out. First round 18–19 Dec.",
            "NFL: Lions 20–12 Falcons · Bears 27–9 Jaguars · Browns 27–10 Bengals · Titans 27–20 Commanders · Packers 33–20 Saints · 49ers 33–23 Giants · Bucs 20–12 Chargers · Broncos 41–10 Dolphins · Cardinals 39–38 Eagles · Vikings 30–17 Panthers · Patriots 26–24 Bills · Steelers 13–10 Texans.",
            "FCS play-offs: Montana State 48–19 Harvard · South Dakota State 62–27 Weber State · Tarleton State 49–14 Montana · Mercer 55–14 North Dakota.",
        ]),
        (356, 316, [
            "NBA: Rockets 121–110 Suns · Jazz 136–109 Bucks · Magic 118–105 Cavaliers · Wizards 115–112 Knicks · Timberwolves 105–104 Clippers · Lakers 117–113 Thunder · Nuggets 115–102 Kings. NC State stunned No. 17 Tennessee 79–78.",
            "NHL: Penguins 3–2 Sharks · Blues 5–4 Predators · Senators 2–1 Canadiens · Oilers 4–2 Blackhawks · Ducks 4–3 Jets · Kraken 5–3 Sabres.",
            "NBA Cup semi-finals set: Boston and Memphis join Atlanta and San Antonio.",
        ]),
        (684, 312, [
            "Premier League: Everton 2–2 Fulham · Newcastle 0–1 Sunderland · Tottenham 1–1 Arsenal. Barça beat Celta 4–1 Saturday.",
            "LaLiga: Betis 6–5 Atlético · Athletic 1–1 Real Madrid · Getafe 0–3 Valencia · Osasuna 2–0 Elche.",
            "Women's WC play-offs: Ireland 2–0 Poland · England 3–0 Ukraine · Italy 2–0 Finland.",
            "Sevens, Cape Town: NZ women 41–10 Australia; Argentina men 24–17 South Africa.",
        ]),
    ]
    for cx, cw, lines in scols:
        yy = sy2
        for t in lines:
            yy = para(d, cx, yy, t, sf, cw, 12) + 1
        if yy > 1010:
            print(f"SPORTS OVERFLOW x={cx} y={yy}")

    d.text((512, 1012), "Sources: Reuters · AP · AFP · BBC · Formula1.com · NCAA · WMO · wire and league reports, 6 December 2026",
           font=font(SANS_C, 10), fill=MUTED, anchor="ma")

    img.save(HERE / "entry.png", optimize=True)
    print("wrote", HERE / "entry.png")


if __name__ == "__main__":
    main()


if __name__ == "__main__":
    main()
