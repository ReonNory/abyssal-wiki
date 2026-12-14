/**
 * 石碑三座的页面文案。
 * 标题一律取游戏本地化里的官方译名（scripts/lookup-zh.py 查过）：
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

/** 内容还没整理，页面先占个位 */
export const STELE_PENDING: Record<LocaleKey, string> = {
	'zh-CN': '内容整理中。',
	en: 'Content coming soon.',
	'zh-Hant': '內容整理中。',
	ja: '内容は準備中です。',
	ko: '내용 준비 중입니다.',
	de: 'Inhalt in Vorbereitung.',
	fr: 'Contenu en préparation.',
	es: 'Contenido en preparación.',
	ru: 'Содержание готовится.',
	'pt-BR': 'Conteúdo em preparação.',
};
