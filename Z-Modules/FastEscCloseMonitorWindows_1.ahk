#Requires AutoHotkey v2.0
; ==============================================================================
; Hotkey-R - Fast Esc 10x Monitor Window Terminator (白底彩色卡片 HUD 版)
; ==============================================================================

#SingleInstance Force

global ESC_TRIGGER_COUNT  := 10      ; 触发所需的连续敲击次数
global ESC_TAP_TIMEOUT_MS := 350     ; 单次敲击允许的最大间隔超时 (毫秒)
global HUD_DURATION_MS    := 1500    ; 悬浮提示窗停留时间 (毫秒)

global g_EscTapCount := 0

; ==============================================================================
; 1. Esc 连击检测引擎 (物理弹起驱动 + 长按连发免疫)
; ==============================================================================
~*Esc up::
{
    global g_EscTapCount, ESC_TRIGGER_COUNT, ESC_TAP_TIMEOUT_MS

    g_EscTapCount++

    if (g_EscTapCount >= ESC_TRIGGER_COUNT) {
        g_EscTapCount := 0
        SetTimer(ResetEscTapCount, 0)
        CloseAllWindowsOnMouseMonitor()
    } else {
        SetTimer(ResetEscTapCount, -ESC_TAP_TIMEOUT_MS)
    }
}

ResetEscTapCount() {
    global g_EscTapCount := 0
}

; ==============================================================================
; 2. 屏幕定位与窗口秒杀引擎
; ==============================================================================
CloseAllWindowsOnMouseMonitor() {
    CoordMode "Mouse", "Screen"
    MouseGetPos(&mouseX, &mouseY)

    pt := ((mouseY & 0xFFFFFFFF) << 32) | (mouseX & 0xFFFFFFFF)
    targetMonHandle := DllCall("User32\MonitorFromPoint", "Int64", pt, "UInt", 2, "Ptr")
    if !targetMonHandle
        return

    targetLeft := 0, targetTop := 0, targetRight := 0, targetBottom := 0
    targetMonIndex := 0
    monCount := MonitorGetCount()

    loop monCount {
        if MonitorGet(A_Index, &mLeft, &mTop, &mRight, &mBottom) {
            if (mouseX >= mLeft && mouseX < mRight && mouseY >= mTop && mouseY < mBottom) {
                targetMonIndex := A_Index
                targetLeft := mLeft
                targetTop := mTop
                targetRight := mRight
                targetBottom := mBottom
                break
            }
        }
    }

    if (targetMonIndex == 0) {
        targetMonIndex := MonitorGetPrimary()
        MonitorGet(targetMonIndex, &targetLeft, &targetTop, &targetRight, &targetBottom)
    }

    DetectHiddenWindows False
    allWindows := WinGetList()
    myPID := ProcessExist()

    ignoreClasses := Map(
        "Progman", true,
        "WorkerW", true,
        "Shell_TrayWnd", true,
        "Shell_SecondaryTrayWnd", true,
        "Windows.UI.Core.CoreWindow", true,
        "Shell_InputSwitchTopLevelWindow", true,
        "TopLevelWindowForOverflowXamlIsland", true,
        "XamlExplorerHostIslandWindow", true,
        "MultitaskingViewFrame", true,
        "ForegroundStaging", true
    )

    targetWindows := []
    pidHasOtherMonWindows := Map()
    pidsToTerminate := Map()

    for hwnd in allWindows {
        if !DllCall("IsWindowVisible", "Ptr", hwnd)
            continue

        isCloaked := 0
        DllCall("dwmapi\DwmGetWindowAttribute", "Ptr", hwnd, "UInt", 14, "UInt*", &isCloaked, "UInt", 4)
        if (isCloaked)
            continue

        className := WinGetClass(hwnd)
        if ignoreClasses.Has(className)
            continue

        exStyle := WinGetExStyle(hwnd)
        if ((exStyle & 0x00000080) && !(exStyle & 0x00040000))
            continue

        owner := DllCall("GetWindow", "Ptr", hwnd, "UInt", 4, "Ptr")
        if (owner != 0 && DllCall("IsWindowVisible", "Ptr", owner))
            continue

        winMonHandle := GetWindowMonitorHandle(hwnd)
        if !winMonHandle
            continue

        try {
            targetPID := WinGetPID(hwnd)
            if (!targetPID || targetPID == myPID)
                continue
        } catch {
            continue
        }

        procName := ""
        try procName := StrLower(WinGetProcessName(hwnd))

        if (winMonHandle == targetMonHandle) {
            targetWindows.Push({
                hwnd: hwnd,
                pid: targetPID,
                className: className,
                procName: procName
            })
        } else {
            pidHasOtherMonWindows[targetPID] := true
        }
    }

    for item in targetWindows {
        if (item.procName == "explorer.exe") {
            if (item.className == "CabinetWClass" || item.className == "ExploreWClass") {
                try WinClose(item.hwnd)
            }
            continue
        }

        if pidHasOtherMonWindows.Has(item.pid) {
            try WinClose(item.hwnd)
            continue
        }

        pidsToTerminate[item.pid] := true
        try WinHide(item.hwnd)
    }

    for pid in pidsToTerminate {
        try ProcessClose(pid)
    }

    ShowDisplayNotification(targetLeft, targetTop, targetRight, targetBottom)
}

GetWindowMonitorHandle(hwnd) {
    if (WinGetMinMax(hwnd) == -1) {
        wp := Buffer(44, 0)
        NumPut("UInt", 44, wp, 0)
        if DllCall("User32\GetWindowPlacement", "Ptr", hwnd, "Ptr", wp) {
            rcL := NumGet(wp, 28, "Int")
            rcT := NumGet(wp, 32, "Int")
            rcR := NumGet(wp, 36, "Int")
            rcB := NumGet(wp, 40, "Int")

            if ((rcR - rcL) <= 60 || (rcB - rcT) <= 60)
                return 0

            return DllCall("User32\MonitorFromRect", "Ptr", wp.Ptr + 28, "UInt", 2, "Ptr")
        }
        return 0
    }

    WinGetPos(,, &ww, &wh, hwnd)
    if (ww <= 60 || wh <= 60)
        return 0

    return DllCall("User32\MonitorFromWindow", "Ptr", hwnd, "UInt", 2, "Ptr")
}

; ==============================================================================
; 4. 纯白底彩色 HUD 悬浮提示 (完全不透明卡片)
; ==============================================================================
ShowDisplayNotification(monLeft, monTop, monRight, monBottom) {
    global HUD_DURATION_MS
    static hud := unset

    if IsSet(hud) && hud {
        try hud.Destroy()
    }

    hud := Gui("+AlwaysOnTop -Caption +ToolWindow +Owner +E0x20 +Border")
    hud.BackColor := "FFFFFF"
    hud.MarginX := 24
    hud.MarginY := 16

    hud.SetFont("s10 bold c0288D1", "Segoe UI")
    hud.Add("Text", "Center w360", "ACTIVE DISPLAY")

    hud.SetFont("s11 norm c1E293B", "Segoe UI")
    hud.Add("Text", "Center w360 y+6", "All desktop windows on this display have been closed.")

    hud.Show("Hide")
    hud.GetPos(,, &guiW, &guiH)

    monWidth := monRight - monLeft
    monHeight := monBottom - monTop
    posX := monLeft + ((monWidth - guiW) // 2)
    posY := monTop + ((monHeight - guiH) // 2)

    hud.Show("x" posX " y" posY " NoActivate")

    SetTimer(DismissHUD, -HUD_DURATION_MS)

    DismissHUD() {
        if IsSet(hud) && hud {
            try hud.Destroy()
        }
    }
}