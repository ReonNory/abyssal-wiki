# -*- coding: utf-8 -*-
"""生成 src/data/codex.json —— 游戏图鉴「珠宝匠常识」的复刻数据。

来源：本地化文件（.tools/locres/*.csv）。条目标题与正文分别来自三处：
- `矿石宝石术语/<key>`：矿物属性的术语名（StringTable_JewelryTerm）
- `GCMC.Codex/Process_Other_<X>.Title/.Description`：其他知识部分条目
- 32 位 GUID 明文：其余条目

顺序按游戏界面（用户 2026-12-13 截图）：矿物属性 12 项、其他知识 12 项。
"""
import csv, json, os

ROOT = r'F:\wiki'
LOC = os.path.join(ROOT, '.tools', 'locres')
OUT = os.path.join(ROOT, 'src', 'data', 'codex.json')

LANGS = ['en', 'zh-Hant', 'ja', 'ko', 'de', 'fr', 'es', 'ru', 'pt-BR']
ALL = ['zh'] + LANGS

loc = {}
for L in ALL:
    m = {}
    with open(os.path.join(LOC, f'{L}.csv'), encoding='utf-8-sig', newline='') as f:
        r = csv.reader(f)
        next(r)
        for row in r:
            if len(row) >= 2:
                m[row[0]] = row[1]
    loc[L] = m


def key_of(src):
    """把 SPEC 里的来源标识补成 locres 里的 key。"""
    if '/' in src:
        return src           # 已带 namespace
    return '/' + src          # 32 位 GUID 或裸 _Name/_Description


def texts(src):
    k = key_of(src)
    d = {L: loc[L][k] for L in ALL if k in loc[L]}
    if not d:
        raise SystemExit(f'本地化里查不到: {k}')
    return d


SECTIONS = [
    ('mineral', 'B6DC158C4D50E0802327608CCCABA454', [
        ('矿石宝石术语/GemLevel',              'D2ADA2C941BE3613519094B8612FB5C0'),
        ('矿石宝石术语/Hardness',              '362D72CC410D34636D03A3B1EF916C35'),
        ('矿石宝石术语/Toughness',             'B9393A404617726BC02E9B9C091BBB57'),
        ('矿石宝石术语/PhysicalMultiplier',    'F12F49334B9612A33061E0A904B64E39'),
        ('矿石宝石术语/AcidMultiplier',        '73FDBA924FEEC13D96D4C59C50E7E0FC'),
        ('矿石宝石术语/Price',                 '56ED918641FFC0CBCE6EE1BFB13F11A2'),
        ('矿石宝石术语/Color',                 '4E04DFB4466CA63F9BBE52A2127C82CE'),
        ('矿石宝石术语/CanBeFacetedDemand',     '4B79446943CB0B15DB3604994E21D70D'),
        ('FAD9ABEB4D4A628231571D8BC981452D',   'B30894BD40E4074A852724A3319FC8A6'),
        ('DT_CodexItems/Process_MineralProperty_MaterialMultiplier_Name', '53C15E4D4D3FA32BB59103B60933C960'),
        ('B74BB82746DB094AC0A222B8BF0CA7C8',   '56E1562240AD92A76F42FCAE37CEB579'),
        ('MineralThermal/DisintegrationName',  'MineralThermal/DisintegrationDescription'),
    ]),
    ('other', '6C559554404CAE362CDA84BFA1ECFEDA', [
        ('1CB5F35F474D7F4BA99389A848DE63ED',   'E08F100E4307D7D9D2CD5FBA2AF194E5'),
        ('EFE0F5C143A6A7200F02A692B50C8310',   '19B84F7E401DD85F57673E841178324F'),
        ('GCMC.Codex/Process_Other_Reputation.Title',      'GCMC.Codex/Process_Other_Reputation.Description'),
        ('GCMC.Codex/Process_Other_ShopAttraction.Title',  'GCMC.Codex/Process_Other_ShopAttraction.Description'),
        ('GemUtilization_Name',                'GemUtilization_Description'),
        ('FacetedGemWeight_Name',              'FacetedGemWeight_Description'),
        ('D9CDBA6B4D601638891E65A9128EDA82',   '86B4687643F893A768D076874D5A53D1'),
        ('GCMC.Codex/Process_Other_GuestSchedule.Title',   'GCMC.Codex/Process_Other_GuestSchedule.Description'),
        ('GCMC.Codex/Process_Other_SupplyLine.Title',      'GCMC.Codex/Process_Other_SupplyLine.Description'),
        ('FacetedGemEstimateValue_Name',       'FacetedGemEstimateValue_Description'),
        ('3A74643B4EB562E33E6B2B94421E7AD3',   'FAB5CF81422EBBC1EF53EABB6A06A284'),
        ('GCMC.Codex/Process_Other_GemAbility.Title',      'GCMC.Codex/Process_Other_GemAbility.Description'),
    ]),
]

import re
def clean(s):
    """去掉 <highlight>…</> 这类富文本标签，并合并多余空白。"""
    s = re.sub(r'<[^<>]*>', '', s or '')
    s = s.replace('\r\n', '\n').strip()
    return s


sections = []
for sid, label_src, items_src in SECTIONS:
    label = {L: clean(v) for L, v in texts(label_src).items()}
    items = []
    for tsrc, dsrc in items_src:
        t = {L: clean(v) for L, v in texts(tsrc).items()}
        d = {L: clean(v) for L, v in texts(dsrc).items()}
        # 记下来源，方便核对与以后重新生成本地化
        items.append({'srcTitle': key_of(tsrc), 'srcDesc': key_of(dsrc), 'title': t, 'desc': d})
    sections.append({'id': sid, 'label': label, 'items': items})

doc = {
    'langs': LANGS,
    'bookTitle': {L: clean(v) for L, v in texts('BB3D66224754E757B67D27BB607ADC8B').items()},
    'sections': sections,
}
with open(OUT, 'w', encoding='utf-8', newline='\n') as f:
    json.dump(doc, f, ensure_ascii=False, indent=1)
    f.write('\n')

print(f'写入 {OUT}')
for s in sections:
    print(f"\n[{s['label']['zh']}]  {len(s['items'])} 项")
    for it in s['items']:
        miss = [L for L in ALL if L not in it['title'] or L not in it['desc']]
        flag = f'  缺: {",".join(miss)}' if miss else ''
        print(f"  {it['title'].get('zh','?')}{flag}  — {it['desc'].get('zh','?')[:40]}")
