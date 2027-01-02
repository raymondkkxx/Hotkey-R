#Requires AutoHotkey v2.0
; ==============================================================================
; 文件: Z-Lib\radialcluster\RcState.ahk
; 说明: RadialCluster 样式/时长常量、共享运行时状态、定时器与原句标记时效检查
; ==============================================================================

class RcState {
    ; --- 圆角背景窗口样式与默认时长配置 (优先读取 Settings.ahk 中的 CFG_Radial* 全局配置) ---
    static BG_TRANSPARENCY_PERCENT := 95        ; 95% 透明 (Alpha = 13，边缘自然柔和偏淡)
    static BG_COLOR_RGB            := 0x808080  ; 纯灰背景 (RRGGBB)
    static BG_PADDING              := 10        ; 圆角面板相对最外侧图标保留的边缘距离 (px)
    static BG_CORNER_RADIUS        := 16        ; 四周圆角半径 (逻辑 px，随 DPI 缩放)
    static FULL_DISPLAY_DURATION   := 5500      ; 全量呼出 / 拖拽松手 / 短击空白处统一重置周期默认值 (ms)
    static BRIEF_DISPLAY_DURATION  := 4000      ; 划词 / 图片模式展示时长默认值 (ms)
    static ITEM_DISPLAY_DURATION   := 3500      ; 单个图标展示时长默认值 (ms)
    static CLOSE_SESSION_DURATION  := 3000      ; close-session.png 专属保活延时默认值 (ms)
    static BLANK_DBLCLICK_MAX_MS   := 450       ; 空白处快速双击最大时间间隔 (ms)
    static BLANK_DBLCLICK_MAX_DIST := 10        ; 空白处快速双击允许的最大位移 (逻辑 px，随 DPI 缩放)

    ; --- 运行时共享状态 ---
    static gui                := ""
    static items              := Map()
    static isInitialized      := false
    static isDragging         := false
    static currentMode        := "none"         ; "none" | "image" | "full" | "item"
    static gdipModule         := 0
    static gdipToken          := 0
    static canvasW            := 0
    static canvasH            := 0
    static originX            := 0
    static originY            := 0
    static canvasX            := 0
    static canvasY            := 0
    static hideTimerFn        := ""
    static itemTimers         := Map()
    static lastBlankClickTime := 0
    static lastBlankClickX    := 0
    static lastBlankClickY    := 0
    static invokeMouseX       := 0
    static invokeMouseY       := 0
    static hasInvokePos       := false
    static lastInvokeMouseX   := 0
    static lastInvokeMouseY   := 0
    static lastInvokeTick     := 0
    static hasLastInvokePos   := false

    static GetFullDisplayDuration() {
        global CFG_RadialFullDisplayMs
        return (IsSet(CFG_RadialFullDisplayMs) && CFG_RadialFullDisplayMs > 0) ? CFG_RadialFullDisplayMs : this.FULL_DISPLAY_DURATION
    }

    static GetBriefDisplayDuration() {
        global CFG_RadialBriefDisplayMs
        return (IsSet(CFG_RadialBriefDisplayMs) && CFG_RadialBriefDisplayMs > 0) ? CFG_RadialBriefDisplayMs : this.BRIEF_DISPLAY_DURATION
    }

    static GetItemDisplayDuration() {
        global CFG_RadialItemDisplayMs
        return (IsSet(CFG_RadialItemDisplayMs) && CFG_RadialItemDisplayMs > 0) ? CFG_RadialItemDisplayMs : this.ITEM_DISPLAY_DURATION
    }

    static GetCloseSessionDuration() {
        global CFG_CloseSessionDisplayMs
        return (IsSet(CFG_CloseSessionDisplayMs) && CFG_CloseSessionDisplayMs > 0) ? CFG_CloseSessionDisplayMs : this.CLOSE_SESSION_DURATION
    }

    static GetKeepAliveDuration(id) {
        if (id == "close_session")
            return this.GetCloseSessionDuration()
        return this.GetFullDisplayDuration()
    }

    ; --- 判断点击后是否需要保留所有图标并延长展示周期 ---
    static IsKeepAliveItem(id) {
        static keepAliveMap := Map(
            "copy", true,
            "paste", true,
            "backspace", true,
            "undo", true,
            "close_session", true
        )
        return keepAliveMap.Has(id)
    }

    static CaptureInvokeMousePos() {
        oldCoord := A_CoordModeMouse
        CoordMode("Mouse", "Screen")
        MouseGetPos(&mX, &mY)
        CoordMode("Mouse", oldCoord)
        this.invokeMouseX     := mX
        this.invokeMouseY     := mY
        this.hasInvokePos     := true
        this.lastInvokeMouseX := mX
        this.lastInvokeMouseY := mY
        this.lastInvokeTick   := A_TickCount
        this.hasLastInvokePos := true
    }

    ; --- 重置空白处双击追踪状态 ---
    static ResetBlankClickState() {
        this.lastBlankClickTime := 0
        this.lastBlankClickX    := 0
        this.lastBlankClickY    := 0
    }

    ; --- 取消所有单独图标定时器 ---
    static ClearItemTimers() {
        for id, timerObj in this.itemTimers {
            if (timerObj != "") {
                SetTimer(timerObj, 0)
            }
        }
        this.itemTimers := Map()
    }

    ; --- 统一调度自动隐藏定时器 ---
    static ScheduleHide(durationMs) {
        if (this.hideTimerFn != "") {
            SetTimer(this.hideTimerFn, 0)
        }
        if (durationMs > 0) {
            if (this.hideTimerFn == "") {
                this.hideTimerFn := () => RcController.HideAll()
            }
            SetTimer(this.hideTimerFn, -durationMs)
        }
    }

    ; --- 检测生词本原句标记时效性 ---
    static IsRecordOriginalPending() {
        global PATH_RecordFlag, PATH_RecordFlagEn

        targetFlag := ""
        if (IsSet(PATH_RecordFlagEn) && FileExist(PATH_RecordFlagEn))
            targetFlag := PATH_RecordFlagEn
        else if (IsSet(PATH_RecordFlag) && FileExist(PATH_RecordFlag))
            targetFlag := PATH_RecordFlag

        if (targetFlag == "")
            return false

        try {
            fileModTime := FileGetTime(targetFlag, "M")
            if (DateDiff(A_Now, fileModTime, "Seconds") > 600) {
                FileDelete(targetFlag)
                return false
            }
            return true
        } catch {
            return false
        }
    }
}