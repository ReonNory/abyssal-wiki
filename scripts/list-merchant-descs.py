# -*- coding: utf-8 -*-
"""列出商人的中文描述，供翻译用。"""
import json
import pathlib

DATA = pathlib.Path(r'F:\wiki\src\data')
m = json.loads((DATA / 'merchants.json').read_text(encoding='utf-8'))

lines = []
for x in m['items']:
    d = (x.get('descZh') or '').strip()
    lines.append(f"{x['zh']}\t{d if d else '(空)'}")

out = pathlib.Path(r'F:\wiki\.tmp\merchant-descs.txt')
out.write_text('\n'.join(lines), encoding='utf-8')
print('条数', len(lines), '有描述', sum(1 for x in m['items'] if (x.get('descZh') or '').strip()))
