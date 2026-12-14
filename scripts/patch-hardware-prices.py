# -*- coding: utf-8 -*-
"""补梅森（工具商）的商品价格（2026-12-14，用户游戏内截图）。

数据来源：游戏内「工具商」购买界面。执照升级后旧商品仍继续在售，所以截图里
会同时出现低执照的商品——**已录入过的不重复加**，只在下面按执照归档。

铜执照（2026-12-14 截图，7 件）：
    锤子 100×1 / 铲子 100×1 / 结节检测锤 400×1 / 手钻 400×1 / 线锯 200×1
    铁锯条 40×5 / 制作图纸：铁锯条 1000×1

银执照（2026-12-14 截图，新增 10 件；截图里重复出现的铜执照商品已剔除）：
    遗物指南针 500×1 / 喷液装置 500×1
    酸液罐 35×4 / 抑制剂液罐 35×3 / 钢锯条 50×5 / 精钢锯条 80×5
    制作图纸：酸液罐 800×1 / 制作图纸：抑制剂液罐 800×1
    制作图纸：钢锯条 1200×1 / 制作图纸：精钢锯条 1900×1

金执照（2026-12-15 截图，5 件）：
    炸药 40×3 / 腐化检测仪 1000×1 / 刚玉锯条 90×4
    制作图纸：炸药 1000×1 / 制作图纸：刚玉锯条 2200×1

以后补其他执照时，在 PRICES 里加条目、把 license 改成对应执照名即可。
幂等，可重跑（已有的值会被覆盖成这里写的值）。
"""
import io
import json
import os
import sys

root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.stdout.reconfigure(encoding="utf-8")
DATA = os.path.join(root, "src", "data")

# 文件名 -> 中文名 -> (价格, 数量, 解锁执照)
PRICES = {
    "tools.json": {
        # 铜执照
        "锤子": (100, 1, "铜执照"),
        "铲子": (100, 1, "铜执照"),
        "结节检测锤": (400, 1, "铜执照"),
        "手钻": (400, 1, "铜执照"),
        "线锯": (200, 1, "铜执照"),
        # 银执照
        "遗物指南针": (500, 1, "银执照"),
        "喷液装置": (500, 1, "银执照"),
        # 金执照（2026-12-15 截图）
        "炸药": (40, 3, "金执照"),
        "腐化检测仪": (1000, 1, "金执照"),
    },
    "consumables.json": {
        # 铜执照
        "铁锯条": (40, 5, "铜执照"),
        # 银执照
        "酸液罐": (35, 4, "银执照"),
        "抑制剂液罐": (35, 3, "银执照"),
        "钢锯条": (50, 5, "银执照"),
        "精钢锯条": (80, 5, "银执照"),
        # 金执照
        "刚玉锯条": (90, 4, "金执照"),
    },
    "blueprints.json": {
        # 铜执照
        "制作图纸：铁锯条": (1000, 1, "铜执照"),
        # 银执照
        "制作图纸：酸液罐": (800, 1, "银执照"),
        "制作图纸：抑制剂液罐": (800, 1, "银执照"),
        "制作图纸：钢锯条": (1200, 1, "银执照"),
        "制作图纸：精钢锯条": (1900, 1, "银执照"),
        # 金执照
        "制作图纸：炸药": (1000, 1, "金执照"),
        "制作图纸：刚玉锯条": (2200, 1, "金执照"),
    },
}


def main():
    total = 0
    for fn, table in PRICES.items():
        p = os.path.join(DATA, fn)
        arr = json.load(io.open(p, encoding="utf-8"))
        hit = 0
        for it in arr:
            if it.get("zh") in table:
                price, count, lic = table[it["zh"]]
                it["price"] = price
                it["count"] = count
                it["license"] = lic
                hit += 1
        with io.open(p, "w", encoding="utf-8", newline="\n") as f:
            json.dump(arr, f, ensure_ascii=False, indent=1)
            f.write("\n")
        print("%-20s 补了 %d 件" % (fn, hit))
        total += hit

    missing = []
    for fn, table in PRICES.items():
        arr = json.load(io.open(os.path.join(DATA, fn), encoding="utf-8"))
        names = {it.get("zh") for it in arr}
        for zh in table:
            if zh not in names:
                missing.append(zh)
    if missing:
        print("!!! 这些名字在数据里找不到：", missing)
        return 1
    print("合计 %d 件" % total)
    return 0


if __name__ == "__main__":
    sys.exit(main())
