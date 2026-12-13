---
title: Logros
description: 游戏的成就列表，共 31 项。
---

游戏共有 **31 项成就**，分为四组。

## 入门与执照（10）

| 成就 | Requisitos |
| --- | --- |
| Licencia de Cobre | Obtén la Licencia de Cobre |
| Licencia Plata | Obtén la Licencia Plata |
| Licencia Oro | Obtén la Licencia Oro |
| Licencia de cuarzo | Obtén la Licencia de cuarzo |
| Licencia Esmeralda | Obtén la Licencia Esmeralda |
| Licencia Zafiro | Obtén la Licencia Zafiro |
| Licencia Rubí | Obtén la Licencia Rubí |
| Licencia de Diamante | Obtén la Licencia de Diamante |
| Licencia de maestro | Obtén la Licencia de maestro |
| Gracias por la confianza | Completa tu primer encargo. |

## 制作与挑战（8）

| 成就 | Requisitos |
| --- | --- |
| Mi tesoro | Fabrica un anillo |
| 留巧手册 | Guarda un diseño de joya. |
| El rojo del deseo | Identifica un mineral de calidad Obra maestra con la lupa de cabeza. |
| Frágil y adorable | 取出一块无杂质的磷叶石 |
| El rey de las falsificaciones | Consigue un trozo de vidrio de calidad Perfecta o superior. |
| Sea negro o blanco | Acaricia al gato en sus dos estados. |
| Como nuevo | 将一个矿石的破损度降为 0 |
| Tú te lo has buscado | Recompra tu propio lote en una subasta o deja que se quede sin adjudicar. |

## 收集与经营（9）

| 成就 | Requisitos |
| --- | --- |
| Buenas herramientas, buen oficio | Consigue todas las herramientas |
| 有贷无患 | Alcanza el nivel máximo de la reserva |
| Un local deslumbrante | Alcanza el nivel máximo de atractivo de la tienda |
| Un pequeño colchón | 持有 200000 存款 |
| Una casa llena de riquezas | 持有 2000000 存款 |
| No falta de nada | Lleva todas las mejoras de la tienda al nivel máximo. |
| Las primeras piedras | 矿物图鉴完成度达到 30% |
| Un mundo en la piedra | 矿物图鉴完成度达到 60% |
| El libro de las piedras | Completa el compendio de minerales |

## 剧情（4）

<div class="plot-rows">
	<div class="plot-row">
		<div class="plot-card" data-name="Primera vértebra cervical" data-desc="Consigue el Atlas Gigante." tabindex="0">？？？</div>
	</div>
	<div class="plot-row">
		<div class="plot-card" data-name="El estanque negro sin fin" data-desc="完成结局 1" tabindex="0">？？？</div>
		<div class="plot-card" data-name="No me olvides" data-desc="完成结局 2" tabindex="0">？？？</div>
	</div>
	<div class="plot-row">
		<div class="plot-card" data-name="Para un rey" data-desc="Completa la corona" tabindex="0">？？？</div>
	</div>
</div>

<div class="plot-modal" id="plot-modal" hidden>
	<div class="plot-mask" data-close="1"></div>
	<div class="plot-box">
		<h3 id="pm-title"></h3>
		<div id="pm-confirm">
			<p class="plot-ask">你确定要看吗？</p>
			<div class="plot-btns">
				<button type="button" id="pm-yes">是</button>
				<button type="button" id="pm-no">否</button>
			</div>
		</div>
		<div id="pm-content" hidden>
			<p class="plot-desc" id="pm-desc"></p>
			<div class="plot-btns"><button type="button" id="pm-close">Cerrar</button></div>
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
