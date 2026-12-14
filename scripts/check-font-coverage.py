# -*- coding: utf-8 -*-
"""检查构建产物里的可见字符是否被字体分片覆盖（2026-12-14 改成分片方案）。

字体分片由 scripts/build-fonts.ps1 生成，方案与 unicode-range 见 astro.config.mjs 的 FONT_SHARDS。
本脚本做两件事：
  1. 把所有 woff2 的 cmap 并起来，对照 dist 里每种语言页面的真实可见文字，报告缺字；
  2. 按页面语言估算会加载哪些字体分片、合计多少 KB（unused 分片不该出现）。

用法：python scripts/check-font-coverage.py        # 构建后跑
"""
import collections
import re
import sys
import pathlib
from fontTools.ttLib import TTFont

sys.stdout.reconfigure(encoding="utf-8")

DIST = pathlib.Path(r"F:\wiki\dist")
FONTS = pathlib.Path(r"F:\wiki\public\fonts")
LANG_DIRS = ["en", "zh-Hant", "ja", "ko", "de", "fr", "es", "ru", "pt-BR"]

TAG = re.compile(r"<[^>]+>")
DROP = re.compile(r"<(script|style)\b.*?</\1>", re.S | re.I)
COMMENT = re.compile(r"<!--.*?-->", re.S)
FACE = re.compile(
    r"@font-face\{font-family:'([^']+)';src:url\('([^']+)'\).*?unicode-range:([^}]+)\}"
)


def visible_text(html):
    html = COMMENT.sub(" ", html)
    html = DROP.sub(" ", html)
    return TAG.sub(" ", html)


def parse_ranges(spec):
    out = []
    for part in spec.split(","):
        part = part.strip()
        if not part.startswith("U+"):
            continue
        body = part[2:]
        if "-" in body:
            a, b = body.split("-", 1)
            out.append((int(a, 16), int(b, 16)))
        else:
            out.append((int(body, 16), int(body, 16)))
    return out


def main():
    # 1) 所有分片的 cmap 并集
    cmap = set()
    files = sorted(FONTS.glob("*.woff2"))
    for p in files:
        cmap |= set(TTFont(p).getBestCmap().keys())

    chars_by_lang = collections.defaultdict(collections.Counter)
    pages = 0
    for p in DIST.rglob("*.html"):
        rel = p.relative_to(DIST)
        lang = rel.parts[0] if rel.parts and rel.parts[0] in LANG_DIRS else "zh-CN"
        chars_by_lang[lang].update(visible_text(p.read_text(encoding="utf-8", errors="ignore")))
        pages += 1

    all_chars = collections.Counter()
    for c in chars_by_lang.values():
        all_chars.update(c)

    ignore = set("　\u3000\u200b\ufeff")
    missing = {c: n for c, n in all_chars.items()
               if ord(c) not in cmap and c not in ignore and not c.isspace()}

    print(f"扫描 {pages} 个 HTML，可见字符 {len(all_chars)}（去重）")
    print(f"字体分片 {len(files)} 个，cmap 并集 {len(cmap)} 字")
    print(f"缺字 {len(missing)} 个")
    for c, n in sorted(missing.items(), key=lambda x: -x[1])[:120]:
        print(f"  {c}  U+{ord(c):04X}  出现 {n} 次")

    # 2) 每页会请求哪些分片（从生成的 HTML 里解析 @font-face，Regular 算一遍即可；
    #    Bold 的规律相同，实际还会多下几个对应 Bold 分片）
    sample = next(DIST.rglob("index.html"))
    html = sample.read_text(encoding="utf-8", errors="ignore")
    faces = []
    for m in FACE.finditer(html):
        _family, url, ranges = m.group(1), m.group(2), m.group(3)
        name = url.rsplit("/", 1)[-1]
        if "Regular" not in name:
            continue
        faces.append((name, parse_ranges(ranges)))
    if not faces:
        print("\n没能从 HTML 里解析到 @font-face（构建里没有 FONT_CSS？）")
        return 1

    sizes = {p.name: p.stat().st_size for p in files}
    print("\n=== 每种语言页面的小分片（Regular）预期请求 ===")
    for lang in ["zh-CN"] + LANG_DIRS:
        used = []
        seen = set()
        for ch in chars_by_lang.get(lang, {}):
            o = ord(ch)
            for name, ranges in faces:
                if any(a <= o <= b for a, b in ranges):
                    if name not in seen:
                        seen.add(name)
                        used.append(name)
                    break
        kb = sum(sizes.get(n, 0) for n in used) / 1024
        print(f"{lang:8s} {kb:7.1f} KB  " + " + ".join(used))
    return 1 if missing else 0


if __name__ == "__main__":
    sys.exit(main())
