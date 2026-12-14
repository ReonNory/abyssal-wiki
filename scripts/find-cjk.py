# -*- coding: utf-8 -*-
"""列出某个 dist 页面 main 区域里含汉字的文本片段（带上下一小段上下文）。

用法：python scripts/find-cjk.py en/merchants/tea-merchant
"""
import re
import sys
import pathlib

DIST = pathlib.Path(r'F:\wiki\dist')
CJK = re.compile(r'[\u4e00-\u9fff]')
TAG = re.compile(r'<[^>]+>')

rel = sys.argv[1]
p = DIST / rel / 'index.html'
html = p.read_text(encoding='utf-8', errors='ignore')
m = re.search(r'<main\b[^>]*>(.*?)</main>', html, re.S)
body = m.group(1) if m else html
# 先剥掉 script/style，再剥标签，剩下的才是可见文本
body = re.sub(r'<(script|style)\b.*?</\1>', ' ', body, flags=re.S)
plain = TAG.sub('\n', body)
texts = []
for line in plain.split('\n'):
    t = line.strip()
    if t and CJK.search(t):
        texts.append(t)

lines = [f'{rel}: {len(texts)} 个含汉字的文本片段']
for t in texts[:40]:
    lines.append('  ' + t[:80])
pathlib.Path(r'F:\wiki\.tmp\find-cjk.txt').write_text('\n'.join(lines), encoding='utf-8')
print('written')
