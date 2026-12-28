#Requires AutoHotkey v2.0
; ==============================================================================
; 文件: Z-Modules\ClipboardWatcher.ahk
; 说明: 剪贴板变化监听引擎与鼠标划词拖拽智能几何感知 (防重入互斥、专业软件白名单与大图跳过版)
; ==============================================================================

class ClipboardWatcher {
    static suppressAutoImageUntil := 0
    static isCopying              := false
    static copyLockTick           := 0

    ; 拖拽画布/手写/专业工具期间跳过被动划词 ^c，避免抢剪贴板或阻塞鼠标低级钩子
    static DRAG_IGNORE_PROCS := Map(
        "snippingtool.exe", true,
        "snippingtoolapp.exe", true,
        "snipaste.exe", true,
        "pixpin.exe", true,
        "inkscape.exe", true,
        "stm32cubeide.exe", true,
        "stm32cubemx.exe", true,
        "stm32cubeprogrammer.exe", true,
        "stm32cubeprg.exe", true,
        "stlink-server.exe", true,
        "uv4.exe", true,
        "jlink.exe", true,
        "jlinkguiserver.exe", true,
        "jlinkarm.exe", true,
        "lceda-pro.exe", true,
        "lceda.exe", true,
        "easyeda-pro.exe", true,
        "easyeda.exe", true,
        "kicad.exe", true,
        "pcbnew.exe", true,
        "eeschema.exe", true,
        "altium.exe", true,
        "x2.exe", true,
        "pads.exe", true,
        "allegro.exe", true,
        "orcad.exe", true,
        "proteus.exe", true,
        "xournalpp.exe", true,
        "xournalpp-wrapper.exe", true,
        "wacom_tabletuser.exe", true,
        "wacomcenter.exe", true,
        "wacom_desktopcenter.exe", true,
        "wintab.exe", true,
        "wps.exe", true,
        "et.exe", true,
        "wpp.exe", true,
        "promecefpluginhost.exe", true,
        "baidunetdisk.exe", true,
        "baidunetdiskhost.exe", true,
        "baidunetdiskunite.exe", true,
        "wetype_server.exe", true,
        "wetype_update.exe", true
    )

    static IsDragIgnoredWindow(hwnd := 0) {
        if (!hwnd)
            return false
        proc := ""
        try proc := StrLower(WinGetProcessName("ahk_id " . hwnd))
        if (proc == "")
            return false
        return this.DRAG_IGNORE_PROCS.Has(proc)
    }

    ; --- 剪贴板读写原子互斥锁（带 1000ms 自动超时自愈，防止中断重入清空剪贴板） ---
    static AcquireCopyLock() {
        if (this.isCopying && (A_TickCount - this.copyLockTick < 1000))
            return false
        this.isCopying    := true
        this.copyLockTick := A_TickCount
        return true
    }

    static ReleaseCopyLock() {
        this.isCopying    := false
        this.copyLockTick := 0
    }

    ; --- 判断当前是否处于侧键/Esc/方向键/修饰键组合状态（避免划词监听器抢占或注入 ^c） ---
    static IsComboModifierHeld() {
        return GetKeyState("AppsKey", "P")
            || GetKeyState("Home", "P")
            || GetKeyState("Esc", "P")
            || GetKeyState("Left", "P")
            || GetKeyState("Right", "P")
            || GetKeyState("Up", "P")
            || GetKeyState("Down", "P")
            || GetKeyState("Shift", "P")
            || GetKeyState("Ctrl", "P")
            || GetKeyState("Alt", "P")
            || GetKeyState("LWin", "P")
            || GetKeyState("RWin", "P")
            || GetKeyState("F2", "P")
            || GetKeyState("``", "P")
    }

    ; --- 抑制被动剪贴板图片嗅探（防止主动操作或回写旧剪贴板时误触局部模式） ---
    static SuppressAutoImage(durationMs := 1000) {
        global g_IsManualShowing
        g_IsManualShowing := true
        targetTick := A_TickCount + durationMs
        if (targetTick > this.suppressAutoImageUntil) {
            this.suppressAutoImageUntil := targetTick
        }
        SetTimer(() => ClipboardWatcher.CheckClearManualShowing(), -durationMs)
    }

    static CheckClearManualShowing() {
        global g_IsManualShowing
        if (A_TickCount >= this.suppressAutoImageUntil) {
            g_IsManualShowing := false
        }
    }

    static IsAutoImageSuppressed() {
        global g_IsManualShowing
        return g_IsManualShowing || (A_TickCount < this.suppressAutoImageUntil)
    }

    ; --- 检测剪贴板中是否包含图片或本地文件 (CF_BITMAP/CF_DIB/CF_DIBV5 或 CF_HDROP) ---
    static DetectClipboardMedia(&isPureFile := false) {
        isPureFile := false

        ; 1. 检测位图图像格式 (CF_BITMAP: 2, CF_DIB: 8, CF_DIBV5: 17)
        if (DllCall("IsClipboardFormatAvailable", "UInt", 2)
         || DllCall("IsClipboardFormatAvailable", "UInt", 8)
         || DllCall("IsClipboardFormatAvailable", "UInt", 17)) {
            return true
        }

        ; 2. 检测本地复制的文件列表 (CF_HDROP: 15)
        if (DllCall("IsClipboardFormatAvailable", "UInt", 15)) {
            clipPaths := SysUtils.SafeGetClipboard()
            if (clipPaths != "") {
                hasValidFile := false
                hasImageExt  := false
                Loop Parse, clipPaths, "`n", "`r" {
                    cleanPath := Trim(A_LoopField, ' "`t')
                    if (cleanPath != "" && FileExist(cleanPath)) {
                        hasValidFile := true
                        if RegExMatch(cleanPath, "i)\.(png|jpg|jpeg|webp|bmp|gif|jfif|ico|svg)$") {
                            hasImageExt := true
                        }
                    }
                }
                if (hasValidFile) {
                    isPureFile := !hasImageExt
                    return true
                }
            }
        }

        return false
    }

    ; --- 剪贴板格式变动总入口（仅被动变动才会触发局部图片模式） ---
    static OnClipboardChanged(DataType) {
        global g_ClipLastChangeTime, g_IsScriptPaused
        if (this.IsAutoImageSuppressed() || g_IsScriptPaused || A_IsSuspended || A_IsPaused)
            return

        g_ClipLastChangeTime := A_TickCount
        if (DataType != 0) {
            SetTimer(() => ClipboardWatcher.CheckClipboardForImage(), -150)
        }
    }

    ; --- 剪贴板被动嗅探：区分新图片/本地文件与纯文本 ---
    static CheckClipboardForImage() {
        global g_LastImageCopyTime, g_SavedImageClip, g_LastCopiedText
        global g_IsImageReady, g_IsTextReady, g_IsScriptPaused

        if (this.IsAutoImageSuppressed() || g_IsScriptPaused || A_IsSuspended || A_IsPaused)
            return

        isPureFile := false
        if (this.DetectClipboardMedia(&isPureFile)) {
            g_LastImageCopyTime := A_TickCount
            g_SavedImageClip    := SysUtils.SafeGetClipboardAll()
            g_LastCopiedText    := isPureFile ? Trim(SysUtils.SafeGetClipboard(), " `t`r`n") : ""
            g_IsImageReady      := true
            g_IsTextReady       := (g_LastCopiedText != "")

            ; 仅在剪贴板被动出现新图片/本地文件时唤醒局部模式 (读取 CFG_RadialBriefDisplayMs)
            briefDur := RadialCluster.GetBriefDisplayDuration()
            RadialCluster.ShowImageMode(briefDur, briefDur, briefDur, isPureFile, false)
        } else if (Trim(SysUtils.SafeGetClipboard(), " `t`r`n") != "") {
            g_IsImageReady      := false
            g_LastImageCopyTime := 0
            g_IsTextReady       := true
        } else if (SysUtils.SafeGetClipboard() == "") {
            g_IsImageReady      := false
            g_IsTextReady       := false
            g_LastImageCopyTime := 0
            RadialCluster.HideAll()
        }
    }

    ; --- 托盘左键点击专用：同步剪贴板媒体/文本状态并始终展示完整面板 ---
    static ShowFromTray() {
        global g_LastCopiedText, g_IsTextReady, g_IsImageReady, g_SavedImageClip, g_LastImageCopyTime
        global g_PriorClipboardAll, g_PriorClipboardText, g_LastActiveTargetWin

        this.SuppressAutoImage(1000)

        g_LastActiveTargetWin := WinExist("A")
        g_PriorClipboardText  := SysUtils.SafeGetClipboard()
        g_PriorClipboardAll   := SysUtils.SafeGetClipboardAll()

        ; 1. 同步剪贴板中的图片或本地文件状态（供完整面板中的 Gemini/Lens/贴图直接使用）
        isPureFile := false
        if (this.DetectClipboardMedia(&isPureFile)) {
            g_LastImageCopyTime := A_TickCount
            g_SavedImageClip    := SysUtils.SafeGetClipboardAll()
            g_LastCopiedText    := isPureFile ? Trim(SysUtils.SafeGetClipboard(), " `t`r`n") : ""
            g_IsImageReady      := true
            g_IsTextReady       := (g_LastCopiedText != "")
        } else {
            ; 2. 同步文本格式状态
            clipContent := SysUtils.SafeGetClipboard()
            trimmedText := Trim(clipContent, " `t`r`n")
            if (trimmedText != "") {
                g_LastCopiedText := trimmedText
                g_IsTextReady    := true
                g_IsImageReady   := false
            } else {
                g_LastCopiedText := ""
                g_IsTextReady    := false
                g_IsImageReady   := false
            }
        }

        ; 3. 主动呼出一律展示全部图标 (读取 Settings.ahk 中的 CFG_RadialFullDisplayMs)
        RadialCluster.ShowAll()
    }

    ; --- 还原旧剪贴板并同步状态标记（抑制被动局部弹窗） ---
    static RestorePriorClipboard(oldClip, maxAttempts := 6, delayMs := 35) {
        global g_IsImageReady, g_IsTextReady, g_SavedImageClip, g_LastImageCopyTime, g_LastCopiedText
        this.SuppressAutoImage(1000)
        if !IsObject(oldClip)
            return
        SysUtils.SafeSetClipboard(oldClip, maxAttempts, delayMs)
        isPureFile := false
        if (this.DetectClipboardMedia(&isPureFile)) {
            g_IsImageReady      := true
            g_IsTextReady       := isPureFile
            g_SavedImageClip    := SysUtils.SafeGetClipboardAll(maxAttempts, delayMs)
            g_LastImageCopyTime := A_TickCount
            g_LastCopiedText    := isPureFile ? Trim(SysUtils.SafeGetClipboard(maxAttempts, delayMs), " `t`r`n") : ""
        } else {
            restoredTrimmed := Trim(SysUtils.SafeGetClipboard(maxAttempts, delayMs), " `t`r`n")
            if (restoredTrimmed != "") {
                g_LastCopiedText := restoredTrimmed
                g_IsTextReady    := true
                g_IsImageReady   := false
            }
        }
    }

    ; --- 手动强制复制并呼出完整环形浮窗 (极速非阻塞：80ms 快速超时 + 空行防覆盖保护) ---
    static ManualCopyAndShow(keysToSend) {
        global g_LastCopiedText, g_IsTextReady, g_IsImageReady, g_SavedImageClip, g_LastImageCopyTime
        global g_PriorClipboardAll, g_PriorClipboardText, g_LastActiveTargetWin

        if !this.AcquireCopyLock() {
            RadialCluster.ShowAll()
            return
        }

        try {
            this.SuppressAutoImage(1000)

            g_LastActiveTargetWin := WinExist("A")
            g_PriorClipboardText  := SysUtils.SafeGetClipboard()
            g_PriorClipboardAll   := SysUtils.SafeGetClipboardAll()
            oldClip := g_PriorClipboardAll
            SysUtils.SafeSetClipboard("")

            SendEvent("{Blind}{LAlt up}{RAlt up}{Alt up}")
            Sleep(15)
            SendEvent(keysToSend)
            Sleep(15)
            SendEvent("{Blind}{LAlt up}{RAlt up}{Alt up}")

            ; 极速阈值：有选中词时 15~25ms 立即放行；未选词时最多等待 80ms 绝不盲等 300ms
            if ClipWait(0.08, 1) {
                if (DllCall("IsClipboardFormatAvailable", "UInt", 2)
                 || DllCall("IsClipboardFormatAvailable", "UInt", 8)
                 || DllCall("IsClipboardFormatAvailable", "UInt", 17)) {
                    g_LastImageCopyTime := A_TickCount
                    g_SavedImageClip    := SysUtils.SafeGetClipboardAll()
                    g_LastCopiedText    := ""
                    g_IsImageReady      := true
                    g_IsTextReady       := false
                } else if (DllCall("IsClipboardFormatAvailable", "UInt", 15)) {
                    trimmedFiles := Trim(SysUtils.SafeGetClipboard(), " `t`r`n")
                    if (trimmedFiles != "") {
                        g_LastImageCopyTime := A_TickCount
                        g_SavedImageClip    := SysUtils.SafeGetClipboardAll()
                        g_LastCopiedText    := trimmedFiles
                        g_IsTextReady       := true
                        g_IsImageReady      := true
                    } else {
                        this.RestorePriorClipboard(oldClip)
                    }
                } else {
                    trimmedText := Trim(SysUtils.SafeGetClipboard(), " `t`r`n")
                    if (trimmedText != "") {
                        g_LastCopiedText := trimmedText
                        g_IsTextReady    := true
                        g_IsImageReady   := false
                    } else {
                        ; VS Code 等编辑器无选区时按 ^c 会写入纯换行(\r\n)，立即还原原剪贴板
                        this.RestorePriorClipboard(oldClip)
                    }
                }
            } else {
                this.RestorePriorClipboard(oldClip)
            }

            ; 主动呼出始终展示完整面板
            RadialCluster.ShowAll()
            SendEvent("{Blind}{LAlt up}{RAlt up}{Alt up}")
        } finally {
            this.ReleaseCopyLock()
        }
    }
}

; ==============================================================================
;           【鼠标划选拖拽几何感知全局监听】
; ==============================================================================

~LButton:: {
    global g_DragStartX, g_DragStartY, g_DragStartTime, g_DragStartWin
    global g_IsPromptGuiVisible, g_PromptShowX, g_PromptShowY
    global g_IsScriptPaused

    if (g_IsScriptPaused || A_IsSuspended || A_IsPaused || RadialCluster.isDragging) {
        g_DragStartTime := 0
        return
    }

    ; 侧键 / Esc / 方向键 / 修饰键组合期间不记录普通划词起点，避免污染状态或误判
    if ClipboardWatcher.IsComboModifierHeld() {
        g_DragStartX := 0, g_DragStartY := 0, g_DragStartTime := 0, g_DragStartWin := 0
        return
    }

    oldCoord := A_CoordModeMouse
    CoordMode("Mouse", "Screen")
    MouseGetPos(&g_DragStartX, &g_DragStartY, &g_DragStartWin)
    CoordMode("Mouse", oldCoord)

    g_DragStartTime := A_TickCount

    if (g_IsPromptGuiVisible && Sqrt((g_DragStartX - g_PromptShowX)**2 + (g_DragStartY - g_PromptShowY)**2) > 500) {
        RadialCluster.HideItem("prompt")
    }
}

~LButton Up:: {
    global g_DragStartX, g_DragStartY, g_DragStartTime, g_DragStartWin
    global g_LastCopiedText, g_ClipLastChangeTime, g_IsTextReady
    global g_PriorClipboardAll, g_PriorClipboardText, g_LastActiveTargetWin
    global g_LastLButtonUpTime, g_LastLButtonHoldDuration
    global g_IsScriptPaused
    releaseTime := A_TickCount

    ; 立即消费并清零起点快照，防止任何早退路径残留旧坐标污染后续单击
    startX   := g_DragStartX
    startY   := g_DragStartY
    startT   := g_DragStartTime
    startWin := g_DragStartWin
    g_DragStartX := 0, g_DragStartY := 0, g_DragStartTime := 0, g_DragStartWin := 0

    ; 实时记录左键松开时间与长按时长
    g_LastLButtonUpTime       := releaseTime
    g_LastLButtonHoldDuration := (startT > 0) ? (releaseTime - startT) : 0

    if (startT == 0 || g_IsScriptPaused || A_IsSuspended || A_IsPaused || RadialCluster.isDragging)
        return

    if WinActive("ahk_class Windows.UI.Core.CoreWindow")
    || ClipboardWatcher.IsDragIgnoredWindow(startWin)
    || ClipboardWatcher.IsDragIgnoredWindow(WinExist("A")) {
        return
    }

    if (A_Cursor = "Cross") || ClipboardWatcher.IsComboModifierHeld() {
        return
    }

    curDpi := SysUtils.GetMonitorDpi(startX, startY)
    DPIScale := curDpi / 96.0

    oldCoord := A_CoordModeMouse
    CoordMode("Mouse", "Screen")
    MouseGetPos(&endX, &endY, &endWin)
    CoordMode("Mouse", oldCoord)

    if (!startWin || startWin != endWin || ClipboardWatcher.IsDragIgnoredWindow(endWin))
        return

    try {
        if (WinGetTitle("ahk_id " . endWin) == "RaymondPinnedCluster")
            return
    }

    dragTime := releaseTime - startT
    if (dragTime < MIN_DRAG_TIME_MS || dragTime > MAX_DRAG_TIME_MS)
        return

    isTerminal := WinActive("ahk_exe powershell.exe")
               || WinActive("ahk_exe pwsh.exe")
               || WinActive("ahk_exe WindowsTerminal.exe")
               || WinActive("ahk_exe wt.exe")
               || WinActive("ahk_class ConsoleWindowClass")
               || WinActive("ahk_class CASCADIA_HOSTING_WINDOW_CLASS")

    if (isTerminal && A_Cursor != "IBeam")
        return

    try {
        WinGetPos(&winX, &winY,,, endWin)
        relStartX := startX - winX
        relStartY := startY - winY
    } catch {
        relStartX := startX
        relStartY := startY
    }

    if (WinActive("ahk_exe chrome.exe") || WinActive("ahk_exe msedge.exe")) {
        if (relStartY < 120 * DPIScale)
            return
    }
    if (WinActive("ahk_exe Code.exe") && (relStartX < 80 * DPIScale || relStartY < 70 * DPIScale)) {
        return
    }

    deltaX := Abs(endX - startX)
    deltaY := Abs(endY - startY)

    if (deltaX > MIN_DRAG_X || deltaY > MIN_DRAG_Y) {
        ; 剪贴板当前含位图或文件列表时跳过被动划词，避免在鼠标钩子线程搬运大体积数据 (F1 / 长按右键仍可主动复制)
        if (DllCall("IsClipboardFormatAvailable", "UInt", 2)
         || DllCall("IsClipboardFormatAvailable", "UInt", 8)
         || DllCall("IsClipboardFormatAvailable", "UInt", 17)
         || DllCall("IsClipboardFormatAvailable", "UInt", 15)) {
            return
        }

        isBusy := false
        Loop 2 {
            Sleep(20)
            if (g_ClipLastChangeTime > releaseTime) {
                isBusy := true
                break
            }
        }
        if (isBusy || ClipboardWatcher.IsComboModifierHeld() || GetKeyState("Backspace", "P") || GetKeyState("Delete", "P") || GetKeyState("v", "P"))
            return

        if !ClipboardWatcher.AcquireCopyLock()
            return

        try {
            priorText := SysUtils.SafeGetClipboard(2, 15)

            g_LastActiveTargetWin := endWin
            g_PriorClipboardText  := priorText
            g_PriorClipboardAll   := SysUtils.SafeGetClipboardAll(2, 15)
            oldClip := g_PriorClipboardAll
            ClipboardWatcher.SuppressAutoImage(1000)
            SysUtils.SafeSetClipboard("", 2, 15)

            if (isTerminal && (WinActive("ahk_exe WindowsTerminal.exe") || WinActive("ahk_exe wt.exe") || WinActive("ahk_class CASCADIA_HOSTING_WINDOW_CLASS"))) {
                Send("^+c")
            } else {
                Send("^c")
            }

            if ClipWait(0.08, 1) {
                if DllCall("IsClipboardFormatAvailable", "UInt", 15)
                || DllCall("IsClipboardFormatAvailable", "UInt", 2)
                || DllCall("IsClipboardFormatAvailable", "UInt", 8)
                || DllCall("IsClipboardFormatAvailable", "UInt", 17) {
                    ClipboardWatcher.RestorePriorClipboard(oldClip, 2, 15)
                    return
                }

                clipContent := SysUtils.SafeGetClipboard(2, 15)
                trimmedText := Trim(clipContent, " `t`r`n")
                if (trimmedText == "") {
                    ClipboardWatcher.RestorePriorClipboard(oldClip, 2, 15)
                    return
                }

                if (deltaY < 25 && (InStr(clipContent, "`n") || InStr(clipContent, "`r"))) {
                    ClipboardWatcher.RestorePriorClipboard(oldClip, 2, 15)
                    return
                }

                if (trimmedText != priorText) {
                    g_LastCopiedText := trimmedText
                    g_IsTextReady    := true
                    ; 固定状态下划词复制仅更新剪贴板文本，不移动固定面板位置 (读取 CFG_RadialBriefDisplayMs)
                    RadialCluster.ShowAll(RadialCluster.GetBriefDisplayDuration(), false)
                } else {
                    ClipboardWatcher.RestorePriorClipboard(oldClip, 2, 15)
                }
            } else {
                ClipboardWatcher.RestorePriorClipboard(oldClip, 2, 15)
            }
        } finally {
            ClipboardWatcher.ReleaseCopyLock()
        }
    }
}

ManualCopyAndShowIcons(keysToSend) => ClipboardWatcher.ManualCopyAndShow(keysToSend)
ShowTrayRadialCluster()            => ClipboardWatcher.ShowFromTray()
