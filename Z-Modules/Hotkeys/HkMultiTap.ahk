#Requires AutoHotkey v2.0
; ==============================================================================
; 文件: Z-Modules\Hotkeys\HkMultiTap.ahk
; 说明: 多击与长按核心引擎 (MultiTap) 注册表及全部回调动作
; ==============================================================================

RegisterMultiTap("q",       3, TripleQAction)
RegisterMultiTap("z",       4, QuadZAction)
RegisterMultiTap("e",       4, QuadEAction)
RegisterMultiTap("Space",   4, QuadSpaceAction)
RegisterMultiTap("d",       4, QuadDAction, 280, 200, LongPressDAction, D_LONG_PRESS_MS)

TripleQAction() {
    Send("{Backspace 3}")
    SysUtils.SmartRun(APP_QuickOpenURL)
}

QuadZAction() {
    Send("{Backspace 4}")
    RunChromePWA(URL_ZLibrary)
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