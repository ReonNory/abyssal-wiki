/**
 * 石碑三座的页面文案。
 * 标题与介绍全部取游戏本地化里的官方译名（用 scripts/lookup-zh.py 查的）：
 *   合一石碑 = Unity Stele / 合一の石碑 / Einheitsstele …
 *   催化石碑 = Catalyst Stele / 触媒の石碑 / Katalysestele …
 *   辐光石碑 = Radiant Stele / 輻光の石碑 / Strahlenstele …
 */
export type LocaleKey =
	| 'zh-CN'
	| 'en'
	| 'zh-Hant'
	| 'ja'
	| 'ko'
	| 'de'
	| 'fr'
	| 'es'
	| 'ru'
	| 'pt-BR';

/** 三个子页的 slug（顺序与侧边栏一致） */
export const STELE_SLUGS = ['unity', 'catalyst', 'radiant'] as const;

export const STELE_TITLES: Record<LocaleKey, Record<string, string>> = {
	'zh-CN': { unity: '合一石碑', catalyst: '催化石碑', radiant: '辐光石碑' },
	en: { unity: 'Unity Stele', catalyst: 'Catalyst Stele', radiant: 'Radiant Stele' },
	'zh-Hant': { unity: '合一石碑', catalyst: '催化石碑', radiant: '輻光石碑' },
	ja: { unity: '合一の石碑', catalyst: '触媒の石碑', radiant: '輻光の石碑' },
	ko: { unity: '합일 비석', catalyst: '촉매 비석', radiant: '광휘 비석' },
	de: { unity: 'Einheitsstele', catalyst: 'Katalysestele', radiant: 'Strahlenstele' },
	fr: { unity: 'Stèle d’unité', catalyst: 'Stèle de catalyse', radiant: 'Stèle de Radiance' },
	es: { unity: 'Monolito de la Unidad', catalyst: 'Monolito catalizador', radiant: 'Monolito de radiancia' },
	ru: { unity: 'Стела единения', catalyst: 'Каталитическая стела', radiant: 'Стела сияния' },
	'pt-BR': { unity: 'Estela da União', catalyst: 'Estela Catalisadora', radiant: 'Estela Radiante' },
};

/** 游戏内石碑界面上的那句介绍（locres 原文） */
export const STELE_DESCS: Record<LocaleKey, Record<string, string>> = {
	'zh-CN': {
		unity: '合一石碑对应金属“水银”，能让矿石表面生长出相同矿物类型的新结构。',
		catalyst: '催化石碑对应金属“银”，能将多个矿石转化为单个高价值矿石。',
		radiant: '辐光对应金属“金”，能提升矿石的品质。',
	},
	en: {
		unity: 'The Unity Stele is associated with mercury. It grows new structures of the same mineral type on the surface of the ore.',
		catalyst: 'The Catalyst Stele corresponds to the metal “silver” and can turn several pieces of ore into a single piece of high-value ore.',
		radiant: 'Radiance corresponds to the metal “gold” and can improve the quality of ore.',
	},
	'zh-Hant': {
		unity: '合一石碑對應金屬「水銀」，能讓礦石表面長出相同礦物類型的新結構。',
		catalyst: '催化石碑對應金屬「銀」，能將多塊礦石轉化為單塊高價值礦石。',
		radiant: '輻光對應金屬「金」，能提升礦石品質。',
	},
	ja: {
		unity: '合一の石碑が対応する金属は「水銀」。鉱石の表面に、同じ種類の鉱物からなる新たな構造を成長させる。',
		catalyst: '触媒の石碑に対応する金属は「銀」。複数の鉱石を、価値の高い一つの鉱石に転化できる。',
		radiant: '輻光の石碑に対応する金属は「金」。鉱石の品質を高められる。',
	},
	ko: {
		unity: '합일 비석은 금속 ‘수은’에 대응하며, 광석 표면에 같은 광물 종류의 새로운 구조가 자라나게 할 수 있습니다.',
		catalyst: '촉매 비석은 금속 ‘은’에 대응합니다. 여러 광석을 가치가 높은 광석 하나로 바꿀 수 있습니다.',
		radiant: '광휘 비석은 금속 ‘금’에 대응하며 광석의 품질을 높일 수 있습니다.',
	},
	de: {
		unity: 'Die Einheitsstele entspricht dem Metall „Quecksilber“. Sie lässt auf der Erzoberfläche neue Strukturen desselben Mineraltyps wachsen.',
		catalyst: 'Die Katalysestele entspricht dem Metall „Silber“ und kann mehrere Erze in ein einziges wertvolles Erz umwandeln.',
		radiant: 'Die Strahlungslichtstele entspricht dem Metall „Gold“ und kann die Qualität von Erz erhöhen.',
	},
	fr: {
		unity: 'Associée au mercure, la stèle d’unité fait pousser de nouvelles structures du même type de minéral à la surface du minerai.',
		catalyst: 'Associée à l’argent, la stèle de catalyse transforme plusieurs minerais en un seul minerai de grande valeur.',
		radiant: 'Associée à l’or, la stèle de radiance permet d’améliorer la qualité du minerai.',
	},
	es: {
		unity: 'El Monolito de la Unidad está asociado al mercurio. Hace crecer nuevas estructuras del mismo tipo de mineral en la superficie de la mena.',
		catalyst: 'El monolito catalizador está asociado al metal «plata» y puede convertir varias menas en una sola mena de gran valor.',
		radiant: 'El Monolito de radiancia corresponde al metal «oro» y puede mejorar la calidad del mineral.',
	},
	ru: {
		unity: 'Стела единения соответствует металлу «ртуть» и позволяет вырастить на поверхности руды новые структуры из того же минерала.',
		catalyst: 'Каталитическая стела соответствует металлу «серебро» и превращает несколько кусков руды в один более ценный.',
		radiant: 'Стеле сияния соответствует металл «золото». Она может повысить качество руды.',
	},
	'pt-BR': {
		unity: 'A Estela da União corresponde ao metal "mercúrio" e faz crescer novas estruturas do mesmo tipo de mineral na superfície do minério.',
		catalyst: 'A Estela Catalisadora corresponde ao metal "prata" e pode transformar vários minérios em uma única peça de alto valor.',
		radiant: 'A radiância corresponde ao metal "ouro" e pode melhorar a qualidade do minério.',
	},
};
