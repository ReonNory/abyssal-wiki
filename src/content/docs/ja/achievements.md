---
title: 実績
description: ゲームの実績一覧、全 31 項目。
---

ゲームには **31 個の実績**があり、四つの組に分かれています。

## 導入とライセンス（10）

| 実績 | 条件 |
| --- | --- |
| 銅ライセンス | 銅ライセンスを取得する |
| 銀ライセンス | 銀ライセンスを取得する |
| 金ライセンス | 金ライセンスを取得する |
| 水晶ライセンス | 水晶ライセンスを取得する |
| エメラルドライセンス | エメラルドライセンスを取得する |
| サファイアライセンス | サファイアライセンスを取得する |
| ルビーライセンス | ルビーライセンスを取得する |
| ダイヤモンドライセンス | ダイヤモンドライセンスを取得する |
| マスターライセンス | マスターライセンスを取得する |
| ごひいきに | 初めての依頼を完了する。 |

## 製作と挑戦（8）

| 実績 | 条件 |
| --- | --- |
| いとしいしと | 指輪を一つ作る |
| 留巧於冊 | 装飾品のデザインを一つ保存する。 |
| 欲望の赤 | ヘッドルーペで逸品級の鉱物を鑑定する。 |
| 儚く、愛らしく | 不純物のないリン葉石を取り出す |
| 贋物の王 | 品質が「完璧」以上のガラスを一つ手に入れる。 |
| 黒猫でも白猫でも | 二つの状態で、猫をそれぞれなでる。 |
| 元どおりの輝き | 鉱石の損傷度を 0 にする |
| 自業自得 | オークションで自分の出品物を買い戻すか、自分の出品物が落札されずに終わる。 |

## 収集と経営（9）

| 実績 | 条件 |
| --- | --- |
| いい仕事は、いい道具から | すべての工具を入手する |
| 有貸無患 | 予備資金を最高レベルにする |
| 部屋いっぱいの輝き | 店の魅力を最高レベルにする |
| ささやかな蓄え | 預金を 200000 保有する |
| 財宝が満ちる店 | 預金を 2000000 保有する |
| すべてが揃う店 | 店のアップグレードをすべて最大まで進める |
| 石を知る第一歩 | 鉱物図鑑の完成度が 30% に達する |
| 石の中の万象 | 鉱物図鑑の完成度が 60% に達する |
| 石の全書 | 鉱物図鑑を完成させる |

## ストーリー（4）

<div class="plot-rows">
	<div class="plot-row">
		<div class="plot-card" data-name="第一頸椎" data-desc="巨大な環椎を入手する。" tabindex="0">？？？</div>
	</div>
	<div class="plot-row">
		<div class="plot-card" data-name="果てなき黒い淵" data-desc="エンディング 1 を迎える" tabindex="0">？？？</div>
		<div class="plot-card" data-name="私を忘れないで" data-desc="エンディング 2 を迎える" tabindex="0">？？？</div>
	</div>
	<div class="plot-row">
		<div class="plot-card" data-name="ある王に捧ぐ" data-desc="冠を作り上げる" tabindex="0">？？？</div>
	</div>
</div>

<div class="plot-modal" id="plot-modal" hidden>
	<div class="plot-mask" data-close="1"></div>
	<div class="plot-box">
		<h3 id="pm-title"></h3>
		<div id="pm-confirm">
			<p class="plot-ask">本当に見ますか？</p>
			<div class="plot-btns">
				<button type="button" id="pm-yes">はい</button>
				<button type="button" id="pm-no">いいえ</button>
			</div>
		</div>
		<div id="pm-content" hidden>
			<p class="plot-desc" id="pm-desc"></p>
			<div class="plot-btns"><button type="button" id="pm-close">閉じる</button></div>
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
