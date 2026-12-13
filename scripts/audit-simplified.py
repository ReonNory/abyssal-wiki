# -*- coding: utf-8 -*-
"""扫描某个语言目录，找「简体中文专用字」——用来判断日文/韩文页面有没有漏翻的中文。

注意：不能直接用「含汉字」判断，日语和韩语里的汉字是正常内容。
这里用一张「日语/韩语肯定不这么写」的简体字表，误报率低。

用法：python scripts/audit-simplified.py ja
"""
import re
import sys
import pathlib

DIST = pathlib.Path(r'F:\wiki\dist')
TAG = re.compile(r'<[^>]+>')

# 简体专用（日语用新字体或完全不同写法）
SIMP = set(
    '矿遗锯钮删锁钩锋锐铲钻锤锻鉴镜钟钉铝铜钢铁钱银针页项须顺飞别个说为这么时东车门马鸟龙发关单业从儿们养两几办动务历压厂彻书买乱争亚产亲亿仅仓仪价众优伞伟传伤伦伪纯笔写读认识语谁让请谈议论证试诗诚误调设访诉词译标记录类钻'
)


def main() -> None:
    lang = sys.argv[1] if len(sys.argv) > 1 else 'ja'
    root = DIST / lang
    rows = []
    for p in sorted(root.rglob('index.html')):
        html = p.read_text(encoding='utf-8', errors='ignore')
        m = re.search(r'<main\b[^>]*>(.*?)</main>', html, re.S)
        body = m.group(1) if m else html
        body = re.sub(r'<(script|style)\b.*?</\1>', ' ', body, flags=re.S)
        text = TAG.sub(' ', body)
        hits = sorted({c for c in text if c in SIMP})
        if hits:
            rel = str(p.relative_to(root)).replace('\\', '/').replace('/index.html', '') or '/'
            rows.append((len(hits), rel, ''.join(hits)))

    rows.sort(reverse=True)
    lines = [f'dist/{lang}: {len(rows)} 个页面含简体字']
    for n, rel, chars in rows[:25]:
        lines.append(f'  {n:3d}  {rel:40s} {chars}')
    pathlib.Path(r'F:\wiki\_audit_simplified.txt').write_text('\n'.join(lines), encoding='utf-8')
    print('done')


if __name__ == '__main__':
    main()
