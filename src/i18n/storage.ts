/**
 * 「矿石仓储」页的文案。名词全部取游戏本地化：
 *   矿石仓储 = Ore Storage（`OreStoragePages/...`）
 *   自动整理 = Auto-Sort
 *   仓库 I/II/III = Storage Room I/II/III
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

export const STORAGE_TITLE: Record<LocaleKey, string> = {
	'zh-CN': '矿石仓储',
	en: 'Ore Storage',
	'zh-Hant': '礦石倉儲',
	ja: '鉱石倉庫',
	ko: '광석 창고',
	de: 'Erzlager',
	fr: 'Entrepôt de minerai',
	es: 'Almacén de Minerales',
	ru: 'Склад руды',
	'pt-BR': 'Depósito de Minério',
};

/** 四个升级项的名字 */
export const STORAGE_GROUPS: Record<LocaleKey, Record<string, string>> = {
	'zh-CN': { autoSort: '自动整理', storage1: '仓库 I', storage2: '仓库 II', storage3: '仓库 III' },
	en: { autoSort: 'Auto-Sort', storage1: 'Storage Room I', storage2: 'Storage Room II', storage3: 'Storage Room III' },
	'zh-Hant': { autoSort: '自動整理', storage1: '倉庫 I', storage2: '倉庫 II', storage3: '倉庫 III' },
	ja: { autoSort: '自動整理', storage1: '倉庫 I', storage2: '倉庫 II', storage3: '倉庫 III' },
	ko: { autoSort: '자동 정리', storage1: '창고 I', storage2: '창고 II', storage3: '창고 III' },
	de: {
		autoSort: 'Automatisch sortieren',
		storage1: 'Lagerraum I',
		storage2: 'Lagerraum II',
		storage3: 'Lagerraum III',
	},
	fr: {
		autoSort: 'Rangement automatique',
		storage1: 'Entrepôt I',
		storage2: 'Entrepôt II',
		storage3: 'Entrepôt III',
	},
	es: {
		autoSort: 'Ordenar automáticamente',
		storage1: 'Almacén I',
		storage2: 'Almacén II',
		storage3: 'Almacén III',
	},
	ru: {
		autoSort: 'Автоматическая раскладка',
		storage1: 'Хранилище I',
		storage2: 'Хранилище II',
		storage3: 'Хранилище III',
	},
	'pt-BR': {
		autoSort: 'Organizar Automaticamente',
		storage1: 'Depósito I',
		storage2: 'Depósito II',
		storage3: 'Depósito III',
	},
};

/** 仓库 II / III 表格里的「开放」那一行（那一级是解锁，不是扩容） */
export const STORAGE_OPEN: Record<LocaleKey, string> = {
	'zh-CN': '开放',
	en: 'Open',
	'zh-Hant': '開放',
	ja: '開放',
	ko: '개방',
	de: 'Öffnen',
	fr: 'Ouvrir',
	es: 'Abrir',
	ru: 'Открыть',
	'pt-BR': 'Abrir',
};
