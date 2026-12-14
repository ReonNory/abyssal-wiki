# -*- coding: utf-8 -*-
"""提取三座石碑的中央图案（白线剪影）与背景魔法阵。

素材来源（.tools/ueparse 导出到 .tools/stele-tex/）：
    T_HouseUpgrade_{合一,催化,辐光}石碑_白线透明.ubulk   DXT5 1024x1024  中央图案
    T_Rune_01.ubulk                                     DXT1 1024x1024  背景魔法阵

输出（public/icons/steles/）：
    unity.png / catalyst.png / radiant.png   128x128 透明底白剪影，页面用 mask 上金色
    rune-circle.png                          512x512 白线稿，留作页面/背景素材

用法：C:\\Users\\NN\\miniconda3\\python.exe scripts\\extract-stele-icons.py
幂等，可重跑。
"""
import io
import os
import struct
import sys

from PIL import Image

root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.stdout.reconfigure(encoding="utf-8")
SRC = os.path.join(root, ".tools", "stele-tex")
OUT = os.path.join(root, "public", "icons", "steles")
TMP = os.path.join(root, ".tmp")

ICON_SIZE = 128
RUNE_SIZE = 512

# 输出的 slug -> 源文件名里的中文名
SLUGS = {
    "unity": "合一石碑",
    "catalyst": "催化石碑",
    "radiant": "辐光石碑",
}


def dds(raw, w, h, fourcc):
    bpp = 8 if fourcc == "DXT1" else 16
    need = w * h * bpp // 16
    raw = raw[:need]
    hd = bytearray()
    hd += b"DDS " + struct.pack("<I", 124)
    hd += struct.pack("<I", 0x1 | 0x2 | 0x4 | 0x1000 | 0x80000)
    hd += struct.pack("<I", h) + struct.pack("<I", w) + struct.pack("<I", need)
    hd += struct.pack("<I", 0) + struct.pack("<I", 1) + b"\x00" * 44
    hd += struct.pack("<I", 32) + struct.pack("<I", 0x4) + fourcc.encode() + b"\x00" * 20
    hd += struct.pack("<I", 0x1000) + b"\x00" * 16
    return Image.open(io.BytesIO(bytes(hd) + raw)).convert("RGBA")


def to_white(img):
    """纹理本身是白色线稿（RGB 白、alpha 是线），这里统一成「白 + 原 alpha」。"""
    white = Image.new("RGBA", img.size, (255, 255, 255, 255))
    white.putalpha(img.split()[-1])
    return white


def square(subject, size):
    side = max(subject.size)
    canvas = Image.new("RGBA", (side, side), (255, 255, 255, 0))
    canvas.paste(subject, ((side - subject.width) // 2, (side - subject.height) // 2))
    return canvas.resize((size, size), Image.LANCZOS)


def build_icon(slug, cn):
    name = "T_HouseUpgrade_%s_白线透明" % cn
    raw = io.open(os.path.join(SRC, name + ".ubulk"), "rb").read()
    img = dds(raw, 1024, 1024, "DXT5")
    white = to_white(img)
    bbox = white.getbbox()
    if not bbox:
        raise SystemExit("%s: 整张透明，检查导出" % name)
    out = square(white.crop(bbox), ICON_SIZE)
    dest = os.path.join(OUT, slug + ".png")
    out.save(dest)
    print("%-14s -> %-16s %6d bytes  bbox=%s" % (name, slug + ".png", os.path.getsize(dest), bbox))
    bg = Image.new("RGBA", (ICON_SIZE * 3, ICON_SIZE * 3), (26, 20, 18, 255))
    Image.alpha_composite(bg, out.resize((ICON_SIZE * 3, ICON_SIZE * 3), Image.LANCZOS)).save(
        os.path.join(TMP, "preview-stele-" + slug + ".png"))


def build_rune():
    raw = io.open(os.path.join(SRC, "T_Rune_01.ubulk"), "rb").read()
    img = dds(raw, 1024, 1024, "DXT1")
    # DXT1 没有 alpha 通道：图是「白线 + 黑底」，所以拿亮度当透明度
    lum = img.convert("L")
    white = Image.new("RGBA", img.size, (255, 255, 255, 0))
    white.putalpha(lum)
    bbox = white.getbbox()
    out = square(white.crop(bbox), RUNE_SIZE)
    dest = os.path.join(OUT, "rune-circle.png")
    out.save(dest)
    print("%-14s -> %-16s %6d bytes  bbox=%s" % ("T_Rune_01", "rune-circle.png", os.path.getsize(dest), bbox))
    bg = Image.new("RGBA", (RUNE_SIZE, RUNE_SIZE), (26, 20, 18, 255))
    Image.alpha_composite(bg, out).save(os.path.join(TMP, "preview-rune-circle.png"))


def main():
    os.makedirs(OUT, exist_ok=True)
    for slug, cn in SLUGS.items():
        build_icon(slug, cn)
    build_rune()
    print("完成 -> public/icons/steles/")


if __name__ == "__main__":
    main()
