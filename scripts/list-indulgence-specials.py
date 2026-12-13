# -*- coding: utf-8 -*-
"""列出嗜好品的 special 值与 effects 里的特殊 value，供翻译。"""
import json
import pathlib

DATA = pathlib.Path(r'F:\wiki\src\data')
d = json.loads((DATA / 'indulgences.json').read_text(encoding='utf-8'))

specials = sorted({x.get('special') for x in d if x.get('special')})
values = set()
for x in d:
    for e in (x.get('effects') or []):
        v = (e.get('value') or '').strip()
        if v and any('\u4e00' <= c <= '\u9fff' for c in v):
            values.add(v)

lines = ['special 值:'] + ['  ' + s for s in specials]
lines.append('')
lines.append('含汉字的 value:')
lines.extend(['  ' + v for v in sorted(values)])
pathlib.Path(r'F:\wiki\.tmp\indulgence-specials.txt').write_text('\n'.join(lines), encoding='utf-8')
print('done')
