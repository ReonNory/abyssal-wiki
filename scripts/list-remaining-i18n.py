# -*- coding: utf-8 -*-
"""列出剩余待翻内容：委托文本、更新日志、刻面台的 forge 节。"""
import json
import pathlib

PROJ = pathlib.Path(r'F:\wiki')
DATA = PROJ / 'src' / 'data'
lines = []

# 1) 委托文本
mp = json.loads((DATA / 'merchant-pages.json').read_text(encoding='utf-8'))
n = 0
lines.append('=== 委托文本（quests）===')
for k, v in mp.items():
    qs = v.get('quests') or []
    if not qs:
        continue
    lines.append(f'-- {k}')
    for q in qs:
        n += 1
        if isinstance(q, str):
            lines.append('   ' + q)
        elif isinstance(q, dict):
            for kk, vv in q.items():
                lines.append(f'   [{kk}] {vv}')
lines.append(f'（共 {n} 条）')

# 2) 更新日志
cl = (PROJ / 'src' / 'content' / 'docs' / 'changelog.md')
lines.append('')
lines.append('=== 更新日志（changelog.md）===')
lines.append(f'字符数: {len(cl.read_text(encoding="utf-8"))}')

# 3) forge 的 en 是否缺
ft = (PROJ / 'src' / 'i18n' / 'faceting.ts').read_text(encoding='utf-8')
lines.append('')
lines.append('=== faceting.ts 的 en 是否有 forge ===')
i = ft.find("\ten: {")
j = ft.find("\t'zh-Hant': {")
en_block = ft[i:j] if i >= 0 and j > i else ''
lines.append('en 块里出现 forge: ' + ('是' if 'forge:' in en_block else '否'))

pathlib.Path(r'F:\wiki\.tmp\remaining.txt').write_text('\n'.join(lines), encoding='utf-8')
print('done')
