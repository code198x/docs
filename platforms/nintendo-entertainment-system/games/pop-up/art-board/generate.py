"""Pop-up art board: the vegetable patch, every critter in every pose, the dimmed
labels and the finale critter, as a standalone NES program. It refuses to write
one that breaks a hardware limit.

Usage: python3 generate.py board.asm
       asm198x --dialect ca65 board.asm -o board.nes
"""
import math
import sys

W, H = 256, 240
SOIL = 0x17          # the colour every palette shares, so anything can sit on the soil
#        1 outline  2 main  3 light
BG_PAL = [[0x0F, 0x16, 0x30],   # 0 status bar and button labels
          [0x07, 0x27, 0x37],   # 1 soil, holes, fence
          [0x0F, 0x1A, 0x2A],   # 2 grass, hedge, lettuces
          [0x0F, 0x27, 0x2A]]   # 3 carrots
SP_PAL = [[0x0F, 0x14, 0x36],   # 0 digger, finale critter
          [0x0F, 0x28, 0x30],   # 1 gold critter, star, points, crown
          [0x0F, 0x2A, 0x30],   # 2 frog
          [0x0F, 0x16, 0x37]]   # 3 flowerpot
# hole centre x, rim y; the labels sit on the 16-pixel colour grid
HOLES = {'up': (72, 88), 'left': (40, 136), 'right': (104, 136), 'down': (72, 184), 'b': (168, 136), 'a': (216, 136)}


class Canvas:
    def __init__(self):
        self.px = [[0] * W for _ in range(H)]
        self.attr = [[None] * 16 for _ in range(15)]

    def area(self, x0, y0, x1, y1, pal, over=False):
        for ay in range(y0 // 16, (y1 - 1) // 16 + 1):
            for ax in range(x0 // 16, (x1 - 1) // 16 + 1):
                if self.attr[ay][ax] not in (None, pal) and not over:
                    raise SystemExit(f"colour clash at area {ax},{ay}: {self.attr[ay][ax]} and {pal}")
                self.attr[ay][ax] = pal

    def put(self, x, y, c):
        if 0 <= x < W and 0 <= y < H:
            self.px[y][x] = c

    def rows(self, x, y, rows, skip='.'):
        for j, r in enumerate(rows):
            for i, ch in enumerate(r):
                if ch != skip:
                    self.put(x + i, y + j, int(ch))


FONT = {
    '0': "01110 10011 10101 11001 10001 01110", '1': "00100 01100 00100 00100 00100 01110", '2': "01110 10001 00110 01100 11000 11111",
    '3': "11110 00001 01110 00001 00001 11110", '4': "00110 01010 10010 11111 00010 00010", '5': "11111 10000 11110 00001 10001 01110",
    '6': "01110 10000 11110 10001 10001 01110", '7': "11111 00001 00010 00100 01000 01000", '8': "01110 10001 01110 10001 10001 01110",
    '9': "01110 10001 01111 00001 00010 01100", 'H': "10001 10001 11111 10001 10001 10001", 'I': "01110 00100 00100 00100 00100 01110",
    'x': "00000 10001 01010 00100 01010 10001", 'R': "11110 10001 11110 10100 10010 10001", 'O': "01110 10001 10001 10001 10001 01110",
    'U': "10001 10001 10001 10001 10001 01110", 'N': "10001 11001 10101 10011 10001 10001", 'D': "11110 10001 10001 10001 10001 11110",
    'A': "01110 10001 10001 11111 10001 10001", 'B': "11110 10001 11110 10001 10001 11110", 'C': "01111 10000 10000 10000 10000 01111",
    'E': "11111 10000 11110 10000 10000 11111", 'F': "11111 10000 11110 10000 10000 10000", 'G': "01110 10000 10111 10001 10001 01110",
    'K': "10001 10010 11100 10010 10001 10001", 'L': "10000 10000 10000 10000 10000 11111", 'M': "10001 11011 10101 10001 10001 10001",
    'P': "11110 10001 11110 10000 10000 10000", 'S': "01111 10000 01110 00001 00001 11110", 'T': "11111 00100 00100 00100 00100 00100",
    'V': "10001 10001 10001 01010 01010 00100", 'W': "10001 10001 10101 10101 11011 10001", 'Y': "10001 10001 01010 00100 00100 00100",
    '!': "00100 00100 00100 00100 00000 00100"}


def text(cv, s, tx, ty):
    for i, ch in enumerate(s):
        for y in range(8):
            for x in range(8):
                cv.put((tx + i) * 8 + x, ty * 8 + y, 1)
        if ch in FONT:
            for r, row in enumerate(FONT[ch].split()):
                for c, bit in enumerate(row):
                    if bit == '1':
                        cv.put((tx + i) * 8 + c + 1, ty * 8 + r + 1, 3)


ARROW = {'up': ["...33...", "..3333..", ".333333.", "33333333", "...33...", "...33...", "...33..."]}
ARROW['down'] = ARROW['up'][::-1]
ARROW['left'] = ["...3....", "..33....", ".333....", "33333333", "33333333", ".333....", "..33....", "...3...."]
ARROW['right'] = [r[::-1] for r in ARROW['left']]
ARROW['b'] = ["333333..", "33..333.", "33...33.", "333333..", "33..333.", "33...33.", "333333.."]
ARROW['a'] = ["..333...", ".33.33..", "33...33.", "33...33.", "3333333.", "33...33.", "33...33."]


def label(cv, name, dim):
    """A 16x16 button with its hole's button on it. Dim means the mallet is still recovering."""
    cx, ry = HOLES[name]
    x0, y0 = cx - 8, ry + 8
    cv.area(x0, y0, x0 + 16, y0 + 16, 0, over=True)
    for y in range(16):
        for x in range(16):
            r = math.hypot(x - 7.5, y - 7.5)
            cv.put(x0 + x, y0 + y, 0 if r > 7.9 else 1 if dim or r > 6.8 else 2)
    g = ARROW[name]
    for j, r in enumerate(g):
        for i, ch in enumerate(r):
            if ch == '3':
                cv.put(x0 + 4 + i, y0 + 4 + j, 2 if dim else 3)


def hole(cv, name):
    cx, ry = HOLES[name]
    for y in range(-8, 8):
        for x in range(-24, 24):
            e = (x + .5) ** 2 / 23 ** 2 + (y + .5) ** 2 / 7.6 ** 2     # mound
            i = (x + .5) ** 2 / 15 ** 2 + (y + 1) ** 2 / 4.4 ** 2     # opening
            if e <= 1:
                top = (x + .5) ** 2 / 23 ** 2 + (y + 2.5) ** 2 / 7.6 ** 2
                edge = (x + .5) ** 2 / 21.5 ** 2 + (y + .5) ** 2 / 6.4 ** 2
                cv.put(cx + x, ry + y, 1 if i <= 1 or edge > 1 and y > 0 else 2 if y < 4 or (x * 7 + y * 5) % 3 else 0)
                if edge > 1 and y <= 0:
                    cv.put(cx + x, ry + y, 1)
                elif i > 1 and y < -2 and edge > .8:
                    cv.put(cx + x, ry + y, 3)


LETTUCE = ["....11111111....", "..111333333111..", ".11332233223311.", ".13322333322331.", "1132233223322311", "1322332222332231", "1323322332233231", "1323223333223231",
           "1322233223322231", "1322332222332231", "1132223333222311", ".13322222222331.", ".11332222223311.", "..111332233111..", "....11111111....", "................"]
CARROT = ["..1...11...1....", ".131.1331.131...", ".1331133113331..", "..13313313331...", "...133333331....", "....1333331.....", "...112222211....", "..12222222221...",
          "..12212222221...", "..12222222121...", "...122222221....", "...121222221....", "....1222221.....", ".....12221......", "......121.......", ".......1........"]


def field(cv, dim=False, bonks=4, misses=2, chain='3', score='012340'):
    # status bar
    for y in range(0, 32):
        for x in range(W):
            cv.put(x, y, 1)
    cv.area(0, 0, W, 32, 0)
    text(cv, score, 2, 1)
    text(cv, 'x' + chain, 15, 1)
    text(cv, 'HI', 21, 1)
    text(cv, '027500', 24, 1)
    for i in range(10):                                  # bonks: ten pegs to knock in
        on = i < bonks
        cv.rows(16 + i * 8, 20, [".22222.", ".23332.", ".22222.", "..222..", "..222..", "...2..."] if on else [".22222.", ".2...2.", ".22222.", "...2...", "...2...", "......."])
    for i in range(5):                                   # misses left: five flowers
        on = i < 5 - misses
        cv.rows(200 + i * 8, 20, ["3.3.3..", "33333..", "33333..", ".333...", "..2....", "..2...."] if on else [".......", ".......", ".......", "..2....", "..2....", "..2...."])
    # hedge and fence
    cv.area(0, 32, W, 48, 2)
    for x in range(W):
        top = 41 - int(7 * abs(math.sin(math.pi * x / 32))) - (2 if (x // 16) % 2 else 0)
        for y in range(32, 48):
            leaf = (x * 5 + y * 3) % 11 == 0 or (x * 3 + y * 7) % 17 == 0
            cv.put(x, y, 1 if y <= top else 3 if y < top + 3 or leaf else 2)
    cv.area(0, 48, W, 64, 1)
    for y in range(48, 64):
        for x in range(W):
            p = x % 8                                    # pickets with pointed tops, two rails behind
            post = 1 <= p <= 5
            tip = y - 48 < abs(p - 3)
            c = 1
            if post and not tip: c = 3 if p < 4 else 2
            elif y in (54, 55, 60): c = 2
            cv.put(x, y, c)
    # soil with shallow furrows
    cv.area(0, 64, W, H, 1)
    for y in range(64, H):
        for x in range(W):
            f = (y + int(1.5 * math.sin(math.pi * x / 8))) % 16
            cv.put(x, y, 1 if f == 0 and (x // 2) % 4 else 2 if f == 1 and (x // 2) % 4 == 2 else 0)
    for x in range(W):
        for y in range(64, 67): cv.put(x, y, 1)
    for n in HOLES: hole(cv, n)
    for n in HOLES: label(cv, n, dim)
    # vegetables keep to the edges, away from the holes
    for (x, y) in ((0, 80), (16, 80), (0, 96), (0, 192), (16, 192), (0, 208), (16, 208), (112, 208), (128, 208), (128, 80), (112, 80), (112, 192), (128, 192)):
        cv.area(x, y, x + 16, y + 16, 2, over=True)
        for yy in range(16):
            for xx in range(16): cv.put(x + xx, y + yy, 0)
        cv.rows(x, y, LETTUCE)
    for (x, y) in ((160, 80), (176, 80), (192, 80), (208, 80), (224, 80), (160, 192), (176, 192), (192, 192), (208, 192), (224, 192), (160, 208), (176, 208), (192, 208), (208, 208), (224, 208)):
        cv.area(x, y, x + 16, y + 16, 3, over=True)
        for yy in range(16):
            for xx in range(16): cv.put(x + xx, y + yy, 0)
        cv.rows(x, y, CARROT)
    return cv


# ---------------------------------------------------------------- critters: left halves, mirrored
def mirror(art):
    rows = art.split()
    assert all(len(r) == 8 for r in rows), rows
    return [r + r[::-1] for r in rows]


def over(rows, *patches):
    g = [list(r) for r in rows]
    for x, y, p in patches:
        for j, r in enumerate(p):
            for i, ch in enumerate(r):
                if ch != ' ': g[y + j][x + i] = ch
    return [''.join(r) for r in g]


BLANK = ['.' * 16]
DIG_UP = mirror("""
....K.KK
...KKKVV
...KVVVV
..KVVVVV
..KVPPVV
.KVVPKVV
.KVVPKVV
.KVVVVPP
.KVVVPKK
.KVVVPPK
KVVVVVPP
KVVVVVKP
KPPKVVKK
KPPPKVVV
KPKPKVVV
.KKKKKKK""")
DIG_PEEK = BLANK * 8 + mirror("""
....K.KK
...KKVVV
..KVVVVV
.KVVPPVV
.KVVPKVV
KPPKPKVV
KPPPKVVV
KKKKKKKK""")
DIG_DIZZY = BLANK * 4 + mirror("""
....K.KK
..KKKVVV
.KVVVVVV
.KKVKVVV
.KVKVVVV
KVKVKVPP
KVVVVPKK
KVVVVVPP
KVVVVKKK
KPPKVVPP
KPPPKVKP
.KKKKKKK""")
GOLD_UP = mirror("""
..KK....
.KYYK...
.KYWK...
.KYWYK..
.KYWYKKK
..KYYYYY
..KYWWYY
..KYWKYY
..KYWKYW
..KYYYWW
..KYYYWK
..KYYYYW
.KKKYYKK
KWWWKYYY
KWKWKYYY
.KKKKKKK""")
GOLD_PEEK = BLANK * 4 + mirror("""
..KK....
.KYYK...
.KYWK...
.KYWK...
.KYWK...
.KYWK...
.KYWYKKK
..KYYYYY
..KYWKYY
KWWKWKYY
KWWWKYYY
KKKKKKKK""")                                            # long ears, so it can't be taken for the frog
GOLD_DIZZY = BLANK * 3 + mirror("""
KKK.....
KYWKK...
.KYWYKKK
..KYYYYY
..KKYKYY
..KYKYYY
..KKYKYW
..KYYYWW
..KYYYYK
..KYYYKK
.KKKYYKW
KWWWKYYK
.KKKKKKK""")
FROG_UP = mirror("""
........
..KKK...
.KWWWK..
.KWKWKKK
.KWKWKGG
.KGWGGGG
KGGGGGGG
KGKGGGGG
KGGKKGGG
KGGGGKKK
.KGGWWWW
.KGWWWWW
KKKGWWWW
KGGKGWWW
KGKGKWWW
.KKKKKKK""")
FROG_PEEK = BLANK * 8 + mirror("""
..KKK...
.KWWWK..
.KWKWK..
.KWKWKKK
.KGWGGGG
KGGKGGGG
KGKGKGGG
KKKKKKKK""")
FROG_SAD = over(FROG_UP, (1, 2, ["KGGGK", "KGGGK", "KKKKK", "KGGGG"]), (10, 2, ["KGGGK", "KGGGK", "KKKKK", "GGGGK"]), (2, 7, ["GGGGKKKKGGGG", "GGKKGGGGKKGG", "GGKGGGGGGKGG"]))
POT = mirror("""
....KKKK
...KRRRR
...KRTRR
...KRTRR
..KRRTRR
..KRTRRR
.KKKKKKK
.KRTTRRR""")                                            # the pot covers the top eight lines
POT_UP_LOW = mirror("""
.KKKKKKK
.KVPPVVV
.KVPKVVV
.KVPKVPP
KVVVVVPK
KPPKVVPP
KPPPKVVV
.KKKKKKK""")
POT_PEEK_LOW = mirror("""
KPPKPKVV
KKKKKKKK""")
SHARDS = ["KKK..........KKK", "KRRK...KK...KRRK", ".KRRK.KRRK.KRRK.", "..KK..KRTK..KK..", "......KKKK......", ".KK..........KK.", "KRTK........KTRK", ".KK..........KK."]
STAR = ["......KK........", "..KK..KYK..KK...", "..KYK.KYK.KYK...", "...KYYYYYYYK....", ".KKKYWWWWWYKKK..", "KYYYYWWWWWYYYYK.", ".KKKYWWWWWYKKK..", "...KYYYYYYYK....", "..KYK.KYK.KYK...", "..KK..KYK..KK...", "......KK........"] + ['.' * 16] * 5
DIGITS = {'0': ["KKKKKKK.", "KWWWWWK.", "KWKKKWK.", "KWK.KWK.", "KWKKKWK.", "KWWWWWK.", "KKKKKKK.", "........"],
          '1': [".KKKK...", ".KWWK...", ".KKWK...", "..KWK...", ".KKWKK..", ".KWWWK..", ".KKKKK..", "........"],
          '5': ["KKKKKKK.", "KWWWWWK.", "KWKKKKK.", "KWWWWWK.", "KKKKKWK.", "KWWWWWK.", "KKKKKKK.", "........"]}


def points(name, n):
    """Points float where the star was, so a bonk never shows both."""
    return at(name, [a + b for a, b in zip(*(DIGITS[c] for c in n))], 1, 1, -11)


def big(dizzy=False):
    """The finale critter: 32x32, a digger grown enormous, wearing a lettuce."""
    g = [['.'] * 32 for _ in range(32)]

    def ell(cx, cy, rx, ry, c, ymax=31):
        for y in range(32):
            for x in range(32):
                if y <= ymax and ((x + .5 - cx) / rx) ** 2 + ((y + .5 - cy) / ry) ** 2 <= 1: g[y][x] = c
    ell(16, 22, 15.6, 17, 'K'); ell(16, 22, 14.4, 15.8, 'V')
    ell(16, 25, 8, 6, 'P')
    ell(16, 20.5, 4, 2.6, 'K'); g[19][14] = g[19][15] = 'P'
    for s in (0, 1):
        m = lambda x: 31 - x if s else x
        if dizzy:
            for i in range(5): g[12 + i][m(7 + i)] = g[12 + i][m(11 - i)] = 'K'
        else:
            for y in range(11, 18):
                for x in range(7, 13):
                    if (x - 9.5) ** 2 / 9 + (y - 14) ** 2 / 12 <= 1.1: g[y][m(x)] = 'P'
            for y in range(13, 17):
                for x in range(10, 12): g[y][m(x)] = 'K'
            for i in range(5): g[9 + i // 2][m(7 + i)] = 'K'         # cross eyebrows
        for y in range(26, 32):
            for x in range(0, 9):
                e = ((x - 4) / 4.6) ** 2 + ((y - 29) / 3.4) ** 2
                if e <= 1: g[y][m(x)] = 'P' if e < .55 else 'K'
        for x in (3, 5): g[30][m(x)] = 'K'
    for x in range(12, 20): g[24][x] = g[28][x] = 'K'                # mouth with two big teeth
    for y in range(25, 28):
        for x in range(11, 21): g[y][x] = 'P' if 13 <= x <= 18 and y < 27 else 'K'
    g[25][16] = g[26][16] = 'K'
    if dizzy:
        for y in range(25, 29):
            for x in range(11, 21): g[y][x] = 'P'
        for i, x in enumerate(range(11, 21)): g[26 + (i // 2) % 2][x] = 'K'   # a wobbly mouth
    return [''.join(r) for r in g]


CROWN = ["...K......K.....K.......K.......", "..KYK....KYK...KYK.....KYK......", "..KYYK..KYYYK.KYYYK...KYYK......", "..KYYYKKYYYYYKYYYYYKKKYYYK......", "..KYWYYYYWYYYYYWYYYYYWYYK.......", "..KYYYYYYYYYYYYYYYYYYYYYK.......", "..KKKKKKKKKKKKKKKKKKKKKKK.......", "................................"]
CMAP = {'.': 0, 'K': 1, 'V': 2, 'P': 3, 'Y': 2, 'W': 3, 'G': 2, 'R': 2, 'T': 3}
sp_tiles = []


def sprite(rows, x, y, pal):
    out = []
    w = len(rows[0])
    assert all(len(r) == w for r in rows), [len(r) for r in rows]
    for ty in range(0, len(rows), 8):
        for tx in range(0, w, 8):
            px = tuple(tuple(CMAP[rows[ty + j][tx + i]] for i in range(8)) for j in range(8))
            if not any(map(any, px)): continue
            mir = tuple(r[::-1] for r in px)
            if px in sp_tiles: t, fl = sp_tiles.index(px), 0
            elif mir in sp_tiles: t, fl = sp_tiles.index(mir), 0x40
            else: sp_tiles.append(px); t, fl = len(sp_tiles) - 1, 0
            out.append((y + ty - 1, t, pal | fl, x + tx))
    return out


def at(name, rows, pal, dx=0, dy=0):
    cx, ry = HOLES[name]
    return sprite(rows, cx - 8 + dx, ry - 14 + dy, pal)


def pot(name, peek=False):
    cx, ry = HOLES[name]
    if peek:
        return sprite(POT, cx - 8, ry - 8, 3) + sprite(POT_PEEK_LOW + BLANK * 6, cx - 8, ry, 0)
    return sprite(POT, cx - 8, ry - 14, 3) + sprite(POT_UP_LOW, cx - 8, ry - 6, 0)


def star(name, dy=0): return at(name, STAR, 1, 0, -13 + dy)
def finale(name, dizzy=False):
    cx, ry = HOLES[name]
    return sprite(CROWN, cx - 13, ry - 30 + (0 if not dizzy else -4), 1) + sprite(big(dizzy), cx - 16, ry - 29, 0)


SCENES = [  # (dimmed labels, frames, sprites)
    (0, 24, at('up', DIG_PEEK, 0)), (0, 50, at('up', DIG_UP, 0)), (0, 20, at('up', DIG_DIZZY, 0) + star('up')), (0, 30, at('up', DIG_DIZZY, 0) + points('up', '10')),
    (0, 24, at('b', GOLD_PEEK, 1)), (0, 40, at('b', GOLD_UP, 1)), (0, 20, at('b', GOLD_DIZZY, 1) + star('b')), (0, 30, at('b', GOLD_DIZZY, 1) + points('b', '50')),
    (0, 24, pot('right', True)), (0, 50, pot('right')), (0, 24, at('right', DIG_UP, 0) + at('right', SHARDS, 3, 0, -8)), (0, 40, at('right', DIG_DIZZY, 0) + star('right')),
    (0, 24, at('down', FROG_PEEK, 2)), (0, 60, at('down', FROG_UP, 2)), (0, 50, at('down', FROG_SAD, 2)),
    (1, 60, at('a', DIG_PEEK, 0)),
    (0, 90, at('left', DIG_DIZZY, 0) + at('right', FROG_UP, 2) + at('a', GOLD_UP, 1) + star('left')),
    (0, 60, finale('down') + at('up', FROG_PEEK, 2)), (0, 60, finale('right') + at('a', DIG_UP, 0)), (0, 60, finale('down', True) + star('down', -21)),
]


def oam(spr):
    for line in range(240):
        n = sum(1 for (y, *_) in spr if y + 1 <= line < y + 9)
        if n > 8: raise SystemExit(f"line {line}: {n} sprites (limit 8)")
    if len(spr) > 64: raise SystemExit(f"{len(spr)} sprites (limit 64)")
    b = [v & 255 for s in spr for v in s]
    return b + [255] * (256 - len(b))


bg_tiles = []


def cut(cv):
    nt = []
    for ty in range(30):
        for tx in range(32):
            t = tuple(tuple(cv.px[ty * 8 + y][tx * 8 + x] for x in range(8)) for y in range(8))
            if t not in bg_tiles: bg_tiles.append(t)
            nt.append(bg_tiles.index(t))
    at_ = [sum(((cv.attr[ay * 2 + dy][ax * 2 + dx] or 0) if ay * 2 + dy < 15 else 0) << s for dy, dx, s in ((0, 0, 0), (0, 1, 2), (1, 0, 4), (1, 1, 6))) for ay in range(8) for ax in range(8)]
    return nt + at_


screens = [cut(field(Canvas(), dim)) for dim in (False, True)]
extra = Canvas()
for i, ch in enumerate(FONT): text(extra, ch, i % 32, i // 32)
for ty in range(2):
    for tx in range(32):
        t = tuple(tuple(extra.px[ty * 8 + y][tx * 8 + x] for x in range(8)) for y in range(8))
        if t not in bg_tiles: bg_tiles.append(t)
blocks = [oam(s) for _, _, s in SCENES]
worst = max(sum(1 for (y, *_) in s if y + 1 <= line < y + 9) for _, _, s in SCENES for line in range(240))
if len(bg_tiles) > 256 or len(sp_tiles) > 256: raise SystemExit(f"tiles: background {len(bg_tiles)}, sprites {len(sp_tiles)} (limit 256 each)")
print(f"background tiles {len(bg_tiles)}/256, sprite tiles {len(sp_tiles)}/256, most sprites on a line {worst}/8, scenes {len(SCENES)}", file=sys.stderr)


def chr_(t): return [sum((t[y][x] >> p & 1) << (7 - x) for x in range(8)) for p in (0, 1) for y in range(8)]
def rows(d, n=16): return '\n'.join('    .byte ' + ','.join(f'${b:02X}' for b in d[i:i + n]) for i in range(0, len(d), n))


pal = [v for p in BG_PAL + SP_PAL for v in [SOIL] + p]
asm = f"""; Pop-up art board: written by generate.py. It shows each scene in turn.
NSCENES = {len(SCENES)}
.segment "ZEROPAGE"
ptr: .res 2
scene: .res 1
left: .res 1
done: .res 1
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
    stx $2000
    stx $2001
    stx $4010
@v1: bit $2002
    bpl @v1
    stx scene
    stx done
@v2: bit $2002
    bpl @v2
    lda #$20
    ldx #<screen0
    ldy #>screen0
    jsr load
    lda #$24
    ldx #<screen1
    ldy #>screen1
    jsr load
    lda #$3F
    sta $2006
    lda #0
    sta $2006
    tax
@pal: lda palette, x
    sta $2007
    inx
    cpx #32
    bne @pal
    jsr show
    lda #%10001000
    sta $2000
forever:
    lda done
@w: cmp done
    beq @w
    dec left
    bne forever
    ldx scene
    inx
    cpx #NSCENES
    bne @ok
    ldx #0
@ok: stx scene
    jsr show
    jmp forever
show:                       ; copy this scene's sprites and length
    ldx scene
    lda times, x
    sta left
    txa
    clc
    adc #>scenes
    sta ptr+1
    lda #<scenes
    sta ptr
    ldy #0
@c: lda (ptr), y
    sta oam_buffer, y
    iny
    bne @c
    rts
load:                       ; A = high byte of the screen, X/Y = data
    sta $2006
    lda #0
    sta $2006
    stx ptr
    sty ptr+1
    ldx #4
    ldy #0
@l: lda (ptr), y
    sta $2007
    iny
    bne @l
    inc ptr+1
    dex
    bne @l
    rts
nmi:
    pha
    txa
    pha
    lda #0
    sta $2003
    lda #>oam_buffer
    sta $4014
    ldx scene
    lda dims, x
    ora #%10001000
    sta $2000
    lda #0
    sta $2005
    sta $2005
    lda #%00011110
    sta $2001
    inc done
    pla
    tax
    pla
irq: rti
; ---- data
palette:
{rows(pal)}
times:
{rows([f for _, f, _ in SCENES])}
dims:
{rows([d for d, _, _ in SCENES])}
screen0:
{rows(screens[0])}
screen1:
{rows(screens[1])}
.align 256
scenes:
{rows([b for s in blocks for b in s])}
.segment "VECTORS"
    .word nmi, reset, irq
.segment "CHARS"
{rows([b for t in bg_tiles for b in chr_(t)] + [0] * (16 * (256 - len(bg_tiles))))}
{rows([b for t in sp_tiles for b in chr_(t)] + [0] * (16 * (256 - len(sp_tiles))))}
"""
if len(sys.argv) > 1: open(sys.argv[1], 'w').write(asm)
