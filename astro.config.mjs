// @ts-check
import { defineConfig } from 'astro/config';
import mdx from '@astrojs/mdx';
import starlight from '@astrojs/starlight';

// ─────────────────────────────────────────────────────────────
// 部署地址由环境变量控制，本地开发不用设。
//   SITE_URL  例如 https://yourname.github.io
//   SITE_BASE 例如 /repo-name（用户站 <名字>.github.io 则不需要）
// 这两个值由 .github/workflows/deploy.yml 自动注入，平时不用手动填。
// ─────────────────────────────────────────────────────────────
const SITE_URL = process.env.SITE_URL;
const SITE_BASE = process.env.SITE_BASE;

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
			social: [{ icon: 'github', label: 'GitHub', href: 'https://github.com/ReonNory' }],
			// 关掉右侧「本页内容」目录栏，标题已经够明确
			tableOfContents: false,
			// 字体：思源宋体（Source Han Serif），子集化后的 woff2 放在 public/fonts/
			// @font-face 在这里注入，是为了让 URL 带上 GitHub Pages 的 base 前缀
			customCss: ['./src/styles/custom.css'],
			head: [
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
			],
			// 侧边栏：机制概览置顶，矿物总表展开为分类
			sidebar: [
				{ slug: 'start-here' },
				{
					label: '矿物总表',
					translations: { en: 'Mineral index' },
					items: [
						{ label: '贵晶', translations: { en: 'Precious gems' }, link: '/minerals#cat-贵晶' },
						{ label: '水晶', translations: { en: 'Quartz' }, link: '/minerals#cat-水晶' },
						{ label: '金刚石', translations: { en: 'Diamond' }, link: '/minerals#cat-金刚石' },
						{ label: '刚玉', translations: { en: 'Corundum' }, link: '/minerals#cat-刚玉' },
						{ label: '类玉宝石', translations: { en: 'Jade-like' }, link: '/minerals#cat-类玉宝石' },
						{ label: '生体组织', translations: { en: 'Organic' }, link: '/minerals#cat-生体组织' },
						{ label: '贵金属', translations: { en: 'Noble metal' }, link: '/minerals#cat-贵金属' },
						{ label: '贱金属', translations: { en: 'Base metal' }, link: '/minerals#cat-贱金属' },
						{ label: '岩石', translations: { en: 'Rock' }, link: '/minerals#cat-岩石' },
						{ label: '异质', translations: { en: 'Anomalous' }, link: '/minerals#cat-异质' },
						{ label: '废料', translations: { en: 'Waste' }, link: '/minerals#cat-废料' },
					],
				},
				{
					label: '异物',
					translations: { en: 'Anomalies' },
					items: [
						{ label: '矿石异象', translations: { en: 'Ore anomalies' }, link: '/minerals#cat-异质' },
						{ label: '遗物', translations: { en: 'Relics' }, link: '/relics' },
					],
				},
				{ label: '赌石与货源', translations: { en: 'Ore sources' }, link: '/ores' },
				{ label: '刻面加工', translations: { en: 'Faceting' }, link: '/faceting' },
				{ label: '矿物猎人', translations: { en: 'Mineral hunter' }, link: '/hunts' },
				{ slug: 'changelog' },
			],
		}),
	],
});
