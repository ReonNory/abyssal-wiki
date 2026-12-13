"""导出 .NET 嵌入资源并分析其结构：十六进制头、ASCII 串、UTF-16 串、数值模式。只读。"""
import struct
import re
from pathlib import Path

TARGET = r"C:\Users\NN\Desktop\新建文件夹\地渊珠宝匠查询小工具1.0.2.exe"
BIN = Path(r"F:\wiki\_resource.bin")
REPORT = Path(r"F:\wiki\_resource_report.txt")

d = Path(TARGET).read_bytes()


def u16(o): return struct.unpack_from("<H", d, o)[0]
def u32(o): return struct.unpack_from("<I", d, o)[0]


pe = u32(0x3C)
coff = pe + 4
nsec = u16(coff + 2)
opt_off = coff + 20
plus = u16(opt_off) == 0x20B
dd = opt_off + (112 if plus else 96)
cli_rva = u32(dd + 14 * 8)
sec_off = opt_off + u16(coff + 16)
secs = []
for i in range(nsec):
    o = sec_off + i * 40
    secs.append((u32(o + 12), u32(o + 8), u32(o + 20), u32(o + 16)))


def r2o(rva):
    for va, vs, ra, rs in secs:
        if va <= rva < va + max(vs, rs):
            return ra + (rva - va)
    return None


cli = r2o(cli_rva)
res_rva = u32(cli + 24)
res_size = u32(cli + 28)
ro = r2o(res_rva)
length = u32(ro)
blob = d[ro + 4: ro + 4 + length]
BIN.write_bytes(blob)

lines = [f"资源长度: {len(blob)}", ""]

# 十六进制头
lines.append("=== 前 256 字节 (hex) ===")
for i in range(0, min(256, len(blob)), 16):
    chunk = blob[i:i+16]
    hx = " ".join(f"{b:02x}" for b in chunk)
    asc = "".join(chr(b) if 32 <= b < 127 else "." for b in chunk)
    lines.append(f"{i:08x}  {hx:<47}  {asc}")

# ASCII 串
ascii_strs = re.findall(rb"[\x20-\x7e]{4,}", blob)
lines.append("")
lines.append(f"=== ASCII 串: {len(ascii_strs)} 条（前 80）===")
for s in ascii_strs[:80]:
    lines.append("  " + s.decode("ascii")[:120])

# UTF-16LE 串（含中文）
u16_text = blob.decode("utf-16-le", errors="ignore")
runs = re.findall(r"[\u4e00-\u9fffA-Za-z0-9 \-_/\.%：，。·、（）()]{3,}", u16_text)
zh = [r for r in runs if re.search(r"[\u4e00-\u9fff]", r)]
lines.append("")
lines.append(f"=== UTF-16LE 含中文串: {len(zh)} 条（前 120）===")
for s in zh[:120]:
    lines.append("  " + s[:120])

REPORT.write_text("\n".join(lines), encoding="utf-8")
print(f"blob={len(blob)} ascii={len(ascii_strs)} zh={len(zh)}")
