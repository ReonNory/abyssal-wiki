# -*- coding: utf-8 -*-
"""从导出的物品资产里读价格（2026-12-14 再扫游戏数据时发现）。

资产里价格的位置（字节模式，已用 17 件截图价格验证全部一致）：
    02 30 00 00 | [可能 4 字节负数] | int32 价格 | ...
价格在 02 30 00 00 后 +4 或 +8 字节（两种布局都有）。每件物品资产里只有一个符合，
所以用「两个位置各试一次、恰好一个命中」来判定。

数据源：`.tools/itemsall/`（ueparse 导出的物品资产，不进仓库）。脚本幂等。

映射：
    tools.json        id -> Tool_<id>
    consumables.json  id -> Consumable_<id>
    blueprints.json   id -> Misc_ConsumableBlueprint_<id>
    indulgences.json  id -> Indulgence_<id>
    books.json        id 本身就是资产名（Document_书本_...）

只写 price，不碰 license / count。
"""
import io
import json
import os
import struct
import sys

sys.stdout.reconfigure(encoding='utf-8')
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ASSETS = os.path.join(ROOT, '.tools', 'itemsall')
DATA = os.path.join(ROOT, 'src', 'data')

TABLES = {
    'tools.json': 'Tool_',
    'consumables.json': 'Consumable_',
    'blueprints.json': 'Misc_ConsumableBlueprint_',
    'indulgences.json': 'Indulgence_',
    'books.json': '',
}


def price_of(asset_path):
    b = open(asset_path, 'rb').read()
    cands = []
    i = 0
    while True:
        i = b.find(b'\x02\x30\x00\x00', i)
        if i < 0:
            break
        for k in (4, 8):
            if i + k + 4 <= len(b):
                v = struct.unpack_from('<i', b, i + k)[0]
                if 1 <= v <= 200000:
                    cands.append(v)
        i += 1
    # 同一文件里可能多个命中；要求去重后恰好一个值
    uniq = sorted(set(cands))
    if len(uniq) == 1:
        return uniq[0]
    return None


def main():
    total = filled = mismatch = 0
    for fn, prefix in TABLES.items():
        p = os.path.join(DATA, fn)
        arr = json.load(io.open(p, encoding='utf-8'))
        for it in arr:
            asset = os.path.join(ASSETS, prefix + it['id'] + '.uasset')
            if not os.path.exists(asset):
                print(f'  [缺资产] {fn}: {it["zh"]} ({prefix}{it["id"]})')
                continue
            price = price_of(asset)
            if price is None:
                print(f'  [读不出] {fn}: {it["zh"]}')
                continue
            old = it.get('price')
            if old is not None and old != price:
                print(f'  [不一致] {fn}: {it["zh"]} 旧={old} 资产={price}')
                mismatch += 1
            if old is None:
                it['price'] = price
                filled += 1
            total += 1
        with io.open(p, 'w', encoding='utf-8', newline='\n') as f:
            json.dump(arr, f, ensure_ascii=False, indent=1)
            f.write('\n')
        print(f'{fn}: 处理 {len(arr)} 件')
    print(f'共读到价格 {total} 件，新补 {filled} 件，与旧值不一致 {mismatch} 件')


if __name__ == '__main__':
    main()
