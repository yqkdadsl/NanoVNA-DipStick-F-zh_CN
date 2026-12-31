# 本项目及介绍均由 AI 生成

> **简体中文派生版 / Simplified Chinese fork:** 本仓库是上游
> [HamRadioDude/NanoVNA-DipStick](https://github.com/HamRadioDude/NanoVNA-DipStick)
> 的非官方简体中文汉化分支，**仅针对原版 NanoVNA-F（Original NanoVNA-F）**。
> 英文说明见 [README_EN.md](README_EN.md)（上游原文），完整中英对照术语表见
> [translation-glossary.md](translation-glossary.md)，固件见
> [Releases](../../releases)。
>
> 当前发布：**v0.2.1-zh_CN-r4**（上游 V0.2.1 test 1 + Issue #52 校准件误报修复
> + 实机缺字修复 + 换行劈字修复 + 照搬 hugen79 的 Fusion Pixel 12 px 点阵字体），
> 固件 `NanoVNA-F_DipStick-V0.2.1-zh-r4.bin`，146 960 B，
> SHA-256 `ae3e8dad96816a9be93a6df07c2e6e16df5e2edb1e5449dd23b8b235293bc5b9`。

# NanoVNA-F DipStick 简体中文版（原版 NanoVNA-F）

DipStick 让 NanoVNA 变得好上手：端口朝上握住，选一个频段，读一个大数字。
本分支为**原版 NanoVNA-F**（STM32F103VE，320 × 400 屏）提供完整的简体中文界面、
精简子集中文字库与针对小 Flash 上限的体积优化。

## 适用机型

| 你的机器 | 本固件能用吗？ | 怎么办 |
| --- | --- | --- |
| **原版 NanoVNA-F**（Original NanoVNA-F） | **能** —— 唯一支持的目标 | 按[下面的步骤](#刷写与回退)刷写 |
| NanoVNA-F V2（含 Rev.C / Rev.D） | 不能 | 用上游的 F V2 构建（`DT_FV2_REVC`） |
| NanoVNA-F V3 | 不能 | 用上游的 F V3 构建（`DT_FV3`） |
| DeepVNA 101 | 不能 | 用上游的 DeepVNA 构建（`DT_DEEPVNA`） |
| NanoVNA-H4 / NanoVNA-H | 不能 | 见上游，或 hugen79 的 [zh_CN 分支](https://github.com/hugen79/NanoVNA-DipStick-zh_CN) |

四个 F 系机型共用 `vna_modules/` 里的界面代码，靠宏区分（本构建定义
`-DDT_V2 -DDT_FV2 -DDT_SCALE2=3 -DDT_FV2_REVC -DDT_F1 -DDT_CJK -DDT_CJK40`）。
**不要把本固件刷进 F V2 / V3 / DeepVNA**，也不要把它们的固件刷进原版 F。

### 160 KB 刷写上限（重要）

原版 NanoVNA-F 的老版 bootloader 对 U 盘 `update.bin` 的接受上限约为
**160 KB = 163 840 B**：超过后 bootloader 拒绝写入，机器直接启动旧固件
（「能编译通过 ≠ 能刷上」）。本分支的一切体积决策都以这个上限为准，
而不是链接脚本里的 176 KB 应用区。当前固件 **146 960 B，余量 16 880 B**。

## 汉化与优化亮点

- **精简子集中文字库，绝不打包全量 CJK**
  - `dt_cjk20`：正文 12 × 12 px 1-bit 字模，仅 **497 字** —— F1 目标经预处理器
    展开后实际可达的全部非 ASCII 字符（排除 DT_S21 / DT_DEEPVNA / DT_FV3 等
    分支专属文案），8 946 B（每字 18 B）。
  - **Fusion Pixel 12 px 点阵源字体**（r4 起，照搬 hugen79 的方案）：源本身就是
    bitmap-style 点阵字体，按设计尺寸光栅化、阈值 ≥ 128，**无超采样、无平滑**，
    每字紧致居中于 12 × 12 单元；绘制时按固件 `cjk_scale()` 的整数倍率
    （正文 1×、菜单标签 2×、页面标题 3×）nearest-neighbour 放大 —— 每个源像素
    变成一个清晰的 scale × scale 方块，任何字号下都锐利。r3 的 Noto 20 px
    SS=4 超采样方案被整体替换：实机观感更舒服，且字库从 24 850 B 减到 8 946 B。
  - `dt_cjk40`：title/huge 大字专用 **36 × 34 px 原生点阵**，**30 字**
    （逐一核对全部 title/huge 绘制点在 F1 下的可达性，含 r2 补齐的
    「上共步，未」5 字），4 590 B。大字号状态词（「无负载」「校准完成」等）
    **1:1 绘制，不再 2× 拉伸 20 px 字模**，消除了 nearest-neighbor 放大的
    马赛克阶梯。
- **术语本地化，缩写保留**：BAND → **波段**、SWR → 驻波比、OPEN/SHORT/LOAD →
  开路/短路/负载、THRU → 直通等；CW / SSB / AM / FM / dB / MHz / Ω 等无线电
  通用缩写按国内习惯保留。全部 752 对译名的一致性由
  [translation-glossary.md](translation-glossary.md) 固化（脚本生成，与代码不脱节）。
- **`-Os` 编译**：CJK 文本路径在 `-O2` 下约多 20 KB，会把固件顶过 bootloader
  上限；`-Os` 在**不改变测量行为与硬件逻辑**的前提下压回 160 KB 以内。
  射频、校准算法、存储布局、按键触控映射、LCD 初始化、USB/DFU、链接脚本
  全部保持上游原样。
- **已合入上游 V0.2.1 test 1（tag `f-0.2.1-test1`，Issue #52）**：修复部分
  hardware 3.1 板子在 SHORT/LOAD 步装了正确校准件仍误报「开路读数像负载」
  等问题。原版 F 专属的新判定规则只判「任何板子都成立」的两条；新增提示
  「短路与负载相同」。其余机型的代码逐字节不变。
- **字库思路参考**：上游 [Issue #53](https://github.com/HamRadioDude/NanoVNA-DipStick/issues/53)
  中社区 `zh-cn-ui` 分支的「最小子集 + CN(en, zh) 宏隔离共享代码」思路。
- **r2：实机缺字修复 + 两道自动门禁**
  - 实机发现校准向导与同轴测试页个别大字显示 `?`：`build_cal_step` 的
    「接上 直通」（直/通）、「未保存」（未）、「第 N 步，共 3 步」的
    「共/步/，」等 title/huge 文案的字不在 `dt_cjk40` 里。`dt_cjk_get`
    对 title/huge 只查 `dt_cjk40`，缺字直接画 `?`（不回退 20 px 字模）。
    已补齐 7 字（接/通/直 + 上/共/步/，/未），`dt_cjk40` 23 → 30 字。
  - **缺字自动检查**：`tools/check_chars.py` 用与 `dipstick` 目标完全一致的
    `DS_DEFS` 预处理全部编译单元，提取所有可达非 ASCII 字符，逐字核对
    `dt_cjk20` / `dt_cjk40`；未收录即报错并列出码点与出处。已接入
    `make -C NANOVNA_F dipstick`（CI 同样经过此步骤）。
  - **160 KB 体积门禁**：`NANOVNA_F/Makefile` 的 `.bin` 构建规则末尾检查
    文件大小，> 163 840 B 直接报错退出；≤ 163 840 B 打印当前字节数与
    剩余空间。两道门禁都已生效（当前 146 960 B，余量 16 880 B）。
- **r3：换行劈字修复 + 禁则处理**
  - 实机 6 张实拍图都显示同一种坏字：段落换行处出现孤立的 `?`，而真正的
    汉字被劈成两半（比 / 末 / 合 / 宽 / 西 / 查），句号还被甩到下一行行首。
    根因是 `wrap()` 的行缓冲只有 64 B，而它的断点探测走 `cjk_next_break()` ——
    连续汉字串内部没有合法断点，于是整段被按 63 B 定长切块，块界正好落在
    3 字节 UTF-8 汉字的中间。
  - 修复：缓冲扩到 192 B（`wrap()` 与 `wrap_lines()` 同步改，否则测得的高度
    与画出的文本会不一致），填充改为逐字符贪心 —— 这是唯一能填满汉字行的
    规则。禁则处理（禁則処理）作为填充之上的约束而非事后修补：行可以带上
    一个「不得开行」的标点，并在行尾回缩到闭括号串，于是下一行不会以标点开头。
  - 新增 `tools/test_wrap.c`：在主机上编译真实字模表与真实宽度算法，检查固件
    画出的每一段中文 —— 每行都是合法 UTF-8、不超容器宽、不以标点开头、
    不丢字不重字。
  - 误翻修正：主菜单/高级/分组右下角的软键 `OPEN` 由「开路」改为「打开」
    （校准件 `OPEN` 仍是「开路」）；`07 校准` 右侧表示「已校准且正常」的
    `OK` 由「确定」改为「正常」（「确定」留给按键与确认提示）。
  - 阅读舒适度：正文段落行高 18 → 20 px（正文字高 17 px，18 只留 1 px 行距）。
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

## 固件体积与校验

| 项 | 值 |
| --- | --- |
| 文件名 | `NanoVNA-F_DipStick-V0.2.1-zh-r4.bin` |
| 字节数 | **146 960 B** |
| bootloader 上限 | 163 840 B（160 KB） |
| 剩余空间 | **16 880 B** |
| SHA-256 | `ae3e8dad96816a9be93a6df07c2e6e16df5e2edb1e5449dd23b8b235293bc5b9` |
| `arm-none-eabi-size` | text 146 816 / data 144 / bss 54 336 |

其中中文字库占 13 536 B（dt_cjk20 8 946 + dt_cjk40 4 590）。
r2 相对 r1 增加 1 084 B，全部来自大字库补字（30 字 − 23 字 = 7 字 × 153 B，
加上编译体积变化）。r3 相对 r2 增加 644 B：`wrap()` 的 192 B 行缓冲、禁则表
与 `wrap_lines()` 的同步实现，加上段落行高常量。r4 相对 r3 **减少 15 888 B**：
字库从 Noto 20 px（24 850 B）换成 Fusion Pixel 12 px（8 946 B），省 15 904 B，
扣除 r4 的 `HELP_LINE` 按面板取值等少量代码变化。

下载完成后核对文件完整性（下载后的 SHA-256 应与上表一致）：

```sh
# Linux / macOS
sha256sum NanoVNA-F_DipStick-V0.2.1-zh-r4.bin
# Windows PowerShell
Get-FileHash NanoVNA-F_DipStick-V0.2.1-zh-r4.bin -Algorithm SHA256
```

> 注：GitHub Releases 页面把 146 960 B 四舍五入显示为 **144 KB**，
> 与「160 KB = 163 840 B」上限的说法不矛盾，以字节数为准。

## 刷写与回退

### 刷写前：备份原厂固件

机器开机按住中间键进入 U 盘模式，把盘里的 **`update.bin` 和 `update.all`
拷到电脑**留底。回退全靠它们。

### 刷写步骤

1. **关机**。
2. **按住中间键开机**，进入 U 盘升级模式（屏幕变黑，出现 U 盘）。
3. 把 [Releases](../../releases) 下载的
   `NanoVNA-F_DipStick-V0.2.1-zh-r4.bin` **改名为 `update.bin`**，拷入 U 盘根目录。
4. **安全弹出** U 盘。
5. **关机再开机**。启动后「关于」页应显示版本 **V0.2.1**。

> 如果开机后仍是旧界面，说明 `update.bin` 没被接受：检查文件名、确认拷贝完整、
> 确认机器是原版 NanoVNA-F。超过 163 840 B 的文件会被老 bootloader 直接忽略。

### 回退

U 盘模式里拷入当初备份的原厂 `update.bin`，安全弹出、关机重启，即回到原厂固件。
中文版的校准与设置存在 DipStick 自己的存储区，刷回原厂不会丢失，再刷回来即可。

## 从源码编译

### 依赖（Debian / Ubuntu 为例）

```sh
sudo apt install gcc-arm-none-eabi make python3-pil fonts-noto-cjk
```

- `gcc-arm-none-eabi`：STM32 交叉工具链
- `make`：构建
- `python3-pil`（Pillow）：字模生成
- `fonts-noto-cjk`：Noto Sans SC（`tools/cjkfont.py` / `tools/cjkfont3.py`
  的大字库 `dt_cjk40` 仍用它）

  r4 的正文小字库 `dt_cjk20` 用 **Fusion Pixel Font 12 px**，源字体已随仓库
  分发在 `tools/fonts/fusion-pixel-12px-proportional-zh_hans.ttf`
  （`tools/cjkfont12.py` 默认就是它，也可用 `CJK_FONT` 环境变量覆盖）。

  Windows / macOS 用户：各生成脚本会依次尝试 `CJK_FONT` 环境变量、
  `tools/fonts/` 下的随仓字体、`C:\Windows\Fonts\NotoSansSC-VF.ttf`、
  `/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc`、
  `/usr/share/fonts/truetype/noto/NotoSansSC-Regular.ttf`。

### 一条命令重新生成字库并编译

```sh
cd NanoVNA-DipStick-F-zh_CN
# 常规字库（497 字，F1 实际可达字符表 tools/f1_live.txt；r4 起用 Fusion Pixel 12 px）
python3 tools/cjkfont12.py NANOVNA_F_V2/dt_fonts_cjk20.c \
    --only-chars --chars "$(cat tools/f1_live.txt)"
# 大字库（30 字，title/huge 可达字符表 tools/bigchars12.txt；仍是 Noto 36 × 34）
python3 tools/cjkfont3.py NANOVNA_F_V2/dt_fonts_cjk40.c \
    --chars "$(cat tools/bigchars12.txt)"
# 编译原版 NanoVNA-F 目标
make -C NANOVNA_F dipstick
# 产物：NANOVNA_F/build/NanoVNA-F_DipStick-V0.2.1-zh.bin（改名为 update.bin 刷写）
```

### 修改文案

全部界面文案集中在三个文件里，形如 `CN("English", "中文")`：

- `vna_modules/dt_ui.c`
- `vna_modules/dt_screens.c`
- `NANOVNA_F_V2/dipstick.c`

改完中文后**必须重新生成字库**（新字不在表里会画成 `?`）：

```sh
# 重新统计 F1 实际用字并覆盖字符表，再按上面的命令重生成两套字库
arm-none-eabi-gcc -E -P -DDT_V2 -DDT_FV2 -DDT_SCALE2=3 -DDT_FV2_REVC \
    -DDT_F1 -DDT_CJK -DDT_CJK40 -I. -INANOVNA_F -INANOVNA_F_V2 -Ivna_modules \
    vna_modules/dt_screens.c | grep -oP '(?<=")[^"]*[\x80-\U00010FFFF][^"]*(?=")' \
    | tr -d '\n' | fold -w1 | sort -u | tr -d '\n' > /tmp/newchars.txt
# 对比 tools/f1_live.txt，把新增字符追加进去，再重跑 cjkfont.py / cjkfont3.py
```

`tools/glossary.py` 会从源码的 `CN(en, zh)` 对照重新生成
[translation-glossary.md](translation-glossary.md) 并报告译名冲突：

```sh
python3 tools/glossary.py
```

## 已知限制与免责声明

- **非官方测试构建**：上游对原版 NanoVNA-F 的 V0.2 / V0.2.1 本身标注
  "never run on a real unit yet" 起步的测试谱系；本分支在此基础上做了大量实机
  验证（刷写、显示、校准流程），但仍是社区派生版，刷机风险自负。
- **未改动的部分**：射频前端、校准算法、存储布局、按键/触控映射、LCD 初始化
  与驱动、USB/DFU、链接脚本 —— 全部为上游原样。LCD 008080 面板初始化交给
  bootloader，本构建不重发。
- **只支持原版 NanoVNA-F**：F V2 / F V3 / DeepVNA 101 的汉化不在本分支范围内。
- **163 840 B 上限**：新增文案或字符时留意体积；字库每加一个字 +18 B（大字 +153 B）。
  当前余量 16 880 B，新增字前先跑 `python3 tools/check_chars.py` 与 `make -C NANOVNA_F dipstick`。
- **欢迎提 [Issue](../../issues)**：缺字（显示 `?`）、文案截断、译名建议都欢迎，
  注明机器型号、固件版本与硬件版本（hardware x.x）。

## 致谢

- 上游项目：[HamRadioDude/NanoVNA-DipStick](https://github.com/HamRadioDude/NanoVNA-DipStick)
  （DipStick: Dude Tested and Friends firmware），本仓库全部界面与测量逻辑的来源。
- 字库子集思路：上游 [Issue #53](https://github.com/HamRadioDude/NanoVNA-DipStick/issues/53)
  社区 `zh-cn-ui` 分支。
- 仓库组织与展示风格参照：[hugen79/NanoVNA-DipStick-zh_CN](https://github.com/hugen79/NanoVNA-DipStick-zh_CN)。
- r4 正文小字库的字体策略（源字体、渲染参数、整数放大）逐项照搬
  [hugen79/NanoVNA-DipStick-zh_CN](https://github.com/hugen79/NanoVNA-DipStick-zh_CN)。
- 源字体：**Fusion Pixel Font 12 px**（TakWolf，SIL OFL 1.1，`dt_cjk20`）与
  **Noto Sans SC**（Google，SIL OFL 1.1，`dt_cjk40` 大字库），
  见 [vna_modules/FONTS-LICENSE.md](vna_modules/FONTS-LICENSE.md)。
- 拉丁字体：Atkinson Hyperlegible（SIL OFL 1.1）与 DejaVu Sans（仅 Ω 符号），
  见上游 `vna_modules/FONTS-LICENSE.md`。

## 许可证

**GPL-3.0-or-later**，与上游一致（见 [LICENSE](LICENSE)）。
本仓库为非官方简体中文汉化/派生版本，完整源码随版本同步公开；
Fusion Pixel 与 Noto Sans SC 字模按 OFL 1.1 分发（点阵化转换，不使用
Reserved Font Name），见 [vna_modules/FONTS-LICENSE.md](vna_modules/FONTS-LICENSE.md)。

## 支持

问题与建议请发到本仓库的 [Issues](../../issues)，注明机型、固件版本与硬件版本。
本分支只支持原版 NanoVNA-F；不要将本固件刷入 F V2（STM32F405 之外的 F V2 布局）、
F V3 或 DeepVNA 101。
