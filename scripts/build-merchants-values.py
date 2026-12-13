# -*- coding: utf-8 -*-
"""生成商人页散装文本的多语言映射（src/data/merchants-values.json）。

结构：{ 中文原文: { en: ..., 'zh-Hant': ... } }

来源优先级：
  1. 15 条商人描述里，12 条能在 localization.json 找到官方英文/繁中（按中文原文反查）
  2. 剩下 3 条（矿石收购商 / 奥利弗 / 灰衣来客）是我们自己写的，英文手写在 MANUAL 里
  3. 其他散装中文（委托文本等）用 zhconv 转繁体；英文没有来源的留空，组件回退中文

跳过含假名的串（merchant-ores.json 里混着日文名）和内部资源 key。
"""
import json
import pathlib
import re

from zhconv import convert

PROJ = pathlib.Path(r'F:\wiki')
DATA = PROJ / 'src' / 'data'
OUT = DATA / 'merchants-values.json'

FIX = {'爲': '為', '着': '著', '臺': '台', '裏': '裡', '衆': '眾',
       '祕': '秘', '巖': '岩', '蹟': '跡', '賬': '帳', '檯': '台'}
WRAPPERS = '\u201c\u201d"\u300c\u300d\u300e\u300f\u2018\u2019\''

# 这 3 条游戏本地化里没有，英文手写
MANUAL_EN = {
    '收购加工后的各种矿石，价格公道。': 'Buys various processed ores at a fair price.',
    '姐姐在大图书馆的同事。': "A colleague of your sister's at the Great Library.",
    '前跛行者的徒弟。': "The former Limper's apprentice.",
}


def norm(s):
    if not s:
        return ''
    s = re.sub(r'<[^>]*>', '', s)
    s = s.replace('\\r\\n', '\n').replace('\\n', '\n').replace('\r\n', '\n').replace('\r', '\n')
    s = re.sub(r'[ \t]*\n[ \t\n]*', '\n', s)
    return s.strip().strip(WRAPPERS).strip()


def to_hant(s: str) -> str:
    out = convert(s, 'zh-hant')
    for a, b in FIX.items():
        out = out.replace(a, b)
    return out


loc = json.loads((DATA / 'localization.json').read_text(encoding='utf-8'))
merchants = json.loads((DATA / 'merchants.json').read_text(encoding='utf-8'))

zh_index = {}
for v in loc.values():
    z = norm(v.get('zh') or '')
    if z:
        zh_index.setdefault(z, v)

# 直接从本地化取的英文/繁中
# 注意：merchant-pages.json 的 descZh 和 merchants.json 的不一定一样（缎白夫人就是两段不同文本），
# 所以对**收集到的每个值**都试一次反查，而不是只查 merchants.json 的描述。
loc_en = {}
loc_hant = {}


def try_loc(v: str):
    row = zh_index.get(norm(v))
    if not row:
        return
    en = norm(row.get('en') or '')
    hant = norm(row.get('zh-Hant') or '')
    if en:
        loc_en.setdefault(v, en)
    if hant:
        loc_hant.setdefault(v, hant)

values = set()
for name in ('merchants.json', 'merchant-pages.json', 'merchant-ores.json'):
    p = DATA / name
    if not p.exists():
        continue
    d = json.loads(p.read_text(encoding='utf-8'))
    items = d['items'] if isinstance(d, dict) and 'items' in d else (
        list(d.values()) if isinstance(d, dict) else d)

    def walk(x):
        if isinstance(x, str):
            values.add(x)
        elif isinstance(x, list):
            for y in x:
                walk(y)
        elif isinstance(x, dict):
            for y in x.values():
                walk(y)

    walk(items)

out = {}
for v in sorted(values):
    if not re.search(r'[\u4e00-\u9fff]', v):
        continue
    if len(v) > 400:
        continue
    if re.search(r'[\u3040-\u30ff]', v):  # 日文
        continue
    if '/' in v and '，' not in v and '。' not in v:  # 内部资源 key
        continue
    row = {}
    try_loc(v)
    if v in loc_en:
        row['en'] = loc_en[v]
    elif v in MANUAL_EN:
        row['en'] = MANUAL_EN[v]
    if v in loc_hant:
        row['zh-Hant'] = loc_hant[v]
    else:
        row['zh-Hant'] = to_hant(v)
    out[v] = row

OUT.write_text(json.dumps(out, ensure_ascii=False, indent=1, sort_keys=True) + '\n', encoding='utf-8')
no_en = [k for k, r in out.items() if not r.get('en')]
lines = [f'{OUT.name}: {len(out)} 条；缺英文 {len(no_en)} 条',
         f'  其中商人描述有官方英文 {len(loc_en)} 条，手写 {len(MANUAL_EN)} 条']
(PROJ / '_merchants_values.txt').write_text('\n'.join(lines), encoding='utf-8')
print('done')
