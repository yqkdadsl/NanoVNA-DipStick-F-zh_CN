#!/usr/bin/env python3
"""r3 doc updates: README.md + translation-glossary.md."""
import io

SHA_R3 = '21124909039c9b86f189f2925e1e1bfdb45e17841bdd87972abb2d1911db4181'


def sub1(s, old, new, tag):
    n = s.count(old)
    if n == 0 and s.count(new) >= 1:
        return s                                    # already applied: idempotent
    assert n == 1, '%s: expected 1, got %d' % (tag, n)
    return s.replace(old, new)


# ---------------------------------------------------------------- glossary
p = 'translation-glossary.md'
g = io.open(p, encoding='utf-8').read()
g = sub1(g,
         '| OPEN | 开路 | 开路 — 校准件名，译「开路」 |',
         '| OPEN | 开路 / 打开 | 校准件名译「开路」；主菜单、高级与分组的软键是「打开」，r3 起区分 |',
         'gloss OPEN row')
g = sub1(g,
         "  - '开路' ← OPEN / an OPEN / open\n",
         "  - '开路' ← OPEN / an OPEN / open\n"
         "  - '打开' ← OPEN（主菜单、高级、分组的软键：打开该屏；r3 起与校准件区分）\n",
         'gloss OPEN reverse')
g = sub1(g,
         '| OK | 确定 |',
         '| OK | 确定 / 正常 | 按键与确认提示译「确定」；校准行的状态值译「正常」，r3 起区分 |',
         'gloss OK row')
g = sub1(g,
         '**2× 超采样**（40 px 光栅化后 BOX 降采样再阈值化，消除细笔画断裂）',
         '**4× 超采样**（80 px 光栅化后 BOX 降采样再阈值化，消除细笔画断裂；r3 起，字节数不变）',
         'gloss SS')
g = sub1(g,
         '大字 23 字存于 `tools/bigchars12.txt`',
         '大字 30 字存于 `tools/bigchars12.txt`（r2 补齐「上共步，未」等字后 23 → 30）',
         'gloss bigchars')
g = sub1(g,
         '- 字库大小：dt_cjk20 24 850 B（497 × 50）+ dt_cjk40 3 519 B（23 × 153）',
         '- 字库大小：dt_cjk20 24 850 B（497 × 50）+ dt_cjk40 4 590 B（30 × 153）',
         'gloss font size')
g = sub1(g,
         '  # 大字库：title/huge 可达的 23 字',
         '  # 大字库：title/huge 可达的 30 字',
         'gloss cmd')
io.open(p, 'w', encoding='utf-8', newline='\n').write(g)
print('translation-glossary.md updated')

# ---------------------------------------------------------------- README
p = 'README.md'
r = io.open(p, encoding='utf-8').read()

r = sub1(r,
         '> 当前发布：**v0.2.1-zh_CN-r2**（上游 V0.2.1 test 1 + Issue #52 校准件误报修复\n'
         '> + 实机缺字修复），固件 `NanoVNA-F_DipStick-V0.2.1-zh-r2.bin`，162 204 B，\n'
         '> SHA-256 `87b496d4cbe27d4d3ad6f663e5d306778bb2c6ebfcb4291cd2e5dac0c8b1ceee`。',
         '> 当前发布：**v0.2.1-zh_CN-r3**（上游 V0.2.1 test 1 + Issue #52 校准件误报修复\n'
         '> + 实机缺字修复 + 换行劈字修复），固件 `NanoVNA-F_DipStick-V0.2.1-zh-r3.bin`，\n'
         '> 162 848 B，SHA-256 `' + SHA_R3 + '`。',
         'readme banner')

r = sub1(r,
         '而不是链接脚本里的 176 KB 应用区。当前固件 **161 120 B，余量 2 720 B**。',
         '而不是链接脚本里的 176 KB 应用区。当前固件 **162 848 B，余量 992 B**。',
         'readme limit')

r = sub1(r,
         '  - **SS=2 超采样**：字模以 40 px 光栅化后 BOX 降采样再阈值化。落在两像素\n'
         '    中心之间的笔画按覆盖率计入，而不是硬二值化地全开或全关 —— 常规字号的\n'
         '    斜笔/弯笔不再断裂发虚。**字节数零增加**。',
         '  - **SS=4 超采样**：字模以 80 px 光栅化后 BOX 降采样再阈值化。落在两像素\n'
         '    中心之间的笔画按覆盖率计入，而不是硬二值化地全开或全关 —— 常规字号的\n'
         '    斜笔/弯笔不再断裂发虚。**字节数零增加**（单元仍是 20 × 20，r3 由 2× 提到 4×）。',
         'readme SS')

r = sub1(r,
         '  - **160 KB 体积门禁**：`NANOVNA_F/Makefile` 的 `.bin` 构建规则末尾检查\n'
         '    文件大小，> 163 840 B 直接报错退出；≤ 163 840 B 打印当前字节数与\n'
         '    剩余空间。两道门禁都已生效（当前 162 204 B，余量 1 636 B）。',
         '  - **160 KB 体积门禁**：`NANOVNA_F/Makefile` 的 `.bin` 构建规则末尾检查\n'
         '    文件大小，> 163 840 B 直接报错退出；≤ 163 840 B 打印当前字节数与\n'
         '    剩余空间。两道门禁都已生效（当前 162 848 B，余量 992 B）。\n'
         '- **r3：换行劈字修复 + 禁则处理**\n'
         '  - 实机 6 张实拍图都显示同一种坏字：段落换行处出现孤立的 `?`，而真正的\n'
         '    汉字被劈成两半（比 / 末 / 合 / 宽 / 西 / 查），句号还被甩到下一行行首。\n'
         '    根因是 `wrap()` 的行缓冲只有 64 B，而它的断点探测走 `cjk_next_break()` ——\n'
         '    连续汉字串内部没有合法断点，于是整段被按 63 B 定长切块，块界正好落在\n'
         '    3 字节 UTF-8 汉字的中间。\n'
         '  - 修复：缓冲扩到 192 B（`wrap()` 与 `wrap_lines()` 同步改，否则测得的高度\n'
         '    与画出的文本会不一致），填充改为逐字符贪心 —— 这是唯一能填满汉字行的\n'
         '    规则。禁则处理（禁則処理）作为填充之上的约束而非事后修补：行可以带上\n'
         '    一个「不得开行」的标点，并在行尾回缩到闭括号串，于是下一行不会以标点开头。\n'
         '  - 新增 `tools/test_wrap.c`：在主机上编译真实字模表与真实宽度算法，检查固件\n'
         '    画出的每一段中文 —— 每行都是合法 UTF-8、不超容器宽、不以标点开头、\n'
         '    不丢字不重字。\n'
         '  - 误翻修正：主菜单/高级/分组右下角的软键 `OPEN` 由「开路」改为「打开」\n'
         '    （校准件 `OPEN` 仍是「开路」）；`07 校准` 右侧表示「已校准且正常」的\n'
         '    `OK` 由「确定」改为「正常」（「确定」留给按键与确认提示）。\n'
         '  - 阅读舒适度：正文段落行高 18 → 20 px（正文字高 17 px，18 只留 1 px 行距）。\n'
         '    帮助页、菜单备注与关于页都按实测高度自行排版并各自守边界，不会压到按键区。',
         'readme r3 section')

r = sub1(r,
         '| 文件名 | `NanoVNA-F_DipStick-V0.2.1-zh-r2.bin` |\n'
         '| 字节数 | **162 204 B** |\n'
         '| bootloader 上限 | 163 840 B（160 KB） |\n'
         '| 剩余空间 | **1 636 B** |\n'
         '| SHA-256 | `87b496d4cbe27d4d3ad6f663e5d306778bb2c6ebfcb4291cd2e5dac0c8b1ceee` |\n'
         '| `arm-none-eabi-size` | text 162 060 / data 144 / bss 54 336 |',
         '| 文件名 | `NanoVNA-F_DipStick-V0.2.1-zh-r3.bin` |\n'
         '| 字节数 | **162 848 B** |\n'
         '| bootloader 上限 | 163 840 B（160 KB） |\n'
         '| 剩余空间 | **992 B** |\n'
         '| SHA-256 | `' + SHA_R3 + '` |\n'
         '| `arm-none-eabi-size` | text 162 664 / data 144 / bss 54 336 |',
         'readme table')

r = sub1(r,
         '其中中文字库占 29 440 B（dt_cjk20 24 850 + dt_cjk40 4 590），\n'
         '是相对未汉化版（157 644 B）增加体积的全部来源。r2 相对 r1 增加 1 084 B，\n'
         '全部来自大字库补字（30 字 − 23 字 = 7 字 × 153 B，加上编译体积变化）。',
         '其中中文字库占 29 440 B（dt_cjk20 24 850 + dt_cjk40 4 590），\n'
         '是相对未汉化版（157 644 B）增加体积的全部来源。r2 相对 r1 增加 1 084 B，\n'
         '全部来自大字库补字（30 字 − 23 字 = 7 字 × 153 B，加上编译体积变化）。\n'
         'r3 相对 r2 增加 644 B：`wrap()` 的 192 B 行缓冲、禁则表与 `wrap_lines()` 的\n'
         '同步实现，加上段落行高常量。**字库字节数不变**（SS=4 只改光栅化，不改单元）。',
         'readme size note')

r = sub1(r,
         'sha256sum NanoVNA-F_DipStick-V0.2.1-zh-r2.bin',
         'sha256sum NanoVNA-F_DipStick-V0.2.1-zh-r3.bin',
         'readme sha cmd 1')
r = sub1(r,
         'Get-FileHash NanoVNA-F_DipStick-V0.2.1-zh-r2.bin -Algorithm SHA256',
         'Get-FileHash NanoVNA-F_DipStick-V0.2.1-zh-r3.bin -Algorithm SHA256',
         'readme sha cmd 2')
r = sub1(r,
         '> 注：GitHub Releases 页面把 162 204 B 四舍五入显示为 **158 KB**，',
         '> 注：GitHub Releases 页面把 162 848 B 四舍五入显示为 **159 KB**，',
         'readme kb note')
r = sub1(r,
         '   `NanoVNA-F_DipStick-V0.2.1-zh-r2.bin` **改名为 `update.bin`**，拷入 U 盘根目录。',
         '   `NanoVNA-F_DipStick-V0.2.1-zh-r3.bin` **改名为 `update.bin`**，拷入 U 盘根目录。',
         'readme flash step')

io.open(p, 'w', encoding='utf-8', newline='\n').write(r)
print('README.md updated')