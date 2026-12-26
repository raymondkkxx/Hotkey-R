#Requires AutoHotkey v2.0
; ==============================================================================
; 文件: Z-Modules\externaltools\EtMarkText.ahk
; 说明: MarkText 最近焦点窗口巡检、划词摘抄追加/新建独立文件与强聚焦激活
; ==============================================================================

; --- 定时记录 MarkText 最近活动窗口 ---
TrackActiveMarkText() {
    global g_LastMarkTextHwnd
    if actHwnd := WinActive("ahk_exe marktext.exe") {
        if IsValidMarkTextWindow(actHwnd)
            g_LastMarkTextHwnd := actHwnd
    }
}

; --- MarkText 划词摘抄左键入口 (有窗口则追加，无窗口则新建) ---
TriggerExcerptSave(*) {
    global g_LastCopiedText, g_LastActiveTargetWin
    RadialCluster.HideAll()

    rawText := Trim(g_LastCopiedText != "" ? g_LastCopiedText : SysUtils.SafeGetClipboard(), " `t`r`n")
    if (rawText == "") {
        SysUtils.ShowTip("⚠️ 未检测到有效摘抄文本", -1500)
        return
    }

    ; 1. 记录触发摘抄的源窗口 (如 Chrome 浏览器)
    sourceHwnd := (g_LastActiveTargetWin && WinExist("ahk_id " . g_LastActiveTargetWin)) ? g_LastActiveTargetWin : WinActive("A")
    if (sourceHwnd && WinGetProcessName("ahk_id " . sourceHwnd) = "marktext.exe") {
        sourceHwnd := 0
    }

    ; 2. 探测 MarkText 顶层真身窗口 (MRU 优先)
    mruHwnd := GetMruMarkTextHwnd()

    if (!mruHwnd) {
        CreateAndOpenNewExcerptFile(rawText)
        return
    }

    ; 强行穿透前台锁，唤醒目标 MarkText 并追加文本
    if !ActivateAndFocusMarkText(mruHwnd) {
        SysUtils.ShowTip("❌ 唤醒并聚焦 MarkText 失败", -1500)
        return
    }

    oldClip := SysUtils.SafeGetClipboardAll()
    SysUtils.SafeSetClipboard(rawText)
    if !ClipWait(0.5, 1) {
        SysUtils.SafeSetClipboard(oldClip)
        SysUtils.ShowTip("❌ 剪贴板设置失败", -1500)
        return
    }

    SendEvent("{Blind}{Ctrl Up}{Shift Up}{Alt Up}{LWin Up}{RWin Up}")
    Sleep(40)

    ; 3. 移动到文末 -> 单次 Shift+Enter 软换行 (仅加入一个换行符，避免段落空行) -> 粘贴文本
    SetKeyDelay(20, 20)
    SendEvent("^{End}")
    Sleep(50)
    SendEvent("+{Enter}")
    Sleep(50)
    SendEvent("^v")
    Sleep(250)
    SetKeyDelay(10, -1)

    SendEvent("{Blind}{Ctrl Up}{Shift Up}{Alt Up}{LWin Up}{RWin Up}")

    SysUtils.SafeSetClipboard(oldClip)
    SysUtils.ShowTip("📋 已追加摘抄至 MarkText", -2000)

    ; 4. 平滑恢复到原本的源窗口
    if (sourceHwnd && WinExist("ahk_id " . sourceHwnd)) {
        Sleep(60)
        SysUtils.BringToTop(sourceHwnd)
    }
}

; --- MarkText 划词摘抄右键入口 (强制新建独立文件，无视是否已开窗口) ---
TriggerExcerptSaveNew(*) {
    global g_LastCopiedText
    RadialCluster.HideAll()

    rawText := Trim(g_LastCopiedText != "" ? g_LastCopiedText : SysUtils.SafeGetClipboard(), " `t`r`n")
    if (rawText == "") {
        SysUtils.ShowTip("⚠️ 未检测到有效摘抄文本", -1500)
        return
    }

    SendEvent("{Blind}{Ctrl Up}{Shift Up}{Alt Up}{LWin Up}{RWin Up}")
    CreateAndOpenNewExcerptFile(rawText)
}

; --- 通用：在桌面创建独立 Markdown 文件并使用 MarkText 打开 ---
CreateAndOpenNewExcerptFile(rawText) {
    cleanTitle := SubStr(rawText, 1, 20)
    cleanTitle := RegExReplace(cleanTitle, '[\\/:*?"<>|\r\n\t]+', "_")
    cleanTitle := Trim(cleanTitle, " _`t`r`n")
    if (cleanTitle == "") {
        cleanTitle := "摘抄_" . FormatTime(A_Now, "yyyyMMdd_HHmm")
    }

    basePath := A_Desktop "\" cleanTitle
    targetFile := basePath . ".md"
    if FileExist(targetFile) {
        idx := 1
        while FileExist(basePath . "_" . idx . ".md") {
            idx++
        }
        targetFile := basePath . "_" . idx . ".md"
    }

    try {
        FileAppend(rawText . "`n", targetFile, "UTF-8")
    } catch as err {
        SysUtils.ShowTip("❌ 创建摘抄文件失败: " . err.Message, -2500)
        return
    }

    realExe := GetMarkTextExePath()
    try {
        Run('"' realExe '" "' targetFile '"')
        SysUtils.ShowTip("📝 已新建独立摘抄文件：`n" . cleanTitle . ".md", -2000)
    } catch as err {
        SysUtils.ShowTip("❌ 启动 MarkText 失败: " . err.Message, -2500)
    }
}

; --- 突破 Windows 前台锁与最小化状态，强行激活并物理聚焦 MarkText 编辑区 ---
ActivateAndFocusMarkText(hwnd) {
    if !hwnd || !WinExist("ahk_id " . hwnd)
        return false

    if (WinGetMinMax("ahk_id " . hwnd) == -1) {
        DllCall("User32\ShowWindow", "Ptr", hwnd, "Int", 9)
        Sleep(100)
    }

    hCurWnd := DllCall("User32\GetForegroundWindow", "Ptr")
    curThread := DllCall("Kernel32\GetCurrentThreadId", "UInt")
    fgThread := DllCall("User32\GetWindowThreadProcessId", "Ptr", hCurWnd, "Ptr", 0, "UInt")
    appThread := DllCall("User32\GetWindowThreadProcessId", "Ptr", hwnd, "Ptr", 0, "UInt")

    if (fgThread != 0 && fgThread != curThread)
        DllCall("User32\AttachThreadInput", "UInt", curThread, "UInt", fgThread, "Int", 1)
    if (appThread != 0 && appThread != curThread)
        DllCall("User32\AttachThreadInput", "UInt", curThread, "UInt", appThread, "Int", 1)

    DllCall("User32\keybd_event", "UChar", 0x12, "UChar", 0, "UInt", 0, "UPtr", 0)
    DllCall("User32\keybd_event", "UChar", 0x12, "UChar", 0, "UInt", 2, "UPtr", 0)

    DllCall("User32\BringWindowToTop", "Ptr", hwnd)
    DllCall("User32\SetForegroundWindow", "Ptr", hwnd)
    WinActivate("ahk_id " . hwnd)

    if (fgThread != 0 && fgThread != curThread)
        DllCall("User32\AttachThreadInput", "UInt", curThread, "UInt", fgThread, "Int", 0)
    if (appThread != 0 && appThread != curThread)
        DllCall("User32\AttachThreadInput", "UInt", curThread, "UInt", appThread, "Int", 0)

    if !WinWaitActive("ahk_id " . hwnd, , 2) {
        WinActivate("ahk_id " . hwnd)
        Sleep(100)
    }

    CoordMode("Mouse", "Screen")
    MouseGetPos(&oldX, &oldY)
    WinGetPos(&wx, &wy, &ww, &wh, "ahk_id " . hwnd)

    clickX := wx + Round(ww * 0.5)
    clickY := wy + Round(wh * 0.4)

    DllCall("User32\SetCursorPos", "Int", clickX, "Int", clickY)
    DllCall("User32\mouse_event", "UInt", 0x0002, "UInt", 0, "UInt", 0, "UInt", 0, "UPtr", 0)
    DllCall("User32\mouse_event", "UInt", 0x0004, "UInt", 0, "UInt", 0, "UInt", 0, "UPtr", 0)
    DllCall("User32\SetCursorPos", "Int", oldX, "Int", oldY)

    Sleep(120)
    return true
}

GetMruMarkTextHwnd() {
    global g_LastMarkTextHwnd

    if (g_LastMarkTextHwnd && WinExist("ahk_id " . g_LastMarkTextHwnd)) {
        if IsValidMarkTextWindow(g_LastMarkTextHwnd)
            return g_LastMarkTextHwnd
    }

    for hwnd in WinGetList("ahk_exe marktext.exe") {
        if IsValidMarkTextWindow(hwnd) {
            g_LastMarkTextHwnd := hwnd
            return hwnd
        }
    }
    return 0
}

IsValidMarkTextWindow(hwnd) {
    if !WinExist("ahk_id " . hwnd)
        return false

    title := WinGetTitle("ahk_id " . hwnd)
    if (title == "")
        return false

    exStyle := WinGetExStyle("ahk_id " . hwnd)
    if ((exStyle & 0x00000080) && !(exStyle & 0x00040000))
        return false

    class := WinGetClass("ahk_id " . hwnd)
    if (class != "Chrome_WidgetWin_1" && !InStr(class, "Widget"))
        return false

    owner := DllCall("User32\GetWindow", "Ptr", hwnd, "UInt", 4, "Ptr")
    if (owner != 0 && DllCall("User32\IsWindowVisible", "Ptr", owner))
        return false

    if (WinGetMinMax("ahk_id " . hwnd) != -1) {
        WinGetPos(,, &w, &h, "ahk_id " . hwnd)
        if (w < 200 || h < 200)
            return false
    }

    return true
}

OpenNewMarkTextWindow() {
    mruHwnd := GetMruMarkTextHwnd()

    if (mruHwnd) {
        if ActivateAndFocusMarkText(mruHwnd) {
            SendEvent("{Ctrl Up}{Shift Up}{Alt Up}{LWin Up}{RWin Up}")
            Sleep(60)
            SetKeyDelay(35, 35)
            SendEvent("{Ctrl Down}{Shift Down}n{Shift Up}{Ctrl Up}")
            SetKeyDelay(10, -1)
            SysUtils.ShowTip("🪟 已打开 MarkText 新窗口", -1500)
            return
        }
    }

    realExe := GetMarkTextExePath()
    try {
        Run('"' realExe '"')
        SysUtils.ShowTip("🚀 正在启动 MarkText 新窗口...", -1500)
    } catch as err {
        SysUtils.ShowTip("❌ 启动 MarkText 失败: " . err.Message, -2500)
    }
}

GetMarkTextExePath() {
    global APP_MarkText
    if hwnd := WinExist("ahk_exe marktext.exe") {
        try {
            procPath := WinGetProcessPath("ahk_id " . hwnd)
            if FileExist(procPath)
                return procPath
        }
    }
    if FileExist(APP_MarkText)
        return APP_MarkText

    candidates := [
        EnvGet("LOCALAPPDATA") "\Programs\marktext\MarkText.exe",
        EnvGet("LOCALAPPDATA") "\Programs\MarkText\MarkText.exe",
        EnvGet("ProgramFiles") "\MarkText\MarkText.exe",
        EnvGet("ProgramFiles") "\marktext\marktext.exe",
        EnvGet("ProgramFiles(x86)") "\MarkText\MarkText.exe"
    ]
    for p in candidates {
        if (p != "" && FileExist(p))
            return p
    }
    return "marktext.exe"
}