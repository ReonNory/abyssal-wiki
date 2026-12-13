# -*- coding: utf-8 -*-
"""提取「宝石刻面台」的设备线稿，输出 public/icons/facet-table.png。

资产：`HouseUpgrade/Textures/T_HouseUpgrade_刻面机_白线透明`
  1024×1024 DXT5，带 .ubulk —— DXT5 是 1 字节/像素，所以 ubulk 开头那 1MB 是 mip0，
  后面的 344 KB 是 mip 链（512² 262KB + 256² 65KB + …）。

原图是白色线条 + 透明背景，直接当 mask 用，页面里用 currentColor 上色。
`HouseUpgrade/Textures/` 下每个工位都有这么一对（`T_HouseUpgrade_<工位>` 和 `..._白线透明`），
要加别的工位图标改 TEX 就行。
"""
import io, struct, pathlib
from PIL import Image

SRC = pathlib.Path(r'F:\wiki\.tools\ueparse\out-facet-icon')
OUT = pathlib.Path(r'F:\wiki\public\icons')
TEX = 'T_HouseUpgrade_刻面机_白线透明'
SIZE = 1024
OUTPUT = 256


def main():
    ub = (SRC / (TEX + '.ubulk')).read_bytes()
    raw = ub[:SIZE * SIZE]  # DXT5 mip0

    hd = bytearray()
    hd += b'DDS ' + struct.pack('<I', 124)
    hd += struct.pack('<I', 0x1 | 0x2 | 0x4 | 0x1000 | 0x80000)
    hd += struct.pack('<I', SIZE) + struct.pack('<I', SIZE) + struct.pack('<I', len(raw))
    hd += struct.pack('<I', 0) + struct.pack('<I', 1) + b'\x00' * 44
    hd += struct.pack('<I', 32) + struct.pack('<I', 0x4) + b'DXT5' + b'\x00' * 20
    hd += struct.pack('<I', 0x1000) + struct.pack('<I', 0) + struct.pack('<I', 0) + struct.pack('<I', 0) + struct.pack('<I', 0)

    img = Image.open(io.BytesIO(bytes(hd) + raw)).convert('RGBA')
    alpha = img.split()[-1]
    bbox = alpha.getbbox()
    subject = img.crop(bbox)

    side = max(subject.size)
    canvas = Image.new('RGBA', (side, side), (255, 255, 255, 0))
    canvas.paste(subject, ((side - subject.width) // 2, (side - subject.height) // 2))

    dest = OUT / 'facet-table.png'
    canvas.resize((OUTPUT, OUTPUT), Image.LANCZOS).save(dest)
    print(f'{TEX}  {SIZE}x{SIZE}  bbox={bbox}  -> {dest.name} {dest.stat().st_size}B')


if __name__ == '__main__':
    main()
