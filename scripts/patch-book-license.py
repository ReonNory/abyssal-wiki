# -*- coding: utf-8 -*-
"""补「卖书的放贷人」在售的书（用户游戏内截图）。

来源：游戏内书籍购买界面，铜执照阶段在售的 5 本（2026-12-14，价格 / 数量）：
    《最后的跛行者·I》140 / 《引擎闪电观测》140 / 《深层奇物志》110
    《红血之兽》110 / 《我们并不孤单·I》90，各 1 本

金执照阶段新增的 4 本（2026-12-15，各 1 本）：
    《通气管计划纪实》250 / 《无名歌谣考》200 / 《信鼠训练手册》200 / 《归乡》200

用法：C:\\Users\\NN\\miniconda3\\python.exe scripts\\patch-book-license.py
幂等，可重跑。
"""
import io
import json
import os
import sys

root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.stdout.reconfigure(encoding="utf-8")
P = os.path.join(root, "src", "data", "books.json")

# 书名 -> (价格, 数量, 解锁执照)
SELL = {
    "最后的跛行者·I": (140, 1, "铜执照"),
    "引擎闪电观测": (140, 1, "铜执照"),
    "深层奇物志": (110, 1, "铜执照"),
    "红血之兽": (110, 1, "铜执照"),
    "我们并不孤单·I": (90, 1, "铜执照"),
    # 金执照（2026-12-15 截图）
    "通气管计划纪实": (250, 1, "金执照"),
    "无名歌谣考": (200, 1, "金执照"),
    "信鼠训练手册": (200, 1, "金执照"),
    "归乡": (200, 1, "金执照"),
}


def main():
    arr = json.load(io.open(P, encoding="utf-8"))
    hit = 0
    for it in arr:
        zh = it.get("zh")
        if zh in SELL:
            price, count, lic = SELL[zh]
            it["price"] = price
            it["count"] = count
            it["license"] = lic
            hit += 1
    with io.open(P, "w", encoding="utf-8", newline="\n") as f:
        json.dump(arr, f, ensure_ascii=False, indent=1)
        f.write("\n")
    print("补了 %d 本书" % hit)
    missing = [zh for zh in SELL if zh not in {it.get("zh") for it in arr}]
    if missing:
        print("!!! 数据里找不到：", missing)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
