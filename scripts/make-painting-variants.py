# -*- coding: utf-8 -*-
"""给首页四幅画（正常 / 扭曲两版）生成响应式宽度变体（2026-12-17）。

源图在 public/paintings/<name>.webp（来自 scripts/extract-paintings.py），
宽 488~1400px；首页 CSS 按视口比例显示（约 12~26vw），原图在常见 1440~2560
屏幕上大约大 2~4 倍。这里按 400w / 800w 生成两份（原图宽 <= 宽度就不生成），
页面里用 srcset + sizes 让浏览器挑。

输出：
  public/paintings/<name>-400.webp
  public/paintings/<name>-800.webp
原图保留，作为 src 兜底与 srcset 的最大档。

用法：C:\\Users\\NN\\miniconda3\\python.exe scripts\\make-painting-variants.py
（源图更新后重跑；ShelfHome.astro 的 PAINTINGS 里宽高/sizes 要跟着改。）
"""
import sys
from pathlib import Path
from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "public" / "paintings"
WIDTHS = (400, 800)
QUALITY = 80


def main():
    if not SRC.exists():
        print("缺少目录", SRC)
        return 1
    count = 0
    for p in sorted(SRC.glob("*.webp")):
        # 跳过已经生成的变体
        if p.stem.endswith(tuple(f"-{w}" for w in WIDTHS)):
            continue
        im = Image.open(p).convert("RGB")
        for w in WIDTHS:
            if im.width <= w:
                continue
            h = round(im.height * w / im.width)
            out = SRC / f"{p.stem}-{w}.webp"
            im.resize((w, h), Image.LANCZOS).save(out, "WEBP", quality=QUALITY, method=6)
            print(f"{p.name} -> {out.name} {w}x{h}  {out.stat().st_size/1024:.1f} KB")
            count += 1
    print(f"生成 {count} 个画作变体")
    return 0


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    sys.exit(main())
