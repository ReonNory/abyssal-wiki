"""把 heat-deep 的温度数据按中文矿物名合并进 minerals.json。
映射来源：Data.cs 的 Gems 数组（En -> Name）。
输出更新后的 minerals.json 与合并报告。"""
import json
import re
from pathlib import Path

DEC = Path(r"F:\wiki\.tools\decompiled\Lapidary\Data.cs")
D = Path(r"F:\wiki\src\data")
REPORT = Path(r"F:\wiki\_heat_merge.txt")
RENAMES = json.loads(Path(__file__).with_name("mineral-renames.json").read_text(encoding="utf-8"))

data_cs = DEC.read_text(encoding="utf-8", errors="replace")

# Gems 段：Name / En 相邻
gem_block_start = data_cs.find("Gems = new Gem[161]")
gem_block = data_cs[gem_block_start:]
pairs = re.findall(r'Name = "([^"]*)",\s*En = "([^"]*)"', gem_block)
en2cn = {}
for cn, en in pairs:
    if en and cn and en not in en2cn:
        en2cn[en] = cn

heat = json.loads((D / "heat-deep.json").read_text(encoding="utf-8"))
mins = json.loads((D / "minerals.json").read_text(encoding="utf-8"))

# 已知补充映射（Gems 里没有、但能从矿物表推出来的）
EXTRA = {
    "StarDross": "星屑",
    "ManifoldResidue": "万向残留",
}

def to_lines(stages):
    out = []
    for st in stages:
        t = st["tempF"]
        t_str = str(int(t)) if float(t).is_integer() else str(t)
        eff = "；".join(st["effects"])
        out.append(f"{t_str}°F：{eff}")
    return out


by_cn = {}
unmapped = []
for key, stages in heat.items():
    cn = en2cn.get(key) or EXTRA.get(key)
    if not cn:
        unmapped.append(key)
        continue
    by_cn[RENAMES.get(cn, cn)] = to_lines(stages)

updated = 0
added = 0
missing_mineral = []
for m in mins:
    cn = m["name"]
    if cn in by_cn:
        new_lines = by_cn[cn]
        if m["tempChanges"] != new_lines:
            if m["tempChanges"]:
                updated += 1
            else:
                added += 1
            m["tempChanges"] = new_lines
    # 记录有温度数据但矿物表里没有这个名字的情况
for cn in by_cn:
    if not any(m["name"] == cn for m in mins):
        missing_mineral.append(cn)

(D / "minerals.json").write_text(json.dumps(mins, ensure_ascii=False, indent=1), encoding="utf-8")

lines = [
    f"Gems 映射到 {len(en2cn)} 个英文名",
    f"heat 键 {len(heat)} 个，成功映射 {len(by_cn)} 个，未映射 {len(unmapped)} 个",
    f"minerals.json 中：更新 {updated} 条、新增温度 {added} 条",
    f"有温度数据但矿物表里没这个名字：{len(missing_mineral)} 个",
    "",
    f"=== 未映射的 heat 键（{len(unmapped)}）===",
    ", ".join(sorted(unmapped)),
    "",
    f"=== 矿物表里缺的（{len(missing_mineral)}）===",
    ", ".join(sorted(missing_mineral)),
    "",
    "=== 温度样例 ===",
]
for m in mins:
    if m["tempChanges"][:2]:
        lines.append(f'{m["name"]}: {m["tempChanges"]}')
        if len(lines) > 90:
            break
REPORT.write_text("\n".join(lines), encoding="utf-8")
print("done")
