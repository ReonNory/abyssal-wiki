"""解析赌石货源 ID 的结构：档位 / 货源类型 / 状态 / 拍卖场次。
数据源：反编译出的 RelicData.cs 里的 Sources.Ores 字符串列表。"""
import json
import re
from collections import Counter, defaultdict
from pathlib import Path

SRC = Path(r"F:\wiki\.tools\decompiled\Lapidary\RelicData.cs")
OUT = Path(r"F:\wiki\src\data\ore-sources.json")
REPORT = Path(r"F:\wiki\_ore_report.txt")

text = SRC.read_text(encoding="utf-8", errors="replace")
ids = sorted(set(re.findall(r'"((?:Special/)?Ore_R\d[^"]*)"', text)))

VENUES = ["拍卖会", "特邀场", "内场", "外场"]
STATES = ["富集", "活化", "遗物", "伪装"]

records = []
for raw in ids:
    s = raw
    special = s.startswith("Special/")
    if special:
        s = s[len("Special/"):]

    m = re.match(r"Ore_(R\d)_(.+)", s)
    if not m:
        records.append({"raw": raw, "special": special, "parsed": False})
        continue
    tier = m.group(1)
    rest = m.group(2)

    # 场次
    venue = None
    for v in VENUES:
        if rest.startswith(v + "_"):
            venue = v
            rest2 = rest[len(v) + 1:]
            break
    else:
        rest2 = rest

    # 状态（可能在结尾，也可能在中间）
    states = []
    for st in STATES:
        if rest2 == st or rest2.endswith("_" + st):
            states.append(st)
            rest2 = rest2[: -(len(st) + 1)]
        elif ("_" + st + "_") in rest2:
            states.append(st)
            rest2 = rest2.replace("_" + st + "_", "_")
        elif rest2.startswith(st + "_"):
            states.append(st)
            rest2 = rest2[len(st) + 1:]
    if venue is None:
        # 场次也可能出现在状态之后
        for v in VENUES:
            if rest2.startswith(v + "_"):
                venue = v
                rest2 = rest2[len(v) + 1:]
                break

    records.append({
        "raw": raw,
        "special": special,
        "tier": tier,
        "kind": rest2.replace("_", "/") if rest2 else "",
        "venue": venue,
        "states": states,
        "parsed": True,
    })

parsed = [r for r in records if r.get("parsed")]

# 统计
by_tier = Counter(r["tier"] for r in parsed)
by_kind = Counter(r["kind"] for r in parsed)
by_state = Counter(s for r in parsed for s in r["states"])
by_venue = Counter(r["venue"] for r in parsed if r["venue"])
special_count = sum(1 for r in parsed if r["special"])

OUT.write_text(json.dumps(records, ensure_ascii=False, indent=1), encoding="utf-8")

lines = [
    f"货源 ID 总数: {len(records)}（可解析 {len(parsed)}）",
    f"Special 前缀（特殊矿种）: {special_count}",
    "",
    "=== 按档位 ===",
]
for k, v in sorted(by_tier.items()):
    lines.append(f"  {k}: {v}")
lines.append("")
lines.append("=== 按货源类型（去掉档位/状态/场次后）===")
for k, v in by_kind.most_common():
    lines.append(f"  {k or '(空)'}: {v}")
lines.append("")
lines.append("=== 状态出现次数 ===")
for k, v in by_state.most_common():
    lines.append(f"  {k}: {v}")
lines.append("")
lines.append("=== 拍卖场次 ===")
for k, v in by_venue.most_common():
    lines.append(f"  {k}: {v}")
lines.append("")
lines.append("=== 全部 ID 明细 ===")
for r in parsed:
    tag = []
    if r["special"]:
        tag.append("特殊")
    tag.append(r["tier"])
    if r["venue"]:
        tag.append(r["venue"])
    if r["states"]:
        tag.append("+".join(r["states"]))
    lines.append(f'  {" ".join(tag):<22} {r["raw"]}')
REPORT.write_text("\n".join(lines), encoding="utf-8")
print("done")
