#!/usr/bin/env python3
"""r4: adopt hugen79's cjk_scale() verbatim, so the 12 px table is enlarged the
same way the reference project enlarges its own.

Idempotent: every replacement is skipped when the new text is already there.
"""
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PATH = os.path.join(ROOT, 'vna_modules', 'dt_cjk.c')

OLD = '''int dt_cjk_get(const dt_font_t *f, uint32_t cp, dt_cjk_glyph_t *out) {
  // The title and huge fonts are much taller than the body. When the native
  // 40 px subset is compiled in (dt_cjk40), draw those cells at 1:1 instead of
  // stretching the 20 px cells 2x: the 2x stretch is nearest-neighbour, so its
  // diagonal and curved strokes show as staircases on the panel.
  const dt_cjk_font_t *cf = &dt_cjk20;
  uint8_t scale = 1;
  if (f == &dt_font_title || f == &dt_font_huge) {
#ifdef DT_CJK40
    cf = &dt_cjk40;
#else
    scale = 2;
#endif
  }
'''

NEW = '''// Integer scale of the 12 px Chinese table: 1x for body text, 2x for menu
// labels (dt_font_big), 3x for page titles (dt_font_title). Nearest-neighbour
// scaling keeps a pixel font perfectly sharp. Copied from hugen79's
// NanoVNA-DipStick-zh_CN, whose font tables have exactly our heights, so the
// same cut-offs give the same result there as here.
static int cjk_scale(const dt_font_t *f) {
  return f->height >= 30 ? 3 : f->height >= 21 ? 2 : 1;
}

int dt_cjk_get(const dt_font_t *f, uint32_t cp, dt_cjk_glyph_t *out) {
  // The title and huge fonts are much taller than the body. When the native
  // 36 px subset is compiled in (dt_cjk40), draw those cells at 1:1 instead of
  // stretching the 12 px cells 3x: the 3x stretch is nearest-neighbour, so its
  // diagonal and curved strokes show as staircases on the panel.
  const dt_cjk_font_t *cf = &dt_cjk20;
  uint8_t scale = (uint8_t)cjk_scale(f);
  if (f == &dt_font_title || f == &dt_font_huge) {
#ifdef DT_CJK40
    cf = &dt_cjk40;
    scale = 1;
#endif
  }
'''


def sub1(text, old, new, label):
    if old in text:
        return text.replace(old, new, 1), True
    if new in text:
        return text, False
    sys.exit('%s: neither old nor new text found' % label)


def main():
    src = open(PATH, encoding='utf-8').read()
    out, changed = sub1(src, OLD, NEW, 'dt_cjk_get')
    if changed:
        open(PATH, 'w', encoding='utf-8', newline='\n').write(out)
        print('r4_scale: patched %s' % PATH)
    else:
        print('r4_scale: %s already up to date' % PATH)


if __name__ == '__main__':
    main()