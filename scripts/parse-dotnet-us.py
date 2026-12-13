""".NET #US (user strings) 堆解析器。
从 PE 的 CLI 头 -> Metadata root -> #US 流，按 .NET 格式逐个读出字符串字面量。
只读文件，不执行样本。
"""
import struct
import sys
from pathlib import Path

TARGET = sys.argv[1] if len(sys.argv) > 1 else r"C:\Users\NN\Desktop\新建文件夹\地渊珠宝匠查询小工具1.0.2.exe"
OUT = Path(sys.argv[2]) if len(sys.argv) > 2 else Path(r"F:\wiki\_us_strings.txt")


def read_u16(d, o):
    return struct.unpack_from("<H", d, o)[0]


def read_u32(d, o):
    return struct.unpack_from("<I", d, o)[0]


def main():
    d = Path(TARGET).read_bytes()
    if d[:2] != b"MZ":
        print("not PE")
        return

    pe = read_u32(d, 0x3C)
    assert d[pe:pe+4] == b"PE\0\0"
    coff = pe + 4
    nsec = read_u16(d, coff + 2)
    opt_off = coff + 20
    magic = read_u16(d, opt_off)
    is_pe32plus = magic == 0x20B

    # Data Directory 起始：PE32 在 optional header +96，PE32+ 在 +112
    dd_off = opt_off + (112 if is_pe32plus else 96)
    cli_rva = read_u32(d, dd_off + 14 * 8)
    cli_size = read_u32(d, dd_off + 14 * 8 + 4)
    if cli_rva == 0:
        print("no CLI header (.NET)")
        return

    # section 表
    sec_off = opt_off + read_u16(d, coff + 16)
    sections = []
    for i in range(nsec):
        o = sec_off + i * 40
        name = d[o:o+8].rstrip(b"\0").decode("ascii", "ignore")
        vsize = read_u32(d, o + 8)
        vaddr = read_u32(d, o + 12)
        rsize = read_u32(d, o + 16)
        raddr = read_u32(d, o + 20)
        sections.append((name, vaddr, vsize, raddr, rsize))

    def rva2off(rva):
        for name, va, vs, ra, rs in sections:
            if va <= rva < va + max(vs, rs):
                return ra + (rva - va)
        return None

    cli_off = rva2off(cli_rva)
    # CLI header: cb(4) major(2) minor(2) metadata rva(4) metadata size(4) ...
    meta_rva = read_u32(d, cli_off + 8)
    meta_off = rva2off(meta_rva)
    if d[meta_off:meta_off+4] != b"BSJB":
        print("BSJB signature not found")
        return

    # metadata root: sig(4) major(2) minor(2) reserved(4) verlen(4) version[verlen] flags(2) streams(2)
    p = meta_off + 4 + 2 + 2 + 4
    verlen = read_u32(d, p)
    p += 4 + verlen
    p += 2  # flags
    nstreams = read_u16(d, p)
    p += 2

    streams = {}
    for _ in range(nstreams):
        off = read_u32(d, p)
        size = read_u32(d, p + 4)
        p += 8
        # name 以 \0 结束，4 字节对齐
        start = p
        while d[p] != 0:
            p += 1
        name = d[start:p].decode("ascii", "ignore")
        p = start + ((p - start + 1 + 3) // 4) * 4
        streams[name] = (off, size)

    if "#US" not in streams:
        print("no #US stream, streams:", list(streams))
        return

    us_off, us_size = streams["#US"]
    base = meta_off + us_off
    end = base + us_size

    strings = []
    q = base + 1  # 第一字节是 0x00 保留
    while q < end:
        blen = d[q]
        q += 1
        if blen == 0:
            continue
        if blen & 0x80 == 0:
            length = blen
        elif blen & 0xC0 == 0x80:
            length = ((blen & 0x3F) << 8) | d[q]
            q += 1
        else:
            length = ((blen & 0x1F) << 24) | (d[q] << 16) | (d[q+1] << 8) | d[q+2]
            q += 3
        if length == 0 or q + length > end:
            break
        raw = d[q:q+length]
        q += length
        # 末尾可能有 terminal byte
        try:
            s = raw.decode("utf-16-le", "replace")
        except Exception:
            continue
        s = s.rstrip("\x00").rstrip("\x01")
        if s:
            strings.append(s)

    seen = set()
    uniq = []
    for s in strings:
        if s not in seen:
            seen.add(s)
            uniq.append(s)

    OUT.write_text("\n".join(uniq), encoding="utf-8")
    print(f"#US strings: {len(uniq)} (raw {len(strings)}) -> {OUT}")


main()
