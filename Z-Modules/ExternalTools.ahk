#Requires AutoHotkey v2.0
; ==============================================================================
; 文件: Z-Modules\ExternalTools.ahk
; 说明: ExternalTools 模块化重构统一门面入口 (Facade)
;       子模块目录: Z-Modules\externaltools\
;       保持对 Hotkey-R.ahk / RadialCluster.ahk / PWAManager.ahk / SiteSearch.ahk / Hotkeys\ 的兼容
; ==============================================================================

#Include %A_LineFile%\..\externaltools\EtExplorerAndCommon.ahk
#Include %A_LineFile%\..\externaltools\EtMarkText.ahk
#Include %A_LineFile%\..\externaltools\EtDevTools.ahk
#Include %A_LineFile%\..\externaltools\EtAppLaunchers.ahk
#Include %A_LineFile%\..\externaltools\EtQuickFind.ahk
#Include %A_LineFile%\..\externaltools\EtBrowserAndPwa.ahk