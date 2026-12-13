"""生成其余 8 种语言的首页 index.mdx。
tagline 取游戏官方译文，卡片标题/描述用对应语言。"""
from pathlib import Path

DOCS = Path(r"F:\wiki\src\content\docs")

TAGLINE = {
    "zh-Hant": "凡以手剝離寰茵之皮殼者，必以身承受歷史之餘震。",
    "ja": "その手でカンユインの皮殻を剥ぐ者は、必ずやその身に歴史の余震を受けん。",
    "ko": "손으로 환인의 껍질을 벗기는 자는 반드시 몸으로 역사의 여진을 견뎌야 한다.",
    "de": "Wer Vasternity mit eigenen Händen die Schale abzieht, muss die Nachbeben der Geschichte am eigenen Leib ertragen.",
    "fr": "Quiconque arrache de ses mains l’écorce de Vasternité devra subir dans sa chair les répliques de l’histoire.",
    "es": "Quien desprenda con sus propias manos la corteza de Vasternidad soportará en su propia carne las réplicas de la historia.",
    "ru": "Кто своими руками сдирает оболочку Хуаньинь, тот испытает на себе отголоски истории.",
    "pt-BR": "Quem arrancar com as mãos a pele de Vasternity suportará no corpo os tremores da história.",
}

TITLE = {
    "zh-Hant": "朱紅館書架",
    "ja": "朱紅館本棚",
    "ko": "주홍관 책장",
    "de": "Purpurgemach-Bücherregal",
    "fr": "Bibliothèque de la Maison Écarlate",
    "es": "Estantería de la Mansión Escarlata",
    "ru": "Книжная полка Алого павильона",
    "pt-BR": "Estante da Casa Vermelha",
}

DESC = {
    "zh-Hant": "地淵珠寶匠的資料整理站 —— 礦物、賭石、刻面與遺物數據。",
    "ja": "アビサル・ラピダリーの資料まとめ —— 鉱物、賭け石、ファセット、遺物のデータ。",
    "ko": "지연 보석장인의 자료 정리 —— 광물, 도박 원석, 면 가공, 유물 데이터.",
    "de": "Datensammlung zu Abyssal Lapidary — Minerale, Risikoerz, Schliff und Relikte.",
    "fr": "Archive de données pour Abyssal Lapidary — minéraux, minerai de pari, taille et reliques.",
    "es": "Archivo de datos de Abyssal Lapidary: minerales, mineral de apuesta, facetado y reliquias.",
    "ru": "Сборник данных по Abyssal Lapidary — минералы, азартная руда, огранка и реликвии.",
    "pt-BR": "Arquivo de dados de Abyssal Lapidary — minerais, minério de aposta, lapidação e relíquias.",
}

SECTION = {
    "zh-Hant": "資料頁",
    "ja": "データページ",
    "ko": "데이터 페이지",
    "de": "Datenseiten",
    "fr": "Pages de données",
    "es": "Páginas de datos",
    "ru": "Страницы данных",
    "pt-BR": "Páginas de dados",
}

# (slug, icon, 标题, 描述)
CARDS = {
    "zh-Hant": [
        ("minerals", "add-document", "礦物總表", "156 種礦物的等級、硬度、韌度、單價、刻面效果、取得途徑與溫度變化。"),
        ("ores", "rocket", "賭石與貨源", "賭石所在執照、貨源類型、三種狀態與石皮機制。"),
        ("faceting", "setting", "刻面加工", "16 種切法的增益、評分公式、利用率矩陣與礦石形狀。"),
        ("hunts", "star", "礦物獵人", "14 條線索對照與 103 條常規名錄。"),
        ("relics", "open-book", "遺物", "23 件遺物的加成數值與作用屬性。"),
        ("start-here", "list-format", "機制概覽", "核心循環的四個環節與資料版本說明。"),
    ],
    "ja": [
        ("minerals", "add-document", "鉱物一覧", "全 156 種の等級・硬度・靭度・単価・ファセット効果・入手経路・温度変化。"),
        ("ores", "rocket", "賭け石と入手先", "賭け石のライセンス、品の種類、三つの状態、石皮の仕組み。"),
        ("faceting", "setting", "ファセット加工", "16 種のカットのゲイン、評価式、利用率マトリクス、鉱石形状。"),
        ("hunts", "star", "鉱物ハンター", "14 件の手がかり対応表と通常目録 103 件。"),
        ("relics", "open-book", "遺物", "23 件の遺物のボーナス値と効果属性。"),
        ("start-here", "list-format", "仕組みの概要", "コアループの四段階とデータ版の説明。"),
    ],
    "ko": [
        ("minerals", "add-document", "광물 목록", "156종 광물의 등급, 경도, 인성, 단가, 면 효과, 입수 경로, 온도 변화."),
        ("ores", "rocket", "도박 원석과 입수처", "도박 원석의 면허, 입수처 유형, 세 가지 상태, 석피 구조."),
        ("faceting", "setting", "면 가공", "16종 컷의 이득, 점수 공식, 활용률 매트릭스, 광석 형태."),
        ("hunts", "star", "광물 사냥꾼", "단서 대조 14건과 일반 목록 103건."),
        ("relics", "open-book", "유물", "23건 유물의 보너스 수치와 적용 능력치."),
        ("start-here", "list-format", "구조 개요", "핵심 루프 네 단계와 데이터 버전 설명."),
    ],
    "de": [
        ("minerals", "add-document", "Mineralübersicht", "156 Minerale mit Stufe, Härte, Zähigkeit, Preis, Schliffeffekt, Bezug und Temperatur."),
        ("ores", "rocket", "Risikoerz und Quellen", "Lizenzstufe, Quellentypen, drei Zustände und die Steinhaut."),
        ("faceting", "setting", "Facettenschliff", "Gewinne der 16 Schliffe, Bewertungsformel, Ausbeutematrix und Erzformen."),
        ("hunts", "star", "Mineralienjäger", "14 Hinweis-Zuordnungen und 103 Katalogeinträge."),
        ("relics", "open-book", "Relikte", "Bonuswerte und betroffene Attribute von 23 Relikten."),
        ("start-here", "list-format", "Ablauf im Überblick", "Die vier Stufen des Kernablaufs und Hinweise zur Datenversion."),
    ],
    "fr": [
        ("minerals", "add-document", "Index des minéraux", "156 minéraux avec niveau, dureté, ténacité, prix, effet de taille, sources et températures."),
        ("ores", "rocket", "Minerai de pari", "Paliers de licence, types de sources, trois états et la peau de pierre."),
        ("faceting", "setting", "Taille", "Gains des 16 tailles, formule de score, matrice de rendement et formes de minerai."),
        ("hunts", "star", "Chasseur de minéraux", "14 indices associés et 103 entrées de catalogue."),
        ("relics", "open-book", "Reliques", "Valeurs de bonus et attributs concernés des 23 reliques."),
        ("start-here", "list-format", "Vue d’ensemble", "Les quatre étapes de la boucle principale et la version des données."),
    ],
    "es": [
        ("minerals", "add-document", "Índice de minerales", "156 minerales con nivel, dureza, tenacidad, precio, efecto de facetado, fuentes y temperaturas."),
        ("ores", "rocket", "Mineral de apuesta", "Niveles de licencia, tipos de fuente, tres estados y la costra de piedra."),
        ("faceting", "setting", "Facetado", "Ganancias de los 16 cortes, fórmula de puntuación, matriz de rendimiento y formas."),
        ("hunts", "star", "Cazador de minerales", "14 pistas asociadas y 103 entradas de catálogo."),
        ("relics", "open-book", "Reliquias", "Valores de bonificación y atributos afectados de las 23 reliquias."),
        ("start-here", "list-format", "Resumen del sistema", "Las cuatro etapas del bucle principal y la versión de los datos."),
    ],
    "ru": [
        ("minerals", "add-document", "Каталог минералов", "156 минералов: уровень, твёрдость, вязкость, цена, эффект огранки, источники и температуры."),
        ("ores", "rocket", "Азартная руда", "Уровни лицензии, типы источников, три состояния и каменная корка."),
        ("faceting", "setting", "Огранка", "Прирост 16 огранок, формула оценки, матрица выхода и формы руды."),
        ("hunts", "star", "Охотник за минералами", "14 сопоставлений подсказок и 103 записи каталога."),
        ("relics", "open-book", "Реликвии", "Бонусы и затрагиваемые параметры 23 реликвий."),
        ("start-here", "list-format", "Обзор системы", "Четыре этапа основного цикла и версия данных."),
    ],
    "pt-BR": [
        ("minerals", "add-document", "Índice de minerais", "156 minerais com nível, dureza, tenacidade, preço, efeito de lapidação, fontes e temperaturas."),
        ("ores", "rocket", "Minério de aposta", "Níveis de licença, tipos de fonte, três estados e a casca de pedra."),
        ("faceting", "setting", "Lapidação", "Ganhos dos 16 cortes, fórmula de pontuação, matriz de aproveitamento e formas."),
        ("hunts", "star", "Caçador de minerais", "14 pistas associadas e 103 entradas de catálogo."),
        ("relics", "open-book", "Relíquias", "Valores de bônus e atributos afetados das 23 relíquias."),
        ("start-here", "list-format", "Visão geral", "As quatro etapas do ciclo principal e a versão dos dados."),
    ],
}

TEMPLATE = """---
title: "{title}"
description: "{desc}"
template: splash
hero:
  tagline: "{tagline}"
  actions:
    - text: {firstAction}
      link: minerals
      icon: right-arrow
    - text: {secondAction}
      link: start-here
      icon: external
      variant: minimal
---

import {{ Card, CardGrid }} from '@astrojs/starlight/components';

## {section}

<CardGrid stagger>
{cards}
</CardGrid>
"""

ACTION = {
    "zh-Hant": ("礦物總表", "機制概覽"),
    "ja": ("鉱物一覧", "仕組みの概要"),
    "ko": ("광물 목록", "구조 개요"),
    "de": ("Mineralübersicht", "Ablauf im Überblick"),
    "fr": ("Index des minéraux", "Vue d’ensemble"),
    "es": ("Índice de minerales", "Resumen del sistema"),
    "ru": ("Каталог минералов", "Обзор системы"),
    "pt-BR": ("Índice de minerais", "Visão geral"),
}

made = []
for lang in TAGLINE:
    cards = "\n".join(
        f'\t<Card title="{t}" icon="{icon}">\n\t\t{d}\n\t</Card>'
        for slug, icon, t, d in CARDS[lang]
    )
    a1, a2 = ACTION[lang]
    content = TEMPLATE.format(
        title=TITLE[lang], desc=DESC[lang], tagline=TAGLINE[lang],
        firstAction=a1, secondAction=a2, section=SECTION[lang], cards=cards,
    )
    d = DOCS / lang
    d.mkdir(parents=True, exist_ok=True)
    (d / "index.mdx").write_text(content, encoding="utf-8")
    made.append(lang)

print("生成:", ", ".join(made))
