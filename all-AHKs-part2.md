# Hotkey-R Codebase — 第 2/3 卷 (完整模块化代码归档)

> **生成时间**：2026-12-21 03:04:05  
> **根目录位置**：`C:\Users\raymond\Desktop\Hotkey-R`  
> **当前分卷**：`all-AHKs-part2.md`（序号 **16 ~ 26** | **11** 个文件 | **10144** 行 | 源码大小 **359.71 KB**）  
> **全局总计**：共 **3** 卷 | **38** 个模块与脚本 | 总行数：**23825** 行 | 源码总大小：**902.91 KB**  

---

## 📦 分卷总览 (Volume Map)

| 分卷 | 文件名 | 序号范围 | 文件数 | 代码行数 | 源码大小 (KB) |
| :---: | :--- | :---: | :---: | :---: | :---: |
| 1/3 | `all-AHKs-part1.md` | 01 ~ 15 | 15 | 6676 | 280.16 |
| 2/3 | `all-AHKs-part2.md` **(当前卷)** | 16 ~ 26 | 11 | 10144 | 359.71 |
| 3/3 | `all-AHKs-part3.md` | 27 ~ 38 | 12 | 7005 | 263.04 |

---

## 📑 本卷模块与文件索引 (Part 2/3)

| 序号 | 文件名 | 相对路径 | 文件类型 | 大小 (KB) | 代码行数 |
| :---: | :--- | :--- | :---: | :---: | :---: |
| 16 | `Hotkeys.ahk` | `Z-Modules\Hotkeys.ahk` | AutoHotkey 脚本 | 86.12 | 2508 |
| 17 | `LauncherManager.ahk` | `Z-Modules\LauncherManager.ahk` | AutoHotkey 脚本 | 6.57 | 192 |
| 18 | `PWAManager.ahk` | `Z-Modules\PWAManager.ahk` | AutoHotkey 脚本 | 44.65 | 1165 |
| 19 | `PcbSearch.ahk` | `Z-Modules\PcbSearch.ahk` | AutoHotkey 脚本 | 4.35 | 114 |
| 20 | `PinnedClusterManager.ahk` | `Z-Modules\PinnedClusterManager.ahk` | AutoHotkey 脚本 | 9.4 | 263 |
| 21 | `PromptManager.ahk` | `Z-Modules\PromptManager.ahk` | AutoHotkey 脚本 | 11.2 | 307 |
| 22 | `SemiconductorSearch.ahk` | `Z-Modules\SemiconductorSearch.ahk` | AutoHotkey 脚本 | 4.11 | 100 |
| 23 | `SiteSearch.ahk` | `Z-Modules\SiteSearch.ahk` | AutoHotkey 脚本 | 75.26 | 2262 |
| 24 | `TranslateService.ahk` | `Z-Modules\TranslateService.ahk` | AutoHotkey 脚本 | 9.53 | 294 |
| 25 | `WindowListManager.ahk` | `Z-Modules\WindowListManager.ahk` | AutoHotkey 脚本 | 2.54 | 72 |
| 26 | `WindowTileManager.ahk` | `Z-Modules\WindowTileManager.ahk` | AutoHotkey 脚本 | 105.98 | 2867 |

---

## 💻 本卷代码正文详情 (Part 2/3)

### 16. `Z-Modules\Hotkeys.ahk`

* **文件名**：`Hotkeys.ahk`
* **相对路径**：`Z-Modules\Hotkeys.ahk`
* **绝对路径**：`C:\Users\raymond\Desktop\Hotkey-R\Z-Modules\Hotkeys.ahk`
* **文件类型**：AutoHotkey 脚本 (`.ahk`)
* **代码行数**：2508 行

````autohotkey
﻿#Requires AutoHotkey v2.0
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

F4::Send("^a")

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
````

---

### 17. `Z-Modules\LauncherManager.ahk`

* **文件名**：`LauncherManager.ahk`
* **相对路径**：`Z-Modules\LauncherManager.ahk`
* **绝对路径**：`C:\Users\raymond\Desktop\Hotkey-R\Z-Modules\LauncherManager.ahk`
* **文件类型**：AutoHotkey 脚本 (`.ahk`)
* **代码行数**：192 行

`````autohotkey
#Requires AutoHotkey v2.0
; ==============================================================================
; 文件: Z-Modules\LauncherManager.ahk
; 说明: 程序与文件夹自定义快捷键动态挂载引擎 (支持动态路径占位符与环境变量展开)
; ==============================================================================

class LauncherManager {
    static registeredHotkeys := []

    ; --- 启动时初始化并挂载所有已启用的自定义快捷键 ---
    static Init() {
        global PATH_LauncherConfigs
        configs := this.LoadConfigs(PATH_LauncherConfigs)
        this.RegisterAll(configs)
    }

    ; --- 动态展开 ${PROJECT_ROOT} / ${DESKTOP} /${LOCALAPPDATA} 及 %ENV% 路径变量 ---
    static ExpandPathVars(rawPath) {
        res := Trim(String(rawPath), " `t`r`n")
        if (res == "")
            return ""

        tokens := Map(
            "${PROJECT_ROOT}",      A_ScriptDir,
            "${DESKTOP}",           A_Desktop,
            "${USERPROFILE}",       EnvGet("USERPROFILE"),
            "${LOCALAPPDATA}",      EnvGet("LOCALAPPDATA"),
            "${APPDATA}",           EnvGet("APPDATA"),
            "${PROGRAMDATA}",       EnvGet("ProgramData"),
            "${PROGRAMFILES}",      A_ProgramFiles,
            "${PROGRAMFILES(X86)}", EnvGet("ProgramFiles(x86)"),
            "${WINDIR}",            A_WinDir
        )

        for token, val in tokens {
            if (val != "" && InStr(res, token)) {
                res := StrReplace(res, token, val)
            }
        }

        ; 兼容标准 Windows %VAR% 环境变量写法
        pos := 1
        while RegExMatch(res, "%([A-Za-z0-9_()-]+)%", &m, pos) {
            envVal := EnvGet(m[1])
            if (envVal != "") {
                res := StrReplace(res, m[0], envVal)
                pos := 1
            } else {
                pos := m.Pos + m.Len
            }
        }

        return res
    }

    ; --- 读取并解析 launcher_configs.json ---
    static LoadConfigs(cfgPath) {
        configs := []
        if !FileExist(cfgPath)
            return configs

        content := ""
        try content := FileRead(cfgPath, "UTF-8")
        if (content == "")
            return configs

        ; 1. 优先使用 Windows htmlfile COM 原生 JSON.parse
        try {
            html := ComObject("htmlfile")
            html.write("<meta http-equiv='X-UA-Compatible' content='IE=edge'>")
            jsObj := html.parentWindow.JSON.parse(content)
            len := jsObj.length
            Loop len {
                item := jsObj[A_Index - 1]
                name := String(item.name)
                prefix := String(item.prefix)
                key := String(item.key)
                type := String(item.type)
                target := this.ExpandPathVars(String(item.target))
                enabled := (item.enabled == true)

                if (prefix != "" && key != "" && target != "") {
                    configs.Push({
                        name: name,
                        prefix: prefix,
                        key: key,
                        type: type,
                        target: target,
                        enabled: enabled
                    })
                }
            }
            if (configs.Length > 0)
                return configs
        }

        ; 2. 兜底回退：正则健壮容错解析器
        return this.ParseJsonFallback(content)
    }

    ; --- 正则容错解析 ---
    static ParseJsonFallback(content) {
        configs := []
        pos := 1
        while RegExMatch(content, 's)\{([^{}]+)\}', &blockMatch, pos) {
            block := blockMatch[1]
            pos := blockMatch.Pos + blockMatch.Len

            name := "", prefix := "", key := "", type := "folder", target := "", enabled := true
            if RegExMatch(block, '"name"\s*:\s*"([^"]+)"', &m)
                name := m[1]
            if RegExMatch(block, '"prefix"\s*:\s*"([^"]+)"', &m)
                prefix := StrReplace(m[1], "\\", "\")
            if RegExMatch(block, '"key"\s*:\s*"([^"]+)"', &m)
                key := m[1]
            if RegExMatch(block, '"type"\s*:\s*"([^"]+)"', &m)
                type := m[1]
            if RegExMatch(block, '"target"\s*:\s*"([^"]+)"', &m) {
                target := this.ExpandPathVars(StrReplace(m[1], "\\", "\"))
            }
            if RegExMatch(block, '"enabled"\s*:\s*(true|false)', &m)
                enabled := (StrLower(m[1]) == "true")

            if (prefix != "" && key != "" && target != "") {
                configs.Push({
                    name: name,
                    prefix: prefix,
                    key: key,
                    type: type,
                    target: target,
                    enabled: enabled
                })
            }
        }
        return configs
    }

    ; --- 批量动态注册热键 (严格限定 F2 / ` / \ 三种前缀) ---
    static RegisterAll(configs) {
        this.registeredHotkeys := []

        for item in configs {
            if (!item.enabled)
                continue

            prefix := item.prefix

            if (StrLower(prefix) == "f2") {
                prefix := "F2"
            } else if (prefix == "``" || prefix == "````") {
                prefix := "``"
            } else if (prefix == "\") {
                prefix := "\"
            } else {
                continue
            }

            hotkeyStr := prefix . " & " . item.key

            try {
                Hotkey(hotkeyStr, ((taskItem, *) => LauncherManager.LaunchItem(taskItem)).Bind(item), "On")
                this.registeredHotkeys.Push(hotkeyStr)
            } catch {
                ; 忽略单个按键注册异常，保障其它快捷键正常使用
            }
        }
    }

    ; --- 核心执行路由：区分文件夹资源管理器与程序调起 ---
    static LaunchItem(item) {
        target := this.ExpandPathVars(item.target)
        if (target == "")
            return

        isFolder := (StrLower(item.type) == "folder") || InStr(FileExist(target), "D")

        if (isFolder) {
            if !FileExist(target) {
                SysUtils.ShowTip("Folder does not exist:`n" . target, -2000)
                return
            }
            try {
                Run('explorer.exe "' . target . '"')
            } catch as err {
                SysUtils.ShowTip("Failed to open folder: " . err.Message, -2000)
            }
            return
        }

        SysUtils.SmartRun(target)
    }
}
`````

---

### 18. `Z-Modules\PWAManager.ahk`

* **文件名**：`PWAManager.ahk`
* **相对路径**：`Z-Modules\PWAManager.ahk`
* **绝对路径**：`C:\Users\raymond\Desktop\Hotkey-R\Z-Modules\PWAManager.ahk`
* **文件类型**：AutoHotkey 脚本 (`.ahk`)
* **代码行数**：1165 行

````autohotkey
#Requires AutoHotkey v2.0
; ==============================================================================
; 文件: Z-Modules\PWAManager.ahk
; 说明: Chrome PWA 自定义快捷键动态挂载引擎 + Chrome 标签页/应用窗口双向互转引擎
;       支持 F2 + c 与悬浮图标 (pwa.png) 触发：
;         - 标准窗口标签页 -> 剥离原标签并在原槽位转为独立应用窗口 (--app)
;         - 应用窗口 (--app) -> 剥离原窗口并在原槽位还原为带标签栏的标准单标签窗口
;         - 主动唤醒 Chromium 渲染器无障碍树 + UIA/MSAA/PWA菜单三级提取 URL
;         - 精准拦截非 Chrome、无痕/访客、DevTools、画中画及内置特殊页面
;         - 完整继承原窗口显示器、分屏槽位、最大化与置顶(Pin)状态
; ==============================================================================

class PWAManager {
    static registeredHotkeys := []
    static isConverting      := false

    ; --- 启动时初始化并挂载所有已启用的 PWA 快捷键与 F2 + c 双向转换热键 ---
    static Init() {
        global PATH_PWAConfigs
        configs := this.LoadConfigs(PATH_PWAConfigs)
        this.RegisterAll(configs)

        ; 固定挂载 F2 + c 为 Chrome 标签页 <-> 应用窗口双向互转热键 (高优先级防覆盖)
        try {
            Hotkey("F2 & c", (*) => PWAManager.ToggleChromeAppMode(false), "On")
            this.registeredHotkeys.Push("F2 & c")
        }
    }

    ; --- 读取并解析 pwa_configs.json ---
    static LoadConfigs(cfgPath) {
        configs := []
        if !FileExist(cfgPath)
            return configs

        content := ""
        try content := FileRead(cfgPath, "UTF-8")
        if (content == "")
            return configs

        ; 1. 优先使用 Windows htmlfile COM 原生 JSON.parse
        try {
            html := ComObject("htmlfile")
            html.write("<meta http-equiv='X-UA-Compatible' content='IE=edge'>")
            jsObj := html.parentWindow.JSON.parse(content)
            len := jsObj.length
            Loop len {
                item := jsObj[A_Index - 1]
                p := String(item.prefix)
                k := String(item.key)
                u := String(item.url)
                n := String(item.name)
                en := (item.enabled == true)

                if (p != "" && k != "" && u != "") {
                    configs.Push({
                        name: n,
                        prefix: p,
                        key: k,
                        url: u,
                        enabled: en
                    })
                }
            }
            if (configs.Length > 0)
                return configs
        }

        ; 2. 兜底回退：正则健壮容错解析器 (彻底杜绝系统环境/COM 缺失异常)
        return this.ParseJsonFallback(content)
    }

    ; --- 正则容错解析 ---
    static ParseJsonFallback(content) {
        configs := []
        pos := 1
        while RegExMatch(content, 's)\{([^{}]+)\}', &blockMatch, pos) {
            block := blockMatch[1]
            pos := blockMatch.Pos + blockMatch.Len

            name := "", prefix := "", key := "", url := "", enabled := true
            if RegExMatch(block, '"name"\s*:\s*"([^"]+)"', &m)
                name := m[1]
            if RegExMatch(block, '"prefix"\s*:\s*"([^"]+)"', &m)
                prefix := StrReplace(m[1], "\\", "\")
            if RegExMatch(block, '"key"\s*:\s*"([^"]+)"', &m)
                key := m[1]
            if RegExMatch(block, '"url"\s*:\s*"([^"]+)"', &m)
                url := m[1]
            if RegExMatch(block, '"enabled"\s*:\s*(true|false)', &m)
                enabled := (StrLower(m[1]) == "true")

            if (prefix != "" && key != "" && url != "") {
                configs.Push({
                    name: name,
                    prefix: prefix,
                    key: key,
                    url: url,
                    enabled: enabled
                })
            }
        }
        return configs
    }

    ; --- 批量动态注册热键 ---
    static RegisterAll(configs) {
        this.registeredHotkeys := []

        for item in configs {
            if (!item.enabled)
                continue

            prefix := item.prefix
            if (StrLower(prefix) == "f2") {
                prefix := "F2"
            }

            if (prefix != "``" && prefix != "\" && prefix != "F2") {
                continue
            }

            ; 保留 F2 & c 专用于 Chrome 标签页/应用窗口双向转换
            if (prefix == "F2" && StrLower(item.key) == "c") {
                continue
            }

            hotkeyStr := prefix . " & " . item.key
            url := item.url

            try {
                Hotkey(hotkeyStr, ((targetUrl, *) => RunChromePWA(targetUrl)).Bind(url), "On")
                this.registeredHotkeys.Push(hotkeyStr)
            } catch as err {
                ; 忽略单个非法按键，保证其他应用正常注册
            }
        }
    }

    ; ==========================================================================
    ;       【Chrome 标签页 <-> 独立应用窗口 (--app) 双向互转引擎】
    ; ==========================================================================

    static ToggleChromeAppMode(fromFloatingIcon := false) {
        global PATH_Chrome
        if (this.isConverting)
            return

        this.isConverting := true
        try {
            if (fromFloatingIcon) {
                RadialCluster.HideAll()
                Sleep(30)
            } else if GetKeyState("F2", "P") {
                KeyWait("F2", "T0.25")
            }

            ; 1. 定位目标 Chrome 窗口
            origHwnd := this.ResolveTargetChromeHwnd(fromFloatingIcon)
            errMsg := ""
            if !this.ValidateChromeWindow(&origHwnd, &errMsg) {
                SysUtils.ShowTip(errMsg, 1800)
                return
            }

            ; 2. 判定窗口形态 (标准窗口 vs 应用窗口) 并多通道提取当前页面 URL
            isAppWindow := false
            url := this.DetectModeAndGetUrl(origHwnd, &isAppWindow)

            if !this.ValidateTargetUrl(url, &errMsg) {
                SysUtils.ShowTip(errMsg, 2000)
                return
            }

            safeUrl := StrReplace(Trim(url, " `t`r`n"), '"', "%22")

            ; 3. 完整采集原窗口所属显示器、槽位、几何尺寸、最大化与置顶状态
            slotState := this.CaptureWindowSlotState(origHwnd)

            chromeExe := (IsSet(PATH_Chrome) && PATH_Chrome != "" && FileExist(PATH_Chrome))
                ? PATH_Chrome
                : "C:\Program Files\Google\Chrome\Application\chrome.exe"
            if !FileExist(chromeExe)
                chromeExe := "chrome.exe"

            ; 4. 启动前记录现有全部 Chrome 顶层句柄用于毫秒级差集捕获
            existingWins := this.GetAllChromeTopWindows()

            if (isAppWindow) {
                ; --- 方向 A：应用窗口 (--app) -> 反向还原为带标签栏的标准单标签窗口 ---
                try {
                    Run('"' . chromeExe . '" --new-window "' . safeUrl . '"')
                } catch as err {
                    SysUtils.ShowTip("❌ 启动 Chrome 标准窗口失败：" . err.Message, 2200)
                    return
                }

                newHwnd := this.WaitAndClaimNewChromeWindow(existingWins, origHwnd, 6000)
                if (!newHwnd) {
                    SysUtils.ShowTip("⚠️ 等待新标准窗口超时", 1800)
                    return
                }

                ; 继承原槽位并无缝剥离关闭原应用窗口
                this.ApplyInheritedSlotState(newHwnd, origHwnd, slotState, true)
                if WinExist("ahk_id " . origHwnd) {
                    try WinClose("ahk_id " . origHwnd)
                }

                SetTimer(() => PWAManager.ReassertInheritedSlotState(newHwnd, slotState), -220)
                SysUtils.ShowTip("🌐 已还原为带标签栏的标准窗口", 1600)
            } else {
                ; --- 方向 B：标准窗口当前标签页 -> 剥离原标签并在原槽位转为独立应用窗口 ---
                if (WinActive("A") != origHwnd) {
                    SysUtils.BringToTop(origHwnd)
                    WinWaitActive("ahk_id " . origHwnd, , 0.6)
                    Sleep(30)
                }

                ; 剥离原标签页（多标签时仅关当前标签，单标签时原窗口自动关闭）
                SendEvent("{Blind}{Ctrl Up}{Shift Up}{Alt Up}{LWin Up}{RWin Up}")
                Sleep(15)
                SendEvent("{Ctrl Down}w{Ctrl Up}")
                Sleep(45)

                try {
                    Run('"' . chromeExe . '" --new-window --app="' . safeUrl . '"')
                } catch as err {
                    SysUtils.ShowTip("❌ 启动 Chrome 应用窗口失败：" . err.Message, 2200)
                    return
                }

                newHwnd := this.WaitAndClaimNewChromeWindow(existingWins, origHwnd, 6000)
                if (!newHwnd) {
                    SysUtils.ShowTip("⚠️ 等待新应用窗口超时", 1800)
                    return
                }

                ; 继承原窗口的槽位/尺寸/最大化/置顶状态
                this.ApplyInheritedSlotState(newHwnd, origHwnd, slotState, false)

                SetTimer(() => PWAManager.ReassertInheritedSlotState(newHwnd, slotState), -220)
                SysUtils.ShowTip("📱 已转换为独立应用窗口", 1600)
            }
        } finally {
            this.isConverting := false
        }
    }

    ; --- 解析目标 Chrome 窗口 (快捷键取前台；悬浮图标支持前台 -> 最近焦点 -> 鼠标下方) ---
    static ResolveTargetChromeHwnd(fromFloatingIcon := false) {
        global g_LastActiveTargetWin

        actHwnd := WinActive("A")
        if (!fromFloatingIcon) {
            return actHwnd
        }

        if this.IsChromeTopWindow(actHwnd)
            return actHwnd

        if (IsSet(g_LastActiveTargetWin) && g_LastActiveTargetWin && this.IsChromeTopWindow(g_LastActiveTargetWin))
            return g_LastActiveTargetWin

        oldCoord := A_CoordModeMouse
        CoordMode("Mouse", "Screen")
        MouseGetPos(&mX, &mY)
        CoordMode("Mouse", oldCoord)

        hoverHwnd := GetTargetWindowUnderMouse(mX, mY)
        if this.IsChromeTopWindow(hoverHwnd)
            return hoverHwnd

        return actHwnd
    }

    static IsChromeTopWindow(hwnd) {
        if (!hwnd || !WinExist("ahk_id " . hwnd))
            return false
        rootHwnd := DllCall("User32\GetAncestor", "Ptr", hwnd, "UInt", 2, "Ptr")
        if (rootHwnd && WinExist("ahk_id " . rootHwnd))
            hwnd := rootHwnd
        try {
            if (StrLower(WinGetProcessName("ahk_id " . hwnd)) != "chrome.exe")
                return false
            return (WinGetClass("ahk_id " . hwnd) == "Chrome_WidgetWin_1")
        }
        return false
    }

    ; --- 严格校验窗口合法性并拦截特殊 Chrome 窗口 ---
    static ValidateChromeWindow(&hwnd, &errMsg) {
        errMsg := ""
        if (!hwnd || !WinExist("ahk_id " . hwnd)) {
            errMsg := "⚠️ 未检测到可转换的窗口"
            return false
        }

        rootHwnd := DllCall("User32\GetAncestor", "Ptr", hwnd, "UInt", 2, "Ptr")
        if (rootHwnd && WinExist("ahk_id " . rootHwnd))
            hwnd := rootHwnd

        proc := ""
        cls  := ""
        try {
            proc := StrLower(WinGetProcessName("ahk_id " . hwnd))
            cls  := WinGetClass("ahk_id " . hwnd)
        } catch {
            errMsg := "⚠️ 读取窗口信息失败"
            return false
        }

        if (proc != "chrome.exe") {
            errMsg := "⚠️ 当前窗口不是 Chrome 浏览器"
            return false
        }

        if (cls != "Chrome_WidgetWin_1") {
            errMsg := "🚫 已拦截：非 Chrome 主窗口"
            return false
        }

        ; 拦截子弹窗、扩展浮窗与工具条窗口
        owner := DllCall("User32\GetWindow", "Ptr", hwnd, "UInt", 4, "Ptr")
        if (owner != 0) {
            errMsg := "🚫 已拦截：子弹窗/扩展浮窗不支持转换"
            return false
        }

        exStyle := 0
        try exStyle := WinGetExStyle("ahk_id " . hwnd)
        if ((exStyle & 0x00000080) && !(exStyle & 0x00040000)) {
            errMsg := "🚫 已拦截：工具浮窗不支持转换"
            return false
        }

        minMax := 0
        try minMax := WinGetMinMax("ahk_id " . hwnd)
        if (minMax == -1) {
            errMsg := "⚠️ 窗口已最小化，请先恢复后再转换"
            return false
        }

        ww := 0, wh := 0
        try WinGetPos(,, &ww, &wh, "ahk_id " . hwnd)
        if (ww < 200 || wh < 150) {
            errMsg := "🚫 已拦截：微型浮窗不支持转换"
            return false
        }

        title := ""
        try title := Trim(WinGetTitle("ahk_id " . hwnd))
        if (title == "") {
            errMsg := "🚫 已拦截：无效空白窗口"
            return false
        }

        ; 拦截开发者工具 (DevTools)
        if RegExMatch(title, "i)^(DevTools|开发者工具)(\s|-|$)") {
            errMsg := "🚫 已拦截：开发者工具窗口不支持转换"
            return false
        }

        ; 拦截画中画 (Picture-in-Picture)
        if RegExMatch(title, "i)^(Picture in picture|Picture-in-Picture|画中画)(\s|$)") {
            errMsg := "🚫 已拦截：画中画窗口不支持转换"
            return false
        }

        ; 拦截无痕模式与访客模式窗口
        if RegExMatch(title, "i)(Incognito|无痕|\(Guest\)|（访客）|\s-\sGuest$|\s-\s访客$)") {
            errMsg := "🚫 已拦截：无痕/访客窗口不支持转换"
            return false
        }

        return true
    }

    ; ==========================================================================
    ;   【窗口形态精准识别 + 三级 URL 提取 (Chromium 无障碍唤醒 / UIA / MSAA / PWA菜单)】
    ; ==========================================================================

    static DetectModeAndGetUrl(hwnd, &isAppWindow) {
        hasVisibleBrowserChrome := false
        hasWebAppToolbar := false
        omniboxUrl := ""

        ; 1. 先检查顶层框架控件 (严格校验可见性与非零尺寸，防止隐藏节点误判)
        this.InspectBrowserFrameUia(hwnd, &hasVisibleBrowserChrome, &hasWebAppToolbar, &omniboxUrl)

        title := ""
        try title := Trim(WinGetTitle("ahk_id " . hwnd))
        hasChromeTitleSuffix := RegExMatch(title, "i)\s-\sGoogle Chrome$") ? true : false

        if (hasVisibleBrowserChrome) {
            isAppWindow := false
        } else if (hasWebAppToolbar) {
            isAppWindow := true
        } else {
            isAppWindow := !hasChromeTitleSuffix
        }

        ; 2. 查找渲染子窗口并立即主动唤醒 Chromium 网页无障碍树
        renderHwnds := this.GetChromeRenderHwnds(hwnd)
        this.WakeChromiumAccessibility(hwnd, renderHwnds)

        ; 3. 通道 1 & 2：轮询 UIA 全量 Document 节点 (30045 + 30093) 与 MSAA accValue(0)
        ;    首次唤醒 Chromium AXTree 为异步过程，最多给 ~950ms 缓冲（通常 1~2 轮即命中）
        bestSpecialUrl := ""
        maxLoops := isAppWindow ? 12 : 4
        Loop maxLoops {
            ; 通道 1：UIA 遍历渲染子窗口 + 顶层窗口全部 Document 节点
            docUrl := this.ReadDocumentUrlViaUia(hwnd, renderHwnds)
            if (docUrl != "") {
                if RegExMatch(docUrl, "i)^https?://")
                    return docUrl
                if (bestSpecialUrl == "")
                    bestSpecialUrl := docUrl
            }

            ; 通道 2：MSAA 直接读取 Chrome_RenderWidgetHostHWND 根文档 accValue(0)
            msaaUrl := this.ReadUrlViaMsaa(hwnd, renderHwnds)
            if (msaaUrl != "") {
                if RegExMatch(msaaUrl, "i)^https?://")
                    return msaaUrl
                if (bestSpecialUrl == "")
                    bestSpecialUrl := msaaUrl
            }

            if (A_Index == 2 || A_Index == 5) {
                this.WakeChromiumAccessibility(hwnd, renderHwnds)
            }
            if (A_Index < maxLoops)
                Sleep(80)
        }

        if (bestSpecialUrl != "")
            return bestSpecialUrl

        ; 4. 通道 3：按窗口形态走专属兜底
        if (!isAppWindow) {
            if (omniboxUrl != "" && RegExMatch(omniboxUrl, "i)^[a-zA-Z][a-zA-Z0-9+\-.]*:")) {
                return Trim(omniboxUrl, " `t`r`n")
            }
            return this.ReadUrlViaAddressBarFallback(hwnd)
        } else {
            ; PWA / --app 窗口专属兜底：触发右上角应用菜单中的「复制网址 / Copy URL」
            return this.ReadPwaUrlViaAppMenuFallback(hwnd)
        }
    }

    ; --- 查找所有 Chrome_RenderWidgetHostHWND 渲染子窗口 ---
    static GetChromeRenderHwnds(hwnd) {
        list := []
        child := 0
        Loop 8 {
            child := DllCall("User32\FindWindowExW", "Ptr", hwnd, "Ptr", child, "Str", "Chrome_RenderWidgetHostHWND", "Ptr", 0, "Ptr")
            if (!child)
                break
            list.Push(child)
        }
        return list
    }

    ; --- 发送非阻塞 WM_GETOBJECT 唤醒 Chromium 渲染器网页无障碍树 (kWebContents) ---
    static WakeChromiumAccessibility(hwnd, renderHwnds) {
        ; WM_GETOBJECT = 0x003D, SMTO_ABORTIFHUNG = 0x0002
        ; lParam = 1 (Chromium MSAA 唤醒信号), -4 (OBJID_CLIENT), -25 (UiaRootObjectId)
        res := 0
        for rh in renderHwnds {
            try DllCall("User32\SendMessageTimeoutW", "Ptr", rh, "UInt", 0x003D, "UPtr", 0, "Ptr", 1, "UInt", 0x0002, "UInt", 150, "UPtr*", &res)
            try DllCall("User32\SendMessageTimeoutW", "Ptr", rh, "UInt", 0x003D, "UPtr", 0, "Ptr", -4, "UInt", 0x0002, "UInt", 150, "UPtr*", &res)
            try DllCall("User32\SendMessageTimeoutW", "Ptr", rh, "UInt", 0x003D, "UPtr", 0, "Ptr", -25, "UInt", 0x0002, "UInt", 150, "UPtr*", &res)
        }
        try DllCall("User32\SendMessageTimeoutW", "Ptr", hwnd, "UInt", 0x003D, "UPtr", 0, "Ptr", 1, "UInt", 0x0002, "UInt", 150, "UPtr*", &res)
        try DllCall("User32\SendMessageTimeoutW", "Ptr", hwnd, "UInt", 0x003D, "UPtr", 0, "Ptr", -4, "UInt", 0x0002, "UInt", 150, "UPtr*", &res)
    }

    ; --- 探测 Chrome 顶层框架：区分标准窗口控件与 PWA 应用工具栏 ---
    static InspectBrowserFrameUia(hwnd, &hasVisibleBrowserChrome, &hasWebAppToolbar, &omniboxUrl) {
        hasVisibleBrowserChrome := false
        hasWebAppToolbar := false
        omniboxUrl := ""

        try {
            uia := ComObject("{ff48dba4-60ef-4201-aa87-54103eef594e}", "{30cbe57d-d9d0-452a-ab13-7ac5ac4825ee}")
            if !uia
                return

            pRoot := 0
            ComCall(6, uia, "Ptr", hwnd, "Ptr*", &pRoot)
            if !pRoot
                return

            try {
                ; 1. 检查可见的地址栏 (OmniboxViewViews)
                pOmni := this.FindUiaElementByClassName(uia, pRoot, "OmniboxViewViews")
                if (pOmni) {
                    try {
                        if this.IsUiaElementVisibleOnScreen(pOmni) {
                            hasVisibleBrowserChrome := true
                            omniboxUrl := this.ReadUiaStringProp(pOmni, 30045)
                            if (omniboxUrl == "")
                                omniboxUrl := this.ReadUiaStringProp(pOmni, 30093)
                        }
                    } finally {
                        ObjRelease(pOmni)
                    }
                }

                ; 2. 检查可见的标签栏 (TabStrip)
                if (!hasVisibleBrowserChrome) {
                    pTabStrip := this.FindUiaElementByClassName(uia, pRoot, "TabStrip")
                    if (pTabStrip) {
                        try {
                            if this.IsUiaElementVisibleOnScreen(pTabStrip) {
                                hasVisibleBrowserChrome := true
                            }
                        } finally {
                            ObjRelease(pTabStrip)
                        }
                    }
                }

                ; 3. 检查 PWA / --app 专属工具栏或应用菜单按钮
                if (!hasVisibleBrowserChrome) {
                    for appCls in ["WebAppFrameToolbarView", "WebAppMenuButton"] {
                        pAppCtrl := this.FindUiaElementByClassName(uia, pRoot, appCls)
                        if (pAppCtrl) {
                            try {
                                if this.IsUiaElementVisibleOnScreen(pAppCtrl) {
                                    hasWebAppToolbar := true
                                    break
                                }
                            } finally {
                                ObjRelease(pAppCtrl)
                            }
                        }
                    }
                }
            } finally {
                ObjRelease(pRoot)
            }
        }
    }

    ; --- 通道 1：通过 UIA 遍历渲染子窗口及顶层窗口的所有 Document 节点提取 URL ---
    static ReadDocumentUrlViaUia(hwnd, renderHwnds) {
        bestSpecial := ""
        try {
            uia := ComObject("{ff48dba4-60ef-4201-aa87-54103eef594e}", "{30cbe57d-d9d0-452a-ab13-7ac5ac4825ee}")
            if !uia
                return ""

            ; 构造 ControlType == UIA_DocumentControlTypeId (50030) 条件
            varType := Buffer(24, 0)
            NumPut("UShort", 3, varType, 0)     ; VT_I4
            NumPut("Int", 50030, varType, 8)    ; UIA_DocumentControlTypeId
            pCondDoc := 0
            ComCall(23, uia, "Int", 30003, "Ptr", varType, "Ptr*", &pCondDoc)
            if !pCondDoc
                return ""

            try {
                ; 优先扫描 Chrome_RenderWidgetHostHWND，再扫描顶层 hwnd
                targets := []
                for rh in renderHwnds
                    targets.Push(rh)
                targets.Push(hwnd)

                for target in targets {
                    pRoot := 0
                    try ComCall(6, uia, "Ptr", target, "Ptr*", &pRoot)
                    if !pRoot
                        continue

                    try {
                        ; 先直接检查 pRoot 本身是否暴露 URL
                        rootUrl := this.ExtractUrlFromUiaElement(pRoot)
                        if (rootUrl != "") {
                            if RegExMatch(rootUrl, "i)^https?://")
                                return rootUrl
                            if (bestSpecial == "")
                                bestSpecial := rootUrl
                        }

                        ; 使用 TreeScope_Subtree (7) + FindAll 扫描所有 Document 节点，避免命中空白 iframe
                        pArr := 0
                        try ComCall(6, pRoot, "Int", 7, "Ptr", pCondDoc, "Ptr*", &pArr)
                        if (pArr) {
                            try {
                                arrLen := 0
                                ComCall(3, pArr, "Int*", &arrLen)
                                Loop Min(arrLen, 16) {
                                    pDoc := 0
                                    ComCall(4, pArr, "Int", A_Index - 1, "Ptr*", &pDoc)
                                    if !pDoc
                                        continue
                                    try {
                                        u := this.ExtractUrlFromUiaElement(pDoc)
                                        if (u != "") {
                                            if RegExMatch(u, "i)^https?://")
                                                return u
                                            if (bestSpecial == "" && !RegExMatch(u, "i)^about:blank$"))
                                                bestSpecial := u
                                        }
                                    } finally {
                                        ObjRelease(pDoc)
                                    }
                                }
                            } finally {
                                ObjRelease(pArr)
                            }
                        }
                    } finally {
                        ObjRelease(pRoot)
                    }
                }
            } finally {
                ObjRelease(pCondDoc)
            }
        }
        return bestSpecial
    }

    static ExtractUrlFromUiaElement(pElem) {
        if !pElem
            return ""
        ; 依次尝试 UIA_ValueValuePropertyId (30045) 与 UIA_LegacyIAccessibleValuePropertyId (30093)
        for propId in [30045, 30093] {
            val := Trim(this.ReadUiaStringProp(pElem, propId), " `t`r`n")
            if (val != "" && RegExMatch(val, "i)^[a-zA-Z][a-zA-Z0-9+\-.]*:"))
                return val
        }
        return ""
    }

    ; --- 通道 2：通过 MSAA IAccessible 直读 Chrome_RenderWidgetHostHWND 根文档 URL ---
    static ReadUrlViaMsaa(hwnd, renderHwnds) {
        bestSpecial := ""
        try {
            iidAcc := Buffer(16)
            DllCall("ole32\CLSIDFromString", "Str", "{618736E0-3C3D-11CF-810C-00AA00389B71}", "Ptr", iidAcc)

            targets := []
            for rh in renderHwnds
                targets.Push(rh)
            targets.Push(hwnd)

            for target in targets {
                pAcc := 0
                if (DllCall("oleacc\AccessibleObjectFromWindow", "Ptr", target, "UInt", 0xFFFFFFFC, "Ptr", iidAcc, "Ptr*", &pAcc) == 0 && pAcc) {
                    try {
                        acc := ComValue(9, pAcc)
                        try _ := acc.accName(0)
                        val := ""
                        try val := Trim(String(acc.accValue(0)), " `t`r`n")
                        if (val != "" && RegExMatch(val, "i)^[a-zA-Z][a-zA-Z0-9+\-.]*:")) {
                            if RegExMatch(val, "i)^https?://")
                                return val
                            if (bestSpecial == "" && !RegExMatch(val, "i)^about:blank$"))
                                bestSpecial := val
                        }
                    }
                }
            }
        }
        return bestSpecial
    }

    ; --- 通道 3（PWA 专属兜底）：通过 UIA 触发右上角应用菜单中的「复制网址 / Copy URL」 ---
    static ReadPwaUrlViaAppMenuFallback(hwnd) {
        global g_IsManualShowing
        url := ""

        try {
            uia := ComObject("{ff48dba4-60ef-4201-aa87-54103eef594e}", "{30cbe57d-d9d0-452a-ab13-7ac5ac4825ee}")
            if !uia
                return ""

            pRoot := 0
            ComCall(6, uia, "Ptr", hwnd, "Ptr*", &pRoot)
            if !pRoot
                return ""

            pMenuBtn := 0
            try {
                for btnCls in ["WebAppMenuButton", "BrowserAppMenuButton", "AppMenuButton"] {
                    pCand := this.FindUiaElementByClassName(uia, pRoot, btnCls)
                    if (pCand) {
                        if this.IsUiaElementVisibleOnScreen(pCand) {
                            pMenuBtn := pCand
                            break
                        }
                        ObjRelease(pCand)
                    }
                }
            } finally {
                ObjRelease(pRoot)
            }

            if !pMenuBtn
                return ""

            g_IsManualShowing := true
            SetTimer(() => (g_IsManualShowing := false), -1200)
            oldClip := SysUtils.SafeGetClipboardAll()

            menuOpened := false
            try {
                if (WinActive("A") != hwnd) {
                    SysUtils.BringToTop(hwnd)
                    WinWaitActive("ahk_id " . hwnd, , 0.6)
                    Sleep(30)
                }

                SysUtils.SafeSetClipboard("")

                ; 优先通过 InvokePattern (10000) 打开应用菜单
                pInvoke := 0
                try ComCall(16, pMenuBtn, "Int", 10000, "Ptr*", &pInvoke)
                if (pInvoke) {
                    try {
                        if (ComCall(3, pInvoke) == 0)
                            menuOpened := true
                    } finally {
                        ObjRelease(pInvoke)
                    }
                }

                ; 回退：使用 ExpandCollapsePattern (10005)
                if (!menuOpened) {
                    pExpand := 0
                    try ComCall(16, pMenuBtn, "Int", 10005, "Ptr*", &pExpand)
                    if (pExpand) {
                        try {
                            if (ComCall(3, pExpand) == 0)
                                menuOpened := true
                        } finally {
                            ObjRelease(pExpand)
                        }
                    }
                }

                if (menuOpened) {
                    Sleep(140)
                    clicked := false
                    Loop 5 {
                        if this.ClickChromeMenuCopyUrlItem(uia) {
                            clicked := true
                            break
                        }
                        Sleep(70)
                    }

                    if (clicked) {
                        if ClipWait(0.5, 1) {
                            url := Trim(SysUtils.SafeGetClipboard(), " `t`r`n")
                        }
                    } else {
                        SendEvent("{Esc}")
                        Sleep(30)
                    }
                }
            } finally {
                ObjRelease(pMenuBtn)
                SysUtils.SafeSetClipboard(oldClip)
            }
        }
        return url
    }

    ; --- 在当前可见的 Chrome 弹出菜单中定位并触发「复制网址 / Copy URL」 ---
    static ClickChromeMenuCopyUrlItem(uia) {
        varType := Buffer(24, 0)
        NumPut("UShort", 3, varType, 0)     ; VT_I4
        NumPut("Int", 50011, varType, 8)    ; UIA_MenuItemControlTypeId
        pCondItem := 0
        ComCall(23, uia, "Int", 30003, "Ptr", varType, "Ptr*", &pCondItem)
        if !pCondItem
            return false

        try {
            for winHwnd in WinGetList("ahk_exe chrome.exe") {
                if !WinExist("ahk_id " . winHwnd)
                    continue
                if !DllCall("User32\IsWindowVisible", "Ptr", winHwnd)
                    continue

                cls := ""
                try cls := WinGetClass("ahk_id " . winHwnd)
                if !InStr(cls, "Chrome_WidgetWin_")
                    continue

                pWinRoot := 0
                try ComCall(6, uia, "Ptr", winHwnd, "Ptr*", &pWinRoot)
                if !pWinRoot
                    continue

                try {
                    pArr := 0
                    try ComCall(6, pWinRoot, "Int", 4, "Ptr", pCondItem, "Ptr*", &pArr)
                    if !pArr
                        continue

                    try {
                        arrLen := 0
                        ComCall(3, pArr, "Int*", &arrLen)
                        Loop arrLen {
                            pItem := 0
                            ComCall(4, pArr, "Int", A_Index - 1, "Ptr*", &pItem)
                            if !pItem
                                continue
                            try {
                                itemName := Trim(this.ReadUiaStringProp(pItem, 30005))
                                if RegExMatch(itemName, "i)^(复制网址|复制链接|Copy URL)(\s|$|\()|复制网址|Copy URL") {
                                    pInvoke := 0
                                    try ComCall(16, pItem, "Int", 10000, "Ptr*", &pInvoke)
                                    if (pInvoke) {
                                        try {
                                            ComCall(3, pInvoke)
                                            return true
                                        } finally {
                                            ObjRelease(pInvoke)
                                        }
                                    }
                                }
                            } finally {
                                ObjRelease(pItem)
                            }
                        }
                    } finally {
                        ObjRelease(pArr)
                    }
                } finally {
                    ObjRelease(pWinRoot)
                }
            }
        } finally {
            ObjRelease(pCondItem)
        }
        return false
    }

    static IsUiaElementVisibleOnScreen(pElem) {
        if (!pElem)
            return false

        ; 1. 检查 UIA_IsOffscreenPropertyId (30022)
        outVar := Buffer(24, 0)
        if (ComCall(10, pElem, "Int", 30022, "Ptr", outVar) == 0) {
            isOffscreen := false
            if (NumGet(outVar, 0, "UShort") == 11) { ; VT_BOOL
                isOffscreen := (NumGet(outVar, 8, "Short") != 0)
            }
            DllCall("OleAut32\VariantClear", "Ptr", outVar)
            if (isOffscreen)
                return false
        }

        ; 2. 检查 BoundingRectangle 宽高必须 > 5px (过滤折叠/零尺寸占位控件)
        rectBuf := Buffer(16, 0)
        if (ComCall(43, pElem, "Ptr", rectBuf) == 0) {
            rL := NumGet(rectBuf, 0, "Int")
            rT := NumGet(rectBuf, 4, "Int")
            rR := NumGet(rectBuf, 8, "Int")
            rB := NumGet(rectBuf, 12, "Int")
            if ((rR - rL) > 5 && (rB - rT) > 5)
                return true
        }
        return false
    }

    static FindUiaElementByClassName(uia, pRoot, clsName) {
        bstr := DllCall("OleAut32\SysAllocString", "WStr", clsName, "Ptr")
        if !bstr
            return 0

        pFound := 0
        try {
            varCls := Buffer(24, 0)
            NumPut("UShort", 8, varCls, 0) ; VT_BSTR
            NumPut("Ptr", bstr, varCls, 8)

            pCond := 0
            ComCall(23, uia, "Int", 30012, "Ptr", varCls, "Ptr*", &pCond) ; UIA_ClassNamePropertyId
            if (pCond) {
                try {
                    ComCall(5, pRoot, "Int", 4, "Ptr", pCond, "Ptr*", &pFound) ; FindFirst(Descendants)
                } finally {
                    ObjRelease(pCond)
                }
            }
        } finally {
            DllCall("OleAut32\SysFreeString", "Ptr", bstr)
        }
        return pFound
    }

    static ReadUiaStringProp(pElem, propId) {
        val := ""
        outVar := Buffer(24, 0)
        if (ComCall(10, pElem, "Int", propId, "Ptr", outVar) == 0) {
            try {
                if (NumGet(outVar, 0, "UShort") == 8) { ; VT_BSTR
                    bstr := NumGet(outVar, 8, "Ptr")
                    if (bstr) {
                        val := StrGet(bstr, "UTF-16")
                    }
                }
            } finally {
                DllCall("OleAut32\VariantClear", "Ptr", outVar)
            }
        }
        return val
    }

    ; --- 标准窗口地址栏无痕兜底读 URL (临时屏蔽 ClipboardWatcher，读完恢复原剪贴板) ---
    static ReadUrlViaAddressBarFallback(hwnd) {
        global g_IsManualShowing
        url := ""

        g_IsManualShowing := true
        SetTimer(() => (g_IsManualShowing := false), -750)

        oldClip := SysUtils.SafeGetClipboardAll()
        try {
            if (WinActive("A") != hwnd) {
                SysUtils.BringToTop(hwnd)
                WinWaitActive("ahk_id " . hwnd, , 0.6)
                Sleep(30)
            }

            SysUtils.SafeSetClipboard("")
            SendEvent("{Blind}{Ctrl Up}{Shift Up}{Alt Up}{LWin Up}{RWin Up}")
            Sleep(20)
            SendEvent("{Ctrl Down}l{Ctrl Up}")
            Sleep(65)
            SendEvent("{Ctrl Down}c{Ctrl Up}")

            if ClipWait(0.35, 1) {
                url := Trim(SysUtils.SafeGetClipboard(), " `t`r`n")
            }
            SendEvent("{Esc}")
            Sleep(20)
        } finally {
            SysUtils.SafeSetClipboard(oldClip)
        }
        return url
    }

    ; --- 校验目标 URL，拦截浏览器内置页面与非法协议 ---
    static ValidateTargetUrl(url, &errMsg) {
        errMsg := ""
        cleanUrl := Trim(url, " `t`r`n")
        if (cleanUrl == "") {
            errMsg := "🚫 已拦截：当前为空白页或无法读取网页地址"
            return false
        }

        if RegExMatch(cleanUrl, "i)^(chrome|chrome-extension|chrome-search|chrome-untrusted|devtools|edge|about|view-source|javascript|data|blob):") {
            errMsg := "🚫 已拦截：浏览器内置/特殊页面不支持转换"
            return false
        }

        if RegExMatch(cleanUrl, "i)^file://") {
            errMsg := "🚫 已拦截：本地文件页面不支持转换"
            return false
        }

        if !RegExMatch(cleanUrl, "i)^https?://") {
            errMsg := "🚫 已拦截：仅支持普通网页 (http/https) 转换"
            return false
        }

        return true
    }

    ; --- 采集原窗口完整槽位与布局快照 ---
    static CaptureWindowSlotState(hwnd) {
        minMax := 0
        wx := 0, wy := 0, ww := 0, wh := 0
        try minMax := WinGetMinMax("ahk_id " . hwnd)
        try WinGetPos(&wx, &wy, &ww, &wh, "ahk_id " . hwnd)

        mon := 1
        slotIdx := 0
        try mon := WindowTileManager.GetWindowMonitor(hwnd)
        try slotIdx := WindowTileManager.GetWindowSlotIndex(hwnd, mon)

        wasPinned := WindowTileManager.pinnedWindows.Has(hwnd)
        pinSnapshot := ""
        if (wasPinned) {
            p := WindowTileManager.pinnedWindows[hwnd]
            pinSnapshot := {
                mon: p.mon,
                slotIdx: p.slotIdx,
                slot: p.slot,
                w: p.HasOwnProp("w") ? p.w : ww,
                h: p.HasOwnProp("h") ? p.h : wh
            }
        }

        return {
            minMax: minMax,
            x: wx,
            y: wy,
            w: ww,
            h: wh,
            mon: mon,
            slotIdx: slotIdx,
            wasPinned: wasPinned,
            pin: pinSnapshot
        }
    }

    ; --- 采集当前全部 Chrome 顶层主窗口句柄 ---
    static GetAllChromeTopWindows() {
        winMap := Map()
        try {
            for hwnd in WinGetList("ahk_class Chrome_WidgetWin_1") {
                if !WinExist("ahk_id " . hwnd)
                    continue
                proc := ""
                try proc := StrLower(WinGetProcessName("ahk_id " . hwnd))
                if (proc == "chrome.exe") {
                    winMap[hwnd] := true
                }
            }
        }
        return winMap
    }

    ; --- 高频轮询锁定刚创建的新 Chrome 窗口并第一时间阻止 WindowTileManager 自动分屏改槽 ---
    static WaitAndClaimNewChromeWindow(existingWins, origHwnd, timeoutMs := 6000) {
        newHwnd := 0
        startTime := A_TickCount

        while (A_TickCount - startTime < timeoutMs) {
            curWins := this.GetAllChromeTopWindows()
            for hwnd, _ in curWins {
                if (!existingWins.Has(hwnd) && hwnd != origHwnd) {
                    WindowTileManager.processedHwnds[hwnd] := A_TickCount
                    WindowTileManager.suppressAutoResizeHwnd := hwnd
                    WindowTileManager.suppressAutoResizeUntil := A_TickCount + 3000

                    if !DllCall("User32\IsWindowVisible", "Ptr", hwnd)
                        continue

                    owner := DllCall("User32\GetWindow", "Ptr", hwnd, "UInt", 4, "Ptr")
                    if (owner != 0)
                        continue

                    w := 0, h := 0
                    try WinGetPos(,, &w, &h, "ahk_id " . hwnd)
                    if (w > 120 && h > 120) {
                        newHwnd := hwnd
                        break 2
                    }
                }
            }
            Sleep(15)
        }
        return newHwnd
    }

    ; --- 将新窗口精准定位至原窗口继承的显示器、槽位、最大化或置顶状态 ---
    static ApplyInheritedSlotState(newHwnd, origHwnd, state, isClosingOrig := false) {
        if (!newHwnd || !WinExist("ahk_id " . newHwnd))
            return

        WindowTileManager.processedHwnds[newHwnd] := A_TickCount
        WindowTileManager.suppressAutoResizeHwnd := newHwnd
        WindowTileManager.suppressAutoResizeUntil := A_TickCount + 3000

        if (state.wasPinned && IsObject(state.pin)) {
            if (WindowTileManager.pinnedWindows.Has(origHwnd)) {
                WindowTileManager.pinnedWindows.Delete(origHwnd)
                if WinExist("ahk_id " . origHwnd) {
                    try WinSetAlwaysOnTop(0, "ahk_id " . origHwnd)
                }
            }

            if (WinGetMinMax("ahk_id " . newHwnd) != 0)
                try WinRestore("ahk_id " . newHwnd)

            try WinMove(state.x, state.y, state.w, state.h, "ahk_id " . newHwnd)
            try WinSetAlwaysOnTop(1, "ahk_id " . newHwnd)

            actW := 0, actH := 0
            try WinGetPos(,, &actW, &actH, "ahk_id " . newHwnd)

            WindowTileManager.pinnedWindows[newHwnd] := {
                mon: state.pin.mon,
                slotIdx: state.pin.slotIdx,
                slot: state.pin.slot,
                time: A_TickCount,
                w: (actW > 0 ? actW : state.w),
                h: (actH > 0 ? actH : state.h),
                graceTime: A_TickCount + 1500
            }

            if (!isClosingOrig && origHwnd && WinExist("ahk_id " . origHwnd)) {
                try WindowTileManager.EvacuateSlot(state.pin.mon, state.pin.slotIdx, newHwnd)
            }
        } else if (state.minMax == 1) {
            if (WinGetMinMax("ahk_id " . newHwnd) == 1)
                try WinRestore("ahk_id " . newHwnd)

            try WinMove(state.x + 80, state.y + 80, Max(400, state.w - 160), Max(300, state.h - 160), "ahk_id " . newHwnd)
            Sleep(25)
            try WinMaximize("ahk_id " . newHwnd)
        } else {
            if (WinGetMinMax("ahk_id " . newHwnd) != 0)
                try WinRestore("ahk_id " . newHwnd)

            try WinMove(state.x, state.y, state.w, state.h, "ahk_id " . newHwnd)
        }

        if (state.mon > 0 && state.slotIdx > 0) {
            WindowTileManager.slotLastActiveTime[state.mon . "_" . state.slotIdx] := A_TickCount
        }

        SysUtils.BringToTop(newHwnd)
    }

    ; --- 延迟复检：防止 Chrome 首帧自绘时回写上次默认窗口坐标覆盖继承槽位 ---
    static ReassertInheritedSlotState(newHwnd, state) {
        if (!newHwnd || !WinExist("ahk_id " . newHwnd))
            return

        if (state.minMax == 1) {
            curMinMax := 0
            try curMinMax := WinGetMinMax("ahk_id " . newHwnd)
            if (curMinMax != 1) {
                try WinMove(state.x + 80, state.y + 80, Max(400, state.w - 160), Max(300, state.h - 160), "ahk_id " . newHwnd)
                Sleep(20)
                try WinMaximize("ahk_id " . newHwnd)
            }
        } else {
            cx := 0, cy := 0, cw := 0, ch := 0
            try WinGetPos(&cx, &cy, &cw, &ch, "ahk_id " . newHwnd)
            if (Abs(cx - state.x) > 8 || Abs(cy - state.y) > 8 || Abs(cw - state.w) > 8 || Abs(ch - state.h) > 8) {
                if (WinGetMinMax("ahk_id " . newHwnd) != 0)
                    try WinRestore("ahk_id " . newHwnd)
                try WinMove(state.x, state.y, state.w, state.h, "ahk_id " . newHwnd)
            }

            if (state.wasPinned && WindowTileManager.pinnedWindows.Has(newHwnd)) {
                actW := 0, actH := 0
                try WinGetPos(,, &actW, &actH, "ahk_id " . newHwnd)
                pData := WindowTileManager.pinnedWindows[newHwnd]
                if (actW > 0 && actH > 0) {
                    pData.w := actW
                    pData.h := actH
                }
                pData.graceTime := A_TickCount + 1000
            }
        }
        SysUtils.BringToTop(newHwnd)
    }
}

; 全局别名供 RadialCluster 悬浮图标 (pwa.png) 调用
TriggerToggleChromeAppMode(*) => PWAManager.ToggleChromeAppMode(true)
````

---

### 19. `Z-Modules\PcbSearch.ahk`

* **文件名**：`PcbSearch.ahk`
* **相对路径**：`Z-Modules\PcbSearch.ahk`
* **绝对路径**：`C:\Users\raymond\Desktop\Hotkey-R\Z-Modules\PcbSearch.ahk`
* **文件类型**：AutoHotkey 脚本 (`.ahk`)
* **代码行数**：114 行

````autohotkey
#Requires AutoHotkey v2.0
; ==============================================================================
; 文件: Z-Modules\PcbSearch.ahk
; 说明: TI 参考设计库 (pcb.png) 独立普通浏览器窗口搜索模块
;       统一使用无 famid 过滤的全品类搜索：#search?keyword={q}
; ==============================================================================

class PcbSearch {
    static isBusy := false

    ; --- 提取剪贴板 / 最近划词文本 (兼容多行收敛与图片剪贴板拦截) ---
    static ExtractSearchKeyword(&isImageOnly := false) {
        global g_LastCopiedText
        isImageOnly := false

        rawClip := SysUtils.SafeGetClipboard()
        trimmed := Trim(rawClip, " `t`r`n")

        if (trimmed == "") {
            if (DllCall("IsClipboardFormatAvailable", "UInt", 2)
             || DllCall("IsClipboardFormatAvailable", "UInt", 8)
             || DllCall("IsClipboardFormatAvailable", "UInt", 17)) {
                isImageOnly := true
                return ""
            }
            trimmed := Trim(g_LastCopiedText, " `t`r`n")
        }

        if (trimmed == "")
            return ""

        keyword := RegExReplace(trimmed, "[\r\n\t]+", " ")
        keyword := RegExReplace(keyword, "\s{2,}", " ")
        keyword := Trim(keyword, " ")

        if (StrLen(keyword) > 200)
            keyword := SubStr(keyword, 1, 200)

        return keyword
    }

    ; --- 解析用于普通网页窗口打开的浏览器可执行路径 (Chrome 优先，Edge 兜底) ---
    static ResolveBrowserExe() {
        global PATH_Chrome, PATH_Edge
        if (IsSet(PATH_Chrome) && PATH_Chrome != "" && FileExist(PATH_Chrome))
            return PATH_Chrome

        chromeCandidates := [
            EnvGet("LOCALAPPDATA") "\Google\Chrome\Application\chrome.exe",
            A_ProgramFiles "\Google\Chrome\Application\chrome.exe",
            EnvGet("ProgramFiles(x86)") "\Google\Chrome\Application\chrome.exe"
        ]
        for p in chromeCandidates {
            if (p != "" && FileExist(p))
                return p
        }

        if (IsSet(PATH_Edge) && PATH_Edge != "" && FileExist(PATH_Edge))
            return PATH_Edge

        return "chrome.exe"
    }

    ; --- 构建 TI 参考设计搜索 URL (UTF-8 URL 编码，无 famid 过滤) ---
    static BuildSearchUrl(keyword) {
        global URL_TiRefDesign, URL_TiRefDesignSearch
        encoded := SysUtils.UriEncode(keyword)

        if (IsSet(URL_TiRefDesignSearch) && URL_TiRefDesignSearch != "")
            return StrReplace(URL_TiRefDesignSearch, "{q}", encoded)

        baseUrl := (IsSet(URL_TiRefDesign) && URL_TiRefDesign != "")
            ? URL_TiRefDesign
            : "https://www.ti.com.cn/cn/reference-designs/index.html"
        return baseUrl . "#search?keyword=" . encoded
    }

    ; --- 主调度入口：始终使用普通浏览器新窗口 (--new-window，不加 --app) 打开 ---
    static Execute(*) {
        RadialCluster.HideAll()

        if (this.isBusy)
            return

        isImageOnly := false
        keyword := this.ExtractSearchKeyword(&isImageOnly)
        if (keyword == "") {
            SysUtils.ShowTip(isImageOnly ? "⚠️ 当前剪贴板为图片，无可用搜索文本" : "⚠️ 剪贴板中无有效搜索文本", 1500)
            return
        }

        this.isBusy := true
        try {
            targetUrl := this.BuildSearchUrl(keyword)
            browserExe := this.ResolveBrowserExe()

            try {
                Run('"' . browserExe . '" --new-window "' . targetUrl . '"')
                preview := (StrLen(keyword) > 28) ? (SubStr(keyword, 1, 28) . "…") : keyword
                SysUtils.ShowTip("🔧 TI 参考设计：" . preview, 1500)
            } catch as err {
                SysUtils.ShowTip("❌ 启动浏览器打开 TI 参考设计失败：" . err.Message, 2200)
            }
        } finally {
            this.isBusy := false
        }
    }
}

; ==============================================================================
;           【全局悬浮图标回调入口】
; ==============================================================================
TriggerPcbSearch(*)    => PcbSearch.Execute()
TriggerPcbSearchAll(*) => PcbSearch.Execute()  ; 兼容 RadialCluster.ahk 旧右键绑定，避免未改该文件时报错
````

---

### 20. `Z-Modules\PinnedClusterManager.ahk`

* **文件名**：`PinnedClusterManager.ahk`
* **相对路径**：`Z-Modules\PinnedClusterManager.ahk`
* **绝对路径**：`C:\Users\raymond\Desktop\Hotkey-R\Z-Modules\PinnedClusterManager.ahk`
* **文件类型**：AutoHotkey 脚本 (`.ahk`)
* **代码行数**：263 行

````autohotkey
#Requires AutoHotkey v2.0
; ==============================================================================
; 文件: Z-Modules\PinnedClusterManager.ahk
; 说明: 固定置顶悬浮图标窗口管理桥接引擎 (端口 127.0.0.1:15060)
; ==============================================================================

class PinnedClusterManager {
    static isBusy      := false
    static pollTimerFn := ""

    ; --- 初始化：注册 Win32 动作回调消息监听 ---
    static Init() {
        static msgAction := DllCall("User32\RegisterWindowMessage", "Str", "RAYMOND_PINNED_CLUSTER_ACTION", "UInt")
        if (msgAction) {
            OnMessage(msgAction, (*) => SetTimer(() => PinnedClusterManager.ProcessAction(), -1))
        }
        this.pollTimerFn := () => PinnedClusterManager.ProcessAction()
    }

    ; --- 检测当前是否已处于固定窗口展示状态 ---
    static IsPinnedVisible() {
        hwnd := WinExist("RaymondPinnedCluster")
        if (!hwnd)
            return false
        return DllCall("User32\IsWindowVisible", "Ptr", hwnd) ? true : false
    }

    ; --- 构建当前所有启用图标的 JSON 数组 ---
    static BuildItemsJson() {
        global g_CurrentScale
        RadialCluster.Init()
        scale := (IsSet(g_CurrentScale) && g_CurrentScale > 0) ? g_CurrentScale : 1.0

        hasPendingOriginal := RadialCluster.IsRecordOriginalPending()
        itemsJson := "["
        first := true

        for id, item in RadialCluster.items {
            if (id == "original" && !hasPendingOriginal)
                continue
            if (item.offY >= 230)
                continue

            iw := (item.customW > 0) ? item.customW : Round(44 * scale)
            ih := (item.customH > 0) ? item.customH : Round(44 * scale)
            ix := Round(item.offX * scale)
            iy := Round(item.offY * scale)
            if (item.isSpecialAlign && iw > 0) {
                ix -= iw
                iy -= (ih // 2)
            }

            if (!first)
                itemsJson .= ","
            first := false

            itemsJson .= '{'
                . '"id":"' . HttpHelper.EscapeJson(item.id) . '",'
                . '"title":"' . HttpHelper.EscapeJson(item.title) . '",'
                . '"icon_path":"' . HttpHelper.EscapeJson(item.iconPath) . '",'
                . '"x":' . ix . ','
                . '"y":' . iy . ','
                . '"w":' . iw . ','
                . '"h":' . ih . ','
                . '"fallback":"' . HttpHelper.EscapeJson(item.fallbackText) . '"'
                . '}'
        }
        itemsJson .= "]"
        return itemsJson
    }

    ; --- 已固定状态下：将固定窗口位移至鼠标附近并保证不溢出鼠标所在屏幕 ---
    static MoveToMouse() {
        global PORT_PinnedCluster, g_AnchorX, g_AnchorY

        SysUtils.CalcSafeAnchor()
        itemsJson := this.BuildItemsJson()
        payload := '{"anchor_x":' . g_AnchorX
            . ',"anchor_y":' . g_AnchorY
            . ',"ahk_hwnd":' . A_ScriptHwnd
            . ',"items":' . itemsJson . '}'

        port := IsSet(PORT_PinnedCluster) ? PORT_PinnedCluster : "15060"
        res := HttpHelper.PostJson("http://127.0.0.1:" . port . "/move", payload, false, 200)
        if (res != "" && InStr(res, "OK")) {
            this.StartFallbackPoll()
            return true
        }
        return false
    }

    ; --- 点击 padlock.png：将当前所有可见悬浮图标固定为置顶可拖拽透明窗口 ---
    static ShowFromRadialCluster(*) {
        global PORT_PinnedCluster, g_AnchorX, g_AnchorY, g_LastActiveTargetWin

        RadialCluster.Init()

        ; 记录触发前的有效前台窗口
        actHwnd := WinActive("A")
        if (actHwnd && WinExist("ahk_id " . actHwnd)) {
            tTitle := ""
            try tTitle := WinGetTitle("ahk_id " . actHwnd)
            if (tTitle != "RaymondPinnedCluster" && WinGetPID("ahk_id " . actHwnd) != ProcessExist()) {
                g_LastActiveTargetWin := actHwnd
            }
        }

        anchorX := g_AnchorX
        anchorY := g_AnchorY

        ; 立即隐藏临时 AHK 环形画布，无缝切换为 Python 独立置顶窗口
        RadialCluster.HideAll()

        itemsJson := this.BuildItemsJson()
        payload := '{"anchor_x":' . anchorX
            . ',"anchor_y":' . anchorY
            . ',"ahk_hwnd":' . A_ScriptHwnd
            . ',"toggle":true'
            . ',"items":' . itemsJson . '}'

        port := IsSet(PORT_PinnedCluster) ? PORT_PinnedCluster : "15060"
        res := HttpHelper.PostJson("http://127.0.0.1:" . port . "/show", payload, false, 250)
        if (res != "" && InStr(res, "OK")) {
            this.StartFallbackPoll()
            return
        }

        if this.EnsureServerRunning() {
            res2 := HttpHelper.PostJson("http://127.0.0.1:" . port . "/show", payload, false, 600)
            if (res2 != "" && InStr(res2, "OK")) {
                this.StartFallbackPoll()
                return
            }
        }

        SysUtils.ShowTip("⚠️ 固定悬浮窗口服务未响应 (端口 " . port . ")", -2000)
    }

    ; --- 隐藏固定窗口 ---
    static Hide(*) {
        global PORT_PinnedCluster
        port := IsSet(PORT_PinnedCluster) ? PORT_PinnedCluster : "15060"
        HttpHelper.PostJson("http://127.0.0.1:" . port . "/hide", "{}", false, 150)
    }

    ; --- 轻量兜底轮询 (固定窗口可见期间每 150ms 检查一次动作文件) ---
    static StartFallbackPoll() {
        if (this.pollTimerFn == "")
            this.pollTimerFn := () => PinnedClusterManager.ProcessAction()
        SetTimer(this.pollTimerFn, 150)
    }

    static StopFallbackPoll() {
        if (this.pollTimerFn != "")
            SetTimer(this.pollTimerFn, 0)
    }

    ; --- 执行 Python 固定面板传回的图标点击动作 (不关闭固定面板) ---
    static ProcessAction() {
        global g_LastActiveTargetWin

        if (!WinExist("RaymondPinnedCluster") && !FileExist(A_ScriptDir "\Z-Modules\pinned_action.json")) {
            this.StopFallbackPoll()
            return
        }

        if (this.isBusy)
            return

        actionFile := A_ScriptDir "\Z-Modules\pinned_action.json"
        if !FileExist(actionFile)
            return

        this.isBusy := true
        try {
            rawJson := ""
            try rawJson := FileRead(actionFile, "UTF-8")
            try FileDelete(actionFile)

            if (rawJson == "")
                return

            itemId := ""
            btnType := "left"
            if RegExMatch(rawJson, '"id"\s*:\s*"([^"]+)"', &mId)
                itemId := mId[1]
            if RegExMatch(rawJson, '"button"\s*:\s*"([^"]+)"', &mBtn)
                btnType := mBtn[1]

            if (itemId == "" || itemId == "padlock" || btnType == "unpin") {
                this.StopFallbackPoll()
                return
            }

            actHwnd := WinActive("A")
            if (actHwnd && WinExist("ahk_id " . actHwnd)) {
                tTitle := ""
                try tTitle := WinGetTitle("ahk_id " . actHwnd)
                if (tTitle != "RaymondPinnedCluster" && WinGetPID("ahk_id " . actHwnd) != ProcessExist()) {
                    g_LastActiveTargetWin := actHwnd
                }
            }

            RadialCluster.Init()
            if !RadialCluster.items.Has(itemId)
                return

            item := RadialCluster.items[itemId]
            fnToCall := (btnType == "right" && item.rAction != "") ? item.rAction : item.action
            if (fnToCall == "")
                return

            if (Type(fnToCall) == "String") {
                %fnToCall%()
            } else {
                (fnToCall)()
            }
        } finally {
            this.isBusy := false
        }
    }

    ; --- 确保本地 Python 固定悬浮窗微服务常驻运行 (127.0.0.1:15060) ---
    static EnsureServerRunning() {
        global PORT_PinnedCluster, APP_PinnedClusterServerPy
        port := IsSet(PORT_PinnedCluster) ? PORT_PinnedCluster : "15060"

        try {
            http := ComObject("WinHttp.WinHttpRequest.5.1")
            http.Open("GET", "http://127.0.0.1:" . port . "/ping", false)
            http.SetTimeouts(80, 80, 80, 120)
            http.Send()
            if (http.Status == 200)
                return true
        }

        serverScript := IsSet(APP_PinnedClusterServerPy) ? APP_PinnedClusterServerPy : (A_ScriptDir "\Z-Modules\pinned_cluster_server.py")
        if !FileExist(serverScript)
            return false

        SplitPath(serverScript,, &workDir)
        pywExe := SysUtils.ResolveValidPythonw(workDir)

        try {
            Run('"' pywExe '" "' serverScript '"', workDir, "Hide")
            Loop 18 {
                Sleep(100)
                try {
                    http := ComObject("WinHttp.WinHttpRequest.5.1")
                    http.Open("GET", "http://127.0.0.1:" . port . "/ping", false)
                    http.SetTimeouts(80, 80, 80, 120)
                    http.Send()
                    if (http.Status == 200)
                        return true
                }
            }
        }
        return false
    }
}

; --- 全局别名供 RadialCluster 悬浮图标 (padlock.png) 调用 ---
TriggerPinRadialCluster(*) => PinnedClusterManager.ShowFromRadialCluster()
````

---

### 21. `Z-Modules\PromptManager.ahk`

* **文件名**：`PromptManager.ahk`
* **相对路径**：`Z-Modules\PromptManager.ahk`
* **绝对路径**：`C:\Users\raymond\Desktop\Hotkey-R\Z-Modules\PromptManager.ahk`
* **文件类型**：AutoHotkey 脚本 (`.ahk`)
* **代码行数**：307 行

````autohotkey
#Requires AutoHotkey v2.0
; ==============================================================================
; 文件: Z-Modules\PromptManager.ahk
; 说明: 独立提示词管理器 AHK 桥接引擎 (服务自启、前景窗口锁定、自动粘贴与剪贴板保底)
; ==============================================================================

class PromptManager {
    static lastTargetHwnd   := 0
    static pollCount        := 0
    static isPasting        := false
    static pollTimerFn      := ""

    ; --- 初始化：注册 Win32 广播消息监听 ---
    static Init() {
        static msgPaste := DllCall("User32\RegisterWindowMessage", "Str", "RAYMOND_PROMPT_PASTE_TRIGGER", "UInt")
        if (msgPaste) {
            OnMessage(msgPaste, (wParam, lParam, msg, hwnd) => SetTimer(() => PromptManager.ProcessSelectedPrompt(wParam), -10))
        }
        this.pollTimerFn := () => PromptManager.PollSelectedPromptFile()
    }

    ; --- 呼出提示词管理器主面板 (` + d 或点击 prompt.png 悬浮图标) ---
    static Show(openSetting := false) {
        global PORT_PromptManager, g_LastActiveTargetWin
        RadialCluster.HideAll()

        port := IsSet(PORT_PromptManager) ? PORT_PromptManager : "15059"

        ; 1. 锁定触发前的目标前景窗口句柄，用于确认后自动回填粘贴
        actHwnd := WinExist("A")
        myPID := ProcessExist()
        if (actHwnd) {
            try {
                if (WinGetPID("ahk_id " . actHwnd) != myPID && !this.IsPromptServerWindow(actHwnd)) {
                    this.lastTargetHwnd := actHwnd
                }
            }
        }
        if (!this.lastTargetHwnd && IsSet(g_LastActiveTargetWin) && g_LastActiveTargetWin && WinExist("ahk_id " . g_LastActiveTargetWin)) {
            this.lastTargetHwnd := g_LastActiveTargetWin
        }

        ; 2. 获取鼠标当前屏幕物理坐标
        oldCoord := A_CoordModeMouse
        CoordMode("Mouse", "Screen")
        MouseGetPos(&mX, &mY)
        CoordMode("Mouse", oldCoord)

        ; 3. 清理残留的旧选择旗语文件并启动短时轮询兜底
        selFile := A_ScriptDir "\Z-Resources\prompts\selected_prompt.json"
        if FileExist(selFile) {
            try FileDelete(selFile)
        }
        this.StartFallbackPoll()

        endpoint := openSetting ? "/setting" : "/show"
        payload := '{"x": ' . mX . ', "y": ' . mY . ', "target_hwnd": ' . this.lastTargetHwnd . '}'

        DllCall("User32\AllowSetForegroundWindow", "Int", -1)
        res := HttpHelper.PostJson("http://127.0.0.1:" . port . endpoint, payload, false, 200)
        if (res != "" && InStr(res, "OK"))
            return

        if this.EnsureServerRunning() {
            res2 := HttpHelper.PostJson("http://127.0.0.1:" . port . endpoint, payload, false, 450)
            if (res2 != "" && InStr(res2, "OK"))
                return
        }

        SysUtils.ShowTip("⚠️ 提示词管理器服务未响应 (端口 " . port . ")", -2000)
    }

    ; --- 兜底轮询：面板打开期间每 120ms 检查一次 selected_prompt.json (最多持续 60 秒) ---
    static StartFallbackPoll() {
        this.pollCount := 0
        if (this.pollTimerFn == "")
            this.pollTimerFn := () => PromptManager.PollSelectedPromptFile()
        SetTimer(this.pollTimerFn, 120)
    }

    static StopFallbackPoll() {
        if (this.pollTimerFn != "")
            SetTimer(this.pollTimerFn, 0)
        this.pollCount := 0
    }

    static PollSelectedPromptFile() {
        this.pollCount++
        if (this.pollCount > 500) {
            this.StopFallbackPoll()
            return
        }
        selFile := A_ScriptDir "\Z-Resources\prompts\selected_prompt.json"
        if FileExist(selFile) {
            this.ProcessSelectedPrompt(this.lastTargetHwnd)
        }
    }

    ; --- 核心执行：读取选中的提示词 -> 写入剪贴板保底 -> 尝试原地自动粘贴 ---
    static ProcessSelectedPrompt(wParamHwnd := 0) {
        if (this.isPasting)
            return

        selFile := A_ScriptDir "\Z-Resources\prompts\selected_prompt.json"
        if !FileExist(selFile)
            return

        this.isPasting := true
        this.StopFallbackPoll()

        try {
            rawJson := ""
            try rawJson := FileRead(selFile, "UTF-8")
            try FileDelete(selFile)

            if (rawJson == "")
                return

            parsed := this.ParseSelectionJson(rawJson)
            content := parsed.content
            title   := parsed.title
            targetHwnd := (parsed.targetHwnd > 0) ? parsed.targetHwnd : (wParamHwnd > 0 ? wParamHwnd : this.lastTargetHwnd)

            if (content == "")
                return

            ; 1. 强制将提示词写入系统剪贴板并保留（即使后续粘贴失败，用户也可直接 Ctrl+V 粘贴）
            clipOk := SysUtils.SafeSetClipboard(content)
            if (clipOk) {
                ClipWait(0.4, 1)
            }

            ; 2. 校验目标窗口是否适合接收自动粘贴
            if (!this.IsValidPasteTarget(targetHwnd)) {
                SysUtils.ShowTip("📋 已复制到剪贴板（可直接 Ctrl+V 粘贴）：" . title, 2200)
                return
            }

            ; 3. 激活目标窗口并校验是否成功获得焦点
            SysUtils.BringToTop(targetHwnd)
            if !WinWaitActive("ahk_id " . targetHwnd, , 0.6) {
                SysUtils.ShowTip("📋 未聚焦目标窗口，已保存至剪贴板（可直接 Ctrl+V）：" . title, 2400)
                return
            }

            ; 针对 Electron / 浏览器 / 现代编辑器给予充足焦点稳定缓冲
            procName := ""
            try procName := StrLower(WinGetProcessName("ahk_id " . targetHwnd))
            if (procName == "chrome.exe" || procName == "msedge.exe" || procName == "firefox.exe"
             || procName == "code.exe" || procName == "cursor.exe" || procName == "windsurf.exe"
             || procName == "marktext.exe" || procName == "obsidian.exe" || procName == "antigravity.exe") {
                Sleep(85)
            } else {
                Sleep(40)
            }

            ; 4. 释放可能粘滞的修饰键并执行粘贴
            oldDelay := A_KeyDelay
            oldDur   := A_KeyDuration
            SetKeyDelay(25, 25)
            try {
                SendEvent("{Blind}{Ctrl Up}{Shift Up}{Alt Up}{LWin Up}{RWin Up}")
                Sleep(20)
                SendEvent("{Ctrl Down}v{Ctrl Up}")
            } finally {
                SetKeyDelay(oldDelay, oldDur)
            }

            ; 5. 保留剪贴板内容不覆盖，提示用户已粘贴且剪贴板可用
            SysUtils.ShowTip("✅ 已插入提示词（剪贴板已同步保留）：" . title, 1800)
        } finally {
            this.isPasting := false
        }
    }

    ; --- 解析 selected_prompt.json ---
    static ParseSelectionJson(rawJson) {
        res := { title: "", content: "", targetHwnd: 0 }

        try {
            html := ComObject("htmlfile")
            html.write("<meta http-equiv='X-UA-Compatible' content='IE=edge'>")
            obj := html.parentWindow.JSON.parse(rawJson)
            res.title := String(obj.title)
            res.content := String(obj.content)
            res.targetHwnd := Integer(obj.target_hwnd)
            if (res.content != "")
                return res
        }

        ; 兜底正则解析
        if RegExMatch(rawJson, 's)"title"\s*:\s*"(.*?)(?<!\\)"', &mT)
            res.title := this.UnescapeJsonStr(mT[1])
        if RegExMatch(rawJson, 's)"content"\s*:\s*"(.*?)(?<!\\)"', &mC)
            res.content := this.UnescapeJsonStr(mC[1])
        if RegExMatch(rawJson, '"target_hwnd"\s*:\s*(\d+)', &mH)
            res.targetHwnd := Integer(mH[1])

        return res
    }

    static UnescapeJsonStr(str) {
        str := StrReplace(str, "\r\n", "`r`n")
        str := StrReplace(str, "\n", "`n")
        str := StrReplace(str, "\r", "`r")
        str := StrReplace(str, "\t", "`t")
        str := StrReplace(str, '\"', '"')
        str := StrReplace(str, "\\", "\")
        return str
    }

    ; --- 校验目标窗口是否可接受自动粘贴 ---
    static IsValidPasteTarget(hwnd) {
        if (!hwnd || !WinExist("ahk_id " . hwnd))
            return false

        myPID := ProcessExist()
        try {
            if (WinGetPID("ahk_id " . hwnd) == myPID)
                return false
        } catch {
            return false
        }

        if (this.IsPromptServerWindow(hwnd))
            return false

        if !DllCall("User32\IsWindowVisible", "Ptr", hwnd)
            return false

        minMax := 0
        try minMax := WinGetMinMax("ahk_id " . hwnd)
        catch
            return false
        if (minMax == -1)
            return false

        cls := ""
        try cls := WinGetClass("ahk_id " . hwnd)
        static invalidClasses := Map(
            "Progman", true,
            "WorkerW", true,
            "Shell_TrayWnd", true,
            "Shell_SecondaryTrayWnd", true,
            "Windows.UI.Core.CoreWindow", true,
            "XamlExplorerHostIslandWindow", true,
            "MultitaskingViewFrame", true,
            "CabinetWClass", true,
            "ExploreWClass", true
        )
        if invalidClasses.Has(cls)
            return false

        return true
    }

    static IsPromptServerWindow(hwnd) {
        try {
            title := WinGetTitle("ahk_id " . hwnd)
            if InStr(title, "prompt_server")
                return true
        }
        return false
    }

    ; --- 确保本地 Python 提示词服务常驻运行 (127.0.0.1:15059) ---
    static EnsureServerRunning() {
        global PORT_PromptManager, APP_PromptServerPy
        port := IsSet(PORT_PromptManager) ? PORT_PromptManager : "15059"

        try {
            http := ComObject("WinHttp.WinHttpRequest.5.1")
            http.Open("GET", "http://127.0.0.1:" . port . "/ping", false)
            http.SetTimeouts(80, 80, 80, 120)
            http.Send()
            if (http.Status == 200)
                return true
        }

        serverScript := IsSet(APP_PromptServerPy) ? APP_PromptServerPy : (A_ScriptDir "\Z-Python\AI\prompt-manager\prompt_server.py")
        if !FileExist(serverScript)
            return false

        SplitPath(serverScript,, &workDir)
        pywExe := SysUtils.ResolveValidPythonw(workDir)

        try {
            Run('"' pywExe '" "' serverScript '"', workDir, "Hide")
            Loop 18 {
                Sleep(100)
                try {
                    http := ComObject("WinHttp.WinHttpRequest.5.1")
                    http.Open("GET", "http://127.0.0.1:" . port . "/ping", false)
                    http.SetTimeouts(80, 80, 80, 120)
                    http.Send()
                    if (http.Status == 200)
                        return true
                }
            }
        }
        return false
    }
}

; --- 全局别名供 RadialCluster 悬浮图标左键/右键调用 ---
TriggerPromptManager(*)     => PromptManager.Show(false)
OpenPromptManagerSetting(*) => PromptManager.Show(true)
````

---

### 22. `Z-Modules\SemiconductorSearch.ahk`

* **文件名**：`SemiconductorSearch.ahk`
* **相对路径**：`Z-Modules\SemiconductorSearch.ahk`
* **绝对路径**：`C:\Users\raymond\Desktop\Hotkey-R\Z-Modules\SemiconductorSearch.ahk`
* **文件类型**：AutoHotkey 脚本 (`.ahk`)
* **代码行数**：100 行

````autohotkey
#Requires AutoHotkey v2.0
; ==============================================================================
; 文件: Z-Modules\SemiconductorSearch.ahk
; 说明: 硬件工程师专属元器件与芯片资料多站点普通窗口聚合搜索 (半岛小芯 + 立创商城)
; ==============================================================================

class SemiconductorSearch {
    ; --- 返回需要在一个普通浏览器窗口中同时打开的硬件资料站点列表 ---
    ; {q} 会被替换为 URL 编码后的剪贴板关键词；剪贴板为空时自动打开 homeUrl
    static GetSites() {
        global URL_Semiee, URL_Szlcsc
        semieeHome := (IsSet(URL_Semiee) && URL_Semiee != "") ? URL_Semiee : "https://www.semiee.com/"
        szlcscHome := (IsSet(URL_Szlcsc) && URL_Szlcsc != "") ? URL_Szlcsc : "https://www.szlcsc.com/"

        return [
            {
                name: "半岛小芯",
                searchUrl: "https://www.semiee.com/search?searchModel={q}",
                homeUrl: semieeHome
            },
            {
                name: "立创商城",
                searchUrl: "https://so.szlcsc.com/global.html?k={q}",
                homeUrl: szlcscHome
            }
        ]
    }

    ; --- 获取并清洗剪贴板搜索关键词 ---
    static GetSearchQuery() {
        global g_LastCopiedText
        rawText := Trim(SysUtils.SafeGetClipboard(), " `t`r`n")
        if (rawText == "" && IsSet(g_LastCopiedText) && g_LastCopiedText != "") {
            rawText := Trim(g_LastCopiedText, " `t`r`n")
        }
        ; 将多行换行与连续空白归一化为单个空格，避免型号换行导致 URL 异常
        cleanText := RegExReplace(rawText, "\s+", " ")
        return Trim(cleanText)
    }

    ; --- 解析普通桌面浏览器可执行文件路径 ---
    static ResolveBrowserExe() {
        global PATH_Chrome, PATH_Edge
        if (IsSet(PATH_Chrome) && PATH_Chrome != "" && FileExist(PATH_Chrome))
            return PATH_Chrome

        candidates := [
            EnvGet("LOCALAPPDATA") "\Google\Chrome\Application\chrome.exe",
            EnvGet("ProgramFiles") "\Google\Chrome\Application\chrome.exe",
            EnvGet("ProgramFiles(x86)") "\Google\Chrome\Application\chrome.exe",
            (IsSet(PATH_Edge) ? PATH_Edge : ""),
            EnvGet("ProgramFiles(x86)") "\Microsoft\Edge\Application\msedge.exe",
            EnvGet("ProgramFiles") "\Microsoft\Edge\Application\msedge.exe"
        ]
        for p in candidates {
            if (p != "" && FileExist(p))
                return p
        }
        return ""
    }

    ; --- 在单个普通浏览器窗口中打开全部配置网页并执行搜索 ---
    static SearchFromClipboard(*) {
        RadialCluster.HideAll()

        browserExe := this.ResolveBrowserExe()
        if (browserExe == "") {
            SysUtils.ShowTip("❌ 未找到可用的 Chrome / Edge 浏览器", -2200)
            return
        }

        query := this.GetSearchQuery()
        encodedQuery := (query != "") ? SysUtils.UriEncode(query) : ""

        urlArgs := ""
        for site in this.GetSites() {
            targetUrl := (encodedQuery != "")
                ? StrReplace(site.searchUrl, "{q}", encodedQuery)
                : site.homeUrl
            urlArgs .= ' "' . targetUrl . '"'
        }

        newWinFlag := InStr(browserExe, "firefox.exe") ? "-new-window" : "--new-window"

        try {
            Run('"' . browserExe . '" ' . newWinFlag . urlArgs)
            if (query != "") {
                preview := (StrLen(query) > 28) ? (SubStr(query, 1, 28) . "...") : query
                SysUtils.ShowTip("🔌 硬件资料检索：" . preview, 1600)
            } else {
                SysUtils.ShowTip("🔌 已打开半岛小芯 & 立创商城首页", 1600)
            }
        } catch as err {
            SysUtils.ShowTip("❌ 打开硬件检索窗口失败：" . err.Message, -2200)
        }
    }
}

; 供 RadialCluster 与 PinnedClusterManager 调用的全局触发入口
TriggerSemiconductorSearch(*) => SemiconductorSearch.SearchFromClipboard()
````

---

### 23. `Z-Modules\SiteSearch.ahk`

* **文件名**：`SiteSearch.ahk`
* **相对路径**：`Z-Modules\SiteSearch.ahk`
* **绝对路径**：`C:\Users\raymond\Desktop\Hotkey-R\Z-Modules\SiteSearch.ahk`
* **文件类型**：AutoHotkey 脚本 (`.ahk`)
* **代码行数**：2262 行

````autohotkey
#Requires AutoHotkey v2.0
; ==============================================================================
; 文件: Z-Modules\SiteSearch.ahk
; 说明: Gemini 与 ChatGPT 自动投递、全网多平台搜索调度、电商聚合比价、前后缀管理器与本地 Everything/AnyTXT
; 升级: Google Lens 统一采用方案 C (每次新建带标签页的独立 Chrome 窗口 --new-window + 精准 HWND 差集锁定)
; ==============================================================================

RecordGeminiHistory(promptContent) {
    global PATH_GeminiHistory
    if (promptContent == "")
        return
    try {
        timeStr := FormatTime(A_Now, "yyyy-MM-dd HH:mm:ss")
        sep := "================================================================================`n"
        logEntry := sep "[" timeStr "]`n" promptContent "`n`n"
        FileAppend(logEntry, PATH_GeminiHistory, "UTF-8")
    }
}

CheckBookUrlHotReload() {
    global PATH_UrlReloadFlag, URL_ZLibrary, URL_Anna, SITE_CONFIGS
    flagPath := IsSet(PATH_UrlReloadFlag) ? PATH_UrlReloadFlag : (A_ScriptDir "\Z-Config\url_reload.flag")
    if !FileExist(flagPath)
        return

    content := ""
    try content := FileRead(flagPath, "UTF-8")
    try FileDelete(flagPath)

    updatedMsgs := []
    Loop Parse, content, "`n", "`r" {
        line := Trim(A_LoopField, " `t`r`n")
        if (line == "")
            continue
        sepPos := InStr(line, "=")
        if (!sepPos)
            continue
        key := StrLower(Trim(SubStr(line, 1, sepPos - 1)))
        val := Trim(SubStr(line, sepPos + 1))
        if (val == "")
            continue

        cleanRoot := RTrim(val, "/") . "/"
        if (key == "zlibrary") {
            URL_ZLibrary := cleanRoot
            if (SITE_CONFIGS.Has("zlibrary")) {
                SITE_CONFIGS["zlibrary"].url := RTrim(cleanRoot, "/") . "/s/{q}"
            }
            updatedMsgs.Push("Z-Library -> " . cleanRoot)
        } else if (key == "anna") {
            URL_Anna := cleanRoot
            if (SITE_CONFIGS.Has("anna")) {
                SITE_CONFIGS["anna"].url := RTrim(cleanRoot, "/") . "/search?q={q}"
            }
            updatedMsgs.Push("WeLib -> " . cleanRoot)
        }
    }

    if (updatedMsgs.Length > 0) {
        tipText := "🔄 AHK 网址已热更新生效："
        for msg in updatedMsgs {
            tipText .= "`n" . msg
        }
        SysUtils.ShowTip(tipText, 2400)
    }
}

CheckGeminiTriggerFlag() {
    global SITE_CONFIGS, g_LastCopiedText, g_IsTextReady

    ; 优先检测 Python 面板触发的 Z-Library / Anna(WeLib) 网址热同步旗语
    CheckBookUrlHotReload()

    for siteKey, cfg in SITE_CONFIGS {
        flagPath := A_ScriptDir "\Z-Python\search-info\search-add-suffix\" cfg.dir "\trigger_prompt.flag"
        
        if FileExist(flagPath) {
            try FileDelete(flagPath)

            clipText := Trim(SysUtils.SafeGetClipboard(), " `t`r`n")
            if (clipText != "") {
                g_LastCopiedText := clipText
                g_IsTextReady    := true
            }

            targetText := Trim(g_LastCopiedText != "" ? g_LastCopiedText : SysUtils.SafeGetClipboard(), " `t`r`n")
            if (targetText == "") {
                SysUtils.ShowTip("✅ 已设为激活状态（剪贴板为空，未触发跳转）", 1500)
                return
            }

            switch siteKey {
                case "gemini":
                    TriggerPromptUpload()
                case "edge":
                    TriggerEdgeSearch()
                case "firefox":
                    TriggerFirefoxSearch()
                case "quick-all":
                    TriggerQuickAllSearch()
                case "shopping":
                    TriggerShoppingSearch()
                case "zlibrary":
                    TriggerZLibrarySearch()
                case "anna":
                    TriggerAnnaSearch()
                default:
                    ExecuteSiteSearch(siteKey)
            }
            break
        }
    }
}

TriggerPromptUploadFromClipboard(*) {
    global g_LastCopiedText, g_IsTextReady
    clipText := Trim(SysUtils.SafeGetClipboard(), " `t`r`n")
    if (clipText != "") {
        g_LastCopiedText := clipText
        g_IsTextReady    := true
    }
    TriggerPromptUpload()
}

TriggerPromptUpload(*) {
    global g_LastCopiedText, g_SavedImageClip, g_LastImageCopyTime, PATH_ActivePrompt, PATH_Chrome
    RadialCluster.HideAll()
    
    srcText := (g_LastCopiedText != "") ? g_LastCopiedText : SysUtils.SafeGetClipboard()
    template := (FileExist(PATH_ActivePrompt)) ? FileRead(PATH_ActivePrompt, "UTF-8") : "{text}"
    finalText := Trim(StrReplace(template, "{text}", srcText), " `t`r`n")
    
    if (finalText != "") {
        RecordGeminiHistory(finalText)
    }
    
    existingWins := Map()
    try {
        for hwnd in WinGetList("Gemini")
            existingWins[hwnd] := true
    }
    
    Run('"' PATH_Chrome '" --new-window --app="https://gemini.google.com/app"')
    
    newHwnd := 0
    startTime := A_TickCount
    while (A_TickCount - startTime < 10000) {
        try {
            for hwnd in WinGetList("Gemini") {
                if !existingWins.Has(hwnd) {
                    newHwnd := hwnd
                    break 2  
                }
            }
        }
        Sleep(150)
    }
    
    if (newHwnd) {
        WinActivate("ahk_id " newHwnd)
        WinWaitActive("ahk_id " newHwnd, , 3)
        Sleep(2500) 
        
        Loop 3 {
            WinActivate("ahk_id " newHwnd) 
            Send("{Esc}")
            Sleep(100)
            Send("gi")
            Sleep(400)
        }
        
        oldClip := SysUtils.SafeGetClipboardAll()
        hasImg  := (g_LastImageCopyTime > 0 && (A_TickCount - g_LastImageCopyTime) < 8000)
        
        if (hasImg && g_SavedImageClip != "") {
            SysUtils.SafeSetClipboard(g_SavedImageClip)
            if ClipWait(1, 1) {
                Sleep(100)
                Send("^v")
                Sleep(2000) 
            }
        }
        
        if (finalText != "") {
            SysUtils.SafeSetClipboard(finalText)
            if ClipWait(1) {
                Sleep(100)
                Send("^v")
                Sleep(800) 
            }
        }
        
        Sleep(300)
        SysUtils.SafeSetClipboard(oldClip)
    } else {
        SysUtils.ShowTip("打开 Gemini 新窗口超时，请重试。", 2000)
    }
}

TriggerUpload(*) {
    global g_IsImageReady, g_IsTextReady, g_SavedImageClip, g_LastImageCopyTime, g_LastCopiedText, URL_Gemini, PATH_Chrome
    RadialCluster.HideAll()
    g_IsImageReady := false
    g_IsTextReady  := false
    
    try {
        SendEvent("{Blind}{Ctrl Up}{Shift Up}{Alt Up}{LWin Up}{RWin Up}")
        Sleep(30)

        oldMode := A_TitleMatchMode
        SetTitleMatchMode(2)
        targetTitle := "Gemini"
        
        if WinActive(targetTitle) {
            if !IsGeminiInputFocused() {
                Send("gi")
                Sleep(150)
                Send("^{End}")
                Sleep(60)
            }
        } else if WinExist(targetTitle) {
            WinActivate(targetTitle)
            WinWaitActive(targetTitle, , 2)
            Sleep(100)
            if !IsGeminiInputFocused() {
                Send("gi")
                Sleep(150)
                Send("^{End}")
                Sleep(60)
            }
        } else {
            browserExe := (PATH_Chrome != "" && FileExist(PATH_Chrome)) ? ('"' PATH_Chrome '"') : "chrome.exe"
            Run(browserExe ' --app="' URL_Gemini '"')
            if WinWait(targetTitle, , 6) {
                WinActivate(targetTitle)
                WinWaitActive(targetTitle, , 2)
                Sleep(2000)
                Send("{Esc}")
                Sleep(60)
                Send("gi")
                Sleep(300)
            } else {
                Sleep(1000)
            }
        }
        SetTitleMatchMode(oldMode)

        hasRecentImg := (IsSet(g_SavedImageClip) && g_SavedImageClip != "" && (g_LastImageCopyTime > 0 && (A_TickCount - g_LastImageCopyTime < 8000)))
        if (hasRecentImg) {
            SysUtils.SafeSetClipboard(g_SavedImageClip)
            ClipWait(0.5, 1)
            Sleep(80)
        } else if (SysUtils.SafeGetClipboard() == "" && IsSet(g_LastCopiedText) && g_LastCopiedText != "") {
            SysUtils.SafeSetClipboard(g_LastCopiedText)
            ClipWait(0.5, 1)
            Sleep(50)
        }

        SendEvent("{Blind}{Ctrl Down}v{Ctrl Up}")
        Sleep(200)

    } catch as err {
        MsgBox("无法启动或投递至 Gemini：`n" . err.Message, "启动错误")
    }
}

IsGeminiInputFocused() {
    try {
        uia := ComObject("{ff48dba4-60ef-4201-aa87-54103eef594e}", "{30cbe57d-d9d0-452a-ab13-7ac5ac4825ee}")
        if !uia
            return false

        pElem := 0
        ComCall(8, uia, "Ptr*", &pElem)
        if !pElem
            return false

        try {
            ctrlType := 0
            if (ComCall(21, pElem, "Int*", &ctrlType) == 0 && ctrlType == 50004)
                return true
        } finally {
            ObjRelease(pElem)
        }
    }
    return false
}

TriggerUploadNewWindow(customText := "", autoSend := false) {
    global g_LastCopiedText, g_SavedImageClip, g_LastImageCopyTime, g_IsImageReady, g_IsTextReady, URL_Gemini, PATH_Chrome
    RadialCluster.HideAll()
    g_IsImageReady := false
    g_IsTextReady  := false

    srcText := (customText != "") ? customText : ((g_LastCopiedText != "") ? g_LastCopiedText : SysUtils.SafeGetClipboard())
    hasImg  := (customText == "") && ((g_LastImageCopyTime > 0 && (A_TickCount - g_LastImageCopyTime) < 8000 && g_SavedImageClip != "")
            || DllCall("IsClipboardFormatAvailable", "UInt", 2)
            || DllCall("IsClipboardFormatAvailable", "UInt", 8)
            || DllCall("IsClipboardFormatAvailable", "UInt", 17)
            || DllCall("IsClipboardFormatAvailable", "UInt", 15))

    if (hasImg && customText == "")
        srcText := ""

    if (srcText == "" && !hasImg && SysUtils.SafeGetClipboard() == "") {
        SysUtils.ShowTip("⚠️ 剪贴板中无有效内容", 1500)
        return
    }

    existingWins := Map()
    try {
        for hwnd in WinGetList("Gemini")
            existingWins[hwnd] := true
    }

    browserExe := FileExist(PATH_Chrome) ? ('"' PATH_Chrome '"') : "chrome.exe"
    try {
        Run(browserExe ' --new-window --app="' URL_Gemini '"')
    } catch as err {
        MsgBox("无法启动 Gemini，请检查路径。`n" . URL_Gemini, "启动错误")
        return
    }

    newHwnd := 0
    startTime := A_TickCount
    while (A_TickCount - startTime < 10000) {
        try {
            for hwnd in WinGetList("Gemini") {
                if !existingWins.Has(hwnd) {
                    newHwnd := hwnd
                    break 2
                }
            }
        }
        Sleep(150)
    }

    if (newHwnd) {
        WinActivate("ahk_id " newHwnd)
        WinWaitActive("ahk_id " newHwnd, , 3)
        Sleep(2500)

        Loop 3 {
            WinActivate("ahk_id " newHwnd)
            Send("{Esc}")
            Sleep(100)
            Send("gi")
            Sleep(400)
        }

        oldClip := SysUtils.SafeGetClipboardAll()

        if (hasImg) {
            if (g_SavedImageClip != "") {
                SysUtils.SafeSetClipboard(g_SavedImageClip)
            }
            if ClipWait(1, 1) {
                Sleep(100)
                Send("^v")
                Sleep(2000)
            }
        }

        if (srcText != "") {
            SysUtils.SafeSetClipboard(srcText)
            if ClipWait(1) {
                Sleep(100)
                Send("^v")
                Sleep(800)
            }
        } else if (!hasImg && SysUtils.SafeGetClipboard() != "") {
            Send("^v")
            Sleep(400)
        }

        if (autoSend) {
            SendEvent("{Ctrl down}{Enter}{Ctrl up}")
            Sleep(400)
        }

        SysUtils.SafeSetClipboard(oldClip)
    } else {
        SysUtils.ShowTip("打开 Gemini 新窗口超时，请重试。", 2000)
    }
}

; ==============================================================================
;   【Claude (cladue.png) 悬浮图标：完全复刻 Gemini 左键当前窗口 / 右键新窗口投递】
; ==============================================================================

TriggerClaudeUpload(*) {
    global g_IsImageReady, g_IsTextReady, g_SavedImageClip, g_LastImageCopyTime, g_LastCopiedText, URL_Claude, PATH_Chrome
    RadialCluster.HideAll()
    g_IsImageReady := false
    g_IsTextReady  := false
    
    try {
        SendEvent("{Blind}{Ctrl Up}{Shift Up}{Alt Up}{LWin Up}{RWin Up}")
        Sleep(30)

        oldMode := A_TitleMatchMode
        SetTitleMatchMode(2)
        targetTitle := "Claude"
        
        if WinActive(targetTitle) {
            if !IsGeminiInputFocused() {
                Send("gi")
                Sleep(150)
                Send("^{End}")
                Sleep(60)
            }
        } else if WinExist(targetTitle) {
            WinActivate(targetTitle)
            WinWaitActive(targetTitle, , 2)
            Sleep(100)
            if !IsGeminiInputFocused() {
                Send("gi")
                Sleep(150)
                Send("^{End}")
                Sleep(60)
            }
        } else {
            browserExe := (PATH_Chrome != "" && FileExist(PATH_Chrome)) ? ('"' PATH_Chrome '"') : "chrome.exe"
            Run(browserExe ' --app="' URL_Claude '"')
            if WinWait(targetTitle, , 6) {
                WinActivate(targetTitle)
                WinWaitActive(targetTitle, , 2)
                Sleep(2000)
                Send("{Esc}")
                Sleep(60)
                Send("gi")
                Sleep(300)
            } else {
                Sleep(1000)
            }
        }
        SetTitleMatchMode(oldMode)

        hasRecentImg := (IsSet(g_SavedImageClip) && g_SavedImageClip != "" && (g_LastImageCopyTime > 0 && (A_TickCount - g_LastImageCopyTime < 8000)))
        if (hasRecentImg) {
            SysUtils.SafeSetClipboard(g_SavedImageClip)
            ClipWait(0.5, 1)
            Sleep(80)
        } else if (SysUtils.SafeGetClipboard() == "" && IsSet(g_LastCopiedText) && g_LastCopiedText != "") {
            SysUtils.SafeSetClipboard(g_LastCopiedText)
            ClipWait(0.5, 1)
            Sleep(50)
        }

        SendEvent("{Blind}{Ctrl Down}v{Ctrl Up}")
        Sleep(200)

    } catch as err {
        MsgBox("无法启动或投递至 Claude：`n" . err.Message, "启动错误")
    }
}

TriggerClaudeUploadNewWindow(customText := "", autoSend := false) {
    global g_LastCopiedText, g_SavedImageClip, g_LastImageCopyTime, g_IsImageReady, g_IsTextReady, URL_Claude, PATH_Chrome
    RadialCluster.HideAll()
    g_IsImageReady := false
    g_IsTextReady  := false

    srcText := (customText != "") ? customText : ((g_LastCopiedText != "") ? g_LastCopiedText : SysUtils.SafeGetClipboard())
    hasImg  := (customText == "") && ((g_LastImageCopyTime > 0 && (A_TickCount - g_LastImageCopyTime) < 8000 && g_SavedImageClip != "")
            || DllCall("IsClipboardFormatAvailable", "UInt", 2)
            || DllCall("IsClipboardFormatAvailable", "UInt", 8)
            || DllCall("IsClipboardFormatAvailable", "UInt", 17)
            || DllCall("IsClipboardFormatAvailable", "UInt", 15))

    if (hasImg && customText == "")
        srcText := ""

    if (srcText == "" && !hasImg && SysUtils.SafeGetClipboard() == "") {
        SysUtils.ShowTip("⚠️ 剪贴板中无有效内容", 1500)
        return
    }

    existingWins := Map()
    try {
        for hwnd in WinGetList("Claude")
            existingWins[hwnd] := true
    }

    browserExe := FileExist(PATH_Chrome) ? ('"' PATH_Chrome '"') : "chrome.exe"
    try {
        Run(browserExe ' --new-window --app="' URL_Claude '"')
    } catch as err {
        MsgBox("无法启动 Claude，请检查路径。`n" . URL_Claude, "启动错误")
        return
    }

    newHwnd := 0
    startTime := A_TickCount
    while (A_TickCount - startTime < 10000) {
        try {
            for hwnd in WinGetList("Claude") {
                if !existingWins.Has(hwnd) {
                    newHwnd := hwnd
                    break 2
                }
            }
        }
        Sleep(150)
    }

    if (newHwnd) {
        WinActivate("ahk_id " newHwnd)
        WinWaitActive("ahk_id " newHwnd, , 3)
        Sleep(2500)

        Loop 3 {
            WinActivate("ahk_id " newHwnd)
            Send("{Esc}")
            Sleep(100)
            Send("gi")
            Sleep(400)
        }

        oldClip := SysUtils.SafeGetClipboardAll()

        if (hasImg) {
            if (g_SavedImageClip != "") {
                SysUtils.SafeSetClipboard(g_SavedImageClip)
            }
            if ClipWait(1, 1) {
                Sleep(100)
                Send("^v")
                Sleep(2000)
            }
        }

        if (srcText != "") {
            SysUtils.SafeSetClipboard(srcText)
            if ClipWait(1) {
                Sleep(100)
                Send("^v")
                Sleep(800)
            }
        } else if (!hasImg && SysUtils.SafeGetClipboard() != "") {
            Send("^v")
            Sleep(400)
        }

        if (autoSend) {
            SendEvent("{Ctrl down}{Enter}{Ctrl up}")
            Sleep(400)
        }

        SysUtils.SafeSetClipboard(oldClip)
    } else {
        SysUtils.ShowTip("打开 Claude 新窗口超时，请重试。", 2000)
    }
}

; ==============================================================================
;   【ChatGPT (OpenAI) 悬浮图标左键当前窗口投递 / 右键普通新对话投递】
; ==============================================================================

FindChatGPTWindow() {
    oldMode := A_TitleMatchMode
    SetTitleMatchMode(2)
    try {
        ; 1. 优先匹配标题包含 "ChatGPT" 的浏览器窗口
        for hwnd in WinGetList("ChatGPT") {
            if !WinExist("ahk_id " . hwnd)
                continue
            proc := ""
            try proc := StrLower(WinGetProcessName("ahk_id " . hwnd))
            if (proc == "chrome.exe" || proc == "msedge.exe" || proc == "firefox.exe") {
                return hwnd
            }
        }
        if (hwnd := WinExist("ChatGPT")) {
            return hwnd
        }

        ; 2. 兜底：ChatGPT 进入历史对话后标题会变为对话摘要，通过 UIA 探测页面 URL 是否包含 chatgpt.com
        for hwnd in WinGetList("ahk_exe chrome.exe") {
            if !WinExist("ahk_id " . hwnd)
                continue
            cls := ""
            try cls := WinGetClass("ahk_id " . hwnd)
            if (cls != "Chrome_WidgetWin_1")
                continue
            pageUrl := GetBrowserWindowUrlUia(hwnd)
            if InStr(pageUrl, "chatgpt.com") {
                return hwnd
            }
        }
    } finally {
        SetTitleMatchMode(oldMode)
    }
    return 0
}

GetBrowserWindowUrlUia(hwnd) {
    url := ""
    try {
        uia := ComObject("{ff48dba4-60ef-4201-aa87-54103eef594e}", "{30cbe57d-d9d0-452a-ab13-7ac5ac4825ee}")
        if !uia
            return ""

        pRoot := 0
        ComCall(6, uia, "Ptr", hwnd, "Ptr*", &pRoot)
        if !pRoot
            return ""

        try {
            varType := Buffer(24, 0)
            NumPut("UShort", 3, varType, 0)
            NumPut("Int", 50030, varType, 8)

            pCond := 0
            ComCall(23, uia, "Int", 30003, "Ptr", varType, "Ptr*", &pCond)
            if !pCond
                return ""

            try {
                pDoc := 0
                ComCall(5, pRoot, "Int", 4, "Ptr", pCond, "Ptr*", &pDoc)
                if !pDoc
                    return ""

                try {
                    outVar := Buffer(24, 0)
                    if (ComCall(10, pDoc, "Int", 30045, "Ptr", outVar) == 0) {
                        vt := NumGet(outVar, 0, "UShort")
                        if (vt == 8) {
                            bstr := NumGet(outVar, 8, "Ptr")
                            if (bstr) {
                                url := StrGet(bstr, "UTF-16")
                                DllCall("OleAut32\SysFreeString", "Ptr", bstr)
                            }
                        }
                    }
                } finally {
                    ObjRelease(pDoc)
                }
            } finally {
                ObjRelease(pCond)
            }
        } finally {
            ObjRelease(pRoot)
        }
    }
    return url
}

TriggerOpenAIUpload(*) {
    global g_IsImageReady, g_IsTextReady, g_SavedImageClip, g_LastImageCopyTime, g_LastCopiedText, URL_ChatGPT, PATH_Chrome
    RadialCluster.HideAll()
    g_IsImageReady := false
    g_IsTextReady  := false

    try {
        SendEvent("{Blind}{Ctrl Up}{Shift Up}{Alt Up}{LWin Up}{RWin Up}")
        Sleep(30)

        targetHwnd := FindChatGPTWindow()
        if (targetHwnd && WinExist("ahk_id " . targetHwnd)) {
            if (WinActive("A") != targetHwnd) {
                SysUtils.BringToTop(targetHwnd)
                WinActivate("ahk_id " . targetHwnd)
                WinWaitActive("ahk_id " . targetHwnd, , 2)
                Sleep(100)
            }
            SendEvent("{Shift Down}{Esc}{Shift Up}")
            Sleep(140)
            SendEvent("^{End}")
            Sleep(60)
        } else {
            existingWins := Map()
            try {
                for hwnd in WinGetList("ahk_exe chrome.exe")
                    existingWins[hwnd] := true
            }

            browserExe := (PATH_Chrome != "" && FileExist(PATH_Chrome)) ? ('"' PATH_Chrome '"') : "chrome.exe"
            Run(browserExe ' --app="' URL_ChatGPT '"')

            newHwnd := 0
            startTime := A_TickCount
            while (A_TickCount - startTime < 8000) {
                try {
                    for hwnd in WinGetList("ahk_exe chrome.exe") {
                        if !existingWins.Has(hwnd) {
                            newHwnd := hwnd
                            break 2
                        }
                    }
                }
                Sleep(120)
            }

            if (newHwnd && WinExist("ahk_id " . newHwnd)) {
                SysUtils.BringToTop(newHwnd)
                WinActivate("ahk_id " . newHwnd)
                WinWaitActive("ahk_id " . newHwnd, , 2)
                Sleep(2000)
                SendEvent("{Shift Down}{Esc}{Shift Up}")
                Sleep(200)
            } else {
                Sleep(1500)
            }
        }

        hasRecentMedia := (IsSet(g_SavedImageClip) && g_SavedImageClip != "" && (g_LastImageCopyTime > 0 && (A_TickCount - g_LastImageCopyTime < 8000)))
        if (hasRecentMedia) {
            SysUtils.SafeSetClipboard(g_SavedImageClip)
            ClipWait(0.5, 1)
            Sleep(80)
        } else if (SysUtils.SafeGetClipboard() == "" && IsSet(g_LastCopiedText) && g_LastCopiedText != "") {
            SysUtils.SafeSetClipboard(g_LastCopiedText)
            ClipWait(0.5, 1)
            Sleep(50)
        }

        SendEvent("{Blind}{Ctrl Down}v{Ctrl Up}")
        Sleep(200)
    } catch as err {
        MsgBox("无法启动或投递至 ChatGPT：`n" . err.Message, "启动错误")
    }
}

TriggerOpenAIUploadNewWindow(customText := "", autoSend := false) {
    global g_LastCopiedText, g_SavedImageClip, g_LastImageCopyTime, g_IsImageReady, g_IsTextReady, URL_ChatGPT, PATH_Chrome
    RadialCluster.HideAll()
    g_IsImageReady := false
    g_IsTextReady  := false

    hasMedia := (customText == "") && ((g_LastImageCopyTime > 0 && (A_TickCount - g_LastImageCopyTime) < 8000 && g_SavedImageClip != "")
             || DllCall("IsClipboardFormatAvailable", "UInt", 2)
             || DllCall("IsClipboardFormatAvailable", "UInt", 8)
             || DllCall("IsClipboardFormatAvailable", "UInt", 17)
             || DllCall("IsClipboardFormatAvailable", "UInt", 15))

    srcText := hasMedia ? "" : ((customText != "") ? customText : ((g_LastCopiedText != "") ? g_LastCopiedText : SysUtils.SafeGetClipboard()))

    if (srcText == "" && !hasMedia && SysUtils.SafeGetClipboard() == "") {
        SysUtils.ShowTip("⚠️ 剪贴板中无有效内容", 1500)
        return
    }

    existingWins := Map()
    try {
        for hwnd in WinGetList("ahk_exe chrome.exe")
            existingWins[hwnd] := true
    }

    browserExe := FileExist(PATH_Chrome) ? ('"' PATH_Chrome '"') : "chrome.exe"
    try {
        Run(browserExe ' --new-window --app="' URL_ChatGPT '"')
    } catch as err {
        MsgBox("无法启动 ChatGPT，请检查路径。`n" . URL_ChatGPT, "启动错误")
        return
    }

    newHwnd := 0
    startTime := A_TickCount
    while (A_TickCount - startTime < 10000) {
        try {
            for hwnd in WinGetList("ahk_exe chrome.exe") {
                if !existingWins.Has(hwnd) {
                    newHwnd := hwnd
                    break 2
                }
            }
        }
        Sleep(150)
    }

    if (newHwnd && WinExist("ahk_id " . newHwnd)) {
        SysUtils.BringToTop(newHwnd)
        WinActivate("ahk_id " newHwnd)
        WinWaitActive("ahk_id " newHwnd, , 3)
        Sleep(2200)

        Loop 2 {
            WinActivate("ahk_id " newHwnd)
            SendEvent("{Shift Down}{Esc}{Shift Up}")
            Sleep(250)
        }

        oldClip := SysUtils.SafeGetClipboardAll()

        if (hasMedia) {
            if (g_SavedImageClip != "") {
                SysUtils.SafeSetClipboard(g_SavedImageClip)
            }
            if ClipWait(1, 1) {
                Sleep(100)
                SendEvent("{Blind}{Ctrl Down}v{Ctrl Up}")
                Sleep(1600)
            }
        }

        if (srcText != "") {
            SysUtils.SafeSetClipboard(srcText)
            if ClipWait(1) {
                Sleep(100)
                SendEvent("{Blind}{Ctrl Down}v{Ctrl Up}")
                Sleep(600)
            }
        } else if (!hasMedia && SysUtils.SafeGetClipboard() != "") {
            SendEvent("{Blind}{Ctrl Down}v{Ctrl Up}")
            Sleep(400)
        }

        if (autoSend) {
            SendEvent("{Enter}")
            Sleep(400)
        }

        SysUtils.SafeSetClipboard(oldClip)
    } else {
        SysUtils.ShowTip("打开 ChatGPT 新窗口超时，请重试。", 2000)
    }
}

TriggerQuickAllSearch(*) {
    global g_LastCopiedText, PATH_Chrome, PATH_QuickAllActivePrompt, PATH_QuickAllConfig
    RadialCluster.HideAll()

    rawText := Trim(g_LastCopiedText != "" ? g_LastCopiedText : SysUtils.SafeGetClipboard(), " `t`r`n")
    if (rawText == "") {
        SysUtils.ShowTip("⚠️ 未检测到有效搜索文本", 1500)
        return
    }

    template := FileExist(PATH_QuickAllActivePrompt) ? FileRead(PATH_QuickAllActivePrompt, "UTF-8") : "{text}"
    finalQuery := Trim(StrReplace(template, "{text}", rawText), " `t`r`n")
    if (finalQuery == "")
        finalQuery := rawText

    browserExe := FileExist(PATH_Chrome) ? ('"' PATH_Chrome '"') : "chrome.exe"
    encoded := SysUtils.UriEncode(finalQuery)

    tasksFile := A_ScriptDir "\Z-Python\search-info\search-add-suffix\quick-all\quick_all_tasks.txt"
    launchedCount := 0
    geminiFound := false

    if FileExist(tasksFile) {
        content := FileRead(tasksFile, "UTF-8")
        Loop Parse, content, "`n", "`r" {
            line := Trim(A_LoopField)
            if (line == "")
                continue

            parts := StrSplit(line, "|")
            if (parts.Length < 2)
                continue

            mode := parts[1]
            rawUrl := parts[2]

            if (mode == "gemini") {
                geminiFound := true
                continue
            }

            targetUrl := StrReplace(rawUrl, "{q}", encoded)
            if (targetUrl == "")
                continue

            launchParam := (mode == "app") ? (' --new-window --app="' targetUrl '"') : (' --new-window "' targetUrl '"')
            try {
                Run(browserExe . launchParam)
                launchedCount++
                Sleep(120)
            }
        }
    } else {
        engines := LoadQuickAllEngines(PATH_QuickAllConfig)
        for eng in engines {
            if (!eng.enabled)
                continue
            if (eng.isGemini) {
                geminiFound := true
                continue
            }
            targetUrl := StrReplace(eng.url, "{q}", encoded)
            if (targetUrl == "")
                continue

            launchParam := eng.app ? (' --new-window --app="' targetUrl '"') : (' --new-window "' targetUrl '"')
            try {
                Run(browserExe . launchParam)
                launchedCount++
                Sleep(120)
            }
        }
    }

    if (geminiFound) {
        Sleep(250)
        TriggerUploadNewWindow(finalQuery, true)
        launchedCount++
    }

    if (launchedCount == 0) {
        SysUtils.ShowTip("ℹ 当前未勾选任何搜索项目，请右键图标进行勾选配置", 2000)
    } else {
        SysUtils.ShowTip("🚀 已启动 " . launchedCount . " 个搜索应用", 1500)
    }
}

LoadQuickAllEngines(cfgPath) {
    engines := []
    if !FileExist(cfgPath)
        return engines

    content := ""
    try content := FileRead(cfgPath, "UTF-8")
    if (content == "")
        return engines

    inEngines := false
    curObj := Map()
    Loop Parse, content, "`n", "`r" {
        line := Trim(A_LoopField)
        if InStr(line, '"engines"') {
            inEngines := true
            continue
        }
        if (!inEngines)
            continue

        if (line == "]" || line == "]," ) {
            inEngines := false
            break
        }

        if (line == "{" ) {
            curObj := Map("id", "", "name", "", "url", "", "app", false, "enabled", true, "is_gemini", false)
            continue
        }

        if (line == "}" || line == "}," ) {
            if (curObj.Has("id") && curObj["id"] != "") {
                engines.Push({
                    id: curObj["id"],
                    name: curObj["name"],
                    url: curObj["url"],
                    app: curObj["app"],
                    enabled: curObj["enabled"],
                    isGemini: curObj["is_gemini"] || (curObj["id"] == "gemini")
                })
            }
            curObj := Map()
            continue
        }

        if RegExMatch(line, '^"([^"]+)"\s*:\s*(.+)$', &m) {
            k := m[1]
            v := Trim(m[2], ' ,"')
            if (k == "enabled")
                curObj["enabled"] := (v == "true")
            else if (k == "app")
                curObj["app"] := (v == "true")
            else if (k == "is_gemini")
                curObj["is_gemini"] := (v == "true")
            else
                curObj[k] := v
        }
    }
    return engines
}

TriggerShoppingSearch(*) {
    global g_LastCopiedText, PATH_Chrome, PATH_ShoppingActivePrompt
    RadialCluster.HideAll()

    rawText := Trim(g_LastCopiedText != "" ? g_LastCopiedText : SysUtils.SafeGetClipboard(), " `t`r`n")
    if (rawText == "") {
        SysUtils.ShowTip("⚠️ 未检测到有效搜索文本", 1500)
        return
    }

    template := FileExist(PATH_ShoppingActivePrompt) ? FileRead(PATH_ShoppingActivePrompt, "UTF-8") : "{text}"
    finalQuery := Trim(StrReplace(template, "{text}", rawText), " `t`r`n")
    if (finalQuery == "")
        finalQuery := rawText

    encoded := SysUtils.UriEncode(finalQuery)
    browserExe := FileExist(PATH_Chrome) ? ('"' PATH_Chrome '"') : "chrome.exe"

    urlTaobao  := "https://s.taobao.com/search?q=" . encoded
    urlGoofish := "https://www.goofish.com/search?q=" . encoded
    urlJd      := "https://search.jd.com/Search?keyword=" . encoded

    try {
        Run(browserExe . ' --new-window "' . urlTaobao . '" "' . urlGoofish . '" "' . urlJd . '"')
        SysUtils.ShowTip("🛍️ 已在淘宝、闲鱼、京东并发检索: " . finalQuery, 2000)
    } catch as err {
        SysUtils.ShowTip("❌ 电商搜索启动失败: " . err.Message, 2500)
    }
}

ExecuteSiteSearch(siteKey) {
    global g_LastCopiedText, PATH_Chrome, SITE_CONFIGS
    RadialCluster.HideAll()
    if !SITE_CONFIGS.Has(siteKey)
        return

    cfg := SITE_CONFIGS[siteKey]
    rawText := Trim(g_LastCopiedText != "" ? g_LastCopiedText : SysUtils.SafeGetClipboard(), " `t`r`n")
    if (rawText == "")
        return

    template := FileExist(cfg.prompt) ? FileRead(cfg.prompt, "UTF-8") : "{text}"
    finalQuery := Trim(StrReplace(template, "{text}", rawText), " `t`r`n")

    finalUrl := ""
    if (siteKey == "google" && template == "{text}") {
        if RegExMatch(rawText, "i)^(https?:\/\/|ftp:\/\/|file:\/\/)")
            finalUrl := rawText
        else if RegExMatch(rawText, "i)^www\.[a-zA-Z0-9\-]+(\.[a-zA-Z0-9\-]+)+")
            finalUrl := "https://" rawText
    }
    
    if (finalUrl == "") {
        finalUrl := StrReplace(cfg.url, "{q}", SysUtils.UriEncode(finalQuery))
    }

    browserExe := FileExist(PATH_Chrome) ? ('"' PATH_Chrome '"') : "chrome.exe"
    launchParam := cfg.app ? (' --new-window --app="' finalUrl '"') : (' --new-window "' finalUrl '"')

    try {
        Run(browserExe launchParam)
    } catch {
        MsgBox("打开 " cfg.name " 搜索失败：`n" finalUrl, "错误")
    }
}

TriggerEdgeSearch(*) {
    global g_LastCopiedText, PATH_Edge, PATH_EdgeActivePrompt
    RadialCluster.HideAll()

    if !FileExist(PATH_Edge) {
        SysUtils.ShowTip("❌ 未找到 Edge 浏览器：`n" . PATH_Edge, 2500)
        return
    }

    rawText := Trim(g_LastCopiedText != "" ? g_LastCopiedText : SysUtils.SafeGetClipboard(), " `t`r`n")
    if (rawText == "")
        return

    template := FileExist(PATH_EdgeActivePrompt) ? FileRead(PATH_EdgeActivePrompt, "UTF-8") : "{text}"
    finalQuery := Trim(StrReplace(template, "{text}", rawText), " `t`r`n")

    if (template == "{text}") {
        if RegExMatch(rawText, "i)^(https?:\/\/|ftp:\/\/|file:\/\/)") {
            try Run('"' PATH_Edge '" --new-window "' rawText '"')
            return
        } else if RegExMatch(rawText, "i)^www\.[a-zA-Z0-9\-]+(\.[a-zA-Z0-9\-]+)+") {
            try Run('"' PATH_Edge '" --new-window "https://' rawText '"')
            return
        }
    }

    try {
        Run('"' PATH_Edge '" --new-window "? ' finalQuery '"')
    } catch as err {
        SysUtils.ShowTip("Edge 搜索启动失败: " . err.Message, 2500)
    }
}

TriggerFirefoxSearch(*) {
    global g_LastCopiedText, PATH_Firefox, PATH_FirefoxActivePrompt
    RadialCluster.HideAll()

    if !FileExist(PATH_Firefox) {
        SysUtils.ShowTip("❌ 未找到 Firefox 浏览器：`n" . PATH_Firefox, 2500)
        return
    }

    rawText := Trim(g_LastCopiedText != "" ? g_LastCopiedText : SysUtils.SafeGetClipboard(), " `t`r`n")
    if (rawText == "")
        return

    template := FileExist(PATH_FirefoxActivePrompt) ? FileRead(PATH_FirefoxActivePrompt, "UTF-8") : "{text}"
    finalQuery := Trim(StrReplace(template, "{text}", rawText), " `t`r`n")

    if (template == "{text}") {
        if RegExMatch(rawText, "i)^(https?:\/\/|ftp:\/\/|file:\/\/)") {
            try Run('"' PATH_Firefox '" -new-window "' rawText '"')
            return
        } else if RegExMatch(rawText, "i)^www\.[a-zA-Z0-9\-]+(\.[a-zA-Z0-9\-]+)+") {
            try Run('"' PATH_Firefox '" -new-window "https://' rawText '"')
            return
        }
    }

    try {
        Run('"' PATH_Firefox '" -new-window -search "' finalQuery '"')
    } catch as err {
        SysUtils.ShowTip("Firefox 搜索启动失败: " . err.Message, 2500)
    }
}

TriggerDouYinSearch(*)      => ExecuteSiteSearch("douyin")
TriggerTikTokSearch(*)      => ExecuteSiteSearch("tiktok")
TriggerXSearch(*)           => ExecuteSiteSearch("x")
TriggerRedditSearch(*)      => ExecuteSiteSearch("reddit")
TriggerBilibiliSearch(*)    => ExecuteSiteSearch("bilibili")
TriggerXiaohongshuSearch(*) => ExecuteSiteSearch("xiaohongshu")
TriggerYouTubeSearch(*)     => ExecuteSiteSearch("youtube")
TriggerGithubSearch(*)      => ExecuteSiteSearch("github")
TriggerGoogleSearch(*)      => ExecuteSiteSearch("google")
TriggerZhihuSearch(*)       => ExecuteSiteSearch("zhihu")

; ==============================================================================
;   【`+g 智能剪贴板调度：图片 -> Google Lens，文本 -> Google 搜索】
; ==============================================================================
TriggerGoogleOrLensFromClipboard(*) {
    global g_IsImageReady, g_IsTextReady, g_SavedImageClip, g_LastCopiedText
    RadialCluster.HideAll()

    ; 1. 优先检测当前剪贴板是否为图片（位图格式或复制的图片文件）
    hasClipBitmap := (DllCall("IsClipboardFormatAvailable", "UInt", 2)
                   || DllCall("IsClipboardFormatAvailable", "UInt", 8)
                   || DllCall("IsClipboardFormatAvailable", "UInt", 17))
    if (hasClipBitmap || GetClipboardImageFiles().Length > 0) {
        TriggerGoogleLensSearch(false)
        return
    }

    ; 2. 检测当前剪贴板是否为有效文本（同步更新 g_LastCopiedText 避免读取旧缓存）
    clipText := Trim(SysUtils.SafeGetClipboard(), " `t`r`n")
    if (clipText != "") {
        g_LastCopiedText := clipText
        g_IsTextReady := true
        g_IsImageReady := false
        ExecuteSiteSearch("google")
        return
    }

    ; 3. 当前剪贴板为空时，回退检查最近缓存状态
    if (g_IsImageReady && IsSet(g_SavedImageClip) && g_SavedImageClip != "") {
        TriggerGoogleLensSearch(false)
        return
    }
    if (g_IsTextReady && IsSet(g_LastCopiedText) && Trim(g_LastCopiedText, " `t`r`n") != "") {
        ExecuteSiteSearch("google")
        return
    }

    SysUtils.ShowTip("剪贴板中无有效图片或文本")
}

TriggerGoogleImageSearch(*) {
    global g_LastCopiedText, PATH_Chrome
    RadialCluster.HideAll()
    
    targetText := Trim(g_LastCopiedText != "" ? g_LastCopiedText : SysUtils.SafeGetClipboard(), " `t`r`n")
    if (targetText == "")
        return
    
    encodedQuery := SysUtils.UriEncode(targetText)
    finalUrl := "https://www.google.com/search?tbm=isch&q=" encodedQuery
    browserExe := FileExist(PATH_Chrome) ? ('"' PATH_Chrome '"') : "chrome.exe"
    
    try {
        Run(browserExe ' --new-window "' finalUrl '"')
    } catch {
        MsgBox("打开 Google 图片搜索失败：`n" finalUrl, "错误")
    }
}

TriggerZLibrarySearch(*) {
    global g_LastCopiedText, PATH_Chrome, URL_ZLibrary, PATH_ZLibraryActivePrompt
    RadialCluster.HideAll()

    clipText := Trim(SysUtils.SafeGetClipboard(), " `t`r`n")
    rawText := (clipText != "") ? clipText : Trim(g_LastCopiedText, " `t`r`n")

    baseUrl := (IsSet(URL_ZLibrary) && URL_ZLibrary != "") ? RTrim(URL_ZLibrary, "/") : "https://1lib.sk"
    browserExe := FileExist(PATH_Chrome) ? ('"' PATH_Chrome '"') : "chrome.exe"

    if (rawText == "") {
        try {
            Run(browserExe . ' --new-window "' . baseUrl . '/"')
            SysUtils.ShowTip("📚 剪贴板为空，已直接打开 Z-Library 首页", 1500)
        } catch as err {
            SysUtils.ShowTip("❌ 打开 Z-Library 失败: " . err.Message, 2000)
        }
        return
    }

    template := (IsSet(PATH_ZLibraryActivePrompt) && FileExist(PATH_ZLibraryActivePrompt))
        ? Trim(FileRead(PATH_ZLibraryActivePrompt, "UTF-8"), " `t`r`n")
        : "{text}"
    if (template == "")
        template := "{text}"

    finalQuery := InStr(template, "{text}")
        ? StrReplace(template, "{text}", rawText)
        : (rawText . " " . template)
    finalQuery := Trim(RegExReplace(finalQuery, "\s+", " "))
    if (finalQuery == "")
        finalQuery := rawText

    encodedQuery := SysUtils.UriEncode(finalQuery)
    finalUrl := baseUrl . "/s/" . encodedQuery

    try {
        Run(browserExe . ' --new-window "' . finalUrl . '"')
    } catch as err {
        SysUtils.ShowTip("❌ 打开 Z-Library 搜索失败: " . err.Message, 2500)
    }
}

OpenZLibraryHome(*) {
    global URL_ZLibrary
    RadialCluster.HideAll()
    targetUrl := (IsSet(URL_ZLibrary) && URL_ZLibrary != "") ? URL_ZLibrary : "https://1lib.sk/"
    RunChromePWA(targetUrl)
}

TriggerAnnaSearch(*) {
    global g_LastCopiedText, PATH_Chrome, URL_Anna, PATH_AnnaActivePrompt
    RadialCluster.HideAll()

    clipText := Trim(SysUtils.SafeGetClipboard(), " `t`r`n")
    rawText := (clipText != "") ? clipText : Trim(g_LastCopiedText, " `t`r`n")

    baseUrl := (IsSet(URL_Anna) && URL_Anna != "") ? RTrim(URL_Anna, "/") : "https://welib.gl"
    browserExe := FileExist(PATH_Chrome) ? ('"' PATH_Chrome '"') : "chrome.exe"

    if (rawText == "") {
        try {
            Run(browserExe . ' --new-window "' . baseUrl . '/"')
            SysUtils.ShowTip("🏛️ 剪贴板为空，已直接打开 WeLib 首页", 1500)
        } catch as err {
            SysUtils.ShowTip("❌ 打开 WeLib 失败: " . err.Message, 2000)
        }
        return
    }

    template := (IsSet(PATH_AnnaActivePrompt) && FileExist(PATH_AnnaActivePrompt))
        ? Trim(FileRead(PATH_AnnaActivePrompt, "UTF-8"), " `t`r`n")
        : "{text}"
    if (template == "")
        template := "{text}"

    finalQuery := InStr(template, "{text}")
        ? StrReplace(template, "{text}", rawText)
        : (rawText . " " . template)
    finalQuery := Trim(RegExReplace(finalQuery, "\s+", " "))
    if (finalQuery == "")
        finalQuery := rawText

    encodedQuery := SysUtils.UriEncode(finalQuery)
    finalUrl := baseUrl . "/search?q=" . encodedQuery

    try {
        Run(browserExe . ' --new-window "' . finalUrl . '"')
    } catch as err {
        SysUtils.ShowTip("❌ 打开 WeLib 搜索失败: " . err.Message, 2500)
    }
}

OpenAnnaHome(*) {
    global URL_Anna
    RadialCluster.HideAll()
    targetUrl := (IsSet(URL_Anna) && URL_Anna != "") ? URL_Anna : "https://welib.gl/"
    RunChromePWA(targetUrl)
}

; ==============================================================================
;   【Google Lens 方案 C：每次新建带标签页的独立 Chrome 窗口 (--new-window)】
; ==============================================================================

GetVisibleChromiumTopWindows(browserExeName := "chrome.exe") {
    winMap := Map()
    targetExe := StrLower(Trim(browserExeName))
    try {
        for hwnd in WinGetList("ahk_class Chrome_WidgetWin_1") {
            if !WinExist("ahk_id " . hwnd)
                continue
            if !DllCall("User32\IsWindowVisible", "Ptr", hwnd)
                continue
            owner := DllCall("User32\GetWindow", "Ptr", hwnd, "UInt", 4, "Ptr")
            if (owner != 0 && DllCall("User32\IsWindowVisible", "Ptr", owner))
                continue
            proc := ""
            try proc := StrLower(WinGetProcessName("ahk_id " . hwnd))
            if (targetExe != "" && proc != targetExe)
                continue
            w := 0, h := 0
            try WinGetPos(,, &w, &h, "ahk_id " . hwnd)
            if (w >= 200 && h >= 150) {
                winMap[hwnd] := true
            }
        }
    }
    return winMap
}

IsInitialGoogleLensTitle(title) {
    low := StrLower(Trim(title))
    if (low == "")
        return true
    if InStr(low, "new tab") || InStr(low, "新标签页") || InStr(low, "lens.google.com")
        return true
    if (low == "google" || low == "google - google chrome" || low == "google lens" || low == "google lens - google chrome")
        return true
    if (InStr(low, "google search") == 1 || InStr(low, "google 搜索") == 1)
        return true
    return false
}

TriggerGoogleLensSearch(isPwa := false) {
    global g_SavedImageClip, g_IsManualShowing, PATH_Chrome, URL_GoogleLens
    RadialCluster.HideAll()

    g_IsManualShowing := true
    SetTimer(() => (g_IsManualShowing := false), -2500)

    targetImgFile := ""
    hasImg := false

    actExplorer := WinActive("ahk_class CabinetWClass")
    if (actExplorer) {
        selImgs := GetExplorerSelectedImages(actExplorer)
        if (selImgs.Length > 0) {
            targetImgFile := selImgs[1]
            hasImg := true
        }
    }

    if (!hasImg) {
        clipImgFiles := GetClipboardImageFiles()
        if (clipImgFiles.Length > 0) {
            targetImgFile := clipImgFiles[1]
            hasImg := true
        }
    }

    if (!hasImg) {
        hasImg := (DllCall("IsClipboardFormatAvailable", "UInt", 2)
                || DllCall("IsClipboardFormatAvailable", "UInt", 8)
                || DllCall("IsClipboardFormatAvailable", "UInt", 17))

        if (!hasImg && IsSet(g_SavedImageClip) && g_SavedImageClip != "") {
            SysUtils.SafeSetClipboard(g_SavedImageClip)
            hasImg := ClipWait(0.4, 1)
        }
    }

    rawText := (!hasImg) ? Trim(SysUtils.SafeGetClipboard(), " `t`r`n") : ""
    hasText := (rawText != "")

    if (!hasImg && !hasText) {
        SysUtils.ShowTip("⚠️ 剪贴板无有效图片或链接", 1500)
        return
    }

    lensMode := ""
    lensSizeInfo := ""
    if (hasImg) {
        CompressImageForGoogleLens(targetImgFile, &lensMode, &lensSizeInfo)
        Sleep(30)
        g_SavedImageClip := SysUtils.SafeGetClipboardAll()
    }

    lensUrl := (IsSet(URL_GoogleLens) && URL_GoogleLens != "") ? URL_GoogleLens : "https://lens.google.com/"
    browserExe := FileExist(PATH_Chrome) ? ('"' PATH_Chrome '"') : "chrome.exe"
    browserExeName := "chrome.exe"
    if FileExist(PATH_Chrome) {
        SplitPath(PATH_Chrome, &browserExeName)
    }

    ; 启动前采集当前所有可见顶层 Chromium 窗口句柄 (用于精准差集锁定新窗口)
    existingWins := GetVisibleChromiumTopWindows(browserExeName)

    ; Plan C: 默认使用 --new-window 新建带标签页的独立窗口
    launchParam := isPwa ? (' --new-window --app="' . lensUrl . '"') : (' --new-window "' . lensUrl . '"')

    try {
        Run(browserExe . launchParam)
    } catch as err {
        SysUtils.ShowTip("❌ 启动 Chrome 失败: " . err.Message, 2000)
        return
    }

    ; 1. 严格通过前后句柄差集锁定刚创建的新窗口
    newHwnd := 0
    startTime := A_TickCount
    while (A_TickCount - startTime < 8000) {
        curWins := GetVisibleChromiumTopWindows(browserExeName)
        for hwnd, _ in curWins {
            if !existingWins.Has(hwnd) {
                newHwnd := hwnd
                tLow := ""
                try tLow := StrLower(WinGetTitle("ahk_id " . hwnd))
                if InStr(tLow, "google") || InStr(tLow, "lens")
                    break 2
            }
        }
        if (newHwnd)
            break
        Sleep(80)
    }

    if (!newHwnd || !WinExist("ahk_id " . newHwnd)) {
        SysUtils.ShowTip("❌ 打开 Google Lens 新窗口超时", 2000)
        return
    }

    ; 2. 等待新标签页从空白页加载至 Google / Lens 页面并满足最低就绪缓冲
    loadStart := A_TickCount
    while (A_TickCount - loadStart < 6000) {
        if !WinExist("ahk_id " . newHwnd)
            return
        tLow := ""
        try tLow := StrLower(WinGetTitle("ahk_id " . newHwnd))
        if ((InStr(tLow, "google") || InStr(tLow, "lens")) && (A_TickCount - startTime >= 950))
            break
        Sleep(100)
    }

    if !WinExist("ahk_id " . newHwnd)
        return

    SysUtils.BringToTop(newHwnd)
    WinActivate("ahk_id " . newHwnd)
    WinWaitActive("ahk_id " . newHwnd, , 3)

    if (hasImg) {
        if (!DllCall("IsClipboardFormatAvailable", "UInt", 2)
         && !DllCall("IsClipboardFormatAvailable", "UInt", 8)
         && !DllCall("IsClipboardFormatAvailable", "UInt", 17)
         && !DllCall("IsClipboardFormatAvailable", "UInt", 15)) {
            if (IsSet(g_SavedImageClip) && g_SavedImageClip != "")
                SysUtils.SafeSetClipboard(g_SavedImageClip)
        }
        Sleep(500)

        initialTitle := ""
        try initialTitle := WinGetTitle("ahk_id " . newHwnd)

        Loop 4 {
            if !WinExist("ahk_id " . newHwnd)
                break

            SysUtils.BringToTop(newHwnd)
            WinActivate("ahk_id " . newHwnd)
            Sleep(80)
            SendEvent("{Blind}{Ctrl Down}v{Ctrl Up}")
            Sleep(450)

            if !WinExist("ahk_id " . newHwnd)
                break

            curTitle := ""
            try curTitle := WinGetTitle("ahk_id " . newHwnd)
            if (curTitle != "" && curTitle != initialTitle && !IsInitialGoogleLensTitle(curTitle)) {
                break
            }
        }

        if (lensMode == "ORIGINAL") {
            SysUtils.ShowTip("🚀 原图已在新窗口发送至 Google Lens (" . lensSizeInfo . ")", 2200)
        } else if (lensMode == "COMPRESSED") {
            SysUtils.ShowTip("✅ 图片已压缩至 " . lensSizeInfo . " (<1MB) 并在新窗口发送", 2200)
        }
    } else if (hasText) {
        Sleep(600)
        if WinExist("ahk_id " . newHwnd) {
            SysUtils.BringToTop(newHwnd)
            WinActivate("ahk_id " . newHwnd)
            SendEvent("{Blind}{Ctrl Down}v{Ctrl Up}")
            Sleep(200)
            SendEvent("{Enter}")
        }
    }
}

CompressImageForGoogleLens(targetImgPath := "", &outMode := "", &outSizeInfo := "") {
    global PORT_GoogleLensService
    outMode := ""
    outSizeInfo := ""
    port := IsSet(PORT_GoogleLensService) ? PORT_GoogleLensService : "15056"

    EnsureLensServerRunning()

    reqUrl := "http://127.0.0.1:" . port . "/compress_clipboard?max_kb=1024"
    if (targetImgPath != "") {
        reqUrl .= "&path=" . SysUtils.UriEncode(targetImgPath)
    }

    Loop 2 {
        try {
            http := ComObject("WinHttp.WinHttpRequest.5.1")
            http.Open("GET", reqUrl, true)
            http.SetTimeouts(500, 500, 5000, 5000)
            http.Send()
            if http.WaitForResponse(5.0) {
                status := http.Status
                resp := Trim(http.ResponseText, " `t`r`n")
                if (status == 200 && InStr(resp, "OK|") == 1) {
                    parts := StrSplit(resp, "|")
                    if (parts.Length >= 3) {
                        outMode := parts[2]
                        outSizeInfo := parts[3]
                    } else if (parts.Length == 2) {
                        outMode := "COMPRESSED"
                        outSizeInfo := parts[2]
                    }
                    return true
                }
            }
        }
        break
    }
    return false
}

RestartLensServerProcess() {
    global APP_GoogleLensServerPy
    serverScript := IsSet(APP_GoogleLensServerPy) ? APP_GoogleLensServerPy : (A_ScriptDir "\all_for_ahk\google_lens_batch\lens_server.py")
    if !FileExist(serverScript)
        return

    psKill := "Get-CimInstance Win32_Process | Where-Object { $_.CommandLine -like '*lens_server.py*' } | ForEach-Object { Stop-Process -Id $_.ProcessId -Force -ErrorAction SilentlyContinue }"
    try RunWait('powershell.exe -NoProfile -WindowStyle Hidden -Command "' . psKill . '"', , "Hide")
    Sleep(150)
    EnsureLensServerRunning()
    Sleep(300)
}

; Plan C: 保留原有全局入口名称向下兼容，全部统一启动带标签页的新独立 Chrome 窗口
TriggerGoogleLensPwa(*)     => TriggerGoogleLensSearch(false)
TriggerGoogleLensWindow(*)  => TriggerGoogleLensSearch(false)

TriggerGoogleLensCapture(*) {
    global PORT_GoogleLensService
    static isCapturing := false
    static lastCaptureReqTick := 0

    if (isCapturing)
        return

    now := A_TickCount
    if (lastCaptureReqTick > 0 && (now - lastCaptureReqTick < 900))
        return

    ; 若截图遮罩层已处于前台激活状态，直接忽略以防二次触发导致冻结或退出截图
    if WinActive("ahk_exe Snipaste.exe") || WinActive("ahk_exe PixPin.exe")
    || WinActive("ahk_exe SnippingTool.exe") || WinActive("ahk_exe SnippingToolApp.exe")
    || WinActive("ahk_exe ScreenClippingHost.exe") {
        return
    }

    isCapturing := true
    lastCaptureReqTick := now
    try {
        RadialCluster.HideAll()

        ; 等待左键物理释放，防止左键按住状态干扰 Alt+; 截图热键
        if GetKeyState("LButton", "P")
            KeyWait("LButton", "T0.25")

        ; 仅释放标准修饰键，严禁发送 {Home Up} 导致 AHK 逻辑 Home 状态与物理状态脱节
        SendEvent("{Blind}{Ctrl Up}{Shift Up}{Alt Up}")

        serverReady := EnsureLensServerRunning()
        if (!serverReady) {
            SysUtils.ShowTip("⚠️ Google Lens 后台服务启动失败", -2000)
            return
        }

        port := IsSet(PORT_GoogleLensService) ? PORT_GoogleLensService : "15056"
        res := HttpHelper.PostJson("http://127.0.0.1:" . port . "/capture", "{}", false, 800)
        if (res == "") {
            Sleep(300)
            res := HttpHelper.PostJson("http://127.0.0.1:" . port . "/capture", "{}", false, 800)
        }
        if (res == "") {
            SysUtils.ShowTip("⚠️ Google Lens 后台服务未响应 (端口 " . port . ")", -2000)
        }
    } finally {
        isCapturing := false
    }
}

ToggleGoogleLensPauseMode(*) {
    global PORT_GoogleLensService
    static isToggling := false
    if (isToggling)
        return
    isToggling := true
    try {
        RadialCluster.HideAll()
        serverReady := EnsureLensServerRunning()
        if (!serverReady) {
            SysUtils.ShowTip("⚠️ Google Lens 后台服务启动失败", -2000)
            return
        }

        port := IsSet(PORT_GoogleLensService) ? PORT_GoogleLensService : "15056"
        res := HttpHelper.PostJson("http://127.0.0.1:" . port . "/toggle_pause", "{}", false, 1200)
        if (res == "") {
            Sleep(300)
            res := HttpHelper.PostJson("http://127.0.0.1:" . port . "/toggle_pause", "{}", false, 1200)
        }
        if (res == "") {
            SysUtils.ShowTip("⚠️ Google Lens 后台服务未响应 (端口 " . port . ")", -2000)
        }
    } finally {
        isToggling := false
    }
}

OpenSitePromptManager(siteKey) {
    RadialCluster.HideAll()
    if !SITE_CONFIGS.Has(siteKey)
        return
    cfg := SITE_CONFIGS[siteKey]
    workDir := A_ScriptDir "\Z-Python\search-info\search-add-suffix\" cfg.dir "\"
    
    vbsPath := cfg.HasOwnProp("vbs") ? cfg.vbs : (workDir "run_" cfg.dir "_manager.vbs")
    if FileExist(vbsPath) {
        Run('wscript.exe "' vbsPath '"', workDir)
        return
    }

    if (cfg.HasOwnProp("bat") && FileExist(cfg.bat)) {
        Run('cmd.exe /c start "" "' cfg.bat '"', workDir, "Hide")
        return
    }

    if (cfg.HasOwnProp("py") && FileExist(cfg.py)) {
        Run('pythonw.exe "' cfg.py '"', workDir)
        return
    }

    MsgBox("找不到 " cfg.name " 提示词管理器：`n" (cfg.HasOwnProp("py") ? cfg.py : ""), "缺少文件")
}

OpenQuickAllPromptUI(*)    => OpenSitePromptManager("quick-all")
OpenGeminiPromptUI(*)      => OpenSitePromptManager("gemini")
OpenDouYinPromptUI(*)      => OpenSitePromptManager("douyin")
OpenTikTokPromptUI(*)      => OpenSitePromptManager("tiktok")
OpenXPromptUI(*)           => OpenSitePromptManager("x")
OpenRedditPromptUI(*)      => OpenSitePromptManager("reddit")
OpenBilibiliPromptUI(*)    => OpenSitePromptManager("bilibili")
OpenXiaohongshuPromptUI(*) => OpenSitePromptManager("xiaohongshu")
OpenYouTubePromptUI(*)     => OpenSitePromptManager("youtube")
OpenGithubPromptUI(*)      => OpenSitePromptManager("github")
OpenGooglePromptUI(*)      => OpenSitePromptManager("google")
OpenZhihuPromptUI(*)       => OpenSitePromptManager("zhihu")
OpenEdgePromptUI(*)        => OpenSitePromptManager("edge")
OpenFirefoxPromptUI(*)     => OpenSitePromptManager("firefox")
OpenShoppingPromptUI(*)    => OpenSitePromptManager("shopping")
OpenZLibraryPromptUI(*)    => OpenSitePromptManager("zlibrary")
OpenAnnaPromptUI(*)        => OpenSitePromptManager("anna")
OpenPromptUI(*)            => OpenSitePromptManager("gemini")

TriggerPixPin(*) {
    RadialCluster.HideAll()
    if (GetKeyState("Ctrl", "P") || GetKeyState("Shift", "P") || GetKeyState("Alt", "P"))
        SendInput("{Blind}{Ctrl Up}{Shift Up}{Alt Up}")
    SendInput("^1")
}

TriggerPowerToysOCR(*) {
    RadialCluster.HideAll()
    Sleep(60)
    SendEvent("{Blind}{Ctrl Up}{Shift Up}{Alt Up}{LWin Up}{RWin Up}")
    Sleep(30)
    SendEvent("{LWin Down}{LShift Down}")
    Sleep(30)
    SendEvent("{Blind}t")
    Sleep(30)
    SendEvent("{LShift Up}{LWin Up}")
}

TriggerSnipastePin(*) {
    RadialCluster.HideAll()
    if (GetKeyState("Ctrl", "P") || GetKeyState("Shift", "P") || GetKeyState("Alt", "P"))
        SendInput("{Blind}{Ctrl Up}{Shift Up}{Alt Up}")
    SendInput("!+;")
}

TriggerSnipasteSnip(*) {
    RadialCluster.HideAll()
    if (GetKeyState("Ctrl", "P") || GetKeyState("Shift", "P") || GetKeyState("Alt", "P"))
        SendInput("{Blind}{Ctrl Up}{Shift Up}{Alt Up}")
    SendInput("!;")
}

TriggerSnipaste(*) => TriggerSnipastePin()

; ==============================================================================
;   【剪贴板极速操作组：Copy / Paste / Backspace / Undo / Redo】
;   适配 VS Code 等 Electron/Chromium 编辑器，防止空行覆盖剪贴板，点击延长 4 秒展示
; ==============================================================================

ActivateTargetEditorWindow() {
    global g_LastActiveTargetWin

    targetHwnd := 0
    if (g_LastActiveTargetWin && WinExist("ahk_id " . g_LastActiveTargetWin)) {
        rootHwnd := DllCall("User32\GetAncestor", "Ptr", g_LastActiveTargetWin, "UInt", 2, "Ptr")
        targetHwnd := (rootHwnd && WinExist("ahk_id " . rootHwnd)) ? rootHwnd : g_LastActiveTargetWin
    }

    if (!targetHwnd || !WinExist("ahk_id " . targetHwnd)) {
        oldCoord := A_CoordModeMouse
        CoordMode("Mouse", "Screen")
        MouseGetPos(&mX, &mY)
        CoordMode("Mouse", oldCoord)
        targetHwnd := GetTargetWindowUnderMouse(mX, mY)
    }

    if (!targetHwnd || !WinExist("ahk_id " . targetHwnd)) {
        targetHwnd := WinActive("A")
    }

    if (targetHwnd && WinExist("ahk_id " . targetHwnd)) {
        wasActive := (WinActive("A") == targetHwnd)
        if (!wasActive) {
            SysUtils.BringToTop(targetHwnd)
            WinWaitActive("ahk_id " . targetHwnd, , 0.5)
        }

        procName := ""
        try procName := StrLower(WinGetProcessName("ahk_id " . targetHwnd))
        if (procName == "code.exe" || procName == "cursor.exe" || procName == "windsurf.exe"
         || procName == "marktext.exe" || procName == "obsidian.exe" || procName == "chrome.exe" || procName == "msedge.exe") {
            Sleep(wasActive ? 35 : 85)
        } else {
            Sleep(wasActive ? 15 : 35)
        }
    }
    return targetHwnd
}

SendEditorKeyChord(keys, afterDelayMs := 0) {
    oldDelay := A_KeyDelay
    oldDur   := A_KeyDuration
    SetKeyDelay(25, 25)
    try {
        SendEvent("{Blind}{Ctrl Up}{Shift Up}{Alt Up}{LWin Up}{RWin Up}")
        Sleep(15)
        SendEvent(keys)
        if (afterDelayMs > 0) {
            Sleep(afterDelayMs)
        }
    } finally {
        SetKeyDelay(oldDelay, oldDur)
    }
}

EnsureClipboardReadyForPaste() {
    global g_LastCopiedText, g_PriorClipboardText
    hasBinary := DllCall("IsClipboardFormatAvailable", "UInt", 2)
              || DllCall("IsClipboardFormatAvailable", "UInt", 8)
              || DllCall("IsClipboardFormatAvailable", "UInt", 17)
              || DllCall("IsClipboardFormatAvailable", "UInt", 15)
    if (hasBinary)
        return true

    curText := SysUtils.SafeGetClipboard()
    if (Trim(curText, " `t`r`n") != "")
        return true

    fallbackText := (g_LastCopiedText != "") ? g_LastCopiedText : Trim(g_PriorClipboardText, " `t`r`n")
    if (fallbackText != "") {
        SysUtils.SafeSetClipboard(fallbackText)
        ClipWait(0.2, 1)
        return true
    }
    return (curText != "")
}

TriggerCopyAction(*) {
    global g_LastCopiedText, g_IsTextReady, g_IsImageReady

    ActivateTargetEditorWindow()
    oldClip := SysUtils.SafeGetClipboardAll()
    SysUtils.SafeSetClipboard("")

    SendEditorKeyChord("{Ctrl Down}c{Ctrl Up}")

    if ClipWait(0.3, 1) {
        if (DllCall("IsClipboardFormatAvailable", "UInt", 2) 
         || DllCall("IsClipboardFormatAvailable", "UInt", 8) 
         || DllCall("IsClipboardFormatAvailable", "UInt", 17)
         || DllCall("IsClipboardFormatAvailable", "UInt", 15)) {
            SysUtils.ShowTip("📋 已复制内容", 1500)
        } else {
            txt := Trim(SysUtils.SafeGetClipboard(), " `t`r`n")
            if (txt != "") {
                g_LastCopiedText := txt
                g_IsTextReady := true
                g_IsImageReady := false
                SysUtils.ShowTip("📋 已复制文本", 1500)
            } else {
                ; 防止 VS Code 在空行复制出 \r\n 覆盖原有剪贴板
                SysUtils.SafeSetClipboard(oldClip)
                SysUtils.ShowTip("⚠️ 当前行为空，已保留原剪贴板", 1500)
            }
        }
    } else {
        SysUtils.SafeSetClipboard(oldClip)
        SysUtils.ShowTip("⚠️ 未选中可复制内容", 1500)
    }

    RadialCluster.ExtendDisplay(4000)
}

TriggerSelectAllCopyAction(*) {
    global g_LastCopiedText, g_IsTextReady, g_IsImageReady

    ActivateTargetEditorWindow()

    oldClip := SysUtils.SafeGetClipboardAll()
    SysUtils.SafeSetClipboard("")

    SendEditorKeyChord("{Ctrl Down}a{Ctrl Up}", 85)
    SendEditorKeyChord("{Ctrl Down}c{Ctrl Up}")

    if ClipWait(0.35, 1) {
        txt := Trim(SysUtils.SafeGetClipboard(), " `t`r`n")
        if (txt != "") {
            g_LastCopiedText := txt
            g_IsTextReady := true
            g_IsImageReady := false
            SysUtils.ShowTip("📋 已全选并复制文本", 1500)
        } else {
            ; 防止 VS Code 在空白文件全选复制出 \r\n 覆盖原有剪贴板
            SysUtils.SafeSetClipboard(oldClip)
            SysUtils.ShowTip("⚠️ 文档为空，已保留原剪贴板", 1500)
        }
    } else {
        SysUtils.SafeSetClipboard(oldClip)
        SysUtils.ShowTip("⚠️ 未检测到可复制文本", 1500)
    }

    RadialCluster.ExtendDisplay(4000)
}

TriggerPasteAction(*) {
    if !EnsureClipboardReadyForPaste() {
        SysUtils.ShowTip("⚠️ 剪贴板为空，无法粘贴", 1500)
        RadialCluster.ExtendDisplay(4000)
        return
    }

    ActivateTargetEditorWindow()
    SendEditorKeyChord("{Ctrl Down}v{Ctrl Up}")

    SysUtils.ShowTip("📋 已粘贴", 1300)
    RadialCluster.ExtendDisplay(4000)
}

TriggerSelectAllPasteAction(*) {
    if !EnsureClipboardReadyForPaste() {
        SysUtils.ShowTip("⚠️ 剪贴板为空，无法全选粘贴", 1500)
        RadialCluster.ExtendDisplay(4000)
        return
    }

    ActivateTargetEditorWindow()
    SendEditorKeyChord("{Ctrl Down}a{Ctrl Up}", 85)
    SendEditorKeyChord("{Ctrl Down}v{Ctrl Up}")

    SysUtils.ShowTip("📋 已全选并粘贴", 1300)
    RadialCluster.ExtendDisplay(4000)
}

TriggerBackspaceAction(*) {
    ActivateTargetEditorWindow()
    SendEditorKeyChord("{Backspace}")

    SysUtils.ShowTip("⌫ 已退格删除", 1300)
    RadialCluster.ExtendDisplay(4000)
}

TriggerSelectAllBackspaceAction(*) {
    ActivateTargetEditorWindow()
    SendEditorKeyChord("{Ctrl Down}a{Ctrl Up}", 85)
    SendEditorKeyChord("{Backspace}")

    SysUtils.ShowTip("🗑️ 已全选并删除", 1300)
    RadialCluster.ExtendDisplay(4000)
}

; ==============================================================================
;   【Undo / Redo 图标动作：定向送达鼠标当前所在窗口 + 防穿透 + 延长 4 秒展示】
; ==============================================================================

TriggerUndoAction(*) {
    SendUndoRedoToWindowUnderMouse(false)
}

TriggerRedoAction(*) {
    SendUndoRedoToWindowUnderMouse(true)
}

SendUndoRedoToWindowUnderMouse(isRedo := false) {
    global g_LastActiveTargetWin

    oldCoord := A_CoordModeMouse
    CoordMode("Mouse", "Screen")
    MouseGetPos(&mX, &mY)
    CoordMode("Mouse", oldCoord)

    targetHwnd := GetTargetWindowUnderMouse(mX, mY)
    if (!targetHwnd || !WinExist("ahk_id " . targetHwnd)) {
        targetHwnd := (g_LastActiveTargetWin && WinExist("ahk_id " . g_LastActiveTargetWin)) ? g_LastActiveTargetWin : WinActive("A")
    }

    procName := ""
    if (targetHwnd && WinExist("ahk_id " . targetHwnd)) {
        wasActive := (WinActive("A") == targetHwnd)
        if (!wasActive) {
            SysUtils.BringToTop(targetHwnd)
            WinWaitActive("ahk_id " . targetHwnd, , 0.5)
        }
        try procName := StrLower(WinGetProcessName("ahk_id " . targetHwnd))
        if (procName == "code.exe" || procName == "cursor.exe" || procName == "windsurf.exe"
         || procName == "marktext.exe" || procName == "obsidian.exe" || procName == "chrome.exe" || procName == "msedge.exe") {
            Sleep(wasActive ? 35 : 85)
        } else {
            Sleep(wasActive ? 15 : 35)
        }
    }

    if (!isRedo) {
        SendEditorKeyChord("{Ctrl Down}z{Ctrl Up}")
        SysUtils.ShowTip("↩️ 已发送 Undo 至当前窗口", 1300)
    } else {
        if (procName == "code.exe" || procName == "cursor.exe" || procName == "windsurf.exe"
         || procName == "marktext.exe" || procName == "obsidian.exe" || procName == "typora.exe"
         || procName == "notion.exe" || procName == "figma.exe") {
            SendEditorKeyChord("{Ctrl Down}{Shift Down}z{Shift Up}{Ctrl Up}")
        } else {
            SendEditorKeyChord("{Ctrl Down}y{Ctrl Up}")
        }
        SysUtils.ShowTip("↪️ 已发送 Redo 至当前窗口", 1300)
    }

    RadialCluster.ExtendDisplay(4000)
}

GetTargetWindowUnderMouse(screenX, screenY) {
    myPID := ProcessExist()
    desktopHwnd := 0

    static skipClasses := Map(
        "Shell_TrayWnd", true,
        "Shell_SecondaryTrayWnd", true,
        "Windows.UI.Core.CoreWindow", true,
        "XamlExplorerHostIslandWindow", true,
        "TPd6k3yfK9GC8Xa2gUWQYDbrJDfVrQmjhWd", true,
        "MultitaskingViewFrame", true,
        "ForegroundStaging", true
    )

    for hwnd in WinGetList() {
        if !WinExist("ahk_id " . hwnd)
            continue

        try {
            if (WinGetPID("ahk_id " . hwnd) == myPID)
                continue
        } catch {
            continue
        }

        if !DllCall("User32\IsWindowVisible", "Ptr", hwnd)
            continue

        minMax := 0
        try minMax := WinGetMinMax("ahk_id " . hwnd)
        catch
            continue
        if (minMax == -1)
            continue

        cloaked := 0
        DllCall("dwmapi\DwmGetWindowAttribute", "Ptr", hwnd, "UInt", 14, "UInt*", &cloaked, "UInt", 4)
        if (cloaked != 0)
            continue

        exStyle := 0
        try exStyle := WinGetExStyle("ahk_id " . hwnd)
        catch
            continue
        if ((exStyle & 0x00000080) && !(exStyle & 0x00040000))
            continue

        cls := ""
        try cls := WinGetClass("ahk_id " . hwnd)
        if skipClasses.Has(cls)
            continue

        wx := 0, wy := 0, ww := 0, wh := 0
        try WinGetPos(&wx, &wy, &ww, &wh, "ahk_id " . hwnd)
        if (ww <= 0 || wh <= 0)
            continue

        if (screenX >= wx && screenX < (wx + ww) && screenY >= wy && screenY < (wy + wh)) {
            if (cls == "Progman" || cls == "WorkerW") {
                if (!desktopHwnd)
                    desktopHwnd := hwnd
                continue
            }
            return hwnd
        }
    }

    return desktopHwnd
}

TriggerYouGlish(*) {
    global g_LastCopiedText, PATH_Chrome
    RadialCluster.HideAll()

    rawText := Trim(g_LastCopiedText != "" ? g_LastCopiedText : SysUtils.SafeGetClipboard(), " `t`r`n")
    browserExe := FileExist(PATH_Chrome) ? ('"' PATH_Chrome '"') : "chrome.exe"

    if (rawText == "") {
        try {
            Run(browserExe . ' --new-window --app="https://youglish.com/"')
        } catch as err {
            SysUtils.ShowTip("❌ 启动 YouGlish 失败: " . err.Message, 2000)
        }
        return
    }

    encoded := SysUtils.UriEncode(rawText)
    finalUrl := "https://youglish.com/pronounce/" . encoded . "/english"

    try {
        Run(browserExe . ' --new-window --app="' . finalUrl . '"')
    } catch as err {
        SysUtils.ShowTip("❌ 启动 YouGlish 失败: " . err.Message, 2000)
    }
}

TriggerEverythingSearch(*) {
    RadialCluster.HideAll()
    SearchEverythingWithClipboard()
}

SearchEverythingWithClipboard() {
    global APP_Everything, g_LastCopiedText
    if !FileExist(APP_Everything) {
        SysUtils.ShowTip("❌ 未找到 Everything 路径：`n" . APP_Everything, 2000)
        return
    }

    kw := Trim(g_LastCopiedText != "" ? g_LastCopiedText : SysUtils.SafeGetClipboard(), " `t`r`n")
    SplitPath(APP_Everything,, &workDir)

    if (kw != "") {
        Run('"' APP_Everything '" -s "' kw '"', workDir)
        targetWin := "ahk_exe Everything.exe"
        if WinWait(targetWin, , 2) {
            SysUtils.BringToTop(WinExist(targetWin))
        }
    } else {
        SysUtils.SmartRun(APP_Everything)
    }
}

TriggerAnytxtSearch(*) {
    RadialCluster.HideAll()
    SearchAnytxtWithClipboard()
}

SearchAnytxtWithClipboard() {
    global APP_Anytxt, g_LastCopiedText
    if !FileExist(APP_Anytxt) {
        SysUtils.ShowTip("❌ 未找到 AnyTXT 路径：`n" . APP_Anytxt, 2000)
        return
    }

    kw := Trim(g_LastCopiedText != "" ? g_LastCopiedText : SysUtils.SafeGetClipboard(), " `t`r`n")
    SplitPath(APP_Anytxt,, &workDir)

    if (kw != "") {
        safeKw := StrReplace(kw, '"', '\"')
        targetWin := "ahk_exe ATGUI.exe"

        try {
            Run('"' APP_Anytxt '" /s "' safeKw '"', workDir)
            if WinWait(targetWin, , 3) {
                SysUtils.BringToTop(WinExist(targetWin))
            }
        } catch as err {
            SysUtils.ShowTip("❌ AnyTXT 启动失败：" . err.Message, 2500)
        }
    } else {
        SysUtils.SmartRun(APP_Anytxt)
    }
}

TriggerBatchGoogleLens(*) {
    global PORT_GoogleLensService
    RadialCluster.HideAll()

    EnsureLensServerRunning()

    bestDir := GetBestExplorerPath()
    actExplorer := WinActive("ahk_class CabinetWClass")
    selImages := actExplorer ? GetExplorerSelectedImages(actExplorer) : []

    payload := '{"dir": "' . HttpHelper.EscapeJson(bestDir) . '"'
    if (selImages.Length > 0) {
        payload .= ', "selected": ['
        for idx, p in selImages {
            payload .= (idx > 1 ? ', "' : '"') . HttpHelper.EscapeJson(p) . '"'
        }
        payload .= ']'
    }
    payload .= '}'

    port := IsSet(PORT_GoogleLensService) ? PORT_GoogleLensService : "15056"
    res := HttpHelper.PostJson("http://127.0.0.1:" . port . "/show_menu", payload, false, 300)
    if (res == "") {
        Sleep(400)
        res := HttpHelper.PostJson("http://127.0.0.1:" . port . "/show_menu", payload, false, 300)
    }
    if (res == "") {
        SysUtils.ShowTip("⚠️ Google Lens 后台服务未响应 (端口 " . port . ")", -2000)
    }
}

EnsureLensServerRunning() {
    global PORT_GoogleLensService, APP_GoogleLensServerPy
    port := IsSet(PORT_GoogleLensService) ? PORT_GoogleLensService : "15056"

    try {
        http := ComObject("WinHttp.WinHttpRequest.5.1")
        http.Open("GET", "http://127.0.0.1:" . port . "/ping", false)
        http.SetTimeouts(80, 80, 80, 120)
        http.Send()
        if (http.Status == 200)
            return true
    }

    serverScript := IsSet(APP_GoogleLensServerPy) ? APP_GoogleLensServerPy : (A_ScriptDir "\all_for_ahk\google_lens_batch\lens_server.py")
    if !FileExist(serverScript)
        return false

    SplitPath(serverScript,, &workDir)
    pywExe := ResolveValidPythonw(workDir)

    try {
        Run('"' pywExe '" "' serverScript '"', workDir, "Hide")
        Loop 15 {
            Sleep(100)
            try {
                http := ComObject("WinHttp.WinHttpRequest.5.1")
                http.Open("GET", "http://127.0.0.1:" . port . "/ping", false)
                http.SetTimeouts(80, 80, 80, 120)
                http.Send()
                if (http.Status == 200)
                    return true
            }
        }
    }
    return true
}

ResolveValidPythonw(workDir) {
    candidates := [
        workDir "\venv\Scripts\pythonw.exe",
        A_ScriptDir "\venv\Scripts\pythonw.exe",
        A_ScriptDir "\.venv\Scripts\pythonw.exe"
    ]
    for p in candidates {
        if FileExist(p)
            return p
    }

    Loop Files, EnvGet("LOCALAPPDATA") "\Programs\Python\Python*\pythonw.exe", "D" {
        if FileExist(A_LoopFileFullPath)
            return A_LoopFileFullPath
    }
    Loop Files, "C:\Python*\pythonw.exe", "D" {
        if FileExist(A_LoopFileFullPath)
            return A_LoopFileFullPath
    }
    Loop Files, EnvGet("ProgramFiles") "\Python*\pythonw.exe", "D" {
        if FileExist(A_LoopFileFullPath)
            return A_LoopFileFullPath
    }
    return "pythonw.exe"
}

GetExplorerSelectedImages(explorerHwnd) {
    imgList := []
    if (!explorerHwnd || !WinExist("ahk_id " . explorerHwnd))
        return imgList

    try {
        shell := ComObject("Shell.Application")
        fallbackItems := ""

        for win in shell.Windows {
            if !win
                continue
            wHwnd := 0
            try wHwnd := win.HWND
            if (wHwnd != explorerHwnd)
                continue

            sel := ""
            try sel := win.Document.SelectedItems()
            if (!sel || sel.Count == 0)
                continue

            if (fallbackItems == "")
                fallbackItems := sel

            if IsExplorerTabActive(win) {
                fallbackItems := sel
                break
            }
        }

        if (fallbackItems != "") {
            for item in fallbackItems {
                p := item.Path
                if (p != "" && FileExist(p) && !InStr(FileExist(p), "D")) {
                    if RegExMatch(p, "i)\.(png|jpg|jpeg|webp|bmp|gif|jfif)$") {
                        imgList.Push(p)
                    }
                }
            }
        }
    }
    return imgList
}

GetClipboardImageFiles() {
    imgList := []
    if !DllCall("IsClipboardFormatAvailable", "UInt", 15)
        return imgList

    clipText := SysUtils.SafeGetClipboard()
    if (clipText == "")
        return imgList

    Loop Parse, clipText, "`n", "`r" {
        cleanPath := Trim(A_LoopField, ' "`t')
        if (cleanPath != "" && FileExist(cleanPath) && !InStr(FileExist(cleanPath), "D")) {
            if RegExMatch(cleanPath, "i)\.(png|jpg|jpeg|webp|bmp|gif|jfif)$") {
                imgList.Push(cleanPath)
            }
        }
    }
    return imgList
}

````

---

### 24. `Z-Modules\TranslateService.ahk`

* **文件名**：`TranslateService.ahk`
* **相对路径**：`Z-Modules\TranslateService.ahk`
* **绝对路径**：`C:\Users\raymond\Desktop\Hotkey-R\Z-Modules\TranslateService.ahk`
* **文件类型**：AutoHotkey 脚本 (`.ahk`)
* **代码行数**：294 行

````autohotkey
#Requires AutoHotkey v2.0
; ==============================================================================
; 文件: Z-Modules\TranslateService.ahk
; 说明: DeepSeek 翻译与原地替换引擎、纯英词典联动、TTS 播报与生词本原句沉淀
; ==============================================================================

; --- 划词直接翻译并替换 ---
TranslateSelected() {
    global g_TransIsBusy, g_TransTargetHwnd
    if (g_TransIsBusy)
        return
    g_TransIsBusy := true

    try {
        g_TransTargetHwnd := WinExist("A")
        text := GetSelectedTextSafely()
        if (text != "")
            DoTranslateAndReplace(text)
    } finally {
        g_TransIsBusy := false
    }
}

; --- 全文 (Ctrl+A) 翻译并替换 ---
TranslateAll() {
    global g_TransIsBusy, g_TransTargetHwnd
    if (g_TransIsBusy)
        return
    g_TransIsBusy := true

    try {
        g_TransTargetHwnd := WinExist("A")

        if GetKeyState("Shift", "P")
            KeyWait("Shift", "T0.4")
        if GetKeyState("Ctrl", "P")
            KeyWait("Ctrl", "T0.4")

        Send("{Ctrl Up}{Shift Up}{Alt Up}")
        Sleep(40)
        Send("^a")
        Sleep(150)

        text := GetSelectedTextSafely()
        if (text != "")
            DoTranslateAndReplace(text)
    } finally {
        g_TransIsBusy := false
    }
}

GetSelectedTextSafely() {
    if GetKeyState("Shift", "P")
        KeyWait("Shift", "T0.4")
    if GetKeyState("Ctrl", "P")
        KeyWait("Ctrl", "T0.4")

    Send("{Ctrl Up}{Shift Up}{Alt Up}")
    Sleep(30)

    ClipSaved := SysUtils.SafeGetClipboardAll()
    SysUtils.SafeSetClipboard("")

    Send("^c")

    if !ClipWait(0.8, 1) {
        SysUtils.SafeSetClipboard(ClipSaved)
        SysUtils.ShowTip("⚠ 未选中文本", -1500)
        return ""
    }

    return SysUtils.SafeGetClipboard()
}

DoTranslateAndReplace(text) {
    global g_TransOriginalText, g_TransTargetHwnd
    g_TransOriginalText := text

    leadWs := ""
    trailWs := ""
    if RegExMatch(text, "^([ \t\r\n]+)", &mLead)
        leadWs := mLead[1]
    if RegExMatch(text, "([ \t\r\n]+)$", &mTrail)
        trailWs := mTrail[1]

    cleanText := Trim(text, " `t`r`n")
    if (cleanText == "")
        return

    SysUtils.ShowLoading("⏳ 正在翻译...")
    resp := SendTranslateRequest("/translate", cleanText)
    SysUtils.HideLoading()

    if (resp == "") {
        SysUtils.ShowTip("❌ 连接翻译后端失败", -2500)
        return
    }

    translatedText := HttpHelper.ParseJsonResult(resp)
    if (translatedText != "") {
        finalText := leadWs . Trim(translatedText, " `t`r`n") . trailWs

        ClipSaved := SysUtils.SafeGetClipboardAll()
        SysUtils.SafeSetClipboard("")
        SysUtils.SafeSetClipboard(finalText)
        if !ClipWait(1, 1) {
            SysUtils.ShowTip("❌ 剪贴板载入失败", -2000)
            return
        }

        if (g_TransTargetHwnd && WinExist("ahk_id " . g_TransTargetHwnd)) {
            if (WinActive("A") != g_TransTargetHwnd) {
                WinActivate("ahk_id " . g_TransTargetHwnd)
                WinWaitActive("ahk_id " . g_TransTargetHwnd, , 1)
            }
        }

        Send("{Ctrl Up}{Shift Up}{Alt Up}")
        Sleep(30)
        Send("^v")

        Sleep(600)
        SysUtils.SafeSetClipboard(ClipSaved) 
        EnableUndoHook()

        SysUtils.ShowTip("✅ 已翻译并替换 (Ctrl+Z 可撤销)", -2500)
    } else {
        MsgBox("【抓到报错了】Python 后端返回信息如下：`n`n" . resp, "后端报错日志", 16)
        SysUtils.ShowTip("❌ 翻译失败: API 返回异常", -2500)
    }
}

SendTranslateRequest(endpoint, text) {
    global PORT_Translate
    safeText := HttpHelper.EscapeJson(text)
    jsonString := '{"text": "' . safeText . '"}'
    return HttpHelper.PostJson("http://127.0.0.1:" . PORT_Translate . endpoint, jsonString, false, 15000)
}

; --- Ctrl+Z 临时撤销钩子 ---
EnableUndoHook() {
    global g_TransTargetHwnd
    HotIfWinActive("ahk_id " . g_TransTargetHwnd)
    Hotkey("^z", UndoAction, "On")
    SetTimer(DisableUndoHook, -12000)
}

DisableUndoHook() {
    global g_TransTargetHwnd
    SetTimer(DisableUndoHook, 0)
    try {
        HotIfWinActive("ahk_id " . g_TransTargetHwnd)
        Hotkey("^z", "Off")
    }
}

UndoAction(ThisHotkey) {
    global g_TransTargetHwnd
    DisableUndoHook()
    
    if (g_TransTargetHwnd && WinActive("A") != g_TransTargetHwnd)
        WinActivate("ahk_id " . g_TransTargetHwnd)

    Send("{Ctrl Up}{Shift Up}{Alt Up}")
    Sleep(30)
    Send("^z")
    SysUtils.ShowTip("↩️ 已撤销并还原文本", -2000)
}

; --- DeepSeek 直接翻译悬浮窗调用 (端口 54321) ---
TriggerDeepSeekTranslate(*) {
    global g_LastCopiedText
    RadialCluster.HideAll()
    
    targetText := Trim(g_LastCopiedText != "" ? g_LastCopiedText : SysUtils.SafeGetClipboard(), " `t`r`n")
    if (targetText == "")
        return
    
    res := HttpHelper.Post("http://127.0.0.1:54321", targetText)
    if (res == "") {
        SysUtils.ShowTip("⚠️ 呼叫翻译失败，请检查 Python 后台是否已启动！")
    }
}

; --- 纯英英英词典悬浮窗调用 (端口 54325) ---
TriggerEnglishDictLookup(*) {
    global g_LastCopiedText, PORT_EnglishDict, APP_TranslatorEnPy
    RadialCluster.HideAll()
    
    targetText := Trim(g_LastCopiedText != "" ? g_LastCopiedText : SysUtils.SafeGetClipboard(), " `t`r`n")
    if (targetText == "")
        return
    
    res := HttpHelper.Post("http://127.0.0.1:" . PORT_EnglishDict, targetText)
    if (res == "") {
        ; 后台未启动时静默尝试拉起 translator-en.py
        if (IsSet(APP_TranslatorEnPy) && FileExist(APP_TranslatorEnPy)) {
            try {
                SplitPath(APP_TranslatorEnPy,, &workDir)
                pywExe := SysUtils.ResolveValidPythonw(workDir)
                Run('"' pywExe '" "' APP_TranslatorEnPy '"', workDir, "Hide")
                SysUtils.ShowTip("🚀 正在唤醒英英词典后端服务，请稍候...", -2500)
                return
            }
        }
        SysUtils.ShowTip("⚠️ 呼叫英英词典失败，请确认 translator-en.py 已运行于端口 " . PORT_EnglishDict, -2500)
    }
}

; --- 划选文本直接呼叫英英词典 (配合快捷键) ---
EnglishDictSelected() {
    text := GetSelectedTextSafely()
    if (text != "") {
        global g_LastCopiedText := text
        TriggerEnglishDictLookup()
    }
}

; --- 保存原句至生词本 (自动智能分流：中文生词本 or 纯英语境本) ---
TriggerSaveOriginal(*) {
    global g_LastCopiedText, PATH_RecordFlag, PATH_RecordFlagEn, PORT_EnglishDict
    RadialCluster.HideAll()
    
    targetSentence := Trim(g_LastCopiedText != "" ? g_LastCopiedText : SysUtils.SafeGetClipboard(), " `t`r`n")
    if (targetSentence == "") {
        SysUtils.ShowTip("⚠ 划选文本为空，未保存", -1500)
        return
    }

    targetPort := "54321"
    activeFlag := ""
    isEnglish := false

    if (IsSet(PATH_RecordFlagEn) && FileExist(PATH_RecordFlagEn)) {
        targetPort := PORT_EnglishDict
        activeFlag := PATH_RecordFlagEn
        isEnglish := true
    } else if (IsSet(PATH_RecordFlag) && FileExist(PATH_RecordFlag)) {
        targetPort := "54321"
        activeFlag := PATH_RecordFlag
        isEnglish := false
    } else {
        targetPort := "54321"
    }

    resp := HttpHelper.Post("http://127.0.0.1:" . targetPort . "/save_original", targetSentence, "text/plain;charset=UTF-8", false, 5000)
    if (resp != "") {
        if (InStr(resp, "OK") || InStr(resp, "SUCCESS")) {
            tipMsg := isEnglish ? "✅ Context saved to English Notebook!" : "✅ 原句已成功记录至生词本！"
            SysUtils.ShowTip(tipMsg, -2500)
            if (activeFlag != "" && FileExist(activeFlag)) {
                try FileDelete(activeFlag)
            }
        } else {
            SysUtils.ShowTip(resp, -2500)
        }
    } else {
        tipErr := isEnglish ? "⚠ 呼叫保存失败，请检查英英助手后台是否启动！" : "⚠ 呼叫保存失败，请检查 Python 翻译后台是否已启动！"
        SysUtils.ShowTip(tipErr, -2500)
    }
}

; --- Kokoro 与 ChatTTS 语音播报 ---
TriggerKokoroTTS(*) {
    global g_LastCopiedText, PORT_KokoroTTS
    RadialCluster.HideAll()
    
    targetText := Trim(g_LastCopiedText != "" ? g_LastCopiedText : SysUtils.SafeGetClipboard(), " `t`r`n")
    if (targetText == "")
        return
    
    resp := HttpHelper.Post("http://127.0.0.1:" . PORT_KokoroTTS . "/tts", targetText, "text/plain;charset=UTF-8", false, 5000)
    if (resp != "") {
        SysUtils.ShowTip("▶️ 已精准推送至 Kokoro TTS (端口 " . PORT_KokoroTTS . ")", -2000)
    } else {
        SysUtils.ShowTip("⚠️ 呼叫 Kokoro TTS 失败，请检查播放器是否启动！", -2500)
    }
}

TriggerChatTTS(*) {
    global g_LastCopiedText, PORT_ChatTTS
    RadialCluster.HideAll()
    
    targetText := Trim(g_LastCopiedText != "" ? g_LastCopiedText : SysUtils.SafeGetClipboard(), " `t`r`n")
    if (targetText == "")
        return
    
    resp := HttpHelper.Post("http://127.0.0.1:" . PORT_ChatTTS . "/tts", targetText, "text/plain;charset=UTF-8", false, 5000)
    if (resp != "") {
        SysUtils.ShowTip("▶️ 已精准推送至 ChatTTS (端口 " . PORT_ChatTTS . ")", -2000)
    } else {
        SysUtils.ShowTip("⚠️ 呼叫 ChatTTS 失败，请检查播放器是否启动！", -2500)
    }
}
````

---

### 25. `Z-Modules\WindowListManager.ahk`

* **文件名**：`WindowListManager.ahk`
* **相对路径**：`Z-Modules\WindowListManager.ahk`
* **绝对路径**：`C:\Users\raymond\Desktop\Hotkey-R\Z-Modules\WindowListManager.ahk`
* **文件类型**：AutoHotkey 脚本 (`.ahk`)
* **代码行数**：72 行

````autohotkey
#Requires AutoHotkey v2.0
; ==============================================================================
; 文件: Z-Modules\WindowListManager.ahk
; 说明: 桌面窗口列表管理器的 AHK 桥接调度器 (负责唤醒独立 Python 服务与传递鼠标屏幕坐标)
; ==============================================================================

class WindowListManager {
    static Show() {
        global PORT_WindowList
        RadialCluster.HideAll()

        port := IsSet(PORT_WindowList) ? PORT_WindowList : "15058"

        oldCoord := A_CoordModeMouse
        CoordMode("Mouse", "Screen")
        MouseGetPos(&mX, &mY)
        CoordMode("Mouse", oldCoord)

        payload := '{"x": ' . mX . ', "y": ' . mY . '}'
        res := HttpHelper.PostJson("http://127.0.0.1:" . port . "/show", payload, false, 200)
        if (res != "" && InStr(res, "OK"))
            return

        if this.EnsureServerRunning() {
            res2 := HttpHelper.PostJson("http://127.0.0.1:" . port . "/show", payload, false, 400)
            if (res2 != "" && InStr(res2, "OK"))
                return
        }

        SysUtils.ShowTip("?? 桌面窗口列表服务未响应 (端口 " . port . ")", -2000)
    }

    static EnsureServerRunning() {
        global PORT_WindowList, APP_WindowListServerPy
        port := IsSet(PORT_WindowList) ? PORT_WindowList : "15058"

        try {
            http := ComObject("WinHttp.WinHttpRequest.5.1")
            http.Open("GET", "http://127.0.0.1:" . port . "/ping", false)
            http.SetTimeouts(80, 80, 80, 120)
            http.Send()
            if (http.Status == 200)
                return true
        }

        serverScript := IsSet(APP_WindowListServerPy) ? APP_WindowListServerPy : (A_ScriptDir "\Z-Modules\window_list_server.py")
        if !FileExist(serverScript)
            return false

        SplitPath(serverScript,, &workDir)
        pywExe := SysUtils.ResolveValidPythonw(workDir)

        try {
            Run('"' pywExe '" "' serverScript '"', workDir, "Hide")
            Loop 18 {
                Sleep(100)
                try {
                    http := ComObject("WinHttp.WinHttpRequest.5.1")
                    http.Open("GET", "http://127.0.0.1:" . port . "/ping", false)
                    http.SetTimeouts(80, 80, 80, 120)
                    http.Send()
                    if (http.Status == 200)
                        return true
                }
            }
        }
        return false
    }
}

; 全局别名供 RadialCluster 调用
TriggerMonitorWindowList(*) => WindowListManager.Show()
````

---

### 26. `Z-Modules\WindowTileManager.ahk`

* **文件名**：`WindowTileManager.ahk`
* **相对路径**：`Z-Modules\WindowTileManager.ahk`
* **绝对路径**：`C:\Users\raymond\Desktop\Hotkey-R\Z-Modules\WindowTileManager.ahk`
* **文件类型**：AutoHotkey 脚本 (`.ahk`)
* **代码行数**：2867 行

````autohotkey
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
````

---
