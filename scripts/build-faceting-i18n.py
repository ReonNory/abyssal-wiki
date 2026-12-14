"""生成刻面页的多语言数据：切法名（官方）+ 品质档位（官方）+ 矿石形状名（手译）。"""
import json
import re
from pathlib import Path

D = Path(r"F:\wiki\src\data")
REPORT = Path(r"F:\wiki\_facet_i18n.txt")
LANGS = ["en", "zh-Hant", "ja", "ko", "de", "fr", "es", "ru", "pt-BR"]

loc = json.loads((D / "localization.json").read_text(encoding="utf-8"))
fac = json.loads((D / "faceting-deep.json").read_text(encoding="utf-8"))

zh_index = {}
for k, v in loc.items():
    zh = re.sub(r"<[^>]*>", "", v.get("zh") or "").strip()
    if zh:
        zh_index.setdefault(zh, []).append(v)


def lookup(text):
    if not text:
        return None
    rows = zh_index.get(text.strip())
    if not rows:
        return None
    out = {}
    for l in LANGS:
        cands = [re.sub(r"<[^>]*>", "", r.get(l) or "").strip() for r in rows]
        cands = [c for c in cands if c]
        out[l] = cands[0] if cands else ""
    return out


# ── 切法（官方）──
cuts = []
for c in fac["cuts"]:
    cuts.append({"zh": c["cn"], "names": lookup(c["cn"]) or {}, "gain": c["gain"], "stage": c["stage"], "cls": c["cls"]})

# ── 品质档位（官方）──
QUALITY = ["粗劣", "普通", "优良", "卓越", "完美", "绝品"]
quality = {q: (lookup(q) or {}) for q in QUALITY}

# ── 矿石形状（手译）──
SHAPES = {
    "八面体": {
        "en": "Octahedron", "zh-Hant": "八面體", "ja": "八面体", "ko": "팔면체",
        "de": "Oktaeder", "fr": "Octaèdre", "es": "Octaedro", "ru": "Октаэдр", "pt-BR": "Octaedro",
    },
    "扁立方": {
        "en": "Flat cube", "zh-Hant": "扁立方", "ja": "扁平立方体", "ko": "납작한 입방체",
        "de": "Flachwürfel", "fr": "Cube aplati", "es": "Cubo aplanado", "ru": "Плоский куб", "pt-BR": "Cubo achatado",
    },
    "单尖棱柱": {
        "en": "Single-pointed prism", "zh-Hant": "單尖稜柱", "ja": "単尖プリズム", "ko": "한쪽 뾰족 기둥",
        "de": "Einspitziges Prisma", "fr": "Prisme à pointe unique", "es": "Prisma de punta única",
        "ru": "Одновершинная призма", "pt-BR": "Prisma de ponta única",
    },
    "四面体": {
        "en": "Tetrahedron", "zh-Hant": "四面體", "ja": "四面体", "ko": "사면체",
        "de": "Tetraeder", "fr": "Tétraèdre", "es": "Tetraedro", "ru": "Тетраэдр", "pt-BR": "Tetraedro",
    },
    "双尖棱柱": {
        "en": "Double-pointed prism", "zh-Hant": "雙尖稜柱", "ja": "両尖プリズム", "ko": "양쪽 뾰족 기둥",
        "de": "Doppelspitziges Prisma", "fr": "Prisme à double pointe", "es": "Prisma de doble punta",
        "ru": "Двухвершинная призма", "pt-BR": "Prisma de ponta dupla",
    },
    "倒角方块": {
        "en": "Chamfered block", "zh-Hant": "倒角方塊", "ja": "面取りブロック", "ko": "모따기 블록",
        "de": "Gefaster Block", "fr": "Bloc chanfreiné", "es": "Bloque biselado",
        "ru": "Блок со скосом", "pt-BR": "Bloco chanfrado",
    },
    "双面四棱台": {
        "en": "Double-sided truncated pyramid", "zh-Hant": "雙面四稜台", "ja": "両面四角錐台", "ko": "양면 사각뿔대",
        "de": "Doppelseitiger Pyramidenstumpf", "fr": "Tronc de pyramide double face",
        "es": "Tronco de pirámide de doble cara", "ru": "Двусторонний усечённый четырёхгранник",
        "pt-BR": "Tronco de pirâmide de face dupla",
    },
    "立方": {
        "en": "Cube", "zh-Hant": "立方", "ja": "立方体", "ko": "정육면체",
        "de": "Würfel", "fr": "Cube", "es": "Cubo", "ru": "Куб", "pt-BR": "Cubo",
    },
    "截角八面体": {
        "en": "Truncated octahedron", "zh-Hant": "截角八面體", "ja": "切頂八面体", "ko": "절두 팔면체",
        "de": "Abgestumpftes Oktaeder", "fr": "Octaèdre tronqué", "es": "Octaedro truncado",
        "ru": "Усечённый октаэдр", "pt-BR": "Octaedro truncado",
    },
    "八棱柱": {
        "en": "Octagonal prism", "zh-Hant": "八稜柱", "ja": "八角柱", "ko": "팔각 기둥",
        "de": "Achteckprisma", "fr": "Prisme octogonal", "es": "Prisma octogonal",
        "ru": "Восьмигранная призма", "pt-BR": "Prisma octogonal",
    },
    "截顶双锥": {
        "en": "Truncated bipyramid", "zh-Hant": "截頂雙錐", "ja": "切頂双錐", "ko": "절두 쌍뿔",
        "de": "Abgestumpfte Doppelpyramide", "fr": "Bipyramide tronquée", "es": "Bipirámide truncada",
        "ru": "Усечённая бипирамида", "pt-BR": "Bipirâmide truncada",
    },
    "双锥柱": {
        "en": "Double-cone column", "zh-Hant": "雙錐柱", "ja": "双錐柱", "ko": "쌍뿔 기둥",
        "de": "Doppelkegelsäule", "fr": "Colonne à double cône", "es": "Columna de doble cono",
        "ru": "Двухконусная колонна", "pt-BR": "Coluna de duplo cone",
    },
    "双锥柱(双尖)": {
        "en": "Double-cone column (double-pointed)", "zh-Hant": "雙錐柱（雙尖）", "ja": "双錐柱（両尖）",
        "ko": "쌍뿔 기둥(양쪽 뾰족)", "de": "Doppelkegelsäule (doppelspitzig)",
        "fr": "Colonne à double cône (double pointe)", "es": "Columna de doble cono (doble punta)",
        "ru": "Двухконусная колонна (двухвершинная)", "pt-BR": "Coluna de duplo cone (ponta dupla)",
    },
    "双锥柱(单尖)": {
        "en": "Double-cone column (single-pointed)", "zh-Hant": "雙錐柱（單尖）", "ja": "双錐柱（単尖）",
        "ko": "쌍뿔 기둥(한쪽 뾰족)", "de": "Doppelkegelsäule (einspitzig)",
        "fr": "Colonne à double cône (pointe unique)", "es": "Columna de doble cono (punta única)",
        "ru": "Двухконусная колонна (одновершинная)", "pt-BR": "Coluna de duplo cone (ponta única)",
    },
}

# ── 界面词（1.0.6 新增的「凹面切割」）──
TERMS = ["凹面切割"]
terms = {t: (lookup(t) or {}) for t in TERMS}

out = {"langs": LANGS, "cuts": cuts, "quality": quality, "shapes": SHAPES, "terms": terms}
(D / "faceting-i18n.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")

lines = [
    f"切法: {len(cuts)} 条，官方译名命中 {sum(1 for c in cuts if c['names'])}",
    f"品质: {len(quality)} 档，官方译名命中 {sum(1 for v in quality.values() if v)}",
    f"形状: {len(SHAPES)} 个（手译）",
    f"输出 {(D/'faceting-i18n.json').stat().st_size/1024:.0f} KB",
]
REPORT.write_text("\n".join(lines), encoding="utf-8")
print("done")
