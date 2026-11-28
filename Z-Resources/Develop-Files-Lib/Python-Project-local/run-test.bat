@echo off
chcp 65001 >nul
cd /d "%~dp0"
setlocal enabledelayedexpansion

:: 1. 优先定位同级 Python 文件夹中的 python.exe
set "PY_EXE="
if exist "%~dp0Python\python.exe" (
    set "PY_EXE=%~dp0Python\python.exe"
) else if exist "%~dp0python\python.exe" (
    set "PY_EXE=%~dp0python\python.exe"
) else (
    echo ========================================================
    echo [错误] 未在当前目录下找到 Python 文件夹或 python.exe！
    echo 目标路径: %~dp0Python\python.exe
    echo ========================================================
    pause
    exit /b
)

:: 2. 注入便携离线缓存与环境变量
set "HF_HOME=%~dp0cache\huggingface"
set "TORCH_HOME=%~dp0cache\torch"
set "TEMP=%~dp0cache\temp"
set "TMP=%~dp0cache\temp"
if not exist "%~dp0cache\temp" mkdir "%~dp0cache\temp"

set "PHONEMIZER_ESPEAK_PATH=%~dp0espeak-ng"
set "PATH=%~dp0espeak-ng;%~dp0Python;%~dp0Python\Scripts;%~dp0python;%~dp0python\Scripts;%PATH%"

:: 3. 统计根目录下的 .py 文件（排除子目录）
set "py_count=0"
for %%f in (*.py) do (
    set /a py_count+=1
    set "target_py=%%f"
)

if !py_count! equ 0 (
    echo ========================================================
    echo [错误] 当前目录下未找到任何 .py 文件！
    echo ========================================================
    pause
    exit /b
)

if !py_count! equ 1 (
    echo ========================================================
    echo [解释器] !PY_EXE!
    echo [单脚本] !target_py!
    echo [运行中] 正在启动 Python 脚本...
    echo ========================================================
    "!PY_EXE!" "%~dp0!target_py!"
    if errorlevel 1 (
        echo.
        echo [提示] 脚本运行异常终止，已保留控制台窗口。
        pause
    )
    exit /b
)

:: 4. 两个及以上脚本：启动 PowerShell 弹出交互选择菜单
powershell.exe -NoProfile -ExecutionPolicy Bypass -Command ^
    "$files = Get-ChildItem -Path . -Filter '*.py' -File; " ^
    "Write-Host '========================================================' -ForegroundColor Cyan; " ^
    "Write-Host ('检测到根目录下存在 ' + $files.Count + ' 个 Python 脚本，请选择：') -ForegroundColor Yellow; " ^
    "Write-Host '========================================================' -ForegroundColor Cyan; " ^
    "for ($i=0; $i -lt $files.Count; $i++) { Write-Host ('  [' + ($i+1) + '] ' + $files[$i].Name) -ForegroundColor Green }; " ^
    "Write-Host '========================================================' -ForegroundColor Cyan; " ^
    "do { " ^
    "  $c = Read-Host ('请输入要运行的脚本序号 (1-' + $files.Count + ')'); " ^
    "  if ($c -match '^\d+$' -and [int]$c -ge 1 -and [int]$c -le $files.Count) { " ^
    "    $sel = $files[[int]$c - 1].FullName; break; " ^
    "  } else { Write-Host '输入序号无效，请重新输入！' -ForegroundColor Red; } " ^
    "} while ($true); " ^
    "Write-Host ''; Write-Host ('[运行中] 正在启动: ' + $sel) -ForegroundColor Cyan; " ^
    "& '!PY_EXE!' $sel; " ^
    "if ($LASTEXITCODE -ne 0) { Write-Host ''; Write-Host '[提示] 脚本运行异常终止。' -ForegroundColor Red; Pause; }"