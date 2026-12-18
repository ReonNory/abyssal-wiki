# -*- coding: utf-8 -*-
"""为字体分片生成各分片的字符集（按 dist 构建产物里的真实文字收集）。

两套分片：

1. 固定分片（所有页面共用）
   - nav        : 「简体中文 / 繁體中文 / 日本語」+ 署名「壬夜」这 11 个汉字
   - latin      : ASCII + 拉丁扩展 + 西里尔 + 标点符号（含全角标点）
   - hangul     : 韩文页面用到的谚文（去掉「한국어」3 个字）
   - hangul-nav : 「한국어」3 个字（语言选择器）

2. 按页分片（zh-CN / zh-Hant / ja 页面 + 404）—— 2026-12-15 加
   每个页面一个字符集，子集化成 <id>-Regular.woff2 / <id>-Bold.woff2，
   放在 public/fonts/pages/。页面只需要下载自己的两个分片（外加固定分片），
   不再下载全站共用的 565 KB / 582 KB 大分片。
   - 字符来源：该页 HTML 原文里出现的汉字/假名（含属性、内联脚本）
     + dist 下所有 JS 里的 CJK 字符（搜索弹窗等 JS 动态生成的文字）
     - 减去 nav 的 11 个字（它们由 Nav 分片负责）
   - 2026-12-17 起 Bold 单独收字：collect-bold-chars.py 用 Playwright 打开每页，
     收集 computed font-weight >= 600 的文本节点汉字（再并上 JS 汉字 - nav），
     写 .tools/fonts/pages-bold/<id>.txt；本脚本读到后把 boldRange 单独写进
     page-fonts.json（没有该文件时 Bold 退回整页 range）。build-fonts.ps1 的顺序是
     gen → collect-bold-chars → gen → 子集化（Bold 用 pages-bold/<id>.txt）。
   - 页面路由 -> 字体 id / unicode-range / boldRange 写到 src/data/page-fonts.json，
     Head 组件（src/components/Head.astro）按当前页面注入对应的 @font-face。

保留 .tools/fonts/chars-han.txt（全站并集）：构建分片作为 dev / 未命中页面时的兜底。

用法：python scripts/gen-font-shards.py      # 需要先构建出 dist
"""
import json
import re
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")

ROOT = Path(__file__).resolve().parent.parent
DIST = ROOT / "dist"
OUT = ROOT / ".tools" / "fonts"
PAGES_OUT = OUT / "pages"
BOLD_OUT = OUT / "pages-bold"
MAP_OUT = ROOT / "src" / "data" / "page-fonts.json"
MANIFEST_OUT = OUT / "pages-manifest.json"
LANG_DIRS = ["en", "zh-Hant", "ja", "ko", "de", "fr", "es", "ru", "pt-BR"]
HAN_LANGS = {"zh-CN", "zh-Hant", "ja"}

# 语言选择器里的这三个名字 + 页脚署名，任何页面都会渲染
NAV_HAN = "简体中文本繁體日本語壬夜"
NAV_HANGUL = "한국어"

TAG = re.compile(r"<[^>]+>")
DROP = re.compile(r"<(script|style)\b.*?</\1>", re.S | re.I)
COMMENT = re.compile(r"<!--.*?-->", re.S)
HAN_CHAR = re.compile(r"[\u3040-\u30ff\u31f0-\u31ff\u3400-\u4dbf\u4e00-\u9fff\uf900-\ufaff]")


def visible_text(html):
    html = COMMENT.sub(" ", html)
    html = DROP.sub(" ", html)
    return TAG.sub(" ", html)


def is_han(ch):
    o = ord(ch)
    return (0x3400 <= o <= 0x4DBF) or (0x4E00 <= o <= 0x9FFF) or (0xF900 <= o <= 0xFAFF) \
        or (0x3040 <= o <= 0x30FF) or (0x31F0 <= o <= 0x31FF)


def is_hangul(ch):
    o = ord(ch)
    return (0xAC00 <= o <= 0xD7A3) or (0x1100 <= o <= 0x11FF) or (0x3130 <= o <= 0x318F)


def split_route(rel_posix):
    """dist 内相对路径 -> (lang, route, id)。

    route 必须和浏览器里的 Astro.url.pathname（去掉 base 后）一致：
      index.html                     -> '/'
      relics/index.html              -> '/relics/'
      zh-Hant/relics/index.html      -> '/zh-Hant/relics/'
      zh-Hant/index.html             -> '/zh-Hant/'
      404.html                       -> '/404.html'
    """
    parts = rel_posix.split("/")
    if parts[0] in LANG_DIRS:
        lang = parts[0]
        rest = "/".join(parts[1:])
    else:
        lang = "zh-CN"
        rest = rel_posix
    if rest == "index.html":
        sub = "/"
    elif rest.endswith("/index.html"):
        sub = "/" + rest[: -len("index.html")]
    elif rest == "404.html":
        # Astro 的 404 页面在构建时 URL 是 /404/（canonical 也是），不是 /404.html
        sub = "/404/"
    else:
        sub = "/" + rest
    route = sub if lang == "zh-CN" else f"/{lang}{sub}"
    if sub == "/":
        slug = "home"
    else:
        slug = sub.strip("/")
        slug = re.sub(r"[^A-Za-z0-9_-]+", "__", slug)
    if lang == "zh-CN":
        fid = slug
    else:
        fid = f"{lang}__{slug}"
    return lang, route, fid


def unicode_range(chars):
    """把一组字符压成尽量短的 unicode-range 值。"""
    cps = sorted({ord(c) for c in chars})
    if not cps:
        return ""
    out = []
    a = b = cps[0]
    for cp in cps[1:]:
        if cp == b + 1:
            b = cp
        else:
            out.append((a, b))
            a = b = cp
    out.append((a, b))
    parts = []
    for a, b in out:
        if a == b:
            parts.append(f"U+{a:04X}")
        else:
            parts.append(f"U+{a:04X}-{b:04X}")
    return ",".join(parts)


def main():
    if not DIST.exists():
        print("找不到 dist/，先跑一次构建（astro build）再生成字体分片。")
        return 1

    # JS 里 JS 动态生成的 CJK 文字（i18n 搜索弹窗等）——所有页面都会加载 ui-core.js
    js_han = set()
    for p in DIST.rglob("*.js"):
        js_han |= set(HAN_CHAR.findall(p.read_text(encoding="utf-8", errors="ignore")))

    # 2026-12-18：顶部搜索的「矿物直达」结果（dist 下各语言的 mineral-search.json）。
    # 这些名字是运行时 fetch 的，不在 HTML/JS 里；单独出一个固定分片，
    # 只在搜索弹窗的 .mineral-search 里使用（见 Head.astro 的 Source Han Serif CN Mineral）。
    mineral_han = set()

    def add_mineral_text(value):
        if isinstance(value, str):
            mineral_han.update(HAN_CHAR.findall(value))

    for p in DIST.rglob("mineral-search.json"):
        try:
            feed = json.loads(p.read_text(encoding="utf-8"))
        except Exception:
            continue
        add_mineral_text(feed.get("title", ""))
        for item in feed.get("items", []):
            # zh / en 只用于匹配，不在结果里显示；不收集它们的汉字，避免分片变大
            for key in ("name", "category", "color", "gradeLabel"):
                add_mineral_text(item.get(key, ""))

    groups = {}
    pages = []
    for p in DIST.rglob("*.html"):
        rel = p.relative_to(DIST)
        parts = rel.parts
        lang = parts[0] if parts and parts[0] in LANG_DIRS else "zh-CN"
        html = p.read_text(encoding="utf-8", errors="ignore")
        text = visible_text(html)
        groups.setdefault(lang, set()).update(text)

        if lang in HAN_LANGS:
            _, route, fid = split_route(rel.as_posix())
            # 页面全部汉字（含属性文字 + 内联脚本）+ JS 动态 CJK 字 - nav 字
            page_han = (set(HAN_CHAR.findall(html)) | js_han) - set(NAV_HAN)
            if page_han:
                pages.append({
                    "id": fid,
                    "route": route,
                    "lang": lang,
                    "chars": "".join(sorted(page_han)),
                    "range": unicode_range(page_han),
                })

    allchars = set().union(*groups.values())
    allchars = {c for c in allchars if c.isprintable()}

    han_pages = set().union(groups.get("zh-CN", set()), groups.get("zh-Hant", set()), groups.get("ja", set()))
    han = {c for c in han_pages if is_han(c)} - set(NAV_HAN)
    latin = {c for c in allchars if not is_han(c) and not is_hangul(c)}
    hangul = {c for c in groups.get("ko", set()) if is_hangul(c)} - set(NAV_HANGUL)
    nav_han = set(NAV_HAN)
    nav_hangul = set(NAV_HANGUL)

    shards = {
        "chars-han.txt": han,
        "chars-nav.txt": nav_han,
        "chars-latin.txt": latin,
        "chars-hangul.txt": hangul,
        "chars-hangul-nav.txt": nav_hangul,
        "chars-mineral.txt": mineral_han,
    }

    OUT.mkdir(parents=True, exist_ok=True)
    for name, chars in shards.items():
        (OUT / name).write_text("".join(sorted(chars)), encoding="utf-8")
        print(f"{name:24s} {len(chars):5d} 字")

    # 按页分片的字符集
    PAGES_OUT.mkdir(parents=True, exist_ok=True)
    # 清掉上次的页面字符集文件，避免残留
    for old in PAGES_OUT.glob("*.txt"):
        old.unlink()
    page_map = {}
    manifest = []
    seen_ids = set()
    for pg in sorted(pages, key=lambda x: x["id"]):
        if pg["id"] in seen_ids:
            print(f"警告：页面字体 id 冲突 {pg['id']}（{pg['route']}）")
        seen_ids.add(pg["id"])
        (PAGES_OUT / f"{pg['id']}.txt").write_text(pg["chars"], encoding="utf-8")
        entry = {"id": pg["id"], "range": pg["range"]}
        bold_count = None
        bold_file = BOLD_OUT / f"{pg['id']}.txt"
        if bold_file.exists():
            bold_chars = bold_file.read_text(encoding="utf-8").strip()
            # 必须是非空且是整页字符集的子集；否则退回整页 range（宁可不省，不缺字）
            if bold_chars and set(bold_chars) <= set(pg["chars"]):
                entry["boldRange"] = unicode_range(set(bold_chars))
                bold_count = len(bold_chars)
        page_map[pg["route"]] = entry
        row = {
            "id": pg["id"],
            "route": pg["route"],
            "lang": pg["lang"],
            "chars_count": len(pg["chars"]),
        }
        if bold_count is not None:
            row["bold_chars_count"] = bold_count
        manifest.append(row)
    MAP_OUT.write_text(json.dumps(page_map, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    MANIFEST_OUT.write_text(json.dumps(manifest, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    # 注：Bold 的按页字符集由 collect-bold-chars.py 写在 pages-bold/<id>.txt。
    # 本脚本第二次跑（build-fonts.ps1 里 gen → collect → gen）时，会把每页的 Bold 字符集
    # 写进 page-fonts.json 的 boldRange；Bold 字符集不存在或不是整页字符集子集时，
    # Head.astro 退回和 Regular 相同的整页 range（只是不省体积，不会缺字）。
    print(f"\n按页分片：{len(pages)} 页 -> {PAGES_OUT}")
    print(f"页面路由映射 -> {MAP_OUT}")
    if pages:
        counts = sorted(p["chars_count"] if "chars_count" in p else len(p["chars"]) for p in pages)
        print(f"每页汉字数 min {counts[0]} 中位 {counts[len(counts)//2]} max {counts[-1]}")

    # 覆盖检查：全站字符是否都能归到某个分片里
    covered = han | latin | hangul | nav_han | nav_hangul
    missing = allchars - covered
    if missing:
        print("警告：以下字符没有归入任何分片：" + "".join(sorted(missing)))
    else:
        print("全站可见字符已全部分片。")
    print(f"页面语言分组：{', '.join(sorted(groups))}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
