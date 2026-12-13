"""赌石页的术语翻译。
货源类型 / 状态 / 拍卖场次 这些在游戏本地化里没有对应词条（是查询工具的内部 ID），
属于人工翻译，需要和官方译名区分开。"""
import json
from pathlib import Path

D = Path(r"F:\wiki\src\data")
LANGS = ["en", "zh-Hant", "ja", "ko", "de", "fr", "es", "ru", "pt-BR"]

KINDS = {
    "赌石": {"en": "Gamble ore", "zh-Hant": "賭石", "ja": "賭け石", "ko": "도박 원석",
             "de": "Risikoerz", "fr": "Minerai de pari", "es": "Mineral de apuesta",
             "ru": "Азартная руда", "pt-BR": "Minério de aposta"},
    "小粒": {"en": "Small piece", "zh-Hant": "小粒", "ja": "小粒", "ko": "소립",
             "de": "Kleinstück", "fr": "Petit morceau", "es": "Pieza pequeña",
             "ru": "Мелкий кусок", "pt-BR": "Pedaço pequeno"},
    "晶洞": {"en": "Geode", "zh-Hant": "晶洞", "ja": "晶洞", "ko": "정동",
             "de": "Geode", "fr": "Géode", "es": "Geoda", "ru": "Жеода", "pt-BR": "Geodo"},
    "钻芯": {"en": "Core sample", "zh-Hant": "鑽芯", "ja": "コア試料", "ko": "코어 시료",
             "de": "Bohrkern", "fr": "Carotte de forage", "es": "Testigo de sondeo",
             "ru": "Керн", "pt-BR": "Testemunho de sondagem"},
    "彩料": {"en": "Colour stock", "zh-Hant": "彩料", "ja": "彩料", "ko": "채색 원료",
             "de": "Farbmaterial", "fr": "Matériau coloré", "es": "Material de color",
             "ru": "Цветное сырьё", "pt-BR": "Material colorido"},
    "培育": {"en": "Cultivated", "zh-Hant": "培育", "ja": "育成", "ko": "배양",
             "de": "Gezüchtet", "fr": "Cultivé", "es": "Cultivado", "ru": "Выращенный", "pt-BR": "Cultivado"},
    "金属矿": {"en": "Metal ore", "zh-Hant": "金屬礦", "ja": "金属鉱", "ko": "금속광",
               "de": "Metallerz", "fr": "Minerai métallique", "es": "Mineral metálico",
               "ru": "Металлическая руда", "pt-BR": "Minério metálico"},
    "拆料回收": {"en": "Salvage", "zh-Hant": "拆料回收", "ja": "解体回収", "ko": "해체 회수",
                 "de": "Abbruchware", "fr": "Récupération", "es": "Recuperación",
                 "ru": "Демонтаж", "pt-BR": "Recuperação"},
    "遗存": {"en": "Remnant", "zh-Hant": "遺存", "ja": "遺存", "ko": "유존",
             "de": "Überrest", "fr": "Vestige", "es": "Vestigio", "ru": "Остаток", "pt-BR": "Vestígio"},
    "场次状态货": {"en": "Venue stock", "zh-Hant": "場次狀態貨", "ja": "会場状態品", "ko": "경매장 상태 물품",
                   "de": "Auktionsware", "fr": "Lot de vente", "es": "Lote de subasta",
                   "ru": "Лот аукциона", "pt-BR": "Lote de leilão"},
    "其他": {"en": "Other", "zh-Hant": "其他", "ja": "その他", "ko": "기타",
             "de": "Sonstiges", "fr": "Autre", "es": "Otros", "ru": "Прочее", "pt-BR": "Outros"},
}

STATES = {
    "活化": {"en": "Activated", "zh-Hant": "活化", "ja": "活性化", "ko": "활성화",
             "de": "Aktiviert", "fr": "Activé", "es": "Activado", "ru": "Активация", "pt-BR": "Ativado"},
    "富集": {"en": "Enriched", "zh-Hant": "富集", "ja": "濃縮", "ko": "농축",
             "de": "Angereichert", "fr": "Enrichi", "es": "Enriquecido", "ru": "Обогащение", "pt-BR": "Enriquecido"},
    "伪装": {"en": "Stone skin", "zh-Hant": "石皮包裹", "ja": "石皮", "ko": "석피",
             "de": "Steinhaut", "fr": "Peau de pierre", "es": "Costra de piedra",
             "ru": "Каменная корка", "pt-BR": "Casca de pedra"},
    "遗物": {"en": "Relic", "zh-Hant": "遺物", "ja": "遺物", "ko": "유물",
             "de": "Relikt", "fr": "Relique", "es": "Reliquia", "ru": "Реликвия", "pt-BR": "Relíquia"},
}

VENUES = {
    "内场": {"en": "Inner field", "zh-Hant": "內場", "ja": "内場", "ko": "내장",
             "de": "Innenfeld", "fr": "Champ intérieur", "es": "Campo interior",
             "ru": "Внутреннее поле", "pt-BR": "Campo interno"},
    "外场": {"en": "Outer field", "zh-Hant": "外場", "ja": "外場", "ko": "외장",
             "de": "Außenfeld", "fr": "Champ extérieur", "es": "Campo exterior",
             "ru": "Внешнее поле", "pt-BR": "Campo externo"},
    "特邀场": {"en": "Invite-only", "zh-Hant": "特邀場", "ja": "招待場", "ko": "초대장",
               "de": "Nur auf Einladung", "fr": "Sur invitation", "es": "Solo por invitación",
               "ru": "По приглашению", "pt-BR": "Somente por convite"},
    "拍卖会": {"en": "Auction", "zh-Hant": "拍賣會", "ja": "オークション", "ko": "경매회",
               "de": "Auktion", "fr": "Vente aux enchères", "es": "Subasta",
               "ru": "Аукцион", "pt-BR": "Leilão"},
    "拍卖行": {"en": "Auction house", "zh-Hant": "拍賣行", "ja": "オークション会場", "ko": "경매장",
               "de": "Auktionshaus", "fr": "Maison de vente", "es": "Casa de subastas",
               "ru": "Аукционный дом", "pt-BR": "Casa de leilões"},
}

out = {"langs": LANGS, "kinds": KINDS, "states": STATES, "venues": VENUES}
(D / "ores-i18n.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")

# ── 档位 R0–R9 与执照的对应（R1=铜执照 … R9=大师执照，由用户确认）──
import re
loc = json.loads((D / "localization.json").read_text(encoding="utf-8"))
zh_index = {}
for k, v in loc.items():
    zh = re.sub(r"<[^>]*>", "", v.get("zh") or "").strip()
    if zh:
        zh_index.setdefault(zh, []).append(v)


def lookup(text):
    rows = zh_index.get(text)
    if not rows:
        return None
    out = {}
    for l in LANGS:
        cands = [re.sub(r"<[^>]*>", "", r.get(l) or "").strip() for r in rows]
        cands = [c for c in cands if c]
        out[l] = cands[0] if cands else ""
    return out


LICENSES = ["铜执照", "银执照", "金执照", "水晶执照", "祖母绿执照", "蓝宝石执照", "红宝石执照", "钻石执照", "大师执照"]
INITIAL = {"en": "Initial", "zh-Hant": "初始", "ja": "初期", "ko": "초기",
           "de": "Anfang", "fr": "Initial", "es": "Inicial", "ru": "Начало", "pt-BR": "Inicial"}

tiers = {"R0": {"zh-CN": "初始", **INITIAL}}
for i, lic in enumerate(LICENSES, start=1):
    tiers[f"R{i}"] = {"zh-CN": lic, **(lookup(lic) or {})}

out["tiers"] = tiers
(D / "ores-i18n.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
print("tiers:", {k: v.get("en", "") for k, v in tiers.items()})
