# Hotkey-R Codebase — 第 3/3 卷 (完整模块化代码归档)

> **生成时间**：2026-12-26 14:56:55  
> **根目录位置**：`C:\Users\raymond\Desktop\Hotkey-R`  
> **当前分卷**：`all-AHKs-part3.md`（序号 **33 ~ 52** | **20** 个文件 | **8534** 行 | 源码大小 **302.1 KB**）  
> **全局总计**：共 **3** 卷 | **52** 个模块与脚本 | 总行数：**24893** 行 | 源码总大小：**943.45 KB**  

---

## 📦 分卷总览 (Volume Map)

| 分卷 | 文件名 | 序号范围 | 文件数 | 代码行数 | 源码大小 (KB) |
| :---: | :--- | :---: | :---: | :---: | :---: |
| 1/3 | `all-AHKs-part1.md` | 01 ~ 18 | 18 | 7424 | 307.86 |
| 2/3 | `all-AHKs-part2.md` | 19 ~ 32 | 14 | 8935 | 333.49 |
| 3/3 | `all-AHKs-part3.md` **(当前卷)** | 33 ~ 52 | 20 | 8534 | 302.1 |

---

## 📑 本卷模块与文件索引 (Part 3/3)

| 序号 | 文件名 | 相对路径 | 文件类型 | 大小 (KB) | 代码行数 |
| :---: | :--- | :--- | :---: | :---: | :---: |
| 33 | `HkAutoReload.ahk` | `Z-Modules\Hotkeys\HkAutoReload.ahk` | AutoHotkey 脚本 | 12.08 | 290 |
| 34 | `HkFunctionKeys.ahk` | `Z-Modules\Hotkeys\HkFunctionKeys.ahk` | AutoHotkey 脚本 | 11.12 | 430 |
| 35 | `HkMouseAndSideButtons.ahk` | `Z-Modules\Hotkeys\HkMouseAndSideButtons.ahk` | AutoHotkey 脚本 | 21.23 | 585 |
| 36 | `HkMultiTap.ahk` | `Z-Modules\Hotkeys\HkMultiTap.ahk` | AutoHotkey 脚本 | 2.75 | 117 |
| 37 | `HkPrefixLayers.ahk` | `Z-Modules\Hotkeys\HkPrefixLayers.ahk` | AutoHotkey 脚本 | 5.16 | 182 |
| 38 | `HkState.ahk` | `Z-Modules\Hotkeys\HkState.ahk` | AutoHotkey 脚本 | 9.75 | 279 |
| 39 | `HkWindowAndTile.ahk` | `Z-Modules\Hotkeys\HkWindowAndTile.ahk` | AutoHotkey 脚本 | 17.73 | 559 |
| 40 | `WtmAutoTile.ahk` | `Z-Modules\WindowTileManager\WtmAutoTile.ahk` | AutoHotkey 脚本 | 25.7 | 684 |
| 41 | `WtmGeometry.ahk` | `Z-Modules\WindowTileManager\WtmGeometry.ahk` | AutoHotkey 脚本 | 19.98 | 503 |
| 42 | `WtmPinManager.ahk` | `Z-Modules\WindowTileManager\WtmPinManager.ahk` | AutoHotkey 脚本 | 15.17 | 433 |
| 43 | `WtmState.ahk` | `Z-Modules\WindowTileManager\WtmState.ahk` | AutoHotkey 脚本 | 7.62 | 196 |
| 44 | `WtmTileActions.ahk` | `Z-Modules\WindowTileManager\WtmTileActions.ahk` | AutoHotkey 脚本 | 35.25 | 969 |
| 45 | `WtmWinUtil.ahk` | `Z-Modules\WindowTileManager\WtmWinUtil.ahk` | AutoHotkey 脚本 | 15.99 | 498 |
| 46 | `icon_layout.py` | `Z-Modules\icon_layout\icon_layout.py` | Python 脚本 | 53.15 | 1386 |
| 47 | `icon_layout_config.json` | `Z-Modules\icon_layout\icon_layout_config.json` | JSON 配置文件 | 0.15 | 8 |
| 48 | `run_test_Python.bat` | `Z-Modules\icon_layout\run_test_Python.bat` | Windows 批处理 | 2.01 | 75 |
| 49 | `run_symbol.vbs` | `Z-Modules\symbol-input\run_symbol.vbs` | VBScript 脚本 | 0.4 | 13 |
| 50 | `run_test_Python.bat` | `Z-Modules\symbol-input\run_test_Python.bat` | Windows 批处理 | 1.8 | 70 |
| 51 | `symbol_input.py` | `Z-Modules\symbol-input\symbol_input.py` | Python 脚本 | 42.82 | 1111 |
| 52 | `symbols_config.json` | `Z-Modules\symbol-input\symbols_config.json` | JSON 配置文件 | 2.26 | 146 |

---

## 💻 本卷代码正文详情 (Part 3/3)

### 33. `Z-Modules\Hotkeys\HkAutoReload.ahk`

* **文件名**：`HkAutoReload.ahk`
* **相对路径**：`Z-Modules\Hotkeys\HkAutoReload.ahk`
* **绝对路径**：`C:\Users\raymond\Desktop\Hotkey-R\Z-Modules\Hotkeys\HkAutoReload.ahk`
* **文件类型**：AutoHotkey 脚本 (`.ahk`)
* **代码行数**：290 行

````autohotkey
#Requires AutoHotkey v2.0
; ==============================================================================
; 文件: Z-Modules\Hotkeys\HkAutoReload.ahk
; 说明: 代码编辑器 Ctrl+S 保存语法自检与 AHK / Python 双热重载引擎
; ==============================================================================

#HotIf IsScriptEditorActive()
~^s:: {
    HandleEditorSave()
}
#HotIf

IsScriptEditorActive() {
    if !WinActive("A")
        return false
    try {
        title := WinGetTitle("A")
        process := WinGetProcessName("A")
    } catch {
        return false
    }

    if (title == "")
        return false

    static editorPattern := "i)^(notepad|notepad\+\+|code|cursor|windsurf|sublime_text|scite|codium|zed|fleet|atom|hbuilderx|devenv|pycharm.*|idea.*|webstorm.*|clion.*|rider.*)\.exe$"
    if !RegExMatch(process, editorPattern)
        return false

    scriptBaseName := RegExReplace(A_ScriptName, "\.[^.]+$", "")
    isAhk := InStr(title, ".ahk") || InStr(title, A_ScriptName) || InStr(title, scriptBaseName)
    isPy  := InStr(title, ".py")

    return isAhk || isPy
}

HandleEditorSave() {
    Sleep(250)
    if !WinActive("A")
        return

    try {
        title := WinGetTitle("A")
    } catch {
        return
    }

    scriptBaseName := RegExReplace(A_ScriptName, "\.[^.]+$", "")
    isAhk := InStr(title, ".ahk") || InStr(title, A_ScriptName) || InStr(title, scriptBaseName)
    isPy  := InStr(title, ".py")

    if (isAhk) {
        AutoReloadScript()
    } else if (isPy) {
        AutoReloadPythonScript(title)
    }
}

AutoReloadScript() {
    exe := SysUtils.GetAhkExe()
    validateCmd := '"' exe '" /validate /ErrorStdOut "' A_ScriptFullPath '"'

    exitCode := 0
    errDetail := ""
    try {
        shell := ComObject("WScript.Shell")
        exec := shell.Exec(validateCmd)
        while (exec.Status == 0) {
            Sleep(15)
        }
        exitCode := exec.ExitCode
        errDetail := Trim(exec.StdErr.ReadAll(), " `t`r`n")
    } catch {
        try {
            exitCode := RunWait(validateCmd, , "Hide")
        } catch {
            exitCode := -1
        }
    }

    if (exitCode != 0) {
        msg := "⚠️ AHK 脚本语法检测未通过，取消自动重载以防止崩溃！"
        if (errDetail != "")
            msg .= "`n" . errDetail
        else
            msg .= "`n请检查刚刚修改的代码语法后再次保存。"
        SysUtils.ShowReloadFailedGui(msg)
        return
    }

    try {
        FileOpen(PATH_ReloadFlag, "w").Write("1")
    }

    Reload()
}

AutoReloadPythonScript(activeTitle) {
    targetPyName := ""
    if RegExMatch(activeTitle, "i)([a-zA-Z0-9_\-\.]+\.py)", &mName) {
        targetPyName := mName[1]
    }

    targetPyPath := ResolvePythonScriptPath(targetPyName, activeTitle)
    if (targetPyPath == "" || !FileExist(targetPyPath)) {
        if InStr(activeTitle, "lens_server") {
            targetPyPath := APP_GoogleLensServerPy
            targetPyName := "lens_server.py"
        } else if InStr(activeTitle, "notification_server") {
            targetPyPath := APP_NotificationServerPy
            targetPyName := "notification_server.py"
        } else if InStr(activeTitle, "window_list_server") {
            targetPyPath := APP_WindowListServerPy
            targetPyName := "window_list_server.py"
        } else if InStr(activeTitle, "pinned_cluster_server") {
            targetPyPath := APP_PinnedClusterServerPy
            targetPyName := "pinned_cluster_server.py"
        } else if InStr(activeTitle, "prompt_server") {
            targetPyPath := APP_PromptServerPy
            targetPyName := "prompt_server.py"
        } else if InStr(activeTitle, "bat_launcher_builder") {
            targetPyPath := APP_BatLauncherBuilderPy
            targetPyName := "bat_launcher_builder.py"
        } else if InStr(activeTitle, "vbs_launcher_builder") {
            targetPyPath := APP_VbsLauncherBuilderPy
            targetPyName := "vbs_launcher_builder.py"
        } else if InStr(activeTitle, "code-pack-script-generator") {
            targetPyPath := APP_CodePackGeneratorPy
            targetPyName := "code-pack-script-generator.py"
        } else if InStr(activeTitle, "codes_pack") {
            targetPyPath := APP_CodePacker
            targetPyName := "codes_pack.py"
        }
    }

    if (targetPyPath != "" && FileExist(targetPyPath)) {
        SplitPath(targetPyPath, &pyFileName, &pyDir)
        pyExe := ResolvePythonInterpreter(pyDir)

        checkCmd := '"' pyExe '" -m py_compile "' targetPyPath '"'
        exitCode := 0
        try {
            exitCode := RunWait(checkCmd, pyDir, "Hide")
        } catch {
            exitCode := -1
        }

        if (exitCode != 0) {
            SysUtils.ShowReloadFailedGui("⚠️ Python 语法检测未通过，取消热重载！`n文件：" . pyFileName . "`n请检查刚刚修改的 Python 代码语法后重新保存。")
            return
        }

        if (pyFileName = "notification_server.py") {
            RestartPythonProcessByScript(pyFileName, targetPyPath, pyDir)
            Sleep(250)
            SysUtils.ShowTip("🔔 " . pyFileName . " 语法检测通过！`n独立通知中心已自动热重载完成。", -2200)
        } else if (pyFileName = "window_list_server.py") {
            RestartPythonProcessByScript(pyFileName, targetPyPath, pyDir)
            Sleep(250)
            SysUtils.ShowTip("🪟 " . pyFileName . " 语法检测通过！`n桌面窗口列表服务已自动热重载完成。", -2200)
        } else if (pyFileName = "pinned_cluster_server.py") {
            RestartPythonProcessByScript(pyFileName, targetPyPath, pyDir)
            Sleep(250)
            SysUtils.ShowTip("📌 " . pyFileName . " 语法检测通过！`n固定悬浮图标服务已自动热重载完成。", -2200)
        } else if (pyFileName = "prompt_server.py") {
            RestartPythonProcessByScript(pyFileName, targetPyPath, pyDir)
            Sleep(250)
            SysUtils.ShowTip("📝 " . pyFileName . " 语法检测通过！`n提示词管理服务已自动热重载完成。", -2200)
        } else if (pyFileName = "lens_server.py") {
            RestartLensServerProcess()
            SysUtils.ShowTip("🐍 " . pyFileName . " 语法检测通过！`nGoogle Lens 后台服务已自动热重载完成。", -2500)
        } else if (pyFileName = "translator-en.py") {
            RestartPythonProcessByScript(pyFileName, targetPyPath, pyDir)
            Sleep(250)
            SysUtils.ShowTip("🐍 " . pyFileName . " 语法检测通过！`n英英词典服务后台已自动热重载完成。", -2500)
        } else if (pyFileName = "translator-cn.py") {
            RestartPythonProcessByScript(pyFileName, targetPyPath, pyDir)
            Sleep(250)
            SysUtils.ShowTip("🐍 " . pyFileName . " 语法检测通过！`n中英翻译服务后台已自动热重载完成。", -2500)
        } else if (pyFileName = "replace.py") {
            RestartPythonProcessByScript(pyFileName, targetPyPath, pyDir)
            Sleep(250)
            SysUtils.ShowTip("🐍 " . pyFileName . " 语法检测通过！`n划词替换翻译服务已自动热重载完成。", -2500)
        } else {
            reloaded := RestartPythonProcessByScript(pyFileName, targetPyPath, pyDir, false)
            if reloaded {
                SysUtils.ShowTip("🐍 " . pyFileName . " 语法检测通过并已自动热重启！", -2200)
            } else {
                SysUtils.ShowTip("✅ " . pyFileName . " 语法检测通过，代码保存成功！", -1800)
            }
        }
    } else {
        SysUtils.ShowTip("✅ Python 代码已保存", -1500)
    }
}

ResolvePythonScriptPath(pyName, fullTitle) {
    if RegExMatch(fullTitle, 'i)([a-zA-Z]:\\[^:*?"<>|\r\n]+\.py)', &mPath) {
        if FileExist(mPath[1])
            return mPath[1]
    }

    if (pyName == "")
        return ""

    global APP_GoogleLensServerPy, APP_NotificationServerPy, APP_WindowListServerPy, APP_PinnedClusterServerPy, APP_PromptServerPy, APP_PWAManagerPy, APP_LauncherManagerPy, APP_BatLauncherBuilderPy, APP_VbsLauncherBuilderPy
    global APP_TranslatorEnPy, APP_TranslatorCnPy, APP_TranslateReplacePy, APP_CodePacker, APP_CodePackGeneratorPy, APP_CreateBlank, APP_CreateShortcut, APP_CopyTemplate, APP_AssetsGalleryMd, APP_SymbolInputPy

    knownPaths := [
        IsSet(APP_NotificationServerPy) ? APP_NotificationServerPy : "",
        A_ScriptDir "\Z-Modules\notification_server.py",
        IsSet(APP_WindowListServerPy) ? APP_WindowListServerPy : "",
        A_ScriptDir "\Z-Modules\window_list_server.py",
        IsSet(APP_PinnedClusterServerPy) ? APP_PinnedClusterServerPy : "",
        A_ScriptDir "\Z-Modules\pinned_cluster_server.py",
        IsSet(APP_PromptServerPy) ? APP_PromptServerPy : "",
        A_ScriptDir "\Z-Python\AI\prompt-manager\prompt_server.py",
        IsSet(APP_BatLauncherBuilderPy) ? APP_BatLauncherBuilderPy : "",
        A_ScriptDir "\Z-Python\launcher\bat_launcher_builder\bat_launcher_builder.py",
        IsSet(APP_VbsLauncherBuilderPy) ? APP_VbsLauncherBuilderPy : "",
        A_ScriptDir "\Z-Python\launcher\vbs_launcher_builder\vbs_launcher_builder.py",
        IsSet(APP_GoogleLensServerPy) ? APP_GoogleLensServerPy : "",
        A_ScriptDir "\English-Learning\image\Google-lens\lens_server.py",
        IsSet(APP_TranslatorEnPy) ? APP_TranslatorEnPy : "",
        IsSet(APP_TranslatorCnPy) ? APP_TranslatorCnPy : "",
        IsSet(APP_TranslateReplacePy) ? APP_TranslateReplacePy : "",
        IsSet(APP_PWAManagerPy) ? APP_PWAManagerPy : "",
        IsSet(APP_LauncherManagerPy) ? APP_LauncherManagerPy : "",
        IsSet(APP_SymbolInputPy) ? APP_SymbolInputPy : "",
        A_ScriptDir "\Z-Modules\symbol-input\symbol_input.py",
        A_ScriptDir "\Z-Modules\icon_layout\icon_layout.py",
        IsSet(APP_AssetsGalleryMd) ? APP_AssetsGalleryMd : "",
        IsSet(APP_CodePacker) ? APP_CodePacker : "",
        A_ScriptDir "\Z-Python\codes\codes_pack\codes_pack.py",
        IsSet(APP_CodePackGeneratorPy) ? APP_CodePackGeneratorPy : "",
        A_ScriptDir "\Z-Python\codes\code-pack-script-generator\code-pack-script-generator.py",
        IsSet(APP_CreateBlank) ? APP_CreateBlank : "",
        A_ScriptDir "\Z-Python\project-create\create_new_blank\create_blank.py",
        IsSet(APP_CreateShortcut) ? APP_CreateShortcut : "",
        A_ScriptDir "\Z-Python\project-create\create_shortcuts\make_shortcuts.py",
        IsSet(APP_CopyTemplate) ? APP_CopyTemplate : "",
        A_ScriptDir "\Z-Python\project-create\copy-developer-template\copy_template.py"
    ]

    for p in knownPaths {
        if (p != "" && InStr(p, pyName) && FileExist(p))
            return p
    }

    Loop Files, A_ScriptDir "\" pyName, "R" {
        return A_LoopFileFullPath
    }

    return ""
}

ResolvePythonInterpreter(workDir) {
    candidates := [
        workDir "\venv\Scripts\python.exe",
        A_ScriptDir "\venv\Scripts\python.exe",
        A_ScriptDir "\.venv\Scripts\python.exe"
    ]
    for p in candidates {
        if FileExist(p)
            return p
    }

    Loop Files, EnvGet("LOCALAPPDATA") "\Programs\Python\Python*\python.exe", "D" {
        if FileExist(A_LoopFileFullPath)
            return A_LoopFileFullPath
    }
    Loop Files, A_ProgramFiles "\Python*\python.exe", "D" {
        if FileExist(A_LoopFileFullPath)
            return A_LoopFileFullPath
    }
    return "python.exe"
}

RestartPythonProcessByScript(scriptName, scriptPath, workDir, restartIfNotFound := true) {
    psKill := "Get-CimInstance Win32_Process | Where-Object { $_.CommandLine -like '*" . scriptName . "*' } | ForEach-Object { Stop-Process -Id $_.ProcessId -Force -ErrorAction SilentlyContinue }"
    try RunWait('powershell.exe -NoProfile -WindowStyle Hidden -Command "' . psKill . '"', , "Hide")
    Sleep(120)

    if (restartIfNotFound) {
        pywExe := SysUtils.ResolveValidPythonw(workDir)
        try Run('"' pywExe '" "' scriptPath '"', workDir, "Hide")
        return true
    }
    return false
}
````

---

### 34. `Z-Modules\Hotkeys\HkFunctionKeys.ahk`

* **文件名**：`HkFunctionKeys.ahk`
* **相对路径**：`Z-Modules\Hotkeys\HkFunctionKeys.ahk`
* **绝对路径**：`C:\Users\raymond\Desktop\Hotkey-R\Z-Modules\Hotkeys\HkFunctionKeys.ahk`
* **文件类型**：AutoHotkey 脚本 (`.ahk`)
* **代码行数**：430 行

````autohotkey
#Requires AutoHotkey v2.0
; ==============================================================================
; 文件: Z-Modules\Hotkeys\HkFunctionKeys.ahk
; 说明: F1~F13 功能键、标点长短按 (; ' = [)、End/PgUp/PgDn/Alt+Z/X/Left 与滚轮映射
; ==============================================================================

; --- F1：短按复制并呼出面板 / 长按全选复制并呼出面板 ---
$F1::HandleF1Key()

HandleF1Key(*) {
    static isF1Held := false
    if (isF1Held)
        return

    isF1Held := true
    try {
        if KeyWait("F1", "T0.28") {
            ManualCopyAndShowIcons("^c")
        } else {
            SelectAllCopyAndShowIcons()
            KeyWait("F1", "T3.0")
        }
    } finally {
        isF1Held := false
    }
}

; --- F3：短按粘贴 (^v) / 长按全选再粘贴 (^a -> ^v) ---
$F3::HandleF3Key()

HandleF3Key(*) {
    global F3_LONG_PRESS_MS
    static isF3Held := false

    if (isF3Held)
        return

    isF3Held := true
    holdMs := IsSet(F3_LONG_PRESS_MS) ? F3_LONG_PRESS_MS : 280

    try {
        if KeyWait("F3", "T" . (holdMs / 1000.0)) {
            Send("^v")
        } else {
            SendEvent("{Blind}{Ctrl Up}{Shift Up}{Alt Up}{LWin Up}{RWin Up}")
            Sleep(15)
            SendEvent("^a")
            Sleep(45)
            SendEvent("^v")
            KeyWait("F3", "T3.0")
        }
    } finally {
        isF3Held := false
    }
}

; --- F4：短按全选 (^a) / 长按极速切换输入法 ---
$F4::HandleF4Key()

HandleF4Key(*) {
    global F4_LONG_PRESS_MS
    static isF4Held := false

    if (isF4Held)
        return

    isF4Held := true
    holdMs := IsSet(F4_LONG_PRESS_MS) ? F4_LONG_PRESS_MS : 240

    try {
        if KeyWait("F4", "T" . (holdMs / 1000.0)) {
            Send("^a")
        } else {
            SysUtils.SwitchInputMethod(true)
            KeyWait("F4", "T3.0")
        }
    } finally {
        isF4Held := false
    }
}

F5::Send("^z")

; --- F6：短按 Snipaste 贴图 (Alt+Shift+;) / 长按 PixPin 截图 (Ctrl+1) ---
$F6::HandleF6Key()

HandleF6Key(*) {
    global g_FloatingGuisActive, g_IsPromptGuiVisible
    static isF6Held := false

    if (isF6Held)
        return

    isF6Held := true
    try {
        if KeyWait("F6", "T0.28") {
            if (g_FloatingGuisActive || g_IsPromptGuiVisible)
                RadialCluster.HideAll()
            SendInput("!+;")
        } else {
            if (g_FloatingGuisActive || g_IsPromptGuiVisible)
                RadialCluster.HideAll()
            SendInput("^1")
            KeyWait("F6", "T3.0")
        }
    } finally {
        isF6Held := false
    }
}

~!;::
~!+;::RadialCluster.HideAll()

; --- 分号 (;)：短按输出分号 / 长按 Shift+Enter ---
$`;:: {
    global SEMICOLON_LONG_PRESS_MS
    if KeyWait(";", "T" . (SEMICOLON_LONG_PRESS_MS / 1000.0)) {
        Send("{Blind}{vkBA}")
    } else {
        Send("+{Enter}")
        KeyWait(";", "T3.0")
    }
}

; --- 单引号 (') / 等号 (=)：长按切换输入法 ---
$vkDE::HandleApostropheKey()

HandleApostropheKey(*) {
    global APOSTROPHE_LONG_PRESS_MS
    holdMs := IsSet(APOSTROPHE_LONG_PRESS_MS) ? APOSTROPHE_LONG_PRESS_MS : 240
    HandleLongPressKey("vkDE", holdMs, () => SysUtils.SwitchInputMethod(true))
}

$vkBB::HandleEqualKey()

HandleEqualKey(*) {
    global EQUAL_LONG_PRESS_MS
    holdMs := IsSet(EQUAL_LONG_PRESS_MS) ? EQUAL_LONG_PRESS_MS : 240
    HandleLongPressKey("vkBB", holdMs, () => SysUtils.SwitchInputMethod(true))
}

; --- 左方括号 ([)：长按呼出提示词面板 ---
$vkDB::HandleLBracketKey()

HandleLBracketKey(*) {
    global LBRACKET_LONG_PRESS_MS
    holdMs := IsSet(LBRACKET_LONG_PRESS_MS) ? LBRACKET_LONG_PRESS_MS : 240
    HandleLongPressKey("vkDB", holdMs, () => PromptManager.Show())
}

; --- F7：零延迟发送 Alt+; ---
$F7:: {
    global g_FloatingGuisActive, g_IsPromptGuiVisible
    if (g_FloatingGuisActive || g_IsPromptGuiVisible) {
        g_FloatingGuisActive := false
        g_IsPromptGuiVisible := false
        if (RadialCluster.gui)
            try RadialCluster.gui.Hide()
        SetTimer(() => RadialCluster.HideAll(), -1)
    }
    SendInput("!;")
}

; --- F8：短按单图 Google Lens / 长按 0.45s 批量归档 ---
$F8:: {
    if !KeyWait("F8", "T0.45") {
        RadialCluster.HideAll()
        TriggerBatchGoogleLens()
        KeyWait("F8", "T3.0")
    } else {
        RadialCluster.HideAll()
        SendEvent("{Blind}{Ctrl Up}{Shift Up}{Alt Up}")
        Sleep(20)
        TriggerGoogleLensPwa()
    }
}

; --- 常规功能热键 (Alt+' Lens / F10 英英词典 / F11 翻译替换) ---
!'::TriggerGoogleLensPwa()

$F10::
$!+\::TriggerEnglishDictFromClipboard()

$F11::TranslateSelected()

; --- F12：单击任务管理器 (^+{Esc}) / 快速 4 连击运行 start-with-windows.bat ---
$F12::HandleF12Key()

HandleF12Key(*) {
    global g_F12TapCount
    KeyWait("F12", "T2.0")

    g_F12TapCount++

    if (g_F12TapCount >= 4) {
        g_F12TapCount := 0
        SetTimer(ProcessSingleF12, 0)
        RunStartWithWindowsBat()
        return
    }

    SetTimer(ProcessSingleF12, -300)
}

ProcessSingleF12() {
    global g_F12TapCount
    tapCount := g_F12TapCount
    g_F12TapCount := 0

    if (tapCount == 1) {
        Send("^+{Esc}")
    }
}

RunStartWithWindowsBat() {
    global APP_StartWithWindows
    batPath := (IsSet(APP_StartWithWindows) && APP_StartWithWindows != "")
        ? APP_StartWithWindows
        : (A_ScriptDir "\.bat\start-with-windows.bat")

    if !FileExist(batPath) {
        SysUtils.ShowTip("❌ File not found: " . batPath, -2500)
        return
    }

    ; Share the exact same 10-second exclusive lock file with f12_guard.exe
    lockFile := A_Temp "\HotkeyR_StartWithWindows.lock"
    nowTick := DllCall("Kernel32\GetTickCount64", "UInt64")
    acquired := false

    Loop 6 {
        try {
            f := FileOpen(lockFile, "rw -rwd", "UTF-8-RAW")
            try {
                content := Trim(f.Read(), " `t`r`n")
                if (content != "" && IsInteger(content)) {
                    lastTick := Integer(content)
                    if (lastTick > 0 && nowTick >= lastTick && (nowTick - lastTick) < 10000) {
                        return
                    }
                }
                f.Length := 0
                f.Pos := 0
                f.Write(String(nowTick))
                acquired := true
                break
            } finally {
                f.Close()
            }
        } catch {
            Sleep(15)
        }
    }

    if (!acquired)
        return

    SplitPath(batPath, , &workDir)
    SysUtils.ShowTip("🚀 Launching start-with-windows.bat ...", -1500)
    Run('"' batPath '" --locked', workDir)
}

; --- F13：启动 Xournal++ ---
$F13::RunXournalPP()

RunXournalPP(*) {
    global APP_XournalPP
    exePath := (IsSet(APP_XournalPP) && APP_XournalPP != "")
        ? APP_XournalPP
        : "C:\Program Files\Xournal++\bin\xournalpp-wrapper.exe"

    if !FileExist(exePath) {
        SysUtils.ShowTip("❌ 找不到文件: " . exePath, -2000)
        return
    }

    SplitPath(exePath, , &workDir)
    try {
        Run('"' exePath '"', workDir)
    } catch as err {
        SysUtils.ShowTip("❌ 启动 Xournal++ 失败: " . err.Message, -2000)
    }
}

TriggerEnglishDictFromClipboard(*) {
    global PORT_EnglishDict, APP_TranslatorEnPy
    RadialCluster.HideAll()

    clipText := Trim(SysUtils.SafeGetClipboard(), " `t`r`n")
    if (clipText == "") {
        SysUtils.ShowTip("⚠️ 剪贴板中无有效文本", -1500)
        return
    }

    res := HttpHelper.Post("http://127.0.0.1:" . PORT_EnglishDict, clipText)
    if (res != "")
        return

    if (IsSet(APP_TranslatorEnPy) && FileExist(APP_TranslatorEnPy)) {
        SplitPath(APP_TranslatorEnPy,, &workDir)
        pywExe := SysUtils.ResolveValidPythonw(workDir)
        Run('"' pywExe '" "' APP_TranslatorEnPy '"', workDir, "Hide")
        SysUtils.ShowTip("🚀 正在唤醒英英词典后端服务...", -2000)

        Loop 15 {
            Sleep(200)
            retryRes := HttpHelper.Post("http://127.0.0.1:" . PORT_EnglishDict, clipText)
            if (retryRes != "")
                return
        }
    }

    SysUtils.ShowTip("⚠️ 呼叫英英词典失败，请确认 translator-en.py 已运行于端口 " . PORT_EnglishDict, -2500)
}

; --- End：单击单窗跨屏防误触 / 快速 4 连击双屏所有窗口对调 ---
$End::HandleEndKey()

HandleEndKey() {
    global g_EndTapCount, g_EndIsTextMode

    isEditing := (A_Cursor = "IBeam" || CaretGetPos(&cx, &cy))
    if isEditing {
        Send("{End}")
        g_EndIsTextMode := true
    }

    g_EndTapCount++

    if (g_EndTapCount >= 4) {
        g_EndTapCount := 0
        g_EndIsTextMode := false
        SetTimer(ProcessSingleEnd, 0)
        WindowTileManager.SwapMonitors()
        return
    }

    SetTimer(ProcessSingleEnd, -280)
}

ProcessSingleEnd() {
    global g_EndTapCount, g_EndIsTextMode
    tapCount := g_EndTapCount
    wasTextMode := g_EndIsTextMode

    g_EndTapCount := 0
    g_EndIsTextMode := false

    if (wasTextMode)
        return

    if (tapCount == 1) {
        ExecuteSingleEndMove()
    }
}

ExecuteSingleEndMove() {
    if (MonitorGetCount() < 2) {
        SysUtils.ShowTip("ℹ 当前仅有 1 个显示器，无需跨屏移动", -1200)
        return
    }

    actHwnd := WinActive("A")
    if (!actHwnd || !WinExist("ahk_id " . actHwnd))
        return

    class := WinGetClass("ahk_id " . actHwnd)
    if (class == "Progman" || class == "WorkerW" || class == "Shell_TrayWnd"
     || class == "Shell_SecondaryTrayWnd" || class == "Windows.UI.Core.CoreWindow"
     || InStr(class, "Popup") || class == "XamlExplorerHostIslandWindow") {
        return
    }

    SendEvent("{Blind}{LWin Up}{RWin Up}{Shift Up}{Ctrl Up}{Alt Up}")
    Sleep(20)

    Send("#+{Right}")
    Sleep(120)
    try WinMaximize("ahk_id " . actHwnd)

    SysUtils.ShowTip("➡️ 窗口已移至另一屏幕并最大化", -1200)
}

; --- 翻页与快捷复制/投递 ---
PgUp:: {
    if (g_IsImageReady || g_IsTextReady || SysUtils.SafeGetClipboard() != "") {
        TriggerUpload()
    } else {
        SysUtils.ShowTip("剪贴板中无有效图片或文本")
    }
}

PgDn:: {
    Send("{Ctrl Up}{Shift Up}{Alt Up}")
    Sleep(20)
    SendInput("^a")
    Sleep(35)
    SendInput("^v")
}

!z:: {
    KeyWait("z", "T2.0")
    SelectAllCopyAndShowIcons()
    SendEvent("{Blind}{LAlt up}{RAlt up}{Alt up}")
}

!x:: {
    KeyWait("x", "T2.0")
    ManualCopyAndShowIcons("^c")
}

; --- Alt+Left 智能回退 / Alt 释放防粘滞 / 全局快捷键 / 滚轮收起浮窗 ---
$!Left::NavigateBackUnderMouse(false)

~*Alt up:: {
    SendEvent("{Blind}{LAlt up}{RAlt up}{Alt up}")
}

#+g:: {
    if (g_IsImageReady || g_IsTextReady || SysUtils.SafeGetClipboard() != "") {
        TriggerUpload()
    }
}

^+y::TriggerYouGlish()

~WheelUp::
~WheelDown:: {
    RadialCluster.HideAll()
}
````

---

### 35. `Z-Modules\Hotkeys\HkMouseAndSideButtons.ahk`

* **文件名**：`HkMouseAndSideButtons.ahk`
* **相对路径**：`Z-Modules\Hotkeys\HkMouseAndSideButtons.ahk`
* **绝对路径**：`C:\Users\raymond\Desktop\Hotkey-R\Z-Modules\Hotkeys\HkMouseAndSideButtons.ahk`
* **文件类型**：AutoHotkey 脚本 (`.ahk`)
* **代码行数**：585 行

````autohotkey
#Requires AutoHotkey v2.0
; ==============================================================================
; 文件: Z-Modules\Hotkeys\HkMouseAndSideButtons.ahk
; 说明: 鼠标右键长按/三击引擎、侧键 AppsKey(Menu) 与 Home 长短按及组合键防卡死状态机
; ==============================================================================

; --- 1. 鼠标右键长按 / 三击智能感知引擎 ---
#HotIf (A_IsSuspended || A_IsPaused || g_IsScriptPaused)

#SuspendExempt
~*RButton::HandlePausedRButtonTap()
#SuspendExempt False

#HotIf

#HotIf !(A_IsSuspended || A_IsPaused || g_IsScriptPaused) && !GetKeyState("LButton", "P") && !IsAppsKeySideButtonActive() && !IsHomeSideButtonActive() && !RadialCluster.IsMouseInPanel()

$RButton::HandleRButton()

#HotIf

HandlePausedRButtonTap() {
    global g_PausedRButtonTapCount, g_PausedRButtonLastTime

    now := A_TickCount
    if (g_PausedRButtonLastTime > 0 && (now - g_PausedRButtonLastTime > 450)) {
        g_PausedRButtonTapCount := 0
    }
    g_PausedRButtonLastTime := now
    g_PausedRButtonTapCount++

    if (g_PausedRButtonTapCount >= 3) {
        g_PausedRButtonTapCount := 0
        g_PausedRButtonLastTime := 0
        SetTimer(() => TripleRButtonAction(), -20)
    }
}

HandleRButton() {
    global RBUTTON_LONG_PRESS_MS, g_RButtonTapCount, g_IsScriptPaused
    global g_LastLButtonUpTime, g_LastLButtonHoldDuration

    if (A_IsSuspended || A_IsPaused || g_IsScriptPaused) {
        SendEvent("{Blind}{RButton Down}")
        KeyWait("RButton", "T10.0")
        SendEvent("{Blind}{RButton Up}")
        HandlePausedRButtonTap()
        return
    }

    wasLButtonLongPressed := (IsSet(g_LastLButtonUpTime) && (A_TickCount - g_LastLButtonUpTime < 200))
                          && (IsSet(g_LastLButtonHoldDuration) && g_LastLButtonHoldDuration >= 200)

    if GetKeyState("Ctrl", "P") || GetKeyState("Alt", "P") || GetKeyState("Shift", "P") || GetKeyState("LWin", "P") || GetKeyState("RWin", "P") || IsAppsKeySideButtonActive() || IsHomeSideButtonActive()
    || wasLButtonLongPressed {
        SendEvent("{Blind}{RButton Down}")
        KeyWait("RButton", "T10.0")
        SendEvent("{Blind}{RButton Up}")
        return
    }

    if WinActive("ahk_exe Snipaste.exe") || WinActive("ahk_exe PixPin.exe")
    || WinActive("ahk_exe SnippingTool.exe") || WinActive("ahk_exe SnippingToolApp.exe") {
        SendEvent("{Blind}{RButton Down}")
        KeyWait("RButton", "T10.0")
        SendEvent("{Blind}{RButton Up}")
        return
    }

    timeout := IsSet(RBUTTON_LONG_PRESS_MS) ? RBUTTON_LONG_PRESS_MS : 300
    dragThreshold := 8
    startTime := A_TickCount

    oldCoord := A_CoordModeMouse
    CoordMode("Mouse", "Screen")
    MouseGetPos(&x0, &y0)
    CoordMode("Mouse", oldCoord)

    isLongPressTriggered := false

    while GetKeyState("RButton", "P") {
        if GetKeyState("LButton", "P") || GetKeyState("LButton") {
            SendEvent("{Blind}{RButton Down}")
            KeyWait("RButton", "T10.0")
            SendEvent("{Blind}{RButton Up}")
            return
        }

        oldCoord := A_CoordModeMouse
        CoordMode("Mouse", "Screen")
        MouseGetPos(&cx, &cy)
        CoordMode("Mouse", oldCoord)

        dist := Sqrt(((cx - x0) ** 2) + ((cy - y0) ** 2))

        if (dist > dragThreshold) {
            SendEvent("{Blind}{RButton Down}")
            KeyWait("RButton", "T10.0")
            SendEvent("{Blind}{RButton Up}")
            return
        }

        if (A_TickCount - startTime >= timeout) {
            isLongPressTriggered := true
            break
        }

        Sleep(12)
    }

    if (isLongPressTriggered) {
        g_RButtonTapCount := 0
        ManualCopyAndShowIcons("^c")
        KeyWait("RButton", "T3.0")
        return
    }

    HandleRButtonTap(true)
}

HandleRButtonTap(sendClick := true) {
    global g_RButtonTapCount
    static lastTapTime := 0

    now := A_TickCount
    if (lastTapTime > 0 && (now - lastTapTime > 380)) {
        g_RButtonTapCount := 0
    }
    lastTapTime := now
    g_RButtonTapCount++

    if (sendClick) {
        SendEvent("{Blind}{RButton}")
    }

    if (g_RButtonTapCount >= 3) {
        g_RButtonTapCount := 0
        lastTapTime := 0
        SetTimer(ResetRButtonTapCount, 0)
        TripleRButtonAction()
        return
    }

    SetTimer(ResetRButtonTapCount, -380)
}

ResetRButtonTapCount() {
    global g_RButtonTapCount := 0
}

; --- 2. 鼠标侧键 (AppsKey / Menu) 长短按与组合键调度 ---
IsAppsKeySideButtonActive() {
    global g_AppsKeyDownTick, g_AppsKeyComboUsed, g_IsAppsKeyHeld
    global g_IsAppsKeyTrailingGraceActive, g_AppsKeyTrailingGraceDeadline
    global g_AppsKeyPassthrough, APPSKEY_MAX_HOLD_MS

    if (g_AppsKeyPassthrough)
        return false

    if (GetKeyState("Shift", "P") || GetKeyState("Ctrl", "P") || GetKeyState("Alt", "P") || GetKeyState("LWin", "P") || GetKeyState("RWin", "P"))
        return false

    maxHoldMs := IsSet(APPSKEY_MAX_HOLD_MS) ? APPSKEY_MAX_HOLD_MS : 3500
    if (g_AppsKeyDownTick > 0 && (A_TickCount - g_AppsKeyDownTick > maxHoldMs)) {
        g_IsAppsKeyHeld                := false
        g_IsAppsKeyTrailingGraceActive := false
        g_AppsKeyDownTick              := 0
        g_AppsKeyComboUsed             := false
        if GetKeyState("AppsKey")
            SendEvent("{Blind}{AppsKey Up}")
        return false
    }

    if (g_IsAppsKeyTrailingGraceActive) {
        if (A_TickCount <= g_AppsKeyTrailingGraceDeadline)
            return true
        g_IsAppsKeyTrailingGraceActive := false
    }

    if (g_IsAppsKeyHeld && GetKeyState("AppsKey", "P"))
        return true

    if GetKeyState("AppsKey", "P")
        return true

    return false
}

#HotIf !(A_IsSuspended || A_IsPaused || g_IsScriptPaused) && IsAppsKeySideButtonActive()

LButton:: {
    global g_AppsKeyComboUsed, g_AppsKeyDownTick, g_IsAppsKeyHeld, g_IsAppsKeyTrailingGraceActive
    global g_LastAppsKeyLButtonFireTick, g_LastAppsKeyComboFireTick
    global g_DragStartX := 0, g_DragStartY := 0, g_DragStartTime := 0, g_DragStartWin := 0
    global APPSKEY_LBUTTON_HOLD_MS, APPSKEY_COMBO_COOLDOWN_MS, APPSKEY_LBUTTON_MIN_CLICK_MS, APPSKEY_MAX_HOLD_MS

    lbtnDownTick := A_TickCount
    maxHoldMs    := IsSet(APPSKEY_MAX_HOLD_MS) ? APPSKEY_MAX_HOLD_MS : 3500

    if (!g_IsAppsKeyTrailingGraceActive && !GetKeyState("AppsKey", "P") && GetKeyState("AppsKey") && (g_AppsKeyDownTick > 0) && (lbtnDownTick - g_AppsKeyDownTick >= maxHoldMs)) {
        g_IsAppsKeyHeld    := false
        g_AppsKeyDownTick  := 0
        g_AppsKeyComboUsed := false
        SendEvent("{Blind}{AppsKey Up}")
        SendEvent("{Blind}{LButton Down}")
        KeyWait("LButton", "T10.0")
        SendEvent("{Blind}{LButton Up}")
        return
    }

    g_AppsKeyComboUsed         := true
    g_LastAppsKeyComboFireTick := lbtnDownTick

    holdMs     := IsSet(APPSKEY_LBUTTON_HOLD_MS) ? APPSKEY_LBUTTON_HOLD_MS : 260
    cooldownMs := IsSet(APPSKEY_COMBO_COOLDOWN_MS) ? APPSKEY_COMBO_COOLDOWN_MS : 450
    minClickMs := IsSet(APPSKEY_LBUTTON_MIN_CLICK_MS) ? APPSKEY_LBUTTON_MIN_CLICK_MS : 20

    if (g_LastAppsKeyLButtonFireTick > 0 && (A_TickCount - g_LastAppsKeyLButtonFireTick < cooldownMs)) {
        KeyWait("LButton", "T0.5")
        g_LastAppsKeyComboFireTick := A_TickCount
        return
    }

    isShortClick := KeyWait("LButton", "T" . (holdMs / 1000.0))
    lbtnDuration := A_TickCount - lbtnDownTick

    if (!isShortClick) {
        g_LastAppsKeyComboFireTick := A_TickCount
        RadialCluster.HideAll()
        WindowListManager.Show()
        KeyWait("LButton", "T10.0")
        g_LastAppsKeyComboFireTick := A_TickCount
    } else {
        if (lbtnDuration < minClickMs)
            return

        nowTick := A_TickCount
        if (g_LastAppsKeyLButtonFireTick > 0 && (nowTick - g_LastAppsKeyLButtonFireTick < cooldownMs))
            return

        g_LastAppsKeyLButtonFireTick := nowTick
        g_LastAppsKeyComboFireTick   := nowTick
        CycleOrMinimizeWindowUnderMouse()
    }
}

RButton:: {
    global g_AppsKeyComboUsed := true
    global g_LastAppsKeyComboFireTick := A_TickCount
    WindowCycle.CloseWindowUnderMouse()
}

#HotIf

*AppsKey Up:: {
    global g_IsAppsKeyHeld, g_AppsKeyLastUpTick, g_AppsKeyPassthrough
    ; 严禁加 ~ 前缀（防止弹出上下文菜单），也严禁在此清零组合判定标记
    g_IsAppsKeyHeld     := false
    g_AppsKeyLastUpTick := A_TickCount
    if (g_AppsKeyPassthrough) {
        g_AppsKeyPassthrough := false
        Send("{Blind}{AppsKey Up}")
    }
}

$*AppsKey::HandleAppsKey()

HandleAppsKey(*) {
    global g_AppsKeyComboUsed, g_AppsKeyDownTick, g_AppsKeyLastUpTick, g_AppsKeyPassthrough
    global g_IsAppsKeyHeld, g_IsAppsKeyTrailingGraceActive, g_AppsKeyTrailingGraceDeadline
    global g_LastAppsKeyLButtonFireTick, g_LastAppsKeyComboFireTick
    global g_DragStartTime, g_LastLButtonUpTime
    global APPSKEY_SHORT_PRESS_MS, APPSKEY_DEBOUNCE_MS, APPSKEY_RELEASE_COOLDOWN_MS, APPSKEY_COMBO_COOLDOWN_MS, APPSKEY_TRAILING_GRACE_MS, APPSKEY_MAX_HOLD_MS
    global g_IsScriptPaused
    static isAppsKeyHeld := false

    if (g_IsScriptPaused || A_IsSuspended || A_IsPaused) {
        g_AppsKeyPassthrough := true
        Send("{Blind}{AppsKey Down}")
        return
    }

    if (GetKeyState("Shift", "P") || GetKeyState("Ctrl", "P") || GetKeyState("Alt", "P") || GetKeyState("LWin", "P") || GetKeyState("RWin", "P")) {
        g_AppsKeyPassthrough := true
        Send("{Blind}{AppsKey Down}")
        return
    }

    maxHoldMs := IsSet(APPSKEY_MAX_HOLD_MS) ? APPSKEY_MAX_HOLD_MS : 3500
    if (isAppsKeyHeld) {
        if (g_AppsKeyDownTick > 0 && (A_TickCount - g_AppsKeyDownTick > maxHoldMs)) {
            isAppsKeyHeld   := false
            g_IsAppsKeyHeld := false
        } else {
            return
        }
    }

    nowTick           := A_TickCount
    releaseCooldownMs := IsSet(APPSKEY_RELEASE_COOLDOWN_MS) ? APPSKEY_RELEASE_COOLDOWN_MS : 140
    comboCooldownMs   := IsSet(APPSKEY_COMBO_COOLDOWN_MS)   ? APPSKEY_COMBO_COOLDOWN_MS   : 450
    debounceMs        := IsSet(APPSKEY_DEBOUNCE_MS)         ? APPSKEY_DEBOUNCE_MS         : 45
    shortMs           := IsSet(APPSKEY_SHORT_PRESS_MS)      ? APPSKEY_SHORT_PRESS_MS      : 250
    trailingGraceMs   := IsSet(APPSKEY_TRAILING_GRACE_MS)   ? APPSKEY_TRAILING_GRACE_MS   : 60

    if (g_AppsKeyLastUpTick > 0 && (nowTick - g_AppsKeyLastUpTick < releaseCooldownMs)) {
        return
    }

    isAppsKeyHeld                  := true
    g_IsAppsKeyHeld                := true
    g_IsAppsKeyTrailingGraceActive := false
    g_AppsKeyTrailingGraceDeadline := 0
    g_AppsKeyPassthrough           := false
    g_AppsKeyComboUsed             := false
    g_AppsKeyDownTick              := nowTick

    if (GetKeyState("LButton", "P") || GetKeyState("RButton", "P")
     || (IsSet(g_DragStartTime) && g_DragStartTime > 0 && (nowTick - g_DragStartTime <= 120))
     || (IsSet(g_LastLButtonUpTime) && g_LastLButtonUpTime > 0 && (nowTick - g_LastLButtonUpTime <= 100))) {
        g_AppsKeyComboUsed := true
    }

    if ((g_LastAppsKeyComboFireTick > 0 && (nowTick - g_LastAppsKeyComboFireTick < comboCooldownMs))
     || (g_LastAppsKeyLButtonFireTick > 0 && (nowTick - g_LastAppsKeyLButtonFireTick < comboCooldownMs))) {
        g_AppsKeyComboUsed := true
    }

    try {
        if KeyWait("AppsKey", "T" . (shortMs / 1000.0)) {
            holdDuration := A_TickCount - nowTick

            if (!g_AppsKeyComboUsed && holdDuration >= debounceMs) {
                if (trailingGraceMs > 0) {
                    g_IsAppsKeyTrailingGraceActive := true
                    g_AppsKeyTrailingGraceDeadline := A_TickCount + trailingGraceMs
                    while (A_TickCount < g_AppsKeyTrailingGraceDeadline) {
                        if (g_AppsKeyComboUsed || GetKeyState("LButton", "P") || GetKeyState("RButton", "P") || GetKeyState("AppsKey", "P")) {
                            g_AppsKeyComboUsed := true
                            break
                        }
                        Sleep(10)
                    }
                    g_IsAppsKeyTrailingGraceActive := false
                    g_AppsKeyTrailingGraceDeadline := 0
                }

                if (!g_AppsKeyComboUsed
                 && (g_LastAppsKeyComboFireTick == 0 || (A_TickCount - g_LastAppsKeyComboFireTick >= comboCooldownMs))
                 && (g_LastAppsKeyLButtonFireTick == 0 || (A_TickCount - g_LastAppsKeyLButtonFireTick >= comboCooldownMs))) {
                    OpenDesktopFolderTop()
                }
            }
        } else {
            remainingMaxMs := Max(200, maxHoldMs - shortMs)
            KeyWait("AppsKey", "T" . (remainingMaxMs / 1000.0))
        }
    } finally {
        isAppsKeyHeld                  := false
        g_IsAppsKeyHeld                := false
        g_IsAppsKeyTrailingGraceActive := false
        g_AppsKeyTrailingGraceDeadline := 0
        g_AppsKeyDownTick              := 0
        g_AppsKeyComboUsed             := false
        g_AppsKeyLastUpTick            := A_TickCount
    }
}

; --- 3. 鼠标侧键 (Home) 长短按与组合键调度 ---
IsHomeSideButtonActive() {
    global g_LastHomeDownTick, g_IsHomeKeyHeld, g_IsHomeTrailingGraceActive, HOME_MAX_HOLD_MS
    maxHoldMs := IsSet(HOME_MAX_HOLD_MS) ? HOME_MAX_HOLD_MS : 3500

    if (g_LastHomeDownTick > 0 && (A_TickCount - g_LastHomeDownTick > maxHoldMs)) {
        g_IsHomeKeyHeld             := false
        g_IsHomeTrailingGraceActive := false
        g_LastHomeDownTick          := 0
        if GetKeyState("Home")
            SendEvent("{Blind}{Home Up}")
        return false
    }

    if (g_IsHomeTrailingGraceActive)
        return true
    if (g_IsHomeKeyHeld && GetKeyState("Home", "P"))
        return true
    if GetKeyState("Home", "P")
        return true
    return false
}

#HotIf !(A_IsSuspended || A_IsPaused || g_IsScriptPaused) && IsHomeSideButtonActive() && !IsScreenshotOverlayActive()

LButton:: {
    global g_HomeKeyComboUsed, g_HomeCaptureFiredThisHold, g_LastLensCaptureTick, g_LastHomeDownTick
    global g_DragStartX := 0, g_DragStartY := 0, g_DragStartTime := 0, g_DragStartWin := 0
    global HOME_LBUTTON_HOLD_MS, HOME_LENS_TOGGLE_TIP_MS, HOME_MAX_HOLD_MS

    maxHoldMs := IsSet(HOME_MAX_HOLD_MS) ? HOME_MAX_HOLD_MS : 3500
    if (!GetKeyState("Home", "P") && GetKeyState("Home") && (g_LastHomeDownTick > 0) && (A_TickCount - g_LastHomeDownTick >= maxHoldMs)) {
        g_LastHomeDownTick := 0
        SendEvent("{Blind}{Home Up}")
        SendEvent("{Blind}{LButton Down}")
        KeyWait("LButton", "T10.0")
        SendEvent("{Blind}{LButton Up}")
        return
    }

    g_HomeKeyComboUsed := true

    if (g_HomeCaptureFiredThisHold || (A_TickCount - g_LastLensCaptureTick < 900)) {
        KeyWait("LButton", "T0.5")
        return
    }

    holdMs := IsSet(HOME_LBUTTON_HOLD_MS) ? HOME_LBUTTON_HOLD_MS : 1150
    isShortClick := KeyWait("LButton", "T" . (holdMs / 1000.0))
    if (!isShortClick) {
        if (!g_HomeCaptureFiredThisHold) {
            g_HomeCaptureFiredThisHold := true
            g_LastLensCaptureTick := A_TickCount
            tipDur := IsSet(HOME_LENS_TOGGLE_TIP_MS) ? HOME_LENS_TOGGLE_TIP_MS : 750
            SetTimer(() => (
                SysUtils.SetNextTipOverride(tipDur, true),
                ToggleGoogleLensPauseMode()
            ), -1)
        }
        KeyWait("LButton", "T10.0")
        g_LastLensCaptureTick := A_TickCount
        return
    }

    if (g_HomeCaptureFiredThisHold || (A_TickCount - g_LastLensCaptureTick < 900))
        return

    g_HomeCaptureFiredThisHold := true
    g_LastLensCaptureTick := A_TickCount

    SetTimer(() => TriggerGoogleLensCapture(), -1)
}

RButton:: {
    global g_HomeKeyComboUsed, g_HomePromptFiredThisHold, g_LastHomePromptTick, g_LastHomeDownTick
    global g_DragStartX := 0, g_DragStartY := 0, g_DragStartTime := 0, g_RButtonTapCount := 0
    global HOME_MAX_HOLD_MS

    maxHoldMs := IsSet(HOME_MAX_HOLD_MS) ? HOME_MAX_HOLD_MS : 3500
    if (!GetKeyState("Home", "P") && GetKeyState("Home") && (g_LastHomeDownTick > 0) && (A_TickCount - g_LastHomeDownTick >= maxHoldMs)) {
        g_LastHomeDownTick := 0
        SendEvent("{Blind}{Home Up}")
        SendEvent("{Blind}{RButton Down}")
        KeyWait("RButton", "T10.0")
        SendEvent("{Blind}{RButton Up}")
        return
    }

    g_HomeKeyComboUsed := true

    if (g_HomePromptFiredThisHold || (A_TickCount - g_LastHomePromptTick < 500)) {
        KeyWait("RButton", "T0.5")
        return
    }

    isShortClick := KeyWait("RButton", "T0.35")
    if (!isShortClick) {
        KeyWait("RButton", "T10.0")
        return
    }

    if (g_HomePromptFiredThisHold || (A_TickCount - g_LastHomePromptTick < 500))
        return

    g_HomePromptFiredThisHold := true
    g_LastHomePromptTick := A_TickCount

    SetTimer(() => PromptManager.Show(), -1)
}

#HotIf

~*Home Up:: {
    global g_HomeCaptureFiredThisHold := false
    global g_HomePromptFiredThisHold  := false
    global g_IsHomeKeyHeld            := false
    global g_LastHomeDownTick         := 0
    global g_LastHomeUpTick           := A_TickCount
}

$Home::HandleHomeKey()

HandleHomeKey(*) {
    global g_HomeKeyComboUsed, g_HomeCaptureFiredThisHold, g_HomePromptFiredThisHold
    global g_LastHomeDownTick, g_LastHomeUpTick, g_IsHomeKeyHeld, g_IsHomeTrailingGraceActive
    global g_LastLensCaptureTick, g_LastHomePromptTick
    global g_DragStartTime, g_LastLButtonUpTime
    global HOME_SHORT_PRESS_MS, HOME_DEBOUNCE_MS, HOME_RELEASE_COOLDOWN_MS, HOME_COMBO_COOLDOWN_MS, HOME_TRAILING_GRACE_MS, HOME_MAX_HOLD_MS
    global g_IsScriptPaused
    static isHomeKeyHeld := false

    if (g_IsScriptPaused || A_IsSuspended || A_IsPaused) {
        Send("{Blind}{Home}")
        return
    }

    if (GetKeyState("Shift", "P") || GetKeyState("Ctrl", "P") || GetKeyState("Alt", "P") || GetKeyState("LWin", "P") || GetKeyState("RWin", "P")) {
        Send("{Blind}{Home}")
        return
    }

    maxHoldMs := IsSet(HOME_MAX_HOLD_MS) ? HOME_MAX_HOLD_MS : 3500
    if (isHomeKeyHeld) {
        if (g_LastHomeDownTick > 0 && (A_TickCount - g_LastHomeDownTick > maxHoldMs)) {
            isHomeKeyHeld   := false
            g_IsHomeKeyHeld := false
        } else {
            return
        }
    }

    nowTick := A_TickCount
    releaseCooldownMs := IsSet(HOME_RELEASE_COOLDOWN_MS) ? HOME_RELEASE_COOLDOWN_MS : 140
    comboCooldownMs   := IsSet(HOME_COMBO_COOLDOWN_MS)   ? HOME_COMBO_COOLDOWN_MS   : 600
    debounceMs        := IsSet(HOME_DEBOUNCE_MS)         ? HOME_DEBOUNCE_MS         : 55
    shortMs           := IsSet(HOME_SHORT_PRESS_MS)      ? HOME_SHORT_PRESS_MS      : 250
    trailingGraceMs   := IsSet(HOME_TRAILING_GRACE_MS)   ? HOME_TRAILING_GRACE_MS   : 50

    if (g_LastHomeUpTick > 0 && (nowTick - g_LastHomeUpTick < releaseCooldownMs)) {
        return
    }

    isHomeKeyHeld               := true
    g_IsHomeKeyHeld             := true
    g_IsHomeTrailingGraceActive := false
    g_HomeKeyComboUsed          := false
    g_HomeCaptureFiredThisHold  := false
    g_HomePromptFiredThisHold   := false
    g_LastHomeDownTick          := nowTick

    if (GetKeyState("LButton", "P") || GetKeyState("RButton", "P")
     || (IsSet(g_DragStartTime) && g_DragStartTime > 0 && (nowTick - g_DragStartTime <= 120))
     || (IsSet(g_LastLButtonUpTime) && g_LastLButtonUpTime > 0 && (nowTick - g_LastLButtonUpTime <= 100))) {
        g_HomeKeyComboUsed := true
    }

    if ((g_LastLensCaptureTick > 0 && (nowTick - g_LastLensCaptureTick < comboCooldownMs))
     || (g_LastHomePromptTick > 0 && (nowTick - g_LastHomePromptTick < comboCooldownMs))) {
        g_HomeKeyComboUsed := true
    }

    try {
        if KeyWait("Home", "T" . (shortMs / 1000.0)) {
            holdDuration := A_TickCount - nowTick

            if (!g_HomeKeyComboUsed && holdDuration >= debounceMs) {
                if (trailingGraceMs > 0) {
                    g_IsHomeTrailingGraceActive := true
                    graceDeadline := A_TickCount + trailingGraceMs
                    while (A_TickCount < graceDeadline) {
                        if (g_HomeKeyComboUsed || GetKeyState("LButton", "P") || GetKeyState("RButton", "P") || GetKeyState("Home", "P")) {
                            g_HomeKeyComboUsed := true
                            break
                        }
                        Sleep(10)
                    }
                    g_IsHomeTrailingGraceActive := false
                }

                if (!g_HomeKeyComboUsed) {
                    NavigateBackUnderMouse(true)
                }
            }
        } else {
            remainingMaxMs := Max(200, maxHoldMs - shortMs)
            KeyWait("Home", "T" . (remainingMaxMs / 1000.0))
        }
    } finally {
        isHomeKeyHeld               := false
        g_IsHomeKeyHeld             := false
        g_IsHomeTrailingGraceActive := false
        g_HomeCaptureFiredThisHold  := false
        g_HomePromptFiredThisHold   := false
        g_LastHomeDownTick          := 0
        g_LastHomeUpTick            := A_TickCount
    }
}
````

---

### 36. `Z-Modules\Hotkeys\HkMultiTap.ahk`

* **文件名**：`HkMultiTap.ahk`
* **相对路径**：`Z-Modules\Hotkeys\HkMultiTap.ahk`
* **绝对路径**：`C:\Users\raymond\Desktop\Hotkey-R\Z-Modules\Hotkeys\HkMultiTap.ahk`
* **文件类型**：AutoHotkey 脚本 (`.ahk`)
* **代码行数**：117 行

````autohotkey
#Requires AutoHotkey v2.0
; ==============================================================================
; 文件: Z-Modules\Hotkeys\HkMultiTap.ahk
; 说明: 多击与长按核心引擎 (MultiTap) 注册表及全部回调动作
; ==============================================================================

RegisterMultiTap("q",       3, TripleQAction)
RegisterMultiTap("z",       4, QuadZAction)
RegisterMultiTap("r",       3, TripleRAction)
RegisterMultiTap("y",       3, TripleYAction)
RegisterMultiTap("e",       4, QuadEAction)
RegisterMultiTap("Space",   4, QuadSpaceAction)
RegisterMultiTap("n",       5, PentaNAction)
RegisterMultiTap("m",       4, QuadMAction)
RegisterMultiTap("g",       4, QuadGAction)
RegisterMultiTap("d",       4, QuadDAction, 280, 200, LongPressDAction, D_LONG_PRESS_MS)
RegisterMultiTap("c",       4, QuadCAction)
RegisterMultiTap("s",       4, QuadSAction)
RegisterMultiTap("v",       4, QuadVAction)
RegisterMultiTap("i",       4, QuadIAction)
RegisterMultiTap("p",       4, QuadPAction)

TripleQAction() {
    Send("{Backspace 3}")
    SysUtils.SmartRun(APP_QuickOpenURL)
}

QuadZAction() {
    Send("{Backspace 4}")
    RunChromePWA(URL_ZLibrary)
}

TripleRAction() {
    Send("{Backspace 3}")
    RunChromePWA(URL_Reddit)
}

TripleYAction() {
    Send("{Backspace 3}")
    RunChromePWA(URL_YouTube)
}

QuadEAction() {
    Send("{Backspace 4}")
    SearchEverythingWithClipboard()
}

QuadSpaceAction() {
    Send("{Ctrl Up}{Shift Up}{Alt Up}{Backspace 3}")
    Sleep(150)
    TranslateAll()
}

PentaNAction() {
    Send("{Backspace 5}")
    SysUtils.SmartRun(APP_Notepad)
}

QuadMAction() {
    Send("{Backspace 4}")
    OpenNewMarkTextWindow()
}

QuadGAction() {
    Send("{Backspace 4}")
    RunChromePWA(URL_GithubTrending)
}

QuadDAction() {
    Send("{Backspace 4}")
    SysUtils.SafeSetClipboard("")
    SysUtils.ShowTip("🗑️ 剪贴板已强制清空")
}

LongPressDAction() {
    Send("{Backspace}")
    SysUtils.SafeSetClipboard("")
    SysUtils.ShowTip("🗑 剪贴板已强制清空")
}

TripleRButtonAction() {
    global g_IsScriptPaused
    if (A_IsSuspended || A_IsPaused || g_IsScriptPaused) {
        ResumeScript()
    }
    if GetKeyState("RButton", "P") {
        KeyWait("RButton", "T0.3")
    }
    Send("{Esc}")
    Sleep(60)
    ManualCopyAndShowIcons("^c")
}

QuadCAction() {
    Send("{Backspace 4}")
    LaunchCodePacker()
}

QuadPAction() {
    Send("{Backspace 4}")
    LaunchAssetsGalleryMd()
}

QuadSAction() {
    Send("{Backspace 4}")
    SysUtils.SmartRun(APP_SecurityCenter)
}

QuadVAction() {
    Send("{Backspace 4}")
    OpenVoiceRecorder()
}

QuadIAction() {
    Send("{Backspace 4}")
    SysUtils.SmartRun(APP_FuckIDM)
}
````

---

### 37. `Z-Modules\Hotkeys\HkPrefixLayers.ahk`

* **文件名**：`HkPrefixLayers.ahk`
* **相对路径**：`Z-Modules\Hotkeys\HkPrefixLayers.ahk`
* **绝对路径**：`C:\Users\raymond\Desktop\Hotkey-R\Z-Modules\Hotkeys\HkPrefixLayers.ahk`
* **文件类型**：AutoHotkey 脚本 (`.ahk`)
* **代码行数**：182 行

````autohotkey
#Requires AutoHotkey v2.0
; ==============================================================================
; 文件: Z-Modules\Hotkeys\HkPrefixLayers.ahk
; 说明: 反引号 ( ` ) 复合导航映射层、反斜杠 ( \ ) 开发者指令层与脚本暂停/恢复/退出控制
; ==============================================================================

; --- 1. 反引号 ( ` ) 复合导航映射层 (PWA 已移交 JSON 动态管理) ---
` & q::SysUtils.SmartRun(APP_QuickOpenURL)
` & 1::OpenChromeNewWindow()
` & 8::SysUtils.SmartRun(APP_Telegram)
` & 9::SysUtils.SmartRun(APP_Restart)
` & 0::SysUtils.SmartRun(APP_Shutdown)
` & n::SysUtils.SmartRun(APP_Ethernet)
` & g::TriggerGoogleOrLensFromClipboard()
` & p::OpenPowerShellSmart()
` & c::SysUtils.SmartRun(APP_CodePackGeneratorVBS)
` & a::SysUtils.SmartRun(APP_Antigravity)
` & k::SysUtils.SmartRun(APP_KokoroVBS)
` & v::OpenExplorerInVSCode()
` & w::SysUtils.SmartRun(APP_WorkBuddy)
` & s::RunCreateShortcut()
` & r::RunXournalPP()
` & b::LaunchCreateBlank()

` & vkBC::LaunchSymbolInput(0)
` & vkBE::LaunchSymbolInput(1)

LaunchSymbolInput(page := 0) {
    global APP_SymbolInputPy
    scriptPath := IsSet(APP_SymbolInputPy) ? APP_SymbolInputPy : (A_ScriptDir "\Z-Modules\symbol-input\symbol_input.py")
    if !FileExist(scriptPath) {
        SysUtils.ShowTip("❌ 未找到符号输入脚本：`n" . scriptPath, -2000)
        return
    }
    SplitPath(scriptPath,, &workDir)
    pywExe := SysUtils.ResolveValidPythonw(workDir)
    Run('"' pywExe '" "' scriptPath '" --page ' . page, workDir, "Hide")
}

` & Left:: {
    MarkArrowPostMoveSuppress()
    WindowTileManager.MoveActiveWindow("Left")
}
` & Right:: {
    MarkArrowPostMoveSuppress()
    WindowTileManager.MoveActiveWindow("Right")
}
` & Up:: {
    MarkArrowPostMoveSuppress()
    WindowTileManager.MoveActiveWindow("Up")
}
` & Down:: {
    MarkArrowPostMoveSuppress()
    WindowTileManager.MoveActiveWindow("Down")
}

` & LButton::WindowTileManager.CycleSlotUnderMouse()
` & RButton::WindowCycle.CloseWindowUnderMouse()
` & F2::WindowCycle.Cycle()

`::HandleBacktickTap()
+`::SendText("~")

HandleBacktickTap() {
    global g_BacktickTapCount
    g_BacktickTapCount++

    if (g_BacktickTapCount >= 8) {
        g_BacktickTapCount := 0
        SetTimer(ResetBacktickTapCount, 0)
        Send("{Backspace 7}")
        LaunchPWAManager()
        return
    }

    SendText("``")
    SetTimer(ResetBacktickTapCount, -350)
}

ResetBacktickTapCount() {
    global g_BacktickTapCount := 0
}

; --- 2. 反斜杠 ( \ ) 开发者指令映射层与脚本启停控制 ---
\ & a::SysUtils.SmartRun(APP_RerunAnki)
; \ & b::SysUtils.SmartRun(APP_BatLauncherBuilderVBS)  ; 已释放给 Z-Config\pwa_configs.json 中的百度网盘 PWA (\ + b)
\ & v::SysUtils.SmartRun(APP_VbsLauncherBuilderVBS)
\ & p::SysUtils.SmartRun(APP_KillPython)
\ & t::CopyScriptToClipboard()
\ & c::LaunchDeveloperTemplateSelector()
\ & m::SysUtils.SmartRun(APP_Obsidian)
\ & g:: {
    if (g_IsImageReady || g_IsTextReady || SysUtils.SafeGetClipboard() != "") {
        TriggerUpload()
    } else {
        SysUtils.ShowTip("剪贴板中无有效图片或文本")
    }
}
\ & f::OpenFirefoxNewWindow()
\ & e::OpenEdgeNewWindow()
\ & s::SysUtils.SmartRun(APP_StartupQuickAdd)
\ & RButton::WindowTileManager.CycleAllSlotsClockwise()

TriggerPauseScript(*) {
    PauseScript()
}

PauseScript() {
    global g_IsScriptPaused, g_PausedRButtonTapCount, g_PausedRButtonLastTime, g_RButtonTapCount
    RadialCluster.HideAll()
    g_IsScriptPaused := true
    g_PausedRButtonTapCount := 0
    g_PausedRButtonLastTime := 0
    g_RButtonTapCount := 0
    Suspend(true)
    A_IconTip := "Hotkey-R (已暂停 - 右键快速三击恢复)"
    SysUtils.ShowTip("⏸️ 脚本已暂停", -1500)
}

ResumeScript() {
    global g_IsScriptPaused, g_PausedRButtonTapCount, g_PausedRButtonLastTime, g_RButtonTapCount
    g_IsScriptPaused := false
    g_PausedRButtonTapCount := 0
    g_PausedRButtonLastTime := 0
    g_RButtonTapCount := 0
    if (A_IsPaused) {
        Pause(false)
    }
    Suspend(false)
    A_IconTip := "Hotkey-R - 点击打开工具集群"
    SysUtils.ShowTip("▶️ 脚本已启用", -1500)
}

#SuspendExempt

\ & 0::ToggleScriptStatus()

ToggleScriptStatus() {
    global g_IsScriptPaused
    if (A_IsSuspended || A_IsPaused || g_IsScriptPaused) {
        ResumeScript()
    } else {
        PauseScript()
    }
}

\ & Delete:: {
    DetectHiddenWindows true
    ahkList := WinGetList("ahk_class AutoHotkey")

    for hwnd in ahkList {
        if (hwnd != A_ScriptHwnd) {
            try WinClose("ahk_id " hwnd)
        }
    }
    ExitApp()
}

#SuspendExempt False

\::HandleBackslashTap()
+\::SendText("|")

HandleBackslashTap() {
    global g_BackslashTapCount
    g_BackslashTapCount++

    if (g_BackslashTapCount >= 8) {
        g_BackslashTapCount := 0
        SetTimer(ResetBackslashTapCount, 0)
        Send("{Backspace 7}")
        LaunchPWAManager()
        return
    }

    SendText("\")
    SetTimer(ResetBackslashTapCount, -350)
}

ResetBackslashTapCount() {
    global g_BackslashTapCount := 0
}
````

---

### 38. `Z-Modules\Hotkeys\HkState.ahk`

* **文件名**：`HkState.ahk`
* **相对路径**：`Z-Modules\Hotkeys\HkState.ahk`
* **绝对路径**：`C:\Users\raymond\Desktop\Hotkey-R\Z-Modules\Hotkeys\HkState.ahk`
* **文件类型**：AutoHotkey 脚本 (`.ahk`)
* **代码行数**：279 行

````autohotkey
#Requires AutoHotkey v2.0
; ==============================================================================
; 文件: Z-Modules\Hotkeys\HkState.ahk
; 说明: 热键模块集中状态声明与跨模块共享辅助函数
; ==============================================================================

; --- 窗口移动后方向键残留连发抑制 ---
global g_ArrowPostMoveSuppressUntil := 0

; --- Win / Alt + 鼠标左键冷却状态 ---
global g_LastWinLButtonFireTick := 0
global g_LastAltLButtonFireTick := 0

; --- 长按 Esc + 左键状态机 ---
global g_EscHeld              := false
global g_EscPassthrough       := false
global g_EscComboUsed         := false
global g_EscDownTick          := 0
global g_EscHoldSeq           := 0
global g_LastEscComboFireTick := 0
global g_EscInCloseAction     := false

; --- 方向键 + 鼠标左键组合状态 ---
global g_ArrowHoldState := Map(
    "Left",  { held: false, downTick: 0, comboUsed: false, lastFireTick: 0 },
    "Right", { held: false, downTick: 0, comboUsed: false, lastFireTick: 0 },
    "Up",    { held: false, downTick: 0, comboUsed: false, lastFireTick: 0 },
    "Down",  { held: false, downTick: 0, comboUsed: false, lastFireTick: 0 }
)

; --- F12 / End 连击状态 ---
global g_F12TapCount   := 0
global g_EndTapCount   := 0
global g_EndIsTextMode := false

; --- 鼠标右键长按/三击状态 ---
global g_RButtonTapCount       := 0
global g_PausedRButtonTapCount := 0
global g_PausedRButtonLastTime := 0

; --- 反引号 / 反斜杠连击状态 ---
global g_BacktickTapCount  := 0
global g_BackslashTapCount := 0

; --- 鼠标侧键 (AppsKey / Menu) 状态机 ---
global g_AppsKeyComboUsed             := false
global g_AppsKeyDownTick              := 0
global g_AppsKeyLastUpTick            := 0
global g_IsAppsKeyHeld                := false
global g_IsAppsKeyTrailingGraceActive := false
global g_AppsKeyTrailingGraceDeadline := 0
global g_LastAppsKeyLButtonFireTick   := 0
global g_LastAppsKeyComboFireTick     := 0
global g_AppsKeyPassthrough           := false

; --- 鼠标侧键 (Home) 状态机 ---
global g_HomeKeyComboUsed          := false
global g_HomeCaptureFiredThisHold  := false
global g_LastLensCaptureTick       := 0
global g_HomePromptFiredThisHold   := false
global g_LastHomePromptTick        := 0
global g_LastHomeDownTick          := 0
global g_LastHomeUpTick            := 0
global g_IsHomeKeyHeld             := false
global g_IsHomeTrailingGraceActive := false

; ==============================================================================
;                         【跨模块共享辅助函数】
; ==============================================================================

MarkArrowPostMoveSuppress() {
    global g_ArrowPostMoveSuppressUntil, ARROW_POST_MOVE_SUPPRESS_MS
    suppressMs := IsSet(ARROW_POST_MOVE_SUPPRESS_MS) ? ARROW_POST_MOVE_SUPPRESS_MS : 220
    g_ArrowPostMoveSuppressUntil := A_TickCount + suppressMs
}

IsScreenshotOverlayActive() {
    return WinActive("ahk_exe Snipaste.exe")
        || WinActive("ahk_exe PixPin.exe")
        || WinActive("ahk_exe SnippingTool.exe")
        || WinActive("ahk_exe SnippingToolApp.exe")
        || WinActive("ahk_exe ScreenClippingHost.exe")
}

HandleLongPressKey(vk, holdMs, onLongPress) {
    global g_IsScriptPaused
    static heldKeys := Map()

    if (g_IsScriptPaused || A_IsSuspended || A_IsPaused) {
        Send("{Blind}{" . vk . "}")
        return
    }

    if (GetKeyState("Shift", "P") || GetKeyState("Ctrl", "P") || GetKeyState("Alt", "P") || GetKeyState("LWin", "P") || GetKeyState("RWin", "P")) {
        Send("{Blind}{" . vk . "}")
        return
    }

    if (heldKeys.Get(vk, false))
        return

    heldKeys[vk] := true
    try {
        if KeyWait(vk, "T" . (holdMs / 1000.0)) {
            Send("{Blind}{" . vk . "}")
        } else {
            onLongPress()
            KeyWait(vk, "T3.0")
        }
    } finally {
        heldKeys[vk] := false
    }
}

SelectAllCopyAndShowIcons() {
    global g_LastCopiedText, g_IsTextReady, g_IsImageReady, g_SavedImageClip, g_LastImageCopyTime
    global g_PriorClipboardAll, g_PriorClipboardText, g_LastActiveTargetWin

    if !ClipboardWatcher.AcquireCopyLock() {
        RadialCluster.ShowAll(4000)
        return
    }

    try {
        ClipboardWatcher.SuppressAutoImage(1000)

        g_LastActiveTargetWin := WinExist("A")
        g_PriorClipboardText  := SysUtils.SafeGetClipboard()
        g_PriorClipboardAll   := SysUtils.SafeGetClipboardAll()
        oldClip := g_PriorClipboardAll
        SysUtils.SafeSetClipboard("")

        SendEvent("{Blind}{Ctrl Up}{Shift Up}{Alt Up}{LWin Up}{RWin Up}")
        Sleep(15)
        SendEvent("^a")
        Sleep(55)
        SendEvent("^c")
        Sleep(15)

        if ClipWait(0.08, 1) {
            if (DllCall("IsClipboardFormatAvailable", "UInt", 2)
             || DllCall("IsClipboardFormatAvailable", "UInt", 8)
             || DllCall("IsClipboardFormatAvailable", "UInt", 17)) {
                g_LastImageCopyTime := A_TickCount
                g_SavedImageClip    := SysUtils.SafeGetClipboardAll()
                g_LastCopiedText    := ""
                g_IsImageReady      := true
                g_IsTextReady       := false
            } else if (DllCall("IsClipboardFormatAvailable", "UInt", 15)) {
                trimmedFiles := Trim(SysUtils.SafeGetClipboard(), " `t`r`n")
                if (trimmedFiles != "") {
                    g_LastImageCopyTime := A_TickCount
                    g_SavedImageClip    := SysUtils.SafeGetClipboardAll()
                    g_LastCopiedText    := trimmedFiles
                    g_IsTextReady       := true
                    g_IsImageReady      := true
                } else {
                    ClipboardWatcher.RestorePriorClipboard(oldClip)
                }
            } else {
                trimmedText := Trim(SysUtils.SafeGetClipboard(), " `t`r`n")
                if (trimmedText != "") {
                    g_LastCopiedText := trimmedText
                    g_IsTextReady    := true
                    g_IsImageReady   := false
                } else {
                    ClipboardWatcher.RestorePriorClipboard(oldClip)
                }
            }
        } else {
            ClipboardWatcher.RestorePriorClipboard(oldClip)
        }

        RadialCluster.ShowAll(4000)
    } finally {
        ClipboardWatcher.ReleaseCopyLock()
    }
}

CycleOrMinimizeWindowUnderMouse() {
    global g_FloatingGuisActive
    if (g_FloatingGuisActive)
        RadialCluster.HideAll()

    oldCoord := A_CoordModeMouse
    CoordMode("Mouse", "Screen")
    MouseGetPos(&mX, &mY, &rawHwnd)
    CoordMode("Mouse", oldCoord)

    hoverWin := 0
    if (rawHwnd) {
        hoverWin := DllCall("User32\GetAncestor", "Ptr", rawHwnd, "UInt", 2, "Ptr")
        if (!hoverWin || !WinExist("ahk_id " . hoverWin))
            hoverWin := rawHwnd
    }

    prevCycleTick := WindowTileManager.slotCycleLastTick
    WindowTileManager.CycleSlotUnderMouse(true)

    didSwitch := (WindowTileManager.slotCycleLastTick > 0 && WindowTileManager.slotCycleLastTick != prevCycleTick)
    if (!didSwitch && hoverWin && WinExist("ahk_id " . hoverWin)) {
        if WindowTileManager.IsValidWindowForEvacuate(hoverWin) {
            try {
                if (WinGetMinMax("ahk_id " . hoverWin) != -1) {
                    WinMinimize("ahk_id " . hoverWin)
                    SysUtils.ShowTip("🔽 已最小化当前窗口", 1200)
                }
            } catch {
                SysUtils.ShowTip("❌ 最小化窗口失败", 1200)
            }
        }
    }
}

NavigateBackUnderMouse(fromSideButton := false) {
    global g_HomeCaptureFiredThisHold, g_LastLensCaptureTick
    global g_HomePromptFiredThisHold, g_LastHomePromptTick
    global HOME_COMBO_COOLDOWN_MS

    if (fromSideButton) {
        comboCooldownMs := IsSet(HOME_COMBO_COOLDOWN_MS) ? HOME_COMBO_COOLDOWN_MS : 600
        if IsScreenshotOverlayActive()
            return
        if (GetKeyState("LButton", "P") || GetKeyState("RButton", "P"))
            return
        if (g_HomeCaptureFiredThisHold || (g_LastLensCaptureTick > 0 && (A_TickCount - g_LastLensCaptureTick < comboCooldownMs)))
            return
        if (g_HomePromptFiredThisHold || (g_LastHomePromptTick > 0 && (A_TickCount - g_LastHomePromptTick < comboCooldownMs)))
            return
    }

    MouseGetPos(,, &rawHwnd)
    if !rawHwnd
        return

    hoverWin := DllCall("User32\GetAncestor", "Ptr", rawHwnd, "UInt", 2, "Ptr")
    if (!hoverWin || !WinExist("ahk_id " . hoverWin))
        hoverWin := rawHwnd

    actHwnd := WinActive("A")

    ; 严禁使用 {Blind}{Left}，避免 Alt 提前抬起时退化为向输入框发送向左方向键
    if (actHwnd && actHwnd == hoverWin) {
        SendInput("!{Left}")
        return
    }

    class := ""
    try class := WinGetClass("ahk_id " . hoverWin)
    static ignoreClasses := Map(
        "Progman", true,
        "WorkerW", true,
        "Shell_TrayWnd", true,
        "Shell_SecondaryTrayWnd", true,
        "Windows.UI.Core.CoreWindow", true,
        "XamlExplorerHostIslandWindow", true
    )
    if ignoreClasses.Has(class) {
        if (!fromSideButton)
            SendInput("!{Left}")
        return
    }

    myPID := ProcessExist()
    try {
        if (WinGetPID("ahk_id " . hoverWin) == myPID) {
            if (!fromSideButton)
                SendInput("!{Left}")
            return
        }
    } catch {
        return
    }

    DllCall("User32\PostMessage", "Ptr", hoverWin, "UInt", 0x0319, "Ptr", hoverWin, "Ptr", 0x10000)

    DllCall("User32\SetForegroundWindow", "Ptr", hoverWin)
    try WinActivate("ahk_id " . hoverWin)
}
````

---

### 39. `Z-Modules\Hotkeys\HkWindowAndTile.ahk`

* **文件名**：`HkWindowAndTile.ahk`
* **相对路径**：`Z-Modules\Hotkeys\HkWindowAndTile.ahk`
* **绝对路径**：`C:\Users\raymond\Desktop\Hotkey-R\Z-Modules\Hotkeys\HkWindowAndTile.ahk`
* **文件类型**：AutoHotkey 脚本 (`.ahk`)
* **代码行数**：559 行

````autohotkey
#Requires AutoHotkey v2.0
; ==============================================================================
; 文件: Z-Modules\Hotkeys\HkWindowAndTile.ahk
; 说明: F2/Win 分屏平铺、Win/Alt+左键槽位切换、长按 Esc+左键关标签、方向键+左键组合
; ==============================================================================

; --- 1. 桌面全量分屏与槽位定向移动 (F2/Win 生态 & Windows Zoom) ---
#z::WindowTileManager.ToggleWindowsZoom()
~#Tab::WindowTileManager.NotifyTaskView()

F2 & 1::WindowTileManager.MaximizeAll()
F2 & 2::WindowTileManager.Tile(2)
F2 & 3::WindowTileManager.Tile(3)
F2 & 4::WindowTileManager.Tile(4)
F2 & 5::WindowTileManager.StackFive()
F2 & 6::WindowTileManager.Tile(6)

F2 & Left:: {
    MarkArrowPostMoveSuppress()
    WindowTileManager.MoveActiveWindow("Left")
}
F2 & Right:: {
    MarkArrowPostMoveSuppress()
    WindowTileManager.MoveActiveWindow("Right")
}
F2 & Up:: {
    MarkArrowPostMoveSuppress()
    WindowTileManager.MoveActiveWindow("Up")
}
F2 & Down:: {
    MarkArrowPostMoveSuppress()
    WindowTileManager.MoveActiveWindow("Down")
}

#HotIf !(A_IsSuspended || A_IsPaused || g_IsScriptPaused)
$#Left:: {
    MarkArrowPostMoveSuppress()
    WindowTileManager.MoveActiveWindow("Left")
}
$#Right:: {
    MarkArrowPostMoveSuppress()
    WindowTileManager.MoveActiveWindow("Right")
}
$#Up:: {
    MarkArrowPostMoveSuppress()
    WindowTileManager.MoveActiveWindow("Up")
}
$#Down:: {
    MarkArrowPostMoveSuppress()
    WindowTileManager.MoveActiveWindow("Down")
}
#HotIf

F2 & LButton::WindowTileManager.TogglePinHoverWindow()
F2 & RButton::WindowTileManager.EvacuateUnderPinnedWindows()

TriggerTogglePinWindow(*) {
    RadialCluster.HideAll()
    Sleep(25)
    WindowTileManager.TogglePinHoverWindow()
}

$F2::Send("{F2}")

#e::OpenDesktopFolderTop()
F2 & a::SysUtils.SmartRun(APP_QuickStart)
F2 & w::RunChromePWA(URL_WpsSuji)
F2 & p::Run('explorer.exe "' EnvGet("ProgramData") '\Microsoft\Windows\Start Menu\Programs"')
F2 & r::Run('explorer.exe "' A_ScriptDir '"')

; --- 2. Win + 鼠标左键 (短击切换槽位/最小化，长按窗口列表) ---
#HotIf !(A_IsSuspended || A_IsPaused || g_IsScriptPaused) && !IsAppsKeySideButtonActive() && !IsHomeSideButtonActive()

$#LButton::HandleWinLButton()

#HotIf

HandleWinLButton() {
    global g_LastWinLButtonFireTick
    global g_DragStartX := 0, g_DragStartY := 0, g_DragStartTime := 0, g_DragStartWin := 0
    global WIN_LBUTTON_HOLD_MS, WIN_LBUTTON_MIN_CLICK_MS, WIN_COMBO_COOLDOWN_MS

    lbtnDownTick := A_TickCount
    holdMs       := IsSet(WIN_LBUTTON_HOLD_MS)      ? WIN_LBUTTON_HOLD_MS      : 260
    minClickMs   := IsSet(WIN_LBUTTON_MIN_CLICK_MS) ? WIN_LBUTTON_MIN_CLICK_MS : 20
    cooldownMs   := IsSet(WIN_COMBO_COOLDOWN_MS)    ? WIN_COMBO_COOLDOWN_MS    : 200

    if (g_LastWinLButtonFireTick > 0 && (lbtnDownTick - g_LastWinLButtonFireTick < cooldownMs)) {
        KeyWait("LButton", "T0.5")
        g_DragStartX := 0, g_DragStartY := 0, g_DragStartTime := 0, g_DragStartWin := 0
        return
    }

    isShortClick := KeyWait("LButton", "T" . (holdMs / 1000.0))
    lbtnDuration := A_TickCount - lbtnDownTick

    g_DragStartX := 0, g_DragStartY := 0, g_DragStartTime := 0, g_DragStartWin := 0

    if (!isShortClick) {
        g_LastWinLButtonFireTick := A_TickCount
        RadialCluster.HideAll()
        WindowListManager.Show()
        KeyWait("LButton", "T10.0")
        g_LastWinLButtonFireTick := A_TickCount
        return
    }

    if (lbtnDuration < minClickMs)
        return

    nowTick := A_TickCount
    if (g_LastWinLButtonFireTick > 0 && (nowTick - g_LastWinLButtonFireTick < cooldownMs))
        return

    g_LastWinLButtonFireTick := nowTick
    CycleOrMinimizeWindowUnderMouse()
}

; --- 3. Alt + 鼠标左键短击 (切换鼠标所在槽位的窗口) ---
#HotIf !(A_IsSuspended || A_IsPaused || g_IsScriptPaused) && !IsAppsKeySideButtonActive() && !IsHomeSideButtonActive()

!LButton::HandleAltLButton()

#HotIf

HandleAltLButton() {
    global g_LastAltLButtonFireTick
    global g_DragStartX := 0, g_DragStartY := 0, g_DragStartTime := 0, g_DragStartWin := 0
    global ALT_LBUTTON_SHORT_CLICK_MS, ALT_LBUTTON_MIN_CLICK_MS, ALT_COMBO_COOLDOWN_MS

    downTick   := A_TickCount
    shortMs    := IsSet(ALT_LBUTTON_SHORT_CLICK_MS) ? ALT_LBUTTON_SHORT_CLICK_MS : 260
    minClickMs := IsSet(ALT_LBUTTON_MIN_CLICK_MS)   ? ALT_LBUTTON_MIN_CLICK_MS   : 20
    cooldownMs := IsSet(ALT_COMBO_COOLDOWN_MS)      ? ALT_COMBO_COOLDOWN_MS      : 200

    if (g_LastAltLButtonFireTick > 0 && (downTick - g_LastAltLButtonFireTick < cooldownMs)) {
        KeyWait("LButton", "T0.5")
        g_DragStartX := 0, g_DragStartY := 0, g_DragStartTime := 0, g_DragStartWin := 0
        return
    }

    oldCoord := A_CoordModeMouse
    CoordMode("Mouse", "Screen")
    MouseGetPos(&x0, &y0)
    CoordMode("Mouse", oldCoord)

    dragThreshold := 6
    isPassthrough := false

    while GetKeyState("LButton", "P") {
        oldCoord := A_CoordModeMouse
        CoordMode("Mouse", "Screen")
        MouseGetPos(&cx, &cy)
        CoordMode("Mouse", oldCoord)

        dist := Sqrt(((cx - x0) ** 2) + ((cy - y0) ** 2))
        if (dist > dragThreshold || (A_TickCount - downTick >= shortMs)) {
            isPassthrough := true
            break
        }
        Sleep(10)
    }

    if (isPassthrough) {
        SendEvent("{Blind}{LButton Down}")
        KeyWait("LButton", "T10.0")
        SendEvent("{Blind}{LButton Up}")
        g_DragStartX := 0, g_DragStartY := 0, g_DragStartTime := 0, g_DragStartWin := 0
        return
    }

    lbtnDuration := A_TickCount - downTick
    g_DragStartX := 0, g_DragStartY := 0, g_DragStartTime := 0, g_DragStartWin := 0

    if (lbtnDuration < minClickMs)
        return

    nowTick := A_TickCount
    if (g_LastAltLButtonFireTick > 0 && (nowTick - g_LastAltLButtonFireTick < cooldownMs))
        return

    g_LastAltLButtonFireTick := nowTick
    CycleOrMinimizeWindowUnderMouse()
}

; --- 4. 长按 Esc + 鼠标左键单击 (模拟 Ctrl+W 关闭当前标签页，短按与修饰键透传) ---
IsEscHoldComboActive() {
    global g_EscHeld, g_EscPassthrough, g_EscComboUsed, g_EscDownTick
    global ESC_COMBO_ARM_MS, ESC_MAX_HOLD_MS

    if (!g_EscHeld || g_EscPassthrough)
        return false

    if (GetKeyState("Shift", "P") || GetKeyState("Ctrl", "P") || GetKeyState("Alt", "P") || GetKeyState("LWin", "P") || GetKeyState("RWin", "P"))
        return false

    ; 若系统切换焦点/UAC 吞掉 Esc Up，检测到物理 Esc 已松开则立即自愈清锁
    if !GetKeyState("Esc", "P") {
        g_EscHeld      := false
        g_EscDownTick  := 0
        g_EscComboUsed := false
        return false
    }

    nowTick   := A_TickCount
    maxHoldMs := IsSet(ESC_MAX_HOLD_MS) ? ESC_MAX_HOLD_MS : 8000
    if (g_EscDownTick > 0 && (nowTick - g_EscDownTick > maxHoldMs)) {
        g_EscHeld      := false
        g_EscDownTick  := 0
        g_EscComboUsed := false
        return false
    }

    armMs := IsSet(ESC_COMBO_ARM_MS) ? ESC_COMBO_ARM_MS : 140
    return (g_EscDownTick > 0 && (nowTick - g_EscDownTick >= armMs))
}

$*Esc::HandleEscKey()
$*Esc Up::HandleEscKeyUp()

HandleEscKey(*) {
    global g_IsScriptPaused, g_EscHeld, g_EscPassthrough, g_EscComboUsed
    global g_EscDownTick, g_EscHoldSeq, ESC_MAX_HOLD_MS

    if (g_IsScriptPaused || A_IsSuspended || A_IsPaused) {
        g_EscPassthrough := true
        Send("{Blind}{Esc Down}")
        return
    }

    maxHoldMs := IsSet(ESC_MAX_HOLD_MS) ? ESC_MAX_HOLD_MS : 8000
    nowTick   := A_TickCount

    if (g_EscHeld && g_EscDownTick > 0 && (nowTick - g_EscDownTick > maxHoldMs)) {
        g_EscHeld        := false
        g_EscPassthrough := false
        g_EscComboUsed   := false
        g_EscDownTick    := 0
    }

    if (g_EscHeld) {
        if (g_EscPassthrough) {
            Send("{Blind}{Esc Down}")
        }
        return
    }

    RadialCluster.HideAll()

    if (GetKeyState("Shift", "P") || GetKeyState("Ctrl", "P") || GetKeyState("Alt", "P")
     || GetKeyState("LWin", "P") || GetKeyState("RWin", "P")
     || GetKeyState("LButton", "P") || GetKeyState("RButton", "P")) {
        g_EscHeld        := true
        g_EscPassthrough := true
        g_EscComboUsed   := false
        g_EscDownTick    := nowTick
        g_EscHoldSeq++
        Send("{Blind}{Esc Down}")
        return
    }

    g_EscHeld        := true
    g_EscPassthrough := false
    g_EscComboUsed   := false
    g_EscDownTick    := nowTick
    g_EscHoldSeq++
}

HandleEscKeyUp(*) {
    global g_IsScriptPaused, g_EscHeld, g_EscPassthrough, g_EscComboUsed
    global g_EscDownTick, g_EscHoldSeq, ESC_SHORT_PRESS_MS

    wasHeld        := g_EscHeld
    wasPassthrough := g_EscPassthrough
    wasComboUsed   := g_EscComboUsed
    downTick       := g_EscDownTick

    g_EscHeld        := false
    g_EscPassthrough := false
    g_EscComboUsed   := false
    g_EscDownTick    := 0
    g_EscHoldSeq++

    if (g_IsScriptPaused || A_IsSuspended || A_IsPaused) {
        if (wasPassthrough)
            Send("{Blind}{Esc Up}")
        return
    }

    if (wasPassthrough) {
        Send("{Blind}{Esc Up}")
        return
    }

    if (wasComboUsed)
        return

    shortMs := IsSet(ESC_SHORT_PRESS_MS) ? ESC_SHORT_PRESS_MS : 350
    if (wasHeld && downTick > 0 && (A_TickCount - downTick <= shortMs)) {
        SendEvent("{Esc}")
        OnEscTapRelease()
    }
}

#HotIf !(A_IsSuspended || A_IsPaused || g_IsScriptPaused) && !IsAppsKeySideButtonActive() && !IsHomeSideButtonActive() && (GetActiveArrowHoldDir() == "") && IsEscHoldComboActive()

LButton::HandleEscLButton()

#HotIf

HandleEscLButton() {
    global g_EscHoldSeq, g_EscComboUsed, g_LastEscComboFireTick
    global g_DragStartX := 0, g_DragStartY := 0, g_DragStartTime := 0, g_DragStartWin := 0
    global ESC_LBUTTON_SHORT_CLICK_MS, ESC_LBUTTON_MIN_CLICK_MS, ESC_LBUTTON_DRAG_PX, ESC_COMBO_COOLDOWN_MS

    holdSeq    := g_EscHoldSeq
    downTick   := A_TickCount
    shortMs    := IsSet(ESC_LBUTTON_SHORT_CLICK_MS) ? ESC_LBUTTON_SHORT_CLICK_MS : 300
    minClickMs := IsSet(ESC_LBUTTON_MIN_CLICK_MS)   ? ESC_LBUTTON_MIN_CLICK_MS   : 15
    dragPx     := IsSet(ESC_LBUTTON_DRAG_PX)        ? ESC_LBUTTON_DRAG_PX        : 8
    cooldownMs := IsSet(ESC_COMBO_COOLDOWN_MS)      ? ESC_COMBO_COOLDOWN_MS      : 180

    g_EscComboUsed := true
    ResetEscTapCount()

    if (g_LastEscComboFireTick > 0 && (downTick - g_LastEscComboFireTick < cooldownMs)) {
        KeyWait("LButton", "T0.5")
        g_DragStartX := 0, g_DragStartY := 0, g_DragStartTime := 0, g_DragStartWin := 0
        return
    }

    oldCoord := A_CoordModeMouse
    CoordMode("Mouse", "Screen")
    MouseGetPos(&x0, &y0)
    CoordMode("Mouse", oldCoord)

    isAborted := false
    while GetKeyState("LButton", "P") {
        oldCoord := A_CoordModeMouse
        CoordMode("Mouse", "Screen")
        MouseGetPos(&cx, &cy)
        CoordMode("Mouse", oldCoord)

        dist := Sqrt(((cx - x0) ** 2) + ((cy - y0) ** 2))
        if (dist > dragPx || (A_TickCount - downTick > shortMs)) {
            isAborted := true
            break
        }
        Sleep(10)
    }

    lbtnDuration := A_TickCount - downTick
    g_DragStartX := 0, g_DragStartY := 0, g_DragStartTime := 0, g_DragStartWin := 0

    if (isAborted) {
        KeyWait("LButton", "T10.0")
        return
    }

    if (lbtnDuration < minClickMs)
        return

    nowTick := A_TickCount
    if (g_LastEscComboFireTick > 0 && (nowTick - g_LastEscComboFireTick < cooldownMs))
        return

    if (g_EscHoldSeq != holdSeq && g_EscHoldSeq != holdSeq + 1)
        return

    g_LastEscComboFireTick := nowTick
    CloseTabUnderMouse()
}

CloseTabUnderMouse() {
    global g_FloatingGuisActive, g_EscInCloseAction
    if (g_EscInCloseAction)
        return

    g_EscInCloseAction := true
    try {
        if (g_FloatingGuisActive)
            RadialCluster.HideAll()

        oldCoord := A_CoordModeMouse
        CoordMode("Mouse", "Screen")
        MouseGetPos(&mX, &mY, &rawHwnd)
        CoordMode("Mouse", oldCoord)

        targetHwnd := WindowCycle.ResolveTargetWindowAtPoint(mX, mY, rawHwnd)
        if (!targetHwnd || !WinExist("ahk_id " . targetHwnd))
            return

        if (WinActive("A") != targetHwnd) {
            SysUtils.BringToTop(targetHwnd)
            WinWaitActive("ahk_id " . targetHwnd, , 0.35)
            if (WinActive("A") != targetHwnd)
                return
            Sleep(20)
        }

        SendEvent("{Blind}{Shift Up}{Alt Up}{LWin Up}{RWin Up}")
        Sleep(10)
        SendEvent("{Ctrl Down}")
        Sleep(15)
        SendEvent("{vk57}")
        Sleep(15)
        SendEvent("{Ctrl Up}")
    } finally {
        g_EscInCloseAction := false
    }
}

; --- 5. 方向键 (左/右/上/下) + 鼠标左键组合调度 (纯原生透传 + 超时自愈版) ---
GetActiveArrowHoldDir() {
    global g_ArrowHoldState, ARROW_MAX_HOLD_MS
    maxHoldMs := IsSet(ARROW_MAX_HOLD_MS) ? ARROW_MAX_HOLD_MS : 2500
    for dir in ["Left", "Right", "Up", "Down"] {
        st := g_ArrowHoldState[dir]
        if (st.held) {
            if (!GetKeyState(dir, "P") || (st.downTick > 0 && (A_TickCount - st.downTick > maxHoldMs))) {
                st.held      := false
                st.downTick  := 0
                st.comboUsed := false
                continue
            }
            return dir
        }
    }
    return ""
}

#HotIf !(A_IsSuspended || A_IsPaused || g_IsScriptPaused) && (A_TickCount < g_ArrowPostMoveSuppressUntil) && !GetKeyState("F2", "P") && !GetKeyState("``", "P") && !GetKeyState("LWin", "P") && !GetKeyState("RWin", "P")
*Left::return
*Right::return
*Up::return
*Down::return
#HotIf

#HotIf !(A_IsSuspended || A_IsPaused || g_IsScriptPaused) && !IsAppsKeySideButtonActive() && !IsHomeSideButtonActive() && (GetActiveArrowHoldDir() != "")

LButton::HandleArrowLButtonCombo()

#HotIf

HandleArrowLButtonCombo() {
    global g_ArrowHoldState
    global g_DragStartX := 0, g_DragStartY := 0, g_DragStartTime := 0, g_DragStartWin := 0
    global g_FloatingGuisActive
    global ARROW_LBUTTON_SHORT_CLICK_MS, ARROW_UD_LBUTTON_CLICK_MS, ARROW_LBUTTON_MIN_CLICK_MS, ARROW_COMBO_COOLDOWN_MS

    dir := GetActiveArrowHoldDir()
    if (dir == "") {
        SendEvent("{Blind}{LButton Down}")
        KeyWait("LButton", "T10.0")
        SendEvent("{Blind}{LButton Up}")
        return
    }

    st := g_ArrowHoldState[dir]
    st.comboUsed := true

    lbtnDownTick := A_TickCount
    maxClickMs   := (dir == "Left" || dir == "Right")
        ? (IsSet(ARROW_LBUTTON_SHORT_CLICK_MS) ? ARROW_LBUTTON_SHORT_CLICK_MS : 280)
        : (IsSet(ARROW_UD_LBUTTON_CLICK_MS)    ? ARROW_UD_LBUTTON_CLICK_MS    : 450)
    minClickMs   := IsSet(ARROW_LBUTTON_MIN_CLICK_MS) ? ARROW_LBUTTON_MIN_CLICK_MS : 15
    cooldownMs   := IsSet(ARROW_COMBO_COOLDOWN_MS)    ? ARROW_COMBO_COOLDOWN_MS    : 180

    if (st.lastFireTick > 0 && (lbtnDownTick - st.lastFireTick < cooldownMs)) {
        KeyWait("LButton", "T0.5")
        g_DragStartX := 0, g_DragStartY := 0, g_DragStartTime := 0, g_DragStartWin := 0
        return
    }

    isValidClick := KeyWait("LButton", "T" . (maxClickMs / 1000.0))
    lbtnDuration := A_TickCount - lbtnDownTick

    g_DragStartX := 0, g_DragStartY := 0, g_DragStartTime := 0, g_DragStartWin := 0

    if (!isValidClick) {
        KeyWait("LButton", "T10.0")
        return
    }

    if (lbtnDuration < minClickMs)
        return

    nowTick := A_TickCount
    if (st.lastFireTick > 0 && (nowTick - st.lastFireTick < cooldownMs))
        return

    st.lastFireTick := nowTick
    if (g_FloatingGuisActive)
        RadialCluster.HideAll()

    switch dir {
        case "Left":
            WindowTileManager.MoveWindowSlotCounterClockwise()
        case "Right":
            WindowTileManager.MoveWindowSlotClockwise()
        case "Down":
            WindowCycle.MinimizeWindowUnderMouse(true)
        case "Up":
            WindowCycle.MaximizeWindowUnderMouse(true)
    }
}

~*Left::OnArrowKeyDown("Left")
~*Right::OnArrowKeyDown("Right")
~*Up::OnArrowKeyDown("Up")
~*Down::OnArrowKeyDown("Down")

OnArrowKeyDown(dir) {
    global g_IsScriptPaused, g_ArrowHoldState
    if (g_IsScriptPaused || A_IsSuspended || A_IsPaused)
        return

    st := g_ArrowHoldState[dir]
    if (GetKeyState("Shift", "P") || GetKeyState("Ctrl", "P") || GetKeyState("Alt", "P") || GetKeyState("LWin", "P") || GetKeyState("RWin", "P") || GetKeyState("F2", "P") || GetKeyState("``", "P")) {
        st.held      := false
        st.downTick  := 0
        st.comboUsed := false
        return
    }

    if (!st.held) {
        st.held      := true
        st.downTick  := A_TickCount
        st.comboUsed := GetKeyState("LButton", "P") ? true : false
    }
}

~*Left Up:: {
    global g_ArrowHoldState, g_ArrowPostMoveSuppressUntil
    st := g_ArrowHoldState["Left"]
    st.held := false, st.downTick := 0, st.comboUsed := false
    g_ArrowPostMoveSuppressUntil := 0
}

~*Right Up:: {
    global g_ArrowHoldState, g_ArrowPostMoveSuppressUntil
    st := g_ArrowHoldState["Right"]
    st.held := false, st.downTick := 0, st.comboUsed := false
    g_ArrowPostMoveSuppressUntil := 0
}

~*Up Up:: {
    global g_ArrowHoldState, g_ArrowPostMoveSuppressUntil
    st := g_ArrowHoldState["Up"]
    st.held := false, st.downTick := 0, st.comboUsed := false
    g_ArrowPostMoveSuppressUntil := 0
}

~*Down Up:: {
    global g_ArrowHoldState, g_ArrowPostMoveSuppressUntil
    st := g_ArrowHoldState["Down"]
    st.held := false, st.downTick := 0, st.comboUsed := false
    g_ArrowPostMoveSuppressUntil := 0
}
````

---

### 40. `Z-Modules\WindowTileManager\WtmAutoTile.ahk`

* **文件名**：`WtmAutoTile.ahk`
* **相对路径**：`Z-Modules\WindowTileManager\WtmAutoTile.ahk`
* **绝对路径**：`C:\Users\raymond\Desktop\Hotkey-R\Z-Modules\WindowTileManager\WtmAutoTile.ahk`
* **文件类型**：AutoHotkey 脚本 (`.ahk`)
* **代码行数**：684 行

````autohotkey
#Requires AutoHotkey v2.0
; ==============================================================================
; 文件: Z-Modules\WindowTileManager\WtmAutoTile.ahk
; 说明: ShellHook 监听、Explorer 重启重注册、非阻塞重试队列、漏网新窗巡检、
;       新窗口智能槽位吸附与多阶段防回弹居中校正引擎
; ==============================================================================

class WtmAutoTile {
    static InitShellHook() {
        ; 预设所有物理显示器的默认分屏状态为 4 槽位
        Loop MonitorGetCount() {
            WtmState.lastSplitModes[A_Index] := WtmState.DEFAULT_SPLIT_MODE
        }

        ; 启动/重载时快照所有现存顶层窗口，防止重载后误重排旧窗口
        this.SnapshotExistingWindows()

        DllCall("User32\RegisterShellHookWindow", "Ptr", A_ScriptHwnd)
        if (!WtmState.shellHookMsgId) {
            WtmState.shellHookMsgId := DllCall("User32\RegisterWindowMessage", "Str", "SHELLHOOK", "UInt")
            OnMessage(WtmState.shellHookMsgId, (wParam, lParam, *) => WtmAutoTile.OnShellHook(wParam, lParam))
        }

        ; 监听 Explorer 重启 (TaskbarCreated)，自动重新注册 ShellHook
        if (!WtmState.taskbarCreatedId) {
            WtmState.taskbarCreatedId := DllCall("User32\RegisterWindowMessage", "Str", "TaskbarCreated", "UInt")
            OnMessage(WtmState.taskbarCreatedId, (*) => WtmAutoTile.OnTaskbarCreated())
        }

        ; 高频巡检：监听置顶窗口尺寸是否被手动拖拽改变
        SetTimer(() => WtmPinManager.TrackPinnedWindows(), 180)
        ; 轻量兜底巡检：捕获 Win11 资源管理器 / Electron 等绕过 ShellHook 或异步去遮罩的新窗口
        SetTimer(() => WtmAutoTile.ScanUnseenNewWindows(), 450)
    }

    static OnTaskbarCreated() {
        try DllCall("User32\RegisterShellHookWindow", "Ptr", A_ScriptHwnd)
    }

    static SnapshotExistingWindows() {
        for hwnd in WinGetList() {
            if (!hwnd || !DllCall("User32\IsWindow", "Ptr", hwnd))
                continue
            if (!DllCall("User32\IsWindowVisible", "Ptr", hwnd))
                continue
            cloaked := 0
            DllCall("dwmapi\DwmGetWindowAttribute", "Ptr", hwnd, "UInt", 14, "UInt*", &cloaked, "UInt", 4)
            ; 登记当前可见窗口与其它虚拟桌面上的已存在窗口 (DWM_CLOAKED_SHELL = 2)
            if (cloaked == 0 || cloaked == 2) {
                WtmState.knownHwnds[hwnd] := true
            }
        }
    }

    static ScanUnseenNewWindows() {
        global g_IsScriptPaused
        if (g_IsScriptPaused || A_IsSuspended || A_IsPaused)
            return

        if (WtmState.isTaskViewActive || WinActive("ahk_class MultitaskingViewFrame"))
            return

        WtmState.PruneProcessedHwnds()

        for hwnd in WinGetList() {
            if (!hwnd)
                continue

            if (WtmState.processedHwnds.Has(hwnd)) {
                WtmState.knownHwnds[hwnd] := true
                continue
            }
            if (WtmState.knownHwnds.Has(hwnd) || WtmState.pendingAutoTile.Has(hwnd))
                continue
            if (WtmState.IsAutoTileSuppressed(hwnd) || WtmState.pinnedWindows.Has(hwnd)) {
                WtmState.knownHwnds[hwnd] := true
                continue
            }

            if !WtmWinUtil.IsValidNewWindow(hwnd)
                continue

            minMax := 0
            try minMax := WinGetMinMax("ahk_id " . hwnd)
            catch
                continue

            ; 若当前屏幕本就是全屏(1)模式且新窗口已自行最大化，直接登记跳过
            if (minMax == 1) {
                curMon := WtmWinUtil.GetWindowMonitor(hwnd)
                curMode := WtmState.lastSplitModes.Has(curMon) ? WtmState.lastSplitModes[curMon] : WtmState.DEFAULT_SPLIT_MODE
                if (curMode == 1) {
                    WtmState.knownHwnds[hwnd] := true
                    continue
                }
            }

            this.ScheduleAutoTile(hwnd, 20)
        }
    }

    static NotifyTaskView() {
        WtmState.isTaskViewActive := true
        WtmState.taskViewTime := A_TickCount

        actHwnd := WinActive("A")
        if (actHwnd && WinExist("ahk_id " . actHwnd)) {
            WtmState.lastActiveHwndBeforeTaskView := actHwnd
            curMon := WtmWinUtil.GetWindowMonitor(actHwnd)
            WtmState.lastActiveSlotBeforeTaskView := WtmGeometry.GetWindowSlotIndex(actHwnd, curMon)
        }

        WtmState.slotTopWinBeforeTaskView := Map()
        Loop MonitorGetCount() {
            mon := A_Index
            candidates := WtmWinUtil.GetCandidateWindows(mon)
            for h in candidates {
                if (WtmState.pinnedWindows.Has(h))
                    continue
                minMax := 0
                try minMax := WinGetMinMax("ahk_id " . h)
                catch
                    continue
                if (minMax != 0)
                    continue
                sIdx := WtmGeometry.GetWindowSlotIndex(h, mon)
                if (sIdx == 0)
                    continue
                key := mon . "_" . sIdx
                if !WtmState.slotTopWinBeforeTaskView.Has(key) {
                    WtmState.slotTopWinBeforeTaskView[key] := h
                }
            }
        }
    }

    static OnShellHook(wParam, lParam) {
        global g_IsScriptPaused
        if (g_IsScriptPaused || A_IsSuspended || A_IsPaused)
            return

        if (!lParam)
            return

        if (wParam == 1) {
            ; 1 = HSHELL_WINDOWCREATED (新窗口创建自适应，进入非阻塞重试队列)
            this.ScheduleAutoTile(lParam, 40)
        } else if (wParam == 2) {
            ; 2 = HSHELL_WINDOWDESTROYED (清理缓存，防止 HWND 复用造成误判)
            WtmState.OnWindowDestroyed(lParam)
        } else if (wParam == 4 || wParam == 32772) {
            ; 4 = HSHELL_WINDOWACTIVATED, 32772 = HSHELL_RUDEAPPACTIVATED
            cls := ""
            try cls := WinGetClass("ahk_id " . lParam)
            if (cls == "MultitaskingViewFrame" || cls == "XamlExplorerHostIslandWindow" || InStr(cls, "TaskView")) {
                this.NotifyTaskView()
                return
            }

            ; 兜底漏发 HSHELL_WINDOWCREATED 的新窗口 (如 Win11 标签页资源管理器 / 复用进程应用)
            if (!WtmState.knownHwnds.Has(lParam)
             && !WtmState.processedHwnds.Has(lParam)
             && !WtmState.pendingAutoTile.Has(lParam)
             && !WtmState.IsAutoTileSuppressed(lParam)) {
                this.ScheduleAutoTile(lParam, 35)
                return
            }

            SetTimer(() => WtmAutoTile.HandleWindowActivated(lParam), -50)
        }
    }

    ; --- 焦点切换监听：保护置顶槽位不被侵入，并支持 Win+Tab 激活底层窗口弹跳 ---
    static HandleWindowActivated(hwnd) {
        if (!hwnd || !WinExist("ahk_id " . hwnd))
            return

        WtmState.CleanPinnedWindows()
        if (WtmState.pinnedWindows.Has(hwnd))
            return

        if !WtmWinUtil.IsValidWindowForEvacuate(hwnd)
            return

        if (WtmState.IsAutoTileSuppressed(hwnd))
            return

        minMax := 0
        try minMax := WinGetMinMax("ahk_id " . hwnd)
        catch
            return

        ; 激活窗口处于最大化状态时直接退出
        if (minMax == 1)
            return

        ; 唤醒最小化窗口
        if (minMax == -1) {
            try WinRestore("ahk_id " . hwnd)
            Loop 12 {
                Sleep(25)
                try minMax := WinGetMinMax("ahk_id " . hwnd)
                if (minMax != -1)
                    break
            }
        }

        if (minMax == 1)
            return

        curMon := WtmWinUtil.GetWindowMonitor(hwnd)
        wL := 0, wT := 0, wR := 0, wB := 0
        if !MonitorGetWorkArea(curMon, &wL, &wT, &wR, &wB)
            return

        workW := wR - wL
        workH := wB - wT
        isVertical := (workW < workH)
        splitCount := WtmState.lastSplitModes.Has(curMon) ? WtmState.lastSplitModes[curMon] : WtmState.DEFAULT_SPLIT_MODE
        slots := WtmGeometry.CalculateSlots(splitCount, wL, wT, workW, workH, isVertical)
        if (slots.Length <= 1)
            return

        curSlotIdx := WtmGeometry.GetWindowSlotIndex(hwnd, curMon)
        if (curSlotIdx == 0)
            return

        pinnedSlotMap := WtmPinManager.GetPinnedSlotMap(curMon)

        isFromWinTab := (WtmState.isTaskViewActive || (WtmState.taskViewTime > 0 && (A_TickCount - WtmState.taskViewTime < 15000)))
        WtmState.isTaskViewActive := false
        WtmState.taskViewTime := 0

        slotKey := curMon . "_" . curSlotIdx
        wasCoveredBeforeTaskView := false
        if WtmState.slotTopWinBeforeTaskView.Has(slotKey) {
            topHwndBefore := WtmState.slotTopWinBeforeTaskView[slotKey]
            if (topHwndBefore != hwnd && WinExist("ahk_id " . topHwndBefore)) {
                wasCoveredBeforeTaskView := true
            }
        }

        ; 核心防护 1：落在已被置顶窗口占用的槽位内时，立即迁往非置顶空闲/最久未使用槽位
        if (pinnedSlotMap.Has(curSlotIdx)) {
            bestTargetSlotIdx := WtmGeometry.PickBestNonPinnedSlot(curMon, slots, curSlotIdx, hwnd)
            if (bestTargetSlotIdx > 0) {
                WtmState.CancelEnforceForHwnd(hwnd)
                WtmWinUtil.ApplySlotToWindow(hwnd, slots[bestTargetSlotIdx])
                try WinSetAlwaysOnTop(0, "ahk_id " . hwnd)
                WtmWinUtil.BringToTop(hwnd)
                WtmState.slotLastActiveTime[curMon . "_" . bestTargetSlotIdx] := A_TickCount
            }
            return
        }

        ; 核心防护 2：Win+Tab 激活普通槽位中被覆盖窗口时，弹跳至其他非置顶槽位
        isInRecentSlot := (curSlotIdx == WtmState.lastActiveSlotBeforeTaskView)
        if (isFromWinTab && wasCoveredBeforeTaskView && isInRecentSlot) {
            bestTargetSlotIdx := WtmGeometry.PickBestNonPinnedSlot(curMon, slots, curSlotIdx, hwnd)
            if (bestTargetSlotIdx > 0) {
                WtmState.CancelEnforceForHwnd(hwnd)
                WtmWinUtil.ApplySlotToWindow(hwnd, slots[bestTargetSlotIdx])
                try WinSetAlwaysOnTop(0, "ahk_id " . hwnd)
                WtmWinUtil.BringToTop(hwnd)
                WtmState.slotLastActiveTime[curMon . "_" . bestTargetSlotIdx] := A_TickCount
                return
            }
        }

        WtmState.slotLastActiveTime[curMon . "_" . curSlotIdx] := A_TickCount
    }

    static HandleAutoTile(hwnd) {
        this.ScheduleAutoTile(hwnd, 0)
    }

    ; --- 非阻塞延迟重试调度器：防止因短暂 cloaked/无标题/尺寸未提交而漏吸附 ---
    static ScheduleAutoTile(hwnd, delayMs := 40) {
        global g_IsScriptPaused
        if (!hwnd || g_IsScriptPaused || A_IsSuspended || A_IsPaused)
            return

        if !DllCall("User32\IsWindow", "Ptr", hwnd)
            return

        if (WtmState.IsAutoTileSuppressed(hwnd)) {
            WtmState.knownHwnds[hwnd] := true
            return
        }

        if (WtmState.processedHwnds.Has(hwnd) || WtmState.pinnedWindows.Has(hwnd)) {
            WtmState.knownHwnds[hwnd] := true
            return
        }

        if (WtmState.pendingAutoTile.Has(hwnd))
            return

        timerFn := () => WtmAutoTile.TryAutoTileStep(hwnd)
        WtmState.pendingAutoTile[hwnd] := {
            startTick: A_TickCount,
            attempts: 0,
            timerFn: timerFn
        }

        if (delayMs <= 0) {
            this.TryAutoTileStep(hwnd)
        } else {
            SetTimer(timerFn, -delayMs)
        }
    }

    static TryAutoTileStep(hwnd) {
        global g_IsScriptPaused
        if (!hwnd || g_IsScriptPaused || A_IsSuspended || A_IsPaused) {
            WtmState.CancelPendingAutoTile(hwnd)
            return
        }

        if (!DllCall("User32\IsWindow", "Ptr", hwnd)) {
            WtmState.CancelPendingAutoTile(hwnd)
            return
        }

        if (WtmState.IsAutoTileSuppressed(hwnd) || WtmState.processedHwnds.Has(hwnd) || WtmState.pinnedWindows.Has(hwnd)) {
            WtmState.knownHwnds[hwnd] := true
            WtmState.CancelPendingAutoTile(hwnd)
            return
        }

        if (!WtmState.pendingAutoTile.Has(hwnd))
            return

        info := WtmState.pendingAutoTile[hwnd]
        info.attempts++
        elapsed := A_TickCount - info.startTick

        ; 永久忽略的系统类或截图工具直接中止并登记，避免无效轮询
        if (WtmWinUtil.IsPermanentlyIgnoredWindow(hwnd)) {
            WtmState.knownHwnds[hwnd] := true
            WtmState.CancelPendingAutoTile(hwnd)
            return
        }

        ready := false
        isVis := DllCall("User32\IsWindowVisible", "Ptr", hwnd) ? true : false
        cloaked := 0
        if (isVis) {
            DllCall("dwmapi\DwmGetWindowAttribute", "Ptr", hwnd, "UInt", 14, "UInt*", &cloaked, "UInt", 4)
            if (cloaked == 0) {
                w := 0, h := 0
                try WinGetPos(,, &w, &h, "ahk_id " . hwnd)
                if (w > 120 && h > 120 && WtmWinUtil.IsValidNewWindow(hwnd)) {
                    ready := true
                }
            }
        }

        if (!ready) {
            if (elapsed >= WtmState.AUTO_TILE_MAX_WAIT_MS) {
                ; 若窗口已可见且无遮罩但超时仍未通过校验（如小型浮窗/不可缩放框），标记已见避免反复入队
                if (isVis && cloaked == 0) {
                    WtmState.knownHwnds[hwnd] := true
                }
                WtmState.CancelPendingAutoTile(hwnd)
                return
            }
            SetTimer(info.timerFn, -WtmState.AUTO_TILE_RETRY_MS)
            return
        }

        WtmState.CancelPendingAutoTile(hwnd)
        this.ExecuteAutoTile(hwnd)
    }

    ; --- 新窗口智能吸附分屏核心执行 ---
    static ExecuteAutoTile(hwnd) {
        if (!hwnd || !DllCall("User32\IsWindow", "Ptr", hwnd))
            return

        WtmPinManager.SyncPinnedWindowsState()

        if (WtmState.IsAutoTileSuppressed(hwnd) || WtmState.processedHwnds.Has(hwnd) || WtmState.pinnedWindows.Has(hwnd))
            return

        if (!WtmWinUtil.IsValidNewWindow(hwnd))
            return

        now := A_TickCount
        WtmState.processedHwnds[hwnd] := now
        WtmState.knownHwnds[hwnd] := true
        WtmState.PruneProcessedHwnds(15000)

        targetMon := WtmWinUtil.GetCurrentMouseMonitor()
        wL := 0, wT := 0, wR := 0, wB := 0
        if !MonitorGetWorkArea(targetMon, &wL, &wT, &wR, &wB)
            return

        workW := wR - wL
        workH := wB - wT

        visibleWins := []
        dominantMode := WtmGeometry.DetectDominantMode(targetMon, hwnd, &visibleWins)
        WtmState.lastSplitModes[targetMon] := dominantMode

        if (dominantMode == 1) {
            minMax := 0
            try minMax := WinGetMinMax("ahk_id " . hwnd)
            fullSlot := { x: wL, y: wT, w: workW, h: workH }
            seq := WtmState.NextAutoTileSeq(hwnd)
            tiledTick := A_TickCount

            if (minMax == -1 || (minMax == 1 && WtmWinUtil.GetWindowMonitor(hwnd) != targetMon)) {
                WtmWinUtil.EnsureNormal(hwnd, 25)
                minMax := 0
            }

            if (minMax != 1) {
                ; 先贴合目标显示器完整工作区（不再缩成居中 1/2x1/2），再最大化并附带 SW_MAXIMIZE 兜底
                WtmWinUtil.ApplySlotToWindow(hwnd, fullSlot)
                WtmWinUtil.EnsureMaximized(hwnd, 25)
            }

            WtmWinUtil.BringToTop(hwnd)
            this.ScheduleEnforceSequence(hwnd, fullSlot, 1, seq, tiledTick)
            return
        }

        slots := WtmGeometry.CalculateSlots(dominantMode, wL, wT, workW, workH, (workW < workH))
        slotCount := slots.Length
        if (slotCount == 0)
            return

        pinnedOccupiedSlots := WtmPinManager.GetPinnedSlotMap(targetMon)
        isOverlappingMode := (dominantMode == 5 || dominantMode == 6)

        slotTopRank := Map()
        occupiedMap := Map()

        for zIdx, exHwnd in visibleWins {
            if (WtmState.pinnedWindows.Has(exHwnd))
                continue

            try {
                bestSlot := WtmGeometry.GetWindowSlotIndex(exHwnd, targetMon, dominantMode)
                if (bestSlot == 0)
                    continue

                ex := 0, ey := 0, ew := 0, eh := 0
                WinGetPos(&ex, &ey, &ew, &eh, "ahk_id " . exHwnd)
                tSlot := slots[bestSlot]

                if (isOverlappingMode) {
                    sMidX := tSlot.x + (tSlot.w // 2)
                    sMidY := tSlot.y + (tSlot.h // 2)
                    wMidX := ex + (ew // 2)
                    wMidY := ey + (eh // 2)
                    if (Abs(wMidX - sMidX) > 75 || Abs(wMidY - sMidY) > 75) {
                        if (ew < tSlot.w * 0.65 || eh < tSlot.h * 0.65)
                            continue
                    }
                } else {
                    if (ew < tSlot.w * 0.70 || eh < tSlot.h * 0.70)
                        continue
                }

                occupiedMap[bestSlot] := true
                if !slotTopRank.Has(bestSlot) {
                    slotTopRank[bestSlot] := zIdx
                }

                sKey := targetMon . "_" . bestSlot
                if !WtmState.slotLastActiveTime.Has(sKey) {
                    WtmState.slotLastActiveTime[sKey] := now - (zIdx * 100)
                }
            }
        }

        chosenSlotIdx := 0

        ; 规则 1：优先承接刚释放出的旧置顶槽位
        if (WtmState.recentlyVacatedSlots.Has(targetMon)) {
            vacatedSlot := WtmState.recentlyVacatedSlots[targetMon]
            WtmState.recentlyVacatedSlots.Delete(targetMon)
            if (!pinnedOccupiedSlots.Has(vacatedSlot) && vacatedSlot <= slotCount) {
                chosenSlotIdx := vacatedSlot
            }
        }

        ; 规则 2：分配至未被占领且未置顶的空闲槽位
        if (chosenSlotIdx == 0) {
            if (dominantMode == 5) {
                Loop slotCount {
                    sIdx := slotCount - A_Index + 1
                    if (!occupiedMap.Has(sIdx) && !pinnedOccupiedSlots.Has(sIdx)) {
                        chosenSlotIdx := sIdx
                        break
                    }
                }
            } else {
                for sIdx, s in slots {
                    if (!occupiedMap.Has(sIdx) && !pinnedOccupiedSlots.Has(sIdx)) {
                        chosenSlotIdx := sIdx
                        break
                    }
                }
            }
        }

        ; 规则 3：槽位全满时 (重叠布局按最早激活顺序替换，常规布局按 Z 序 LRU 替换)
        if (chosenSlotIdx == 0) {
            if (isOverlappingMode) {
                oldestActiveTime := 0x7FFFFFFFFFFFFFFF
                oldestZRank := -1
                for sIdx, s in slots {
                    if pinnedOccupiedSlots.Has(sIdx)
                        continue
                    sKey := targetMon . "_" . sIdx
                    actTime := WtmState.slotLastActiveTime.Has(sKey) ? WtmState.slotLastActiveTime[sKey] : 0
                    zRank := slotTopRank.Has(sIdx) ? slotTopRank[sIdx] : 999999
                    if (actTime < oldestActiveTime || (actTime == oldestActiveTime && zRank > oldestZRank)) {
                        oldestActiveTime := actTime
                        oldestZRank := zRank
                        chosenSlotIdx := sIdx
                    }
                }
            } else {
                maxRank := -1
                for sIdx, s in slots {
                    if pinnedOccupiedSlots.Has(sIdx)
                        continue
                    rank := slotTopRank.Has(sIdx) ? slotTopRank[sIdx] : 999999
                    if (rank > maxRank) {
                        maxRank := rank
                        chosenSlotIdx := sIdx
                    }
                }
            }

            if (chosenSlotIdx == 0) {
                for sIdx, s in slots {
                    if !pinnedOccupiedSlots.Has(sIdx) {
                        chosenSlotIdx := sIdx
                        break
                    }
                }
            }
        }

        if (chosenSlotIdx == 0)
            chosenSlotIdx := slotCount

        WtmWinUtil.EnsureNormal(hwnd, 25)

        targetSlot := slots[chosenSlotIdx]
        seq := WtmState.NextAutoTileSeq(hwnd)
        tiledTick := A_TickCount

        WtmWinUtil.ApplySlotToWindow(hwnd, targetSlot)
        WtmWinUtil.BringToTop(hwnd)
        WtmState.slotLastActiveTime[targetMon . "_" . chosenSlotIdx] := A_TickCount

        ; 多阶段回弹校正：防止应用在启动后异步恢复居中默认位置/尺寸
        this.ScheduleEnforceSequence(hwnd, targetSlot, dominantMode, seq, tiledTick)
    }

    static ScheduleEnforceSequence(hwnd, targetSlot, mode, seq, tiledTick) {
        timerList := []
        delays := WtmState.ENFORCE_DELAYS_MS
        total := delays.Length
        for idx, delayMs in delays {
            isFinal := (idx == total)
            fn := ((h, slotObj, m, s, tTick, fin, *) => WtmAutoTile.EnforcePosition(h, slotObj.x, slotObj.y, slotObj.w, slotObj.h, m, s, true, tTick, fin)).Bind(hwnd, targetSlot, mode, seq, tiledTick, isFinal)
            timerList.Push(fn)
            SetTimer(fn, -delayMs)
        }
        WtmState.enforceTimers[hwnd] := timerList
    }

    ; --- 多阶段回弹校正 (带序列令牌验证与左键拖拽让步) ---
    static EnforcePosition(hwnd, expX, expY, expW, expH, mode, seq := 0, isSlotCoords := true, tiledTick := 0, isFinal := true) {
        if (isFinal && WtmState.enforceTimers.Has(hwnd)) {
            if (seq == 0 || (WtmState.autoTileSeq.Has(hwnd) && WtmState.autoTileSeq[hwnd] == seq))
                WtmState.enforceTimers.Delete(hwnd)
        }

        if (!hwnd || !DllCall("User32\IsWindow", "Ptr", hwnd)) {
            WtmState.CancelEnforceForHwnd(hwnd)
            return
        }

        ; 过期校验令牌直接丢弃，不干扰后续手动操作
        if (seq > 0 && (!WtmState.autoTileSeq.Has(hwnd) || WtmState.autoTileSeq[hwnd] != seq))
            return

        if (WtmState.IsAutoTileSuppressed(hwnd) || WtmState.pinnedWindows.Has(hwnd)) {
            WtmState.CancelEnforceForHwnd(hwnd)
            return
        }

        ; 用户正在按住左键拖拽/缩放该窗口时，立刻放弃后续自动回拉
        if (GetKeyState("LButton", "P")) {
            actHwnd := WinActive("A")
            hoverRoot := 0
            MouseGetPos(,, &mRaw)
            if (mRaw) {
                hoverRoot := DllCall("User32\GetAncestor", "Ptr", mRaw, "UInt", 2, "Ptr")
                if (!hoverRoot)
                    hoverRoot := mRaw
            }
            if (actHwnd == hwnd || hoverRoot == hwnd) {
                WtmState.CancelEnforceForHwnd(hwnd)
                return
            }
        }

        minMax := 0
        try minMax := WinGetMinMax("ahk_id " . hwnd)
        catch
            return

        if (minMax == -1) {
            WtmState.CancelEnforceForHwnd(hwnd)
            return
        }

        if (mode == 1) {
            needFix := (minMax != 1)
            if (!needFix && expW > 0 && expH > 0) {
                ptX := expX + (expW // 2)
                ptY := expY + (expH // 2)
                pt := ((ptY & 0xFFFFFFFF) << 32) | (ptX & 0xFFFFFFFF)
                expMonH := DllCall("User32\MonitorFromPoint", "Int64", pt, "UInt", 2, "Ptr")
                curMonH := DllCall("User32\MonitorFromWindow", "Ptr", hwnd, "UInt", 2, "Ptr")
                if (expMonH && curMonH && expMonH != curMonH)
                    needFix := true
            }

            if (needFix) {
                if (minMax == 1)
                    WtmWinUtil.EnsureNormal(hwnd, 20)
                if (expW > 0 && expH > 0)
                    WtmWinUtil.ApplySlotToWindow(hwnd, { x: expX, y: expY, w: expW, h: expH })
                WtmWinUtil.EnsureMaximized(hwnd, 20)
            }
            return
        }

        ; 分屏模式下若应用在刚创建 1.8 秒内自行最大化，恢复正常态并重新贴合槽位
        if (minMax == 1) {
            if (tiledTick > 0 && (A_TickCount - tiledTick) <= 1800) {
                if !WtmWinUtil.EnsureNormal(hwnd, 20)
                    return
            } else {
                WtmState.CancelEnforceForHwnd(hwnd)
                return
            }
        }

        if (isSlotCoords) {
            comp := WtmWinUtil.GetDwmFrameCompensation(hwnd)
            targetX := expX - comp.left
            targetY := expY - comp.top
            targetW := expW + comp.left + comp.right
            targetH := expH + comp.top + comp.bottom
        } else {
            targetX := expX
            targetY := expY
            targetW := expW
            targetH := expH
        }

        tol := WtmState.ENFORCE_TOLERANCE_PX
        try {
            cx := 0, cy := 0, cw := 0, ch := 0
            WinGetPos(&cx, &cy, &cw, &ch, "ahk_id " . hwnd)
            if (cx <= -10000 || cy <= -10000)
                return
            if (Abs(cx - targetX) > tol || Abs(cy - targetY) > tol || Abs(cw - targetW) > tol || Abs(ch - targetH) > tol) {
                WinMove(targetX, targetY, targetW, targetH, "ahk_id " . hwnd)
            }
        }
    }
}
````

---

### 41. `Z-Modules\WindowTileManager\WtmGeometry.ahk`

* **文件名**：`WtmGeometry.ahk`
* **相对路径**：`Z-Modules\WindowTileManager\WtmGeometry.ahk`
* **绝对路径**：`C:\Users\raymond\Desktop\Hotkey-R\Z-Modules\WindowTileManager\WtmGeometry.ahk`
* **文件类型**：AutoHotkey 脚本 (`.ahk`)
* **代码行数**：503 行

````autohotkey
#Requires AutoHotkey v2.0
; ==============================================================================
; 文件: Z-Modules\WindowTileManager\WtmGeometry.ahk
; 说明: 槽位网格计算、归槽判定、居中叠加识别、主分屏模式投票与非置顶最优槽位选择
; ==============================================================================

class WtmGeometry {
    static CalculateSlots(splitCount, left, top, width, height, isVertical) {
        slots := []
        gap := WtmState.NORMAL_GAP

        switch splitCount {
            case 2:
                if (!isVertical) {
                    availW := width - gap
                    w1 := availW // 2
                    w2 := availW - w1
                    slots.Push({ x: left,            y: top, w: w1, h: height })
                    slots.Push({ x: left + w1 + gap, y: top, w: w2, h: height })
                } else {
                    availH := height - gap
                    h1 := availH // 2
                    h2 := availH - h1
                    slots.Push({ x: left, y: top,            w: width, h: h1 })
                    slots.Push({ x: left, y: top + h1 + gap, w: width, h: h2 })
                }

            case 3:
                if (!isVertical) {
                    availW := width - (gap * 2)
                    w0 := availW // 3
                    w3 := availW - (w0 * 2)
                    slots.Push({ x: left,               y: top, w: w0, h: height })
                    slots.Push({ x: left + w0 + gap,    y: top, w: w0, h: height })
                    slots.Push({ x: left + (w0+gap)*2,  y: top, w: w3, h: height })
                } else {
                    availH := height - (gap * 2)
                    h0 := availH // 3
                    h3 := availH - (h0 * 2)
                    slots.Push({ x: left, y: top,               w: width, h: h0 })
                    slots.Push({ x: left, y: top + h0 + gap,    w: width, h: h0 })
                    slots.Push({ x: left, y: top + (h0+gap)*2,  w: width, h: h3 })
                }

            case 4:
                availW := width - gap
                w1 := availW // 2
                w2 := availW - w1

                availH := height - gap
                h1 := availH // 2
                h2 := availH - h1

                slots.Push({ x: left,            y: top,            w: w1, h: h1 })  ; 1: 左上
                slots.Push({ x: left + w1 + gap, y: top,            w: w2, h: h1 })  ; 2: 右上
                slots.Push({ x: left,            y: top + h1 + gap, w: w1, h: h2 })  ; 3: 左下
                slots.Push({ x: left + w1 + gap, y: top + h1 + gap, w: w2, h: h2 })  ; 4: 右下

            case 5:
                sideGap := IsSet(CFG_Stack5SideGap) ? CFG_Stack5SideGap : 15
                slotW := width / 3
                winW := Round(slotW - 2 * sideGap)
                step := (width - winW) / 4
                Loop 5 {
                    pos := A_Index - 1
                    slots.Push({ x: left + Round(step * pos), y: top, w: winW, h: height })
                }

            case 6:
                if (!isVertical) {
                    lrGap := WtmState.SPLIT6_CENTER_GAP
                    availW := width - lrGap
                    w1 := availW // 2
                    w2 := availW - w1
                    wMid := w1

                    xLeft  := left
                    xMid   := left + ((width - wMid) // 2)
                    xRight := left + w1 + lrGap

                    availH := height - gap
                    h1 := availH // 2
                    h2 := availH - h1
                    y2 := top + h1 + gap

                    slots.Push({ x: xLeft,  y: top, w: w1,   h: h1 })  ; 1: 左上 (1/4屏面积)
                    slots.Push({ x: xMid,   y: top, w: wMid, h: h1 })  ; 2: 中上 (1/4屏面积, 居中叠加)
                    slots.Push({ x: xRight, y: top, w: w2,   h: h1 })  ; 3: 右上 (1/4屏面积)
                    slots.Push({ x: xLeft,  y: y2,  w: w1,   h: h2 })  ; 4: 左下 (1/4屏面积)
                    slots.Push({ x: xMid,   y: y2,  w: wMid, h: h2 })  ; 5: 中下 (1/4屏面积, 居中叠加)
                    slots.Push({ x: xRight, y: y2,  w: w2,   h: h2 })  ; 6: 右下 (1/4屏面积)
                } else {
                    availW := width - gap
                    w1 := availW // 2
                    w2 := availW - w1
                    x2 := left + w1 + gap

                    availH := height - gap
                    h1 := availH // 2
                    h2 := availH - h1
                    hMid := h1

                    yTop := top
                    yMid := top + ((height - hMid) // 2)
                    yBot := top + h1 + gap

                    slots.Push({ x: left, y: yTop, w: w1, h: h1 })
                    slots.Push({ x: x2,   y: yTop, w: w2, h: h1 })
                    slots.Push({ x: left, y: yMid, w: w1, h: hMid })
                    slots.Push({ x: x2,   y: yMid, w: w2, h: hMid })
                    slots.Push({ x: left, y: yBot, w: w1, h: h2 })
                    slots.Push({ x: x2,   y: yBot, w: w2, h: h2 })
                }
        }
        return slots
    }

    static GetActiveMonitorSlots(mon) {
        if (WtmState.HasOwnProp("monitorSlots") && IsObject(WtmState.monitorSlots) && WtmState.monitorSlots.Has(mon)) {
            cached := WtmState.monitorSlots[mon]
            if (IsObject(cached) && cached.Length >= 2)
                return cached
        }

        wL := 0, wT := 0, wR := 0, wB := 0
        if !MonitorGetWorkArea(mon, &wL, &wT, &wR, &wB)
            return []

        workW := wR - wL
        workH := wB - wT
        isVertical := (workW < workH)

        splitCount := WtmState.lastSplitModes.Has(mon) ? WtmState.lastSplitModes[mon] : 0
        if (splitCount < 2) {
            visibleWins := []
            splitCount := this.DetectDominantMode(mon, 0, &visibleWins)
        }
        if (splitCount >= 2) {
            return this.CalculateSlots(splitCount, wL, wT, workW, workH, isVertical)
        }
        return []
    }

    static BuildSlotCycleOrder(slotCount) {
        if (slotCount == 4)
            return [1, 2, 4, 3]       ; 2x2 网格：左上 -> 右上 -> 右下 -> 左下 (顺时针)
        if (slotCount == 6)
            return [1, 2, 3, 6, 5, 4] ; 2x3 网格：上排左中右 -> 下排右中左 (顺时针)

        order := []
        Loop slotCount
            order.Push(A_Index)
        return order
    }

    static GetWindowSlotIndex(hwnd, mon, overrideSplitCount := 0) {
        if !hwnd || !WinExist("ahk_id " . hwnd)
            return 0

        minMax := 0
        try minMax := WinGetMinMax("ahk_id " . hwnd)
        catch
            return 0

        ; 最大化窗口覆盖全屏，绝不属于任何子槽位
        if (minMax == 1)
            return 0

        wL := 0, wT := 0, wR := 0, wB := 0
        if !MonitorGetWorkArea(mon, &wL, &wT, &wR, &wB)
            return 0

        workW := wR - wL
        workH := wB - wT
        isVertical := (workW < workH)
        splitCount := (overrideSplitCount > 0) ? overrideSplitCount : (WtmState.lastSplitModes.Has(mon) ? WtmState.lastSplitModes[mon] : WtmState.DEFAULT_SPLIT_MODE)
        slots := this.CalculateSlots(splitCount, wL, wT, workW, workH, isVertical)
        if (slots.Length == 0)
            return 0

        wx := 0, wy := 0, ww := 0, wh := 0
        if (minMax == -1) {
            wp := Buffer(44, 0)
            NumPut("UInt", 44, wp, 0)
            if DllCall("User32\GetWindowPlacement", "Ptr", hwnd, "Ptr", wp) {
                rcL := NumGet(wp, 28, "Int")
                rcT := NumGet(wp, 32, "Int")
                rcR := NumGet(wp, 36, "Int")
                rcB := NumGet(wp, 40, "Int")
                wx := rcL, wy := rcT, ww := rcR - rcL, wh := rcB - rcT
            }
        } else {
            try WinGetPos(&wx, &wy, &ww, &wh, "ahk_id " . hwnd)
        }

        ; 兼容主屏左侧/上方的负坐标副屏 (仅过滤最小化幽灵坐标 -32000)
        if (ww <= 0 || wh <= 0 || wx <= -10000 || wy <= -10000)
            return 0

        midX := wx + (ww // 2)
        midY := wy + (wh // 2)

        bestSlot := 1
        minDistSq := 0x7FFFFFFFFFFFFFFF
        for idx, s in slots {
            sMidX := s.x + (s.w // 2)
            sMidY := s.y + (s.h // 2)
            d := ((midX - sMidX) ** 2) + ((midY - sMidY) ** 2)
            if (d < minDistSq) {
                minDistSq := d
                bestSlot := idx
            }
        }
        return bestSlot
    }

    static GetSlotAtPoint(ptX, ptY, slots) {
        if (slots.Length == 0)
            return 0

        bestIdx := 0
        minDistSq := 0x7FFFFFFFFFFFFFFF
        for idx, s in slots {
            if (ptX >= s.x && ptX < (s.x + s.w) && ptY >= s.y && ptY < (s.y + s.h)) {
                sMidX := s.x + (s.w // 2)
                sMidY := s.y + (s.h // 2)
                d := ((ptX - sMidX) ** 2) + ((ptY - sMidY) ** 2)
                if (d < minDistSq) {
                    minDistSq := d
                    bestIdx := idx
                }
            }
        }
        if (bestIdx > 0)
            return bestIdx

        ; 若指针恰好落在缝隙上，匹配中心最近的槽位
        bestIdx := 1
        minDistSq := 0x7FFFFFFFFFFFFFFF
        for idx, s in slots {
            sMidX := s.x + (s.w // 2)
            sMidY := s.y + (s.h // 2)
            d := ((ptX - sMidX) ** 2) + ((ptY - sMidY) ** 2)
            if (d < minDistSq) {
                minDistSq := d
                bestIdx := idx
            }
        }
        return bestIdx
    }

    ; --- 收紧 6 槽位居中叠加识别：必须匹配 1/4 屏面积比例、居中且贴合上下/左右屏边，防止居中浮窗误判 ---
    static IsQuarterWindowInMiddle(wx, wy, ww, wh, wL, wT, workW, workH, isVertical) {
        if (workW <= 0 || workH <= 0)
            return false

        ratioW := ww / workW
        ratioH := wh / workH
        if (Abs(ratioW - 0.5) > 0.06 || Abs(ratioH - 0.5) > 0.06)
            return false

        edgeTol := 24
        if (!isVertical) {
            midX := wx + (ww / 2)
            centerTolX := Max(36, workW * 0.04)
            if (Abs(midX - (wL + (workW / 2))) > centerTolX)
                return false

            nearTop := (Abs(wy - wT) <= edgeTol)
            nearBot := (Abs((wy + wh) - (wT + workH)) <= edgeTol)
            return (nearTop || nearBot)
        } else {
            midY := wy + (wh / 2)
            centerTolY := Max(36, workH * 0.04)
            if (Abs(midY - (wT + (workH / 2))) > centerTolY)
                return false

            nearLeft  := (Abs(wx - wL) <= edgeTol)
            nearRight := (Abs((wx + ww) - (wL + workW)) <= edgeTol)
            return (nearLeft || nearRight)
        }
    }

    ; --- 识别主分屏模式：仅让符合标准分屏比例或最大化的窗口参与投票，防止任意居中浮窗污染 lastSplitModes ---
    static DetectDominantMode(targetMon, newHwnd, &visibleWins) {
        visibleWins := []
        rawCandidates := WtmWinUtil.GetCandidateWindows(targetMon)

        countMap := Map(1, 0, 2, 0, 3, 0, 4, 0, 5, 0, 6, 0)
        matchedTotal := 0
        hasCenterQuarterWin := false

        wL := 0, wT := 0, wR := 0, wB := 0
        if !MonitorGetWorkArea(targetMon, &wL, &wT, &wR, &wB)
            return WtmState.DEFAULT_SPLIT_MODE

        workW := wR - wL
        workH := wB - wT
        isVertical := (workW < workH)
        stack5Gap := IsSet(CFG_Stack5SideGap) ? CFG_Stack5SideGap : 15
        stack5WinW := Round((workW / 3) - 2 * stack5Gap)

        for h in rawCandidates {
            if (h == newHwnd)
                continue

            minMax := 0
            try minMax := WinGetMinMax("ahk_id " . h)
            catch
                continue
            if (minMax != -1) {
                visibleWins.Push(h)
            }

            wx := 0, wy := 0, ww := 0, wh := 0, isMax := false
            if !WtmWinUtil.GetWindowNormalRect(h, &ww, &wh, &isMax, &wx, &wy)
                continue

            if (isMax) {
                countMap[1]++
                matchedTotal++
                continue
            }

            ; 仅当窗口贴合上下/左右屏边且水平/垂直居中时才判定为 6 槽位居中叠加
            if (minMax == 0 && this.IsQuarterWindowInMiddle(wx, wy, ww, wh, wL, wT, workW, workH, isVertical)) {
                hasCenterQuarterWin := true
                countMap[6]++
                matchedTotal++
                continue
            }

            ratioW := ww / workW
            ratioH := wh / workH

            if (!isVertical) {
                isStd3Col := (Abs(wx - wL) <= 25) || (Abs(wx - (wL + workW / 3)) <= 25) || (Abs(wx - (wL + 2 * workW / 3)) <= 25)
                if (ratioH >= 0.70 && Abs(ww - stack5WinW) <= 45 && (!isStd3Col || (WtmState.lastSplitModes.Has(targetMon) && WtmState.lastSplitModes[targetMon] == 5))) {
                    countMap[5]++
                    matchedTotal++
                } else if (Abs(ratioW - 0.25) <= 0.08 && Abs(ratioH - 0.5) <= 0.15) {
                    countMap[6]++
                    matchedTotal++
                } else if ((Abs(ratioW - 0.5) <= 0.12 && Abs(ratioH - 0.5) <= 0.15) || (ratioW <= 0.28 && ratioH >= 0.70)) {
                    countMap[4]++
                    matchedTotal++
                } else if (Abs(ratioW - 0.333) <= 0.08 && ratioH >= 0.70) {
                    countMap[3]++
                    matchedTotal++
                } else if (Abs(ratioW - 0.5) <= 0.12 && ratioH >= 0.70) {
                    countMap[2]++
                    matchedTotal++
                } else if (ratioW >= 0.85 && ratioH >= 0.85) {
                    countMap[1]++
                    matchedTotal++
                }
            } else {
                if (Abs(ratioH - 0.25) <= 0.08 && Abs(ratioW - 0.5) <= 0.15) {
                    countMap[6]++
                    matchedTotal++
                } else if ((Abs(ratioW - 0.5) <= 0.12 && Abs(ratioH - 0.5) <= 0.15) || (ratioH <= 0.28 && ratioW >= 0.70)) {
                    countMap[4]++
                    matchedTotal++
                } else if (Abs(ratioH - 0.333) <= 0.08 && ratioW >= 0.70) {
                    countMap[3]++
                    matchedTotal++
                } else if (Abs(ratioH - 0.5) <= 0.12 && ratioW >= 0.70) {
                    countMap[2]++
                    matchedTotal++
                } else if (ratioW >= 0.85 && ratioH >= 0.85) {
                    countMap[1]++
                    matchedTotal++
                }
            }
        }

        if (hasCenterQuarterWin)
            return 6

        if (matchedTotal == 0)
            return WtmState.lastSplitModes.Has(targetMon) ? WtmState.lastSplitModes[targetMon] : WtmState.DEFAULT_SPLIT_MODE

        bestMode := WtmState.DEFAULT_SPLIT_MODE
        maxCount := 0
        for m in [6, 5, 4, 3, 2, 1] {
            if (countMap[m] > maxCount) {
                maxCount := countMap[m]
                bestMode := m
            }
        }

        return (maxCount > 0) ? bestMode : (WtmState.lastSplitModes.Has(targetMon) ? WtmState.lastSplitModes[targetMon] : WtmState.DEFAULT_SPLIT_MODE)
    }

    ; --- 实时识别当前屏幕与悬停窗口所属的分屏布局模式 (1 / 2 / 3 / 4 / 5 / 6) ---
    static DetectLayoutForCycle(curMon, hoverWin, hoverMinMax) {
        if (hoverMinMax == 1)
            return 1

        wL := 0, wT := 0, wR := 0, wB := 0
        if !MonitorGetWorkArea(curMon, &wL, &wT, &wR, &wB)
            return WtmState.DEFAULT_SPLIT_MODE

        workW := wR - wL
        workH := wB - wT
        isVertical := (workW < workH)

        ; 1. 优先识别鼠标正下方窗口的实际几何分屏比例
        if (hoverWin && WinExist("ahk_id " . hoverWin) && hoverMinMax == 0) {
            hx := 0, hy := 0, hw := 0, hh := 0
            try WinGetPos(&hx, &hy, &hw, &hh, "ahk_id " . hoverWin)
            if (hw > 60 && hh > 60) {
                if this.IsQuarterWindowInMiddle(hx, hy, hw, hh, wL, wT, workW, workH, isVertical)
                    return 6

                ratioW := hw / workW
                ratioH := hh / workH

                if (!isVertical) {
                    stack5Gap := IsSet(CFG_Stack5SideGap) ? CFG_Stack5SideGap : 15
                    stack5WinW := Round((workW / 3) - 2 * stack5Gap)
                    if (ratioH >= 0.70 && Abs(hw - stack5WinW) <= 45) {
                        isStd3Col := (Abs(hx - wL) <= 25) || (Abs(hx - (wL + workW / 3)) <= 25) || (Abs(hx - (wL + 2 * workW / 3)) <= 25)
                        if (!isStd3Col || (WtmState.lastSplitModes.Has(curMon) && WtmState.lastSplitModes[curMon] == 5))
                            return 5
                    }
                    if (Abs(ratioW - 0.25) <= 0.08 && Abs(ratioH - 0.5) <= 0.15)
                        return 6
                    if (Abs(ratioW - 0.333) <= 0.08 && ratioH >= 0.70)
                        return 3
                    if (Abs(ratioW - 0.5) <= 0.12 && Abs(ratioH - 0.5) <= 0.15) {
                        visibleWins := []
                        return (this.DetectDominantMode(curMon, 0, &visibleWins) == 6) ? 6 : 4
                    }
                    if (Abs(ratioW - 0.5) <= 0.12 && ratioH >= 0.70)
                        return 2
                    if (ratioW >= 0.85 && ratioH >= 0.85)
                        return 1
                } else {
                    if (Abs(ratioH - 0.25) <= 0.08 && Abs(ratioW - 0.5) <= 0.15)
                        return 6
                    if (Abs(ratioH - 0.333) <= 0.08 && ratioW >= 0.70)
                        return 3
                    if (Abs(ratioW - 0.5) <= 0.12 && Abs(ratioH - 0.5) <= 0.15) {
                        visibleWins := []
                        return (this.DetectDominantMode(curMon, 0, &visibleWins) == 6) ? 6 : 4
                    }
                    if (Abs(ratioH - 0.5) <= 0.12 && ratioW >= 0.70)
                        return 2
                    if (ratioW >= 0.85 && ratioH >= 0.85)
                        return 1
                }
            }
        }

        ; 2. 悬停窗口尺寸非标准比例或鼠标位于空白区域时，扫描当前屏幕所有可见窗口自动判定
        visibleWins := []
        return this.DetectDominantMode(curMon, 0, &visibleWins)
    }

    ; --- 从非置顶槽位中选择最优目标槽位 (优先空槽位，其次最久未使用槽位) ---
    static PickBestNonPinnedSlot(mon, slots, excludeSlotIdx := 0, excludeHwnd := 0) {
        pinnedSlotMap := WtmPinManager.GetPinnedSlotMap(mon)
        eligibleSlots := []
        for sIdx, s in slots {
            if (sIdx == excludeSlotIdx || pinnedSlotMap.Has(sIdx))
                continue
            eligibleSlots.Push(sIdx)
        }

        if (eligibleSlots.Length == 0)
            return 0

        candidates := WtmWinUtil.GetCandidateWindows(mon)
        bestTargetSlotIdx := eligibleSlots[1]
        oldestTime := 0x7FFFFFFFFFFFFFFF

        for sIdx in eligibleSlots {
            sKey := mon . "_" . sIdx
            lastTime := WtmState.slotLastActiveTime.Has(sKey) ? WtmState.slotLastActiveTime[sKey] : 0

            hasAnyWin := false
            for h in candidates {
                if (h == excludeHwnd || WtmState.pinnedWindows.Has(h))
                    continue
                mState := 0
                try mState := WinGetMinMax("ahk_id " . h)
                if (mState == 0 && this.GetWindowSlotIndex(h, mon) == sIdx) {
                    hasAnyWin := true
                    break
                }
            }
            if (!hasAnyWin)
                lastTime := 0

            if (lastTime < oldestTime) {
                oldestTime := lastTime
                bestTargetSlotIdx := sIdx
            }
        }
        return bestTargetSlotIdx
    }
}
````

---

### 42. `Z-Modules\WindowTileManager\WtmPinManager.ahk`

* **文件名**：`WtmPinManager.ahk`
* **相对路径**：`Z-Modules\WindowTileManager\WtmPinManager.ahk`
* **绝对路径**：`C:\Users\raymond\Desktop\Hotkey-R\Z-Modules\WindowTileManager\WtmPinManager.ahk`
* **文件类型**：AutoHotkey 脚本 (`.ahk`)
* **代码行数**：433 行

````autohotkey
#Requires AutoHotkey v2.0
; ==============================================================================
; 文件: Z-Modules\WindowTileManager\WtmPinManager.ahk
; 说明: 槽位卡片式置顶、解绑、尺寸/位置拖拽巡检同步与置顶槽位底层疏散引擎
; ==============================================================================

class WtmPinManager {
    ; --- 获取指定显示器当前所有置顶窗口占用的槽位映射 (slotIdx -> pinnedHwnd) ---
    static GetPinnedSlotMap(mon) {
        WtmState.CleanPinnedWindows()
        pinnedSlotMap := Map()
        for pHwnd, pData in WtmState.pinnedWindows {
            if (pData.mon == mon) {
                pinnedSlotMap[pData.slotIdx] := pHwnd
            }
        }
        return pinnedSlotMap
    }

    ; --- 巡检定时器入口 ---
    static TrackPinnedWindows() {
        global g_IsScriptPaused
        if (g_IsScriptPaused || A_IsSuspended || A_IsPaused)
            return

        if (GetKeyState("LButton", "P") || WtmState.isTaskViewActive || WinActive("ahk_class MultitaskingViewFrame"))
            return

        this.SyncPinnedWindowsState()
    }

    ; --- 全量同步并纠正置顶窗口状态 (ExecuteAutoTile 前会强制即时调用) ---
    static SyncPinnedWindowsState() {
        if (WtmState.pinnedWindows.Count == 0)
            return

        WtmState.CleanPinnedWindows()

        for pHwnd, pData in WtmState.pinnedWindows.Clone() {
            if !WinExist("ahk_id " . pHwnd)
                continue

            if (pData.HasOwnProp("graceTime") && A_TickCount < pData.graceTime)
                continue

            minMax := 0
            try minMax := WinGetMinMax("ahk_id " . pHwnd)
            catch {
                if WtmState.pinnedWindows.Has(pHwnd)
                    WtmState.pinnedWindows.Delete(pHwnd)
                continue
            }

            if (minMax == -1)
                continue

            if (minMax == 1) {
                WtmState.recentlyVacatedSlots[pData.mon] := pData.slotIdx
                this.UnpinWindow(pHwnd, false)
                continue
            }

            try {
                wx := 0, wy := 0, ww := 0, wh := 0
                WinGetPos(&wx, &wy, &ww, &wh, "ahk_id " . pHwnd)
                ; 兼容主屏左侧/上方的负坐标副屏 (仅过滤最小化幽灵坐标 -32000)
                if (wx <= -10000 || wy <= -10000)
                    continue

                ; 1. 改变置顶窗口大小检测：偏差超过 18px 阈值，立刻解除置顶并记录释放槽位
                if (pData.HasOwnProp("w") && pData.HasOwnProp("h")) {
                    if (Abs(ww - pData.w) > 18 || Abs(wh - pData.h) > 18) {
                        WtmState.recentlyVacatedSlots[pData.mon] := pData.slotIdx
                        this.UnpinWindow(pHwnd, false)
                        continue
                    }
                }

                ; 2. 检查位置变动
                curMon := WtmWinUtil.GetWindowMonitor(pHwnd)
                wL := 0, wT := 0, wR := 0, wB := 0
                if !MonitorGetWorkArea(curMon, &wL, &wT, &wR, &wB)
                    continue

                splitCount := WtmState.lastSplitModes.Has(curMon) ? WtmState.lastSplitModes[curMon] : WtmState.DEFAULT_SPLIT_MODE
                slots := WtmGeometry.CalculateSlots(splitCount, wL, wT, wR - wL, wB - wT, (wR - wL) < (wB - wT))
                if (slots.Length == 0)
                    continue

                midX := wx + (ww // 2)
                midY := wy + (wh // 2)
                newSlotIdx := 1
                minDistSq := 0x7FFFFFFFFFFFFFFF
                for idx, s in slots {
                    sMidX := s.x + (s.w // 2)
                    sMidY := s.y + (s.h // 2)
                    d := ((midX - sMidX) ** 2) + ((midY - sMidY) ** 2)
                    if (d < minDistSq) {
                        minDistSq := d
                        newSlotIdx := idx
                    }
                }

                if (newSlotIdx != pData.slotIdx || curMon != pData.mon) {
                    WtmState.recentlyVacatedSlots[pData.mon] := pData.slotIdx

                    pData.mon := curMon
                    pData.slotIdx := newSlotIdx
                    pData.slot := slots[newSlotIdx]
                    pData.time := A_TickCount
                    pData.graceTime := A_TickCount + 800

                    tSlot := slots[newSlotIdx]
                    cardGap := WtmState.PINNED_GAP
                    cardSlot := {
                        x: tSlot.x + cardGap,
                        y: tSlot.y + cardGap,
                        w: Max(1, tSlot.w - (cardGap * 2)),
                        h: Max(1, tSlot.h - (cardGap * 2))
                    }
                    WtmWinUtil.ApplySlotToWindow(pHwnd, cardSlot)

                    actW := 0, actH := 0
                    WinGetPos(,, &actW, &actH, "ahk_id " . pHwnd)
                    pData.w := actW
                    pData.h := actH

                    this.EvacuateSlot(curMon, newSlotIdx, pHwnd)
                }
            }
        }
    }

    static TogglePinHoverWindow() {
        WtmState.CleanPinnedWindows()

        MouseGetPos(,, &rawHwnd)
        if !rawHwnd
            return

        hoverWin := DllCall("User32\GetAncestor", "Ptr", rawHwnd, "UInt", 2, "Ptr")
        if (!hoverWin || !WinExist("ahk_id " . hoverWin))
            hoverWin := rawHwnd

        if !WtmWinUtil.IsValidWindowForEvacuate(hoverWin)
            return

        WtmState.MarkManuallyManaged(hoverWin)

        if (WtmState.pinnedWindows.Has(hoverWin)) {
            this.UnpinWindow(hoverWin, true)
            return
        }

        targetMon := WtmWinUtil.GetWindowMonitor(hoverWin)
        wL := 0, wT := 0, wR := 0, wB := 0
        if !MonitorGetWorkArea(targetMon, &wL, &wT, &wR, &wB)
            return

        workW := wR - wL
        workH := wB - wT
        isVertical := (workW < workH)

        splitCount := WtmState.lastSplitModes.Has(targetMon) ? WtmState.lastSplitModes[targetMon] : 0
        if (splitCount <= 0) {
            visibleWins := []
            splitCount := WtmGeometry.DetectDominantMode(targetMon, hoverWin, &visibleWins)
            WtmState.lastSplitModes[targetMon] := splitCount
        }

        maxQuota := (splitCount >= 2) ? (splitCount - 1) : 0
        if (maxQuota <= 0)
            return

        slots := WtmGeometry.CalculateSlots(splitCount, wL, wT, workW, workH, isVertical)
        if (slots.Length == 0)
            return

        chosenSlotIdx := WtmGeometry.GetWindowSlotIndex(hoverWin, targetMon)
        if (chosenSlotIdx == 0)
            chosenSlotIdx := 1

        pinnedOnMon := []
        for h, data in WtmState.pinnedWindows {
            if (data.mon == targetMon)
                pinnedOnMon.Push({ hwnd: h, data: data })
        }

        if (pinnedOnMon.Length >= maxQuota) {
            oldestHwnd := 0
            oldestTime := 0x7FFFFFFFFFFFFFFF
            for item in pinnedOnMon {
                if (item.data.time < oldestTime) {
                    oldestTime := item.data.time
                    oldestHwnd := item.hwnd
                }
            }
            if (oldestHwnd)
                this.UnpinWindow(oldestHwnd, true)
        } else {
            for item in pinnedOnMon {
                if (item.data.slotIdx == chosenSlotIdx) {
                    this.UnpinWindow(item.hwnd, true)
                    break
                }
            }
        }

        WtmWinUtil.EnsureNormal(hoverWin, 25)

        targetSlot := slots[chosenSlotIdx]
        cardGap := WtmState.PINNED_GAP
        cardSlot := {
            x: targetSlot.x + cardGap,
            y: targetSlot.y + cardGap,
            w: Max(1, targetSlot.w - (cardGap * 2)),
            h: Max(1, targetSlot.h - (cardGap * 2))
        }

        WtmWinUtil.ApplySlotToWindow(hoverWin, cardSlot)
        try WinSetAlwaysOnTop(1, "ahk_id " . hoverWin)
        WtmWinUtil.BringToTop(hoverWin)

        Sleep(35)
        actW := cardSlot.w, actH := cardSlot.h
        try WinGetPos(,, &actW, &actH, "ahk_id " . hoverWin)

        WtmState.pinnedWindows[hoverWin] := {
            mon: targetMon,
            slotIdx: chosenSlotIdx,
            slot: targetSlot,
            time: A_TickCount,
            w: actW,
            h: actH,
            graceTime: A_TickCount + 600
        }

        WtmState.slotLastActiveTime[targetMon . "_" . chosenSlotIdx] := A_TickCount
        this.EvacuateSlot(targetMon, chosenSlotIdx, hoverWin)

        ; 延迟复检一次，防止 Electron/浏览器等异步重绘窗口在首轮疏散后残留在置顶槽位下
        SetTimer(() => WtmPinManager.EvacuateSlot(targetMon, chosenSlotIdx, hoverWin), -120)
    }

    static UnpinWindow(hwnd, restoreSlotSize := true) {
        if !WtmState.pinnedWindows.Has(hwnd)
            return

        data := WtmState.pinnedWindows[hwnd]
        WtmState.pinnedWindows.Delete(hwnd)

        if !WinExist("ahk_id " . hwnd)
            return

        WtmState.CancelEnforceForHwnd(hwnd)
        try WinSetAlwaysOnTop(0, "ahk_id " . hwnd)

        if (restoreSlotSize && data.HasOwnProp("slot")) {
            WtmWinUtil.ApplySlotToWindow(hwnd, data.slot)
        }
    }

    static EvacuateSlot(targetMon, fromSlotIdx, pinnedHwnd) {
        if (!pinnedHwnd || !WinExist("ahk_id " . pinnedHwnd) || !WtmState.pinnedWindows.Has(pinnedHwnd))
            return

        wL := 0, wT := 0, wR := 0, wB := 0
        if !MonitorGetWorkArea(targetMon, &wL, &wT, &wR, &wB)
            return

        workW := wR - wL
        workH := wB - wT
        isVertical := (workW < workH)
        splitCount := WtmState.lastSplitModes.Has(targetMon) ? WtmState.lastSplitModes[targetMon] : WtmState.DEFAULT_SPLIT_MODE
        slots := WtmGeometry.CalculateSlots(splitCount, wL, wT, workW, workH, isVertical)
        if (slots.Length == 0)
            return

        pinnedSlotMap := this.GetPinnedSlotMap(targetMon)

        freeSlotIndices := []
        for sIdx, s in slots {
            if !pinnedSlotMap.Has(sIdx)
                freeSlotIndices.Push(sIdx)
        }

        if (freeSlotIndices.Length == 0)
            return

        candidates := WtmWinUtil.GetCandidateWindows(targetMon)
        if (candidates.Length == 0)
            return

        for h in candidates {
            if (h == pinnedHwnd || WtmState.pinnedWindows.Has(h))
                continue

            ; 最大化窗口绝对不参与槽位避让挤压
            minMax := 0
            try minMax := WinGetMinMax("ahk_id " . h)
            catch
                continue
            if (minMax == 1)
                continue

            try {
                bestSlot := WtmGeometry.GetWindowSlotIndex(h, targetMon)

                if (bestSlot == fromSlotIdx) {
                    targetSlotIdx := freeSlotIndices[1]
                    minDistSq := 0x7FFFFFFFFFFFFFFF
                    oMidX := slots[fromSlotIdx].x + (slots[fromSlotIdx].w // 2)
                    oMidY := slots[fromSlotIdx].y + (slots[fromSlotIdx].h // 2)

                    for candIdx in freeSlotIndices {
                        tMidX := slots[candIdx].x + (slots[candIdx].w // 2)
                        tMidY := slots[candIdx].y + (slots[candIdx].h // 2)
                        d := ((oMidX - tMidX) ** 2) + ((oMidY - tMidY) ** 2)
                        if (d < minDistSq) {
                            minDistSq := d
                            targetSlotIdx := candIdx
                        }
                    }

                    WtmState.MarkManuallyManaged(h)

                    if (minMax == -1) {
                        WtmWinUtil.EnsureNormal(h, 20)
                    }

                    WtmWinUtil.ApplySlotToWindow(h, slots[targetSlotIdx])
                    DllCall("User32\SetWindowPos", "Ptr", h, "Ptr", 1, "Int", 0, "Int", 0, "Int", 0, "Int", 0, "UInt", 0x0013)
                }
            }
        }

        if WinExist("ahk_id " . pinnedHwnd) {
            try WinSetAlwaysOnTop(1, "ahk_id " . pinnedHwnd)
            WtmWinUtil.BringToTop(pinnedHwnd)
        }
    }

    static EvacuateUnderPinnedWindows() {
        WtmState.CleanPinnedWindows()
        curMon := WtmWinUtil.GetCurrentMouseMonitor()

        pinnedSlotMap := this.GetPinnedSlotMap(curMon)
        if (pinnedSlotMap.Count == 0) {
            WtmTileActions.CycleAllSlotsClockwise()
            return
        }

        wL := 0, wT := 0, wR := 0, wB := 0
        if !MonitorGetWorkArea(curMon, &wL, &wT, &wR, &wB)
            return

        workW := wR - wL
        workH := wB - wT
        isVertical := (workW < workH)
        splitCount := WtmState.lastSplitModes.Has(curMon) ? WtmState.lastSplitModes[curMon] : WtmState.DEFAULT_SPLIT_MODE
        slots := WtmGeometry.CalculateSlots(splitCount, wL, wT, workW, workH, isVertical)
        if (slots.Length == 0)
            return

        candidates := WtmWinUtil.GetCandidateWindows(curMon)
        if (candidates.Length == 0)
            return

        freeSlotIndices := []
        for sIdx, s in slots {
            if !pinnedSlotMap.Has(sIdx)
                freeSlotIndices.Push(sIdx)
        }

        if (freeSlotIndices.Length == 0)
            return

        evacuateList := []
        for h in candidates {
            if WtmState.pinnedWindows.Has(h)
                continue

            ; 最大化窗口绝对不参与被动避让
            minMax := 0
            try minMax := WinGetMinMax("ahk_id " . h)
            catch
                continue
            if (minMax == 1)
                continue

            try {
                bestSlot := WtmGeometry.GetWindowSlotIndex(h, curMon)
                if pinnedSlotMap.Has(bestSlot) {
                    evacuateList.Push({ hwnd: h, originSlot: bestSlot })
                }
            }
        }

        if (evacuateList.Length == 0)
            return

        for item in evacuateList {
            h := item.hwnd
            oSlot := item.originSlot

            bestTargetSlotIdx := freeSlotIndices[1]
            minDistSq := 0x7FFFFFFFFFFFFFFF
            oMidX := slots[oSlot].x + (slots[oSlot].w // 2)
            oMidY := slots[oSlot].y + (slots[oSlot].h // 2)

            for candIdx in freeSlotIndices {
                tMidX := slots[candIdx].x + (slots[candIdx].w // 2)
                tMidY := slots[candIdx].y + (slots[candIdx].h // 2)
                d := ((oMidX - tMidX) ** 2) + ((oMidY - tMidY) ** 2)
                if (d < minDistSq) {
                    minDistSq := d
                    bestTargetSlotIdx := candIdx
                }
            }

            try {
                WtmState.MarkManuallyManaged(h)

                if (WinGetMinMax("ahk_id " . h) == -1) {
                    WtmWinUtil.EnsureNormal(h, 20)
                }

                WtmWinUtil.ApplySlotToWindow(h, slots[bestTargetSlotIdx])
                DllCall("User32\SetWindowPos", "Ptr", h, "Ptr", 1, "Int", 0, "Int", 0, "Int", 0, "Int", 0, "UInt", 0x0013)
            }
        }
    }
}
````

---

### 43. `Z-Modules\WindowTileManager\WtmState.ahk`

* **文件名**：`WtmState.ahk`
* **相对路径**：`Z-Modules\WindowTileManager\WtmState.ahk`
* **绝对路径**：`C:\Users\raymond\Desktop\Hotkey-R\Z-Modules\WindowTileManager\WtmState.ahk`
* **文件类型**：AutoHotkey 脚本 (`.ahk`)
* **代码行数**：196 行

````autohotkey
#Requires AutoHotkey v2.0
; ==============================================================================
; 文件: Z-Modules\WindowTileManager\WtmState.ahk
; 说明: 全局常量、共享运行时状态、抑制控制、令牌/定时器管理与句柄安全清理
; ==============================================================================

class WtmState {
    ; --- 核心布局与调优常量 ---
    static DEFAULT_SPLIT_MODE    := 4
    static PINNED_GAP            := 12     ; 置顶卡片窗口内缩间距 (像素)
    static NORMAL_GAP            := 1      ; 普通非置顶窗口之间的物理间距 (像素)
    static SPLIT6_CENTER_GAP     := 30     ; 6槽位分屏下左右两侧窗口之间的水平间隙 (像素)
    static AUTO_TILE_MAX_WAIT_MS := 2600   ; 等待慢启动/延迟去遮罩窗口的最大时长 (ms)
    static AUTO_TILE_RETRY_MS    := 70     ; 非阻塞重试间隔 (ms)
    static ENFORCE_TOLERANCE_PX  := 12     ; 回弹校验容差 (px)
    static ENFORCE_DELAYS_MS     := [160, 420, 850, 1450] ; 多阶段回弹校正时间点 (ms)
    static SLOT_CYCLE_TIMEOUT_MS := 5000   ; 超过5秒未继续点击则重置单槽位轮换快照

    ; --- 显示器布局与置顶窗口状态 ---
    static lastSplitModes       := Map()   ; mon -> splitCount
    static processedHwnds       := Map()   ; hwnd -> tick (短期去重缓存)
    static pinnedWindows        := Map()   ; hwnd -> { mon, slotIdx, slot, time, w, h, graceTime }
    static recentlyVacatedSlots := Map()   ; mon -> slotIdx (刚释放置顶的槽位记忆)

    ; --- 防漏吸附与防居中回退状态 ---
    static knownHwnds      := Map()        ; hwnd -> true (启动快照 + 已处理/永久忽略窗口)
    static pendingAutoTile := Map()        ; hwnd -> { startTick, attempts, timerFn }
    static autoTileSeq     := Map()        ; hwnd -> 递增序列令牌 (防止过期校正覆盖手动操作)
    static enforceTimers   := Map()        ; hwnd -> Array<Func>
    static suppressMap     := Map()        ; hwnd -> expireTick
    static shellHookMsgId  := 0
    static taskbarCreatedId := 0

    ; --- Win+Tab / Task View 快照与激活时序 ---
    static isTaskViewActive             := false
    static taskViewTime                 := 0
    static lastActiveHwndBeforeTaskView := 0
    static lastActiveSlotBeforeTaskView := 0
    static slotTopWinBeforeTaskView     := Map() ; "mon_slotIdx" -> hwnd
    static slotLastActiveTime           := Map() ; "mon_slotIdx" -> tick

    ; --- 单槽位被覆盖窗口轮换状态 ---
    static slotCycleList           := []
    static slotCycleIndex          := 0
    static slotCycleLastTick       := 0
    static slotCycleKey            := ""
    static suppressAutoResizeHwnd  := 0
    static suppressAutoResizeUntil := 0

    ; --- 标记窗口为手动接管：取消待吸附/校正定时器并登记 knownHwnds ---
    static MarkManuallyManaged(hwnd) {
        if (!hwnd)
            return
        this.CancelPendingAutoTile(hwnd)
        this.CancelEnforceForHwnd(hwnd)
        this.knownHwnds[hwnd] := true
    }

    ; --- 供外部模块 (如 PWAManager / 轮换) 统一抑制指定窗口的自动吸附 ---
    static SuppressAutoTile(hwnd, durationMs := 3000) {
        if (!hwnd)
            return
        expire := A_TickCount + durationMs
        this.suppressMap[hwnd] := expire
        this.processedHwnds[hwnd] := A_TickCount
        this.knownHwnds[hwnd] := true
        this.suppressAutoResizeHwnd := hwnd
        this.suppressAutoResizeUntil := expire
        this.CancelPendingAutoTile(hwnd)
        this.CancelEnforceForHwnd(hwnd)
    }

    static IsAutoTileSuppressed(hwnd) {
        now := A_TickCount
        if (this.suppressAutoResizeHwnd == hwnd && now <= this.suppressAutoResizeUntil)
            return true
        if (this.suppressMap.Has(hwnd)) {
            if (now <= this.suppressMap[hwnd])
                return true
            this.suppressMap.Delete(hwnd)
        }
        return false
    }

    static CancelPendingAutoTile(hwnd) {
        if (this.pendingAutoTile.Has(hwnd)) {
            info := this.pendingAutoTile[hwnd]
            if (info.HasOwnProp("timerFn") && info.timerFn != "") {
                try SetTimer(info.timerFn, 0)
            }
            this.pendingAutoTile.Delete(hwnd)
        }
    }

    static CancelEnforceForHwnd(hwnd) {
        this.autoTileSeq[hwnd] := this.autoTileSeq.Has(hwnd) ? (this.autoTileSeq[hwnd] + 1) : 1
        if (this.enforceTimers.Has(hwnd)) {
            for fn in this.enforceTimers[hwnd] {
                try SetTimer(fn, 0)
            }
            this.enforceTimers.Delete(hwnd)
        }
    }

    static NextAutoTileSeq(hwnd) {
        this.CancelEnforceForHwnd(hwnd)
        return this.autoTileSeq[hwnd]
    }

    ; --- 窗口销毁时统一清除关联缓存，防止 HWND 复用造成误判 ---
    static OnWindowDestroyed(hwnd) {
        if (!hwnd)
            return
        this.CancelPendingAutoTile(hwnd)
        this.CancelEnforceForHwnd(hwnd)
        if (this.knownHwnds.Has(hwnd))
            this.knownHwnds.Delete(hwnd)
        if (this.processedHwnds.Has(hwnd))
            this.processedHwnds.Delete(hwnd)
        if (this.suppressMap.Has(hwnd))
            this.suppressMap.Delete(hwnd)
        if (this.pinnedWindows.Has(hwnd))
            this.pinnedWindows.Delete(hwnd)
    }

    ; --- 两阶段安全删除失效句柄 (避免遍历 Map 时直接 Delete) ---
    static PruneMapDeadHwnds(targetMap) {
        dead := []
        for h, _ in targetMap {
            if (!h || !DllCall("User32\IsWindow", "Ptr", h))
                dead.Push(h)
        }
        for h in dead {
            if (targetMap.Has(h))
                targetMap.Delete(h)
        }
    }

    static PruneProcessedHwnds(maxAgeMs := 15000) {
        now := A_TickCount
        expired := []
        for h, t in this.processedHwnds {
            if (!h || !DllCall("User32\IsWindow", "Ptr", h)) {
                expired.Push(h)
            } else {
                ; 同步登记外部直接写入 processedHwnds 的存活窗口，避免过期后被漏网巡检误判为新窗
                this.knownHwnds[h] := true
                if (now - t > maxAgeMs)
                    expired.Push(h)
            }
        }
        for h in expired {
            if (this.processedHwnds.Has(h))
                this.processedHwnds.Delete(h)
        }

        this.PruneMapDeadHwnds(this.knownHwnds)
        this.PruneMapDeadHwnds(this.autoTileSeq)

        expiredSup := []
        for h, expTick in this.suppressMap {
            if (!h || now > expTick || !DllCall("User32\IsWindow", "Ptr", h))
                expiredSup.Push(h)
        }
        for h in expiredSup {
            if (this.suppressMap.Has(h))
                this.suppressMap.Delete(h)
        }
    }

    static CleanPinnedWindows() {
        dead := []
        for h, _ in this.pinnedWindows {
            if !WinExist("ahk_id " . h)
                dead.Push(h)
        }
        for h in dead {
            if this.pinnedWindows.Has(h)
                this.pinnedWindows.Delete(h)
        }
    }

    ; --- 复用同一静态闭包句柄调度或取消单槽位轮换重置定时器 ---
    static SetSlotCycleResetTimer(timeoutMs) {
        static timerFn := () => WtmState.ResetSlotCycle()
        SetTimer(timerFn, timeoutMs)
    }

    static ResetSlotCycle() {
        this.SetSlotCycleResetTimer(0)
        this.slotCycleList     := []
        this.slotCycleIndex    := 0
        this.slotCycleLastTick := 0
        this.slotCycleKey      := ""
    }
}
````

---

### 44. `Z-Modules\WindowTileManager\WtmTileActions.ahk`

* **文件名**：`WtmTileActions.ahk`
* **相对路径**：`Z-Modules\WindowTileManager\WtmTileActions.ahk`
* **绝对路径**：`C:\Users\raymond\Desktop\Hotkey-R\Z-Modules\WindowTileManager\WtmTileActions.ahk`
* **文件类型**：AutoHotkey 脚本 (`.ahk`)
* **代码行数**：969 行

````autohotkey
#Requires AutoHotkey v2.0
; ==============================================================================
; 文件: Z-Modules\WindowTileManager\WtmTileActions.ahk
; 说明: 全屏/分屏平铺、五窗重叠堆叠、定向与环形槽位移动、单槽位轮换与跨屏对调
; ==============================================================================

class WtmTileActions {
    ; ==========================================================================
    ;   【一、 按槽位顺时针(左->右) / 逆时针(右->左)移动目标窗口】
    ; ==========================================================================

    static MoveWindowSlotCounterClockwise() {
        this.MoveWindowBySlotStep(-1)
    }

    static MoveWindowSlotClockwise() {
        this.MoveWindowBySlotStep(1)
    }

    static MoveWindowBySlotStep(step := 1) {
        oldCoord := A_CoordModeMouse
        CoordMode("Mouse", "Screen")
        MouseGetPos(&mX, &mY, &rawHwnd)
        CoordMode("Mouse", oldCoord)

        targetHwnd := 0
        if (rawHwnd) {
            rootHwnd := DllCall("User32\GetAncestor", "Ptr", rawHwnd, "UInt", 2, "Ptr")
            candHwnd := (rootHwnd && WinExist("ahk_id " . rootHwnd)) ? rootHwnd : rawHwnd
            if WtmWinUtil.IsValidWindowForEvacuate(candHwnd)
                targetHwnd := candHwnd
        }

        if (!targetHwnd) {
            actHwnd := WinActive("A")
            if (actHwnd && WtmWinUtil.IsValidWindowForEvacuate(actHwnd))
                targetHwnd := actHwnd
        }

        if (!targetHwnd || !WinExist("ahk_id " . targetHwnd)) {
            SysUtils.ShowTip("ℹ 当前无可用移动窗口", 1200)
            return
        }

        mon := WtmWinUtil.GetWindowMonitor(targetHwnd)
        slots := WtmGeometry.GetActiveMonitorSlots(mon)
        slotCount := slots.Length
        if (slotCount < 2) {
            SysUtils.ShowTip("ℹ 当前屏幕至少需要 2 个分屏槽位", 1200)
            return
        }

        curSlotIdx := WtmGeometry.GetWindowSlotIndex(targetHwnd, mon)
        if (curSlotIdx < 1 || curSlotIdx > slotCount)
            curSlotIdx := 1

        order := WtmGeometry.BuildSlotCycleOrder(slotCount)
        posInOrder := 1
        for idx, sIdx in order {
            if (sIdx == curSlotIdx) {
                posInOrder := idx
                break
            }
        }

        nextPos := posInOrder + (step >= 0 ? 1 : -1)
        if (nextPos > order.Length)
            nextPos := 1
        else if (nextPos < 1)
            nextPos := order.Length

        targetSlotIdx := order[nextPos]
        targetSlot := slots[targetSlotIdx]

        try {
            WtmState.MarkManuallyManaged(targetHwnd)
            WtmWinUtil.EnsureNormal(targetHwnd, 20)

            if (WtmState.pinnedWindows.Has(targetHwnd)) {
                p := WtmState.pinnedWindows[targetHwnd]
                WtmState.recentlyVacatedSlots[p.mon] := p.slotIdx
                p.mon := mon
                p.slotIdx := targetSlotIdx
                p.slot := targetSlot
                p.time := A_TickCount
                p.graceTime := A_TickCount + 800

                cardGap := WtmState.PINNED_GAP
                cardSlot := {
                    x: targetSlot.x + cardGap,
                    y: targetSlot.y + cardGap,
                    w: Max(1, targetSlot.w - (cardGap * 2)),
                    h: Max(1, targetSlot.h - (cardGap * 2))
                }
                WtmWinUtil.ApplySlotToWindow(targetHwnd, cardSlot)
                try WinSetAlwaysOnTop(1, "ahk_id " . targetHwnd)
                WtmWinUtil.BringToTop(targetHwnd)

                actW := 0, actH := 0
                try WinGetPos(,, &actW, &actH, "ahk_id " . targetHwnd)
                p.w := actW
                p.h := actH

                WtmState.slotLastActiveTime[mon . "_" . targetSlotIdx] := A_TickCount
                WtmPinManager.EvacuateSlot(mon, targetSlotIdx, targetHwnd)
            } else {
                WtmWinUtil.ApplySlotToWindow(targetHwnd, targetSlot)
                WtmState.slotLastActiveTime[mon . "_" . targetSlotIdx] := A_TickCount
                WtmWinUtil.BringToTop(targetHwnd)
            }

            arrowIcon := (step >= 0) ? "➡️ 顺时针/右移至槽位 " : "⬅️ 逆时针/左移至槽位 "
            SysUtils.ShowTip(arrowIcon . targetSlotIdx . "/" . slotCount, 1000)
        } catch {
            SysUtils.ShowTip("❌ 移动窗口槽位失败", 1200)
        }
    }

    ; ==========================================================================
    ;   【二、 方向键槽位定向移动 (支持置顶槽位平移释放与底层窗口即刻疏散)】
    ; ==========================================================================

    static MoveActiveWindow(direction) {
        actHwnd := WinActive("A")
        if (!actHwnd || !WinExist("ahk_id " . actHwnd))
            return

        myPID := ProcessExist()
        try {
            if (WinGetPID(actHwnd) == myPID)
                return
        } catch {
            return
        }

        curMon := WtmWinUtil.GetWindowMonitor(actHwnd)
        wL := 0, wT := 0, wR := 0, wB := 0
        if !MonitorGetWorkArea(curMon, &wL, &wT, &wR, &wB)
            return

        workW := wR - wL
        workH := wB - wT
        isVertical := (workW < workH)

        splitCount := WtmState.lastSplitModes.Has(curMon) ? WtmState.lastSplitModes[curMon] : WtmState.DEFAULT_SPLIT_MODE
        if (splitCount == 1)
            return

        slots := WtmGeometry.CalculateSlots(splitCount, wL, wT, workW, workH, isVertical)
        if (slots.Length == 0)
            return

        curSlotIdx := WtmGeometry.GetWindowSlotIndex(actHwnd, curMon)
        targetSlotIdx := curSlotIdx

        if (curSlotIdx == 0) {
            if (direction == "Left")
                targetSlotIdx := 1
            else if (direction == "Right")
                targetSlotIdx := 2
            else if (direction == "Up")
                targetSlotIdx := 1
            else if (direction == "Down")
                targetSlotIdx := (splitCount == 6) ? (isVertical ? 3 : 4) : (splitCount == 5) ? 5 : (splitCount == 4) ? 3 : 2
        } else {
            switch splitCount {
                case 2:
                    if (!isVertical) {
                        if (direction == "Left")
                            targetSlotIdx := 1
                        else if (direction == "Right")
                            targetSlotIdx := 2
                    } else {
                        if (direction == "Up")
                            targetSlotIdx := 1
                        else if (direction == "Down")
                            targetSlotIdx := 2
                    }

                case 3:
                    if (!isVertical) {
                        if (direction == "Left")
                            targetSlotIdx := Max(1, curSlotIdx - 1)
                        else if (direction == "Right")
                            targetSlotIdx := Min(3, curSlotIdx + 1)
                    } else {
                        if (direction == "Up")
                            targetSlotIdx := Max(1, curSlotIdx - 1)
                        else if (direction == "Down")
                            targetSlotIdx := Min(3, curSlotIdx + 1)
                    }

                case 4:
                    row := (curSlotIdx > 2) ? 1 : 0
                    col := Mod(curSlotIdx - 1, 2)
                    if (direction == "Left")
                        col := Max(0, col - 1)
                    else if (direction == "Right")
                        col := Min(1, col + 1)
                    else if (direction == "Up")
                        row := Max(0, row - 1)
                    else if (direction == "Down")
                        row := Min(1, row + 1)
                    targetSlotIdx := (row * 2) + col + 1

                case 5:
                    if (direction == "Left")
                        targetSlotIdx := Max(1, curSlotIdx - 1)
                    else if (direction == "Right")
                        targetSlotIdx := Min(5, curSlotIdx + 1)

                case 6:
                    if (!isVertical) {
                        row := (curSlotIdx > 3) ? 1 : 0
                        col := Mod(curSlotIdx - 1, 3)
                        if (direction == "Left")
                            col := Max(0, col - 1)
                        else if (direction == "Right")
                            col := Min(2, col + 1)
                        else if (direction == "Up")
                            row := Max(0, row - 1)
                        else if (direction == "Down")
                            row := Min(1, row + 1)
                        targetSlotIdx := (row * 3) + col + 1
                    } else {
                        row := (curSlotIdx - 1) // 2
                        col := Mod(curSlotIdx - 1, 2)
                        if (direction == "Left")
                            col := Max(0, col - 1)
                        else if (direction == "Right")
                            col := Min(1, col + 1)
                        else if (direction == "Up")
                            row := Max(0, row - 1)
                        else if (direction == "Down")
                            row := Min(2, row + 1)
                        targetSlotIdx := (row * 2) + col + 1
                    }
            }
        }

        minMax := 0
        try minMax := WinGetMinMax("ahk_id " . actHwnd)
        catch
            return

        if (targetSlotIdx == curSlotIdx && minMax == 0)
            return

        WtmState.MarkManuallyManaged(actHwnd)
        WtmWinUtil.EnsureNormal(actHwnd, 25)

        targetSlot := slots[targetSlotIdx]

        if (WtmState.pinnedWindows.Has(actHwnd)) {
            WtmState.recentlyVacatedSlots[curMon] := WtmState.pinnedWindows[actHwnd].slotIdx

            WtmState.pinnedWindows[actHwnd].mon := curMon
            WtmState.pinnedWindows[actHwnd].slotIdx := targetSlotIdx
            WtmState.pinnedWindows[actHwnd].slot := targetSlot
            WtmState.pinnedWindows[actHwnd].time := A_TickCount
            WtmState.pinnedWindows[actHwnd].graceTime := A_TickCount + 800

            cardGap := WtmState.PINNED_GAP
            cardSlot := {
                x: targetSlot.x + cardGap,
                y: targetSlot.y + cardGap,
                w: Max(1, targetSlot.w - (cardGap * 2)),
                h: Max(1, targetSlot.h - (cardGap * 2))
            }

            WtmWinUtil.ApplySlotToWindow(actHwnd, cardSlot)
            try WinSetAlwaysOnTop(1, "ahk_id " . actHwnd)
            WtmWinUtil.BringToTop(actHwnd)

            actW := 0, actH := 0
            try WinGetPos(,, &actW, &actH, "ahk_id " . actHwnd)
            WtmState.pinnedWindows[actHwnd].w := actW
            WtmState.pinnedWindows[actHwnd].h := actH

            WtmState.slotLastActiveTime[curMon . "_" . targetSlotIdx] := A_TickCount
            WtmPinManager.EvacuateSlot(curMon, targetSlotIdx, actHwnd)
            return
        }

        WtmWinUtil.ApplySlotToWindow(actHwnd, targetSlot)
        WtmWinUtil.BringToTop(actHwnd)
        WtmState.slotLastActiveTime[curMon . "_" . targetSlotIdx] := A_TickCount
    }

    ; ==========================================================================
    ;   【三、 全屏 / 分屏平铺 / 5 窗重叠堆叠】
    ; ==========================================================================

    static MaximizeAll() {
        WtmState.ResetSlotCycle()
        curMon := WtmWinUtil.GetCurrentMouseMonitor()

        for pHwnd, pData in WtmState.pinnedWindows.Clone() {
            if (pData.mon == curMon) {
                WtmPinManager.UnpinWindow(pHwnd, false)
            }
        }

        candidates := WtmWinUtil.GetCandidateWindows(curMon)
        if (candidates.Length == 0)
            return

        WtmState.lastSplitModes[curMon] := 1
        winCount := candidates.Length

        Loop winCount {
            idx := winCount - A_Index + 1
            hwnd := candidates[idx]
            WtmState.MarkManuallyManaged(hwnd)
            try {
                if (WinGetMinMax("ahk_id " . hwnd) == -1) {
                    try WinRestore("ahk_id " . hwnd)
                }
                WtmWinUtil.EnsureMaximized(hwnd, 0)
            }
        }

        if (candidates.Length > 0) {
            WtmWinUtil.BringToTop(candidates[1])
        }
    }

    static Tile(splitCount) {
        if (splitCount == 1) {
            this.MaximizeAll()
            return
        }

        WtmState.ResetSlotCycle()
        curMon := WtmWinUtil.GetCurrentMouseMonitor()

        for pHwnd, pData in WtmState.pinnedWindows.Clone() {
            if (pData.mon == curMon) {
                WtmPinManager.UnpinWindow(pHwnd, false)
            }
        }

        wL := 0, wT := 0, wR := 0, wB := 0
        if !MonitorGetWorkArea(curMon, &wL, &wT, &wR, &wB)
            return

        WtmState.lastSplitModes[curMon] := splitCount

        workW := wR - wL
        workH := wB - wT
        isVertical := (workW < workH)

        slots := WtmGeometry.CalculateSlots(splitCount, wL, wT, workW, workH, isVertical)
        if (slots.Length == 0)
            return

        candidates := WtmWinUtil.GetCandidateWindows(curMon)
        if (candidates.Length == 0)
            return

        for hwnd in candidates {
            WtmState.MarkManuallyManaged(hwnd)
            WtmWinUtil.EnsureNormal(hwnd, 0)
        }
        Sleep(40)

        winCount := candidates.Length
        slotCount := slots.Length
        baseTick := A_TickCount

        Loop winCount {
            idx := winCount - A_Index + 1
            hwnd := candidates[idx]

            slotIdx := Mod(idx - 1, slotCount) + 1
            WtmWinUtil.ApplySlotToWindow(hwnd, slots[slotIdx])
            DllCall("User32\BringWindowToTop", "Ptr", hwnd)
            if (idx <= slotCount) {
                WtmState.slotLastActiveTime[curMon . "_" . slotIdx] := baseTick - ((idx - 1) * 10)
            }
        }

        if (splitCount == 6) {
            ; 6槽位中，居中槽位 (横屏为 2/5，竖屏为 3/4) 置于两侧槽位之上
            midSlotA := isVertical ? 3 : 2
            midSlotB := isVertical ? 4 : 5
            if (winCount >= midSlotB)
                DllCall("User32\BringWindowToTop", "Ptr", candidates[midSlotB])
            if (winCount >= midSlotA)
                WtmWinUtil.BringToTop(candidates[midSlotA])
            else if (winCount > 0)
                WtmWinUtil.BringToTop(candidates[1])
        } else if (candidates.Length > 0) {
            WtmWinUtil.BringToTop(candidates[1])
        }
    }

    static StackFive() {
        WtmState.ResetSlotCycle()
        curMon := WtmWinUtil.GetCurrentMouseMonitor()

        for pHwnd, pData in WtmState.pinnedWindows.Clone() {
            if (pData.mon == curMon)
                WtmPinManager.UnpinWindow(pHwnd, false)
        }

        wL := 0, wT := 0, wR := 0, wB := 0
        if !MonitorGetWorkArea(curMon, &wL, &wT, &wR, &wB)
            return

        WtmState.lastSplitModes[curMon] := 5

        candidates := WtmWinUtil.GetCandidateWindows(curMon)
        if (candidates.Length == 0)
            return

        gap := IsSet(CFG_Stack5SideGap) ? CFG_Stack5SideGap : 15
        workW := wR - wL
        workH := wB - wT
        slotW := workW / 3
        winW := Round(slotW - 2 * gap)
        step := (workW - winW) / 4

        for hwnd in candidates {
            WtmState.MarkManuallyManaged(hwnd)
            WtmWinUtil.EnsureNormal(hwnd, 0)
        }
        Sleep(40)

        winCount := candidates.Length
        placed := []
        baseTick := A_TickCount
        Loop winCount {
            hwnd := candidates[A_Index]
            pos := 4 - Mod(A_Index - 1, 5)
            slotObj := { x: wL + Round(step * pos), y: wT, w: winW, h: workH }
            WtmWinUtil.ApplySlotToWindow(hwnd, slotObj)
            placed.Push({ hwnd: hwnd, pos: pos })
            if (A_Index <= 5) {
                WtmState.slotLastActiveTime[curMon . "_" . (pos + 1)] := baseTick - ((A_Index - 1) * 10)
            }
        }

        Loop 5 {
            p := A_Index - 1
            i := placed.Length
            while (i >= 1) {
                if (placed[i].pos == p)
                    DllCall("User32\BringWindowToTop", "Ptr", placed[i].hwnd)
                i--
            }
        }
        WtmWinUtil.BringToTop(candidates[1])
    }

    ; ==========================================================================
    ;   【四、 全槽位顺时针轮转与单槽位被覆盖窗口轮换】
    ; ==========================================================================

    static CycleAllSlotsClockwise() {
        WtmState.ResetSlotCycle()
        curMon := WtmWinUtil.GetCurrentMouseMonitor()
        wL := 0, wT := 0, wR := 0, wB := 0
        if !MonitorGetWorkArea(curMon, &wL, &wT, &wR, &wB)
            return

        workW := wR - wL
        workH := wB - wT
        isVertical := (workW < workH)

        splitCount := WtmState.lastSplitModes.Has(curMon) ? WtmState.lastSplitModes[curMon] : 0
        if (splitCount <= 1) {
            visibleWins := []
            splitCount := WtmGeometry.DetectDominantMode(curMon, 0, &visibleWins)
            if (splitCount <= 1)
                splitCount := WtmState.DEFAULT_SPLIT_MODE
            WtmState.lastSplitModes[curMon] := splitCount
        }

        slots := WtmGeometry.CalculateSlots(splitCount, wL, wT, workW, workH, isVertical)
        if (slots.Length == 0)
            return

        pinnedSlotMap := WtmPinManager.GetPinnedSlotMap(curMon)
        candidates := WtmWinUtil.GetCandidateWindows(curMon)
        if (candidates.Length == 0)
            return

        slotTopWin := Map()
        for hwnd in candidates {
            if (WtmState.pinnedWindows.Has(hwnd))
                continue
            minMax := 0
            try minMax := WinGetMinMax("ahk_id " . hwnd)
            catch
                continue
            if (minMax != 0)
                continue

            try {
                bestSlot := WtmGeometry.GetWindowSlotIndex(hwnd, curMon)
                if (bestSlot > 0 && !pinnedSlotMap.Has(bestSlot) && !slotTopWin.Has(bestSlot)) {
                    slotTopWin[bestSlot] := hwnd
                }
            }
        }

        if (slotTopWin.Count == 0)
            return

        clockwiseOrder := (splitCount == 6) ? (isVertical ? [1, 2, 4, 6, 5, 3] : [1, 2, 3, 6, 5, 4])
                        : (splitCount == 5) ? [1, 2, 3, 4, 5]
                        : (splitCount == 4) ? [1, 2, 4, 3]
                        : (splitCount == 3) ? [1, 2, 3]
                        : [1, 2]
        freeRing := []
        for sIdx in clockwiseOrder {
            if (!pinnedSlotMap.Has(sIdx) && sIdx <= slots.Length)
                freeRing.Push(sIdx)
        }

        if (freeRing.Length <= 1)
            return

        moveTasks := []
        for idx, curSlotIdx in freeRing {
            if !slotTopWin.Has(curSlotIdx)
                continue
            nextRingIdx := (idx >= freeRing.Length) ? 1 : (idx + 1)
            targetSlotIdx := freeRing[nextRingIdx]
            moveTasks.Push({
                hwnd: slotTopWin[curSlotIdx],
                targetSlot: slots[targetSlotIdx],
                slotIdx: targetSlotIdx
            })
        }

        for task in moveTasks {
            h := task.hwnd
            WtmState.MarkManuallyManaged(h)
            try {
                if (WinGetMinMax("ahk_id " . h) == -1) {
                    WtmWinUtil.EnsureNormal(h, 15)
                }
                WtmWinUtil.ApplySlotToWindow(h, task.targetSlot)
                WtmState.slotLastActiveTime[curMon . "_" . task.slotIdx] := A_TickCount
            }
        }

        actHwnd := WinActive("A")
        if (actHwnd && WinExist("ahk_id " . actHwnd)) {
            WtmWinUtil.BringToTop(actHwnd)
        }
    }

    static CycleSlotUnderMouse(preserveSize := false) {
        WtmState.CleanPinnedWindows()

        oldCoord := A_CoordModeMouse
        CoordMode("Mouse", "Screen")
        MouseGetPos(&mX, &mY, &rawHwnd)
        CoordMode("Mouse", oldCoord)

        curMon := WtmWinUtil.GetCurrentMouseMonitor()
        wL := 0, wT := 0, wR := 0, wB := 0
        if !MonitorGetWorkArea(curMon, &wL, &wT, &wR, &wB)
            return

        workW := wR - wL
        workH := wB - wT
        isVertical := (workW < workH)

        hoverWin := 0
        if (rawHwnd) {
            hoverWin := DllCall("User32\GetAncestor", "Ptr", rawHwnd, "UInt", 2, "Ptr")
            if (!hoverWin || !WinExist("ahk_id " . hoverWin))
                hoverWin := rawHwnd
        }

        isValidHover := (hoverWin && WinExist("ahk_id " . hoverWin) && WtmWinUtil.IsValidWindowForEvacuate(hoverWin))
        hoverMinMax := 0
        if (isValidHover) {
            try hoverMinMax := WinGetMinMax("ahk_id " . hoverWin)
        }
        isHoverCovering := isValidHover && WtmWinUtil.IsWindowCoveringScreen(hoverWin, workW, workH)

        splitCount := WtmGeometry.DetectLayoutForCycle(curMon, (isValidHover && !isHoverCovering) ? hoverWin : 0, isHoverCovering ? 0 : hoverMinMax)
        if (preserveSize && splitCount <= 1) {
            prevMode := WtmState.lastSplitModes.Has(curMon) ? WtmState.lastSplitModes[curMon] : 0
            splitCount := (prevMode > 1) ? prevMode : WtmState.DEFAULT_SPLIT_MODE
        }
        if (!preserveSize || !isHoverCovering) {
            WtmState.lastSplitModes[curMon] := splitCount
        }

        isMaximizedMode := (!preserveSize) && (splitCount == 1 || hoverMinMax == 1)
        slots := []
        targetSlotIdx := 0
        cycleKey := ""
        isGlobalFallback := false
        candidates := WtmWinUtil.GetCandidateWindows(curMon)
        pinnedSlotMap := WtmPinManager.GetPinnedSlotMap(curMon)
        slotWins := []

        if (isMaximizedMode) {
            cycleKey := curMon . "_max"
            minimizedWins := []
            normalWins := []
            for h in candidates {
                if (WtmState.pinnedWindows.Has(h))
                    continue
                mState := 0
                try mState := WinGetMinMax("ahk_id " . h)
                if (mState == -1)
                    minimizedWins.Push(h)
                else
                    normalWins.Push(h)
            }
            if (!isValidHover && minimizedWins.Length > 0) {
                for h in minimizedWins
                    slotWins.Push(h)
                for h in normalWins
                    slotWins.Push(h)
            } else {
                for h in candidates {
                    if (!WtmState.pinnedWindows.Has(h))
                        slotWins.Push(h)
                }
            }
        } else {
            slots := WtmGeometry.CalculateSlots(splitCount, wL, wT, workW, workH, isVertical)
            if (slots.Length == 0)
                return

            if (isValidHover && hoverMinMax == 0 && !isHoverCovering && !WtmState.pinnedWindows.Has(hoverWin)) {
                targetSlotIdx := WtmGeometry.GetWindowSlotIndex(hoverWin, curMon, splitCount)
            }
            if (targetSlotIdx == 0) {
                targetSlotIdx := WtmGeometry.GetSlotAtPoint(mX, mY, slots)
            }
            if (targetSlotIdx == 0)
                return

            if (!pinnedSlotMap.Has(targetSlotIdx)) {
                for h in candidates {
                    if (WtmState.pinnedWindows.Has(h))
                        continue
                    if (WtmWinUtil.IsWindowCoveringScreen(h, workW, workH))
                        continue
                    if (WtmGeometry.GetWindowSlotIndex(h, curMon, splitCount) == targetSlotIdx)
                        slotWins.Push(h)
                }
            }

            if (slotWins.Length > 0) {
                cycleKey := curMon . "_" . targetSlotIdx
            } else {
                isGlobalFallback := true
                cycleKey := curMon . "_global"
                minimizedWins := []
                normalWins := []
                for h in candidates {
                    if (WtmState.pinnedWindows.Has(h))
                        continue
                    mState := 0
                    try mState := WinGetMinMax("ahk_id " . h)
                    if (mState == -1)
                        minimizedWins.Push(h)
                    else
                        normalWins.Push(h)
                }
                for h in minimizedWins
                    slotWins.Push(h)
                for h in normalWins
                    slotWins.Push(h)
            }
        }

        now := A_TickCount
        isContinuing := (WtmState.slotCycleKey == cycleKey)
                     && (WtmState.slotCycleLastTick > 0)
                     && ((now - WtmState.slotCycleLastTick) <= WtmState.SLOT_CYCLE_TIMEOUT_MS)
                     && (WtmState.slotCycleList.Length > 1)

        if (isContinuing) {
            validList := []
            for h in WtmState.slotCycleList {
                if (WinExist("ahk_id " . h) && !WtmState.pinnedWindows.Has(h))
                    validList.Push(h)
            }
            WtmState.slotCycleList := validList

            if (WtmState.slotCycleList.Length <= 1) {
                WtmState.ResetSlotCycle()
                SysUtils.ShowTip(isGlobalFallback ? "ℹ️ 当前屏幕无被覆盖或最小化窗口" : "ℹ️ 当前槽位无被覆盖窗口", 1000)
                return
            }

            WtmState.slotCycleIndex++
            if (WtmState.slotCycleIndex > WtmState.slotCycleList.Length)
                WtmState.slotCycleIndex := 1
        } else {
            if (slotWins.Length == 0) {
                WtmState.ResetSlotCycle()
                SysUtils.ShowTip(isGlobalFallback ? "ℹ️ 当前屏幕无被覆盖或最小化窗口" : "ℹ️ 当前槽位无被覆盖窗口", 1000)
                return
            }

            isTopMinimized := false
            try isTopMinimized := (WinGetMinMax("ahk_id " . slotWins[1]) == -1)
            isTopCoveredByOther := (!isGlobalFallback && isValidHover && slotWins[1] != hoverWin)
            startAtFirst := (isTopMinimized || isTopCoveredByOther)

            if (!startAtFirst && slotWins.Length <= 1) {
                WtmState.ResetSlotCycle()
                SysUtils.ShowTip(isGlobalFallback ? "ℹ️ 当前屏幕无被覆盖或最小化窗口" : "ℹ️ 当前槽位无被覆盖窗口", 1000)
                return
            }

            WtmState.slotCycleList  := slotWins
            WtmState.slotCycleKey   := cycleKey
            WtmState.slotCycleIndex := startAtFirst ? 1 : 2
        }

        targetHwnd := WtmState.slotCycleList[WtmState.slotCycleIndex]
        if (!targetHwnd || !WinExist("ahk_id " . targetHwnd)) {
            WtmState.ResetSlotCycle()
            return
        }

        WtmState.MarkManuallyManaged(targetHwnd)

        minMax := 0
        try minMax := WinGetMinMax("ahk_id " . targetHwnd)

        if (preserveSize) {
            if (minMax == -1) {
                try WinRestore("ahk_id " . targetHwnd)
                Sleep(30)
            }
            WtmState.SuppressAutoTile(targetHwnd, 350)
            WtmWinUtil.BringToTop(targetHwnd)
            if (!isGlobalFallback && targetSlotIdx > 0) {
                WtmState.slotLastActiveTime[curMon . "_" . targetSlotIdx] := A_TickCount
            }
        } else if (isMaximizedMode) {
            if (minMax == -1) {
                try WinRestore("ahk_id " . targetHwnd)
                Sleep(30)
            }
            WtmWinUtil.EnsureMaximized(targetHwnd, 20)
            WtmWinUtil.BringToTop(targetHwnd)
        } else {
            WtmWinUtil.EnsureNormal(targetHwnd, 25)

            alignSlotIdx := targetSlotIdx
            if (isGlobalFallback) {
                winSlot := WtmGeometry.GetWindowSlotIndex(targetHwnd, curMon, splitCount)
                if (winSlot > 0 && winSlot <= slots.Length && !pinnedSlotMap.Has(winSlot)) {
                    alignSlotIdx := winSlot
                } else {
                    bestFree := WtmGeometry.PickBestNonPinnedSlot(curMon, slots, 0, targetHwnd)
                    if (bestFree > 0)
                        alignSlotIdx := bestFree
                }
            }

            if (pinnedSlotMap.Has(alignSlotIdx)) {
                bestFree := WtmGeometry.PickBestNonPinnedSlot(curMon, slots, alignSlotIdx, targetHwnd)
                if (bestFree > 0)
                    alignSlotIdx := bestFree
            }

            WtmWinUtil.ApplySlotToWindow(targetHwnd, slots[alignSlotIdx])
            WtmWinUtil.BringToTop(targetHwnd)
            WtmState.slotLastActiveTime[curMon . "_" . alignSlotIdx] := A_TickCount
        }

        WtmState.slotCycleLastTick := A_TickCount
        WtmState.SetSlotCycleResetTimer(-WtmState.SLOT_CYCLE_TIMEOUT_MS)

        winTitle := ""
        try winTitle := WinGetTitle("ahk_id " . targetHwnd)
        if (winTitle == "")
            winTitle := "未命名窗口"
        SysUtils.ShowTip("🪟 [" . WtmState.slotCycleIndex . "/" . WtmState.slotCycleList.Length . "] " . winTitle, 1400)
    }

    ; ==========================================================================
    ;   【五、 双屏窗口对调与全局最小化 / 恢复】
    ; ==========================================================================

    static SwapMonitors() {
        WtmState.ResetSlotCycle()
        monCount := MonitorGetCount()
        if (monCount < 2)
            return

        curMon := WtmWinUtil.GetCurrentMouseMonitor()
        monA := curMon
        monB := (curMon == 1) ? 2 : 1

        aL := 0, aT := 0, aR := 0, aB := 0
        bL := 0, bT := 0, bR := 0, bB := 0
        if !MonitorGetWorkArea(monA, &aL, &aT, &aR, &aB) || !MonitorGetWorkArea(monB, &bL, &bT, &bR, &bB)
            return

        aW := aR - aL, aH := aB - aT
        bW := bR - bL, bH := bB - bT

        winsA := WtmWinUtil.GetCandidateWindows(monA)
        winsB := WtmWinUtil.GetCandidateWindows(monB)

        if (winsA.Length == 0 && winsB.Length == 0)
            return

        activeHwnd := WinActive("A")

        Loop winsA.Length {
            hwnd := winsA[winsA.Length - A_Index + 1]
            this.TransferWindow(hwnd, aL, aT, aW, aH, bL, bT, bW, bH, bR, bB)
        }

        Loop winsB.Length {
            hwnd := winsB[winsB.Length - A_Index + 1]
            this.TransferWindow(hwnd, bL, bT, bW, bH, aL, aT, aW, aH, aR, aB)
        }

        if (activeHwnd && WinExist("ahk_id " . activeHwnd)) {
            WtmWinUtil.BringToTop(activeHwnd)
        }
    }

    static TransferWindow(hwnd, srcL, srcT, srcW, srcH, dstL, dstT, dstW, dstH, dstR, dstB) {
        if !WinExist("ahk_id " . hwnd)
            return

        WtmState.MarkManuallyManaged(hwnd)

        minMax := 0
        try minMax := WinGetMinMax("ahk_id " . hwnd)
        catch
            return

        if (minMax == 1) {
            WtmWinUtil.EnsureNormal(hwnd, 25)
            ; 贴合目标屏幕完整工作区后再最大化，避免停留在居中 1/2x1/2 区域
            WtmWinUtil.ApplySlotToWindow(hwnd, { x: dstL, y: dstT, w: dstW, h: dstH })
            WtmWinUtil.EnsureMaximized(hwnd, 25)
            return
        }

        if (minMax == -1) {
            wp := Buffer(44, 0)
            NumPut("UInt", 44, wp, 0)
            if DllCall("User32\GetWindowPlacement", "Ptr", hwnd, "Ptr", wp) {
                rcL := NumGet(wp, 28, "Int")
                rcT := NumGet(wp, 32, "Int")
                rcR := NumGet(wp, 36, "Int")
                rcB := NumGet(wp, 40, "Int")
                ww := rcR - rcL
                wh := rcB - rcT

                relX := (rcL - srcL) / srcW
                relY := (rcT - srcT) / srcH
                relW := ww / srcW
                relH := wh / srcH

                newW := Max(200, Min(dstW, Round(relW * dstW)))
                newH := Max(150, Min(dstH, Round(relH * dstH)))
                newX := Max(dstL, Min(dstL + Round(relX * dstW), dstR - newW))
                newY := Max(dstT, Min(dstT + Round(relY * dstH), dstB - newH))

                NumPut("Int", newX, wp, 28)
                NumPut("Int", newY, wp, 32)
                NumPut("Int", newX + newW, wp, 36)
                NumPut("Int", newY + newH, wp, 40)
                DllCall("User32\SetWindowPlacement", "Ptr", hwnd, "Ptr", wp)
            }
            return
        }

        try {
            wx := 0, wy := 0, ww := 0, wh := 0
            WinGetPos(&wx, &wy, &ww, &wh, "ahk_id " . hwnd)
            relX := (wx - srcL) / srcW
            relY := (wy - srcT) / srcH
            relW := ww / srcW
            relH := wh / srcH

            newW := Max(200, Min(dstW, Round(relW * dstW)))
            newH := Max(150, Min(dstH, Round(relH * dstH)))
            newX := Max(dstL, Min(dstL + Round(relX * dstW), dstR - newW))
            newY := Max(dstT, Min(dstT + Round(relY * dstH), dstB - newH))

            WinMove(newX, newY, newW, newH, "ahk_id " . hwnd)
        }
    }

    static ToggleWindowsZoom() {
        WtmState.ResetSlotCycle()
        curMon := WtmWinUtil.GetCurrentMouseMonitor()
        candidates := WtmWinUtil.GetCandidateWindows(curMon)
        if (candidates.Length == 0)
            return

        hasVisible := false
        for hwnd in candidates {
            minMax := 0
            try minMax := WinGetMinMax("ahk_id " . hwnd)
            catch
                continue
            if (minMax != -1) {
                hasVisible := true
                break
            }
        }

        if (hasVisible)
            this.MinimizeAll()
        else
            this.RestoreAll()
    }

    static MinimizeAll() {
        curMon := WtmWinUtil.GetCurrentMouseMonitor()
        candidates := WtmWinUtil.GetCandidateWindows(curMon)
        if (candidates.Length == 0)
            return

        Loop candidates.Length {
            hwnd := candidates[A_Index]
            WtmState.CancelPendingAutoTile(hwnd)
            WtmState.CancelEnforceForHwnd(hwnd)
            try {
                if (WinGetMinMax("ahk_id " . hwnd) != -1) {
                    WinMinimize("ahk_id " . hwnd)
                }
            }
        }
    }

    static RestoreAll() {
        curMon := WtmWinUtil.GetCurrentMouseMonitor()
        candidates := WtmWinUtil.GetCandidateWindows(curMon)
        if (candidates.Length == 0)
            return

        winCount := candidates.Length
        Loop winCount {
            idx := winCount - A_Index + 1
            hwnd := candidates[idx]
            try {
                if (WinGetMinMax("ahk_id " . hwnd) == -1) {
                    WinRestore("ahk_id " . hwnd)
                }
            }
        }

        for hwnd in candidates {
            try {
                if WinExist("ahk_id " . hwnd) && (WinGetMinMax("ahk_id " . hwnd) != -1) {
                    WtmWinUtil.BringToTop(hwnd)
                    break
                }
            }
        }
    }
}
````

---

### 45. `Z-Modules\WindowTileManager\WtmWinUtil.ahk`

* **文件名**：`WtmWinUtil.ahk`
* **相对路径**：`Z-Modules\WindowTileManager\WtmWinUtil.ahk`
* **绝对路径**：`C:\Users\raymond\Desktop\Hotkey-R\Z-Modules\WindowTileManager\WtmWinUtil.ahk`
* **文件类型**：AutoHotkey 脚本 (`.ahk`)
* **代码行数**：498 行

````autohotkey
#Requires AutoHotkey v2.0
; ==============================================================================
; 文件: Z-Modules\WindowTileManager\WtmWinUtil.ahk
; 说明: Win32 窗口校验、显示器归属判定、DWM 边框补偿、状态切换兜底与安全置顶
; ==============================================================================

class WtmWinUtil {
    static SYSTEM_CLASSES := Map(
        "Progman", true,
        "WorkerW", true,
        "Shell_TrayWnd", true,
        "Shell_SecondaryTrayWnd", true,
        "Windows.UI.Core.CoreWindow", true,
        "XamlExplorerHostIslandWindow", true,
        "TPd6k3yfK9GC8Xa2gUWQYDbrJDfVrQmjhWd", true,
        "MultitaskingViewFrame", true,
        "ForegroundStaging", true,
        "Shell_InputSwitchTopLevelWindow", true,
        "NotifyIconOverflowWindow", true,
        "TaskListThumbnailWnd", true
    )

    static IGNORE_PROCS := Map(
        "snipaste.exe", true,
        "pixpin.exe", true,
        "snippingtool.exe", true,
        "snippingtoolapp.exe", true,
        "powertoys.exe", true
    )

    static IsValidWindowForEvacuate(hwnd) {
        if !hwnd || !WinExist("ahk_id " . hwnd)
            return false

        myPID := ProcessExist()
        try {
            if (WinGetPID("ahk_id " . hwnd) == myPID)
                return false
        } catch {
            return false
        }

        cls := ""
        try cls := WinGetClass("ahk_id " . hwnd)
        catch
            return false
        if (this.SYSTEM_CLASSES.Has(cls) || InStr(cls, "Popup"))
            return false

        title := ""
        try title := WinGetTitle("ahk_id " . hwnd)
        catch
            return false
        return (title != "")
    }

    static IsPermanentlyIgnoredWindow(hwnd) {
        if (!hwnd || !DllCall("User32\IsWindow", "Ptr", hwnd))
            return true

        myPID := ProcessExist()
        try {
            if (WinGetPID("ahk_id " . hwnd) == myPID)
                return true
        } catch {
            return true
        }

        cls := ""
        try cls := WinGetClass("ahk_id " . hwnd)
        if (cls != "" && (this.SYSTEM_CLASSES.Has(cls) || cls == "#32770" || InStr(cls, "Popup")))
            return true

        procName := ""
        try procName := StrLower(WinGetProcessName("ahk_id " . hwnd))
        return (procName != "" && this.IGNORE_PROCS.Has(procName))
    }

    static IsValidNewWindow(hwnd) {
        if !hwnd || !WinExist("ahk_id " . hwnd)
            return false

        myPID := ProcessExist()
        try {
            if (WinGetPID("ahk_id " . hwnd) == myPID)
                return false
        } catch {
            return false
        }

        if !DllCall("User32\IsWindowVisible", "Ptr", hwnd)
            return false

        cloaked := 0
        DllCall("dwmapi\DwmGetWindowAttribute", "Ptr", hwnd, "UInt", 14, "UInt*", &cloaked, "UInt", 4)
        if (cloaked != 0)
            return false

        title := ""
        try title := WinGetTitle("ahk_id " . hwnd)
        catch
            return false
        if (title == "")
            return false

        exStyle := 0
        try exStyle := WinGetExStyle("ahk_id " . hwnd)
        catch
            return false
        if ((exStyle & 0x00000080) && !(exStyle & 0x00040000))
            return false

        owner := DllCall("User32\GetWindow", "Ptr", hwnd, "UInt", 4, "Ptr")
        if (owner != 0 && DllCall("User32\IsWindowVisible", "Ptr", owner))
            return false

        style := 0
        try style := WinGetStyle("ahk_id " . hwnd)
        catch
            return false
        if !(style & 0x00010000) || !(style & 0x00040000)
            return false

        cls := ""
        try cls := WinGetClass("ahk_id " . hwnd)
        catch
            return false
        if (this.SYSTEM_CLASSES.Has(cls) || cls == "#32770" || InStr(cls, "Popup"))
            return false

        procName := ""
        try procName := StrLower(WinGetProcessName("ahk_id " . hwnd))
        catch
            return false
        if (this.IGNORE_PROCS.Has(procName))
            return false

        return true
    }

    static GetCurrentMouseMonitor() {
        oldCoord := A_CoordModeMouse
        CoordMode("Mouse", "Screen")
        MouseGetPos(&mX, &mY)
        CoordMode("Mouse", oldCoord)

        monCount := MonitorGetCount()
        Loop monCount {
            wL := 0, wT := 0, wR := 0, wB := 0
            MonitorGetWorkArea(A_Index, &wL, &wT, &wR, &wB)
            if (mX >= wL && mX < wR && mY >= wT && mY < wB)
                return A_Index
        }

        ; 回退：兼容鼠标停留在副屏任务栏边缘的场景
        Loop monCount {
            mL := 0, mT := 0, mR := 0, mB := 0
            MonitorGet(A_Index, &mL, &mT, &mR, &mB)
            if (mX >= mL && mX < mR && mY >= mT && mY < mB)
                return A_Index
        }
        return MonitorGetPrimary()
    }

    static GetWindowMonitor(hwnd) {
        if !hwnd || !WinExist("ahk_id " . hwnd)
            return this.GetCurrentMouseMonitor()

        wx := 0, wy := 0, ww := 0, wh := 0
        minMax := 0
        try minMax := WinGetMinMax("ahk_id " . hwnd)
        catch
            return this.GetCurrentMouseMonitor()

        if (minMax == -1) {
            wp := Buffer(44, 0)
            NumPut("UInt", 44, wp, 0)
            if DllCall("User32\GetWindowPlacement", "Ptr", hwnd, "Ptr", wp) {
                rcL := NumGet(wp, 28, "Int")
                rcT := NumGet(wp, 32, "Int")
                rcR := NumGet(wp, 36, "Int")
                rcB := NumGet(wp, 40, "Int")
                wx := rcL, wy := rcT, ww := rcR - rcL, wh := rcB - rcT
            }
        } else {
            try WinGetPos(&wx, &wy, &ww, &wh, "ahk_id " . hwnd)
        }

        if (ww > 0 && wh > 0 && wx > -10000 && wy > -10000) {
            midX := wx + (ww // 2)
            midY := wy + (wh // 2)
            monCount := MonitorGetCount()

            Loop monCount {
                wL := 0, wT := 0, wR := 0, wB := 0
                MonitorGetWorkArea(A_Index, &wL, &wT, &wR, &wB)
                if (midX >= wL && midX < wR && midY >= wT && midY < wB)
                    return A_Index
            }

            ; 回退：兼容中心点落在任务栏区域的窗口
            Loop monCount {
                mL := 0, mT := 0, mR := 0, mB := 0
                MonitorGet(A_Index, &mL, &mT, &mR, &mB)
                if (midX >= mL && midX < mR && midY >= mT && midY < mB)
                    return A_Index
            }
        }
        return this.GetCurrentMouseMonitor()
    }

    static GetCandidateWindows(targetMon) {
        mL := 0, mT := 0, mR := 0, mB := 0
        MonitorGet(targetMon, &mL, &mT, &mR, &mB)
        candidates := []
        myPID := ProcessExist()

        for hwnd in WinGetList() {
            if !WinExist("ahk_id " . hwnd)
                continue

            try {
                if (WinGetPID(hwnd) == myPID)
                    continue
            } catch {
                continue
            }

            cls := ""
            try cls := WinGetClass(hwnd)
            catch
                continue
            if (this.SYSTEM_CLASSES.Has(cls) || InStr(cls, "Popup"))
                continue

            title := ""
            try title := WinGetTitle(hwnd)
            catch
                continue
            if (title == "")
                continue

            exStyle := 0
            try exStyle := WinGetExStyle(hwnd)
            catch
                continue
            if ((exStyle & 0x00000080) && !(exStyle & 0x00040000))
                continue

            owner := DllCall("User32\GetWindow", "Ptr", hwnd, "UInt", 4, "Ptr")
            if (owner != 0 && DllCall("User32\IsWindowVisible", "Ptr", owner))
                continue

            if !DllCall("User32\IsWindowVisible", "Ptr", hwnd)
                continue

            cloaked := 0
            DllCall("dwmapi\DwmGetWindowAttribute", "Ptr", hwnd, "UInt", 14, "UInt*", &cloaked, "UInt", 4)
            if (cloaked != 0)
                continue

            if !this.IsWindowBelongToMonitor(hwnd, mL, mT, mR, mB)
                continue

            candidates.Push(hwnd)
        }
        return candidates
    }

    static IsWindowBelongToMonitor(hwnd, mL, mT, mR, mB) {
        minMax := 0
        try minMax := WinGetMinMax(hwnd)
        catch
            return false

        if (minMax == -1) {
            wp := Buffer(44, 0)
            NumPut("UInt", 44, wp, 0)
            if DllCall("User32\GetWindowPlacement", "Ptr", hwnd, "Ptr", wp) {
                rcL := NumGet(wp, 28, "Int")
                rcT := NumGet(wp, 32, "Int")
                rcR := NumGet(wp, 36, "Int")
                rcB := NumGet(wp, 40, "Int")

                if ((rcR - rcL) < 60 || (rcB - rcT) < 60)
                    return false

                midX := (rcL + rcR) // 2
                midY := (rcT + rcB) // 2
                return (midX >= mL && midX < mR && midY >= mT && midY < mB)
            }
            return false
        }

        try {
            wx := 0, wy := 0, ww := 0, wh := 0
            WinGetPos(&wx, &wy, &ww, &wh, "ahk_id " . hwnd)
            if (ww < 60 || wh < 60 || wx <= -10000 || wy <= -10000)
                return false

            midX := wx + (ww // 2)
            midY := wy + (wh // 2)
            return (midX >= mL && midX < mR && midY >= mT && midY < mB)
        }
        return false
    }

    static GetWindowNormalRect(hwnd, &ww, &wh, &isMaximized, &wx := 0, &wy := 0) {
        wx := 0, wy := 0, ww := 0, wh := 0, isMaximized := false

        minMax := 0
        try minMax := WinGetMinMax("ahk_id " . hwnd)
        catch
            return false

        if (minMax == 1) {
            isMaximized := true
            return true
        }

        if (minMax == -1) {
            wp := Buffer(44, 0)
            NumPut("UInt", 44, wp, 0)
            if DllCall("User32\GetWindowPlacement", "Ptr", hwnd, "Ptr", wp) {
                flags := NumGet(wp, 4, "UInt")
                if (flags & 0x0002) {
                    isMaximized := true
                    return true
                }
                rcL := NumGet(wp, 28, "Int")
                rcT := NumGet(wp, 32, "Int")
                rcR := NumGet(wp, 36, "Int")
                rcB := NumGet(wp, 40, "Int")
                wx := rcL, wy := rcT
                ww := rcR - rcL
                wh := rcB - rcT
                if (ww > 60 && wh > 60)
                    return true
            }
            return false
        }

        try {
            WinGetPos(&wx, &wy, &ww, &wh, "ahk_id " . hwnd)
            return (ww > 60 && wh > 60)
        }
        return false
    }

    ; --- 判断窗口是否处于最大化或占满屏幕 (如 F11 全屏) 状态 ---
    static IsWindowCoveringScreen(hwnd, workW, workH) {
        if !hwnd || !WinExist("ahk_id " . hwnd)
            return false

        minMax := 0
        try minMax := WinGetMinMax("ahk_id " . hwnd)
        catch
            return false

        if (minMax == 1)
            return true
        if (minMax == -1)
            return false

        ww := 0, wh := 0
        try WinGetPos(,, &ww, &wh, "ahk_id " . hwnd)
        return (ww >= workW * 0.85 && wh >= workH * 0.85)
    }

    static GetDwmFrameCompensation(hwnd) {
        comp := { left: 0, top: 0, right: 0, bottom: 0 }
        rectBuf := Buffer(16, 0)
        if (DllCall("dwmapi\DwmGetWindowAttribute", "Ptr", hwnd, "UInt", 9, "Ptr", rectBuf, "UInt", 16) == 0) {
            fL := NumGet(rectBuf, 0, "Int")
            fT := NumGet(rectBuf, 4, "Int")
            fR := NumGet(rectBuf, 8, "Int")
            fB := NumGet(rectBuf, 12, "Int")

            try {
                wx := 0, wy := 0, ww := 0, wh := 0
                WinGetPos(&wx, &wy, &ww, &wh, "ahk_id " . hwnd)
                ; 兼容主屏左侧/上方的负坐标副屏 (仅过滤最小化幽灵坐标 -32000)
                if (wx > -10000 && wy > -10000 && ww > 50 && wh > 50) {
                    comp.left   := Max(0, Min(25, fL - wx))
                    comp.top    := Max(0, Min(25, fT - wy))
                    comp.right  := Max(0, Min(25, (wx + ww) - fR))
                    comp.bottom := Max(0, Min(25, (wy + wh) - fB))
                }
            }
        }
        return comp
    }

    static ApplySlotToWindow(hwnd, targetSlot) {
        if (!hwnd || !DllCall("User32\IsWindow", "Ptr", hwnd))
            return false

        comp := this.GetDwmFrameCompensation(hwnd)
        finalX := targetSlot.x - comp.left
        finalY := targetSlot.y - comp.top
        finalW := targetSlot.w + comp.left + comp.right
        finalH := targetSlot.h + comp.top + comp.bottom

        try {
            WinMove(finalX, finalY, finalW, finalH, "ahk_id " . hwnd)
            return true
        } catch {
            return false
        }
    }

    ; --- 确保窗口恢复为普通非最小化/非最大化状态 (两轮重试兼容 -1 -> 1 -> 0) ---
    static EnsureNormal(hwnd, waitMs := 25) {
        if (!hwnd || !WinExist("ahk_id " . hwnd))
            return false

        minMax := 0
        try minMax := WinGetMinMax("ahk_id " . hwnd)
        catch
            return false
        if (minMax == 0)
            return true

        Loop 2 {
            try WinRestore("ahk_id " . hwnd)
            if (waitMs > 0)
                Sleep(waitMs)
            if (!WinExist("ahk_id " . hwnd))
                return false
            try minMax := WinGetMinMax("ahk_id " . hwnd)
            catch
                return false
            if (minMax == 0)
                return true

            DllCall("User32\ShowWindow", "Ptr", hwnd, "Int", 9) ; SW_RESTORE 兜底
            Sleep(20)
            try minMax := WinGetMinMax("ahk_id " . hwnd)
            catch
                return false
            if (minMax == 0)
                return true
        }
        return false
    }

    ; --- 确保窗口最大化 (附带 SW_MAXIMIZE 兜底) ---
    static EnsureMaximized(hwnd, waitMs := 25) {
        if (!hwnd || !WinExist("ahk_id " . hwnd))
            return false
        try {
            if (WinGetMinMax("ahk_id " . hwnd) != 1) {
                WinMaximize("ahk_id " . hwnd)
                if (waitMs > 0)
                    Sleep(waitMs)
                if (WinExist("ahk_id " . hwnd) && WinGetMinMax("ahk_id " . hwnd) != 1)
                    DllCall("User32\ShowWindow", "Ptr", hwnd, "Int", 3) ; SW_MAXIMIZE 兜底
            }
            return (WinExist("ahk_id " . hwnd) && WinGetMinMax("ahk_id " . hwnd) == 1)
        } catch {
            return false
        }
    }

    ; --- 安全前置激活窗口，仅恢复最小化窗口，不误伤最大化状态 ---
    static BringToTop(hwnd) {
        if !hwnd || !WinExist("ahk_id " . hwnd)
            return

        minMax := 0
        try minMax := WinGetMinMax("ahk_id " . hwnd)
        catch
            return

        if (minMax == -1) {
            try WinRestore("ahk_id " . hwnd)
            Sleep(30)
        }

        curThread := DllCall("Kernel32\GetCurrentThreadId", "UInt")
        fgHwnd := DllCall("User32\GetForegroundWindow", "Ptr")
        fgThread := fgHwnd ? DllCall("User32\GetWindowThreadProcessId", "Ptr", fgHwnd, "Ptr", 0, "UInt") : 0

        attached := false
        if (fgThread != 0 && fgThread != curThread) {
            attached := DllCall("User32\AttachThreadInput", "UInt", curThread, "UInt", fgThread, "Int", 1) ? true : false
        }

        try {
            DllCall("User32\BringWindowToTop", "Ptr", hwnd)
            DllCall("User32\SetForegroundWindow", "Ptr", hwnd)
            try WinActivate("ahk_id " . hwnd)
        } finally {
            if (attached)
                DllCall("User32\AttachThreadInput", "UInt", curThread, "UInt", fgThread, "Int", 0)
        }
    }
}
````

---

### 46. `Z-Modules\icon_layout\icon_layout.py`

* **文件名**：`icon_layout.py`
* **相对路径**：`Z-Modules\icon_layout\icon_layout.py`
* **绝对路径**：`C:\Users\raymond\Desktop\Hotkey-R\Z-Modules\icon_layout\icon_layout.py`
* **文件类型**：Python 脚本 (`.py`)
* **代码行数**：1386 行

````python
# -*- coding: utf-8 -*-
"""
Visual Radial Cluster Layout Designer for Hotkey-R Project
Target Path: C:/Users/raymond/Desktop/Hotkey-R/icon_layout.py
Companion Style: Z-Modules/window_list_server.py (Frameless Glass / Pure White Dual Theme, Rose & Orange Accents)
"""

import os
import re
import sys
import json
import math
import time
import subprocess
import threading
import urllib.request
from pathlib import Path

import ctypes
from ctypes import wintypes

# ------------------------------------------------------------------------------
# 1. Constants, Palette & Single Instance Guard
# ------------------------------------------------------------------------------
NOTIFICATION_PORT = 15057
DEFAULT_WINDOW_WIDTH = 1340
DEFAULT_WINDOW_HEIGHT = 860
DEFAULT_TRANSPARENCY = 0       # 0% = pure white opaque (#FFFFFF), 1%~95% = dark black-gray translucent
AHK_CANVAS_W = 640             # Matches RadialCluster.ahk canvasW
AHK_CANVAS_H = 460             # Matches RadialCluster.ahk canvasH
AHK_ORIGIN_X = 320             # Matches RadialCluster.ahk originX
AHK_ORIGIN_Y = 230             # Matches RadialCluster.ahk originY
AHK_DEADZONE_R = 90            # Center deadzone radius (px)

SCRIPT_DIR = Path(__file__).resolve().parent
CONFIG_FILE = SCRIPT_DIR / "icon_layout_config.json"
MUTEX_NAME = "Local\\Raymond_IconLayoutDesigner_Mutex"
WINDOW_TITLE = "Raymond Radial Cluster Layout Designer"

# Unified Accent Palette (Synced with window_list_server.py)
FONT_STYLE_BASE = 'font-family: "Consolas", "Microsoft YaHei UI", monospace;'
PALETTE_BLACK = "#18181B"
PALETTE_BLACK_SUB = "#52525B"
PALETTE_ROSE = "#E11D48"
PALETTE_ROSE_LIGHT = "#FB7185"
PALETTE_ROSE_DEEP = "#BE123C"
PALETTE_ORANGE = "#C2410C"
PALETTE_ORANGE_LIGHT = "#FB923C"
PALETTE_ORANGE_DEEP = "#9A3412"

IMAGE_MODE_IDS = {"prompt", "gemini", "google_lens", "snipaste_paste", "wechat"}

# Human-friendly display names for all 45 RadialCluster items
FRIENDLY_LABELS = {
    "prompt": "Gemini Prompt",
    "snipaste_paste": "Snipaste 贴图(直达)",
    "gemini": "Gemini 上传",
    "quick-all": "聚合全网搜索",
    "pixpin": "PixPin 截图",
    "snipaste": "Snipaste 截图/贴图",
    "ocr": "PowerToys OCR",
    "excerpt": "MarkText 摘抄",
    "ai": "AI 意图翻译顾问",
    "douyin": "抖音搜索",
    "tiktok": "TikTok 搜索",
    "x": "X (Twitter)",
    "reddit": "Reddit 搜索",
    "zhihu": "知乎搜索",
    "bilibili": "Bilibili 搜索",
    "youtube": "YouTube 搜索",
    "github": "GitHub 仓库搜索",
    "google": "Google 搜索",
    "google_image": "Google 图片搜索",
    "google_lens": "Google Lens",
    "edge": "Edge 搜索",
    "firefox": "Firefox 搜索",
    "shopping": "电商比价 (淘/闲/京)",
    "translate": "DeepSeek 翻译",
    "english_dict": "纯英英词典",
    "original": "生词本原句保存",
    "youglish": "YouGlish 发音",
    "kokoro_tts": "Kokoro TTS 朗读",
    "chat_tts": "ChatTTS 朗读",
    "everything": "Everything 搜索",
    "anytxt": "AnyTXT 全文搜索",
    "windows_list": "屏幕窗口列表",
    "copy": "快速复制",
    "paste": "快速粘贴",
    "backspace": "退格删除",
    "undo": "撤销 / 重做",
    "copyq": "CopyQ 剪贴板历史",
    "wetype": "微信输入法",
    "wechat": "微信 (Ctrl+Alt+W)",
    "pause": "脚本暂停控制",
    "pin_window": "窗口固定置顶",
    "maximize_win": "窗口最大化",
    "show_desktop": "显示桌面",
    "padlock": "固定圆盘",
    "openai": "ChatGPT 上传",
    "xiaohongshu": "小红书搜索",
    "prompt_manager": "提示词库",
    "tile_1": "分屏 1 (全屏)",
    "tile_2": "分屏 2 (二分屏)",
    "tile_3": "分屏 3 (三分屏)",
    "tile_4": "分屏 4 (四分屏)",
    "tile_5": "分屏 5 (1/3 宽五叠)",
    "vscode": "VS Code 打开目录",
}

if os.name == "nt":
    kernel32 = ctypes.WinDLL("kernel32", use_last_error=True)
    user32 = ctypes.WinDLL("user32", use_last_error=True)

    kernel32.CreateMutexW.argtypes = [wintypes.LPVOID, wintypes.BOOL, wintypes.LPCWSTR]
    kernel32.CreateMutexW.restype = wintypes.HANDLE
    user32.FindWindowW.argtypes = [wintypes.LPCWSTR, wintypes.LPCWSTR]
    user32.FindWindowW.restype = wintypes.HWND
    user32.ShowWindow.argtypes = [wintypes.HWND, ctypes.c_int]
    user32.ShowWindow.restype = wintypes.BOOL
    user32.SetForegroundWindow.argtypes = [wintypes.HWND]
    user32.SetForegroundWindow.restype = wintypes.BOOL
    user32.IsIconic.argtypes = [wintypes.HWND]
    user32.IsIconic.restype = wintypes.BOOL
else:
    kernel32 = None
    user32 = None

g_mutex = None


def enforce_single_instance():
    global g_mutex
    if os.name != "nt" or kernel32 is None:
        return
    g_mutex = kernel32.CreateMutexW(None, True, MUTEX_NAME)
    if ctypes.get_last_error() == 183:  # ERROR_ALREADY_EXISTS
        hwnd = user32.FindWindowW(None, WINDOW_TITLE)
        if hwnd:
            if user32.IsIconic(hwnd):
                user32.ShowWindow(hwnd, 9)
            user32.SetForegroundWindow(hwnd)
        sys.exit(0)


# ------------------------------------------------------------------------------
# 2. Qt Adaptive Import (PySide6 / PyQt6 / PyQt5)
# ------------------------------------------------------------------------------
try:
    from PySide6 import QtCore, QtGui, QtWidgets
    from PySide6.QtCore import Qt, QTimer, Signal, QSize, QRectF, QRect, QPointF
    from PySide6.QtWidgets import (
        QApplication, QWidget, QVBoxLayout, QHBoxLayout, QLabel,
        QPushButton, QListWidget, QListWidgetItem, QGraphicsDropShadowEffect,
        QLineEdit, QAbstractItemView, QSlider, QFrame, QSpinBox, QFileDialog
    )
    from PySide6.QtGui import (
        QIcon, QFont, QColor, QPixmap, QPainter, QBrush, QPen
    )
except ImportError:
    try:
        from PyQt6 import QtCore, QtGui, QtWidgets
        from PyQt6.QtCore import Qt, QTimer, pyqtSignal as Signal, QSize, QRectF, QRect, QPointF
        from PyQt6.QtWidgets import (
            QApplication, QWidget, QVBoxLayout, QHBoxLayout, QLabel,
            QPushButton, QListWidget, QListWidgetItem, QGraphicsDropShadowEffect,
            QLineEdit, QAbstractItemView, QSlider, QFrame, QSpinBox, QFileDialog
        )
        from PyQt6.QtGui import (
            QIcon, QFont, QColor, QPixmap, QPainter, QBrush, QPen
        )
    except ImportError:
        from PyQt5 import QtCore, QtGui, QtWidgets
        from PyQt5.QtCore import Qt, QTimer, pyqtSignal as Signal, QSize, QRectF, QRect, QPointF
        from PyQt5.QtWidgets import (
            QApplication, QWidget, QVBoxLayout, QHBoxLayout, QLabel,
            QPushButton, QListWidget, QListWidgetItem, QGraphicsDropShadowEffect,
            QLineEdit, QAbstractItemView, QSlider, QFrame, QSpinBox, QFileDialog
        )
        from PyQt5.QtGui import (
            QIcon, QFont, QColor, QPixmap, QPainter, QBrush, QPen
        )

if hasattr(Qt, "WindowType"):
    FLAG_FRAMELESS = Qt.WindowType.FramelessWindowHint
    WA_TRANSLUCENT = Qt.WidgetAttribute.WA_TranslucentBackground
    WA_STYLED_BG = Qt.WidgetAttribute.WA_StyledBackground
    KEY_ESC = Qt.Key.Key_Escape
    KEY_SPACE = Qt.Key.Key_Space
    KEY_UP = Qt.Key.Key_Up
    KEY_DOWN = Qt.Key.Key_Down
    KEY_LEFT = Qt.Key.Key_Left
    KEY_RIGHT = Qt.Key.Key_Right
    KEY_PLUS = Qt.Key.Key_Plus
    KEY_EQUAL = Qt.Key.Key_Equal
    KEY_MINUS = Qt.Key.Key_Minus
    KEY_Z = Qt.Key.Key_Z
    KEY_Y = Qt.Key.Key_Y
    KEY_S = Qt.Key.Key_S
    KEY_A = Qt.Key.Key_A
    MOD_CTRL = Qt.KeyboardModifier.ControlModifier
    MOD_SHIFT = Qt.KeyboardModifier.ShiftModifier
    MOUSE_LEFT = Qt.MouseButton.LeftButton
    MOUSE_MID = Qt.MouseButton.MiddleButton
    SCROLL_PER_PIXEL = QAbstractItemView.ScrollMode.ScrollPerPixel
    SCROLL_OFF = Qt.ScrollBarPolicy.ScrollBarAlwaysOff
    ALIGN_CENTER = Qt.AlignmentFlag.AlignCenter
    ALIGN_RIGHT = Qt.AlignmentFlag.AlignRight
    ALIGN_VCENTER = Qt.AlignmentFlag.AlignVCenter
    ORIENT_H = Qt.Orientation.Horizontal
    PEN_DASH = Qt.PenStyle.DashLine
    PEN_DOT = Qt.PenStyle.DotLine
    PEN_SOLID = Qt.PenStyle.SolidLine
    NO_BRUSH = Qt.BrushStyle.NoBrush
    ANTIALIAS = QPainter.RenderHint.Antialiasing
    SMOOTH_PIXMAP = QPainter.RenderHint.SmoothPixmapTransform
    TRANSFORM_SMOOTH = Qt.TransformationMode.SmoothTransformation
    ASPECT_KEEP = Qt.AspectRatioMode.KeepAspectRatio
    ASPECT_IGNORE = Qt.AspectRatioMode.IgnoreAspectRatio
    CURSOR_POINTER = Qt.CursorShape.PointingHandCursor
    CURSOR_SIZEALL = Qt.CursorShape.SizeAllCursor
    CURSOR_OPENHAND = Qt.CursorShape.OpenHandCursor
    CURSOR_CLOSEDHAND = Qt.CursorShape.ClosedHandCursor
    CURSOR_HOR = Qt.CursorShape.SizeHorCursor
    CURSOR_VER = Qt.CursorShape.SizeVerCursor
    CURSOR_FDIAG = Qt.CursorShape.SizeFDiagCursor
    CURSOR_BDIAG = Qt.CursorShape.SizeBDiagCursor
else:
    FLAG_FRAMELESS = Qt.FramelessWindowHint
    WA_TRANSLUCENT = Qt.WA_TranslucentBackground
    WA_STYLED_BG = Qt.WA_StyledBackground
    KEY_ESC = Qt.Key_Escape
    KEY_SPACE = Qt.Key_Space
    KEY_UP = Qt.Key_Up
    KEY_DOWN = Qt.Key_Down
    KEY_LEFT = Qt.Key_Left
    KEY_RIGHT = Qt.Key_Right
    KEY_PLUS = Qt.Key_Plus
    KEY_EQUAL = Qt.Key_Equal
    KEY_MINUS = Qt.Key_Minus
    KEY_Z = Qt.Key_Z
    KEY_Y = Qt.Key_Y
    KEY_S = Qt.Key_S
    KEY_A = Qt.Key_A
    MOD_CTRL = Qt.ControlModifier
    MOD_SHIFT = Qt.ShiftModifier
    MOUSE_LEFT = Qt.LeftButton
    MOUSE_MID = Qt.MiddleButton
    SCROLL_PER_PIXEL = QAbstractItemView.ScrollPerPixel
    SCROLL_OFF = Qt.ScrollBarAlwaysOff
    ALIGN_CENTER = Qt.AlignCenter
    ALIGN_RIGHT = Qt.AlignRight
    ALIGN_VCENTER = Qt.AlignVCenter
    ORIENT_H = Qt.Horizontal
    PEN_DASH = Qt.DashLine
    PEN_DOT = Qt.DotLine
    PEN_SOLID = Qt.SolidLine
    NO_BRUSH = Qt.NoBrush
    ANTIALIAS = QPainter.Antialiasing
    SMOOTH_PIXMAP = QPainter.SmoothPixmapTransform
    TRANSFORM_SMOOTH = Qt.SmoothTransformation
    ASPECT_KEEP = Qt.KeepAspectRatio
    ASPECT_IGNORE = Qt.IgnoreAspectRatio
    CURSOR_POINTER = Qt.CursorShape.PointingHandCursor
    CURSOR_SIZEALL = Qt.SizeAllCursor
    CURSOR_OPENHAND = Qt.OpenHandCursor
    CURSOR_CLOSEDHAND = Qt.ClosedHandCursor
    CURSOR_HOR = Qt.SizeHorCursor
    CURSOR_VER = Qt.SizeVerCursor
    CURSOR_FDIAG = Qt.SizeFDiagCursor
    CURSOR_BDIAG = Qt.SizeBDiagCursor


def make_ui_font(pt_size: float, bold: bool = False) -> QFont:
    f = QFont()
    f.setFamilies(["Consolas", "Microsoft YaHei UI"])
    f.setPointSizeF(pt_size)
    if bold:
        f.setBold(True)
    return f


def clamp_transparency(val: int) -> int:
    try:
        v = int(val)
    except Exception:
        v = DEFAULT_TRANSPARENCY
    return max(0, min(95, v))


def load_ui_config() -> dict:
    defaults = {
        "transparency": DEFAULT_TRANSPARENCY,
        "lock_aspect": True,
        "auto_save": True,
        "auto_reload_ahk": True,
        "show_polar_grid": True,
        "snap_guides": True,
    }
    if CONFIG_FILE.exists():
        try:
            data = json.loads(CONFIG_FILE.read_text(encoding="utf-8"))
            if isinstance(data, dict):
                defaults.update(data)
        except Exception:
            pass
    defaults["transparency"] = clamp_transparency(defaults.get("transparency", DEFAULT_TRANSPARENCY))
    return defaults


def save_ui_config(cfg: dict):
    try:
        CONFIG_FILE.write_text(json.dumps(cfg, indent=2, ensure_ascii=False), encoding="utf-8")
    except Exception:
        pass


# ------------------------------------------------------------------------------
# 3. Companion Notification Service (127.0.0.1:15057 - Non-Blocking Toasts)
# ------------------------------------------------------------------------------
def send_toast_notification(text: str, duration: int = 1600, tip_type: str = "info"):
    def _worker():
        payload = json.dumps({
            "text": text,
            "duration": duration,
            "type": tip_type
        }, ensure_ascii=False).encode("utf-8")
        url = f"http://127.0.0.1:{NOTIFICATION_PORT}/toast"
        req = urllib.request.Request(
            url, data=payload,
            headers={"Content-Type": "application/json; charset=utf-8"},
            method="POST"
        )
        try:
            with urllib.request.urlopen(req, timeout=0.35):
                pass
        except Exception:
            pass

    threading.Thread(target=_worker, daemon=True).start()


# ------------------------------------------------------------------------------
# 4. Modular AHK Codebase Sync Engine (SiteConfigs + Settings + RadialCluster)
# ------------------------------------------------------------------------------
class CodebaseSyncEngine:
    def __init__(self, project_root: Path = None):
        self.project_root = self.detect_project_root(project_root)
        self.update_paths(self.project_root)
        self._reload_lock = threading.Lock()
        self._is_reloading = False

    @staticmethod
    def detect_project_root(hint: Path = None) -> Path:
        candidates = []
        if hint:
            candidates.append(Path(hint))
        candidates.extend([
            SCRIPT_DIR,
            SCRIPT_DIR.parent,
            SCRIPT_DIR.parent.parent,
            Path(r"C:\Users\raymond\Desktop\Hotkey-R"),
            Path.cwd(),
        ])
        for c in candidates:
            try:
                c_res = c.resolve()
                if (c_res / "Hotkey-R.ahk").is_file() or (c_res / "Z-Config").is_dir():
                    return c_res
            except Exception:
                continue
        return Path(r"C:\Users\raymond\Desktop\Hotkey-R")

    def update_paths(self, root: Path):
        self.project_root = Path(root).resolve()
        self.path_main_ahk = self.project_root / "Hotkey-R.ahk"
        self.path_settings = self.project_root / "Z-Config" / "Settings.ahk"
        self.path_site_configs = self.project_root / "Z-Config" / "SiteConfigs.ahk"
        self.path_cluster = self.project_root / "Z-Lib" / "RadialCluster.ahk"
        self.photo_dir = self.project_root / "Z-Resources" / "photo"

    def resolve_icon_map(self) -> dict:
        """
        Parse Z-Config/SiteConfigs.ahk to map ICON_* variable names to actual PNG files.
        Eliminates missing icons and broken aspect ratios.
        """
        var_to_candidates = {}
        if self.path_site_configs.is_file():
            try:
                text = self.path_site_configs.read_text(encoding="utf-8")
                for m in re.finditer(r'(?:global\s+)?(ICON_\w+)\s*:=\s*(.+)', text):
                    var_name = m.group(1)
                    rhs = m.group(2)
                    pngs = re.findall(r'([^\\/"\']+\.png)', rhs, flags=re.IGNORECASE)
                    if pngs:
                        var_to_candidates.setdefault(var_name, []).extend(pngs)
            except Exception:
                pass

        search_dirs = [
            self.photo_dir,
            self.project_root / "photo",
            self.project_root / "translator-en" / "photo",
            self.project_root / "translator-en",
            self.project_root,
        ]

        resolved = {}
        for var_name, filenames in var_to_candidates.items():
            found_path = ""
            for fn in filenames:
                for d in search_dirs:
                    if not d.is_dir():
                        continue
                    cand = d / fn
                    if cand.is_file():
                        found_path = str(cand)
                        break
                    alt_fn = fn.replace("_", "-") if "_" in fn else fn.replace("-", "_")
                    alt_cand = d / alt_fn
                    if alt_cand.is_file():
                        found_path = str(alt_cand)
                        break
                if found_path:
                    break
            resolved[var_name] = found_path
        return resolved

    def find_fallback_icon(self, item_id: str) -> str:
        search_dirs = [self.photo_dir, self.project_root / "photo", self.project_root]
        names = [f"{item_id}.png", f"{item_id.replace('_', '-')}.png", f"{item_id.replace('-', '_')}.png"]
        for d in search_dirs:
            if not d.is_dir():
                continue
            for fn in names:
                p = d / fn
                if p.is_file():
                    return str(p)
        return ""

    @staticmethod
    def parse_args_respecting_quotes(s: str) -> list:
        args = []
        cur = []
        in_quote = False
        quote_char = ""
        for ch in s:
            if not in_quote:
                if ch in ('"', "'"):
                    in_quote = True
                    quote_char = ch
                    cur.append(ch)
                elif ch == ",":
                    args.append("".join(cur).strip())
                    cur = []
                else:
                    cur.append(ch)
            else:
                cur.append(ch)
                if ch == quote_char:
                    in_quote = False
        if cur:
            args.append("".join(cur).strip())
        return args

    def load_all_items(self) -> list:
        """
        Dynamically loads all items registered in RadialCluster.ahk, paired with
        exact coordinates from Settings.ahk and real PNG assets from SiteConfigs.ahk.
        """
        if not self.path_settings.is_file() or not self.path_cluster.is_file():
            return []

        settings_text = self.path_settings.read_text(encoding="utf-8")
        cluster_lines = self.path_cluster.read_text(encoding="utf-8").splitlines()
        icon_map = self.resolve_icon_map()

        offset_vars = {}
        for m in re.finditer(r'global\s+(CFG_\w+Offset[XY])\s*:=\s*(-?\d+)', settings_text):
            offset_vars[m.group(1)] = int(m.group(2))

        size_vars = {}
        for m in re.finditer(r'global\s+(CFG_\w+Size)\s*:=\s*"([^"]*)"', settings_text):
            size_vars[m.group(1)] = m.group(2)

        items = []
        for line in cluster_lines:
            stripped = line.strip()
            if stripped.startswith(";"):
                continue
            m = re.search(r'(?:this\.)?AddItem\s*\(\s*(?=["\'])', line)
            if not m or re.search(r'\bstatic\s+AddItem', line):
                continue
            start_idx = m.end()
            end_idx = line.rfind(")")
            if end_idx == -1:
                continue
            args = self.parse_args_respecting_quotes(line[start_idx:end_idx])
            if len(args) < 6:
                continue

            item_id = args[0].strip("'\"")
            raw_title = args[1].strip("'\"")
            icon_var = args[2].strip()
            offx_var = args[3].strip()
            offy_var = args[4].strip()
            action = args[5].strip("'\"")
            r_action = args[6].strip("'\"") if len(args) > 6 else ""
            size_opt = args[7].strip("'\"") if len(args) > 7 else "h44 w-1"
            fallback_text = args[8].strip("'\"") if len(args) > 8 else item_id
            is_special = (args[9].strip().lower() == "true") if len(args) > 9 else False

            if size_opt in size_vars:
                size_opt = size_vars[size_opt]

            x_val = offset_vars.get(offx_var, 0)
            y_val = offset_vars.get(offy_var, 0)

            img_path = icon_map.get(icon_var, "") or self.find_fallback_icon(item_id)
            pixmap = QPixmap()
            orig_w, orig_h = 44, 44
            if img_path and os.path.isfile(img_path):
                pm = QPixmap(img_path)
                if not pm.isNull():
                    pixmap = pm
                    orig_w, orig_h = pm.width(), pm.height()

            aspect_ratio = orig_w / max(1, orig_h)
            w, h = self.compute_dimensions_from_size_opt(size_opt, aspect_ratio)
            size_var = offx_var.replace("OffsetX", "Size") if offx_var.endswith("OffsetX") else ""

            items.append({
                "index": len(items) + 1,
                "id": item_id,
                "title": FRIENDLY_LABELS.get(item_id, raw_title or item_id),
                "raw_title": raw_title,
                "icon_var": icon_var,
                "img_path": img_path,
                "pixmap": pixmap,
                "offx_var": offx_var,
                "offy_var": offy_var,
                "size_var": size_var,
                "x": x_val,
                "y": y_val,
                "w": w,
                "h": h,
                "aspect_ratio": aspect_ratio,
                "size_opt": size_opt,
                "fallback_text": fallback_text,
                "is_special_align": is_special,
                "action": action,
                "r_action": r_action,
            })

        return items

    @staticmethod
    def compute_dimensions_from_size_opt(size_opt: str, aspect_ratio: float) -> tuple:
        mh_w1 = re.search(r'h(\d+)\s+w-1', size_opt)
        mw_h1 = re.search(r'w(\d+)\s+h-1', size_opt)
        mwh = re.search(r'w(\d+)\s+h(\d+)', size_opt)
        mhw = re.search(r'h(\d+)\s+w(\d+)', size_opt)

        if mh_w1:
            h_val = max(16, int(mh_w1.group(1)))
            w_val = max(16, int(round(h_val * aspect_ratio)))
            return w_val, h_val
        elif mw_h1:
            w_val = max(16, int(mw_h1.group(1)))
            h_val = max(16, int(round(w_val / max(0.1, aspect_ratio))))
            return w_val, h_val
        elif mwh:
            return max(16, int(mwh.group(1))), max(16, int(mwh.group(2)))
        elif mhw:
            return max(16, int(mhw.group(2))), max(16, int(mhw.group(1)))
        return 44, 44

    @staticmethod
    def update_item_size_in_line(line: str, new_size_opt: str) -> str:
        m = re.search(r'(?:this\.)?AddItem\s*\(', line)
        if not m:
            return line
        start_idx = m.end()
        end_idx = line.rfind(")")
        if end_idx == -1:
            return line
        inside = line[start_idx:end_idx]

        args_spans = []
        cur_start = 0
        in_quote = False
        quote_char = ""
        for i, ch in enumerate(inside):
            if not in_quote:
                if ch in ('"', "'"):
                    in_quote = True
                    quote_char = ch
                elif ch == ",":
                    args_spans.append((cur_start, i))
                    cur_start = i + 1
            else:
                if ch == quote_char:
                    in_quote = False
        args_spans.append((cur_start, len(inside)))

        if len(args_spans) > 7:
            s_pos, e_pos = args_spans[7]
            arg_str = inside[s_pos:e_pos]
            lead_ws = re.match(r'^\s*', arg_str).group(0)
            trail_ws = re.search(r'\s*$', arg_str).group(0)
            new_arg_str = f'{lead_ws}"{new_size_opt}"{trail_ws}'
            new_inside = inside[:s_pos] + new_arg_str + inside[e_pos:]
            return line[:start_idx] + new_inside + line[end_idx:]
        return line

    def save_items(self, items: list, lock_aspect: bool = True) -> tuple:
        """
        Safely writes updated coordinates to Settings.ahk and sizes to RadialCluster.ahk.
        Returns (success: bool, error_msg: str).
        """
        if not self.path_settings.is_file() or not self.path_cluster.is_file():
            return False, "Missing Settings.ahk or RadialCluster.ahk"

        try:
            settings_text = self.path_settings.read_text(encoding="utf-8")
            items_by_id = {}

            for it in items:
                items_by_id[it["id"]] = it
                offx_var = it["offx_var"]
                offy_var = it["offy_var"]
                size_var = it.get("size_var", "")

                if lock_aspect:
                    orig_opt = it.get("size_opt", "h44 w-1")
                    if "h-1" in orig_opt:
                        new_opt = f"w{it['w']} h-1"
                    else:
                        new_opt = f"h{it['h']} w-1"
                else:
                    new_opt = f"w{it['w']} h{it['h']}"
                it["size_opt"] = new_opt

                pat_x = rf'(global\s+{re.escape(offx_var)}\s*:=\s*)-?\d+'
                pat_y = rf'(global\s+{re.escape(offy_var)}\s*:=\s*)-?\d+'

                has_x = bool(re.search(pat_x, settings_text))
                has_y = bool(re.search(pat_y, settings_text))

                if has_x:
                    settings_text = re.sub(pat_x, rf'\g<1>{int(it["x"])}', settings_text)
                if has_y:
                    settings_text = re.sub(pat_y, rf'\g<1>{int(it["y"])}', settings_text)

                if size_var:
                    pat_sz = rf'(global\s+{re.escape(size_var)}\s*:=\s*)"[^"]*"'
                    if re.search(pat_sz, settings_text):
                        settings_text = re.sub(pat_sz, rf'\g<1>"{new_opt}"', settings_text)

                # Only append missing globals for genuine CFG_*Offset variables (never for parsed junk)
                valid_vars = all(re.fullmatch(r'CFG_\w+Offset[XY]', v or "") for v in (offx_var, offy_var))
                if (not has_x or not has_y) and valid_vars:
                    safe_x_var = re.sub(r'[^a-zA-Z0-9_]', '_', offx_var)
                    safe_y_var = re.sub(r'[^a-zA-Z0-9_]', '_', offy_var)
                    safe_sz_var = re.sub(r'[^a-zA-Z0-9_]', '_', size_var or f"CFG_{it['id']}Size")
                    snippet = (
                        f"\nglobal {safe_x_var} := {int(it['x'])}\n"
                        f"global {safe_y_var} := {int(it['y'])}\n"
                        f"global {safe_sz_var} := \"{new_opt}\"\n"
                    )
                    settings_text += snippet

            self.path_settings.write_text(settings_text, encoding="utf-8")

            cluster_lines = self.path_cluster.read_text(encoding="utf-8").splitlines(keepends=True)
            new_cluster_lines = []
            for line in cluster_lines:
                m_id = re.search(r'(?:this\.)?AddItem\s*\(\s*"([^"]+)"', line)
                if m_id and m_id.group(1) in items_by_id:
                    it = items_by_id[m_id.group(1)]
                    line = self.update_item_size_in_line(line, it["size_opt"])
                new_cluster_lines.append(line)

            self.path_cluster.write_text("".join(new_cluster_lines), encoding="utf-8")
            return True, ""
        except Exception as e:
            return False, str(e)

    @staticmethod
    def resolve_ahk_exe() -> str:
        candidates = [
            r"C:\Program Files\AutoHotkey\v2\AutoHotkey64.exe",
            r"C:\Program Files\AutoHotkey\v2\AutoHotkey32.exe",
            os.path.join(os.environ.get("ProgramFiles", r"C:\Program Files"), "AutoHotkey", "v2", "AutoHotkey64.exe"),
            os.path.join(os.environ.get("LOCALAPPDATA", ""), "Programs", "AutoHotkey", "v2", "AutoHotkey64.exe"),
        ]
        for c in candidates:
            if c and os.path.isfile(c):
                return c
        return "AutoHotkey64.exe"

    def trigger_safe_ahk_reload(self, on_done=None):
        """
        Validates syntax first (/validate /ErrorStdOut) with CREATE_NO_WINDOW,
        then performs a single coalesced /restart without shell=True to prevent AHK popup storms.
        """
        if not self.path_main_ahk.is_file():
            return

        def _worker():
            with self._reload_lock:
                if self._is_reloading:
                    return
                self._is_reloading = True
            try:
                ahk_exe = self.resolve_ahk_exe()
                creation_flags = getattr(subprocess, "CREATE_NO_WINDOW", 0x08000000)

                val_proc = subprocess.run(
                    [ahk_exe, "/validate", "/ErrorStdOut", str(self.path_main_ahk)],
                    cwd=str(self.project_root),
                    capture_output=True,
                    text=True,
                    encoding="utf-8",
                    errors="ignore",
                    creationflags=creation_flags,
                    timeout=5
                )
                if val_proc.returncode != 0:
                    err_msg = (val_proc.stderr or "Syntax validation failed").strip()[:120]
                    send_toast_notification(f"AHK Reload Aborted: {err_msg}", 3000, "error")
                    if on_done:
                        on_done(False, err_msg)
                    return

                flag_path = Path(os.environ.get("TEMP", "")) / "ahk_reload_success.flag"
                try:
                    flag_path.write_text("1", encoding="utf-8")
                except Exception:
                    pass

                subprocess.Popen(
                    [ahk_exe, "/restart", str(self.path_main_ahk)],
                    cwd=str(self.project_root),
                    creationflags=creation_flags
                )
                if on_done:
                    on_done(True, "AHK Reloaded")
            except Exception as e:
                if on_done:
                    on_done(False, str(e))
            finally:
                time.sleep(0.35)
                with self._reload_lock:
                    self._is_reloading = False

        threading.Thread(target=_worker, daemon=True).start()



# ------------------------------------------------------------------------------
# 5. Qt helpers
# ------------------------------------------------------------------------------
HIDE_Y_THRESHOLD = 230   # RadialCluster.ahk: items with offY >= 230 are hidden


def evt_pos(e) -> QPointF:
    if hasattr(e, "position"):
        return QPointF(e.position())
    return QPointF(e.pos())


def evt_mods(e):
    return e.modifiers()


def has_mod(mods, flag) -> bool:
    try:
        return bool(mods & flag)
    except TypeError:
        return bool(int(mods) & int(flag))


def item_top_left(it: dict) -> tuple:
    """Mirror RadialCluster.ahk anchor logic (offset = icon top-left relative to cursor)."""
    x, y = it["x"], it["y"]
    if it.get("is_special_align"):
        x -= it["w"]
        y -= it["h"] // 2
    return x, y


def set_item_top_left(it: dict, tlx: int, tly: int):
    if it.get("is_special_align"):
        tlx += it["w"]
        tly += it["h"] // 2
    it["x"], it["y"] = int(round(tlx)), int(round(tly))


# ------------------------------------------------------------------------------
# 6. Layout canvas
# ------------------------------------------------------------------------------
class LayoutCanvas(QWidget):
    selectionChanged = Signal(object)      # emits item id (str) or None
    itemsEdited = Signal()                 # emitted after a finished drag / resize
    itemsEditing = Signal()                # emitted continuously while dragging

    HANDLE = 8

    def __init__(self, parent=None):
        super().__init__(parent)
        self.items = []
        self.selected_id = None
        self.zoom = 1.6
        self.pan = QPointF(0, 0)
        self.dark = False
        self.show_grid = True
        self.snap = True
        self.lock_aspect = True
        self._drag_mode = None             # "move" / "resize" / "pan"
        self._drag_start = QPointF()
        self._drag_orig = None
        self._moved = False
        self.setMouseTracking(True)
        self.setFocusPolicy(Qt.FocusPolicy.StrongFocus if hasattr(Qt, "FocusPolicy") else Qt.StrongFocus)
        self.setMinimumSize(600, 500)

    # --- coordinate transforms ------------------------------------------------
    def origin_px(self) -> QPointF:
        return QPointF(self.width() / 2 + self.pan.x(), self.height() / 2 + self.pan.y())

    def to_screen(self, x, y) -> QPointF:
        o = self.origin_px()
        return QPointF(o.x() + x * self.zoom, o.y() + y * self.zoom)

    def to_layout(self, p: QPointF) -> QPointF:
        o = self.origin_px()
        return QPointF((p.x() - o.x()) / self.zoom, (p.y() - o.y()) / self.zoom)

    def item_rect(self, it) -> QRectF:
        tlx, tly = item_top_left(it)
        tl = self.to_screen(tlx, tly)
        return QRectF(tl.x(), tl.y(), it["w"] * self.zoom, it["h"] * self.zoom)

    def selected(self):
        for it in self.items:
            if it["id"] == self.selected_id:
                return it
        return None

    def set_items(self, items):
        self.items = items
        if not self.selected():
            self.selected_id = None
        self.update()

    def select(self, item_id):
        self.selected_id = item_id
        self.update()

    def hit_test(self, p: QPointF):
        sel = self.selected()
        if sel:
            r = self.item_rect(sel)
            h = QRectF(r.right() - self.HANDLE, r.bottom() - self.HANDLE, self.HANDLE * 2, self.HANDLE * 2)
            if h.contains(p):
                return sel, "resize"
        for it in reversed(self.items):
            if self.item_rect(it).contains(p):
                return it, "move"
        return None, None

    # --- painting -------------------------------------------------------------
    def paintEvent(self, _):
        p = QPainter(self)
        p.setRenderHint(ANTIALIAS)
        p.setRenderHint(SMOOTH_PIXMAP)
        bg = QColor("#1F1F23") if self.dark else QColor("#FFFFFF")
        fg = QColor("#E4E4E7") if self.dark else QColor(PALETTE_BLACK)
        grid = QColor(255, 255, 255, 28) if self.dark else QColor(0, 0, 0, 22)
        p.fillRect(self.rect(), bg)
        o = self.origin_px()

        # Grid (10px layout units) + polar rings
        if self.show_grid:
            p.setPen(QPen(grid, 1))
            step = 10 * self.zoom
            if step >= 6:
                x = o.x() % step
                while x < self.width():
                    p.drawLine(QPointF(x, 0), QPointF(x, self.height()))
                    x += step
                y = o.y() % step
                while y < self.height():
                    p.drawLine(QPointF(0, y), QPointF(self.width(), y))
                    y += step
            p.setPen(QPen(QColor(PALETTE_ORANGE_LIGHT), 1, PEN_DOT))
            p.setBrush(QBrush(NO_BRUSH))
            for r in (50, 100, 150, 200):
                p.drawEllipse(o, r * self.zoom, r * self.zoom)

        # Deadzone, axes, hidden line
        p.setPen(QPen(QColor(PALETTE_ROSE_LIGHT), 1, PEN_DASH))
        p.drawEllipse(o, AHK_DEADZONE_R * self.zoom, AHK_DEADZONE_R * self.zoom)
        p.setPen(QPen(QColor(PALETTE_ROSE), 1))
        p.drawLine(QPointF(o.x() - 12, o.y()), QPointF(o.x() + 12, o.y()))
        p.drawLine(QPointF(o.x(), o.y() - 12), QPointF(o.x(), o.y() + 12))
        hy = self.to_screen(0, HIDE_Y_THRESHOLD).y()
        p.setPen(QPen(QColor(PALETTE_BLACK_SUB), 1, PEN_DASH))
        p.drawLine(QPointF(0, hy), QPointF(self.width(), hy))
        p.setFont(make_ui_font(8))
        p.drawText(QPointF(6, hy - 4), f"y >= {HIDE_Y_THRESHOLD}: 隐藏区 (不显示在圆盘中)")

        # Items
        p.setFont(make_ui_font(8, True))
        for it in self.items:
            r = self.item_rect(it)
            hidden = it["y"] >= HIDE_Y_THRESHOLD
            p.setOpacity(0.35 if hidden else 1.0)
            pm = it.get("pixmap")
            if pm is not None and not pm.isNull():
                p.drawPixmap(r.toRect(), pm)
            else:
                p.setPen(QPen(fg, 1))
                p.setBrush(QBrush(QColor(PALETTE_ORANGE_LIGHT)))
                p.drawRoundedRect(r, 6, 6)
                p.drawText(r, int(ALIGN_CENTER), it.get("fallback_text") or it["id"])
            p.setOpacity(1.0)
            if it["id"] == self.selected_id:
                p.setPen(QPen(QColor(PALETTE_ROSE), 2))
                p.setBrush(QBrush(NO_BRUSH))
                p.drawRect(r.adjusted(-2, -2, 2, 2))
                p.setBrush(QBrush(QColor(PALETTE_ROSE)))
                p.drawRect(QRectF(r.right() - 4, r.bottom() - 4, 8, 8))
                p.setPen(QPen(fg, 1))
                p.drawText(QPointF(r.left(), r.top() - 6),
                           f"{it['title']}  ({it['x']}, {it['y']})  {it['w']}x{it['h']}")
        p.end()

    # --- mouse ----------------------------------------------------------------
    def mousePressEvent(self, e):
        self.setFocus()
        pos = evt_pos(e)
        if e.button() == MOUSE_MID:
            self._drag_mode = "pan"
            self._drag_start = pos
            self._drag_orig = QPointF(self.pan)
            self.setCursor(CURSOR_CLOSEDHAND)
            return
        if e.button() != MOUSE_LEFT:
            return
        it, mode = self.hit_test(pos)
        self.selected_id = it["id"] if it else None
        self.selectionChanged.emit(self.selected_id)
        if it:
            self._drag_mode = mode
            self._drag_start = pos
            self._drag_orig = dict(x=it["x"], y=it["y"], w=it["w"], h=it["h"], tl=item_top_left(it))
            self._moved = False
        self.update()

    def mouseMoveEvent(self, e):
        pos = evt_pos(e)
        if self._drag_mode == "pan":
            d = pos - self._drag_start
            self.pan = QPointF(self._drag_orig.x() + d.x(), self._drag_orig.y() + d.y())
            self.update()
            return
        it = self.selected()
        if self._drag_mode and it:
            dx = (pos.x() - self._drag_start.x()) / self.zoom
            dy = (pos.y() - self._drag_start.y()) / self.zoom
            grid = 5 if (self.snap and not has_mod(evt_mods(e), MOD_SHIFT)) else 1
            if self._drag_mode == "move":
                tlx = round((self._drag_orig["tl"][0] + dx) / grid) * grid
                tly = round((self._drag_orig["tl"][1] + dy) / grid) * grid
                set_item_top_left(it, tlx, tly)
            else:
                tl = self._drag_orig["tl"]
                if self.lock_aspect:
                    nh = max(16, int(round(self._drag_orig["h"] + dy)))
                    nw = max(16, int(round(nh * it["aspect_ratio"])))
                else:
                    nw = max(16, int(round(self._drag_orig["w"] + dx)))
                    nh = max(16, int(round(self._drag_orig["h"] + dy)))
                it["w"], it["h"] = nw, nh
                set_item_top_left(it, tl[0], tl[1])
            self._moved = True
            self.itemsEditing.emit()
            self.update()
            return
        _, mode = self.hit_test(pos)
        self.setCursor(CURSOR_FDIAG if mode == "resize" else CURSOR_SIZEALL if mode == "move" else Qt.CursorShape.ArrowCursor if hasattr(Qt, "CursorShape") else Qt.ArrowCursor)

    def mouseReleaseEvent(self, e):
        was = self._drag_mode
        self._drag_mode = None
        self.unsetCursor()
        if was in ("move", "resize") and self._moved:
            self.itemsEdited.emit()

    def wheelEvent(self, e):
        delta = e.angleDelta().y()
        if delta == 0:
            return
        factor = 1.12 if delta > 0 else 1 / 1.12
        new_zoom = max(0.5, min(5.0, self.zoom * factor))
        # keep the layout point under the cursor fixed
        pos = evt_pos(e)
        before = self.to_layout(pos)
        self.zoom = new_zoom
        after = self.to_screen(before.x(), before.y())
        self.pan = QPointF(self.pan.x() + pos.x() - after.x(), self.pan.y() + pos.y() - after.y())
        self.update()


# ------------------------------------------------------------------------------
# 7. Main window
# ------------------------------------------------------------------------------
class LayoutDesigner(QWidget):
    def __init__(self):
        super().__init__()
        self.cfg = load_ui_config()
        self.engine = CodebaseSyncEngine()
        self.items = []
        self.undo_stack = []
        self.redo_stack = []
        self.dirty = False
        self._syncing_ui = False

        self.setWindowTitle(WINDOW_TITLE)
        self.resize(DEFAULT_WINDOW_WIDTH, DEFAULT_WINDOW_HEIGHT)
        icon_path = self.engine.photo_dir / "quick-all.png"
        if icon_path.is_file():
            self.setWindowIcon(QIcon(str(icon_path)))

        self.save_timer = QTimer(self)
        self.save_timer.setSingleShot(True)
        self.save_timer.timeout.connect(self.save)

        self._build_ui()
        self.reload_items()

    # --- UI -------------------------------------------------------------------
    def _build_ui(self):
        root = QHBoxLayout(self)
        root.setContentsMargins(10, 10, 10, 10)
        root.setSpacing(10)

        # Left: search + list
        left = QVBoxLayout()
        self.search = QLineEdit()
        self.search.setPlaceholderText("搜索图标 (id / 名称)...")
        self.search.textChanged.connect(self.refresh_list)
        self.list = QListWidget()
        self.list.setIconSize(QSize(24, 24))
        self.list.setVerticalScrollMode(SCROLL_PER_PIXEL)
        self.list.currentItemChanged.connect(self.on_list_selected)
        self.list.setFixedWidth(260)
        left.addWidget(self.search)
        left.addWidget(self.list)
        root.addLayout(left)

        # Center: canvas
        self.canvas = LayoutCanvas()
        self.canvas.lock_aspect = bool(self.cfg.get("lock_aspect", True))
        self.canvas.show_grid = bool(self.cfg.get("show_polar_grid", True))
        self.canvas.snap = bool(self.cfg.get("snap_guides", True))
        self.canvas.dark = self.cfg.get("transparency", 0) > 0
        self.canvas.selectionChanged.connect(self.on_canvas_selected)
        self.canvas.itemsEditing.connect(self.sync_editor)
        self.canvas.itemsEdited.connect(self.on_edit_committed)
        self._press_snapshot = None
        orig_press = self.canvas.mousePressEvent

        def press_with_snapshot(e):
            self._press_snapshot = self.snapshot()
            orig_press(e)
        self.canvas.mousePressEvent = press_with_snapshot
        root.addWidget(self.canvas, 1)

        # Right: editor panel
        right = QVBoxLayout()
        right.setSpacing(6)
        self.lbl_title = QLabel("未选择图标")
        self.lbl_title.setFont(make_ui_font(11, True))
        self.lbl_title.setWordWrap(True)
        self.lbl_info = QLabel("")
        self.lbl_info.setWordWrap(True)
        self.lbl_info.setStyleSheet(f"color:{PALETTE_BLACK_SUB};")
        right.addWidget(self.lbl_title)
        right.addWidget(self.lbl_info)

        def spin(lo, hi):
            s = QSpinBox()
            s.setRange(lo, hi)
            s.valueChanged.connect(self.on_spin_changed)
            return s
        self.sp_x, self.sp_y = spin(-2000, 2000), spin(-2000, 2000)
        self.sp_w, self.sp_h = spin(16, 400), spin(16, 400)
        for label, w in (("X 偏移", self.sp_x), ("Y 偏移", self.sp_y), ("宽 W", self.sp_w), ("高 H", self.sp_h)):
            row = QHBoxLayout()
            lb = QLabel(label)
            lb.setFixedWidth(60)
            row.addWidget(lb)
            row.addWidget(w)
            right.addLayout(row)

        self.btn_hide = QPushButton("隐藏 / 显示该图标")
        self.btn_hide.clicked.connect(self.toggle_hidden)
        right.addWidget(self.btn_hide)

        line = QFrame()
        line.setFrameShape(QFrame.Shape.HLine if hasattr(QFrame, "Shape") else QFrame.HLine)
        right.addWidget(line)

        def toggle(text, key, attr=None):
            b = QPushButton()
            b.setCheckable(True)
            b.setChecked(bool(self.cfg.get(key, True)))

            def upd():
                b.setText(f"{text}: {'开' if b.isChecked() else '关'}")
                self.cfg[key] = b.isChecked()
                if attr:
                    setattr(self.canvas, attr, b.isChecked())
                    self.canvas.update()
                save_ui_config(self.cfg)
            b.toggled.connect(lambda _: upd())
            upd()
            right.addWidget(b)
            return b
        toggle("锁定宽高比", "lock_aspect", "lock_aspect")
        toggle("网格/极坐标", "show_polar_grid", "show_grid")
        toggle("5px 吸附 (Shift 临时关闭)", "snap_guides", "snap")
        toggle("自动保存", "auto_save")
        toggle("保存后重载 AHK", "auto_reload_ahk")

        self.btn_theme = QPushButton("切换深色 / 浅色画布")
        self.btn_theme.clicked.connect(self.toggle_theme)
        right.addWidget(self.btn_theme)

        right.addStretch(1)
        for text, fn in (("撤销 (Ctrl+Z)", self.undo), ("重做 (Ctrl+Y)", self.redo),
                         ("重新读取 AHK 配置", self.reload_items), ("居中视图", self.reset_view),
                         ("保存 (Ctrl+S)", self.save)):
            b = QPushButton(text)
            b.clicked.connect(fn)
            right.addWidget(b)
        self.lbl_status = QLabel("")
        self.lbl_status.setWordWrap(True)
        right.addWidget(self.lbl_status)
        hint = QLabel("拖动=移动 · 拖右下角=缩放 · 方向键=微调 (Shift×10)\n滚轮=缩放画布 · 中键拖动=平移 · Esc=退出")
        hint.setWordWrap(True)
        hint.setStyleSheet(f"color:{PALETTE_BLACK_SUB};")
        right.addWidget(hint)

        panel = QWidget()
        panel.setLayout(right)
        panel.setFixedWidth(250)
        root.addWidget(panel)

    # --- data -----------------------------------------------------------------
    def reload_items(self):
        sel = self.canvas.selected_id
        self.items = self.engine.load_all_items()
        self.canvas.set_items(self.items)
        if sel:
            self.canvas.select(sel)
        self.undo_stack.clear()
        self.redo_stack.clear()
        self.dirty = False
        self.refresh_list()
        self.sync_editor()
        if not self.items:
            self.status(f"未读取到图标: 请检查 {self.engine.path_cluster}", error=True)
        else:
            self.status(f"已加载 {len(self.items)} 个图标")

    def snapshot(self):
        return [(it["x"], it["y"], it["w"], it["h"]) for it in self.items]

    def restore(self, snap):
        for it, (x, y, w, h) in zip(self.items, snap):
            it["x"], it["y"], it["w"], it["h"] = x, y, w, h
        self.canvas.update()
        self.sync_editor()
        self.mark_dirty()

    def push_undo(self, snap):
        if snap is None or snap == self.snapshot():
            return
        self.undo_stack.append(snap)
        self.undo_stack = self.undo_stack[-200:]
        self.redo_stack.clear()

    def undo(self):
        if self.undo_stack:
            self.redo_stack.append(self.snapshot())
            self.restore(self.undo_stack.pop())

    def redo(self):
        if self.redo_stack:
            self.undo_stack.append(self.snapshot())
            self.restore(self.redo_stack.pop())

    def mark_dirty(self):
        self.dirty = True
        self.status("有未保存的修改" + (" (将自动保存)" if self.cfg.get("auto_save") else ""))
        if self.cfg.get("auto_save"):
            self.save_timer.start(1200)

    def save(self):
        self.save_timer.stop()
        if not self.items:
            return
        ok, err = self.engine.save_items(self.items, self.cfg.get("lock_aspect", True))
        if not ok:
            self.status(f"保存失败: {err}", error=True)
            send_toast_notification(f"图标布局保存失败: {err}", 2500, "error")
            return
        self.dirty = False
        self.status("已保存到 Settings.ahk / RadialCluster.ahk")
        if self.cfg.get("auto_reload_ahk"):
            self.engine.trigger_safe_ahk_reload(
                lambda ok2, msg: send_toast_notification(
                    "图标布局已保存并重载" if ok2 else f"重载失败: {msg}", 1600, "info" if ok2 else "error"))
        else:
            send_toast_notification("图标布局已保存", 1400, "info")

    # --- UI sync --------------------------------------------------------------
    def status(self, text, error=False):
        self.lbl_status.setText(text)
        self.lbl_status.setStyleSheet(f"color:{PALETTE_ROSE if error else PALETTE_ORANGE};")

    def refresh_list(self):
        kw = self.search.text().strip().lower()
        self._syncing_ui = True
        self.list.clear()
        for it in self.items:
            if kw and kw not in it["id"].lower() and kw not in it["title"].lower():
                continue
            hidden = "  [隐藏]" if it["y"] >= HIDE_Y_THRESHOLD else ""
            li = QListWidgetItem(f"{it['title']}{hidden}")
            li.setData(Qt.ItemDataRole.UserRole if hasattr(Qt, "ItemDataRole") else Qt.UserRole, it["id"])
            pm = it.get("pixmap")
            if pm is not None and not pm.isNull():
                li.setIcon(QIcon(pm))
            self.list.addItem(li)
            if it["id"] == self.canvas.selected_id:
                self.list.setCurrentItem(li)
        self._syncing_ui = False

    def sync_editor(self):
        it = self.canvas.selected()
        self._syncing_ui = True
        for s in (self.sp_x, self.sp_y, self.sp_w, self.sp_h, self.btn_hide):
            s.setEnabled(it is not None)
        if it:
            self.lbl_title.setText(it["title"])
            self.lbl_info.setText(f"id: {it['id']}\n变量: {it['offx_var']} / {it['offy_var']}\n尺寸: {it['size_opt']}")
            self.sp_x.setValue(it["x"])
            self.sp_y.setValue(it["y"])
            self.sp_w.setValue(it["w"])
            self.sp_h.setValue(it["h"])
        else:
            self.lbl_title.setText("未选择图标")
            self.lbl_info.setText("")
        self._syncing_ui = False

    def on_list_selected(self, cur, _prev):
        if self._syncing_ui or cur is None:
            return
        role = Qt.ItemDataRole.UserRole if hasattr(Qt, "ItemDataRole") else Qt.UserRole
        self.canvas.select(cur.data(role))
        self.sync_editor()

    def on_canvas_selected(self, _id):
        self.refresh_list()
        self.sync_editor()

    def on_edit_committed(self):
        self.push_undo(self._press_snapshot)
        self.sync_editor()
        self.refresh_list()
        self.mark_dirty()

    def on_spin_changed(self, _v):
        if self._syncing_ui:
            return
        it = self.canvas.selected()
        if not it:
            return
        snap = self.snapshot()
        sender = self.sender()
        if sender is self.sp_w and self.canvas.lock_aspect:
            it["w"] = self.sp_w.value()
            it["h"] = max(16, int(round(it["w"] / max(0.1, it["aspect_ratio"]))))
        elif sender is self.sp_h and self.canvas.lock_aspect:
            it["h"] = self.sp_h.value()
            it["w"] = max(16, int(round(it["h"] * it["aspect_ratio"])))
        else:
            it["x"], it["y"] = self.sp_x.value(), self.sp_y.value()
            it["w"], it["h"] = self.sp_w.value(), self.sp_h.value()
        self.push_undo(snap)
        self.canvas.update()
        self.sync_editor()
        self.mark_dirty()

    def toggle_hidden(self):
        it = self.canvas.selected()
        if not it:
            return
        snap = self.snapshot()
        if it["y"] >= HIDE_Y_THRESHOLD:
            it["y"] = HIDE_Y_THRESHOLD - 100
        else:
            it["y"] = HIDE_Y_THRESHOLD + 20
        self.push_undo(snap)
        self.canvas.update()
        self.sync_editor()
        self.refresh_list()
        self.mark_dirty()

    def toggle_theme(self):
        self.canvas.dark = not self.canvas.dark
        self.cfg["transparency"] = 15 if self.canvas.dark else 0
        save_ui_config(self.cfg)
        self.canvas.update()

    def reset_view(self):
        self.canvas.zoom = 1.6
        self.canvas.pan = QPointF(0, 0)
        self.canvas.update()

    # --- keyboard -------------------------------------------------------------
    def keyPressEvent(self, e):
        k, mods = e.key(), e.modifiers()
        ctrl = has_mod(mods, MOD_CTRL)
        if ctrl and k == KEY_S:
            self.save()
        elif ctrl and k == KEY_Z:
            self.undo()
        elif ctrl and k == KEY_Y:
            self.redo()
        elif k == KEY_ESC:
            self.close()
        elif k in (KEY_LEFT, KEY_RIGHT, KEY_UP, KEY_DOWN) and self.canvas.selected() and not self.search.hasFocus():
            it = self.canvas.selected()
            step = 10 if has_mod(mods, MOD_SHIFT) else 1
            snap = self.snapshot()
            if k == KEY_LEFT:
                it["x"] -= step
            elif k == KEY_RIGHT:
                it["x"] += step
            elif k == KEY_UP:
                it["y"] -= step
            else:
                it["y"] += step
            self.push_undo(snap)
            self.canvas.update()
            self.sync_editor()
            self.mark_dirty()
        else:
            super().keyPressEvent(e)

    def closeEvent(self, e):
        if self.dirty:
            self.save()
        save_ui_config(self.cfg)
        super().closeEvent(e)


# ------------------------------------------------------------------------------
# 8. Entry point
# ------------------------------------------------------------------------------
def main():
    enforce_single_instance()
    app = QApplication.instance() or QApplication(sys.argv)
    app.setFont(make_ui_font(9))
    win = LayoutDesigner()
    win.show()
    sys.exit(app.exec() if hasattr(app, "exec") else app.exec_())


if __name__ == "__main__":
    main()

````

---

### 47. `Z-Modules\icon_layout\icon_layout_config.json`

* **文件名**：`icon_layout_config.json`
* **相对路径**：`Z-Modules\icon_layout\icon_layout_config.json`
* **绝对路径**：`C:\Users\raymond\Desktop\Hotkey-R\Z-Modules\icon_layout\icon_layout_config.json`
* **文件类型**：JSON 配置文件 (`.json`)
* **代码行数**：8 行

````json
{
  "transparency": 15,
  "lock_aspect": true,
  "auto_save": true,
  "auto_reload_ahk": true,
  "show_polar_grid": true,
  "snap_guides": true
}
````

---

### 48. `Z-Modules\icon_layout\run_test_Python.bat`

* **文件名**：`run_test_Python.bat`
* **相对路径**：`Z-Modules\icon_layout\run_test_Python.bat`
* **绝对路径**：`C:\Users\raymond\Desktop\Hotkey-R\Z-Modules\icon_layout\run_test_Python.bat`
* **文件类型**：Windows 批处理 (`.bat`)
* **代码行数**：75 行

````batch
@echo off
chcp 65001 >nul
cd /d "%~dp0"
setlocal enabledelayedexpansion

set "py_count=0"

:: 遍历当前目录下的所有 .py 文件并记录编号
for %%f in (*.py) do (
    set /a py_count+=1
    set "py_!py_count!=%%f"
)

:: 判断文件数量
if !py_count! equ 0 goto :no_py
if !py_count! equ 1 (
    set "target_py=!py_1!"
    goto :run_py
)

:: 存在多个 Python 文件时，进入交互选择菜单
:select_py
cls
echo ========================================================
echo 检测到当前目录下存在 !py_count! 个 Python 脚本，请选择：
echo ========================================================
for /l %%i in (1, 1, !py_count!) do (
    echo   [%%i] !py_%%i!
)
echo ========================================================
echo.

set "choice="
set /p "choice=请输入要运行的脚本序号 (1-!py_count!): "

:: 校验输入有效性
if not defined choice goto :invalid_choice
for /f "delims=0123456789" %%a in ("!choice!") do goto :invalid_choice
if !choice! lss 1 goto :invalid_choice
if !choice! gtr !py_count! goto :invalid_choice

set "target_py=!py_%choice%!"
goto :run_py

:invalid_choice
echo.
echo [错误] 输入的序号无效，按任意键重新选择...
pause >nul
goto :select_py

:run_py
echo.
echo ========================================================
echo [已选定] !target_py!
echo [运行中] 正在启动 Python 脚本...
echo ========================================================
echo.

:: 运行选定的 Python 脚本
python "!target_py!"

echo.
echo ========================================================
echo [提示] 脚本执行完毕。终端保持就绪状态，可继续输入命令。
echo ========================================================
goto :keep_terminal

:no_py
echo ========================================================
echo [错误] 当前目录下未找到任何 .py 文件！
echo ========================================================
goto :keep_terminal

:keep_terminal
cmd /k
````

---

### 49. `Z-Modules\symbol-input\run_symbol.vbs`

* **文件名**：`run_symbol.vbs`
* **相对路径**：`Z-Modules\symbol-input\run_symbol.vbs`
* **绝对路径**：`C:\Users\raymond\Desktop\Hotkey-R\Z-Modules\symbol-input\run_symbol.vbs`
* **文件类型**：VBScript 脚本 (`.vbs`)
* **代码行数**：13 行

````vbscript
Set WshShell = CreateObject("WScript.Shell")
Set fso = CreateObject("Scripting.FileSystemObject")

scriptDir = fso.GetParentFolderName(WScript.ScriptFullName)
pyScript = Chr(34) & scriptDir & "\symbol_input.py" & Chr(34)

pageArg = "0"
If WScript.Arguments.Count > 0 Then
    pageArg = WScript.Arguments(0)
End If

cmd = "pythonw.exe " & pyScript & " --page " & pageArg
WshShell.Run cmd, 0, False
````

---

### 50. `Z-Modules\symbol-input\run_test_Python.bat`

* **文件名**：`run_test_Python.bat`
* **相对路径**：`Z-Modules\symbol-input\run_test_Python.bat`
* **绝对路径**：`C:\Users\raymond\Desktop\Hotkey-R\Z-Modules\symbol-input\run_test_Python.bat`
* **文件类型**：Windows 批处理 (`.bat`)
* **代码行数**：70 行

````batch
@echo off
chcp 65001 >nul
cd /d "%~dp0"
setlocal enabledelayedexpansion

set "py_count=0"

:: 遍历当前目录下的所有 .py 文件并记录编号
for %%f in (*.py) do (
    set /a py_count+=1
    set "py_!py_count!=%%f"
)

:: 判断文件数量
if !py_count! equ 0 goto :no_py
if !py_count! equ 1 (
    set "target_py=!py_1!"
    goto :run_py
)

:: 存在多个 Python 文件时，进入交互选择菜单
:select_py
cls
echo ========================================================
echo 检测到当前目录下存在 !py_count! 个 Python 脚本，请选择：
echo ========================================================
for /l %%i in (1, 1, !py_count!) do (
    echo   [%%i] !py_%%i!
)
echo ========================================================
echo.

set "choice="
set /p "choice=请输入要运行的脚本序号 (1-!py_count!): "

:: 校验输入有效性
if not defined choice goto :invalid_choice
for /f "delims=0123456789" %%a in ("!choice!") do goto :invalid_choice
if !choice! lss 1 goto :invalid_choice
if !choice! gtr !py_count! goto :invalid_choice

set "target_py=!py_%choice%!"
goto :run_py

:invalid_choice
echo.
echo [错误] 输入的序号无效，按任意键重新选择...
pause >nul
goto :select_py

:run_py
echo.
echo ========================================================
echo [已选定] !target_py!
echo [运行中] 正在启动 Python 脚本...
echo ========================================================
echo.

:: 运行选定的 Python 脚本
python "!target_py!"

:: 执行完毕后立即退出并关闭窗口
exit

:no_py
echo ========================================================
echo [错误] 当前目录下未找到任何 .py 文件！
echo ========================================================
timeout /t 2 >nul
exit
````

---

### 51. `Z-Modules\symbol-input\symbol_input.py`

* **文件名**：`symbol_input.py`
* **相对路径**：`Z-Modules\symbol-input\symbol_input.py`
* **绝对路径**：`C:\Users\raymond\Desktop\Hotkey-R\Z-Modules\symbol-input\symbol_input.py`
* **文件类型**：Python 脚本 (`.py`)
* **代码行数**：1111 行

````python
# -*- coding: utf-8 -*-
"""
Hotkey-R - Iridescent Light Acrylic Symbol Input Palette
高透亮色亚克力单页符号面板 (独立钩子线程防失灵 + 64位指针安全 + 单实例互斥版)
"""

import sys
import os
import time
import json
import queue
import atexit
import argparse
import threading
import ctypes
from ctypes import wintypes
import tkinter as tk
import tkinter.font as tkFont

# ==============================================================================
# 0. 全局异常防护与日志记录
# ==============================================================================
def handle_fatal_exception(exc_type, exc_value, exc_traceback):
    import traceback
    err_msg = "".join(traceback.format_exception(exc_type, exc_value, exc_traceback))
    log_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "symbol_error.log")
    try:
        with open(log_path, "a", encoding="utf-8") as f:
            f.write(f"[{time.strftime('%Y-%m-%d %H:%M:%S')}]\n{err_msg}\n{'-'*60}\n")
    except Exception:
        pass
    ctypes.windll.user32.MessageBoxW(0, f"Symbol Input error:\n\n{err_msg[:600]}", "Symbol Input Error", 0x10)

sys.excepthook = handle_fatal_exception

# ==============================================================================
# 1. 核心 Unicode 上下角标字典
# ==============================================================================
SUPERSCRIPT_MAP = {
    '0': '⁰', '1': '¹', '2': '²', '3': '³', '4': '⁴',
    '5': '⁵', '6': '⁶', '7': '⁷', '8': '⁸', '9': '⁹',
    '+': '⁺', '-': '⁻', '=': '⁼', '(': '⁽', ')': '⁾',
    'n': 'ⁿ', 'i': 'ⁱ', 'x': 'ˣ', 'y': 'ʸ', 'z': 'ᶻ',
    'a': 'ᵃ', 'b': 'ᵇ', 'c': 'ᶜ', 'd': 'ᵈ', 'e': 'ᵉ',
    'f': 'ᶠ', 'g': 'ᵍ', 'h': 'ʰ', 'j': 'ʲ', 'k': 'ᵏ',
    'l': 'ˡ', 'm': 'ᵐ', 'o': 'ᵒ', 'p': 'ᵖ', 'r': 'ʳ',
    's': 'ˢ', 't': 'ᵗ', 'u': 'ᵘ', 'v': 'ᵛ', 'w': 'ʷ',
    'A': 'ᴬ', 'B': 'ᴮ', 'D': 'ᴰ', 'E': 'ᴱ', 'G': 'ᴳ',
    'H': 'ᴴ', 'I': 'ᴵ', 'J': 'ᴶ', 'K': 'ᴷ', 'L': 'ᴸ',
    'M': 'ᴹ', 'N': 'ᴺ', 'O': 'ᴼ', 'P': 'ᴾ', 'R': 'ᴿ',
    'T': 'ᵀ', 'U': 'ᵁ', 'V': 'ⱽ', 'W': 'ᵂ'
}

SUBSCRIPT_MAP = {
    '0': '₀', '1': '₁', '2': '₂', '3': '₃', '4': '₄',
    '5': '₅', '6': '₆', '7': '₇', '8': '₈', '9': '₉',
    '+': '₊', '-': '₋', '=': '₌', '(': '₍', ')': '₎',
    'a': 'ₐ', 'e': 'ₑ', 'h': 'ₕ', 'i': 'ᵢ', 'j': 'ⱼ',
    'k': 'ₖ', 'l': 'ₗ', 'm': 'ₘ', 'n': 'ₙ', 'o': 'ₒ',
    'p': 'ₚ', 'r': 'ᵣ', 's': 'ₛ', 't': 'ₜ', 'u': 'ᵤ',
    'v': 'ᵥ', 'x': 'ₓ'
}

def convert_to_superscript(text: str) -> str:
    return "".join(SUPERSCRIPT_MAP.get(ch, ch) for ch in text)

def convert_to_subscript(text: str) -> str:
    return "".join(SUBSCRIPT_MAP.get(ch, ch) for ch in text)

# ==============================================================================
# 2. 默认 32 个精选单页符号排布 (4行 x 8列) 与配置管理
# ==============================================================================
CONFIG_FILE_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "symbols_config.json")

DEFAULT_SINGLE_PAGE_CONFIG = [
    [
        [{"disp": "“ ”", "out": "“”", "offset": 1}, {"disp": "‘ ’", "out": "‘’", "offset": 1}, {"disp": "《》", "out": "《》", "offset": 1}, {"disp": "【】", "out": "【】", "offset": 1}, {"disp": "—", "out": "—"}, {"disp": "•", "out": "•"}, {"disp": "§", "out": "§"}, {"disp": "℃", "out": "℃"}],
        [{"disp": "→", "out": "→"}, {"disp": "←", "out": "←"}, {"disp": "↑", "out": "↑"}, {"disp": "↓", "out": "↓"}, {"disp": "↔", "out": "↔"}, {"disp": "⇒", "out": "⇒"}, {"disp": "⇐", "out": "⇐"}, {"disp": "►", "out": "►"}],
        [{"disp": "✓", "out": "✓"}, {"disp": "✗", "out": "✗"}, {"disp": "±", "out": "±"}, {"disp": "×", "out": "×"}, {"disp": "÷", "out": "÷"}, {"disp": "≠", "out": "≠"}, {"disp": "≈", "out": "≈"}, {"disp": "°", "out": "°"}],
        [{"disp": "≤", "out": "≤"}, {"disp": "≥", "out": "≥"}, {"disp": "√", "out": "√"}, {"disp": "²", "out": "²"}, {"disp": "³", "out": "³"}, {"disp": "ⁿ", "out": "ⁿ"}, {"disp": "xⁿ", "act": "custom_super"}, {"disp": "xₙ", "act": "custom_sub"}]
    ]
]

def load_pages_config():
    if os.path.exists(CONFIG_FILE_PATH):
        try:
            with open(CONFIG_FILE_PATH, "r", encoding="utf-8") as f:
                data = json.load(f)
                if isinstance(data, list) and len(data) == 1 and len(data[0]) == 4 and len(data[0][0]) == 8:
                    return data
        except Exception:
            pass
    save_pages_config(DEFAULT_SINGLE_PAGE_CONFIG)
    return DEFAULT_SINGLE_PAGE_CONFIG

def save_pages_config(config_data):
    try:
        with open(CONFIG_FILE_PATH, "w", encoding="utf-8") as f:
            json.dump(config_data, f, ensure_ascii=False, indent=2)
    except Exception:
        pass

COLUMN_COLORS = [
    "#E65100",  # 列 0: 暖阳琥珀橙
    "#E91E63",  # 列 1: 珊瑚粉红
    "#8E24AA",  # 列 2: 晶石紫晶
    "#0288D1",  # 列 3: 电光天青
    "#00897B",  # 列 4: 冰透翡翠
    "#F57C00",  # 列 5: 耀金琥珀
    "#D81B60",  # 列 6: 玫瑰晶红
    "#0097A7"   # 列 7: 孔雀深青
]

# ==============================================================================
# 3. Windows 底层 API 严格 64 位类型绑定与穿透激活引擎
# ==============================================================================
user32 = ctypes.WinDLL("user32", use_last_error=True)
kernel32 = ctypes.WinDLL("kernel32", use_last_error=True)

LRESULT = ctypes.c_ssize_t
ULONG_PTR = ctypes.c_size_t

class GUITHREADINFO(ctypes.Structure):
    _fields_ = [
        ("cbSize", wintypes.DWORD),
        ("flags", wintypes.DWORD),
        ("hwndActive", wintypes.HWND),
        ("hwndFocus", wintypes.HWND),
        ("hwndCapture", wintypes.HWND),
        ("hwndMenuOwner", wintypes.HWND),
        ("hwndMoveSize", wintypes.HWND),
        ("hwndCaret", wintypes.HWND),
        ("rcCaret", wintypes.RECT)
    ]

class MOUSEINPUT(ctypes.Structure):
    _fields_ = [
        ("dx", wintypes.LONG),
        ("dy", wintypes.LONG),
        ("mouseData", wintypes.DWORD),
        ("dwFlags", wintypes.DWORD),
        ("time", wintypes.DWORD),
        ("dwExtraInfo", ULONG_PTR)
    ]

class KEYBDINPUT(ctypes.Structure):
    _fields_ = [
        ("wVk", wintypes.WORD),
        ("wScan", wintypes.WORD),
        ("dwFlags", wintypes.DWORD),
        ("time", wintypes.DWORD),
        ("dwExtraInfo", ULONG_PTR)
    ]

class HARDWAREINPUT(ctypes.Structure):
    _fields_ = [
        ("uMsg", wintypes.DWORD),
        ("wParamL", wintypes.WORD),
        ("wParamH", wintypes.WORD)
    ]

class INPUT_UNION(ctypes.Union):
    _fields_ = [
        ("mi", MOUSEINPUT),
        ("ki", KEYBDINPUT),
        ("hi", HARDWAREINPUT)
    ]

class INPUT(ctypes.Structure):
    _fields_ = [
        ("type", wintypes.DWORD),
        ("u", INPUT_UNION)
    ]

class KBDLLHOOKSTRUCT(ctypes.Structure):
    _fields_ = [
        ("vkCode", wintypes.DWORD),
        ("scanCode", wintypes.DWORD),
        ("flags", wintypes.DWORD),
        ("time", wintypes.DWORD),
        ("dwExtraInfo", ULONG_PTR)
    ]

INPUT_KEYBOARD = 1
KEYEVENTF_KEYUP = 0x0002
KEYEVENTF_UNICODE = 0x0004
VK_LEFT = 0x25

WH_KEYBOARD_LL = 13
WM_KEYDOWN = 0x0100
WM_KEYUP = 0x0101
WM_SYSKEYDOWN = 0x0104
WM_SYSKEYUP = 0x0105
WM_QUIT = 0x0012
WM_CLOSE = 0x0010

HOOKPROC = ctypes.WINFUNCTYPE(LRESULT, ctypes.c_int, wintypes.WPARAM, wintypes.LPARAM)

# Kernel32 64-bit safe prototypes
kernel32.GetModuleHandleW.argtypes = [wintypes.LPCWSTR]
kernel32.GetModuleHandleW.restype = wintypes.HMODULE
kernel32.GetCurrentThreadId.argtypes = []
kernel32.GetCurrentThreadId.restype = wintypes.DWORD
kernel32.CreateMutexW.argtypes = [wintypes.LPVOID, wintypes.BOOL, wintypes.LPCWSTR]
kernel32.CreateMutexW.restype = wintypes.HANDLE
kernel32.CloseHandle.argtypes = [wintypes.HANDLE]
kernel32.CloseHandle.restype = wintypes.BOOL

# User32 64-bit safe prototypes
user32.SendInput.argtypes = [wintypes.UINT, ctypes.POINTER(INPUT), ctypes.c_int]
user32.SendInput.restype = wintypes.UINT
user32.CallNextHookEx.argtypes = [wintypes.HHOOK, ctypes.c_int, wintypes.WPARAM, wintypes.LPARAM]
user32.CallNextHookEx.restype = LRESULT
user32.SetWindowsHookExW.argtypes = [ctypes.c_int, HOOKPROC, wintypes.HINSTANCE, wintypes.DWORD]
user32.SetWindowsHookExW.restype = wintypes.HHOOK
user32.UnhookWindowsHookEx.argtypes = [wintypes.HHOOK]
user32.UnhookWindowsHookEx.restype = wintypes.BOOL
user32.GetMessageW.argtypes = [ctypes.POINTER(wintypes.MSG), wintypes.HWND, wintypes.UINT, wintypes.UINT]
user32.GetMessageW.restype = wintypes.BOOL
user32.TranslateMessage.argtypes = [ctypes.POINTER(wintypes.MSG)]
user32.TranslateMessage.restype = wintypes.BOOL
user32.DispatchMessageW.argtypes = [ctypes.POINTER(wintypes.MSG)]
user32.DispatchMessageW.restype = LRESULT
user32.PostThreadMessageW.argtypes = [wintypes.DWORD, wintypes.UINT, wintypes.WPARAM, wintypes.LPARAM]
user32.PostThreadMessageW.restype = wintypes.BOOL
user32.GetForegroundWindow.argtypes = []
user32.GetForegroundWindow.restype = wintypes.HWND
user32.IsWindow.argtypes = [wintypes.HWND]
user32.IsWindow.restype = wintypes.BOOL
user32.SetForegroundWindow.argtypes = [wintypes.HWND]
user32.SetForegroundWindow.restype = wintypes.BOOL
user32.BringWindowToTop.argtypes = [wintypes.HWND]
user32.BringWindowToTop.restype = wintypes.BOOL
user32.GetWindowThreadProcessId.argtypes = [wintypes.HWND, ctypes.POINTER(wintypes.DWORD)]
user32.GetWindowThreadProcessId.restype = wintypes.DWORD
user32.AttachThreadInput.argtypes = [wintypes.DWORD, wintypes.DWORD, wintypes.BOOL]
user32.AttachThreadInput.restype = wintypes.BOOL
user32.GetGUIThreadInfo.argtypes = [wintypes.DWORD, ctypes.POINTER(GUITHREADINFO)]
user32.GetGUIThreadInfo.restype = wintypes.BOOL
user32.ClientToScreen.argtypes = [wintypes.HWND, ctypes.POINTER(wintypes.POINT)]
user32.ClientToScreen.restype = wintypes.BOOL
user32.GetCursorPos.argtypes = [ctypes.POINTER(wintypes.POINT)]
user32.GetCursorPos.restype = wintypes.BOOL
user32.GetParent.argtypes = [wintypes.HWND]
user32.GetParent.restype = wintypes.HWND
user32.GetWindowLongW.argtypes = [wintypes.HWND, ctypes.c_int]
user32.GetWindowLongW.restype = wintypes.LONG
user32.SetWindowLongW.argtypes = [wintypes.HWND, ctypes.c_int, wintypes.LONG]
user32.SetWindowLongW.restype = wintypes.LONG
user32.FindWindowW.argtypes = [wintypes.LPCWSTR, wintypes.LPCWSTR]
user32.FindWindowW.restype = wintypes.HWND
user32.PostMessageW.argtypes = [wintypes.HWND, wintypes.UINT, wintypes.WPARAM, wintypes.LPARAM]
user32.PostMessageW.restype = wintypes.BOOL

WINDOW_TITLE = "RaymondSymbolPalette"
MUTEX_NAME = "Local\\Raymond_SymbolPalette_SingleInstance_Mutex"
g_instance_mutex = None

def acquire_single_instance_and_close_previous():
    """清理可能残留的旧符号面板实例并建立单实例互斥锁，防止钩子冲突"""
    global g_instance_mutex
    old_hwnd = user32.FindWindowW(None, WINDOW_TITLE)
    if old_hwnd and user32.IsWindow(old_hwnd):
        user32.PostMessageW(old_hwnd, WM_CLOSE, 0, 0)
        time.sleep(0.04)

    g_instance_mutex = kernel32.CreateMutexW(None, True, MUTEX_NAME)

def release_single_instance_mutex():
    global g_instance_mutex
    if g_instance_mutex:
        try:
            kernel32.CloseHandle(g_instance_mutex)
        except Exception:
            pass
        g_instance_mutex = None

atexit.register(release_single_instance_mutex)

def focus_target_window(target_hwnd: int):
    if not target_hwnd or not user32.IsWindow(target_hwnd):
        return
    fg = user32.GetForegroundWindow()
    if fg == target_hwnd:
        return

    cur_tid = kernel32.GetCurrentThreadId()
    fg_tid = user32.GetWindowThreadProcessId(fg, None) if fg else 0
    tgt_tid = user32.GetWindowThreadProcessId(target_hwnd, None)

    attached_fg = False
    attached_tgt = False
    try:
        if fg_tid and fg_tid != cur_tid:
            attached_fg = bool(user32.AttachThreadInput(cur_tid, fg_tid, True))
        if tgt_tid and tgt_tid != cur_tid:
            attached_tgt = bool(user32.AttachThreadInput(cur_tid, tgt_tid, True))

        user32.BringWindowToTop(target_hwnd)
        user32.SetForegroundWindow(target_hwnd)
    finally:
        if attached_fg:
            user32.AttachThreadInput(cur_tid, fg_tid, False)
        if attached_tgt:
            user32.AttachThreadInput(cur_tid, tgt_tid, False)

def send_text_and_offset(text_to_send: str, target_hwnd: int, cursor_offset: int = 0):
    if not text_to_send:
        return

    if target_hwnd and user32.GetForegroundWindow() != target_hwnd and user32.IsWindow(target_hwnd):
        focus_target_window(target_hwnd)
        time.sleep(0.025)

    # 1. 注入 Unicode 字符串
    inputs_list = []
    for ch in text_to_send:
        code = ord(ch)
        inp_down = INPUT(type=INPUT_KEYBOARD)
        inp_down.u.ki = KEYBDINPUT(wVk=0, wScan=code, dwFlags=KEYEVENTF_UNICODE, time=0, dwExtraInfo=0)
        inp_up = INPUT(type=INPUT_KEYBOARD)
        inp_up.u.ki = KEYBDINPUT(wVk=0, wScan=code, dwFlags=KEYEVENTF_UNICODE | KEYEVENTF_KEYUP, time=0, dwExtraInfo=0)
        inputs_list.extend([inp_down, inp_up])

    c_inputs = (INPUT * len(inputs_list))(*inputs_list)
    user32.SendInput(len(inputs_list), c_inputs, ctypes.sizeof(INPUT))

    # 2. 成对符号回退光标（左退格）
    if cursor_offset > 0:
        time.sleep(0.02)
        left_inputs = []
        for _ in range(cursor_offset):
            k_down = INPUT(type=INPUT_KEYBOARD)
            k_down.u.ki = KEYBDINPUT(wVk=VK_LEFT, wScan=0, dwFlags=0, time=0, dwExtraInfo=0)
            k_up = INPUT(type=INPUT_KEYBOARD)
            k_up.u.ki = KEYBDINPUT(wVk=VK_LEFT, wScan=0, dwFlags=KEYEVENTF_KEYUP, time=0, dwExtraInfo=0)
            left_inputs.extend([k_down, k_up])

        c_left = (INPUT * len(left_inputs))(*left_inputs)
        user32.SendInput(len(left_inputs), c_left, ctypes.sizeof(INPUT))

def get_caret_anchor() -> tuple:
    fg_hwnd = user32.GetForegroundWindow()
    try:
        gui_info = GUITHREADINFO()
        gui_info.cbSize = ctypes.sizeof(GUITHREADINFO)
        fg_thread = user32.GetWindowThreadProcessId(fg_hwnd, None)

        if fg_thread and user32.GetGUIThreadInfo(fg_thread, ctypes.byref(gui_info)):
            if gui_info.hwndCaret:
                pt = wintypes.POINT(gui_info.rcCaret.left, gui_info.rcCaret.bottom + 4)
                user32.ClientToScreen(gui_info.hwndCaret, ctypes.byref(pt))
                if pt.x > 0 or pt.y > 0:
                    return pt.x, pt.y, fg_hwnd
    except Exception:
        pass

    pt_cursor = wintypes.POINT()
    user32.GetCursorPos(ctypes.byref(pt_cursor))
    return pt_cursor.x + 14, pt_cursor.y + 18, fg_hwnd

# ==============================================================================
# 4. 独立低级键盘钩子线程 (彻底隔离 UI 渲染延迟，杜绝 Windows 超时摘除钩子)
# ==============================================================================
g_hook_capture_grid = False
g_hook_event_queue = queue.SimpleQueue()
g_swallowed_vks = set()

INTERCEPT_VKS = {
    0x1B: "esc",    # Escape
    0x0D: "enter",  # Return
    0x20: "space",  # Space
    0x26: "up",     # Up
    0x28: "down",   # Down
    0x25: "left",   # Left
    0x27: "right",  # Right
}

def _low_level_keyboard_proc(nCode, wParam, lParam):
    global g_hook_capture_grid, g_swallowed_vks
    if nCode >= 0:
        kb = KBDLLHOOKSTRUCT.from_address(lParam)
        vk = kb.vkCode

        if vk in INTERCEPT_VKS:
            if wParam in (WM_KEYDOWN, WM_SYSKEYDOWN):
                if g_hook_capture_grid:
                    g_swallowed_vks.add(vk)
                    g_hook_event_queue.put(INTERCEPT_VKS[vk])
                    return 1
            elif wParam in (WM_KEYUP, WM_SYSKEYUP):
                if vk in g_swallowed_vks:
                    g_swallowed_vks.discard(vk)
                    return 1

    return user32.CallNextHookEx(None, nCode, wParam, lParam)

# 保持全局强引用防止 C 回调函数被 Python GC 回收
HOOK_PROC_DELEGATE = HOOKPROC(_low_level_keyboard_proc)

class KeyboardHookWorker:
    def __init__(self):
        self.thread = None
        self.thread_id = 0
        self.hook_handle = None
        self._ready_event = threading.Event()

    def start(self):
        if self.thread and self.thread.is_alive():
            return
        self._ready_event.clear()
        self.thread = threading.Thread(target=self._run_loop, name="SymbolHookThread", daemon=True)
        self.thread.start()
        self._ready_event.wait(timeout=0.5)

    def _run_loop(self):
        self.thread_id = kernel32.GetCurrentThreadId()
        # 对于 WH_KEYBOARD_LL (dwThreadId=0)，hMod 传入 None 最安全且完全免疫 ASLR 基址问题
        self.hook_handle = user32.SetWindowsHookExW(WH_KEYBOARD_LL, HOOK_PROC_DELEGATE, None, 0)
        if not self.hook_handle:
            h_mod = kernel32.GetModuleHandleW(None)
            self.hook_handle = user32.SetWindowsHookExW(WH_KEYBOARD_LL, HOOK_PROC_DELEGATE, h_mod, 0)

        self._ready_event.set()
        if not self.hook_handle:
            return

        msg = wintypes.MSG()
        try:
            while user32.GetMessageW(ctypes.byref(msg), None, 0, 0) > 0:
                user32.TranslateMessage(ctypes.byref(msg))
                user32.DispatchMessageW(ctypes.byref(msg))
        finally:
            if self.hook_handle:
                user32.UnhookWindowsHookEx(self.hook_handle)
                self.hook_handle = None

    def stop(self):
        global g_hook_capture_grid
        g_hook_capture_grid = False
        if self.thread_id:
            try:
                user32.PostThreadMessageW(self.thread_id, WM_QUIT, 0, 0)
            except Exception:
                pass
            self.thread_id = 0

# ==============================================================================
# 5. 亮色亚克力水晶单页面板管理器
# ==============================================================================
class SymbolPaletteApp:
    def __init__(self, target_hwnd: int = 0, caret_x=None, caret_y=None):
        global g_hook_capture_grid

        try:
            ctypes.windll.shcore.SetProcessDpiAwareness(1)
        except Exception:
            pass

        self.root = tk.Tk()
        self.root.title(WINDOW_TITLE)
        self.root.overrideredirect(True)
        self.root.attributes("-topmost", True)
        self.root.attributes("-alpha", 0.94)
        self.root.protocol("WM_DELETE_WINDOW", self.safe_destroy)

        self.pages_config = load_pages_config()
        self.current_page = 0
        self.selected_row = 0
        self.selected_col = 0
        self.mode = "grid"             # "grid", "custom_script", "edit_mode", "closing"
        self.script_target = "super"

        self.swap_source = None
        self.editing_slot = None
        self._destroyed = False

        # 4行 x 8列 几何尺寸
        self.cell_w = 46
        self.cell_h = 40
        self.spacing = 6
        self.pad_x = 14
        self.pad_top = 44
        self.pad_bottom = 28

        self.grid_rows = 4
        self.grid_cols = 8

        self.win_w = self.pad_x * 2 + (self.grid_cols * self.cell_w) + ((self.grid_cols - 1) * self.spacing)
        self.win_h = self.pad_top + self.pad_bottom + (self.grid_rows * self.cell_h) + ((self.grid_rows - 1) * self.spacing)

        # 捕获启动时的真实目标输入窗口与锚点坐标
        detected_x, detected_y, detected_hwnd = get_caret_anchor()
        self.target_hwnd = target_hwnd if (target_hwnd and user32.IsWindow(target_hwnd)) else detected_hwnd
        anchor_x = caret_x if caret_x is not None else detected_x
        anchor_y = caret_y if caret_y is not None else detected_y

        screen_w = self.root.winfo_screenwidth()
        screen_h = self.root.winfo_screenheight()

        pos_x = anchor_x
        pos_y = anchor_y
        if pos_x + self.win_w > screen_w - 12:
            pos_x = screen_w - self.win_w - 12
        if pos_x < 12:
            pos_x = 12

        if pos_y + self.win_h > screen_h - 12:
            pos_y = anchor_y - self.win_h - 26
        if pos_y < 12:
            pos_y = 12

        self.root.geometry(f"{self.win_w}x{self.win_h}+{pos_x}+{pos_y}")
        self.root.configure(bg="#F1F3F9")

        # 设置 WS_EX_NOACTIVATE 避免点击抢占输入框焦点
        self.apply_no_activate()

        self.canvas = tk.Canvas(
            self.root,
            width=self.win_w,
            height=self.win_h,
            bg="#F1F3F9",
            highlightthickness=0
        )
        self.canvas.pack(fill="both", expand=True)

        # 字体
        self.font_btn = tkFont.Font(family="Segoe UI", size=8, weight="bold")
        self.font_title = tkFont.Font(family="Segoe UI", size=9, weight="bold")
        self.font_symbol = tkFont.Font(family="Segoe UI Symbol", size=14, weight="bold")
        self.font_symbol_pair = tkFont.Font(family="Segoe UI Symbol", size=10, weight="bold")
        self.font_symbol_sel = tkFont.Font(family="Segoe UI Symbol", size=15, weight="bold")
        self.font_tip = tkFont.Font(family="Segoe UI", size=8)

        # 自定义角标输入框
        self.entry_var = tk.StringVar()
        self.entry_var.trace_add("write", self.on_custom_input_change)
        self.custom_entry = tk.Entry(
            self.root,
            textvariable=self.entry_var,
            font=("Segoe UI", 12, "bold"),
            justify="center",
            bg="#FFFFFF",
            fg="#1E293B",
            relief="solid",
            bd=1,
            highlightcolor="#0288D1",
            highlightthickness=2
        )
        self.custom_entry.bind("<Return>", lambda e: self.commit_selection())
        self.custom_entry.bind("<Escape>", lambda e: self.exit_custom_mode())

        # 详细修改卡片
        self.edit_frame = tk.Frame(self.root, bg="#FFFFFF", bd=1, relief="solid", highlightthickness=1, highlightbackground="#0288D1")
        self.init_edit_frame_widgets()

        # 事件监听
        self.root.bind("<Key>", self.on_key_press)
        self.canvas.bind("<Motion>", self.on_mouse_move)
        self.canvas.bind("<Button-1>", self.on_mouse_click)
        self.canvas.bind("<Button-3>", self.on_mouse_right_click)

        # 启动独立后台钩子线程并激活 grid 拦截
        self.hook_worker = KeyboardHookWorker()
        self.hook_worker.start()
        g_hook_capture_grid = True
        atexit.register(self.hook_worker.stop)

        # 10ms 高频轮询无锁按键事件队列
        self.root.after(10, self.poll_hook_queue)

        # 10秒无操作自毁定时器
        self.auto_close_id = self.root.after(10000, self.safe_destroy)

        self.render()

    def apply_no_activate(self):
        self.root.update_idletasks()
        hwnd = user32.GetParent(self.root.winfo_id())
        if not hwnd:
            hwnd = self.root.winfo_id()
        self.panel_hwnd = hwnd
        GWL_EXSTYLE = -20
        WS_EX_NOACTIVATE = 0x08000000
        WS_EX_TOPMOST = 0x00000008
        WS_EX_TOOLWINDOW = 0x00000080
        style = user32.GetWindowLongW(hwnd, GWL_EXSTYLE)
        user32.SetWindowLongW(hwnd, GWL_EXSTYLE, style | WS_EX_NOACTIVATE | WS_EX_TOPMOST | WS_EX_TOOLWINDOW)

    def set_hook_enabled(self, enabled: bool):
        global g_hook_capture_grid
        g_hook_capture_grid = enabled

    def poll_hook_queue(self):
        if self._destroyed:
            return
        try:
            while True:
                action = g_hook_event_queue.get_nowait()
                if self.mode != "grid":
                    continue
                if action == "esc":
                    self.safe_destroy()
                    return
                elif action in ("enter", "space"):
                    self.commit_selection()
                    return
                elif action == "up":
                    self.move_selection(-1, 0)
                elif action == "down":
                    self.move_selection(1, 0)
                elif action == "left":
                    self.move_selection(0, -1)
                elif action == "right":
                    self.move_selection(0, 1)
        except queue.Empty:
            pass

        if not self._destroyed:
            self.root.after(10, self.poll_hook_queue)

    def reset_timer(self):
        if self.mode in ("edit_mode", "closing") or self._destroyed:
            return
        if self.auto_close_id:
            try:
                self.root.after_cancel(self.auto_close_id)
            except Exception:
                pass
        self.auto_close_id = self.root.after(10000, self.safe_destroy)

    def safe_destroy(self):
        if self._destroyed:
            return
        self._destroyed = True
        self.mode = "closing"
        self.set_hook_enabled(False)
        if getattr(self, "hook_worker", None):
            self.hook_worker.stop()
        release_single_instance_mutex()
        try:
            self.root.destroy()
        except Exception:
            pass

    def move_selection(self, dr, dc):
        if self.mode != "grid":
            return
        self.reset_timer()
        self.selected_row = (self.selected_row + dr) % self.grid_rows
        self.selected_col = (self.selected_col + dc) % self.grid_cols
        self.render()

    def init_edit_frame_widgets(self):
        title_lbl = tk.Label(self.edit_frame, text="Customize Symbol", font=("Segoe UI", 9, "bold"), bg="#FFFFFF", fg="#1E293B")
        title_lbl.pack(pady=(6, 4))

        form_frame = tk.Frame(self.edit_frame, bg="#FFFFFF")
        form_frame.pack(padx=10, pady=2)

        tk.Label(form_frame, text="Display Name:", font=("Segoe UI", 8), bg="#FFFFFF", fg="#64748B").grid(row=0, column=0, sticky="w", pady=2)
        self.edit_disp_entry = tk.Entry(form_frame, font=("Segoe UI", 9), width=14, bd=1, relief="solid")
        self.edit_disp_entry.grid(row=0, column=1, pady=2, padx=(4, 0))

        tk.Label(form_frame, text="Output Text:", font=("Segoe UI", 8), bg="#FFFFFF", fg="#64748B").grid(row=1, column=0, sticky="w", pady=2)
        self.edit_out_entry = tk.Entry(form_frame, font=("Segoe UI", 9), width=14, bd=1, relief="solid")
        self.edit_out_entry.grid(row=1, column=1, pady=2, padx=(4, 0))

        tk.Label(form_frame, text="Cursor Offset:", font=("Segoe UI", 8), bg="#FFFFFF", fg="#64748B").grid(row=2, column=0, sticky="w", pady=2)
        self.edit_offset_entry = tk.Entry(form_frame, font=("Segoe UI", 9), width=14, bd=1, relief="solid")
        self.edit_offset_entry.grid(row=2, column=1, pady=2, padx=(4, 0))

        btn_box = tk.Frame(self.edit_frame, bg="#FFFFFF")
        btn_box.pack(pady=(6, 8))

        save_btn = tk.Button(btn_box, text="Save", font=("Segoe UI", 8, "bold"), bg="#0288D1", fg="#FFFFFF", relief="flat", padx=10, command=self.save_slot_edit)
        save_btn.pack(side="left", padx=4)

        cancel_btn = tk.Button(btn_box, text="Cancel", font=("Segoe UI", 8), bg="#E2E8F0", fg="#475569", relief="flat", padx=8, command=self.close_slot_edit)
        cancel_btn.pack(side="left", padx=4)

    def draw_round_rect(self, x1, y1, x2, y2, radius=10, **kwargs):
        points = [
            x1 + radius, y1,
            x2 - radius, y1,
            x2, y1,
            x2, y1 + radius,
            x2, y2 - radius,
            x2, y2,
            x2 - radius, y2,
            x1 + radius, y2,
            x1, y2,
            x1, y2 - radius,
            x1, y1 + radius,
            x1, y1
        ]
        return self.canvas.create_polygon(points, smooth=True, **kwargs)

    def render(self):
        if self._destroyed:
            return
        self.canvas.delete("all")
        w, h = self.win_w, self.win_h

        # 1. 冰晶浅色亚克力底板
        self.draw_round_rect(2, 2, w - 2, h - 2, radius=16, fill="#FBFBFE", outline="#DCE2EE", width=1.5)

        # 2. 顶部棱镜折射渐变光条
        seg = (w - 48) / 3
        x_start = 24
        self.canvas.create_line(x_start, 2, x_start + seg, 2, fill="#FFA726", width=2)
        self.canvas.create_line(x_start + seg, 2, x_start + seg * 2, 2, fill="#FF4081", width=2)
        self.canvas.create_line(x_start + seg * 2, 2, x_start + seg * 3, 2, fill="#00E5FF", width=2)

        if self.mode == "custom_script":
            self.render_custom_mode()
        else:
            self.render_grid_mode()

    def render_grid_mode(self):
        w, h = self.win_w, self.win_h
        self.custom_entry.place_forget()

        if self.mode == "edit_mode":
            self.draw_round_rect(12, 13, 62, 31, radius=5, fill="#E0F2FE", outline="#0288D1", width=1)
            self.canvas.create_text(37, 22, text="✓ Done", font=self.font_btn, fill="#0288D1")

            self.draw_round_rect(68, 13, 114, 31, radius=5, fill="#F1F5F9", outline="#CBD5E1", width=1)
            self.canvas.create_text(91, 22, text="+ Add", font=self.font_btn, fill="#475569")

            self.canvas.create_text(122, 22, text="Edit Mode", font=self.font_title, fill="#E65100", anchor="w")
        else:
            self.draw_round_rect(12, 13, 60, 31, radius=5, fill="#F1F5F9", outline="#CBD5E1", width=1)
            self.canvas.create_text(36, 22, text="⚙ Edit", font=self.font_btn, fill="#64748B")

            self.canvas.create_text(68, 22, text="Symbol Palette", font=self.font_title, fill="#374151", anchor="w")

        page_items = self.pages_config[0]

        for r in range(self.grid_rows):
            for c in range(self.grid_cols):
                item = page_items[r][c]
                disp_text = item["disp"]
                cx = self.pad_x + c * (self.cell_w + self.spacing)
                cy = self.pad_top + r * (self.cell_h + self.spacing)

                is_cursor_selected = (r == self.selected_row and c == self.selected_col)
                is_swap_source = (self.swap_source == (r, c))
                col_accent = COLUMN_COLORS[c % len(COLUMN_COLORS)]

                font_to_use = self.font_symbol_pair if len(disp_text) > 1 else self.font_symbol
                if is_cursor_selected:
                    font_to_use = self.font_symbol_sel

                if is_swap_source:
                    self.draw_round_rect(
                        cx, cy, cx + self.cell_w, cy + self.cell_h,
                        radius=8,
                        fill="#FCE4EC",
                        outline="#E91E63",
                        width=2.5
                    )
                    self.canvas.create_text(
                        cx + self.cell_w // 2, cy + self.cell_h // 2,
                        text=disp_text,
                        font=font_to_use,
                        fill="#E91E63"
                    )
                elif is_cursor_selected:
                    self.draw_round_rect(
                        cx, cy, cx + self.cell_w, cy + self.cell_h,
                        radius=8,
                        fill="#FFF3E0",
                        outline=col_accent,
                        width=2.5
                    )
                    self.canvas.create_text(
                        cx + self.cell_w // 2, cy + self.cell_h // 2,
                        text=disp_text,
                        font=font_to_use,
                        fill=col_accent
                    )
                else:
                    self.draw_round_rect(
                        cx, cy, cx + self.cell_w, cy + self.cell_h,
                        radius=8,
                        fill="#EEF2F6",
                        outline="#E2E8F0",
                        width=1
                    )
                    self.canvas.create_text(
                        cx + self.cell_w // 2, cy + self.cell_h // 2,
                        text=disp_text,
                        font=font_to_use,
                        fill=col_accent
                    )

        if self.mode == "edit_mode":
            bottom_hint = "Click 2 to Swap | Right-Click to Edit | '+ Add' Top"
        else:
            bottom_hint = "Enter / Space Confirm  |  Click to Send  |  10s Auto Close"

        self.canvas.create_text(
            w // 2, h - 14,
            text=bottom_hint,
            font=self.font_tip,
            fill="#94A3B8",
            anchor="center"
        )

    def render_custom_mode(self):
        w, h = self.win_w, self.win_h
        title_text = "Custom Superscript (xⁿ)" if self.script_target == "super" else "Custom Subscript (xₙ)"
        accent_color = "#E65100" if self.script_target == "super" else "#00897B"

        self.canvas.create_text(
            self.pad_x + 4, 22,
            text=title_text,
            font=self.font_title,
            fill=accent_color,
            anchor="w"
        )

        self.canvas.create_text(
            w // 2, 54,
            text="Type characters below (e.g. 2, 3, +, -, n):",
            font=self.font_tip,
            fill="#64748B",
            anchor="center"
        )

        entry_w = 170
        entry_h = 30
        self.custom_entry.place(x=(w - entry_w) // 2, y=72, width=entry_w, height=entry_h)
        focus_target_window(self.panel_hwnd)
        self.custom_entry.focus_set()

        raw_val = self.entry_var.get()
        converted = convert_to_superscript(raw_val) if self.script_target == "super" else convert_to_subscript(raw_val)
        preview_text = converted if converted else "(empty)"

        self.draw_round_rect(
            (w - 200) // 2, 118, (w + 200) // 2, 170,
            radius=9, fill="#EEF2F6", outline="#CBD5E1", width=1
        )
        self.canvas.create_text(
            w // 2, 132,
            text="Real-time Preview",
            font=self.font_tip,
            fill="#94A3B8",
            anchor="center"
        )
        self.canvas.create_text(
            w // 2, 154,
            text=preview_text,
            font=("Segoe UI Symbol", 16, "bold"),
            fill=accent_color,
            anchor="center"
        )

        self.canvas.create_text(
            w // 2, h - 14,
            text="Enter Send  |  Esc Cancel",
            font=self.font_tip,
            fill="#94A3B8",
            anchor="center"
        )

    def on_custom_input_change(self, *args):
        self.reset_timer()
        if self.mode == "custom_script":
            self.render()

    def enter_custom_mode(self, target_type: str):
        self.mode = "custom_script"
        self.set_hook_enabled(False)
        self.script_target = target_type
        self.entry_var.set("")
        self.render()

    def exit_custom_mode(self):
        self.mode = "grid"
        self.set_hook_enabled(True)
        self.reset_timer()
        self.render()

    def toggle_edit_mode(self):
        if self.mode == "edit_mode":
            self.mode = "grid"
            self.set_hook_enabled(True)
            self.swap_source = None
            self.close_slot_edit()
            self.reset_timer()
        else:
            self.mode = "edit_mode"
            self.set_hook_enabled(False)
            self.swap_source = None
            if self.auto_close_id:
                try:
                    self.root.after_cancel(self.auto_close_id)
                except Exception:
                    pass
        self.render()

    def open_slot_edit(self, r, c):
        self.editing_slot = (r, c)
        item = self.pages_config[0][r][c]

        self.edit_disp_entry.delete(0, tk.END)
        self.edit_disp_entry.insert(0, item.get("disp", ""))

        self.edit_out_entry.delete(0, tk.END)
        self.edit_out_entry.insert(0, item.get("out", item.get("disp", "")))

        self.edit_offset_entry.delete(0, tk.END)
        self.edit_offset_entry.insert(0, str(item.get("offset", 0)))

        frame_w = 210
        frame_h = 138
        self.edit_frame.place(x=(self.win_w - frame_w) // 2, y=(self.win_h - frame_h) // 2, width=frame_w, height=frame_h)
        focus_target_window(self.panel_hwnd)
        self.edit_disp_entry.focus_set()

    def close_slot_edit(self):
        self.edit_frame.place_forget()
        self.editing_slot = None

    def save_slot_edit(self):
        if not self.editing_slot:
            return
        r, c = self.editing_slot
        disp = self.edit_disp_entry.get().strip()
        out = self.edit_out_entry.get().strip()
        try:
            offset = int(self.edit_offset_entry.get().strip())
        except Exception:
            offset = 0

        if disp:
            self.pages_config[0][r][c] = {
                "disp": disp,
                "out": out if out else disp,
                "offset": offset
            }
            save_pages_config(self.pages_config)

        self.close_slot_edit()
        self.render()

    def commit_selection(self):
        if self.mode == "closing" or self._destroyed:
            return

        saved_hwnd = self.target_hwnd

        if self.mode == "custom_script":
            self.mode = "closing"
            self.set_hook_enabled(False)
            raw_val = self.entry_var.get()
            converted = convert_to_superscript(raw_val) if self.script_target == "super" else convert_to_subscript(raw_val)
            self.root.withdraw()
            self.root.update()
            if converted:
                send_text_and_offset(converted, saved_hwnd, 0)
            self.safe_destroy()
            return

        item = self.pages_config[0][self.selected_row][self.selected_col]
        if "act" in item:
            if item["act"] == "custom_super":
                self.enter_custom_mode("super")
                return
            elif item["act"] == "custom_sub":
                self.enter_custom_mode("sub")
                return

        self.mode = "closing"
        self.set_hook_enabled(False)
        out_text = item["out"]
        offset = item.get("offset", 0)

        self.root.withdraw()
        self.root.update()
        send_text_and_offset(out_text, saved_hwnd, offset)
        self.safe_destroy()

    def on_key_press(self, event):
        self.reset_timer()
        k = event.keysym

        if self.mode == "custom_script":
            if k == "Escape":
                self.exit_custom_mode()
                return
            elif k in ("Return", "KP_Enter"):
                self.commit_selection()
                return
            return

        if self.mode == "edit_mode":
            if k == "Escape":
                if self.edit_frame.winfo_ismapped():
                    self.close_slot_edit()
                else:
                    self.toggle_edit_mode()
                return

        if k == "Escape":
            self.safe_destroy()
            return
        elif k in ("Return", "KP_Enter", "space"):
            self.commit_selection()
            return
        elif k == "Up":
            self.move_selection(-1, 0)
        elif k == "Down":
            self.move_selection(1, 0)
        elif k == "Left":
            self.move_selection(0, -1)
        elif k == "Right":
            self.move_selection(0, 1)

    def on_mouse_move(self, event):
        self.reset_timer()
        if self.mode not in ("grid", "edit_mode"):
            return
        mx, my = event.x, event.y
        for r in range(self.grid_rows):
            for c in range(self.grid_cols):
                cx = self.pad_x + c * (self.cell_w + self.spacing)
                cy = self.pad_top + r * (self.cell_h + self.spacing)
                if cx <= mx <= cx + self.cell_w and cy <= my <= cy + self.cell_h:
                    if self.selected_row != r or self.selected_col != c:
                        self.selected_row = r
                        self.selected_col = c
                        self.render()
                    return

    def on_mouse_click(self, event):
        mx, my = event.x, event.y

        if 12 <= mx <= 62 and 13 <= my <= 31:
            self.toggle_edit_mode()
            return

        if self.mode == "edit_mode" and 68 <= mx <= 114 and 13 <= my <= 31:
            self.open_slot_edit(self.selected_row, self.selected_col)
            return

        for r in range(self.grid_rows):
            for c in range(self.grid_cols):
                cx = self.pad_x + c * (self.cell_w + self.spacing)
                cy = self.pad_top + r * (self.cell_h + self.spacing)
                if cx <= mx <= cx + self.cell_w and cy <= my <= cy + self.cell_h:
                    self.selected_row = r
                    self.selected_col = c

                    if self.mode == "edit_mode":
                        if self.swap_source is None:
                            self.swap_source = (r, c)
                        elif self.swap_source == (r, c):
                            self.swap_source = None
                        else:
                            sr, sc = self.swap_source
                            self.pages_config[0][sr][sc], self.pages_config[0][r][c] = (
                                self.pages_config[0][r][c],
                                self.pages_config[0][sr][sc]
                            )
                            save_pages_config(self.pages_config)
                            self.swap_source = None
                        self.render()
                        return

                    elif self.mode == "grid":
                        self.commit_selection()
                        return

    def on_mouse_right_click(self, event):
        if self.mode != "edit_mode":
            return
        mx, my = event.x, event.y
        for r in range(self.grid_rows):
            for c in range(self.grid_cols):
                cx = self.pad_x + c * (self.cell_w + self.spacing)
                cy = self.pad_top + r * (self.cell_h + self.spacing)
                if cx <= mx <= cx + self.cell_w and cy <= my <= cy + self.cell_h:
                    self.open_slot_edit(r, c)
                    return

    def run(self):
        self.root.mainloop()

# ==============================================================================
# 6. 启动入口
# ==============================================================================
if __name__ == "__main__":
    parser = argparse.ArgumentParser(add_help=False)
    parser.add_argument("--page", type=int, default=0)
    parser.add_argument("--target-hwnd", type=int, default=0)
    parser.add_argument("--caret-x", type=int, default=None)
    parser.add_argument("--caret-y", type=int, default=None)
    args, _ = parser.parse_known_args()

    acquire_single_instance_and_close_previous()
    app = SymbolPaletteApp(
        target_hwnd=args.target_hwnd,
        caret_x=args.caret_x,
        caret_y=args.caret_y
    )
    app.run()
````

---

### 52. `Z-Modules\symbol-input\symbols_config.json`

* **文件名**：`symbols_config.json`
* **相对路径**：`Z-Modules\symbol-input\symbols_config.json`
* **绝对路径**：`C:\Users\raymond\Desktop\Hotkey-R\Z-Modules\symbol-input\symbols_config.json`
* **文件类型**：JSON 配置文件 (`.json`)
* **代码行数**：146 行

````json
[
  [
    [
      {
        "disp": "，cn",
        "out": "，",
        "offset": 0
      },
      {
        "disp": "。cn",
        "out": "。",
        "offset": 0
      },
      {
        "disp": "、cn",
        "out": "、",
        "offset": 0
      },
      {
        "disp": "《》",
        "out": "《》",
        "offset": 1
      },
      {
        "disp": "—",
        "out": "—"
      },
      {
        "disp": "•",
        "out": "•"
      },
      {
        "disp": "≥",
        "out": "≥"
      },
      {
        "disp": "≤",
        "out": "≤"
      }
    ],
    [
      {
        "disp": "⇒",
        "out": "⇒"
      },
      {
        "disp": "⇐",
        "out": "⇐"
      },
      {
        "disp": "↔",
        "out": "↔"
      },
      {
        "disp": "←",
        "out": "←"
      },
      {
        "disp": "↑",
        "out": "↑"
      },
      {
        "disp": "↓",
        "out": "↓"
      },
      {
        "disp": "→",
        "out": "→"
      },
      {
        "disp": "℃",
        "out": "℃"
      }
    ],
    [
      {
        "disp": "xⁿ",
        "act": "custom_super"
      },
      {
        "disp": "xₙ",
        "act": "custom_sub"
      },
      {
        "disp": "ⁿ",
        "out": "ⁿ"
      },
      {
        "disp": "²",
        "out": "²"
      },
      {
        "disp": "³",
        "out": "³"
      },
      {
        "disp": "§",
        "out": "§"
      },
      {
        "disp": "✓",
        "out": "✓"
      },
      {
        "disp": "✗",
        "out": "✗"
      }
    ],
    [
      {
        "disp": "“ ”",
        "out": "“”",
        "offset": 1
      },
      {
        "disp": "‘ ’",
        "out": "‘’",
        "offset": 1
      },
      {
        "disp": "×",
        "out": "×"
      },
      {
        "disp": "±",
        "out": "±"
      },
      {
        "disp": "°",
        "out": "°"
      },
      {
        "disp": "√",
        "out": "√"
      },
      {
        "disp": "≈",
        "out": "≈"
      },
      {
        "disp": "≠",
        "out": "≠"
      }
    ]
  ]
]
````

---
