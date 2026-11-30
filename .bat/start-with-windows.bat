@echo off
@echo off
chcp 65001 >nul
title Quick-Start Workspace Components

set "ARG_FLAG=%~1"

:: ==============================================================================
:: Auto-elevate to Administrator privileges (Flat goto avoids CMD parenthesis bugs)
:: ==============================================================================
net session >nul 2>&1
if %errorlevel% equ 0 goto :IS_ADMIN

set "ELEVATE_VBS=%TEMP%\hk_elevate_%RANDOM%_%RANDOM%.vbs"
> "%ELEVATE_VBS%" echo CreateObject("Shell.Application").ShellExecute "%~f0", "%ARG_FLAG%", "%~dp0", "runas", 1
wscript.exe //nologo "%ELEVATE_VBS%"
del /f /q "%ELEVATE_VBS%" >nul 2>&1
exit /b

:IS_ADMIN
cd /d "%~dp0"

:: ==============================================================================
:: 10-Second Rate-Limit Guard (Shared across AHK, f12_guard.exe, and direct runs)
:: ==============================================================================
if /i "%ARG_FLAG%"=="--locked" goto :SKIP_LOCK_CHECK

if exist "%~dp0f12_guard.exe" (
    "%~dp0f12_guard.exe" --check-lock
    if errorlevel 1 (
        echo [INFO] start-with-windows.bat was already triggered within the last 10s. Skipping duplicate run.
        exit /b 0
    )
    goto :SKIP_LOCK_CHECK
)

set "LOCK_FILE=%TEMP%\HotkeyR_StartWithWindows.lock"
set "LOCK_VBS=%TEMP%\hk_lock_%RANDOM%_%RANDOM%.vbs"
> "%LOCK_VBS%" echo Set fso = CreateObject("Scripting.FileSystemObject")
>> "%LOCK_VBS%" echo lockPath = WScript.Arguments(0)
>> "%LOCK_VBS%" echo If fso.FileExists(lockPath) Then
>> "%LOCK_VBS%" echo     Set f = fso.GetFile(lockPath)
>> "%LOCK_VBS%" echo     If Abs(DateDiff("s", f.DateLastModified, Now)) ^< 10 Then WScript.Quit 1
>> "%LOCK_VBS%" echo End If
>> "%LOCK_VBS%" echo Set ts = fso.CreateTextFile(lockPath, True)
>> "%LOCK_VBS%" echo ts.Write "0"
>> "%LOCK_VBS%" echo ts.Close
>> "%LOCK_VBS%" echo WScript.Quit 0

cscript.exe //nologo "%LOCK_VBS%" "%LOCK_FILE%"
set "LOCK_BUSY=%errorlevel%"
del /f /q "%LOCK_VBS%" >nul 2>&1
if "%LOCK_BUSY%"=="1" (
    echo [INFO] start-with-windows.bat was already triggered within the last 10s. Skipping duplicate run.
    exit /b 0
)

:SKIP_LOCK_CHECK

:: ==============================================================================
:: Resolve Hotkey-R root directory dynamically (parent folder -> Desktop fallback)
:: ==============================================================================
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

:: Create silent WSH helper for millisecond sleep and hidden batch execution
set "HELPER_VBS=%TEMP%\qs_helper_%RANDOM%_%RANDOM%.vbs"
> "%HELPER_VBS%" echo If WScript.Arguments.Count ^>= 2 Then
>> "%HELPER_VBS%" echo     If WScript.Arguments(0) = "sleep" Then
>> "%HELPER_VBS%" echo         WScript.Sleep CLng(WScript.Arguments(1))
>> "%HELPER_VBS%" echo     ElseIf WScript.Arguments(0) = "runbat" Then
>> "%HELPER_VBS%" echo         Set sh = CreateObject("WScript.Shell")
>> "%HELPER_VBS%" echo         If WScript.Arguments.Count ^>= 3 Then sh.CurrentDirectory = WScript.Arguments(2)
>> "%HELPER_VBS%" echo         sh.Run Chr(34) ^& WScript.Arguments(1) ^& Chr(34), 0, False
>> "%HELPER_VBS%" echo     End If
>> "%HELPER_VBS%" echo End If

:: Detect global pythonw.exe once as baseline
set "GLOBAL_PYW="
for /f "delims=" %%P in ('where pythonw 2^>nul') do (
    if not defined GLOBAL_PYW set "GLOBAL_PYW=%%P"
)

:: Detect built-in Windows C# compiler (csc.exe) for f12_guard.exe auto-build
set "CSC_EXE="
if exist "%WINDIR%\Microsoft.NET\Framework64\v4.0.30319\csc.exe" (
    set "CSC_EXE=%WINDIR%\Microsoft.NET\Framework64\v4.0.30319\csc.exe"
) else if exist "%WINDIR%\Microsoft.NET\Framework\v4.0.30319\csc.exe" (
    set "CSC_EXE=%WINDIR%\Microsoft.NET\Framework\v4.0.30319\csc.exe"
)

echo ============================================================================
echo   Starting Workspace Components (12 Tasks - Async Staggered +200ms Step)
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

:: 5. kill_windows_security_center (800ms - hidden execution, zero popup terminal)
call :LAUNCH_BAT_HIDDEN 5 800 "kill_windows_security_center" "%BASE_DIR%\.bat" "%BASE_DIR%\.bat\kill_windows_security_center.bat"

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

:: 12. f12_guard.exe native F12 4x listener (2200ms - auto-compiles from f12_guard.cs if needed)
call :LAUNCH_F12_GUARD 12 2200 "f12_guard.exe" "%BASE_DIR%\.bat" "%BASE_DIR%\.bat\f12_guard.cs" "%BASE_DIR%\.bat\f12_guard.exe"

:: Clean up temporary helper script
if exist "%HELPER_VBS%" del /f /q "%HELPER_VBS%" >nul 2>&1

echo ============================================================================
echo   Summary: Succeeded %OK_COUNT%/12 ^| Errors %ERR_COUNT% ^| Warnings %WARN_COUNT%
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
if exist "%HELPER_VBS%" (
    cscript.exe //nologo "%HELPER_VBS%" sleep %WAIT_MS% >nul 2>&1
    if not errorlevel 1 goto :eof
)
ping -n 1 -w %WAIT_MS% 127.0.0.1 >nul 2>&1
goto :eof

:LAUNCH_VBS
set "STEP_NUM=%~1"
set "DELAY_MS=%~2"
set "TASK_NAME=%~3"
set "WORK_DIR=%~4"
set "TARGET_FILE=%~5"

if %DELAY_MS% gtr 0 call :SLEEP_MS %DELAY_MS%
echo [%STEP_NUM%/12] [+%DELAY_MS%ms] Launching %TASK_NAME% [Async] ...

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

:LAUNCH_BAT_HIDDEN
set "STEP_NUM=%~1"
set "DELAY_MS=%~2"
set "TASK_NAME=%~3"
set "WORK_DIR=%~4"
set "TARGET_FILE=%~5"

if %DELAY_MS% gtr 0 call :SLEEP_MS %DELAY_MS%
echo [%STEP_NUM%/12] [+%DELAY_MS%ms] Launching %TASK_NAME% [Async Hidden] ...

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
cscript.exe //nologo "%HELPER_VBS%" runbat "%TARGET_FILE%" "%WORK_DIR%" >nul 2>&1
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
echo [%STEP_NUM%/12] [+%DELAY_MS%ms] Launching %TASK_NAME% [Async] ...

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
echo [%STEP_NUM%/12] [+%DELAY_MS%ms] Launching %TASK_NAME% [Async] ...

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

:LAUNCH_F12_GUARD
set "STEP_NUM=%~1"
set "DELAY_MS=%~2"
set "TASK_NAME=%~3"
set "WORK_DIR=%~4"
set "CS_FILE=%~5"
set "EXE_FILE=%~6"

if %DELAY_MS% gtr 0 call :SLEEP_MS %DELAY_MS%
echo [%STEP_NUM%/12] [+%DELAY_MS%ms] Launching %TASK_NAME% [Async] ...

if not exist "%WORK_DIR%" (
    echo     [WARN] Working directory missing, using fallback: "%BASE_DIR%"
    set /a WARN_COUNT+=1
    set "WORK_DIR=%BASE_DIR%"
)

set "NEED_BUILD=0"
if not exist "%EXE_FILE%" (
    set "NEED_BUILD=1"
) else if exist "%CS_FILE%" (
    xcopy /L /D /Y "%CS_FILE%" "%EXE_FILE%" 2>nul | findstr /i "f12_guard.cs" >nul
    if not errorlevel 1 set "NEED_BUILD=1"
)

if "%NEED_BUILD%"=="1" (
    if not exist "%CS_FILE%" (
        echo     [ERROR] Source file not found to compile: "%CS_FILE%"
        set /a ERR_COUNT+=1
        goto :eof
    )
    if not defined CSC_EXE (
        echo     [ERROR] Built-in .NET compiler csc.exe not found. Cannot build "%EXE_FILE%".
        set /a ERR_COUNT+=1
        goto :eof
    )
    echo     [INFO] Compiling f12_guard.cs into native winexe...
    taskkill /f /im f12_guard.exe >nul 2>&1
    "%CSC_EXE%" /nologo /optimize+ /target:winexe /out:"%EXE_FILE%" "%CS_FILE%"
    if errorlevel 1 (
        echo     [ERROR] Compilation failed for "%CS_FILE%".
        set /a ERR_COUNT+=1
        goto :eof
    )
)

start "" /d "%WORK_DIR%" "%EXE_FILE%"
set "LAST_ERR=%errorlevel%"
if not "%LAST_ERR%"=="0" (
    echo     [ERROR] Failed to launch "%TASK_NAME%" ^(ErrorLevel: %LAST_ERR%^)
    set /a ERR_COUNT+=1
) else (
    set /a OK_COUNT+=1
)
goto :eof