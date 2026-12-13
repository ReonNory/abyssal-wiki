# -*- coding: utf-8 -*-
"""把 .ubulk 包一层 DDS 头解码成 PNG，用于肉眼看 UI 纹理（一次性排查用）。"""
import io, struct, pathlib, sys
from PIL import Image

src = pathlib.Path(sys.argv[1])
name = sys.argv[2] if len(sys.argv) > 2 else src.stem
W = int(sys.argv[3]) if len(sys.argv) > 3 else 256
H = int(sys.argv[4]) if len(sys.argv) > 4 else 320

raw = src.read_bytes()
hd = bytearray()
hd += b'DDS ' + struct.pack('<I', 124)
hd += struct.pack('<I', 0x1 | 0x2 | 0x4 | 0x1000 | 0x80000)
hd += struct.pack('<I', H) + struct.pack('<I', W) + struct.pack('<I', len(raw))
hd += struct.pack('<I', 0) + struct.pack('<I', 1) + b'\x00' * 44
hd += struct.pack('<I', 32) + struct.pack('<I', 0x4) + b'DXT5' + b'\x00' * 20
hd += struct.pack('<I', 0x1000) + struct.pack('<I', 0) + struct.pack('<I', 0) + struct.pack('<I', 0) + struct.pack('<I', 0)
img = Image.open(io.BytesIO(bytes(hd) + raw)).convert('RGBA')

out = pathlib.Path(r'F:\wiki\.tmp')
out.mkdir(exist_ok=True)
img.save(out / f'{name}-raw.png')

# 深底预览（方便看白剪影）
bg = Image.new('RGBA', (W * 2, H * 2), (28, 21, 18, 255))
Image.alpha_composite(bg, img.resize((W * 2, H * 2), Image.LANCZOS)).save(out / f'{name}-preview.png')

print(f'{src.name}: {img.size}  bbox={img.getbbox()}')
