---
title: Conquistas
description: A lista de conquistas do jogo, 31 no total.
---

O jogo tem **31 conquistas**, em quatro grupos.

## Começo e licenças（10）

| Conquista | Condição |
| --- | --- |
| Licença de Cobre | Obtenha a Licença de Cobre |
| Licença de Prata | Obtenha a Licença de Prata |
| Licença de Ouro | Obtenha a Licença de Ouro |
| Licença de Cristal | Obtenha a Licença de Cristal |
| Licença de Esmeralda | Obtenha a Licença de Esmeralda |
| Licença de Safira | Obtenha a Licença de Safira |
| Licença de Rubi | Obtenha a Licença de Rubi |
| Licença de Diamante | Obtenha a Licença de Diamante |
| Licença de Mestre | Obtenha a Licença de Mestre |
| Agradeço a preferência | Conclua sua primeira encomenda. |

## Fabricação e desafios（8）

| Conquista | Condição |
| --- | --- |
| Meu precioso | Fabrique um anel |
| O talento fica no papel | Salve um projeto de joia. |
| O vermelho do desejo | Identifique um mineral de qualidade Excepcional com a Lupa de Cabeça. |
| Frágil e adorável | Extrair uma fosfofilita sem impurezas |
| Rei das imitações | Obtenha um pedaço de vidro de qualidade Perfeita ou superior. |
| Preto ou branco, tanto faz | Faça carinho no gato em seus dois estados. |
| Inteiro outra vez | Reduzir o dano de um minério a 0 |
| Por sua própria conta | Recompre um lote seu no leilão ou deixe que ele fique sem comprador. |

## Coleta e negócio（9）

| Conquista | Condição |
| --- | --- |
| As ferramentas do ofício | Obtenha todas as ferramentas |
| Com dívida, mas protegido | Alcance o nível máximo da Reserva de Dinheiro |
| Um brilho em cada canto | Alcance o nível máximo de Encanto da Loja |
| Uma pequena reserva | Ter 200000 de poupança |
| Riqueza em cada canto | Ter 2000000 de poupança |
| Tudo em seu lugar | Eleve todas as melhorias da loja ao nível máximo. |
| Primeiros passos entre as pedras | Códice de minerais em 30 % |
| Um mundo em cada pedra | Códice de minerais em 60 % |
| O grande livro das pedras | Complete o catálogo de minerais |

## História（4）

<div class="plot-rows">
	<div class="plot-row">
		<div class="plot-card" data-name="A primeira vértebra cervical" data-desc="Obtenha o Atlas Colossal." tabindex="0">？？？</div>
	</div>
	<div class="plot-row">
		<div class="plot-card" data-name="Poço negro sem fim" data-desc="Alcançar o final 1" tabindex="0">？？？</div>
		<div class="plot-card" data-name="Não me esqueça" data-desc="Alcançar o final 2" tabindex="0">？？？</div>
	</div>
	<div class="plot-row">
		<div class="plot-card" data-name="Para um rei" data-desc="Conclua a coroa" tabindex="0">？？？</div>
	</div>
</div>

<div class="plot-modal" id="plot-modal" hidden>
	<div class="plot-mask" data-close="1"></div>
	<div class="plot-box">
		<h3 id="pm-title"></h3>
		<div id="pm-confirm">
			<p class="plot-ask">Quer mesmo ver?</p>
			<div class="plot-btns">
				<button type="button" id="pm-yes">Sim</button>
				<button type="button" id="pm-no">Não</button>
			</div>
		</div>
		<div id="pm-content" hidden>
			<p class="plot-desc" id="pm-desc"></p>
			<div class="plot-btns"><button type="button" id="pm-close">Fechar</button></div>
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
