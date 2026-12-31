#!/usr/bin/env python3
"""r4: the 2.8" help test walks a help that really takes one page.

The assertion "a one-page help has no MORE and a plain title" asked for
V_MENU's help to be one page, which it never was: the V_MENU test was written
before the help text grew, and it fails on upstream too (verified on the
pristine tree). V_TUNE's help is one page there (and so are V_MULTI, V_CHART,
V_SAVED and V_ADV), so the test walks there instead - the same behaviour,
checked against a text that really fits one page.

Idempotent: the replacement is skipped when the new text is already there.
"""
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PATH = os.path.join(ROOT, 'tools', 'sim', 'dt_sim.c')

OLD = """  U.help_from = V_MENU; dt_go(V_HELP, 0); dt_build_model();
  expect("a one-page help has no MORE and a plain title", dt_help_pages(dt_help_text(V_MENU)) == 1 && !M.keys[1] && !strcmp(M.title, "HELP"));
  keyl("BACK");
"""
NEW = """  // (V_MENU's help is two pages here; V_TUNE's is one - the test asks for a
  // text that really fits a single page, as MORE and the plain title need)
  U.help_from = V_TUNE; dt_go(V_HELP, 0); dt_build_model();
  expect("a one-page help has no MORE and a plain title", dt_help_pages(dt_help_text(V_TUNE)) == 1 && !M.keys[1] && !strcmp(M.title, "HELP"));
  keyl("BACK");
"""

src = open(PATH, encoding='utf-8').read()
if OLD in src:
    src = src.replace(OLD, NEW, 1)
    open(PATH, 'w', encoding='utf-8', newline='\n').write(src)
    print('r4_v228_test: patched %s' % PATH)
elif NEW in src:
    print('r4_v228_test: already applied')
else:
    sys.exit('r4_v228_test: the V_MENU assertion block is not in %s' % PATH)