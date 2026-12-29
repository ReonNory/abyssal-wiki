// 1.0.7 · 第四卷《第四城之后与大会筹备》游戏本地化键（仅收录绿区实装事件、器具经办人四器物与后门送帖人收帖，止步于请帖号码）。
export const vol4Passages = {
  // 一、深渊雾笛
  loanSharkLabel: '/A9A3C50548477369E9A5FBA1397525AB', // 卖书的放贷人
  foghornLoanShark: [
    '/CE97037940FC5C4F7DC54AAFFDA1F7CF', // 你知道今天的雾笛声是怎么回事吗？ [choice 0]
    '/AD9056D14C17DA869CAE59BE5A0F986D', // 嗯……关于这个，有诸多传闻。
    '/DDFB264F44272F9E552EE1AF9B449D6C', // 浪漫主义者会说，这是深渊对逐渐远离它的城市的呼唤。
    '/F107883B415C76B42DAAF48716953A1F', // 大图书馆则认为这只是某种奇特的地层活动现象。
  ],

  // 二、辐射的闪光
  boltglassTitle: '/C6DEA73B49A8354E24E11BB9F2DC36F8', // 特别的水晶矿石
  boltglassDesc: ['/5DCE6E7C4CDD569D3208D89890D85CF2'], // 据说有一批特别的水晶矿石在市场上出现。
  masonLabel: '/EA912D9D426C1D7F51BFEA875081383D', // 梅森，工具商
  radiationMason: [
    '/FD150F9A435A4C890361C8965F95099D', // 昨天晚上，总有点闪光在眼前晃悠……
    '/FB40D189490D9A910DEB3FA532ADB1E0', // 我和我家人都没睡好，还有点头疼，真不知道是怎么回事。
  ],
  radiationLoanShark: [
    '/610BEBAD4C048ED8B52758B8AC0E87E8', // 听说市面上出现了一批特殊的水晶矿石……
  ],

  // 三、工作台黑影（0 文本纯演出，仅使用 UI 客观说明）

  // 四、大量飞蛾
  cityStation: '广播电台/City', // 法顿霍姆广播电台
  mothBroadcastTitle: '/7F69BCE04C8D74550E2D3FB49DEF4A41', // 月蛾迁飞通报
  mothBroadcastBody: ['/E585AEF048BE7D293044438AE7CC00AE'],
  balconyDoorLabel: 'QuickMoveMap/BalconyDoor', // 二楼 · 阳台门口
  mothDoorLock: ['D1CBEF9B6A2375CA218CF7DCE82326F3/BE249565422E3DC1382B23896188EA65'], // 显然不该打开这扇门。
  mothMason: [
    '/7E36576142C525978F0E8C9186B310AD', // 来的路上全是飞蛾，比我巴掌还大，扑了我一脸粉。
    '/AD89E6E143E27D7C8F4E7DBE48AB3E4F', // 广播说没毒，别揉眼睛就行。可街上都没几个人了。
  ],
  assessorLabel: '/408AE029460E4112507723BCE9BF8449', // 珠宝协会外勤员
  mothAssessor: ['/4E15D70F474DE3DEAD69D685AC0D7BA1'], // 这种天也得出外勤。外套上全是鳞粉，拍都拍不掉。

  // 五、矿仓封存简讯（实查使用 广播电台/Miner「矿工之声」，不含红区未挂入口收藏家对白）
  minerStation: '广播电台/Miner', // 矿工之声
  warehouseTitle: '/01FE52982E4BF2D78A641EBC58E488DB', // 矿仓封存简讯
  warehouseBody: ['/01FE52982E4BF2D78A641EBC94F2E844'],

  // 六、器具经办人 · 四件器物
  assemblyBuyerLabel: 'GCMCDisplay/AssemblyBuyer', // 器具经办人
  piece1Dialogue: [
    '/6AEFF10547D7E05ECADA8C9F8975E95D', // 愿你一体安宁。
    '/192701244C19067D71C28893504083BC', // 我听说朱红馆已开始营业，便来看看，真是太好了。
    '/8BE88CCF480FD65E593FF396089789FB', // 我正替我们教会，张罗大会要用的器具。
    '/B8DFA45C44A38A4C72E4D2AFCEBFBAAC', // 我负责大会上所用首饰的采购。
    '/F6216E694124EDAC9A4003B8FB303CCE', // 我希望能由朱红馆的店主来为我们打造。这是第一份订单，请过目。
    '/B095ADF12FE51BDC588EE703DB8734D4', // 谢谢你，店主。你帮了我一个大忙。
  ],
  piece1Order: ['/7A9C5E354BD8466CB406CB91909D6843'],
  piece2Dialogue: [
    '/49F28D8DF3E736DD588EE703DB8734D4', // 上次委托您做的戒指，我们已经收到了，不愧是朱红馆的做工。
    '/2F2898C1631DFC4E588EE703DB8734D4', // 今天还想请您再做一枚。
    '/34D0A94C074C0325588EE703DB8734D4', // 这枚是为同一位大人准备的，等到大会那天，我将一并献去。
    '/F5A7B8917C5169A3588EE703DB8734D4', // 这次的订单，请您过目。
    '/B05F61AEF26B21B4588EE703DB8734D4', // 有劳您了，愿你一体安宁。
  ],
  piece2Order: ['/6FE32653823A068F113F6B3627D047F8'],
  piece3Dialogue: [
    '/AC7F1453897DFFC5588EE703DB8734D4', // 愿你一体安宁。
    '/FF2E92EEA9B5EA76588EE703DB8734D4', // 今日我是为第三桩物件来的——一条项链。
    '/63F95A0B2019B821588EE703DB8734D4', // 委托详情请您过目。
    '/D63CF809F852C42F588EE703DB8734D4', // 不胜感激，只有朱红馆的手艺才配得上祂。
    '/7CDDA45C2A591957588EE703DB8734D4', // 万父之母，万母之父，比法顿霍姆更悠久的王……
  ],
  piece3Order: ['/8E78DD9EF463F059113F6B3627D047F8'],
  piece4Dialogue: [
    '/E816ABF3338F1782588EE703DB8734D4', // 愿你一体安宁。
    '/8009B8314386FE204415229A8B5E6FBD', // 威廉明娜女士托我向您问好。
    '/CDC5C9BB8E67684A588EE703DB8734D4', // 这是我们最后的委托，请您制作一顶加冕之冠，献给我们的王。
    '/1C6631CD1475845C588EE703DB8734D4', // 大会筹备将尽，法顿霍姆将见证王的回归。
    '/6F8787ACE4B76F38588EE703DB8734D4', // 愿祂垂怜……万母之父，万父之母。
    '/4C23B3DE43566527588EE703DB8734D4', // 冠冕我们已经收妥，教会多谢您制出这四件器物。
  ],
  piece4Order: ['/915945753499C244113F6B3627D047F8'],

  // 七、后门送帖人与请帖号码（全卷止步于此，不进加冕大厅与结局）
  unknownVisitorLabel: '/EDB6C21A6F1F2BB9CFC217B7FAD5EF14', // 未知客人
  invitationDialogue: [
    '/A82DBE1AC5F43016588EE703DB8734D4', // 愿你一体安宁。
    '/CC27DF99D5A940C8588EE703DB8734D4', // 冠冕已经收妥，我是来给您送请帖的。
    '/FC398ACB427D55CF588EE703DB8734D4', // 我们恳请朱红馆的店主列席王的加冕大会。
    '/C59D80BEF8644396588EE703DB8734D4', // 您是非常重要的贵宾，您到场以前，大会不会开始。
    '/4942EC986916EC3A588EE703DB8734D4', // 请帖背面有号码，若您方便，联系我们。
  ],
  invitationNumberTitle: '/13F631A52B763166CFC217B7FAD5EF14', // 请帖上的号码
  invitationNumberDesc: ['/13F631A52B763166CFC217B7DF157E71'], // 请帖背面的号码。拨通后，可以动身赴会。
};
