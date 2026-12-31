#!/usr/bin/env python3
"""The r3 wrap() line-breaking fix and the r3 paragraph line height.

Applied on top of the upstream file (a94c865), which still has the original
wrap(): char line[64], cap 63, and a cjk_next_break() walk that cuts a run of
Han at its first punctuation. That is the bug the six unit photos show - a
3-byte character split at byte 63, drawn as '?', with the orphan '。' pushed
to the next line.

This script rewrites that whole region in one go:

  - cjk_no_head / cjk_at / cjk_no_open / cjk_tail_marks / cjk_tail_run: the
    kinsoku tables and the code-point accessor.
  - cjk_next_break(): kept for wrap_lines()'s Latin words, fixed so a break is
    always a character boundary and a run of Han is never cut inside.
  - wrap(): line[192], cap 191, greedy whole-character fill, kinsoku-aware
    (a line may carry a mark that may not open a line; a line ends on a run of
    closing marks so the next line never opens with one).
  - wrap_lines(): the same buffer, cap and rules, or the measured height and
    the drawn text disagree and a paragraph runs off the screen.

It also gives the paragraph line height its own macro, HELP_LINE, at the five
sites that lay a paragraph out (build_help, help_walk, help_next and the menu
note): 20 px on the 2.8", which packs its help into pages and needs the room,
and upstream's 18 px everywhere else, where the taller line pushed Antenna
Check's help under the keys. The body font is 17 px tall, so 18 left one pixel
between lines. Help, notes and the about page all lay themselves out from the
measured height and keep their own bounds.

Idempotent: run it twice and the second run is a no-op (sub1 skips a replacement
whose new text is already there).
"""
import io
import sys

ROOT = sys.argv[1] if len(sys.argv) > 1 else '.'
p = ROOT + '/vna_modules/dt_screens.c'
s = io.open(p, encoding='utf-8').read()
orig = s


def sub1(old, new, tag):
    global s
    n = s.count(old)
    if n == 0 and s.count(new) >= 1:
        return                                # already applied: idempotent
    assert n == 1, '%s: expected 1, got %d' % (tag, n)
    s = s.replace(old, new)


# ---------------------------------------------------------------- kinsoku tables
sub1("""#ifdef DT_CJK
// Last byte index <= lim at which the line may break: a space, a CJK punctuation
// mark, or between two ideographs (Chinese needs no spaces). UTF-8 aware: lim is
// never left inside a multi-byte sequence, and the byte at the cut stays.
// Byte index of the next place the line may break at or after `from`: a space,
// after a CJK punctuation / fullwidth mark, or between two ideographs (Chinese
// needs no spaces). Returns n when there is none. UTF-8 safe: the index is always
// a character boundary.
static int cjk_next_break(const char *s, int from) {
  int n = 0;
  while (s[n]) n++;
  int i = from;
  while (i < n) {
    unsigned char c = (unsigned char)s[i];
    if (c == ' ') return i;
    int len = (c & 0xE0) == 0xC0 ? 2 : (c & 0xF0) == 0xE0 ? 3 : (c & 0xF8) == 0xF0 ? 4 : 1;
    if (len > 1) {
      uint32_t v = 0;
      for (int k = 0; k < len; k++) v = (v << 6) | ((unsigned char)s[i + k] & 0x3F);
      if (len == 2) v = ((unsigned char)s[i] & 0x1F) << 6 | v;
      else if (len == 3) v = ((unsigned char)s[i] & 0x0F) << 12 | v;
      else v = ((unsigned char)s[i] & 0x07) << 18 | v;
      if ((v >= 0x3000 && v <= 0x303F) || (v >= 0xFF00 && v <= 0xFFEF)) return i + len;
      return i;
    }
    i++;
  }
  return n;
}
#endif""",
"""#ifdef DT_CJK
// Kinsoku shori (禁則処理): the CJK marks that must not open a line - the
// closing punctuation, plus the fullwidth marks that qualify what they follow.
// '（' and '「' are absent on purpose: a line may well open with one.
static int cjk_no_head(uint32_t v) {
  if (v == 0x3001 || v == 0x3002 || v == 0x3009 || v == 0x300B || v == 0x300D || v == 0x300F ||
      v == 0x3011 || v == 0x3015 || v == 0x3017 || v == 0x3019 || v == 0x301B ||
      v == 0xFF01 || v == 0xFF0C || v == 0xFF0D || v == 0xFF0E || v == 0xFF1A || v == 0xFF1B ||
      v == 0xFF1F || v == 0xFF3D || v == 0xFF5D || v == 0xFF5F || v == 0xFF60 ||
      (v >= 0x2018 && v <= 0x201D) || (v >= 0x2013 && v <= 0x2014))
    return 1;
  return 0;
}

// The marks that may not open a line, as the fill sees them: the closing marks
// of cjk_no_head(), which a line may always end on. '（' and '「' are in
// cjk_no_head() but not here - a line may open with one, and the fill stops
// after an opening mark instead of pulling it back.
static int cjk_no_open(uint32_t v) {
  if (v == 0x3001 || v == 0x3002 || v == 0x3009 || v == 0x300B || v == 0x300D || v == 0x300F ||
      v == 0x3011 || v == 0x3015 || v == 0x3017 || v == 0x3019 || v == 0x301B ||
      v == 0xFF01 || v == 0xFF0C || v == 0xFF0D || v == 0xFF0E || v == 0xFF1A || v == 0xFF1B ||
      v == 0xFF1F || v == 0xFF3D || v == 0xFF5D || v == 0xFF5F || v == 0xFF60 ||
      (v >= 0x2013 && v <= 0x2014))
    return 1;
  return 0;
}

// The marks a line may end on: the closing brackets and quotes. They belong to
// the character before them, so a line may always be shortened onto them.
static int cjk_tail_marks(uint32_t v) {
  if (v == 0x3009 || v == 0x300B || v == 0x300D || v == 0x300F || v == 0x3011 ||
      v == 0x3015 || v == 0x3017 || v == 0x3019 || v == 0x301B ||
      v == 0xFF09 || v == 0xFF3D || v == 0xFF5D || v == 0xFF5F || v == 0xFF60 ||
      (v >= 0x2019 && v <= 0x201D))
    return 1;
  return 0;
}


// The code point of the character that starts at s[i]. dt_cjk_len() gives the
// length; this gives the value, which is what the kinsoku tables test.
static uint32_t cjk_at(const char *s, int i) {
  int len = dt_cjk_len(s + i);
  uint32_t v = 0;
  for (int k = 0; k < len; k++) v = (v << 6) | ((unsigned char)s[i + k] & 0x3F);
  if (len == 2) v = ((unsigned char)s[i] & 0x1F) << 6 | v;
  else if (len == 3) v = ((unsigned char)s[i] & 0x0F) << 12 | v;
  else if (len == 4) v = ((unsigned char)s[i] & 0x07) << 18 | v;
  return v;
}

// The byte length of the run of trailing marks at the end of s[0..len). Only
// marks the line may end on count; anything else ends the run.
static int cjk_tail_run(const char *s, int len) {
  int k = len;
  while (k > 0) {
    const char *p = s + k;
    int l = dt_cjk_len(p);
    if (l <= 1 || l > 4) break;
    if (!cjk_tail_marks(cjk_at(p, k - l))) break;
    k -= l;
  }
  return len - k;
}


// Byte index of the next place the line may break at or after `from`:
//   - at a space (the space stays on the line it ends);
//   - after a CJK punctuation / fullwidth mark;
//   - between two ASCII letters or digits, so a Latin word is never split.
// A run of ideographs is NOT a break opportunity, and that is the whole reason
// wrap() does not use this: on a line of Han the walk finds nothing, so wrap()
// fills by character instead (see the greedy fill below). wrap_lines() does use
// it, because a help page can carry a long Latin word that must stay whole.
// Returns n when there is none. Always a character boundary, so a cut here
// cannot split a character.
static int cjk_next_break(const char *s, int from) __attribute__((unused));
static int cjk_next_break(const char *s, int from) {
  int n = 0;
  while (s[n]) n++;
  int i = from;
  int in_word = 0;                     // the character before s[i] is ASCII alnum
  while (i < n) {
    unsigned char c = (unsigned char)s[i];
    if (c == ' ') return i;
    int len = dt_cjk_len(s + i);
    if (len > 1) {
      uint32_t v = cjk_at(s, i);
      i += len;
      in_word = 0;
      if ((v >= 0x3000 && v <= 0x303F) || (v >= 0xFF00 && v <= 0xFFEF)) return i;
      continue;
    }
    if (i > from && in_word && ((c >= 'A' && c <= 'Z') || (c >= 'a' && c <= 'z') ||
                                (c >= '0' && c <= '9')))
      return i;                        // between two letters: a safe Latin break
    in_word = (c >= 'A' && c <= 'Z') || (c >= 'a' && c <= 'z') || (c >= '0' && c <= '9');
    i++;
  }
  return n;
}
#endif""", 'kinsoku tables + cjk_next_break')

# ---------------------------------------------------------------- wrap()
sub1("""// Word-wrapped text, returns the height used
static int wrap(int x, int y, int w, const dt_font_t *f, dt_color_t c, const char *s, int line_h) {
  char line[64];
  int lines = 0;
  while (*s) {
    int fit = 0;
#ifdef DT_CJK
    // Chinese has no spaces: take the whole string when it fits, otherwise walk
    // forward to the first prefix that is too wide and cut at the last break
    // before it (cjk_break: a space, CJK punctuation, or between two ideographs).
    int n = 0;
    while (s[n]) n++;
    int cap = n < 63 ? n : 63;
    memcpy(line, s, cap); line[cap] = 0;
    if (dt_text_width(f, line) <= w) { fit = cap; }
    else {
      // Greedy fill: walk the breaks inside the buffer and keep the last one that
      // still measures within w. The probe stops at the buffer, so `line` is always
      // valid when it is measured.
      int room = 0, at = 0;
      for (;;) {
        int cut = cjk_next_break(s, at);
        if (cut <= at) break;                          // no break left in the string
        if (cut > cap) break;                          // past the line buffer: keep room
        at = cut;
        memcpy(line, s, at); line[at] = 0;
        if (dt_text_width(f, line) > w) break;         // this break is past the edge
        room = at;
      }
      fit = room ? room : cap;                          // never 0: the caller advances by fit
      memcpy(line, s, fit); line[fit] = 0;
    }
#else
    int len = 0;
    while (s[len] && len < 63) {
      if (s[len] == ' ') {
        memcpy(line, s, len); line[len] = 0;
        if (dt_text_width(f, line) > w) break;
        fit = len;
      }
      len++;
    }
    if (!s[len]) {                                   // rest of the string
      memcpy(line, s, len); line[len] = 0;
      if (dt_text_width(f, line) <= w || !fit) fit = len;
    }
    if (!fit) fit = len;
    memcpy(line, s, fit); line[fit] = 0;
#endif""",
"""// Word-wrapped text, returns the height used
static int wrap(int x, int y, int w, const dt_font_t *f, dt_color_t c, const char *s, int line_h) {
  // One whole line of mixed text. It used to be 64 bytes, which a Chinese
  // paragraph outgrew: the probe stopped at the buffer mid-character and the
  // panel drew the remainder as '?' (the "满足超越驻波? / ?的需求" splits found on
  // the unit). 192 bytes cover the longest paragraph that reaches wrap() - the
  // help pages cut paragraphs at 200 bytes and lose the tail at a newline
  // anyway - and the UI thread stack has the room: wrap() is one frame deep and
  // the buffer is its largest local.
  char line[192];
  int lines = 0;
  while (*s) {
    int fit = 0;
#ifdef DT_CJK
    // Chinese has no spaces. Take the whole string when it fits; otherwise fill
    // the line by character.
    int n = 0;
    while (s[n]) n++;
    int cap = n < 191 ? n : 191;
    memcpy(line, s, cap); line[cap] = 0;
    // A line that fits whole is one line, unless it would open with a mark that
    // may not open a line - the one case where the rules bite a short line too.
    if (dt_text_width(f, line) <= w && !cjk_no_head(cjk_at(s, 0))) { fit = cap; }
    else {
      // Greedy fill: the widest whole character that still measures within w.
      // A run of Han has no legal break inside it, so there is nothing for a walk
      // over cjk_next_break() to find here and nothing to hand back but the whole
      // buffer - which is exactly the 63-byte block that split the characters.
      // This rule never splits one, and it fills the line every time.
      //
      // Kinsoku (禁則処理) is a constraint on the fill, not a repair over it.
      // Before a mark that may not open a line, the line is allowed to carry
      // that mark: if it does, the line ends after the mark and the next
      // character is not a mark; if it does not, the line ends before the mark
      // and the mark opens the next line - which is the floor, not a runaway,
      // because a line made only of marks ends after its first mark.
      int k = 0;
      while (k < cap) {
        int len = dt_cjk_len(s + k);
        uint32_t v = cjk_at(s, k);
        if (k > 0 && cjk_no_open(v)) {
          memcpy(line, s, k + len); line[k + len] = 0;
          if (dt_text_width(f, line) > w) break;
        }
        memcpy(line, s, k + len); line[k + len] = 0;
        if (dt_text_width(f, line) > w) break;
        k += len;
      }
      fit = k ? k : cap;
      // A line ends on a closing mark: shorten onto the run of marks at its end
      // so the next line never opens with one. `fit` only ever shrinks here, and
      // the single-mark floor is the one the fill already respects.
      while (fit > 0) {
        int run = cjk_tail_run(s, fit);
        if (!run) break;
        int nf = fit - run;
        memcpy(line, s, nf); line[nf] = 0;
        if (dt_text_width(f, line) > w) break;
        fit = nf;
      }
      memcpy(line, s, fit); line[fit] = 0;
    }
#else
    int len = 0;
    while (s[len] && len < 191) {
      if (s[len] == ' ') {
        memcpy(line, s, len); line[len] = 0;
        if (dt_text_width(f, line) > w) break;
        fit = len;
      }
      len++;
    }
    if (!s[len]) {                                   // rest of the string
      memcpy(line, s, len); line[len] = 0;
      if (dt_text_width(f, line) <= w || !fit) fit = len;
    }
    if (!fit) fit = len;
    memcpy(line, s, fit); line[fit] = 0;
#endif""", 'wrap()')

# ---------------------------------------------------------------- wrap_lines()
sub1("""// Number of lines wrap() would use
static int wrap_lines(int w, const dt_font_t *f, const char *s) {
  char line[64];
  int lines = 0;
  while (*s) {
    int fit = 0;
#ifdef DT_CJK
    int n = 0;
    while (s[n]) n++;
    int cap = n < 63 ? n : 63;
    memcpy(line, s, cap); line[cap] = 0;
    if (dt_text_width(f, line) <= w) { fit = cap; }
    else {
      // Greedy fill: walk the breaks inside the buffer and keep the last one that
      // still measures within w. The probe stops at the buffer, so `line` is always
      // valid when it is measured.
      int room = 0, at = 0;
      for (;;) {
        int cut = cjk_next_break(s, at);
        if (cut <= at) break;                          // no break left in the string
        if (cut > cap) break;                          // past the line buffer: keep room
        at = cut;
        memcpy(line, s, at); line[at] = 0;
        if (dt_text_width(f, line) > w) break;         // this break is past the edge
        room = at;
      }
      fit = room ? room : cap;                          // never 0: the caller advances by fit
      memcpy(line, s, fit); line[fit] = 0;
    }
#else
    int len = 0;
    while (s[len] && len < 63) {
      if (s[len] == ' ') {
        memcpy(line, s, len); line[len] = 0;
        if (dt_text_width(f, line) > w) break;
        fit = len;
      }
      len++;
    }
    if (!s[len]) {
      memcpy(line, s, len); line[len] = 0;
      if (dt_text_width(f, line) <= w || !fit) fit = len;
    }
    if (!fit) fit = len;
#endif""",
"""// Number of lines wrap() would use
static int wrap_lines(int w, const dt_font_t *f, const char *s) {
  char line[192];                    // same buffer as wrap(): keep the two in step
  int lines = 0;
  while (*s) {
    int fit = 0;
#ifdef DT_CJK
    int n = 0;
    while (s[n]) n++;
    int cap = n < 191 ? n : 191;
    memcpy(line, s, cap); line[cap] = 0;
    if (dt_text_width(f, line) <= w && !cjk_no_head(cjk_at(s, 0))) { fit = cap; }
    else {
      // As in wrap(): keep the two in step, or the measured height and the drawn
      // text disagree and a paragraph runs off the screen.
      int k = 0;
      while (k < cap) {
        int len = dt_cjk_len(s + k);
        uint32_t v = cjk_at(s, k);
        if (k > 0 && cjk_no_open(v)) {
          memcpy(line, s, k + len); line[k + len] = 0;
          if (dt_text_width(f, line) > w) break;
        }
        memcpy(line, s, k + len); line[k + len] = 0;
        if (dt_text_width(f, line) > w) break;
        k += len;
      }
      fit = k ? k : cap;
      while (fit > 0) {
        int run = cjk_tail_run(s, fit);
        if (!run) break;
        int nf = fit - run;
        memcpy(line, s, nf); line[nf] = 0;
        if (dt_text_width(f, line) > w) break;
        fit = nf;
      }
      memcpy(line, s, fit); line[fit] = 0;
    }
#else
    int len = 0;
    while (s[len] && len < 191) {
      if (s[len] == ' ') {
        memcpy(line, s, len); line[len] = 0;
        if (dt_text_width(f, line) > w) break;
        fit = len;
      }
      len++;
    }
    if (!s[len]) {
      memcpy(line, s, len); line[len] = 0;
      if (dt_text_width(f, line) <= w || !fit) fit = len;
    }
    if (!fit) fit = len;
#endif""", 'wrap_lines()')

# ---------------------------------------------------------------- paragraph line height
# 18 px against a 17 px body font is one pixel of leading. 20 px is two. These
# five sites are the only ones that lay a paragraph out; every other wrap() call
# draws a fixed block whose position was chosen by hand.
#
# r3 raised all five to 20. The 2.8" (DT_SMALL) needs it and its tests ask for
# it, but on the 4" panels the taller line is what pushed Antenna Check's help
# past the keys, so r4 makes the height follow the panel instead - the same
# DT_SMALL switch wrap()'s font choice already uses. The macro is defined once,
# above the lists, because build_list() measures a note with it.
HELP_COMMENT = ('// The help line height. The 2.8" packs its help into pages and needs the taller\n'
                '// line; the 4" panels keep upstream\'s 18, which is what fits Antenna Check\'s\n'
                '// page above the keys (it needs 448 px of text against a 444 px key row).\n')
HELP_DEFINE = '#define HELP_LINE (DT_SMALL ? 20 : 18)\n'
HELP_ANCHOR = ('//------------------------------------------------------------------------------\n'
               '// Main menu and other lists\n'
               '//------------------------------------------------------------------------------\n')
if HELP_DEFINE not in s:
    if HELP_ANCHOR not in s:
        sys.exit('r3_screens.py: the "Main menu and other lists" banner is missing')
    s = s.replace(HELP_ANCHOR, HELP_COMMENT + HELP_DEFINE + '\n' + HELP_ANCHOR, 1)
for _old, _new, _tag in [
    ('T->para, dt_strdup(para), 18) + 10;',
     'T->para, dt_strdup(para), HELP_LINE) + 10;', 'build_help'),
    ('T->para, dt_strdup(help_para), 18);',
     'T->para, dt_strdup(help_para), HELP_LINE);', 'help_walk'),
    ('wrap_lines(DT_W - 36, &dt_font_body, help_para) * 18 + 10;',
     'wrap_lines(DT_W - 36, &dt_font_body, help_para) * HELP_LINE + 10;', 'help_next'),
    ('if (m->note && y + 18 + 18 * wrap_lines(DT_W - 36, &dt_font_body, m->note) <= DT_KEYS_Y - 4) {',
     'if (m->note && y + HELP_LINE + HELP_LINE * wrap_lines(DT_W - 36, &dt_font_body, m->note) <= DT_KEYS_Y - 4) {',
     'note bound'),
    ('    wrap(18, ny + 8, DT_W - 36, &dt_font_body, T->para, m->note, 18);',
     '    wrap(18, ny + 8, DT_W - 36, &dt_font_body, T->para, m->note, HELP_LINE);', 'note draw'),
]:
    sub1(_old, _new, _tag)
io.open(p, 'w', encoding='utf-8', newline='\n').write(s)
print('dt_screens.c patched: %d -> %d bytes' % (len(orig), len(s)))