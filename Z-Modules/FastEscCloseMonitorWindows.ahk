#Requires AutoHotkey v2.0
; ==============================================================================
; Hotkey-R - Fast Esc 10x Monitor Window Terminator (多屏精准隔离修复版)
;
; 修复说明：
;   1. 彻底解决跨屏同进程多窗口 (如 Chrome/VS Code) 被 ProcessClose 连坐误杀的 Bug。
;   2. 采用 Win32 MonitorFromWindow / MonitorFromRect 原生句柄比对，杜绝坐标计算漂移。
;   3. 对单屏独占进程保持瞬断强杀特性；对跨屏共用进程仅精准 WinClose 目标屏幕窗口。
;   4. 导出 OnEscTapRelease()，被 Hotkey-R.ahk 引入时交由 Hotkeys.ahk 统一管理 *Esc Up，
;      避免与“长按 Esc + 左键关闭标签页”产生热键冲突或误计数，独立运行时保持原样。
; ==============================================================================

#SingleInstance Force

; --- 核心参数配置 ---
global ESC_TRIGGER_COUNT   := 10      ; 触发所需的连续敲击次数
global ESC_TAP_TIMEOUT_MS  := 350     ; 单次敲击允许的最大间隔超时 (毫秒)
global HUD_DURATION_MS     := 1500    ; 悬浮提示窗停留时间 (毫秒)
global g_FastEscStandalone := (A_ScriptFullPath == A_LineFile)

; --- 内部计数状态 ---
global g_EscTapCount := 0

; ==============================================================================
; 1. Esc 连击检测引擎 (物理弹起驱动 + 长按连发免疫 + 兼容 Hotkeys 统一调度)
; ==============================================================================
#HotIf g_FastEscStandalone
~*Esc up::OnEscTapRelease()
#HotIf

OnEscTapRelease() {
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
    SetTimer(ResetEscTapCount, 0)
}

; ==============================================================================
; 2. 屏幕定位与窗口秒杀引擎
; ==============================================================================
CloseAllWindowsOnMouseMonitor() {
    ; --- 步骤 1：获取鼠标所在显示器的物理坐标与 HMONITOR 原生句柄 ---
    CoordMode "Mouse", "Screen"
    MouseGetPos(&mouseX, &mouseY)

    ; 打包点坐标并获取鼠标当前所在的 HMONITOR (MONITOR_DEFAULTTONEAREST = 2)
    pt := ((mouseY & 0xFFFFFFFF) << 32) | (mouseX & 0xFFFFFFFF)
    targetMonHandle := DllCall("User32\MonitorFromPoint", "Int64", pt, "UInt", 2, "Ptr")
    if !targetMonHandle
        return

    ; 获取鼠标所在显示器的几何边界 (用于提示 HUD 居中展示)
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

    ; --- 步骤 2：全桌面有效窗口扫描与跨屏分布画像 ---
    DetectHiddenWindows False
    allWindows := WinGetList()
    myPID := ProcessExist()

    ; 绝对白名单保护：系统桌面核心、任务栏、操作中心宿主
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

    targetWindows := []             ; 属于目标显示器的待清理窗口
    pidHasOtherMonWindows := Map()  ; 记录在“其他显示器”也拥有窗口的 PID
    pidsToTerminate := Map()        ; 确认仅在当前显示器存在的独占进程 PID

    for hwnd in allWindows {
        if !DllCall("IsWindowVisible", "Ptr", hwnd)
            continue

        ; 跳过虚拟桌面 Cloaked 窗口与挂起状态的 UWP 应用
        isCloaked := 0
        DllCall("dwmapi\DwmGetWindowAttribute", "Ptr", hwnd, "UInt", 14, "UInt*", &isCloaked, "UInt", 4)
        if (isCloaked)
            continue

        className := WinGetClass(hwnd)
        if ignoreClasses.Has(className)
            continue

        ; 过滤工具条与辅助浮窗 (WS_EX_TOOLWINDOW)
        exStyle := WinGetExStyle(hwnd)
        if ((exStyle & 0x00000080) && !(exStyle & 0x00040000))
            continue

        ; 跳过隶属于其它窗口的子对话框 (跟随主窗口一并销毁)
        owner := DllCall("GetWindow", "Ptr", hwnd, "UInt", 4, "Ptr") ; GW_OWNER = 4
        if (owner != 0 && DllCall("IsWindowVisible", "Ptr", owner))
            continue

        ; 获取该窗口归属的显示器句柄 HMONITOR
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

        ; 分流判定：属于目标显示器还是其他显示器
        if (winMonHandle == targetMonHandle) {
            targetWindows.Push({
                hwnd: hwnd,
                pid: targetPID,
                className: className,
                procName: procName
            })
        } else {
            ; 记录此 PID 在其他显示器有存活窗口，后续绝对不能强杀整个进程
            pidHasOtherMonWindows[targetPID] := true
        }
    }

    ; --- 步骤 3：精细化分级安全关闭 ---
    for item in targetWindows {
        ; 1. Windows 资源管理器保护：仅关闭文件夹窗口，绝不杀 explorer.exe 进程
        if (item.procName == "explorer.exe") {
            if (item.className == "CabinetWClass" || item.className == "ExploreWClass") {
                try WinClose(item.hwnd)
            }
            continue
        }

        ; 2. 跨屏共用进程保护 (核心修复)：
        ; 如果该 PID 在其它屏幕也有窗口 (如 Chrome、VS Code 跨屏多开)，
        ; 绝对不可 ProcessClose，仅向目标窗口句柄发送安全关闭消息
        if pidHasOtherMonWindows.Has(item.pid) {
            try WinClose(item.hwnd)
            continue
        }

        ; 3. 屏幕独占进程：
        ; 该进程所有窗口全都在当前屏幕，安全执行进程强杀，杜绝未保存弹窗
        pidsToTerminate[item.pid] := true
        try WinHide(item.hwnd) ; 视觉瞬间消失
    }

    ; 批量执行独占进程强杀
    for pid in pidsToTerminate {
        try ProcessClose(pid)
    }

    ; --- 步骤 4：在目标显示器中央展示无声全英文悬浮提示 ---
    ShowDisplayNotification(targetLeft, targetTop, targetRight, targetBottom)
}

; ==============================================================================
; 3. 辅助函数：通过 Win32 API 严格获取窗口所属 HMONITOR
; ==============================================================================
GetWindowMonitorHandle(hwnd) {
    ; 针对最小化窗口：系统重定向至 (-32000, -32000)，需解析 WINDOWPLACEMENT 的 rcNormalPosition
    if (WinGetMinMax(hwnd) == -1) {
        wp := Buffer(44, 0)
        NumPut("UInt", 44, wp, 0)
        if DllCall("User32\GetWindowPlacement", "Ptr", hwnd, "Ptr", wp) {
            rcL := NumGet(wp, 28, "Int")
            rcT := NumGet(wp, 32, "Int")
            rcR := NumGet(wp, 36, "Int")
            rcB := NumGet(wp, 40, "Int")

            ; 过滤长宽 <= 60 的无尺寸幽灵窗口
            if ((rcR - rcL) <= 60 || (rcB - rcT) <= 60)
                return 0

            ; 通过 Win32 原生 MonitorFromRect 计算相交面积最大的显示器句柄
            return DllCall("User32\MonitorFromRect", "Ptr", wp.Ptr + 28, "UInt", 2, "Ptr")
        }
        return 0
    }

    ; 针对普通显示/最大化窗口：
    WinGetPos(,, &ww, &wh, hwnd)
    if (ww <= 60 || wh <= 60)
        return 0

    ; 通过 Win32 原生 MonitorFromWindow 获取所属显示器句柄
    return DllCall("User32\MonitorFromWindow", "Ptr", hwnd, "UInt", 2, "Ptr")
}

; ==============================================================================
; 4. 现代化无边框全英文 HUD 悬浮提示 (完全无声、不抢焦点、穿透点击)
; ==============================================================================
ShowDisplayNotification(monLeft, monTop, monRight, monBottom) {
    global HUD_DURATION_MS
    static hud := unset

    if IsSet(hud) && hud {
        try hud.Destroy()
    }

    hud := Gui("+AlwaysOnTop -Caption +ToolWindow +Owner +E0x20")
    hud.BackColor := "181825"
    hud.MarginX := 24
    hud.MarginY := 16

    hud.SetFont("s10 bold c89B4FA", "Segoe UI")
    hud.Add("Text", "Center w360", "ACTIVE DISPLAY")

    hud.SetFont("s11 norm cCDD6F4", "Segoe UI")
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