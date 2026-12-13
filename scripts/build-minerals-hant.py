# -*- coding: utf-8 -*-
"""把 minerals.json 里的中文文本值批量转成繁体，输出 src/data/minerals-hant.json。

矿物页有几个字段直接是中文文本（等级「1 级」、颜色「淡红色」、
温度变化「1200°F：韧性变为 1」、获取途径里的商人名），它们在繁体页上会原样显示。
这里按**整值**转换（不是逐字），一简对多繁的情况更准，输出成「原文 -> 繁体」的映射表，
组件里查表替换即可。

商人名单独用 merchants.json 的官方译名覆盖（比转换可靠）。
"""
import json
import re
import sys
import pathlib

from zhconv import convert

PROJ = pathlib.Path(r'F:\wiki')
DATA = PROJ / 'src' / 'data'
OUT = DATA / 'minerals-hant.json'

FIX = {
    '爲': '為', '着': '著', '臺': '台', '裏': '裡', '衆': '眾',
    '祕': '秘', '巖': '岩', '蹟': '跡', '賬': '帳', '檯': '台',
}


def to_hant(s: str) -> str:
    out = convert(s, 'zh-hant')
    for a, b in FIX.items():
        out = out.replace(a, b)
    return out


minerals = json.loads((DATA / 'minerals.json').read_text(encoding='utf-8'))
merchants = json.loads((DATA / 'merchants.json').read_text(encoding='utf-8'))
m_names = {m['zh']: (m.get('names') or {}).get('zh-Hant') for m in merchants['items']}

values = set()
for m in minerals:
    for f in ('grade', 'color', 'name', 'nameEn', 'category', 'sheet'):
        v = m.get(f)
        if isinstance(v, str) and v:
            values.add(v)
    for f in ('tempChanges', 'commission', 'special'):
        for v in (m.get(f) or []):
            if isinstance(v, str) and v:
                values.add(v)
    for lic, arr in (m.get('sources') or {}).items():
        values.add(lic)
        for v in arr:
            if isinstance(v, str) and v:
                # 形如「水晶商人|铜执照」，只转前面的商人名
                values.add(v.split('|')[0])

out = {}
for v in sorted(values):
    if not re.search(r'[\u4e00-\u9fff]', v):
        continue
    out[v] = m_names.get(v) or to_hant(v)

OUT.write_text(json.dumps(out, ensure_ascii=False, indent=1, sort_keys=True) + '\n', encoding='utf-8')

changed = sum(1 for k, v in out.items() if k != v)
print(f'{OUT.name}: {len(out)} 条，其中 {changed} 条与原文不同')
