# -*- coding: utf-8 -*-
"""委托清单（2026-12-17）

数据来源（本地解包，不入库）：
  .tools/requests/*.uasset  ←  游戏包 Narrative/InteractiveEntities/.../RequestPreset_*.uasset
  共 27 份固定委托。每份资产的 FText 描述在 src/data/localization.json 里按 GUID 反查（10 语言）。
  其中 5 份（青金石 / 孔雀石 / 朱砂 / 红宝石 / 蓝宝石）资产里没有描述文本，
  用游戏官方标题模板（{Mineral} {Type}委托）+ 矿物名 + 「矿石」生成标题。

输出：src/data/commissions.json
  每条：slug（对应货源商人页；没有商人页的写 null）/ merchant（中文名）/ asset / minerals（中文矿名）/
        kind（desc = 资产自带描述；title = 标题模板）/ text（10 语言）
"""
from pathlib import Path
import json
import re
import sys

PROJ = Path(__file__).resolve().parent.parent
DATA = PROJ / 'src' / 'data'
REQ = PROJ / '.tools' / 'requests'

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')

LANGS = ['zh-CN', 'en', 'zh-Hant', 'ja', 'ko', 'de', 'fr', 'es', 'ru', 'pt-BR']
LOC_LANGS = ['zh', 'en', 'zh-Hant', 'ja', 'ko', 'de', 'fr', 'es', 'ru', 'pt-BR']

# (资产文件名去掉 .uasset, slug, 中文委托人或称呼, 涉及的矿物中文名)
CATALOG = [
    ('RequestPreset_失嗅项链', 'master-perfumer', '香水大师', ['斋戒石']),
    ('RequestPreset_收藏家_错时岩', 'collector', '收藏家', ['错时岩']),
    ('RequestPreset_收藏家_腐化之母', 'collector', '收藏家', ['腐化之母']),
    ('RequestPreset_缎白夫人_静默石饰品', 'satin-white-lady', '缎白夫人', ['静默石']),
    ('RequestPreset_缎白夫人_盲者烛饰品', 'satin-white-lady', '缎白夫人', ['盲者烛']),
    ('CustomerRequestPreset_大图书馆颜料师_孔雀石', 'great-library-pigment-master', '大图书馆颜料师', ['孔雀石']),
    ('CustomerRequestPreset_大图书馆颜料师_朱砂', 'great-library-pigment-master', '大图书馆颜料师', ['朱砂']),
    ('CustomerRequestPreset_大图书馆颜料师_留存一切之色', 'great-library-pigment-master', '大图书馆颜料师', ['识宫青']),
    ('CustomerRequestPreset_大图书馆颜料师_青金石', 'great-library-pigment-master', '大图书馆颜料师', ['青金石']),
    ('CustomerRequestPreset_大图书馆颜料师_食色者', 'great-library-pigment-master', '大图书馆颜料师', ['红食色者', '绿食色者', '蓝食色者']),
    ('RequestPreset_前跛行者_刚玉', 'reinhold-former-limper', '前跛行者', ['红宝石', '蓝宝石']),
    ('RequestPreset_前跛行者_眩光晶', 'reinhold-former-limper', '前跛行者', ['眩光晶']),
    ('RequestPreset_前跛行者_蓝钻', 'reinhold-former-limper', '前跛行者', ['蓝钻石']),
    ('RequestPreset_前跛行者_钻石', 'reinhold-former-limper', '前跛行者', ['钻石']),
    ('CustomerRequestPreset_识宫教上师_红宝石', None, '上师', ['红宝石']),
    ('CustomerRequestPreset_识宫教上师_蓝宝石', None, '上师', ['蓝宝石']),
    ('RequestPreset_抱匣人_喂食一', 'the-case-bearer', '抱匣人', []),
    ('RequestPreset_抱匣人_喂食二', 'the-case-bearer', '抱匣人', []),
    ('RequestPreset_Mason_FirstRing', 'mason-ironmonger', '梅森', []),
    ('RequestPreset_Mason_MemorialRing', 'mason-ironmonger', '梅森', []),
    ('RequestPreset_放贷人的项链', 'book-selling-moneylender', '放贷人', ['告解石', '俯首石']),
    ('RequestPreset_二代标识物', 'wilhelmina-catalog-master-of-vasternity', '威廉明娜，寰茵目录长', ['钻石']),
    ('RequestPreset_三代标识物', 'wilhelmina-catalog-master-of-vasternity', '威廉明娜，寰茵目录长', ['蓝钻石']),
    ('RequestPreset_大会金戒', 'assembly-buyer', '器具经办人', []),
    ('RequestPreset_加冕冠冕', 'assembly-buyer', '器具经办人', []),
    ('RequestPreset_宣读银戒', 'assembly-buyer', '器具经办人', ['红色绿柱石']),
    ('RequestPreset_献礼项链', 'assembly-buyer', '器具经办人', ['粉色钻石']),
]

loc = json.loads((DATA / 'localization.json').read_text(encoding='utf-8'))
ms = json.loads((DATA / 'minerals-i18n.json').read_text(encoding='utf-8'))
mineral_names = {m['zh']: m['names'] for m in ms['minerals']}

tpl = loc['GCMCRequestConditions/RequestTitleSingleMineral']
ore = loc['/9957E43E49CDD2B7A3BEF5BF13A30203']  # 矿石 / Ore


def loc_to_ours(lang, v):
    """loc 的 zh -> zh-CN，其余原样。"""
    key = 'zh' if lang == 'zh-CN' else lang
    s = v.get(key)
    if not s:
        raise SystemExit(f'missing {key}')
    return s


def desc_from_asset(name):
    f = REQ / (name + '.uasset')
    data = f.read_bytes().decode('latin1')
    guids = list(dict.fromkeys(re.findall(r'[0-9A-F]{32}', data)))
    # 单 GUID 或相邻两个 GUID 拼成 /a/b 形式（组合文本）
    cand_keys = []
    for g in guids:
        cand_keys.append('/' + g)
    for i in range(len(guids)):
        for j in range(i + 1, len(guids)):
            cand_keys.append(guids[i] + '/' + guids[j])
    best = None
    for k in cand_keys:
        v = loc.get(k)
        if v and (v.get('zh') or '').strip():
            zh = v['zh']
            # 过滤掉矿物名等短文本
            if len(zh) > 12 and (best is None or len(zh) > len(best[1]['zh'])):
                best = (k, v)
    return best


def title_from_mineral(zh_mineral):
    out = {}
    for L in LANGS:
        lk = 'zh' if L == 'zh-CN' else L
        if L == 'zh-CN':
            m = zh_mineral
        else:
            m = mineral_names[zh_mineral].get(L)
            if not m:
                raise SystemExit(f'mineral name missing {zh_mineral} {L}')
        out[L] = (tpl.get(lk) or '').replace('{Mineral}', m).replace('{Type}', ore.get(lk) or '')
    return out


rows = []
for asset, slug, merchant, minerals in CATALOG:
    got = desc_from_asset(asset)
    if got:
        k, v = got
        text = {L: loc_to_ours(L, v) for L in LANGS}
        rows.append({'slug': slug, 'merchant': merchant, 'asset': asset, 'minerals': minerals, 'kind': 'desc', 'text': text})
    else:
        if len(minerals) != 1:
            raise SystemExit(f'{asset}: no desc and not a single-mineral request')
        text = title_from_mineral(minerals[0])
        rows.append({'slug': slug, 'merchant': merchant, 'asset': asset, 'minerals': minerals, 'kind': 'title', 'text': text})

(DATA / 'commissions.json').write_text(
    json.dumps({'items': rows}, ensure_ascii=False, indent=1) + '\n', encoding='utf-8')
print(f'wrote {len(rows)} commissions, desc={sum(r["kind"]=="desc" for r in rows)}, title={sum(r["kind"]=="title" for r in rows)}')
