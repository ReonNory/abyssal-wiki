# -*- coding: utf-8 -*-
"""给 relics.ts 各语言块补 specialNoAttr（幂等）。"""
import pathlib
import re

P = pathlib.Path(r'F:\wiki\src\i18n\relics.ts')
src = P.read_text(encoding='utf-8')

VALUES = {
    'ja': '特殊／属性なし',
    'ko': '특수／속성 없음',
    'de': 'Besonders / kein Attribut',
    'fr': 'Spécial / sans attribut',
    'es': 'Especial / sin atributo',
    'ru': 'Особое / без параметра',
    'pt-BR': 'Especial / sem atributo',
}

for lang, val in VALUES.items():
    m = re.search(r"^\t'?" + re.escape(lang) + r"'?:\s*\{", src, re.M)
    if not m:
        print(f'{lang}: 找不到块')
        continue
    start = m.end()
    nm = re.search(r"^\t\tnoAttr: '[^']*',\s*$", src[start:], re.M)
    if not nm:
        print(f'{lang}: 找不到 noAttr')
        continue
    end = start + nm.end()
    if 'specialNoAttr' in src[end:end + 120]:
        print(f'{lang}: 已有，跳过')
        continue
    src = src[:end] + f"\n\t\tspecialNoAttr: '{val}'," + src[end:]
    print(f'{lang}: 已补')

P.write_text(src, encoding='utf-8')
print('done')
