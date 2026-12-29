# -*- coding: utf-8 -*-
"""把全站每页都会用到的单色剪影图标合成雪碧图 + 若干小图转 webp（2026-12-15 建，2026-12-17 扩充）。

主雪碧图 public/icons/ui-sprite.webp（7 列 × 3 行，每格 96×96），位置写进
src/data/ui-sprite.json；astro.config.mjs 生成带百分比定位的 mask CSS，
custom.css / ShelfHome 用 --sprite-pos-* 定位。

2026-12-17：
  - 把 license、abacus 也并进主雪碧图（原来各是一个 PNG 请求，abacus 每页都要），
    输出改成无损 webp（原 17 图标 PNG 68.7 KB → 19 图标 webp 约 48 KB）。
  - 工具页 14 个工具图标合成 public/tools/tools-sprite.webp（4×4 格 ×160px），
    位置写 src/data/tools-sprite.json（原来 14 个 PNG 约 95 KB → 约 56 KB）。
  - 箭头 / 页面标题图标 / 首页装饰 / 灯 / 塔罗牌 / 书脊等单张小图转 webp（原 png/jpg 留作源）。

用法：C:\\Users\\NN\\miniconda3\\python.exe scripts/build-icon-sprite.py
可重复运行；图标集变动后重跑，位置会按同样顺序重排。
"""
import json
import sys
from pathlib import Path
from PIL import Image

sys.stdout.reconfigure(encoding="utf-8")

ROOT = Path(__file__).resolve().parent.parent
PUBLIC = ROOT / "public"
ICONS = PUBLIC / "icons"
OUT_WEBP = ICONS / "ui-sprite.webp"
OUT_JSON = ROOT / "src" / "data" / "ui-sprite.json"
CELL = 96
COLS = 7

RUNA = ICONS / "steles" / "rune-circle.png"
RUNA_OUT = ICONS / "steles" / "rune-circle.webp"

# (源，输出，压缩方式)；lossless 用于单色剪影（mask 图），lossy 用于照片式图片
SINGLE_WEBP = [
    ("icons/arrow-left.png", "icons/arrow-left.webp", "lossless"),
    ("icons/arrow-right.png", "icons/arrow-right.webp", "lossless"),
    ("icons/facet-table.png", "icons/facet-table.webp", "lossless"),
    ("icons/jewelry.png", "icons/jewelry.webp", "lossless"),
    ("icons/storage.png", "icons/storage.webp", "lossless"),
    ("icons/steles/radiant.png", "icons/steles/radiant.webp", "lossless"),
    ("icons/steles/unity.png", "icons/steles/unity.webp", "lossless"),
    ("icons/steles/catalyst.png", "icons/steles/catalyst.webp", "lossless"),
    ("icons/title-deco-left.png", "icons/title-deco-left.webp", "lossless"),
    ("icons/title-deco-right.png", "icons/title-deco-right.webp", "lossless"),
    ("currency/millennial-note.png", "currency/millennial-note.webp", "lossless"),
    ("bg/lamp.png", "bg/lamp.webp", "lossy"),
    ("icons/qq.png", "icons/qq.webp", "lossless"),
    ("icons/discord.png", "icons/discord.webp", "lossless"),
]


def icon_list():
    names = sorted(f"minerals/{p.stem}" for p in (ICONS / "minerals").glob("*.png"))
    names += ["microscope", "oddities", "relic", "document", "world", "awareness", "license", "abacus", "calendar"]
    return names


def build_sprite():
    names = icon_list()
    rows = (len(names) + COLS - 1) // COLS
    sprite = Image.new("RGBA", (COLS * CELL, rows * CELL), (0, 0, 0, 0))
    mapping = {}
    for i, name in enumerate(names):
        src = ICONS / f"{name}.png"
        im = Image.open(src).convert("RGBA")
        # 方形图标 thumbnail = 等比缩放；以后放进非方形时也不会变形（居中留透明边）
        im.thumbnail((CELL, CELL), Image.LANCZOS)
        # 统一成纯白 + alpha：这些图只当 mask 用，颜色由 currentColor 上
        white = Image.new("RGBA", im.size, (255, 255, 255, 0))
        white.putalpha(im.getchannel("A"))
        col, row = i % COLS, i // COLS
        sprite.alpha_composite(white, (col * CELL + (CELL - im.width) // 2, row * CELL + (CELL - im.height) // 2))
        mapping[name] = {"col": col, "row": row}
    sprite.save(OUT_WEBP, "WEBP", lossless=True, method=6)
    OUT_JSON.write_text(
        json.dumps({"cols": COLS, "rows": rows, "cell": CELL, "icons": mapping},
                   ensure_ascii=False, indent=1) + "\n",
        encoding="utf-8",
    )
    print(f"ui-sprite.webp {sprite.size[0]}x{sprite.size[1]}  {len(names)} 个图标  {OUT_WEBP.stat().st_size/1024:.1f} KB")


def build_single_webp():
    for src_rel, out_rel, mode in SINGLE_WEBP:
        src = PUBLIC / src_rel
        out = PUBLIC / out_rel
        if not src.exists():
            print(f"  跳过（没有源）{src_rel}")
            continue
        im = Image.open(src)
        if mode == "lossless":
            im.save(out, "WEBP", lossless=True, method=6)
        else:
            im.save(out, "WEBP", quality=90, method=6)
        print(f"  {out_rel:38s} {src.stat().st_size/1024:6.1f} -> {out.stat().st_size/1024:5.1f} KB")


def build_photo_webp():
    # 塔罗牌：页面显示 220×440，留 2x（440×880），原图 500×1000
    for slug in ("plumbum", "argentum", "aurum"):
        src = PUBLIC / "tarots" / f"{slug}.jpg"
        out = PUBLIC / "tarots" / f"{slug}.webp"
        if not src.exists():
            continue
        im = Image.open(src).convert("RGB").resize((440, 880), Image.LANCZOS)
        im.save(out, "WEBP", quality=82, method=6)
        print(f"  tarots/{slug}.webp 440x880  {src.stat().st_size/1024:.1f} -> {out.stat().st_size/1024:.1f} KB")
    # 首页书脊 + 书架木板
    for slug in ("spine-a", "spine-b", "spine-c", "spine-d", "spine-e", "spine-f", "shelf-wood"):
        src = PUBLIC / "books" / f"{slug}.jpg"
        out = PUBLIC / "books" / f"{slug}.webp"
        if not src.exists():
            continue
        im = Image.open(src).convert("RGB")
        im.save(out, "WEBP", quality=82, method=6)
        print(f"  books/{slug}.webp  {src.stat().st_size/1024:.1f} -> {out.stat().st_size/1024:.1f} KB")


def build_rune():
    if not RUNA.exists():
        return
    im = Image.open(RUNA).convert("RGBA")
    c = im.resize((384, 384), Image.LANCZOS)
    white = Image.new("RGBA", c.size, (255, 255, 255, 0))
    white.putalpha(c.getchannel("A"))
    white.save(RUNA_OUT, "WEBP", quality=85, method=6)
    print(f"rune-circle.webp 384x384  {RUNA_OUT.stat().st_size/1024:.1f} KB（原 png {RUNA.stat().st_size/1024:.1f} KB）")


TOOLS_DIR = PUBLIC / "tools"
OUT_TOOLS = TOOLS_DIR / "tools-sprite.webp"
OUT_TOOLS_JSON = ROOT / "src" / "data" / "tools-sprite.json"
TOOLS_CELL = 160
TOOLS_COLS = 4


def build_tools_sprite():
    """工具页「可升级工具」的图标雪碧图（2026-12-17）。
    key = 图标文件名（不含 .png），ToolsPage 用 tools-sprite.json 定位。"""
    rows_data = json.loads((ROOT / "src" / "data" / "tools-upgradeable.json").read_text(encoding="utf-8"))
    keys = sorted({Path(it["icon"]).stem for it in rows_data})
    rows = (len(keys) + TOOLS_COLS - 1) // TOOLS_COLS
    sprite = Image.new("RGBA", (TOOLS_COLS * TOOLS_CELL, rows * TOOLS_CELL), (0, 0, 0, 0))
    mapping = {}
    for i, key in enumerate(keys):
        src = TOOLS_DIR / f"{key}.png"
        if not src.exists():
            raise SystemExit(f"缺少工具图标源：{src}")
        im = Image.open(src).convert("RGBA")
        im.thumbnail((TOOLS_CELL, TOOLS_CELL), Image.LANCZOS)
        col, row = i % TOOLS_COLS, i // TOOLS_COLS
        sprite.alpha_composite(im, (col * TOOLS_CELL + (TOOLS_CELL - im.width) // 2, row * TOOLS_CELL + (TOOLS_CELL - im.height) // 2))
        mapping[key] = {"col": col, "row": row}
    sprite.save(OUT_TOOLS, "WEBP", lossless=True, method=6)
    OUT_TOOLS_JSON.write_text(
        json.dumps({"cols": TOOLS_COLS, "rows": rows, "cell": TOOLS_CELL, "icons": mapping},
                   ensure_ascii=False, indent=1) + "\n",
        encoding="utf-8",
    )
    print(f"tools-sprite.webp {sprite.size[0]}x{sprite.size[1]}  {len(keys)} 个图标  {OUT_TOOLS.stat().st_size/1024:.1f} KB")


if __name__ == "__main__":
    build_sprite()
    build_single_webp()
    build_photo_webp()
    build_rune()
    build_tools_sprite()
