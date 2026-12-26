#Requires AutoHotkey v2.0
; ==============================================================================
; 文件: Z-Lib\radialcluster\RcLayout.ahk
; 说明: 动态计算可见图标紧贴外接矩形、屏幕工作区防溢出裁剪与相对坐标核算
; ==============================================================================

class RcLayout {
    ; --- 动态计算所有可见图标的紧贴外接矩形，四周留出 10px 边距 ---
    static UpdateLayout() {
        global g_AnchorX, g_AnchorY, g_CurrentScale, CFG_RadialIconScale
        global g_MonLeft, g_MonTop, g_MonRight, g_MonBottom

        dpiScale  := (IsSet(g_CurrentScale) && g_CurrentScale > 0) ? g_CurrentScale : 1.0
        iconScale := (IsSet(CFG_RadialIconScale) && CFG_RadialIconScale > 0) ? CFG_RadialIconScale : 1.0
        scale     := dpiScale * iconScale
        pad       := Round(RcState.BG_PADDING * dpiScale)

        minX := 999999, minY := 999999
        maxX := -999999, maxY := -999999
        hasVisible := false

        for id, item in RcState.items {
            if (!item.visible || item.offY >= 230)
                continue

            RcGdipRenderer.CalcItemScaledSize(item, scale)
            relAnchorX := Round(item.offX * scale)
            relAnchorY := Round(item.offY * scale)
            if (item.isSpecialAlign && item.customW > 0) {
                relAnchorX -= item.customW
                relAnchorY -= (item.customH // 2)
            }

            item.tmpX := relAnchorX
            item.tmpY := relAnchorY

            if (relAnchorX < minX)
                minX := relAnchorX
            if (relAnchorY < minY)
                minY := relAnchorY
            if (relAnchorX + item.customW > maxX)
                maxX := relAnchorX + item.customW
            if (relAnchorY + item.customH > maxY)
                maxY := relAnchorY + item.customH

            hasVisible := true
        }

        if (!hasVisible) {
            RcState.canvasW := 0
            RcState.canvasH := 0
            return
        }

        boxLeft   := minX - pad
        boxTop    := minY - pad
        boxRight  := maxX + pad
        boxBottom := maxY + pad

        RcState.canvasW := boxRight - boxLeft
        RcState.canvasH := boxBottom - boxTop
        RcState.originX := -boxLeft
        RcState.originY := -boxTop

        RcState.canvasX := g_AnchorX + boxLeft
        RcState.canvasY := g_AnchorY + boxTop

        if (g_MonRight > g_MonLeft && g_MonBottom > g_MonTop) {
            RcState.canvasX := Max(g_MonLeft, Min(RcState.canvasX, g_MonRight - RcState.canvasW))
            RcState.canvasY := Max(g_MonTop, Min(RcState.canvasY, g_MonBottom - RcState.canvasH))
        }

        for id, item in RcState.items {
            if (!item.visible || item.offY >= 230)
                continue
            item.relX := item.tmpX - boxLeft
            item.relY := item.tmpY - boxTop
        }
    }
}