// 2026-12-18：顶部搜索弹窗里的「矿物直达」数据。
// 按当前语言输出：显示名 / 原名（繁中、日文名）/ 英文名 / 类别 / 颜色 / 等级 / 跳转地址。
// 生成静态 JSON（src/pages/mineral-search.json.ts 与 [lang]/mineral-search.json.ts），
// 搜索弹窗打开后按需 fetch，不在每页内联 156 条数据。
import minerals from '../data/minerals.json';
import mineralI18n from '../data/minerals-i18n.json';
import valueMap from '../data/minerals-values.json';
import { MINERAL_CATEGORIES } from '../data/mineral-categories.js';
import { mineralsUI, type LocaleKey } from '../i18n/minerals';

type MineralRow = {
	name: string;
	nameEn: string;
	category: string;
	grade: string;
	color: string;
};

export interface MineralSearchItem {
	name: string;
	zh: string;
	en: string;
	category: string;
	color: string;
	gradeLabel: string;
	href: string;
}

export interface MineralSearchFeed {
	title: string;
	items: MineralSearchItem[];
}

const rows = minerals as unknown as MineralRow[];
const i18nMinerals = (mineralI18n as any).minerals as { zh: string; names: Record<string, string> }[];
const i18nCategories = (mineralI18n as any).categories as Record<string, Record<string, string>>;
const values = valueMap as Record<string, Record<string, string>>;
const nameByZh = new Map(i18nMinerals.map((r) => [r.zh, r.names]));
const slugByCategory = new Map(
	(MINERAL_CATEGORIES as { zh: string; slug: string }[]).map((c) => [c.zh, c.slug]),
);

export function buildMineralSearchFeed(locale: LocaleKey): MineralSearchFeed {
	const ui = mineralsUI[locale];
	const base = import.meta.env.BASE_URL.endsWith('/')
		? import.meta.env.BASE_URL
		: `${import.meta.env.BASE_URL}/`;
	const localePrefix = locale === 'zh-CN' ? '' : `${locale}/`;
	const localValue = (zh: string) =>
		locale === 'zh-CN' || !zh ? zh : (values[zh]?.[locale] ?? zh);
	const localName = (zh: string) =>
		locale === 'zh-CN' ? zh : (nameByZh.get(zh)?.[locale] ?? zh);

	const items = rows.map((m) => {
		const slug = slugByCategory.get(m.category) ?? '';
		return {
			name: localName(m.name),
			zh: m.name,
			en: m.nameEn,
			category: locale === 'zh-CN' ? m.category : (i18nCategories[m.category]?.[locale] ?? m.category),
			color: localValue(m.color),
			gradeLabel: localValue(m.grade),
			href: `${base}${localePrefix}minerals/${slug}/#m-${m.nameEn}`,
		};
	});

	return { title: ui.title, items };
}
