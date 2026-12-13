# -*- coding: utf-8 -*-
"""通用查询：给一串中文词，输出它们在 localization.json 里的各语言文本。

用法：python scripts/lookup-zh.py "催化石碑" "金属立方"
"""
import json
import pathlib
import re
import sys

DATA = pathlib.Path(r'F:\wiki\src\data')
loc = json.loads((DATA / 'localization.json').read_text(encoding='utf-8'))
zh_index = {}
for v in loc.values():
    z = re.sub(r'<[^>]*>', '', (v.get('zh') or '')).strip()
    if z:
        zh_index.setdefault(z, v)

LANGS = ['en', 'zh-Hant', 'ja']
lines = []
for q in sys.argv[1:]:
    row = zh_index.get(q)
    if not row:
        lines.append(f'{q}\t(本地化里没有)')
        continue
    parts = [q] + [f"{L}={(row.get(L) or '').strip()}" for L in LANGS]
    lines.append('\t'.join(parts))
pathlib.Path(r'F:\wiki\.tmp\lookup-zh.txt').write_text('\n'.join(lines), encoding='utf-8')
print('done')
