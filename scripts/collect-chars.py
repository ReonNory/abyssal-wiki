"""收集 wiki 源码与数据里实际用到的全部字符，供 fonttools 子集化。"""
from pathlib import Path

PROJ = Path(r"F:\wiki")
ROOT = PROJ / "src"
OUT = PROJ / ".tools" / "fonts" / "chars.txt"

chars = set()
count = 0
# 这些文件只是数据存档，不会出现在页面渲染结果里，不参与子集化
SKIP = {"localization.json", "terms-i18n.json"}
for p in ROOT.rglob("*"):
    if p.name in SKIP:
        continue
    if p.is_file() and p.suffix.lower() in (".astro", ".md", ".mdx", ".ts", ".js", ".json", ".css", ".yml", ".yaml"):
        try:
            text = p.read_text(encoding="utf-8")
        except Exception:
            continue
        count += 1
        chars.update(text)

# astro.config.mjs 里的语言名（한국어、日本語…）也会渲染到界面上，但不在 src 下
cfg = PROJ / "astro.config.mjs"
if cfg.exists():
    chars.update(cfg.read_text(encoding="utf-8"))
    count += 1

# Starlight 自带的界面文案（菜单、搜索、尝试、上一页…）不在我们源码里，单独收
for name in ("zh-CN", "zh-TW"):
    t = PROJ / "node_modules" / "@astrojs" / "starlight" / "dist" / "translations" / f"{name}.js"
    if t.exists():
        chars.update(t.read_text(encoding="utf-8"))
        count += 1

# 基础 ASCII
chars.update(chr(c) for c in range(0x20, 0x7F))
# 常用标点与符号
chars.update("　、。，．；：？！“”‘’（）【】《》〈〉—…·「」『』～￥％＋－×÷＝※◆■□●○▲▼←→↑↓│─┼├└┌┐┘┬┴★☆✓✗")
chars.update("①②③④⑤⑥⑦⑧⑨⑩")

# 只保留可打印字符
chars = {c for c in chars if c.isprintable() or c == "\u00a0"}
text = "".join(sorted(chars))
OUT.write_text(text, encoding="utf-8")

# 统计
cjk = sum(1 for c in chars if "\u4e00" <= c <= "\u9fff")
print(f"扫描文件 {count} 个")
print(f"字符总数 {len(chars)}（其中汉字 {cjk}）")
print(f"输出 {OUT} ({OUT.stat().st_size} 字节)")
