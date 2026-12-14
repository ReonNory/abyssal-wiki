# -*- coding: utf-8 -*-
"""从游戏包解析三座石碑的升级项目（千年币 / 用时 / 材料克数）。

原理和刻面台那套一样（见 scripts/parse-faceting-cuts.py）：资产的属性是 unversioned、
没有 usmap 读不出来，但 SaveAsset 的原始字节里数据是全的，按字节特征切：

    每级配置块以 0x07 开头，固定偏移：
      +1  千年币（int32）
      +5  用时（分钟，int32）
      +9  材料种类数（1 或 2）
      +35 第一种材料数量（克）
      +61 第二种材料数量（克，种类数=2 时才有）

块按顺序排列，同一个升级项的各级千年币递增；下一个项的千年币会回落，据此分组。

读不出来的（用户 2026-12-14 确认先空着）：
  - 执照要求：资产里没有这个字段，在 BP_HouseUpgradeSaveActor 里运行时算的
  - 材料种类：软引用索引，不是明文

前置：先导出资产（命令见项目记忆「UE 资产解析」）：
    ueparse.dll <Paks> save GCMC/Content/AGCMC/HouseUpgrade/HouseUpgradeUnit_{合一,催化,辐光}石碑 F:\\wiki\\.tools\\stele-upg

用法：C:\\Users\\NN\\miniconda3\\python.exe scripts\\parse-stele-upgrades.py
幂等，重跑会覆盖 src/data/stele-upgrades.json。
"""
import io
import json
import os
import struct
import sys

root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.stdout.reconfigure(encoding="utf-8")
SRC = os.path.join(root, ".tools", "stele-upg")
OUT = os.path.join(root, "src", "data", "stele-upgrades.json")

# 石碑 slug -> (源文件里的中文名, 升级项的 key 顺序（按游戏界面从上到下）, 可能用到的材料 key)
# 材料集合取自资产里的软引用列表（Material_BaseMetal / NobleCrystal / NobleMetal / Rock / Corundum），
# 但「哪一级用哪一种」读不出来——每级只有克数。用户在页面上看到的是这个集合。
STELES = {
    "unity": ("合一石碑", ["growth", "fragment"], ["base", "crystal", "metal"]),
    "catalyst": ("催化石碑", ["rite", "noble"], ["base", "crystal", "metal", "rock"]),
    "radiant": ("辐光石碑", ["quality", "leap", "fragment"], ["base", "corundum", "crystal", "metal"]),
}


def i32(data, off):
    return struct.unpack("<i", data[off:off + 4])[0]


def scan_levels(data):
    """扫出所有级的配置块，按出现顺序返回。"""
    levels = []
    for off in range(4, len(data) - 12):
        if data[off] != 0x07:
            continue
        money, minutes = i32(data, off + 1), i32(data, off + 5)
        if not (50 <= money <= 50000 and 5 <= minutes <= 600):
            continue
        kinds = i32(data, off + 9)
        if kinds not in (1, 2):
            continue
        mats = [i32(data, off + 35)]
        if kinds == 2:
            mats.append(i32(data, off + 61))
        if any(not (10 <= m <= 50000) for m in mats):
            continue
        levels.append({"coin": money, "minutes": minutes, "materials": mats})
    return levels


def group_items(levels, keys, materials):
    """千年币回落的那个块，是下一个升级项的第一级。"""
    groups = []
    cur = []
    for lv in levels:
        if cur and lv["coin"] < cur[-1]["coin"]:
            groups.append(cur)
            cur = []
        cur.append(lv)
    if cur:
        groups.append(cur)

    if len(groups) != len(keys):
        raise SystemExit("分组数对不上：%d 组，界面上是 %d 项（%s）" % (len(groups), len(keys), keys))

    out = []
    for key, group in zip(keys, groups):
        levels_out = []
        for i, lv in enumerate(group, 1):
            levels_out.append({
                "level": i,
                "coin": lv["coin"],
                "minutes": lv["minutes"],
                "materials": lv["materials"],
            })
        out.append({"key": key, "mayUse": materials, "levels": levels_out})
    return out


def main():
    result = {"_note": (
        "三座石碑的升级项目。数据从游戏包 HouseUpgradeUnit_<石碑>.uasset 的字节里解析"
        "（scripts/parse-stele-upgrades.py）。每级只有千年币 / 用时（分钟）/ 材料克数；"
        "执照要求与材料种类在资产里读不出来，用户 2026-12-14 说先空着。")}

    for slug, (cn, keys, mats) in STELES.items():
        p = os.path.join(SRC, "HouseUpgradeUnit_%s.uasset" % cn)
        if not os.path.exists(p):
            raise SystemExit("没找到 %s，先导出资产" % p)
        data = io.open(p, "rb").read()
        levels = scan_levels(data)
        result[slug] = group_items(levels, keys, mats)
        print("%s: %d 项 —— %s" % (
            cn, len(result[slug]),
            ", ".join("%s(%d级)" % (g["key"], len(g["levels"])) for g in result[slug])))

    with io.open(OUT, "w", encoding="utf-8", newline="\n") as f:
        json.dump(result, f, ensure_ascii=False, indent=1)
        f.write("\n")
    print("写入", os.path.relpath(OUT, root))


if __name__ == "__main__":
    main()
