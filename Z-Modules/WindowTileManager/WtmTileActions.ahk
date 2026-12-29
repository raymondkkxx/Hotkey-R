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

        wL := 0, wT := 0, wR := 0, wB := 0
        isVertical := false
        if MonitorGetWorkArea(mon, &wL, &wT, &wR, &wB)
            isVertical := ((wR - wL) < (wB - wT))
        order := WtmGeometry.BuildSlotCycleOrder(slotCount, isVertical)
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
                targetSlotIdx := (splitCount == 4 || (splitCount == 6 && !isVertical)) ? 3 : 2
            else if (direction == "Up")
                targetSlotIdx := 1
            else if (direction == "Down")
                targetSlotIdx := (splitCount == 6 && isVertical) ? 3 : (splitCount == 5) ? 5 : 2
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
                    ; 列优先顺序：1=左上, 2=左下, 3=右上, 4=右下
                    col := (curSlotIdx - 1) // 2
                    row := Mod(curSlotIdx - 1, 2)
                    if (direction == "Left")
                        col := Max(0, col - 1)
                    else if (direction == "Right")
                        col := Min(1, col + 1)
                    else if (direction == "Up")
                        row := Max(0, row - 1)
                    else if (direction == "Down")
                        row := Min(1, row + 1)
                    targetSlotIdx := (col * 2) + row + 1

                case 5:
                    if (direction == "Left")
                        targetSlotIdx := Max(1, curSlotIdx - 1)
                    else if (direction == "Right")
                        targetSlotIdx := Min(5, curSlotIdx + 1)

                case 6:
                    if (!isVertical) {
                        ; 列优先顺序：1=左上, 2=左下, 3=中上, 4=中下, 5=右上, 6=右下
                        col := (curSlotIdx - 1) // 2
                        row := Mod(curSlotIdx - 1, 2)
                        if (direction == "Left")
                            col := Max(0, col - 1)
                        else if (direction == "Right")
                            col := Min(2, col + 1)
                        else if (direction == "Up")
                            row := Max(0, row - 1)
                        else if (direction == "Down")
                            row := Min(1, row + 1)
                        targetSlotIdx := (col * 2) + row + 1
                    } else {
                        ; 竖屏保持行优先：1=左上, 2=右上, 3=左中, 4=右中, 5=左下, 6=右下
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
            ; 6槽位中，居中槽位 (横屏为 3=中上/4=中下，竖屏为 3=左中/4=右中) 置于两侧槽位之上
            midSlotA := 3
            midSlotB := 4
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

        clockwiseOrder := WtmGeometry.BuildSlotCycleOrder(splitCount, isVertical)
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

    static MinimizeSlotToDesktop(slotList, candidates, curMon, splitCount, isGlobalFallback, isMaximizedMode, targetSlotIdx, workW, workH) {
        minimizeTargets := []
        seenTargets := Map()

        idx := slotList.Length
        while (idx >= 1) {
            h := slotList[idx]
            idx--
            if (h && !seenTargets.Has(h) && WinExist("ahk_id " . h) && !WtmState.pinnedWindows.Has(h) && WtmWinUtil.IsValidWindowForEvacuate(h)) {
                seenTargets[h] := true
                minimizeTargets.Push(h)
            }
        }

        ; 补充清理轮换期间新进入该槽位的非置顶可见窗口 (排除覆盖全屏的最大化窗口以免影响其他槽位)
        if (!isGlobalFallback && !isMaximizedMode && targetSlotIdx > 0) {
            idx := candidates.Length
            while (idx >= 1) {
                h := candidates[idx]
                idx--
                if (!h || seenTargets.Has(h) || WtmState.pinnedWindows.Has(h))
                    continue
                if (WtmWinUtil.IsWindowCoveringScreen(h, workW, workH))
                    continue
                if (WtmGeometry.GetWindowSlotIndex(h, curMon, splitCount) == targetSlotIdx && WtmWinUtil.IsValidWindowForEvacuate(h)) {
                    seenTargets[h] := true
                    minimizeTargets.Push(h)
                }
            }
        }

        for h in minimizeTargets {
            if (!h || !WinExist("ahk_id " . h))
                continue
            WtmState.MarkManuallyManaged(h)
            try {
                if (WinGetMinMax("ahk_id " . h) != -1) {
                    DllCall("User32\ShowWindow", "Ptr", h, "Int", 7) ; SW_SHOWMINNOACTIVE，避免底层窗口闪现或抢焦点
                    if (WinExist("ahk_id " . h) && WinGetMinMax("ahk_id " . h) != -1) {
                        WinMinimize("ahk_id " . h)
                    }
                    if (WinExist("ahk_id " . h) && WinGetMinMax("ahk_id " . h) != -1) {
                        DllCall("User32\ShowWindow", "Ptr", h, "Int", 6) ; SW_MINIMIZE 兜底
                    }
                }
            }
        }
    }

    static CycleSlotUnderMouse(preserveSize := false, showDesktopAfterAll := false) {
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

        ; 刚切换至槽位桌面且指针仍停留在空白桌面时，沿用当前屏幕分屏模式防止 6 槽位等布局误重判
        isRecentSameMonCycle := !isValidHover
                             && (WtmState.slotCycleLastTick > 0)
                             && ((A_TickCount - WtmState.slotCycleLastTick) <= WtmState.SLOT_CYCLE_TIMEOUT_MS)
                             && (WtmState.slotCycleList.Length > 0)
                             && (InStr(WtmState.slotCycleKey, curMon . "_") == 1)
                             && WtmState.lastSplitModes.Has(curMon)
                             && (WtmState.lastSplitModes[curMon] > 1)
        if (isRecentSameMonCycle) {
            splitCount := WtmState.lastSplitModes[curMon]
        } else {
            splitCount := WtmGeometry.DetectLayoutForCycle(curMon, (isValidHover && !isHoverCovering) ? hoverWin : 0, isHoverCovering ? 0 : hoverMinMax)
        }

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
        minContinueLen := showDesktopAfterAll ? 1 : 2
        isContinuing := (WtmState.slotCycleKey == cycleKey)
                     && (WtmState.slotCycleLastTick > 0)
                     && ((now - WtmState.slotCycleLastTick) <= WtmState.SLOT_CYCLE_TIMEOUT_MS)
                     && (WtmState.slotCycleList.Length >= minContinueLen)

        if (isContinuing) {
            validList := []
            for h in WtmState.slotCycleList {
                if (WinExist("ahk_id " . h) && !WtmState.pinnedWindows.Has(h))
                    validList.Push(h)
            }
            WtmState.slotCycleList := validList

            if (WtmState.slotCycleList.Length == 0 || (!showDesktopAfterAll && WtmState.slotCycleList.Length <= 1)) {
                WtmState.ResetSlotCycle()
                SysUtils.ShowTip(isGlobalFallback ? "ℹ️ 当前屏幕无被覆盖或最小化窗口" : "ℹ️ 当前槽位无被覆盖窗口", 1000)
                return
            }

            maxCycleIndex := showDesktopAfterAll ? (WtmState.slotCycleList.Length + 1) : WtmState.slotCycleList.Length
            WtmState.slotCycleIndex++
            if (WtmState.slotCycleIndex > maxCycleIndex)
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

            if (!startAtFirst && slotWins.Length <= 1 && !showDesktopAfterAll) {
                WtmState.ResetSlotCycle()
                SysUtils.ShowTip(isGlobalFallback ? "ℹ️ 当前屏幕无被覆盖或最小化窗口" : "ℹ️ 当前槽位无被覆盖窗口", 1000)
                return
            }

            WtmState.slotCycleList  := slotWins
            WtmState.slotCycleKey   := cycleKey
            WtmState.slotCycleIndex := startAtFirst ? 1 : 2
        }

        if (showDesktopAfterAll && WtmState.slotCycleIndex == WtmState.slotCycleList.Length + 1) {
            this.MinimizeSlotToDesktop(WtmState.slotCycleList, candidates, curMon, splitCount, isGlobalFallback, isMaximizedMode, targetSlotIdx, workW, workH)
            WtmState.slotCycleLastTick := A_TickCount
            WtmState.SetSlotCycleResetTimer(-WtmState.SLOT_CYCLE_TIMEOUT_MS)
            SysUtils.ShowTip((isGlobalFallback || isMaximizedMode) ? "🖥️ [桌面] 已显示当前屏幕桌面" : "🖥️ [桌面] 已显示该槽位桌面", 1400)
            return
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