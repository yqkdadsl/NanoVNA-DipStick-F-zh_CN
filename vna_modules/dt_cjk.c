/*
 * UTF-8 and CJK text support for the Dude Tested UI, see dt_cjk.h
 * GPL v3 or later, same as NanoVNA-D.
 */
#include <stddef.h>
#include "dt_cjk.h"

uint32_t dt_cjk_next(const char **ps) {
  const unsigned char *s = (const unsigned char *)*ps;
  unsigned c = *s++;
  int n;
  uint32_t v;
  if ((c & 0xE0) == 0xC0)      { v = c & 0x1F; n = 1; }
  else if ((c & 0xF0) == 0xE0) { v = c & 0x0F; n = 2; }
  else if ((c & 0xF8) == 0xF0) { v = c & 0x07; n = 3; }
  else { *ps = (const char *)s; return 0xFFFD; }
  while (n--) {
    if ((*s & 0xC0) != 0x80) { *ps = (const char *)s; return 0xFFFD; }
    v = (v << 6) | (*s++ & 0x3F);
  }
  *ps = (const char *)s;
  return v;
}

// Length in bytes of the UTF-8 sequence at s. ASCII, the fonts' own single-byte
// symbol bytes (0x7F..0x84) and a malformed lead all give 1, so a caller walking
// by this always lands on a boundary and always makes progress.
int dt_cjk_len(const char *s) {
  const unsigned char c = (const unsigned char)*s;
  if ((c & 0xE0) == 0xC0) return 2;
  if ((c & 0xF0) == 0xE0) return 3;
  if ((c & 0xF8) == 0xF0) return 4;
  return 1;
}

// Byte index of the character `from` characters past the start of s, clamped to
// the end. Walking by characters rather than by bytes is what lets the kinsoku
// test look at the next character without decoding the whole line first.
int dt_utf8_next(const char *s, int from) {
  int n = 0;
  while (s[n]) {
    if ((from -= dt_cjk_len(s + n)) <= 0) return n;
    n++;
  }
  return n;
}

// Byte index of the last character boundary at or before lim, so a limit never
// falls inside a sequence.
int dt_utf8_prev(const char *s, int lim) {
  if (lim <= 0) return 0;
  int n = 0;
  while (s[n]) {
    int len = dt_cjk_len(s + n);
    if (n + len > lim) return n;
    n += len;
  }
  return n;
}

static int cjk_find(const dt_cjk_font_t *cf, uint32_t cp) {
  int lo = 0, hi = (int)cf->count - 1;
  while (lo <= hi) {
    int mid = (lo + hi) >> 1;
    uint32_t v = cf->cp[mid];
    if (v == cp) return mid;
    if (v < cp) lo = mid + 1;
    else hi = mid - 1;
  }
  return -1;
}

// Integer scale of the 12 px Chinese table: 1x for body text, 2x for menu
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
  if (cp > 0xFFFF) return 0;
  int i = cjk_find(cf, cp);
  if (i < 0) return 0;
  int bytes = (cf->w * cf->h + 7) / 8;
  out->bits = cf->bits + (uint32_t)i * (uint32_t)bytes;
  out->w = cf->w;
  out->h = cf->h;
  out->adv = cf->adv;
  out->scale = scale;
  return 1;
}
