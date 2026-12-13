# -*- coding: utf-8 -*-
"""检查「页面实际渲染的文字」有没有超出字体子集。

collect-chars.py 会把数据文件里的术语也算进去，导致误报上千个缺字。
这里改成只扫 dist 里的 HTML：去掉 script/style/注释和标签，只统计真正会显示的字。
"""
import re, sys, pathlib, collections
from fontTools.ttLib import TTFont

sys.stdout.reconfigure(encoding='utf-8')

DIST = pathlib.Path(r'F:\wiki\dist')
FONT = pathlib.Path(r'F:\wiki\public\fonts\SourceHanSerifCN-Regular.woff2')

# 字体只管中文；其他语言页面用各自的字形，不在检查范围内
LANG_DIRS = {'en', 'zh-Hant', 'ja', 'ko', 'de', 'fr', 'es', 'ru', 'pt-BR'}

TAG = re.compile(r'<[^>]+>')
DROP = re.compile(r'<(script|style)\b.*?</\1>', re.S | re.I)
COMMENT = re.compile(r'<!--.*?-->', re.S)


def visible_text(html: str) -> str:
    html = COMMENT.sub(' ', html)
    html = DROP.sub(' ', html)
    return TAG.sub(' ', html)


def main():
    chars = collections.Counter()
    pages = 0
    for p in DIST.rglob('*.html'):
        rel = p.relative_to(DIST)
        if rel.parts and rel.parts[0] in LANG_DIRS:
            continue
        txt = visible_text(p.read_text(encoding='utf-8', errors='ignore'))
        chars.update(txt)
        pages += 1

    cmap = set(TTFont(FONT).getBestCmap().keys())
    missing = {c: n for c, n in chars.items() if ord(c) not in cmap and ord(c) > 0x7f}
    # 常见标点/空白不算问题
    ignore = set('　\u3000\u200b\ufeff“”‘’—…·')
    missing = {c: n for c, n in missing.items() if c not in ignore and not c.isspace()}

    print(f'扫描 {pages} 个 HTML，页面可见字符 {len(chars)} 个（去重）')
    print(f'字体子集大小 {len(cmap)}')
    print(f'缺字 {len(missing)} 个')
    for c, n in sorted(missing.items(), key=lambda x: -x[1])[:120]:
        print(f'  {c}  U+{ord(c):04X}  出现 {n} 次')


if __name__ == '__main__':
    main()
