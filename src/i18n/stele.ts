/**
 * 石碑三座的页面文案。
 * 标题与介绍全部取游戏本地化里的官方译名（用 scripts/lookup-zh.py 查的）：
 *   合一石碑 = Unity Stele / 合一の石碑 / Einheitsstele …
 *   催化石碑 = Catalyst Stele / 触媒の石碑 / Katalysestele …
 *   辐光石碑 = Radiant Stele / 輻光の石碑 / Strahlenstele …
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

/** 三个子页的 slug（顺序与侧边栏一致） */
export const STELE_SLUGS = ['unity', 'catalyst', 'radiant'] as const;

export const STELE_TITLES: Record<LocaleKey, Record<string, string>> = {
	'zh-CN': { unity: '合一石碑', catalyst: '催化石碑', radiant: '辐光石碑' },
	en: { unity: 'Unity Stele', catalyst: 'Catalyst Stele', radiant: 'Radiant Stele' },
	'zh-Hant': { unity: '合一石碑', catalyst: '催化石碑', radiant: '輻光石碑' },
	ja: { unity: '合一の石碑', catalyst: '触媒の石碑', radiant: '輻光の石碑' },
	ko: { unity: '합일 비석', catalyst: '촉매 비석', radiant: '광휘 비석' },
	de: { unity: 'Einheitsstele', catalyst: 'Katalysestele', radiant: 'Strahlenstele' },
	fr: { unity: 'Stèle d’unité', catalyst: 'Stèle de catalyse', radiant: 'Stèle de Radiance' },
	es: { unity: 'Monolito de la Unidad', catalyst: 'Monolito catalizador', radiant: 'Monolito de radiancia' },
	ru: { unity: 'Стела единения', catalyst: 'Каталитическая стела', radiant: 'Стела сияния' },
	'pt-BR': { unity: 'Estela da União', catalyst: 'Estela Catalisadora', radiant: 'Estela Radiante' },
};

/** 游戏内石碑界面上的那句介绍（locres 原文） */export const STELE_DESCS: Record<LocaleKey, Record<string, string>> = {
	'zh-CN': {
		unity: '合一石碑对应金属“水银”，能让矿石表面生长出相同矿物类型的新结构。',
		catalyst: '催化石碑对应金属“银”，能将多个矿石转化为单个高价值矿石。',
		radiant: '辐光对应金属“金”，能提升矿石的品质。',
	},
	en: {
		unity: 'The Unity Stele is associated with mercury. It grows new structures of the same mineral type on the surface of the ore.',
		catalyst: 'The Catalyst Stele corresponds to the metal “silver” and can turn several pieces of ore into a single piece of high-value ore.',
		radiant: 'Radiance corresponds to the metal “gold” and can improve the quality of ore.',
	},
	'zh-Hant': {
		unity: '合一石碑對應金屬「水銀」，能讓礦石表面長出相同礦物類型的新結構。',
		catalyst: '催化石碑對應金屬「銀」，能將多塊礦石轉化為單塊高價值礦石。',
		radiant: '輻光對應金屬「金」，能提升礦石品質。',
	},
	ja: {
		unity: '合一の石碑が対応する金属は「水銀」。鉱石の表面に、同じ種類の鉱物からなる新たな構造を成長させる。',
		catalyst: '触媒の石碑に対応する金属は「銀」。複数の鉱石を、価値の高い一つの鉱石に転化できる。',
		radiant: '輻光の石碑に対応する金属は「金」。鉱石の品質を高められる。',
	},
	ko: {
		unity: '합일 비석은 금속 ‘수은’에 대응하며, 광석 표면에 같은 광물 종류의 새로운 구조가 자라나게 할 수 있습니다.',
		catalyst: '촉매 비석은 금속 ‘은’에 대응합니다. 여러 광석을 가치가 높은 광석 하나로 바꿀 수 있습니다.',
		radiant: '광휘 비석은 금속 ‘금’에 대응하며 광석의 품질을 높일 수 있습니다.',
	},
	de: {
		unity: 'Die Einheitsstele entspricht dem Metall „Quecksilber“. Sie lässt auf der Erzoberfläche neue Strukturen desselben Mineraltyps wachsen.',
		catalyst: 'Die Katalysestele entspricht dem Metall „Silber“ und kann mehrere Erze in ein einziges wertvolles Erz umwandeln.',
		radiant: 'Die Strahlungslichtstele entspricht dem Metall „Gold“ und kann die Qualität von Erz erhöhen.',
	},
	fr: {
		unity: 'Associée au mercure, la stèle d’unité fait pousser de nouvelles structures du même type de minéral à la surface du minerai.',
		catalyst: 'Associée à l’argent, la stèle de catalyse transforme plusieurs minerais en un seul minerai de grande valeur.',
		radiant: 'Associée à l’or, la stèle de radiance permet d’améliorer la qualité du minerai.',
	},
	es: {
		unity: 'El Monolito de la Unidad está asociado al mercurio. Hace crecer nuevas estructuras del mismo tipo de mineral en la superficie de la mena.',
		catalyst: 'El monolito catalizador está asociado al metal «plata» y puede convertir varias menas en una sola mena de gran valor.',
		radiant: 'El Monolito de radiancia corresponde al metal «oro» y puede mejorar la calidad del mineral.',
	},
	ru: {
		unity: 'Стела единения соответствует металлу «ртуть» и позволяет вырастить на поверхности руды новые структуры из того же минерала.',
		catalyst: 'Каталитическая стела соответствует металлу «серебро» и превращает несколько кусков руды в один более ценный.',
		radiant: 'Стеле сияния соответствует металл «золото». Она может повысить качество руды.',
	},
	'pt-BR': {
		unity: 'A Estela da União corresponde ao metal "mercúrio" e faz crescer novas estruturas do mesmo tipo de mineral na superfície do minério.',
		catalyst: 'A Estela Catalisadora corresponde ao metal "prata" e pode transformar vários minérios em uma única peça de alto valor.',
		radiant: 'A radiância corresponde ao metal "ouro" e pode melhorar a qualidade do minério.',
	},
};

/** 六个升级项的官方译名（locres 里都有，scripts/lookup-zh.py 查的） */
export const STELE_UPGRADE_NAMES: Record<LocaleKey, Record<string, string>> = {
	'zh-CN': { growth: '生长规模', fragment: '余料效率', rite: '仪式承载量', noble: '贵金属用量', quality: '可放置品质', leap: '品质跃升' },
	en: {
		growth: 'Growth Scale',
		fragment: 'Fragment Efficiency',
		rite: 'Rite Capacity',
		noble: 'Precious Metal Use',
		quality: 'Accepted Ore Quality',
		leap: 'Quality Leap',
	},
	'zh-Hant': { growth: '生長規模', fragment: '餘料效率', rite: '儀式承載量', noble: '貴金屬用量', quality: '可放置品質', leap: '品質躍升' },
	ja: {
		growth: '成長規模',
		fragment: '端材消費量',
		rite: '儀式に投入できる鉱石数',
		noble: '貴金属の使用量',
		quality: '置ける鉱石の品質',
		leap: '品質の2段階上昇',
	},
	ko: { growth: '성장 규모', fragment: '파편 효율', rite: '의식 수용량', noble: '귀금속 사용량', quality: '배치 가능 품질', leap: '품질 도약' },
	de: {
		growth: 'Wachstumsumfang',
		fragment: 'Bruchstückeffizienz',
		rite: 'Ritualkapazität',
		noble: 'Edelmetallverbrauch',
		quality: 'Zulässige Erzqualität',
		leap: 'Qualitätssprung',
	},
	fr: {
		growth: 'Ampleur de la croissance',
		fragment: 'Efficacité des fragments',
		rite: 'Capacité du rituel',
		noble: 'Consommation de métal précieux',
		quality: 'Qualité admise',
		leap: 'Bond de qualité',
	},
	es: {
		growth: 'Escala de crecimiento',
		fragment: 'Eficiencia de fragmentos',
		rite: 'Capacidad del ritual',
		noble: 'Consumo de metal noble',
		quality: 'Calidad admitida',
		leap: 'Salto de calidad',
	},
	ru: {
		growth: 'Масштаб роста',
		fragment: 'Расход осколков',
		rite: 'Вместимость ритуала',
		noble: 'Расход благородного металла',
		quality: 'Допустимое качество',
		leap: 'Скачок качества',
	},
	'pt-BR': {
		growth: 'Escala de Crescimento',
		fragment: 'Eficiência de Fragmentos',
		rite: 'Capacidade do Ritual',
		noble: 'Consumo de metal precioso',
		quality: 'Qualidade aceita',
		leap: 'Salto de Qualidade',
	},
};

/** 升级表格的列头 + 时长写法（游戏里是「1 小时 / 1.5 小时」这种） */
export interface SteleTableUI {
	level: string;
	license: string;
	coin: string;
	time: string;
	materials: string;
	/** 传入小时数（0.5 的倍数），返回界面写法 */
	hours: (h: number) => string;
}

export const STELE_TABLE: Record<LocaleKey, SteleTableUI> = {
	'zh-CN': {
		level: '等级', license: '执照', coin: '千年币', time: '用时', materials: '材料',
		hours: (h) => `${h} 小时`,
	},
	en: {
		level: 'Level', license: 'Licence', coin: 'Millennium Coin', time: 'Time', materials: 'Materials',
		hours: (h) => (h === 1 ? '1 hour' : `${h} hours`),
	},
	'zh-Hant': {
		level: '等級', license: '執照', coin: '千年幣', time: '耗時', materials: '材料',
		hours: (h) => `${h} 小時`,
	},
	ja: {
		level: 'レベル', license: 'ライセンス', coin: '千年貨', time: '所要時間', materials: '材料',
		hours: (h) => `${h} 時間`,
	},
	ko: {
		level: '레벨', license: '면허', coin: '천년화폐', time: '소요 시간', materials: '재료',
		hours: (h) => `${h}시간`,
	},
	de: {
		level: 'Stufe', license: 'Lizenz', coin: 'Jahrtausendmünze', time: 'Dauer', materials: 'Material',
		hours: (h) => (h === 1 ? '1 Stunde' : `${h} Stunden`),
	},
	fr: {
		level: 'Niveau', license: 'Licence', coin: 'Pièce millénaire', time: 'Durée', materials: 'Matériaux',
		hours: (h) => (h === 1 ? '1 heure' : `${h} heures`),
	},
	es: {
		level: 'Nivel', license: 'Licencia', coin: 'Moneda milenaria', time: 'Duración', materials: 'Materiales',
		hours: (h) => (h === 1 ? '1 hora' : `${h} horas`),
	},
	ru: {
		level: 'Уровень', license: 'Лицензия', coin: 'Монета тысячелетия', time: 'Время', materials: 'Материалы',
		hours: (h) => `${h} ч`,
	},
	'pt-BR': {
		level: 'Nível', license: 'Licença', coin: 'Moeda do Milênio', time: 'Duração', materials: 'Materiais',
		hours: (h) => (h === 1 ? '1 hora' : `${h} horas`),
	},
};

/** 材料种类的官方译名（沿用矿物分类的译名，见 minerals-i18n.json 的 categories） */
export const STELE_MATERIALS: Record<LocaleKey, Record<string, string>> = {
	'zh-CN': { base: '贱金属', crystal: '贵晶', metal: '贵金属', rock: '岩石', corundum: '刚玉' },
	en: { base: 'Base Metals', crystal: 'Noble Crystal', metal: 'Precious Metals', rock: 'Rock', corundum: 'Corundum' },
	'zh-Hant': { base: '賤金屬', crystal: '貴晶', metal: '貴金屬', rock: '岩石', corundum: '剛玉' },
	ja: { base: '卑金属', crystal: '貴晶', metal: '貴金属', rock: '岩石', corundum: '剛玉' },
	ko: { base: '비귀금속', crystal: '귀정', metal: '귀금속', rock: '암석', corundum: '강옥' },
	de: { base: 'Unedles Metall', crystal: 'Edelkristall', metal: 'Edelmetall', rock: 'Gestein', corundum: 'Korund' },
	fr: { base: 'Métaux communs', crystal: 'Cristal précieux', metal: 'Métaux précieux', rock: 'Roche', corundum: 'Corindon' },
	es: { base: 'Metal base', crystal: 'Cristal noble', metal: 'Metal precioso', rock: 'Roca', corundum: 'Corindón' },
	ru: { base: 'Неблагородные металлы', crystal: 'Драгоценный кристалл', metal: 'Благородные металлы', rock: 'Порода', corundum: 'Корунд' },
	'pt-BR': { base: 'Metais Comuns', crystal: 'Cristal Nobre', metal: 'Metais Preciosos', rock: 'Rocha', corundum: 'Coríndon' },
};

/** 升级项下面那行「可能用到的材料」的标签 */
export const STELE_MAYUSE: Record<LocaleKey, string> = {
	'zh-CN': '可能用到的材料',
	en: 'Materials it may use',
	'zh-Hant': '可能用到的材料',
	ja: '使用する可能性のある材料',
	ko: '사용할 수 있는 재료',
	de: 'Mögliche Materialien',
	fr: 'Matériaux possibles',
	es: 'Materiales posibles',
	ru: 'Возможные материалы',
	'pt-BR': 'Materiais possíveis',
};

/** 催化石碑的输出矿种价值表（88 种，数据来自用户提供的实装表） */
export interface CatalystOutputsUI {
	title: string;
	desc: string;
	cols: { ore: string; est: string; tierDiff: string; ratio: string };
}

export const CATALYST_OUTPUTS: Record<LocaleKey, CatalystOutputsUI> = {
	'zh-CN': {
		title: '输出矿种价值表',
		desc: '催化石碑会把投入矿石的原始价值总和换算成估值，输出与估值最接近的矿种。下表是 88 种可输出矿种及其估值，按估值升序排列。',
		cols: { ore: '矿种', est: '估值', tierDiff: '档位差', ratio: '倍数' },
	},
	en: {
		title: 'Output ore values',
		desc: 'The Catalyst Stele converts the total base value of the ore you put in into an estimate, then outputs the ore closest to that estimate. These are the 88 possible outputs, sorted by estimate.',
		cols: { ore: 'Ore', est: 'Estimate', tierDiff: 'Tier gap', ratio: 'Ratio' },
	},
	'zh-Hant': {
		title: '輸出礦種價值表',
		desc: '催化石碑會把投入礦石的原始價值總和換算成估值，輸出與估值最接近的礦種。下表是 88 種可輸出礦種及其估值，依估值升序排列。',
		cols: { ore: '礦種', est: '估值', tierDiff: '檔位差', ratio: '倍數' },
	},
	ja: {
		title: '出力鉱石の価値表',
		desc: '触媒の石碑は、入れた鉱石の元の価値の合計を推定値に換算し、その推定値に最も近い鉱石を出力します。以下は出力可能な 88 種の鉱石とその推定値です（推定値の昇順）。',
		cols: { ore: '鉱石', est: '推定値', tierDiff: '段階差', ratio: '倍率' },
	},
	ko: {
		title: '출력 광물 가치표',
		desc: '촉매 비석은 넣은 광석의 원래 가치 합계를 추정치로 환산한 뒤, 그 추정치에 가장 가까운 광물을 출력합니다. 아래는 출력 가능한 88종의 광물과 추정치입니다(추정치 오름차순).',
		cols: { ore: '광물', est: '추정치', tierDiff: '단계 차이', ratio: '배율' },
	},
	de: {
		title: 'Wertetabelle der Ausgabeerze',
		desc: 'Die Katalysestele rechnet die Summe des Grundwerts der eingelegten Erze in eine Schätzung um und gibt das Erz aus, das dieser Schätzung am nächsten liegt. Hier sind die 88 möglichen Ausgaben, nach Schätzung aufsteigend sortiert.',
		cols: { ore: 'Erz', est: 'Schätzung', tierDiff: 'Stufenabstand', ratio: 'Faktor' },
	},
	fr: {
		title: 'Valeurs des minerais produits',
		desc: 'La stèle de catalyse convertit la valeur de base totale du minerai placé en une estimation, puis produit le minerai le plus proche de cette estimation. Voici les 88 productions possibles, classées par estimation croissante.',
		cols: { ore: 'Minerai', est: 'Estimation', tierDiff: 'Écart de palier', ratio: 'Rapport' },
	},
	es: {
		title: 'Valores de los minerales producidos',
		desc: 'El monolito catalizador convierte la suma del valor base del mineral introducido en una estimación y produce el mineral más cercano a esa estimación. Estos son los 88 resultados posibles, ordenados por estimación ascendente.',
		cols: { ore: 'Mineral', est: 'Estimación', tierDiff: 'Diferencia de nivel', ratio: 'Proporción' },
	},
	ru: {
		title: 'Таблица ценности выдаваемых руд',
		desc: 'Каталитическая стела пересчитывает суммарную базовую ценность заложенной руды в оценку и выдаёт руду, ближайшую к этой оценке. Ниже — 88 возможных результатов по возрастанию оценки.',
		cols: { ore: 'Руда', est: 'Оценка', tierDiff: 'Разрыв ступени', ratio: 'Кратность' },
	},
	'pt-BR': {
		title: 'Valores dos minérios produzidos',
		desc: 'A Estela Catalisadora converte a soma do valor base do minério colocado em uma estimativa e produz o minério mais próximo dessa estimativa. Estes são os 88 resultados possíveis, em ordem crescente de estimativa.',
		cols: { ore: 'Minério', est: 'Estimativa', tierDiff: 'Diferença de nível', ratio: 'Proporção' },
	},
};
