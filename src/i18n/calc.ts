/**
 * 刻面收益计算器的多语言文案。
 * - 品质名、原矿、切法、宝石利用率、矿石/刻面宝石售价等用游戏本地化里的官方译名
 *   （品质名取自 locres 的 粗劣/普通/优良/卓越/完美/绝品）
 * - wiki 自己写的说明句为人工翻译
 * key 与 astro.config.mjs 的 locale 标识一致。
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

export interface CalcUI {
	title: string;
	lead: string;
	groups: { stone: string; faceting: string; bonuses: string };
	fields: {
		weight: string;
		mineral: string;
		unitPrice: string;
		mineralCustom: string;
		quality: string;
		activated: string;
		impurity: string;
		damage: string;
		corruption: string;
		cut: string;
		maxYield: string;
		score: string;
		oreBonus: string;
		gemBonus: string;
	};
	quality: string[];
	reset: string;
	cutGain: string;
	notes: string[];
	out: {
		rawOre: string;
		faceted: string;
		difference: string;
		baseline70: string;
		breakEven: string;
		all: string;
		none: string;
		cut: string;
		raw: string;
		noCut: string;
		reasonImpurity: string;
		reasonCorruption: string;
		reasonZero: string;
	};
}

export const CALC_UI: Record<LocaleKey, CalcUI> = {
	'zh-CN': {
		title: '刻面收益计算器',
		lead: '比较同一块矿石直接出售与刻面后出售的预计收入。',
		groups: { stone: '矿石', faceting: '刻面', bonuses: '加成' },
		fields: {
			weight: '大小 (g)',
			mineral: '矿物',
			unitPrice: '单价',
			mineralCustom: '不选（手动填单价）',
			quality: '品质',
			activated: '活化',
			impurity: '杂质 (%)',
			damage: '破损 (%)',
			corruption: '腐化 (%)',
			cut: '切法',
			maxYield: '最高宝石利用率 (%)',
			score: '预计分数',
			oreBonus: '矿石售价加成 (%)',
			gemBonus: '刻面售价加成 (%)',
		},
		quality: ['粗劣', '普通', '优良', '卓越', '完美', '绝品'],
		reset: '重置',
		cutGain: '切法增益',
		notes: [
			'预计分数以 70 分为基准：低于 70 分打折，高于 70 分最高约 2 倍。',
			'杂质率超过 5% 或腐化率超过 10% 时不能刻面。',
			'计算口径来自社区工具「切法计算器」的估算模型，不含体素、凸度、长宽比检查；实际成交价以游戏内为准。',
		],
		out: {
			rawOre: '原矿',
			faceted: '刻面宝石',
			difference: '差额',
			baseline70: '70 分基准',
			breakEven: '分界分数',
			all: '任意分数都赚',
			none: '切了也不如直卖',
			cut: '切开更划算',
			raw: '直接卖原矿更划算',
			noCut: '不可切割',
			reasonImpurity: '杂质率超过 5%',
			reasonCorruption: '腐化率超过 10%',
			reasonZero: '重量或利用率为 0',
		},
	},
	en: {
		title: 'Faceting Profit Calculator',
		lead: 'Compare the expected income from selling a rough stone as-is or faceting it first.',
		groups: { stone: 'Stone', faceting: 'Faceting', bonuses: 'Bonuses' },
		fields: {
			weight: 'Size (g)',
			mineral: 'Mineral',
			unitPrice: 'Unit price',
			mineralCustom: 'None (enter unit price manually)',
			quality: 'Quality',
			activated: 'Quickened',
			impurity: 'Impurity (%)',
			damage: 'Damage (%)',
			corruption: 'Corruption (%)',
			cut: 'Cut',
			maxYield: 'Max gem yield (%)',
			score: 'Expected score',
			oreBonus: 'Ore sell bonus (%)',
			gemBonus: 'Faceted gem bonus (%)',
		},
		quality: ['Crude', 'Ordinary', 'Fine', 'Superb', 'Perfect', 'Exquisite'],
		reset: 'Reset',
		cutGain: 'Cut gain',
		notes: [
			'Score 70 is the baseline: scores below 70 reduce the value, and scores above 70 can reach about 2×.',
			'A stone cannot be faceted if impurity exceeds 5% or corruption exceeds 10%.',
			'Estimate based on the community Cut Calculator model; voxel, convexity, and aspect-ratio checks are not included. Actual sale prices are determined in-game.',
		],
		out: {
			rawOre: 'Raw ore',
			faceted: 'Faceted gem',
			difference: 'Difference',
			baseline70: '70-score baseline',
			breakEven: 'Break-even score',
			all: 'Any score wins',
			none: 'Cutting never wins',
			cut: 'Cutting is better',
			raw: 'Selling raw ore is better',
			noCut: 'Cannot cut',
			reasonImpurity: 'Impurity above 5%',
			reasonCorruption: 'Corruption above 10%',
			reasonZero: 'Weight or yield is 0',
		},
	},
	'zh-Hant': {
		title: '刻面收益計算器',
		lead: '比較同一塊礦石直接出售與刻面後出售的預計收入。',
		groups: { stone: '礦石', faceting: '刻面', bonuses: '加成' },
		fields: {
			weight: '大小 (g)',
			mineral: '礦物',
			unitPrice: '單價',
			mineralCustom: '不選（手動填單價）',
			quality: '品質',
			activated: '活化',
			impurity: '雜質 (%)',
			damage: '破損 (%)',
			corruption: '腐化 (%)',
			cut: '切法',
			maxYield: '最高寶石利用率 (%)',
			score: '預計分數',
			oreBonus: '礦石售價加成 (%)',
			gemBonus: '刻面售價加成 (%)',
		},
		quality: ['粗劣', '普通', '優良', '卓越', '完美', '絕品'],
		reset: '重設',
		cutGain: '切法增益',
		notes: [
			'預計分數以 70 分為基準：低於 70 分打折，高於 70 分最高約 2 倍。',
			'雜質率超過 5% 或腐化率超過 10% 時不能刻面。',
			'計算基於社群工具「切法計算器」的估算模型，不含體素、凸度、長寬比檢查；實際成交價以遊戲內為準。',
		],
		out: {
			rawOre: '原礦',
			faceted: '刻面寶石',
			difference: '差額',
			baseline70: '70 分基準',
			breakEven: '分界分數',
			all: '任意分數都賺',
			none: '切了也不如直賣',
			cut: '切開更划算',
			raw: '直接賣原礦更划算',
			noCut: '不可切割',
			reasonImpurity: '雜質率超過 5%',
			reasonCorruption: '腐化率超過 10%',
			reasonZero: '重量或利用率為 0',
		},
	},
	ja: {
		title: 'カット収益計算機',
		lead: '同じ原石をそのまま売る場合とカットして売る場合の予想収入を比較します。',
		groups: { stone: '原石', faceting: 'カット', bonuses: 'ボーナス' },
		fields: {
			weight: 'サイズ (g)',
			mineral: '鉱物',
			unitPrice: '単価',
			mineralCustom: '選択なし（単価を手入力）',
			quality: '品質',
			activated: '活性',
			impurity: '不純物 (%)',
			damage: '損傷 (%)',
			corruption: '腐敗 (%)',
			cut: 'カット方法',
			maxYield: '最大宝石歩留まり (%)',
			score: '予想スコア',
			oreBonus: '鉱石売値ボーナス (%)',
			gemBonus: 'カット宝石売値ボーナス (%)',
		},
		quality: ['粗悪', '普通', '良質', '極上', '完璧', '逸品'],
		reset: 'リセット',
		cutGain: 'カット補正',
		notes: [
			'予想スコアは 70 点が基準です。70 点未満は割引、70 点超は最大で約 2 倍になります。',
			'不純物率が 5% を超えるか、腐敗率が 10% を超えるとカットできません。',
			'コミュニティツール「カット計算機」の推定モデルに基づく概算です。ボクセル・凸度・縦横比のチェックは含みません。実際の売値はゲーム内で決まります。',
		],
		out: {
			rawOre: '原鉱',
			faceted: 'カット宝石',
			difference: '差額',
			baseline70: '70 点基準',
			breakEven: '損益分岐スコア',
			all: 'どのスコアでも得',
			none: 'カットしても直売に劣る',
			cut: 'カットした方がお得',
			raw: '原鉱のまま売る方がお得',
			noCut: 'カット不可',
			reasonImpurity: '不純物率が 5% を超えています',
			reasonCorruption: '腐敗率が 10% を超えています',
			reasonZero: '重量または歩留まりが 0',
		},
	},
	ko: {
		title: '패싯 수익 계산기',
		lead: '같은 원석을 그대로 팔 때와 커팅해서 팔 때의 예상 수입을 비교합니다.',
		groups: { stone: '원석', faceting: '패싯', bonuses: '보너스' },
		fields: {
			weight: '크기 (g)',
			mineral: '광물',
			unitPrice: '단가',
			mineralCustom: '선택 안 함 (단가 직접 입력)',
			quality: '품질',
			activated: '활성',
			impurity: '불순물 (%)',
			damage: '손상 (%)',
			corruption: '부패 (%)',
			cut: '컷',
			maxYield: '최대 보석 활용률 (%)',
			score: '예상 점수',
			oreBonus: '광석 판매 보너스 (%)',
			gemBonus: '패싯 판매 보너스 (%)',
		},
		quality: ['조악', '보통', '우량', '탁월', '완벽', '최상품'],
		reset: '초기화',
		cutGain: '컷 보정',
		notes: [
			'예상 점수는 70점이 기준입니다. 70점 미만은 할인되고, 70점 초과는 최대 약 2배까지 올라갑니다.',
			'불순물 비율이 5%를 초과하거나 부패율이 10%를 초과하면 커팅할 수 없습니다.',
			'커뮤니티 도구 ‘컷 계산기’의 추정 모델을 기반으로 하며, 복셀·볼록도·종횡비 검사는 포함하지 않습니다. 실제 판매가는 게임 내에서 정해집니다.',
		],
		out: {
			rawOre: '원광',
			faceted: '패싯 보석',
			difference: '차액',
			baseline70: '70점 기준',
			breakEven: '손익분기 점수',
			all: '어떤 점수든 이득',
			none: '커팅해도 직판보다 못함',
			cut: '커팅이 더 이득',
			raw: '원광을 그대로 파는 게 더 이득',
			noCut: '커팅 불가',
			reasonImpurity: '불순물 비율이 5%를 초과합니다',
			reasonCorruption: '부패율이 10%를 초과합니다',
			reasonZero: '무게 또는 활용률이 0',
		},
	},
	de: {
		title: 'Schliffgewinn-Rechner',
		lead: 'Vergleiche die erwarteten Einnahmen, wenn du einen Rohstein direkt verkaufst oder ihn vorher facettierst.',
		groups: { stone: 'Rohstein', faceting: 'Schliff', bonuses: 'Boni' },
		fields: {
			weight: 'Größe (g)',
			mineral: 'Mineral',
			unitPrice: 'Einzelpreis',
			mineralCustom: 'Keine Auswahl (Stückpreis manuell)',
			quality: 'Qualität',
			activated: 'Belebt',
			impurity: 'Verunreinigung (%)',
			damage: 'Beschädigung (%)',
			corruption: 'Verderbnis (%)',
			cut: 'Schliffart',
			maxYield: 'Max. Edelsteinausbeute (%)',
			score: 'Erwartete Punktzahl',
			oreBonus: 'Erzverkaufsbonus (%)',
			gemBonus: 'Facettierter Verkaufsbonus (%)',
		},
		quality: ['Minderwertig', 'Gewöhnlich', 'Gut', 'Hervorragend', 'Perfekt', 'Meisterhaft'],
		reset: 'Zurücksetzen',
		cutGain: 'Schliffbonus',
		notes: [
			'70 Punkte sind der Basiswert: darunter sinkt der Wert, darüber sind bis zu etwa das Doppelte möglich.',
			'Bei mehr als 5 % Verunreinigung oder mehr als 10 % Verderbnis kann der Stein nicht facettiert werden.',
			'Schätzung auf Basis des Community-Modells „Schliffrechner“; Prüfungen von Voxel, Konvexität und Seitenverhältnis sind nicht enthalten. Der tatsächliche Verkaufspreis wird im Spiel bestimmt.',
		],
		out: {
			rawOre: 'Roherz',
			faceted: 'Facettierter Edelstein',
			difference: 'Unterschied',
			baseline70: '70-Punkte-Basis',
			breakEven: 'Gewinnschwelle',
			all: 'Jede Punktzahl lohnt sich',
			none: 'Schleifen lohnt sich nie',
			cut: 'Schleifen ist besser',
			raw: 'Rohverkauf ist besser',
			noCut: 'Nicht schneidbar',
			reasonImpurity: 'Verunreinigung über 5 %',
			reasonCorruption: 'Verderbnis über 10 %',
			reasonZero: 'Gewicht oder Ausbeute ist 0',
		},
	},
	fr: {
		title: 'Calculateur de gain de taille',
		lead: 'Comparez le revenu prévu en vendant une pierre brute telle quelle ou après la taille.',
		groups: { stone: 'Pierre brute', faceting: 'Taille', bonuses: 'Bonus' },
		fields: {
			weight: 'Taille (g)',
			mineral: 'Minéral',
			unitPrice: 'Prix unitaire',
			mineralCustom: 'Aucune sélection (prix unitaire manuel)',
			quality: 'Qualité',
			activated: 'Activé',
			impurity: 'Impuretés (%)',
			damage: 'Dommages (%)',
			corruption: 'Corruption (%)',
			cut: 'Méthode de taille',
			maxYield: 'Rendement max. en gemme (%)',
			score: 'Score prévu',
			oreBonus: 'Bonus vente minerai (%)',
			gemBonus: 'Bonus vente gemme taillée (%)',
		},
		quality: ['Médiocre', 'Ordinaire', 'Excellent', 'Remarquable', 'Parfait', 'Exceptionnel'],
		reset: 'Réinitialiser',
		cutGain: 'Bonus de taille',
		notes: [
			'Le score de référence est 70 : en dessous il réduit la valeur, au-dessus il peut atteindre environ 2×.',
			'Impossible de tailler si les impuretés dépassent 5 % ou la corruption 10 %.',
			'Estimation basée sur le modèle du calculateur communautaire, sans vérification du voxel, de la convexité ni du rapport d’aspect. Le prix réel est fixé dans le jeu.',
		],
		out: {
			rawOre: 'Minerai brut',
			faceted: 'Gemme taillée',
			difference: 'Écart',
			baseline70: 'Base de 70 points',
			breakEven: 'Score d’équilibre',
			all: 'Tous les scores sont rentables',
			none: 'La taille n’est jamais rentable',
			cut: 'La taille est plus rentable',
			raw: 'Vendre le minerai brut est plus rentable',
			noCut: 'Taille impossible',
			reasonImpurity: 'Impuretés supérieures à 5 %',
			reasonCorruption: 'Corruption supérieure à 10 %',
			reasonZero: 'Poids ou rendement nul',
		},
	},
	es: {
		title: 'Calculadora de ganancia de talla',
		lead: 'Compara los ingresos previstos al vender una piedra en bruto tal cual o después de facetarla.',
		groups: { stone: 'Piedra en bruto', faceting: 'Talla', bonuses: 'Bonificaciones' },
		fields: {
			weight: 'Tamaño (g)',
			mineral: 'Mineral',
			unitPrice: 'Precio unitario',
			mineralCustom: 'Sin selección (precio unitario manual)',
			quality: 'Calidad',
			activated: 'Activado',
			impurity: 'Impureza (%)',
			damage: 'Daño (%)',
			corruption: 'Corrupción (%)',
			cut: 'Talla',
			maxYield: 'Rendimiento máx. de talla (%)',
			score: 'Puntuación prevista',
			oreBonus: 'Bonif. venta mena (%)',
			gemBonus: 'Bonif. venta gema tallada (%)',
		},
		quality: ['Tosco', 'Común', 'Excelente', 'Excepcional', 'Perfecto', 'Obra maestra'],
		reset: 'Restablecer',
		cutGain: 'Bonificación de talla',
		notes: [
			'La puntuación de referencia es 70: por debajo reduce el valor y por encima puede llegar a unas 2×.',
			'No se puede tallar si la impureza supera el 5 % o la corrupción el 10 %.',
			'Estimación basada en el modelo de la calculadora comunitaria; no incluye comprobaciones de vóxel, convexidad ni proporción de aspecto. El precio real se determina en el juego.',
		],
		out: {
			rawOre: 'Mena en bruto',
			faceted: 'Gema facetada',
			difference: 'Diferencia',
			baseline70: 'Base de 70 puntos',
			breakEven: 'Puntuación de equilibrio',
			all: 'Cualquier puntuación gana',
			none: 'Tallar nunca compensa',
			cut: 'Tallar es mejor',
			raw: 'Vender la mena en bruto es mejor',
			noCut: 'No se puede tallar',
			reasonImpurity: 'Impureza superior al 5 %',
			reasonCorruption: 'Corrupción superior al 10 %',
			reasonZero: 'Peso o rendimiento es 0',
		},
	},
	ru: {
		title: 'Калькулятор прибыли огранки',
		lead: 'Сравните ожидаемый доход от продажи камня в необработанном виде и после огранки.',
		groups: { stone: 'Камень', faceting: 'Огранка', bonuses: 'Бонусы' },
		fields: {
			weight: 'Размер (g)',
			mineral: 'Минерал',
			unitPrice: 'Цена за единицу',
			mineralCustom: 'Не выбрано (цена за единицу вручную)',
			quality: 'Качество',
			activated: 'Активированный',
			impurity: 'Примеси (%)',
			damage: 'Повреждение (%)',
			corruption: 'Порча (%)',
			cut: 'Огранка',
			maxYield: 'Макс. выход самоцвета (%)',
			score: 'Ожидаемые очки',
			oreBonus: 'Бонус к продаже руды (%)',
			gemBonus: 'Бонус к продаже огранённого камня (%)',
		},
		quality: ['Низкое качество', 'Обычное', 'Хорошее', 'Превосходное', 'Идеальное', 'Шедевральное'],
		reset: 'Сброс',
		cutGain: 'Бонус огранки',
		notes: [
			'База — 70 баллов: ниже значение снижается, выше может достигать примерно 2×.',
			'Огранка невозможна при примесях более 5 % или порче более 10 %.',
			'Оценка по модели сообщества «Калькулятор огранки»; проверки вокселей, выпуклости и соотношения сторон не учитываются. Фактическая цена определяется в игре.',
		],
		out: {
			rawOre: 'Необработанная руда',
			faceted: 'Огранённый самоцвет',
			difference: 'Разница',
			baseline70: 'База 70 баллов',
			breakEven: 'Безубыточный балл',
			all: 'Любой результат выгоден',
			none: 'Огранка никогда не выгодна',
			cut: 'Огранка выгоднее',
			raw: 'Продажа руды выгоднее',
			noCut: 'Нельзя гранить',
			reasonImpurity: 'Примеси больше 5 %',
			reasonCorruption: 'Порча больше 10 %',
			reasonZero: 'Масса или выход равны 0',
		},
	},
	'pt-BR': {
		title: 'Calculadora de Lucro de Lapidação',
		lead: 'Compare a receita estimada ao vender uma pedra bruta ou após lapidá-la.',
		groups: { stone: 'Pedra bruta', faceting: 'Lapidação', bonuses: 'Bônus' },
		fields: {
			weight: 'Tamanho (g)',
			mineral: 'Mineral',
			unitPrice: 'Preço unitário',
			mineralCustom: 'Nenhuma seleção (preço unitário manual)',
			quality: 'Qualidade',
			activated: 'Desperto',
			impurity: 'Impureza (%)',
			damage: 'Dano (%)',
			corruption: 'Corrupção (%)',
			cut: 'Corte',
			maxYield: 'Aproveitamento máx. da gema (%)',
			score: 'Pontuação prevista',
			oreBonus: 'Bônus de venda do minério (%)',
			gemBonus: 'Bônus de venda da gema lapidada (%)',
		},
		quality: ['Grosseira', 'Comum', 'Boa', 'Superior', 'Perfeita', 'Excepcional'],
		reset: 'Redefinir',
		cutGain: 'Bônus do corte',
		notes: [
			'A pontuação de referência é 70: abaixo disso o valor cai; acima, pode chegar a cerca de 2×.',
			'Não é possível lapidar se a impureza passar de 5% ou a corrupção de 10%.',
			'Estimativa baseada no modelo da calculadora da comunidade; não inclui verificações de voxel, convexidade nem proporção. O preço real é determinado no jogo.',
		],
		out: {
			rawOre: 'Minério bruto',
			faceted: 'Gema lapidada',
			difference: 'Diferença',
			baseline70: 'Base de 70 pontos',
			breakEven: 'Pontuação de equilíbrio',
			all: 'Qualquer pontuação é lucrativa',
			none: 'Lapidar nunca compensa',
			cut: 'Lapidar compensa mais',
			raw: 'Vender o minério bruto compensa mais',
			noCut: 'Não é possível lapidar',
			reasonImpurity: 'Impureza acima de 5%',
			reasonCorruption: 'Corrupção acima de 10%',
			reasonZero: 'Peso ou aproveitamento é 0',
		},
	},
};

export function calcUI(locale: string): CalcUI {
	return CALC_UI[locale as LocaleKey] ?? CALC_UI['zh-CN'];
}

/** 矿物 / 刻面加工页右侧悬浮窗的短标题（2026-12-17 用户要求） */
export const CALC_WIDGET_TITLE: Record<LocaleKey, string> = {
	'zh-CN': '刻面计算器',
	en: 'Faceting Calculator',
	'zh-Hant': '刻面計算器',
	ja: 'カット計算機',
	ko: '패싯 계산기',
	de: 'Schliffrechner',
	fr: 'Calculateur de taille',
	es: 'Calculadora de talla',
	ru: 'Калькулятор огранки',
	'pt-BR': 'Calculadora de Lapidação',
};

export function calcWidgetTitle(locale: string): string {
	return CALC_WIDGET_TITLE[locale as LocaleKey] ?? CALC_WIDGET_TITLE['zh-CN'];
}

/** 计算器底部的作者署名（2026-12-17 用户要求） */
export const CALC_CREDIT: Record<LocaleKey, string> = {
	'zh-CN': '工具作者 - Gatito',
	en: 'Tool author - Gatito',
	'zh-Hant': '工具作者 - Gatito',
	ja: 'ツール作者 - Gatito',
	ko: '도구 제작자 - Gatito',
	de: 'Tool-Autor - Gatito',
	fr: 'Auteur de l’outil - Gatito',
	es: 'Autor de la herramienta - Gatito',
	ru: 'Автор инструмента - Gatito',
	'pt-BR': 'Autor da ferramenta - Gatito',
};

export function calcCredit(locale: string): string {
	return CALC_CREDIT[locale as LocaleKey] ?? CALC_CREDIT['zh-CN'];
}

export function calcTitle(locale: string): string {
	return calcUI(locale).title;
}
