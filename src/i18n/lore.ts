/**
 * 「设定整理」页的文案。
 * 这一页专门用来补充游戏内容（世界观、设定、名词解释等），内容陆续补。
 * 难度说明部分的名词全部取游戏本地化的官方译名（scripts/lookup-zh.py 查的）。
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

export const LORE_TITLES: Record<LocaleKey, string> = {
	'zh-CN': '设定整理',
	en: 'Lore notes',
	'zh-Hant': '設定整理',
	ja: '設定整理',
	ko: '설정 정리',
	de: 'Weltnotizen',
	fr: 'Notes de lore',
	es: 'Notas de trasfondo',
	ru: 'Заметки о мире',
	'pt-BR': 'Notas de ambientação',
};

/** 难度说明：小标题（中文按用户给的说法「难度选择」，其余语言取 locres 的「选择难度」译名） */
export const DIFFICULTY_TITLE: Record<LocaleKey, string> = {
	'zh-CN': '难度选择',
	en: 'Select Difficulty',
	'zh-Hant': '選擇難度',
	ja: '難易度を選ぶ',
	ko: '난이도 선택',
	de: 'Schwierigkeit wählen',
	fr: 'Choisir la difficulté',
	es: 'Elegir dificultad',
	ru: 'Выберите сложность',
	'pt-BR': 'Selecionar Dificuldade',
};

/** 难度说明：顶部那句（游戏原文） */
export const DIFFICULTY_INTRO: Record<LocaleKey, string> = {
	'zh-CN': '难度不影响成就。进入游戏后，仍可在「设置 · 游戏性」中调整或锁定。',
	en: 'Difficulty does not affect achievements. You can still adjust or lock it under “Settings · Gameplay” after starting the game.',
	'zh-Hant': '難度不影響成就。進入遊戲後，仍可在「設定 · 遊戲性」中調整或鎖定。',
	ja: '難易度は実績に影響しません。ゲーム開始後も「設定 → ゲームプレイ」で変更や固定ができます。',
	ko: '난이도는 도전 과제에 영향을 주지 않습니다. 게임을 시작한 뒤에도 ‘설정 · 게임플레이’에서 조절하거나 고정할 수 있습니다.',
	de: 'Die Schwierigkeit beeinflusst keine Erfolge. Du kannst sie auch nach Spielbeginn unter „Einstellungen · Spiel“ ändern oder sperren.',
	fr: 'La difficulté n’affecte pas les succès. Vous pourrez encore la modifier ou la verrouiller en jeu dans « Paramètres · Jouabilité ».',
	es: 'La dificultad no afecta a los logros. Dentro del juego podrás cambiarla o bloquearla en «Configuración · Jugabilidad».',
	ru: 'Сложность не влияет на достижения. После начала игры её можно изменить или зафиксировать в разделе «Настройки · Игровой процесс».',
	'pt-BR': 'A dificuldade não afeta as conquistas. Você ainda pode ajustá-la ou bloqueá-la em "Configurações · Jogabilidade" depois de começar.',
};

/** 三档难度的名字（AURUM / ARGENTU / PLUMBUM 是牌面代号，正式名按语言取） */
export const DIFFICULTY_NAMES: Record<LocaleKey, Record<string, string>> = {
	'zh-CN': { aurum: '宽裕', argentum: '标准', plumbum: '拮据' },
	en: { aurum: 'Relaxed', argentum: 'Standard', plumbum: 'Tight' },
	'zh-Hant': { aurum: '寬裕', argentum: '標準', plumbum: '拮据' },
	ja: { aurum: 'ゆとり', argentum: '標準', plumbum: '資金難' },
	ko: { aurum: '여유로움', argentum: '표준', plumbum: '빠듯함' },
	de: { aurum: 'Großzügig', argentum: 'Standard', plumbum: 'Knapp bei Kasse' },
	fr: { aurum: 'Budget confortable', argentum: 'Standard', plumbum: 'Budget serré' },
	es: { aurum: 'Holgado', argentum: 'Estándar', plumbum: 'Presupuesto ajustado' },
	ru: { aurum: 'Достаточно', argentum: 'Стандартная', plumbum: 'В обрез' },
	'pt-BR': { aurum: 'Folgado', argentum: 'Padrão', plumbum: 'Apertado' },
};

/** 四项数值的列名 */
export const DIFFICULTY_LABELS: Record<
	LocaleKey,
	{ funds: string; oreCost: string; itemCost: string; dues: string }
> = {
	'zh-CN': { funds: '初始资金', oreCost: '原矿购买花费', itemCost: '物品购买花费', dues: '协会会费' },
	en: { funds: 'Starting Funds', oreCost: 'Raw Ore Purchase Cost', itemCost: 'Item Purchase Cost', dues: 'Guild Dues' },
	'zh-Hant': { funds: '初始資金', oreCost: '原礦購買花費', itemCost: '物品購買花費', dues: '協會會費' },
	ja: { funds: '初期資金', oreCost: '原石の購入費', itemCost: 'アイテムの購入費', dues: '協会の会費' },
	ko: { funds: '시작 자금', oreCost: '원광 구매 비용', itemCost: '아이템 구매 비용', dues: '협회 회비' },
	de: { funds: 'Startkapital', oreCost: 'Ausgaben für Roherz', itemCost: 'Ausgaben für Gegenstände', dues: 'Verbandsbeiträge' },
	fr: { funds: 'Capital de départ', oreCost: 'Dépenses d’achat de minerai brut', itemCost: 'Dépenses d’achat d’objets', dues: 'Cotisation à l’Association' },
	es: { funds: 'Fondos iniciales', oreCost: 'Coste de compra de mineral en bruto', itemCost: 'Gastos de compra de objetos', dues: 'Cuota de la Asociación' },
	ru: { funds: 'Начальный капитал', oreCost: 'Расходы на покупку необработанной руды', itemCost: 'Расходы на покупку предметов', dues: 'Взносы Ассоциации' },
	'pt-BR': { funds: 'Dinheiro Inicial', oreCost: 'Custo de Compra de Minério Bruto', itemCost: 'Custo de Compra de Itens', dues: 'Contribuição da Associação' },
};

/** 页面底部的小字：本站所有价格按标准难度记录 */
export const DIFFICULTY_FOOTNOTE: Record<LocaleKey, string> = {
	'zh-CN': '本 wiki 使用的是标准难度下的金额。',
	en: 'All prices on this wiki are for the Standard difficulty.',
	'zh-Hant': '本 wiki 使用的是標準難度下的金額。',
	ja: 'この wiki の金額はすべて標準難易度のものです。',
	ko: '이 위키의 금액은 모두 표준 난이도 기준입니다.',
	de: 'Alle Preise in diesem Wiki gelten für die Schwierigkeitsstufe Standard.',
	fr: 'Tous les prix de ce wiki correspondent à la difficulté Standard.',
	es: 'Todos los precios de esta wiki corresponden a la dificultad Estándar.',
	ru: 'Все цены в этой вики указаны для стандартной сложности.',
	'pt-BR': 'Todos os preços desta wiki são da dificuldade Padrão.',
};

/** 内容还没整理，先占个位 */
export const LORE_PENDING: Record<LocaleKey, string> = {
	'zh-CN': '内容整理中。',
	en: 'Content coming soon.',
	'zh-Hant': '內容整理中。',
	ja: '内容は準備中です。',
	ko: '내용 준비 중입니다.',
	de: 'Inhalt in Vorbereitung.',
	fr: 'Contenu en préparation.',
	es: 'Contenido en preparación.',
	ru: 'Содержание готовится.',
	'pt-BR': 'Conteúdo em preparação.',
};
