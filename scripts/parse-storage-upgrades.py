# -*- coding: utf-8 -*-
"""解析「矿石仓储」的升级项 → src/data/storage-upgrades.json。

数据来源：HouseUpgrade/HouseUpgradeUnit_矿石仓储.uasset 的字节（同刻面台/石碑那套块结构）。
每级只有：千年币 / 用时（分钟）/ 材料数量（克）。

块的顺序与用户截图对得上（2026-12-14 核对）：
    自动整理      160 币 / 30 分 / 岩石 1.0 kg            ← 第 1 块
    仓库 I        850 币 / 1 小时 / 岩石 3.0 kg           ← 第 2~7 块（6 级扩容）
    开放仓库 II   1800 币 / 1 小时 / 岩石 2.0 kg + 贱金属 450 g  ← 第 8 块
    仓库 II 扩容  850 → 18000                             ← 第 9~14 块
    开放仓库 III  5500 币 / 1.5 小时 / 岩石 3.5 kg + 贱金属 850 g + 贵金属 200 g ← 第 15 块
    仓库 III 扩容 850 → 18000                             ← 第 16~21 块

1.0.7 在自动整理后新增矿石筛选。材料和执照按 patch-upgrades-107.py 的名称表结果补齐。

前置：先导出资产
    ueparse.dll <Paks> save GCMC/Content/AGCMC/HouseUpgrade/HouseUpgradeUnit_矿石仓储 F:\\wiki\\.tools\\storage

用法：C:\\Users\\NN\\miniconda3\\python.exe scripts\\parse-storage-upgrades.py
"""
import io
import json
import os
import struct
import sys

root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.stdout.reconfigure(encoding="utf-8")
SRC = os.path.join(root, ".tools", "storage", "HouseUpgradeUnit_矿石仓储.uasset")
OUT = os.path.join(root, "src", "data", "storage-upgrades.json")

MAT_ORDER = ["rock", "base", "metal"]  # 岩石 / 贱金属 / 贵金属


def i32(data, off):
    return struct.unpack_from("<i", data, off)[0]


def scan_levels(data):
    levels = []
    for off in range(4, len(data) - 12):
        if data[off] != 0x07:
            continue
        money, minutes = i32(data, off + 1), i32(data, off + 5)
        if not (50 <= money <= 50000 and 5 <= minutes <= 600):
            continue
        kinds = i32(data, off + 9)
        if kinds not in (1, 2, 3):
            continue
        mats = [i32(data, off + 35)]
        if kinds >= 2:
            mats.append(i32(data, off + 61))
        if kinds >= 3:
            mats.append(i32(data, off + 87))
        if any(not (10 <= m <= 50000) for m in mats):
            continue
        levels.append({"coin": money, "minutes": minutes, "materials": mats})
    return levels


def main():
    data = io.open(SRC, "rb").read()
    levels = scan_levels(data)
    # 先取出 1.0.7 的独立筛选功能，保留原 21 条的截图校验索引。
    filter_level = None
    if len(levels) == 22 and levels[1] == dict(coin=240, minutes=30, materials=[1500]):
        filter_level = dict(levels.pop(1), matKinds=['rock'], level=1)
    if len(levels) != 21:
        raise SystemExit("块数异常：扫到 %d 个，预期 21 个（游戏内界面有变更？）" % len(levels))

    def lvl(i):
        lv = levels[i]
        kinds = len(lv["materials"])
        return {
            "coin": lv["coin"],
            "minutes": lv["minutes"],
            "materials": lv["materials"],
            "matKinds": MAT_ORDER[:kinds],
        }

    groups = [
        {
            "key": "autoSort",
            "licence": None,
            "levels": [dict(lvl(0), level=1)],
        },
        {
            "key": "storage1",
            "licence": None,
            "levels": [dict(lvl(i), level=n) for n, i in enumerate(range(1, 7), 1)],
        },
        {
            "key": "storage2",
            "licence": "银执照",
            "unlock": dict(lvl(7), level=1),
            "levels": [dict(lvl(i), level=n) for n, i in enumerate(range(8, 14), 1)],
        },
        {
            "key": "storage3",
            "licence": "水晶执照",
            "unlock": dict(lvl(14), level=1),
            "levels": [dict(lvl(i), level=n) for n, i in enumerate(range(15, 21), 1)],
        },
    ]

    if filter_level:
        groups.insert(1, dict(key="filter", licence=None, levels=[filter_level]))

    # 截图校验：这几级的币/分必须对得上，对不上说明块顺序变了，别静默写错
    checks = [
        (levels[0], 160, 30), (levels[1], 850, 60), (levels[7], 1800, 60), (levels[14], 5500, 90),
    ]
    for lv, money, minutes in checks:
        if lv["coin"] != money or lv["minutes"] != minutes:
            raise SystemExit("截图校验失败：期望 %d币/%d分，实际 %s" % (money, minutes, lv))

    with io.open(OUT, "w", encoding="utf-8", newline="\n") as f:
        json.dump({"groups": groups}, f, ensure_ascii=False, indent=1)
        f.write("\n")

    for g in groups:
        print("%-12s licence=%-8s 扩容 %d 级%s" % (
            g["key"], g["licence"] or "-", len(g["levels"]),
            "，另有解锁级 %d 币" % g["unlock"]["coin"] if g.get("unlock") else ""))
    print("写入", os.path.relpath(OUT, root))


if __name__ == "__main__":
    main()
