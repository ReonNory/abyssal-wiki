# -*- coding: utf-8 -*-
"""把 relics.ts 的界面文案改成「按图鉴顺序 + 作用列」的口径（按出现顺序替换，幂等）。"""
import io
import os
import re
import sys

root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.stdout.reconfigure(encoding="utf-8")
p = os.path.join(root, "src", "i18n", "relics.ts")
src = io.open(p, encoding="utf-8").read()
orig = src

ORDER = ["zh-CN", "en", "zh-Hant", "ja", "ko", "de", "fr", "es", "ru", "pt-BR"]

LEDE = {
    "zh-CN": "${n} 件已收录，按游戏内图鉴顺序排列。",
    "en": "${n} entries, in the same order as the in-game codex.",
    "zh-Hant": "已收錄 ${n} 件，依遊戲內圖鑑順序排列。",
    "ja": "${n} 件を収録、ゲーム内図鑑と同じ順序で並べています。",
    "ko": "${n}개를 수록했으며 게임 내 도감과 같은 순서로 배열했습니다.",
    "de": "${n} Einträge, in der Reihenfolge des Spiel-Dex.",
    "fr": "${n} entrées, dans l’ordre du codex du jeu.",
    "es": "${n} entradas, en el mismo orden que el códice del juego.",
    "ru": "Записей: ${n}, в порядке игрового кодекса.",
    "pt-BR": "${n} entradas, na mesma ordem do códice do jogo.",
}
EFFECT = {
    "zh-CN": "作用", "en": "Effect", "zh-Hant": "作用", "ja": "効果", "ko": "효과",
    "de": "Wirkung", "fr": "Effet", "es": "Efecto", "ru": "Эффект", "pt-BR": "Efeito",
}

# 类型定义
src = src.replace("cols: { bonus: string; name: string; en: string; desc: string };",
                  "cols: { effect: string; name: string; en: string; desc: string };")

ledes = re.findall(r"lede: \(n\) => `[^`]*`,", src)
cols = re.findall(r"cols: \{ bonus: '[^']*',", src)
if len(ledes) != 10 or len(cols) != 10:
    print("数量不对：lede %d，cols %d" % (len(ledes), len(cols)))
    sys.exit(1)

for old, lang in zip(ledes, ORDER):
    src = src.replace(old, "lede: (n) => `%s`," % LEDE[lang], 1)
for old, lang in zip(cols, ORDER):
    src = src.replace(old, "cols: { effect: '%s'," % EFFECT[lang], 1)

if src == orig:
    print("已经是最新，无需改动")
else:
    io.open(p, "w", encoding="utf-8").write(src)
    print("已更新 relics.ts")
