# -*- coding: utf-8 -*-
"""解析「破碎机」升级数据 → src/data/crusher-upgrades.json。

数据源：HouseUpgradeUnit_粉碎机.uasset 字节（同矿石仓储 / 刻面台的 0x07 块结构），
文本按中文原文反查 localization.json（10 语言官方文本）。

8 个块 = 最大容量 3 级（20→30 / 30→45 / 45→60 kg）+ 材料获取量 2 级（60→75% / 75→90%）
+ 粉碎强度 3 级。顺序按资产里文本与块的出现顺序排列（容量 → 材料获取量 → 粉碎强度）。
材料种类读不出（软引用），只存克数。

前置：ueparse.dll <Paks> save GCMC/Content/AGCMC/HouseUpgrade/HouseUpgradeUnit_粉碎机 F:\\wiki\\.tools\\crusher
用法：C:\\Users\\NN\\miniconda3\\python.exe scripts\\parse-crusher-upgrades.py
"""
import io
import json
import re
import struct
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / ".tools" / "crusher" / "HouseUpgradeUnit_粉碎机.uasset"
OUT = ROOT / "src" / "data" / "crusher-upgrades.json"
LOC = json.loads((ROOT / "src" / "data" / "localization.json").read_text(encoding="utf-8"))
LANGS = ["zh", "en", "zh-Hant", "ja", "ko", "de", "fr", "es", "ru", "pt-BR"]

ZH_INDEX = {}
for v in LOC.values():
    z = re.sub(r"<[^>]*>", "", v.get("zh") or "").strip()
    if z:
        ZH_INDEX.setdefault(z, v)


def text(zh):
    """中文原文 → 10 语言字典（zh + 9 语，取官方译文）。"""
    row = ZH_INDEX.get(zh.strip())
    if not row:
        raise SystemExit("locres 里找不到文本：" + zh)
    d = {"zh": zh}
    for l in LANGS[1:]:
        v = re.sub(r"<[^>]*>", "", row.get(l) or "").strip()
        if v:
            d[l] = v
    return d


def text_join(*zhs):
    parts = [text(z) for z in zhs]
    return {l: "\n".join(p.get(l) or p["zh"] for p in parts) for l in LANGS}


def i32(data, off):
    return struct.unpack_from("<i", data, off)[0]


def scan_levels(data):
    levels = []
    for off in range(4, len(data) - 12):
        if data[off] != 0x07:
            continue
        money, minutes = i32(data, off + 1), i32(data, off + 5)
        if not (50 <= money <= 50000 and 5 <= minutes <= 600):
            continue
        kinds = i32(data, off + 9)
        if kinds not in (1, 2, 3):
            continue
        mats = [i32(data, off + 35)]
        if kinds >= 2:
            mats.append(i32(data, off + 61))
        if kinds >= 3:
            mats.append(i32(data, off + 87))
        if any(not (10 <= m <= 50000) for m in mats):
            continue
        levels.append({"coin": money, "minutes": minutes, "materials": mats})
    return levels


EFFECTS = {
    "capacity": [
        "将能容纳的矿石总重量从20.0 kg提升到30.0 kg。",
        "将能容纳的矿石总重量从30.0 kg提升到45.0 kg。",
        "将能容纳的矿石总重量从45.0 kg提升到60.0 kg。",
    ],
    "yield": [
        "破碎矿石获得的材料从60%提升到75%。",
        "破碎矿石获得的材料从75%提升到90%。",
    ],
    "strength": [None, None, None],
}


def main():
    data = SRC.read_bytes()
    blocks = scan_levels(data)
    if len(blocks) != 8:
        raise SystemExit("块数异常：扫到 %d 个，预期 8 个（游戏内界面有变更？）" % len(blocks))

    groups = []
    idx = 0
    for key, n in (("capacity", 3), ("yield", 2), ("strength", 3)):
        levels = []
        for lv in range(1, n + 1):
            b = blocks[idx]
            idx += 1
            row = {"level": lv, "coin": b["coin"], "minutes": b["minutes"], "materials": b["materials"]}
            eff = EFFECTS[key][lv - 1]
            if eff:
                row["effect"] = text(eff)
            levels.append(row)
        groups.append({"key": key, "levels": levels})

    payload = {
        "texts": {
            "title": text("破碎机"),
            "desc": text("将原矿的岩石破碎，留下宝石的自动机器。"),
            "groups": {
                "capacity": {"title": text("最大容量"), "desc": text("提升一次能够装入的矿石总重量。")},
                "yield": {"title": text("材料获取量"), "desc": text("提升破碎矿石转化为余料的比例。")},
                "strength": {
                    "title": text("粉碎强度"),
                    "desc": text_join("开启后，硬度不超过当前强度上限的矿物会变为余料。", "普通破碎会保留宝石碎矿。"),
                },
            },
        },
        # 2026-12-25：游戏内「解锁破碎机使用」提示（用户截图）：需要 祖母绿执照 + 450 千年币。
        # 升级资产里没有这段；放在这里以免每次重跑 parse 时丢掉。
        "unlock": {"title": text("解锁破碎机使用"), "licence": "祖母绿执照", "coin": 450},
        "groups": groups,
    }
    OUT.write_text(json.dumps(payload, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    for g in groups:
        print(g["key"], [(lv["coin"], lv["minutes"], lv["materials"]) for lv in g["levels"]])
    print("写入", OUT)
    return 0


if __name__ == "__main__":
    sys.exit(main())
