# -*- coding: utf-8 -*-
"""给各数据文件的条目补上「游戏原文标识」：locName / locDesc（locres key）。

目的：现在只改简中，以后同步其他语言时能直接按 key 取官方译名，不再靠中文名猜。

匹配策略（按可靠性排序）：
1. 中文名精确匹配到 `DT_MineralMaterial/<Code>_Name` 这类带代码名的 key → kind=code
2. 精确匹配到唯一 key → kind=guid
3. 多个 key 但英文值一致 → kind=guid-multi（取第一个）
4. 加书名号《》再试一次 → kind=book
5. 仍未命中 → 不写入，记入报告

用法：
    python scripts/attach-lockeys.py          # 只看报告，不写文件
    python scripts/attach-lockeys.py --write  # 写回
"""
import sys, json, csv, re, collections, pathlib

ROOT = pathlib.Path(r'F:\wiki')
D = ROOT / 'src' / 'data'
LOC = ROOT / '.tools' / 'locres'
WRITE = '--write' in sys.argv

# 引号与其他包装字符，匹配前先剥掉
WRAPPERS = '\u201c\u201d"\u300c\u300d\u300e\u300f\u2018\u2019\''


def norm(s):
    """归一化：字面 \\n 转真换行，折叠连续空白行，统一首尾。"""
    if not s:
        return ''
    s = s.replace('\\r\\n', '\n').replace('\\n', '\n').replace('\r\n', '\n').replace('\r', '\n')
    s = re.sub(r'[ \t]*\n[ \t\n]*', '\n', s)
    return s.strip()


maps = {}
for L in ['zh', 'en']:
    m = {}
    with open(LOC / f'{L}.csv', encoding='utf-8-sig', newline='') as f:
        r = csv.reader(f)
        next(r)
        for row in r:
            if len(row) >= 2:
                m[row[0]] = row[1]
    maps[L] = m

by_zh = collections.defaultdict(list)
for k, v in maps['zh'].items():
    by_zh[norm(v)].append(k)

# 带语义的 namespace 优先（能当稳定 ID）
PREFERRED_NS = ('DT_MineralMaterial/', 'DT_CodexItems/', 'GCMC.Codex/', 'MineralThermal/',
                '\u77ff\u77f3\u5b9d\u77f3\u672f\u8bed/', 'StringTable_')


def resolve(zh_name, en_name=None):
    """返回 (key, kind) 或 (None, reason)。"""
    zh_name = norm(zh_name)
    if not zh_name:
        return None, 'empty'

    candidates = []
    variants = [(zh_name, 'exact')]
    stripped = zh_name.strip(WRAPPERS).strip()
    if stripped and stripped != zh_name:
        variants.append((stripped, 'unquoted'))
    variants.append((f'\u300a{zh_name}\u300b', 'book'))

    for variant, kind in variants:
        ks = by_zh.get(norm(variant), [])
        if not ks:
            continue
        if en_name:
            same_en = [k for k in ks if norm(maps['en'].get(k, '')).lower() == norm(en_name).lower()]
            if same_en:
                ks = same_en
        pref = [k for k in ks if k.startswith(PREFERRED_NS)]
        if len(pref) == 1:
            return pref[0], 'code'
        pool = pref or ks
        if len(pool) == 1:
            return pool[0], kind if kind != 'exact' else 'guid'
        ens = {norm(maps['en'].get(k, '')) for k in pool}
        if len(ens) == 1:
            return pool[0], 'guid-multi'
        candidates = pool
        break

    if candidates:
        return None, f'ambiguous({len(candidates)})'
    return None, 'miss'


# 手动指定的例外：名字在本地化里有多义或格式差异，自动匹配不到的
MANUAL = {
    ('relics', '引擎部件'): '/7C683174B28940BBBF8608E1725AA12B',
    ('relics', '蜕变蛹室'): '/29B63302A80C46DDA04B13B239D4D55A',
    ('merchants', '\u201c茶商\u201d卡玛拉·萨赫尼'): '/547180CB4B4BF390E4AF0CA1489F23F0',
}

report = []
stat = collections.Counter()


def annotate(items, name_field, desc_field, label):
    for it in items:
        nm = it.get(name_field)
        en = it.get('en') or it.get('nameEn')
        manual = MANUAL.get((label, nm))
        if manual:
            it['locName'] = manual
            stat[f'{label}:manual'] += 1
            key, kind = manual, 'manual'
        else:
            key, kind = resolve(nm, en)
            stat[f'{label}:{kind}'] += 1
            if key:
                it['locName'] = key
            else:
                report.append(f'  [名称未命中] {label} / {nm} -> {kind}')
        if desc_field:
            d = it.get(desc_field)
            if d:
                dkey, dkind = resolve(d)
                if dkey:
                    it['locDesc'] = dkey
                elif dkind != 'empty':
                    report.append(f'  [描述未命中] {label} / {nm} -> {dkind}')


# -- minerals.json --
p = D / 'minerals.json'
mins = json.load(open(p, encoding='utf-8'))
annotate(mins, 'name', None, 'minerals')
if WRITE:
    p.write_text(json.dumps(mins, ensure_ascii=False, indent=1) + '\n', encoding='utf-8')

# -- relics-deep.json --
p = D / 'relics-deep.json'
relics = json.load(open(p, encoding='utf-8'))
annotate(relics, 'name', 'desc', 'relics')
if WRITE:
    p.write_text(json.dumps(relics, ensure_ascii=False, indent=1) + '\n', encoding='utf-8')

# -- hunter-deep.json --
p = D / 'hunter-deep.json'
H = json.load(open(p, encoding='utf-8'))
annotate(H['specials'], 'name', None, 'hunter.special')
annotate(H['minerals'], 'name', None, 'hunter.mineral')
if WRITE:
    p.write_text(json.dumps(H, ensure_ascii=False, indent=1) + '\n', encoding='utf-8')

# -- merchants.json --
p = D / 'merchants.json'
M = json.load(open(p, encoding='utf-8'))
annotate(M['items'], 'zh', 'descZh', 'merchants')
if WRITE:
    p.write_text(json.dumps(M, ensure_ascii=False, indent=1) + '\n', encoding='utf-8')

# -- books / indulgences / tools --
for fname, label in (('books.json', 'books'), ('indulgences.json', 'indulgences'), ('tools.json', 'tools')):
    p = D / fname
    arr = json.load(open(p, encoding='utf-8'))
    annotate(arr, 'zh', 'descZh', label)
    if WRITE:
        p.write_text(json.dumps(arr, ensure_ascii=False, indent=1) + '\n', encoding='utf-8')

print('模式:', '写入' if WRITE else '预览（加 --write 才写文件）')
for k in sorted(stat):
    print(f'  {k:26s} {stat[k]}')
if report:
    print(f'\n需要人工看的 {len(report)} 条:')
    print('\n'.join(report[:40]))
    if len(report) > 40:
        print(f'  …还有 {len(report)-40} 条')
