# Chep lich su tro chuyen Claude Code cua project nay vao thu muc claude_history/ cua repo.
# Chi commit thu muc nay len repo PRIVATE (branch private), khong dua len repo public.
# Cach chay (tu thu muc goc repo):  powershell -ExecutionPolicy Bypass -File tools\claude_history_sync.ps1

$repo = Split-Path -Parent $PSScriptRoot
# Claude Code dat ten thu muc phien theo duong dan project: moi ky tu khong phai chu/so thanh '-'
$encoded = ($repo -replace '[^A-Za-z0-9]', '-')
$src = Join-Path $env:USERPROFILE ".claude\projects\$encoded"
$dst = Join-Path $repo "claude_history\projects\$encoded"

if (-not (Test-Path $src)) { Write-Error "Khong tim thay lich su: $src"; exit 1 }
New-Item -ItemType Directory -Force $dst | Out-Null
robocopy $src $dst /E /NFL /NDL /NJH /NJS /NP | Out-Null
Write-Host "Da chep lich su tu $src"
Write-Host "            sang $dst"
