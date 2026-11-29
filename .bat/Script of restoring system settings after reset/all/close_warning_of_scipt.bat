@echo off
title Windows Security Warning Fixer

echo ========================================================
echo   Applying Security Policies and Unblocking Files...
echo ========================================================
echo.

:: 1. Add script extensions to Low Risk File Types
echo [1/4] Adding script extensions to low-risk associations...
reg add "HKCU\Software\Microsoft\Windows\CurrentVersion\Policies\Associations" /v "LowRiskFileTypes" /t REG_SZ /d ".bat;.cmd;.ps1;.vbs" /f >nul 2>&1

:: 2. Disable Zone.Identifier saving for future downloaded files
echo [2/4] Disabling attachment zone tracking...
reg add "HKCU\Software\Microsoft\Windows\CurrentVersion\Policies\Attachments" /v "SaveZoneInformation" /t REG_DWORD /d 1 /f >nul 2>&1

:: 3. Unblock all existing files in current folder and subfolders
echo [3/4] Unblocking all existing files in the current folder...
powershell -NoProfile -ExecutionPolicy Bypass -Command "Get-ChildItem -Path '%~dp0' -Recurse | Unblock-File" >nul 2>&1

:: 4. Restart Windows Explorer to apply changes immediately
echo [4/4] Restarting Windows Explorer to refresh policy cache...
taskkill /f /im explorer.exe >nul 2>&1
start explorer.exe

echo.
echo ========================================================
echo   SUCCESS: All settings applied and files unblocked!
echo ========================================================
echo.
pause