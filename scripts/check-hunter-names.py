# -*- coding: utf-8 -*-
"""检查 hunter-i18n.json 里特殊线索的名称覆盖情况。"""
import json
import pathlib

DATA = pathlib.Path(r'F:\wiki\src\data')
h = json.loads((DATA / 'hunter-i18n.json').read_text(encoding='utf-8'))
LANGS = ['en', 'zh-Hant', 'ja', 'ko', 'de', 'fr', 'es', 'ru', 'pt-BR']

lines = []
for i, s in enumerate(h['specials']):
    zh = s.get('nameZh') or s.get('zh')
    names = s.get('names') or {}
    miss = [L for L in LANGS if not (names.get(L) or '').strip()]
    if miss:
        lines.append(f"[{i}] {zh}  缺: {miss}  现有 en={names.get('en')!r}")
pathlib.Path(r'F:\wiki\.tmp\hunter-names.txt').write_text('\n'.join(lines) or '全部齐全', encoding='utf-8')
print('done')
