// news-image-20261206: draws the world news front page for Sunday 6 December 2026.
// Node 22 standard library only, no network. Writes a deterministic 1024x1024 PNG
// to /output/entry.png (MAKEFUN_OUTPUT_DIR stands in for /output locally).
// All drawing, text rendering and PNG encoding are implemented here from scratch.

import { deflateSync } from 'node:zlib';
import { mkdirSync, writeFileSync } from 'node:fs';
import { join } from 'node:path';

const W = 1024;
const H = 1024;
const px = new Uint8Array(W * H * 3);

type RGB = [number, number, number];
const PAPER: RGB = [250, 247, 240];
const INK: RGB = [22, 26, 38];
const RED: RGB = [178, 34, 42];
const NAVY: RGB = [24, 52, 96];
const TEAL: RGB = [0, 112, 112];
const GOLD: RGB = [176, 124, 16];
const GREEN: RGB = [34, 110, 58];
const PLUM: RGB = [104, 48, 120];
const SLATE: RGB = [86, 96, 112];
const LIGHT: RGB = [236, 231, 220];
const WHITE: RGB = [255, 255, 255];

function setPx(x: number, y: number, c: RGB): void {
  if (x < 0 || y < 0 || x >= W || y >= H) return;
  const i = (y * W + x) * 3;
  px[i] = c[0]; px[i + 1] = c[1]; px[i + 2] = c[2];
}
function fillRect(x: number, y: number, w: number, h: number, c: RGB): void {
  for (let j = y; j < y + h; j++) for (let i = x; i < x + w; i++) setPx(i, j, c);
}
function rectEdge(x: number, y: number, w: number, h: number, c: RGB, t = 2): void {
  fillRect(x, y, w, t, c); fillRect(x, y + h - t, w, t, c);
  fillRect(x, y, t, h, c); fillRect(x + w - t, y, t, h, c);
}
function fillCircle(cx: number, cy: number, r: number, c: RGB): void {
  for (let y = cy - r; y <= cy + r; y++)
    for (let x = cx - r; x <= cx + r; x++)
      if ((x - cx) * (x - cx) + (y - cy) * (y - cy) <= r * r) setPx(x, y, c);
}
function ringCircle(cx: number, cy: number, r: number, c: RGB, t = 2): void {
  for (let y = cy - r; y <= cy + r; y++)
    for (let x = cx - r; x <= cx + r; x++) {
      const d = Math.sqrt((x - cx) * (x - cx) + (y - cy) * (y - cy));
      if (d <= r && d > r - t) setPx(x, y, c);
    }
}
function hLine(x: number, y: number, w: number, c: RGB, t = 2): void { fillRect(x, y, w, t, c); }
function vLine(x: number, y: number, h: number, c: RGB, t = 2): void { fillRect(x, y, t, h, c); }
function diag(x0: number, y0: number, x1: number, y1: number, c: RGB, t = 2): void {
  const steps = Math.max(Math.abs(x1 - x0), Math.abs(y1 - y0), 1);
  for (let s = 0; s <= steps; s++) {
    const x = Math.round(x0 + ((x1 - x0) * s) / steps);
    const y = Math.round(y0 + ((y1 - y0) * s) / steps);
    fillRect(x, y, t, t, c);
  }
}

// ---------- 5x7 bitmap font (authored for this entry) ----------
// Each glyph: 7 rows of 5 pixels, '#' = ink.
const FONT: Record<string, string[]> = {
  ' ': ['.....', '.....', '.....', '.....', '.....', '.....', '.....'],
  'A': ['.###.', '#...#', '#...#', '#####', '#...#', '#...#', '#...#'],
  'B': ['####.', '#...#', '#...#', '####.', '#...#', '#...#', '####.'],
  'C': ['.####', '#....', '#....', '#....', '#....', '#....', '.####'],
  'D': ['####.', '#...#', '#...#', '#...#', '#...#', '#...#', '####.'],
  'E': ['#####', '#....', '#....', '####.', '#....', '#....', '#####'],
  'F': ['#####', '#....', '#....', '####.', '#....', '#....', '#....'],
  'G': ['.####', '#....', '#....', '#.###', '#...#', '#...#', '.###.'],
  'H': ['#...#', '#...#', '#...#', '#####', '#...#', '#...#', '#...#'],
  'I': ['.###.', '..#..', '..#..', '..#..', '..#..', '..#..', '.###.'],
  'J': ['..###', '....#', '....#', '....#', '....#', '#...#', '.###.'],
  'K': ['#...#', '#..#.', '#.#..', '##...', '#.#..', '#..#.', '#...#'],
  'L': ['#....', '#....', '#....', '#....', '#....', '#....', '#####'],
  'M': ['#...#', '##.##', '#.#.#', '#.#.#', '#...#', '#...#', '#...#'],
  'N': ['#...#', '##..#', '##..#', '#.#.#', '#..##', '#..##', '#...#'],
  'O': ['.###.', '#...#', '#...#', '#...#', '#...#', '#...#', '.###.'],
  'P': ['####.', '#...#', '#...#', '####.', '#....', '#....', '#....'],
  'Q': ['.###.', '#...#', '#...#', '#...#', '#.#.#', '#..#.', '.##.#'],
  'R': ['####.', '#...#', '#...#', '####.', '#.#..', '#..#.', '#...#'],
  'S': ['.####', '#....', '#....', '.###.', '....#', '....#', '####.'],
  'T': ['#####', '..#..', '..#..', '..#..', '..#..', '..#..', '..#..'],
  'U': ['#...#', '#...#', '#...#', '#...#', '#...#', '#...#', '.###.'],
  'V': ['#...#', '#...#', '#...#', '#...#', '#...#', '.#.#.', '..#..'],
  'W': ['#...#', '#...#', '#...#', '#.#.#', '#.#.#', '##.##', '#...#'],
  'X': ['#...#', '.#.#.', '..#..', '..#..', '..#..', '.#.#.', '#...#'],
  'Y': ['#...#', '#...#', '.#.#.', '..#..', '..#..', '..#..', '..#..'],
  'Z': ['#####', '....#', '...#.', '..#..', '.#...', '#....', '#####'],
  'a': ['.....', '.....', '.###.', '....#', '.####', '#...#', '.####'],
  'b': ['#....', '#....', '####.', '#...#', '#...#', '#...#', '####.'],
  'c': ['.....', '.....', '.####', '#....', '#....', '#....', '.####'],
  'd': ['....#', '....#', '.####', '#...#', '#...#', '#...#', '.####'],
  'e': ['.....', '.....', '.###.', '#...#', '#####', '#....', '.###.'],
  'f': ['..##.', '.#...', '#####', '.#...', '.#...', '.#...', '.#...'],
  'g': ['.....', '.####', '#...#', '#...#', '.####', '....#', '###.#'],
  'h': ['#....', '#....', '####.', '#...#', '#...#', '#...#', '#...#'],
  'i': ['..#..', '.....', '.##..', '..#..', '..#..', '..#..', '.###.'],
  'j': ['...#.', '.....', '..##.', '...#.', '...#.', '#..#.', '.##..'],
  'k': ['#....', '#....', '#..#.', '#.#..', '##...', '#.#..', '#..#.'],
  'l': ['.##..', '..#..', '..#..', '..#..', '..#..', '..#..', '.###.'],
  'm': ['.....', '.....', '##.#.', '#.#.#', '#.#.#', '#.#.#', '#.#.#'],
  'n': ['.....', '.....', '####.', '#...#', '#...#', '#...#', '#...#'],
  'o': ['.....', '.....', '.###.', '#...#', '#...#', '#...#', '.###.'],
  'p': ['.....', '.....', '####.', '#...#', '####.', '#....', '#....'],
  'q': ['.....', '.....', '.####', '#...#', '.####', '....#', '...##'],
  'r': ['.....', '.....', '#.##.', '##..#', '#....', '#....', '#....'],
  's': ['.....', '.....', '.####', '#....', '.###.', '....#', '####.'],
  't': ['.#...', '.#...', '#####', '.#...', '.#...', '.#..#', '..##.'],
  'u': ['.....', '.....', '#...#', '#...#', '#...#', '#..##', '.##.#'],
  'v': ['.....', '.....', '#...#', '#...#', '#...#', '.#.#.', '..#..'],
  'w': ['.....', '.....', '#...#', '#.#.#', '#.#.#', '#.#.#', '.#.#.'],
  'x': ['.....', '.....', '#...#', '.#.#.', '..#..', '.#.#.', '#...#'],
  'y': ['.....', '.....', '#...#', '#...#', '.####', '....#', '.###.'],
  'z': ['.....', '.....', '#####', '...#.', '..#..', '.#...', '#####'],
  '0': ['.###.', '#..##', '#.#.#', '##..#', '#...#', '#...#', '.###.'],
  '1': ['..#..', '.##..', '..#..', '..#..', '..#..', '..#..', '.###.'],
  '2': ['.###.', '#...#', '....#', '..##.', '.#...', '#....', '#####'],
  '3': ['#####', '...#.', '..#..', '...#.', '....#', '#...#', '.###.'],
  '4': ['...#.', '..##.', '.#.#.', '#..#.', '#####', '...#.', '...#.'],
  '5': ['#####', '#....', '####.', '....#', '....#', '#...#', '.###.'],
  '6': ['..#..', '.#...', '#....', '####.', '#...#', '#...#', '.###.'],
  '7': ['#####', '....#', '...#.', '..#..', '.#...', '.#...', '.#...'],
  '8': ['.###.', '#...#', '#...#', '.###.', '#...#', '#...#', '.###.'],
  '9': ['.###.', '#...#', '#...#', '.####', '....#', '...#.', '..#..'],
  '.': ['.....', '.....', '.....', '.....', '.....', '.##..', '.##..'],
  ',': ['.....', '.....', '.....', '.....', '.##..', '.##..', '.#...'],
  ':': ['.....', '.##..', '.##..', '.....', '.##..', '.##..', '.....'],
  ';': ['.....', '.##..', '.##..', '.....', '.##..', '.##..', '.#...'],
  '!': ['..#..', '..#..', '..#..', '..#..', '..#..', '.....', '..#..'],
  '?': ['.###.', '#...#', '....#', '..##.', '..#..', '.....', '..#..'],
  "'": ['..#..', '..#..', '.#...', '.....', '.....', '.....', '.....'],
  '"': ['.#.#.', '.#.#.', '.#.#.', '.....', '.....', '.....', '.....'],
  '-': ['.....', '.....', '.....', '#####', '.....', '.....', '.....'],
  '/': ['....#', '....#', '...#.', '..#..', '.#...', '#....', '#....'],
  '(': ['...#.', '..#..', '.#...', '.#...', '.#...', '..#..', '...#.'],
  ')': ['.#...', '..#..', '...#.', '...#.', '...#.', '..#..', '.#...'],
  '&': ['.##..', '#..#.', '#.#..', '.#...', '#.#.#', '#..#.', '.##.#'],
  '%': ['##..#', '##.#.', '...#.', '..#..', '.#...', '.#.##', '#..##'],
  '+': ['.....', '..#..', '..#..', '#####', '..#..', '..#..', '.....'],
  '=': ['.....', '.....', '#####', '.....', '#####', '.....', '.....'],
  '$': ['..#..', '.####', '#.#..', '.###.', '..#.#', '####.', '..#..'],
  '*': ['.....', '#.#.#', '.###.', '#####', '.###.', '#.#.#', '.....'],
  '#': ['.#.#.', '.#.#.', '#####', '.#.#.', '#####', '.#.#.', '.#.#.'],
  '>': ['#....', '.#...', '..#..', '...#.', '..#..', '.#...', '#....'],
  '<': ['....#', '...#.', '..#..', '.#...', '..#..', '...#.', '....#'],
  '|': ['..#..', '..#..', '..#..', '..#..', '..#..', '..#..', '..#..'],
  '_': ['.....', '.....', '.....', '.....', '.....', '.....', '#####'],
};
const FALLBACK = FONT['?']!;

function textWidth(s: string, scale: number): number {
  return s.length * 6 * scale - scale;
}
function drawText(x: number, y: number, s: string, scale: number, c: RGB): void {
  let cx = x;
  for (const ch of s) {
    const g = FONT[ch] ?? FALLBACK;
    for (let r = 0; r < 7; r++)
      for (let col = 0; col < 5; col++)
        if (g[r]![col] === '#') fillRect(cx + col * scale, y + r * scale, scale, scale, c);
    cx += 6 * scale;
  }
}
function drawTextBold(x: number, y: number, s: string, scale: number, c: RGB): void {
  drawText(x, y, s, scale, c);
  drawText(x + 1, y, s, scale, c);
}
function drawCentered(cx: number, y: number, s: string, scale: number, c: RGB, bold = false): void {
  const x = Math.round(cx - textWidth(s, scale) / 2);
  if (bold) drawTextBold(x, y, s, scale, c); else drawText(x, y, s, scale, c);
}
function wrapText(s: string, maxChars: number): string[] {
  const words = s.split(' ');
  const lines: string[] = [];
  let cur = '';
  for (const w of words) {
    if (cur === '') cur = w;
    else if (cur.length + 1 + w.length <= maxChars) cur += ' ' + w;
    else { lines.push(cur); cur = w; }
  }
  if (cur !== '') lines.push(cur);
  return lines;
}
function drawWrapped(x: number, y: number, s: string, scale: number, c: RGB, maxChars: number, lineGap: number, bold = false): number {
  const lines = wrapText(s, maxChars);
  lines.forEach((ln, i) => {
    if (bold) drawTextBold(x, y + i * lineGap, ln, scale, c);
    else drawText(x, y + i * lineGap, ln, scale, c);
  });
  return y + lines.length * lineGap;
}

// ---------- PNG encoding (deterministic) ----------
const CRC_TABLE = (() => {
  const t = new Uint32Array(256);
  for (let n = 0; n < 256; n++) {
    let c = n;
    for (let k = 0; k < 8; k++) c = c & 1 ? 0xedb88320 ^ (c >>> 1) : c >>> 1;
    t[n] = c >>> 0;
  }
  return t;
})();
function crc32(buf: Uint8Array): number {
  let c = 0xffffffff;
  for (let i = 0; i < buf.length; i++) c = CRC_TABLE[(c ^ buf[i]!) & 0xff]! ^ (c >>> 8);
  return (c ^ 0xffffffff) >>> 0;
}
function chunk(type: string, data: Uint8Array): Buffer {
  const len = Buffer.alloc(4);
  len.writeUInt32BE(data.length, 0);
  const body = Buffer.concat([Buffer.from(type, 'ascii'), Buffer.from(data)]);
  const crc = Buffer.alloc(4);
  crc.writeUInt32BE(crc32(body), 0);
  return Buffer.concat([len, body, crc]);
}
function encodePNG(): Buffer {
  const raw = Buffer.alloc(H * (1 + W * 3));
  for (let y = 0; y < H; y++) {
    raw[y * (1 + W * 3)] = 0;
    raw.set(px.subarray(y * W * 3, (y + 1) * W * 3), y * (1 + W * 3) + 1);
  }
  const idat = deflateSync(raw, { level: 9 });
  const ihdr = Buffer.alloc(13);
  ihdr.writeUInt32BE(W, 0); ihdr.writeUInt32BE(H, 4);
  ihdr[8] = 8; ihdr[9] = 2; ihdr[10] = 0; ihdr[11] = 0; ihdr[12] = 0;
  return Buffer.concat([
    Buffer.from([0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a]),
    chunk('IHDR', ihdr),
    chunk('IDAT', idat),
    chunk('IEND', new Uint8Array(0)),
  ]);
}

// ---------- dot world map (coarse, authored grid) ----------
// 64 x 24 grid; '#' = land. Stylised, for orientation only.
const MAP_ROWS: string[] = [
  '.....#####............................#####################.....',
  '....########.........................#######################....',
  '...##########.......##..............########################...',
  '..############.....####............##########################..',
  '..###########.....######..........##########################...',
  '...#########......########........########################....',
  '....########.......#######.......######################.......',
  '.....######.........#####........####################..........',
  '......#####..........###.........##################............',
  '.......####...........##.........################..............',
  '........###........................#############....###.......',
  '.........###......................###########.....#####......',
  '..........##.....................##########......######.....',
  '..........##....................#########.......#######....',
  '...........#...................########........######.....',
  '...........#..................#######..........####.......',
  '............#................######............##.........',
  '............................#####...........####..........',
  '...........................####............#####..........',
  '...........................###..............####..........',
  '............................##...............##...........',
  '..............................................................',
  '..............................................................',
  '..............................................................',
];
function drawMap(x: number, y: number, cell: number, land: RGB, mark: RGB, marks: [number, number][]): void {
  const half = cell >> 1;
  MAP_ROWS.forEach((row, r) => {
    for (let c = 0; c < row.length; c++) {
      if (row[c] === '#') fillCircle(x + c * cell + half, y + r * cell + half, Math.max(1, half), land);
    }
  });
  for (const [c, r] of marks) {
    fillCircle(x + c * cell + half, y + r * cell + half, 4, mark);
    ringCircle(x + c * cell + half, y + r * cell + half, 7, mark, 2);
  }
}

// ---------- story data: Sunday 6 December 2026 ----------
// Every item happened, or was first reported, on 6 Dec 2026 in some time zone.
// US Saturday-evening events first reported in Asia on Sunday are dated 6 DEC
// with the US date noted where it matters. Unverified claims say so.
interface Card { tag: string; color: RGB; head: string; body: string; src: string }
const CARDS: Card[] = [
  { tag: 'ASIA - WAR', color: RED, head: 'HORMUZ TANKER CLAIMS, F-16 PROBE', body: 'Iran says 5 tankers burned on unauthorised routes (unverified). US probes F-16 loss; friendly fire queried.', src: 'AP - 6 DEC' },
  { tag: 'EUROPE - WAR', color: NAVY, head: 'MI6: 600,000+ RUSSIANS KILLED', body: 'Blaise Metreweli says 1m+ seriously injured; Russia took 0.03% of Ukraine this year. Warns of AI risk.', src: 'CNN - 6 DEC' },
  { tag: 'ASIA - DISASTER', color: GOLD, head: 'CHINA TUNNEL FIRE KILLS 26', body: 'Truck blaze in Jikeng tunnel, Fujian, trapped vehicles. State Council leads probe; safety checks ordered.', src: 'CCTV/XINHUA - 6 DEC' },
  { tag: 'EUROPE - WAR', color: NAVY, head: 'UKRAINE: DRONES KILL 3, GRID CUT', body: 'Izyum 2 dead, boy 12 killed in Dnipropetrovsk. Power curbs nationwide; drones hit Grozny, refinery.', src: 'RSOE/AL JAZEERA - 6 DEC' },
  { tag: 'AFRICA - VOTE', color: GREEN, head: 'GAMBIA VOTES ON BARROW 3RD TERM', body: 'Marble-ballot poll amid anger over jobs and prices. Incumbent favoured; counting under way.', src: 'SCMP/AP - 6 DEC' },
  { tag: 'AFRICA - WAR', color: GREEN, head: 'NIGERIA PLATEAU TOLL HITS 62', body: '58 residents and 4 security personnel killed. APC and PDP suspend political activity.', src: 'PREMIUM TIMES - 6 DEC' },
  { tag: 'S. AMERICA', color: TEAL, head: 'BOLSONARO LEAVES HOSPITAL', body: 'Ex-president, 71, home under house arrest. Court reviews law that could cut 27-year coup sentence.', src: 'REUTERS - 6 DEC' },
  { tag: 'TECH - WORLD', color: PLUM, head: 'AI FINDS CRYPTO FLAWS; NVIDIA SLIPS', body: 'OpenAI, Anthropic warn models cracked web crypto maths. Nvidia delays report; chief under probe.', src: 'THE VERGE/UDN - 6 DEC' },
  { tag: 'OCEANIA - CLIMATE', color: TEAL, head: 'AUSTRALIA HEAT: FIRE RISK HIGH', body: 'Southeast bakes for day 2; Sydney near 40C, west in high 30s. Powerful El Nino fuels danger.', src: 'REUTERS - 6 DEC' },
];
const TICKER_LEFT: string[] = [
  'N.AMERICA: DEMOCRATS TIE IRAN LIMITS TO SHUTDOWN TALKS - JAPAN TODAY',
  'N.AMERICA: TRUMP NAMES MIKE WALTZ PRESS SECRETARY - BBC',
  "N.AMERICA: MANGIONE ASKS 25-YEAR CAP, 'NOT A HERO' - BBC/SCMP",
  'N.AMERICA: BOLTON JAILED 6 MONTHS OVER DEFENCE PAPERS - BBC',
  'N.AMERICA: ICE SHOOTING, SAN ANTONIO MAN CRITICAL - PBS',
  'N.AMERICA: WAKE FOREST 34-31 MIAMI; UTAH 34-33 - USA TODAY',
  'EUROPE: EU/NATO/UKRAINE URGE RUSSIA TALKS DATE - VOCEMUNDI',
  'EUROPE: FRANCE TO HALVE RUSSIAN TOURIST VISAS - VOCEMUNDI',
  'EUROPE: GREECE TAX SITE OFFLINE AFTER CYBER-ATTACK - BBC',
  'EUROPE: MAN UTD 3-1 COVENTRY, POCHETTINO WINS - REUTERS',
  'EUROPE: HULL WIN 2-0 AT BOURNEMOUTH - SW SPORTS',
];
const TICKER_RIGHT: string[] = [
  'AFRICA: SUDAN DRONES KILL 7 DISPLACED; AID HOUSE HIT - DABANGA',
  'AFRICA: SOMALIA CHOLERA CASES SURGE 60% IN FLOODS - UN NEWS',
  'AFRICA: TUNISIA BOAT SINKS, 23+ DEAD INCL. 4 CHILDREN - VOCEMUNDI',
  'ASIA: CHINA TESTED SATELLITE MISSILE INTERCEPT - REUTERS',
  'ASIA: SAUDI COALITION HITS BACK, HOUTHIS THREATEN RIYADH - AP',
  'ASIA: ARAGHCHI IN DOHA: IRAN HITS US BASES, WANTS TALKS - AJE',
  'ASIA: HEZBOLLAH LAUNCHES MOVEMENT TO DEFEND ITSELF - BBC',
  'ASIA: TAIWAN PREMIER BLOCKS 11TH BILL, NT1TN ISSUE - LTN',
  'S.AMERICA: BRAZIL SUMMONS ARGENTINE ENVOY - REUTERS',
  'OCEANIA: BONDI AIRSPACE CURBS IN FORCE 6 DEC - CASA',
  'WORLD: GUTERRES LINKS HORMUZ DEAL TO IRAN RIGHTS - MING PAO',
];

function drawCard(x: number, y: number, w: number, h: number, card: Card): void {
  fillRect(x, y, w, h, WHITE);
  rectEdge(x, y, w, h, INK, 2);
  fillRect(x + 2, y + 2, w - 4, 20, card.color);
  drawText(x + 10, y + 6, card.tag, 1, WHITE);
  let cy = drawWrapped(x + 10, y + 28, card.head, 2, INK, 24, 18, true);
  cy = drawWrapped(x + 10, cy + 2, card.body, 1, [52, 58, 72], 50, 10);
  drawText(x + 10, y + h - 16, card.src, 1, RED);
}

// ---------- page layout ----------
fillRect(0, 0, W, H, PAPER);
rectEdge(14, 14, W - 28, H - 28, INK, 3);
rectEdge(22, 22, W - 44, H - 44, INK, 1);

// Masthead
drawCentered(W / 2, 34, 'THE WORLD ON SUNDAY', 5, INK, true);
hLine(48, 80, W - 96, RED, 4);
drawCentered(W / 2, 92, 'SUNDAY 6 DECEMBER 2026', 4, RED, true);
drawCentered(W / 2, 126, 'ONE DAY - SIX CONTINENTS - 34 STORIES - AS REPORTED THAT DAY', 2, NAVY);
hLine(48, 148, W - 96, INK, 2);

// Lead band: main lead + two sub-leads + map panel
rectEdge(36, 160, 952, 226, INK, 2);
fillRect(36, 160, 604, 24, RED);
drawText(48, 166, 'LEAD STORY - NORTH AMERICA', 2, WHITE);
let ly = drawWrapped(48, 192, 'US EXECUTES FORT HOOD SHOOTER BY FIRING SQUAD', 3, INK, 31, 27, true);
ly = drawWrapped(48, ly + 4, 'Nidal Hasan, who killed 13 in 2009, died at Fort Hood, Texas - first US military execution since 1961.', 2, [52, 58, 72], 46, 18);
drawText(48, ly + 4, 'BBC / CNN - REPORTED 6 DEC (US 5 DEC)', 1, RED);
hLine(48, 326, 580, SLATE, 1);
// sub-lead A
drawText(48, 334, 'PAKISTAN MINE: 8 DEAD', 2, INK);
drawWrapped(48, 356, 'Gunmen killed 3 foreigners, 5 Pakistanis at Reko Diq; all 7 attackers killed. BBC - 6 DEC', 1, [52, 58, 72], 46, 11);
// sub-lead B
vLine(340, 332, 48, SLATE, 1);
drawText(352, 334, 'GAZA CAMPS FLOOD', 2, INK);
drawWrapped(352, 356, 'Rain swamps tents of 1.4m displaced; cold, disease feared. VOCEMUNDI 6 DEC', 1, [52, 58, 72], 46, 11);
// map panel
fillRect(640, 160, 348, 226, NAVY);
drawText(656, 170, 'WHERE IT HAPPENED', 2, WHITE);
drawMap(662, 196, 5, [140, 175, 215], [255, 210, 90], [[10, 5], [36, 4], [37, 7], [44, 7], [33, 11], [14, 14], [45, 18]]);
drawText(656, 360, 'GOLD DOTS: LEAD STORIES', 1, WHITE);

// Middle grid: 9 cards
const GX = 36, GY = 394, GW = 952, GH = 364;
const CW = Math.floor(GW / 3), CH = Math.floor(GH / 3);
CARDS.forEach((card, i) => {
  const cx = GX + (i % 3) * CW;
  const cyy = GY + Math.floor(i / 3) * CH;
  drawCard(cx + 3, cyy + 3, CW - 6, CH - 6, card);
});

// Ticker: 22 one-liners
rectEdge(36, 766, 952, 198, INK, 2);
fillRect(36, 766, 952, 26, INK);
drawCentered(W / 2, 772, 'AROUND THE WORLD IN 22 LINES - ALL 6 DEC 2026', 2, WHITE, true);
vLine(512, 798, 158, SLATE, 1);
TICKER_LEFT.forEach((ln, i) => drawText(48, 800 + i * 14, ln, 1, INK));
TICKER_RIGHT.forEach((ln, i) => drawText(524, 800 + i * 14, ln, 1, INK));

// Footer
drawCentered(W / 2, 974, 'EVENTS OF 6 DEC 2026 (ANY TIME ZONE) - UNVERIFIED CLAIMS MARKED - SOURCES ON EACH LINE', 1, SLATE);

const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? '/output';
mkdirSync(outDir, { recursive: true });
writeFileSync(join(outDir, 'entry.png'), encodePNG());
console.log('wrote entry.png');
