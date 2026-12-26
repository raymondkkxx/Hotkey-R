#Requires AutoHotkey v2.0
; ==============================================================================
; 文件: Z-Lib\radialcluster\RcHotkeys.ahk
; 说明: 镂空防穿透点击拦截器 (零延迟低开销优化)
; ==============================================================================

#HotIf g_FloatingGuisActive && RcInteraction.IsMouseInPanel()

$LButton:: {
    global g_DragStartX := 0, g_DragStartY := 0, g_DragStartTime := 0, g_DragStartWin := 0
    target := RcInteraction.GetHovered()
    if (target) {
        RcState.ResetBlankClickState()
        KeyWait("LButton")
        global g_DragStartX := 0, g_DragStartY := 0, g_DragStartTime := 0, g_DragStartWin := 0
        target.ExecuteAction()
    } else if (RcInteraction.IsMouseInPanel()) {
        RcInteraction.HandleBlankLeftClickOrDrag()
    } else {
        RcState.ResetBlankClickState()
        Send("{Blind}{LButton down}")
        KeyWait("LButton")
        Send("{Blind}{LButton up}")
    }
}

$RButton:: {
    global g_DragStartX := 0, g_DragStartY := 0, g_DragStartTime := 0, g_DragStartWin := 0, g_RButtonTapCount := 0
    RcState.ResetBlankClickState()
    target := RcInteraction.GetHovered()
    if (target) {
        KeyWait("RButton")
        global g_DragStartX := 0, g_DragStartY := 0, g_DragStartTime := 0, g_DragStartWin := 0, g_RButtonTapCount := 0
        if (target.rAction != "") {
            target.ExecuteRAction()
        } else {
            RcController.HideAll()
        }
    } else if (RcInteraction.IsMouseInPanel()) {
        RcController.HideAll()
        KeyWait("RButton")
        global g_DragStartX := 0, g_DragStartY := 0, g_DragStartTime := 0, g_DragStartWin := 0, g_RButtonTapCount := 0
    } else {
        Send("{Blind}{RButton down}")
        KeyWait("RButton")
        Send("{Blind}{RButton up}")
    }
}

#HotIf