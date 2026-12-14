# -*- coding: utf-8 -*-
"""解析 1.0.6 新增的镶座组件 → src/data/jewelry-settings.json。

数据源：.tools/settings106/ 里导出的 38 个 JewelryComp_Setting_*.uasset
  - 名字：资产里的 FText GUID → localization.json（全部语言都是「镶座 / Setting」）
  - 变体：资产引用的 CompVariant_Setting_<X>_<Prong|Bezel|HalfBezel>
  - 对应切法：文件名去掉 JewelryComp_Setting_ / Fit_ 前缀就是 faceting-cuts 的 short
    （Concave/ 下 12 个 = 凹面切法；Fitted/ 下 26 个 = 适配切法的镶座）

用法：C:\\Users\\NN\\miniconda3\\python.exe scripts\\parse-jewelry-settings.py
"""
import io
import json
import re
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / ".tools" / "settings106"
OUT = ROOT / "src" / "data" / "jewelry-settings.json"
CUTS = ROOT / "src" / "data" / "faceting-cuts.json"
LOC = json.loads((ROOT / "src" / "data" / "localization.json").read_text(encoding="utf-8"))
LANGS = ["zh", "en", "zh-Hant", "ja", "ko", "de", "fr", "es", "ru", "pt-BR"]
GUID = re.compile(rb"[0-9A-Fa-f]{32}")
VARIANT = re.compile(r"CompVariant_Setting_([A-Za-z0-9_]+)_(Prong|Bezel|HalfBezel)\b")
VARIANT_ORDER = ["Prong", "Bezel", "HalfBezel"]


def main():
    cuts = json.loads(CUTS.read_text(encoding="utf-8"))["cuts"]
    cut_order = {c["short"]: i for i, c in enumerate(cuts)}

    items = []
    for p in sorted(SRC.glob("JewelryComp_Setting_*.uasset")):
        raw = p.read_bytes()
        stem = p.stem.replace("JewelryComp_Setting_", "")
        fitted = stem.startswith("Fit_")
        cut_key = stem[len("Fit_"):] if fitted else stem
        m = GUID.search(raw)
        guid = m.group().decode().upper() if m else None
        row = LOC.get("/" + guid, {}) if guid else {}
        names = {lg: row.get(lg) or "" for lg in LANGS}
        variants = []
        for _x, v in VARIANT.findall(raw.decode("latin-1")):
            if v not in variants:
                variants.append(v)
        variants.sort(key=lambda v: VARIANT_ORDER.index(v) if v in VARIANT_ORDER else 99)
        items.append({
            "id": stem,
            "cut": cut_key,
            "group": "fitted" if fitted else "concave",
            "names": names,
            "variants": variants,
        })

    items.sort(key=lambda it: (0 if it["group"] == "concave" else 1, cut_order.get(it["cut"], 999), it["id"]))
    payload = {"langs": LANGS, "items": items}
    OUT.write_text(json.dumps(payload, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")

    missing = [it["id"] for it in items if it["cut"] not in cut_order]
    print(f"输出 {OUT}  镶座 {len(items)} 个（凹面 {sum(1 for i in items if i['group']=='concave')} / 适配 {sum(1 for i in items if i['group']=='fitted')}）")
    print("对不上切法的:", missing or "无")
    bad_names = [it["id"] for it in items if not all(it["names"].values())]
    print("名字缺语言的:", bad_names or "无")
    return 0


if __name__ == "__main__":
    sys.exit(main())
