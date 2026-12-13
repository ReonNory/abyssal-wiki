# 重新生成字体子集
#
# 什么时候要跑：
#   新增页面 / 数据里出现了之前没用过的汉字时，那些字会掉回系统宋体（可能显示不一致）。
#   跑一次这个脚本就能把它们补进 woff2。
#
# 用法：
#   pwsh -File scripts/build-fonts.ps1
#
# 前置：需要 Python 3 + fonttools + brotli
#   python -m pip install fonttools brotli

$ErrorActionPreference = 'Stop'
$root = Split-Path -Parent $PSScriptRoot
$fontDir = Join-Path $root '.tools\fonts'
$outDir = Join-Path $root 'public\fonts'
$charsFile = Join-Path $fontDir 'chars.txt'

# 找一个可用的 python
$py = $null
foreach ($cand in @(
	(Get-Command python -ErrorAction SilentlyContinue | Select-Object -First 1).Source,
	(Get-Command py -ErrorAction SilentlyContinue | Select-Object -First 1).Source,
	'C:\Users\NN\.dsh\dsh-runtimes\dsh-primary-runtime\dependencies\python\python.exe'
)) {
	if ($cand -and (Test-Path $cand)) { $py = $cand; break }
}
if (-not $py) { throw '找不到 Python，请先安装 Python 3' }
Write-Host "使用 Python: $py"

# 检查 fonttools
& $py -c "import fontTools, brotli" 2>$null
if ($LASTEXITCODE -ne 0) {
	throw '缺少依赖，请先执行: python -m pip install fonttools brotli'
}

if (-not (Test-Path $charsFile)) {
	throw "找不到字符集文件 $charsFile —— 请先确认 .tools/fonts/SourceHanSerifCN-*.otf 存在，并运行 scripts/collect-chars.py"
}

New-Item -ItemType Directory -Path $outDir -Force | Out-Null

# 1) 重新收集字符
& $py (Join-Path $root 'scripts\collect-chars.py')

# 2) 子集化
foreach ($w in @('Regular', 'Bold')) {
	$src = Join-Path $fontDir "SourceHanSerifCN-$w.otf"
	$dst = Join-Path $outDir "SourceHanSerifCN-$w.woff2"
	if (-not (Test-Path $src)) { throw "缺少源字体 $src" }
	& $py -m fontTools.subset $src --text-file="$charsFile" --flavor=woff2 --output-file=$dst --layout-features='*' --name-IDs='*' --no-hinting
	$kb = [math]::Round((Get-Item $dst).Length / 1KB, 1)
	Write-Host "  $w.woff2  $kb KB"
}

Write-Host ''
Write-Host '完成。重新构建后生效。'
