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