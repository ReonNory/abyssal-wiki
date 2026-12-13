# -*- coding: utf-8 -*-
"""列出 hunter-deep.json 里的 note（我们写的注解）。"""
import json
import pathlib

DATA = pathlib.Path(r'F:\wiki\src\data')
h = json.loads((DATA / 'hunter-deep.json').read_text(encoding='utf-8'))
lines = []
for s in h.get('specials', []):
    n = (s.get('note') or '').strip()
    if n:
        lines.append(f"{s.get('name')}\t{n}")
pathlib.Path(r'F:\wiki\.tmp\hunter-notes.txt').write_text('\n'.join(lines) or '(无)', encoding='utf-8')
print(len(lines))
