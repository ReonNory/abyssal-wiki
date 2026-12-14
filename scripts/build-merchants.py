"""生成商人数据：分类、多语言名称、矿物统计（原矿商人）、描述。"""
import json
import re
from collections import defaultdict
from pathlib import Path

D = Path(r"F:\wiki\src\data")
LANGS = ["en", "zh-Hant", "ja", "ko", "de", "fr", "es", "ru", "pt-BR"]

mins = json.loads((D / "minerals.json").read_text(encoding="utf-8"))
loc = json.loads((D / "localization.json").read_text(encoding="utf-8"))


def clean(s):
    return re.sub(r"<[^>]*>", "", s or "").strip()


def zh(v):
    return clean(v.get("zh"))


# 名称 → locres 条目
name_index = {}
for v in loc.values():
    z = zh(v)
    if z:
        name_index.setdefault(z, v)

# 原矿商人统计
ore_merchants = defaultdict(lambda: {"lics": set(), "ores": set()})
for m in mins:
    for lic, arr in (m.get("sources") or {}).items():
        for item in arr:
            parts = item.split("|")
            if len(parts) == 2:
                nm = parts[0]
                ore_merchants[nm]["lics"].add(lic)
                ore_merchants[nm]["ores"].add(m["name"])

# 数据名 → 展示名
ALIAS = {"玉石与颜料商人": "玉石商人"}

GROUPS = [
    ("原矿商人", [
        "水晶商人", "矿工代表", "集市商人", "内贼", "考古学者", "玉石商人",
        "通气管样本中间人", "宝石饲育者", "矿权继承人", "信鼠训练师", "清垢工",
        "特许供货代表", "侵入体清除工头", "俱乐部供货人",
    ]),
    ("杂货商", ["梅森，工具商", "“茶商”卡玛拉·萨赫尼", "卖书的放贷人"]),
    ("委托人", ["收藏家", "缎白夫人", "大图书馆颜料师", "矿物猎人", "莱因霍尔德，前跛行者", "香水大师"]),
    ("收购商", ["矿石收购商", "奥利弗，遗物收购人", "抱匣人", "威廉明娜，寰茵目录长", "灰衣来客"]),
    # 神秘商人不在 14 位原矿商人的固定名单里，但有 7 档执照的供货记录（57 种矿物），
    # 按用户 2026-12-14 要求归到「其他客人」组。它没有矿石表之外的介绍文本。
    # 珠宝协会外勤员（2026-12-14 加）：负责登记执照、收会费，页面是手续费表
    ("其他客人", ["异象研究者", "神秘商人", "珠宝协会外勤员"]),
]

# 找描述的搜索词（全名可能在长句里只出现一部分）

# 锚点需与侧边栏链接一致
ANCHOR = {
    "梅森，工具商": "梅森",
    "“茶商”卡玛拉·萨赫尼": "卡玛拉",
    "卖书的放贷人": "放贷人",
    "莱因霍尔德，前跛行者": "莱因霍尔德",
    "奥利弗，遗物收购人": "奥利弗",
    "威廉明娜，寰茵目录长": "威廉明娜",
}

SEARCH = {
    "梅森，工具商": "梅森",
    "“茶商”卡玛拉·萨赫尼": "卡玛拉",
    "卖书的放贷人": "放贷人",
    "莱因霍尔德，前跛行者": "莱因霍尔德",
    "奥利弗，遗物收购人": "奥利弗",
    "威廉明娜，寰茵目录长": "威廉明娜",
}


def find_desc(name):
    key = SEARCH.get(name, name)
    for v in loc.values():
        z = zh(v)
        if len(z) > 12 and key in z:
            return v
    return None


# 手工写的描述（游戏本地化里没有现成的介绍句）。首次生成时用；之后以 merchants.json 里的值为准。
# 神秘商人在游戏里不说话、只会「……」，来源页只写一句来历。
HAND_DESC = {
    # 内贼（2026-12-15 用户截图）：locres key /676DCA0848CFE3D29B8FF5ABA810CE32，含第二段「未经鉴定」说明
    "内贼": {
        "zh-CN": "开尔文父子石化的员工，从公司管辖的矿工手里低价收走这些矿石，再转手卖给你——再自然不过的生意。\n这些矿石未经鉴定，甚至可能毫无价值。不过也可能藏有稀有的宝石。",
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
    # 梅森（2026-12-15 用户根据游戏内台词改的简介，来源：剧情与文本「梅森的工具商」对话）
    "梅森，工具商": {
        "zh-CN": "住在两个社区旁的工具商",
        "en": "A tool merchant who lives near the two neighbourhoods",
        "zh-Hant": "住在兩個社區旁的工具商",
        "ja": "二つの区画のそばに住む道具商",
        "ko": "두 동네 근처에 사는 도구 상인",
        "de": "Ein Werkzeughändler, der neben den beiden Vierteln wohnt",
        "fr": "Un marchand d’outils qui habite près des deux quartiers",
        "es": "Un comerciante de herramientas que vive cerca de las dos comunidades",
        "ru": "Торговец инструментами, живущий рядом с двумя общинами",
        "pt-BR": "Um comerciante de ferramentas que mora perto dos dois bairros",
    },
    # 水晶商人的介绍在 locres 里有官方九语言（key /233995724EBACA89EC9EB98021488B04），
    # 但那句里只有「水晶」没有「水晶商人」，find_desc() 匹配不到，所以写在这里
    "水晶商人": {
        "zh-CN": "在众多宝石级矿物中，水晶的价格相对亲民，不过珍稀的巨型晶洞依然能够售出不菲的价格。",
        "en": "Among the many gem-grade minerals, crystal is relatively affordable, but rare giant geodes can still fetch a high price.",
        "zh-Hant": "在眾多寶石級礦物中，水晶的價格相對親民，不過珍稀的巨型晶洞依然能夠售出不菲的價格。",
        "ja": "数ある宝石級の鉱物の中で、水晶は比較的手頃だ。ただし、希少な巨大晶洞にはかなりの高値がつく。",
        "ko": "보석급 광물 중 수정은 비교적 저렴한 편이지만, 희귀한 거대 정동은 여전히 높은 값에 팔린다.",
        "de": "Unter den Edelsteinmineralien ist Quarz recht erschwinglich. Seltene Riesengeoden können trotzdem stattliche Preise erzielen.",
        "fr": "Parmi les nombreux minéraux de qualité gemme, le cristal est relativement abordable, mais les géodes géantes rares peuvent encore se vendre à un prix élevé.",
        "es": "Entre los minerales con calidad de gema, el cuarzo suele ser asequible. Aun así, las raras geodas gigantes pueden alcanzar precios elevados.",
        "ru": "Среди множества драгоценных минералов кристаллы относительно доступны по цене, но редкие гигантские жеоды всё ещё могут принести немалую сумму.",
        "pt-BR": "Entre os minerais de qualidade gemológica, os cristais são relativamente acessíveis. Ainda assim, geodos gigantes e raros podem valer muito.",
    },
    "矿工代表": {
        "zh-CN": "下城区的居民普遍贫困，而矿工则是其中最为困苦的一类。正因如此，那些稍具行动力的人往往会设法绕过层层中间商，寻求直接交易。",
        "en": "Residents of the Lower District are generally impoverished, and miners are among the most destitute. As a result, those with a bit of initiative often try to bypass layers of middlemen and seek direct trade.",
        "zh-Hant": "下城區的居民普遍貧困，而礦工則是其中最為困苦的一類。正因如此，那些稍具行動力的人往往會設法繞過層層中間商，尋求直接交易。",
        "ja": "下層街には貧しい住民が多い。その中でも、鉱夫の暮らしはとりわけ厳しい。少しでも行動力のある者は、何人もの仲買人を通さずに済むよう、直接の取引相手を探す。",
        "ko": "하성구 주민은 대체로 가난하고, 그중에서도 광부들은 형편이 가장 어렵습니다. 그래서 조금이라도 나서 보는 사람들은 여러 중간 상인을 거치지 않고 직접 거래할 방법을 찾습니다.",
        "de": "Die Bewohner der Unterstadt sind meist arm, die Bergleute am ärmsten. Darum versuchen die Tatkräftigeren unter ihnen oft, die vielen Zwischenhändler zu umgehen und direkt zu verkaufen.",
        "fr": "Les habitants du quartier bas sont généralement pauvres, et les mineurs sont les plus misérables d'entre eux. C'est pourquoi ceux qui ont un peu d'initiative essaient souvent de contourner les intermédiaires pour négocier directement.",
        "es": "Los residentes del distrito bajo son generalmente pobres, y los mineros son los más desfavorecidos. Por eso, aquellos con un poco de iniciativa a menudo intentan evitar a los intermediarios y buscar transacciones directas.",
        "ru": "Жители Нижнего города в основном бедны, а шахтёры — самые обездоленные из них. Поэтому те, у кого есть хоть какая-то инициатива, часто пытаются обойти многочисленных посредников и договориться о прямой продаже.",
        "pt-BR": "Os moradores do Distrito Inferior costumam ser pobres, e os mineiros estão entre os que mais sofrem. Por isso, os que têm alguma iniciativa tentam contornar os muitos intermediários para negociar diretamente.",
    },
    "集市商人": {
        "zh-CN": "这名商人常在红陶集市出没，偶尔也会把那里的滞销矿物带到这里。",
        "en": "This merchant often appears at the Terracotta Market and occasionally brings unsold minerals from there here.",
        "zh-Hant": "這名商人常在紅陶集市出沒，偶爾也會把那裡的滯銷礦物帶到這裡。",
        "ja": "紅陶市によく顔を出す商人。ときどき、そこで売れ残った鉱物をここへ持ち込む。",
        "ko": "홍도 시장에 자주 모습을 드러내는 상인. 가끔 그곳에서 팔리지 않고 남은 광물을 이곳으로 가져옵니다.",
        "de": "Dieser Händler ist oft auf dem Terrakotta-Basar anzutreffen. Gelegentlich bringt er Mineralien mit, die dort liegen geblieben sind.",
        "fr": "Ce marchand rôde souvent au Bazar de la Poterie Rouge et apporte parfois ici les minerais invendus de là-bas.",
        "es": "Este comerciante suele dejarse ver por el Bazar de Cerámica Roja. De vez en cuando trae aquí las menas que no ha logrado vender allí.",
        "ru": "Этот торговец часто бывает на Базаре красной керамики. Иногда он привозит оттуда залежавшиеся минералы.",
        "pt-BR": "Este comerciante aparece muito no Mercado Terracota. Às vezes traz para cá os minerais que não venderam por lá.",
    },
    "神秘商人": {
        "zh-CN": "来历不明的矿石商人。",
        "en": "An ore merchant of unknown origin.",
        "zh-Hant": "來歷不明的礦石商人。",
        "ja": "素性の知れない鉱石商人。",
        "ko": "내력을 알 수 없는 광석 상인.",
        "de": "Ein Erzhändler unbekannter Herkunft.",
        "fr": "Un marchand de minerai d'origine inconnue.",
        "es": "Comerciante de minerales. Se desconoce su procedencia.",
        "ru": "Торговец рудой, о происхождении которого ничего не известно.",
        "pt-BR": "Um comerciante de minério de origem desconhecida.",
    },
    # 缎白夫人：locres 里的人物介绍（/085F0B0B…、/188B7BC5…，两条中文相同九语言齐全）。
    # 曾经被 find_desc() 抓成「代一位不愿留名的上城区客人订制的饰品…」委托文本，
    # 列表页一直显示的是委托内容（2026-12-14 用户截图核对后修正）。
    "缎白夫人": {
        "zh-CN": "缎白夫人是上城区某些贵族沙龙的礼仪顾问，她带来的委托往往来自那些不愿在朱红馆留下姓名、却仍需要珠宝维持体面、或完成某场社交交易的人。",
        "en": "Satin-White Lady is an etiquette consultant for noble salons in the Upper District. She often brings commissions from people who would rather keep their names out of Vermilion House’s records but need jewellery to keep up appearances or seal a social bargain.",
        "zh-Hant": "緞白夫人是上城區某些貴族沙龍的禮儀顧問，她帶來的委託往往來自那些不願在朱紅館留下姓名、卻仍需要珠寶維持體面、或完成某場社交交易的人。",
        "ja": "緞白夫人は、上層区のいくつかの貴族サロンで礼儀作法の顧問を務める。体面を保つため、あるいは社交の場で取引をまとめるために宝飾品は要る。だが、朱紅館に名を残したくはない。夫人が持ち込む依頼は、そうした客からのものが多い。",
        "ko": "단백 부인은 상성구 일부 귀족 살롱의 예법 고문입니다. 부인이 가져오는 의뢰는 대개 주홍관에 이름을 남기기는 꺼리지만, 체면을 지키거나 사교계의 거래를 성사시키는 데 보석이 필요한 사람들에게서 옵니다.",
        "de": "Madame Seidenweiß ist Etiketteberaterin in einigen adligen Salons der Oberstadt. Ihre Aufträge stammen oft von Menschen, die im Purpurgemach keinen Namen hinterlassen wollen, aber dennoch Schmuck brauchen, um ihr Ansehen zu wahren oder ein gesellschaftliches Geschäft abzuschließen.",
        "fr": "Madame Satin Blanc est conseillère en étiquette auprès de certains salons aristocratiques du quartier supérieur. Elle apporte souvent les commandes de personnes qui souhaitent garder l’anonymat à la Maison Écarlate, mais ont tout de même besoin de bijoux pour tenir leur rang ou conclure un arrangement mondain.",
        "es": "La señora Satén Blanco es asesora de etiqueta en algunos salones aristocráticos del Distrito Alto. Los encargos que trae suelen proceder de quienes no quieren dejar su nombre en la Mansión Escarlata, pero aun así necesitan joyas para guardar las apariencias o cerrar algún trato social.",
        "ru": "Госпожа Атласная Белизна — консультант по этикету в некоторых аристократических салонах Верхнего города. Поручения, которые она приносит, часто исходят от тех, кто не желает оставлять своё имя в Алом павильоне, но всё же нуждается в драгоценностях для поддержания репутации или завершения светской сделки.",
        "pt-BR": "A Dama Branca de Cetim é consultora de etiqueta de certos salões aristocráticos do Distrito Superior. Suas encomendas costumam vir de pessoas que não querem deixar o nome na Casa Vermelha, mas ainda precisam de joias para manter as aparências ou concluir algum acordo social.",
    },
    # locres 里的人物介绍（/0BC9C44C…）写的是「开尔文父子石化的摄影师」，
    # 但用户给出游戏内台词「我是开尔文父子公司的雇佣摄影师」——本地化里这家公司
    # 有 Petrochemical / 无 Petrochemical 两种写法，按用户指认取后者。
    # 注意：merchants.json 里已有 descZh 时第 175 行的沿用逻辑优先，这段是重建时的兜底。
    "异象研究者": {
        "zh-CN": "开尔文父子公司的雇佣摄影师，对矿石中出现的异象很感兴趣。",
        "en": "A hired photographer for Kelvin & Son, very interested in anomalies appearing in ore.",
        "zh-Hant": "開爾文父子公司的僱用攝影師，對礦石中出現的異象很感興趣。",
        "ja": "ケルビン父子社に雇われている写真家。鉱石に現れる異象に強い関心を抱いている。",
        "ko": "켈빈 앤 선에 고용된 사진사. 광석 속에서 나타나는 이상 현상에 관심이 많다.",
        "de": "Ein angestellter Fotograf bei Kelvin & Sohn, der sich sehr für Anomalien in Erzen interessiert.",
        "fr": "Photographe salarié chez Kelvin & Fils, très intéressé par les anomalies qui apparaissent dans le minerai.",
        "es": "Fotógrafo contratado por Kelvin & Sons, muy interesado en las anomalías que aparecen en los minerales.",
        "ru": "Наёмный фотограф компании «Кельвин и сын», интересуется аномалиями в руде.",
        "pt-BR": "Fotógrafo contratado da Kelvin & Filho, muito interessado nas anomalias que aparecem no minério.",
    },
}

# 已有数据里的人工描述要保住：重跑只更新名单与统计，不覆盖descZh / descs / locName / names。
# （2026-12-14 踩过：直线重跑会把 11 条人物介绍冲成台词或空，见项目记忆。）
prev = {}
p_prev = D / "merchants.json"
if p_prev.exists():
    try:
        for it in json.loads(p_prev.read_text(encoding="utf-8")).get("items", []):
            prev[it["zh"]] = it
    except Exception:
        prev = {}


rows = []
for group, names in GROUPS:
    for n in names:
        data_name = None
        for k in ore_merchants:
            if ALIAS.get(k) == n or k == n:
                data_name = k
                break
        stat = ore_merchants.get(data_name) if data_name else None
        entry = name_index.get(n)
        names_i18n = {}
        if entry:
            for l in LANGS:
                names_i18n[l] = clean(entry.get(l))
        # 名字：无 locres 命中时沿用旧值（带标点的长名靠 patch-merchant-names 补过）
        old = prev.get(n) or {}
        if not names_i18n.get("en") and old.get("names"):
            names_i18n = dict(old["names"])
        # 描述：优先沿用旧值，其次手工表，最后才去 locres 搜
        if old.get("descZh"):
            desc_zh = old["descZh"]
            desc_i18n = dict(old.get("descs") or {})
        elif n in HAND_DESC:
            desc_zh = HAND_DESC[n]["zh-CN"]
            desc_i18n = {L: HAND_DESC[n][L] for L in LANGS}
        else:
            d = find_desc(n)
            desc_i18n = {}
            desc_zh = ""
            if d:
                desc_zh = zh(d)
                for l in LANGS:
                    desc_i18n[l] = clean(d.get(l))

        row = {
            "group": group,
            "zh": n,
            "names": names_i18n,
            "anchor": ANCHOR.get(n, n),
            "oreCount": len(stat["ores"]) if stat else None,
            "licCount": len(stat["lics"]) if stat else None,
            "descZh": desc_zh,
            "descs": desc_i18n,
        }
        if old.get("locName"):
            row["locName"] = old["locName"]
        if old.get("locDesc"):
            row["locDesc"] = old["locDesc"]
        rows.append(row)

(D / "merchants.json").write_text(json.dumps({"langs": LANGS, "items": rows}, ensure_ascii=False, indent=1), encoding="utf-8")

rep = [f"条目 {len(rows)}"]
for r in rows:
    extra = f' 矿{r["oreCount"]} 执照{r["licCount"]}' if r["oreCount"] else ""
    rep.append(f'  [{r["group"]}] {r["zh"]:<20}{extra}  描述:{"有" if r["descZh"] else "无"}')
Path(r"F:\wiki\_merch_rep.txt").write_text("\n".join(rep), encoding="utf-8")
print("done")
