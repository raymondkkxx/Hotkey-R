@echo off
:: Check for administrative privileges
net session >nul 2>&1
if %errorlevel% neq 0 (
    echo Requesting administrative privileges...
    powershell -Command "Start-Process '%~f0' -Verb RunAs"
    exit /b
)

echo Modifying registry to disable Windows NCSI active probing...
reg add "HKLM\SYSTEM\CurrentControlSet\Services\NlaSvc\Parameters\Internet" /v EnableActiveProbing /t REG_DWORD /d 0 /f

if %errorlevel% equ 0 (
    echo.
    echo [SUCCESS] NCSI active probing disabled ^(EnableActiveProbing = 0^).
    echo Reconnect to Wi-Fi or restart your PC to refresh the connection status.
) else (
    echo.
    echo [FAILED] Failed to modify the registry. Please run this script as Administrator.
)

echo.
pause