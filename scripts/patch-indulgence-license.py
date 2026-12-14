# -*- coding: utf-8 -*-
"""补茶商的售卖信息（2026-12-14，用户游戏内截图）。

来源：游戏内「嗜好品」购买界面。

铜执照 5 件（价格 / 数量）：
    管道红 90×3 / 跛行者鼻烟 70×2 / 铆钉牌焦茶 50×3 / 芋头甜酿 45×3 / 红猫冰乳 45×3

银执照 1 件（2026-12-14 补）：盐汤力 140×2
    截图里同时出现的铜执照 5 件价格数量与已有数据完全一致，不重复改。

金执照 2 件（2026-12-15 用户截图，新货）：
    三沸黑茶 180×2 / 噩梦酊剂 180×2
    同屏的盐汤力 140×2 早已按 2026-12-14 银执照截图录入，价格/数量/效果与本次一致，不改。
    （截图里名字旁的小圆点是「新货」标记，不录）

顺带修正两处「两个效果数值写反」的错误（都是截图核对出来的）：
    红猫冰乳：工具耐久节约概率 +20% / 消耗品使用节约概率 +10%
    盐汤力  ：经验获取速度 +25% / 矿石鉴定速度 +30%
    ⚠️ 这类错误看着像数据源问题，但资产解析和人工录入各错一次了，
       以后凡是拿到游戏内物品详情截图，都顺便看一眼效果数值的顺序。

用法：C:\\Users\\NN\\miniconda3\\python.exe scripts\\patch-indulgence-license.py
幂等，可重跑。
"""
import io
import json
import os
import sys

root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.stdout.reconfigure(encoding="utf-8")
P = os.path.join(root, "src", "data", "indulgences.json")

# 中文名 -> (数量, 解锁执照)
SELL = {
    "管道红": (3, "铜执照"),
    "跛行者鼻烟": (2, "铜执照"),
    "铆钉牌焦茶": (3, "铜执照"),
    "芋头甜酿": (3, "铜执照"),
    "红猫冰乳": (3, "铜执照"),
    "盐汤力": (2, "银执照"),
    # 金执照（2026-12-15 截图）
    "三沸黑茶": (2, "金执照"),
    "噩梦酊剂": (2, "金执照"),
}

# 修正：属性名 -> 正确数值
FIX_EFFECTS = {
    "红猫冰乳": {"工具耐久节约概率": "+20%", "消耗品使用节约概率": "+10%"},
    "盐汤力": {"经验获取速度": "+25%", "矿石鉴定速度": "+30%"},
}


def main():
    arr = json.load(io.open(P, encoding="utf-8"))
    hit = 0
    for it in arr:
        zh = it.get("zh")
        if zh in SELL:
            count, lic = SELL[zh]
            it["count"] = count
            it["license"] = lic
            hit += 1
        if zh in FIX_EFFECTS:
            for e in it.get("effects") or []:
                if e.get("attr") in FIX_EFFECTS[zh]:
                    e["value"] = FIX_EFFECTS[zh][e["attr"]]
            print("  修正 %s 的效果数值" % zh)

    with io.open(P, "w", encoding="utf-8", newline="\n") as f:
        json.dump(arr, f, ensure_ascii=False, indent=1)
        f.write("\n")
    print("补了 %d 件嗜好品的售卖信息" % hit)

    missing = [zh for zh in SELL if zh not in {it.get("zh") for it in arr}]
    if missing:
        print("!!! 数据里找不到：", missing)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
