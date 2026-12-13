---
title: Succès
description: La liste des succès du jeu, 31 au total.
---

Le jeu compte **31 succès**, en quatre groupes.

## Débuts et licences（10）

| Succès | Condition |
| --- | --- |
| Licence de cuivre | Obtenir la licence de cuivre |
| Licence d'argent | Obtenir la licence d'argent |
| Licence d'or | Obtenir la licence d'or |
| Licence de cristal | Obtenir la licence de cristal |
| Licence d’émeraude | Obtenir la licence d'émeraude |
| Licence de saphir | Obtenir la licence de saphir |
| Licence de rubis | Obtenir la licence de rubis |
| Licence de diamant | Obtenir la licence de diamant |
| Licence de maître | Obtenir la licence de maître |
| À votre service | Terminer votre première commande. |

## Fabrication et défis（8）

| Succès | Condition |
| --- | --- |
| Mon précieux | Fabriquer une bague |
| Le savoir-faire consigné | Enregistrer un modèle de bijou. |
| Le rouge du désir | Identifiez un minéral de qualité Exceptionnelle avec la loupe frontale. |
| Fragile et adorable | Extraire une phosphophyllite sans impureté |
| Le roi des contrefaçons | Obtenir un morceau de verre de qualité « Parfait » ou supérieure. |
| Chat noir, chat blanc | Caresser le chat dans ses deux états. |
| Comme neuf | Ramener les dommages d’un minerai à 0 |
| Vous l'aurez voulu | Racheter son propre lot aux enchères ou le laisser invendu. |

## Collection et commerce（9）

| Succès | Condition |
| --- | --- |
| Les outils du métier | Obtenir tous les outils |
| Endetté mais à l’abri | Atteindre le niveau maximal de la réserve |
| Une maison rayonnante | Atteindre le niveau maximal d'attrait de la boutique |
| Un petit pécule | Posséder 200000 d’épargne |
| Une maison pleine de richesses | Posséder 2000000 d’épargne |
| Tout sous un même toit | Monter toutes les améliorations de la boutique au niveau maximal. |
| Premières pierres | Codex des minéraux complété à 30 % |
| Un monde dans la pierre | Codex des minéraux complété à 60 % |
| Le livre des pierres | Compléter le codex des minéraux |

## Histoire（4）

<div class="plot-rows">
	<div class="plot-row">
		<div class="plot-card" data-name="Première vertèbre cervicale" data-desc="Obtenir l’Atlas géant." tabindex="0">？？？</div>
	</div>
	<div class="plot-row">
		<div class="plot-card" data-name="Le bassin noir sans fin" data-desc="Atteindre la fin 1" tabindex="0">？？？</div>
		<div class="plot-card" data-name="Ne m'oubliez pas" data-desc="Atteindre la fin 2" tabindex="0">？？？</div>
	</div>
	<div class="plot-row">
		<div class="plot-card" data-name="Pour un roi" data-desc="Achever la couronne" tabindex="0">？？？</div>
	</div>
</div>

<div class="plot-modal" id="plot-modal" hidden>
	<div class="plot-mask" data-close="1"></div>
	<div class="plot-box">
		<h3 id="pm-title"></h3>
		<div id="pm-confirm">
			<p class="plot-ask">Vraiment envie de voir ?</p>
			<div class="plot-btns">
				<button type="button" id="pm-yes">Oui</button>
				<button type="button" id="pm-no">Non</button>
			</div>
		</div>
		<div id="pm-content" hidden>
			<p class="plot-desc" id="pm-desc"></p>
			<div class="plot-btns"><button type="button" id="pm-close">Fermer</button></div>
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
