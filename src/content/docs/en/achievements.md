---
title: Achievements
description: The game’s achievement list, 31 in total.
---

The game has **31 achievements**, in four groups.

## Getting Started & Licences (10)

| Achievement | Condition |
| --- | --- |
| Copper Licence | Obtain the Copper Licence |
| Silver Licence | Obtain the Silver Licence |
| Gold Licence | Obtain the Gold Licence |
| Quartz Licence | Obtain the Quartz Licence |
| Emerald Licence | Obtain the Emerald Licence |
| Sapphire Licence | Obtain the Sapphire Licence |
| Ruby Licence | Obtain the Ruby Licence |
| Diamond Licence | Obtain the Diamond Licence |
| Master Licence | Obtain the Master Licence |
| At Your Service | Complete your first commission. |

## Crafting & Challenges (8)

| Achievement | Condition |
| --- | --- |
| My Precious | Craft a ring |
| Craft Preserved | Save a jewellery design. |
| The Red of Desire | Identify an Exquisite mineral with the head loupe. |
| Fragile and Fair | Extract an impurity-free phosphophyllite |
| King of Counterfeits | Obtain a piece of glass rated Perfect or better. |
| Black Cat, White Cat | Pet the cat in both states. |
| As Good as New | Reduce an ore's damage to 0 |
| Your Own Doing | Buy back your own auction lot, or have it go unsold. |

## Collection & Shopkeeping (9)

| Achievement | Condition |
| --- | --- |
| Tools of the Trade | Obtain every tool |
| Ready for a Rainy Day | Reach the highest Reserve Fund tier |
| A House Aglow | Reach the highest Shop Allure level |
| A Little Put Aside | Hold 200,000 in savings |
| A House of Riches | Hold 2,000,000 in savings |
| All Under One Roof | Max out every shop upgrade. |
| First Stones | Mineral codex completion reaches 30% |
| A World in Stone | Mineral codex completion reaches 60% |
| The Book of Stones | Complete the Mineral Codex |

## Story (4)

<div class="plot-rows">
	<div class="plot-row">
		<div class="plot-card" data-name="The First Cervical Vertebra" data-desc="Obtain the Colossal Atlas." tabindex="0">？？？</div>
	</div>
	<div class="plot-row">
		<div class="plot-card" data-name="The Boundless Black Pool" data-desc="Complete ending 1" tabindex="0">？？？</div>
		<div class="plot-card" data-name="Forget Me Not" data-desc="Complete ending 2" tabindex="0">？？？</div>
	</div>
	<div class="plot-row">
		<div class="plot-card" data-name="For a King" data-desc="Complete the crown" tabindex="0">？？？</div>
	</div>
</div>

<div class="plot-modal" id="plot-modal" hidden>
	<div class="plot-mask" data-close="1"></div>
	<div class="plot-box">
		<h3 id="pm-title"></h3>
		<div id="pm-confirm">
			<p class="plot-ask">Are you sure you want to see this?</p>
			<div class="plot-btns">
				<button type="button" id="pm-yes">Yes</button>
				<button type="button" id="pm-no">No</button>
			</div>
		</div>
		<div id="pm-content" hidden>
			<p class="plot-desc" id="pm-desc"></p>
			<div class="plot-btns"><button type="button" id="pm-close">Close</button></div>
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
