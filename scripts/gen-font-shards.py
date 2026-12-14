# -*- coding: utf-8 -*-
"""为字体分片生成各分片的字符集（按 dist 构建产物里的真实可见文字收集）。

为什么分片：
  - 所有语言页面现在共用一份简体中文字体（约 700 KB），拉丁语系页面根本用不上；
  - 韩文页面缺谚文字形，一直回退系统字体；
  - 每页真正需要的汉字只有语言名 + 署名共 11 个。

分片方案（与 astro.config.mjs 的 unicode-range 对应）：
  - han    : 中文 / 繁体 / 日文页面用到的汉字 + 假名（去掉导航那 11 个汉字）
  - nav    : 「简体中文 / 繁體中文 / 日本語」+ 署名「壬夜」这 11 个汉字，所有页面都要
  - latin  : ASCII + 拉丁扩展 + 西里尔 + 标点符号（含全角标点），所有页面都要
  - hangul : 韩文页面用到的谚文（去掉「한국어」3 个字）
  - hangul-nav : 「한국어」3 个字，所有页面都要（语言选择器）

用法：python scripts/gen-font-shards.py      # 需要先构建出 dist
"""
import re
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")

ROOT = Path(__file__).resolve().parent.parent
DIST = ROOT / "dist"
OUT = ROOT / ".tools" / "fonts"
LANG_DIRS = ["en", "zh-Hant", "ja", "ko", "de", "fr", "es", "ru", "pt-BR"]

# 语言选择器里的这三个名字 + 页脚署名，任何页面都会渲染
NAV_HAN = "简体中文本繁體日本語壬夜"
NAV_HANGUL = "한국어"

TAG = re.compile(r"<[^>]+>")
DROP = re.compile(r"<(script|style)\b.*?</\1>", re.S | re.I)
COMMENT = re.compile(r"<!--.*?-->", re.S)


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


def main():
    if not DIST.exists():
        print("找不到 dist/，先跑一次构建（astro build）再生成字体分片。")
        return 1

    groups = {}
    for p in DIST.rglob("*.html"):
        rel = p.relative_to(DIST)
        lang = rel.parts[0] if rel.parts and rel.parts[0] in LANG_DIRS else "zh-CN"
        groups.setdefault(lang, set()).update(visible_text(p.read_text(encoding="utf-8", errors="ignore")))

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
    }

    OUT.mkdir(parents=True, exist_ok=True)
    for name, chars in shards.items():
        (OUT / name).write_text("".join(sorted(chars)), encoding="utf-8")
        print(f"{name:24s} {len(chars):5d} 字")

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
