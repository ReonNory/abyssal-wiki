/**
 * 刻面加工页的多语言文案。
 * 切法名、品质档位名来自游戏本地化；矿石形状名为手译。
 */
export type LocaleKey =
	| 'zh-CN' | 'en' | 'zh-Hant' | 'ja' | 'ko'
	| 'de' | 'fr' | 'es' | 'ru' | 'pt-BR';

export interface FacetingUI {
	title: string;
	lede: string;
	intro: string;
	stageNames: string[];
	limitsTitle: string;
	limits: string[];
	scoreTitle: string;
	scoreRows: { label: string; formula: string }[];
	scoreTable: string[];
	priceTitle: string;
	priceToggle: string;
	priceRows: { label: string; formula: string }[];
	notes: string[];
	qualityTitle: string;
	qualityCols: { q: string; m: string };
	warn: string;
	cutsTitle: (n: number) => string;
	cutCols: { cut: string; cls: string; gain: string; stage: string; id: string };
	/** 切法表的「面数」列头（可选，缺省回退中文） */
	faceNum?: string;
	/** 矿石形状的显示名，键是数据里的中文名（方形类 / 圆形 / 异形） */
	shapeNames?: Record<string, string>;
	matrixTitle: string;
	matrixNote: (max: string) => string;
	bestTitle: string;
	bestNote: string;
	shapesTitle: string;
	shapesNote: string;
	note: string;
	/** 刻面台升级（2026-12-13 新增）。十种语言。 */
	forge?: {
		title: string;
		desc: string;
		first: string;
		memory: { title: string; desc: string };
		cuts: { title: string; desc: string };
		recovery: { title: string; desc: string };
		/** 1.0.6 新增：三级凹面切割升级线 */
		concave: { title: string; desc: string; note: string; inferred: string };
		memoryEffects: string[];
		recoveryRates: string[];
		/** 批次 1（开局自带）的「执照」栏写法，缺省用中文 */
		firstBatch?: string;
		/** 时长的语言单位，缺省用中文「分钟」「小时」 */
		unitMinute?: string;
		unitHour?: string;
		/** 分类表里查不到的材料名（如「贵晶余料」「贱金属(推断)」），按原样写中文 key */
		materialNames?: Record<string, string>;
		cols: {
			level: string;
			licence: string;
			coin: string;
			time: string;
			materials: string;
			unlocks: string;
			effect: string;
			none: string;
		};
	};
}

export const facetingUI: Record<LocaleKey, FacetingUI> = {
	'zh-CN': {
		title: '宝石刻面台',
		lede: '决定收益的不是「切不切」，是切得好不好。刻法增益和矿石利用率共同决定切后价，评分再乘一个 0.1 ~ 2.0 的系数。70 分是基准。',
		intro: '将原石切割为透明刻面宝石的设备。', // zh-CN
		stageNames: ['初始', '拓展Ⅰ', '拓展Ⅱ'],
		limitsTitle: '不可切割的条件',
		limits: [
			'杂质率 > 5%',
			'腐化率 > 10%',
			'类玉宝石 —— 本身无法打磨，只能原石使用',
			'重量 > 300 g —— 任何矿物超过这个重量都无法打磨，属于重量限制',
			'重量或利用率为 0',
		],
		scoreTitle: '评分系数',
		scoreRows: [
			{ label: '70 分以下', formula: '系数 = 0.1 + 0.9 × 分数 / 70' },
			{ label: '70 分以上', formula: '0 → 1 的 Hermite 曲线，终点 2.0' },
			{ label: '分数范围', formula: '0 ~ 150.1' },
		],
		scoreTable: ['0 分', '35 分', '70 分', '100 分', '150 分'],
		priceTitle: '价格公式',
		priceToggle: '展开公式（含各系数）',
		priceRows: [
			{ label: '原矿价', formula: '单价 × 重量^1.3 × 纯度^3 × (1−破损)^3 × (1−腐化)^0.7 × 品质倍率 × 活化 × (1+矿石售价)' },
			{ label: '切后价', formula: '2 × 单价 × (重量×利用率)^1.2 × 纯度^3 × (1−破损)^0.7 × (1+刻面增益) × 活化 × 品质倍率 × (1+刻面宝石售价)' },
			{ label: '最终售价', formula: '切后价 × 评分系数' },
		],
		notes: [
			'纯度 = 1 − 杂质率。',
			'活化：活化状态取 2（即价值 ×2），否则取 1。两边同乘，只放大金额，不改变「该不该切」。',
			'破损在原矿价里是三次方，在切后价里只有 0.7 次方——破损对「直接卖原矿」的打击更狠。',
			'腐化只出现在原矿价里（0.7 次方），切后价不受影响（腐化 > 10% 直接禁止切割）。',
			'分界分数：让切后价追平原矿价所需的分数。原矿/切后 ≤ 0.1 则任意分数都赚，≥ 2 则切了不如直卖。',
		],
		qualityTitle: '品质倍率',
		qualityCols: { q: '品质', m: '刻面计算倍率' },
		warn: '注意：这是刻面计算用的倍率，和矿物猎人下单的「品质价」（普通 +20% / 优良 +50% / 卓越 +100%）不是一回事，别混用。',
		cutsTitle: (n) => `切法（${n} 种，含增益）`,
		cutCols: { cut: '切法', cls: '类别', gain: '增益', stage: '刻面台', id: '标识' },
		matrixTitle: '利用率矩阵',
		matrixNote: (max) => `每种切法在每种矿石体素档上的利用率（%）。高亮 = 形状匹配。最高 ${max}%。表格可横向滚动。`,
		bestTitle: '每个体素档的最佳切法',
		bestNote: '利用率最高的前三名。增益高的切法利用率未必高，要综合看。',
		shapesTitle: '矿石形状',
		shapesNote: '每种矿物在游戏里的实际矿石形态（重量 + 形状）。切法的利用率按这个形状查上面的矩阵。',
		note: '切法与刻面台升级的数据直接解析自游戏资产。',
		forge: {
			title: '宝石刻面台',
			desc: '将原石切割为透明刻面宝石的设备。首次使用要先清理堆在台面上的废木料和零件。',
			first: '解锁刻面台使用',
			memory: {
				title: '记忆能力',
				desc: '选择切法时，可以沿用该切法在同种矿物上的历史最佳成绩直接完成切割，代价是扣分——等级越高扣得越少。',
			},
			cuts: {
				title: '拓展切法',
				desc: '学会更多切法。面数更多、加成更高的切法需要更高的等级。',
			},
			recovery: {
				title: '余料回收率',
				desc: '提升切割时削下的余料回收为材料的数量。',
			},
			concave: {
				title: '凹面切割',
				desc: '用窄磨轮在宝石边缘开槽。磨完外形后，按住切割键进刀，在指针到达完美区时松开。',
				note: '3 级条件均来自游戏内升级界面截图（2026-12-15 确认第 1 级，2026-12-25 确认第 2、3 级）。',
				inferred: '（推断）',
			},
			memoryEffects: ['沿用最佳成绩时扣 10 分', '扣分降为 5 分', '不再扣分'],
			recoveryRates: ['100% → 150%', '150% → 200%', '200% → 250%', '250% → 300%'],
			cols: {
				level: '等级',
				licence: '执照',
				coin: '千年币',
				time: '用时',
				materials: '材料',
				unlocks: '解锁切法',
				effect: '效果',
				none: '—',
			},
		},
	},
	en: {
		title: 'Gem Faceting Table',
		lede: 'What decides profit is not whether to cut, but how well. Cut gain and ore utilization set the cut value, and the score then multiplies it by 0.1–2.0. 70 is the baseline.',
		intro: 'Equipment for cutting raw stones into transparent faceted gems.', // en
		stageNames: ['Initial', 'Expansion I', 'Expansion II'],
		limitsTitle: 'Conditions that block cutting',
		limits: [
			'Impurity > 5%',
			'Corruption > 10%',
			'Jade-like gems — inherently unpolishable, used as rough stone',
			'Weight > 300 g — no mineral above this weight can be polished (a weight limit)',
			'Weight or utilization is 0',
		],
		scoreTitle: 'Score multiplier',
		scoreRows: [
			{ label: 'Below 70', formula: 'factor = 0.1 + 0.9 × score / 70' },
			{ label: 'Above 70', formula: 'Hermite curve from 0 to 1, ending at 2.0' },
			{ label: 'Score range', formula: '0 – 150.1' },
		],
		scoreTable: ['0', '35', '70', '100', '150'],
		priceTitle: 'Price formulas',
		priceToggle: 'Show formulas (with coefficients)',
		priceRows: [
			{ label: 'Raw ore', formula: 'unit price × weight^1.3 × purity^3 × (1−damage)^3 × (1−corruption)^0.7 × quality × activation × (1+ore sell)' },
			{ label: 'Cut value', formula: '2 × unit price × (weight×utilization)^1.2 × purity^3 × (1−damage)^0.7 × (1+cut gain) × activation × quality × (1+faceted sell)' },
			{ label: 'Final price', formula: 'cut value × score factor' },
		],
		notes: [
			'Purity = 1 − impurity.',
			'Activation: 2 when activated (value ×2), otherwise 1. It applies to both sides, so it only scales the amount and never changes whether cutting is worth it.',
			'Damage is cubed in the raw-ore price but only to the power 0.7 in the cut price — damage punishes selling raw much harder.',
			'Corruption appears only in the raw-ore price (power 0.7); the cut price is unaffected (above 10% cutting is forbidden).',
			'Break-even score: the score at which cut value catches up with raw ore. If raw/cut ≤ 0.1 any score profits; ≥ 2 means cutting never wins.',
		],
		qualityTitle: 'Quality multipliers',
		qualityCols: { q: 'Quality', m: 'Facet multiplier' },
		warn: 'Note: these are the multipliers used in faceting math. They are not the hunter’s “quality price” (Ordinary +20% / Fine +50% / Superb +100%).',
		cutsTitle: (n) => `Cuts (${n}, with gains)`,
		cutCols: { cut: 'Cut', cls: 'Class', gain: 'Gain', stage: 'Unlock stage', id: 'ID' },
		faceNum: 'Faces',
		shapeNames: { 方形类: 'Square', 圆形: 'Round', 异形: 'Irregular' },
		matrixTitle: 'Utilization matrix',
		matrixNote: (max) => `Utilization (%) of each cut on each ore size tier. Highlighted = shape match. Max ${max}%. The table scrolls horizontally.`,
		bestTitle: 'Best cut per size tier',
		bestNote: 'Top three by utilization. A cut with a high gain does not necessarily have high utilization — weigh both.',
		shapesTitle: 'Ore shapes',
		shapesNote: 'The actual ore forms each mineral appears in (weight + shape). Look up utilization using that shape in the matrix above.',
		note: 'Data from the decompiled tables of the community lookup tool. That is the tool’s coverage; the game may have more cuts.',
		forge: {
			title: 'Gem Faceting Table',
			desc: 'A device that cuts rough ore into transparent faceted gems. Before first use, clear the scrap wood and parts piled on the table.',
			first: 'Unlocks the faceting table',
			firstBatch: 'Included from the start',
			unitMinute: 'min',
			unitHour: 'h',
			materialNames: { '贱金属(推断)': 'Base metal (inferred)', '贵晶余料': 'Noble crystal fragments' },
			memory: {
				title: 'Muscle Memory',
				desc: 'When choosing a cut, you can reuse that cut’s best previous result on the same mineral and finish immediately — at the cost of a score penalty, which shrinks as the level rises.',
			},
			cuts: {
				title: 'Additional Cuts',
				desc: 'Learn more cuts. Cuts with more faces and higher gain need a higher level.',
			},
			recovery: {
				title: 'Fragment Recovery Rate',
				desc: 'Raises how much of the material shaved off during cutting is recovered.',
			},
			concave: {
				title: 'Concave Cutting',
				desc: "Use a narrow grinding wheel to cut grooves along the edge of the gem. Once you've shaped the gem, hold the cut button to advance the wheel. Release it when the pointer reaches the perfect zone.",
				note: 'All three levels are confirmed from in-game upgrade screenshots (level 1 on 2026-12-15; levels 2–3 on 2026-12-25).',
				inferred: ' (inferred)',
			},
			memoryEffects: ['−10 points when reusing a best result', 'Penalty reduced to 5 points', 'No penalty'],
			recoveryRates: ['100% → 150%', '150% → 200%', '200% → 250%', '250% → 300%'],
			cols: {
				level: 'Level',
				licence: 'Licence',
				coin: 'Millennium Coin',
				time: 'Time',
				materials: 'Materials',
				unlocks: 'Unlocks',
				effect: 'Effect',
				none: '—',
			},
		},
	},
	'zh-Hant': {
		title: '寶石刻面台',
		lede: '決定收益的不是「切不切」，而是切得好不好。刻法增益與礦石利用率共同決定切後價，評分再乘一個 0.1 ~ 2.0 的係數。70 分是基準。',
		intro: '將原石切割為透明刻面寶石的設備。', // zh-Hant
		stageNames: ['初始', '拓展Ⅰ', '拓展Ⅱ'],
		limitsTitle: '不可切割的條件',
		limits: [
			'雜質率 > 5%',
			'腐化率 > 10%',
			'類玉寶石 —— 本身無法打磨，只能原石使用',
			'重量 > 300 g —— 任何礦物超過此重量都無法打磨，屬於重量限制',
			'重量或利用率為 0',
		],
		scoreTitle: '評分係數',
		scoreRows: [
			{ label: '70 分以下', formula: '係數 = 0.1 + 0.9 × 分數 / 70' },
			{ label: '70 分以上', formula: '0 → 1 的 Hermite 曲線，終點 2.0' },
			{ label: '分數範圍', formula: '0 ~ 150.1' },
		],
		scoreTable: ['0 分', '35 分', '70 分', '100 分', '150 分'],
		priceTitle: '價格公式',
		priceToggle: '展開公式（含各係數）',
		priceRows: [
			{ label: '原礦價', formula: '單價 × 重量^1.3 × 純度^3 × (1−破損)^3 × (1−腐化)^0.7 × 品質倍率 × 活化 × (1+礦石售價)' },
			{ label: '切後價', formula: '2 × 單價 × (重量×利用率)^1.2 × 純度^3 × (1−破損)^0.7 × (1+刻面增益) × 活化 × 品質倍率 × (1+刻面寶石售價)' },
			{ label: '最終售價', formula: '切後價 × 評分係數' },
		],
		notes: [
			'純度 = 1 − 雜質率。',
			'活化：活化狀態取 2（即價值 ×2），否則取 1。兩邊同乘，只放大金額，不改變「該不該切」。',
			'破損在原礦價裡是三次方，在切後價裡只有 0.7 次方——破損對「直接賣原礦」的打擊更重。',
			'腐化只出現在原礦價裡（0.7 次方），切後價不受影響（腐化 > 10% 直接禁止切割）。',
			'分界分數：讓切後價追平原礦價所需的分數。原礦/切後 ≤ 0.1 則任意分數都賺，≥ 2 則切了不如直賣。',
		],
		qualityTitle: '品質倍率',
		qualityCols: { q: '品質', m: '刻面計算倍率' },
		warn: '注意：這是刻面計算用的倍率，和礦物獵人下單的「品質價」（普通 +20% / 優良 +50% / 卓越 +100%）不是一回事。',
		cutsTitle: (n) => `切法（${n} 種，含增益）`,
		cutCols: { cut: '切法', cls: '類別', gain: '增益', stage: '解鎖階段', id: '標識' },
		faceNum: '面數',
		shapeNames: { 方形类: '方形類', 圆形: '圓形', 异形: '異形' },
		matrixTitle: '利用率矩陣',
		matrixNote: (max) => `每種切法在每種礦石體素檔上的利用率（%）。高亮 = 形狀相符。最高 ${max}%。表格可橫向捲動。`,
		bestTitle: '每個體素檔的最佳切法',
		bestNote: '利用率最高的前三名。增益高的切法利用率未必高，要綜合看。',
		shapesTitle: '礦石形狀',
		shapesNote: '每種礦物在遊戲裡的實際礦石形態（重量 + 形狀）。切法的利用率依此形狀查上表。',
		note: '資料來自社群查詢工具反編譯後的內建表。這是該工具收錄的範圍，遊戲內可能還有更多切法。',
		forge: {
			title: '寶石刻面台',
			desc: '將原石切割為透明刻面寶石的設備。首次使用要先清理堆在台面上的廢木料和零件。',
			first: '解鎖刻面台使用',
			firstBatch: '開局自帶',
			unitMinute: '分鐘',
			unitHour: '小時',
			materialNames: { '贱金属(推断)': '賤金屬（推斷）', '贵晶余料': '貴晶餘料' },
			memory: {
				title: '記憶能力',
				desc: '選擇切法時，可以沿用該切法在同種礦物上的歷史最佳成績直接完成切割，代價是扣分——等級越高扣得越少。',
			},
			cuts: {
				title: '拓展切法',
				desc: '學會更多切法。面數更多、加成更高的切法需要更高的等級。',
			},
			recovery: {
				title: '餘料回收率',
				desc: '提升切割時削下的餘料回收為材料的數量。',
			},
			concave: {
				title: '凹面切割',
				desc: '用窄磨輪在寶石邊緣開槽。磨好外形後，按住切割鍵進刀，在指針到達完美區時放開。',
				note: '3 級條件均來自遊戲內升級介面截圖（2026-12-15 確認第 1 級，2026-12-25 確認第 2、3 級）。',
				inferred: '（推斷）',
			},
			memoryEffects: ['沿用最佳成績時扣 10 分', '扣分降為 5 分', '不再扣分'],
			recoveryRates: ['100% → 150%', '150% → 200%', '200% → 250%', '250% → 300%'],
			cols: {
				level: '等級',
				licence: '執照',
				coin: '千年幣',
				time: '用時',
				materials: '材料',
				unlocks: '解鎖切法',
				effect: '效果',
				none: '—',
			},
		},
	},
	ja: {
		title: '宝石ファセット加工台',
		lede: '収益を決めるのは「切るかどうか」ではなく「どれだけ上手く切るか」です。カットのゲインと鉱石の利用率が切った後の価格を決め、評価が 0.1〜2.0 の係数を掛けます。70 が基準です。',
		intro: '原石にファセットカットを施し、透明な宝石に仕上げる設備。', // ja
		stageNames: ['初期', '拡張Ⅰ', '拡張Ⅱ'],
		limitsTitle: 'カットできない条件',
		limits: [
			'不純物率 > 5%',
			'腐敗率 > 10%',
			'玉類宝石 —— 元々研磨できず、原石のまま使用',
			'重量 > 300 g —— これを超えると研磨できません（重量制限）',
			'重量または利用率が 0',
		],
		scoreTitle: '評価係数',
		scoreRows: [
			{ label: '70 未満', formula: '係数 = 0.1 + 0.9 × スコア / 70' },
			{ label: '70 以上', formula: '0 → 1 の Hermite 曲線、終点 2.0' },
			{ label: 'スコア範囲', formula: '0 ～ 150.1' },
		],
		scoreTable: ['0', '35', '70', '100', '150'],
		priceTitle: '価格の式',
		priceToggle: '式を展開（各係数を含む）',
		priceRows: [
			{ label: '原石価格', formula: '単価 × 重量^1.3 × 純度^3 × (1−損傷)^3 × (1−腐敗)^0.7 × 品質倍率 × 活性化 × (1+鉱石売値)' },
			{ label: 'カット後価格', formula: '2 × 単価 × (重量×利用率)^1.2 × 純度^3 × (1−損傷)^0.7 × (1+カットゲイン) × 活性化 × 品質倍率 × (1+ファセット宝石売値)' },
			{ label: '最終価格', formula: 'カット後価格 × 評価係数' },
		],
		notes: [
			'純度 = 1 − 不純物率。',
			'活性化：活性状態なら 2（価値 ×2）、それ以外は 1。両側に掛かるため金額だけを増やし、「切るべきか」は変えません。',
			'損傷は原石価格では三乗、カット後価格では 0.7 乗のみ——原石のまま売る方が損傷に弱い。',
			'腐敗は原石価格のみ（0.7 乗）に影響し、カット後価格には影響しません（10% 超でカット不可）。',
			'損益分岐スコア：カット後価格が原石価格に追いつくスコア。原石/カット後 ≤ 0.1 ならどのスコアでも得、≥ 2 なら切っても得になりません。',
		],
		qualityTitle: '品質倍率',
		qualityCols: { q: '品質', m: 'ファセット計算倍率' },
		warn: '注意：これはファセット計算用の倍率です。ハンター発注時の「品質価格」（普通 +20% / 優良 +50% / 卓越 +100%）とは別物です。',
		cutsTitle: (n) => `カット（${n} 種、ゲイン付き）`,
		cutCols: { cut: 'カット', cls: '分類', gain: 'ゲイン', stage: '解放段階', id: 'ID' },
		faceNum: '面数',
		shapeNames: { 方形类: '方形類', 圆形: '円形', 异形: '異形' },
		matrixTitle: '利用率マトリクス',
		matrixNote: (max) => `各カットの各体素段階における利用率（%）。ハイライト = 形状一致。最大 ${max}%。表は横にスクロールできます。`,
		bestTitle: '体素段階ごとの最適カット',
		bestNote: '利用率の上位 3 件。ゲインが高いカットが利用率も高いとは限らないため、両方で判断してください。',
		shapesTitle: '鉱石の形状',
		shapesNote: '各鉱物がゲーム内でとる実際の鉱石形状（重量 + 形状）。カットの利用率はこの形状で上の表を参照します。',
		note: 'データはコミュニティ製検索ツールを逆コンパイルした内蔵表に基づきます。ツールが収録した範囲であり、ゲーム内にはさらに多くのカットがある可能性があります。',
		forge: {
			title: '宝石ファセット加工台',
			desc: '原石を透明なファセット宝石にカットする装置。初回使用の前に、台の上に積まれた廃木材と部品を片付けてください。',
			first: '加工台の使用を解放',
			firstBatch: '初期から利用可',
			unitMinute: '分',
			unitHour: '時間',
			materialNames: { '贱金属(推断)': '卑金属（推定）', '贵晶余料': '貴晶の端材' },
			memory: {
				title: '最高記録の再現',
				desc: 'カットを選ぶとき、同じ鉱物でそのカットの過去最高記録をそのまま使って完了できます。代わりにスコアが引かれます——段階が上がるほど控除は小さくなります。',
			},
			cuts: {
				title: 'カット方法を追加',
				desc: 'より多くのカットを覚えます。面数が多くゲインの高いカットほど、高い段階が必要です。',
			},
			recovery: {
				title: '端材回収率',
				desc: 'カット時に削り出される端材が材料として戻る量を増やします。',
			},
			concave: {
				title: 'コンケーブカット',
				desc: '幅の狭い砥石で宝石の縁に溝を切る。外形を整えたら、カットボタンを長押しして削り進め、針がパーフェクトの範囲に入ったら離す。',
				note: 'レベル1〜3の条件はすべてゲーム内のアップグレード画面のスクリーンショットで確認済みです（レベル1は2026-12-15、レベル2・3は2026-12-25確認）。',
				inferred: '（推定）',
			},
			memoryEffects: ['最高記録の利用時に −10 点', '控除が 5 点に減少', '控除なし'],
			recoveryRates: ['100% → 150%', '150% → 200%', '200% → 250%', '250% → 300%'],
			cols: {
				level: '段階',
				licence: 'ライセンス',
				coin: '千年貨',
				time: '所要時間',
				materials: '材料',
				unlocks: '解放されるカット',
				effect: '効果',
				none: '—',
			},
		},
	},
	ko: {
		forge: {
			"title": "보석 커팅 작업대",
			"desc": "보석 패싯 작업대에 쌓인 폐목재와 부품을 치우고 작업대를 사용하세요.",
			"first": "패싯 작업대 사용 해금",
			"unitMinute": "분",
			"unitHour": "시간",
			"materialNames": {
				"贵晶余料": "귀정 파편"
			},
			"memory": {
				"title": "기억 능력",
				"desc": "커팅 방식을 고를 때 같은 광물에 그 방식으로 세운 최고 기록을 적용해 즉시 커팅을 완료할 수 있습니다."
			},
			"cuts": {
				"title": "커팅 방식 확장",
				"desc": "더 많은 커팅 방식을 배웁니다. 패싯 수가 많고 보너스가 높은 방식일수록 더 높은 레벨이 필요합니다."
			},
			"recovery": {
				"title": "파편 회수율",
				"desc": "커팅 중 깎여 나온 파편에서 재료로 회수하는 양이 증가합니다."
			},
			"concave": {
				"title": "오목 커팅",
				"desc": "폭이 좁은 연마 휠로 보석 가장자리에 홈을 팝니다. 외곽을 다듬은 뒤 커팅 버튼을 길게 눌러 깎다가 바늘이 완벽 구간에 들어오면 놓으세요.",
				"note": "세 단계 모두 게임 내 업그레이드 화면에서 확인했습니다.",
				"inferred": " (추정)"
			},
			"memoryEffects": [
				"최고 기록을 재사용하면 10점이 차감됩니다.",
				"최고 기록을 재사용하면 5점이 차감됩니다.",
				"최고 기록 적용 시 감점되지 않습니다."
			],
			"recoveryRates": [
				"100% → 150%",
				"150% → 200%",
				"200% → 250%",
				"250% → 300%"
			],
			"cols": {
				"level": "레벨",
				"licence": "면허",
				"coin": "천년화폐",
				"time": "소요 시간",
				"materials": "재료",
				"unlocks": "잠금 해제",
				"effect": "효과",
				"none": "—"
			}
		},
		title: '보석 커팅 작업대',
		lede: '수익을 좌우하는 것은 자를지 여부가 아니라 얼마나 잘 자르는가입니다. 컷 이득과 광석 활용률이 가공품 가격을 정하고, 점수가 0.1~2.0의 계수를 곱합니다. 70이 기준입니다.',
		intro: '원석을 커팅해 투명한 패싯 보석으로 가공하는 장비.', // ko
		stageNames: ['초기', '확장Ⅰ', '확장Ⅱ'],
		limitsTitle: '가공할 수 없는 조건',
		limits: [
			'불순물 비율 > 5%',
			'부패율 > 10%',
			'유사 옥 보석 — 원래 연마할 수 없어 원석으로만 사용',
			'무게 > 300 g — 이 무게를 넘으면 연마 불가 (무게 제한)',
			'무게 또는 활용률이 0',
		],
		scoreTitle: '점수 계수',
		scoreRows: [
			{ label: '70 미만', formula: '계수 = 0.1 + 0.9 × 점수 / 70' },
			{ label: '70 이상', formula: '0 → 1 Hermite 곡선, 종점 2.0' },
			{ label: '점수 범위', formula: '0 ~ 150.1' },
		],
		scoreTable: ['0', '35', '70', '100', '150'],
		priceTitle: '가격 공식',
		priceToggle: '공식 펼치기 (계수 포함)',
		priceRows: [
			{ label: '원석 가격', formula: '단가 × 무게^1.3 × 순도^3 × (1−손상)^3 × (1−부패)^0.7 × 품질 배율 × 활성화 × (1+광석 판매가)' },
			{ label: '가공품 가격', formula: '2 × 단가 × (무게×활용률)^1.2 × 순도^3 × (1−손상)^0.7 × (1+컷 이득) × 활성화 × 품질 배율 × (1+면 보석 판매가)' },
			{ label: '최종 가격', formula: '가공품 가격 × 점수 계수' },
		],
		notes: [
			'순도 = 1 − 불순물 비율.',
			'활성화: 활성 상태면 2(가치 ×2), 아니면 1. 양쪽에 곱해져 금액만 키우고 「잘라야 하는지」는 바꾸지 않습니다.',
			'손상은 원석 가격에서 세제곱, 가공품 가격에서는 0.7제곱뿐입니다 — 원석으로 파는 쪽이 손상에 더 취약합니다.',
			'부패는 원석 가격에만 (0.7제곱) 영향을 주고 가공품 가격에는 영향이 없습니다 (10% 초과 시 가공 불가).',
			'손익분기 점수: 가공품 가격이 원석 가격을 따라잡는 점수. 원석/가공품 ≤ 0.1이면 어떤 점수든 이득, ≥ 2면 잘라도 이득이 없습니다.',
		],
		qualityTitle: '품질 배율',
		qualityCols: { q: '품질', m: '면 계산 배율' },
		warn: '주의: 이는 면 계산용 배율이며, 사냥꾼 주문의 「품질가」(보통 +20% / 우수 +50% / 탁월 +100%)와는 다릅니다.',
		cutsTitle: (n) => `컷 (${n}종, 이득 포함)`,
		cutCols: { cut: '컷', cls: '분류', gain: '이득', stage: '해금 단계', id: 'ID' },
		faceNum: '면 수',
		shapeNames: { 方形类: '사각형', 圆形: '원형', 异形: '이형' },
		matrixTitle: '활용률 매트릭스',
		matrixNote: (max) => `각 컷의 각 체소 단계별 활용률(%). 강조 = 형태 일치. 최대 ${max}%. 표는 가로로 스크롤할 수 있습니다.`,
		bestTitle: '체소 단계별 최적 컷',
		bestNote: '활용률 상위 3개. 이득이 높은 컷이 활용률도 높다고 볼 수 없으므로 함께 판단하세요.',
		shapesTitle: '광석 형태',
		shapesNote: '각 광물이 게임 내에서 가지는 실제 광석 형태(무게 + 형태). 컷의 활용률은 이 형태로 위 표를 참조합니다.',
		note: '데이터는 커뮤니티 조회 도구를 디컴파일한 내장 표를 따릅니다. 해당 도구의 수록 범위이며 게임 내에는 더 많은 컷이 있을 수 있습니다.',
	},
	de: {
		forge: {
			"title": "Edelstein-Facettentisch",
			"desc": "Räume Altholz und Teile vom Edelstein-Facettentisch, um ihn nutzen zu können.",
			"first": "Nutzung des Facettentischs freischalten",
			"unitMinute": " Min.",
			"unitHour": " Std.",
			"materialNames": {
				"贵晶余料": "Edelkristallbruchstücke"
			},
			"memory": {
				"title": "Erinnerungsfähigkeit",
				"desc": "Bei der Wahl einer Schliffart kannst du deine Bestleistung mit dieser Schliffart und derselben Mineralart übernehmen und die Facettierung dadurch abschließen."
			},
			"cuts": {
				"title": "Weitere Schliffe",
				"desc": "Lerne weitere Schliffe. Schliffe mit mehr Facetten und höheren Boni erfordern eine höhere Stufe."
			},
			"recovery": {
				"title": "Bruchstück-Rückgewinnungsrate",
				"desc": "Erhöht die Menge an Material, die aus den beim Schneiden abgetrennten Bruchstücken zurückgewonnen wird."
			},
			"concave": {
				"title": "Konkavschliff",
				"desc": "Schleife mit einem schmalen Schleifrad Nuten in den Rand des Edelsteins. Halte nach dem Formen des Umrisses die Schneidetaste gedrückt, um das Rad vorzuschieben. Lass los, sobald der Zeiger den perfekten Bereich erreicht.",
				"note": "Alle drei Stufen wurden anhand von Screenshots aus dem Spiel bestätigt.",
				"inferred": " (abgeleitet)"
			},
			"memoryEffects": [
				"Bei Übernahme der Bestleistung werden 10 Punkte abgezogen.",
				"Bei Übernahme der Bestleistung werden 5 Punkte abgezogen.",
				"Bei Übernahme der Bestleistung kein Punktabzug."
			],
			"recoveryRates": [
				"100% → 150%",
				"150% → 200%",
				"200% → 250%",
				"250% → 300%"
			],
			"cols": {
				"level": "Stufe",
				"licence": "Lizenz",
				"coin": "Jahrtausendmünze",
				"time": "Dauer",
				"materials": "Material",
				"unlocks": "Freischaltungen",
				"effect": "Effekt",
				"none": "—"
			}
		},
		title: 'Edelstein-Facettentisch',
		lede: 'Entscheidend ist nicht, ob geschliffen wird, sondern wie gut. Schliffgewinn und Erzausbeute bestimmen den Wert nach dem Schliff, danach multipliziert die Bewertung mit 0,1–2,0. 70 ist die Basis.',
		intro: 'Eine Vorrichtung, mit der Rohsteine zu transparenten, facettierten Edelsteinen geschliffen werden.', // de
		stageNames: ['Anfang', 'Erweiterung I', 'Erweiterung II'],
		limitsTitle: 'Bedingungen, die Schleifen verhindern',
		limits: [
			'Unreinheit > 5 %',
			'Korruption > 10 %',
			'Jadeähnliche Steine — von Natur aus nicht polierbar, nur als Rohstein',
			'Gewicht > 300 g — kein Mineral darüber lässt sich polieren (Gewichtsgrenze)',
			'Gewicht oder Ausbeute ist 0',
		],
		scoreTitle: 'Bewertungsfaktor',
		scoreRows: [
			{ label: 'Unter 70', formula: 'Faktor = 0,1 + 0,9 × Punktzahl / 70' },
			{ label: 'Über 70', formula: 'Hermite-Kurve von 0 bis 1, endet bei 2,0' },
			{ label: 'Punktebereich', formula: '0 – 150,1' },
		],
		scoreTable: ['0', '35', '70', '100', '150'],
		priceTitle: 'Preisformeln',
		priceToggle: 'Formeln anzeigen (mit Koeffizienten)',
		priceRows: [
			{ label: 'Roherz', formula: 'Stückpreis × Gewicht^1,3 × Reinheit^3 × (1−Schaden)^3 × (1−Korruption)^0,7 × Qualität × Aktivierung × (1+Erzverkauf)' },
			{ label: 'Nach Schliff', formula: '2 × Stückpreis × (Gewicht×Ausbeute)^1,2 × Reinheit^3 × (1−Schaden)^0,7 × (1+Schliffgewinn) × Aktivierung × Qualität × (1+Facettenverkauf)' },
			{ label: 'Endpreis', formula: 'Wert nach Schliff × Bewertungsfaktor' },
		],
		notes: [
			'Reinheit = 1 − Unreinheit.',
			'Aktivierung: 2 bei aktiviertem Zustand (Wert ×2), sonst 1. Sie wirkt auf beide Seiten und ändert nur den Betrag, nie die Entscheidung.',
			'Schaden geht im Roherzpreis in die dritte Potenz, im geschliffenen Preis nur in 0,7 — Schaden bestraft den Rohverkauf härter.',
			'Korruption erscheint nur im Roherzpreis (Potenz 0,7); der geschliffene Preis bleibt unberührt (über 10 % ist Schleifen verboten).',
			'Break-even-Punktzahl: die Punktzahl, ab der der geschliffene Wert den Rohwert einholt. Bei Roh/Schliff ≤ 0,1 lohnt jede Punktzahl, ab ≥ 2 nie.',
		],
		qualityTitle: 'Qualitätsmultiplikatoren',
		qualityCols: { q: 'Qualität', m: 'Schliff-Multiplikator' },
		warn: 'Hinweis: Das sind die Multiplikatoren der Schliffrechnung — nicht der „Qualitätspreis“ des Jägers (Gewöhnlich +20 % / Fein +50 % / Hervorragend +100 %).',
		cutsTitle: (n) => `Schliffe (${n}, mit Gewinn)`,
		cutCols: { cut: 'Schliff', cls: 'Klasse', gain: 'Gewinn', stage: 'Freischaltung', id: 'ID' },
		faceNum: 'Facetten',
		shapeNames: { 方形类: 'Quadratisch', 圆形: 'Rund', 异形: 'Unregelmäßig' },
		matrixTitle: 'Ausbeutematrix',
		matrixNote: (max) => `Ausbeute (%) jedes Schliffs auf jeder Erzgrößenstufe. Hervorgehoben = Formtreffer. Maximal ${max} %. Die Tabelle scrollt horizontal.`,
		bestTitle: 'Bester Schliff je Größenstufe',
		bestNote: 'Die drei höchsten Ausbeuten. Hoher Gewinn bedeutet nicht automatisch hohe Ausbeute — beides abwägen.',
		shapesTitle: 'Erzformen',
		shapesNote: 'Die tatsächlichen Erzformen der Minerale (Gewicht + Form). Die Ausbeute des Schliffs wird anhand dieser Form in der Matrix nachgeschlagen.',
		note: 'Daten aus den dekompilierten Tabellen des Community-Tools. Das ist dessen Abdeckung; im Spiel kann es weitere Schliffe geben.',
	},
	fr: {
		forge: {
			"title": "Table de facettage",
			"desc": "Débarrassez la table de facettage des chutes de bois et des pièces qui l’encombrent pour commencer à l’utiliser.",
			"first": "Débloquer la table de facettage",
			"unitMinute": " min",
			"unitHour": " h",
			"materialNames": {
				"贵晶余料": "Fragments de cristal précieux"
			},
			"memory": {
				"title": "Capacité de mémorisation",
				"desc": "Lors du choix d’une taille, vous pouvez reprendre le meilleur résultat obtenu avec cette taille sur le même minéral pour terminer immédiatement la taille."
			},
			"cuts": {
				"title": "Nouvelles tailles",
				"desc": "Apprenez de nouvelles méthodes de taille. Celles qui offrent davantage de facettes et de meilleurs bonus exigent un niveau plus élevé."
			},
			"recovery": {
				"title": "Taux de récupération des fragments",
				"desc": "Augmente la quantité de matériaux récupérés à partir des fragments détachés lors de la taille."
			},
			"concave": {
				"title": "Taille concave",
				"desc": "Creusez des rainures sur les bords de la gemme avec une meule étroite. Une fois le contour taillé, maintenez la touche de taille pour avancer et relâchez-la quand l’aiguille atteint la zone parfaite.",
				"note": "Les trois niveaux ont été vérifiés sur des captures d’écran du jeu.",
				"inferred": " (déduit)"
			},
			"memoryEffects": [
				"10 points de pénalité quand vous réutilisez votre meilleur score.",
				"5 points de pénalité quand vous réutilisez votre meilleur score.",
				"Aucune pénalité quand vous réutilisez votre meilleur score."
			],
			"recoveryRates": [
				"100% → 150%",
				"150% → 200%",
				"200% → 250%",
				"250% → 300%"
			],
			"cols": {
				"level": "Niveau",
				"licence": "Licence",
				"coin": "Pièce millénaire",
				"time": "Durée",
				"materials": "Matériaux",
				"unlocks": "Déblocages",
				"effect": "Effet",
				"none": "—"
			}
		},
		title: 'Table de facettage',
		lede: 'Ce qui décide du profit n’est pas de tailler ou non, mais de bien tailler. Le gain de taille et le rendement du minerai déterminent la valeur taillée, puis le score multiplie par 0,1 à 2,0. 70 est la base.',
		intro: 'Équipement pour tailler les pierres brutes en gemmes facettées transparentes.', // fr
		stageNames: ['Initial', 'Extension I', 'Extension II'],
		limitsTitle: 'Conditions bloquant la taille',
		limits: [
			'Impureté > 5 %',
			'Corruption > 10 %',
			'Gemmes de type jade — non polissables par nature, utilisées brutes',
			'Poids > 300 g — aucun minéral au-delà ne peut être poli (limite de poids)',
			'Poids ou rendement nul',
		],
		scoreTitle: 'Coefficient de score',
		scoreRows: [
			{ label: 'Sous 70', formula: 'coefficient = 0,1 + 0,9 × score / 70' },
			{ label: 'Au-dessus de 70', formula: 'courbe de Hermite de 0 à 1, finissant à 2,0' },
			{ label: 'Plage de score', formula: '0 – 150,1' },
		],
		scoreTable: ['0', '35', '70', '100', '150'],
		priceTitle: 'Formules de prix',
		priceToggle: 'Afficher les formules (avec coefficients)',
		priceRows: [
			{ label: 'Minerai brut', formula: 'prix unitaire × poids^1,3 × pureté^3 × (1−dommage)^3 × (1−corruption)^0,7 × qualité × activation × (1+vente minerai)' },
			{ label: 'Après taille', formula: '2 × prix unitaire × (poids×rendement)^1,2 × pureté^3 × (1−dommage)^0,7 × (1+gain de taille) × activation × qualité × (1+vente gemme taillée)' },
			{ label: 'Prix final', formula: 'valeur taillée × coefficient de score' },
		],
		notes: [
			'Pureté = 1 − impureté.',
			'Activation : 2 si activé (valeur ×2), sinon 1. Elle s’applique des deux côtés, donc n’augmente que le montant et ne change jamais la décision.',
			'Le dommage est au cube dans le prix du brut, mais seulement à la puissance 0,7 après taille — il pénalise beaucoup plus la vente brute.',
			'La corruption n’apparaît que dans le prix du brut (puissance 0,7) ; la valeur taillée n’est pas affectée (au-delà de 10 % la taille est interdite).',
			'Score d’équilibre : le score où la valeur taillée rattrape le brut. Si brut/taillé ≤ 0,1 tout score est rentable ; ≥ 2, jamais.',
		],
		qualityTitle: 'Multiplicateurs de qualité',
		qualityCols: { q: 'Qualité', m: 'Multiplicateur de taille' },
		warn: 'Attention : ce sont les multiplicateurs du calcul de taille, pas le « prix de qualité » du chasseur (Ordinaire +20 % / Fin +50 % / Superbe +100 %).',
		cutsTitle: (n) => `Tailles (${n}, avec gains)`,
		cutCols: { cut: 'Taille', cls: 'Classe', gain: 'Gain', stage: 'Déblocage', id: 'ID' },
		faceNum: 'Facettes',
		shapeNames: { 方形类: 'Carré', 圆形: 'Rond', 异形: 'Irrégulier' },
		matrixTitle: 'Matrice de rendement',
		matrixNote: (max) => `Rendement (%) de chaque taille sur chaque palier de taille de minerai. Surligné = forme correspondante. Maximum ${max} %. Le tableau défile horizontalement.`,
		bestTitle: 'Meilleure taille par palier',
		bestNote: 'Les trois meilleurs rendements. Un gain élevé n’implique pas un rendement élevé — pesez les deux.',
		shapesTitle: 'Formes de minerai',
		shapesNote: 'Les formes réelles de chaque minéral (poids + forme). Le rendement de la taille se cherche dans la matrice avec cette forme.',
		note: 'Données issues des tables décompilées de l’outil communautaire. C’est sa couverture ; le jeu peut contenir d’autres tailles.',
	},
	es: {
		forge: {
			"title": "Mesa de facetado de gemas",
			"desc": "Retira los restos de madera y las piezas acumuladas sobre la mesa de facetado para poder usarla.",
			"first": "Desbloquear la mesa de facetado",
			"unitMinute": " min",
			"unitHour": " h",
			"materialNames": {
				"贵晶余料": "Fragmentos de cristal noble"
			},
			"memory": {
				"title": "Capacidad de memoria",
				"desc": "Al elegir una talla, puedes reutilizar tu mejor puntuación con esa talla en el mismo mineral y completar el facetado al instante."
			},
			"cuts": {
				"title": "Ampliar tallas",
				"desc": "Aprende más tallas. Las tallas con más facetas y mayores bonificaciones requieren un nivel más alto."
			},
			"recovery": {
				"title": "Tasa de recuperación de fragmentos",
				"desc": "Aumenta la cantidad de material que se recupera de los fragmentos al facetar."
			},
			"concave": {
				"title": "Talla cóncava",
				"desc": "Abre ranuras en el borde de la gema con una muela estrecha. Tras dar forma al contorno, mantén pulsado el botón de corte para avanzar y suéltalo cuando el indicador llegue a la zona perfecta.",
				"note": "Los tres niveles se verificaron con capturas del juego.",
				"inferred": " (estimada)"
			},
			"memoryEffects": [
				"Se descuentan 10 puntos al reutilizar tu mejor puntuación.",
				"Se descuentan 5 puntos al reutilizar tu mejor puntuación.",
				"No se descuentan puntos al reutilizar tu mejor puntuación."
			],
			"recoveryRates": [
				"100% → 150%",
				"150% → 200%",
				"200% → 250%",
				"250% → 300%"
			],
			"cols": {
				"level": "Nivel",
				"licence": "Licencia",
				"coin": "Moneda milenaria",
				"time": "Duración",
				"materials": "Materiales",
				"unlocks": "Desbloqueos",
				"effect": "Efecto",
				"none": "—"
			}
		},
		title: 'Mesa de facetado de gemas',
		lede: 'Lo que decide el beneficio no es si cortar, sino qué tan bien. La ganancia del corte y el rendimiento del mineral fijan el valor tallado, y luego la puntuación multiplica por 0,1–2,0. 70 es la base.',
		intro: 'Equipo para tallar piedras en bruto y convertirlas en gemas facetadas transparentes.', // es
		stageNames: ['Inicial', 'Expansión I', 'Expansión II'],
		limitsTitle: 'Condiciones que impiden tallar',
		limits: [
			'Impureza > 5 %',
			'Corrupción > 10 %',
			'Gemas tipo jade — no se pueden pulir por naturaleza, se usan en bruto',
			'Peso > 300 g — ningún mineral por encima puede pulirse (límite de peso)',
			'Peso o rendimiento igual a 0',
		],
		scoreTitle: 'Coeficiente de puntuación',
		scoreRows: [
			{ label: 'Menos de 70', formula: 'coeficiente = 0,1 + 0,9 × puntuación / 70' },
			{ label: 'Más de 70', formula: 'curva de Hermite de 0 a 1, termina en 2,0' },
			{ label: 'Rango de puntuación', formula: '0 – 150,1' },
		],
		scoreTable: ['0', '35', '70', '100', '150'],
		priceTitle: 'Fórmulas de precio',
		priceToggle: 'Mostrar fórmulas (con coeficientes)',
		priceRows: [
			{ label: 'Mineral bruto', formula: 'precio unitario × peso^1,3 × pureza^3 × (1−daño)^3 × (1−corrupción)^0,7 × calidad × activación × (1+venta de mineral)' },
			{ label: 'Tras tallar', formula: '2 × precio unitario × (peso×rendimiento)^1,2 × pureza^3 × (1−daño)^0,7 × (1+ganancia de corte) × activación × calidad × (1+venta de gema tallada)' },
			{ label: 'Precio final', formula: 'valor tallado × coeficiente de puntuación' },
		],
		notes: [
			'Pureza = 1 − impureza.',
			'Activación: 2 si está activado (valor ×2), si no 1. Se aplica a ambos lados, así que solo escala el importe y nunca cambia la decisión.',
			'El daño está al cubo en el precio del bruto, pero solo a la potencia 0,7 tras tallar — penaliza mucho más vender en bruto.',
			'La corrupción solo aparece en el precio del bruto (potencia 0,7); el valor tallado no se ve afectado (por encima del 10 % no se puede tallar).',
			'Puntuación de equilibrio: la puntuación con la que el valor tallado alcanza al bruto. Si bruto/tallado ≤ 0,1 cualquier puntuación gana; ≥ 2, nunca.',
		],
		qualityTitle: 'Multiplicadores de calidad',
		qualityCols: { q: 'Calidad', m: 'Multiplicador de facetado' },
		warn: 'Nota: son los multiplicadores del cálculo de facetado, no el «precio de calidad» del cazador (Normal +20 % / Fino +50 % / Soberbio +100 %).',
		cutsTitle: (n) => `Cortes (${n}, con ganancias)`,
		cutCols: { cut: 'Corte', cls: 'Clase', gain: 'Ganancia', stage: 'Desbloqueo', id: 'ID' },
		faceNum: 'Facetas',
		shapeNames: { 方形类: 'Cuadrado', 圆形: 'Redondo', 异形: 'Irregular' },
		matrixTitle: 'Matriz de rendimiento',
		matrixNote: (max) => `Rendimiento (%) de cada corte en cada nivel de tamaño de mineral. Resaltado = forma coincidente. Máximo ${max} %. La tabla se desplaza en horizontal.`,
		bestTitle: 'Mejor corte por nivel',
		bestNote: 'Los tres rendimientos más altos. Una ganancia alta no implica rendimiento alto; valora ambos.',
		shapesTitle: 'Formas de mineral',
		shapesNote: 'Las formas reales de cada mineral (peso + forma). El rendimiento del corte se busca en la matriz con esa forma.',
		note: 'Datos de las tablas descompiladas de la herramienta comunitaria. Ese es su alcance; el juego puede tener más cortes.',
	},
	ru: {
		forge: {
			"title": "Стол для огранки самоцветов",
			"desc": "Уберите с ограночного стола обрезки дерева и детали, чтобы начать пользоваться столом для огранки самоцветов.",
			"first": "Открывает доступ к столу для огранки",
			"unitMinute": " мин",
			"unitHour": " ч",
			"materialNames": {
				"贵晶余料": "Осколки драгоценных кристаллов"
			},
			"memory": {
				"title": "Память",
				"desc": "Выбирая способ огранки, можно применить лучший результат для этого же способа и того же минерала, чтобы сразу завершить огранку."
			},
			"cuts": {
				"title": "Дополнительные виды огранки",
				"desc": "Позволяет освоить больше видов огранки. Чем больше граней и выше бонусы, тем выше требуемый уровень."
			},
			"recovery": {
				"title": "Выход осколков",
				"desc": "Увеличивает количество материалов, получаемых из осколков, срезанных при огранке."
			},
			"concave": {
				"title": "Вогнутая огранка",
				"desc": "Узким шлифовальным кругом прорежьте канавки по краю самоцвета. Закончив обработку контура, зажмите кнопку резки, чтобы углубить круг. Отпустите её, когда указатель достигнет зоны идеального попадания.",
				"note": "Все три уровня проверены по снимкам экрана улучшений в игре.",
				"inferred": " (предположительно)"
			},
			"memoryEffects": [
				"При использовании лучшего результата вычитается 10 очков.",
				"Использование лучшего результата отнимает 5 очков.",
				"При использовании лучшего результата очки не вычитаются."
			],
			"recoveryRates": [
				"100% → 150%",
				"150% → 200%",
				"200% → 250%",
				"250% → 300%"
			],
			"cols": {
				"level": "Уровень",
				"licence": "Лицензия",
				"coin": "Монета тысячелетия",
				"time": "Время",
				"materials": "Материалы",
				"unlocks": "Открывает",
				"effect": "Эффект",
				"none": "—"
			}
		},
		title: 'Стол для огранки самоцветов',
		lede: 'Прибыль определяет не то, гранить или нет, а то, насколько хорошо. Прирост огранки и выход руды задают стоимость после огранки, затем оценка умножает на 0,1–2,0. База — 70.',
		intro: 'Оборудование для превращения необработанных камней в прозрачные огранённые самоцветы.', // ru
		stageNames: ['Начало', 'Расширение I', 'Расширение II'],
		limitsTitle: 'Условия, запрещающие огранку',
		limits: [
			'Примеси > 5 %',
			'Порча > 10 %',
			'Нефритоподобные камни — не полируются по природе, используются как сырьё',
			'Вес > 300 г — ни один минерал тяжелее не полируется (ограничение по весу)',
			'Вес или выход равен 0',
		],
		scoreTitle: 'Коэффициент оценки',
		scoreRows: [
			{ label: 'Меньше 70', formula: 'коэффициент = 0,1 + 0,9 × очки / 70' },
			{ label: 'Больше 70', formula: 'кривая Эрмита от 0 к 1, конец 2,0' },
			{ label: 'Диапазон очков', formula: '0 – 150,1' },
		],
		scoreTable: ['0', '35', '70', '100', '150'],
		priceTitle: 'Формулы цены',
		priceToggle: 'Показать формулы (с коэффициентами)',
		priceRows: [
			{ label: 'Сырая руда', formula: 'цена × вес^1,3 × чистота^3 × (1−повреждение)^3 × (1−порча)^0,7 × качество × активация × (1+продажа руды)' },
			{ label: 'После огранки', formula: '2 × цена × (вес×выход)^1,2 × чистота^3 × (1−повреждение)^0,7 × (1+прирост огранки) × активация × качество × (1+продажа камня)' },
			{ label: 'Итоговая цена', formula: 'стоимость после огранки × коэффициент оценки' },
		],
		notes: [
			'Чистота = 1 − примеси.',
			'Активация: 2 при активированном состоянии (ценность ×2), иначе 1. Действует на обе стороны, поэтому лишь увеличивает сумму и не меняет решение.',
			'Повреждение в цене руды в третьей степени, а после огранки — лишь в 0,7 — продажа сырьём страдает сильнее.',
			'Порча есть только в цене руды (степень 0,7); на стоимость после огранки не влияет (свыше 10 % огранка запрещена).',
			'Точка безубыточности: очки, при которых стоимость после огранки догоняет руду. Если руда/огранка ≤ 0,1 — выгодно при любых очках; ≥ 2 — никогда.',
		],
		qualityTitle: 'Множители качества',
		qualityCols: { q: 'Качество', m: 'Множитель огранки' },
		warn: 'Внимание: это множители расчёта огранки, а не «цена за качество» охотника (Обычное +20 % / Хорошее +50 % / Превосходное +100 %).',
		cutsTitle: (n) => `Огранки (${n}, с приростом)`,
		cutCols: { cut: 'Огранка', cls: 'Класс', gain: 'Прирост', stage: 'Открытие', id: 'ID' },
		faceNum: 'Грани',
		shapeNames: { 方形类: 'Квадратные', 圆形: 'Круглые', 异形: 'Неправильные' },
		matrixTitle: 'Матрица выхода',
		matrixNote: (max) => `Выход (%) каждой огранки на каждом типоразмере руды. Подсвечено = совпадение формы. Максимум ${max} %. Таблица прокручивается по горизонтали.`,
		bestTitle: 'Лучшая огранка для каждого типоразмера',
		bestNote: 'Три наибольших выхода. Высокий прирост не гарантирует высокого выхода — учитывайте оба.',
		shapesTitle: 'Формы руды',
		shapesNote: 'Реальные формы каждого минерала (вес + форма). Выход огранки ищется в матрице по этой форме.',
		note: 'Данные из декомпилированных таблиц инструмента сообщества. Это его охват; в игре огранок может быть больше.',
	},
	'pt-BR': {
		forge: {
			"title": "Mesa de Lapidação",
			"desc": "Retire a madeira velha e as peças empilhadas na Mesa de Lapidação para começar a usá-la.",
			"first": "Desbloquear Mesa de Lapidação",
			"unitMinute": " min",
			"unitHour": " h",
			"materialNames": {
				"贵晶余料": "Fragmentos de Cristal Nobre"
			},
			"memory": {
				"title": "Memória Muscular",
				"desc": "Ao escolher um método de corte, permite usar seu melhor resultado anterior com o mesmo mineral para concluir o corte imediatamente."
			},
			"cuts": {
				"title": "Novos Cortes",
				"desc": "Aprenda mais métodos de corte. Cortes com mais facetas e bônus maiores exigem níveis mais altos."
			},
			"recovery": {
				"title": "Taxa de Recuperação de Fragmentos",
				"desc": "Aumenta a quantidade de material recuperado dos fragmentos removidos durante a lapidação."
			},
			"concave": {
				"title": "Corte Côncavo",
				"desc": "Use um rebolo estreito para abrir sulcos na borda da gema. Após dar forma ao contorno, segure o botão de corte para avançar e solte quando o ponteiro chegar à zona perfeita.",
				"note": "Os três níveis foram confirmados por capturas de tela do jogo.",
				"inferred": " (estimada)"
			},
			"memoryEffects": [
				"Desconta 10 pontos ao reutilizar seu melhor resultado.",
				"Desconta 5 pontos ao reutilizar seu melhor resultado.",
				"Nenhum ponto é descontado ao reutilizar seu melhor resultado."
			],
			"recoveryRates": [
				"100% → 150%",
				"150% → 200%",
				"200% → 250%",
				"250% → 300%"
			],
			"cols": {
				"level": "Nível",
				"licence": "Licença",
				"coin": "Moeda do Milênio",
				"time": "Duração",
				"materials": "Materiais",
				"unlocks": "Desbloqueios",
				"effect": "Efeito",
				"none": "—"
			}
		},
		title: 'Mesa de Lapidação',
		lede: 'O que decide o lucro não é lapidar ou não, mas quão bem. O ganho do corte e o aproveitamento do minério definem o valor lapidado, e a pontuação multiplica por 0,1–2,0. 70 é a base.',
		intro: 'Equipamento que transforma pedras brutas em gemas transparentes lapidadas.', // pt-BR
		stageNames: ['Inicial', 'Expansão I', 'Expansão II'],
		limitsTitle: 'Condições que impedem a lapidação',
		limits: [
			'Impureza > 5%',
			'Corrupção > 10%',
			'Gemas do tipo jade — não são políveis por natureza, usadas em bruto',
			'Peso > 300 g — nenhum mineral acima disso pode ser polido (limite de peso)',
			'Peso ou aproveitamento igual a 0',
		],
		scoreTitle: 'Coeficiente de pontuação',
		scoreRows: [
			{ label: 'Abaixo de 70', formula: 'coeficiente = 0,1 + 0,9 × pontuação / 70' },
			{ label: 'Acima de 70', formula: 'curva de Hermite de 0 a 1, terminando em 2,0' },
			{ label: 'Faixa de pontuação', formula: '0 – 150,1' },
		],
		scoreTable: ['0', '35', '70', '100', '150'],
		priceTitle: 'Fórmulas de preço',
		priceToggle: 'Mostrar fórmulas (com coeficientes)',
		priceRows: [
			{ label: 'Minério bruto', formula: 'preço unitário × peso^1,3 × pureza^3 × (1−dano)^3 × (1−corrupção)^0,7 × qualidade × ativação × (1+venda de minério)' },
			{ label: 'Após lapidar', formula: '2 × preço unitário × (peso×aproveitamento)^1,2 × pureza^3 × (1−dano)^0,7 × (1+ganho de corte) × ativação × qualidade × (1+venda de gema lapidada)' },
			{ label: 'Preço final', formula: 'valor lapidado × coeficiente de pontuação' },
		],
		notes: [
			'Pureza = 1 − impureza.',
			'Ativação: 2 se ativado (valor ×2), caso contrário 1. Aplica-se aos dois lados, então só escala o valor e nunca muda a decisão.',
			'O dano é ao cubo no preço do bruto, mas só à potência 0,7 após lapidar — penaliza muito mais vender em bruto.',
			'A corrupção aparece só no preço do bruto (potência 0,7); o valor lapidado não é afetado (acima de 10% a lapidação é proibida).',
			'Pontuação de equilíbrio: a pontuação em que o valor lapidado alcança o bruto. Se bruto/lapidado ≤ 0,1 qualquer pontuação lucra; ≥ 2, nunca.',
		],
		qualityTitle: 'Multiplicadores de qualidade',
		qualityCols: { q: 'Qualidade', m: 'Multiplicador de lapidação' },
		warn: 'Atenção: são os multiplicadores do cálculo de lapidação, não o “preço de qualidade” do caçador (Comum +20% / Fino +50% / Superbo +100%).',
		cutsTitle: (n) => `Cortes (${n}, com ganhos)`,
		cutCols: { cut: 'Corte', cls: 'Classe', gain: 'Ganho', stage: 'Desbloqueio', id: 'ID' },
		faceNum: 'Facetas',
		shapeNames: { 方形类: 'Quadrado', 圆形: 'Redondo', 异形: 'Irregular' },
		matrixTitle: 'Matriz de aproveitamento',
		matrixNote: (max) => `Aproveitamento (%) de cada corte em cada faixa de tamanho de minério. Destacado = forma correspondente. Máximo ${max}%. A tabela rola na horizontal.`,
		bestTitle: 'Melhor corte por faixa',
		bestNote: 'Os três maiores aproveitamentos. Ganho alto não implica aproveitamento alto — pese os dois.',
		shapesTitle: 'Formas de minério',
		shapesNote: 'As formas reais de cada mineral (peso + forma). O aproveitamento do corte é consultado na matriz com essa forma.',
		note: 'Dados das tabelas descompiladas da ferramenta da comunidade. Essa é a cobertura dela; o jogo pode ter mais cortes.',
	},
};
