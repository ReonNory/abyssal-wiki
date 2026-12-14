# -*- coding: utf-8 -*-
"""提取「工具」页「可升级工具」的 18 个工具图标 + 数据。

顺序：用户 2026-12-15 两张游戏内列表截图，图1 从上到下再图2 从上到下。
图标：工具物品资产引用的 T_Icon_* / T_ItemIcon_* 纹理（.tools/toolicons）。
  - 256×320 的 DXT5 图集（.ubulk）：取顶部 256×256 主图
  - 256×256 的单图（内联 B8G8R8A8）：整张
  裁到 alpha 外框后居中放进 160×160 透明画布，输出白剪影 PNG。

用法：C:\\Users\\NN\\miniconda3\\python.exe scripts\\extract-tool-icons.py
（先决：.tools/toolicons 里已用 ueparse 导出所需 .uasset / .ubulk）
"""
import io
import json
import struct
from pathlib import Path

from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / ".tools" / "toolicons"
OUT_DIR = ROOT / "public" / "tools"
LOC = json.loads((ROOT / "src" / "data" / "localization.json").read_text(encoding="utf-8"))
LANGS = ["en", "zh-Hant", "ja", "ko", "de", "fr", "es", "ru", "pt-BR"]

# (id, 中文名, 本地化 key, 图标纹理名) —— 顺序不能乱
TOOLS = [
    ("Plier", "长鼻钳", "/29518D964D036AEB8DA4B5A762B84076", "T_ItemIcon_Plier"),
    ("MiniTorch", "探测手电", "/631B53BD45D77B345B5B86A5CF30AD1E", "T_ItemIcon_FlashLight"),
    ("ProbeInspector", "透照仪", "/11B1E4FC4F0A5CF82B043DA0EE211C8D", "T_ItemIcon_ProbeInspector_v2"),
    ("CorruptionDetector", "腐化检测仪", "/A7C38E0A4B846660E38144928F9C5E90", "T_ItemIcon_RadarSweep"),
    ("DebrisRecycler", "碎块回收器", "/E6AE43614F82B318936B988456FFEB9E", "T_ItemIcon_DebrisRecycler_Nozzle_20260920"),
    ("Chisel_PointedChisel", "尖凿", "/138A6CC24A29A778CBEA25B2FEE7517C", "T_Icon_Chisel"),
    ("Chisel_CurvedChisel", "弯凿", "/41AB347544EB9A1AA49F38A9DC4093FF", "T_Icon_Chisel"),
    ("Chisel_Shovel", "铲子", "/998D57F5397B4AB292FFA5DACF8E5CDD", "T_Icon_Spade"),
    ("Chisel_NoduleDetectHammer", "结节检测锤", "/2EC54071482596CD492B7A874757ACC4", "T_ItemIcon_hammer"),
    ("Chisel_Hammer", "锤子", "/2C9B1EC94EE20E158D14D5AB6A4A04BD", "T_ItemIcon_hammer"),
    ("Sprayer_Rebuilt", "喷液装置", "/E6E5F0394143A8D99DD972B6120DF3A5", "T_Icon_Spray"),
    ("Blowtorch", "燃料喷枪", "D2BF4DAE2EA58C9A24072B4BC51E9CD3/FA871CCE426D34A2E72E889D0015A6A3", "T_Icon_Blowtorch"),
    ("Chisel_HandDrill", "手钻", "/EF654A3344F91820DD88FB93E97F7536", "T_Icon_Drill"),
    ("CorruptionInjector", "黄铜穿刺器", "/EB5D0A73489705BA026AAD8ACF8B6908", "T_Icon_Syringe"),
    ("DebrisCleaner_Brush", "刷子", "/9BA0651B44F3FA45F647BBB6D19505FF", "T_ItemIcon_Brush"),
    ("RepairGreaseInjector", "注射器", "/071A6498FD9B9020A4BD9666FAD5EF14", "T_Icon_Syringe"),
    ("Whetstone", "抛光石", "/78EDB86738CB66A1A4BD9666FAD5EF14", "T_Icon_Whetstone"),
    ("Chisel_Precision", "精密小凿", "/B6F0BDF642454BE1B3728F928B1CACFE", "T_Icon_Chisel"),
]


def dds(w, h, fourcc, block=16):
    size = max(1, (w + 3) // 4) * max(1, (h + 3) // 4) * block
    hd = bytearray()
    hd += b"DDS " + struct.pack("<I", 124)
    hd += struct.pack("<I", 0x1 | 0x2 | 0x4 | 0x1000 | 0x80000)
    hd += struct.pack("<I", h) + struct.pack("<I", w) + struct.pack("<I", size)
    hd += struct.pack("<I", 0) + struct.pack("<I", 1) + b"\x00" * 44
    hd += struct.pack("<I", 32) + struct.pack("<I", 0x4) + fourcc + b"\x00" * 20
    hd += struct.pack("<I", 0x1000) + struct.pack("<I", 0) * 4
    return bytes(hd)


def decode(tex):
    uasset = SRC / f"{tex}.uasset"
    ubulk = SRC / f"{tex}.ubulk"
    data = uasset.read_bytes()
    if ubulk.exists():
        img = Image.open(io.BytesIO(dds(256, 320, b"DXT5") + ubulk.read_bytes())).convert("RGBA")
        return img.crop((0, 0, 256, 256))  # 去掉下方两枚小图
    raw = data[len(data) - 256 * 256 * 4:]
    return Image.frombytes("RGBA", (256, 256), raw, "raw", "BGRA")


def make_silhouette(tex):
    img = decode(tex)
    alpha = img.split()[-1]
    bbox = alpha.getbbox()
    if not bbox:
        raise SystemExit(f"{tex} 全透明")
    white = Image.new("RGBA", img.size, (255, 255, 255, 255))
    white.putalpha(alpha)
    subject = white.crop(bbox)
    side = max(subject.size)
    canvas = Image.new("RGBA", (side, side), (255, 255, 255, 0))
    canvas.paste(subject, ((side - subject.width) // 2, (side - subject.height) // 2))
    return canvas.resize((160, 160), Image.LANCZOS)


def main():
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    done = {}
    rows = []
    for tid, zh, key, tex in TOOLS:
        if tex not in done:
            dest = OUT_DIR / f"icon-{tex.replace('T_ItemIcon_', '').replace('T_Icon_', '').lower()}.png"
            make_silhouette(tex).save(dest)
            done[tex] = f"tools/{dest.name}"
            print(f"{tex:40s} -> {dest.name}")
        entry = LOC.get(key)
        if not entry:
            raise SystemExit(f"本地化找不到 {key}")
        rows.append({
            "id": tid,
            "zh": zh,
            "locName": key,
            "icon": done[tex],
            "names": {L: (entry.get(L) or "").strip() for L in LANGS},
        })
    out = ROOT / "src" / "data" / "tools-upgradeable.json"
    out.write_text(json.dumps(rows, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print(f"{len(rows)} 个工具 / {len(done)} 个图标 -> {out.name}")


if __name__ == "__main__":
    main()
