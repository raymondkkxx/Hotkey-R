#Requires AutoHotkey v2.0
; ==============================================================================
; 文件: Z-Modules\WindowTileManager.ahk
; 说明: 桌面多窗口智能分屏平铺、新窗口自适应(支持5/6重叠分屏按激活顺序吸附)、槽位固定置顶(12px间隙/即刻疏散)、普通窗口1px间隙(6分屏左右30px间隙)、即时尺寸解绑、释放槽位优先承接与单槽位被覆盖窗口轮换
; 修复:
;   1. 彻底隔离置顶窗口所在槽位：任何窗口激活(含Win+Tab弹跳)、单槽位兜底唤醒、全槽位顺时针轮转均严禁进入置顶槽位，确保置顶窗口下方零窗口残留
;   2. 增强 TogglePinHoverWindow 置顶后的底层疏散复检，防止异步重绘窗口滞留置顶槽位
;   3. 支持 CycleSlotUnderMouse(preserveSize := true)：鼠标侧键 + 左键短击时严格保持目标窗口原有尺寸，即使存在全屏窗口也不触发自动全屏
;   4. 支持 F2+5 (5窗重叠堆叠) 与 F2+6 (6窗居中叠加，左右边缘保持30px间隙) 识别，新窗口严格按窗口激活先后顺序自动吸附对应槽位
; ==============================================================================

class WindowTileManager {
    static DEFAULT_SPLIT_MODE := 4   ; 默认分屏槽位数 (4槽位: 2×2 田字网格)
    static lastSplitModes     := Map()
    static processedHwnds     := Map()
    static pinnedWindows      := Map()   ; hwnd -> { mon: curMon, slotIdx: sIdx, slot: targetSlot, time: tick, w: cardW, h: cardH, graceTime: tick }
    static PINNED_GAP         := 12      ; 置顶卡片窗口内缩间距 (像素)
    static NORMAL_GAP         := 1       ; 普通非置顶窗口之间的物理间距 (像素)
    static SPLIT6_CENTER_GAP  := 30      ; 6槽位分屏下左右两侧窗口之间的水平间隙 (像素)

    ; 刚释放置顶的槽位记忆（确保新窗口绝对优先占领此槽位）
    static recentlyVacatedSlots := Map() ; mon -> slotIdx

    ; Win+Tab / Task View 状态捕获与槽位历史快照
    static isTaskViewActive             := false
    static taskViewTime                 := 0
    static lastActiveHwndBeforeTaskView := 0
    static lastActiveSlotBeforeTaskView := 0
    static slotTopWinBeforeTaskView     := Map() ; "mon_slotIdx" -> hwnd
    static slotLastActiveTime           := Map() ; "mon_slotIdx" -> 激活顺序时间戳

    ; 单槽位 Z-序被覆盖窗口轮换引擎状态 (` + 鼠标左键 / 侧键 + 鼠标左键短击)
    static SLOT_CYCLE_TIMEOUT_MS     := 5000 ; 超过5秒未继续点击则重置轮换快照
    static slotCycleList             := []
    static slotCycleIndex            := 0
    static slotCycleLastTick         := 0
    static slotCycleKey              := ""
    static suppressAutoResizeHwnd    := 0
    static suppressAutoResizeUntil   := 0

    ; ==========================================================================
    ;   【按槽位顺时针(左->右) / 逆时针(右->左)移动目标窗口】
    ; ==========================================================================

    static MoveWindowSlotCounterClockwise() {
        this.MoveWindowBySlotStep(-1)
    }

    static MoveWindowSlotClockwise() {
        this.MoveWindowBySlotStep(1)
    }

    static MoveWindowBySlotStep(step := 1) {
        ; 1. 优先锁定鼠标悬停下的窗口，其次回退到当前活动窗口
        oldCoord := A_CoordModeMouse
        CoordMode("Mouse", "Screen")
        MouseGetPos(&mX, &mY, &rawHwnd)
        CoordMode("Mouse", oldCoord)

        targetHwnd := 0
        if (rawHwnd) {
            rootHwnd := DllCall("User32\GetAncestor", "Ptr", rawHwnd, "UInt", 2, "Ptr")
            candHwnd := (rootHwnd && WinExist("ahk_id " . rootHwnd)) ? rootHwnd : rawHwnd
            if this.IsValidWindowForEvacuate(candHwnd)
                targetHwnd := candHwnd
        }

        if (!targetHwnd) {
            actHwnd := WinActive("A")
            if (actHwnd && this.IsValidWindowForEvacuate(actHwnd))
                targetHwnd := actHwnd
        }

        if (!targetHwnd || !WinExist("ahk_id " . targetHwnd)) {
            SysUtils.ShowTip("ℹ 当前无可用移动窗口", 1200)
            return
        }

        mon := this.GetWindowMonitor(targetHwnd)
        slots := this.GetActiveMonitorSlots(mon)
        slotCount := slots.Length
        if (slotCount < 2) {
            SysUtils.ShowTip("ℹ 当前屏幕至少需要 2 个分屏槽位", 1200)
            return
        }

        ; 2. 确定当前窗口所在槽位 (若未匹配到具体槽位则从第 1 槽位起算)
        curSlotIdx := this.GetWindowSlotIndex(targetHwnd, mon)
        if (curSlotIdx < 1 || curSlotIdx > slotCount)
            curSlotIdx := 1

        ; 3. 构造槽位循环序：横向布局(2/3/5)天然为从左到右；网格布局(4/6)映射为顺时针环形序
        order := this.BuildSlotCycleOrder(slotCount)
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

        ; 4. 若窗口处于最大化/最小化则先恢复正常态，再移动至目标槽位
        try {
            if (WinGetMinMax("ahk_id " . targetHwnd) != 0)
                WinRestore("ahk_id " . targetHwnd)

            WinMove(targetSlot.x, targetSlot.y, targetSlot.w, targetSlot.h, "ahk_id " . targetHwnd)
            this.slotLastActiveTime[mon . "_" . targetSlotIdx] := A_TickCount

            ; 同步更新置顶(Pin)窗口缓存坐标与槽位
            if (this.pinnedWindows.Has(targetHwnd)) {
                p := this.pinnedWindows[targetHwnd]
                p.mon := mon
                p.slotIdx := targetSlotIdx
                p.slot := targetSlot
                p.w := targetSlot.w
                p.h := targetSlot.h
                p.graceTime := A_TickCount + 800
            }

            SysUtils.BringToTop(targetHwnd)
            arrowIcon := (step >= 0) ? "➡️ 顺时针/右移至槽位 " : "⬅️ 逆时针/左移至槽位 "
            SysUtils.ShowTip(arrowIcon . targetSlotIdx . "/" . slotCount, 1000)
        } catch {
            SysUtils.ShowTip("❌ 移动窗口槽位失败", 1200)
        }
    }

    static BuildSlotCycleOrder(slotCount) {
        if (slotCount == 4)
            return [1, 2, 4, 3]       ; 2x2 网格：左上 -> 右上 -> 右下 -> 左下 (顺时针)
        if (slotCount == 6)
            return [1, 2, 3, 6, 5, 4] ; 2x3 网格：上排左中右 -> 下排右中左 (顺时针)

        order := []
        Loop slotCount
            order.Push(A_Index)
        return order
    }

    static GetActiveMonitorSlots(mon) {
        ; 若 WindowTileManager 内部已缓存当前屏幕槽位表则直接读取；否则按当前屏幕窗口数回退生成 2/3 分屏槽位
        if (this.HasOwnProp("monitorSlots") && IsObject(this.monitorSlots) && this.monitorSlots.Has(mon)) {
            cached := this.monitorSlots[mon]
            if (IsObject(cached) && cached.Length >= 2)
                return cached
        }

        MonitorGetWorkArea(mon, &wL, &wT, &wR, &wB)
        totalW := wR - wL
        totalH := wB - wT

        ; 检查当前屏幕是否存在已对齐的 3 槽位窗口，否则默认 2 槽位左右分屏
        count := 2
        for hwnd in WinGetList() {
            if !this.IsValidWindowForEvacuate(hwnd)
                continue
            if (this.GetWindowMonitor(hwnd) != mon)
                continue
            try {
                WinGetPos(,, &ww, , "ahk_id " . hwnd)
                if (Abs(ww - (totalW // 3)) <= 35) {
                    count := 3
                    break
                }
            }
        }

        slots := []
        slotW := totalW // count
        Loop count {
            sx := wL + (A_Index - 1) * slotW
            sw := (A_Index == count) ? (wR - sx) : slotW
            slots.Push({ x: sx, y: wT, w: sw, h: totalH })
        }
        return slots
    }

    ; ==============================================================================
    ;           【一、 系统级 ShellHook 监听与自适应 / 焦点避让 / 巡检引擎】
    ; ==============================================================================

    static InitShellHook() {
        ; 预设所有物理显示器的默认分屏状态为 4 槽位
        Loop MonitorGetCount() {
            this.lastSplitModes[A_Index] := this.DEFAULT_SPLIT_MODE
        }

        DllCall("User32\RegisterShellHookWindow", "Ptr", A_ScriptHwnd)
        static msgId := DllCall("User32\RegisterWindowMessage", "Str", "SHELLHOOK", "UInt")
        OnMessage(msgId, (wParam, lParam, *) => WindowTileManager.OnShellHook(wParam, lParam))

        ; 高频巡检：监听置顶窗口尺寸是否被手动拖拽改变
        SetTimer(() => WindowTileManager.TrackPinnedWindows(), 180)
    }

    static NotifyTaskView() {
        this.isTaskViewActive := true
        this.taskViewTime := A_TickCount

        actHwnd := WinActive("A")
        if (actHwnd && WinExist("ahk_id " . actHwnd)) {
            this.lastActiveHwndBeforeTaskView := actHwnd
            curMon := this.GetWindowMonitor(actHwnd)
            this.lastActiveSlotBeforeTaskView := this.GetWindowSlotIndex(actHwnd, curMon)
        }

        this.slotTopWinBeforeTaskView := Map()
        Loop MonitorGetCount() {
            mon := A_Index
            candidates := this.GetCandidateWindows(mon)
            for h in candidates {
                if (this.pinnedWindows.Has(h))
                    continue
                minMax := 0
                try minMax := WinGetMinMax("ahk_id " . h)
                catch
                    continue
                if (minMax != 0)
                    continue
                sIdx := this.GetWindowSlotIndex(h, mon)
                if (sIdx == 0)
                    continue
                key := mon . "_" . sIdx
                if !this.slotTopWinBeforeTaskView.Has(key) {
                    this.slotTopWinBeforeTaskView[key] := h
                }
            }
        }
    }

    static OnShellHook(wParam, lParam) {
        global g_IsScriptPaused
        if (g_IsScriptPaused || A_IsSuspended || A_IsPaused)
            return

        if (wParam == 1 && lParam) {
            ; 1 = HSHELL_WINDOWCREATED (新窗口创建自适应)
            SetTimer(() => WindowTileManager.HandleAutoTile(lParam), -40)
        } else if ((wParam == 4 || wParam == 32772) && lParam) {
            ; 4 = HSHELL_WINDOWACTIVATED, 32772 = HSHELL_RUDEAPPACTIVATED
            class := ""
            try class := WinGetClass("ahk_id " . lParam)
            if (class == "MultitaskingViewFrame" || class == "XamlExplorerHostIslandWindow" || InStr(class, "TaskView")) {
                this.NotifyTaskView()
                return
            }

            SetTimer(() => WindowTileManager.HandleWindowActivated(lParam), -50)
        }
    }

    ; --- 获取指定显示器当前所有置顶窗口占用的槽位映射 (slotIdx -> pinnedHwnd) ---
    static GetPinnedSlotMap(mon) {
        this.CleanPinnedWindows()
        pinnedSlotMap := Map()
        for pHwnd, pData in this.pinnedWindows {
            if (pData.mon == mon) {
                pinnedSlotMap[pData.slotIdx] := pHwnd
            }
        }
        return pinnedSlotMap
    }

    ; --- 从非置顶槽位中选择最优目标槽位 (优先空槽位，其次最久未使用槽位) ---
    static PickBestNonPinnedSlot(mon, slots, excludeSlotIdx := 0, excludeHwnd := 0) {
        pinnedSlotMap := this.GetPinnedSlotMap(mon)
        eligibleSlots := []
        for sIdx, s in slots {
            if (sIdx == excludeSlotIdx || pinnedSlotMap.Has(sIdx))
                continue
            eligibleSlots.Push(sIdx)
        }

        if (eligibleSlots.Length == 0)
            return 0

        candidates := this.GetCandidateWindows(mon)
        bestTargetSlotIdx := eligibleSlots[1]
        oldestTime := 0x7FFFFFFFFFFFFFFF

        for sIdx in eligibleSlots {
            sKey := mon . "_" . sIdx
            lastTime := this.slotLastActiveTime.Has(sKey) ? this.slotLastActiveTime[sKey] : 0

            hasAnyWin := false
            for h in candidates {
                if (h == excludeHwnd || this.pinnedWindows.Has(h))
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

    ; --- 巡检定时器入口 ---
    static TrackPinnedWindows() {
        global g_IsScriptPaused
        if (g_IsScriptPaused || A_IsSuspended || A_IsPaused)
            return

        if (GetKeyState("LButton", "P") || this.isTaskViewActive || WinActive("ahk_class MultitaskingViewFrame"))
            return

        this.SyncPinnedWindowsState()
    }

    ; --- 核心同步器：全量同步并纠正置顶窗口状态（在 HandleAutoTile 前会强制即时同步调用）---
    static SyncPinnedWindowsState() {
        if (this.pinnedWindows.Count == 0)
            return

        this.CleanPinnedWindows()

        for pHwnd, pData in this.pinnedWindows.Clone() {
            if !WinExist("ahk_id " . pHwnd)
                continue

            if (pData.HasOwnProp("graceTime") && A_TickCount < pData.graceTime)
                continue

            minMax := 0
            try minMax := WinGetMinMax("ahk_id " . pHwnd)
            catch {
                this.pinnedWindows.Delete(pHwnd)
                continue
            }

            if (minMax == -1)
                continue

            if (minMax == 1) {
                this.recentlyVacatedSlots[pData.mon] := pData.slotIdx
                this.UnpinWindow(pHwnd, false)
                continue
            }

            try {
                wx := 0, wy := 0, ww := 0, wh := 0
                WinGetPos(&wx, &wy, &ww, &wh, "ahk_id " . pHwnd)
                if (wx <= -1000 || wy <= -1000)
                    continue

                ; 1. 改变置顶窗口大小检测：偏差超过 18px 阈值，立刻解除置顶，并记录此槽位被释放
                if (pData.HasOwnProp("w") && pData.HasOwnProp("h")) {
                    if (Abs(ww - pData.w) > 18 || Abs(wh - pData.h) > 18) {
                        this.recentlyVacatedSlots[pData.mon] := pData.slotIdx
                        this.UnpinWindow(pHwnd, false)
                        continue
                    }
                }

                ; 2. 检查位置变动
                curMon := this.GetWindowMonitor(pHwnd)
                wL := 0, wT := 0, wR := 0, wB := 0
                if !MonitorGetWorkArea(curMon, &wL, &wT, &wR, &wB)
                    continue

                splitCount := this.lastSplitModes.Has(curMon) ? this.lastSplitModes[curMon] : this.DEFAULT_SPLIT_MODE
                slots := this.CalculateSlots(splitCount, wL, wT, wR - wL, wB - wT, (wR - wL) < (wB - wT))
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
                    this.recentlyVacatedSlots[pData.mon] := pData.slotIdx

                    pData.mon := curMon
                    pData.slotIdx := newSlotIdx
                    pData.slot := slots[newSlotIdx]
                    pData.time := A_TickCount
                    pData.graceTime := A_TickCount + 800

                    tSlot := slots[newSlotIdx]
                    cardGap := this.PINNED_GAP
                    comp := this.GetDwmFrameCompensation(pHwnd)
                    finalX := (tSlot.x + cardGap) - comp.left
                    finalY := (tSlot.y + cardGap) - comp.top
                    finalW := (tSlot.w - cardGap * 2) + comp.left + comp.right
                    finalH := (tSlot.h - cardGap * 2) + comp.top + comp.bottom
                    WinMove(finalX, finalY, finalW, finalH, "ahk_id " . pHwnd)

                    actW := 0, actH := 0
                    WinGetPos(,, &actW, &actH, "ahk_id " . pHwnd)
                    pData.w := actW
                    pData.h := actH

                    this.EvacuateSlot(curMon, newSlotIdx, pHwnd)
                }
            }
        }
    }

    ; --- 焦点切换监听：支持 Win+Tab 激活底层窗口自动转移至最久未使用的非置顶槽位，并绝对保护置顶槽位不被侵入 ---
    static HandleWindowActivated(hwnd) {
        if (!hwnd || !WinExist("ahk_id " . hwnd))
            return

        this.CleanPinnedWindows()
        if (this.pinnedWindows.Has(hwnd))
            return

        if !this.IsValidWindowForEvacuate(hwnd)
            return

        if (this.suppressAutoResizeHwnd == hwnd && A_TickCount <= this.suppressAutoResizeUntil) {
            this.suppressAutoResizeHwnd := 0
            return
        }

        minMax := 0
        try minMax := WinGetMinMax("ahk_id " . hwnd)
        catch
            return

        ; 【关键屏障 1】：若激活窗口处于最大化状态，平铺与槽位调度绝不应干涉，直接退出！
        if (minMax == 1)
            return

        ; 唤醒最小化窗口
        if (minMax == -1) {
            try WinRestore("ahk_id " . hwnd)
            Loop 12 {
                Sleep(25)
                try minMax := WinGetMinMax("ahk_id " . hwnd)
                if (minMax != -1)
                    break
            }
        }

        ; 再次校验，确保唤醒后为最大化的窗口不被降级重排
        if (minMax == 1)
            return

        curMon := this.GetWindowMonitor(hwnd)
        wL := 0, wT := 0, wR := 0, wB := 0
        if !MonitorGetWorkArea(curMon, &wL, &wT, &wR, &wB)
            return

        workW := wR - wL
        workH := wB - wT
        isVertical := (workW < workH)
        splitCount := this.lastSplitModes.Has(curMon) ? this.lastSplitModes[curMon] : this.DEFAULT_SPLIT_MODE
        slots := this.CalculateSlots(splitCount, wL, wT, workW, workH, isVertical)
        if (slots.Length <= 1)
            return

        curSlotIdx := this.GetWindowSlotIndex(hwnd, curMon)
        if (curSlotIdx == 0)
            return

        pinnedSlotMap := this.GetPinnedSlotMap(curMon)

        isFromWinTab := (this.isTaskViewActive || (this.taskViewTime > 0 && (A_TickCount - this.taskViewTime < 15000)))
        this.isTaskViewActive := false
        this.taskViewTime := 0

        slotKey := curMon . "_" . curSlotIdx
        wasCoveredBeforeTaskView := false
        if this.slotTopWinBeforeTaskView.Has(slotKey) {
            topHwndBefore := this.slotTopWinBeforeTaskView[slotKey]
            if (topHwndBefore != hwnd && WinExist("ahk_id " . topHwndBefore)) {
                wasCoveredBeforeTaskView := true
            }
        }

        ; 【核心防护 1】：只要当前窗口落在已被置顶窗口占用的槽位内（无论何种方式激活），
        ; 必须立即将其迁移至最近的非置顶空闲/最久未使用槽位，确保置顶窗口下绝无任何窗口！
        if (pinnedSlotMap.Has(curSlotIdx)) {
            bestTargetSlotIdx := this.PickBestNonPinnedSlot(curMon, slots, curSlotIdx, hwnd)
            if (bestTargetSlotIdx > 0) {
                tSlot := slots[bestTargetSlotIdx]
                comp := this.GetDwmFrameCompensation(hwnd)
                finalX := tSlot.x - comp.left
                finalY := tSlot.y - comp.top
                finalW := tSlot.w + comp.left + comp.right
                finalH := tSlot.h + comp.top + comp.bottom

                try WinMove(finalX, finalY, finalW, finalH, "ahk_id " . hwnd)
                try WinSetAlwaysOnTop(0, "ahk_id " . hwnd)
                this.BringToTop(hwnd)
                this.slotLastActiveTime[curMon . "_" . bestTargetSlotIdx] := A_TickCount
            }
            return
        }

        ; 【核心防护 2】：Win+Tab 激活普通槽位中被覆盖的窗口时，弹跳至其他非置顶槽位（绝对排除 pinnedSlotMap）
        isInRecentSlot := (curSlotIdx == this.lastActiveSlotBeforeTaskView)
        if (isFromWinTab && wasCoveredBeforeTaskView && isInRecentSlot) {
            bestTargetSlotIdx := this.PickBestNonPinnedSlot(curMon, slots, curSlotIdx, hwnd)
            if (bestTargetSlotIdx > 0) {
                tSlot := slots[bestTargetSlotIdx]
                comp := this.GetDwmFrameCompensation(hwnd)
                finalX := tSlot.x - comp.left
                finalY := tSlot.y - comp.top
                finalW := tSlot.w + comp.left + comp.right
                finalH := tSlot.h + comp.top + comp.bottom

                try WinMove(finalX, finalY, finalW, finalH, "ahk_id " . hwnd)
                try WinSetAlwaysOnTop(0, "ahk_id " . hwnd)
                this.BringToTop(hwnd)

                this.slotLastActiveTime[curMon . "_" . bestTargetSlotIdx] := A_TickCount
                return
            }
        }

        ; 窗口正常位于非置顶槽位且未被置顶遮挡时，刷新所属槽位活跃时间戳
        this.slotLastActiveTime[curMon . "_" . curSlotIdx] := A_TickCount
    }

    ; --- 新窗口智能吸附分屏：F2+5 / F2+6 重叠布局按窗口激活顺序吸附 ---
    static HandleAutoTile(hwnd) {
        if (!hwnd || !WinExist("ahk_id " . hwnd))
            return

        ; 创建新窗口瞬间立刻同步置顶窗口大小状态
        this.SyncPinnedWindowsState()

        startTime := A_TickCount
        isReady := false
        while (A_TickCount - startTime < 400) {
            if !WinExist("ahk_id " . hwnd)
                return

            if DllCall("User32\IsWindowVisible", "Ptr", hwnd) {
                try {
                    w := 0, h := 0
                    WinGetPos(,, &w, &h, "ahk_id " . hwnd)
                    if (w > 120 && h > 120) {
                        isReady := true
                        break
                    }
                }
            }
            Sleep(30)
        }

        if (!isReady || !this.IsValidNewWindow(hwnd))
            return

        if this.processedHwnds.Has(hwnd)
            return
        this.processedHwnds[hwnd] := A_TickCount

        now := A_TickCount
        for h, t in this.processedHwnds {
            if (now - t > 15000)
                this.processedHwnds.Delete(h)
        }

        targetMon := this.GetCurrentMouseMonitor()
        wL := 0, wT := 0, wR := 0, wB := 0
        if !MonitorGetWorkArea(targetMon, &wL, &wT, &wR, &wB)
            return

        workW := wR - wL
        workH := wB - wT

        visibleWins := []
        dominantMode := this.DetectDominantMode(targetMon, hwnd, &visibleWins)
        this.lastSplitModes[targetMon] := dominantMode

        if (dominantMode == 1) {
            try WinMove(wL + (workW // 4), wT + (workH // 4), workW // 2, workH // 2, "ahk_id " . hwnd)
            try WinMaximize("ahk_id " . hwnd)
            SetTimer(() => WindowTileManager.EnforcePosition(hwnd, 0, 0, 0, 0, 1), -250)
            return
        }

        slots := this.CalculateSlots(dominantMode, wL, wT, workW, workH, (workW < workH))
        slotCount := slots.Length
        if (slotCount == 0)
            return

        pinnedOccupiedSlots := this.GetPinnedSlotMap(targetMon)
        isOverlappingMode := (dominantMode == 5 || dominantMode == 6)

        slotTopRank := Map()
        occupiedMap := Map()

        for zIdx, exHwnd in visibleWins {
            if (this.pinnedWindows.Has(exHwnd))
                continue

            try {
                bestSlot := this.GetWindowSlotIndex(exHwnd, targetMon, dominantMode)
                if (bestSlot == 0)
                    continue

                ex := 0, ey := 0, ew := 0, eh := 0
                WinGetPos(&ex, &ey, &ew, &eh, "ahk_id " . exHwnd)
                tSlot := slots[bestSlot]

                if (isOverlappingMode) {
                    ; 重叠布局下通过中心点对齐容差与宽高比例精准识别槽位占用
                    sMidX := tSlot.x + (tSlot.w // 2)
                    sMidY := tSlot.y + (tSlot.h // 2)
                    wMidX := ex + (ew // 2)
                    wMidY := ey + (eh // 2)
                    if (Abs(wMidX - sMidX) > 75 || Abs(wMidY - sMidY) > 75) {
                        if (ew < tSlot.w * 0.65 || eh < tSlot.h * 0.65)
                            continue
                    }
                } else {
                    if (ew < tSlot.w * 0.70 || eh < tSlot.h * 0.70)
                        continue
                }

                occupiedMap[bestSlot] := true
                if !slotTopRank.Has(bestSlot) {
                    slotTopRank[bestSlot] := zIdx
                }

                ; 若某槽位尚无激活时间记录（如脚本刚重载），按当前 Z 序补全激活先后基线
                sKey := targetMon . "_" . bestSlot
                if !this.slotLastActiveTime.Has(sKey) {
                    this.slotLastActiveTime[sKey] := now - (zIdx * 100)
                }
            }
        }

        chosenSlotIdx := 0

        ; 规则 1：优先承接刚因“尺寸改变”或“解绑/移动”释放出的旧置顶槽位
        if (this.recentlyVacatedSlots.Has(targetMon)) {
            vacatedSlot := this.recentlyVacatedSlots[targetMon]
            this.recentlyVacatedSlots.Delete(targetMon)
            if (!pinnedOccupiedSlots.Has(vacatedSlot) && vacatedSlot <= slotCount) {
                chosenSlotIdx := vacatedSlot
            }
        }

        ; 规则 2：分配至未被占领且未置顶的空闲槽位
        ;   - F2+5 (5窗堆叠) 按从右至左叠放序列 (5 -> 4 -> 3 -> 2 -> 1) 顺延补位
        ;   - 其余布局按标准槽位序 (1 -> N) 补位
        if (chosenSlotIdx == 0) {
            if (dominantMode == 5) {
                Loop slotCount {
                    sIdx := slotCount - A_Index + 1
                    if (!occupiedMap.Has(sIdx) && !pinnedOccupiedSlots.Has(sIdx)) {
                        chosenSlotIdx := sIdx
                        break
                    }
                }
            } else {
                for sIdx, s in slots {
                    if (!occupiedMap.Has(sIdx) && !pinnedOccupiedSlots.Has(sIdx)) {
                        chosenSlotIdx := sIdx
                        break
                    }
                }
            }
        }

        ; 规则 3：槽位全满时
        ;   - F2+5 / F2+6 重叠布局：严格按窗口激活顺序 (最早激活的槽位最先被新窗口吸附替换，形成循环激活队列)
        ;   - 常规平铺布局：按 Z 序最久未置顶 (LRU) 覆盖非置顶槽位
        if (chosenSlotIdx == 0) {
            if (isOverlappingMode) {
                oldestActiveTime := 0x7FFFFFFFFFFFFFFF
                oldestZRank := -1
                for sIdx, s in slots {
                    if pinnedOccupiedSlots.Has(sIdx)
                        continue
                    sKey := targetMon . "_" . sIdx
                    actTime := this.slotLastActiveTime.Has(sKey) ? this.slotLastActiveTime[sKey] : 0
                    zRank := slotTopRank.Has(sIdx) ? slotTopRank[sIdx] : 999999
                    if (actTime < oldestActiveTime || (actTime == oldestActiveTime && zRank > oldestZRank)) {
                        oldestActiveTime := actTime
                        oldestZRank := zRank
                        chosenSlotIdx := sIdx
                    }
                }
            } else {
                maxRank := -1
                for sIdx, s in slots {
                    if pinnedOccupiedSlots.Has(sIdx)
                        continue
                    rank := slotTopRank.Has(sIdx) ? slotTopRank[sIdx] : 999999
                    if (rank > maxRank) {
                        maxRank := rank
                        chosenSlotIdx := sIdx
                    }
                }
            }

            if (chosenSlotIdx == 0) {
                for sIdx, s in slots {
                    if !pinnedOccupiedSlots.Has(sIdx) {
                        chosenSlotIdx := sIdx
                        break
                    }
                }
            }
        }

        if (chosenSlotIdx == 0)
            chosenSlotIdx := slotCount

        minMax := 0
        try minMax := WinGetMinMax("ahk_id " . hwnd)
        if (minMax != 0) {
            try WinRestore("ahk_id " . hwnd)
            Sleep(20)
        }

        targetSlot := slots[chosenSlotIdx]
        comp := this.GetDwmFrameCompensation(hwnd)
        finalX := targetSlot.x - comp.left
        finalY := targetSlot.y - comp.top
        finalW := targetSlot.w + comp.left + comp.right
        finalH := targetSlot.h + comp.top + comp.bottom

        try WinMove(finalX, finalY, finalW, finalH, "ahk_id " . hwnd)
        this.BringToTop(hwnd)
        this.slotLastActiveTime[targetMon . "_" . chosenSlotIdx] := A_TickCount

        SetTimer(() => WindowTileManager.EnforcePosition(hwnd, finalX, finalY, finalW, finalH, dominantMode), -250)
    }

    ; ==============================================================================
    ;           【二、 F2 + 鼠标左/右键：卡片式置顶与即时置底疏散引擎】
    ; ==============================================================================

    static TogglePinHoverWindow() {
        this.CleanPinnedWindows()

        MouseGetPos(,, &rawHwnd)
        if !rawHwnd
            return

        hoverWin := DllCall("User32\GetAncestor", "Ptr", rawHwnd, "UInt", 2, "Ptr")
        if !hoverWin || !WinExist("ahk_id " . hoverWin)
            hoverWin := rawHwnd

        if !this.IsValidWindowForEvacuate(hoverWin)
            return

        if (this.pinnedWindows.Has(hoverWin)) {
            this.UnpinWindow(hoverWin, true)
            return
        }

        targetMon := this.GetWindowMonitor(hoverWin)
        wL := 0, wT := 0, wR := 0, wB := 0
        if !MonitorGetWorkArea(targetMon, &wL, &wT, &wR, &wB)
            return

        workW := wR - wL
        workH := wB - wT
        isVertical := (workW < workH)

        splitCount := this.lastSplitModes.Has(targetMon) ? this.lastSplitModes[targetMon] : 0
        if (splitCount <= 0) {
            visibleWins := []
            splitCount := this.DetectDominantMode(targetMon, hoverWin, &visibleWins)
            this.lastSplitModes[targetMon] := splitCount
        }

        maxQuota := (splitCount >= 2) ? (splitCount - 1) : 0
        if (maxQuota <= 0)
            return

        slots := this.CalculateSlots(splitCount, wL, wT, workW, workH, isVertical)
        if (slots.Length == 0)
            return

        chosenSlotIdx := this.GetWindowSlotIndex(hoverWin, targetMon)
        if (chosenSlotIdx == 0)
            chosenSlotIdx := 1

        pinnedOnMon := []
        for h, data in this.pinnedWindows {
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

        minMax := 0
        try minMax := WinGetMinMax("ahk_id " . hoverWin)
        if (minMax != 0) {
            try WinRestore("ahk_id " . hoverWin)
            Sleep(20)
        }

        targetSlot := slots[chosenSlotIdx]
        cardGap := this.PINNED_GAP
        slotX := targetSlot.x + cardGap
        slotY := targetSlot.y + cardGap
        slotW := targetSlot.w - (cardGap * 2)
        slotH := targetSlot.h - (cardGap * 2)

        comp := this.GetDwmFrameCompensation(hoverWin)
        finalX := slotX - comp.left
        finalY := slotY - comp.top
        finalW := slotW + comp.left + comp.right
        finalH := slotH + comp.top + comp.bottom

        try WinMove(finalX, finalY, finalW, finalH, "ahk_id " . hoverWin)
        try WinSetAlwaysOnTop(1, "ahk_id " . hoverWin)
        this.BringToTop(hoverWin)

        Sleep(35)
        actW := slotW, actH := slotH
        try WinGetPos(,, &actW, &actH, "ahk_id " . hoverWin)

        this.pinnedWindows[hoverWin] := {
            mon: targetMon,
            slotIdx: chosenSlotIdx,
            slot: targetSlot,
            time: A_TickCount,
            w: actW,
            h: actH,
            graceTime: A_TickCount + 600
        }

        this.slotLastActiveTime[targetMon . "_" . chosenSlotIdx] := A_TickCount
        this.EvacuateSlot(targetMon, chosenSlotIdx, hoverWin)

        ; 延迟复检一次，防止 Electron/浏览器等异步重绘窗口在首轮疏散后残留在置顶槽位下
        SetTimer(() => WindowTileManager.EvacuateSlot(targetMon, chosenSlotIdx, hoverWin), -120)
    }

    static UnpinWindow(hwnd, restoreSlotSize := true) {
        if !this.pinnedWindows.Has(hwnd)
            return

        data := this.pinnedWindows[hwnd]
        this.pinnedWindows.Delete(hwnd)

        if !WinExist("ahk_id " . hwnd)
            return

        try WinSetAlwaysOnTop(0, "ahk_id " . hwnd)

        if (restoreSlotSize && data.HasOwnProp("slot")) {
            s := data.slot
            comp := this.GetDwmFrameCompensation(hwnd)
            finalX := s.x - comp.left
            finalY := s.y - comp.top
            finalW := s.w + comp.left + comp.right
            finalH := s.h + comp.top + comp.bottom
            try WinMove(finalX, finalY, finalW, finalH, "ahk_id " . hwnd)
        }
    }

    static EvacuateSlot(targetMon, fromSlotIdx, pinnedHwnd) {
        if (!pinnedHwnd || !WinExist("ahk_id " . pinnedHwnd) || !this.pinnedWindows.Has(pinnedHwnd))
            return

        wL := 0, wT := 0, wR := 0, wB := 0
        if !MonitorGetWorkArea(targetMon, &wL, &wT, &wR, &wB)
            return

        workW := wR - wL
        workH := wB - wT
        isVertical := (workW < workH)
        splitCount := this.lastSplitModes.Has(targetMon) ? this.lastSplitModes[targetMon] : this.DEFAULT_SPLIT_MODE
        slots := this.CalculateSlots(splitCount, wL, wT, workW, workH, isVertical)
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

        candidates := this.GetCandidateWindows(targetMon)
        if (candidates.Length == 0)
            return

        for h in candidates {
            if (h == pinnedHwnd || this.pinnedWindows.Has(h))
                continue

            ; 最大化窗口绝对不参与槽位避让挤压
            minMax := 0
            try minMax := WinGetMinMax("ahk_id " . h)
            catch
                continue
            if (minMax == 1)
                continue

            try {
                bestSlot := this.GetWindowSlotIndex(h, targetMon)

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

                    if (minMax == -1) {
                        try WinRestore("ahk_id " . h)
                        Sleep(20)
                    }

                    tSlot := slots[targetSlotIdx]
                    comp := this.GetDwmFrameCompensation(h)
                    finalX := tSlot.x - comp.left
                    finalY := tSlot.y - comp.top
                    finalW := tSlot.w + comp.left + comp.right
                    finalH := tSlot.h + comp.top + comp.bottom

                    try WinMove(finalX, finalY, finalW, finalH, "ahk_id " . h)

                    DllCall("User32\SetWindowPos", "Ptr", h, "Ptr", 1, "Int", 0, "Int", 0, "Int", 0, "Int", 0, "UInt", 0x0013)
                }
            }
        }

        if WinExist("ahk_id " . pinnedHwnd) {
            try WinSetAlwaysOnTop(1, "ahk_id " . pinnedHwnd)
            this.BringToTop(pinnedHwnd)
        }
    }

    static EvacuateUnderPinnedWindows() {
        this.CleanPinnedWindows()
        curMon := this.GetCurrentMouseMonitor()

        pinnedSlotMap := this.GetPinnedSlotMap(curMon)
        if (pinnedSlotMap.Count == 0) {
            this.CycleAllSlotsClockwise()
            return
        }

        wL := 0, wT := 0, wR := 0, wB := 0
        if !MonitorGetWorkArea(curMon, &wL, &wT, &wR, &wB)
            return

        workW := wR - wL
        workH := wB - wT
        isVertical := (workW < workH)
        splitCount := this.lastSplitModes.Has(curMon) ? this.lastSplitModes[curMon] : this.DEFAULT_SPLIT_MODE
        slots := this.CalculateSlots(splitCount, wL, wT, workW, workH, isVertical)
        if (slots.Length == 0)
            return

        candidates := this.GetCandidateWindows(curMon)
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
            if this.pinnedWindows.Has(h)
                continue

            ; 最大化窗口绝对不参与被动避让
            minMax := 0
            try minMax := WinGetMinMax("ahk_id " . h)
            catch
                continue
            if (minMax == 1)
                continue

            try {
                bestSlot := this.GetWindowSlotIndex(h, curMon)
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
                if (WinGetMinMax("ahk_id " . h) == -1) {
                    try WinRestore("ahk_id " . h)
                    Sleep(20)
                }

                tSlot := slots[bestTargetSlotIdx]
                comp := this.GetDwmFrameCompensation(h)
                finalX := tSlot.x - comp.left
                finalY := tSlot.y - comp.top
                finalW := tSlot.w + comp.left + comp.right
                finalH := tSlot.h + comp.top + comp.bottom

                WinMove(finalX, finalY, finalW, finalH, "ahk_id " . h)

                DllCall("User32\SetWindowPos", "Ptr", h, "Ptr", 1, "Int", 0, "Int", 0, "Int", 0, "Int", 0, "UInt", 0x0013)
            }
        }
    }

    static CleanPinnedWindows() {
        for h, data in this.pinnedWindows.Clone() {
            if !WinExist("ahk_id " . h)
                this.pinnedWindows.Delete(h)
        }
    }
    ; ==============================================================================
    ;           【三、 槽位定向移动 (支持置顶槽位平移释放与底层窗口即刻疏散)】
    ; ==============================================================================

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

        curMon := this.GetWindowMonitor(actHwnd)
        wL := 0, wT := 0, wR := 0, wB := 0
        if !MonitorGetWorkArea(curMon, &wL, &wT, &wR, &wB)
            return

        workW := wR - wL
        workH := wB - wT
        isVertical := (workW < workH)

        splitCount := this.lastSplitModes.Has(curMon) ? this.lastSplitModes[curMon] : this.DEFAULT_SPLIT_MODE
        if (splitCount == 1)
            return

        slots := this.CalculateSlots(splitCount, wL, wT, workW, workH, isVertical)
        if (slots.Length == 0)
            return

        curSlotIdx := this.GetWindowSlotIndex(actHwnd, curMon)
        targetSlotIdx := curSlotIdx

        ; 若当前窗口原本处于全屏/最大化，按键时平滑降级并定向进入首个对应槽位
        if (curSlotIdx == 0) {
            if (direction == "Left")
                targetSlotIdx := 1
            else if (direction == "Right")
                targetSlotIdx := 2
            else if (direction == "Up")
                targetSlotIdx := 1
            else if (direction == "Down")
                targetSlotIdx := (splitCount == 6) ? (isVertical ? 3 : 4) : (splitCount == 5) ? 5 : (splitCount == 4) ? 3 : 2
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
                    row := (curSlotIdx > 2) ? 1 : 0
                    col := Mod(curSlotIdx - 1, 2)

                    if (direction == "Left")
                        col := Max(0, col - 1)
                    else if (direction == "Right")
                        col := Min(1, col + 1)
                    else if (direction == "Up")
                        row := Max(0, row - 1)
                    else if (direction == "Down")
                        row := Min(1, row + 1)

                    targetSlotIdx := (row * 2) + col + 1

                case 5:
                    if (direction == "Left")
                        targetSlotIdx := Max(1, curSlotIdx - 1)
                    else if (direction == "Right")
                        targetSlotIdx := Min(5, curSlotIdx + 1)

                case 6:
                    if (!isVertical) {
                        row := (curSlotIdx > 3) ? 1 : 0
                        col := Mod(curSlotIdx - 1, 3)

                        if (direction == "Left")
                            col := Max(0, col - 1)
                        else if (direction == "Right")
                            col := Min(2, col + 1)
                        else if (direction == "Up")
                            row := Max(0, row - 1)
                        else if (direction == "Down")
                            row := Min(1, row + 1)

                        targetSlotIdx := (row * 3) + col + 1
                    } else {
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

        if (minMax != 0) {
            try WinRestore("ahk_id " . actHwnd)
            Sleep(30)
        }

        targetSlot := slots[targetSlotIdx]
        comp := this.GetDwmFrameCompensation(actHwnd)

        if (this.pinnedWindows.Has(actHwnd)) {
            this.recentlyVacatedSlots[curMon] := this.pinnedWindows[actHwnd].slotIdx

            this.pinnedWindows[actHwnd].mon := curMon
            this.pinnedWindows[actHwnd].slotIdx := targetSlotIdx
            this.pinnedWindows[actHwnd].slot := targetSlot
            this.pinnedWindows[actHwnd].time := A_TickCount
            this.pinnedWindows[actHwnd].graceTime := A_TickCount + 800

            cardGap := this.PINNED_GAP
            slotX := targetSlot.x + cardGap
            slotY := targetSlot.y + cardGap
            slotW := targetSlot.w - (cardGap * 2)
            slotH := targetSlot.h - (cardGap * 2)

            finalX := slotX - comp.left
            finalY := slotY - comp.top
            finalW := slotW + comp.left + comp.right
            finalH := slotH + comp.top + comp.bottom
            try WinMove(finalX, finalY, finalW, finalH, "ahk_id " . actHwnd)
            try WinSetAlwaysOnTop(1, "ahk_id " . actHwnd)
            this.BringToTop(actHwnd)

            actW := 0, actH := 0
            try WinGetPos(,, &actW, &actH, "ahk_id " . actHwnd)
            this.pinnedWindows[actHwnd].w := actW
            this.pinnedWindows[actHwnd].h := actH

            this.slotLastActiveTime[curMon . "_" . targetSlotIdx] := A_TickCount
            this.EvacuateSlot(curMon, targetSlotIdx, actHwnd)
            return
        }

        finalX := targetSlot.x - comp.left
        finalY := targetSlot.y - comp.top
        finalW := targetSlot.w + comp.left + comp.right
        finalH := targetSlot.h + comp.top + comp.bottom

        try WinMove(finalX, finalY, finalW, finalH, "ahk_id " . actHwnd)
        this.BringToTop(actHwnd)
        this.slotLastActiveTime[curMon . "_" . targetSlotIdx] := A_TickCount
    }

    ; ==============================================================================
    ;           【四、 核心槽位网格计算 (普通窗口默认 1px 间隙，6分屏左右 30px 间隙)】
    ; ==============================================================================

    static CalculateSlots(splitCount, left, top, width, height, isVertical) {
        slots := []
        gap := this.NORMAL_GAP

        switch splitCount {
            case 2:
                if (!isVertical) {
                    availW := width - gap
                    w1 := availW // 2
                    w2 := availW - w1
                    slots.Push({ x: left,          y: top, w: w1, h: height })
                    slots.Push({ x: left + w1 + gap, y: top, w: w2, h: height })
                } else {
                    availH := height - gap
                    h1 := availH // 2
                    h2 := availH - h1
                    slots.Push({ x: left, y: top,          w: width, h: h1 })
                    slots.Push({ x: left, y: top + h1 + gap, w: width, h: h2 })
                }

            case 3:
                if (!isVertical) {
                    availW := width - (gap * 2)
                    w0 := availW // 3
                    w3 := availW - (w0 * 2)
                    slots.Push({ x: left,              y: top, w: w0, h: height })
                    slots.Push({ x: left + w0 + gap,     y: top, w: w0, h: height })
                    slots.Push({ x: left + (w0+gap)*2,   y: top, w: w3, h: height })
                } else {
                    availH := height - (gap * 2)
                    h0 := availH // 3
                    h3 := availH - (h0 * 2)
                    slots.Push({ x: left, y: top,              w: width, h: h0 })
                    slots.Push({ x: left, y: top + h0 + gap,     w: width, h: h0 })
                    slots.Push({ x: left, y: top + (h0+gap)*2,   w: width, h: h3 })
                }

            case 4:
                availW := width - gap
                w1 := availW // 2
                w2 := availW - w1

                availH := height - gap
                h1 := availH // 2
                h2 := availH - h1

                slots.Push({ x: left,          y: top,          w: w1, h: h1 })  ; 1: 左上
                slots.Push({ x: left + w1 + gap, y: top,          w: w2, h: h1 })  ; 2: 右上
                slots.Push({ x: left,          y: top + h1 + gap, w: w1, h: h2 })  ; 3: 左下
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
                    lrGap := this.SPLIT6_CENTER_GAP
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

                    slots.Push({ x: xLeft,  y: top, w: w1,   h: h1 })  ; 1: 左上 (1/4屏)
                    slots.Push({ x: xMid,   y: top, w: wMid, h: h1 })  ; 2: 中上 (1/4屏, 居中叠加)
                    slots.Push({ x: xRight, y: top, w: w2,   h: h1 })  ; 3: 右上 (1/4屏)
                    slots.Push({ x: xLeft,  y: y2,  w: w1,   h: h2 })  ; 4: 左下 (1/4屏)
                    slots.Push({ x: xMid,   y: y2,  w: wMid, h: h2 })  ; 5: 中下 (1/4屏, 居中叠加)
                    slots.Push({ x: xRight, y: y2,  w: w2,   h: h2 })  ; 6: 右下 (1/4屏)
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

                    slots.Push({ x: left, y: yTop, w: w1, h: h1 })
                    slots.Push({ x: x2,   y: yTop, w: w2, h: h1 })
                    slots.Push({ x: left, y: yMid, w: w1, h: hMid })
                    slots.Push({ x: x2,   y: yMid, w: w2, h: hMid })
                    slots.Push({ x: left, y: yBot, w: w1, h: h2 })
                    slots.Push({ x: x2,   y: yBot, w: w2, h: h2 })
                }
        }
        return slots
    }

    static GetWindowSlotIndex(hwnd, mon, overrideSplitCount := 0) {
        if !hwnd || !WinExist("ahk_id " . hwnd)
            return 0

        minMax := 0
        try minMax := WinGetMinMax("ahk_id " . hwnd)
        catch
            return 0

        ; 【关键屏障 3】：最大化窗口覆盖全屏，绝不属于任何子槽位
        if (minMax == 1)
            return 0

        wL := 0, wT := 0, wR := 0, wB := 0
        if !MonitorGetWorkArea(mon, &wL, &wT, &wR, &wB)
            return 0

        workW := wR - wL
        workH := wB - wT
        isVertical := (workW < workH)
        splitCount := (overrideSplitCount > 0) ? overrideSplitCount : (this.lastSplitModes.Has(mon) ? this.lastSplitModes[mon] : this.DEFAULT_SPLIT_MODE)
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

    ; ==============================================================================
    ;           【五、 分屏平铺、单槽位被覆盖窗口轮换与窗口轮换原生接口】
    ; ==============================================================================

    static MaximizeAll() {
        this.ResetSlotCycle()
        curMon := this.GetCurrentMouseMonitor()

        for pHwnd, pData in this.pinnedWindows.Clone() {
            if (pData.mon == curMon) {
                this.UnpinWindow(pHwnd, false)
            }
        }

        candidates := this.GetCandidateWindows(curMon)
        if (candidates.Length == 0)
            return

        this.lastSplitModes[curMon] := 1
        winCount := candidates.Length

        Loop winCount {
            idx := winCount - A_Index + 1
            hwnd := candidates[idx]
            try {
                if (WinGetMinMax("ahk_id " . hwnd) == -1) {
                    try WinRestore("ahk_id " . hwnd)
                }
                WinMaximize("ahk_id " . hwnd)
            }
        }

        if (candidates.Length > 0) {
            this.BringToTop(candidates[1])
        }
    }

    static Tile(splitCount) {
        if (splitCount == 1) {
            this.MaximizeAll()
            return
        }

        this.ResetSlotCycle()
        curMon := this.GetCurrentMouseMonitor()

        for pHwnd, pData in this.pinnedWindows.Clone() {
            if (pData.mon == curMon) {
                this.UnpinWindow(pHwnd, false)
            }
        }

        wL := 0, wT := 0, wR := 0, wB := 0
        if !MonitorGetWorkArea(curMon, &wL, &wT, &wR, &wB)
            return

        this.lastSplitModes[curMon] := splitCount

        workW := wR - wL
        workH := wB - wT
        isVertical := (workW < workH)

        slots := this.CalculateSlots(splitCount, wL, wT, workW, workH, isVertical)
        if (slots.Length == 0)
            return

        candidates := this.GetCandidateWindows(curMon)
        if (candidates.Length == 0)
            return

        for hwnd in candidates {
            try {
                if (WinGetMinMax("ahk_id " . hwnd) != 0) {
                    WinRestore("ahk_id " . hwnd)
                }
            }
        }
        Sleep(40)

        winCount := candidates.Length
        slotCount := slots.Length
        baseTick := A_TickCount

        Loop winCount {
            idx := winCount - A_Index + 1
            hwnd := candidates[idx]

            slotIdx := Mod(idx - 1, slotCount) + 1
            targetSlot := slots[slotIdx]

            comp := this.GetDwmFrameCompensation(hwnd)
            finalX := targetSlot.x - comp.left
            finalY := targetSlot.y - comp.top
            finalW := targetSlot.w + comp.left + comp.right
            finalH := targetSlot.h + comp.top + comp.bottom

            try WinMove(finalX, finalY, finalW, finalH, "ahk_id " . hwnd)
            DllCall("User32\BringWindowToTop", "Ptr", hwnd)
            if (idx <= slotCount) {
                this.slotLastActiveTime[curMon . "_" . slotIdx] := baseTick - ((idx - 1) * 10)
            }
        }

        if (splitCount == 6) {
            ; 6槽位中，居中槽位 (横屏为 2/5，竖屏为 3/4) 需置于两侧槽位之上，避免被左右窗口遮挡
            midSlotA := isVertical ? 3 : 2
            midSlotB := isVertical ? 4 : 5
            if (winCount >= midSlotB)
                DllCall("User32\BringWindowToTop", "Ptr", candidates[midSlotB])
            if (winCount >= midSlotA)
                this.BringToTop(candidates[midSlotA])
            else if (winCount > 0)
                this.BringToTop(candidates[1])
        } else if (candidates.Length > 0) {
            this.BringToTop(candidates[1])
        }
    }

    ; 将当前显示器所有窗口调整为 1/3 屏宽、全高，等距排布为 5 个重叠位置 (左右各留 CFG_Stack5SideGap px)
    static StackFive() {
        this.ResetSlotCycle()
        curMon := this.GetCurrentMouseMonitor()

        for pHwnd, pData in this.pinnedWindows.Clone() {
            if (pData.mon == curMon)
                this.UnpinWindow(pHwnd, false)
        }

        wL := 0, wT := 0, wR := 0, wB := 0
        if !MonitorGetWorkArea(curMon, &wL, &wT, &wR, &wB)
            return

        this.lastSplitModes[curMon] := 5

        candidates := this.GetCandidateWindows(curMon)
        if (candidates.Length == 0)
            return

        gap := IsSet(CFG_Stack5SideGap) ? CFG_Stack5SideGap : 15
        workW := wR - wL
        workH := wB - wT
        slotW := workW / 3                 ; 每个槽位 1/3 屏宽
        winW := Round(slotW - 2 * gap)     ; 窗口在槽位内左右各留 gap
        step := (workW - winW) / 4         ; 首窗左缘贴屏幕左侧、末窗右缘贴屏幕右侧

        for hwnd in candidates {
            try {
                if (WinGetMinMax("ahk_id " . hwnd) != 0)
                    WinRestore("ahk_id " . hwnd)
            }
        }
        Sleep(40)

        ; candidates[1] 为最前窗口；从最右位置开始依次向左放，最后统一按从左到右置顶，使右侧窗口在上层
        winCount := candidates.Length
        placed := []
        baseTick := A_TickCount
        Loop winCount {
            hwnd := candidates[A_Index]
            pos := 4 - Mod(A_Index - 1, 5)          ; 0..4，0 为最左
            x := wL + Round(step * pos)
            comp := this.GetDwmFrameCompensation(hwnd)
            try WinMove(x - comp.left, wT - comp.top, winW + comp.left + comp.right, workH + comp.top + comp.bottom, "ahk_id " . hwnd)
            placed.Push({hwnd: hwnd, pos: pos})
            if (A_Index <= 5) {
                this.slotLastActiveTime[curMon . "_" . (pos + 1)] := baseTick - ((A_Index - 1) * 10)
            }
        }

        ; 从左到右置顶 (先处理后放入的同位置窗口)
        Loop 5 {
            p := A_Index - 1
            i := placed.Length
            while (i >= 1) {
                if (placed[i].pos == p)
                    DllCall("User32\BringWindowToTop", "Ptr", placed[i].hwnd)
                i--
            }
        }
        this.BringToTop(candidates[1])
    }

    static CycleAllSlotsClockwise() {
        this.ResetSlotCycle()
        curMon := this.GetCurrentMouseMonitor()
        wL := 0, wT := 0, wR := 0, wB := 0
        if !MonitorGetWorkArea(curMon, &wL, &wT, &wR, &wB)
            return

        workW := wR - wL
        workH := wB - wT
        isVertical := (workW < workH)

        splitCount := this.lastSplitModes.Has(curMon) ? this.lastSplitModes[curMon] : 0
        if (splitCount <= 1) {
            visibleWins := []
            splitCount := this.DetectDominantMode(curMon, 0, &visibleWins)
            if (splitCount <= 1)
                splitCount := this.DEFAULT_SPLIT_MODE
            this.lastSplitModes[curMon] := splitCount
        }

        slots := this.CalculateSlots(splitCount, wL, wT, workW, workH, isVertical)
        if (slots.Length == 0)
            return

        pinnedSlotMap := this.GetPinnedSlotMap(curMon)
        candidates := this.GetCandidateWindows(curMon)
        if (candidates.Length == 0)
            return

        slotTopWin := Map()
        for hwnd in candidates {
            if (this.pinnedWindows.Has(hwnd))
                continue
            minMax := 0
            try minMax := WinGetMinMax("ahk_id " . hwnd)
            catch
                continue
            if (minMax != 0)
                continue

            try {
                bestSlot := this.GetWindowSlotIndex(hwnd, curMon)
                if (bestSlot > 0 && !pinnedSlotMap.Has(bestSlot) && !slotTopWin.Has(bestSlot)) {
                    slotTopWin[bestSlot] := hwnd
                }
            }
        }

        if (slotTopWin.Count == 0)
            return

        ; 仅在非置顶槽位之间顺时针轮换，严禁将普通窗口旋转进置顶窗口槽位
        clockwiseOrder := (splitCount == 6) ? (isVertical ? [1, 2, 4, 6, 5, 3] : [1, 2, 3, 6, 5, 4])
                        : (splitCount == 5) ? [1, 2, 3, 4, 5]
                        : (splitCount == 4) ? [1, 2, 4, 3]
                        : (splitCount == 3) ? [1, 2, 3]
                        : [1, 2]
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
                targetSlot: slots[targetSlotIdx]
            })
        }

        for task in moveTasks {
            h := task.hwnd
            ts := task.targetSlot

            try {
                if (WinGetMinMax("ahk_id " . h) == -1) {
                    WinRestore("ahk_id " . h)
                    Sleep(15)
                }

                comp := this.GetDwmFrameCompensation(h)
                finalX := ts.x - comp.left
                finalY := ts.y - comp.top
                finalW := ts.w + comp.left + comp.right
                finalH := ts.h + comp.top + comp.bottom

                WinMove(finalX, finalY, finalW, finalH, "ahk_id " . h)
            }
        }

        actHwnd := WinActive("A")
        if (actHwnd && WinExist("ahk_id " . actHwnd)) {
            this.BringToTop(actHwnd)
        }
    }

    ; --- 判断窗口是否处于最大化或占满屏幕（如 F11 全屏）状态 ---
    static IsWindowCoveringScreen(hwnd, workW, workH) {
        if !hwnd || !WinExist("ahk_id " . hwnd)
            return false

        minMax := 0
        try minMax := WinGetMinMax("ahk_id " . hwnd)
        catch
            return false

        if (minMax == 1)
            return true
        if (minMax == -1)
            return false

        ww := 0, wh := 0
        try WinGetPos(,, &ww, &wh, "ahk_id " . hwnd)
        return (ww >= workW * 0.85 && wh >= workH * 0.85)
    }

    ; --- 实时识别当前屏幕与悬停窗口所属的分屏布局模式 (1 / 2 / 3 / 4 / 5 / 6) ---
    static DetectLayoutForCycle(curMon, hoverWin, hoverMinMax) {
        if (hoverMinMax == 1)
            return 1

        wL := 0, wT := 0, wR := 0, wB := 0
        if !MonitorGetWorkArea(curMon, &wL, &wT, &wR, &wB)
            return this.DEFAULT_SPLIT_MODE

        workW := wR - wL
        workH := wB - wT
        isVertical := (workW < workH)

        ; 1. 优先直接识别鼠标正下方窗口的实际几何分屏比例 (彻底规避脚本重载后默认4分屏误判)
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
                        if (!isStd3Col || (this.lastSplitModes.Has(curMon) && this.lastSplitModes[curMon] == 5))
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

        ; 2. 悬停窗口尺寸非标准比例或鼠标位于空白区域时，扫描当前屏幕所有可见窗口自动判定主分屏模式
        visibleWins := []
        return this.DetectDominantMode(curMon, 0, &visibleWins)
    }

    ; --- 单槽位被覆盖窗口轮换 (` + 鼠标左键 / 侧键 + 鼠标左键短击) ---
    ; 参数 preserveSize:
    ;   - false (默认，` + 鼠标左键): 自动对齐目标槽位尺寸，全屏模式下自动最大化目标窗口
    ;   - true (侧键 + 鼠标左键短击): 严格保持目标窗口原有尺寸与状态，绝不改变窗口大小或自动全屏
    static CycleSlotUnderMouse(preserveSize := false) {
        this.CleanPinnedWindows()

        oldCoord := A_CoordModeMouse
        CoordMode("Mouse", "Screen")
        MouseGetPos(&mX, &mY, &rawHwnd)
        CoordMode("Mouse", oldCoord)

        curMon := this.GetCurrentMouseMonitor()
        wL := 0, wT := 0, wR := 0, wB := 0
        if !MonitorGetWorkArea(curMon, &wL, &wT, &wR, &wB)
            return

        workW := wR - wL
        workH := wB - wT
        isVertical := (workW < workH)

        ; 探测鼠标悬停顶层窗口（鼠标位于桌面壁纸/图标/任务栏时 isValidHover 为 false）
        hoverWin := 0
        if (rawHwnd) {
            hoverWin := DllCall("User32\GetAncestor", "Ptr", rawHwnd, "UInt", 2, "Ptr")
            if (!hoverWin || !WinExist("ahk_id " . hoverWin))
                hoverWin := rawHwnd
        }

        isValidHover := (hoverWin && WinExist("ahk_id " . hoverWin) && this.IsValidWindowForEvacuate(hoverWin))
        hoverMinMax := 0
        if (isValidHover) {
            try hoverMinMax := WinGetMinMax("ahk_id " . hoverWin)
        }
        isHoverCovering := isValidHover && this.IsWindowCoveringScreen(hoverWin, workW, workH)

        ; 实时探测当前分屏模式并同步至 lastSplitModes
        splitCount := this.DetectLayoutForCycle(curMon, (isValidHover && !isHoverCovering) ? hoverWin : 0, isHoverCovering ? 0 : hoverMinMax)
        if (preserveSize && splitCount <= 1) {
            prevMode := this.lastSplitModes.Has(curMon) ? this.lastSplitModes[curMon] : 0
            splitCount := (prevMode > 1) ? prevMode : this.DEFAULT_SPLIT_MODE
        }
        if (!preserveSize || !isHoverCovering) {
            this.lastSplitModes[curMon] := splitCount
        }

        isMaximizedMode := (!preserveSize) && (splitCount == 1 || hoverMinMax == 1)
        slots := []
        targetSlotIdx := 0
        cycleKey := ""
        isGlobalFallback := false
        candidates := this.GetCandidateWindows(curMon)
        pinnedSlotMap := this.GetPinnedSlotMap(curMon)
        slotWins := []

        if (isMaximizedMode) {
            cycleKey := curMon . "_max"
            minimizedWins := []
            normalWins := []
            for h in candidates {
                if (this.pinnedWindows.Has(h))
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
                    if (!this.pinnedWindows.Has(h))
                        slotWins.Push(h)
                }
            }
        } else {
            slots := this.CalculateSlots(splitCount, wL, wT, workW, workH, isVertical)
            if (slots.Length == 0)
                return

            ; 若鼠标悬停在有效非置顶且非全屏/最大化普通窗口上，直接锁定该窗口所属槽位，确保顶层与底层窗口归槽完全一致
            if (isValidHover && hoverMinMax == 0 && !isHoverCovering && !this.pinnedWindows.Has(hoverWin)) {
                targetSlotIdx := this.GetWindowSlotIndex(hoverWin, curMon, splitCount)
            }
            if (targetSlotIdx == 0) {
                targetSlotIdx := this.GetSlotAtPoint(mX, mY, slots)
            }
            if (targetSlotIdx == 0)
                return

            if (!pinnedSlotMap.Has(targetSlotIdx)) {
                for h in candidates {
                    if (this.pinnedWindows.Has(h))
                        continue
                    if (this.IsWindowCoveringScreen(h, workW, workH))
                        continue
                    if (this.GetWindowSlotIndex(h, curMon, splitCount) == targetSlotIdx)
                        slotWins.Push(h)
                }
            }

            if (slotWins.Length > 0) {
                cycleKey := curMon . "_" . targetSlotIdx
            } else {
                ; 同屏全局兜底：当前空槽位或置顶槽位无可用普通窗口时，扫描同屏所有非置顶窗口（优先唤醒最小化窗口）
                isGlobalFallback := true
                cycleKey := curMon . "_global"
                minimizedWins := []
                normalWins := []
                for h in candidates {
                    if (this.pinnedWindows.Has(h))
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
        isContinuing := (this.slotCycleKey == cycleKey)
                     && (this.slotCycleLastTick > 0)
                     && ((now - this.slotCycleLastTick) <= this.SLOT_CYCLE_TIMEOUT_MS)
                     && (this.slotCycleList.Length > 1)

        if (isContinuing) {
            validList := []
            for h in this.slotCycleList {
                if (WinExist("ahk_id " . h) && !this.pinnedWindows.Has(h))
                    validList.Push(h)
            }
            this.slotCycleList := validList

            if (this.slotCycleList.Length <= 1) {
                this.ResetSlotCycle()
                SysUtils.ShowTip(isGlobalFallback ? "ℹ️ 当前屏幕无被覆盖或最小化窗口" : "ℹ️ 当前槽位无被覆盖窗口", 1000)
                return
            }

            this.slotCycleIndex++
            if (this.slotCycleIndex > this.slotCycleList.Length)
                this.slotCycleIndex := 1
        } else {
            if (slotWins.Length == 0) {
                this.ResetSlotCycle()
                SysUtils.ShowTip(isGlobalFallback ? "ℹ️ 当前屏幕无被覆盖或最小化窗口" : "ℹ️ 当前槽位无被覆盖窗口", 1000)
                return
            }

            ; 检测首位窗口是否处于最小化状态，或当前正被全屏/其他窗口遮挡（未处于鼠标处最顶层）
            isTopMinimized := false
            try isTopMinimized := (WinGetMinMax("ahk_id " . slotWins[1]) == -1)
            isTopCoveredByOther := (!isGlobalFallback && isValidHover && slotWins[1] != hoverWin)
            startAtFirst := (isTopMinimized || isTopCoveredByOther)

            if (!startAtFirst && slotWins.Length <= 1) {
                this.ResetSlotCycle()
                SysUtils.ShowTip(isGlobalFallback ? "ℹ️ 当前屏幕无被覆盖或最小化窗口" : "ℹ️ 当前槽位无被覆盖窗口", 1000)
                return
            }

            this.slotCycleList  := slotWins
            this.slotCycleKey   := cycleKey
            this.slotCycleIndex := startAtFirst ? 1 : 2 ; 首位已最小化或被全屏遮挡时直接唤醒第 1 个，否则跳过当前顶层窗口从第 2 个开始轮换
        }

        targetHwnd := this.slotCycleList[this.slotCycleIndex]
        if (!targetHwnd || !WinExist("ahk_id " . targetHwnd)) {
            this.ResetSlotCycle()
            return
        }

        minMax := 0
        try minMax := WinGetMinMax("ahk_id " . targetHwnd)

        if (preserveSize) {
            ; 严格保持窗口原有大小与最大化/普通状态，仅在最小化时恢复原状并前置窗口
            if (minMax == -1) {
                try WinRestore("ahk_id " . targetHwnd)
                Sleep(30)
            }
            this.suppressAutoResizeHwnd  := targetHwnd
            this.suppressAutoResizeUntil := A_TickCount + 300
            this.BringToTop(targetHwnd)
            if (!isGlobalFallback && targetSlotIdx > 0) {
                this.slotLastActiveTime[curMon . "_" . targetSlotIdx] := A_TickCount
            }
        } else if (isMaximizedMode) {
            if (minMax == -1) {
                try WinRestore("ahk_id " . targetHwnd)
                Sleep(30)
            }
            try {
                if (WinGetMinMax("ahk_id " . targetHwnd) != 1)
                    WinMaximize("ahk_id " . targetHwnd)
            }
            this.BringToTop(targetHwnd)
        } else {
            if (minMax != 0) {
                try WinRestore("ahk_id " . targetHwnd)
                Sleep(30)
                try {
                    if (WinGetMinMax("ahk_id " . targetHwnd) == 1) {
                        WinRestore("ahk_id " . targetHwnd)
                        Sleep(20)
                    }
                }
            }

            alignSlotIdx := targetSlotIdx
            if (isGlobalFallback) {
                winSlot := this.GetWindowSlotIndex(targetHwnd, curMon, splitCount)
                if (winSlot > 0 && winSlot <= slots.Length && !pinnedSlotMap.Has(winSlot)) {
                    alignSlotIdx := winSlot
                } else {
                    bestFree := this.PickBestNonPinnedSlot(curMon, slots, 0, targetHwnd)
                    if (bestFree > 0)
                        alignSlotIdx := bestFree
                }
            }

            if (pinnedSlotMap.Has(alignSlotIdx)) {
                bestFree := this.PickBestNonPinnedSlot(curMon, slots, alignSlotIdx, targetHwnd)
                if (bestFree > 0)
                    alignSlotIdx := bestFree
            }

            targetSlot := slots[alignSlotIdx]
            comp := this.GetDwmFrameCompensation(targetHwnd)
            finalX := targetSlot.x - comp.left
            finalY := targetSlot.y - comp.top
            finalW := targetSlot.w + comp.left + comp.right
            finalH := targetSlot.h + comp.top + comp.bottom

            try WinMove(finalX, finalY, finalW, finalH, "ahk_id " . targetHwnd)
            this.BringToTop(targetHwnd)
            this.slotLastActiveTime[curMon . "_" . alignSlotIdx] := A_TickCount
        }

        this.slotCycleLastTick := A_TickCount
        SetTimer(() => WindowTileManager.ResetSlotCycle(), -this.SLOT_CYCLE_TIMEOUT_MS)

        winTitle := ""
        try winTitle := WinGetTitle("ahk_id " . targetHwnd)
        if (winTitle == "")
            winTitle := "未命名窗口"
        SysUtils.ShowTip("🪟 [" . this.slotCycleIndex . "/" . this.slotCycleList.Length . "] " . winTitle, 1400)
    }

    static ResetSlotCycle() {
        SetTimer(() => WindowTileManager.ResetSlotCycle(), 0)
        this.slotCycleList     := []
        this.slotCycleIndex    := 0
        this.slotCycleLastTick := 0
        this.slotCycleKey      := ""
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

    ; ==============================================================================
    ;           【六、 辅助几何计算与系统底层工具】
    ; ==============================================================================

    static IsValidWindowForEvacuate(hwnd) {
        if !hwnd || !WinExist("ahk_id " . hwnd)
            return false

        myPID := ProcessExist()
        try {
            if (WinGetPID("ahk_id " . hwnd) == myPID)
                return false
        } catch {
            return false
        }

        class := ""
        try class := WinGetClass("ahk_id " . hwnd)
        catch
            return false

        static systemClasses := Map(
            "Progman", true,
            "WorkerW", true,
            "Shell_TrayWnd", true,
            "Shell_SecondaryTrayWnd", true,
            "Windows.UI.Core.CoreWindow", true,
            "XamlExplorerHostIslandWindow", true,
            "TPd6k3yfK9GC8Xa2gUWQYDbrJDfVrQmjhWd", true,
            "MultitaskingViewFrame", true,
            "ForegroundStaging", true,
            "Shell_InputSwitchTopLevelWindow", true
        )
        if systemClasses.Has(class) || InStr(class, "Popup")
            return false

        title := ""
        try title := WinGetTitle("ahk_id " . hwnd)
        catch
            return false
        if (title == "")
            return false

        return true
    }

    static EnforcePosition(hwnd, expX, expY, expW, expH, mode) {
        if !hwnd || !WinExist("ahk_id " . hwnd)
            return

        minMax := 0
        try minMax := WinGetMinMax("ahk_id " . hwnd)
        catch
            return

        if (mode == 1) {
            if (minMax != 1)
                try WinMaximize("ahk_id " . hwnd)
            return
        }

        if (minMax != 0)
            return

        try {
            WinGetPos(&cx, &cy, &cw, &ch, "ahk_id " . hwnd)
            if (Abs(cx - expX) > 40 || Abs(cy - expY) > 40 || Abs(cw - expW) > 40 || Abs(ch - expH) > 40) {
                WinMove(expX, expY, expW, expH, "ahk_id " . hwnd)
            }
        }
    }

    static IsQuarterWindowInMiddle(wx, wy, ww, wh, wL, wT, workW, workH, isVertical) {
        ratioW := ww / workW
        ratioH := wh / workH
        if (Abs(ratioW - 0.5) > 0.12 || Abs(ratioH - 0.5) > 0.15)
            return false

        if (!isVertical) {
            midX := wx + (ww / 2)
            return Abs(midX - (wL + (workW / 2))) <= (workW * 0.12)
        } else {
            midY := wy + (wh / 2)
            return Abs(midY - (wT + (workH / 2))) <= (workH * 0.12)
        }
    }

    static GetWindowNormalRect(hwnd, &ww, &wh, &isMaximized, &wx := 0, &wy := 0) {
        wx := 0, wy := 0, ww := 0, wh := 0, isMaximized := false

        minMax := 0
        try minMax := WinGetMinMax("ahk_id " . hwnd)
        catch
            return false

        if (minMax == 1) {
            isMaximized := true
            return true
        }

        if (minMax == -1) {
            wp := Buffer(44, 0)
            NumPut("UInt", 44, wp, 0)
            if DllCall("User32\GetWindowPlacement", "Ptr", hwnd, "Ptr", wp) {
                flags := NumGet(wp, 4, "UInt")
                if (flags & 0x0002) {
                    isMaximized := true
                    return true
                }
                rcL := NumGet(wp, 28, "Int")
                rcT := NumGet(wp, 32, "Int")
                rcR := NumGet(wp, 36, "Int")
                rcB := NumGet(wp, 40, "Int")
                wx := rcL
                wy := rcT
                ww := rcR - rcL
                wh := rcB - rcT
                if (ww > 60 && wh > 60)
                    return true
            }
            return false
        }

        try {
            WinGetPos(&wx, &wy, &ww, &wh, "ahk_id " . hwnd)
            return (ww > 60 && wh > 60)
        }
        return false
    }

    static DetectDominantMode(targetMon, newHwnd, &visibleWins) {
        visibleWins := []
        rawCandidates := this.GetCandidateWindows(targetMon)

        countMap := Map(1, 0, 2, 0, 3, 0, 4, 0, 5, 0, 6, 0)
        validTotal := 0
        hasCenterQuarterWin := false

        wL := 0, wT := 0, wR := 0, wB := 0
        if !MonitorGetWorkArea(targetMon, &wL, &wT, &wR, &wB)
            return this.DEFAULT_SPLIT_MODE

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
            if !this.GetWindowNormalRect(h, &ww, &wh, &isMax, &wx, &wy)
                continue

            validTotal++
            if (isMax) {
                countMap[1]++
                continue
            }

            ; 只要屏幕中间存在 1/4 窗口 (非最小化)，直接判定为自动 6 槽位
            if (minMax == 0 && this.IsQuarterWindowInMiddle(wx, wy, ww, wh, wL, wT, workW, workH, isVertical)) {
                hasCenterQuarterWin := true
                countMap[6]++
                continue
            }

            ratioW := ww / workW
            ratioH := wh / workH

            if (!isVertical) {
                isStd3Col := (Abs(wx - wL) <= 25) || (Abs(wx - (wL + workW / 3)) <= 25) || (Abs(wx - (wL + 2 * workW / 3)) <= 25)
                if (ratioH >= 0.70 && Abs(ww - stack5WinW) <= 45 && (!isStd3Col || (this.lastSplitModes.Has(targetMon) && this.lastSplitModes[targetMon] == 5))) {
                    countMap[5]++
                } else if (Abs(ratioW - 0.25) <= 0.08 && Abs(ratioH - 0.5) <= 0.15) {
                    countMap[6]++
                } else if ((Abs(ratioW - 0.5) <= 0.12 && Abs(ratioH - 0.5) <= 0.15) || (ratioW <= 0.28 && ratioH >= 0.70)) {
                    countMap[4]++
                } else if (Abs(ratioW - 0.333) <= 0.08 && ratioH >= 0.70) {
                    countMap[3]++
                } else if (Abs(ratioW - 0.5) <= 0.12 && ratioH >= 0.70) {
                    countMap[2]++
                } else if (ratioW >= 0.85 && ratioH >= 0.85) {
                    countMap[1]++
                } else {
                    areaRatio := (ww * wh) / (workW * workH)
                    if (areaRatio >= 0.75)
                        countMap[1]++
                    else if (areaRatio >= 0.40)
                        countMap[2]++
                    else if (areaRatio >= 0.28)
                        countMap[3]++
                    else
                        countMap[4]++
                }
            } else {
                if (Abs(ratioH - 0.25) <= 0.08 && Abs(ratioW - 0.5) <= 0.15) {
                    countMap[6]++
                } else if ((Abs(ratioW - 0.5) <= 0.12 && Abs(ratioH - 0.5) <= 0.15) || (ratioH <= 0.28 && ratioW >= 0.70)) {
                    countMap[4]++
                } else if (Abs(ratioH - 0.333) <= 0.08 && ratioW >= 0.70) {
                    countMap[3]++
                } else if (Abs(ratioH - 0.5) <= 0.12 && ratioW >= 0.70) {
                    countMap[2]++
                } else if (ratioW >= 0.85 && ratioH >= 0.85) {
                    countMap[1]++
                } else {
                    areaRatio := (ww * wh) / (workW * workH)
                    if (areaRatio >= 0.75)
                        countMap[1]++
                    else if (areaRatio >= 0.40)
                        countMap[2]++
                    else if (areaRatio >= 0.28)
                        countMap[3]++
                    else
                        countMap[4]++
                }
            }
        }

        if (hasCenterQuarterWin)
            return 6

        if (validTotal == 0)
            return this.lastSplitModes.Has(targetMon) ? this.lastSplitModes[targetMon] : this.DEFAULT_SPLIT_MODE

        bestMode := this.DEFAULT_SPLIT_MODE
        maxCount := 0
        for m in [6, 5, 4, 3, 2, 1] {
            if (countMap[m] > maxCount) {
                maxCount := countMap[m]
                bestMode := m
            }
        }

        return (maxCount > 0) ? bestMode : (this.lastSplitModes.Has(targetMon) ? this.lastSplitModes[targetMon] : this.DEFAULT_SPLIT_MODE)
    }

    static IsValidNewWindow(hwnd) {
        if !hwnd || !WinExist("ahk_id " . hwnd)
            return false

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

        title := ""
        try title := WinGetTitle("ahk_id " . hwnd)
        catch
            return false
        if (title == "")
            return false

        exStyle := 0
        try exStyle := WinGetExStyle("ahk_id " . hwnd)
        catch
            return false
        if ((exStyle & 0x00000080) && !(exStyle & 0x00040000))
            return false

        owner := DllCall("User32\GetWindow", "Ptr", hwnd, "UInt", 4, "Ptr")
        if (owner != 0 && DllCall("User32\IsWindowVisible", "Ptr", owner))
            return false

        style := 0
        try style := WinGetStyle("ahk_id " . hwnd)
        catch
            return false
        if !(style & 0x00010000) || !(style & 0x00040000)
            return false

        class := ""
        try class := WinGetClass("ahk_id " . hwnd)
        catch
            return false
        static ignoreClasses := Map(
            "Progman", true,
            "WorkerW", true,
            "Shell_TrayWnd", true,
            "Shell_SecondaryTrayWnd", true,
            "Windows.UI.Core.CoreWindow", true,
            "XamlExplorerHostIslandWindow", true,
            "TPd6k3yfK9GC8Xa2gUWQYDbrJDfVrQmjhWd", true,
            "MultitaskingViewFrame", true,
            "ForegroundStaging", true,
            "Shell_InputSwitchTopLevelWindow", true,
            "#32770", true
        )
        if ignoreClasses.Has(class) || InStr(class, "Popup")
            return false

        procName := ""
        try procName := StrLower(WinGetProcessName("ahk_id " . hwnd))
        catch
            return false
        static ignoreProcs := Map(
            "snipaste.exe", true,
            "pixpin.exe", true,
            "snippingtool.exe", true,
            "snippingtoolapp.exe", true,
            "powertoys.exe", true
        )
        if ignoreProcs.Has(procName)
            return false

        return true
    }

    static SwapMonitors() {
        this.ResetSlotCycle()
        monCount := MonitorGetCount()
        if (monCount < 2)
            return

        curMon := this.GetCurrentMouseMonitor()
        monA := curMon
        monB := (curMon == 1) ? 2 : 1

        aL := 0, aT := 0, aR := 0, aB := 0
        bL := 0, bT := 0, bR := 0, bB := 0
        if !MonitorGetWorkArea(monA, &aL, &aT, &aR, &aB) || !MonitorGetWorkArea(monB, &bL, &bT, &bR, &bB)
            return

        aW := aR - aL, aH := aB - aT
        bW := bR - bL, bH := bB - bT

        winsA := this.GetCandidateWindows(monA)
        winsB := this.GetCandidateWindows(monB)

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
            this.BringToTop(activeHwnd)
        }
    }

    static TransferWindow(hwnd, srcL, srcT, srcW, srcH, dstL, dstT, dstW, dstH, dstR, dstB) {
        if !WinExist("ahk_id " . hwnd)
            return

        minMax := 0
        try minMax := WinGetMinMax("ahk_id " . hwnd)
        catch
            return

        if (minMax == 1) {
            try WinRestore("ahk_id " . hwnd)
            Sleep(20)
            try WinMove(dstL + (dstW // 4), dstT + (dstH // 4), dstW // 2, dstH // 2, "ahk_id " . hwnd)
            try WinMaximize("ahk_id " . hwnd)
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
                newX := dstL + Round(relX * dstW)
                newY := dstT + Round(relY * dstH)
                newX := Max(dstL, Min(newX, dstR - newW))
                newY := Max(dstT, Min(newY, dstB - newH))

                NumPut("Int", newX, wp, 28)
                NumPut("Int", newY, wp, 32)
                NumPut("Int", newX + newW, wp, 36)
                NumPut("Int", newY + newH, wp, 40)
                DllCall("User32\SetWindowPlacement", "Ptr", hwnd, "Ptr", wp)
            }
            return
        }

        try {
            WinGetPos(&wx, &wy, &ww, &wh, "ahk_id " . hwnd)
            relX := (wx - srcL) / srcW
            relY := (wy - srcT) / srcH
            relW := ww / srcW
            relH := wh / srcH

            newW := Max(200, Min(dstW, Round(relW * dstW)))
            newH := Max(150, Min(dstH, Round(relH * dstH)))
            newX := dstL + Round(relX * dstW)
            newY := dstT + Round(relY * dstH)
            newX := Max(dstL, Min(newX, dstR - newW))
            newY := Max(dstT, Min(newY, dstB - newH))

            WinMove(newX, newY, newW, newH, "ahk_id " . hwnd)
        }
    }

    static ToggleWindowsZoom() {
        this.ResetSlotCycle()
        curMon := this.GetCurrentMouseMonitor()
        candidates := this.GetCandidateWindows(curMon)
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
        curMon := this.GetCurrentMouseMonitor()
        candidates := this.GetCandidateWindows(curMon)
        if (candidates.Length == 0)
            return

        Loop candidates.Length {
            hwnd := candidates[A_Index]
            try {
                if (WinGetMinMax("ahk_id " . hwnd) != -1) {
                    WinMinimize("ahk_id " . hwnd)
                }
            }
        }
    }

    static RestoreAll() {
        curMon := this.GetCurrentMouseMonitor()
        candidates := this.GetCandidateWindows(curMon)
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
                    this.BringToTop(hwnd)
                    break
                }
            }
        }
    }

    ; --- 安全前置激活窗口，彻底移除 SW_RESTORE 避免误杀最大化 ---
    static BringToTop(hwnd) {
        if !hwnd || !WinExist("ahk_id " . hwnd)
            return

        minMax := 0
        try minMax := WinGetMinMax("ahk_id " . hwnd)
        catch
            return

        ; 仅针对真实最小化窗口执行恢复，绝不执行额外 ShowWindow(9)
        if (minMax == -1) {
            try WinRestore("ahk_id " . hwnd)
            Sleep(30)
        }

        curThread := DllCall("Kernel32\GetCurrentThreadId", "UInt")
        fgHwnd := DllCall("User32\GetForegroundWindow", "Ptr")
        fgThread := DllCall("User32\GetWindowThreadProcessId", "Ptr", fgHwnd, "Ptr", 0, "UInt")

        if (fgThread != 0 && fgThread != curThread)
            DllCall("User32\AttachThreadInput", "UInt", curThread, "UInt", fgThread, "Int", 1)

        DllCall("User32\BringWindowToTop", "Ptr", hwnd)
        DllCall("User32\SetForegroundWindow", "Ptr", hwnd)
        try WinActivate("ahk_id " . hwnd)

        if (fgThread != 0 && fgThread != curThread)
            DllCall("User32\AttachThreadInput", "UInt", curThread, "UInt", fgThread, "Int", 0)
    }

    static GetWindowMonitor(hwnd) {
        if !hwnd || !WinExist("ahk_id " . hwnd)
            return this.GetCurrentMouseMonitor()

        wx := 0, wy := 0, ww := 0, wh := 0
        minMax := 0
        try minMax := WinGetMinMax("ahk_id " . hwnd)
        catch
            return this.GetCurrentMouseMonitor()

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

        if (ww > 0 && wh > 0 && wx > -10000 && wy > -10000) {
            midX := wx + (ww // 2)
            midY := wy + (wh // 2)

            Loop MonitorGetCount() {
                wL := 0, wT := 0, wR := 0, wB := 0
                MonitorGetWorkArea(A_Index, &wL, &wT, &wR, &wB)
                if (midX >= wL && midX < wR && midY >= wT && midY < wB)
                    return A_Index
            }
        }
        return this.GetCurrentMouseMonitor()
    }

    static GetCurrentMouseMonitor() {
        oldCoord := A_CoordModeMouse
        CoordMode("Mouse", "Screen")
        MouseGetPos(&mX, &mY)
        CoordMode("Mouse", oldCoord)

        Loop MonitorGetCount() {
            wL := 0, wT := 0, wR := 0, wB := 0
            MonitorGetWorkArea(A_Index, &wL, &wT, &wR, &wB)
            if (mX >= wL && mX < wR && mY >= wT && mY < wB)
                return A_Index
        }
        return MonitorGetPrimary()
    }

    static GetCandidateWindows(targetMon) {
        mL := 0, mT := 0, mR := 0, mB := 0
        MonitorGet(targetMon, &mL, &mT, &mR, &mB)
        candidates := []
        myPID := ProcessExist()

        static ignoreClasses := Map(
            "Progman", true,
            "WorkerW", true,
            "Shell_TrayWnd", true,
            "Shell_SecondaryTrayWnd", true,
            "Windows.UI.Core.CoreWindow", true,
            "XamlExplorerHostIslandWindow", true,
            "TPd6k3yfK9GC8Xa2gUWQYDbrJDfVrQmjhWd", true,
            "MultitaskingViewFrame", true,
            "ForegroundStaging", true,
            "Shell_InputSwitchTopLevelWindow", true
        )

        for hwnd in WinGetList() {
            if !WinExist("ahk_id " . hwnd)
                continue

            try {
                if (WinGetPID(hwnd) == myPID)
                    continue
            } catch {
                continue
            }

            className := ""
            try className := WinGetClass(hwnd)
            catch
                continue
            if ignoreClasses.Has(className) || InStr(className, "Popup")
                continue

            title := ""
            try title := WinGetTitle(hwnd)
            catch
                continue
            if (title == "")
                continue

            exStyle := 0
            try exStyle := WinGetExStyle(hwnd)
            catch
                continue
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

            if !this.IsWindowBelongToMonitor(hwnd, mL, mT, mR, mB)
                continue

            candidates.Push(hwnd)
        }
        return candidates
    }

    static IsWindowBelongToMonitor(hwnd, mL, mT, mR, mB) {
        minMax := 0
        try minMax := WinGetMinMax(hwnd)
        catch
            return false

        if (minMax == -1) {
            wp := Buffer(44, 0)
            NumPut("UInt", 44, wp, 0)
            if DllCall("User32\GetWindowPlacement", "Ptr", hwnd, "Ptr", wp) {
                rcL := NumGet(wp, 28, "Int")
                rcT := NumGet(wp, 32, "Int")
                rcR := NumGet(wp, 36, "Int")
                rcB := NumGet(wp, 40, "Int")

                if ((rcR - rcL) < 60 || (rcB - rcT) < 60)
                    return false

                midX := (rcL + rcR) // 2
                midY := (rcT + rcB) // 2
                return (midX >= mL && midX < mR && midY >= mT && midY < mB)
            }
            return false
        }

        try {
            wX := 0, wy := 0, ww := 0, wh := 0
            WinGetPos(&wX, &wy, &ww, &wh, "ahk_id " . hwnd)
            if (wW < 60 || wh < 60)
                return false

            midX := wX + (wW // 2)
            midY := wy + (wh // 2)
            return (midX >= mL && midX < mR && midY >= mT && midY < mB)
        }
        return false
    }

    static GetDwmFrameCompensation(hwnd) {
        comp := { left: 0, top: 0, right: 0, bottom: 0 }
        rectBuf := Buffer(16, 0)
        if (DllCall("dwmapi\DwmGetWindowAttribute", "Ptr", hwnd, "UInt", 9, "Ptr", rectBuf, "UInt", 16) == 0) {
            fL := NumGet(rectBuf, 0, "Int")
            fT := NumGet(rectBuf, 4, "Int")
            fR := NumGet(rectBuf, 8, "Int")
            fB := NumGet(rectBuf, 12, "Int")

            try {
                wX := 0, wy := 0, ww := 0, wh := 0
                WinGetPos(&wX, &wy, &ww, &wh, "ahk_id " . hwnd)
                if (wX > -1000 && wy > -1000 && ww > 50 && wh > 50) {
                    cL := fL - wX
                    cT := fT - wy
                    cR := (wX + ww) - fR
                    cB := (wy + wh) - fB

                    comp.left   := Max(0, Min(25, cL))
                    comp.top    := Max(0, Min(25, cT))
                    comp.right  := Max(0, Min(25, cR))
                    comp.bottom := Max(0, Min(25, cB))
                }
            }
        }
        return comp
    }
}

; ==============================================================================
;           【悬浮图标分屏触发包装器 (与 F2 + 1/2/3/4/5/6 行为完全一致)】
; ==============================================================================
TriggerTile1(*) => WindowTileManager.MaximizeAll()
TriggerTile2(*) => WindowTileManager.Tile(2)
TriggerTile3(*) => WindowTileManager.Tile(3)
TriggerTile4(*) => WindowTileManager.Tile(4)
TriggerTile5(*) => WindowTileManager.StackFive()
TriggerTile6(*) => WindowTileManager.Tile(6)
