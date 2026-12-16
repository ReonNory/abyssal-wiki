# -*- coding: utf-8 -*-
"""按页字体分片的子集化（由 scripts/build-fonts.ps1 调用）。

读 .tools/fonts/pages-manifest.json（scripts/gen-font-shards.py 生成）和
.tools/fonts/pages/<id>.txt 字符集，对每个页面生成 Regular + Bold 两个 woff2：
    public/fonts/pages/<id>-Regular.woff2
    public/fonts/pages/<id>-Bold.woff2

2026-12-17 起：Bold 优先用 .tools/fonts/pages-bold/<id>.txt（collect-bold-chars.py
收集的“实际粗体字符集”），没有或不是整页字符集子集时退回 pages/<id>.txt。

子集化参数与 build-fonts.ps1 的固定分片保持一致：
--layout-features=* --name-IDs=* --no-hinting --flavor=woff2
并行跑 fontTools.subset（每个任务一个子进程），约 1~2 分钟（12 核）。
"""
import hashlib
import json
import os
import subprocess
import sys
import time
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")

ROOT = Path(__file__).resolve().parent.parent
FONT_DIR = ROOT / ".tools" / "fonts"
PAGE_CHARS = FONT_DIR / "pages"
BOLD_CHARS = FONT_DIR / "pages-bold"
OUT_DIR = ROOT / "public" / "fonts" / "pages"
MANIFEST = FONT_DIR / "pages-manifest.json"
CACHE = FONT_DIR / "pages-build-cache.json"

SOURCES = {
    "Regular": FONT_DIR / "SourceHanSerifCN-Regular.otf",
    "Bold": FONT_DIR / "SourceHanSerifCN-Bold.otf",
}


def subset_one(src, txt, dst):
    cmd = [
        sys.executable, "-m", "fontTools.subset", str(src),
        f"--text-file={txt}",
        "--flavor=woff2",
        f"--output-file={dst}",
        "--layout-features=*",
        "--name-IDs=*",
        "--no-hinting",
    ]
    r = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="replace")
    if r.returncode != 0:
        raise RuntimeError(f"子集化失败 {dst.name}: {r.stderr[-500:]}")


def main():
    if not MANIFEST.exists():
        print("缺少 .tools/fonts/pages-manifest.json，先跑 scripts/gen-font-shards.py")
        return 1
    manifest = json.loads(MANIFEST.read_text(encoding="utf-8"))
    OUT_DIR.mkdir(parents=True, exist_ok=True)

    for src in SOURCES.values():
        if not src.exists():
            print(f"缺少源字体 {src}")
            return 1

    jobs = []
    skipped = 0
    cache = {}
    if CACHE.exists():
        try:
            cache = json.loads(CACHE.read_text(encoding="utf-8"))
        except Exception:
            cache = {}
    src_stamp = {k: f"{src.stat().st_mtime_ns}" for k, src in SOURCES.items()}
    for pg in manifest:
        fid = pg["id"]
        reg_txt = PAGE_CHARS / f"{fid}.txt"
        if not reg_txt.exists():
            print(f"缺少字符集 {reg_txt}")
            return 1
        reg_chars = reg_txt.read_text(encoding="utf-8")
        bold_txt = BOLD_CHARS / f"{fid}.txt"
        bold_chars = None
        if bold_txt.exists():
            b = bold_txt.read_text(encoding="utf-8").strip()
            if b and set(b) <= set(reg_chars):
                bold_chars = b
        for weight, src in SOURCES.items():
            use_bold = weight == "Bold" and bold_chars is not None
            txt = bold_txt if use_bold else reg_txt
            txt_chars = bold_chars if use_bold else reg_chars
            dst = OUT_DIR / f"{fid}-{weight}.woff2"
            key = f"{fid}-{weight}"
            txt_hash = hashlib.sha256(txt_chars.encode("utf-8")).hexdigest()
            stamp = f"{txt_hash}:{src_stamp[weight]}"
            if dst.exists() and cache.get(key) == stamp:
                skipped += 1
                continue
            jobs.append((src, txt, dst, key, stamp))

    # 清理上次遗留的页面字体文件
    valid_ids = {pg["id"] for pg in manifest}
    keep = {p.name for _, _, p, _, _ in jobs}
    keep |= {f"{fid}-{w}.woff2" for fid in valid_ids for w in SOURCES}
    for old in OUT_DIR.glob("*.woff2"):
        if old.name not in keep:
            old.unlink()

    if not jobs:
        print(f"页面字体：全部 {skipped} 个文件已是最新，跳过子集化。")
        return 0

    t0 = time.time()
    done = 0
    workers = min(8, os.cpu_count() or 4)
    print(f"页面字体子集化：{len(jobs)} 个文件（跳过 {skipped} 个最新），并发 {workers}…")
    failed = []
    with ThreadPoolExecutor(max_workers=workers) as ex:
        futs = {ex.submit(subset_one, src, txt, dst): (dst, key, stamp) for src, txt, dst, key, stamp in jobs}
        for fut in as_completed(futs):
            dst, key, stamp = futs[fut]
            try:
                fut.result()
                cache[key] = stamp
                done += 1
            except Exception as e:
                failed.append(str(e))
            if done % 20 == 0 or done == len(jobs):
                print(f"  {done}/{len(jobs)}  {time.time()-t0:.0f}s")
    CACHE.write_text(json.dumps(cache, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    if failed:
        print("失败：")
        for f in failed:
            print("  " + f)
        return 1

    total = sum(p.stat().st_size for p in OUT_DIR.glob("*.woff2"))
    print(f"完成：本轮生成 {len(jobs)} 个，当前 {len(list(OUT_DIR.glob('*.woff2')))} 个文件共 {total/1024/1024:.1f} MB，用时 {time.time()-t0:.0f}s")
    return 0


if __name__ == "__main__":
    sys.exit(main())
