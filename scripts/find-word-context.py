# -*- coding: utf-8 -*-
"""在 dist 页面里找某个词，打印它前后的上下文（剥掉标签）。

用法：python scripts/find-word-context.py ja/merchants/terracotta-trader 铜执照
"""
import re
import sys
import pathlib

DIST = pathlib.Path(r'F:\wiki\dist')
TAG = re.compile(r'<[^>]+>')

rel = sys.argv[1]
word = sys.argv[2]
html = (DIST / rel / 'index.html').read_text(encoding='utf-8', errors='ignore')
m = re.search(r'<main\b[^>]*>(.*?)</main>', html, re.S)
body = m.group(1) if m else html
body = re.sub(r'<(script|style)\b.*?</\1>', ' ', body, flags=re.S)
text = TAG.sub(' ', body)
text = re.sub(r'\s+', ' ', text)

lines = []
idx = 0
n = 0
while True:
    i = text.find(word, idx)
    if i < 0 or n >= 6:
        break
    lines.append('...' + text[max(0, i - 80):i + 80] + '...')
    idx = i + 1
    n += 1
pathlib.Path(r'F:\wiki\.tmp\word-context.txt').write_text('\n\n'.join(lines) or '(没找到)', encoding='utf-8')
print('done')
