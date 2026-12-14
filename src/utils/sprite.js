// 雪碧图位置计算（astro.config.mjs 与组件共用）。
// src/data/ui-sprite.json 由 scripts/build-icon-sprite.py 生成（6 列 × 3 行，每格 96px）。
// 百分比定位：mask-size = 列数×100% 行数×100%，mask-position = 列/(列数-1)、行/(行数-1)。
import uiSprite from '../data/ui-sprite.json';

export const SPRITE_SIZE = `${uiSprite.cols * 100}% ${uiSprite.rows * 100}%`;

export function spritePos(name) {
	const ic = uiSprite.icons[name];
	if (!ic) throw new Error(`ui-sprite.json 里没有图标 ${name}，先跑 scripts/build-icon-sprite.py`);
	const x = uiSprite.cols > 1 ? (ic.col / (uiSprite.cols - 1)) * 100 : 0;
	const y = uiSprite.rows > 1 ? (ic.row / (uiSprite.rows - 1)) * 100 : 0;
	const fmt = (n) => (Number.isInteger(n) ? String(n) : n.toFixed(4).replace(/0+$/, '').replace(/\.$/, ''));
	return `${fmt(x)}% ${fmt(y)}%`;
}
