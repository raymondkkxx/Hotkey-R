rem
@echo off
title Auto Runner

set "BAT_DIR=C:\Users\raymond\Desktop\Hotkey-R\.bat"
set "FIRST_BAT=C:\Users\raymond\Desktop\Hotkey-R\.bat\fuck-Windows.bat"
set "ZIP_FILE=C:\Users\raymond\Desktop\Hotkey-R\Z-Resources\IDM.zip"
set "DESKTOP=C:\Users\raymond\Desktop"

echo [Step 1/3] Checking fuck-Windows.bat ...
if not exist "%FIRST_BAT%" goto :ERR_NO_BAT

echo [Step 1/3] Running fuck-Windows.bat ...
cd /d "%BAT_DIR%"
cmd /c "%FIRST_BAT%"

echo.
echo [Step 2/3] Checking IDM.zip ...
if not exist "%ZIP_FILE%" goto :ERR_NO_ZIP

echo [Step 2/3] Extracting IDM.zip to Desktop ...
tar -xf "%ZIP_FILE%" -C "%DESKTOP%" 2>nul
if errorlevel 1 powershell -NoProfile -ExecutionPolicy Bypass -Command "Expand-Archive -Path '%ZIP_FILE%' -DestinationPath '%DESKTOP%' -Force"

echo.
echo [Step 3/3] Searching and starting IDM.exe ...

if exist "%DESKTOP%\IDM.exe\*.exe" goto :RUN_IN_IDM_EXE_DIR
if exist "%DESKTOP%\IDM\*.exe" goto :RUN_IN_IDM_DIR
if exist "%DESKTOP%\IDM.exe" goto :RUN_DIRECT_EXE

goto :ERR_NO_EXE

:RUN_IN_IDM_EXE_DIR
for %%f in ("%DESKTOP%\IDM.exe\*.exe") do start "" "%%~ff" & goto :DONE
goto :ERR_NO_EXE

:RUN_IN_IDM_DIR
for %%f in ("%DESKTOP%\IDM\*.exe") do start "" "%%~ff" & goto :DONE
goto :ERR_NO_EXE

:RUN_DIRECT_EXE
start "" "%DESKTOP%\IDM.exe"
goto :DONE

:ERR_NO_BAT
echo.
echo [ERROR] Cannot find script: "%FIRST_BAT%"
pause
exit /b 1

:ERR_NO_ZIP
echo.
echo [ERROR] Cannot find archive: "%ZIP_FILE%"
pause
exit /b 1

:ERR_NO_EXE
echo.
echo [ERROR] Extracted to Desktop, but could not find any .exe file to run.
pause
exit /b 1

:DONE
echo.
echo [SUCCESS] All tasks completed!
pause
exit /b 0