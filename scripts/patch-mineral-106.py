# -*- coding: utf-8 -*-
"""1.0.6 矿物补丁（幂等）：改 minerals.json 里 1.0.6 变动的几项。

数据来源（2026-12-16）：
- 朋友工程 `csharp/GeneratedData.cs`（12-16 编译版；12-11 备份 → 当前版的 diff 也确认了这些变化）
  金之梦 基础价值 1.7 → 90、饕餮 14 → 133；蓝方石效果 → 完美区间占比；刻面完成加分；
  7 种玻璃块效果 → 无打磨效果。
- 游戏本地化补丁说明与数值口径吻合：
  `GCMCPatchNotes/Main106_Improve6`（提高金之梦和饕餮的基础价值）、
  `GCMCPatchNotes/Main106_Fix1`（蓝方石效果改为提高「完美区间占比」并提供刻面完成加分）。
注意：具体数值（90 / 133）来自朋友工具，不是游戏资产实测。
"""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
TARGET = ROOT / "src" / "data" / "minerals.json"

# name -> {字段: 新值}
OVERRIDES = {
    "金之梦": {"unitPrice": "90"},
    "饕餮": {"unitPrice": "133"},
    "蓝方石": {"effect": "完美区间占比；刻面完成加分"},
    "棕玻璃块": {"effect": "无打磨效果"},
    "白玻璃块": {"effect": "无打磨效果"},
    "紫玻璃块": {"effect": "无打磨效果"},
    "红玻璃块": {"effect": "无打磨效果"},
    "绿玻璃块": {"effect": "无打磨效果"},
    "蓝玻璃块": {"effect": "无打磨效果"},
    "黄玻璃块": {"effect": "无打磨效果"},
}


def main():
    rows = json.loads(TARGET.read_text(encoding="utf-8"))
    by_name = {m["name"]: m for m in rows}
    missing = [n for n in OVERRIDES if n not in by_name]
    if missing:
        print("找不到这些矿：", missing)
        return 1
    changed = 0
    for name, fields in OVERRIDES.items():
        row = by_name[name]
        for k, v in fields.items():
            if row.get(k) != v:
                row[k] = v
                changed += 1
                print(f"{name}.{k} → {v}")
    if changed:
        TARGET.write_text(json.dumps(rows, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print(f"完成：改动 {changed} 个字段")
    return 0


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    sys.exit(main())
