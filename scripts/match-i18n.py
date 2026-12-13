"""把 localization.json 与 wiki 术语对齐：用中文文本反查（游戏内中文名唯一性更好）。"""
import json
from pathlib import Path

D = Path(r"F:\wiki\src\data")
REPORT = Path(r"F:\wiki\_loc_match.txt")

loc = json.loads((D / "localization.json").read_text(encoding="utf-8"))
mins = json.loads((D / "minerals.json").read_text(encoding="utf-8"))
fac = json.loads((D / "faceting-deep.json").read_text(encoding="utf-8"))
relics = json.loads((D / "relics-deep.json").read_text(encoding="utf-8"))

LOC_LANGS = ["en", "zh-Hant", "pt-BR", "es", "de", "fr", "ja", "ko", "ru"]

zh_index = {}
for key, vals in loc.items():
    zh = vals.get("zh", "").strip()
    if zh:
        zh_index.setdefault(zh, []).append(key)


def pick(zh_text):
    keys = zh_index.get(zh_text.strip())
    if not keys:
        return None
    rows = [loc[k] for k in keys]
    out = {}
    for l in LOC_LANGS:
        cands = [r.get(l, "") for r in rows if r.get(l)]
        out[l] = cands[0] if cands else ""
    return out


lines = [f"localization 条目: {len(loc)}，中文唯一文本: {len(zh_index)}", ""]


def do_match(items, name_key, label):
    hit, miss, rows = 0, [], []
    for it in items:
        name = it.get(name_key, "").strip()
        r = pick(name) if name else None
        if r:
            hit += 1
            rows.append({"zh": name, "en": r.get("en", ""), "langs": r})
        else:
            miss.append(name)
    lines.append(f"{label}匹配: {hit} / {len(items)}")
    if miss:
        lines.append("  未匹配: " + "、".join(miss[:25]))
    return rows


mineral_rows = do_match(mins, "name", "矿物")
cut_rows = do_match(fac["cuts"], "cn", "切法")
relic_rows = do_match(relics, "name", "遗物")

lines.append("")
lines.append("=== 样例 ===")
for r in (mineral_rows[:2] + cut_rows[:2] + relic_rows[:2]):
    lines.append(f'{r["zh"]} / {r["en"]}')
    for l in LOC_LANGS:
        lines.append(f'   {l:<8} {r["langs"].get(l,"")}')

out = {"minerals": mineral_rows, "cuts": cut_rows, "relics": relic_rows}
(D / "terms-i18n.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
lines.append("")
lines.append(f"输出 terms-i18n.json: {(D/'terms-i18n.json').stat().st_size/1024:.0f} KB")
lines.append(f"  矿物 {len(mineral_rows)} / 切法 {len(cut_rows)} / 遗物 {len(relic_rows)}")

REPORT.write_text("\n".join(lines), encoding="utf-8")
print("done")
