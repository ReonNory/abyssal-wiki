# -*- coding: utf-8 -*-
"""宝石效果数值补丁（幂等）：把游戏矿物词条表的解包对照数据并入 minerals.json。

数据源：《宝石能力实际效果对照表 - 副本.xlsx》的「宝石明细」sheet
（游戏 Content/Paks：DT_MineralModifiers 矿物词条表 + DT_Attribute1），
人工整理成 src/data/gem-effects.json（键为中文矿名）。

写回的字段：
  effect      能力名称（游戏内）——修掉 4 个「无法打磨」但数据里其实有词条的矿：
              绿松石 / 玛瑙 -> 拍卖会售出物品获得金钱 ×1.04
              翡翠 -> 觉知污染抗性 +10%
              青金石 -> 消耗品使用节约概率 +4%
  effectValue 页面显示用的数值（中立写法：×1.04 (+4%) / +4% / +6 / 1.0）
  effectAttr  DT_Attribute1 的内部属性名（多个用「；」分隔），给脚本/核对用
"""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
TARGET = ROOT / "src" / "data" / "minerals.json"
SOURCE = ROOT / "src" / "data" / "gem-effects.json"


def main():
    rows = json.loads(TARGET.read_text(encoding="utf-8"))
    effects = json.loads(SOURCE.read_text(encoding="utf-8"))
    changed = 0
    seen = set()
    for row in rows:
        fx = effects.get(row.get("name"))
        if not fx:
            continue
        seen.add(row["name"])
        if fx.get("nameEn") and fx["nameEn"] != row.get("nameEn"):
            print(f"⚠ {row['name']}: nameEn 不一致（{row.get('nameEn')} vs {fx['nameEn']}）")
        for key, src in (("effect", "effect"), ("effectValue", "value"), ("effectAttr", "attr")):
            if row.get(key) != fx.get(src):
                row[key] = fx.get(src)
                changed += 1
    missing = sorted(set(effects) - seen)
    if missing:
        print("⚠ gem-effects.json 里有 minerals.json 里找不到的矿名：" + "、".join(missing))
    if changed:
        TARGET.write_text(json.dumps(rows, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print(f"完成：改动 {changed} 个字段（覆盖 {len(seen)} 种矿物）")
    return 0


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    sys.exit(main())
