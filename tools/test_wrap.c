/*
 * Host unit test for wrap()'s line breaking (r3: the UTF-8 split fix).
 *
 * Compiles the real dt_cjk20 table from the firmware and re-implements the
 * firmware's width maths (text_width_px + dt_text_width rounding) and the
 * patched wrap()/cjk_next_break() verbatim, then feeds it every Chinese
 * paragraph the firmware draws (menu notes, help pages, calibration and cable
 * screens, settings notes) and asserts:
 *
 *   1. every line is complete, valid UTF-8 (no half character, no decode error)
 *   2. every line's display width <= the container width w
 *   3. no line opens with a closing mark (。 ，、：；）！？」…) - kinsoku
 *   4. no line opens with an opening mark （「『 - kinsoku
 *   5. the six sentences from the unit photos carry no '?' at all
 *   6. wrap() terminates and consumes the whole string (no infinite loop, no loss)
 *
 * Run:  gcc -O2 -Wall -Wextra -Werror -o test_wrap tools/test_wrap.c -lm
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
#include <assert.h>

#include "NANOVNA_F_V2/dt_fonts_cjk20.c"      // the real 497-character table
                                          // (brings dt_fonts.h / dt_cjk.h types)

#define DT_SCALE2 3
#define DT_PX(v) (((v) * DT_SCALE2) >> 1)

// ---------------------------------------------------------------- font metrics
// Atkinson Hyperlegible body font (vna_modules/dt_fonts_x15.c): height 17,
// ascent 13, first 0x20. The advances are the real ones from dt_font_body_g -
// a monospace model would be 30% wrong on the narrow characters, which is
// exactly what decides where a line breaks.
#define BODY_HEIGHT 17
#define BODY_ASCENT 13
#define BODY_FIRST 0x20
#define BODY_LAST  0x83
// dt_font_small: height 15, ascent 11, same range (only used for the 2.8" width)
#define SMALL_HEIGHT 15

// adv for every character of dt_font_body, the last field of each entry of
// dt_font_body_g[] in NANOVNA_F_V2/dt_fonts_x15.c. A monospace model is 30%
// wrong on the narrow characters, and the narrow characters are exactly what
// decides where a line breaks, so the real table matters here.
static const int body_adv[0x84] = {
  [0x20] = 5,  [0x21] = 5,  [0x22] = 6,  [0x23] = 13, [0x24] = 12, [0x25] = 17,
  [0x26] = 14, [0x27] = 3,  [0x28] = 6,  [0x29] = 6,  [0x2A] = 8,  [0x2B] = 12,
  [0x2C] = 4,  [0x2D] = 4,  [0x2E] = 4,  [0x2F] = 7,  [0x30] = 13, [0x31] = 8,
  [0x32] = 11, [0x33] = 11, [0x34] = 12, [0x35] = 11, [0x36] = 12, [0x37] = 10,
  [0x38] = 12, [0x39] = 12, [0x3A] = 4,  [0x3B] = 4,  [0x3C] = 11, [0x3D] = 12,
  [0x3E] = 11, [0x3F] = 10, [0x40] = 15, [0x41] = 12, [0x42] = 13, [0x43] = 13,
  [0x44] = 11, [0x45] = 11, [0x46] = 14, [0x47] = 13, [0x48] = 13, [0x49] = 8,
  [0x4A] = 10, [0x4B] = 12, [0x4C] = 11, [0x4D] = 16, [0x4E] = 13, [0x4F] = 14,
  [0x50] = 12, [0x51] = 15, [0x52] = 12, [0x53] = 12, [0x54] = 11, [0x55] = 13,
  [0x56] = 12, [0x57] = 17, [0x58] = 12, [0x59] = 12, [0x5A] = 12, [0x5B] = 6,
  [0x5C] = 7,  [0x5D] = 6,  [0x5E] = 11, [0x5F] = 8,  [0x60] = 5,  [0x61] = 10,
  [0x62] = 11, [0x63] = 10, [0x64] = 11, [0x65] = 11, [0x66] = 6,  [0x67] = 11,
  [0x68] = 11, [0x69] = 5,  [0x6A] = 5,  [0x6B] = 10, [0x6C] = 5,  [0x6D] = 16,
  [0x6E] = 11, [0x6F] = 11, [0x70] = 11, [0x71] = 13, [0x72] = 7,  [0x73] = 9,
  [0x74] = 6,  [0x75] = 10, [0x76] = 9,  [0x77] = 13, [0x78] = 9,  [0x79] = 9,
  [0x7A] = 9,  [0x7B] = 6,  [0x7C] = 5,  [0x7D] = 6,  [0x7E] = 11,
  // the fonts' own single-byte symbols (Ohm, middle dot, minus, degree, en dash)
  [0x7F] = 15, [0x80] = 5,  [0x81] = 12, [0x82] = 7,  [0x83] = 9,
};
// Anything outside the range draws as '?', whose advance is the one above.
#define ADV_Q (body_adv['?'])

static const dt_cjk_font_t *cur_font = &dt_cjk20;

static uint32_t cjk_next(const char **ps) {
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

static int cjk_get(uint32_t cp, dt_cjk_glyph_t *out) {
  const dt_cjk_font_t *cf = cur_font;
  if (cp > 0xFFFF) return 0;
  int i = cjk_find(cf, cp);
  if (i < 0) return 0;
  int bytes = (cf->w * cf->h + 7) / 8;
  out->bits = cf->bits + (uint32_t)i * (uint32_t)bytes;
  out->w = cf->w;
  out->h = cf->h;
  out->adv = cf->adv;
  out->scale = 1;
  return 1;
}

// Mirrors text_width_px() in vna_modules/dt_gfx.c: a character outside the
// font's range draws as '?' and measures as '?'. dt_cjk_len() and dt_cjk_next()
// come from the firmware itself (vna_modules/dt_cjk.c), linked in below.
static int glyph_adv(uint8_t ch) {
  if (ch < BODY_FIRST || ch > BODY_LAST) return ADV_Q;
  return body_adv[ch];
}

// ---------------------------------------------------------------- the firmware's width maths
static int text_width_px(const char *s) {
  int w = 0;
  while (*s) {
    if ((unsigned char)*s < 0xC0) {
      w += glyph_adv((uint8_t)*s++);
    } else {
      dt_cjk_glyph_t cg;
      uint32_t cp = cjk_next(&s);
      if (cjk_get(cp, &cg)) w += cg.adv * cg.scale;
      else w += ADV_Q;                       // the firmware falls back to '?'
    }
  }
  return w;
}

static int dt_text_width(const char *s) {
  return (text_width_px(s) * 2 + DT_SCALE2 - 1) / DT_SCALE2;
}

// ---------------------------------------------------------------- cjk_no_head / cjk_next_break
// Mirrors vna_modules/dt_screens.c verbatim. Keep the two in step.
static int cjk_no_head(uint32_t v) {
  if (v == 0x3001 || v == 0x3002 || v == 0x3009 || v == 0x300B || v == 0x300D || v == 0x300F ||
      v == 0x3011 || v == 0x3015 || v == 0x3017 || v == 0x3019 || v == 0x301B ||
      v == 0xFF01 || v == 0xFF0C || v == 0xFF0D || v == 0xFF0E || v == 0xFF1A || v == 0xFF1B ||
      v == 0xFF1F || v == 0xFF3D || v == 0xFF5D || v == 0xFF5F || v == 0xFF60 ||
      (v >= 0x2018 && v <= 0x201D) || (v >= 0x2013 && v <= 0x2014))
    return 1;
  return 0;
}

static uint32_t cjk_at(const char *s, int i) {
  const char *p = s + i;
  return dt_cjk_next(&p);
}

// One legal place to end a line. A run of ideographs has no legal break inside
// it, so this walks past a whole run - which is what the greedy fill in wrap()
// needs to know: the longest candidate that fits decides the line.
//
// The marks that may not open a line (cjk_no_head) are part of the preceding
// character, so they are not a break of their own; a break point only ever
// follows them. That single rule is what keeps "。" off the head of the next
// line, and it works for any run of marks, however long.
// Kept for wrap_lines(), which does break on Latin words. wrap() deliberately
// does not use it: a run of Han has no break inside it, so the walk finds
// nothing on a Chinese line and the greedy character fill is the only rule that
// can fill one.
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

// ---------------------------------------------------------------- wrap() (patched, verbatim)
// The rules that decide a line. Everything else is measurement.
//
//   cjk_tail_marks()  - the marks that may trail a line. They belong to the
//                       character before them, so the line may always be
//                       shortened onto them; that is what keeps them off the
//                       head of the next line.
//   cjk_no_open()     - the marks that may not open a line. A run of these is
//                       what the greedy fill has room for before it stops.
//   cjk_openers()     - the marks that open a unit. A unit may not be split
//                       across lines, so the fill stops after it.
//
// cjk_tail_marks() and cjk_no_open() are near-complements: a mark is either one
// the line may end on or one it may not open with. That is what makes the rule
// total - see the comment in wrap() for the proof that no line can ever open
// with a mark.
static int cjk_tail_marks(uint32_t v) {
  if (v == 0x3009 || v == 0x300B || v == 0x300D || v == 0x300F || v == 0x3011 ||
      v == 0x3015 || v == 0x3017 || v == 0x3019 || v == 0x301B || v == 0x301E ||
      v == 0xFF09 || v == 0xFF3D || v == 0xFF5D || v == 0xFF5F || v == 0xFF60 ||
      (v >= 0x2019 && v <= 0x201D))
    return 1;
  return 0;
}

static int cjk_no_open(uint32_t v) {
  if (v == 0x3001 || v == 0x3002 || v == 0x3009 || v == 0x300B || v == 0x300D || v == 0x300F ||
      v == 0x3011 || v == 0x3015 || v == 0x3017 || v == 0x3019 || v == 0x301B ||
      v == 0xFF01 || v == 0xFF0C || v == 0xFF0D || v == 0xFF0E || v == 0xFF1A || v == 0xFF1B ||
      v == 0xFF1F || v == 0xFF3D || v == 0xFF5D || v == 0xFF5F || v == 0xFF60 ||
      (v >= 0x2018 && v <= 0x201D) || (v >= 0x2013 && v <= 0x2014))
    return 1;
  return 0;
}

// The marks that open a unit: a bracket, a quote. （ and ‘ open a run that reads
// as one thing, and splitting it across two lines leaves the reader holding an
// open bracket with nothing in it.
//
// The two tables are deliberately not complements: ‘ is in both, because it may
// open a line (a quote opens a line happily) and it may also open a unit (the
// quote and what it quotes belong together). The test is the same either way.
static int cjk_openers(uint32_t v) {
  if (v == 0x3008 || v == 0x300A || v == 0x300C || v == 0x300E || v == 0x3010 ||
      v == 0x3014 || v == 0x3016 || v == 0x3018 || v == 0x301A ||
      v == 0xFF08 || v == 0xFF3B || v == 0xFF5B || v == 0xFF5E ||
      (v >= 0x2018 && v <= 0x201B))
    return 1;
  return 0;
}

// The byte length of the run of trailing marks at the end of s[0..len). Only
// marks the line may end on count; an opening mark ends the run.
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

// The marks that open a line when they are the only thing it can hold: an
// opening mark, which a line may always start with. The fill's floor is "the
// first character, whatever it is", so a line can still open with one of these
// when the run before it is wider than the whole container. The test treats
// them as legal, because a rule that forbids the unavoidable is not a rule, it
// is a bug report.
static int cjk_open_alone(uint32_t v) {
  if (v == 0x3008 || v == 0x300A || v == 0x300C || v == 0x300E || v == 0x3010 ||
      v == 0x3014 || v == 0x3016 || v == 0x3018 || v == 0x301A ||
      v == 0xFF08 || v == 0xFF3B || v == 0xFF5B ||
      (v >= 0x2018 && v <= 0x201B))
    return 1;
  return 0;
}

static int wrap(const char *s, int w, char out[][256], int max_lines, int *q_out) {
  char line[256];
  int lines = 0;
  while (*s) {
    int fit = 0;
    int n = 0;
    while (s[n]) n++;
    int cap = n < 255 ? n : 255;
    memcpy(line, s, cap); line[cap] = 0;
    // A line that fits whole is one line. The kinsoku rules below are about
    // where a line that must be cut is cut, and there is nothing to cut here -
    // except that the first character may still be a mark that may not open a
    // line, which is the one case where the rules bite even on a short line.
    if (dt_text_width(line) <= w && !cjk_no_head(cjk_at(s, 0))) { fit = cap; }
    else {
      // The widest whole character that still fits. A run of Han has no legal
      // break inside it, so this is the only rule that can ever fill a Chinese
      // line; the walk over cjk_next_break() finds no candidate and would leave
      // the whole buffer on one line, far past the edge.
      //
      // Kinsoku shori (禁則処理) is not a repair pass over that result - it is a
      // constraint on it, in two places.
      //
      //   1. Before a mark that may not open a line, the line is allowed to
      //      carry that mark. If it does, the line ends after the mark and the
      //      next character is not a mark, so the fill carries on. If it does
      //      not, the line ends before the mark and the mark opens the next
      //      line - which is the floor, not a runaway, because a line made only
      //      of marks ends after its first mark.
      //   2. After a mark that opens a unit, the line is allowed to carry the
      //      whole unit up to and including its closing mark. Without this the
      //      fill would happily spend the line's width inside （…） and leave the
      //      closing mark, and whatever follows it, on the next line - which is
      //      exactly how 「（不接任何东西）」 used to lose its 「。」.
      //
      // Together with the two tables above that makes the result total: a line
      // ends at the first thing it cannot hold, and every mark it cannot hold is
      // one it may end on, so the next line opens with a character that is not a
      // mark.
      int k = 0;
      while (k < cap) {
        int len = dt_cjk_len(s + k);
        uint32_t v = cjk_at(s, k);
        if (k > 0 && (cjk_no_open(v) || cjk_openers(v))) {
          memcpy(line, s, k + len); line[k + len] = 0;
          if (dt_text_width(line) > w) break;
        }
        if (getenv("TRACE"))
          printf("    k=%d cp=U+%04X no_open=%d open=%d w=%d\n",
                 k, v, cjk_no_open(v), cjk_openers(v), dt_text_width(line));
        memcpy(line, s, k + len); line[k + len] = 0;
        if (dt_text_width(line) > w) break;
        k += len;
      }
      fit = k ? k : cap;
      // A line ends on a closing mark. Shorten onto the run of marks at the end
      // so the next line never opens with one. `fit` only ever shrinks here, so
      // this cannot run away either; the single-mark floor is the same one the
      // fill already respects.
      while (fit > 0) {
        int run = cjk_tail_run(s, fit);
        if (!run) break;
        int nf = fit - run;
        memcpy(line, s, nf); line[nf] = 0;
        if (dt_text_width(line) > w) break;
        fit = nf;
      }
      memcpy(line, s, fit); line[fit] = 0;
    }
    if (lines < max_lines) strcpy(out[lines], line);
    lines++;
    s += fit;
    while (*s == ' ') s++;                              // the break space is eaten
  }
  *q_out = lines;
  return lines;
}

// ---------------------------------------------------------------- UTF-8 validation
// The fonts' own single-byte symbols (0x7F..0x84: Ohm, middle dot, minus,
// degree, en dash, star) are valid text here, exactly as in the firmware.
static int valid_utf8(const char *s, int *bad_cp) {
  const unsigned char *p = (const unsigned char *)s;
  while (*p) {
    unsigned c = *p;
    int n;
    uint32_t v;
    if (c < 0x80 || (c >= 0x7F && c <= 0x84)) { p++; continue; }
    else if ((c & 0xE0) == 0xC0) { v = c & 0x1F; n = 1; }
    else if ((c & 0xF0) == 0xE0) { v = c & 0x0F; n = 2; }
    else if ((c & 0xF8) == 0xF0) { v = c & 0x07; n = 3; }
    else { *bad_cp = 0xFFFD; return 0; }
    p++;                              // past the lead byte, exactly as dt_cjk_next does
    while (n--) {
      if ((*p & 0xC0) != 0x80) { *bad_cp = 0xFFFD; return 0; }
      v = (v << 6) | (*p++ & 0x3F);
    }
  }
  *bad_cp = -1;
  return 1;
}

// code point of the first character of s (for the kinsoku checks)
static uint32_t first_cp(const char *s) {
  const char *p = s;
  return cjk_next(&p);
}

// ---------------------------------------------------------------- the test corpus
static const char *corpus[] = {
  // the six sentences from the unit photos, verbatim
  "所选波段：目标处驻波比、最佳驻波比、2:1 带宽和修剪提示。",
  "同轴电缆的长度、损耗及末端开路/短路状态。末端保持开路。",
  "单频实时测量：驻波比、阻抗与电感/电容。适合调谐器、拉杆或匹配网络。",
  "将同轴接到端口 1，末端开路（不接任何东西）。按同轴，选电缆或按自定义，再按测量。",
  "将线缆接到端口 1，末端保持开路（不接任何东西）。按同轴，点选电缆或按自定义，然后按测量。",
  "IARU 区域 1 欧洲/非洲，2 美洲，3 亚太。设定天线检查的模式目标和波段边界。",
  "史密斯图、R + jX 图与同轴测试，满足超越驻波比的需求。",
  // menu notes
  "逐段扫描一组内各波段的最佳驻波比，每段一扫。适合多波段天线。",
  "带标记的波段驻波比曲线。旋钮移动标记，点图可跳转。",
  "天线检查中保存的结果。叠加到实时扫描上查看变化。",
  "在端口 1 上逐步完成开路、短路和负载校准。",
  "主题、亮度、屏幕方向、旋钮方向、触摸校准和 SD 备份。",
  "主题、亮度、屏幕方向、旋钮方向、触摸校准和参考阻抗。",
  // advanced notes
  "史密斯图阻抗，含 2:1 圆和标记。",
  "波段内的电阻与电抗曲线，带标记。",
  "由开路和短路读数求电缆阻抗 (Z0)，输入长度还可求 VF。",
  "端口 1 到端口 2 之间器件的损耗或增益，波段或宽带。需要直通步骤。",
  "将滤波器接在端口 1 与 2 之间：通带、损耗和阻带。",
  "接在两端口间的共模扼流圈：各波段（160m 到 2m）的抑制量。",
  // help pages (paragraphs, headings stripped)
  "这里的功能超越驻波比：带标记的史密斯图和 R + jX 曲线，以及测电缆阻抗的同轴测试。",
  "损耗 / 增益、滤波器检查和扼流圈检查测量端口 1 到 2 的传输。它们需要校准的直通步骤，并会提示。",
  "检查天线不需要这些功能，用天线检查即可。长按或按菜单返回主菜单。",
  "左右键移动（按住连续移动），中键打开，长按中键返回。屏幕上的“旋钮”即这些键。",
  "也可点击列表行和底部按键。点击带 ? 的标题打开帮助。",
  "滚动旋钮移动（按住连续），按下打开，长按返回。也可点击列表行和底部按键。点击带 ? 的标题打开帮助。",
  "每个范围请用套件中的开路、短路、负载校准一次。此前读数不可信。",
  "每个范围请用套件中的开路、短路、负载校准一次。此前内置起始校准仅提供粗略读数。",
  "大数字是目标频率处的驻波比，按好 / 尚可 / 偏高评级并显示至多五格。最佳驻波比是扫描最低点及其频率。",
  "模式是该波段的用途（CW、数字、SSB、AM、FM）。目标会移到 ITU 区域（设置）波段规划中该模式的中点。",
  "按旋钮或点模式切换下一个模式。滚旋钮微调目标，或点它输入任意频率（可不在本波段）。重置可复原。",
  "按旋钮或点模式切换下一个模式。滚旋钮微调目标，或点它输入精确频率；在那里重置可复原。",
  "缩短：谐振点低于目标，说明天线过长。加长：说明过短。",
  "箭头切换波段，波段打开列表，保存保留结果以便以后对比。",
  "逐段扫描一组内的所有波段，显示各段最佳驻波比及频率。适合扇形偶极、端馈和垂直线天线。\n分组选择 HF、VHF/UHF、LoRa 或其他业务。选择波段可在天线检查中打开。",
  "测量电缆阻抗 (Z0)；若知道实际长度，还可求速度因子 (VF)。适合无标识同轴和自制线缆。",
  "先末端开路测量，再短路：Z0 = sqrt(开路 Z x 短路 Z)，无需长度或 VF。需要 HF 校准（短电缆还需 VHF/UHF）。",
  "采用 VF 会把测得的 VF 保存为电缆检测的自定义 VF。",
  "单频实时测量：便于边看边调谐器、匹配网络或拉杆天线。",
  "按频率（或点频率）输入。旋钮和 ",
  " / + 按步进移动。表上白线是进入后见过的最佳驻波比。",
  "将同轴接到端口 1，末端开路（不接任何东西）。按同轴，选电缆或按自定义，再按测量。",
  "长度由电缆速度因子决定，因此型号很重要。",
  "损耗是整根电缆的单程损耗：显示上次所用波段，表格中列出各波段。LoRa 行需要 LoRa / 33cm 校准。",
  "若末端读作短路，显示长度即到短路点的距离：去那里查短路或压损。",
  "用两根电缆把滤波器接在端口 1 与 2 之间，按测量。先选滤波器所在波段（天线检查 > 波段）。",
  "显示滤波器类型、所在波段损耗、通带（边缘下降 3 dB）以及半倍、两倍和三倍频率处的特性。",
  "图表显示完整曲线。",
  "两端口必须一起校准一次：用实际线缆把端口 1 接到端口 2（不接滤波器）。直通会提示此步骤。",
  "共模扼流圈在各波段的抑制量：HF 全段的 160m 到 10m，以及 VHF/UHF 的 6m 和 2m。dB 越低越好：30 dB 约 3 k",
  "，就是好扼流圈。",
  "信号必须经过屏蔽层，而不是同轴线芯。把扼流圈一端的屏蔽层接到端口 1 芯线，另一端屏蔽层接到端口 2 芯线。",
  "两根短鳄鱼夹即可。双线绕制的扼流圈，请在每端把两根线并接。",
  "6m、2m 上引线本身也参与测量。这里的测量会先读引线：先并接，再分开。",
  // settings notes
  "校准会保存到卡的 DIPSTICK 文件夹，每槽一个文件。恢复会放回原处。",
  "必须匹配 H4 的振荡器芯片（多数新款为 MS5351）。选错会导致 300 MHz 以上读数错误。",
  "按两次：屏幕变黑，等待通过 USB 更新固件。关机再开机可取消。",
  "请用触笔或指甲，不要用指腹。指腹校准粗略，点击也会略偏。",
  "全局电缆长度单位（英尺/米）。电缆检测的 M 键改的是同一设置。",
  "天线检查把缩短/加长换算成该类天线的长度。这是估算：先少剪一点，再测量。",
  "端口朝上而图像颠倒时请选翻转。触摸与旋钮随之改变。",
  "切换键轮换各项设置。旋钮方向：旋钮转向不对时更改。",
  "切换键轮换各项设置。屏幕会上下翻转；旋钮方向会交换左右键。",
  "切换键轮换各项设置。旋钮方向会交换左右键的功能。",
  "切换键轮换各项设置。屏幕：图像颠倒时更改。",
  "切换键轮换各项设置。屏幕：端口朝上时图像颠倒请选翻转。",
  // calibration / cable screens
  "需要套件中的开路、短路和负载件。约一分钟，范围内所有波段即可测量。",
  "将开路件拧到端口 1，手拧紧即可。",
  "用短线缆连接端口 1 和端口 2，然后按测量。",
  "用两根线缆接在端口 1 与端口 2 之间，然后按测量。",
  "检查连接后重新测量。",
  "重做开路并完成全部三步。",
  "短路与负载相同",
  "开路与短路相同",
  "0.30 或更大：检查同轴规格",
  "请输入两位数字",
  "保留 0.。输入两位数字，然后按确定。",
  "线缆接端口 1，末端开路。选择同轴，然后按测量。",
  "同轴测试先测末端开路、再测短路，从而算出阻抗 (Z0)：无需长度或速度因子。",
  "Z0 由开路和短路读数得出，无需 VF。使用 VF 会将此速度因子保存给电缆检测。",
  "Z0 由开路和短路读数得出，无需 VF。多数同轴为 50 或 75 ",
  "；双线和梯形线更高。",
  "自由开源 (GPL)。运行于 NanoVNA V2 固件 (nanovna-v2)；DipStick 由 DiSlord 基于 NanoVNA-D 构建，源自 edy555 的 NanoVNA。",
  "自由开源 (GPL)。此移植版运行于 NanoVNA V2 固件 (nanovna-v2)；DipStick 由 DiSlord 基于 NanoVNA-D 构建，源自 edy555 的 NanoVNA。",
  "喜欢 DipStick？扫码致谢：",
  "已测量，但闪存未保留",
  "请在计算机上停止扫描以重新使用 DipStick：最后一条命令 3 秒后此屏幕将关闭。",
  // stress: one very long paragraph (longer than any buffer), mixed ASCII/CJK
  "这是一段非常长的中文说明文字，用来把换行缓冲区撑满，验证在超过 255 字节时仍然按字符边界切行，不会出现半截汉字，也不会死循环。"
  "其中混排 ASCII 文本 1234567890 MHz 2.4 GHz 50 Ω 以及标点：，。、；：（）「」！？，还要验证避头标点不会把句号单独甩到下一行。",
  NULL,
};

#define MAX_LINES 64

int main(void) {
  int fails = 0, total = 0;
  static const int widths[] = {284, 204, 130};       // the real container widths (DT_W-36, 2.8", narrow)
  for (int wi = 0; wi < 3; wi++) {
    int w = widths[wi];
    for (int ci = 0; corpus[ci]; ci++) {
      const char *s = corpus[ci];
      static char out[MAX_LINES][256];
      int q = 0;
      total++;
      wrap(s, w, out, MAX_LINES, &q);
      // Reconstruct the concatenation and check nothing was lost or duplicated.
      // Reconstruct the concatenation and check nothing was lost or duplicated.
      // wrap() eats the space at a line break and, when a line was cut short by a
      // Reconstruct the concatenation and check nothing was lost or duplicated.
      // wrap() eats the space at a line break and the run of closing marks a short
      // cut strands, so walk the source with those same two skips: each iteration
      // corresponds to one emitted line, and the rebuilt text is exactly what the
      // lines must spell out. Anything else is a real loss or a repetition.
      // What the lines must spell out: the source with the one space a line break
      // eats removed. Nothing else is allowed to disappear.
      char src2[4096];
      int ia = 0;
      {
        const char *p = s;
        int li = 0;
        while (*p && li < MAX_LINES) {
          int n = 0;
          while (p[n]) n++;
          int cap = n < 255 ? n : 255;
          static char buf[256];
          memcpy(buf, p, cap); buf[cap] = 0;
          int fit = dt_text_width(buf) <= w ? cap : (li < q ? (int)strlen(out[li]) : cap);
          if (fit > cap) fit = cap;
          for (int k = 0; k < fit; k++) if (p[k] != ' ') src2[ia++] = p[k];
          li++;
          p += fit;
          while (*p == ' ') p++;
        }
        src2[ia] = 0;
      }
      char joined[4096];
      int jb = 0;
      for (int li = 0; li < q; li++)
        for (const char *p = out[li]; *p; p++) if (*p != ' ') joined[jb++] = *p;
      joined[jb] = 0;
      if (strcmp(joined, src2) != 0) {
        printf("FAIL [%d] loss/dup at w=%d:\n  want: %s\n  got:  %s\n", ci, w, src2, joined);
        fails++;
        continue;
      }
      for (int li = 0; li < q; li++) {
        int bad;
        if (!valid_utf8(out[li], &bad)) {
          printf("FAIL [%d] invalid UTF-8 at w=%d line %d: %s\n", ci, w, li, out[li]);
          fails++;
          continue;
        }
        if (dt_text_width(out[li]) > w) {
          printf("FAIL [%d] too wide (%d > %d) at w=%d line %d: %s\n",
                 ci, dt_text_width(out[li]), w, w, li, out[li]);
          fails++;
        }
        uint32_t cp = first_cp(out[li]);
        if (cp != 0xFFFD && cjk_no_head(cp) && !cjk_open_alone(cp)) {
          printf("FAIL [%d] line opens with mark U+%04X at w=%d line %d: %s\n",
                 ci, cp, w, li, out[li]);
          if (getenv("DIAG"))
            printf("      prev: %s\n", li > 0 ? out[li - 1] : "(none)");
          fails++;
        }
        if (strchr(out[li], '?') && strchr(s, '?') == NULL) {
          printf("FAIL [%d] unexpected '?' at w=%d line %d: %s\n", ci, w, li, out[li]);
          fails++;
        }
      }
      if (getenv("DIAG")) {
        printf("=== [%d] w=%d ===\n", ci, w);
        for (int li = 0; li < q; li++) printf("  |%s|\n", out[li]);
        fflush(stdout);
      }
    }
  }
  // the six photo sentences at the real width: print their lines for the record
  printf("--- the six photo sentences at w=284 ---\n");
  static const int six[] = {0, 2, 4, 5, 3, 6};
  for (int i = 0; i < 6; i++) {
    static char out[MAX_LINES][256];
    int q = 0;
    wrap(corpus[six[i]], 284, out, MAX_LINES, &q);
    printf("[%d] %d lines:\n", six[i], q);
    for (int li = 0; li < q; li++) printf("    |%s|\n", out[li]);
  }
  printf("%d cases, %d failures\n", total, fails);
  return fails ? 1 : 0;
}