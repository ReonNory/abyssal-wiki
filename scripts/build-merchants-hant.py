# -*- coding: utf-8 -*-
"""把商人相关的散装中文文本（描述等）转成繁体，输出 src/data/merchants-hant.json。

merchants.json 的 items 有 descZh（我们录的说明，不在游戏本地化里），
所以只能整值转换。输出「原文 -> 繁体」映射，MerchantIndex / MerchantDetail 里查表替换。
"""
import json
import re
import pathlib

from zhconv import convert

PROJ = pathlib.Path(r'F:\wiki')
DATA = PROJ / 'src' / 'data'
OUT = DATA / 'merchants-hant.json'

FIX = {
    '爲': '為', '着': '著', '臺': '台', '裏': '裡', '衆': '眾',
    '祕': '秘', '巖': '岩', '蹟': '跡', '賬': '帳', '檯': '台',
}


def to_hant(s: str) -> str:
    out = convert(s, 'zh-hant')
    for a, b in FIX.items():
        out = out.replace(a, b)
    return out


values = set()
for name in ('merchants.json', 'merchant-pages.json', 'merchant-ores.json'):
    p = DATA / name
    if not p.exists():
        continue
    d = json.loads(p.read_text(encoding='utf-8'))
    items = d['items'] if isinstance(d, dict) and 'items' in d else (
        list(d.values()) if isinstance(d, dict) else d)

    def walk(x):
        if isinstance(x, str):
            values.add(x)
        elif isinstance(x, list):
            for y in x:
                walk(y)
        elif isinstance(x, dict):
            for y in x.values():
                walk(y)

    walk(items)

# 只保留含汉字、且长度合理的（太长的句子一起转，避免碎片）
out = {}
for v in sorted(values):
    if not re.search(r'[\u4e00-\u9fff]', v):
        continue
    if len(v) > 200:
        continue
    # 跳过日文（含假名）：merchant-ores.json 里混着日文名，zhconv 会把「写真」转成「寫真」这种
    if re.search(r'[\u3040-\u30ff]', v):
        continue
    # 跳过内部资源 key（形如 OreMerchantSupply/OreMerchant_xxx_Name）
    if '/' in v:
        continue
    out[v] = to_hant(v)

OUT.write_text(json.dumps(out, ensure_ascii=False, indent=1, sort_keys=True) + '\n', encoding='utf-8')
changed = sum(1 for k, v in out.items() if k != v)
print(f'{OUT.name}: {len(out)} 条，其中 {changed} 条与原文不同')
