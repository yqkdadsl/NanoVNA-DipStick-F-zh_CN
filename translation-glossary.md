# translation-glossary.md — NanoVNA-F DipStick 简体中文

由 `tools/glossary.py` 从固件源码里的 `CN(en, zh)` 对照对直接生成，
因此术语表与代码不会脱节。源文件：vna_modules/dt_ui.c、vna_modules/dt_screens.c、NANOVNA_F_V2/dipstick.c。

## 翻译原则

- **简洁精炼**：屏幕宽度有限，能省的字都省，靠上下文补全。
- **专业准确**：业余无线电与矢量网分术语按国内习惯用法。
- **保留缩写**：SWR、S11、S21、dB、Hz、kHz、MHz、GHz、Ω、OPEN、SHORT、
  LOAD、THRU、USB、DFU、COM、LCD、LED、`[<]` 等一律不译或只译中文部分。
- **同一概念同一译名**：全固件一致（见下方一致性检查）。
- **型号/线缆名不译**：RG-58、LMR-400、NanoVNA-F、DT-1.17、V0.2 等原样保留。
- **中文标点**：全角「，」「：」「；」「、」「。「」「」」，与中文排版一致。

## 核心术语

| 英文 | 中文 | 说明 |
| --- | --- | --- |
| BEST SWR | 最佳驻波比 | 驻波比 — 缩写保留，不译 |
| the console keeps 201 points of S11 and S21 | 控制台保留 S11 与 S21 各 201 点 | S11 — 保留 |
| dB or more | dB 以上 | dB — 保留 |
| LOSS AT 28 MHz | 28 MHz 损耗 | MHz — 保留 |
| 1 to 3 GHz | 1 至 3 GHz | GHz — 保留 |
|  kHz (12288 expected) |  kHz（应为 12288） | kHz — 保留 |
| OPEN | 开路 / 打开 | 校准件名译「开路」；主菜单、高级与分组的软键是「打开」，r3 起区分 |
| SHORT | 短路 | 短路 — 校准件名，译「短路」 |
| LOAD | 负载 | 负载 — 校准件名，译「负载」 |
| THRU | 直通 | 直通 — 校准步骤名，译「直通」 |
| Press twice: the screen goes dark, ready for a new firmware over USB. Switch off and on to cancel. | 按两次：屏幕变黑，等待通过 USB 更新固件。关机再开机可取消。 | USB — 保留 |
| DFU mode | DFU 模式 | DFU — 保留 |
|   LCD  |   LCD  | LCD — 保留 |
| STARTER | 起始 | 起始校准 — 固件内置的粗略校准，译「起始校准」 |
| CAL | 校准 | 校准 — 缩写展开 |
| ANTENNA CHECK | 天线检查 | 天线检查 — 主菜单项 |
| CABLE CHECK | 电缆检测 | 电缆检查 — 主菜单项 |
| TUNE | 调谐 | 调谐 — 主菜单项 |
| SWR CHART | 驻波比图 | 驻波比图表 — 主菜单项 |
| SAVED AS | 保存为 | 已存结果 — 主菜单项 |
| CALIBRATE | 校准 | 校准 — 主菜单项 |
| ADVANCED | 高级 | 高级 — 主菜单项 |
| SETTINGS | 设置 | 设置 — 主菜单项 |
| BACK | 返回 | 返回 — 软键 |
| MEASURE | 测量 | 测量 — 软键 |
| NEXT | 下一步 | 下一步 — 软键 |
| CLEAR | 清除 | 清除 — 软键 |
| USE VF | 采用 VF | 使用此范围 — 软键 |
| NIGHT | 夜间 | 夜间 — 主题名 |
| DAY | 日间 | 日间 — 主题名 |
| PHOSPHOR | 荧光 | 荧光屏 — 主题名 |
| CB SAFE | CB 安全 | CB 安全 — 主题名 |
| SMITH CHART | 史密斯图 | 史密斯图 — 图表名 |
| PORT 2 | 端口 2 | 端口 — 射频口 |
| CAL OK | 已校准 | 校准有效 — 状态栏 |
| NO CAL | 未校准 | 未校准 — 状态栏 |

## 一致性检查

- `CN(en, zh)` 对照对总数（去重）：**752**
- 其中含中文的：**616**
- ✅ 同一英文只对应一个中文，无冲突
- ⚠ 同一中文对应多个英文：**34** 处（多为有意复用，如「端口」「校准」）
  - ' 用于电视同轴和 75 ' ←  for TV coax and 75  /  is for TV coax and 75 
  - 'HF 全段' ← HF ALL / HF all bands
  - 'R + jX 图' ← R + jX CHART / R + jX Chart
  - '偏高' ← HI / HIGH
  - '关于' ← ABOUT / About
  - '史密斯图' ← SMITH CHART / Smith Chart
  - '同轴测试' ← COAX TEST / Coax Test
  - '多段扫描' ← MULTI-BAND SCAN / Multi-band Scan
  - '天线检查' ← ANTENNA CHECK / Antenna Check
  - '已存结果' ← SAVED RESULTS / Saved Results
  - '开路' ← OPEN / an OPEN / open
  - '打开' ← OPEN（主菜单、高级、分组的软键：打开该屏；r3 起与校准件区分）
  - '扫描中...' ← Sweeping... / scanning...
  - '扼流圈检查' ← CHOKE CHECK / Choke Check
  - '损耗 / 增益' ← LOSS / GAIN / Loss / Gain
  - '无信号' ← No signal / no signal
  - '未校准' ← NO CAL / NOT CALIBRATED / Not calibrated
  - '校准' ← CAL / CALIBRATE / Calibrate
  - '正常' ← Normal / ok
  - '波段' ← BAND / BANDS
  - '测量中...' ← Measuring... / measuring...

## 全部含中文的对照对

| 英文 | 中文 |
| --- | --- |
|   cause  |   原因  |
|  / + move it by the STEP. The white line on the meter is the best SWR seen since you arrived. |  / + 按步进移动。表上白线是进入后见过的最佳驻波比。 |
|  / + moves it, STEP sets the step. White line: best SWR seen. |  / + 调整，步进设定间隔。白线：最佳驻波比。 |
|  and  |  和  |
|  and others use |  及其他使用 |
|  antennas. Calibrate with the usual 50  |  天线。用常规 50  |
|  antennas: SWR and the Smith chart are worked out against 75  |  天线：驻波比和史密斯图按 75  |
|  at  |  于  |
|  at high edge |  高频端 |
|  at low edge |  低频端 |
|  calibration |  校准 |
|  dB (needs -30) |  dB（需为 -30） |
|  dB, port  |  dB，端口  |
|  first. Press CAL. | 。请按校准。 |
|  for TV coax and 75  |  用于电视同轴和 75  |
|  IS BLOCKED |  被阻断 |
|  is for TV coax and 75  |  用于电视同轴和 75  |
|  keeps the calibration as it is. |  会保持现有校准。 |
|  kHz (12288 expected) |  kHz（应为 12288） |
|  LOAD as usual.\n |  负载校准。\n |
|  LOAD. |  负载校准。 |
|  more |  个 |
|  needs the  |  步需要  |
|  OF 3 |  步，共 3 步 |
|  on PORT 1, then MEASURE. |  换到端口 1，再按测量。 |
|  on PORT 1, then press MEASURE. |  换到端口 1，然后按测量。 |
|  open, short, load |  开路、短路、负载 |
|  PASSES |  通过 |
|  PORT 2 is not used |  端口 2 未使用 |
|  restored |  已恢复 |
|  saved |  已保存 |
|  THRU to PORT 2 |  直通至端口 2 |
|  too |  也 |
|  top right |  右上 |
|  uses |  使用 |
|    |    |
|   LCD  |   LCD  |
|   NanoVNA-D 1.2.52 |   NanoVNA-D 1.2.52 |
|   V2_2 / SAA-2N port |   V2_2 / SAA-2N port |
|   V2_2 2.8" port |   V2_2 2.8" port |
| #6M AND 2M\nOn 6m and 2m the leads are part of what is measured. MEASURE there reads them first: joined, then parted.\n | #6m 和 2m\n6m、2m 上引线本身也参与测量。这里的测量会先读引线：先并接，再分开。\n |
| #ADVANCED\nThe screens here go further than SWR: the Smith chart and R + jX across the band, each with a marker, and Coax Test for a cable's impedance.\n | #高级\n这里的功能超越驻波比：带标记的史密斯图和 R + jX 曲线，以及测电缆阻抗的同轴测试。\n |
| #ANTENNA CHECK\nThe big number is the SWR at your TARGET, rated GOOD / OK / HIGH and with up to five squares. BEST SWR is the lowest point of the sweep and where it is.\n | #天线检查\n大数字是目标频率处的驻波比，按好 / 尚可 / 偏高评级并显示至多五格。最佳驻波比是扫描最低点及其频率。\n |
| #CABLE CHECK\nConnect the coax to PORT 1 with the far end open (nothing on it). Press COAX, tap a cable or press CUSTOM, then press MEASURE.\n | #电缆检测\n将同轴接到端口 1，末端开路（不接任何东西）。按同轴，选电缆或按自定义，再按测量。\n |
| #CALIBRATION\nIt uses a calibration that covers the whole range. If none does, Calibrate opens, with This band only for just this range.\n | #校准\n它使用覆盖整个范围的校准。若没有，会打开校准，并可用仅此波段针对该范围。\n |
| #CHARTS\nSWR, Smith and R + jX across the band. Roll the jog to move the marker or tap the chart; its readings are at the top.\nPush the jog or press CHART for the next chart. The arrows step bands.\n | #图表\n波段内的驻波比、史密斯图和 R + jX。滚旋钮移动标记或点图；读数在顶部。\n按旋钮或按图表切换下一图。箭头切换波段。\n |
| #CHOKE CHECK\nHow much a common-mode choke blocks on each band, 160m to 10m on HF ALL and 6m and 2m on VHF/UHF. More dB down is better: 30 dB is about 3 k | #扼流圈检查\n共模扼流圈在各波段的抑制量：HF 全段的 160m 到 10m，以及 VHF/UHF 的 6m 和 2m。dB 越低越好：30 dB 约 3 k |
| #COAX TEST\nMeasures a cable's impedance (Z0) and, if you know its real length, its velocity factor (VF). Handy for unmarked coax and home-made lines.\n | #同轴测试\n测量电缆阻抗 (Z0)；若知道实际长度，还可求速度因子 (VF)。适合无标识同轴和自制线缆。\n |
| #CONNECTING IT\nThe signal must go through the SHIELD, not the inside of the coax. Join the shield at one end of the choke to the center pin of PORT 1, and the shield at the other end to the center pin of PORT 2.\n | #连接方法\n信号必须经过屏蔽层，而不是同轴线芯。把扼流圈一端的屏蔽层接到端口 1 芯线，另一端屏蔽层接到端口 2 芯线。\n |
| #CUSTOM RANGE\nA band of your own, for a frequency that is not in the lists. Tap Start and End to type them, then Use this range.\n | #自定义范围\n自建波段，用于列表中没有的频率。点起点和终点输入，再按使用此范围。\n |
| #FILTER CHECK\nConnect the filter between PORT 1 and PORT 2 with two cables and press MEASURE. Pick the band the filter is for first (Antenna Check, BAND).\n | #滤波器检查\n用两根电缆把滤波器接在端口 1 与 2 之间，按测量。先选滤波器所在波段（天线检查 > 波段）。\n |
| #FIRST TIME\nCalibrate once per range with the OPEN, SHORT and LOAD from the box. Until then no reading can be trusted. | #首次使用\n每个范围请用套件中的开路、短路、负载校准一次。此前读数不可信。 |
| #FIRST TIME\nCalibrate once per range with the OPEN, SHORT and LOAD from the box. Until then the built-in STARTER calibrations give rough readings. | #首次使用\n每个范围请用套件中的开路、短路、负载校准一次。此前内置起始校准仅提供粗略读数。 |
| #GETTING AROUND\nRoll the jog to move (hold it to keep going), push it to open. Hold the push to go back. You can also tap rows and the keys along the bottom. Tap a title with a ? for its help page.\n | #操作\n滚动旋钮移动（按住连续），按下打开，长按返回。也可点击列表行和底部按键。点击带 ? 的标题打开帮助。\n |
| #GETTING AROUND\nThe left and right keys move (hold one to keep going), the middle key opens. Hold the middle key to go back. Where a screen says jog, it means those keys.\n | #操作\n左右键移动（按住连续移动），中键打开，长按中键返回。屏幕上的“旋钮”即这些键。\n |
| #ITU REGION\nPicks the IARU band plan for Antenna Check MODE targets and for band edges that differ by region (40m, 80m, 160m, 2m, 70cm). Region 2 is the Americas default.\n | #ITU 区域\n为天线检查的模式目标和随区域不同的波段边界（40m、80m、160m、2m、70cm）选择 IARU 波段规划。区域 2 为美洲默认。\n |
| #KEYS\nThe arrows step bands, BAND opens the list, SAVE keeps the result to compare later. | #按键\n箭头切换波段，波段打开列表，保存保留结果以便以后对比。 |
| #LOSS / GAIN\nWhat gets from PORT 1 to PORT 2, in dB: 0 is everything,  | #损耗 / 增益\n端口 1 到 2 的传输，单位 dB：0 为全部通过， |
| #MULTI-BAND SCAN\nSweeps every band of a group, one at a time, and shows the best SWR and its frequency in each. Good for fan dipoles, EFHWs and verticals.\nGROUP picks HF, VHF/UHF, LoRa or other services. Select a band to open it in Antenna Check. | #多段扫描\n逐段扫描一组内的所有波段，显示各段最佳驻波比及频率。适合扇形偶极、端馈和垂直线天线。\n分组选择 HF、VHF/UHF、LoRa 或其他业务。选择波段可在天线检查中打开。 |
| #PORT 2\nLoss / Gain, Filter Check and Choke Check measure what gets from PORT 1 to PORT 2. They need the THRU step of the calibration, and ask for it.\n | #端口 2\n损耗 / 增益、滤波器检查和扼流圈检查测量端口 1 到 2 的传输。它们需要校准的直通步骤，并会提示。\n |
| #SAVED RESULTS\nResults you saved in Antenna Check. Select one to lay its curve under a live sweep and see what your last change did. | #已存结果\n天线检查中保存的结果。选一项可把曲线叠到实时扫描下，查看上次调整效果。 |
| #SD CARD\nBack up to SD copies every calibration to the card's DIPSTICK folder. | #SD 卡\n备份到 SD 会把每个校准复制到卡的 DIPSTICK 文件夹。 |
| #SETTINGS\nReference 75  | #设置\n参考 75  |
| #TARGET AND MODE\nMODE is what you'll use the band for (CW, DIGITAL, SSB, AM, FM). TARGET moves to the middle of that part of the band plan for your ITU region (Settings).\n | #目标与模式\n模式是该波段的用途（CW、数字、SSB、AM、FM）。目标会移到 ITU 区域（设置）波段规划中该模式的中点。\n |
| #THRU\nThe ports must be calibrated together once: join PORT 1 to PORT 2 with the cables you will use, and nothing between. THRU asks for it.\n | #直通\n两端口必须一起校准一次：用实际线缆把端口 1 接到端口 2，中间不接东西。直通会提示此步骤。\n |
| #THRU\nThe ports must be calibrated together once: join PORT 1 to PORT 2 with the cables you will use, without the filter. THRU asks for it. | #直通\n两端口必须一起校准一次：用实际线缆把端口 1 接到端口 2（不接滤波器）。直通会提示此步骤。 |
| #TOUCH CALIBRATION\nUse the stylus or a fingernail, not a fingertip, or taps land a little off.\n | #触摸校准\n请用触笔或指甲，不要用指腹，否则点击会略偏。\n |
| #TRIMMING\nSHORTEN: the dip is below your target, so the antenna is too long. LENGTHEN: it is too short.\n | #修剪\n缩短：谐振点低于目标，说明天线过长。加长：说明过短。\n |
| #TUNE MODE\nOne frequency, measured live: for adjusting a tuner, a matching network or a whip while you watch.\n | #调谐模式\n单频实时测量：便于边看边调谐器、匹配网络或拉杆天线。\n |
| , a good choke.\n | ，就是好扼流圈。\n |
| , GAIN IN  | ，增益  |
| , LOSS IN  | ，损耗  |
| . 30 dB or more is good. | 。30 dB 以上为良好。 |
| . Calibrate with your normal 50  |  计算。用常规 50  |
| . Check the part on PORT 1 and measure again. | 。检查端口 1 上的器件并重新测量。 |
| . Press THRU. | 。请按直通。 |
| . START again. | 。请重新开始。 |
| 0.30 or more: check the coax's spec | 0.30 或更大：检查同轴规格 |
| 1 GHz to 3 GHz | 1 GHz 至 3 GHz |
| 1 MHz to 1 GHz (rough) | 1 MHz 至 1 GHz（粗略） |
| 1 to 1.3 GHz | 1 至 1.3 GHz |
| 1 to 1.5 GHz | 1 至 1.5 GHz |
| 1 to 3 GHz | 1 至 3 GHz |
| 1.5 | 1.5 |
| 160m | 160m |
| 1 | 1 |
| 20 is a hundredth of the power. Above 0 is gain. For filters, attenuators, cable loss and chokes.\n | 20 表示功率的百分之一。大于 0 为增益。适合滤波器、衰减器、电缆损耗和扼流圈。\n |
| 2:1 WIDTH | 2:1 带宽 |
| 3 crosses | 3 个十字 |
| 433  868  915 | 433  868  915 |
| 45 | 45 |
| 60 dB from nothing (less above 300 MHz). | 60 dB 的信号（300 MHz 以上更差）。 |
| 6m and 2m, step 1 of 2: clip the two leads together, no choke, then press MEASURE. | 6m 和 2m，第 1/2 步：两根引线并夹，不接扼流圈，再按测量。 |
| 6m and 2m: MEASURE on this row reads the leads first, in two steps. | 6m 和 2m：按此行的测量会先分两步读引线。 |
| 6m | 6m |
| 800 | 800 |
| : about  | ：约  |
| : the leads upset this. Shorten them, or BACK and redo. | ：引线影响测量。请缩短引线，或返回重测。 |
| ; ladder line is higher. | ；梯形线更高。 |
| ; twin-lead and ladder line are higher. | ；双线和梯形线更高。 |
| A cable's impedance (Z0) from open and shorted readings, and its VF if you know the length. | 由开路和短路读数求电缆阻抗 (Z0)，输入长度还可求 VF。 |
| a calibration fits its four sectors | 校准数据占满四个扇区 |
| A common-mode choke between the two ports: how much it blocks on every band, 160m to 2m. | 接在两端口间的共模扼流圈：各波段（160m 到 2m）的抑制量。 |
| a LOAD | 负载 |
| A program on the computer is using the VNA. | 计算机上的程序正在使用 VNA。 |
| a SHORT | 短路 |
| A SHORT | 短路件 |
| a slot for This band only | 仅此波段需要一个槽位 |
| About | 关于 |
| ABOUT | 关于 |
| above target | 高于目标 |
| Advanced | 高级 |
| ADVANCED | 高级 |
| AGAIN | 重测 |
| Air  Marine  GMRS  CB | 航空  海事  GMRS  CB |
| an OPEN | 开路 |
| and copy the stock update.bin to the drive. | 并将原厂 update.bin 复制到该盘符。 |
| Antenna Check | 天线检查 |
| ANTENNA CHECK | 天线检查 |
| Antenna Check turns SHORTEN or LENGTHEN into a length for this kind of antenna. An estimate: cut a little less, then measure again. | 天线检查把缩短/加长换算成该类天线的长度。这是估算：先少剪一点，再测量。 |
| Antenna Check, the charts and Tune Mode then work on it, and the sweep shows exactly what you typed.\n | 天线检查、图表和调谐模式随后都作用于它，扫描严格按输入范围。\n |
| Antenna trim | 天线修剪 |
| Any key: skip (keys still work everything) | 按任意键跳过（按键仍可操作所有功能） |
| any, roughly | 任意，粗略 |
| at  | 于  |
| AT OTHER FREQUENCIES | 其他频率 |
| Attach the  | 接上  |
| BACK | 返回 |
| Back up to SD | 备份到 SD |
| BAND | 波段 |
| BAND EDGES | 波段边缘 |
| BAND ONLY | 仅本段 |
| BAND-PASS | 带通 |
| BANDS | 波段 |
| below target | 低于目标 |
| best  | 最佳  |
| BEST SWR | 最佳驻波比 |
| Best SWR and its frequency in MHz. Select a band to tune it. GROUP picks HF, VHF/UHF, LoRa or other. | 各波段最佳驻波比及频率 (MHz)。选择波段可调谐。分组选择 HF、VHF/UHF、LoRa 或其他。 |
| Best SWR in every band of a group, one sweep each. Good for multiband antennas. | 逐段扫描一组内各波段的最佳驻波比，每段一扫。适合多波段天线。 |
| Best SWR is 10 or more: no match here. | 最佳驻波比 10 以上：此处不匹配。 |
| Between PORT 1 and PORT 2, with two cables. Then press MEASURE. | 用两根线缆接在端口 1 与端口 2 之间，然后按测量。 |
| Big SWR at your target, best SWR, 2:1 width and a trim hint for the chosen band. | 所选波段：目标处驻波比、最佳驻波比、2:1 带宽和修剪提示。 |
| BLOCKS | 阻断 |
| Brightness | 亮度 |
| Broadband antenna, | 宽带天线、 |
| Broadband antenna, dummy load or lossy coax. | 宽带天线、假负载或高损线缆。 |
| Buy me a coffee | 请我喝咖啡 |
| by Dude Tested and Friends | Dude Tested 与朋友们制作 |
| Cable Check | 电缆检测 |
| CABLE CHECK | 电缆检测 |
| CABLE LOSS | 电缆损耗 |
| Cable on PORT 1, far end open. Pick COAX, then press MEASURE. | 线缆接端口 1，末端开路。选择同轴，然后按测量。 |
| CAL | 校准 |
| CAL OK | 已校准 |
| Calibrate | 校准 |
| CALIBRATE | 校准 |
| Calibrate  | 请先校准  |
| CALIBRATE  | 校准  |
| Calibrate first: Calibrate > HF all bands. | 请先校准：校准 > HF 全波段。 |
| Calibrated | 校准完成 |
| Calibrated on this unit. DipStick uses it only where none of the others reaches. | 已在本机校准。仅在其它校准都不覆盖时使用。 |
| Calibrated on this unit. Do it again after you change cables or adapters. | 已在本机校准。更换线缆或转接头后请重做。 |
| Calibration journal pending | 校准日志待处理 |
| calibrations | 校准数据 |
| Calibrations go to the card's DIPSTICK folder, one file per slot. Restore puts them back. | 校准会保存到卡的 DIPSTICK 文件夹，每槽一个文件。恢复会放回原处。 |
| CANCEL | 取消 |
| CB SAFE | CB 安全 |
| CENTER | 中心 |
| CHANGE | 切换 |
| CHANGE steps through each setting. Jog direction swaps what the left and right keys do. | 切换键轮换各项设置。旋钮方向会交换左右键的功能。 |
| CHANGE steps through each setting. Jog direction: if turning the knob moves the wrong way. | 切换键轮换各项设置。旋钮方向：旋钮转向不对时更改。 |
| CHANGE steps through each setting. Screen turns it upside down; Jog swaps left and right keys. | 切换键轮换各项设置。屏幕会上下翻转；旋钮方向会交换左右键。 |
| CHANGE steps through each setting. Screen: change it if the picture is upside down. | 切换键轮换各项设置。屏幕：图像颠倒时更改。 |
| CHANGE steps through each setting. Screen: pick Flipped if the picture is upside down with the ports on top. | 切换键轮换各项设置。屏幕：端口朝上时图像颠倒请选翻转。 |
| CHART | 图表 |
| CHART shows the whole curve.\n | 图表显示完整曲线。\n |
| charts, coax | 图表、电缆 |
| Check coax and connector | 检查线缆和接头 |
| check part | 检查器件 |
| Check the connection and measure again. | 检查连接后重新测量。 |
| check the range | 范围有误 |
| Choke Check | 扼流圈检查 |
| CHOKE CHECK | 扼流圈检查 |
| CLEAR | 清除 |
| CLEAR again removes this calibration. What used it then uses the next one that covers it. | 再按清除可移除此校准。原先使用它的波段将改用下一个覆盖它的校准。 |
| Clock crystal not running | 晶振未起振 |
| COAX | 同轴 |
| Coax Test | 同轴测试 |
| COAX TEST | 同轴测试 |
| Coax Test measures a cable with its far end open, then shorted, and works out its impedance (Z0): no length or velocity factor needed. | 同轴测试先测末端开路、再测短路，从而算出阻抗 (Z0)：无需长度或速度因子。 |
| COAX TYPE | 同轴类型 |
| Community built | 社区打造 |
| COMPARE | 对比 |
| COMPARE # | 对比 # |
| COMPARE lays the saved curve under a live sweep of the same band. The newest 10 are kept. | 对比会把已存曲线叠在同波段实时扫描下。仅保留最新 10 条。 |
| CONFIRM | 确认 |
| Connect a filter between PORT 1 and PORT 2: what it passes, how much it loses and what it blocks. | 将滤波器接在端口 1 与 2 之间：通带、损耗和阻带。 |
| Connect the cable to PORT 1 (CH0) and leave the far end open, with nothing on it. Then press MEASURE. | 将线缆接到端口 1 (CH0)，末端保持开路（不接任何东西），然后按测量。 |
| Connect the cable to PORT 1 and leave the far end open (nothing on it). Press COAX, tap a cable or press CUSTOM, then press MEASURE. | 将线缆接到端口 1，末端保持开路（不接任何东西）。按同轴，点选电缆或按自定义，然后按测量。 |
| Connect the choke between PORT 1 and PORT 2, then press MEASURE. Tap the title for how. | 将扼流圈接在端口 1 与 2 之间，然后按测量。点标题查看方法。 |
| Connect the filter | 连接滤波器 |
| Connect the THRU | 连接直通件 |
| Couldn't tell | 无法判断 |
| Crystal measured at  | 晶振实测  |
| Custom | 自定义 |
| CUSTOM | 自定义 |
| Custom range | 自定义范围 |
| CUSTOM RANGE | 自定义范围 |
| CUSTOM VF | 自定义 VF |
| DAY | 日间 |
| dB or more | dB 以上 |
| DEEPEST | 最深 |
| DELAY (ONE WAY) | 延迟 (单向) |
| DELETE | 删除 |
| DFU mode | DFU 模式 |
| dip is  | 谐振点  |
| dip is outside | 谐振点 |
| DipStick cannot measure without it. | 没有它 DipStick 无法测量。 |
| DipStick crashed | DipStick 崩溃 |
| DipStick uses this one wherever no other calibration reaches, so any range from 1 to 1000 MHz now opens without calibrating.  | 在其他校准都不覆盖时使用此校准，因此 1 至 1000 MHz 的任意范围现在无需校准即可打开。 |
| DipStick uses this one wherever no other calibration reaches, so any range from 1.5 to 1000 MHz now opens without calibrating.  | 在其他校准都不覆盖时使用此校准，因此 1.5 至 1000 MHz 的任意范围现在无需校准即可打开。 |
| DISTANCE | 距离 |
| DISTANCE TO SHORT | 短路距离 |
| Do not update firmware. Restart to retry. | 请勿更新固件。重启以重试。 |
| done | 完成 |
| DOWN | 下 |
| dt_screens.h has the filter types of nanovna.h | 滤波器类型见 dt_screens.h 与 nanovna.h |
| DUDE APPROVED | DUDE 认证 |
| dummy load or lossy coax. | 假负载或高损线缆。 |
| End | 终点 |
| Enjoying DipStick? Scan to say thanks: | 喜欢 DipStick？扫码致谢： |
| enter a length | 请输入长度 |
| Enter both digits | 请输入两位数字 |
| ENTER END | 输入终点 |
| ENTER FREQUENCY | 输入频率 |
| ENTER START | 输入起点 |
| ENTER TARGET | 输入目标 |
| Every band preset in this range now uses it. | 此范围内的所有波段预设现已使用它。 |
| Every band preset in this range now uses this calibration. Redo it only if you change cables or adapters. | 此范围内的所有波段预设现已使用此校准。仅在更换线缆或转接头后重做。 |
| EVERYTHING | 全部 |
| Everything | 全部频率 |
| Everything on a port needs a sixth slot | 每个端口都要一个第六槽位 |
| Experimental build for the DeepVNA 101 | DeepVNA 101 实验版 |
| Experimental build for the NanoVNA-F V3 | NanoVNA-F V3 实验版 |
| Experimental build for the original NanoVNA-F | 原版 NanoVNA-F 实验版 |
| FAR END | 末端 |
| Far end loaded | 末端有负载 |
| Far end of the cable: | 电缆末端： |
| Feet | 英尺 |
| Feet or metres for cable lengths everywhere. Cable Check's M key changes the same setting. | 全局电缆长度单位（英尺/米）。电缆检测的 M 键改的是同一设置。 |
| FILTER | 滤波 |
| Filter Check | 滤波器检查 |
| FILTER CHECK | 滤波器检查 |
| Firmware update | 固件更新 |
| Flash didn't keep it | 闪存未保留 |
| Flash write or verify failed | 闪存写入或校验失败 |
| FLAT | 平坦 |
| Flipped | 翻转 |
| For the PORT 2 screens only.  | 仅用于端口 2 屏幕。 |
| Free and open source (GPL). Built on NanoVNA-D by DiSlord, from the original NanoVNA by edy555. | 自由开源 (GPL)。由 DiSlord 基于 NanoVNA-D 构建，源自 edy555 的 NanoVNA。 |
| Free and open source (GPL). Built on NanoVNA-D by DiSlord. | 自由开源 (GPL)。由 DiSlord 基于 NanoVNA-D 构建。 |
| Free and open source (GPL). Experimental build for the original NanoVNA-F, using its maker's published drivers (BH5HNU); DipStick was built on NanoVNA-D by DiSlord, from the original NanoVNA by edy555. | 自由开源 (GPL)。针对原版 NanoVNA-F 的实验构建，使用其厂商公开的驱动 (BH5HNU)；DipStick 由 DiSlord 基于 NanoVNA-D 构建，源自 edy555 的 NanoVNA。 |
| Free and open source (GPL). Experimental build of the NanoVNA-F V2 port for the NanoVNA-F V3; DipStick was built on NanoVNA-D by DiSlord, from the original NanoVNA by edy555. | 自由开源 (GPL)。NanoVNA-F V2 移植版针对 NanoVNA-F V3 的实验构建；DipStick 由 DiSlord 基于 NanoVNA-D 构建，源自 edy555 的 NanoVNA。 |
| Free and open source (GPL). Runs on the NanoVNA V2 firmware. | 自由开源 (GPL)。运行于 NanoVNA V2 固件。 |
| Free and open source (GPL). This port is its own firmware for the NanoVNA-F V2; DipStick was built on NanoVNA-D by DiSlord, from the original NanoVNA by edy555. | 自由开源 (GPL)。此移植版是 NanoVNA-F V2 的独立固件；DipStick 由 DiSlord 基于 NanoVNA-D 构建，源自 edy555 的 NanoVNA。 |
| Free and open source (GPL). This port runs on the NanoVNA V2 firmware (nanovna-v2); DipStick was built on NanoVNA-D by DiSlord, from the original NanoVNA by edy555. | 自由开源 (GPL)。此移植版运行于 NanoVNA V2 固件 (nanovna-v2)；DipStick 由 DiSlord 基于 NanoVNA-D 构建，源自 edy555 的 NanoVNA。 |
| FREQ | 频率 |
| FREQ (or tap the frequency) to type one in. The jog and  | 按频率（或点频率）输入。旋钮和  |
| FREQ or tap the frequency to type one. Jog or  | 按频率或点按频率输入。旋钮或  |
| FREQUENCY | 频率 |
| from  | 从  |
| FROM SD | 源自 SD |
| FT | 英尺 |
| Full brightness, screen upright. | 最大亮度，屏幕正置。 |
| GAIN | 增益 |
| Generator chip | 发生器芯片 |
| GOOD | 良好 |
| GROUP | 分组 |
| HELP | 帮助 |
| HELP 1/1 | 帮助 1/1 |
| HF ALL | HF 全段 |
| HF all bands | HF 全段 |
| HI | 偏高 |
| HIGH | 偏高 |
| HIGH-PASS | 高通 |
| IARU Region 1 Europe/Africa, 2 Americas, 3 Asia-Pacific. Sets Antenna Check MODE targets and band edges. | IARU 区域 1 欧洲/非洲，2 美洲，3 亚太。设定天线检查的模式目标和波段边界。 |
| If the far end reads as a SHORT, the length shown is the distance to it: look for a short or a crushed spot there. | 若末端读作短路，显示长度即到短路点的距离：去那里查短路或压损。 |
| IGNORE | 忽略 |
| IMPEDANCE | 阻抗 |
| IMPEDANCE (Z0) | 阻抗 (Z0) |
| Impedance on the Smith chart, with the 2:1 circle and a marker. | 史密斯图阻抗，含 2:1 圆和标记。 |
| IMPORTED | 导入 |
| Invalid calibration | 校准数据无效 |
| IT IS ADDED TO | 加入校准 |
| It is rough: its points are 5 MHz apart. For accurate readings, calibrate the range or the band as well. | 它较粗略：点间隔为 5 MHz。要获得精确读数，请同时校准该范围或波段。 |
| It says what kind of filter it is, how much it loses on your band, where it passes (down 3 dB at the edges) and what it does at half, twice and three times your frequency.\n | 显示滤波器类型、所在波段损耗、通带（边缘下降 3 dB）以及半倍、两倍和三倍频率处的特性。\n |
| ITU region | ITU 区域 |
| Jog direction | 旋钮方向 |
| Jog moves the marker | 旋钮移动标记 |
| Jog moves the marker. Push: next chart | 旋钮移动标记。按下：下一图表 |
| Jog moves the marker. Push: the band, or wide | 旋钮移动标记。按下：切换波段或宽带 |
| Join PORT 1 to PORT 2 with a short cable, then press MEASURE. | 用短线缆连接端口 1 和端口 2，然后按测量。 |
| joined by a cable | 用线缆连接 |
| journal fits reserved flash | 日志放得进保留闪存 |
| Know the cable's real length? Enter it with the jog or - and +, and it works out the velocity factor (VF) too. Leave it at 0 to skip. Then press NEXT. | 知道电缆实际长度？用旋钮或 - 和 + 输入，它也会算速度因子 (VF)。保持 0 可跳过。然后按下一步。 |
| landscape | 横向 |
| LAST COMMAND | 最后命令 |
| Leads read. Now put the choke between them and press MEASURE. | 引线已读。现在把扼流圈接在引线间并按测量。 |
| leads? | 引线？ |
| LEAST LOSS | 最小损耗 |
| Least loss  | 最小损耗  |
| LENGTH | 长度 |
| LENGTH (YOURS) | 长度 (实测) |
| Length comes from the coax's velocity factor, so the right type matters.\n | 长度由电缆速度因子决定，因此型号很重要。\n |
| Length uses the coax type's velocity factor. Loss is one way, through the whole cable. TABLE: loss on every band. | 长度使用同轴类型的速度因子。损耗为整根电缆的单向损耗。表格：各波段损耗。 |
| Length, loss and open or shorted far end of a coax run. Leave the far end open. | 同轴电缆的长度、损耗及末端开路/短路状态。末端保持开路。 |
| LENGTHEN | 加长 |
| LENGTHEN  | 加长  |
| Let go of the key. | 请松开按键。 |
| LOAD | 负载 |
| Longer than this sweep can follow. Try again: very long runs may need to be checked in sections. | 超出此扫描可跟踪长度。请重试：很长的线缆可能需要分段检查。 |
| Loop | 环形 |
| LOSS | 损耗 |
| Loss / Gain | 损耗 / 增益 |
| LOSS / GAIN | 损耗 / 增益 |
| LOSS AT 146 MHz | 146 MHz 损耗 |
| LOSS AT 28 MHz | 28 MHz 损耗 |
| Loss is one way through the whole run: on the band you last used, and for every band under TABLE. The LoRa rows need a LoRa / 33cm calibration.\n | 损耗是整根电缆的单程损耗：显示上次所用波段，表格中列出各波段。LoRa 行需要 LoRa / 33cm 校准。\n |
| Loss is one way, through the whole cable. | 损耗为整根电缆的单向损耗。 |
| LOSS ON  | 损耗  |
| Loss or gain through whatever joins PORT 1 to PORT 2, across the band or wide. Needs the THRU step. | 端口 1 到端口 2 之间器件的损耗或增益，波段或宽带。需要直通步骤。 |
| LOSS, AT LEAST | 损耗，至少 |
| LOW-PASS | 低通 |
| M | 米 |
| MAIN MENU | 主菜单 |
| MARKER | 标记 |
| MEASURE | 测量 |
| MEASURE AGAIN | 再次测量 |
| Measure with the far end open, then shorted: Z0 = square root of (Z open x Z short), so it needs no length or VF. Needs the HF calibration (and VHF/UHF for short cables).\n | 先末端开路测量，再短路：Z0 = sqrt(开路 Z x 短路 Z)，无需长度或 VF。需要 HF 校准（短电缆还需 VHF/UHF）。\n |
| Measured, but flash didn't keep it | 已测量，但闪存未保留 |
| Measurement failed | 测量失败 |
| MEASURING | 测量中 |
| Measuring... | 测量中... |
| measuring... | 测量中... |
| MENU | 菜单 |
| Metres | 米 |
| MODE | 模式 |
| MODE (TAP OR PUSH) | 模式 (点按/按下) |
| MORE | 更多 |
| Most coax is 50 or 75  | 多数同轴为 50 或 75  |
| Most gain  | 最大增益  |
| Most of the signal is soaked up at the far end: an antenna or load is still connected. Disconnect it and measure again. | 大部分信号被末端吸收：天线或负载仍接着。请断开后重新测量。 |
| Most of the signal is soaked up at the far end: take the antenna or load off. | 信号大多被末端吸收：请取下天线或负载。 |
| Multi-band Scan | 多段扫描 |
| MULTI-BAND SCAN | 多段扫描 |
| Must match the H4's oscillator chip (most new ones are MS5351). Wrong = bad readings above 300 MHz. | 必须匹配 H4 的振荡器芯片（多数新款为 MS5351）。选错会导致 300 MHz 以上读数错误。 |
| NEEDED | 待校准 |
| Needs a calibration first: Calibrate > HF all bands (and VHF/UHF for short cables and 146 MHz loss). | 请先校准：校准 > HF 全波段（短电缆和 146 MHz 损耗还需 VHF/UHF）。 |
| Needs the THRU step | 需要直通步骤 |
| Needs the THRU step in  | 需要直通步骤，范围  |
| New calibration is safe in the journal. Restart to retry the slot write. Do not update firmware until recovery succeeds. | 新校准已安全写入日志。重启可重试槽位写入。恢复成功前请勿更新固件。 |
| NEXT | 下一步 |
| NIGHT | 夜间 |
| NO CAL | 未校准 |
| NO CAL: readings are rough | 未校准：读数粗略 |
| No calibration covers this band. Press CAL: the three steps on PORT 1, then the THRU step. | 没有校准覆盖此波段。按校准：在端口 1 完成三步，再做直通步骤。 |
| No calibration covers this frequency. | 没有校准覆盖此频率。 |
| No calibration saved yet. Start with Calibrate: it takes about a minute and you only do it once. | 尚未保存校准。请从校准开始：约一分钟，只需做一次。 |
| no card | 无卡 |
| NO DIP | 无谐振 |
| NO FILTER SHAPE | 无滤波形状 |
| No load | 无负载 |
| No reading: calibrate HF all bands first (and VHF/UHF for short cables). | 无读数：请先校准 HF 全段（短电缆还需 VHF/UHF）。 |
| no signal | 无信号 |
| No signal | 无信号 |
| none | 无 |
| Normal | 正常 |
| NOT CALIBRATED | 未校准 |
| Not calibrated | 未校准 |
| NOT CALIBRATED HERE | 此处未校准 |
| NOT CALIBRATED  PRESS CAL | 未校准  按校准 |
| Not given | 未输入 |
| Not on this band | 不在本波段 |
| Not saved | 未保存 |
| NOT SAVED: FLASH ERROR | 未保存：闪存错误 |
| NOT SAVED: RF ERROR | 未保存：射频错误 |
| not set | 未设置 |
| not used | 未使用 |
| NOTCH | 陷波 |
| Nothing gets from PORT 1 to PORT 2 | 端口 1 到端口 2 无信号通过 |
| Nothing here is needed to check an antenna. Antenna Check does that. Hold the push, or press MENU, to return to the main menu. | 检查天线不需要这些功能，用天线检查即可。长按或按菜单返回主菜单。 |
| Nothing saved yet. In Antenna Check, press SAVE to keep a result to compare against later. | 尚未保存。在天线检查中按保存可保留结果，供以后对比。 |
| now | 当前 |
| Now put on the far end: | 现在在末端接上： |
| of the loop, est. | 环长，估算 |
| OK | 确定 / 正常 | 按键与确认提示译「确定」；校准行的状态值译「正常」，r3 起区分 |
| ok | 正常 |
| older | 旧校准 |
| ON TARGET | 已对准 |
| On the DeepVNA, PORT 2 works up to 600 MHz. Pick a band below that: HF, 2m, 70cm or 433 MHz. | DeepVNA 的端口 2 仅到 600 MHz。请选更低波段：HF、2m、70cm 或 433 MHz。 |
| On the Smith chart the green circle is SWR 2:1: inside it is under 2. | 史密斯图上绿圆为驻波比 2:1：圆内小于 2。 |
| one bit per slot in a uint8_t | uint8_t 每槽一位 |
| one freq | 单频 |
| One frequency, live: SWR, impedance and L or C. For adjusting a tuner, a whip or a match. | 单频实时测量：驻波比、阻抗与电感/电容。适合调谐器、拉杆或匹配网络。 |
| one note per Advanced entry | 每个高级菜单项一条说明 |
| one note per main menu entry | 每个主菜单项一条说明 |
| One of them was the wrong part. Put the OPEN on PORT 1 and press REDO OPEN. | 其中一个器件不对。请将开路件装到端口 1 并按重测开路。 |
| One range is kept, also when the unit is off. In Antenna Check the arrows step to the amateur band above or below it. | 只保留一个范围，关机后仍在。天线检查中箭头会切到其上方或下方的业余波段。 |
| One rough calibration from 1 to 1000 MHz. DipStick uses it only where none of the others reaches, so custom ranges open without calibrating. | 1 至 1000 MHz 的一次粗略校准。仅在其它校准都不覆盖时使用，因此自定义范围无需校准即可打开。 |
| One rough calibration from 1.5 to 1000 MHz. DipStick uses it only where none of the others reaches, so custom ranges open without calibrating. | 1.5 至 1000 MHz 的一次粗略校准。仅在其它校准都不覆盖时使用，因此自定义范围无需校准即可打开。 |
| OPEN | 开路 |
| open | 开路 |
| OPEN and LOAD match | 开路与负载相同 |
| OPEN and SHORT match | 开路与短路相同 |
| OPEN END | 末端开路 |
| OPEN read like a LOAD | 开路读数像负载 |
| open, short, load  | 开路、短路、负载  |
| OPTIONAL | 可选 |
| Or calibrate 1 MHz to 1 GHz once: any range inside it then opens without that, with rough readings.\n | 或校准一次 1 MHz 至 1 GHz：其内任意范围无需再校准即可打开，读数为粗略值。\n |
| Or calibrate Everything once: any range from 1.5 to 1000 MHz then opens without that, with rough readings.\n | 或校准一次全部频率：1.5 至 1000 MHz 内任意范围无需再校准即可打开，读数为粗略值。\n |
| Other services | 其他业务 |
| Outside this band's sweep | 超出此波段扫描范围 |
| over  | 高于  |
| over 2 : 1 | 高于 2:1 |
| Parts are stamped O, S and L. | 器件上标有 O、S 和 L。 |
| PASSES | 通过 |
| PC | 电脑 |
| PC CONNECTED | PC 已连接 |
| PHOSPHOR | 荧光 |
| Pick a group, then a band, or type a range of your own. Bands without a calibration go straight to the calibration steps. | 先选分组和波段，或输入自定义范围。未校准的波段会直接进入校准步骤。 |
| Pick a group, then a band. Bands without a calibration go straight to the calibration steps. | 先选分组，再选波段。未校准的波段会直接进入校准步骤。 |
| Pick Flipped if the picture is upside down with the ports on top. Touch and the knob follow. | 端口朝上而图像颠倒时请选翻转。触摸与旋钮随之改变。 |
| Please report this. | 请报告此问题。 |
| POINTS | 点数 |
| PORT 1 | 端口 1 |
| PORT 1  | 端口 1  |
| PORT 1 and PORT 2 have not been calibrated together. Press THRU: one reading, with a cable joining the two ports. | 端口 1 与端口 2 尚未一起校准。按直通：用线缆连接两个端口并测一次。 |
| PORT 2 | 端口 2 |
| PORT 2 HEARS NOTHING | 端口 2 无信号 |
| PORT 2 level:  | 端口 2 电平： |
| Ports on top | 端口朝上 |
| press again | 再按一次 |
| Press twice: the screen goes dark, ready for a new firmware over USB. Switch off and on to cancel. | 按两次：屏幕变黑，等待通过 USB 更新固件。关机再开机可取消。 |
| Push the jog or tap MODE for the next mode. Roll the jog to nudge the TARGET, or tap it to type an exact frequency; RESET there puts it back.\n | 按旋钮或点模式切换下一个模式。滚旋钮微调目标，或点它输入精确频率；在那里重置可复原。\n |
| Push the jog or tap MODE for the next mode. Roll the jog to nudge the TARGET, or tap it to type any frequency, in this band or not. RESET puts it back.\n | 按旋钮或点模式切换下一个模式。滚旋钮微调目标，或点它输入任意频率（可不在本波段）。重置可复原。\n |
| Put a short on the far end: a shorting plug, or the centre pin tied to the shield. Then press MEASURE. | 在末端加短路：短路插头，或将中心针连到屏蔽层，然后按测量。 |
| Put the cable on both ports, or  | 将线缆接到两个端口，或  |
| Put the OPEN back on PORT 1 and press REDO OPEN. | 请将开路件重新装到端口 1 并按重测开路。 |
| Put the OPEN on PORT 1, press REDO. | 将开路件装到端口 1，按重测。 |
| R + jX Chart | R + jX 图 |
| R + jX CHART | R + jX 图 |
| RANGE | 范围 |
| Readings are rough. Press CAL to calibrate. | 读数粗略。请按校准。 |
| Reads as a short. If the far end is open, look for a fault at this distance. | 读作短路。若末端已开路，请在此距离查找故障。 |
| READY BANDS | 可用波段 |
| REAL LENGTH (OPTIONAL) | 实际长度 (可选) |
| Receiver codec does not answer | 接收机编解码器无响应 |
| Receiver sampling did not start | 接收机采样未启动 |
| Recovery pending | 待恢复 |
| REDO | 重做 |
| REDO OPEN | 重做开路 |
| Redo OPEN and repeat all three steps. | 重做开路并完成全部三步。 |
| Reference | 参考阻抗 |
| replaces slots | 覆盖校准槽 |
| Replaces what  | 将替换  |
| Replaces your  | 将替换你的  |
| RESET | 重置 |
| Resistance and reactance across the band, with a marker. | 波段内的电阻与电抗曲线，带标记。 |
| resonant | 谐振 |
| RESONANT  | 谐振  |
| Restore from SD | 从 SD 恢复 |
| Results you saved in Antenna Check. Lay one over a live sweep to see what changed. | 天线检查中保存的结果。叠加到实时扫描上查看变化。 |
| RETURN LOSS | 回波损耗 |
| Reversed | 反向 |
| RF ERROR | 射频错误 |
| RF ERROR: measure again. | 射频错误：请重测。 |
| RF ERROR: measurement failed. Try again. | 射频错误：测量失败，请重试。 |
| Roll the jog to move the marker or tap the chart. WIDE shows from a third of the band's frequency to three times it, BAND the band itself. FILTER reads the curve for you.\n | 滚旋钮移动标记或点图。宽带显示从波段频率的三分之一到三倍，波段显示波段本身。滤波会替你解读曲线。\n |
| rough reading | 粗略读数 |
| Safe start | 安全启动 |
| SAVE | 保存 |
| SAVED AS | 保存为 |
| Saved Results | 已存结果 |
| SAVED RESULTS | 已存结果 |
| saved results must fit one page | 已存结果须能放进一页 |
| SCAN | 扫描 |
| Scan to say thanks: | 扫码致谢： |
| Scanning, one band at a time... | 正在逐段扫描... |
| scanning... | 扫描中... |
| Screen | 屏幕 |
| Screw the OPEN onto PORT 1, the connector the arrow points at. Finger-tight is enough. | 将开路件拧到箭头所指的端口 1 接头，手拧紧即可。 |
| Screw the OPEN onto PORT 1. Finger-tight is enough. | 将开路件拧到端口 1，手拧紧即可。 |
| SELECT | 选择 |
| Select a band to see its curve in Loss / Gain. | 选择波段即可在损耗 / 增益中查看曲线。 |
| SERIES C | 串联 C |
| SERIES L | 串联 L |
| SERIES L / C | 串联 L/C |
| Settings | 设置 |
| SETTINGS | 设置 |
| SHORT | 短路 |
| short | 短路 |
| SHORT and LOAD match | 短路与负载相同 |
| short: a fault? | 短路：故障？ |
| SHORTEN | 缩短 |
| SHORTEN  | 缩短  |
| Signal check: no samples | 信号检查：无采样 |
| Signal check: ref  | 信号检查：参考  |
| Signal source (Si5351) does not answer | 信号源 (Si5351) 无响应 |
| Signal source does not answer | 信号源无响应 |
| SKIP | 跳过 |
| skip | 跳过 |
| SLOT  | 槽位  |
| Smith Chart | 史密斯图 |
| SMITH CHART | 史密斯图 |
| spi_buffer holds the page image | spi_buffer 保存页图像 |
| START | 开始 |
| Start | 起点 |
| START HERE | 从此开始 |
| STARTER | 起始 |
| Starter calibrations let you measure now, roughly. Calibrate with your kit for real accuracy: about a minute per range. | 起始校准可立即粗略测量。用套件校准可获得真实精度：每个范围约一分钟。 |
| STEP | 步进 |
| STEP  | 第  |
| Step  | 第  |
| STEP 1 OF 2 | 第 1 步，共 2 步 |
| STEP 2 OF 2 | 第 2 步，共 2 步 |
| Step 2 of 2: part the leads as far as the choke's ends, then press MEASURE. | 第 2/2 步：将引线分开至扼流圈两端距离，再按测量。 |
| Step-by-step open, short and load calibration on PORT 1. | 在端口 1 上逐步完成开路、短路和负载校准。 |
| Stop the sweep on the computer to use DipStick again: this screen goes 3 s after its last command. | 请在计算机上停止扫描以重新使用 DipStick：最后一条命令 3 秒后此屏幕将关闭。 |
| Swap in the  | 将  |
| Sweeping... | 扫描中... |
| SWEEPS | 扫描次数 |
| SWR across the band with a marker. Jog moves it, tap the chart to jump. | 带标记的波段驻波比曲线。旋钮移动标记，点图可跳转。 |
| SWR AT TARGET | 目标驻波比 |
| SWR Chart | 驻波比图 |
| SWR CHART | 驻波比图 |
| SWR METER | 驻波表 |
| Synthesizers: LMX type | 本振芯片：LMX 型 |
| Synthesizers: MAX type | 本振芯片：MAX 型 |
| TABLE | 表格 |
| TARGET | 目标 |
| TARGET (TAP TO TYPE) | 目标 (点按输入) |
| Text: Atkinson Hyperlegible, Braille Institute (SIL OFL). Presets: ideas from NanoAnalyzer by pcpackrat. | 字体：Atkinson Hyperlegible，Braille Institute (SIL OFL)。预设：灵感来自 pcpackrat 的 NanoAnalyzer。 |
| That reads like  | 读作  |
| That velocity factor is unlikely (real coax is about 0.60 to 0.95): check the length you entered. | 该速度因子不太可能（实际同轴约 0.60 至 0.95）：请检查输入的长度。 |
| That VF is unlikely (real coax is 0.60 to 0.95): check the length. | 该 VF 不太可能（实际同轴约 0.60 至 0.95）：请检查长度。 |
| The 0. stays. Type two digits, then OK. | 保留 0.。输入两位数字，然后按确定。 |
| The calibration works until you switch off, but it did not save. On H4s whose chip reports 128 KB of flash,  | 校准在关机前有效，但未能保存。对于芯片报告 128 KB 闪存的 H4， |
| The calibration works until you switch off, but it did not save. Try once more; if it fails again, please open an issue on GitHub. | 校准在关机前有效，但未能保存。请重试；若仍失败，请在 GitHub 提交问题。 |
| the console keeps 201 points of S11 and S21 | 控制台保留 S11 与 S21 各 201 点 |
| the custom range fits after the saved results | 自定义范围排在已存结果之后 |
| The end has to be above the start. | 终点必须高于起点。 |
| The far end doesn't read as a short. Check the short and press MEASURE again. | 末端未读作短路。检查短路后重新测量。 |
| The far end is loaded: disconnect the antenna or load and measure again. | 末端有负载：请断开天线或负载后重新测量。 |
| The far end reads as a short. If it should be open, there is a short (or crushed spot) at this distance. | 末端读作短路。若本应开路，则此距离处存在短路（或压伤点）。 |
| The far end reads as a short. Open it (if it is open, the cable has a fault) and press MEASURE again. | 末端读作短路。请开路（若已开路则电缆有故障）后重新测量。 |
| The H4 cannot tell less than about  | H4 无法分辨小于约  |
| The leads are still in this reading. Press MEASURE on this row to take them out. | 引线仍计入此读数。按此行的测量将其排除。 |
| The leads did not read as joined. Clip them together, or shorten them, then MEASURE. | 引线未读作并接。请夹在一起或缩短，再测量。 |
| The leads still read as joined. Part them, then press MEASURE. | 引线仍读作并接。请分开，再按测量。 |
| The parts are usually stamped O, S and L. A wrong part is caught at the next step. | 器件通常标有 O、S 和 L。下一步会检出错误器件。 |
| THE SAME WITHIN 3 dB | 3 dB 内平坦 |
| The Smith and R + jX charts and Coax Test, for when you want more than SWR. | 史密斯图、R + jX 图与同轴测试，满足超越驻波比的需求。 |
| the sweep | 超出扫描 |
| the upper flash is not guaranteed. Try once more; if it fails again, please open an issue on GitHub. | 上部闪存不作保证。请重试；若仍失败，请在 GitHub 提交问题。 |
| Theme | 主题 |
| Theme, brightness, screen orientation, jog direction, touch calibration and reference. | 主题、亮度、屏幕方向、旋钮方向、触摸校准和参考阻抗。 |
| Theme, brightness, screen orientation, jog direction, touch calibration and SD backup. | 主题、亮度、屏幕方向、旋钮方向、触摸校准和 SD 备份。 |
| This band only | 仅此波段 |
| THRU | 直通 |
| To go back to stock: power on holding the knob pressed | 恢复原厂固件：按住旋钮开机 |
| To go back to stock: power on holding the middle button | 恢复原厂固件：按住中间键开机 |
| Too high for the H4 | 超出 H4 上限 |
| Too high for this unit | 超出本机上限 |
| Too long | 过长 |
| Too long for this sweep to measure. | 超出此扫描可测长度。 |
| Too long for this sweep. Check very long runs in sections. | 超出此扫描长度。很长的线缆请分段检查。 |
| Too low: 10 kHz or more | 过低：至少 10 kHz |
| Too narrow: a range has to be 10 kHz or more. | 范围过窄：至少 10 kHz。 |
| Touch calibration | 触摸校准 |
| Touch calibration failed - try again | 触摸校准失败，请重试 |
| Touch the centre of each yellow cross | 触摸每个黄色十字的中心 |
| Try a longer cable, or check both ends. | 请换较长电缆，或检查两端。 |
| TUNE | 调谐 |
| Tune Mode | 调谐模式 |
| Two short clip leads will do. For a choke wound with two wires, join both wires together at each end.\n | 两根短鳄鱼夹即可。双线绕制的扼流圈，请在每端把两根线并接。\n |
| Type a start and an end first. | 请先输入起点和终点。 |
| Type it, then press kHz or MHz | 输入后按 kHz 或 MHz |
| Type where the sweep starts and where it ends. The range then works like a band: Antenna Check, the charts and This band only. | 输入扫描起点和终点。该范围随后如同波段：天线检查、图表和仅此波段均可用。 |
| type your own | 自行输入 |
| under  | 低于  |
| under 1.5 : 1 | 低于 1.5:1 |
| under 2 : 1 | 低于 2:1 |
| Unexpected clock crystal | 晶振频率异常 |
| Units | 单位 |
| UP | 上 |
| up to  | 最高  |
| Use the stylus or a fingernail, not a fingertip. A fingertip gives a rough calibration, and taps then land a little off. | 请用触笔或指甲，不要用指腹。指腹校准粗略，点击也会略偏。 |
| Use this range | 使用此范围 |
| USE VF | 采用 VF |
| USE VF saves the measured VF as Cable Check's custom VF. | 采用 VF 会把测得的 VF 保存为电缆检测的自定义 VF。 |
| USE VF saves this velocity factor for Cable Check. | 使用 VF 会将此速度因子保存给电缆检测。 |
| VELOCITY FACTOR | 速度因子 |
| was  | 原  |
| WIDE | 宽带 |
| WIDTH AT 3 dB | 3 dB 带宽 |
| with a fingernail or stylus. | 请用指甲或触控笔。 |
| You can also tap rows and the keys along the bottom. Tap a title with a ? for its help page.\n | 也可点击列表行和底部按键。点击带 ? 的标题打开帮助。\n |
| You need the OPEN, SHORT and LOAD from the kit. Takes about a minute, and every band in the range is then ready to measure. | 需要套件中的开路、短路和负载件。约一分钟，范围内所有波段即可测量。 |
| YouTube: Dude Tested | YouTube：Dude Tested |
| Z AT TARGET | 目标阻抗 |
| Z0 comes from the open and short readings, so it needs no VF. Most coax is 50 or 75  | Z0 由开路和短路读数得出，无需 VF。多数同轴为 50 或 75  |
| Z0 comes from the open and short readings, so it needs no VF. USE VF saves this velocity factor for Cable Check. | Z0 由开路和短路读数得出，无需 VF。使用 VF 会将此速度因子保存给电缆检测。 |
| \|Z\|  PHASE  Q | \|Z\|  相位  Q |
|  |  |
|  |  |
|   Q  |   Q  |

## 字库与重生成

- 源字体：Noto Sans SC（SIL OFL 1.1）；Debian 包 `fonts-noto-cjk` 的 `/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc`，也可用 $CJK_FONT 指定
- 常规字库 dt_cjk20：20 × 20 px 单元，1 bit/像素，行连续打包 MSB first，50 B/字，**4× 超采样**（80 px 光栅化后 BOX 降采样再阈值化，消除细笔画断裂；r3 起，字节数不变）
- 大字库 dt_cjk40：36 × 34 px 单元，153 B/字，title/huge 字体 1:1 绘制（不再 2× 拉伸 20 px 字模，消除大字锯齿）
- 字符集：**F1 目标实际可达的 497 个非 ASCII 字符**（由预处理器展开后统计，排除了 DT_S21 / DT_DEEPVNA / DT_FV3 等分支专属文案），存于 `tools/f1_live.txt`；大字 30 字存于 `tools/bigchars12.txt`（r2 补齐「上共步，未」等字后 23 → 30）
- 字库大小：dt_cjk20 24 850 B（497 × 50）+ dt_cjk40 4 590 B（30 × 153）

  ```bash
  # 常规字库：以 F1 预处理后的实际用字为准
  python3 tools/cjkfont.py NANOVNA_F_V2/dt_fonts_cjk20.c \
      --only-chars --chars "$(cat tools/f1_live.txt)"
  # 大字库：title/huge 可达的 30 字
  python3 tools/cjkfont3.py NANOVNA_F_V2/dt_fonts_cjk40.c \
      --chars "$(cat tools/bigchars12.txt)"
  make -C NANOVNA_F dipstick
  ```
