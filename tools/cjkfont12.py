#!/usr/bin/env python3
"""The hugen79 font strategy, on our fixed-cell table: Fusion Pixel 12 px, 1 bit,
no supersampling, integer scaling at draw time.

hugen79/NanoVNA-DipStick-zh_CN rasterises every Chinese glyph once, from
Fusion Pixel Font 12 px (SIL OFL 1.1, a bitmap-style face), at threshold 128
with no anti-aliasing and no supersampling, stores tight bounding boxes, and
enlarges by an integer factor when drawing (1x/2x/3x) so every source pixel
becomes a scale x scale square. The result is sharp at every size because the
source is already a pixel font - there is nothing to resample.

This script produces the same kind of table in our dt_cjk_font_t format
(fixed cell, sorted code points, one bitmap per glyph):

    CELL = 12, one glyph per cell, ink thresholded at >= 128, no supersampling.
    A glyph is centred in the cell on both axes, the way dtcjk.py does it
    ((size - w) // 2, (size - h) // 2), so the baseline behaviour matches.

The character set is whatever the sources' string literals hold, or exactly
--chars when --only-chars is given (the F1 build uses tools/f1_live.txt).

    python3 tools/cjkfont12.py NANOVNA_F_V2/dt_fonts_cjk20.c \
        --only-chars --chars "$(cat tools/f1_live.txt)"
"""
import os
import re
import sys

from PIL import Image, ImageDraw, ImageFont

CELL = 12          # the cell, in real pixels: Fusion Pixel's design size
THRESHOLD = 128    # dtcjk.py's threshold; the source is a bitmap face, so this
                   # is exact - there is no anti-aliasing to threshold away
FONT_NAME = 'dt_cjk20'

FONT_CANDIDATES = [
    os.environ.get('CJK_FONT', ''),
    os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
                 'tools', 'fusion-pixel-12px-proportional-zh_hans.ttf'),
    r'C:\Windows\Fonts\NotoSansSC-VF.ttf',
    '/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc',
]

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DEFAULT_SOURCES = [
    'vna_modules/dt_ui.c',
    'vna_modules/dt_screens.c',
    'vna_modules/dt_cjk.c',
    'NANOVNA_F_V2/dipstick.c',
]


def strip_comments(text):
    text = re.sub(r'/\*.*?\*/', ' ', text, flags=re.S)
    text = re.sub(r'//[^\n]*', ' ', text)
    return text


def collect_chars(paths):
    chars = set()
    for rel in paths:
        path = rel if os.path.isabs(rel) else os.path.join(ROOT, rel)
        try:
            text = open(path, encoding='utf-8', errors='ignore').read()
        except OSError as e:
            print('warning: %s: %s' % (rel, e), file=sys.stderr)
            continue
        text = strip_comments(text)
        for lit in re.findall(r'"(?:\\.|[^"\\\n])*"', text):
            for ch in lit:
                if ord(ch) >= 0x80:
                    chars.add(ch)
    return chars


def load_font():
    path = next((p for p in FONT_CANDIDATES if p and os.path.exists(p)), None)
    if not path:
        sys.exit('cjkfont12: no font found; set CJK_FONT to a Fusion Pixel 12 px file')
    # A bitmap face: load at its design size, no variation, no smoothing.
    font = ImageFont.truetype(path, CELL)
    return path, font


def glyph_bits(font, ch):
    """One CELL x CELL 1-bit cell: the glyph's tight box centred in it."""
    img = Image.new('L', (CELL, CELL), 0)
    bbox = font.getbbox(ch)
    w, h = bbox[2] - bbox[0], bbox[3] - bbox[1]
    if w <= 0 or h <= 0:
        return bytearray((CELL * CELL + 7) // 8), False
    # Centred on both axes, as dtcjk.py centres it in the line ((size-w)//2).
    x = (CELL - w) // 2 - bbox[0]
    y = (CELL - h) // 2 - bbox[1]
    ImageDraw.Draw(img).text((x, y), ch, font=font, fill=255)
    px = img.load()
    bits = bytearray((CELL * CELL + 7) // 8)
    ink = False
    for r in range(CELL):
        for c in range(CELL):
            if px[c, r] >= THRESHOLD:
                i = r * CELL + c
                bits[i >> 3] |= 0x80 >> (i & 7)
                ink = True
    return bits, ink


def main():
    args = sys.argv[1:]
    if not args:
        sys.exit(__doc__)
    out = args.pop(0)
    chars = set()
    sources = []
    only = False
    i = 0
    while i < len(args):
        if args[i] == '--chars':
            i += 1
            chars.update(ch for ch in args[i] if ord(ch) >= 0x80)
        elif args[i] == '--only-chars':
            only = True
        else:
            sources.append(args[i])
        i += 1
    if not only:
        if not sources:
            sources = [p for p in DEFAULT_SOURCES if os.path.exists(os.path.join(ROOT, p))]
        chars.update(collect_chars(sources))
    if not chars:
        sys.exit('cjkfont12: no non-ASCII characters given or found')

    font_path, font = load_font()
    codes = sorted(ord(ch) for ch in chars)
    if codes[-1] > 0xFFFF:
        sys.exit('cjkfont12: code points above U+FFFF are not supported')
    bits = bytearray()
    missing = []
    for cp in codes:
        b, ink = glyph_bits(font, chr(cp))
        if not ink:
            missing.append(chr(cp))
        bits += b
    for ch in missing:
        print('warning: no ink for U+%04X %s' % (ord(ch), ord(ch) and ch), file=sys.stderr)

    per = (CELL * CELL + 7) // 8
    c = ['// Generated by tools/cjkfont12.py from Fusion Pixel Font 12 px proportional',
         '// zh_hans (SIL OFL 1.1): a bitmap-style face, rasterised at its design',
         '// size with no supersampling, ink thresholded at >= 128, one %d x %d cell'
         % (CELL, CELL),
         '// per glyph, rows packed continuously MSB first. Enlarged by an integer',
         '// factor at draw time, so every source pixel becomes a sharp square.',
         '// Do not edit; regenerate after changing any UI string.',
         '#include "dt_cjk.h"', '']
    c.append('static const uint16_t %s_cp[%d] = {' % (FONT_NAME, len(codes)))
    for j in range(0, len(codes), 12):
        row = codes[j:j + 12]
        c.append('  ' + ', '.join('0x%04X' % v for v in row) + ',')
    c.append('};')
    c.append('static const uint8_t %s_bits[%d] = {' % (FONT_NAME, len(bits)))
    for j in range(0, len(bits), 24):
        c.append('  ' + ','.join('0x%02x' % v for v in bits[j:j + 24]) + ',')
    c.append('};')
    c.append('const dt_cjk_font_t %s = {%s_cp, %s_bits, %d, '
             '%d, %d, %d};' % (FONT_NAME, FONT_NAME, FONT_NAME, len(codes),
                               CELL, CELL, CELL))
    c.append('')
    open(out, 'w', encoding='ascii', newline='\n').write('\n'.join(c))
    print('cjkfont12: %d glyphs, %d bytes (%d B each), font %s -> %s'
          % (len(codes), len(bits), per, os.path.basename(font_path), out),
          file=sys.stderr)


if __name__ == '__main__':
    main()