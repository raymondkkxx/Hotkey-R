#Requires AutoHotkey v2.0
; ==============================================================================
; 文件: Z-Modules\WindowTileManager.ahk
; 说明: WindowTileManager 模块化重构统一门面入口 (Facade)
;       子模块目录: Z-Modules\WindowTileManager\
;       保持对 Hotkey-R.ahk / Hotkeys.ahk / PWAManager.ahk / ExternalTools.ahk 的完全兼容
; ==============================================================================

#Include %A_LineFile%\..\WindowTileManager\WtmState.ahk
#Include %A_LineFile%\..\WindowTileManager\WtmWinUtil.ahk
#Include %A_LineFile%\..\WindowTileManager\WtmGeometry.ahk
#Include %A_LineFile%\..\WindowTileManager\WtmPinManager.ahk
#Include %A_LineFile%\..\WindowTileManager\WtmAutoTile.ahk
#Include %A_LineFile%\..\WindowTileManager\WtmTileActions.ahk

class WindowTileManager {
    ; --- 只读常量与共享 Map 引用转发 (外部读写 Map 元素直接作用于 WtmState) ---
    static DEFAULT_SPLIT_MODE    => WtmState.DEFAULT_SPLIT_MODE
    static PINNED_GAP            => WtmState.PINNED_GAP
    static NORMAL_GAP            => WtmState.NORMAL_GAP
    static SPLIT6_CENTER_GAP     => WtmState.SPLIT6_CENTER_GAP
    static SLOT_CYCLE_TIMEOUT_MS => WtmState.SLOT_CYCLE_TIMEOUT_MS

    static lastSplitModes       => WtmState.lastSplitModes
    static processedHwnds       => WtmState.processedHwnds
    static pinnedWindows        => WtmState.pinnedWindows
    static recentlyVacatedSlots => WtmState.recentlyVacatedSlots
    static slotLastActiveTime   => WtmState.slotLastActiveTime

    ; --- 可读写状态属性转发 (兼容 Hotkeys.ahk / PWAManager.ahk 直接读写) ---
    static slotCycleList {
        get => WtmState.slotCycleList
        set => WtmState.slotCycleList := value
    }
    static slotCycleIndex {
        get => WtmState.slotCycleIndex
        set => WtmState.slotCycleIndex := value
    }
    static slotCycleLastTick {
        get => WtmState.slotCycleLastTick
        set => WtmState.slotCycleLastTick := value
    }
    static slotCycleKey {
        get => WtmState.slotCycleKey
        set => WtmState.slotCycleKey := value
    }
    static suppressAutoResizeHwnd {
        get => WtmState.suppressAutoResizeHwnd
        set => WtmState.suppressAutoResizeHwnd := value
    }
    static suppressAutoResizeUntil {
        get => WtmState.suppressAutoResizeUntil
        set => WtmState.suppressAutoResizeUntil := value
    }

    ; --- 状态控制与抑制 ---
    static SuppressAutoTile(hwnd, durationMs := 3000) => WtmState.SuppressAutoTile(hwnd, durationMs)
    static IsAutoTileSuppressed(hwnd)                 => WtmState.IsAutoTileSuppressed(hwnd)
    static CancelPendingAutoTile(hwnd)                => WtmState.CancelPendingAutoTile(hwnd)
    static CancelEnforceForHwnd(hwnd)                 => WtmState.CancelEnforceForHwnd(hwnd)
    static CleanPinnedWindows()                       => WtmState.CleanPinnedWindows()
    static ResetSlotCycle()                           => WtmState.ResetSlotCycle()

    ; --- ShellHook、异步重试队列与自适应吸附 ---
    static InitShellHook()                                                                                         => WtmAutoTile.InitShellHook()
    static OnTaskbarCreated()                                                                                      => WtmAutoTile.OnTaskbarCreated()
    static SnapshotExistingWindows()                                                                               => WtmAutoTile.SnapshotExistingWindows()
    static ScanUnseenNewWindows()                                                                                  => WtmAutoTile.ScanUnseenNewWindows()
    static NotifyTaskView()                                                                                        => WtmAutoTile.NotifyTaskView()
    static OnShellHook(wParam, lParam)                                                                             => WtmAutoTile.OnShellHook(wParam, lParam)
    static HandleWindowActivated(hwnd)                                                                             => WtmAutoTile.HandleWindowActivated(hwnd)
    static HandleAutoTile(hwnd)                                                                                    => WtmAutoTile.HandleAutoTile(hwnd)
    static ScheduleAutoTile(hwnd, delayMs := 40)                                                                   => WtmAutoTile.ScheduleAutoTile(hwnd, delayMs)
    static TryAutoTileStep(hwnd)                                                                                   => WtmAutoTile.TryAutoTileStep(hwnd)
    static ExecuteAutoTile(hwnd)                                                                                   => WtmAutoTile.ExecuteAutoTile(hwnd)
    static ScheduleEnforceSequence(hwnd, targetSlot, mode, seq, tiledTick)                                         => WtmAutoTile.ScheduleEnforceSequence(hwnd, targetSlot, mode, seq, tiledTick)
    static EnforcePosition(hwnd, expX, expY, expW, expH, mode, seq := 0, isSlotCoords := true, tiledTick := 0, isFinal := true)
        => WtmAutoTile.EnforcePosition(hwnd, expX, expY, expW, expH, mode, seq, isSlotCoords, tiledTick, isFinal)

    ; --- 卡片置顶与底层疏散 ---
    static GetPinnedSlotMap(mon)                       => WtmPinManager.GetPinnedSlotMap(mon)
    static TrackPinnedWindows()                        => WtmPinManager.TrackPinnedWindows()
    static SyncPinnedWindowsState()                    => WtmPinManager.SyncPinnedWindowsState()
    static TogglePinHoverWindow()                      => WtmPinManager.TogglePinHoverWindow()
    static UnpinWindow(hwnd, restoreSlotSize := true)  => WtmPinManager.UnpinWindow(hwnd, restoreSlotSize)
    static EvacuateSlot(targetMon, fromSlotIdx, pinnedHwnd) => WtmPinManager.EvacuateSlot(targetMon, fromSlotIdx, pinnedHwnd)
    static EvacuateUnderPinnedWindows()                => WtmPinManager.EvacuateUnderPinnedWindows()

    ; --- 分屏平铺、定向移动、跨屏与槽位轮换 ---
    static MoveWindowSlotCounterClockwise()               => WtmTileActions.MoveWindowSlotCounterClockwise()
    static MoveWindowSlotClockwise()                      => WtmTileActions.MoveWindowSlotClockwise()
    static MoveWindowBySlotStep(step := 1)                => WtmTileActions.MoveWindowBySlotStep(step)
    static MoveActiveWindow(direction)                    => WtmTileActions.MoveActiveWindow(direction)
    static MaximizeAll()                                  => WtmTileActions.MaximizeAll()
    static Tile(splitCount)                               => WtmTileActions.Tile(splitCount)
    static StackFive()                                    => WtmTileActions.StackFive()
    static CycleAllSlotsClockwise()                       => WtmTileActions.CycleAllSlotsClockwise()
    static CycleSlotUnderMouse(preserveSize := false, showDesktopAfterAll := false)
        => WtmTileActions.CycleSlotUnderMouse(preserveSize, showDesktopAfterAll)
    static SwapMonitors()                                 => WtmTileActions.SwapMonitors()
    static TransferWindow(hwnd, srcL, srcT, srcW, srcH, dstL, dstT, dstW, dstH, dstR, dstB)
        => WtmTileActions.TransferWindow(hwnd, srcL, srcT, srcW, srcH, dstL, dstT, dstW, dstH, dstR, dstB)
    static ToggleWindowsZoom()                            => WtmTileActions.ToggleWindowsZoom()
    static MinimizeAll()                                  => WtmTileActions.MinimizeAll()
    static RestoreAll()                                   => WtmTileActions.RestoreAll()

    ; --- 槽位几何与布局识别 ---
    static CalculateSlots(splitCount, left, top, width, height, isVertical) => WtmGeometry.CalculateSlots(splitCount, left, top, width, height, isVertical)
    static GetActiveMonitorSlots(mon)                                       => WtmGeometry.GetActiveMonitorSlots(mon)
    static BuildSlotCycleOrder(slotCount, isVertical := false)              => WtmGeometry.BuildSlotCycleOrder(slotCount, isVertical)
    static GetWindowSlotIndex(hwnd, mon, overrideSplitCount := 0)           => WtmGeometry.GetWindowSlotIndex(hwnd, mon, overrideSplitCount)
    static GetSlotAtPoint(ptX, ptY, slots)                                  => WtmGeometry.GetSlotAtPoint(ptX, ptY, slots)
    static IsQuarterWindowInMiddle(wx, wy, ww, wh, wL, wT, workW, workH, isVertical)
        => WtmGeometry.IsQuarterWindowInMiddle(wx, wy, ww, wh, wL, wT, workW, workH, isVertical)
    static DetectDominantMode(targetMon, newHwnd, &visibleWins)             => WtmGeometry.DetectDominantMode(targetMon, newHwnd, &visibleWins)
    static DetectLayoutForCycle(curMon, hoverWin, hoverMinMax)              => WtmGeometry.DetectLayoutForCycle(curMon, hoverWin, hoverMinMax)
    static PickBestNonPinnedSlot(mon, slots, excludeSlotIdx := 0, excludeHwnd := 0)
        => WtmGeometry.PickBestNonPinnedSlot(mon, slots, excludeSlotIdx, excludeHwnd)

    ; --- Win32 底层窗口辅助 ---
    static IsValidWindowForEvacuate(hwnd)                                     => WtmWinUtil.IsValidWindowForEvacuate(hwnd)
    static IsValidNewWindow(hwnd)                                             => WtmWinUtil.IsValidNewWindow(hwnd)
    static IsPermanentlyIgnoredWindow(hwnd)                                   => WtmWinUtil.IsPermanentlyIgnoredWindow(hwnd)
    static GetCurrentMouseMonitor()                                           => WtmWinUtil.GetCurrentMouseMonitor()
    static GetWindowMonitor(hwnd)                                             => WtmWinUtil.GetWindowMonitor(hwnd)
    static GetCandidateWindows(targetMon)                                     => WtmWinUtil.GetCandidateWindows(targetMon)
    static IsWindowBelongToMonitor(hwnd, mL, mT, mR, mB)                      => WtmWinUtil.IsWindowBelongToMonitor(hwnd, mL, mT, mR, mB)
    static GetWindowNormalRect(hwnd, &ww, &wh, &isMaximized, &wx := 0, &wy := 0)
        => WtmWinUtil.GetWindowNormalRect(hwnd, &ww, &wh, &isMaximized, &wx, &wy)
    static IsWindowCoveringScreen(hwnd, workW, workH)                         => WtmWinUtil.IsWindowCoveringScreen(hwnd, workW, workH)
    static GetDwmFrameCompensation(hwnd)                                      => WtmWinUtil.GetDwmFrameCompensation(hwnd)
    static ApplySlotToWindow(hwnd, targetSlot)                                => WtmWinUtil.ApplySlotToWindow(hwnd, targetSlot)
    static EnsureNormal(hwnd, waitMs := 25)                                   => WtmWinUtil.EnsureNormal(hwnd, waitMs)
    static EnsureMaximized(hwnd, waitMs := 25)                                => WtmWinUtil.EnsureMaximized(hwnd, waitMs)
    static BringToTop(hwnd)                                                   => WtmWinUtil.BringToTop(hwnd)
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