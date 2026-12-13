/**
 * 遗物页的多语言文案。
 * 术语（遗物名、描述、作用属性）来自 relics-i18n.json（游戏本地化）；
 * 这里只放 wiki 自己的界面文案。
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

export interface RelicsUI {
	title: string;
	lede: (n: number) => string;
	noAttr: string;
	/** 数据里 effect 字段为「特殊/无属性」时的显示写法（可选，缺省用中文原样） */
	specialNoAttr?: string;
	cols: { bonus: string; name: string; en: string; desc: string };
	sectionTitle: string;
	ruleTitle: string;
	rule1: { t: string; b: string; note: string };
	rule2: { t: string; b: string; note: string };
	rule3: { t: string; b: string };
	note: string;
	empty: string;
}

export const relicsUI: Record<LocaleKey, RelicsUI> = {
	'zh-CN': {
		title: '遗物',
		lede: (n) => `遗物是常驻加成，一次获取长期生效。${n} 件已收录，按作用属性分组——同一个属性可能叠好几件。`,
		noAttr: '无属性',
		cols: { bonus: '加成', name: '遗物', en: '英文名', desc: '描述' },
		sectionTitle: '按作用属性',
		ruleTitle: '说明',
		rule1: {
			t: '倍率型与加数型',
			b: '「矿石售价 +15%」这类是乘算，「工具耐久节约概率 +35%」这类是加算。',
			note: '同一属性的遗物在游戏内是否连乘，尚未验证。',
		},
		rule2: {
			t: '与刻面判断的关系',
			b: '只有单边生效的价格加成才改变「该不该切」的结论。',
			note: '全局售价在原矿和切后两边都生效，会互相抵消，不影响决策。',
		},
		rule3: {
			t: '获取',
			b: '来源分商人、拍卖行、委托、事件四类。拍卖行细分为内场 / 外场 / 拍卖会 / 特邀场。',
		},
		note: '数据来自社区查询工具内置遗物表。加成属性与数值取自程序字段。',
		empty: '该属性暂无遗物。',
	},
	en: {
		title: 'Relics',
		lede: (n) => `Relics give permanent bonuses once acquired. ${n} entries, grouped by the attribute they affect — several relics can stack on the same attribute.`,
		noAttr: 'No attribute',
		specialNoAttr: 'Special / no attribute',
		cols: { bonus: 'Bonus', name: 'Relic', en: 'English', desc: 'Description' },
		sectionTitle: 'By affected attribute',
		ruleTitle: 'Notes',
		rule1: {
			t: 'Multiplier vs flat',
			b: '“Ore sell price +15%” is multiplicative; “durability save chance +35%” is additive.',
			note: 'Whether relics affecting the same attribute multiply in-game is unverified.',
		},
		rule2: {
			t: 'Relation to faceting decisions',
			b: 'Only a one-sided price bonus changes whether cutting is worth it.',
			note: 'A global price bonus applies to both raw ore and cut gems, so it cancels out.',
		},
		rule3: {
			t: 'Acquisition',
			b: 'Sources are merchants, auction houses, commissions and events. Auctions split into inner field / outer field / auction / invite-only.',
		},
		note: 'Data comes from the community lookup tool’s built-in relic table; attributes and values are taken from program fields.',
		empty: 'No relics for this attribute.',
	},
	'zh-Hant': {
		title: '遺物',
		lede: (n) => `遺物是常駐加成，取得後長期生效。已收錄 ${n} 件，依作用屬性分組——同一屬性可能疊加數件。`,
		noAttr: '無屬性',
		specialNoAttr: '特殊／無屬性',
		cols: { bonus: '加成', name: '遺物', en: '英文名', desc: '描述' },
		sectionTitle: '依作用屬性',
		ruleTitle: '說明',
		rule1: {
			t: '倍率型與加數型',
			b: '「礦石售價 +15%」這類是乘算，「工具耐久節約機率 +35%」這類是加算。',
			note: '同一屬性的遺物在遊戲內是否連乘，尚未驗證。',
		},
		rule2: {
			t: '與刻面判斷的關係',
			b: '只有單邊生效的價格加成才改變「該不該切」的結論。',
			note: '全域售價在原礦與切後兩邊都生效，會互相抵消，不影響決策。',
		},
		rule3: {
			t: '取得',
			b: '來源分商人、拍賣行、委託、事件四類。拍賣行細分為內場 / 外場 / 拍賣會 / 特邀場。',
		},
		note: '資料來自社群查詢工具的內建遺物表。加成屬性與數值取自程式欄位。',
		empty: '此屬性暫無遺物。',
	},
	ja: {
		title: '遺物',
		lede: (n) => `遺物は常時発動のボーナスで、一度入手すれば継続します。${n} 件を収録し、効果のある属性ごとに分類しています。同じ属性に複数重なることもあります。`,
		noAttr: '属性なし',
		specialNoAttr: '特殊／属性なし',
		cols: { bonus: 'ボーナス', name: '遺物', en: '英語名', desc: '説明' },
		sectionTitle: '属性別',
		ruleTitle: '補足',
		rule1: {
			t: '倍率型と加算型',
			b: '「鉱石の売値 +15%」は乗算、「道具耐久節約率 +35%」は加算です。',
			note: '同じ属性の遺物がゲーム内で乗算されるかは未検証です。',
		},
		rule2: {
			t: 'ファセット判断との関係',
			b: '「切るべきか」の結論が変わるのは、片側だけに効く価格ボーナスの場合だけです。',
			note: '全体価格ボーナスは原石とカット後の両方に効くため相殺されます。',
		},
		rule3: {
			t: '入手',
			b: '入手先は商人、オークション、依頼、イベントの四種類。オークションは内場 / 外場 / オークション / 招待場に分かれます。',
		},
		note: 'データはコミュニティ製検索ツール内蔵の遺物表に基づきます。属性と数値はプログラムのフィールドから取得しています。',
		empty: 'この属性の遺物はありません。',
	},
	ko: {
		title: '유물',
		lede: (n) => `유물은 상시 적용되는 보너스로, 한 번 얻으면 계속 유지됩니다. ${n}개를 수록했으며 적용 능력치별로 묶었습니다. 같은 능력치에 여러 개가 겹칠 수 있습니다.`,
		noAttr: '능력치 없음',
		specialNoAttr: '특수／속성 없음',
		cols: { bonus: '보너스', name: '유물', en: '영문명', desc: '설명' },
		sectionTitle: '능력치별',
		ruleTitle: '참고',
		rule1: {
			t: '배율형과 가산형',
			b: '「광석 판매가 +15%」는 곱연산이고, 「도구 내구 절약 확률 +35%」는 합연산입니다.',
			note: '같은 능력치의 유물이 게임 내에서 곱해지는지는 검증되지 않았습니다.',
		},
		rule2: {
			t: '면 가공 판단과의 관계',
			b: '「잘라야 할지」의 결론이 바뀌는 것은 한쪽에만 적용되는 가격 보너스뿐입니다.',
			note: '전체 판매가 보너스는 원석과 가공품 양쪽에 적용되어 서로 상쇄됩니다.',
		},
		rule3: {
			t: '획득',
			b: '획득처는 상인, 경매장, 의뢰, 이벤트 네 가지입니다. 경매장은 내장 / 외장 / 경매회 / 초대장으로 나뉩니다.',
		},
		note: '데이터는 커뮤니티 조회 도구에 내장된 유물표를 따릅니다. 능력치와 수치는 프로그램 필드에서 가져왔습니다.',
		empty: '이 능력치의 유물은 없습니다.',
	},
	de: {
		title: 'Relikte',
		lede: (n) => `Relikte geben dauerhafte Boni, sobald sie einmal erworben sind. ${n} Einträge, gruppiert nach dem betroffenen Attribut — mehrere Relikte können sich auf demselben Attribut stapeln.`,
		noAttr: 'Kein Attribut',
		specialNoAttr: 'Besonders / kein Attribut',
		cols: { bonus: 'Bonus', name: 'Relikt', en: 'Englisch', desc: 'Beschreibung' },
		sectionTitle: 'Nach Attribut',
		ruleTitle: 'Hinweise',
		rule1: {
			t: 'Multiplikativ oder additiv',
			b: '„Erzverkaufspreis +15 %“ wirkt multiplikativ, „Chance auf Haltbarkeitsersparnis +35 %“ additiv.',
			note: 'Ob Relikte mit gleichem Attribut im Spiel multipliziert werden, ist ungeprüft.',
		},
		rule2: {
			t: 'Bezug zur Schliffentscheidung',
			b: 'Nur ein einseitiger Preisbonus ändert die Entscheidung, ob Schleifen lohnt.',
			note: 'Ein globaler Preisbonus gilt für Rohstein und geschliffenen Stein zugleich und hebt sich auf.',
		},
		rule3: {
			t: 'Erwerb',
			b: 'Bezugsquellen sind Händler, Auktionshäuser, Aufträge und Ereignisse. Auktionen teilen sich in Innenfeld / Außenfeld / Auktion / exklusive Einladung.',
		},
		note: 'Die Daten stammen aus der eingebauten Relikttabelle des Community-Tools; Attribute und Werte kommen aus Programmfeldern.',
		empty: 'Keine Relikte für dieses Attribut.',
	},
	fr: {
		title: 'Reliques',
		lede: (n) => `Les reliques offrent des bonus permanents une fois obtenues. ${n} entrées, regroupées par attribut affecté — plusieurs reliques peuvent se cumuler sur le même attribut.`,
		noAttr: 'Sans attribut',
		specialNoAttr: 'Spécial / sans attribut',
		cols: { bonus: 'Bonus', name: 'Relique', en: 'Anglais', desc: 'Description' },
		sectionTitle: 'Par attribut',
		ruleTitle: 'Remarques',
		rule1: {
			t: 'Multiplicatif ou additif',
			b: '« Prix de vente du minerai +15 % » est multiplicatif ; « chance d’économiser la durabilité +35 % » est additif.',
			note: 'Le cumul multiplicatif des reliques de même attribut n’a pas été vérifié en jeu.',
		},
		rule2: {
			t: 'Lien avec la décision de taille',
			b: 'Seul un bonus de prix s’appliquant d’un seul côté change la décision de tailler ou non.',
			note: 'Un bonus global s’applique au minerai brut et à la gemme taillée, donc s’annule.',
		},
		rule3: {
			t: 'Obtention',
			b: 'Sources : marchands, maisons de vente, commandes et événements. Les ventes se divisent en champ intérieur / extérieur / vente / invitation.',
		},
		note: 'Données issues de la table de reliques intégrée à l’outil communautaire ; attributs et valeurs proviennent des champs du programme.',
		empty: 'Aucune relique pour cet attribut.',
	},
	es: {
		title: 'Reliquias',
		lede: (n) => `Las reliquias dan bonificaciones permanentes una vez obtenidas. ${n} entradas, agrupadas por el atributo que afectan; varias reliquias pueden acumularse en el mismo atributo.`,
		noAttr: 'Sin atributo',
		specialNoAttr: 'Especial / sin atributo',
		cols: { bonus: 'Bonificación', name: 'Reliquia', en: 'Inglés', desc: 'Descripción' },
		sectionTitle: 'Por atributo',
		ruleTitle: 'Notas',
		rule1: {
			t: 'Multiplicativo o aditivo',
			b: '«Precio de venta del mineral +15 %» es multiplicativo; «probabilidad de ahorro de durabilidad +35 %» es aditivo.',
			note: 'No se ha verificado si las reliquias del mismo atributo se multiplican en el juego.',
		},
		rule2: {
			t: 'Relación con la decisión de facetar',
			b: 'Solo una bonificación de precio de un solo lado cambia la decisión de tallar o no.',
			note: 'Una bonificación global se aplica al mineral bruto y a la gema tallada, por lo que se anula.',
		},
		rule3: {
			t: 'Obtención',
			b: 'Las fuentes son mercaderes, casas de subastas, encargos y eventos. Las subastas se dividen en campo interior / exterior / subasta / invitación.',
		},
		note: 'Datos de la tabla de reliquias integrada en la herramienta comunitaria; atributos y valores tomados de los campos del programa.',
		empty: 'No hay reliquias para este atributo.',
	},
	ru: {
		title: 'Реликвии',
		lede: (n) => `Реликвии дают постоянные бонусы после получения. Записей: ${n}, сгруппированы по затрагиваемому параметру — несколько реликвий могут складываться на одном параметре.`,
		noAttr: 'Без параметра',
		specialNoAttr: 'Особое / без параметра',
		cols: { bonus: 'Бонус', name: 'Реликвия', en: 'Англ.', desc: 'Описание' },
		sectionTitle: 'По параметру',
		ruleTitle: 'Примечания',
		rule1: {
			t: 'Множитель или прибавка',
			b: '«Цена продажи руды +15 %» — множитель, «шанс сэкономить прочность +35 %» — прибавка.',
			note: 'Перемножаются ли в игре реликвии с одинаковым параметром, не проверено.',
		},
		rule2: {
			t: 'Связь с решением об огранке',
			b: 'Решение «гранить или нет» меняет только бонус к цене, действующий на одну сторону.',
			note: 'Глобальный бонус к цене действует и на руду, и на огранённый камень, поэтому взаимно уничтожается.',
		},
		rule3: {
			t: 'Получение',
			b: 'Источники: торговцы, аукционы, заказы и события. Аукционы делятся на внутреннее поле / внешнее поле / аукцион / по приглашению.',
		},
		note: 'Данные из встроенной таблицы реликвий инструмента сообщества; параметры и значения взяты из полей программы.',
		empty: 'Для этого параметра реликвий нет.',
	},
	'pt-BR': {
		title: 'Relíquias',
		lede: (n) => `Relíquias dão bônus permanentes após obtidas. ${n} entradas, agrupadas pelo atributo afetado — várias relíquias podem se acumular no mesmo atributo.`,
		noAttr: 'Sem atributo',
		specialNoAttr: 'Especial / sem atributo',
		cols: { bonus: 'Bônus', name: 'Relíquia', en: 'Inglês', desc: 'Descrição' },
		sectionTitle: 'Por atributo',
		ruleTitle: 'Observações',
		rule1: {
			t: 'Multiplicativo ou aditivo',
			b: '“Preço de venda do minério +15%” é multiplicativo; “chance de economizar durabilidade +35%” é aditivo.',
			note: 'Não foi verificado se relíquias do mesmo atributo se multiplicam no jogo.',
		},
		rule2: {
			t: 'Relação com a decisão de lapidar',
			b: 'Apenas um bônus de preço de um só lado muda a decisão de lapidar ou não.',
			note: 'Um bônus global aplica-se ao minério bruto e à gema lapidada, portanto se anula.',
		},
		rule3: {
			t: 'Obtenção',
			b: 'As fontes são comerciantes, casas de leilão, encomendas e eventos. Os leilões dividem-se em campo interno / externo / leilão / convite.',
		},
		note: 'Dados da tabela de relíquias embutida na ferramenta da comunidade; atributos e valores vêm dos campos do programa.',
		empty: 'Nenhuma relíquia para este atributo.',
	},
};
