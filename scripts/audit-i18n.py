# -*- coding: utf-8 -*-
"""盘点 src/i18n/*.ts 里各语言的顶层字段，找出相对 zh-CN 缺失的部分。

i18n 文件的结构约定：
    语言块用 1 个 tab 缩进 `\t'zh-CN': {`，块内字段用 2 个 tab `\t\tkey: ...`，
    嵌套对象里的字段是 3 个 tab，所以按 `^\t\t(\\w+):` 取到的就是顶层字段。

用法：
    python scripts/audit-i18n.py            # 全部文件
    python scripts/audit-i18n.py faceting   # 只看某一个
"""
import re
import sys
import pathlib

I18N = pathlib.Path(r'F:\wiki\src\i18n')
LANGS = ['en', 'zh-Hant', 'ja', 'ko', 'de', 'fr', 'es', 'ru', 'pt-BR']


def lang_blocks(src: str):
    """返回 {lang: (start, end)}，end 是该语言块的结束位置（不含）。"""
    out = {}
    for m in re.finditer(r"^\t'?([A-Za-z-]+)'?:\s*\{", src, re.M):
        lang = m.group(1)
        i = m.end() - 1  # 指向 '{'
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
                # 跳过字符串，避免里面的花括号干扰
                j += 1
                while j < len(src) and src[j] != "'":
                    if src[j] == '\\':
                        j += 1
                    j += 1
            j += 1
        out[lang] = (i, j)
    return out


def main() -> None:
    only = sys.argv[1] if len(sys.argv) > 1 else None
    for f in sorted(I18N.glob('*.ts')):
        if only and only not in f.stem:
            continue
        src = f.read_text(encoding='utf-8')
        blocks = lang_blocks(src)
        if 'zh-CN' not in blocks:
            continue
        def keys_of(lang):
            if lang not in blocks:
                return set()
            a, b = blocks[lang]
            return set(re.findall(r'^\t\t(\w+):', src[a:b], re.M))
        base = keys_of('zh-CN')
        print(f'=== {f.name}  (zh-CN 有 {len(base)} 个顶层字段)')
        for lang in LANGS:
            if lang not in blocks:
                print(f'    {lang:8s} 整块缺失')
                continue
            got = keys_of(lang)
            missing = base - got
            if missing:
                print(f'    {lang:8s} 缺 {len(missing):2d} 个: {", ".join(sorted(missing))}')
        print()


if __name__ == '__main__':
    main()
