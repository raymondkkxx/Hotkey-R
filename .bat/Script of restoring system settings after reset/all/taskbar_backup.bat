@echo off
setlocal enabledelayedexpansion
chcp 65001 >nul
title Windows 11 Taskbar Configuration Tool
color 0F

echo ======================================================
echo       Applying Taskbar Settings from Screenshot...
echo ======================================================
echo.

set ERR_COUNT=0

:: 1. Taskbar items: Search -> Hide (0)
reg add "HKCU\Software\Microsoft\Windows\CurrentVersion\Search" /v "SearchboxTaskbarMode" /t REG_DWORD /d 0 /f >nul 2>&1
call :CheckResult "1. Hide Search box (Search: Hide)"

:: 2. Taskbar items: Task view -> Off (0)
reg add "HKCU\Software\Microsoft\Windows\CurrentVersion\Explorer\Advanced" /v "ShowTaskViewButton" /t REG_DWORD /d 0 /f >nul 2>&1
call :CheckResult "2. Turn off Task view"

:: 3. Taskbar items: Widgets -> Off (0)
reg add "HKCU\Software\Microsoft\Windows\CurrentVersion\Explorer\Advanced" /v "TaskbarDa" /t REG_DWORD /d 0 /f >nul 2>&1
call :CheckResult "3. Turn off Widgets"

:: 4. Taskbar items: Resume -> Off (0)
reg add "HKCU\Software\Microsoft\Windows\CurrentVersion\Explorer\Advanced" /v "ShowResumeButton" /t REG_DWORD /d 0 /f >nul 2>&1
call :CheckResult "4. Turn off Resume app recommendations"

:: 5. System tray icons: Pen Menu -> Off (0)
reg add "HKCU\Software\Microsoft\Windows\CurrentVersion\PenWorkspace" /v "PenWorkspaceButtonDesiredVisibility" /t REG_DWORD /d 0 /f >nul 2>&1
call :CheckResult "5. Turn off Pen menu"

:: 6. System tray icons: Touch keyboard -> When no keyboard attached (1)
reg add "HKCU\Software\Microsoft\TabletTip\1.7" /v "TipbandDesiredVisibility" /t REG_DWORD /d 1 /f >nul 2>&1
call :CheckResult "6. Set Touch keyboard to 'When no keyboard attached'"

:: 7. Taskbar behaviors: Taskbar position -> Top (1)
reg add "HKCU\Software\Microsoft\Windows\CurrentVersion\Explorer\Advanced" /v "TaskbarLocation" /t REG_DWORD /d 1 /f >nul 2>&1
call :CheckResult "7. Set Taskbar position to Top"

:: 8. Taskbar behaviors: Taskbar icon alignment -> Center (1)
reg add "HKCU\Software\Microsoft\Windows\CurrentVersion\Explorer\Advanced" /v "TaskbarAl" /t REG_DWORD /d 1 /f >nul 2>&1
call :CheckResult "8. Set Taskbar icon alignment to Center"

:: 9. Taskbar behaviors: Taskbar size -> Small (0)
reg add "HKCU\Software\Microsoft\Windows\CurrentVersion\Explorer\Advanced" /v "TaskbarSi" /t REG_DWORD /d 0 /f >nul 2>&1
call :CheckResult "9. Set Taskbar size to Small"

:: 10. Taskbar behaviors: Show badges on taskbar apps -> Off (0)
reg add "HKCU\Software\Microsoft\Windows\CurrentVersion\Explorer\Advanced" /v "TaskbarBadges" /t REG_DWORD /d 0 /f >nul 2>&1
call :CheckResult "10. Disable taskbar app badges"

:: 11. Taskbar behaviors: Show flashing on taskbar apps -> Off (0)
reg add "HKCU\Software\Microsoft\Windows\CurrentVersion\Explorer\Advanced" /v "TaskbarFlashing" /t REG_DWORD /d 0 /f >nul 2>&1
call :CheckResult "11. Disable flashing on taskbar apps"

:: 12. Taskbar behaviors: Automatically hide the taskbar -> Disabled
powershell -Command "$p='HKCU:\Software\Microsoft\Windows\CurrentVersion\Explorer\StuckRects3'; if(Test-Path $p){ $v=(Get-ItemProperty -Path $p).Settings; $v[8]=2; Set-ItemProperty -Path $p -Name Settings -Value $v }" >nul 2>&1
call :CheckResult "12. Disable auto-hide taskbar"

echo.
echo ======================================================
if %ERR_COUNT% EQU 0 (
    echo [RESULT] All registry entries applied successfully!
) else (
    echo [RESULT] Completed with %ERR_COUNT% warning(s) or failure(s).
)
echo ======================================================
echo.
echo Restarting Windows Explorer to apply changes...

taskkill /f /im explorer.exe >nul 2>&1
start explorer.exe

echo.
echo Explorer restarted. Please verify the new taskbar layout.
echo.
pause
exit /b

:: Feedback Subroutine
:CheckResult
if %errorlevel% equ 0 (
    echo  [SUCCESS] %~1
) else (
    echo  [FAILED]  %~1
    set /a ERR_COUNT+=1
)
exit /b