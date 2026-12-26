#Requires AutoHotkey v2.0
; ==============================================================================
; 文件: Z-Modules\externaltools\EtQuickFind.ahk
; 说明: 当前激活窗口极速 Ctrl+F 剪贴板内容查询与 F3 查找下一个 (find.png)
; ==============================================================================

IsValidFindTargetWindow(hwnd, myPID := 0) {
    if (!hwnd || !WinExist("ahk_id " . hwnd))
        return false

    if (!myPID)
        myPID := ProcessExist()

    try {
        if (WinGetPID("ahk_id " . hwnd) == myPID)
            return false
    } catch {
        return false
    }

    cls := ""
    try cls := WinGetClass("ahk_id " . hwnd)
    static shellClasses := Map(
        "Progman", true,
        "WorkerW", true,
        "Shell_TrayWnd", true,
        "Shell_SecondaryTrayWnd", true,
        "Windows.UI.Core.CoreWindow", true,
        "XamlExplorerHostIslandWindow", true,
        "NotifyIconOverflowWindow", true,
        "MultitaskingViewFrame", true,
        "ForegroundStaging", true
    )
    if (cls == "" || shellClasses.Has(cls))
        return false

    return true
}

ResolveFindTargetWindow() {
    global g_LastActiveTargetWin
    myPID := ProcessExist()

    ; 1. 优先锁定当前激活窗口（自动穿透子控件至顶层主窗口）
    actHwnd := WinActive("A")
    if (actHwnd) {
        rootHwnd := DllCall("User32\GetAncestor", "Ptr", actHwnd, "UInt", 2, "Ptr")
        candHwnd := (rootHwnd && WinExist("ahk_id " . rootHwnd)) ? rootHwnd : actHwnd
        if IsValidFindTargetWindow(candHwnd, myPID)
            return candHwnd
    }

    ; 2. 失焦或从托盘呼出时，回退至最近划词/活动目标窗口
    if (IsSet(g_LastActiveTargetWin) && g_LastActiveTargetWin) {
        rootLast := DllCall("User32\GetAncestor", "Ptr", g_LastActiveTargetWin, "UInt", 2, "Ptr")
        candLast := (rootLast && WinExist("ahk_id " . rootLast)) ? rootLast : g_LastActiveTargetWin
        if IsValidFindTargetWindow(candLast, myPID)
            return candLast
    }

    ; 3. 兜底检测鼠标指针所在窗口
    oldCoord := A_CoordModeMouse
    CoordMode("Mouse", "Screen")
    MouseGetPos(,, &hoverHwnd)
    CoordMode("Mouse", oldCoord)

    if (hoverHwnd) {
        rootHover := DllCall("User32\GetAncestor", "Ptr", hoverHwnd, "UInt", 2, "Ptr")
        candHover := (rootHover && WinExist("ahk_id " . rootHover)) ? rootHover : hoverHwnd
        if IsValidFindTargetWindow(candHover, myPID)
            return candHover
    }

    return 0
}

ExtractFindQueryText(&isImageOnly := false) {
    global g_LastCopiedText
    isImageOnly := false

    ; 1. 若剪贴板为资源管理器复制的文件 (CF_HDROP: 15)，提取首个有效文件名作为搜索词
    if DllCall("IsClipboardFormatAvailable", "UInt", 15) {
        rawPaths := SysUtils.SafeGetClipboard()
        if (rawPaths != "") {
            lines := StrSplit(rawPaths, "`n", "`r")
            for line in lines {
                cleanPath := Trim(line, ' "`t')
                if (cleanPath != "" && FileExist(cleanPath)) {
                    SplitPath(cleanPath, &outFileName)
                    if (outFileName != "")
                        return outFileName
                }
            }
        }
    }

    ; 2. 读取当前剪贴板纯文本
    rawClip := SysUtils.SafeGetClipboard()
    trimmed := Trim(rawClip, " `t`r`n")

    if (trimmed == "") {
        ; 检测是否为纯位图图像 (CF_BITMAP: 2, CF_DIB: 8, CF_DIBV5: 17)
        if (DllCall("IsClipboardFormatAvailable", "UInt", 2)
         || DllCall("IsClipboardFormatAvailable", "UInt", 8)
         || DllCall("IsClipboardFormatAvailable", "UInt", 17)) {
            isImageOnly := true
            return ""
        }
        trimmed := Trim(g_LastCopiedText, " `t`r`n")
    }

    if (trimmed == "")
        return ""

    ; 3. 多行与连续空白收敛为单空格，并限制最大长度防止撑爆单行搜索框
    queryText := RegExReplace(trimmed, "[\r\n\t]+", " ")
    queryText := RegExReplace(queryText, "\s{2,}", " ")
    queryText := Trim(queryText, " ")

    if (StrLen(queryText) > 200)
        queryText := SubStr(queryText, 1, 200)

    return queryText
}

; --- 左键点击 find.png：在目标窗口触发 Ctrl+F 并自动填入剪贴板查询词 ---
TriggerFindAction(*) {
    RadialCluster.HideAll()

    isImageOnly := false
    queryText := ExtractFindQueryText(&isImageOnly)
    if (queryText == "") {
        SysUtils.ShowTip(isImageOnly ? "⚠️ 当前剪贴板为图片，无可用查找文本" : "⚠️ 剪贴板中无有效查询文本", 1500)
        return
    }

    targetHwnd := ResolveFindTargetWindow()
    if (targetHwnd) {
        SysUtils.BringToTop(targetHwnd)
        WinWaitActive("ahk_id " . targetHwnd, , 0.45)
        Sleep(25)
    }

    rawClip := SysUtils.SafeGetClipboard()
    needRestoreClip := false
    oldClip := ""
    if (rawClip !== queryText) {
        oldClip := SysUtils.SafeGetClipboardAll()
        ClipboardWatcher.SuppressAutoImage(1200)
        if SysUtils.SafeSetClipboard(queryText) {
            needRestoreClip := true
        }
    }

    try {
        SendEvent("{Blind}{Ctrl Up}{Shift Up}{Alt Up}{LWin Up}{RWin Up}")
        Sleep(20)
        SendEvent("^f")
        Sleep(120)
        SendEvent("^a")
        Sleep(25)
        SendEvent("^v")
        Sleep(45)

        preview := (StrLen(queryText) > 24) ? (SubStr(queryText, 1, 24) . "…") : queryText
        SysUtils.ShowTip("🔍 已查找：" . preview, 1200)
    } finally {
        if (needRestoreClip && IsObject(oldClip)) {
            ClipboardWatcher.SuppressAutoImage(1200)
            SysUtils.SafeSetClipboard(oldClip)
        }
    }
}

; --- 右键点击 find.png：在当前激活窗口发送 F3 跳转到下一个匹配项 ---
TriggerFindNextAction(*) {
    RadialCluster.HideAll()

    targetHwnd := ResolveFindTargetWindow()
    if (targetHwnd) {
        SysUtils.BringToTop(targetHwnd)
        WinWaitActive("ahk_id " . targetHwnd, , 0.45)
        Sleep(20)
    }

    SendEvent("{Blind}{Ctrl Up}{Shift Up}{Alt Up}{LWin Up}{RWin Up}")
    Sleep(15)
    SendEvent("{F3}")
}