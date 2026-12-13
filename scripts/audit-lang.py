# -*- coding: utf-8 -*-
"""扫描 dist 里某个语言目录，统计每页残留的 CJK 字符数，找出没翻译干净的地方。

用法：
    python scripts/audit-lang.py en          # 扫 dist/en
    python scripts/audit-lang.py en --top 20 # 只看最严重的 20 页

只统计 <main> 区域里的可见文本（去掉 nav 侧边栏，因为它跨页重复会淹没结果）。
"""
import re
import sys
import pathlib

DIST = pathlib.Path(r'F:\wiki\dist')
CJK = re.compile(r'[\u3400-\u4dbf\u4e00-\u9fff]')
TAG = re.compile(r'<[^>]+>')


def main() -> None:
    lang = sys.argv[1] if len(sys.argv) > 1 else 'en'
    top = 30
    if '--top' in sys.argv:
        top = int(sys.argv[sys.argv.index('--top') + 1])

    root = DIST / lang
    if not root.exists():
        print(f'{root} 不存在')
        return

    rows = []
    for p in sorted(root.rglob('index.html')):
        html = p.read_text(encoding='utf-8', errors='ignore')
        # 只取 main 区域
        m = re.search(r'<main\b[^>]*>(.*?)</main>', html, re.S)
        body = m.group(1) if m else html
        text = TAG.sub(' ', body)
        hits = CJK.findall(text)
        if hits:
            rows.append((len(hits), str(p.relative_to(root)), ''.join(sorted(set(hits)))[:40]))

    rows.sort(reverse=True)
    total = sum(r[0] for r in rows)
    print(f'dist/{lang}: {len(rows)} 个页面含汉字，共 {total} 个字')
    for n, rel, chars in rows[:top]:
        print(f'  {n:5d}  {rel:45s} 出现过: {chars}')


if __name__ == '__main__':
    main()
