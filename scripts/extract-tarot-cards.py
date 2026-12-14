# -*- coding: utf-8 -*-
"""提取三张难度塔罗牌 → public/tarots/*.jpg。

素材：游戏内 UIMisc/Texture/Tarots/T_Tarot_{Gold,Silver,Lead}.uasset
      DXT1 1000x2000，像素内联在 uasset 里（没有 ubulk）
对应：Gold = AURUM（宽裕）/ Silver = ARGENTU（标准）/ Lead = PLUMBUM（拮据）

前置：先导出资产
    ueparse.dll <Paks> save ...T_Tarot_Gold|...Silver|...Lead F:\\wiki\\.tools\\tarots

用法：C:\\Users\\NN\\miniconda3\\python.exe scripts\\extract-tarot-cards.py
幂等，可重跑。
"""
import io
import os
import struct
import sys

from PIL import Image

root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.stdout.reconfigure(encoding="utf-8")
SRC = os.path.join(root, ".tools", "tarots")
OUT = os.path.join(root, "public", "tarots")

W, H = 1000, 2000
# 输出名 -> 源文件（不带扩展名）
CARDS = {
    "aurum": "T_Tarot_Gold",       # 宽裕
    "argentum": "T_Tarot_Silver",  # 标准
    "plumbum": "T_Tarot_Lead",     # 拮据
}
OUT_W = 500  # 页面上显示宽度大概 200~300px，500 够 2x


def decode(path):
    data = io.open(path, "rb").read()
    first = data.find(b"PF_DXT1")
    second = data.find(b"PF_DXT1", first + 1)
    if second < 0:
        raise SystemExit("%s: 找不到纹理头里的 PF_DXT1" % os.path.basename(path))
    pix = second + 4 + len("PF_DXT1") + 1  # FString = 长度 + 内容 + '\0'

    need = W * H // 2  # DXT1 = 0.5 字节/像素
    raw = data[pix:pix + need]
    hd = bytearray()
    hd += b"DDS " + struct.pack("<I", 124)
    hd += struct.pack("<I", 0x1 | 0x2 | 0x4 | 0x1000 | 0x80000)
    hd += struct.pack("<I", H) + struct.pack("<I", W) + struct.pack("<I", need)
    hd += struct.pack("<I", 0) + struct.pack("<I", 1) + b"\x00" * 44
    hd += struct.pack("<I", 32) + struct.pack("<I", 0x4) + b"DXT1" + b"\x00" * 20
    hd += struct.pack("<I", 0x1000) + b"\x00" * 16
    return Image.open(io.BytesIO(bytes(hd) + raw)).convert("RGB")


def main():
    os.makedirs(OUT, exist_ok=True)
    for slug, name in CARDS.items():
        p = os.path.join(SRC, name + ".uasset")
        if not os.path.exists(p):
            raise SystemExit("没找到 %s，先导出资产" % p)
        img = decode(p)
        h = round(OUT_W * H / W)
        img = img.resize((OUT_W, h), Image.LANCZOS)
        dest = os.path.join(OUT, slug + ".jpg")
        img.save(dest, quality=88, optimize=True)
        print("%-16s -> %-14s %6d bytes  %dx%d" % (name, slug + ".jpg", os.path.getsize(dest), OUT_W, h))
    print("完成 -> public/tarots/")


if __name__ == "__main__":
    main()
