# 重新生成字体分片（2026-12-14 改成分片方案）
#
# 什么时候要跑：
#   新增页面 / 数据里出现之前没用过的字（中文、日文、韩文都算）时，缺的字会掉回系统字体。
#
# 流程（字符集从 dist 的真实页面文字收集）：
#   1. 先构建一次（dist 是字符来源）
#   2. 跑本脚本：gen-font-shards → collect-bold-chars（Playwright 扫每页粗体用字）→ gen-font-shards →
#      fontTools 子集化（Bold 用 pages-bold/<id>.txt，Regular 用 pages/<id>.txt）
#   3. 再构建一次使新字体生效
#
# 用法：
#   pwsh -File scripts/build-fonts.ps1
#
# 前置：Python 3 + fonttools + brotli
#   python -m pip install fonttools brotli
# 韩文字体源（Noto Serif KR，OFL 协议）在 .tools/fonts/NotoSerifKR-Korean-*.woff2，
# 第一次用需要重新下载（见 scripts/gen-font-shards.py 顶部注释 / 数据源索引）。

$ErrorActionPreference = 'Stop'
$root = Split-Path -Parent $PSScriptRoot
$fontDir = Join-Path $root '.tools\fonts'
$outDir = Join-Path $root 'public\fonts'
$py = 'C:\Users\NN\miniconda3\python.exe'

if (-not (Test-Path $py)) { throw "找不到 miniconda python：$py" }
& $py -c "import fontTools, brotli" 2>$null
if ($LASTEXITCODE -ne 0) { throw '缺少依赖，请先执行: python -m pip install fonttools brotli' }

# 1) 从 dist 生成分片字符集
& $py (Join-Path $root 'scripts\gen-font-shards.py')
if ($LASTEXITCODE -ne 0) { throw '生成分片字符集失败（dist 是否存在？）' }

# 1b) 2026-12-17：按页收集 Bold 实际用字（Playwright + 本机 Chrome），再生成一次分片表写入 boldRange
& $py (Join-Path $root 'scripts\collect-bold-chars.py')
if ($LASTEXITCODE -ne 0) { throw '收集 Bold 字符集失败（需要 Playwright + 本机 Chrome）' }
& $py (Join-Path $root 'scripts\gen-font-shards.py')
if ($LASTEXITCODE -ne 0) { throw '生成分片字符集（boldRange）失败' }

New-Item -ItemType Directory -Path $outDir -Force | Out-Null

# 2) 子集化：源可以是 .otf 或 .woff2
$jobs = @(
	@{ src = 'SourceHanSerifCN-Regular.otf'; text = 'chars-han.txt';         out = 'SourceHanSerifCN-Han-Regular.woff2' },
	@{ src = 'SourceHanSerifCN-Bold.otf';    text = 'chars-han.txt';         out = 'SourceHanSerifCN-Han-Bold.woff2' },
	@{ src = 'SourceHanSerifCN-Regular.otf'; text = 'chars-nav.txt';         out = 'SourceHanSerifCN-Nav-Regular.woff2' },
	@{ src = 'SourceHanSerifCN-Bold.otf';    text = 'chars-nav.txt';         out = 'SourceHanSerifCN-Nav-Bold.woff2' },
	@{ src = 'SourceHanSerifCN-Regular.otf'; text = 'chars-latin.txt';       out = 'SourceHanSerifCN-Latin-Regular.woff2' },
	@{ src = 'SourceHanSerifCN-Bold.otf';    text = 'chars-latin.txt';       out = 'SourceHanSerifCN-Latin-Bold.woff2' },
	@{ src = 'NotoSerifKR-Korean-400.woff2'; text = 'chars-hangul.txt';      out = 'SourceHanSerifKR-Hangul-Regular.woff2' },
	@{ src = 'NotoSerifKR-Korean-700.woff2'; text = 'chars-hangul.txt';      out = 'SourceHanSerifKR-Hangul-Bold.woff2' },
	@{ src = 'NotoSerifKR-Korean-400.woff2'; text = 'chars-hangul-nav.txt';  out = 'SourceHanSerifKR-Nav-Regular.woff2' },
	@{ src = 'NotoSerifKR-Korean-700.woff2'; text = 'chars-hangul-nav.txt';  out = 'SourceHanSerifKR-Nav-Bold.woff2' },
	# 2026-12-18：顶部搜索「矿物直达」用（只在 .mineral-search 中作为首选字体，按需下载）
	@{ src = 'SourceHanSerifCN-Regular.otf'; text = 'chars-mineral.txt';      out = 'SourceHanSerifCN-Mineral-Regular.woff2' }
)

foreach ($j in $jobs) {
	$src = Join-Path $fontDir $j.src
	$txt = Join-Path $fontDir $j.text
	$dst = Join-Path $outDir $j.out
	if (-not (Test-Path $src)) { throw "缺少源字体 $src" }
	if (-not (Test-Path $txt)) { throw "缺少字符集 $txt" }
	& $py -m fontTools.subset $src --text-file="$txt" --flavor=woff2 --output-file="$dst" --layout-features='*' --name-IDs='*' --no-hinting
	if ($LASTEXITCODE -ne 0) { throw "子集化失败：$($j.out)" }
	$kb = [math]::Round((Get-Item $dst).Length / 1KB, 1)
	Write-Host ("  {0,-36} {1,8} KB" -f $j.out, $kb)
}

# 3) 按页分片（zh-CN / zh-Hant / ja 每页一个 Regular + Bold；2026-12-15 加）
& $py (Join-Path $root 'scripts\build-font-pages.py')
if ($LASTEXITCODE -ne 0) { throw '按页分片子集化失败' }

Write-Host ''
Write-Host '完成。重新构建后生效。'
