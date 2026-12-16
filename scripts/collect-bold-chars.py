# -*- coding: utf-8 -*-
"""给按页字体（zh-CN / zh-Hant / ja）的 Bold 分片收集“实际以粗体显示”的汉字。

2026-12-17 加：以前每页的 Bold 和 Regular 用同一份字符集（子集大小几乎一样）。
实际上粗体字比页面全部汉字少很多（例如 /minerals/ 页 999 字里粗体只用 400 字上下），
所以单独收集粗体字符集，子集化时 Bold 用这份。

流程（由 scripts/build-fonts.ps1 依次调用）：
  1. python scripts/gen-font-shards.py       # 生成 pages/ 字符集 + pages-manifest.json
  2. python scripts/collect-bold-chars.py    # 本脚本：扫每页 DOM，写 pages-bold/<id>.txt
  3. python scripts/gen-font-shards.py       # 再跑一次，把 boldRange 写进 page-fonts.json
  4. build-font-pages.py 对 Bold 优先读 pages-bold/<id>.txt

判定：元素的 computed font-weight >= 600 即算粗体（站内只用了 400 / 600 / 700）。
每页的粗体字符 = DOM 里粗体文本节点的汉字 ∪ 所有 dist JS 里的汉字（动态文案）
  - nav 的 11 个字（由 Nav 固定分片负责）。
需要 Playwright + 本机 Chrome；脚本会自己起一个本地静态服务器（随机端口，Threading）。
"""
import functools
import http.server
import json
import re
import sys
import threading
import time
from pathlib import Path
from playwright.sync_api import sync_playwright

sys.stdout.reconfigure(encoding="utf-8")

ROOT = Path(__file__).resolve().parent.parent
DIST = ROOT / "dist"
FONT_DIR = ROOT / ".tools" / "fonts"
MANIFEST = FONT_DIR / "pages-manifest.json"
OUT = FONT_DIR / "pages-bold"
BASE = "/abyssal-wiki"
NAV_HAN = set("简体中文本繁體日本語壬夜")  # 与 gen-font-shards.py 的 NAV_HAN 一致
HAN_CHAR = re.compile(r"[\u3040-\u30ff\u31f0-\u31ff\u3400-\u4dbf\u4e00-\u9fff\uf900-\ufaff]")

JS_BOLD_CHARS = """() => {
  const han = /[\\u3040-\\u30ff\\u31f0-\\u31ff\\u3400-\\u4dbf\\u4e00-\\u9fff\\uf900-\\ufaff]/;
  const set = new Set();
  const w = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT);
  let n;
  while ((n = w.nextNode())) {
    const t = n.textContent || '';
    if (!han.test(t)) continue;
    const el = n.parentElement;
    if (!el) continue;
    const weight = parseInt(getComputedStyle(el).fontWeight, 10) || 400;
    if (weight < 600) continue;
    for (const ch of t) if (han.test(ch)) set.add(ch);
  }
  return [...set].join('');
}"""


class Handler(http.server.SimpleHTTPRequestHandler):
    def translate_path(self, path):
        if path.startswith(BASE + "/"):
            path = path[len(BASE):]
        elif path == BASE:
            path = "/"
        return super().translate_path(path)

    def log_message(self, *a):
        pass


def js_han_chars():
    chars = set()
    for p in DIST.rglob("*.js"):
        chars |= set(HAN_CHAR.findall(p.read_text(encoding="utf-8", errors="ignore")))
    return chars


def main():
    if not MANIFEST.exists():
        print("缺少", MANIFEST, "（先跑 scripts/gen-font-shards.py）")
        return 1
    manifest = json.loads(MANIFEST.read_text(encoding="utf-8"))
    # 只处理 Han 语言（manifest 里本来就是这些）
    js_han = js_han_chars()
    OUT.mkdir(parents=True, exist_ok=True)
    for old in OUT.glob("*.txt"):
        old.unlink()

    handler = functools.partial(Handler, directory=str(DIST))
    httpd = http.server.ThreadingHTTPServer(("127.0.0.1", 0), handler)
    port = httpd.server_address[1]
    threading.Thread(target=httpd.serve_forever, daemon=True).start()

    t0 = time.time()
    failed = []
    with sync_playwright() as p:
        browser = p.chromium.launch(channel="chrome", headless=True)
        ctx = browser.new_context(viewport={"width": 1440, "height": 900})
        page = ctx.new_page()
        for i, item in enumerate(manifest):
            route = item["route"]
            fid = item["id"]
            # 404 在 dist 里是 404.html；其余路由是 <route>/index.html
            url = f"http://127.0.0.1:{port}{BASE}" + ("/404.html" if route == "/404/" else route)
            try:
                page.goto(url, wait_until="load", timeout=60000)
                page.wait_for_timeout(100)  # 等页面脚本初始化（计算器结果等）
                dom_bold = set(page.evaluate(JS_BOLD_CHARS))
            except Exception as e:
                failed.append((route, str(e)[:120]))
                continue
            chars = (dom_bold | js_han) - NAV_HAN
            (OUT / f"{fid}.txt").write_text("".join(sorted(chars)), encoding="utf-8")
            if (i + 1) % 20 == 0:
                print(f"  {i+1}/{len(manifest)}  {time.time()-t0:.0f}s")
        ctx.close()
        browser.close()
    httpd.shutdown()
    httpd.server_close()

    print(f"完成：{len(manifest)-len(failed)}/{len(manifest)} 页，用时 {time.time()-t0:.0f}s")
    if failed:
        print(f"失败 {len(failed)} 页（这些页的 Bold 会退回整页字符集）：")
        for r, e in failed[:10]:
            print("  ", r, e)
    return 0 if not failed else 0


if __name__ == "__main__":
    sys.exit(main())
