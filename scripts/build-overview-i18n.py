"""生成机制概览页的 10 种语言版本。"""
from pathlib import Path

DOCS = Path(r"F:\wiki\src\content\docs")

ZH = """---
title: 机制概览
description: 核心循环与各阶段的数据入口。
---

游戏是**宝石加工与经营**：买原石、凿石皮、刻面、出手。

这一页只说明流程结构，具体数值都在各数据页里。

## 核心循环

```
买原石（赌石） → 凿石皮 → 刻面加工 → 出手变现 → 再买更贵的原石
```

每个环节对应的数据页：

| 环节 | 页面 |
| --- | --- |
| 货源档位、赌石分布、石皮与玻璃 | [赌石与货源](../ores/) |
| 切法增益、评分公式、利用率矩阵 | [刻面加工](../faceting/) |
| 156 种矿物的属性、来源、温度变化 | [矿物总表](../minerals/) |
| 矿石表面的异象、附着物与赘生物 | [矿石异象](../anomalies/) |
| 猎人线索对照、常规名录价格 | [矿物猎人](../hunts/) |
| 23 件遗物的加成与作用属性 | [遗物](../relics/) |

## 各环节的数据事实

### 原石

几乎所有原石都包着石皮，内部需凿开后才能确认。货源按执照分为九档（铜 → 银 → 金 → 水晶 → 祖母绿 → 蓝宝石 → 红宝石 → 钻石 → 大师），赌石只从**金执照**起出现。

购买渠道：集市商人、各执照档位商人、拍卖行（内场 / 外场 / 拍卖会 / 特邀场）、矿物猎人下单。档位、货源类型与状态见[赌石与货源](../ores/)。

### 石皮

判断内部依靠手电筒打光看颜色。石皮内可能包裹玻璃块（7 种，废料类），透光颜色与部分矿物相近。

石皮硬度 / 韧性可通过燃烧器加热降低，具体数值见各矿物的[温度变化](../minerals/)。

### 刻面

切后价与评分系数相关，**70 分**为基准。杂质率 > 5% 或腐化率 > 10% 时不可切割。

切法共 16 种收录，各有增益数值与解锁阶段。完整公式与利用率矩阵见[刻面加工](../faceting/)。

### 变现

成品出售换取资金与声誉。声誉与执照决定可接触的货源档位。
"""

LANGS = {
    "zh-Hant": """---
title: 機制概覽
description: 核心循環與各階段的資料入口。
---

遊戲是**寶石加工與經營**：買原石、鑿石皮、刻面、出手。

這一頁只說明流程結構，具體數值都在各資料頁裡。

## 核心循環

```
買原石（賭石） → 鑿石皮 → 刻面加工 → 出手變現 → 再買更貴的原石
```

每個環節對應的資料頁：

| 環節 | 頁面 |
| --- | --- |
| 貨源檔位、賭石分佈、石皮與玻璃 | [賭石與貨源](../ores/) |
| 切法增益、評分公式、利用率矩陣 | [刻面加工](../faceting/) |
| 156 種礦物的屬性、來源、溫度變化 | [礦物總表](../minerals/) |
| 礦石表面的異象、附著物與贅生物 | [礦石異象](../anomalies/) |
| 獵人線索對照、常規名錄價格 | [礦物獵人](../hunts/) |
| 23 件遺物的加成與作用屬性 | [遺物](../relics/) |

## 各環節的資料事實

### 原石

幾乎所有原石都包著石皮，內部需鑿開後才能確認。貨源依執照分為九檔（銅 → 銀 → 金 → 水晶 → 祖母綠 → 藍寶石 → 紅寶石 → 鑽石 → 大師），賭石只從**金執照**起出現。

購買管道：集市商人、各執照檔位商人、拍賣行（內場 / 外場 / 拍賣會 / 特邀場）、礦物獵人下單。檔位、貨源類型與狀態見[賭石與貨源](../ores/)。

### 石皮

判斷內部依靠手電筒打光看顏色。石皮內可能包裹玻璃塊（7 種，廢料類），透光顏色與部分礦物相近。

石皮硬度 / 韌性可透過燃燒器加熱降低，具體數值見各礦物的[溫度變化](../minerals/)。

### 刻面

切後價與評分係數相關，**70 分**為基準。雜質率 > 5% 或腐化率 > 10% 時不可切割。

切法共 16 種收錄，各有增益數值與解鎖階段。完整公式與利用率矩陣見[刻面加工](../faceting/)。

### 變現

成品出售換取資金與聲譽。聲譽與執照決定可接觸的貨源檔位。
""",
    "en": """---
title: Overview
description: The core loop and where each stage's data lives.
---

The game is **gem cutting and shopkeeping**: buy rough stone, chip off the skin, facet, sell.

This page only describes the flow; all numbers live on the data pages.

## Core loop

```
Buy rough ore (gamble) → Chip the stone skin → Facet → Sell → Buy more expensive ore
```

Data page for each stage:

| Stage | Page |
| --- | --- |
| License tiers, gamble ore, stone skin and glass | [Ore sources](../ores/) |
| Cut gains, scoring formula, utilization matrix | [Faceting](../faceting/) |
| 156 minerals: attributes, sources, temperatures | [Mineral index](../minerals/) |
| Anomalies, attachments and excrescences on ore | [Ore anomalies](../anomalies/) |
| Hunter clues and catalogue prices | [Mineral hunter](../hunts/) |
| 23 relics with bonuses and attributes | [Relics](../relics/) |

## Facts by stage

### Rough ore

Almost every rough stone is wrapped in stone skin; only chipping reveals the inside. Sources are split into nine license tiers (Copper → Silver → Gold → Quartz → Emerald → Sapphire → Ruby → Diamond → Master), and gamble ore only starts at **Gold**.

Channels: market merchants, licence-gated merchants, auction houses (inner field / outer field / auction / invite-only), and mineral hunter orders. See [Ore sources](../ores/) for tiers, source types and states.

### Stone skin

Judging the interior relies on shining a flashlight and reading the transmitted colour. Glass chunks (7 kinds, waste class) can be wrapped inside, and their transmitted colour resembles some minerals.

The skin's hardness / toughness can be lowered by heating with a burner; see each mineral's [temperature changes](../minerals/).

### Faceting

Cut value depends on the score multiplier, with **70** as the baseline. Impurity above 5% or corruption above 10% blocks cutting.

16 cuts are covered, each with a gain value and unlock stage. Full formulas and the utilization matrix are on [Faceting](../faceting/).

### Selling

Finished goods sell for money and reputation. Reputation and licence determine which source tiers you can reach.
""",
    "ja": """---
title: 仕組みの概要
description: コアループと各段階のデータの所在。
---

このゲームは**宝石の加工と店舗経営**です。原石を買い、石皮を削り、ファセット加工し、売ります。

このページは流れの説明のみで、数値は各データページにあります。

## コアループ

```
原石を買う（賭け） → 石皮を削る → ファセット加工 → 売却 → より高い原石を買う
```

各段階のデータページ：

| 段階 | ページ |
| --- | --- |
| ライセンス段階、賭け石、石皮とガラス | [賭け石と入手先](../ores/) |
| カットのゲイン、評価式、利用率マトリクス | [ファセット加工](../faceting/) |
| 156 種の鉱物の属性、入手先、温度変化 | [鉱物一覧](../minerals/) |
| 鉱石表面の異象、付着物、増殖物 | [鉱石の異象](../anomalies/) |
| ハンターの手がかりと目録価格 | [鉱物ハンター](../hunts/) |
| 23 件の遺物のボーナスと属性 | [遺物](../relics/) |

## 段階ごとの事実

### 原石

ほとんどすべての原石は石皮に包まれており、削って初めて中身が分かります。入手先は九段階のライセンス（銅 → 銀 → 金 → 水晶 → エメラルド → サファイア → ルビー → ダイヤ → マスター）に分かれ、賭け石は**金ライセンス**から登場します。

購入経路：市場の商人、ライセンス別の商人、オークション（内場 / 外場 / オークション / 招待場）、鉱物ハンターへの発注。段階・種類・状態は[賭け石と入手先](../ores/)へ。

### 石皮

中身の判断は懐中電灯を当てて透過色を見るのが主な手段です。中にガラス塊（7 種、廃材）が包まれていることがあり、透過色が一部の鉱物に似ています。

石皮の硬度 / 靭性はバーナーで加熱すると下がります。数値は各鉱物の[温度変化](../minerals/)を参照。

### ファセット

カット後の価格は評価係数に依存し、**70** が基準です。不純物 5% 超または腐敗 10% 超では加工できません。

収録カットは 16 種で、それぞれゲインと解放段階があります。詳しい式と利用率マトリクスは[ファセット加工](../faceting/)へ。

### 売却

完成品を売って資金と評判を得ます。評判とライセンスが、扱える入手先の段階を決めます。
""",
    "ko": """---
title: 구조 개요
description: 핵심 루프와 각 단계의 데이터 위치.
---

이 게임은 **보석 가공과 상점 운영**입니다. 원석을 사고, 석피를 깎고, 면 가공하고, 판매합니다.

이 페이지는 흐름만 설명하며, 수치는 각 데이터 페이지에 있습니다.

## 핵심 루프

```
원석 구매(도박) → 석피 깎기 → 면 가공 → 판매 → 더 비싼 원석 구매
```

단계별 데이터 페이지:

| 단계 | 페이지 |
| --- | --- |
| 면허 단계, 도박 원석, 석피와 유리 | [도박 원석과 입수처](../ores/) |
| 컷 이득, 점수 공식, 활용률 매트릭스 | [면 가공](../faceting/) |
| 156종 광물의 능력치, 입수처, 온도 변화 | [광물 목록](../minerals/) |
| 광석 표면의 이상, 부착물, 증식물 | [광석 이상](../anomalies/) |
| 사냥꾼 단서와 목록 가격 | [광물 사냥꾼](../hunts/) |
| 23건 유물의 보너스와 능력치 | [유물](../relics/) |

## 단계별 사실

### 원석

거의 모든 원석은 석피에 싸여 있고, 깎아야 안을 알 수 있습니다. 입수처는 9단계 면허(구리 → 은 → 금 → 수정 → 에메랄드 → 사파이어 → 루비 → 다이아 → 마스터)로 나뉘며, 도박 원석은 **금 면허**부터 나옵니다.

구매 경로: 시장 상인, 면허별 상인, 경매장(내장 / 외장 / 경매회 / 초대장), 광물 사냥꾼 주문. 단계, 유형, 상태는 [도박 원석과 입수처](../ores/) 참고.

### 석피

내부 판단은 손전등을 비춰 비치는 색을 보는 것이 주된 수단입니다. 안에 유리 조각(7종, 폐기물)이 싸여 있을 수 있고, 비치는 색이 일부 광물과 비슷합니다.

석피의 경도 / 인성은 버너로 가열하면 낮아집니다. 수치는 각 광물의 [온도 변화](../minerals/)를 참고하세요.

### 면 가공

가공품 가격은 점수 계수에 달려 있으며 **70**이 기준입니다. 불순물 5% 초과 또는 부패 10% 초과면 가공할 수 없습니다.

수록된 컷은 16종이며 각각 이득과 해금 단계가 있습니다. 자세한 공식과 활용률 매트릭스는 [면 가공](../faceting/)에 있습니다.

### 판매

완성품을 팔아 자금과 평판을 얻습니다. 평판과 면허가 접근 가능한 입수처 단계를 결정합니다.
""",
    "de": """---
title: Ablauf im Überblick
description: Der Kernablauf und wo die Daten der einzelnen Stufen liegen.
---

Das Spiel ist **Edelsteinschliff und Ladenführung**: Roherz kaufen, Steinhaut abtragen, facettieren, verkaufen.

Diese Seite beschreibt nur den Ablauf; alle Zahlen stehen auf den Datenseiten.

## Kernablauf

```
Roherz kaufen (Risiko) → Steinhaut abtragen → Facettieren → Verkaufen → teureres Erz kaufen
```

Datenseite je Stufe:

| Stufe | Seite |
| --- | --- |
| Lizenzstufen, Risikoerz, Steinhaut und Glas | [Risikoerz und Quellen](../ores/) |
| Schliffgewinne, Bewertungsformel, Ausbeutematrix | [Facettenschliff](../faceting/) |
| 156 Minerale: Attribute, Quellen, Temperaturen | [Mineralübersicht](../minerals/) |
| Anomalien, Anhaftungen und Wucherungen auf Erz | [Erzanomalien](../anomalies/) |
| Hinweise des Jägers und Katalogpreise | [Mineralienjäger](../hunts/) |
| 23 Relikte mit Boni und Attributen | [Relikte](../relics/) |

## Fakten je Stufe

### Roherz

Fast jeder Rohstein ist von Steinhaut umschlossen; erst das Abtragen zeigt das Innere. Quellen sind in neun Lizenzstufen geteilt (Kupfer → Silber → Gold → Quarz → Smaragd → Saphir → Rubin → Diamant → Meister), Risikoerz beginnt erst bei **Gold**.

Wege: Markthändler, lizenzgebundene Händler, Auktionshäuser (Innenfeld / Außenfeld / Auktion / Einladung) und Bestellungen beim Mineralienjäger. Stufen, Typen und Zustände auf [Risikoerz und Quellen](../ores/).

### Steinhaut

Zur Beurteilung leuchtet man mit der Taschenlampe und liest die durchscheinende Farbe. Im Inneren können Glasstücke stecken (7 Sorten, Abfallklasse), deren Farbe einigen Mineralen ähnelt.

Härte / Zähigkeit der Haut sinken beim Erhitzen mit dem Brenner; Werte unter [Temperaturänderungen](../minerals/) der Minerale.

### Facettenschliff

Der Wert nach dem Schliff hängt vom Bewertungsfaktor ab, Basis ist **70**. Über 5 % Unreinheit oder 10 % Korruption ist kein Schliff möglich.

16 Schliffe sind erfasst, jeder mit Gewinnwert und Freischaltstufe. Formeln und Ausbeutematrix auf [Facettenschliff](../faceting/).

### Verkauf

Fertige Ware bringt Geld und Ansehen. Ansehen und Lizenz bestimmen, welche Quellenstufen erreichbar sind.
""",
    "fr": """---
title: Vue d’ensemble
description: La boucle principale et où se trouvent les données de chaque étape.
---

Le jeu est **taille de gemmes et gestion de boutique** : acheter du brut, retirer la peau de pierre, tailler, vendre.

Cette page ne décrit que le déroulé ; les chiffres sont sur les pages de données.

## Boucle principale

```
Acheter du minerai (pari) → Retirer la peau → Tailler → Vendre → Acheter plus cher
```

Page de données par étape :

| Étape | Page |
| --- | --- |
| Paliers de licence, minerai de pari, peau et verre | [Minerai de pari](../ores/) |
| Gains de taille, formule de score, matrice de rendement | [Taille](../faceting/) |
| 156 minéraux : attributs, sources, températures | [Index des minéraux](../minerals/) |
| Anomalies, attaches et excroissances sur le minerai | [Anomalies du minerai](../anomalies/) |
| Indices du chasseur et prix du catalogue | [Chasseur de minéraux](../hunts/) |
| 23 reliques avec bonus et attributs | [Reliques](../relics/) |

## Faits par étape

### Minerai brut

Presque toute pierre brute est couverte de peau de pierre ; seule l’ouverture révèle l’intérieur. Les sources se répartissent en neuf paliers de licence (Cuivre → Argent → Or → Quartz → Émeraude → Saphir → Rubis → Diamant → Maître), et le minerai de pari n’apparaît qu’à partir d’**Or**.

Canaux : marchands du marché, marchands soumis à licence, maisons de vente (champ intérieur / extérieur / vente / invitation) et commandes au chasseur. Voir [Minerai de pari](../ores/).

### Peau de pierre

Pour juger l’intérieur, on éclaire à la lampe et on lit la couleur transmise. Des morceaux de verre (7 sortes, rebut) peuvent être inclus, dont la couleur ressemble à certains minéraux.

Dureté / ténacité de la peau baissent en chauffant au brûleur ; valeurs dans les [changements de température](../minerals/).

### Taille

La valeur après taille dépend du coefficient de score, base **70**. Au-delà de 5 % d’impureté ou 10 % de corruption, la taille est impossible.

16 tailles sont recensées, chacune avec gain et palier de déblocage. Formules et matrice sur [Taille](../faceting/).

### Vente

Les pièces finies rapportent argent et réputation. Réputation et licence déterminent les paliers de sources accessibles.
""",
    "es": """---
title: Resumen del sistema
description: El bucle principal y dónde están los datos de cada etapa.
---

El juego es **tallado de gemas y gestión de tienda**: comprar bruto, quitar la costra, facetar, vender.

Esta página solo describe el flujo; los números están en las páginas de datos.

## Bucle principal

```
Comprar mineral (apuesta) → Quitar la costra → Facetar → Vender → Comprar más caro
```

Página de datos por etapa:

| Etapa | Página |
| --- | --- |
| Niveles de licencia, mineral de apuesta, costra y vidrio | [Mineral de apuesta](../ores/) |
| Ganancias de corte, fórmula de puntuación, matriz | [Facetado](../faceting/) |
| 156 minerales: atributos, fuentes, temperaturas | [Índice de minerales](../minerals/) |
| Anomalías, adherencias y excrecencias en el mineral | [Anomalías del mineral](../anomalies/) |
| Pistas del cazador y precios del catálogo | [Cazador de minerales](../hunts/) |
| 23 reliquias con bonificaciones y atributos | [Reliquias](../relics/) |

## Datos por etapa

### Mineral bruto

Casi toda piedra bruta va cubierta de costra; solo al abrirla se ve el interior. Las fuentes se dividen en nueve niveles de licencia (Cobre → Plata → Oro → Cuarzo → Esmeralda → Zafiro → Rubí → Diamante → Maestro), y el mineral de apuesta solo aparece desde **Oro**.

Canales: mercaderes del mercado, mercaderes según licencia, casas de subastas (campo interior / exterior / subasta / invitación) y encargos al cazador. Ver [Mineral de apuesta](../ores/).

### Costra de piedra

Para juzgar el interior se ilumina con la linterna y se lee el color transmitido. Puede haber trozos de vidrio (7 tipos, desecho) cuyo color se parece al de algunos minerales.

La dureza / tenacidad de la costra baja al calentar con el quemador; valores en los [cambios de temperatura](../minerals/).

### Facetado

El valor tras el corte depende del coeficiente de puntuación, base **70**. Por encima de 5 % de impureza o 10 % de corrupción no se puede facetar.

Se recogen 16 cortes, cada uno con ganancia y nivel de desbloqueo. Fórmulas y matriz en [Facetado](../faceting/).

### Venta

Las piezas terminadas dan dinero y reputación. Reputación y licencia determinan a qué niveles de fuente se accede.
""",
    "ru": """---
title: Обзор системы
description: Основной цикл и где лежат данные каждого этапа.
---

Игра — это **огранка камней и управление лавкой**: купить руду, снять каменную корку, огранить, продать.

Здесь описан только ход процесса; все числа — на страницах данных.

## Основной цикл

```
Купить руду (ставка) → Снять корку → Огранить → Продать → Купить руду дороже
```

Страница данных для каждого этапа:

| Этап | Страница |
| --- | --- |
| Уровни лицензии, азартная руда, корка и стекло | [Азартная руда](../ores/) |
| Прирост огранок, формула оценки, матрица выхода | [Огранка](../faceting/) |
| 156 минералов: параметры, источники, температуры | [Каталог минералов](../minerals/) |
| Аномалии, наросты и разрастания на руде | [Аномалии руды](../anomalies/) |
| Подсказки охотника и цены каталога | [Охотник за минералами](../hunts/) |
| 23 реликвии с бонусами и параметрами | [Реликвии](../relics/) |

## Факты по этапам

### Руда

Почти каждый сырой камень покрыт каменной коркой; только после снятия видно, что внутри. Источники делятся на девять уровней лицензии (медь → серебро → золото → кварц → изумруд → сапфир → рубин → алмаз → мастер), а азартная руда появляется только с **золота**.

Каналы: рыночные торговцы, торговцы по лицензии, аукционные дома (внутреннее поле / внешнее поле / аукцион / по приглашению) и заказы у охотника. См. [Азартная руда](../ores/).

### Каменная корка

Внутренность оценивают, светя фонарём и читая цвет просвета. Внутри могут быть стеклянные обломки (7 видов, отходы), цвет которых похож на некоторые минералы.

Твёрдость / вязкость корки снижается при нагреве горелкой; значения — в [температурных изменениях](../minerals/).

### Огранка

Стоимость после огранки зависит от коэффициента оценки, база — **70**. При примесях свыше 5 % или порче свыше 10 % огранка невозможна.

Учтено 16 огранок, у каждой свой прирост и уровень открытия. Формулы и матрица — на странице [Огранка](../faceting/).

### Продажа

Готовые изделия дают деньги и репутацию. Репутация и лицензия определяют доступные уровни источников.
""",
    "pt-BR": """---
title: Visão geral
description: O ciclo principal e onde ficam os dados de cada etapa.
---

O jogo é **lapidação de gemas e gestão de loja**: comprar bruto, remover a casca, lapidar, vender.

Esta página descreve só o fluxo; os números estão nas páginas de dados.

## Ciclo principal

```
Comprar minério (aposta) → Remover a casca → Lapidar → Vender → Comprar mais caro
```

Página de dados por etapa:

| Etapa | Página |
| --- | --- |
| Níveis de licença, minério de aposta, casca e vidro | [Minério de aposta](../ores/) |
| Ganhos de corte, fórmula de pontuação, matriz | [Lapidação](../faceting/) |
| 156 minerais: atributos, fontes, temperaturas | [Índice de minerais](../minerals/) |
| Anomalias, aderências e excrecências no minério | [Anomalias do minério](../anomalies/) |
| Pistas do caçador e preços do catálogo | [Caçador de minerais](../hunts/) |
| 23 relíquias com bônus e atributos | [Relíquias](../relics/) |

## Fatos por etapa

### Minério bruto

Quase toda pedra bruta vem coberta de casca; só ao abrir se vê o interior. As fontes se dividem em nove níveis de licença (Cobre → Prata → Ouro → Quartzo → Esmeralda → Safira → Rubi → Diamante → Mestre), e o minério de aposta só aparece a partir de **Ouro**.

Canais: comerciantes do mercado, comerciantes por licença, casas de leilão (campo interno / externo / leilão / convite) e encomendas ao caçador. Ver [Minério de aposta](../ores/).

### Casca de pedra

Para julgar o interior ilumina-se com a lanterna e lê-se a cor transmitida. Pode haver pedaços de vidro (7 tipos, refugo) cuja cor lembra alguns minerais.

Dureza / tenacidade da casca caem ao aquecer com o maçarico; valores nas [mudanças de temperatura](../minerals/).

### Lapidação

O valor após o corte depende do coeficiente de pontuação, base **70**. Acima de 5% de impureza ou 10% de corrupção não é possível lapidar.

São 16 cortes, cada um com ganho e nível de desbloqueio. Fórmulas e matriz em [Lapidação](../faceting/).

### Venda

As peças prontas rendem dinheiro e reputação. Reputação e licença determinam quais níveis de fonte são acessíveis.
""",
}

# 中文版写到根目录
(DOCS / "start-here.md").write_text(ZH, encoding="utf-8")
made = ["zh-CN"]
for lang, body in LANGS.items():
    d = DOCS / lang
    d.mkdir(parents=True, exist_ok=True)
    (d / "start-here.md").write_text(body, encoding="utf-8")
    made.append(lang)

print("生成:", ", ".join(made))
