// 雪碧图位置计算（astro.config.mjs 与组件共用）。
// src/data/ui-sprite.json 由 scripts/build-icon-sprite.py 生成（列数/行数见 JSON，每格 96px）。
// 百分比定位：mask-size = 列数×100% 行数×100%，mask-position = 列/(列数-1)、行/(行数-1)。
import uiSprite from '../data/ui-sprite.json';

// 任意雪碧图（ui-sprite / tools-sprite …）通用的几何工具
export function spriteGeometry(sprite) {
	const size = `${sprite.cols * 100}% ${sprite.rows * 100}%`;
	const fmt = (n) => (Number.isInteger(n) ? String(n) : n.toFixed(4).replace(/0+$/, '').replace(/\.$/, ''));
	function pos(name) {
		const ic = sprite.icons[name];
		if (!ic) throw new Error(`雪碧图里没有图标 ${name}，先跑 scripts/build-icon-sprite.py`);
		const x = sprite.cols > 1 ? (ic.col / (sprite.cols - 1)) * 100 : 0;
		const y = sprite.rows > 1 ? (ic.row / (sprite.rows - 1)) * 100 : 0;
		return `${fmt(x)}% ${fmt(y)}%`;
	}
	return { size, pos };
}

const mainSprite = spriteGeometry(uiSprite);
export const SPRITE_SIZE = mainSprite.size;

export function spritePos(name) {
	return mainSprite.pos(name);
}
