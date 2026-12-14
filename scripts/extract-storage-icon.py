# -*- coding: utf-8 -*-
"""提取「矿石仓储」的工位线稿 → public/icons/storage.png（页面上标题右侧用）。

素材：HouseUpgrade/Textures/T_HouseUpgrade_矿石仓储_白线透明.ubulk（DXT5 1024×1024）
前置：ueparse saveall GCMC/Content/AGCMC/HouseUpgrade/Textures/T_HouseUpgrade_矿石仓储_白线透明 F:\\wiki\\.tools\\storage

用法：C:\\Users\\NN\\miniconda3\\python.exe scripts\\extract-storage-icon.py
"""
import io
import os
import struct
import sys

from PIL import Image

root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.stdout.reconfigure(encoding="utf-8")
SRC = os.path.join(root, ".tools", "storage", "T_HouseUpgrade_矿石仓储_白线透明.ubulk")
OUT = os.path.join(root, "public", "icons", "storage.png")
SIZE = 128
W, H = 1024, 1024


def main():
    raw = io.open(SRC, "rb").read()
    need = W * H  # DXT5 = 1 byte/px
    raw = raw[:need]
    hd = bytearray()
    hd += b"DDS " + struct.pack("<I", 124)
    hd += struct.pack("<I", 0x1 | 0x2 | 0x4 | 0x1000 | 0x80000)
    hd += struct.pack("<I", H) + struct.pack("<I", W) + struct.pack("<I", need)
    hd += struct.pack("<I", 0) + struct.pack("<I", 1) + b"\x00" * 44
    hd += struct.pack("<I", 32) + struct.pack("<I", 0x4) + b"DXT5" + b"\x00" * 20
    hd += struct.pack("<I", 0x1000) + b"\x00" * 16
    img = Image.open(io.BytesIO(bytes(hd) + raw)).convert("RGBA")

    alpha = img.split()[-1]
    white = Image.new("RGBA", img.size, (255, 255, 255, 255))
    white.putalpha(alpha)

    bbox = white.getbbox()
    if not bbox:
        raise SystemExit("整张透明，检查导出")
    subject = white.crop(bbox)

    side = max(subject.size)
    canvas = Image.new("RGBA", (side, side), (255, 255, 255, 0))
    canvas.paste(subject, ((side - subject.width) // 2, (side - subject.height) // 2))

    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    canvas.resize((SIZE, SIZE), Image.LANCZOS).save(OUT)
    print("T_HouseUpgrade_矿石仓储 -> %s  %d bytes  bbox=%s" % (os.path.relpath(OUT, root), os.path.getsize(OUT), bbox))


if __name__ == "__main__":
    main()
