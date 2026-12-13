/**
 * 矿物猎人页的多语言文案。
 * 线索原文、矿物名、执照名来自 hunter-i18n.json（游戏本地化）。
 */
export type LocaleKey =
	| 'zh-CN' | 'en' | 'zh-Hant' | 'ja' | 'ko'
	| 'de' | 'fr' | 'es' | 'ru' | 'pt-BR';

export interface HunterUI {
	title: string;
	lede: (n: number, total: number) => string;
	clueTitle: string;
	clueNote: (min: string, max: string) => string;
	cols: {
		mineral: string; category: string; level: string; license: string;
		basePrice: string; ordinary: string; fine: string; superb: string; cooldown: string;
	};
	meta: { license: string; price: string; cooldown: string; weight: string; repeatable: string };
	badge: { once: string; guaranteed: string; normal: string };
	yes: string;
	no: string;
	days: (n: number) => string;
	rules: { t: string; b: string; note?: string }[];
	rulesTitle: string;
	catalogTitle: (n: number) => string;
	catalogNote: string;
	note: string;
}

const zhRules = [
	{ t: '基础价递增', b: '基础价按执照从 600 起，逐档到 25,000。', note: '600 / 1200 / 2200 / 3800 / 6000 / 9000 / 13000 / 18000 / 25000' },
	{ t: '品质价', b: '普通 +20%、优良 +50%、卓越 +100%。', note: '未达门槛的档位不给报价，显示为「—」。' },
	{ t: '冷却', b: '常规名录按执照 3/3/3/4/4/4/5/5/5 天。', note: '特殊线索的冷却单独设定，多在 4–9 天。' },
	{ t: '保底与次数', b: '「保底」指这条线索稳定刷出，不代表一定出你要的品质。', note: '标「仅一次」的拿到后就再也刷不出来。' },
];

export const hunterUI: Record<LocaleKey, HunterUI> = {
	'zh-CN': {
		title: '矿物猎人',
		lede: (n, total) => `猎人给的是谜面，不直接报矿名。共 ${n} 条特殊线索，加 ${total} 条常规名录。谜面描述的是矿物特性，不是外观。`,
		clueTitle: '特殊线索对照',
		clueNote: (min, max) => `以下为完整对照，数据来自社区查询工具内置表。价格区间 ${min} ~ ${max}。`,
		cols: {
			mineral: '矿物', category: '类别', level: '等级', license: '执照',
			basePrice: '基础价', ordinary: '普通', fine: '优良', superb: '卓越', cooldown: '冷却',
		},
		meta: { license: '执照', price: '价格', cooldown: '冷却', weight: '重量', repeatable: '可重复' },
		badge: { once: '仅一次', guaranteed: '保底', normal: '非保底' },
		yes: '是', no: '否',
		days: (n) => `${n} 天`,
		rulesTitle: '下单规则',
		rules: zhRules,
		catalogTitle: (n) => `常规名录（${n} 条）`,
		catalogNote: '按执照分组。品质价三档依次为普通 / 优良 / 卓越，「—」表示该档不开放。',
		note: '线索与答案的对应关系为程序内硬编码，可信度高；具体到某一局的刷新结果仍以游戏内为准。',
	},
	en: {
		title: 'Mineral hunter',
		lede: (n, total) => `The hunter gives riddles, not mineral names. ${n} special clues plus ${total} regular catalogue entries. Each riddle describes a mineral's properties, not its appearance.`,
		clueTitle: 'Special clues',
		clueNote: (min, max) => `Full mapping below, from the community lookup tool's built-in table. Prices range ${min} – ${max}.`,
		cols: {
			mineral: 'Mineral', category: 'Category', level: 'Level', license: 'License',
			basePrice: 'Base price', ordinary: 'Ordinary', fine: 'Fine', superb: 'Superb', cooldown: 'Cooldown',
		},
		meta: { license: 'License', price: 'Price', cooldown: 'Cooldown', weight: 'Weight', repeatable: 'Repeatable' },
		badge: { once: 'One-shot', guaranteed: 'Guaranteed', normal: 'Not guaranteed' },
		yes: 'Yes', no: 'No',
		days: (n) => `${n} d`,
		rulesTitle: 'Ordering rules',
		rules: [
			{ t: 'Base price scales', b: 'Base price starts at 600 and rises with each license up to 25,000.', note: '600 / 1200 / 2200 / 3800 / 6000 / 9000 / 13000 / 18000 / 25000' },
			{ t: 'Quality price', b: 'Ordinary +20%, Fine +50%, Superb +100%.', note: 'Tiers below the threshold are quoted as “—”.' },
			{ t: 'Cooldown', b: 'Regular catalogue: 3/3/3/4/4/4/5/5/5 days by license.', note: 'Special clues have their own cooldowns, mostly 4–9 days.' },
			{ t: 'Guarantee and repeats', b: '“Guaranteed” means the clue reliably appears, not that you get the quality you want.', note: 'Entries marked one-shot never appear again once taken.' },
		],
		catalogTitle: (n) => `Regular catalogue (${n})`,
		catalogNote: 'Grouped by license. The three quality prices are Ordinary / Fine / Superb; “—” means that tier is unavailable.',
		note: 'Clue-to-answer mappings are hard-coded in the program, so they are reliable; what actually appears in a given run still follows the game.',
	},
	'zh-Hant': {
		title: '礦物獵人',
		lede: (n, total) => `獵人給的是謎面，不直接報礦名。共 ${n} 條特殊線索，加上 ${total} 條常規名錄。謎面描述的是礦物特性，不是外觀。`,
		clueTitle: '特殊線索對照',
		clueNote: (min, max) => `以下為完整對照，資料來自社群查詢工具的內建表。價格區間 ${min} ~ ${max}。`,
		cols: {
			mineral: '礦物', category: '類別', level: '等級', license: '執照',
			basePrice: '基礎價', ordinary: '普通', fine: '優良', superb: '卓越', cooldown: '冷卻',
		},
		meta: { license: '執照', price: '價格', cooldown: '冷卻', weight: '重量', repeatable: '可重複' },
		badge: { once: '僅一次', guaranteed: '保底', normal: '非保底' },
		yes: '是', no: '否',
		days: (n) => `${n} 天`,
		rulesTitle: '下單規則',
		rules: [
			{ t: '基礎價遞增', b: '基礎價依執照從 600 起，逐檔到 25,000。', note: '600 / 1200 / 2200 / 3800 / 6000 / 9000 / 13000 / 18000 / 25000' },
			{ t: '品質價', b: '普通 +20%、優良 +50%、卓越 +100%。', note: '未達門檻的檔位不給報價，顯示為「—」。' },
			{ t: '冷卻', b: '常規名錄依執照 3/3/3/4/4/4/5/5/5 天。', note: '特殊線索的冷卻另行設定，多在 4–9 天。' },
			{ t: '保底與次數', b: '「保底」指這條線索穩定出現，不代表一定出你要的品質。', note: '標「僅一次」的拿到後就再也刷不出來。' },
		],
		catalogTitle: (n) => `常規名錄（${n} 條）`,
		catalogNote: '依執照分組。品質價三檔依次為普通 / 優良 / 卓越，「—」表示該檔未開放。',
		note: '線索與答案的對應關係為程式內硬編碼，可信度高；某一局的實際刷新結果仍以遊戲內為準。',
	},
	ja: {
		title: '鉱物ハンター',
		lede: (n, total) => `ハンターは鉱物名ではなく謎かけを出します。特殊な手がかり ${n} 件と通常目録 ${total} 件。謎は見た目ではなく鉱物の性質を述べています。`,
		clueTitle: '特殊な手がかり',
		clueNote: (min, max) => `以下が完全な対応表です。コミュニティ製検索ツール内蔵の表に基づきます。価格帯は ${min} ～ ${max}。`,
		cols: {
			mineral: '鉱物', category: 'カテゴリ', level: '等級', license: 'ライセンス',
			basePrice: '基本価格', ordinary: '普通', fine: '優良', superb: '卓越', cooldown: 'クールダウン',
		},
		meta: { license: 'ライセンス', price: '価格', cooldown: 'クールダウン', weight: '重量', repeatable: '繰り返し可' },
		badge: { once: '一度きり', guaranteed: '確定', normal: '非確定' },
		yes: 'はい', no: 'いいえ',
		days: (n) => `${n} 日`,
		rulesTitle: '発注ルール',
		rules: [
			{ t: '基本価格の上昇', b: '基本価格はライセンスごとに 600 から 25,000 まで上がります。', note: '600 / 1200 / 2200 / 3800 / 6000 / 9000 / 13000 / 18000 / 25000' },
			{ t: '品質価格', b: '普通 +20%、優良 +50%、卓越 +100%。', note: '基準に満たない段階は「—」と表示されます。' },
			{ t: 'クールダウン', b: '通常目録はライセンス順に 3/3/3/4/4/4/5/5/5 日。', note: '特殊な手がかりは個別設定で、多くは 4〜9 日です。' },
			{ t: '確定と回数', b: '「確定」はその手がかりが安定して出るという意味で、欲しい品質が必ず出るわけではありません。', note: '「一度きり」とあるものは入手後は二度と出ません。' },
		],
		catalogTitle: (n) => `通常目録（${n} 件）`,
		catalogNote: 'ライセンス別に分類。品質価格は普通 / 優良 / 卓越の三区分で、「—」は未開放を意味します。',
		note: '手がかりと答えの対応はプログラム内で固定されており信頼できますが、実際の出現はゲーム内の挙動に従います。',
	},
	ko: {
		title: '광물 사냥꾼',
		lede: (n, total) => `사냥꾼은 광물 이름 대신 수수께끼를 줍니다. 특수 단서 ${n}개와 일반 목록 ${total}개. 수수께끼는 외형이 아니라 광물의 성질을 설명합니다.`,
		clueTitle: '특수 단서 대조',
		clueNote: (min, max) => `아래는 전체 대응표이며 커뮤니티 조회 도구의 내장 표를 따릅니다. 가격대는 ${min} ~ ${max}.`,
		cols: {
			mineral: '광물', category: '분류', level: '등급', license: '면허',
			basePrice: '기본가', ordinary: '보통', fine: '우수', superb: '탁월', cooldown: '재사용 대기',
		},
		meta: { license: '면허', price: '가격', cooldown: '대기', weight: '무게', repeatable: '반복 가능' },
		badge: { once: '1회 한정', guaranteed: '확정', normal: '비확정' },
		yes: '예', no: '아니오',
		days: (n) => `${n}일`,
		rulesTitle: '주문 규칙',
		rules: [
			{ t: '기본가 상승', b: '기본가는 면허에 따라 600에서 25,000까지 오릅니다.', note: '600 / 1200 / 2200 / 3800 / 6000 / 9000 / 13000 / 18000 / 25000' },
			{ t: '품질가', b: '보통 +20%, 우수 +50%, 탁월 +100%.', note: '기준에 못 미치는 등급은 「—」로 표시됩니다.' },
			{ t: '재사용 대기', b: '일반 목록은 면허별로 3/3/3/4/4/4/5/5/5일입니다.', note: '특수 단서는 별도로 설정되며 대개 4~9일입니다.' },
			{ t: '확정과 횟수', b: '「확정」은 해당 단서가 안정적으로 나온다는 뜻이며, 원하는 품질이 반드시 나온다는 뜻은 아닙니다.', note: '「1회 한정」은 획득 후 다시 나오지 않습니다.' },
		],
		catalogTitle: (n) => `일반 목록 (${n})`,
		catalogNote: '면허별로 묶었습니다. 품질가는 보통 / 우수 / 탁월 순이며 「—」는 해당 등급이 열리지 않았음을 뜻합니다.',
		note: '단서와 정답의 대응은 프로그램에 고정되어 있어 신뢰도가 높습니다. 실제 등장은 게임 내 동작을 따릅니다.',
	},
	de: {
		title: 'Mineralienjäger',
		lede: (n, total) => `Der Jäger gibt Rätsel statt Mineralnamen. ${n} besondere Hinweise plus ${total} reguläre Katalogeinträge. Das Rätsel beschreibt Eigenschaften, nicht das Aussehen.`,
		clueTitle: 'Besondere Hinweise',
		clueNote: (min, max) => `Vollständige Zuordnung unten, aus der eingebauten Tabelle des Community-Tools. Preisspanne ${min} – ${max}.`,
		cols: {
			mineral: 'Mineral', category: 'Kategorie', level: 'Stufe', license: 'Lizenz',
			basePrice: 'Grundpreis', ordinary: 'Gewöhnlich', fine: 'Fein', superb: 'Hervorragend', cooldown: 'Abklingzeit',
		},
		meta: { license: 'Lizenz', price: 'Preis', cooldown: 'Abklingzeit', weight: 'Gewicht', repeatable: 'Wiederholbar' },
		badge: { once: 'Einmalig', guaranteed: 'Garantiert', normal: 'Nicht garantiert' },
		yes: 'Ja', no: 'Nein',
		days: (n) => `${n} T`,
		rulesTitle: 'Bestellregeln',
		rules: [
			{ t: 'Grundpreis steigt', b: 'Der Grundpreis beginnt bei 600 und steigt je Lizenz bis 25.000.', note: '600 / 1200 / 2200 / 3800 / 6000 / 9000 / 13000 / 18000 / 25000' },
			{ t: 'Qualitätspreis', b: 'Gewöhnlich +20 %, Fein +50 %, Hervorragend +100 %.', note: 'Stufen unter der Schwelle werden als „—“ angezeigt.' },
			{ t: 'Abklingzeit', b: 'Regulärer Katalog: 3/3/3/4/4/4/5/5/5 Tage je Lizenz.', note: 'Besondere Hinweise haben eigene Zeiten, meist 4–9 Tage.' },
			{ t: 'Garantie und Wiederholung', b: '„Garantiert“ heißt, der Hinweis erscheint zuverlässig — nicht, dass Sie die gewünschte Qualität bekommen.', note: 'Einmalige Einträge erscheinen nach der Entnahme nie wieder.' },
		],
		catalogTitle: (n) => `Regulärer Katalog (${n})`,
		catalogNote: 'Nach Lizenz gruppiert. Die drei Qualitätspreise sind Gewöhnlich / Fein / Hervorragend; „—“ bedeutet nicht verfügbar.',
		note: 'Die Zuordnung von Hinweis zu Antwort ist im Programm fest verdrahtet und daher verlässlich; was tatsächlich erscheint, folgt dem Spiel.',
	},
	fr: {
		title: 'Chasseur de minéraux',
		lede: (n, total) => `Le chasseur donne des énigmes, pas des noms. ${n} indices spéciaux et ${total} entrées de catalogue. L’énigme décrit les propriétés, pas l’apparence.`,
		clueTitle: 'Indices spéciaux',
		clueNote: (min, max) => `Correspondance complète ci-dessous, issue de la table intégrée à l’outil communautaire. Prix de ${min} à ${max}.`,
		cols: {
			mineral: 'Minéral', category: 'Catégorie', level: 'Niveau', license: 'Licence',
			basePrice: 'Prix de base', ordinary: 'Ordinaire', fine: 'Fin', superb: 'Superbe', cooldown: 'Recharge',
		},
		meta: { license: 'Licence', price: 'Prix', cooldown: 'Recharge', weight: 'Poids', repeatable: 'Répétable' },
		badge: { once: 'Unique', guaranteed: 'Garanti', normal: 'Non garanti' },
		yes: 'Oui', no: 'Non',
		days: (n) => `${n} j`,
		rulesTitle: 'Règles de commande',
		rules: [
			{ t: 'Prix de base progressif', b: 'Le prix de base part de 600 et monte jusqu’à 25 000 selon la licence.', note: '600 / 1200 / 2200 / 3800 / 6000 / 9000 / 13000 / 18000 / 25000' },
			{ t: 'Prix de qualité', b: 'Ordinaire +20 %, Fin +50 %, Superbe +100 %.', note: 'Les paliers non atteints sont affichés « — ».' },
			{ t: 'Recharge', b: 'Catalogue régulier : 3/3/3/4/4/4/5/5/5 jours selon la licence.', note: 'Les indices spéciaux ont leur propre délai, souvent 4 à 9 jours.' },
			{ t: 'Garantie et répétition', b: '« Garanti » signifie que l’indice apparaît de façon fiable, pas que vous obtiendrez la qualité voulue.', note: 'Les entrées uniques ne réapparaissent jamais après obtention.' },
		],
		catalogTitle: (n) => `Catalogue régulier (${n})`,
		catalogNote: 'Groupé par licence. Les trois prix de qualité sont Ordinaire / Fin / Superbe ; « — » indique un palier indisponible.',
		note: 'La correspondance indice-answer est codée en dur dans le programme, donc fiable ; l’apparition réelle suit le jeu.',
	},
	es: {
		title: 'Cazador de minerales',
		lede: (n, total) => `El cazador da acertijos, no nombres. ${n} pistas especiales más ${total} entradas de catálogo. El acertijo describe propiedades, no la apariencia.`,
		clueTitle: 'Pistas especiales',
		clueNote: (min, max) => `Correspondencia completa abajo, de la tabla integrada en la herramienta comunitaria. Precios de ${min} a ${max}.`,
		cols: {
			mineral: 'Mineral', category: 'Categoría', level: 'Nivel', license: 'Licencia',
			basePrice: 'Precio base', ordinary: 'Normal', fine: 'Fino', superb: 'Soberbio', cooldown: 'Recarga',
		},
		meta: { license: 'Licencia', price: 'Precio', cooldown: 'Recarga', weight: 'Peso', repeatable: 'Repetible' },
		badge: { once: 'Única', guaranteed: 'Garantizada', normal: 'No garantizada' },
		yes: 'Sí', no: 'No',
		days: (n) => `${n} d`,
		rulesTitle: 'Reglas de pedido',
		rules: [
			{ t: 'Precio base progresivo', b: 'El precio base parte de 600 y sube hasta 25 000 según la licencia.', note: '600 / 1200 / 2200 / 3800 / 6000 / 9000 / 13000 / 18000 / 25000' },
			{ t: 'Precio por calidad', b: 'Normal +20 %, Fino +50 %, Soberbio +100 %.', note: 'Los niveles no alcanzados se muestran como «—».' },
			{ t: 'Recarga', b: 'Catálogo regular: 3/3/3/4/4/4/5/5/5 días según la licencia.', note: 'Las pistas especiales tienen su propio tiempo, normalmente 4–9 días.' },
			{ t: 'Garantía y repetición', b: '«Garantizada» significa que la pista aparece con fiabilidad, no que obtendrás la calidad deseada.', note: 'Las entradas únicas no vuelven a aparecer tras obtenerlas.' },
		],
		catalogTitle: (n) => `Catálogo regular (${n})`,
		catalogNote: 'Agrupado por licencia. Los tres precios de calidad son Normal / Fino / Soberbio; «—» indica nivel no disponible.',
		note: 'La correspondencia pista-respuesta está fijada en el programa, por lo que es fiable; lo que aparece en cada partida depende del juego.',
	},
	ru: {
		title: 'Охотник за минералами',
		lede: (n, total) => `Охотник даёт загадки, а не названия. Особых подсказок: ${n}, обычных записей каталога: ${total}. Загадка описывает свойства, а не внешний вид.`,
		clueTitle: 'Особые подсказки',
		clueNote: (min, max) => `Полное соответствие ниже, из встроенной таблицы инструмента сообщества. Диапазон цен ${min} – ${max}.`,
		cols: {
			mineral: 'Минерал', category: 'Категория', level: 'Уровень', license: 'Лицензия',
			basePrice: 'Базовая цена', ordinary: 'Обычное', fine: 'Хорошее', superb: 'Превосходное', cooldown: 'Перезарядка',
		},
		meta: { license: 'Лицензия', price: 'Цена', cooldown: 'Перезарядка', weight: 'Вес', repeatable: 'Повторяемо' },
		badge: { once: 'Однократно', guaranteed: 'Гарантировано', normal: 'Не гарантировано' },
		yes: 'Да', no: 'Нет',
		days: (n) => `${n} дн.`,
		rulesTitle: 'Правила заказа',
		rules: [
			{ t: 'Рост базовой цены', b: 'Базовая цена начинается с 600 и растёт с каждой лицензией до 25 000.', note: '600 / 1200 / 2200 / 3800 / 6000 / 9000 / 13000 / 18000 / 25000' },
			{ t: 'Цена за качество', b: 'Обычное +20 %, Хорошее +50 %, Превосходное +100 %.', note: 'Недостигнутые ступени показываются как «—».' },
			{ t: 'Перезарядка', b: 'Обычный каталог: 3/3/3/4/4/4/5/5/5 дней по лицензиям.', note: 'У особых подсказок своя перезарядка, обычно 4–9 дней.' },
			{ t: 'Гарантия и повторы', b: '«Гарантировано» значит, что подсказка стабильно появляется, а не что вы получите нужное качество.', note: 'Однократные записи после получения больше не появляются.' },
		],
		catalogTitle: (n) => `Обычный каталог (${n})`,
		catalogNote: 'Сгруппировано по лицензиям. Три цены качества: Обычное / Хорошее / Превосходное; «—» означает недоступную ступень.',
		note: 'Соответствие подсказки и ответа жёстко задано в программе, поэтому надёжно; фактическое появление зависит от игры.',
	},
	'pt-BR': {
		title: 'Caçador de minerais',
		lede: (n, total) => `O caçador dá enigmas, não nomes. ${n} pistas especiais mais ${total} entradas de catálogo. O enigma descreve propriedades, não a aparência.`,
		clueTitle: 'Pistas especiais',
		clueNote: (min, max) => `Correspondência completa abaixo, da tabela embutida na ferramenta da comunidade. Preços de ${min} a ${max}.`,
		cols: {
			mineral: 'Mineral', category: 'Categoria', level: 'Nível', license: 'Licença',
			basePrice: 'Preço base', ordinary: 'Comum', fine: 'Fino', superb: 'Superbo', cooldown: 'Recarga',
		},
		meta: { license: 'Licença', price: 'Preço', cooldown: 'Recarga', weight: 'Peso', repeatable: 'Repetível' },
		badge: { once: 'Única', guaranteed: 'Garantida', normal: 'Não garantida' },
		yes: 'Sim', no: 'Não',
		days: (n) => `${n} d`,
		rulesTitle: 'Regras de pedido',
		rules: [
			{ t: 'Preço base progressivo', b: 'O preço base começa em 600 e sobe até 25.000 conforme a licença.', note: '600 / 1200 / 2200 / 3800 / 6000 / 9000 / 13000 / 18000 / 25000' },
			{ t: 'Preço por qualidade', b: 'Comum +20%, Fino +50%, Superbo +100%.', note: 'Níveis não alcançados aparecem como “—”.' },
			{ t: 'Recarga', b: 'Catálogo regular: 3/3/3/4/4/4/5/5/5 dias conforme a licença.', note: 'Pistas especiais têm recarga própria, geralmente 4–9 dias.' },
			{ t: 'Garantia e repetição', b: '“Garantida” significa que a pista aparece de forma confiável, não que você obterá a qualidade desejada.', note: 'Entradas únicas não reaparecem após obtidas.' },
		],
		catalogTitle: (n) => `Catálogo regular (${n})`,
		catalogNote: 'Agrupado por licença. Os três preços de qualidade são Comum / Fino / Superbo; “—” indica nível indisponível.',
		note: 'A correspondência pista-resposta é fixa no programa, portanto confiável; o que aparece em cada partida segue o jogo.',
	},
};
