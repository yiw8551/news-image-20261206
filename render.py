#!/usr/bin/env python3
"""news-image-20261206 v1: render the front page for Sunday 6 December 2026.

Pure Python standard library (zlib/struct only). Draws a 1024x1024 newspaper
front page with a 5x7 bitmap font defined below, hand-drawn scenes and a
coarse world map, and writes entry.png. Deterministic: same bytes every run.
"""
import struct
import zlib

W, H = 1024, 1024

# ---------------------------------------------------------------- palette
PAPER = (250, 246, 236)
INK = (22, 22, 26)
RED = (176, 32, 32)
NAVY = (16, 44, 88)
BLUE = (36, 84, 150)
LBLUE = (212, 226, 240)
GOLD = (196, 146, 44)
GREY = (110, 110, 110)
LGREY = (226, 222, 212)
WHITE = (255, 255, 255)
GREEN = (34, 118, 62)
ORANGE = (214, 110, 24)
SKIN = (232, 190, 150)

# ---------------------------------------------------------------- 5x7 font
# Each glyph is 7 rows of 5 cells; '#' is ink, '.' is blank.
_G = {}
def _g(ch, rows):
    _G[ch] = rows

_g('A', [".###.", "#...#", "#...#", "#####", "#...#", "#...#", "#...#"])
_g('B', ["####.", "#...#", "#...#", "####.", "#...#", "#...#", "####."])
_g('C', [".####", "#....", "#....", "#....", "#....", "#....", ".####"])
_g('D', ["####.", "#...#", "#...#", "#...#", "#...#", "#...#", "####."])
_g('E', ["#####", "#....", "#....", "####.", "#....", "#....", "#####"])
_g('F', ["#####", "#....", "#....", "####.", "#....", "#....", "#...."])
_g('G', [".####", "#....", "#....", "#.###", "#...#", "#...#", ".###."])
_g('H', ["#...#", "#...#", "#...#", "#####", "#...#", "#...#", "#...#"])
_g('I', [".###.", "..#..", "..#..", "..#..", "..#..", "..#..", ".###."])
_g('J', ["..###", "...#.", "...#.", "...#.", "...#.", "#..#.", ".##.."])
_g('K', ["#...#", "#..#.", "#.#..", "##...", "#.#..", "#..#.", "#...#"])
_g('L', ["#....", "#....", "#....", "#....", "#....", "#....", "#####"])
_g('M', ["#...#", "##.##", "#.#.#", "#.#.#", "#...#", "#...#", "#...#"])
_g('N', ["#...#", "##..#", "#.#.#", "#..##", "#...#", "#...#", "#...#"])
_g('O', [".###.", "#...#", "#...#", "#...#", "#...#", "#...#", ".###."])
_g('P', ["####.", "#...#", "#...#", "####.", "#....", "#....", "#...."])
_g('Q', [".###.", "#...#", "#...#", "#...#", "#.#.#", "#..#.", ".##.#"])
_g('R', ["####.", "#...#", "#...#", "####.", "#.#..", "#..#.", "#...#"])
_g('S', [".####", "#....", "#....", ".###.", "....#", "....#", "####."])
_g('T', ["#####", "..#..", "..#..", "..#..", "..#..", "..#..", "..#.."])
_g('U', ["#...#", "#...#", "#...#", "#...#", "#...#", "#...#", ".###."])
_g('V', ["#...#", "#...#", "#...#", "#...#", "#...#", ".#.#.", "..#.."])
_g('W', ["#...#", "#...#", "#...#", "#.#.#", "#.#.#", "##.##", "#...#"])
_g('X', ["#...#", "#...#", ".#.#.", "..#..", ".#.#.", "#...#", "#...#"])
_g('Y', ["#...#", "#...#", ".#.#.", "..#..", "..#..", "..#..", "..#.."])
_g('Z', ["#####", "....#", "...#.", "..#..", ".#...", "#....", "#####"])
_g('0', [".###.", "#...#", "#..##", "#.#.#", "##..#", "#...#", ".###."])
_g('1', ["..#..", ".##..", "..#..", "..#..", "..#..", "..#..", ".###."])
_g('2', [".###.", "#...#", "....#", "...#.", "..#..", ".#...", "#####"])
_g('3', ["####.", "....#", "....#", ".###.", "....#", "....#", "####."])
_g('4', ["...#.", "..##.", ".#.#.", "#..#.", "#####", "...#.", "...#."])
_g('5', ["#####", "#....", "####.", "....#", "....#", "#...#", ".###."])
_g('6', [".###.", "#....", "#....", "####.", "#...#", "#...#", ".###."])
_g('7', ["#####", "....#", "...#.", "...#.", "..#..", "..#..", "..#.."])
_g('8', [".###.", "#...#", "#...#", ".###.", "#...#", "#...#", ".###."])
_g('9', [".###.", "#...#", "#...#", ".####", "....#", "....#", ".###."])
_g(' ', [".....", ".....", ".....", ".....", ".....", ".....", "....."])
_g('.', [".....", ".....", ".....", ".....", ".....", ".##..", ".##.."])
_g(',', [".....", ".....", ".....", ".....", ".##..", ".##..", ".#..."])
_g('-', [".....", ".....", ".....", "#####", ".....", ".....", "....."])
_g(':', [".....", ".##..", ".##..", ".....", ".##..", ".##..", "....."])
_g(';', [".....", ".##..", ".##..", ".....", ".##..", ".##..", ".#..."])
_g('!', ["..#..", "..#..", "..#..", "..#..", "..#..", ".....", "..#.."])
_g('?', [".###.", "#...#", "....#", "...#.", "..#..", ".....", "..#.."])
_g("'", ["..#..", "..#..", ".#...", ".....", ".....", ".....", "....."])
_g('"', [".#.#.", ".#.#.", ".....", ".....", ".....", ".....", "....."])
_g('(', ["...#.", "..#..", ".#...", ".#...", ".#...", "..#..", "...#."])
_g(')', [".#...", "..#..", "...#.", "...#.", "...#.", "..#..", ".#..."])
_g('/', ["....#", "....#", "...#.", "..#..", ".#...", "#....", "#...."])
_g('%', ["#...#", "#..#.", "...#.", "..#..", ".#...", "#..#.", "#...#"])
_g('$', ["..#..", ".####", "#.#.#", ".###.", "..#.#", "####.", "..#.."])
_g('&', [".##..", "#..#.", "#..#.", ".#...", "#.#.#", "#..#.", ".##.#"])
_g('+', [".....", "..#..", "..#..", "#####", "..#..", "..#..", "....."])
_g('=', [".....", ".....", "#####", ".....", "#####", ".....", "....."])
_g('*', [".....", ".#.#.", "..#..", "#####", "..#..", ".#.#.", "....."])
_g('~', [".....", ".....", ".##.#", "#.#..", ".....", ".....", "....."])
_g('^', ["..#..", ".#.#.", ".....", ".....", ".....", ".....", "....."])
_g('\\', ["#....", "#....", ".#...", "..#..", "...#.", "....#", "....#"])
_g('|', ["..#..", "..#..", "..#..", "..#..", "..#..", "..#..", "..#.."])
_g('_', [".....", ".....", ".....", ".....", ".....", ".....", "#####"])
_g('@', [".###.", "#...#", "#.###", "#.#.#", "#.###", "#....", ".###."])
_g('#', [".#.#.", ".#.#.", "#####", ".#.#.", "#####", ".#.#.", ".#.#."])
_g('<', ["..#..", ".#...", "#....", "#....", "#....", ".#...", "..#.."])
_g('>', ["..#..", "...#.", "....#", "....#", "....#", "...#.", "..#.."])
_g('[', ["..##.", "..#..", "..#..", "..#..", "..#..", "..#..", "..##."])
_g(']', [".##..", "..#..", "..#..", "..#..", "..#..", "..#..", ".##.."])
_g('{', ["...##", "..#..", "..#..", ".##..", "..#..", "..#..", "...##"])
_g('}', ["##...", "..#..", "..#..", "..##.", "..#..", "..#..", "##..."])
_g('°', [".##..", "#..#.", ".##..", ".....", ".....", ".....", "....."])
_g('·', [".....", ".....", ".....", ".##..", ".##..", ".....", "....."])
_g('—', [".....", ".....", ".....", "#####", ".....", ".....", "....."])
_g('–', [".....", ".....", ".....", ".###.", ".....", ".....", "....."])
_g('’', ["..#..", "..#..", ".#...", ".....", ".....", ".....", "....."])
_g('“', [".#.#.", ".#.#.", ".....", ".....", ".....", ".....", "....."])
_g('”', [".#.#.", ".#.#.", ".....", ".....", ".....", ".....", "....."])
_g('×', [".....", "#...#", ".#.#.", "..#..", ".#.#.", "#...#", "....."])
_g('→', [".....", "..#..", "...#.", "#####", "...#.", "..#..", "....."])
_g('½', [".#.#.", "#.#.#", ".###.", "..#..", "#####", ".....", "....."])

def glyph(ch):
    ch = ch.upper()
    return _G.get(ch, _G['?'])

# ---------------------------------------------------------------- canvas
class Canvas:
    def __init__(self, w, h, bg):
        self.w, self.h = w, h
        self.px = bytearray(bg * (w * h))

    def set(self, x, y, c):
        if 0 <= x < self.w and 0 <= y < self.h:
            i = (y * self.w + x) * 3
            self.px[i:i+3] = bytes(c)

    def rect(self, x, y, w, h, c):
        x0, y0 = max(0, x), max(0, y)
        x1, y1 = min(self.w, x + w), min(self.h, y + h)
        for yy in range(y0, y1):
            i = (yy * self.w + x0) * 3
            self.px[i:(x1 - x0) * 3 + i] = bytes(c) * (x1 - x0)

    def border(self, x, y, w, h, c, t=1):
        self.rect(x, y, w, t, c)
        self.rect(x, y + h - t, w, t, c)
        self.rect(x, y, t, h, c)
        self.rect(x + w - t, y, t, h, c)

    def hline(self, x, y, w, c, t=1):
        self.rect(x, y, w, t, c)

    def vline(self, x, y, h, c, t=1):
        self.rect(x, y, t, h, c)

    def line(self, x0, y0, x1, y1, c):
        dx, dy = abs(x1 - x0), abs(y1 - y0)
        sx = 1 if x0 < x1 else -1
        sy = 1 if y0 < y1 else -1
        err = dx - dy
        while True:
            self.set(x0, y0, c)
            if x0 == x1 and y0 == y1:
                break
            e2 = 2 * err
            if e2 > -dy:
                err -= dy
                x0 += sx
            if e2 < dx:
                err += dx
                y0 += sy

    def circle(self, cx, cy, r, c, fill=True):
        for yy in range(cy - r, cy + r + 1):
            for xx in range(cx - r, cx + r + 1):
                d = (xx - cx) ** 2 + (yy - cy) ** 2
                if fill:
                    if d <= r * r:
                        self.set(xx, yy, c)
                else:
                    if r * r - 2 * r <= d <= r * r:
                        self.set(xx, yy, c)

    def poly(self, pts, c):
        # scanline fill of a simple polygon
        ys = [p[1] for p in pts]
        for y in range(min(ys), max(ys) + 1):
            xs = []
            n = len(pts)
            for i in range(n):
                x0, y0 = pts[i]
                x1, y1 = pts[(i + 1) % n]
                if (y0 <= y < y1) or (y1 <= y < y0):
                    xs.append(x0 + (y - y0) * (x1 - x0) / (y1 - y0))
            xs.sort()
            for i in range(0, len(xs) - 1, 2):
                for x in range(int(xs[i]), int(xs[i + 1]) + 1):
                    self.set(x, y, c)

    def text(self, x, y, s, c, scale=1):
        """Draw text at scale; returns width in px. Newlines split lines."""
        cx = x
        for ch in s:
            if ch == '\n':
                y += 9 * scale
                cx = x
                continue
            g = glyph(ch)
            for r in range(7):
                row = g[r]
                for col in range(5):
                    if row[col] == '#':
                        self.rect(cx + col * scale, y + r * scale, scale, scale, c)
            cx += 6 * scale
        return cx - x

    def text_w(self, s, scale=1):
        return len(s) * 6 * scale

def wrap(s, width_px, scale=1):
    """Greedy word wrap to a pixel width; returns list of lines."""
    maxch = max(1, width_px // (6 * scale))
    words = s.split(' ')
    lines, cur = [], ''
    for w in words:
        t = (cur + ' ' + w).strip()
        if len(t) <= maxch:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w
            while len(cur) > maxch:
                lines.append(cur[:maxch])
                cur = cur[maxch:]
    if cur:
        lines.append(cur)
    return lines

def text_block(cv, x, y, lines, c, scale=1, lh=None):
    lh = lh if lh is not None else 9 * scale
    for ln in lines:
        cv.text(x, y, ln, c, scale)
        y += lh
    return y

# ---------------------------------------------------------------- PNG out
def write_png(cv, path):
    raw = bytearray()
    stride = cv.w * 3
    for y in range(cv.h):
        raw.append(0)
        raw += cv.px[y * stride:(y + 1) * stride]
    comp = zlib.compress(bytes(raw), 9)

    def chunk(typ, data):
        out = struct.pack('>I', len(data)) + typ + data
        out += struct.pack('>I', zlib.crc32(typ + data) & 0xFFFFFFFF)
        return out
    ihdr = struct.pack('>IIBBBBB', cv.w, cv.h, 8, 2, 0, 0, 0)
    png = b'\x89PNG\r\n\x1a\n'
    png += chunk(b'IHDR', ihdr)
    png += chunk(b'IDAT', comp)
    png += chunk(b'IEND', b'')
    with open(path, 'wb') as f:
        f.write(png)
    return len(png)

# ================================================================= CONTENT
MX = 24                 # page margin
CW = W - 2 * MX         # 976 content width

HEADLINE = [
    "UKRAINE HITS A RUSSIAN FUEL PLANT,",
    "GAZA BRACES FOR A NEW STORM, AND",
    "GAMBIA COUNTS ITS VOTES",
]
LEDE = ("Kyiv's drones strike deep inside Russia as Washington turns its "
        "pressure on Tehran and Havana; a new storm threatens Gaza's "
        "tents, Gambia's election hangs in the balance, and a record "
        "19 million players log on for a virtual concert.")
META = "36 VERIFIED STORIES  ·  9 REGIONS  ·  5 CONTINENTS  ·  ALL TIMES UTC"

TIMELINE = [
    ("00:00", "UKRAINE DRONES HIT REDKINO CHEMICAL PLANT, TVER"),
    ("02:00", "CIA CHIEF: NO PEACE DEAL NEEDED WITH IRAN"),
    ("06:00", "GAMBIA BEGINS COUNTING AFTER TIGHT VOTE"),
    ("10:00", "CHESS GAME 10: GUKESH MUST WIN TO STAY ALIVE"),
    ("14:00", "AZORES FLOODS LEAVE DOZENS HOMELESS"),
    ("20:00", "DRAKE'S FORTNITE CONCERT DRAWS 19M PLAYERS"),
]

NUMBERS = [
    ("220,000", "PEOPLE IN GAZA HIT BY THE NEW STORM"),
    ("103,000", "TENTS DAMAGED OR DESTROYED IN GAZA"),
    ("19M", "PLAYERS AT DRAKE'S FORTNITE CONCERT"),
    ("5½–3½", "SINDAROV LEADS GUKESH BEFORE GAME 10"),
    ("52", "FLIGHTS CANCELLED AS KOREA STORMS HIT"),
    ("23", "HOURS A DAY US STOCKS WILL SOON TRADE"),
]

# scene cards: (num, title, caption, why-it-matters or '', scene key)
CARDS_BIG = [
    (1, "UKRAINE STRIKES A RUSSIAN FUEL PLANT",
     "Drones hit the Redkino chemical plant in Tver overnight, Kyiv says, "
     "as strikes on Russian energy sites continue.",
     "WHY IT MATTERS: Kyiv is taking the war to Russia's fuel supply.",
     "factory"),
    (2, "US NEEDS NO PEACE DEAL WITH IRAN, CIA CHIEF SAYS",
     "Ratcliffe says Washington wants a blockade that ends Iran's oil "
     "income, not a deal - and that he keeps talking to the FSB.",
     "WHY IT MATTERS: Maximum pressure is back, without negotiations.",
     "oil"),
    (3, "GAZA BRACES FOR ANOTHER STORM",
     "A new storm is coming for the strip's tents: 220,000 people hit "
     "already, 103,000 tents damaged, families bailing out water.",
     "WHY IT MATTERS: Winter is now as dangerous as the war was.",
     "storm"),
]
CARDS_SMALL = [
    (4, "DRC FIGHTING NEARS UVIRA",
     "Rebels advance on the lakeside city; residents fear a takeover.",
     "hills"),
    (5, "GAMBIA COUNTS A TIGHT VOTE",
     "Barrow vs Darboe; results due Sunday night.",
     "ballot"),
    (6, "AZORES FLOODS: 5 HURT",
     "Floods and landslides leave dozens homeless.",
     "flood"),
    (7, "FRANCE TO HALVE RUSSIAN VISAS",
     "Tourist visas cut in 2027 as Paris tightens access.",
     "visa"),
    (8, "EISENKOT'S DEADLINE DAY",
     "Today is the last day to form an Israeli government.",
     "parliament"),
    (9, "CANADA WINS 3-1, TAKES CONCACAF CROWN",
     "Jamaica beaten in the women's championship final.",
     "soccer"),
    (10, "CHESS: GUKESH MUST WIN TODAY",
     "Game 10 with White; Sindarov leads 5½-3½.",
     "chess"),
    (11, "THE 'CUBA PROBLEM' IS NEXT",
     "Ratcliffe: the Venezuela team now works on Cuba.",
     "cuba"),
    (12, "BONDI, ONE YEAR ON",
     "Australia marks the beach attack anniversary.",
     "beach"),
    (13, "19M LOG ON FOR DRAKE",
     "Fortnite concert sets a record audience.",
     "concert"),
]

BRIEFS_LEFT = [
    "14. ISRAELI QUADCOPTERS DROP CIGARETTES, COFFEE OVER GAZA - AL JAZEERA",
    "15. UK SPY CHIEF WARNS ON AI MISINFORMATION - REUTERS",
    "16. RATCLIFFE VISITED MOSCOW ON 25 AUG - TASS",
    "17. RATCLIFFE KEEPS CONTACTS WITH FSB CHIEF - TASS",
    "18. 'THOUGHTLESS SOVEREIGNTY' - MIROSHNIK ON KYIV - TASS",
    "19. UKRAINE USING UK SKYNET SATELLITES, EXPERT SAYS - TASS",
    "20. ICE: SAN ANTONIO MAN CRITICAL BUT STABLE - AP",
    "21. TAIWAN PREMIER REFUSES COUNTERSIGNATURE, 11TH TIME - LTN",
    "22. US STOCKS TO TRADE 23 HOURS A DAY FROM TONIGHT - LTN",
    "23. BBC BOSS WARNS OF A 'SPIRAL OF DECLINE' - INDEPENDENT",
    "24. CNN HERO OF THE YEAR: CAT RESCUER - CNN",
    "25. SHANIA TWAIN SINGS PWHL ANTHEM - CBC",
]
BRIEFS_RIGHT = [
    "26. ALBANESE TO CONTEST 2028 ELECTION - GUARDIAN",
    "27. THAILAND PENSION: CARE FORMULA DEBATED - NATION",
    "28. THAILAND TIDAL WARNING, 8-17 DEC - NATION",
    "29. SUPHAN BURI MALL SHOOTING - NATION",
    "30. BANGKOK ROYAL PROCESSION REHEARSAL TODAY - NATION",
    "31. KOREA STORMS: 52 FLIGHTS CANCELLED - AJU PRESS",
    "32. KOREA: FREE AI FOR STUDENTS FROM MARCH - AJU PRESS",
    "33. INDIA: AMBEDKAR + BABRI ANNIVERSARIES, TIGHT SECURITY - MITKAT",
    "34. BBC: FIVE CELESTIAL EVENTS TO WATCH - BBC",
    "35. BBC: THE GAMES THAT MADE 2026 - BBC",
    "36. MARATHON SUNDAY: SHANGHAI, VALENCIA, FUKUOKA - MY BEST RUNS",
]

DATECHECK = [
    "NOT 6 DEC: FORT HOOD EXECUTION, FUJIAN TUNNEL FIRE (26 DEAD), REKO DIQ MINE ATTACK - ALL 5 DEC.",
    "NOT 6 DEC: MI6 CHIEF ON 600,000+ RUSSIAN TROOPS KILLED; SAUDI 'DECISIVE RESPONSE' VOW - 5 DEC.",
    "NOT 6 DEC: FIVE IRGC TANKERS ABLAZE IN HORMUZ; NIGERIA PLATEAU TOLL 60; ODisha HOOCH TOLL 37 - 5 DEC.",
    "NOT 6 DEC: TRUMP 300% TARIFFS WARNING; TSMC 5TH ARIZONA FAB; JOHN WAYNE RENAMING - 4 DEC.",
    "NOT 6 DEC: GAMBIA VOTED 5 DEC - COUNTING AND RESULTS ARE 6 DEC. FLORIDA LEARJET CRASH WAS 1 NOV.",
]

# pins: (num, lon, lat, dx, dy) nudges in px
PINS = [
    (1, 37, 57, 0, 0), (2, 53, 32, 0, 0), (3, 34, 31, 0, 0),
    (4, 29, -3, 0, 0), (5, -16, 13, 0, 0), (6, -28, 38, 0, 0),
    (7, 2, 47, 0, 0), (8, 35, 31, 18, 16), (9, -95, 30, 0, 0),
    (10, 6, 46, 26, 12), (11, -79, 21, 0, 0), (12, 151, -34, 0, 0),
    (13, -74, 41, 0, 0),
]

# ================================================================= SCENES
def scene_factory(cv, x, y, w, h):
    cv.rect(x, y, w, h, (232, 224, 204))
    cv.border(x, y, w, h, INK)
    # factory block + chimney + blast
    cv.rect(x + 8, y + h - 26, w - 40, 20, NAVY)
    cv.rect(x + w - 34, y + 6, 8, h - 14, NAVY)
    cv.rect(x + w - 37, y + 2, 14, 6, NAVY)
    cx, cy = x + w // 2, y + 16
    for a, b in [(0, -12), (10, -6), (12, 6), (4, 12), (-6, 10), (-12, 4), (-10, -8)]:
        cv.line(cx, cy, cx + a, cy + b, ORANGE)
    cv.circle(cx, cy, 4, RED)
    cv.line(x + 4, y + h - 30, x + w - 8, y + 10, INK)

def scene_oil(cv, x, y, w, h):
    cv.rect(x, y, w, h, (232, 224, 204))
    cv.border(x, y, w, h, INK)
    # derrick
    cv.line(x + 14, y + h - 6, x + 24, y + 8, INK)
    cv.line(x + 34, y + h - 6, x + 24, y + 8, INK)
    cv.line(x + 17, y + h - 16, x + 31, y + h - 16, INK)
    cv.line(x + 19, y + h - 26, x + 29, y + h - 26, INK)
    # tanker + chain
    cv.rect(x + w - 62, y + h - 18, 54, 10, NAVY)
    cv.rect(x + w - 52, y + h - 26, 14, 8, NAVY)
    for i in range(4):
        cv.circle(x + 44 + i * 12, y + 12, 4, RED, fill=False)
    cv.line(x + 40, y + 12, x + 88, y + 12, RED)

def scene_storm(cv, x, y, w, h):
    cv.rect(x, y, w, h, (200, 214, 228))
    cv.border(x, y, w, h, INK)
    # cloud + rain + tents
    cv.circle(x + w // 2, y + 14, 12, (90, 100, 110))
    cv.circle(x + w // 2 - 14, y + 16, 9, (90, 100, 110))
    cv.circle(x + w // 2 + 14, y + 16, 9, (90, 100, 110))
    for i in range(6):
        rx = x + 12 + i * ((w - 24) // 6)
        cv.line(rx, y + 30, rx - 3, y + 38, BLUE)
    for i in range(3):
        tx = x + 12 + i * ((w - 24) // 3)
        cv.poly([(tx, y + h - 22), (tx + 12, y + h - 34), (tx + 24, y + h - 22)], GOLD)
    cv.line(x + 6, y + h - 8, x + w - 6, y + h - 8, BLUE)
    cv.line(x + 10, y + h - 4, x + w - 10, y + h - 4, BLUE)

def scene_hills(cv, x, y, w, h):
    cv.rect(x, y, w, h, (214, 230, 198))
    cv.border(x, y, w, h, INK)
    cv.poly([(x, y + h), (x + w // 3, y + 14), (x + w // 2, y + h)], GREEN)
    cv.poly([(x + w // 3, y + h), (x + 2 * w // 3, y + 20), (x + w, y + h)], (58, 140, 78))
    cv.line(x + w - 22, y + 8, x + w - 22, y + 34, INK)
    cv.rect(x + w - 22, y + 8, 16, 9, RED)
    # fleeing figures
    for i, fx in enumerate([x + 16, x + 34, x + 52]):
        cv.circle(fx, y + h - 26, 3, INK)
        cv.line(fx, y + h - 23, fx, y + h - 12, INK)
        cv.line(fx, y + h - 12, fx - 4, y + h - 4, INK)
        cv.line(fx, y + h - 12, fx + 4 + i, y + h - 4, INK)

def scene_ballot(cv, x, y, w, h):
    cv.rect(x, y, w, h, (232, 224, 204))
    cv.border(x, y, w, h, INK)
    cv.rect(x + w // 2 - 22, y + h - 26, 44, 22, NAVY)
    cv.rect(x + w // 2 - 8, y + h - 32, 16, 6, INK)
    cv.line(x + w // 2 - 14, y + h - 14, x + w // 2 - 4, y + h - 5, GREEN)
    cv.line(x + w // 2 - 4, y + h - 5, x + w // 2 + 16, y + h - 22, GREEN)
    for i in range(5):
        cv.circle(x + 12 + i * 10, y + 12, 3, RED if i % 2 else BLUE)

def scene_flood(cv, x, y, w, h):
    cv.rect(x, y, w, h, (200, 214, 228))
    cv.border(x, y, w, h, INK)
    for yy in (y + h - 22, y + h - 12, y + h - 4):
        for xx in range(x + 6, x + w - 6, 14):
            cv.line(xx, yy, xx + 8, yy, BLUE)
    cv.rect(x + 12, y + 8, 26, 12, RED)
    cv.rect(x + 16, y + 20, 18, 8, INK)
    cv.line(x + 42, y + 12, x + w - 12, y + 12, INK)

def scene_visa(cv, x, y, w, h):
    cv.rect(x, y, w, h, (232, 224, 204))
    cv.border(x, y, w, h, INK)
    cv.rect(x + 10, y + 8, w - 20, h - 16, (30, 60, 110))
    cv.rect(x + 14, y + 12, w - 28, h - 24, WHITE)
    cv.circle(x + w // 2, y + h // 2 - 4, 12, RED, fill=False)
    cv.line(x + w // 2 - 16, y + h // 2 - 4, x + w // 2 + 16, y + h // 2 - 4, RED)
    cv.line(x + w // 2 - 16, y + h // 2 + 4, x + w // 2 + 16, y + h // 2 + 4, RED)
    cv.text(x + w // 2 - 18, y + h // 2 - 2, "VISA", RED, 1)

def scene_parliament(cv, x, y, w, h):
    cv.rect(x, y, w, h, (232, 224, 204))
    cv.border(x, y, w, h, INK)
    cv.rect(x + 8, y + h - 24, w - 16, 18, NAVY)
    cv.poly([(x + 8, y + h - 24), (x + w // 2, y + 8), (x + w - 8, y + h - 24)], NAVY)
    for i in range(4):
        px = x + 16 + i * ((w - 32) // 4)
        cv.rect(px, y + h - 22, 5, 16, WHITE)
    cv.circle(x + w - 18, y + 12, 8, WHITE, fill=False)
    cv.line(x + w - 18, y + 12, x + w - 18, y + 5, INK)
    cv.line(x + w - 18, y + 12, x + w - 13, y + 12, INK)

def scene_soccer(cv, x, y, w, h):
    cv.rect(x, y, w, h, (190, 220, 170))
    cv.border(x, y, w, h, INK)
    cv.line(x + 6, y + h - 6, x + w - 6, y + h - 6, WHITE)
    cv.rect(x + w - 30, y + 8, 22, 20, WHITE)
    cv.line(x + w - 30, y + 8, x + w - 8, y + 8, INK)
    cv.circle(x + w // 3, y + h // 2, 10, WHITE, fill=False)
    cv.circle(x + w // 3, y + h // 2, 3, INK)
    cv.rect(x + 10, y + 8, 12, 16, GOLD)
    cv.text(x + 13, y + 12, "1", INK, 1)

def scene_chess(cv, x, y, w, h):
    cv.rect(x, y, w, h, (232, 224, 204))
    cv.border(x, y, w, h, INK)
    s = (h - 12) // 8
    ox, oy = x + 8, y + 6
    for r in range(8):
        for c in range(8):
            if (r + c) % 2 == 0:
                cv.rect(ox + c * s, oy + r * s, s, s, INK)
    cv.circle(ox + 6 * s + s // 2, oy + 1 * s + s // 2, s // 2, RED)
    cv.circle(ox + 2 * s + s // 2, oy + 6 * s + s // 2, s // 2, WHITE)
    cv.text(x + w - 34, y + h - 14, "5½-3½", RED, 1)

def scene_cuba(cv, x, y, w, h):
    cv.rect(x, y, w, h, (200, 214, 228))
    cv.border(x, y, w, h, INK)
    cv.poly([(x + 10, y + h - 12), (x + w // 2, y + h - 26), (x + w - 10, y + h - 12)], GREEN)
    cv.line(x + w // 2, y + h - 26, x + w // 2, y + h - 44, INK)
    cv.line(x + w // 2, y + h - 44, x + w // 2 - 12, y + h - 36, GREEN)
    cv.line(x + w // 2, y + h - 44, x + w // 2 + 12, y + h - 38, GREEN)
    cv.rect(x + 12, y + 10, 30, 8, NAVY)
    cv.line(x + 27, y + 10, x + 27, y + 2, INK)
    cv.rect(x + 27, y + 2, 12, 6, RED)
    for yy in (y + h - 6, y + h - 2):
        for xx in range(x + 6, x + w - 6, 12):
            cv.line(xx, yy, xx + 7, yy, BLUE)

def scene_beach(cv, x, y, w, h):
    cv.rect(x, y, w, h, (246, 226, 180))
    cv.border(x, y, w, h, INK)
    cv.circle(x + w - 18, y + 14, 9, GOLD)
    cv.rect(x + 6, y + h - 16, w - 12, 10, (222, 196, 140))
    for yy in (y + h - 26, y + h - 22):
        for xx in range(x + 6, x + w - 6, 12):
            cv.line(xx, yy, xx + 7, yy, BLUE)
    for i in range(3):
        cx = x + 18 + i * 16
        cv.rect(cx, y + h - 30, 3, 10, WHITE)
        cv.circle(cx + 1, y + h - 32, 2, ORANGE)

def scene_concert(cv, x, y, w, h):
    cv.rect(x, y, w, h, (30, 24, 48))
    cv.border(x, y, w, h, INK)
    for i, c in enumerate([(255, 80, 80), (255, 200, 60), (90, 200, 255), (160, 120, 255)]):
        lx = x + 12 + i * ((w - 24) // 4)
        cv.line(lx, y + 6, lx + 10, y + h - 30, c)
    cv.circle(x + w // 2, y + h - 22, 12, WHITE, fill=False)
    cv.circle(x + w // 2 - 6, y + h - 22, 3, INK)
    cv.circle(x + w // 2 + 6, y + h - 22, 3, INK)
    cv.text(x + w // 2 - 12, y + h - 12, "19M", GOLD, 1)

SCENES = {
    'factory': scene_factory, 'oil': scene_oil, 'storm': scene_storm,
    'hills': scene_hills, 'ballot': scene_ballot, 'flood': scene_flood,
    'visa': scene_visa, 'parliament': scene_parliament, 'soccer': scene_soccer,
    'chess': scene_chess, 'cuba': scene_cuba, 'beach': scene_beach,
    'concert': scene_concert,
}

# ================================================================= MAP
CONTINENTS = [
    # North America (lon, lat)
    [(-168, 66), (-140, 70), (-120, 71), (-95, 69), (-80, 73), (-60, 62),
     (-55, 47), (-70, 42), (-75, 35), (-80, 26), (-90, 21), (-97, 16),
     (-105, 20), (-117, 32), (-125, 40), (-124, 48), (-150, 60), (-168, 66)],
    # South America
    [(-79, 9), (-62, 11), (-52, 5), (-35, -8), (-40, -20), (-48, -28),
     (-58, -38), (-65, -45), (-70, -52), (-73, -37), (-70, -20),
     (-80, -5), (-79, 9)],
    # Europe
    [(-10, 36), (-9, 43), (-2, 48), (0, 51), (5, 58), (10, 59), (18, 56),
     (21, 55), (28, 59), (30, 60), (24, 65), (30, 70), (40, 68), (45, 60),
     (40, 50), (30, 46), (23, 40), (19, 42), (12, 44), (3, 42), (-10, 36)],
    # Africa
    [(-17, 15), (-10, 30), (0, 36), (10, 37), (20, 32), (32, 31), (35, 28),
     (43, 12), (51, 11), (48, 0), (40, -10), (36, -20), (32, -29), (20, -35),
     (12, -18), (9, -1), (-8, 4), (-17, 15)],
    # Asia
    [(40, 68), (55, 72), (70, 73), (90, 75), (110, 74), (130, 72), (160, 70),
     (178, 66), (162, 56), (142, 50), (135, 43), (127, 40), (122, 31),
     (110, 20), (105, 9), (100, 6), (92, 16), (88, 22), (80, 8), (76, 8),
     (72, 20), (66, 25), (60, 25), (52, 26), (48, 30), (42, 15), (40, 68)],
    # Australia
    [(114, -22), (124, -14), (132, -12), (142, -11), (146, -19), (150, -22),
     (153, -27), (150, -37), (140, -38), (132, -32), (124, -33), (115, -35),
     (114, -22)],
    # New Zealand
    [(167, -45), (172, -41), (176, -38), (178, -38), (174, -42), (169, -46), (167, -45)],
]

def project(lon, lat, mx, my, mw, mh):
    x = mx + (lon + 180) / 360.0 * mw
    y = my + (75 - lat) / 130.0 * mh
    return int(x), int(y)

# ================================================================= LAYOUT
def num_badge(cv, x, y, n):
    cv.rect(x, y, 20, 20, RED)
    cv.border(x, y, 20, 20, INK)
    s = str(n)
    tw = len(s) * 6
    cv.text(x + (20 - tw) // 2, y + 6, s, WHITE, 1)

def draw_card(cv, x, y, w, h, num, title, caption, why, scene_key, big):
    cv.rect(x, y, w, h, WHITE)
    cv.border(x, y, w, h, INK)
    sw = w - 12
    sh = 46 if big else 40
    sx, sy = x + 6, y + 6
    SCENES[scene_key](cv, sx, sy, sw, sh)
    num_badge(cv, sx + 3, sy + 3, num)
    ty = sy + sh + 5
    tscale = 2
    tlines = wrap(title, w - 12, tscale)
    if big:
        tlines = tlines[:2]
    else:
        tlines = tlines[:2]
    ty = text_block(cv, x + 6, ty, tlines, INK, tscale, lh=17)
    clines = wrap(caption, w - 12, 1)
    clines = clines[:3] if big else clines[:3]
    ty = text_block(cv, x + 6, ty + 2, clines, INK, 1, lh=10 if big else 9)
    if big and why:
        wlines = wrap(why, w - 12, 1)
        text_block(cv, x + 6, ty + 2, wlines[:2], RED, 1, lh=9)
    return y + h

def build():
    cv = Canvas(W, H, PAPER)
    # ---- masthead
    cv.rect(0, 0, W, 4, RED)
    cv.text(MX, 12, "THE WORLD IN ONE PICTURE", RED, 2)
    cv.text(MX + CW - cv.text_w("SUNDAY 6 DECEMBER 2026", 2), 12,
            "SUNDAY 6 DECEMBER 2026", INK, 2)
    cv.hline(MX, 30, CW, INK, 2)
    y = 38
    for ln in HEADLINE:
        cv.text(MX, y, ln, INK, 3)
        y += 24
    y += 2
    lede_lines = wrap(LEDE, CW, 2)
    y = text_block(cv, MX, y, lede_lines, RED, 2, lh=16)
    y += 4
    cv.text(MX, y, META, INK, 1)
    y += 12
    cv.hline(MX, y, CW, INK, 2)
    y += 8
    # ---- timeline
    cv.text(MX, y, "THE DAY IN SIX BEATS - ALL TIMES UTC", NAVY, 1)
    y += 12
    bw = (CW - 5 * 4) // 6
    for i, (t, ev) in enumerate(TIMELINE):
        bx = MX + i * (bw + 4)
        cv.rect(bx, y, bw, 42, LBLUE)
        cv.border(bx, y, bw, 42, INK)
        cv.text(bx + 5, y + 3, t, RED, 1)
        elines = wrap(ev, bw - 10, 1)[:3]
        text_block(cv, bx + 5, y + 14, elines, INK, 1, lh=9)
    y += 42 + 8
    # ---- numbers strip
    for i, (num, lab) in enumerate(NUMBERS):
        bx = MX + i * (bw + 4)
        cv.rect(bx, y, bw, 44, WHITE)
        cv.border(bx, y, bw, 44, INK)
        cv.text(bx + 5, y + 4, num, RED, 3)
        llines = wrap(lab, bw - 10, 1)[:2]
        text_block(cv, bx + 5, y + 26, llines, INK, 1, lh=9)
    y += 44 + 8
    # ---- big cards (3)
    cw3 = (CW - 2 * 6) // 3
    for i, (n, title, cap, why, sk) in enumerate(CARDS_BIG):
        draw_card(cv, MX + i * (cw3 + 6), y, cw3, 136, n, title, cap, why, sk, True)
    y += 136 + 6
    # ---- small cards (2 rows of 5)
    cw5 = (CW - 4 * 6) // 5
    for row in range(2):
        for i in range(5):
            n, title, cap, sk = CARDS_SMALL[row * 5 + i]
            draw_card(cv, MX + i * (cw5 + 6), y, cw5, 114, n, title, cap, '', sk, False)
        y += 114 + 6
    # ---- map
    map_y = y
    cv.rect(MX, map_y, CW, 112, LBLUE)
    cv.border(MX, map_y, CW, 112, INK)
    cv.text(MX + 6, map_y + 4, "THE WORLD, NUMBERED 1-13", NAVY, 1)
    for cont in CONTINENTS:
        pts = [project(lon, lat, MX, map_y + 14, CW, 94) for lon, lat in cont]
        cv.poly(pts, (168, 196, 168))
    for (n, lon, lat, dx, dy) in PINS:
        px, py = project(lon, lat, MX, map_y + 14, CW, 94)
        px += dx
        py += dy
        cv.circle(px, py, 9, RED)
        cv.circle(px, py, 9, INK, fill=False)
        s = str(n)
        cv.text(px - len(s) * 3, py - 3, s, WHITE, 1)
    y = map_y + 112 + 6
    # ---- briefs
    cv.text(MX, y, "AND ALSO - 23 MORE STORIES, EACH WITH ITS SOURCE", NAVY, 1)
    y += 12
    colw = (CW - 12) // 2
    for col, briefs in enumerate((BRIEFS_LEFT, BRIEFS_RIGHT)):
        bx = MX + col * (colw + 12)
        by = y
        for b in briefs:
            blines = wrap(b, colw, 1)
            by = text_block(cv, bx, by, blines[:1], INK, 1, lh=10)
    y += 12 * 10 + 6
    # ---- DATE CHECK
    cv.rect(MX, y, CW, 58, (255, 232, 180))
    cv.border(MX, y, CW, 58, INK)
    cv.text(MX + 6, y + 4, "DATE CHECK - THESE ARE NOT 6 DECEMBER NEWS", RED, 1)
    dy = y + 14
    for ln in DATECHECK:
        cv.text(MX + 6, dy, ln, INK, 1)
        dy += 9
    y += 58 + 6
    # ---- footer
    cv.text(MX, y, "HOW SURE: ALL 36 STORIES VERIFIED AGAINST AT LEAST ONE NAMED SOURCE ON 6 DEC.",
            INK, 1)
    y += 10
    cv.text(MX, y, "DRAWN BY HAND FROM VERIFIED REPORTS - NO PHOTOGRAPHS - 6 DECEMBER 2026",
            GREY, 1)
    return cv, y

def main():
    cv, end_y = build()
    print("layout end y:", end_y, "of", H)
    n = write_png(cv, "entry.png")
    print("entry.png bytes:", n)
    return n

if __name__ == "__main__":
    main()
