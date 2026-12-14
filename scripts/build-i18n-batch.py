"""为剩余页面生成多语言术语数据：
   - 遗物：名称 / 描述 / 作用属性
   - 猎人：线索 / 矿物名 / 执照
   - 刻面：切法 / 效果 / 执照
输出到 src/data/*-i18n.json。覆盖不到的条目会留空，由页面 fallback 到中文。"""
import json
import re
from pathlib import Path

D = Path(r"F:\wiki\src\data")
REPORT = Path(r"F:\wiki\_i18n_batch.txt")
LANGS = ["en", "zh-Hant", "ja", "ko", "de", "fr", "es", "ru", "pt-BR"]

loc = json.loads((D / "localization.json").read_text(encoding="utf-8"))
relics = json.loads((D / "relics-deep.json").read_text(encoding="utf-8"))
hunter = json.loads((D / "hunter-deep.json").read_text(encoding="utf-8"))
fac = json.loads((D / "faceting-deep.json").read_text(encoding="utf-8"))

# 引号与其他包装字符，匹配前先剥掉
WRAPPERS = '\u201c\u201d"\u300c\u300d\u300e\u300f\u2018\u2019\''


def norm(s):
    """归一化后再比对。

    有些文本被我们加工过（数据里换行、locres 里是 \\r\\n；书名在 locres 里带《》），
    不归一化就会匹配失败、整条退回中文——遗物有 7 条描述就是这么丢的。
    """
    if not s:
        return ''
    s = re.sub(r"<[^>]*>", "", s)
    s = s.replace('\\r\\n', '\n').replace('\\n', '\n').replace('\r\n', '\n').replace('\r', '\n')
    s = re.sub(r'[ \t]*\n[ \t\n]*', '\n', s)
    s = s.strip().strip(WRAPPERS).strip()
    return s


zh_index = {}
for k, v in loc.items():
    zh = norm(v.get("zh") or "")
    if zh:
        zh_index.setdefault(zh, []).append(v)


def lookup(text, strict=True):
    if not text:
        return None
    t = norm(text)
    rows = zh_index.get(t)
    if not rows:
        return None
    out = {}
    for l in LANGS:
        cands = [norm(r.get(l) or "") for r in rows]
        cands = [c for c in cands if c]
        if not cands:
            return None if strict else out
        out[l] = cands[0]
    return out


report = []

# ── 遗物 ──
relic_rows = []
miss_desc = 0
for r in relics:
    nm = lookup(r["name"])
    ds = lookup(r["desc"])
    if r["desc"] and not ds:
        miss_desc += 1
    relic_rows.append({
        "zh": r["name"],
        "names": nm or {},
        "descZh": r["desc"],
        "descs": ds or {},
        "attrZh": r.get("effectAttr", ""),
        "attrs": lookup(r.get("effectAttr", "")) or {},
        "effect": r.get("effect", ""),
        "effectValue": r.get("effectValue"),
    })
(D / "relics-i18n.json").write_text(
    json.dumps({"langs": LANGS, "relics": relic_rows}, ensure_ascii=False, indent=1), encoding="utf-8")
report.append(f"遗物: 名称 {sum(1 for r in relic_rows if r['names'])}/{len(relic_rows)}，"
              f"描述 {sum(1 for r in relic_rows if r['descs'])}/{len(relic_rows)}，"
              f"属性 {sum(1 for r in relic_rows if r['attrs'])}/{len(relic_rows)}")

# ── 猎人 ──
sp_rows = []
for s in hunter["specials"]:
    sp_rows.append({
        "clueZh": s["clue"],
        "clues": lookup(s["clue"]) or {},
        "nameZh": s["name"],
        "names": lookup(s["name"]) or {},
        "price": s["price"], "license": s["license"],
        "cooldownDays": s["cooldownDays"], "weight": s["weight"],
        "guaranteed": s["guaranteed"], "repeatable": s["repeatable"], "onceOnly": s["onceOnly"],
        "note": s.get("note", ""),
    })
lic_rows = {}
for n in ["铜执照", "银执照", "金执照", "水晶执照", "祖母绿执照", "蓝宝石执照", "红宝石执照", "钻石执照", "大师执照"]:
    lic_rows[n] = lookup(n) or {}
(D / "hunter-i18n.json").write_text(
    json.dumps({"langs": LANGS, "specials": sp_rows, "licenses": lic_rows}, ensure_ascii=False, indent=1),
    encoding="utf-8")
report.append(f"猎人: 线索文本命中 {sum(1 for s in sp_rows if s['clues'])}/{len(sp_rows)}，"
              f"执照 {sum(1 for v in lic_rows.values() if v)}/{len(lic_rows)}")

# ── 刻面 ──
# quality / shapes 不是本脚本生成的（来自 parse 系列脚本），重写时必须原样带过去，
# 否则会把刻面页依赖的数据删掉（2026-12-13 踩过一次）。
old_fac = {}
_p = D / "faceting-i18n.json"
if _p.exists():
    old_fac = json.loads(_p.read_text(encoding="utf-8"))
cut_rows = []
for c in fac["cuts"]:
    cut_rows.append({
        "zh": c["cn"],
        "names": lookup(c["cn"]) or {},
        "gain": c["gain"], "stage": c["stage"], "cls": c["cls"],
    })
(D / "faceting-i18n.json").write_text(
    json.dumps({
        "langs": LANGS,
        "cuts": cut_rows,
        "quality": old_fac.get("quality", {}),
        "shapes": old_fac.get("shapes", {}),
        "terms": old_fac.get("terms", {}),
    }, ensure_ascii=False, indent=1), encoding="utf-8")
report.append(f"刻面: 切法命中 {sum(1 for c in cut_rows if c['names'])}/{len(cut_rows)}")

report.append("")
report.append("=== 文件 ===")
for f in ["relics-i18n.json", "hunter-i18n.json", "faceting-i18n.json"]:
    p = D / f
    report.append(f"  {f}: {p.stat().st_size/1024:.0f} KB")
REPORT.write_text("\n".join(report), encoding="utf-8")
print("done")
