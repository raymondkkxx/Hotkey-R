#Requires AutoHotkey v2.0
#SingleInstance Force
ListLines 0
A_MenuMaskKey := "vkE8"  ; 彻底防止松开 Win 键时弹出开始菜单

; ==============================================================================
;                   【零、 系统权限自检与环境提升】
; ==============================================================================
if !A_IsAdmin {
    ahkExe := A_AhkPath
    try {
        if A_IsCompiled
            Run('*RunAs "' A_ScriptFullPath '" /restart')
        else
            Run('*RunAs "' ahkExe '" /restart "' A_ScriptFullPath '"')
    }
    ExitApp()
}

; ==============================================================================
;                   【一、 项目依赖按序包含 (#INCLUDE)】
; ==============================================================================

; --- 1. 配置层 (Settings, Paths, SiteConfigs) ---
#Include Z-Config\Settings.ahk
#Include Z-Config\Paths.ahk
#Include Z-Config\SiteConfigs.ahk

; --- 2. 核心底层库 (SysUtils, HttpHelper, RadialCluster, MultiTap, WindowCycle) ---
#Include Z-Lib\SysUtils.ahk
#Include Z-Lib\HttpHelper.ahk
#Include Z-Lib\RadialCluster.ahk
#Include Z-Lib\MultiTap.ahk
#Include Z-Lib\WindowCycle.ahk
#Include "Z-Modules\FastEscCloseMonitorWindows.ahk"
#Include "Z-Modules\WindowTileManager.ahk"  ; 分屏平铺与新窗口自适应模块

; --- 3. 业务服务层 (ClipboardWatcher, TranslateService, SiteSearch, browser\[SemiconductorSearch, CalcPlot3DSearch, PcbSearch, KuboSearch, AzSearch], ExternalTools, PWAManager, WindowListManager, PromptManager, PinnedClusterManager, NewsManager, PasteImageManager, code-pack) ---
#Include Z-Modules\ClipboardWatcher.ahk
#Include Z-Modules\TranslateService.ahk
#Include Z-Modules\SiteSearch.ahk
#Include Z-Modules\browser\SemiconductorSearch.ahk
#Include Z-Modules\browser\CalcPlot3DSearch.ahk
#Include Z-Modules\browser\PcbSearch.ahk
#Include Z-Modules\browser\KuboSearch.ahk
#Include Z-Modules\browser\AzSearch.ahk
#Include Z-Modules\ExternalTools.ahk
#Include Z-Modules\PWAManager.ahk
#Include Z-Modules\WindowListManager.ahk
#Include Z-Modules\PromptManager.ahk
#Include Z-Modules\PinnedClusterManager.ahk
#Include Z-Modules\NewsManager.ahk
#Include Z-Modules\PasteImageManager.ahk
#Include "Z-Modules\code-pack.ahk"

; --- 4. 键盘/鼠标与快捷键总表 (Hotkeys) ---
#Include Z-Modules\Hotkeys.ahk

; ==============================================================================
;                   【二、 系统初始化与生命周期挂钩】
; ==============================================================================

; 0. 系统托盘自定义图标与点击事件挂载
InitTrayIcon()

; 1. 浮窗集群静态组件预挂载
RadialCluster.Init()

; 2. 注册窗口创建系统级 ShellHook 监听器 (新窗口比例自适应与智能槽位吸附)
WindowTileManager.InitShellHook()

; 3. 全局剪贴板事件监听器
OnClipboardChange((DataType) => ClipboardWatcher.OnClipboardChanged(DataType))

; 4. 站点与电子书网址旗语监听 (Win32 目录变更通知事件驱动，空闲零扫盘)
InitTriggerFlagWatcher()

; 5. 记事本闲置静默自动保存调度器 (3秒心跳)
SetTimer(AutoSaveNotepad, 3000)

; 6. MarkText 最近焦点窗口巡检 (300ms)
SetTimer(TrackActiveMarkText, 300)

; 7. 动态读取并挂载所有 Chrome PWA 应用快捷键
PWAManager.Init()

; 8. 静默预热独立通知中心微服务 (127.0.0.1:15057，非阻塞)
SetTimer(() => SysUtils.EnsureNotificationServerRunning(), -300)

; 9. 非阻塞预热 Google Lens 本地 HTTP 调度服务 (127.0.0.1:15056，消除启动卡死)
SetTimer(() => EnsureLensServerRunning(false), -500)

; 10. 挂载 Google Lens 任务栏托盘左键点击触发监听器 (等同于长按 F8 批量归档)
InitGoogleLensTrayListener()

; 11. 非阻塞预热桌面窗口列表管理器服务 (127.0.0.1:15058)
SetTimer(() => WindowListManager.EnsureServerRunning(false), -800)

; 12. 初始化独立提示词管理器消息监听并非阻塞预热本地服务 (127.0.0.1:15059)
PromptManager.Init()
SetTimer(() => PromptManager.EnsureServerRunning(false), -950)

; 13. 初始化固定置顶悬浮图标窗口消息监听并非阻塞预热本地服务 (127.0.0.1:15060)
PinnedClusterManager.Init()
SetTimer(() => PinnedClusterManager.EnsureServerRunning(false), -1050)

; 14. 非阻塞预热新闻网站集合管理微服务 (127.0.0.1:15061)
SetTimer(() => NewsManager.EnsureServerRunning(false), -1150)

; 15. 非阻塞启动并随主 AHK 重载平滑重启剪贴板图片无损粘贴 PNG 微服务 (127.0.0.1:15062)
SetTimer(() => PasteImageManager.RestartServer(false), -1250)

; 16. 脚本平滑热重载巡检与反馈浮窗
if FileExist(PATH_ReloadFlag) {
    try FileDelete(PATH_ReloadFlag)
    SetTimer(() => SysUtils.ShowReloadSuccessGui(), -150)
}

; ==============================================================================
;                   【三、 托盘事件与底层消息回调】
; ==============================================================================

InitTrayIcon() {
    global ICON_Tray
    if (ICON_Tray != "" && FileExist(ICON_Tray)) {
        try TraySetIcon(ICON_Tray)
    }
    A_IconTip := "Hotkey-R - 点击打开工具集群"

    ; 注册 AHK_NOTIFYICON (0x0404) 消息监听
    OnMessage(0x0404, OnTrayIconNotify)
}

OnTrayIconNotify(wParam, lParam, msg, hwnd) {
    ; 0x0202 = WM_LBUTTONUP (左键弹起，防止拖拽任务栏图标误触)
    if (lParam == 0x0202) {
        SetTimer(() => ClipboardWatcher.ShowFromTray(), -1)
    }
}

InitGoogleLensTrayListener() {
    static msgBatchLens := DllCall("User32\RegisterWindowMessage", "Str", "RAYMOND_TRIGGER_BATCH_LENS", "UInt")
    if (msgBatchLens) {
        OnMessage(msgBatchLens, (*) => SetTimer(() => TriggerBatchGoogleLens(), -1))
    }
}