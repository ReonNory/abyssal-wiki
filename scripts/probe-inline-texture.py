# -*- coding: utf-8 -*-
"""探查内联纹理（没有独立 .ubulk 的资产）：打印 PF_* 格式串位置与纹理头里的尺寸。

用法：python probe-inline-texture.py <uasset 路径> [...]
输出每个文件的：第二次出现的 PF_xxx、它前面 16 / 12 字节处的 int32（应为 SizeX / SizeY）、
以及格式串结束后剩余的字节数，用来推断字节/像素与是否对得上。
"""
import struct, sys, pathlib

BPP = {'PF_B8G8R8A8': 4, 'PF_R8G8B8A8': 4, 'PF_DXT1': 0.5, 'PF_DXT5': 1.0,
       'PF_BC1': 0.5, 'PF_BC3': 1.0, 'PF_G8': 1, 'PF_R8': 1}

for arg in sys.argv[1:]:
    p = pathlib.Path(arg)
    data = p.read_bytes()
    print(f'\n=== {p.name}  ({len(data)} bytes) ===')
    hits = []
    i = 0
    while True:
        i = data.find(b'PF_', i)
        if i < 0:
            break
        end = data.find(b'\x00', i)
        fmt = data[i:end].decode('ascii', 'replace')
        hits.append((i, fmt))
        i = end
    for idx, (off, fmt) in enumerate(hits):
        sx = struct.unpack('<i', data[off - 16:off - 12])[0]
        sy = struct.unpack('<i', data[off - 12:off - 8])[0]
        bpp = BPP.get(fmt)
        after = data.find(b'\x00', off) + 1
        remain = len(data) - after
        px = None
        if bpp and sx > 0 and sy > 0:
            px = sx * sy * bpp
        print(f'  [{idx}] off=0x{off:06x} fmt={fmt:14s} sx={sx:5d} sy={sy:5d} '
              f'预期像素={px} 实际剩余={remain} 匹配={px == remain if px else "-"}')
