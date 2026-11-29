@echo off
chcp 65001 >nul
title 一键启动工作台组件

:: --- 自动申请管理员最高权限 (UAC Elevation，无权限限制) ---
net session >nul 2>&1
if %errorlevel% neq 0 (
    set "BAT_SELF=%~f0"
    powershell -NoProfile -ExecutionPolicy Bypass -Command "Start-Process -FilePath $env:BAT_SELF -Verb RunAs"
    if errorlevel 1 (
        echo [报错] 管理员权限申请被拒绝或失败，请右键以管理员身份运行此脚本！
        pause
    )
    exit /b
)

cd /d "%~dp0"
set /a OK_COUNT=0
set /a ERR_COUNT=0
set /a WARN_COUNT=0

echo ========================================================
echo           正在运行: 一键启动工作台组件 (共 12 项 · 管理员最高权限)...
echo ========================================================

:: 1. 启动 activated-win (同步等待完成后继续)
echo [1/12] 正在启动 activated-win [同步等待完成后继续] ...
if not exist "%USERPROFILE%\Desktop\Hotkey-R\.bat\Script of restoring system settings after reset\all\activated-win.bat" (
    echo     [报错] 未找到目标文件: "%USERPROFILE%\Desktop\Hotkey-R\.bat\Script of restoring system settings after reset\all\activated-win.bat"
    set /a ERR_COUNT+=1
    goto :STEP_DONE_1
)
if not exist "%USERPROFILE%\Desktop\Hotkey-R\.bat\Script of restoring system settings after reset\all" (
    echo     [警告] 工作目录不存在，将使用默认目录: "%USERPROFILE%\Desktop\Hotkey-R\.bat\Script of restoring system settings after reset\all"
    set /a WARN_COUNT+=1
)
start "" /wait /d "%USERPROFILE%\Desktop\Hotkey-R\.bat\Script of restoring system settings after reset\all" cmd.exe /c ""%USERPROFILE%\Desktop\Hotkey-R\.bat\Script of restoring system settings after reset\all\activated-win.bat""
if errorlevel 1 (
    echo     [报错] 任务 "启动 activated-win" 启动或执行异常，返回错误码 ^(ErrorLevel^): %errorlevel%
    set /a ERR_COUNT+=1
) else (
    set /a OK_COUNT+=1
)
:STEP_DONE_1

:: 2. 启动 apply_touch_pad (同步等待完成后继续)
echo [2/12] 正在启动 apply_touch_pad [同步等待完成后继续] ...
if not exist "%USERPROFILE%\Desktop\Hotkey-R\.bat\Script of restoring system settings after reset\all\apply_touch_pad.bat" (
    echo     [报错] 未找到目标文件: "%USERPROFILE%\Desktop\Hotkey-R\.bat\Script of restoring system settings after reset\all\apply_touch_pad.bat"
    set /a ERR_COUNT+=1
    goto :STEP_DONE_2
)
if not exist "%USERPROFILE%\Desktop\Hotkey-R\.bat\Script of restoring system settings after reset\all" (
    echo     [警告] 工作目录不存在，将使用默认目录: "%USERPROFILE%\Desktop\Hotkey-R\.bat\Script of restoring system settings after reset\all"
    set /a WARN_COUNT+=1
)
start "" /wait /d "%USERPROFILE%\Desktop\Hotkey-R\.bat\Script of restoring system settings after reset\all" cmd.exe /c ""%USERPROFILE%\Desktop\Hotkey-R\.bat\Script of restoring system settings after reset\all\apply_touch_pad.bat""
if errorlevel 1 (
    echo     [报错] 任务 "启动 apply_touch_pad" 启动或执行异常，返回错误码 ^(ErrorLevel^): %errorlevel%
    set /a ERR_COUNT+=1
) else (
    set /a OK_COUNT+=1
)
:STEP_DONE_2

:: 3. 启动 chrome icon restore (同步等待完成后继续)
echo [3/12] 正在启动 chrome icon restore [同步等待完成后继续] ...
if not exist "%USERPROFILE%\Desktop\Hotkey-R\.bat\Script of restoring system settings after reset\all\chrome icon restore.bat" (
    echo     [报错] 未找到目标文件: "%USERPROFILE%\Desktop\Hotkey-R\.bat\Script of restoring system settings after reset\all\chrome icon restore.bat"
    set /a ERR_COUNT+=1
    goto :STEP_DONE_3
)
if not exist "%USERPROFILE%\Desktop\Hotkey-R\.bat\Script of restoring system settings after reset\all" (
    echo     [警告] 工作目录不存在，将使用默认目录: "%USERPROFILE%\Desktop\Hotkey-R\.bat\Script of restoring system settings after reset\all"
    set /a WARN_COUNT+=1
)
start "" /wait /d "%USERPROFILE%\Desktop\Hotkey-R\.bat\Script of restoring system settings after reset\all" cmd.exe /c ""%USERPROFILE%\Desktop\Hotkey-R\.bat\Script of restoring system settings after reset\all\chrome icon restore.bat""
if errorlevel 1 (
    echo     [报错] 任务 "启动 chrome icon restore" 启动或执行异常，返回错误码 ^(ErrorLevel^): %errorlevel%
    set /a ERR_COUNT+=1
) else (
    set /a OK_COUNT+=1
)
:STEP_DONE_3

:: 4. 启动 Close Sleep mode and display-off settings (同步等待完成后继续)
echo [4/12] 正在启动 Close Sleep mode and display-off settings [同步等待完成后继续] ...
if not exist "%USERPROFILE%\Desktop\Hotkey-R\.bat\Script of restoring system settings after reset\all\Close Sleep mode and display-off settings.bat" (
    echo     [报错] 未找到目标文件: "%USERPROFILE%\Desktop\Hotkey-R\.bat\Script of restoring system settings after reset\all\Close Sleep mode and display-off settings.bat"
    set /a ERR_COUNT+=1
    goto :STEP_DONE_4
)
if not exist "%USERPROFILE%\Desktop\Hotkey-R\.bat\Script of restoring system settings after reset\all" (
    echo     [警告] 工作目录不存在，将使用默认目录: "%USERPROFILE%\Desktop\Hotkey-R\.bat\Script of restoring system settings after reset\all"
    set /a WARN_COUNT+=1
)
start "" /wait /d "%USERPROFILE%\Desktop\Hotkey-R\.bat\Script of restoring system settings after reset\all" cmd.exe /c ""%USERPROFILE%\Desktop\Hotkey-R\.bat\Script of restoring system settings after reset\all\Close Sleep mode and display-off settings.bat""
if errorlevel 1 (
    echo     [报错] 任务 "启动 Close Sleep mode and display-off settings" 启动或执行异常，返回错误码 ^(ErrorLevel^): %errorlevel%
    set /a ERR_COUNT+=1
) else (
    set /a OK_COUNT+=1
)
:STEP_DONE_4

:: 5. 启动 close_warning_of_scipt (同步等待完成后继续)
echo [5/12] 正在启动 close_warning_of_scipt [同步等待完成后继续] ...
if not exist "%USERPROFILE%\Desktop\Hotkey-R\.bat\Script of restoring system settings after reset\all\close_warning_of_scipt.bat" (
    echo     [报错] 未找到目标文件: "%USERPROFILE%\Desktop\Hotkey-R\.bat\Script of restoring system settings after reset\all\close_warning_of_scipt.bat"
    set /a ERR_COUNT+=1
    goto :STEP_DONE_5
)
if not exist "%USERPROFILE%\Desktop\Hotkey-R\.bat\Script of restoring system settings after reset\all" (
    echo     [警告] 工作目录不存在，将使用默认目录: "%USERPROFILE%\Desktop\Hotkey-R\.bat\Script of restoring system settings after reset\all"
    set /a WARN_COUNT+=1
)
start "" /wait /d "%USERPROFILE%\Desktop\Hotkey-R\.bat\Script of restoring system settings after reset\all" cmd.exe /c ""%USERPROFILE%\Desktop\Hotkey-R\.bat\Script of restoring system settings after reset\all\close_warning_of_scipt.bat""
if errorlevel 1 (
    echo     [报错] 任务 "启动 close_warning_of_scipt" 启动或执行异常，返回错误码 ^(ErrorLevel^): %errorlevel%
    set /a ERR_COUNT+=1
) else (
    set /a OK_COUNT+=1
)
:STEP_DONE_5

:: 6. 启动 close-msConnectivity-test (同步等待完成后继续)
echo [6/12] 正在启动 close-msConnectivity-test [同步等待完成后继续] ...
if not exist "%USERPROFILE%\Desktop\Hotkey-R\.bat\Script of restoring system settings after reset\all\close-msConnectivity-test.bat" (
    echo     [报错] 未找到目标文件: "%USERPROFILE%\Desktop\Hotkey-R\.bat\Script of restoring system settings after reset\all\close-msConnectivity-test.bat"
    set /a ERR_COUNT+=1
    goto :STEP_DONE_6
)
if not exist "%USERPROFILE%\Desktop\Hotkey-R\.bat\Script of restoring system settings after reset\all" (
    echo     [警告] 工作目录不存在，将使用默认目录: "%USERPROFILE%\Desktop\Hotkey-R\.bat\Script of restoring system settings after reset\all"
    set /a WARN_COUNT+=1
)
start "" /wait /d "%USERPROFILE%\Desktop\Hotkey-R\.bat\Script of restoring system settings after reset\all" cmd.exe /c ""%USERPROFILE%\Desktop\Hotkey-R\.bat\Script of restoring system settings after reset\all\close-msConnectivity-test.bat""
if errorlevel 1 (
    echo     [报错] 任务 "启动 close-msConnectivity-test" 启动或执行异常，返回错误码 ^(ErrorLevel^): %errorlevel%
    set /a ERR_COUNT+=1
) else (
    set /a OK_COUNT+=1
)
:STEP_DONE_6

:: 7. 启动 godmode_folder (同步等待完成后继续)
echo [7/12] 正在启动 godmode_folder [同步等待完成后继续] ...
if not exist "%USERPROFILE%\Desktop\Hotkey-R\.bat\Script of restoring system settings after reset\all\godmode_folder.bat" (
    echo     [报错] 未找到目标文件: "%USERPROFILE%\Desktop\Hotkey-R\.bat\Script of restoring system settings after reset\all\godmode_folder.bat"
    set /a ERR_COUNT+=1
    goto :STEP_DONE_7
)
if not exist "%USERPROFILE%\Desktop\Hotkey-R\.bat\Script of restoring system settings after reset\all" (
    echo     [警告] 工作目录不存在，将使用默认目录: "%USERPROFILE%\Desktop\Hotkey-R\.bat\Script of restoring system settings after reset\all"
    set /a WARN_COUNT+=1
)
start "" /wait /d "%USERPROFILE%\Desktop\Hotkey-R\.bat\Script of restoring system settings after reset\all" cmd.exe /c ""%USERPROFILE%\Desktop\Hotkey-R\.bat\Script of restoring system settings after reset\all\godmode_folder.bat""
if errorlevel 1 (
    echo     [报错] 任务 "启动 godmode_folder" 启动或执行异常，返回错误码 ^(ErrorLevel^): %errorlevel%
    set /a ERR_COUNT+=1
) else (
    set /a OK_COUNT+=1
)
:STEP_DONE_7

:: 8. 启动 Hotkey-R-shortcuts-reclaim (同步等待完成后继续)
echo [8/12] 正在启动 Hotkey-R-shortcuts-reclaim [同步等待完成后继续] ...
if not exist "%USERPROFILE%\Desktop\Hotkey-R\.bat\Script of restoring system settings after reset\all\Hotkey-R-shortcuts-reclaim.bat" (
    echo     [报错] 未找到目标文件: "%USERPROFILE%\Desktop\Hotkey-R\.bat\Script of restoring system settings after reset\all\Hotkey-R-shortcuts-reclaim.bat"
    set /a ERR_COUNT+=1
    goto :STEP_DONE_8
)
if not exist "%USERPROFILE%\Desktop\Hotkey-R\.bat\Script of restoring system settings after reset\all" (
    echo     [警告] 工作目录不存在，将使用默认目录: "%USERPROFILE%\Desktop\Hotkey-R\.bat\Script of restoring system settings after reset\all"
    set /a WARN_COUNT+=1
)
start "" /wait /d "%USERPROFILE%\Desktop\Hotkey-R\.bat\Script of restoring system settings after reset\all" cmd.exe /c ""%USERPROFILE%\Desktop\Hotkey-R\.bat\Script of restoring system settings after reset\all\Hotkey-R-shortcuts-reclaim.bat""
if errorlevel 1 (
    echo     [报错] 任务 "启动 Hotkey-R-shortcuts-reclaim" 启动或执行异常，返回错误码 ^(ErrorLevel^): %errorlevel%
    set /a ERR_COUNT+=1
) else (
    set /a OK_COUNT+=1
)
:STEP_DONE_8

:: 9. 启动 Multitasking One-Click Setup (同步等待完成后继续)
echo [9/12] 正在启动 Multitasking One-Click Setup [同步等待完成后继续] ...
if not exist "%USERPROFILE%\Desktop\Hotkey-R\.bat\Script of restoring system settings after reset\all\Multitasking One-Click Setup.bat" (
    echo     [报错] 未找到目标文件: "%USERPROFILE%\Desktop\Hotkey-R\.bat\Script of restoring system settings after reset\all\Multitasking One-Click Setup.bat"
    set /a ERR_COUNT+=1
    goto :STEP_DONE_9
)
if not exist "%USERPROFILE%\Desktop\Hotkey-R\.bat\Script of restoring system settings after reset\all" (
    echo     [警告] 工作目录不存在，将使用默认目录: "%USERPROFILE%\Desktop\Hotkey-R\.bat\Script of restoring system settings after reset\all"
    set /a WARN_COUNT+=1
)
start "" /wait /d "%USERPROFILE%\Desktop\Hotkey-R\.bat\Script of restoring system settings after reset\all" cmd.exe /c ""%USERPROFILE%\Desktop\Hotkey-R\.bat\Script of restoring system settings after reset\all\Multitasking One-Click Setup.bat""
if errorlevel 1 (
    echo     [报错] 任务 "启动 Multitasking One-Click Setup" 启动或执行异常，返回错误码 ^(ErrorLevel^): %errorlevel%
    set /a ERR_COUNT+=1
) else (
    set /a OK_COUNT+=1
)
:STEP_DONE_9

:: 10. 启动 Set screen refresh rate to maximum (同步等待完成后继续)
echo [10/12] 正在启动 Set screen refresh rate to maximum [同步等待完成后继续] ...
if not exist "%USERPROFILE%\Desktop\Hotkey-R\.bat\Script of restoring system settings after reset\all\Set screen refresh rate to maximum.bat" (
    echo     [报错] 未找到目标文件: "%USERPROFILE%\Desktop\Hotkey-R\.bat\Script of restoring system settings after reset\all\Set screen refresh rate to maximum.bat"
    set /a ERR_COUNT+=1
    goto :STEP_DONE_10
)
if not exist "%USERPROFILE%\Desktop\Hotkey-R\.bat\Script of restoring system settings after reset\all" (
    echo     [警告] 工作目录不存在，将使用默认目录: "%USERPROFILE%\Desktop\Hotkey-R\.bat\Script of restoring system settings after reset\all"
    set /a WARN_COUNT+=1
)
start "" /wait /d "%USERPROFILE%\Desktop\Hotkey-R\.bat\Script of restoring system settings after reset\all" cmd.exe /c ""%USERPROFILE%\Desktop\Hotkey-R\.bat\Script of restoring system settings after reset\all\Set screen refresh rate to maximum.bat""
if errorlevel 1 (
    echo     [报错] 任务 "启动 Set screen refresh rate to maximum" 启动或执行异常，返回错误码 ^(ErrorLevel^): %errorlevel%
    set /a ERR_COUNT+=1
) else (
    set /a OK_COUNT+=1
)
:STEP_DONE_10

:: 11. 启动 sleep_time_setting (同步等待完成后继续)
echo [11/12] 正在启动 sleep_time_setting [同步等待完成后继续] ...
if not exist "%USERPROFILE%\Desktop\Hotkey-R\.bat\Script of restoring system settings after reset\all\sleep_time_setting.bat" (
    echo     [报错] 未找到目标文件: "%USERPROFILE%\Desktop\Hotkey-R\.bat\Script of restoring system settings after reset\all\sleep_time_setting.bat"
    set /a ERR_COUNT+=1
    goto :STEP_DONE_11
)
if not exist "%USERPROFILE%\Desktop\Hotkey-R\.bat\Script of restoring system settings after reset\all" (
    echo     [警告] 工作目录不存在，将使用默认目录: "%USERPROFILE%\Desktop\Hotkey-R\.bat\Script of restoring system settings after reset\all"
    set /a WARN_COUNT+=1
)
start "" /wait /d "%USERPROFILE%\Desktop\Hotkey-R\.bat\Script of restoring system settings after reset\all" cmd.exe /c ""%USERPROFILE%\Desktop\Hotkey-R\.bat\Script of restoring system settings after reset\all\sleep_time_setting.bat""
if errorlevel 1 (
    echo     [报错] 任务 "启动 sleep_time_setting" 启动或执行异常，返回错误码 ^(ErrorLevel^): %errorlevel%
    set /a ERR_COUNT+=1
) else (
    set /a OK_COUNT+=1
)
:STEP_DONE_11

:: 12. 启动 taskbar_backup (同步等待完成后继续)
echo [12/12] 正在启动 taskbar_backup [同步等待完成后继续] ...
if not exist "%USERPROFILE%\Desktop\Hotkey-R\.bat\Script of restoring system settings after reset\all\taskbar_backup.bat" (
    echo     [报错] 未找到目标文件: "%USERPROFILE%\Desktop\Hotkey-R\.bat\Script of restoring system settings after reset\all\taskbar_backup.bat"
    set /a ERR_COUNT+=1
    goto :STEP_DONE_12
)
if not exist "%USERPROFILE%\Desktop\Hotkey-R\.bat\Script of restoring system settings after reset\all" (
    echo     [警告] 工作目录不存在，将使用默认目录: "%USERPROFILE%\Desktop\Hotkey-R\.bat\Script of restoring system settings after reset\all"
    set /a WARN_COUNT+=1
)
start "" /wait /d "%USERPROFILE%\Desktop\Hotkey-R\.bat\Script of restoring system settings after reset\all" cmd.exe /c ""%USERPROFILE%\Desktop\Hotkey-R\.bat\Script of restoring system settings after reset\all\taskbar_backup.bat""
if errorlevel 1 (
    echo     [报错] 任务 "启动 taskbar_backup" 启动或执行异常，返回错误码 ^(ErrorLevel^): %errorlevel%
    set /a ERR_COUNT+=1
) else (
    set /a OK_COUNT+=1
)
:STEP_DONE_12

echo ========================================================
echo 执行汇总: 成功 %OK_COUNT%/12 项 ^| 报错 %ERR_COUNT% 项 ^| 警告 %WARN_COUNT% 项
if %ERR_COUNT% gtr 0 (
    echo [异常提示] 以上列表中有 %ERR_COUNT% 项出现报错，请检查上方 [报错] 信息！
)
echo ========================================================
echo 
echo 按任意键退出...
pause >nul
