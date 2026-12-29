import { passages as lines, labels } from './story-opening';
import { vol2Passages as v2 } from './story-vol2';

export type EntryPrecision = 'confirmed' | 'tentative' | 'phase' | 'undated';
export type PassageKind = 'letter' | 'note' | 'scene' | 'dialogue' | 'broadcast' | 'signal' | 'task';
export type LabelKey = keyof typeof labels;

export interface ChronicleBlock {
  /** 段落标题来源：ui 字典键、localization 键，或标签名 */
  titleUi?: string;
  titleKey?: string;
  titleLabel?: LabelKey;
  titleLiteral?: string;
  kind: PassageKind;
  keys: string[];
  choices?: number[];
  heads?: number[];
  signatureLast?: boolean;
  optional?: boolean;
  collapsedByDefault?: boolean;
  stationKey?: string;
}

export interface ChronicleEntry {
  id: string;
  year: string;
  /** 刻度上的短数字或代号（例如 "01" / "07" / "D01" / "—"） */
  tick: string;
  dayNum?: number;
  precision: EntryPrecision;
  /** 预留：如未来第四城等重大节点挂永久朱红戳 */
  stamp?: 'vermilion';
  titleUi?: string;
  titleKey?: string;
  phenomena?: LabelKey[];
  emptyNoteUi?: string;
  blocks: ChronicleBlock[];
}

export interface ChronicleVolume {
  id: string;
  numUi: string;
  titleUi: string;
  year: string;
  entries: ChronicleEntry[];
  appendix: ChronicleEntry[];
}

// 第一卷：朱红馆重新开门（1.0.7）
// 第 1～6 日试排，第 7～9 日由希实测确认；初识与任务归卷末散页。
// 后续第二卷（城市上升途中）、第三卷（第四城及维米利昂家族，可启用 stamp: 'vermilion'）直接往数组追加即可。
export const VOLUMES: ChronicleVolume[] = [
  {
    id: 'vol-1',
    numUi: 'vol1Num',
    titleUi: 'vol1Title',
    year: '1900',
    entries: [
      {
        id: 'day-1',
        year: '1900',
        tick: '01',
        dayNum: 1,
        precision: 'tentative',
        titleUi: 'reopen',
        phenomena: ['小雨'],
        blocks: [
          {
            titleUi: 'letter',
            kind: 'letter',
            keys: lines.letter,
            signatureLast: true,
          },
          {
            titleKey: lines.shop[0],
            kind: 'scene',
            keys: lines.shop.slice(1),
          },
          {
            titleKey: lines.notebook[0],
            kind: 'note',
            keys: lines.notebook.slice(1),
            choices: [3, 5],
          },
        ],
      },
      {
        id: 'day-2',
        year: '1900',
        tick: '02',
        dayNum: 2,
        precision: 'tentative',
        titleUi: 'day2Title',
        phenomena: ['小雨', '弱地震', '月蛾'],
        blocks: [],
      },
      {
        id: 'day-3',
        year: '1900',
        tick: '03',
        dayNum: 3,
        precision: 'tentative',
        titleUi: 'day3Title',
        phenomena: ['中雨', '异象研究者'],
        blocks: [
          {
            titleLabel: '异象研究者',
            kind: 'dialogue',
            keys: lines.camera,
            choices: [1, 4, 7, 11],
          },
        ],
      },
      {
        id: 'day-4',
        year: '1900',
        tick: '04',
        dayNum: 4,
        precision: 'tentative',
        titleUi: 'day4Title',
        emptyNoteUi: 'blank',
        blocks: [],
      },
      {
        id: 'day-5',
        year: '1900',
        tick: '05',
        dayNum: 5,
        precision: 'tentative',
        titleUi: 'day5Title',
        phenomena: ['轻雾', '弱地震'],
        blocks: [],
      },
      {
        id: 'day-6',
        year: '1900',
        tick: '06',
        dayNum: 6,
        precision: 'tentative',
        titleUi: 'day6Title',
        blocks: [],
      },
      {
        id: 'day-7',
        year: '1900',
        tick: '07',
        dayNum: 7,
        precision: 'confirmed',
        titleKey: lines.broadcast[1],
        blocks: [
          {
            titleUi: 'phone',
            kind: 'scene',
            keys: lines.dream,
          },
          {
            titleLabel: '电闸',
            kind: 'scene',
            keys: lines.power,
          },
          {
            titleLabel: '矿石收购商',
            kind: 'dialogue',
            keys: lines.buyer,
          },
          {
            titleLabel: '阳台风景',
            kind: 'scene',
            keys: lines.balcony,
            optional: true,
            collapsedByDefault: true,
          },
          {
            titleKey: lines.broadcast[1],
            stationKey: lines.broadcast[0],
            kind: 'broadcast',
            keys: lines.broadcast.slice(2),
          },
        ],
      },
      {
        id: 'day-8',
        year: '1900',
        tick: '08',
        dayNum: 8,
        precision: 'confirmed',
        titleUi: 'signal',
        blocks: [
          {
            titleLiteral: '???',
            kind: 'signal',
            keys: lines.signal,
          },
        ],
      },
      {
        id: 'day-9',
        year: '1900',
        tick: '09',
        dayNum: 9,
        precision: 'confirmed',
        titleKey: lines.response[0],
        blocks: [
          {
            titleKey: lines.response[0],
            stationKey: lines.response[1],
            kind: 'broadcast',
            keys: lines.response.slice(2),
          },
        ],
      },
    ],
    appendix: [
      {
        id: 'encounters',
        year: '1900',
        tick: '—',
        precision: 'undated',
        titleUi: 'extras',
        blocks: [
          {
            titleLabel: '宝石收购商',
            kind: 'dialogue',
            keys: lines.call,
            choices: [1],
          },
          {
            titleUi: 'mason',
            kind: 'dialogue',
            keys: lines.mason,
          },
          {
            titleLabel: '异象研究者',
            kind: 'dialogue',
            keys: lines.echo,
            choices: [0],
            optional: true,
            collapsedByDefault: true,
          },
          {
            titleKey: lines.tasks[0],
            kind: 'task',
            keys: lines.tasks.slice(1),
            heads: [5, 7, 9, 11, 13],
            collapsedByDefault: true,
          },
        ],
      },
    ],
  },
  {
    id: 'vol-2',
    numUi: 'vol2Num',
    titleUi: 'vol2Title',
    year: '1900',
    entries: [
      {
        id: 'erasure-stone',
        year: '1900',
        tick: '—',
        precision: 'undated',
        titleKey: v2.erasureTitle,
        blocks: [
          {
            titleKey: v2.collectorLabel,
            kind: 'dialogue',
            keys: v2.erasureCollector,
          },
        ],
      },
      {
        id: 'sun-anomaly',
        year: '1900',
        tick: '—',
        precision: 'undated',
        titleKey: v2.sunBroadcast[1],
        blocks: [
          {
            titleKey: v2.sunBroadcast[1],
            stationKey: v2.sunBroadcast[0],
            kind: 'broadcast',
            keys: v2.sunBroadcast.slice(2),
          },
        ],
      },
      {
        id: 'domefall-metal',
        year: '1900',
        tick: '—',
        precision: 'undated',
        titleKey: v2.domefallTitle,
        blocks: [
          {
            titleKey: v2.domefallTitle,
            kind: 'scene',
            keys: v2.domefallScene,
          },
          {
            titleKey: v2.domefallTask[0],
            kind: 'task',
            keys: v2.domefallTask.slice(1),
          },
          {
            titleKey: v2.domefallChunk[0],
            kind: 'scene',
            keys: v2.domefallChunk.slice(1),
            choices: [1],
          },
          {
            titleKey: v2.domefallOre[0],
            kind: 'note',
            keys: v2.domefallOre.slice(1),
          },
        ],
      },
      {
        id: 'door-prank',
        year: '1900',
        tick: '—',
        precision: 'undated',
        titleUi: 'doorPrankTitle',
        emptyNoteUi: 'doorPrankNote',
        blocks: [],
      },
    ],
    appendix: [],
  },
];
