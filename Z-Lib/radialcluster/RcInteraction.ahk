#Requires AutoHotkey v2.0
; ==============================================================================
; 文件: Z-Lib\radialcluster\RcInteraction.ahk
; 说明: 纯内存碰撞检测、圆角外切角剔除与空白处单击/双击/硬件级拖拽交互
; ==============================================================================

class RcInteraction {
    ; --- 校验屏幕坐标是否落在指定图标矩形内 ---
    static IsPointInItem(item, mX, mY) {
        ix := RcState.canvasX + item.relX
        iy := RcState.canvasY + item.relY
        iw := (item.customW > 0) ? item.customW : 44
        ih := (item.customH > 0) ? item.customH : 44
        return (mX >= ix && mX < ix + iw && mY >= iy && mY < iy + ih)
    }

    ; --- 纯内存高速碰撞检测 ---
    static GetHovered() {
        global g_FloatingGuisActive
        if (!g_FloatingGuisActive || !RcState.gui)
            return false

        oldCoord := A_CoordModeMouse
        CoordMode("Mouse", "Screen")
        MouseGetPos(&mX, &mY)
        CoordMode("Mouse", oldCoord)

        hasAnyVisible := false
        for id, item in RcState.items {
            if (item.visible && item.offY < 230) {
                hasAnyVisible := true
                if this.IsPointInItem(item, mX, mY)
                    return item
            }
        }

        if (!hasAnyVisible)
            g_FloatingGuisActive := false

        return false
    }

    ; --- 纯内存检测鼠标是否位于圆角面板有效区域内 (包含图标与空白处，剔除透明圆角外切角) ---
    static IsMouseInPanel() {
        global g_FloatingGuisActive, g_CurrentScale
        if (!g_FloatingGuisActive || !RcState.gui || RcState.canvasW <= 0 || RcState.canvasH <= 0)
            return false

        if (RcState.isDragging)
            return true

        oldCoord := A_CoordModeMouse
        CoordMode("Mouse", "Screen")
        MouseGetPos(&mX, &mY)
        CoordMode("Mouse", oldCoord)

        if (mX < RcState.canvasX || mX >= RcState.canvasX + RcState.canvasW || mY < RcState.canvasY || mY >= RcState.canvasY + RcState.canvasH)
            return false

        ; 命中可见图标直接放行
        for id, item in RcState.items {
            if (item.visible && item.offY < 230) {
                if this.IsPointInItem(item, mX, mY)
                    return true
            }
        }

        ; 圆角四角外切透明区域精确剔除
        scale := (IsSet(g_CurrentScale) && g_CurrentScale > 0) ? g_CurrentScale : 1.0
        r := Min(RcState.BG_CORNER_RADIUS * scale, RcState.canvasW / 2.0, RcState.canvasH / 2.0)
        if (r > 0) {
            lx := mX - RcState.canvasX
            ly := mY - RcState.canvasY
            dx := 0.0, dy := 0.0
            inCornerBox := false

            if (lx < r && ly < r) {
                dx := r - lx, dy := r - ly, inCornerBox := true
            } else if (lx > RcState.canvasW - r && ly < r) {
                dx := lx - (RcState.canvasW - r), dy := r - ly, inCornerBox := true
            } else if (lx < r && ly > RcState.canvasH - r) {
                dx := r - lx, dy := ly - (RcState.canvasH - r), inCornerBox := true
            } else if (lx > RcState.canvasW - r && ly > RcState.canvasH - r) {
                dx := lx - (RcState.canvasW - r), dy := ly - (RcState.canvasH - r), inCornerBox := true
            }

            if (inCornerBox && ((dx * dx + dy * dy) > (r * r)))
                return false
        }

        return true
    }

    ; --- 空白处左键：按住直接拖拽（松手急停、限制在当前显示器工作区内、不抢焦点、无额外视觉反馈、不记忆偏移）；单击不关闭并重置完整周期，快速双击空白处直接隐藏 ---
    static HandleBlankLeftClickOrDrag() {
        global g_FloatingGuisActive, g_AnchorX, g_AnchorY, g_PromptShowX, g_PromptShowY, g_CurrentScale
        global g_MonLeft, g_MonTop, g_MonRight, g_MonBottom
        global g_DragStartX, g_DragStartY, g_DragStartTime, g_DragStartWin

        if (RcState.isDragging || !g_FloatingGuisActive || !RcState.gui)
            return

        oldCoord := A_CoordModeMouse
        CoordMode("Mouse", "Screen")
        MouseGetPos(&startMouseX, &startMouseY)

        clickDownTime := A_TickCount
        scale := (IsSet(g_CurrentScale) && g_CurrentScale > 0) ? g_CurrentScale : 1.0
        dblDist := Max(8, Round(RcState.BLANK_DBLCLICK_MAX_DIST * scale))
        if (RcState.lastBlankClickTime > 0
         && (clickDownTime - RcState.lastBlankClickTime) <= RcState.BLANK_DBLCLICK_MAX_MS
         && Abs(startMouseX - RcState.lastBlankClickX) <= dblDist
         && Abs(startMouseY - RcState.lastBlankClickY) <= dblDist) {
            CoordMode("Mouse", oldCoord)
            RcState.ResetBlankClickState()
            RcController.HideAll()
            KeyWait("LButton")
            g_DragStartX := 0, g_DragStartY := 0, g_DragStartTime := 0, g_DragStartWin := 0
            return
        }

        RcState.isDragging := true
        g_DragStartX := 0, g_DragStartY := 0, g_DragStartTime := 0, g_DragStartWin := 0

        ; 拖拽期间暂停全部自动隐藏计时器
        RcState.ClearItemTimers()
        if (RcState.hideTimerFn != "") {
            SetTimer(RcState.hideTimerFn, 0)
        }

        startCanvasX := RcState.canvasX
        startCanvasY := RcState.canvasY
        lastX := startCanvasX
        lastY := startCanvasY

        ; 锁定当前显示器工作区边界
        monL := g_MonLeft, monT := g_MonTop, monR := g_MonRight, monB := g_MonBottom
        if (monR <= monL || monB <= monT) {
            midX := startCanvasX + (RcState.canvasW // 2)
            midY := startCanvasY + (RcState.canvasH // 2)
            monIdx := MonitorGetPrimary()
            Loop MonitorGetCount() {
                MonitorGetWorkArea(A_Index, &wL, &wT, &wR, &wB)
                if (midX >= wL && midX < wR && midY >= wT && midY < wB) {
                    monIdx := A_Index
                    break
                }
            }
            MonitorGetWorkArea(monIdx, &monL, &monT, &monR, &monB)
            g_MonLeft := monL, g_MonTop := monT, g_MonRight := monR, g_MonBottom := monB
        }

        maxCanvasX := Max(monL, monR - RcState.canvasW)
        maxCanvasY := Max(monT, monB - RcState.canvasH)
        dragThreshold := 4
        hasMoved := false

        try {
            while (GetKeyState("LButton", "P") && g_FloatingGuisActive && RcState.isDragging) {
                MouseGetPos(&curMouseX, &curMouseY)
                dx := curMouseX - startMouseX
                dy := curMouseY - startMouseY

                if (!hasMoved && (Abs(dx) >= dragThreshold || Abs(dy) >= dragThreshold)) {
                    hasMoved := true
                }

                if (hasMoved) {
                    newX := Max(monL, Min(startCanvasX + dx, maxCanvasX))
                    newY := Max(monT, Min(startCanvasY + dy, maxCanvasY))

                    if (newX != lastX || newY != lastY) {
                        RcState.canvasX := newX
                        RcState.canvasY := newY
                        ; SWP_NOSIZE (0x0001) | SWP_NOACTIVATE (0x0010) = 0x0011，硬件级零重绘平移且不抢夺前景焦点
                        DllCall("User32\SetWindowPos", "Ptr", RcState.gui.Hwnd, "Ptr", -1, "Int", newX, "Int", newY, "Int", 0, "Int", 0, "UInt", 0x0011)
                        lastX := newX
                        lastY := newY
                    }
                }
                Sleep(8)
            }
        } finally {
            CoordMode("Mouse", oldCoord)
            RcState.isDragging := false
            g_DragStartX := 0, g_DragStartY := 0, g_DragStartTime := 0, g_DragStartWin := 0

            if (g_FloatingGuisActive && RcState.gui) {
                if (hasMoved) {
                    RcState.ResetBlankClickState()
                    ; 同步本次会话的锚点坐标（供保活图标或点击锁固定时保持当前位置；不记忆偏移，下次呼出重新定位）
                    g_AnchorX := RcState.canvasX + RcState.originX
                    g_AnchorY := RcState.canvasY + RcState.originY
                    g_PromptShowX := g_AnchorX
                    g_PromptShowY := g_AnchorY
                } else if ((A_TickCount - clickDownTime) <= 300) {
                    RcState.lastBlankClickTime := clickDownTime
                    RcState.lastBlankClickX    := startMouseX
                    RcState.lastBlankClickY    := startMouseY
                } else {
                    RcState.ResetBlankClickState()
                }
                ; 无论拖拽松手还是短击空白处，统一重置为一个完整显示周期
                RcState.ScheduleHide(RcState.GetFullDisplayDuration())
            } else {
                RcState.ResetBlankClickState()
            }
        }
    }
}