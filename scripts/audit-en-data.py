# -*- coding: utf-8 -*-
"""盘点英文（en）缺口的构成：哪些字段是数字、哪些能从 locres 取、哪些得自己翻。

主要看矿物表：颜色、温度变化、效果、来源。
"""
import json
import re
import sys
import pathlib
from collections import Counter

DATA = pathlib.Path(r'F:\wiki\src\data')


def load(n):
    return json.loads((DATA / n).read_text(encoding='utf-8'))


mins = load('minerals.json')
mi18n = load('minerals-i18n.json')

lines = []
def out(s=''):
    lines.append(s)

out(f'矿物 {len(mins)} 条')
out(f"  names.en 覆盖: {sum(1 for m in mi18n['minerals'] if (m.get('names') or {}).get('en'))}/{len(mi18n['minerals'])}")
out(f"  categories.en: {sum(1 for v in mi18n['categories'].values() if v.get('en'))}/{len(mi18n['categories'])}")

# 效果
effs = Counter(m.get('effect') for m in mins if m.get('effect'))
eff_data = mi18n.get('effects') or {}
missing_eff = [e for e in effs if not ((eff_data.get(e) or {}).get('en') if isinstance(eff_data, dict) else None)]
out(f'\n效果名 {len(effs)} 种，缺 en 的 {len(missing_eff)} 个: {missing_eff}')

# 颜色
colors = Counter(m.get('color') for m in mins if m.get('color'))
out(f'\n颜色词 {len(colors)} 种:')
out('  ' + ' | '.join(f'{c}({n})' for c, n in colors.most_common()))

# 温度描述
temps = Counter()
for m in mins:
    for t in (m.get('tempChanges') or []):
        temps[re.sub(r'\d+(\.\d+)?', 'N', t)] += 1
out(f'\n温度描述模式 {len(temps)} 种:')
for t, n in temps.most_common():
    out(f'  {t}  x{n}')

pathlib.Path(r'F:\wiki\.tmp\en-data.txt').write_text('\n'.join(lines), encoding='utf-8')
print('written')
