# -*- coding: utf-8 -*-
"""1.0.7 矿物补丁（幂等）：把旧本地化词条改名的矿物效果同步到新文案。

1.0.7 本地化把「拍卖会售出物品价值」改为「拍卖会售出物品获得金钱」
（locres key /2BAFA0844A39A5969D7DDD8A34F1EB3C 的 zh 文本变化）。
Excel 来源的 minerals.json 里仍是旧词，这里改掉；build-minerals-i18n 会按新词重查官方译名。
"""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
TARGET = ROOT / "src" / "data" / "minerals.json"

OLD = "拍卖会售出物品价值"
NEW = "拍卖会售出物品获得金钱"


def main():
    rows = json.loads(TARGET.read_text(encoding="utf-8"))
    changed = 0
    for row in rows:
        if row.get("effect") == OLD:
            row["effect"] = NEW
            changed += 1
            print(f"{row['name']}: {OLD} → {NEW}")
    if changed:
        TARGET.write_text(json.dumps(rows, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print(f"完成：改动 {changed} 个字段")
    return 0


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    sys.exit(main())
