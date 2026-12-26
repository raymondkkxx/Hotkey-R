#Requires AutoHotkey v2.0
; ==============================================================================
; 文件: Z-Modules\sitesearch\SsEditorActions.ahk
; 说明: 剪贴板极速操作组 (Copy / Paste / Backspace / Undo / Redo) 与鼠标下方窗口探测
;       适配 VS Code 等 Electron/Chromium 编辑器，防止空行覆盖剪贴板，点击延长 4 秒展示
; ==============================================================================

ActivateTargetEditorWindow() {
    global g_LastActiveTargetWin

    targetHwnd := 0
    if (g_LastActiveTargetWin && WinExist("ahk_id " . g_LastActiveTargetWin)) {
        rootHwnd := DllCall("User32\GetAncestor", "Ptr", g_LastActiveTargetWin, "UInt", 2, "Ptr")
        targetHwnd := (rootHwnd && WinExist("ahk_id " . rootHwnd)) ? rootHwnd : g_LastActiveTargetWin
    }

    if (!targetHwnd || !WinExist("ahk_id " . targetHwnd)) {
        oldCoord := A_CoordModeMouse
        CoordMode("Mouse", "Screen")
        MouseGetPos(&mX, &mY)
        CoordMode("Mouse", oldCoord)
        targetHwnd := GetTargetWindowUnderMouse(mX, mY)
    }

    if (!targetHwnd || !WinExist("ahk_id " . targetHwnd)) {
        targetHwnd := WinActive("A")
    }

    if (targetHwnd && WinExist("ahk_id " . targetHwnd)) {
        wasActive := (WinActive("A") == targetHwnd)
        if (!wasActive) {
            SysUtils.BringToTop(targetHwnd)
            WinWaitActive("ahk_id " . targetHwnd, , 0.5)
        }

        procName := ""
        try procName := StrLower(WinGetProcessName("ahk_id " . targetHwnd))
        if (procName == "code.exe" || procName == "cursor.exe" || procName == "windsurf.exe"
         || procName == "marktext.exe" || procName == "obsidian.exe" || procName == "chrome.exe" || procName == "msedge.exe") {
            Sleep(wasActive ? 35 : 85)
        } else {
            Sleep(wasActive ? 15 : 35)
        }
    }
    return targetHwnd
}

SendEditorKeyChord(keys, afterDelayMs := 0) {
    oldDelay := A_KeyDelay
    oldDur   := A_KeyDuration
    SetKeyDelay(25, 25)
    try {
        SendEvent("{Blind}{Ctrl Up}{Shift Up}{Alt Up}{LWin Up}{RWin Up}")
        Sleep(15)
        SendEvent(keys)
        if (afterDelayMs > 0) {
            Sleep(afterDelayMs)
        }
    } finally {
        SetKeyDelay(oldDelay, oldDur)
    }
}

EnsureClipboardReadyForPaste() {
    global g_LastCopiedText, g_PriorClipboardText
    hasBinary := DllCall("IsClipboardFormatAvailable", "UInt", 2)
              || DllCall("IsClipboardFormatAvailable", "UInt", 8)
              || DllCall("IsClipboardFormatAvailable", "UInt", 17)
              || DllCall("IsClipboardFormatAvailable", "UInt", 15)
    if (hasBinary)
        return true

    curText := SysUtils.SafeGetClipboard()
    if (Trim(curText, " `t`r`n") != "")
        return true

    fallbackText := (g_LastCopiedText != "") ? g_LastCopiedText : Trim(g_PriorClipboardText, " `t`r`n")
    if (fallbackText != "") {
        SysUtils.SafeSetClipboard(fallbackText)
        ClipWait(0.2, 1)
        return true
    }
    return (curText != "")
}

TriggerCopyAction(*) {
    global g_LastCopiedText, g_IsTextReady, g_IsImageReady

    ActivateTargetEditorWindow()
    oldClip := SysUtils.SafeGetClipboardAll()
    SysUtils.SafeSetClipboard("")

    SendEditorKeyChord("{Ctrl Down}c{Ctrl Up}")

    if ClipWait(0.3, 1) {
        if (DllCall("IsClipboardFormatAvailable", "UInt", 2) 
         || DllCall("IsClipboardFormatAvailable", "UInt", 8) 
         || DllCall("IsClipboardFormatAvailable", "UInt", 17)
         || DllCall("IsClipboardFormatAvailable", "UInt", 15)) {
            SysUtils.ShowTip("📋 已复制内容", 1500)
        } else {
            txt := Trim(SysUtils.SafeGetClipboard(), " `t`r`n")
            if (txt != "") {
                g_LastCopiedText := txt
                g_IsTextReady := true
                g_IsImageReady := false
                SysUtils.ShowTip("📋 已复制文本", 1500)
            } else {
                ; 防止 VS Code 在空行复制出 \r\n 覆盖原有剪贴板
                SysUtils.SafeSetClipboard(oldClip)
                SysUtils.ShowTip("⚠️ 当前行为空，已保留原剪贴板", 1500)
            }
        }
    } else {
        SysUtils.SafeSetClipboard(oldClip)
        SysUtils.ShowTip("⚠️ 未选中可复制内容", 1500)
    }

    RadialCluster.ExtendDisplay(4000)
}

TriggerSelectAllCopyAction(*) {
    global g_LastCopiedText, g_IsTextReady, g_IsImageReady

    ActivateTargetEditorWindow()

    oldClip := SysUtils.SafeGetClipboardAll()
    SysUtils.SafeSetClipboard("")

    SendEditorKeyChord("{Ctrl Down}a{Ctrl Up}", 85)
    SendEditorKeyChord("{Ctrl Down}c{Ctrl Up}")

    if ClipWait(0.35, 1) {
        txt := Trim(SysUtils.SafeGetClipboard(), " `t`r`n")
        if (txt != "") {
            g_LastCopiedText := txt
            g_IsTextReady := true
            g_IsImageReady := false
            SysUtils.ShowTip("📋 已全选并复制文本", 1500)
        } else {
            ; 防止 VS Code 在空白文件全选复制出 \r\n 覆盖原有剪贴板
            SysUtils.SafeSetClipboard(oldClip)
            SysUtils.ShowTip("⚠️ 文档为空，已保留原剪贴板", 1500)
        }
    } else {
        SysUtils.SafeSetClipboard(oldClip)
        SysUtils.ShowTip("⚠️ 未检测到可复制文本", 1500)
    }

    RadialCluster.ExtendDisplay(4000)
}

TriggerPasteAction(*) {
    if !EnsureClipboardReadyForPaste() {
        SysUtils.ShowTip("⚠️ 剪贴板为空，无法粘贴", 1500)
        RadialCluster.ExtendDisplay(4000)
        return
    }

    ActivateTargetEditorWindow()
    SendEditorKeyChord("{Ctrl Down}v{Ctrl Up}")

    SysUtils.ShowTip("📋 已粘贴", 1300)
    RadialCluster.ExtendDisplay(4000)
}

TriggerSelectAllPasteAction(*) {
    if !EnsureClipboardReadyForPaste() {
        SysUtils.ShowTip("⚠️ 剪贴板为空，无法全选粘贴", 1500)
        RadialCluster.ExtendDisplay(4000)
        return
    }

    ActivateTargetEditorWindow()
    SendEditorKeyChord("{Ctrl Down}a{Ctrl Up}", 85)
    SendEditorKeyChord("{Ctrl Down}v{Ctrl Up}")

    SysUtils.ShowTip("📋 已全选并粘贴", 1300)
    RadialCluster.ExtendDisplay(4000)
}

TriggerBackspaceAction(*) {
    ActivateTargetEditorWindow()
    SendEditorKeyChord("{Backspace}")

    SysUtils.ShowTip("⌫ 已退格删除", 1300)
    RadialCluster.ExtendDisplay(4000)
}

TriggerSelectAllBackspaceAction(*) {
    ActivateTargetEditorWindow()
    SendEditorKeyChord("{Ctrl Down}a{Ctrl Up}", 85)
    SendEditorKeyChord("{Backspace}")

    SysUtils.ShowTip("🗑️ 已全选并删除", 1300)
    RadialCluster.ExtendDisplay(4000)
}

; ==============================================================================
;   【Undo / Redo 图标动作：定向送达鼠标当前所在窗口 + 防穿透 + 延长 4 秒展示】
; ==============================================================================

TriggerUndoAction(*) {
    SendUndoRedoToWindowUnderMouse(false)
}

TriggerRedoAction(*) {
    SendUndoRedoToWindowUnderMouse(true)
}

SendUndoRedoToWindowUnderMouse(isRedo := false) {
    global g_LastActiveTargetWin

    oldCoord := A_CoordModeMouse
    CoordMode("Mouse", "Screen")
    MouseGetPos(&mX, &mY)
    CoordMode("Mouse", oldCoord)

    targetHwnd := GetTargetWindowUnderMouse(mX, mY)
    if (!targetHwnd || !WinExist("ahk_id " . targetHwnd)) {
        targetHwnd := (g_LastActiveTargetWin && WinExist("ahk_id " . g_LastActiveTargetWin)) ? g_LastActiveTargetWin : WinActive("A")
    }

    procName := ""
    if (targetHwnd && WinExist("ahk_id " . targetHwnd)) {
        wasActive := (WinActive("A") == targetHwnd)
        if (!wasActive) {
            SysUtils.BringToTop(targetHwnd)
            WinWaitActive("ahk_id " . targetHwnd, , 0.5)
        }
        try procName := StrLower(WinGetProcessName("ahk_id " . targetHwnd))
        if (procName == "code.exe" || procName == "cursor.exe" || procName == "windsurf.exe"
         || procName == "marktext.exe" || procName == "obsidian.exe" || procName == "chrome.exe" || procName == "msedge.exe") {
            Sleep(wasActive ? 35 : 85)
        } else {
            Sleep(wasActive ? 15 : 35)
        }
    }

    if (!isRedo) {
        SendEditorKeyChord("{Ctrl Down}z{Ctrl Up}")
        SysUtils.ShowTip("↩️ 已发送 Undo 至当前窗口", 1300)
    } else {
        if (procName == "code.exe" || procName == "cursor.exe" || procName == "windsurf.exe"
         || procName == "marktext.exe" || procName == "obsidian.exe" || procName == "typora.exe"
         || procName == "notion.exe" || procName == "figma.exe") {
            SendEditorKeyChord("{Ctrl Down}{Shift Down}z{Shift Up}{Ctrl Up}")
        } else {
            SendEditorKeyChord("{Ctrl Down}y{Ctrl Up}")
        }
        SysUtils.ShowTip("↪️ 已发送 Redo 至当前窗口", 1300)
    }

    RadialCluster.ExtendDisplay(4000)
}

GetTargetWindowUnderMouse(screenX, screenY) {
    myPID := ProcessExist()
    desktopHwnd := 0

    static skipClasses := Map(
        "Shell_TrayWnd", true,
        "Shell_SecondaryTrayWnd", true,
        "Windows.UI.Core.CoreWindow", true,
        "XamlExplorerHostIslandWindow", true,
        "TPd6k3yfK9GC8Xa2gUWQYDbrJDfVrQmjhWd", true,
        "MultitaskingViewFrame", true,
        "ForegroundStaging", true
    )

    for hwnd in WinGetList() {
        if !WinExist("ahk_id " . hwnd)
            continue

        try {
            if (WinGetPID("ahk_id " . hwnd) == myPID)
                continue
        } catch {
            continue
        }

        if !DllCall("User32\IsWindowVisible", "Ptr", hwnd)
            continue

        minMax := 0
        try minMax := WinGetMinMax("ahk_id " . hwnd)
        catch
            continue
        if (minMax == -1)
            continue

        cloaked := 0
        DllCall("dwmapi\DwmGetWindowAttribute", "Ptr", hwnd, "UInt", 14, "UInt*", &cloaked, "UInt", 4)
        if (cloaked != 0)
            continue

        exStyle := 0
        try exStyle := WinGetExStyle("ahk_id " . hwnd)
        catch
            continue
        if ((exStyle & 0x00000080) && !(exStyle & 0x00040000))
            continue

        cls := ""
        try cls := WinGetClass("ahk_id " . hwnd)
        if skipClasses.Has(cls)
            continue

        wx := 0, wy := 0, ww := 0, wh := 0
        try WinGetPos(&wx, &wy, &ww, &wh, "ahk_id " . hwnd)
        if (ww <= 0 || wh <= 0)
            continue

        if (screenX >= wx && screenX < (wx + ww) && screenY >= wy && screenY < (wy + wh)) {
            if (cls == "Progman" || cls == "WorkerW") {
                if (!desktopHwnd)
                    desktopHwnd := hwnd
                continue
            }
            return hwnd
        }
    }

    return desktopHwnd
}