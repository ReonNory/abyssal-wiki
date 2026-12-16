# -*- coding: utf-8 -*-
"""把游戏官方 QQ / Discord 图标提取成站内剪影图标。

来源：GCMC/Content/AGCMC/UIMisc/Texture/T_Icon_QQ、T_Icon_Discord
（256×320 DXT5 图集，取顶部 256×256 主体）
前置：用 .tools/ueparse 导出到 .tools/socialicons/（.uasset + .ubulk）：
  T_Icon_QQ / T_Icon_Discord
输出：public/icons/qq.png、public/icons/discord.png
  128×128 白色剪影（裁到内容框后居中，内容最多 112px）
页面里用 mask + currentColor 上色。

用法：C:\\Users\\NN\\miniconda3\\python.exe scripts\\extract-social-icons.py
"""
import io
import struct
import sys
from pathlib import Path
from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / ".tools" / "socialicons"
OUT = ROOT / "public" / "icons"
JOBS = [("T_Icon_QQ", "qq"), ("T_Icon_Discord", "discord")]
W, H = 256, 320


def decode(name: str) -> Image.Image:
    """把 ubulk 包一层 DDS 头交给 Pillow 解码（DXT5）。"""
    raw = (SRC / (name + ".ubulk")).read_bytes()
    hd = bytearray()
    hd += b"DDS " + struct.pack("<I", 124)
    hd += struct.pack("<I", 0x1 | 0x2 | 0x4 | 0x1000 | 0x80000)
    hd += struct.pack("<I", H) + struct.pack("<I", W) + struct.pack("<I", len(raw))
    hd += struct.pack("<I", 0) + struct.pack("<I", 1) + b"\x00" * 44
    hd += struct.pack("<I", 32) + struct.pack("<I", 0x4) + b"DXT5" + b"\x00" * 20
    hd += struct.pack("<I", 0x1000) + struct.pack("<I", 0) * 4
    return Image.open(io.BytesIO(bytes(hd) + raw)).convert("RGBA")


def main():
    for tex, out_name in JOBS:
        ub = SRC / (tex + ".ubulk")
        if not ub.exists():
            print("缺少", ub, "（先用 ueparse 导出）")
            continue
        top = decode(tex).crop((0, 0, W, W))
        alpha = top.getchannel("A")
        bbox = alpha.getbbox()
        subject = Image.new("RGBA", top.size, (255, 255, 255, 255))
        subject.putalpha(alpha)
        subject = subject.crop(bbox)
        canvas = Image.new("RGBA", (128, 128), (0, 0, 0, 0))
        ratio = min(112 / subject.width, 112 / subject.height)
        subject = subject.resize(
            (max(1, round(subject.width * ratio)), max(1, round(subject.height * ratio))),
            Image.LANCZOS,
        )
        canvas.alpha_composite(subject, ((128 - subject.width) // 2, (128 - subject.height) // 2))
        OUT.mkdir(parents=True, exist_ok=True)
        out = OUT / (out_name + ".png")
        canvas.save(out)
        print(f"写入 {out}（内容 bbox {bbox}）")
    return 0


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    sys.exit(main())
