@echo off
title Microsoft Activation Scripts
setlocal EnableDelayedExpansion

:: 1. 检查并获取管理员权限
fltmc >nul 2>&1
if %errorlevel% neq 0 (
    echo [提示] 正在获取管理员权限...
    powershell -NoProfile -Command "Start-Process -FilePath '%~f0' -Verb RunAs"
    exit /b
)

:: 2. 设置当前工作目录
cd /d "%~dp0"

:: 3. 循环保持菜单界面（即使意外退出也会重新展示）
:MAS_LOOP
cls
powershell -NoProfile -ExecutionPolicy Bypass -Command "[Net.ServicePointManager]::SecurityProtocol = [Net.SecurityProtocolType]::Tls12; iex (irm https://get.activated.win)"

:: 4. 用户若在 MAS 菜单中按 0 退出，询问是否彻底关闭
echo.
echo ========================================================
echo [1] 重新打开激活主菜单
echo [0] 退出脚本
echo ========================================================
set /p choice="请输入数字并按回车: "
if "%choice%"=="1" goto MAS_LOOP

exit