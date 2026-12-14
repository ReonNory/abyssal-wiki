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

/** 镶座（1.0.6 新增；数据来自 parse-jewelry-settings.py 生成的 jewelry-settings.json） */
export const JEWELRY_SETTINGS: Record<
	LocaleKey,
	{
		title: string;
		desc: string;
		cols: { cut: string; kind: string; variants: string };
		groups: { concave: string; fitted: string };
		variants: { Prong: string; Bezel: string; HalfBezel: string };
	}
> = {
	'zh-CN': {
		title: '镶座',
		desc: '每款镶座对应一种切法，有三种镶法：爪镶、包镶、半包镶。凹面切法的镶座随「凹面切割」解锁（1.0.6 新增）。',
		cols: { cut: '切法', kind: '类别', variants: '款式' },
		groups: { concave: '凹面切法', fitted: '适配切法' },
		variants: { Prong: '爪镶', Bezel: '包镶', HalfBezel: '半包镶' },
	},
	en: {
		title: 'Settings',
		desc: 'Each setting matches one cut and comes in three types: prongs, bezel and half bezel. Concave-cut settings unlock through the Concave Cutting line (added in 1.0.6).',
		cols: { cut: 'Cut', kind: 'Group', variants: 'Types' },
		groups: { concave: 'Concave cuts', fitted: 'Fitted cuts' },
		variants: { Prong: 'Prongs', Bezel: 'Bezel', HalfBezel: 'Half bezel' },
	},
	'zh-Hant': {
		title: '鑲座',
		desc: '每款鑲座對應一種切法，有三種鑲法：爪鑲、包鑲、半包鑲。凹面切法的鑲座隨「凹面切割」解鎖（1.0.6 新增）。',
		cols: { cut: '切法', kind: '類別', variants: '款式' },
		groups: { concave: '凹面切法', fitted: '適配切法' },
		variants: { Prong: '爪鑲', Bezel: '包鑲', HalfBezel: '半包鑲' },
	},
	ja: {
		title: '石座',
		desc: '各石座は 1 つのカットに対応し、留め方は 3 種類（爪留め・ベゼル・ハーフベゼル）。コンケーブカット用の石座は「コンケーブカット」の強化で解放される（1.0.6 追加）。',
		cols: { cut: 'カット', kind: '区分', variants: '留め方' },
		groups: { concave: 'コンケーブカット', fitted: '対応カット' },
		variants: { Prong: '爪留め', Bezel: 'ベゼル', HalfBezel: 'ハーフベゼル' },
	},
	ko: {
		title: '보석 받침',
		desc: '받침 하나는 커팅 하나에 대응하며, 고정 방식은 프롱·베젤·하프 베젤의 3가지입니다. 오목 커팅용 받침은 "오목 커팅" 강화로 해금됩니다(1.0.6 추가).',
		cols: { cut: '커팅', kind: '구분', variants: '고정 방식' },
		groups: { concave: '오목 커팅', fitted: '호환 커팅' },
		variants: { Prong: '프롱', Bezel: '베젤', HalfBezel: '하프 베젤' },
	},
	de: {
		title: 'Fassungen',
		desc: 'Jede Fassung gehört zu einem Schnitt und gibt es in drei Varianten: Krappen, Zarge und Halbzarge. Fassungen für Konkavschnitte werden über „Konkavschliff" freigeschaltet (in 1.0.6 hinzugefügt).',
		cols: { cut: 'Schnitt', kind: 'Gruppe', variants: 'Varianten' },
		groups: { concave: 'Konkavschnitte', fitted: 'Passende Schnitte' },
		variants: { Prong: 'Krappen', Bezel: 'Zarge', HalfBezel: 'Halbzarge' },
	},
	fr: {
		title: 'Sertissures',
		desc: 'Chaque sertissure correspond à une taille et existe en trois variantes : griffes, serti clos et demi-serti clos. Celles des tailles concaves se débloquent via « Taille concave » (ajouté en 1.0.6).',
		cols: { cut: 'Taille', kind: 'Groupe', variants: 'Variantes' },
		groups: { concave: 'Tailles concaves', fitted: 'Tailles adaptées' },
		variants: { Prong: 'Griffes', Bezel: 'Serti clos', HalfBezel: 'Demi-serti clos' },
	},
	es: {
		title: 'Engastes',
		desc: 'Cada engaste corresponde a una talla y tiene tres variantes: garras, bisel y semibisel. Los de talla cóncava se desbloquean con «Talla cóncava» (añadido en 1.0.6).',
		cols: { cut: 'Talla', kind: 'Grupo', variants: 'Variantes' },
		groups: { concave: 'Tallas cóncavas', fitted: 'Tallas adaptadas' },
		variants: { Prong: 'Garras', Bezel: 'Bisel', HalfBezel: 'Semibisel' },
	},
	ru: {
		title: 'Оправа',
		desc: 'Каждая оправа соответствует одной огранке и бывает трёх видов: крепы, безель и полубезель. Оправа для вогнутых огранок открывается в линии «Вогнутая огранка» (добавлено в 1.0.6).',
		cols: { cut: 'Огранка', kind: 'Категория', variants: 'Варианты' },
		groups: { concave: 'Вогнутые огранки', fitted: 'Подходящие огранки' },
		variants: { Prong: 'Крепы', Bezel: 'Безель', HalfBezel: 'Полубезель' },
	},
	'pt-BR': {
		title: 'Engastes',
		desc: 'Cada engaste corresponde a um corte e tem três variações: garras, engaste contínuo e meio engaste. Os engastes de corte côncavo são liberados pela linha "Corte Côncavo" (adicionado na 1.0.6).',
		cols: { cut: 'Corte', kind: 'Grupo', variants: 'Variações' },
		groups: { concave: 'Cortes côncavos', fitted: 'Cortes compatíveis' },
		variants: { Prong: 'Garras', Bezel: 'Engaste contínuo', HalfBezel: 'Meio engaste' },
	},
};
