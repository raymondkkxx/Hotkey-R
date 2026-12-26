#Requires AutoHotkey v2.0
; ==============================================================================
; 文件: Z-Lib\radialcluster\RcItem.ahk
; 说明: 单个悬浮图标数据模型与左右键动作统一执行器
; ==============================================================================

class RcItem {
    __New(id, title, iconPath, offX, offY, action, rAction := "", sizeOpt := "h44 w-1", fallbackText := "", isSpecialAlign := false) {
        this.id             := id
        this.title          := title
        this.iconPath       := iconPath
        this.offX           := offX
        this.offY           := offY
        this.action         := action
        this.rAction        := rAction
        this.sizeOpt        := sizeOpt
        this.fallbackText   := fallbackText
        this.isSpecialAlign := isSpecialAlign
        this.pBitmap        := 0
        this.origW          := 0
        this.origH          := 0
        this.customW        := 0
        this.customH        := 0
        this.relX           := 0
        this.relY           := 0
        this.tmpX           := 0
        this.tmpY           := 0
        this.visible        := false
    }

    RunCallback(cb) {
        if (RcState.IsKeepAliveItem(this.id)) {
            RcController.ExtendDisplay(RcState.GetKeepAliveDuration(this.id))
        } else {
            RcController.HideAll()
        }

        if (cb == "")
            return

        if (Type(cb) == "String") {
            %cb%()
        } else {
            (cb)()
        }
    }

    ExecuteAction()  => this.RunCallback(this.action)
    ExecuteRAction() => this.RunCallback(this.rAction)
}