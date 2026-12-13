"""生成商人数据：分类、多语言名称、矿物统计（原矿商人）、描述。"""
import json
import re
from collections import defaultdict
from pathlib import Path

D = Path(r"F:\wiki\src\data")
LANGS = ["en", "zh-Hant", "ja", "ko", "de", "fr", "es", "ru", "pt-BR"]

mins = json.loads((D / "minerals.json").read_text(encoding="utf-8"))
loc = json.loads((D / "localization.json").read_text(encoding="utf-8"))


def clean(s):
    return re.sub(r"<[^>]*>", "", s or "").strip()


def zh(v):
    return clean(v.get("zh"))


# 名称 → locres 条目
name_index = {}
for v in loc.values():
    z = zh(v)
    if z:
        name_index.setdefault(z, v)

# 原矿商人统计
ore_merchants = defaultdict(lambda: {"lics": set(), "ores": set()})
for m in mins:
    for lic, arr in (m.get("sources") or {}).items():
        for item in arr:
            parts = item.split("|")
            if len(parts) == 2:
                nm = parts[0]
                ore_merchants[nm]["lics"].add(lic)
                ore_merchants[nm]["ores"].add(m["name"])

# 数据名 → 展示名
ALIAS = {"玉石与颜料商人": "玉石商人"}

GROUPS = [
    ("原矿商人", [
        "水晶商人", "矿工代表", "集市商人", "内贼", "考古学者", "玉石商人",
        "通气管样本中间人", "宝石饲育者", "矿权继承人", "信鼠训练师", "清垢工",
        "特许供货代表", "侵入体清除工头", "俱乐部供货人",
    ]),
    ("杂货商", ["梅森，工具商", "“茶商”卡玛拉·萨赫尼", "卖书的放贷人"]),
    ("委托人", ["收藏家", "缎白夫人", "大图书馆颜料师", "矿物猎人", "莱茵霍尔德，前跛行者", "香水大师"]),
    ("收购商", ["矿石收购商", "奥利弗，遗物收购人", "抱匣人", "威廉明娜，寰茵目录长", "灰衣来客"]),
    ("其他客人", ["异象研究者"]),
]

# 找描述的搜索词（全名可能在长句里只出现一部分）

# 锚点需与侧边栏链接一致
ANCHOR = {
    "梅森，工具商": "梅森",
    "“茶商”卡玛拉·萨赫尼": "卡玛拉",
    "卖书的放贷人": "放贷人",
    "莱茵霍尔德，前跛行者": "莱茵霍尔德",
    "奥利弗，遗物收购人": "奥利弗",
    "威廉明娜，寰茵目录长": "威廉明娜",
}

SEARCH = {
    "梅森，工具商": "梅森",
    "“茶商”卡玛拉·萨赫尼": "卡玛拉",
    "卖书的放贷人": "放贷人",
    "莱茵霍尔德，前跛行者": "莱茵霍尔德",
    "奥利弗，遗物收购人": "奥利弗",
    "威廉明娜，寰茵目录长": "威廉明娜",
}


def find_desc(name):
    key = SEARCH.get(name, name)
    for v in loc.values():
        z = zh(v)
        if len(z) > 12 and key in z:
            return v
    return None


rows = []
for group, names in GROUPS:
    for n in names:
        data_name = None
        for k in ore_merchants:
            if ALIAS.get(k) == n or k == n:
                data_name = k
                break
        stat = ore_merchants.get(data_name) if data_name else None
        entry = name_index.get(n)
        names_i18n = {}
        if entry:
            for l in LANGS:
                names_i18n[l] = clean(entry.get(l))
        # 描述
        d = find_desc(n)
        desc_i18n = {}
        desc_zh = ""
        if d:
            desc_zh = zh(d)
            for l in LANGS:
                desc_i18n[l] = clean(d.get(l))

        rows.append({
            "group": group,
            "zh": n,
            "names": names_i18n,
            "anchor": ANCHOR.get(n, n),
            "oreCount": len(stat["ores"]) if stat else None,
            "licCount": len(stat["lics"]) if stat else None,
            "descZh": desc_zh,
            "descs": desc_i18n,
        })

(D / "merchants.json").write_text(json.dumps({"langs": LANGS, "items": rows}, ensure_ascii=False, indent=1), encoding="utf-8")

rep = [f"条目 {len(rows)}"]
for r in rows:
    extra = f' 矿{r["oreCount"]} 执照{r["licCount"]}' if r["oreCount"] else ""
    rep.append(f'  [{r["group"]}] {r["zh"]:<20}{extra}  描述:{"有" if r["descZh"] else "无"}')
Path(r"F:\wiki\_merch_rep.txt").write_text("\n".join(rep), encoding="utf-8")
print("done")
