# -*- coding: utf-8 -*-
"""给 books.json 的正文段落补上来源 key（bodyKeys），与 body 一一平行。

正文是早先按截图 + 子串搜索提取的，这里反过来用已入库的段落去 locres 里精确匹配，
拿到每段的 key，方便以后同步其它语言或重取原文。

匹配前两边都要清掉 <highlight>…</> 富文本标签并折叠空白。
用法：
    python scripts/attach-book-keys.py          # 预览
    python scripts/attach-book-keys.py --write  # 写回
"""
import sys, json, csv, re, collections, pathlib

ROOT = pathlib.Path(r'F:\wiki')
D = ROOT / 'src' / 'data'
LOC = ROOT / '.tools' / 'locres'
WRITE = '--write' in sys.argv


def norm(s):
    if not s:
        return ''
    s = re.sub(r'<[^<>]*>', '', s)          # 富文本标签，闭合标签是 </>
    s = s.replace('\\r\\n', '\n').replace('\\n', '\n').replace('\r\n', '\n').replace('\r', '\n')
    s = re.sub(r'[ \t]*\n[ \t\n]*', '\n', s)
    return s.strip()


# zh -> [keys]
zh_map = collections.defaultdict(list)
with open(LOC / 'zh.csv', encoding='utf-8-sig', newline='') as f:
    r = csv.reader(f)
    next(r)
    for row in r:
        if len(row) >= 2:
            zh_map[norm(row[1])].append(row[0])

books = json.load(open(D / 'books.json', encoding='utf-8'))
stat = collections.Counter()
miss = []

for b in books:
    body = b.get('body') or []
    keys = []
    for i, para in enumerate(body):
        cand = zh_map.get(norm(para), [])
        if len(cand) == 1:
            keys.append(cand[0]); stat['唯一命中'] += 1
        elif len(cand) > 1:
            # 优先「表/行」形态（正文常见），其次普通 GUID
            pref = [k for k in cand if k.count('/') == 1]
            keys.append((pref or cand)[0]); stat['多义取一'] += 1
        else:
            keys.append(None); stat['未命中'] += 1
            miss.append((b['zh'], i, para[:40]))
    if keys:
        b['bodyKeys'] = keys

print('模式:', '写入' if WRITE else '预览（加 --write 才写文件）')
for k, v in sorted(stat.items()):
    print(f'  {k}: {v}')
total = sum(len(b.get('body') or []) for b in books)
print(f'  合计段落: {total}')

if miss:
    print(f'\n未命中 {len(miss)} 段:')
    for zh, i, txt in miss:
        print(f'  [{zh}] 第{i+1}段: {txt}…')

if WRITE:
    (D / 'books.json').write_text(
        json.dumps(books, ensure_ascii=False, indent=1) + '\n', encoding='utf-8')
    print('\n已写入 books.json')
