#Requires AutoHotkey v2.0
; ==============================================================================
; 文件: Z-Modules\Hotkeys\HkWindowAndTile.ahk
; 说明: F2/Win 分屏平铺、Win+D 当前屏最小化/恢复、Win/Alt+左键槽位切换、长按 Esc+左键关标签、方向键+左键组合
; ==============================================================================

; --- 1. 桌面全量分屏与槽位定向移动 (F2/Win 生态 & Windows Zoom) ---
#z::WindowTileManager.ToggleWindowsZoom()
~#Tab::WindowTileManager.NotifyTaskView()

F2 & 1::WindowTileManager.MaximizeAll()
F2 & 2::WindowTileManager.Tile(2)
F2 & 3::WindowTileManager.Tile(3)
F2 & 4::WindowTileManager.Tile(4)
F2 & 5::WindowTileManager.StackFive()
F2 & 6::WindowTileManager.Tile(6)

F2 & Left:: {
    MarkArrowPostMoveSuppress()
    WindowTileManager.MoveActiveWindow("Left")
}
F2 & Right:: {
    MarkArrowPostMoveSuppress()
    WindowTileManager.MoveActiveWindow("Right")
}
F2 & Up:: {
    MarkArrowPostMoveSuppress()
    WindowTileManager.MoveActiveWindow("Up")
}
F2 & Down:: {
    MarkArrowPostMoveSuppress()
    WindowTileManager.MoveActiveWindow("Down")
}

#HotIf !(A_IsSuspended || A_IsPaused || g_IsScriptPaused)
$#Left:: {
    MarkArrowPostMoveSuppress()
    WindowTileManager.MoveActiveWindow("Left")
}
$#Right:: {
    MarkArrowPostMoveSuppress()
    WindowTileManager.MoveActiveWindow("Right")
}
$#Up:: {
    MarkArrowPostMoveSuppress()
    WindowTileManager.MoveActiveWindow("Up")
}
$#Down:: {
    MarkArrowPostMoveSuppress()
    WindowTileManager.MoveActiveWindow("Down")
}
#HotIf

F2 & LButton::WindowTileManager.TogglePinHoverWindow()
F2 & RButton::WindowTileManager.EvacuateUnderPinnedWindows()

TriggerTogglePinWindow(*) {
    RadialCluster.HideAll()
    Sleep(25)
    WindowTileManager.TogglePinHoverWindow()
}

$F2::Send("{F2}")

#e::OpenDesktopFolderTop()
F2 & a::SysUtils.SmartRun(APP_QuickStart)
F2 & w::RunChromePWA(URL_WpsSuji)
F2 & p::Run('explorer.exe "' EnvGet("ProgramData") '\Microsoft\Windows\Start Menu\Programs"')
F2 & r::Run('explorer.exe "' A_ScriptDir '"')
F2 & c::TriggerCodePack()  ; 调用 Z-Modules\code-pack.ahk 启动 Z-Modules\code-pack\run.vbs

; --- 1.1 Win + D 仅最小化/恢复当前鼠标所在屏幕 & Win + H / S / C / G 打开桌面指定项目（$ 强制走键盘钩子，屏蔽系统原功能） ---
#HotIf !(A_IsSuspended || A_IsPaused || g_IsScriptPaused)
$#d::HandleWinD()
$#h::HandleWinDesktopShortcut("Hotkey-R", "h")
$#s::HandleWinDesktopShortcut("software-guide", "s")
$#c::HandleWinDesktopShortcut("career", "c")
$#g::HandleWinDesktopShortcut("graduation-project", "g")
#HotIf

HandleWinD() {
    static lastFireTick := 0
    static isRunning := false
    if (isRunning)
        return

    nowTick := A_TickCount
    if (lastFireTick > 0 && (nowTick - lastFireTick < 250)) {
        KeyWait("d", "T2.0")
        return
    }

    isRunning := true
    lastFireTick := nowTick
    try {
        RadialCluster.HideAll()
        WindowCycle.ToggleShowDesktopOnMouseMonitor()
        KeyWait("d", "T2.0")
    } finally {
        isRunning := false
    }
}

HandleWinDesktopShortcut(itemName, keyName) {
    static lastLaunchTicks := Map()
    nowTick := A_TickCount
    lastTick := lastLaunchTicks.Has(itemName) ? lastLaunchTicks[itemName] : 0

    ; 防长按连发重复弹出多个窗口，同时持续拦截按键防止触发系统原功能
    if (lastTick == 0 || (nowTick - lastTick >= 450)) {
        lastLaunchTicks[itemName] := nowTick
        SetTimer(OpenDesktopItemTop.Bind(itemName), -1)
    }

    KeyWait(keyName, "T2.0")
}

; --- 2. Win + 鼠标左键 (短击切换槽位/最小化，长按窗口列表) ---
#HotIf !(A_IsSuspended || A_IsPaused || g_IsScriptPaused) && !IsAppsKeySideButtonActive() && !IsHomeSideButtonActive()

$#LButton::HandleWinLButton()

#HotIf

HandleWinLButton() {
    global g_LastWinLButtonFireTick
    global g_DragStartX := 0, g_DragStartY := 0, g_DragStartTime := 0, g_DragStartWin := 0
    global WIN_LBUTTON_HOLD_MS, WIN_LBUTTON_MIN_CLICK_MS, WIN_COMBO_COOLDOWN_MS

    lbtnDownTick := A_TickCount
    holdMs       := IsSet(WIN_LBUTTON_HOLD_MS)      ? WIN_LBUTTON_HOLD_MS      : 260
    minClickMs   := IsSet(WIN_LBUTTON_MIN_CLICK_MS) ? WIN_LBUTTON_MIN_CLICK_MS : 20
    cooldownMs   := IsSet(WIN_COMBO_COOLDOWN_MS)    ? WIN_COMBO_COOLDOWN_MS    : 200

    if (g_LastWinLButtonFireTick > 0 && (lbtnDownTick - g_LastWinLButtonFireTick < cooldownMs)) {
        KeyWait("LButton", "T0.5")
        g_DragStartX := 0, g_DragStartY := 0, g_DragStartTime := 0, g_DragStartWin := 0
        return
    }

    isShortClick := KeyWait("LButton", "T" . (holdMs / 1000.0))
    lbtnDuration := A_TickCount - lbtnDownTick

    g_DragStartX := 0, g_DragStartY := 0, g_DragStartTime := 0, g_DragStartWin := 0

    if (!isShortClick) {
        g_LastWinLButtonFireTick := A_TickCount
        RadialCluster.HideAll()
        WindowListManager.Show()
        KeyWait("LButton", "T10.0")
        g_LastWinLButtonFireTick := A_TickCount
        return
    }

    if (lbtnDuration < minClickMs)
        return

    nowTick := A_TickCount
    if (g_LastWinLButtonFireTick > 0 && (nowTick - g_LastWinLButtonFireTick < cooldownMs))
        return

    g_LastWinLButtonFireTick := nowTick
    CycleOrMinimizeWindowUnderMouse()
}

; --- 3. Alt + 鼠标左键短击 (切换鼠标所在槽位的窗口) ---
#HotIf !(A_IsSuspended || A_IsPaused || g_IsScriptPaused) && !IsAppsKeySideButtonActive() && !IsHomeSideButtonActive()

!LButton::HandleAltLButton()

#HotIf

HandleAltLButton() {
    global g_LastAltLButtonFireTick
    global g_DragStartX := 0, g_DragStartY := 0, g_DragStartTime := 0, g_DragStartWin := 0
    global ALT_LBUTTON_SHORT_CLICK_MS, ALT_LBUTTON_MIN_CLICK_MS, ALT_COMBO_COOLDOWN_MS

    downTick   := A_TickCount
    shortMs    := IsSet(ALT_LBUTTON_SHORT_CLICK_MS) ? ALT_LBUTTON_SHORT_CLICK_MS : 260
    minClickMs := IsSet(ALT_LBUTTON_MIN_CLICK_MS)   ? ALT_LBUTTON_MIN_CLICK_MS   : 20
    cooldownMs := IsSet(ALT_COMBO_COOLDOWN_MS)      ? ALT_COMBO_COOLDOWN_MS      : 200

    if (g_LastAltLButtonFireTick > 0 && (downTick - g_LastAltLButtonFireTick < cooldownMs)) {
        KeyWait("LButton", "T0.5")
        g_DragStartX := 0, g_DragStartY := 0, g_DragStartTime := 0, g_DragStartWin := 0
        return
    }

    oldCoord := A_CoordModeMouse
    CoordMode("Mouse", "Screen")
    MouseGetPos(&x0, &y0)
    CoordMode("Mouse", oldCoord)

    dragThreshold := 6
    isPassthrough := false

    while GetKeyState("LButton", "P") {
        oldCoord := A_CoordModeMouse
        CoordMode("Mouse", "Screen")
        MouseGetPos(&cx, &cy)
        CoordMode("Mouse", oldCoord)

        dist := Sqrt(((cx - x0) ** 2) + ((cy - y0) ** 2))
        if (dist > dragThreshold || (A_TickCount - downTick >= shortMs)) {
            isPassthrough := true
            break
        }
        Sleep(10)
    }

    if (isPassthrough) {
        SendEvent("{Blind}{LButton Down}")
        KeyWait("LButton", "T10.0")
        SendEvent("{Blind}{LButton Up}")
        g_DragStartX := 0, g_DragStartY := 0, g_DragStartTime := 0, g_DragStartWin := 0
        return
    }

    lbtnDuration := A_TickCount - downTick
    g_DragStartX := 0, g_DragStartY := 0, g_DragStartTime := 0, g_DragStartWin := 0

    if (lbtnDuration < minClickMs)
        return

    nowTick := A_TickCount
    if (g_LastAltLButtonFireTick > 0 && (nowTick - g_LastAltLButtonFireTick < cooldownMs))
        return

    g_LastAltLButtonFireTick := nowTick
    CycleOrMinimizeWindowUnderMouse()
}

; --- 4. 长按 Esc + 鼠标左键单击 (模拟 Ctrl+W 关闭当前标签页，短按与修饰键透传) ---
IsEscHoldComboActive() {
    global g_EscHeld, g_EscPassthrough, g_EscComboUsed, g_EscDownTick
    global ESC_COMBO_ARM_MS, ESC_MAX_HOLD_MS

    if (!g_EscHeld || g_EscPassthrough)
        return false

    if (GetKeyState("Shift", "P") || GetKeyState("Ctrl", "P") || GetKeyState("Alt", "P") || GetKeyState("LWin", "P") || GetKeyState("RWin", "P"))
        return false

    ; 若系统切换焦点/UAC 吞掉 Esc Up，检测到物理 Esc 已松开则立即自愈清锁
    if !GetKeyState("Esc", "P") {
        g_EscHeld      := false
        g_EscDownTick  := 0
        g_EscComboUsed := false
        return false
    }

    nowTick   := A_TickCount
    maxHoldMs := IsSet(ESC_MAX_HOLD_MS) ? ESC_MAX_HOLD_MS : 8000
    if (g_EscDownTick > 0 && (nowTick - g_EscDownTick > maxHoldMs)) {
        g_EscHeld      := false
        g_EscDownTick  := 0
        g_EscComboUsed := false
        return false
    }

    armMs := IsSet(ESC_COMBO_ARM_MS) ? ESC_COMBO_ARM_MS : 140
    return (g_EscDownTick > 0 && (nowTick - g_EscDownTick >= armMs))
}

$*Esc::HandleEscKey()
$*Esc Up::HandleEscKeyUp()

HandleEscKey(*) {
    global g_IsScriptPaused, g_EscHeld, g_EscPassthrough, g_EscComboUsed
    global g_EscDownTick, g_EscHoldSeq, ESC_MAX_HOLD_MS

    if (g_IsScriptPaused || A_IsSuspended || A_IsPaused) {
        g_EscPassthrough := true
        Send("{Blind}{Esc Down}")
        return
    }

    maxHoldMs := IsSet(ESC_MAX_HOLD_MS) ? ESC_MAX_HOLD_MS : 8000
    nowTick   := A_TickCount

    if (g_EscHeld && g_EscDownTick > 0 && (nowTick - g_EscDownTick > maxHoldMs)) {
        g_EscHeld        := false
        g_EscPassthrough := false
        g_EscComboUsed   := false
        g_EscDownTick    := 0
    }

    if (g_EscHeld) {
        if (g_EscPassthrough) {
            Send("{Blind}{Esc Down}")
        }
        return
    }

    RadialCluster.HideAll()

    if (GetKeyState("Shift", "P") || GetKeyState("Ctrl", "P") || GetKeyState("Alt", "P")
     || GetKeyState("LWin", "P") || GetKeyState("RWin", "P")
     || GetKeyState("LButton", "P") || GetKeyState("RButton", "P")) {
        g_EscHeld        := true
        g_EscPassthrough := true
        g_EscComboUsed   := false
        g_EscDownTick    := nowTick
        g_EscHoldSeq++
        Send("{Blind}{Esc Down}")
        return
    }

    g_EscHeld        := true
    g_EscPassthrough := false
    g_EscComboUsed   := false
    g_EscDownTick    := nowTick
    g_EscHoldSeq++
}

HandleEscKeyUp(*) {
    global g_IsScriptPaused, g_EscHeld, g_EscPassthrough, g_EscComboUsed
    global g_EscDownTick, g_EscHoldSeq, ESC_SHORT_PRESS_MS

    wasHeld        := g_EscHeld
    wasPassthrough := g_EscPassthrough
    wasComboUsed   := g_EscComboUsed
    downTick       := g_EscDownTick

    g_EscHeld        := false
    g_EscPassthrough := false
    g_EscComboUsed   := false
    g_EscDownTick    := 0
    g_EscHoldSeq++

    if (g_IsScriptPaused || A_IsSuspended || A_IsPaused) {
        if (wasPassthrough)
            Send("{Blind}{Esc Up}")
        return
    }

    if (wasPassthrough) {
        Send("{Blind}{Esc Up}")
        return
    }

    if (wasComboUsed)
        return

    shortMs := IsSet(ESC_SHORT_PRESS_MS) ? ESC_SHORT_PRESS_MS : 350
    if (wasHeld && downTick > 0 && (A_TickCount - downTick <= shortMs)) {
        SendEvent("{Esc}")
        OnEscTapRelease()
    }
}

#HotIf !(A_IsSuspended || A_IsPaused || g_IsScriptPaused) && !IsAppsKeySideButtonActive() && !IsHomeSideButtonActive() && (GetActiveArrowHoldDir() == "") && IsEscHoldComboActive()

LButton::HandleEscLButton()

#HotIf

HandleEscLButton() {
    global g_EscHoldSeq, g_EscComboUsed, g_LastEscComboFireTick
    global g_DragStartX := 0, g_DragStartY := 0, g_DragStartTime := 0, g_DragStartWin := 0
    global ESC_LBUTTON_SHORT_CLICK_MS, ESC_LBUTTON_MIN_CLICK_MS, ESC_LBUTTON_DRAG_PX, ESC_COMBO_COOLDOWN_MS

    holdSeq    := g_EscHoldSeq
    downTick   := A_TickCount
    shortMs    := IsSet(ESC_LBUTTON_SHORT_CLICK_MS) ? ESC_LBUTTON_SHORT_CLICK_MS : 300
    minClickMs := IsSet(ESC_LBUTTON_MIN_CLICK_MS)   ? ESC_LBUTTON_MIN_CLICK_MS   : 15
    dragPx     := IsSet(ESC_LBUTTON_DRAG_PX)        ? ESC_LBUTTON_DRAG_PX        : 8
    cooldownMs := IsSet(ESC_COMBO_COOLDOWN_MS)      ? ESC_COMBO_COOLDOWN_MS      : 180

    g_EscComboUsed := true
    ResetEscTapCount()

    if (g_LastEscComboFireTick > 0 && (downTick - g_LastEscComboFireTick < cooldownMs)) {
        KeyWait("LButton", "T0.5")
        g_DragStartX := 0, g_DragStartY := 0, g_DragStartTime := 0, g_DragStartWin := 0
        return
    }

    oldCoord := A_CoordModeMouse
    CoordMode("Mouse", "Screen")
    MouseGetPos(&x0, &y0)
    CoordMode("Mouse", oldCoord)

    isAborted := false
    while GetKeyState("LButton", "P") {
        oldCoord := A_CoordModeMouse
        CoordMode("Mouse", "Screen")
        MouseGetPos(&cx, &cy)
        CoordMode("Mouse", oldCoord)

        dist := Sqrt(((cx - x0) ** 2) + ((cy - y0) ** 2))
        if (dist > dragPx || (A_TickCount - downTick > shortMs)) {
            isAborted := true
            break
        }
        Sleep(10)
    }

    lbtnDuration := A_TickCount - downTick
    g_DragStartX := 0, g_DragStartY := 0, g_DragStartTime := 0, g_DragStartWin := 0

    if (isAborted) {
        KeyWait("LButton", "T10.0")
        return
    }

    if (lbtnDuration < minClickMs)
        return

    nowTick := A_TickCount
    if (g_LastEscComboFireTick > 0 && (nowTick - g_LastEscComboFireTick < cooldownMs))
        return

    if (g_EscHoldSeq != holdSeq && g_EscHoldSeq != holdSeq + 1)
        return

    g_LastEscComboFireTick := nowTick
    CloseTabUnderMouse()
}

CloseTabUnderMouse() {
    global g_FloatingGuisActive, g_EscInCloseAction
    if (g_EscInCloseAction)
        return

    g_EscInCloseAction := true
    try {
        if (g_FloatingGuisActive)
            RadialCluster.HideAll()

        oldCoord := A_CoordModeMouse
        CoordMode("Mouse", "Screen")
        MouseGetPos(&mX, &mY, &rawHwnd)
        CoordMode("Mouse", oldCoord)

        targetHwnd := WindowCycle.ResolveTargetWindowAtPoint(mX, mY, rawHwnd)
        if (!targetHwnd || !WinExist("ahk_id " . targetHwnd))
            return

        if (WinActive("A") != targetHwnd) {
            SysUtils.BringToTop(targetHwnd)
            WinWaitActive("ahk_id " . targetHwnd, , 0.35)
            if (WinActive("A") != targetHwnd)
                return
            Sleep(20)
        }

        SendEvent("{Blind}{Shift Up}{Alt Up}{LWin Up}{RWin Up}")
        Sleep(10)
        SendEvent("{Ctrl Down}")
        Sleep(15)
        SendEvent("{vk57}")
        Sleep(15)
        SendEvent("{Ctrl Up}")
    } finally {
        g_EscInCloseAction := false
    }
}

; --- 5. 方向键 (左/右/上/下) + 鼠标左键组合调度 (纯原生透传 + 超时自愈版) ---
GetActiveArrowHoldDir() {
    global g_ArrowHoldState, ARROW_MAX_HOLD_MS
    maxHoldMs := IsSet(ARROW_MAX_HOLD_MS) ? ARROW_MAX_HOLD_MS : 2500
    for dir in ["Left", "Right", "Up", "Down"] {
        st := g_ArrowHoldState[dir]
        if (st.held) {
            if (!GetKeyState(dir, "P") || (st.downTick > 0 && (A_TickCount - st.downTick > maxHoldMs))) {
                st.held      := false
                st.downTick  := 0
                st.comboUsed := false
                continue
            }
            return dir
        }
    }
    return ""
}

#HotIf !(A_IsSuspended || A_IsPaused || g_IsScriptPaused) && (A_TickCount < g_ArrowPostMoveSuppressUntil) && !GetKeyState("F2", "P") && !GetKeyState("``", "P") && !GetKeyState("LWin", "P") && !GetKeyState("RWin", "P")
*Left::return
*Right::return
*Up::return
*Down::return
#HotIf

#HotIf !(A_IsSuspended || A_IsPaused || g_IsScriptPaused) && !IsAppsKeySideButtonActive() && !IsHomeSideButtonActive() && (GetActiveArrowHoldDir() != "")

LButton::HandleArrowLButtonCombo()

#HotIf

HandleArrowLButtonCombo() {
    global g_ArrowHoldState
    global g_DragStartX := 0, g_DragStartY := 0, g_DragStartTime := 0, g_DragStartWin := 0
    global g_FloatingGuisActive
    global ARROW_LBUTTON_SHORT_CLICK_MS, ARROW_UD_LBUTTON_CLICK_MS, ARROW_LBUTTON_MIN_CLICK_MS, ARROW_COMBO_COOLDOWN_MS

    dir := GetActiveArrowHoldDir()
    if (dir == "") {
        SendEvent("{Blind}{LButton Down}")
        KeyWait("LButton", "T10.0")
        SendEvent("{Blind}{LButton Up}")
        return
    }

    st := g_ArrowHoldState[dir]
    st.comboUsed := true

    lbtnDownTick := A_TickCount
    maxClickMs   := (dir == "Left" || dir == "Right")
        ? (IsSet(ARROW_LBUTTON_SHORT_CLICK_MS) ? ARROW_LBUTTON_SHORT_CLICK_MS : 280)
        : (IsSet(ARROW_UD_LBUTTON_CLICK_MS)    ? ARROW_UD_LBUTTON_CLICK_MS    : 450)
    minClickMs   := IsSet(ARROW_LBUTTON_MIN_CLICK_MS) ? ARROW_LBUTTON_MIN_CLICK_MS : 15
    cooldownMs   := IsSet(ARROW_COMBO_COOLDOWN_MS)    ? ARROW_COMBO_COOLDOWN_MS    : 180

    if (st.lastFireTick > 0 && (lbtnDownTick - st.lastFireTick < cooldownMs)) {
        KeyWait("LButton", "T0.5")
        g_DragStartX := 0, g_DragStartY := 0, g_DragStartTime := 0, g_DragStartWin := 0
        return
    }

    isValidClick := KeyWait("LButton", "T" . (maxClickMs / 1000.0))
    lbtnDuration := A_TickCount - lbtnDownTick

    g_DragStartX := 0, g_DragStartY := 0, g_DragStartTime := 0, g_DragStartWin := 0

    if (!isValidClick) {
        KeyWait("LButton", "T10.0")
        return
    }

    if (lbtnDuration < minClickMs)
        return

    nowTick := A_TickCount
    if (st.lastFireTick > 0 && (nowTick - st.lastFireTick < cooldownMs))
        return

    st.lastFireTick := nowTick
    if (g_FloatingGuisActive)
        RadialCluster.HideAll()

    switch dir {
        case "Left":
            WindowTileManager.MoveWindowSlotCounterClockwise()
        case "Right":
            WindowTileManager.MoveWindowSlotClockwise()
        case "Down":
            WindowCycle.MinimizeWindowUnderMouse(true)
        case "Up":
            WindowCycle.MaximizeWindowUnderMouse(true)
    }
}

~*Left::OnArrowKeyDown("Left")
~*Right::OnArrowKeyDown("Right")
~*Up::OnArrowKeyDown("Up")
~*Down::OnArrowKeyDown("Down")

OnArrowKeyDown(dir) {
    global g_IsScriptPaused, g_ArrowHoldState
    if (g_IsScriptPaused || A_IsSuspended || A_IsPaused)
        return

    st := g_ArrowHoldState[dir]
    if (GetKeyState("Shift", "P") || GetKeyState("Ctrl", "P") || GetKeyState("Alt", "P") || GetKeyState("LWin", "P") || GetKeyState("RWin", "P") || GetKeyState("F2", "P") || GetKeyState("``", "P")) {
        st.held      := false
        st.downTick  := 0
        st.comboUsed := false
        return
    }

    if (!st.held) {
        st.held      := true
        st.downTick  := A_TickCount
        st.comboUsed := GetKeyState("LButton", "P") ? true : false
    }
}

~*Left Up:: {
    global g_ArrowHoldState, g_ArrowPostMoveSuppressUntil
    st := g_ArrowHoldState["Left"]
    st.held := false, st.downTick := 0, st.comboUsed := false
    g_ArrowPostMoveSuppressUntil := 0
}

~*Right Up:: {
    global g_ArrowHoldState, g_ArrowPostMoveSuppressUntil
    st := g_ArrowHoldState["Right"]
    st.held := false, st.downTick := 0, st.comboUsed := false
    g_ArrowPostMoveSuppressUntil := 0
}

~*Up Up:: {
    global g_ArrowHoldState, g_ArrowPostMoveSuppressUntil
    st := g_ArrowHoldState["Up"]
    st.held := false, st.downTick := 0, st.comboUsed := false
    g_ArrowPostMoveSuppressUntil := 0
}

~*Down Up:: {
    global g_ArrowHoldState, g_ArrowPostMoveSuppressUntil
    st := g_ArrowHoldState["Down"]
    st.held := false, st.downTick := 0, st.comboUsed := false
    g_ArrowPostMoveSuppressUntil := 0
}