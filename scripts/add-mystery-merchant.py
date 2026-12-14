# -*- coding: utf-8 -*-
"""把「神秘商人」的分档矿表补进 merchant-ores.json（幂等：已有就跳过）。

神秘商人不在 14 位原矿商人的固定名单里，但 minerals.json 的获取途径里有它
（7 档执照 / 57 种矿物），这里从矿物表反推成和其他原矿商人同构的数据。

用法：C:\\Users\\NN\\miniconda3\\python.exe scripts\\add-mystery-merchant.py
"""
import io
import json
import os
import sys

root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.stdout.reconfigure(encoding="utf-8")
DATA = os.path.join(root, "src", "data")

NAME = "神秘商人"
SLUG = "mystery-merchant"
# 执照从低到高，和页面表格的阅读顺序一致
LIC_ORDER = ["铜执照", "银执照", "金执照", "水晶执照", "祖母绿执照", "蓝宝石执照", "红宝石执照", "钻石执照", "大师执照"]


def load(name):
    return json.load(io.open(os.path.join(DATA, name), encoding="utf-8"))


def main():
    minerals = load("minerals.json")
    ores = load("merchant-ores.json")

    if NAME in ores:
        print("merchant-ores.json 里已有「%s」，跳过。" % NAME)
        return 0

    # 执照 → 该档的矿物（按 minerals.json 的顺序，保序去重）
    tiers = {}
    for m in minerals:
        for lic, srcs in (m.get("sources") or {}).items():
            for s in srcs:
                if isinstance(s, str) and s.startswith(NAME + "|"):
                    bucket = tiers.setdefault(lic, [])
                    bucket.append({"zh": m["name"], "en": m.get("nameEn", "")})

    if not tiers:
        print("矿物表里找不到「%s」的供货记录，别改了。" % NAME)
        return 1

    ordered = []
    for lic in LIC_ORDER:
        if lic in tiers:
            ordered.append({"tier": lic, "minerals": tiers[lic]})
    for lic in tiers:  # 兜底：出现意料之外的执照名也带上
        if lic not in LIC_ORDER:
            ordered.append({"tier": lic, "minerals": tiers[lic]})

    entry = {"slug": SLUG, "en": "Mystery Merchant", "tiers": ordered}
    ores[NAME] = entry

    with io.open(os.path.join(DATA, "merchant-ores.json"), "w", encoding="utf-8", newline="\n") as f:
        json.dump(ores, f, ensure_ascii=False, indent=1)
        f.write("\n")

    total = set()
    for t in ordered:
        total |= {m["zh"] for m in t["minerals"]}
        print("  %s: %d 种" % (t["tier"], len(t["minerals"])))
    print("写入完成：%d 档 / %d 种矿物" % (len(ordered), len(total)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
