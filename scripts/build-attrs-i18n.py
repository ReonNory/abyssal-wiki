# -*- coding: utf-8 -*-
"""生成嗜好品/工具的效果属性名多语言表（src/data/attrs-i18n.json）。

这些属性名和矿物效果名不是同一套，但大部分在 localization.json 里能查到官方译名。
查不到的手写（目前只有「觉知条直接上涨一个档位」这一条是描述性的）。
"""
import json
import pathlib
import re

DATA = pathlib.Path(r'F:\wiki\src\data')
LOC = json.loads((DATA / 'localization.json').read_text(encoding='utf-8'))
LANGS = ['en', 'zh-Hant', 'ja', 'ko', 'de', 'fr', 'es', 'ru', 'pt-BR']

# locres 里查不到的，手写全 9 种
MANUAL = {
    '觉知条直接上涨一个档位': {
        'en': 'The Awareness bar rises by one full segment',
        'zh-Hant': '覺知條直接上漲一個檔位',
        'ja': '覚知ゲージが一段階上がる',
        'ko': '각성도 게이지가 한 단계 상승',
        'de': 'Der Bewusstseinsbalken steigt um ein Segment',
        'fr': 'La barre de Conscience monte d’un cran',
        'es': 'La barra de Conciencia sube un nivel',
        'ru': 'Шкала осознания поднимается на одно деление',
        'pt-BR': 'A barra de Consciência sobe um nível',
    },
    '委托声望': {
        'en': 'Commission Reputation',
        'zh-Hant': '委託聲望',
        'ja': '依頼の声望',
        'ko': '의뢰 명성',
        'de': 'Auftragsruf',
        'fr': 'Réputation de commande',
        'es': 'Reputación de encargo',
        'ru': 'Репутация за заказы',
        'pt-BR': 'Reputação de Encomenda',
    },
}

zh_index = {}
for v in LOC.values():
    z = re.sub(r'<[^>]*>', '', (v.get('zh') or '')).strip()
    if z:
        zh_index.setdefault(z, v)

attrs = set()
for f in ('indulgences.json', 'tools.json'):
    p = DATA / f
    if not p.exists():
        continue
    for it in json.loads(p.read_text(encoding='utf-8')):
        for e in (it.get('effects') or it.get('attrs') or []):
            a = e.get('attr') or e.get('k')
            if a:
                attrs.add(a)

out = {}
missing = []
for a in sorted(attrs):
    if a in MANUAL:
        out[a] = dict(MANUAL[a])
        continue
    row = zh_index.get(a)
    got = {}
    if row:
        for L in LANGS:
            v = re.sub(r'<[^>]*>', '', (row.get(L) or '')).strip()
            if v:
                got[L] = v
    if len(got) >= 6:
        out[a] = got
    else:
        out[a] = {}
        missing.append(a)

(DATA / 'attrs-i18n.json').write_text(
    json.dumps(out, ensure_ascii=False, indent=1, sort_keys=True) + '\n', encoding='utf-8')

lines = [f'attrs-i18n.json: {len(out)} 个属性名']
if missing:
    lines.append('  本地化里缺（会回退中文）: ' + ', '.join(missing))
for a, r in out.items():
    lines.append(f"  {a:22s} ja={r.get('ja') or '(缺)'}")
pathlib.Path(r'F:\wiki\_attrs_i18n.txt').write_text('\n'.join(lines), encoding='utf-8')
print('done')
