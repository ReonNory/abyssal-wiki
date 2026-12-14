# -*- coding: utf-8 -*-
"""给 ShelfHome.astro 的 LABELS 每语言补一条 stele（幂等）。

按各语言已有的 oddities 文案映射，值一律用游戏本地化里的官方「石碑」译名。
"""
import io
import os
import re
import sys

root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.stdout.reconfigure(encoding="utf-8")
p = os.path.join(root, "src", "components", "ShelfHome.astro")
src = io.open(p, encoding="utf-8").read()

if "stele: " in src:
    print("LABELS 里已有 stele，跳过")
    sys.exit(0)

# oddities 原文 -> stele 官方译名
MAP = {
    "异物": "石碑",
    "Oddities": "Stele",
    "異物": "石碑",  # zh-Hant 与 ja 的 oddities 同形，而两者的「石碑」也同形
    "Fremdkörper": "Stele",
    "Corps étranger": "Stèle",
    "Objetos extraños": "Monolito",
    "Инородный предмет": "Стела",
    "이물질": "비석",
    "Estranhezas": "Estela",
}

def repl(m):
    odd_line, odd_val, indent_sources = m.group(1), m.group(2), m.group(3)
    stele = MAP.get(odd_val)
    if not stele:
        raise SystemExit("没给 oddities=%r 配 stele 译名" % odd_val)
    return "%s\t\tstele: '%s',\n%s" % (odd_line, stele, indent_sources)

new_src, n = re.subn(r"(oddities: '([^']*)',\n)(\t+sources:)", repl, src)
if n != 10:
    print("替换了 %d 处（应为 10），停下" % n)
    sys.exit(1)

io.open(p, "w", encoding="utf-8").write(new_src)
print("已补 %d 个语言的 stele 标签" % n)
