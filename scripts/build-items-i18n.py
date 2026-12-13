# -*- coding: utf-8 -*-
"""生成商人详情页里「物品」的多语言名称/描述（src/data/items-i18n.json）。

来源：
  tools.json / indulgences.json / books.json  有 locName / locDesc，直接查 localization.json
  consumables.json / blueprints.json          没有 locName，只能用 zhconv 转繁体，英文留空（回退中文）

输出结构：
  { "物品中文名": { "names": {lang: ...}, "descs": {lang: ...} } }
组件里按中文名查，查不到就显示原文。
"""
import json
import pathlib
import re

from zhconv import convert

PROJ = pathlib.Path(r'F:\wiki')
DATA = PROJ / 'src' / 'data'
OUT = DATA / 'items-i18n.json'

LANGS = ['en', 'zh-Hant', 'ja', 'ko', 'de', 'fr', 'es', 'ru', 'pt-BR']
FIX = {'爲': '為', '着': '著', '臺': '台', '裏': '裡', '衆': '眾',
       '祕': '秘', '巖': '岩', '蹟': '跡', '賬': '帳', '檯': '台'}


def to_hant(s: str) -> str:
    out = convert(s, 'zh-hant')
    for a, b in FIX.items():
        out = out.replace(a, b)
    return out


loc = json.loads((DATA / 'localization.json').read_text(encoding='utf-8'))

# 消耗品和图纸（consumables/blueprints）没有 locName，只能手写英文。
# 名称有规律（锯条 / 燃料罐 / 透照仪核心 / 图纸），描述总共只有 18 种。
NAME_EN = {
    '刚玉锯条': 'Corundum Saw Blade', '铁锯条': 'Iron Saw Blade',
    '黑金刚锯条': 'Black Diamond Saw Blade', '钢锯条': 'Steel Saw Blade',
    '金刚石锯条': 'Diamond Saw Blade', '大师锯条': 'Master Saw Blade',
    '精钢锯条': 'Fine Steel Saw Blade',
    '燃料罐': 'Fuel Canister', '高温燃料罐': 'High-Temperature Fuel Canister',
    '扩容燃料罐': 'Expanded Fuel Canister',
    '扩容高温燃料罐': 'Expanded High-Temperature Fuel Canister',
    '透照仪核心-颜色': 'Fluoroscope Core - Color',
    '透照仪核心-破损度': 'Fluoroscope Core - Damage',
    '透照仪核心-品质': 'Fluoroscope Core - Quality',
    '透照仪核心-矿物类型': 'Fluoroscope Core - Mineral Type',
    '抑制剂液罐': 'Inhibitor Canister', '酸液罐': 'Acid Canister',
    '普通修补脂罐': 'Basic Repair Grease Canister',
    '修补脂罐': 'Repair Grease Canister',
    '腐化接种针': 'Corruption Inoculation Needle',
    '安全炸药': 'Safety Dynamite', '炸药': 'Dynamite',
}

# 描述用「子串命中」，避开数据里的换行差异
DESC_EN = {
    '与燃料喷枪配套的燃料罐': 'A fuel canister for the fuel spray gun; once loaded it keeps the torch heating ore continuously.',
    '兼顾硬度与寿命的锯条': 'A saw blade balancing hardness and lifespan; suited to working rock.',
    '刃口嵌着刚玉砂的锯条': 'A saw blade with corundum grit set into the edge; cuts high-hardness gems but wears quickly.',
    '刃口嵌着金刚石的锯条': 'A saw blade with diamond set into the edge; wears quickly.',
    '刃口嵌着黑金刚碎粒': 'A saw blade edged with black diamond grit; almost nothing it cannot cut, and it wears quickly.',
    '反复锻打的精钢锯条': 'A repeatedly forged fine steel blade; cuts nearly all rock and lasts a long time.',
    '显示矿石内部的品质分布': 'Shows the quality distribution inside the ore.',
    '显示矿石内部的矿物类型': 'Shows the mineral type inside the ore.',
    '显示矿石内部的破损度分布': 'Shows the damage distribution inside the ore.',
    '显示矿石内部的颜色分布': 'Shows the color distribution inside the ore.',
    '没有缺点的终极切割方案': 'The ultimate cutting plan, with no drawbacks.',
    '其中存储的酸液': 'A canister for the liquid sprayer. The acid inside can treat minerals with weak acid resistance.',
    '能抑制腐化的扩散': 'A canister for the liquid sprayer. It suppresses the spread of corruption but cannot reverse it.',
    '用于注射器': 'Used with the syringe.',
    '将种子注入矿石': 'Used with the brass piercer. Injects seeds into ore, leaving corruption that keeps spreading.',
    '耐用的普通锯条': 'A durable standard saw blade; suited to low-hardness rock.',
    '选用以生体组织为主的原矿': 'Holding the blueprint lets you make repair grease canisters of the matching quality at the tool station, using ore that is mainly living tissue.',
    '持有图纸即可在工具站消耗材料制作道具': 'Holding the blueprint lets you craft the item at the tool station by spending materials.',
}


def name_en(zh: str) -> str | None:
    if zh in NAME_EN:
        return NAME_EN[zh]
    if zh.startswith('制作图纸：'):
        inner = zh[len('制作图纸：'):]
        base = NAME_EN.get(inner)
        return f'Blueprint: {base}' if base else None
    return None


def desc_en(desc: str) -> str | None:
    for k, v in DESC_EN.items():
        if k in desc:
            return v
    return None


def from_loc(key):
    """按 locName/locDesc 取各语言；取不到返回 None。"""
    if not key or key not in loc:
        return None
    row = loc[key]
    out = {}
    for l in LANGS:
        v = (row.get(l) or '').strip()
        if v:
            out[l] = re.sub(r'<[^>]*>', '', v)
    return out or None


result = {}
stats = {'loc': 0, 'conv': 0}

for fname in ('tools.json', 'indulgences.json', 'books.json', 'consumables.json', 'blueprints.json'):
    p = DATA / fname
    if not p.exists():
        continue
    items = json.loads(p.read_text(encoding='utf-8'))
    for it in items:
        zh = it.get('zh')
        if not zh:
            continue
        row = {'names': {}, 'descs': {}}
        # 名称
        nm = from_loc(it.get('locName'))
        if nm:
            row['names'] = nm
            stats['loc'] += 1
        else:
            row['names'] = {'zh-Hant': to_hant(zh)}
            stats['conv'] += 1
        # 手写英文补上（针对没有 locName 的消耗品/图纸）
        if not row['names'].get('en'):
            manual = name_en(zh)
            if manual:
                row['names']['en'] = manual
        # 描述
        ds = from_loc(it.get('locDesc'))
        if ds:
            row['descs'] = ds
        elif it.get('descZh'):
            row['descs'] = {'zh-Hant': to_hant(it['descZh'])}
            manual = desc_en(it['descZh'])
            if manual:
                row['descs']['en'] = manual
        result[zh] = row

OUT.write_text(json.dumps(result, ensure_ascii=False, indent=1, sort_keys=True) + '\n', encoding='utf-8')
missing_en = [k for k, v in result.items() if not v['names'].get('en')]
lines = [f'{OUT.name}: {len(result)} 个物品',
         f'  名称取官方本地化 {stats["loc"]}，只能转换 {stats["conv"]}',
         f'  缺英文名 {len(missing_en)} 个:']
lines += ['  ' + k for k in missing_en]
(PROJ / '_items_i18n.txt').write_text('\n'.join(lines), encoding='utf-8')
print('done')
