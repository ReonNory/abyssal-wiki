# -*- coding: utf-8 -*-
"""从 T_Icon_World 的白色剪影里裁出主体星球，输出透明底白剪影 PNG。

这张纹理的排版和矿物分类图标一样：上方一个主体，下方两枚小图。
这里只取主体，居中裁正方形，缩到 128px（顶栏图标显示 14px，留够高分屏余量）。
"""
import io, struct, pathlib
from PIL import Image

SRC = pathlib.Path(r'F:\wiki\.tools\ueparse\out-icons')
OUT = pathlib.Path(r'F:\wiki\public\icons')
W, H = 256, 320
SIZE = 128

raw = (SRC / 'T_Icon_World.ubulk').read_bytes()

hd = bytearray()
hd += b'DDS ' + struct.pack('<I', 124)
hd += struct.pack('<I', 0x1 | 0x2 | 0x4 | 0x1000 | 0x80000)
hd += struct.pack('<I', H) + struct.pack('<I', W) + struct.pack('<I', len(raw))
hd += struct.pack('<I', 0) + struct.pack('<I', 1) + b'\x00' * 44
hd += struct.pack('<I', 32) + struct.pack('<I', 0x4) + b'DXT5' + b'\x00' * 20
hd += struct.pack('<I', 0x1000) + struct.pack('<I', 0) + struct.pack('<I', 0) + struct.pack('<I', 0) + struct.pack('<I', 0)

img = Image.open(io.BytesIO(bytes(hd) + raw)).convert('RGBA')

# 只要上半部分（下方两枚小图不要）
top = img.crop((0, 0, W, W))
alpha = top.split()[-1]
bbox = alpha.getbbox()
print('主体 bbox:', bbox)

# 白剪影：形状完全由 alpha 决定，RGB 一律刷白
white = Image.new('RGBA', top.size, (255, 255, 255, 255))
white.putalpha(alpha)
subject = white.crop(bbox)

# 居中裁正方形
side = max(subject.size)
canvas = Image.new('RGBA', (side, side), (255, 255, 255, 0))
canvas.paste(subject, ((side - subject.width) // 2, (side - subject.height) // 2))

out = canvas.resize((SIZE, SIZE), Image.LANCZOS)
dest = OUT / 'world.png'
out.save(dest)
print('输出', dest, out.size, dest.stat().st_size, 'bytes')

# 顺便导一张深底预览给用户看
bg = Image.new('RGBA', (SIZE * 2, SIZE * 2), (28, 21, 18, 255))
big = canvas.resize((SIZE * 2, SIZE * 2), Image.LANCZOS)
prev = Image.alpha_composite(bg, big)
prev = prev.resize((SIZE * 3, SIZE * 3), Image.LANCZOS)
prev.save(pathlib.Path(r'F:\wiki\.tmp') / 'world-final-preview.png')
print('预览已存 .tmp/world-final-preview.png')
