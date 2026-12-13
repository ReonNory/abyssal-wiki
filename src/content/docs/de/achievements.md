---
title: Erfolge
description: Die Erfolgsliste des Spiels, insgesamt 31.
---

Das Spiel hat **31 Erfolge**, in vier Gruppen.

## Einstieg & Lizenzen（10）

| Erfolg | Bedingung |
| --- | --- |
| Kupferlizenz | Die Kupferlizenz erhalten |
| Silberlizenz | Die Silberlizenz erhalten |
| Goldlizenz | Die Goldlizenz erhalten |
| Kristalllizenz | Die Kristalllizenz erhalten |
| Smaragdlizenz | Die Smaragdlizenz erhalten |
| Saphirlizenz | Die Saphirlizenz erhalten |
| Rubinlizenz | Die Rubinlizenz erhalten |
| Diamantlizenz | Die Diamantlizenz erhalten |
| Meisterlizenz | Die Meisterlizenz erhalten |
| Zu Diensten | Den ersten Auftrag abschließen. |

## Fertigung & Herausforderungen（8）

| Erfolg | Bedingung |
| --- | --- |
| Mein Schatz | Einen Ring herstellen |
| Handwerk für die Ewigkeit | Einen Schmuckentwurf speichern. |
| Das Rot der Begierde | Identifiziere mit der Kopflupe ein meisterhaftes Mineral. |
| Zart und liebenswert | Einen reinen Phosphophyllit bergen |
| König der Fälschungen | Ein Stück Glas der Qualitätsstufe „Perfekt“ oder höher erhalten. |
| Ob schwarz, ob weiß | Die Katze in beiden Zuständen streicheln. |
| Wie neu | Schaden eines Erzes auf 0 bringen |
| Selbst eingebrockt | Das eigene Los zurückkaufen oder unverkauft lassen. |

## Sammlung & Geschäft（9）

| Erfolg | Bedingung |
| --- | --- |
| Gutes Werkzeug, gute Arbeit | Alle Werkzeuge erhalten |
| Schulden, aber abgesichert | Die höchste Stufe der Rücklage erreichen |
| Ein Haus voller Glanz | Höchste Stufe der Ladenattraktivität erreichen |
| Ein kleines Polster | 200000 Ersparnisse halten |
| Ein Haus voller Reichtum | 2000000 Ersparnisse halten |
| Rundum ausgestattet | Alle Ladenverbesserungen auf die höchste Stufe bringen. |
| Erste Bekanntschaft mit Steinen | Mineralienkodex zu 30 % vollständig |
| Die Welt im Stein | Mineralienkodex zu 60 % vollständig |
| Das Buch der Steine | Den Mineralien-Codex vervollständigen |

## Handlung（4）

<div class="plot-rows">
	<div class="plot-row">
		<div class="plot-card" data-name="Erster Halswirbel" data-desc="Den riesigen Atlaswirbel erhalten." tabindex="0">？？？</div>
	</div>
	<div class="plot-row">
		<div class="plot-card" data-name="Der grenzenlose schwarze Teich" data-desc="Ende 1 erreichen" tabindex="0">？？？</div>
		<div class="plot-card" data-name="Vergissmeinnicht" data-desc="Ende 2 erreichen" tabindex="0">？？？</div>
	</div>
	<div class="plot-row">
		<div class="plot-card" data-name="Für einen König" data-desc="Die Krone vollenden" tabindex="0">？？？</div>
	</div>
</div>

<div class="plot-modal" id="plot-modal" hidden>
	<div class="plot-mask" data-close="1"></div>
	<div class="plot-box">
		<h3 id="pm-title"></h3>
		<div id="pm-confirm">
			<p class="plot-ask">Wirklich ansehen?</p>
			<div class="plot-btns">
				<button type="button" id="pm-yes">Ja</button>
				<button type="button" id="pm-no">Nein</button>
			</div>
		</div>
		<div id="pm-content" hidden>
			<p class="plot-desc" id="pm-desc"></p>
			<div class="plot-btns"><button type="button" id="pm-close">Schließen</button></div>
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
