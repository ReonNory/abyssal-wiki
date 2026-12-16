# -*- coding: utf-8 -*-
"""生成「剧情与文本」页的书籍数据：src/data/story-books.json（10 语言）。

来源：src/data/books.json（15 本书的 zh 正文 + locName / locDesc / bodyKeys）
      + src/data/localization.json（locres 10 语言文本）。
book.json 的 locName / locDesc 带前导 /；bodyKeys 是 'namespace/key'（不带前导 /）。
输出：{ "langs": [...], "books": [{ "id", "name": {lang:...}, "desc": {lang:...}, "body": {lang: [段落...]} }] }
"""
import json
import re
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "src" / "data"
LANGS = ["zh", "en", "zh-Hant", "ja", "ko", "de", "fr", "es", "ru", "pt-BR"]

books = json.loads((DATA / "books.json").read_text(encoding="utf-8"))
loc = json.loads((DATA / "localization.json").read_text(encoding="utf-8"))


def clean(s):
    return re.sub(r"<[^>]*>", "", s or "").strip()


def row(keys):
    """keys 是候选 key 列表，返回 {lang: 文本}；没有中文直接报错。"""
    v = None
    for k in keys:
        v = loc.get(k)
        if v:
            break
    if not v:
        raise SystemExit("locres 里找不到：" + " / ".join(keys))
    return {l: clean(v.get(l)) for l in LANGS}


out_books = []
missing = []
for b in books:
    r_name = row([b["locName"], b["locName"].lstrip("/"), b["locName"].lstrip("/").split("/")[-1]])
    r_desc = row([b["locDesc"], b["locDesc"].lstrip("/"), b["locDesc"].lstrip("/").split("/")[-1]])
    body_by_lang = {l: [] for l in LANGS}
    for i, k in enumerate(b.get("bodyKeys", [])):
        r = row([k, "/" + k.lstrip("/")])
        for l in LANGS:
            body_by_lang[l].append(r[l])
    # 与 books.json 的 zh 正文对齐检查（去掉标签/空白后比较）
    zh_books = [clean(x) for x in b.get("body", [])]
    if zh_books != body_by_lang["zh"]:
        missing.append((b["zh"], "zh body differs"))
    for l in LANGS:
        if not r_name[l] or not r_desc[l] or any(not x for x in body_by_lang[l]):
            missing.append((b["zh"], l))
    out_books.append({
        "id": b["id"],
        "name": r_name,
        "desc": r_desc,
        "body": body_by_lang,
    })

if missing:
    print("警告 / 缺文本：", missing[:20])
    sys.exit(1 if any(m[1] != "zh body differs" for m in missing) else 0)

payload = {"langs": LANGS, "books": out_books}
(DATA / "story-books.json").write_text(json.dumps(payload, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
print(f"写入 {len(out_books)} 本书（10 语言）→ src/data/story-books.json")
