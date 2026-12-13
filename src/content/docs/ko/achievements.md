---
title: 업적
description: 게임 업적 목록, 총 31개.
---

게임에는 **31개의 업적**이 있으며 네 묶음으로 나뉩니다.

## 입문과 면허（10）

| 업적 | 조건 |
| --- | --- |
| 동 면허증 | 동 면허증 취득 |
| 은 면허증 | 은 면허증 취득 |
| 금 면허 | 금 면허 취득 |
| 수정 면허 | 수정 면허 취득 |
| 에메랄드 면허증 | 에메랄드 면허증 취득 |
| 사파이어 면허증 | 사파이어 면허증 취득 |
| 루비 면허증 | 루비 면허증 취득 |
| 다이아몬드 면허증 | 다이아몬드 면허증 취득 |
| 장인 면허 | 장인 면허 취득 |
| 잘 부탁드립니다 | 첫 의뢰를 완료한다. |

## 제작과 도전（8）

| 업적 | 조건 |
| --- | --- |
| 나의 보물 | 반지 하나 제작 |
| 솜씨를 기록하다 | 장식품 디자인을 하나 저장한다. |
| 욕망의 붉은빛 | 헤드 루페로 최상품 광물을 감정하세요. |
| 가련하고 사랑스러운 것 | 불순물 없는 인엽석 캐내기 |
| 모조품의 왕 | 완벽 등급 이상의 유리를 획득한다. |
| 검은 고양이든 흰 고양이든 | 두 가지 상태의 고양이를 쓰다듬는다. |
| 처음처럼 온전하게 | 광석의 손상도를 0으로 만들기 |
| 자업자득 | 경매에서 자신의 출품물을 되사거나 유찰시킨다. |

## 수집과 경영（9）

| 업적 | 조건 |
| --- | --- |
| 좋은 도구가 좋은 일을 만든다 | 모든 도구 획득 |
| 빚이 있어도 걱정 없음 | 예비금 최고 등급 달성 |
| 온 방에 가득한 빛 | 가게 매력도 최고 등급 달성 |
| 작은 저축 | 예금 200000 보유 |
| 금옥만당 | 예금 2000000 보유 |
| 없는 것 없는 가게 | 가게의 모든 업그레이드를 최고 단계까지 완료하기 |
| 돌과의 첫 만남 | 광물 도감 완성도 30% 달성 |
| 돌 속의 만상 | 광물 도감 완성도 60% 달성 |
| 돌의 전서 | 광물 도감 완성 |

## 스토리（4）

<div class="plot-rows">
	<div class="plot-row">
		<div class="plot-card" data-name="첫 번째 경추" data-desc="거대한 환추를 획득한다." tabindex="0">？？？</div>
	</div>
	<div class="plot-row">
		<div class="plot-card" data-name="끝없는 검은 못" data-desc="엔딩 1 달성" tabindex="0">？？？</div>
		<div class="plot-card" data-name="나를 잊지 말아요" data-desc="엔딩 2 달성" tabindex="0">？？？</div>
	</div>
	<div class="plot-row">
		<div class="plot-card" data-name="어느 왕에게" data-desc="왕관 완성" tabindex="0">？？？</div>
	</div>
</div>

<div class="plot-modal" id="plot-modal" hidden>
	<div class="plot-mask" data-close="1"></div>
	<div class="plot-box">
		<h3 id="pm-title"></h3>
		<div id="pm-confirm">
			<p class="plot-ask">정말 보시겠습니까?</p>
			<div class="plot-btns">
				<button type="button" id="pm-yes">예</button>
				<button type="button" id="pm-no">아니요</button>
			</div>
		</div>
		<div id="pm-content" hidden>
			<p class="plot-desc" id="pm-desc"></p>
			<div class="plot-btns"><button type="button" id="pm-close">닫기</button></div>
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
