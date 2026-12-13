# -*- coding: utf-8 -*-
"""统计商人名的多语言覆盖，列出缺英文的。"""
import json
import pathlib

DATA = pathlib.Path(r'F:\wiki\src\data')
m = json.loads((DATA / 'merchants.json').read_text(encoding='utf-8'))
items = m['items']
LANGS = ['en', 'zh-Hant', 'ja', 'ko', 'de', 'fr', 'es', 'ru', 'pt-BR']

lines = []
for L in LANGS:
    n = sum(1 for x in items if (x.get('names') or {}).get(L))
    lines.append(f'{L}: {n}/{len(items)}')
lines.append('')
lines.append('缺 en 的:')
for x in items:
    if not (x.get('names') or {}).get('en'):
        lines.append(f"  {x['zh']}   locName={x.get('locName')}")
pathlib.Path(r'F:\wiki\.tmp\merch-names.txt').write_text('\n'.join(lines), encoding='utf-8')
print('done')
