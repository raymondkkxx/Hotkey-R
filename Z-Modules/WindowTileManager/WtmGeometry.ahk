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
                slots.Push({ x: left,            y: top + h1 + gap, w: w1, h: h2 })  ; 2: 左下
                slots.Push({ x: left + w1 + gap, y: top,            w: w2, h: h1 })  ; 3: 右上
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
                    slots.Push({ x: xLeft,  y: y2,  w: w1,   h: h2 })  ; 2: 左下 (1/4屏面积)
                    slots.Push({ x: xMid,   y: top, w: wMid, h: h1 })  ; 3: 中上 (1/4屏面积, 居中叠加)
                    slots.Push({ x: xMid,   y: y2,  w: wMid, h: h2 })  ; 4: 中下 (1/4屏面积, 居中叠加)
                    slots.Push({ x: xRight, y: top, w: w2,   h: h1 })  ; 5: 右上 (1/4屏面积)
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

                    slots.Push({ x: left, y: yTop, w: w1, h: h1 })    ; 1: 左上
                    slots.Push({ x: x2,   y: yTop, w: w2, h: h1 })    ; 2: 右上
                    slots.Push({ x: left, y: yMid, w: w1, h: hMid })  ; 3: 左中
                    slots.Push({ x: x2,   y: yMid, w: w2, h: hMid })  ; 4: 右中
                    slots.Push({ x: left, y: yBot, w: w1, h: h2 })    ; 5: 左下
                    slots.Push({ x: x2,   y: yBot, w: w2, h: h2 })    ; 6: 右下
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

    static BuildSlotCycleOrder(slotCount, isVertical := false) {
        if (slotCount == 4)
            return [1, 3, 4, 2]       ; 2x2 网格：左上(1) -> 右上(3) -> 右下(4) -> 左下(2) (顺时针)
        if (slotCount == 6)
            return isVertical ? [1, 2, 4, 6, 5, 3] : [1, 3, 5, 6, 4, 2] ; 竖屏: 左上->右上->右中->右下->左下->左中；横屏: 左上->中上->右上->右下->中下->左下 (顺时针)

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

        ; 6槽位按「左上-左下-中上-中下-右上-右下」填充时，前 2 个窗口尚未占据中列；
        ; 若当前屏幕已处于 6 槽位且仅存在 ≤2 个 1/4 尺寸窗口，保持 6 槽位避免被误降级为 4 槽位
        if (bestMode == 4 && countMap[4] <= 2 && matchedTotal == countMap[4]
         && WtmState.lastSplitModes.Has(targetMon) && WtmState.lastSplitModes[targetMon] == 6) {
            return 6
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