# -*- coding: utf-8 -*-
"""从社区查询工具（1.0.2）的反编译源码提取遗物「获取途径」。

来源：.tools/decompiled/Lapidary/RelicData.cs 里每个 Relic 的 Sources[].Routes
格式：
  商人类      "考古学者|红宝石执照"（商人|执照）
  拍卖行      "拍卖行|内场" 等（内场 / 外场 / 拍卖会 / 特邀场）
  委托 / 事件 "【委托】xxx" / "【事件】xxx"
只取 Routes，不取 Ores / Minerals（矿石获取途径矿物页已有）。

输出 src/data/relic-sources.json：
  { "relics": { "万向节": {
      "licences": [ { "lic": "银执照", "merchants": ["考古学者", ...] }, ... ],  # 按执照阶从低到高
      "auctions": ["内场", ...], "events": ["放贷人", ...] } } }
用法：C:\\Users\\NN\\miniconda3\\python.exe scripts\\parse-relic-sources.py
"""
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / '.tools' / 'decompiled' / 'Lapidary' / 'RelicData.cs'
OUT = ROOT / 'src' / 'data' / 'relic-sources.json'

LIC_ORDER = ['铜执照', '银执照', '金执照', '水晶执照', '祖母绿执照', '蓝宝石执照', '红宝石执照', '钻石执照', '大师执照']


def add_unique(lst, x):
    if x not in lst:
        lst.append(x)


def main():
    src = SRC.read_text(encoding='utf-8')
    chunks = re.split(r'new Relic\s*\{', src)[1:]
    relics = {}
    for ch in chunks:
        m = re.search(r'Name\s*=\s*"([^"]+)"', ch)
        if not m:
            continue
        name = m.group(1)
        routes = []
        for rm in re.finditer(r'Routes\s*=\s*new string\s*\[\d+\]\s*\{(.*?)\}', ch, re.S):
            routes += re.findall(r'"([^"]+)"', rm.group(1))
        merchant_groups = {}
        auctions, events = [], []
        unknown = []
        for r in routes:
            if r.startswith('拍卖行|'):
                add_unique(auctions, r.split('|', 1)[1])
            elif r.startswith('【委托】'):
                add_unique(events, r[4:])  # 暂无实例，先和事件一样收录
            elif r.startswith('【事件】'):
                add_unique(events, r[4:])
            elif r == '未知':
                unknown.append(name)
            else:
                parts = r.rsplit('|', 1)
                if len(parts) == 2:
                    lic, merchant = parts[1], parts[0]
                    merchant_groups.setdefault(lic, [])
                    add_unique(merchant_groups[lic], merchant)
                else:
                    unknown.append((name, r))
        if unknown:
            print('!! 未知途径:', unknown)
        licences = [{'lic': lic, 'merchants': merchant_groups[lic]}
                    for lic in LIC_ORDER if lic in merchant_groups]
        for lic in merchant_groups:
            if lic not in LIC_ORDER:
                raise SystemExit(f'{name}: 未知执照名 {lic!r}')
        relics[name] = {'licences': licences, 'auctions': auctions, 'events': events}
    OUT.write_text(json.dumps({'relics': relics}, ensure_ascii=False, indent=1) + '\n', encoding='utf-8')
    total = sum(sum(len(g['merchants']) for g in v['licences']) + len(v['auctions']) + len(v['events']) for v in relics.values())
    print(f'{len(relics)} 件遗物, {total} 条途径 -> {OUT.name}')


if __name__ == '__main__':
    main()
