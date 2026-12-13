"""矿石异象数据：名称（游戏官方十语）+ 描述。
候选来自图鉴截图 + 本地化搜索 + 游戏资源目录（Anomaly_SurfaceAttach 等）。
未解锁的部分无法确认，数据里保留但标记。"""
import json
import re
from pathlib import Path

D = Path(r"F:\wiki\src\data")
LANGS = ["en", "zh-Hant", "ja", "ko", "de", "fr", "es", "ru", "pt-BR"]

loc = json.loads((D / "localization.json").read_text(encoding="utf-8"))


def clean(s):
    return re.sub(r"<[^>]*>", "", s or "").strip()


def zh(v):
    return clean(v.get("zh"))


def en(v):
    return clean(v.get("en"))


# 图鉴里已确认的 + 资源目录里存在的同类
CANDIDATES = [
    {"zh": "矿石杜鹃", "kw": "杜鹃", "group": "附着", "confirmed": True},
    {"zh": "矿石伞菌", "kw": "伞菌", "group": "附着", "confirmed": True},
    {"zh": "地下河藤壶", "kw": "藤壶", "group": "附着", "confirmed": True},
    {"zh": "封印桩", "kw": "封印桩", "group": "附着", "confirmed": True},
    {"zh": "地桩赘生物", "kw": "地桩赘生物", "group": "赘生", "confirmed": True},
    {"zh": "尖刺赘生物", "kw": "尖刺赘生物", "group": "赘生", "confirmed": True},
    {"zh": "放电赘生物", "kw": "放电赘生物", "group": "赘生", "confirmed": True},
    {"zh": "电流赘生物", "kw": "电流赘生物", "group": "赘生", "confirmed": True},
    {"zh": "矿石蘑菇", "kw": "蘑菇", "group": "附着", "confirmed": False},
]

rows = []
for c in CANDIDATES:
    hit = [v for v in loc.values() if zh(v) == c["zh"]]
    names = {}
    if hit:
        for l in LANGS:
            names[l] = clean(hit[0].get(l))
    # 描述：找提到关键词的长句（优先含「通常有更高品质」「附着」「抑制」等描述性措辞）
    desc = ""
    descs = {}
    for v in loc.values():
        z = zh(v)
        if len(z) > 15 and c["kw"] in z:
            desc = z
            for l in LANGS:
                descs[l] = clean(v.get(l))
            break
    rows.append({
        "zh": c["zh"],
        "en": names.get("en", ""),
        "names": names,
        "group": c["group"],
        "confirmed": c["confirmed"],
        "descZh": desc,
        "descs": descs,
    })

out = {"langs": LANGS, "items": rows}
(D / "anomalies.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")

rep = [f"条目: {len(rows)}"]
for r in rows:
    rep.append(f"  {r['zh']:<10} {r['en']:<24} 描述:{'有' if r['descZh'] else '无'}  已确认:{r['confirmed']}")
Path(r"F:\wiki\_anom_rep.txt").write_text("\n".join(rep), encoding="utf-8")
print("done")
