"""把 10 种语言的 locres CSV 按 key 合并成多语言对照表，并做统计。"""
import csv
import json
from pathlib import Path

DIR = Path(r"F:\wiki\.tools\locres")
OUT = Path(r"F:\wiki\src\data\localization.json")
REPORT = Path(r"F:\wiki\_loc_report.txt")

LANGS = ["en", "zh", "zh-Hant", "pt-BR", "es", "de", "fr", "ja", "ko", "ru"]

merged = {}   # key -> {lang: text}
order = []

for lang in LANGS:
    p = DIR / f"{lang}.csv"
    with p.open(encoding="utf-8-sig", newline="") as f:
        reader = csv.reader(f)
        header = next(reader, None)
        for row in reader:
            if len(row) < 2:
                continue
            key = row[0].strip()
            text = row[1] if len(row) > 1 else ""
            if not key:
                continue
            if key not in merged:
                merged[key] = {}
                order.append(key)
            merged[key][lang] = text

# 统计
stats = []
stats.append(f"合并条目数: {len(merged)}")
stats.append(f"CSV 表头: {header}")
nonempty = {l: sum(1 for k in merged if merged[k].get(l)) for l in LANGS}
stats.append("")
stats.append("=== 各语言非空条目数 ===")
for l in LANGS:
    stats.append(f"  {l:<8} {nonempty[l]}")

# 有多少条目在所有语言都有
all_langs = sum(1 for k in merged if all(merged[k].get(l) for l in LANGS))
stats.append("")
stats.append(f"10 种语言都有的条目: {all_langs}")

# 样例：找几条中文里像物品/矿物名的
stats.append("")
stats.append("=== 样例（中文条目 + 各语言）===")
samples = []
for k in order:
    zh = merged[k].get("zh", "")
    if zh in ("紫水晶", "尖晶石", "钻石", "矿石工具使用速度", "圆形明亮式切割法", "活化", "腐化之母"):
        samples.append(k)
for k in samples:
    stats.append(f"--- {k}")
    for l in LANGS:
        stats.append(f"    {l:<8} {merged[k].get(l, '')}")

# 保存
compact = {k: merged[k] for k in order}
OUT.parent.mkdir(parents=True, exist_ok=True)
OUT.write_text(json.dumps(compact, ensure_ascii=False), encoding="utf-8")
stats.append("")
stats.append(f"输出: {OUT}  ({OUT.stat().st_size/1024:.0f} KB)")

REPORT.write_text("\n".join(stats), encoding="utf-8")
print("done")
