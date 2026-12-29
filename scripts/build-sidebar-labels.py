# -*- coding: utf-8 -*-
"""生成侧边栏标签的多语言映射（src/data/sidebar-labels.json）。

侧边栏写在 astro.config.mjs 里，只有部分手写了 translations。这里把每个 label 的
9 种语言一次性算出来，由 astro.config.mjs 的 withHant() 统一套上去。

取词优先级：
  1. 商人的名字取 merchants.json 的 names（游戏官方译名，9 语言全）
  2. 矿物分类取 minerals-i18n.json 的 categories
  3. 其余标签查 localization.json
  4. 都查不到：繁中用 zhconv 转，其他语言留空（组件回退中文）
"""
import json
import re
import pathlib

from zhconv import convert

PROJ = pathlib.Path(r'F:\wiki')
DATA = PROJ / 'src' / 'data'
CFG = PROJ / 'astro.config.mjs'
OUT = DATA / 'sidebar-labels.json'

LANGS = ['en', 'zh-Hant', 'ja', 'ko', 'de', 'fr', 'es', 'ru', 'pt-BR']
FIX = {'爲': '為', '着': '著', '臺': '台', '裏': '裡', '衆': '眾',
       '祕': '秘', '巖': '岩', '蹟': '跡', '賬': '帳', '檯': '台'}


def to_hant(s: str) -> str:
    out = convert(s, 'zh-hant')
    for a, b in FIX.items():
        out = out.replace(a, b)
    return out


loc = json.loads((DATA / 'localization.json').read_text(encoding='utf-8'))
zh_index = {}
for v in loc.values():
    z = re.sub(r'<[^>]*>', '', (v.get('zh') or '')).strip()
    if z:
        zh_index.setdefault(z, v)

merchants = json.loads((DATA / 'merchants.json').read_text(encoding='utf-8'))
m_names = {m['zh']: (m.get('names') or {}) for m in merchants['items'] if m.get('names')}
mi18n = json.loads((DATA / 'minerals-i18n.json').read_text(encoding='utf-8'))
cats = mi18n.get('categories') or {}

# 界面词（locres 里查不到，手写 7 种非中文语言）
UI_LABELS = {
    '珠宝匠常识': {'en': "Lapidary's Lore", 'ja': 'ラピダリーの心得', 'ko': '보석공 지식', 'de': 'Juwelierwissen',
                   'fr': 'Savoir du lapidaire', 'es': 'Saber del lapidario', 'ru': 'Знания ювелира', 'pt-BR': 'Saber do Lapidário'},
    '矿物属性': {'en': 'Mineral properties', 'ja': '鉱物属性', 'ko': '광물 속성', 'de': 'Mineraleigenschaften',
                 'fr': 'Propriétés des minéraux', 'es': 'Propiedades de los minerales', 'ru': 'Свойства минералов', 'pt-BR': 'Propriedades dos minerais'},
    '其他知识': {'en': 'Miscellanea', 'ja': 'その他の知識', 'ko': '그 밖의 지식', 'de': 'Sonstiges Wissen',
                 'fr': 'Autres connaissances', 'es': 'Otros conocimientos', 'ru': 'Прочие знания', 'pt-BR': 'Outros conhecimentos'},
    # 杂项筐（原「设定整理」）：locres 里没有，手写
    '杂项': {'en': 'Miscellany', 'ja': 'その他', 'ko': '기타', 'de': 'Sonstiges',
             'fr': 'Divers', 'es': 'Varios', 'ru': 'Разное', 'pt-BR': 'Diversos'},
    '刻面加工': {'en': 'Faceting', 'ja': 'ファセット加工', 'ko': '패싯 가공', 'de': 'Facettieren',
                 'fr': 'Facettage', 'es': 'Facetado', 'ru': 'Огранка', 'pt-BR': 'Facetamento'},
    '成就': {'en': 'Achievements', 'ja': '実績', 'ko': '업적', 'de': 'Erfolge',
             'fr': 'Succès', 'es': 'Logros', 'ru': 'Достижения', 'pt-BR': 'Conquistas'},
    '更新日志': {'en': 'Changelog', 'ja': '更新履歴', 'ko': '업데이트 내역', 'de': 'Änderungsprotokoll',
                 'fr': 'Journal des modifications', 'es': 'Registro de cambios', 'ru': 'Список изменений', 'pt-BR': 'Registro de alterações'},
    # 货源组的顶层名与「其他客人」子组：locres 里没有对应词条，之前只有繁中，外文页一直显示中文
    '货源': {'en': 'Sources', 'ja': '入手先', 'ko': '입수처', 'de': 'Bezugsquellen',
             'fr': 'Sources', 'es': 'Fuentes', 'ru': 'Источники', 'pt-BR': 'Fontes'},
    '其他客人': {'en': 'Other guests', 'ja': 'その他の客', 'ko': '기타 손님', 'de': 'Weitere Gäste',
                 'fr': 'Autres visiteurs', 'es': 'Otros visitantes', 'ru': 'Прочие гости', 'pt-BR': 'Outros visitantes'},
    # 2026-12-15 新增两本书/两个顶层条目（「工具」的 ja 用游戏官方「道具」）
    '工具': {'en': 'Tools', 'ja': '道具', 'ko': '도구', 'de': 'Werkzeuge',
             'fr': 'Outils', 'es': 'Herramientas', 'ru': 'Инструменты', 'pt-BR': 'Ferramentas'},
    '剧情与文本': {'en': 'Story & Texts', 'ja': 'ストーリーとテキスト', 'ko': '스토리와 텍스트', 'de': 'Geschichte & Texte',
                   'fr': 'Histoire et textes', 'es': 'Historia y textos', 'ru': 'Сюжет и тексты', 'pt-BR': 'História e Textos'},
    '法顿霍姆记事': {'en': 'Fathomholm Chronicle', 'ja': 'ファゾムホルム年代記', 'ko': '패덤홀름 연대기', 'de': 'Fathomholm-Chronik',
                     'fr': 'Chronique de Fathomholm', 'es': 'Crónica de Fathomholm', 'ru': 'Хроника Фатомхольма', 'pt-BR': 'Crônica de Fathomholm'},
    '常见问题': {'en': 'FAQ', 'ja': 'よくある質問', 'ko': '자주 묻는 질문', 'de': 'Häufige Fragen',
                 'fr': 'Questions fréquentes', 'es': 'Preguntas frecuentes', 'ru': 'Частые вопросы', 'pt-BR': 'Perguntas frequentes'},
}

# 从 astro.config.mjs 里抓所有字面量 label
src = CFG.read_text(encoding='utf-8')
labels = []
for m in re.finditer(r"label:\s*'([^']+)'", src):
    t = m.group(1)
    if t not in labels:
        labels.append(t)
# 矿物分类的 label 是运行时生成的（label: c.zh），单独补
for zh in cats:
    if zh not in labels:
        labels.append(zh)

result = {}
stats = {'merchant': 0, 'category': 0, 'ui': 0, 'locres': 0, 'convert': 0}
for zh in labels:
    row = {}
    if zh in m_names and m_names[zh].get('en'):
        row = {L: m_names[zh].get(L) for L in LANGS if m_names[zh].get(L)}
        stats['merchant'] += 1
    elif (cats.get(zh) or {}).get('en'):
        row = {L: cats[zh].get(L) for L in LANGS if cats[zh].get(L)}
        stats['category'] += 1
    elif zh in UI_LABELS:
        row = dict(UI_LABELS[zh])
        row['zh-Hant'] = to_hant(zh)
        stats['ui'] += 1
    else:
        src_row = zh_index.get(zh)
        if src_row:
            for L in LANGS:
                v = re.sub(r'<[^>]*>', '', (src_row.get(L) or '')).strip()
                if v:
                    row[L] = v
            if row:
                stats['locres'] += 1
        if not row:
            row = {'zh-Hant': to_hant(zh)}
            stats['convert'] += 1
    result[zh] = row

OUT.write_text(json.dumps(result, ensure_ascii=False, indent=1, sort_keys=True) + '\n', encoding='utf-8')

lines = [f'共 {len(labels)} 个 label -> {OUT.name}',
         f"  商人名 {stats['merchant']}，矿物分类 {stats['category']}，界面词 {stats['ui']}，本地化 {stats['locres']}，仅转换 {stats['convert']}",
         '']
for L in LANGS:
    n = sum(1 for r in result.values() if r.get(L))
    lines.append(f'  {L:8s} 有值 {n}/{len(labels)}')
lines.append('')
lines.append('只有繁体、其他语言缺的:')
for zh, r in result.items():
    if len(r) < 3:
        lines.append(f'  {zh} -> {list(r.keys())}')
(PROJ / '_sidebar_labels.txt').write_text('\n'.join(lines), encoding='utf-8')
print('done')
