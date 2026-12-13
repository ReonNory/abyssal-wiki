# -*- coding: utf-8 -*-
"""收集嗜好品/工具里出现的属性名，查它们的官方英文，生成 src/data/attrs-i18n.json。

这些属性名（饰品售价、矿潮与矿荒预报天数…）与矿物效果名不是同一套，
locres 里能查到就取官方译名，查不到的手写。
"""
import json
import pathlib
import re

DATA = pathlib.Path(r'F:\wiki\src\data')
LOC = json.loads((DATA / 'localization.json').read_text(encoding='utf-8'))

# 手写兜底（游戏里查不到或查到的不是我们要的意思时用）
MANUAL = {
    '饰品售价': 'Jewellery Sale Price',
    '矿石售价': 'Ore Sale Price',
    '全局售价': 'Overall Sale Price',
    '委托声望': 'Commission Reputation',
    '矿潮与矿荒预报天数': 'Ore Tide & Famine Forecast Days',
    '矿石收购偏好预报天数': 'Ore Buyer Preference Forecast Days',
    '刻面完成加分': 'Facet Completion Score Bonus',
    '综合破坏效率': 'Overall Break Efficiency',
    '矿石工具加工范围': 'Ore Tool Processing Range',
    '矿石工具使用速度': 'Ore Tool Use Speed',
    '矿石鉴定速度': 'Ore Appraisal Speed',
    '觉知污染抗性': 'Awareness Taint Resistance',
    '觉知上限': 'Max Awareness',
    '经验获取速度': 'Experience Gain Rate',
    '工具耐久节约概率': 'Tool Durability Saving Chance',
    '消耗品使用节约概率': 'Chance to Save Consumables on Use',
    '加工耗时': 'Processing Time',
    '精力上限': 'Max Stamina',
    '血量上限': 'Max Health',
    '觉知条直接上涨一个档位': 'The Awareness bar rises by one full segment',
}

zh_index = {}
for v in LOC.values():
    z = re.sub(r'<[^>]*>', '', (v.get('zh') or '')).strip()
    if z:
        zh_index.setdefault(z, v)

attrs = set()
for f in ('indulgences.json', 'tools.json'):
    p = DATA / f
    if not p.exists():
        continue
    for it in json.loads(p.read_text(encoding='utf-8')):
        for e in (it.get('effects') or it.get('attrs') or []):
            a = e.get('attr') or e.get('k')
            if a:
                attrs.add(a)

out = {}
for a in sorted(attrs):
    row = {}
    loc_row = zh_index.get(a)
    for L in ('en', 'zh-Hant'):
        if loc_row and (loc_row.get(L) or '').strip():
            row[L] = re.sub(r'<[^>]*>', '', loc_row[L]).strip()
    if a in MANUAL and not row.get('en'):
        row['en'] = MANUAL[a]
    out[a] = row

(DATA / 'attrs-i18n.json').write_text(
    json.dumps(out, ensure_ascii=False, indent=1, sort_keys=True) + '\n', encoding='utf-8')

lines = [f'attrs-i18n.json: {len(out)} 个属性名']
for a, r in out.items():
    lines.append(f"  {a:22s} en={r.get('en') or '(缺)'}  hant={r.get('zh-Hant') or '(缺)'}")
pathlib.Path(r'F:\wiki\_attrs_i18n.txt').write_text('\n'.join(lines), encoding='utf-8')
print('done')
