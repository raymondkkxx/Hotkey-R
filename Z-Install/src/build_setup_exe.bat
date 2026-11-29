@echo off
setlocal EnableDelayedExpansion
cd /d "%~dp0"
chcp 65001 >nul

title 编译 Hotkey-R AutoIt 风格安装向导 (setup.exe)

set "CSC_EXE=C:\Windows\Microsoft.NET\Framework64\v4.0.30319\csc.exe"
if not exist "%CSC_EXE%" (
    set "CSC_EXE=C:\Windows\Microsoft.NET\Framework\v4.0.30319\csc.exe"
)

if not exist "%CSC_EXE%" (
    echo [错误] 未找到 Windows 内置 .NET Framework C# 编译器: %CSC_EXE%
    pause
    exit /b 1
)

for %%I in ("%~dp0..") do set "INSTALL_DIR=%%~fI"
for %%I in ("%~dp0..\..") do set "PROJECT_ROOT=%%~fI"
set "ICON_PNG=%PROJECT_ROOT%\Z-Resources\photo\ironman.png"
set "ICON_ICO=%~dp0ironman.ico"
set "OUT_EXE=%INSTALL_DIR%\setup.exe"

if not exist "%ICON_ICO%" (
    echo [*] 正在从 ironman.png 生成多分辨率图标 ironman.ico...
    python -c "from PIL import Image; img = Image.open(r'%ICON_PNG%').convert('RGBA'); img.save(r'%ICON_ICO%', format='ICO', sizes=[(256,256),(128,128),(64,64),(48,48),(32,32),(16,16)])"
)

if exist "%OUT_EXE%" (
    del /f /q "%OUT_EXE%" >nul 2>&1
    if exist "%OUT_EXE%" (
        move /y "%OUT_EXE%" "%TEMP%\hotkeyr_setup_old_%RANDOM%.exe" >nul 2>&1
    )
)

echo [*] 正在编译 Z-Install\setup.exe (GUI 向导) 与 Z-Install\src\setup-cli-core.exe (CLI 向导)...
"%CSC_EXE%" /nologo /target:winexe /out:"%OUT_EXE%" /win32icon:"%ICON_ICO%" /win32manifest:"%~dp0setup.manifest" /resource:"%ICON_PNG%",ironman.png /r:System.dll /r:System.Drawing.dll /r:System.Windows.Forms.dll "%~dp0SetupWizard.cs"
if errorlevel 1 (
    echo [×] 编译 setup.exe 失败！
    pause
    exit /b 1
)

"%CSC_EXE%" /nologo /target:exe /out:"%~dp0setup-cli-core.exe" /win32icon:"%ICON_ICO%" "%~dp0SetupCli.cs"
if errorlevel 1 (
    echo [×] 编译 setup-cli-core.exe 失败！
    pause
    exit /b 1
)

echo [√] 编译成功:
echo     - %OUT_EXE%
echo     - %~dp0setup-cli-core.exe
