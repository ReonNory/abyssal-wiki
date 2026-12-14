# -*- coding: utf-8 -*-
"""检查构建产物里的文字是否被字体分片覆盖，并估算每页会加载的字体大小。

2026-12-15 改为按页分片方案：每个中文/繁体/日文页面在 HTML 的 head 里内联自己的
@font-face（src/data/page-fonts.json -> public/fonts/pages/<id>-*.woff2），固定分片
（Nav / Latin / Hangul）在 astro.config.mjs 里全局声明。这里按页面 HTML 里实际出现的
@font-face 来算：页面可见字符 + JS 里的 CJK 字符（搜索弹窗等）会命中哪些分片、合计多少 KB。

用法：python scripts/check-font-coverage.py        # 构建后跑
"""
import collections
import re
import sys
import pathlib
from fontTools.ttLib import TTFont

sys.stdout.reconfigure(encoding="utf-8")

DIST = pathlib.Path(r"F:\wiki\dist")
LANG_DIRS = ["en", "zh-Hant", "ja", "ko", "de", "fr", "es", "ru", "pt-BR"]
HAN_LANGS = {"zh-CN", "zh-Hant", "ja"}

TAG = re.compile(r"<[^>]+>")
DROP = re.compile(r"<(script|style)\b.*?</\1>", re.S | re.I)
COMMENT = re.compile(r"<!--.*?-->", re.S)
HAN_CHAR = re.compile(r"[\u3040-\u30ff\u31f0-\u31ff\u3400-\u4dbf\u4e00-\u9fff\uf900-\ufaff]")
FACE = re.compile(
    r"@font-face\{font-family:'([^']+)';src:url\('([^']+)'\)[^}]*?font-weight:(\d+)[^}]*?unicode-range:([^}]+)\}"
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
    # JS 动态生成的 CJK 字符（ui-core.js 的搜索弹窗等）
    js_han = set()
    for p in DIST.rglob("*.js"):
        js_han |= set(HAN_CHAR.findall(p.read_text(encoding="utf-8", errors="ignore")))

    cmap_cache = {}
    def cmap_of(path):
        if path not in cmap_cache:
            cmap_cache[path] = set(TTFont(path).getBestCmap().keys())
        return cmap_cache[path]

    sizes = {p.relative_to(DIST / "fonts").as_posix(): p.stat().st_size
             for p in (DIST / "fonts").rglob("*.woff2")}

    def font_rel(url):
        """@font-face 的 URL -> dist/fonts 下的相对路径。"""
        if "/fonts/" in url:
            return url.split("/fonts/", 1)[1]
        return url.rsplit("/", 1)[-1]

    missing = collections.Counter()
    missing_pages = collections.Counter()
    stats = collections.defaultdict(list)

    pages = 0
    for p in DIST.rglob("*.html"):
        rel = p.relative_to(DIST)
        lang = rel.parts[0] if rel.parts and rel.parts[0] in LANG_DIRS else "zh-CN"
        if rel.name == "google7f57e4d52e141ce2.html":
            continue
        html = p.read_text(encoding="utf-8", errors="ignore")
        text = visible_text(html)
        chars = {c for c in text if c.isprintable()}
        if lang in HAN_LANGS:
            chars |= js_han
        faces = []
        families = []
        for m in FACE.finditer(html):
            _fam, url, weight, ranges = m.groups()
            family = _fam
            name = font_rel(url)
            faces.append((family, name, int(weight), parse_ranges(ranges)))
            if family not in families:
                families.append(family)
        if not faces:
            print(f"警告：{rel} 没有 @font-face")
            continue

        # 按字体栈顺序模拟（--sl-font: CN -> KR Nav -> KR），
        # 每个字符在每个字重下由第一个覆盖它的 family 提供（不继续 fallback 下载后面的分片）。
        hit = set()
        for ch in chars:
            o = ord(ch)
            for weight in (400, 700):
                for family in families:
                    name = next(
                        (n for f, n, w, ranges in faces
                         if f == family and w == weight and any(a <= o <= b for a, b in ranges)),
                        None,
                    )
                    if name:
                        hit.add(name)
                        break
        kb = sum(sizes.get(n, 0) for n in hit) / 1024
        stats[lang].append((kb, str(rel), sorted(hit)))
        pages += 1

        covered = set()
        for _f, name, _w, _ranges in faces:
            fp = DIST / "fonts" / name
            if fp.exists():
                covered |= cmap_of(fp)
        for ch in chars:
            if ord(ch) not in covered and ch not in "　\u3000\u200b\ufeff" and not ch.isspace():
                missing[ch] += 1
                missing_pages[str(rel)] += 1

    print(f"扫描 {pages} 个 HTML，{len(sizes)} 个 woff2 分片")
    print(f"缺字 {len(missing)} 个")
    for c, n in sorted(missing.items(), key=lambda x: -x[1])[:80]:
        print(f"  {c}  U+{ord(c):04X}  出现 {n} 次")

    print("\n=== 每页字体下载估算（Regular + Bold + 固定分片，按页面实际 @font-face 命中）===")
    for lang in ["zh-CN"] + LANG_DIRS:
        rows = stats.get(lang)
        if not rows:
            continue
        vals = sorted(r[0] for r in rows)
        med = vals[len(vals) // 2]
        print(f"{lang:8s} 页面 {len(rows):3d}  中位 {med:6.1f} KB  最大 {vals[-1]:6.1f} KB  最小 {vals[0]:6.1f} KB")
        if lang in ("zh-CN", "zh-Hant", "ja"):
            for kb, rel, hit in sorted(rows)[:2]:
                print(f"    {kb:6.1f} KB {rel}  <- {' + '.join(hit)}")
    return 1 if missing else 0


if __name__ == "__main__":
    sys.exit(main())
