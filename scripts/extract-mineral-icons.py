# -*- coding: utf-8 -*-
"""把 UE 图标纹理（.ubulk, DXT5 256x320）切成站点用的 PNG。

每张纹理的排版是「上方一个主体图标 + 下方两枚小图」，这里按 alpha 找主体边界，
排除下方小图，居中裁成正方形，输出白剪影 + 透明背景。

用法：python extract-mineral-icons.py
"""
import io, struct, pathlib
from PIL import Image

SRC = pathlib.Path(r'F:\wiki\.tools\ueparse\out-icons')
OUT = pathlib.Path(r'F:\wiki\public\icons\minerals')

# 中文分类名 -> 纹理名（与 src/data/mineral-categories.js 的 slug 对应）
MAP = [
    ('precious-gems', 'NobleCrystal'),
    ('quartz', 'Crystal'),
    ('diamond', 'CutDiamond'),
    ('corundum', 'Corundum'),
    ('jade-like', 'Jade'),
    ('organic', 'OrganicFragment'),
    ('noble-metal', 'Gold'),
    ('base-metal', 'ClayBrick'),
    ('rock', 'Rock'),
    ('anomalous', 'FleshMass_Corruption'),
    ('waste', 'Waste'),
]

# 其他界面图标：文档（合着的书）与图鉴（打开带书签的书），输出到 public/icons/
EXTRA = [
    ('document', 'BookCover'),
    ('codex', 'IllustrationHandbook'),
]
EXTRA_OUT = pathlib.Path(r'F:\wiki\public\icons')

W, H = 256, 320
SIZE = 96          # 输出边长
PAD = 4            # 主体四周留白（相对原图）


def make_dds(data: bytes, w: int, h: int, fourcc: bytes = b'DXT5') -> bytes:
    hd = bytearray()
    hd += b'DDS ' + struct.pack('<I', 124)
    hd += struct.pack('<I', 0x1 | 0x2 | 0x4 | 0x1000 | 0x80000)
    hd += struct.pack('<I', h) + struct.pack('<I', w) + struct.pack('<I', len(data))
    hd += struct.pack('<I', 0) + struct.pack('<I', 1) + b'\x00' * 44
    hd += struct.pack('<I', 32) + struct.pack('<I', 0x4) + fourcc + b'\x00' * 20
    hd += struct.pack('<I', 0x1000) + b'\x00' * 16
    return bytes(hd) + data


def load(tex: str) -> Image.Image:
    raw = (SRC / f'T_Icon_{tex}.ubulk').read_bytes()
    img = Image.open(io.BytesIO(make_dds(raw, W, H))).convert('RGBA')
    return img


def main_body(img: Image.Image) -> Image.Image:
    """切掉下方小图，返回主体的 bounding box 裁切。"""
    alpha = img.getchannel('A')
    px = alpha.load()

    # 找第一段足够长的全透明行，视为主体与小图的分界
    blank_run = 0
    cut = H
    for y in range(H):
        row_empty = all(px[x, y] == 0 for x in range(0, W, 2))
        if row_empty:
            blank_run += 1
            if blank_run >= 6 and y > H // 3:
                cut = y - blank_run + 1
                break
        else:
            blank_run = 0

    top = img.crop((0, 0, W, cut))
    bbox = top.getchannel('A').getbbox()
    if not bbox:
        raise SystemExit('主体是空的')
    x0, y0, x1, y1 = bbox
    x0, y0 = max(0, x0 - PAD), max(0, y0 - PAD)
    x1, y1 = min(W, x1 + PAD), min(cut, y1 + PAD)
    return top.crop((x0, y0, x1, y1))


def to_white_square(crop: Image.Image, size: int) -> Image.Image:
    w, h = crop.size
    side = max(w, h)
    canvas = Image.new('RGBA', (side, side), (0, 0, 0, 0))
    canvas.paste(crop, ((side - w) // 2, (side - h) // 2), crop)
    # 统一成白色剪影，保留 alpha
    white = Image.new('RGBA', canvas.size, (255, 255, 255, 255))
    white.putalpha(canvas.getchannel('A'))
    return white.resize((size, size), Image.LANCZOS)


if __name__ == '__main__':
    OUT.mkdir(parents=True, exist_ok=True)
    for slug, tex in MAP:
        img = load(tex)
        body = main_body(img)
        icon = to_white_square(body, SIZE)
        path = OUT / f'{slug}.png'
        icon.save(path)
        print(f'{slug:14s} <- {tex:22s} 主体 {body.size}  -> {path.name}')

    EXTRA_OUT.mkdir(parents=True, exist_ok=True)
    for slug, tex in EXTRA:
        img = load(tex)
        body = main_body(img)
        icon = to_white_square(body, SIZE)
        path = EXTRA_OUT / f'{slug}.png'
        icon.save(path)
        print(f'{slug:14s} <- {tex:22s} 主体 {body.size}  -> icons/{path.name}')
