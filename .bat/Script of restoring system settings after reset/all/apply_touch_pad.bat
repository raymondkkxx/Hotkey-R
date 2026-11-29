@echo off
setlocal enabledelayedexpansion

echo ========================================================
echo  Applying Windows Precision Touchpad Gestures
echo ========================================================
echo.

set "BASE_KEY=HKCU\Software\Microsoft\Windows\CurrentVersion\PrecisionTouchPad"
set "STATUS_KEY=HKCU\Software\Microsoft\Windows\CurrentVersion\PrecisionTouchPad\Status"
set "FAIL_COUNT=0"

echo [1/3] Configuring Basic Touchpad Properties...
call :ApplySetting "%BASE_KEY%" "AAPThreshold" "REG_DWORD" "0x2"
call :ApplySetting "%BASE_KEY%" "CursorSpeed" "REG_DWORD" "0xa"
call :ApplySetting "%BASE_KEY%" "EnableEdgy" "REG_DWORD" "0x1"
call :ApplySetting "%BASE_KEY%" "LeaveOnWithMouse" "REG_DWORD" "0x1"
call :ApplySetting "%BASE_KEY%" "PanEnabled" "REG_DWORD" "0x1"
call :ApplySetting "%BASE_KEY%" "RightClickZoneEnabled" "REG_DWORD" "0x1"
call :ApplySetting "%BASE_KEY%" "ScrollDirection" "REG_DWORD" "0x0"
call :ApplySetting "%BASE_KEY%" "TapAndDrag" "REG_DWORD" "0x1"
call :ApplySetting "%BASE_KEY%" "TapsEnabled" "REG_DWORD" "0x1"
call :ApplySetting "%BASE_KEY%" "TwoFingerTapEnabled" "REG_DWORD" "0x1"
call :ApplySetting "%BASE_KEY%" "ZoomEnabled" "REG_DWORD" "0x1"

echo.
echo [2/3] Configuring Three-Finger and Four-Finger Gestures...
call :ApplySetting "%BASE_KEY%" "ThreeFingerSlideEnabled" "REG_DWORD" "0xffff"
call :ApplySetting "%BASE_KEY%" "ThreeFingerTapEnabled" "REG_DWORD" "0xffff"
call :ApplySetting "%BASE_KEY%" "CustomThreeFingerTap" "REG_DWORD" "0x7"
call :ApplySetting "%BASE_KEY%" "CustomThreeFingerTapKeyParams" "REG_DWORD" "0x90004"
call :ApplySetting "%BASE_KEY%" "ThreeFingerUp" "REG_DWORD" "0xffff"
call :ApplySetting "%BASE_KEY%" "ThreeFingerLeft" "REG_DWORD" "0x1"
call :ApplySetting "%BASE_KEY%" "ThreeFingerRight" "REG_DWORD" "0x1"
call :ApplySetting "%BASE_KEY%" "ThreeFingerDown" "REG_DWORD" "0xffff"
call :ApplySetting "%BASE_KEY%" "ThreeFingerUpKeyParams" "REG_DWORD" "0x90004"
call :ApplySetting "%BASE_KEY%" "ThreeFingerDownKeyParams" "REG_DWORD" "0x90004"
call :ApplySetting "%BASE_KEY%" "FourFingerTapEnabled" "REG_DWORD" "0xffff"
call :ApplySetting "%BASE_KEY%" "CustomFourFingerTap" "REG_DWORD" "0x7"
call :ApplySetting "%BASE_KEY%" "CustomFourFingerTapKeyParams" "REG_DWORD" "0x90004"
call :ApplySetting "%BASE_KEY%" "FourFingerSlideEnabled" "REG_DWORD" "0xffff"
call :ApplySetting "%BASE_KEY%" "FourFingerUp" "REG_DWORD" "0x10"
call :ApplySetting "%BASE_KEY%" "FourFingerDown" "REG_DWORD" "0x11"
call :ApplySetting "%BASE_KEY%" "FourFingerLeft" "REG_DWORD" "0xa"
call :ApplySetting "%BASE_KEY%" "FourFingerRight" "REG_DWORD" "0xc"
call :ApplySetting "%STATUS_KEY%" "Enabled" "REG_DWORD" "0x1"

echo.
echo [3/3] Restarting Explorer to Reload Touchpad Settings...
taskkill /f /im explorer.exe >nul 2>&1
if %errorlevel% equ 0 (
    echo  [OK] Explorer service stopped successfully.
) else (
    echo  [INFO] Explorer process was not running.
)

timeout /t 1 /nobreak >nul
start explorer.exe
if %errorlevel% equ 0 (
    echo  [OK] Explorer restarted successfully.
) else (
    echo  [FAIL] Failed to restart Explorer.
    set /a FAIL_COUNT+=1
)

echo.
echo ========================================================
if %FAIL_COUNT% equ 0 (
    echo  [SUMMARY] All items configured and applied successfully!
) else (
    echo  [SUMMARY] Completed with %FAIL_COUNT% error(s).
)
echo ========================================================
pause
exit /b 0

:ApplySetting
reg add "%~1" /v "%~2" /t "%~3" /d "%~4" /f >nul 2>&1
if %errorlevel% equ 0 (
    echo  [OK] %~2 set to %~4
) else (
    echo  [FAIL] Could not set %~2
    set /a FAIL_COUNT+=1
)
exit /b 0