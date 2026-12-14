# -*- coding: utf-8 -*-
r"""把用户截的 NPC 柜台画面做成货源卡片图。

源目录：C:\Users\NN\Desktop\新建文件夹 (2)（用户 2026-12-14 / 12-15 截的游戏内 NPC 对话/柜台画面）
输出：
  - public/merchants/<slug>.webp（12:5 裁切、800×333、q82）
  - src/data/merchant-portraits.json（货源卡片中文名 -> 图片路径）

用法：C:\Users\NN\miniconda3\python.exe scripts\extract-merchant-portraits.py
新增截图时：把图片放进源目录，在 MAP 里加「文件名（不含 .png） -> 卡片中文名」，重跑即可。
"""
import json
import sys
from pathlib import Path

from PIL import Image

sys.stdout.reconfigure(encoding="utf-8")
SRC = Path(r"C:\Users\NN\Desktop\新建文件夹 (2)")
ROOT = Path(__file__).resolve().parent.parent
OUT_DIR = ROOT / "public" / "merchants"

# 截图文件名（不含 .png） -> merchants.json 里的卡片中文名
MAP = {
    "梅森1": "梅森，工具商",
    "奥利弗": "奥利弗，遗物收购人",
    "异象研究者": "异象研究者",
    "收藏家": "收藏家",
    "放贷人": "卖书的放贷人",
    "水晶商人": "水晶商人",
    "珠宝协会外勤员": "珠宝协会外勤员",
    "矿工代表": "矿工代表",
    "矿石收购商": "矿石收购商",
    "茶商": "“茶商”卡玛拉·萨赫尼",
    "颜料师": "大图书馆颜料师",
    # 2026-12-15 第二批（用户放进同一目录）
    "夫人": "缎白夫人",
    "玉石商人": "玉石商人",
    "抱匣人": "抱匣人",
    "内贼": "内贼",
    "神秘商人": "神秘商人",
}
RATIO = 12 / 5


def main():
    pages = json.loads((ROOT / "src" / "data" / "merchant-pages.json").read_text(encoding="utf-8"))
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    portraits = {}
    for src_name, zh in MAP.items():
        src = SRC / f"{src_name}.png"
        if not src.exists():
            print("跳过（没找到截图）：", src)
            continue
        if zh not in pages:
            print("跳过（merchant-pages.json 里找不到）：", zh)
            continue
        slug = pages[zh]["slug"]
        im = Image.open(src).convert("RGB")
        w, h = im.size
        if w / h > RATIO:
            nw = int(round(h * RATIO))
            left = (w - nw) // 2
            im = im.crop((left, 0, left + nw, h))
        else:
            nh = int(round(w / RATIO))
            top = (h - nh) // 2
            im = im.crop((0, top, w, top + nh))
        im = im.resize((800, 333), Image.LANCZOS)
        out = OUT_DIR / f"{slug}.webp"
        im.save(out, "WEBP", quality=82)
        portraits[zh] = f"merchants/{slug}.webp"
        print(f"{src_name} -> {zh} -> {slug}.webp  {out.stat().st_size // 1024} KB")
    out_json = ROOT / "src" / "data" / "merchant-portraits.json"
    out_json.write_text(json.dumps(portraits, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print(f"共 {len(portraits)} 张 -> {out_json}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
