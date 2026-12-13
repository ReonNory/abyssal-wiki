# -*- coding: utf-8 -*-
"""生成首页引言两侧的标题装饰：T_GCMCTitleDeco（140x30 B8G8R8A8）。

原图是「细线在左 + 菱形在右」，镜像一份就是「菱形在左 + 细线在右」，
首页引言左右各放一个，菱形朝外。
"""
import pathlib
from PIL import Image, ImageOps

SRC = pathlib.Path(r'F:\wiki\.tools\ueparse\out-deco')
OUT = pathlib.Path(r'F:\wiki\public\icons')
TMP = pathlib.Path(r'F:\wiki\.tmp')
W, H = 140, 30
TARGET_W = 300

data = (SRC / 'T_GCMCTitleDeco.uasset').read_bytes()
img = Image.frombytes('RGBA', (W, H), data[-W * H * 4:], 'raw', 'BGRA')

alpha = img.split()[-1]
bbox = alpha.getbbox()
print('内容 bbox', bbox)


def to_white(im):
    a = im.split()[-1]
    wimg = Image.new('RGBA', im.size, (255, 255, 255, 255))
    wimg.putalpha(a)
    return wimg.crop(a.getbbox())


right = to_white(img)                  # 线在左、菱形在右
left = to_white(ImageOps.mirror(img))  # 菱形在左、线在右

# 放在文字左边用「菱形在右」的那张（菱形朝内、贴着文字），右边用镜像的那张。
# 2026-12-13 用户纠正过一次：一开始左右放反了，菱形甩在外面。
for im, slug in [(right, 'title-deco-left'), (left, 'title-deco-right')]:
    scale = TARGET_W / im.width
    out = im.resize((TARGET_W, max(1, round(im.height * scale))), Image.LANCZOS)
    dest = OUT / f'{slug}.png'
    out.save(dest)
    print(f'{slug}: {out.size}  {dest.stat().st_size}B')

# 预览：模拟引言两侧
sheet = Image.new('RGBA', (900, 90), (24, 12, 13, 255))
l = Image.open(OUT / 'title-deco-left.png')
r = Image.open(OUT / 'title-deco-right.png')
sheet.alpha_composite(l, (20, 35))
sheet.alpha_composite(r, (900 - 20 - r.width, 35))
sheet.save(TMP / 'title-deco-pair.png')
print('预览 .tmp/title-deco-pair.png')
