# -*- coding: utf-8 -*-
"""补全 merchants.json 里缺失的商人名多语言（按 locName 从 localization.json 取）。

build-merchants.py 生成时，带引号/逗号的长名（“茶商”卡玛拉·萨赫尼、莱因霍尔德，前跛行者）
没能匹配上，names 是空的。这里按 locName 补齐，幂等，已有值不覆盖。
"""
import json
import pathlib

DATA = pathlib.Path(r'F:\wiki\src\data')
LOC = json.loads((DATA / 'localization.json').read_text(encoding='utf-8'))
P = DATA / 'merchants.json'
m = json.loads(P.read_text(encoding='utf-8'))
LANGS = ['en', 'zh-Hant', 'ja', 'ko', 'de', 'fr', 'es', 'ru', 'pt-BR']

fixed = []
for x in m['items']:
    key = x.get('locName')
    if not key or key not in LOC:
        continue
    row = LOC[key]
    names = x.setdefault('names', {})
    before = dict(names)
    for L in LANGS:
        v = (row.get(L) or '').strip()
        if v and not names.get(L):
            names[L] = v
    if names != before:
        fixed.append(x['zh'])

P.write_text(json.dumps(m, ensure_ascii=False, indent=1) + '\n', encoding='utf-8')
print(f'补全 {len(fixed)} 个商人名: ' + ', '.join(fixed))
