# -*- coding: utf-8 -*-
"""盘点各组件里内联的多语言 UI 表覆盖了哪些语言。"""
import re
import pathlib

COMP = pathlib.Path(r'F:\wiki\src\components')
LANGS = ['en', 'zh-Hant', 'ja', 'ko', 'de', 'fr', 'es', 'ru', 'pt-BR']

lines = []
for f in sorted(COMP.glob('*.astro')):
    src = f.read_text(encoding='utf-8')
    # 找形如 'zh-CN': {  或  ja: {  的语言块（缩进不限，前面不能是 label:）
    found = set()
    for m in re.finditer(r"^\s{0,3}'?([A-Za-z-]{2,7})'?:\s*\{\s*$", src, re.M):
        k = m.group(1)
        if k in LANGS or k == 'zh-CN':
            if k == 'zh-CN':
                continue
            found.add(k)
    if not found:
        continue
    missing = [L for L in LANGS if L not in found]
    lines.append(f'{f.name:26s} 有 {len(found):2d} 种语言' + (f'  缺: {", ".join(missing)}' if missing else '  全齐'))

pathlib.Path(r'F:\wiki\_component_langs.txt').write_text('\n'.join(lines), encoding='utf-8')
print('done')
