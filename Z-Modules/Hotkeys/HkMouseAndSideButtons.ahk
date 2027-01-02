#Requires AutoHotkey v2.0
; ==============================================================================
; 文件: Z-Modules\Hotkeys\HkMouseAndSideButtons.ahk
; 说明: 鼠标右键长按/三击引擎、侧键 AppsKey(Menu) 与 Home 长短按及组合键防卡死状态机
; ==============================================================================

; --- 1. 鼠标右键长按 / 三击智能感知引擎 ---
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

; --- 2. 鼠标侧键 (AppsKey / Menu) 长短按与组合键调度 ---
IsAppsKeySideButtonActive() {
    global g_AppsKeyDownTick, g_AppsKeyComboUsed, g_IsAppsKeyHeld
    global g_IsAppsKeyTrailingGraceActive, g_AppsKeyTrailingGraceDeadline
    global g_AppsKeyPassthrough, APPSKEY_MAX_HOLD_MS

    if (g_AppsKeyPassthrough)
        return false

    if (GetKeyState("Shift", "P") || GetKeyState("Ctrl", "P") || GetKeyState("Alt", "P") || GetKeyState("LWin", "P") || GetKeyState("RWin", "P"))
        return false

    maxHoldMs := IsSet(APPSKEY_MAX_HOLD_MS) ? APPSKEY_MAX_HOLD_MS : 3500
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
        CycleOrMinimizeWindowUnderMouse(true)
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
    ; 严禁加 ~ 前缀（防止弹出上下文菜单），也严禁在此清零组合判定标记
    g_IsAppsKeyHeld     := false
    g_AppsKeyLastUpTick := A_TickCount
    if (g_AppsKeyPassthrough) {
        g_AppsKeyPassthrough := false
        Send("{Blind}{AppsKey Up}")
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

    if (GetKeyState("LButton", "P") || GetKeyState("RButton", "P")
     || (IsSet(g_DragStartTime) && g_DragStartTime > 0 && (nowTick - g_DragStartTime <= 120))
     || (IsSet(g_LastLButtonUpTime) && g_LastLButtonUpTime > 0 && (nowTick - g_LastLButtonUpTime <= 100))) {
        g_AppsKeyComboUsed := true
    }

    if ((g_LastAppsKeyComboFireTick > 0 && (nowTick - g_LastAppsKeyComboFireTick < comboCooldownMs))
     || (g_LastAppsKeyLButtonFireTick > 0 && (nowTick - g_LastAppsKeyLButtonFireTick < comboCooldownMs))) {
        g_AppsKeyComboUsed := true
    }

    try {
        if KeyWait("AppsKey", "T" . (shortMs / 1000.0)) {
            holdDuration := A_TickCount - nowTick

            if (!g_AppsKeyComboUsed && holdDuration >= debounceMs) {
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

                if (!g_AppsKeyComboUsed
                 && (g_LastAppsKeyComboFireTick == 0 || (A_TickCount - g_LastAppsKeyComboFireTick >= comboCooldownMs))
                 && (g_LastAppsKeyLButtonFireTick == 0 || (A_TickCount - g_LastAppsKeyLButtonFireTick >= comboCooldownMs))) {
                    OpenDesktopFolderTop()
                }
            }
        } else {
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

; --- 3. 鼠标侧键 (Home) 长短按与组合键调度 ---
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
    global HOME_MAX_HOLD_MS, HOME_RBUTTON_HOLD_MS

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

    if (g_HomePromptFiredThisHold || (g_LastHomePromptTick > 0 && (A_TickCount - g_LastHomePromptTick < 500))) {
        KeyWait("RButton", "T0.5")
        return
    }

    holdMs := IsSet(HOME_RBUTTON_HOLD_MS) ? HOME_RBUTTON_HOLD_MS : 350
    isShortClick := KeyWait("RButton", "T" . (holdMs / 1000.0))
    if (!isShortClick) {
        ; 长按：打开「暂停保存位置管理」面板
        if (!g_HomePromptFiredThisHold) {
            g_HomePromptFiredThisHold := true
            g_LastHomePromptTick := A_TickCount
            SetTimer(() => OpenPauseSaveManagerByHotkey(), -1)
        }
        KeyWait("RButton", "T10.0")
        g_LastHomePromptTick := A_TickCount
        return
    }

    if (g_HomePromptFiredThisHold || (g_LastHomePromptTick > 0 && (A_TickCount - g_LastHomePromptTick < 500)))
        return

    g_HomePromptFiredThisHold := true
    g_LastHomePromptTick := A_TickCount

    ; 短按：用文件资源管理器打开暂停时保存的目标文件夹
    SetTimer(() => OpenPauseSaveDirByHotkey(), -1)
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

    if (GetKeyState("LButton", "P") || GetKeyState("RButton", "P")
     || (IsSet(g_DragStartTime) && g_DragStartTime > 0 && (nowTick - g_DragStartTime <= 120))
     || (IsSet(g_LastLButtonUpTime) && g_LastLButtonUpTime > 0 && (nowTick - g_LastLButtonUpTime <= 100))) {
        g_HomeKeyComboUsed := true
    }

    if ((g_LastLensCaptureTick > 0 && (nowTick - g_LastLensCaptureTick < comboCooldownMs))
     || (g_LastHomePromptTick > 0 && (nowTick - g_LastHomePromptTick < comboCooldownMs))) {
        g_HomeKeyComboUsed := true
    }

    try {
        if KeyWait("Home", "T" . (shortMs / 1000.0)) {
            holdDuration := A_TickCount - nowTick

            if (!g_HomeKeyComboUsed && holdDuration >= debounceMs) {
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

; --- 4. 侧键 (Home) + 右键：打开暂停保存目录 / 唤起暂停保存位置管理面板 ---
OpenPauseSaveDirByHotkey() {
    global PORT_GoogleLensService
    RadialCluster.HideAll()

    port := IsSet(PORT_GoogleLensService) ? PORT_GoogleLensService : "15056"
    targetPath    := ""
    dispName      := ""
    usedFallback  := false
    gotFromServer := false

    ; 1. 优先通过 Google Lens 本地服务解析当前生效目录并记录至常用文件夹(最近 5 个)
    try {
        http := ComObject("WinHttp.WinHttpRequest.5.1")
        http.Open("GET", "http://127.0.0.1:" . port . "/pause_save_dir?create=1&record=1", false)
        http.SetTimeouts(120, 150, 200, 350)
        http.Send()
        if (http.Status == 200) {
            resp := http.ResponseText
            if (ParsePauseDirJson(resp, &targetPath, &dispName, &usedFallback)) {
                gotFromServer := true
            }
        }
    }

    ; 2. 服务未响应时直接读取 lens_config.json 离线解析，并后台静默唤醒服务
    if (!gotFromServer || targetPath == "") {
        cfgInfo      := ResolvePauseSaveDirFromConfig()
        targetPath   := cfgInfo.path
        dispName     := cfgInfo.displayName
        usedFallback := cfgInfo.fallback
        SetTimer(() => EnsurePauseLensServerQuiet(false), -30)
    }

    if (targetPath == "") {
        targetPath := A_Desktop
        dispName   := "桌面根目录"
    }

    if !DirExist(targetPath) {
        try DirCreate(targetPath)
    }
    if !DirExist(targetPath) {
        targetPath   := A_Desktop
        dispName     := "桌面根目录"
        usedFallback := true
    }

    OpenFolderWindowTop(targetPath, dispName)
    if (usedFallback) {
        SysUtils.ShowTip("📁 原暂停保存目录不可用，已打开桌面根目录", 1800)
    }
}

OpenPauseSaveManagerByHotkey() {
    global PORT_GoogleLensService
    RadialCluster.HideAll()

    port := IsSet(PORT_GoogleLensService) ? PORT_GoogleLensService : "15056"

    oldCoord := A_CoordModeMouse
    CoordMode("Mouse", "Screen")
    MouseGetPos(&mX, &mY)
    CoordMode("Mouse", oldCoord)

    payload := '{"x": ' . mX . ', "y": ' . mY . '}'
    DllCall("User32\AllowSetForegroundWindow", "Int", -1)

    res := HttpHelper.PostJson("http://127.0.0.1:" . port . "/show_pause_mgr", payload, false, 250)
    if (res != "" && InStr(res, "OK"))
        return

    if EnsurePauseLensServerQuiet(true) {
        res2 := HttpHelper.PostJson("http://127.0.0.1:" . port . "/show_pause_mgr", payload, false, 600)
        if (res2 != "" && InStr(res2, "OK"))
            return
    }

    SysUtils.ShowTip("⚠️ Google Lens 服务未响应 (端口 " . port . ")，无法打开暂停保存位置管理面板", -2200)
}

ParsePauseDirJson(jsonStr, &outPath, &outDisp, &outFallback) {
    outPath     := ""
    outDisp     := ""
    outFallback := false
    if (Trim(String(jsonStr), " `t`r`n") == "")
        return false

    try {
        html := ComObject("htmlfile")
        html.write("<meta http-equiv='X-UA-Compatible' content='IE=edge'>")
        obj := html.parentWindow.JSON.parse(jsonStr)
        try {
            if (Type(obj.path) == "String")
                outPath := Trim(obj.path, " `t`r`n")
        }
        try {
            if (Type(obj.display_name) == "String")
                outDisp := Trim(obj.display_name, " `t`r`n")
        }
        try outFallback := (obj.fallback == true)
        if (outPath != "")
            return true
    }

    if RegExMatch(jsonStr, '"path"\s*:\s*"((?:\\.|[^"\\])*)"', &mP)
        outPath := Trim(UnescapeSimpleJsonStr(mP[1]), " `t`r`n")
    if RegExMatch(jsonStr, '"display_name"\s*:\s*"((?:\\.|[^"\\])*)"', &mD)
        outDisp := Trim(UnescapeSimpleJsonStr(mD[1]), " `t`r`n")
    if RegExMatch(jsonStr, 'i)"fallback"\s*:\s*true')
        outFallback := true
    return (outPath != "")
}

UnescapeSimpleJsonStr(str) {
    out := ""
    len := StrLen(str)
    i := 1
    while (i <= len) {
        ch := SubStr(str, i, 1)
        if (ch == "\" && i < len) {
            nxt := SubStr(str, i + 1, 1)
            if (nxt == "\") {
                out .= "\"
                i += 2
                continue
            } else if (nxt == '"') {
                out .= '"'
                i += 2
                continue
            } else if (nxt == "/") {
                out .= "/"
                i += 2
                continue
            } else if (nxt == "n") {
                out .= "`n"
                i += 2
                continue
            } else if (nxt == "r") {
                out .= "`r"
                i += 2
                continue
            } else if (nxt == "t") {
                out .= "`t"
                i += 2
                continue
            } else if (nxt == "u" && i + 5 <= len) {
                hexStr := SubStr(str, i + 2, 4)
                if RegExMatch(hexStr, "i)^[0-9a-f]{4}$") {
                    out .= Chr(Integer("0x" . hexStr))
                    i += 6
                    continue
                }
            }
        }
        out .= ch
        i += 1
    }
    return out
}

ResolvePauseSaveDirFromConfig() {
    global APP_GoogleLensServerPy
    res := { path: A_Desktop, displayName: "桌面根目录", fallback: false }

    lensDir := A_ScriptDir "\English-Learning\image\Google-lens"
    if (IsSet(APP_GoogleLensServerPy) && APP_GoogleLensServerPy != "") {
        SplitPath(APP_GoogleLensServerPy, , &tmpDir)
        if (tmpDir != "")
            lensDir := tmpDir
    }
    cfgPath := RTrim(lensDir, "\") "\lens_config.json"
    if !FileExist(cfgPath)
        return res

    rawJson := ""
    try rawJson := FileRead(cfgPath, "UTF-8")
    if (Trim(rawJson, " `t`r`n") == "")
        return res

    rawDir := ""
    try {
        html := ComObject("htmlfile")
        html.write("<meta http-equiv='X-UA-Compatible' content='IE=edge'>")
        obj := html.parentWindow.JSON.parse(rawJson)
        try {
            if (Type(obj.pause_save_dir) == "String")
                rawDir := Trim(obj.pause_save_dir, " `t`r`n")
        }
    } catch {
        if RegExMatch(rawJson, '"pause_save_dir"\s*:\s*"((?:\\.|[^"\\])*)"', &mDir) {
            rawDir := Trim(UnescapeSimpleJsonStr(mDir[1]), " `t`r`n")
        }
    }

    if (rawDir == "")
        return res

    cleanDesk := RTrim(A_Desktop, "\/")
    cleanRaw  := RTrim(rawDir, "\/")
    if (StrLower(cleanRaw) == StrLower(cleanDesk))
        return res

    if DirExist(rawDir) {
        folderName := ""
        if RegExMatch(cleanRaw, "^[A-Za-z]:$")
            folderName := cleanRaw "\"
        else
            SplitPath(cleanRaw, &folderName)
        return { path: rawDir, displayName: (folderName != "" ? folderName : rawDir), fallback: false }
    }

    return { path: A_Desktop, displayName: "桌面根目录", fallback: true }
}

EnsurePauseLensServerQuiet(waitReady := true) {
    global PORT_GoogleLensService, APP_GoogleLensServerPy
    static lastLaunchTick := 0
    cooldownMs := 10000

    port := IsSet(PORT_GoogleLensService) ? PORT_GoogleLensService : "15056"
    try {
        http := ComObject("WinHttp.WinHttpRequest.5.1")
        http.Open("GET", "http://127.0.0.1:" . port . "/ping", false)
        http.SetTimeouts(80, 80, 80, 120)
        http.Send()
        if (http.Status == 200) {
            lastLaunchTick := 0
            return true
        }
    }

    if (lastLaunchTick > 0 && (A_TickCount - lastLaunchTick < cooldownMs))
        return false

    serverScript := (IsSet(APP_GoogleLensServerPy) && APP_GoogleLensServerPy != "")
        ? APP_GoogleLensServerPy
        : (A_ScriptDir "\English-Learning\image\Google-lens\lens_server.py")
    if !FileExist(serverScript)
        return false

    lastLaunchTick := A_TickCount
    SplitPath(serverScript, , &workDir)
    pywExe := SysUtils.ResolveValidPythonw(workDir)

    try {
        Run('"' pywExe '" "' serverScript '"', workDir, "Hide")
        if (!waitReady)
            return false

        Loop 25 {
            Sleep(120)
            try {
                http := ComObject("WinHttp.WinHttpRequest.5.1")
                http.Open("GET", "http://127.0.0.1:" . port . "/ping", false)
                http.SetTimeouts(80, 80, 80, 120)
                http.Send()
                if (http.Status == 200) {
                    lastLaunchTick := 0
                    return true
                }
            }
        }
    } catch {
        return false
    }
    return false
}

TriggerCopyQByHotkey() {
    global APP_CopyQ
    RadialCluster.HideAll()

    copyqPid := ProcessExist("copyq.exe")
    if (!copyqPid) {
        TriggerCopyQ()
        return
    }

    wasActive  := WinActive("ahk_exe copyq.exe") ? true : false
    wasVisible := WinExist("ahk_exe copyq.exe") ? true : false

    ; 仅释放标准修饰键，严禁发送 {Home Up} 导致 AHK 逻辑 Home 状态与物理状态脱节
    SendEvent("{Blind}{Ctrl Up}{Shift Up}{LWin Up}{RWin Up}{Alt Up}")
    Sleep(15)
    ; 同时指定虚拟键 vk43 与扫描码 sc02E，兼容中英文输入法及底层快捷键监听
    SendEvent("{LAlt Down}")
    Sleep(20)
    SendEvent("{vk43sc02E}")
    Sleep(20)
    SendEvent("{LAlt Up}")

    ; 若触发前 CopyQ 已处于前台，说明 Alt+C 可能用于关闭/切换菜单，不做强制 show 兜底
    if (wasActive)
        return

    ; 检测 Alt+C 是否成功唤起 CopyQ（主窗口激活或从托盘变为可见）
    if (WinWaitActive("ahk_exe copyq.exe", , 0.25))
        return
    if (!wasVisible && WinExist("ahk_exe copyq.exe"))
        return

    ; Alt+C 未响应时，直接通过 copyq.exe show 兜底唤起并提示
    copyqPath := ""
    if (IsSet(APP_CopyQ) && APP_CopyQ != "" && FileExist(APP_CopyQ)) {
        copyqPath := APP_CopyQ
    } else {
        oldDHW := DetectHiddenWindows(true)
        try copyqPath := WinGetProcessPath("ahk_pid " . copyqPid)
        DetectHiddenWindows(oldDHW)
    }

    if (copyqPath != "" && FileExist(copyqPath)) {
        SplitPath(copyqPath,, &workDir)
        try {
            Run('"' copyqPath '" show', workDir)
            if WinWait("ahk_exe copyq.exe", , 2) {
                Sleep(40)
                SysUtils.BringToTop(WinExist("ahk_exe copyq.exe"))
            }
            SysUtils.ShowTip("ℹ️ Alt+C 未响应，已直接唤起 CopyQ", 1400)
            return
        } catch as err {
            SysUtils.ShowTip("❌ 唤起 CopyQ 失败：" . err.Message, -2200)
            return
        }
    }

    SysUtils.ShowTip("⚠️ Alt+C 未唤起 CopyQ，且未定位到 copyq.exe 路径", -2200)
}