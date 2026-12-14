---
title: 成就
description: 遊戲的成就列表，共 31 項。
---

遊戲共有 **31 項成就**，分為四組。

## 入門與執照（10）

| 成就 | 條件 |
| --- | --- |
| 銅執照 | 取得銅執照 |
| 銀執照 | 取得銀執照 |
| 金執照 | 取得金執照 |
| 水晶執照 | 取得水晶執照 |
| 祖母綠執照 | 取得祖母綠執照 |
| 藍寶石執照 | 取得藍寶石執照 |
| 紅寶石執照 | 取得紅寶石執照 |
| 鑽石執照 | 取得鑽石執照 |
| 大師執照 | 取得大師執照 |
| 有勞關照 | 完成第一份委託。 |

## 製作與挑戰（8）

| 成就 | 條件 |
| --- | --- |
| 我的寶貝 | 製作一枚戒指 |
| 留巧於冊 | 儲存一個飾品方案。 |
| 欲望之紅 | 使用頭戴式放大鏡鑑定一個絕品級礦物。 |
| 可憐可愛 | 取出一塊無雜質的磷葉石 |
| 贗品之王 | 獲得一塊品質達到完美或更高的玻璃。 |
| 不管黑貓白貓 | 撫摸兩種狀態下的貓咪。 |
| 完璧如初 | 將一個礦石的破損度降為 0 |
| 自作自受 | 在拍賣會上買回自己的拍品，或讓自己的拍品流拍。 |

## 收集與經營（9）

| 成就 | 條件 |
| --- | --- |
| 工欲善其事 | 獲得所有工具 |
| 有貸無患 | 備用金達到最高等級 |
| 滿室生輝 | 店鋪吸引力達到最高等級 |
| 小有積蓄 | 持有 200000 存款 |
| 金玉滿堂 | 持有 2000000 存款 |
| 五臟俱全 | 將所有店鋪升級項目升至最高等級。 |
| 初識群石 | 礦物圖鑑完成度達到 30% |
| 石中萬象 | 礦物圖鑑完成度達到 60% |
| 石之全書 | 完成礦物圖鑑 |

## 劇情（4）

<div class="plot-rows">
	<div class="plot-row">
		<div class="plot-card" data-name="第一頸椎" data-desc="獲得巨大寰椎。" tabindex="0">？？？</div>
	</div>
	<div class="plot-row">
		<div class="plot-card" data-name="無邊黑潭" data-desc="完成結局 1" tabindex="0">？？？</div>
		<div class="plot-card" data-name="勿忘我" data-desc="完成結局 2" tabindex="0">？？？</div>
	</div>
	<div class="plot-row">
		<div class="plot-card" data-name="獻給一位王" data-desc="完成冠冕" tabindex="0">？？？</div>
	</div>
</div>

<div class="plot-modal" id="plot-modal" hidden>
	<div class="plot-mask" data-close="1"></div>
	<div class="plot-box">
		<h3 id="pm-title"></h3>
		<div id="pm-confirm">
			<p class="plot-ask">你確定要看嗎？</p>
			<div class="plot-btns">
				<button type="button" id="pm-yes">是</button>
				<button type="button" id="pm-no">否</button>
			</div>
		</div>
		<div id="pm-content" hidden>
			<p class="plot-desc" id="pm-desc"></p>
			<div class="plot-btns"><button type="button" id="pm-close">關閉</button></div>
		</div>
	</div>
</div>

<style>
	.plot-rows { margin-block: 1rem; }
	.plot-row { display: flex; align-items: center; justify-content: center; gap: 0.7rem; margin-block: 0.35rem; line-height: 0; }
	.plot-card {
		border: 1px solid var(--sl-color-gray-6);
		border-radius: 0.5rem;
		background: var(--sl-color-bg-nav);
		cursor: pointer;
		font-weight: 700;
		width: 16rem;
		height: 3.4rem;
		display: flex;
		align-items: center;
		justify-content: center;
		box-sizing: border-box;
		margin: 0;
		transition: border-color 0.15s ease;
	}
	.plot-card:hover { border-color: var(--sl-color-accent-high); }
	.plot-modal { position: fixed; inset: 0; z-index: 80; display: flex; align-items: center; justify-content: center; padding: 1rem; }
	.plot-modal[hidden] { display: none; }
	.plot-mask { position: absolute; inset: 0; background: rgba(0, 0, 0, 0.62); }
	.plot-box {
		position: relative;
		width: min(28rem, 100%);
		background: var(--sl-color-bg-nav);
		border: 1px solid var(--sl-color-gray-6);
		border-radius: 0.6rem;
		padding: 1.2rem 1.3rem 1rem;
		box-shadow: 0 18px 60px rgba(0, 0, 0, 0.45);
		animation: plot-shake 0.45s cubic-bezier(0.36, 0.07, 0.19, 0.97);
	}
	@keyframes plot-shake {
		0%, 100% { transform: translateX(0); }
		15% { transform: translateX(-7px); }
		30% { transform: translateX(6px); }
		45% { transform: translateX(-4px); }
		60% { transform: translateX(3px); }
		80% { transform: translateX(-1.5px); }
	}
	.plot-box h3 { margin: 0 0 0.9rem; font-size: 1.1rem; }
	.plot-ask {
		margin: 0 0 0.9rem;
		color: #ff4d4f;
		text-shadow: 0 0 10px rgba(255, 60, 60, 0.35);
		animation: plot-pulse 2.6s ease-in-out infinite;
	}
	@keyframes plot-pulse {
		0%, 100% { opacity: 1; }
		50% { opacity: 0.62; }
	}
	.plot-desc { margin: 0 0 0.6rem; font-size: var(--sl-text-sm); line-height: 1.8; }
	.plot-btns { display: flex; gap: 0.6rem; justify-content: flex-end; margin-top: 0.8rem; }
	.plot-btns button {
		font: inherit; font-size: var(--sl-text-sm);
		padding: 0.3em 1.1em; border-radius: 0.4rem;
		border: 1px solid var(--sl-color-gray-5);
		background: var(--sl-color-gray-6); color: var(--sl-color-white);
		cursor: pointer;
	}
	@media (prefers-reduced-motion: reduce) { .plot-box, .plot-ask { animation: none; } }
</style>

<script>
	(function () {
		const modal = document.getElementById('plot-modal');
		if (!modal) return;
		const titleEl = document.getElementById('pm-title');
		const descEl = document.getElementById('pm-desc');
		const confirmEl = document.getElementById('pm-confirm');
		const contentEl = document.getElementById('pm-content');
		const box = modal.querySelector('.plot-box');

		const close = () => { modal.hidden = true; };
		const open = (name, desc) => {
			if (box) {
				box.style.animation = 'none';
				void box.offsetWidth;
				box.style.animation = '';
			}
			modal.dataset.name = name;
			if (titleEl) titleEl.textContent = '？？？';
			if (descEl) descEl.textContent = desc;
			if (confirmEl) confirmEl.hidden = false;
			if (contentEl) contentEl.hidden = true;
			modal.hidden = false;
		};

		document.addEventListener('click', (e) => {
			const t = e.target;
			if (!(t instanceof HTMLElement)) return;
			const card = t.closest('.plot-card');
			if (card) {
				open(card.dataset.name || '', card.dataset.desc || '');
				return;
			}
			if (t.closest('[data-close]')) close();
		});

		document.getElementById('pm-no')?.addEventListener('click', close);
		document.getElementById('pm-close')?.addEventListener('click', close);
		document.getElementById('pm-yes')?.addEventListener('click', () => {
			if (titleEl) titleEl.textContent = modal.dataset.name || '';
			if (confirmEl) confirmEl.hidden = true;
			if (contentEl) contentEl.hidden = false;
		});
	})();
</script>
