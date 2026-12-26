#Requires AutoHotkey v2.0
; ==============================================================================
; 文件: Z-Modules\SiteSearch.ahk
; 说明: SiteSearch 模块化重构统一门面入口 (Facade)
;       子模块目录: Z-Modules\sitesearch\
;       保持对 Hotkey-R.ahk / RadialCluster.ahk / PWAManager.ahk / Hotkeys\ 的零改动完全兼容
;       升级: Google Lens 统一采用方案 C (每次新建带标签页的独立 Chrome 窗口 --new-window + 精准 HWND 差集锁定)
; ==============================================================================

#Include %A_LineFile%\..\sitesearch\SsTriggerAndPrompt.ahk
#Include %A_LineFile%\..\sitesearch\SsAiUpload.ahk
#Include %A_LineFile%\..\sitesearch\SsWebSearch.ahk
#Include %A_LineFile%\..\sitesearch\SsGoogleLens.ahk
#Include %A_LineFile%\..\sitesearch\SsEditorActions.ahk
#Include %A_LineFile%\..\sitesearch\SsDesktopTools.ahk