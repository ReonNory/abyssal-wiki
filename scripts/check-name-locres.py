# -*- coding: utf-8 -*-
"""查指定 locName 的十语言文本，用于补商人名的缺口。"""
import json
import pathlib

DATA = pathlib.Path(r'F:\wiki\src\data')
loc = json.loads((DATA / 'localization.json').read_text(encoding='utf-8'))
LANGS = ['zh', 'en', 'zh-Hant', 'ja', 'ko', 'de', 'fr', 'es', 'ru', 'pt-BR']
KEYS = ['/547180CB4B4BF390E4AF0CA1489F23F0', '/186497388B4985EA7BAD1FBBFAD5EF14']

lines = []
for k in KEYS:
    row = loc.get(k)
    if not row:
        lines.append(f'{k}: 不在 localization.json 里')
        continue
    lines.append(f'== {k}')
    for L in LANGS:
        lines.append(f'  {L:8s} {(row.get(L) or "").strip()}')
pathlib.Path(r'F:\wiki\.tmp\names-locres.txt').write_text('\n'.join(lines), encoding='utf-8')
print('done')
