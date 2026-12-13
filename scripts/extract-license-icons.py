# -*- coding: utf-8 -*-
"""生成各执照的图标：通用剪影（T_Icon_License）+ 各执照的边框色（从证书大图取）。

输出：
  public/icons/license.png            白色剪影（页面里用 mask + CSS 变量上色）
  public/icons/licenses/<slug>.png    每个执照的彩色版（直接用）
  src/data/license-colors.json        颜色表
"""
import io, struct, pathlib, json
from PIL import Image

SRC = pathlib.Path(r'F:\wiki\.tools\ueparse\out-license-icon')
OUT = pathlib.Path(r'F:\wiki\public\icons\licenses')
DATA = pathlib.Path(r'F:\wiki\src\data\license-colors.json')
TMP = pathlib.Path(r'F:\wiki\.tmp')
OUT.mkdir(parents=True, exist_ok=True)

W, H, SIZE = 256, 320, 128
BW, BH, BSIZE = 1557, 848, 1557 * 848 * 4

LICENSES = [
    ('copper', 'Copper1', '铜执照'),
    ('silver', 'Silver', '银执照'),
    ('gold', 'Gold', '金执照'),
    ('crystal', 'Crystal', '水晶执照'),
    ('emerald', 'Emerald', '祖母绿执照'),
    ('sapphire', 'Sapphire', '蓝宝石执照'),
    ('ruby', 'Ruby', '红宝石执照'),
    ('diamond', 'Diamond', '钻石执照'),
    ('master', 'Master', '大师执照'),
]


def decode_icon():
    raw = (SRC / 'T_Icon_License.ubulk').read_bytes()
    hd = bytearray()
    hd += b'DDS ' + struct.pack('<I', 124)
    hd += struct.pack('<I', 0x1 | 0x2 | 0x4 | 0x1000 | 0x80000)
    hd += struct.pack('<I', H) + struct.pack('<I', W) + struct.pack('<I', len(raw))
    hd += struct.pack('<I', 0) + struct.pack('<I', 1) + b'\x00' * 44
    hd += struct.pack('<I', 32) + struct.pack('<I', 0x4) + b'DXT5' + b'\x00' * 20
    hd += struct.pack('<I', 0x1000) + struct.pack('<I', 0) + struct.pack('<I', 0) + struct.pack('<I', 0) + struct.pack('<I', 0)
    return Image.open(io.BytesIO(bytes(hd) + raw)).convert('RGBA').crop((0, 0, W, W))


def border_color(tex: str):
    """取证书大图上边框的颜色（去掉过暗过亮的边缘）。"""
    p = SRC / f'T_ReputationLicense_{tex}.uasset'
    data = p.read_bytes()
    img = Image.frombytes('RGBA', (BW, BH), data[-BSIZE:], 'raw', 'BGRA')
    strip = img.crop((150, 10, BW - 150, 46))
    px = [c for c in strip.getdata() if c[3] > 200 and 40 < sum(c[:3]) / 3 < 235]
    if not px:
        px = [c for c in strip.getdata() if c[3] > 200]
    avg = tuple(sum(c[i] for c in px) // len(px) for i in range(3))
    return avg


# 图标主体（白色剪影，128x128 居中）
icon = decode_icon()
alpha = icon.split()[-1]
bbox = alpha.getbbox()
white = Image.new('RGBA', icon.size, (255, 255, 255, 255))
white.putalpha(alpha)
subject = white.crop(bbox)
side = max(subject.size)
canvas = Image.new('RGBA', (side, side), (255, 255, 255, 0))
canvas.paste(subject, ((side - subject.width) // 2, (side - subject.height) // 2))
silhouette_alpha = canvas.resize((SIZE, SIZE), Image.LANCZOS).split()[-1]

plain = Image.new('RGBA', (SIZE, SIZE), (255, 255, 255, 255))
plain.putalpha(silhouette_alpha)
plain.save(pathlib.Path(r'F:\wiki\public\icons') / 'license.png')

def ensure_readable(rgb):
    """大师执照的证书边框是近黑色的（#322d28），直接拿来画图标在深色页面上看不见。
    这里只对过暗的颜色按亮度等比提亮，其余原样保留。"""
    r, g, b = rgb
    luma = 0.2126 * r + 0.7152 * g + 0.0722 * b
    if luma >= 55:
        return rgb, False
    k = 100 / max(luma, 1)
    return tuple(min(255, int(c * k)) for c in rgb), True


colors = {}
for slug, tex, cn in LICENSES:
    rgb = border_color(tex)
    rgb, adjusted = ensure_readable(rgb)
    hexs = '#%02x%02x%02x' % rgb
    colored = Image.new('RGBA', (SIZE, SIZE), rgb + (255,))
    colored.putalpha(silhouette_alpha)
    colored.save(OUT / f'{slug}.png')
    colors[slug] = {'cn': cn, 'hex': hexs, 'rgb': list(rgb), 'texture': tex,
                    **({'adjusted': True} if adjusted else {})}
    print(f'  {slug:9s} {cn:6s} {hexs}  rgb{rgb}' + ('  (原色过暗，已提亮)' if adjusted else ''))

DATA.write_text(json.dumps(colors, ensure_ascii=False, indent=1), encoding='utf-8')
print()
print('输出', OUT, '/', DATA)

# 预览拼图
sheet = Image.new('RGBA', (SIZE * len(LICENSES), SIZE + 28), (28, 21, 18, 255))
from PIL import ImageDraw
draw = ImageDraw.Draw(sheet)
for i, (slug, tex, cn) in enumerate(LICENSES):
    im = Image.open(OUT / f'{slug}.png')
    sheet.alpha_composite(im, (i * SIZE, 0))
    draw.text((i * SIZE + 8, SIZE + 6), slug, fill=(249, 227, 206, 255))
sheet.save(TMP / 'license-sheet.png')
print('预览 .tmp/license-sheet.png')
