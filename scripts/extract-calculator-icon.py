# -*- coding: utf-8 -*-
"""把游戏内的算盘图标处理成站内图标 public/icons/abacus.png。

来源：GCMC/Content/AGCMC/UIMisc/Texture/T_Icon_JewelryDesign_Abacus
（饰品设计图标集，256×256 白剪影 + alpha；.ubulk 是 256×320 DXT5 图集，取顶部 256×256）
前置：ueparse save 导出到 .tools/calcicon（见 .tmp/export_calcicons.py / 项目记忆）。
输出：128×128 白色剪影 PNG（裁到内容框后居中，留约 8px 边）。

用法：C:\\Users\\NN\\miniconda3\\python.exe scripts\\extract-calculator-icon.py
"""
import io
import struct
import sys
from pathlib import Path
from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / ".tools" / "calcicon"
OUT = ROOT / "public" / "icons" / "abacus.png"
NAME = "T_Icon_JewelryDesign_Abacus"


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


def main():
    ub = SRC / (NAME + ".ubulk")
    if not ub.exists():
        print("缺少", ub, "（先用 ueparse 导出）")
        return 1
    img = Image.open(io.BytesIO(dds(256, 320, b"DXT5") + ub.read_bytes())).convert("RGBA")
    main_img = img.crop((0, 0, 256, 256))
    alpha = main_img.split()[-1]
    bbox = alpha.getbbox()
    white = Image.new("RGBA", main_img.size, (255, 255, 255, 255))
    white.putalpha(alpha)
    subject = white.crop(bbox)
    # 放进 128×128 画布，内容 112×112 居中
    canvas = Image.new("RGBA", (128, 128), (0, 0, 0, 0))
    max_side = 112
    ratio = min(max_side / subject.width, max_side / subject.height)
    subject = subject.resize(
        (max(1, round(subject.width * ratio)), max(1, round(subject.height * ratio))),
        Image.LANCZOS,
    )
    canvas.paste(subject, ((128 - subject.width) // 2, (128 - subject.height) // 2), subject)
    OUT.parent.mkdir(parents=True, exist_ok=True)
    canvas.save(OUT)
    print(f"写入 {OUT}（{canvas.size[0]}×{canvas.size[1]}，内容 bbox {bbox}）")
    return 0


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    sys.exit(main())
