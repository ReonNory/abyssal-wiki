# -*- coding: utf-8 -*-
"""解析「饰品制作台」的升级项 → src/data/jewelry-upgrades.json。

数据来源：HouseUpgrade/HouseUpgradeUnit_饰品制作台.uasset 的字节（同其它工位的块结构）。

块顺序（用户截图只给了两项的第一级，作为校验锚点）：
    饰品类型   600 币 / 60 分 / 贱金属 400 g         ← 第 1 块（截图确认：祖母绿执照、解锁项链制作）
    饰品类型   1200 币 / 90 分 / 600 g + 80 g        ← 第 2 块
    饰品类型   2400 币 / 120 分 / 1000 g + 160 g     ← 第 3 块
    组件图谱   300 币 / 30 分 / 岩石 1000 g          ← 第 4 块（截图确认：金执照、新增 28 种组件）
    组件图谱   600 币 / 60 分 / 300 g                ← 第 5 块

⚠️ 材料种类只有第 1/第 4 块能确认（贱金属 / 岩石，来自截图）；
   两种材料的等级无法确定顺序，`matKinds` 留 null，页面上只显示克数不带种类。

前置：ueparse save GCMC/Content/AGCMC/HouseUpgrade/HouseUpgradeUnit_饰品制作台 F:\\wiki\\.tools\\jewelry

用法：C:\\Users\\NN\\miniconda3\\python.exe scripts\\parse-jewelry-upgrades.py
"""
import io
import json
import os
import struct
import sys

root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.stdout.reconfigure(encoding="utf-8")
SRC = os.path.join(root, ".tools", "jewelry", "HouseUpgradeUnit_饰品制作台.uasset")
OUT = os.path.join(root, "src", "data", "jewelry-upgrades.json")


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
    if len(levels) != 5:
        raise SystemExit("块数异常：扫到 %d 个，预期 5 个" % len(levels))

    # 截图锚点校验
    if levels[0]["coin"] != 600 or levels[0]["materials"] != [400]:
        raise SystemExit("饰品类型第 1 级与截图不符：%s" % levels[0])
    if levels[3]["coin"] != 300 or levels[3]["minutes"] != 30:
        raise SystemExit("组件图谱第 1 级与截图不符：%s" % levels[3])

    def lvl(i, level, kinds):
        lv = levels[i]
        return {
            "level": level,
            "coin": lv["coin"],
            "minutes": lv["minutes"],
            "materials": lv["materials"],
            "matKinds": kinds,
        }

    # 第 1 级种类来自截图；其余等级不确定（null）
    groups = [
        {
            "key": "jewelryType",
            "licence": "祖母绿执照",
            "unlock": "解锁项链制作。",
            "levels": [
                lvl(0, 1, ["base"]),
                lvl(1, 2, None),
                lvl(2, 3, None),
            ],
        },
        {
            "key": "componentAtlas",
            "licence": "金执照",
            "unlock": "新增28种组件。",
            "levels": [
                lvl(3, 1, ["rock"]),
                lvl(4, 2, None),
            ],
        },
    ]

    with io.open(OUT, "w", encoding="utf-8", newline="\n") as f:
        json.dump({"groups": groups}, f, ensure_ascii=False, indent=1)
        f.write("\n")

    for g in groups:
        print("%-16s licence=%-8s %d 级：%s" % (
            g["key"], g["licence"], len(g["levels"]),
            ", ".join("%d币/%d分/%s" % (l["coin"], l["minutes"], l["materials"]) for l in g["levels"])))
    print("写入", os.path.relpath(OUT, root))


if __name__ == "__main__":
    main()
