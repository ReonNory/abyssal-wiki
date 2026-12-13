/**
 * 表格分页按钮的通用文案。
 *
 * 刻面页的切法表和猎人页的常规名录共用这套（两边都是「每页 N 行 + 上一页/下一页」）。
 * 页码本身用 `1 / 5` 这种纯数字形式，不参与翻译。
 *
 * 2026-12-13：原来分页文案只写在 faceting.ts 的 zh-CN 里，其余九种语言回退英文
 * Prev/Next——违背「界面只用一种语言」，所以抽到这里并按语言补齐。
 */
export type PagerLocale =
	| 'zh-CN' | 'en' | 'zh-Hant' | 'ja' | 'ko'
	| 'de' | 'fr' | 'es' | 'ru' | 'pt-BR';

export interface PagerUI {
	/** 上一页按钮文字 */
	prev: string;
	/** 下一页按钮文字 */
	next: string;
	/** 分页容器的 aria-label */
	label: string;
}

export const pagerUI: Record<PagerLocale, PagerUI> = {
	'zh-CN': { prev: '上一页', next: '下一页', label: '表格分页' },
	en: { prev: 'Previous', next: 'Next', label: 'Table pages' },
	'zh-Hant': { prev: '上一頁', next: '下一頁', label: '表格分頁' },
	ja: { prev: '前へ', next: '次へ', label: '表のページ送り' },
	ko: { prev: '이전', next: '다음', label: '표 페이지' },
	de: { prev: 'Zurück', next: 'Weiter', label: 'Tabellenseiten' },
	fr: { prev: 'Précédent', next: 'Suivant', label: 'Pages du tableau' },
	es: { prev: 'Anterior', next: 'Siguiente', label: 'Páginas de la tabla' },
	ru: { prev: 'Назад', next: 'Вперёд', label: 'Страницы таблицы' },
	'pt-BR': { prev: 'Anterior', next: 'Próximo', label: 'Páginas da tabela' },
};
