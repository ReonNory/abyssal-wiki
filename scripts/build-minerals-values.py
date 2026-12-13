# -*- coding: utf-8 -*-
"""生成矿物页「散装文本」的多语言映射（当前做 en 和 zh-Hant）。

覆盖这些直接以中文存在数据里的字段：
  color      颜色词（31 种，手写对照）
  tempChanges 温度变化（11 种模式，规则翻译）
  sources / commission / special  里的商人名（取 merchants.json 官方译名）
  licenses   执照短名

英文来源优先级：游戏本地化/官方译名 > 规则翻译 > 手写表。
输出 src/data/minerals-values.json，结构：{ 原文: { en: ..., 'zh-Hant': ... } }
"""
import json
import re
import pathlib

from zhconv import convert

PROJ = pathlib.Path(r'F:\wiki')
DATA = PROJ / 'src' / 'data'
OUT = DATA / 'minerals-values.json'

# color: 中文 -> 英文（浅 pale / 淡 light / 深 deep，跟中文区分保持一致）
COLOR_EN = {
    '蓝色': 'blue', '红色': 'red', '浅橙色': 'pale orange', '白色': 'white',
    '浅橙黄色': 'pale orange-yellow', '浅绿色': 'pale green', '浅蓝色': 'pale blue',
    '橙色': 'orange', '绿色': 'green', '黄色': 'yellow', '青绿色': 'cyan-green',
    '紫红色': 'magenta', '浅紫红色': 'pale magenta', '淡红色': 'light red',
    '浅青色': 'pale cyan', '黄绿色': 'yellow-green', '淡青绿色': 'light cyan-green',
    '紫色': 'purple', '淡蓝紫色': 'light blue-purple', '淡紫色': 'light purple',
    '浅紫色': 'pale purple', '深橙红色': 'deep orange-red', '深蓝色': 'deep blue',
    '青色': 'cyan', '淡紫红色': 'light magenta', '蓝紫色': 'blue-purple',
    '淡蓝色': 'light blue', '淡黄绿色': 'light yellow-green', '深红色': 'deep red',
    '深青色': 'deep cyan', '深橙色': 'deep orange',
}

LIC_EN = {
    '铜执照': 'Copper', '银执照': 'Silver', '金执照': 'Gold', '水晶执照': 'Crystal',
    '祖母绿执照': 'Emerald', '蓝宝石执照': 'Sapphire', '红宝石执照': 'Ruby',
    '钻石执照': 'Diamond', '大师执照': 'Master',
}
# 执照短名（页面上只显示「祖母绿」这种，不带「执照」二字）
LIC_HANT = {
    '铜执照': '銅', '银执照': '銀', '金执照': '金', '水晶执照': '水晶',
    '祖母绿执照': '祖母綠', '蓝宝石执照': '藍寶石', '红宝石执照': '紅寶石',
    '钻石执照': '鑽石', '大师执照': '大師',
}

ATTR_EN = {'硬度': 'Hardness', '韧性': 'Toughness', '物理效率': 'Physical efficiency'}
TAIL_EN = {'崩解': 'Disintegrates', '分解': 'Decomposes',
           '解冻土': 'Thawed soil', '黄水晶': 'Citrine', '页岩': 'Shale'}

# 获取途径里的分类标记：「【事件】X」是前缀，「X|特殊事件」是后缀
PREFIX_EN = {'【事件】': '[Event] ', '【委托】': '[Commission] ', '【加热】': '[Heating] ',
             '【放置】': '[Placement] ', '【石碑】': '[Stele] '}
SUFFIX_EN = {'特殊事件': 'special event', '特殊委托': 'special commission',
             '内场/外场/特邀场': 'main hall / outer hall / invitation-only',
             '内场/特邀场': 'main hall / invitation-only',
             '特邀场': 'invitation-only'}

# 不在 merchants.json 名单里、但有官方译名的（取自 localization.json / 游戏术语）
EXTRA_EN = {
    '神秘商人': 'Mystery Merchant',
    '放贷人': 'Moneylender',        # merchants.json 里叫「卖书的放贷人」
    '拍卖行': 'Auction house',
    '前跛行者': 'Limper',           # merchants.json 里叫「莱因霍尔德，前跛行者」
    '催化石碑': 'Catalyst Stele',
    '金属立方': 'Metal Cube',
    '坠落的金属块': 'Fallen Metal Chunk',
}

FIX = {
    '爲': '為', '着': '著', '臺': '台', '裏': '裡', '衆': '眾',
    '祕': '秘', '巖': '岩', '蹟': '跡', '賬': '帳', '檯': '台',
}


def to_hant(s: str) -> str:
    out = convert(s, 'zh-hant')
    for a, b in FIX.items():
        out = out.replace(a, b)
    return out


mins = json.loads((DATA / 'minerals.json').read_text(encoding='utf-8'))
mi18n = json.loads((DATA / 'minerals-i18n.json').read_text(encoding='utf-8'))
merchants = json.loads((DATA / 'merchants.json').read_text(encoding='utf-8'))

# 中文矿物名 -> 官方英文名（温度描述里「转化为 X」要用）
mineral_en = {}
for m in mi18n['minerals']:
    en = (m.get('names') or {}).get('en')
    if m.get('zh') and en:
        mineral_en[m['zh']] = en

m_names_en = {m['zh']: (m.get('names') or {}).get('en') for m in merchants['items']}


def temp_en(t: str) -> str:
    """「1200°F：韧性变为 1」-> 「1200°F: Toughness → 1」"""
    mm = re.match(r'^(\d+)°F[：:]\s*(.+)$', t)
    if not mm:
        return t
    deg, rest = mm.groups()
    parts = [p.strip() for p in re.split(r'[；;]', rest) if p.strip()]
    out = []
    for p in parts:
        m2 = re.match(r'^(硬度|韧性|物理效率)变为\s*(\S+)$', p)
        if m2:
            out.append(f'{ATTR_EN[m2.group(1)]} → {m2.group(2)}')
            continue
        m2 = re.match(r'^转化为\s*(\S+)$', p)
        if m2:
            nm = m2.group(1)
            out.append(f'Turns into {TAIL_EN.get(nm) or mineral_en.get(nm) or nm}')
            continue
        out.append(TAIL_EN.get(p, p))
    return f'{deg}°F: ' + ', '.join(out)


values = set()
for m in mins:
    for f in ('color', 'grade'):
        v = m.get(f)
        if isinstance(v, str) and v:
            values.add(v)
    for f in ('tempChanges', 'commission', 'special'):
        for v in (m.get(f) or []):
            if isinstance(v, str) and v:
                values.add(v)
    for lic, arr in (m.get('sources') or {}).items():
        values.add(lic)
        for v in arr:
            if isinstance(v, str) and v:
                values.add(v.split('|')[0])

def source_en(v: str) -> str:
    """翻译获取途径里的特殊写法：
       「前跛行者|特殊事件」-> 「Limper (special event)」
       「【委托】大图书馆颜料师」-> 「[Commission] Great Library pigment master」
    """
    def tr(name: str) -> str:
        return EXTRA_EN.get(name) or m_names_en.get(name) or mineral_en.get(name) or name

    if '|' in v:
        head, tail = [x.strip() for x in v.split('|', 1)]
        t = SUFFIX_EN.get(tail, tail)
        return f'{tr(head)} ({t})'
    for pfx, pen in PREFIX_EN.items():
        if v.startswith(pfx):
            rest = v[len(pfx):]
            return pen + tr(rest)
    return tr(v)


out = {}
for v in sorted(values):
    if not re.search(r'[\u4e00-\u9fff]', v):
        continue
    row = {}
    # 英文
    if v in COLOR_EN:
        row['en'] = COLOR_EN[v]
    elif v in LIC_EN:
        row['en'] = LIC_EN[v]
    elif v in EXTRA_EN:
        row['en'] = EXTRA_EN[v]
    elif v in m_names_en and m_names_en[v]:
        row['en'] = m_names_en[v]
    elif '、' in v and all((m_names_en.get(x) or '').strip() for x in v.split('、')):
        # 「集市商人、考古学者、矿工代表」这种合并名，按段查表再拼
        row['en'] = ', '.join(m_names_en[x] for x in v.split('、'))
    elif '°F' in v:
        row['en'] = temp_en(v)
    elif v.endswith('级'):
        row['en'] = re.sub(r'^(\d+)\s*级$', r'Grade \1', v)
    elif '|' in v or any(v.startswith(p) for p in PREFIX_EN):
        row['en'] = source_en(v)
    # 繁体
    row['zh-Hant'] = LIC_HANT[v] if v in LIC_HANT else to_hant(v)
    if row:
        out[v] = row

OUT.write_text(json.dumps(out, ensure_ascii=False, indent=1, sort_keys=True) + '\n', encoding='utf-8')
no_en = [k for k, r in out.items() if not r.get('en')]
lines = [f'{OUT.name}: {len(out)} 条；缺英文 {len(no_en)} 条']
for k in no_en:
    lines.append('  缺 en: ' + k)
(PROJ / '_minerals_values.txt').write_text('\n'.join(lines), encoding='utf-8')
print(f'{OUT.name}: {len(out)} 条；缺英文 {len(no_en)} 条（详见 _minerals_values.txt）')
