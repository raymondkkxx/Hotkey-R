#Requires AutoHotkey v2.0
; ==============================================================================
; 文件: Z-Modules\Hotkeys.ahk
; 说明: Hotkeys 模块化重构统一门面入口 (Facade)
;       子模块目录: Z-Modules\Hotkeys\
;       保持对 Hotkey-R.ahk 零改动完全兼容
; ==============================================================================

InstallKeybdHook(true, true)  ; 强制将 AHK 键盘钩子置于最前端，优先于 PowerToys FancyZones 拦截 Win+方向键

#Include %A_LineFile%\..\Hotkeys\HkState.ahk
#Include %A_LineFile%\..\Hotkeys\HkFunctionKeys.ahk
#Include %A_LineFile%\..\Hotkeys\HkWindowAndTile.ahk
#Include %A_LineFile%\..\Hotkeys\HkMouseAndSideButtons.ahk
#Include %A_LineFile%\..\Hotkeys\HkMultiTap.ahk
#Include %A_LineFile%\..\Hotkeys\HkPrefixLayers.ahk
#Include %A_LineFile%\..\Hotkeys\HkAutoReload.ahk