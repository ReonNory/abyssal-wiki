# -*- coding: utf-8 -*-
"""生成分页用的装饰箭头：T_FancyRightArrow 原图做右箭头，水平镜像做左箭头。
输出 public/icons/arrow-left.png / arrow-right.png（透明底白剪影，页面用 mask + currentColor 上色）。
"""
import pathlib
from PIL import Image, ImageOps

SRC = pathlib.Path(r'F:\wiki\.tools\ueparse\out-arrows')
OUT = pathlib.Path(r'F:\wiki\public\icons')
TMP = pathlib.Path(r'F:\wiki\.tmp')
W, H = 372, 130
TARGET_W = 160

data = (SRC / 'T_FancyRightArrow.uasset').read_bytes()
img = Image.frombytes('RGBA', (W, H), data[-W * H * 4:], 'raw', 'BGRA')

alpha = img.split()[-1]
bbox = alpha.getbbox()
print('内容 bbox', bbox)


def to_white(im):
    a = im.split()[-1]
    white = Image.new('RGBA', im.size, (255, 255, 255, 255))
    white.putalpha(a)
    return white.crop(a.getbbox())


right = to_white(img)
left = to_white(ImageOps.mirror(img))

for im, slug in [(left, 'arrow-left'), (right, 'arrow-right')]:
    scale = TARGET_W / im.width
    out = im.resize((TARGET_W, max(1, round(im.height * scale))), Image.LANCZOS)
    dest = OUT / f'{slug}.png'
    out.save(dest)
    print(f'{slug}: {out.size}  {dest.stat().st_size}B')

# 预览（模拟按钮）
sheet = Image.new('RGBA', (760, 120), (28, 21, 18, 255))
l = Image.open(OUT / 'arrow-left.png')
r = Image.open(OUT / 'arrow-right.png')
sheet.alpha_composite(l, (20, 30))
sheet.alpha_composite(r, (400, 30))
sheet.save(TMP / 'fancy-both.png')
print('预览 .tmp/fancy-both.png')
