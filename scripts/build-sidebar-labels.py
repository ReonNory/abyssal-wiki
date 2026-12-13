# -*- coding: utf-8 -*-
"""生成侧边栏标签的繁体中文（zh-Hant）映射。

侧边栏写在 astro.config.mjs 里，只有 en 有 translations，其余语言回退中文。
这里把所有 label 的 zh-Hant 一次性算出来，输出 src/data/sidebar-labels.json，
由 astro.config.mjs 在定义完 sidebar 后统一套上去（见那边的 addHant）。

取词优先级：
  1. 游戏本地化里能对上的官方译名（localization.json 的 zh → zh-Hant）
  2. 商人的名字直接取 merchants.json 的 names.zh-Hant（权威）
  3. 都查不到就用 zhconv 转，并按游戏用字习惯修正（見 FIX）
"""
import json
import re
import sys
import pathlib

from zhconv import convert

PROJ = pathlib.Path(r'F:\wiki')
DATA = PROJ / 'src' / 'data'
CFG = PROJ / 'astro.config.mjs'
OUT = DATA / 'sidebar-labels.json'

# 游戏用字习惯：zhconv 默认给的字形和游戏本地化不一致的那些
FIX = {
    '爲': '為', '着': '著', '臺': '台', '裏': '裡', '衆': '眾',
    '祕': '秘', '巖': '岩', '蹟': '跡', '賬': '帳', '檯': '台',
}


def to_hant(s: str) -> str:
    out = convert(s, 'zh-hant')
    for a, b in FIX.items():
        out = out.replace(a, b)
    return out


loc = json.loads((DATA / 'localization.json').read_text(encoding='utf-8'))
# 中文原文 -> zh-Hant（只收长度合理的短词，避免撞到长句子）
zh_map = {}
for v in loc.values():
    z = (v.get('zh') or '').strip()
    h = (v.get('zh-Hant') or '').strip()
    if z and h and len(z) <= 12 and z not in zh_map:
        zh_map[z] = h

merchants = json.loads((DATA / 'merchants.json').read_text(encoding='utf-8'))
m_names = {m['zh']: (m.get('names') or {}).get('zh-Hant') for m in merchants['items']}
m_names_en = {m['zh']: (m.get('names') or {}).get('en') for m in merchants['items']}

# 从 astro.config.mjs 里抓所有字面量 label
src = CFG.read_text(encoding='utf-8')
labels = []
for m in re.finditer(r"label:\s*'([^']+)'", src):
    t = m.group(1)
    if t not in labels:
        labels.append(t)

# 矿物分类的 label 是运行时从 MINERAL_CATEGORIES 生成的（label: c.zh），
# 从配置文本里抓不到，这里单独从分类表补进来
mi18n = json.loads((DATA / 'minerals-i18n.json').read_text(encoding='utf-8'))
for zh in (mi18n.get('categories') or {}):
    if zh not in labels:
        labels.append(zh)

result = {}
by_source = {'locres': 0, 'merchant': 0, 'category': 0, 'convert': 0}
cats = mi18n.get('categories') or {}
for zh in labels:
    row = {}
    if zh in m_names and m_names[zh]:
        row['zh-Hant'] = m_names[zh]
        by_source['merchant'] += 1
    elif (cats.get(zh) or {}).get('zh-Hant'):
        row['zh-Hant'] = cats[zh]['zh-Hant']
        by_source['category'] += 1
    elif zh in zh_map:
        row['zh-Hant'] = zh_map[zh]
        by_source['locres'] += 1
    else:
        row['zh-Hant'] = to_hant(zh)
        by_source['convert'] += 1
    # 英文：商人名和矿物分类有官方译名，其余交给 astro.config.mjs 里手写的 translations.en
    en = (m_names_en or {}).get(zh) or ((cats.get(zh) or {}).get('en'))
    if en:
        row['en'] = en
    result[zh] = row

OUT.write_text(json.dumps(result, ensure_ascii=False, indent=1, sort_keys=True) + '\n', encoding='utf-8')

lines = [f'共 {len(labels)} 个 label -> {OUT.name}',
         f'  取官方本地化 {by_source["locres"]} 个',
         f'  取商人名 {by_source["merchant"]} 个',
         f'  取矿物分类 {by_source["category"]} 个',
         f'  zhconv 转换 {by_source["convert"]} 个',
         '']
for zh in labels:
    tag = '官方' if result[zh] != to_hant(zh) else '转换'
    lines.append(f'  [{tag}] {zh}  ->  {result[zh]}')
(PROJ / '_sidebar_labels.txt').write_text('\n'.join(lines), encoding='utf-8')
print('done')
