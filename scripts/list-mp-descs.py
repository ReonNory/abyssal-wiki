# -*- coding: utf-8 -*-
"""列出 merchant-pages.json 里的中文文本（descZh / quests），和 merchants.json 对照。"""
import json
import pathlib

DATA = pathlib.Path(r'F:\wiki\src\data')
mp = json.loads((DATA / 'merchant-pages.json').read_text(encoding='utf-8'))
m = json.loads((DATA / 'merchants.json').read_text(encoding='utf-8'))
mz = {x['zh']: x for x in m['items']}

lines = []
for k, v in mp.items():
    d = (v.get('descZh') or '').strip()
    if not d:
        continue
    same = d == (mz.get(k, {}).get('descZh') or '').strip()
    lines.append(f"== {k}   与 merchants.json 一致: {same}")
    lines.append('  ' + d.replace('\n', ' ⏎ ')[:160])
    qs = v.get('quests') or []
    if qs:
        for q in qs:
            lines.append('  [quest] ' + json.dumps(q, ensure_ascii=False)[:160])
pathlib.Path(r'F:\wiki\.tmp\mp-descs.txt').write_text('\n'.join(lines), encoding='utf-8')
print('done')
