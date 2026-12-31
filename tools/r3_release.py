#!/usr/bin/env python3
"""Publish the r3 release: tag v0.2.1-zh_CN-r3 + the r3 .bin asset."""
import urllib.request, json, os

# A GitHub OAuth token with repo scope. Set GH_TOKEN, or put the token in a
# .github_token file at the top of the repository (gitignored, so it is not
# published and secret scanning does not block the push).
TOK = os.environ.get('GH_TOKEN', '')
if not TOK:
    _f = os.path.join(os.path.dirname(os.path.abspath(__file__)), os.pardir, '.github_token')
    if os.path.exists(_f):
        TOK = open(_f).read().strip()
if not TOK:
    raise SystemExit('r3_release: set GH_TOKEN or write .github_token')

R = 'yqkdadsl/NanoVNA-DipStick-F-zh_CN'
SHA = '21124909039c9b86f189f2925e1e1bfdb45e17841bdd87972abb2d1911db4181'
BIN = os.path.join(os.path.dirname(os.path.abspath(__file__)), os.pardir,
                   'NANOVNA_F/build/NanoVNA-F_DipStick-V0.2.1-zh.bin')


def req(u, m='GET', d=None, accept=None):
    h = {'Authorization': 'Bearer ' + TOK, 'Accept': accept or 'application/vnd.github+json',
         'User-Agent': 'wb', 'Content-Type': 'application/json'}
    r = urllib.request.Request(u, method=m, headers=h)
    if d is not None:
        d = json.dumps(d).encode()
    return urllib.request.urlopen(r)


BODY = """简体中文版固件 **r3**（162 848 B），基于上游 **f-0.2.1-test1**
（含 Issue #52 校准件误报修复），**已实机刷入原版 NanoVNA-F**。

下载后核对 SHA-256（应等于 `%s`）：

```sh
# Linux / macOS
sha256sum NanoVNA-F_DipStick-V0.2.1-zh-r3.bin
# Windows PowerShell
Get-FileHash NanoVNA-F_DipStick-V0.2.1-zh-r3.bin -Algorithm SHA256
```

## r3 修了什么

**1. 换行劈字（实机 6 张图都拍到了）**

段落换行处出现孤立的 `?`，真正的汉字被劈成两半 —— 比 / 末 / 合 / 宽 / 西 / 查，
句号还被甩到下一行行首。根因是 `wrap()` 的行缓冲只有 64 B，而它的断点探测走
`cjk_next_break()`：连续汉字串内部没有合法断点，于是整段被按 63 B 定长切块，
块界正好落在 3 字节 UTF-8 汉字的中间。

- 缓冲扩到 **192 B**（`wrap()` 与 `wrap_lines()` 同步改，否则测得的高度与画出的
  文本会不一致，段落会跑出屏幕）。
- 填充改为**逐字符贪心** —— 这是唯一能填满汉字行的规则。
- **禁则处理**（禁則処理）作为填充之上的约束而非事后修补：行可以带上一个
  「不得开行」的标点，并在行尾回缩到闭括号串，于是下一行不会以标点开头。
- 新增 `tools/test_wrap.c`：在主机上编译真实字模表与真实宽度算法，检查固件画出
  的每一段中文 —— 每行合法 UTF-8、不超容器宽、不以标点开头、不丢字不重字。

**2. 两处误翻**

- 主菜单 / 高级 / 分组右下角的软键 `OPEN`：「开路」→ **「打开」**。
  它打开的是这一屏，不是校准件；校准与电缆里的 `OPEN` 仍是「开路」。
- `07 校准` 右侧表示「已校准且正常」的 `OK`：「确定」→ **「正常」**。
  「确定」留给按键与确认提示。

**3. 阅读舒适度**

- `cjkfont.py` 超采样 2× → **4×**（80 px 光栅化后 BOX 降采样再阈值化），
  落在两像素中心之间的笔画按覆盖率计入。**字节数零增加**。
- 正文段落行高 18 → **20 px**（正文字高 17 px，18 只留 1 px 行距）。
  帮助页、菜单备注与关于页都按实测高度自行排版并各自守边界。

## 门禁

```
NanoVNA-F size gate: 162848 bytes <= 163840 (160 KB), 992 bytes free
check_chars: OK (497 chars in dt_cjk20, 30 in dt_cjk40; 497 body / 22 big characters needed, all covered)
```

> 注：GitHub 把 162 848 B 四舍五入显示为 159 KB，与「160 KB = 163 840 B」上限
> 不矛盾，以字节数为准。

r2 的固件保留在上一版 Release 里，可对比刷写。
""" % SHA

# ---- release ----
rels = json.load(req('https://api.github.com/repos/%s/releases?per_page=20' % R))
target = next((r for r in rels if r['tag_name'] == 'v0.2.1-zh_CN-r3'), None)
if target is None:
    # the tag may already exist (a previous run of this script): create it only if missing
    refs = [t['ref'] for t in json.load(req('https://api.github.com/repos/%s/git/refs/tags' % R))]
    if 'refs/tags/v0.2.1-zh_CN-r3' not in refs:
        head = json.load(req('https://api.github.com/repos/%s/git/ref/heads/main' % R))
        json.load(req('https://api.github.com/repos/%s/git/refs' % R, 'POST', {
            'ref': 'refs/tags/v0.2.1-zh_CN-r3', 'sha': head['object']['sha']}))
        print('tag v0.2.1-zh_CN-r3 ->', head['object']['sha'][:7])
    target = json.load(req('https://api.github.com/repos/%s/releases' % R, 'POST', {
        'tag_name': 'v0.2.1-zh_CN-r3',
        'name': 'v0.2.1-zh_CN-r3 — 换行劈字修复 + 禁则处理',
        'body': BODY,
        'draft': False, 'prerelease': False}))
    print('created', target['tag_name'], target['id'])
else:
    target = json.load(req('https://api.github.com/repos/%s/releases/%d' % (R, target['id']),
                           'PATCH', {'name': 'v0.2.1-zh_CN-r3 — 换行劈字修复 + 禁则处理',
                                     'body': BODY}))
    print('updated', target['tag_name'], target['id'])

# ---- asset ----
name = 'NanoVNA-F_DipStick-V0.2.1-zh-r3.bin'
up = 'https://api.github.com/repos/%s/releases/%d/assets?name=%s' % (R, target['id'], name)
have = [a for a in json.load(req(up)) if a['name'] == name]
if have:
    a = json.load(req('https://api.github.com/repos/%s/releases/assets/%d' % (R, have[0]['id']),
                      'PATCH', {'label': name}))
    print('asset replaced', a['id'], a['size'])
else:
    with open(BIN, 'rb') as fh:
        data = fh.read()
    r = urllib.request.Request(
        'https://uploads.github.com/repos/%s/releases/%d/assets?name=%s' % (R, target['id'], name),
        data=data, method='POST',
        headers={'Authorization': 'Bearer ' + TOK,
                 'Accept': 'application/vnd.github+json',
                 'Content-Type': 'application/octet-stream',
                 'User-Agent': 'wb', 'Content-Length': str(len(data))})
    a = json.load(urllib.request.urlopen(r))
    print('asset uploaded', a['id'], a['size'])

print('release url:', target['html_url'])
print('asset url:', a['browser_download_url'])