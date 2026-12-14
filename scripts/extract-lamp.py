# -*- coding: utf-8 -*-
"""从用户游戏截图里抠出首页顶灯 → public/bg/lamp.png。

来源：用户 2026-12-14 在游戏里截的图（图鉴时看到的吊灯场景）。
游戏里对应的灯具资产（已核对）：
    AbandonedBar/Meshes/SM_Lamp_b、SM_Lamp_c（网格）
    AbandonedBar/Materials/MI_Lamps、MI_Lamp_2
    AbandonedBar/Textures/T_Lamp_A / T_Lamp_N / T_Lamp_RMA（花瓣灯罩贴图）
游戏没有单独的「韩语字体」/ 灯具导出建模工具可用，所以首页用的这张是从截图里
抠掉暗红墙面做的透明 PNG。

输入：.tools/lamps/lamp-crop.png（用户截图的裁切，210×200）
输出：public/bg/lamp.png（137×114，裁掉了透明边）

用法：C:\\Users\\NN\\miniconda3\\python.exe scripts/extract-lamp.py
"""
import sys
from collections import deque
from pathlib import Path

from PIL import Image, ImageFilter

sys.stdout.reconfigure(encoding='utf-8')

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / '.tools' / 'lamps' / 'lamp-crop.png'
OUT = ROOT / 'public' / 'bg' / 'lamp.png'


def is_bg(c):
    r, g, b = c
    return r < 90 and g < 45 and b < 45 and r >= g >= b - 5


def main():
    im = Image.open(SRC).convert('RGB')
    w, h = im.size
    px = im.load()

    bg = [[False] * w for _ in range(h)]
    q = deque()
    for x in range(w):
        for y in (0, h - 1):
            if is_bg(px[x, y]) and not bg[y][x]:
                bg[y][x] = True
                q.append((x, y))
    for y in range(h):
        for x in (0, w - 1):
            if is_bg(px[x, y]) and not bg[y][x]:
                bg[y][x] = True
                q.append((x, y))

    def diff(a, b):
        return abs(a[0] - b[0]) + abs(a[1] - b[1]) + abs(a[2] - b[2])

    while q:
        x, y = q.popleft()
        c = px[x, y]
        for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            nx, ny = x + dx, y + dy
            if 0 <= nx < w and 0 <= ny < h and not bg[ny][nx]:
                nc = px[nx, ny]
                if is_bg(nc) and diff(c, nc) <= 45:
                    bg[ny][nx] = True
                    q.append((nx, ny))

    alpha = Image.new('L', (w, h), 255)
    ap = alpha.load()
    for y in range(h):
        for x in range(w):
            if bg[y][x]:
                ap[x, y] = 0
    alpha = alpha.filter(ImageFilter.GaussianBlur(1.1))

    out = im.convert('RGBA')
    out.putalpha(alpha)

    bb = out.split()[3].getbbox()
    pad = 2
    box = (max(0, bb[0] - pad), max(0, bb[1] - pad), min(w, bb[2] + pad), min(h, bb[3] + pad))
    out = out.crop(box)
    out.save(OUT)
    print('saved', OUT, out.size)


if __name__ == '__main__':
    main()
