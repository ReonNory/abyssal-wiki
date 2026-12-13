import { defineCollection } from 'astro:content';
import { docsLoader } from '@astrojs/starlight/loaders';
import { docsSchema } from '@astrojs/starlight/schema';

// ─────────────────────────────────────────────────────────────
// 自定义 generateId：保住路径里的原始大小写。
//
// 为什么需要：Starlight 默认的 generateId 会对每一段路径做 slugify
// （github-slugger），`zh-Hant/index.mdx` 会变成 id `zh-hant`。
// 而 locale key 是 `zh-Hant`，两边对不上，Starlight 就认为这个语言没有
// 首页内容，静默回退成默认语言（中文）——表现是 /zh-Hant/ 和 /pt-BR/
// 的首页标题、描述全是中文。只影响 content collection 的页面；
// `src/pages/[lang]/` 下那些 .astro 页面不走这条路径，所以一直正常。
//
// 规则和默认行为一致，只是不转小写、不剥重音：
//   去掉扩展名 → 每段把空白换成连字符 → 去掉结尾的 /index
// ─────────────────────────────────────────────────────────────
const CONTENT_EXT = /\.(mdx?|markdown|mdown|mkdn|mkd|mdwn)$/i;

function generateId({ entry }) {
	const withoutExt = entry.replace(CONTENT_EXT, '');
	const segments = withoutExt.split('/').map((s) => s.trim().replace(/\s+/g, '-'));
	return segments.join('/').replace(/\/index$/, '');
}

export const collections = {
	docs: defineCollection({ loader: docsLoader({ generateId }), schema: docsSchema() }),
};
