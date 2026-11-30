@echo off
chcp 65001 >nul
title Quick-Start Workspace Components

:: ==============================================================================
:: Auto-elevate to Administrator privileges (UAC Elevation)
:: ==============================================================================
net session >nul 2>&1
if %errorlevel% neq 0 (
    set "BAT_SELF=%~f0"
    powershell -NoProfile -ExecutionPolicy Bypass -Command "Start-Process -FilePath $env:BAT_SELF -Verb RunAs"
    if errorlevel 1 (
        echo [ERROR] Administrator privilege elevation was denied or failed. Please right-click and run as Administrator.
        pause
    )
    exit /b
)

cd /d "%~dp0"

:: Resolve Hotkey-R root directory dynamically (parent folder -> Desktop fallback)
set "BASE_DIR=%~dp0"
if "%BASE_DIR:~-1%"=="\" set "BASE_DIR=%BASE_DIR:~0,-1%"
if not exist "%BASE_DIR%\Hotkey-R.ahk" (
    for %%I in ("%BASE_DIR%\..") do (
        if exist "%%~fI\Hotkey-R.ahk" set "BASE_DIR=%%~fI"
    )
)
if not exist "%BASE_DIR%\Hotkey-R.ahk" (
    if exist "%USERPROFILE%\Desktop\Hotkey-R" (
        set "BASE_DIR=%USERPROFILE%\Desktop\Hotkey-R"
    )
)

set /a OK_COUNT=0
set /a ERR_COUNT=0
set /a WARN_COUNT=0

:: Create lightweight high-precision millisecond sleep helper (WSH)
set "SLEEP_VBS=%TEMP%\qs_sleep_%RANDOM%_%RANDOM%.vbs"
> "%SLEEP_VBS%" echo If WScript.Arguments.Count ^> 0 Then WScript.Sleep CLng(WScript.Arguments(0))

:: Detect global pythonw.exe once as baseline
set "GLOBAL_PYW="
for /f "delims=" %%P in ('where pythonw 2^>nul') do (
    if not defined GLOBAL_PYW set "GLOBAL_PYW=%%P"
)

echo ============================================================================
echo   Starting Workspace Components (11 Tasks - Async Staggered +200ms Step)
echo   Root Directory: "%BASE_DIR%"
echo ============================================================================

:: 1. run-Python-global (0ms)
call :LAUNCH_VBS 1 0 "run-Python-global" "%BASE_DIR%\English-Learning\translator\replace" "%BASE_DIR%\English-Learning\translator\replace\run-Python-global.vbs"

:: 2. run_translator_cn (200ms)
call :LAUNCH_VBS 2 200 "run_translator_cn" "%BASE_DIR%\English-Learning\translator\translator-cn" "%BASE_DIR%\English-Learning\translator\translator-cn\run_translator_cn.vbs"

:: 3. run_translator_en (400ms)
call :LAUNCH_VBS 3 400 "run_translator_en" "%BASE_DIR%\English-Learning\translator\translator-en" "%BASE_DIR%\English-Learning\translator\translator-en\run_translator_en.vbs"

:: 4. KokoroTTS run.vbs (600ms)
call :LAUNCH_VBS 4 600 "KokoroTTS run.vbs" "C:\Users\raymond\Desktop\KokoroTTS" "C:\Users\raymond\Desktop\KokoroTTS\run.vbs"

:: 5. kill_windows_security_center (800ms)
call :LAUNCH_BAT 5 800 "kill_windows_security_center" "%BASE_DIR%\.bat" "%BASE_DIR%\.bat\kill_windows_security_center.bat"

:: 6. notification_server (1000ms)
call :LAUNCH_PY 6 1000 "notification_server" "%BASE_DIR%\Z-Modules" "notification_server.py"

:: 7. pinned_cluster_server (1200ms)
call :LAUNCH_PY 7 1200 "pinned_cluster_server" "%BASE_DIR%\Z-Modules" "pinned_cluster_server.py"

:: 8. window_list_server (1400ms)
call :LAUNCH_PY 8 1400 "window_list_server" "%BASE_DIR%\Z-Modules" "window_list_server.py"

:: 9. prompt_server (1600ms)
call :LAUNCH_PY 9 1600 "prompt_server" "%BASE_DIR%\Z-Python\AI\prompt-manager" "prompt_server.py"

:: 10. Hotkey-R (1800ms)
call :LAUNCH_AHK 10 1800 "Hotkey-R" "%BASE_DIR%" "%BASE_DIR%\Hotkey-R.ahk"

:: 11. Google-Lens run.vbs (2000ms)
call :LAUNCH_VBS 11 2000 "Google-Lens run.vbs" "%BASE_DIR%\English-Learning\image\Google-Lens" "%BASE_DIR%\English-Learning\image\Google-Lens\run.vbs"

:: Clean up temporary sleep helper
if exist "%SLEEP_VBS%" del /f /q "%SLEEP_VBS%" >nul 2>&1

echo ============================================================================
echo   Summary: Succeeded %OK_COUNT%/11 ^| Errors %ERR_COUNT% ^| Warnings %WARN_COUNT%
if %ERR_COUNT% gtr 0 (
    echo   [ALERT] %ERR_COUNT% task(s) encountered errors. Check [ERROR] logs above.
)
echo ============================================================================
echo   Console kept open with full execution log.
echo   Click the top-right X or press any key to exit...
pause >nul
exit /b

:: ==============================================================================
:: Helper Subroutines
:: ==============================================================================

:SLEEP_MS
set "WAIT_MS=%~1"
if exist "%SLEEP_VBS%" (
    cscript.exe //nologo "%SLEEP_VBS%" %WAIT_MS% >nul 2>&1
    if not errorlevel 1 goto :eof
)
powershell -NoProfile -ExecutionPolicy Bypass -Command "Start-Sleep -Milliseconds %WAIT_MS%" >nul 2>&1
goto :eof

:LAUNCH_VBS
set "STEP_NUM=%~1"
set "DELAY_MS=%~2"
set "TASK_NAME=%~3"
set "WORK_DIR=%~4"
set "TARGET_FILE=%~5"

if %DELAY_MS% gtr 0 call :SLEEP_MS %DELAY_MS%
echo [%STEP_NUM%/11] [+%DELAY_MS%ms] Launching %TASK_NAME% [Async] ...

if not exist "%TARGET_FILE%" (
    echo     [ERROR] Target file not found: "%TARGET_FILE%"
    set /a ERR_COUNT+=1
    goto :eof
)
if not exist "%WORK_DIR%" (
    echo     [WARN] Working directory missing, using fallback: "%BASE_DIR%"
    set /a WARN_COUNT+=1
    set "WORK_DIR=%BASE_DIR%"
)
start "" /d "%WORK_DIR%" wscript.exe //nologo "%TARGET_FILE%"
set "LAST_ERR=%errorlevel%"
if not "%LAST_ERR%"=="0" (
    echo     [ERROR] Failed to launch "%TASK_NAME%" ^(ErrorLevel: %LAST_ERR%^)
    set /a ERR_COUNT+=1
) else (
    set /a OK_COUNT+=1
)
goto :eof

:LAUNCH_BAT
set "STEP_NUM=%~1"
set "DELAY_MS=%~2"
set "TASK_NAME=%~3"
set "WORK_DIR=%~4"
set "TARGET_FILE=%~5"

if %DELAY_MS% gtr 0 call :SLEEP_MS %DELAY_MS%
echo [%STEP_NUM%/11] [+%DELAY_MS%ms] Launching %TASK_NAME% [Async] ...

if not exist "%TARGET_FILE%" (
    echo     [ERROR] Target file not found: "%TARGET_FILE%"
    set /a ERR_COUNT+=1
    goto :eof
)
if not exist "%WORK_DIR%" (
    echo     [WARN] Working directory missing, using fallback: "%BASE_DIR%"
    set /a WARN_COUNT+=1
    set "WORK_DIR=%BASE_DIR%"
)
start "" /min /d "%WORK_DIR%" cmd.exe /c ""%TARGET_FILE%""
set "LAST_ERR=%errorlevel%"
if not "%LAST_ERR%"=="0" (
    echo     [ERROR] Failed to launch "%TASK_NAME%" ^(ErrorLevel: %LAST_ERR%^)
    set /a ERR_COUNT+=1
) else (
    set /a OK_COUNT+=1
)
goto :eof

:LAUNCH_PY
set "STEP_NUM=%~1"
set "DELAY_MS=%~2"
set "TASK_NAME=%~3"
set "WORK_DIR=%~4"
set "SCRIPT_NAME=%~5"
set "TARGET_FILE=%WORK_DIR%\%SCRIPT_NAME%"

if %DELAY_MS% gtr 0 call :SLEEP_MS %DELAY_MS%
echo [%STEP_NUM%/11] [+%DELAY_MS%ms] Launching %TASK_NAME% [Async] ...

if not exist "%TARGET_FILE%" (
    echo     [ERROR] Target script not found: "%TARGET_FILE%"
    set /a ERR_COUNT+=1
    goto :eof
)
if not exist "%WORK_DIR%" (
    echo     [WARN] Working directory missing, using fallback: "%BASE_DIR%"
    set /a WARN_COUNT+=1
    set "WORK_DIR=%BASE_DIR%"
)

set "PYW_EXE="
if exist "%WORK_DIR%\venv\Scripts\pythonw.exe" set "PYW_EXE=%WORK_DIR%\venv\Scripts\pythonw.exe"
if not defined PYW_EXE if exist "%BASE_DIR%\venv\Scripts\pythonw.exe" set "PYW_EXE=%BASE_DIR%\venv\Scripts\pythonw.exe"
if not defined PYW_EXE if exist "%BASE_DIR%\.venv\Scripts\pythonw.exe" set "PYW_EXE=%BASE_DIR%\.venv\Scripts\pythonw.exe"
if not defined PYW_EXE if defined GLOBAL_PYW set "PYW_EXE=%GLOBAL_PYW%"

if not defined PYW_EXE (
    echo     [ERROR] pythonw.exe not found in venv or system PATH. Cannot start "%SCRIPT_NAME%".
    set /a ERR_COUNT+=1
    goto :eof
)

start "" /d "%WORK_DIR%" "%PYW_EXE%" "%SCRIPT_NAME%"
set "LAST_ERR=%errorlevel%"
if not "%LAST_ERR%"=="0" (
    echo     [ERROR] Failed to launch "%TASK_NAME%" ^(ErrorLevel: %LAST_ERR%^)
    set /a ERR_COUNT+=1
) else (
    set /a OK_COUNT+=1
)
goto :eof

:LAUNCH_AHK
set "STEP_NUM=%~1"
set "DELAY_MS=%~2"
set "TASK_NAME=%~3"
set "WORK_DIR=%~4"
set "TARGET_FILE=%~5"

if %DELAY_MS% gtr 0 call :SLEEP_MS %DELAY_MS%
echo [%STEP_NUM%/11] [+%DELAY_MS%ms] Launching %TASK_NAME% [Async] ...

if not exist "%TARGET_FILE%" (
    echo     [ERROR] Target script not found: "%TARGET_FILE%"
    set /a ERR_COUNT+=1
    goto :eof
)
if not exist "%WORK_DIR%" (
    echo     [WARN] Working directory missing, using fallback: "%BASE_DIR%"
    set /a WARN_COUNT+=1
    set "WORK_DIR=%BASE_DIR%"
)
start "" /d "%WORK_DIR%" "%TARGET_FILE%"
set "LAST_ERR=%errorlevel%"
if not "%LAST_ERR%"=="0" (
    echo     [ERROR] Failed to launch "%TASK_NAME%" ^(ErrorLevel: %LAST_ERR%^)
    set /a ERR_COUNT+=1
) else (
    set /a OK_COUNT+=1
)
goto :eof