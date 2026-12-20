#Requires AutoHotkey v2.0
; ==============================================================================
; 文件: Z-Modules\WindowTileManager\WtmState.ahk
; 说明: 全局常量、共享运行时状态、抑制控制、令牌/定时器管理与句柄安全清理
; ==============================================================================

class WtmState {
    ; --- 核心布局与调优常量 ---
    static DEFAULT_SPLIT_MODE    := 4
    static PINNED_GAP            := 12     ; 置顶卡片窗口内缩间距 (像素)
    static NORMAL_GAP            := 1      ; 普通非置顶窗口之间的物理间距 (像素)
    static SPLIT6_CENTER_GAP     := 30     ; 6槽位分屏下左右两侧窗口之间的水平间隙 (像素)
    static AUTO_TILE_MAX_WAIT_MS := 2600   ; 等待慢启动/延迟去遮罩窗口的最大时长 (ms)
    static AUTO_TILE_RETRY_MS    := 70     ; 非阻塞重试间隔 (ms)
    static ENFORCE_TOLERANCE_PX  := 12     ; 回弹校验容差 (px)
    static ENFORCE_DELAYS_MS     := [160, 420, 850, 1450] ; 多阶段回弹校正时间点 (ms)
    static SLOT_CYCLE_TIMEOUT_MS := 5000   ; 超过5秒未继续点击则重置单槽位轮换快照

    ; --- 显示器布局与置顶窗口状态 ---
    static lastSplitModes       := Map()   ; mon -> splitCount
    static processedHwnds       := Map()   ; hwnd -> tick (短期去重缓存)
    static pinnedWindows        := Map()   ; hwnd -> { mon, slotIdx, slot, time, w, h, graceTime }
    static recentlyVacatedSlots := Map()   ; mon -> slotIdx (刚释放置顶的槽位记忆)

    ; --- 防漏吸附与防居中回退状态 ---
    static knownHwnds      := Map()        ; hwnd -> true (启动快照 + 已处理/永久忽略窗口)
    static pendingAutoTile := Map()        ; hwnd -> { startTick, attempts, timerFn }
    static autoTileSeq     := Map()        ; hwnd -> 递增序列令牌 (防止过期校正覆盖手动操作)
    static enforceTimers   := Map()        ; hwnd -> Array<Func>
    static suppressMap     := Map()        ; hwnd -> expireTick
    static shellHookMsgId  := 0
    static taskbarCreatedId := 0

    ; --- Win+Tab / Task View 快照与激活时序 ---
    static isTaskViewActive             := false
    static taskViewTime                 := 0
    static lastActiveHwndBeforeTaskView := 0
    static lastActiveSlotBeforeTaskView := 0
    static slotTopWinBeforeTaskView     := Map() ; "mon_slotIdx" -> hwnd
    static slotLastActiveTime           := Map() ; "mon_slotIdx" -> tick

    ; --- 单槽位被覆盖窗口轮换状态 ---
    static slotCycleList           := []
    static slotCycleIndex          := 0
    static slotCycleLastTick       := 0
    static slotCycleKey            := ""
    static suppressAutoResizeHwnd  := 0
    static suppressAutoResizeUntil := 0

    ; --- 标记窗口为手动接管：取消待吸附/校正定时器并登记 knownHwnds ---
    static MarkManuallyManaged(hwnd) {
        if (!hwnd)
            return
        this.CancelPendingAutoTile(hwnd)
        this.CancelEnforceForHwnd(hwnd)
        this.knownHwnds[hwnd] := true
    }

    ; --- 供外部模块 (如 PWAManager / 轮换) 统一抑制指定窗口的自动吸附 ---
    static SuppressAutoTile(hwnd, durationMs := 3000) {
        if (!hwnd)
            return
        expire := A_TickCount + durationMs
        this.suppressMap[hwnd] := expire
        this.processedHwnds[hwnd] := A_TickCount
        this.knownHwnds[hwnd] := true
        this.suppressAutoResizeHwnd := hwnd
        this.suppressAutoResizeUntil := expire
        this.CancelPendingAutoTile(hwnd)
        this.CancelEnforceForHwnd(hwnd)
    }

    static IsAutoTileSuppressed(hwnd) {
        now := A_TickCount
        if (this.suppressAutoResizeHwnd == hwnd && now <= this.suppressAutoResizeUntil)
            return true
        if (this.suppressMap.Has(hwnd)) {
            if (now <= this.suppressMap[hwnd])
                return true
            this.suppressMap.Delete(hwnd)
        }
        return false
    }

    static CancelPendingAutoTile(hwnd) {
        if (this.pendingAutoTile.Has(hwnd)) {
            info := this.pendingAutoTile[hwnd]
            if (info.HasOwnProp("timerFn") && info.timerFn != "") {
                try SetTimer(info.timerFn, 0)
            }
            this.pendingAutoTile.Delete(hwnd)
        }
    }

    static CancelEnforceForHwnd(hwnd) {
        this.autoTileSeq[hwnd] := this.autoTileSeq.Has(hwnd) ? (this.autoTileSeq[hwnd] + 1) : 1
        if (this.enforceTimers.Has(hwnd)) {
            for fn in this.enforceTimers[hwnd] {
                try SetTimer(fn, 0)
            }
            this.enforceTimers.Delete(hwnd)
        }
    }

    static NextAutoTileSeq(hwnd) {
        this.CancelEnforceForHwnd(hwnd)
        return this.autoTileSeq[hwnd]
    }

    ; --- 窗口销毁时统一清除关联缓存，防止 HWND 复用造成误判 ---
    static OnWindowDestroyed(hwnd) {
        if (!hwnd)
            return
        this.CancelPendingAutoTile(hwnd)
        this.CancelEnforceForHwnd(hwnd)
        if (this.knownHwnds.Has(hwnd))
            this.knownHwnds.Delete(hwnd)
        if (this.processedHwnds.Has(hwnd))
            this.processedHwnds.Delete(hwnd)
        if (this.suppressMap.Has(hwnd))
            this.suppressMap.Delete(hwnd)
        if (this.pinnedWindows.Has(hwnd))
            this.pinnedWindows.Delete(hwnd)
    }

    ; --- 两阶段安全删除失效句柄 (避免遍历 Map 时直接 Delete) ---
    static PruneMapDeadHwnds(targetMap) {
        dead := []
        for h, _ in targetMap {
            if (!h || !DllCall("User32\IsWindow", "Ptr", h))
                dead.Push(h)
        }
        for h in dead {
            if (targetMap.Has(h))
                targetMap.Delete(h)
        }
    }

    static PruneProcessedHwnds(maxAgeMs := 15000) {
        now := A_TickCount
        expired := []
        for h, t in this.processedHwnds {
            if (!h || !DllCall("User32\IsWindow", "Ptr", h)) {
                expired.Push(h)
            } else {
                ; 同步登记外部直接写入 processedHwnds 的存活窗口，避免过期后被漏网巡检误判为新窗
                this.knownHwnds[h] := true
                if (now - t > maxAgeMs)
                    expired.Push(h)
            }
        }
        for h in expired {
            if (this.processedHwnds.Has(h))
                this.processedHwnds.Delete(h)
        }

        this.PruneMapDeadHwnds(this.knownHwnds)
        this.PruneMapDeadHwnds(this.autoTileSeq)

        expiredSup := []
        for h, expTick in this.suppressMap {
            if (!h || now > expTick || !DllCall("User32\IsWindow", "Ptr", h))
                expiredSup.Push(h)
        }
        for h in expiredSup {
            if (this.suppressMap.Has(h))
                this.suppressMap.Delete(h)
        }
    }

    static CleanPinnedWindows() {
        dead := []
        for h, _ in this.pinnedWindows {
            if !WinExist("ahk_id " . h)
                dead.Push(h)
        }
        for h in dead {
            if this.pinnedWindows.Has(h)
                this.pinnedWindows.Delete(h)
        }
    }

    ; --- 复用同一静态闭包句柄调度或取消单槽位轮换重置定时器 ---
    static SetSlotCycleResetTimer(timeoutMs) {
        static timerFn := () => WtmState.ResetSlotCycle()
        SetTimer(timerFn, timeoutMs)
    }

    static ResetSlotCycle() {
        this.SetSlotCycleResetTimer(0)
        this.slotCycleList     := []
        this.slotCycleIndex    := 0
        this.slotCycleLastTick := 0
        this.slotCycleKey      := ""
    }
}