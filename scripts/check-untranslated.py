# -*- coding: utf-8 -*-
"""检查某语言的 i18n 值是否和中文一模一样（即没翻译）。

用法：python scripts/check-untranslated.py ja
输出 _untranslated.txt：逐文件列出「值与中文相同」的字段。
"""
import json
import re
import sys
import pathlib

I18N = pathlib.Path(r'F:\wiki\src\i18n')
target = sys.argv[1] if len(sys.argv) > 1 else 'ja'


def lang_block(src: str, lang: str):
    m = re.search(r"^\t'?" + re.escape(lang) + r"'?:\s*\{", src, re.M)
    if not m:
        return None
    i = m.end() - 1
    depth = 0
    j = i
    while j < len(src):
        c = src[j]
        if c == '{':
            depth += 1
        elif c == '}':
            depth -= 1
            if depth == 0:
                break
        elif c == "'":
            j += 1
            while j < len(src) and src[j] != "'":
                if src[j] == '\\':
                    j += 1
                j += 1
        j += 1
    return src[i:j + 1]


def skeleton(block: str) -> dict:
    """把块里的字符串值按 key 路径拍平，用来比较。"""
    out = {}
    # 抓 key: 'value' 与数组里的 'value'（用序号当 key）
    for m in re.finditer(r"(\w+):\s*'([^']*)'", block):
        out.setdefault(m.group(1), []).append(m.group(2).strip())
    return out


lines = []
for f in sorted(I18N.glob('*.ts')):
    src = f.read_text(encoding='utf-8')
    zh = lang_block(src, 'zh-CN')
    tg = lang_block(src, target)
    if zh is None:
        continue
    if tg is None:
        lines.append(f'== {f.name}: 整块缺失')
        continue
    a = skeleton(zh)
    b = skeleton(tg)
    same = []
    missing = []
    for k, vals in a.items():
        if k not in b:
            missing.append(k)
            continue
        bv = b[k]
        # 逐个比：长度相同且完全一致才算未翻（中文和日语字符不同，很容易分辨）
        for i, v in enumerate(vals):
            if i < len(bv) and bv[i] == v:
                same.append(f'{k}[{i}]' if len(vals) > 1 else k)
    if same or missing:
        lines.append(f'== {f.name}')
        if missing:
            lines.append(f'   缺字段: {", ".join(missing)}')
        if same:
            lines.append(f'   值与中文相同({len(same)}): {", ".join(same[:20])}')

pathlib.Path(r'F:\wiki\_untranslated.txt').write_text('\n'.join(lines) or '全部已翻译', encoding='utf-8')
print('done')
