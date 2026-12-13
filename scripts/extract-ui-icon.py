# -*- coding: utf-8 -*-
"""从游戏 UI 图标纹理（T_Icon_*，256x320 DXT5 图集）提取单色剪影 PNG。

用法：
    python extract-ui-icon.py world       # 语言选择器的星球
    python extract-ui-icon.py relic       # 遗物的半身人台
    python extract-ui-icon.py oddities    # 矿石异象的立方体（三个面挖问号）
    python extract-ui-icon.py             # 全部重跑（幂等）

前置：先用 .tools/ueparse 把对应的 .uasset / .ubulk 导到 .tools/ueparse/out-icons/，
命令见项目记忆的「UE 资产解析」一节。

纹理排版和矿物分类图标一样：上方一个大图（主体），下方两枚小图，这里只取主体，
居中裁正方形，输出 128x128 透明底白剪影。页面里用 mask + currentColor 上色。
"""
import io, struct, pathlib
import sys
from PIL import Image, ImageDraw, ImageFont

SRC = pathlib.Path(r'F:\wiki\.tools\ueparse\out-icons')
OUT = pathlib.Path(r'F:\wiki\public\icons')
FONT = pathlib.Path(r'F:\wiki\.tools\fonts\SourceHanSerifCN-Bold.otf')
TMP = pathlib.Path(r'F:\wiki\.tmp')

W, H = 256, 320
SIZE = 128

# 输出名 -> (纹理名, 是否挖问号)
JOBS = {
    'world': ('T_Icon_World', None),
    'relic': ('T_Icon_Relic', None),
    'microscope': ('T_Icon_Microscope', None),
    'awareness': ('T_Icon_Awareness', None),
    'oddities': ('T_Icon_Cube', [
        # 立方体三个面的中心和问号字号（在 256px 网格上量的）
        (128, 74, 58),   # 顶面
        (77, 158, 62),   # 左面
        (179, 158, 62),  # 右面
    ]),
}


def decode(name: str) -> Image.Image:
    """把 ubulk 包一层 DDS 头交给 Pillow 解码（DXT5 = 1 字节/像素）。"""
    raw = (SRC / (name + '.ubulk')).read_bytes()
    hd = bytearray()
    hd += b'DDS ' + struct.pack('<I', 124)
    hd += struct.pack('<I', 0x1 | 0x2 | 0x4 | 0x1000 | 0x80000)
    hd += struct.pack('<I', H) + struct.pack('<I', W) + struct.pack('<I', len(raw))
    hd += struct.pack('<I', 0) + struct.pack('<I', 1) + b'\x00' * 44
    hd += struct.pack('<I', 32) + struct.pack('<I', 0x4) + b'DXT5' + b'\x00' * 20
    hd += struct.pack('<I', 0x1000) + struct.pack('<I', 0) + struct.pack('<I', 0) + struct.pack('<I', 0) + struct.pack('<I', 0)
    return Image.open(io.BytesIO(bytes(hd) + raw)).convert('RGBA')


def punch_question_marks(alpha: Image.Image, marks) -> Image.Image:
    """在 alpha 上按给定位置挖出问号（游戏 UI 里问号是叠加画的，资产里没有整图）。"""
    for cx, cy, size in marks:
        font = ImageFont.truetype(str(FONT), size)
        glyph = Image.new('L', (size * 2, size * 2), 0)
        ImageDraw.Draw(glyph).text((size, size), '?', font=font, fill=255, anchor='mm')
        bbox = glyph.getbbox()
        if not bbox:
            continue
        glyph = glyph.crop(bbox)
        left, top = cx - glyph.width // 2, cy - glyph.height // 2
        patch = alpha.crop((left, top, left + glyph.width, top + glyph.height))
        inv = glyph.point(lambda v: 255 - v)
        alpha.paste(Image.composite(patch, Image.new('L', patch.size, 0), inv), (left, top))
    return alpha


def build(key: str) -> None:
    texture, marks = JOBS[key]
    img = decode(texture).crop((0, 0, W, W))  # 去掉下方两枚小图
    alpha = img.split()[-1]
    if marks:
        alpha = punch_question_marks(alpha, marks)

    white = Image.new('RGBA', (W, W), (255, 255, 255, 255))
    white.putalpha(alpha)

    bbox = alpha.getbbox()
    if not bbox:
        raise SystemExit(f'{texture}: 整张都是透明的，检查一下资产是否导对了')
    subject = white.crop(bbox)

    side = max(subject.size)
    canvas = Image.new('RGBA', (side, side), (255, 255, 255, 0))
    canvas.paste(subject, ((side - subject.width) // 2, (side - subject.height) // 2))

    dest = OUT / f'{key}.png'
    canvas.resize((SIZE, SIZE), Image.LANCZOS).save(dest)
    print(f'{texture:28s} -> {dest.name:14s} {dest.stat().st_size:6d} bytes  bbox={bbox}')

    # 深底预览，方便肉眼核对
    bg = Image.new('RGBA', (SIZE * 2, SIZE * 2), (28, 21, 18, 255))
    TMP.mkdir(exist_ok=True)
    Image.alpha_composite(bg, canvas.resize((SIZE * 2, SIZE * 2), Image.LANCZOS)).save(
        TMP / f'preview-{key}.png')


def main() -> None:
    keys = [sys.argv[1]] if len(sys.argv) > 1 else list(JOBS)
    for k in keys:
        if k not in JOBS:
            raise SystemExit(f'不认识的图标 {k!r}，可选：{", ".join(JOBS)}')
        build(k)


if __name__ == '__main__':
    main()
