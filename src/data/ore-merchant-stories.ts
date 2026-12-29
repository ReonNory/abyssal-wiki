import type { Scene } from './merchant-story';

// 1.0.7 原矿商气泡。按交易顺序排列，离店的新货源提示单列。
const arrival = '/DE5AE2064BDBB736CF8804B9136EF74A';
const inspection = '/B25B6D444A412B070EDDF58D20AF2359';
const purchase = '/BBB2417D4CE46325EC607CAD21D8CC8F';
const departure = '/5E8E6DBE4DA42465039EFD88496F08DC';

export const oreStories: Record<string, Scene[]> = {
  'intrusion-removal-foreman': [
    { title: arrival, lines: [
      'OreMerchantChat/OreMerchant_Forewoman_Appear_1', // 刚凿下来的一批料。
      'OreMerchantChat/OreMerchant_Forewoman_Appear_2', // 都在这儿了，挑挑看吧。
    ] },
    { title: inspection, lines: [
      'OreMerchantChat/OreMerchant_Forewoman_Inspect_1', // ...
    ] },
    { title: purchase, lines: [
      'OreMerchantChat/OreMerchant_Forewoman_Buy_1', // 成交。
      'OreMerchantChat/OreMerchant_Forewoman_Buy_2', // 多谢。
    ] },
    { title: departure, lines: [
      'OreMerchantChat/OreMerchant_Forewoman_Leave_2', // 我先走了。
    ] },
    { title: 35, deduplicate: true, lines: [
      '/A75DD90B4A67402440077794571B33EF',
      '/2F38DDFB43A4D49D832605BB9CCB6168',
      '/D8583CD84091604B57798080B472B680',
      '/79D530054E47B9329E6761A35361FE17',
    ] },
  ],
  'courier-rat-trainer': [
    { title: arrival, lines: [
      'OreMerchantChat/OreMerchant_SignalTrainer_Appear_1', // 小家伙们搜罗来的小料，来看看吧。
    ] },
    { title: purchase, lines: [
      'OreMerchantChat/OreMerchant_SignalTrainer_Buy_2', // 成交。
    ] },
    { title: departure, lines: [
      'OreMerchantChat/OreMerchant_SignalTrainer_Leave_1', // 先回去了。
      'OreMerchantChat/OreMerchant_SignalTrainer_Leave_2', // 走了，小家伙们待不住太久。
    ] },
    { title: 35, deduplicate: true, lines: [
      '/59D6A65F4D76E36581ECBDA357CCA9EA',
      '/7D2FAE5C46A4E9F59BFF7BB9FD8E634E',
      '/563764C044E021CE6944189BFDDCC3C7',
      '/221C0EA345B0DB8FC1791A80B338430A',
      '/525D620B4ECA9147DE49138DE200A78F',
    ] },
    { title: '/6D6DEA4D4D4AC91162CE3AA724FD1F9B', lines: [
      '*/5A70EC74480E0ED5641CEB9FE8CAF2C8', // 《信鼠训练手册》成书于1768年，那
      '*/D220FEFC4B422199B4B083849077621A', // 书中列举了信鼠用作通信动物的优势：体
      '*/F51B07774A77281E988572AF6262B8A0', // 野猫是训练中最麻烦的一环。它们会在信
    ] },
    { title: '1F7BCA3749D47EB96DB5625F792155D4/D82338854AF365295C8797945623CDC5', lines: [
      '*1F7BCA3749D47EB96DB5625F792155D4/6AD317AB4264F95AD28208AC851CA78B', // 用于标记信鼠的黄铜环，内侧刻着某个城
    ] },
  ],
  'club-supplier': [
    { title: arrival, lines: [
      'OreMerchantChat/OreMerchant_ClubSupplier_Appear_1', // 还没送去会场，先给你看看。
      'OreMerchantChat/OreMerchant_ClubSupplier_Appear_2', // 顺路过来，挑几件吧。
    ] },
    { title: inspection, lines: [
      'OreMerchantChat/OreMerchant_ClubSupplier_Inspect_2', // 毕竟省了佣金，这价很公道。
    ] },
    { title: purchase, lines: [
      'OreMerchantChat/OreMerchant_ClubSupplier_Buy_1', // 成交。
      'OreMerchantChat/OreMerchant_ClubSupplier_Buy_2', // 收好，这件就不入册了。
    ] },
    { title: departure, lines: [
      'OreMerchantChat/OreMerchant_ClubSupplier_Leave_2', // 今天就到这，改日联系。
    ] },
    { title: 35, deduplicate: true, lines: [
      '/6085011143A8134D02EAECA1043B7A10',
      '/95E3470F4D9F890F1A8534B31BAEC25F',
    ] },
  ],
  'gem-breeder': [
    { title: arrival, lines: [
      'OreMerchantChat/OreMerchant_GemBreeder_Appear_1', // 我最新采收的货，来看看吧。
      'OreMerchantChat/OreMerchant_GemBreeder_Appear_2', // 这一季的矿石长势不错。
    ] },
    { title: purchase, lines: [
      'OreMerchantChat/OreMerchant_GemBreeder_Buy_2', // 成交。
    ] },
    { title: departure, lines: [
      'OreMerchantChat/OreMerchant_GemBreeder_Leave_1', // 再见，下批货成熟了，我再送来。
      'OreMerchantChat/OreMerchant_GemBreeder_Leave_2', // 先走了。
    ] },
    { title: 35, deduplicate: true, lines: [
      '/21DC63C64C25EAE97A4DA0BC8CC087A0',
      '/497AC08A4D0319B5E810E693A29D8F18',
      '/D5CE57E247218F02EEF2BE8E3408120F',
      '/AD075FC645EDF164730D138842C0CBFE',
      '/51E39C064AB08E1C31B0B08AD5C288DD',
    ] },
  ],
  'crystalmonger': [
    { title: arrival, lines: [
      'OreMerchantChat/OreMerchant_CrystalMerchant_Appear_1', // 新开采的水晶原矿。
    ] },
    { title: inspection, lines: [
      'OreMerchantChat/OreMerchant_CrystalMerchant_Inspect_1', // 水晶易碎。
    ] },
    { title: purchase, lines: [
      'OreMerchantChat/OreMerchant_CrystalMerchant_Buy_1', // 请拿稳了。
      'OreMerchantChat/OreMerchant_CrystalMerchant_Buy_2', // 成交。
    ] },
    { title: departure, lines: [
      'OreMerchantChat/OreMerchant_CrystalMerchant_Leave_1', // 下次再会。
      'OreMerchantChat/OreMerchant_CrystalMerchant_Leave_2', // 先告辞了。
    ] },
    { title: 35, deduplicate: true, lines: [
      '/1051987147B2493D8AB17299A1D0FBB2',
      '/EA360D004DD6737E5E81D6A29240B381',
      '/7D6FD4C74CD69A865B2FD79358D16017',
    ] },
  ],
  'pipe-descaler': [
    { title: arrival, lines: [
      'OreMerchantChat/OreMerchant_Descaler_Appear_1', // 下工时顺带挑出来的，您看看。
    ] },
    { title: inspection, lines: [
      'OreMerchantChat/OreMerchant_Descaler_Inspect_1', // 里面兴许有东西。
    ] },
    { title: purchase, lines: [
      'OreMerchantChat/OreMerchant_Descaler_Buy_1', // 多谢您，店主。
      'OreMerchantChat/OreMerchant_Descaler_Buy_2', // 还请替我保密。
    ] },
    { title: departure, lines: [
      'OreMerchantChat/OreMerchant_Descaler_Leave_1', // 我得回去了。
      'OreMerchantChat/OreMerchant_Descaler_Leave_2', // 不打扰了，下次再来。
    ] },
    { title: 35, deduplicate: true, lines: [
      '/79558EB84BC2C32C3524D096D1EEE9B5',
      '/556D40F742966DD9E02158B72B4F77B7',
      '/87820FB242606851C5075FB3C5CDB898',
      '/8A019E534B7680CD093537BCC7148FA1',
    ] },
  ],
  'licensed-supply-agent': [
    { title: arrival, lines: [
      'OreMerchantChat/OreMerchant_SupplyRep_Appear_2', // 货都在这了。
    ] },
    { title: inspection, lines: [
      'OreMerchantChat/OreMerchant_SupplyRep_Inspect_2', // 价是高些，胜在稳妥。
    ] },
    { title: purchase, lines: [
      'OreMerchantChat/OreMerchant_SupplyRep_Buy_1', // 款项无误。
    ] },
    { title: departure, lines: [
      'OreMerchantChat/OreMerchant_SupplyRep_Leave_1', // 失陪了。
      'OreMerchantChat/OreMerchant_SupplyRep_Leave_2', // 剩下的货品还得回库登记，告辞。
    ] },
    { title: 35, deduplicate: true, lines: [
      '/7172B6DF4544A92BE4CB808FFE3B4C3B',
      '/A56849A94C394409147586BE192C79AB',
      '/8DCEE69B40E79D276EB803B2A6BDF57F',
      '/EC2F573748446C87A811CBAC5D90494B',
    ] },
  ],
  'jademonger': [
    { title: arrival, lines: [
      '/OreMerchant_Jade_R2_0_0', // 来看看吧。
      '/OreMerchant_Jade_R2_0_1', // 东西都在这了。
    ] },
    { title: inspection, lines: [
      '/OreMerchant_Jade_R2_2_1', // 仔细看看吧。
    ] },
    { title: purchase, lines: [
      '/OreMerchant_Jade_R2_3_0', // 成交。
    ] },
    { title: departure, lines: [
      '/OreMerchant_Jade_R2_1_1', // 下次见。
      '/OreMerchant_Jade_R2_1_2', // 嗯。
    ] },
    { title: 35, deduplicate: true, lines: [
      '/319519074114B15C593FDBBAF12965AD',
      '/05B8AA854D33CACB294E7A856AA40DC8',
      '/4E965074442A00DBD992C1A73A5033D7',
      '/9DD6F1B74F91DD2D01776BBA73C48F71',
      '/64EE2BC64B28CCF12BE4B9A4D56F3F8E',
      '/3ADCB318450E8080FF2810B8281865AF',
      '/122475854533D0D9CCBBC7B54C618EB4',
    ] },
  ],
  'miners-delegate': [
    { title: arrival, lines: [
      '/OreMerchant_MinerRep_R2_0_0', // 看看有什么需要的？
      '/OreMerchant_MinerRep_R2_0_1', // 货放这儿，你看吧。
      '/OreMerchant_MinerRep_R2_0_2', // 日子照过，买卖照做。
    ] },
    { title: inspection, lines: [
      '/OreMerchant_MinerRep_R2_2_1', // 别太纠结。
      '/OreMerchant_MinerRep_R2_2_2', // 好坏也就那么回事。
    ] },
    { title: purchase, lines: [
      '/OreMerchant_MinerRep_R2_3_0', // 今天算没白来。
      '/OreMerchant_MinerRep_R2_3_1', // 行，这单结了。
    ] },
    { title: departure, lines: [
      '/OreMerchant_MinerRep_R2_1_0', // 行，我回去了。
    ] },
    { title: 35, deduplicate: true, lines: [
      '/6EDC6377446D85A6D1FE15A142B414E6',
      '/AC8192184B2C04A9334893B8B2C29D01',
    ] },
  ],
  'mining-rights-heiress': [
    { title: arrival, lines: [
      'OreMerchantChat/OreMerchant_MiningHeir_Appear_1', // 请过目。
    ] },
    { title: inspection, lines: [
      'OreMerchantChat/OreMerchant_MiningHeir_Inspect_1', // 请慢慢看。
    ] },
    { title: purchase, lines: [
      'OreMerchantChat/OreMerchant_MiningHeir_Buy_2', // 请收好。
    ] },
    { title: departure, lines: [
      'OreMerchantChat/OreMerchant_MiningHeir_Leave_1', // 那么，先告辞了。
      'OreMerchantChat/OreMerchant_MiningHeir_Leave_2', // 祝您今日顺遂。
    ] },
    { title: 35, deduplicate: true, lines: [
      '/B73DB5D34F4450F81F879A8240F8A545',
      '/AF951D26494056A01E173E935EA5872A',
      '/06D501814895794F1757B790B80196CD',
      '/E48FEF3D48C5F9C7940E899931F60037',
      '/E2D0EF464333F32C0646798E87597D90',
    ] },
  ],
  'mystery-merchant': [
    { title: arrival, lines: [
      'OreMerchantChat/OreMerchant_Mysterious_0', // …
    ] },
    { title: inspection, lines: [
      'OreMerchantChat/OreMerchant_Mysterious_2', // …
    ] },
    { title: purchase, lines: [
      'OreMerchantChat/OreMerchant_Mysterious_3', // …
    ] },
    { title: departure, lines: [
      'OreMerchantChat/OreMerchant_Mysterious_1', // …
    ] },
    { title: 35, deduplicate: true, lines: [
      '/BE6D8CC94F9D51ED5677AC9660A44E09',
      '/7E1A4E4145B04E3021B34CBA015C6100',
      '/028E8C2D4AC782B96B25C0BFA9496200',
      '/0C1BDB7844C1DA41F53A8EBF1EAE8E35',
      '/322E1FF742F19CBCA487CAB02A43B91D',
      '/DBE9CCD34082296A9F4F889E98EAF2C2',
    ] },
    { title: 'DT_MineralMaterial/Savorbane_Name', lines: [
      '*/FD9D18C14B6F9BF06E1A6CA3237B63C9', // 能抑制佩戴者的嗅觉，识宫教僧侣在斋戒
      '*/BB2B7D6D498884CE521983BFEE9D4D94', // 自备一颗斋戒石作为主石，为香水大师订
    ] },
  ],
  'archaeologist': [
    { title: arrival, lines: [
      '/OreMerchant_Fossil_R2_0_0', // 路真不好走。
    ] },
    { title: inspection, lines: [
      '/OreMerchant_Fossil_R2_2_1', // 说不定里面藏着什么。
    ] },
    { title: purchase, lines: [
      '/OreMerchant_Fossil_R2_3_0', // 成交。收好。
    ] },
    { title: departure, lines: [
      '/OreMerchant_Fossil_R2_1_0', // 行，我还得赶路。
      '/OreMerchant_Fossil_R2_1_1', // 下次我带点新的来。
    ] },
    { title: 35, deduplicate: true, lines: [
      '/988E163C4E061075E817DDB98EB342E5',
      '/65BC1B3443ACEBFD89AB82942B32AFF4',
      '/A0B5839648DEFA7EF6DBA788CAEC180A',
      '/2C2253BE435460B3D7F457940D4664B2',
      '/BC39899649D86ECC55ADC2A770D434FF',
      '/5AB67CAE4DA513F1397C8FBC64536677',
      '/CD900C4A48A463715EB2A4BBF4DFD29C',
    ] },
    { title: 'DT_MineralMaterial/Copal_Name', lines: [
      '*/960BADD74C569CD2467D599143C57AF6', // 还未形成琥珀的半结晶，燃烧时除了松香
    ] },
    { title: 'DT_MineralMaterial/Scalespar_Name', lines: [
      '*/900E77A14CFA88F1C219529BED64B709', // 垩月飞蛾的鳞粉结晶，大量出土于创月界
    ] },
    { title: 'DT_MineralMaterial/SecondCityAmber_Name', lines: [
      '*/7638BBED485E7F6FC6790281507FF594', // 在第二城遗迹大量出产的琥珀，偶尔包裹
    ] },
    { title: 'DT_MineralMaterial/ThirdCityGilt_Name', lines: [
      '*DT_MineralMaterial/ThirdCityGilt_Desc', // 第三城遗迹里与合金共生的金色晶体。
    ] },
    { title: 'DT_MineralMaterial/EpochCorundum_Name', lines: [
      '*DT_MineralMaterial/EpochCorundum_Desc', // 断代事件之前的法顿霍姆人造刚玉，工艺
    ] },
  ],
  'inside-man': [
    { title: arrival, lines: [
      '/OreMerchant_Gamble_R2_0_0', // 你相信运气吗？
    ] },
    { title: inspection, lines: [
      '/OreMerchant_Gamble_R2_2_1', // 犹豫也算一种答案。
    ] },
    { title: purchase, lines: [
      '/OreMerchant_Gamble_R2_3_0', // 现在它归你了。
      '/OreMerchant_Gamble_R2_3_2', // 很好，可别后悔。
    ] },
    { title: departure, lines: [
      '/OreMerchant_Gamble_R2_1_0', // 别回头算账。
    ] },
    { title: 35, deduplicate: true, lines: [
      '/E1F0002247286BE0E66B28B8FB8D64E2',
      '/14F2ECC445F518F9AC7F03B3DB75FBA4',
      '/C4FE5A4746A611B67B272087442561CD',
      '/477E838D4A7A023F8E9153AF080E82A6',
      '/379EE6454DD1D9155573B98C3A9F56C9',
      '/89554A18401BB09C21D712A7B49A92C9',
    ] },
  ],
  'snorkel-sample-broker': [
    { title: arrival, lines: [
      'OreMerchantChat/OreMerchant_VentSampleBroker_Appear_1', // 新收到的几截样本，请过目。
    ] },
    { title: inspection, lines: [
      'OreMerchantChat/OreMerchant_VentSampleBroker_Inspect_1', // 真伪还需您自行斟酌。
    ] },
    { title: purchase, lines: [
      'OreMerchantChat/OreMerchant_VentSampleBroker_Buy_1', // 多谢惠顾，售出不退。
      'OreMerchantChat/OreMerchant_VentSampleBroker_Buy_2', // 祝您好运，店主。
    ] },
    { title: departure, lines: [
      'OreMerchantChat/OreMerchant_VentSampleBroker_Leave_1', // 改日再会。
      'OreMerchantChat/OreMerchant_VentSampleBroker_Leave_2', // 失陪了。
    ] },
    { title: 35, deduplicate: true, lines: [
      '/A8C0EFE34AD915DCCDDBF6826CAC50B4',
      '/65BA55754FFD4583B0DCB69F89D71952',
      '/9FA944214C3474F6327092861804C1FE',
      '/90FAE2D0495C4E1E57CFA49FDE080450',
      '/D05F156745E81225319D7F8AA5CA2D65',
    ] },
  ],
  'terracotta-trader': [
    { title: arrival, lines: [
      '/OreMerchant_Bazaar_R3_0_2', // 还是放老地方？
    ] },
    { title: inspection, lines: [
      '/OreMerchant_Bazaar_R3_2_2', // 你看着挑。
      '/880E45C34E26278833209B89D56B7052', // 看着挑吧。
    ] },
    { title: purchase, lines: [
      '/OreMerchant_Bazaar_R3_3_0', // 成交。
      '/OreMerchant_Bazaar_R3_3_2', // 钱货两清。
    ] },
    { title: departure, lines: [
      '/OreMerchant_Bazaar_R3_1_0', // 行，不耽误你做生意。
      '/OreMerchant_Bazaar_R3_1_1', // 下回有合适的货，我再送来。
    ] },
    { title: 35, deduplicate: true, lines: [
      '/138BA7344FC65D39FAEE0EA7AF64E8F3',
      '/4CCF56F449611F3AE0BAA7BDF8581DA6',
      '/C20C69A94056AD1957405AB53B593D83',
      '/3CAE0DEB4F189C447A63628D1A0D258E',
      '/7D1A01BD4BF360F1370D38AD9E3C80CC',
      '/F8665A244345FE66EF32FDAF1633C99D',
      '/778E09CD48DFFB9C22915EAA2C1E222C',
      '/F0398ED74A7460ABEBA27A8E33724E4E',
    ] },
  ],
};
