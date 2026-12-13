# -*- coding: utf-8 -*-
"""生成成就页的多语言版本（src/content/docs/<lang>/achievements.md）。

关键发现（2026-12-13 深夜）：成就名和条件虽然「没有归属关系」，但**用中文原文反查
localization.json 能全部命中**，所以不需要手翻，也不用去 Steam 抓（Steam 页面只渲染
出 26/31 条，反而更少）。

做法：以中文 achievements.md 为模板，把表格里的「成就名 / 条件」和剧情卡片的
data-name / data-desc 替换成目标语言，其余结构（HTML、CSS、JS）原样保留。
"""
import json
import pathlib
import re

PROJ = pathlib.Path(r'F:\wiki')
DOCS = PROJ / 'src' / 'content' / 'docs'
SRC = DOCS / 'achievements.md'
DATA = PROJ / 'src' / 'data'

LANGS = ['en', 'zh-Hant', 'ja', 'ko', 'de', 'fr', 'es', 'ru', 'pt-BR']
# 站点 locale -> localization.json 的字段
LOC_KEY = {'en': 'en', 'zh-Hant': 'zh-Hant', 'ja': 'ja', 'ko': 'ko', 'de': 'de',
           'fr': 'fr', 'es': 'es', 'ru': 'ru', 'pt-BR': 'pt-BR'}
TITLE_KEY = {'en': 'Achievements', 'zh-Hant': '成就', 'ja': '実績', 'ko': '업적',
             'de': 'Erfolge', 'fr': 'Succès', 'es': 'Logros', 'ru': 'Достижения',
             'pt-BR': 'Conquistas'}

loc = json.loads((DATA / 'localization.json').read_text(encoding='utf-8'))

# 手写补丁：这些条件是我们对成就的转述，locres 里没有；两个成就名 Steam 上是别的写法
MANUAL = {
    'en': {
        # 页面框架
        '游戏的成就列表，共 31 项。': 'The game’s achievement list, 31 in total.',
        '游戏共有 **31 项成就**，分为四组。': 'The game has **31 achievements**, in four groups.',
        '入门与执照（10）': 'Getting Started & Licences (10)',
        '制作与挑战（8）': 'Crafting & Challenges (8)',
        '收集与经营（9）': 'Collection & Shopkeeping (9)',
        '剧情（4）': 'Story (4)',
        '成就': 'Achievement',
        '条件': 'Condition',
        '你确定要看吗？': 'Are you sure you want to see this?',
        '是': 'Yes',
        '否': 'No',
        '关闭': 'Close',
        # 我们转述的条件
        '矿物图鉴完成度达到 30%': 'Mineral codex completion reaches 30%',
        '矿物图鉴完成度达到 60%': 'Mineral codex completion reaches 60%',
        '持有 200000 存款': 'Hold 200,000 in savings',
        '持有 2000000 存款': 'Hold 2,000,000 in savings',
        '将一个矿石的破损度降为 0': "Reduce an ore's damage to 0",
        '取出一块无杂质的磷叶石': 'Extract an impurity-free phosphophyllite',
        '完成结局 1': 'Complete ending 1',
        '完成结局 2': 'Complete ending 2',
        '留巧手册': 'Craft Preserved',
        '有贷无患': 'Ready for a Rainy Day',
    },
    'zh-Hant': {
        '游戏的成就列表，共 31 项。': '遊戲的成就列表，共 31 項。',
        '游戏共有 **31 项成就**，分为四组。': '遊戲共有 **31 項成就**，分為四組。',
        '入门与执照（10）': '入門與執照（10）',
        '制作与挑战（8）': '製作與挑戰（8）',
        '收集与经营（9）': '收集與經營（9）',
        '剧情（4）': '劇情（4）',
        '成就': '成就',
        '条件': '條件',
        '你确定要看吗？': '你確定要看嗎？',
        '是': '是',
        '否': '否',
        '关闭': '關閉',
        '矿物图鉴完成度达到 30%': '礦物圖鑑完成度達到 30%',
        '矿物图鉴完成度达到 60%': '礦物圖鑑完成度達到 60%',
        '持有 200000 存款': '持有 200000 存款',
        '持有 2000000 存款': '持有 2000000 存款',
        '将一个矿石的破损度降为 0': '將一個礦石的破損度降為 0',
        '取出一块无杂质的磷叶石': '取出一塊無雜質的磷葉石',
        '完成结局 1': '完成結局 1',
        '完成结局 2': '完成結局 2',
        '留巧手册': '留巧於冊',
        '有贷无患': '有貸無患',
    },
    'ja': {
        '游戏的成就列表，共 31 项。': 'ゲームの実績一覧、全 31 項目。',
        '游戏共有 **31 项成就**，分为四组。': 'ゲームには **31 個の実績**があり、四つの組に分かれています。',
        '入门与执照（10）': '導入とライセンス（10）',
        '制作与挑战（8）': '製作と挑戦（8）',
        '收集与经营（9）': '収集と経営（9）',
        '剧情（4）': 'ストーリー（4）',
        '成就': '実績',
        '条件': '条件',
        '你确定要看吗？': '本当に見ますか？',
        '是': 'はい',
        '否': 'いいえ',
        '关闭': '閉じる',
        '矿物图鉴完成度达到 30%': '鉱物図鑑の完成度が 30% に達する',
        '矿物图鉴完成度达到 60%': '鉱物図鑑の完成度が 60% に達する',
        '持有 200000 存款': '預金を 200000 保有する',
        '持有 2000000 存款': '預金を 2000000 保有する',
        '将一个矿石的破损度降为 0': '鉱石の損傷度を 0 にする',
        '取出一块无杂质的磷叶石': '不純物のないリン葉石を取り出す',
        '完成结局 1': 'エンディング 1 を迎える',
        '完成结局 2': 'エンディング 2 を迎える',
        '留巧手册': '留巧於冊',
        '有贷无患': '有貸無患',
    },
    'ko': {
        '游戏的成就列表，共 31 项。': '게임 업적 목록, 총 31개.',
        '游戏共有 **31 项成就**，分为四组。': '게임에는 **31개의 업적**이 있으며 네 묶음으로 나뉩니다.',
        '入门与执照（10）': '입문과 면허（10）',
        '制作与挑战（8）': '제작과 도전（8）',
        '收集与经营（9）': '수집과 경영（9）',
        '剧情（4）': '스토리（4）',
        '成就': '업적',
        '条件': '조건',
        '你确定要看吗？': '정말 보시겠습니까?',
        '是': '예', '否': '아니요', '关闭': '닫기',
        '矿物图鉴完成度达到 30%': '광물 도감 완성도 30% 달성',
        '矿物图鉴完成度达到 60%': '광물 도감 완성도 60% 달성',
        '持有 200000 存款': '예금 200000 보유',
        '持有 2000000 存款': '예금 2000000 보유',
        '将一个矿石的破损度降为 0': '광석의 손상도를 0으로 만들기',
        '取出一块无杂质的磷叶石': '불순물 없는 인엽석 캐내기',
        '完成结局 1': '엔딩 1 달성',
        '完成结局 2': '엔딩 2 달성',
        '留巧手册': '솜씨를 기록하다',
        '有贷无患': '빚이 있어도 걱정 없음',
    },
    'de': {
        '游戏的成就列表，共 31 项。': 'Die Erfolgsliste des Spiels, insgesamt 31.',
        '游戏共有 **31 项成就**，分为四组。': 'Das Spiel hat **31 Erfolge**, in vier Gruppen.',
        '入门与执照（10）': 'Einstieg & Lizenzen（10）',
        '制作与挑战（8）': 'Fertigung & Herausforderungen（8）',
        '收集与经营（9）': 'Sammlung & Geschäft（9）',
        '剧情（4）': 'Handlung（4）',
        '成就': 'Erfolg',
        '条件': 'Bedingung',
        '你确定要看吗？': 'Wirklich ansehen?',
        '是': 'Ja', '否': 'Nein', '关闭': 'Schließen',
        '矿物图鉴完成度达到 30%': 'Mineralienkodex zu 30 % vollständig',
        '矿物图鉴完成度达到 60%': 'Mineralienkodex zu 60 % vollständig',
        '持有 200000 存款': '200000 Ersparnisse halten',
        '持有 2000000 存款': '2000000 Ersparnisse halten',
        '将一个矿石的破损度降为 0': 'Schaden eines Erzes auf 0 bringen',
        '取出一块无杂质的磷叶石': 'Einen reinen Phosphophyllit bergen',
        '完成结局 1': 'Ende 1 erreichen',
        '完成结局 2': 'Ende 2 erreichen',
        '留巧手册': 'Handwerk für die Ewigkeit',
        '有贷无患': 'Schulden, aber abgesichert',
    },
    'fr': {
        '游戏的成就列表，共 31 项。': 'La liste des succès du jeu, 31 au total.',
        '游戏共有 **31 项成就**，分为四组。': 'Le jeu compte **31 succès**, en quatre groupes.',
        '入门与执照（10）': 'Débuts et licences（10）',
        '制作与挑战（8）': 'Fabrication et défis（8）',
        '收集与经营（9）': 'Collection et commerce（9）',
        '剧情（4）': 'Histoire（4）',
        '成就': 'Succès',
        '条件': 'Condition',
        '你确定要看吗？': 'Vraiment envie de voir ?',
        '是': 'Oui', '否': 'Non', '关闭': 'Fermer',
        '矿物图鉴完成度达到 30%': 'Codex des minéraux complété à 30 %',
        '矿物图鉴完成度达到 60%': 'Codex des minéraux complété à 60 %',
        '持有 200000 存款': 'Posséder 200000 d’épargne',
        '持有 2000000 存款': 'Posséder 2000000 d’épargne',
        '将一个矿石的破损度降为 0': 'Ramener les dommages d’un minerai à 0',
        '取出一块无杂质的磷叶石': 'Extraire une phosphophyllite sans impureté',
        '完成结局 1': 'Atteindre la fin 1',
        '完成结局 2': 'Atteindre la fin 2',
        '留巧手册': 'Le savoir-faire consigné',
        '有贷无患': 'Endetté mais à l’abri',
    },
    'es': {
        '游戏的成就列表，共 31 项。': 'La lista de logros del juego, 31 en total.',
        '游戏共有 **31 项成就**，分为四组。': 'El juego tiene **31 logros**, en cuatro grupos.',
        '入门与执照（10）': 'Inicios y licencias（10）',
        '制作与挑战（8）': 'Fabricación y desafíos（8）',
        '收集与经营（9）': 'Colección y negocio（9）',
        '剧情（4）': 'Historia（4）',
        '成就': 'Logro',
        '条件': 'Condición',
        '你确定要看吗？': '¿Seguro que quieres verlo?',
        '是': 'Sí', '否': 'No', '关闭': 'Cerrar',
        '矿物图鉴完成度达到 30%': 'Códice de minerales al 30 %',
        '矿物图鉴完成度达到 60%': 'Códice de minerales al 60 %',
        '持有 200000 存款': 'Tener 200000 de ahorros',
        '持有 2000000 存款': 'Tener 2000000 de ahorros',
        '将一个矿石的破损度降为 0': 'Reducir el daño de un mineral a 0',
        '取出一块无杂质的磷叶石': 'Extraer una fosfofilita sin impurezas',
        '完成结局 1': 'Alcanzar el final 1',
        '完成结局 2': 'Alcanzar el final 2',
        '留巧手册': 'El oficio, por escrito',
        '有贷无患': 'Con deuda, pero cubierto',
    },
    'ru': {
        '游戏的成就列表，共 31 项。': 'Список достижений игры, всего 31.',
        '游戏共有 **31 项成就**，分为四组。': 'В игре **31 достижение**, четыре группы.',
        '入门与执照（10）': 'Начало и лицензии（10）',
        '制作与挑战（8）': 'Изготовление и испытания（8）',
        '收集与经营（9）': 'Коллекция и торговля（9）',
        '剧情（4）': 'Сюжет（4）',
        '成就': 'Достижение',
        '条件': 'Условие',
        '你确定要看吗？': 'Точно хотите посмотреть?',
        '是': 'Да', '否': 'Нет', '关闭': 'Закрыть',
        '矿物图鉴完成度达到 30%': 'Кодекс минералов заполнен на 30 %',
        '矿物图鉴完成度达到 60%': 'Кодекс минералов заполнен на 60 %',
        '持有 200000 存款': 'Накопить 200000',
        '持有 2000000 存款': 'Накопить 2000000',
        '将一个矿石的破损度降为 0': 'Свести повреждения руды к 0',
        '取出一块无杂质的磷叶石': 'Добыть фосфофиллит без примесей',
        '完成结局 1': 'Достичь концовки 1',
        '完成结局 2': 'Достичь концовки 2',
        '留巧手册': 'Мастерство на бумаге',
        '有贷无患': 'В долгах, но с запасом',
    },
    'pt-BR': {
        '游戏的成就列表，共 31 项。': 'A lista de conquistas do jogo, 31 no total.',
        '游戏共有 **31 项成就**，分为四组。': 'O jogo tem **31 conquistas**, em quatro grupos.',
        '入门与执照（10）': 'Começo e licenças（10）',
        '制作与挑战（8）': 'Fabricação e desafios（8）',
        '收集与经营（9）': 'Coleta e negócio（9）',
        '剧情（4）': 'História（4）',
        '成就': 'Conquista',
        '条件': 'Condição',
        '你确定要看吗？': 'Quer mesmo ver?',
        '是': 'Sim', '否': 'Não', '关闭': 'Fechar',
        '矿物图鉴完成度达到 30%': 'Códice de minerais em 30 %',
        '矿物图鉴完成度达到 60%': 'Códice de minerais em 60 %',
        '持有 200000 存款': 'Ter 200000 de poupança',
        '持有 2000000 存款': 'Ter 2000000 de poupança',
        '将一个矿石的破损度降为 0': 'Reduzir o dano de um minério a 0',
        '取出一块无杂质的磷叶石': 'Extrair uma fosfofilita sem impurezas',
        '完成结局 1': 'Alcançar o final 1',
        '完成结局 2': 'Alcançar o final 2',
        '留巧手册': 'O talento fica no papel',
        '有贷无患': 'Com dívida, mas protegido',
    },
}

# 中文原文 -> 各语言（去掉富文本标签）
zh_index = {}
for v in loc.values():
    z = (v.get('zh') or '').strip()
    if z:
        zh_index.setdefault(re.sub(r'<[^>]*>', '', z).rstrip('。'), v)


def lookup(zh: str, lang: str):
    # 手写补丁优先：这些是我们对成就条件的转述，游戏本地化里没有对应条目
    if zh in MANUAL.get(lang, {}):
        return MANUAL[lang][zh]
    key = zh.rstrip('。')
    row = zh_index.get(key)
    if not row:
        return None
    v = (row.get(LOC_KEY[lang]) or '').strip()
    return re.sub(r'<[^>]*>', '', v) if v else None


text = SRC.read_text(encoding='utf-8')

# 收集所有要翻的中文片段：表格单元格 + data-name / data-desc
pairs = []  # (中文, 出现方式)
for m in re.finditer(r'^\| (.+?) \| (.+?) \|$', text, re.M):
    pairs.append(m.group(1))
    pairs.append(m.group(2))
for m in re.finditer(r'data-(?:name|desc)="([^"]+)"', text):
    pairs.append(m.group(1))
# 手写补丁表里的键（页面框架文字）也要参与替换，否则短词会先把长句拆碎
pairs.extend(MANUAL['en'].keys())

missing = {}
for lang in LANGS:
    out = text
    # 长串先替换，避免短串把长串切碎
    for zh in sorted(set(pairs), key=len, reverse=True):
        tr = lookup(zh, lang)
        if not tr:
            missing.setdefault(lang, []).append(zh)
            continue
        out = out.replace(zh, tr)
        out = out.replace(f'"{zh}"', f'"{tr}"')
    # frontmatter 的标题
    out = re.sub(r'^title: .+$', f'title: {TITLE_KEY[lang]}', out, count=1, flags=re.M)
    dest = DOCS / lang / 'achievements.md'
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_text(out, encoding='utf-8')

lines = ['成就页多语言生成结果：']
for lang in LANGS:
    miss = missing.get(lang, [])
    lines.append(f'  {lang:8s} 未命中 {len(miss)} 处')
allmiss = sorted(set(missing.get('en', [])), key=len, reverse=True)
lines.append('')
lines.append('未命中的中文片段（需要人工补）：')
for m in allmiss:
    lines.append('  ' + m)
(PROJ / '_achievements_i18n.txt').write_text('\n'.join(lines), encoding='utf-8')
print('done')
