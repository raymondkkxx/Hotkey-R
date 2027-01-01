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

; --- F12：单击（鼠标在 Chrome 普通窗口 -> 开发者工具；其余位置 -> 任务管理器 ^+{Esc}）/ 快速 4 连击运行 start-with-windows.bat ---
$F12::HandleF12Key()

HandleF12Key(*) {
    global g_F12TapCount, g_F12TargetChromeHwnd

    ; 仅在首击瞬间锁定鼠标下方窗口，避免等待 300ms 连击判定期间鼠标移开导致误判
    if (g_F12TapCount == 0) {
        g_F12TargetChromeHwnd := GetNormalChromeWindowUnderMouse()
    }

    KeyWait("F12", "T2.0")

    g_F12TapCount++

    if (g_F12TapCount >= 4) {
        g_F12TapCount := 0
        g_F12TargetChromeHwnd := 0
        SetTimer(ProcessSingleF12, 0)
        RunStartWithWindowsBat()
        return
    }

    SetTimer(ProcessSingleF12, -300)
}

ProcessSingleF12() {
    global g_F12TapCount, g_F12TargetChromeHwnd
    tapCount := g_F12TapCount
    targetChromeHwnd := g_F12TargetChromeHwnd
    g_F12TapCount := 0
    g_F12TargetChromeHwnd := 0

    if (tapCount == 1) {
        if (targetChromeHwnd) {
            if WinExist("ahk_id " . targetChromeHwnd) {
                OpenChromeDevTools(targetChromeHwnd)
            }
        } else {
            Send("^+{Esc}")
        }
    }
}

GetNormalChromeWindowUnderMouse() {
    oldCoord := A_CoordModeMouse
    CoordMode("Mouse", "Screen")
    MouseGetPos(&mX, &mY, &rawHwnd)
    CoordMode("Mouse", oldCoord)

    targetHwnd := WindowCycle.ResolveTargetWindowAtPoint(mX, mY, rawHwnd)
    if (!targetHwnd)
        return 0

    return IsNormalChromeWindow(targetHwnd) ? targetHwnd : 0
}

IsNormalChromeWindow(hwnd) {
    if (!hwnd || !WinExist("ahk_id " . hwnd))
        return false

    proc := ""
    cls  := ""
    try {
        proc := StrLower(WinGetProcessName("ahk_id " . hwnd))
        cls  := WinGetClass("ahk_id " . hwnd)
    } catch {
        return false
    }

    if (proc != "chrome.exe" || cls != "Chrome_WidgetWin_1")
        return false

    ; 排除附属子弹窗与扩展浮窗
    owner := DllCall("User32\GetWindow", "Ptr", hwnd, "UInt", 4, "Ptr")
    if (owner != 0)
        return false

    exStyle := 0
    try exStyle := WinGetExStyle("ahk_id " . hwnd)
    catch
        return false
    if ((exStyle & 0x00000080) && !(exStyle & 0x00040000))
        return false

    minMax := 0
    try minMax := WinGetMinMax("ahk_id " . hwnd)
    catch
        return false
    if (minMax == -1)
        return false

    ww := 0, wh := 0
    try WinGetPos(,, &ww, &wh, "ahk_id " . hwnd)
    catch
        return false
    if (ww < 200 || wh < 150)
        return false

    title := ""
    try title := Trim(WinGetTitle("ahk_id " . hwnd))
    catch
        return false
    if (title == "")
        return false

    ; 排除独立的开发者工具窗口与画中画窗口
    if RegExMatch(title, "i)^(DevTools|开发者工具)(\s|-|$)")
        return false
    if RegExMatch(title, "i)^(Picture in picture|Picture-in-Picture|画中画)(\s|$)")
        return false

    ; 目标窗口无响应时直接返回 false，确保 F12 仍可立即呼出任务管理器
    if SysUtils.IsWindowHung(hwnd)
        return false

    ; 复用 PWAManager 的 UIA 探测逻辑，区分普通浏览器窗口与 --app/PWA 独立窗口
    hasVisibleBrowserChrome := false
    hasWebAppToolbar := false
    omniboxUrl := ""
    PWAManager.InspectBrowserFrameUia(hwnd, &hasVisibleBrowserChrome, &hasWebAppToolbar, &omniboxUrl)

    if (hasVisibleBrowserChrome)
        return true
    if (hasWebAppToolbar)
        return false

    ; UIA 未命中（例如 F11 全屏或瞬态未就绪）时回退至标题特征判定（兼容无痕/访客普通窗口）
    return RegExMatch(title, "i)(\s-\sGoogle Chrome(\s*-\s*(Incognito|无痕|Guest|访客)|\s*[（(](Incognito|无痕|Guest|访客)[）)])?|^Google Chrome)$") ? true : false
}

OpenChromeDevTools(targetHwnd) {
    global g_FloatingGuisActive
    if (!targetHwnd || !WinExist("ahk_id " . targetHwnd))
        return

    if (g_FloatingGuisActive)
        RadialCluster.HideAll()

    if (WinActive("A") != targetHwnd) {
        SysUtils.BringToTop(targetHwnd)
        if !WinWaitActive("ahk_id " . targetHwnd, , 0.45)
            return
        Sleep(25)
    }

    if (WinActive("A") != targetHwnd)
        return

    ; 发送 Ctrl+Shift+I (vk49) 开关开发者工具，避免向外部监听 (如 f12_guard.exe) 注入额外 F12 按键
    SendEvent("{Blind}{Ctrl Up}{Shift Up}{Alt Up}{LWin Up}{RWin Up}")
    Sleep(15)
    try {
        SendEvent("{Ctrl Down}{Shift Down}")
        Sleep(15)
        SendEvent("{vk49}")
        Sleep(15)
    } finally {
        SendEvent("{Shift Up}{Ctrl Up}")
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

; --- Alt+Left 智能回退 / Alt 释放防粘滞 / 全局快捷键 / 浮窗开启时滚轮收起 ---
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

#HotIf g_FloatingGuisActive || g_IsPromptGuiVisible
~WheelUp::
~WheelDown:: {
    RadialCluster.HideAll()
}
#HotIf