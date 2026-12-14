"""解析 ILSpy 反编译出的 C# 数据文件，导出为 wiki 用的 JSON。
只读反编译产物，不执行原程序。
"""
import json
import re
from pathlib import Path

SRC = Path(r"F:\wiki\.tools\decompiled\Lapidary")
OUT = Path(r"F:\wiki\src\data")
OUT.mkdir(parents=True, exist_ok=True)
RENAMES = json.loads(Path(__file__).with_name("mineral-renames.json").read_text(encoding="utf-8"))

report = []


def read(name):
    return (SRC / name).read_text(encoding="utf-8", errors="replace")


def slice_between(text, start_pat, end_pat):
    s = re.search(start_pat, text)
    if not s:
        return ""
    e = re.search(end_pat, text[s.end():])
    return text[s.end(): s.end() + e.start()] if e else text[s.end():]


# ───────────────────────── Data.cs ─────────────────────────
data_cs = read("Data.cs")

# 执照名
lic = re.search(r"LicNames = new string\[13\]\s*\{(.*?)\}", data_cs, re.S)
licenses = re.findall(r'"([^"]+)"', lic.group(1)) if lic else []

# 类别顺序
cat = re.search(r"CatOrder = new string\[12\]\s*\{(.*?)\}", data_cs, re.S)
categories = re.findall(r'"([^"]+)"', cat.group(1)) if cat else []

# 30 个体素档
tier_block = re.search(r"Tiers = new string\[30\]\s*\{(.*?)\}\s*;", data_cs, re.S)
tier_names = re.findall(r'"([^"]+)"', tier_block.group(1)) if tier_block else []
tiers = []
for t in tier_names:
    m = re.match(r"(\d+)g(.+)", t)
    tiers.append({"label": t, "g": int(m.group(1)) if m else None, "shape": m.group(2) if m else t})

# 阶段
stage_block = re.search(r"Stages = new string\[3\]\s*\{(.*?)\}\s*;", data_cs, re.S)
stages = re.findall(r'"([^"]+)"', stage_block.group(1)) if stage_block else []
cost_block = re.search(r"StageCost = new string\[3\]\s*\{(.*?)\}\s*;", data_cs, re.S)
stage_costs = re.findall(r'"([^"]+)"', cost_block.group(1)) if cost_block else []

# 16 种切法
cuts_block = slice_between(data_cs, r"Cuts = new Cut\[16\]", r"public static readonly UtilCell")
cuts = []
for m in re.finditer(
    r'Short = "([^"]+)",\s*Cn = "([^"]+)",\s*Cls = "([^"]+)",\s*Gain = ([\d.]+),\s*Stage = (\d+)',
    cuts_block,
):
    cuts.append({
        "short": m.group(1),
        "cn": m.group(2),
        "cls": m.group(3),
        "gain": float(m.group(4)),
        "stage": int(m.group(5)),
    })

# 利用率矩阵 16 × 30
util_block = slice_between(data_cs, r"Util = new UtilCell\[16\]", r"public static readonly Mineral")
cells = re.findall(r"V = ([\d.]+),\s*M = (true|false)", util_block)
util_matrix = []
for i in range(0, len(cells), 30):
    chunk = cells[i:i + 30]
    if len(chunk) < 30:
        break
    util_matrix.append([{"v": float(v), "m": (mb == "true")} for v, mb in chunk])

# 29 种矿物的矿石形状
min_block = slice_between(data_cs, r"Minerals = new Mineral\[29\]", r"CategoryNames")
minerals_shape = []
for m in re.finditer(
    r'En = "([^"]+)",\s*Cn = "([^"]+)",\s*G = new int\[(\d+)\]\s*\{([^}]*)\},\s*Shape = new string\[\d+\]\s*\{([^}]*)\}',
    min_block,
):
    gs = [int(x) for x in re.findall(r"-?\d+", m.group(4))]
    shapes = re.findall(r'"([^"]+)"', m.group(5))
    minerals_shape.append({
        "en": m.group(1),
        "cn": m.group(2),
        "ores": [{"g": g, "shape": s} for g, s in zip(gs, shapes)],
    })

# 8 种形状 -> (重量, 档位)
st_block = slice_between(data_cs, r"ShapeTiers = new ShapeTier\[8\]", r"public static readonly Gem")
shape_tiers = []
for m in re.finditer(
    r'Shape = "([^"]+)",\s*G = new int\[(\d+)\]\s*\{([^}]*)\},\s*Tier = new int\[\d+\]\s*\{([^}]*)\}',
    st_block,
):
    gs = [int(x) for x in re.findall(r"-?\d+", m.group(3))]
    ts = [int(x) for x in re.findall(r"-?\d+", m.group(4))]
    shape_tiers.append({"shape": m.group(1), "pairs": [{"g": g, "tier": t} for g, t in zip(gs, ts)]})

faceting = {
    "licenses": licenses,
    "categories": categories,
    "stages": stages,
    "stageCosts": stage_costs,
    "tiers": tiers,
    "cuts": cuts,
    "util": util_matrix,
    "mineralsShape": minerals_shape,
    "shapeTiers": shape_tiers,
}
(OUT / "faceting-deep.json").write_text(json.dumps(faceting, ensure_ascii=False, indent=1), encoding="utf-8")
report.append(f"faceting: 切法 {len(cuts)} / 体素档 {len(tiers)} / 利用率矩阵 {len(util_matrix)}×{len(util_matrix[0]) if util_matrix else 0} / 矿物形状 {len(minerals_shape)} / 形状档 {len(shape_tiers)}")

# ───────────────────────── HunterData.cs ─────────────────────────
hunter_cs = read("HunterData.cs")

base_prices_m = re.search(r"BasePrices = new int\[9\]\s*\{([^}]*)\}", hunter_cs, re.S)
base_prices = [int(x) for x in re.findall(r"\d+", base_prices_m.group(1))] if base_prices_m else []

spec_block = slice_between(hunter_cs, r"Specials = new HunterSpecial\[14\]", r"^}")
specials = []
for m in re.finditer(
    r'Clue = "([^"]*)",\s*Name = "([^"]*)",\s*En = "([^"]*)",\s*Price = (\d+),\s*License = (\d+),\s*Guaranteed = (true|false),\s*Repeatable = (true|false),\s*OnceOnly = (true|false),\s*Weight = ([\d.]+),\s*CooldownDays = (\d+),\s*Note = "([^"]*)"',
    spec_block,
):
    specials.append({
        "clue": m.group(1),
        "name": m.group(2),
        "en": m.group(3),
        "price": int(m.group(4)),
        "license": int(m.group(5)),
        "guaranteed": m.group(6) == "true",
        "repeatable": m.group(7) == "true",
        "onceOnly": m.group(8) == "true",
        "weight": float(m.group(9)),
        "cooldownDays": int(m.group(10)),
        "note": m.group(11),
    })

miner_block = slice_between(hunter_cs, r"Minerals = new HunterMineral\[103\]", r"Specials = new HunterSpecial")
hunter_minerals = []
for m in re.finditer(
    r'Name = "([^"]*)",\s*En = "([^"]*)",\s*Cat = "([^"]*)",\s*Lv = "([^"]*)",\s*License = (\d+),\s*BasePrice = (\d+),\s*QualityPrices = new int\?\[3\]\s*\{([^}]*)\},\s*CooldownDays = (\d+)',
    miner_block,
):
    qp = re.findall(r"null|(\d+)", m.group(7))
    hunter_minerals.append({
        "name": RENAMES.get(m.group(1), m.group(1)),
        "en": m.group(2),
        "cat": m.group(3),
        "lv": m.group(4),
        "license": int(m.group(5)),
        "basePrice": int(m.group(6)),
        "qualityPrices": [None if not x else int(x) for x in qp],
        "cooldownDays": int(m.group(8)),
    })

hunter = {"basePrices": base_prices, "specials": specials, "minerals": hunter_minerals}
(OUT / "hunter-deep.json").write_text(json.dumps(hunter, ensure_ascii=False, indent=1), encoding="utf-8")
report.append(f"hunter: 特殊线索 {len(specials)} / 常规名录 {len(hunter_minerals)}")

# ───────────────────────── HeatData.cs ─────────────────────────
heat_cs = read("HeatData.cs")
heat = {}
for m in re.finditer(r'\{\s*"([A-Za-z0-9_]+)",\s*new HeatStage\[(\d+)\]', heat_cs):
    key = m.group(1)
    # 取该键后到下一个键之前的片段
    start = m.end()
    nxt = re.search(r'\{\s*"([A-Za-z0-9_]+)",\s*new HeatStage\[\d+\]', heat_cs[start:])
    seg = heat_cs[start: start + nxt.start()] if nxt else heat_cs[start:]
    stages_found = []
    for sm in re.finditer(r"TempF = ([\d.]+),\s*Effects = new HeatEffect\[\d+\]\s*\{(.*?)\}\s*\}", seg, re.S):
        texts = re.findall(r'Text = "([^"]*)"', sm.group(2))
        stages_found.append({"tempF": float(sm.group(1)), "effects": texts})
    heat[key] = stages_found

(OUT / "heat-deep.json").write_text(json.dumps(heat, ensure_ascii=False, indent=1), encoding="utf-8")
report.append(f"heat: {len(heat)} 种矿物有温度表，共 {sum(len(v) for v in heat.values())} 个温度阶段")

# ───────────────────────── RelicData.cs ─────────────────────────
relic_cs = read("RelicData.cs")
relic_block = slice_between(relic_cs, r"All = new Relic\[23\]", r"^\}")
relics = []
for m in re.finditer(
    r'Name = "([^"]*)",\s*En = "([^"]*)",\s*Effect = "([^"]*)",\s*EffectAttr = "([^"]*)",\s*EffectValue = ([-\d.]+),\s*HasEffectValue = (true|false),\s*Desc = "([^"]*)"',
    relic_block,
):
    relics.append({
        "name": m.group(1),
        "en": m.group(2),
        "effect": m.group(3),
        "effectAttr": m.group(4),
        "effectValue": float(m.group(5)),
        "hasEffectValue": m.group(6) == "true",
        "desc": m.group(7),
    })

(OUT / "relics-deep.json").write_text(json.dumps(relics, ensure_ascii=False, indent=1), encoding="utf-8")
report.append(f"relics: {len(relics)}")

Path(r"F:\wiki\_parse_report.txt").write_text("\n".join(report), encoding="utf-8")
print("done")
