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
echo           正在运行: 一键启动工作台组件 (共 11 项 · 管理员最高权限)...
echo ========================================================

:: 1. 启动 run-Python-global (同步等待完成后继续)
echo [1/11] 正在启动 run-Python-global [同步等待完成后继续] ...
if not exist "%USERPROFILE%\Desktop\Hotkey-R\English-Learning\translator\replace\run-Python-global.vbs" (
    echo     [报错] 未找到目标文件: "%USERPROFILE%\Desktop\Hotkey-R\English-Learning\translator\replace\run-Python-global.vbs"
    set /a ERR_COUNT+=1
    goto :STEP_DONE_1
)
if not exist "%USERPROFILE%\Desktop\Hotkey-R\English-Learning\translator\replace" (
    echo     [警告] 工作目录不存在，将使用默认目录: "%USERPROFILE%\Desktop\Hotkey-R\English-Learning\translator\replace"
    set /a WARN_COUNT+=1
)
start "" /wait /d "%USERPROFILE%\Desktop\Hotkey-R\English-Learning\translator\replace" "%USERPROFILE%\Desktop\Hotkey-R\English-Learning\translator\replace\run-Python-global.vbs"
if errorlevel 1 (
    echo     [报错] 任务 "启动 run-Python-global" 启动或执行异常，返回错误码 ^(ErrorLevel^): %errorlevel%
    set /a ERR_COUNT+=1
) else (
    set /a OK_COUNT+=1
)
:STEP_DONE_1

:: 2. 启动 run_translator_cn (同步等待完成后继续)
echo [2/11] 正在启动 run_translator_cn [同步等待完成后继续] ...
if not exist "%USERPROFILE%\Desktop\Hotkey-R\English-Learning\translator\translator-cn\run_translator_cn.vbs" (
    echo     [报错] 未找到目标文件: "%USERPROFILE%\Desktop\Hotkey-R\English-Learning\translator\translator-cn\run_translator_cn.vbs"
    set /a ERR_COUNT+=1
    goto :STEP_DONE_2
)
if not exist "%USERPROFILE%\Desktop\Hotkey-R\English-Learning\translator\translator-cn" (
    echo     [警告] 工作目录不存在，将使用默认目录: "%USERPROFILE%\Desktop\Hotkey-R\English-Learning\translator\translator-cn"
    set /a WARN_COUNT+=1
)
start "" /wait /d "%USERPROFILE%\Desktop\Hotkey-R\English-Learning\translator\translator-cn" "%USERPROFILE%\Desktop\Hotkey-R\English-Learning\translator\translator-cn\run_translator_cn.vbs"
if errorlevel 1 (
    echo     [报错] 任务 "启动 run_translator_cn" 启动或执行异常，返回错误码 ^(ErrorLevel^): %errorlevel%
    set /a ERR_COUNT+=1
) else (
    set /a OK_COUNT+=1
)
:STEP_DONE_2

:: 3. 启动 run_translator_en (同步等待完成后继续)
echo [3/11] 正在启动 run_translator_en [同步等待完成后继续] ...
if not exist "%USERPROFILE%\Desktop\Hotkey-R\English-Learning\translator\translator-en\run_translator_en.vbs" (
    echo     [报错] 未找到目标文件: "%USERPROFILE%\Desktop\Hotkey-R\English-Learning\translator\translator-en\run_translator_en.vbs"
    set /a ERR_COUNT+=1
    goto :STEP_DONE_3
)
if not exist "%USERPROFILE%\Desktop\Hotkey-R\English-Learning\translator\translator-en" (
    echo     [警告] 工作目录不存在，将使用默认目录: "%USERPROFILE%\Desktop\Hotkey-R\English-Learning\translator\translator-en"
    set /a WARN_COUNT+=1
)
start "" /wait /d "%USERPROFILE%\Desktop\Hotkey-R\English-Learning\translator\translator-en" "%USERPROFILE%\Desktop\Hotkey-R\English-Learning\translator\translator-en\run_translator_en.vbs"
if errorlevel 1 (
    echo     [报错] 任务 "启动 run_translator_en" 启动或执行异常，返回错误码 ^(ErrorLevel^): %errorlevel%
    set /a ERR_COUNT+=1
) else (
    set /a OK_COUNT+=1
)
:STEP_DONE_3

:: 4. 启动 run (异步启动后继续)
echo [4/11] 正在启动 run [异步启动后继续] ...
if not exist "%ProgramData%\Microsoft\Windows\Start Menu\Programs\KokoroTTS\run.vbs" (
    echo     [报错] 未找到目标文件: "%ProgramData%\Microsoft\Windows\Start Menu\Programs\KokoroTTS\run.vbs"
    set /a ERR_COUNT+=1
    goto :STEP_DONE_4
)
if not exist "%ProgramData%\Microsoft\Windows\Start Menu\Programs\KokoroTTS" (
    echo     [警告] 工作目录不存在，将使用默认目录: "%ProgramData%\Microsoft\Windows\Start Menu\Programs\KokoroTTS"
    set /a WARN_COUNT+=1
)
start "" /d "%ProgramData%\Microsoft\Windows\Start Menu\Programs\KokoroTTS" "%ProgramData%\Microsoft\Windows\Start Menu\Programs\KokoroTTS\run.vbs"
if errorlevel 1 (
    echo     [报错] 任务 "启动 run" 启动或执行异常，返回错误码 ^(ErrorLevel^): %errorlevel%
    set /a ERR_COUNT+=1
) else (
    set /a OK_COUNT+=1
)
:STEP_DONE_4

:: 5. 启动 kill_windows_security_center (同步等待完成后继续)
echo [5/11] 正在启动 kill_windows_security_center [同步等待完成后继续] ...
if not exist "%USERPROFILE%\Desktop\Hotkey-R\.bat\kill_windows_security_center.bat" (
    echo     [报错] 未找到目标文件: "%USERPROFILE%\Desktop\Hotkey-R\.bat\kill_windows_security_center.bat"
    set /a ERR_COUNT+=1
    goto :STEP_DONE_5
)
if not exist "%USERPROFILE%\Desktop\Hotkey-R\.bat" (
    echo     [警告] 工作目录不存在，将使用默认目录: "%USERPROFILE%\Desktop\Hotkey-R\.bat"
    set /a WARN_COUNT+=1
)
start "" /wait /d "%USERPROFILE%\Desktop\Hotkey-R\.bat" cmd.exe /c ""%USERPROFILE%\Desktop\Hotkey-R\.bat\kill_windows_security_center.bat""
if errorlevel 1 (
    echo     [报错] 任务 "启动 kill_windows_security_center" 启动或执行异常，返回错误码 ^(ErrorLevel^): %errorlevel%
    set /a ERR_COUNT+=1
) else (
    set /a OK_COUNT+=1
)
:STEP_DONE_5

:: 6. 启动 notification_server (异步启动后继续)
echo [6/11] 正在启动 notification_server [异步启动后继续] ...
if not exist "%USERPROFILE%\Desktop\Hotkey-R\Z-Modules\notification_server.py" (
    echo     [报错] 未找到目标文件: "%USERPROFILE%\Desktop\Hotkey-R\Z-Modules\notification_server.py"
    set /a ERR_COUNT+=1
    goto :STEP_DONE_6
)
if not exist "%USERPROFILE%\Desktop\Hotkey-R\Z-Modules" (
    echo     [警告] 工作目录不存在，将使用默认目录: "%USERPROFILE%\Desktop\Hotkey-R\Z-Modules"
    set /a WARN_COUNT+=1
)
where pythonw >nul 2>&1
if errorlevel 1 (
    echo     [报错] 未在系统 PATH 中检测到 pythonw.exe，无法启动 Python 后台服务！
    set /a ERR_COUNT+=1
    goto :STEP_DONE_6
)
start "" /d "%USERPROFILE%\Desktop\Hotkey-R\Z-Modules" pythonw "notification_server.py"
if errorlevel 1 (
    echo     [报错] 任务 "启动 notification_server" 启动或执行异常，返回错误码 ^(ErrorLevel^): %errorlevel%
    set /a ERR_COUNT+=1
) else (
    set /a OK_COUNT+=1
)
:STEP_DONE_6

:: 7. 启动 pinned_cluster_server (异步启动后继续)
echo [7/11] 正在启动 pinned_cluster_server [异步启动后继续] ...
if not exist "%USERPROFILE%\Desktop\Hotkey-R\Z-Modules\pinned_cluster_server.py" (
    echo     [报错] 未找到目标文件: "%USERPROFILE%\Desktop\Hotkey-R\Z-Modules\pinned_cluster_server.py"
    set /a ERR_COUNT+=1
    goto :STEP_DONE_7
)
if not exist "%USERPROFILE%\Desktop\Hotkey-R\Z-Modules" (
    echo     [警告] 工作目录不存在，将使用默认目录: "%USERPROFILE%\Desktop\Hotkey-R\Z-Modules"
    set /a WARN_COUNT+=1
)
where pythonw >nul 2>&1
if errorlevel 1 (
    echo     [报错] 未在系统 PATH 中检测到 pythonw.exe，无法启动 Python 后台服务！
    set /a ERR_COUNT+=1
    goto :STEP_DONE_7
)
start "" /d "%USERPROFILE%\Desktop\Hotkey-R\Z-Modules" pythonw "pinned_cluster_server.py"
if errorlevel 1 (
    echo     [报错] 任务 "启动 pinned_cluster_server" 启动或执行异常，返回错误码 ^(ErrorLevel^): %errorlevel%
    set /a ERR_COUNT+=1
) else (
    set /a OK_COUNT+=1
)
:STEP_DONE_7

:: 8. 启动 window_list_server (异步启动后继续)
echo [8/11] 正在启动 window_list_server [异步启动后继续] ...
if not exist "%USERPROFILE%\Desktop\Hotkey-R\Z-Modules\window_list_server.py" (
    echo     [报错] 未找到目标文件: "%USERPROFILE%\Desktop\Hotkey-R\Z-Modules\window_list_server.py"
    set /a ERR_COUNT+=1
    goto :STEP_DONE_8
)
if not exist "%USERPROFILE%\Desktop\Hotkey-R\Z-Modules" (
    echo     [警告] 工作目录不存在，将使用默认目录: "%USERPROFILE%\Desktop\Hotkey-R\Z-Modules"
    set /a WARN_COUNT+=1
)
where pythonw >nul 2>&1
if errorlevel 1 (
    echo     [报错] 未在系统 PATH 中检测到 pythonw.exe，无法启动 Python 后台服务！
    set /a ERR_COUNT+=1
    goto :STEP_DONE_8
)
start "" /d "%USERPROFILE%\Desktop\Hotkey-R\Z-Modules" pythonw "window_list_server.py"
if errorlevel 1 (
    echo     [报错] 任务 "启动 window_list_server" 启动或执行异常，返回错误码 ^(ErrorLevel^): %errorlevel%
    set /a ERR_COUNT+=1
) else (
    set /a OK_COUNT+=1
)
:STEP_DONE_8

:: 9. 启动 prompt_server (异步启动后继续)
echo [9/11] 正在启动 prompt_server [异步启动后继续] ...
if not exist "%USERPROFILE%\Desktop\Hotkey-R\Z-Python\AI\prompt-manager\prompt_server.py" (
    echo     [报错] 未找到目标文件: "%USERPROFILE%\Desktop\Hotkey-R\Z-Python\AI\prompt-manager\prompt_server.py"
    set /a ERR_COUNT+=1
    goto :STEP_DONE_9
)
if not exist "%USERPROFILE%\Desktop\Hotkey-R\Z-Python\AI\prompt-manager" (
    echo     [警告] 工作目录不存在，将使用默认目录: "%USERPROFILE%\Desktop\Hotkey-R\Z-Python\AI\prompt-manager"
    set /a WARN_COUNT+=1
)
where pythonw >nul 2>&1
if errorlevel 1 (
    echo     [报错] 未在系统 PATH 中检测到 pythonw.exe，无法启动 Python 后台服务！
    set /a ERR_COUNT+=1
    goto :STEP_DONE_9
)
start "" /d "%USERPROFILE%\Desktop\Hotkey-R\Z-Python\AI\prompt-manager" pythonw "prompt_server.py"
if errorlevel 1 (
    echo     [报错] 任务 "启动 prompt_server" 启动或执行异常，返回错误码 ^(ErrorLevel^): %errorlevel%
    set /a ERR_COUNT+=1
) else (
    set /a OK_COUNT+=1
)
:STEP_DONE_9

:: 10. 启动 Hotkey-R (异步启动后继续)
echo [10/11] 正在启动 Hotkey-R [异步启动后继续] ...
if not exist "%USERPROFILE%\Desktop\Hotkey-R\raymond_hotkey.ahk" (
    echo     [报错] 未找到目标文件: "%USERPROFILE%\Desktop\Hotkey-R\raymond_hotkey.ahk"
    set /a ERR_COUNT+=1
    goto :STEP_DONE_10
)
if not exist "%USERPROFILE%\Desktop\Hotkey-R" (
    echo     [警告] 工作目录不存在，将使用默认目录: "%USERPROFILE%\Desktop\Hotkey-R"
    set /a WARN_COUNT+=1
)
start "" /d "%USERPROFILE%\Desktop\Hotkey-R" "%USERPROFILE%\Desktop\Hotkey-R\raymond_hotkey.ahk"
if errorlevel 1 (
    echo     [报错] 任务 "启动 Hotkey-R" 启动或执行异常，返回错误码 ^(ErrorLevel^): %errorlevel%
    set /a ERR_COUNT+=1
) else (
    set /a OK_COUNT+=1
)
:STEP_DONE_10

:: 11. 启动 run (异步启动后继续)
echo [11/11] 正在启动 run [异步启动后继续] ...
if not exist "%USERPROFILE%\Desktop\Hotkey-R\English-Learning\image\Google-Lens\run.vbs" (
    echo     [报错] 未找到目标文件: "%USERPROFILE%\Desktop\Hotkey-R\English-Learning\image\Google-Lens\run.vbs"
    set /a ERR_COUNT+=1
    goto :STEP_DONE_11
)
if not exist "%USERPROFILE%\Desktop\Hotkey-R\English-Learning\image\Google-Lens" (
    echo     [警告] 工作目录不存在，将使用默认目录: "%USERPROFILE%\Desktop\Hotkey-R\English-Learning\image\Google-Lens"
    set /a WARN_COUNT+=1
)
start "" /d "%USERPROFILE%\Desktop\Hotkey-R\English-Learning\image\Google-Lens" "%USERPROFILE%\Desktop\Hotkey-R\English-Learning\image\Google-Lens\run.vbs"
if errorlevel 1 (
    echo     [报错] 任务 "启动 run" 启动或执行异常，返回错误码 ^(ErrorLevel^): %errorlevel%
    set /a ERR_COUNT+=1
) else (
    set /a OK_COUNT+=1
)
:STEP_DONE_11

echo ========================================================
echo 执行汇总: 成功 %OK_COUNT%/11 项 ^| 报错 %ERR_COUNT% 项 ^| 警告 %WARN_COUNT% 项
if %ERR_COUNT% gtr 0 (
    echo [异常提示] 以上列表中有 %ERR_COUNT% 项出现报错，请检查上方 [报错] 信息！
)
echo ========================================================
echo 终端已保持打开（不自动关闭、无倒计时），上方已保留完整运行与报错日志。
echo 如需关闭窗口，请直接点击右上角 × 或按任意键退出...
pause >nul
