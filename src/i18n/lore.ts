/**
 * 「设定整理」页的文案。
 * 这一页专门用来补充游戏内容（世界观、设定、名词解释等），内容陆续补。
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

export const LORE_TITLES: Record<LocaleKey, string> = {
	'zh-CN': '设定整理',
	en: 'Lore notes',
	'zh-Hant': '設定整理',
	ja: '設定整理',
	ko: '설정 정리',
	de: 'Weltnotizen',
	fr: 'Notes de lore',
	es: 'Notas de trasfondo',
	ru: 'Заметки о мире',
	'pt-BR': 'Notas de ambientação',
};

/** 内容还没整理，先占个位 */
export const LORE_PENDING: Record<LocaleKey, string> = {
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
