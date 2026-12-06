// The World on Sunday — 6 December 2026.
// A one-image front page summing up the world news of Sunday 6 December 2026.
// Node 22 standard library only, no network: the page is drawn pixel by pixel
// into an RGB buffer and encoded as a PNG by hand (IHDR/IDAT/IEND, CRC32,
// zlib deflate from node:zlib). Output is deterministic: fixed layout, fixed
// deflate level, no timestamps anywhere in the file.
//
// Local run:  mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts

import { mkdirSync, writeFileSync } from 'node:fs';
import { join } from 'node:path';
import { deflateSync } from 'node:zlib';

// ---------------------------------------------------------------- canvas
const W = 1024;
const H = 1024;
const px = new Uint8Array(W * H * 3);

type RGB = [number, number, number];
const PAPER: RGB = [247, 243, 234];
const INK: RGB = [20, 20, 22];
const RED: RGB = [179, 35, 27];
const GREY: RGB = [92, 90, 86];
const RULE: RGB = [180, 172, 156];

function setPx(x: number, y: number, c: RGB): void {
  if (x < 0 || y < 0 || x >= W || y >= H) return;
  const i = (y * W + x) * 3;
  px[i] = c[0];
  px[i + 1] = c[1];
  px[i + 2] = c[2];
}

function rect(x: number, y: number, w: number, h: number, c: RGB): void {
  for (let j = y; j < y + h; j++) for (let i = x; i < x + w; i++) setPx(i, j, c);
}

function fillAll(c: RGB): void {
  for (let i = 0; i < px.length; i += 3) {
    px[i] = c[0];
    px[i + 1] = c[1];
    px[i + 2] = c[2];
  }
}

// ---------------------------------------------------------------- font
// A 5x7 bitmap font drawn for this entry: each glyph is 7 rows of 5 bits.
const GLYPH: Record<string, string[]> = {
  A: ['.###.', '#...#', '#...#', '#####', '#...#', '#...#', '#...#'],
  B: ['####.', '#...#', '#...#', '####.', '#...#', '#...#', '####.'],
  C: ['.####', '#....', '#....', '#....', '#....', '#....', '.####'],
  D: ['####.', '#...#', '#...#', '#...#', '#...#', '#...#', '####.'],
  E: ['#####', '#....', '#....', '####.', '#....', '#....', '#####'],
  F: ['#####', '#....', '#....', '####.', '#....', '#....', '#....'],
  G: ['.####', '#....', '#....', '#.###', '#...#', '#...#', '.###.'],
  H: ['#...#', '#...#', '#...#', '#####', '#...#', '#...#', '#...#'],
  I: ['#####', '..#..', '..#..', '..#..', '..#..', '..#..', '#####'],
  J: ['..###', '...#.', '...#.', '...#.', '...#.', '#..#.', '.##..'],
  K: ['#...#', '#..#.', '#.#..', '##...', '#.#..', '#..#.', '#...#'],
  L: ['#....', '#....', '#....', '#....', '#....', '#....', '#####'],
  M: ['#...#', '##.##', '#.#.#', '#.#.#', '#...#', '#...#', '#...#'],
  N: ['#...#', '##..#', '#.#.#', '#..##', '#...#', '#...#', '#...#'],
  O: ['.###.', '#...#', '#...#', '#...#', '#...#', '#...#', '.###.'],
  P: ['####.', '#...#', '#...#', '####.', '#....', '#....', '#....'],
  Q: ['.###.', '#...#', '#...#', '#...#', '#.#.#', '#..#.', '.##.#'],
  R: ['####.', '#...#', '#...#', '####.', '#.#..', '#..#.', '#...#'],
  S: ['.####', '#....', '#....', '.###.', '....#', '....#', '####.'],
  T: ['#####', '..#..', '..#..', '..#..', '..#..', '..#..', '..#..'],
  U: ['#...#', '#...#', '#...#', '#...#', '#...#', '#...#', '.###.'],
  V: ['#...#', '#...#', '#...#', '#...#', '#...#', '.#.#.', '..#..'],
  W: ['#...#', '#...#', '#...#', '#.#.#', '#.#.#', '##.##', '#...#'],
  X: ['#...#', '.#.#.', '..#..', '..#..', '..#..', '.#.#.', '#...#'],
  Y: ['#...#', '#...#', '.#.#.', '..#..', '..#..', '..#..', '..#..'],
  Z: ['#####', '....#', '...#.', '..#..', '.#...', '#....', '#####'],
  '0': ['.###.', '#..##', '#.#.#', '##..#', '#...#', '#...#', '.###.'],
  '1': ['..#..', '.##..', '..#..', '..#..', '..#..', '..#..', '#####'],
  '2': ['.###.', '#...#', '....#', '...#.', '..#..', '.#...', '#####'],
  '3': ['#####', '...#.', '..#..', '...#.', '....#', '#...#', '.###.'],
  '4': ['...#.', '..##.', '.#.#.', '#..#.', '#####', '...#.', '...#.'],
  '5': ['#####', '#....', '####.', '....#', '....#', '#...#', '.###.'],
  '6': ['.###.', '#....', '#....', '####.', '#...#', '#...#', '.###.'],
  '7': ['#####', '....#', '...#.', '..#..', '.#...', '.#...', '.#...'],
  '8': ['.###.', '#...#', '#...#', '.###.', '#...#', '#...#', '.###.'],
  '9': ['.###.', '#...#', '#...#', '.####', '....#', '...#.', '..#..'],
  '.': ['.....', '.....', '.....', '.....', '.....', '.##..', '.##..'],
  ',': ['.....', '.....', '.....', '.....', '.##..', '.##..', '.#...'],
  ':': ['.....', '.##..', '.##..', '.....', '.##..', '.##..', '.....'],
  ';': ['.....', '.##..', '.##..', '.....', '.##..', '.##..', '.#...'],
  "'": ['..#..', '..#..', '.#...', '.....', '.....', '.....', '.....'],
  '-': ['.....', '.....', '.....', '#####', '.....', '.....', '.....'],
  '/': ['....#', '....#', '...#.', '..#..', '.#...', '#....', '#....'],
  '(': ['...#.', '..#..', '.#...', '.#...', '.#...', '..#..', '...#.'],
  ')': ['.#...', '..#..', '...#.', '...#.', '...#.', '..#..', '.#...'],
  '%': ['##..#', '##.#.', '...#.', '..#..', '.#...', '#.##.', '#..##'],
  '+': ['.....', '..#..', '..#..', '#####', '..#..', '..#..', '.....'],
  $: ['..#..', '.####', '#.#..', '.###.', '..#.#', '####.', '..#..'],
  '&': ['.##..', '#..#.', '#.#..', '.#...', '#.#.#', '#..#.', '.##.#'],
  '!': ['..#..', '..#..', '..#..', '..#..', '..#..', '.....', '..#..'],
  '?': ['.###.', '#...#', '....#', '...#.', '..#..', '.....', '..#..'],
  '"': ['.#.#.', '.#.#.', '.#.#.', '.....', '.....', '.....', '.....'],
  '*': ['.....', '.#.#.', '..#..', '#####', '..#..', '.#.#.', '.....'],
  '>': ['#....', '.#...', '..#..', '...#.', '..#..', '.#...', '#....'],
  '<': ['....#', '...#.', '..#..', '.#...', '..#..', '...#.', '....#'],
  '=': ['.....', '.....', '#####', '.....', '#####', '.....', '.....'],
  ' ': ['.....', '.....', '.....', '.....', '.....', '.....', '.....'],
};

function textWidth(text: string, sx: number, gap: number): number {
  return text.length * (5 * sx + gap) - gap;
}

function drawText(x: number, y: number, text: string, c: RGB, sx: number, sy: number, gap: number): void {
  let cx = x;
  for (const ch of text.toUpperCase()) {
    const g = GLYPH[ch] ?? GLYPH['?']!;
    for (let r = 0; r < 7; r++) {
      for (let col = 0; col < 5; col++) {
        if (g[r]![col] === '#') rect(cx + col * sx, y + r * sy, sx, sy, c);
      }
    }
    cx += 5 * sx + gap;
  }
}

function wrapText(text: string, maxChars: number): string[] {
  const words = text.split(' ');
  const lines: string[] = [];
  let cur = '';
  for (const w of words) {
    if (cur === '') cur = w;
    else if (cur.length + 1 + w.length <= maxChars) cur += ' ' + w;
    else {
      lines.push(cur);
      cur = w;
    }
  }
  if (cur !== '') lines.push(cur);
  return lines;
}

// ---------------------------------------------------------------- news
interface Story {
  head: string;
  meta: string;
}
interface Section {
  name: string;
  color: RGB;
  stories: Story[];
}

const SECTIONS: Section[] = [
  {
    name: 'ASIA',
    color: [179, 35, 27],
    stories: [
      { head: 'China: 5 detained after Fujian tunnel fire kills 26, 10 hurt', meta: '6 DEC (TOKYO) - XINHUA / ANI' },
      { head: 'Pakistan: all 7 gunmen killed after mine attack leaves 8 dead', meta: '6 DEC - AP / REUTERS' },
      { head: "India rejects Pakistan 'Indian proxy' claim on Balochistan attack", meta: '6 DEC - INDIAN GOVT SOURCES' },
      { head: 'Iran says 5 tankers exploded in Hormuz; AP could not verify', meta: '6 DEC - AP - UNVERIFIED CLAIM' },
      { head: 'US probes F-16 loss near Hormuz; friendly fire suspected', meta: '6 DEC - CBS / AP' },
      { head: 'Guterres: Hormuz could reopen if Iran nuclear rights respected', meta: '6 DEC - THE GUARDIAN / AP' },
      { head: 'Saudi coalition responds after Houthi strike on Farasan port', meta: '6 DEC - AP' },
      { head: 'Hadjar takes maiden F1 pole at Abu Dhabi season finale', meta: '6 DEC (TOKYO) - SCOREBUZZ' },
      { head: "Modi chairs police chiefs' conference at Tirupati", meta: '6 DEC - DAILY JAGRAN' },
    ],
  },
  {
    name: 'EUROPE',
    color: [31, 78, 140],
    stories: [
      { head: 'Russian attacks kill at least 12 in Ukraine; Dnipro dam hit', meta: '6 DEC - REUTERS' },
      { head: 'MI6 chief warns of more Russian AI disinformation after fake call', meta: '6 DEC - INDEPENDENT' },
      { head: 'UK spy chief: over 600,000 Russian troops killed in Ukraine', meta: '6 DEC - AP' },
      { head: '27 European states sign Ukraine warning declaration', meta: '6 DEC - OBJECTIVE DAILY NEWS' },
      { head: "Germany's AfD targets first state premiership as far right rises", meta: '6 DEC - NEWS REPORTS' },
      { head: 'Man Utd fans blockade team bus; Premier League game delayed', meta: '6 DEC (AUCKLAND) - ABC' },
    ],
  },
  {
    name: 'AFRICA',
    color: [140, 92, 20],
    stories: [
      { head: 'Gambia counts marble votes; Barrow seeks third term', meta: '6 DEC - SCMP / AP' },
      { head: 'Nigeria Plateau attack toll reaches 62; parties suspend activity', meta: '6 DEC - PREMIUM TIMES' },
      { head: 'Sudan drones kill 7 displaced in Blue Nile, hit UN aid house', meta: '6 DEC - DABANGA / ALLAFRICA' },
      { head: 'Somalia says airstrike killed Al-Shabaab commander', meta: '6 DEC - RIO TIMES - UNCONFIRMED' },
      { head: 'WHO: Somalia suspected cholera cases surge over 60% in 3 weeks', meta: '6 DEC - UN NEWS / WHO' },
      { head: 'Lagos governor proposes NGN 4.69tn budget', meta: '6 DEC - PREMIUM TIMES' },
    ],
  },
  {
    name: 'NORTH AMERICA',
    color: [24, 102, 66],
    stories: [
      { head: 'Fort Hood gunman Nidal Hasan executed by firing squad', meta: '6 DEC (TOKYO) - AP / REUTERS' },
      { head: 'Supreme Court refuses second stay hours before execution', meta: '6 DEC - AP' },
      { head: "Trump calls execution 'an act of justice' for 13 victims", meta: '6 DEC - AP' },
      { head: 'Democrats use shutdown deadline as leverage on Iran war', meta: '6 DEC - AP' },
      { head: 'Trump defends Iran war at Reagan defense forum in California', meta: '6 DEC - NEWS REPORTS' },
      { head: 'Man shot by ICE in San Antonio critical but stable', meta: '6 DEC - SIMPLELIFE.NEWS - UNVERIFIED' },
    ],
  },
  {
    name: 'SOUTH AMERICA',
    color: [107, 47, 140],
    stories: [
      { head: 'Lula: Brazil will break Mercosur joint-deal rule', meta: '6 DEC - AP' },
      { head: 'Argentina takes Mercosur presidency; Milei pushes flexibility', meta: '6 DEC - AP / MERCOPRESS' },
      { head: 'Brazil economy shrinks 0.4%, first contraction since 2021', meta: '6 DEC - IBGE' },
      { head: 'Brazil Supreme Court reviews coup-sentence reduction law', meta: '6 DEC - VERILUMIA' },
      { head: 'Gonzalez back in Venezuela; Machado urges exiles to return', meta: '6 DEC - NEWS REPORTS' },
      { head: 'Rocks strike vehicle carrying Machado in Venezuela', meta: '6 DEC - UNVERIFIED' },
    ],
  },
  {
    name: 'OCEANIA',
    color: [0, 110, 120],
    stories: [
      { head: "Australia's Diamonds dethroned atop netball rankings after 13 years", meta: '6 DEC (SYDNEY) - ABC' },
      { head: 'NZ-backed autonomous-weapons protocol falls short', meta: '6 DEC (AUCKLAND) - RNZ' },
      { head: 'England beat Australia in T20; hosts record-low 108', meta: '6 DEC (SYDNEY) - NEWS REPORTS' },
      { head: 'New Zealand 246/5 on day one against India in Christchurch', meta: '6 DEC - NEWS REPORTS' },
      { head: "Tonga begins Japan-funded Fua'amotu airport upgrade", meta: '6 DEC - ENNW' },
    ],
  },
];

// ---------------------------------------------------------------- layout
fillAll(PAPER);

// Masthead
rect(24, 18, W - 48, 3, INK);
drawText(24, 28, 'THE WORLD ON SUNDAY', INK, 2, 2, 3);
const tag = 'ONE IMAGE - ONE DAY - 38 STORIES - 6 CONTINENTS';
drawText(W - 24 - textWidth(tag, 1, 2), 34, tag, GREY, 1, 1, 2);

const dateLine = '6 DECEMBER 2026';
drawText(24, 52, dateLine, RED, 7, 7, 6);

// A dotted world map beside the date: one dot grid, land in ink.
const MAP = [
  '   #####        #        #####################      ',
  '  #########            ##########################   ',
  ' ###########     #    ###########################  ',
  '  #########           ####  ###################     ',
  '   #######             ##    #################      ',
  '    #####                   ###############        ',
  '     ####          ##        #############         ',
  '      ###         ####        ##########            ',
  '       ##        ######        ########      ##     ',
  '       ##       ########        ######      ####    ',
  '        #        ######          ####      ######   ',
  '        #         ####            ##        ####    ',
  '        #          ##                        ##     ',
  '        #           #                                 ',
];
for (let r = 0; r < MAP.length; r++) {
  for (let c = 0; c < MAP[r]!.length; c++) {
    if (MAP[r]![c] === '#') rect(676 + c * 6, 50 + r * 5, 4, 3, [31, 78, 140]);
  }
}
drawText(24, 108, 'WORLD NEWS OF SUNDAY 6 DECEMBER 2026 - EVENTS OF THE DAY IN EVERY TIME ZONE', INK, 1, 2, 2);
rect(24, 130, W - 48, 2, INK);

// Top story banner
rect(24, 140, W - 48, 44, RED);
drawText(36, 148, 'TOP STORY', [255, 255, 255], 1, 1, 2);
drawText(36, 160, 'US EXECUTES FORT HOOD GUNMAN NIDAL HASAN BY FIRING SQUAD - FIRST US MILITARY EXECUTION SINCE 1961', [255, 255, 255], 1, 2, 2);

// Two columns of sections
const COL_X = [24, 524];
const COL_W = 476;
const HEAD_ADV = 7; // 5px glyph + 2 gap, vertical scale 2
const HEAD_CHARS = Math.floor((COL_W - 16) / HEAD_ADV);

function drawSection(x: number, y: number, s: Section): number {
  rect(x, y, COL_W, 22, s.color);
  drawText(x + 8, y + 4, s.name, [255, 255, 255], 2, 2, 3);
  const count = `${s.stories.length} STORIES`;
  drawText(x + COL_W - 8 - textWidth(count, 1, 2), y + 7, count, [255, 255, 255], 1, 1, 2);
  let cy = y + 27;
  for (const st of s.stories) {
    rect(x + 2, cy + 3, 6, 6, s.color);
    const lines = wrapText(st.head, HEAD_CHARS).slice(0, 2);
    for (const ln of lines) {
      // Double-strike for a bolder headline that stays legible small.
      drawText(x + 16, cy, ln, INK, 1, 2, 2);
      drawText(x + 17, cy, ln, INK, 1, 2, 2);
      cy += 16;
    }
    drawText(x + 16, cy + 1, st.meta, GREY, 1, 1, 2);
    cy += 11;
    rect(x + 16, cy, COL_W - 16, 1, RULE);
    cy += 5;
  }
  return cy;
}

// Left column: Asia, Europe, Africa. Right column: the Americas and Oceania.
rect(511, 190, 1, 782, RULE);
let leftY = 190;
for (const s of SECTIONS.slice(0, 3)) leftY = drawSection(COL_X[0]!, leftY, s) + 4;
let rightY = 190;
for (const s of SECTIONS.slice(3)) rightY = drawSection(COL_X[1]!, rightY, s) + 4;

// The day in numbers: fills the right column and gives the eye anchors.
const NUMBERS: [string, string][] = [
  ['26', 'DEAD IN FUJIAN TUNNEL FIRE'],
  ['62', 'DEAD IN NIGERIA PLATEAU ATTACKS'],
  ['600,000+', 'RUSSIAN TROOPS KILLED - UK CLAIM'],
  ['13', 'VICTIMS HONOURED AT FORT HOOD'],
  ['38', 'STORIES ON THIS PAGE'],
];
rect(COL_X[1]!, rightY + 2, COL_W, 22, INK);
drawText(COL_X[1]! + 8, rightY + 6, 'THE DAY IN NUMBERS', [255, 255, 255], 2, 2, 3);
let ny = rightY + 28;
for (const [num, label] of NUMBERS) {
  drawText(COL_X[1]! + 8, ny, num, RED, 2, 2, 3);
  drawText(COL_X[1]! + 150, ny + 4, label, INK, 1, 2, 2);
  ny += 20;
}
rightY = ny;

// Footer
const footY = H - 34;
rect(24, footY - 8, W - 48, 2, INK);
drawText(24, footY, 'EACH STORY DATED 6 DECEMBER 2026 IN THE TIME ZONE SHOWN. SOURCES NAMED ON EVERY LINE. UNVERIFIED CLAIMS MARKED.', GREY, 1, 1, 2);
drawText(24, footY + 11, 'FULL SOURCE LIST IN THE REPOSITORY README. DRAWN BY PROGRAM - NO PHOTOGRAPHS.', GREY, 1, 1, 2);

console.error(`columns end: left=${leftY} right=${rightY} footer=${footY - 8}`);

// ---------------------------------------------------------------- PNG encode
const CRC_TABLE = new Int32Array(256);
for (let n = 0; n < 256; n++) {
  let c = n;
  for (let k = 0; k < 8; k++) c = c & 1 ? 0xedb88320 ^ (c >>> 1) : c >>> 1;
  CRC_TABLE[n] = c;
}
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

// Raw scanlines with Sub filter (1) for compact deflate.
const raw = Buffer.alloc(H * (1 + W * 3));
for (let y = 0; y < H; y++) {
  const rowStart = y * (1 + W * 3);
  raw[rowStart] = 1;
  for (let x = 0; x < W * 3; x++) {
    const v = px[y * W * 3 + x]!;
    const left = x >= 3 ? px[y * W * 3 + x - 3]! : 0;
    raw[rowStart + 1 + x] = (v - left) & 0xff;
  }
}

const ihdr = Buffer.alloc(13);
ihdr.writeUInt32BE(W, 0);
ihdr.writeUInt32BE(H, 4);
ihdr[8] = 8; // bit depth
ihdr[9] = 2; // colour type: truecolour RGB
ihdr[10] = 0;
ihdr[11] = 0;
ihdr[12] = 0;

const png = Buffer.concat([
  Buffer.from([0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a]),
  chunk('IHDR', ihdr),
  chunk('IDAT', deflateSync(raw, { level: 9 })),
  chunk('IEND', new Uint8Array(0)),
]);

const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? '/output';
mkdirSync(outDir, { recursive: true });
writeFileSync(join(outDir, 'entry.png'), png);
console.error(`wrote entry.png: ${png.length} bytes, ${W}x${H}`);
