#!/usr/bin/env python3
"""Draw the Sunday 6 December 2026 news sheet (local build helper).

Layout, top to bottom: navy masthead naming the day, three lead
panels (the Abu Dhabi finale wide, Gaza and Gambia beside it), an
eight-figure numbers band, a continent legend, then a 4x13 grid of
52 short cards running Asia to Oceania. Every headline and summary
is wrapped by measured pixel width and asserted to fit its card, so
an overlong story stops the build instead of printing garbled.
The PNG carries no timestamp or random element: identical inputs
give identical bytes.
"""

from PIL import Image, ImageDraw, ImageFont

SIDE = 1024
EDGE = 12
GAP = 5

PAPER = (248, 244, 236)
INK = (22, 26, 34)
GREY = (94, 100, 110)
BODY = (56, 62, 72)
NAVY = (20, 38, 63)
GOLD = (202, 164, 42)
WHITE = (255, 255, 255)
LINE = (216, 210, 196)
PALE = (206, 215, 229)

ACCENT = {
    "ASIA": (176, 62, 44),
    "EUROPE": (44, 92, 160),
    "AFRICA": (172, 122, 28),
    "N. AMERICA": (28, 120, 76),
    "S. AMERICA": (120, 60, 150),
    "OCEANIA": (20, 126, 136),
}

FONT_FOLDER = "/usr/share/fonts/truetype/noto/"


def font_file(name, size):
    return ImageFont.truetype(FONT_FOLDER + name, size)


def display(size):
    return font_file("NotoSerif-Black.ttf", size)


def serif(size):
    return font_file("NotoSerif-Bold.ttf", size)


def head(size):
    return font_file("NotoSans-CondensedBold.ttf", size)


def text_font(size):
    return font_file("NotoSans-Condensed.ttf", size)


def break_lines(draw, words, font, limit):
    lines, running = [], ""
    for word in words.split():
        trial = word if not running else running + " " + word
        if draw.textlength(trial, font=font) <= limit:
            running = trial
        else:
            if running:
                lines.append(running)
            running = word
    if running:
        lines.append(running)
    return lines


def put_text(draw, words, font, x, y, limit, step, colour, most, tag):
    lines = break_lines(draw, words, font, limit)
    assert len(lines) <= most, f"{tag} needs {len(lines)} lines: {words!r}"
    for line in lines:
        draw.text((x, y), line, font=font, fill=colour)
        y += step
    return y


# Stories: (continent, place line, headline, summary). Each happened
# or was first reported on Sunday 6 December 2026 in some time zone.
# Saturday items say SAT in the place line; market closes say FRI.

CARDS = [
    ("ASIA", "RIYADH, SAUDI ARABIA", "Drone strikes Faisaliah Tower",
     "Houthi drone hit the landmark's east face Sunday after Saturday's threat. No one hurt; damage limited."),
    ("ASIA", "BEIRUT, LEBANON", "Airport highway shut a sixth day",
     "Hezbollah supporters blocked the airport road Sunday; 80+ troops and police hurt in six days of unrest."),
    ("ASIA", "JERUSALEM, ISRAEL", "Eisenkot: I can form a government",
     "Told President Herzog Sunday he can replace Netanyahu; confidence vote expected within days."),
    ("ASIA", "FUJAIRAH / STRAIT OF HORMUZ", "Six tanker attacks off UAE in 48h",
     "Marisks counted six late Sunday; India's Desh Viraat hit Saturday. Iran claimed five hits, unconfirmed."),
    ("ASIA", "CENTCOM / HORMUZ", "US jet's targeting downed F-16",
     "CENTCOM Sunday blamed 'incorrect targeting' by a US aircraft for Friday's ejection. Pilot safe."),
    ("ASIA", "ALEPPO, SYRIA", "Turkish power line to Aleppo opens",
     "Up to 500MW more from Turkey's grid, ministers said Sunday; Aleppo nears 20 hours of power a day."),
    ("ASIA", "BALOCHISTAN, PAKISTAN", "Two-ton bomb hits Reko Diq mine",
     "Minister Sunday: 2,000kg bomb Saturday killed foreign workers; 23 seized, 19 freed. Work halted."),
    ("ASIA", "STOCKHOLM / BEIJING", "China arms firms back to growth",
     "SIPRI Sunday: eight Chinese makers +3.2% to $98bn in 2025, still trailing Japan and Korea gains."),
    ("ASIA", "JAVA SEA, INDONESIA", "M5.6 quake deep under Java Sea",
     "598km down, 198km NNE of Bangkalan at 06:03 UTC Sunday; USGS expected little damage."),
    ("ASIA", "S. INDIAN OCEAN", "MH370 hunt resumes, 12 years on",
     "Ocean Infinity sailed Sunday on 'no find, no fee' terms ($70m if found), ~7,500 sq km."),
    ("ASIA", "SINGAPORE / HONG KONG", "StanChart switches banking back on",
     "Precautionary halt hit Asia and Africa Sunday; most mobile banking restored the same day."),
    ("ASIA", "TAIPEI, TAIWAN", "Taiwan joins US AI-server probe",
     "Ministry late Sunday: aiding US probe into AI servers allegedly routed to China via third countries."),
    ("ASIA", "GULF MARKETS - SUNDAY", "Gulf shares slip as hostilities weigh",
     "Most Gulf markets fell Sunday; Saudi -0.3%. Brent had closed Friday at $91.63, -1.4% (FRI)."),
    ("EUROPE", "KYIV / ZAPORIZHZHIA", "Barrage kills 12 across Ukraine",
     "123 drones, 25 missiles into Saturday; Kaniv dam targeted. Zaporizhzhia wounded put at 29-40."),
    ("EUROPE", "KYIV, UKRAINE", "Zelenskiy presses US to shift tactics",
     "Newsmax Sunday: Russia, stalled on the ground, now hits infrastructure; send air defence, sanctions."),
    ("EUROPE", "KYIV / WASHINGTON", "IMF staff deal on $8.1bn for Ukraine",
     "Fund said Sunday reviews two and three of the four-year programme are agreed at staff level."),
    ("EUROPE", "VILNIUS / PARIS", "France and Baltics urge ceasefire",
     "Ministers Sunday demanded a full ceasefire and a European seat at talks. No Kaliningrad blockade."),
    ("EUROPE", "BRUSSELS, EU", "Budget fight clouds Ukraine aid",
     "2028-34 talks: Greece resists farm cuts, Austria calls the total too high, summit ahead."),
    ("EUROPE", "PARIS, FRANCE", "Poll puts Le Pen ahead in France",
     "Toluna Harris Sunday: Le Pen 31-33%, Melenchon second, Lisnard 16-18%. First round 18 April."),
    ("EUROPE", "ROME, ITALY", "Meloni hosts Le Pen in Rome",
     "First one-to-one in a decade Sunday; Le Pen spoke at the Atreju rally with 2027 in view."),
    ("EUROPE", "FRANKFURT, ECB", "Moulin hints at December ECB rise",
     "Governing council member Sunday: a hike this month will probably be needed; inflation 3.7%."),
    ("EUROPE", "ENGLISH CHANNEL", "Two arrested after Channel deaths",
     "Girl aged 11 died Friday, two men Saturday. Kent police Sunday: two held over manslaughter."),
    ("EUROPE", "LONDON, ENGLAND", "Derbies: Arsenal held, Sunderland win",
     "Spurs 1-1 Arsenal (Kudus overhead kick); Arsenal stay four clear. Sunderland beat Newcastle 1-0."),
    ("EUROPE", "MADRID, SPAIN", "Betis win 6-5 epic at Atletico",
     "Abde settled it at 90+4 after Atletico led 2-0 and 5-4. Real drew 1-1, six behind Barca."),
    ("AFRICA", "BARKIN LADI, NIGERIA", "Plateau death toll reaches 80",
     "Local official and youth group Sunday raised the toll from attacks on central Nigerian villages."),
    ("AFRICA", "BARGNY, SENEGAL", "Bargny grieves; 28 flown home",
     "Faye met families Saturday and pledged action; 224 of 395 feared dead (local count, unconfirmed)."),
    ("AFRICA", "BAIDOA, SOMALIA", "Fierce fighting grips Baidoa",
     "Federal troops and allied militia clashed Sunday; state and local reports dispute who holds the city."),
    ("AFRICA", "GOMA, DR CONGO", "WHO: fighting imperils Ebola fight",
     "WHO warned Sunday that escalating eastern conflict could make containing Ebola near-impossible."),
    ("AFRICA", "TUNIS, TUNISIA", "23 drown as boat sinks off Tunis",
     "At least 23 died in the latest Mediterranean crossing attempt, officials reported Sunday."),
    ("AFRICA", "BLUE NILE, SUDAN", "50,000 families flee Blue Nile",
     "Emergency Lawyers said Sunday 50,000 families are displaced as fighting spreads through Blue Nile."),
    ("N. AMERICA", "FORT HOOD, TEXAS - SAT", "Hasan executed by firing squad",
     "Saturday 1:17pm CST: first US military execution since 1961. Hasan killed 13 in 2009."),
    ("N. AMERICA", "WASHINGTON, DC", "Schumer will retire in 2028",
     "Senate leader, 76, told the NYT Sunday he will not run again, ending a near-50-year run."),
    ("N. AMERICA", "WASHINGTON, DC", "Lutnick pressed over Nvidia chips",
     "Sunday shows asked whether Nvidia chips reached China despite the ban; Huang's claims aired."),
    ("N. AMERICA", "NEW YORK - SAT FILING", "Mangione seeks 25 years, not life",
     "Lawyers filed Saturday asking 25 years; he apologised and said 'not a hero'. Sentencing 18 Dec."),
    ("N. AMERICA", "SILOAM SPRINGS, ARKANSAS", "EF3 tornado tears through Arkansas town",
     "Overnight storm: 29 treated, 200+ buildings damaged, no deaths reported. Emergency declared."),
    ("N. AMERICA", "US SOUTH / DENVER", "Storms east, snow buries Denver",
     "Level 3 of 5 risk Kentucky to Alabama Sunday, flash floods; Denver took 5-10in of snow."),
    ("N. AMERICA", "NEW YORK - FRI CLOSE", "S&P 500 drops 1.47% on Friday",
     "Friday's close, stated Sunday: 7,297.07, down 1.47% on the day and flat on the week."),
    ("N. AMERICA", "NFL WEEK 13", "Patriots edge Bills; Broncos rout",
     "New England 26-24 Buffalo; Denver 41-10 Miami; 49ers 33-23 Giants; Cardinals 20-18 Eagles."),
    ("N. AMERICA", "MEXICO CITY, MEXICO", "Crowds march against election rules",
     "Thousands marched Sunday in the capital and dozens of cities; rules said to favour Morena."),
    ("N. AMERICA", "CARIBBEAN SEA - SAT", "US hits alleged drug boat, two dead",
     "Saturday strike confirmed Sunday: US forces hit a suspected drug vessel; two killed."),
    ("S. AMERICA", "BRASILIA, BRAZIL", "Court upholds Bolsonaro term cut",
     "Justice Dino joined five colleagues Sunday to uphold the law shortening the ex-president's sentence."),
    ("S. AMERICA", "QUITO, ECUADOR", "Opposition ban extended 15 months",
     "Court kept Citizen Revolution off the register 15 more months; 5 Dec order reported Sunday."),
    ("S. AMERICA", "CARACAS, VENEZUELA", "Calm urged after Machado convoy attack",
     "Acting President Rodriguez appealed for calm Sunday after stones hit the opposition convoy."),
    ("S. AMERICA", "SANTIAGO, CHILE", "Kast approval slides to 22%",
     "Criteria poll Sunday: 74% doubt radical change as a minister is forced from office."),
    ("S. AMERICA", "MANABI, ECUADOR", "Landslide kills five children",
     "Five children died in a landslide reported Sunday as flooding struck Ecuador's coast."),
    ("S. AMERICA", "ESMERALDAS, ECUADOR", "El Nino floods force shelters open",
     "Weekend deluge: one dead, three missing; 119 floods since August, 144,000 affected nationally."),
    ("OCEANIA", "SYDNEY, AUSTRALIA", "Thousands keep Bondi anniversary vigil",
     "'We Are One' gathering Sunday; ~15,000 expected. Albanese attended; 15 were killed in Dec 2025."),
    ("OCEANIA", "NAROOMA, AUSTRALIA", "Surfer killed in suspected shark attack",
     "Man in his 20s died Sunday at Handkerchief Beach; remains and board found, beaches closed."),
    ("OCEANIA", "CANBERRA, AUSTRALIA", "Meta cuts 1.54m under-16 accounts",
     "Sunday tally: 1,536,000 accounts barred in the ban's first year; the eSafety watchdog still probing."),
    ("OCEANIA", "WHEATBELT, WESTERN AUSTRALIA", "Emergency warning for wheatbelt fire",
     "Authorities issued an emergency warning Sunday as fire threatened farmland east of Perth."),
    ("OCEANIA", "OLYMPIC DAM, AUSTRALIA", "Olympic Dam scorches at 114F",
     "114F (45.6C) on Sunday made it the planet's hottest spot as heat gripped inland Australia."),
    ("OCEANIA", "PACIFIC OCEAN", "Strong El Nino runs into 2027",
     "Reuters Sunday: the Pacific warming persists into 2027, raising drought and flood risks region-wide."),
]

assert len(CARDS) == 52, f"grid holds {len(CARDS)} cards, want 52"

FIGURES = [
    ("442", "champion's points"),
    ("485-484", "Red Bull-McLaren P3"),
    ("80", "dead in Plateau"),
    ("224", "feared dead, Bargny"),
    ("50,000", "families displaced"),
    ("1.54m", "teen accounts cut"),
    ("~15,000", "expected at Bondi"),
    ("$8.1bn", "IMF-Ukraine deal"),
]

TALLY = [
    ("ASIA", 15), ("EUROPE", 11), ("AFRICA", 7),
    ("N. AMERICA", 10), ("S. AMERICA", 6), ("OCEANIA", 6),
]


# ---------------------------------------------------------------- drawing

def masthead(draw):
    draw.rectangle([0, 0, SIDE, 46], fill=NAVY)
    draw.rectangle([0, 46, SIDE, 49], fill=GOLD)
    draw.text((EDGE, 5), "SUNDAY 6 DECEMBER 2026", font=display(32), fill=WHITE)
    banner = "55 STORIES - SIX CONTINENTS"
    banner_font = head(17)
    banner_w = draw.textlength(banner, font=banner_font)
    draw.text((SIDE - EDGE - banner_w, 3), banner, font=banner_font, fill=GOLD)
    scope = "happened or first reported this day"
    scope_font = text_font(10)
    scope_w = draw.textlength(scope, font=scope_font)
    draw.text((SIDE - EDGE - scope_w, 25), scope, font=scope_font, fill=PALE)
    y = 54
    draw.text((EDGE, y), "THE WORLD IN ONE DAY", font=head(11), fill=INK)
    note = "each story happened, or was first reported, on Sunday 6 December 2026 (any time zone)"
    draw.text((EDGE + 152, y + 1), note, font=text_font(10), fill=GREY)
    draw.line([EDGE, y + 16, SIDE - EDGE, y + 16], fill=LINE)
    return y + 19


def lead_box(draw, x, y, w, h, continent, place, title, summary, foot,
             gaps=None):
    colour = ACCENT[continent]
    draw.rectangle([x, y, x + w, y + h], fill=WHITE, outline=LINE)
    draw.rectangle([x, y, x + w, y + 5], fill=colour)
    ix, iw = x + 9, w - 18
    cy = y + 9
    draw.text((ix, cy), place, font=head(9), fill=colour)
    cy += 12
    cy = put_text(draw, title, serif(18), ix, cy, iw, 19, INK, 3, place)
    cy += 2
    cy = put_text(draw, summary, text_font(9.3), ix, cy, iw, 10.2, BODY, 4, place)
    if gaps:
        cy += 3
        track = iw - 118
        for label, share, shade in gaps:
            draw.rectangle([ix, cy + 1, ix + track * share, cy + 7], fill=shade)
            draw.text((ix + track + 6, cy - 1), label, font=head(8.6), fill=INK)
            cy += 10
    foot_y = y + h - 16
    assert cy <= foot_y - 3, f"{place} spills into its footer"
    draw.line([ix, foot_y - 3, ix + iw, foot_y - 3], fill=LINE)
    draw.text((ix, foot_y), foot, font=head(9.2), fill=INK)


def leads(draw, y):
    h = 144
    span = SIDE - 2 * EDGE
    wide = int(span * 0.44)
    side = (span - wide - 2 * GAP) // 2
    lead_box(
        draw, EDGE, y, wide, h, "ASIA",
        "ABU DHABI, UAE - F1 SEASON FINALE - LEAD STORY",
        "Verstappen snatches finale; champion Antonelli third on 442",
        "From fourth, Verstappen passed Piastri at Turn 9 on the penultimate "
        "lap (+1.672s). Antonelli P3 (+2.315) only capped a crown locked "
        "1 Nov in Mexico City. Norris's 5s penalty flipped constructors' "
        "P3: Red Bull 485, McLaren 484. Mercedes champions overall.",
        "DRIVERS  Antonelli 442 - Verstappen 341 - Russell 294",
        gaps=[("1 VER 1:27:36.635", 1.0, ACCENT["ASIA"]),
              ("2 PIA +1.672", 0.84, ACCENT["EUROPE"]),
              ("3 ANT +2.315", 0.72, ACCENT["OCEANIA"])])
    x2 = EDGE + wide + GAP
    lead_box(
        draw, x2, y, side, h, "ASIA",
        "GAZA CITY - CEASEFIRE UNDER STRAIN",
        "Overnight strike kills Hamas military chief",
        "Israel and Hamas said Nafez Sabih died before dawn in Gaza City. "
        "Six dead including two boys aged 6 and 17; 8-12 wounded. Hamas "
        "confirmed the death; funerals followed Sunday.",
        "6 DEAD incl. 2 CHILDREN - 8-12 WOUNDED")
    x3 = x2 + side + GAP
    lead_box(
        draw, x3, y, span - (x3 - EDGE), h, "AFRICA",
        "BANJUL, THE GAMBIA - PRESIDENTIAL ELECTION",
        "Barrow wins third term in The Gambia",
        "Electoral commission Sunday: Barrow 39.3%, former VP Darboe 34.5%, "
        "turnout 68.8% at full reporting. Voters weighed prices and "
        "joblessness behind dangerous sea crossings.",
        "BARROW 39.3% - DARBOE 34.5% - TURNOUT 68.8%")
    return y + h


def figures_band(draw, y):
    h = 36
    draw.rectangle([EDGE, y, SIDE - EDGE, y + h], fill=NAVY)
    draw.text((EDGE + 8, y + 2), "THE DAY IN NUMBERS", font=head(8.2), fill=GOLD)
    cell = (SIDE - 2 * EDGE - 16) / len(FIGURES)
    big = serif(17)
    small = text_font(7.4)
    for i, (value, caption) in enumerate(FIGURES):
        cx = EDGE + 8 + i * cell
        if i:
            draw.line([cx - 5, y + 12, cx - 5, y + h - 4], fill=(52, 72, 102))
        draw.text((cx, y + 10), value, font=big, fill=WHITE)
        assert len(break_lines(draw, caption, small, cell - 8)) == 1, caption
        draw.text((cx, y + 27), caption, font=small, fill=PALE)
    return y + h


def legend(draw, y):
    x = EDGE
    font = head(10)
    for name, count in TALLY:
        draw.ellipse([x, y + 2, x + 9, y + 11], fill=ACCENT[name])
        label = f"{name} {count}"
        draw.text((x + 13, y), label, font=font, fill=INK)
        x += 13 + draw.textlength(label, font=font) + 15
    hint = "cards run Asia to Oceania; spine colour = continent"
    hint_font = text_font(9.2)
    draw.text((SIDE - EDGE - draw.textlength(hint, font=hint_font), y + 1),
              hint, font=hint_font, fill=GREY)
    return y + 15


def story_card(draw, x, y, w, h, continent, place, title, summary):
    colour = ACCENT[continent]
    draw.rectangle([x, y, x + w, y + h], fill=WHITE, outline=LINE)
    draw.rectangle([x, y, x + 4, y + h], fill=colour)
    ix, iw = x + 8, w - 14
    cy = y + 3
    draw.text((ix, cy), place, font=head(7.2), fill=colour)
    cy += 8.2
    cy = put_text(draw, title, head(10.3), ix, cy, iw, 10.8, INK, 2, place)
    cy += 0.4
    end = put_text(draw, summary, text_font(7.35), ix, cy, iw, 8.3, BODY, 2, place)
    assert end <= y + h - 1, f"{place} overflows its card"


def card_grid(draw, y, bottom):
    cols, rows = 4, 13
    span = SIDE - 2 * EDGE
    card_w = (span - (cols - 1) * GAP) / cols
    card_h = (bottom - y - (rows - 1) * GAP) / rows
    for i, story in enumerate(CARDS):
        row, col = divmod(i, cols)
        story_card(draw, EDGE + col * (card_w + GAP),
                   y + row * (card_h + GAP), card_w, card_h, *story)
    return bottom


def colophon(draw, y):
    draw.line([EDGE, y, SIDE - EDGE, y], fill=LINE)
    line = ("Saturday events labelled SAT - markets show Friday's close - "
            "from Reuters / AP / AFP / BBC reports of Sunday 6 December 2026 - "
            "55 stories, none dated before 6 Dec 2026.")
    draw.text((EDGE, y + 4), line, font=text_font(8.4), fill=GREY)


def render():
    sheet = Image.new("RGB", (SIDE, SIDE), PAPER)
    draw = ImageDraw.Draw(sheet)
    y = masthead(draw)
    y = leads(draw, y + 2)
    y = figures_band(draw, y + 4)
    y = legend(draw, y + 4)
    floor = SIDE - 19
    card_grid(draw, y + 2, floor)
    colophon(draw, floor + 3)
    sheet.save("entry.png", format="PNG", optimize=True, compress_level=9)
    print("wrote entry.png")


if __name__ == "__main__":
    render()
