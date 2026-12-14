# -*- coding: utf-8 -*-
"""把全站每页都会用到的单色剪影图标合成一张雪碧图（2026-12-15）。

原来这些图标是 11 个矿物分类 + microscope + oddities + relic + document + world
各自一个 png（每页 16~17 个 CSS 请求，共约 90 KB）。现在合成
public/icons/ui-sprite.png（6 列 × 3 行，每格 96×96），位置写进
src/data/ui-sprite.json；astro.config.mjs 生成带百分比定位的 mask CSS，
custom.css / ShelfHome 用 --sprite-pos-* 定位。

用法：python scripts/build-icon-sprite.py
可重复运行；图标集变动后重跑，位置会按同样顺序重排。
"""
import json
import sys
from pathlib import Path
from PIL import Image

sys.stdout.reconfigure(encoding="utf-8")

ROOT = Path(__file__).resolve().parent.parent
ICONS = ROOT / "public" / "icons"
OUT_PNG = ICONS / "ui-sprite.png"
OUT_JSON = ROOT / "src" / "data" / "ui-sprite.json"
CELL = 96
COLS = 6

RUNA = ICONS / "steles" / "rune-circle.png"
RUNA_OUT = ICONS / "steles" / "rune-circle.webp"


def icon_list():
    names = sorted(f"minerals/{p.stem}" for p in (ICONS / "minerals").glob("*.png"))
    names += ["microscope", "oddities", "relic", "document", "world", "awareness"]
    return names


def build_sprite():
    names = icon_list()
    rows = (len(names) + COLS - 1) // COLS
    sprite = Image.new("RGBA", (COLS * CELL, rows * CELL), (0, 0, 0, 0))
    mapping = {}
    for i, name in enumerate(names):
        src = ICONS / f"{name}.png"
        im = Image.open(src).convert("RGBA")
        im = im.resize((CELL, CELL), Image.LANCZOS)
        # 统一成纯白 + alpha：这些图只当 mask 用，颜色由 currentColor 上
        white = Image.new("RGBA", im.size, (255, 255, 255, 0))
        white.putalpha(im.getchannel("A"))
        col, row = i % COLS, i // COLS
        sprite.alpha_composite(white, (col * CELL, row * CELL))
        mapping[name] = {"col": col, "row": row}
    sprite.save(OUT_PNG, "PNG", optimize=True)
    OUT_JSON.write_text(
        json.dumps({"cols": COLS, "rows": rows, "cell": CELL, "icons": mapping},
                   ensure_ascii=False, indent=1) + "\n",
        encoding="utf-8",
    )
    print(f"ui-sprite.png {sprite.size[0]}x{sprite.size[1]}  {len(names)} 个图标  {OUT_PNG.stat().st_size/1024:.1f} KB")


def build_rune():
    if not RUNA.exists():
        return
    im = Image.open(RUNA).convert("RGBA")
    c = im.resize((384, 384), Image.LANCZOS)
    white = Image.new("RGBA", c.size, (255, 255, 255, 0))
    white.putalpha(c.getchannel("A"))
    white.save(RUNA_OUT, "WEBP", quality=85, method=6)
    print(f"rune-circle.webp 384x384  {RUNA_OUT.stat().st_size/1024:.1f} KB（原 png {RUNA.stat().st_size/1024:.1f} KB）")


if __name__ == "__main__":
    build_sprite()
    build_rune()
