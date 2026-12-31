#!/usr/bin/env python3
"""r4 doc updates: README.md, vna_modules/FONTS-LICENSE.md, .gitignore.

Idempotent: every replacement is skipped when the new text is already there.
"""
import io
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def sub1(s, old, new, tag):
    n = s.count(old)
    if n == 0 and s.count(new) >= 1:
        return s                                    # already applied: idempotent
    assert n == 1, '%s: expected 1, got %d' % (tag, n)
    return s.replace(old, new)


SHA_R4 = 'ae3e8dad96816a9be93a6df07c2e6e16df5e2edb1e5449dd23b8b235293bc5b9'

# ---------------------------------------------------------------- README
p = os.path.join(ROOT, 'README.md')
s = io.open(p, encoding='utf-8').read()

s = sub1(s,
"""> 当前发布：**v0.2.1-zh_CN-r3**（上游 V0.2.1 test 1 + Issue #52 校准件误报修复
> + 实机缺字修复 + 换行劈字修复），固件 `NanoVNA-F_DipStick-V0.2.1-zh-r3.bin`，
> 162 848 B，SHA-256 `21124909039c9b86f189f2925e1e1bfdb45e17841bdd87972abb2d1911db4181`。""",
"""> 当前发布：**v0.2.1-zh_CN-r4**（上游 V0.2.1 test 1 + Issue #52 校准件误报修复
> + 实机缺字修复 + 换行劈字修复 + 照搬 hugen79 的 Fusion Pixel 12 px 点阵字体），
> 固件 `NanoVNA-F_DipStick-V0.2.1-zh-r4.bin`，146 960 B，
> SHA-256 `ae3e8dad96816a9be93a6df07c2e6e16df5e2edb1e5449dd23b8b235293bc5b9`。""",
'readme banner')

s = sub1(s,
"""而不是链接脚本里的 176 KB 应用区。当前固件 **162 848 B，余量 992 B**。""",
"""而不是链接脚本里的 176 KB 应用区。当前固件 **146 960 B，余量 16 880 B**。""",
'readme limit paragraph')

s = sub1(s,
"""  - `dt_cjk20`：正文 20 × 20 px 1-bit 字模，仅 **497 字** —— F1 目标经预处理器
    展开后实际可达的全部非 ASCII 字符（排除 DT_S21 / DT_DEEPVNA / DT_FV3 等
    分支专属文案），24 850 B。
  - **SS=4 超采样**：字模以 80 px 光栅化后 BOX 降采样再阈值化。落在两像素
    中心之间的笔画按覆盖率计入，而不是硬二值化地全开或全关 —— 常规字号的
    斜笔/弯笔不再断裂发虚。**字节数零增加**（单元仍是 20 × 20，r3 由 2× 提到 4×）。""",
"""  - `dt_cjk20`：正文 12 × 12 px 1-bit 字模，仅 **497 字** —— F1 目标经预处理器
    展开后实际可达的全部非 ASCII 字符（排除 DT_S21 / DT_DEEPVNA / DT_FV3 等
    分支专属文案），8 946 B（每字 18 B）。
  - **Fusion Pixel 12 px 点阵源字体**（r4 起，照搬 hugen79 的方案）：源本身就是
    bitmap-style 点阵字体，按设计尺寸光栅化、阈值 ≥ 128，**无超采样、无平滑**，
    每字紧致居中于 12 × 12 单元；绘制时按固件 `cjk_scale()` 的整数倍率
    （正文 1×、菜单标签 2×、页面标题 3×）nearest-neighbour 放大 —— 每个源像素
    变成一个清晰的 scale × scale 方块，任何字号下都锐利。r3 的 Noto 20 px
    SS=4 超采样方案被整体替换：实机观感更舒服，且字库从 24 850 B 减到 8 946 B。""",
'readme dt_cjk20 bullet')

s = sub1(s,
"""    剩余空间。两道门禁都已生效（当前 162 848 B，余量 992 B）。""",
"""    剩余空间。两道门禁都已生效（当前 146 960 B，余量 16 880 B）。""",
'readme gates line')

s = sub1(s,
"""  - 阅读舒适度：正文段落行高 18 → 20 px（正文字高 17 px，18 只留 1 px 行距）。
    帮助页、菜单备注与关于页都按实测高度自行排版并各自守边界，不会压到按键区。

## 固件体积与校验""",
"""  - 阅读舒适度：正文段落行高 18 → 20 px（正文字高 17 px，18 只留 1 px 行距）。
    帮助页、菜单备注与关于页都按实测高度自行排版并各自守边界，不会压到按键区。
  - r4 修正：行高改为**按面板取值**（`HELP_LINE`）—— 2.8"（DT_SMALL，分页帮助）
    保持 20 px，4" 面板恢复上游的 18 px。r3 的全局 20 px 会让天线检查帮助页
    （448 px 文本）压过 4" 面板从 444 px 开始的按键区，DT_V2 仿真随即报错。
- **r4：照搬 hugen79 的 Fusion Pixel 12 px 点阵字体**
  - 源字体换成 **Fusion Pixel Font 12 px proportional zh_hans**
    （TakWolf，SIL OFL 1.1，bitmap-style），渲染参数逐项照搬
    [hugen79/NanoVNA-DipStick-zh_CN](https://github.com/hugen79/NanoVNA-DipStick-zh_CN)：
    设计尺寸光栅化、阈值 ≥ 128、无超采样、双轴紧致居中、绘制时整数倍放大。
    生成脚本 `tools/cjkfont12.py`，源字体随仓库分发（`tools/fonts/`）。
  - `dt_cjk20` 由 20 × 20 / 50 B 每字缩为 12 × 12 / 18 B 每字，497 字共
    8 946 B，固件整体 162 848 B → **146 960 B**，比 r3 省 15 888 B。
  - 放大倍率函数 `cjk_scale()` 逐字照搬 hugen79（`height ≥ 30 → 3×`、
    `≥ 21 → 2×`、否则 1×），两边字库高度相同，结果一致。
  - **36 × 34 原生大字 `dt_cjk40`（30 字）保持不变**：页面标题仍 1:1 绘制
    原生点阵，不经过 12 px 表放大。
  - 四个仿真配置（H4 / DT_V2 / DT_V2_28 / DT_FV2）全绿；DT_V2_28 的
    「单页帮助」断言原本就拿错了样本（V_MENU 的帮助在 2.8" 上从来是两页，
    上游树同样失败），改走真单页的 V_TUNE。

## 固件体积与校验""",
'readme r4 bullet')

s = sub1(s,
"""| 文件名 | `NanoVNA-F_DipStick-V0.2.1-zh-r3.bin` |
| 字节数 | **162 848 B** |
| bootloader 上限 | 163 840 B（160 KB） |
| 剩余空间 | **992 B** |
| SHA-256 | `21124909039c9b86f189f2925e1e1bfdb45e17841bdd87972abb2d1911db4181` |
| `arm-none-eabi-size` | text 162 664 / data 144 / bss 54 336 |""",
"""| 文件名 | `NanoVNA-F_DipStick-V0.2.1-zh-r4.bin` |
| 字节数 | **146 960 B** |
| bootloader 上限 | 163 840 B（160 KB） |
| 剩余空间 | **16 880 B** |
| SHA-256 | `ae3e8dad96816a9be93a6df07c2e6e16df5e2edb1e5449dd23b8b235293bc5b9` |
| `arm-none-eabi-size` | text 146 816 / data 144 / bss 54 336 |""",
'readme table')

s = sub1(s,
"""其中中文字库占 29 440 B（dt_cjk20 24 850 + dt_cjk40 4 590），
是相对未汉化版（157 644 B）增加体积的全部来源。r2 相对 r1 增加 1 084 B，
全部来自大字库补字（30 字 − 23 字 = 7 字 × 153 B，加上编译体积变化）。
r3 相对 r2 增加 644 B：`wrap()` 的 192 B 行缓冲、禁则表与 `wrap_lines()` 的
同步实现，加上段落行高常量。**字库字节数不变**（SS=4 只改光栅化，不改单元）。""",
"""其中中文字库占 13 536 B（dt_cjk20 8 946 + dt_cjk40 4 590）。
r2 相对 r1 增加 1 084 B，全部来自大字库补字（30 字 − 23 字 = 7 字 × 153 B，
加上编译体积变化）。r3 相对 r2 增加 644 B：`wrap()` 的 192 B 行缓冲、禁则表
与 `wrap_lines()` 的同步实现，加上段落行高常量。r4 相对 r3 **减少 15 888 B**：
字库从 Noto 20 px（24 850 B）换成 Fusion Pixel 12 px（8 946 B），省 15 904 B，
扣除 r4 的 `HELP_LINE` 按面板取值等少量代码变化。""",
'readme size paragraph')

s = sub1(s,
"""```sh
# Linux / macOS
sha256sum NanoVNA-F_DipStick-V0.2.1-zh-r3.bin
# Windows PowerShell
Get-FileHash NanoVNA-F_DipStick-V0.2.1-zh-r3.bin -Algorithm SHA256
```

> 注：GitHub Releases 页面把 162 848 B 四舍五入显示为 **159 KB**，
> 与「160 KB = 163 840 B」上限的说法不矛盾，以字节数为准。""",
"""```sh
# Linux / macOS
sha256sum NanoVNA-F_DipStick-V0.2.1-zh-r4.bin
# Windows PowerShell
Get-FileHash NanoVNA-F_DipStick-V0.2.1-zh-r4.bin -Algorithm SHA256
```

> 注：GitHub Releases 页面把 146 960 B 四舍五入显示为 **144 KB**，
> 与「160 KB = 163 840 B」上限的说法不矛盾，以字节数为准。""",
'readme checksum block')

s = sub1(s,
"""3. 把 [Releases](../../releases) 下载的
   `NanoVNA-F_DipStick-V0.2.1-zh-r3.bin` **改名为 `update.bin`**，拷入 U 盘根目录。""",
"""3. 把 [Releases](../../releases) 下载的
   `NanoVNA-F_DipStick-V0.2.1-zh-r4.bin` **改名为 `update.bin`**，拷入 U 盘根目录。""",
'readme flash step')

s = sub1(s,
"""- `fonts-noto-cjk`：源字体 Noto Sans SC
  （`/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc`；
  也可用环境变量 `CJK_FONT=/path/to/NotoSansSC.ttf` 指定任何 Noto Sans SC）

  Windows / macOS 用户：`tools/cjkfont.py`、`tools/cjkfont3.py` 会依次尝试
  `CJK_FONT` 环境变量、`C:\\Windows\\Fonts\\NotoSansSC-VF.ttf`、
  `/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc`、
  `/usr/share/fonts/truetype/noto/NotoSansSC-Regular.ttf`。
  找不到时设置 `CJK_FONT` 指向任一 Noto Sans SC 字体文件即可。""",
"""- `fonts-noto-cjk`：Noto Sans SC（`tools/cjkfont.py` / `tools/cjkfont3.py`
  的大字库 `dt_cjk40` 仍用它）

  r4 的正文小字库 `dt_cjk20` 用 **Fusion Pixel Font 12 px**，源字体已随仓库
  分发在 `tools/fonts/fusion-pixel-12px-proportional-zh_hans.ttf`
  （`tools/cjkfont12.py` 默认就是它，也可用 `CJK_FONT` 环境变量覆盖）。

  Windows / macOS 用户：各生成脚本会依次尝试 `CJK_FONT` 环境变量、
  `tools/fonts/` 下的随仓字体、`C:\\Windows\\Fonts\\NotoSansSC-VF.ttf`、
  `/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc`、
  `/usr/share/fonts/truetype/noto/NotoSansSC-Regular.ttf`。""",
'readme deps')

s = sub1(s,
"""```sh
cd NanoVNA-DipStick-F-zh_CN
# 常规字库（497 字，F1 实际可达字符表 tools/f1_live.txt）
python3 tools/cjkfont.py NANOVNA_F_V2/dt_fonts_cjk20.c \\
    --only-chars --chars "$(cat tools/f1_live.txt)"
# 大字库（23 字，title/huge 可达字符表 tools/bigchars12.txt）
python3 tools/cjkfont3.py NANOVNA_F_V2/dt_fonts_cjk40.c \\
    --chars "$(cat tools/bigchars12.txt)"
# 编译原版 NanoVNA-F 目标
make -C NANOVNA_F dipstick
# 产物：NANOVNA_F/build/NanoVNA-F_DipStick-V0.2.1-zh.bin（改名为 update.bin 刷写）
```""",
"""```sh
cd NanoVNA-DipStick-F-zh_CN
# 常规字库（497 字，F1 实际可达字符表 tools/f1_live.txt；r4 起用 Fusion Pixel 12 px）
python3 tools/cjkfont12.py NANOVNA_F_V2/dt_fonts_cjk20.c \\
    --only-chars --chars "$(cat tools/f1_live.txt)"
# 大字库（30 字，title/huge 可达字符表 tools/bigchars12.txt；仍是 Noto 36 × 34）
python3 tools/cjkfont3.py NANOVNA_F_V2/dt_fonts_cjk40.c \\
    --chars "$(cat tools/bigchars12.txt)"
# 编译原版 NanoVNA-F 目标
make -C NANOVNA_F dipstick
# 产物：NANOVNA_F/build/NanoVNA-F_DipStick-V0.2.1-zh.bin（改名为 update.bin 刷写）
```""",
'readme regen block')

s = sub1(s,
"""- **163 840 B 上限**：新增文案或字符时留意体积；字库每加一个字 +50 B（大字 +153 B）。
  当前余量 1 636 B，新增字前先跑 `python3 tools/check_chars.py` 与 `make -C NANOVNA_F dipstick`。""",
"""- **163 840 B 上限**：新增文案或字符时留意体积；字库每加一个字 +18 B（大字 +153 B）。
  当前余量 16 880 B，新增字前先跑 `python3 tools/check_chars.py` 与 `make -C NANOVNA_F dipstick`。""",
'readme limits bullet')

s = sub1(s,
"""- 仓库组织与展示风格参照：[hugen79/NanoVNA-DipStick-zh_CN](https://github.com/hugen79/NanoVNA-DipStick-zh_CN)。
- 源字体：**Noto Sans SC**（SIL Open Font License 1.1），Debian `fonts-noto-cjk` 包。""",
"""- 仓库组织与展示风格参照：[hugen79/NanoVNA-DipStick-zh_CN](https://github.com/hugen79/NanoVNA-DipStick-zh_CN)。
- r4 正文小字库的字体策略（源字体、渲染参数、整数放大）逐项照搬
  [hugen79/NanoVNA-DipStick-zh_CN](https://github.com/hugen79/NanoVNA-DipStick-zh_CN)。
- 源字体：**Fusion Pixel Font 12 px**（TakWolf，SIL OFL 1.1，`dt_cjk20`）与
  **Noto Sans SC**（Google，SIL OFL 1.1，`dt_cjk40` 大字库），
  见 [vna_modules/FONTS-LICENSE.md](vna_modules/FONTS-LICENSE.md)。""",
'readme thanks')

s = sub1(s,
"""本仓库为非官方简体中文汉化/派生版本，完整源码随版本同步公开；
Noto Sans SC 字模按 OFL 1.1 分发（点阵化转换，不使用 Reserved Font Name）。""",
"""本仓库为非官方简体中文汉化/派生版本，完整源码随版本同步公开；
Fusion Pixel 与 Noto Sans SC 字模按 OFL 1.1 分发（点阵化转换，不使用
Reserved Font Name），见 [vna_modules/FONTS-LICENSE.md](vna_modules/FONTS-LICENSE.md)。""",
'readme license')

io.open(p, 'w', encoding='utf-8', newline='\n').write(s)
print('README.md updated')

# ---------------------------------------------------------------- FONTS-LICENSE
p = os.path.join(ROOT, 'vna_modules', 'FONTS-LICENSE.md')
s = io.open(p, encoding='utf-8').read()

s = sub1(s,
"""3. **Noto Sans SC** (Chinese), Copyright 2014-2021 Google Inc., under the SIL Open Font License 1.1 (same license text as above). The Chinese bitmaps in `NANOVNA_F_V2/dt_fonts_cjk20.c` (20 x 20 px, 497 characters) and `dt_fonts_cjk40.c` (36 x 34 px, 30 characters) are generated by `tools/cjkfont.py` / `tools/cjkfont3.py` from a Noto Sans SC outline: rasterized to 1-bit, and for the 20 px font supersampled (SS=2) then thresholded. Per the OFL the bitmaps are modified versions, not distributed under the Reserved Font Name; the firmware does not call them Noto Sans SC.""",
"""3. **Noto Sans SC** (Chinese), Copyright 2014-2021 Google Inc., under the SIL Open Font License 1.1 (same license text as above). The large-character table `NANOVNA_F_V2/dt_fonts_cjk40.c` (36 x 34 px, 30 characters) is generated by `tools/cjkfont3.py` from a Noto Sans SC outline: rasterized to 1-bit and thresholded. (The small-character table used to come from Noto Sans SC as well - 20 x 20 px cells, supersampled - until r4 replaced it; see item 4.) Per the OFL the bitmaps are modified versions, not distributed under the Reserved Font Name; the firmware does not call them Noto Sans SC.
4. **Fusion Pixel Font 12 px proportional zh_hans** (Chinese), Copyright (c) 2022 TakWolf (https://takwolf.com), version 2026.11.10, under the SIL Open Font License 1.1 (same license text as above). Since r4 this is the source of the small-character table `NANOVNA_F_V2/dt_fonts_cjk20.c` (12 x 12 px, 497 characters), generated by `tools/cjkfont12.py`: a bitmap-style face rasterized at its design size with no supersampling and no smoothing, ink thresholded at >= 128, one 12 x 12 cell per glyph, rows packed continuously MSB first, and enlarged by an integer factor at draw time. The font strategy (source font, rendering parameters, integer scaling) follows hugen79/NanoVNA-DipStick-zh_CN. The source font ships with the repository at `tools/fonts/fusion-pixel-12px-proportional-zh_hans.ttf`. Per the OFL the bitmaps are modified versions, not distributed under the Reserved Font Name; the firmware does not call them Fusion Pixel.""",
'fonts-license item')

io.open(p, 'w', encoding='utf-8', newline='\n').write(s)
print('FONTS-LICENSE.md updated')

# ---------------------------------------------------------------- .gitignore
p = os.path.join(ROOT, '.gitignore')
s = io.open(p, encoding='utf-8').read()
if 'tools/sim/dt_' not in s:
    s = s.rstrip('\n') + """

# simulator binaries and their logs: rebuilt by CI and tools/ci_all.sh
tools/sim/dt_*
tools/sim/dtl_*
tools/sim/*_test
tools/sim/log_*.txt
tools/sim/out/
tools/sim/out_lite/
"""
    io.open(p, 'w', encoding='utf-8', newline='\n').write(s)
    print('.gitignore updated')
else:
    print('.gitignore already applied')