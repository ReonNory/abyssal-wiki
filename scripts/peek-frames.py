# -*- coding: utf-8 -*-
"""解码三个内联 UI 框纹理，输出预览图用于核对（一次性排查）。"""
import io, struct, pathlib
from PIL import Image

SRC = pathlib.Path(r'F:\wiki\.tools\ueparse\out-icons')
OUT = pathlib.Path(r'F:\wiki\.tmp')
OUT.mkdir(exist_ok=True)


def from_bgra(name, w, h):
    data = (SRC / name).read_bytes()
    n = w * h * 4
    img = Image.frombytes('RGBA', (w, h), data[-n:], 'raw', 'BGRA')
    return img


def from_dxt5(name, w, h):
    data = (SRC / name).read_bytes()
    raw = data[-int(len(data) * 0) or None:]
    # 取最后一个 w*h 字节作为 mip0
    raw = data[-(w * h):]
    hd = bytearray()
    hd += b'DDS ' + struct.pack('<I', 124)
    hd += struct.pack('<I', 0x1 | 0x2 | 0x4 | 0x1000 | 0x80000)
    hd += struct.pack('<I', h) + struct.pack('<I', w) + struct.pack('<I', len(raw))
    hd += struct.pack('<I', 0) + struct.pack('<I', 1) + b'\x00' * 44
    hd += struct.pack('<I', 32) + struct.pack('<I', 0x4) + b'DXT5' + b'\x00' * 20
    hd += struct.pack('<I', 0x1000) + struct.pack('<I', 0) + struct.pack('<I', 0) + struct.pack('<I', 0) + struct.pack('<I', 0)
    return Image.open(io.BytesIO(bytes(hd) + raw)).convert('RGBA')


jobs = [
    ('T_GFWindow_Rec_NoFill.uasset', 23, 23, 'bgra'),
    ('T_GFWindow_Line.uasset', 498, 2, 'bgra'),
    ('T_DecoFrame32.uasset', 32, 32, 'dxt5'),
]

for name, w, h, kind in jobs:
    img = from_bgra(name, w, h) if kind == 'bgra' else from_dxt5(name, w, h)
    stem = pathlib.Path(name).stem
    img.save(OUT / f'{stem}-raw.png')
    # 深底放大预览（放大小图才能看清）
    scale = max(1, 260 // max(w, h))
    big = img.resize((w * scale * 2, h * scale * 2), Image.NEAREST)
    bg = Image.new('RGBA', big.size, (120, 80, 60, 255))  # 中间色底，白黑都看得见
    Image.alpha_composite(bg, big).save(OUT / f'{stem}-preview.png')
    print(f'{stem}: {w}x{h} bbox={img.getbbox()} -> .tmp/{stem}-preview.png')
