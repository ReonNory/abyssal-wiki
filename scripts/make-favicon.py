# -*- coding: utf-8 -*-
"""用图鉴图标（摊开带书签的书）生成站点 favicon。

白色剪影本身在浅色标签栏上看不见，所以垫一个黑色圆角底（和游戏里的图标样式一致）。
输出 SVG（内嵌 PNG），文件名沿用 public/favicon.svg，Starlight 默认就会用它。
"""
import base64, io, pathlib
from PIL import Image, ImageDraw

SRC = pathlib.Path(r'F:\wiki\public\icons\codex.png')
OUT = pathlib.Path(r'F:\wiki\public\favicon.svg')

SIZE = 128          # SVG viewBox
PAD = 22            # 书在方块里的内缩
RADIUS = 26         # 圆角
BG = (11, 11, 13)


def main():
    icon = Image.open(SRC).convert('RGBA')
    box = SIZE - PAD * 2
    icon = icon.resize((box, box), Image.LANCZOS)

    canvas = Image.new('RGBA', (SIZE, SIZE), (0, 0, 0, 0))
    d = ImageDraw.Draw(canvas)
    d.rounded_rectangle([0, 0, SIZE - 1, SIZE - 1], radius=RADIUS, fill=BG + (255,))
    canvas.alpha_composite(icon, (PAD, PAD))

    buf = io.BytesIO()
    canvas.save(buf, format='PNG', optimize=True)
    b64 = base64.b64encode(buf.getvalue()).decode('ascii')

    svg = (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {SIZE} {SIZE}">'
        f'<image href="data:image/png;base64,{b64}" width="{SIZE}" height="{SIZE}"/>'
        f'</svg>'
    )
    OUT.write_text(svg, encoding='utf-8')
    print(f'{OUT}  {len(svg)} 字节（内嵌 PNG {len(buf.getvalue())} 字节）')


if __name__ == '__main__':
    main()
