"""Dash art board 3: title screen, game screen, five level palettes, sprite and
background animation, all on NROM (one 8 KB CHR: 256 background + 256 sprite
tiles). The generator refuses to emit a program that breaks a hardware limit.

Usage: python3 generate.py out.asm, then: asm198x --dialect ca65 out.asm -o board.nes
"""
import math
import sys

W, H = 256, 240


class Canvas:
    def __init__(self):
        self.px = [[0] * W for _ in range(H)]
        self.attr = [[0] * 16 for _ in range(15)]
        self.lock = {}

    def area(self, x0, y0, x1, y1, pal):
        for ay in range(max(0, y0) // 16, (min(H, y1) - 1) // 16 + 1):
            for ax in range(max(0, x0) // 16, (min(W, x1) - 1) // 16 + 1):
                if self.lock.get((ay, ax), pal) != pal:
                    raise SystemExit(f"attribute clash at area {ax},{ay}: {self.lock[(ay, ax)]} vs {pal}")
                self.lock[(ay, ax)] = pal
                self.attr[ay][ax] = pal

    def put(self, x, y, c):
        if 0 <= x < W and 0 <= y < H:
            self.px[y][x] = c

    def get(self, x, y):
        return self.px[y][x] if 0 <= x < W and 0 <= y < H else 0


def circles(spec, floor=None):
    m = set()
    for cx, cy, r in spec:
        for y in range(int(cy - r) - 1, int(cy + r) + 2):
            for x in range(int(cx - r) - 1, int(cx + r) + 2):
                if (x - cx) ** 2 + (y - cy) ** 2 <= r * r and (floor is None or y <= floor):
                    m.add((x, y))
    return m


def edge_of(m, x, y, dirs=((1, 0), (-1, 0), (0, 1), (0, -1))):
    return any((x + dx, y + dy) not in m for dx, dy in dirs)


# ---------------------------------------------------------------------------
# Palettes. Index 0 of each is the shared backdrop (the sky).
# BG 0: status bar, clouds, spikes, flowers, logo panel text
# BG 1: grass edge, topsoil, floating ledge
# BG 2: deep earth, brick, fence, flagpole, tree trunk, logo
# BG 3: hills, bushes, tree canopy
# ---------------------------------------------------------------------------
LEVELS = [
    ("midday",    0x21, [0x0F, 0x31, 0x30], [0x07, 0x17, 0x2A], [0x07, 0x17, 0x27], [0x0F, 0x1A, 0x2A]),
    ("afternoon", 0x22, [0x0F, 0x32, 0x30], [0x07, 0x17, 0x29], [0x07, 0x17, 0x27], [0x0F, 0x19, 0x29]),
    ("sunset",    0x26, [0x0F, 0x27, 0x37], [0x07, 0x17, 0x19], [0x0F, 0x07, 0x17], [0x0F, 0x04, 0x14]),
    ("dusk",      0x12, [0x0F, 0x03, 0x23], [0x0F, 0x07, 0x0A], [0x0F, 0x07, 0x17], [0x0F, 0x02, 0x12]),
    ("night",     0x01, [0x0F, 0x00, 0x10], [0x0F, 0x07, 0x0B], [0x0F, 0x0F, 0x07], [0x0F, 0x0C, 0x1C]),
]
SP_PAL = [
    [0x0F, 0x16, 0x37],  # 0 runner
    [0x0F, 0x16, 0x30],  # 1 spiked mine
    [0x0F, 0x27, 0x38],  # 2 coin, sparkle, +1
    [0x0F, 0x10, 0x30],  # 3 dust, moon
]


def palette_bytes(level):
    _, sky, p0, p1, p2, p3 = level
    out = []
    for p in (p0, p1, p2, p3):
        out += [sky] + p
    for p in SP_PAL:
        out += [sky] + p
    return out


# ---------------------------------------------------------------------------
# Text: one tile per glyph, white on the status-bar black. All screens share it.
# ---------------------------------------------------------------------------
FONT = {
    '0': ["01110", "10011", "10101", "11001", "10001", "01110"],
    '1': ["00100", "01100", "00100", "00100", "00100", "01110"],
    '2': ["01110", "10001", "00110", "01100", "11000", "11111"],
    '3': ["11110", "00001", "01110", "00001", "00001", "11110"],
    '4': ["00110", "01010", "10010", "11111", "00010", "00010"],
    '5': ["11111", "10000", "11110", "00001", "10001", "01110"],
    '6': ["01110", "10000", "11110", "10001", "10001", "01110"],
    '7': ["11111", "00001", "00010", "00100", "01000", "01000"],
    '8': ["01110", "10001", "01110", "10001", "10001", "01110"],
    '9': ["01110", "10001", "01111", "00001", "00010", "01100"],
    'G': ["01110", "10000", "10111", "10001", "10001", "01110"],
    'A': ["01110", "10001", "10001", "11111", "10001", "10001"],
    'M': ["10001", "11011", "10101", "10001", "10001", "10001"],
    'E': ["11111", "10000", "11110", "10000", "10000", "11111"],
    'V': ["10001", "10001", "10001", "01010", "01010", "00100"],
    'R': ["11110", "10001", "11110", "10100", "10010", "10001"],
    'D': ["11110", "10001", "10001", "10001", "10001", "11110"],
    'S': ["01111", "10000", "01110", "00001", "00001", "11110"],
    'H': ["10001", "10001", "11111", "10001", "10001", "10001"],
    'P': ["11110", "10001", "11110", "10000", "10000", "10000"],
    'T': ["11111", "00100", "00100", "00100", "00100", "00100"],
    'L': ["10000", "10000", "10000", "10000", "10000", "11111"],
    'x': ["00000", "10001", "01010", "00100", "01010", "10001"],
    ' ': ["00000"] * 6,
}


def glyph_tile(ch):
    t = [[1] * 8 for _ in range(8)]
    for r, row in enumerate(FONT[ch]):
        for c, bit in enumerate(row):
            if bit == '1':
                t[r + 1][c + 1] = 3
    return tuple(map(tuple, t))


def text(cv, s, tx, ty):
    for i, ch in enumerate(s):
        for y, row in enumerate(glyph_tile(ch)):
            for x, c in enumerate(row):
                cv.put((tx + i) * 8 + x, ty * 8 + y, c)


# ---------------------------------------------------------------------------
# Scenery painters
# ---------------------------------------------------------------------------
def cloud(cv, cx, cy, s):
    m = circles([(cx - 10 * s, cy + 2 * s, 6 * s), (cx - 2 * s, cy - 2 * s, 8 * s),
                 (cx + 8 * s, cy, 7 * s), (cx + 15 * s, cy + 3 * s, 5 * s)], floor=cy + 7 * s)
    bottom = {}
    for (x, y) in m:
        bottom[x] = max(bottom.get(x, -1), y)
    for (x, y) in m:
        cv.put(x, y, 1 if edge_of(m, x, y) else (2 if y >= bottom[x] - 2 else 3))
    xs = [p[0] for p in m]; ys = [p[1] for p in m]
    cv.area(min(xs), min(ys), max(xs) + 1, max(ys) + 1, 0)


def hill(cv, cx, h, w, x_min=0, x_max=W):
    top = {x: 208 - h * math.exp(-2 * ((x - cx) / w) ** 2) for x in range(W)}
    m = {(x, y) for x in range(max(x_min, int(cx - 2 * w)), min(x_max, int(cx + 2 * w) + 1))
         for y in range(100, 208) if y >= top[x] and top[x] < 205}
    for (x, y) in m:
        if (x, y - 1) not in m or ((x - 1, y) not in m and x > x_min) or ((x + 1, y) not in m and x < x_max - 1):
            c = 1
        elif (x - 2, y) not in m or (x, y - 2) not in m:
            c = 3
        elif (x % 8 == 3 and y % 8 == 3) or (x % 8 == 7 and y % 8 == 7):
            c = 3
        else:
            c = 2
        cv.put(x, y, c)
    xs = [p[0] for p in m]; ys = [p[1] for p in m]
    cv.area(min(xs), min(ys), max(xs) + 1, 208, 3)


def bush(cv, bx, short=False):
    spec = [(bx + 6, 201, 6), (bx + 14, 197, 8), (bx + 23, 199, 7)] + ([] if short else [(bx + 30, 202, 5)])
    m = circles(spec, floor=207)
    for (x, y) in m:
        e = edge_of(m, x, y, ((1, 0), (-1, 0), (0, -1)))
        c = 1 if e else (2 if (x % 4 == 1 and y % 4 == 1) or (x, y + 3) not in m else 3)
        cv.put(x, y, c)
    xs = [p[0] for p in m]
    cv.area(min(xs), 188, max(xs) + 1, 208, 3)


def spikes(cv, x0):
    cv.area(x0, 192, x0 + 16, 208, 0)
    for sx in (x0, x0 + 8):
        for y in range(192, 204):
            half = (y - 192) * 4 // 11
            lo, hi = sx + 3 - half, sx + 4 + half
            for x in range(lo, hi + 1):
                c = 1 if x in (lo, hi) or y == 192 else (3 if x <= sx + 3 else 2)
                cv.put(x, y, c)
    for x in range(x0, x0 + 16):
        cv.put(x, 204, 1); cv.put(x, 205, 2); cv.put(x, 206, 2); cv.put(x, 207, 1)
    for x in (x0 + 3, x0 + 11):
        cv.put(x, 205, 3)
    for y in (205, 206):
        cv.put(x0, y, 1); cv.put(x0 + 15, y, 1)


def brick(cv, x0, y0):
    cv.area(x0, y0, x0 + 16, y0 + 16, 2)
    for y in range(y0, y0 + 16):
        for x in range(x0, x0 + 16):
            ly, lx = (y - y0) % 8, (x - x0 + (4 if (y - y0) // 8 else 0)) % 8
            c = 1 if ly == 7 or lx == 7 else (3 if ly == 0 or lx == 0 else 2)
            if x in (x0, x0 + 15) or y in (y0, y0 + 15):
                c = 1
            cv.put(x, y, c)


def ground(cv):
    cv.area(0, 208, 256, 224, 1)
    cv.area(0, 224, 256, 240, 2)
    for x in range(W):
        xm = x % 64
        tip = 1 if xm in (3, 4, 11, 19, 20, 27, 36, 44, 45, 52, 60) else 0
        tip += 1 if xm in (36, 52) else 0
        for y in range(208, 240):
            if y < 213 + tip:
                c = 3
            elif y == 213 + tip:
                c = 1
            else:
                c = 2
                if (xm, y) in ((6, 219), (14, 222), (25, 217), (29, 221), (40, 220), (55, 218),
                               (9, 229), (21, 236), (2, 238), (17, 226), (49, 237), (61, 227)):
                    c = 1
            cv.put(x, y, c)
        if cv.lock.get((12, x // 16)) == 3 and xm % 32 in (1, 6, 9, 14, 22, 29):
            cv.put(x, 207, 3)

    def rock(cx, cy, rx, ry):
        m = {(x, y) for y in range(cy - ry, cy + ry + 1) for x in range(cx - rx, cx + rx + 1)
             if ((x - cx) / (rx + 0.5)) ** 2 + ((y - cy) / (ry + 0.5)) ** 2 <= 1}
        for (x, y) in m:
            if edge_of(m, x, y):
                c = 1
            elif (x - 2, y) not in m or (x, y - 2) not in m:
                c = 3
            else:
                c = 2 if (x, y + 2) not in m else 3
            cv.put(x % W, y, c)
    for ox in range(0, W, 64):
        rock(ox + 10, 230, 5, 3)
        rock(ox + 27, 236, 2, 1)
        rock(ox + 43, 233, 4, 2)
        rock(ox + 57, 228, 2, 2)


def ledge(cv, x0, x1, y0):
    cv.area(x0, y0, x1, y0 + 16, 1)
    m = {(x, y) for x in range(x0, x1) for y in range(y0, y0 + 10)
         if not (x in (x0, x1 - 1) and y in (y0, y0 + 1, y0 + 9))}
    for (x, y) in m:
        xm = x % 32
        lip = y0 + 4 + (1 if xm in (3, 11, 19, 27) else 0)
        c = 1 if edge_of(m, x, y) else (3 if y < lip else (1 if y == lip else 2))
        cv.put(x, y, c)
    for rx in range(x0 + 8, x1, 16):
        cv.put(rx, y0 + 10, 1); cv.put(rx, y0 + 11, 1); cv.put(rx + 1, y0 + 12, 1)


def daisies(cv, x0, frame):
    """White flowers on short stems; frame 0/1 sway the heads one pixel."""
    cv.area(x0, 192, x0 + 16, 208, 0)
    for i, (fx, stem) in enumerate(((x0 + 2, 6), (x0 + 7, 9), (x0 + 12, 5))):
        lean = (1 if (i + frame) % 2 else 0)
        top = 207 - stem
        for y in range(top + 1, 208):
            cv.put(fx + (lean if y < top + 3 else 0), y, 1)
        hx = fx + lean
        for dx, dy in ((0, -1), (-1, 0), (1, 0), (0, 1)):
            cv.put(hx + dx, top + dy, 3)
        cv.put(hx, top, 2)


def fence(cv, x0, x1):
    cv.area(x0, 192, x1, 208, 2)
    for x in range(x0, x1):
        post = (x - x0) % 12 in (0, 1, 2)
        for y in range(194 if post else 196, 208):
            rail = y in (197, 198, 202, 203)
            if post:
                c = 1 if (x - x0) % 12 in (0, 2) or y == 194 else 3
            elif rail:
                c = 1 if y in (197, 202) else 2
            else:
                continue
            cv.put(x, y, c)


def flagpole(cv, x, frame):
    """Pole from the fence top to y=160 with a pennant that flutters (3 frames)."""
    cv.area(x, 160, x + 15, 192, 2)
    for y in range(161, 196):
        cv.put(x, y, 1); cv.put(x + 1, y, 3 if y > 162 else 1)
    cv.put(x, 160, 1); cv.put(x + 1, 160, 1)
    wave = (0, 1, 2)[frame]
    for col in range(12):
        dy = int(round(math.sin((col / 12 * 2 + wave / 3) * math.pi) * 1.5))
        length = 7 - col // 2
        for row in range(length):
            y = 162 + dy + (col // 2) // 2 + row
            c = 1 if row in (0, length - 1) or col == 11 else (2 if (col + wave) % 4 == 0 else 3)
            cv.put(x + 2 + col, y, c)


def tree(cv, cx):
    """Round canopy (palette 3) on a trunk (palette 2) in its own 16x16 areas."""
    trunk_x0 = cx - 8
    cv.area(trunk_x0, 192, trunk_x0 + 16, 208, 2)
    for y in range(184, 208):
        for x in range(cx - 3, cx + 3):
            c = 1 if x in (cx - 3, cx + 2) else (3 if x == cx - 2 else 2)
            cv.put(x, y, c)
    for x in range(cx - 6, cx + 6):
        cv.put(x, 207, 1 if x in (cx - 6, cx + 5) else cv.get(x, 207))
    m = circles([(cx - 9, 170, 10), (cx + 9, 170, 10), (cx, 160, 12), (cx, 176, 10)], floor=187)
    for (x, y) in m:
        if edge_of(m, x, y):
            c = 1
        elif (x - 2, y) not in m or (x, y - 2) not in m:
            c = 3
        elif (x % 8 == 3 and y % 8 == 3) or (x % 8 == 7 and y % 8 == 7):
            c = 3
        else:
            c = 2
        cv.put(x, y, c)
    xs = [p[0] for p in m]; ys = [p[1] for p in m]
    cv.area(min(xs), min(ys), max(xs) + 1, 192, 3)


LOGO = {
    'D': ["11110", "11011", "11011", "11011", "11011", "11011", "11011", "11110"],
    'A': ["01110", "11011", "11011", "11111", "11011", "11011", "11011", "11011"],
    'S': ["01111", "11000", "11000", "01110", "00011", "00011", "00011", "11110"],
    'H': ["11011", "11011", "11011", "11111", "11011", "11011", "11011", "11011"],
}


def logo(cv, word, x0, y0, cell=4, gap=6, depth=3):
    face = set()
    x = x0
    for ch in word:
        for r, row in enumerate(LOGO[ch]):
            for c, bit in enumerate(row):
                if bit == '1':
                    for yy in range(cell):
                        for xx in range(cell):
                            face.add((x + c * cell + xx, y0 + r * cell + yy))
        x += len(LOGO[ch][0]) * cell + gap
    side = {(px + d, py + d) for (px, py) in face for d in range(1, depth + 1)} - face
    body = face | side
    outline = {(px + dx, py + dy) for (px, py) in body for dx in (-1, 0, 1) for dy in (-1, 0, 1)} - body
    for (px, py) in outline:
        cv.put(px, py, 1)
    for (px, py) in side:
        cv.put(px, py, 2)
    for (px, py) in face:
        cv.put(px, py, 3)
    xs = [p[0] for p in outline]; ys = [p[1] for p in outline]
    cv.area(min(xs), min(ys), max(xs) + 1, max(ys) + 1, 2)


def world(cv, frame, hazards=True):
    """The shared outdoor scene. `frame` selects the background animation frame."""
    for cx, cy, s in ((176, 48, 1.0), (56, 64, 1.0), (224, 96, 0.75), (120, 104, 0.75)) if hazards else \
                     ((40, 40, 1.0), (216, 32, 1.0), (200, 104, 0.75), (48, 112, 0.75)):
        cloud(cv, cx, cy, s)
    hill(cv, 20, 56, 34, x_max=78)
    tree(cv, 216)
    bush(cv, 4)
    bush(cv, 112, short=True)
    bush(cv, 226)
    daisies(cv, 96, frame % 2)
    fence(cv, 144, 176)
    flagpole(cv, 164, frame % 3)
    if hazards:
        spikes(cv, 80)
        brick(cv, 176, 192)
        ledge(cv, 96, 160, 160)
    ground(cv)


# ---------------------------------------------------------------------------
# Build both screens and the animated background variants
# ---------------------------------------------------------------------------
def status_bar(cv):
    for y in range(24):
        for x in range(W):
            cv.put(x, y, 1)
    cv.area(0, 0, 256, 24, 0)
    text(cv, "002", 2, 1)
    text(cv, "L1", 14, 1)
    text(cv, "x2", 27, 1)


def build_game(frame):
    cv = Canvas()
    status_bar(cv)
    world(cv, frame)
    return cv


def build_title(frame):
    cv = Canvas()
    world(cv, frame, hazards=False)
    logo(cv, "DASH", 76, 48)
    for y in range(124, 140):
        for x in range(72, 184):
            cv.put(x, y, 1)
    cv.area(72, 124, 184, 140, 0)
    text(cv, "PRESS START", 10, 16)
    return cv


bg_tiles = []


def tile_index(t):
    if t not in bg_tiles:
        bg_tiles.append(t)
    return bg_tiles.index(t)


def cut(cv):
    nt = []
    for ty in range(30):
        for tx in range(32):
            nt.append(tile_index(tuple(tuple(cv.px[ty * 8 + y][tx * 8 + x] for x in range(8)) for y in range(8))))
    attr = []
    for ay in range(8):
        for ax in range(8):
            def q(dy, dx):
                yy, xx = ay * 2 + dy, ax * 2 + dx
                return cv.attr[yy][xx] if yy < 15 else 0
            attr.append(q(0, 0) | q(0, 1) << 2 | q(1, 0) << 4 | q(1, 1) << 6)
    return nt, attr


BG_FRAMES = 6                        # flag has 3 frames, flowers 2: six-step cycle
game_frames = [cut(build_game(f)) for f in range(BG_FRAMES)]
title_frames = [cut(build_title(f)) for f in range(BG_FRAMES)]
for ch in FONT:
    tile_index(glyph_tile(ch))


def anim_writes(frames):
    """Per frame, the nametable cells that differ from frame 0."""
    base = frames[0][0]
    cells = sorted({i for nt, _ in frames for i in range(960) if nt[i] != base[i]})
    return cells, [[nt[i] for i in cells] for nt, _ in frames]


game_cells, game_anim = anim_writes(game_frames)
title_cells, title_anim = anim_writes(title_frames)

# ---------------------------------------------------------------------------
# Sprites
# ---------------------------------------------------------------------------
HEAD = [
    "......KKKK......",
    "....KKKKKKKK....",
    "...KKKKKKKKKK...",
    "...KKKKKKSSSKK..",
    "..KKKKKSSSSSSK..",
    "...KKKSSSSKSSK..",
    "...KKSSSSSKSSK..",
    "....KSSSSSSSSK..",
    ".....KSSSSSSK...",
    "......KKKKKK....",
]
ARM_FWD = [".....KRRRRRRK...", "....KRRRRRRRRK..", "...KRRKRRRRRKSSK", "..KSSKRRRRRRKKK.", "..KSSKRRRRRRK...", "...KKKRRRRRRK..."]
ARM_MID = [".....KRRRRRRK...", "....KRRRRRRRK...", "....KRRRRRRRK...", "....KRSSRRRRK...", "....KKSSRRRRK...", "....KKKRRRRRK..."]
ARM_BACK = [".....KRRRRRRK...", "....KRRRRRRRRK..", "...KSSKRRRRRKSSK", "...KSSKRRRRRKKK.", "....KKKRRRRRK...", "....KRRRRRRRK..."]
LEGS = [
    ["....KKKKKKKKK...", "....KKKKKKKKKK..", "...KKKK...KKKK..", "..KKKK.....KKKK.", ".KKKK.......KKK.", ".KRRK.......KRRK", "KRRRK.......KRRK", "KKKK.........KKK"],
    ["....KKKKKKKKK...", "....KKKKKKKKK...", "...KKKK..KKKK...", "..KKKK...KKKK...", "..KKK....KKKK...", ".KRRK....KRRRK..", ".KRRRK...KKKKK..", ".KKKK...........",],
    ["....KKKKKKKKK...", ".....KKKKKKK....", ".....KKKKKK.....", "......KKKKK.....", "......KKKKK.....", ".....KRRRRK.....", ".....KRRRRRK....", ".....KKKKKKK...."],
    ["....KKKKKKKKK...", ".....KKKKKKKK...", "....KKKK.KKKKK..", "...KKKK...KKKKK.", "..KRRK.....KKKK.", "..KRRRK.....KRRK", "...KKKK....KRRRK", "...........KKKK."],
    ["....KKKKKKKKK...", "...KKKKKKKKKK...", "..KKKK....KKKK..", ".KKKK......KKKK.", ".KKK........KKKK", "KRRK........KRRK", "KRRRK.......KRRK", "KKKK.........KK."],
    ["....KKKKKKKKK...", ".....KKKKKKKK...", ".....KKKKK.KKK..", "......KKKK..KKK.", "......KKKK..KRRK", ".....KRRRK..KRRK", ".....KRRRRK..KK.", ".....KKKKKK....."],
]
RUN_FRAMES = []
for i, (arms, bob) in enumerate(((ARM_FWD, 0), (ARM_FWD, 0), (ARM_MID, -1), (ARM_BACK, 0), (ARM_BACK, 0), (ARM_MID, -1))):
    RUN_FRAMES.append((HEAD + arms + LEGS[i], bob))
HURT = HEAD[:3] + ["...KKKKKKKKKK...", "..KKKKSSSSSSK...", "..KKSSKSSKSSK...", "..KKSSSSSSSSK...", "...KSSKKKKSK....", "....KSSSSSSK....", ".....KKKKKK....."] + \
    ["..KK.KRRRRK.KK..", ".KSSKRRRRRRKSSK.", ".KSSKRRRRRRKSSK.", "..KKKRRRRRRKKK..", "....KRRRRRRK....", "....KRRRRRRK...."] + \
    ["....KKKKKKKK....", "...KKKK..KKKK...", "..KKKK....KKKK..", "..KKK......KKK..", "..KRRK....KRRK..", ".KRRRK....KRRRK.", ".KKKK......KKKK.", "................"]
RUNMAP = {'.': 0, 'K': 1, 'R': 2, 'S': 3}


def mine_frame(rot):
    rows = [["."] * 16 for _ in range(16)]
    for ang in range(0, 360, 45):
        a = math.radians(ang + rot)
        ca, sa = math.cos(a), math.sin(a)
        for t in (4.5, 5.5, 6.5, 7.3):
            for w in (-0.7, 0.0, 0.7) if t < 6 else (0.0,):
                x = int(round(7.5 + t * ca - w * sa)); y = int(round(7.5 + t * sa + w * ca))
                if 0 <= x < 16 and 0 <= y < 16:
                    rows[y][x] = "K" if t > 7 else "W"
    for y in range(16):
        for x in range(16):
            r = math.hypot(x - 7.5, y - 7.5)
            if r <= 4.2:
                rows[y][x] = "R"
            elif r <= 5.1 and rows[y][x] != "W":
                rows[y][x] = "K"
    for (x, y) in ((6, 5), (5, 6), (6, 6), (7, 5)):
        rows[y][x] = "W"
    return ["".join(r) for r in rows]


MINEMAP = {'.': 0, 'K': 1, 'R': 2, 'W': 3}
MINE_FRAMES = [mine_frame(r) for r in (0, 11.25, 22.5, 33.75)]


def coin_frame(sx):
    rows = []
    for y in range(16):
        row = ""
        for x in range(16):
            dx = (x - 7.5) / max(sx, 0.1); dy = (y - 7.5)
            r = math.hypot(dx, dy)
            if r > 6.9:
                row += "."
            elif r > 6.0:
                row += "D"
            elif r > 5.0 or (sx <= 0.5 and dx > 0.3) or (abs(x - 7.5) < 1.1 * max(sx, 0.4) and abs(dy) < 3.2):
                row += "Y"
            else:
                row += "W"
        rows.append(row)
    return rows


COINMAP = {'.': 0, 'D': 1, 'Y': 2, 'W': 3}
COIN_FRAMES = [coin_frame(s) for s in (1.0, 0.62, 0.3, 0.1)]
SPARKLE = [
    ["........", "........", "...W....", "..WWW...", "...W....", "........", "........", "........"],
    ["...W....", "...W....", "...Y....", "WWYWYWW.", "...Y....", "...W....", "...W....", "........"],
    ["W.....W.", ".Y...Y..", "........", "...W....", "........", ".Y...Y..", "W.....W.", "........"],
]
DUST = [
    ["................", "................", "................", "................", "................", "...KK.....KK....", "..KWWK...KWWK...", "..KKKK...KKKK..."],
    ["................", "................", "................", "..KK.......KK...", ".KWWK.....KWWK..", "KWWWWK...KWWWWK.", ".KWWK.....KWWK..", "..KK.......KK..."],
    ["................", ".K...........K..", "KWK.........KWK.", ".K...........K..", "................", "................", "................", "................"],
]
DUSTMAP = {'.': 0, 'K': 1, 'Y': 2, 'W': 3}
PLUS1 = ["..KK....KKK.....", "..KK...KKYK.....", "KKYYKK.KKYK.....", "KYYYYK..KYK.....", "KKYYKK..KYK.....", "..KK...KKYKK....", "..KK...KYYYK....", "........KKK....."]
MOON = [
    ".....KKKKK......", "...KKWWWWWKK....", "..KWWWWWWYWWK...", ".KWWYWWWWWWWWK..", ".KWWWWWWWWWYWK..", "KWWWWWYYWWWWWWK.", "KWWWWWYYWWWWWWK.", "KWWWWWWWWWWWWWK.",
    "KWYWWWWWWWWYWWK.", "KWWWWWWWWWWWWWK.", ".KWWWWWYWWWWWK..", ".KWWWWWWWWWWWK..", "..KWWWWWWWWWK...", "...KKWWWWWKK....", ".....KKKKK......", "................",
]
LIFE = ["..KKKK..", ".KKKKKK.", "KKKKKSSK", "KKKSSKSK", ".KSSSSSK", "..KSSSK.", "..KRRRK.", ".KRRRRRK"]

sprite_tiles = []


def sprite(rows, cmap, x, y, pal):
    out = []
    w = len(rows[0]); h = len(rows)
    for ty in range(0, h, 8):
        for tx in range(0, w, 8):
            px = tuple(tuple(cmap[(rows[ty + yy] if ty + yy < h else '.' * w)[tx + xx]] for xx in range(8)) for yy in range(8))
            if not any(any(r) for r in px):
                continue
            if px not in sprite_tiles:
                sprite_tiles.append(px)
            out.append((y + ty - 1, sprite_tiles.index(px), pal, x + tx))
    return out


STEPS = 12   # sprite animation cycle: 6 run frames, 4 mine and coin frames, 3 sparkle and dust frames


def sprite_step(step, screen, level):
    s = []
    if screen == 'title':
        frame, bob = RUN_FRAMES[step % 6]
        s += sprite(frame, RUNMAP, 40, 184 + bob, 0)
        s += sprite(DUST[step % 3], DUSTMAP, 26, 200, 3)
        return s
    s += sprite(LIFE, RUNMAP, 206, 8, 0)
    frame, bob = RUN_FRAMES[step % 6]
    s += sprite(frame, RUNMAP, 120, 136 + bob, 0)
    s += sprite(PLUS1, DUSTMAP if False else {'.': 0, 'K': 1, 'Y': 2, 'W': 3}, 124, 116 - (step % 6), 2)
    s += sprite(MINE_FRAMES[step % 4], MINEMAP, 56, 192, 1)
    for (cx, cy) in ((60, 120), (140, 136), (232, 128)):
        s += sprite(COIN_FRAMES[step % 4], COINMAP, cx, cy, 2)
    s += sprite(SPARKLE[step % 3], {'.': 0, 'Y': 2, 'W': 3}, 76, 114, 2)
    s += sprite(DUST[step % 3], DUSTMAP, 106, 152, 3)
    if level == 4:
        s += sprite(MOON, DUSTMAP, 208, 32, 3)
    return s


def oam_block(spr):
    for line in range(240):
        n = sum(1 for (y, _, _, _) in spr if y + 1 <= line < y + 9)
        if n > 8:
            raise SystemExit(f"scanline {line}: {n} sprites (limit 8)")
    if len(spr) > 64:
        raise SystemExit(f"{len(spr)} sprites (limit 64)")
    b = []
    for (y, t, p, x) in spr:
        b += [y & 0xFF, t, p, x & 0xFF]
    return b + [0xFF] * (256 - len(b))


title_oam = [oam_block(sprite_step(i, 'title', 0)) for i in range(STEPS)]
game_oam = [[oam_block(sprite_step(i, 'game', lv)) for i in range(STEPS)] for lv in range(5)]

if len(bg_tiles) > 256 or len(sprite_tiles) > 256:
    raise SystemExit(f"tile budget: bg {len(bg_tiles)}, sprites {len(sprite_tiles)}")
print(f"bg tiles {len(bg_tiles)}/256 (incl. {len(FONT)} text glyphs, both screens, all anim frames); "
      f"sprite tiles {len(sprite_tiles)}/256; anim cells game {len(game_cells)} title {len(title_cells)}", file=sys.stderr)


# ---------------------------------------------------------------------------
# Emit the program
# ---------------------------------------------------------------------------
def chr_bytes(tile):
    p0 = [sum(((tile[y][x] & 1) << (7 - x)) for x in range(8)) for y in range(8)]
    p1 = [sum(((tile[y][x] >> 1) << (7 - x)) for x in range(8)) for y in range(8)]
    return p0 + p1


def rows_of(data, n=16):
    return "\n".join("    .byte " + ",".join(f"${b & 0xFF:02X}" for b in data[i:i + n]) for i in range(0, len(data), n))


def anim_table(label, base, cells, frames):
    """Per frame: count, then (hi, lo, tile) for each cell."""
    out = [f"{label}:"]
    for f in range(BG_FRAMES):
        data = []
        for i, c in enumerate(cells):
            addr = base + c
            data += [addr >> 8, addr & 0xFF, frames[f][i]]
        out.append(f"{label}_{f}:")
        out.append(rows_of(data, 15) if data else "")
    out.append(f"{label}_lo: .byte " + ",".join(f"<{label}_{f}" for f in range(BG_FRAMES)))
    out.append(f"{label}_hi: .byte " + ",".join(f">{label}_{f}" for f in range(BG_FRAMES)))
    return "\n".join(out)


TITLE_FRAMES_SHOWN = 240      # then the game screen, 150 frames per level
LEVEL_FRAMES = 150
pals = [b for lv in LEVELS for b in palette_bytes(lv)]
oam_all = [b for blk in title_oam for b in blk] + [b for lv in game_oam for blk in lv for b in blk]
bg_chr = [b for t in bg_tiles for b in chr_bytes(t)]
sp_chr = [b for t in sprite_tiles for b in chr_bytes(t)]

asm = f"""; Dash art board — generated by generate.py. Title, then five levels, animated.
PPUCTRL = $2000
PPUMASK = $2001
PPUSTATUS = $2002
OAMADDR = $2003
PPUSCROLL = $2005
PPUADDR = $2006
PPUDATA = $2007
OAMDMA = $4014
NCELLS_GAME = {len(game_cells)}
NCELLS_TITLE = {len(title_cells)}

.segment "ZEROPAGE"
ptr: .res 2
src: .res 2
frame_lo: .res 1
frame_hi: .res 1
tick: .res 1
step: .res 1
bgstep: .res 1
screen: .res 1        ; 0 title, 1 game
level: .res 1
want_pal: .res 1      ; level whose palette the NMI should load, $FF none
hurt: .res 1
nmi_done: .res 1

.segment "OAM"
oam_buffer: .res 256

.segment "HEADER"
    .byte "NES", $1A, 2, 1, $01, $00, 0,0,0,0,0,0,0,0

.segment "CODE"
reset:
    sei
    cld
    ldx #$40
    stx $4017
    ldx #$FF
    txs
    inx
    stx PPUCTRL
    stx PPUMASK
    stx $4010
@v1: bit PPUSTATUS
    bpl @v1
    lda #0
    ldx #0
@clr: sta $00, x
    inx
    bne @clr
@v2: bit PPUSTATUS
    bpl @v2
    ; nametable 0 = game, nametable 1 = title (vertical mirroring)
    lda #$20
    ldx #<game_screen
    ldy #>game_screen
    jsr load_nt
    lda #$24
    ldx #<title_screen
    ldy #>title_screen
    jsr load_nt
    lda #0
    jsr load_pal
    lda #$FF
    sta want_pal
    jsr build_oam
    bit PPUSTATUS
    lda #0
    sta PPUSCROLL
    sta PPUSCROLL
    lda #%10001001        ; NMI, sprites at $1000, show nametable 1 (title)
    sta PPUCTRL
    lda #%00011110
    sta PPUMASK

main:
    lda #0
    sta nmi_done
@wait: lda nmi_done
    beq @wait
    ; --- clock ---
    inc frame_lo
    bne :+
    inc frame_hi
:   inc tick
    lda tick
    cmp #6
    bcc @no_step
    lda #0
    sta tick
    inc step
    lda step
    cmp #{STEPS}
    bcc :+
    lda #0
    sta step
:   inc bgstep
    lda bgstep
    cmp #{BG_FRAMES}
    bcc @no_step
    lda #0
    sta bgstep
@no_step:
    ; --- which screen and level: title for {TITLE_FRAMES_SHOWN} frames, then {LEVEL_FRAMES} per level ---
    jsr sequence
    ; --- hurt flash every 128 frames for 16 frames, game screen only ---
    lda frame_lo
    and #%01110000
    cmp #%01110000
    bne :+
    lda screen
    beq :+
    lda #1
    bne :++
:   lda #0
:   sta hurt
    jsr build_oam
    jmp main

; A = nametable high byte, X/Y = source of 1024 bytes
load_nt:
    bit PPUSTATUS
    sta PPUADDR
    lda #0
    sta PPUADDR
    stx ptr
    sty ptr+1
    ldx #4
    ldy #0
@l: lda (ptr), y
    sta PPUDATA
    iny
    bne @l
    inc ptr+1
    dex
    bne @l
    rts

; A = level; writes 32 palette bytes (call only in vblank or with rendering off)
load_pal:
    asl
    asl
    asl
    asl
    asl
    tax
    bit PPUSTATUS
    lda #$3F
    sta PPUADDR
    lda #$00
    sta PPUADDR
    ldy #32
@p: lda palettes, x
    sta PPUDATA
    inx
    dey
    bne @p
    rts

sequence:
    ; frames since power-on in frame_hi:frame_lo; title until {TITLE_FRAMES_SHOWN}
    lda screen
    bne @in_game
    lda frame_hi
    bne @start_game
    lda frame_lo
    cmp #{TITLE_FRAMES_SHOWN}
    bcc @done
@start_game:
    lda #1
    sta screen
    lda #0
    sta level
    sta frame_lo
    sta frame_hi
    sta want_pal
    rts
@in_game:
    lda frame_lo
    cmp #{LEVEL_FRAMES}
    bcc @done
    lda #0
    sta frame_lo
    inc level
    lda level
    cmp #5
    bcc :+
    lda #0
    sta level
:   sta want_pal
@done:
    rts

; copy the precomputed OAM block for (screen, level, step) into oam_buffer
build_oam:
    lda screen
    bne @game
    lda step
    jmp @copy
@game:
    lda level
    asl
    asl
    sta ptr
    asl
    clc
    adc ptr               ; level * 12
    adc #{STEPS}
    adc step
@copy:
    clc
    adc #>oam_frames
    sta src+1
    lda #0
    sta src
    ldy #0
@c: lda (src), y
    sta oam_buffer, y
    iny
    bne @c
    lda hurt              ; hurt flash: white the runner's colours for the flash
    beq @out
    lda frame_lo
    and #%00000100
    beq @out
    ldx #0
@h: lda oam_buffer+2, x
    bne :+
    lda #3
    sta oam_buffer+2, x
:   inx
    inx
    inx
    inx
    bne @h
@out:
    rts

nmi:
    pha
    txa
    pha
    tya
    pha
    lda #0
    sta OAMADDR
    lda #>oam_buffer
    sta OAMDMA
    lda want_pal
    cmp #$FF
    beq @no_pal
    jsr load_pal
    lda #$FF
    sta want_pal
@no_pal:
    ; background animation: rewrite the cells that change, for this bg step
    ldx bgstep
    lda screen
    bne @game_anim
    lda title_anim_lo, x
    sta ptr
    lda title_anim_hi, x
    sta ptr+1
    ldx #NCELLS_TITLE
    jmp @anim
@game_anim:
    lda game_anim_lo, x
    sta ptr
    lda game_anim_hi, x
    sta ptr+1
    ldx #NCELLS_GAME
@anim:
    ldy #0
    cpx #0
    beq @anim_done
@cell:
    bit PPUSTATUS
    lda (ptr), y
    sta PPUADDR
    iny
    lda (ptr), y
    sta PPUADDR
    iny
    lda (ptr), y
    sta PPUDATA
    iny
    dex
    bne @cell
@anim_done:
    bit PPUSTATUS
    lda #0
    sta PPUSCROLL
    sta PPUSCROLL
    lda screen
    beq :+
    lda #%10001000        ; game: nametable 0
    bne :++
:   lda #%10001001        ; title: nametable 1
:   sta PPUCTRL
    lda #1
    sta nmi_done
    pla
    tay
    pla
    tax
    pla
irq:
    rti

palettes:
{rows_of(pals)}
game_screen:
{rows_of(game_frames[0][0] + game_frames[0][1])}
title_screen:
{rows_of(title_frames[0][0] + title_frames[0][1])}
{anim_table('game_anim', 0x2000, game_cells, game_anim)}
{anim_table('title_anim', 0x2400, title_cells, title_anim)}

.align 256
oam_frames:
{rows_of(oam_all)}

.segment "VECTORS"
    .word nmi, reset, irq

.segment "CHARS"
{rows_of(bg_chr)}
    .res 4096 - {len(bg_chr)}, $00
{rows_of(sp_chr)}
    .res 4096 - {len(sp_chr)}, $00
"""
open(sys.argv[1], 'w').write(asm)
print(f"vblank cell writes per frame: game {len(game_cells)}, title {len(title_cells)}", file=sys.stderr)
