# -*- coding: utf-8 -*-
"""解析「输出矿种价值表.txt」→ src/data/catalyst-ores.json（带 9 语言矿种名）。

数据来源：用户提供的实装数据（2026-12-14），88 种催化石碑可输出矿种。
矿种名先从 locres 按中文名反查；查不到的走 minerals-i18n.json 的别名；再不行就留空。
"""
import io
import json
import os
import re
import sys

root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.stdout.reconfigure(encoding="utf-8")
SRC = r"C:\Users\NN\Desktop\新建文件夹\输出矿种价值表.txt"
OUT = os.path.join(root, "src", "data", "catalyst-ores.json")
LANGS = ["en", "zh-Hant", "ja", "ko", "de", "fr", "es", "ru", "pt-BR"]

loc = json.load(io.open(os.path.join(root, "src", "data", "localization.json"), encoding="utf-8"))
mi = json.load(io.open(os.path.join(root, "src", "data", "minerals-i18n.json"), encoding="utf-8"))
RENAMES = json.load(io.open(os.path.join(root, "scripts", "mineral-renames.json"), encoding="utf-8"))

# 中文名 -> locres 行
zh_index = {}
for v in loc.values():
    z = re.sub(r"<[^<>]*>", "", v.get("zh") or "").strip()
    if z:
        zh_index.setdefault(z, v)

# 中文名 -> minerals-i18n 的 names
min_names = {}
for m in (mi.get("minerals") or []):
    if m.get("zh") and m.get("names"):
        min_names[m["zh"]] = m["names"]

raw = io.open(SRC, encoding="utf-8").read().splitlines()
rows = []
for line in raw:
    parts = line.split()
    if len(parts) < 6 or not parts[0].isdigit():
        continue
    idx = int(parts[0])
    # 中文名可能含空格？看格式：序号 中文名 英文名 估值 档位差 倍数
    zh = RENAMES.get(parts[1], parts[1])
    en = parts[2]
    try:
        est = float(parts[3])
        diff = None if parts[4] == "-" else float(parts[4])
        ratio = None if parts[5] == "-" else float(parts[5])
    except ValueError:
        print("跳过无法解析的行:", line[:60])
        continue
    rows.append({"order": idx, "zh": zh, "nameEn": en, "est": est, "tierDiff": diff, "ratio": ratio})

print("解析出 %d 条" % len(rows))

missing = []
for r in rows:
    names = {}
    row = zh_index.get(r["zh"])
    if row:
        for L in LANGS:
            v = re.sub(r"<[^<>]*>", "", row.get(L) or "").strip()
            if v:
                names[L] = v
    if not names and r["zh"] in min_names:
        names = dict(min_names[r["zh"]])
    r["names"] = names
    if len(names) < len(LANGS):
        missing.append((r["zh"], sorted(set(LANGS) - set(names))))

print("九语言齐全的: %d / %d" % (len(rows) - len(missing), len(rows)))
for zh, lack in missing[:15]:
    print("  缺 %-12s -> %s" % (zh, ",".join(lack)))

with io.open(OUT, "w", encoding="utf-8", newline="\n") as f:
    json.dump(rows, f, ensure_ascii=False, indent=1)
    f.write("\n")
print("写入", os.path.relpath(OUT, root))
