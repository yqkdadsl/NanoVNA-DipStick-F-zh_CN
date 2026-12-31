#!/usr/bin/env python3
"""The r3 vs r4 comparison sheet: six words, rendered 1:1 by both pipelines.

The decoder is a line-by-line port of the firmware's own draw_cjk_glyph()
(vna_modules/dt_gfx.c), so this sheet shows exactly what the panel draws:

    // firmware (draw_cjk_glyph)
    //   dt_cjk_get():  out->bits = cf->bits + i * bytes;   i = sorted-table index
    //   draw_cjk_glyph(): int i = r * w + col;
    //                    cg->bits[i >> 3] & (0x80 >> (i & 7))
    //                    fill(gx + col * sc, gy + r * sc, sc, sc, c);
    // here
    //   byte = bits[gbase + (i >> 3)]
    //   if byte & (0x80 >> (i & 7)): ink at (col, r)

Glyphs come from the two generated tables themselves:

  r3 - dt_fonts_cjk20.c from commit a94c865 (Noto Sans SC, 20 x 20 cell,
       4x supersampling, threshold 110);
  r4 - the current dt_fonts_cjk20.c (Fusion Pixel 12 px, design size,
       no supersampling, threshold 128), and dt_cjk40.c for the 36 x 34
       page-title subset.

Each word is drawn at the integer scale the firmware uses for it
(cjk_scale(): 1x body text, 2x menu labels, 3x page titles), nearest-neighbour,
one source pixel becoming one scale x scale square. Two colour schemes per
word: white background / black ink, and blue background / white ink (the DAY
theme's accent, DT_RGB(20, 70, 184)). The dt_cjk40 "无负载" row is drawn 1:1
inside a mock of build_check()'s hero band, exactly as the firmware lays it
out: dt_text(18, y + 26, &dt_font_title, T->warn, ...) with the cell centred
in the line box (dt_cjk_line_px), warn = DT_RGB(255, 158, 27) on the accent
highlight DT_RGB(255, 208, 0).

    python3 tools/r4_compare.py out/r4_compare.png
"""
import os
import re
import subprocess
import sys

from PIL import Image, ImageDraw, ImageFont

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.join(ROOT, 'out', 'r4_compare.png')

WORDS = [
    ('天线检查', 2, '菜单标签 2x（dt_font_big）'),
    ('最佳驻波比', 2, '菜单标签 2x（dt_font_big）'),
    ('主菜单', 2, '菜单标签 2x（dt_font_big）'),
    ('电缆检测', 2, '菜单标签 2x（dt_font_big）'),
    ('打开', 1, '正文 / 软键 1x（dt_font_body）'),
    ('无负载', 3, '页面标题 3x（dt_font_title）'),
]

PAGE_BG = (255, 255, 255)
BLUE = (20, 70, 184)            # DAY theme accent
MUTED = (110, 110, 118)
RULE = (205, 205, 212)


def load_table(spec):
    """(codepoints, bits, w, h, adv) from a dt_fonts_cjk*.c: a path or 'rev:FILE'."""
    if spec.startswith('rev:'):
        ref, path = spec[4:].split(':', 1)
        text = subprocess.run(['git', '-C', ROOT, 'show', '%s:%s' % (ref, path)],
                              capture_output=True, text=True, check=True).stdout
    else:
        text = open(os.path.join(ROOT, spec), encoding='utf-8').read()
    cp = [int(v, 16) for v in re.findall(r'0x([0-9A-Fa-f]{4})',
          re.search(r'_cp\[\d+\] = \{([^}]*)\}', text).group(1))]
    bits = bytes(int(v, 16) for v in re.findall(r'0x([0-9A-Fa-f]{2})',
          re.search(r'_bits\[\d+\] = \{([^}]*)\}', text).group(1)))
    n, w, h, adv = [int(v) for v in re.search(
        r'dt_cjk_font_t \w+ = \{[^,]+, [^,]+, (\d+), (\d+), (\d+), (\d+)\}',
        text).groups()]
    assert len(cp) == n and len(bits) == n * ((w * h + 7) // 8), spec
    return cp, bits, w, h, adv


def glyph_img(cp, bits, w, h, adv, ch):
    """One glyph as an L image, decoded exactly like draw_cjk_glyph().

    i = r * w + col counts pixels from the glyph's own first byte, and
    gbase = g * per is the byte offset dt_cjk_get() adds to cf->bits. The
    parenthesis around (i >> 3) is the whole point: '+' binds tighter than
    '>>' in Python, so without it the base offset leaks into the bit maths.
    """
    g = cp.index(ord(ch))
    per = (w * h + 7) // 8
    gbase = g * per
    img = Image.new('L', (w, h), 0)
    px = img.load()
    for r in range(h):
        for col in range(w):
            i = r * w + col
            if bits[gbase + (i >> 3)] & (0x80 >> (i & 7)):
                px[col, r] = 255
    return img


def blit(canvas, img, x, y, scale, ink):
    if scale == 1:
        canvas.paste(ink, (x, y), img)
    else:
        canvas.paste(ink, (x, y), img.resize(
            (img.width * scale, img.height * scale), Image.NEAREST))


def main():
    r3 = load_table('rev:a94c865:NANOVNA_F_V2/dt_fonts_cjk20.c')
    r4 = load_table('NANOVNA_F_V2/dt_fonts_cjk20.c')
    c40 = load_table('NANOVNA_F_V2/dt_fonts_cjk40.c')

    # --- decode, then check every glyph is a real character, not snow --------
    rows = []
    for word, scale, _label in WORDS:
        a = [glyph_img(*r3, c) for c in word]
        b = [glyph_img(*r4, c) for c in word]
        for (tab, imgs) in ((r3, a), (r4, b)):
            for ch, g in zip(word, imgs):
                n = sum(g.getdata()) // 255
                bb = g.getbbox()
                assert n >= 8, 'glyph too sparse: %s %s' % (ch, tab)
                assert bb and bb[0] >= 0 and bb[2] <= tab[2] and bb[3] <= tab[3], \
                    'glyph out of cell: %s %s' % (ch, tab)
        rows.append((word, scale, a, b))
    c40_imgs = [glyph_img(*c40, c) for c in '无负载']

    print('glyph checks passed: %d words x 2 tables + dt_cjk40' % len(rows))

    # --- layout --------------------------------------------------------------
    pad_x, col_gap = 28, 72
    head_h, label_h = 128, 20

    def col_w(n, cell, scale):
        return n * cell * scale + (n - 1) * 2 * scale

    widths = [max(col_w(len(w), r3[2], s) + 10, col_w(len(w), r4[2], s) + 10)
              for w, s, _a, _b in rows]
    body_w = max(widths)

    W = pad_x * 2 + body_w * 2 + col_gap
    H = head_h + 6
    for _w, s, _a, _b in rows:
        H += label_h + 4 + 2 * (20 * s + 12) + 34
    H += 240 + 26

    img = Image.new('RGB', (W, H), PAGE_BG)
    d = ImageDraw.Draw(img)

    noto = ('/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc'
            if os.path.exists('/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc')
            else '/usr/share/fonts/truetype/noto/NotoSansSC-Regular.ttf')
    f_head = ImageFont.truetype(noto, 21)
    f_sub = ImageFont.truetype(noto, 14)
    f_lbl = ImageFont.truetype(noto, 13)

    d.text((pad_x, 22), 'r3 · Noto 20 px · 4x 超采样', font=f_head, fill=(0, 0, 0))
    d.text((pad_x + body_w + col_gap, 22), 'r4 · Fusion Pixel 12 px', font=f_head, fill=(0, 0, 0))
    d.text((pad_x, 56), '字形直接取自两版字库表（r3 取 a94c865，r4 取当前树）；', font=f_sub, fill=MUTED)
    d.text((pad_x, 76), '解码逐行对照固件 draw_cjk_glyph()：行连续、MSB first、1 bit/像素，', font=f_sub, fill=MUTED)
    d.text((pad_x, 94), '按 cjk_scale() 的倍率整数放大，每个源像素变成一个 scale x scale 方块。', font=f_sub, fill=MUTED)
    d.line((pad_x, head_h - 10, W - pad_x, head_h - 10), fill=RULE)

    y = head_h + 6
    for word, scale, a, b in rows:
        d.text((pad_x, y), word + '  ·  %dx' % scale, font=f_lbl, fill=MUTED)
        y += label_h + 4
        for ink, bg in (((0, 0, 0), PAGE_BG), ((255, 255, 255), BLUE)):
            hgt = 20 * scale + 8
            d.rectangle((pad_x - 6, y - 4, pad_x + body_w + 6, y - 4 + hgt), fill=bg)
            d.rectangle((pad_x + body_w + col_gap - 6, y - 4,
                         pad_x + body_w * 2 + col_gap + 6, y - 4 + hgt), fill=bg)
            x = pad_x
            for g in a:
                blit(img, g, x, y, scale, ink)
                x += r3[4] * scale + 2 * scale
            x = pad_x + body_w + col_gap
            for g in b:
                blit(img, g, x, y, scale, ink)
                x += r4[4] * scale + 2 * scale
            y += 20 * scale + 12
        y += 22

    # --- dt_cjk40: 无负载, 1:1, inside build_check()'s hero band --------------
    d.line((pad_x, y + 8, W - pad_x, y + 8), fill=RULE)
    y += 20
    d.text((pad_x, y), '页面标题 dt_cjk40 · 36 x 34 · 1:1（上：hero band 实样 橙字黄底；下：黑字白底）',
           font=f_lbl, fill=MUTED)
    y += label_h + 4
    band_h = 110
    # swatch 1: the DT theme's hero band - warn (255, 158, 27) on accent (255, 208, 0)
    d.rectangle((pad_x - 6, y - 4, pad_x + 332, y + band_h + 4), fill=PAGE_BG)
    d.rectangle((pad_x, y, pad_x + 320, y + band_h), fill=(255, 208, 0))
    # dt_text(18, y + 26, &dt_font_title, T->warn, DT_LEFT, "无负载")
    # line box = dt_cjk_line_px = (36 * 2) >> 1 = 36; cell h 34, so
    # by = 26 + (36 - 34) / 2 = 27; drawn 1:1 (dt_cjk40 branch: scale 1)
    gx = pad_x + 18
    for ch, g in zip('无负载', c40_imgs):
        blit(img, g, gx, y + 27, 1, (255, 158, 27))
        gx += c40[4]
    y += band_h + 14
    # swatch 2: the same 1:1 glyphs, black ink on white, for the ink comparison
    d.rectangle((pad_x - 6, y - 4, pad_x + 332, y + 52), fill=PAGE_BG)
    gx = pad_x + 18
    for ch, g in zip('无负载', c40_imgs):
        blit(img, g, gx, y, 1, (0, 0, 0))
        gx += c40[4]
    y += 52 + 10
    d.text((pad_x, y),
           'dt_text(18, y+26, &dt_font_title, T->warn, …)：字模 1:1，行盒 36 px，字模 34 px，居中下移 1 px。',
           font=f_sub, fill=MUTED)

    os.makedirs(os.path.dirname(OUT) or '.', exist_ok=True)
    img.save(OUT)
    print('r4_compare: %s (%d x %d)' % (OUT, W, H))


if __name__ == '__main__':
    main()