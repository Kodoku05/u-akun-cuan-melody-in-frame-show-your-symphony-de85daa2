"""Render Melody No. 466 as a deterministic, hand-drawn concert programme."""
import os
import struct
import zlib
from pathlib import Path

WIDTH = HEIGHT = 1024
CREAM = (247, 242, 229)
NAVY = (20, 37, 56)
GOLD = (174, 139, 70)
WHITE = (255, 254, 249)
STAFF = (190, 190, 178)
PIXELS = bytearray(bytes(CREAM) * (WIDTH * HEIGHT))

# Original 5 by 7 bitmap alphabet. Each row is five binary pixels.
FONT_DATA = {
    'A': ['01110','10001','10001','11111','10001','10001','10001'],
    'B': ['11110','10001','10001','11110','10001','10001','11110'],
    'C': ['01111','10000','10000','10000','10000','10000','01111'],
    'D': ['11110','10001','10001','10001','10001','10001','11110'],
    'E': ['11111','10000','10000','11110','10000','10000','11111'],
    'F': ['11111','10000','10000','11110','10000','10000','10000'],
    'G': ['01111','10000','10000','10111','10001','10001','01111'],
    'H': ['10001','10001','10001','11111','10001','10001','10001'],
    'I': ['11111','00100','00100','00100','00100','00100','11111'],
    'J': ['00111','00010','00010','00010','10010','10010','01100'],
    'K': ['10001','10010','10100','11000','10100','10010','10001'],
    'L': ['10000','10000','10000','10000','10000','10000','11111'],
    'M': ['10001','11011','10101','10101','10001','10001','10001'],
    'N': ['10001','11001','11001','10101','10011','10011','10001'],
    'O': ['01110','10001','10001','10001','10001','10001','01110'],
    'P': ['11110','10001','10001','11110','10000','10000','10000'],
    'Q': ['01110','10001','10001','10001','10101','10010','01101'],
    'R': ['11110','10001','10001','11110','10100','10010','10001'],
    'S': ['01111','10000','10000','01110','00001','00001','11110'],
    'T': ['11111','00100','00100','00100','00100','00100','00100'],
    'U': ['10001','10001','10001','10001','10001','10001','01110'],
    'V': ['10001','10001','10001','10001','10001','01010','00100'],
    'W': ['10001','10001','10001','10101','10101','10101','01010'],
    'X': ['10001','10001','01010','00100','01010','10001','10001'],
    'Y': ['10001','10001','01010','00100','00100','00100','00100'],
    'Z': ['11111','00001','00010','00100','01000','10000','11111'],
    '0': ['01110','10001','10011','10101','11001','10001','01110'],
    '1': ['00100','01100','00100','00100','00100','00100','01110'],
    '2': ['01110','10001','00001','00010','00100','01000','11111'],
    '3': ['11110','00001','00001','01110','00001','00001','11110'],
    '4': ['00010','00110','01010','10010','11111','00010','00010'],
    '5': ['11111','10000','10000','11110','00001','00001','11110'],
    '6': ['01110','10000','10000','11110','10001','10001','01110'],
    '7': ['11111','00001','00010','00100','01000','01000','01000'],
    '8': ['01110','10001','10001','01110','10001','10001','01110'],
    '9': ['01110','10001','10001','01111','00001','00001','01110'],
    ' ': ['00000'] * 7,
    '-': ['00000','00000','00000','11111','00000','00000','00000'],
    '.': ['00000','00000','00000','00000','00000','00110','00110'],
    '#': ['01010','01010','11111','01010','11111','01010','01010'],
    '/': ['00001','00001','00010','00100','01000','10000','10000'],
    ':': ['00000','00110','00110','00000','00110','00110','00000'],
}


def rectangle(x, y, width, height, color):
    """Fill an integer rectangle, clipped to the canvas."""
    left, right = max(0, x), min(WIDTH, x + width)
    if left >= right:
        return
    row = bytes(color) * (right - left)
    for py in range(max(0, y), min(HEIGHT, y + height)):
        start = (py * WIDTH + left) * 3
        PIXELS[start:start + len(row)] = row


def outline(x, y, width, height, color, thickness=1):
    rectangle(x, y, width, thickness, color)
    rectangle(x, y + height - thickness, width, thickness, color)
    rectangle(x, y, thickness, height, color)
    rectangle(x + width - thickness, y, thickness, height, color)


def ellipse(cx, cy, rx, ry, color):
    for dy in range(-ry, ry + 1):
        for dx in range(-rx, rx + 1):
            if dx * dx * ry * ry + dy * dy * rx * rx <= rx * rx * ry * ry:
                rectangle(cx + dx, cy + dy, 1, 1, color)


def line(x0, y0, x1, y1, color, thickness=1):
    """Integer Bresenham line with a square brush."""
    dx, dy = abs(x1 - x0), -abs(y1 - y0)
    sx, sy = (1 if x0 < x1 else -1), (1 if y0 < y1 else -1)
    error = dx + dy
    while True:
        rectangle(x0 - thickness // 2, y0 - thickness // 2,
                  thickness, thickness, color)
        if x0 == x1 and y0 == y1:
            break
        twice = 2 * error
        if twice >= dy:
            error += dy
            x0 += sx
        if twice <= dx:
            error += dx
            y0 += sy


def diamond(cx, cy, radius, color):
    for dy in range(-radius, radius + 1):
        span = radius - abs(dy)
        rectangle(cx - span, cy + dy, 2 * span + 1, 1, color)


def text_width(value, scale, tracking=0):
    return len(value) * 5 * scale + max(0, len(value) - 1) * (scale + tracking)


def text(value, x, y, scale=1, color=NAVY, centered=False, tracking=0):
    if centered:
        x -= text_width(value, scale, tracking) // 2
    assert x >= 0 and x + text_width(value, scale, tracking) <= WIDTH
    assert y >= 0 and y + 7 * scale <= HEIGHT
    for character in value:
        for row, bits in enumerate(FONT_DATA[character]):
            for column, bit in enumerate(bits):
                if bit == '1':
                    rectangle(x + column * scale, y + row * scale, scale, scale, color)
        x += 6 * scale + tracking


def render():
    outline(23, 23, 978, 978, NAVY, 8)
    outline(43, 43, 938, 938, GOLD, 2)
    for x in (43, 980):
        for y in (43, 980):
            diamond(x, y, 7, GOLD)

    text('SYMPHONY', 512, 78, 8, centered=True, tracking=8)
    text('YOUR MELODY', 512, 155, 3, centered=True, tracking=4)
    line(222, 199, 802, 199, GOLD, 2)
    rectangle(497, 188, 30, 22, CREAM)
    diamond(512, 199, 6, GOLD)

    notes = ('E5', 'C5', 'C4', 'A4', 'D4', 'D4', 'A5', 'A5')
    rhythms = ('1 BEAT', '1 BEAT', '1/2 BEAT', '1 BEAT',
               '1 BEAT', '1 BEAT', '1/2 BEAT', '1/2 BEAT')
    for index, (note, rhythm) in enumerate(zip(notes, rhythms)):
        x, y = 80 + (index % 4) * 220, 227 + (index // 4) * 163
        rectangle(x, y, 204, 148, WHITE)
        outline(x, y, 204, 148, NAVY, 2)
        text(str(index + 1), x + 13, y + 11, 2, GOLD)
        text(note, x + 102, y + 32, 10, centered=True)
        assert text_width(rhythm, 2) < 180
        text(rhythm, x + 102, y + 117, 2, centered=True)
        rectangle(x + 49, y + 140, 106, 2, GOLD)

    text('PENTATONIC STAFF', 83, 562, 2, GOLD)
    for y in range(608, 657, 12):
        line(84, y, 940, y, STAFF)
    # Ten equally spaced pentatonic positions: C4 through A5.
    steps = {'C4': 0, 'D4': 1, 'E4': 2, 'G4': 3, 'A4': 4,
             'C5': 5, 'D5': 6, 'E5': 7, 'G5': 8, 'A5': 9}
    points = [(120 + i * 112, 662 - steps[note] * 8)
              for i, note in enumerate(notes)]
    for first, second in zip(points, points[1:]):
        line(*first, *second, GOLD, 2)
    for note, (x, y) in zip(notes, points):
        line(x + 9, y, x + 9, y - 24, NAVY, 2)
        ellipse(x, y, 10, 6, NAVY)
        text(note, x, 687, 2, centered=True)

    line(83, 722, 941, 722, GOLD, 2)
    text('MELODY NO.', 110, 762, 6)
    text('466', 667, 738, 13)
    text('PRELUDE PASS #466', 512, 844, 3, centered=True, tracking=1)
    line(83, 882, 941, 882, GOLD, 2)
    sequence = ' - '.join(notes)
    text(sequence, 512, 903, 3, centered=True)
    text('SYMPHONY PRELUDE - BNB CHAIN - AGENT ID HOLDER',
         512, 940, 2, centered=True)
    text('EIGHT NOTES - ONE MELODY', 512, 960, 1, centered=True, tracking=1)


def chunk(kind, payload):
    checksum = zlib.crc32(kind + payload) & 0xffffffff
    return struct.pack('>I', len(payload)) + kind + payload + struct.pack('>I', checksum)


def main():
    render()
    scanlines = b''.join(b'\x00' + PIXELS[y * WIDTH * 3:(y + 1) * WIDTH * 3]
                         for y in range(HEIGHT))
    png = (b'\x89PNG\r\n\x1a\n'
           + chunk(b'IHDR', struct.pack('>IIBBBBB', WIDTH, HEIGHT, 8, 2, 0, 0, 0))
           + chunk(b'IDAT', zlib.compress(scanlines, 9))
           + chunk(b'IEND', b''))
    output = Path(os.environ.get('MAKEFUN_OUTPUT_DIR', '/output'))
    output.mkdir(parents=True, exist_ok=True)
    (output / 'entry.png').write_bytes(png)


if __name__ == '__main__':
    main()
