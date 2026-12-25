"""Local UE5.7 audit. Input: ueparse save exports in .tmp/audit107. No site writes."""
import json, re, struct, sys
from pathlib import Path
sys.stdout.reconfigure(encoding='utf8')
root = Path(__file__).resolve().parents[1]
d = root/'.tmp/audit107'
def i(o):
    return struct.unpack_from('<i', b, o)[0]

def names(start):
    n = i(start)
    t = start+16+8*n
    a = t+2*n
    result = []
    for j in range(n):
        h = int.from_bytes(b[t+2*j:t+2*j+2], 'big')
        length = (h & 32767)*(1+(h>>15))
        result.append(b[a:a+length].decode('utf-16le' if h>>15 else 'utf8'))
        a += length
    return result

def package(ref):
    assert ref < 0 and i(28)-8*ref <= i(32)
    idx = i(i(28)+8*(-ref-1)+4) & 0x3fffffff
    return imports[idx].split('/')[-1]

if '--export' in sys.argv:
    import subprocess
    ue=root/'.tools/ueparse/bin/Release/net10.0/ueparse.exe'
    pak=Path(r'E:\SteamLibrary\steamapps\common\Abyssal Lapidary\GCMC\Content\Paks')
    base='GCMC/Content/AGCMC/'
    items='CharacterAndItem/ItemSystem/Items/'
    merchant='Narrative/InteractiveEntities/ItemMerchant/DAs/'
    paths=['OreAndGem/Workbench/Tool/DebrisRecycler/Tool_DebrisRecycler',
           'OreAndGem/Workbench/Tool/MiniTorch/BP_Tool_MiniTorch',
           items+'Material/Material_Diamond','Narrative/Association/BP_AssociationMgr',
           merchant+'工具商/ItemMerchant_HardwareStore',merchant+'茶商/ItemMerchant_Tea']
    for mode,target in [('saveall',base+p) for p in ['HouseUpgrade/',items+'Tool/',items+'Indulgence/']]+[('save','|'.join(base+p for p in paths))]:
        result=subprocess.run([ue,pak,mode,target,d],check=True,stdout=subprocess.PIPE)
        if b'FAIL ' in result.stdout or b' OK ' not in result.stdout:
            raise RuntimeError(result.stdout.decode('utf8','replace'))

houses = {}
for p in sorted(d.glob('HouseUpgradeUnit_*.uasset')):
    b = p.read_bytes()
    nm = names(60)
    rows = []
    for o in range(i(4),len(b)-38):
        if b[o]!=7 or b[o+13:o+15]!=b'\0\5' or not 1<=i(o+9)<=10:
            continue
        mats = {}
        for k in range(o+15,o+15+26*i(o+9),26):
            key = nm[i(k+8)]
            assert key.startswith('Material_') and nm[i(k)].endswith('/'+key)
            assert key not in mats and i(k+20)>0
            mats[key] = i(k+20)
        rank = next((i(o-n+2) for n in (29,11) if b[o-n:o-n+2]==bytes([0,5]) and 1<=i(o-n+2)<=9),None)
        rows.append(dict(rankCandidate=rank,offset=o,coin=i(o+1),minutes=i(o+5),grams=mats))
    houses[p.stem.split('_',1)[1]] = rows
print({k:len(v) for k,v in houses.items()})
tools = {}
for x in json.loads((root/'src/data/tools-upgradeable.json').read_text(encoding='utf8')):
    p = d/('Tool_'+x['id']+'.uasset')
    b = p.read_bytes()
    nm,imports = names(60),names(i(48))
    attrs = {}
    for group in re.finditer(rb'(.{4})\0{4}\0\x03([\x02-\x09])\0{3}[\x80\0]\x0d', b[i(4):],re.S):
        start = i(4)+group.start()
        if not 0<=i(start)<len(nm):continue
        key = nm[i(start)]
        levels = []
        k = start+15
        for j in range(group[2][0]):
            assert b[k]==13,(key,k,b[k:k+15])
            k += 1
            if b[k] in (8,12):k+=1
            paired = i(k)==1
            k+=4
            if paired:
                assert b[k+4:k+4+i(k)]==b'ToughnessLevel\0'
                k+=4+i(k)
            value = None
            if i(k)==1:
                size = i(k+4)
                value = b[k+8:k+7+size].decode()
                k+=8+size
            else:
                assert i(k)==0
                k+=4
            coin = i(k+4)
            mats = {}
            if i(k) and coin:
                assert package(i(k))=='Currency_MillennialNote',package(i(k))
                count = i(k+8)
                k+=12
                for _ in range(count):
                    assert b[k:k+3]==b'\x80\x11X'
                    mat = package(i(k+3))
                    assert mat.startswith('Material_') and mat not in mats
                    mats[mat] = i(k+7)
                    k+=27
                k+=4
            else:k+=12 if i(k) else 8
            if paired:
                k+=1
                for _ in range(3):
                    size=i(k)
                    k+=4+size*(1 if size>0 else -2)
                k+=1
            else: assert b[k:k+5]==b'\xff\0\0\0\0',(p.name,key,k,b[k:k+15])
            if not paired:k+=6
            levels.append(dict(raw=value,coin=coin,grams=mats))
        if paired:key += "+ToughnessLevel"
        attrs[key]=levels
    tools[x['id']] = dict(zh=x['zh'],attrs=attrs)
    print(x['zh'],list(attrs))
for filename,data in [('houses',houses),('tools',tools)]:
    (d/(filename+'.json')).write_text(json.dumps(data,ensure_ascii=False,indent=2),encoding='utf8')

def site(name):
    return json.loads((root/'src/data'/(name+'.json')).read_text(encoding='utf8'))

catalog = {prefix+x['id']:x for table,prefix in [('tools','Tool_'),('indulgences','Indulgence_'),('consumables','Consumable_'),('blueprints','Misc_ConsumableBlueprint_')] for x in site(table)}
shop = {}
for merchant in ['Tea','HardwareStore']:
    b=(d/f'ItemMerchant_{merchant}.uasset').read_bytes()
    imports=names(i(48))
    o=b.index(bytes.fromhex('80154400'),i(4))
    count=i(o-4)
    print(merchant,count)
    for j in range(count):
        assert b[o:o+4]==bytes.fromhex('80154400')
        key=package(i(o+4))
        x=catalog.get(key,{})
        shop[key]=dict(zh=x.get('zh'),count=i(o+25),rank=i(o+33),mode=b[o+24],offset=o,known=x.get('license'),knownCount=x.get('count'))
        o+=41
assert len(shop)==79
from collections import Counter
print(Counter((v['rank'],v['known']) for v in shop.values()))
print('count conflicts',[(k,v) for k,v in shop.items() if v['knownCount'] and v['knownCount']!=v['count']])
effects={}
for x in site('indulgences'):
    b=(d/('Indulgence_'+x['id']+'.uasset')).read_bytes()
    nm=names(60)
    effects[x['zh']]=[]
    for m in re.finditer(b'Indulgence\0',b):
        k=m.start()
        if k<i(4):continue
        op=b[k-6]
        assert op in (48,50)
        val=struct.unpack_from('<f',b,k+11+(op==48))[0]
        effects[x['zh']].append(dict(attr=nm[i(k-16)],op='multiply' if op==48 else 'add',value=round(val,6)))
for filename,data in [('shop',shop),('effects',effects)]:
    (d/(filename+'.json')).write_text(json.dumps(data,ensure_ascii=False,indent=2),encoding='utf8')

assert [r['rankCandidate'] for r in houses['宝石刻面台'][-3:]]==[4,6,8]
assert len(houses['矿石仓储'])==22 and houses['矿石仓储'][1]['coin']==240
assert sum(bool(v['attrs']) for v in tools.values())==17
assert sum(len(v['attrs']) for v in tools.values())==45
assert all(v['zh'] for v in shop.values())
assert all(not v['known'] or v['known']==['','铜执照','银执照','金执照','水晶执照','祖母绿执照','蓝宝石执照','红宝石执照','钻石执照'][v['rank']] for v in shop.values())
assert all(v['knownCount'] is None or v['knownCount']==v['count'] for v in shop.values())
for tid,expected in site('tool-upgrades').items():
    if tid not in ('Plier','DebrisCleaner_Brush'):continue
    for attr,levels in zip(expected['attrs'],tools[tid]['attrs'].values(),strict=True):
        for old,new in zip(attr['levels'],levels[1:],strict=True):
            assert old['coin']==new['coin']
            assert {'Material_'+{'base':'BaseMetal','metal':'NobleMetal','organic':'Organic'}[m['kind']]:m['amount'] for m in old['materials']}==new['grams']
print('PASS')
