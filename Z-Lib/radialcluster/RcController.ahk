#Requires AutoHotkey v2.0
; ==============================================================================
; 文件: Z-Lib\radialcluster\RcController.ahk
; 说明: 悬浮窗单例初始化、全量/图片/单图标显隐控制与零重绘保活延时调度器
; ==============================================================================

class RcController {
    ; --- 静态单例初始化：预加载全部 PNG 位图并创建 WS_EX_LAYERED 分层矩形窗口 ---
    static Init(registerItemsFn := "") {
        if (RcState.isInitialized)
            return

        RcGdipRenderer.InitGdip()
        RcState.hideTimerFn := () => RcController.HideAll()

        ; +E0x80000 (WS_EX_LAYERED) 支持 UpdateLayeredWindow 32位逐像素 Alpha 混合
        RcState.gui := Gui("+AlwaysOnTop -Caption +ToolWindow -DPIScale +E0x80000", "RadialClusterCanvas")

        if (IsObject(registerItemsFn)) {
            registerItemsFn()
        } else {
            RadialCluster.RegisterAllItems()
        }

        for id, item in RcState.items {
            if (item.iconPath != "" && FileExist(item.iconPath)) {
                origW := 0, origH := 0
                item.pBitmap := RcGdipRenderer.LoadBitmapNoLock(item.iconPath, &origW, &origH)
                item.origW := origW
                item.origH := origH
            }
            RcGdipRenderer.CalcItemScaledSize(item, 1.0)
            item.visible := false
        }

        RcState.isInitialized := true
    }

    ; --- 延长当前所有可见悬浮图标的展示时间 (画布已可见时仅维持置顶与重置定时器，免重绘) ---
    static ExtendDisplay(durationMs := -1, forceRedraw := false) {
        global g_FloatingGuisActive
        if (!g_FloatingGuisActive || !RcState.gui)
            return
        if (durationMs < 0)
            durationMs := RcState.GetFullDisplayDuration()
        if (RcState.itemTimers.Count > 0)
            RcState.ClearItemTimers()

        if (!forceRedraw && RcState.canvasW > 0 && RcState.canvasH > 0 && DllCall("User32\IsWindowVisible", "Ptr", RcState.gui.Hwnd)) {
            ; HWND_TOPMOST (-1), SWP_NOSIZE (0x0001) | SWP_NOMOVE (0x0002) | SWP_NOACTIVATE (0x0010) = 0x0013
            DllCall("User32\SetWindowPos", "Ptr", RcState.gui.Hwnd, "Ptr", -1, "Int", 0, "Int", 0, "Int", 0, "Int", 0, "UInt", 0x0013)
        } else {
            RcGdipRenderer.DisplayCanvas()
        }
        RcState.ScheduleHide(durationMs)
    }

    ; --- 极速全量显示：若已固定则按 movePinned 决定是否将固定窗口位移至鼠标附近 ---
    static ShowAll(duration := -1, movePinned := true) {
        if (duration < 0)
            duration := RcState.GetFullDisplayDuration()

        if PinnedClusterManager.IsPinnedVisible() {
            this.HideAll()
            if (movePinned) {
                PinnedClusterManager.MoveToMouse()
            }
            return
        }

        this.Init()
        global g_FloatingGuisActive, g_IsPromptGuiVisible, g_PromptShowX, g_PromptShowY, g_AnchorX, g_AnchorY
        g_FloatingGuisActive := true
        RcState.isDragging   := false
        RcState.currentMode  := "full"
        RcState.ResetBlankClickState()
        RcState.ClearItemTimers()

        RcState.CaptureInvokeMousePos()
        SysUtils.CalcSafeAnchor()

        hasPendingOriginal := RcState.IsRecordOriginalPending()

        for id, item in RcState.items {
            if ((id == "original" && !hasPendingOriginal) || item.offY >= 230) {
                item.visible := false
                continue
            }
            if (id == "prompt") {
                g_PromptShowX := g_AnchorX
                g_PromptShowY := g_AnchorY
                g_IsPromptGuiVisible := true
            }
            item.visible := true
        }

        RcGdipRenderer.DisplayCanvas()
        RcState.ScheduleHide(duration)
    }

    ; --- 图片/本地文件就绪模式（仅剪贴板被动变化时自动调用）：若已固定则按 movePinned 决定是否位移 ---
    static ShowImageMode(promptDuration := -1, geminiDuration := -1, lensDuration := -1, isPureFile := false, movePinned := true) {
        briefDur := RcState.GetBriefDisplayDuration()
        if (promptDuration < 0)
            promptDuration := briefDur
        if (geminiDuration < 0)
            geminiDuration := briefDur
        if (lensDuration < 0)
            lensDuration := briefDur

        if PinnedClusterManager.IsPinnedVisible() {
            this.HideAll()
            if (movePinned) {
                PinnedClusterManager.MoveToMouse()
            }
            return
        }

        this.Init()
        global g_FloatingGuisActive, g_IsPromptGuiVisible, g_PromptShowX, g_PromptShowY, g_AnchorX, g_AnchorY
        g_FloatingGuisActive := true
        RcState.isDragging   := false
        RcState.currentMode  := "image"
        RcState.ResetBlankClickState()
        RcState.ClearItemTimers()

        RcState.CaptureInvokeMousePos()
        SysUtils.CalcSafeAnchor()

        g_PromptShowX := g_AnchorX
        g_PromptShowY := g_AnchorY
        g_IsPromptGuiVisible := true

        for id, item in RcState.items {
            if (isPureFile) {
                isTarget := (id == "prompt" || id == "gemini" || id == "claude" || id == "openai" || id == "padlock")
            } else {
                isTarget := (id == "prompt" || id == "gemini" || id == "claude" || id == "openai" || id == "wechat" || id == "google_lens" || id == "snipaste_paste" || id == "paste_image" || id == "padlock")
            }
            item.visible := (isTarget && item.offY < 230)
        }

        RcGdipRenderer.DisplayCanvas()

        maxDur := Max(promptDuration, geminiDuration, lensDuration)
        RcState.ScheduleHide(maxDur)
    }

    ; --- 显示单个图标 (默认读取 CFG_RadialItemDisplayMs) ---
    static ShowItem(id, duration := -1) {
        if (duration < 0)
            duration := RcState.GetItemDisplayDuration()

        this.Init()
        if !RcState.items.Has(id)
            return

        global g_FloatingGuisActive, g_IsPromptGuiVisible, g_PromptShowX, g_PromptShowY, g_AnchorX, g_AnchorY
        wasActive := g_FloatingGuisActive
        g_FloatingGuisActive := true
        RcState.currentMode  := "item"
        RcState.ResetBlankClickState()

        if (!wasActive || !RcState.hasInvokePos) {
            RcState.CaptureInvokeMousePos()
        }

        SysUtils.CalcSafeAnchor()

        targetItem := RcState.items[id]
        if (id == "prompt") {
            g_PromptShowX := g_AnchorX
            g_PromptShowY := g_AnchorY
            g_IsPromptGuiVisible := true
        }
        targetItem.visible := true

        RcGdipRenderer.DisplayCanvas()

        if (RcState.itemTimers.Has(id) && RcState.itemTimers[id] != "") {
            SetTimer(RcState.itemTimers[id], 0)
        }
        if (duration > 0) {
            timerObj := () => RcController.HideItem(id)
            RcState.itemTimers[id] := timerObj
            SetTimer(timerObj, -duration)
        }
    }

    ; --- 隐藏单个图标 ---
    static HideItem(id) {
        global g_IsPromptGuiVisible
        if (id == "prompt")
            g_IsPromptGuiVisible := false

        if (RcState.itemTimers.Has(id)) {
            RcState.itemTimers.Delete(id)
        }

        if RcState.items.Has(id) {
            item := RcState.items[id]
            item.visible := false
        }

        hasAnyVisible := false
        for k, it in RcState.items {
            if (it.visible && it.offY < 230) {
                hasAnyVisible := true
                break
            }
        }
        if (!hasAnyVisible) {
            this.HideAll()
        } else {
            RcGdipRenderer.DisplayCanvas()
        }
    }

    ; --- 隐藏所有浮窗 ---
    static HideAll(*) {
        global g_FloatingGuisActive, g_IsPromptGuiVisible
        wasActive := g_FloatingGuisActive || g_IsPromptGuiVisible
        g_FloatingGuisActive := false
        g_IsPromptGuiVisible := false
        RcState.isDragging   := false
        RcState.currentMode  := "none"
        RcState.ResetBlankClickState()
        RcState.invokeMouseX := 0
        RcState.invokeMouseY := 0
        RcState.hasInvokePos := false
        RcState.canvasW      := 0
        RcState.canvasH      := 0

        if (!wasActive) {
            if (SysUtils.fallbackToastGui)
                SysUtils.HideFallbackToast()
            return
        }

        RcState.ClearItemTimers()
        if (RcState.hideTimerFn != "") {
            SetTimer(RcState.hideTimerFn, 0)
        }

        if (RcState.gui) {
            try RcState.gui.Hide()
        }
        for id, item in RcState.items {
            item.visible := false
        }
        SysUtils.HideFallbackToast()
        SetTimer(() => SysUtils.HideLoading(), -1)
    }
}