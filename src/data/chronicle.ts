import { passages as lines, labels } from './story-opening';
import { vol2Passages as v2 } from './story-vol2';
import { vol3aPassages as v3a } from './story-vol3a';
import { vol3bPassages as v3b } from './story-vol3b';
import { vol4Passages as v4 } from './story-vol4';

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
  {
    id: 'vol-3a',
    numUi: 'vol3aNum',
    titleUi: 'vol3aTitle',
    year: '1900',
    entries: [
      {
        id: 'atlas-cube',
        year: '1900',
        tick: '—',
        precision: 'undated',
        titleKey: v3a.cubeTitle,
        blocks: [
          {
            titleKey: v3a.cubeTitle,
            kind: 'scene',
            keys: v3a.cubeScene,
            choices: [1],
          },
          {
            titleKey: v3a.cubeTask[0],
            kind: 'task',
            keys: v3a.cubeTask.slice(1),
          },
          {
            titleKey: v3a.letterTitle,
            kind: 'letter',
            keys: v3a.letterBody,
            signatureLast: true,
          },
        ],
      },
      {
        id: 'atlas-excavated',
        year: '1900',
        tick: '—',
        precision: 'undated',
        titleKey: v3a.atlasTitle,
        emptyNoteUi: 'atlasVisionNote',
        blocks: [
          {
            titleKey: v3a.atlasTitle,
            kind: 'note',
            keys: v3a.atlasDesc,
          },
          {
            titleKey: v3a.atlasTask[0],
            kind: 'task',
            keys: v3a.atlasTask.slice(1),
          },
        ],
      },
      {
        id: 'atlas-oliver',
        year: '1900',
        tick: '—',
        precision: 'undated',
        titleUi: 'atlasOliverTitle',
        blocks: [
          {
            titleKey: v3a.oliverLabel,
            kind: 'dialogue',
            keys: v3a.oliverShowAndSend,
            choices: [1, 5, 7, 10],
          },
          {
            titleKey: v3a.oliverWaitTask[0],
            kind: 'task',
            keys: v3a.oliverWaitTask.slice(1),
          },
          {
            titleUi: 'atlasFeedbackTitle',
            kind: 'dialogue',
            keys: v3a.oliverFeedback,
          },
          {
            titleUi: 'atlasReturnTitle',
            kind: 'dialogue',
            keys: v3a.oliverReturn,
            choices: [3],
          },
        ],
      },
      {
        id: 'fourth-city-d01',
        year: '1900',
        tick: 'D01',
        precision: 'phase',
        stamp: 'vermilion',
        titleKey: v3a.fcD01[0],
        blocks: [
          {
            titleKey: v3a.fcD01[0],
            stationKey: v3a.radioStation,
            kind: 'broadcast',
            keys: [v3a.fcD01[1]],
          },
        ],
      },
      {
        id: 'fourth-city-d02',
        year: '1900',
        tick: 'D02',
        precision: 'phase',
        stamp: 'vermilion',
        titleUi: 'fcQuietTitle',
        emptyNoteUi: 'fcNoBroadcast',
        blocks: [],
      },
      {
        id: 'fourth-city-d03',
        year: '1900',
        tick: 'D03',
        precision: 'phase',
        stamp: 'vermilion',
        titleKey: v3a.fcD03[0],
        blocks: [
          {
            titleKey: v3a.fcD03[0],
            stationKey: v3a.radioStation,
            kind: 'broadcast',
            keys: [v3a.fcD03[1]],
          },
        ],
      },
      {
        id: 'fourth-city-d04',
        year: '1900',
        tick: 'D04',
        precision: 'phase',
        stamp: 'vermilion',
        titleKey: v3a.fcD04[0],
        blocks: [
          {
            titleKey: v3a.fcD04[0],
            stationKey: v3a.radioStation,
            kind: 'broadcast',
            keys: [v3a.fcD04[1]],
          },
        ],
      },
      {
        id: 'fourth-city-d05',
        year: '1900',
        tick: 'D05',
        precision: 'phase',
        stamp: 'vermilion',
        titleKey: v3a.fcD05[0],
        phenomena: ['强烈地震'],
        blocks: [
          {
            titleKey: v3a.fcD05[0],
            stationKey: v3a.radioStation,
            kind: 'broadcast',
            keys: [v3a.fcD05[1]],
          },
        ],
      },
      {
        id: 'fourth-city-d06',
        year: '1900',
        tick: 'D06',
        precision: 'phase',
        stamp: 'vermilion',
        titleKey: v3a.fcD06[0],
        blocks: [
          {
            titleKey: v3a.fcD06[0],
            stationKey: v3a.radioStation,
            kind: 'broadcast',
            keys: [v3a.fcD06[1]],
          },
          {
            titleLabel: '矿石收购商',
            kind: 'dialogue',
            keys: v3a.fcD06Buyer,
          },
        ],
      },
      {
        id: 'fourth-city-d07',
        year: '1900',
        tick: 'D07',
        precision: 'phase',
        stamp: 'vermilion',
        titleKey: v3a.fcD07[0],
        blocks: [
          {
            titleKey: v3a.fcD07[0],
            stationKey: v3a.radioStation,
            kind: 'broadcast',
            keys: [v3a.fcD07[1]],
          },
        ],
      },
      {
        id: 'fourth-city-d08',
        year: '1900',
        tick: 'D08',
        precision: 'phase',
        stamp: 'vermilion',
        titleKey: v3a.fcD08[0],
        blocks: [
          {
            titleKey: v3a.fcD08[0],
            stationKey: v3a.radioStation,
            kind: 'broadcast',
            keys: [v3a.fcD08[1]],
          },
          {
            titleKey: v3a.oliverLabel,
            kind: 'dialogue',
            keys: v3a.fcD08Oliver,
          },
          {
            titleUi: 'fcPhoneNoAnswer',
            kind: 'scene',
            keys: v3a.fcD08Phone,
          },
        ],
      },
      {
        id: 'fourth-city-d09',
        year: '1900',
        tick: 'D09',
        precision: 'phase',
        stamp: 'vermilion',
        titleUi: 'fcQuietTitle',
        emptyNoteUi: 'fcNoBroadcast',
        blocks: [],
      },
      {
        id: 'fourth-city-d10',
        year: '1900',
        tick: 'D10',
        precision: 'phase',
        stamp: 'vermilion',
        titleUi: 'fcQuietTitle',
        emptyNoteUi: 'fcNoBroadcast',
        blocks: [],
      },
      {
        id: 'fourth-city-d11',
        year: '1900',
        tick: 'D11',
        precision: 'phase',
        stamp: 'vermilion',
        titleKey: v3a.fcD11[0],
        blocks: [
          {
            titleKey: v3a.fcD11[0],
            stationKey: v3a.radioStation,
            kind: 'broadcast',
            keys: [v3a.fcD11[1]],
          },
          {
            titleUi: 'fcPhoneLineGone',
            kind: 'scene',
            keys: v3a.fcD11Phone,
          },
        ],
      },
      {
        id: 'fourth-city-d12',
        year: '1900',
        tick: 'D12',
        precision: 'phase',
        stamp: 'vermilion',
        titleKey: v3a.fcD12[0],
        blocks: [
          {
            titleKey: v3a.fcD12[0],
            stationKey: v3a.radioStation,
            kind: 'broadcast',
            keys: [v3a.fcD12[1]],
          },
        ],
      },
      {
        id: 'fourth-city-d13',
        year: '1900',
        tick: 'D13',
        precision: 'phase',
        stamp: 'vermilion',
        titleUi: 'fcD13Title',
        blocks: [
          {
            titleKey: v3a.loanSharkLabel,
            kind: 'dialogue',
            keys: v3a.fcD13LoanShark,
          },
          {
            titleKey: v3a.directorLabel,
            kind: 'dialogue',
            keys: v3a.fcD13Director,
            choices: [4],
          },
        ],
      },
      {
        id: 'atlas-fusion',
        year: '1900',
        tick: '—',
        precision: 'undated',
        titleUi: 'atlasFusionTitle',
        blocks: [
          {
            titleKey: v3a.wakeTitle,
            kind: 'scene',
            keys: v3a.wakeScene,
            choices: [1],
          },
        ],
      },
      {
        id: 'atlas-aftermath',
        year: '1900',
        tick: '—',
        precision: 'undated',
        titleUi: 'atlasAftermathTitle',
        blocks: [
          {
            titleKey: v3a.directorLabel,
            kind: 'dialogue',
            keys: v3a.directorCheckup,
            choices: [1, 5],
          },
          {
            titleKey: v3a.perfumerLabel,
            kind: 'dialogue',
            keys: v3a.perfumerConsult,
          },
        ],
      },
    ],
    appendix: [],
  },
  {
    id: 'vol-3b',
    numUi: 'vol3bNum',
    titleUi: 'vol3bTitle',
    year: '1900',
    entries: [
      {
        id: 'vermilion-ancestors',
        year: '1900',
        tick: '—',
        precision: 'undated',
        titleUi: 'vermilionAncestorsTitle',
        blocks: [
          {
            titleKey: v3b.dropOfVermilionTitle,
            kind: 'note',
            keys: v3b.dropOfVermilionDesc,
          },
          {
            titleKey: v3b.intrusionTitle,
            kind: 'scene',
            keys: v3b.intrusionScene,
          },
          {
            titleKey: v3b.unityNoteTitle,
            kind: 'note',
            keys: v3b.unityNoteBody,
          },
          {
            titleKey: v3b.steles2FTitle,
            kind: 'scene',
            keys: v3b.steleMonologue,
          },
        ],
      },
      {
        id: 'vermilion-hypatia',
        year: '1900',
        tick: '—',
        precision: 'undated',
        titleUi: 'vermilionHypatiaTitle',
        blocks: [
          {
            titleKey: v3b.directorLabel,
            kind: 'dialogue',
            keys: v3b.grandfatherMain,
            choices: [0],
          },
          {
            titleUi: 'grandfatherExtraTitle',
            kind: 'dialogue',
            keys: v3b.grandfatherExtra,
            optional: true,
            collapsedByDefault: true,
          },
          {
            titleUi: 'lukanLetterTitle',
            kind: 'letter',
            keys: v3b.lukanLetter,
            signatureLast: true,
          },
          {
            titleKey: v3b.oliverLabel,
            kind: 'dialogue',
            keys: v3b.oliverAttendance,
          },
          {
            titleKey: v3b.withdrawnPaperTitle,
            kind: 'note',
            keys: v3b.withdrawnPaperBody,
          },
          {
            titleKey: v3b.radiantPaperTitle,
            kind: 'note',
            keys: v3b.radiantPaperBody,
          },
          {
            titleUi: 'hypatiaWorksTitle',
            kind: 'note',
            keys: v3b.hypatiaWorks,
          },
        ],
      },
      {
        id: 'wilhelmina-markers',
        year: '1900',
        tick: '—',
        precision: 'undated',
        titleUi: 'wilhelminaMarkersTitle',
        blocks: [
          {
            titleUi: 'markersIntroTitle',
            kind: 'dialogue',
            keys: v3b.markersIntro,
            choices: [0, 3],
            optional: true,
            collapsedByDefault: true,
          },
          {
            titleUi: 'marker1Title',
            kind: 'dialogue',
            keys: v3b.marker1Dialogue,
            choices: [3, 7],
          },
          {
            titleKey: v3b.marker1ReportTitle,
            kind: 'note',
            keys: v3b.marker1ReportBody,
          },
          {
            titleUi: 'marker2Title',
            kind: 'dialogue',
            keys: v3b.marker2Dialogue,
            choices: [4, 8],
          },
          {
            titleKey: v3b.marker2ReportTitle,
            kind: 'note',
            keys: v3b.marker2ReportBody,
          },
          {
            titleUi: 'marker3Title',
            kind: 'dialogue',
            keys: v3b.marker3Dialogue,
            choices: [3, 8],
          },
          {
            titleKey: v3b.marker3ReportTitle,
            kind: 'note',
            keys: v3b.marker3ReportBody,
          },
        ],
      },
    ],
    appendix: [],
  },
  {
    id: 'vol-4',
    numUi: 'vol4Num',
    titleUi: 'vol4Title',
    year: '1900',
    entries: [
      {
        id: 'abyss-foghorn',
        year: '1900',
        tick: '—',
        precision: 'undated',
        titleUi: 'abyssFoghornTitle',
        emptyNoteUi: 'abyssFoghornNote',
        blocks: [
          {
            titleKey: v4.loanSharkLabel,
            kind: 'dialogue',
            keys: v4.foghornLoanShark,
            choices: [0],
          },
        ],
      },
      {
        id: 'radiation-flash',
        year: '1900',
        tick: '—',
        precision: 'undated',
        titleUi: 'radiationFlashTitle',
        blocks: [
          {
            titleKey: v4.boltglassTitle,
            kind: 'note',
            keys: v4.boltglassDesc,
          },
          {
            titleKey: v4.masonLabel,
            kind: 'dialogue',
            keys: v4.radiationMason,
          },
          {
            titleKey: v4.loanSharkLabel,
            kind: 'dialogue',
            keys: v4.radiationLoanShark,
          },
        ],
      },
      {
        id: 'workbench-shadow',
        year: '1900',
        tick: '—',
        precision: 'undated',
        titleUi: 'workbenchShadowTitle',
        emptyNoteUi: 'workbenchShadowNote',
        blocks: [],
      },
      {
        id: 'moth-swarm',
        year: '1900',
        tick: '—',
        precision: 'undated',
        titleKey: v4.mothBroadcastTitle,
        phenomena: ['月蛾'],
        blocks: [
          {
            titleKey: v4.mothBroadcastTitle,
            stationKey: v4.cityStation,
            kind: 'broadcast',
            keys: v4.mothBroadcastBody,
          },
          {
            titleKey: v4.balconyDoorLabel,
            kind: 'scene',
            keys: v4.mothDoorLock,
          },
          {
            titleKey: v4.masonLabel,
            kind: 'dialogue',
            keys: v4.mothMason,
          },
          {
            titleKey: v4.assessorLabel,
            kind: 'dialogue',
            keys: v4.mothAssessor,
          },
        ],
      },
      {
        id: 'warehouse-sealed',
        year: '1900',
        tick: '—',
        precision: 'undated',
        titleKey: v4.warehouseTitle,
        blocks: [
          {
            titleKey: v4.warehouseTitle,
            stationKey: v4.minerStation,
            kind: 'broadcast',
            keys: v4.warehouseBody,
          },
        ],
      },
      {
        id: 'assembly-four-pieces',
        year: '1900',
        tick: '—',
        precision: 'undated',
        titleUi: 'assemblyPiecesTitle',
        blocks: [
          {
            titleUi: 'assemblyPiece1Title',
            kind: 'dialogue',
            keys: v4.piece1Dialogue,
          },
          {
            titleUi: 'assemblyOrder1Title',
            kind: 'task',
            keys: v4.piece1Order,
          },
          {
            titleUi: 'assemblyPiece2Title',
            kind: 'dialogue',
            keys: v4.piece2Dialogue,
          },
          {
            titleUi: 'assemblyOrder2Title',
            kind: 'task',
            keys: v4.piece2Order,
          },
          {
            titleUi: 'assemblyPiece3Title',
            kind: 'dialogue',
            keys: v4.piece3Dialogue,
          },
          {
            titleUi: 'assemblyOrder3Title',
            kind: 'task',
            keys: v4.piece3Order,
          },
          {
            titleUi: 'assemblyPiece4Title',
            kind: 'dialogue',
            keys: v4.piece4Dialogue,
          },
          {
            titleUi: 'assemblyOrder4Title',
            kind: 'task',
            keys: v4.piece4Order,
          },
        ],
      },
      {
        id: 'coronation-invitation',
        year: '1900',
        tick: '—',
        precision: 'undated',
        titleUi: 'coronationInviteTitle',
        blocks: [
          {
            titleKey: v4.unknownVisitorLabel,
            kind: 'dialogue',
            keys: v4.invitationDialogue,
          },
          {
            titleKey: v4.invitationNumberTitle,
            kind: 'note',
            keys: v4.invitationNumberDesc,
          },
        ],
      },
    ],
    appendix: [],
  },
];
