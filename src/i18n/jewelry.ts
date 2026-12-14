/**
 * 「饰品制作台」页的文案，名称与说明全部取游戏本地化。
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

export const JEWELRY_TITLE: Record<LocaleKey, string> = {
	'zh-CN': '饰品制作台',
	en: 'Jewellery Bench',
	'zh-Hant': '飾品製作台',
	ja: '装飾品製作台',
	ko: '장식품 제작대',
	de: 'Schmuckwerkbank',
	fr: 'Établi de bijouterie',
	es: 'Mesa de fabricación de joyería',
	ru: 'Верстак для изготовления украшений',
	'pt-BR': 'Bancada de Joias',
};

export const JEWELRY_DESC: Record<LocaleKey, string> = {
	'zh-CN': '用于制作戒指、项链等饰品的工作台。',
	en: 'A workbench for crafting rings, necklaces and other jewellery.',
	'zh-Hant': '用於製作戒指、項鍊等飾品的工作台。',
	ja: '指輪やネックレスなどのアクセサリーを作る作業台。',
	ko: '반지나 목걸이 같은 장식품을 만드는 작업대.',
	de: 'Eine Werkbank zur Herstellung von Ringen, Halsketten und anderem Schmuck.',
	fr: 'Un établi pour fabriquer des bagues, des colliers et d’autres bijoux.',
	es: 'Banco de trabajo para fabricar joyas como anillos y collares.',
	ru: 'Верстак для изготовления колец, ожерелий и других украшений.',
	'pt-BR': 'Uma bancada para fabricar anéis, colares e outras joias.',
};

/** 两个升级项的名字 */
export const JEWELRY_GROUPS: Record<LocaleKey, Record<string, string>> = {
	'zh-CN': { jewelryType: '饰品类型', componentAtlas: '组件图谱' },
	en: { jewelryType: 'Jewellery Type', componentAtlas: 'Component Atlas' },
	'zh-Hant': { jewelryType: '飾品類型', componentAtlas: '元件圖譜' },
	ja: { jewelryType: '装飾品の種類', componentAtlas: 'パーツ図鑑' },
	ko: { jewelryType: '장식품 종류', componentAtlas: '부품 도감' },
	de: { jewelryType: 'Schmuckart', componentAtlas: 'Komponentenatlas' },
	fr: { jewelryType: 'Type de bijou', componentAtlas: 'Catalogue des composants' },
	es: { jewelryType: 'Tipo de joya', componentAtlas: 'Catálogo de componentes' },
	ru: { jewelryType: 'Тип украшения', componentAtlas: 'Атлас компонентов' },
	'pt-BR': { jewelryType: 'Tipo de Joia', componentAtlas: 'Catálogo de Componentes' },
};

/** 每个升级项解锁了什么（游戏内说明） */
export const JEWELRY_UNLOCKS: Record<LocaleKey, Record<string, string>> = {
	'zh-CN': { jewelryType: '解锁项链制作。', componentAtlas: '新增28种组件。' },
	en: { jewelryType: 'Unlocks necklace crafting.', componentAtlas: 'Adds 28 types of components.' },
	'zh-Hant': { jewelryType: '解鎖項鍊製作。', componentAtlas: '新增28種元件。' },
	ja: { jewelryType: 'ネックレスを作れるようになる。', componentAtlas: 'パーツが28種類増える。' },
	ko: { jewelryType: '목걸이 제작을 해금합니다.', componentAtlas: '구성품 28종이 추가됩니다.' },
	de: { jewelryType: 'Schaltet die Herstellung von Halsketten frei.', componentAtlas: '28 neue Komponenten.' },
	fr: { jewelryType: 'Débloque la fabrication de colliers.', componentAtlas: 'Ajoute 28 composants.' },
	es: { jewelryType: 'Desbloquea la fabricación de collares.', componentAtlas: 'Añade 28 tipos de componentes.' },
	ru: { jewelryType: 'Открывает изготовление ожерелий.', componentAtlas: 'Добавлено 28 видов компонентов.' },
	'pt-BR': { jewelryType: 'Desbloqueia a fabricação de colares.', componentAtlas: 'Adiciona 28 tipos de componentes.' },
};
