"""生成矿物总表的多语言数据：名称 / 刻面效果 / 类别。
优先取游戏本地化里的官方译名，缺失的标注出来供人工补。"""
import json
import re
from pathlib import Path

D = Path(r"F:\wiki\src\data")
OUT = D / "minerals-i18n.json"
REPORT = Path(r"F:\wiki\_min_i18n_report.txt")

LANGS = ["en", "zh-Hant", "ja", "ko", "de", "fr", "es", "ru", "pt-BR"]
loc = json.loads((D / "localization.json").read_text(encoding="utf-8"))
mins = json.loads((D / "minerals.json").read_text(encoding="utf-8"))
hunter = json.loads((D / "hunter-deep.json").read_text(encoding="utf-8"))

zh_index = {}
for k, v in loc.items():
    zh = re.sub(r"<[^>]*>", "", v.get("zh") or "").strip()
    if zh:
        zh_index.setdefault(zh, []).append(v)


def lookup(zh_text):
    if not zh_text:
        return None
    rows = zh_index.get(zh_text.strip())
    if not rows:
        return None
    out = {}
    for l in LANGS:
        cands = [re.sub(r"<[^>]*>", "", r.get(l) or "").strip() for r in rows]
        cands = [c for c in cands if c]
        out[l] = cands[0] if cands else ""
    return out


# 类别名：从猎人数据里已有的类别 + 本地化查
categories = sorted({m["category"] for m in mins})
cat_i18n = {}
for c in categories:
    hit = lookup(c)
    cat_i18n[c] = hit or {l: "" for l in LANGS}

# 效果名集合
effects = sorted({m["effect"] for m in mins if m.get("effect")})

SPLIT_RE = re.compile(r"([、；;])")


EFFECT_SKIP = {"结晶", "类别"}

# 本地化里没有、需要手工补的条目（wiki 自用措辞）
MANUAL = {
    "无法打磨": {
        "en": "Cannot be polished",
        "zh-Hant": "無法打磨",
        "ja": "研磨不可",
        "ko": "연마 불가",
        "de": "Nicht polierbar",
        "fr": "Non polissable",
        "es": "No se puede pulir",
        "ru": "Не полируется",
        "pt-BR": "Não pode ser polido",
    },
    # 2026-12-16：7 种玻璃块的刻面效果（朋友工具里的写法；locres 里没有这个词，自译）
    "无打磨效果": {
        "en": "No polish effect",
        "zh-Hant": "無打磨效果",
        "ja": "研磨効果なし",
        "ko": "연마 효과 없음",
        "de": "Kein Poliereffekt",
        "fr": "Aucun effet de polissage",
        "es": "Sin efecto de pulido",
        "ru": "Без эффекта полировки",
        "pt-BR": "Sem efeito de polimento",
    },
}


def lookup_compound(text):
    """整体查不到时，按分隔符拆开逐段查，再用原分隔符拼回。"""
    if text in MANUAL:
        return MANUAL[text]
    whole = lookup(text)
    if whole:
        return whole
    parts = SPLIT_RE.split(text)
    if len(parts) == 1:
        return None
    # parts 形如 [词, 分隔符, 词, 分隔符, 词]
    per_lang = {l: [] for l in LANGS}
    ok = False
    for part in parts:
        if SPLIT_RE.fullmatch(part):
            for l in LANGS:
                per_lang[l].append(part)
            continue
        seg = part.strip()
        if not seg:
            continue
        hit = lookup(seg)
        if hit:
            ok = True
        for l in LANGS:
            per_lang[l].append((hit.get(l, "") if hit else seg))
    if not ok:
        return None
    return {l: "".join(per_lang[l]) for l in LANGS}


eff_i18n = {}
for e in effects:
    hit = lookup_compound(e)
    eff_i18n[e] = hit or {l: "" for l in LANGS}

# 矿物名
rows = []
missing_name = {l: [] for l in LANGS}
missing_eff = {l: [] for l in LANGS}
for m in mins:
    nm = lookup(m["name"])
    if nm is None:
        nm = {l: "" for l in LANGS}
    for l in LANGS:
        if not nm.get(l):
            missing_name[l].append(m["name"])
    rows.append({"zh": m["name"], "names": nm})

# 统计缺失
for e, vals in eff_i18n.items():
    for l in LANGS:
        if not vals.get(l):
            missing_eff[l].append(e)

out = {
    "langs": LANGS,
    "categories": cat_i18n,
    "effects": eff_i18n,
    "minerals": rows,
}
OUT.write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")

lines = [f"矿物 {len(rows)} 条，类别 {len(categories)}，效果 {len(effects)}", ""]
lines.append("=== 各语言缺失的矿物名 ===")
for l in LANGS:
    lines.append(f"  {l:<8} 缺 {len(missing_name[l])}: " + "、".join(missing_name[l][:10]))
lines.append("")
lines.append("=== 各语言缺失的效果名 ===")
for l in LANGS:
    lines.append(f"  {l:<8} 缺 {len(missing_eff[l])}: " + "、".join(missing_eff[l][:8]))
lines.append("")
lines.append(f"输出 {OUT} ({(OUT.stat().st_size/1024):.0f} KB)")
REPORT.write_text("\n".join(lines), encoding="utf-8")
print("done")
