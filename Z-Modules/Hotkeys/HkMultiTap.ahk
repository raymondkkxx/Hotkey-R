#Requires AutoHotkey v2.0
; ==============================================================================
; 文件: Z-Modules\Hotkeys\HkMultiTap.ahk
; 说明: 多击与长按核心引擎 (MultiTap) 注册表及全部回调动作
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