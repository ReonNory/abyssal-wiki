# -*- coding: utf-8 -*-
"""
检查 dist 里的内部链接是否都有对应文件（防止 base 前缀 / 路径拼写问题上线后才暴露）。

用法：
    C:\\Users\\NN\\miniconda3\\python.exe scripts\\check-links.py

前提：dist 是一次带 SITE_BASE 的构建产物（scripts 会从 HTML 里的前缀自动推断 base）。
只用标准库，幂等，可重跑。
"""
import io
import os
import re
import sys

sys.stdout.reconfigure(encoding="utf-8")

DIST = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "dist")

ATTR_RE = re.compile(r'(?:href|src)\s*=\s*"([^"]*)"')
SKIP_PREFIX = ("http://", "https://", "//", "mailto:", "tel:", "javascript:", "data:", "#")


def collect_bases(html_files):
    """从 HTML 里找出站内绝对路径的前缀（形如 /abyssal-wiki/）。"""
    bases = set()
    for path in html_files:
        try:
            text = io.open(path, encoding="utf-8").read()
        except Exception:
            continue
        for url in ATTR_RE.findall(text):
            if url.startswith("/") and not url.startswith("//"):
                parts = url.split("/")
                # /_astro/... 这种没有前缀的情况，parts[1] 是 _astro
                if len(parts) > 2 and parts[1] and parts[1] not in ("_astro",):
                    bases.add("/" + parts[1] + "/")
                break
        if bases:
            break
    return bases


def resolve(url, base):
    """把站内 URL 映射到 dist 下的相对路径；返回 None 表示跳过。"""
    clean = url.split("#", 1)[0].split("?", 1)[0]
    if not clean.startswith("/") or clean.startswith("//"):
        return None
    if base and clean.startswith(base):
        clean = "/" + clean[len(base):]
    rel = clean.lstrip("/")
    if rel == "":
        return "index.html"
    if rel.endswith("/"):
        return rel + "index.html"
    # 无扩展名：可能是目录链接 /en 或带斜杠的 /en/
    if "." not in os.path.basename(rel):
        return rel + "/index.html"
    return rel


def lacks_base(url, base):
    """站内绝对路径是否漏了 base 前缀（线上会 404，dev 下正常）。

    Astro 会自动给模板里的字面量 href 加前缀，但 `href={`/x/${y}`}` 这类模板字符串
    不会被加（2026-12-14 实测），所以必须单独查。
    """
    clean = url.split("#", 1)[0].split("?", 1)[0]
    if not base or not clean.startswith("/") or clean.startswith("//"):
        return False
    return not clean.startswith(base)


def main():
    if not os.path.isdir(DIST):
        print("没有 dist，先构建")
        return 1
    html_files = []
    for root, _dirs, files in os.walk(DIST):
        for f in files:
            if f.endswith(".html"):
                html_files.append(os.path.join(root, f))
    bases = collect_bases(html_files)
    base = sorted(bases)[0] if bases else ""
    print("共 %d 个 HTML，推断 base 前缀 = %r" % (len(html_files), base))

    missing = []  # (源文件, url, 期望路径)
    no_base = []  # (源文件, url)
    for path in html_files:
        try:
            text = io.open(path, encoding="utf-8").read()
        except Exception as e:
            print("读不了 %s: %s" % (path, e))
            continue
        for url in ATTR_RE.findall(text):
            if url.startswith(SKIP_PREFIX):
                continue
            if lacks_base(url, base):
                no_base.append((os.path.relpath(path, DIST), url))
                continue
            rel = resolve(url, base)
            if rel is None:
                continue
            target = os.path.join(DIST, rel.replace("/", os.sep))
            if not os.path.exists(target):
                missing.append((os.path.relpath(path, DIST), url, rel))

    if no_base:
        seen_nb = {}
        for src, url in no_base:
            seen_nb.setdefault(url, []).append(src)
        print("[!] 站内链接缺 base 前缀 %d 条（线上会 404）：" % len(seen_nb))
        for url, srcs in sorted(seen_nb.items(), key=lambda kv: -len(kv[1]))[:20]:
            print("  %-60s 出现 %d 页，例：%s" % (url, len(srcs), srcs[0]))
    else:
        print("站内链接都带 base 前缀。")

    if not missing:
        print("内部链接目标全部存在，没有死链。")
        return 1 if no_base else 0

    # 去重（同一条 URL 在很多页里出现）
    seen = {}
    for src, url, rel in missing:
        seen.setdefault((url, rel), []).append(src)
    print("死链 %d 条（去重后 %d 种）：" % (len(missing), len(seen)))
    for (url, rel), srcs in sorted(seen.items(), key=lambda kv: -len(kv[1])):
        print("  %-60s 期望 %-50s 出现 %d 页，例：%s"
              % (url, rel, len(srcs), srcs[0]))
    return 1


if __name__ == "__main__":
    sys.exit(main())
