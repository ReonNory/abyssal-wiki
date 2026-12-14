"""用反编译出的 Gems[161] 补全 minerals.json：主要是缺失的英文名，
同时报告两边的差异（未实装条目、字段不一致等）。"""
import json
import re
from pathlib import Path

DEC = Path(r"F:\wiki\.tools\decompiled\Lapidary\Data.cs")
D = Path(r"F:\wiki\src\data")
REPORT = Path(r"F:\wiki\_gems_report.txt")
RENAMES = json.loads(Path(__file__).with_name("mineral-renames.json").read_text(encoding="utf-8"))

text = DEC.read_text(encoding="utf-8", errors="replace")
gem_block = text[text.find("Gems = new Gem[161]"):]

# 一个 Gem 块：Name / En / Cat / Lv / Color / Hex / Eff / Hard / Tough / Price
pat = re.compile(
    r'Name = "([^"]*)",\s*En = "([^"]*)",\s*Cat = "([^"]*)",\s*Lv = "([^"]*)",\s*'
    r'Color = "([^"]*)",\s*Hex = "([^"]*)",\s*Eff = "([^"]*)",\s*'
    r'Hard = ([^,]+),\s*Tough = ([^,]+),\s*Price = ([^,\n]+)',
    re.S,
)

gems = []
for m in pat.finditer(gem_block):
    name, en, cat, lv, color, hexv, eff, hard, tough, price = m.groups()
    gems.append({
        "name": name, "en": en, "cat": cat, "lv": lv, "color": color,
        "hex": hexv, "eff": eff,
        "hard": None if hard.strip() == "null" else int(hard),
        "tough": None if tough.strip() == "null" else int(tough),
        "price": None if price.strip() == "null" else float(price),
    })

# 排除未实装
implemented = [g for g in gems if "未实现" not in g["en"] and "未实装" not in g["en"]]
unimpl = [g for g in gems if g not in implemented]

mins = json.loads((D / "minerals.json").read_text(encoding="utf-8"))
by_cn = {RENAMES.get(g["name"], g["name"]): g for g in implemented}

filled_en = 0
conflicts = []
missing_in_gems = []

for m in mins:
    g = by_cn.get(m["name"])
    if not g:
        missing_in_gems.append(m["name"])
        continue
    if not m["nameEn"] and g["en"]:
        m["nameEn"] = g["en"]
        filled_en += 1
    # 记录字段差异（仅作参考，不覆盖 Excel）
    if m.get("category") and g["cat"] and m["category"] != g["cat"]:
        conflicts.append(f'{m["name"]}: 类别 Excel={m["category"]} / Gems={g["cat"]}')
    if m.get("grade") and g["lv"] and m["grade"].replace(" ", "") != g["lv"].replace(" ", ""):
        conflicts.append(f'{m["name"]}: 等级 Excel={m["grade"]} / Gems={g["lv"]}')

(D / "minerals.json").write_text(json.dumps(mins, ensure_ascii=False, indent=1), encoding="utf-8")

# 补进来的玻璃块
glass = [m for m in mins if "玻璃" in m["name"]]
lines = [
    f"Gems 解析到 {len(gems)} 条，其中已实装 {len(implemented)}、未实装 {len(unimpl)}",
    f"未实装: " + "、".join(g["name"] for g in unimpl),
    "",
    f"minerals.json 补上英文名: {filled_en} 条",
    f"现在有英文名: {sum(1 for m in mins if m['nameEn'])} / {len(mins)}",
    "",
    f"Gems 里有但 Excel 里没有的矿物: {len([g for g in implemented if g['name'] not in {m['name'] for m in mins}])}",
    "、".join(g["name"] for g in implemented if g["name"] not in {m["name"] for m in mins}),
    "",
    f"=== 玻璃块（{len(glass)}）===",
]
for m in glass:
    lines.append(f'  {m["name"]} | {m["nameEn"]} | 类别={m["category"]} | 单价={m["unitPrice"]}')
lines.append("")
lines.append(f"=== 字段差异（{len(conflicts)} 条，仅供参考）===")
lines.extend("  " + c for c in conflicts[:30])

REPORT.write_text("\n".join(lines), encoding="utf-8")
print("done")
