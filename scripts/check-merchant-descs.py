# -*- coding: utf-8 -*-
"""查 15 条商人描述在游戏本地化里有没有官方英文/繁中，列出缺口。"""
import json
import pathlib
import re

DATA = pathlib.Path(r'F:\wiki\src\data')
loc = json.loads((DATA / 'localization.json').read_text(encoding='utf-8'))
m = json.loads((DATA / 'merchants.json').read_text(encoding='utf-8'))

WRAPPERS = '\u201c\u201d"\u300c\u300d\u300e\u300f\u2018\u2019\''


def norm(s):
    if not s:
        return ''
    s = re.sub(r'<[^>]*>', '', s)
    s = s.replace('\\r\\n', '\n').replace('\\n', '\n').replace('\r\n', '\n').replace('\r', '\n')
    s = re.sub(r'[ \t]*\n[ \t\n]*', '\n', s)
    return s.strip().strip(WRAPPERS).strip()


zh_index = {}
for v in loc.values():
    z = norm(v.get('zh') or '')
    if z:
        zh_index.setdefault(z, v)

lines = []
hit = 0
for x in m['items']:
    d = (x.get('descZh') or '').strip()
    if not d:
        continue
    row = zh_index.get(norm(d))
    if row:
        hit += 1
        lines.append(f"== {x['zh']}  [本地化命中]")
        lines.append('  EN: ' + (row.get('en') or '').strip()[:200])
        lines.append('  HANT: ' + (row.get('zh-Hant') or '').strip()[:120])
    else:
        lines.append(f"== {x['zh']}  [需手翻]")
        lines.append('  ZH: ' + d.replace('\n', ' ⏎ ')[:200])

lines.insert(0, f'15 条描述中，本地化命中 {hit} 条')
pathlib.Path(r'F:\wiki\.tmp\merchant-desc-check.txt').write_text('\n'.join(lines), encoding='utf-8')
print('命中', hit)
