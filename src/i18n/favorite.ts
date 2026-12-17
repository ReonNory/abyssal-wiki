/**
 * 顶栏 / 手机菜单「收藏本站」按钮文案（2026-12-17）。
 * 浏览器不允许网页直接写入收藏夹，按钮只负责提示快捷键 / 浏览器菜单。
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
	mobileTip: string;
}

export const FAVORITE_UI: Record<LocaleKey, FavoriteUI> = {
	'zh-CN': {
		label: '收藏本站',
		tip: '按 Ctrl + D（Mac：⌘ + D）把本站加入浏览器收藏夹。',
		mobileTip: '在浏览器菜单里选择「添加书签」或「收藏」，即可收藏本站。',
	},
	en: {
		label: 'Bookmark this site',
		tip: 'Press Ctrl + D (⌘ + D on Mac) to add this site to your browser bookmarks.',
		mobileTip: 'Open your browser menu and choose "Add bookmark" to save this site.',
	},
	'zh-Hant': {
		label: '收藏本站',
		tip: '按 Ctrl + D（Mac：⌘ + D）將本站加入瀏覽器書籤。',
		mobileTip: '在瀏覽器選單裡選擇「加入書籤」或「收藏」，即可收藏本站。',
	},
	ja: {
		label: 'お気に入り登録',
		tip: 'Ctrl + D（Mac では ⌘ + D）でこのサイトをブラウザのブックマークに追加できます。',
		mobileTip: 'ブラウザのメニューから「ブックマークに追加」を選ぶと、このサイトを保存できます。',
	},
	ko: {
		label: '즐겨찾기 추가',
		tip: 'Ctrl + D(Mac에서는 ⌘ + D)를 눌러 이 사이트를 브라우저 북마크에 추가하세요.',
		mobileTip: '브라우저 메뉴에서 "북마크에 추가"를 선택하면 이 사이트를 저장할 수 있습니다.',
	},
	de: {
		label: 'Lesezeichen',
		tip: 'Mit Strg + D (⌘ + D auf dem Mac) diese Seite in den Browser-Lesezeichen speichern.',
		mobileTip: 'Wähle im Browsermenü „Lesezeichen hinzufügen“, um diese Seite zu speichern.',
	},
	fr: {
		label: 'Ajouter aux favoris',
		tip: 'Appuyez sur Ctrl + D (⌘ + D sur Mac) pour ajouter ce site à vos favoris.',
		mobileTip: 'Dans le menu du navigateur, choisissez « Ajouter aux favoris » pour enregistrer ce site.',
	},
	es: {
		label: 'Añadir a favoritos',
		tip: 'Pulsa Ctrl + D (⌘ + D en Mac) para añadir este sitio a tus marcadores.',
		mobileTip: 'En el menú del navegador elige «Añadir a marcadores» para guardar este sitio.',
	},
	ru: {
		label: 'В закладки',
		tip: 'Нажмите Ctrl + D (⌘ + D на Mac), чтобы добавить сайт в закладки браузера.',
		mobileTip: 'В меню браузера выберите «Добавить в закладки», чтобы сохранить этот сайт.',
	},
	'pt-BR': {
		label: 'Adicionar aos favoritos',
		tip: 'Pressione Ctrl + D (⌘ + D no Mac) para adicionar este site aos favoritos do navegador.',
		mobileTip: 'No menu do navegador, escolha "Adicionar aos favoritos" para salvar este site.',
	},
};

export function favoriteUI(locale: string): FavoriteUI {
	return FAVORITE_UI[locale as LocaleKey] ?? FAVORITE_UI['zh-CN'];
}
