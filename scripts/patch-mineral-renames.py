# -*- coding: utf-8 -*-
"""把数据里仍是旧矿名的字段字面量换成新名字（幂等）。

1.0.6 官方改了 5 个矿物的中文名（见 scripts/mineral-renames.json）。
各生成脚本（export-minerals / parse-decompiled / parse-catalyst-ores / fill-gems /
merge-heat）已读取同一张改名表；这里处理不从脚本生成的 merchant-ores.json
（它的矿名来自旧反编译数据）。其余文件（minerals-i18n / merchants-values / terms-i18n）
由各自的生成脚本按新名字重算。

用法：C:\\Users\\NN\\miniconda3\\python.exe scripts\\patch-mineral-renames.py
"""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
RENAMES = json.loads((Path(__file__).parent / "mineral-renames.json").read_text(encoding="utf-8"))
TARGETS = ["src/data/merchant-ores.json"]


def walk(v, count):
    if isinstance(v, dict):
        return {k: walk(x, count) for k, x in v.items()}
    if isinstance(v, list):
        return [walk(x, count) for x in v]
    if isinstance(v, str) and v in RENAMES:
        count[0] += 1
        return RENAMES[v]
    return v


def main():
    total = 0
    for rel in TARGETS:
        p = ROOT / rel
        d = json.loads(p.read_text(encoding="utf-8"))
        count = [0]
        d2 = walk(d, count)
        if count[0]:
            p.write_text(json.dumps(d2, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
        total += count[0]
        print(f"{rel}: 替换 {count[0]} 处")
    print("完成，共替换 %d 处" % total)
    return 0


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    sys.exit(main())
