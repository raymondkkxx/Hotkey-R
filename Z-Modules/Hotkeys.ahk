#Requires AutoHotkey v2.0
; ==============================================================================
; 文件: Z-Modules\Hotkeys.ahk
; 说明: 全局功能键映射、多击与长按调度、防卡死侧键/Esc/方向键状态机与 Python/AHK 双热重载引擎
; ==============================================================================

InstallKeybdHook(true, true)  ; 强制将 AHK 键盘钩子置于最前端，优先于 PowerToys FancyZones 拦截 Win+方向键

; ==============================================================================
;            【一、 基础功能快捷键 (解决 Alt 键粘滞)】
; ==============================================================================

; ==============================================================================
;           【F1 智能长短按调度：短按复制并展示悬浮面板，长按全选再复制并展示悬浮面板】
; ==============================================================================

$F1::HandleF1Key()

HandleF1Key(*) {
    static isF1Held := false
    if (isF1Held)
        return

    isF1Held := true
    try {
        if KeyWait("F1", "T0.28") {
            ; 短按 F1：复制并展示悬浮面板
            ManualCopyAndShowIcons("^c")
        } else {
            ; 长按 F1：全选再复制，并展示悬浮面板
            SelectAllCopyAndShowIcons()
            KeyWait("F1", "T3.0")
        }
    } finally {
        isF1Held := false
    }
}

; ==============================================================================
;            【桌面全量分屏与槽位定向移动 (F2/Win/` 组合键生态 & Windows Zoom)】
; ==============================================================================

global g_ArrowPostMoveSuppressUntil := 0

MarkArrowPostMoveSuppress() {
    global g_ArrowPostMoveSuppressUntil, ARROW_POST_MOVE_SUPPRESS_MS
    suppressMs := IsSet(ARROW_POST_MOVE_SUPPRESS_MS) ? ARROW_POST_MOVE_SUPPRESS_MS : 220
    g_ArrowPostMoveSuppressUntil := A_TickCount + suppressMs
}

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

; ==============================================================================
;           【Win + 鼠标左键：与 Menu + 鼠标左键一致 (短击切换槽位/最小化，长按窗口列表)】
; ==============================================================================

global g_LastWinLButtonFireTick := 0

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

; ==============================================================================
;           【Alt + 鼠标左键短击：切换鼠标所在槽位的窗口 (与 Menu + 左键短击一致)】
; ==============================================================================

global g_LastAltLButtonFireTick := 0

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

; ==============================================================================
;           【长按 Esc + 鼠标左键单击：模拟 Ctrl+W 关闭当前标签页 (短按与修饰键透传)】
; ==============================================================================

global g_EscHeld              := false
global g_EscPassthrough       := false
global g_EscComboUsed         := false
global g_EscDownTick          := 0
global g_EscHoldSeq           := 0
global g_LastEscComboFireTick := 0
global g_EscInCloseAction     := false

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

    ; 硬超时自愈：防止丢失 Esc Up 后状态永久粘滞
    if (g_EscHeld && g_EscDownTick > 0 && (nowTick - g_EscDownTick > maxHoldMs)) {
        g_EscHeld        := false
        g_EscPassthrough := false
        g_EscComboUsed   := false
        g_EscDownTick    := 0
    }

    ; 已处于按住状态时忽略非透传硬件连发
    if (g_EscHeld) {
        if (g_EscPassthrough) {
            Send("{Blind}{Esc Down}")
        }
        return
    }

    ; 按下瞬间同步关闭悬浮图标面板 (替代原 ~Esc::)
    RadialCluster.HideAll()

    ; 存在修饰键或已按住鼠标左/右键 (如 Ctrl+Shift+Esc / 取消拖拽或菜单) 时原样透传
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

    ; 记录本次独立 Esc 按压会话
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

    ; 已触发 Esc+左键关闭标签页：吞掉弹起，不补发 Esc 也不计入 10 连击
    if (wasComboUsed)
        return

    ; 常规短按：补发原生 Esc 并计入 FastEscCloseMonitorWindows 的 10 连击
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

    ; 立即锁定组合意图并清零 Esc 10 连击残留计数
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

    ; 防止跨会话误触发 (允许点击期间先松开 Esc 产生的 +1 递增)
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

        ; 鼠标悬停于非激活窗口时，先前置并确认激活后再发送 Ctrl+W
        if (WinActive("A") != targetHwnd) {
            SysUtils.BringToTop(targetHwnd)
            WinWaitActive("ahk_id " . targetHwnd, , 0.35)
            if (WinActive("A") != targetHwnd)
                return
            Sleep(20)
        }

        ; 清理残留修饰键并使用虚拟键码 vk57 (W) 确保中英文输入法下均稳定触发 Ctrl+W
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

; ==============================================================================
;           【方向键 (左/右/上/下) + 鼠标左键组合调度 (纯原生透传 + 超时自愈版)】
;   - 彻底移除自建 while 模拟连发循环，完全交由 Windows 原生驱动处理光标移动
;   - F2/Win/` + 方向键分屏后开启 220ms 残留连发抑制窗，杜绝松键时序差导致多余方向键灌入输入框
; ==============================================================================

global g_ArrowHoldState := Map(
    "Left",  { held: false, downTick: 0, comboUsed: false, lastFireTick: 0 },
    "Right", { held: false, downTick: 0, comboUsed: false, lastFireTick: 0 },
    "Up",    { held: false, downTick: 0, comboUsed: false, lastFireTick: 0 },
    "Down",  { held: false, downTick: 0, comboUsed: false, lastFireTick: 0 }
)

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

; 分屏移动刚触发且前缀键已松开时，吸收残留硬件连发脉冲，防止光标在目标输入框内偏移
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

    ; 清零划词拖拽追踪状态，避免短击释放时误触发划词弹窗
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

    ; 仅首次按下时记录起点，忽略硬件连发事件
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

; ==============================================================================
;           【F3 智能长短按调度：短按粘贴 (^v)，长按全选再粘贴 (^a -> ^v)】
; ==============================================================================

$F3::HandleF3Key()

HandleF3Key(*) {
    global F3_LONG_PRESS_MS
    static isF3Held := false

    if (isF3Held)
        return

    isF3Held := true
    holdMs := IsSet(F3_LONG_PRESS_MS) ? F3_LONG_PRESS_MS : 280

    try {
        if KeyWait("F3", "T" . (holdMs / 1000.0)) {
            ; 短按 F3：直接粘贴
            Send("^v")
        } else {
            ; 长按 F3：释放粘滞修饰键 -> 全选 -> 粘贴
            SendEvent("{Blind}{Ctrl Up}{Shift Up}{Alt Up}{LWin Up}{RWin Up}")
            Sleep(15)
            SendEvent("^a")
            Sleep(45)
            SendEvent("^v")
            KeyWait("F3", "T3.0")
        }
    } finally {
        isF3Held := false
    }
}

; ==============================================================================
;           【F4 智能长短按调度：短按全选 (^a)，长按极速切换输入法】
; ==============================================================================

$F4::HandleF4Key()

HandleF4Key(*) {
    global F4_LONG_PRESS_MS
    static isF4Held := false

    if (isF4Held)
        return

    isF4Held := true
    holdMs := IsSet(F4_LONG_PRESS_MS) ? F4_LONG_PRESS_MS : 240

    try {
        if KeyWait("F4", "T" . (holdMs / 1000.0)) {
            ; 短按 F4：全选
            Send("^a")
        } else {
            ; 长按 F4：极速切换输入法 (与长按 ' 和 = 一致)
            SysUtils.SwitchInputMethod(true)
            KeyWait("F4", "T3.0")
        }
    } finally {
        isF4Held := false
    }
}

F5::Send("^z")

SelectAllCopyAndShowIcons() {
    global g_LastCopiedText, g_IsTextReady, g_IsImageReady, g_SavedImageClip, g_LastImageCopyTime
    global g_PriorClipboardAll, g_PriorClipboardText, g_LastActiveTargetWin

    if !ClipboardWatcher.AcquireCopyLock() {
        RadialCluster.ShowAll(4000)
        return
    }

    try {
        ClipboardWatcher.SuppressAutoImage(1000)

        g_LastActiveTargetWin := WinExist("A")
        g_PriorClipboardText  := SysUtils.SafeGetClipboard()
        g_PriorClipboardAll   := SysUtils.SafeGetClipboardAll()
        oldClip := g_PriorClipboardAll
        SysUtils.SafeSetClipboard("")

        SendEvent("{Blind}{Ctrl Up}{Shift Up}{Alt Up}{LWin Up}{RWin Up}")
        Sleep(15)
        SendEvent("^a")
        Sleep(55)
        SendEvent("^c")
        Sleep(15)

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
                    ClipboardWatcher.RestorePriorClipboard(oldClip)
                }
            } else {
                trimmedText := Trim(SysUtils.SafeGetClipboard(), " `t`r`n")
                if (trimmedText != "") {
                    g_LastCopiedText := trimmedText
                    g_IsTextReady    := true
                    g_IsImageReady   := false
                } else {
                    ClipboardWatcher.RestorePriorClipboard(oldClip)
                }
            }
        } else {
            ClipboardWatcher.RestorePriorClipboard(oldClip)
        }

        RadialCluster.ShowAll(4000)
    } finally {
        ClipboardWatcher.ReleaseCopyLock()
    }
}

; ==============================================================================
;           【F6 智能长短按调度：短按 Snipaste 贴图 (Alt+Shift+;)，长按 PixPin 截图 (Ctrl+1)】
; ==============================================================================

$F6::HandleF6Key()

HandleF6Key(*) {
    global g_FloatingGuisActive, g_IsPromptGuiVisible
    static isF6Held := false

    if (isF6Held)
        return

    isF6Held := true
    try {
        if KeyWait("F6", "T0.28") {
            ; 短按 F6：触发 Snipaste 贴图 (Alt+Shift+;)
            if (g_FloatingGuisActive || g_IsPromptGuiVisible)
                RadialCluster.HideAll()
            SendInput("!+;")
        } else {
            ; 长按 F6：触发 PixPin 截图 (Ctrl+1)
            if (g_FloatingGuisActive || g_IsPromptGuiVisible)
                RadialCluster.HideAll()
            SendInput("^1")
            KeyWait("F6", "T3.0")
        }
    } finally {
        isF6Held := false
    }
}

~!;::
~!+;::RadialCluster.HideAll() 

; ==============================================================================
;           【分号 (;) 智能长短按调度：短按输出分号，长按稳定触发 Shift+Enter 换行】
; ==============================================================================

$`;:: {
    global SEMICOLON_LONG_PRESS_MS
    if KeyWait(";", "T" . (SEMICOLON_LONG_PRESS_MS / 1000.0)) {
        Send("{Blind}{vkBA}")
    } else {
        Send("+{Enter}")
        KeyWait(";", "T3.0")
    }
}

; ==============================================================================
;           【单引号 (') / 等号 (=) / 左方括号 ([) 智能长短按共享调度】
; ==============================================================================

HandleLongPressKey(vk, holdMs, onLongPress) {
    global g_IsScriptPaused
    static heldKeys := Map()

    if (g_IsScriptPaused || A_IsSuspended || A_IsPaused) {
        Send("{Blind}{" . vk . "}")
        return
    }

    if (GetKeyState("Shift", "P") || GetKeyState("Ctrl", "P") || GetKeyState("Alt", "P") || GetKeyState("LWin", "P") || GetKeyState("RWin", "P")) {
        Send("{Blind}{" . vk . "}")
        return
    }

    if (heldKeys.Get(vk, false))
        return

    heldKeys[vk] := true
    try {
        if KeyWait(vk, "T" . (holdMs / 1000.0)) {
            Send("{Blind}{" . vk . "}")
        } else {
            onLongPress()
            KeyWait(vk, "T3.0")
        }
    } finally {
        heldKeys[vk] := false
    }
}

; ==============================================================================
;           【单引号 (') 智能长短按调度：短按输出单引号，长按极速切换输入法】
; ==============================================================================

$vkDE::HandleApostropheKey()

HandleApostropheKey(*) {
    global APOSTROPHE_LONG_PRESS_MS
    holdMs := IsSet(APOSTROPHE_LONG_PRESS_MS) ? APOSTROPHE_LONG_PRESS_MS : 240
    HandleLongPressKey("vkDE", holdMs, () => SysUtils.SwitchInputMethod(true))
}

; ==============================================================================
;           【等号 (=) 智能长短按调度：短按输出等号，长按极速切换输入法】
; ==============================================================================

$vkBB::HandleEqualKey()

HandleEqualKey(*) {
    global EQUAL_LONG_PRESS_MS
    holdMs := IsSet(EQUAL_LONG_PRESS_MS) ? EQUAL_LONG_PRESS_MS : 240
    HandleLongPressKey("vkBB", holdMs, () => SysUtils.SwitchInputMethod(true))
}

; ==============================================================================
;           【左方括号 ([) 智能长短按调度：短按输出 [，长按展示提示词面板】
; ==============================================================================

$vkDB::HandleLBracketKey()

HandleLBracketKey(*) {
    global LBRACKET_LONG_PRESS_MS
    holdMs := IsSet(LBRACKET_LONG_PRESS_MS) ? LBRACKET_LONG_PRESS_MS : 240
    HandleLongPressKey("vkDB", holdMs, () => PromptManager.Show())
}

; ==============================================================================
;           【F7 键零延迟专属映射：按下瞬间原子级发送 Alt+;】
; ==============================================================================

$F7:: {
    global g_FloatingGuisActive, g_IsPromptGuiVisible
    if (g_FloatingGuisActive || g_IsPromptGuiVisible) {
        g_FloatingGuisActive := false
        g_IsPromptGuiVisible := false
        if (RadialCluster.gui)
            try RadialCluster.gui.Hide()
        SetTimer(() => RadialCluster.HideAll(), -1)
    }
    SendInput("!;")
}

; ==============================================================================
;           【F8 键长短按智能调度：短按压缩图片(<1M)并启动单图Lens，长按0.45秒批量归档】
; ==============================================================================

$F8:: {
    if !KeyWait("F8", "T0.45") {
        RadialCluster.HideAll()
        TriggerBatchGoogleLens()
        KeyWait("F8", "T3.0")
    } else {
        RadialCluster.HideAll()
        SendEvent("{Blind}{Ctrl Up}{Shift Up}{Alt Up}")
        Sleep(20)
        TriggerGoogleLensPwa()
    }
}

; ==============================================================================
;           【常规功能热键续接 (Alt+' Google Lens PWA / F10 英译英 / F11 翻译替换)】
; ==============================================================================

!'::TriggerGoogleLensPwa()

$F10::
$!+\::TriggerEnglishDictFromClipboard()

$F11::TranslateSelected()

; ==============================================================================
;           【F12 智能调度：单击打开任务管理器 (^+{Esc})，快速4连击运行 start-with-windows.bat】
; ==============================================================================

global g_F12TapCount := 0

$F12::HandleF12Key()

HandleF12Key(*) {
    global g_F12TapCount
    KeyWait("F12", "T2.0")

    g_F12TapCount++

    if (g_F12TapCount >= 4) {
        g_F12TapCount := 0
        SetTimer(ProcessSingleF12, 0)
        RunStartWithWindowsBat()
        return
    }

    SetTimer(ProcessSingleF12, -300)
}

ProcessSingleF12() {
    global g_F12TapCount
    tapCount := g_F12TapCount
    g_F12TapCount := 0

    if (tapCount == 1) {
        Send("^+{Esc}")
    }
}

RunStartWithWindowsBat() {
    global APP_StartWithWindows
    batPath := (IsSet(APP_StartWithWindows) && APP_StartWithWindows != "")
        ? APP_StartWithWindows
        : (A_ScriptDir "\.bat\start-with-windows.bat")

    if !FileExist(batPath) {
        SysUtils.ShowTip("❌ File not found: " . batPath, -2500)
        return
    }

    ; Share the exact same 10-second exclusive lock file with f12_guard.exe
    lockFile := A_Temp "\HotkeyR_StartWithWindows.lock"
    nowTick := DllCall("Kernel32\GetTickCount64", "UInt64")
    acquired := false

    Loop 6 {
        try {
            f := FileOpen(lockFile, "rw -rwd", "UTF-8-RAW")
            try {
                content := Trim(f.Read(), " `t`r`n")
                if (content != "" && IsInteger(content)) {
                    lastTick := Integer(content)
                    if (lastTick > 0 && nowTick >= lastTick && (nowTick - lastTick) < 10000) {
                        return
                    }
                }
                f.Length := 0
                f.Pos := 0
                f.Write(String(nowTick))
                acquired := true
                break
            } finally {
                f.Close()
            }
        } catch {
            Sleep(15)
        }
    }

    if (!acquired)
        return

    SplitPath(batPath, , &workDir)
    SysUtils.ShowTip("🚀 Launching start-with-windows.bat ...", -1500)
    Run('"' batPath '" --locked', workDir)
}

; ==============================================================================
;           【F13 快捷键：启动 Xournal++】
; ==============================================================================

$F13::RunXournalPP()

RunXournalPP(*) {
    global APP_XournalPP
    exePath := (IsSet(APP_XournalPP) && APP_XournalPP != "")
        ? APP_XournalPP
        : "C:\Program Files\Xournal++\bin\xournalpp-wrapper.exe"

    if !FileExist(exePath) {
        SysUtils.ShowTip("❌ 找不到文件: " . exePath, -2000)
        return
    }

    SplitPath(exePath, , &workDir)
    try {
        Run('"' exePath '"', workDir)
    } catch as err {
        SysUtils.ShowTip("❌ 启动 Xournal++ 失败: " . err.Message, -2000)
    }
}

TriggerEnglishDictFromClipboard(*) {
    global PORT_EnglishDict, APP_TranslatorEnPy
    RadialCluster.HideAll()

    clipText := Trim(SysUtils.SafeGetClipboard(), " `t`r`n")
    if (clipText == "") {
        SysUtils.ShowTip("⚠️ 剪贴板中无有效文本", -1500)
        return
    }

    res := HttpHelper.Post("http://127.0.0.1:" . PORT_EnglishDict, clipText)
    if (res != "")
        return

    if (IsSet(APP_TranslatorEnPy) && FileExist(APP_TranslatorEnPy)) {
        SplitPath(APP_TranslatorEnPy,, &workDir)
        pywExe := SysUtils.ResolveValidPythonw(workDir)
        Run('"' pywExe '" "' APP_TranslatorEnPy '"', workDir, "Hide")
        SysUtils.ShowTip("🚀 正在唤醒英英词典后端服务...", -2000)

        Loop 15 {
            Sleep(200)
            retryRes := HttpHelper.Post("http://127.0.0.1:" . PORT_EnglishDict, clipText)
            if (retryRes != "")
                return
        }
    }

    SysUtils.ShowTip("⚠️ 呼叫英英词典失败，请确认 translator-en.py 已运行于端口 " . PORT_EnglishDict, -2500)
}

; ==============================================================================
;           【End 键智能调度：单击单窗跨屏防误触 + 快速4连击双屏所有窗口对调】
; ==============================================================================

global g_EndTapCount := 0
global g_EndIsTextMode := false

$End::HandleEndKey()

HandleEndKey() {
    global g_EndTapCount, g_EndIsTextMode

    isEditing := (A_Cursor = "IBeam" || CaretGetPos(&cx, &cy))
    if isEditing {
        Send("{End}")
        g_EndIsTextMode := true
    }

    g_EndTapCount++

    if (g_EndTapCount >= 4) {
        g_EndTapCount := 0
        g_EndIsTextMode := false
        SetTimer(ProcessSingleEnd, 0) 
        WindowTileManager.SwapMonitors()
        return
    }

    SetTimer(ProcessSingleEnd, -280)
}

ProcessSingleEnd() {
    global g_EndTapCount, g_EndIsTextMode
    tapCount := g_EndTapCount
    wasTextMode := g_EndIsTextMode

    g_EndTapCount := 0
    g_EndIsTextMode := false

    if (wasTextMode)
        return

    if (tapCount == 1) {
        ExecuteSingleEndMove()
    }
}

ExecuteSingleEndMove() {
    if (MonitorGetCount() < 2) {
        SysUtils.ShowTip("ℹ 当前仅有 1 个显示器，无需跨屏移动", -1200)
        return
    }

    actHwnd := WinActive("A")
    if (!actHwnd || !WinExist("ahk_id " . actHwnd))
        return

    class := WinGetClass("ahk_id " . actHwnd)
    if (class == "Progman" || class == "WorkerW" || class == "Shell_TrayWnd" 
     || class == "Shell_SecondaryTrayWnd" || class == "Windows.UI.Core.CoreWindow"
     || InStr(class, "Popup") || class == "XamlExplorerHostIslandWindow") {
        return
    }

    SendEvent("{Blind}{LWin Up}{RWin Up}{Shift Up}{Ctrl Up}{Alt Up}")
    Sleep(20)

    Send("#+{Right}")
    Sleep(120)
    try WinMaximize("ahk_id " . actHwnd)

    SysUtils.ShowTip("➡️ 窗口已移至另一屏幕并最大化", -1200)
}

PgUp:: {
    if (g_IsImageReady || g_IsTextReady || SysUtils.SafeGetClipboard() != "") {
        TriggerUpload()
    } else {
        SysUtils.ShowTip("剪贴板中无有效图片或文本")
    }
}

PgDn:: {
    Send("{Ctrl Up}{Shift Up}{Alt Up}")
    Sleep(20)
    SendInput("^a")
    Sleep(35)
    SendInput("^v")
}

!z:: {
    KeyWait("z", "T2.0")
    SelectAllCopyAndShowIcons()
    SendEvent("{Blind}{LAlt up}{RAlt up}{Alt up}")
}

!x:: {
    KeyWait("x", "T2.0")
    ManualCopyAndShowIcons("^c")
}

; ==============================================================================
;           【Alt + Left / 侧键 Home 短按：鼠标悬停窗口智能感知回退 (杜绝裸发 {Left})】
; ==============================================================================

$!Left::NavigateBackUnderMouse(false)

NavigateBackUnderMouse(fromSideButton := false) {
    global g_HomeCaptureFiredThisHold, g_LastLensCaptureTick
    global g_HomePromptFiredThisHold, g_LastHomePromptTick
    global HOME_COMBO_COOLDOWN_MS

    if (fromSideButton) {
        comboCooldownMs := IsSet(HOME_COMBO_COOLDOWN_MS) ? HOME_COMBO_COOLDOWN_MS : 600
        if IsScreenshotOverlayActive()
            return
        if (GetKeyState("LButton", "P") || GetKeyState("RButton", "P"))
            return
        if (g_HomeCaptureFiredThisHold || (g_LastLensCaptureTick > 0 && (A_TickCount - g_LastLensCaptureTick < comboCooldownMs)))
            return
        if (g_HomePromptFiredThisHold || (g_LastHomePromptTick > 0 && (A_TickCount - g_LastHomePromptTick < comboCooldownMs)))
            return
    }

    MouseGetPos(,, &rawHwnd)
    if !rawHwnd
        return

    hoverWin := DllCall("User32\GetAncestor", "Ptr", rawHwnd, "UInt", 2, "Ptr")
    if (!hoverWin || !WinExist("ahk_id " . hoverWin))
        hoverWin := rawHwnd

    actHwnd := WinActive("A")

    ; 严禁使用 {Blind}{Left}，避免 Alt 提前抬起时退化为向输入框发送向左方向键
    if (actHwnd && actHwnd == hoverWin) {
        SendInput("!{Left}")
        return
    }

    class := ""
    try class := WinGetClass("ahk_id " . hoverWin)
    static ignoreClasses := Map(
        "Progman", true,
        "WorkerW", true,
        "Shell_TrayWnd", true,
        "Shell_SecondaryTrayWnd", true,
        "Windows.UI.Core.CoreWindow", true,
        "XamlExplorerHostIslandWindow", true
    )
    if ignoreClasses.Has(class) {
        if (!fromSideButton)
            SendInput("!{Left}")
        return
    }

    myPID := ProcessExist()
    try {
        if (WinGetPID("ahk_id " . hoverWin) == myPID) {
            if (!fromSideButton)
                SendInput("!{Left}")
            return
        }
    } catch {
        return
    }

    DllCall("User32\PostMessage", "Ptr", hoverWin, "UInt", 0x0319, "Ptr", hoverWin, "Ptr", 0x10000)

    DllCall("User32\SetForegroundWindow", "Ptr", hoverWin)
    try WinActivate("ahk_id " . hoverWin)
}

~*Alt up:: {
    SendEvent("{Blind}{LAlt up}{RAlt up}{Alt up}")
}

#+g:: {
    if (g_IsImageReady || g_IsTextReady || SysUtils.SafeGetClipboard() != "") {
        TriggerUpload()
    }
}

^+y::TriggerYouGlish()

~WheelUp::
~WheelDown:: {
    RadialCluster.HideAll()
}

; ==============================================================================
;            【二、 多击与长按核心引擎注册 (MULTI-TAP)】
; ==============================================================================

RegisterMultiTap("q",       3, TripleQAction)       
RegisterMultiTap("z",       4, QuadZAction)         
RegisterMultiTap("r",       3, TripleRAction)       
RegisterMultiTap("y",       3, TripleYAction)       
RegisterMultiTap("e",       4, QuadEAction)         
RegisterMultiTap("Space",   4, QuadSpaceAction)     
RegisterMultiTap("n",       5, PentaNAction)        
RegisterMultiTap("m",       4, QuadMAction)         
RegisterMultiTap("g",       4, QuadGAction)         
RegisterMultiTap("d",       4, QuadDAction, 280, 200, LongPressDAction, D_LONG_PRESS_MS) 
RegisterMultiTap("c",       4, QuadCAction)         
RegisterMultiTap("s",       4, QuadSAction)         
RegisterMultiTap("v",       4, QuadVAction)         
RegisterMultiTap("i",       4, QuadIAction)         
RegisterMultiTap("p",       4, QuadPAction)

TripleQAction() {
    Send("{Backspace 3}")
    SysUtils.SmartRun(APP_QuickOpenURL)
}

QuadZAction() {
    Send("{Backspace 4}")
    RunChromePWA(URL_ZLibrary)
}

TripleRAction() { 
    Send("{Backspace 3}")
    RunChromePWA(URL_Reddit)
}

TripleYAction() { 
    Send("{Backspace 3}")
    RunChromePWA(URL_YouTube)
}

QuadEAction() { 
    Send("{Backspace 4}")
    SearchEverythingWithClipboard()
}

QuadSpaceAction() {
    Send("{Ctrl Up}{Shift Up}{Alt Up}{Backspace 3}")
    Sleep(150)
    TranslateAll()
}

PentaNAction() { 
    Send("{Backspace 5}")
    SysUtils.SmartRun(APP_Notepad)
}

QuadMAction() { 
    Send("{Backspace 4}")
    OpenNewMarkTextWindow()
}

QuadGAction() {
    Send("{Backspace 4}")
    RunChromePWA(URL_GithubTrending)
}

QuadDAction() {
    Send("{Backspace 4}")
    SysUtils.SafeSetClipboard("")
    SysUtils.ShowTip("🗑️ 剪贴板已强制清空")
}

LongPressDAction() {
    Send("{Backspace}")
    SysUtils.SafeSetClipboard("")
    SysUtils.ShowTip("🗑 剪贴板已强制清空")
}

TripleRButtonAction() {
    global g_IsScriptPaused
    if (A_IsSuspended || A_IsPaused || g_IsScriptPaused) {
        ResumeScript()
    }
    if GetKeyState("RButton", "P") {
        KeyWait("RButton", "T0.3")
    }
    Send("{Esc}") 
    Sleep(60)
    ManualCopyAndShowIcons("^c")
}

QuadCAction() {
    Send("{Backspace 4}")
    LaunchCodePacker()
}

QuadPAction() {
    Send("{Backspace 4}")
    LaunchAssetsGalleryMd()
}

QuadSAction() {
    Send("{Backspace 4}")
    SysUtils.SmartRun(APP_SecurityCenter)
}

QuadVAction() {
    Send("{Backspace 4}")
    OpenVoiceRecorder()
}

QuadIAction() {
    Send("{Backspace 4}")
    SysUtils.SmartRun(APP_FuckIDM)
}

; ==============================================================================
;           【鼠标右键长按智能感知引擎 (完全避让左键拖拽 / 兼容 PowerToys FancyZones)】
; ==============================================================================

global g_RButtonTapCount := 0
global g_PausedRButtonTapCount := 0
global g_PausedRButtonLastTime := 0

#HotIf (A_IsSuspended || A_IsPaused || g_IsScriptPaused)

#SuspendExempt
~*RButton::HandlePausedRButtonTap()
#SuspendExempt False

#HotIf

#HotIf !(A_IsSuspended || A_IsPaused || g_IsScriptPaused) && !GetKeyState("LButton", "P") && !IsAppsKeySideButtonActive() && !IsHomeSideButtonActive() && !RadialCluster.IsMouseInPanel()

$RButton::HandleRButton()

#HotIf

HandlePausedRButtonTap() {
    global g_PausedRButtonTapCount, g_PausedRButtonLastTime

    now := A_TickCount
    if (g_PausedRButtonLastTime > 0 && (now - g_PausedRButtonLastTime > 450)) {
        g_PausedRButtonTapCount := 0
    }
    g_PausedRButtonLastTime := now
    g_PausedRButtonTapCount++

    if (g_PausedRButtonTapCount >= 3) {
        g_PausedRButtonTapCount := 0
        g_PausedRButtonLastTime := 0
        SetTimer(() => TripleRButtonAction(), -20)
    }
}

HandleRButton() {
    global RBUTTON_LONG_PRESS_MS, g_RButtonTapCount, g_IsScriptPaused
    global g_LastLButtonUpTime, g_LastLButtonHoldDuration

    if (A_IsSuspended || A_IsPaused || g_IsScriptPaused) {
        SendEvent("{Blind}{RButton Down}")
        KeyWait("RButton", "T10.0")
        SendEvent("{Blind}{RButton Up}")
        HandlePausedRButtonTap()
        return
    }

    wasLButtonLongPressed := (IsSet(g_LastLButtonUpTime) && (A_TickCount - g_LastLButtonUpTime < 200)) 
                          && (IsSet(g_LastLButtonHoldDuration) && g_LastLButtonHoldDuration >= 200)

    if GetKeyState("Ctrl", "P") || GetKeyState("Alt", "P") || GetKeyState("Shift", "P") || GetKeyState("LWin", "P") || GetKeyState("RWin", "P") || IsAppsKeySideButtonActive() || IsHomeSideButtonActive()
    || wasLButtonLongPressed {
        SendEvent("{Blind}{RButton Down}")
        KeyWait("RButton", "T10.0")
        SendEvent("{Blind}{RButton Up}")
        return
    }

    if WinActive("ahk_exe Snipaste.exe") || WinActive("ahk_exe PixPin.exe")
    || WinActive("ahk_exe SnippingTool.exe") || WinActive("ahk_exe SnippingToolApp.exe") {
        SendEvent("{Blind}{RButton Down}")
        KeyWait("RButton", "T10.0")
        SendEvent("{Blind}{RButton Up}")
        return
    }

    timeout := IsSet(RBUTTON_LONG_PRESS_MS) ? RBUTTON_LONG_PRESS_MS : 300
    dragThreshold := 8
    startTime := A_TickCount

    oldCoord := A_CoordModeMouse
    CoordMode("Mouse", "Screen")
    MouseGetPos(&x0, &y0)
    CoordMode("Mouse", oldCoord)

    isLongPressTriggered := false

    while GetKeyState("RButton", "P") {
        if GetKeyState("LButton", "P") || GetKeyState("LButton") {
            SendEvent("{Blind}{RButton Down}")
            KeyWait("RButton", "T10.0")
            SendEvent("{Blind}{RButton Up}")
            return
        }

        oldCoord := A_CoordModeMouse
        CoordMode("Mouse", "Screen")
        MouseGetPos(&cx, &cy)
        CoordMode("Mouse", oldCoord)

        dist := Sqrt(((cx - x0) ** 2) + ((cy - y0) ** 2))

        if (dist > dragThreshold) {
            SendEvent("{Blind}{RButton Down}")
            KeyWait("RButton", "T10.0")
            SendEvent("{Blind}{RButton Up}")
            return
        }

        if (A_TickCount - startTime >= timeout) {
            isLongPressTriggered := true
            break
        }

        Sleep(12)
    }

    if (isLongPressTriggered) {
        g_RButtonTapCount := 0
        ManualCopyAndShowIcons("^c")
        KeyWait("RButton", "T3.0")
        return
    }

    HandleRButtonTap(true)
}

HandleRButtonTap(sendClick := true) {
    global g_RButtonTapCount
    static lastTapTime := 0

    now := A_TickCount
    if (lastTapTime > 0 && (now - lastTapTime > 380)) {
        g_RButtonTapCount := 0
    }
    lastTapTime := now
    g_RButtonTapCount++

    if (sendClick) {
        SendEvent("{Blind}{RButton}")
    }

    if (g_RButtonTapCount >= 3) {
        g_RButtonTapCount := 0
        lastTapTime := 0
        SetTimer(ResetRButtonTapCount, 0)
        TripleRButtonAction()
        return
    }

    SetTimer(ResetRButtonTapCount, -380)
}

ResetRButtonTapCount() {
    global g_RButtonTapCount := 0
}

; ==============================================================================
;            【三、 反引号 ( ` ) 复合导航映射层 (PWA已移交 JSON 动态管理)】
; ==============================================================================

` & q::SysUtils.SmartRun(APP_QuickOpenURL)   
` & 1::OpenChromeNewWindow()         
` & 8::SysUtils.SmartRun(APP_Telegram)
` & 9::SysUtils.SmartRun(APP_Restart)
` & 0::SysUtils.SmartRun(APP_Shutdown)
` & n::SysUtils.SmartRun(APP_Ethernet)
` & g::TriggerGoogleOrLensFromClipboard()
` & p::OpenPowerShellSmart()
` & c::SysUtils.SmartRun(APP_CodePackGeneratorVBS)
` & a::SysUtils.SmartRun(APP_Antigravity)
` & k::SysUtils.SmartRun(APP_KokoroVBS)
` & v::OpenExplorerInVSCode()
` & w::SysUtils.SmartRun(APP_WorkBuddy)
` & s::RunCreateShortcut()
` & r::RunXournalPP()
` & b::LaunchCreateBlank()

` & vkBC::LaunchSymbolInput(0)
` & vkBE::LaunchSymbolInput(1)

LaunchSymbolInput(page := 0) {
    global APP_SymbolInputPy
    scriptPath := IsSet(APP_SymbolInputPy) ? APP_SymbolInputPy : (A_ScriptDir "\Z-Modules\symbol-input\symbol_input.py")
    if !FileExist(scriptPath) {
        SysUtils.ShowTip("❌ 未找到符号输入脚本：`n" . scriptPath, -2000)
        return
    }
    SplitPath(scriptPath,, &workDir)
    pywExe := SysUtils.ResolveValidPythonw(workDir)
    Run('"' pywExe '" "' scriptPath '" --page ' . page, workDir, "Hide")
}

` & Left:: {
    MarkArrowPostMoveSuppress()
    WindowTileManager.MoveActiveWindow("Left")
}
` & Right:: {
    MarkArrowPostMoveSuppress()
    WindowTileManager.MoveActiveWindow("Right")
}
` & Up:: {
    MarkArrowPostMoveSuppress()
    WindowTileManager.MoveActiveWindow("Up")
}
` & Down:: {
    MarkArrowPostMoveSuppress()
    WindowTileManager.MoveActiveWindow("Down")
}

` & LButton::WindowTileManager.CycleSlotUnderMouse()
` & RButton::WindowCycle.CloseWindowUnderMouse()
` & F2::WindowCycle.Cycle()                      

; ==============================================================================
;           【鼠标侧键 (AppsKey / Menu) 智能长短按与组合键调度 (硬超时自愈 + 组合锁防误触)】
; ==============================================================================

global g_AppsKeyComboUsed             := false
global g_AppsKeyDownTick              := 0
global g_AppsKeyLastUpTick            := 0
global g_IsAppsKeyHeld                := false
global g_IsAppsKeyTrailingGraceActive := false
global g_AppsKeyTrailingGraceDeadline := 0
global g_LastAppsKeyLButtonFireTick   := 0
global g_LastAppsKeyComboFireTick     := 0
global g_AppsKeyPassthrough           := false

IsAppsKeySideButtonActive() {
    global g_AppsKeyDownTick, g_AppsKeyComboUsed, g_IsAppsKeyHeld
    global g_IsAppsKeyTrailingGraceActive, g_AppsKeyTrailingGraceDeadline
    global g_AppsKeyPassthrough, APPSKEY_MAX_HOLD_MS

    if (g_AppsKeyPassthrough)
        return false

    if (GetKeyState("Shift", "P") || GetKeyState("Ctrl", "P") || GetKeyState("Alt", "P") || GetKeyState("LWin", "P") || GetKeyState("RWin", "P"))
        return false

    maxHoldMs := IsSet(APPSKEY_MAX_HOLD_MS) ? APPSKEY_MAX_HOLD_MS : 3500
    ; 若超过单次最大按住上限，立即自愈复位锁，彻底杜绝普通单击左键被误劫持
    if (g_AppsKeyDownTick > 0 && (A_TickCount - g_AppsKeyDownTick > maxHoldMs)) {
        g_IsAppsKeyHeld                := false
        g_IsAppsKeyTrailingGraceActive := false
        g_AppsKeyDownTick              := 0
        g_AppsKeyComboUsed             := false
        if GetKeyState("AppsKey")
            SendEvent("{Blind}{AppsKey Up}")
        return false
    }

    if (g_IsAppsKeyTrailingGraceActive) {
        if (A_TickCount <= g_AppsKeyTrailingGraceDeadline)
            return true
        g_IsAppsKeyTrailingGraceActive := false
    }

    if (g_IsAppsKeyHeld && GetKeyState("AppsKey", "P"))
        return true

    if GetKeyState("AppsKey", "P")
        return true

    return false
}

#HotIf !(A_IsSuspended || A_IsPaused || g_IsScriptPaused) && IsAppsKeySideButtonActive()

LButton:: {
    global g_AppsKeyComboUsed, g_AppsKeyDownTick, g_IsAppsKeyHeld, g_IsAppsKeyTrailingGraceActive
    global g_LastAppsKeyLButtonFireTick, g_LastAppsKeyComboFireTick
    global g_DragStartX := 0, g_DragStartY := 0, g_DragStartTime := 0, g_DragStartWin := 0
    global APPSKEY_LBUTTON_HOLD_MS, APPSKEY_COMBO_COOLDOWN_MS, APPSKEY_LBUTTON_MIN_CLICK_MS, APPSKEY_MAX_HOLD_MS

    lbtnDownTick := A_TickCount
    maxHoldMs    := IsSet(APPSKEY_MAX_HOLD_MS) ? APPSKEY_MAX_HOLD_MS : 3500

    ; 二次校验侧键状态，仅在非宽容期且侧键已超时卡死时才清理并透传原生左键
    if (!g_IsAppsKeyTrailingGraceActive && !GetKeyState("AppsKey", "P") && GetKeyState("AppsKey") && (g_AppsKeyDownTick > 0) && (lbtnDownTick - g_AppsKeyDownTick >= maxHoldMs)) {
        g_IsAppsKeyHeld    := false
        g_AppsKeyDownTick  := 0
        g_AppsKeyComboUsed := false
        SendEvent("{Blind}{AppsKey Up}")
        SendEvent("{Blind}{LButton Down}")
        KeyWait("LButton", "T10.0")
        SendEvent("{Blind}{LButton Up}")
        return
    }

    ; 立即锁定组合意图并刷新触发时间戳，彻底阻断后续任何路径误判为单独短按打开桌面
    g_AppsKeyComboUsed         := true
    g_LastAppsKeyComboFireTick := lbtnDownTick

    holdMs     := IsSet(APPSKEY_LBUTTON_HOLD_MS) ? APPSKEY_LBUTTON_HOLD_MS : 260
    cooldownMs := IsSet(APPSKEY_COMBO_COOLDOWN_MS) ? APPSKEY_COMBO_COOLDOWN_MS : 450
    minClickMs := IsSet(APPSKEY_LBUTTON_MIN_CLICK_MS) ? APPSKEY_LBUTTON_MIN_CLICK_MS : 20

    if (g_LastAppsKeyLButtonFireTick > 0 && (A_TickCount - g_LastAppsKeyLButtonFireTick < cooldownMs)) {
        KeyWait("LButton", "T0.5")
        g_LastAppsKeyComboFireTick := A_TickCount
        return
    }

    isShortClick := KeyWait("LButton", "T" . (holdMs / 1000.0))
    lbtnDuration := A_TickCount - lbtnDownTick

    if (!isShortClick) {
        g_LastAppsKeyComboFireTick := A_TickCount
        RadialCluster.HideAll()
        WindowListManager.Show()
        KeyWait("LButton", "T10.0")
        g_LastAppsKeyComboFireTick := A_TickCount
    } else {
        if (lbtnDuration < minClickMs)
            return

        nowTick := A_TickCount
        if (g_LastAppsKeyLButtonFireTick > 0 && (nowTick - g_LastAppsKeyLButtonFireTick < cooldownMs))
            return

        g_LastAppsKeyLButtonFireTick := nowTick
        g_LastAppsKeyComboFireTick   := nowTick
        CycleOrMinimizeWindowUnderMouse()
    }
}

RButton:: {
    global g_AppsKeyComboUsed := true
    global g_LastAppsKeyComboFireTick := A_TickCount
    WindowCycle.CloseWindowUnderMouse()
}

#HotIf

*AppsKey Up:: {
    global g_IsAppsKeyHeld, g_AppsKeyLastUpTick, g_AppsKeyPassthrough
    ; 注意：1) 严禁加 ~ 前缀，必须拦截 AppsKey Up 防止 Windows 弹出右键上下文菜单 (Menu)
    ;       2) 严禁在此处清零 g_AppsKeyComboUsed 或 g_AppsKeyDownTick，避免破坏组合键判定
    g_IsAppsKeyHeld     := false
    g_AppsKeyLastUpTick := A_TickCount
    if (g_AppsKeyPassthrough) {
        g_AppsKeyPassthrough := false
        Send("{Blind}{AppsKey Up}")
    }
}

CycleOrMinimizeWindowUnderMouse() {
    global g_FloatingGuisActive
    if (g_FloatingGuisActive)
        RadialCluster.HideAll()

    oldCoord := A_CoordModeMouse
    CoordMode("Mouse", "Screen")
    MouseGetPos(&mX, &mY, &rawHwnd)
    CoordMode("Mouse", oldCoord)

    hoverWin := 0
    if (rawHwnd) {
        hoverWin := DllCall("User32\GetAncestor", "Ptr", rawHwnd, "UInt", 2, "Ptr")
        if (!hoverWin || !WinExist("ahk_id " . hoverWin))
            hoverWin := rawHwnd
    }

    prevCycleTick := WindowTileManager.slotCycleLastTick
    WindowTileManager.CycleSlotUnderMouse(true)

    didSwitch := (WindowTileManager.slotCycleLastTick > 0 && WindowTileManager.slotCycleLastTick != prevCycleTick)
    if (!didSwitch && hoverWin && WinExist("ahk_id " . hoverWin)) {
        if WindowTileManager.IsValidWindowForEvacuate(hoverWin) {
            try {
                if (WinGetMinMax("ahk_id " . hoverWin) != -1) {
                    WinMinimize("ahk_id " . hoverWin)
                    SysUtils.ShowTip("🔽 已最小化当前窗口", 1200)
                }
            } catch {
                SysUtils.ShowTip("❌ 最小化窗口失败", 1200)
            }
        }
    }
}

$*AppsKey::HandleAppsKey()

HandleAppsKey(*) {
    global g_AppsKeyComboUsed, g_AppsKeyDownTick, g_AppsKeyLastUpTick, g_AppsKeyPassthrough
    global g_IsAppsKeyHeld, g_IsAppsKeyTrailingGraceActive, g_AppsKeyTrailingGraceDeadline
    global g_LastAppsKeyLButtonFireTick, g_LastAppsKeyComboFireTick
    global g_DragStartTime, g_LastLButtonUpTime
    global APPSKEY_SHORT_PRESS_MS, APPSKEY_DEBOUNCE_MS, APPSKEY_RELEASE_COOLDOWN_MS, APPSKEY_COMBO_COOLDOWN_MS, APPSKEY_TRAILING_GRACE_MS, APPSKEY_MAX_HOLD_MS
    global g_IsScriptPaused
    static isAppsKeyHeld := false

    if (g_IsScriptPaused || A_IsSuspended || A_IsPaused) {
        g_AppsKeyPassthrough := true
        Send("{Blind}{AppsKey Down}")
        return
    }

    if (GetKeyState("Shift", "P") || GetKeyState("Ctrl", "P") || GetKeyState("Alt", "P") || GetKeyState("LWin", "P") || GetKeyState("RWin", "P")) {
        g_AppsKeyPassthrough := true
        Send("{Blind}{AppsKey Down}")
        return
    }

    maxHoldMs := IsSet(APPSKEY_MAX_HOLD_MS) ? APPSKEY_MAX_HOLD_MS : 3500
    ; 若上次按下因系统焦点切换丢失 Up 事件，超时后主动解除挂起锁
    if (isAppsKeyHeld) {
        if (g_AppsKeyDownTick > 0 && (A_TickCount - g_AppsKeyDownTick > maxHoldMs)) {
            isAppsKeyHeld   := false
            g_IsAppsKeyHeld := false
        } else {
            return
        }
    }

    nowTick           := A_TickCount
    releaseCooldownMs := IsSet(APPSKEY_RELEASE_COOLDOWN_MS) ? APPSKEY_RELEASE_COOLDOWN_MS : 140
    comboCooldownMs   := IsSet(APPSKEY_COMBO_COOLDOWN_MS)   ? APPSKEY_COMBO_COOLDOWN_MS   : 450
    debounceMs        := IsSet(APPSKEY_DEBOUNCE_MS)         ? APPSKEY_DEBOUNCE_MS         : 45
    shortMs           := IsSet(APPSKEY_SHORT_PRESS_MS)      ? APPSKEY_SHORT_PRESS_MS      : 250
    trailingGraceMs   := IsSet(APPSKEY_TRAILING_GRACE_MS)   ? APPSKEY_TRAILING_GRACE_MS   : 60

    ; 1. 松开回弹屏蔽冷却期：防止侧键松开瞬间微动机械回弹二次触发短按打开桌面
    if (g_AppsKeyLastUpTick > 0 && (nowTick - g_AppsKeyLastUpTick < releaseCooldownMs)) {
        return
    }

    isAppsKeyHeld                  := true
    g_IsAppsKeyHeld                := true
    g_IsAppsKeyTrailingGraceActive := false
    g_AppsKeyTrailingGraceDeadline := 0
    g_AppsKeyPassthrough           := false
    g_AppsKeyComboUsed             := false
    g_AppsKeyDownTick              := nowTick

    ; 2. 并发/抢跑左键容错：若左键/右键已先于侧键按下或刚释放，直接标记为组合意图，杜绝误蹭侧键打开桌面
    if (GetKeyState("LButton", "P") || GetKeyState("RButton", "P")
     || (IsSet(g_DragStartTime) && g_DragStartTime > 0 && (nowTick - g_DragStartTime <= 120))
     || (IsSet(g_LastLButtonUpTime) && g_LastLButtonUpTime > 0 && (nowTick - g_LastLButtonUpTime <= 100))) {
        g_AppsKeyComboUsed := true
    }

    ; 3. 刚触发侧键组合操作后的冷却期内，禁止单独触发打开桌面
    if ((g_LastAppsKeyComboFireTick > 0 && (nowTick - g_LastAppsKeyComboFireTick < comboCooldownMs))
     || (g_LastAppsKeyLButtonFireTick > 0 && (nowTick - g_LastAppsKeyLButtonFireTick < comboCooldownMs))) {
        g_AppsKeyComboUsed := true
    }

    try {
        if KeyWait("AppsKey", "T" . (shortMs / 1000.0)) {
            holdDuration := A_TickCount - nowTick

            ; 4. 硬件按下消抖：低于阈值 (45ms) 的瞬时毛刺脉冲视为误蹭抖动忽略
            if (!g_AppsKeyComboUsed && holdDuration >= debounceMs) {
                ; 5. 松开后组合键宽容窗口：兼容快速连按时侧键先于左/右键几毫秒松开的时序竞态
                if (trailingGraceMs > 0) {
                    g_IsAppsKeyTrailingGraceActive := true
                    g_AppsKeyTrailingGraceDeadline := A_TickCount + trailingGraceMs
                    while (A_TickCount < g_AppsKeyTrailingGraceDeadline) {
                        if (g_AppsKeyComboUsed || GetKeyState("LButton", "P") || GetKeyState("RButton", "P") || GetKeyState("AppsKey", "P")) {
                            g_AppsKeyComboUsed := true
                            break
                        }
                        Sleep(10)
                    }
                    g_IsAppsKeyTrailingGraceActive := false
                    g_AppsKeyTrailingGraceDeadline := 0
                }

                ; 最终双重门控校验：无组合操作且未处于组合冷却期才执行打开桌面
                if (!g_AppsKeyComboUsed
                 && (g_LastAppsKeyComboFireTick == 0 || (A_TickCount - g_LastAppsKeyComboFireTick >= comboCooldownMs))
                 && (g_LastAppsKeyLButtonFireTick == 0 || (A_TickCount - g_LastAppsKeyLButtonFireTick >= comboCooldownMs))) {
                    OpenDesktopFolderTop()
                }
            }
        } else {
            ; 带硬超时上限等待松开，彻底杜绝无限挂起
            remainingMaxMs := Max(200, maxHoldMs - shortMs)
            KeyWait("AppsKey", "T" . (remainingMaxMs / 1000.0))
        }
    } finally {
        isAppsKeyHeld                  := false
        g_IsAppsKeyHeld                := false
        g_IsAppsKeyTrailingGraceActive := false
        g_AppsKeyTrailingGraceDeadline := 0
        g_AppsKeyDownTick              := 0
        g_AppsKeyComboUsed             := false
        g_AppsKeyLastUpTick            := A_TickCount
    }
}

; ==============================================================================
;           【鼠标侧键 (Home) 智能长短按与组合键调度 (硬超时自愈 + 组合冷却防误触)】
; ==============================================================================

global g_HomeKeyComboUsed          := false
global g_HomeCaptureFiredThisHold  := false
global g_LastLensCaptureTick       := 0
global g_HomePromptFiredThisHold   := false
global g_LastHomePromptTick        := 0
global g_LastHomeDownTick          := 0
global g_LastHomeUpTick            := 0
global g_IsHomeKeyHeld             := false
global g_IsHomeTrailingGraceActive := false

IsScreenshotOverlayActive() {
    return WinActive("ahk_exe Snipaste.exe")
        || WinActive("ahk_exe PixPin.exe")
        || WinActive("ahk_exe SnippingTool.exe")
        || WinActive("ahk_exe SnippingToolApp.exe")
        || WinActive("ahk_exe ScreenClippingHost.exe")
}

IsHomeSideButtonActive() {
    global g_LastHomeDownTick, g_IsHomeKeyHeld, g_IsHomeTrailingGraceActive, HOME_MAX_HOLD_MS
    maxHoldMs := IsSet(HOME_MAX_HOLD_MS) ? HOME_MAX_HOLD_MS : 3500

    if (g_LastHomeDownTick > 0 && (A_TickCount - g_LastHomeDownTick > maxHoldMs)) {
        g_IsHomeKeyHeld             := false
        g_IsHomeTrailingGraceActive := false
        g_LastHomeDownTick          := 0
        if GetKeyState("Home")
            SendEvent("{Blind}{Home Up}")
        return false
    }

    if (g_IsHomeTrailingGraceActive)
        return true
    if (g_IsHomeKeyHeld && GetKeyState("Home", "P"))
        return true
    if GetKeyState("Home", "P")
        return true
    return false
}

#HotIf !(A_IsSuspended || A_IsPaused || g_IsScriptPaused) && IsHomeSideButtonActive() && !IsScreenshotOverlayActive()

LButton:: {
    global g_HomeKeyComboUsed, g_HomeCaptureFiredThisHold, g_LastLensCaptureTick, g_LastHomeDownTick
    global g_DragStartX := 0, g_DragStartY := 0, g_DragStartTime := 0, g_DragStartWin := 0
    global HOME_LBUTTON_HOLD_MS, HOME_LENS_TOGGLE_TIP_MS, HOME_MAX_HOLD_MS

    maxHoldMs := IsSet(HOME_MAX_HOLD_MS) ? HOME_MAX_HOLD_MS : 3500
    if (!GetKeyState("Home", "P") && GetKeyState("Home") && (g_LastHomeDownTick > 0) && (A_TickCount - g_LastHomeDownTick >= maxHoldMs)) {
        g_LastHomeDownTick := 0
        SendEvent("{Blind}{Home Up}")
        SendEvent("{Blind}{LButton Down}")
        KeyWait("LButton", "T10.0")
        SendEvent("{Blind}{LButton Up}")
        return
    }

    g_HomeKeyComboUsed := true

    if (g_HomeCaptureFiredThisHold || (A_TickCount - g_LastLensCaptureTick < 900)) {
        KeyWait("LButton", "T0.5")
        return
    }

    holdMs := IsSet(HOME_LBUTTON_HOLD_MS) ? HOME_LBUTTON_HOLD_MS : 1150
    isShortClick := KeyWait("LButton", "T" . (holdMs / 1000.0))
    if (!isShortClick) {
        if (!g_HomeCaptureFiredThisHold) {
            g_HomeCaptureFiredThisHold := true
            g_LastLensCaptureTick := A_TickCount
            tipDur := IsSet(HOME_LENS_TOGGLE_TIP_MS) ? HOME_LENS_TOGGLE_TIP_MS : 750
            SetTimer(() => (
                SysUtils.SetNextTipOverride(tipDur, true),
                ToggleGoogleLensPauseMode()
            ), -1)
        }
        KeyWait("LButton", "T10.0")
        g_LastLensCaptureTick := A_TickCount
        return
    }

    if (g_HomeCaptureFiredThisHold || (A_TickCount - g_LastLensCaptureTick < 900))
        return

    g_HomeCaptureFiredThisHold := true
    g_LastLensCaptureTick := A_TickCount

    SetTimer(() => TriggerGoogleLensCapture(), -1)
}

RButton:: {
    global g_HomeKeyComboUsed, g_HomePromptFiredThisHold, g_LastHomePromptTick, g_LastHomeDownTick
    global g_DragStartX := 0, g_DragStartY := 0, g_DragStartTime := 0, g_RButtonTapCount := 0
    global HOME_MAX_HOLD_MS

    maxHoldMs := IsSet(HOME_MAX_HOLD_MS) ? HOME_MAX_HOLD_MS : 3500
    if (!GetKeyState("Home", "P") && GetKeyState("Home") && (g_LastHomeDownTick > 0) && (A_TickCount - g_LastHomeDownTick >= maxHoldMs)) {
        g_LastHomeDownTick := 0
        SendEvent("{Blind}{Home Up}")
        SendEvent("{Blind}{RButton Down}")
        KeyWait("RButton", "T10.0")
        SendEvent("{Blind}{RButton Up}")
        return
    }

    g_HomeKeyComboUsed := true

    if (g_HomePromptFiredThisHold || (A_TickCount - g_LastHomePromptTick < 500)) {
        KeyWait("RButton", "T0.5")
        return
    }

    isShortClick := KeyWait("RButton", "T0.35")
    if (!isShortClick) {
        KeyWait("RButton", "T10.0")
        return
    }

    if (g_HomePromptFiredThisHold || (A_TickCount - g_LastHomePromptTick < 500))
        return

    g_HomePromptFiredThisHold := true
    g_LastHomePromptTick := A_TickCount

    SetTimer(() => PromptManager.Show(), -1)
}

#HotIf

~*Home Up:: {
    global g_HomeCaptureFiredThisHold := false
    global g_HomePromptFiredThisHold  := false
    global g_IsHomeKeyHeld            := false
    global g_LastHomeDownTick         := 0
    global g_LastHomeUpTick           := A_TickCount
}

$Home::HandleHomeKey()

HandleHomeKey(*) {
    global g_HomeKeyComboUsed, g_HomeCaptureFiredThisHold, g_HomePromptFiredThisHold
    global g_LastHomeDownTick, g_LastHomeUpTick, g_IsHomeKeyHeld, g_IsHomeTrailingGraceActive
    global g_LastLensCaptureTick, g_LastHomePromptTick
    global g_DragStartTime, g_LastLButtonUpTime
    global HOME_SHORT_PRESS_MS, HOME_DEBOUNCE_MS, HOME_RELEASE_COOLDOWN_MS, HOME_COMBO_COOLDOWN_MS, HOME_TRAILING_GRACE_MS, HOME_MAX_HOLD_MS
    global g_IsScriptPaused
    static isHomeKeyHeld := false

    if (g_IsScriptPaused || A_IsSuspended || A_IsPaused) {
        Send("{Blind}{Home}")
        return
    }

    if (GetKeyState("Shift", "P") || GetKeyState("Ctrl", "P") || GetKeyState("Alt", "P") || GetKeyState("LWin", "P") || GetKeyState("RWin", "P")) {
        Send("{Blind}{Home}")
        return
    }

    maxHoldMs := IsSet(HOME_MAX_HOLD_MS) ? HOME_MAX_HOLD_MS : 3500
    if (isHomeKeyHeld) {
        if (g_LastHomeDownTick > 0 && (A_TickCount - g_LastHomeDownTick > maxHoldMs)) {
            isHomeKeyHeld   := false
            g_IsHomeKeyHeld := false
        } else {
            return
        }
    }

    nowTick := A_TickCount
    releaseCooldownMs := IsSet(HOME_RELEASE_COOLDOWN_MS) ? HOME_RELEASE_COOLDOWN_MS : 140
    comboCooldownMs   := IsSet(HOME_COMBO_COOLDOWN_MS)   ? HOME_COMBO_COOLDOWN_MS   : 600
    debounceMs        := IsSet(HOME_DEBOUNCE_MS)         ? HOME_DEBOUNCE_MS         : 55
    shortMs           := IsSet(HOME_SHORT_PRESS_MS)      ? HOME_SHORT_PRESS_MS      : 250
    trailingGraceMs   := IsSet(HOME_TRAILING_GRACE_MS)   ? HOME_TRAILING_GRACE_MS   : 50

    ; 1. 松开回弹屏蔽冷却期：防止侧键松开瞬间微动机械回弹二次触发短按回退
    if (g_LastHomeUpTick > 0 && (nowTick - g_LastHomeUpTick < releaseCooldownMs)) {
        return
    }

    isHomeKeyHeld               := true
    g_IsHomeKeyHeld             := true
    g_IsHomeTrailingGraceActive := false
    g_HomeKeyComboUsed          := false
    g_HomeCaptureFiredThisHold  := false
    g_HomePromptFiredThisHold   := false
    g_LastHomeDownTick          := nowTick

    ; 2. 并发/抢跑左键容错：若左键已先于侧键几毫秒按下或刚释放，直接标记为组合意图，杜绝误触回退
    if (GetKeyState("LButton", "P") || GetKeyState("RButton", "P")
     || (IsSet(g_DragStartTime) && g_DragStartTime > 0 && (nowTick - g_DragStartTime <= 120))
     || (IsSet(g_LastLButtonUpTime) && g_LastLButtonUpTime > 0 && (nowTick - g_LastLButtonUpTime <= 100))) {
        g_HomeKeyComboUsed := true
    }

    ; 3. 刚触发截图或提示词面板后的冷却期内，禁止单独触发浏览器回退
    if ((g_LastLensCaptureTick > 0 && (nowTick - g_LastLensCaptureTick < comboCooldownMs))
     || (g_LastHomePromptTick > 0 && (nowTick - g_LastHomePromptTick < comboCooldownMs))) {
        g_HomeKeyComboUsed := true
    }

    try {
        if KeyWait("Home", "T" . (shortMs / 1000.0)) {
            holdDuration := A_TickCount - nowTick

            ; 4. 硬件按下消抖：低于阈值 (55ms) 的瞬时毛刺脉冲视为抖动忽略
            if (!g_HomeKeyComboUsed && holdDuration >= debounceMs) {
                ; 5. 松开后组合键宽容窗口：兼容快速连按时侧键先于左/右键几毫秒松开的时序竞态
                if (trailingGraceMs > 0) {
                    g_IsHomeTrailingGraceActive := true
                    graceDeadline := A_TickCount + trailingGraceMs
                    while (A_TickCount < graceDeadline) {
                        if (g_HomeKeyComboUsed || GetKeyState("LButton", "P") || GetKeyState("RButton", "P") || GetKeyState("Home", "P")) {
                            g_HomeKeyComboUsed := true
                            break
                        }
                        Sleep(10)
                    }
                    g_IsHomeTrailingGraceActive := false
                }

                if (!g_HomeKeyComboUsed) {
                    NavigateBackUnderMouse(true)
                }
            }
        } else {
            remainingMaxMs := Max(200, maxHoldMs - shortMs)
            KeyWait("Home", "T" . (remainingMaxMs / 1000.0))
        }
    } finally {
        isHomeKeyHeld               := false
        g_IsHomeKeyHeld             := false
        g_IsHomeTrailingGraceActive := false
        g_HomeCaptureFiredThisHold  := false
        g_HomePromptFiredThisHold   := false
        g_LastHomeDownTick          := 0
        g_LastHomeUpTick            := A_TickCount
    }
}

global g_BacktickTapCount := 0

`::HandleBacktickTap()
+`::SendText("~")

HandleBacktickTap() {
    global g_BacktickTapCount
    g_BacktickTapCount++

    if (g_BacktickTapCount >= 8) {
        g_BacktickTapCount := 0
        SetTimer(ResetBacktickTapCount, 0)
        Send("{Backspace 7}")
        LaunchPWAManager()
        return
    }

    SendText("``")
    SetTimer(ResetBacktickTapCount, -350)
}

ResetBacktickTapCount() {
    global g_BacktickTapCount := 0
}

; ==============================================================================
;            【四、 反斜杠 ( \ ) 开发者指令映射层】
; ==============================================================================

\ & a::SysUtils.SmartRun(APP_RerunAnki)
\ & b::SysUtils.SmartRun(APP_BatLauncherBuilderVBS)
\ & v::SysUtils.SmartRun(APP_VbsLauncherBuilderVBS)
\ & p::SysUtils.SmartRun(APP_KillPython)
\ & t::CopyScriptToClipboard()
\ & c::LaunchDeveloperTemplateSelector()
\ & m::SysUtils.SmartRun(APP_Obsidian)
\ & g:: {
    if (g_IsImageReady || g_IsTextReady || SysUtils.SafeGetClipboard() != "") {
        TriggerUpload()
    } else {
        SysUtils.ShowTip("剪贴板中无有效图片或文本")
    }
}
\ & f::OpenFirefoxNewWindow()
\ & e::OpenEdgeNewWindow()
\ & s::SysUtils.SmartRun(APP_StartupQuickAdd)
\ & RButton::WindowTileManager.CycleAllSlotsClockwise()

TriggerPauseScript(*) {
    PauseScript()
}

PauseScript() {
    global g_IsScriptPaused, g_PausedRButtonTapCount, g_PausedRButtonLastTime, g_RButtonTapCount
    RadialCluster.HideAll()
    g_IsScriptPaused := true
    g_PausedRButtonTapCount := 0
    g_PausedRButtonLastTime := 0
    g_RButtonTapCount := 0
    Suspend(true)
    A_IconTip := "Hotkey-R (已暂停 - 右键快速三击恢复)"
    SysUtils.ShowTip("⏸️ 脚本已暂停", -1500)
}

ResumeScript() {
    global g_IsScriptPaused, g_PausedRButtonTapCount, g_PausedRButtonLastTime, g_RButtonTapCount
    g_IsScriptPaused := false
    g_PausedRButtonTapCount := 0
    g_PausedRButtonLastTime := 0
    g_RButtonTapCount := 0
    if (A_IsPaused) {
        Pause(false)
    }
    Suspend(false)
    A_IconTip := "Hotkey-R - 点击打开工具集群"
    SysUtils.ShowTip("▶️ 脚本已启用", -1500)
}

#SuspendExempt

\ & 0::ToggleScriptStatus()

ToggleScriptStatus() {
    global g_IsScriptPaused
    if (A_IsSuspended || A_IsPaused || g_IsScriptPaused) {
        ResumeScript()
    } else {
        PauseScript()
    }
}

\ & Delete:: {
    DetectHiddenWindows true 
    ahkList := WinGetList("ahk_class AutoHotkey")
    
    for hwnd in ahkList {
        if (hwnd != A_ScriptHwnd) {
            try WinClose("ahk_id " hwnd)
        }
    }
    ExitApp() 
}

#SuspendExempt False

global g_BackslashTapCount := 0

\::HandleBackslashTap()
+\::SendText("|")

HandleBackslashTap() {
    global g_BackslashTapCount
    g_BackslashTapCount++

    if (g_BackslashTapCount >= 8) {
        g_BackslashTapCount := 0
        SetTimer(ResetBackslashTapCount, 0)
        Send("{Backspace 7}")
        LaunchPWAManager()
        return
    }

    SendText("\")
    SetTimer(ResetBackslashTapCount, -350)
}

ResetBackslashTapCount() {
    global g_BackslashTapCount := 0
}

; ==============================================================================
;            【五、 代码编辑器保存语法自检与热重载 (CTRL+S)】
; ==============================================================================

#HotIf IsScriptEditorActive()
~^s:: {
    HandleEditorSave()
}
#HotIf

IsScriptEditorActive() {
    if !WinActive("A")
        return false
    try {
        title := WinGetTitle("A")
        process := WinGetProcessName("A")
    } catch {
        return false
    }
    
    if (title == "")
        return false

    static editorPattern := "i)^(notepad|notepad\+\+|code|cursor|windsurf|sublime_text|scite|codium|zed|fleet|atom|hbuilderx|devenv|pycharm.*|idea.*|webstorm.*|clion.*|rider.*)\.exe$"
    if !RegExMatch(process, editorPattern)
        return false

    scriptBaseName := RegExReplace(A_ScriptName, "\.[^.]+$", "")
    isAhk := InStr(title, ".ahk") || InStr(title, A_ScriptName) || InStr(title, scriptBaseName)
    isPy  := InStr(title, ".py")

    return isAhk || isPy
}

HandleEditorSave() {
    Sleep(250)
    if !WinActive("A")
        return

    try {
        title := WinGetTitle("A")
    } catch {
        return
    }

    scriptBaseName := RegExReplace(A_ScriptName, "\.[^.]+$", "")
    isAhk := InStr(title, ".ahk") || InStr(title, A_ScriptName) || InStr(title, scriptBaseName)
    isPy  := InStr(title, ".py")

    if (isAhk) {
        AutoReloadScript()
    } else if (isPy) {
        AutoReloadPythonScript(title)
    }
}

AutoReloadScript() {
    exe := SysUtils.GetAhkExe()
    validateCmd := '"' exe '" /validate /ErrorStdOut "' A_ScriptFullPath '"'

    exitCode := 0
    errDetail := ""
    try {
        shell := ComObject("WScript.Shell")
        exec := shell.Exec(validateCmd)
        while (exec.Status == 0) {
            Sleep(15)
        }
        exitCode := exec.ExitCode
        errDetail := Trim(exec.StdErr.ReadAll(), " `t`r`n")
    } catch {
        try {
            exitCode := RunWait(validateCmd, , "Hide")
        } catch {
            exitCode := -1
        }
    }

    if (exitCode != 0) {
        msg := "⚠️ AHK 脚本语法检测未通过，取消自动重载以防止崩溃！"
        if (errDetail != "")
            msg .= "`n" . errDetail
        else
            msg .= "`n请检查刚刚修改的代码语法后再次保存。"
        SysUtils.ShowReloadFailedGui(msg)
        return
    }

    try {
        FileOpen(PATH_ReloadFlag, "w").Write("1")
    }

    Reload()
}

AutoReloadPythonScript(activeTitle) {
    targetPyName := ""
    if RegExMatch(activeTitle, "i)([a-zA-Z0-9_\-\.]+\.py)", &mName) {
        targetPyName := mName[1]
    }

    targetPyPath := ResolvePythonScriptPath(targetPyName, activeTitle)
    if (targetPyPath == "" || !FileExist(targetPyPath)) {
        if InStr(activeTitle, "lens_server") {
            targetPyPath := APP_GoogleLensServerPy
            targetPyName := "lens_server.py"
        } else if InStr(activeTitle, "notification_server") {
            targetPyPath := APP_NotificationServerPy
            targetPyName := "notification_server.py"
        } else if InStr(activeTitle, "window_list_server") {
            targetPyPath := APP_WindowListServerPy
            targetPyName := "window_list_server.py"
        } else if InStr(activeTitle, "pinned_cluster_server") {
            targetPyPath := APP_PinnedClusterServerPy
            targetPyName := "pinned_cluster_server.py"
        } else if InStr(activeTitle, "prompt_server") {
            targetPyPath := APP_PromptServerPy
            targetPyName := "prompt_server.py"
        } else if InStr(activeTitle, "bat_launcher_builder") {
            targetPyPath := APP_BatLauncherBuilderPy
            targetPyName := "bat_launcher_builder.py"
        } else if InStr(activeTitle, "vbs_launcher_builder") {
            targetPyPath := APP_VbsLauncherBuilderPy
            targetPyName := "vbs_launcher_builder.py"
        } else if InStr(activeTitle, "code-pack-script-generator") {
            targetPyPath := APP_CodePackGeneratorPy
            targetPyName := "code-pack-script-generator.py"
        } else if InStr(activeTitle, "codes_pack") {
            targetPyPath := APP_CodePacker
            targetPyName := "codes_pack.py"
        }
    }

    if (targetPyPath != "" && FileExist(targetPyPath)) {
        SplitPath(targetPyPath, &pyFileName, &pyDir)
        pyExe := ResolvePythonInterpreter(pyDir)

        checkCmd := '"' pyExe '" -m py_compile "' targetPyPath '"'
        exitCode := 0
        try {
            exitCode := RunWait(checkCmd, pyDir, "Hide")
        } catch {
            exitCode := -1
        }

        if (exitCode != 0) {
            SysUtils.ShowReloadFailedGui("⚠️ Python 语法检测未通过，取消热重载！`n文件：" . pyFileName . "`n请检查刚刚修改的 Python 代码语法后重新保存。")
            return
        }

        if (pyFileName = "notification_server.py") {
            RestartPythonProcessByScript(pyFileName, targetPyPath, pyDir)
            Sleep(250)
            SysUtils.ShowTip("🔔 " . pyFileName . " 语法检测通过！`n独立通知中心已自动热重载完成。", -2200)
        } else if (pyFileName = "window_list_server.py") {
            RestartPythonProcessByScript(pyFileName, targetPyPath, pyDir)
            Sleep(250)
            SysUtils.ShowTip("🪟 " . pyFileName . " 语法检测通过！`n桌面窗口列表服务已自动热重载完成。", -2200)
        } else if (pyFileName = "pinned_cluster_server.py") {
            RestartPythonProcessByScript(pyFileName, targetPyPath, pyDir)
            Sleep(250)
            SysUtils.ShowTip("📌 " . pyFileName . " 语法检测通过！`n固定悬浮图标服务已自动热重载完成。", -2200)
        } else if (pyFileName = "prompt_server.py") {
            RestartPythonProcessByScript(pyFileName, targetPyPath, pyDir)
            Sleep(250)
            SysUtils.ShowTip("📝 " . pyFileName . " 语法检测通过！`n提示词管理服务已自动热重载完成。", -2200)
        } else if (pyFileName = "lens_server.py") {
            RestartLensServerProcess()
            SysUtils.ShowTip("🐍 " . pyFileName . " 语法检测通过！`nGoogle Lens 后台服务已自动热重载完成。", -2500)
        } else if (pyFileName = "translator-en.py") {
            RestartPythonProcessByScript(pyFileName, targetPyPath, pyDir)
            Sleep(250)
            SysUtils.ShowTip("🐍 " . pyFileName . " 语法检测通过！`n英英词典服务后台已自动热重载完成。", -2500)
        } else if (pyFileName = "translator-cn.py") {
            RestartPythonProcessByScript(pyFileName, targetPyPath, pyDir)
            Sleep(250)
            SysUtils.ShowTip("🐍 " . pyFileName . " 语法检测通过！`n中英翻译服务后台已自动热重载完成。", -2500)
        } else if (pyFileName = "replace.py") {
            RestartPythonProcessByScript(pyFileName, targetPyPath, pyDir)
            Sleep(250)
            SysUtils.ShowTip("🐍 " . pyFileName . " 语法检测通过！`n划词替换翻译服务已自动热重载完成。", -2500)
        } else {
            reloaded := RestartPythonProcessByScript(pyFileName, targetPyPath, pyDir, false)
            if reloaded {
                SysUtils.ShowTip("🐍 " . pyFileName . " 语法检测通过并已自动热重启！", -2200)
            } else {
                SysUtils.ShowTip("✅ " . pyFileName . " 语法检测通过，代码保存成功！", -1800)
            }
        }
    } else {
        SysUtils.ShowTip("✅ Python 代码已保存", -1500)
    }
}

ResolvePythonScriptPath(pyName, fullTitle) {
    if RegExMatch(fullTitle, 'i)([a-zA-Z]:\\[^:*?"<>|\r\n]+\.py)', &mPath) {
        if FileExist(mPath[1])
            return mPath[1]
    }

    if (pyName == "")
        return ""

    global APP_GoogleLensServerPy, APP_NotificationServerPy, APP_WindowListServerPy, APP_PinnedClusterServerPy, APP_PromptServerPy, APP_PWAManagerPy, APP_LauncherManagerPy, APP_BatLauncherBuilderPy, APP_VbsLauncherBuilderPy
    global APP_TranslatorEnPy, APP_TranslatorCnPy, APP_TranslateReplacePy, APP_CodePacker, APP_CodePackGeneratorPy, APP_CreateBlank, APP_CreateShortcut, APP_CopyTemplate, APP_AssetsGalleryMd, APP_SymbolInputPy

    knownPaths := [
        IsSet(APP_NotificationServerPy) ? APP_NotificationServerPy : "",
        A_ScriptDir "\Z-Modules\notification_server.py",
        IsSet(APP_WindowListServerPy) ? APP_WindowListServerPy : "",
        A_ScriptDir "\Z-Modules\window_list_server.py",
        IsSet(APP_PinnedClusterServerPy) ? APP_PinnedClusterServerPy : "",
        A_ScriptDir "\Z-Modules\pinned_cluster_server.py",
        IsSet(APP_PromptServerPy) ? APP_PromptServerPy : "",
        A_ScriptDir "\Z-Python\AI\prompt-manager\prompt_server.py",
        IsSet(APP_BatLauncherBuilderPy) ? APP_BatLauncherBuilderPy : "",
        A_ScriptDir "\Z-Python\launcher\bat_launcher_builder\bat_launcher_builder.py",
        IsSet(APP_VbsLauncherBuilderPy) ? APP_VbsLauncherBuilderPy : "",
        A_ScriptDir "\Z-Python\launcher\vbs_launcher_builder\vbs_launcher_builder.py",
        IsSet(APP_GoogleLensServerPy) ? APP_GoogleLensServerPy : "",
        A_ScriptDir "\English-Learning\image\Google-lens\lens_server.py",
        IsSet(APP_TranslatorEnPy) ? APP_TranslatorEnPy : "",
        IsSet(APP_TranslatorCnPy) ? APP_TranslatorCnPy : "",
        IsSet(APP_TranslateReplacePy) ? APP_TranslateReplacePy : "",
        IsSet(APP_PWAManagerPy) ? APP_PWAManagerPy : "",
        IsSet(APP_LauncherManagerPy) ? APP_LauncherManagerPy : "",
        IsSet(APP_SymbolInputPy) ? APP_SymbolInputPy : "",
        A_ScriptDir "\Z-Modules\symbol-input\symbol_input.py",
        A_ScriptDir "\Z-Modules\icon_layout\icon_layout.py",
        IsSet(APP_AssetsGalleryMd) ? APP_AssetsGalleryMd : "",
        IsSet(APP_CodePacker) ? APP_CodePacker : "",
        A_ScriptDir "\Z-Python\codes\codes_pack\codes_pack.py",
        IsSet(APP_CodePackGeneratorPy) ? APP_CodePackGeneratorPy : "",
        A_ScriptDir "\Z-Python\codes\code-pack-script-generator\code-pack-script-generator.py",
        IsSet(APP_CreateBlank) ? APP_CreateBlank : "",
        A_ScriptDir "\Z-Python\project-create\create_new_blank\create_blank.py",
        IsSet(APP_CreateShortcut) ? APP_CreateShortcut : "",
        A_ScriptDir "\Z-Python\project-create\create_shortcuts\make_shortcuts.py",
        IsSet(APP_CopyTemplate) ? APP_CopyTemplate : "",
        A_ScriptDir "\Z-Python\project-create\copy-developer-template\copy_template.py"
    ]

    for p in knownPaths {
        if (p != "" && InStr(p, pyName) && FileExist(p))
            return p
    }

    Loop Files, A_ScriptDir "\" pyName, "R" {
        return A_LoopFileFullPath
    }

    return ""
}

ResolvePythonInterpreter(workDir) {
    candidates := [
        workDir "\venv\Scripts\python.exe",
        A_ScriptDir "\venv\Scripts\python.exe",
        A_ScriptDir "\.venv\Scripts\python.exe"
    ]
    for p in candidates {
        if FileExist(p)
            return p
    }

    Loop Files, EnvGet("LOCALAPPDATA") "\Programs\Python\Python*\python.exe", "D" {
        if FileExist(A_LoopFileFullPath)
            return A_LoopFileFullPath
    }
    Loop Files, A_ProgramFiles "\Python*\python.exe", "D" {
        if FileExist(A_LoopFileFullPath)
            return A_LoopFileFullPath
    }
    return "python.exe"
}

RestartPythonProcessByScript(scriptName, scriptPath, workDir, restartIfNotFound := true) {
    psKill := "Get-CimInstance Win32_Process | Where-Object { $_.CommandLine -like '*" . scriptName . "*' } | ForEach-Object { Stop-Process -Id $_.ProcessId -Force -ErrorAction SilentlyContinue }"
    try RunWait('powershell.exe -NoProfile -WindowStyle Hidden -Command "' . psKill . '"', , "Hide")
    Sleep(120)

    if (restartIfNotFound) {
        pywExe := SysUtils.ResolveValidPythonw(workDir)
        try Run('"' pywExe '" "' scriptPath '"', workDir, "Hide")
        return true
    }
    return false
}