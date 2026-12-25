/**
 * 矿物页的多语言文案。
 * - 列头等术语优先采用游戏本地化里的官方译名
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

export interface MineralsUI {
	title: string;
	lead: string;
	gradeAny: string;
	gradeAtLeast: (n: number) => string;
	colorAny: string;
	effectAny: string;
	effectOn: string;
	effectNote: string;
	allCategories: string;
	shown: (n: number, total: number) => string;
	empty: string;
	note: string;
	catNote: Record<string, string>;
	cols: {
		name: string;
		en: string;
		category: string;
		grade: string;
		hard: string;
		tough: string;
		price: string;
		color: string;
		effect: string;
		temp: string;
		sources: string;
		commission: string;
	};
	kind: string;
	count: string;
}

const zhCat: Record<string, string> = {
	贵晶: '贵重宝石系，等级跨度最大',
	水晶: '含丰饶晶母等产出型矿种',
	金刚石: '钻石系，全局售价加成的来源',
	刚玉: '红宝石／蓝宝石系，含食色者变体',
	类玉宝石: '无法打磨，只能原石使用',
	生体组织: '低硬度、温度极敏感',
	贵金属: '主要用于加工与合金',
	贱金属: '常见工业矿，单价很低',
	岩石: '基础围岩，多为熔炼原料',
	异质: '事件与异常产出的特殊矿物',
	废料: '低价值残余，含玻璃块',
};

export const mineralsUI: Record<LocaleKey, MineralsUI> = {
	'zh-CN': {
		title: '矿物',
		lead: '全部矿物的等级、硬度、韧度、单价、刻面效果与购买途径。价格与刻面效果数值正相关——价格越高，吸引力和效果数值越高。',
		gradeAny: '等级：不限',
		gradeAtLeast: (n) => `${n} 级及以上`,
		colorAny: '颜色：全部',
		effectAny: '刻面宝石效果：全部',
		allCategories: '全部类别',
		shown: (n, total) => `显示 ${n} / ${total} 种`,
		empty: '没有匹配的矿物。',
		note: '数据来自测试版本整理的全矿物表，与游戏内本地化版本核对一致。',
		effectOn: '开启',
		effectNote: '刻面效果与数值来自游戏数据（矿物词条表）；绿松石、玛瑙、翡翠、青金石虽无法打磨，数据里仍带有效果词条（是否实际生效未实测）。',
		catNote: zhCat,
		cols: {
			name: '名称', en: '英文名', category: '类别', grade: '等级',
			hard: '硬', tough: '韧', price: '单价', color: '显色',
			effect: '刻面宝石效果', temp: '温度变化', sources: '获取途径（按执照）', commission: '委托',
		},
		kind: '种',
		count: '种',
	},
	en: {
		title: 'Minerals',
		lead: 'Grade, hardness, toughness, unit price, facet effect and sources for every mineral. Price and facet-effect values are positively correlated — the higher the price, the stronger the effect.',
		gradeAny: 'Grade: any',
		gradeAtLeast: (n) => `Grade ${n}+`,
		colorAny: 'Color: all',
		effectAny: 'Facet effect: all',
		allCategories: 'All categories',
		shown: (n, total) => `Showing ${n} / ${total}`,
		empty: 'No matching minerals.',
		note: 'Compiled from a playtest build; verified against the in-game localization data.',
		effectOn: 'On',
		effectNote: 'Facet effects and values come from the game data (mineral modifiers table). Turquoise, Agate, Jade, and Lapis Lazuli cannot be faceted, but still carry effect entries in the data (not yet tested in-game).',
		catNote: {
			'贵晶': 'Precious gems, widest grade span',
			'水晶': 'Includes broodstone-type yields',
			'金刚石': 'Diamond family, source of global price bonuses',
			'刚玉': 'Ruby / sapphire family, incl. chromavore variants',
			'类玉宝石': 'Cannot be polished, used as rough stone',
			'生体组织': 'Low hardness, very temperature-sensitive',
			'贵金属': 'Mainly for processing and alloys',
			'贱金属': 'Common industrial ore, very low unit price',
			'岩石': 'Base rock, mostly smelting stock',
			'异质': 'Special minerals from events and anomalies',
			'废料': 'Low-value remnants, includes glass chunks',
		},
		cols: {
			name: 'Name', en: 'English', category: 'Category', grade: 'Grade',
			hard: 'Hard', tough: 'Tough', price: 'Unit price', color: 'Color',
			effect: 'Facet effect', temp: 'Temperature', sources: 'Sources (by license)', commission: 'Commissions',
		},
		kind: '',
		count: 'entries',
	},
	'zh-Hant': {
		title: '礦物',
		lead: '全部礦物的等級、硬度、韌度、單價、刻面效果與購買途徑。價格與刻面效果數值正相關——價格越高，吸引力與效果數值越高。',
		gradeAny: '等級：不限',
		gradeAtLeast: (n) => `${n} 級以上`,
		colorAny: '顏色：全部',
		effectAny: '刻面寶石效果：全部',
		allCategories: '全部類別',
		shown: (n, total) => `顯示 ${n} / ${total} 筆`,
		empty: '沒有符合的礦物。',
		note: '資料來自測試版本整理的完整礦物表，已與遊戲內在地化版本核對一致。',
		effectOn: '開啟',
		effectNote: '刻面效果與數值來自遊戲資料（礦物詞條表）；綠松石、瑪瑙、翡翠、青金石雖無法打磨，資料裡仍帶有效果詞條（是否實際生效未實測）。',
		catNote: {
			'贵晶': '貴重寶石系，等級跨度最大',
			'水晶': '含豐饒晶母等產出型礦種',
			'金刚石': '鑽石系，全域售價加成的來源',
			'刚玉': '紅寶石／藍寶石系，含食色者變體',
			'类玉宝石': '無法打磨，只能原石使用',
			'生体组织': '低硬度、溫度極敏感',
			'贵金属': '主要用於加工與合金',
			'贱金属': '常見工業礦，單價很低',
			'岩石': '基礎圍岩，多為熔煉原料',
			'异质': '事件與異常產出的特殊礦物',
			'废料': '低價值殘餘，含玻璃塊',
		},
		cols: {
			name: '名稱', en: '英文名', category: '類別', grade: '等級',
			hard: '硬度', tough: '韌度', price: '單價', color: '顯色',
			effect: '刻面寶石效果', temp: '溫度變化', sources: '取得途徑（依執照）', commission: '委託',
		},
		kind: '種',
		count: '筆',
	},
	ja: {
		title: '鉱物',
		lead: '全鉱物の等級・硬度・靭度・単価・ファセット効果・入手経路。価格とファセット効果値は正の相関があり、価格が高いほど効果も強くなる。',
		gradeAny: '等級：指定なし',
		gradeAtLeast: (n) => `等級 ${n} 以上`,
		colorAny: '色：すべて',
		effectAny: 'ファセット効果：すべて',
		allCategories: 'すべてのカテゴリ',
		shown: (n, total) => `${n} / ${total} 件を表示`,
		empty: '該当する鉱物がありません。',
		note: 'テスト版の全鉱物表をもとに作成し、ゲーム内ローカライズと照合済み。',
		effectOn: '有効',
		effectNote: 'ファセット効果と数値はゲームデータ（鉱物モディファイア表）に基づいています。ターコイズ、メノウ、ヒスイ、ラピスラズリは研磨できませんが、データ上は効果の項目があります（実際に発動するかは未検証）。',
		catNote: {
			'贵晶': '貴重宝石系、等級の幅が最も広い',
			'水晶': '豊饒晶母などの産出型を含む',
			'金刚石': 'ダイヤ系、全体価格補正の源',
			'刚玉': 'ルビー／サファイア系、食色者の変種を含む',
			'类玉宝石': '研磨不可、原石のまま使用',
			'生体组织': '硬度が低く温度に非常に敏感',
			'贵金属': '主に加工と合金用',
			'贱金属': '一般的な工業鉱、単価は非常に低い',
			'岩石': '基礎母岩、主に精錬原料',
			'异质': 'イベントや異常から産出する特殊鉱物',
			'废料': '低価値の残滓、ガラス塊を含む',
		},
		cols: {
			name: '名称', en: '英語名', category: 'カテゴリ', grade: '等級',
			hard: '硬度', tough: '靭度', price: '単価', color: '色',
			effect: 'ファセット効果', temp: '温度変化', sources: '入手経路（免許別）', commission: '依頼',
		},
		kind: '種',
		count: '件',
	},
	ko: {
		title: '광물',
		lead: '모든 광물의 등급, 경도, 인성, 단가, 면 효과와 입수 경로. 가격과 면 효과 수치는 양의 상관관계가 있어 가격이 높을수록 효과도 강하다.',
		gradeAny: '등급: 제한 없음',
		gradeAtLeast: (n) => `등급 ${n} 이상`,
		colorAny: '색: 전체',
		effectAny: '면 효과: 전체',
		allCategories: '모든 분류',
		shown: (n, total) => `${n} / ${total}개 표시`,
		empty: '일치하는 광물이 없습니다.',
		note: '테스트 빌드의 전체 광물표를 바탕으로 작성했으며 게임 내 현지화와 대조 완료.',
		effectOn: '켜짐',
		effectNote: '패싯 효과와 수치는 게임 데이터(광물 속성표)에서 가져왔습니다. 터키석, 마노, 비취, 청금석은 연마할 수 없지만 데이터에는 효과 항목이 있습니다(실제 적용 여부는 미검증).',
		catNote: {
			'贵晶': '귀중 보석계, 등급 폭이 가장 넓음',
			'水晶': '풍요 결정모 등 산출형 포함',
			'金刚石': '다이아몬드계, 전체 가격 보정의 원천',
			'刚玉': '루비／사파이어계, 식색자 변종 포함',
			'类玉宝石': '연마 불가, 원석으로만 사용',
			'生体组织': '경도가 낮고 온도에 매우 민감',
			'贵金属': '주로 가공과 합금용',
			'贱金属': '흔한 산업광, 단가가 매우 낮음',
			'岩石': '기반 암석, 대부분 제련 원료',
			'异质': '이벤트와 이상 현상에서 나오는 특수 광물',
			'废料': '저가 잔여물, 유리 조각 포함',
		},
		cols: {
			name: '이름', en: '영문명', category: '분류', grade: '등급',
			hard: '경도', tough: '인성', price: '단가', color: '색',
			effect: '면 효과', temp: '온도 변화', sources: '입수 경로 (면허별)', commission: '의뢰',
		},
		kind: '종',
		count: '개',
	},
	de: {
		title: 'Mineralien',
		lead: 'Stufe, Härte, Zähigkeit, Stückpreis, Facettenschliff-Effekt und Bezugsquellen aller Minerale. Preis und Effektwert korrelieren positiv — je teurer, desto stärker der Effekt.',
		gradeAny: 'Stufe: beliebig',
		gradeAtLeast: (n) => `Ab Stufe ${n}`,
		colorAny: 'Farbe: alle',
		effectAny: 'Schliffeffekt: alle',
		allCategories: 'Alle Kategorien',
		shown: (n, total) => `${n} / ${total} angezeigt`,
		empty: 'Keine passenden Minerale.',
		note: 'Aus einer Testversion zusammengestellt und mit der Spiel-Lokalisierung abgeglichen.',
		effectOn: 'An',
		effectNote: 'Schliffeffekte und -werte stammen aus den Spieldaten (Mineralmodifikatoren-Tabelle). Türkis, Achat, Jade und Lapislazuli sind nicht polierbar, tragen aber dennoch Effekteinträge in den Daten (im Spiel nicht geprüft).',
		catNote: {
			'贵晶': 'Edelsteine, größte Stufenspanne',
			'水晶': 'Enthält Brutstein-Erträge',
			'金刚石': 'Diamantfamilie, Quelle globaler Preisboni',
			'刚玉': 'Rubin-/Saphirfamilie, inkl. Chromavoren',
			'类玉宝石': 'Nicht polierbar, nur als Rohstein',
			'生体组织': 'Geringe Härte, sehr temperaturempfindlich',
			'贵金属': 'Vor allem für Verarbeitung und Legierungen',
			'贱金属': 'Gängiges Industriemineral, sehr niedriger Preis',
			'岩石': 'Basishartgestein, meist Schmelzgut',
			'异质': 'Sonderminerale aus Ereignissen und Anomalien',
			'废料': 'Wertarme Reste, inkl. Glasstücke',
		},
		cols: {
			name: 'Name', en: 'Englisch', category: 'Kategorie', grade: 'Stufe',
			hard: 'Härte', tough: 'Zähigkeit', price: 'Stückpreis', color: 'Farbe',
			effect: 'Schliffeffekt', temp: 'Temperatur', sources: 'Bezugsquellen (nach Lizenz)', commission: 'Aufträge',
		},
		kind: '',
		count: 'Einträge',
	},
	fr: {
		title: 'Minéraux',
		lead: 'Niveau, dureté, ténacité, prix unitaire, effet de taille et sources de chaque minéral. Prix et effet sont corrélés positivement — plus le prix est élevé, plus l’effet est fort.',
		gradeAny: 'Niveau : indifférent',
		gradeAtLeast: (n) => `Niveau ${n}+`,
		colorAny: 'Couleur : toutes',
		effectAny: 'Effet de taille : tous',
		allCategories: 'Toutes les catégories',
		shown: (n, total) => `${n} / ${total} affichés`,
		empty: 'Aucun minéral correspondant.',
		note: 'Compilé à partir d’une version de test et vérifié avec la localisation du jeu.',
		effectOn: 'Activé',
		effectNote: 'Les effets et valeurs de taille proviennent des données du jeu (table des modificateurs de minéraux). La turquoise, l’agate, le jade et le lapis-lazuli ne sont pas polissables, mais possèdent tout de même des entrées d’effet dans les données (non testé en jeu).',
		catNote: {
			'贵晶': 'Gemmes précieuses, la plus large plage de niveaux',
			'水晶': 'Inclut les rendements de type cristal-mère',
			'金刚石': 'Famille du diamant, source des bonus de prix globaux',
			'刚玉': 'Famille rubis / saphir, variantes chromavores incluses',
			'类玉宝石': 'Non polissable, utilisé brut',
			'生体组织': 'Faible dureté, très sensible à la température',
			'贵金属': 'Surtout pour le travail et les alliages',
			'贱金属': 'Minerai industriel courant, prix très bas',
			'岩石': 'Roche de base, surtout pour la fonte',
			'异质': 'Minéraux spéciaux issus d’événements et d’anomalies',
			'废料': 'Résidus de faible valeur, dont des morceaux de verre',
		},
		cols: {
			name: 'Nom', en: 'Anglais', category: 'Catégorie', grade: 'Niveau',
			hard: 'Dureté', tough: 'Ténacité', price: 'Prix unitaire', color: 'Couleur',
			effect: 'Effet de taille', temp: 'Température', sources: 'Sources (par licence)', commission: 'Commandes',
		},
		kind: '',
		count: 'entrées',
	},
	es: {
		title: 'Minerales',
		lead: 'Nivel, dureza, tenacidad, precio unitario, efecto de facetado y fuentes de cada mineral. Precio y efecto están correlacionados positivamente: cuanto mayor el precio, más fuerte el efecto.',
		gradeAny: 'Nivel: cualquiera',
		gradeAtLeast: (n) => `Nivel ${n}+`,
		colorAny: 'Color: todos',
		effectAny: 'Efecto de facetado: todos',
		allCategories: 'Todas las categorías',
		shown: (n, total) => `Mostrando ${n} / ${total}`,
		empty: 'Ningún mineral coincide.',
		note: 'Recopilado de una versión de prueba y verificado con la localización del juego.',
		effectOn: 'Activado',
		effectNote: 'Los efectos y valores de facetado proceden de los datos del juego (tabla de modificadores de minerales). La turquesa, el ágata, el jade y el lapislázuli no se pueden pulir, pero aun así tienen entradas de efecto en los datos (sin probar en el juego).',
		catNote: {
			'贵晶': 'Gemas preciosas, el mayor rango de niveles',
			'水晶': 'Incluye rendimientos tipo cristal madre',
			'金刚石': 'Familia del diamante, origen de los bonus de precio globales',
			'刚玉': 'Familia rubí / zafiro, incluye variantes cromáfagas',
			'类玉宝石': 'No se puede pulir, se usa en bruto',
			'生体组织': 'Dureza baja, muy sensible a la temperatura',
			'贵金属': 'Sobre todo para procesado y aleaciones',
			'贱金属': 'Mineral industrial común, precio muy bajo',
			'岩石': 'Roca base, sobre todo para fundición',
			'异质': 'Minerales especiales de eventos y anomalías',
			'废料': 'Restos de bajo valor, incluye trozos de vidrio',
		},
		cols: {
			name: 'Nombre', en: 'Inglés', category: 'Categoría', grade: 'Nivel',
			hard: 'Dureza', tough: 'Tenacidad', price: 'Precio unitario', color: 'Color',
			effect: 'Efecto de facetado', temp: 'Temperatura', sources: 'Fuentes (por licencia)', commission: 'Encargos',
		},
		kind: '',
		count: 'entradas',
	},
	ru: {
		title: 'Минералы',
		lead: 'Уровень, твёрдость, вязкость, цена за единицу, эффект огранки и источники для каждого минерала. Цена и сила эффекта связаны: чем выше цена, тем сильнее эффект.',
		gradeAny: 'Уровень: любой',
		gradeAtLeast: (n) => `Уровень ${n}+`,
		colorAny: 'Цвет: все',
		effectAny: 'Эффект огранки: все',
		allCategories: 'Все категории',
		shown: (n, total) => `Показано ${n} / ${total}`,
		empty: 'Подходящих минералов нет.',
		note: 'Составлено по тестовой сборке и сверено с локализацией игры.',
		effectOn: 'Вкл.',
		effectNote: 'Эффекты и значения огранки взяты из данных игры (таблица модификаторов минералов). Бирюзу, агат, нефрит и лазурит нельзя огранить, но в данных у них всё же есть записи об эффектах (в игре не проверялось).',
		catNote: {
			'贵晶': 'Драгоценные камни, самый широкий диапазон уровней',
			'水晶': 'Включает кристаллы-прародители',
			'金刚石': 'Семейство алмазов, источник глобальных бонусов к цене',
			'刚玉': 'Семейство рубинов и сапфиров, включая хромаворов',
			'类玉宝石': 'Не полируется, используется как сырьё',
			'生体组织': 'Низкая твёрдость, очень чувствителен к температуре',
			'贵金属': 'В основном для обработки и сплавов',
			'贱金属': 'Обычная техническая руда, очень дешёвая',
			'岩石': 'Базовая порода, чаще всего на переплавку',
			'异质': 'Особые минералы из событий и аномалий',
			'废料': 'Малоценные остатки, включая осколки стекла',
		},
		cols: {
			name: 'Название', en: 'Англ.', category: 'Категория', grade: 'Уровень',
			hard: 'Твёрдость', tough: 'Вязкость', price: 'Цена', color: 'Цвет',
			effect: 'Эффект огранки', temp: 'Температура', sources: 'Источники (по лицензии)', commission: 'Заказы',
		},
		kind: '',
		count: 'записей',
	},
	'pt-BR': {
		title: 'Minerais',
		lead: 'Nível, dureza, tenacidade, preço unitário, efeito de lapidação e fontes de cada mineral. Preço e efeito são positivamente correlacionados — quanto maior o preço, mais forte o efeito.',
		gradeAny: 'Nível: qualquer',
		gradeAtLeast: (n) => `Nível ${n}+`,
		colorAny: 'Cor: todas',
		effectAny: 'Efeito de lapidação: todos',
		allCategories: 'Todas as categorias',
		shown: (n, total) => `Mostrando ${n} / ${total}`,
		empty: 'Nenhum mineral correspondente.',
		note: 'Compilado a partir de uma versão de teste e conferido com a localização do jogo.',
		effectOn: 'Ativo',
		effectNote: 'Os efeitos e valores de lapidação vêm dos dados do jogo (tabela de modificadores de minerais). Turquesa, ágata, jade e lápis-lazúli não podem ser polidos, mas ainda têm entradas de efeito nos dados (não testado no jogo).',
		catNote: {
			'贵晶': 'Gemas preciosas, maior faixa de níveis',
			'水晶': 'Inclui rendimentos de cristal-mãe',
			'金刚石': 'Família do diamante, origem dos bônus globais de preço',
			'刚玉': 'Família rubi / safira, inclui variantes cromáfagas',
			'类玉宝石': 'Não pode ser polido, usado em bruto',
			'生体组织': 'Dureza baixa, muito sensível à temperatura',
			'贵金属': 'Principalmente para processamento e ligas',
			'贱金属': 'Minério industrial comum, preço muito baixo',
			'岩石': 'Rocha base, sobretudo para fundição',
			'异质': 'Minerais especiais de eventos e anomalias',
			'废料': 'Restos de baixo valor, incluindo pedaços de vidro',
		},
		cols: {
			name: 'Nome', en: 'Inglês', category: 'Categoria', grade: 'Nível',
			hard: 'Dureza', tough: 'Tenacidade', price: 'Preço unitário', color: 'Cor',
			effect: 'Efeito de lapidação', temp: 'Temperatura', sources: 'Fontes (por licença)', commission: 'Encomendas',
		},
		kind: '',
		count: 'entradas',
	},
};
