@echo off
setlocal

REM Resolve Hotkey-R root directory (two levels up from this script)
for %%I in ("%~dp0..\..") do set "ROOT_DIR=%%~fI"

powershell -NoProfile -ExecutionPolicy Bypass -Command "$root = $env:ROOT_DIR; $ws = New-Object -ComObject WScript.Shell; $items = @(@{L='all-AHKs-pack.lnk';T='Z-Resources\shortcuts\for-ahk\all-AHKs-pack.py'},@{L='git-discard.lnk';T='.git-command\git-discard\git-discard.bat'},@{L='git-pull.lnk';T='.git-command\git-pull'},@{L='git-push.lnk';T='.git-command\git-push\git-push.bat'},@{L='Hotkey-R-reload.lnk';T='.bat\start-with-windows.bat'},@{L='photo.lnk';T='Z-Resources\photo'},@{L='prompts.lnk';T='Z-Resources\prompts'},@{L='shortcuts.lnk';T='Z-Resources\shortcuts'}); foreach ($i in $items) { $lnk = Join-Path $root $i.L; $tgt = Join-Path $root $i.T; $sc = $ws.CreateShortcut($lnk); $sc.TargetPath = $tgt; $sc.WorkingDirectory = if (Test-Path $tgt -PathType Container) { $tgt } else { Split-Path $tgt -Parent }; $sc.Save(); Write-Host ('[OK] ' + $i.L) }"

echo.
echo Done. Shortcuts created in: %ROOT_DIR%
pause