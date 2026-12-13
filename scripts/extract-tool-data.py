"""从 .NET #US 字符串表里抽取结构化数据（按区间边界定位，避免正则漏项）。
输出 src/data/from-tool.json。"""
import json
import re
from pathlib import Path

SRC = Path(r"F:\wiki\_us_strings.txt")
OUT = Path(r"F:\wiki\src\data\from-tool.json")

raw = SRC.read_text(encoding="utf-8").splitlines()
lines = [ln.replace("\ufffd", "").strip() for ln in raw]


def idx_of(text, start=0):
    for i in range(start, len(lines)):
        if lines[i] == text:
            return i
    return -1


data = {}

# ── 切法：从第一条切法名到「觉知上限」之前，每两行一组（中文 / 英文）
start = idx_of("阿斯切法")
if start < 0:
    start = idx_of("长方阶梯切法")
end = idx_of("觉知上限")
cuts = []
i = start
while i < end and start >= 0:
    zh = lines[i]
    en = lines[i + 1] if i + 1 < len(lines) else ""
    if zh and en and re.search(r"[\u4e00-\u9fff]", zh):
        cuts.append({"zh": zh, "en": en})
    i += 2
data["cuts"] = cuts

# ── 遗物：Relic_ 行，前一行中文名，后一行可能是加成
PCT = re.compile(r"^[+\-]?\d+(\.\d+)?%$|^\+\d+ 天$|^特殊/无属性$")
relics = []
for i, ln in enumerate(lines):
    if ln.startswith("Relic_"):
        name_zh = lines[i - 1] if i > 0 else ""
        bonus = ""
        desc_parts = []
        j = i + 1
        if j < len(lines) and PCT.match(lines[j]):
            bonus = lines[j]
            j += 1
        while j < len(lines) and lines[j] and not lines[j].startswith("Relic_") and not PCT.match(lines[j]):
            desc_parts.append(lines[j])
            j += 1
            if len(desc_parts) >= 3:
                break
        relics.append({
            "name": name_zh,
            "asset": ln.replace("Relic_", ""),
            "bonus": bonus,
            "desc": " ".join(desc_parts),
        })
data["relics"] = relics

# ── 特殊线索谜面：从「能吞噬颜色的矿物」到「冷却」之前
cs = idx_of("能吞噬颜色的矿物")
ce = idx_of("冷却 ", cs if cs >= 0 else 0)
if ce < 0:
    ce = idx_of("冷却", cs if cs >= 0 else 0)
clues = []
if cs >= 0 and ce > cs:
    clues = [ln for ln in lines[cs:ce] if ln]
data["clueHints"] = clues

# ── 矿石货源 ID
data["oreIds"] = [ln for ln in lines if re.match(r"^(Special/)?Ore_R\d", ln)]

# ── 属性效果：中文效果名 + 紧随英文（限定区间，避免噪声）
es = idx_of("觉知上限")
ee = idx_of("货源（执照/商人/拍卖/猎人）", es if es >= 0 else 0)
effects = []
if es >= 0 and ee > es:
    i = es
    while i < ee:
        zh = lines[i]
        nxt = lines[i + 1] if i + 1 < len(lines) else ""
        if re.search(r"[\u4e00-\u9fff]", zh) and re.match(r"^[A-Za-z][A-Za-z0-9 /&'\-]*$", nxt) and len(nxt) > 1:
            effects.append({"zh": zh, "en": nxt})
            i += 2
        else:
            i += 1
data["effects"] = effects

OUT.parent.mkdir(parents=True, exist_ok=True)
OUT.write_text(json.dumps(data, ensure_ascii=False, indent=1), encoding="utf-8")

report = [
    f"切法: {len(data['cuts'])}",
    f"遗物: {len(data['relics'])}",
    f"线索谜面: {len(data['clueHints'])}",
    f"矿石货源ID: {len(data['oreIds'])}",
    f"属性效果: {len(data['effects'])}",
    "",
    "=== 切法 ===",
]
for c in data["cuts"]:
    report.append(f"  {c['zh']} / {c['en']}")
report.append("=== 遗物 ===")
for r in data["relics"]:
    report.append(f"  {r['name']} {r['bonus']}")
report.append("=== 线索 ===")
for c in data["clueHints"]:
    report.append(f"  {c}")
report.append("=== 效果（前 20）===")
for e in data["effects"][:20]:
    report.append(f"  {e['zh']} / {e['en']}")
Path(r"F:\wiki\_tool_extract_report.txt").write_text("\n".join(report), encoding="utf-8")
print("ok")
