import type { APIRoute } from 'astro';
import { buildMineralSearchFeed } from '../utils/mineral-search';

/** 简体中文（根路径）的矿物搜索数据，供顶部搜索弹窗按需 fetch。 */
export const GET: APIRoute = () =>
	new Response(JSON.stringify(buildMineralSearchFeed('zh-CN')), {
		headers: { 'content-type': 'application/json; charset=utf-8' },
	});
