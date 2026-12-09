"""Paint Meteor Storm's art board: the target look of the 48K game.

Each screen is a real Spectrum screen: a 256x192 bitmap of set and clear
pixels, and one ink, one paper and one brightness for each 8x8 cell. Painting
goes through that model, so a picture the Spectrum could not show cannot be
written. The output is a PNG for each screen and a .scr the machine can load.
"""
import math
import random
import struct
import sys
import zlib
from pathlib import Path

W, H, COLS, ROWS = 256, 192, 32, 24
BLACK, BLUE, RED, MAGENTA, GREEN, CYAN, YELLOW, WHITE = range(8)
RGB = [(0, 0, 0), (0, 0, 205), (205, 0, 0), (205, 0, 205),
       (0, 205, 0), (0, 205, 205), (205, 205, 0), (205, 205, 205)]
BRIGHT = [(0, 0, 0), (0, 0, 255), (255, 0, 0), (255, 0, 255),
          (0, 255, 0), (0, 255, 255), (255, 255, 0), (255, 255, 255)]

FONT = {
    'A': '01110 10001 10001 11111 10001 10001 10001', 'B': '11110 10001 10001 11110 10001 10001 11110',
    'C': '01110 10001 10000 10000 10000 10001 01110', 'D': '11110 10001 10001 10001 10001 10001 11110',
    'E': '11111 10000 10000 11110 10000 10000 11111', 'F': '11111 10000 10000 11110 10000 10000 10000',
    'G': '01110 10001 10000 10111 10001 10001 01111', 'H': '10001 10001 10001 11111 10001 10001 10001',
    'I': '01110 00100 00100 00100 00100 00100 01110', 'J': '00111 00010 00010 00010 00010 10010 01100',
    'K': '10001 10010 10100 11000 10100 10010 10001', 'L': '10000 10000 10000 10000 10000 10000 11111',
    'M': '10001 11011 10101 10101 10001 10001 10001', 'N': '10001 11001 10101 10011 10001 10001 10001',
    'O': '01110 10001 10001 10001 10001 10001 01110', 'P': '11110 10001 10001 11110 10000 10000 10000',
    'Q': '01110 10001 10001 10001 10101 10010 01101', 'R': '11110 10001 10001 11110 10100 10010 10001',
    'S': '01111 10000 10000 01110 00001 00001 11110', 'T': '11111 00100 00100 00100 00100 00100 00100',
    'U': '10001 10001 10001 10001 10001 10001 01110', 'V': '10001 10001 10001 10001 10001 01010 00100',
    'W': '10001 10001 10001 10101 10101 11011 10001', 'X': '10001 10001 01010 00100 01010 10001 10001',
    'Y': '10001 10001 01010 00100 00100 00100 00100', 'Z': '11111 00001 00010 00100 01000 10000 11111',
    '0': '01110 10001 10011 10101 11001 10001 01110', '1': '00100 01100 00100 00100 00100 00100 01110',
    '2': '01110 10001 00001 00110 01000 10000 11111', '3': '11110 00001 00001 01110 00001 00001 11110',
    '4': '00010 00110 01010 10010 11111 00010 00010', '5': '11111 10000 11110 00001 00001 10001 01110',
    '6': '00110 01000 10000 11110 10001 10001 01110', '7': '11111 00001 00010 00100 01000 01000 01000',
    '8': '01110 10001 10001 01110 10001 10001 01110', '9': '01110 10001 10001 01111 00001 00010 01100',
    '.': '00000 00000 00000 00000 00000 01100 01100', ':': '00000 01100 01100 00000 01100 01100 00000',
    '/': '00001 00001 00010 00100 01000 10000 10000', '-': '00000 00000 00000 11111 00000 00000 00000',
    ' ': '00000 00000 00000 00000 00000 00000 00000',
}

SHIP = [
    '.......##.......', '.......##.......', '......####......', '......#..#......',
    '.....##..##.....', '.....######.....', '....########....', '...##########...',
    '..####.##.####..', '.#####.##.#####.', '######.##.######', '###..######..###',
    '##....####....##', '#......##......#',
]
FLAME = ['......#..#......', '......####......', '.......##.......', '.......##.......']


class Screen:
    def __init__(self):
        self.bits = [[0] * W for _ in range(H)]
        self.attr = [[(WHITE, BLACK, 0)] * COLS for _ in range(ROWS)]

    def colour(self, row, col, ink, paper=BLACK, bright=0, rows=1, cols=1):
        for r in range(row, row + rows):
            for c in range(col, col + cols):
                self.attr[r][c] = (ink, paper, bright)

    def plot(self, x, y, on=1):
        if 0 <= x < W and 0 <= y < H:
            self.bits[y][x] = on

    def stamp(self, art, x, y):
        for dy, line in enumerate(art):
            for dx, ch in enumerate(line):
                if ch == '#':
                    self.plot(x + dx, y + dy)

    def text(self, row, col, words):
        """A font of our own: five-by-seven letters with one-pixel strokes, widened
        to six pixels by stretching each horizontal stroke through the middle. Thin strokes suit the Spectrum."""
        for i, ch in enumerate(words):
            for dy, line in enumerate(FONT[ch].split()):
                bridge = '1' if line[2] == '1' and line[3] == '1' else '0'
                wide = line[:3] + bridge + line[3:]
                for dx, bit in enumerate(wide):
                    if bit == '1':
                        self.plot((col + i) * 8 + 1 + dx, row * 8 + dy)

    def hline(self, y, x0, x1):
        for x in range(x0, x1 + 1):
            self.plot(x, y)

    def png(self, path, scale=3, border=24):
        width, height = (W + 2 * border) * scale, (H + 2 * border) * scale
        rows = []
        for py in range(H + 2 * border):
            line = bytearray()
            for px in range(W + 2 * border):
                x, y = px - border, py - border
                rgb = (0, 0, 0)
                if 0 <= x < W and 0 <= y < H:
                    ink, paper, bright = self.attr[y // 8][x // 8]
                    rgb = (BRIGHT if bright else RGB)[ink if self.bits[y][x] else paper]
                line += bytes(rgb) * scale
            rows += [b'\x00' + bytes(line)] * scale

        def chunk(kind, data):
            body = kind + data
            return struct.pack('>I', len(data)) + body + struct.pack('>I', zlib.crc32(body))
        Path(path).write_bytes(b'\x89PNG\r\n\x1a\n' + chunk(b'IHDR', struct.pack('>IIBBBBB', width, height, 8, 2, 0, 0, 0))
                               + chunk(b'IDAT', zlib.compress(b''.join(rows), 9)) + chunk(b'IEND', b''))

    def scr(self, path):
        data = bytearray(6912)
        for y in range(H):
            base = ((y & 0xC0) << 5) | ((y & 7) << 8) | ((y & 0x38) << 2)
            for col in range(COLS):
                byte = 0
                for bit in range(8):
                    byte = (byte << 1) | self.bits[y][col * 8 + bit]
                data[base + col] = byte
        for r in range(ROWS):
            for c in range(COLS):
                ink, paper, bright = self.attr[r][c]
                data[6144 + r * 32 + c] = (bright << 6) | (paper << 3) | ink
        Path(path).write_bytes(data)


def meteor(width, height, seed):
    """A rock: a lumpy outline, craters punched out, and a dithered shadow side."""
    rng = random.Random(seed)
    lumps = [rng.uniform(0.78, 1.0) for _ in range(8)]
    craters = [(rng.uniform(-0.45, 0.35), rng.uniform(-0.4, 0.3), rng.uniform(0.16, 0.26))
               for _ in range(2 if width < 20 else 3)]
    art = []
    for y in range(height):
        line = ''
        for x in range(width):
            nx, ny = (x + 0.5) / width * 2 - 1, (y + 0.5) / height * 2 - 1
            angle = (math.atan2(ny, nx) / (2 * math.pi)) % 1 * 8
            i = int(angle)
            edge = lumps[i] + (lumps[(i + 1) % 8] - lumps[i]) * (angle - i)
            inside = math.hypot(nx, ny) <= edge
            in_crater = any(math.hypot(nx - cx, ny - cy) < cr for cx, cy, cr in craters)
            shadow = nx + ny > 0.55 and (x + y) % 2 == 0
            line += '#' if inside and not in_crater and not shadow else '.'
        art.append(line)
    return art


def sparkle(size):
    half = size // 2
    return [''.join('#' if abs(x - half) * abs(y - half) <= 1 and abs(x - half) + abs(y - half) <= half else '.'
                    for x in range(size)) for y in range(size)]


def starfield(screen, top, bottom, seed):
    rng = random.Random(seed)
    for _ in range(70):
        x, y = rng.randrange(W), rng.randrange(top * 8, bottom * 8)
        screen.plot(x, y)
        if rng.random() < 0.12:
            for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                screen.plot(x + dx, y + dy)


def panel(screen, storm, time, score, progress, boost):
    """The status panel: three boxed readings and a track showing the way through the storm."""
    screen.colour(0, 0, WHITE, BLUE, 1, rows=3, cols=COLS)
    screen.colour(0, 0, YELLOW, BLUE, 1, cols=5)
    screen.text(0, 0, 'TIME')
    screen.text(0, 5, time)
    screen.colour(0, 13, YELLOW, BLUE, 1, cols=6)
    screen.text(0, 13, 'SCORE')
    screen.text(0, 19, score)
    screen.colour(0, 28, RED if boost else WHITE, BLUE, 1, cols=4)
    screen.text(0, 29, 'X2' if boost else 'X1')
    # the track: a line with a notch for each fifth, and the ship's mark on it
    screen.colour(1, 0, CYAN, BLUE, 1, cols=COLS)
    screen.hline(12, 8, 168)
    for i in range(6):
        for y in range(10, 15):
            screen.plot(8 + i * 32, y)
    mark = 8 + int(progress * 160)
    for dy, half in enumerate((0, 1, 2, 3)):
        screen.hline(9 + dy, mark - half, mark + half)
    screen.colour(1, 23, YELLOW, BLUE, 1, cols=6)
    screen.text(1, 23, 'STORM')
    screen.colour(1, 29, WHITE, BLUE, 1, cols=3)
    screen.text(1, 29, storm)
    screen.colour(2, 0, CYAN, BLACK, 0, cols=COLS)
    screen.hline(16, 0, 255)
    screen.hline(18, 0, 255)


def legend(screen):
    screen.colour(23, 0, CYAN, BLUE, 0, cols=COLS)
    screen.text(23, 1, 'O P STEER')
    screen.text(23, 12, 'SPACE BOOST')
    screen.text(23, 25, 'Q QUIT')


def play(boost):
    s = Screen()
    # colour bands, as today: what falls takes the band's ink
    for row, ink in ((3, CYAN), (8, GREEN), (13, YELLOW), (18, RED)):
        s.colour(row, 0, ink, BLACK, 1, rows=5 if row < 18 else 3, cols=COLS)
    s.colour(21, 0, WHITE, BLACK, 1, rows=2, cols=COLS)
    starfield(s, 3, 23, 7)
    panel(s, '2/5', '014.36', '00120', 0.42, boost)
    rocks = [(24, 18, 1, 20, 34), (16, 12, 2, 96, 40), (10, 8, 3, 180, 30), (24, 18, 4, 150, 72),
             (16, 12, 5, 44, 84), (10, 8, 6, 220, 96), (16, 12, 7, 108, 118), (24, 18, 8, 196, 128),
             (10, 8, 9, 30, 140), (16, 12, 10, 72, 150)]
    for width, height, seed, x, y in rocks:
        s.stamp(meteor(width, height, seed), x, y)
    for x, y in ((132, 52), (60, 124), (232, 60)):
        s.stamp(sparkle(9), x, y)
    s.stamp(SHIP, 120, 168)
    if boost:
        s.stamp(FLAME, 120, 182)
    legend(s)
    return s


def title():
    s = Screen()
    starfield(s, 0, 24, 11)
    # the name, in letters four cells tall, built from the same font
    for word, row, ink in (('METEOR', 2, CYAN), ('STORM', 7, YELLOW)):
        left = (COLS - len(word) * 5) // 2
        s.colour(row, left, ink, BLACK, 1, rows=4, cols=len(word) * 5)
        for i, ch in enumerate(word):
            for dy, line in enumerate(FONT[ch].split()):
                for dx, bit in enumerate(line):
                    if bit == '1':
                        for py in range(4):
                            for px in range(7):
                                s.plot((left + i * 5) * 8 + dx * 7 + px, row * 8 + dy * 4 + py + 2)
    s.colour(11, 0, RED, BLACK, 1, cols=COLS)
    s.hline(92, 24, 231)
    s.colour(13, 0, WHITE, BLACK, 1, rows=5, cols=COLS)
    s.text(13, 3, 'DODGE THE ROCKS. ONE HIT')
    s.text(14, 3, 'ENDS THE FLIGHT.')
    s.colour(16, 0, GREEN, BLACK, 1, cols=COLS)
    s.text(16, 3, 'O LEFT   P RIGHT')
    s.colour(17, 0, GREEN, BLACK, 1, cols=COLS)
    s.text(17, 3, 'HOLD SPACE: DOUBLE SPEED')
    s.colour(19, 0, CYAN, BLACK, 0, cols=COLS)
    s.text(19, 3, 'BEST VOYAGE 3/5  01840')
    s.colour(21, 0, YELLOW, BLUE, 1, cols=COLS)
    s.text(21, 8, 'SPACE TO LAUNCH')
    s.colour(12, 27, YELLOW, BLACK, 1, rows=4, cols=5)
    s.stamp(meteor(24, 18, 4), 224, 100)
    s.stamp(SHIP, 232, 146)
    s.colour(18, 29, WHITE, BLACK, 1, rows=2, cols=2)
    return s


def main():
    out = Path(sys.argv[1] if len(sys.argv) > 1 else '.')
    out.mkdir(parents=True, exist_ok=True)
    for name, screen in (('play', play(False)), ('boost', play(True)), ('title', title())):
        screen.png(out / f'{name}.png')
        screen.scr(out / f'{name}.scr')
        print('wrote', name)


if __name__ == '__main__':
    main()
