# -*- coding: utf-8 -*-
"""给 faceting.ts 各语言块补 faceNum / shapeNames（幂等）。"""
import pathlib
import re

P = pathlib.Path(r'F:\wiki\src\i18n\faceting.ts')
src = P.read_text(encoding='utf-8')

DATA = {
    'ko': {'faceNum': '면 수', 'shapes': {'方形类': '사각형', '圆形': '원형', '异形': '이형'}},
    'de': {'faceNum': 'Facetten', 'shapes': {'方形类': 'Quadratisch', '圆形': 'Rund', '异形': 'Unregelmäßig'}},
    'fr': {'faceNum': 'Facettes', 'shapes': {'方形类': 'Carré', '圆形': 'Rond', '异形': 'Irrégulier'}},
    'es': {'faceNum': 'Facetas', 'shapes': {'方形类': 'Cuadrado', '圆形': 'Redondo', '异形': 'Irregular'}},
    'ru': {'faceNum': 'Грани', 'shapes': {'方形类': 'Квадратные', '圆形': 'Круглые', '异形': 'Неправильные'}},
    'pt-BR': {'faceNum': 'Facetas', 'shapes': {'方形类': 'Quadrado', '圆形': 'Redondo', '异形': 'Irregular'}},
}

for lang, d in DATA.items():
    # 定位该语言块里 cutCols 那一行（每个语言块只出现一次 cutCols）
    m = re.search(r"^(\t'?" + re.escape(lang) + r"'?:\s*\{)", src, re.M)
    if not m:
        print(f'{lang}: 找不到语言块')
        continue
    start = m.end()
    # 找块内的 cutCols 行
    cm = re.search(r"^\t\tcutCols: \{[^}]*\},\s*$", src[start:], re.M)
    if not cm:
        print(f'{lang}: 块内找不到 cutCols')
        continue
    line_end = start + cm.end()
    # 已经补过就跳过
    nxt = src[line_end:line_end + 200]
    if 'faceNum:' in nxt:
        print(f'{lang}: 已有 faceNum，跳过')
        continue
    shapes = ', '.join(f"{k}: '{v}'" for k, v in d['shapes'].items())
    add = f"\n\t\tfaceNum: '{d['faceNum']}',\n\t\tshapeNames: {{ {shapes} }},"
    src = src[:line_end] + add + src[line_end:]
    print(f'{lang}: 已补')

P.write_text(src, encoding='utf-8')
print('done')
