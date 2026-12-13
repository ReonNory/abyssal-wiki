# -*- coding: utf-8 -*-
"""对所有语言跑一遍 CJK 残留统计，输出一张汇总表（按语言 + 按页面）。

用法：python scripts/audit-all-langs.py
输出：_audit_all.txt（并打印摘要）
"""
import re
import pathlib
from collections import defaultdict

DIST = pathlib.Path(r'F:\wiki\dist')
CJK = re.compile(r'[\u4e00-\u9fff]')
TAG = re.compile(r'<[^>]+>')
LANGS = ['en', 'zh-Hant', 'ja', 'ko', 'de', 'fr', 'es', 'ru', 'pt-BR']


def page_cjk(html: str) -> int:
    m = re.search(r'<main\b[^>]*>(.*?)</main>', html, re.S)
    body = m.group(1) if m else html
    body = re.sub(r'<(script|style)\b.*?</\1>', ' ', body, flags=re.S)
    return len(CJK.findall(TAG.sub(' ', body)))


lines = []
summary = {}
for lang in LANGS:
    root = DIST / lang
    if not root.exists():
        continue
    per_page = {}
    for p in sorted(root.rglob('index.html')):
        rel = str(p.relative_to(root)).replace('\\', '/').replace('/index.html', '') or '/'
        n = page_cjk(p.read_text(encoding='utf-8', errors='ignore'))
        if n:
            per_page[rel] = n
    total = sum(per_page.values())
    summary[lang] = total
    lines.append(f'== {lang}: {total} 字 / {len(per_page)} 页有残留')
    for rel, n in sorted(per_page.items(), key=lambda kv: -kv[1])[:12]:
        lines.append(f'   {n:6d}  {rel}')
    lines.append('')

lines.insert(0, '语言总计（汉字数，越小越接近完成）:')
for lang, n in sorted(summary.items(), key=lambda kv: kv[1]):
    lines.append(f'  {lang:8s} {n:6d}')
lines.insert(len(summary) + 1, '')

pathlib.Path(r'F:\wiki\_audit_all.txt').write_text('\n'.join(lines), encoding='utf-8')
print('done')
