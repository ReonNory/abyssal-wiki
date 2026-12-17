/**
 * 催化石碑计算器的多语言文案（2026-12-17，放催化石碑页）。
 * 只放界面文字；结果按单次仪式估算，页面不解释计算方式。
 */
export type LocaleKey =
	| 'zh-CN'
	| 'en'
	| 'zh-Hant'
	| 'ja'
	| 'ko'
	| 'de'
	| 'fr'
	| 'es'
	| 'ru'
	| 'pt-BR';

export interface CatalystCalcUI {
	title: string;
	lead: string;
	groupOres: string;
	ore: string;
	total: string;
	groupUpgrade: string;
	capacity: string;
	efficiency: string;
	reset: string;
	assist: string;
	assistApply: string;
	assistCancel: string;
	assistValue: string;
	cost: string;
	coin: string;
	metal: string;
	possible: string;
	chance: string;
	empty: string;
	disclaimer: string;
}

export const CATALYST_CALC_UI: Record<LocaleKey, CatalystCalcUI> = {
	'zh-CN': {
		title: '催化计算器',
		lead: '输入各矿石的原始价值、选择石碑升级，查看预计消耗与可能产出。',
		groupOres: '投入矿石',
		ore: '矿石',
		total: '合计',
		groupUpgrade: '石碑升级',
		capacity: '一次仪式的矿石上限',
		efficiency: '余料效率',
		reset: '重置',
		assist: '帮我算',
		assistApply: '填入',
		assistCancel: '取消',
		assistValue: '原始价值',
		cost: '预计消耗',
		coin: '千年币',
		metal: '贵金属',
		possible: '可能产出',
		chance: '单次概率',
		empty: '请输入至少一颗矿石的原始价值。',
		disclaimer: '结果按单次仪式估算，实际以游戏内为准。',
	},
	en: {
		title: 'Catalyst Calculator',
		lead: 'Enter the original value of each ore and your stele upgrades to see the estimated cost and possible results.',
		groupOres: 'Input ores',
		ore: 'Ore',
		total: 'Total',
		groupUpgrade: 'Stele upgrades',
		capacity: 'Ore limit per ritual',
		efficiency: 'Fragment Efficiency',
		reset: 'Reset',
		assist: 'Help me calculate',
		assistApply: 'Apply',
		assistCancel: 'Cancel',
		assistValue: 'Intrinsic value',
		cost: 'Estimated cost',
		coin: 'Millennium Coin',
		metal: 'Precious Metals',
		possible: 'Possible results',
		chance: 'Single-ritual chance',
		empty: 'Enter the original value of at least one ore.',
		disclaimer: 'Estimated for a single ritual. Actual results are determined in-game.',
	},
	'zh-Hant': {
		title: '催化計算器',
		lead: '輸入各礦石的原始價值、選擇石碑升級，查看預計消耗與可能產出。',
		groupOres: '投入礦石',
		ore: '礦石',
		total: '合計',
		groupUpgrade: '石碑升級',
		capacity: '一次儀式的礦石上限',
		efficiency: '餘料效率',
		reset: '重設',
		assist: '幫我算',
		assistApply: '填入',
		assistCancel: '取消',
		assistValue: '原始價值',
		cost: '預計消耗',
		coin: '千年幣',
		metal: '貴金屬',
		possible: '可能產出',
		chance: '單次機率',
		empty: '請輸入至少一顆礦石的原始價值。',
		disclaimer: '結果按單次儀式估算，實際以遊戲內為準。',
	},
	ja: {
		title: '触媒計算機',
		lead: '鉱石の元の価値と石碑のアップグレードを入力すると、予想消費と出力候補を確認できます。',
		groupOres: '投入鉱石',
		ore: '鉱石',
		total: '合計',
		groupUpgrade: '石碑アップグレード',
		capacity: '1回の鉱石上限',
		efficiency: '端材消費量',
		reset: 'リセット',
		assist: '計算アシスト',
		assistApply: '適用',
		assistCancel: 'キャンセル',
		assistValue: '元の価値',
		cost: '予想消費',
		coin: '千年貨',
		metal: '貴金属',
		possible: '出力候補',
		chance: '1回の確率',
		empty: '鉱石を1つ以上入力してください。',
		disclaimer: '1回の儀式での推定値です。実際の結果はゲーム内で決まります。',
	},
	ko: {
		title: '촉매 계산기',
		lead: '광석의 원래 가치와 비석 업그레이드를 입력하면 예상 소모와 가능한 결과를 볼 수 있습니다.',
		groupOres: '투입 광석',
		ore: '광석',
		total: '합계',
		groupUpgrade: '비석 업그레이드',
		capacity: '1회 광석 상한',
		efficiency: '파편 효율',
		reset: '초기화',
		assist: '계산 도우미',
		assistApply: '적용',
		assistCancel: '취소',
		assistValue: '원래 가치',
		cost: '예상 소모',
		coin: '천년 주화',
		metal: '귀금속',
		possible: '가능한 결과',
		chance: '1회 확률',
		empty: '적어도 광석 하나의 원래 가치를 입력하세요.',
		disclaimer: '1회 의식 기준 추정치이며, 실제 결과는 게임 내에서 정해집니다.',
	},
	de: {
		title: 'Katalysator-Rechner',
		lead: 'Gib den ursprünglichen Wert deiner Erze und die Stelen-Upgrades ein, um geschätzte Kosten und mögliche Ergebnisse zu sehen.',
		groupOres: 'Eingelegte Erze',
		ore: 'Erz',
		total: 'Summe',
		groupUpgrade: 'Stelen-Upgrades',
		capacity: 'Erzlimit pro Ritual',
		efficiency: 'Bruchstückeffizienz',
		reset: 'Zurücksetzen',
		assist: 'Berechnen',
		assistApply: 'Übernehmen',
		assistCancel: 'Abbrechen',
		assistValue: 'Ursprünglicher Wert',
		cost: 'Geschätzte Kosten',
		coin: 'Jahrtausendmünze',
		metal: 'Edelmetalle',
		possible: 'Mögliche Ergebnisse',
		chance: 'Wahrscheinlichkeit pro Ritual',
		empty: 'Bitte gib den ursprünglichen Wert mindestens eines Erzes ein.',
		disclaimer: 'Schätzung für ein einzelnes Ritual. Das tatsächliche Ergebnis wird im Spiel bestimmt.',
	},
	fr: {
		title: 'Calculateur de catalyse',
		lead: 'Saisissez la valeur d’origine de chaque minerai et vos améliorations de la stèle pour voir le coût estimé et les résultats possibles.',
		groupOres: 'Minerais placés',
		ore: 'Minerai',
		total: 'Total',
		groupUpgrade: 'Améliorations de la stèle',
		capacity: 'Limite de minerais par rituel',
		efficiency: 'Efficacité des fragments',
		reset: 'Réinitialiser',
		assist: 'Calculer pour moi',
		assistApply: 'Appliquer',
		assistCancel: 'Annuler',
		assistValue: 'Valeur d’origine',
		cost: 'Coût estimé',
		coin: 'Pièce du Millénaire',
		metal: 'Métaux précieux',
		possible: 'Résultats possibles',
		chance: 'Probabilité par rituel',
		empty: 'Saisissez la valeur d’origine d’au moins un minerai.',
		disclaimer: 'Estimation pour un seul rituel. Le résultat réel est déterminé dans le jeu.',
	},
	es: {
		title: 'Calculadora de catálisis',
		lead: 'Introduce el valor original de cada mineral y las mejoras de la estela para ver el coste estimado y los resultados posibles.',
		groupOres: 'Minerales introducidos',
		ore: 'Mineral',
		total: 'Total',
		groupUpgrade: 'Mejoras de la estela',
		capacity: 'Límite de minerales por ritual',
		efficiency: 'Eficiencia de fragmentos',
		reset: 'Restablecer',
		assist: 'Calcular por mí',
		assistApply: 'Aplicar',
		assistCancel: 'Cancelar',
		assistValue: 'Valor original',
		cost: 'Coste estimado',
		coin: 'Moneda Milenaria',
		metal: 'Metales preciosos',
		possible: 'Resultados posibles',
		chance: 'Probabilidad por ritual',
		empty: 'Introduce el valor original de al menos un mineral.',
		disclaimer: 'Estimación para un solo ritual. El resultado real se determina en el juego.',
	},
	ru: {
		title: 'Калькулятор катализа',
		lead: 'Введите исходную ценность каждой руды и улучшения стелы, чтобы увидеть ожидаемые затраты и возможные результаты.',
		groupOres: 'Заложенная руда',
		ore: 'Руда',
		total: 'Итого',
		groupUpgrade: 'Улучшения стелы',
		capacity: 'Лимит руды за ритуал',
		efficiency: 'Расход осколков',
		reset: 'Сброс',
		assist: 'Помочь с расчётом',
		assistApply: 'Применить',
		assistCancel: 'Отмена',
		assistValue: 'Исходная стоимость',
		cost: 'Ожидаемые затраты',
		coin: 'Миллениум-монета',
		metal: 'Благородные металлы',
		possible: 'Возможные результаты',
		chance: 'Вероятность за ритуал',
		empty: 'Введите исходную ценность хотя бы одной руды.',
		disclaimer: 'Оценка для одного ритуала. Фактический результат определяется в игре.',
	},
	'pt-BR': {
		title: 'Calculadora de Catálise',
		lead: 'Informe o valor original de cada minério e as melhorias da estela para ver o custo estimado e os resultados possíveis.',
		groupOres: 'Minérios inseridos',
		ore: 'Minério',
		total: 'Total',
		groupUpgrade: 'Melhorias da estela',
		capacity: 'Limite de minérios por ritual',
		efficiency: 'Eficiência de Fragmentos',
		reset: 'Redefinir',
		assist: 'Calcular para mim',
		assistApply: 'Aplicar',
		assistCancel: 'Cancelar',
		assistValue: 'Valor original',
		cost: 'Custo estimado',
		coin: 'Moeda do Milênio',
		metal: 'Metais Preciosos',
		possible: 'Resultados possíveis',
		chance: 'Chance por ritual',
		empty: 'Informe o valor original de pelo menos um minério.',
		disclaimer: 'Estimativa para um único ritual. O resultado real é definido no jogo.',
	},
};

export function catalystCalcUI(locale: string): CatalystCalcUI {
	return CATALYST_CALC_UI[locale as LocaleKey] ?? CATALYST_CALC_UI['zh-CN'];
}
