# -*- coding: utf-8 -*-
"""提取游戏里挂在墙上的画，输出到 public/paintings/。

资产在 `THESHOP/MiscInteractives/Painting/`。命名有个坑：
  正常版  T_Painting_Cats / T_Painting_Train / T_Painting_Stars / T_CityMap
  扭曲版  T_Painting_Cats_HighAwareness / T_Painting_Train_HighAwarenss（原文拼错了）/
          T_Painting_Stars_HighAwareness_jpg / T_Painting_CityMap
也就是**法顿霍姆地图的扭曲版叫 T_Painting_CityMap、正常版反而叫 T_CityMap**，别搞反。

纹理头怎么读（这些纹理没有 .ubulk，数据全内联在 .uasset）：
  格式串 "PF_XXX" 在文件里出现两次，第一次是名表、第二次是纹理头。
  纹理头里，格式串往前第 16/12 字节就是 SizeX / SizeY；
  像素数据从格式串的 FString 结束后紧接着开始。
"""
import io, struct, pathlib
from PIL import Image

SRC = pathlib.Path(r'F:\wiki\.tools\ueparse\out-paintings')
OUT = pathlib.Path(r'F:\wiki\public\paintings')
OUT.mkdir(parents=True, exist_ok=True)

# slug -> (纹理名, 作品名)
PAINTINGS = {
    'cats': ('T_Painting_Cats', '猫'),
    'train': ('T_Painting_Train', '中城区环线'),
    'stars': ('T_Painting_Stars', '赤道带星空的想象'),
    'citymap': ('T_CityMap', '法顿霍姆'),
}
MAX_SIDE = 1400


def dds_hdr(w, h, fourcc):
    block = 8 if fourcc == b'DXT1' else 16
    hd = bytearray()
    hd += b'DDS ' + struct.pack('<I', 124)
    hd += struct.pack('<I', 0x1 | 0x2 | 0x4 | 0x1000 | 0x80000)
    hd += struct.pack('<I', h) + struct.pack('<I', w)
    hd += struct.pack('<I', max(1, (w + 3) // 4) * max(1, (h + 3) // 4) * block)
    hd += struct.pack('<I', 0) + struct.pack('<I', 1) + b'\x00' * 44
    hd += struct.pack('<I', 32) + struct.pack('<I', 0x4) + fourcc + b'\x00' * 20
    hd += struct.pack('<I', 0x1000) + struct.pack('<I', 0) + struct.pack('<I', 0) + struct.pack('<I', 0) + struct.pack('<I', 0)
    return bytes(hd)


def find_format(data):
    for fmt in (b'PF_DXT1', b'PF_DXT5', b'PF_B8G8R8A8'):
        i = data.find(fmt, 0x100)  # 跳过名表
        if i > 0:
            return fmt, i
    raise ValueError('找不到纹理头')


def load(name):
    data = (SRC / (name + '.uasset')).read_bytes()
    fmt, pf = find_format(data)
    (w,) = struct.unpack('<i', data[pf - 16:pf - 12])
    (h,) = struct.unpack('<i', data[pf - 12:pf - 8])
    start = pf + 4 + len(fmt) + 1
    if fmt == b'PF_B8G8R8A8':
        need = w * h * 4
        return Image.frombytes('RGBA', (w, h), data[start:start + need], 'raw', 'BGRA').convert('RGB')
    need = w * h  # DXT1 = 0.5 字节/像素
    return Image.open(io.BytesIO(dds_hdr(w, h, b'DXT1') + data[start:start + need])).convert('RGB')


for slug, (tex, title) in PAINTINGS.items():
    img = load(tex)
    scale = min(1, MAX_SIDE / max(img.size))
    if scale < 1:
        img = img.resize((round(img.width * scale), round(img.height * scale)), Image.LANCZOS)
    dest = OUT / f'{slug}.jpg'
    img.save(dest, quality=88, optimize=True, progressive=True)
    print(f'{title:8s} {tex:26s} -> {dest.name}  {img.size[0]}x{img.size[1]}  {dest.stat().st_size // 1024}KB')
