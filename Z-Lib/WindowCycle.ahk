#Requires AutoHotkey v2.0
; ==============================================================================
; 文件: Lib\WindowCycle.ahk
; 说明: 多显示器感知、屏幕窗口焦点历史循环轮换游标引擎与窗口手势工具
; ==============================================================================

class WindowCycle {
    ; 按 HMONITOR 记录由 desktop.png 最小化的窗口，兜底跨屏最大化窗口 rcNormalPosition 偏移场景
    static lastDesktopMinimized := Map()

    ; 按 HMONITOR 独立记录 Win+D 状态快照：窗口状态 (0/1)、坐标尺寸、显示器句柄、Z 序与活动窗口
    static winDSnapshot        := Map()  ; hwnd -> { minMax, x, y, w, h, monHandle, zOrder }
    static winDOrderByMon      := Map()  ; hMon -> Array<hwnd>
    static winDLastActiveByMon := Map()  ; hMon -> hwnd

    ; --- 当前显示器内窗口焦点历史循环轮换 ---
    static Cycle() {
        global g_CycleWinList, g_CycleIndex, g_CycleLastTick, g_CycleMonitor

        curMon := this.GetCurrentMouseMonitor()
        now := A_TickCount

        if (now - g_CycleLastTick < 1500 && g_CycleMonitor == curMon && g_CycleWinList.Length > 0) {
            validList := []
            for h in g_CycleWinList {
                if WinExist("ahk_id " . h)
                    validList.Push(h)
            }
            g_CycleWinList := validList

            if (g_CycleWinList.Length > 0) {
                g_CycleIndex++
                if (g_CycleIndex > g_CycleWinList.Length)
                    g_CycleIndex := 1

                targetHwnd := g_CycleWinList[g_CycleIndex]
                SysUtils.BringToTop(targetHwnd)
                g_CycleLastTick := A_TickCount
                SetTimer(() => WindowCycle.ResetState(), -1500)
                return
            }
        }

        candidates := this.GetCandidateWindowsForMonitor(curMon)
        if (candidates.Length == 0)
            return

        g_CycleWinList  := candidates
        g_CycleMonitor  := curMon
        
        actHwnd := WinActive("A")
        if (actHwnd && candidates.Length > 1 && candidates[1] == actHwnd) {
            g_CycleIndex := 2
        } else {
            g_CycleIndex := 1
        }

        targetHwnd := g_CycleWinList[g_CycleIndex]
        SysUtils.BringToTop(targetHwnd)
        g_CycleLastTick := A_TickCount
        SetTimer(() => WindowCycle.ResetState(), -1500)
    }

    static ResetState() {
        global g_CycleWinList, g_CycleIndex, g_CycleLastTick, g_CycleMonitor
        g_CycleWinList  := []
        g_CycleIndex    := 0
        g_CycleLastTick := 0
        g_CycleMonitor  := 0
    }

    static GetCurrentMouseMonitor() {
        oldCoord := A_CoordModeMouse
        CoordMode("Mouse", "Screen")
        MouseGetPos(&mX, &mY)
        CoordMode("Mouse", oldCoord)

        Loop MonitorGetCount() {
            MonitorGetWorkArea(A_Index, &wL, &wT, &wR, &wB)
            if (mX >= wL && mX < wR && mY >= wT && mY < wB)
                return A_Index
        }
        return MonitorGetPrimary()
    }

    static GetCandidateWindowsForMonitor(targetMon) {
        candidates := []
        for hwnd in WinGetList() {
            if !WinExist("ahk_id " . hwnd)
                continue

            class := WinGetClass("ahk_id " . hwnd)
            if (class == "Progman" || class == "WorkerW" || class == "Shell_TrayWnd" 
             || class == "Shell_SecondaryTrayWnd" || class == "Windows.UI.Core.CoreWindow"
             || InStr(class, "Popup") || class == "XamlExplorerHostIslandWindow")
                continue

            title := WinGetTitle("ahk_id " . hwnd)
            if (title == "")
                continue

            exStyle := WinGetExStyle("ahk_id " . hwnd)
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

            if !this.IsWindowOnMonitor(hwnd, targetMon)
                continue

            candidates.Push(hwnd)
        }
        return candidates
    }

    static IsWindowOnMonitor(hwnd, monIdx) {
        if !WinExist("ahk_id " . hwnd)
            return false

        MonitorGet(monIdx, &mL, &mT, &mR, &mB)

        if (WinGetMinMax("ahk_id " . hwnd) != -1) {
            try {
                WinGetPos(&wX, &wY, &wW, &wH, "ahk_id " . hwnd)
                midX := wX + (wW // 2)
                midY := wY + (wH // 2)
                return (midX >= mL && midX < mR && midY >= mT && midY < mB)
            }
            return false
        }

        wp := Buffer(44, 0)
        NumPut("UInt", 44, wp, 0)
        if DllCall("User32\GetWindowPlacement", "Ptr", hwnd, "Ptr", wp) {
            rcL := NumGet(wp, 28, "Int")
            rcT := NumGet(wp, 32, "Int")
            rcR := NumGet(wp, 36, "Int")
            rcB := NumGet(wp, 40, "Int")
            midX := (rcL + rcR) // 2
            midY := (rcT + rcB) // 2
            return (midX >= mL && midX < mR && midY >= mT && midY < mB)
        }
        return false
    }

    ; --- 通过 Win32 API 精准获取窗口所属 HMONITOR (兼容最小化窗口的 rcNormalPosition) ---
    static GetWindowMonitorHandle(hwnd) {
        if (!hwnd || !WinExist("ahk_id " . hwnd))
            return 0

        minMax := 0
        try minMax := WinGetMinMax("ahk_id " . hwnd)
        catch
            return 0

        if (minMax == -1) {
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

        ww := 0, wh := 0
        try WinGetPos(,, &ww, &wh, "ahk_id " . hwnd)
        if (ww <= 60 || wh <= 60)
            return 0

        return DllCall("User32\MonitorFromWindow", "Ptr", hwnd, "UInt", 2, "Ptr")
    }

    ; --- 根据 HMONITOR 句柄读取显示器工作区边界 (校验显示器是否仍然在线) ---
    static GetMonitorWorkAreaByHandle(hMon, &wL, &wT, &wR, &wB) {
        wL := 0, wT := 0, wR := 0, wB := 0
        if (!hMon)
            return false

        mi := Buffer(40, 0)
        NumPut("UInt", 40, mi, 0)
        if !DllCall("User32\GetMonitorInfoW", "Ptr", hMon, "Ptr", mi)
            return false

        wL := NumGet(mi, 20, "Int")
        wT := NumGet(mi, 24, "Int")
        wR := NumGet(mi, 28, "Int")
        wB := NumGet(mi, 32, "Int")
        return (wR > wL && wB > wT)
    }

    ; --- 校验是否为可操作的普通可见应用窗口 ---
    static IsValidNormalWindow(hwnd, myPID := 0) {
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

        if !DllCall("User32\IsWindowVisible", "Ptr", hwnd)
            return false

        cloaked := 0
        DllCall("dwmapi\DwmGetWindowAttribute", "Ptr", hwnd, "UInt", 14, "UInt*", &cloaked, "UInt", 4)
        if (cloaked != 0)
            return false

        cls := ""
        try cls := WinGetClass("ahk_id " . hwnd)
        static ignoreClasses := Map(
            "Progman", true,
            "WorkerW", true,
            "Shell_TrayWnd", true,
            "Shell_SecondaryTrayWnd", true,
            "Windows.UI.Core.CoreWindow", true,
            "Shell_InputSwitchTopLevelWindow", true,
            "TC6ZYfhyypX7QR23UTd7KNcEo9njw6N8K6d", true,
            "XamlExplorerHostIslandWindow", true,
            "MultitaskingViewFrame", true,
            "ForegroundStaging", true,
            "NotifyIconOverflowWindow", true,
            "TaskListThumbnailWnd", true
        )
        if (cls == "" || ignoreClasses.Has(cls) || InStr(cls, "Tray"))
            return false

        exStyle := 0
        try exStyle := WinGetExStyle("ahk_id " . hwnd)
        if ((exStyle & 0x00000080) && !(exStyle & 0x00040000))
            return false

        return true
    }

    ; --- 校验是否为 Win+D 可管理的常规桌面应用窗口 (排除桌面挂件/PecoFence 无窗口组件/悬浮工具栏) ---
    static IsValidWinDWindow(hwnd, myPID := 0) {
        if !this.IsValidNormalWindow(hwnd, myPID)
            return false

        cls     := ""
        title   := ""
        style   := 0
        exStyle := 0
        minMax  := 0
        try {
            cls     := WinGetClass("ahk_id " . hwnd)
            title   := Trim(WinGetTitle("ahk_id " . hwnd))
            style   := WinGetStyle("ahk_id " . hwnd)
            exStyle := WinGetExStyle("ahk_id " . hwnd)
            minMax  := WinGetMinMax("ahk_id " . hwnd)
        } catch {
            return false
        }

        if (title == "" || title == "RaymondPinnedCluster")
            return false

        if (cls == "TopLevelWindowForOverflowXamlIsland" || InStr(cls, "Popup"))
            return false

        ; 跳过子窗口 (WS_CHILD) 与无焦点浮层 (未显式声明 WS_EX_APPWINDOW)
        if (style & 0x40000000)
            return false

        hasAppWindow := (exStyle & 0x00040000) != 0  ; WS_EX_APPWINDOW
        if ((exStyle & 0x08000000) && !hasAppWindow) ; WS_EX_NOACTIVATE
            return false

        ; 跳过附着于桌面 (Progman/WorkerW) 的桌面栅栏/挂件
        parentHwnd := DllCall("User32\GetParent", "Ptr", hwnd, "Ptr")
        if (parentHwnd) {
            pCls := ""
            try pCls := WinGetClass("ahk_id " . parentHwnd)
            if (pCls == "Progman" || pCls == "WorkerW")
                return false
        }

        ; 跳过隶属于桌面或可见主窗口的子对话框 (主窗口最小化/恢复时会自动跟随)
        ownerHwnd := DllCall("User32\GetWindow", "Ptr", hwnd, "UInt", 4, "Ptr") ; GW_OWNER
        if (ownerHwnd && !hasAppWindow) {
            oCls := ""
            try oCls := WinGetClass("ahk_id " . ownerHwnd)
            if (oCls == "Progman" || oCls == "WorkerW")
                return false
            if DllCall("User32\IsWindowVisible", "Ptr", ownerHwnd)
                return false
        }

        ; 仅接管具备最小化按钮、标准标题栏菜单或显式声明为应用窗口的真实窗体
        hasCaption := (style & 0x00C00000) == 0x00C00000 ; WS_CAPTION
        hasSysMenu := (style & 0x00080000) != 0          ; WS_SYSMENU
        hasMinBox  := (style & 0x00020000) != 0          ; WS_MINIMIZEBOX
        if !(hasMinBox || (hasCaption && hasSysMenu) || hasAppWindow)
            return false

        ; 专属保护：过滤 PecoFence 无窗口桌面栅栏组件 (放行 PecoFence Settings)
        procName := ""
        try procName := WinGetProcessName("ahk_id " . hwnd)
        if (procName != "" && RegExMatch(procName, "i)pecofence") && !this.IsStandardAppWindow(hwnd))
            return false

        ; 尺寸校验 (最小化窗口读取 rcNormalPosition，兼容主屏左侧负坐标副屏)
        if (minMax == -1) {
            wp := Buffer(44, 0)
            NumPut("UInt", 44, wp, 0)
            if !DllCall("User32\GetWindowPlacement", "Ptr", hwnd, "Ptr", wp)
                return false
            rcL := NumGet(wp, 28, "Int")
            rcT := NumGet(wp, 32, "Int")
            rcR := NumGet(wp, 36, "Int")
            rcB := NumGet(wp, 40, "Int")
            if ((rcR - rcL) <= 60 || (rcB - rcT) <= 60)
                return false
        } else {
            wx := 0, wy := 0, ww := 0, wh := 0
            try WinGetPos(&wx, &wy, &ww, &wh, "ahk_id " . hwnd)
            catch
                return false
            if (ww <= 60 || wh <= 60 || wx <= -10000 || wy <= -10000)
                return false
        }

        return true
    }

    ; --- 清理已销毁或已被用户提前恢复的 Win+D 快照与分屏记录 ---
    static PruneWinDState() {
        stale := []
        for h, _ in this.winDSnapshot {
            if (!h || !WinExist("ahk_id " . h)) {
                stale.Push(h)
                continue
            }
            try {
                if (WinGetMinMax("ahk_id " . h) != -1)
                    stale.Push(h)
            } catch {
                stale.Push(h)
            }
        }
        for h in stale {
            if this.winDSnapshot.Has(h)
                this.winDSnapshot.Delete(h)
        }

        emptyMons := []
        for monKey, ordList in this.winDOrderByMon {
            kept := []
            for h in ordList {
                if (this.winDSnapshot.Has(h) && this.winDSnapshot[h].monHandle == monKey)
                    kept.Push(h)
            }
            if (kept.Length == 0)
                emptyMons.Push(monKey)
            else
                this.winDOrderByMon[monKey] := kept
        }
        for monKey in emptyMons {
            if this.winDOrderByMon.Has(monKey)
                this.winDOrderByMon.Delete(monKey)
        }

        staleActMons := []
        for monKey, actHwnd in this.winDLastActiveByMon {
            if (!actHwnd || !this.winDSnapshot.Has(actHwnd) || this.winDSnapshot[actHwnd].monHandle != monKey)
                staleActMons.Push(monKey)
        }
        for monKey in staleActMons {
            if this.winDLastActiveByMon.Has(monKey)
                this.winDLastActiveByMon.Delete(monKey)
        }
    }

    static RemoveHwndFromOtherWinDMonitors(keepMonHandle, hwndSet) {
        if (hwndSet.Count == 0)
            return

        emptyMons := []
        for monKey, ordList in this.winDOrderByMon {
            if (monKey == keepMonHandle)
                continue
            filtered := []
            for h in ordList {
                if !hwndSet.Has(h)
                    filtered.Push(h)
            }
            if (filtered.Length == 0)
                emptyMons.Push(monKey)
            else
                this.winDOrderByMon[monKey] := filtered
        }
        for monKey in emptyMons {
            if this.winDOrderByMon.Has(monKey)
                this.winDOrderByMon.Delete(monKey)
        }

        staleAct := []
        for monKey, actHwnd in this.winDLastActiveByMon {
            if (monKey != keepMonHandle && hwndSet.Has(actHwnd))
                staleAct.Push(monKey)
        }
        for monKey in staleAct {
            if this.winDLastActiveByMon.Has(monKey)
                this.winDLastActiveByMon.Delete(monKey)
        }
    }

    static CaptureWinDSnapshot(hwnd, minMax, monHandle, zOrder) {
        wx := 0, wy := 0, ww := 0, wh := 0
        try WinGetPos(&wx, &wy, &ww, &wh, "ahk_id " . hwnd)
        return {
            minMax: minMax,
            x: wx,
            y: wy,
            w: ww,
            h: wh,
            monHandle: monHandle,
            zOrder: zOrder
        }
    }

    static MinimizeSingleWindow(hwnd) {
        if (!hwnd || !WinExist("ahk_id " . hwnd))
            return false

        if SysUtils.IsWindowHung(hwnd) {
            DllCall("User32\ShowWindowAsync", "Ptr", hwnd, "Int", 7) ; SW_SHOWMINNOACTIVE
            return true
        }

        try {
            if (WinGetMinMax("ahk_id " . hwnd) == -1)
                return true

            ; 优先 SW_SHOWMINNOACTIVE (7)，避免批量最小化期间中间窗口闪烁抢焦点
            DllCall("User32\ShowWindow", "Ptr", hwnd, "Int", 7)
            if (WinExist("ahk_id " . hwnd) && WinGetMinMax("ahk_id " . hwnd) != -1)
                WinMinimize("ahk_id " . hwnd)
            if (WinExist("ahk_id " . hwnd) && WinGetMinMax("ahk_id " . hwnd) != -1)
                DllCall("User32\ShowWindow", "Ptr", hwnd, "Int", 6) ; SW_MINIMIZE 兜底

            return (WinExist("ahk_id " . hwnd) && WinGetMinMax("ahk_id " . hwnd) == -1)
        } catch {
            return false
        }
    }

    static RestoreSingleWindow(hwnd, snap := "") {
        if (!hwnd || !WinExist("ahk_id " . hwnd))
            return false

        ; 恢复期间短暂抑制 WindowTileManager 自动吸附，避免触发置顶槽位驱逐或 Win+Tab 弹跳
        if IsSet(WindowTileManager)
            WindowTileManager.SuppressAutoTile(hwnd, 1000)

        if SysUtils.IsWindowHung(hwnd) {
            DllCall("User32\ShowWindowAsync", "Ptr", hwnd, "Int", 9) ; SW_RESTORE
            return true
        }

        try {
            if (WinGetMinMax("ahk_id " . hwnd) != -1)
                return false

            WinRestore("ahk_id " . hwnd)
            if (WinExist("ahk_id " . hwnd) && WinGetMinMax("ahk_id " . hwnd) == -1)
                DllCall("User32\ShowWindow", "Ptr", hwnd, "Int", 9) ; SW_RESTORE 兜底

            if (!WinExist("ahk_id " . hwnd) || WinGetMinMax("ahk_id " . hwnd) == -1)
                return false

            if IsObject(snap) {
                curMinMax := WinGetMinMax("ahk_id " . hwnd)
                wL := 0, wT := 0, wR := 0, wB := 0
                hasMon := this.GetMonitorWorkAreaByHandle(snap.monHandle, &wL, &wT, &wR, &wB)

                if (snap.minMax == 1) {
                    curMonH := DllCall("User32\MonitorFromWindow", "Ptr", hwnd, "UInt", 2, "Ptr")
                    if (curMinMax != 1 || (hasMon && curMonH && curMonH != snap.monHandle)) {
                        if (curMinMax == 1) {
                            DllCall("User32\ShowWindow", "Ptr", hwnd, "Int", 1) ; SW_SHOWNORMAL
                            Sleep(10)
                        }
                        if (hasMon) {
                            WinMove(wL, wT, wR - wL, wB - wT, "ahk_id " . hwnd)
                            Sleep(10)
                        }
                        WinMaximize("ahk_id " . hwnd)
                        if (WinExist("ahk_id " . hwnd) && WinGetMinMax("ahk_id " . hwnd) != 1)
                            DllCall("User32\ShowWindow", "Ptr", hwnd, "Int", 3) ; SW_MAXIMIZE 兜底
                    }
                } else if (snap.minMax == 0) {
                    if (curMinMax == 1) {
                        DllCall("User32\ShowWindow", "Ptr", hwnd, "Int", 1) ; SW_SHOWNORMAL
                        Sleep(10)
                    }
                    if (hasMon && snap.w > 60 && snap.h > 60 && snap.x > -10000 && snap.y > -10000) {
                        cx := 0, cy := 0, cw := 0, ch := 0
                        WinGetPos(&cx, &cy, &cw, &ch, "ahk_id " . hwnd)
                        if (Abs(cx - snap.x) > 2 || Abs(cy - snap.y) > 2 || Abs(cw - snap.w) > 2 || Abs(ch - snap.h) > 2) {
                            WinMove(snap.x, snap.y, snap.w, snap.h, "ahk_id " . hwnd)
                        }
                    }
                }
            }
            return true
        } catch {
            return false
        }
    }

    static ClearFromDesktopMinCache(hwndSet) {
        if (hwndSet.Count == 0 || this.lastDesktopMinimized.Count == 0)
            return

        emptyMons := []
        for monKey, prevList in this.lastDesktopMinimized {
            filtered := []
            for h in prevList {
                if (!hwndSet.Has(h) && WinExist("ahk_id " . h))
                    filtered.Push(h)
            }
            if (filtered.Length == 0)
                emptyMons.Push(monKey)
            else
                this.lastDesktopMinimized[monKey] := filtered
        }
        for monKey in emptyMons {
            if this.lastDesktopMinimized.Has(monKey)
                this.lastDesktopMinimized.Delete(monKey)
        }
    }

    ; --- Win+D 仅作用于当前鼠标所在屏幕：有窗口则最小化本屏窗口；无可见窗口且有最小化窗口则恢复本屏至原大小与位置 ---
    static ToggleShowDesktopOnMouseMonitor() {
        oldCoord := A_CoordModeMouse
        CoordMode("Mouse", "Screen")
        MouseGetPos(&mX, &mY)
        CoordMode("Mouse", oldCoord)

        ; 使用 Win32 原生 HMONITOR 句柄锁定鼠标所在显示器 (MONITOR_DEFAULTTONEAREST = 2)
        pt := ((mY & 0xFFFFFFFF) << 32) | (mX & 0xFFFFFFFF)
        targetMonHandle := DllCall("User32\MonitorFromPoint", "Int64", pt, "UInt", 2, "Ptr")
        if !targetMonHandle
            return

        this.PruneWinDState()

        myPID := ProcessExist()
        visibleWins   := []
        minimizedWins := []
        seenMinMap    := Map()

        for hwnd in WinGetList() {
            if !this.IsValidWinDWindow(hwnd, myPID)
                continue

            minMax := 0
            try minMax := WinGetMinMax("ahk_id " . hwnd)
            catch
                continue

            ; 对已被 Win+D 记录的最小化窗口优先使用快照里的显示器句柄 (避免跨屏最大化窗口 rcNormalPosition 偏移)
            winMonHandle := 0
            if (minMax == -1 && this.winDSnapshot.Has(hwnd)) {
                snapMon := this.winDSnapshot[hwnd].monHandle
                tmpL := 0, tmpT := 0, tmpR := 0, tmpB := 0
                if this.GetMonitorWorkAreaByHandle(snapMon, &tmpL, &tmpT, &tmpR, &tmpB)
                    winMonHandle := snapMon
            }
            if (!winMonHandle)
                winMonHandle := this.GetWindowMonitorHandle(hwnd)

            if (winMonHandle != targetMonHandle)
                continue

            if (minMax == -1) {
                minimizedWins.Push(hwnd)
                seenMinMap[hwnd] := true
            } else {
                visibleWins.Push({ hwnd: hwnd, minMax: minMax })
            }
        }

        ; 分支 A：当前鼠标所在屏幕仍有非最小化窗口 -> 仅最小化本屏窗口并记录本屏快照
        if (visibleWins.Length > 0) {
            fgHwnd         := DllCall("User32\GetForegroundWindow", "Ptr")
            minimizedCount := 0
            newOrder       := []
            newlyMinSet    := Map()
            newActive      := 0

            for idx, item in visibleWins {
                hwnd := item.hwnd
                snap := this.CaptureWinDSnapshot(hwnd, item.minMax, targetMonHandle, idx)

                if IsSet(WindowTileManager) {
                    WindowTileManager.CancelPendingAutoTile(hwnd)
                    WindowTileManager.CancelEnforceForHwnd(hwnd)
                }

                if this.MinimizeSingleWindow(hwnd) {
                    this.winDSnapshot[hwnd] := snap
                    newOrder.Push(hwnd)
                    newlyMinSet[hwnd] := true
                    minimizedCount++
                    if (hwnd == fgHwnd)
                        newActive := hwnd
                }
            }

            if (minimizedCount > 0) {
                this.ClearFromDesktopMinCache(newlyMinSet)
                this.RemoveHwndFromOtherWinDMonitors(targetMonHandle, newlyMinSet)

                ; 若当前屏幕此前仍有由 Win+D 最小化且未恢复的窗口，追加至列表尾部保持原有层级
                if (this.winDOrderByMon.Has(targetMonHandle)) {
                    for h in this.winDOrderByMon[targetMonHandle] {
                        if (!newlyMinSet.Has(h) && this.winDSnapshot.Has(h) && this.winDSnapshot[h].monHandle == targetMonHandle)
                            newOrder.Push(h)
                    }
                }
                this.winDOrderByMon[targetMonHandle]      := newOrder
                this.winDLastActiveByMon[targetMonHandle] := newActive ? newActive : newOrder[1]

                ; 仅当前台焦点原本就在被最小化的当前屏幕时，才切换至 Progman，避免干扰其它屏幕焦点
                if (fgHwnd && newlyMinSet.Has(fgHwnd) && WinExist("ahk_class Progman")) {
                    try WinActivate("ahk_class Progman")
                }
                SysUtils.ShowTip("🖥️ 已最小化当前屏幕的 " . minimizedCount . " 个窗口", 1400)
                return
            }

            SysUtils.ShowTip("⚠ 未能最小化当前屏幕窗口", 1200)
            return
        }

        ; 分支 B：当前屏幕无可见窗口且存在最小化窗口 -> 合并本屏 desktop.png 缓存并按逆 Z 序恢复原大小与位置
        if (this.lastDesktopMinimized.Has(targetMonHandle)) {
            for cachedHwnd in this.lastDesktopMinimized[targetMonHandle] {
                if (seenMinMap.Has(cachedHwnd) || !WinExist("ahk_id " . cachedHwnd))
                    continue
                if (this.winDSnapshot.Has(cachedHwnd) && this.winDSnapshot[cachedHwnd].monHandle != targetMonHandle)
                    continue
                if !this.IsValidWinDWindow(cachedHwnd, myPID)
                    continue
                minMax := 0
                try minMax := WinGetMinMax("ahk_id " . cachedHwnd)
                if (minMax == -1) {
                    minimizedWins.Push(cachedHwnd)
                    seenMinMap[cachedHwnd] := true
                }
            }
        }

        if (minimizedWins.Length > 0) {
            monOrder := this.winDOrderByMon.Has(targetMonHandle) ? this.winDOrderByMon[targetMonHandle] : []
            inOrderSet := Map()
            for h in monOrder {
                inOrderSet[h] := true
            }

            restoreQueue := []

            ; 1. 先恢复非本次 monOrder 记录的本屏最小化窗口 (如手动最小化或 desktop.png 最小化)
            idx := minimizedWins.Length
            while (idx >= 1) {
                hwnd := minimizedWins[idx]
                idx--
                if (!inOrderSet.Has(hwnd))
                    restoreQueue.Push(hwnd)
            }

            ; 2. 再按 monOrder 逆序恢复 (从底层到顶层)，还原当前屏幕最小化前的层叠先后顺序
            idx := monOrder.Length
            while (idx >= 1) {
                hwnd := monOrder[idx]
                idx--
                if (seenMinMap.Has(hwnd))
                    restoreQueue.Push(hwnd)
            }

            restoredCount   := 0
            topRestoredHwnd := 0
            restoredSet     := Map()

            for hwnd in restoreQueue {
                snap := this.winDSnapshot.Has(hwnd) ? this.winDSnapshot[hwnd] : ""
                if this.RestoreSingleWindow(hwnd, snap) {
                    restoredCount++
                    restoredSet[hwnd] := true
                    topRestoredHwnd := hwnd
                }
            }

            monLastActive := this.winDLastActiveByMon.Has(targetMonHandle) ? this.winDLastActiveByMon[targetMonHandle] : 0
            focusHwnd := 0
            if (monLastActive && restoredSet.Has(monLastActive) && WinExist("ahk_id " . monLastActive))
                focusHwnd := monLastActive
            else if (topRestoredHwnd && WinExist("ahk_id " . topRestoredHwnd))
                focusHwnd := topRestoredHwnd

            this.ClearFromDesktopMinCache(restoredSet)
            for h, _ in restoredSet {
                if this.winDSnapshot.Has(h)
                    this.winDSnapshot.Delete(h)
            }
            this.PruneWinDState()

            if (focusHwnd) {
                SysUtils.BringToTop(focusHwnd)
            }

            if (restoredCount > 0) {
                SysUtils.ShowTip("🔄 已恢复当前屏幕的 " . restoredCount . " 个窗口", 1400)
                return
            }
        }

        SysUtils.ShowTip("ℹ 当前屏幕没有可操作的窗口", 1200)
    }

    ; --- 解析屏幕坐标下方真正的顶层目标窗口 (兼容浮窗刚隐藏瞬间的 Z 序穿透) ---
    static ResolveTargetWindowAtPoint(mX, mY, rawHwnd := 0) {
        myPID := ProcessExist()

        if (rawHwnd && WinExist("ahk_id " . rawHwnd)) {
            rootHwnd := DllCall("User32\GetAncestor", "Ptr", rawHwnd, "UInt", 2, "Ptr")
            candHwnd := (rootHwnd && WinExist("ahk_id " . rootHwnd)) ? rootHwnd : rawHwnd
            if (this.IsValidNormalWindow(candHwnd, myPID))
                return candHwnd

            candPid := 0
            try candPid := WinGetPID("ahk_id " . candHwnd)
            if (candPid != myPID)
                return 0
        }

        for hwnd in WinGetList() {
            if !this.IsValidNormalWindow(hwnd, myPID)
                continue
            if (WinGetMinMax("ahk_id " . hwnd) == -1)
                continue
            try {
                WinGetPos(&wx, &wy, &ww, &wh, "ahk_id " . hwnd)
                if (mX >= wx && mX < wx + ww && mY >= wy && mY < wy + wh)
                    return hwnd
            }
        }
        return 0
    }

    ; --- 悬浮图标左键 (maximize.png) / 方向上键+左键：最大化鼠标所在的窗口；若已最大化则恢复正常大小 ---
    static MaximizeWindowUnderMouse(useFallbackActive := false) {
        global g_LastActiveTargetWin

        oldCoord := A_CoordModeMouse
        CoordMode("Mouse", "Screen")
        MouseGetPos(&mX, &mY, &rawHwnd)
        CoordMode("Mouse", oldCoord)

        targetHwnd := this.ResolveTargetWindowAtPoint(mX, mY, rawHwnd)

        if (!targetHwnd && useFallbackActive && IsSet(g_LastActiveTargetWin) && g_LastActiveTargetWin) {
            curMon := this.GetCurrentMouseMonitor()
            if (this.IsValidNormalWindow(g_LastActiveTargetWin)
             && WinGetMinMax("ahk_id " . g_LastActiveTargetWin) != -1
             && this.IsWindowOnMonitor(g_LastActiveTargetWin, curMon)) {
                targetHwnd := g_LastActiveTargetWin
            }
        }

        if (!targetHwnd || !WinExist("ahk_id " . targetHwnd)) {
            SysUtils.ShowTip("ℹ 当前鼠标位置无可用窗口", 1200)
            return
        }

        try {
            minMax := WinGetMinMax("ahk_id " . targetHwnd)
            if (minMax == -1) {
                WinRestore("ahk_id " . targetHwnd)
                minMax := 0
            }

            SysUtils.BringToTop(targetHwnd)

            if (minMax == 1) {
                WinRestore("ahk_id " . targetHwnd)
                if (WinExist("ahk_id " . targetHwnd) && WinGetMinMax("ahk_id " . targetHwnd) == 1) {
                    DllCall("User32\ShowWindow", "Ptr", targetHwnd, "Int", 9) ; SW_RESTORE 兜底
                }
                SysUtils.BringToTop(targetHwnd)
                SysUtils.ShowTip("🔄 已恢复当前窗口至正常大小", 1200)
            } else {
                WinMaximize("ahk_id " . targetHwnd)
                if (WinExist("ahk_id " . targetHwnd) && WinGetMinMax("ahk_id " . targetHwnd) != 1) {
                    DllCall("User32\ShowWindow", "Ptr", targetHwnd, "Int", 3) ; SW_MAXIMIZE 兜底
                }
                SysUtils.BringToTop(targetHwnd)
                SysUtils.ShowTip("⬜ 已最大化当前窗口", 1200)
            }
        } catch {
            SysUtils.ShowTip("❌ 窗口最大化/恢复失败", 1200)
        }
    }

    ; --- 悬浮图标 (desktop.png)：若当前屏幕有可见窗口则全部最小化；若已全部最小化则全部恢复原状 ---
    static MinimizeAllOnMouseMonitor() {
        oldCoord := A_CoordModeMouse
        CoordMode("Mouse", "Screen")
        MouseGetPos(&mX, &mY)
        CoordMode("Mouse", oldCoord)

        ; 使用 Win32 原生 HMONITOR 句柄精准锁定鼠标所在显示器 (MONITOR_DEFAULTTONEAREST = 2)
        pt := ((mY & 0xFFFFFFFF) << 32) | (mX & 0xFFFFFFFF)
        targetMonHandle := DllCall("User32\MonitorFromPoint", "Int64", pt, "UInt", 2, "Ptr")
        if !targetMonHandle
            return

        myPID := ProcessExist()
        visibleWins   := []
        minimizedWins := []
        seenMinMap    := Map()

        for hwnd in WinGetList() {
            if !this.IsValidNormalWindow(hwnd, myPID)
                continue

            minMax := 0
            try minMax := WinGetMinMax("ahk_id " . hwnd)
            catch
                continue

            title := ""
            try title := WinGetTitle("ahk_id " . hwnd)
            if (title == "")
                continue

            ; 跳过隶属于可见主窗口的子对话框 (主窗口最小化/恢复时会自动跟随)
            owner := DllCall("User32\GetWindow", "Ptr", hwnd, "UInt", 4, "Ptr")
            if (owner != 0 && DllCall("User32\IsWindowVisible", "Ptr", owner))
                continue

            winMonHandle := this.GetWindowMonitorHandle(hwnd)
            if (winMonHandle != targetMonHandle)
                continue

            if (minMax == -1) {
                minimizedWins.Push(hwnd)
                seenMinMap[hwnd] := true
            } else {
                visibleWins.Push(hwnd)
            }
        }

        ; 分支 A：鼠标所在屏幕仍有可见窗口 -> 将当前屏幕所有可见窗口最小化
        if (visibleWins.Length > 0) {
            minimizedCount := 0
            newlyMinimized := []
            newlyMinSet    := Map()

            for hwnd in visibleWins {
                try {
                    WinMinimize("ahk_id " . hwnd)
                    if (WinExist("ahk_id " . hwnd) && WinGetMinMax("ahk_id " . hwnd) != -1) {
                        DllCall("User32\ShowWindow", "Ptr", hwnd, "Int", 6) ; SW_MINIMIZE 兜底
                    }
                    if (WinExist("ahk_id " . hwnd) && WinGetMinMax("ahk_id " . hwnd) == -1) {
                        minimizedCount++
                        newlyMinimized.Push(hwnd)
                        newlyMinSet[hwnd] := true
                    }
                }
            }

            if (minimizedCount > 0) {
                ; 从其它显示器缓存中剔除本次在当前屏最小化的窗口，避免跨屏重复恢复
                for monKey, prevList in this.lastDesktopMinimized {
                    if (monKey == targetMonHandle)
                        continue
                    filtered := []
                    for h in prevList {
                        if !newlyMinSet.Has(h)
                            filtered.Push(h)
                    }
                    this.lastDesktopMinimized[monKey] := filtered
                }
                this.lastDesktopMinimized[targetMonHandle] := newlyMinimized
                SysUtils.ShowTip("🖥️ 已最小化当前屏幕的 " . minimizedCount . " 个窗口", 1500)
                return
            }
        }

        ; 分支 B：鼠标所在屏幕所有窗口均已最小化 -> 合并本屏缓存并按逆 Z 序全部恢复原状
        if (this.lastDesktopMinimized.Has(targetMonHandle)) {
            for cachedHwnd in this.lastDesktopMinimized[targetMonHandle] {
                if (seenMinMap.Has(cachedHwnd) || !WinExist("ahk_id " . cachedHwnd))
                    continue
                if !this.IsValidNormalWindow(cachedHwnd, myPID)
                    continue
                minMax := 0
                try minMax := WinGetMinMax("ahk_id " . cachedHwnd)
                if (minMax == -1) {
                    minimizedWins.Push(cachedHwnd)
                    seenMinMap[cachedHwnd] := true
                }
            }
        }

        if (minimizedWins.Length > 0) {
            restoredCount   := 0
            topRestoredHwnd := 0

            ; 逆序恢复 (从最底层到最顶层)，还原窗口原本的层叠先后顺序
            idx := minimizedWins.Length
            while (idx >= 1) {
                hwnd := minimizedWins[idx]
                idx--
                if !WinExist("ahk_id " . hwnd)
                    continue
                try {
                    WinRestore("ahk_id " . hwnd)
                    if (WinExist("ahk_id " . hwnd) && WinGetMinMax("ahk_id " . hwnd) == -1) {
                        DllCall("User32\ShowWindow", "Ptr", hwnd, "Int", 9) ; SW_RESTORE 兜底
                    }
                    if (WinExist("ahk_id " . hwnd) && WinGetMinMax("ahk_id " . hwnd) != -1) {
                        restoredCount++
                        topRestoredHwnd := hwnd
                    }
                }
            }

            if this.lastDesktopMinimized.Has(targetMonHandle) {
                this.lastDesktopMinimized.Delete(targetMonHandle)
            }

            if (topRestoredHwnd && WinExist("ahk_id " . topRestoredHwnd)) {
                SysUtils.BringToTop(topRestoredHwnd)
            }

            if (restoredCount > 0) {
                SysUtils.ShowTip("🔄 已恢复当前屏幕的 " . restoredCount . " 个窗口", 1500)
                return
            }
        }

        SysUtils.ShowTip("ℹ 当前屏幕没有可操作的窗口", 1200)
    }

    ; --- 唤醒并恢复所有最小化窗口 ---
    static RestoreAllMinimized() {
        restoredCount := 0
        for hwnd in WinGetList() {
            if (WinGetMinMax(hwnd) == -1) {
                title   := WinGetTitle(hwnd)
                class   := WinGetClass(hwnd)
                exStyle := WinGetExStyle(hwnd)
                
                if (title == "" || class == "Progman" || class == "WorkerW")
                    continue
                    
                if (exStyle & 0x00000080)
                    continue

                try {
                    WinRestore(hwnd)
                    restoredCount++
                }
            }
        }
        if (restoredCount > 0) {
            SysUtils.ShowTip("🔄 成功唤醒了 " restoredCount " 个最小化窗口")
        } else {
            SysUtils.ShowTip("ℹ 当前没有需要恢复的最小化窗口")
        }
    }

    ; --- 判断窗口是否为常规有窗口应用 (区别于无边框桌面栅栏/挂件/工具浮层/桌面附着层) ---
    static IsStandardAppWindow(hwnd) {
        if (!hwnd || !WinExist("ahk_id " . hwnd))
            return false

        title   := ""
        style   := 0
        exStyle := 0
        try {
            title   := Trim(WinGetTitle("ahk_id " . hwnd))
            style   := WinGetStyle("ahk_id " . hwnd)
            exStyle := WinGetExStyle("ahk_id " . hwnd)
        } catch {
            return false
        }

        ; 1. 无标题窗口视为无窗口组件或后台浮层
        if (title == "")
            return false

        ; 2. 子窗口 (WS_CHILD) 或无焦点浮层 (WS_EX_NOACTIVATE)
        if ((style & 0x40000000) || (exStyle & 0x08000000))
            return false

        hasAppWindow := (exStyle & 0x00040000) != 0  ; WS_EX_APPWINDOW
        isToolWindow := (exStyle & 0x00000080) != 0  ; WS_EX_TOOLWINDOW

        ; 3. 工具窗口且未声明为任务栏应用窗口 (常见于桌面栅栏/桌面插件/托盘挂件)
        if (isToolWindow && !hasAppWindow)
            return false

        ; 4. 检查父窗口/宿主窗口：附着于桌面 (Progman/WorkerW) 或隐藏宿主的非 APPWINDOW 浮窗
        parentHwnd := DllCall("User32\GetParent", "Ptr", hwnd, "Ptr")
        if (parentHwnd) {
            pCls := ""
            try pCls := WinGetClass("ahk_id " . parentHwnd)
            if (pCls == "Progman" || pCls == "WorkerW")
                return false
        }

        ownerHwnd := DllCall("User32\GetWindow", "Ptr", hwnd, "UInt", 4, "Ptr") ; GW_OWNER
        if (ownerHwnd && !hasAppWindow) {
            oCls := ""
            try oCls := WinGetClass("ahk_id " . ownerHwnd)
            if (oCls == "Progman" || oCls == "WorkerW" || !DllCall("User32\IsWindowVisible", "Ptr", ownerHwnd))
                return false
        }

        ; 5. 常规应用窗口判定：带标准标题栏与系统菜单，或显式声明为任务栏应用窗口且具备控制按钮
        hasCaption   := (style & 0x00C00000) == 0x00C00000  ; WS_CAPTION
        hasSysMenu   := (style & 0x00080000) != 0           ; WS_SYSMENU
        hasMinMaxBox := ((style & 0x00020000) != 0) || ((style & 0x00010000) != 0) ; WS_MINIMIZEBOX | WS_MAXIMIZEBOX

        if (hasCaption && hasSysMenu)
            return true
        if (hasAppWindow && (hasSysMenu || hasMinMaxBox))
            return true

        return false
    }

    ; --- 检查窗口是否命中快捷关闭黑名单 ---
    static IsWindowCloseBlacklisted(hwnd) {
        global CFG_CloseWindowBlacklist
        if (!hwnd || !WinExist("ahk_id " . hwnd))
            return false
        if (!IsSet(CFG_CloseWindowBlacklist) || !IsObject(CFG_CloseWindowBlacklist))
            return false

        procName := ""
        procPath := ""
        title    := ""
        cls      := ""
        try procName := WinGetProcessName("ahk_id " . hwnd)
        try procPath := WinGetProcessPath("ahk_id " . hwnd)
        try title    := Trim(WinGetTitle("ahk_id " . hwnd))
        try cls      := WinGetClass("ahk_id " . hwnd)

        for rule in CFG_CloseWindowBlacklist {
            if !IsObject(rule)
                continue

            matched := false
            if (rule.HasOwnProp("processPattern") && rule.processPattern != "") {
                if ((procName != "" && RegExMatch(procName, rule.processPattern))
                 || (procPath != "" && RegExMatch(procPath, rule.processPattern))) {
                    matched := true
                }
            }
            if (!matched && rule.HasOwnProp("classPattern") && rule.classPattern != "") {
                if (cls != "" && RegExMatch(cls, rule.classPattern))
                    matched := true
            }
            if (!matched)
                continue

            ; 命中规则后，先检查显式允许关闭的标题白名单 (例如 PecoFence Settings)
            if (rule.HasOwnProp("allowTitlePatterns") && IsObject(rule.allowTitlePatterns) && title != "") {
                for allowPat in rule.allowTitlePatterns {
                    if (allowPat != "" && RegExMatch(title, allowPat)) {
                        exStyle := 0
                        try exStyle := WinGetExStyle("ahk_id " . hwnd)
                        if !((exStyle & 0x00000080) && !(exStyle & 0x00040000))
                            return false
                    }
                }
            }

            mode := rule.HasOwnProp("mode") ? StrLower(String(rule.mode)) : "always"
            if (mode == "always") {
                return true
            } else if (mode == "windowless_only") {
                ; 仅拦截无标准窗口形态的组件，常规有窗口程序放行
                return !this.IsStandardAppWindow(hwnd)
            }
        }
        return false
    }

    ; --- 鼠标手势快捷关闭窗口 (支持 Menu+右键 / Win+右键 / Alt+右键 关闭固定悬浮面板) ---
    static CloseWindowUnderMouse(useBlacklist := true) {
        global CFG_CloseBlacklistShowTip
        MouseGetPos(,, &hoverWin)
        if !hoverWin
            return

        try {
            rootHwnd := DllCall("User32\GetAncestor", "Ptr", hoverWin, "UInt", 2, "Ptr")
            targetHwnd := (rootHwnd && WinExist("ahk_id " . rootHwnd)) ? rootHwnd : hoverWin

            ; 专属放行：固定悬浮图标面板 (RaymondPinnedCluster) 直接关闭取消固定
            tTitle := ""
            try tTitle := WinGetTitle("ahk_id " . targetHwnd)
            if (tTitle == "RaymondPinnedCluster") {
                WinClose("ahk_id " . targetHwnd)
                return
            }

            ; 避免误关脚本自身窗口
            if (WinGetPID("ahk_id " . targetHwnd) == ProcessExist())
                return

            ; 桌面与任务栏核心系统类保护 (同时校验原始句柄与顶层根句柄)
            for checkHwnd in (targetHwnd == hoverWin ? [targetHwnd] : [hoverWin, targetHwnd]) {
                cls := ""
                try cls := WinGetClass("ahk_id " . checkHwnd)
                if (cls == "Progman" || cls == "WorkerW" || cls == "Shell_TrayWnd"
                 || cls == "Shell_SecondaryTrayWnd" || cls == "Windows.UI.Core.CoreWindow"
                 || InStr(cls, "Tray") || cls == "XamlExplorerHostIslandWindow")
                    return
            }

            ; 黑名单拦截检查 (禁止关闭 PecoFence 无窗口桌面组件等，常规窗口如 PecoFence Settings 放行)
            if (useBlacklist && (this.IsWindowCloseBlacklisted(targetHwnd)
             || (hoverWin != targetHwnd && this.IsWindowCloseBlacklisted(hoverWin)))) {
                if (!IsSet(CFG_CloseBlacklistShowTip) || CFG_CloseBlacklistShowTip) {
                    SysUtils.ShowTip("🛡️ 已拦截关闭黑名单组件", 1000)
                }
                return
            }

            WinClose("ahk_id " . targetHwnd)
        } catch {
            SysUtils.ShowTip("❌ 关闭窗口失败")
        }
    }

    ; --- 鼠标手势 / 悬浮图标右键 (maximize.png) / 方向下键+左键：最小化鼠标所在的窗口 ---
    static MinimizeWindowUnderMouse(useFallbackActive := false) {
        global g_LastActiveTargetWin

        oldCoord := A_CoordModeMouse
        CoordMode("Mouse", "Screen")
        MouseGetPos(&mX, &mY, &rawHwnd)
        CoordMode("Mouse", oldCoord)

        targetHwnd := this.ResolveTargetWindowAtPoint(mX, mY, rawHwnd)

        if (!targetHwnd && useFallbackActive && IsSet(g_LastActiveTargetWin) && g_LastActiveTargetWin) {
            curMon := this.GetCurrentMouseMonitor()
            if (this.IsValidNormalWindow(g_LastActiveTargetWin)
             && WinGetMinMax("ahk_id " . g_LastActiveTargetWin) != -1
             && this.IsWindowOnMonitor(g_LastActiveTargetWin, curMon)) {
                targetHwnd := g_LastActiveTargetWin
            }
        }

        if (!targetHwnd || !WinExist("ahk_id " . targetHwnd)) {
            if (useFallbackActive)
                SysUtils.ShowTip("ℹ 当前鼠标位置无可用窗口", 1200)
            return
        }

        try {
            minMax := WinGetMinMax("ahk_id " . targetHwnd)
            if (minMax == -1) {
                if (useFallbackActive)
                    SysUtils.ShowTip("🔽 当前窗口已是最小化状态", 1200)
                return
            }

            WinMinimize("ahk_id " . targetHwnd)
            if (WinExist("ahk_id " . targetHwnd) && WinGetMinMax("ahk_id " . targetHwnd) != -1) {
                DllCall("User32\ShowWindow", "Ptr", targetHwnd, "Int", 6) ; SW_MINIMIZE 兜底
            }

            if (useFallbackActive)
                SysUtils.ShowTip("🔽 已最小化当前窗口", 1200)
        } catch {
            SysUtils.ShowTip("❌ 最小化窗口失败", 1200)
        }
    }

    ; --- 鼠标手势快捷最大化 / 还原窗口 (未激活后台窗口同步置顶激活) ---
    static ToggleMaximizeUnderMouse() {
        oldCoord := A_CoordModeMouse
        CoordMode("Mouse", "Screen")
        MouseGetPos(&mX, &mY, &rawHwnd)
        CoordMode("Mouse", oldCoord)

        targetHwnd := this.ResolveTargetWindowAtPoint(mX, mY, rawHwnd)
        if (!targetHwnd || !WinExist("ahk_id " . targetHwnd))
            return

        try {
            minMax := WinGetMinMax("ahk_id " . targetHwnd)
            if (minMax == -1) {
                WinRestore("ahk_id " . targetHwnd)
                minMax := 0
            }

            ; 先将后台未激活窗口前置并激活，防止仅在原 Z 序层级最大化导致仍被其他窗口遮挡
            SysUtils.BringToTop(targetHwnd)

            if (minMax == 1) {
                WinRestore("ahk_id " . targetHwnd)
                if (WinExist("ahk_id " . targetHwnd) && WinGetMinMax("ahk_id " . targetHwnd) == 1) {
                    DllCall("User32\ShowWindow", "Ptr", targetHwnd, "Int", 9) ; SW_RESTORE 兜底
                }
            } else {
                WinMaximize("ahk_id " . targetHwnd)
                if (WinExist("ahk_id " . targetHwnd) && WinGetMinMax("ahk_id " . targetHwnd) != 1) {
                    DllCall("User32\ShowWindow", "Ptr", targetHwnd, "Int", 3) ; SW_MAXIMIZE 兜底
                }
            }

            ; 再次确认窗口处于 Z 序最顶端与前台激活状态
            SysUtils.BringToTop(targetHwnd)
        } catch {
            SysUtils.ShowTip("❌ 窗口操作失败")
        }
    }
}

; ==============================================================================
;           【鼠标手势与窗口轮换原生热键映射】
; ==============================================================================

!RButton::
#RButton::WindowCycle.CloseWindowUnderMouse()

+RButton::WindowCycle.MinimizeWindowUnderMouse()

+LButton::WindowCycle.ToggleMaximizeUnderMouse()

; #LButton 已迁移至 Z-Modules\Hotkeys.ahk ($#LButton::HandleWinLButton)，实现与 Menu+左键一致的槽位窗口切换与长按窗口列表
#`::WindowCycle.Cycle()

#j::WindowCycle.RestoreAllMinimized()

; 全局别名与悬浮图标触发入口
CycleMonitorWindows(*)            => WindowCycle.Cycle()
ResetCycleState()                 => WindowCycle.ResetState()
TriggerToggleShowDesktopMonitor(*) => WindowCycle.ToggleShowDesktopOnMouseMonitor()

TriggerMaximizeWindow(*) {
    RadialCluster.HideAll()
    Sleep(30)
    WindowCycle.MaximizeWindowUnderMouse(true)
}

TriggerMinimizeWindow(*) {
    RadialCluster.HideAll()
    Sleep(30)
    WindowCycle.MinimizeWindowUnderMouse(true)
}

TriggerMinimizeMonitorAll(*) {
    RadialCluster.HideAll()
    Sleep(25)
    WindowCycle.MinimizeAllOnMouseMonitor()
}