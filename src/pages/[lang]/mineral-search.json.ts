import type { APIRoute, GetStaticPaths } from 'astro';
import { buildMineralSearchFeed } from '../../utils/mineral-search';

const langs = ['en', 'zh-Hant', 'ja', 'ko', 'de', 'fr', 'es', 'ru', 'pt-BR'] as const;

export function getStaticPaths() {
	return langs.map((lang) => ({ params: { lang } }));
}

/** 其余 9 种语言的矿物搜索数据。 */
export const GET: APIRoute = ({ params }) =>
	new Response(JSON.stringify(buildMineralSearchFeed(params.lang as (typeof langs)[number])), {
		headers: { 'content-type': 'application/json; charset=utf-8' },
	});
