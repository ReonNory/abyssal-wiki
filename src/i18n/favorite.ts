/**
 * 顶栏「收藏本站」按钮文案（2026-12-17）。
 * 浏览器不允许网页直接写入收藏夹，按钮只负责提示快捷键。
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

export interface FavoriteUI {
	label: string;
	tip: string;
}

export const FAVORITE_UI: Record<LocaleKey, FavoriteUI> = {
	'zh-CN': {
		label: '收藏本站',
		tip: '按 Ctrl + D（Mac：⌘ + D）把本站加入浏览器收藏夹。',
	},
	en: {
		label: 'Bookmark this site',
		tip: 'Press Ctrl + D (⌘ + D on Mac) to add this site to your browser bookmarks.',
	},
	'zh-Hant': {
		label: '收藏本站',
		tip: '按 Ctrl + D（Mac：⌘ + D）將本站加入瀏覽器書籤。',
	},
	ja: {
		label: 'お気に入り登録',
		tip: 'Ctrl + D（Mac では ⌘ + D）でこのサイトをブラウザのブックマークに追加できます。',
	},
	ko: {
		label: '즐겨찾기 추가',
		tip: 'Ctrl + D(Mac에서는 ⌘ + D)를 눌러 이 사이트를 브라우저 북마크에 추가하세요.',
	},
	de: {
		label: 'Lesezeichen',
		tip: 'Mit Strg + D (⌘ + D auf dem Mac) diese Seite in den Browser-Lesezeichen speichern.',
	},
	fr: {
		label: 'Ajouter aux favoris',
		tip: 'Appuyez sur Ctrl + D (⌘ + D sur Mac) pour ajouter ce site à vos favoris.',
	},
	es: {
		label: 'Añadir a favoritos',
		tip: 'Pulsa Ctrl + D (⌘ + D en Mac) para añadir este sitio a tus marcadores.',
	},
	ru: {
		label: 'В закладки',
		tip: 'Нажмите Ctrl + D (⌘ + D на Mac), чтобы добавить сайт в закладки браузера.',
	},
	'pt-BR': {
		label: 'Adicionar aos favoritos',
		tip: 'Pressione Ctrl + D (⌘ + D no Mac) para adicionar este site aos favoritos do navegador.',
	},
};

export function favoriteUI(locale: string): FavoriteUI {
	return FAVORITE_UI[locale as LocaleKey] ?? FAVORITE_UI['zh-CN'];
}
