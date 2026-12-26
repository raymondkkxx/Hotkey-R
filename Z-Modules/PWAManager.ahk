#Requires AutoHotkey v2.0
; ==============================================================================
; 文件: Z-Modules\PWAManager.ahk
; 说明: PWAManager 模块化重构统一门面入口 (Facade)
;       子模块目录: Z-Modules\pwa-manager\
;       保持对 Hotkey-R.ahk / RadialCluster.ahk 及外部静态调用的完全兼容
; ==============================================================================

#Include %A_LineFile%\..\pwa-manager\PwaConfig.ahk
#Include %A_LineFile%\..\pwa-manager\PwaWindowGuard.ahk
#Include %A_LineFile%\..\pwa-manager\PwaUiaHelper.ahk
#Include %A_LineFile%\..\pwa-manager\PwaUrlExtractor.ahk
#Include %A_LineFile%\..\pwa-manager\PwaSlotTransfer.ahk
#Include %A_LineFile%\..\pwa-manager\PwaModeConverter.ahk

class PWAManager {
    ; --- 可读写状态属性转发 ---
    static registeredHotkeys {
        get => PwaConfig.registeredHotkeys
        set => PwaConfig.registeredHotkeys := value
    }
    static isConverting {
        get => PwaModeConverter.isConverting
        set => PwaModeConverter.isConverting := value
    }

    ; --- 配置读取与动态热键注册 ---
    static Init()                     => PwaConfig.Init()
    static LoadConfigs(cfgPath)       => PwaConfig.LoadConfigs(cfgPath)
    static ParseJsonFallback(content) => PwaConfig.ParseJsonFallback(content)
    static RegisterAll(configs)       => PwaConfig.RegisterAll(configs)

    ; --- 双向互转主调度 ---
    static ToggleChromeAppMode(fromFloatingIcon := false) => PwaModeConverter.ToggleChromeAppMode(fromFloatingIcon)

    ; --- 窗口定位与安全校验 ---
    static ResolveTargetChromeHwnd(fromFloatingIcon := false) => PwaWindowGuard.ResolveTargetChromeHwnd(fromFloatingIcon)
    static IsChromeTopWindow(hwnd)                            => PwaWindowGuard.IsChromeTopWindow(hwnd)
    static ValidateChromeWindow(&hwnd, &errMsg)               => PwaWindowGuard.ValidateChromeWindow(&hwnd, &errMsg)
    static ValidateTargetUrl(url, &errMsg)                    => PwaWindowGuard.ValidateTargetUrl(url, &errMsg)
    static GetAllChromeTopWindows()                           => PwaWindowGuard.GetAllChromeTopWindows()

    ; --- Chromium 无障碍树与 UIA 底层辅助 ---
    static GetChromeRenderHwnds(hwnd)                          => PwaUiaHelper.GetChromeRenderHwnds(hwnd)
    static WakeChromiumAccessibility(hwnd, renderHwnds)        => PwaUiaHelper.WakeChromiumAccessibility(hwnd, renderHwnds)
    static ExtractUrlFromUiaElement(pElem)                     => PwaUiaHelper.ExtractUrlFromUiaElement(pElem)
    static IsUiaElementVisibleOnScreen(pElem)                  => PwaUiaHelper.IsUiaElementVisibleOnScreen(pElem)
    static FindUiaElementByClassName(uia, pRoot, clsName)      => PwaUiaHelper.FindUiaElementByClassName(uia, pRoot, clsName)
    static ReadUiaStringProp(pElem, propId)                    => PwaUiaHelper.ReadUiaStringProp(pElem, propId)

    ; --- 窗口形态识别与多通道 URL 提取 ---
    static DetectModeAndGetUrl(hwnd, &isAppWindow) => PwaUrlExtractor.DetectModeAndGetUrl(hwnd, &isAppWindow)
    static InspectBrowserFrameUia(hwnd, &hasVisibleBrowserChrome, &hasWebAppToolbar, &omniboxUrl)
        => PwaUrlExtractor.InspectBrowserFrameUia(hwnd, &hasVisibleBrowserChrome, &hasWebAppToolbar, &omniboxUrl)
    static ReadDocumentUrlViaUia(hwnd, renderHwnds) => PwaUrlExtractor.ReadDocumentUrlViaUia(hwnd, renderHwnds)
    static ReadUrlViaMsaa(hwnd, renderHwnds)        => PwaUrlExtractor.ReadUrlViaMsaa(hwnd, renderHwnds)
    static ReadPwaUrlViaAppMenuFallback(hwnd)       => PwaUrlExtractor.ReadPwaUrlViaAppMenuFallback(hwnd)
    static ClickChromeMenuCopyUrlItem(uia)          => PwaUrlExtractor.ClickChromeMenuCopyUrlItem(uia)
    static ReadUrlViaAddressBarFallback(hwnd)       => PwaUrlExtractor.ReadUrlViaAddressBarFallback(hwnd)

    ; --- 槽位快照、新窗差集抢占与状态继承 ---
    static CaptureWindowSlotState(hwnd) => PwaSlotTransfer.CaptureWindowSlotState(hwnd)
    static WaitAndClaimNewChromeWindow(existingWins, origHwnd, timeoutMs := 6000)
        => PwaSlotTransfer.WaitAndClaimNewChromeWindow(existingWins, origHwnd, timeoutMs)
    static ApplyInheritedSlotState(newHwnd, origHwnd, state, isClosingOrig := false)
        => PwaSlotTransfer.ApplyInheritedSlotState(newHwnd, origHwnd, state, isClosingOrig)
    static ReassertInheritedSlotState(newHwnd, state)
        => PwaSlotTransfer.ReassertInheritedSlotState(newHwnd, state)
}

; 全局别名供 RadialCluster 悬浮图标 (pwa.png) 调用
TriggerToggleChromeAppMode(*) => PWAManager.ToggleChromeAppMode(true)