# -*- coding: utf-8 -*-
"""排查 T_Painting_Stars_HighAwareness_jpg：像素起点处多了一个 8 字节头，
试不同偏移解 DXT5，看哪个偏移能解出真实画面（而不是纯灰）。"""
import io, struct, pathlib
from PIL import Image

src = pathlib.Path(r'F:\wiki\.tools\ueparse\out-paintings\T_Painting_Stars_HighAwareness_jpg.uasset')
data = src.read_bytes()
W, H = 2248, 1536
BASE = 0x219
need = ((W + 3) // 4) * ((H + 3) // 4) * 16


def dds(w, h):
    hd = bytearray()
    hd += b'DDS ' + struct.pack('<I', 124)
    hd += struct.pack('<I', 0x1 | 0x2 | 0x4 | 0x1000 | 0x80000)
    hd += struct.pack('<I', h) + struct.pack('<I', w) + struct.pack('<I', need)
    hd += struct.pack('<I', 0) + struct.pack('<I', 1) + b'\x00' * 44
    hd += struct.pack('<I', 32) + struct.pack('<I', 0x4) + b'DXT5' + b'\x00' * 20
    hd += struct.pack('<I', 0x1000) + struct.pack('<I', 0) + struct.pack('<I', 0) + struct.pack('<I', 0) + struct.pack('<I', 0)
    return bytes(hd)


out = pathlib.Path(r'F:\wiki\.tmp')
out.mkdir(exist_ok=True)

for off in (0, 4, 8, 12, 16, 24):
    raw = data[BASE + off:BASE + off + need]
    if len(raw) < need:
        print(f'off={off}: 数据不足（{len(raw)} < {need}）')
        continue
    try:
        img = Image.open(io.BytesIO(dds(W, H) + raw)).convert('RGB')
    except Exception as e:
        print(f'off={off}: 解码失败 {e}')
        continue
    small = img.resize((448, 306), Image.LANCZOS)
    px = list(small.getdata())
    uniq = len(set(px))
    print(f'off={off}: 唯一颜色 {uniq}')
    small.save(out / f'stars-twisted-off{off}.png')

print('输出在 .tmp/stars-twisted-off*.png')
