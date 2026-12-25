# -*- coding: utf-8 -*-
"""游戏版本更新时重跑数据链，并列出「具体哪几条数据变了」。

做的事：
  1. 快照 src/data/*.json（哈希 + JSON 内容）与 src/content/docs/**/*.md（哈希）
  2. 按固定顺序串跑数据脚本；外部输入缺失的步骤自动跳过
  3. 对比快照，生成变化明细（新增 / 删除 / 字段旧值→新值），写入报告

范围：只包含「从 locres / 反编译结果 / 游戏资产」自动重取的脚本。
不包含靠截图 / 手写 / 用户提供表格校准的数据（association-fees.json、difficulties.json、
成就中文原文、patch-*.py 里的截图数据等）——这些不会随版本自动变。

用法：
    C:\\Users\\NN\\miniconda3\\python.exe scripts\\refresh-data.py              # 全跑
    C:\\Users\\NN\\miniconda3\\python.exe scripts\\refresh-data.py --dry-run    # 只看步骤与输入
    C:\\Users\\NN\\miniconda3\\python.exe scripts\\refresh-data.py --list
    C:\\Users\\NN\\miniconda3\\python.exe scripts\\refresh-data.py --only merge-locres,build-merchants
    ... --no-stop-dev    # 不自动停 dev server（默认在跑时会停，否则写文件报 ReplaceFileW EIO）

报告：.tmp/refresh/latest.md（每次覆盖）与 .tmp/refresh/report-<时间>.md（存档）
"""
import argparse
import hashlib
import json
import subprocess
import sys
import time
from datetime import datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
NPX = Path(r"E:\nodejs\npx.cmd")
REPORT_DIR = ROOT / ".tmp" / "refresh"
REPORT_LATEST = REPORT_DIR / "latest.md"

LANGS = ["zh", "en", "zh-Hant", "ja", "ko", "de", "fr", "es", "ru", "pt-BR"]
LOC_CSV = [f".tools/locres/{l}.csv" for l in LANGS]
DECOMPILED = ".tools/decompiled/Lapidary"


def step(name, desc, requires=(), args=()):
    return {"name": name, "script": name + ".py", "desc": desc,
            "requires": list(requires), "args": list(args)}


# 顺序即依赖顺序：先基础数据（locres / 反编译 / 资产解析），再生成器，最后多语言表。
# 以后新增数据脚本记得加到这里（并同步 数据源索引.md 的生成脚本列）。
STEPS = [
    step("merge-locres", "10 种语言 locres CSV → localization.json", LOC_CSV),
    step("parse-decompiled", "反编译 C# → faceting/hunter/heat/relics-deep.json",
         [f"{DECOMPILED}/{f}" for f in ("Data.cs", "HunterData.cs", "HeatData.cs", "RelicData.cs")]),
    step("parse-ore-sources", "赌石货源 ID → ore-sources.json",
         [f"{DECOMPILED}/RelicData.cs"]),
    step("parse-faceting-cuts", "FacetMethod + 刻面台资产 → faceting-cuts.json",
         [".tools/ueparse/out-facets",
          ".tools/ueparse/out-upgrade/HouseUpgradeUnit_宝石刻面台.uasset"]),
    step("parse-stele-upgrades", "三座石碑升级资产 → stele-upgrades.json",
         [".tools/stele-upg"]),
    step("parse-storage-upgrades", "矿石仓储升级资产 → storage-upgrades.json",
         [".tools/storage/HouseUpgradeUnit_矿石仓储.uasset"]),
    step("parse-jewelry-upgrades", "饰品制作台升级资产 → jewelry-upgrades.json",
         [".tools/jewelry/HouseUpgradeUnit_饰品制作台.uasset"]),
    step("parse-jewelry-settings", "镶座组件资产（1.0.6）→ jewelry-settings.json",
         [".tools/settings106"]),
    step("parse-crusher-upgrades", "破碎机升级资产 → crusher-upgrades.json",
         [".tools/crusher/HouseUpgradeUnit_粉碎机.uasset"]),
    step("parse-item-prices", "物品资产 → 回写 tools/consumables/blueprints/indulgences/books 的 price",
         [".tools/itemsall"]),
    step("parse-catalyst-ores", "用户「输出矿种价值表.txt」→ catalyst-ores.json",
         [r"C:\Users\NN\Desktop\新建文件夹\输出矿种价值表.txt"]),
    step("export-minerals", "《正式版宝石速查》Excel → minerals.json",
         [r"C:\Users\NN\Desktop\新建文件夹\正式版宝石速查1.0.2.xlsx"]),
    step("fill-gems", "反编译 Gems → 补 minerals.json 的英文名（仅空值）",
         [f"{DECOMPILED}/Data.cs"]),
    step("merge-heat", "heat-deep → 回写 minerals.json 的 tempChanges",
         [f"{DECOMPILED}/Data.cs"]),
    step("patch-mineral-106", "1.0.6 矿物补丁：金之梦 / 饕餮 价值、蓝方石效果、玻璃块无打磨效果", [], []),
    step("patch-mineral-107", "1.0.7 矿物补丁：拍卖收益效果名改为新本地化写法", [], []),
    step("patch-upgrades-107", "1.0.7 资产 → 工位、工具、商品与嗜好品",
         [".tools/ueparse/bin/Release/net10.0/ueparse.exe", r"E:\SteamLibrary\steamapps\common\Abyssal Lapidary\GCMC\Content\Paks\GCMC-Windows.utoc"], ["--export"]),
    step("patch-gem-effects", "宝石效果数值补丁：修 4 个隐藏词条 + 补 effectValue/effectAttr（gem-effects.json）", [], []),
    step("build-anomalies", "locres → anomalies.json", LOC_CSV),
    step("build-codex", "locres → codex.json", LOC_CSV),
    step("build-merchants", "矿物表 + locres → merchants.json（沿用已有描述）", [], []),
    step("attach-lockeys", "给数据条目补 locName/locDesc（locres key）",
         [".tools/locres/zh.csv", ".tools/locres/en.csv"], ["--write"]),
    step("patch-merchant-names", "按 locName 补全商人名的多语言", [], []),
    step("patch-mineral-renames", "旧矿名 → 新矿名（merchant-ores.json，见 mineral-renames.json）", [], []),
    step("add-mystery-merchant", "神秘商人货单（已有则跳过）", [], []),
    step("build-minerals-i18n", "矿物名 / 分类名 9 语言", [], []),
    step("build-minerals-values", "矿物页散装文本 9 语言", [], []),
    step("build-mineral-descriptions", "矿物描述 10 语言（locres，键来自 scripts/mineral-description-keys.json）", [], []),
    step("build-story-books", "书籍 → 剧情与文本页数据 10 语言", [], []),
    step("build-items-i18n", "物品名称 / 描述 9 语言", [], []),
    step("build-attrs-i18n", "效果属性名 9 语言", [], []),
    step("build-merchants-values", "商人散装文本 9 语言", [], []),
    step("build-faceting-i18n", "刻面术语 9 语言", [], []),
    step("build-i18n-batch", "遗物 / 猎人 / 刻面 9 语言", [], []),
    step("match-i18n", "矿物 / 切法 / 遗物 术语对照表 → terms-i18n.json", [], []),
    step("build-sidebar-labels", "侧边栏标签 9 语言", [], []),
    step("build-achievements-i18n", "成就页 9 语言（从中文成就页生成）", [], []),
]

STEP_TIMEOUT = 900  # 单步上限秒数

# ───────────────────────── 快照 ─────────────────────────


def snapshot():
    data = {}
    for p in sorted((ROOT / "src" / "data").glob("*.json")):
        rel = p.relative_to(ROOT).as_posix()
        raw = p.read_bytes()
        data[rel] = {"hash": hashlib.sha256(raw).hexdigest(),
                     "data": _parse_json(raw), "raw": raw}
    md = {}
    for p in sorted((ROOT / "src" / "content" / "docs").rglob("*.md")):
        md[p.relative_to(ROOT).as_posix()] = hashlib.sha256(p.read_bytes()).hexdigest()
    return {"data": data, "md": md}


def _parse_json(raw):
    try:
        return json.loads(raw.decode("utf-8"))
    except Exception as e:  # 解析不了就记原因，diff 时当整体变化
        return {"__unparsed__": str(e)}


# ───────────────────────── 语义 diff ─────────────────────────

ID_FIELDS = ("slug", "id", "key", "code", "name", "zh", "cn", "en",
             "tier", "title", "label", "lang", "locale")


def _id_ok(lst, f):
    seen = set()
    for e in lst:
        if not isinstance(e, dict):
            return False
        v = e.get(f)
        if not isinstance(v, (str, int)) or isinstance(v, bool) or v == "":
            return False
        if str(v) in seen:
            return False
        seen.add(str(v))
    return True


def pick_id_field(old_list, new_list):
    if not old_list and not new_list:
        return None
    for f in ID_FIELDS:
        if _id_ok(old_list, f) and _id_ok(new_list, f):
            return f
    return None


def diff_json(old, new, path, events):
    if isinstance(old, dict) and isinstance(new, dict):
        for k in sorted(set(old) | set(new), key=str):
            p = f"{path}[{k}]" if path else str(k)
            if k not in new:
                events.append({"kind": "del", "path": p, "old": old[k], "new": None})
            elif k not in old:
                events.append({"kind": "add", "path": p, "old": None, "new": new[k]})
            else:
                diff_json(old[k], new[k], p, events)
        return
    if isinstance(old, list) and isinstance(new, list):
        f = pick_id_field(old, new)
        if f:
            old_map = {str(e[f]): e for e in old}
            new_map = {str(e[f]): e for e in new}
            for k, e in old_map.items():
                if k not in new_map:
                    events.append({"kind": "del", "path": f"{path}[「{k}」]", "old": e, "new": None})
            for k, e in new_map.items():
                if k not in old_map:
                    events.append({"kind": "add", "path": f"{path}[「{k}」]", "old": None, "new": e})
            for k in old_map:
                if k in new_map:
                    diff_json(old_map[k], new_map[k], f"{path}[「{k}」]", events)
            old_order = [str(e[f]) for e in old if str(e[f]) in new_map]
            new_order = [str(e[f]) for e in new if str(e[f]) in old_map]
            if old_order != new_order:
                events.append({"kind": "order", "path": path, "old": None, "new": None})
            return
        n = min(len(old), len(new))
        for i in range(n):
            diff_json(old[i], new[i], f"{path}[{i}]", events)
        for i in range(n, len(old)):
            events.append({"kind": "del", "path": f"{path}[{i}]", "old": old[i], "new": None})
        for i in range(n, len(new)):
            events.append({"kind": "add", "path": f"{path}[{i}]", "old": None, "new": new[i]})
        return
    if old != new or type(old) is not type(new):
        events.append({"kind": "chg", "path": path or "(根)", "old": old, "new": new})


def fmt_val(v, limit=140):
    if isinstance(v, str):
        s = v.replace("\n", "\\n")
    else:
        try:
            s = json.dumps(v, ensure_ascii=False)
        except Exception:
            s = str(v)
    if len(s) > limit:
        s = s[: limit - 1] + "…"
    return s


def describe_event(ev):
    k = ev["kind"]
    if k == "add":
        return f"新增 {ev['path']}：{fmt_val(ev['new'])}"
    if k == "del":
        return f"删除 {ev['path']}：{fmt_val(ev['old'])}"
    if k == "order":
        return f"顺序变化：{ev['path']} 的条目顺序变了"
    return f"修改 {ev['path']}：{fmt_val(ev['old'])} → {fmt_val(ev['new'])}"


def compare(before, after):
    """返回 (变化明细 dict, 仅格式变化列表, 无变化列表, 新增文件列表)"""
    events_by_file = {}
    format_only = []
    unchanged = []
    old_data = before["data"]
    new_data = after["data"]
    for rel in sorted(set(old_data) | set(new_data)):
        o = old_data.get(rel)
        n = new_data.get(rel)
        if o is None:
            events_by_file[rel] = [{"kind": "add", "path": "(文件)", "old": None, "new": n["data"]}]
            continue
        if n is None:
            events_by_file[rel] = [{"kind": "del", "path": "(文件)", "old": o["data"], "new": None}]
            continue
        if o["hash"] == n["hash"]:
            unchanged.append(rel)
            continue
        events = []
        diff_json(o["data"], n["data"], "", events)
        if events:
            events_by_file[rel] = events
        else:
            format_only.append(rel)  # JSON 语义没变，只是缩进/空白/键顺序变了
    return events_by_file, format_only, unchanged


# ───────────────────────── 执行 ─────────────────────────


def resolve_input(p):
    path = Path(p)
    return path if path.is_absolute() else ROOT / path


def check_requires(st):
    missing = [r for r in st["requires"] if not resolve_input(r).exists()]
    return missing


def stop_dev():
    """dev server 在跑就停掉（否则写 src/data 会 ReplaceFileW EIO）。返回是否停过。"""
    if not NPX.exists():
        return False
    try:
        r = subprocess.run(["cmd", "/c", str(NPX), "astro", "dev", "status"],
                           cwd=ROOT, capture_output=True, text=True,
                           encoding="utf-8", errors="replace", timeout=90)
        out = (r.stdout or "") + (r.stderr or "")
        if "running" not in out.lower():
            return False
        subprocess.run(["cmd", "/c", str(NPX), "astro", "dev", "stop"],
                       cwd=ROOT, capture_output=True, timeout=90)
        return True
    except Exception:
        return False


def run_step(st):
    script = ROOT / "scripts" / st["script"]
    cmd = [sys.executable, str(script), *st["args"]]
    t0 = time.time()
    try:
        r = subprocess.run(cmd, cwd=ROOT, capture_output=True, text=True,
                           encoding="utf-8", errors="replace", timeout=STEP_TIMEOUT)
        out = ((r.stdout or "") + "\n" + (r.stderr or "")).strip()
        return {"status": "ok" if r.returncode == 0 else "fail",
                "code": r.returncode, "sec": time.time() - t0, "out": out}
    except subprocess.TimeoutExpired:
        return {"status": "fail", "code": None, "sec": time.time() - t0,
                "out": f"超时（>{STEP_TIMEOUT}s）"}
    except Exception as e:
        return {"status": "fail", "code": None, "sec": time.time() - t0,
                "out": f"无法启动：{e}"}


# ───────────────────────── 报告 ─────────────────────────

MAX_LINES_PER_FILE = 400


def render_report(steps, results, events_by_file, format_only, unchanged,
                  md_changed, md_unchanged, stopped_dev, format_restored=True):
    now = datetime.now()
    ok_n = sum(1 for r in results if r["status"] == "ok")
    skip_n = sum(1 for r in results if r["status"] == "skip")
    fail_n = sum(1 for r in results if r["status"] == "fail")
    lines = [
        "# 数据刷新报告",
        "",
        f"- 时间：{now:%Y-%m-%d %H:%M:%S}",
        f"- 步骤：{ok_n} 成功 / {skip_n} 跳过 / {fail_n} 失败",
        f"- dev server：{'已自动停止（记得重新起）' if stopped_dev else '未停止 / 未在跑'}",
        "",
        "## 步骤",
        "",
        "| # | 步骤 | 结果 | 用时 | 说明 |",
        "| --- | --- | --- | --- | --- |",
    ]
    for i, (st, res) in enumerate(zip(steps, results), 1):
        status = res["status"]
        if status == "ok":
            result = "成功"
        elif status == "skip":
            result = "跳过"
        else:
            result = "失败"
        sec = f'{res["sec"]:.1f}s' if res.get("sec") is not None else ""
        note = res.get("note", "")
        if status == "fail" and res.get("code") is not None:
            note = f'退出码 {res["code"]}'
        lines.append(f"| {i} | {st['name']} | {result} | {sec} | {note} |")

    lines += ["", "## 数据变化", ""]
    if events_by_file:
        total_add = sum(1 for evs in events_by_file.values() for e in evs if e["kind"] == "add")
        total_del = sum(1 for evs in events_by_file.values() for e in evs if e["kind"] == "del")
        total_chg = sum(1 for evs in events_by_file.values() for e in evs
                        if e["kind"] in ("chg", "order"))
        lines.append(f"共 {len(events_by_file)} 个文件有变化：新增 {total_add} / 删除 {total_del} / 修改 {total_chg}。")
        lines.append("")
        for rel in sorted(events_by_file):
            evs = events_by_file[rel]
            a = sum(1 for e in evs if e["kind"] == "add")
            d = sum(1 for e in evs if e["kind"] == "del")
            c = sum(1 for e in evs if e["kind"] in ("chg", "order"))
            lines.append(f"### {rel}（新增 {a} / 删除 {d} / 修改 {c}）")
            lines.append("")
            shown = evs[:MAX_LINES_PER_FILE]
            for ev in shown:
                lines.append("- " + describe_event(ev))
            if len(evs) > len(shown):
                lines.append(f"- …还有 {len(evs) - len(shown)} 条（报告截断，需要看全量请对比 git）")
            lines.append("")
    else:
        lines.append("没有任何 JSON 数据变化。")
        lines.append("")

    lines.append("### 其他")
    lines.append("")
    if format_only:
        suffix = "已还原原文件" if format_restored else "保留脚本写出的格式"
        lines.append(f"- 仅格式变化（JSON 内容相同，{suffix}）：{len(format_only)} 个")
        for rel in format_only:
            lines.append(f"  - {rel}")
    else:
        lines.append("- 仅格式变化（JSON 内容相同）：无")
    lines.append(f"- 未变化的 JSON 文件：{len(unchanged)} 个")
    lines.append("")

    if md_changed:
        lines.append(f"### 文档变化（md 只比哈希，不列内容）")
        lines.append("")
        for rel in md_changed:
            lines.append(f"- {rel}")
        lines.append("")
    lines.append(f"- 未变化的 md 文件：{len(md_unchanged)} 个")
    lines.append("")

    fails = [(st, res) for st, res in zip(steps, results) if res["status"] == "fail"]
    if fails:
        lines.append("## 失败日志")
        lines.append("")
        for st, res in fails:
            lines.append(f"### {st['name']}")
            lines.append("")
            lines.append("```")
            lines.append(res.get("out", "")[-3000:])
            lines.append("```")
            lines.append("")

    skipped = [(st, res) for st, res in zip(steps, results) if res["status"] == "skip"]
    if skipped:
        lines.append("## 跳过的步骤（缺外部输入）")
        lines.append("")
        for st, res in skipped:
            lines.append(f"- {st['name']}：{res.get('note', '')}")
        lines.append("")

    lines += [
        "## 不在本脚本里的数据（人工校准，不会随版本自动变）",
        "",
        "- `association-fees.json`、`difficulties.json`、`achievements.md` 中文原文、`patch-*.py` 里的截图数据",
        "- 版本号与校准日期（`site-info.json`）需手工改",
        "",
    ]
    return "\n".join(lines)


# ───────────────────────── 主流程 ─────────────────────────


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser(description="重跑数据链并报告变化")
    ap.add_argument("--list", action="store_true", help="列出步骤")
    ap.add_argument("--dry-run", action="store_true", help="只检查步骤与输入，不执行")
    ap.add_argument("--only", default="", help="只跑指定步骤（逗号分隔）")
    ap.add_argument("--no-stop-dev", action="store_true", help="不自动停 dev server")
    ap.add_argument("--keep-format", action="store_true",
                    help="JSON 内容没变但格式变了时，保留脚本写出的格式（默认还原原文件）")
    args = ap.parse_args()

    steps = STEPS
    if args.only:
        wanted = [s.strip() for s in args.only.split(",") if s.strip()]
        known = {s["name"] for s in STEPS}
        unknown = [w for w in wanted if w not in known]
        if unknown:
            print("未知步骤：" + "、".join(unknown))
            print("可用步骤见 --list")
            return 2
        steps = [s for s in STEPS if s["name"] in wanted]

    if args.list:
        for i, st in enumerate(STEPS, 1):
            req = "、".join(st["requires"]) if st["requires"] else "（无外部输入）"
            print(f"{i:2d}. {st['name']:26s} {st['desc']}\n    输入：{req}")
        return 0

    if args.dry_run:
        for i, st in enumerate(steps, 1):
            missing = check_requires(st)
            status = "ok" if not missing else "skip"
            print(f"[{i:2d}/{len(steps)}] {st['name']:26s} {status}")
            if missing:
                print("        缺：" + "、".join(missing))
        return 0

    stopped = False
    if not args.no_stop_dev:
        stopped = stop_dev()
        if stopped:
            print("已停 dev server（刷新完请重新起：npx astro dev --background）")

    print("快照 src/data/*.json 与 src/content/docs/**/*.md ...")
    before = snapshot()

    results = []
    total = len(steps)
    for i, st in enumerate(steps, 1):
        missing = check_requires(st)
        if missing:
            results.append({"status": "skip", "sec": None,
                            "note": "缺输入：" + "、".join(missing)})
            print(f"[{i}/{total}] {st['name']}: skip（缺输入）")
            continue
        res = run_step(st)
        results.append(res)
        tag = "ok" if res["status"] == "ok" else "FAIL"
        print(f"[{i}/{total}] {st['name']}: {tag} ({res['sec']:.1f}s)")
        if res["status"] == "fail":
            tail = (res.get("out") or "").strip().splitlines()[-6:]
            for line in tail:
                print("        " + line)

    after = snapshot()
    events_by_file, format_only, unchanged = compare(before, after)
    format_restored = False
    if format_only and not args.keep_format:
        # 只是缩进 / 换行 / 键顺序变了：还原原文件，不把格式噪音留在 git diff 里
        for rel in format_only:
            (ROOT / rel).write_bytes(before["data"][rel]["raw"])
        format_restored = True
    md_changed = [rel for rel, h in after["md"].items() if before["md"].get(rel) != h]
    md_unchanged = [rel for rel, h in after["md"].items() if before["md"].get(rel) == h]

    REPORT_DIR.mkdir(parents=True, exist_ok=True)
    report = render_report(steps, results, events_by_file, format_only, unchanged,
                           md_changed, md_unchanged, stopped, format_restored)
    stamp = datetime.now().strftime("%Y%m%d-%H%M%S")
    archived = REPORT_DIR / f"report-{stamp}.md"
    archived.write_text(report, encoding="utf-8")
    REPORT_LATEST.write_text(report, encoding="utf-8")

    ok_n = sum(1 for r in results if r["status"] == "ok")
    skip_n = sum(1 for r in results if r["status"] == "skip")
    fail_n = sum(1 for r in results if r["status"] == "fail")
    print()
    print(f"刷新完成：{ok_n} 成功 / {skip_n} 跳过 / {fail_n} 失败")
    if events_by_file:
        print(f"变化文件：{len(events_by_file)} 个")
        for rel in sorted(events_by_file):
            evs = events_by_file[rel]
            a = sum(1 for e in evs if e["kind"] == "add")
            d = sum(1 for e in evs if e["kind"] == "del")
            c = sum(1 for e in evs if e["kind"] in ("chg", "order"))
            print(f"  {rel}: +{a} / -{d} / ~{c}")
        print()
        print("示例变化（前 12 条）：")
        shown = 0
        for rel in sorted(events_by_file):
            for ev in events_by_file[rel]:
                if shown >= 12:
                    break
                print("  " + describe_event(ev))
                shown += 1
            if shown >= 12:
                break
    else:
        print("没有任何 JSON 数据变化。")
    if format_only:
        print(f"仅格式变化：{len(format_only)} 个（{'已还原原文件' if format_restored else '保留脚本格式'}）")
    if md_changed:
        print(f"文档变化：{len(md_changed)} 个 md")
    print(f"报告：{REPORT_LATEST}")
    if stopped:
        print("dev server 已停，要预览请重新起：npx astro dev --background")
    return 1 if fail_n else 0


if __name__ == "__main__":
    sys.exit(main())
