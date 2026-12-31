#!/usr/bin/env python3
"""r4: the help page keeps 18 px lines on every panel but the 2.8".

r3 raised the help line height from 18 to 20 for all three panels, which the
2.8" (DT_SMALL, paged) needed and its tests ask for. On the 4" panels the taller
line is what pushed Antenna Check's help past the keys: the page needs 448 px of
text, the 2.8" budget stops at 424 and the 4" keys start at 444, so the last
paragraph ran under them and the simulator failed "help page for CHECK: all of it
shows". The line height now follows the panel, exactly as wrap()'s font choice
already does (DT_SMALL ? dt_font_small : dt_font_body).

Idempotent: every replacement is skipped when the new text is already there.
"""
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PATH = os.path.join(ROOT, 'vna_modules', 'dt_screens.c')

# (old, new, label)
SUBS = [
    # (The definition itself is inserted at ANCHOR above: an earlier version kept
    # it here as a SUBS entry, which added a second copy on every run.)

    # The note under a screen: measured and drawn with the same height.
    ('  if (m->note && y + 20 + 20 * wrap_lines(DT_W - 36, &dt_font_body, m->note) <= DT_KEYS_Y - 4) {',
     '  if (m->note && y + HELP_LINE + HELP_LINE * wrap_lines(DT_W - 36, &dt_font_body, m->note) <= DT_KEYS_Y - 4) {',
     'note measure'),
    ('    wrap(18, ny + 8, DT_W - 36, &dt_font_body, T->para, m->note, 20);',
     '    wrap(18, ny + 8, DT_W - 36, &dt_font_body, T->para, m->note, HELP_LINE);',
     'note draw'),

    # help_next(): the height a paragraph takes, for the 2.8" paging.
    ('  return help_para[0] == \'#\' ? 22 : wrap_lines(DT_W - 36, &dt_font_body, help_para) * 20 + 10;',
     '  return help_para[0] == \'#\' ? 22 : wrap_lines(DT_W - 36, &dt_font_body, help_para) * HELP_LINE + 10;',
     'help_next'),

    # help_walk(): the draw on the 2.8".
    ('      else wrap(18, y, DT_W - 36, &dt_font_body, T->para, dt_strdup(help_para), 20);',
     '      else wrap(18, y, DT_W - 36, &dt_font_body, T->para, dt_strdup(help_para), HELP_LINE);',
     'help_walk draw'),

    # build_help(): the draw on every other panel.
    ('    else y += wrap(18, y, DT_W - 36, &dt_font_body, T->para, dt_strdup(para), 20) + 10;',
     '    else y += wrap(18, y, DT_W - 36, &dt_font_body, T->para, dt_strdup(para), HELP_LINE) + 10;',
     'build_help draw'),
]


COMMENT = ('// The help line height. The 2.8" packs its help into pages and needs the taller\n'
           '// line; the 4" panels keep upstream\'s 18, which is what fits Antenna Check\'s\n'
           '// page above the keys (it needs 448 px of text against a 444 px key row).\n')
DEFINE = '#define HELP_LINE (DT_SMALL ? 20 : 18)\n'
# build_list() (line ~708) measures a note with it, so the definition has to sit
# above that: right after wrap_lines(), which is the last thing before the lists.
ANCHOR = ('//------------------------------------------------------------------------------\n'
          '// Main menu and other lists\n'
          '//------------------------------------------------------------------------------\n')


def main():
    src = open(PATH, encoding='utf-8').read()
    # Drop every copy of the block first: a re-run must not add another one.
    src = re.sub('(' + re.escape(COMMENT) + r')+', '', src)
    src = src.replace(DEFINE, '')
    if ANCHOR not in src:
        sys.exit('r4_help: the "Main menu and other lists" banner is not in %s' % PATH)
    src = src.replace(ANCHOR, COMMENT + DEFINE + '\n' + ANCHOR, 1)
    changed = 0
    for old, new, label in SUBS:
        if old in src:
            src = src.replace(old, new, 1)
            changed += 1
        elif new not in src:
            sys.exit('r4_help: %s: neither the old nor the new text is in %s'
                     % (label, PATH))
    open(PATH, 'w', encoding='utf-8', newline='\n').write(src)
    print('r4_help: %d of %d replacements applied to %s' % (changed, len(SUBS), PATH))


if __name__ == '__main__':
    main()