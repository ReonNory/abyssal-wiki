"""收集 wiki 源码与数据里实际用到的全部字符，供 fonttools 子集化。"""
from pathlib import Path

ROOT = Path(r"F:\wiki\src")
OUT = Path(r"F:\wiki\.tools\fonts\chars.txt")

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
