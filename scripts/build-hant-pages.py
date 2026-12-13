# -*- coding: utf-8 -*-
"""为 md/mdx 内容页生成繁体中文版本。

目前处理：
  src/content/docs/achievements.md  ->  src/content/docs/zh-Hant/achievements.md
  src/content/docs/changelog.md     ->  src/content/docs/zh-Hant/changelog.md

整篇转换是安全的：zhconv 不动 ASCII，所以 frontmatter、HTML 标签、CSS、JS 都原样保留，
只有中文字符被换成繁体（页面里的弹窗文案、提示语也会一起转，正好）。

术语用 FIX 表对齐游戏本地化的用字习惯。
"""
import pathlib
import sys

from zhconv import convert

PROJ = pathlib.Path(r'F:\wiki')
DOCS = PROJ / 'src' / 'content' / 'docs'
OUTDIR = DOCS / 'zh-Hant'

FIX = {
    '爲': '為', '着': '著', '臺': '台', '裏': '裡', '衆': '眾',
    '祕': '秘', '巖': '岩', '蹟': '跡', '賬': '帳', '檯': '台',
}

PAGES = ['achievements.md', 'changelog.md']


def to_hant(s: str) -> str:
    out = convert(s, 'zh-hant')
    for a, b in FIX.items():
        out = out.replace(a, b)
    return out


OUTDIR.mkdir(parents=True, exist_ok=True)
for name in PAGES:
    src = DOCS / name
    if not src.exists():
        print(f'跳过（不存在）: {name}')
        continue
    text = src.read_text(encoding='utf-8')
    (OUTDIR / name).write_text(to_hant(text), encoding='utf-8')
    print(f'{name} -> zh-Hant/{name}  ({len(text)} 字符)')
