@echo off
title Chrome Icon and Cache Repair

echo Closing Windows Explorer...
taskkill /f /im explorer.exe >nul 2>&1

echo Clearing Windows icon and thumbnail caches...
attrib -h -s -r "%localappdata%\IconCache.db" >nul 2>&1
del /f /q "%localappdata%\IconCache.db" >nul 2>&1

attrib -h -s -r "%localappdata%\Microsoft\Windows\Explorer\iconcache_*.db" >nul 2>&1
del /f /q "%localappdata%\Microsoft\Windows\Explorer\iconcache_*.db" >nul 2>&1

attrib -h -s -r "%localappdata%\Microsoft\Windows\Explorer\thumbcache_*.db" >nul 2>&1
del /f /q "%localappdata%\Microsoft\Windows\Explorer\thumbcache_*.db" >nul 2>&1

echo Locating Chrome and rebuilding desktop shortcut...
set "CHROME_PATH="
if exist "C:\Program Files\Google\Chrome\Application\chrome.exe" (
    set "CHROME_PATH=C:\Program Files\Google\Chrome\Application\chrome.exe"
) else if exist "C:\Program Files (x86)\Google\Chrome\Application\chrome.exe" (
    set "CHROME_PATH=C:\Program Files (x86)\Google\Chrome\Application\chrome.exe"
) else if exist "%localappdata%\Google\Chrome\Application\chrome.exe" (
    set "CHROME_PATH=%localappdata%\Google\Chrome\Application\chrome.exe"
)

if defined CHROME_PATH (
    powershell -NoProfile -Command "$ws = New-Object -ComObject WScript.Shell; $s = $ws.CreateShortcut([System.IO.Path]::Combine([Environment]::GetFolderPath('Desktop'), 'Google Chrome.lnk')); $s.TargetPath = '%CHROME_PATH%'; $s.Save()" >nul 2>&1
    echo Desktop shortcut recreated successfully.
) else (
    echo Chrome installation path not found in default directories.
)

echo Restarting Windows Explorer...
start explorer.exe

echo Repair finished successfully.
timeout /t 2 >nul
exit