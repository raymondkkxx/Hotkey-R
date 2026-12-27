#Requires AutoHotkey v2.0
; ==============================================================================
; 文件: Z-Modules\WindowTileManager\WtmAutoTile.ahk
; 说明: ShellHook 监听、Explorer 重启重注册、非阻塞重试队列、免检名单漏网巡检、
;       新窗口智能槽位吸附与多阶段防回弹居中校正引擎
; ==============================================================================

class WtmAutoTile {
    static SCAN_INTERVAL_MS  := 2000  ; 兜底扫描周期拉长至 2 秒，主力由 ShellHook 即时触发
    static UNREADY_IGNORE_MS := 4000  ; 非永久忽略但持续不合格的可见窗口，观察 4 秒后加入免检名单
    static rejectedSince     := Map() ; hwnd -> 首次判定为 pending 的 tick

    static InitShellHook() {
        ; 预设所有物理显示器的默认分屏状态为 4 槽位
        Loop MonitorGetCount() {
            WtmState.lastSplitModes[A_Index] := WtmState.DEFAULT_SPLIT_MODE
        }

        ; 启动/重载时快照所有现存顶层窗口，防止重载后误重排旧窗口
        this.SnapshotExistingWindows()

        DllCall("User32\RegisterShellHookWindow", "Ptr", A_ScriptHwnd)
        if (!WtmState.shellHookMsgId) {
            WtmState.shellHookMsgId := DllCall("User32\RegisterWindowMessage", "Str", "SHELLHOOK", "UInt")
            OnMessage(WtmState.shellHookMsgId, (wParam, lParam, *) => WtmAutoTile.OnShellHook(wParam, lParam))
        }

        ; 监听 Explorer 重启 (TaskbarCreated)，自动重新注册 ShellHook
        if (!WtmState.taskbarCreatedId) {
            WtmState.taskbarCreatedId := DllCall("User32\RegisterWindowMessage", "Str", "TaskbarCreated", "UInt")
            OnMessage(WtmState.taskbarCreatedId, (*) => WtmAutoTile.OnTaskbarCreated())
        }

        ; 高频巡检：监听置顶窗口尺寸是否被手动拖拽改变
        SetTimer(() => WtmPinManager.TrackPinnedWindows(), 180)
        ; 低频兜底巡检：捕获 Win11 资源管理器 / Electron 等绕过 ShellHook 或异步去遮罩的新窗口
        SetTimer(() => WtmAutoTile.ScanUnseenNewWindows(), this.SCAN_INTERVAL_MS)
    }

    static OnTaskbarCreated() {
        try DllCall("User32\RegisterShellHookWindow", "Ptr", A_ScriptHwnd)
    }

    static SnapshotExistingWindows() {
        for hwnd in WinGetList() {
            if (!hwnd || !DllCall("User32\IsWindow", "Ptr", hwnd))
                continue
            if (!DllCall("User32\IsWindowVisible", "Ptr", hwnd))
                continue
            cloaked := 0
            DllCall("dwmapi\DwmGetWindowAttribute", "Ptr", hwnd, "UInt", 14, "UInt*", &cloaked, "UInt", 4)
            ; 登记当前可见窗口与其它虚拟桌面上的已存在窗口 (DWM_CLOAKED_SHELL = 2)
            if (cloaked == 0 || cloaked == 2) {
                WtmState.knownHwnds[hwnd] := true
            }
        }
    }

    static PruneRejectedSince() {
        if (this.rejectedSince.Count == 0)
            return
        dead := []
        for h, _ in this.rejectedSince {
            if (!h || WtmState.knownHwnds.Has(h) || WtmState.processedHwnds.Has(h) || !DllCall("User32\IsWindow", "Ptr", h))
                dead.Push(h)
        }
        for h in dead {
            if this.rejectedSince.Has(h)
                this.rejectedSince.Delete(h)
        }
    }

    static ScanUnseenNewWindows() {
        global g_IsScriptPaused
        if (g_IsScriptPaused || A_IsSuspended || A_IsPaused)
            return

        if (WtmState.isTaskViewActive || WinActive("ahk_class MultitaskingViewFrame"))
            return

        WtmState.PruneProcessedHwnds()
        this.PruneRejectedSince()

        now := A_TickCount
        myPID := WtmWinUtil.GetMyPID()

        for hwnd in WinGetList() {
            if (!hwnd)
                continue

            if (WtmState.processedHwnds.Has(hwnd)) {
                WtmState.knownHwnds[hwnd] := true
                if this.rejectedSince.Has(hwnd)
                    this.rejectedSince.Delete(hwnd)
                continue
            }
            if (WtmState.knownHwnds.Has(hwnd) || WtmState.pendingAutoTile.Has(hwnd))
                continue
            if (WtmState.IsAutoTileSuppressed(hwnd) || WtmState.pinnedWindows.Has(hwnd)) {
                WtmState.knownHwnds[hwnd] := true
                if this.rejectedSince.Has(hwnd)
                    this.rejectedSince.Delete(hwnd)
                continue
            }

            ; 最小化窗口暂不展开属性探测，待恢复显示后再判定
            if DllCall("User32\IsIconic", "Ptr", hwnd)
                continue

            state := WtmWinUtil.ClassifyNewWindow(hwnd, myPID)
            if (state == "ignore") {
                WtmState.knownHwnds[hwnd] := true
                if this.rejectedSince.Has(hwnd)
                    this.rejectedSince.Delete(hwnd)
                continue
            }
            if (state == "pending") {
                if !this.rejectedSince.Has(hwnd) {
                    this.rejectedSince[hwnd] := now
                } else if (now - this.rejectedSince[hwnd] >= this.UNREADY_IGNORE_MS) {
                    WtmState.knownHwnds[hwnd] := true
                    this.rejectedSince.Delete(hwnd)
                }
                continue
            }
            if (state != "valid")
                continue

            if this.rejectedSince.Has(hwnd)
                this.rejectedSince.Delete(hwnd)

            ; 若当前屏幕本就是全屏(1)模式且新窗口已自行最大化，直接登记跳过
            if DllCall("User32\IsZoomed", "Ptr", hwnd) {
                curMon := WtmWinUtil.GetWindowMonitor(hwnd)
                curMode := WtmState.lastSplitModes.Has(curMon) ? WtmState.lastSplitModes[curMon] : WtmState.DEFAULT_SPLIT_MODE
                if (curMode == 1) {
                    WtmState.knownHwnds[hwnd] := true
                    continue
                }
            }

            this.ScheduleAutoTile(hwnd, 20)
        }
    }

    static NotifyTaskView() {
        WtmState.isTaskViewActive := true
        WtmState.taskViewTime := A_TickCount

        actHwnd := WinActive("A")
        if (actHwnd && WinExist("ahk_id " . actHwnd)) {
            WtmState.lastActiveHwndBeforeTaskView := actHwnd
            curMon := WtmWinUtil.GetWindowMonitor(actHwnd)
            WtmState.lastActiveSlotBeforeTaskView := WtmGeometry.GetWindowSlotIndex(actHwnd, curMon)
        }

        WtmState.slotTopWinBeforeTaskView := Map()
        Loop MonitorGetCount() {
            mon := A_Index
            candidates := WtmWinUtil.GetCandidateWindows(mon)
            for h in candidates {
                if (WtmState.pinnedWindows.Has(h))
                    continue
                minMax := 0
                try minMax := WinGetMinMax("ahk_id " . h)
                catch
                    continue
                if (minMax != 0)
                    continue
                sIdx := WtmGeometry.GetWindowSlotIndex(h, mon)
                if (sIdx == 0)
                    continue
                key := mon . "_" . sIdx
                if !WtmState.slotTopWinBeforeTaskView.Has(key) {
                    WtmState.slotTopWinBeforeTaskView[key] := h
                }
            }
        }
    }

    static OnShellHook(wParam, lParam) {
        global g_IsScriptPaused
        if (g_IsScriptPaused || A_IsSuspended || A_IsPaused)
            return

        if (!lParam)
            return

        if (wParam == 1) {
            ; 1 = HSHELL_WINDOWCREATED (新窗口创建自适应，进入非阻塞重试队列)
            this.ScheduleAutoTile(lParam, 40)
        } else if (wParam == 2) {
            ; 2 = HSHELL_WINDOWDESTROYED (清理缓存，防止 HWND 复用造成误判)
            if this.rejectedSince.Has(lParam)
                this.rejectedSince.Delete(lParam)
            WtmState.OnWindowDestroyed(lParam)
        } else if (wParam == 4 || wParam == 32772) {
            ; 4 = HSHELL_WINDOWACTIVATED, 32772 = HSHELL_RUDEAPPACTIVATED
            cls := ""
            try cls := WinGetClass("ahk_id " . lParam)
            if (cls == "MultitaskingViewFrame" || cls == "XamlExplorerHostIslandWindow" || InStr(cls, "TaskView")) {
                this.NotifyTaskView()
                return
            }

            ; 兜底漏发 HSHELL_WINDOWCREATED 的新窗口 (如 Win11 标签页资源管理器 / 复用进程应用)
            if (!WtmState.knownHwnds.Has(lParam)
             && !WtmState.processedHwnds.Has(lParam)
             && !WtmState.pendingAutoTile.Has(lParam)
             && !WtmState.IsAutoTileSuppressed(lParam)) {
                this.ScheduleAutoTile(lParam, 35)
                return
            }

            SetTimer(() => WtmAutoTile.HandleWindowActivated(lParam), -50)
        }
    }

    ; --- 焦点切换监听：保护置顶槽位不被侵入，并支持 Win+Tab 激活底层窗口弹跳 ---
    static HandleWindowActivated(hwnd) {
        if (!hwnd || !WinExist("ahk_id " . hwnd))
            return

        WtmState.CleanPinnedWindows()
        if (WtmState.pinnedWindows.Has(hwnd))
            return

        if !WtmWinUtil.IsValidWindowForEvacuate(hwnd)
            return

        if (WtmState.IsAutoTileSuppressed(hwnd))
            return

        minMax := 0
        try minMax := WinGetMinMax("ahk_id " . hwnd)
        catch
            return

        ; 激活窗口处于最大化状态时直接退出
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

        if (minMax == 1)
            return

        curMon := WtmWinUtil.GetWindowMonitor(hwnd)
        wL := 0, wT := 0, wR := 0, wB := 0
        if !MonitorGetWorkArea(curMon, &wL, &wT, &wR, &wB)
            return

        workW := wR - wL
        workH := wB - wT
        isVertical := (workW < workH)
        splitCount := WtmState.lastSplitModes.Has(curMon) ? WtmState.lastSplitModes[curMon] : WtmState.DEFAULT_SPLIT_MODE
        slots := WtmGeometry.CalculateSlots(splitCount, wL, wT, workW, workH, isVertical)
        if (slots.Length <= 1)
            return

        curSlotIdx := WtmGeometry.GetWindowSlotIndex(hwnd, curMon)
        if (curSlotIdx == 0)
            return

        pinnedSlotMap := WtmPinManager.GetPinnedSlotMap(curMon)

        isFromWinTab := (WtmState.isTaskViewActive || (WtmState.taskViewTime > 0 && (A_TickCount - WtmState.taskViewTime < 15000)))
        WtmState.isTaskViewActive := false
        WtmState.taskViewTime := 0

        slotKey := curMon . "_" . curSlotIdx
        wasCoveredBeforeTaskView := false
        if WtmState.slotTopWinBeforeTaskView.Has(slotKey) {
            topHwndBefore := WtmState.slotTopWinBeforeTaskView[slotKey]
            if (topHwndBefore != hwnd && WinExist("ahk_id " . topHwndBefore)) {
                wasCoveredBeforeTaskView := true
            }
        }

        ; 核心防护 1：落在已被置顶窗口占用的槽位内时，立即迁往非置顶空闲/最久未使用槽位
        if (pinnedSlotMap.Has(curSlotIdx)) {
            bestTargetSlotIdx := WtmGeometry.PickBestNonPinnedSlot(curMon, slots, curSlotIdx, hwnd)
            if (bestTargetSlotIdx > 0) {
                WtmState.CancelEnforceForHwnd(hwnd)
                WtmWinUtil.ApplySlotToWindow(hwnd, slots[bestTargetSlotIdx])
                try WinSetAlwaysOnTop(0, "ahk_id " . hwnd)
                WtmWinUtil.BringToTop(hwnd)
                WtmState.slotLastActiveTime[curMon . "_" . bestTargetSlotIdx] := A_TickCount
            }
            return
        }

        ; 核心防护 2：Win+Tab 激活普通槽位中被覆盖窗口时，弹跳至其他非置顶槽位
        isInRecentSlot := (curSlotIdx == WtmState.lastActiveSlotBeforeTaskView)
        if (isFromWinTab && wasCoveredBeforeTaskView && isInRecentSlot) {
            bestTargetSlotIdx := WtmGeometry.PickBestNonPinnedSlot(curMon, slots, curSlotIdx, hwnd)
            if (bestTargetSlotIdx > 0) {
                WtmState.CancelEnforceForHwnd(hwnd)
                WtmWinUtil.ApplySlotToWindow(hwnd, slots[bestTargetSlotIdx])
                try WinSetAlwaysOnTop(0, "ahk_id " . hwnd)
                WtmWinUtil.BringToTop(hwnd)
                WtmState.slotLastActiveTime[curMon . "_" . bestTargetSlotIdx] := A_TickCount
                return
            }
        }

        WtmState.slotLastActiveTime[curMon . "_" . curSlotIdx] := A_TickCount
    }

    static HandleAutoTile(hwnd) {
        this.ScheduleAutoTile(hwnd, 0)
    }

    ; --- 非阻塞延迟重试调度器：防止因短暂 cloaked/无标题/尺寸未提交而漏吸附 ---
    static ScheduleAutoTile(hwnd, delayMs := 40) {
        global g_IsScriptPaused
        if (!hwnd || g_IsScriptPaused || A_IsSuspended || A_IsPaused)
            return

        if !DllCall("User32\IsWindow", "Ptr", hwnd)
            return

        if (WtmState.IsAutoTileSuppressed(hwnd)) {
            WtmState.knownHwnds[hwnd] := true
            return
        }

        if (WtmState.processedHwnds.Has(hwnd) || WtmState.pinnedWindows.Has(hwnd)) {
            WtmState.knownHwnds[hwnd] := true
            return
        }

        if (WtmState.pendingAutoTile.Has(hwnd))
            return

        timerFn := () => WtmAutoTile.TryAutoTileStep(hwnd)
        WtmState.pendingAutoTile[hwnd] := {
            startTick: A_TickCount,
            attempts: 0,
            timerFn: timerFn
        }

        if (delayMs <= 0) {
            this.TryAutoTileStep(hwnd)
        } else {
            SetTimer(timerFn, -delayMs)
        }
    }

    static TryAutoTileStep(hwnd) {
        global g_IsScriptPaused
        if (!hwnd || g_IsScriptPaused || A_IsSuspended || A_IsPaused) {
            WtmState.CancelPendingAutoTile(hwnd)
            return
        }

        if (!DllCall("User32\IsWindow", "Ptr", hwnd)) {
            if this.rejectedSince.Has(hwnd)
                this.rejectedSince.Delete(hwnd)
            WtmState.CancelPendingAutoTile(hwnd)
            return
        }

        if (WtmState.IsAutoTileSuppressed(hwnd) || WtmState.processedHwnds.Has(hwnd) || WtmState.pinnedWindows.Has(hwnd)) {
            WtmState.knownHwnds[hwnd] := true
            if this.rejectedSince.Has(hwnd)
                this.rejectedSince.Delete(hwnd)
            WtmState.CancelPendingAutoTile(hwnd)
            return
        }

        if (!WtmState.pendingAutoTile.Has(hwnd))
            return

        info := WtmState.pendingAutoTile[hwnd]
        info.attempts++
        elapsed := A_TickCount - info.startTick

        state := WtmWinUtil.ClassifyNewWindow(hwnd)
        if (state == "dead") {
            if this.rejectedSince.Has(hwnd)
                this.rejectedSince.Delete(hwnd)
            WtmState.CancelPendingAutoTile(hwnd)
            return
        }

        ; 永久忽略的系统类或截图工具直接中止并登记免检名单，避免无效轮询
        if (state == "ignore") {
            WtmState.knownHwnds[hwnd] := true
            if this.rejectedSince.Has(hwnd)
                this.rejectedSince.Delete(hwnd)
            WtmState.CancelPendingAutoTile(hwnd)
            return
        }

        ready := false
        if (state == "valid") {
            w := 0, h := 0
            try WinGetPos(,, &w, &h, "ahk_id " . hwnd)
            if (w > 120 && h > 120) {
                ready := true
            }
        }

        if (!ready) {
            if (elapsed >= WtmState.AUTO_TILE_MAX_WAIT_MS) {
                ; 若窗口已可见且无遮罩但超时仍未通过校验（如小型浮窗/不可缩放框），标记已见避免反复入队
                if (state == "pending" || state == "valid") {
                    WtmState.knownHwnds[hwnd] := true
                    if this.rejectedSince.Has(hwnd)
                        this.rejectedSince.Delete(hwnd)
                }
                WtmState.CancelPendingAutoTile(hwnd)
                return
            }
            SetTimer(info.timerFn, -WtmState.AUTO_TILE_RETRY_MS)
            return
        }

        if this.rejectedSince.Has(hwnd)
            this.rejectedSince.Delete(hwnd)
        WtmState.CancelPendingAutoTile(hwnd)
        this.ExecuteAutoTile(hwnd)
    }

    ; --- 新窗口智能吸附分屏核心执行 ---
    static ExecuteAutoTile(hwnd) {
        if (!hwnd || !DllCall("User32\IsWindow", "Ptr", hwnd))
            return

        WtmPinManager.SyncPinnedWindowsState()

        if (WtmState.IsAutoTileSuppressed(hwnd) || WtmState.processedHwnds.Has(hwnd) || WtmState.pinnedWindows.Has(hwnd))
            return

        if (!WtmWinUtil.IsValidNewWindow(hwnd))
            return

        now := A_TickCount
        WtmState.processedHwnds[hwnd] := now
        WtmState.knownHwnds[hwnd] := true
        WtmState.PruneProcessedHwnds(15000)

        targetMon := WtmWinUtil.GetCurrentMouseMonitor()
        wL := 0, wT := 0, wR := 0, wB := 0
        if !MonitorGetWorkArea(targetMon, &wL, &wT, &wR, &wB)
            return

        workW := wR - wL
        workH := wB - wT

        visibleWins := []
        dominantMode := WtmGeometry.DetectDominantMode(targetMon, hwnd, &visibleWins)
        WtmState.lastSplitModes[targetMon] := dominantMode

        if (dominantMode == 1) {
            minMax := 0
            try minMax := WinGetMinMax("ahk_id " . hwnd)
            fullSlot := { x: wL, y: wT, w: workW, h: workH }
            seq := WtmState.NextAutoTileSeq(hwnd)
            tiledTick := A_TickCount

            if (minMax == -1 || (minMax == 1 && WtmWinUtil.GetWindowMonitor(hwnd) != targetMon)) {
                WtmWinUtil.EnsureNormal(hwnd, 25)
                minMax := 0
            }

            if (minMax != 1) {
                ; 先贴合目标显示器完整工作区（不再缩成居中 1/2x1/2），再最大化并附带 SW_MAXIMIZE 兜底
                WtmWinUtil.ApplySlotToWindow(hwnd, fullSlot)
                WtmWinUtil.EnsureMaximized(hwnd, 25)
            }

            WtmWinUtil.BringToTop(hwnd)
            this.ScheduleEnforceSequence(hwnd, fullSlot, 1, seq, tiledTick)
            return
        }

        slots := WtmGeometry.CalculateSlots(dominantMode, wL, wT, workW, workH, (workW < workH))
        slotCount := slots.Length
        if (slotCount == 0)
            return

        pinnedOccupiedSlots := WtmPinManager.GetPinnedSlotMap(targetMon)
        isOverlappingMode := (dominantMode == 5 || dominantMode == 6)

        slotTopRank := Map()
        occupiedMap := Map()

        for zIdx, exHwnd in visibleWins {
            if (WtmState.pinnedWindows.Has(exHwnd))
                continue

            try {
                bestSlot := WtmGeometry.GetWindowSlotIndex(exHwnd, targetMon, dominantMode)
                if (bestSlot == 0)
                    continue

                ex := 0, ey := 0, ew := 0, eh := 0
                WinGetPos(&ex, &ey, &ew, &eh, "ahk_id " . exHwnd)
                tSlot := slots[bestSlot]

                if (isOverlappingMode) {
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

                sKey := targetMon . "_" . bestSlot
                if !WtmState.slotLastActiveTime.Has(sKey) {
                    WtmState.slotLastActiveTime[sKey] := now - (zIdx * 100)
                }
            }
        }

        chosenSlotIdx := 0

        ; 规则 1：优先承接刚释放出的旧置顶槽位
        if (WtmState.recentlyVacatedSlots.Has(targetMon)) {
            vacatedSlot := WtmState.recentlyVacatedSlots[targetMon]
            WtmState.recentlyVacatedSlots.Delete(targetMon)
            if (!pinnedOccupiedSlots.Has(vacatedSlot) && vacatedSlot <= slotCount) {
                chosenSlotIdx := vacatedSlot
            }
        }

        ; 规则 2：分配至未被占领且未置顶的空闲槽位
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

        ; 规则 3：槽位全满时 (重叠布局按最早激活顺序替换，常规布局按 Z 序 LRU 替换)
        if (chosenSlotIdx == 0) {
            if (isOverlappingMode) {
                oldestActiveTime := 0x7FFFFFFFFFFFFFFF
                oldestZRank := -1
                for sIdx, s in slots {
                    if pinnedOccupiedSlots.Has(sIdx)
                        continue
                    sKey := targetMon . "_" . sIdx
                    actTime := WtmState.slotLastActiveTime.Has(sKey) ? WtmState.slotLastActiveTime[sKey] : 0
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

        WtmWinUtil.EnsureNormal(hwnd, 25)

        targetSlot := slots[chosenSlotIdx]
        seq := WtmState.NextAutoTileSeq(hwnd)
        tiledTick := A_TickCount

        WtmWinUtil.ApplySlotToWindow(hwnd, targetSlot)
        WtmWinUtil.BringToTop(hwnd)
        WtmState.slotLastActiveTime[targetMon . "_" . chosenSlotIdx] := A_TickCount

        ; 多阶段回弹校正：防止应用在启动后异步恢复居中默认位置/尺寸
        this.ScheduleEnforceSequence(hwnd, targetSlot, dominantMode, seq, tiledTick)
    }

    static ScheduleEnforceSequence(hwnd, targetSlot, mode, seq, tiledTick) {
        timerList := []
        delays := WtmState.ENFORCE_DELAYS_MS
        total := delays.Length
        for idx, delayMs in delays {
            isFinal := (idx == total)
            fn := ((h, slotObj, m, s, tTick, fin, *) => WtmAutoTile.EnforcePosition(h, slotObj.x, slotObj.y, slotObj.w, slotObj.h, m, s, true, tTick, fin)).Bind(hwnd, targetSlot, mode, seq, tiledTick, isFinal)
            timerList.Push(fn)
            SetTimer(fn, -delayMs)
        }
        WtmState.enforceTimers[hwnd] := timerList
    }

    ; --- 多阶段回弹校正 (带序列令牌验证与左键拖拽让步) ---
    static EnforcePosition(hwnd, expX, expY, expW, expH, mode, seq := 0, isSlotCoords := true, tiledTick := 0, isFinal := true) {
        if (isFinal && WtmState.enforceTimers.Has(hwnd)) {
            if (seq == 0 || (WtmState.autoTileSeq.Has(hwnd) && WtmState.autoTileSeq[hwnd] == seq))
                WtmState.enforceTimers.Delete(hwnd)
        }

        if (!hwnd || !DllCall("User32\IsWindow", "Ptr", hwnd)) {
            WtmState.CancelEnforceForHwnd(hwnd)
            return
        }

        ; 过期校验令牌直接丢弃，不干扰后续手动操作
        if (seq > 0 && (!WtmState.autoTileSeq.Has(hwnd) || WtmState.autoTileSeq[hwnd] != seq))
            return

        if (WtmState.IsAutoTileSuppressed(hwnd) || WtmState.pinnedWindows.Has(hwnd)) {
            WtmState.CancelEnforceForHwnd(hwnd)
            return
        }

        ; 用户正在按住左键拖拽/缩放该窗口时，立刻放弃后续自动回拉
        if (GetKeyState("LButton", "P")) {
            actHwnd := WinActive("A")
            hoverRoot := 0
            MouseGetPos(,, &mRaw)
            if (mRaw) {
                hoverRoot := DllCall("User32\GetAncestor", "Ptr", mRaw, "UInt", 2, "Ptr")
                if (!hoverRoot)
                    hoverRoot := mRaw
            }
            if (actHwnd == hwnd || hoverRoot == hwnd) {
                WtmState.CancelEnforceForHwnd(hwnd)
                return
            }
        }

        minMax := 0
        try minMax := WinGetMinMax("ahk_id " . hwnd)
        catch
            return

        if (minMax == -1) {
            WtmState.CancelEnforceForHwnd(hwnd)
            return
        }

        if (mode == 1) {
            needFix := (minMax != 1)
            if (!needFix && expW > 0 && expH > 0) {
                ptX := expX + (expW // 2)
                ptY := expY + (expH // 2)
                pt := ((ptY & 0xFFFFFFFF) << 32) | (ptX & 0xFFFFFFFF)
                expMonH := DllCall("User32\MonitorFromPoint", "Int64", pt, "UInt", 2, "Ptr")
                curMonH := DllCall("User32\MonitorFromWindow", "Ptr", hwnd, "UInt", 2, "Ptr")
                if (expMonH && curMonH && expMonH != curMonH)
                    needFix := true
            }

            if (needFix) {
                if (minMax == 1)
                    WtmWinUtil.EnsureNormal(hwnd, 20)
                if (expW > 0 && expH > 0)
                    WtmWinUtil.ApplySlotToWindow(hwnd, { x: expX, y: expY, w: expW, h: expH })
                WtmWinUtil.EnsureMaximized(hwnd, 20)
            }
            return
        }

        ; 分屏模式下若应用在刚创建 1.8 秒内自行最大化，恢复正常态并重新贴合槽位
        if (minMax == 1) {
            if (tiledTick > 0 && (A_TickCount - tiledTick) <= 1800) {
                if !WtmWinUtil.EnsureNormal(hwnd, 20)
                    return
            } else {
                WtmState.CancelEnforceForHwnd(hwnd)
                return
            }
        }

        if (isSlotCoords) {
            comp := WtmWinUtil.GetDwmFrameCompensation(hwnd)
            targetX := expX - comp.left
            targetY := expY - comp.top
            targetW := expW + comp.left + comp.right
            targetH := expH + comp.top + comp.bottom
        } else {
            targetX := expX
            targetY := expY
            targetW := expW
            targetH := expH
        }

        tol := WtmState.ENFORCE_TOLERANCE_PX
        try {
            cx := 0, cy := 0, cw := 0, ch := 0
            WinGetPos(&cx, &cy, &cw, &ch, "ahk_id " . hwnd)
            if (cx <= -10000 || cy <= -10000)
                return
            if (Abs(cx - targetX) > tol || Abs(cy - targetY) > tol || Abs(cw - targetW) > tol || Abs(ch - targetH) > tol) {
                WinMove(targetX, targetY, targetW, targetH, "ahk_id " . hwnd)
            }
        }
    }
}