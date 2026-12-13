# -*- coding: utf-8 -*-
"""重建 src/data/anomalies.json

依据 2026-12-13 对 DT_CodexItems 的解析结果：
图鉴「矿石异象」实际只有 7 项（Anomaly_Ore_ 前缀），顺序为
眼 / 心脏 / 放电赘生物 / 矿石杜鹃 / 矿石伞菌 / 地下河藤壶 / 封印桩。
尖刺、地桩、电流三条的 RowName 是 OB_ 前缀或不存在于图鉴表，图鉴不登记。
"""
import csv, json, io, os

ROOT = r'F:\wiki'
LOC = os.path.join(ROOT, '.tools', 'locres')
OUT = os.path.join(ROOT, 'src', 'data', 'anomalies.json')

LANGS = ['en', 'zh-Hant', 'ja', 'ko', 'de', 'fr', 'es', 'ru', 'pt-BR']
ALL = ['zh'] + LANGS

# 读取本地化：{lang: {guid: text}}
loc = {}
for L in ALL:
    m = {}
    with open(os.path.join(LOC, f'{L}.csv'), encoding='utf-8-sig', newline='') as f:
        r = csv.reader(f)
        next(r)
        for row in r:
            if len(row) >= 2 and row[0].startswith('/'):
                m[row[0][1:]] = row[1]
    loc[L] = m


def texts(guid):
    """返回 {lang: text}"""
    if guid is None:
        return {}
    d = {}
    for L in ALL:
        v = loc[L].get(guid)
        if v:
            d[L] = v
    return d


# (group, codex序号, 图鉴 RowName, 名称GUID, 描述GUID)
# 只收图鉴里实际登记的 7 项。尖刺 / 地桩 / 电流三条虽在资产或本地化里存在，
# 但 RowName 是 OB_ 前缀或不进图鉴表，游戏里不会出现，2026-12-13 用户确认删掉。
SPEC = [
    ('附着', 4, 'Anomaly_Ore_Flower',  '677C844E465C51B350D946BA043B7CBF', 'F976FE9A4D8AA3693F7F068E3045866F'),  # 矿石杜鹃
    ('附着', 5, 'Anomaly_Ore_Mushroom', 'AD952ADE4C26335F930A508BA1B543C0', 'FF67DFD2439213D5862253A72D9F68E3'),  # 矿石伞菌
    ('附着', 6, 'Anomaly_Ore_Barnacle', 'B89619BC45927B465FF4958F908785F6', '8BD60FF04425564546A961884E1A9A36'),  # 地下河藤壶（图鉴引用的是「湖水」版描述）
    ('附着', 7, 'Anomaly_Ore_封印',      '0E9CD5D16AC4486599D6BC98DBEAEEC7', '14BD476782EA4E7DBAEB67564F9851F2'),  # 封印桩
    ('器官', 1, 'Anomaly_Ore_Eye',      '4FB9E0E140EF184A3A932083867DCC65', '55C0DE114BA8932DA2E0FC9AC15CC38B'),  # 眼
    ('器官', 2, 'Anomaly_Ore_Heart',    '235BB2C144DCC648CAEA398E892ABA5C', 'C661DEAF48C873DDF8202D8AEEB0B1BD'),  # 心脏
    ('赘生', 3, 'Anomaly_Ore_VegetationElectric', '0C27F91148ACD0453ADB399B53664A03', '213F1472474F0E82C5E0159D63D59402'),  # 放电赘生物
]

items = []
for group, codex, row, ng, dg in SPEC:
    n = texts(ng)
    d = texts(dg)
    zh = n.get('zh') or '?'

    item = {
        'zh': zh,
        'en': n.get('en', ''),
        'names': {L: n[L] for L in LANGS if L in n},
    }
    if not item['names']:
        raise SystemExit(f'缺少 {zh} 的名称翻译')
    item['descZh'] = d.get('zh', '')
    item['descs'] = {L: d[L] for L in LANGS if L in d}
    if dg and not item['descZh']:
        raise SystemExit(f'缺少 {zh} 的描述原文')

    item['group'] = group
    item['codex'] = codex
    item['row'] = row                    # 图鉴表 RowName
    item['srcName'] = '/' + ng           # 本地化 key（名称）
    item['srcDesc'] = '/' + dg           # 本地化 key（描述）
    item['confirmed'] = True
    items.append(item)

doc = {'langs': LANGS, 'items': items}
with open(OUT, 'w', encoding='utf-8', newline='\n') as f:
    json.dump(doc, f, ensure_ascii=False, indent=1)
    f.write('\n')

print(f'写入 {OUT}')
for it in items:
    print(f"  [{it['group']}] codex={it['codex']}  {it['zh']} / {it['en']}  desc={bool(it['descZh'])}")
