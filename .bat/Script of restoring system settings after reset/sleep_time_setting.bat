@echo off
setlocal

:: Switch active power scheme to Balanced
powercfg /setactive 381b4222-f694-41f0-9685-ff5bb260df2e >nul 2>&1
if %errorlevel% neq 0 (
    powercfg /setactive SCHEME_BALANCED >nul 2>&1
)

:: Configure display timeout: 20 mins on battery, 30 mins plugged in
powercfg /change monitor-timeout-dc 20
powercfg /change monitor-timeout-ac 30

:: Configure sleep timeout: 30 mins on battery, 60 mins plugged in
powercfg /change standby-timeout-dc 30
powercfg /change standby-timeout-ac 60

echo ======================================================
echo  Power settings updated successfully!
echo ======================================================
echo  Plan: Balanced
echo  Turn off the display:
echo    - On battery: 20 minutes
echo    - Plugged in: 30 minutes
echo  Put the computer to sleep:
echo    - On battery: 30 minutes
echo    - Plugged in: 1 hour (60 minutes)
echo ======================================================
echo.
pause