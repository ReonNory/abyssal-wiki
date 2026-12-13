// 矿物的 11 个大类。顺序即页面与侧边栏的显示顺序。
// slug 用于路由：/minerals/<slug>（各语言同样：/<lang>/minerals/<slug>）
// en 用游戏本地化的官方英文名（来自 data/minerals-i18n.json 的 categories），
// 不要自己直译，否则侧边栏和页面标题会对不上。
export const MINERAL_CATEGORIES = [
	{ slug: 'precious-gems', zh: '贵晶', en: 'Noble Crystal' },
	{ slug: 'quartz', zh: '水晶', en: 'Crystal' },
	{ slug: 'diamond', zh: '金刚石', en: 'Diamond' },
	{ slug: 'corundum', zh: '刚玉', en: 'Corundum' },
	{ slug: 'jade-like', zh: '类玉宝石', en: 'Jadelike Gems' },
	{ slug: 'organic', zh: '生体组织', en: 'Living Tissue' },
	{ slug: 'noble-metal', zh: '贵金属', en: 'Precious Metals' },
	{ slug: 'base-metal', zh: '贱金属', en: 'Base Metals' },
	{ slug: 'rock', zh: '岩石', en: 'Rock' },
	{ slug: 'anomalous', zh: '异质', en: 'Otherness' },
	{ slug: 'waste', zh: '废料', en: 'Scrap' },
];
