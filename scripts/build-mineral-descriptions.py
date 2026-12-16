# -*- coding: utf-8 -*-
"""生成矿物描述数据：src/data/mineral-descriptions.json（10 语言）。

数据源：
  - 每条矿物的描述是一个游戏 FText（在 DT_MineralMaterial.uasset 里）；
  - scripts/mineral-description-keys.json：mineral nameEn -> locres key
    （key 由对话/资产里的 FText GUID 或命名 key 解析得到，见项目记忆）。
  - src/data/localization.json：locres 10 语言文本（zh / en / zh-Hant / ja / ko / de / fr / es / ru / pt-BR）。
输出结构：{ "<nameEn>": { "zh": ..., "en": ..., "zh-Hant": ..., ... }, ... }
"""
import json
import re
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "src" / "data"
LANGS = ["zh", "en", "zh-Hant", "ja", "ko", "de", "fr", "es", "ru", "pt-BR"]

loc = json.loads((DATA / "localization.json").read_text(encoding="utf-8"))
keys_doc = json.loads((ROOT / "scripts" / "mineral-description-keys.json").read_text(encoding="utf-8"))
keys = keys_doc["keys"]
minerals = json.loads((DATA / "minerals.json").read_text(encoding="utf-8"))


def clean(s):
    return re.sub(r"<[^>]*>", "", s or "").strip()


out = {}
missing = []
for m in minerals:
    en = m["nameEn"]
    k = keys.get(en)
    if not k:
        missing.append((en, "no key"))
        continue
    row = loc.get(k)
    if not row:
        missing.append((en, "key not in localization: " + k))
        continue
    d = {l: clean(row.get(l)) for l in LANGS}
    if not d["zh"]:
        missing.append((en, "empty zh"))
        continue
    out[en] = d

if missing:
    print("缺数据：")
    for x in missing:
        print("  ", x)
    sys.exit(1)

(DATA / "mineral-descriptions.json").write_text(
    json.dumps(out, ensure_ascii=False, indent=1) + "\n", encoding="utf-8"
)
print(f"写入 {len(out)} 条矿物描述（{len(LANGS)} 语言）→ src/data/mineral-descriptions.json")
