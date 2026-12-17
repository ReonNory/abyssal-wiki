# -*- coding: utf-8 -*-
"""生成矿物页「散装文本」的多语言映射（src/data/minerals-values.json）。

覆盖以中文直接存在数据里的字段：颜色、温度变化、获取途径的商人名、执照短名、等级。

优先级：
  1. 从 localization.json 按中文原文反查（颜色词、矿物名、商人名、崩解/分解 都有官方译名）
  2. 规则翻译（温度变化：`{温度}°F: {属性} → {值}`）
  3. 手写表（「韧性」「物理效率」locres 里没有单独词条；几个获取途径的别名）

输出：{ 原文: { en, zh-Hant, ja, ko, de, fr, es, ru, pt-BR } }
"""
import json
import re
import pathlib

from zhconv import convert

PROJ = pathlib.Path(r'F:\wiki')
DATA = PROJ / 'src' / 'data'
OUT = DATA / 'minerals-values.json'

LANGS = ['en', 'zh-Hant', 'ja', 'ko', 'de', 'fr', 'es', 'ru', 'pt-BR']

FIX = {'爲': '為', '着': '著', '臺': '台', '裏': '裡', '衆': '眾',
       '祕': '秘', '巖': '岩', '蹟': '跡', '賬': '帳', '檯': '台'}

# locres 里没有单独词条的两个属性名（其余从 locres 取）
ATTR_NAME = {
    '硬度': {'en': 'Hardness', 'zh-Hant': '硬度', 'ja': '硬度', 'ko': '경도',
             'de': 'Härte', 'fr': 'dureté', 'es': 'dureza', 'ru': 'твёрдость', 'pt-BR': 'dureza'},
    '韧性': {'en': 'Toughness', 'zh-Hant': '韌性', 'ja': '靭性', 'ko': '인성',
             'de': 'Zähigkeit', 'fr': 'ténacité', 'es': 'tenacidad', 'ru': 'вязкость', 'pt-BR': 'tenacidade'},
    '物理效率': {'en': 'Physical efficiency', 'zh-Hant': '物理效率', 'ja': '物理効率', 'ko': '물리 효율',
                 'de': 'physische Effizienz', 'fr': 'efficacité physique', 'es': 'eficiencia física',
                 'ru': 'физическая эффективность', 'pt-BR': 'eficiência física'},
}
ATTR_FALLBACK = {  # 崩解 / 分解 locres 里有，取不到时用这个
    '崩解': {'en': 'Disintegrates', 'zh-Hant': '崩解', 'ja': '崩壊', 'ko': '붕괴',
             'de': 'Zerfall', 'fr': 'désintégration', 'es': 'desintegración', 'ru': 'распад', 'pt-BR': 'desintegração'},
    '分解': {'en': 'Decomposes', 'zh-Hant': '分解', 'ja': '分解', 'ko': '분해',
             'de': 'Zersetzung', 'fr': 'décomposition', 'es': 'descomposición', 'ru': 'разложение', 'pt-BR': 'decomposição'},
}

# 获取途径里的分类标记
PREFIX_MARK = ['【事件】', '【委托】', '【加热】', '【放置】', '【石碑】']
PREFIX_NAME = {
    '【事件】': {'en': '[Event]', 'zh-Hant': '【事件】', 'ja': '【イベント】', 'ko': '[이벤트]',
                 'de': '[Ereignis]', 'fr': '[Événement]', 'es': '[Evento]', 'ru': '[Событие]', 'pt-BR': '[Evento]'},
    '【委托】': {'en': '[Commission]', 'zh-Hant': '【委託】', 'ja': '【依頼】', 'ko': '[의뢰]',
                 'de': '[Auftrag]', 'fr': '[Commande]', 'es': '[Encargo]', 'ru': '[Заказ]', 'pt-BR': '[Encomenda]'},
    '【加热】': {'en': '[Heating]', 'zh-Hant': '【加熱】', 'ja': '【加熱】', 'ko': '[가열]',
                 'de': '[Erhitzen]', 'fr': '[Chauffage]', 'es': '[Calentamiento]', 'ru': '[Нагрев]', 'pt-BR': '[Aquecimento]'},
    '【放置】': {'en': '[Placement]', 'zh-Hant': '【放置】', 'ja': '【設置】', 'ko': '[배치]',
                 'de': '[Aufstellung]', 'fr': '[Placement]', 'es': '[Colocación]', 'ru': '[Размещение]', 'pt-BR': '[Colocação]'},
    '【石碑】': {'en': '[Stele]', 'zh-Hant': '【石碑】', 'ja': '【石碑】', 'ko': '[석비]',
                 'de': '[Stele]', 'fr': '[Stèle]', 'es': '[Estela]', 'ru': '[Стела]', 'pt-BR': '[Estela]'},
}
SUFFIX_NAME = {
    '特殊事件': {'en': 'special event', 'zh-Hant': '特殊事件', 'ja': '特殊イベント', 'ko': '특수 이벤트',
                 'de': 'besonderes Ereignis', 'fr': 'événement spécial', 'es': 'evento especial',
                 'ru': 'особое событие', 'pt-BR': 'evento especial'},
    '特殊委托': {'en': 'special commission', 'zh-Hant': '特殊委託', 'ja': '特殊依頼', 'ko': '특수 의뢰',
                 'de': 'besonderer Auftrag', 'fr': 'commande spéciale', 'es': 'encargo especial',
                 'ru': 'особый заказ', 'pt-BR': 'encomenda especial'},
    '内场/外场/特邀场': {'en': 'main hall / outer hall / invitation-only', 'zh-Hant': '內場/外場/特邀場',
                        'ja': '内場/外場/招待限定', 'ko': '내부/외부/초대 전용',
                        'de': 'Innenbereich / Außenbereich / nur mit Einladung',
                        'fr': 'salle intérieure / salle extérieure / sur invitation',
                        'es': 'sala interior / sala exterior / solo por invitación',
                        'ru': 'внутренний зал / внешний зал / только по приглашению',
                        'pt-BR': 'sala interna / sala externa / somente por convite'},
    '内场/特邀场': {'en': 'main hall / invitation-only', 'zh-Hant': '內場/特邀場',
                    'ja': '内場/招待限定', 'ko': '내부/초대 전용',
                    'de': 'Innenbereich / nur mit Einladung', 'fr': 'salle intérieure / sur invitation',
                    'es': 'sala interior / solo por invitación', 'ru': 'внутренний зал / только по приглашению',
                    'pt-BR': 'sala interna / somente por convite'},
    '特邀场': {'en': 'invitation-only', 'zh-Hant': '特邀場', 'ja': '招待限定', 'ko': '초대 전용',
               'de': 'nur mit Einladung', 'fr': 'sur invitation', 'es': 'solo por invitación',
               'ru': 'только по приглашению', 'pt-BR': 'somente por convite'},
}

# 不在商人表里的名称（官方译名，取自 locres）
EXTRA = {
    '神秘商人': {'en': 'Mystery Merchant', 'zh-Hant': '神秘商人', 'ja': '謎の商人', 'ko': '신비한 상인',
                 'de': 'Geheimnisvoller Händler', 'fr': 'Marchand mystérieux', 'es': 'Comerciante misterioso',
                 'ru': 'Таинственный торговец', 'pt-BR': 'Comerciante Misterioso'},
    '放贷人': {'en': 'Moneylender', 'zh-Hant': '放貸人', 'ja': '貸金業者', 'ko': '대출업자',
               'de': 'Geldverleiher', 'fr': 'Prêteur', 'es': 'Prestamista',
               'ru': 'Ростовщик', 'pt-BR': 'Agiota'},
    '拍卖行': {'en': 'Auction house', 'zh-Hant': '拍賣行', 'ja': 'オークション会場', 'ko': '경매장',
               'de': 'Auktionshaus', 'fr': 'Salle des ventes', 'es': 'Casa de subastas',
               'ru': 'Аукционный дом', 'pt-BR': 'Casa de leilões'},
    '前跛行者': {'en': 'Limper', 'zh-Hant': '前跛行者', 'ja': '元跛行者', 'ko': '전직 절름발이',
                 'de': 'ehemaliger Hinkender', 'fr': 'ancien Boiteux', 'es': 'antiguo Cojo',
                 'ru': 'бывший хромоногий', 'pt-BR': 'Ex-Manco'},
    # 2026-12-17：红/蓝宝石委托单上的委托人（游戏台词里的「上师」，莱因霍尔德的朋友）
    '上师': {'en': 'the Master', 'zh-Hant': '上師', 'ja': 'お師匠', 'ko': '스승님',
             'de': 'Meister', 'fr': 'Maître', 'es': 'Maestro', 'ru': 'Наставник', 'pt-BR': 'Mestre'},
    '催化石碑': {'en': 'Catalyst Stele', 'zh-Hant': '催化石碑', 'ja': '触媒の石碑', 'ko': '촉매 석비',
                 'de': 'Katalysator-Stele', 'fr': 'Stèle de catalyse', 'es': 'Estela de catálisis',
                 'ru': 'Стела катализа', 'pt-BR': 'Estela de Catálise'},
    '金属立方': {'en': 'Metal Cube', 'zh-Hant': '金屬立方', 'ja': '金属立方体', 'ko': '금속 입방체',
                 'de': 'Metallwürfel', 'fr': 'Cube de métal', 'es': 'Cubo de metal',
                 'ru': 'Металлический куб', 'pt-BR': 'Cubo de Metal'},
    '坠落的金属块': {'en': 'Fallen Metal Chunk', 'zh-Hant': '墜落的金屬塊', 'ja': '落下した金属塊',
                     'ko': '떨어진 금속 덩어리', 'de': 'gefallener Metallbrocken', 'fr': 'Bloc de métal tombé',
                     'es': 'Trozo de metal caído', 'ru': 'Упавший кусок металла', 'pt-BR': 'Pedaço de Metal Caído'},
}

LIC_SHORT = {
    '铜执照': {'en': 'Copper', 'zh-Hant': '銅', 'ja': '銅', 'ko': '동', 'de': 'Kupfer', 'fr': 'Cuivre', 'es': 'Cobre', 'ru': 'Медь', 'pt-BR': 'Cobre'},
    '银执照': {'en': 'Silver', 'zh-Hant': '銀', 'ja': '銀', 'ko': '은', 'de': 'Silber', 'fr': 'Argent', 'es': 'Plata', 'ru': 'Серебро', 'pt-BR': 'Prata'},
    '金执照': {'en': 'Gold', 'zh-Hant': '金', 'ja': '金', 'ko': '금', 'de': 'Gold', 'fr': 'Or', 'es': 'Oro', 'ru': 'Золото', 'pt-BR': 'Ouro'},
    '水晶执照': {'en': 'Crystal', 'zh-Hant': '水晶', 'ja': '水晶', 'ko': '수정', 'de': 'Kristall', 'fr': 'Cristal', 'es': 'Cristal', 'ru': 'Кристалл', 'pt-BR': 'Cristal'},
    '祖母绿执照': {'en': 'Emerald', 'zh-Hant': '祖母綠', 'ja': 'エメラルド', 'ko': '에메랄드', 'de': 'Smaragd', 'fr': 'Émeraude', 'es': 'Esmeralda', 'ru': 'Изумруд', 'pt-BR': 'Esmeralda'},
    '蓝宝石执照': {'en': 'Sapphire', 'zh-Hant': '藍寶石', 'ja': 'サファイア', 'ko': '사파이어', 'de': 'Saphir', 'fr': 'Saphir', 'es': 'Zafiro', 'ru': 'Сапфир', 'pt-BR': 'Safira'},
    '红宝石执照': {'en': 'Ruby', 'zh-Hant': '紅寶石', 'ja': 'ルビー', 'ko': '루비', 'de': 'Rubin', 'fr': 'Rubis', 'es': 'Rubí', 'ru': 'Рубин', 'pt-BR': 'Rubi'},
    '钻石执照': {'en': 'Diamond', 'zh-Hant': '鑽石', 'ja': 'ダイヤモンド', 'ko': '다이아몬드', 'de': 'Diamant', 'fr': 'Diamant', 'es': 'Diamante', 'ru': 'Алмаз', 'pt-BR': 'Diamante'},
    '大师执照': {'en': 'Master', 'zh-Hant': '大師', 'ja': 'マスター', 'ko': '마스터', 'de': 'Meister', 'fr': 'Maître', 'es': 'Maestro', 'ru': 'Мастер', 'pt-BR': 'Mestre'},
}


def to_hant(s: str) -> str:
    out = convert(s, 'zh-hant')
    for a, b in FIX.items():
        out = out.replace(a, b)
    return out


loc = json.loads((DATA / 'localization.json').read_text(encoding='utf-8'))
mins = json.loads((DATA / 'minerals.json').read_text(encoding='utf-8'))
mi18n = json.loads((DATA / 'minerals-i18n.json').read_text(encoding='utf-8'))
merchants = json.loads((DATA / 'merchants.json').read_text(encoding='utf-8'))

zh_index = {}
for v in loc.values():
    z = re.sub(r'<[^>]*>', '', (v.get('zh') or '')).strip()
    if z:
        zh_index.setdefault(z, v)

mineral_en = {}
for m in mi18n['minerals']:
    en = (m.get('names') or {}).get('en')
    if m.get('zh') and en:
        mineral_en[m['zh']] = en

m_names = {}
for m in merchants['items']:
    if m.get('names'):
        m_names[m['zh']] = m['names']


def loc_all(zh: str):
    """按中文原文反查 9 语言；任一种缺就整条放弃（避免混搭）。"""
    row = zh_index.get(zh)
    if not row:
        return None
    out = {}
    for L in LANGS:
        v = re.sub(r'<[^>]*>', '', (row.get(L) or '')).strip()
        if not v:
            return None
        out[L] = v
    return out


def name_all(zh: str) -> dict:
    """名称类的多语言：手写表 > 商人名 > locres > 矿物名。"""
    for tbl in (EXTRA, LIC_SHORT, ATTR_NAME, ATTR_FALLBACK, SUFFIX_NAME):
        if zh in tbl:
            return dict(tbl[zh])
    if zh in m_names:
        return dict(m_names[zh])
    got = loc_all(zh)
    if got:
        return got
    if zh in mineral_en:
        return {L: mineral_en[zh] for L in LANGS}
    # 兜底：繁中转换，其他语言留中文
    return {L: (to_hant(zh) if L == 'zh-Hant' else zh) for L in LANGS}


def temp_all(t: str):
    """「1200°F：韧性变为 1」-> 各语言。"""
    mm = re.match(r'^(\d+)°F[：:]\s*(.+)$', t)
    if not mm:
        return None
    deg, rest = mm.groups()
    parts = [p.strip() for p in re.split(r'[；;]', rest) if p.strip()]
    result = {L: [] for L in LANGS}
    for p in parts:
        m2 = re.match(r'^(硬度|韧性|物理效率)变为\s*(\S+)$', p)
        if m2:
            attr = name_all(m2.group(1))
            for L in LANGS:
                result[L].append(f'{attr[L]} → {m2.group(2)}')
            continue
        m2 = re.match(r'^转化为\s*(\S+)$', p)
        if m2:
            nm = name_all(m2.group(1))
            turn = {'en': 'Turns into', 'zh-Hant': '轉化為', 'ja': '変化：', 'ko': '변화:',
                    'de': 'wird zu', 'fr': 'devient', 'es': 'se convierte en', 'ru': 'превращается в', 'pt-BR': 'transforma-se em'}
            for L in LANGS:
                result[L].append(f'{turn[L]} {nm[L]}')
            continue
        got = name_all(p)
        for L in LANGS:
            result[L].append(got[L])
    return {L: f'{deg}°F: ' + ', '.join(result[L]) for L in LANGS}


def source_all(v: str):
    """获取途径的特殊写法。"""
    if '|' in v:
        head, tail = [x.strip() for x in v.split('|', 1)]
        h = name_all(head)
        t = SUFFIX_NAME.get(tail)
        if not t:
            t = {L: tail for L in LANGS}
        return {L: f'{h[L]} ({t[L]})' for L in LANGS}
    for pfx in PREFIX_MARK:
        if v.startswith(pfx):
            rest = v[len(pfx):]
            r = name_all(rest)
            return {L: f'{PREFIX_NAME[pfx][L]} {r[L]}' for L in LANGS}
    return name_all(v)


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

out = {}
for v in sorted(values):
    if not re.search(r'[\u4e00-\u9fff]', v):
        continue
    if v.endswith('级'):
        num = re.sub(r'^(\d+)\s*级$', r'\1', v)
        out[v] = {'en': f'Grade {num}', 'zh-Hant': f'{num} 級', 'ja': f'グレード {num}',
                  'ko': f'{num}등급', 'de': f'Grad {num}', 'fr': f'Grade {num}',
                  'es': f'Grado {num}', 'ru': f'Класс {num}', 'pt-BR': f'Grau {num}'}
        continue
    if '°F' in v:
        got = temp_all(v)
        if got:
            out[v] = got
            continue
    if '|' in v or any(v.startswith(p) for p in PREFIX_MARK):
        out[v] = source_all(v)
        continue
    out[v] = name_all(v)

OUT.write_text(json.dumps(out, ensure_ascii=False, indent=1, sort_keys=True) + '\n', encoding='utf-8')

# 检查：每种语言有多少条还是中文原样（说明没翻）
lines = [f'{OUT.name}: {len(out)} 条']
for L in LANGS:
    n = sum(1 for r in out.values() if r.get(L) == r.get('en') and L != 'en')
    lines.append(f'  {L:8s} 与英文相同 {n} 条（同名/未译）')
(PROJ / '_minerals_values.txt').write_text('\n'.join(lines), encoding='utf-8')
print('done')
