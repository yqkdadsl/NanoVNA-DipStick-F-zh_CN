#!/usr/bin/env python3
"""Missing-character gate for the original NanoVNA-F (DT_F1) build.

Preprocesses every translation unit of the dipstick target with the exact
DS_DEFS from NANOVNA_F/Makefile and checks the CJK characters each font
actually needs:

  - dt_cjk20 (the body font) must hold every non-ASCII character that reaches
    any draw call, minus the four single-byte symbols (0x80..0x83) the Latin
    fonts draw themselves.
  - dt_cjk40 (the native 36x34 title/huge font) must hold every CJK character
    inside a dt_text(...) call that passes &dt_font_title or &dt_font_huge.

A character is "needed" only when it survives the preprocessor: comments and
dropped #if branches never reach the firmware, so they cannot produce a "?".

Run from anywhere:  python3 tools/check_chars.py
Exits non-zero and prints the offending code points when anything is missing.
"""
import os
import re
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)

# exactly the dipstick target's flags (NANOVNA_F/Makefile)
DEFS = "-DDT_V2 -DDT_FV2 -DDT_SCALE2=3 -DDT_FV2_REVC -DDT_F1 -DDT_CJK -DDT_CJK40"
INC = "-I. -INANOVNA_F -INANOVNA_F_V2 -Ivna_modules"
CC = "arm-none-eabi-gcc"

# every TU the dipstick target compiles (DS_SRCS), plus dt_ui.c and
# dt_analyzer.c which are #included by those TUs - preprocessing them
# standalone with the same flags catches their strings too.
SRCS = [
    "NANOVNA_F_V2/dipstick.c", "NANOVNA_F_V2/hw.c", "NANOVNA_F/rf_f1.c",
    "NANOVNA_F/si5351_f.c", "NANOVNA_F/aic3204_f.c", "NANOVNA_F_V2/startup.c",
    "NANOVNA_F_V2/dt_fonts_x15.c", "vna_modules/dt_screens.c",
    "vna_modules/dt_gfx.c", "vna_modules/dt_cjk.c",
    "vna_modules/dt_ui.c", "vna_modules/dt_analyzer.c",
]

SYM_BYTES = {chr(c) for c in range(0x80, 0x84)}   # the fonts' own single-byte symbols

STR_RE = re.compile(r'"((?:[^"\\]|\\.)*)"')
# a dt_text(...) call that draws with the title or huge font
DTEXT_RE = re.compile(r'dt_text\s*\(\s*[^,]+,\s*[^,]+,\s*&\s*(?:dt_font_title|dt_font_huge)\s*,')
# the start of a function definition at column 0 (preprocessed output keeps it)
FUNC_RE = re.compile(r'^[A-Za-z_][A-Za-z0-9_ \t\*&]*\([^;]*?\)\s*\{', re.M)
# literals fed into cat()/strcpy()/dt_cat()/dt_strdup() in the same function
CATSTR_RE = re.compile(
    r'(?:cat\s*\(\s*\w+\s*,\s*"((?:[^"\\]|\\.)*)"'
    r'|strcpy\s*\(\s*\w+\s*,\s*"((?:[^"\\]|\\.)*)"'
    r'|dt_cat\s*\(\s*\w+\s*,\s*"((?:[^"\\]|\\.)*)"'
    r'|dt_strdup\s*\(\s*"((?:[^"\\]|\\.)*)"'
    r'|M\.\w+\s*=\s*"((?:[^"\\]|\\.)*)"'
    r'|\.\w+\s*=\s*"((?:[^"\\]|\\.)*)")')


def unescape(s):
    out, i = [], 0
    while i < len(s):
        c = s[i]
        if c == "\\" and i + 1 < len(s):
            n = s[i + 1]
            if n in "01234567":
                j, oct_ = i + 1, ""
                while j < len(s) and s[j] in "01234567" and len(oct_) < 3:
                    oct_ += s[j]
                    j += 1
                out.append(chr(int(oct_, 8)))
                i = j
                continue
            if n == "x":
                j, hx = i + 2, ""
                while j < len(s) and s[j] in "0123456789abcdefABCDEF":
                    hx += s[j]
                    j += 1
                out.append(chr(int(hx, 16)))
                i = j
                continue
            out.append({"n": "\n", "t": "\t", "r": "\r", "\\": "\\",
                        '"': '"', "'": "'", "0": "\0"}.get(n, n))
            i += 2
        else:
            out.append(c)
            i += 1
    return "".join(out)


def preprocess(src):
    r = subprocess.run([CC, "-E"] + DEFS.split() + INC.split() + [src],
                       capture_output=True, text=True, cwd=ROOT)
    if r.returncode != 0:
        sys.exit("check_chars: %s failed to preprocess:\n%s" % (src, r.stderr[-400:]))
    return r.stdout


def font_chars(path, arrname):
    src = open(path, encoding="utf-8").read()
    m = re.search(arrname + r"\[\d+\]\s*=\s*\{([^}]*)\}", src, re.S)
    return {chr(int(x, 16)) for x in re.findall(r"0x([0-9a-fA-F]+)", m.group(1))}


def string_literals(text):
    """Every string literal in the text, unescaped, with its position."""
    for m in STR_RE.finditer(text):
        yield m.start(), unescape(m.group(1))


def match_paren(text, open_pos, closing=")"):
    """Position just past the closing char that closes the opening char at open_pos."""
    opening = "(" if closing == ")" else "{"
    depth, k = 1, open_pos + 1
    while k < len(text) and depth:
        ch = text[k]
        if ch == '"':
            k += 1
            while k < len(text) and text[k] != '"':
                k += 2 if text[k] == "\\" else 1
        elif ch == opening:
            depth += 1
        elif ch == closing:
            depth -= 1
        k += 1
    return k


def function_bounds(out):
    """[(start, end)] of every function definition in the preprocessed text."""
    bounds = []
    for m in FUNC_RE.finditer(out):
        end = match_paren(out, m.end() - 1, closing="}")   # m.end()-1 is the "{"
        if end != -1:
            bounds.append((m.start(), end))
    return bounds


def var_strings_in(out, start, end):
    """The literals a title/huge draw actually renders: string literals that
    sit inside a title/huge dt_text(...) call, or are joined into the buffer
    it draws by a cat()/strcpy()/dt_cat() call on the same line or the line
    directly above it (the "cat(b, \\"lit\\"); dt_text(..., dt_strdup(b))"
    pattern). A variable whose content comes from an array (cal_part[]) is not
    followed - the gate guards literals only, and the arrays are checked by
    eye."""
    body = out[start:end]
    strings = {}
    # literals inside a title/huge call
    for m in DTEXT_RE.finditer(body):
        j = body.find("(", m.start())
        k = match_paren(body, j)
        for sm in STR_RE.finditer(body, j, k):
            strings.setdefault(sm.start(), unescape(sm.group(1)))
        # cat(b, "lit") / strcpy(b, "lit") / dt_cat(b, "lit") within a few lines
        # of this call: the buffer is usually built right above the draw, and
        # the draw itself may span several lines (the preprocessor's "# N"
        # markers break single-line matching). Fixed line window, not a byte
        # window: match_paren can stop early on a ternary's ">" inside the
        # call, and a byte window would then reach into the body text below.
        lo_line = body.count("\n", 0, m.start()) - 8
        hi_line = body.count("\n", 0, k) + 4
        line_starts = [0] + [m2.end() for m2 in re.finditer("\n", body)]
        win_start = line_starts[max(0, lo_line)] if lo_line >= 0 else 0
        win_end = line_starts[hi_line] if hi_line < len(line_starts) else len(body)
        region = body[win_start:win_end]
        for cm in CATSTR_RE.finditer(region):
            for g in cm.groups():
                if g:
                    strings.setdefault((m.start(), cm.start()), unescape(g))
    return strings


def main():
    f20 = font_chars("NANOVNA_F_V2/dt_fonts_cjk20.c", "dt_cjk20_cp")
    f40 = font_chars("NANOVNA_F_V2/dt_fonts_cjk40.c", "dt_cjk40_cp")

    need20 = {}        # char -> (file, snippet)
    need40 = {}        # char -> (file, snippet)
    for src in SRCS:
        out = preprocess(src)
        bounds = function_bounds(out)
        # per-function big-font strings
        big_strings = []
        for start, end in bounds:
            big_strings.extend(var_strings_in(out, start, end).values())
        # every literal anywhere in the file (body-font check)
        for pos, s in string_literals(out):
            cjk = {c for c in s if ord(c) > 0x7F and c not in SYM_BYTES}
            if not cjk:
                continue
            snippet = s.strip().replace("\n", "\\n")[:90]
            for ch in cjk:
                if ch not in need20:
                    need20[ch] = (src, snippet)
        for s in big_strings:
            cjk = {c for c in s if ord(c) > 0x7F and c not in SYM_BYTES}
            for ch in cjk:
                if ch not in need40:
                    need40[ch] = (src, s.strip().replace("\n", "\\n")[:90])

    miss20 = sorted(need20.keys() - f20)
    miss40 = sorted(need40.keys() - f40)
    ok = True
    if miss20:
        ok = False
        print("check_chars: %d character(s) live but missing from dt_cjk20:" % len(miss20))
        for ch in miss20:
            f, s = need20[ch]
            print("  U+%04X %r  in %s\n      %s" % (ord(ch), ch, f, s))
    if miss40:
        ok = False
        print("check_chars: %d character(s) drawn at title/huge size but missing from dt_cjk40:" % len(miss40))
        for ch in miss40:
            f, s = need40[ch]
            print("  U+%04X %r  in %s\n      %s" % (ord(ch), ch, f, s))
    if ok:
        print("check_chars: OK (%d chars in dt_cjk20, %d in dt_cjk40; "
              "%d body / %d big characters needed, all covered)"
              % (len(f20), len(f40), len(need20), len(need40)))
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())