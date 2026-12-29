# -*- coding: utf-8 -*-
"""生成商人页散装文本的多语言映射（src/data/merchants-values.json）。

结构：{ 中文原文: { en, zh-Hant, ja, ko, de, fr, es, ru, pt-BR } }

来源：
  1. 15 条商人描述里 12 条能从 localization.json 反查到 9 种语言
  2. 剩下 3 条（矿石收购商 / 奥利弗 / 灰衣来客）手写 9 种
  3. 其他散装中文（委托文本等）能反查就反查，否则只给繁中（其余回退中文）
"""
import json
import pathlib
import re

from zhconv import convert

PROJ = pathlib.Path(r'F:\wiki')
DATA = PROJ / 'src' / 'data'
OUT = DATA / 'merchants-values.json'

LANGS = ['en', 'zh-Hant', 'ja', 'ko', 'de', 'fr', 'es', 'ru', 'pt-BR']
FIX = {'爲': '為', '着': '著', '臺': '台', '裏': '裡', '衆': '眾',
       '祕': '秘', '巖': '岩', '蹟': '跡', '賬': '帳', '檯': '台'}
WRAPPERS = '\u201c\u201d"\u300c\u300d\u300e\u300f\u2018\u2019\''

# 这 4 条游戏里没有，手写 9 种
MANUAL = {
    # 内贼（2026-12-15 用户截图，locres /676DCA0848CFE3D29B8FF5ABA810CE32）
    "开尔文父子石化的员工，从公司管辖的矿工手里低价收走这些矿石，再转手卖给你——再自然不过的生意。\n这些矿石未经鉴定，甚至可能毫无价值。不过也可能藏有稀有的宝石。": {
        "en": "An employee of Kelvin & Son Petrochemical, who buys these ores at low prices from the company's miners and then sells them to you—a perfectly natural business.\nThese ores are unappraised and may even be worthless. But they might also contain rare gems.",
        "zh-Hant": "開爾文父子石化的員工，從公司管轄的礦工手裡低價收走這些礦石，再轉手賣給你——再自然不過的生意。\n這些礦石未經鑑定，甚至可能毫無價值。不過也可能藏有稀有的寶石。",
        "ja": "ケルビン父子石油化学の社員。会社の管轄下にいる鉱夫から鉱石を安く買い上げ、あなたに転売する。まったくありふれた商売だ。\n鉱石は未鑑定で、何の価値もないかもしれない。だが、珍しい宝石が隠れているかもしれない。",
        "ko": "켈빈 앤 선 석유화학의 직원으로, 회사 관할 광부들에게서 이 광석을 싸게 사들여 당신에게 되파는 건 지극히 자연스러운 장사다.\n이 광석들은 감정되지 않았으며, 심지어 가치가 없을 수도 있다. 하지만 희귀한 보석이 숨겨져 있을 수도 있다.",
        "de": "Ein Angestellter von Kelvin & Sohn Petrochemie kauft den Bergleuten des Unternehmens diese Erze günstig ab und verkauft sie an dich weiter. Ein ganz normales Geschäft.\nDie Erze sind ungeprüft und könnten wertlos sein. Sie könnten aber auch seltene Edelsteine enthalten.",
        "fr": "Employé de Kelvin & Fils Pétrochimie, il rachète ces minerais à bas prix aux mineurs qui travaillent sous l’autorité de la compagnie, puis vous les revend. Une affaire tout ce qu’il y a de plus naturel.\nCes minerais n’ont pas été identifiés. Ils pourraient ne rien valoir, tout comme ils pourraient renfermer des gemmes rares.",
        "es": "Empleado de Kelvin & Sons Petroquímica. Compra estas menas a bajo precio a los mineros que trabajan bajo el control de la empresa y luego te las revende. El negocio más natural del mundo.\nEstas menas no se han identificado. Podrían no valer nada, aunque también podrían esconder gemas raras.",
        "ru": "Сотрудник компании «Кельвин и сын — Петрохимия» дёшево скупает эту руду у шахтёров компании и перепродаёт её вам. Самая обычная сделка.\nРуду ещё не проверяли. Она может ничего не стоить, а может скрывать редкие самоцветы.",
        "pt-BR": "Um funcionário da Petroquímica Kelvin & Filho compra minério barato dos mineiros da companhia e o revende a você. Um negócio perfeitamente natural.\nOs minérios não foram avaliados e podem não valer nada. Mas também podem esconder gemas raras.",
    },
    # 梅森的新简介（2026-12-15 用户根据游戏内台词改；来源文本 /76BA1C96… 的官方九语言口径，缩成名词短语）
    '住在两个社区旁的工具商': {
        'en': 'A tool merchant who lives near the two neighbourhoods',
        'zh-Hant': '住在兩個社區旁的工具商',
        'ja': '二つの区画のそばに住む道具商',
        'ko': '두 동네 근처에 사는 도구 상인',
        'de': 'Ein Werkzeughändler, der neben den beiden Vierteln wohnt',
        'fr': 'Un marchand d’outils qui habite près des deux quartiers',
        'es': 'Un comerciante de herramientas que vive cerca de las dos comunidades',
        'ru': 'Торговец инструментами, живущий рядом с двумя общинами',
        'pt-BR': 'Um comerciante de ferramentas que mora perto dos dois bairros'},

    # 用户指认用「开尔文父子公司」（台词口径），不是 locres 人物介绍里的「开尔文父子石化」
    '开尔文父子公司的雇佣摄影师，对矿石中出现的异象很感兴趣。': {
        'en': 'A hired photographer for Kelvin & Son, very interested in anomalies appearing in ore.',
        'zh-Hant': '開爾文父子公司的僱用攝影師，對礦石中出現的異象很感興趣。',
        'ja': 'ケルビン父子社に雇われている写真家。鉱石に現れる異象に強い関心を抱いている。',
        'ko': '켈빈 앤 선에 고용된 사진사. 광석 속에서 나타나는 이상 현상에 관심이 많다.',
        'de': 'Ein angestellter Fotograf bei Kelvin & Sohn, der sich sehr für Anomalien in Erzen interessiert.',
        'fr': 'Photographe salarié chez Kelvin & Fils, très intéressé par les anomalies qui apparaissent dans le minerai.',
        'es': 'Fotógrafo contratado por Kelvin & Sons, muy interesado en las anomalías que aparecen en los minerales.',
        'ru': 'Наёмный фотограф компании «Кельвин и сын», интересуется аномалиями в руде.',
        'pt-BR': 'Fotógrafo contratado da Kelvin & Filho, muito interessado nas anomalias que aparecem no minério.'},
    '收购加工后的各种矿石，价格公道。': {
        'en': 'Buys various processed ores at a fair price.',
        'zh-Hant': '收購加工後的各種礦石，價格公道。',
        'ja': '加工後の各種鉱石を買い取る。価格は良心的。',
        'ko': '가공된 각종 광석을 산다. 값은 공정하다.',
        'de': 'Kauft verschiedene aufbereitete Erze zu fairen Preisen.',
        'fr': 'Achète divers minerais transformés à un prix honnête.',
        'es': 'Compra diversos minerales procesados a un precio justo.',
        'ru': 'Скупает различные обработанные руды по честной цене.',
        'pt-BR': 'Compra diversos minérios processados a um preço justo.'},
    '自称是这个城市里能提供信用的少数人。': {
        'en': 'Claims to be one of the few in this city who can still extend credit.',
        'zh-Hant': '自稱是這個城市裡能提供信用的少數人。',
        'ja': 'この街でまだ信用を提供できる数少ない一人だと自称している。',
        'ko': '이 도시에서 아직 신용을 제공할 수 있는 몇 안 되는 사람 중 하나라고 자처한다.',
        'de': 'Behauptet, einer der wenigen in dieser Stadt zu sein, die noch Kredit gewähren.',
        'fr': 'Se présente comme l’un des rares à pouvoir encore accorder du crédit dans cette ville.',
        'es': 'Dice ser una de las pocas personas de esta ciudad que aún puede ofrecer crédito.',
        'ru': 'Утверждает, что он один из немногих в этом городе, кто ещё может дать кредит.',
        'pt-BR': 'Diz ser uma das poucas pessoas nesta cidade que ainda podem conceder crédito.'},
    '姐姐在大图书馆的老同事。': {
        'en': "An old colleague of your sister's at the Great Library.",
        'zh-Hant': '姊姊在大圖書館的老同事。',
        'ja': '大図書館で姉と長く一緒に働いていた同僚。',
        'ko': '대도서관에서 히파티아와 오랫동안 함께 일한 동료.',
        'de': 'Ein alter Kollege deiner Schwester aus der Großen Bibliothek.',
        'fr': 'Un ancien collègue de votre sœur à la Grande Bibliothèque.',
        'es': 'Un antiguo colega de tu hermana en la Gran Biblioteca.',
        'ru': 'Давний коллега вашей сестры по Великой библиотеке.',
        'pt-BR': 'Um antigo colega da sua irmã na Grande Biblioteca.'},
    '前跛行者的徒弟。': {
        'en': "The former Limper's apprentice.",
        'zh-Hant': '前跛行者的徒弟。',
        'ja': '元跛行者の弟子。',
        'ko': '전직 절름발이의 제자.',
        'de': 'Der Lehrling des ehemaligen Hinkenden.',
        'fr': 'L’apprenti de l’ancien Boiteux.',
        'es': 'El aprendiz del antiguo Cojo.',
        'ru': 'Ученик бывшего хромоногого.',
        'pt-BR': 'O aprendiz do Ex-Manco.'},
    # 神秘商人在游戏里不说话、只会「……」，来源页只写一句来历（2026-12-15 用户截图更新，locres /0082A189…）
    '来历不明的矿石商人。': {
        'en': 'An ore merchant of unknown origin.',
        'zh-Hant': '來歷不明的礦石商人。',
        'ja': '素性の知れない鉱石商人。',
        'ko': '내력을 알 수 없는 광석 상인.',
        'de': 'Ein Erzhändler unbekannter Herkunft.',
        'fr': "Un marchand de minerai d'origine inconnue.",
        'es': 'Comerciante de minerales. Se desconoce su procedencia.',
        'ru': 'Торговец рудой, о происхождении которого ничего не известно.',
        'pt-BR': 'Um comerciante de minério de origem desconhecida.'},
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


def loc_all(v: str):
    row = zh_index.get(norm(v))
    if not row:
        return None
    out = {}
    for L in LANGS:
        t = norm(row.get(L) or '') if L != 'zh-Hant' else (row.get('zh-Hant') or '')
        t = re.sub(r'<[^>]*>', '', t).strip()
        if not t:
            return None
        out[L] = t
    return out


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
    if re.search(r'[\u3040-\u30ff]', v):
        continue
    if '/' in v and '，' not in v and '。' not in v:
        continue
    if v in MANUAL:
        out[v] = dict(MANUAL[v])
        continue
    got = loc_all(v)
    if got:
        out[v] = got
    else:
        # 只给繁中，其余语言在组件里回退中文
        out[v] = {'zh-Hant': to_hant(v)}

OUT.write_text(json.dumps(out, ensure_ascii=False, indent=1, sort_keys=True) + '\n', encoding='utf-8')

lines = [f'{OUT.name}: {len(out)} 条']
for L in LANGS:
    n = sum(1 for r in out.values() if r.get(L))
    lines.append(f'  {L:8s} 有值 {n}')
(PROJ / '_merchants_values.txt').write_text('\n'.join(lines), encoding='utf-8')
print('done')
