/**
 * 常见问题页的多语言文案。
 * key 与 astro.config.mjs 的 locale 标识一致。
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

export interface FaqUI {
	title: string;
	officialNote: string;
}

export const FAQ_UI: Record<LocaleKey, FaqUI> = {
	'zh-CN': {
		title: '常见问题',
		officialNote: '这是游戏官方 QQ 群和官方 Discord，非 wiki 作者。',
	},
	en: {
		title: 'FAQ',
		officialNote: "These are the game's official QQ group and official Discord server, not the wiki author's.",
	},
	'zh-Hant': {
		title: '常見問題',
		officialNote: '這是遊戲官方 QQ 群和官方 Discord，非 wiki 作者。',
	},
	ja: {
		title: 'よくある質問',
		officialNote: 'これらはゲーム公式の QQ グループと公式 Discord であり、wiki 作者のものではありません。',
	},
	ko: {
		title: '자주 묻는 질문',
		officialNote: '게임 공식 QQ 그룹과 공식 Discord이며, wiki 작성자의 계정이 아닙니다.',
	},
	de: {
		title: 'Häufige Fragen',
		officialNote: 'Das sind die offizielle QQ-Gruppe und der offizielle Discord des Spiels, nicht die des Wiki-Autors.',
	},
	fr: {
		title: 'Questions fréquentes',
		officialNote: 'Ce sont le groupe QQ officiel et le Discord officiel du jeu, pas ceux de l’auteur du wiki.',
	},
	es: {
		title: 'Preguntas frecuentes',
		officialNote: 'Son el grupo oficial de QQ y el Discord oficial del juego, no los del autor de la wiki.',
	},
	ru: {
		title: 'Частые вопросы',
		officialNote: 'Это официальная группа QQ и официальный Discord игры, а не автора вики.',
	},
	'pt-BR': {
		title: 'Perguntas frequentes',
		officialNote: 'São o grupo QQ oficial e o Discord oficial do jogo, não os do autor da wiki.',
	},
};
