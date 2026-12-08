# Khoi phuc lich su tro chuyen Claude Code tren may moi, sau khi clone repo PRIVATE.
# Cach chay (tu thu muc goc repo):  powershell -ExecutionPolicy Bypass -File tools\claude_history_restore.ps1
# Sau do mo terminal o thu muc goc repo va chay:  claude --resume   (chon phien can mo lai)

$repo = Split-Path -Parent $PSScriptRoot
$saved = Join-Path $repo "claude_history\projects"
if (-not (Test-Path $saved)) { Write-Error "Khong co thu muc claude_history. Ban dang o repo public? Hay clone repo private."; exit 1 }

# Thu muc dich duoc tinh theo duong dan clone tren may nay (co the khac may cu)
$encoded = ($repo -replace '[^A-Za-z0-9]', '-')
$dst = Join-Path $env:USERPROFILE ".claude\projects\$encoded"
New-Item -ItemType Directory -Force $dst | Out-Null

# Gop lich su cua moi thu muc da luu (thuong chi co mot) vao thu muc dich
Get-ChildItem $saved -Directory | ForEach-Object {
    robocopy $_.FullName $dst /E /XO /NFL /NDL /NJH /NJS /NP | Out-Null
    Write-Host "Da khoi phuc $($_.Name) -> $dst"
}
Write-Host "Xong. Chay 'claude --resume' trong thu muc $repo de mo lai cuoc tro chuyen."
