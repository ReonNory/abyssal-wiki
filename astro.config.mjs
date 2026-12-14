// @ts-check
import { defineConfig } from 'astro/config';
import mdx from '@astrojs/mdx';
import starlight from '@astrojs/starlight';
import { MINERAL_CATEGORIES } from './src/data/mineral-categories.js';
import sidebarHant from './src/data/sidebar-labels.json';

// 侧边栏的中文 label -> 各语言（scripts/build-sidebar-labels.py 生成，优先取游戏官方译名）。
// Starlight 的 sidebar 只支持逐条写 translations，这里在定义完数组后统一套一层。
function withHant(items) {
	return items.map((it) => {
		const out = { ...it };
		const row = it.label ? sidebarHant[it.label] : undefined;
		if (row && typeof row === 'object') {
			const tr = { ...(it.translations ?? {}) };
			for (const [lang, value] of Object.entries(row)) {
				// 注意 key 用 'zh-TW'：Starlight 按 locales 里的 lang 字段匹配，
				// 繁体的 lang 是 zh-TW（locale key 才是 zh-Hant）
				const key = lang === 'zh-Hant' ? 'zh-TW' : lang;
				if (value && !tr[key]) tr[key] = value;
			}
			if (Object.keys(tr).length) out.translations = tr;
		}
		if (Array.isArray(it.items)) out.items = withHant(it.items);
		return out;
	});
}

// ─────────────────────────────────────────────────────────────
// 部署地址由环境变量控制，本地开发不用设。
//   SITE_URL  例如 https://yourname.github.io
//   SITE_BASE 例如 /repo-name（用户站 <名字>.github.io 则不需要）
// 这两个值由 .github/workflows/deploy.yml 自动注入，平时不用手动填。
// ─────────────────────────────────────────────────────────────
const SITE_URL = process.env.SITE_URL;
const SITE_BASE = process.env.SITE_BASE;

// 侧边栏的图标：Starlight 的侧边栏项不支持插图，只能按 href 后缀匹配加 ::after。
// URL 必须带上 base 前缀，所以在这里拼 CSS。
// 矿物 11 个大类来自 MINERAL_CATEGORIES；矿石异象和遗物是两个单独条目，
// 图标素材同样是游戏 UIMisc/Texture 里解的（见 scripts/extract-ui-icon.py）。
const SIDEBAR_ICONS = [
	...MINERAL_CATEGORIES.map((c) => ({
		href: `/minerals/${c.slug}`,
		icon: `/icons/minerals/${c.slug}.png`,
	})),
	// 珠宝匠常识下面两节用同一个显微镜图标（游戏图鉴里这本书就是这么标的）
	{ href: '/lapidary/mineral', icon: '/icons/microscope.png' },
	{ href: '/lapidary/other', icon: '/icons/microscope.png' },
	{ href: '/anomalies', icon: '/icons/oddities.png' },
	{ href: '/relics', icon: '/icons/relic.png' },
	// 石碑三座与「刻面加工」的图标不放侧边栏了（2026-12-14 用户反馈）：
	// 那几张是细线稿，缩到 13px 后糊成一片，看不清。页面标题上那枚大的保留。
];

const SIDEBAR_ICON_CSS = SIDEBAR_ICONS.map(({ href, icon }) => {
	const url = `${SITE_BASE || ''}${icon}`;
	// 用 mask + currentColor 而不是直接把 PNG 当背景：
	// 侧边栏选中项背景会变成米黄、文字转深色，白色图会看不见（用户 2026-12-14 指出）。
	// 这样做图标颜色始终跟文字一致，选中/悬停都自动跟着变。
	return (
		`nav a[href$="${href}"]::after{` +
		`content:"";display:inline-block;width:13px;height:13px;` +
		`margin-inline-start:.45em;vertical-align:-2px;opacity:.8;` +
		`background-color:currentColor;` +
		`-webkit-mask:url("${url}") center / contain no-repeat;` +
		`mask:url("${url}") center / contain no-repeat}`
	);
}).join('\n') +
	// 选中项（当前页）背景是米黄、文字是 --sl-color-text-invert，
	// 光靠 currentColor 在这条链接上不稳定（图标会和背景糊在一起），这里显式钉死。
	'\nnav a[aria-current="page"]::after{background-color:var(--sl-color-text-invert);opacity:1}';

// 站点标题与首页大标题旁的图标（同样需要 base 前缀，用 CSS 变量传给 custom.css）
const ICON_VARS_CSS = `:root{--icon-document:url("${SITE_BASE || ''}/icons/document.png");` +
	`--icon-codex:url("${SITE_BASE || ''}/icons/codex.png");` +
	`--icon-world:url("${SITE_BASE || ''}/icons/world.png");}`;

// 首页书架的背景图。CSS 里手写 url('/xxx') 不会自动带 base 前缀（线上会 404），
// 所以在这里统一拼好，组件通过 var(--bg-*) 引用。
const BG_VARS_CSS =
	`:root{--bg-wallpaper:url("${SITE_BASE || ''}/bg/wallpaper.jpg");` +
	`--bg-shelfwood:url("${SITE_BASE || ''}/books/shelf-wood.jpg");` +
	// 全站背景魔法阵（除首页）：从石碑界面提取的 T_Rune_01
	`--bg-rune:url("${SITE_BASE || ''}/icons/steles/rune-circle.png");}`;

export default defineConfig({
	...(SITE_URL ? { site: SITE_URL } : {}),
	...(SITE_BASE ? { base: SITE_BASE } : {}),
	integrations: [
		starlight({
			// 站点名。「朱红馆」是游戏内主角店铺的官方译名（取自游戏本地化）
			title: {
				'zh-CN': '朱红馆书架',
				en: 'Vermilion House Bookshelf',
				'zh-TW': '朱紅館書架',
				ja: '朱紅館本棚',
				ko: '주홍관 책장',
				de: 'Purpurgemach-Bücherregal',
				fr: 'Bibliothèque de la Maison Écarlate',
				es: 'Estantería de la Mansión Escarlata',
				ru: 'Книжная полка Алого павильона',
				'pt-BR': 'Estante da Casa Vermelha',
			},
			description: '游戏资料与攻略百科',
			defaultLocale: 'root',
			locales: {
				// 中文放在根路径，页面地址不带 /zh-cn 前缀
				root: { label: '简体中文', lang: 'zh-CN' },
				en: { label: 'English', lang: 'en' },
				'zh-Hant': { label: '繁體中文', lang: 'zh-TW' },
				ja: { label: '日本語', lang: 'ja' },
				ko: { label: '한국어', lang: 'ko' },
				de: { label: 'Deutsch', lang: 'de' },
				fr: { label: 'Français', lang: 'fr' },
				es: { label: 'Español', lang: 'es' },
				ru: { label: 'Русский', lang: 'ru' },
				'pt-BR': { label: 'Português (BR)', lang: 'pt-BR' },
			},
			// 顶栏右侧那个图标：覆盖成 Steam 商店页（见 src/components/SocialIcons.astro）。
			// Starlight 的 social 配置只认内置图标名、没有 steam，所以那套配置不用了。
			// 覆盖页脚：加一行「数据对应游戏版本」标注（见 src/components/Footer.astro）
			components: {
				Footer: './src/components/Footer.astro',
				SocialIcons: './src/components/SocialIcons.astro',
				// 站点固定深色主题，主题切换器没有意义，覆盖成空组件（见该文件注释）
				ThemeSelect: './src/components/ThemeSelect.astro',
			},
			// 关掉右侧「本页内容」目录栏，标题已经够明确
			tableOfContents: false,
			// 字体：思源宋体（Source Han Serif），子集化后的 woff2 放在 public/fonts/
			// @font-face 在这里注入，是为了让 URL 带上 GitHub Pages 的 base 前缀
			customCss: ['./src/styles/custom.css'],
			head: [
				{
					// 界面固定深色（用户 2026-12-13 说明）。除了设 data-theme，
					// 还要写 localStorage——Starlight 的客户端脚本会读它，否则会被覆盖回浅色。
					// 2026-12-13：主题切换器已经覆盖成空组件（见 components.ThemeSelect），
					// 所以这段是唯一入口，改动它等于改全站配色。
					tag: 'script',
					content: `try{localStorage.setItem('starlight-theme','dark')}catch(e){}document.documentElement.dataset.theme='dark';`,
				},
				{
					tag: 'link',
					attrs: {
						rel: 'preload',
						href: `${SITE_BASE || ''}/fonts/SourceHanSerifCN-Regular.woff2`,
						as: 'font',
						type: 'font/woff2',
						crossorigin: 'anonymous',
					},
				},
				{
					tag: 'style',
					content: [
						`@font-face{font-family:'Source Han Serif CN';src:url('${SITE_BASE || ''}/fonts/SourceHanSerifCN-Regular.woff2') format('woff2');font-weight:400;font-style:normal;font-display:swap}`,
						`@font-face{font-family:'Source Han Serif CN';src:url('${SITE_BASE || ''}/fonts/SourceHanSerifCN-Bold.woff2') format('woff2');font-weight:700;font-style:normal;font-display:swap}`,
					].join('\n'),
				},
				{
					// 侧边栏矿物分类图标（见文件顶部 SIDEBAR_ICON_CSS）
					tag: 'style',
					content: SIDEBAR_ICON_CSS,
				},
				{
					// 图标 URL 变量（带 base 前缀），供 custom.css 使用
					tag: 'style',
					content: ICON_VARS_CSS,
				},
				{
					// 首页书架背景图 URL 变量（带 base 前缀），供 ShelfHome.astro 使用
					tag: 'style',
					content: BG_VARS_CSS,
				},
				{
					// 关掉 Ctrl+K / Cmd+K 唤起搜索弹窗的快捷键（用户 2026-12-13 要求）。
					// 在捕获阶段拦下，早于 Starlight 自己的监听。
					tag: 'script',
					content: `document.addEventListener('keydown',function(e){if((e.ctrlKey||e.metaKey)&&(e.key==='k'||e.key==='K')){e.preventDefault();e.stopImmediatePropagation();}},true);`,
				},
			],
			// 侧边栏：珠宝匠常识（复刻游戏内图鉴，两节各自独立成页），矿物展开为分类
			sidebar: withHant([
				{
					label: '珠宝匠常识',
					translations: { en: "Lapidary's Lore" },
					items: [
						{
							label: '矿物属性',
							translations: { en: 'Mineral properties' },
							link: '/lapidary/mineral',
						},
						{
							label: '其他知识',
							translations: { en: 'Miscellanea' },
							link: '/lapidary/other',
						},
						{
							label: '设定整理',
							translations: { en: 'Lore notes' },
							link: '/lapidary/lore',
						},
					],
				},
				{
					label: '矿物',
					translations: { en: 'Minerals' },
					// 11 个大类各自独立成页：/minerals/<slug>
					items: [
						...MINERAL_CATEGORIES.map((c) => ({
							label: c.zh,
							translations: { en: c.en },
							link: `/minerals/${c.slug}`,
						})),
						// 矿石仓储不是矿物类别，是店铺设施；按用户 2026-12-14 要求放在矿物组最后一项，不带图标
						{ label: '矿石仓储', link: '/minerals/storage' },
					],
				},
				{
					label: '异物',
					// 官方英文是 Oddities（游戏本地化「异物」词条），不是 Anomalies
					translations: { en: 'Oddities' },
					items: [
						{ label: '矿石异象', translations: { en: 'Ore Anomalies' }, link: '/anomalies' },
						{ label: '遗物', translations: { en: 'Relics' }, link: '/relics' },
					],
				},
				{
					label: '石碑',
					collapsed: true,
					items: [
						{ label: '合一石碑', link: '/stele/unity' },
						{ label: '催化石碑', link: '/stele/catalyst' },
						{ label: '辐光石碑', link: '/stele/radiant' },
					],
				},
				{
					label: '货源',
					translations: { en: 'Sources' },
					items: [
						{
							label: '原矿商人',
							collapsed: true,
							items: [
								{ label: '水晶商人', link: '/merchants/crystalmonger' },
								{ label: '矿工代表', link: '/merchants/miners-delegate' },
								{ label: '集市商人', link: '/merchants/terracotta-trader' },
								{ label: '内贼', link: '/merchants/inside-man' },
								{ label: '考古学者', link: '/merchants/archaeologist' },
								{ label: '玉石商人', link: '/merchants/jademonger' },
								{ label: '通气管样本中间人', link: '/merchants/snorkel-sample-broker' },
								{ label: '宝石饲育者', link: '/merchants/gem-breeder' },
								{ label: '矿权继承人', link: '/merchants/mining-rights-heiress' },
								{ label: '信鼠训练师', link: '/merchants/courier-rat-trainer' },
								{ label: '清垢工', link: '/merchants/pipe-descaler' },
								{ label: '特许供货代表', link: '/merchants/licensed-supply-agent' },
								{ label: '侵入体清除工头', link: '/merchants/intrusion-removal-foreman' },
								{ label: '俱乐部供货人', link: '/merchants/club-supplier' },
							],
						},
						{
							label: '杂货商',
							collapsed: true,
							items: [
								{ label: '梅森，工具商', link: '/merchants/mason-ironmonger' },
								{ label: '“茶商”卡玛拉·萨赫尼', link: '/merchants/tea-merchant' },
								{ label: '卖书的放贷人', link: '/merchants/book-selling-moneylender' },
							],
						},
						{
							label: '委托人',
							collapsed: true,
							items: [
								{ label: '收藏家', link: '/merchants/collector' },
								{ label: '缎白夫人', link: '/merchants/satin-white-lady' },
								{ label: '大图书馆颜料师', link: '/merchants/great-library-pigment-master' },
								{ label: '矿物猎人', link: '/hunts' },
								{ label: '莱因霍尔德，前跛行者', link: '/merchants/reinhold-former-limper' },
								{ label: '香水大师', link: '/merchants/master-perfumer' },
							],
						},
						{
							label: '收购商',
							collapsed: true,
							items: [
								{ label: '矿石收购商', link: '/merchants/ore-buyer' },
								{ label: '奥利弗，遗物收购人', link: '/merchants/oliver-relic-buyer' },
								{ label: '抱匣人', link: '/merchants/the-case-bearer' },
								{ label: '威廉明娜，寰茵目录长', link: '/merchants/wilhelmina-catalog-master-of-vasternity' },
								{ label: '灰衣来客', link: '/merchants/grey-clad-visitor' },
							],
						},
						{
							label: '其他客人',
							collapsed: true,
							items: [
								{ label: '异象研究者', link: '/merchants/anomaly-researcher' },
								{ label: '神秘商人', link: '/merchants/mystery-merchant' },
								{ label: '珠宝协会外勤员', link: '/merchants/association-officer' },
							],
						},
					],
				},
				{
					label: '刻面加工',
					translations: { en: 'Faceting' },
					collapsed: true,
					// 2026-12-14：分成两个工位页，原来的 /faceting 就是宝石刻面台
					items: [
						{ label: '宝石刻面台', link: '/faceting' },
						{ label: '饰品制作台', link: '/faceting/jewelry' },
					],
				},
				{ label: '成就', translations: { en: 'Achievements' }, link: '/achievements' },
				{ slug: 'changelog' },
			]),
		}),
	],
});
