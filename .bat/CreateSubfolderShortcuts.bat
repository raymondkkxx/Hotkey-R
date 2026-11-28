@echo off
setlocal enabledelayedexpansion

:: Current directory as source path
set "SOURCE_DIR=%~dp0"
set "DESKTOP_DIR=%USERPROFILE%\Desktop"

echo Scanning subfolders in: %SOURCE_DIR%
echo --------------------------------------------------

for /d %%F in ("%SOURCE_DIR%*") do (
    echo Creating shortcut: %%~nxF
    powershell -NoProfile -ExecutionPolicy Bypass -Command "$ws = New-Object -ComObject WScript.Shell; $s = $ws.CreateShortcut('%DESKTOP_DIR%\%%~nxF.lnk'); $s.TargetPath = '%%~fF'; $s.Save()"
)

echo --------------------------------------------------
echo All subfolder shortcuts have been created on your Desktop.
pause