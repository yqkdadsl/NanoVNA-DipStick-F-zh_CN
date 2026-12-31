#!/usr/bin/env python3
"""Emit translation-glossary.md from the CN(en, zh) pairs actually in the tree.

The glossary is generated, not hand written, so it cannot drift from the code:
every pair below is a literal that ships in the firmware.
"""
import collections
import os
import re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
D = ROOT
FILES = ['vna_modules/dt_ui.c', 'vna_modules/dt_screens.c', 'NANOVNA_F_V2/dipstick.c']
LIT = r'"(?:\\.|[^"\\\n])*"'
CN_RE = re.compile(r'CN\(\s*(' + LIT + r')\s*,\s*(' + LIT + r')\s*\)')

# terms worth pinning down: the English side, and why it is translated that way
NOTES = {
    'SWR': '驻波比 — 缩写保留，不译',
    'S11': 'S11 — 保留',
    'S21': 'S21 — 保留',
    'dB': 'dB — 保留',
    'MHz': 'MHz — 保留',
    'GHz': 'GHz — 保留',
    'kHz': 'kHz — 保留',
    'Hz': 'Hz — 保留',
    'OPEN': '开路 — 校准件名，译「开路」',
    'SHORT': '短路 — 校准件名，译「短路」',
    'LOAD': '负载 — 校准件名，译「负载」',
    'THRU': '直通 — 校准步骤名，译「直通」',
    'USB': 'USB — 保留',
    'DFU': 'DFU — 保留',
    'COM': 'COM — 保留',
    'LCD': 'LCD — 保留',
    'LED': 'LED — 保留',
    'STARTER': '起始校准 — 固件内置的粗略校准，译「起始校准」',
    'CAL': '校准 — 缩写展开',
    'ANTENNA CHECK': '天线检查 — 主菜单项',
    'CABLE CHECK': '电缆检查 — 主菜单项',
    'TUNE': '调谐 — 主菜单项',
    'SWR CHART': '驻波比图表 — 主菜单项',
    'SAVED': '已存结果 — 主菜单项',
    'CALIBRATE': '校准 — 主菜单项',
    'ADVANCED': '高级 — 主菜单项',
    'SETTINGS': '设置 — 主菜单项',
    'BACK': '返回 — 软键',
    'MEASURE': '测量 — 软键',
    'NEXT': '下一步 — 软键',
    'CLEAR': '清除 — 软键',
    'USE': '使用此范围 — 软键',
    'NIGHT': '夜间 — 主题名',
    'DAY': '日间 — 主题名',
    'PHOSPHOR': '荧光屏 — 主题名',
    'CB SAFE': 'CB 安全 — 主题名',
    'SMITH': '史密斯图 — 图表名',
    'PORT': '端口 — 射频口',
    'CAL OK': '校准有效 — 状态栏',
    'NO CAL': '未校准 — 状态栏',
}


def unesc(s):
    s = s[1:-1]
    out = []
    i = 0
    while i < len(s):
        c = s[i]
        if c == '\\':
            n = s[i + 1]
            if n == 'n':
                out.append('\n'); i += 2; continue
            if n == 't':
                out.append('\t'); i += 2; continue
            if n == 'r':
                out.append('\r'); i += 2; continue
            if n == 'x':
                out.append(chr(int(s[i + 2:i + 4], 16))); i += 4; continue
            if n.isdigit():
                out.append(chr(int(s[i + 1:i + 4], 8))); i += 4; continue
            out.append(n); i += 2; continue
        out.append(c); i += 1
    return ''.join(out)


def main():
    pairs = []
    seen = set()
    for rel in FILES:
        t = open(os.path.join(D, rel), encoding='utf-8').read()
        for m in CN_RE.finditer(t):
            en, zh = unesc(m.group(1)), unesc(m.group(2))
            if (en, zh) in seen:
                continue
            seen.add((en, zh))
            pairs.append((rel, en, zh))

    # consistency check: one English string must always map to one Chinese string
    by_en = collections.defaultdict(set)
    for _, en, zh in pairs:
        by_en[en].add(zh)
    clash = {k: v for k, v in by_en.items() if len(v) > 1}

    # terminology consistency: a Chinese string must not be used for two English ones
    by_zh = collections.defaultdict(set)
    for _, en, zh in pairs:
        by_zh[zh].add(en)
    multi = {k: v for k, v in by_zh.items() if len(v) > 1 and any(ord(c) >= 0x80 for c in k)}

    zh_pairs = [(e, z) for _, e, z in pairs if any(ord(c) >= 0x80 for c in z)]

    out = []
    out.append('# translation-glossary.md — NanoVNA-F DipStick 简体中文\n')
    out.append('由 `tools/glossary.py` 从固件源码里的 `CN(en, zh)` 对照对直接生成，')
    out.append('因此术语表与代码不会脱节。源文件：%s。\n' % '、'.join(FILES))
    out.append('## 翻译原则\n')
    out.append('- **简洁精炼**：屏幕宽度有限，能省的字都省，靠上下文补全。')
    out.append('- **专业准确**：业余无线电与矢量网分术语按国内习惯用法。')
    out.append('- **保留缩写**：SWR、S11、S21、dB、Hz、kHz、MHz、GHz、Ω、OPEN、SHORT、')
    out.append('  LOAD、THRU、USB、DFU、COM、LCD、LED、`[<]` 等一律不译或只译中文部分。')
    out.append('- **同一概念同一译名**：全固件一致（见下方一致性检查）。')
    out.append('- **型号/线缆名不译**：RG-58、LMR-400、NanoVNA-F、DT-1.17、V0.2 等原样保留。')
    out.append('- **中文标点**：全角「，」「：」「；」「、」「。「」「」」，与中文排版一致。\n')

    out.append('## 核心术语\n')
    out.append('| 英文 | 中文 | 说明 |')
    out.append('| --- | --- | --- |')
    shown = set()
    for en, note in NOTES.items():
        # exact match first, then the shortest string that contains the term as a
        # whole word (so COM does not match COMPARE, SAVED does not match " saved")
        exact = [(e, z) for e, z in zh_pairs if e.strip() == en]
        hits = exact or [(e, z) for e, z in zh_pairs
                         if re.search(r'(?<![A-Za-z])' + re.escape(en) + r'(?![A-Za-z])', e)]
        if not hits:
            continue
        e, z = min(hits, key=lambda p: len(p[0]))
        if e in shown:
            continue
        shown.add(e)
        out.append('| %s | %s | %s |' % (e.replace('|', '\\|'), z.replace('|', '\\|'), note))
    out.append('')

    out.append('## 一致性检查\n')
    out.append('- `CN(en, zh)` 对照对总数（去重）：**%d**' % len(pairs))
    out.append('- 其中含中文的：**%d**' % len(zh_pairs))
    if clash:
        out.append('- ⚠ 同一英文对应多个中文：**%d** 处' % len(clash))
        for k, v in sorted(clash.items())[:15]:
            out.append('  - %r → %s' % (k, ' / '.join(sorted(v))))
    else:
        out.append('- ✅ 同一英文只对应一个中文，无冲突')
    if multi:
        out.append('- ⚠ 同一中文对应多个英文：**%d** 处（多为有意复用，如「端口」「校准」）' % len(multi))
        for k, v in sorted(multi.items())[:20]:
            out.append('  - %r ← %s' % (k, ' / '.join(sorted(v))))
    else:
        out.append('- ✅ 同一中文只对应一个英文')
    out.append('')

    out.append('## 全部含中文的对照对\n')
    out.append('| 英文 | 中文 |')
    out.append('| --- | --- |')
    for e, z in sorted(zh_pairs, key=lambda p: p[0].lower()):
        out.append('| %s | %s |' % (e.replace('\n', '\\n').replace('|', '\\|'),
                                    z.replace('\n', '\\n').replace('|', '\\|')))
    out.append('')

    out.append('## 字库与重生成\n')
    out.append('- 源字体：Noto Sans SC（SIL OFL 1.1）；Debian 包 `fonts-noto-cjk` 的 '
               '`/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc`，也可用 $CJK_FONT 指定')
    out.append('- 常规字库 dt_cjk20：20 × 20 px 单元，1 bit/像素，行连续打包 MSB first，50 B/字，'
               '**2× 超采样**（40 px 光栅化后 BOX 降采样再阈值化，消除细笔画断裂）')
    out.append('- 大字库 dt_cjk40：36 × 34 px 单元，153 B/字，title/huge 字体 1:1 绘制'
               '（不再 2× 拉伸 20 px 字模，消除大字锯齿）')
    out.append('- 字符集：**F1 目标实际可达的 497 个非 ASCII 字符**（由预处理器展开后统计，'
               '排除了 DT_S21 / DT_DEEPVNA / DT_FV3 等分支专属文案），存于 `tools/f1_live.txt`；'
               '大字 23 字存于 `tools/bigchars12.txt`')
    out.append('- 字库大小：dt_cjk20 24 850 B（497 × 50）+ dt_cjk40 3 519 B（23 × 153）')
    out.append('')
    out.append('  ```bash')
    out.append('  # 常规字库：以 F1 预处理后的实际用字为准')
    out.append('  python3 tools/cjkfont.py NANOVNA_F_V2/dt_fonts_cjk20.c \\')
    out.append('      --only-chars --chars "$(cat tools/f1_live.txt)"')
    out.append('  # 大字库：title/huge 可达的 23 字')
    out.append('  python3 tools/cjkfont3.py NANOVNA_F_V2/dt_fonts_cjk40.c \\')
    out.append('      --chars "$(cat tools/bigchars12.txt)"')
    out.append('  make -C NANOVNA_F dipstick')
    out.append('  ```')
    out.append('')

    open(os.path.join(ROOT, 'translation-glossary.md'), 'w', encoding='utf-8').write('\n'.join(out))
    print('translation-glossary.md: %d pairs (%d with CJK), clashes %d'
          % (len(pairs), len(zh_pairs), len(clash)))


main()