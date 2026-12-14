# -*- coding: utf-8 -*-
"""生成商人详情页里「物品」的多语言名称/描述（src/data/items-i18n.json）。

优先级：
  1. tools/indulgences/books 有 locName / locDesc → 直接查 localization.json（9 语言）
  2. 消耗品/图纸没有 locName，但**用中文名反查也能命中大部分**（刚玉锯条、燃料罐…）
  3. 仍然查不到的（透照仪核心 系列、制作图纸：X 系列）用规则/手写表

输出：{ 物品中文名: { names: {lang:...}, descs: {lang:...} } }
"""
import json
import pathlib
import re

from zhconv import convert

PROJ = pathlib.Path(r'F:\wiki')
DATA = PROJ / 'src' / 'data'
OUT = DATA / 'items-i18n.json'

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


def from_key(key):
    if not key or key not in loc:
        return None
    row = loc[key]
    out = {}
    for L in LANGS:
        v = (row.get(L) or '').strip()
        if v:
            out[L] = re.sub(r'<[^>]*>', '', v)
    return out if len(out) >= 6 else None


def from_zh(zh: str):
    row = zh_index.get(zh)
    if not row:
        return None
    out = {}
    for L in LANGS:
        v = (row.get(L) or '').strip()
        if v:
            out[L] = re.sub(r'<[^>]*>', '', v)
    return out if len(out) >= 6 else None


# 「透照仪核心」系列游戏里叫 Fluoroscope Core，locres 里查不到，手写
FLUORO = {
    '透照仪核心-颜色': {'en': 'Fluoroscope Core - Color', 'zh-Hant': '透照儀核心－顏色', 'ja': '透照器コア：色',
                        'ko': '투과기 코어 - 색', 'de': 'Fluoroskopkern – Farbe', 'fr': 'Cœur de fluoroscope – couleur',
                        'es': 'Núcleo de fluoroscopio - color', 'ru': 'Ядро флюороскопа — цвет', 'pt-BR': 'Núcleo de Fluoroscópio - Cor'},
    '透照仪核心-破损度': {'en': 'Fluoroscope Core - Damage', 'zh-Hant': '透照儀核心－破損度', 'ja': '透照器コア：損傷',
                          'ko': '투과기 코어 - 손상도', 'de': 'Fluoroskopkern – Schaden', 'fr': 'Cœur de fluoroscope – dommage',
                          'es': 'Núcleo de fluoroscopio - daño', 'ru': 'Ядро флюороскопа — повреждения', 'pt-BR': 'Núcleo de Fluoroscópio - Dano'},
    '透照仪核心-品质': {'en': 'Fluoroscope Core - Quality', 'zh-Hant': '透照儀核心－品質', 'ja': '透照器コア：品質',
                        'ko': '투과기 코어 - 품질', 'de': 'Fluoroskopkern – Qualität', 'fr': 'Cœur de fluoroscope – qualité',
                        'es': 'Núcleo de fluoroscopio - calidad', 'ru': 'Ядро флюороскопа — качество', 'pt-BR': 'Núcleo de Fluoroscópio - Qualidade'},
    '透照仪核心-矿物类型': {'en': 'Fluoroscope Core - Mineral Type', 'zh-Hant': '透照儀核心－礦物類型',
                            'ja': '透照器コア：鉱物種', 'ko': '투과기 코어 - 광물 종류', 'de': 'Fluoroskopkern – Mineralart',
                            'fr': 'Cœur de fluoroscope – type de minéral', 'es': 'Núcleo de fluoroscopio - tipo de mineral',
                            'ru': 'Ядро флюороскопа — тип минерала', 'pt-BR': 'Núcleo de Fluoroscópio - Tipo de Mineral'},
}
BP_PREFIX = {'en': 'Blueprint: ', 'zh-Hant': '製作圖紙：', 'ja': '設計図：', 'ko': '제작 도면: ',
             'de': 'Bauplan: ', 'fr': 'Plan : ', 'es': 'Plano: ', 'ru': 'Чертёж: ', 'pt-BR': 'Projeto: '}

# 18 种描述（消耗品 16 + 图纸 2），手写 9 语言
DESC = {
    '与燃料喷枪配套的燃料罐': {
        'en': 'A fuel canister for the fuel spray gun; once loaded it keeps the torch heating ore continuously.',
        'zh-Hant': '與燃料噴槍配套的燃料罐，裝入後可供火槍持續加熱礦石。',
        'ja': '燃料吹付銃用の燃料缶。装填すると鉱石を継続的に加熱できる。',
        'ko': '연료 분사총에 맞는 연료통. 장전하면 광석을 계속 가열할 수 있다.',
        'de': 'Ein Kraftstoffkanister für das Brennstoff-Spritzgerät. Eingesetzt erhitzt es Erz kontinuierlich.',
        'fr': 'Un réservoir pour le pistolet à combustible. Une fois chargé, il chauffe le minerai en continu.',
        'es': 'Un depósito para la pistola de combustible. Una vez cargado, calienta el mineral de forma continua.',
        'ru': 'Канистра для топливного распылителя. После заправки непрерывно нагревает руду.',
        'pt-BR': 'Um recipiente para a pistola de combustível. Quando carregado, aquece o minério continuamente.'},
    '兼顾硬度与寿命的锯条': {
        'en': 'A saw blade balancing hardness and lifespan; suited to working rock.',
        'zh-Hant': '兼顧硬度與壽命的鋸條，適合加工岩石。',
        'ja': '硬さと寿命のバランスを取ったのこ刃。岩石の加工に向く。',
        'ko': '경도와 수명의 균형을 맞춘 톱날. 암석 가공에 적합하다.',
        'de': 'Ein Sägeblatt mit ausgewogener Härte und Lebensdauer; geeignet für Gestein.',
        'fr': 'Une lame de scie équilibrant dureté et durée de vie ; adaptée au travail de la roche.',
        'es': 'Una hoja de sierra que equilibra dureza y vida útil; adecuada para trabajar roca.',
        'ru': 'Полотно, сочетающее твёрдость и долговечность; подходит для обработки камня.',
        'pt-BR': 'Uma lâmina de serra que equilibra dureza e vida útil; adequada para trabalhar rocha.'},
    '刃口嵌着刚玉砂的锯条': {
        'en': 'A saw blade with corundum grit set into the edge; cuts high-hardness gems but wears quickly.',
        'zh-Hant': '刃口嵌著剛玉砂的鋸條，能切開高硬度的寶石，但磨損較快。',
        'ja': '刃先にコランダム粒を埋めたのこ刃。硬い宝石も切れるが摩耗が早い。',
        'ko': '날에 커런덤 입자를 박은 톱날. 단단한 보석도 자르지만 마모가 빠르다.',
        'de': 'Ein Sägeblatt mit Korundkorn in der Schneide; schneidet harte Edelsteine, nutzt sich aber schnell ab.',
        'fr': 'Une lame dont le tranchant est garni de corindon ; coupe les gemmes dures mais s’use vite.',
        'es': 'Una hoja con grano de corindón en el filo; corta gemas muy duras pero se desgasta rápido.',
        'ru': 'Полотно с корундовым зерном по кромке; режет твёрдые камни, но быстро изнашивается.',
        'pt-BR': 'Uma lâmina com grão de coríndon na borda; corta gemas muito duras, mas desgasta rápido.'},
    '刃口嵌着金刚石的锯条': {
        'en': 'A saw blade with diamond set into the edge; wears quickly.',
        'zh-Hant': '刃口嵌著金剛石的鋸條，磨損較快。',
        'ja': '刃先にダイヤモンドを埋めたのこ刃。摩耗が早い。',
        'ko': '날에 다이아몬드를 박은 톱날. 마모가 빠르다.',
        'de': 'Ein Sägeblatt mit Diamant in der Schneide; nutzt sich schnell ab.',
        'fr': 'Une lame dont le tranchant est garni de diamant ; s’use vite.',
        'es': 'Una hoja con diamante en el filo; se desgasta rápido.',
        'ru': 'Полотно с алмазной кромкой; быстро изнашивается.',
        'pt-BR': 'Uma lâmina com diamante na borda; desgasta rápido.'},
    '刃口嵌着黑金刚碎粒': {
        'en': 'A saw blade edged with black diamond grit; almost nothing it cannot cut, and it wears quickly.',
        'zh-Hant': '刃口嵌著黑金剛碎粒，幾乎沒有切不開的寶石，磨損較快。',
        'ja': '刃先に黒ダイヤの粒を埋めたのこ刃。切れない宝石はほぼ無いが摩耗が早い。',
        'ko': '날에 흑다이아몬드 입자를 박았다. 거의 모든 보석을 자르지만 마모가 빠르다.',
        'de': 'Mit schwarzem Diamantkorn besetzt; schneidet fast alles, nutzt sich aber schnell ab.',
        'fr': 'Garni de grains de diamant noir ; coupe presque tout mais s’use vite.',
        'es': 'Con grano de diamante negro; corta casi todo pero se desgasta rápido.',
        'ru': 'С зерном чёрного алмаза; режет почти всё, но быстро изнашивается.',
        'pt-BR': 'Com grão de diamante negro; corta quase tudo, mas desgasta rápido.'},
    '反复锻打的精钢锯条': {
        'en': 'A repeatedly forged fine steel blade; cuts nearly all rock and lasts a long time.',
        'zh-Hant': '反覆鍛打的精鋼鋸條，能切開絕大多數岩石，且經久耐用。',
        'ja': '幾度も鍛えた精鋼ののこ刃。ほとんどの岩石を切れ、長持ちする。',
        'ko': '거듭 단련한 정강 톱날. 대부분의 암석을 자르고 오래 간다.',
        'de': 'Eine mehrfach geschmiedete Feinstahlklinge; schneidet fast jedes Gestein und hält lange.',
        'fr': 'Une lame en acier fin maintes fois forgée ; coupe presque toute roche et dure longtemps.',
        'es': 'Una hoja de acero fino forjada repetidamente; corta casi toda roca y dura mucho.',
        'ru': 'Многократно кованое полотно из высококачественной стали; режет почти любой камень и служит долго.',
        'pt-BR': 'Uma lâmina de aço fino forjada repetidamente; corta quase toda rocha e dura muito.'},
    '显示矿石内部的品质分布': {
        'en': 'Shows the quality distribution inside the ore.',
        'zh-Hant': '顯示礦石內部的品質分布。', 'ja': '鉱石内部の品質分布を表示する。',
        'ko': '광석 내부의 품질 분포를 표시한다.', 'de': 'Zeigt die Qualitätsverteilung im Erz.',
        'fr': 'Affiche la répartition de la qualité dans le minerai.', 'es': 'Muestra la distribución de calidad dentro del mineral.',
        'ru': 'Показывает распределение качества внутри руды.', 'pt-BR': 'Mostra a distribuição de qualidade dentro do minério.'},
    '显示矿石内部的矿物类型': {
        'en': 'Shows the mineral type inside the ore.',
        'zh-Hant': '顯示礦石內部的礦物類型。', 'ja': '鉱石内部の鉱物種を表示する。',
        'ko': '광석 내부의 광물 종류를 표시한다.', 'de': 'Zeigt die Mineralart im Erz.',
        'fr': 'Affiche le type de minéral dans le minerai.', 'es': 'Muestra el tipo de mineral dentro del mineral.',
        'ru': 'Показывает тип минерала внутри руды.', 'pt-BR': 'Mostra o tipo de mineral dentro do minério.'},
    '显示矿石内部的破损度分布': {
        'en': 'Shows the damage distribution inside the ore.',
        'zh-Hant': '顯示礦石內部的破損度分布。', 'ja': '鉱石内部の損傷分布を表示する。',
        'ko': '광석 내부의 손상도 분포를 표시한다.', 'de': 'Zeigt die Schadensverteilung im Erz.',
        'fr': 'Affiche la répartition des dommages dans le minerai.', 'es': 'Muestra la distribución de daño dentro del mineral.',
        'ru': 'Показывает распределение повреждений внутри руды.', 'pt-BR': 'Mostra a distribuição de dano dentro do minério.'},
    '显示矿石内部的颜色分布': {
        'en': 'Shows the color distribution inside the ore.',
        'zh-Hant': '顯示礦石內部的顏色分布。', 'ja': '鉱石内部の色分布を表示する。',
        'ko': '광석 내부의 색 분포를 표시한다.', 'de': 'Zeigt die Farbverteilung im Erz.',
        'fr': 'Affiche la répartition des couleurs dans le minerai.', 'es': 'Muestra la distribución de color dentro del mineral.',
        'ru': 'Показывает распределение цвета внутри руды.', 'pt-BR': 'Mostra a distribuição de cor dentro do minério.'},
    '没有缺点的终极切割方案': {
        'en': 'The ultimate cutting plan, with no drawbacks.',
        'zh-Hant': '沒有缺點的終極切割方案。', 'ja': '欠点のない究極のカット方案。',
        'ko': '결점 없는 궁극의 절단 방식.', 'de': 'Der ultimative Schnittplan ohne Nachteile.',
        'fr': 'Le plan de taille ultime, sans inconvénient.', 'es': 'El plan de corte definitivo, sin desventajas.',
        'ru': 'Идеальный план огранки, без недостатков.', 'pt-BR': 'O plano de corte definitivo, sem desvantagens.'},
    '其中存储的酸液': {
        'en': 'A canister for the liquid sprayer. The acid inside can treat minerals with weak acid resistance.',
        'zh-Hant': '用於噴液裝置的一種液罐。其中存儲的酸液可用於處理酸抗性弱的礦物。',
        'ja': '噴霧装置用の液缶。中の酸は酸耐性の弱い鉱物の処理に使える。',
        'ko': '분사 장치용 액체통. 안의 산은 산 저항이 약한 광물 처리에 쓸 수 있다.',
        'de': 'Ein Kanister für das Sprühgerät. Die Säure darin behandelt Mineralien mit schwacher Säureresistenz.',
        'fr': 'Un réservoir pour le pulvérisateur. L’acide qu’il contient traite les minéraux peu résistants aux acides.',
        'es': 'Un depósito para el pulverizador. El ácido que contiene trata minerales con poca resistencia ácida.',
        'ru': 'Канистра для распылителя. Кислота внутри обрабатывает минералы со слабой кислотостойкостью.',
        'pt-BR': 'Um recipiente para o pulverizador. O ácido dentro trata minerais com baixa resistência ácida.'},
    '能抑制腐化的扩散': {
        'en': 'A canister for the liquid sprayer. It suppresses the spread of corruption but cannot reverse it.',
        'zh-Hant': '用於噴液裝置的一種液罐。能抑制腐化的擴散，但不能逆轉腐化。',
        'ja': '噴霧装置用の液缶。腐敗の拡散を抑えるが、元に戻すことはできない。',
        'ko': '분사 장치용 액체통. 부패의 확산을 억제하지만 되돌릴 수는 없다.',
        'de': 'Ein Kanister für das Sprühgerät. Er hemmt die Ausbreitung von Verfall, macht ihn aber nicht rückgängig.',
        'fr': 'Un réservoir pour le pulvérisateur. Il freine la corruption sans pouvoir l’inverser.',
        'es': 'Un depósito para el pulverizador. Frena la propagación de la corrupción pero no la revierte.',
        'ru': 'Канистра для распылителя. Сдерживает распространение скверны, но не обращает его.',
        'pt-BR': 'Um recipiente para o pulverizador. Freia a propagação da corrupção, mas não a reverte.'},
    '用于注射器': {
        'en': 'Used with the syringe.',
        'zh-Hant': '用於注射器。', 'ja': '注射器に使う。', 'ko': '주사기에 사용한다.',
        'de': 'Wird mit der Spritze verwendet.', 'fr': 'S’utilise avec la seringue.',
        'es': 'Se usa con la jeringa.', 'ru': 'Используется со шприцем.', 'pt-BR': 'Usado com a seringa.'},
    '将种子注入矿石': {
        'en': 'Used with the brass piercer. Injects seeds into ore, leaving corruption that keeps spreading.',
        'zh-Hant': '用於黃銅穿刺器。將種子注入礦石，留下可以繼續擴散的腐化。',
        'ja': '真鍮の穿刺器に使う。鉱石に種を注入し、広がり続ける腐敗を残す。',
        'ko': '황동 천자기에 사용한다. 광석에 씨앗을 주입해 계속 퍼지는 부패를 남긴다.',
        'de': 'Für den Messingdurchstecher. Injiziert Samen ins Erz und hinterlässt weiterlaufenden Verfall.',
        'fr': 'Pour le perceur en laiton. Injecte des graines dans le minerai et laisse une corruption qui se propage.',
        'es': 'Para el perforador de latón. Inyecta semillas en el mineral y deja una corrupción que sigue extendiéndose.',
        'ru': 'Для латунного пробойника. Вводит семена в руду, оставляя распространяющуюся скверну.',
        'pt-BR': 'Para o perfurador de latão. Injeta sementes no minério e deixa corrupção que continua se espalhando.'},
    '耐用的普通锯条': {
        'en': 'A durable standard saw blade; suited to low-hardness rock.',
        'zh-Hant': '耐用的普通鋸條，適合加工低硬度岩石。',
        'ja': '丈夫な標準ののこ刃。硬度の低い岩石の加工に向く。',
        'ko': '튼튼한 표준 톱날. 경도가 낮은 암석 가공에 적합하다.',
        'de': 'Ein robustes Standard-Sägeblatt; geeignet für Gestein geringer Härte.',
        'fr': 'Une lame standard robuste ; adaptée à la roche peu dure.',
        'es': 'Una hoja estándar resistente; adecuada para roca de baja dureza.',
        'ru': 'Прочное стандартное полотно; подходит для камня низкой твёрдости.',
        'pt-BR': 'Uma lâmina padrão resistente; adequada para rocha de baixa dureza.'},
    '选用以生体组织为主的原矿': {
        'en': 'Holding the blueprint lets you make repair grease canisters of the matching quality at the tool station, using ore that is mainly living tissue.',
        'zh-Hant': '持有圖紙即可在工具站選用以生體組織為主體的原礦，製作對應品質的修補脂罐。',
        'ja': '設計図があれば、工具台で生体組織を主とする原石を選び、対応品質の補修脂缶を作れる。',
        'ko': '도면이 있으면 공구대에서 생체 조직이 주된 원석을 선택해 해당 품질의 수리 그리스통을 만들 수 있다.',
        'de': 'Mit dem Bauplan lassen sich an der Werkbank Reparaturfettkanister passender Qualität aus überwiegend lebendem Gewebe herstellen.',
        'fr': 'Avec le plan, on fabrique à l’établi des réservoirs de graisse de réparation de qualité correspondante, à partir de minerai majoritairement vivant.',
        'es': 'Con el plano se fabrican en el banco de herramientas depósitos de grasa de reparación de la calidad correspondiente, usando mineral mayoritariamente de tejido vivo.',
        'ru': 'С чертежом на верстаке можно делать канистры ремонтной смазки нужного качества из руды, основу которой составляют живые ткани.',
        'pt-BR': 'Com o projeto, dá-se para produzir na bancada recipientes de graxa de reparo da qualidade correspondente, usando minério de tecido vivo.'},
    '持有图纸即可在工具站消耗材料制作道具': {
        'en': 'Holding the blueprint lets you craft the item at the tool station by spending materials.',
        'zh-Hant': '持有圖紙即可在工具站消耗材料製作道具。',
        'ja': '設計図があれば、工具台で材料を消費して道具を作れる。',
        'ko': '도면이 있으면 공구대에서 재료를 소비해 도구를 제작할 수 있다.',
        'de': 'Mit dem Bauplan lässt sich der Gegenstand an der Werkbank unter Materialeinsatz herstellen.',
        'fr': 'Avec le plan, on fabrique l’objet à l’établi en consommant des matériaux.',
        'es': 'Con el plano se fabrica el objeto en el banco de herramientas consumiendo materiales.',
        'ru': 'С чертежом предмет изготавливается на верстаке за материалы.',
        'pt-BR': 'Com o projeto, o item é fabricado na bancada consumindo materiais.'},
}


def desc_all(desc: str):
    for k, v in DESC.items():
        if k in desc:
            return dict(v)
    return None


result = {}
stats = {'loc': 0, 'zh': 0, 'manual': 0}

for fname in ('tools.json', 'indulgences.json', 'books.json', 'consumables.json', 'blueprints.json'):
    p = DATA / fname
    if not p.exists():
        continue
    for it in json.loads(p.read_text(encoding='utf-8')):
        zh = it.get('zh')
        if not zh:
            continue
        row = {'names': {}, 'descs': {}}

        nm = from_key(it.get('locName')) or from_zh(zh)
        if nm:
            row['names'] = nm
            stats['loc'] += 1
        elif zh in FLUORO:
            row['names'] = dict(FLUORO[zh])
            stats['manual'] += 1
        elif zh.startswith('制作图纸：'):
            inner = zh[len('制作图纸：'):]
            base = from_key(None) or from_zh(inner) or FLUORO.get(inner)
            if base:
                row['names'] = {L: BP_PREFIX[L] + base.get(L, inner) for L in LANGS}
                stats['manual'] += 1
        if not row['names']:
            row['names'] = {L: (to_hant(zh) if L == 'zh-Hant' else zh) for L in LANGS}
            stats['zh'] += 1

        ds = from_key(it.get('locDesc'))
        if ds:
            row['descs'] = ds
        elif it.get('descZh'):
            manual = desc_all(it['descZh'])
            if not manual:
                # 1.0.6：新消耗品的描述再试一次用中文原文反查 locres（官方九语言）
                manual = from_zh(it['descZh'])
            row['descs'] = manual if manual else {L: (to_hant(it['descZh']) if L == 'zh-Hant' else it['descZh']) for L in LANGS}
        result[zh] = row

OUT.write_text(json.dumps(result, ensure_ascii=False, indent=1, sort_keys=True) + '\n', encoding='utf-8')

# 检查各语言还有多少条直接等于中文（未翻）
lines = [f'{OUT.name}: {len(result)} 个物品',
         f'  名称：locres/中文反查 {stats["loc"]}，规则/手写 {stats["manual"]}，仅转换 {stats["zh"]}']
for L in LANGS:
    n = sum(1 for v in result.values() if v['names'].get(L) in (None, '') or not v['names'].get(L))
    lines.append(f'  {L:8s} 名称缺失 {n}')
(PROJ / '_items_i18n.txt').write_text('\n'.join(lines), encoding='utf-8')
print('done')
