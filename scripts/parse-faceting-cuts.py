# -*- coding: utf-8 -*-
"""从解包的资产生成站点用的刻面数据。

前置（见项目记忆「UE 资产解析」）：
  1. .tools/ueparse 导出 FacetMethod 整个目录到 .tools/ueparse/out-facets/
     dotnet ueparse.dll <Paks> saveall "GCMC/Content/AGCMC/CharacterAndItem/ItemSystem/Items/Misc/FacetMethod/" out-facets
  2. 导出 HouseUpgradeUnit_宝石刻面台 到 .tools/ueparse/out-upgrade/
     dotnet ueparse.dll <Paks> save "GCMC/Content/AGCMC/HouseUpgrade/HouseUpgradeUnit_宝石刻面台" out-upgrade
  3. 运行本脚本

数据来源：
  - 切法：ItemSystem/Items/Misc/FacetMethod/*.uasset
      名字 = 资产里的 32 位 GUID -> src/data/localization.json（10 语言官方文本）
      面数 / 形状 / 售价加成 = FaceNum / FacetShape / SellPriceAddendFactor（这几个是字符串存的）
  - 解锁条件：HouseUpgradeUnit_宝石刻面台.uasset
      这个包的属性是 unversioned 且没 usmap，CUE4Parse 直接报 MappingException，
      所以按字节特征解析：每个升级配置块以 0x07 开头，偏移固定：
        +1  千年币（int32）
        +5  用时（分钟，int32）
        +9  材料种类数（int32）
        +35 第一种材料数量（克）
        +61 第二种材料数量（克，种类数=2 时才有）
      这条解析逻辑在用户提供的 5 张游戏内截图上逐项校验过（币/分钟/数量全中）。
      材料的「种类」是软引用索引，读不出名字，只能按递进推断。
"""
import json, io, re, pathlib, struct

ROOT = pathlib.Path(__file__).resolve().parent.parent
LOC = json.load(io.open(ROOT / 'src/data/localization.json', encoding='utf-8'))
BASE = ROOT / '.tools/ueparse/out-facets'
UPGRADE = ROOT / '.tools/ueparse/out-upgrade/HouseUpgradeUnit_宝石刻面台.uasset'
OUT = ROOT / 'src/data/faceting-cuts.json'

LANGS = ['zh', 'en', 'zh-Hant', 'ja', 'ko', 'de', 'fr', 'es', 'ru', 'pt-BR']
# 形状的中文展示名（用户 2026-12-13 要求：方→方形类、圆→圆形、异→异形）
SHAPE_CN = {'Square': '方形类', 'Round': '圆形', 'Other': '异形'}
# 旧数据（faceting-deep.json）里用的是短名，交叉校验时用它对比
OLD_SHAPE_CN = {'Square': '方', 'Round': '圆', 'Other': '异'}

# 7 条「已掌握 / 拓展切法」说明，按在升级单元资产里出现的先后
BATCH_GUIDS = [
    'A0821624BF0643D6B4EA35B622B2BAD5',
    '51460810D1364D3C8A9190EABF1518EF',
    '4FA1ABF664F441FCA3443BB6665A4D83',
    '129621FC1FC64D30AD86374FAD371172',
    '521F3782D4DC466E9E5E7BE8F1565CB0',
    '9B27D51E044A46FABAA3C0DBB21CF892',
    'ABE373331C8544BB93CA0598E638FF61',
]

# 1.0.6 新增：三级「凹面切割」升级，每级解锁 4 种切法（资产里 16 个配置块最后 3 个）
CONCAVE_TITLE_GUID = 'B66851B2598E0618A279C1762AFBC487'          # 凹面切割
CONCAVE_GUIDS = [
    'F229DC766058A27C816AADEF77989974',   # 安装凹面磨轮，学会心形、燕尾、银杏、弦月切割法。
    '6D0D983FC4BE65FF7BA84FD55DDF4774',   # 学会箭镞、蝶翼、王冠、沙漏切割法。
    'ACE895D48CE59E149E5365ACB5060C22',   # 学会五星、雪晶、四叶草、八芒星切割法。
]


def cut_names_in_text(zh):
    """从升级说明文本里取出切法名。

    凹面切割的文本用「学会心形、燕尾、银杏、弦月切割法。」这种省略共同后缀的写法，
    最后一项带「切割法」时，前面的短名补上同一个后缀。
    """
    zh = (zh or '').strip()
    m = re.search(r'学会(.+?)。?\s*$', zh)
    if m:
        body = m.group(1)
    else:
        body = re.sub(r'^(已掌握|拓展切法)[：:]?', '', zh).rstrip('。')
    parts = [n.strip() for n in body.split('、') if n.strip()]
    if parts and parts[-1].endswith('切割法') and not any(
        n.endswith('切割法') or n.endswith('切法') for n in parts[:-1]
    ):
        parts = [n + '切割法' for n in parts[:-1]] + [parts[-1]]
    return parts

# 执照要求：资产里读不出（软引用），这 6 条由用户对照游戏内界面确认（2026-12-13）
LICENCES = {
    2: '金执照',
    3: '水晶执照',
    4: '祖母绿执照',
    5: '蓝宝石执照',
    6: '红宝石执照',
    7: '钻石执照',
}

# 材料种类：只有切法批次能从截图对上（2/3/5/6/7 是用户截图确认的），
# 批次 4 按「岩石 → 贱金属 → 贵金属 → 刚玉 → 贵晶余料」的递进推断；
# 记忆能力和余料回收率两组没有截图，只保留克数。
MATERIALS = {
    2: ['岩石'],
    3: ['岩石', '贱金属'],
    4: ['贱金属(推断)'],
    5: ['贱金属', '贵金属'],
    6: ['贵金属', '刚玉'],
    7: ['贵金属', '贵晶余料'],
}

# 用截图校验解析结果；对不上就直接报错，防止游戏更新后静默错位
SCREENSHOT_CHECK = {
    2: (250, 30, [1000]),
    3: (500, 60, [2000, 200]),
    5: (1900, 90, [800, 100]),
    6: (2900, 120, [250, 100]),
    7: (4300, 180, [400, 120]),
}

# 凹面切割（1.0.6 新增，3 级）：3 级条件均经游戏内截图确认（L1 2026-12-15，L2/L3 2026-12-25）：
#   L1 水晶执照 / 500 千年币 / 岩石 2.0 kg + 贱金属 200 g / 1 小时
#   L2 蓝宝石执照 / 1900 千年币 / 贱金属 800 g + 贵金属 100 g / 1 小时 30 分钟
#   L3 钻石执照 / 4300 千年币 / 贵金属 400 g + 贵晶余料 120 g / 3 小时
# 资产里读不出执照和材料名（软引用）；3 个凹面配置块的（币 / 分钟 / 材料克数）与
# 「拓展切法」批次 3、5、7 逐一相同，材料引用索引也逐字节一致（下面仍做交叉校验）。
CONCAVE_LICENCES = {1: '水晶执照', 2: '蓝宝石执照', 3: '钻石执照'}
CONCAVE_MATERIALS = {
    1: ['岩石', '贱金属'],
    2: ['贱金属', '贵金属'],
    3: ['贵金属', '贵晶余料'],
}
CONCAVE_SCREENSHOT_CHECK = {
    1: (500, 60, [2000, 200]),
    2: (1900, 90, [800, 100]),
    3: (4300, 180, [400, 120]),
}


def read_fstring(data, off):
    ln = int.from_bytes(data[off:off + 4], 'little')
    if ln <= 0 or ln > 512:
        return None, off
    raw = data[off + 4: off + 4 + ln]
    try:
        return raw.rstrip(b'\x00').decode('utf-8'), off + 4 + ln
    except UnicodeDecodeError:
        return None, off


def prop(data, name):
    pat = name.encode() + b'\x00'
    i = data.find(pat)
    if i < 0:
        return None
    s, _ = read_fstring(data, i - 4)
    if s != name:
        return None
    val, _ = read_fstring(data, i + len(pat))
    return val


def name_guid(data):
    m = re.search(rb'\x21\x00\x00\x00([0-9A-Fa-f]{32})\x00', data)
    return m.group(1).decode().upper() if m else None


def i32(data, off):
    return struct.unpack('<i', data[off:off + 4])[0]


def scan_upgrade_blocks(data):
    """扫出所有升级配置块（0x07 + 千年币 + 分钟）。"""
    blocks = []
    for off in range(4, len(data) - 12):
        if data[off] != 0x07:
            continue
        money, minutes = i32(data, off + 1), i32(data, off + 5)
        if not (50 <= money <= 50000 and 5 <= minutes <= 600):
            continue
        kinds = i32(data, off + 9)
        if kinds not in (1, 2):
            continue
        mats = [i32(data, off + 35)]
        if kinds == 2:
            mats.append(i32(data, off + 61))
        if any(not (10 <= m <= 50000) for m in mats):
            continue
        blocks.append({'offset': off, 'millenniumCoin': money, 'minutes': minutes, 'materials': mats})
    return blocks


def fmt_duration(minutes):
    h, m = divmod(minutes, 60)
    if h and m:
        return f'{h}小时{m}分钟'
    if h:
        return f'{h}小时'
    return f'{m}分钟'


def fmt_grams(g):
    # 界面上的写法是「1.0 kg」「500 g」，保留这个风格
    return f'{g / 1000:.1f} kg' if g >= 1000 else f'{g} g'


def main():
    # ── 切法 ──
    batch_of, batch_text = {}, {}
    for bi, guid in enumerate(BATCH_GUIDS, start=1):
        zh = (LOC.get('/' + guid, {}).get('zh') or '').strip()
        batch_text[bi] = zh
        for n in cut_names_in_text(zh):
            batch_of[n] = bi

    concave_of, concave_text = {}, {}
    for level, guid in enumerate(CONCAVE_GUIDS, start=1):
        zh = (LOC.get('/' + guid, {}).get('zh') or '').strip()
        concave_text[level] = zh
        for n in cut_names_in_text(zh):
            concave_of[n] = level

    cuts = []
    for f in sorted(BASE.glob('FacetMethod_*.uasset')):
        data = f.read_bytes()
        guid = name_guid(data)
        entry = LOC.get('/' + guid, {}) if guid else {}
        gain_raw = prop(data, 'SellPriceAddendFactor')
        shape = prop(data, 'FacetShape')
        cuts.append({
            'short': f.stem.replace('FacetMethod_', ''),
            'locName': '/' + guid if guid else None,
            'names': {lg: entry.get(lg) for lg in LANGS},
            'shape': shape,
            'shapeCn': SHAPE_CN.get(shape, shape),
            'faceNum': int(prop(data, 'FaceNum') or 0),
            'gain': float(gain_raw) if gain_raw else 0.0,
            'batch': batch_of.get((entry.get('zh') or '').strip()),
            'concave': concave_of.get((entry.get('zh') or '').strip()),
        })

    def cut_sort_key(c):
        if c['batch']:
            return (0, c['batch'], c['faceNum'], c['short'])
        if c['concave']:
            return (1, c['concave'], c['faceNum'], c['short'])
        return (2, 0, c['faceNum'], c['short'])

    cuts.sort(key=cut_sort_key)

    # ── 刻面台升级配置 ──
    raw = UPGRADE.read_bytes()
    blocks = scan_upgrade_blocks(raw)
    if len(blocks) != 16:
        raise SystemExit(f'升级配置块数量异常：扫到 {len(blocks)} 个，预期 16 个。'
                         '游戏可能更新了资产布局，需要重新核对偏移。')

    # 资产里的顺序就是「记忆能力 3 → 拓展切法 6 → 余料回收率 4 → 凹面切割 3」
    memory, cut_blocks, recovery, concave_blocks = (
        blocks[0:3], blocks[3:9], blocks[9:13], blocks[13:16]
    )

    # 用截图核对切法那 6 块
    for bi, blk in zip(range(2, 8), cut_blocks):
        exp = SCREENSHOT_CHECK.get(bi)
        if not exp:
            continue
        got = (blk['millenniumCoin'], blk['minutes'], blk['materials'])
        if got != exp:
            raise SystemExit(f'批次 {bi} 与截图不一致：资产 {got} vs 截图 {exp}')

    # 凹面切割 3 级：2026-12-25 用户三张截图确认（执照/材料名见 CONCAVE_LICENCES / CONCAVE_MATERIALS）
    for lv, blk in enumerate(concave_blocks, start=1):
        exp = CONCAVE_SCREENSHOT_CHECK[lv]
        got = (blk['millenniumCoin'], blk['minutes'], blk['materials'])
        if got != exp:
            raise SystemExit(f'凹面切割第 {lv} 级与用户截图不一致：资产 {got} vs 截图 {exp}')
    # 交叉校验：凹面各级应与对应拓展切法批次在（币/分钟/材料克数）上完全一致
    for lv, bi in zip((1, 2, 3), (3, 5, 7)):
        ab = concave_blocks[lv - 1]
        bb = cut_blocks[bi - 2]
        if (ab['millenniumCoin'], ab['minutes'], ab['materials']) != (
            bb['millenniumCoin'], bb['minutes'], bb['materials']):
            raise SystemExit(f'凹面切割第 {lv} 级与拓展切法批次 {bi} 的数值不再一致，需要重查')

    batch_info = {}
    for bi, blk in enumerate(cut_blocks, start=2):
        names = MATERIALS.get(bi, [])
        costs = [
            {'item': names[i] if i < len(names) else '未知材料', 'grams': g, 'amount': fmt_grams(g)}
            for i, g in enumerate(blk['materials'])
        ]
        batch_info[str(bi)] = {
            'text': batch_text[bi],
            'licence': LICENCES.get(bi),
            'millenniumCoin': blk['millenniumCoin'],
            'duration': fmt_duration(blk['minutes']),
            'costs': costs,
        }

    memory_info = [
        {
            'level': i + 1,
            'millenniumCoin': b['millenniumCoin'],
            'duration': fmt_duration(b['minutes']),
            'materials': [{'grams': g, 'amount': fmt_grams(g)} for g in b['materials']],
        }
        for i, b in enumerate(memory)
    ]
    recovery_info = [
        {
            'level': i + 1,
            'millenniumCoin': b['millenniumCoin'],
            'duration': fmt_duration(b['minutes']),
            'materials': [{'grams': g, 'amount': fmt_grams(g)} for g in b['materials']],
        }
        for i, b in enumerate(recovery)
    ]
    # 凹面切割：2026-12-14 的 1.0.6 新增，3 级 / 每级 4 种切法。
    # 3 级条件均由游戏内截图确认（2026-12-15 L1 / 2026-12-25 L2、L3）；不再标 inferred。
    concave_info = [
        {
            'level': i + 1,
            'licence': CONCAVE_LICENCES.get(i + 1),
            'millenniumCoin': b['millenniumCoin'],
            'duration': fmt_duration(b['minutes']),
            'materials': [
                {
                    'item': (CONCAVE_MATERIALS.get(i + 1) or ['未知材料'] * len(b['materials']))[j],
                    'grams': g,
                    'amount': fmt_grams(g),
                }
                for j, g in enumerate(b['materials'])
            ],
            'text': concave_text[i + 1],
        }
        for i, b in enumerate(concave_blocks)
    ]

    payload = {
        'source': '游戏资产 ItemSystem/Items/Misc/FacetMethod/*.uasset + HouseUpgradeUnit_宝石刻面台.uasset',
        'note': '批次 = 第几批拓展切法解锁（批次 1 是开局自带的三种）；'
                '凹面切割是 1.0.6 新增的独立三级升级线，每级解锁 4 种切法。'
                '升级消耗的是千年币 + 刻面余料材料；材料克数全部读自资产。'
                '凹面切割 3 级条件（执照 / 材料名 / 千年币 / 用时 / 材料克数）均经游戏内截图确认（2026-12-15 L1，2026-12-25 L2、L3）。',
        'upgradeUnit': {
            'locName': '/F0BE57014D9EEAC688EEAD9FBDAC3D9A',
            'names': {lg: LOC.get('/F0BE57014D9EEAC688EEAD9FBDAC3D9A', {}).get(lg) for lg in LANGS},
            'tracks': {
                'cuts': {'label': '拓展切法', 'entries': list(batch_info.values())},
                'memory': {'label': '记忆能力', 'entries': memory_info},
                'recovery': {'label': '余料回收率', 'entries': recovery_info},
                'concave': {
                    'label': (LOC.get('/' + CONCAVE_TITLE_GUID, {}).get('zh') or '凹面切割').strip(),
                    'entries': concave_info,
                },
            },
        },
        'shapes': {'方': 'Square', '圆': 'Round', '异': 'Other'},
        'cuts': cuts,
    }
    OUT.write_text(json.dumps(payload, ensure_ascii=False, indent=1), encoding='utf-8')

    print(f'输出 {OUT}  切法 {len(cuts)} 条 / 升级项 {len(blocks)} 个')
    print()
    print('  拓展切法：')
    for bi in sorted(batch_info):
        b = batch_info[bi]
        mats = ' + '.join(f'{c["item"]} {c["amount"]}' for c in b['costs'])
        print(f'    批次{bi}  {b["millenniumCoin"]:5d} 千年币  {b["duration"]:10s} {mats}')
    print('  记忆能力：')
    for m in memory_info:
        print(f'    第{m["level"]}级  {m["millenniumCoin"]:5d} 千年币  {m["duration"]:10s} '
              + ' + '.join(x['amount'] for x in m['materials']))
    print('  余料回收率：')
    for m in recovery_info:
        print(f'    第{m["level"]}级  {m["millenniumCoin"]:5d} 千年币  {m["duration"]:10s} '
              + ' + '.join(x['amount'] for x in m['materials']))
    print('  凹面切割：')
    for m in concave_info:
        opens = '、'.join(c['names']['zh'] for c in cuts if c['concave'] == m['level'])
        print(f'    第{m["level"]}级  {m["millenniumCoin"]:5d} 千年币  {m["duration"]:10s} '
              + ' + '.join(x['amount'] for x in m['materials']) + f'  解锁 {opens}')

    # 和站内旧数据交叉校验
    old = json.load(io.open(ROOT / 'src/data/faceting-deep.json', encoding='utf-8'))
    old_map = {c['cn']: c for c in old['cuts']}
    bad = []
    for c in cuts:
        o = old_map.get(c['names']['zh'])
        if not o:
            continue
        if o.get('gain') != c['gain'] or o.get('cls') != OLD_SHAPE_CN.get(c['shape']) or o.get('stage') != ((c['batch'] or 0) - 1):
            bad.append((c['names']['zh'], (o.get('gain'), o.get('cls'), o.get('stage')), (c['gain'], c['shapeCn'], (c['batch'] or 0) - 1)))
    print()
    print(f'与旧数据交叉校验：{len(old_map)} 种匹配, 不一致 {len(bad)} 条')
    for b in bad:
        print('   不一致:', b)


if __name__ == '__main__':
    main()
