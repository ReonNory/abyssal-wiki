# -*- coding: utf-8 -*-
"""快速查看某个 JSON 数据文件的结构（字段、条数、首条样例、某字段覆盖数）。"""
import json
import sys
import pathlib

path = pathlib.Path(sys.argv[1])
probe_field = sys.argv[2] if len(sys.argv) > 2 else None
d = json.loads(path.read_text(encoding='utf-8'))

lines = [f'文件: {path.name}  类型: {type(d).__name__}']
if isinstance(d, dict):
    lines.append(f'顶层 key: {list(d.keys())[:10]}')
    for k, v in d.items():
        if isinstance(v, list) and v and isinstance(v[0], dict):
            d = v
            lines.append(f'  （下钻到列表 {k}）')
            break
if isinstance(d, list):
    lines.append(f'条数: {len(d)}')
    if d and isinstance(d[0], dict):
        lines.append(f'首条字段: {list(d[0].keys())}')
        lines.append('首条内容: ' + json.dumps(d[0], ensure_ascii=False)[:400])
        if probe_field:
            n = sum(1 for x in d if isinstance(x, dict) and x.get(probe_field))
            lines.append(f'字段 {probe_field} 有值: {n}/{len(d)}')
elif isinstance(d, dict) and d:
    k = list(d.keys())[0]
    lines.append(f'首条 key: {k}')
    lines.append('首条内容: ' + json.dumps(d[k], ensure_ascii=False)[:400])

out = pathlib.Path(r'F:\wiki\.tmp\peek-data.txt')
out.write_text('\n'.join(lines), encoding='utf-8')
print('written', out)
