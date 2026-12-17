"""把《正式版宝石速查》全量导出为结构化 JSON，供 wiki 页面使用。

实测表结构（openpyxl, 0 基）：
  row1  标题
  row2  说明：吸引力/刻面效果与价格正相关
  row3  全矿物表类别总览
  row4  主表头：  [0]类别 [1]名称 [2]宝石等级 [3]硬度 [4]韧度 [5]单位价格
                  [6]显色 [7]刻面宝石效果 [8]获取途径 [19]温度变化
  row5  执照子表头：[8]铜 [9]银 [10]金 [11]水晶 [12]祖母绿 [13]蓝宝石
                  [14]红宝石 [15]钻石 [16]大师 | [17]拍卖行/特殊 | [18]矿物猎人|特殊委托
  row6+ 数据；[0] 类别为纵向合并单元格，只在组首行有值
"""
import json
import re
import openpyxl
from pathlib import Path

SRC = r"C:\Users\NN\Desktop\新建文件夹\正式版宝石速查1.0.2.xlsx"
OUT = Path(r"F:\wiki\src\data\minerals.json")
SUMMARY = Path(r"F:\wiki\_export_summary.txt")

# 游戏更新后官方改名的矿物（Excel 里还是旧名）：旧名 → 新名
RENAMES = json.loads(Path(__file__).with_name("mineral-renames.json").read_text(encoding="utf-8"))


def canonical_mineral(name):
    return RENAMES.get(name, name)

LICENSE_COLS = ["铜执照", "银执照", "金执照", "水晶执照", "祖母绿执照",
                "蓝宝石执照", "红宝石执照", "钻石执照", "大师执照"]

wb = openpyxl.load_workbook(SRC, data_only=True)
records = []


def norm_grade(s: str) -> str:
    """把等级统一成「N 级」（Excel 里有过 `10级` 没空格的写法，筛选时按数字比较会出错）。"""
    s = (s or "").strip()
    m = re.match(r"^(\d+)\s*级$", s)
    return f"{m.group(1)} 级" if m else s


def cell(row, idx):
    v = row[idx] if idx < len(row) else None
    if v is None:
        return ""
    if isinstance(v, float) and v.is_integer():
        v = int(v)
    return str(v).strip()


def split_lines(text):
    if not text:
        return []
    return [p.strip() for p in re.split(r"[\r\n]+", text) if p.strip()]


# 表格里用的是旧称呼，游戏本地化里叫「玉石商人」（与 build-merchants.py 的 ALIAS 保持一致）
ALIAS = {"玉石与颜料商人": "玉石商人"}


def alias(s):
    for k, v in ALIAS.items():
        s = s.replace(k, v)
    return s


def split_special_and_commission(special: list, hunter: list):
    """[17] 拍卖行/特殊 与 [18] 矿物猎人|特殊委托 都是获取途径。
    [17] 里混着「【委托】香水大师」这类是 NPC 需要这种矿（NPC 委托玩家交付），
    不是获取途径，归到 commission。
    矿物猎人是玩家委托 NPC 获取，属于获取途径，留在 special。"""
    moved = [s for s in special if s.startswith("【委托】")]
    if moved:
        special = [s for s in special if not s.startswith("【委托】")]
    special = special + hunter
    return special, moved


# 2026-12-17：从游戏委托资产（Narrative/InteractiveEntities/.../RequestPreset_*.uasset）
# 反查补出的「矿物 → 委托人」关系。只统计委托单明确要求的矿物/主石。
# Excel [17] 列里没有这些，直接合并，避免重跑 export 时回退。
EXTRA_COMMISSIONS = {
    "斋戒石": ["【委托】香水大师"],
    "错时岩": ["【委托】收藏家"],
    "腐化之母": ["【委托】收藏家"],
    "告解石": ["【委托】放贷人"],
    "俯首石": ["【委托】放贷人"],
    "静默石": ["【委托】缎白夫人"],
    "盲者烛": ["【委托】缎白夫人"],
    "青金石": ["【委托】大图书馆颜料师"],
    "孔雀石": ["【委托】大图书馆颜料师"],
    "朱砂": ["【委托】大图书馆颜料师"],
    "识宫青": ["【委托】大图书馆颜料师"],
    "红食色者": ["【委托】大图书馆颜料师"],
    "绿食色者": ["【委托】大图书馆颜料师"],
    "红宝石": ["【委托】上师", "【委托】前跛行者"],
    "蓝宝石": ["【委托】上师", "【委托】前跛行者"],
    "眩光晶": ["【委托】前跛行者"],
    "蓝钻石": ["【委托】前跛行者", "【委托】威廉明娜，寰茵目录长"],
    "钻石": ["【委托】前跛行者", "【委托】威廉明娜，寰茵目录长"],
    "红色绿柱石": ["【委托】器具经办人"],
    "粉色钻石": ["【委托】器具经办人"],
}

for ws in wb.worksheets:
    current_category = ""
    for row in ws.iter_rows(values_only=True):
        name = cell(row, 1)
        if not name or name == "名称":
            continue

        category = cell(row, 0)
        if category:
            current_category = category

        sources = {}
        for offset, lic in enumerate(LICENSE_COLS):
            vals = split_lines(cell(row, 8 + offset))
            if vals:
                sources[lic] = [alias(v) for v in vals]

        special, commission = split_special_and_commission(
            [alias(v) for v in split_lines(cell(row, 17))],
            [alias(v) for v in split_lines(cell(row, 18))],
        )

        records.append({
            "sheet": ws.title,
            "category": current_category,
            "name": canonical_mineral(name),
            "nameEn": "",
            "grade": norm_grade(cell(row, 2)),
            "hardness": cell(row, 3),
            "toughness": cell(row, 4),
            "unitPrice": cell(row, 5),
            "color": cell(row, 6),
            "effect": cell(row, 7),
            "sources": sources,
            "special": special,
            "commission": commission,
            "tempChanges": split_lines(cell(row, 19)),
        })

# 合并游戏委托资产反查的委托关系（去重；已有条目保留在前）
for r in records:
    for c in EXTRA_COMMISSIONS.get(r["name"], []):
        if c not in r["commission"]:
            r["commission"].append(c)

# 合并催化表里的英译名（只覆盖 88 种催化矿种）
name_map_path = Path(r"C:\Users\NN\Desktop\新建文件夹\催化预测\催化预测\name_map.json")
if name_map_path.exists():
    name_map = json.loads(name_map_path.read_text(encoding="utf-8"))
    zh_to_en = {canonical_mineral(v): k for k, v in name_map.items()}
    for r in records:
        r["nameEn"] = zh_to_en.get(r["name"], "")

OUT.parent.mkdir(parents=True, exist_ok=True)
OUT.write_text(json.dumps(records, ensure_ascii=False, indent=1), encoding="utf-8")

lines = []
lines.append(f"总条目: {len(records)}")
lines.append(f"有英译名: {sum(1 for r in records if r['nameEn'])}")
lines.append(f"有温度变化: {sum(1 for r in records if r['tempChanges'])}")
lines.append(f"有获取途径: {sum(1 for r in records if r['sources'])}")
lines.append("")
lines.append("=== 类别分布 ===")
cats = {}
for r in records:
    cats[r["category"]] = cats.get(r["category"], 0) + 1
for k, v in cats.items():
    lines.append(f"  {k}: {v}")
lines.append("")
lines.append("=== 各 sheet 条目 ===")
sheets = {}
for r in records:
    sheets[r["sheet"]] = sheets.get(r["sheet"], 0) + 1
for k, v in sheets.items():
    lines.append(f"  {k}: {v}")
lines.append("")
lines.append("=== 前 5 条样例 ===")
for r in records[:5]:
    lines.append(f"  {r['name']} | {r['category']} | {r['grade']} | 硬{r['hardness']} 韧{r['toughness']} | {r['unitPrice']} | {r['effect']} | 英:{r['nameEn']} | 温度:{r['tempChanges']}")
SUMMARY.write_text("\n".join(lines), encoding="utf-8")
print("done")
