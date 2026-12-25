"""Apply the validated 1.0.7 asset audit after the legacy parsers."""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / 'src/data'
AUDIT = ROOT / '.tmp/audit107'
KINDS = dict(BaseMetal='base', NobleMetal='metal', Rock='rock', Diamond='diamond',
             Corundum='corundum', NobleCrystal='crystal', Organic='organic')
RANK = ['', '铜执照', '银执照', '金执照', '水晶执照', '祖母绿执照', '蓝宝石执照', '红宝石执照', '钻石执照']


def read(name, folder=DATA):
    return json.loads((folder / (name+'.json')).read_text(encoding='utf8'))


def kind(k):
    return KINDS[k.removeprefix('Material_')]


def apply():
    pending = {}
    houses = read('houses', AUDIT)
    for key, name in [('stele',''), ('storage','矿石仓储'), ('jewelry','饰品制作台'), ('crusher','粉碎机')]:
        file = key+'-upgrades'
        obj = pending[file] = read(file)
        if key == 'stele':
            obj['_note'] = '材料种类和克数来自 HouseUpgradeUnit 的名称表和升级记录。执照要求待核。'
            parts = [('合一石碑',obj['unity']), ('催化石碑',obj['catalyst']), ('辐光石碑',obj['radiant'])]
        else:
            parts = [(name,obj['groups'])]
        if key == 'storage' and not any(g['key']=='filter' for g in obj['groups']):
            obj['groups'].insert(1,dict(key='filter',licence=None,levels=[dict(level=1,coin=240,minutes=30,materials=[1500])]))
        for label, groups in parts:
            levels = [lv for g in groups for lv in ([g['unlock']] if isinstance(g.get('unlock'),dict) else [])+g['levels']]
            for lv, row in zip(levels,houses[label],strict=True):
                assert (lv['coin'],lv['minutes'],lv['materials']) == (row['coin'],row['minutes'],list(row['grams'].values())), (label,lv,row)
                lv['matKinds'] = list(map(kind,row['grams']))
                if row['rankCandidate'] and not (key=='storage' and lv.get('level')==1):
                    lv['rankCandidate']=RANK[row['rankCandidate']]

    facet = pending['faceting-cuts'] = read('faceting-cuts')
    tracks = facet['upgradeUnit']['tracks']
    names = dict(rock='岩石',base='贱金属',metal='贵金属',crystal='贵晶余料',corundum='刚玉')
    entries = [e for k in ['memory','cuts','recovery','concave'] for e in tracks[k]['entries']]
    for e,row in zip(entries,houses['宝石刻面台'],strict=True):
        assert e['millenniumCoin']==row['coin']
        if not e.get('licence'):
            e['rankCandidate']=RANK[row['rankCandidate']]
        for cost,(k,g) in zip(e.get('costs',e.get('materials')),row['grams'].items(),strict=True):
            assert cost['grams']==g
            cost['item']=names[kind(k)]

    shop = read('shop',AUDIT)
    seen = set()
    for file,prefix in [('tools','Tool_'),('blueprints','Misc_ConsumableBlueprint_'),
                        ('consumables','Consumable_'),('indulgences','Indulgence_')]:
        items = pending[file] = read(file)
        for x in items:
            key = prefix+x['id']
            row = shop[key]
            seen.add(key)
            assert x['zh']==row['zh']
            x.update(count=row['count'],license=RANK[row['rank']])
            if row['rank']>3 or x['id'] in ('BlueArcSoda','NinetyTwoDayTea'):
                x['licenseInferred']=True
    assert seen==set(shop)
    effects = read('effects',AUDIT)
    attrs = {'综合破坏效率':'AllPower','加工耗时':'ProcessTimeCost','经验获取速度':'ExpGrowth','觉知上限':'MaxAwareness'}
    for x in pending['indulgences']:
        if x['id'] in ('BlueArcSoda','NinetyTwoDayTea'):
            values = {e['attr']:e['value'] for e in effects[x['zh']] if e['op']=='multiply'}
            for e in x['effects']:
                e['value'] = f"{values[attrs[e['attr']]]-1:+.0%}"

    loc = read('localization')
    labels = {v['zh']:v for v in loc.values() if v.get('zh')}
    titles = dict(ProbeRadius='探测半径档位',Cooldown='冷却时间',Range='范围',ShowSuppression='显示抑制率',
                  RecoveryBonus='回收加成',WorkSpeed='操作速度',MaxDurability='最大耐久',HardnessLevel='硬度处理等级',
                  ToughnessLevel='韧度处理等级',Power='破坏效率',Economize='节约',Penetrate='穿透力',
                  AngleAdjust='角度调节档位',HeatingEfficiencyPercent='升温效率',AbrasionSpeedMultiplier='抛光效率',
                  UniversalProcessingLevel='通用处理等级')
    titles['HardnessLevel+ToughnessLevel']='硬度/韧度处理等级'
    tools = pending['tool-upgrades'] = read('tool-upgrades')
    for tid,t in read('tools',AUDIT).items():
        if not t['attrs'] or tid in ('Plier','DebrisCleaner_Brush'):
            continue
        raw = (AUDIT/f'Tool_{tid}.uasset').read_bytes()
        desc = '/'+re.findall(rb'[0-9A-F]{32}',raw)[-1].decode()
        if tid=='Blowtorch':
            desc=next(x['locDesc'] for x in pending['tools'] if x['id']==tid)
        attrs=[]
        tools[tid]=dict(desc=loc[desc],attrs=attrs)
        for field,rows in t['attrs'].items():
            levels=[]
            attrs.append(dict(name=labels[titles[field]],levels=levels))
            prev=None
            for row in rows:
                value=row['raw']
                if field=='HeatingEfficiencyPercent':
                    value+='%'
                if row['coin']:
                    levels.append({'from':prev,'to':value,'coin':row['coin'],'materials':[
                        dict(kind=kind(k),amount=g) for k,g in row['grams'].items()]})
                prev=value
    assert len(tools)==17
    for name,data in pending.items():
        path=DATA/(name+'.json')
        content=json.dumps(data,ensure_ascii=False,indent=1)+('' if name=='faceting-cuts' else '\n')
        if path.read_text(encoding='utf8')!=content:
            path.write_bytes(content.encode('utf8'))
    print('Updated',len(pending),'datasets')


if __name__=='__main__':
    if '--export' in sys.argv:
        import runpy
        runpy.run_path(str(ROOT/'scripts/audit-upgrades-107.py'),run_name='__main__')
    apply()
