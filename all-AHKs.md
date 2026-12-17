# Hotkey-R Codebase (完整模块化代码归档)

> **生成时间**：2026-12-17 08:45:43  
> **根目录位置**：`C:\Users\raymond\Desktop\Hotkey-R`  
> **归档文件清单**：共 **38** 个模块与脚本 | 总行数：**23427** 行 | 总大小：**885.93 KB**  

---

## 📑 模块与文件索引 (Table of Contents)

| 序号 | 文件名 | 相对路径 | 文件类型 | 大小 (KB) | 代码行数 |
| :---: | :--- | :--- | :---: | :---: | :---: |
| 01 | `Hotkey-R.ahk` | `Hotkey-R.ahk` | AutoHotkey 脚本 | 5.11 | 134 |
| 02 | `Paths.ahk` | `Z-Config\Paths.ahk` | AutoHotkey 脚本 | 21.27 | 380 |
| 03 | `Settings.ahk` | `Z-Config\Settings.ahk` | AutoHotkey 脚本 | 20.49 | 357 |
| 04 | `SiteConfigs.ahk` | `Z-Config\SiteConfigs.ahk` | AutoHotkey 脚本 | 9.45 | 132 |
| 05 | `launcher_configs.json` | `Z-Config\launcher_configs.json` | JSON 配置文件 | 0.89 | 42 |
| 06 | `pwa_configs.json` | `Z-Config\pwa_configs.json` | JSON 配置文件 | 2.34 | 114 |
| 07 | `HttpHelper.ahk` | `Z-Lib\HttpHelper.ahk` | AutoHotkey 脚本 | 2.89 | 70 |
| 08 | `MultiTap.ahk` | `Z-Lib\MultiTap.ahk` | AutoHotkey 脚本 | 2.93 | 86 |
| 09 | `RadialCluster.ahk` | `Z-Lib\RadialCluster.ahk` | AutoHotkey 脚本 | 60.64 | 1224 |
| 10 | `SysUtils.ahk` | `Z-Lib\SysUtils.ahk` | AutoHotkey 脚本 | 44.91 | 1123 |
| 11 | `WindowCycle.ahk` | `Z-Lib\WindowCycle.ahk` | AutoHotkey 脚本 | 29.35 | 781 |
| 12 | `CalcPlot3DSearch.ahk` | `Z-Modules\CalcPlot3DSearch.ahk` | AutoHotkey 脚本 | 9.72 | 263 |
| 13 | `ClipboardWatcher.ahk` | `Z-Modules\ClipboardWatcher.ahk` | AutoHotkey 脚本 | 18.44 | 461 |
| 14 | `ExternalTools.ahk` | `Z-Modules\ExternalTools.ahk` | AutoHotkey 脚本 | 38.05 | 1206 |
| 15 | `FastEscCloseMonitorWindows.ahk` | `Z-Modules\FastEscCloseMonitorWindows.ahk` | AutoHotkey 脚本 | 9.67 | 262 |
| 16 | `FastEscCloseMonitorWindows_1.ahk` | `Z-Modules\FastEscCloseMonitorWindows_1.ahk` | AutoHotkey 脚本 | 6.93 | 227 |
| 17 | `Hotkeys.ahk` | `Z-Modules\Hotkeys.ahk` | AutoHotkey 脚本 | 76.03 | 2207 |
| 18 | `LauncherManager.ahk` | `Z-Modules\LauncherManager.ahk` | AutoHotkey 脚本 | 6.57 | 192 |
| 19 | `PWAManager.ahk` | `Z-Modules\PWAManager.ahk` | AutoHotkey 脚本 | 44.65 | 1165 |
| 20 | `PinnedClusterManager.ahk` | `Z-Modules\PinnedClusterManager.ahk` | AutoHotkey 脚本 | 9.4 | 263 |
| 21 | `PromptManager.ahk` | `Z-Modules\PromptManager.ahk` | AutoHotkey 脚本 | 11.2 | 307 |
| 22 | `SemiconductorSearch.ahk` | `Z-Modules\SemiconductorSearch.ahk` | AutoHotkey 脚本 | 4.11 | 100 |
| 23 | `SiteSearch.ahk` | `Z-Modules\SiteSearch.ahk` | AutoHotkey 脚本 | 69.81 | 2093 |
| 24 | `TranslateService.ahk` | `Z-Modules\TranslateService.ahk` | AutoHotkey 脚本 | 9.53 | 294 |
| 25 | `WindowListManager.ahk` | `Z-Modules\WindowListManager.ahk` | AutoHotkey 脚本 | 2.54 | 72 |
| 26 | `WindowTileManager.ahk` | `Z-Modules\WindowTileManager.ahk` | AutoHotkey 脚本 | 105.98 | 2867 |
| 27 | `notification_server.py` | `Z-Modules\notification_server.py` | Python 脚本 | 21.82 | 576 |
| 28 | `pinned_cluster_config.json` | `Z-Modules\pinned_cluster_config.json` | JSON 配置文件 | 0.03 | 3 |
| 29 | `pinned_cluster_server.py` | `Z-Modules\pinned_cluster_server.py` | Python 脚本 | 44.63 | 1215 |
| 30 | `window_list_config.json` | `Z-Modules\window_list_config.json` | JSON 配置文件 | 0.05 | 4 |
| 31 | `window_list_server.py` | `Z-Modules\window_list_server.py` | Python 脚本 | 93.93 | 2398 |
| 32 | `icon_layout.py` | `Z-Modules\icon_layout\icon_layout.py` | Python 脚本 | 53.15 | 1386 |
| 33 | `icon_layout_config.json` | `Z-Modules\icon_layout\icon_layout_config.json` | JSON 配置文件 | 0.15 | 8 |
| 34 | `run_test_Python.bat` | `Z-Modules\icon_layout\run_test_Python.bat` | Windows 批处理 | 2.01 | 75 |
| 35 | `run_symbol.vbs` | `Z-Modules\symbol-input\run_symbol.vbs` | VBScript 脚本 | 0.4 | 13 |
| 36 | `run_test_Python.bat` | `Z-Modules\symbol-input\run_test_Python.bat` | Windows 批处理 | 1.8 | 70 |
| 37 | `symbol_input.py` | `Z-Modules\symbol-input\symbol_input.py` | Python 脚本 | 42.82 | 1111 |
| 38 | `symbols_config.json` | `Z-Modules\symbol-input\symbols_config.json` | JSON 配置文件 | 2.26 | 146 |

---

## 💻 代码正文详情

### 01. `Hotkey-R.ahk`

* **文件名**：`Hotkey-R.ahk`
* **相对路径**：`Hotkey-R.ahk`
* **绝对路径**：`C:\Users\raymond\Desktop\Hotkey-R\Hotkey-R.ahk`
* **文件类型**：AutoHotkey 脚本 (`.ahk`)
* **代码行数**：134 行

````autohotkey
﻿#Requires AutoHotkey v2.0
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

; --- 3. 业务服务层 (ClipboardWatcher, TranslateService, SiteSearch, SemiconductorSearch, CalcPlot3DSearch, ExternalTools, PWAManager, WindowListManager, PromptManager, PinnedClusterManager) ---
#Include Z-Modules\ClipboardWatcher.ahk
#Include Z-Modules\TranslateService.ahk
#Include Z-Modules\SiteSearch.ahk
#Include Z-Modules\SemiconductorSearch.ahk
#Include Z-Modules\CalcPlot3DSearch.ahk
#Include Z-Modules\ExternalTools.ahk
#Include Z-Modules\PWAManager.ahk
#Include Z-Modules\WindowListManager.ahk
#Include Z-Modules\PromptManager.ahk
#Include Z-Modules\PinnedClusterManager.ahk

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

; 4. Gemini 管理器即刻触发监听 (150ms 轮询检测旗语文件)
SetTimer(CheckGeminiTriggerFlag, 150)

; 5. 记事本闲置静默自动保存调度器 (3秒心跳)
SetTimer(AutoSaveNotepad, 3000)

; 6. MarkText 最近焦点窗口巡检 (300ms)
SetTimer(TrackActiveMarkText, 300)

; 7. 动态读取并挂载所有 Chrome PWA 应用快捷键
PWAManager.Init()

; 8. 静默预热独立通知中心微服务 (127.0.0.1:15057，消除首次弹窗阻塞)
SetTimer(() => SysUtils.EnsureNotificationServerRunning(), -300)

; 9. 确保 Google Lens 本地 HTTP 调度服务常驻运行 (127.0.0.1:15056)
EnsureLensServerRunning()

; 10. 挂载 Google Lens 任务栏托盘左键点击触发监听器 (等同于长按 F8 批量归档)
InitGoogleLensTrayListener()

; 11. 静默预热桌面窗口列表管理器服务 (127.0.0.1:15058)
SetTimer(() => WindowListManager.EnsureServerRunning(), -800)

; 12. 初始化独立提示词管理器消息监听并静默预热本地服务 (127.0.0.1:15059)
PromptManager.Init()
SetTimer(() => PromptManager.EnsureServerRunning(), -950)

; 13. 初始化固定置顶悬浮图标窗口消息监听并静默预热本地服务 (127.0.0.1:15060)
PinnedClusterManager.Init()
SetTimer(() => PinnedClusterManager.EnsureServerRunning(), -1050)

; 14. 脚本平滑热重载巡检与反馈浮窗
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
````

---

### 02. `Z-Config\Paths.ahk`

* **文件名**：`Paths.ahk`
* **相对路径**：`Z-Config\Paths.ahk`
* **绝对路径**：`C:\Users\raymond\Desktop\Hotkey-R\Z-Config\Paths.ahk`
* **文件类型**：AutoHotkey 脚本 (`.ahk`)
* **代码行数**：380 行

````autohotkey
﻿#Requires AutoHotkey v2.0
; ==============================================================================
; 文件: Z-Config\Paths.ahk
; 说明: 浏览器、应用软件动态寻踪与本地工具脚本路径解析 (零硬编码版)
; ==============================================================================

; --- 动态定位 Chrome 或 Edge 路径 ---
global PATH_Chrome := DetectBrowserPath()

DetectBrowserPath() {
    candidateRegs := [
        "HKEY_CURRENT_USER\Software\Microsoft\Windows\CurrentVersion\App Paths\chrome.exe",
        "HKEY_LOCAL_MACHINE\SOFTWARE\Microsoft\Windows\CurrentVersion\App Paths\chrome.exe"
    ]
    for reg in candidateRegs {
        try {
            path := RegRead(reg)
            if (path != "" && FileExist(path))
                return path
        }
    }

    candidatePaths := [
        EnvGet("LOCALAPPDATA") "\Google\Chrome\Application\chrome.exe",
        EnvGet("ProgramFiles") "\Google\Chrome\Application\chrome.exe",
        EnvGet("ProgramFiles(x86)") "\Google\Chrome\Application\chrome.exe"
    ]
    for path in candidatePaths {
        if (path != "" && FileExist(path))
            return path
    }

    try {
        path := RegRead("HKEY_LOCAL_MACHINE\SOFTWARE\Microsoft\Windows\CurrentVersion\App Paths\msedge.exe")
        if (path != "" && FileExist(path))
            return path
    }
    return DetectEdgePath()
}

; --- Edge 与 Firefox 独立定位 ---
global PATH_Edge := DetectEdgePath()
DetectEdgePath() {
    pf86 := EnvGet("ProgramFiles(x86)")
    pf   := EnvGet("ProgramFiles")
    candidatePaths := [
        (pf86 != "" ? pf86 : A_ProgramFiles) "\Microsoft\Edge\Application\msedge.exe",
        (pf != "" ? pf : A_ProgramFiles) "\Microsoft\Edge\Application\msedge.exe",
        EnvGet("LOCALAPPDATA") "\Microsoft\Edge\Application\msedge.exe"
    ]
    for path in candidatePaths {
        if (path != "" && FileExist(path))
            return path
    }
    try {
        path := RegRead("HKEY_LOCAL_MACHINE\SOFTWARE\Microsoft\Windows\CurrentVersion\App Paths\msedge.exe")
        if (path != "" && FileExist(path))
            return path
    }
    return (pf86 != "" ? pf86 : A_ProgramFiles) "\Microsoft\Edge\Application\msedge.exe"
}

global PATH_Firefox := DetectFirefoxPath()
DetectFirefoxPath() {
    pf   := EnvGet("ProgramFiles")
    pf86 := EnvGet("ProgramFiles(x86)")
    candidatePaths := [
        (pf != "" ? pf : A_ProgramFiles) "\Mozilla Firefox\firefox.exe",
        (pf86 != "" ? pf86 : A_ProgramFiles) "\Mozilla Firefox\firefox.exe",
        EnvGet("LOCALAPPDATA") "\Mozilla Firefox\firefox.exe"
    ]
    for path in candidatePaths {
        if (path != "" && FileExist(path))
            return path
    }
    try {
        path := RegRead("HKEY_LOCAL_MACHINE\SOFTWARE\Microsoft\Windows\CurrentVersion\App Paths\firefox.exe")
        if (path != "" && FileExist(path))
            return path
    }
    return A_ProgramFiles "\Mozilla Firefox\firefox.exe"
}

; --- 独立搜索与提示词前后缀管理器路径配置 ---
global PATH_GeminiPromptBat           := A_ScriptDir "\Z-Python\search-info\search-add-suffix\Gemini\run_gemini_manager.bat"
global PATH_GeminiEditor              := A_ScriptDir "\Z-Python\search-info\search-add-suffix\Gemini\gemini_prompt_manager.py"
global PATH_ActivePrompt              := A_ScriptDir "\Z-Python\search-info\search-add-suffix\Gemini\active_prompt.txt"
global PATH_GeminiHistory             := A_ScriptDir "\Z-Python\search-info\search-add-suffix\Gemini\prompt_history.txt"
global PATH_GeminiTrigger             := A_ScriptDir "\Z-Python\search-info\search-add-suffix\Gemini\trigger_prompt.flag"

global PATH_DouYinPromptBat           := A_ScriptDir "\Z-Python\search-info\search-add-suffix\douyin\run_douyin_manager.bat"
global PATH_DouYinEditor              := A_ScriptDir "\Z-Python\search-info\search-add-suffix\douyin\douyin_prompt_manager.py"
global PATH_DouYinActivePrompt        := A_ScriptDir "\Z-Python\search-info\search-add-suffix\douyin\active_prompt.txt"

global PATH_TikTokPromptBat           := A_ScriptDir "\Z-Python\search-info\search-add-suffix\tiktok\run_tiktok_manager.bat"
global PATH_TikTokEditor              := A_ScriptDir "\Z-Python\search-info\search-add-suffix\tiktok\tiktok_prompt_manager.py"
global PATH_TikTokActivePrompt        := A_ScriptDir "\Z-Python\search-info\search-add-suffix\tiktok\active_prompt.txt"

global PATH_XPromptBat                := A_ScriptDir "\Z-Python\search-info\search-add-suffix\x\run_x_manager.bat"
global PATH_XEditor                   := A_ScriptDir "\Z-Python\search-info\search-add-suffix\x\x_prompt_manager.py"
global PATH_XActivePrompt             := A_ScriptDir "\Z-Python\search-info\search-add-suffix\x\active_prompt.txt"

global PATH_RedditPromptBat           := A_ScriptDir "\Z-Python\search-info\search-add-suffix\reddit\run_reddit_manager.bat"
global PATH_RedditEditor              := A_ScriptDir "\Z-Python\search-info\search-add-suffix\reddit\reddit_prompt_manager.py"
global PATH_RedditActivePrompt        := A_ScriptDir "\Z-Python\search-info\search-add-suffix\reddit\active_prompt.txt"

global PATH_BilibiliPromptBat         := A_ScriptDir "\Z-Python\search-info\search-add-suffix\bilibili\run_bilibili_manager.bat"
global PATH_BilibiliEditor            := A_ScriptDir "\Z-Python\search-info\search-add-suffix\bilibili\bilibili_prompt_manager.py"
global PATH_BilibiliActivePrompt      := A_ScriptDir "\Z-Python\search-info\search-add-suffix\bilibili\active_prompt.txt"

global PATH_XiaohongshuPromptBat      := A_ScriptDir "\Z-Python\search-info\search-add-suffix\xiaohongshu\run_xiaohongshu_manager.bat"
global PATH_XiaohongshuEditor         := A_ScriptDir "\Z-Python\search-info\search-add-suffix\xiaohongshu\xiaohongshu_prompt_manager.py"
global PATH_XiaohongshuActivePrompt   := A_ScriptDir "\Z-Python\search-info\search-add-suffix\xiaohongshu\active_prompt.txt"

global PATH_YouTubePromptBat          := A_ScriptDir "\Z-Python\search-info\search-add-suffix\youtube\run_youtube_manager.bat"
global PATH_YouTubeEditor             := A_ScriptDir "\Z-Python\search-info\search-add-suffix\youtube\youtube_prompt_manager.py"
global PATH_YouTubeActivePrompt       := A_ScriptDir "\Z-Python\search-info\search-add-suffix\youtube\active_prompt.txt"

global PATH_GooglePromptBat           := A_ScriptDir "\Z-Python\search-info\search-add-suffix\google\run_google_manager.bat"
global PATH_GoogleEditor              := A_ScriptDir "\Z-Python\search-info\search-add-suffix\google\google_prompt_manager.py"
global PATH_GoogleActivePrompt        := A_ScriptDir "\Z-Python\search-info\search-add-suffix\google\active_prompt.txt"

global PATH_ZhihuPromptBat            := A_ScriptDir "\Z-Python\search-info\search-add-suffix\zhihu\run_zhihu_manager.bat"
global PATH_ZhihuEditor               := A_ScriptDir "\Z-Python\search-info\search-add-suffix\zhihu\zhihu_prompt_manager.py"
global PATH_ZhihuActivePrompt         := A_ScriptDir "\Z-Python\search-info\search-add-suffix\zhihu\active_prompt.txt"

global PATH_GithubPromptBat           := A_ScriptDir "\Z-Python\search-info\search-add-suffix\github\run_github_manager.bat"
global PATH_GithubEditor              := A_ScriptDir "\Z-Python\search-info\search-add-suffix\github\github_prompt_manager.py"
global PATH_GithubActivePrompt        := A_ScriptDir "\Z-Python\search-info\search-add-suffix\github\active_prompt.txt"

; --- Edge 与 Firefox VBS 静默调用路径 ---
global PATH_EdgePromptVbs             := A_ScriptDir "\Z-Python\search-info\search-add-suffix\edge\run_edge_manager.vbs"
global PATH_EdgePromptBat             := A_ScriptDir "\Z-Python\search-info\search-add-suffix\edge\run_edge_manager.bat"
global PATH_EdgeEditor                := A_ScriptDir "\Z-Python\search-info\search-add-suffix\edge\edge_prompt_manager.py"
global PATH_EdgeActivePrompt          := A_ScriptDir "\Z-Python\search-info\search-add-suffix\edge\active_prompt.txt"

global PATH_FirefoxPromptVbs          := A_ScriptDir "\Z-Python\search-info\search-add-suffix\firefox\run_firefox_manager.vbs"
global PATH_FirefoxPromptBat          := A_ScriptDir "\Z-Python\search-info\search-add-suffix\firefox\run_firefox_manager.bat"
global PATH_FirefoxEditor             := A_ScriptDir "\Z-Python\search-info\search-add-suffix\firefox\firefox_prompt_manager.py"
global PATH_FirefoxActivePrompt       := A_ScriptDir "\Z-Python\search-info\search-add-suffix\firefox\active_prompt.txt"

; --- 聚合搜索专属管理器路径配置 ---
global PATH_QuickAllPromptVbs         := A_ScriptDir "\Z-Python\search-info\search-add-suffix\quick-all\run_quick_all_manager.vbs"
global PATH_QuickAllPromptBat         := A_ScriptDir "\Z-Python\search-info\search-add-suffix\quick-all\run_quick_all_manager.bat"
global PATH_QuickAllEditor            := A_ScriptDir "\Z-Python\search-info\search-add-suffix\quick-all\quick_all_prompt_manager.py"
global PATH_QuickAllActivePrompt      := A_ScriptDir "\Z-Python\search-info\search-add-suffix\quick-all\active_prompt.txt"
global PATH_QuickAllConfig            := A_ScriptDir "\Z-Python\search-info\search-add-suffix\quick-all\config.json"

; --- 国内三大电商平台比价搜索专属管理器路径 ---
global PATH_ShoppingPromptVbs         := A_ScriptDir "\Z-Python\search-info\search-add-suffix\shopping\run_shopping_manager.vbs"
global PATH_ShoppingPromptBat         := A_ScriptDir "\Z-Python\search-info\search-add-suffix\shopping\run_shopping_manager.bat"
global PATH_ShoppingEditor            := A_ScriptDir "\Z-Python\search-info\search-add-suffix\shopping\shopping_prompt_manager.py"
global PATH_ShoppingActivePrompt      := A_ScriptDir "\Z-Python\search-info\search-add-suffix\shopping\active_prompt.txt"

; --- Z-Library 电子书搜索专属管理器路径 ---
global PATH_ZLibraryPromptVbs         := A_ScriptDir "\Z-Python\search-info\search-add-suffix\zlibrary\run_zlibrary_manager.vbs"
global PATH_ZLibraryPromptBat         := A_ScriptDir "\Z-Python\search-info\search-add-suffix\zlibrary\run_zlibrary_manager.bat"
global PATH_ZLibraryEditor            := A_ScriptDir "\Z-Python\search-info\search-add-suffix\zlibrary\zlibrary_prompt_manager.py"
global PATH_ZLibraryActivePrompt      := A_ScriptDir "\Z-Python\search-info\search-add-suffix\zlibrary\active_prompt.txt"

; --- Anna's Archive 电子书搜索专属管理器路径 ---
global PATH_AnnaPromptVbs             := A_ScriptDir "\Z-Python\search-info\search-add-suffix\anna\run_anna_manager.vbs"
global PATH_AnnaPromptBat             := A_ScriptDir "\Z-Python\search-info\search-add-suffix\anna\run_anna_manager.bat"
global PATH_AnnaEditor                := A_ScriptDir "\Z-Python\search-info\search-add-suffix\anna\anna_prompt_manager.py"
global PATH_AnnaActivePrompt          := A_ScriptDir "\Z-Python\search-info\search-add-suffix\anna\active_prompt.txt"

; --- Python 面板快捷更新电子书网址后的热同步旗语 ---
global PATH_UrlReloadFlag             := A_ScriptDir "\Z-Config\url_reload.flag"

; --- PWA 快捷启动管理器专属路径配置 ---
global PATH_PWAConfigs                := A_ScriptDir "\Z-Config\pwa_configs.json"
global PATH_PWAManagerVbs             := A_ScriptDir "\all_for_ahk\pwa_manager\run_pwa_manager.vbs"
global PATH_PWAManagerPy              := A_ScriptDir "\all_for_ahk\pwa_manager\pwa_manager.py"

; --- 程序与文件夹自定义快捷键启动管理器专属路径配置 ---
global PATH_LauncherConfigs           := A_ScriptDir "\Z-Config\launcher_configs.json"
global PATH_LauncherManagerDir        := A_ScriptDir "\all_for_ahk\programNfolder-launcher-manager"
global PATH_LauncherManagerPy         := A_ScriptDir "\all_for_ahk\programNfolder-launcher-manager\launcher_manager.py"
global PATH_LauncherManagerVbs        := A_ScriptDir "\all_for_ahk\programNfolder-launcher-manager\run.vbs"

; --- 常用网络服务 URL ---
global URL_Gemini           := "https://gemini.google.com/app"
global URL_ChatGPT          := "https://chatgpt.com/"
global URL_GoogleLens       := "https://lens.google.com/"
global URL_YouGlish         := "https://youglish.com/"
global URL_DouYin           := "https://www.douyin.com/"
global URL_TikTok           := "https://www.tiktok.com/"
global URL_YouTube          := "https://www.youtube.com/"
global URL_Bilibili         := "https://www.bilibili.com/"
global URL_Xiaohongshu      := "https://www.xiaohongshu.com/"
global URL_Github           := "https://github.com/repos?q=owner%3A%40me+sort%3Aupdated"
global URL_GithubTrending   := "https://github.com/trending"
global URL_GiteeProjects    := "https://gitee.com/dashboard/projects"
global URL_Zhihu            := "https://www.zhihu.com/"
global URL_Reddit           := "https://www.reddit.com/"
global URL_GoogleCalendar   := "https://calendar.google.com/calendar/u/0/r?pli=1"
global URL_Yopu             := "https://yopu.co/explore#view=category&subView=artist"
global URL_X                := "https://x.com/explore"
global URL_Threads          := "https://www.threads.com/?hl=en"
global URL_WPS              := "https://www.kdocs.cn/?show=all"
global URL_WpsSuji          := "https://suji.wps.cn/"
global URL_KnowledgeFXG     := "https://en.knowledgefxg.com/"
global URL_ZLibrary         := "https://1lib.sk/"
global URL_Anna             := "https://annas-archive.gl/"
global URL_Semiee           := "https://www.semiee.com/"
global URL_Szlcsc           := "https://www.szlcsc.com/"
global URL_CalcPlot3D       := "https://c3d.libretexts.org/CalcPlot3D/index.html"

; --- 外部软件动态探测 ---
global APP_Telegram := EnvGet("APPDATA") "\Telegram Desktop\Telegram.exe"
if !FileExist(APP_Telegram) {
    try {
        APP_Telegram := RegRead("HKEY_CURRENT_USER\Software\Classes\tg\shell\open\command")
        APP_Telegram := StrReplace(APP_Telegram, '" "%1"', '')
        APP_Telegram := StrReplace(APP_Telegram, '"', '')
    } catch {
        APP_Telegram := EnvGet("LOCALAPPDATA") "\Programs\Telegram Desktop\Telegram.exe"
    }
}

global APP_Everything := PATH_AppDir "programfiles\Everything\Everything.exe"
if !FileExist(APP_Everything) {
    try APP_Everything := RegRead("HKEY_LOCAL_MACHINE\SOFTWARE\Microsoft\Windows\CurrentVersion\App Paths\Everything.exe")
    catch
        APP_Everything := A_ProgramFiles "\Everything\Everything.exe"
}

global APP_Anytxt := ""
try {
    APP_Anytxt := RegRead("HKEY_LOCAL_MACHINE\SOFTWARE\Classes\Applications\ATGUI.exe\shell\open\command")
    APP_Anytxt := StrReplace(APP_Anytxt, '" "%1"', '') 
    APP_Anytxt := StrReplace(APP_Anytxt, '"', '')
} catch {
    APP_Anytxt := A_ProgramFiles "\Anytxt Searcher\ATGUI.exe"
}

global APP_Obsidian := A_ProgramFiles "\Obsidian\Obsidian.exe"
if !FileExist(APP_Obsidian) {
    candidatePath := EnvGet("LOCALAPPDATA") "\Programs\Obsidian\Obsidian.exe"
    if FileExist(candidatePath)
        APP_Obsidian := candidatePath
}

global APP_MarkText := A_ProgramFiles "\marktext\marktext.exe"
if !FileExist(APP_MarkText) {
    candidateMarkText := [
        EnvGet("LOCALAPPDATA") "\Programs\marktext\MarkText.exe",
        EnvGet("LOCALAPPDATA") "\Programs\MarkText\MarkText.exe",
        EnvGet("ProgramFiles") "\MarkText\MarkText.exe",
        EnvGet("ProgramFiles(x86)") "\MarkText\MarkText.exe"
    ]
    for path in candidateMarkText {
        if (path != "" && FileExist(path)) {
            APP_MarkText := path
            break
        }
    }
}

global APP_VSCode := DetectVSCodePath()
DetectVSCodePath() {
    candidatePaths := [
        EnvGet("LOCALAPPDATA") "\Programs\Microsoft VS Code\Code.exe",
        EnvGet("ProgramFiles") "\Microsoft VS Code\Code.exe",
        EnvGet("ProgramFiles(x86)") "\Microsoft VS Code\Code.exe"
    ]
    for path in candidatePaths {
        if (path != "" && FileExist(path))
            return path
    }
    try {
        reg := RegRead("HKEY_LOCAL_MACHINE\SOFTWARE\Microsoft\Windows\CurrentVersion\App Paths\Code.exe")
        if FileExist(reg)
            return reg
    }
    try {
        reg := RegRead("HKEY_CURRENT_USER\Software\Windows\CurrentVersion\App Paths\Code.exe")
        if FileExist(reg)
            return reg
    }
    return "code"
}

global APP_Notepad          := A_WinDir "\notepad.exe" 
global APP_Ethernet         := A_ScriptDir "\.bat\Toggle_Ethernet.bat"
global APP_Shutdown         := A_ScriptDir "\.bat\shutdown_30second.bat"
global APP_Restart          := A_ScriptDir "\.bat\restart_30second.bat"
global APP_SecurityCenter   := A_ScriptDir "\.bat\kill_windows_security_center.bat"
global APP_KillPython       := A_ScriptDir "\.bat\kill-all-Python.bat"
global APP_FuckIDM          := A_ScriptDir "\.bat\fuck-IDM.bat"
global APP_RerunAnki        := A_ScriptDir "\.bat\rerun_anki.bat"
global APP_StartWithWindows := A_ScriptDir "\.bat\start-with-windows.bat"
global APP_StartupQuickAdd  := A_ScriptDir "\all_for_ahk\startup-quick-Add\run.vbs"
global APP_SymbolInputPy    := A_ScriptDir "\Z-Modules\symbol-input\symbol_input.py"
global APP_Antigravity      := EnvGet("LOCALAPPDATA") "\Programs\antigravity\Antigravity.exe"
global APP_XournalPP        := "C:\Program Files\Xournal++\bin\xournalpp-wrapper.exe"
global APP_WorkBuddy        := "C:\Program Files\WorkBuddy\WorkBuddy.exe"

; --- 动态寻址 Windows 录音机 (自动匹配最新版本号目录) ---
global APP_VoiceRecorder    := DetectVoiceRecorderPath()
DetectVoiceRecorderPath() {
    Loop Files, A_ProgramFiles "\WindowsApps\Microsoft.WindowsSoundRecorder_*", "D" {
        for exeName in ["VoiceRecorder.exe", "SoundRecorder.exe"] {
            exe := A_LoopFileFullPath "\" exeName
            if FileExist(exe)
                return exe
        }
    }
    return ""
}

global APP_KokoroVBS             := A_ScriptDir "\kokoro_tts\run_tts.vbs"
global APP_ChatTTSVBS            := A_ScriptDir "\chattts\run_chattts.vbs"
global APP_QuickOpenURL          := A_ScriptDir "\Z-Python\browser\chrome_quick\run_quickopenURL.vbs"
global APP_QuickStart            := A_ScriptDir "\aaa_QuickStartAllScript.bat"
global APP_CreateShortcut        := A_ScriptDir "\Z-Python\project-create\create_shortcuts\make_shortcuts.py"
global APP_CopyTemplate          := A_ScriptDir "\Z-Python\project-create\copy-developer-template\copy_template.py"
global APP_TranslatorEnPy        := A_ScriptDir "\English-Learning\translator\translator-en\translator-en.py"
global APP_TranslatorCnPy        := A_ScriptDir "\English-Learning\translator\translator-cn\translator-cn.py"
global APP_TranslateReplacePy    := A_ScriptDir "\English-Learning\translator\replace\replace.py"

global APP_AssetsGalleryMd       := A_ScriptDir "\all_for_ahk\pic-md\assets_gallery_md.py"
global APP_CodePacker            := A_ScriptDir "\Z-Python\codes\codes_pack\codes_pack.py"
global APP_CodePackGeneratorVBS  := A_ScriptDir "\Z-Python\codes\code-pack-script-generator\run.vbs"
global APP_CodePackGeneratorPy   := A_ScriptDir "\Z-Python\codes\code-pack-script-generator\code-pack-script-generator.py"
global APP_BatLauncherBuilderVBS := A_ScriptDir "\Z-Python\launcher\bat_launcher_builder\run.vbs"
global APP_BatLauncherBuilderPy  := A_ScriptDir "\Z-Python\launcher\bat_launcher_builder\bat_launcher_builder.py"
global APP_VbsLauncherBuilderVBS := A_ScriptDir "\Z-Python\launcher\vbs_launcher_builder\run.vbs"
global APP_VbsLauncherBuilderPy  := A_ScriptDir "\Z-Python\launcher\vbs_launcher_builder\vbs_launcher_builder.py"
global APP_CreateBlank           := A_ScriptDir "\Z-Python\project-create\create_new_blank\create_blank.py"

global APP_PowerShell := EnvGet("LOCALAPPDATA") "\Microsoft\WindowsApps\wt.exe"
if !FileExist(APP_PowerShell) {
    APP_PowerShell := A_WinDir "\System32\WindowsPowerShell\v1.0\powershell.exe"
}

; --- 本地微服务脚本路径 (全部相对 A_ScriptDir 动态定位) ---
global APP_GoogleLensServerPy    := A_ScriptDir "\English-Learning\image\Google-lens\lens_server.py"
global APP_NotificationServerPy  := A_ScriptDir "\Z-Modules\notification_server.py"
global APP_WindowListServerPy    := A_ScriptDir "\Z-Modules\window_list_server.py"
global APP_PinnedClusterServerPy := A_ScriptDir "\Z-Modules\pinned_cluster_server.py"

global PATH_PromptDir            := A_ScriptDir "\Z-Resources\prompts"
global APP_PromptServerPy        := A_ScriptDir "\Z-Python\AI\prompt-manager\prompt_server.py"

global ICON_Notification         := PATH_AppDir "photo\notification.png"
if !FileExist(ICON_Notification)
    ICON_Notification := A_ScriptDir "\photo\notification.png"

; --- CopyQ 剪贴板管理器路径 ---
global APP_CopyQ := A_ProgramFiles "\CopyQ\copyq.exe"
if !FileExist(APP_CopyQ) {
    candidateCopyQ := [
        EnvGet("ProgramFiles(x86)") "\CopyQ\copyq.exe",
        EnvGet("LOCALAPPDATA") "\Programs\CopyQ\copyq.exe",
        EnvGet("LOCALAPPDATA") "\CopyQ\copyq.exe"
    ]
    for path in candidateCopyQ {
        if (path != "" && FileExist(path)) {
            APP_CopyQ := path
            break
        }
    }
}

; --- 微信输入法快捷方式/程序路径 ---
global APP_WeType := EnvGet("ProgramData") "\Microsoft\Windows\Start Menu\Programs\微信输入法.lnk"
if !FileExist(APP_WeType) {
    candidateWeType := [
        EnvGet("APPDATA") "\Microsoft\Windows\Start Menu\Programs\微信输入法.lnk",
        EnvGet("ProgramFiles") "\Tencent\WeType\WeType.exe",
        EnvGet("ProgramFiles(x86)") "\Tencent\WeType\WeType.exe"
    ]
    for path in candidateWeType {
        if (path != "" && FileExist(path)) {
            APP_WeType := path
            break
        }
    }
}
````

---

### 03. `Z-Config\Settings.ahk`

* **文件名**：`Settings.ahk`
* **相对路径**：`Z-Config\Settings.ahk`
* **绝对路径**：`C:\Users\raymond\Desktop\Hotkey-R\Z-Config\Settings.ahk`
* **文件类型**：AutoHotkey 脚本 (`.ahk`)
* **代码行数**：357 行

````autohotkey
#Requires AutoHotkey v2.0
; ==============================================================================
; 文件: Z-Config\Settings.ahk
; 说明: 全局常数、悬浮图标消失时长、环形浮窗坐标偏移量、死区阈值、窗口关闭黑名单与全局运行时状态锁
; ==============================================================================

A_MaxHotkeysPerInterval := 99000

; --- 悬浮图标自动消失时间配置 (单位: 毫秒 ms，修改保存后自动热重载生效) ---
global CFG_RadialFullDisplayMs      := 5500     ; 完整面板展示时长 (ms)：主动呼出(F1/右键长按/托盘)、拖拽松手、点击空白处或复制/粘贴等保活图标重置周期 (原 4000ms + 1500ms)
global CFG_RadialBriefDisplayMs     := 4000     ; 局部/划词展示时长 (ms)：鼠标划词选中文本、剪贴板自动识别新图片/文件时的展示时长 (原 2500ms + 1500ms)
global CFG_RadialItemDisplayMs      := 3500     ; 单个悬浮图标展示时长 (ms)：单独调用 ShowItem / Show*Icon 时的默认展示时长 (原 2000ms + 1500ms)

; --- 全局环形疏散布局 (12点钟表对称分布，中心死区 ≥90px，图标间距 ≥25px) ---

; [顶部：AI 生产力三核 & 剪贴板图片即时贴图 & 固定置顶锁]
global CFG_PromptManagerOffsetX := -182     ; 独立提示词管理器 (h42)：位于 CopyQ 与 Undo 之间，避免与横向工具栏重叠
global CFG_PromptManagerOffsetY := 38
global CFG_PromptManagerSize    := "h42 w-1"
global CFG_PromptOffsetX        := -180     ; 提示词悬浮窗 (h30)：12点钟偏左 (冠顶外圈)
global CFG_PromptOffsetY        := -93
global CFG_PromptSize           := "h30 w-1"
global CFG_SnipastePasteOffsetX := -100     ; Snipaste 贴图 (h46)：位于 Gemini 左侧紧邻位置
global CFG_SnipastePasteOffsetY := -168
global CFG_SnipastePasteSize    := "h46 w-1"
global CFG_OpenAIOffsetX        := -52      ; OpenAI ChatGPT (h46)：紧邻 Snipaste 贴图右侧与 Gemini 上方，零重叠
global CFG_OpenAIOffsetY        := -170
global CFG_OpenAISize           := "h46 w-1"
global CFG_WeChatOffsetX        := 0        ; 微信 (h46)：位于 OpenAI 右侧，剪贴板传入新图片时同步展示
global CFG_WeChatOffsetY        := -169
global CFG_WeChatSize           := "h46 w-1"
global CFG_GeminiOffsetX        := -81      ; 原生 Gemini (48x48)：12点钟偏右，与 Prompt 对称并排
global CFG_GeminiOffsetY        := -115
global CFG_GeminiSize           := "h49 w-1"
global CFG_PadlockOffsetX       := -210     ; 固定置顶锁 (padlock.png)：位于右上角，紧邻 setting 左侧
global CFG_PadlockOffsetY       := -165
global CFG_PadlockSize          := "h35 w-1"

; [聚合多功能全网搜索中心]
global CFG_QuickAllOffsetX      := -3       ; 聚合搜索 (h44)：12点钟正上方核心带
global CFG_QuickAllOffsetY      := -102
global CFG_QuickAllSize         := "h44 w-1"

; [截屏与贴图组]
global CFG_PixPinOffsetX        := 79       ; PixPin 截图：11点方向偏内圈
global CFG_PixPinOffsetY        := 88
global CFG_PixPinSize           := "h39 w-1"
global CFG_SnipasteOffsetX      := 38       ; Snipaste 贴图：与 PixPin 相邻呼应
global CFG_SnipasteOffsetY      := 86
global CFG_SnipasteSize         := "h42 w-1"

; [OCR 文本识别与 MarkText 摘抄组]
global CFG_OcrOffsetX           := 210      ; 位于 PixPin(71) 顺时针外侧，避免重叠
global CFG_OcrOffsetY           := 485
global CFG_OcrSize              := "h44 w-1"
global CFG_ExcerptOffsetX       := 120      ; 摘抄图标：位于 OCR(119) 顺时针同轴外侧
global CFG_ExcerptOffsetY       := 85
global CFG_ExcerptSize          := "h44 w-1"

; [右上至正右：长/短视频与全网搜索组]
global CFG_YouTubeOffsetX       := 40       ; YouTube (84x84)：11点半至12点方向
global CFG_YouTubeOffsetY       := -50
global CFG_YouTubeSize          := "h40 w-1"
global CFG_GithubOffsetX        := 223      ; GitHub 仓库搜索 (h44)：11点方向，与 YouTube 镜像对称
global CFG_GithubOffsetY        := -108
global CFG_GithubSize           := "h44 w-1"
global CFG_XOffsetX             := 84       ; X (Twitter) (h44)：12点半方向
global CFG_XOffsetY             := -98
global CFG_XSize                := "h36 w-1"
global CFG_TikTokOffsetX        := 126      ; TikTok (h44)：2点方向
global CFG_TikTokOffsetY        := -163
global CFG_TikTokSize           := "h50 w-1"
global CFG_RedditOffsetX        := 38       ; Reddit (h44)：2点方向外圈
global CFG_RedditOffsetY        := -99
global CFG_RedditSize           := "h42 w-1"
global CFG_DouYinOffsetX        := 80       ; 抖音 (h44)：2点半方向
global CFG_DouYinOffsetY        := -153
global CFG_DouYinSize           := "h46 w-1"
global CFG_GoogleOffsetX        := 162      ; Google 搜索 (37x37)：3点半方向
global CFG_GoogleOffsetY        := 40
global CFG_GoogleSize           := "h46 w-1"
global CFG_GoogleImageOffsetX   := 108      ; Google 图片 (h52)：4点钟方向
global CFG_GoogleImageOffsetY   := 40
global CFG_GoogleImageSize      := "h46 w-1"

global CFG_GoogleLensOffsetX    := -155     ; Google Lens 独立镜头：紧邻 Google 图片内侧 (等间距 54px)
global CFG_GoogleLensOffsetY    := -146
global CFG_GoogleLensSize       := "h44 w-1"

; [Edge 与 Firefox 默认引擎浏览器搜索 (紧邻 Google 附近布局)]
global CFG_EdgeOffsetX          := 216      ; Edge 搜索：位于 Google 顺时针外侧
global CFG_EdgeOffsetY          := 40
global CFG_EdgeSize             := "h44 w-1"
global CFG_FirefoxOffsetX       := 311      ; Firefox 搜索：位于 Edge 下方，与全网搜索组呼应
global CFG_FirefoxOffsetY       := 640
global CFG_FirefoxSize          := "h44 w-1"

; [国内三大电商比价搜索：淘宝、闲鱼、京东 (紧邻 Firefox 右侧顺延布局)]
global CFG_ShoppingOffsetX      := 240      ; 电商搜索 (h44)：紧邻 Firefox(213) 顺延外侧
global CFG_ShoppingOffsetY      := -51
global CFG_ShoppingSize         := "h38 w-1"

; [Z-Library 电子书搜索 (紧邻电商搜索右侧顺延布局)]
global CFG_ZLibraryOffsetX      := 182      ; Z-Library (h44)：紧邻 Shopping(203) 右侧顺延
global CFG_ZLibraryOffsetY      := -12
global CFG_ZLibrarySize         := "h49 w-1"

; [Anna's Archive 电子书搜索 (紧邻 Z-Library 右侧水平并排，零重叠)]
global CFG_AnnaOffsetX          := 58       ; Anna's Archive (h44)：紧邻 Z-Library(191, -22) 右侧 51px
global CFG_AnnaOffsetY          := -2
global CFG_AnnaSize             := "h36 w-1"

; [硬件工程师元器件与芯片资料搜索：半岛小芯 + 立创商城]
global CFG_SemiconductorOffsetX := 165      ; 硬件搜索 (h42)：紧邻 Z-Library 右侧、Shopping 下方空位
global CFG_SemiconductorOffsetY := -170
global CFG_SemiconductorSize    := "h62 w-1"

; [3D 数学函数绘图：CalcPlot3D (gi + 全选 + 粘贴)]
global CFG_MathOffsetX          := 209      ; CalcPlot3D 数学绘图 (math.png)：位于 Edge 下方、VS Code 右侧空位
global CFG_MathOffsetY          := 90
global CFG_MathSize             := "h44 w-1"

global CFG_ZhihuOffsetX         := 176      ; 知乎 (h44)：位于 X 与 TikTok 之间
global CFG_ZhihuOffsetY         := -103
global CFG_ZhihuSize            := "h44 w-1"

; [右下至正下：翻译、纯英英英词典与生词本沉淀组]
global CFG_TranslateOffsetX     := -160     ; 中英翻译悬浮窗 (48x48)：5点钟偏外
global CFG_TranslateOffsetY     := -52
global CFG_TranslateSize        := "h46 w-1"
global CFG_EnglishDictOffsetX   := -210     ; 纯英英英词典 (48x48)：紧邻中英翻译左侧，保持黄金交互距
global CFG_EnglishDictOffsetY   := -52
global CFG_EnglishDictSize      := "h44 w-1"
global CFG_OriginalOffsetX      := -265     ; 原句保存 (48x48)：6点钟正下方
global CFG_OriginalOffsetY      := -55
global CFG_OriginalSize         := "h48 w-1"

; [左下至正左：双 TTS 与多模态发音组]
global CFG_KokoroOffsetX        := -208     ; Kokoro TTS (h40)：7点钟方向
global CFG_KokoroOffsetY        := -7
global CFG_KokoroSize           := "h47 w-1"
global CFG_ChatTTSOffsetX       := -48      ; ChatTTS (h55)：8点钟方向
global CFG_ChatTTSOffsetY       := 665
global CFG_ChatTTSSize          := "h38 w-1"
global CFG_YouGlishOffsetX      := -47      ; YouGlish (h32)：9点钟正左侧
global CFG_YouGlishOffsetY      := 17
global CFG_YouGlishSize         := "h34 w-1"

; [左下偏外：本地全文与文件搜索组 (Everything & AnyTXT)]
global CFG_EverythingOffsetX    := -57      ; Everything 悬浮窗 (h40)
global CFG_EverythingOffsetY    := -56
global CFG_EverythingSize       := "h55 w-1"
global CFG_AnytxtOffsetX        := -160     ; AnyTxt 悬浮窗 (h40)
global CFG_AnytxtOffsetY        := 670
global CFG_AnytxtSize           := "h29 w-1"

; [左上/右上内容社区搜索：Bilibili & 小红书]
global CFG_BilibiliOffsetX      := 140      ; Bilibili (h78)：11点钟方向
global CFG_BilibiliOffsetY      := -54
global CFG_BilibiliSize         := "h45 w-1"
global CFG_XiaohongshuOffsetX   := 127      ; 小红书 (h44)：位于 Bilibili 右侧、知乎下方空位
global CFG_XiaohongshuOffsetY   := -102
global CFG_XiaohongshuSize      := "h44 w-1"

; [剪贴板极速查找、复制、粘贴、删除退格、撤销重做与当前屏幕窗口列表管理器]
global CFG_PwaOffsetX           := -11      ; Chrome 标签页与 PWA 应用窗口互转 (h44)：位于窗口列表图标左侧
global CFG_PwaOffsetY           := 85
global CFG_PwaSize            := "h42 w-1"
global CFG_WindowsListOffsetX   := -169     ; 屏幕窗口列表图标 (h44)：位于复制图标左侧空位
global CFG_WindowsListOffsetY   := 81
global CFG_WindowsListSize      := "h48 w-1"
global CFG_FindOffsetX          := -92      ; 查找图标 (find.png, h42)：紧邻复制图标左侧，左键 Ctrl+F 搜索剪贴板文本 / 右键 F3 查找下一个
global CFG_FindOffsetY          := 40
global CFG_FindSize             := "h42 w-1"
global CFG_CopyOffsetX          := -44      ; 复制图标 (h44)：紧邻中心偏下左侧
global CFG_CopyOffsetY          := 40
global CFG_CopySize             := "h42 w-1"
global CFG_PasteOffsetX         := 9        ; 粘贴图标 (h44)：紧邻复制图标右侧
global CFG_PasteOffsetY         := 39
global CFG_PasteSize            := "h44 w-1"
global CFG_BackspaceOffsetX     := 58       ; 删除退格图标 (h44)：位于粘贴图标右侧
global CFG_BackspaceOffsetY     := 41
global CFG_BackspaceSize        := "h41 w-1"
global CFG_UndoOffsetX          := -138     ; 撤销/重做图标 (h42)：位于查找图标左侧，左键Undo / 右键Redo
global CFG_UndoOffsetY          := 40
global CFG_UndoSize             := "h42 w-1"

; [CopyQ 剪贴板历史管理器]
global CFG_CopyQOffsetX         := -226     ; CopyQ 图标 (h44)：位于 PromptManager 左侧空位
global CFG_CopyQOffsetY         := 40
global CFG_CopyQSize            := "h42 w-1"

; [微信输入法快速启动]
global CFG_WeTypeOffsetX        := 168      ; 微信输入法图标 (h44)：位于左下 ChatTTS 左侧空位
global CFG_WeTypeOffsetY        := 662
global CFG_WeTypeSize           := "h44 w-1"

; [脚本暂停控制]
global CFG_PauseOffsetX         := 4        ; 脚本暂停图标 (h44)：左下双 TTS 左侧
global CFG_PauseOffsetY         := 2
global CFG_PauseSize            := "h28 w-1"

; [桌面分屏与窗口控制组 (Maximize / Pin / Desktop / 1~6分屏)]
global CFG_MaximizeOffsetX      := -56      ; 最大化鼠标所在窗口 (maximize.png)：位于 PinWindow 左侧
global CFG_MaximizeOffsetY      := 86
global CFG_MaximizeSize         := "h45 w-1"

global CFG_PinWindowOffsetX     := -115
global CFG_PinWindowOffsetY     := 130
global CFG_PinWindowSize        := "h44 w-1"

global CFG_DesktopOffsetX       := -113     ; 最小化鼠标所在屏幕全部窗口 (desktop.png)：位于 PinWindow 右侧
global CFG_DesktopOffsetY       := 86
global CFG_DesktopSize          := "h42 w-1"

global CFG_Tile1OffsetX         := -67
global CFG_Tile1OffsetY         := 130
global CFG_Tile1Size            := "h44 w-1"

global CFG_Tile2OffsetX         := -25
global CFG_Tile2OffsetY         := 133
global CFG_Tile2Size            := "h44 w-1"

global CFG_Tile3OffsetX         := 28
global CFG_Tile3OffsetY         := 132
global CFG_Tile3Size            := "h44 w-1"

global CFG_Tile4OffsetX         := 69
global CFG_Tile4OffsetY         := 132
global CFG_Tile4Size            := "h44 w-1"

; [1/3 屏宽 5 窗口重叠堆叠 (等同于 F2 + 5)]
global CFG_Tile5OffsetX         := 110
global CFG_Tile5OffsetY         := 130
global CFG_Tile5Size            := "h44 w-1"
global CFG_Stack5SideGap        := 15   ; 每个窗口在其 1/3 槽位内左右各留白 (px)

; [6 槽位居中叠加分屏 (等同于 F2 + 6，紧邻 5.png 右侧)]
global CFG_Tile6OffsetX         := 159
global CFG_Tile6OffsetY         := 130
global CFG_Tile6Size            := "h44 w-1"

; [VS Code 智能打开当前资源管理器目录/桌面 (等同于 ` + v)]
global CFG_VSCodeOffsetX        := 161
global CFG_VSCodeOffsetY        := 88
global CFG_VSCodeSize           := "h44 w-1"

; --- 拖拽与长按阈值 ---
global MIN_DRAG_X                   := 35
global MIN_DRAG_Y                   := 45
global MIN_DRAG_TIME_MS             := 50
global MAX_DRAG_TIME_MS             := 15000
global F3_LONG_PRESS_MS             := 280      ; F3 键长按触发全选粘贴判定阈值 (毫秒，短按为普通粘贴)
global D_LONG_PRESS_MS              := 350      ; d 键长按触发阈值 (毫秒)
global SEMICOLON_LONG_PRESS_MS      := 220      ; 分号键长按判定阈值 (毫秒)
global APOSTROPHE_LONG_PRESS_MS     := 240      ; 单引号键 (') 长按切换输入法判定阈值 (毫秒)
global EQUAL_LONG_PRESS_MS          := 240      ; 等号键 (=) 长按切换输入法判定阈值 (毫秒)
global LBRACKET_LONG_PRESS_MS       := 240      ; 左方括号键 ([) 长按展示提示词面板判定阈值 (毫秒)
global RBUTTON_LONG_PRESS_MS        := 300      ; 鼠标右键长按呼出悬浮图标阈值 (毫秒)
global APPSKEY_SHORT_PRESS_MS       := 250      ; 侧键(AppsKey)短按打开桌面文件夹判定阈值 (毫秒，超过则视为长按不触发)
global APPSKEY_LBUTTON_HOLD_MS      := 260      ; 侧键(AppsKey)+左键长按呼出桌面窗口列表阈值 (毫秒)
global APPSKEY_DEBOUNCE_MS          := 45       ; 侧键(AppsKey)单独短按打开桌面的最小有效按压时长 (毫秒，过滤微动毛刺，不阻塞组合左键拦截)
global APPSKEY_MAX_HOLD_MS          := 3500     ; 侧键(AppsKey)单次按住硬超时上限 (毫秒，超时自动复位状态锁彻底杜绝卡死)
global APPSKEY_RELEASE_COOLDOWN_MS  := 140      ; 侧键(AppsKey)松开后的回弹屏蔽冷却期 (毫秒，防止松开回弹抖动误触发)
global APPSKEY_COMBO_COOLDOWN_MS    := 450      ; 侧键(AppsKey)+左键/右键触发后的冷却时间 (毫秒，防止松手瞬间二次误触发打开桌面)
global APPSKEY_TRAILING_GRACE_MS    := 60       ; 侧键(AppsKey)松开后的组合键宽容窗口 (毫秒，兼容快速连按时侧键先于左/右键几毫秒松开)
global APPSKEY_LBUTTON_MIN_CLICK_MS := 20       ; 侧键组合下左键有效短击最小时长 (毫秒，过滤左键接触毛刺)
global HOME_SHORT_PRESS_MS          := 250      ; 侧键(Home)短按触发鼠标所在窗口回退判定阈值 (毫秒，超过则视为长按不触发)
global HOME_DEBOUNCE_MS             := 55       ; 侧键(Home)按下硬件消抖阈值 (毫秒，低于此值的瞬时脉冲视为微动抖动忽略)
global HOME_MAX_HOLD_MS             := 3500     ; 侧键(Home)单次按住硬超时上限 (毫秒，超时自动复位状态锁彻底杜绝卡死)
global HOME_RELEASE_COOLDOWN_MS     := 140      ; 侧键(Home)松开后的回弹屏蔽冷却期 (毫秒，防止松开回弹抖动误触发浏览器回退)
global HOME_COMBO_COOLDOWN_MS       := 600      ; 侧键(Home)+左键/右键触发截图或提示词后的冷却时间 (毫秒，防止微动连击误触发回退)
global HOME_TRAILING_GRACE_MS       := 50       ; 侧键(Home)松开后的组合键宽容窗口 (毫秒，兼容快速连按时侧键先于左/右键几毫秒松开)
global HOME_LBUTTON_HOLD_MS         := 1150     ; 侧键(Home)+左键长按切换 Google Lens 暂停状态阈值 (毫秒，原 350ms 延长 800ms -> 1150ms)
global HOME_LENS_TOGGLE_TIP_MS      := 750      ; 侧键(Home)+左键长按切换 Google Lens 状态时的短时跟随鼠标通知时长 (毫秒)
global ALT_LBUTTON_SHORT_CLICK_MS   := 260      ; Alt+鼠标左键短击切换槽位窗口判定阈值 (毫秒，超时或拖拽则透传原生左键)
global ALT_LBUTTON_MIN_CLICK_MS     := 20       ; Alt+鼠标左键有效短击最小时长 (毫秒，过滤微动毛刺)
global ALT_COMBO_COOLDOWN_MS        := 200      ; Alt+鼠标左键触发后的冷却时间 (毫秒，防止连击二次误触)
global ARROW_LBUTTON_SHORT_CLICK_MS := 280      ; 方向左/右键+鼠标左键短击判定阈值 (毫秒，超过则视为长按不触发)
global ARROW_UD_LBUTTON_CLICK_MS    := 450      ; 方向上/下键+鼠标左键触发最大化/最小化允许的按键时长上限 (毫秒)
global ARROW_LBUTTON_MIN_CLICK_MS   := 15       ; 方向键组合下左键有效点击最小时长 (毫秒，过滤微动毛刺)
global ARROW_COMBO_COOLDOWN_MS      := 180      ; 方向键+鼠标左键触发后的冷却时间 (毫秒，防止连击误触)
global ARROW_MAX_HOLD_MS            := 2500     ; 方向键组合态最大保持时长 (毫秒，超时自动复位防止丢失 Up 事件后状态粘滞)
global ARROW_POST_MOVE_SUPPRESS_MS  := 220      ; F2/`+方向键触发分屏移动后屏蔽残留硬件连发的抑制窗口 (毫秒)

; --- 本地网络服务端口配置 ---
global PORT_Translate           := "15051"
global PORT_KokoroTTS           := "54322"
global PORT_ChatTTS             := "54323"
global PORT_EnglishDict         := "54325"
global PORT_GoogleLensService   := "15056"  ; Google Lens 本地 HTTP 调度端口
global PORT_Notification        := "15057"  ; 独立通知中心微服务端口
global PORT_WindowList          := "15058"  ; 桌面窗口列表管理微服务端口
global PORT_PromptManager       := "15059"  ; 独立提示词管理微服务端口
global PORT_PinnedCluster       := "15060"  ; 固定置顶悬浮图标窗口微服务端口

; --- 核心路径与临时标记 ---
global PATH_AppDir              := A_ScriptDir "\Z-Resources\"
global PATH_RecordFlag          := A_Temp "\ahk_vocab_record.flag"
global PATH_RecordFlagEn        := A_Temp "\ahk_vocab_en_record.flag"
global PATH_ReloadFlag          := A_Temp "\ahk_reload_success.flag"

; --- 鼠标侧键(Menu)+右键 / 手势快捷关闭黑名单配置 ---
global CFG_CloseBlacklistShowTip := true
global CFG_CloseWindowBlacklist  := [
    {
        processPattern: "i)pecofence",
        mode: "windowless_only",
        allowTitlePatterns: ["i)PecoFence\s*(Settings|设置|設定)"]
    }
]

; --- 全局运行时原子锁与状态变量 ---
global g_IsScriptPaused         := false
global g_SuppressD              := false
global g_FloatingGuisActive     := false
global g_TransOriginalText      := ""
global g_TransTargetHwnd        := 0
global g_TransIsBusy            := false

global g_IsPromptGuiVisible     := false
global g_IsImageReady           := false
global g_IsTextReady            := false
global g_IsManualShowing        := false
global g_PromptShowX            := 0, g_PromptShowY := 0
global g_DragStartX             := 0, g_DragStartY  := 0, g_DragStartTime := 0
global g_DragStartWin           := 0
global g_LastActiveTargetWin    := 0
global g_ClipLastChangeTime     := 0
global g_LastImageCopyTime      := 0
global g_SavedImageClip         := ""
global g_LastCopiedText         := ""
global g_PriorClipboardAll      := ""
global g_PriorClipboardText     := ""

global g_AnchorX                := 0
global g_AnchorY                := 0
global g_CurrentScale           := 1.0

; --- 鼠标左键长按状态感知标记 (防止长按左键误触发右键长按功能) ---
global g_LastLButtonUpTime      := 0
global g_LastLButtonHoldDuration:= 0

; --- 显示器物理边界全局变量 ---
global g_MonLeft                := 0
global g_MonTop                 := 0
global g_MonRight               := 0
global g_MonBottom              := 0

; MarkText 最近使用窗口句柄缓存
global g_LastMarkTextHwnd       := 0

; 窗口轮换引擎状态
global g_CycleWinList           := []
global g_CycleIndex             := 0
global g_CycleLastTick          := 0
global g_CycleMonitor           := 0
````

---

### 04. `Z-Config\SiteConfigs.ahk`

* **文件名**：`SiteConfigs.ahk`
* **相对路径**：`Z-Config\SiteConfigs.ahk`
* **绝对路径**：`C:\Users\raymond\Desktop\Hotkey-R\Z-Config\SiteConfigs.ahk`
* **文件类型**：AutoHotkey 脚本 (`.ahk`)
* **代码行数**：132 行

````autohotkey
﻿#Requires AutoHotkey v2.0
; ==============================================================================
; 文件: Z-Config\SiteConfigs.ahk
; 说明: 多网站提示词搜索调度字典及图标多级动态寻踪 (零硬编码版)
; ==============================================================================

global SITE_CONFIGS := Map(
    "gemini",        { dir: "Gemini",        bat: PATH_GeminiPromptBat,      py: PATH_GeminiEditor,      prompt: PATH_ActivePrompt,            name: "Gemini" },
    "douyin",        { dir: "douyin",        bat: PATH_DouYinPromptBat,      py: PATH_DouYinEditor,      prompt: PATH_DouYinActivePrompt,      name: "抖音",     url: "https://www.douyin.com/search/{q}",         app: true },
    "tiktok",        { dir: "tiktok",        bat: PATH_TikTokPromptBat,      py: PATH_TikTokEditor,      prompt: PATH_TikTokActivePrompt,      name: "TikTok",   url: "https://www.tiktok.com/search?q={q}",         app: true },
    "x",             { dir: "x",             bat: PATH_XPromptBat,           py: PATH_XEditor,           prompt: PATH_XActivePrompt,           name: "X",        url: "https://x.com/search?q={q}",                app: true },
    "reddit",        { dir: "reddit",        bat: PATH_RedditPromptBat,      py: PATH_RedditEditor,      prompt: PATH_RedditActivePrompt,      name: "Reddit",   url: "https://www.reddit.com/search/?q={q}",      app: true },
    "bilibili",      { dir: "bilibili",      bat: PATH_BilibiliPromptBat,    py: PATH_BilibiliEditor,    prompt: PATH_BilibiliActivePrompt,    name: "Bilibili", url: "https://search.bilibili.com/all?keyword={q}", app: true },
    "xiaohongshu",   { dir: "xiaohongshu",   bat: PATH_XiaohongshuPromptBat, py: PATH_XiaohongshuEditor, prompt: PATH_XiaohongshuActivePrompt, name: "小红书",   url: "https://www.xiaohongshu.com/search_result?keyword={q}&source=web_search_result_notes", app: true },
    "youtube",       { dir: "youtube",       bat: PATH_YouTubePromptBat,     py: PATH_YouTubeEditor,     prompt: PATH_YouTubeActivePrompt,     name: "YouTube",  url: "https://www.youtube.com/results?search_query={q}", app: true },
    "github",        { dir: "github",        bat: PATH_GithubPromptBat,      py: PATH_GithubEditor,      prompt: PATH_GithubActivePrompt,      name: "GitHub",   url: "https://github.com/search?q={q}&type=repositories", app: true },
    "zhihu",         { dir: "zhihu",         bat: PATH_ZhihuPromptBat,       py: PATH_ZhihuEditor,       prompt: PATH_ZhihuActivePrompt,       name: "知乎",     url: "https://www.zhihu.com/search?type=content&q={q}", app: true },
    "google",        { dir: "google",        bat: PATH_GooglePromptBat,      py: PATH_GoogleEditor,      prompt: PATH_GoogleActivePrompt,      name: "Google",   url: "https://www.google.com/search?q={q}",       app: false },
    "edge",          { dir: "edge",          vbs: PATH_EdgePromptVbs,        bat: PATH_EdgePromptBat,        py: PATH_EdgeEditor,        prompt: PATH_EdgeActivePrompt,        name: "Edge",     url: "", app: false },
    "firefox",       { dir: "firefox",       vbs: PATH_FirefoxPromptVbs,     bat: PATH_FirefoxPromptBat,     py: PATH_FirefoxEditor,     prompt: PATH_FirefoxActivePrompt,     name: "Firefox",  url: "", app: false },
    "quick-all",     { dir: "quick-all",     vbs: PATH_QuickAllPromptVbs,    bat: PATH_QuickAllPromptBat,    py: PATH_QuickAllEditor,    prompt: PATH_QuickAllActivePrompt,    name: "聚合搜索", url: "", app: false },
    "shopping",      { dir: "shopping",      vbs: PATH_ShoppingPromptVbs,    bat: PATH_ShoppingPromptBat,    py: PATH_ShoppingEditor,    prompt: PATH_ShoppingActivePrompt,    name: "电商搜索", url: "", app: false },
    "zlibrary",      { dir: "zlibrary",      vbs: PATH_ZLibraryPromptVbs,    bat: PATH_ZLibraryPromptBat,    py: PATH_ZLibraryEditor,    prompt: PATH_ZLibraryActivePrompt,    name: "Z-Library", url: "https://1lib.sk/s/{q}", app: false },
    "anna",          { dir: "anna",          vbs: PATH_AnnaPromptVbs,        bat: PATH_AnnaPromptBat,        py: PATH_AnnaEditor,        prompt: PATH_AnnaActivePrompt,        name: "Anna's Archive", url: "https://annas-archive.gl/search?q={q}", app: false },
    "semiconductor", { dir: "semiconductor", vbs: "", bat: "", py: "", prompt: "", name: "硬件搜索", url: "", app: false },
    "math",          { dir: "math",          vbs: "", bat: "", py: "", prompt: "", name: "CalcPlot3D", url: "https://c3d.libretexts.org/CalcPlot3D/index.html", app: false }
)

; --- 通用图标多级动态寻踪器 (仅基于相对路径，不依赖任何用户名) ---
ResolveIconPath(fileName, extraPaths*) {
    global PATH_AppDir
    candidates := [
        PATH_AppDir "photo\" fileName,
        A_ScriptDir "\Z-Resources\photo\" fileName,
        A_ScriptDir "\photo\" fileName,
        A_ScriptDir "\" fileName
    ]
    for p in extraPaths {
        if (p != "")
            candidates.Push(p)
    }
    for p in candidates {
        if (p != "" && FileExist(p))
            return p
    }
    return PATH_AppDir "photo\" fileName
}

; --- 系统托盘自定义图标 ---
global ICON_Tray          := ResolveIconPath("raymond.png", PATH_AppDir "photo\tray.png")

; --- AI 生产力与悬浮控制锁图标 ---
global ICON_Prompt        := ResolveIconPath("gemini_prompt.png")
global ICON_Gemini        := ResolveIconPath("gemini.png")
global ICON_Padlock       := ResolveIconPath("padlock.png")
global ICON_OpenAI        := ResolveIconPath("openai.png")
global ICON_PromptManager := ResolveIconPath("prompt.png", A_ScriptDir "\Z-Resources\prompts\prompt.png")
global ICON_SnipastePaste := ResolveIconPath("snipaste-paste.png")
global ICON_WindowsList   := ResolveIconPath("windows.png")

; --- 聚合搜索与垂直站点图标 ---
global ICON_QuickAll      := ResolveIconPath("quick-all.png")
global ICON_Shopping      := ResolveIconPath("shopping.png")
global ICON_ZLibrary      := ResolveIconPath("zlibrary.png")
global ICON_Anna          := ResolveIconPath("anna.png")
global ICON_Semiconductor := ResolveIconPath("semiconductor.png")
global ICON_Math          := ResolveIconPath("math.png")
global ICON_PixPin        := ResolveIconPath("pixpin.png")
global ICON_Snipaste      := ResolveIconPath("snipaste.png")
global ICON_DouYin        := ResolveIconPath("douyin.png")
global ICON_TikTok        := ResolveIconPath("tiktok.png")
global ICON_Zhihu         := ResolveIconPath("zhihu.png")
global ICON_X             := ResolveIconPath("x.png")
global ICON_Reddit        := ResolveIconPath("reddit.png")
global ICON_Bilibili      := ResolveIconPath("bilibili.png")
global ICON_Xiaohongshu   := ResolveIconPath("xiaohongshu.png")
global ICON_Github        := ResolveIconPath("github.png")

global ICON_YouTube := ResolveIconPath("youtube.png")
if !FileExist(ICON_YouTube) {
    Loop Files, A_ScriptDir "\*youtube*.png", "R" {
        ICON_YouTube := A_LoopFileFullPath
        break
    }
}

; --- 搜索引擎与视觉识别图标 ---
global ICON_Google        := ResolveIconPath("google.png")
global ICON_GoogleImage   := ResolveIconPath("google_image.png")
global ICON_GoogleLens    := ResolveIconPath("google-lens.png", PATH_AppDir "photo\google_lens.png")
global ICON_Edge          := ResolveIconPath("edge.png")
global ICON_Firefox       := ResolveIconPath("firefox.png")

; --- 翻译、词典与发音图标 ---
global ICON_Translate     := ResolveIconPath("translator.png")
global ICON_EnglishDict   := ResolveIconPath(
    "translator-English.png",
    A_ScriptDir "\English-Learning\translator\translator-en\photo\translator-English.png",
    A_ScriptDir "\English-Learning\translator\translator-en\translator-English.png"
)
global ICON_YouGlish      := ResolveIconPath("youglish_auto_load.png")
global ICON_Original      := ResolveIconPath("original.png")
global ICON_KokoroTTS     := ResolveIconPath("kokoro-tts-player.png", PATH_AppDir "photo\tts.png")
global ICON_ChatTTS       := ResolveIconPath("chat-tts-player.png", PATH_AppDir "photo\tts.png")

; --- 本地检索与效率工具图标 ---
global ICON_Everything    := ResolveIconPath("everything.png", PATH_AppDir "photo\search.png")
global ICON_Anytxt        := ResolveIconPath("anytxt.png", PATH_AppDir "photo\search.png")
global ICON_Ocr           := ResolveIconPath("ocr.png")
global ICON_Excerpt       := ResolveIconPath("excerpt.png")
global ICON_CopyQ         := ResolveIconPath("copyq.png")
global ICON_WeType        := ResolveIconPath("wetype.png")
global ICON_WeChat        := ResolveIconPath("wechat.png")
global ICON_VSCode        := ResolveIconPath("vscode.png")
global ICON_Pwa           := ResolveIconPath("pwa.png")

; --- 编辑操作与窗口分屏控制图标 ---
global ICON_Find          := ResolveIconPath("find.png")
global ICON_Copy          := ResolveIconPath("copy.png")
global ICON_Paste         := ResolveIconPath("paste.png")
global ICON_Backspace     := ResolveIconPath("backspace.png")
global ICON_Undo          := ResolveIconPath("undo.png")
global ICON_Pause         := ResolveIconPath("ahk-pause.png")
global ICON_Maximize      := ResolveIconPath("maximize.png")
global ICON_Desktop       := ResolveIconPath("desktop.png")
global ICON_PinWindow     := ResolveIconPath("thunbtack.png")
global ICON_Tile1         := ResolveIconPath("1.png")
global ICON_Tile2         := ResolveIconPath("2.png")
global ICON_Tile3         := ResolveIconPath("3.png")
global ICON_Tile4         := ResolveIconPath("4.png")
global ICON_Tile5         := ResolveIconPath("5.png")
global ICON_Tile6         := ResolveIconPath("6.png")
````

---

### 05. `Z-Config\launcher_configs.json`

* **文件名**：`launcher_configs.json`
* **相对路径**：`Z-Config\launcher_configs.json`
* **绝对路径**：`C:\Users\raymond\Desktop\Hotkey-R\Z-Config\launcher_configs.json`
* **文件类型**：JSON 配置文件 (`.json`)
* **代码行数**：42 行

````json
[
  {
    "name": "Desktop Folder",
    "prefix": "F2",
    "key": "d",
    "type": "folder",
    "target": "${DESKTOP}",
    "enabled": true
  },
  {
    "name": "Start Menu Programs",
    "prefix": "F2",
    "key": "p",
    "type": "folder",
    "target": "${PROGRAMDATA}\\Microsoft\\Windows\\Start Menu\\Programs",
    "enabled": true
  },
  {
    "name": "Hotkey Project Root",
    "prefix": "F2",
    "key": "r",
    "type": "folder",
    "target": "${PROJECT_ROOT}",
    "enabled": true
  },
  {
    "name": "Quick Start All Script",
    "prefix": "F2",
    "key": "a",
    "type": "program",
    "target": "${PROJECT_ROOT}\\aaa_QuickStartAllScript.bat",
    "enabled": true
  },
  {
    "name": "Antigravity",
    "prefix": "`",
    "key": "a",
    "type": "program",
    "target": "${LOCALAPPDATA}\\Programs\\antigravity\\Antigravity.exe",
    "enabled": true
  }
]
````

---

### 06. `Z-Config\pwa_configs.json`

* **文件名**：`pwa_configs.json`
* **相对路径**：`Z-Config\pwa_configs.json`
* **绝对路径**：`C:\Users\raymond\Desktop\Hotkey-R\Z-Config\pwa_configs.json`
* **文件类型**：JSON 配置文件 (`.json`)
* **代码行数**：114 行

````json
[
  {
    "name": "ChatGPT",
    "prefix": "`",
    "key": "o",
    "url": "https://chatgpt.com/",
    "enabled": true
  },
  {
    "name": "Gemini",
    "prefix": "`",
    "key": "2",
    "url": "https://gemini.google.com/app",
    "enabled": true
  },
  {
    "name": "GitHub Repos",
    "prefix": "`",
    "key": "3",
    "url": "https://github.com/repos?q=owner%3A%40me+sort%3Aupdated",
    "enabled": true
  },
  {
    "name": "Gitee Projects",
    "prefix": "`",
    "key": "4",
    "url": "https://gitee.com/dashboard/projects",
    "enabled": true
  },
  {
    "name": "YouTube",
    "prefix": "`",
    "key": "5",
    "url": "https://www.youtube.com/",
    "enabled": true
  },
  {
    "name": "Bilibili",
    "prefix": "`",
    "key": "6",
    "url": "https://www.bilibili.com/",
    "enabled": true
  },
  {
    "name": "抖音 (DouYin)",
    "prefix": "`",
    "key": "7",
    "url": "https://www.douyin.com/user/self?from_tab_name=main&showSubTab=favorite_folder&showTab=favorite_collection",
    "enabled": true
  },
  {
    "name": "有谱么 (Yopu)",
    "prefix": "`",
    "key": "m",
    "url": "https://yopu.co/explore#view=category&subView=artist",
    "enabled": true
  },
  {
    "name": "X (Twitter)",
    "prefix": "`",
    "key": "x",
    "url": "https://x.com/explore",
    "enabled": true
  },
  {
    "name": "Threads",
    "prefix": "`",
    "key": "t",
    "url": "https://www.threads.com/?hl=en",
    "enabled": true
  },
  {
    "name": "知乎 (Zhihu)",
    "prefix": "`",
    "key": "z",
    "url": "https://www.zhihu.com/",
    "enabled": true
  },
  {
    "name": "WPS 协作",
    "prefix": "\\",
    "key": "w",
    "url": "https://www.kdocs.cn/?show=all",
    "enabled": true
  },
  {
    "name": "FXG Knowledge",
    "prefix": "`",
    "key": "e",
    "url": "https://en.knowledgefxg.com/",
    "enabled": true
  },
  {
    "name": "Diagrams.net (Draw.io)",
    "prefix": "`",
    "key": "d",
    "url": "https://app.diagrams.net/",
    "enabled": true
  },
  {
    "name": "Reddit",
    "prefix": "\\",
    "key": "r",
    "url": "https://www.reddit.com/",
    "enabled": true
  },
  {
    "name": "Google Calendar",
    "prefix": "F2",
    "key": "c",
    "url": "https://calendar.google.com/calendar/u/0/r?pli=1",
    "enabled": false
  }
]
````

---

### 07. `Z-Lib\HttpHelper.ahk`

* **文件名**：`HttpHelper.ahk`
* **相对路径**：`Z-Lib\HttpHelper.ahk`
* **绝对路径**：`C:\Users\raymond\Desktop\Hotkey-R\Z-Lib\HttpHelper.ahk`
* **文件类型**：AutoHotkey 脚本 (`.ahk`)
* **代码行数**：70 行

````autohotkey
#Requires AutoHotkey v2.0
; ==============================================================================
; 文件: Lib\HttpHelper.ahk
; 说明: 统一 HTTP 请求工具，将 WinHttp 与内存级 UTF-8 二进制 Array 深度封装
; ==============================================================================

class HttpHelper {
    ; --- 发送 POST 请求 (支持纯文本/二进制流与同步/异步) ---
    static Post(url, payload, contentType := "text/plain;charset=UTF-8", isAsync := false, timeoutMs := 5000) {
        try {
            http := ComObject("WinHttp.WinHttpRequest.5.1")
            http.Open("POST", url, isAsync)
            http.SetRequestHeader("Content-Type", contentType)
            if (!isAsync) {
                http.SetTimeouts(2000, 2000, timeoutMs, timeoutMs)
            }

            ; 内存 UTF-8 安全安全数组流转换 (彻底规避乱码与字符截断)
            utf8BytesLen := StrPut(payload, "UTF-8") - 1
            safeArray := ComObjArray(0x11, utf8BytesLen)
            buf := Buffer(utf8BytesLen + 1)
            StrPut(payload, buf, "UTF-8")
            Loop utf8BytesLen {
                safeArray[A_Index - 1] := NumGet(buf, A_Index - 1, "UChar")
            }

            http.Send(safeArray)
            return isAsync ? true : http.ResponseText
        } catch {
            return ""
        }
    }

    ; --- 发送 JSON POST 请求 ---
    static PostJson(url, jsonString, isAsync := false, timeoutMs := 15000) {
        return this.Post(url, jsonString, "application/json; charset=utf-8", isAsync, timeoutMs)
    }

    ; --- 字符串安全 JSON 转义 ---
    static EscapeJson(text) {
        safeText := StrReplace(text, "\", "\\")
        safeText := StrReplace(safeText, '"', '\"')
        safeText := StrReplace(safeText, "`n", "\n")
        safeText := StrReplace(safeText, "`r", "\r")
        safeText := StrReplace(safeText, "`t", "\t")
        safeText := StrReplace(safeText, Chr(8), "\b")
        safeText := StrReplace(safeText, Chr(12), "\f")
        return RegExReplace(safeText, "[\x00-\x07\x0B\x0E-\x1F]", "")
    }

    ; --- JSON 返回解析 (优先 htmlfile，失败时正则回退容错) ---
    static ParseJsonResult(jsonStr) {
        try {
            html := ComObject("htmlfile")
            html.write("<meta http-equiv='X-UA-Compatible' content='IE=edge'>")
            return html.parentWindow.JSON.parse(jsonStr).result
        } catch {
            if RegExMatch(jsonStr, 's)"result"\s*:\s*"(.*?)(?<!\\)"', &m) {
                res := m[1]
                res := StrReplace(res, "\n", "`n")
                res := StrReplace(res, "\r", "`r")
                res := StrReplace(res, "\t", "`t")
                res := StrReplace(res, '\"', '"')
                res := StrReplace(res, "\\", "\")
                return res
            }
            return ""
        }
    }
}
````

---

### 08. `Z-Lib\MultiTap.ahk`

* **文件名**：`MultiTap.ahk`
* **相对路径**：`Z-Lib\MultiTap.ahk`
* **绝对路径**：`C:\Users\raymond\Desktop\Hotkey-R\Z-Lib\MultiTap.ahk`
* **文件类型**：AutoHotkey 脚本 (`.ahk`)
* **代码行数**：86 行

````autohotkey
#Requires AutoHotkey v2.0
; ==============================================================================
; 文件: Lib\MultiTap.ahk
; 说明: 键盘与鼠标按键多击判定引擎、长按判定与硬件连发拦截状态锁
; ==============================================================================

class MultiTap {
    static stateMap := Map()

    static Register(key, targetCount, callback, maxInterval := 280, maxHoldTime := 200, holdCallback := "", holdTriggerTime := 400) {
        this.stateMap[key] := { count: 0, lastTime: 0, triggered: false }

        Hotkey("~" . key, (*) => this.ProcessTap(key, targetCount, callback, maxInterval, maxHoldTime, holdCallback, holdTriggerTime))
    }

    static ProcessTap(k, target, cb, maxIntervalMs, maxHoldMs, holdCb, holdTriggerMs) {
        global g_SuppressD
        st := this.stateMap[k]
        pressTime := A_TickCount
        cleanKey := RegExReplace(k, "^[~$*!^+#]+")

        isReleased := KeyWait(cleanKey, "T" . (maxHoldMs / 1000))
        if (!isReleased) {
            st.count := 0          
            st.lastTime := 0       
            st.triggered := false

            if (holdCb != "") {
                if (cleanKey = "d") {
                    g_SuppressD := true
                }
                
                remainingWait := (holdTriggerMs > maxHoldMs) ? (holdTriggerMs - maxHoldMs) : 0
                isHoldConfirmed := !KeyWait(cleanKey, "T" . (remainingWait / 1000))
                
                if (isHoldConfirmed) {
                    if (Type(holdCb) == "String")
                        %holdCb%()
                    else
                        holdCb()
                }
                
                KeyWait(cleanKey)  
                Sleep(50)
                if (cleanKey = "d") {
                    g_SuppressD := false
                }
            } else {
                KeyWait(cleanKey)  
            }
            return
        }

        diff := (st.lastTime == 0) ? 0 : (pressTime - st.lastTime)
        if (st.lastTime == 0 || diff > maxIntervalMs || st.triggered) {
            st.count := 1
            st.triggered := false
        } else {
            st.count++
        }
        st.lastTime := pressTime

        if (st.count >= target) {
            st.triggered := true
            st.count := 0
            st.lastTime := 0
            
            if (cb != "") {
                if (Type(cb) == "String")
                    %cb%()
                else
                    cb()
            }
        }
    }
}

; --- d 键长按清空剪贴板期间的硬件连发拦截守卫 ---
#HotIf g_SuppressD
*d::return
#HotIf

; 全局别名
RegisterMultiTap(key, targetCount, callback, maxInterval := 280, maxHoldTime := 200, holdCallback := "", holdTriggerTime := 400) {
    MultiTap.Register(key, targetCount, callback, maxInterval, maxHoldTime, holdCallback, holdTriggerTime)
}
````

---

### 09. `Z-Lib\RadialCluster.ahk`

* **文件名**：`RadialCluster.ahk`
* **相对路径**：`Z-Lib\RadialCluster.ahk`
* **绝对路径**：`C:\Users\raymond\Desktop\Hotkey-R\Z-Lib\RadialCluster.ahk`
* **文件类型**：AutoHotkey 脚本 (`.ahk`)
* **代码行数**：1224 行

````autohotkey
﻿#Requires AutoHotkey v2.0
; ==============================================================================
; 文件: Z-Lib\RadialCluster.ahk
; 说明: 紧贴可见图标的动态圆角透明悬浮窗管理器 (纯 AHK v2 + GDI+ 95%透明灰底 + 四周圆角 + 空白处拖拽)
; ==============================================================================

class RadialCluster {
    ; --- 圆角背景窗口样式与默认时长配置 (优先读取 Settings.ahk 中的 CFG_Radial* 全局配置) ---
    static BG_TRANSPARENCY_PERCENT := 95        ; 95% 透明 (Alpha = 13，边缘自然柔和偏淡)
    static BG_COLOR_RGB            := 0x808080  ; 纯灰背景 (RRGGBB)
    static BG_PADDING              := 10        ; 圆角面板相对最外侧图标保留的边缘距离 (px)
    static BG_CORNER_RADIUS        := 16        ; 四周圆角半径 (逻辑 px，随 DPI 缩放)
    static FULL_DISPLAY_DURATION   := 5500      ; 全量呼出 / 拖拽松手 / 短击空白处统一重置周期默认值 (ms)
    static BRIEF_DISPLAY_DURATION  := 4000      ; 划词 / 图片模式展示时长默认值 (ms)
    static ITEM_DISPLAY_DURATION   := 3500      ; 单个图标展示时长默认值 (ms)
    static BLANK_DBLCLICK_MAX_MS   := 450       ; 空白处快速双击最大时间间隔 (ms)
    static BLANK_DBLCLICK_MAX_DIST := 10        ; 空白处快速双击允许的最大位移 (逻辑 px，随 DPI 缩放)

    static gui           := ""
    static items         := Map()
    static isInitialized := false
    static isDragging    := false
    static currentMode   := "none"              ; "none" | "image" | "full" | "item"
    static gdipModule    := 0
    static gdipToken     := 0
    static canvasW       := 0
    static canvasH       := 0
    static originX       := 0
    static originY       := 0
    static canvasX       := 0
    static canvasY       := 0
    static hideTimerFn   := ""
    static itemTimers    := Map()
    static lastBlankClickTime := 0
    static lastBlankClickX    := 0
    static lastBlankClickY    := 0

    static GetFullDisplayDuration() {
        global CFG_RadialFullDisplayMs
        return (IsSet(CFG_RadialFullDisplayMs) && CFG_RadialFullDisplayMs > 0) ? CFG_RadialFullDisplayMs : this.FULL_DISPLAY_DURATION
    }

    static GetBriefDisplayDuration() {
        global CFG_RadialBriefDisplayMs
        return (IsSet(CFG_RadialBriefDisplayMs) && CFG_RadialBriefDisplayMs > 0) ? CFG_RadialBriefDisplayMs : this.BRIEF_DISPLAY_DURATION
    }

    static GetItemDisplayDuration() {
        global CFG_RadialItemDisplayMs
        return (IsSet(CFG_RadialItemDisplayMs) && CFG_RadialItemDisplayMs > 0) ? CFG_RadialItemDisplayMs : this.ITEM_DISPLAY_DURATION
    }

    class Item {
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

        ExecuteAction() {
            if (RadialCluster.IsKeepAliveItem(this.id)) {
                RadialCluster.ExtendDisplay()
            } else {
                RadialCluster.HideAll()
            }

            if (this.action == "")
                return

            if (Type(this.action) == "String") {
                %this.action%()
            } else {
                (this.action)()
            }
        }

        ExecuteRAction() {
            if (RadialCluster.IsKeepAliveItem(this.id)) {
                RadialCluster.ExtendDisplay()
            } else {
                RadialCluster.HideAll()
            }

            if (this.rAction == "")
                return

            if (Type(this.rAction) == "String") {
                %this.rAction%()
            } else {
                (this.rAction)()
            }
        }
    }

    ; --- 初始化 GDI+ 运行时 ---
    static InitGdip() {
        if (this.gdipToken != 0)
            return true

        this.gdipModule := DllCall("Kernel32\LoadLibraryW", "WStr", "gdiplus.dll", "Ptr")
        if (!this.gdipModule)
            return false

        si := Buffer(24, 0)
        NumPut("UInt", 1, si, 0)
        token := 0
        if (DllCall("gdiplus\GdiplusStartup", "UPtr*", &token, "Ptr", si, "Ptr", 0) != 0)
            return false

        this.gdipToken := token
        OnExit((*) => RadialCluster.ShutdownGdip())
        return true
    }

    static ShutdownGdip() {
        for id, item in this.items {
            if (item.pBitmap) {
                try DllCall("gdiplus\GdipDisposeImage", "Ptr", item.pBitmap)
                item.pBitmap := 0
            }
        }
        if (this.gdipToken != 0) {
            try DllCall("gdiplus\GdiplusShutdown", "UPtr", this.gdipToken)
            this.gdipToken := 0
        }
    }

    ; --- 无文件锁加载 PNG 到内存 GDI+ Bitmap ---
    static LoadBitmapNoLock(filePath, &origW, &origH) {
        origW := 0
        origH := 0
        if (filePath == "" || !FileExist(filePath))
            return 0

        pBitmap := 0
        pStream := 0
        if (DllCall("shlwapi\SHCreateStreamOnFileEx", "WStr", filePath, "UInt", 0, "UInt", 0x80, "Int", 0, "Ptr", 0, "Ptr*", &pStream) == 0 && pStream) {
            DllCall("gdiplus\GdipLoadImageFromStream", "Ptr", pStream, "Ptr*", &pBitmap)
            ObjRelease(pStream)
        }
        if (!pBitmap) {
            DllCall("gdiplus\GdipLoadImageFromFile", "WStr", filePath, "Ptr*", &pBitmap)
        }
        if (pBitmap) {
            DllCall("gdiplus\GdipGetImageWidth", "Ptr", pBitmap, "UInt*", &origW)
            DllCall("gdiplus\GdipGetImageHeight", "Ptr", pBitmap, "UInt*", &origH)
        }
        return pBitmap
    }

    ; --- 按 sizeOpt ("h44 w-1") 与当前 DPI 缩放核算图标尺寸 ---
    static CalcItemScaledSize(item, scale) {
        baseH := -1
        baseW := -1
        if RegExMatch(item.sizeOpt, "i)\bh(\d+)", &mH)
            baseH := Integer(mH[1])
        if RegExMatch(item.sizeOpt, "i)\bw(\d+)", &mW)
            baseW := Integer(mW[1])

        if (item.origW > 0 && item.origH > 0) {
            if (baseH > 0 && baseW <= 0) {
                h := Max(1, Round(baseH * scale))
                w := Max(1, Round(item.origW * (h / item.origH)))
            } else if (baseW > 0 && baseH <= 0) {
                w := Max(1, Round(baseW * scale))
                h := Max(1, Round(item.origH * (w / item.origW)))
            } else if (baseW > 0 && baseH > 0) {
                w := Max(1, Round(baseW * scale))
                h := Max(1, Round(baseH * scale))
            } else {
                h := Max(1, Round(44 * scale))
                w := Max(1, Round(item.origW * (h / item.origH)))
            }
        } else {
            h := Max(1, Round((baseH > 0 ? baseH : 40) * scale))
            w := Max(1, Round((baseW > 0 ? baseW : 44) * scale))
        }
        item.customW := w
        item.customH := h
    }

    ; --- 判断点击后是否需要保留所有图标并延长完整展示周期 ---
    static IsKeepAliveItem(id) {
        static keepAliveMap := Map(
            "copy", true,
            "paste", true,
            "backspace", true,
            "undo", true
        )
        return keepAliveMap.Has(id)
    }

    ; --- 重置空白处双击追踪状态 ---
    static ResetBlankClickState() {
        this.lastBlankClickTime := 0
        this.lastBlankClickX    := 0
        this.lastBlankClickY    := 0
    }

    ; --- 取消所有单独图标定时器 ---
    static ClearItemTimers() {
        for id, timerObj in this.itemTimers {
            if (timerObj != "") {
                SetTimer(timerObj, 0)
            }
        }
        this.itemTimers := Map()
    }

    ; --- 统一调度自动隐藏定时器 ---
    static ScheduleHide(durationMs) {
        if (this.hideTimerFn != "") {
            SetTimer(this.hideTimerFn, 0)
        }
        if (durationMs > 0) {
            if (this.hideTimerFn == "") {
                this.hideTimerFn := () => RadialCluster.HideAll()
            }
            SetTimer(this.hideTimerFn, -durationMs)
        }
    }

    ; --- 延长当前所有可见悬浮图标的展示时间 (默认读取 CFG_RadialFullDisplayMs) ---
    static ExtendDisplay(durationMs := -1) {
        global g_FloatingGuisActive
        if (!g_FloatingGuisActive || !this.gui)
            return
        if (durationMs < 0)
            durationMs := this.GetFullDisplayDuration()
        this.ClearItemTimers()
        this.DisplayCanvas()
        this.ScheduleHide(durationMs)
    }

    ; --- 静态单例初始化：预加载全部 PNG 位图并创建 WS_EX_LAYERED 分层矩形窗口 ---
    static Init() {
        if (this.isInitialized)
            return

        this.InitGdip()
        this.hideTimerFn := () => RadialCluster.HideAll()

        ; +E0x80000 (WS_EX_LAYERED) 支持 UpdateLayeredWindow 32位逐像素 Alpha 混合
        this.gui := Gui("+AlwaysOnTop -Caption +ToolWindow -DPIScale +E0x80000", "RadialClusterCanvas")

        this.RegisterAllItems()

        for id, item in this.items {
            if (item.iconPath != "" && FileExist(item.iconPath)) {
                origW := 0, origH := 0
                item.pBitmap := this.LoadBitmapNoLock(item.iconPath, &origW, &origH)
                item.origW := origW
                item.origH := origH
            }
            this.CalcItemScaledSize(item, 1.0)
            item.visible := false
        }

        this.isInitialized := true
    }

    static RegisterAllItems() {
        ; 1. AI 生产力三核 & 独立提示词管理器 & Snipaste 贴图快捷入口 & 固定置顶锁
        this.AddItem("prompt_manager", "PromptManagerLauncher",   ICON_PromptManager, CFG_PromptManagerOffsetX, CFG_PromptManagerOffsetY, "TriggerPromptManager",        "OpenPromptManagerSetting",     "h42 w-1", "词库")
        this.AddItem("prompt",         "PromptUploader",          ICON_Prompt,        CFG_PromptOffsetX,        CFG_PromptOffsetY,        "TriggerPromptUpload",         "OpenGeminiPromptUI",           "h30 w-1")
        this.AddItem("snipaste_paste", "SnipastePasteDirect",     ICON_SnipastePaste, CFG_SnipastePasteOffsetX, CFG_SnipastePasteOffsetY, "TriggerSnipastePin",          "TriggerSnipasteSnip",          "h46 w-1", "贴图")
        this.AddItem("openai",         "OpenAIUploader",          ICON_OpenAI,        CFG_OpenAIOffsetX,        CFG_OpenAIOffsetY,        "TriggerOpenAIUpload",         "TriggerOpenAIUploadNewWindow", "h46 w-1", "GPT")
        this.AddItem("wechat",         "WeChatLauncher",          ICON_WeChat,        CFG_WeChatOffsetX,        CFG_WeChatOffsetY,        "TriggerWeChat",               "",                             "h46 w-1", "微信")
        this.AddItem("gemini",         "GeminiUploader",          ICON_Gemini,        CFG_GeminiOffsetX,        CFG_GeminiOffsetY,        "TriggerUpload",               "TriggerUploadNewWindow",       "h49 w-1")
        this.AddItem("padlock",        "PinRadialCluster",        ICON_Padlock,       CFG_PadlockOffsetX,       CFG_PadlockOffsetY,       "TriggerPinRadialCluster",     "",                             "h35 w-1", "固定")

        ; 2. 聚合全网多模态搜索核心
        this.AddItem("quick-all",    "QuickAllSearcher",        ICON_QuickAll,    CFG_QuickAllOffsetX,    CFG_QuickAllOffsetY,    "TriggerQuickAllSearch",     "OpenQuickAllPromptUI",    "h44 w-1", "ALL")

        ; 3. 截屏贴图、OCR 与 MarkText 摘抄
        this.AddItem("pixpin",       "PixPinLauncher",          ICON_PixPin,      CFG_PixPinOffsetX,      CFG_PixPinOffsetY,      "TriggerPixPin",             "",                        "h39 w-1", "Pin")
        this.AddItem("snipaste",     "SnipasteLauncher",        ICON_Snipaste,    CFG_SnipasteOffsetX,    CFG_SnipasteOffsetY,    "TriggerSnipasteSnip",       "TriggerSnipastePin",      "h42 w-1", "Snip")
        this.AddItem("ocr",          "PowerToysOcrLauncher",    ICON_Ocr,         CFG_OcrOffsetX,         CFG_OcrOffsetY,         "TriggerPowerToysOCR",       "",                        "h44 w-1", "OCR")
        this.AddItem("excerpt",      "ExcerptSaver",            ICON_Excerpt,     CFG_ExcerptOffsetX,     CFG_ExcerptOffsetY,     "TriggerExcerptSave",        "TriggerExcerptSaveNew",   "h44 w-1", "摘")

        ; 4. 长短视频与全网搜索
        this.AddItem("douyin",       "DouYinSearcher",          ICON_DouYin,      CFG_DouYinOffsetX,      CFG_DouYinOffsetY,      "TriggerDouYinSearch",       "OpenDouYinPromptUI",      "h46 w-1")
        this.AddItem("tiktok",       "TikTokSearcher",          ICON_TikTok,      CFG_TikTokOffsetX,      CFG_TikTokOffsetY,      "TriggerTikTokSearch",       "OpenTikTokPromptUI",      "h50 w-1", "TT")
        this.AddItem("x",            "XSearcher",               ICON_X,           CFG_XOffsetX,           CFG_XOffsetY,           "TriggerXSearch",            "OpenXPromptUI",           "h36 w-1", "X")
        this.AddItem("reddit",       "RedditSearcher",          ICON_Reddit,      CFG_RedditOffsetX,      CFG_RedditOffsetY,      "TriggerRedditSearch",       "OpenRedditPromptUI",      "h42 w-1", "RD")
        this.AddItem("zhihu",        "ZhihuSearcher",           ICON_Zhihu,       CFG_ZhihuOffsetX,       CFG_ZhihuOffsetY,       "TriggerZhihuSearch",        "OpenZhihuPromptUI",       "h44 w-1", "知")
        this.AddItem("bilibili",     "BilibiliSearcher",        ICON_Bilibili,    CFG_BilibiliOffsetX,    CFG_BilibiliOffsetY,    "TriggerBilibiliSearch",     "OpenBilibiliPromptUI",    "h45 w-1")
        this.AddItem("xiaohongshu",  "XiaohongshuSearcher",     ICON_Xiaohongshu, CFG_XiaohongshuOffsetX, CFG_XiaohongshuOffsetY, "TriggerXiaohongshuSearch",  "OpenXiaohongshuPromptUI", "h44 w-1", "红书")
        this.AddItem("youtube",      "YouTubeSearcher",         ICON_YouTube,     CFG_YouTubeOffsetX,     CFG_YouTubeOffsetY,     "TriggerYouTubeSearch",      "OpenYouTubePromptUI",     "h40 w-1", "▶ YT")
        this.AddItem("github",       "GithubSearcher",          ICON_Github,      CFG_GithubOffsetX,      CFG_GithubOffsetY,      "TriggerGithubSearch",       "OpenGithubPromptUI",      "h44 w-1", "GH")
        this.AddItem("google",       "GoogleSearcher",          ICON_Google,      CFG_GoogleOffsetX,      CFG_GoogleOffsetY,      "TriggerGoogleSearch",       "OpenGooglePromptUI",      "h46 w-1")
        this.AddItem("google_image", "GoogleImageSearcher",     ICON_GoogleImage, CFG_GoogleImageOffsetX, CFG_GoogleImageOffsetY, "TriggerGoogleImageSearch", "",                        "h46 w-1")
        this.AddItem("google_lens",  "GoogleLensSearcher",      ICON_GoogleLens,  CFG_GoogleLensOffsetX,  CFG_GoogleLensOffsetY,  "TriggerGoogleLensPwa",      "TriggerGoogleLensCapture", "h44 w-1", "Lens")

        ; 5. Edge 与 Firefox 悬浮搜索
        this.AddItem("edge",         "EdgeSearcher",            ICON_Edge,        CFG_EdgeOffsetX,        CFG_EdgeOffsetY,        "TriggerEdgeSearch",         "OpenEdgePromptUI",        "h44 w-1", "Edge")
        this.AddItem("firefox",      "FirefoxSearcher",         ICON_Firefox,     CFG_FirefoxOffsetX,     CFG_FirefoxOffsetY,     "TriggerFirefoxSearch",      "OpenFirefoxPromptUI",     "h44 w-1", "FF")

        ; 6. 国内三大电商比价搜索
        this.AddItem("shopping",     "ShoppingSearcher",        ICON_Shopping,    CFG_ShoppingOffsetX,    CFG_ShoppingOffsetY,    "TriggerShoppingSearch",     "OpenShoppingPromptUI",    "h38 w-1", "购")

        ; 6.1 Z-Library 电子书搜索
        this.AddItem("zlibrary",     "ZLibrarySearcher",        ICON_ZLibrary,    CFG_ZLibraryOffsetX,    CFG_ZLibraryOffsetY,    "TriggerZLibrarySearch",     "OpenZLibraryPromptUI",    "h49 w-1", "ZL")

        ; 6.2 Anna's Archive 电子书搜索
        this.AddItem("anna",         "AnnaSearcher",            ICON_Anna,        CFG_AnnaOffsetX,        CFG_AnnaOffsetY,        "TriggerAnnaSearch",         "OpenAnnaPromptUI",        "h36 w-1", "Anna")

        ; 6.3 硬件工程师元器件与芯片资料搜索 (半岛小芯 + 立创商城)
        this.AddItem("semiconductor", "SemiconductorSearcher",  ICON_Semiconductor, CFG_SemiconductorOffsetX, CFG_SemiconductorOffsetY, "TriggerSemiconductorSearch", "", "h62 w-1", "芯")

        ; 6.4 3D 数学函数绘图 (CalcPlot3D: gi + 全选 + 粘贴)
        this.AddItem("math",         "CalcPlot3DLauncher",      ICON_Math,        CFG_MathOffsetX,        CFG_MathOffsetY,        "TriggerCalcPlot3DSearch",   "TriggerCalcPlot3DNewWindow", "h44 w-1", "Math")

        ; 7. 翻译、纯英英英词典与生词沉淀
        this.AddItem("translate",    "TranslateSearcher",       ICON_Translate,   CFG_TranslateOffsetX,   CFG_TranslateOffsetY,   "TriggerDeepSeekTranslate",  "",                        "h46 w-1")
        this.AddItem("english_dict", "EnglishDictLookup",       ICON_EnglishDict, CFG_EnglishDictOffsetX, CFG_EnglishDictOffsetY, "TriggerEnglishDictLookup",  "",                        "h44 w-1", "EN")
        this.AddItem("original",     "OriginalSentenceSaver",   ICON_Original,    CFG_OriginalOffsetX,    CFG_OriginalOffsetY,    "TriggerSaveOriginal",       "",                        "h48 w-1")

        ; 8. 双 TTS 与发音模态
        this.AddItem("youglish",     "YouGlishUploader",        ICON_YouGlish,    CFG_YouGlishOffsetX,    CFG_YouGlishOffsetY,    "TriggerYouGlish",           "",                        "h34 w-1", "", true)
        this.AddItem("kokoro_tts",   "KokoroTTSUploader",       ICON_KokoroTTS,   CFG_KokoroOffsetX,      CFG_KokoroOffsetY,      "TriggerKokoroTTS",          "",                        "h47 w-1")
        this.AddItem("chat_tts",     "ChatTTSUploader",         ICON_ChatTTS,     CFG_ChatTTSOffsetX,     CFG_ChatTTSOffsetY,     "TriggerChatTTS",            "",                        "h38 w-1")

        ; 9. 本地双引擎搜索
        this.AddItem("everything",   "EverythingLauncher",      ICON_Everything,  CFG_EverythingOffsetX,  CFG_EverythingOffsetY,  "TriggerEverythingSearch",   "",                        "h55 w-1", "ET")
        this.AddItem("anytxt",       "AnytxtLauncher",          ICON_Anytxt,      CFG_AnytxtOffsetX,      CFG_AnytxtOffsetY,      "TriggerAnytxtSearch",       "",                        "h29 w-1", "AT")

        ; 10. Chrome PWA 双向转换、桌面窗口列表管理、剪贴板查找/复制/粘贴/退格/撤销与 CopyQ 管理器
        this.AddItem("pwa",          "ChromePwaModeToggle",     ICON_Pwa,         CFG_PwaOffsetX,         CFG_PwaOffsetY,         "TriggerToggleChromeAppMode", "",                              "h42 w-1", "PWA")
        this.AddItem("windows_list", "MonitorWindowList",       ICON_WindowsList, CFG_WindowsListOffsetX, CFG_WindowsListOffsetY, "TriggerMonitorWindowList",  "",                              "h48 w-1", "窗口")
        this.AddItem("find",         "QuickFindLauncher",       ICON_Find,        CFG_FindOffsetX,        CFG_FindOffsetY,        "TriggerFindAction",         "TriggerFindNextAction",         "h42 w-1", "查找")
        this.AddItem("copy",         "QuickCopyLauncher",       ICON_Copy,        CFG_CopyOffsetX,        CFG_CopyOffsetY,        "TriggerCopyAction",         "TriggerSelectAllCopyAction",    "h42 w-1", "复制")
        this.AddItem("paste",        "QuickPasteLauncher",      ICON_Paste,       CFG_PasteOffsetX,       CFG_PasteOffsetY,       "TriggerPasteAction",        "TriggerSelectAllPasteAction",   "h44 w-1", "粘贴")
        this.AddItem("backspace",    "QuickBackspaceLauncher",  ICON_Backspace,   CFG_BackspaceOffsetX,   CFG_BackspaceOffsetY,   "TriggerBackspaceAction",    "TriggerSelectAllBackspaceAction", "h41 w-1", "删除")
        this.AddItem("undo",         "QuickUndoLauncher",       ICON_Undo,        CFG_UndoOffsetX,        CFG_UndoOffsetY,        "TriggerUndoAction",         "TriggerRedoAction",             "h42 w-1", "撤销")
        this.AddItem("copyq",        "CopyQLauncher",           ICON_CopyQ,       CFG_CopyQOffsetX,       CFG_CopyQOffsetY,       "TriggerCopyQ",              "",                              "h42 w-1", "CopyQ")

        ; 10.1 微信输入法快速启动
        this.AddItem("wetype",       "WeTypeLauncher",          ICON_WeType,      CFG_WeTypeOffsetX,      CFG_WeTypeOffsetY,      "TriggerWeType",             "",                        "h44 w-1", "微信")

        ; 11. 脚本暂停控制
        this.AddItem("pause",        "PauseScriptLauncher",     ICON_Pause,       CFG_PauseOffsetX,       CFG_PauseOffsetY,       "TriggerPauseScript",        "",                        "h28 w-1", "暂停")

        ; 12. 桌面全量分屏与窗口控制
        this.AddItem("maximize_win", "MaximizeHoverWindow",     ICON_Maximize,    CFG_MaximizeOffsetX,    CFG_MaximizeOffsetY,    "TriggerMaximizeWindow",     "TriggerMinimizeWindow",   "h45 w-1", "最大")
        this.AddItem("pin_window",   "TogglePinHoverWindow",    ICON_PinWindow,   CFG_PinWindowOffsetX,   CFG_PinWindowOffsetY,   "TriggerTogglePinWindow",    "",                        "h44 w-1", "钉")
        this.AddItem("show_desktop", "MinimizeMonitorWindows",  ICON_Desktop,     CFG_DesktopOffsetX,     CFG_DesktopOffsetY,     "TriggerMinimizeMonitorAll", "",                        "h42 w-1", "桌面")
        this.AddItem("tile_1",       "TileMaximizeAll",         ICON_Tile1,       CFG_Tile1OffsetX,       CFG_Tile1OffsetY,       "TriggerTile1",              "",                        "h44 w-1", "1")
        this.AddItem("tile_2",       "TileSplitTwo",            ICON_Tile2,       CFG_Tile2OffsetX,       CFG_Tile2OffsetY,       "TriggerTile2",              "",                        "h44 w-1", "2")
        this.AddItem("tile_3",       "TileSplitThree",          ICON_Tile3,       CFG_Tile3OffsetX,       CFG_Tile3OffsetY,       "TriggerTile3",              "",                        "h44 w-1", "3")
        this.AddItem("tile_4",       "TileSplitFour",           ICON_Tile4,       CFG_Tile4OffsetX,       CFG_Tile4OffsetY,       "TriggerTile4",              "",                        "h44 w-1", "4")
        this.AddItem("tile_5",       "TileStackFive",           ICON_Tile5,       CFG_Tile5OffsetX,       CFG_Tile5OffsetY,       "TriggerTile5",              "",                        "h44 w-1", "5")
        this.AddItem("tile_6",       "TileSplitSix",            ICON_Tile6,       CFG_Tile6OffsetX,       CFG_Tile6OffsetY,       "TriggerTile6",              "",                        "h44 w-1", "6")

        ; 13. VS Code 智能唤起
        this.AddItem("vscode",       "VSCodeLauncher",          ICON_VSCode,      CFG_VSCodeOffsetX,      CFG_VSCodeOffsetY,      "OpenExplorerInVSCode",      "",                        "h44 w-1", "VS")
    }

    static AddItem(id, title, iconPath, offX, offY, action, rAction := "", sizeOpt := "h44 w-1", fallbackText := "", isSpecialAlign := false) {
        this.items[id] := RadialCluster.Item(id, title, iconPath, offX, offY, action, rAction, sizeOpt, fallbackText, isSpecialAlign)
    }

    ; --- 动态计算所有可见图标的紧贴外接矩形，四周留出 10px 边距 ---
    static UpdateLayout() {
        global g_AnchorX, g_AnchorY, g_CurrentScale
        global g_MonLeft, g_MonTop, g_MonRight, g_MonBottom

        scale := (IsSet(g_CurrentScale) && g_CurrentScale > 0) ? g_CurrentScale : 1.0
        pad   := Round(this.BG_PADDING * scale)

        minX := 999999, minY := 999999
        maxX := -999999, maxY := -999999
        hasVisible := false

        for id, item in this.items {
            if (!item.visible || item.offY >= 230)
                continue

            this.CalcItemScaledSize(item, scale)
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
            this.canvasW := 0
            this.canvasH := 0
            return
        }

        boxLeft   := minX - pad
        boxTop    := minY - pad
        boxRight  := maxX + pad
        boxBottom := maxY + pad

        this.canvasW := boxRight - boxLeft
        this.canvasH := boxBottom - boxTop
        this.originX := -boxLeft
        this.originY := -boxTop

        this.canvasX := g_AnchorX + boxLeft
        this.canvasY := g_AnchorY + boxTop

        if (g_MonRight > g_MonLeft && g_MonBottom > g_MonTop) {
            this.canvasX := Max(g_MonLeft, Min(this.canvasX, g_MonRight - this.canvasW))
            this.canvasY := Max(g_MonTop, Min(this.canvasY, g_MonBottom - this.canvasH))
        }

        for id, item in this.items {
            if (!item.visible || item.offY >= 230)
                continue
            item.relX := item.tmpX - boxLeft
            item.relY := item.tmpY - boxTop
        }
    }

    ; --- 缺失图标时的文字兜底渲染 ---
    static DrawFallbackLabel(pGraphics, text, x, y, w, h, scale) {
        if (text == "")
            return

        pFamily := 0
        DllCall("gdiplus\GdipCreateFontFamilyFromName", "WStr", "Microsoft YaHei UI", "Ptr", 0, "Ptr*", &pFamily)
        if (!pFamily)
            return

        pFont := 0
        fontPx := Max(10.0, 12.0 * scale)
        DllCall("gdiplus\GdipCreateFont", "Ptr", pFamily, "Float", fontPx, "Int", 1, "Int", 2, "Ptr*", &pFont)

        pFmt := 0
        DllCall("gdiplus\GdipCreateStringFormat", "Int", 0, "UShort", 0, "Ptr*", &pFmt)
        if (pFmt) {
            DllCall("gdiplus\GdipSetStringFormatAlign", "Ptr", pFmt, "Int", 1)
            DllCall("gdiplus\GdipSetStringFormatLineAlign", "Ptr", pFmt, "Int", 1)
        }

        pTxtBrush := 0
        DllCall("gdiplus\GdipCreateSolidFill", "UInt", 0xFFFFFFFF, "Ptr*", &pTxtBrush)

        if (pFont && pTxtBrush) {
            rc := Buffer(16, 0)
            NumPut("Float", x, rc, 0)
            NumPut("Float", y, rc, 4)
            NumPut("Float", w, rc, 8)
            NumPut("Float", h, rc, 12)
            DllCall("gdiplus\GdipDrawString", "Ptr", pGraphics, "WStr", text, "Int", -1, "Ptr", pFont, "Ptr", rc, "Ptr", pFmt, "Ptr", pTxtBrush)
        }

        if (pTxtBrush)
            DllCall("gdiplus\GdipDeleteBrush", "Ptr", pTxtBrush)
        if (pFmt)
            DllCall("gdiplus\GdipDeleteStringFormat", "Ptr", pFmt)
        if (pFont)
            DllCall("gdiplus\GdipDeleteFont", "Ptr", pFont)
        DllCall("gdiplus\GdipDeleteFontFamily", "Ptr", pFamily)
    }

    ; --- 构建 GDI+ 四周圆角矩形路径 ---
    static CreateRoundedRectPath(x, y, w, h, radius) {
        pPath := 0
        if (DllCall("gdiplus\GdipCreatePath", "Int", 0, "Ptr*", &pPath) != 0 || !pPath)
            return 0

        r := Min(Float(radius), Float(w) / 2.0, Float(h) / 2.0)
        fx := Float(x), fy := Float(y), fw := Float(w), fh := Float(h)

        if (r <= 0.5) {
            DllCall("gdiplus\GdipAddPathRectangle", "Ptr", pPath, "Float", fx, "Float", fy, "Float", fw, "Float", fh)
            return pPath
        }

        d := r * 2.0
        DllCall("gdiplus\GdipAddPathArc", "Ptr", pPath, "Float", fx,          "Float", fy,          "Float", d, "Float", d, "Float", 180.0, "Float", 90.0)
        DllCall("gdiplus\GdipAddPathArc", "Ptr", pPath, "Float", fx + fw - d, "Float", fy,          "Float", d, "Float", d, "Float", 270.0, "Float", 90.0)
        DllCall("gdiplus\GdipAddPathArc", "Ptr", pPath, "Float", fx + fw - d, "Float", fy + fh - d, "Float", d, "Float", d, "Float", 0.0,   "Float", 90.0)
        DllCall("gdiplus\GdipAddPathArc", "Ptr", pPath, "Float", fx,          "Float", fy + fh - d, "Float", d, "Float", d, "Float", 90.0,  "Float", 90.0)
        DllCall("gdiplus\GdipClosePathFigure", "Ptr", pPath)
        return pPath
    }

    ; --- 32位 ARGB 分层画布：绘制 95% 透明灰四周圆角背景（无硬边框，边缘自然淡化）与可见图标 ---
    static RenderCanvas() {
        global g_CurrentScale
        if (!this.gui || this.canvasW <= 0 || this.canvasH <= 0)
            return

        this.InitGdip()

        scale := (IsSet(g_CurrentScale) && g_CurrentScale > 0) ? g_CurrentScale : 1.0

        ; 计算 95% 透明灰色背景 ARGB (Alpha = 13 => 0x0D808080)
        transPct := Max(0, Min(100, this.BG_TRANSPARENCY_PERCENT))
        alphaVal := Round(255 * (100 - transPct) / 100.0)
        bgArgb   := ((alphaVal & 0xFF) << 24) | (this.BG_COLOR_RGB & 0xFFFFFF)
        cornerR  := this.BG_CORNER_RADIUS * scale

        hdcScreen := DllCall("User32\GetDC", "Ptr", 0, "Ptr")
        hdcMem    := DllCall("Gdi32\CreateCompatibleDC", "Ptr", hdcScreen, "Ptr")

        bi := Buffer(40, 0)
        NumPut("UInt",   40,            bi, 0)
        NumPut("Int",    this.canvasW,  bi, 4)
        NumPut("Int",   -this.canvasH,  bi, 8)  ; 负值表示自顶向下 DIB
        NumPut("UShort", 1,             bi, 12)
        NumPut("UShort", 32,            bi, 14) ; 32位 ARGB
        NumPut("UInt",   0,             bi, 16)

        pBits := 0
        hbm := DllCall("Gdi32\CreateDIBSection", "Ptr", hdcMem, "Ptr", bi, "UInt", 0, "Ptr*", &pBits, "Ptr", 0, "UInt", 0, "Ptr")
        obm := DllCall("Gdi32\SelectObject", "Ptr", hdcMem, "Ptr", hbm, "Ptr")

        pGraphics := 0
        DllCall("gdiplus\GdipCreateFromHDC", "Ptr", hdcMem, "Ptr*", &pGraphics)
        if (pGraphics) {
            DllCall("gdiplus\GdipSetSmoothingMode", "Ptr", pGraphics, "Int", 4)      ; SmoothingModeAntiAlias
            DllCall("gdiplus\GdipSetInterpolationMode", "Ptr", pGraphics, "Int", 7)  ; HighQualityBicubic
            DllCall("gdiplus\GdipSetPixelOffsetMode", "Ptr", pGraphics, "Int", 2)    ; HighQuality

            ; 1. 清空画布为完全透明，确保四周圆角外部区域自然穿透
            DllCall("gdiplus\GdipGraphicsClear", "Ptr", pGraphics, "UInt", 0x00000000)

            ; 2. 绘制 95% 透明灰四周圆角矩形底色（不描硬边，保持边缘柔和偏淡）
            pPath := this.CreateRoundedRectPath(0, 0, this.canvasW, this.canvasH, cornerR)
            if (pPath) {
                pBgBrush := 0
                DllCall("gdiplus\GdipCreateSolidFill", "UInt", bgArgb, "Ptr*", &pBgBrush)
                if (pBgBrush) {
                    DllCall("gdiplus\GdipFillPath", "Ptr", pGraphics, "Ptr", pBgBrush, "Ptr", pPath)
                    DllCall("gdiplus\GdipDeleteBrush", "Ptr", pBgBrush)
                }
                DllCall("gdiplus\GdipDeletePath", "Ptr", pPath)
            }

            ; 3. 在圆角背景之上绘制所有可见图标
            for id, item in this.items {
                if (!item.visible || item.offY >= 230)
                    continue

                iw := (item.customW > 0) ? item.customW : Round(44 * scale)
                ih := (item.customH > 0) ? item.customH : Round(44 * scale)

                if (item.pBitmap) {
                    DllCall("gdiplus\GdipDrawImageRectI", "Ptr", pGraphics, "Ptr", item.pBitmap, "Int", item.relX, "Int", item.relY, "Int", iw, "Int", ih)
                } else if (item.fallbackText != "") {
                    this.DrawFallbackLabel(pGraphics, item.fallbackText, item.relX, item.relY, iw, ih, scale)
                }
            }

            DllCall("gdiplus\GdipDeleteGraphics", "Ptr", pGraphics)
        }

        ptDst := Buffer(8, 0)
        NumPut("Int", this.canvasX, ptDst, 0)
        NumPut("Int", this.canvasY, ptDst, 4)

        szWnd := Buffer(8, 0)
        NumPut("Int", this.canvasW, szWnd, 0)
        NumPut("Int", this.canvasH, szWnd, 4)

        ptSrc := Buffer(8, 0)

        blend := Buffer(4, 0)
        NumPut("UChar", 0,   blend, 0) ; AC_SRC_OVER
        NumPut("UChar", 0,   blend, 1)
        NumPut("UChar", 255, blend, 2) ; SourceConstantAlpha = 255 (启用逐像素 Alpha)
        NumPut("UChar", 1,   blend, 3) ; AC_SRC_ALPHA

        ; ULW_ALPHA = 0x00000002
        DllCall("User32\UpdateLayeredWindow"
            , "Ptr",  this.gui.Hwnd
            , "Ptr",  hdcScreen
            , "Ptr",  ptDst
            , "Ptr",  szWnd
            , "Ptr",  hdcMem
            , "Ptr",  ptSrc
            , "UInt", 0
            , "Ptr",  blend
            , "UInt", 0x00000002)

        DllCall("Gdi32\SelectObject", "Ptr", hdcMem, "Ptr", obm)
        DllCall("Gdi32\DeleteObject", "Ptr", hbm)
        DllCall("Gdi32\DeleteDC", "Ptr", hdcMem)
        DllCall("User32\ReleaseDC", "Ptr", 0, "Ptr", hdcScreen)
    }

    ; --- 物理级强制置顶显示紧贴矩形画布 ---
    static DisplayCanvas() {
        this.UpdateLayout()
        if (this.canvasW <= 0 || this.canvasH <= 0)
            return

        this.RenderCanvas()
        this.gui.Show("x" this.canvasX " y" this.canvasY " w" this.canvasW " h" this.canvasH " NoActivate")
        try WinSetAlwaysOnTop(1, this.gui)
        DllCall("User32\SetWindowPos", "Ptr", this.gui.Hwnd, "Ptr", -1, "Int", this.canvasX, "Int", this.canvasY, "Int", this.canvasW, "Int", this.canvasH, "UInt", 0x0010)
    }

    ; --- 极速全量显示：若已固定则按 movePinned 决定是否将固定窗口位移至鼠标附近 ---
    static ShowAll(duration := -1, movePinned := true) {
        if (duration < 0)
            duration := this.GetFullDisplayDuration()

        if PinnedClusterManager.IsPinnedVisible() {
            this.HideAll()
            if (movePinned) {
                PinnedClusterManager.MoveToMouse()
            }
            return
        }

        this.Init()
        global g_FloatingGuisActive, g_IsPromptGuiVisible, g_PromptShowX, g_PromptShowY
        g_FloatingGuisActive := true
        this.isDragging      := false
        this.currentMode     := "full"
        this.ResetBlankClickState()
        this.ClearItemTimers()

        SysUtils.CalcSafeAnchor()

        hasPendingOriginal := this.IsRecordOriginalPending()

        for id, item in this.items {
            if ((id == "original" && !hasPendingOriginal) || item.offY >= 230) {
                item.visible := false
                continue
            }
            if (id == "prompt") {
                g_PromptShowX := g_AnchorX
                g_PromptShowY := g_AnchorY
                g_IsPromptGuiVisible := true
            }
            item.visible := true
        }

        this.DisplayCanvas()
        this.ScheduleHide(duration)
    }

    ; --- 图片/本地文件就绪模式（仅剪贴板被动变化时自动调用）：若已固定则按 movePinned 决定是否位移 ---
    static ShowImageMode(promptDuration := -1, geminiDuration := -1, lensDuration := -1, isPureFile := false, movePinned := true) {
        briefDur := this.GetBriefDisplayDuration()
        if (promptDuration < 0)
            promptDuration := briefDur
        if (geminiDuration < 0)
            geminiDuration := briefDur
        if (lensDuration < 0)
            lensDuration := briefDur

        if PinnedClusterManager.IsPinnedVisible() {
            this.HideAll()
            if (movePinned) {
                PinnedClusterManager.MoveToMouse()
            }
            return
        }

        this.Init()
        global g_FloatingGuisActive, g_IsPromptGuiVisible, g_PromptShowX, g_PromptShowY
        g_FloatingGuisActive := true
        this.isDragging      := false
        this.currentMode     := "image"
        this.ResetBlankClickState()
        this.ClearItemTimers()

        SysUtils.CalcSafeAnchor()

        g_PromptShowX := g_AnchorX
        g_PromptShowY := g_AnchorY
        g_IsPromptGuiVisible := true

        for id, item in this.items {
            if (isPureFile) {
                isTarget := (id == "prompt" || id == "gemini" || id == "openai" || id == "padlock")
            } else {
                isTarget := (id == "prompt" || id == "gemini" || id == "openai" || id == "wechat" || id == "google_lens" || id == "snipaste_paste" || id == "padlock")
            }
            item.visible := (isTarget && item.offY < 230)
        }

        this.DisplayCanvas()

        maxDur := Max(promptDuration, geminiDuration, lensDuration)
        this.ScheduleHide(maxDur)
    }

    ; --- 显示单个图标 (默认读取 CFG_RadialItemDisplayMs) ---
    static ShowItem(id, duration := -1) {
        if (duration < 0)
            duration := this.GetItemDisplayDuration()

        this.Init()
        if !this.items.Has(id)
            return

        global g_FloatingGuisActive, g_IsPromptGuiVisible, g_PromptShowX, g_PromptShowY
        g_FloatingGuisActive := true
        this.currentMode     := "item"
        this.ResetBlankClickState()

        SysUtils.CalcSafeAnchor()

        targetItem := this.items[id]
        if (id == "prompt") {
            g_PromptShowX := g_AnchorX
            g_PromptShowY := g_AnchorY
            g_IsPromptGuiVisible := true
        }
        targetItem.visible := true

        this.DisplayCanvas()

        if (this.itemTimers.Has(id) && this.itemTimers[id] != "") {
            SetTimer(this.itemTimers[id], 0)
        }
        if (duration > 0) {
            timerObj := () => RadialCluster.HideItem(id)
            this.itemTimers[id] := timerObj
            SetTimer(timerObj, -duration)
        }
    }

    ; --- 隐藏单个图标 ---
    static HideItem(id) {
        global g_IsPromptGuiVisible
        if (id == "prompt")
            g_IsPromptGuiVisible := false

        if (this.itemTimers.Has(id)) {
            this.itemTimers.Delete(id)
        }

        if this.items.Has(id) {
            item := this.items[id]
            item.visible := false
        }

        hasAnyVisible := false
        for k, it in this.items {
            if (it.visible && it.offY < 230) {
                hasAnyVisible := true
                break
            }
        }
        if (!hasAnyVisible) {
            this.HideAll()
        } else {
            this.DisplayCanvas()
        }
    }

    ; --- 隐藏所有浮窗 ---
    static HideAll(*) {
        global g_FloatingGuisActive, g_IsPromptGuiVisible
        wasActive := g_FloatingGuisActive || g_IsPromptGuiVisible
        g_FloatingGuisActive := false
        g_IsPromptGuiVisible := false
        this.isDragging := false
        this.currentMode := "none"
        this.ResetBlankClickState()
        this.canvasW := 0
        this.canvasH := 0

        if (!wasActive) {
            if (SysUtils.fallbackToastGui)
                SysUtils.HideFallbackToast()
            return
        }

        this.ClearItemTimers()
        if (this.hideTimerFn != "") {
            SetTimer(this.hideTimerFn, 0)
        }

        if (this.gui) {
            try this.gui.Hide()
        }
        for id, item in this.items {
            item.visible := false
        }
        SysUtils.HideFallbackToast()
        SetTimer(() => SysUtils.HideLoading(), -1)
    }

    ; --- 纯内存高速碰撞检测 ---
    static GetHovered() {
        global g_FloatingGuisActive
        if (!g_FloatingGuisActive || !this.gui)
            return false

        oldCoord := A_CoordModeMouse
        CoordMode("Mouse", "Screen")
        MouseGetPos(&mX, &mY)
        CoordMode("Mouse", oldCoord)

        hasAnyVisible := false
        for id, item in this.items {
            if (item.visible && item.offY < 230) {
                hasAnyVisible := true
                ix := this.canvasX + item.relX
                iy := this.canvasY + item.relY
                iw := (item.customW > 0) ? item.customW : 44
                ih := (item.customH > 0) ? item.customH : 44

                if (mX >= ix && mX < ix + iw && mY >= iy && mY < iy + ih) {
                    return item
                }
            }
        }

        if (!hasAnyVisible)
            g_FloatingGuisActive := false

        return false
    }

    ; --- 纯内存检测鼠标是否位于圆角面板有效区域内 (包含图标与空白处，剔除透明圆角外切角) ---
    static IsMouseInPanel() {
        global g_FloatingGuisActive, g_CurrentScale
        if (!g_FloatingGuisActive || !this.gui || this.canvasW <= 0 || this.canvasH <= 0)
            return false

        if (this.isDragging)
            return true

        oldCoord := A_CoordModeMouse
        CoordMode("Mouse", "Screen")
        MouseGetPos(&mX, &mY)
        CoordMode("Mouse", oldCoord)

        if (mX < this.canvasX || mX >= this.canvasX + this.canvasW || mY < this.canvasY || mY >= this.canvasY + this.canvasH)
            return false

        ; 命中可见图标直接放行
        for id, item in this.items {
            if (item.visible && item.offY < 230) {
                ix := this.canvasX + item.relX
                iy := this.canvasY + item.relY
                iw := (item.customW > 0) ? item.customW : 44
                ih := (item.customH > 0) ? item.customH : 44
                if (mX >= ix && mX < ix + iw && mY >= iy && mY < iy + ih)
                    return true
            }
        }

        ; 圆角四角外切透明区域精确剔除
        scale := (IsSet(g_CurrentScale) && g_CurrentScale > 0) ? g_CurrentScale : 1.0
        r := Min(this.BG_CORNER_RADIUS * scale, this.canvasW / 2.0, this.canvasH / 2.0)
        if (r > 0) {
            lx := mX - this.canvasX
            ly := mY - this.canvasY
            dx := 0.0, dy := 0.0
            inCornerBox := false

            if (lx < r && ly < r) {
                dx := r - lx, dy := r - ly, inCornerBox := true
            } else if (lx > this.canvasW - r && ly < r) {
                dx := lx - (this.canvasW - r), dy := r - ly, inCornerBox := true
            } else if (lx < r && ly > this.canvasH - r) {
                dx := r - lx, dy := ly - (this.canvasH - r), inCornerBox := true
            } else if (lx > this.canvasW - r && ly > this.canvasH - r) {
                dx := lx - (this.canvasW - r), dy := ly - (this.canvasH - r), inCornerBox := true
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

        if (this.isDragging || !g_FloatingGuisActive || !this.gui)
            return

        oldCoord := A_CoordModeMouse
        CoordMode("Mouse", "Screen")
        MouseGetPos(&startMouseX, &startMouseY)

        clickDownTime := A_TickCount
        scale := (IsSet(g_CurrentScale) && g_CurrentScale > 0) ? g_CurrentScale : 1.0
        dblDist := Max(8, Round(this.BLANK_DBLCLICK_MAX_DIST * scale))
        if (this.lastBlankClickTime > 0
         && (clickDownTime - this.lastBlankClickTime) <= this.BLANK_DBLCLICK_MAX_MS
         && Abs(startMouseX - this.lastBlankClickX) <= dblDist
         && Abs(startMouseY - this.lastBlankClickY) <= dblDist) {
            CoordMode("Mouse", oldCoord)
            this.ResetBlankClickState()
            this.HideAll()
            KeyWait("LButton")
            g_DragStartX := 0, g_DragStartY := 0, g_DragStartTime := 0, g_DragStartWin := 0
            return
        }

        this.isDragging := true
        g_DragStartX := 0, g_DragStartY := 0, g_DragStartTime := 0, g_DragStartWin := 0

        ; 拖拽期间暂停全部自动隐藏计时器
        this.ClearItemTimers()
        if (this.hideTimerFn != "") {
            SetTimer(this.hideTimerFn, 0)
        }

        startCanvasX := this.canvasX
        startCanvasY := this.canvasY
        lastX := startCanvasX
        lastY := startCanvasY

        ; 锁定当前显示器工作区边界
        monL := g_MonLeft, monT := g_MonTop, monR := g_MonRight, monB := g_MonBottom
        if (monR <= monL || monB <= monT) {
            midX := startCanvasX + (this.canvasW // 2)
            midY := startCanvasY + (this.canvasH // 2)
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

        maxCanvasX := Max(monL, monR - this.canvasW)
        maxCanvasY := Max(monT, monB - this.canvasH)
        dragThreshold := 4
        hasMoved := false

        try {
            while (GetKeyState("LButton", "P") && g_FloatingGuisActive && this.isDragging) {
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
                        this.canvasX := newX
                        this.canvasY := newY
                        ; SWP_NOSIZE (0x0001) | SWP_NOACTIVATE (0x0010) = 0x0011，硬件级零重绘平移且不抢夺前景焦点
                        DllCall("User32\SetWindowPos", "Ptr", this.gui.Hwnd, "Ptr", -1, "Int", newX, "Int", newY, "Int", 0, "Int", 0, "UInt", 0x0011)
                        lastX := newX
                        lastY := newY
                    }
                }
                Sleep(8)
            }
        } finally {
            CoordMode("Mouse", oldCoord)
            this.isDragging := false
            g_DragStartX := 0, g_DragStartY := 0, g_DragStartTime := 0, g_DragStartWin := 0

            if (g_FloatingGuisActive && this.gui) {
                if (hasMoved) {
                    this.ResetBlankClickState()
                    ; 同步本次会话的锚点坐标（供保活图标或点击锁固定时保持当前位置；不记忆偏移，下次呼出重新定位）
                    g_AnchorX := this.canvasX + this.originX
                    g_AnchorY := this.canvasY + this.originY
                    g_PromptShowX := g_AnchorX
                    g_PromptShowY := g_AnchorY
                } else if ((A_TickCount - clickDownTime) <= 300) {
                    this.lastBlankClickTime := clickDownTime
                    this.lastBlankClickX    := startMouseX
                    this.lastBlankClickY    := startMouseY
                } else {
                    this.ResetBlankClickState()
                }
                ; 无论拖拽松手还是短击空白处，统一重置为一个完整显示周期
                this.ScheduleHide(this.GetFullDisplayDuration())
            } else {
                this.ResetBlankClickState()
            }
        }
    }

    ; --- 检测生词本原句标记时效性 ---
    static IsRecordOriginalPending() {
        global PATH_RecordFlag, PATH_RecordFlagEn

        targetFlag := ""
        if (IsSet(PATH_RecordFlagEn) && FileExist(PATH_RecordFlagEn))
            targetFlag := PATH_RecordFlagEn
        else if (IsSet(PATH_RecordFlag) && FileExist(PATH_RecordFlag))
            targetFlag := PATH_RecordFlag

        if (targetFlag == "")
            return false

        try {
            fileModTime := FileGetTime(targetFlag, "M")
            if (DateDiff(A_Now, fileModTime, "Seconds") > 600) {
                FileDelete(targetFlag)
                return false
            }
            return true
        } catch {
            return false
        }
    }
}

; ==============================================================================
;           【镂空防穿透点击拦截器 (零延迟低开销优化)】
; ==============================================================================

#HotIf g_FloatingGuisActive && RadialCluster.IsMouseInPanel()

$LButton:: {
    global g_DragStartX := 0, g_DragStartY := 0, g_DragStartTime := 0, g_DragStartWin := 0
    target := RadialCluster.GetHovered()
    if (target) {
        RadialCluster.ResetBlankClickState()
        KeyWait("LButton")
        global g_DragStartX := 0, g_DragStartY := 0, g_DragStartTime := 0, g_DragStartWin := 0
        target.ExecuteAction()
    } else if (RadialCluster.IsMouseInPanel()) {
        RadialCluster.HandleBlankLeftClickOrDrag()
    } else {
        RadialCluster.ResetBlankClickState()
        Send("{Blind}{LButton down}")
        KeyWait("LButton")
        Send("{Blind}{LButton up}")
    }
}

$RButton:: {
    global g_DragStartX := 0, g_DragStartY := 0, g_DragStartTime := 0, g_DragStartWin := 0, g_RButtonTapCount := 0
    RadialCluster.ResetBlankClickState()
    target := RadialCluster.GetHovered()
    if (target) {
        KeyWait("RButton")
        global g_DragStartX := 0, g_DragStartY := 0, g_DragStartTime := 0, g_DragStartWin := 0, g_RButtonTapCount := 0
        if (target.rAction != "") {
            target.ExecuteRAction()
        } else {
            RadialCluster.HideAll()
        }
    } else if (RadialCluster.IsMouseInPanel()) {
        RadialCluster.HideAll()
        KeyWait("RButton")
        global g_DragStartX := 0, g_DragStartY := 0, g_DragStartTime := 0, g_DragStartWin := 0, g_RButtonTapCount := 0
    } else {
        Send("{Blind}{RButton down}")
        KeyWait("RButton")
        Send("{Blind}{RButton up}")
    }
}

#HotIf

; ==============================================================================
;           【完全向下兼容的全局调度别名】
; ==============================================================================
ShowAllFloatingIcons(duration := -1, movePinned := true) => RadialCluster.ShowAll(duration, movePinned)
HideAllFloatingGuis(*)                 => RadialCluster.HideAll()
GetHoveredFloatingGui()                => RadialCluster.GetHovered()
IsRecordOriginalPending()              => RadialCluster.IsRecordOriginalPending()

ShowPadlockIcon(duration := -1)      => RadialCluster.ShowItem("padlock", duration)
HidePadlockIcon(*)                     => RadialCluster.HideItem("padlock")
ShowPromptManagerIcon(duration := -1)=> RadialCluster.ShowItem("prompt_manager", duration)
HidePromptManagerIcon(*)               => RadialCluster.HideItem("prompt_manager")
ShowPromptIcon(duration := -1)       => RadialCluster.ShowItem("prompt", duration)
HidePromptIcon(*)                      => RadialCluster.HideItem("prompt")
ShowSnipastePasteIcon(duration := -1)=> RadialCluster.ShowItem("snipaste_paste", duration)
HideSnipastePasteIcon(*)               => RadialCluster.HideItem("snipaste_paste")
ShowOpenAIIcon(duration := -1)       => RadialCluster.ShowItem("openai", duration)
HideOpenAIIcon(*)                      => RadialCluster.HideItem("openai")
ShowWeChatIcon(duration := -1)       => RadialCluster.ShowItem("wechat", duration)
HideWeChatIcon(*)                      => RadialCluster.HideItem("wechat")
ShowFloatingIcon(duration := -1)     => RadialCluster.ShowItem("gemini", duration)
HideFloatingIcon(*)                    => RadialCluster.HideItem("gemini")
ShowQuickAllIcon(duration := -1)     => RadialCluster.ShowItem("quick-all", duration)
HideQuickAllIcon(*)                    => RadialCluster.HideItem("quick-all")
ShowPixPinIcon(duration := -1)       => RadialCluster.ShowItem("pixpin", duration)
HidePixPinIcon(*)                      => RadialCluster.HideItem("pixpin")
ShowSnipasteIcon(duration := -1)     => RadialCluster.ShowItem("snipaste", duration)
HideSnipasteIcon(*)                    => RadialCluster.HideItem("snipaste")
ShowOcrIcon(duration := -1)          => RadialCluster.ShowItem("ocr", duration)
HideOcrIcon(*)                         => RadialCluster.HideItem("ocr")
ShowExcerptIcon(duration := -1)      => RadialCluster.ShowItem("excerpt", duration)
HideExcerptIcon(*)                     => RadialCluster.HideItem("excerpt")
ShowDouYinIcon(duration := -1)       => RadialCluster.ShowItem("douyin", duration)
HideDouYinIcon(*)                      => RadialCluster.HideItem("douyin")
ShowTikTokIcon(duration := -1)       => RadialCluster.ShowItem("tiktok", duration)
HideTikTokIcon(*)                      => RadialCluster.HideItem("tiktok")
ShowXIcon(duration := -1)            => RadialCluster.ShowItem("x", duration)
HideXIcon(*)                           => RadialCluster.HideItem("x")
ShowRedditIcon(duration := -1)       => RadialCluster.ShowItem("reddit", duration)
HideRedditIcon(*)                      => RadialCluster.HideItem("reddit")
ShowZhihuIcon(duration := -1)        => RadialCluster.ShowItem("zhihu", duration)
HideZhihuIcon(*)                       => RadialCluster.HideItem("zhihu")
ShowBilibiliIcon(duration := -1)     => RadialCluster.ShowItem("bilibili", duration)
HideBilibiliIcon(*)                    => RadialCluster.HideItem("bilibili")
ShowXiaohongshuIcon(duration := -1)  => RadialCluster.ShowItem("xiaohongshu", duration)
HideXiaohongshuIcon(*)                 => RadialCluster.HideItem("xiaohongshu")
ShowYouTubeIcon(duration := -1)      => RadialCluster.ShowItem("youtube", duration)
HideYouTubeIcon(*)                     => RadialCluster.HideItem("youtube")
ShowGithubIcon(duration := -1)       => RadialCluster.ShowItem("github", duration)
HideGithubIcon(*)                      => RadialCluster.HideItem("github")
ShowGoogleIcon(duration := -1)       => RadialCluster.ShowItem("google", duration)
HideGoogleIcon(*)                      => RadialCluster.HideItem("google")
ShowGoogleImageIcon(duration := -1)  => RadialCluster.ShowItem("google_image", duration)
HideGoogleImageIcon(*)                 => RadialCluster.HideItem("google_image")
ShowGoogleLensIcon(duration := -1)   => RadialCluster.ShowItem("google_lens", duration)
HideGoogleLensIcon(*)                  => RadialCluster.HideItem("google_lens")
ShowEdgeIcon(duration := -1)         => RadialCluster.ShowItem("edge", duration)
HideEdgeIcon(*)                        => RadialCluster.HideItem("edge")
ShowFirefoxIcon(duration := -1)      => RadialCluster.ShowItem("firefox", duration)
HideFirefoxIcon(*)                     => RadialCluster.HideItem("firefox")
ShowShoppingIcon(duration := -1)     => RadialCluster.ShowItem("shopping", duration)
HideShoppingIcon(*)                    => RadialCluster.HideItem("shopping")
ShowZLibraryIcon(duration := -1)     => RadialCluster.ShowItem("zlibrary", duration)
HideZLibraryIcon(*)                    => RadialCluster.HideItem("zlibrary")
ShowAnnaIcon(duration := -1)         => RadialCluster.ShowItem("anna", duration)
HideAnnaIcon(*)                        => RadialCluster.HideItem("anna")
ShowSemiconductorIcon(duration := -1)=> RadialCluster.ShowItem("semiconductor", duration)
HideSemiconductorIcon(*)               => RadialCluster.HideItem("semiconductor")
ShowMathIcon(duration := -1)         => RadialCluster.ShowItem("math", duration)
HideMathIcon(*)                        => RadialCluster.HideItem("math")
ShowTranslateIcon(duration := -1)    => RadialCluster.ShowItem("translate", duration)
HideTranslateIcon(*)                   => RadialCluster.HideItem("translate")
ShowEnglishDictIcon(duration := -1)  => RadialCluster.ShowItem("english_dict", duration)
HideEnglishDictIcon(*)                 => RadialCluster.HideItem("english_dict")
ShowYouGlishIcon(duration := -1)     => RadialCluster.ShowItem("youglish", duration)
HideYouGlishIcon(*)                    => RadialCluster.HideItem("youglish")
ShowKokoroTtsIcon(duration := -1)    => RadialCluster.ShowItem("kokoro_tts", duration)
HideKokoroTtsIcon(*)                   => RadialCluster.HideItem("kokoro_tts")
ShowChatTtsIcon(duration := -1)      => RadialCluster.ShowItem("chat_tts", duration)
HideChatTtsIcon(*)                     => RadialCluster.HideItem("chat_tts")
ShowOriginalIcon(duration := -1)     => RadialCluster.ShowItem("original", duration)
HideOriginalIcon(*)                    => RadialCluster.HideItem("original")
ShowEverythingIcon(duration := -1)   => RadialCluster.ShowItem("everything", duration)
HideEverythingIcon(*)                  => RadialCluster.HideItem("everything")
ShowAnytxtIcon(duration := -1)       => RadialCluster.ShowItem("anytxt", duration)
HideAnytxtIcon(*)                      => RadialCluster.HideItem("anytxt")
ShowPwaIcon(duration := -1)          => RadialCluster.ShowItem("pwa", duration)
HidePwaIcon(*)                         => RadialCluster.HideItem("pwa")
ShowWindowsListIcon(duration := -1)  => RadialCluster.ShowItem("windows_list", duration)
HideWindowsListIcon(*)                 => RadialCluster.HideItem("windows_list")
ShowFindIcon(duration := -1)         => RadialCluster.ShowItem("find", duration)
HideFindIcon(*)                        => RadialCluster.HideItem("find")
ShowCopyIcon(duration := -1)         => RadialCluster.ShowItem("copy", duration)
HideCopyIcon(*)                        => RadialCluster.HideItem("copy")
ShowPasteIcon(duration := -1)        => RadialCluster.ShowItem("paste", duration)
HidePasteIcon(*)                       => RadialCluster.HideItem("paste")
ShowBackspaceIcon(duration := -1)    => RadialCluster.ShowItem("backspace", duration)
HideBackspaceIcon(*)                   => RadialCluster.HideItem("backspace")
ShowUndoIcon(duration := -1)         => RadialCluster.ShowItem("undo", duration)
HideUndoIcon(*)                        => RadialCluster.HideItem("undo")
ShowCopyQIcon(duration := -1)        => RadialCluster.ShowItem("copyq", duration)
HideCopyQIcon(*)                       => RadialCluster.HideItem("copyq")
ShowWeTypeIcon(duration := -1)       => RadialCluster.ShowItem("wetype", duration)
HideWeTypeIcon(*)                      => RadialCluster.HideItem("wetype")
ShowPauseIcon(duration := -1)        => RadialCluster.ShowItem("pause", duration)
HidePauseIcon(*)                       => RadialCluster.HideItem("pause")
ShowMaximizeIcon(duration := -1)     => RadialCluster.ShowItem("maximize_win", duration)
HideMaximizeIcon(*)                    => RadialCluster.HideItem("maximize_win")
ShowPinWindowIcon(duration := -1)    => RadialCluster.ShowItem("pin_window", duration)
HidePinWindowIcon(*)                   => RadialCluster.HideItem("pin_window")
ShowDesktopIcon(duration := -1)      => RadialCluster.ShowItem("show_desktop", duration)
HideDesktopIcon(*)                     => RadialCluster.HideItem("show_desktop")
ShowTile1Icon(duration := -1)        => RadialCluster.ShowItem("tile_1", duration)
HideTile1Icon(*)                       => RadialCluster.HideItem("tile_1")
ShowTile2Icon(duration := -1)        => RadialCluster.ShowItem("tile_2", duration)
HideTile2Icon(*)                       => RadialCluster.HideItem("tile_2")
ShowTile3Icon(duration := -1)        => RadialCluster.ShowItem("tile_3", duration)
HideTile3Icon(*)                       => RadialCluster.HideItem("tile_3")
ShowTile4Icon(duration := -1)        => RadialCluster.ShowItem("tile_4", duration)
HideTile4Icon(*)                       => RadialCluster.HideItem("tile_4")
ShowTile5Icon(duration := -1)        => RadialCluster.ShowItem("tile_5", duration)
HideTile5Icon(*)                       => RadialCluster.HideItem("tile_5")
ShowTile6Icon(duration := -1)        => RadialCluster.ShowItem("tile_6", duration)
HideTile6Icon(*)                       => RadialCluster.HideItem("tile_6")
ShowVSCodeIcon(duration := -1)       => RadialCluster.ShowItem("vscode", duration)
HideVSCodeIcon(*)                      => RadialCluster.HideItem("vscode")
````

---

### 10. `Z-Lib\SysUtils.ahk`

* **文件名**：`SysUtils.ahk`
* **相对路径**：`Z-Lib\SysUtils.ahk`
* **绝对路径**：`C:\Users\raymond\Desktop\Hotkey-R\Z-Lib\SysUtils.ahk`
* **文件类型**：AutoHotkey 脚本 (`.ahk`)
* **代码行数**：1123 行

````autohotkey
#Requires AutoHotkey v2.0
; ==============================================================================
; 文件: Z-Lib\SysUtils.ahk
; 说明: 系统级辅助工具集合 (DPI感测、安全锚点、防死锁剪贴板、置顶、输入法切换、非阻塞通知服务)
; ==============================================================================

class SysUtils {
    static fallbackToastGui     := ""
    static nextTipOverride      := ""
    static lastServerLaunchTick := 0

    ; --- 设定下一次 ShowTip 的单次覆写参数 (用于短时状态提示与跟随鼠标展示) ---
    static SetNextTipOverride(durationMs, followMouse := true, validWindowMs := 1500) {
        this.nextTipOverride := {
            duration: durationMs,
            followMouse: followMouse,
            expireTick: A_TickCount + validWindowMs
        }
    }

    ; --- 剪贴板安全操作，彻底规避争用报错 ---
    static SafeGetClipboard(maxAttempts := 6, delayMs := 35) {
        Loop maxAttempts {
            try {
                return A_Clipboard
            } catch {
                Sleep(delayMs)
            }
        }
        return ""
    }

    static SafeSetClipboard(val, maxAttempts := 6, delayMs := 35) {
        Loop maxAttempts {
            try {
                A_Clipboard := val
                return true
            } catch {
                Sleep(delayMs)
            }
        }
        return false
    }

    static SafeGetClipboardAll(maxAttempts := 8, delayMs := 35) {
        Loop maxAttempts {
            try {
                return ClipboardAll()
            } catch {
                Sleep(delayMs)
            }
        }
        return ""
    }

    ; --- 鼠标与屏幕多 DPI 自适应计算 ---
    static GetMonitorDpi(mX, mY) {
        pt := ((mY & 0xFFFFFFFF) << 32) | (mX & 0xFFFFFFFF)
        hMon := DllCall("User32\MonitorFromPoint", "Int64", pt, "UInt", 2, "Ptr")
        if !hMon
            return A_ScreenDPI

        dpiX := 0, dpiY := 0
        hr := DllCall("Shcore\GetDpiForMonitor", "Ptr", hMon, "Int", 0, "UInt*", &dpiX, "UInt*", &dpiY, "HRESULT")
        return (hr == 0 && dpiX > 0) ? dpiX : A_ScreenDPI
    }

    static CalcSafeAnchor() {
        global g_AnchorX, g_AnchorY, g_CurrentScale
        global g_MonLeft, g_MonTop, g_MonRight, g_MonBottom

        oldCoord := A_CoordModeMouse
        CoordMode("Mouse", "Screen")
        MouseGetPos(&mX, &mY)
        CoordMode("Mouse", oldCoord)

        monIndex := 1
        Loop MonitorGetCount() {
            MonitorGetWorkArea(A_Index, &wL, &wT, &wR, &wB)
            if (mX >= wL && mX < wR && mY >= wT && mY < wB) {
                monIndex := A_Index
                break
            }
        }
        MonitorGetWorkArea(monIndex, &monLeft, &monTop, &monRight, &monBottom)

        g_MonLeft   := monLeft
        g_MonTop    := monTop
        g_MonRight  := monRight
        g_MonBottom := monBottom

        curDpi := this.GetMonitorDpi(mX, mY)
        g_CurrentScale := curDpi / 96.0

        padLeft   := Round(270 * g_CurrentScale)
        padRight  := Round(260 * g_CurrentScale)
        padTop    := Round(210 * g_CurrentScale)
        padBottom := Round(200 * g_CurrentScale)

        g_AnchorX := Max(monLeft + padLeft, Min(mX, monRight - padRight))
        g_AnchorY := Max(monTop + padTop, Min(mY, monBottom - padBottom))
    }

    ; --- 高速内存二进制 URL 编码 ---
    static UriEncode(str) {
        if (str == "")
            return ""
        static safeChars := "0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz-_.~"
        buf := Buffer(StrPut(str, "UTF-8"))
        StrPut(str, buf, "UTF-8")
        
        out := ""
        Loop buf.Size - 1 {
            byte := NumGet(buf, A_Index - 1, "UChar")
            char := Chr(byte)
            if InStr(safeChars, char)
                out .= char
            else
                out .= "%" . Format("{:02X}", byte)
        }
        return out
    }

    ; --- 智能窗口前置与激活 (带双端跨线程输入绑定与 Z 序强制置顶) ---
    static BringToTop(hwnd) {
        if !hwnd || !WinExist("ahk_id " . hwnd)
            return

        if (WinGetMinMax("ahk_id " . hwnd) == -1)
            try WinRestore("ahk_id " . hwnd)

        curThread := DllCall("Kernel32\GetCurrentThreadId", "UInt")
        fgHwnd := DllCall("User32\GetForegroundWindow", "Ptr")
        fgThread := fgHwnd ? DllCall("User32\GetWindowThreadProcessId", "Ptr", fgHwnd, "Ptr", 0, "UInt") : 0
        targetThread := DllCall("User32\GetWindowThreadProcessId", "Ptr", hwnd, "Ptr", 0, "UInt")

        if (fgThread && fgThread != curThread)
            DllCall("User32\AttachThreadInput", "UInt", curThread, "UInt", fgThread, "Int", 1)
        if (targetThread && targetThread != curThread && targetThread != fgThread)
            DllCall("User32\AttachThreadInput", "UInt", curThread, "UInt", targetThread, "Int", 1)

        ; HWND_TOP (0) + SWP_NOSIZE (0x0001) | SWP_NOMOVE (0x0002) | SWP_SHOWWINDOW (0x0040) = 0x0043
        DllCall("User32\SetWindowPos", "Ptr", hwnd, "Ptr", 0, "Int", 0, "Int", 0, "Int", 0, "Int", 0, "UInt", 0x0043)
        DllCall("User32\BringWindowToTop", "Ptr", hwnd)
        DllCall("User32\SetForegroundWindow", "Ptr", hwnd)
        if (DllCall("User32\GetForegroundWindow", "Ptr") != hwnd) {
            try WinActivate("ahk_id " . hwnd)
        }

        if (targetThread && targetThread != curThread && targetThread != fgThread)
            DllCall("User32\AttachThreadInput", "UInt", curThread, "UInt", targetThread, "Int", 0)
        if (fgThread && fgThread != curThread)
            DllCall("User32\AttachThreadInput", "UInt", curThread, "UInt", fgThread, "Int", 0)
    }

    ; --- 读取 UIA TextRange 的 SafeArray 矩形 ---
    static ReadSafeArrayRect(pRange, &caretX, &caretY, &caretW, &caretH) {
        psa := 0
        try {
            ComCall(10, pRange, "Ptr*", &psa) ; IUIAutomationTextRange::GetBoundingRectangles
        } catch {
            return false
        }
        if !psa
            return false

        try {
            lBound := 0, uBound := -1
            DllCall("OleAut32\SafeArrayGetLBound", "Ptr", psa, "UInt", 1, "Int*", &lBound)
            DllCall("OleAut32\SafeArrayGetUBound", "Ptr", psa, "UInt", 1, "Int*", &uBound)
            if (uBound - lBound + 1 >= 4) {
                pvData := 0
                if (DllCall("OleAut32\SafeArrayAccessData", "Ptr", psa, "Ptr*", &pvData) == 0 && pvData) {
                    try {
                        rL := NumGet(pvData, 0, "Double")
                        rT := NumGet(pvData, 8, "Double")
                        rW := NumGet(pvData, 16, "Double")
                        rH := NumGet(pvData, 24, "Double")
                        if (rH > 0 && (rL != 0 || rT != 0)) {
                            caretX := Round(rL)
                            caretY := Round(rT)
                            caretW := Max(1, Round(rW))
                            caretH := Max(12, Round(rH))
                            return true
                        }
                    } finally {
                        DllCall("OleAut32\SafeArrayUnaccessData", "Ptr", psa)
                    }
                }
            }
        } finally {
            DllCall("OleAut32\SafeArrayDestroy", "Ptr", psa)
        }
        return false
    }

    static ExtractTextRangeRect(pRange, &caretX, &caretY, &caretW, &caretH) {
        if this.ReadSafeArrayRect(pRange, &caretX, &caretY, &caretW, &caretH)
            return true

        ; 若折叠光标范围返回空矩形，克隆后扩展 1 个字符 (TextUnit_Character = 0) 读取字符位置
        pClone := 0
        try {
            ComCall(3, pRange, "Ptr*", &pClone) ; Clone
            if pClone {
                try {
                    ComCall(6, pClone, "Int", 0) ; ExpandToEnclosingUnit(TextUnit_Character)
                    if this.ReadSafeArrayRect(pClone, &caretX, &caretY, &caretW, &caretH)
                        return true
                } finally {
                    ObjRelease(pClone)
                }
            }
        }
        return false
    }

    ; --- 通过 Windows UI Automation 获取现代应用 (Chrome/Edge/VS Code/Electron/Win11记事本) 光标位置 ---
    static GetUiaCaretRect(&caretX, &caretY, &caretW, &caretH) {
        caretX := 0, caretY := 0, caretW := 0, caretH := 0
        try {
            uia := ComObject("{ff48dba4-60ef-4201-aa87-54103eef594e}", "{30cbe57d-d9d0-452a-ab13-7ac5ac4825ee}")
            if !uia
                return false

            pElem := 0
            ComCall(8, uia, "Ptr*", &pElem) ; GetFocusedElement
            if !pElem
                return false

            try {
                ; 1. 优先尝试 TextPattern2 (10024) -> GetCaretRange
                pTextPat2 := 0
                try ComCall(16, pElem, "Int", 10024, "Ptr*", &pTextPat2)
                if pTextPat2 {
                    try {
                        isActive := 0
                        pRange := 0
                        try ComCall(10, pTextPat2, "Int*", &isActive, "Ptr*", &pRange)
                        if pRange {
                            try {
                                if this.ExtractTextRangeRect(pRange, &caretX, &caretY, &caretW, &caretH)
                                    return true
                            } finally {
                                ObjRelease(pRange)
                            }
                        }
                    } finally {
                        ObjRelease(pTextPat2)
                    }
                }

                ; 2. 回退尝试 TextPattern (10014) -> GetSelection
                pTextPat := 0
                try ComCall(16, pElem, "Int", 10014, "Ptr*", &pTextPat)
                if pTextPat {
                    try {
                        pRangeArr := 0
                        try ComCall(5, pTextPat, "Ptr*", &pRangeArr)
                        if pRangeArr {
                            try {
                                len := 0
                                ComCall(3, pRangeArr, "Int*", &len)
                                if (len > 0) {
                                    pRange := 0
                                    ComCall(4, pRangeArr, "Int", 0, "Ptr*", &pRange)
                                    if pRange {
                                        try {
                                            if this.ExtractTextRangeRect(pRange, &caretX, &caretY, &caretW, &caretH)
                                                return true
                                        } finally {
                                            ObjRelease(pRange)
                                        }
                                    }
                                }
                            } finally {
                                ObjRelease(pRangeArr)
                            }
                        }
                    } finally {
                        ObjRelease(pTextPat)
                    }
                }

                ; 3. 若光标矩形为空 (如空搜索框)，回退到聚焦输入框控件本身的屏幕边框
                rectBuf := Buffer(16, 0)
                if (ComCall(43, pElem, "Ptr", rectBuf) == 0) {
                    rL := NumGet(rectBuf, 0, "Int")
                    rT := NumGet(rectBuf, 4, "Int")
                    rR := NumGet(rectBuf, 8, "Int")
                    rB := NumGet(rectBuf, 12, "Int")
                    rW := rR - rL
                    rH := rB - rT
                    if (rW > 10 && rH >= 12 && rH <= 260 && (rL != 0 || rT != 0)) {
                        caretX := rL + 6
                        caretY := rT
                        caretW := 2
                        caretH := rH
                        return true
                    }
                }
            } finally {
                ObjRelease(pElem)
            }
        }
        return false
    }

    ; --- 四级联动获取当前文本输入光标 (Caret) 的屏幕物理坐标与尺寸 ---
    static GetCaretScreenRect(&caretX, &caretY, &caretW, &caretH) {
        caretX := 0, caretY := 0, caretW := 0, caretH := 0

        ; 1. Win32 GetGUIThreadInfo (传统 Win32 编辑框、对话框、资源管理器重命名)
        fgHwnd := DllCall("User32\GetForegroundWindow", "Ptr")
        focusHwnd := fgHwnd
        if (fgHwnd) {
            fgThread := DllCall("User32\GetWindowThreadProcessId", "Ptr", fgHwnd, "Ptr", 0, "UInt")
            if (fgThread) {
                gtiSize := 8 + (6 * A_PtrSize) + 16
                gti := Buffer(gtiSize, 0)
                NumPut("UInt", gtiSize, gti, 0)
                if DllCall("User32\GetGUIThreadInfo", "UInt", fgThread, "Ptr", gti) {
                    fHwnd := NumGet(gti, 8 + A_PtrSize, "Ptr")
                    if (fHwnd && DllCall("User32\IsWindow", "Ptr", fHwnd))
                        focusHwnd := fHwnd

                    hwndCaret := NumGet(gti, 8 + (5 * A_PtrSize), "Ptr")
                    rcOff := 8 + (6 * A_PtrSize)
                    cL := NumGet(gti, rcOff + 0, "Int")
                    cT := NumGet(gti, rcOff + 4, "Int")
                    cR := NumGet(gti, rcOff + 8, "Int")
                    cB := NumGet(gti, rcOff + 12, "Int")
                    if (hwndCaret && cB > cT) {
                        pt := Buffer(8, 0)
                        NumPut("Int", cL, pt, 0)
                        NumPut("Int", cT, pt, 4)
                        if DllCall("User32\ClientToScreen", "Ptr", hwndCaret, "Ptr", pt) {
                            sx := NumGet(pt, 0, "Int")
                            sy := NumGet(pt, 4, "Int")
                            if (sx != 0 || sy != 0) {
                                caretX := sx
                                caretY := sy
                                caretW := Max(1, cR - cL)
                                caretH := cB - cT
                                return true
                            }
                        }
                    }
                }
            }
        }

        ; 2. Windows UI Automation (Chrome / Edge / VS Code / Electron / Office / Win11 记事本)
        if this.GetUiaCaretRect(&caretX, &caretY, &caretW, &caretH)
            return true

        ; 3. MSAA IAccessible OBJID_CARET (0xFFFFFFF8)
        if (focusHwnd) {
            try {
                iidAcc := Buffer(16)
                DllCall("ole32\CLSIDFromString", "Str", "{618736E0-3C3D-11CF-810C-00AA00389B71}", "Ptr", iidAcc)
                pAcc := 0
                if (DllCall("oleacc\AccessibleObjectFromWindow", "Ptr", focusHwnd, "UInt", 0xFFFFFFF8, "Ptr", iidAcc, "Ptr*", &pAcc) == 0 && pAcc) {
                    acc := ComValue(9, pAcc)
                    px := 0, py := 0, pw := 0, ph := 0
                    acc.accLocation(&px, &py, &pw, &ph, 0)
                    if (ph > 0 && (px != 0 || py != 0)) {
                        caretX := px
                        caretY := py
                        caretW := Max(1, pw)
                        caretH := ph
                        return true
                    }
                }
            }
        }

        ; 4. AHK v2 内置 CaretGetPos(&x, &y)
        cX := 0, cY := 0
        oldMode := A_CoordModeCaret
        CoordMode("Caret", "Screen")
        found := CaretGetPos(&cX, &cY)
        CoordMode("Caret", oldMode)

        if (found && (cX != 0 || cY != 0)) {
            dpi := this.GetMonitorDpi(cX, cY)
            caretX := cX
            caretY := cY
            caretW := Max(1, Round(2 * (dpi / 96.0)))
            caretH := Max(16, Round(22 * (dpi / 96.0)))
            return true
        }

        return false
    }

    ; ==============================================================================
    ;     【当前输入法名称探测与标准化 (如 English(US) / Chinese(Wetype))】
    ; ==============================================================================

    static GuidPtrToString(pGuid) {
        buf := Buffer(80, 0)
        len := DllCall("ole32\StringFromGUID2", "Ptr", pGuid, "Ptr", buf, "Int", 40, "Int")
        return (len > 0) ? StrGet(buf, "UTF-16") : ""
    }

    static LookupTipDescription(clsidStr, langId, guidStr) {
        if (clsidStr == "" || clsidStr == "{00000000-0000-0000-0000-000000000000}")
            return ""

        langHex := Format("0x{:08X}", langId)
        desc := ""

        if (guidStr != "" && guidStr != "{00000000-0000-0000-0000-000000000000}") {
            tipKey := "HKEY_LOCAL_MACHINE\SOFTWARE\Microsoft\CTF\TIP\" . clsidStr . "\LanguageProfile\" . langHex . "\" . guidStr
            try desc := RegRead(tipKey, "Description")
            if (desc == "") {
                try {
                    rawDisp := RegRead(tipKey, "Display Description")
                    if (rawDisp != "") {
                        outBuf := Buffer(256, 0)
                        if (DllCall("Shlwapi\SHLoadIndirectString", "Str", rawDisp, "Ptr", outBuf, "UInt", 128, "Ptr", 0) == 0)
                            desc := StrGet(outBuf, "UTF-16")
                    }
                }
            }
        }

        if (desc == "") {
            try desc := RegRead("HKEY_CLASSES_ROOT\CLSID\" . clsidStr)
        }
        return Trim(String(desc))
    }

    static LookupKeyboardLayoutName(layoutId) {
        klid := Format("{:08X}", layoutId)
        try {
            subKlid := RegRead("HKEY_CURRENT_USER\Keyboard Layout\Substitutes", klid)
            if (subKlid != "")
                klid := subKlid
        }

        keyPath := "HKEY_LOCAL_MACHINE\SYSTEM\CurrentControlSet\Control\Keyboard Layouts\" . klid
        layoutText := ""
        try {
            dispName := RegRead(keyPath, "Layout Display Name")
            if (dispName != "") {
                outBuf := Buffer(256, 0)
                if (DllCall("Shlwapi\SHLoadIndirectString", "Str", dispName, "Ptr", outBuf, "UInt", 128, "Ptr", 0) == 0)
                    layoutText := StrGet(outBuf, "UTF-16")
            }
        }
        if (layoutText == "") {
            try layoutText := RegRead(keyPath, "Layout Text")
        }
        return Trim(String(layoutText))
    }

    static GetEnglishLanguageName(langId) {
        primLang := langId & 0x3FF
        switch primLang {
            case 0x09: return "English"
            case 0x04: return "Chinese"
            case 0x11: return "Japanese"
            case 0x12: return "Korean"
            case 0x0C: return "French"
            case 0x07: return "German"
            case 0x0A: return "Spanish"
            case 0x19: return "Russian"
        }

        buf := Buffer(128, 0)
        if DllCall("Kernel32\GetLocaleInfoW", "UInt", langId, "UInt", 0x00001001, "Ptr", buf, "Int", 64, "Int") > 0 {
            name := Trim(StrGet(buf, "UTF-16"))
            if (name != "")
                return name
        }
        return "Input"
    }

    static FormatInputMethodLabel(langId, layoutId, rawName) {
        langName := this.GetEnglishLanguageName(langId)
        clean := Trim(String(rawName))

        ; 微信输入法 -> Chinese(Wetype)
        if RegExMatch(clean, "i)(微信|wetype|wechat)") {
            return langName . "(Wetype)"
        }

        ; 美式键盘 -> English(US)
        if (layoutId == 0x0409 && (clean == "" || RegExMatch(clean, "i)^(US|美式键盘|United States)$"))) {
            return "English(US)"
        }

        ; 常见第三方/系统输入法英文简称标准化
        if RegExMatch(clean, "i)(微软拼音|Microsoft Pinyin)")
            clean := "Microsoft Pinyin"
        else if RegExMatch(clean, "i)(微软五笔|Microsoft Wubi)")
            clean := "Microsoft Wubi"
        else if RegExMatch(clean, "i)(搜狗|Sogou)")
            clean := "Sogou"
        else if RegExMatch(clean, "i)(百度|Baidu)")
            clean := "Baidu"
        else if RegExMatch(clean, "i)(讯飞|iFly)")
            clean := "iFlytek"
        else if RegExMatch(clean, "i)(QQ拼音|QQ五笔|QQ输入法)")
            clean := "QQ"
        else if RegExMatch(clean, "i)(小狼毫|Rime|Weasel)")
            clean := "Rime"
        else if RegExMatch(clean, "i)(手心|PalmInput)")
            clean := "PalmInput"
        else if RegExMatch(clean, "i)(谷歌|Google)")
            clean := "Google"
        else if RegExMatch(clean, "i)^(US|美式键盘)$")
            clean := "US"

        ; 去除冗长的语言前缀 (如 "中文(简体) - " 或 "Chinese (Simplified) - ")
        clean := RegExReplace(clean, "^.*?\s-\s", "")
        clean := Trim(clean)

        if (clean == "")
            return langName

        return langName . "(" . clean . ")"
    }

    static GetCurrentInputMethodName(fgThread := 0) {
        if (!fgThread) {
            fgHwnd := DllCall("User32\GetForegroundWindow", "Ptr")
            if (fgHwnd)
                fgThread := DllCall("User32\GetWindowThreadProcessId", "Ptr", fgHwnd, "Ptr", 0, "UInt")
        }

        hkl := DllCall("User32\GetKeyboardLayout", "UInt", fgThread, "UPtr")
        if (!hkl)
            hkl := DllCall("User32\GetKeyboardLayout", "UInt", 0, "UPtr")

        langId := hkl & 0xFFFF
        layoutId := (hkl >> 16) & 0xFFFF
        rawDesc := ""

        ; 1. 查询 Windows TSF 活跃输入法配置 (ITfInputProcessorProfileMgr::GetActiveProfile)
        pMgr := 0
        try {
            if (DllCall("msctf\TF_CreateInputProcessorProfileMgr", "Ptr*", &pMgr, "HRESULT") == 0 && pMgr) {
                try {
                    catid := Buffer(16, 0)
                    DllCall("ole32\CLSIDFromString", "Str", "{34745C63-B2F0-4784-8B67-5E12C8701A31}", "Ptr", catid)
                    prof := Buffer(88, 0)
                    if (ComCall(8, pMgr, "Ptr", catid, "Ptr", prof) == 0) {
                        profType := NumGet(prof, 0, "UInt")
                        profLangId := NumGet(prof, 4, "UShort")
                        if (profType == 1 && (profLangId == langId || langId == 0)) {
                            if (langId == 0)
                                langId := profLangId
                            clsidStr := this.GuidPtrToString(prof.Ptr + 8)
                            guidStr := this.GuidPtrToString(prof.Ptr + 24)
                            rawDesc := this.LookupTipDescription(clsidStr, profLangId, guidStr)
                        }
                    }
                } finally {
                    ObjRelease(pMgr)
                }
            }
        }

        ; 2. 回退读取当前语言在 CTF Assemblies 中的默认活跃 TSF TIP 配置
        if (rawDesc == "" && langId != 0 && layoutId != 0x0409) {
            asmKey := "HKEY_CURRENT_USER\Software\Microsoft\CTF\Assemblies\" . Format("0x{:08X}", langId) . "\{34745C63-B2F0-4784-8B67-5E12C8701A31}"
            clsidStr := "", guidStr := ""
            try clsidStr := RegRead(asmKey, "Default")
            try guidStr := RegRead(asmKey, "Profile")
            if (clsidStr != "" && clsidStr != "{00000000-0000-0000-0000-000000000000}") {
                rawDesc := this.LookupTipDescription(clsidStr, langId, guidStr)
            }
        }

        ; 3. 若为纯键盘布局 (如美式键盘 0x04090409)，读取系统键盘布局名称
        if (rawDesc == "" && layoutId != 0) {
            rawDesc := this.LookupKeyboardLayoutName(layoutId)
        }

        return this.FormatInputMethodLabel(langId, layoutId, rawDesc)
    }

    ; ==============================================================================
    ;     【输入法极速切换引擎 (WM_INPUTLANGCHANGEREQUEST 优先 + Win+Space 兜底)】
    ; ==============================================================================

    static SwitchInputMethod(playSound := false) {
        static isSwitching := false
        if (isSwitching)
            return
        isSwitching := true

        try {
            switched := false
            fgHwnd := DllCall("User32\GetForegroundWindow", "Ptr")
            fgThread := 0

            if (fgHwnd) {
                fgThread := DllCall("User32\GetWindowThreadProcessId", "Ptr", fgHwnd, "Ptr", 0, "UInt")
                if (fgThread) {
                    curHKL := DllCall("User32\GetKeyboardLayout", "UInt", fgThread, "UPtr")

                    targetHwnd := fgHwnd
                    gtiSize := 8 + (6 * A_PtrSize) + 16
                    gti := Buffer(gtiSize, 0)
                    NumPut("UInt", gtiSize, gti, 0)
                    if DllCall("User32\GetGUIThreadInfo", "UInt", fgThread, "Ptr", gti) {
                        focusHwnd := NumGet(gti, 8 + A_PtrSize, "Ptr")
                        if (focusHwnd && DllCall("User32\IsWindow", "Ptr", focusHwnd))
                            targetHwnd := focusHwnd
                    }

                    count := DllCall("User32\GetKeyboardLayoutList", "Int", 0, "Ptr", 0, "Int")
                    if (count >= 2) {
                        hklBuf := Buffer(count * A_PtrSize, 0)
                        actual := DllCall("User32\GetKeyboardLayoutList", "Int", count, "Ptr", hklBuf, "Int")
                        nextHKL := 0

                        Loop actual {
                            hkl := NumGet(hklBuf, (A_Index - 1) * A_PtrSize, "UPtr")
                            if (hkl == curHKL) {
                                nextIdx := (A_Index < actual) ? (A_Index + 1) : 1
                                nextHKL := NumGet(hklBuf, (nextIdx - 1) * A_PtrSize, "UPtr")
                                break
                            }
                        }

                        if (!nextHKL && actual >= 2) {
                            firstHKL := NumGet(hklBuf, 0, "UPtr")
                            secondHKL := NumGet(hklBuf, A_PtrSize, "UPtr")
                            nextHKL := (firstHKL == curHKL) ? secondHKL : firstHKL
                        }

                        if (nextHKL && nextHKL != curHKL) {
                            DllCall("User32\PostMessage", "Ptr", targetHwnd, "UInt", 0x0050, "UPtr", 0, "Ptr", nextHKL)
                            Sleep(25)
                            newHKL := DllCall("User32\GetKeyboardLayout", "UInt", fgThread, "UPtr")
                            if (newHKL != curHKL) {
                                switched := true
                            }
                        }
                    }
                }
            }

            if (!switched) {
                SendEvent("{Blind}{Ctrl Up}{Shift Up}{Alt Up}")
                Sleep(15)
                SendEvent("{LWin Down}")
                Sleep(20)
                SendEvent("{Space}")
                Sleep(20)
                SendEvent("{LWin Up}")
                Sleep(45)
            }

            imeLabel := this.GetCurrentInputMethodName(fgThread)

            ; 显示在文本光标下方，持续 1.5 秒，面板与字体保持协调紧凑风格
            toastOpts := {
                fontSize: 10.5,
                paddingX: 11,
                paddingY: 7,
                radius: 9,
                textColor: "#15803D",
                borderColor: "#BBF7D0"
            }
            if (playSound)
                toastOpts.sound := "ding"
            caretX := 0, caretY := 0, caretW := 0, caretH := 0
            if this.GetCaretScreenRect(&caretX, &caretY, &caretW, &caretH) {
                toastOpts.anchor := "caret"
                toastOpts.x := caretX
                toastOpts.y := caretY + caretH
                toastOpts.caretHeight := caretH
            }
            this.ShowTip("⌨️ " . imeLabel, 1500, toastOpts)
        } finally {
            isSwitching := false
        }
    }

    ; --- 外部软件安全调起执行器 ---
    static SmartRun(Path) {
        if !FileExist(Path) {
            this.ShowTip("找不到文件: " . Path, -2000)
            return
        }

        SplitPath(Path, &outFileName, &outDir, &outExt)

        if RegExMatch(outExt, "i)^(bat|cmd)$") {
            Run('cmd.exe /c start "" "' Path '"', outDir)
            return
        } else if RegExMatch(outExt, "i)^vbs$") {
            Run('wscript.exe "' Path '"', outDir)
            return
        }

        if RegExMatch(outExt, "i)^exe$") {
            targetWin := "ahk_exe " . outFileName

            if WinExist(targetWin) {
                this.BringToTop(WinExist(targetWin))
                return
            }

            try {
                Run('"' Path '"', outDir)
                if WinWait(targetWin, , 4) {
                    Sleep(80)
                    this.BringToTop(WinExist(targetWin))
                }
            } catch as err {
                this.ShowTip("启动失败: " . err.Message, -2000)
            }
            return
        }

        Run('"' Path '"', outDir)
    }

    ; ==============================================================================
    ;     【通知系统：默认保持原样式；传入 options 时仅针对单次调用局部定制】
    ; ==============================================================================

    static HasToastOption(opts, key) {
        if !IsObject(opts)
            return false
        if (opts is Map)
            return opts.Has(key)
        return opts.HasOwnProp(key)
    }

    static GetToastOption(opts, key, defaultVal) {
        if !IsObject(opts)
            return defaultVal
        if (opts is Map)
            return opts.Has(key) ? opts[key] : defaultVal
        return opts.HasOwnProp(key) ? opts.%key% : defaultVal
    }

    static NormalizeHexColor(rawCol, allowEmpty := true) {
        col := Trim(String(rawCol), " `t`r`n")
        if (col == "")
            return allowEmpty ? "" : "#1E293B"
        col := RegExReplace(col, "^(#|0x)", "")
        if RegExMatch(col, "i)^[0-9a-f]{6}$")
            return "#" . StrUpper(col)
        return allowEmpty ? "" : "#1E293B"
    }

    static ShowTip(text, duration := 1500, options := "") {
        global PORT_Notification

        ; 消费单次通知覆写参数（用于短时状态提示与跟随鼠标展示）
        if IsObject(this.nextTipOverride) {
            ov := this.nextTipOverride
            this.nextTipOverride := ""
            if (A_TickCount <= ov.expireTick) {
                if (ov.duration > 0)
                    duration := ov.duration
                if (ov.followMouse) {
                    oldCoord := A_CoordModeMouse
                    CoordMode("Mouse", "Screen")
                    MouseGetPos(&mX, &mY)
                    CoordMode("Mouse", oldCoord)

                    if !IsObject(options) {
                        options := { anchor: "mouse", x: mX + 16, y: mY + 16 }
                    } else if (options is Map) {
                        if !options.Has("anchor")
                            options["anchor"] := "mouse"
                        if !options.Has("x")
                            options["x"] := mX + 16
                        if !options.Has("y")
                            options["y"] := mY + 16
                    } else {
                        if !options.HasOwnProp("anchor")
                            options.anchor := "mouse"
                        if !options.HasOwnProp("x")
                            options.x := mX + 16
                        if !options.HasOwnProp("y")
                            options.y := mY + 16
                    }
                }
            }
        }

        dur := Abs(duration)
        if (dur <= 0)
            dur := 1500

        port := IsSet(PORT_Notification) ? PORT_Notification : "15057"
        safeText := HttpHelper.EscapeJson(text)

        ; 未传入单条定制参数时，100% 沿用原始默认通知载荷与行为
        if !IsObject(options) {
            payload := '{"text": "' . safeText . '", "duration": ' . dur . ', "type": "info"}'
            res := HttpHelper.PostJson("http://127.0.0.1:" . port . "/toast", payload, false, 80)
            if (res != "" && InStr(res, "OK"))
                return

            ; 异步自愈通知微服务，严禁在热键钩子线程中同步 Sleep 阻塞
            SetTimer(() => SysUtils.EnsureNotificationServerRunning(), -1)
            ToolTip(text)
            SetTimer(() => ToolTip(), -dur)
            return
        }

        ; 仅当显式传入 options 时，附加单条覆盖字段
        tipType := Trim(String(this.GetToastOption(options, "type", "info")))
        if (tipType == "")
            tipType := "info"

        payload := '{"text": "' . safeText . '", "duration": ' . dur . ', "type": "' . HttpHelper.EscapeJson(tipType) . '"'

        if (this.HasToastOption(options, "font")) {
            fName := Trim(String(this.GetToastOption(options, "font", "")))
            if (fName != "")
                payload .= ', "font": "' . HttpHelper.EscapeJson(fName) . '"'
        }
        if (this.HasToastOption(options, "fontSize")) {
            fSize := Number(this.GetToastOption(options, "fontSize", 0))
            if (fSize > 0)
                payload .= ', "fontSize": ' . fSize
        }
        if (this.HasToastOption(options, "fontBold")) {
            fBold := this.GetToastOption(options, "fontBold", false) ? "true" : "false"
            payload .= ', "fontBold": ' . fBold
        }
        if (this.HasToastOption(options, "textColor")) {
            tCol := this.NormalizeHexColor(this.GetToastOption(options, "textColor", ""), true)
            if (tCol != "")
                payload .= ', "textColor": "' . tCol . '"'
        }
        if (this.HasToastOption(options, "bgColor")) {
            bCol := this.NormalizeHexColor(this.GetToastOption(options, "bgColor", ""), true)
            if (bCol != "")
                payload .= ', "bgColor": "' . bCol . '"'
        }
        if (this.HasToastOption(options, "borderColor")) {
            bdCol := this.NormalizeHexColor(this.GetToastOption(options, "borderColor", ""), true)
            if (bdCol != "")
                payload .= ', "borderColor": "' . bdCol . '"'
        }
        if (this.HasToastOption(options, "width")) {
            pW := Integer(this.GetToastOption(options, "width", 0))
            if (pW > 0)
                payload .= ', "width": ' . pW
        }
        if (this.HasToastOption(options, "height")) {
            pH := Integer(this.GetToastOption(options, "height", 0))
            if (pH > 0)
                payload .= ', "height": ' . pH
        }
        if (this.HasToastOption(options, "paddingX")) {
            padX := Integer(this.GetToastOption(options, "paddingX", -1))
            if (padX >= 0)
                payload .= ', "paddingX": ' . padX
        }
        if (this.HasToastOption(options, "paddingY")) {
            padY := Integer(this.GetToastOption(options, "paddingY", -1))
            if (padY >= 0)
                payload .= ', "paddingY": ' . padY
        }
        if (this.HasToastOption(options, "radius")) {
            rad := Integer(this.GetToastOption(options, "radius", -1))
            if (rad >= 0)
                payload .= ', "radius": ' . rad
        }
        if (this.HasToastOption(options, "anchor")) {
            anc := Trim(String(this.GetToastOption(options, "anchor", "")))
            if (anc != "")
                payload .= ', "anchor": "' . HttpHelper.EscapeJson(anc) . '"'
        }
        if (this.HasToastOption(options, "x")) {
            posX := Integer(this.GetToastOption(options, "x", 0))
            payload .= ', "x": ' . posX
        }
        if (this.HasToastOption(options, "y")) {
            posY := Integer(this.GetToastOption(options, "y", 0))
            payload .= ', "y": ' . posY
        }
        if (this.HasToastOption(options, "caretHeight")) {
            cH := Integer(this.GetToastOption(options, "caretHeight", 0))
            if (cH > 0)
                payload .= ', "caretHeight": ' . cH
        }
        if (this.HasToastOption(options, "sound")) {
            sndVal := this.GetToastOption(options, "sound", "")
            if (sndVal is Integer && sndVal == 1) {
                payload .= ', "sound": "ding"'
            } else {
                sndName := Trim(String(sndVal))
                if (sndName != "" && sndName != "0" && StrLower(sndName) != "false" && StrLower(sndName) != "none")
                    payload .= ', "sound": "' . HttpHelper.EscapeJson(sndName) . '"'
            }
        }

        payload .= '}'

        res := HttpHelper.PostJson("http://127.0.0.1:" . port . "/toast", payload, false, 80)
        if (res != "" && InStr(res, "OK"))
            return

        SetTimer(() => SysUtils.EnsureNotificationServerRunning(), -1)
        this.ShowFallbackToast(text, dur, options)
    }

    static ShowFallbackToast(text, durationMs, options) {
        this.HideFallbackToast()

        fName  := Trim(String(this.GetToastOption(options, "font", "Microsoft YaHei UI")))
        fSize  := Number(this.GetToastOption(options, "fontSize", 10))
        fBold  := this.GetToastOption(options, "fontBold", false) ? "bold" : "norm"
        tCol   := this.NormalizeHexColor(this.GetToastOption(options, "textColor", "#1E293B"), false)
        bCol   := this.NormalizeHexColor(this.GetToastOption(options, "bgColor", "#FFFFFF"), false)
        pW     := Integer(this.GetToastOption(options, "width", 0))
        pH     := Integer(this.GetToastOption(options, "height", 0))
        padX   := Integer(this.GetToastOption(options, "paddingX", 16))
        padY   := Integer(this.GetToastOption(options, "paddingY", 10))

        if (fName == "")
            fName := "Microsoft YaHei UI"
        if (fSize <= 0)
            fSize := 10
        if (padX < 0)
            padX := 16
        if (padY < 0)
            padY := 10

        g := Gui("+AlwaysOnTop -Caption +ToolWindow +Border +E0x20")
        g.BackColor := SubStr(bCol, 2)
        g.MarginX := padX
        g.MarginY := padY
        g.SetFont("s" . Round(fSize) . " " . fBold . " c" . SubStr(tCol, 2), fName)

        txtOpts := ""
        if (pW > 0)
            txtOpts .= " w" . Max(40, pW - (padX * 2)) . " Center"
        if (pH > 0)
            txtOpts .= " h" . Max(20, pH - (padY * 2)) . " +0x200"

        g.Add("Text", Trim(txtOpts), text)
        g.Show("Hide")
        gw := 0, gh := 0
        g.GetPos(,, &gw, &gh)

        refX := 0, refY := 0
        hasCustomPos := this.HasToastOption(options, "x") && this.HasToastOption(options, "y")
        if (hasCustomPos) {
            refX := Integer(this.GetToastOption(options, "x", 0))
            refY := Integer(this.GetToastOption(options, "y", 0))
        } else {
            oldCoord := A_CoordModeMouse
            CoordMode("Mouse", "Screen")
            MouseGetPos(&refX, &refY)
            CoordMode("Mouse", oldCoord)
        }

        wL := 0, wT := 0, wR := 0, wB := 0
        MonitorGetWorkArea(MonitorGetPrimary(), &wL, &wT, &wR, &wB)
        Loop MonitorGetCount() {
            mL := 0, mT := 0, mR := 0, mB := 0
            MonitorGetWorkArea(A_Index, &mL, &mT, &mR, &mB)
            if (refX >= mL && refX < mR && refY >= mT && refY < mB) {
                wL := mL, wT := mT, wR := mR, wB := mB
                break
            }
        }

        if (hasCustomPos) {
            anchorType := Trim(String(this.GetToastOption(options, "anchor", "")))
            caretH := Integer(this.GetToastOption(options, "caretHeight", 0))
            if (anchorType == "caret") {
                posX := Max(wL + 8, Min(refX, wR - gw - 8))
                posY := refY + 6
                if (posY + gh > wB) {
                    posY := Max(wT + 8, (refY - caretH) - gh - 6)
                }
            } else {
                posX := Max(wL + 8, Min(refX, wR - gw - 8))
                posY := Max(wT + 8, Min(refY, wB - gh - 8))
            }
        } else {
            posX := refX + 16
            posY := refY + 16
            if (posX + gw > wR)
                posX := refX - gw - 8
            if (posY + gh > wB)
                posY := refY - gh - 8
            posX := Max(wL + 8, Min(posX, wR - gw - 8))
            posY := Max(wT + 8, Min(posY, wB - gh - 8))
        }

        g.Show("x" . posX . " y" . posY . " NoActivate")
        this.fallbackToastGui := g
        SetTimer(() => SysUtils.HideFallbackToast(), -durationMs)
    }

    static HideFallbackToast(*) {
        SetTimer(() => SysUtils.HideFallbackToast(), 0)
        if (this.fallbackToastGui) {
            try this.fallbackToastGui.Destroy()
            this.fallbackToastGui := ""
        }
    }

    static ShowLoading(msg := "处理中...", options := "") {
        this.ShowTip("⏳ " . msg, 3000, options)
    }

    static HideLoading() {
        global PORT_Notification
        this.HideFallbackToast()
        port := IsSet(PORT_Notification) ? PORT_Notification : "15057"
        HttpHelper.PostJson("http://127.0.0.1:" . port . "/hide_toast", "{}", false, 80)
    }

    ; --- 独立通知服务运行状态自检与非阻塞唤醒 (127.0.0.1:15057) ---
    static EnsureNotificationServerRunning() {
        global PORT_Notification, APP_NotificationServerPy
        port := IsSet(PORT_Notification) ? PORT_Notification : "15057"

        try {
            http := ComObject("WinHttp.WinHttpRequest.5.1")
            http.Open("GET", "http://127.0.0.1:" . port . "/ping", false)
            http.SetTimeouts(50, 50, 50, 80)
            http.Send()
            if (http.Status == 200)
                return true
        }

        if (this.lastServerLaunchTick > 0 && (A_TickCount - this.lastServerLaunchTick < 3000))
            return false

        serverScript := IsSet(APP_NotificationServerPy) ? APP_NotificationServerPy : (A_ScriptDir "\Z-Modules\notification_server.py")
        if !FileExist(serverScript)
            return false

        this.lastServerLaunchTick := A_TickCount
        SplitPath(serverScript,, &workDir)
        pywExe := this.ResolveValidPythonw(workDir)

        try {
            Run('"' pywExe '" "' serverScript '"', workDir, "Hide")
        }
        return true
    }

    static ResolveValidPythonw(workDir) {
        candidates := [
            workDir "\venv\Scripts\pythonw.exe",
            A_ScriptDir "\venv\Scripts\pythonw.exe",
            A_ScriptDir "\.venv\Scripts\pythonw.exe"
        ]
        for p in candidates {
            if FileExist(p)
                return p
        }

        Loop Files, EnvGet("LOCALAPPDATA") "\Programs\Python\Python*\pythonw.exe", "D" {
            if FileExist(A_LoopFileFullPath)
                return A_LoopFileFullPath
        }
        Loop Files, "C:\Python*\pythonw.exe", "D" {
            if FileExist(A_LoopFileFullPath)
                return A_LoopFileFullPath
        }
        Loop Files, EnvGet("ProgramFiles") "\Python*\pythonw.exe", "D" {
            if FileExist(A_LoopFileFullPath)
                return A_LoopFileFullPath
        }
        return "pythonw.exe"
    }

    static GetAhkExe() {
        ahkExe := A_AhkPath
        if !FileExist(ahkExe) || InStr(ahkExe, "AutoHotkeyUX.exe") {
            candidates := [
                "C:\Program Files\AutoHotkey\v2\AutoHotkey64.exe",
                "C:\Program Files\AutoHotkey\v2\AutoHotkey32.exe",
                A_ProgramFiles "\AutoHotkey\v2\AutoHotkey64.exe",
                A_ProgramFiles "\AutoHotkey\v2\AutoHotkey32.exe"
            ]
            for p in candidates {
                if FileExist(p)
                    return p
            }
        }
        return ahkExe
    }

    static ShowReloadSuccessGui() {
        this.ShowTip("脚本已重载", 1400)
    }

    static ShowReloadFailedGui(msg) {
        this.ShowTip("语法错误，重载已取消`n" . msg, 3200)
    }
}

; 保持向下兼容的全局包装别名
SafeGetClipboard(maxAttempts := 6, delayMs := 35) => SysUtils.SafeGetClipboard(maxAttempts, delayMs)
SafeSetClipboard(val, maxAttempts := 6, delayMs := 35) => SysUtils.SafeSetClipboard(val, maxAttempts, delayMs)
SafeGetClipboardAll(maxAttempts := 8, delayMs := 35) => SysUtils.SafeGetClipboardAll(maxAttempts, delayMs)
UriEncode(str) => SysUtils.UriEncode(str)
BringToTop(hwnd) => SysUtils.BringToTop(hwnd)
SwitchInputMethod(playSound := false) => SysUtils.SwitchInputMethod(playSound)
SmartRun(Path) => SysUtils.SmartRun(Path)
ShowTip(text, duration := 1500, options := "") => SysUtils.ShowTip(text, duration, options)
GetAhkExe() => SysUtils.GetAhkExe()
GetMonitorDpi(mX, mY) => SysUtils.GetMonitorDpi(mX, mY)
CalcSafeAnchor() => SysUtils.CalcSafeAnchor()
ShowLoading(msg := "处理中...", options := "") => SysUtils.ShowLoading(msg, options)
HideLoading() => SysUtils.HideLoading()
ShowReloadSuccessGui() => SysUtils.ShowReloadSuccessGui()
ShowReloadFailedGui(msg) => SysUtils.ShowReloadFailedGui(msg)
EnsureNotificationServerRunning() => SysUtils.EnsureNotificationServerRunning()
````

---

### 11. `Z-Lib\WindowCycle.ahk`

* **文件名**：`WindowCycle.ahk`
* **相对路径**：`Z-Lib\WindowCycle.ahk`
* **绝对路径**：`C:\Users\raymond\Desktop\Hotkey-R\Z-Lib\WindowCycle.ahk`
* **文件类型**：AutoHotkey 脚本 (`.ahk`)
* **代码行数**：781 行

````autohotkey
#Requires AutoHotkey v2.0
; ==============================================================================
; 文件: Lib\WindowCycle.ahk
; 说明: 多显示器感知、屏幕窗口焦点历史循环轮换游标引擎与窗口手势工具
; ==============================================================================

class WindowCycle {
    ; 按 HMONITOR 记录由 desktop.png 最小化的窗口，兜底跨屏最大化窗口 rcNormalPosition 偏移场景
    static lastDesktopMinimized := Map()

    ; --- 当前显示器内窗口焦点历史循环轮换 ---
    static Cycle() {
        global g_CycleWinList, g_CycleIndex, g_CycleLastTick, g_CycleMonitor

        curMon := this.GetCurrentMouseMonitor()
        now := A_TickCount

        if (now - g_CycleLastTick < 1500 && g_CycleMonitor == curMon && g_CycleWinList.Length > 0) {
            validList := []
            for h in g_CycleWinList {
                if WinExist("ahk_id " . h)
                    validList.Push(h)
            }
            g_CycleWinList := validList

            if (g_CycleWinList.Length > 0) {
                g_CycleIndex++
                if (g_CycleIndex > g_CycleWinList.Length)
                    g_CycleIndex := 1

                targetHwnd := g_CycleWinList[g_CycleIndex]
                SysUtils.BringToTop(targetHwnd)
                g_CycleLastTick := A_TickCount
                SetTimer(() => WindowCycle.ResetState(), -1500)
                return
            }
        }

        candidates := this.GetCandidateWindowsForMonitor(curMon)
        if (candidates.Length == 0)
            return

        g_CycleWinList  := candidates
        g_CycleMonitor  := curMon
        
        actHwnd := WinActive("A")
        if (actHwnd && candidates.Length > 1 && candidates[1] == actHwnd) {
            g_CycleIndex := 2
        } else {
            g_CycleIndex := 1
        }

        targetHwnd := g_CycleWinList[g_CycleIndex]
        SysUtils.BringToTop(targetHwnd)
        g_CycleLastTick := A_TickCount
        SetTimer(() => WindowCycle.ResetState(), -1500)
    }

    static ResetState() {
        global g_CycleWinList, g_CycleIndex, g_CycleLastTick, g_CycleMonitor
        g_CycleWinList  := []
        g_CycleIndex    := 0
        g_CycleLastTick := 0
        g_CycleMonitor  := 0
    }

    static GetCurrentMouseMonitor() {
        oldCoord := A_CoordModeMouse
        CoordMode("Mouse", "Screen")
        MouseGetPos(&mX, &mY)
        CoordMode("Mouse", oldCoord)

        Loop MonitorGetCount() {
            MonitorGetWorkArea(A_Index, &wL, &wT, &wR, &wB)
            if (mX >= wL && mX < wR && mY >= wT && mY < wB)
                return A_Index
        }
        return MonitorGetPrimary()
    }

    static GetCandidateWindowsForMonitor(targetMon) {
        candidates := []
        for hwnd in WinGetList() {
            if !WinExist("ahk_id " . hwnd)
                continue

            class := WinGetClass("ahk_id " . hwnd)
            if (class == "Progman" || class == "WorkerW" || class == "Shell_TrayWnd" 
             || class == "Shell_SecondaryTrayWnd" || class == "Windows.UI.Core.CoreWindow"
             || InStr(class, "Popup") || class == "XamlExplorerHostIslandWindow")
                continue

            title := WinGetTitle("ahk_id " . hwnd)
            if (title == "")
                continue

            exStyle := WinGetExStyle("ahk_id " . hwnd)
            if ((exStyle & 0x00000080) && !(exStyle & 0x00040000))
                continue

            owner := DllCall("User32\GetWindow", "Ptr", hwnd, "UInt", 4, "Ptr")
            if (owner != 0 && DllCall("User32\IsWindowVisible", "Ptr", owner))
                continue

            if !DllCall("User32\IsWindowVisible", "Ptr", hwnd)
                continue

            cloaked := 0
            DllCall("dwmapi\DwmGetWindowAttribute", "Ptr", hwnd, "UInt", 14, "UInt*", &cloaked, "UInt", 4)
            if (cloaked != 0)
                continue

            if !this.IsWindowOnMonitor(hwnd, targetMon)
                continue

            candidates.Push(hwnd)
        }
        return candidates
    }

    static IsWindowOnMonitor(hwnd, monIdx) {
        if !WinExist("ahk_id " . hwnd)
            return false

        MonitorGet(monIdx, &mL, &mT, &mR, &mB)

        if (WinGetMinMax("ahk_id " . hwnd) != -1) {
            try {
                WinGetPos(&wX, &wY, &wW, &wH, "ahk_id " . hwnd)
                midX := wX + (wW // 2)
                midY := wY + (wH // 2)
                return (midX >= mL && midX < mR && midY >= mT && midY < mB)
            }
            return false
        }

        wp := Buffer(44, 0)
        NumPut("UInt", 44, wp, 0)
        if DllCall("User32\GetWindowPlacement", "Ptr", hwnd, "Ptr", wp) {
            rcL := NumGet(wp, 28, "Int")
            rcT := NumGet(wp, 32, "Int")
            rcR := NumGet(wp, 36, "Int")
            rcB := NumGet(wp, 40, "Int")
            midX := (rcL + rcR) // 2
            midY := (rcT + rcB) // 2
            return (midX >= mL && midX < mR && midY >= mT && midY < mB)
        }
        return false
    }

    ; --- 通过 Win32 API 精准获取窗口所属 HMONITOR (兼容最小化窗口的 rcNormalPosition) ---
    static GetWindowMonitorHandle(hwnd) {
        if (!hwnd || !WinExist("ahk_id " . hwnd))
            return 0

        minMax := 0
        try minMax := WinGetMinMax("ahk_id " . hwnd)
        catch
            return 0

        if (minMax == -1) {
            wp := Buffer(44, 0)
            NumPut("UInt", 44, wp, 0)
            if DllCall("User32\GetWindowPlacement", "Ptr", hwnd, "Ptr", wp) {
                rcL := NumGet(wp, 28, "Int")
                rcT := NumGet(wp, 32, "Int")
                rcR := NumGet(wp, 36, "Int")
                rcB := NumGet(wp, 40, "Int")

                if ((rcR - rcL) <= 60 || (rcB - rcT) <= 60)
                    return 0

                return DllCall("User32\MonitorFromRect", "Ptr", wp.Ptr + 28, "UInt", 2, "Ptr")
            }
            return 0
        }

        ww := 0, wh := 0
        try WinGetPos(,, &ww, &wh, "ahk_id " . hwnd)
        if (ww <= 60 || wh <= 60)
            return 0

        return DllCall("User32\MonitorFromWindow", "Ptr", hwnd, "UInt", 2, "Ptr")
    }

    ; --- 校验是否为可操作的普通可见应用窗口 ---
    static IsValidNormalWindow(hwnd, myPID := 0) {
        if (!hwnd || !WinExist("ahk_id " . hwnd))
            return false

        if (!myPID)
            myPID := ProcessExist()

        try {
            if (WinGetPID("ahk_id " . hwnd) == myPID)
                return false
        } catch {
            return false
        }

        if !DllCall("User32\IsWindowVisible", "Ptr", hwnd)
            return false

        cloaked := 0
        DllCall("dwmapi\DwmGetWindowAttribute", "Ptr", hwnd, "UInt", 14, "UInt*", &cloaked, "UInt", 4)
        if (cloaked != 0)
            return false

        cls := ""
        try cls := WinGetClass("ahk_id " . hwnd)
        static ignoreClasses := Map(
            "Progman", true,
            "WorkerW", true,
            "Shell_TrayWnd", true,
            "Shell_SecondaryTrayWnd", true,
            "Windows.UI.Core.CoreWindow", true,
            "Shell_InputSwitchTopLevelWindow", true,
            "TC6ZYfhyypX7QR23UTd7KNcEo9njw6N8K6d", true,
            "XamlExplorerHostIslandWindow", true,
            "MultitaskingViewFrame", true,
            "ForegroundStaging", true,
            "NotifyIconOverflowWindow", true,
            "TaskListThumbnailWnd", true
        )
        if (cls == "" || ignoreClasses.Has(cls) || InStr(cls, "Tray"))
            return false

        exStyle := 0
        try exStyle := WinGetExStyle("ahk_id " . hwnd)
        if ((exStyle & 0x00000080) && !(exStyle & 0x00040000))
            return false

        return true
    }

    ; --- 解析屏幕坐标下方真正的顶层目标窗口 (兼容浮窗刚隐藏瞬间的 Z 序穿透) ---
    static ResolveTargetWindowAtPoint(mX, mY, rawHwnd := 0) {
        myPID := ProcessExist()

        if (rawHwnd && WinExist("ahk_id " . rawHwnd)) {
            rootHwnd := DllCall("User32\GetAncestor", "Ptr", rawHwnd, "UInt", 2, "Ptr")
            candHwnd := (rootHwnd && WinExist("ahk_id " . rootHwnd)) ? rootHwnd : rawHwnd
            if (this.IsValidNormalWindow(candHwnd, myPID))
                return candHwnd

            candPid := 0
            try candPid := WinGetPID("ahk_id " . candHwnd)
            if (candPid != myPID)
                return 0
        }

        for hwnd in WinGetList() {
            if !this.IsValidNormalWindow(hwnd, myPID)
                continue
            if (WinGetMinMax("ahk_id " . hwnd) == -1)
                continue
            try {
                WinGetPos(&wx, &wy, &ww, &wh, "ahk_id " . hwnd)
                if (mX >= wx && mX < wx + ww && mY >= wy && mY < wy + wh)
                    return hwnd
            }
        }
        return 0
    }

    ; --- 悬浮图标左键 (maximize.png) / 方向上键+左键：最大化鼠标所在的窗口；若已最大化则恢复正常大小 ---
    static MaximizeWindowUnderMouse(useFallbackActive := false) {
        global g_LastActiveTargetWin

        oldCoord := A_CoordModeMouse
        CoordMode("Mouse", "Screen")
        MouseGetPos(&mX, &mY, &rawHwnd)
        CoordMode("Mouse", oldCoord)

        targetHwnd := this.ResolveTargetWindowAtPoint(mX, mY, rawHwnd)

        if (!targetHwnd && useFallbackActive && IsSet(g_LastActiveTargetWin) && g_LastActiveTargetWin) {
            curMon := this.GetCurrentMouseMonitor()
            if (this.IsValidNormalWindow(g_LastActiveTargetWin)
             && WinGetMinMax("ahk_id " . g_LastActiveTargetWin) != -1
             && this.IsWindowOnMonitor(g_LastActiveTargetWin, curMon)) {
                targetHwnd := g_LastActiveTargetWin
            }
        }

        if (!targetHwnd || !WinExist("ahk_id " . targetHwnd)) {
            SysUtils.ShowTip("ℹ 当前鼠标位置无可用窗口", 1200)
            return
        }

        try {
            minMax := WinGetMinMax("ahk_id " . targetHwnd)
            if (minMax == -1) {
                WinRestore("ahk_id " . targetHwnd)
                minMax := 0
            }

            SysUtils.BringToTop(targetHwnd)

            if (minMax == 1) {
                WinRestore("ahk_id " . targetHwnd)
                if (WinExist("ahk_id " . targetHwnd) && WinGetMinMax("ahk_id " . targetHwnd) == 1) {
                    DllCall("User32\ShowWindow", "Ptr", targetHwnd, "Int", 9) ; SW_RESTORE 兜底
                }
                SysUtils.BringToTop(targetHwnd)
                SysUtils.ShowTip("🔄 已恢复当前窗口至正常大小", 1200)
            } else {
                WinMaximize("ahk_id " . targetHwnd)
                if (WinExist("ahk_id " . targetHwnd) && WinGetMinMax("ahk_id " . targetHwnd) != 1) {
                    DllCall("User32\ShowWindow", "Ptr", targetHwnd, "Int", 3) ; SW_MAXIMIZE 兜底
                }
                SysUtils.BringToTop(targetHwnd)
                SysUtils.ShowTip("⬜ 已最大化当前窗口", 1200)
            }
        } catch {
            SysUtils.ShowTip("❌ 窗口最大化/恢复失败", 1200)
        }
    }

    ; --- 悬浮图标 (desktop.png)：若当前屏幕有可见窗口则全部最小化；若已全部最小化则全部恢复原状 ---
    static MinimizeAllOnMouseMonitor() {
        oldCoord := A_CoordModeMouse
        CoordMode("Mouse", "Screen")
        MouseGetPos(&mX, &mY)
        CoordMode("Mouse", oldCoord)

        ; 使用 Win32 原生 HMONITOR 句柄精准锁定鼠标所在显示器 (MONITOR_DEFAULTTONEAREST = 2)
        pt := ((mY & 0xFFFFFFFF) << 32) | (mX & 0xFFFFFFFF)
        targetMonHandle := DllCall("User32\MonitorFromPoint", "Int64", pt, "UInt", 2, "Ptr")
        if !targetMonHandle
            return

        myPID := ProcessExist()
        visibleWins   := []
        minimizedWins := []
        seenMinMap    := Map()

        for hwnd in WinGetList() {
            if !this.IsValidNormalWindow(hwnd, myPID)
                continue

            minMax := 0
            try minMax := WinGetMinMax("ahk_id " . hwnd)
            catch
                continue

            title := ""
            try title := WinGetTitle("ahk_id " . hwnd)
            if (title == "")
                continue

            ; 跳过隶属于可见主窗口的子对话框 (主窗口最小化/恢复时会自动跟随)
            owner := DllCall("User32\GetWindow", "Ptr", hwnd, "UInt", 4, "Ptr")
            if (owner != 0 && DllCall("User32\IsWindowVisible", "Ptr", owner))
                continue

            winMonHandle := this.GetWindowMonitorHandle(hwnd)
            if (winMonHandle != targetMonHandle)
                continue

            if (minMax == -1) {
                minimizedWins.Push(hwnd)
                seenMinMap[hwnd] := true
            } else {
                visibleWins.Push(hwnd)
            }
        }

        ; 分支 A：鼠标所在屏幕仍有可见窗口 -> 将当前屏幕所有可见窗口最小化
        if (visibleWins.Length > 0) {
            minimizedCount := 0
            newlyMinimized := []
            newlyMinSet    := Map()

            for hwnd in visibleWins {
                try {
                    WinMinimize("ahk_id " . hwnd)
                    if (WinExist("ahk_id " . hwnd) && WinGetMinMax("ahk_id " . hwnd) != -1) {
                        DllCall("User32\ShowWindow", "Ptr", hwnd, "Int", 6) ; SW_MINIMIZE 兜底
                    }
                    if (WinExist("ahk_id " . hwnd) && WinGetMinMax("ahk_id " . hwnd) == -1) {
                        minimizedCount++
                        newlyMinimized.Push(hwnd)
                        newlyMinSet[hwnd] := true
                    }
                }
            }

            if (minimizedCount > 0) {
                ; 从其它显示器缓存中剔除本次在当前屏最小化的窗口，避免跨屏重复恢复
                for monKey, prevList in this.lastDesktopMinimized {
                    if (monKey == targetMonHandle)
                        continue
                    filtered := []
                    for h in prevList {
                        if !newlyMinSet.Has(h)
                            filtered.Push(h)
                    }
                    this.lastDesktopMinimized[monKey] := filtered
                }
                this.lastDesktopMinimized[targetMonHandle] := newlyMinimized
                SysUtils.ShowTip("🖥️ 已最小化当前屏幕的 " . minimizedCount . " 个窗口", 1500)
                return
            }
        }

        ; 分支 B：鼠标所在屏幕所有窗口均已最小化 -> 合并本屏缓存并按逆 Z 序全部恢复原状
        if (this.lastDesktopMinimized.Has(targetMonHandle)) {
            for cachedHwnd in this.lastDesktopMinimized[targetMonHandle] {
                if (seenMinMap.Has(cachedHwnd) || !WinExist("ahk_id " . cachedHwnd))
                    continue
                if !this.IsValidNormalWindow(cachedHwnd, myPID)
                    continue
                minMax := 0
                try minMax := WinGetMinMax("ahk_id " . cachedHwnd)
                if (minMax == -1) {
                    minimizedWins.Push(cachedHwnd)
                    seenMinMap[cachedHwnd] := true
                }
            }
        }

        if (minimizedWins.Length > 0) {
            restoredCount   := 0
            topRestoredHwnd := 0

            ; 逆序恢复 (从最底层到最顶层)，还原窗口原本的层叠先后顺序
            idx := minimizedWins.Length
            while (idx >= 1) {
                hwnd := minimizedWins[idx]
                idx--
                if !WinExist("ahk_id " . hwnd)
                    continue
                try {
                    WinRestore("ahk_id " . hwnd)
                    if (WinExist("ahk_id " . hwnd) && WinGetMinMax("ahk_id " . hwnd) == -1) {
                        DllCall("User32\ShowWindow", "Ptr", hwnd, "Int", 9) ; SW_RESTORE 兜底
                    }
                    if (WinExist("ahk_id " . hwnd) && WinGetMinMax("ahk_id " . hwnd) != -1) {
                        restoredCount++
                        topRestoredHwnd := hwnd
                    }
                }
            }

            if this.lastDesktopMinimized.Has(targetMonHandle) {
                this.lastDesktopMinimized.Delete(targetMonHandle)
            }

            if (topRestoredHwnd && WinExist("ahk_id " . topRestoredHwnd)) {
                SysUtils.BringToTop(topRestoredHwnd)
            }

            if (restoredCount > 0) {
                SysUtils.ShowTip("🔄 已恢复当前屏幕的 " . restoredCount . " 个窗口", 1500)
                return
            }
        }

        SysUtils.ShowTip("ℹ 当前屏幕没有可操作的窗口", 1200)
    }

    ; --- 唤醒并恢复所有最小化窗口 ---
    static RestoreAllMinimized() {
        restoredCount := 0
        for hwnd in WinGetList() {
            if (WinGetMinMax(hwnd) == -1) {
                title   := WinGetTitle(hwnd)
                class   := WinGetClass(hwnd)
                exStyle := WinGetExStyle(hwnd)
                
                if (title == "" || class == "Progman" || class == "WorkerW")
                    continue
                    
                if (exStyle & 0x00000080)
                    continue

                try {
                    WinRestore(hwnd)
                    restoredCount++
                }
            }
        }
        if (restoredCount > 0) {
            SysUtils.ShowTip("🔄 成功唤醒了 " restoredCount " 个最小化窗口")
        } else {
            SysUtils.ShowTip("ℹ 当前没有需要恢复的最小化窗口")
        }
    }

    ; --- 判断窗口是否为常规有窗口应用 (区别于无边框桌面栅栏/挂件/工具浮层/桌面附着层) ---
    static IsStandardAppWindow(hwnd) {
        if (!hwnd || !WinExist("ahk_id " . hwnd))
            return false

        title   := ""
        style   := 0
        exStyle := 0
        try {
            title   := Trim(WinGetTitle("ahk_id " . hwnd))
            style   := WinGetStyle("ahk_id " . hwnd)
            exStyle := WinGetExStyle("ahk_id " . hwnd)
        } catch {
            return false
        }

        ; 1. 无标题窗口视为无窗口组件或后台浮层
        if (title == "")
            return false

        ; 2. 子窗口 (WS_CHILD) 或无焦点浮层 (WS_EX_NOACTIVATE)
        if ((style & 0x40000000) || (exStyle & 0x08000000))
            return false

        hasAppWindow := (exStyle & 0x00040000) != 0  ; WS_EX_APPWINDOW
        isToolWindow := (exStyle & 0x00000080) != 0  ; WS_EX_TOOLWINDOW

        ; 3. 工具窗口且未声明为任务栏应用窗口 (常见于桌面栅栏/桌面插件/托盘挂件)
        if (isToolWindow && !hasAppWindow)
            return false

        ; 4. 检查父窗口/宿主窗口：附着于桌面 (Progman/WorkerW) 或隐藏宿主的非 APPWINDOW 浮窗
        parentHwnd := DllCall("User32\GetParent", "Ptr", hwnd, "Ptr")
        if (parentHwnd) {
            pCls := ""
            try pCls := WinGetClass("ahk_id " . parentHwnd)
            if (pCls == "Progman" || pCls == "WorkerW")
                return false
        }

        ownerHwnd := DllCall("User32\GetWindow", "Ptr", hwnd, "UInt", 4, "Ptr") ; GW_OWNER
        if (ownerHwnd && !hasAppWindow) {
            oCls := ""
            try oCls := WinGetClass("ahk_id " . ownerHwnd)
            if (oCls == "Progman" || oCls == "WorkerW" || !DllCall("User32\IsWindowVisible", "Ptr", ownerHwnd))
                return false
        }

        ; 5. 常规应用窗口判定：带标准标题栏与系统菜单，或显式声明为任务栏应用窗口且具备控制按钮
        hasCaption   := (style & 0x00C00000) == 0x00C00000  ; WS_CAPTION
        hasSysMenu   := (style & 0x00080000) != 0           ; WS_SYSMENU
        hasMinMaxBox := ((style & 0x00020000) != 0) || ((style & 0x00010000) != 0) ; WS_MINIMIZEBOX | WS_MAXIMIZEBOX

        if (hasCaption && hasSysMenu)
            return true
        if (hasAppWindow && (hasSysMenu || hasMinMaxBox))
            return true

        return false
    }

    ; --- 检查窗口是否命中快捷关闭黑名单 ---
    static IsWindowCloseBlacklisted(hwnd) {
        global CFG_CloseWindowBlacklist
        if (!hwnd || !WinExist("ahk_id " . hwnd))
            return false
        if (!IsSet(CFG_CloseWindowBlacklist) || !IsObject(CFG_CloseWindowBlacklist))
            return false

        procName := ""
        procPath := ""
        title    := ""
        cls      := ""
        try procName := WinGetProcessName("ahk_id " . hwnd)
        try procPath := WinGetProcessPath("ahk_id " . hwnd)
        try title    := Trim(WinGetTitle("ahk_id " . hwnd))
        try cls      := WinGetClass("ahk_id " . hwnd)

        for rule in CFG_CloseWindowBlacklist {
            if !IsObject(rule)
                continue

            matched := false
            if (rule.HasOwnProp("processPattern") && rule.processPattern != "") {
                if ((procName != "" && RegExMatch(procName, rule.processPattern))
                 || (procPath != "" && RegExMatch(procPath, rule.processPattern))) {
                    matched := true
                }
            }
            if (!matched && rule.HasOwnProp("classPattern") && rule.classPattern != "") {
                if (cls != "" && RegExMatch(cls, rule.classPattern))
                    matched := true
            }
            if (!matched)
                continue

            ; 命中规则后，先检查显式允许关闭的标题白名单 (例如 PecoFence Settings)
            if (rule.HasOwnProp("allowTitlePatterns") && IsObject(rule.allowTitlePatterns) && title != "") {
                for allowPat in rule.allowTitlePatterns {
                    if (allowPat != "" && RegExMatch(title, allowPat)) {
                        exStyle := 0
                        try exStyle := WinGetExStyle("ahk_id " . hwnd)
                        if !((exStyle & 0x00000080) && !(exStyle & 0x00040000))
                            return false
                    }
                }
            }

            mode := rule.HasOwnProp("mode") ? StrLower(String(rule.mode)) : "always"
            if (mode == "always") {
                return true
            } else if (mode == "windowless_only") {
                ; 仅拦截无标准窗口形态的组件，常规有窗口程序放行
                return !this.IsStandardAppWindow(hwnd)
            }
        }
        return false
    }

    ; --- 鼠标手势快捷关闭窗口 (支持 Menu+右键 / Win+右键 / Alt+右键 关闭固定悬浮面板) ---
    static CloseWindowUnderMouse(useBlacklist := true) {
        global CFG_CloseBlacklistShowTip
        MouseGetPos(,, &hoverWin)
        if !hoverWin
            return

        try {
            rootHwnd := DllCall("User32\GetAncestor", "Ptr", hoverWin, "UInt", 2, "Ptr")
            targetHwnd := (rootHwnd && WinExist("ahk_id " . rootHwnd)) ? rootHwnd : hoverWin

            ; 专属放行：固定悬浮图标面板 (RaymondPinnedCluster) 直接关闭取消固定
            tTitle := ""
            try tTitle := WinGetTitle("ahk_id " . targetHwnd)
            if (tTitle == "RaymondPinnedCluster") {
                WinClose("ahk_id " . targetHwnd)
                return
            }

            ; 避免误关脚本自身窗口
            if (WinGetPID("ahk_id " . targetHwnd) == ProcessExist())
                return

            ; 桌面与任务栏核心系统类保护 (同时校验原始句柄与顶层根句柄)
            for checkHwnd in (targetHwnd == hoverWin ? [targetHwnd] : [hoverWin, targetHwnd]) {
                cls := ""
                try cls := WinGetClass("ahk_id " . checkHwnd)
                if (cls == "Progman" || cls == "WorkerW" || cls == "Shell_TrayWnd"
                 || cls == "Shell_SecondaryTrayWnd" || cls == "Windows.UI.Core.CoreWindow"
                 || InStr(cls, "Tray") || cls == "XamlExplorerHostIslandWindow")
                    return
            }

            ; 黑名单拦截检查 (禁止关闭 PecoFence 无窗口桌面组件等，常规窗口如 PecoFence Settings 放行)
            if (useBlacklist && (this.IsWindowCloseBlacklisted(targetHwnd)
             || (hoverWin != targetHwnd && this.IsWindowCloseBlacklisted(hoverWin)))) {
                if (!IsSet(CFG_CloseBlacklistShowTip) || CFG_CloseBlacklistShowTip) {
                    SysUtils.ShowTip("🛡️ 已拦截关闭黑名单组件", 1000)
                }
                return
            }

            WinClose("ahk_id " . targetHwnd)
        } catch {
            SysUtils.ShowTip("❌ 关闭窗口失败")
        }
    }

    ; --- 鼠标手势 / 悬浮图标右键 (maximize.png) / 方向下键+左键：最小化鼠标所在的窗口 ---
    static MinimizeWindowUnderMouse(useFallbackActive := false) {
        global g_LastActiveTargetWin

        oldCoord := A_CoordModeMouse
        CoordMode("Mouse", "Screen")
        MouseGetPos(&mX, &mY, &rawHwnd)
        CoordMode("Mouse", oldCoord)

        targetHwnd := this.ResolveTargetWindowAtPoint(mX, mY, rawHwnd)

        if (!targetHwnd && useFallbackActive && IsSet(g_LastActiveTargetWin) && g_LastActiveTargetWin) {
            curMon := this.GetCurrentMouseMonitor()
            if (this.IsValidNormalWindow(g_LastActiveTargetWin)
             && WinGetMinMax("ahk_id " . g_LastActiveTargetWin) != -1
             && this.IsWindowOnMonitor(g_LastActiveTargetWin, curMon)) {
                targetHwnd := g_LastActiveTargetWin
            }
        }

        if (!targetHwnd || !WinExist("ahk_id " . targetHwnd)) {
            if (useFallbackActive)
                SysUtils.ShowTip("ℹ 当前鼠标位置无可用窗口", 1200)
            return
        }

        try {
            minMax := WinGetMinMax("ahk_id " . targetHwnd)
            if (minMax == -1) {
                if (useFallbackActive)
                    SysUtils.ShowTip("🔽 当前窗口已是最小化状态", 1200)
                return
            }

            WinMinimize("ahk_id " . targetHwnd)
            if (WinExist("ahk_id " . targetHwnd) && WinGetMinMax("ahk_id " . targetHwnd) != -1) {
                DllCall("User32\ShowWindow", "Ptr", targetHwnd, "Int", 6) ; SW_MINIMIZE 兜底
            }

            if (useFallbackActive)
                SysUtils.ShowTip("🔽 已最小化当前窗口", 1200)
        } catch {
            SysUtils.ShowTip("❌ 最小化窗口失败", 1200)
        }
    }

    ; --- 鼠标手势快捷最大化 / 还原窗口 (未激活后台窗口同步置顶激活) ---
    static ToggleMaximizeUnderMouse() {
        oldCoord := A_CoordModeMouse
        CoordMode("Mouse", "Screen")
        MouseGetPos(&mX, &mY, &rawHwnd)
        CoordMode("Mouse", oldCoord)

        targetHwnd := this.ResolveTargetWindowAtPoint(mX, mY, rawHwnd)
        if (!targetHwnd || !WinExist("ahk_id " . targetHwnd))
            return

        try {
            minMax := WinGetMinMax("ahk_id " . targetHwnd)
            if (minMax == -1) {
                WinRestore("ahk_id " . targetHwnd)
                minMax := 0
            }

            ; 先将后台未激活窗口前置并激活，防止仅在原 Z 序层级最大化导致仍被其他窗口遮挡
            SysUtils.BringToTop(targetHwnd)

            if (minMax == 1) {
                WinRestore("ahk_id " . targetHwnd)
                if (WinExist("ahk_id " . targetHwnd) && WinGetMinMax("ahk_id " . targetHwnd) == 1) {
                    DllCall("User32\ShowWindow", "Ptr", targetHwnd, "Int", 9) ; SW_RESTORE 兜底
                }
            } else {
                WinMaximize("ahk_id " . targetHwnd)
                if (WinExist("ahk_id " . targetHwnd) && WinGetMinMax("ahk_id " . targetHwnd) != 1) {
                    DllCall("User32\ShowWindow", "Ptr", targetHwnd, "Int", 3) ; SW_MAXIMIZE 兜底
                }
            }

            ; 再次确认窗口处于 Z 序最顶端与前台激活状态
            SysUtils.BringToTop(targetHwnd)
        } catch {
            SysUtils.ShowTip("❌ 窗口操作失败")
        }
    }
}

; ==============================================================================
;           【鼠标手势与窗口轮换原生热键映射】
; ==============================================================================

!RButton::
#RButton::WindowCycle.CloseWindowUnderMouse()

+RButton::WindowCycle.MinimizeWindowUnderMouse()

+LButton::WindowCycle.ToggleMaximizeUnderMouse()

#LButton::WindowCycle.Cycle()
#`::WindowCycle.Cycle()

#j::WindowCycle.RestoreAllMinimized()

; 全局别名与悬浮图标触发入口
CycleMonitorWindows(*) => WindowCycle.Cycle()
ResetCycleState()      => WindowCycle.ResetState()

TriggerMaximizeWindow(*) {
    RadialCluster.HideAll()
    Sleep(30)
    WindowCycle.MaximizeWindowUnderMouse(true)
}

TriggerMinimizeWindow(*) {
    RadialCluster.HideAll()
    Sleep(30)
    WindowCycle.MinimizeWindowUnderMouse(true)
}

TriggerMinimizeMonitorAll(*) {
    RadialCluster.HideAll()
    Sleep(25)
    WindowCycle.MinimizeAllOnMouseMonitor()
}
````

---

### 12. `Z-Modules\CalcPlot3DSearch.ahk`

* **文件名**：`CalcPlot3DSearch.ahk`
* **相对路径**：`Z-Modules\CalcPlot3DSearch.ahk`
* **绝对路径**：`C:\Users\raymond\Desktop\Hotkey-R\Z-Modules\CalcPlot3DSearch.ahk`
* **文件类型**：AutoHotkey 脚本 (`.ahk`)
* **代码行数**：263 行

````autohotkey
#Requires AutoHotkey v2.0
; ==============================================================================
; 文件: Z-Modules\CalcPlot3DSearch.ahk
; 说明: CalcPlot3D 3D 数学绘图独立普通窗口调度模块
;       始终新建独立普通 Chrome 窗口 -> 句柄差集锁定新窗口 -> gi 聚焦输入框 -> 全选 -> 粘贴 -> Enter 回车
; ==============================================================================

class CalcPlot3DSearch {
    static isBusy := false

    ; --- 提取剪贴板数学表达式文本 (兼容多行表达式收敛与图像拦截) ---
    static ExtractMathExpression(&isImageOnly := false) {
        global g_LastCopiedText
        isImageOnly := false

        rawClip := SysUtils.SafeGetClipboard()
        trimmed := Trim(rawClip, " `t`r`n")

        if (trimmed == "") {
            if (DllCall("IsClipboardFormatAvailable", "UInt", 2)
             || DllCall("IsClipboardFormatAvailable", "UInt", 8)
             || DllCall("IsClipboardFormatAvailable", "UInt", 17)) {
                isImageOnly := true
                return ""
            }
            trimmed := Trim(g_LastCopiedText, " `t`r`n")
        }

        if (trimmed == "")
            return ""

        ; 将多行表达式收敛为单行（CalcPlot3D 函数输入框为单行 <input>）
        expr := RegExReplace(trimmed, "[\r\n\t]+", " ")
        expr := RegExReplace(expr, "\s{2,}", " ")
        return Trim(expr, " ")
    }

    ; --- 解析 Chrome 可执行文件路径 ---
    static ResolveChromeExe() {
        global PATH_Chrome
        if (IsSet(PATH_Chrome) && PATH_Chrome != "" && FileExist(PATH_Chrome))
            return PATH_Chrome

        candidates := [
            EnvGet("LOCALAPPDATA") "\Google\Chrome\Application\chrome.exe",
            A_ProgramFiles "\Google\Chrome\Application\chrome.exe",
            EnvGet("ProgramFiles(x86)") "\Google\Chrome\Application\chrome.exe"
        ]
        for p in candidates {
            if (p != "" && FileExist(p))
                return p
        }
        return "chrome.exe"
    }

    ; --- 采集当前所有 Chrome 顶层窗口句柄集合 (用于启动后差集捕获新窗口) ---
    static GetAllChromeTopWindows() {
        winMap := Map()
        for hwnd in WinGetList("ahk_exe chrome.exe") {
            if !WinExist("ahk_id " . hwnd)
                continue
            cls := ""
            try cls := WinGetClass("ahk_id " . hwnd)
            if (cls == "Chrome_WidgetWin_1") {
                winMap[hwnd] := true
            }
        }
        return winMap
    }

    ; --- 校验是否为合法的新建独立普通浏览器窗口 (排除子弹窗/工具浮窗/已存在PWA) ---
    static IsValidNewBrowserWindow(hwnd) {
        if (!hwnd || !WinExist("ahk_id " . hwnd))
            return false

        proc := ""
        cls  := ""
        try {
            proc := StrLower(WinGetProcessName("ahk_id " . hwnd))
            cls  := WinGetClass("ahk_id " . hwnd)
        } catch {
            return false
        }

        if (proc != "chrome.exe" || cls != "Chrome_WidgetWin_1")
            return false

        if !DllCall("User32\IsWindowVisible", "Ptr", hwnd)
            return false

        ; 排除附属子弹窗/扩展浮窗
        owner := DllCall("User32\GetWindow", "Ptr", hwnd, "UInt", 4, "Ptr")
        if (owner != 0)
            return false

        exStyle := 0
        try exStyle := WinGetExStyle("ahk_id " . hwnd)
        if ((exStyle & 0x00000080) && !(exStyle & 0x00040000))
            return false

        ww := 0, wh := 0
        try WinGetPos(,, &ww, &wh, "ahk_id " . hwnd)
        if (ww < 200 || wh < 150)
            return false

        return true
    }

    ; --- 轮询等待并返回刚创建的全新 Chrome 窗口句柄 ---
    static WaitForNewChromeWindow(existingHwnds, timeoutMs := 8000) {
        startTick := A_TickCount
        while (A_TickCount - startTick < timeoutMs) {
            for hwnd in WinGetList("ahk_exe chrome.exe") {
                if existingHwnds.Has(hwnd)
                    continue
                if this.IsValidNewBrowserWindow(hwnd) {
                    return hwnd
                }
            }
            Sleep(50)
        }
        return 0
    }

    ; --- 等待新窗口完成目标网页导航与标题提交 ---
    static WaitForPageLoaded(hwnd, timeoutMs := 8000) {
        startTick := A_TickCount
        while (A_TickCount - startTick < timeoutMs) {
            if !WinExist("ahk_id " . hwnd)
                return false

            title := ""
            try title := Trim(WinGetTitle("ahk_id " . hwnd))

            ; 排除空白新标签页过渡状态，确认已开始/完成加载目标网页
            if (title != ""
             && !RegExMatch(title, "i)^(New Tab|新标签页|Untitled|无标题|about:blank)(\s*-\s*Google Chrome)?$")) {
                if (InStr(title, "CalcPlot3D") || InStr(title, "LibreTexts") || InStr(title, "c3d.libretexts.org")) {
                    return true
                }
                ; 若标题已更新为具体网页标题且已过 600ms，亦视为页面已提交
                if (A_TickCount - startTick >= 600) {
                    return true
                }
            }
            Sleep(80)
        }
        return WinExist("ahk_id " . hwnd) ? true : false
    }

    ; --- 在确认激活的目标新窗口中执行 gi -> Ctrl+A -> Ctrl+V -> Enter ---
    static FocusInputAndPaste(targetHwnd, exprText) {
        if (!targetHwnd || !WinExist("ahk_id " . targetHwnd))
            return

        SysUtils.BringToTop(targetHwnd)
        WinWaitActive("ahk_id " . targetHwnd, , 2.0)

        ; 严格门控：确保当前前台焦点窗口就是刚打开的新普通网页窗口，绝不误传给其它窗口
        if (WinActive("A") != targetHwnd) {
            SysUtils.ShowTip("⚠️ 未能聚焦到新建的 CalcPlot3D 窗口，已取消输入", 1800)
            return
        }

        rawClip := SysUtils.SafeGetClipboard()
        needRestoreClip := false
        oldClip := ""

        if (rawClip !== exprText) {
            oldClip := SysUtils.SafeGetClipboardAll()
            ClipboardWatcher.SuppressAutoImage(1500)
            if SysUtils.SafeSetClipboard(exprText) {
                needRestoreClip := true
            }
        }

        try {
            ; 1. 彻底释放粘滞修饰键，防止 g / i 变成组合快捷键
            SendEvent("{Blind}{Ctrl Up}{Shift Up}{Alt Up}{LWin Up}{RWin Up}")
            Sleep(35)

            ; 2. 触发 Vimium 快捷键 gi 聚焦页面首个输入框
            SendEvent("g")
            Sleep(65)
            SendEvent("i")
            Sleep(130)

            ; 3. 全选输入框已有内容 (Ctrl+A) -> 粘贴剪贴板文本 (Ctrl+V) -> 回车确认 ({Enter})
            SendEvent("^a")
            Sleep(50)
            SendEvent("^v")
            Sleep(70)
            SendEvent("{Enter}")
            Sleep(50)

            preview := (StrLen(exprText) > 28) ? (SubStr(exprText, 1, 28) . "…") : exprText
            SysUtils.ShowTip("📐 已填入并绘制：" . preview, 1500)
        } finally {
            if (needRestoreClip && IsObject(oldClip)) {
                ClipboardWatcher.SuppressAutoImage(1500)
                SysUtils.SafeSetClipboard(oldClip)
            }
        }
    }

    ; --- 主调度入口：始终使用新的独立普通网页窗口打开并自动填入剪贴板文本 ---
    static Execute(*) {
        global URL_CalcPlot3D
        RadialCluster.HideAll()

        if (this.isBusy)
            return

        isImageOnly := false
        exprText := this.ExtractMathExpression(&isImageOnly)
        if (exprText == "") {
            SysUtils.ShowTip(isImageOnly ? "⚠️ 当前剪贴板为图片，无可用数学表达式文本" : "⚠️ 剪贴板中无有效文本", 1500)
            return
        }

        this.isBusy := true
        try {
            targetUrl := (IsSet(URL_CalcPlot3D) && URL_CalcPlot3D != "")
                ? URL_CalcPlot3D
                : "https://c3d.libretexts.org/CalcPlot3D/index.html"

            chromeExe := this.ResolveChromeExe()

            ; 1. 启动前记录现有全部 Chrome 顶层句柄，杜绝与 Gemini PWA 等已有窗口混淆
            existingHwnds := this.GetAllChromeTopWindows()

            ; 2. 强制以新的独立普通浏览器窗口打开目标网址 (--new-window，不加 --app)
            try {
                Run('"' . chromeExe . '" --new-window "' . targetUrl . '"')
            } catch as err {
                SysUtils.ShowTip("❌ 启动 Chrome 打开 CalcPlot3D 失败：" . err.Message, 2200)
                return
            }

            ; 3. 捕获新增的独立普通浏览器窗口句柄
            newHwnd := this.WaitForNewChromeWindow(existingHwnds, 8000)
            if (!newHwnd) {
                SysUtils.ShowTip("⚠️ 等待新建 CalcPlot3D 窗口超时", 1800)
                return
            }

            ; 4. 等待网页加载提交并留出前端渲染与 Vimium 注入时间
            this.WaitForPageLoaded(newHwnd, 8000)
            Sleep(1200)

            ; 5. 聚焦新窗口并执行 gi + 全选 + 粘贴 + Enter
            this.FocusInputAndPaste(newHwnd, exprText)
        } finally {
            this.isBusy := false
        }
    }
}

; ==============================================================================
;           【全局悬浮图标回调入口】
; ==============================================================================
TriggerCalcPlot3DSearch(*)    => CalcPlot3DSearch.Execute()
TriggerCalcPlot3DNewWindow(*) => CalcPlot3DSearch.Execute()
````

---

### 13. `Z-Modules\ClipboardWatcher.ahk`

* **文件名**：`ClipboardWatcher.ahk`
* **相对路径**：`Z-Modules\ClipboardWatcher.ahk`
* **绝对路径**：`C:\Users\raymond\Desktop\Hotkey-R\Z-Modules\ClipboardWatcher.ahk`
* **文件类型**：AutoHotkey 脚本 (`.ahk`)
* **代码行数**：461 行

````autohotkey
﻿#Requires AutoHotkey v2.0
; ==============================================================================
; 文件: Z-Modules\ClipboardWatcher.ahk
; 说明: 剪贴板变化监听引擎与鼠标划词拖拽智能几何感知 (防重入互斥与侧键/方向键隔离版)
; ==============================================================================

class ClipboardWatcher {
    static suppressAutoImageUntil := 0
    static isCopying              := false
    static copyLockTick           := 0

    ; --- 剪贴板读写原子互斥锁（带 1000ms 自动超时自愈，防止中断重入清空剪贴板） ---
    static AcquireCopyLock() {
        if (this.isCopying && (A_TickCount - this.copyLockTick < 1000))
            return false
        this.isCopying    := true
        this.copyLockTick := A_TickCount
        return true
    }

    static ReleaseCopyLock() {
        this.isCopying    := false
        this.copyLockTick := 0
    }

    ; --- 判断当前是否处于侧键/方向键/修饰键组合状态（避免划词监听器抢占或注入 ^c） ---
    static IsComboModifierHeld() {
        return GetKeyState("AppsKey", "P")
            || GetKeyState("Home", "P")
            || GetKeyState("Left", "P")
            || GetKeyState("Right", "P")
            || GetKeyState("Up", "P")
            || GetKeyState("Down", "P")
            || GetKeyState("Shift", "P")
            || GetKeyState("Ctrl", "P")
            || GetKeyState("Alt", "P")
            || GetKeyState("LWin", "P")
            || GetKeyState("RWin", "P")
            || GetKeyState("F2", "P")
            || GetKeyState("``", "P")
    }

    ; --- 抑制被动剪贴板图片嗅探（防止主动操作或回写旧剪贴板时误触局部模式） ---
    static SuppressAutoImage(durationMs := 1000) {
        global g_IsManualShowing
        g_IsManualShowing := true
        targetTick := A_TickCount + durationMs
        if (targetTick > this.suppressAutoImageUntil) {
            this.suppressAutoImageUntil := targetTick
        }
        SetTimer(() => ClipboardWatcher.CheckClearManualShowing(), -durationMs)
    }

    static CheckClearManualShowing() {
        global g_IsManualShowing
        if (A_TickCount >= this.suppressAutoImageUntil) {
            g_IsManualShowing := false
        }
    }

    static IsAutoImageSuppressed() {
        global g_IsManualShowing
        return g_IsManualShowing || (A_TickCount < this.suppressAutoImageUntil)
    }

    ; --- 检测剪贴板中是否包含图片或本地文件 (CF_BITMAP/CF_DIB/CF_DIBV5 或 CF_HDROP) ---
    static DetectClipboardMedia(&isPureFile := false) {
        isPureFile := false

        ; 1. 检测位图图像格式 (CF_BITMAP: 2, CF_DIB: 8, CF_DIBV5: 17)
        if (DllCall("IsClipboardFormatAvailable", "UInt", 2) 
         || DllCall("IsClipboardFormatAvailable", "UInt", 8) 
         || DllCall("IsClipboardFormatAvailable", "UInt", 17)) {
            return true
        }

        ; 2. 检测本地复制的文件列表 (CF_HDROP: 15)
        if (DllCall("IsClipboardFormatAvailable", "UInt", 15)) {
            clipPaths := SysUtils.SafeGetClipboard()
            if (clipPaths != "") {
                hasValidFile := false
                hasImageExt  := false
                Loop Parse, clipPaths, "`n", "`r" {
                    cleanPath := Trim(A_LoopField, ' "`t')
                    if (cleanPath != "" && FileExist(cleanPath)) {
                        hasValidFile := true
                        if RegExMatch(cleanPath, "i)\.(png|jpg|jpeg|webp|bmp|gif|jfif|ico|svg)$") {
                            hasImageExt := true
                        }
                    }
                }
                if (hasValidFile) {
                    isPureFile := !hasImageExt
                    return true
                }
            }
        }

        return false
    }

    ; --- 剪贴板格式变动总入口（仅被动变动才会触发局部图片模式） ---
    static OnClipboardChanged(DataType) {
        global g_ClipLastChangeTime, g_IsScriptPaused
        if (this.IsAutoImageSuppressed() || g_IsScriptPaused || A_IsSuspended || A_IsPaused)
            return

        g_ClipLastChangeTime := A_TickCount
        if (DataType != 0) {
            SetTimer(() => ClipboardWatcher.CheckClipboardForImage(), -150)
        }
    }

    ; --- 剪贴板被动嗅探：区分新图片/本地文件与纯文本 ---
    static CheckClipboardForImage() {
        global g_LastImageCopyTime, g_SavedImageClip, g_LastCopiedText
        global g_IsImageReady, g_IsTextReady, g_IsScriptPaused

        if (this.IsAutoImageSuppressed() || g_IsScriptPaused || A_IsSuspended || A_IsPaused)
            return
        
        isPureFile := false
        if (this.DetectClipboardMedia(&isPureFile)) {
            g_LastImageCopyTime := A_TickCount
            g_SavedImageClip    := SysUtils.SafeGetClipboardAll()
            g_LastCopiedText    := isPureFile ? Trim(SysUtils.SafeGetClipboard(), " `t`r`n") : ""
            g_IsImageReady      := true
            g_IsTextReady       := (g_LastCopiedText != "")
            
            ; 仅在剪贴板被动出现新图片/本地文件时唤醒局部模式 (读取 CFG_RadialBriefDisplayMs)
            briefDur := RadialCluster.GetBriefDisplayDuration()
            RadialCluster.ShowImageMode(briefDur, briefDur, briefDur, isPureFile, false)
        } else if (Trim(SysUtils.SafeGetClipboard(), " `t`r`n") != "") {
            g_IsImageReady      := false
            g_LastImageCopyTime := 0
            g_IsTextReady       := true
        } else if (SysUtils.SafeGetClipboard() == "") {
            g_IsImageReady      := false
            g_IsTextReady       := false
            g_LastImageCopyTime := 0
            RadialCluster.HideAll()
        }
    }

    ; --- 托盘左键点击专用：同步剪贴板媒体/文本状态并始终展示完整面板 ---
    static ShowFromTray() {
        global g_LastCopiedText, g_IsTextReady, g_IsImageReady, g_SavedImageClip, g_LastImageCopyTime
        global g_PriorClipboardAll, g_PriorClipboardText, g_LastActiveTargetWin

        this.SuppressAutoImage(1000)

        g_LastActiveTargetWin := WinExist("A")
        g_PriorClipboardText  := SysUtils.SafeGetClipboard()
        g_PriorClipboardAll   := SysUtils.SafeGetClipboardAll()

        ; 1. 同步剪贴板中的图片或本地文件状态（供完整面板中的 Gemini/Lens/贴图直接使用）
        isPureFile := false
        if (this.DetectClipboardMedia(&isPureFile)) {
            g_LastImageCopyTime := A_TickCount
            g_SavedImageClip    := SysUtils.SafeGetClipboardAll()
            g_LastCopiedText    := isPureFile ? Trim(SysUtils.SafeGetClipboard(), " `t`r`n") : ""
            g_IsImageReady      := true
            g_IsTextReady       := (g_LastCopiedText != "")
        } else {
            ; 2. 同步文本格式状态
            clipContent := SysUtils.SafeGetClipboard()
            trimmedText := Trim(clipContent, " `t`r`n")
            if (trimmedText != "") {
                g_LastCopiedText := trimmedText
                g_IsTextReady    := true
                g_IsImageReady   := false
            } else {
                g_LastCopiedText := ""
                g_IsTextReady    := false
                g_IsImageReady   := false
            }
        }

        ; 3. 主动呼出一律展示全部图标 (读取 Settings.ahk 中的 CFG_RadialFullDisplayMs)
        RadialCluster.ShowAll()
    }

    ; --- 还原旧剪贴板并同步状态标记（抑制被动局部弹窗） ---
    static RestorePriorClipboard(oldClip) {
        global g_IsImageReady, g_IsTextReady, g_SavedImageClip, g_LastImageCopyTime, g_LastCopiedText
        this.SuppressAutoImage(1000)
        if !IsObject(oldClip)
            return
        SysUtils.SafeSetClipboard(oldClip)
        isPureFile := false
        if (this.DetectClipboardMedia(&isPureFile)) {
            g_IsImageReady      := true
            g_IsTextReady       := isPureFile
            g_SavedImageClip    := SysUtils.SafeGetClipboardAll()
            g_LastImageCopyTime := A_TickCount
            g_LastCopiedText    := isPureFile ? Trim(SysUtils.SafeGetClipboard(), " `t`r`n") : ""
        } else {
            restoredTrimmed := Trim(SysUtils.SafeGetClipboard(), " `t`r`n")
            if (restoredTrimmed != "") {
                g_LastCopiedText := restoredTrimmed
                g_IsTextReady    := true
                g_IsImageReady   := false
            }
        }
    }

    ; --- 手动强制复制并呼出完整环形浮窗 (极速非阻塞：80ms 快速超时 + 空行防覆盖保护) ---
    static ManualCopyAndShow(keysToSend) {
        global g_LastCopiedText, g_IsTextReady, g_IsImageReady, g_SavedImageClip, g_LastImageCopyTime
        global g_PriorClipboardAll, g_PriorClipboardText, g_LastActiveTargetWin
        
        if !this.AcquireCopyLock() {
            RadialCluster.ShowAll()
            return
        }

        try {
            this.SuppressAutoImage(1000)

            g_LastActiveTargetWin := WinExist("A")
            g_PriorClipboardText  := SysUtils.SafeGetClipboard()
            g_PriorClipboardAll   := SysUtils.SafeGetClipboardAll()
            oldClip := g_PriorClipboardAll
            SysUtils.SafeSetClipboard("")
            
            SendEvent("{Blind}{LAlt up}{RAlt up}{Alt up}")
            Sleep(15)
            SendEvent(keysToSend)
            Sleep(15)
            SendEvent("{Blind}{LAlt up}{RAlt up}{Alt up}")
            
            ; 极速阈值：有选中词时 15~25ms 立即放行；未选词时最多等待 80ms 绝不盲等 300ms
            if ClipWait(0.08, 1) {
                if (DllCall("IsClipboardFormatAvailable", "UInt", 2) 
                 || DllCall("IsClipboardFormatAvailable", "UInt", 8) 
                 || DllCall("IsClipboardFormatAvailable", "UInt", 17)) {
                    g_LastImageCopyTime := A_TickCount
                    g_SavedImageClip    := SysUtils.SafeGetClipboardAll()
                    g_LastCopiedText    := ""
                    g_IsImageReady      := true
                    g_IsTextReady       := false
                } else if (DllCall("IsClipboardFormatAvailable", "UInt", 15)) {
                    trimmedFiles := Trim(SysUtils.SafeGetClipboard(), " `t`r`n")
                    if (trimmedFiles != "") {
                        g_LastImageCopyTime := A_TickCount
                        g_SavedImageClip    := SysUtils.SafeGetClipboardAll()
                        g_LastCopiedText    := trimmedFiles
                        g_IsTextReady       := true
                        g_IsImageReady      := true
                    } else {
                        this.RestorePriorClipboard(oldClip)
                    }
                } else {
                    trimmedText := Trim(SysUtils.SafeGetClipboard(), " `t`r`n")
                    if (trimmedText != "") {
                        g_LastCopiedText := trimmedText
                        g_IsTextReady    := true
                        g_IsImageReady   := false
                    } else {
                        ; VS Code 等编辑器无选区时按 ^c 会写入纯换行(\r\n)，立即还原原剪贴板
                        this.RestorePriorClipboard(oldClip)
                    }
                }
            } else {
                this.RestorePriorClipboard(oldClip)
            }
            
            ; 主动呼出始终展示完整面板
            RadialCluster.ShowAll()
            SendEvent("{Blind}{LAlt up}{RAlt up}{Alt up}")
        } finally {
            this.ReleaseCopyLock()
        }
    }
}

; ==============================================================================
;           【鼠标划选拖拽几何感知全局监听】
; ==============================================================================

~LButton:: {
    global g_DragStartX, g_DragStartY, g_DragStartTime, g_DragStartWin
    global g_IsPromptGuiVisible, g_PromptShowX, g_PromptShowY
    global g_IsScriptPaused

    if (g_IsScriptPaused || A_IsSuspended || A_IsPaused || RadialCluster.isDragging) {
        g_DragStartTime := 0
        return
    }

    ; 侧键 / 方向键 / 修饰键组合期间不记录普通划词起点，避免污染状态或误判
    if ClipboardWatcher.IsComboModifierHeld() {
        g_DragStartX := 0, g_DragStartY := 0, g_DragStartTime := 0, g_DragStartWin := 0
        return
    }
    
    oldCoord := A_CoordModeMouse
    CoordMode("Mouse", "Screen")
    MouseGetPos(&g_DragStartX, &g_DragStartY, &g_DragStartWin)
    CoordMode("Mouse", oldCoord)
    
    g_DragStartTime := A_TickCount
    
    if (g_IsPromptGuiVisible && Sqrt((g_DragStartX - g_PromptShowX)**2 + (g_DragStartY - g_PromptShowY)**2) > 500) {
        RadialCluster.HideItem("prompt")
    }
}

~LButton Up:: {
    global g_DragStartX, g_DragStartY, g_DragStartTime, g_DragStartWin
    global g_LastCopiedText, g_ClipLastChangeTime, g_IsTextReady
    global g_PriorClipboardAll, g_PriorClipboardText, g_LastActiveTargetWin
    global g_LastLButtonUpTime, g_LastLButtonHoldDuration
    global g_IsScriptPaused
    releaseTime := A_TickCount

    ; 立即消费并清零起点快照，防止任何早退路径残留旧坐标污染后续单击
    startX   := g_DragStartX
    startY   := g_DragStartY
    startT   := g_DragStartTime
    startWin := g_DragStartWin
    g_DragStartX := 0, g_DragStartY := 0, g_DragStartTime := 0, g_DragStartWin := 0

    ; 实时记录左键松开时间与长按时长
    g_LastLButtonUpTime       := releaseTime
    g_LastLButtonHoldDuration := (startT > 0) ? (releaseTime - startT) : 0

    if (startT == 0 || g_IsScriptPaused || A_IsSuspended || A_IsPaused || RadialCluster.isDragging)
        return

    if WinActive("ahk_class Windows.UI.Core.CoreWindow") 
    || WinActive("ahk_exe SnippingTool.exe") || WinActive("ahk_exe SnippingToolApp.exe")
    || WinActive("ahk_exe Snipaste.exe") || WinActive("ahk_exe PixPin.exe") {
        return
    }

    if (A_Cursor = "Cross") || ClipboardWatcher.IsComboModifierHeld() {
        return
    }

    curDpi := SysUtils.GetMonitorDpi(startX, startY)
    DPIScale := curDpi / 96.0 

    oldCoord := A_CoordModeMouse
    CoordMode("Mouse", "Screen")
    MouseGetPos(&endX, &endY, &endWin)
    CoordMode("Mouse", oldCoord)

    if (!startWin || startWin != endWin)
        return

    try {
        if (WinGetTitle("ahk_id " . endWin) == "RaymondPinnedCluster")
            return
    }

    dragTime := releaseTime - startT
    if (dragTime < MIN_DRAG_TIME_MS || dragTime > MAX_DRAG_TIME_MS)
        return

    isTerminal := WinActive("ahk_exe powershell.exe") 
               || WinActive("ahk_exe pwsh.exe") 
               || WinActive("ahk_exe WindowsTerminal.exe") 
               || WinActive("ahk_exe wt.exe") 
               || WinActive("ahk_class ConsoleWindowClass") 
               || WinActive("ahk_class CASCADIA_HOSTING_WINDOW_CLASS")

    if (isTerminal && A_Cursor != "IBeam")
        return

    try {
        WinGetPos(&winX, &winY,,, endWin)
        relStartX := startX - winX
        relStartY := startY - winY
    } catch {
        relStartX := startX
        relStartY := startY
    }

    if (WinActive("ahk_exe chrome.exe") || WinActive("ahk_exe msedge.exe")) { 
        if (relStartY < 120 * DPIScale)
            return
    }
    if (WinActive("ahk_exe Code.exe") && (relStartX < 80 * DPIScale || relStartY < 70 * DPIScale)) {
        return
    }

    deltaX := Abs(endX - startX)
    deltaY := Abs(endY - startY)

    if (deltaX > MIN_DRAG_X || deltaY > MIN_DRAG_Y) {
        isBusy := false
        Loop 2 {
            Sleep(40)
            if (g_ClipLastChangeTime > releaseTime) {
                isBusy := true
                break
            }
        }
        if (isBusy || ClipboardWatcher.IsComboModifierHeld() || GetKeyState("Backspace", "P") || GetKeyState("Delete", "P") || GetKeyState("v", "P"))
            return

        if !ClipboardWatcher.AcquireCopyLock()
            return

        try {
            priorText := SysUtils.SafeGetClipboard()
            
            g_LastActiveTargetWin := endWin
            g_PriorClipboardText  := priorText
            g_PriorClipboardAll   := SysUtils.SafeGetClipboardAll()
            oldClip := g_PriorClipboardAll
            ClipboardWatcher.SuppressAutoImage(1000)
            SysUtils.SafeSetClipboard("")

            if (isTerminal && (WinActive("ahk_exe WindowsTerminal.exe") || WinActive("ahk_exe wt.exe") || WinActive("ahk_class CASCADIA_HOSTING_WINDOW_CLASS"))) {
                Send("^+c")
            } else {
                Send("^c")
            }

            if ClipWait(0.12, 1) {
                if DllCall("IsClipboardFormatAvailable", "UInt", 15)
                || DllCall("IsClipboardFormatAvailable", "UInt", 2) 
                || DllCall("IsClipboardFormatAvailable", "UInt", 8) 
                || DllCall("IsClipboardFormatAvailable", "UInt", 17) {
                    ClipboardWatcher.RestorePriorClipboard(oldClip)
                    return
                }

                clipContent := SysUtils.SafeGetClipboard()
                trimmedText := Trim(clipContent, " `t`r`n")
                if (trimmedText == "") {
                    ClipboardWatcher.RestorePriorClipboard(oldClip)
                    return
                }

                if (deltaY < 25 && (InStr(clipContent, "`n") || InStr(clipContent, "`r"))) {
                    ClipboardWatcher.RestorePriorClipboard(oldClip)
                    return
                }

                if (trimmedText != priorText) {
                    g_LastCopiedText := trimmedText
                    g_IsTextReady    := true
                    ; 固定状态下划词复制仅更新剪贴板文本，不移动固定面板位置 (读取 CFG_RadialBriefDisplayMs)
                    RadialCluster.ShowAll(RadialCluster.GetBriefDisplayDuration(), false)
                } else {
                    ClipboardWatcher.RestorePriorClipboard(oldClip)
                }
            } else {
                ClipboardWatcher.RestorePriorClipboard(oldClip)
            }
        } finally {
            ClipboardWatcher.ReleaseCopyLock()
        }
    }
}

ManualCopyAndShowIcons(keysToSend) => ClipboardWatcher.ManualCopyAndShow(keysToSend)
ShowTrayRadialCluster()            => ClipboardWatcher.ShowFromTray()
````

---

### 14. `Z-Modules\ExternalTools.ahk`

* **文件名**：`ExternalTools.ahk`
* **相对路径**：`Z-Modules\ExternalTools.ahk`
* **绝对路径**：`C:\Users\raymond\Desktop\Hotkey-R\Z-Modules\ExternalTools.ahk`
* **文件类型**：AutoHotkey 脚本 (`.ahk`)
* **代码行数**：1206 行

````autohotkey
#Requires AutoHotkey v2.0
; ==============================================================================
; 文件: Z-Modules\ExternalTools.ahk
; 说明: 开发者专属辅助工具 (MarkText 划词穿透存入、独立新窗口唤起、工程文件工具、PWA强开调度)
; ==============================================================================

; --- 内部辅助：统一探测可用的 python.exe (优先虚拟环境 -> 用户安装目录 -> 全局 PATH) ---
ResolvePythonExe(workDir) {
    candidates := [
        workDir "\venv\Scripts\python.exe",
        A_ScriptDir "\venv\Scripts\python.exe",
        A_ScriptDir "\.venv\Scripts\python.exe"
    ]
    for p in candidates {
        if FileExist(p)
            return p
    }

    Loop Files, EnvGet("LOCALAPPDATA") "\Programs\Python\Python*\python.exe", "D" {
        if FileExist(A_LoopFileFullPath)
            return A_LoopFileFullPath
    }
    Loop Files, A_ProgramFiles "\Python*\python.exe", "D" {
        if FileExist(A_LoopFileFullPath)
            return A_LoopFileFullPath
    }
    return "python.exe"
}

; --- 定时记录 MarkText 最近活动窗口 ---
TrackActiveMarkText() {
    global g_LastMarkTextHwnd
    if actHwnd := WinActive("ahk_exe marktext.exe") {
        if IsValidMarkTextWindow(actHwnd)
            g_LastMarkTextHwnd := actHwnd
    }
}

; --- MarkText 划词摘抄左键入口 (有窗口则追加，无窗口则新建) ---
TriggerExcerptSave(*) {
    global g_LastCopiedText, g_LastActiveTargetWin
    RadialCluster.HideAll()

    rawText := Trim(g_LastCopiedText != "" ? g_LastCopiedText : SysUtils.SafeGetClipboard(), " `t`r`n")
    if (rawText == "") {
        SysUtils.ShowTip("⚠️ 未检测到有效摘抄文本", -1500)
        return
    }

    ; 1. 记录触发摘抄的源窗口 (如 Chrome 浏览器)
    sourceHwnd := (g_LastActiveTargetWin && WinExist("ahk_id " . g_LastActiveTargetWin)) ? g_LastActiveTargetWin : WinActive("A")
    if (sourceHwnd && WinGetProcessName("ahk_id " . sourceHwnd) = "marktext.exe") {
        sourceHwnd := 0
    }

    ; 2. 探测 MarkText 顶层真身窗口 (MRU 优先)
    mruHwnd := GetMruMarkTextHwnd()

    if (!mruHwnd) {
        CreateAndOpenNewExcerptFile(rawText)
        return
    }

    ; 强行穿透前台锁，唤醒目标 MarkText 并追加文本
    if !ActivateAndFocusMarkText(mruHwnd) {
        SysUtils.ShowTip("❌ 唤醒并聚焦 MarkText 失败", -1500)
        return
    }

    oldClip := SysUtils.SafeGetClipboardAll()
    SysUtils.SafeSetClipboard(rawText)
    if !ClipWait(0.5, 1) {
        SysUtils.SafeSetClipboard(oldClip)
        SysUtils.ShowTip("❌ 剪贴板设置失败", -1500)
        return
    }

    SendEvent("{Blind}{Ctrl Up}{Shift Up}{Alt Up}{LWin Up}{RWin Up}")
    Sleep(40)

    ; 3. 移动到文末 -> 单次 Shift+Enter 软换行 (仅加入一个换行符，避免段落空行) -> 粘贴文本
    SetKeyDelay(20, 20)
    SendEvent("^{End}")
    Sleep(50)
    SendEvent("+{Enter}")
    Sleep(50)
    SendEvent("^v")
    Sleep(250)
    SetKeyDelay(10, -1)

    SendEvent("{Blind}{Ctrl Up}{Shift Up}{Alt Up}{LWin Up}{RWin Up}")

    SysUtils.SafeSetClipboard(oldClip)
    SysUtils.ShowTip("📋 已追加摘抄至 MarkText", -2000)

    ; 4. 平滑恢复到原本的源窗口
    if (sourceHwnd && WinExist("ahk_id " . sourceHwnd)) {
        Sleep(60)
        SysUtils.BringToTop(sourceHwnd)
    }
}

; --- MarkText 划词摘抄右键入口 (强制新建独立文件，无视是否已开窗口) ---
TriggerExcerptSaveNew(*) {
    global g_LastCopiedText
    RadialCluster.HideAll()

    rawText := Trim(g_LastCopiedText != "" ? g_LastCopiedText : SysUtils.SafeGetClipboard(), " `t`r`n")
    if (rawText == "") {
        SysUtils.ShowTip("⚠️ 未检测到有效摘抄文本", -1500)
        return
    }

    SendEvent("{Blind}{Ctrl Up}{Shift Up}{Alt Up}{LWin Up}{RWin Up}")
    CreateAndOpenNewExcerptFile(rawText)
}

; --- 通用：在桌面创建独立 Markdown 文件并使用 MarkText 打开 ---
CreateAndOpenNewExcerptFile(rawText) {
    cleanTitle := SubStr(rawText, 1, 20)
    cleanTitle := RegExReplace(cleanTitle, '[\\/:*?"<>|\r\n\t]+', "_")
    cleanTitle := Trim(cleanTitle, " _`t`r`n")
    if (cleanTitle == "") {
        cleanTitle := "摘抄_" . FormatTime(A_Now, "yyyyMMdd_HHmm")
    }

    basePath := A_Desktop "\" cleanTitle
    targetFile := basePath . ".md"
    if FileExist(targetFile) {
        idx := 1
        while FileExist(basePath . "_" . idx . ".md") {
            idx++
        }
        targetFile := basePath . "_" . idx . ".md"
    }

    try {
        FileAppend(rawText . "`n", targetFile, "UTF-8")
    } catch as err {
        SysUtils.ShowTip("❌ 创建摘抄文件失败: " . err.Message, -2500)
        return
    }

    realExe := GetMarkTextExePath()
    try {
        Run('"' realExe '" "' targetFile '"')
        SysUtils.ShowTip("📝 已新建独立摘抄文件：`n" . cleanTitle . ".md", -2000)
    } catch as err {
        SysUtils.ShowTip("❌ 启动 MarkText 失败: " . err.Message, -2500)
    }
}

; --- 突破 Windows 前台锁与最小化状态，强行激活并物理聚焦 MarkText 编辑区 ---
ActivateAndFocusMarkText(hwnd) {
    if !hwnd || !WinExist("ahk_id " . hwnd)
        return false

    if (WinGetMinMax("ahk_id " . hwnd) == -1) {
        DllCall("User32\ShowWindow", "Ptr", hwnd, "Int", 9)
        Sleep(100)
    }

    hCurWnd := DllCall("User32\GetForegroundWindow", "Ptr")
    curThread := DllCall("Kernel32\GetCurrentThreadId", "UInt")
    fgThread := DllCall("User32\GetWindowThreadProcessId", "Ptr", hCurWnd, "Ptr", 0, "UInt")
    appThread := DllCall("User32\GetWindowThreadProcessId", "Ptr", hwnd, "Ptr", 0, "UInt")

    if (fgThread != 0 && fgThread != curThread)
        DllCall("User32\AttachThreadInput", "UInt", curThread, "UInt", fgThread, "Int", 1)
    if (appThread != 0 && appThread != curThread)
        DllCall("User32\AttachThreadInput", "UInt", curThread, "UInt", appThread, "Int", 1)

    DllCall("User32\keybd_event", "UChar", 0x12, "UChar", 0, "UInt", 0, "UPtr", 0)
    DllCall("User32\keybd_event", "UChar", 0x12, "UChar", 0, "UInt", 2, "UPtr", 0)

    DllCall("User32\BringWindowToTop", "Ptr", hwnd)
    DllCall("User32\SetForegroundWindow", "Ptr", hwnd)
    WinActivate("ahk_id " . hwnd)

    if (fgThread != 0 && fgThread != curThread)
        DllCall("User32\AttachThreadInput", "UInt", curThread, "UInt", fgThread, "Int", 0)
    if (appThread != 0 && appThread != curThread)
        DllCall("User32\AttachThreadInput", "UInt", curThread, "UInt", appThread, "Int", 0)

    if !WinWaitActive("ahk_id " . hwnd, , 2) {
        WinActivate("ahk_id " . hwnd)
        Sleep(100)
    }

    CoordMode("Mouse", "Screen")
    MouseGetPos(&oldX, &oldY)
    WinGetPos(&wx, &wy, &ww, &wh, "ahk_id " . hwnd)

    clickX := wx + Round(ww * 0.5)
    clickY := wy + Round(wh * 0.4)

    DllCall("User32\SetCursorPos", "Int", clickX, "Int", clickY)
    DllCall("User32\mouse_event", "UInt", 0x0002, "UInt", 0, "UInt", 0, "UInt", 0, "UPtr", 0)
    DllCall("User32\mouse_event", "UInt", 0x0004, "UInt", 0, "UInt", 0, "UInt", 0, "UPtr", 0)
    DllCall("User32\SetCursorPos", "Int", oldX, "Int", oldY)

    Sleep(120)
    return true
}

GetMruMarkTextHwnd() {
    global g_LastMarkTextHwnd

    if (g_LastMarkTextHwnd && WinExist("ahk_id " . g_LastMarkTextHwnd)) {
        if IsValidMarkTextWindow(g_LastMarkTextHwnd)
            return g_LastMarkTextHwnd
    }

    for hwnd in WinGetList("ahk_exe marktext.exe") {
        if IsValidMarkTextWindow(hwnd) {
            g_LastMarkTextHwnd := hwnd
            return hwnd
        }
    }
    return 0
}

IsValidMarkTextWindow(hwnd) {
    if !WinExist("ahk_id " . hwnd)
        return false

    title := WinGetTitle("ahk_id " . hwnd)
    if (title == "")
        return false

    exStyle := WinGetExStyle("ahk_id " . hwnd)
    if ((exStyle & 0x00000080) && !(exStyle & 0x00040000))
        return false

    class := WinGetClass("ahk_id " . hwnd)
    if (class != "Chrome_WidgetWin_1" && !InStr(class, "Widget"))
        return false

    owner := DllCall("User32\GetWindow", "Ptr", hwnd, "UInt", 4, "Ptr")
    if (owner != 0 && DllCall("User32\IsWindowVisible", "Ptr", owner))
        return false

    if (WinGetMinMax("ahk_id " . hwnd) != -1) {
        WinGetPos(,, &w, &h, "ahk_id " . hwnd)
        if (w < 200 || h < 200)
            return false
    }

    return true
}

OpenNewMarkTextWindow() {
    mruHwnd := GetMruMarkTextHwnd()

    if (mruHwnd) {
        if ActivateAndFocusMarkText(mruHwnd) {
            SendEvent("{Ctrl Up}{Shift Up}{Alt Up}{LWin Up}{RWin Up}")
            Sleep(60)
            SetKeyDelay(35, 35)
            SendEvent("{Ctrl Down}{Shift Down}n{Shift Up}{Ctrl Up}")
            SetKeyDelay(10, -1)
            SysUtils.ShowTip("🪟 已打开 MarkText 新窗口", -1500)
            return
        }
    }

    realExe := GetMarkTextExePath()
    try {
        Run('"' realExe '"')
        SysUtils.ShowTip("🚀 正在启动 MarkText 新窗口...", -1500)
    } catch as err {
        SysUtils.ShowTip("❌ 启动 MarkText 失败: " . err.Message, -2500)
    }
}

GetMarkTextExePath() {
    global APP_MarkText
    if hwnd := WinExist("ahk_exe marktext.exe") {
        try {
            procPath := WinGetProcessPath("ahk_id " . hwnd)
            if FileExist(procPath)
                return procPath
        }
    }
    if FileExist(APP_MarkText)
        return APP_MarkText

    candidates := [
        EnvGet("LOCALAPPDATA") "\Programs\marktext\MarkText.exe",
        EnvGet("LOCALAPPDATA") "\Programs\MarkText\MarkText.exe",
        EnvGet("ProgramFiles") "\MarkText\MarkText.exe",
        EnvGet("ProgramFiles") "\marktext\marktext.exe",
        EnvGet("ProgramFiles(x86)") "\MarkText\MarkText.exe"
    ]
    for p in candidates {
        if (p != "" && FileExist(p))
            return p
    }
    return "marktext.exe"
}

QuickCopyLastTemplate() {
    global APP_CopyTemplate
    if !FileExist(APP_CopyTemplate) {
        SysUtils.ShowTip("❌ 未找到模板选择器脚本：`n" . APP_CopyTemplate, -2500)
        return
    }

    SplitPath(APP_CopyTemplate,, &workDir)
    pywExe := SysUtils.ResolveValidPythonw(workDir)

    try {
        Run('"' pywExe '" "' APP_CopyTemplate '" --last', workDir, "Hide")
    } catch as err {
        SysUtils.ShowTip("❌ 快速复制启动失败：" . err.Message, -2500)
    }
}

LaunchDeveloperTemplateSelector() {
    global APP_CopyTemplate
    if !FileExist(APP_CopyTemplate) {
        SysUtils.ShowTip("❌ 未找到模板选择器脚本：`n" . APP_CopyTemplate, -2500)
        return
    }

    SplitPath(APP_CopyTemplate,, &workDir)
    pyExe := ResolvePythonExe(workDir)

    try {
        Run('cmd.exe /c start "Developer Template Selector" "' pyExe '" "' APP_CopyTemplate '"', workDir)
    } catch as err {
        SysUtils.ShowTip("❌ 启动失败：" . err.Message, -2500)
    }
}

LaunchCodePacker() {
    global APP_CodePacker
    if !FileExist(APP_CodePacker) {
        SysUtils.ShowTip("❌ 未找到代码打包脚本：`n" . APP_CodePacker, -2500)
        return
    }

    SplitPath(APP_CodePacker,, &workDir)
    pyExe := SysUtils.ResolveValidPythonw(workDir)
    if (pyExe = "pythonw.exe")
        pyExe := ResolvePythonExe(workDir)

    targetDir := GetBestExplorerPath()

    try {
        Run('"' pyExe '" "' APP_CodePacker '" "' targetDir '"', workDir)
        isDesktop := (targetDir == A_Desktop)
        tipMsg := isDesktop ? "🚀 代码打包工作台已启动 (默认桌面)" : ("📁 已锁定目录：`n" . targetDir)
        SysUtils.ShowTip(tipMsg, -2000)
    } catch as err {
        SysUtils.ShowTip("❌ 启动失败：" . err.Message, -2500)
    }
}

LaunchAssetsGalleryMd() {
    global APP_AssetsGalleryMd
    if !FileExist(APP_AssetsGalleryMd) {
        SysUtils.ShowTip("❌ 未找到图片表格生成器脚本：`n" . APP_AssetsGalleryMd, -2500)
        return
    }

    SplitPath(APP_AssetsGalleryMd,, &workDir)
    pywExe := SysUtils.ResolveValidPythonw(workDir)

    targetDir := GetBestExplorerPath()
    cleanTarget := RTrim(targetDir, "\")
    if (StrLen(cleanTarget) == 2 && SubStr(cleanTarget, 2, 1) == ":")
        cleanTarget .= "\"

    try {
        Run('"' pywExe '" "' APP_AssetsGalleryMd '" "' cleanTarget '"', workDir)
        isDesktop := (RTrim(cleanTarget, "\") == RTrim(A_Desktop, "\"))
        tipMsg := isDesktop ? "🖼️ 图片表格生成器已启动 (默认桌面)" : ("🖼️ 已锁定目录：`n" . cleanTarget)
        SysUtils.ShowTip(tipMsg, -2000)
    } catch as err {
        SysUtils.ShowTip("❌ 启动失败：" . err.Message, -2500)
    }
}

LaunchCreateBlank() {
    global APP_CreateBlank, APP_PowerShell
    if !FileExist(APP_CreateBlank) {
        SysUtils.ShowTip("❌ 未找到空白文件生成器脚本：`n" . APP_CreateBlank, -2500)
        return
    }

    SplitPath(APP_CreateBlank,, &workDir)
    pyExe := ResolvePythonExe(workDir)

    targetDir := GetBestExplorerPath()
    cleanTarget := RTrim(targetDir, "\")

    safePy     := StrReplace(pyExe, "'", "''")
    safeScript := StrReplace(APP_CreateBlank, "'", "''")
    safeTarget := StrReplace(cleanTarget, "'", "''")

    innerCmd := "& '" safePy "' '" safeScript "' '" safeTarget "'"

    isDesktop := (cleanTarget == RTrim(A_Desktop, "\"))
    tipMsg := isDesktop ? "📄 已定位【桌面】准备新建空白文件..." : ("📁 已定位当前目录准备新建：`n" . cleanTarget)
    SysUtils.ShowTip(tipMsg, -1800)

    try {
        if (FileExist(APP_PowerShell) && InStr(APP_PowerShell, "wt.exe")) {
            Run('"' APP_PowerShell '" -d "' cleanTarget '" powershell.exe -NoLogo -ExecutionPolicy Bypass -Command "' innerCmd '"', cleanTarget)
        } else {
            Run('wt.exe -d "' cleanTarget '" powershell.exe -NoLogo -ExecutionPolicy Bypass -Command "' innerCmd '"', cleanTarget)
        }
    } catch {
        try {
            Run('powershell.exe -NoLogo -ExecutionPolicy Bypass -Command "' innerCmd '"', cleanTarget)
        } catch as err {
            SysUtils.ShowTip("❌ 启动失败：" . err.Message, -2500)
        }
    }
}

; ==============================================================================
;           【资源管理器目录智能感测引擎 (单窗口 / 多窗口MRU / 桌面回退)】
; ==============================================================================

GetBestExplorerPath() {
    validExplorers := GetValidExplorerWindows()

    if (validExplorers.Length == 0) {
        return A_Desktop
    }

    targetHwnd := validExplorers[1]
    folderPath := GetExplorerDisplayedPath(targetHwnd)

    if (folderPath != "" && InStr(FileExist(folderPath), "D")) {
        return folderPath
    }

    if (validExplorers.Length > 1) {
        for idx, hwnd in validExplorers {
            if (idx == 1)
                continue
            altPath := GetExplorerDisplayedPath(hwnd)
            if (altPath != "" && InStr(FileExist(altPath), "D"))
                return altPath
        }
    }

    return A_Desktop
}

GetValidExplorerWindows() {
    validList := []

    for hwnd in WinGetList("ahk_class CabinetWClass") {
        if !WinExist("ahk_id " . hwnd)
            continue

        if !DllCall("User32\IsWindowVisible", "Ptr", hwnd)
            continue

        cloaked := 0
        DllCall("dwmapi\DwmGetWindowAttribute", "Ptr", hwnd, "UInt", 14, "UInt*", &cloaked, "UInt", 4)
        if (cloaked != 0)
            continue

        exStyle := WinGetExStyle("ahk_id " . hwnd)
        if ((exStyle & 0x00000080) && !(exStyle & 0x00040000))
            continue

        if (WinGetMinMax("ahk_id " . hwnd) != -1) {
            WinGetPos(,, &w, &h, "ahk_id " . hwnd)
            if (w < 100 || h < 100)
                continue
        }

        validList.Push(hwnd)
    }

    return validList
}

GetExplorerDisplayedPath(targetHwnd) {
    if !targetHwnd || !WinExist("ahk_id " . targetHwnd)
        return ""

    try {
        shell := ComObject("Shell.Application")
        activeTabPath := ""
        firstValidPath := ""

        for win in shell.Windows {
            if !win
                continue

            wHwnd := 0
            try wHwnd := win.HWND
            if (wHwnd != targetHwnd)
                continue

            curPath := ""
            try curPath := win.Document.Folder.Self.Path
            if (curPath == "" || !InStr(FileExist(curPath), "D"))
                continue

            if (firstValidPath == "")
                firstValidPath := curPath

            if IsExplorerTabActive(win) {
                activeTabPath := curPath
                break
            }
        }

        if (activeTabPath != "")
            return activeTabPath
        if (firstValidPath != "")
            return firstValidPath
    }

    return GetExplorerAddressBarPath(targetHwnd)
}

IsExplorerTabActive(win) {
    try {
        sp := ComObjQuery(win, "{6d5140c1-7436-11ce-8034-00aa00248321}")
        if !sp
            return false

        guidService := Buffer(16)
        DllCall("ole32\CLSIDFromString", "Str", "{4C96BE40-915C-11CF-99D3-00AA004AE837}", "Ptr", guidService)
        iidSB := Buffer(16)
        DllCall("ole32\CLSIDFromString", "Str", "{000214E2-0000-0000-C000-000000000046}", "Ptr", iidSB)

        pSB := 0
        hr := ComCall(3, sp, "Ptr", guidService, "Ptr", iidSB, "Ptr*", &pSB)
        if (hr == 0 && pSB) {
            tabHwnd := 0
            ComCall(3, pSB, "Ptr*", &tabHwnd)
            ObjRelease(pSB)

            if (tabHwnd && DllCall("User32\IsWindowVisible", "Ptr", tabHwnd))
                return true
        }
    }
    return false
}

GetExplorerAddressBarPath(hwnd) {
    if !hwnd || !WinExist("ahk_id " . hwnd)
        return ""

    candidateControls := [
        "Address Band Root",
        "ToolbarWindow323",
        "ToolbarWindow322",
        "Edit1"
    ]
    for ctrl in candidateControls {
        try {
            txt := ControlGetText(ctrl, "ahk_id " . hwnd)
            if (txt != "") {
                cleanTxt := RegExReplace(txt, "^(地址:\s*|Address:\s*)", "")
                cleanTxt := Trim(cleanTxt, " `t`r`n")
                if (cleanTxt != "" && InStr(FileExist(cleanTxt), "D"))
                    return cleanTxt
            }
        }
    }
    return ""
}

; ==============================================================================
;           【脚本源码剪贴板复制、快捷方式与常用工具】
; ==============================================================================

CopyScriptToClipboard() {
    targetPath := FindTargetScript()
    if (targetPath == "") {
        SysUtils.ShowTip("❌ 未找到 run_test_Python.bat 或 run_test.bat`n请确认文件存在于项目目录中", -3000)
        return
    }

    SplitPath(targetPath, &fileName)

    fileText := ""
    try {
        fileText := FileRead(targetPath, "UTF-8")
    } catch {
        try {
            fileText := FileRead(targetPath)
        }
    }

    success := SetClipboardFileAndText(targetPath, fileText)

    if success {
        SysUtils.ShowTip("📋 已复制 " . fileName . " 到剪贴板！`n📁 资源管理器中按 Ctrl+V 可直接粘贴文件`n📝 编辑器中按 Ctrl+V 可直接粘贴脚本源码", -3000)
    } else {
        SysUtils.SafeSetClipboard(fileText)
        SysUtils.ShowTip("📋 已复制 " . fileName . " 文本内容到剪贴板！", -2000)
    }
}

FindTargetScript() {
    names := ["run_test_Python.bat", "run_test.bat"]

    quickDirs := [
        A_ScriptDir "\.bat\",
        A_ScriptDir "\",
        A_ScriptDir "\python\",
        A_ScriptDir "\scripts\"
    ]
    for name in names {
        for dir in quickDirs {
            checkPath := dir . name
            if FileExist(checkPath)
                return checkPath
        }
    }

    for name in names {
        Loop Files, A_ScriptDir "\" name, "R" {
            return A_LoopFileFullPath
        }
    }

    Loop Files, A_ScriptDir "\*run_test*.bat", "R" {
        return A_LoopFileFullPath
    }

    for name in names {
        if FileExist(A_Desktop "\" name)
            return A_Desktop "\" name
        if FileExist(A_Desktop "\.bat\" name)
            return A_Desktop "\.bat\" name
    }

    return ""
}

SetClipboardFileAndText(filePath, fileText) {
    if !FileExist(filePath)
        return false

    dropSize := 20 + (StrLen(filePath) + 2) * 2
    hDrop := DllCall("GlobalAlloc", "UInt", 0x0042, "UPtr", dropSize, "Ptr")
    if (hDrop) {
        pDrop := DllCall("GlobalLock", "Ptr", hDrop, "Ptr")
        NumPut("UInt", 20, pDrop, 0)
        NumPut("UInt", 1, pDrop, 16)
        StrPut(filePath, pDrop + 20, "UTF-16")
        DllCall("GlobalUnlock", "Ptr", hDrop)
    }

    hText := 0
    if (fileText != "") {
        textSize := (StrLen(fileText) + 1) * 2
        hText := DllCall("GlobalAlloc", "UInt", 0x0042, "UPtr", textSize, "Ptr")
        if (hText) {
            pText := DllCall("GlobalLock", "Ptr", hText, "Ptr")
            StrPut(fileText, pText, "UTF-16")
            DllCall("GlobalUnlock", "Ptr", hText)
        }
    }

    opened := false
    Loop 10 {
        if DllCall("OpenClipboard", "Ptr", A_ScriptHwnd) {
            opened := true
            break
        }
        Sleep(20)
    }

    if (!opened) {
        if (hDrop)
            DllCall("GlobalFree", "Ptr", hDrop)
        if (hText)
            DllCall("GlobalFree", "Ptr", hText)
        return false
    }

    DllCall("EmptyClipboard")
    if (hDrop)
        DllCall("SetClipboardData", "UInt", 15, "Ptr", hDrop)
    if (hText)
        DllCall("SetClipboardData", "UInt", 13, "Ptr", hText)
    DllCall("CloseClipboard")
    return true
}

RunCreateShortcut() {
    global APP_CreateShortcut
    if !FileExist(APP_CreateShortcut) {
        SysUtils.ShowTip("❌ 未找到脚本文件：`n" . APP_CreateShortcut, -2500)
        return
    }

    SplitPath(APP_CreateShortcut,, &workDir)
    pyExe := ResolvePythonExe(workDir)

    targetPath := GetActiveExplorerPath()
    paramArg := (targetPath != "") ? (' "' targetPath '"') : ""

    try {
        Run('cmd.exe /c start "Shortcut Creator" "' pyExe '" "' APP_CreateShortcut '"' paramArg, workDir)
        if (targetPath != "") {
            isDir := InStr(FileExist(targetPath), "D")
            SysUtils.ShowTip((isDir ? "📁 已锁定目录：" : "📄 已锁定文件：") . "`n" . targetPath, -2000)
        } else {
            SysUtils.ShowTip("🚀 已启动快捷方式生成器", -1500)
        }
    } catch as err {
        SysUtils.ShowTip("❌ 启动失败：" . err.Message, -2500)
    }
}

GetActiveExplorerPath() {
    explorerHwnd := WinActive("ahk_class CabinetWClass")
    if (!explorerHwnd)
        return ""

    try {
        shell := ComObject("Shell.Application")
        for win in shell.Windows {
            if (win.HWND == explorerHwnd) {
                sel := win.Document.SelectedItems()
                if (sel.Count > 0) {
                    for item in sel {
                        return item.Path
                    }
                }
                return win.Document.Folder.Self.Path
            }
        }
    }
    return ""
}

OpenPowerShellSmart() {
    global APP_PowerShell
    targetDir := GetBestExplorerPath()
    cleanTarget := RTrim(targetDir, "\")

    if InStr(APP_PowerShell, "wt.exe") {
        Run('"' APP_PowerShell '" -d "' cleanTarget '"')
    } else {
        Run('"' APP_PowerShell '"', cleanTarget)
    }
}

OpenDesktopFolderTop() {
    desktopPath := A_Desktop

    existingWins := Map()
    try {
        for hwnd in WinGetList("ahk_class CabinetWClass") {
            existingWins[hwnd] := true
        }
    }

    Run('explorer.exe /n, "' . desktopPath . '"')

    newHwnd := 0
    startTime := A_TickCount
    while (A_TickCount - startTime < 3000) {
        try {
            for hwnd in WinGetList("ahk_class CabinetWClass") {
                if !existingWins.Has(hwnd) {
                    newHwnd := hwnd
                    break 2
                }
            }
        }
        Sleep(50)
    }

    if (newHwnd && WinExist("ahk_id " . newHwnd)) {
        SysUtils.BringToTop(newHwnd)
    } else {
        if WinExist("ahk_class CabinetWClass") {
            WinActivate("ahk_class CabinetWClass")
        }
    }
}

OpenChromeNewWindow() {
    global PATH_Chrome
    targetExe := (IsSet(PATH_Chrome) && PATH_Chrome != "" && FileExist(PATH_Chrome)) ? PATH_Chrome : ""
    if (targetExe == "") {
        for p in [A_ProgramFiles "\Google\Chrome\Application\chrome.exe", EnvGet("LOCALAPPDATA") "\Google\Chrome\Application\chrome.exe"] {
            if (p != "" && FileExist(p)) {
                targetExe := p
                break
            }
        }
    }

    if (targetExe == "" || !FileExist(targetExe)) {
        SysUtils.ShowTip("无法启动：未在系统中找到 Chrome 浏览器")
        return
    }
    try {
        Run('"' targetExe '" --new-window')
    } catch as err {
        SysUtils.ShowTip("启动 Chrome 失败: " . err.Message)
    }
}

OpenFirefoxNewWindow() {
    global PATH_Firefox
    targetExe := (IsSet(PATH_Firefox) && PATH_Firefox != "" && FileExist(PATH_Firefox)) ? PATH_Firefox : ""
    if (targetExe == "") {
        for p in [A_ProgramFiles "\Mozilla Firefox\firefox.exe", EnvGet("ProgramFiles(x86)") "\Mozilla Firefox\firefox.exe"] {
            if (p != "" && FileExist(p)) {
                targetExe := p
                break
            }
        }
    }

    if (targetExe == "" || !FileExist(targetExe)) {
        SysUtils.ShowTip("无法启动：未在系统中找到 Firefox 浏览器")
        return
    }
    try {
        Run('"' targetExe '" -new-window')
    } catch as err {
        SysUtils.ShowTip("启动 Firefox 失败: " . err.Message)
    }
}

OpenEdgeNewWindow() {
    global PATH_Edge
    targetExe := (IsSet(PATH_Edge) && PATH_Edge != "" && FileExist(PATH_Edge)) ? PATH_Edge : ""
    if (targetExe == "") {
        for p in [EnvGet("ProgramFiles(x86)") "\Microsoft\Edge\Application\msedge.exe", A_ProgramFiles "\Microsoft\Edge\Application\msedge.exe"] {
            if (p != "" && FileExist(p)) {
                targetExe := p
                break
            }
        }
    }

    if (targetExe == "" || !FileExist(targetExe)) {
        SysUtils.ShowTip("无法启动：未在系统中找到 Edge 浏览器")
        return
    }
    try {
        Run('"' targetExe '" --new-window')
    } catch as err {
        SysUtils.ShowTip("启动 Edge 失败: " . err.Message)
    }
}

; --- 无论按几次，无脑新开独立 PWA 窗口 (--new-window --app) ---
RunChromePWA(URL) {
    global PATH_Chrome
    if (PATH_Chrome != "" && FileExist(PATH_Chrome)) {
        try {
            Run('"' PATH_Chrome '" --new-window --app="' URL '"')
        } catch as err {
            SysUtils.ShowTip("❌ 启动 PWA 失败: " . err.Message, -2000)
        }
    } else {
        SysUtils.ShowTip("无法启动：未在系统中找到 Chrome 浏览器`n" . PATH_Chrome, -2500)
    }
}

; --- 调起 Python PWA 可视化管理器 ---
LaunchPWAManager() {
    global PATH_PWAManagerVbs, PATH_PWAManagerPy
    SplitPath(PATH_PWAManagerPy,, &workDir)

    if FileExist(PATH_PWAManagerVbs) {
        try {
            Run('wscript.exe "' PATH_PWAManagerVbs '"', workDir)
            SysUtils.ShowTip("⚙️ 正在打开 PWA 快捷启动管理器...", -1200)
            return
        }
    }

    if FileExist(PATH_PWAManagerPy) {
        pywExe := SysUtils.ResolveValidPythonw(workDir)
        try {
            Run('"' pywExe '" "' PATH_PWAManagerPy '"', workDir)
            SysUtils.ShowTip("⚙️ 正在打开 PWA 快捷启动管理器...", -1200)
            return
        }
    }

    SysUtils.ShowTip("❌ 未找到 PWA 管理器脚本：`n" . PATH_PWAManagerPy, -2500)
}

OpenVoiceRecorder() {
    global APP_VoiceRecorder
    if (APP_VoiceRecorder != "" && FileExist(APP_VoiceRecorder)) {
        try {
            Run('"' APP_VoiceRecorder '"')
            return
        }
    }
    try {
        Run("explorer.exe shell:AppsFolder\Microsoft.WindowsSoundRecorder_8wekyb3d8bbwe!App")
    } catch as err {
        SysUtils.ShowTip("无法启动录音机：" . err.Message)
    }
}

AutoSaveNotepad() {
    if (!WinActive("ahk_exe Notepad.exe") || (A_TimeIdleKeyboard < 2000)) {
        return
    }
    if (GetKeyState("Ctrl") || GetKeyState("Shift") || GetKeyState("Alt")) {
        return
    }
    title := WinGetTitle("A")
    if (InStr(title, "•") || InStr(title, "*")) {
        try {
            PostMessage(0x0111, 3, 0, , "ahk_exe Notepad.exe")
        } catch {
            SendKeyDelay := A_KeyDelay
            SetKeyDelay(10, 10)
            ControlSend("{Ctrl down}s{Ctrl up}", , "ahk_exe Notepad.exe")
            SetKeyDelay(SendKeyDelay)
        }
        SysUtils.ShowTip("已自动保存")
    }
}

; ==============================================================================
;           【VS Code 智能唤起联动 (最近资源管理器目录 / 桌面回退)】
; ==============================================================================

OpenExplorerInVSCode() {
    global APP_VSCode
    targetDir := GetBestExplorerPath()
    cleanTarget := RTrim(targetDir, "\")

    vscodeExe := (IsSet(APP_VSCode) && APP_VSCode != "") ? APP_VSCode : "code"

    try {
        Run('"' vscodeExe '" "' cleanTarget '"')
        isDesktop := (cleanTarget == RTrim(A_Desktop, "\"))
        tipMsg := isDesktop ? "💻 已在 VS Code 打开【桌面】" : ("💻 已在 VS Code 打开目录：`n" . cleanTarget)
        SysUtils.ShowTip(tipMsg, -2000)
    } catch {
        try {
            Run('cmd.exe /c code "' cleanTarget '"', , "Hide")
            SysUtils.ShowTip("💻 正在启动 VS Code...", -1500)
        } catch as err {
            SysUtils.ShowTip("❌ 启动 VS Code 失败：" . err.Message, -2500)
        }
    }
}

; ==============================================================================
;           【CopyQ 剪贴板历史管理器快速唤起】
; ==============================================================================

TriggerCopyQ(*) {
    global APP_CopyQ
    RadialCluster.HideAll()

    if !FileExist(APP_CopyQ) {
        SysUtils.ShowTip("❌ 未找到 CopyQ 程序：`n" . APP_CopyQ, -2500)
        return
    }

    if hwnd := WinExist("ahk_exe copyq.exe") {
        SysUtils.BringToTop(hwnd)
        return
    }

    SplitPath(APP_CopyQ,, &workDir)
    try {
        Run('"' APP_CopyQ '" show', workDir)
        if WinWait("ahk_exe copyq.exe", , 3) {
            Sleep(50)
            SysUtils.BringToTop(WinExist("ahk_exe copyq.exe"))
        }
    } catch as err {
        SysUtils.ShowTip("❌ 启动 CopyQ 失败：" . err.Message, -2500)
    }
}

; ==============================================================================
;           【微信输入法快速启动】
; ==============================================================================

TriggerWeType(*) {
    global APP_WeType
    RadialCluster.HideAll()

    if !FileExist(APP_WeType) {
        SysUtils.ShowTip("❌ 未找到微信输入法快捷方式：`n" . APP_WeType, -2500)
        return
    }

    try {
        Run('"' APP_WeType '"')
        SysUtils.ShowTip("⌨️ 正在打开微信输入法...", -1500)
    } catch as err {
        SysUtils.ShowTip("❌ 启动微信输入法失败：" . err.Message, -2500)
    }
}

; ==============================================================================
;           【微信快速打开 (Ctrl+Alt+W)】
; ==============================================================================

TriggerWeChat(*) {
    RadialCluster.HideAll()
    SendEvent("^!w")
}

; ==============================================================================
;           【当前激活窗口极速 Ctrl+F 剪贴板内容查询 (find.png)】
; ==============================================================================

IsValidFindTargetWindow(hwnd, myPID := 0) {
    if (!hwnd || !WinExist("ahk_id " . hwnd))
        return false

    if (!myPID)
        myPID := ProcessExist()

    try {
        if (WinGetPID("ahk_id " . hwnd) == myPID)
            return false
    } catch {
        return false
    }

    cls := ""
    try cls := WinGetClass("ahk_id " . hwnd)
    static shellClasses := Map(
        "Progman", true,
        "WorkerW", true,
        "Shell_TrayWnd", true,
        "Shell_SecondaryTrayWnd", true,
        "Windows.UI.Core.CoreWindow", true,
        "XamlExplorerHostIslandWindow", true,
        "NotifyIconOverflowWindow", true,
        "MultitaskingViewFrame", true,
        "ForegroundStaging", true
    )
    if (cls == "" || shellClasses.Has(cls))
        return false

    return true
}

ResolveFindTargetWindow() {
    global g_LastActiveTargetWin
    myPID := ProcessExist()

    ; 1. 优先锁定当前激活窗口（自动穿透子控件至顶层主窗口）
    actHwnd := WinActive("A")
    if (actHwnd) {
        rootHwnd := DllCall("User32\GetAncestor", "Ptr", actHwnd, "UInt", 2, "Ptr")
        candHwnd := (rootHwnd && WinExist("ahk_id " . rootHwnd)) ? rootHwnd : actHwnd
        if IsValidFindTargetWindow(candHwnd, myPID)
            return candHwnd
    }

    ; 2. 失焦或从托盘呼出时，回退至最近划词/活动目标窗口
    if (IsSet(g_LastActiveTargetWin) && g_LastActiveTargetWin) {
        rootLast := DllCall("User32\GetAncestor", "Ptr", g_LastActiveTargetWin, "UInt", 2, "Ptr")
        candLast := (rootLast && WinExist("ahk_id " . rootLast)) ? rootLast : g_LastActiveTargetWin
        if IsValidFindTargetWindow(candLast, myPID)
            return candLast
    }

    ; 3. 兜底检测鼠标指针所在窗口
    oldCoord := A_CoordModeMouse
    CoordMode("Mouse", "Screen")
    MouseGetPos(,, &hoverHwnd)
    CoordMode("Mouse", oldCoord)

    if (hoverHwnd) {
        rootHover := DllCall("User32\GetAncestor", "Ptr", hoverHwnd, "UInt", 2, "Ptr")
        candHover := (rootHover && WinExist("ahk_id " . rootHover)) ? rootHover : hoverHwnd
        if IsValidFindTargetWindow(candHover, myPID)
            return candHover
    }

    return 0
}

ExtractFindQueryText(&isImageOnly := false) {
    global g_LastCopiedText
    isImageOnly := false

    ; 1. 若剪贴板为资源管理器复制的文件 (CF_HDROP: 15)，提取首个有效文件名作为搜索词
    if DllCall("IsClipboardFormatAvailable", "UInt", 15) {
        rawPaths := SysUtils.SafeGetClipboard()
        if (rawPaths != "") {
            lines := StrSplit(rawPaths, "`n", "`r")
            for line in lines {
                cleanPath := Trim(line, ' "`t')
                if (cleanPath != "" && FileExist(cleanPath)) {
                    SplitPath(cleanPath, &outFileName)
                    if (outFileName != "")
                        return outFileName
                }
            }
        }
    }

    ; 2. 读取当前剪贴板纯文本
    rawClip := SysUtils.SafeGetClipboard()
    trimmed := Trim(rawClip, " `t`r`n")

    if (trimmed == "") {
        ; 检测是否为纯位图图像 (CF_BITMAP: 2, CF_DIB: 8, CF_DIBV5: 17)
        if (DllCall("IsClipboardFormatAvailable", "UInt", 2)
         || DllCall("IsClipboardFormatAvailable", "UInt", 8)
         || DllCall("IsClipboardFormatAvailable", "UInt", 17)) {
            isImageOnly := true
            return ""
        }
        trimmed := Trim(g_LastCopiedText, " `t`r`n")
    }

    if (trimmed == "")
        return ""

    ; 3. 多行与连续空白收敛为单空格，并限制最大长度防止撑爆单行搜索框
    queryText := RegExReplace(trimmed, "[\r\n\t]+", " ")
    queryText := RegExReplace(queryText, "\s{2,}", " ")
    queryText := Trim(queryText, " ")

    if (StrLen(queryText) > 200)
        queryText := SubStr(queryText, 1, 200)

    return queryText
}

; --- 左键点击 find.png：在目标窗口触发 Ctrl+F 并自动填入剪贴板查询词 ---
TriggerFindAction(*) {
    RadialCluster.HideAll()

    isImageOnly := false
    queryText := ExtractFindQueryText(&isImageOnly)
    if (queryText == "") {
        SysUtils.ShowTip(isImageOnly ? "⚠️ 当前剪贴板为图片，无可用查找文本" : "⚠️ 剪贴板中无有效查询文本", 1500)
        return
    }

    targetHwnd := ResolveFindTargetWindow()
    if (targetHwnd) {
        SysUtils.BringToTop(targetHwnd)
        WinWaitActive("ahk_id " . targetHwnd, , 0.45)
        Sleep(25)
    }

    rawClip := SysUtils.SafeGetClipboard()
    needRestoreClip := false
    oldClip := ""
    if (rawClip !== queryText) {
        oldClip := SysUtils.SafeGetClipboardAll()
        ClipboardWatcher.SuppressAutoImage(1200)
        if SysUtils.SafeSetClipboard(queryText) {
            needRestoreClip := true
        }
    }

    try {
        SendEvent("{Blind}{Ctrl Up}{Shift Up}{Alt Up}{LWin Up}{RWin Up}")
        Sleep(20)
        SendEvent("^f")
        Sleep(120)
        SendEvent("^a")
        Sleep(25)
        SendEvent("^v")
        Sleep(45)

        preview := (StrLen(queryText) > 24) ? (SubStr(queryText, 1, 24) . "…") : queryText
        SysUtils.ShowTip("🔍 已查找：" . preview, 1200)
    } finally {
        if (needRestoreClip && IsObject(oldClip)) {
            ClipboardWatcher.SuppressAutoImage(1200)
            SysUtils.SafeSetClipboard(oldClip)
        }
    }
}

; --- 右键点击 find.png：在当前激活窗口发送 F3 跳转到下一个匹配项 ---
TriggerFindNextAction(*) {
    RadialCluster.HideAll()

    targetHwnd := ResolveFindTargetWindow()
    if (targetHwnd) {
        SysUtils.BringToTop(targetHwnd)
        WinWaitActive("ahk_id " . targetHwnd, , 0.45)
        Sleep(20)
    }

    SendEvent("{Blind}{Ctrl Up}{Shift Up}{Alt Up}{LWin Up}{RWin Up}")
    Sleep(15)
    SendEvent("{F3}")
}
````

---

### 15. `Z-Modules\FastEscCloseMonitorWindows.ahk`

* **文件名**：`FastEscCloseMonitorWindows.ahk`
* **相对路径**：`Z-Modules\FastEscCloseMonitorWindows.ahk`
* **绝对路径**：`C:\Users\raymond\Desktop\Hotkey-R\Z-Modules\FastEscCloseMonitorWindows.ahk`
* **文件类型**：AutoHotkey 脚本 (`.ahk`)
* **代码行数**：262 行

````autohotkey
#Requires AutoHotkey v2.0
; ==============================================================================
; Hotkey-R - Fast Esc 10x Monitor Window Terminator (多屏精准隔离修复版)
;
; 修复说明：
;   1. 彻底解决跨屏同进程多窗口 (如 Chrome/VS Code) 被 ProcessClose 连坐误杀的 Bug。
;   2. 采用 Win32 MonitorFromWindow / MonitorFromRect 原生句柄比对，杜绝坐标计算漂移。
;   3. 对单屏独占进程保持瞬断强杀特性；对跨屏共用进程仅精准 WinClose 目标屏幕窗口。
; ==============================================================================

#SingleInstance Force

; --- 核心参数配置 ---
global ESC_TRIGGER_COUNT  := 10      ; 触发所需的连续敲击次数
global ESC_TAP_TIMEOUT_MS := 350     ; 单次敲击允许的最大间隔超时 (毫秒)
global HUD_DURATION_MS    := 1500    ; 悬浮提示窗停留时间 (毫秒)

; --- 内部计数状态 ---
global g_EscTapCount := 0

; ==============================================================================
; 1. Esc 连击检测引擎 (物理弹起驱动 + 长按连发免疫)
; ==============================================================================
~*Esc up::
{
    global g_EscTapCount, ESC_TRIGGER_COUNT, ESC_TAP_TIMEOUT_MS

    g_EscTapCount++

    if (g_EscTapCount >= ESC_TRIGGER_COUNT) {
        g_EscTapCount := 0
        SetTimer(ResetEscTapCount, 0)
        CloseAllWindowsOnMouseMonitor()
    } else {
        SetTimer(ResetEscTapCount, -ESC_TAP_TIMEOUT_MS)
    }
}

ResetEscTapCount() {
    global g_EscTapCount := 0
}

; ==============================================================================
; 2. 屏幕定位与窗口秒杀引擎
; ==============================================================================
CloseAllWindowsOnMouseMonitor() {
    ; --- 步骤 1：获取鼠标所在显示器的物理坐标与 HMONITOR 原生句柄 ---
    CoordMode "Mouse", "Screen"
    MouseGetPos(&mouseX, &mouseY)

    ; 打包点坐标并获取鼠标当前所在的 HMONITOR (MONITOR_DEFAULTTONEAREST = 2)
    pt := ((mouseY & 0xFFFFFFFF) << 32) | (mouseX & 0xFFFFFFFF)
    targetMonHandle := DllCall("User32\MonitorFromPoint", "Int64", pt, "UInt", 2, "Ptr")
    if !targetMonHandle
        return

    ; 获取鼠标所在显示器的几何边界 (用于提示 HUD 居中展示)
    targetLeft := 0, targetTop := 0, targetRight := 0, targetBottom := 0
    targetMonIndex := 0
    monCount := MonitorGetCount()

    loop monCount {
        if MonitorGet(A_Index, &mLeft, &mTop, &mRight, &mBottom) {
            if (mouseX >= mLeft && mouseX < mRight && mouseY >= mTop && mouseY < mBottom) {
                targetMonIndex := A_Index
                targetLeft := mLeft
                targetTop := mTop
                targetRight := mRight
                targetBottom := mBottom
                break
            }
        }
    }

    if (targetMonIndex == 0) {
        targetMonIndex := MonitorGetPrimary()
        MonitorGet(targetMonIndex, &targetLeft, &targetTop, &targetRight, &targetBottom)
    }

    ; --- 步骤 2：全桌面有效窗口扫描与跨屏分布画像 ---
    DetectHiddenWindows False
    allWindows := WinGetList()
    myPID := ProcessExist()

    ; 绝对白名单保护：系统桌面核心、任务栏、操作中心宿主
    ignoreClasses := Map(
        "Progman", true,
        "WorkerW", true,
        "Shell_TrayWnd", true,
        "Shell_SecondaryTrayWnd", true,
        "Windows.UI.Core.CoreWindow", true,
        "Shell_InputSwitchTopLevelWindow", true,
        "TopLevelWindowForOverflowXamlIsland", true,
        "XamlExplorerHostIslandWindow", true,
        "MultitaskingViewFrame", true,
        "ForegroundStaging", true
    )

    targetWindows := []             ; 属于目标显示器的待清理窗口
    pidHasOtherMonWindows := Map()  ; 记录在“其他显示器”也拥有窗口的 PID
    pidsToTerminate := Map()        ; 确认仅在当前显示器存在的独占进程 PID

    for hwnd in allWindows {
        if !DllCall("IsWindowVisible", "Ptr", hwnd)
            continue

        ; 跳过虚拟桌面 Cloaked 窗口与挂起状态的 UWP 应用
        isCloaked := 0
        DllCall("dwmapi\DwmGetWindowAttribute", "Ptr", hwnd, "UInt", 14, "UInt*", &isCloaked, "UInt", 4)
        if (isCloaked)
            continue

        className := WinGetClass(hwnd)
        if ignoreClasses.Has(className)
            continue

        ; 过滤工具条与辅助浮窗 (WS_EX_TOOLWINDOW)
        exStyle := WinGetExStyle(hwnd)
        if ((exStyle & 0x00000080) && !(exStyle & 0x00040000))
            continue

        ; 跳过隶属于其它窗口的子对话框 (跟随主窗口一并销毁)
        owner := DllCall("GetWindow", "Ptr", hwnd, "UInt", 4, "Ptr") ; GW_OWNER = 4
        if (owner != 0 && DllCall("IsWindowVisible", "Ptr", owner))
            continue

        ; 获取该窗口归属的显示器句柄 HMONITOR
        winMonHandle := GetWindowMonitorHandle(hwnd)
        if !winMonHandle
            continue

        try {
            targetPID := WinGetPID(hwnd)
            if (!targetPID || targetPID == myPID)
                continue
        } catch {
            continue
        }

        procName := ""
        try procName := StrLower(WinGetProcessName(hwnd))

        ; 分流判定：属于目标显示器还是其他显示器
        if (winMonHandle == targetMonHandle) {
            targetWindows.Push({
                hwnd: hwnd,
                pid: targetPID,
                className: className,
                procName: procName
            })
        } else {
            ; 记录此 PID 在其他显示器有存活窗口，后续绝对不能强杀整个进程
            pidHasOtherMonWindows[targetPID] := true
        }
    }

    ; --- 步骤 3：精细化分级安全关闭 ---
    for item in targetWindows {
        ; 1. Windows 资源管理器保护：仅关闭文件夹窗口，绝不杀 explorer.exe 进程
        if (item.procName == "explorer.exe") {
            if (item.className == "CabinetWClass" || item.className == "ExploreWClass") {
                try WinClose(item.hwnd)
            }
            continue
        }

        ; 2. 跨屏共用进程保护 (核心修复)：
        ; 如果该 PID 在其它屏幕也有窗口 (如 Chrome、VS Code 跨屏多开)，
        ; 绝对不可 ProcessClose，仅向目标窗口句柄发送安全关闭消息
        if pidHasOtherMonWindows.Has(item.pid) {
            try WinClose(item.hwnd)
            continue
        }

        ; 3. 屏幕独占进程：
        ; 该进程所有窗口全都在当前屏幕，安全执行进程强杀，杜绝未保存弹窗
        pidsToTerminate[item.pid] := true
        try WinHide(item.hwnd) ; 视觉瞬间消失
    }

    ; 批量执行独占进程强杀
    for pid in pidsToTerminate {
        try ProcessClose(pid)
    }

    ; --- 步骤 4：在目标显示器中央展示无声全英文悬浮提示 ---
    ShowDisplayNotification(targetLeft, targetTop, targetRight, targetBottom)
}

; ==============================================================================
; 3. 辅助函数：通过 Win32 API 严格获取窗口所属 HMONITOR
; ==============================================================================
GetWindowMonitorHandle(hwnd) {
    ; 针对最小化窗口：系统重定向至 (-32000, -32000)，需解析 WINDOWPLACEMENT 的 rcNormalPosition
    if (WinGetMinMax(hwnd) == -1) {
        wp := Buffer(44, 0)
        NumPut("UInt", 44, wp, 0)
        if DllCall("User32\GetWindowPlacement", "Ptr", hwnd, "Ptr", wp) {
            rcL := NumGet(wp, 28, "Int")
            rcT := NumGet(wp, 32, "Int")
            rcR := NumGet(wp, 36, "Int")
            rcB := NumGet(wp, 40, "Int")

            ; 过滤长宽 <= 60 的无尺寸幽灵窗口
            if ((rcR - rcL) <= 60 || (rcB - rcT) <= 60)
                return 0

            ; 通过 Win32 原生 MonitorFromRect 计算相交面积最大的显示器句柄
            return DllCall("User32\MonitorFromRect", "Ptr", wp.Ptr + 28, "UInt", 2, "Ptr")
        }
        return 0
    }

    ; 针对普通显示/最大化窗口：
    WinGetPos(,, &ww, &wh, hwnd)
    if (ww <= 60 || wh <= 60)
        return 0

    ; 通过 Win32 原生 MonitorFromWindow 获取所属显示器句柄
    return DllCall("User32\MonitorFromWindow", "Ptr", hwnd, "UInt", 2, "Ptr")
}

; ==============================================================================
; 4. 现代化无边框全英文 HUD 悬浮提示 (完全无声、不抢焦点、穿透点击)
; ==============================================================================
ShowDisplayNotification(monLeft, monTop, monRight, monBottom) {
    global HUD_DURATION_MS
    static hud := unset

    if IsSet(hud) && hud {
        try hud.Destroy()
    }

    hud := Gui("+AlwaysOnTop -Caption +ToolWindow +Owner +E0x20")
    hud.BackColor := "181825"
    hud.MarginX := 24
    hud.MarginY := 16

    hud.SetFont("s10 bold c89B4FA", "Segoe UI")
    hud.Add("Text", "Center w360", "ACTIVE DISPLAY")

    hud.SetFont("s11 norm cCDD6F4", "Segoe UI")
    hud.Add("Text", "Center w360 y+6", "All desktop windows on this display have been closed.")

    hud.Show("Hide")
    hud.GetPos(,, &guiW, &guiH)

    monWidth := monRight - monLeft
    monHeight := monBottom - monTop
    posX := monLeft + ((monWidth - guiW) // 2)
    posY := monTop + ((monHeight - guiH) // 2)

    hud.Show("x" posX " y" posY " NoActivate")

    SetTimer(DismissHUD, -HUD_DURATION_MS)

    DismissHUD() {
        if IsSet(hud) && hud {
            try hud.Destroy()
        }
    }
}
````

---

### 16. `Z-Modules\FastEscCloseMonitorWindows_1.ahk`

* **文件名**：`FastEscCloseMonitorWindows_1.ahk`
* **相对路径**：`Z-Modules\FastEscCloseMonitorWindows_1.ahk`
* **绝对路径**：`C:\Users\raymond\Desktop\Hotkey-R\Z-Modules\FastEscCloseMonitorWindows_1.ahk`
* **文件类型**：AutoHotkey 脚本 (`.ahk`)
* **代码行数**：227 行

````autohotkey
#Requires AutoHotkey v2.0
; ==============================================================================
; Hotkey-R - Fast Esc 10x Monitor Window Terminator (白底彩色卡片 HUD 版)
; ==============================================================================

#SingleInstance Force

global ESC_TRIGGER_COUNT  := 10      ; 触发所需的连续敲击次数
global ESC_TAP_TIMEOUT_MS := 350     ; 单次敲击允许的最大间隔超时 (毫秒)
global HUD_DURATION_MS    := 1500    ; 悬浮提示窗停留时间 (毫秒)

global g_EscTapCount := 0

; ==============================================================================
; 1. Esc 连击检测引擎 (物理弹起驱动 + 长按连发免疫)
; ==============================================================================
~*Esc up::
{
    global g_EscTapCount, ESC_TRIGGER_COUNT, ESC_TAP_TIMEOUT_MS

    g_EscTapCount++

    if (g_EscTapCount >= ESC_TRIGGER_COUNT) {
        g_EscTapCount := 0
        SetTimer(ResetEscTapCount, 0)
        CloseAllWindowsOnMouseMonitor()
    } else {
        SetTimer(ResetEscTapCount, -ESC_TAP_TIMEOUT_MS)
    }
}

ResetEscTapCount() {
    global g_EscTapCount := 0
}

; ==============================================================================
; 2. 屏幕定位与窗口秒杀引擎
; ==============================================================================
CloseAllWindowsOnMouseMonitor() {
    CoordMode "Mouse", "Screen"
    MouseGetPos(&mouseX, &mouseY)

    pt := ((mouseY & 0xFFFFFFFF) << 32) | (mouseX & 0xFFFFFFFF)
    targetMonHandle := DllCall("User32\MonitorFromPoint", "Int64", pt, "UInt", 2, "Ptr")
    if !targetMonHandle
        return

    targetLeft := 0, targetTop := 0, targetRight := 0, targetBottom := 0
    targetMonIndex := 0
    monCount := MonitorGetCount()

    loop monCount {
        if MonitorGet(A_Index, &mLeft, &mTop, &mRight, &mBottom) {
            if (mouseX >= mLeft && mouseX < mRight && mouseY >= mTop && mouseY < mBottom) {
                targetMonIndex := A_Index
                targetLeft := mLeft
                targetTop := mTop
                targetRight := mRight
                targetBottom := mBottom
                break
            }
        }
    }

    if (targetMonIndex == 0) {
        targetMonIndex := MonitorGetPrimary()
        MonitorGet(targetMonIndex, &targetLeft, &targetTop, &targetRight, &targetBottom)
    }

    DetectHiddenWindows False
    allWindows := WinGetList()
    myPID := ProcessExist()

    ignoreClasses := Map(
        "Progman", true,
        "WorkerW", true,
        "Shell_TrayWnd", true,
        "Shell_SecondaryTrayWnd", true,
        "Windows.UI.Core.CoreWindow", true,
        "Shell_InputSwitchTopLevelWindow", true,
        "TopLevelWindowForOverflowXamlIsland", true,
        "XamlExplorerHostIslandWindow", true,
        "MultitaskingViewFrame", true,
        "ForegroundStaging", true
    )

    targetWindows := []
    pidHasOtherMonWindows := Map()
    pidsToTerminate := Map()

    for hwnd in allWindows {
        if !DllCall("IsWindowVisible", "Ptr", hwnd)
            continue

        isCloaked := 0
        DllCall("dwmapi\DwmGetWindowAttribute", "Ptr", hwnd, "UInt", 14, "UInt*", &isCloaked, "UInt", 4)
        if (isCloaked)
            continue

        className := WinGetClass(hwnd)
        if ignoreClasses.Has(className)
            continue

        exStyle := WinGetExStyle(hwnd)
        if ((exStyle & 0x00000080) && !(exStyle & 0x00040000))
            continue

        owner := DllCall("GetWindow", "Ptr", hwnd, "UInt", 4, "Ptr")
        if (owner != 0 && DllCall("IsWindowVisible", "Ptr", owner))
            continue

        winMonHandle := GetWindowMonitorHandle(hwnd)
        if !winMonHandle
            continue

        try {
            targetPID := WinGetPID(hwnd)
            if (!targetPID || targetPID == myPID)
                continue
        } catch {
            continue
        }

        procName := ""
        try procName := StrLower(WinGetProcessName(hwnd))

        if (winMonHandle == targetMonHandle) {
            targetWindows.Push({
                hwnd: hwnd,
                pid: targetPID,
                className: className,
                procName: procName
            })
        } else {
            pidHasOtherMonWindows[targetPID] := true
        }
    }

    for item in targetWindows {
        if (item.procName == "explorer.exe") {
            if (item.className == "CabinetWClass" || item.className == "ExploreWClass") {
                try WinClose(item.hwnd)
            }
            continue
        }

        if pidHasOtherMonWindows.Has(item.pid) {
            try WinClose(item.hwnd)
            continue
        }

        pidsToTerminate[item.pid] := true
        try WinHide(item.hwnd)
    }

    for pid in pidsToTerminate {
        try ProcessClose(pid)
    }

    ShowDisplayNotification(targetLeft, targetTop, targetRight, targetBottom)
}

GetWindowMonitorHandle(hwnd) {
    if (WinGetMinMax(hwnd) == -1) {
        wp := Buffer(44, 0)
        NumPut("UInt", 44, wp, 0)
        if DllCall("User32\GetWindowPlacement", "Ptr", hwnd, "Ptr", wp) {
            rcL := NumGet(wp, 28, "Int")
            rcT := NumGet(wp, 32, "Int")
            rcR := NumGet(wp, 36, "Int")
            rcB := NumGet(wp, 40, "Int")

            if ((rcR - rcL) <= 60 || (rcB - rcT) <= 60)
                return 0

            return DllCall("User32\MonitorFromRect", "Ptr", wp.Ptr + 28, "UInt", 2, "Ptr")
        }
        return 0
    }

    WinGetPos(,, &ww, &wh, hwnd)
    if (ww <= 60 || wh <= 60)
        return 0

    return DllCall("User32\MonitorFromWindow", "Ptr", hwnd, "UInt", 2, "Ptr")
}

; ==============================================================================
; 4. 纯白底彩色 HUD 悬浮提示 (完全不透明卡片)
; ==============================================================================
ShowDisplayNotification(monLeft, monTop, monRight, monBottom) {
    global HUD_DURATION_MS
    static hud := unset

    if IsSet(hud) && hud {
        try hud.Destroy()
    }

    hud := Gui("+AlwaysOnTop -Caption +ToolWindow +Owner +E0x20 +Border")
    hud.BackColor := "FFFFFF"
    hud.MarginX := 24
    hud.MarginY := 16

    hud.SetFont("s10 bold c0288D1", "Segoe UI")
    hud.Add("Text", "Center w360", "ACTIVE DISPLAY")

    hud.SetFont("s11 norm c1E293B", "Segoe UI")
    hud.Add("Text", "Center w360 y+6", "All desktop windows on this display have been closed.")

    hud.Show("Hide")
    hud.GetPos(,, &guiW, &guiH)

    monWidth := monRight - monLeft
    monHeight := monBottom - monTop
    posX := monLeft + ((monWidth - guiW) // 2)
    posY := monTop + ((monHeight - guiH) // 2)

    hud.Show("x" posX " y" posY " NoActivate")

    SetTimer(DismissHUD, -HUD_DURATION_MS)

    DismissHUD() {
        if IsSet(hud) && hud {
            try hud.Destroy()
        }
    }
}
````

---

### 17. `Z-Modules\Hotkeys.ahk`

* **文件名**：`Hotkeys.ahk`
* **相对路径**：`Z-Modules\Hotkeys.ahk`
* **绝对路径**：`C:\Users\raymond\Desktop\Hotkey-R\Z-Modules\Hotkeys.ahk`
* **文件类型**：AutoHotkey 脚本 (`.ahk`)
* **代码行数**：2207 行

````autohotkey
﻿#Requires AutoHotkey v2.0
; ==============================================================================
; 文件: Z-Modules\Hotkeys.ahk
; 说明: 全局功能键映射、多击与长按调度、防卡死侧键/方向键状态机与 Python/AHK 双热重载引擎
; ==============================================================================

InstallKeybdHook(true, true)  ; 强制将 AHK 键盘钩子置于最前端，优先于 PowerToys FancyZones 拦截 Win+方向键

; ==============================================================================
;            【一、 基础功能快捷键 (解决 Alt 键粘滞)】
; ==============================================================================

; ==============================================================================
;           【F1 智能长短按调度：短按复制并展示悬浮面板，长按全选再复制并展示悬浮面板】
; ==============================================================================

$F1::HandleF1Key()

HandleF1Key(*) {
    static isF1Held := false
    if (isF1Held)
        return

    isF1Held := true
    try {
        if KeyWait("F1", "T0.28") {
            ; 短按 F1：复制并展示悬浮面板
            ManualCopyAndShowIcons("^c")
        } else {
            ; 长按 F1：全选再复制，并展示悬浮面板
            SelectAllCopyAndShowIcons()
            KeyWait("F1", "T3.0")
        }
    } finally {
        isF1Held := false
    }
}

; ==============================================================================
;            【桌面全量分屏与槽位定向移动 (F2/Win/` 组合键生态 & Windows Zoom)】
; ==============================================================================

global g_ArrowPostMoveSuppressUntil := 0

MarkArrowPostMoveSuppress() {
    global g_ArrowPostMoveSuppressUntil, ARROW_POST_MOVE_SUPPRESS_MS
    suppressMs := IsSet(ARROW_POST_MOVE_SUPPRESS_MS) ? ARROW_POST_MOVE_SUPPRESS_MS : 220
    g_ArrowPostMoveSuppressUntil := A_TickCount + suppressMs
}

#z::WindowTileManager.ToggleWindowsZoom()
~#Tab::WindowTileManager.NotifyTaskView()

F2 & 1::WindowTileManager.MaximizeAll()
F2 & 2::WindowTileManager.Tile(2)
F2 & 3::WindowTileManager.Tile(3)
F2 & 4::WindowTileManager.Tile(4)
F2 & 5::WindowTileManager.StackFive()
F2 & 6::WindowTileManager.Tile(6)

F2 & Left:: {
    MarkArrowPostMoveSuppress()
    WindowTileManager.MoveActiveWindow("Left")
}
F2 & Right:: {
    MarkArrowPostMoveSuppress()
    WindowTileManager.MoveActiveWindow("Right")
}
F2 & Up:: {
    MarkArrowPostMoveSuppress()
    WindowTileManager.MoveActiveWindow("Up")
}
F2 & Down:: {
    MarkArrowPostMoveSuppress()
    WindowTileManager.MoveActiveWindow("Down")
}

#HotIf !(A_IsSuspended || A_IsPaused || g_IsScriptPaused)
$#Left:: {
    MarkArrowPostMoveSuppress()
    WindowTileManager.MoveActiveWindow("Left")
}
$#Right:: {
    MarkArrowPostMoveSuppress()
    WindowTileManager.MoveActiveWindow("Right")
}
$#Up:: {
    MarkArrowPostMoveSuppress()
    WindowTileManager.MoveActiveWindow("Up")
}
$#Down:: {
    MarkArrowPostMoveSuppress()
    WindowTileManager.MoveActiveWindow("Down")
}
#HotIf

F2 & LButton::WindowTileManager.TogglePinHoverWindow()
F2 & RButton::WindowTileManager.EvacuateUnderPinnedWindows()

TriggerTogglePinWindow(*) {
    RadialCluster.HideAll()
    Sleep(25)
    WindowTileManager.TogglePinHoverWindow()
}

$F2::Send("{F2}")

#e::OpenDesktopFolderTop()
F2 & a::SysUtils.SmartRun(APP_QuickStart)
F2 & w::RunChromePWA(URL_WpsSuji)
F2 & p::Run('explorer.exe "' EnvGet("ProgramData") '\Microsoft\Windows\Start Menu\Programs"')
F2 & r::Run('explorer.exe "' A_ScriptDir '"')

; ==============================================================================
;           【Alt + 鼠标左键短击：切换鼠标所在槽位的窗口 (与 Menu + 左键短击一致)】
; ==============================================================================

global g_LastAltLButtonFireTick := 0

#HotIf !(A_IsSuspended || A_IsPaused || g_IsScriptPaused) && !IsAppsKeySideButtonActive() && !IsHomeSideButtonActive()

!LButton::HandleAltLButton()

#HotIf

HandleAltLButton() {
    global g_LastAltLButtonFireTick
    global g_DragStartX := 0, g_DragStartY := 0, g_DragStartTime := 0, g_DragStartWin := 0
    global ALT_LBUTTON_SHORT_CLICK_MS, ALT_LBUTTON_MIN_CLICK_MS, ALT_COMBO_COOLDOWN_MS

    downTick   := A_TickCount
    shortMs    := IsSet(ALT_LBUTTON_SHORT_CLICK_MS) ? ALT_LBUTTON_SHORT_CLICK_MS : 260
    minClickMs := IsSet(ALT_LBUTTON_MIN_CLICK_MS)   ? ALT_LBUTTON_MIN_CLICK_MS   : 20
    cooldownMs := IsSet(ALT_COMBO_COOLDOWN_MS)      ? ALT_COMBO_COOLDOWN_MS      : 200

    if (g_LastAltLButtonFireTick > 0 && (downTick - g_LastAltLButtonFireTick < cooldownMs)) {
        KeyWait("LButton", "T0.5")
        g_DragStartX := 0, g_DragStartY := 0, g_DragStartTime := 0, g_DragStartWin := 0
        return
    }

    oldCoord := A_CoordModeMouse
    CoordMode("Mouse", "Screen")
    MouseGetPos(&x0, &y0)
    CoordMode("Mouse", oldCoord)

    dragThreshold := 6
    isPassthrough := false

    while GetKeyState("LButton", "P") {
        oldCoord := A_CoordModeMouse
        CoordMode("Mouse", "Screen")
        MouseGetPos(&cx, &cy)
        CoordMode("Mouse", oldCoord)

        dist := Sqrt(((cx - x0) ** 2) + ((cy - y0) ** 2))
        if (dist > dragThreshold || (A_TickCount - downTick >= shortMs)) {
            isPassthrough := true
            break
        }
        Sleep(10)
    }

    if (isPassthrough) {
        SendEvent("{Blind}{LButton Down}")
        KeyWait("LButton", "T10.0")
        SendEvent("{Blind}{LButton Up}")
        g_DragStartX := 0, g_DragStartY := 0, g_DragStartTime := 0, g_DragStartWin := 0
        return
    }

    lbtnDuration := A_TickCount - downTick
    g_DragStartX := 0, g_DragStartY := 0, g_DragStartTime := 0, g_DragStartWin := 0

    if (lbtnDuration < minClickMs)
        return

    nowTick := A_TickCount
    if (g_LastAltLButtonFireTick > 0 && (nowTick - g_LastAltLButtonFireTick < cooldownMs))
        return

    g_LastAltLButtonFireTick := nowTick
    CycleOrMinimizeWindowUnderMouse()
}

; ==============================================================================
;           【方向键 (左/右/上/下) + 鼠标左键组合调度 (纯原生透传 + 超时自愈版)】
;   - 彻底移除自建 while 模拟连发循环，完全交由 Windows 原生驱动处理光标移动
;   - F2/Win/` + 方向键分屏后开启 220ms 残留连发抑制窗，杜绝松键时序差导致多余方向键灌入输入框
; ==============================================================================

global g_ArrowHoldState := Map(
    "Left",  { held: false, downTick: 0, comboUsed: false, lastFireTick: 0 },
    "Right", { held: false, downTick: 0, comboUsed: false, lastFireTick: 0 },
    "Up",    { held: false, downTick: 0, comboUsed: false, lastFireTick: 0 },
    "Down",  { held: false, downTick: 0, comboUsed: false, lastFireTick: 0 }
)

GetActiveArrowHoldDir() {
    global g_ArrowHoldState, ARROW_MAX_HOLD_MS
    maxHoldMs := IsSet(ARROW_MAX_HOLD_MS) ? ARROW_MAX_HOLD_MS : 2500
    for dir in ["Left", "Right", "Up", "Down"] {
        st := g_ArrowHoldState[dir]
        if (st.held) {
            if (!GetKeyState(dir, "P") || (st.downTick > 0 && (A_TickCount - st.downTick > maxHoldMs))) {
                st.held      := false
                st.downTick  := 0
                st.comboUsed := false
                continue
            }
            return dir
        }
    }
    return ""
}

; 分屏移动刚触发且前缀键已松开时，吸收残留硬件连发脉冲，防止光标在目标输入框内偏移
#HotIf !(A_IsSuspended || A_IsPaused || g_IsScriptPaused) && (A_TickCount < g_ArrowPostMoveSuppressUntil) && !GetKeyState("F2", "P") && !GetKeyState("``", "P") && !GetKeyState("LWin", "P") && !GetKeyState("RWin", "P")
*Left::return
*Right::return
*Up::return
*Down::return
#HotIf

#HotIf !(A_IsSuspended || A_IsPaused || g_IsScriptPaused) && !IsAppsKeySideButtonActive() && !IsHomeSideButtonActive() && (GetActiveArrowHoldDir() != "")

LButton::HandleArrowLButtonCombo()

#HotIf

HandleArrowLButtonCombo() {
    global g_ArrowHoldState
    global g_DragStartX := 0, g_DragStartY := 0, g_DragStartTime := 0, g_DragStartWin := 0
    global g_FloatingGuisActive
    global ARROW_LBUTTON_SHORT_CLICK_MS, ARROW_UD_LBUTTON_CLICK_MS, ARROW_LBUTTON_MIN_CLICK_MS, ARROW_COMBO_COOLDOWN_MS

    dir := GetActiveArrowHoldDir()
    if (dir == "") {
        SendEvent("{Blind}{LButton Down}")
        KeyWait("LButton", "T10.0")
        SendEvent("{Blind}{LButton Up}")
        return
    }

    st := g_ArrowHoldState[dir]
    st.comboUsed := true

    lbtnDownTick := A_TickCount
    maxClickMs   := (dir == "Left" || dir == "Right")
        ? (IsSet(ARROW_LBUTTON_SHORT_CLICK_MS) ? ARROW_LBUTTON_SHORT_CLICK_MS : 280)
        : (IsSet(ARROW_UD_LBUTTON_CLICK_MS)    ? ARROW_UD_LBUTTON_CLICK_MS    : 450)
    minClickMs   := IsSet(ARROW_LBUTTON_MIN_CLICK_MS) ? ARROW_LBUTTON_MIN_CLICK_MS : 15
    cooldownMs   := IsSet(ARROW_COMBO_COOLDOWN_MS)    ? ARROW_COMBO_COOLDOWN_MS    : 180

    if (st.lastFireTick > 0 && (lbtnDownTick - st.lastFireTick < cooldownMs)) {
        KeyWait("LButton", "T0.5")
        g_DragStartX := 0, g_DragStartY := 0, g_DragStartTime := 0, g_DragStartWin := 0
        return
    }

    isValidClick := KeyWait("LButton", "T" . (maxClickMs / 1000.0))
    lbtnDuration := A_TickCount - lbtnDownTick

    ; 清零划词拖拽追踪状态，避免短击释放时误触发划词弹窗
    g_DragStartX := 0, g_DragStartY := 0, g_DragStartTime := 0, g_DragStartWin := 0

    if (!isValidClick) {
        KeyWait("LButton", "T10.0")
        return
    }

    if (lbtnDuration < minClickMs)
        return

    nowTick := A_TickCount
    if (st.lastFireTick > 0 && (nowTick - st.lastFireTick < cooldownMs))
        return

    st.lastFireTick := nowTick
    if (g_FloatingGuisActive)
        RadialCluster.HideAll()

    switch dir {
        case "Left":
            WindowTileManager.MoveWindowSlotCounterClockwise()
        case "Right":
            WindowTileManager.MoveWindowSlotClockwise()
        case "Down":
            WindowCycle.MinimizeWindowUnderMouse(true)
        case "Up":
            WindowCycle.MaximizeWindowUnderMouse(true)
    }
}

~*Left::OnArrowKeyDown("Left")
~*Right::OnArrowKeyDown("Right")
~*Up::OnArrowKeyDown("Up")
~*Down::OnArrowKeyDown("Down")

OnArrowKeyDown(dir) {
    global g_IsScriptPaused, g_ArrowHoldState
    if (g_IsScriptPaused || A_IsSuspended || A_IsPaused)
        return

    st := g_ArrowHoldState[dir]
    if (GetKeyState("Shift", "P") || GetKeyState("Ctrl", "P") || GetKeyState("Alt", "P") || GetKeyState("LWin", "P") || GetKeyState("RWin", "P") || GetKeyState("F2", "P") || GetKeyState("``", "P")) {
        st.held      := false
        st.downTick  := 0
        st.comboUsed := false
        return
    }

    ; 仅首次按下时记录起点，忽略硬件连发事件
    if (!st.held) {
        st.held      := true
        st.downTick  := A_TickCount
        st.comboUsed := GetKeyState("LButton", "P") ? true : false
    }
}

~*Left Up:: {
    global g_ArrowHoldState, g_ArrowPostMoveSuppressUntil
    st := g_ArrowHoldState["Left"]
    st.held := false, st.downTick := 0, st.comboUsed := false
    g_ArrowPostMoveSuppressUntil := 0
}

~*Right Up:: {
    global g_ArrowHoldState, g_ArrowPostMoveSuppressUntil
    st := g_ArrowHoldState["Right"]
    st.held := false, st.downTick := 0, st.comboUsed := false
    g_ArrowPostMoveSuppressUntil := 0
}

~*Up Up:: {
    global g_ArrowHoldState, g_ArrowPostMoveSuppressUntil
    st := g_ArrowHoldState["Up"]
    st.held := false, st.downTick := 0, st.comboUsed := false
    g_ArrowPostMoveSuppressUntil := 0
}

~*Down Up:: {
    global g_ArrowHoldState, g_ArrowPostMoveSuppressUntil
    st := g_ArrowHoldState["Down"]
    st.held := false, st.downTick := 0, st.comboUsed := false
    g_ArrowPostMoveSuppressUntil := 0
}

; ==============================================================================
;           【F3 智能长短按调度：短按粘贴 (^v)，长按全选再粘贴 (^a -> ^v)】
; ==============================================================================

$F3::HandleF3Key()

HandleF3Key(*) {
    global F3_LONG_PRESS_MS
    static isF3Held := false

    if (isF3Held)
        return

    isF3Held := true
    holdMs := IsSet(F3_LONG_PRESS_MS) ? F3_LONG_PRESS_MS : 280

    try {
        if KeyWait("F3", "T" . (holdMs / 1000.0)) {
            ; 短按 F3：直接粘贴
            Send("^v")
        } else {
            ; 长按 F3：释放粘滞修饰键 -> 全选 -> 粘贴
            SendEvent("{Blind}{Ctrl Up}{Shift Up}{Alt Up}{LWin Up}{RWin Up}")
            Sleep(15)
            SendEvent("^a")
            Sleep(45)
            SendEvent("^v")
            KeyWait("F3", "T3.0")
        }
    } finally {
        isF3Held := false
    }
}

F4::Send("^a")

F5::Send("^z")

SelectAllCopyAndShowIcons() {
    global g_LastCopiedText, g_IsTextReady, g_IsImageReady, g_SavedImageClip, g_LastImageCopyTime
    global g_PriorClipboardAll, g_PriorClipboardText, g_LastActiveTargetWin

    if !ClipboardWatcher.AcquireCopyLock() {
        RadialCluster.ShowAll(4000)
        return
    }

    try {
        ClipboardWatcher.SuppressAutoImage(1000)

        g_LastActiveTargetWin := WinExist("A")
        g_PriorClipboardText  := SysUtils.SafeGetClipboard()
        g_PriorClipboardAll   := SysUtils.SafeGetClipboardAll()
        oldClip := g_PriorClipboardAll
        SysUtils.SafeSetClipboard("")

        SendEvent("{Blind}{Ctrl Up}{Shift Up}{Alt Up}{LWin Up}{RWin Up}")
        Sleep(15)
        SendEvent("^a")
        Sleep(55)
        SendEvent("^c")
        Sleep(15)

        if ClipWait(0.08, 1) {
            if (DllCall("IsClipboardFormatAvailable", "UInt", 2)
             || DllCall("IsClipboardFormatAvailable", "UInt", 8)
             || DllCall("IsClipboardFormatAvailable", "UInt", 17)) {
                g_LastImageCopyTime := A_TickCount
                g_SavedImageClip    := SysUtils.SafeGetClipboardAll()
                g_LastCopiedText    := ""
                g_IsImageReady      := true
                g_IsTextReady       := false
            } else if (DllCall("IsClipboardFormatAvailable", "UInt", 15)) {
                trimmedFiles := Trim(SysUtils.SafeGetClipboard(), " `t`r`n")
                if (trimmedFiles != "") {
                    g_LastImageCopyTime := A_TickCount
                    g_SavedImageClip    := SysUtils.SafeGetClipboardAll()
                    g_LastCopiedText    := trimmedFiles
                    g_IsTextReady       := true
                    g_IsImageReady      := true
                } else {
                    ClipboardWatcher.RestorePriorClipboard(oldClip)
                }
            } else {
                trimmedText := Trim(SysUtils.SafeGetClipboard(), " `t`r`n")
                if (trimmedText != "") {
                    g_LastCopiedText := trimmedText
                    g_IsTextReady    := true
                    g_IsImageReady   := false
                } else {
                    ClipboardWatcher.RestorePriorClipboard(oldClip)
                }
            }
        } else {
            ClipboardWatcher.RestorePriorClipboard(oldClip)
        }

        RadialCluster.ShowAll(4000)
    } finally {
        ClipboardWatcher.ReleaseCopyLock()
    }
}

; ==============================================================================
;           【F6 智能长短按调度：短按 Snipaste 贴图 (Alt+Shift+;)，长按 PixPin 截图 (Ctrl+1)】
; ==============================================================================

$F6::HandleF6Key()

HandleF6Key(*) {
    global g_FloatingGuisActive, g_IsPromptGuiVisible
    static isF6Held := false

    if (isF6Held)
        return

    isF6Held := true
    try {
        if KeyWait("F6", "T0.28") {
            ; 短按 F6：触发 Snipaste 贴图 (Alt+Shift+;)
            if (g_FloatingGuisActive || g_IsPromptGuiVisible)
                RadialCluster.HideAll()
            SendInput("!+;")
        } else {
            ; 长按 F6：触发 PixPin 截图 (Ctrl+1)
            if (g_FloatingGuisActive || g_IsPromptGuiVisible)
                RadialCluster.HideAll()
            SendInput("^1")
            KeyWait("F6", "T3.0")
        }
    } finally {
        isF6Held := false
    }
}

~!;::
~!+;::RadialCluster.HideAll() 

; ==============================================================================
;           【分号 (;) 智能长短按调度：短按输出分号，长按稳定触发 Shift+Enter 换行】
; ==============================================================================

$`;:: {
    global SEMICOLON_LONG_PRESS_MS
    if KeyWait(";", "T" . (SEMICOLON_LONG_PRESS_MS / 1000.0)) {
        Send("{Blind}{vkBA}")
    } else {
        Send("+{Enter}")
        KeyWait(";", "T3.0")
    }
}

; ==============================================================================
;           【单引号 (') / 等号 (=) / 左方括号 ([) 智能长短按共享调度】
; ==============================================================================

HandleLongPressKey(vk, holdMs, onLongPress) {
    global g_IsScriptPaused
    static heldKeys := Map()

    if (g_IsScriptPaused || A_IsSuspended || A_IsPaused) {
        Send("{Blind}{" . vk . "}")
        return
    }

    if (GetKeyState("Shift", "P") || GetKeyState("Ctrl", "P") || GetKeyState("Alt", "P") || GetKeyState("LWin", "P") || GetKeyState("RWin", "P")) {
        Send("{Blind}{" . vk . "}")
        return
    }

    if (heldKeys.Get(vk, false))
        return

    heldKeys[vk] := true
    try {
        if KeyWait(vk, "T" . (holdMs / 1000.0)) {
            Send("{Blind}{" . vk . "}")
        } else {
            onLongPress()
            KeyWait(vk, "T3.0")
        }
    } finally {
        heldKeys[vk] := false
    }
}

; ==============================================================================
;           【单引号 (') 智能长短按调度：短按输出单引号，长按极速切换输入法】
; ==============================================================================

$vkDE::HandleApostropheKey()

HandleApostropheKey(*) {
    global APOSTROPHE_LONG_PRESS_MS
    holdMs := IsSet(APOSTROPHE_LONG_PRESS_MS) ? APOSTROPHE_LONG_PRESS_MS : 240
    HandleLongPressKey("vkDE", holdMs, () => SysUtils.SwitchInputMethod(true))
}

; ==============================================================================
;           【等号 (=) 智能长短按调度：短按输出等号，长按极速切换输入法】
; ==============================================================================

$vkBB::HandleEqualKey()

HandleEqualKey(*) {
    global EQUAL_LONG_PRESS_MS
    holdMs := IsSet(EQUAL_LONG_PRESS_MS) ? EQUAL_LONG_PRESS_MS : 240
    HandleLongPressKey("vkBB", holdMs, () => SysUtils.SwitchInputMethod(true))
}

; ==============================================================================
;           【左方括号 ([) 智能长短按调度：短按输出 [，长按展示提示词面板】
; ==============================================================================

$vkDB::HandleLBracketKey()

HandleLBracketKey(*) {
    global LBRACKET_LONG_PRESS_MS
    holdMs := IsSet(LBRACKET_LONG_PRESS_MS) ? LBRACKET_LONG_PRESS_MS : 240
    HandleLongPressKey("vkDB", holdMs, () => PromptManager.Show())
}

; ==============================================================================
;           【F7 键零延迟专属映射：按下瞬间原子级发送 Alt+;】
; ==============================================================================

$F7:: {
    global g_FloatingGuisActive, g_IsPromptGuiVisible
    if (g_FloatingGuisActive || g_IsPromptGuiVisible) {
        g_FloatingGuisActive := false
        g_IsPromptGuiVisible := false
        if (RadialCluster.gui)
            try RadialCluster.gui.Hide()
        SetTimer(() => RadialCluster.HideAll(), -1)
    }
    SendInput("!;")
}

; ==============================================================================
;           【F8 键长短按智能调度：短按压缩图片(<1M)并启动单图Lens，长按0.45秒批量归档】
; ==============================================================================

$F8:: {
    if !KeyWait("F8", "T0.45") {
        RadialCluster.HideAll()
        TriggerBatchGoogleLens()
        KeyWait("F8", "T3.0")
    } else {
        RadialCluster.HideAll()
        SendEvent("{Blind}{Ctrl Up}{Shift Up}{Alt Up}")
        Sleep(20)
        TriggerGoogleLensPwa()
    }
}

; ==============================================================================
;           【常规功能热键续接 (Alt+' Google Lens PWA / F10 英译英 / F11 翻译替换)】
; ==============================================================================

!'::TriggerGoogleLensPwa()

$F10::
$!+\::TriggerEnglishDictFromClipboard()

$F11::TranslateSelected()

; ==============================================================================
;           【F12 智能调度：单击打开任务管理器 (^+{Esc})，快速4连击运行 start-with-windows.bat】
; ==============================================================================

global g_F12TapCount := 0

$F12::HandleF12Key()

HandleF12Key(*) {
    global g_F12TapCount
    KeyWait("F12", "T2.0")

    g_F12TapCount++

    if (g_F12TapCount >= 4) {
        g_F12TapCount := 0
        SetTimer(ProcessSingleF12, 0)
        RunStartWithWindowsBat()
        return
    }

    SetTimer(ProcessSingleF12, -300)
}

ProcessSingleF12() {
    global g_F12TapCount
    tapCount := g_F12TapCount
    g_F12TapCount := 0

    if (tapCount == 1) {
        Send("^+{Esc}")
    }
}

RunStartWithWindowsBat() {
    global APP_StartWithWindows
    batPath := (IsSet(APP_StartWithWindows) && APP_StartWithWindows != "")
        ? APP_StartWithWindows
        : (A_ScriptDir "\.bat\start-with-windows.bat")

    if !FileExist(batPath) {
        SysUtils.ShowTip("❌ File not found: " . batPath, -2500)
        return
    }

    ; Share the exact same 10-second exclusive lock file with f12_guard.exe
    lockFile := A_Temp "\HotkeyR_StartWithWindows.lock"
    nowTick := DllCall("Kernel32\GetTickCount64", "UInt64")
    acquired := false

    Loop 6 {
        try {
            f := FileOpen(lockFile, "rw -rwd", "UTF-8-RAW")
            try {
                content := Trim(f.Read(), " `t`r`n")
                if (content != "" && IsInteger(content)) {
                    lastTick := Integer(content)
                    if (lastTick > 0 && nowTick >= lastTick && (nowTick - lastTick) < 10000) {
                        return
                    }
                }
                f.Length := 0
                f.Pos := 0
                f.Write(String(nowTick))
                acquired := true
                break
            } finally {
                f.Close()
            }
        } catch {
            Sleep(15)
        }
    }

    if (!acquired)
        return

    SplitPath(batPath, , &workDir)
    SysUtils.ShowTip("🚀 Launching start-with-windows.bat ...", -1500)
    Run('"' batPath '" --locked', workDir)
}

; ==============================================================================
;           【F13 快捷键：启动 Xournal++】
; ==============================================================================

$F13::RunXournalPP()

RunXournalPP(*) {
    global APP_XournalPP
    exePath := (IsSet(APP_XournalPP) && APP_XournalPP != "")
        ? APP_XournalPP
        : "C:\Program Files\Xournal++\bin\xournalpp-wrapper.exe"

    if !FileExist(exePath) {
        SysUtils.ShowTip("❌ 找不到文件: " . exePath, -2000)
        return
    }

    SplitPath(exePath, , &workDir)
    try {
        Run('"' exePath '"', workDir)
    } catch as err {
        SysUtils.ShowTip("❌ 启动 Xournal++ 失败: " . err.Message, -2000)
    }
}

TriggerEnglishDictFromClipboard(*) {
    global PORT_EnglishDict, APP_TranslatorEnPy
    RadialCluster.HideAll()

    clipText := Trim(SysUtils.SafeGetClipboard(), " `t`r`n")
    if (clipText == "") {
        SysUtils.ShowTip("⚠️ 剪贴板中无有效文本", -1500)
        return
    }

    res := HttpHelper.Post("http://127.0.0.1:" . PORT_EnglishDict, clipText)
    if (res != "")
        return

    if (IsSet(APP_TranslatorEnPy) && FileExist(APP_TranslatorEnPy)) {
        SplitPath(APP_TranslatorEnPy,, &workDir)
        pywExe := SysUtils.ResolveValidPythonw(workDir)
        Run('"' pywExe '" "' APP_TranslatorEnPy '"', workDir, "Hide")
        SysUtils.ShowTip("🚀 正在唤醒英英词典后端服务...", -2000)

        Loop 15 {
            Sleep(200)
            retryRes := HttpHelper.Post("http://127.0.0.1:" . PORT_EnglishDict, clipText)
            if (retryRes != "")
                return
        }
    }

    SysUtils.ShowTip("⚠️ 呼叫英英词典失败，请确认 translator-en.py 已运行于端口 " . PORT_EnglishDict, -2500)
}

; ==============================================================================
;           【End 键智能调度：单击单窗跨屏防误触 + 快速4连击双屏所有窗口对调】
; ==============================================================================

global g_EndTapCount := 0
global g_EndIsTextMode := false

$End::HandleEndKey()

HandleEndKey() {
    global g_EndTapCount, g_EndIsTextMode

    isEditing := (A_Cursor = "IBeam" || CaretGetPos(&cx, &cy))
    if isEditing {
        Send("{End}")
        g_EndIsTextMode := true
    }

    g_EndTapCount++

    if (g_EndTapCount >= 4) {
        g_EndTapCount := 0
        g_EndIsTextMode := false
        SetTimer(ProcessSingleEnd, 0) 
        WindowTileManager.SwapMonitors()
        return
    }

    SetTimer(ProcessSingleEnd, -280)
}

ProcessSingleEnd() {
    global g_EndTapCount, g_EndIsTextMode
    tapCount := g_EndTapCount
    wasTextMode := g_EndIsTextMode

    g_EndTapCount := 0
    g_EndIsTextMode := false

    if (wasTextMode)
        return

    if (tapCount == 1) {
        ExecuteSingleEndMove()
    }
}

ExecuteSingleEndMove() {
    if (MonitorGetCount() < 2) {
        SysUtils.ShowTip("ℹ 当前仅有 1 个显示器，无需跨屏移动", -1200)
        return
    }

    actHwnd := WinActive("A")
    if (!actHwnd || !WinExist("ahk_id " . actHwnd))
        return

    class := WinGetClass("ahk_id " . actHwnd)
    if (class == "Progman" || class == "WorkerW" || class == "Shell_TrayWnd" 
     || class == "Shell_SecondaryTrayWnd" || class == "Windows.UI.Core.CoreWindow"
     || InStr(class, "Popup") || class == "XamlExplorerHostIslandWindow") {
        return
    }

    SendEvent("{Blind}{LWin Up}{RWin Up}{Shift Up}{Ctrl Up}{Alt Up}")
    Sleep(20)

    Send("#+{Right}")
    Sleep(120)
    try WinMaximize("ahk_id " . actHwnd)

    SysUtils.ShowTip("➡️ 窗口已移至另一屏幕并最大化", -1200)
}

PgUp:: {
    if (g_IsImageReady || g_IsTextReady || SysUtils.SafeGetClipboard() != "") {
        TriggerUpload()
    } else {
        SysUtils.ShowTip("剪贴板中无有效图片或文本")
    }
}

PgDn:: {
    Send("{Ctrl Up}{Shift Up}{Alt Up}")
    Sleep(20)
    SendInput("^a")
    Sleep(35)
    SendInput("^v")
}

!z:: {
    KeyWait("z", "T2.0")
    SelectAllCopyAndShowIcons()
    SendEvent("{Blind}{LAlt up}{RAlt up}{Alt up}")
}

!x:: {
    KeyWait("x", "T2.0")
    ManualCopyAndShowIcons("^c")
}

; ==============================================================================
;           【Alt + Left / 侧键 Home 短按：鼠标悬停窗口智能感知回退 (杜绝裸发 {Left})】
; ==============================================================================

$!Left::NavigateBackUnderMouse(false)

NavigateBackUnderMouse(fromSideButton := false) {
    global g_HomeCaptureFiredThisHold, g_LastLensCaptureTick
    global g_HomePromptFiredThisHold, g_LastHomePromptTick
    global HOME_COMBO_COOLDOWN_MS

    if (fromSideButton) {
        comboCooldownMs := IsSet(HOME_COMBO_COOLDOWN_MS) ? HOME_COMBO_COOLDOWN_MS : 600
        if IsScreenshotOverlayActive()
            return
        if (GetKeyState("LButton", "P") || GetKeyState("RButton", "P"))
            return
        if (g_HomeCaptureFiredThisHold || (g_LastLensCaptureTick > 0 && (A_TickCount - g_LastLensCaptureTick < comboCooldownMs)))
            return
        if (g_HomePromptFiredThisHold || (g_LastHomePromptTick > 0 && (A_TickCount - g_LastHomePromptTick < comboCooldownMs)))
            return
    }

    MouseGetPos(,, &rawHwnd)
    if !rawHwnd
        return

    hoverWin := DllCall("User32\GetAncestor", "Ptr", rawHwnd, "UInt", 2, "Ptr")
    if (!hoverWin || !WinExist("ahk_id " . hoverWin))
        hoverWin := rawHwnd

    actHwnd := WinActive("A")

    ; 严禁使用 {Blind}{Left}，避免 Alt 提前抬起时退化为向输入框发送向左方向键
    if (actHwnd && actHwnd == hoverWin) {
        SendInput("!{Left}")
        return
    }

    class := ""
    try class := WinGetClass("ahk_id " . hoverWin)
    static ignoreClasses := Map(
        "Progman", true,
        "WorkerW", true,
        "Shell_TrayWnd", true,
        "Shell_SecondaryTrayWnd", true,
        "Windows.UI.Core.CoreWindow", true,
        "XamlExplorerHostIslandWindow", true
    )
    if ignoreClasses.Has(class) {
        if (!fromSideButton)
            SendInput("!{Left}")
        return
    }

    myPID := ProcessExist()
    try {
        if (WinGetPID("ahk_id " . hoverWin) == myPID) {
            if (!fromSideButton)
                SendInput("!{Left}")
            return
        }
    } catch {
        return
    }

    DllCall("User32\PostMessage", "Ptr", hoverWin, "UInt", 0x0319, "Ptr", hoverWin, "Ptr", 0x10000)

    DllCall("User32\SetForegroundWindow", "Ptr", hoverWin)
    try WinActivate("ahk_id " . hoverWin)
}

~*Alt up:: {
    SendEvent("{Blind}{LAlt up}{RAlt up}{Alt up}")
}

#+g:: {
    if (g_IsImageReady || g_IsTextReady || SysUtils.SafeGetClipboard() != "") {
        TriggerUpload()
    }
}

^+y::TriggerYouGlish()

~WheelUp::
~WheelDown::
~Esc:: {
    RadialCluster.HideAll()
}

; ==============================================================================
;            【二、 多击与长按核心引擎注册 (MULTI-TAP)】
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

; ==============================================================================
;           【鼠标右键长按智能感知引擎 (完全避让左键拖拽 / 兼容 PowerToys FancyZones)】
; ==============================================================================

global g_RButtonTapCount := 0
global g_PausedRButtonTapCount := 0
global g_PausedRButtonLastTime := 0

#HotIf (A_IsSuspended || A_IsPaused || g_IsScriptPaused)

#SuspendExempt
~*RButton::HandlePausedRButtonTap()
#SuspendExempt False

#HotIf

#HotIf !(A_IsSuspended || A_IsPaused || g_IsScriptPaused) && !GetKeyState("LButton", "P") && !IsAppsKeySideButtonActive() && !IsHomeSideButtonActive() && !RadialCluster.IsMouseInPanel()

$RButton::HandleRButton()

#HotIf

HandlePausedRButtonTap() {
    global g_PausedRButtonTapCount, g_PausedRButtonLastTime

    now := A_TickCount
    if (g_PausedRButtonLastTime > 0 && (now - g_PausedRButtonLastTime > 450)) {
        g_PausedRButtonTapCount := 0
    }
    g_PausedRButtonLastTime := now
    g_PausedRButtonTapCount++

    if (g_PausedRButtonTapCount >= 3) {
        g_PausedRButtonTapCount := 0
        g_PausedRButtonLastTime := 0
        SetTimer(() => TripleRButtonAction(), -20)
    }
}

HandleRButton() {
    global RBUTTON_LONG_PRESS_MS, g_RButtonTapCount, g_IsScriptPaused
    global g_LastLButtonUpTime, g_LastLButtonHoldDuration

    if (A_IsSuspended || A_IsPaused || g_IsScriptPaused) {
        SendEvent("{Blind}{RButton Down}")
        KeyWait("RButton", "T10.0")
        SendEvent("{Blind}{RButton Up}")
        HandlePausedRButtonTap()
        return
    }

    wasLButtonLongPressed := (IsSet(g_LastLButtonUpTime) && (A_TickCount - g_LastLButtonUpTime < 200)) 
                          && (IsSet(g_LastLButtonHoldDuration) && g_LastLButtonHoldDuration >= 200)

    if GetKeyState("Ctrl", "P") || GetKeyState("Alt", "P") || GetKeyState("Shift", "P") || GetKeyState("LWin", "P") || GetKeyState("RWin", "P") || IsAppsKeySideButtonActive() || IsHomeSideButtonActive()
    || wasLButtonLongPressed {
        SendEvent("{Blind}{RButton Down}")
        KeyWait("RButton", "T10.0")
        SendEvent("{Blind}{RButton Up}")
        return
    }

    if WinActive("ahk_exe Snipaste.exe") || WinActive("ahk_exe PixPin.exe")
    || WinActive("ahk_exe SnippingTool.exe") || WinActive("ahk_exe SnippingToolApp.exe") {
        SendEvent("{Blind}{RButton Down}")
        KeyWait("RButton", "T10.0")
        SendEvent("{Blind}{RButton Up}")
        return
    }

    timeout := IsSet(RBUTTON_LONG_PRESS_MS) ? RBUTTON_LONG_PRESS_MS : 300
    dragThreshold := 8
    startTime := A_TickCount

    oldCoord := A_CoordModeMouse
    CoordMode("Mouse", "Screen")
    MouseGetPos(&x0, &y0)
    CoordMode("Mouse", oldCoord)

    isLongPressTriggered := false

    while GetKeyState("RButton", "P") {
        if GetKeyState("LButton", "P") || GetKeyState("LButton") {
            SendEvent("{Blind}{RButton Down}")
            KeyWait("RButton", "T10.0")
            SendEvent("{Blind}{RButton Up}")
            return
        }

        oldCoord := A_CoordModeMouse
        CoordMode("Mouse", "Screen")
        MouseGetPos(&cx, &cy)
        CoordMode("Mouse", oldCoord)

        dist := Sqrt(((cx - x0) ** 2) + ((cy - y0) ** 2))

        if (dist > dragThreshold) {
            SendEvent("{Blind}{RButton Down}")
            KeyWait("RButton", "T10.0")
            SendEvent("{Blind}{RButton Up}")
            return
        }

        if (A_TickCount - startTime >= timeout) {
            isLongPressTriggered := true
            break
        }

        Sleep(12)
    }

    if (isLongPressTriggered) {
        g_RButtonTapCount := 0
        ManualCopyAndShowIcons("^c")
        KeyWait("RButton", "T3.0")
        return
    }

    HandleRButtonTap(true)
}

HandleRButtonTap(sendClick := true) {
    global g_RButtonTapCount
    static lastTapTime := 0

    now := A_TickCount
    if (lastTapTime > 0 && (now - lastTapTime > 380)) {
        g_RButtonTapCount := 0
    }
    lastTapTime := now
    g_RButtonTapCount++

    if (sendClick) {
        SendEvent("{Blind}{RButton}")
    }

    if (g_RButtonTapCount >= 3) {
        g_RButtonTapCount := 0
        lastTapTime := 0
        SetTimer(ResetRButtonTapCount, 0)
        TripleRButtonAction()
        return
    }

    SetTimer(ResetRButtonTapCount, -380)
}

ResetRButtonTapCount() {
    global g_RButtonTapCount := 0
}

; ==============================================================================
;            【三、 反引号 ( ` ) 复合导航映射层 (PWA已移交 JSON 动态管理)】
; ==============================================================================

` & q::SysUtils.SmartRun(APP_QuickOpenURL)   
` & 1::OpenChromeNewWindow()         
` & 8::SysUtils.SmartRun(APP_Telegram)
` & 9::SysUtils.SmartRun(APP_Restart)
` & 0::SysUtils.SmartRun(APP_Shutdown)
` & n::SysUtils.SmartRun(APP_Ethernet)
` & g::TriggerGoogleOrLensFromClipboard()
` & p::OpenPowerShellSmart()
` & c::SysUtils.SmartRun(APP_CodePackGeneratorVBS)
` & a::SysUtils.SmartRun(APP_Antigravity)
` & k::SysUtils.SmartRun(APP_KokoroVBS)
` & v::OpenExplorerInVSCode()
` & w::SysUtils.SmartRun(APP_WorkBuddy)
` & s::RunCreateShortcut()
` & r::RunXournalPP()
` & b::LaunchCreateBlank()

` & vkBC::LaunchSymbolInput(0)
` & vkBE::LaunchSymbolInput(1)

LaunchSymbolInput(page := 0) {
    global APP_SymbolInputPy
    scriptPath := IsSet(APP_SymbolInputPy) ? APP_SymbolInputPy : (A_ScriptDir "\Z-Modules\symbol-input\symbol_input.py")
    if !FileExist(scriptPath) {
        SysUtils.ShowTip("❌ 未找到符号输入脚本：`n" . scriptPath, -2000)
        return
    }
    SplitPath(scriptPath,, &workDir)
    pywExe := SysUtils.ResolveValidPythonw(workDir)
    Run('"' pywExe '" "' scriptPath '" --page ' . page, workDir, "Hide")
}

` & Left:: {
    MarkArrowPostMoveSuppress()
    WindowTileManager.MoveActiveWindow("Left")
}
` & Right:: {
    MarkArrowPostMoveSuppress()
    WindowTileManager.MoveActiveWindow("Right")
}
` & Up:: {
    MarkArrowPostMoveSuppress()
    WindowTileManager.MoveActiveWindow("Up")
}
` & Down:: {
    MarkArrowPostMoveSuppress()
    WindowTileManager.MoveActiveWindow("Down")
}

` & LButton::WindowTileManager.CycleSlotUnderMouse()
` & RButton::WindowCycle.CloseWindowUnderMouse()
` & F2::WindowCycle.Cycle()                      

; ==============================================================================
;           【鼠标侧键 (AppsKey / Menu) 智能长短按与组合键调度 (硬超时自愈 + 组合锁防误触)】
; ==============================================================================

global g_AppsKeyComboUsed             := false
global g_AppsKeyDownTick              := 0
global g_AppsKeyLastUpTick            := 0
global g_IsAppsKeyHeld                := false
global g_IsAppsKeyTrailingGraceActive := false
global g_AppsKeyTrailingGraceDeadline := 0
global g_LastAppsKeyLButtonFireTick   := 0
global g_LastAppsKeyComboFireTick     := 0
global g_AppsKeyPassthrough           := false

IsAppsKeySideButtonActive() {
    global g_AppsKeyDownTick, g_AppsKeyComboUsed, g_IsAppsKeyHeld
    global g_IsAppsKeyTrailingGraceActive, g_AppsKeyTrailingGraceDeadline
    global g_AppsKeyPassthrough, APPSKEY_MAX_HOLD_MS

    if (g_AppsKeyPassthrough)
        return false

    if (GetKeyState("Shift", "P") || GetKeyState("Ctrl", "P") || GetKeyState("Alt", "P") || GetKeyState("LWin", "P") || GetKeyState("RWin", "P"))
        return false

    maxHoldMs := IsSet(APPSKEY_MAX_HOLD_MS) ? APPSKEY_MAX_HOLD_MS : 3500
    ; 若超过单次最大按住上限，立即自愈复位锁，彻底杜绝普通单击左键被误劫持
    if (g_AppsKeyDownTick > 0 && (A_TickCount - g_AppsKeyDownTick > maxHoldMs)) {
        g_IsAppsKeyHeld                := false
        g_IsAppsKeyTrailingGraceActive := false
        g_AppsKeyDownTick              := 0
        g_AppsKeyComboUsed             := false
        if GetKeyState("AppsKey")
            SendEvent("{Blind}{AppsKey Up}")
        return false
    }

    if (g_IsAppsKeyTrailingGraceActive) {
        if (A_TickCount <= g_AppsKeyTrailingGraceDeadline)
            return true
        g_IsAppsKeyTrailingGraceActive := false
    }

    if (g_IsAppsKeyHeld && GetKeyState("AppsKey", "P"))
        return true

    if GetKeyState("AppsKey", "P")
        return true

    return false
}

#HotIf !(A_IsSuspended || A_IsPaused || g_IsScriptPaused) && IsAppsKeySideButtonActive()

LButton:: {
    global g_AppsKeyComboUsed, g_AppsKeyDownTick, g_IsAppsKeyHeld, g_IsAppsKeyTrailingGraceActive
    global g_LastAppsKeyLButtonFireTick, g_LastAppsKeyComboFireTick
    global g_DragStartX := 0, g_DragStartY := 0, g_DragStartTime := 0, g_DragStartWin := 0
    global APPSKEY_LBUTTON_HOLD_MS, APPSKEY_COMBO_COOLDOWN_MS, APPSKEY_LBUTTON_MIN_CLICK_MS, APPSKEY_MAX_HOLD_MS

    lbtnDownTick := A_TickCount
    maxHoldMs    := IsSet(APPSKEY_MAX_HOLD_MS) ? APPSKEY_MAX_HOLD_MS : 3500

    ; 二次校验侧键状态，仅在非宽容期且侧键已超时卡死时才清理并透传原生左键
    if (!g_IsAppsKeyTrailingGraceActive && !GetKeyState("AppsKey", "P") && GetKeyState("AppsKey") && (g_AppsKeyDownTick > 0) && (lbtnDownTick - g_AppsKeyDownTick >= maxHoldMs)) {
        g_IsAppsKeyHeld    := false
        g_AppsKeyDownTick  := 0
        g_AppsKeyComboUsed := false
        SendEvent("{Blind}{AppsKey Up}")
        SendEvent("{Blind}{LButton Down}")
        KeyWait("LButton", "T10.0")
        SendEvent("{Blind}{LButton Up}")
        return
    }

    ; 立即锁定组合意图并刷新触发时间戳，彻底阻断后续任何路径误判为单独短按打开桌面
    g_AppsKeyComboUsed         := true
    g_LastAppsKeyComboFireTick := lbtnDownTick

    holdMs     := IsSet(APPSKEY_LBUTTON_HOLD_MS) ? APPSKEY_LBUTTON_HOLD_MS : 260
    cooldownMs := IsSet(APPSKEY_COMBO_COOLDOWN_MS) ? APPSKEY_COMBO_COOLDOWN_MS : 450
    minClickMs := IsSet(APPSKEY_LBUTTON_MIN_CLICK_MS) ? APPSKEY_LBUTTON_MIN_CLICK_MS : 20

    if (g_LastAppsKeyLButtonFireTick > 0 && (A_TickCount - g_LastAppsKeyLButtonFireTick < cooldownMs)) {
        KeyWait("LButton", "T0.5")
        g_LastAppsKeyComboFireTick := A_TickCount
        return
    }

    isShortClick := KeyWait("LButton", "T" . (holdMs / 1000.0))
    lbtnDuration := A_TickCount - lbtnDownTick

    if (!isShortClick) {
        g_LastAppsKeyComboFireTick := A_TickCount
        RadialCluster.HideAll()
        WindowListManager.Show()
        KeyWait("LButton", "T10.0")
        g_LastAppsKeyComboFireTick := A_TickCount
    } else {
        if (lbtnDuration < minClickMs)
            return

        nowTick := A_TickCount
        if (g_LastAppsKeyLButtonFireTick > 0 && (nowTick - g_LastAppsKeyLButtonFireTick < cooldownMs))
            return

        g_LastAppsKeyLButtonFireTick := nowTick
        g_LastAppsKeyComboFireTick   := nowTick
        CycleOrMinimizeWindowUnderMouse()
    }
}

RButton:: {
    global g_AppsKeyComboUsed := true
    global g_LastAppsKeyComboFireTick := A_TickCount
    WindowCycle.CloseWindowUnderMouse()
}

#HotIf

*AppsKey Up:: {
    global g_IsAppsKeyHeld, g_AppsKeyLastUpTick, g_AppsKeyPassthrough
    ; 注意：1) 严禁加 ~ 前缀，必须拦截 AppsKey Up 防止 Windows 弹出右键上下文菜单 (Menu)
    ;       2) 严禁在此处清零 g_AppsKeyComboUsed 或 g_AppsKeyDownTick，避免破坏组合键判定
    g_IsAppsKeyHeld     := false
    g_AppsKeyLastUpTick := A_TickCount
    if (g_AppsKeyPassthrough) {
        g_AppsKeyPassthrough := false
        Send("{Blind}{AppsKey Up}")
    }
}

CycleOrMinimizeWindowUnderMouse() {
    global g_FloatingGuisActive
    if (g_FloatingGuisActive)
        RadialCluster.HideAll()

    oldCoord := A_CoordModeMouse
    CoordMode("Mouse", "Screen")
    MouseGetPos(&mX, &mY, &rawHwnd)
    CoordMode("Mouse", oldCoord)

    hoverWin := 0
    if (rawHwnd) {
        hoverWin := DllCall("User32\GetAncestor", "Ptr", rawHwnd, "UInt", 2, "Ptr")
        if (!hoverWin || !WinExist("ahk_id " . hoverWin))
            hoverWin := rawHwnd
    }

    prevCycleTick := WindowTileManager.slotCycleLastTick
    WindowTileManager.CycleSlotUnderMouse(true)

    didSwitch := (WindowTileManager.slotCycleLastTick > 0 && WindowTileManager.slotCycleLastTick != prevCycleTick)
    if (!didSwitch && hoverWin && WinExist("ahk_id " . hoverWin)) {
        if WindowTileManager.IsValidWindowForEvacuate(hoverWin) {
            try {
                if (WinGetMinMax("ahk_id " . hoverWin) != -1) {
                    WinMinimize("ahk_id " . hoverWin)
                    SysUtils.ShowTip("🔽 已最小化当前窗口", 1200)
                }
            } catch {
                SysUtils.ShowTip("❌ 最小化窗口失败", 1200)
            }
        }
    }
}

$*AppsKey::HandleAppsKey()

HandleAppsKey(*) {
    global g_AppsKeyComboUsed, g_AppsKeyDownTick, g_AppsKeyLastUpTick, g_AppsKeyPassthrough
    global g_IsAppsKeyHeld, g_IsAppsKeyTrailingGraceActive, g_AppsKeyTrailingGraceDeadline
    global g_LastAppsKeyLButtonFireTick, g_LastAppsKeyComboFireTick
    global g_DragStartTime, g_LastLButtonUpTime
    global APPSKEY_SHORT_PRESS_MS, APPSKEY_DEBOUNCE_MS, APPSKEY_RELEASE_COOLDOWN_MS, APPSKEY_COMBO_COOLDOWN_MS, APPSKEY_TRAILING_GRACE_MS, APPSKEY_MAX_HOLD_MS
    global g_IsScriptPaused
    static isAppsKeyHeld := false

    if (g_IsScriptPaused || A_IsSuspended || A_IsPaused) {
        g_AppsKeyPassthrough := true
        Send("{Blind}{AppsKey Down}")
        return
    }

    if (GetKeyState("Shift", "P") || GetKeyState("Ctrl", "P") || GetKeyState("Alt", "P") || GetKeyState("LWin", "P") || GetKeyState("RWin", "P")) {
        g_AppsKeyPassthrough := true
        Send("{Blind}{AppsKey Down}")
        return
    }

    maxHoldMs := IsSet(APPSKEY_MAX_HOLD_MS) ? APPSKEY_MAX_HOLD_MS : 3500
    ; 若上次按下因系统焦点切换丢失 Up 事件，超时后主动解除挂起锁
    if (isAppsKeyHeld) {
        if (g_AppsKeyDownTick > 0 && (A_TickCount - g_AppsKeyDownTick > maxHoldMs)) {
            isAppsKeyHeld   := false
            g_IsAppsKeyHeld := false
        } else {
            return
        }
    }

    nowTick           := A_TickCount
    releaseCooldownMs := IsSet(APPSKEY_RELEASE_COOLDOWN_MS) ? APPSKEY_RELEASE_COOLDOWN_MS : 140
    comboCooldownMs   := IsSet(APPSKEY_COMBO_COOLDOWN_MS)   ? APPSKEY_COMBO_COOLDOWN_MS   : 450
    debounceMs        := IsSet(APPSKEY_DEBOUNCE_MS)         ? APPSKEY_DEBOUNCE_MS         : 45
    shortMs           := IsSet(APPSKEY_SHORT_PRESS_MS)      ? APPSKEY_SHORT_PRESS_MS      : 250
    trailingGraceMs   := IsSet(APPSKEY_TRAILING_GRACE_MS)   ? APPSKEY_TRAILING_GRACE_MS   : 60

    ; 1. 松开回弹屏蔽冷却期：防止侧键松开瞬间微动机械回弹二次触发短按打开桌面
    if (g_AppsKeyLastUpTick > 0 && (nowTick - g_AppsKeyLastUpTick < releaseCooldownMs)) {
        return
    }

    isAppsKeyHeld                  := true
    g_IsAppsKeyHeld                := true
    g_IsAppsKeyTrailingGraceActive := false
    g_AppsKeyTrailingGraceDeadline := 0
    g_AppsKeyPassthrough           := false
    g_AppsKeyComboUsed             := false
    g_AppsKeyDownTick              := nowTick

    ; 2. 并发/抢跑左键容错：若左键/右键已先于侧键按下或刚释放，直接标记为组合意图，杜绝误蹭侧键打开桌面
    if (GetKeyState("LButton", "P") || GetKeyState("RButton", "P")
     || (IsSet(g_DragStartTime) && g_DragStartTime > 0 && (nowTick - g_DragStartTime <= 120))
     || (IsSet(g_LastLButtonUpTime) && g_LastLButtonUpTime > 0 && (nowTick - g_LastLButtonUpTime <= 100))) {
        g_AppsKeyComboUsed := true
    }

    ; 3. 刚触发侧键组合操作后的冷却期内，禁止单独触发打开桌面
    if ((g_LastAppsKeyComboFireTick > 0 && (nowTick - g_LastAppsKeyComboFireTick < comboCooldownMs))
     || (g_LastAppsKeyLButtonFireTick > 0 && (nowTick - g_LastAppsKeyLButtonFireTick < comboCooldownMs))) {
        g_AppsKeyComboUsed := true
    }

    try {
        if KeyWait("AppsKey", "T" . (shortMs / 1000.0)) {
            holdDuration := A_TickCount - nowTick

            ; 4. 硬件按下消抖：低于阈值 (45ms) 的瞬时毛刺脉冲视为误蹭抖动忽略
            if (!g_AppsKeyComboUsed && holdDuration >= debounceMs) {
                ; 5. 松开后组合键宽容窗口：兼容快速连按时侧键先于左/右键几毫秒松开的时序竞态
                if (trailingGraceMs > 0) {
                    g_IsAppsKeyTrailingGraceActive := true
                    g_AppsKeyTrailingGraceDeadline := A_TickCount + trailingGraceMs
                    while (A_TickCount < g_AppsKeyTrailingGraceDeadline) {
                        if (g_AppsKeyComboUsed || GetKeyState("LButton", "P") || GetKeyState("RButton", "P") || GetKeyState("AppsKey", "P")) {
                            g_AppsKeyComboUsed := true
                            break
                        }
                        Sleep(10)
                    }
                    g_IsAppsKeyTrailingGraceActive := false
                    g_AppsKeyTrailingGraceDeadline := 0
                }

                ; 最终双重门控校验：无组合操作且未处于组合冷却期才执行打开桌面
                if (!g_AppsKeyComboUsed
                 && (g_LastAppsKeyComboFireTick == 0 || (A_TickCount - g_LastAppsKeyComboFireTick >= comboCooldownMs))
                 && (g_LastAppsKeyLButtonFireTick == 0 || (A_TickCount - g_LastAppsKeyLButtonFireTick >= comboCooldownMs))) {
                    OpenDesktopFolderTop()
                }
            }
        } else {
            ; 带硬超时上限等待松开，彻底杜绝无限挂起
            remainingMaxMs := Max(200, maxHoldMs - shortMs)
            KeyWait("AppsKey", "T" . (remainingMaxMs / 1000.0))
        }
    } finally {
        isAppsKeyHeld                  := false
        g_IsAppsKeyHeld                := false
        g_IsAppsKeyTrailingGraceActive := false
        g_AppsKeyTrailingGraceDeadline := 0
        g_AppsKeyDownTick              := 0
        g_AppsKeyComboUsed             := false
        g_AppsKeyLastUpTick            := A_TickCount
    }
}

; ==============================================================================
;           【鼠标侧键 (Home) 智能长短按与组合键调度 (硬超时自愈 + 组合冷却防误触)】
; ==============================================================================

global g_HomeKeyComboUsed          := false
global g_HomeCaptureFiredThisHold  := false
global g_LastLensCaptureTick       := 0
global g_HomePromptFiredThisHold   := false
global g_LastHomePromptTick        := 0
global g_LastHomeDownTick          := 0
global g_LastHomeUpTick            := 0
global g_IsHomeKeyHeld             := false
global g_IsHomeTrailingGraceActive := false

IsScreenshotOverlayActive() {
    return WinActive("ahk_exe Snipaste.exe")
        || WinActive("ahk_exe PixPin.exe")
        || WinActive("ahk_exe SnippingTool.exe")
        || WinActive("ahk_exe SnippingToolApp.exe")
        || WinActive("ahk_exe ScreenClippingHost.exe")
}

IsHomeSideButtonActive() {
    global g_LastHomeDownTick, g_IsHomeKeyHeld, g_IsHomeTrailingGraceActive, HOME_MAX_HOLD_MS
    maxHoldMs := IsSet(HOME_MAX_HOLD_MS) ? HOME_MAX_HOLD_MS : 3500

    if (g_LastHomeDownTick > 0 && (A_TickCount - g_LastHomeDownTick > maxHoldMs)) {
        g_IsHomeKeyHeld             := false
        g_IsHomeTrailingGraceActive := false
        g_LastHomeDownTick          := 0
        if GetKeyState("Home")
            SendEvent("{Blind}{Home Up}")
        return false
    }

    if (g_IsHomeTrailingGraceActive)
        return true
    if (g_IsHomeKeyHeld && GetKeyState("Home", "P"))
        return true
    if GetKeyState("Home", "P")
        return true
    return false
}

#HotIf !(A_IsSuspended || A_IsPaused || g_IsScriptPaused) && IsHomeSideButtonActive() && !IsScreenshotOverlayActive()

LButton:: {
    global g_HomeKeyComboUsed, g_HomeCaptureFiredThisHold, g_LastLensCaptureTick, g_LastHomeDownTick
    global g_DragStartX := 0, g_DragStartY := 0, g_DragStartTime := 0, g_DragStartWin := 0
    global HOME_LBUTTON_HOLD_MS, HOME_LENS_TOGGLE_TIP_MS, HOME_MAX_HOLD_MS

    maxHoldMs := IsSet(HOME_MAX_HOLD_MS) ? HOME_MAX_HOLD_MS : 3500
    if (!GetKeyState("Home", "P") && GetKeyState("Home") && (g_LastHomeDownTick > 0) && (A_TickCount - g_LastHomeDownTick >= maxHoldMs)) {
        g_LastHomeDownTick := 0
        SendEvent("{Blind}{Home Up}")
        SendEvent("{Blind}{LButton Down}")
        KeyWait("LButton", "T10.0")
        SendEvent("{Blind}{LButton Up}")
        return
    }

    g_HomeKeyComboUsed := true

    if (g_HomeCaptureFiredThisHold || (A_TickCount - g_LastLensCaptureTick < 900)) {
        KeyWait("LButton", "T0.5")
        return
    }

    holdMs := IsSet(HOME_LBUTTON_HOLD_MS) ? HOME_LBUTTON_HOLD_MS : 1150
    isShortClick := KeyWait("LButton", "T" . (holdMs / 1000.0))
    if (!isShortClick) {
        if (!g_HomeCaptureFiredThisHold) {
            g_HomeCaptureFiredThisHold := true
            g_LastLensCaptureTick := A_TickCount
            tipDur := IsSet(HOME_LENS_TOGGLE_TIP_MS) ? HOME_LENS_TOGGLE_TIP_MS : 750
            SetTimer(() => (
                SysUtils.SetNextTipOverride(tipDur, true),
                ToggleGoogleLensPauseMode()
            ), -1)
        }
        KeyWait("LButton", "T10.0")
        g_LastLensCaptureTick := A_TickCount
        return
    }

    if (g_HomeCaptureFiredThisHold || (A_TickCount - g_LastLensCaptureTick < 900))
        return

    g_HomeCaptureFiredThisHold := true
    g_LastLensCaptureTick := A_TickCount

    SetTimer(() => TriggerGoogleLensCapture(), -1)
}

RButton:: {
    global g_HomeKeyComboUsed, g_HomePromptFiredThisHold, g_LastHomePromptTick, g_LastHomeDownTick
    global g_DragStartX := 0, g_DragStartY := 0, g_DragStartTime := 0, g_RButtonTapCount := 0
    global HOME_MAX_HOLD_MS

    maxHoldMs := IsSet(HOME_MAX_HOLD_MS) ? HOME_MAX_HOLD_MS : 3500
    if (!GetKeyState("Home", "P") && GetKeyState("Home") && (g_LastHomeDownTick > 0) && (A_TickCount - g_LastHomeDownTick >= maxHoldMs)) {
        g_LastHomeDownTick := 0
        SendEvent("{Blind}{Home Up}")
        SendEvent("{Blind}{RButton Down}")
        KeyWait("RButton", "T10.0")
        SendEvent("{Blind}{RButton Up}")
        return
    }

    g_HomeKeyComboUsed := true

    if (g_HomePromptFiredThisHold || (A_TickCount - g_LastHomePromptTick < 500)) {
        KeyWait("RButton", "T0.5")
        return
    }

    isShortClick := KeyWait("RButton", "T0.35")
    if (!isShortClick) {
        KeyWait("RButton", "T10.0")
        return
    }

    if (g_HomePromptFiredThisHold || (A_TickCount - g_LastHomePromptTick < 500))
        return

    g_HomePromptFiredThisHold := true
    g_LastHomePromptTick := A_TickCount

    SetTimer(() => PromptManager.Show(), -1)
}

#HotIf

~*Home Up:: {
    global g_HomeCaptureFiredThisHold := false
    global g_HomePromptFiredThisHold  := false
    global g_IsHomeKeyHeld            := false
    global g_LastHomeDownTick         := 0
    global g_LastHomeUpTick           := A_TickCount
}

$Home::HandleHomeKey()

HandleHomeKey(*) {
    global g_HomeKeyComboUsed, g_HomeCaptureFiredThisHold, g_HomePromptFiredThisHold
    global g_LastHomeDownTick, g_LastHomeUpTick, g_IsHomeKeyHeld, g_IsHomeTrailingGraceActive
    global g_LastLensCaptureTick, g_LastHomePromptTick
    global g_DragStartTime, g_LastLButtonUpTime
    global HOME_SHORT_PRESS_MS, HOME_DEBOUNCE_MS, HOME_RELEASE_COOLDOWN_MS, HOME_COMBO_COOLDOWN_MS, HOME_TRAILING_GRACE_MS, HOME_MAX_HOLD_MS
    global g_IsScriptPaused
    static isHomeKeyHeld := false

    if (g_IsScriptPaused || A_IsSuspended || A_IsPaused) {
        Send("{Blind}{Home}")
        return
    }

    if (GetKeyState("Shift", "P") || GetKeyState("Ctrl", "P") || GetKeyState("Alt", "P") || GetKeyState("LWin", "P") || GetKeyState("RWin", "P")) {
        Send("{Blind}{Home}")
        return
    }

    maxHoldMs := IsSet(HOME_MAX_HOLD_MS) ? HOME_MAX_HOLD_MS : 3500
    if (isHomeKeyHeld) {
        if (g_LastHomeDownTick > 0 && (A_TickCount - g_LastHomeDownTick > maxHoldMs)) {
            isHomeKeyHeld   := false
            g_IsHomeKeyHeld := false
        } else {
            return
        }
    }

    nowTick := A_TickCount
    releaseCooldownMs := IsSet(HOME_RELEASE_COOLDOWN_MS) ? HOME_RELEASE_COOLDOWN_MS : 140
    comboCooldownMs   := IsSet(HOME_COMBO_COOLDOWN_MS)   ? HOME_COMBO_COOLDOWN_MS   : 600
    debounceMs        := IsSet(HOME_DEBOUNCE_MS)         ? HOME_DEBOUNCE_MS         : 55
    shortMs           := IsSet(HOME_SHORT_PRESS_MS)      ? HOME_SHORT_PRESS_MS      : 250
    trailingGraceMs   := IsSet(HOME_TRAILING_GRACE_MS)   ? HOME_TRAILING_GRACE_MS   : 50

    ; 1. 松开回弹屏蔽冷却期：防止侧键松开瞬间微动机械回弹二次触发短按回退
    if (g_LastHomeUpTick > 0 && (nowTick - g_LastHomeUpTick < releaseCooldownMs)) {
        return
    }

    isHomeKeyHeld               := true
    g_IsHomeKeyHeld             := true
    g_IsHomeTrailingGraceActive := false
    g_HomeKeyComboUsed          := false
    g_HomeCaptureFiredThisHold  := false
    g_HomePromptFiredThisHold   := false
    g_LastHomeDownTick          := nowTick

    ; 2. 并发/抢跑左键容错：若左键已先于侧键几毫秒按下或刚释放，直接标记为组合意图，杜绝误触回退
    if (GetKeyState("LButton", "P") || GetKeyState("RButton", "P")
     || (IsSet(g_DragStartTime) && g_DragStartTime > 0 && (nowTick - g_DragStartTime <= 120))
     || (IsSet(g_LastLButtonUpTime) && g_LastLButtonUpTime > 0 && (nowTick - g_LastLButtonUpTime <= 100))) {
        g_HomeKeyComboUsed := true
    }

    ; 3. 刚触发截图或提示词面板后的冷却期内，禁止单独触发浏览器回退
    if ((g_LastLensCaptureTick > 0 && (nowTick - g_LastLensCaptureTick < comboCooldownMs))
     || (g_LastHomePromptTick > 0 && (nowTick - g_LastHomePromptTick < comboCooldownMs))) {
        g_HomeKeyComboUsed := true
    }

    try {
        if KeyWait("Home", "T" . (shortMs / 1000.0)) {
            holdDuration := A_TickCount - nowTick

            ; 4. 硬件按下消抖：低于阈值 (55ms) 的瞬时毛刺脉冲视为抖动忽略
            if (!g_HomeKeyComboUsed && holdDuration >= debounceMs) {
                ; 5. 松开后组合键宽容窗口：兼容快速连按时侧键先于左/右键几毫秒松开的时序竞态
                if (trailingGraceMs > 0) {
                    g_IsHomeTrailingGraceActive := true
                    graceDeadline := A_TickCount + trailingGraceMs
                    while (A_TickCount < graceDeadline) {
                        if (g_HomeKeyComboUsed || GetKeyState("LButton", "P") || GetKeyState("RButton", "P") || GetKeyState("Home", "P")) {
                            g_HomeKeyComboUsed := true
                            break
                        }
                        Sleep(10)
                    }
                    g_IsHomeTrailingGraceActive := false
                }

                if (!g_HomeKeyComboUsed) {
                    NavigateBackUnderMouse(true)
                }
            }
        } else {
            remainingMaxMs := Max(200, maxHoldMs - shortMs)
            KeyWait("Home", "T" . (remainingMaxMs / 1000.0))
        }
    } finally {
        isHomeKeyHeld               := false
        g_IsHomeKeyHeld             := false
        g_IsHomeTrailingGraceActive := false
        g_HomeCaptureFiredThisHold  := false
        g_HomePromptFiredThisHold   := false
        g_LastHomeDownTick          := 0
        g_LastHomeUpTick            := A_TickCount
    }
}

global g_BacktickTapCount := 0

`::HandleBacktickTap()
+`::SendText("~")

HandleBacktickTap() {
    global g_BacktickTapCount
    g_BacktickTapCount++

    if (g_BacktickTapCount >= 8) {
        g_BacktickTapCount := 0
        SetTimer(ResetBacktickTapCount, 0)
        Send("{Backspace 7}")
        LaunchPWAManager()
        return
    }

    SendText("``")
    SetTimer(ResetBacktickTapCount, -350)
}

ResetBacktickTapCount() {
    global g_BacktickTapCount := 0
}

; ==============================================================================
;            【四、 反斜杠 ( \ ) 开发者指令映射层】
; ==============================================================================

\ & a::SysUtils.SmartRun(APP_RerunAnki)
\ & b::SysUtils.SmartRun(APP_BatLauncherBuilderVBS)
\ & v::SysUtils.SmartRun(APP_VbsLauncherBuilderVBS)
\ & p::SysUtils.SmartRun(APP_KillPython)
\ & t::CopyScriptToClipboard()
\ & c::LaunchDeveloperTemplateSelector()
\ & m::SysUtils.SmartRun(APP_Obsidian)
\ & g:: {
    if (g_IsImageReady || g_IsTextReady || SysUtils.SafeGetClipboard() != "") {
        TriggerUpload()
    } else {
        SysUtils.ShowTip("剪贴板中无有效图片或文本")
    }
}
\ & f::OpenFirefoxNewWindow()
\ & e::OpenEdgeNewWindow()
\ & s::SysUtils.SmartRun(APP_StartupQuickAdd)
\ & RButton::WindowTileManager.CycleAllSlotsClockwise()

TriggerPauseScript(*) {
    PauseScript()
}

PauseScript() {
    global g_IsScriptPaused, g_PausedRButtonTapCount, g_PausedRButtonLastTime, g_RButtonTapCount
    RadialCluster.HideAll()
    g_IsScriptPaused := true
    g_PausedRButtonTapCount := 0
    g_PausedRButtonLastTime := 0
    g_RButtonTapCount := 0
    Suspend(true)
    A_IconTip := "Hotkey-R (已暂停 - 右键快速三击恢复)"
    SysUtils.ShowTip("⏸️ 脚本已暂停", -1500)
}

ResumeScript() {
    global g_IsScriptPaused, g_PausedRButtonTapCount, g_PausedRButtonLastTime, g_RButtonTapCount
    g_IsScriptPaused := false
    g_PausedRButtonTapCount := 0
    g_PausedRButtonLastTime := 0
    g_RButtonTapCount := 0
    if (A_IsPaused) {
        Pause(false)
    }
    Suspend(false)
    A_IconTip := "Hotkey-R - 点击打开工具集群"
    SysUtils.ShowTip("▶️ 脚本已启用", -1500)
}

#SuspendExempt

\ & 0::ToggleScriptStatus()

ToggleScriptStatus() {
    global g_IsScriptPaused
    if (A_IsSuspended || A_IsPaused || g_IsScriptPaused) {
        ResumeScript()
    } else {
        PauseScript()
    }
}

\ & Delete:: {
    DetectHiddenWindows true 
    ahkList := WinGetList("ahk_class AutoHotkey")
    
    for hwnd in ahkList {
        if (hwnd != A_ScriptHwnd) {
            try WinClose("ahk_id " hwnd)
        }
    }
    ExitApp() 
}

#SuspendExempt False

global g_BackslashTapCount := 0

\::HandleBackslashTap()
+\::SendText("|")

HandleBackslashTap() {
    global g_BackslashTapCount
    g_BackslashTapCount++

    if (g_BackslashTapCount >= 8) {
        g_BackslashTapCount := 0
        SetTimer(ResetBackslashTapCount, 0)
        Send("{Backspace 7}")
        LaunchPWAManager()
        return
    }

    SendText("\")
    SetTimer(ResetBackslashTapCount, -350)
}

ResetBackslashTapCount() {
    global g_BackslashTapCount := 0
}

; ==============================================================================
;            【五、 代码编辑器保存语法自检与热重载 (CTRL+S)】
; ==============================================================================

#HotIf IsScriptEditorActive()
~^s:: {
    HandleEditorSave()
}
#HotIf

IsScriptEditorActive() {
    if !WinActive("A")
        return false
    try {
        title := WinGetTitle("A")
        process := WinGetProcessName("A")
    } catch {
        return false
    }
    
    if (title == "")
        return false

    static editorPattern := "i)^(notepad|notepad\+\+|code|cursor|windsurf|sublime_text|scite|codium|zed|fleet|atom|hbuilderx|devenv|pycharm.*|idea.*|webstorm.*|clion.*|rider.*)\.exe$"
    if !RegExMatch(process, editorPattern)
        return false

    scriptBaseName := RegExReplace(A_ScriptName, "\.[^.]+$", "")
    isAhk := InStr(title, ".ahk") || InStr(title, A_ScriptName) || InStr(title, scriptBaseName)
    isPy  := InStr(title, ".py")

    return isAhk || isPy
}

HandleEditorSave() {
    Sleep(250)
    if !WinActive("A")
        return

    try {
        title := WinGetTitle("A")
    } catch {
        return
    }

    scriptBaseName := RegExReplace(A_ScriptName, "\.[^.]+$", "")
    isAhk := InStr(title, ".ahk") || InStr(title, A_ScriptName) || InStr(title, scriptBaseName)
    isPy  := InStr(title, ".py")

    if (isAhk) {
        AutoReloadScript()
    } else if (isPy) {
        AutoReloadPythonScript(title)
    }
}

AutoReloadScript() {
    exe := SysUtils.GetAhkExe()
    validateCmd := '"' exe '" /validate /ErrorStdOut "' A_ScriptFullPath '"'

    exitCode := 0
    errDetail := ""
    try {
        shell := ComObject("WScript.Shell")
        exec := shell.Exec(validateCmd)
        while (exec.Status == 0) {
            Sleep(15)
        }
        exitCode := exec.ExitCode
        errDetail := Trim(exec.StdErr.ReadAll(), " `t`r`n")
    } catch {
        try {
            exitCode := RunWait(validateCmd, , "Hide")
        } catch {
            exitCode := -1
        }
    }

    if (exitCode != 0) {
        msg := "⚠️ AHK 脚本语法检测未通过，取消自动重载以防止崩溃！"
        if (errDetail != "")
            msg .= "`n" . errDetail
        else
            msg .= "`n请检查刚刚修改的代码语法后再次保存。"
        SysUtils.ShowReloadFailedGui(msg)
        return
    }

    try {
        FileOpen(PATH_ReloadFlag, "w").Write("1")
    }

    Reload()
}

AutoReloadPythonScript(activeTitle) {
    targetPyName := ""
    if RegExMatch(activeTitle, "i)([a-zA-Z0-9_\-\.]+\.py)", &mName) {
        targetPyName := mName[1]
    }

    targetPyPath := ResolvePythonScriptPath(targetPyName, activeTitle)
    if (targetPyPath == "" || !FileExist(targetPyPath)) {
        if InStr(activeTitle, "lens_server") {
            targetPyPath := APP_GoogleLensServerPy
            targetPyName := "lens_server.py"
        } else if InStr(activeTitle, "notification_server") {
            targetPyPath := APP_NotificationServerPy
            targetPyName := "notification_server.py"
        } else if InStr(activeTitle, "window_list_server") {
            targetPyPath := APP_WindowListServerPy
            targetPyName := "window_list_server.py"
        } else if InStr(activeTitle, "pinned_cluster_server") {
            targetPyPath := APP_PinnedClusterServerPy
            targetPyName := "pinned_cluster_server.py"
        } else if InStr(activeTitle, "prompt_server") {
            targetPyPath := APP_PromptServerPy
            targetPyName := "prompt_server.py"
        } else if InStr(activeTitle, "bat_launcher_builder") {
            targetPyPath := APP_BatLauncherBuilderPy
            targetPyName := "bat_launcher_builder.py"
        } else if InStr(activeTitle, "vbs_launcher_builder") {
            targetPyPath := APP_VbsLauncherBuilderPy
            targetPyName := "vbs_launcher_builder.py"
        } else if InStr(activeTitle, "code-pack-script-generator") {
            targetPyPath := APP_CodePackGeneratorPy
            targetPyName := "code-pack-script-generator.py"
        } else if InStr(activeTitle, "codes_pack") {
            targetPyPath := APP_CodePacker
            targetPyName := "codes_pack.py"
        }
    }

    if (targetPyPath != "" && FileExist(targetPyPath)) {
        SplitPath(targetPyPath, &pyFileName, &pyDir)
        pyExe := ResolvePythonInterpreter(pyDir)

        checkCmd := '"' pyExe '" -m py_compile "' targetPyPath '"'
        exitCode := 0
        try {
            exitCode := RunWait(checkCmd, pyDir, "Hide")
        } catch {
            exitCode := -1
        }

        if (exitCode != 0) {
            SysUtils.ShowReloadFailedGui("⚠️ Python 语法检测未通过，取消热重载！`n文件：" . pyFileName . "`n请检查刚刚修改的 Python 代码语法后重新保存。")
            return
        }

        if (pyFileName = "notification_server.py") {
            RestartPythonProcessByScript(pyFileName, targetPyPath, pyDir)
            Sleep(250)
            SysUtils.ShowTip("🔔 " . pyFileName . " 语法检测通过！`n独立通知中心已自动热重载完成。", -2200)
        } else if (pyFileName = "window_list_server.py") {
            RestartPythonProcessByScript(pyFileName, targetPyPath, pyDir)
            Sleep(250)
            SysUtils.ShowTip("🪟 " . pyFileName . " 语法检测通过！`n桌面窗口列表服务已自动热重载完成。", -2200)
        } else if (pyFileName = "pinned_cluster_server.py") {
            RestartPythonProcessByScript(pyFileName, targetPyPath, pyDir)
            Sleep(250)
            SysUtils.ShowTip("📌 " . pyFileName . " 语法检测通过！`n固定悬浮图标服务已自动热重载完成。", -2200)
        } else if (pyFileName = "prompt_server.py") {
            RestartPythonProcessByScript(pyFileName, targetPyPath, pyDir)
            Sleep(250)
            SysUtils.ShowTip("📝 " . pyFileName . " 语法检测通过！`n提示词管理服务已自动热重载完成。", -2200)
        } else if (pyFileName = "lens_server.py") {
            RestartLensServerProcess()
            SysUtils.ShowTip("🐍 " . pyFileName . " 语法检测通过！`nGoogle Lens 后台服务已自动热重载完成。", -2500)
        } else if (pyFileName = "translator-en.py") {
            RestartPythonProcessByScript(pyFileName, targetPyPath, pyDir)
            Sleep(250)
            SysUtils.ShowTip("🐍 " . pyFileName . " 语法检测通过！`n英英词典服务后台已自动热重载完成。", -2500)
        } else if (pyFileName = "translator-cn.py") {
            RestartPythonProcessByScript(pyFileName, targetPyPath, pyDir)
            Sleep(250)
            SysUtils.ShowTip("🐍 " . pyFileName . " 语法检测通过！`n中英翻译服务后台已自动热重载完成。", -2500)
        } else if (pyFileName = "replace.py") {
            RestartPythonProcessByScript(pyFileName, targetPyPath, pyDir)
            Sleep(250)
            SysUtils.ShowTip("🐍 " . pyFileName . " 语法检测通过！`n划词替换翻译服务已自动热重载完成。", -2500)
        } else {
            reloaded := RestartPythonProcessByScript(pyFileName, targetPyPath, pyDir, false)
            if reloaded {
                SysUtils.ShowTip("🐍 " . pyFileName . " 语法检测通过并已自动热重启！", -2200)
            } else {
                SysUtils.ShowTip("✅ " . pyFileName . " 语法检测通过，代码保存成功！", -1800)
            }
        }
    } else {
        SysUtils.ShowTip("✅ Python 代码已保存", -1500)
    }
}

ResolvePythonScriptPath(pyName, fullTitle) {
    if RegExMatch(fullTitle, 'i)([a-zA-Z]:\\[^:*?"<>|\r\n]+\.py)', &mPath) {
        if FileExist(mPath[1])
            return mPath[1]
    }

    if (pyName == "")
        return ""

    global APP_GoogleLensServerPy, APP_NotificationServerPy, APP_WindowListServerPy, APP_PinnedClusterServerPy, APP_PromptServerPy, APP_PWAManagerPy, APP_LauncherManagerPy, APP_BatLauncherBuilderPy, APP_VbsLauncherBuilderPy
    global APP_TranslatorEnPy, APP_TranslatorCnPy, APP_TranslateReplacePy, APP_CodePacker, APP_CodePackGeneratorPy, APP_CreateBlank, APP_CreateShortcut, APP_CopyTemplate, APP_AssetsGalleryMd, APP_SymbolInputPy

    knownPaths := [
        IsSet(APP_NotificationServerPy) ? APP_NotificationServerPy : "",
        A_ScriptDir "\Z-Modules\notification_server.py",
        IsSet(APP_WindowListServerPy) ? APP_WindowListServerPy : "",
        A_ScriptDir "\Z-Modules\window_list_server.py",
        IsSet(APP_PinnedClusterServerPy) ? APP_PinnedClusterServerPy : "",
        A_ScriptDir "\Z-Modules\pinned_cluster_server.py",
        IsSet(APP_PromptServerPy) ? APP_PromptServerPy : "",
        A_ScriptDir "\Z-Python\AI\prompt-manager\prompt_server.py",
        IsSet(APP_BatLauncherBuilderPy) ? APP_BatLauncherBuilderPy : "",
        A_ScriptDir "\Z-Python\launcher\bat_launcher_builder\bat_launcher_builder.py",
        IsSet(APP_VbsLauncherBuilderPy) ? APP_VbsLauncherBuilderPy : "",
        A_ScriptDir "\Z-Python\launcher\vbs_launcher_builder\vbs_launcher_builder.py",
        IsSet(APP_GoogleLensServerPy) ? APP_GoogleLensServerPy : "",
        A_ScriptDir "\English-Learning\image\Google-lens\lens_server.py",
        IsSet(APP_TranslatorEnPy) ? APP_TranslatorEnPy : "",
        IsSet(APP_TranslatorCnPy) ? APP_TranslatorCnPy : "",
        IsSet(APP_TranslateReplacePy) ? APP_TranslateReplacePy : "",
        IsSet(APP_PWAManagerPy) ? APP_PWAManagerPy : "",
        IsSet(APP_LauncherManagerPy) ? APP_LauncherManagerPy : "",
        IsSet(APP_SymbolInputPy) ? APP_SymbolInputPy : "",
        A_ScriptDir "\Z-Modules\symbol-input\symbol_input.py",
        A_ScriptDir "\Z-Modules\icon_layout\icon_layout.py",
        IsSet(APP_AssetsGalleryMd) ? APP_AssetsGalleryMd : "",
        IsSet(APP_CodePacker) ? APP_CodePacker : "",
        A_ScriptDir "\Z-Python\codes\codes_pack\codes_pack.py",
        IsSet(APP_CodePackGeneratorPy) ? APP_CodePackGeneratorPy : "",
        A_ScriptDir "\Z-Python\codes\code-pack-script-generator\code-pack-script-generator.py",
        IsSet(APP_CreateBlank) ? APP_CreateBlank : "",
        A_ScriptDir "\Z-Python\project-create\create_new_blank\create_blank.py",
        IsSet(APP_CreateShortcut) ? APP_CreateShortcut : "",
        A_ScriptDir "\Z-Python\project-create\create_shortcuts\make_shortcuts.py",
        IsSet(APP_CopyTemplate) ? APP_CopyTemplate : "",
        A_ScriptDir "\Z-Python\project-create\copy-developer-template\copy_template.py"
    ]

    for p in knownPaths {
        if (p != "" && InStr(p, pyName) && FileExist(p))
            return p
    }

    Loop Files, A_ScriptDir "\" pyName, "R" {
        return A_LoopFileFullPath
    }

    return ""
}

ResolvePythonInterpreter(workDir) {
    candidates := [
        workDir "\venv\Scripts\python.exe",
        A_ScriptDir "\venv\Scripts\python.exe",
        A_ScriptDir "\.venv\Scripts\python.exe"
    ]
    for p in candidates {
        if FileExist(p)
            return p
    }

    Loop Files, EnvGet("LOCALAPPDATA") "\Programs\Python\Python*\python.exe", "D" {
        if FileExist(A_LoopFileFullPath)
            return A_LoopFileFullPath
    }
    Loop Files, A_ProgramFiles "\Python*\python.exe", "D" {
        if FileExist(A_LoopFileFullPath)
            return A_LoopFileFullPath
    }
    return "python.exe"
}

RestartPythonProcessByScript(scriptName, scriptPath, workDir, restartIfNotFound := true) {
    psKill := "Get-CimInstance Win32_Process | Where-Object { $_.CommandLine -like '*" . scriptName . "*' } | ForEach-Object { Stop-Process -Id $_.ProcessId -Force -ErrorAction SilentlyContinue }"
    try RunWait('powershell.exe -NoProfile -WindowStyle Hidden -Command "' . psKill . '"', , "Hide")
    Sleep(120)

    if (restartIfNotFound) {
        pywExe := SysUtils.ResolveValidPythonw(workDir)
        try Run('"' pywExe '" "' scriptPath '"', workDir, "Hide")
        return true
    }
    return false
}
````

---

### 18. `Z-Modules\LauncherManager.ahk`

* **文件名**：`LauncherManager.ahk`
* **相对路径**：`Z-Modules\LauncherManager.ahk`
* **绝对路径**：`C:\Users\raymond\Desktop\Hotkey-R\Z-Modules\LauncherManager.ahk`
* **文件类型**：AutoHotkey 脚本 (`.ahk`)
* **代码行数**：192 行

````autohotkey
#Requires AutoHotkey v2.0
; ==============================================================================
; 文件: Z-Modules\LauncherManager.ahk
; 说明: 程序与文件夹自定义快捷键动态挂载引擎 (支持动态路径占位符与环境变量展开)
; ==============================================================================

class LauncherManager {
    static registeredHotkeys := []

    ; --- 启动时初始化并挂载所有已启用的自定义快捷键 ---
    static Init() {
        global PATH_LauncherConfigs
        configs := this.LoadConfigs(PATH_LauncherConfigs)
        this.RegisterAll(configs)
    }

    ; --- 动态展开 ${PROJECT_ROOT} / ${DESKTOP} /${LOCALAPPDATA} 及 %ENV% 路径变量 ---
    static ExpandPathVars(rawPath) {
        res := Trim(String(rawPath), " `t`r`n")
        if (res == "")
            return ""

        tokens := Map(
            "${PROJECT_ROOT}",      A_ScriptDir,
            "${DESKTOP}",           A_Desktop,
            "${USERPROFILE}",       EnvGet("USERPROFILE"),
            "${LOCALAPPDATA}",      EnvGet("LOCALAPPDATA"),
            "${APPDATA}",           EnvGet("APPDATA"),
            "${PROGRAMDATA}",       EnvGet("ProgramData"),
            "${PROGRAMFILES}",      A_ProgramFiles,
            "${PROGRAMFILES(X86)}", EnvGet("ProgramFiles(x86)"),
            "${WINDIR}",            A_WinDir
        )

        for token, val in tokens {
            if (val != "" && InStr(res, token)) {
                res := StrReplace(res, token, val)
            }
        }

        ; 兼容标准 Windows %VAR% 环境变量写法
        pos := 1
        while RegExMatch(res, "%([A-Za-z0-9_()-]+)%", &m, pos) {
            envVal := EnvGet(m[1])
            if (envVal != "") {
                res := StrReplace(res, m[0], envVal)
                pos := 1
            } else {
                pos := m.Pos + m.Len
            }
        }

        return res
    }

    ; --- 读取并解析 launcher_configs.json ---
    static LoadConfigs(cfgPath) {
        configs := []
        if !FileExist(cfgPath)
            return configs

        content := ""
        try content := FileRead(cfgPath, "UTF-8")
        if (content == "")
            return configs

        ; 1. 优先使用 Windows htmlfile COM 原生 JSON.parse
        try {
            html := ComObject("htmlfile")
            html.write("<meta http-equiv='X-UA-Compatible' content='IE=edge'>")
            jsObj := html.parentWindow.JSON.parse(content)
            len := jsObj.length
            Loop len {
                item := jsObj[A_Index - 1]
                name := String(item.name)
                prefix := String(item.prefix)
                key := String(item.key)
                type := String(item.type)
                target := this.ExpandPathVars(String(item.target))
                enabled := (item.enabled == true)

                if (prefix != "" && key != "" && target != "") {
                    configs.Push({
                        name: name,
                        prefix: prefix,
                        key: key,
                        type: type,
                        target: target,
                        enabled: enabled
                    })
                }
            }
            if (configs.Length > 0)
                return configs
        }

        ; 2. 兜底回退：正则健壮容错解析器
        return this.ParseJsonFallback(content)
    }

    ; --- 正则容错解析 ---
    static ParseJsonFallback(content) {
        configs := []
        pos := 1
        while RegExMatch(content, 's)\{([^{}]+)\}', &blockMatch, pos) {
            block := blockMatch[1]
            pos := blockMatch.Pos + blockMatch.Len

            name := "", prefix := "", key := "", type := "folder", target := "", enabled := true
            if RegExMatch(block, '"name"\s*:\s*"([^"]+)"', &m)
                name := m[1]
            if RegExMatch(block, '"prefix"\s*:\s*"([^"]+)"', &m)
                prefix := StrReplace(m[1], "\\", "\")
            if RegExMatch(block, '"key"\s*:\s*"([^"]+)"', &m)
                key := m[1]
            if RegExMatch(block, '"type"\s*:\s*"([^"]+)"', &m)
                type := m[1]
            if RegExMatch(block, '"target"\s*:\s*"([^"]+)"', &m) {
                target := this.ExpandPathVars(StrReplace(m[1], "\\", "\"))
            }
            if RegExMatch(block, '"enabled"\s*:\s*(true|false)', &m)
                enabled := (StrLower(m[1]) == "true")

            if (prefix != "" && key != "" && target != "") {
                configs.Push({
                    name: name,
                    prefix: prefix,
                    key: key,
                    type: type,
                    target: target,
                    enabled: enabled
                })
            }
        }
        return configs
    }

    ; --- 批量动态注册热键 (严格限定 F2 / ` / \ 三种前缀) ---
    static RegisterAll(configs) {
        this.registeredHotkeys := []

        for item in configs {
            if (!item.enabled)
                continue

            prefix := item.prefix

            if (StrLower(prefix) == "f2") {
                prefix := "F2"
            } else if (prefix == "``" || prefix == "````") {
                prefix := "``"
            } else if (prefix == "\") {
                prefix := "\"
            } else {
                continue
            }

            hotkeyStr := prefix . " & " . item.key

            try {
                Hotkey(hotkeyStr, ((taskItem, *) => LauncherManager.LaunchItem(taskItem)).Bind(item), "On")
                this.registeredHotkeys.Push(hotkeyStr)
            } catch {
                ; 忽略单个按键注册异常，保障其它快捷键正常使用
            }
        }
    }

    ; --- 核心执行路由：区分文件夹资源管理器与程序调起 ---
    static LaunchItem(item) {
        target := this.ExpandPathVars(item.target)
        if (target == "")
            return

        isFolder := (StrLower(item.type) == "folder") || InStr(FileExist(target), "D")

        if (isFolder) {
            if !FileExist(target) {
                SysUtils.ShowTip("Folder does not exist:`n" . target, -2000)
                return
            }
            try {
                Run('explorer.exe "' . target . '"')
            } catch as err {
                SysUtils.ShowTip("Failed to open folder: " . err.Message, -2000)
            }
            return
        }

        SysUtils.SmartRun(target)
    }
}
````

---

### 19. `Z-Modules\PWAManager.ahk`

* **文件名**：`PWAManager.ahk`
* **相对路径**：`Z-Modules\PWAManager.ahk`
* **绝对路径**：`C:\Users\raymond\Desktop\Hotkey-R\Z-Modules\PWAManager.ahk`
* **文件类型**：AutoHotkey 脚本 (`.ahk`)
* **代码行数**：1165 行

````autohotkey
#Requires AutoHotkey v2.0
; ==============================================================================
; 文件: Z-Modules\PWAManager.ahk
; 说明: Chrome PWA 自定义快捷键动态挂载引擎 + Chrome 标签页/应用窗口双向互转引擎
;       支持 F2 + c 与悬浮图标 (pwa.png) 触发：
;         - 标准窗口标签页 -> 剥离原标签并在原槽位转为独立应用窗口 (--app)
;         - 应用窗口 (--app) -> 剥离原窗口并在原槽位还原为带标签栏的标准单标签窗口
;         - 主动唤醒 Chromium 渲染器无障碍树 + UIA/MSAA/PWA菜单三级提取 URL
;         - 精准拦截非 Chrome、无痕/访客、DevTools、画中画及内置特殊页面
;         - 完整继承原窗口显示器、分屏槽位、最大化与置顶(Pin)状态
; ==============================================================================

class PWAManager {
    static registeredHotkeys := []
    static isConverting      := false

    ; --- 启动时初始化并挂载所有已启用的 PWA 快捷键与 F2 + c 双向转换热键 ---
    static Init() {
        global PATH_PWAConfigs
        configs := this.LoadConfigs(PATH_PWAConfigs)
        this.RegisterAll(configs)

        ; 固定挂载 F2 + c 为 Chrome 标签页 <-> 应用窗口双向互转热键 (高优先级防覆盖)
        try {
            Hotkey("F2 & c", (*) => PWAManager.ToggleChromeAppMode(false), "On")
            this.registeredHotkeys.Push("F2 & c")
        }
    }

    ; --- 读取并解析 pwa_configs.json ---
    static LoadConfigs(cfgPath) {
        configs := []
        if !FileExist(cfgPath)
            return configs

        content := ""
        try content := FileRead(cfgPath, "UTF-8")
        if (content == "")
            return configs

        ; 1. 优先使用 Windows htmlfile COM 原生 JSON.parse
        try {
            html := ComObject("htmlfile")
            html.write("<meta http-equiv='X-UA-Compatible' content='IE=edge'>")
            jsObj := html.parentWindow.JSON.parse(content)
            len := jsObj.length
            Loop len {
                item := jsObj[A_Index - 1]
                p := String(item.prefix)
                k := String(item.key)
                u := String(item.url)
                n := String(item.name)
                en := (item.enabled == true)

                if (p != "" && k != "" && u != "") {
                    configs.Push({
                        name: n,
                        prefix: p,
                        key: k,
                        url: u,
                        enabled: en
                    })
                }
            }
            if (configs.Length > 0)
                return configs
        }

        ; 2. 兜底回退：正则健壮容错解析器 (彻底杜绝系统环境/COM 缺失异常)
        return this.ParseJsonFallback(content)
    }

    ; --- 正则容错解析 ---
    static ParseJsonFallback(content) {
        configs := []
        pos := 1
        while RegExMatch(content, 's)\{([^{}]+)\}', &blockMatch, pos) {
            block := blockMatch[1]
            pos := blockMatch.Pos + blockMatch.Len

            name := "", prefix := "", key := "", url := "", enabled := true
            if RegExMatch(block, '"name"\s*:\s*"([^"]+)"', &m)
                name := m[1]
            if RegExMatch(block, '"prefix"\s*:\s*"([^"]+)"', &m)
                prefix := StrReplace(m[1], "\\", "\")
            if RegExMatch(block, '"key"\s*:\s*"([^"]+)"', &m)
                key := m[1]
            if RegExMatch(block, '"url"\s*:\s*"([^"]+)"', &m)
                url := m[1]
            if RegExMatch(block, '"enabled"\s*:\s*(true|false)', &m)
                enabled := (StrLower(m[1]) == "true")

            if (prefix != "" && key != "" && url != "") {
                configs.Push({
                    name: name,
                    prefix: prefix,
                    key: key,
                    url: url,
                    enabled: enabled
                })
            }
        }
        return configs
    }

    ; --- 批量动态注册热键 ---
    static RegisterAll(configs) {
        this.registeredHotkeys := []

        for item in configs {
            if (!item.enabled)
                continue

            prefix := item.prefix
            if (StrLower(prefix) == "f2") {
                prefix := "F2"
            }

            if (prefix != "``" && prefix != "\" && prefix != "F2") {
                continue
            }

            ; 保留 F2 & c 专用于 Chrome 标签页/应用窗口双向转换
            if (prefix == "F2" && StrLower(item.key) == "c") {
                continue
            }

            hotkeyStr := prefix . " & " . item.key
            url := item.url

            try {
                Hotkey(hotkeyStr, ((targetUrl, *) => RunChromePWA(targetUrl)).Bind(url), "On")
                this.registeredHotkeys.Push(hotkeyStr)
            } catch as err {
                ; 忽略单个非法按键，保证其他应用正常注册
            }
        }
    }

    ; ==========================================================================
    ;       【Chrome 标签页 <-> 独立应用窗口 (--app) 双向互转引擎】
    ; ==========================================================================

    static ToggleChromeAppMode(fromFloatingIcon := false) {
        global PATH_Chrome
        if (this.isConverting)
            return

        this.isConverting := true
        try {
            if (fromFloatingIcon) {
                RadialCluster.HideAll()
                Sleep(30)
            } else if GetKeyState("F2", "P") {
                KeyWait("F2", "T0.25")
            }

            ; 1. 定位目标 Chrome 窗口
            origHwnd := this.ResolveTargetChromeHwnd(fromFloatingIcon)
            errMsg := ""
            if !this.ValidateChromeWindow(&origHwnd, &errMsg) {
                SysUtils.ShowTip(errMsg, 1800)
                return
            }

            ; 2. 判定窗口形态 (标准窗口 vs 应用窗口) 并多通道提取当前页面 URL
            isAppWindow := false
            url := this.DetectModeAndGetUrl(origHwnd, &isAppWindow)

            if !this.ValidateTargetUrl(url, &errMsg) {
                SysUtils.ShowTip(errMsg, 2000)
                return
            }

            safeUrl := StrReplace(Trim(url, " `t`r`n"), '"', "%22")

            ; 3. 完整采集原窗口所属显示器、槽位、几何尺寸、最大化与置顶状态
            slotState := this.CaptureWindowSlotState(origHwnd)

            chromeExe := (IsSet(PATH_Chrome) && PATH_Chrome != "" && FileExist(PATH_Chrome))
                ? PATH_Chrome
                : "C:\Program Files\Google\Chrome\Application\chrome.exe"
            if !FileExist(chromeExe)
                chromeExe := "chrome.exe"

            ; 4. 启动前记录现有全部 Chrome 顶层句柄用于毫秒级差集捕获
            existingWins := this.GetAllChromeTopWindows()

            if (isAppWindow) {
                ; --- 方向 A：应用窗口 (--app) -> 反向还原为带标签栏的标准单标签窗口 ---
                try {
                    Run('"' . chromeExe . '" --new-window "' . safeUrl . '"')
                } catch as err {
                    SysUtils.ShowTip("❌ 启动 Chrome 标准窗口失败：" . err.Message, 2200)
                    return
                }

                newHwnd := this.WaitAndClaimNewChromeWindow(existingWins, origHwnd, 6000)
                if (!newHwnd) {
                    SysUtils.ShowTip("⚠️ 等待新标准窗口超时", 1800)
                    return
                }

                ; 继承原槽位并无缝剥离关闭原应用窗口
                this.ApplyInheritedSlotState(newHwnd, origHwnd, slotState, true)
                if WinExist("ahk_id " . origHwnd) {
                    try WinClose("ahk_id " . origHwnd)
                }

                SetTimer(() => PWAManager.ReassertInheritedSlotState(newHwnd, slotState), -220)
                SysUtils.ShowTip("🌐 已还原为带标签栏的标准窗口", 1600)
            } else {
                ; --- 方向 B：标准窗口当前标签页 -> 剥离原标签并在原槽位转为独立应用窗口 ---
                if (WinActive("A") != origHwnd) {
                    SysUtils.BringToTop(origHwnd)
                    WinWaitActive("ahk_id " . origHwnd, , 0.6)
                    Sleep(30)
                }

                ; 剥离原标签页（多标签时仅关当前标签，单标签时原窗口自动关闭）
                SendEvent("{Blind}{Ctrl Up}{Shift Up}{Alt Up}{LWin Up}{RWin Up}")
                Sleep(15)
                SendEvent("{Ctrl Down}w{Ctrl Up}")
                Sleep(45)

                try {
                    Run('"' . chromeExe . '" --new-window --app="' . safeUrl . '"')
                } catch as err {
                    SysUtils.ShowTip("❌ 启动 Chrome 应用窗口失败：" . err.Message, 2200)
                    return
                }

                newHwnd := this.WaitAndClaimNewChromeWindow(existingWins, origHwnd, 6000)
                if (!newHwnd) {
                    SysUtils.ShowTip("⚠️ 等待新应用窗口超时", 1800)
                    return
                }

                ; 继承原窗口的槽位/尺寸/最大化/置顶状态
                this.ApplyInheritedSlotState(newHwnd, origHwnd, slotState, false)

                SetTimer(() => PWAManager.ReassertInheritedSlotState(newHwnd, slotState), -220)
                SysUtils.ShowTip("📱 已转换为独立应用窗口", 1600)
            }
        } finally {
            this.isConverting := false
        }
    }

    ; --- 解析目标 Chrome 窗口 (快捷键取前台；悬浮图标支持前台 -> 最近焦点 -> 鼠标下方) ---
    static ResolveTargetChromeHwnd(fromFloatingIcon := false) {
        global g_LastActiveTargetWin

        actHwnd := WinActive("A")
        if (!fromFloatingIcon) {
            return actHwnd
        }

        if this.IsChromeTopWindow(actHwnd)
            return actHwnd

        if (IsSet(g_LastActiveTargetWin) && g_LastActiveTargetWin && this.IsChromeTopWindow(g_LastActiveTargetWin))
            return g_LastActiveTargetWin

        oldCoord := A_CoordModeMouse
        CoordMode("Mouse", "Screen")
        MouseGetPos(&mX, &mY)
        CoordMode("Mouse", oldCoord)

        hoverHwnd := GetTargetWindowUnderMouse(mX, mY)
        if this.IsChromeTopWindow(hoverHwnd)
            return hoverHwnd

        return actHwnd
    }

    static IsChromeTopWindow(hwnd) {
        if (!hwnd || !WinExist("ahk_id " . hwnd))
            return false
        rootHwnd := DllCall("User32\GetAncestor", "Ptr", hwnd, "UInt", 2, "Ptr")
        if (rootHwnd && WinExist("ahk_id " . rootHwnd))
            hwnd := rootHwnd
        try {
            if (StrLower(WinGetProcessName("ahk_id " . hwnd)) != "chrome.exe")
                return false
            return (WinGetClass("ahk_id " . hwnd) == "Chrome_WidgetWin_1")
        }
        return false
    }

    ; --- 严格校验窗口合法性并拦截特殊 Chrome 窗口 ---
    static ValidateChromeWindow(&hwnd, &errMsg) {
        errMsg := ""
        if (!hwnd || !WinExist("ahk_id " . hwnd)) {
            errMsg := "⚠️ 未检测到可转换的窗口"
            return false
        }

        rootHwnd := DllCall("User32\GetAncestor", "Ptr", hwnd, "UInt", 2, "Ptr")
        if (rootHwnd && WinExist("ahk_id " . rootHwnd))
            hwnd := rootHwnd

        proc := ""
        cls  := ""
        try {
            proc := StrLower(WinGetProcessName("ahk_id " . hwnd))
            cls  := WinGetClass("ahk_id " . hwnd)
        } catch {
            errMsg := "⚠️ 读取窗口信息失败"
            return false
        }

        if (proc != "chrome.exe") {
            errMsg := "⚠️ 当前窗口不是 Chrome 浏览器"
            return false
        }

        if (cls != "Chrome_WidgetWin_1") {
            errMsg := "🚫 已拦截：非 Chrome 主窗口"
            return false
        }

        ; 拦截子弹窗、扩展浮窗与工具条窗口
        owner := DllCall("User32\GetWindow", "Ptr", hwnd, "UInt", 4, "Ptr")
        if (owner != 0) {
            errMsg := "🚫 已拦截：子弹窗/扩展浮窗不支持转换"
            return false
        }

        exStyle := 0
        try exStyle := WinGetExStyle("ahk_id " . hwnd)
        if ((exStyle & 0x00000080) && !(exStyle & 0x00040000)) {
            errMsg := "🚫 已拦截：工具浮窗不支持转换"
            return false
        }

        minMax := 0
        try minMax := WinGetMinMax("ahk_id " . hwnd)
        if (minMax == -1) {
            errMsg := "⚠️ 窗口已最小化，请先恢复后再转换"
            return false
        }

        ww := 0, wh := 0
        try WinGetPos(,, &ww, &wh, "ahk_id " . hwnd)
        if (ww < 200 || wh < 150) {
            errMsg := "🚫 已拦截：微型浮窗不支持转换"
            return false
        }

        title := ""
        try title := Trim(WinGetTitle("ahk_id " . hwnd))
        if (title == "") {
            errMsg := "🚫 已拦截：无效空白窗口"
            return false
        }

        ; 拦截开发者工具 (DevTools)
        if RegExMatch(title, "i)^(DevTools|开发者工具)(\s|-|$)") {
            errMsg := "🚫 已拦截：开发者工具窗口不支持转换"
            return false
        }

        ; 拦截画中画 (Picture-in-Picture)
        if RegExMatch(title, "i)^(Picture in picture|Picture-in-Picture|画中画)(\s|$)") {
            errMsg := "🚫 已拦截：画中画窗口不支持转换"
            return false
        }

        ; 拦截无痕模式与访客模式窗口
        if RegExMatch(title, "i)(Incognito|无痕|\(Guest\)|（访客）|\s-\sGuest$|\s-\s访客$)") {
            errMsg := "🚫 已拦截：无痕/访客窗口不支持转换"
            return false
        }

        return true
    }

    ; ==========================================================================
    ;   【窗口形态精准识别 + 三级 URL 提取 (Chromium 无障碍唤醒 / UIA / MSAA / PWA菜单)】
    ; ==========================================================================

    static DetectModeAndGetUrl(hwnd, &isAppWindow) {
        hasVisibleBrowserChrome := false
        hasWebAppToolbar := false
        omniboxUrl := ""

        ; 1. 先检查顶层框架控件 (严格校验可见性与非零尺寸，防止隐藏节点误判)
        this.InspectBrowserFrameUia(hwnd, &hasVisibleBrowserChrome, &hasWebAppToolbar, &omniboxUrl)

        title := ""
        try title := Trim(WinGetTitle("ahk_id " . hwnd))
        hasChromeTitleSuffix := RegExMatch(title, "i)\s-\sGoogle Chrome$") ? true : false

        if (hasVisibleBrowserChrome) {
            isAppWindow := false
        } else if (hasWebAppToolbar) {
            isAppWindow := true
        } else {
            isAppWindow := !hasChromeTitleSuffix
        }

        ; 2. 查找渲染子窗口并立即主动唤醒 Chromium 网页无障碍树
        renderHwnds := this.GetChromeRenderHwnds(hwnd)
        this.WakeChromiumAccessibility(hwnd, renderHwnds)

        ; 3. 通道 1 & 2：轮询 UIA 全量 Document 节点 (30045 + 30093) 与 MSAA accValue(0)
        ;    首次唤醒 Chromium AXTree 为异步过程，最多给 ~950ms 缓冲（通常 1~2 轮即命中）
        bestSpecialUrl := ""
        maxLoops := isAppWindow ? 12 : 4
        Loop maxLoops {
            ; 通道 1：UIA 遍历渲染子窗口 + 顶层窗口全部 Document 节点
            docUrl := this.ReadDocumentUrlViaUia(hwnd, renderHwnds)
            if (docUrl != "") {
                if RegExMatch(docUrl, "i)^https?://")
                    return docUrl
                if (bestSpecialUrl == "")
                    bestSpecialUrl := docUrl
            }

            ; 通道 2：MSAA 直接读取 Chrome_RenderWidgetHostHWND 根文档 accValue(0)
            msaaUrl := this.ReadUrlViaMsaa(hwnd, renderHwnds)
            if (msaaUrl != "") {
                if RegExMatch(msaaUrl, "i)^https?://")
                    return msaaUrl
                if (bestSpecialUrl == "")
                    bestSpecialUrl := msaaUrl
            }

            if (A_Index == 2 || A_Index == 5) {
                this.WakeChromiumAccessibility(hwnd, renderHwnds)
            }
            if (A_Index < maxLoops)
                Sleep(80)
        }

        if (bestSpecialUrl != "")
            return bestSpecialUrl

        ; 4. 通道 3：按窗口形态走专属兜底
        if (!isAppWindow) {
            if (omniboxUrl != "" && RegExMatch(omniboxUrl, "i)^[a-zA-Z][a-zA-Z0-9+\-.]*:")) {
                return Trim(omniboxUrl, " `t`r`n")
            }
            return this.ReadUrlViaAddressBarFallback(hwnd)
        } else {
            ; PWA / --app 窗口专属兜底：触发右上角应用菜单中的「复制网址 / Copy URL」
            return this.ReadPwaUrlViaAppMenuFallback(hwnd)
        }
    }

    ; --- 查找所有 Chrome_RenderWidgetHostHWND 渲染子窗口 ---
    static GetChromeRenderHwnds(hwnd) {
        list := []
        child := 0
        Loop 8 {
            child := DllCall("User32\FindWindowExW", "Ptr", hwnd, "Ptr", child, "Str", "Chrome_RenderWidgetHostHWND", "Ptr", 0, "Ptr")
            if (!child)
                break
            list.Push(child)
        }
        return list
    }

    ; --- 发送非阻塞 WM_GETOBJECT 唤醒 Chromium 渲染器网页无障碍树 (kWebContents) ---
    static WakeChromiumAccessibility(hwnd, renderHwnds) {
        ; WM_GETOBJECT = 0x003D, SMTO_ABORTIFHUNG = 0x0002
        ; lParam = 1 (Chromium MSAA 唤醒信号), -4 (OBJID_CLIENT), -25 (UiaRootObjectId)
        res := 0
        for rh in renderHwnds {
            try DllCall("User32\SendMessageTimeoutW", "Ptr", rh, "UInt", 0x003D, "UPtr", 0, "Ptr", 1, "UInt", 0x0002, "UInt", 150, "UPtr*", &res)
            try DllCall("User32\SendMessageTimeoutW", "Ptr", rh, "UInt", 0x003D, "UPtr", 0, "Ptr", -4, "UInt", 0x0002, "UInt", 150, "UPtr*", &res)
            try DllCall("User32\SendMessageTimeoutW", "Ptr", rh, "UInt", 0x003D, "UPtr", 0, "Ptr", -25, "UInt", 0x0002, "UInt", 150, "UPtr*", &res)
        }
        try DllCall("User32\SendMessageTimeoutW", "Ptr", hwnd, "UInt", 0x003D, "UPtr", 0, "Ptr", 1, "UInt", 0x0002, "UInt", 150, "UPtr*", &res)
        try DllCall("User32\SendMessageTimeoutW", "Ptr", hwnd, "UInt", 0x003D, "UPtr", 0, "Ptr", -4, "UInt", 0x0002, "UInt", 150, "UPtr*", &res)
    }

    ; --- 探测 Chrome 顶层框架：区分标准窗口控件与 PWA 应用工具栏 ---
    static InspectBrowserFrameUia(hwnd, &hasVisibleBrowserChrome, &hasWebAppToolbar, &omniboxUrl) {
        hasVisibleBrowserChrome := false
        hasWebAppToolbar := false
        omniboxUrl := ""

        try {
            uia := ComObject("{ff48dba4-60ef-4201-aa87-54103eef594e}", "{30cbe57d-d9d0-452a-ab13-7ac5ac4825ee}")
            if !uia
                return

            pRoot := 0
            ComCall(6, uia, "Ptr", hwnd, "Ptr*", &pRoot)
            if !pRoot
                return

            try {
                ; 1. 检查可见的地址栏 (OmniboxViewViews)
                pOmni := this.FindUiaElementByClassName(uia, pRoot, "OmniboxViewViews")
                if (pOmni) {
                    try {
                        if this.IsUiaElementVisibleOnScreen(pOmni) {
                            hasVisibleBrowserChrome := true
                            omniboxUrl := this.ReadUiaStringProp(pOmni, 30045)
                            if (omniboxUrl == "")
                                omniboxUrl := this.ReadUiaStringProp(pOmni, 30093)
                        }
                    } finally {
                        ObjRelease(pOmni)
                    }
                }

                ; 2. 检查可见的标签栏 (TabStrip)
                if (!hasVisibleBrowserChrome) {
                    pTabStrip := this.FindUiaElementByClassName(uia, pRoot, "TabStrip")
                    if (pTabStrip) {
                        try {
                            if this.IsUiaElementVisibleOnScreen(pTabStrip) {
                                hasVisibleBrowserChrome := true
                            }
                        } finally {
                            ObjRelease(pTabStrip)
                        }
                    }
                }

                ; 3. 检查 PWA / --app 专属工具栏或应用菜单按钮
                if (!hasVisibleBrowserChrome) {
                    for appCls in ["WebAppFrameToolbarView", "WebAppMenuButton"] {
                        pAppCtrl := this.FindUiaElementByClassName(uia, pRoot, appCls)
                        if (pAppCtrl) {
                            try {
                                if this.IsUiaElementVisibleOnScreen(pAppCtrl) {
                                    hasWebAppToolbar := true
                                    break
                                }
                            } finally {
                                ObjRelease(pAppCtrl)
                            }
                        }
                    }
                }
            } finally {
                ObjRelease(pRoot)
            }
        }
    }

    ; --- 通道 1：通过 UIA 遍历渲染子窗口及顶层窗口的所有 Document 节点提取 URL ---
    static ReadDocumentUrlViaUia(hwnd, renderHwnds) {
        bestSpecial := ""
        try {
            uia := ComObject("{ff48dba4-60ef-4201-aa87-54103eef594e}", "{30cbe57d-d9d0-452a-ab13-7ac5ac4825ee}")
            if !uia
                return ""

            ; 构造 ControlType == UIA_DocumentControlTypeId (50030) 条件
            varType := Buffer(24, 0)
            NumPut("UShort", 3, varType, 0)     ; VT_I4
            NumPut("Int", 50030, varType, 8)    ; UIA_DocumentControlTypeId
            pCondDoc := 0
            ComCall(23, uia, "Int", 30003, "Ptr", varType, "Ptr*", &pCondDoc)
            if !pCondDoc
                return ""

            try {
                ; 优先扫描 Chrome_RenderWidgetHostHWND，再扫描顶层 hwnd
                targets := []
                for rh in renderHwnds
                    targets.Push(rh)
                targets.Push(hwnd)

                for target in targets {
                    pRoot := 0
                    try ComCall(6, uia, "Ptr", target, "Ptr*", &pRoot)
                    if !pRoot
                        continue

                    try {
                        ; 先直接检查 pRoot 本身是否暴露 URL
                        rootUrl := this.ExtractUrlFromUiaElement(pRoot)
                        if (rootUrl != "") {
                            if RegExMatch(rootUrl, "i)^https?://")
                                return rootUrl
                            if (bestSpecial == "")
                                bestSpecial := rootUrl
                        }

                        ; 使用 TreeScope_Subtree (7) + FindAll 扫描所有 Document 节点，避免命中空白 iframe
                        pArr := 0
                        try ComCall(6, pRoot, "Int", 7, "Ptr", pCondDoc, "Ptr*", &pArr)
                        if (pArr) {
                            try {
                                arrLen := 0
                                ComCall(3, pArr, "Int*", &arrLen)
                                Loop Min(arrLen, 16) {
                                    pDoc := 0
                                    ComCall(4, pArr, "Int", A_Index - 1, "Ptr*", &pDoc)
                                    if !pDoc
                                        continue
                                    try {
                                        u := this.ExtractUrlFromUiaElement(pDoc)
                                        if (u != "") {
                                            if RegExMatch(u, "i)^https?://")
                                                return u
                                            if (bestSpecial == "" && !RegExMatch(u, "i)^about:blank$"))
                                                bestSpecial := u
                                        }
                                    } finally {
                                        ObjRelease(pDoc)
                                    }
                                }
                            } finally {
                                ObjRelease(pArr)
                            }
                        }
                    } finally {
                        ObjRelease(pRoot)
                    }
                }
            } finally {
                ObjRelease(pCondDoc)
            }
        }
        return bestSpecial
    }

    static ExtractUrlFromUiaElement(pElem) {
        if !pElem
            return ""
        ; 依次尝试 UIA_ValueValuePropertyId (30045) 与 UIA_LegacyIAccessibleValuePropertyId (30093)
        for propId in [30045, 30093] {
            val := Trim(this.ReadUiaStringProp(pElem, propId), " `t`r`n")
            if (val != "" && RegExMatch(val, "i)^[a-zA-Z][a-zA-Z0-9+\-.]*:"))
                return val
        }
        return ""
    }

    ; --- 通道 2：通过 MSAA IAccessible 直读 Chrome_RenderWidgetHostHWND 根文档 URL ---
    static ReadUrlViaMsaa(hwnd, renderHwnds) {
        bestSpecial := ""
        try {
            iidAcc := Buffer(16)
            DllCall("ole32\CLSIDFromString", "Str", "{618736E0-3C3D-11CF-810C-00AA00389B71}", "Ptr", iidAcc)

            targets := []
            for rh in renderHwnds
                targets.Push(rh)
            targets.Push(hwnd)

            for target in targets {
                pAcc := 0
                if (DllCall("oleacc\AccessibleObjectFromWindow", "Ptr", target, "UInt", 0xFFFFFFFC, "Ptr", iidAcc, "Ptr*", &pAcc) == 0 && pAcc) {
                    try {
                        acc := ComValue(9, pAcc)
                        try _ := acc.accName(0)
                        val := ""
                        try val := Trim(String(acc.accValue(0)), " `t`r`n")
                        if (val != "" && RegExMatch(val, "i)^[a-zA-Z][a-zA-Z0-9+\-.]*:")) {
                            if RegExMatch(val, "i)^https?://")
                                return val
                            if (bestSpecial == "" && !RegExMatch(val, "i)^about:blank$"))
                                bestSpecial := val
                        }
                    }
                }
            }
        }
        return bestSpecial
    }

    ; --- 通道 3（PWA 专属兜底）：通过 UIA 触发右上角应用菜单中的「复制网址 / Copy URL」 ---
    static ReadPwaUrlViaAppMenuFallback(hwnd) {
        global g_IsManualShowing
        url := ""

        try {
            uia := ComObject("{ff48dba4-60ef-4201-aa87-54103eef594e}", "{30cbe57d-d9d0-452a-ab13-7ac5ac4825ee}")
            if !uia
                return ""

            pRoot := 0
            ComCall(6, uia, "Ptr", hwnd, "Ptr*", &pRoot)
            if !pRoot
                return ""

            pMenuBtn := 0
            try {
                for btnCls in ["WebAppMenuButton", "BrowserAppMenuButton", "AppMenuButton"] {
                    pCand := this.FindUiaElementByClassName(uia, pRoot, btnCls)
                    if (pCand) {
                        if this.IsUiaElementVisibleOnScreen(pCand) {
                            pMenuBtn := pCand
                            break
                        }
                        ObjRelease(pCand)
                    }
                }
            } finally {
                ObjRelease(pRoot)
            }

            if !pMenuBtn
                return ""

            g_IsManualShowing := true
            SetTimer(() => (g_IsManualShowing := false), -1200)
            oldClip := SysUtils.SafeGetClipboardAll()

            menuOpened := false
            try {
                if (WinActive("A") != hwnd) {
                    SysUtils.BringToTop(hwnd)
                    WinWaitActive("ahk_id " . hwnd, , 0.6)
                    Sleep(30)
                }

                SysUtils.SafeSetClipboard("")

                ; 优先通过 InvokePattern (10000) 打开应用菜单
                pInvoke := 0
                try ComCall(16, pMenuBtn, "Int", 10000, "Ptr*", &pInvoke)
                if (pInvoke) {
                    try {
                        if (ComCall(3, pInvoke) == 0)
                            menuOpened := true
                    } finally {
                        ObjRelease(pInvoke)
                    }
                }

                ; 回退：使用 ExpandCollapsePattern (10005)
                if (!menuOpened) {
                    pExpand := 0
                    try ComCall(16, pMenuBtn, "Int", 10005, "Ptr*", &pExpand)
                    if (pExpand) {
                        try {
                            if (ComCall(3, pExpand) == 0)
                                menuOpened := true
                        } finally {
                            ObjRelease(pExpand)
                        }
                    }
                }

                if (menuOpened) {
                    Sleep(140)
                    clicked := false
                    Loop 5 {
                        if this.ClickChromeMenuCopyUrlItem(uia) {
                            clicked := true
                            break
                        }
                        Sleep(70)
                    }

                    if (clicked) {
                        if ClipWait(0.5, 1) {
                            url := Trim(SysUtils.SafeGetClipboard(), " `t`r`n")
                        }
                    } else {
                        SendEvent("{Esc}")
                        Sleep(30)
                    }
                }
            } finally {
                ObjRelease(pMenuBtn)
                SysUtils.SafeSetClipboard(oldClip)
            }
        }
        return url
    }

    ; --- 在当前可见的 Chrome 弹出菜单中定位并触发「复制网址 / Copy URL」 ---
    static ClickChromeMenuCopyUrlItem(uia) {
        varType := Buffer(24, 0)
        NumPut("UShort", 3, varType, 0)     ; VT_I4
        NumPut("Int", 50011, varType, 8)    ; UIA_MenuItemControlTypeId
        pCondItem := 0
        ComCall(23, uia, "Int", 30003, "Ptr", varType, "Ptr*", &pCondItem)
        if !pCondItem
            return false

        try {
            for winHwnd in WinGetList("ahk_exe chrome.exe") {
                if !WinExist("ahk_id " . winHwnd)
                    continue
                if !DllCall("User32\IsWindowVisible", "Ptr", winHwnd)
                    continue

                cls := ""
                try cls := WinGetClass("ahk_id " . winHwnd)
                if !InStr(cls, "Chrome_WidgetWin_")
                    continue

                pWinRoot := 0
                try ComCall(6, uia, "Ptr", winHwnd, "Ptr*", &pWinRoot)
                if !pWinRoot
                    continue

                try {
                    pArr := 0
                    try ComCall(6, pWinRoot, "Int", 4, "Ptr", pCondItem, "Ptr*", &pArr)
                    if !pArr
                        continue

                    try {
                        arrLen := 0
                        ComCall(3, pArr, "Int*", &arrLen)
                        Loop arrLen {
                            pItem := 0
                            ComCall(4, pArr, "Int", A_Index - 1, "Ptr*", &pItem)
                            if !pItem
                                continue
                            try {
                                itemName := Trim(this.ReadUiaStringProp(pItem, 30005))
                                if RegExMatch(itemName, "i)^(复制网址|复制链接|Copy URL)(\s|$|\()|复制网址|Copy URL") {
                                    pInvoke := 0
                                    try ComCall(16, pItem, "Int", 10000, "Ptr*", &pInvoke)
                                    if (pInvoke) {
                                        try {
                                            ComCall(3, pInvoke)
                                            return true
                                        } finally {
                                            ObjRelease(pInvoke)
                                        }
                                    }
                                }
                            } finally {
                                ObjRelease(pItem)
                            }
                        }
                    } finally {
                        ObjRelease(pArr)
                    }
                } finally {
                    ObjRelease(pWinRoot)
                }
            }
        } finally {
            ObjRelease(pCondItem)
        }
        return false
    }

    static IsUiaElementVisibleOnScreen(pElem) {
        if (!pElem)
            return false

        ; 1. 检查 UIA_IsOffscreenPropertyId (30022)
        outVar := Buffer(24, 0)
        if (ComCall(10, pElem, "Int", 30022, "Ptr", outVar) == 0) {
            isOffscreen := false
            if (NumGet(outVar, 0, "UShort") == 11) { ; VT_BOOL
                isOffscreen := (NumGet(outVar, 8, "Short") != 0)
            }
            DllCall("OleAut32\VariantClear", "Ptr", outVar)
            if (isOffscreen)
                return false
        }

        ; 2. 检查 BoundingRectangle 宽高必须 > 5px (过滤折叠/零尺寸占位控件)
        rectBuf := Buffer(16, 0)
        if (ComCall(43, pElem, "Ptr", rectBuf) == 0) {
            rL := NumGet(rectBuf, 0, "Int")
            rT := NumGet(rectBuf, 4, "Int")
            rR := NumGet(rectBuf, 8, "Int")
            rB := NumGet(rectBuf, 12, "Int")
            if ((rR - rL) > 5 && (rB - rT) > 5)
                return true
        }
        return false
    }

    static FindUiaElementByClassName(uia, pRoot, clsName) {
        bstr := DllCall("OleAut32\SysAllocString", "WStr", clsName, "Ptr")
        if !bstr
            return 0

        pFound := 0
        try {
            varCls := Buffer(24, 0)
            NumPut("UShort", 8, varCls, 0) ; VT_BSTR
            NumPut("Ptr", bstr, varCls, 8)

            pCond := 0
            ComCall(23, uia, "Int", 30012, "Ptr", varCls, "Ptr*", &pCond) ; UIA_ClassNamePropertyId
            if (pCond) {
                try {
                    ComCall(5, pRoot, "Int", 4, "Ptr", pCond, "Ptr*", &pFound) ; FindFirst(Descendants)
                } finally {
                    ObjRelease(pCond)
                }
            }
        } finally {
            DllCall("OleAut32\SysFreeString", "Ptr", bstr)
        }
        return pFound
    }

    static ReadUiaStringProp(pElem, propId) {
        val := ""
        outVar := Buffer(24, 0)
        if (ComCall(10, pElem, "Int", propId, "Ptr", outVar) == 0) {
            try {
                if (NumGet(outVar, 0, "UShort") == 8) { ; VT_BSTR
                    bstr := NumGet(outVar, 8, "Ptr")
                    if (bstr) {
                        val := StrGet(bstr, "UTF-16")
                    }
                }
            } finally {
                DllCall("OleAut32\VariantClear", "Ptr", outVar)
            }
        }
        return val
    }

    ; --- 标准窗口地址栏无痕兜底读 URL (临时屏蔽 ClipboardWatcher，读完恢复原剪贴板) ---
    static ReadUrlViaAddressBarFallback(hwnd) {
        global g_IsManualShowing
        url := ""

        g_IsManualShowing := true
        SetTimer(() => (g_IsManualShowing := false), -750)

        oldClip := SysUtils.SafeGetClipboardAll()
        try {
            if (WinActive("A") != hwnd) {
                SysUtils.BringToTop(hwnd)
                WinWaitActive("ahk_id " . hwnd, , 0.6)
                Sleep(30)
            }

            SysUtils.SafeSetClipboard("")
            SendEvent("{Blind}{Ctrl Up}{Shift Up}{Alt Up}{LWin Up}{RWin Up}")
            Sleep(20)
            SendEvent("{Ctrl Down}l{Ctrl Up}")
            Sleep(65)
            SendEvent("{Ctrl Down}c{Ctrl Up}")

            if ClipWait(0.35, 1) {
                url := Trim(SysUtils.SafeGetClipboard(), " `t`r`n")
            }
            SendEvent("{Esc}")
            Sleep(20)
        } finally {
            SysUtils.SafeSetClipboard(oldClip)
        }
        return url
    }

    ; --- 校验目标 URL，拦截浏览器内置页面与非法协议 ---
    static ValidateTargetUrl(url, &errMsg) {
        errMsg := ""
        cleanUrl := Trim(url, " `t`r`n")
        if (cleanUrl == "") {
            errMsg := "🚫 已拦截：当前为空白页或无法读取网页地址"
            return false
        }

        if RegExMatch(cleanUrl, "i)^(chrome|chrome-extension|chrome-search|chrome-untrusted|devtools|edge|about|view-source|javascript|data|blob):") {
            errMsg := "🚫 已拦截：浏览器内置/特殊页面不支持转换"
            return false
        }

        if RegExMatch(cleanUrl, "i)^file://") {
            errMsg := "🚫 已拦截：本地文件页面不支持转换"
            return false
        }

        if !RegExMatch(cleanUrl, "i)^https?://") {
            errMsg := "🚫 已拦截：仅支持普通网页 (http/https) 转换"
            return false
        }

        return true
    }

    ; --- 采集原窗口完整槽位与布局快照 ---
    static CaptureWindowSlotState(hwnd) {
        minMax := 0
        wx := 0, wy := 0, ww := 0, wh := 0
        try minMax := WinGetMinMax("ahk_id " . hwnd)
        try WinGetPos(&wx, &wy, &ww, &wh, "ahk_id " . hwnd)

        mon := 1
        slotIdx := 0
        try mon := WindowTileManager.GetWindowMonitor(hwnd)
        try slotIdx := WindowTileManager.GetWindowSlotIndex(hwnd, mon)

        wasPinned := WindowTileManager.pinnedWindows.Has(hwnd)
        pinSnapshot := ""
        if (wasPinned) {
            p := WindowTileManager.pinnedWindows[hwnd]
            pinSnapshot := {
                mon: p.mon,
                slotIdx: p.slotIdx,
                slot: p.slot,
                w: p.HasOwnProp("w") ? p.w : ww,
                h: p.HasOwnProp("h") ? p.h : wh
            }
        }

        return {
            minMax: minMax,
            x: wx,
            y: wy,
            w: ww,
            h: wh,
            mon: mon,
            slotIdx: slotIdx,
            wasPinned: wasPinned,
            pin: pinSnapshot
        }
    }

    ; --- 采集当前全部 Chrome 顶层主窗口句柄 ---
    static GetAllChromeTopWindows() {
        winMap := Map()
        try {
            for hwnd in WinGetList("ahk_class Chrome_WidgetWin_1") {
                if !WinExist("ahk_id " . hwnd)
                    continue
                proc := ""
                try proc := StrLower(WinGetProcessName("ahk_id " . hwnd))
                if (proc == "chrome.exe") {
                    winMap[hwnd] := true
                }
            }
        }
        return winMap
    }

    ; --- 高频轮询锁定刚创建的新 Chrome 窗口并第一时间阻止 WindowTileManager 自动分屏改槽 ---
    static WaitAndClaimNewChromeWindow(existingWins, origHwnd, timeoutMs := 6000) {
        newHwnd := 0
        startTime := A_TickCount

        while (A_TickCount - startTime < timeoutMs) {
            curWins := this.GetAllChromeTopWindows()
            for hwnd, _ in curWins {
                if (!existingWins.Has(hwnd) && hwnd != origHwnd) {
                    WindowTileManager.processedHwnds[hwnd] := A_TickCount
                    WindowTileManager.suppressAutoResizeHwnd := hwnd
                    WindowTileManager.suppressAutoResizeUntil := A_TickCount + 3000

                    if !DllCall("User32\IsWindowVisible", "Ptr", hwnd)
                        continue

                    owner := DllCall("User32\GetWindow", "Ptr", hwnd, "UInt", 4, "Ptr")
                    if (owner != 0)
                        continue

                    w := 0, h := 0
                    try WinGetPos(,, &w, &h, "ahk_id " . hwnd)
                    if (w > 120 && h > 120) {
                        newHwnd := hwnd
                        break 2
                    }
                }
            }
            Sleep(15)
        }
        return newHwnd
    }

    ; --- 将新窗口精准定位至原窗口继承的显示器、槽位、最大化或置顶状态 ---
    static ApplyInheritedSlotState(newHwnd, origHwnd, state, isClosingOrig := false) {
        if (!newHwnd || !WinExist("ahk_id " . newHwnd))
            return

        WindowTileManager.processedHwnds[newHwnd] := A_TickCount
        WindowTileManager.suppressAutoResizeHwnd := newHwnd
        WindowTileManager.suppressAutoResizeUntil := A_TickCount + 3000

        if (state.wasPinned && IsObject(state.pin)) {
            if (WindowTileManager.pinnedWindows.Has(origHwnd)) {
                WindowTileManager.pinnedWindows.Delete(origHwnd)
                if WinExist("ahk_id " . origHwnd) {
                    try WinSetAlwaysOnTop(0, "ahk_id " . origHwnd)
                }
            }

            if (WinGetMinMax("ahk_id " . newHwnd) != 0)
                try WinRestore("ahk_id " . newHwnd)

            try WinMove(state.x, state.y, state.w, state.h, "ahk_id " . newHwnd)
            try WinSetAlwaysOnTop(1, "ahk_id " . newHwnd)

            actW := 0, actH := 0
            try WinGetPos(,, &actW, &actH, "ahk_id " . newHwnd)

            WindowTileManager.pinnedWindows[newHwnd] := {
                mon: state.pin.mon,
                slotIdx: state.pin.slotIdx,
                slot: state.pin.slot,
                time: A_TickCount,
                w: (actW > 0 ? actW : state.w),
                h: (actH > 0 ? actH : state.h),
                graceTime: A_TickCount + 1500
            }

            if (!isClosingOrig && origHwnd && WinExist("ahk_id " . origHwnd)) {
                try WindowTileManager.EvacuateSlot(state.pin.mon, state.pin.slotIdx, newHwnd)
            }
        } else if (state.minMax == 1) {
            if (WinGetMinMax("ahk_id " . newHwnd) == 1)
                try WinRestore("ahk_id " . newHwnd)

            try WinMove(state.x + 80, state.y + 80, Max(400, state.w - 160), Max(300, state.h - 160), "ahk_id " . newHwnd)
            Sleep(25)
            try WinMaximize("ahk_id " . newHwnd)
        } else {
            if (WinGetMinMax("ahk_id " . newHwnd) != 0)
                try WinRestore("ahk_id " . newHwnd)

            try WinMove(state.x, state.y, state.w, state.h, "ahk_id " . newHwnd)
        }

        if (state.mon > 0 && state.slotIdx > 0) {
            WindowTileManager.slotLastActiveTime[state.mon . "_" . state.slotIdx] := A_TickCount
        }

        SysUtils.BringToTop(newHwnd)
    }

    ; --- 延迟复检：防止 Chrome 首帧自绘时回写上次默认窗口坐标覆盖继承槽位 ---
    static ReassertInheritedSlotState(newHwnd, state) {
        if (!newHwnd || !WinExist("ahk_id " . newHwnd))
            return

        if (state.minMax == 1) {
            curMinMax := 0
            try curMinMax := WinGetMinMax("ahk_id " . newHwnd)
            if (curMinMax != 1) {
                try WinMove(state.x + 80, state.y + 80, Max(400, state.w - 160), Max(300, state.h - 160), "ahk_id " . newHwnd)
                Sleep(20)
                try WinMaximize("ahk_id " . newHwnd)
            }
        } else {
            cx := 0, cy := 0, cw := 0, ch := 0
            try WinGetPos(&cx, &cy, &cw, &ch, "ahk_id " . newHwnd)
            if (Abs(cx - state.x) > 8 || Abs(cy - state.y) > 8 || Abs(cw - state.w) > 8 || Abs(ch - state.h) > 8) {
                if (WinGetMinMax("ahk_id " . newHwnd) != 0)
                    try WinRestore("ahk_id " . newHwnd)
                try WinMove(state.x, state.y, state.w, state.h, "ahk_id " . newHwnd)
            }

            if (state.wasPinned && WindowTileManager.pinnedWindows.Has(newHwnd)) {
                actW := 0, actH := 0
                try WinGetPos(,, &actW, &actH, "ahk_id " . newHwnd)
                pData := WindowTileManager.pinnedWindows[newHwnd]
                if (actW > 0 && actH > 0) {
                    pData.w := actW
                    pData.h := actH
                }
                pData.graceTime := A_TickCount + 1000
            }
        }
        SysUtils.BringToTop(newHwnd)
    }
}

; 全局别名供 RadialCluster 悬浮图标 (pwa.png) 调用
TriggerToggleChromeAppMode(*) => PWAManager.ToggleChromeAppMode(true)
````

---

### 20. `Z-Modules\PinnedClusterManager.ahk`

* **文件名**：`PinnedClusterManager.ahk`
* **相对路径**：`Z-Modules\PinnedClusterManager.ahk`
* **绝对路径**：`C:\Users\raymond\Desktop\Hotkey-R\Z-Modules\PinnedClusterManager.ahk`
* **文件类型**：AutoHotkey 脚本 (`.ahk`)
* **代码行数**：263 行

````autohotkey
#Requires AutoHotkey v2.0
; ==============================================================================
; 文件: Z-Modules\PinnedClusterManager.ahk
; 说明: 固定置顶悬浮图标窗口管理桥接引擎 (端口 127.0.0.1:15060)
; ==============================================================================

class PinnedClusterManager {
    static isBusy      := false
    static pollTimerFn := ""

    ; --- 初始化：注册 Win32 动作回调消息监听 ---
    static Init() {
        static msgAction := DllCall("User32\RegisterWindowMessage", "Str", "RAYMOND_PINNED_CLUSTER_ACTION", "UInt")
        if (msgAction) {
            OnMessage(msgAction, (*) => SetTimer(() => PinnedClusterManager.ProcessAction(), -1))
        }
        this.pollTimerFn := () => PinnedClusterManager.ProcessAction()
    }

    ; --- 检测当前是否已处于固定窗口展示状态 ---
    static IsPinnedVisible() {
        hwnd := WinExist("RaymondPinnedCluster")
        if (!hwnd)
            return false
        return DllCall("User32\IsWindowVisible", "Ptr", hwnd) ? true : false
    }

    ; --- 构建当前所有启用图标的 JSON 数组 ---
    static BuildItemsJson() {
        global g_CurrentScale
        RadialCluster.Init()
        scale := (IsSet(g_CurrentScale) && g_CurrentScale > 0) ? g_CurrentScale : 1.0

        hasPendingOriginal := RadialCluster.IsRecordOriginalPending()
        itemsJson := "["
        first := true

        for id, item in RadialCluster.items {
            if (id == "original" && !hasPendingOriginal)
                continue
            if (item.offY >= 230)
                continue

            iw := (item.customW > 0) ? item.customW : Round(44 * scale)
            ih := (item.customH > 0) ? item.customH : Round(44 * scale)
            ix := Round(item.offX * scale)
            iy := Round(item.offY * scale)
            if (item.isSpecialAlign && iw > 0) {
                ix -= iw
                iy -= (ih // 2)
            }

            if (!first)
                itemsJson .= ","
            first := false

            itemsJson .= '{'
                . '"id":"' . HttpHelper.EscapeJson(item.id) . '",'
                . '"title":"' . HttpHelper.EscapeJson(item.title) . '",'
                . '"icon_path":"' . HttpHelper.EscapeJson(item.iconPath) . '",'
                . '"x":' . ix . ','
                . '"y":' . iy . ','
                . '"w":' . iw . ','
                . '"h":' . ih . ','
                . '"fallback":"' . HttpHelper.EscapeJson(item.fallbackText) . '"'
                . '}'
        }
        itemsJson .= "]"
        return itemsJson
    }

    ; --- 已固定状态下：将固定窗口位移至鼠标附近并保证不溢出鼠标所在屏幕 ---
    static MoveToMouse() {
        global PORT_PinnedCluster, g_AnchorX, g_AnchorY

        SysUtils.CalcSafeAnchor()
        itemsJson := this.BuildItemsJson()
        payload := '{"anchor_x":' . g_AnchorX
            . ',"anchor_y":' . g_AnchorY
            . ',"ahk_hwnd":' . A_ScriptHwnd
            . ',"items":' . itemsJson . '}'

        port := IsSet(PORT_PinnedCluster) ? PORT_PinnedCluster : "15060"
        res := HttpHelper.PostJson("http://127.0.0.1:" . port . "/move", payload, false, 200)
        if (res != "" && InStr(res, "OK")) {
            this.StartFallbackPoll()
            return true
        }
        return false
    }

    ; --- 点击 padlock.png：将当前所有可见悬浮图标固定为置顶可拖拽透明窗口 ---
    static ShowFromRadialCluster(*) {
        global PORT_PinnedCluster, g_AnchorX, g_AnchorY, g_LastActiveTargetWin

        RadialCluster.Init()

        ; 记录触发前的有效前台窗口
        actHwnd := WinActive("A")
        if (actHwnd && WinExist("ahk_id " . actHwnd)) {
            tTitle := ""
            try tTitle := WinGetTitle("ahk_id " . actHwnd)
            if (tTitle != "RaymondPinnedCluster" && WinGetPID("ahk_id " . actHwnd) != ProcessExist()) {
                g_LastActiveTargetWin := actHwnd
            }
        }

        anchorX := g_AnchorX
        anchorY := g_AnchorY

        ; 立即隐藏临时 AHK 环形画布，无缝切换为 Python 独立置顶窗口
        RadialCluster.HideAll()

        itemsJson := this.BuildItemsJson()
        payload := '{"anchor_x":' . anchorX
            . ',"anchor_y":' . anchorY
            . ',"ahk_hwnd":' . A_ScriptHwnd
            . ',"toggle":true'
            . ',"items":' . itemsJson . '}'

        port := IsSet(PORT_PinnedCluster) ? PORT_PinnedCluster : "15060"
        res := HttpHelper.PostJson("http://127.0.0.1:" . port . "/show", payload, false, 250)
        if (res != "" && InStr(res, "OK")) {
            this.StartFallbackPoll()
            return
        }

        if this.EnsureServerRunning() {
            res2 := HttpHelper.PostJson("http://127.0.0.1:" . port . "/show", payload, false, 600)
            if (res2 != "" && InStr(res2, "OK")) {
                this.StartFallbackPoll()
                return
            }
        }

        SysUtils.ShowTip("⚠️ 固定悬浮窗口服务未响应 (端口 " . port . ")", -2000)
    }

    ; --- 隐藏固定窗口 ---
    static Hide(*) {
        global PORT_PinnedCluster
        port := IsSet(PORT_PinnedCluster) ? PORT_PinnedCluster : "15060"
        HttpHelper.PostJson("http://127.0.0.1:" . port . "/hide", "{}", false, 150)
    }

    ; --- 轻量兜底轮询 (固定窗口可见期间每 150ms 检查一次动作文件) ---
    static StartFallbackPoll() {
        if (this.pollTimerFn == "")
            this.pollTimerFn := () => PinnedClusterManager.ProcessAction()
        SetTimer(this.pollTimerFn, 150)
    }

    static StopFallbackPoll() {
        if (this.pollTimerFn != "")
            SetTimer(this.pollTimerFn, 0)
    }

    ; --- 执行 Python 固定面板传回的图标点击动作 (不关闭固定面板) ---
    static ProcessAction() {
        global g_LastActiveTargetWin

        if (!WinExist("RaymondPinnedCluster") && !FileExist(A_ScriptDir "\Z-Modules\pinned_action.json")) {
            this.StopFallbackPoll()
            return
        }

        if (this.isBusy)
            return

        actionFile := A_ScriptDir "\Z-Modules\pinned_action.json"
        if !FileExist(actionFile)
            return

        this.isBusy := true
        try {
            rawJson := ""
            try rawJson := FileRead(actionFile, "UTF-8")
            try FileDelete(actionFile)

            if (rawJson == "")
                return

            itemId := ""
            btnType := "left"
            if RegExMatch(rawJson, '"id"\s*:\s*"([^"]+)"', &mId)
                itemId := mId[1]
            if RegExMatch(rawJson, '"button"\s*:\s*"([^"]+)"', &mBtn)
                btnType := mBtn[1]

            if (itemId == "" || itemId == "padlock" || btnType == "unpin") {
                this.StopFallbackPoll()
                return
            }

            actHwnd := WinActive("A")
            if (actHwnd && WinExist("ahk_id " . actHwnd)) {
                tTitle := ""
                try tTitle := WinGetTitle("ahk_id " . actHwnd)
                if (tTitle != "RaymondPinnedCluster" && WinGetPID("ahk_id " . actHwnd) != ProcessExist()) {
                    g_LastActiveTargetWin := actHwnd
                }
            }

            RadialCluster.Init()
            if !RadialCluster.items.Has(itemId)
                return

            item := RadialCluster.items[itemId]
            fnToCall := (btnType == "right" && item.rAction != "") ? item.rAction : item.action
            if (fnToCall == "")
                return

            if (Type(fnToCall) == "String") {
                %fnToCall%()
            } else {
                (fnToCall)()
            }
        } finally {
            this.isBusy := false
        }
    }

    ; --- 确保本地 Python 固定悬浮窗微服务常驻运行 (127.0.0.1:15060) ---
    static EnsureServerRunning() {
        global PORT_PinnedCluster, APP_PinnedClusterServerPy
        port := IsSet(PORT_PinnedCluster) ? PORT_PinnedCluster : "15060"

        try {
            http := ComObject("WinHttp.WinHttpRequest.5.1")
            http.Open("GET", "http://127.0.0.1:" . port . "/ping", false)
            http.SetTimeouts(80, 80, 80, 120)
            http.Send()
            if (http.Status == 200)
                return true
        }

        serverScript := IsSet(APP_PinnedClusterServerPy) ? APP_PinnedClusterServerPy : (A_ScriptDir "\Z-Modules\pinned_cluster_server.py")
        if !FileExist(serverScript)
            return false

        SplitPath(serverScript,, &workDir)
        pywExe := SysUtils.ResolveValidPythonw(workDir)

        try {
            Run('"' pywExe '" "' serverScript '"', workDir, "Hide")
            Loop 18 {
                Sleep(100)
                try {
                    http := ComObject("WinHttp.WinHttpRequest.5.1")
                    http.Open("GET", "http://127.0.0.1:" . port . "/ping", false)
                    http.SetTimeouts(80, 80, 80, 120)
                    http.Send()
                    if (http.Status == 200)
                        return true
                }
            }
        }
        return false
    }
}

; --- 全局别名供 RadialCluster 悬浮图标 (padlock.png) 调用 ---
TriggerPinRadialCluster(*) => PinnedClusterManager.ShowFromRadialCluster()
````

---

### 21. `Z-Modules\PromptManager.ahk`

* **文件名**：`PromptManager.ahk`
* **相对路径**：`Z-Modules\PromptManager.ahk`
* **绝对路径**：`C:\Users\raymond\Desktop\Hotkey-R\Z-Modules\PromptManager.ahk`
* **文件类型**：AutoHotkey 脚本 (`.ahk`)
* **代码行数**：307 行

````autohotkey
#Requires AutoHotkey v2.0
; ==============================================================================
; 文件: Z-Modules\PromptManager.ahk
; 说明: 独立提示词管理器 AHK 桥接引擎 (服务自启、前景窗口锁定、自动粘贴与剪贴板保底)
; ==============================================================================

class PromptManager {
    static lastTargetHwnd   := 0
    static pollCount        := 0
    static isPasting        := false
    static pollTimerFn      := ""

    ; --- 初始化：注册 Win32 广播消息监听 ---
    static Init() {
        static msgPaste := DllCall("User32\RegisterWindowMessage", "Str", "RAYMOND_PROMPT_PASTE_TRIGGER", "UInt")
        if (msgPaste) {
            OnMessage(msgPaste, (wParam, lParam, msg, hwnd) => SetTimer(() => PromptManager.ProcessSelectedPrompt(wParam), -10))
        }
        this.pollTimerFn := () => PromptManager.PollSelectedPromptFile()
    }

    ; --- 呼出提示词管理器主面板 (` + d 或点击 prompt.png 悬浮图标) ---
    static Show(openSetting := false) {
        global PORT_PromptManager, g_LastActiveTargetWin
        RadialCluster.HideAll()

        port := IsSet(PORT_PromptManager) ? PORT_PromptManager : "15059"

        ; 1. 锁定触发前的目标前景窗口句柄，用于确认后自动回填粘贴
        actHwnd := WinExist("A")
        myPID := ProcessExist()
        if (actHwnd) {
            try {
                if (WinGetPID("ahk_id " . actHwnd) != myPID && !this.IsPromptServerWindow(actHwnd)) {
                    this.lastTargetHwnd := actHwnd
                }
            }
        }
        if (!this.lastTargetHwnd && IsSet(g_LastActiveTargetWin) && g_LastActiveTargetWin && WinExist("ahk_id " . g_LastActiveTargetWin)) {
            this.lastTargetHwnd := g_LastActiveTargetWin
        }

        ; 2. 获取鼠标当前屏幕物理坐标
        oldCoord := A_CoordModeMouse
        CoordMode("Mouse", "Screen")
        MouseGetPos(&mX, &mY)
        CoordMode("Mouse", oldCoord)

        ; 3. 清理残留的旧选择旗语文件并启动短时轮询兜底
        selFile := A_ScriptDir "\Z-Resources\prompts\selected_prompt.json"
        if FileExist(selFile) {
            try FileDelete(selFile)
        }
        this.StartFallbackPoll()

        endpoint := openSetting ? "/setting" : "/show"
        payload := '{"x": ' . mX . ', "y": ' . mY . ', "target_hwnd": ' . this.lastTargetHwnd . '}'

        DllCall("User32\AllowSetForegroundWindow", "Int", -1)
        res := HttpHelper.PostJson("http://127.0.0.1:" . port . endpoint, payload, false, 200)
        if (res != "" && InStr(res, "OK"))
            return

        if this.EnsureServerRunning() {
            res2 := HttpHelper.PostJson("http://127.0.0.1:" . port . endpoint, payload, false, 450)
            if (res2 != "" && InStr(res2, "OK"))
                return
        }

        SysUtils.ShowTip("⚠️ 提示词管理器服务未响应 (端口 " . port . ")", -2000)
    }

    ; --- 兜底轮询：面板打开期间每 120ms 检查一次 selected_prompt.json (最多持续 60 秒) ---
    static StartFallbackPoll() {
        this.pollCount := 0
        if (this.pollTimerFn == "")
            this.pollTimerFn := () => PromptManager.PollSelectedPromptFile()
        SetTimer(this.pollTimerFn, 120)
    }

    static StopFallbackPoll() {
        if (this.pollTimerFn != "")
            SetTimer(this.pollTimerFn, 0)
        this.pollCount := 0
    }

    static PollSelectedPromptFile() {
        this.pollCount++
        if (this.pollCount > 500) {
            this.StopFallbackPoll()
            return
        }
        selFile := A_ScriptDir "\Z-Resources\prompts\selected_prompt.json"
        if FileExist(selFile) {
            this.ProcessSelectedPrompt(this.lastTargetHwnd)
        }
    }

    ; --- 核心执行：读取选中的提示词 -> 写入剪贴板保底 -> 尝试原地自动粘贴 ---
    static ProcessSelectedPrompt(wParamHwnd := 0) {
        if (this.isPasting)
            return

        selFile := A_ScriptDir "\Z-Resources\prompts\selected_prompt.json"
        if !FileExist(selFile)
            return

        this.isPasting := true
        this.StopFallbackPoll()

        try {
            rawJson := ""
            try rawJson := FileRead(selFile, "UTF-8")
            try FileDelete(selFile)

            if (rawJson == "")
                return

            parsed := this.ParseSelectionJson(rawJson)
            content := parsed.content
            title   := parsed.title
            targetHwnd := (parsed.targetHwnd > 0) ? parsed.targetHwnd : (wParamHwnd > 0 ? wParamHwnd : this.lastTargetHwnd)

            if (content == "")
                return

            ; 1. 强制将提示词写入系统剪贴板并保留（即使后续粘贴失败，用户也可直接 Ctrl+V 粘贴）
            clipOk := SysUtils.SafeSetClipboard(content)
            if (clipOk) {
                ClipWait(0.4, 1)
            }

            ; 2. 校验目标窗口是否适合接收自动粘贴
            if (!this.IsValidPasteTarget(targetHwnd)) {
                SysUtils.ShowTip("📋 已复制到剪贴板（可直接 Ctrl+V 粘贴）：" . title, 2200)
                return
            }

            ; 3. 激活目标窗口并校验是否成功获得焦点
            SysUtils.BringToTop(targetHwnd)
            if !WinWaitActive("ahk_id " . targetHwnd, , 0.6) {
                SysUtils.ShowTip("📋 未聚焦目标窗口，已保存至剪贴板（可直接 Ctrl+V）：" . title, 2400)
                return
            }

            ; 针对 Electron / 浏览器 / 现代编辑器给予充足焦点稳定缓冲
            procName := ""
            try procName := StrLower(WinGetProcessName("ahk_id " . targetHwnd))
            if (procName == "chrome.exe" || procName == "msedge.exe" || procName == "firefox.exe"
             || procName == "code.exe" || procName == "cursor.exe" || procName == "windsurf.exe"
             || procName == "marktext.exe" || procName == "obsidian.exe" || procName == "antigravity.exe") {
                Sleep(85)
            } else {
                Sleep(40)
            }

            ; 4. 释放可能粘滞的修饰键并执行粘贴
            oldDelay := A_KeyDelay
            oldDur   := A_KeyDuration
            SetKeyDelay(25, 25)
            try {
                SendEvent("{Blind}{Ctrl Up}{Shift Up}{Alt Up}{LWin Up}{RWin Up}")
                Sleep(20)
                SendEvent("{Ctrl Down}v{Ctrl Up}")
            } finally {
                SetKeyDelay(oldDelay, oldDur)
            }

            ; 5. 保留剪贴板内容不覆盖，提示用户已粘贴且剪贴板可用
            SysUtils.ShowTip("✅ 已插入提示词（剪贴板已同步保留）：" . title, 1800)
        } finally {
            this.isPasting := false
        }
    }

    ; --- 解析 selected_prompt.json ---
    static ParseSelectionJson(rawJson) {
        res := { title: "", content: "", targetHwnd: 0 }

        try {
            html := ComObject("htmlfile")
            html.write("<meta http-equiv='X-UA-Compatible' content='IE=edge'>")
            obj := html.parentWindow.JSON.parse(rawJson)
            res.title := String(obj.title)
            res.content := String(obj.content)
            res.targetHwnd := Integer(obj.target_hwnd)
            if (res.content != "")
                return res
        }

        ; 兜底正则解析
        if RegExMatch(rawJson, 's)"title"\s*:\s*"(.*?)(?<!\\)"', &mT)
            res.title := this.UnescapeJsonStr(mT[1])
        if RegExMatch(rawJson, 's)"content"\s*:\s*"(.*?)(?<!\\)"', &mC)
            res.content := this.UnescapeJsonStr(mC[1])
        if RegExMatch(rawJson, '"target_hwnd"\s*:\s*(\d+)', &mH)
            res.targetHwnd := Integer(mH[1])

        return res
    }

    static UnescapeJsonStr(str) {
        str := StrReplace(str, "\r\n", "`r`n")
        str := StrReplace(str, "\n", "`n")
        str := StrReplace(str, "\r", "`r")
        str := StrReplace(str, "\t", "`t")
        str := StrReplace(str, '\"', '"')
        str := StrReplace(str, "\\", "\")
        return str
    }

    ; --- 校验目标窗口是否可接受自动粘贴 ---
    static IsValidPasteTarget(hwnd) {
        if (!hwnd || !WinExist("ahk_id " . hwnd))
            return false

        myPID := ProcessExist()
        try {
            if (WinGetPID("ahk_id " . hwnd) == myPID)
                return false
        } catch {
            return false
        }

        if (this.IsPromptServerWindow(hwnd))
            return false

        if !DllCall("User32\IsWindowVisible", "Ptr", hwnd)
            return false

        minMax := 0
        try minMax := WinGetMinMax("ahk_id " . hwnd)
        catch
            return false
        if (minMax == -1)
            return false

        cls := ""
        try cls := WinGetClass("ahk_id " . hwnd)
        static invalidClasses := Map(
            "Progman", true,
            "WorkerW", true,
            "Shell_TrayWnd", true,
            "Shell_SecondaryTrayWnd", true,
            "Windows.UI.Core.CoreWindow", true,
            "XamlExplorerHostIslandWindow", true,
            "MultitaskingViewFrame", true,
            "CabinetWClass", true,
            "ExploreWClass", true
        )
        if invalidClasses.Has(cls)
            return false

        return true
    }

    static IsPromptServerWindow(hwnd) {
        try {
            title := WinGetTitle("ahk_id " . hwnd)
            if InStr(title, "prompt_server")
                return true
        }
        return false
    }

    ; --- 确保本地 Python 提示词服务常驻运行 (127.0.0.1:15059) ---
    static EnsureServerRunning() {
        global PORT_PromptManager, APP_PromptServerPy
        port := IsSet(PORT_PromptManager) ? PORT_PromptManager : "15059"

        try {
            http := ComObject("WinHttp.WinHttpRequest.5.1")
            http.Open("GET", "http://127.0.0.1:" . port . "/ping", false)
            http.SetTimeouts(80, 80, 80, 120)
            http.Send()
            if (http.Status == 200)
                return true
        }

        serverScript := IsSet(APP_PromptServerPy) ? APP_PromptServerPy : (A_ScriptDir "\Z-Python\AI\prompt-manager\prompt_server.py")
        if !FileExist(serverScript)
            return false

        SplitPath(serverScript,, &workDir)
        pywExe := SysUtils.ResolveValidPythonw(workDir)

        try {
            Run('"' pywExe '" "' serverScript '"', workDir, "Hide")
            Loop 18 {
                Sleep(100)
                try {
                    http := ComObject("WinHttp.WinHttpRequest.5.1")
                    http.Open("GET", "http://127.0.0.1:" . port . "/ping", false)
                    http.SetTimeouts(80, 80, 80, 120)
                    http.Send()
                    if (http.Status == 200)
                        return true
                }
            }
        }
        return false
    }
}

; --- 全局别名供 RadialCluster 悬浮图标左键/右键调用 ---
TriggerPromptManager(*)     => PromptManager.Show(false)
OpenPromptManagerSetting(*) => PromptManager.Show(true)
````

---

### 22. `Z-Modules\SemiconductorSearch.ahk`

* **文件名**：`SemiconductorSearch.ahk`
* **相对路径**：`Z-Modules\SemiconductorSearch.ahk`
* **绝对路径**：`C:\Users\raymond\Desktop\Hotkey-R\Z-Modules\SemiconductorSearch.ahk`
* **文件类型**：AutoHotkey 脚本 (`.ahk`)
* **代码行数**：100 行

````autohotkey
#Requires AutoHotkey v2.0
; ==============================================================================
; 文件: Z-Modules\SemiconductorSearch.ahk
; 说明: 硬件工程师专属元器件与芯片资料多站点普通窗口聚合搜索 (半岛小芯 + 立创商城)
; ==============================================================================

class SemiconductorSearch {
    ; --- 返回需要在一个普通浏览器窗口中同时打开的硬件资料站点列表 ---
    ; {q} 会被替换为 URL 编码后的剪贴板关键词；剪贴板为空时自动打开 homeUrl
    static GetSites() {
        global URL_Semiee, URL_Szlcsc
        semieeHome := (IsSet(URL_Semiee) && URL_Semiee != "") ? URL_Semiee : "https://www.semiee.com/"
        szlcscHome := (IsSet(URL_Szlcsc) && URL_Szlcsc != "") ? URL_Szlcsc : "https://www.szlcsc.com/"

        return [
            {
                name: "半岛小芯",
                searchUrl: "https://www.semiee.com/search?searchModel={q}",
                homeUrl: semieeHome
            },
            {
                name: "立创商城",
                searchUrl: "https://so.szlcsc.com/global.html?k={q}",
                homeUrl: szlcscHome
            }
        ]
    }

    ; --- 获取并清洗剪贴板搜索关键词 ---
    static GetSearchQuery() {
        global g_LastCopiedText
        rawText := Trim(SysUtils.SafeGetClipboard(), " `t`r`n")
        if (rawText == "" && IsSet(g_LastCopiedText) && g_LastCopiedText != "") {
            rawText := Trim(g_LastCopiedText, " `t`r`n")
        }
        ; 将多行换行与连续空白归一化为单个空格，避免型号换行导致 URL 异常
        cleanText := RegExReplace(rawText, "\s+", " ")
        return Trim(cleanText)
    }

    ; --- 解析普通桌面浏览器可执行文件路径 ---
    static ResolveBrowserExe() {
        global PATH_Chrome, PATH_Edge
        if (IsSet(PATH_Chrome) && PATH_Chrome != "" && FileExist(PATH_Chrome))
            return PATH_Chrome

        candidates := [
            EnvGet("LOCALAPPDATA") "\Google\Chrome\Application\chrome.exe",
            EnvGet("ProgramFiles") "\Google\Chrome\Application\chrome.exe",
            EnvGet("ProgramFiles(x86)") "\Google\Chrome\Application\chrome.exe",
            (IsSet(PATH_Edge) ? PATH_Edge : ""),
            EnvGet("ProgramFiles(x86)") "\Microsoft\Edge\Application\msedge.exe",
            EnvGet("ProgramFiles") "\Microsoft\Edge\Application\msedge.exe"
        ]
        for p in candidates {
            if (p != "" && FileExist(p))
                return p
        }
        return ""
    }

    ; --- 在单个普通浏览器窗口中打开全部配置网页并执行搜索 ---
    static SearchFromClipboard(*) {
        RadialCluster.HideAll()

        browserExe := this.ResolveBrowserExe()
        if (browserExe == "") {
            SysUtils.ShowTip("❌ 未找到可用的 Chrome / Edge 浏览器", -2200)
            return
        }

        query := this.GetSearchQuery()
        encodedQuery := (query != "") ? SysUtils.UriEncode(query) : ""

        urlArgs := ""
        for site in this.GetSites() {
            targetUrl := (encodedQuery != "")
                ? StrReplace(site.searchUrl, "{q}", encodedQuery)
                : site.homeUrl
            urlArgs .= ' "' . targetUrl . '"'
        }

        newWinFlag := InStr(browserExe, "firefox.exe") ? "-new-window" : "--new-window"

        try {
            Run('"' . browserExe . '" ' . newWinFlag . urlArgs)
            if (query != "") {
                preview := (StrLen(query) > 28) ? (SubStr(query, 1, 28) . "...") : query
                SysUtils.ShowTip("🔌 硬件资料检索：" . preview, 1600)
            } else {
                SysUtils.ShowTip("🔌 已打开半岛小芯 & 立创商城首页", 1600)
            }
        } catch as err {
            SysUtils.ShowTip("❌ 打开硬件检索窗口失败：" . err.Message, -2200)
        }
    }
}

; 供 RadialCluster 与 PinnedClusterManager 调用的全局触发入口
TriggerSemiconductorSearch(*) => SemiconductorSearch.SearchFromClipboard()
````

---

### 23. `Z-Modules\SiteSearch.ahk`

* **文件名**：`SiteSearch.ahk`
* **相对路径**：`Z-Modules\SiteSearch.ahk`
* **绝对路径**：`C:\Users\raymond\Desktop\Hotkey-R\Z-Modules\SiteSearch.ahk`
* **文件类型**：AutoHotkey 脚本 (`.ahk`)
* **代码行数**：2093 行

````autohotkey
﻿#Requires AutoHotkey v2.0
; ==============================================================================
; 文件: Z-Modules\SiteSearch.ahk
; 说明: Gemini 与 ChatGPT 自动投递、全网多平台搜索调度、电商聚合比价、前后缀管理器与本地 Everything/AnyTXT
; 升级: Google Lens 统一采用方案 C (每次新建带标签页的独立 Chrome 窗口 --new-window + 精准 HWND 差集锁定)
; ==============================================================================

RecordGeminiHistory(promptContent) {
    global PATH_GeminiHistory
    if (promptContent == "")
        return
    try {
        timeStr := FormatTime(A_Now, "yyyy-MM-dd HH:mm:ss")
        sep := "================================================================================`n"
        logEntry := sep "[" timeStr "]`n" promptContent "`n`n"
        FileAppend(logEntry, PATH_GeminiHistory, "UTF-8")
    }
}

CheckBookUrlHotReload() {
    global PATH_UrlReloadFlag, URL_ZLibrary, URL_Anna, SITE_CONFIGS
    flagPath := IsSet(PATH_UrlReloadFlag) ? PATH_UrlReloadFlag : (A_ScriptDir "\Z-Config\url_reload.flag")
    if !FileExist(flagPath)
        return

    content := ""
    try content := FileRead(flagPath, "UTF-8")
    try FileDelete(flagPath)

    updatedMsgs := []
    Loop Parse, content, "`n", "`r" {
        line := Trim(A_LoopField, " `t`r`n")
        if (line == "")
            continue
        sepPos := InStr(line, "=")
        if (!sepPos)
            continue
        key := StrLower(Trim(SubStr(line, 1, sepPos - 1)))
        val := Trim(SubStr(line, sepPos + 1))
        if (val == "")
            continue

        cleanRoot := RTrim(val, "/") . "/"
        if (key == "zlibrary") {
            URL_ZLibrary := cleanRoot
            if (SITE_CONFIGS.Has("zlibrary")) {
                SITE_CONFIGS["zlibrary"].url := RTrim(cleanRoot, "/") . "/s/{q}"
            }
            updatedMsgs.Push("Z-Library -> " . cleanRoot)
        } else if (key == "anna") {
            URL_Anna := cleanRoot
            if (SITE_CONFIGS.Has("anna")) {
                SITE_CONFIGS["anna"].url := RTrim(cleanRoot, "/") . "/search?q={q}"
            }
            updatedMsgs.Push("Anna -> " . cleanRoot)
        }
    }

    if (updatedMsgs.Length > 0) {
        tipText := "🔄 AHK 网址已热更新生效："
        for msg in updatedMsgs {
            tipText .= "`n" . msg
        }
        SysUtils.ShowTip(tipText, 2400)
    }
}

CheckGeminiTriggerFlag() {
    global SITE_CONFIGS, g_LastCopiedText, g_IsTextReady

    ; 优先检测 Python 面板触发的 Z-Library / Anna 网址热同步旗语
    CheckBookUrlHotReload()

    for siteKey, cfg in SITE_CONFIGS {
        flagPath := A_ScriptDir "\Z-Python\search-info\search-add-suffix\" cfg.dir "\trigger_prompt.flag"
        
        if FileExist(flagPath) {
            try FileDelete(flagPath)

            clipText := Trim(SysUtils.SafeGetClipboard(), " `t`r`n")
            if (clipText != "") {
                g_LastCopiedText := clipText
                g_IsTextReady    := true
            }

            targetText := Trim(g_LastCopiedText != "" ? g_LastCopiedText : SysUtils.SafeGetClipboard(), " `t`r`n")
            if (targetText == "") {
                SysUtils.ShowTip("✅ 已设为激活状态（剪贴板为空，未触发跳转）", 1500)
                return
            }

            switch siteKey {
                case "gemini":
                    TriggerPromptUpload()
                case "edge":
                    TriggerEdgeSearch()
                case "firefox":
                    TriggerFirefoxSearch()
                case "quick-all":
                    TriggerQuickAllSearch()
                case "shopping":
                    TriggerShoppingSearch()
                case "zlibrary":
                    TriggerZLibrarySearch()
                case "anna":
                    TriggerAnnaSearch()
                default:
                    ExecuteSiteSearch(siteKey)
            }
            break
        }
    }
}

TriggerPromptUploadFromClipboard(*) {
    global g_LastCopiedText, g_IsTextReady
    clipText := Trim(SysUtils.SafeGetClipboard(), " `t`r`n")
    if (clipText != "") {
        g_LastCopiedText := clipText
        g_IsTextReady    := true
    }
    TriggerPromptUpload()
}

TriggerPromptUpload(*) {
    global g_LastCopiedText, g_SavedImageClip, g_LastImageCopyTime, PATH_ActivePrompt, PATH_Chrome
    RadialCluster.HideAll()
    
    srcText := (g_LastCopiedText != "") ? g_LastCopiedText : SysUtils.SafeGetClipboard()
    template := (FileExist(PATH_ActivePrompt)) ? FileRead(PATH_ActivePrompt, "UTF-8") : "{text}"
    finalText := Trim(StrReplace(template, "{text}", srcText), " `t`r`n")
    
    if (finalText != "") {
        RecordGeminiHistory(finalText)
    }
    
    existingWins := Map()
    try {
        for hwnd in WinGetList("Gemini")
            existingWins[hwnd] := true
    }
    
    Run('"' PATH_Chrome '" --new-window --app="https://gemini.google.com/app"')
    
    newHwnd := 0
    startTime := A_TickCount
    while (A_TickCount - startTime < 10000) {
        try {
            for hwnd in WinGetList("Gemini") {
                if !existingWins.Has(hwnd) {
                    newHwnd := hwnd
                    break 2  
                }
            }
        }
        Sleep(150)
    }
    
    if (newHwnd) {
        WinActivate("ahk_id " newHwnd)
        WinWaitActive("ahk_id " newHwnd, , 3)
        Sleep(2500) 
        
        Loop 3 {
            WinActivate("ahk_id " newHwnd) 
            Send("{Esc}")
            Sleep(100)
            Send("gi")
            Sleep(400)
        }
        
        oldClip := SysUtils.SafeGetClipboardAll()
        hasImg  := (g_LastImageCopyTime > 0 && (A_TickCount - g_LastImageCopyTime) < 8000)
        
        if (hasImg && g_SavedImageClip != "") {
            SysUtils.SafeSetClipboard(g_SavedImageClip)
            if ClipWait(1, 1) {
                Sleep(100)
                Send("^v")
                Sleep(2000) 
            }
        }
        
        if (finalText != "") {
            SysUtils.SafeSetClipboard(finalText)
            if ClipWait(1) {
                Sleep(100)
                Send("^v")
                Sleep(800) 
            }
        }
        
        Sleep(300)
        SysUtils.SafeSetClipboard(oldClip)
    } else {
        SysUtils.ShowTip("打开 Gemini 新窗口超时，请重试。", 2000)
    }
}

TriggerUpload(*) {
    global g_IsImageReady, g_IsTextReady, g_SavedImageClip, g_LastImageCopyTime, g_LastCopiedText, URL_Gemini, PATH_Chrome
    RadialCluster.HideAll()
    g_IsImageReady := false
    g_IsTextReady  := false
    
    try {
        SendEvent("{Blind}{Ctrl Up}{Shift Up}{Alt Up}{LWin Up}{RWin Up}")
        Sleep(30)

        oldMode := A_TitleMatchMode
        SetTitleMatchMode(2)
        targetTitle := "Gemini"
        
        if WinActive(targetTitle) {
            if !IsGeminiInputFocused() {
                Send("gi")
                Sleep(150)
                Send("^{End}")
                Sleep(60)
            }
        } else if WinExist(targetTitle) {
            WinActivate(targetTitle)
            WinWaitActive(targetTitle, , 2)
            Sleep(100)
            if !IsGeminiInputFocused() {
                Send("gi")
                Sleep(150)
                Send("^{End}")
                Sleep(60)
            }
        } else {
            browserExe := (PATH_Chrome != "" && FileExist(PATH_Chrome)) ? ('"' PATH_Chrome '"') : "chrome.exe"
            Run(browserExe ' --app="' URL_Gemini '"')
            if WinWait(targetTitle, , 6) {
                WinActivate(targetTitle)
                WinWaitActive(targetTitle, , 2)
                Sleep(2000)
                Send("{Esc}")
                Sleep(60)
                Send("gi")
                Sleep(300)
            } else {
                Sleep(1000)
            }
        }
        SetTitleMatchMode(oldMode)

        hasRecentImg := (IsSet(g_SavedImageClip) && g_SavedImageClip != "" && (g_LastImageCopyTime > 0 && (A_TickCount - g_LastImageCopyTime < 8000)))
        if (hasRecentImg) {
            SysUtils.SafeSetClipboard(g_SavedImageClip)
            ClipWait(0.5, 1)
            Sleep(80)
        } else if (SysUtils.SafeGetClipboard() == "" && IsSet(g_LastCopiedText) && g_LastCopiedText != "") {
            SysUtils.SafeSetClipboard(g_LastCopiedText)
            ClipWait(0.5, 1)
            Sleep(50)
        }

        SendEvent("{Blind}{Ctrl Down}v{Ctrl Up}")
        Sleep(200)

    } catch as err {
        MsgBox("无法启动或投递至 Gemini：`n" . err.Message, "启动错误")
    }
}

IsGeminiInputFocused() {
    try {
        uia := ComObject("{ff48dba4-60ef-4201-aa87-54103eef594e}", "{30cbe57d-d9d0-452a-ab13-7ac5ac4825ee}")
        if !uia
            return false

        pElem := 0
        ComCall(8, uia, "Ptr*", &pElem)
        if !pElem
            return false

        try {
            ctrlType := 0
            if (ComCall(21, pElem, "Int*", &ctrlType) == 0 && ctrlType == 50004)
                return true
        } finally {
            ObjRelease(pElem)
        }
    }
    return false
}

TriggerUploadNewWindow(customText := "", autoSend := false) {
    global g_LastCopiedText, g_SavedImageClip, g_LastImageCopyTime, g_IsImageReady, g_IsTextReady, URL_Gemini, PATH_Chrome
    RadialCluster.HideAll()
    g_IsImageReady := false
    g_IsTextReady  := false

    srcText := (customText != "") ? customText : ((g_LastCopiedText != "") ? g_LastCopiedText : SysUtils.SafeGetClipboard())
    hasImg  := (customText == "") && ((g_LastImageCopyTime > 0 && (A_TickCount - g_LastImageCopyTime) < 8000 && g_SavedImageClip != "")
            || DllCall("IsClipboardFormatAvailable", "UInt", 2)
            || DllCall("IsClipboardFormatAvailable", "UInt", 8)
            || DllCall("IsClipboardFormatAvailable", "UInt", 17)
            || DllCall("IsClipboardFormatAvailable", "UInt", 15))

    if (hasImg && customText == "")
        srcText := ""

    if (srcText == "" && !hasImg && SysUtils.SafeGetClipboard() == "") {
        SysUtils.ShowTip("⚠️ 剪贴板中无有效内容", 1500)
        return
    }

    existingWins := Map()
    try {
        for hwnd in WinGetList("Gemini")
            existingWins[hwnd] := true
    }

    browserExe := FileExist(PATH_Chrome) ? ('"' PATH_Chrome '"') : "chrome.exe"
    try {
        Run(browserExe ' --new-window --app="' URL_Gemini '"')
    } catch as err {
        MsgBox("无法启动 Gemini，请检查路径。`n" . URL_Gemini, "启动错误")
        return
    }

    newHwnd := 0
    startTime := A_TickCount
    while (A_TickCount - startTime < 10000) {
        try {
            for hwnd in WinGetList("Gemini") {
                if !existingWins.Has(hwnd) {
                    newHwnd := hwnd
                    break 2
                }
            }
        }
        Sleep(150)
    }

    if (newHwnd) {
        WinActivate("ahk_id " newHwnd)
        WinWaitActive("ahk_id " newHwnd, , 3)
        Sleep(2500)

        Loop 3 {
            WinActivate("ahk_id " newHwnd)
            Send("{Esc}")
            Sleep(100)
            Send("gi")
            Sleep(400)
        }

        oldClip := SysUtils.SafeGetClipboardAll()

        if (hasImg) {
            if (g_SavedImageClip != "") {
                SysUtils.SafeSetClipboard(g_SavedImageClip)
            }
            if ClipWait(1, 1) {
                Sleep(100)
                Send("^v")
                Sleep(2000)
            }
        }

        if (srcText != "") {
            SysUtils.SafeSetClipboard(srcText)
            if ClipWait(1) {
                Sleep(100)
                Send("^v")
                Sleep(800)
            }
        } else if (!hasImg && SysUtils.SafeGetClipboard() != "") {
            Send("^v")
            Sleep(400)
        }

        if (autoSend) {
            SendEvent("{Ctrl down}{Enter}{Ctrl up}")
            Sleep(400)
        }

        SysUtils.SafeSetClipboard(oldClip)
    } else {
        SysUtils.ShowTip("打开 Gemini 新窗口超时，请重试。", 2000)
    }
}

; ==============================================================================
;   【ChatGPT (OpenAI) 悬浮图标左键当前窗口投递 / 右键普通新对话投递】
; ==============================================================================

FindChatGPTWindow() {
    oldMode := A_TitleMatchMode
    SetTitleMatchMode(2)
    try {
        ; 1. 优先匹配标题包含 "ChatGPT" 的浏览器窗口
        for hwnd in WinGetList("ChatGPT") {
            if !WinExist("ahk_id " . hwnd)
                continue
            proc := ""
            try proc := StrLower(WinGetProcessName("ahk_id " . hwnd))
            if (proc == "chrome.exe" || proc == "msedge.exe" || proc == "firefox.exe") {
                return hwnd
            }
        }
        if (hwnd := WinExist("ChatGPT")) {
            return hwnd
        }

        ; 2. 兜底：ChatGPT 进入历史对话后标题会变为对话摘要，通过 UIA 探测页面 URL 是否包含 chatgpt.com
        for hwnd in WinGetList("ahk_exe chrome.exe") {
            if !WinExist("ahk_id " . hwnd)
                continue
            cls := ""
            try cls := WinGetClass("ahk_id " . hwnd)
            if (cls != "Chrome_WidgetWin_1")
                continue
            pageUrl := GetBrowserWindowUrlUia(hwnd)
            if InStr(pageUrl, "chatgpt.com") {
                return hwnd
            }
        }
    } finally {
        SetTitleMatchMode(oldMode)
    }
    return 0
}

GetBrowserWindowUrlUia(hwnd) {
    url := ""
    try {
        uia := ComObject("{ff48dba4-60ef-4201-aa87-54103eef594e}", "{30cbe57d-d9d0-452a-ab13-7ac5ac4825ee}")
        if !uia
            return ""

        pRoot := 0
        ComCall(6, uia, "Ptr", hwnd, "Ptr*", &pRoot)
        if !pRoot
            return ""

        try {
            varType := Buffer(24, 0)
            NumPut("UShort", 3, varType, 0)
            NumPut("Int", 50030, varType, 8)

            pCond := 0
            ComCall(23, uia, "Int", 30003, "Ptr", varType, "Ptr*", &pCond)
            if !pCond
                return ""

            try {
                pDoc := 0
                ComCall(5, pRoot, "Int", 4, "Ptr", pCond, "Ptr*", &pDoc)
                if !pDoc
                    return ""

                try {
                    outVar := Buffer(24, 0)
                    if (ComCall(10, pDoc, "Int", 30045, "Ptr", outVar) == 0) {
                        vt := NumGet(outVar, 0, "UShort")
                        if (vt == 8) {
                            bstr := NumGet(outVar, 8, "Ptr")
                            if (bstr) {
                                url := StrGet(bstr, "UTF-16")
                                DllCall("OleAut32\SysFreeString", "Ptr", bstr)
                            }
                        }
                    }
                } finally {
                    ObjRelease(pDoc)
                }
            } finally {
                ObjRelease(pCond)
            }
        } finally {
            ObjRelease(pRoot)
        }
    }
    return url
}

TriggerOpenAIUpload(*) {
    global g_IsImageReady, g_IsTextReady, g_SavedImageClip, g_LastImageCopyTime, g_LastCopiedText, URL_ChatGPT, PATH_Chrome
    RadialCluster.HideAll()
    g_IsImageReady := false
    g_IsTextReady  := false

    try {
        SendEvent("{Blind}{Ctrl Up}{Shift Up}{Alt Up}{LWin Up}{RWin Up}")
        Sleep(30)

        targetHwnd := FindChatGPTWindow()
        if (targetHwnd && WinExist("ahk_id " . targetHwnd)) {
            if (WinActive("A") != targetHwnd) {
                SysUtils.BringToTop(targetHwnd)
                WinActivate("ahk_id " . targetHwnd)
                WinWaitActive("ahk_id " . targetHwnd, , 2)
                Sleep(100)
            }
            SendEvent("{Shift Down}{Esc}{Shift Up}")
            Sleep(140)
            SendEvent("^{End}")
            Sleep(60)
        } else {
            existingWins := Map()
            try {
                for hwnd in WinGetList("ahk_exe chrome.exe")
                    existingWins[hwnd] := true
            }

            browserExe := (PATH_Chrome != "" && FileExist(PATH_Chrome)) ? ('"' PATH_Chrome '"') : "chrome.exe"
            Run(browserExe ' --app="' URL_ChatGPT '"')

            newHwnd := 0
            startTime := A_TickCount
            while (A_TickCount - startTime < 8000) {
                try {
                    for hwnd in WinGetList("ahk_exe chrome.exe") {
                        if !existingWins.Has(hwnd) {
                            newHwnd := hwnd
                            break 2
                        }
                    }
                }
                Sleep(120)
            }

            if (newHwnd && WinExist("ahk_id " . newHwnd)) {
                SysUtils.BringToTop(newHwnd)
                WinActivate("ahk_id " . newHwnd)
                WinWaitActive("ahk_id " . newHwnd, , 2)
                Sleep(2000)
                SendEvent("{Shift Down}{Esc}{Shift Up}")
                Sleep(200)
            } else {
                Sleep(1500)
            }
        }

        hasRecentMedia := (IsSet(g_SavedImageClip) && g_SavedImageClip != "" && (g_LastImageCopyTime > 0 && (A_TickCount - g_LastImageCopyTime < 8000)))
        if (hasRecentMedia) {
            SysUtils.SafeSetClipboard(g_SavedImageClip)
            ClipWait(0.5, 1)
            Sleep(80)
        } else if (SysUtils.SafeGetClipboard() == "" && IsSet(g_LastCopiedText) && g_LastCopiedText != "") {
            SysUtils.SafeSetClipboard(g_LastCopiedText)
            ClipWait(0.5, 1)
            Sleep(50)
        }

        SendEvent("{Blind}{Ctrl Down}v{Ctrl Up}")
        Sleep(200)
    } catch as err {
        MsgBox("无法启动或投递至 ChatGPT：`n" . err.Message, "启动错误")
    }
}

TriggerOpenAIUploadNewWindow(customText := "", autoSend := false) {
    global g_LastCopiedText, g_SavedImageClip, g_LastImageCopyTime, g_IsImageReady, g_IsTextReady, URL_ChatGPT, PATH_Chrome
    RadialCluster.HideAll()
    g_IsImageReady := false
    g_IsTextReady  := false

    hasMedia := (customText == "") && ((g_LastImageCopyTime > 0 && (A_TickCount - g_LastImageCopyTime) < 8000 && g_SavedImageClip != "")
             || DllCall("IsClipboardFormatAvailable", "UInt", 2)
             || DllCall("IsClipboardFormatAvailable", "UInt", 8)
             || DllCall("IsClipboardFormatAvailable", "UInt", 17)
             || DllCall("IsClipboardFormatAvailable", "UInt", 15))

    srcText := hasMedia ? "" : ((customText != "") ? customText : ((g_LastCopiedText != "") ? g_LastCopiedText : SysUtils.SafeGetClipboard()))

    if (srcText == "" && !hasMedia && SysUtils.SafeGetClipboard() == "") {
        SysUtils.ShowTip("⚠️ 剪贴板中无有效内容", 1500)
        return
    }

    existingWins := Map()
    try {
        for hwnd in WinGetList("ahk_exe chrome.exe")
            existingWins[hwnd] := true
    }

    browserExe := FileExist(PATH_Chrome) ? ('"' PATH_Chrome '"') : "chrome.exe"
    try {
        Run(browserExe ' --new-window --app="' URL_ChatGPT '"')
    } catch as err {
        MsgBox("无法启动 ChatGPT，请检查路径。`n" . URL_ChatGPT, "启动错误")
        return
    }

    newHwnd := 0
    startTime := A_TickCount
    while (A_TickCount - startTime < 10000) {
        try {
            for hwnd in WinGetList("ahk_exe chrome.exe") {
                if !existingWins.Has(hwnd) {
                    newHwnd := hwnd
                    break 2
                }
            }
        }
        Sleep(150)
    }

    if (newHwnd && WinExist("ahk_id " . newHwnd)) {
        SysUtils.BringToTop(newHwnd)
        WinActivate("ahk_id " newHwnd)
        WinWaitActive("ahk_id " newHwnd, , 3)
        Sleep(2200)

        Loop 2 {
            WinActivate("ahk_id " newHwnd)
            SendEvent("{Shift Down}{Esc}{Shift Up}")
            Sleep(250)
        }

        oldClip := SysUtils.SafeGetClipboardAll()

        if (hasMedia) {
            if (g_SavedImageClip != "") {
                SysUtils.SafeSetClipboard(g_SavedImageClip)
            }
            if ClipWait(1, 1) {
                Sleep(100)
                SendEvent("{Blind}{Ctrl Down}v{Ctrl Up}")
                Sleep(1600)
            }
        }

        if (srcText != "") {
            SysUtils.SafeSetClipboard(srcText)
            if ClipWait(1) {
                Sleep(100)
                SendEvent("{Blind}{Ctrl Down}v{Ctrl Up}")
                Sleep(600)
            }
        } else if (!hasMedia && SysUtils.SafeGetClipboard() != "") {
            SendEvent("{Blind}{Ctrl Down}v{Ctrl Up}")
            Sleep(400)
        }

        if (autoSend) {
            SendEvent("{Enter}")
            Sleep(400)
        }

        SysUtils.SafeSetClipboard(oldClip)
    } else {
        SysUtils.ShowTip("打开 ChatGPT 新窗口超时，请重试。", 2000)
    }
}

TriggerQuickAllSearch(*) {
    global g_LastCopiedText, PATH_Chrome, PATH_QuickAllActivePrompt, PATH_QuickAllConfig
    RadialCluster.HideAll()

    rawText := Trim(g_LastCopiedText != "" ? g_LastCopiedText : SysUtils.SafeGetClipboard(), " `t`r`n")
    if (rawText == "") {
        SysUtils.ShowTip("⚠️ 未检测到有效搜索文本", 1500)
        return
    }

    template := FileExist(PATH_QuickAllActivePrompt) ? FileRead(PATH_QuickAllActivePrompt, "UTF-8") : "{text}"
    finalQuery := Trim(StrReplace(template, "{text}", rawText), " `t`r`n")
    if (finalQuery == "")
        finalQuery := rawText

    browserExe := FileExist(PATH_Chrome) ? ('"' PATH_Chrome '"') : "chrome.exe"
    encoded := SysUtils.UriEncode(finalQuery)

    tasksFile := A_ScriptDir "\Z-Python\search-info\search-add-suffix\quick-all\quick_all_tasks.txt"
    launchedCount := 0
    geminiFound := false

    if FileExist(tasksFile) {
        content := FileRead(tasksFile, "UTF-8")
        Loop Parse, content, "`n", "`r" {
            line := Trim(A_LoopField)
            if (line == "")
                continue

            parts := StrSplit(line, "|")
            if (parts.Length < 2)
                continue

            mode := parts[1]
            rawUrl := parts[2]

            if (mode == "gemini") {
                geminiFound := true
                continue
            }

            targetUrl := StrReplace(rawUrl, "{q}", encoded)
            if (targetUrl == "")
                continue

            launchParam := (mode == "app") ? (' --new-window --app="' targetUrl '"') : (' --new-window "' targetUrl '"')
            try {
                Run(browserExe . launchParam)
                launchedCount++
                Sleep(120)
            }
        }
    } else {
        engines := LoadQuickAllEngines(PATH_QuickAllConfig)
        for eng in engines {
            if (!eng.enabled)
                continue
            if (eng.isGemini) {
                geminiFound := true
                continue
            }
            targetUrl := StrReplace(eng.url, "{q}", encoded)
            if (targetUrl == "")
                continue

            launchParam := eng.app ? (' --new-window --app="' targetUrl '"') : (' --new-window "' targetUrl '"')
            try {
                Run(browserExe . launchParam)
                launchedCount++
                Sleep(120)
            }
        }
    }

    if (geminiFound) {
        Sleep(250)
        TriggerUploadNewWindow(finalQuery, true)
        launchedCount++
    }

    if (launchedCount == 0) {
        SysUtils.ShowTip("ℹ 当前未勾选任何搜索项目，请右键图标进行勾选配置", 2000)
    } else {
        SysUtils.ShowTip("🚀 已启动 " . launchedCount . " 个搜索应用", 1500)
    }
}

LoadQuickAllEngines(cfgPath) {
    engines := []
    if !FileExist(cfgPath)
        return engines

    content := ""
    try content := FileRead(cfgPath, "UTF-8")
    if (content == "")
        return engines

    inEngines := false
    curObj := Map()
    Loop Parse, content, "`n", "`r" {
        line := Trim(A_LoopField)
        if InStr(line, '"engines"') {
            inEngines := true
            continue
        }
        if (!inEngines)
            continue

        if (line == "]" || line == "]," ) {
            inEngines := false
            break
        }

        if (line == "{" ) {
            curObj := Map("id", "", "name", "", "url", "", "app", false, "enabled", true, "is_gemini", false)
            continue
        }

        if (line == "}" || line == "}," ) {
            if (curObj.Has("id") && curObj["id"] != "") {
                engines.Push({
                    id: curObj["id"],
                    name: curObj["name"],
                    url: curObj["url"],
                    app: curObj["app"],
                    enabled: curObj["enabled"],
                    isGemini: curObj["is_gemini"] || (curObj["id"] == "gemini")
                })
            }
            curObj := Map()
            continue
        }

        if RegExMatch(line, '^"([^"]+)"\s*:\s*(.+)$', &m) {
            k := m[1]
            v := Trim(m[2], ' ,"')
            if (k == "enabled")
                curObj["enabled"] := (v == "true")
            else if (k == "app")
                curObj["app"] := (v == "true")
            else if (k == "is_gemini")
                curObj["is_gemini"] := (v == "true")
            else
                curObj[k] := v
        }
    }
    return engines
}

TriggerShoppingSearch(*) {
    global g_LastCopiedText, PATH_Chrome, PATH_ShoppingActivePrompt
    RadialCluster.HideAll()

    rawText := Trim(g_LastCopiedText != "" ? g_LastCopiedText : SysUtils.SafeGetClipboard(), " `t`r`n")
    if (rawText == "") {
        SysUtils.ShowTip("⚠️ 未检测到有效搜索文本", 1500)
        return
    }

    template := FileExist(PATH_ShoppingActivePrompt) ? FileRead(PATH_ShoppingActivePrompt, "UTF-8") : "{text}"
    finalQuery := Trim(StrReplace(template, "{text}", rawText), " `t`r`n")
    if (finalQuery == "")
        finalQuery := rawText

    encoded := SysUtils.UriEncode(finalQuery)
    browserExe := FileExist(PATH_Chrome) ? ('"' PATH_Chrome '"') : "chrome.exe"

    urlTaobao  := "https://s.taobao.com/search?q=" . encoded
    urlGoofish := "https://www.goofish.com/search?q=" . encoded
    urlJd      := "https://search.jd.com/Search?keyword=" . encoded

    try {
        Run(browserExe . ' --new-window "' . urlTaobao . '" "' . urlGoofish . '" "' . urlJd . '"')
        SysUtils.ShowTip("🛍️ 已在淘宝、闲鱼、京东并发检索: " . finalQuery, 2000)
    } catch as err {
        SysUtils.ShowTip("❌ 电商搜索启动失败: " . err.Message, 2500)
    }
}

ExecuteSiteSearch(siteKey) {
    global g_LastCopiedText, PATH_Chrome, SITE_CONFIGS
    RadialCluster.HideAll()
    if !SITE_CONFIGS.Has(siteKey)
        return

    cfg := SITE_CONFIGS[siteKey]
    rawText := Trim(g_LastCopiedText != "" ? g_LastCopiedText : SysUtils.SafeGetClipboard(), " `t`r`n")
    if (rawText == "")
        return

    template := FileExist(cfg.prompt) ? FileRead(cfg.prompt, "UTF-8") : "{text}"
    finalQuery := Trim(StrReplace(template, "{text}", rawText), " `t`r`n")

    finalUrl := ""
    if (siteKey == "google" && template == "{text}") {
        if RegExMatch(rawText, "i)^(https?:\/\/|ftp:\/\/|file:\/\/)")
            finalUrl := rawText
        else if RegExMatch(rawText, "i)^www\.[a-zA-Z0-9\-]+(\.[a-zA-Z0-9\-]+)+")
            finalUrl := "https://" rawText
    }
    
    if (finalUrl == "") {
        finalUrl := StrReplace(cfg.url, "{q}", SysUtils.UriEncode(finalQuery))
    }

    browserExe := FileExist(PATH_Chrome) ? ('"' PATH_Chrome '"') : "chrome.exe"
    launchParam := cfg.app ? (' --new-window --app="' finalUrl '"') : (' --new-window "' finalUrl '"')

    try {
        Run(browserExe launchParam)
    } catch {
        MsgBox("打开 " cfg.name " 搜索失败：`n" finalUrl, "错误")
    }
}

TriggerEdgeSearch(*) {
    global g_LastCopiedText, PATH_Edge, PATH_EdgeActivePrompt
    RadialCluster.HideAll()

    if !FileExist(PATH_Edge) {
        SysUtils.ShowTip("❌ 未找到 Edge 浏览器：`n" . PATH_Edge, 2500)
        return
    }

    rawText := Trim(g_LastCopiedText != "" ? g_LastCopiedText : SysUtils.SafeGetClipboard(), " `t`r`n")
    if (rawText == "")
        return

    template := FileExist(PATH_EdgeActivePrompt) ? FileRead(PATH_EdgeActivePrompt, "UTF-8") : "{text}"
    finalQuery := Trim(StrReplace(template, "{text}", rawText), " `t`r`n")

    if (template == "{text}") {
        if RegExMatch(rawText, "i)^(https?:\/\/|ftp:\/\/|file:\/\/)") {
            try Run('"' PATH_Edge '" --new-window "' rawText '"')
            return
        } else if RegExMatch(rawText, "i)^www\.[a-zA-Z0-9\-]+(\.[a-zA-Z0-9\-]+)+") {
            try Run('"' PATH_Edge '" --new-window "https://' rawText '"')
            return
        }
    }

    try {
        Run('"' PATH_Edge '" --new-window "? ' finalQuery '"')
    } catch as err {
        SysUtils.ShowTip("Edge 搜索启动失败: " . err.Message, 2500)
    }
}

TriggerFirefoxSearch(*) {
    global g_LastCopiedText, PATH_Firefox, PATH_FirefoxActivePrompt
    RadialCluster.HideAll()

    if !FileExist(PATH_Firefox) {
        SysUtils.ShowTip("❌ 未找到 Firefox 浏览器：`n" . PATH_Firefox, 2500)
        return
    }

    rawText := Trim(g_LastCopiedText != "" ? g_LastCopiedText : SysUtils.SafeGetClipboard(), " `t`r`n")
    if (rawText == "")
        return

    template := FileExist(PATH_FirefoxActivePrompt) ? FileRead(PATH_FirefoxActivePrompt, "UTF-8") : "{text}"
    finalQuery := Trim(StrReplace(template, "{text}", rawText), " `t`r`n")

    if (template == "{text}") {
        if RegExMatch(rawText, "i)^(https?:\/\/|ftp:\/\/|file:\/\/)") {
            try Run('"' PATH_Firefox '" -new-window "' rawText '"')
            return
        } else if RegExMatch(rawText, "i)^www\.[a-zA-Z0-9\-]+(\.[a-zA-Z0-9\-]+)+") {
            try Run('"' PATH_Firefox '" -new-window "https://' rawText '"')
            return
        }
    }

    try {
        Run('"' PATH_Firefox '" -new-window -search "' finalQuery '"')
    } catch as err {
        SysUtils.ShowTip("Firefox 搜索启动失败: " . err.Message, 2500)
    }
}

TriggerDouYinSearch(*)      => ExecuteSiteSearch("douyin")
TriggerTikTokSearch(*)      => ExecuteSiteSearch("tiktok")
TriggerXSearch(*)           => ExecuteSiteSearch("x")
TriggerRedditSearch(*)      => ExecuteSiteSearch("reddit")
TriggerBilibiliSearch(*)    => ExecuteSiteSearch("bilibili")
TriggerXiaohongshuSearch(*) => ExecuteSiteSearch("xiaohongshu")
TriggerYouTubeSearch(*)     => ExecuteSiteSearch("youtube")
TriggerGithubSearch(*)      => ExecuteSiteSearch("github")
TriggerGoogleSearch(*)      => ExecuteSiteSearch("google")
TriggerZhihuSearch(*)       => ExecuteSiteSearch("zhihu")

; ==============================================================================
;   【`+g 智能剪贴板调度：图片 -> Google Lens，文本 -> Google 搜索】
; ==============================================================================
TriggerGoogleOrLensFromClipboard(*) {
    global g_IsImageReady, g_IsTextReady, g_SavedImageClip, g_LastCopiedText
    RadialCluster.HideAll()

    ; 1. 优先检测当前剪贴板是否为图片（位图格式或复制的图片文件）
    hasClipBitmap := (DllCall("IsClipboardFormatAvailable", "UInt", 2)
                   || DllCall("IsClipboardFormatAvailable", "UInt", 8)
                   || DllCall("IsClipboardFormatAvailable", "UInt", 17))
    if (hasClipBitmap || GetClipboardImageFiles().Length > 0) {
        TriggerGoogleLensSearch(false)
        return
    }

    ; 2. 检测当前剪贴板是否为有效文本（同步更新 g_LastCopiedText 避免读取旧缓存）
    clipText := Trim(SysUtils.SafeGetClipboard(), " `t`r`n")
    if (clipText != "") {
        g_LastCopiedText := clipText
        g_IsTextReady := true
        g_IsImageReady := false
        ExecuteSiteSearch("google")
        return
    }

    ; 3. 当前剪贴板为空时，回退检查最近缓存状态
    if (g_IsImageReady && IsSet(g_SavedImageClip) && g_SavedImageClip != "") {
        TriggerGoogleLensSearch(false)
        return
    }
    if (g_IsTextReady && IsSet(g_LastCopiedText) && Trim(g_LastCopiedText, " `t`r`n") != "") {
        ExecuteSiteSearch("google")
        return
    }

    SysUtils.ShowTip("剪贴板中无有效图片或文本")
}

TriggerGoogleImageSearch(*) {
    global g_LastCopiedText, PATH_Chrome
    RadialCluster.HideAll()
    
    targetText := Trim(g_LastCopiedText != "" ? g_LastCopiedText : SysUtils.SafeGetClipboard(), " `t`r`n")
    if (targetText == "")
        return
    
    encodedQuery := SysUtils.UriEncode(targetText)
    finalUrl := "https://www.google.com/search?tbm=isch&q=" encodedQuery
    browserExe := FileExist(PATH_Chrome) ? ('"' PATH_Chrome '"') : "chrome.exe"
    
    try {
        Run(browserExe ' --new-window "' finalUrl '"')
    } catch {
        MsgBox("打开 Google 图片搜索失败：`n" finalUrl, "错误")
    }
}

TriggerZLibrarySearch(*) {
    global g_LastCopiedText, PATH_Chrome, URL_ZLibrary, PATH_ZLibraryActivePrompt
    RadialCluster.HideAll()

    clipText := Trim(SysUtils.SafeGetClipboard(), " `t`r`n")
    rawText := (clipText != "") ? clipText : Trim(g_LastCopiedText, " `t`r`n")

    baseUrl := (IsSet(URL_ZLibrary) && URL_ZLibrary != "") ? RTrim(URL_ZLibrary, "/") : "https://1lib.sk"
    browserExe := FileExist(PATH_Chrome) ? ('"' PATH_Chrome '"') : "chrome.exe"

    if (rawText == "") {
        try {
            Run(browserExe . ' --new-window "' . baseUrl . '/"')
            SysUtils.ShowTip("📚 剪贴板为空，已直接打开 Z-Library 首页", 1500)
        } catch as err {
            SysUtils.ShowTip("❌ 打开 Z-Library 失败: " . err.Message, 2000)
        }
        return
    }

    template := (IsSet(PATH_ZLibraryActivePrompt) && FileExist(PATH_ZLibraryActivePrompt))
        ? Trim(FileRead(PATH_ZLibraryActivePrompt, "UTF-8"), " `t`r`n")
        : "{text}"
    if (template == "")
        template := "{text}"

    finalQuery := InStr(template, "{text}")
        ? StrReplace(template, "{text}", rawText)
        : (rawText . " " . template)
    finalQuery := Trim(RegExReplace(finalQuery, "\s+", " "))
    if (finalQuery == "")
        finalQuery := rawText

    encodedQuery := SysUtils.UriEncode(finalQuery)
    finalUrl := baseUrl . "/s/" . encodedQuery

    try {
        Run(browserExe . ' --new-window "' . finalUrl . '"')
    } catch as err {
        SysUtils.ShowTip("❌ 打开 Z-Library 搜索失败: " . err.Message, 2500)
    }
}

OpenZLibraryHome(*) {
    global URL_ZLibrary
    RadialCluster.HideAll()
    targetUrl := (IsSet(URL_ZLibrary) && URL_ZLibrary != "") ? URL_ZLibrary : "https://1lib.sk/"
    RunChromePWA(targetUrl)
}

TriggerAnnaSearch(*) {
    global g_LastCopiedText, PATH_Chrome, URL_Anna, PATH_AnnaActivePrompt
    RadialCluster.HideAll()

    clipText := Trim(SysUtils.SafeGetClipboard(), " `t`r`n")
    rawText := (clipText != "") ? clipText : Trim(g_LastCopiedText, " `t`r`n")

    baseUrl := (IsSet(URL_Anna) && URL_Anna != "") ? RTrim(URL_Anna, "/") : "https://annas-archive.gl"
    browserExe := FileExist(PATH_Chrome) ? ('"' PATH_Chrome '"') : "chrome.exe"

    if (rawText == "") {
        try {
            Run(browserExe . ' --new-window "' . baseUrl . '/"')
            SysUtils.ShowTip("🏛️ 剪贴板为空，已直接打开 Anna's Archive 首页", 1500)
        } catch as err {
            SysUtils.ShowTip("❌ 打开 Anna's Archive 失败: " . err.Message, 2000)
        }
        return
    }

    template := (IsSet(PATH_AnnaActivePrompt) && FileExist(PATH_AnnaActivePrompt))
        ? Trim(FileRead(PATH_AnnaActivePrompt, "UTF-8"), " `t`r`n")
        : "{text}"
    if (template == "")
        template := "{text}"

    finalQuery := InStr(template, "{text}")
        ? StrReplace(template, "{text}", rawText)
        : (rawText . " " . template)
    finalQuery := Trim(RegExReplace(finalQuery, "\s+", " "))
    if (finalQuery == "")
        finalQuery := rawText

    encodedQuery := SysUtils.UriEncode(finalQuery)
    finalUrl := baseUrl . "/search?q=" . encodedQuery

    try {
        Run(browserExe . ' --new-window "' . finalUrl . '"')
    } catch as err {
        SysUtils.ShowTip("❌ 打开 Anna's Archive 搜索失败: " . err.Message, 2500)
    }
}

OpenAnnaHome(*) {
    global URL_Anna
    RadialCluster.HideAll()
    targetUrl := (IsSet(URL_Anna) && URL_Anna != "") ? URL_Anna : "https://annas-archive.gl/"
    RunChromePWA(targetUrl)
}

; ==============================================================================
;   【Google Lens 方案 C：每次新建带标签页的独立 Chrome 窗口 (--new-window)】
; ==============================================================================

GetVisibleChromiumTopWindows(browserExeName := "chrome.exe") {
    winMap := Map()
    targetExe := StrLower(Trim(browserExeName))
    try {
        for hwnd in WinGetList("ahk_class Chrome_WidgetWin_1") {
            if !WinExist("ahk_id " . hwnd)
                continue
            if !DllCall("User32\IsWindowVisible", "Ptr", hwnd)
                continue
            owner := DllCall("User32\GetWindow", "Ptr", hwnd, "UInt", 4, "Ptr")
            if (owner != 0 && DllCall("User32\IsWindowVisible", "Ptr", owner))
                continue
            proc := ""
            try proc := StrLower(WinGetProcessName("ahk_id " . hwnd))
            if (targetExe != "" && proc != targetExe)
                continue
            w := 0, h := 0
            try WinGetPos(,, &w, &h, "ahk_id " . hwnd)
            if (w >= 200 && h >= 150) {
                winMap[hwnd] := true
            }
        }
    }
    return winMap
}

IsInitialGoogleLensTitle(title) {
    low := StrLower(Trim(title))
    if (low == "")
        return true
    if InStr(low, "new tab") || InStr(low, "新标签页") || InStr(low, "lens.google.com")
        return true
    if (low == "google" || low == "google - google chrome" || low == "google lens" || low == "google lens - google chrome")
        return true
    if (InStr(low, "google search") == 1 || InStr(low, "google 搜索") == 1)
        return true
    return false
}

TriggerGoogleLensSearch(isPwa := false) {
    global g_SavedImageClip, g_IsManualShowing, PATH_Chrome, URL_GoogleLens
    RadialCluster.HideAll()

    g_IsManualShowing := true
    SetTimer(() => (g_IsManualShowing := false), -2500)

    targetImgFile := ""
    hasImg := false

    actExplorer := WinActive("ahk_class CabinetWClass")
    if (actExplorer) {
        selImgs := GetExplorerSelectedImages(actExplorer)
        if (selImgs.Length > 0) {
            targetImgFile := selImgs[1]
            hasImg := true
        }
    }

    if (!hasImg) {
        clipImgFiles := GetClipboardImageFiles()
        if (clipImgFiles.Length > 0) {
            targetImgFile := clipImgFiles[1]
            hasImg := true
        }
    }

    if (!hasImg) {
        hasImg := (DllCall("IsClipboardFormatAvailable", "UInt", 2)
                || DllCall("IsClipboardFormatAvailable", "UInt", 8)
                || DllCall("IsClipboardFormatAvailable", "UInt", 17))

        if (!hasImg && IsSet(g_SavedImageClip) && g_SavedImageClip != "") {
            SysUtils.SafeSetClipboard(g_SavedImageClip)
            hasImg := ClipWait(0.4, 1)
        }
    }

    rawText := (!hasImg) ? Trim(SysUtils.SafeGetClipboard(), " `t`r`n") : ""
    hasText := (rawText != "")

    if (!hasImg && !hasText) {
        SysUtils.ShowTip("⚠️ 剪贴板无有效图片或链接", 1500)
        return
    }

    lensMode := ""
    lensSizeInfo := ""
    if (hasImg) {
        CompressImageForGoogleLens(targetImgFile, &lensMode, &lensSizeInfo)
        Sleep(30)
        g_SavedImageClip := SysUtils.SafeGetClipboardAll()
    }

    lensUrl := (IsSet(URL_GoogleLens) && URL_GoogleLens != "") ? URL_GoogleLens : "https://lens.google.com/"
    browserExe := FileExist(PATH_Chrome) ? ('"' PATH_Chrome '"') : "chrome.exe"
    browserExeName := "chrome.exe"
    if FileExist(PATH_Chrome) {
        SplitPath(PATH_Chrome, &browserExeName)
    }

    ; 启动前采集当前所有可见顶层 Chromium 窗口句柄 (用于精准差集锁定新窗口)
    existingWins := GetVisibleChromiumTopWindows(browserExeName)

    ; Plan C: 默认使用 --new-window 新建带标签页的独立窗口
    launchParam := isPwa ? (' --new-window --app="' . lensUrl . '"') : (' --new-window "' . lensUrl . '"')

    try {
        Run(browserExe . launchParam)
    } catch as err {
        SysUtils.ShowTip("❌ 启动 Chrome 失败: " . err.Message, 2000)
        return
    }

    ; 1. 严格通过前后句柄差集锁定刚创建的新窗口
    newHwnd := 0
    startTime := A_TickCount
    while (A_TickCount - startTime < 8000) {
        curWins := GetVisibleChromiumTopWindows(browserExeName)
        for hwnd, _ in curWins {
            if !existingWins.Has(hwnd) {
                newHwnd := hwnd
                tLow := ""
                try tLow := StrLower(WinGetTitle("ahk_id " . hwnd))
                if InStr(tLow, "google") || InStr(tLow, "lens")
                    break 2
            }
        }
        if (newHwnd)
            break
        Sleep(80)
    }

    if (!newHwnd || !WinExist("ahk_id " . newHwnd)) {
        SysUtils.ShowTip("❌ 打开 Google Lens 新窗口超时", 2000)
        return
    }

    ; 2. 等待新标签页从空白页加载至 Google / Lens 页面并满足最低就绪缓冲
    loadStart := A_TickCount
    while (A_TickCount - loadStart < 6000) {
        if !WinExist("ahk_id " . newHwnd)
            return
        tLow := ""
        try tLow := StrLower(WinGetTitle("ahk_id " . newHwnd))
        if ((InStr(tLow, "google") || InStr(tLow, "lens")) && (A_TickCount - startTime >= 950))
            break
        Sleep(100)
    }

    if !WinExist("ahk_id " . newHwnd)
        return

    SysUtils.BringToTop(newHwnd)
    WinActivate("ahk_id " . newHwnd)
    WinWaitActive("ahk_id " . newHwnd, , 3)

    if (hasImg) {
        if (!DllCall("IsClipboardFormatAvailable", "UInt", 2)
         && !DllCall("IsClipboardFormatAvailable", "UInt", 8)
         && !DllCall("IsClipboardFormatAvailable", "UInt", 17)
         && !DllCall("IsClipboardFormatAvailable", "UInt", 15)) {
            if (IsSet(g_SavedImageClip) && g_SavedImageClip != "")
                SysUtils.SafeSetClipboard(g_SavedImageClip)
        }
        Sleep(500)

        initialTitle := ""
        try initialTitle := WinGetTitle("ahk_id " . newHwnd)

        Loop 4 {
            if !WinExist("ahk_id " . newHwnd)
                break

            SysUtils.BringToTop(newHwnd)
            WinActivate("ahk_id " . newHwnd)
            Sleep(80)
            SendEvent("{Blind}{Ctrl Down}v{Ctrl Up}")
            Sleep(450)

            if !WinExist("ahk_id " . newHwnd)
                break

            curTitle := ""
            try curTitle := WinGetTitle("ahk_id " . newHwnd)
            if (curTitle != "" && curTitle != initialTitle && !IsInitialGoogleLensTitle(curTitle)) {
                break
            }
        }

        if (lensMode == "ORIGINAL") {
            SysUtils.ShowTip("🚀 原图已在新窗口发送至 Google Lens (" . lensSizeInfo . ")", 2200)
        } else if (lensMode == "COMPRESSED") {
            SysUtils.ShowTip("✅ 图片已压缩至 " . lensSizeInfo . " (<1MB) 并在新窗口发送", 2200)
        }
    } else if (hasText) {
        Sleep(600)
        if WinExist("ahk_id " . newHwnd) {
            SysUtils.BringToTop(newHwnd)
            WinActivate("ahk_id " . newHwnd)
            SendEvent("{Blind}{Ctrl Down}v{Ctrl Up}")
            Sleep(200)
            SendEvent("{Enter}")
        }
    }
}

CompressImageForGoogleLens(targetImgPath := "", &outMode := "", &outSizeInfo := "") {
    global PORT_GoogleLensService
    outMode := ""
    outSizeInfo := ""
    port := IsSet(PORT_GoogleLensService) ? PORT_GoogleLensService : "15056"

    EnsureLensServerRunning()

    reqUrl := "http://127.0.0.1:" . port . "/compress_clipboard?max_kb=1024"
    if (targetImgPath != "") {
        reqUrl .= "&path=" . SysUtils.UriEncode(targetImgPath)
    }

    Loop 2 {
        try {
            http := ComObject("WinHttp.WinHttpRequest.5.1")
            http.Open("GET", reqUrl, true)
            http.SetTimeouts(500, 500, 5000, 5000)
            http.Send()
            if http.WaitForResponse(5.0) {
                status := http.Status
                resp := Trim(http.ResponseText, " `t`r`n")
                if (status == 200 && InStr(resp, "OK|") == 1) {
                    parts := StrSplit(resp, "|")
                    if (parts.Length >= 3) {
                        outMode := parts[2]
                        outSizeInfo := parts[3]
                    } else if (parts.Length == 2) {
                        outMode := "COMPRESSED"
                        outSizeInfo := parts[2]
                    }
                    return true
                }
            }
        }
        break
    }
    return false
}

RestartLensServerProcess() {
    global APP_GoogleLensServerPy
    serverScript := IsSet(APP_GoogleLensServerPy) ? APP_GoogleLensServerPy : (A_ScriptDir "\all_for_ahk\google_lens_batch\lens_server.py")
    if !FileExist(serverScript)
        return

    psKill := "Get-CimInstance Win32_Process | Where-Object { $_.CommandLine -like '*lens_server.py*' } | ForEach-Object { Stop-Process -Id $_.ProcessId -Force -ErrorAction SilentlyContinue }"
    try RunWait('powershell.exe -NoProfile -WindowStyle Hidden -Command "' . psKill . '"', , "Hide")
    Sleep(150)
    EnsureLensServerRunning()
    Sleep(300)
}

; Plan C: 保留原有全局入口名称向下兼容，全部统一启动带标签页的新独立 Chrome 窗口
TriggerGoogleLensPwa(*)     => TriggerGoogleLensSearch(false)
TriggerGoogleLensWindow(*)  => TriggerGoogleLensSearch(false)

TriggerGoogleLensCapture(*) {
    global PORT_GoogleLensService
    static isCapturing := false
    static lastCaptureReqTick := 0

    if (isCapturing)
        return

    now := A_TickCount
    if (lastCaptureReqTick > 0 && (now - lastCaptureReqTick < 900))
        return

    ; 若截图遮罩层已处于前台激活状态，直接忽略以防二次触发导致冻结或退出截图
    if WinActive("ahk_exe Snipaste.exe") || WinActive("ahk_exe PixPin.exe")
    || WinActive("ahk_exe SnippingTool.exe") || WinActive("ahk_exe SnippingToolApp.exe")
    || WinActive("ahk_exe ScreenClippingHost.exe") {
        return
    }

    isCapturing := true
    lastCaptureReqTick := now
    try {
        RadialCluster.HideAll()

        ; 等待左键物理释放，防止左键按住状态干扰 Alt+; 截图热键
        if GetKeyState("LButton", "P")
            KeyWait("LButton", "T0.25")

        ; 仅释放标准修饰键，严禁发送 {Home Up} 导致 AHK 逻辑 Home 状态与物理状态脱节
        SendEvent("{Blind}{Ctrl Up}{Shift Up}{Alt Up}")

        serverReady := EnsureLensServerRunning()
        if (!serverReady) {
            SysUtils.ShowTip("⚠️ Google Lens 后台服务启动失败", -2000)
            return
        }

        port := IsSet(PORT_GoogleLensService) ? PORT_GoogleLensService : "15056"
        res := HttpHelper.PostJson("http://127.0.0.1:" . port . "/capture", "{}", false, 800)
        if (res == "") {
            Sleep(300)
            res := HttpHelper.PostJson("http://127.0.0.1:" . port . "/capture", "{}", false, 800)
        }
        if (res == "") {
            SysUtils.ShowTip("⚠️ Google Lens 后台服务未响应 (端口 " . port . ")", -2000)
        }
    } finally {
        isCapturing := false
    }
}

ToggleGoogleLensPauseMode(*) {
    global PORT_GoogleLensService
    static isToggling := false
    if (isToggling)
        return
    isToggling := true
    try {
        RadialCluster.HideAll()
        serverReady := EnsureLensServerRunning()
        if (!serverReady) {
            SysUtils.ShowTip("⚠️ Google Lens 后台服务启动失败", -2000)
            return
        }

        port := IsSet(PORT_GoogleLensService) ? PORT_GoogleLensService : "15056"
        res := HttpHelper.PostJson("http://127.0.0.1:" . port . "/toggle_pause", "{}", false, 1200)
        if (res == "") {
            Sleep(300)
            res := HttpHelper.PostJson("http://127.0.0.1:" . port . "/toggle_pause", "{}", false, 1200)
        }
        if (res == "") {
            SysUtils.ShowTip("⚠️ Google Lens 后台服务未响应 (端口 " . port . ")", -2000)
        }
    } finally {
        isToggling := false
    }
}

OpenSitePromptManager(siteKey) {
    RadialCluster.HideAll()
    if !SITE_CONFIGS.Has(siteKey)
        return
    cfg := SITE_CONFIGS[siteKey]
    workDir := A_ScriptDir "\Z-Python\search-info\search-add-suffix\" cfg.dir "\"
    
    vbsPath := cfg.HasOwnProp("vbs") ? cfg.vbs : (workDir "run_" cfg.dir "_manager.vbs")
    if FileExist(vbsPath) {
        Run('wscript.exe "' vbsPath '"', workDir)
        return
    }

    if (cfg.HasOwnProp("bat") && FileExist(cfg.bat)) {
        Run('cmd.exe /c start "" "' cfg.bat '"', workDir, "Hide")
        return
    }

    if (cfg.HasOwnProp("py") && FileExist(cfg.py)) {
        Run('pythonw.exe "' cfg.py '"', workDir)
        return
    }

    MsgBox("找不到 " cfg.name " 提示词管理器：`n" (cfg.HasOwnProp("py") ? cfg.py : ""), "缺少文件")
}

OpenQuickAllPromptUI(*)    => OpenSitePromptManager("quick-all")
OpenGeminiPromptUI(*)      => OpenSitePromptManager("gemini")
OpenDouYinPromptUI(*)      => OpenSitePromptManager("douyin")
OpenTikTokPromptUI(*)      => OpenSitePromptManager("tiktok")
OpenXPromptUI(*)           => OpenSitePromptManager("x")
OpenRedditPromptUI(*)      => OpenSitePromptManager("reddit")
OpenBilibiliPromptUI(*)    => OpenSitePromptManager("bilibili")
OpenXiaohongshuPromptUI(*) => OpenSitePromptManager("xiaohongshu")
OpenYouTubePromptUI(*)     => OpenSitePromptManager("youtube")
OpenGithubPromptUI(*)      => OpenSitePromptManager("github")
OpenGooglePromptUI(*)      => OpenSitePromptManager("google")
OpenZhihuPromptUI(*)       => OpenSitePromptManager("zhihu")
OpenEdgePromptUI(*)        => OpenSitePromptManager("edge")
OpenFirefoxPromptUI(*)     => OpenSitePromptManager("firefox")
OpenShoppingPromptUI(*)    => OpenSitePromptManager("shopping")
OpenZLibraryPromptUI(*)    => OpenSitePromptManager("zlibrary")
OpenAnnaPromptUI(*)        => OpenSitePromptManager("anna")
OpenPromptUI(*)            => OpenSitePromptManager("gemini")

TriggerPixPin(*) {
    RadialCluster.HideAll()
    if (GetKeyState("Ctrl", "P") || GetKeyState("Shift", "P") || GetKeyState("Alt", "P"))
        SendInput("{Blind}{Ctrl Up}{Shift Up}{Alt Up}")
    SendInput("^1")
}

TriggerPowerToysOCR(*) {
    RadialCluster.HideAll()
    Sleep(60)
    SendEvent("{Blind}{Ctrl Up}{Shift Up}{Alt Up}{LWin Up}{RWin Up}")
    Sleep(30)
    SendEvent("{LWin Down}{LShift Down}")
    Sleep(30)
    SendEvent("{Blind}t")
    Sleep(30)
    SendEvent("{LShift Up}{LWin Up}")
}

TriggerSnipastePin(*) {
    RadialCluster.HideAll()
    if (GetKeyState("Ctrl", "P") || GetKeyState("Shift", "P") || GetKeyState("Alt", "P"))
        SendInput("{Blind}{Ctrl Up}{Shift Up}{Alt Up}")
    SendInput("!+;")
}

TriggerSnipasteSnip(*) {
    RadialCluster.HideAll()
    if (GetKeyState("Ctrl", "P") || GetKeyState("Shift", "P") || GetKeyState("Alt", "P"))
        SendInput("{Blind}{Ctrl Up}{Shift Up}{Alt Up}")
    SendInput("!;")
}

TriggerSnipaste(*) => TriggerSnipastePin()

; ==============================================================================
;   【剪贴板极速操作组：Copy / Paste / Backspace / Undo / Redo】
;   适配 VS Code 等 Electron/Chromium 编辑器，防止空行覆盖剪贴板，点击延长 4 秒展示
; ==============================================================================

ActivateTargetEditorWindow() {
    global g_LastActiveTargetWin

    targetHwnd := 0
    if (g_LastActiveTargetWin && WinExist("ahk_id " . g_LastActiveTargetWin)) {
        rootHwnd := DllCall("User32\GetAncestor", "Ptr", g_LastActiveTargetWin, "UInt", 2, "Ptr")
        targetHwnd := (rootHwnd && WinExist("ahk_id " . rootHwnd)) ? rootHwnd : g_LastActiveTargetWin
    }

    if (!targetHwnd || !WinExist("ahk_id " . targetHwnd)) {
        oldCoord := A_CoordModeMouse
        CoordMode("Mouse", "Screen")
        MouseGetPos(&mX, &mY)
        CoordMode("Mouse", oldCoord)
        targetHwnd := GetTargetWindowUnderMouse(mX, mY)
    }

    if (!targetHwnd || !WinExist("ahk_id " . targetHwnd)) {
        targetHwnd := WinActive("A")
    }

    if (targetHwnd && WinExist("ahk_id " . targetHwnd)) {
        wasActive := (WinActive("A") == targetHwnd)
        if (!wasActive) {
            SysUtils.BringToTop(targetHwnd)
            WinWaitActive("ahk_id " . targetHwnd, , 0.5)
        }

        procName := ""
        try procName := StrLower(WinGetProcessName("ahk_id " . targetHwnd))
        if (procName == "code.exe" || procName == "cursor.exe" || procName == "windsurf.exe"
         || procName == "marktext.exe" || procName == "obsidian.exe" || procName == "chrome.exe" || procName == "msedge.exe") {
            Sleep(wasActive ? 35 : 85)
        } else {
            Sleep(wasActive ? 15 : 35)
        }
    }
    return targetHwnd
}

SendEditorKeyChord(keys, afterDelayMs := 0) {
    oldDelay := A_KeyDelay
    oldDur   := A_KeyDuration
    SetKeyDelay(25, 25)
    try {
        SendEvent("{Blind}{Ctrl Up}{Shift Up}{Alt Up}{LWin Up}{RWin Up}")
        Sleep(15)
        SendEvent(keys)
        if (afterDelayMs > 0) {
            Sleep(afterDelayMs)
        }
    } finally {
        SetKeyDelay(oldDelay, oldDur)
    }
}

EnsureClipboardReadyForPaste() {
    global g_LastCopiedText, g_PriorClipboardText
    hasBinary := DllCall("IsClipboardFormatAvailable", "UInt", 2)
              || DllCall("IsClipboardFormatAvailable", "UInt", 8)
              || DllCall("IsClipboardFormatAvailable", "UInt", 17)
              || DllCall("IsClipboardFormatAvailable", "UInt", 15)
    if (hasBinary)
        return true

    curText := SysUtils.SafeGetClipboard()
    if (Trim(curText, " `t`r`n") != "")
        return true

    fallbackText := (g_LastCopiedText != "") ? g_LastCopiedText : Trim(g_PriorClipboardText, " `t`r`n")
    if (fallbackText != "") {
        SysUtils.SafeSetClipboard(fallbackText)
        ClipWait(0.2, 1)
        return true
    }
    return (curText != "")
}

TriggerCopyAction(*) {
    global g_LastCopiedText, g_IsTextReady, g_IsImageReady

    ActivateTargetEditorWindow()
    oldClip := SysUtils.SafeGetClipboardAll()
    SysUtils.SafeSetClipboard("")

    SendEditorKeyChord("{Ctrl Down}c{Ctrl Up}")

    if ClipWait(0.3, 1) {
        if (DllCall("IsClipboardFormatAvailable", "UInt", 2) 
         || DllCall("IsClipboardFormatAvailable", "UInt", 8) 
         || DllCall("IsClipboardFormatAvailable", "UInt", 17)
         || DllCall("IsClipboardFormatAvailable", "UInt", 15)) {
            SysUtils.ShowTip("📋 已复制内容", 1500)
        } else {
            txt := Trim(SysUtils.SafeGetClipboard(), " `t`r`n")
            if (txt != "") {
                g_LastCopiedText := txt
                g_IsTextReady := true
                g_IsImageReady := false
                SysUtils.ShowTip("📋 已复制文本", 1500)
            } else {
                ; 防止 VS Code 在空行复制出 \r\n 覆盖原有剪贴板
                SysUtils.SafeSetClipboard(oldClip)
                SysUtils.ShowTip("⚠️ 当前行为空，已保留原剪贴板", 1500)
            }
        }
    } else {
        SysUtils.SafeSetClipboard(oldClip)
        SysUtils.ShowTip("⚠️ 未选中可复制内容", 1500)
    }

    RadialCluster.ExtendDisplay(4000)
}

TriggerSelectAllCopyAction(*) {
    global g_LastCopiedText, g_IsTextReady, g_IsImageReady

    ActivateTargetEditorWindow()

    oldClip := SysUtils.SafeGetClipboardAll()
    SysUtils.SafeSetClipboard("")

    SendEditorKeyChord("{Ctrl Down}a{Ctrl Up}", 85)
    SendEditorKeyChord("{Ctrl Down}c{Ctrl Up}")

    if ClipWait(0.35, 1) {
        txt := Trim(SysUtils.SafeGetClipboard(), " `t`r`n")
        if (txt != "") {
            g_LastCopiedText := txt
            g_IsTextReady := true
            g_IsImageReady := false
            SysUtils.ShowTip("📋 已全选并复制文本", 1500)
        } else {
            ; 防止 VS Code 在空白文件全选复制出 \r\n 覆盖原有剪贴板
            SysUtils.SafeSetClipboard(oldClip)
            SysUtils.ShowTip("⚠️ 文档为空，已保留原剪贴板", 1500)
        }
    } else {
        SysUtils.SafeSetClipboard(oldClip)
        SysUtils.ShowTip("⚠️ 未检测到可复制文本", 1500)
    }

    RadialCluster.ExtendDisplay(4000)
}

TriggerPasteAction(*) {
    if !EnsureClipboardReadyForPaste() {
        SysUtils.ShowTip("⚠️ 剪贴板为空，无法粘贴", 1500)
        RadialCluster.ExtendDisplay(4000)
        return
    }

    ActivateTargetEditorWindow()
    SendEditorKeyChord("{Ctrl Down}v{Ctrl Up}")

    SysUtils.ShowTip("📋 已粘贴", 1300)
    RadialCluster.ExtendDisplay(4000)
}

TriggerSelectAllPasteAction(*) {
    if !EnsureClipboardReadyForPaste() {
        SysUtils.ShowTip("⚠️ 剪贴板为空，无法全选粘贴", 1500)
        RadialCluster.ExtendDisplay(4000)
        return
    }

    ActivateTargetEditorWindow()
    SendEditorKeyChord("{Ctrl Down}a{Ctrl Up}", 85)
    SendEditorKeyChord("{Ctrl Down}v{Ctrl Up}")

    SysUtils.ShowTip("📋 已全选并粘贴", 1300)
    RadialCluster.ExtendDisplay(4000)
}

TriggerBackspaceAction(*) {
    ActivateTargetEditorWindow()
    SendEditorKeyChord("{Backspace}")

    SysUtils.ShowTip("⌫ 已退格删除", 1300)
    RadialCluster.ExtendDisplay(4000)
}

TriggerSelectAllBackspaceAction(*) {
    ActivateTargetEditorWindow()
    SendEditorKeyChord("{Ctrl Down}a{Ctrl Up}", 85)
    SendEditorKeyChord("{Backspace}")

    SysUtils.ShowTip("🗑️ 已全选并删除", 1300)
    RadialCluster.ExtendDisplay(4000)
}

; ==============================================================================
;   【Undo / Redo 图标动作：定向送达鼠标当前所在窗口 + 防穿透 + 延长 4 秒展示】
; ==============================================================================

TriggerUndoAction(*) {
    SendUndoRedoToWindowUnderMouse(false)
}

TriggerRedoAction(*) {
    SendUndoRedoToWindowUnderMouse(true)
}

SendUndoRedoToWindowUnderMouse(isRedo := false) {
    global g_LastActiveTargetWin

    oldCoord := A_CoordModeMouse
    CoordMode("Mouse", "Screen")
    MouseGetPos(&mX, &mY)
    CoordMode("Mouse", oldCoord)

    targetHwnd := GetTargetWindowUnderMouse(mX, mY)
    if (!targetHwnd || !WinExist("ahk_id " . targetHwnd)) {
        targetHwnd := (g_LastActiveTargetWin && WinExist("ahk_id " . g_LastActiveTargetWin)) ? g_LastActiveTargetWin : WinActive("A")
    }

    procName := ""
    if (targetHwnd && WinExist("ahk_id " . targetHwnd)) {
        wasActive := (WinActive("A") == targetHwnd)
        if (!wasActive) {
            SysUtils.BringToTop(targetHwnd)
            WinWaitActive("ahk_id " . targetHwnd, , 0.5)
        }
        try procName := StrLower(WinGetProcessName("ahk_id " . targetHwnd))
        if (procName == "code.exe" || procName == "cursor.exe" || procName == "windsurf.exe"
         || procName == "marktext.exe" || procName == "obsidian.exe" || procName == "chrome.exe" || procName == "msedge.exe") {
            Sleep(wasActive ? 35 : 85)
        } else {
            Sleep(wasActive ? 15 : 35)
        }
    }

    if (!isRedo) {
        SendEditorKeyChord("{Ctrl Down}z{Ctrl Up}")
        SysUtils.ShowTip("↩️ 已发送 Undo 至当前窗口", 1300)
    } else {
        if (procName == "code.exe" || procName == "cursor.exe" || procName == "windsurf.exe"
         || procName == "marktext.exe" || procName == "obsidian.exe" || procName == "typora.exe"
         || procName == "notion.exe" || procName == "figma.exe") {
            SendEditorKeyChord("{Ctrl Down}{Shift Down}z{Shift Up}{Ctrl Up}")
        } else {
            SendEditorKeyChord("{Ctrl Down}y{Ctrl Up}")
        }
        SysUtils.ShowTip("↪️ 已发送 Redo 至当前窗口", 1300)
    }

    RadialCluster.ExtendDisplay(4000)
}

GetTargetWindowUnderMouse(screenX, screenY) {
    myPID := ProcessExist()
    desktopHwnd := 0

    static skipClasses := Map(
        "Shell_TrayWnd", true,
        "Shell_SecondaryTrayWnd", true,
        "Windows.UI.Core.CoreWindow", true,
        "XamlExplorerHostIslandWindow", true,
        "TPd6k3yfK9GC8Xa2gUWQYDbrJDfVrQmjhWd", true,
        "MultitaskingViewFrame", true,
        "ForegroundStaging", true
    )

    for hwnd in WinGetList() {
        if !WinExist("ahk_id " . hwnd)
            continue

        try {
            if (WinGetPID("ahk_id " . hwnd) == myPID)
                continue
        } catch {
            continue
        }

        if !DllCall("User32\IsWindowVisible", "Ptr", hwnd)
            continue

        minMax := 0
        try minMax := WinGetMinMax("ahk_id " . hwnd)
        catch
            continue
        if (minMax == -1)
            continue

        cloaked := 0
        DllCall("dwmapi\DwmGetWindowAttribute", "Ptr", hwnd, "UInt", 14, "UInt*", &cloaked, "UInt", 4)
        if (cloaked != 0)
            continue

        exStyle := 0
        try exStyle := WinGetExStyle("ahk_id " . hwnd)
        catch
            continue
        if ((exStyle & 0x00000080) && !(exStyle & 0x00040000))
            continue

        cls := ""
        try cls := WinGetClass("ahk_id " . hwnd)
        if skipClasses.Has(cls)
            continue

        wx := 0, wy := 0, ww := 0, wh := 0
        try WinGetPos(&wx, &wy, &ww, &wh, "ahk_id " . hwnd)
        if (ww <= 0 || wh <= 0)
            continue

        if (screenX >= wx && screenX < (wx + ww) && screenY >= wy && screenY < (wy + wh)) {
            if (cls == "Progman" || cls == "WorkerW") {
                if (!desktopHwnd)
                    desktopHwnd := hwnd
                continue
            }
            return hwnd
        }
    }

    return desktopHwnd
}

TriggerYouGlish(*) {
    global g_LastCopiedText, PATH_Chrome
    RadialCluster.HideAll()

    rawText := Trim(g_LastCopiedText != "" ? g_LastCopiedText : SysUtils.SafeGetClipboard(), " `t`r`n")
    browserExe := FileExist(PATH_Chrome) ? ('"' PATH_Chrome '"') : "chrome.exe"

    if (rawText == "") {
        try {
            Run(browserExe . ' --new-window --app="https://youglish.com/"')
        } catch as err {
            SysUtils.ShowTip("❌ 启动 YouGlish 失败: " . err.Message, 2000)
        }
        return
    }

    encoded := SysUtils.UriEncode(rawText)
    finalUrl := "https://youglish.com/pronounce/" . encoded . "/english"

    try {
        Run(browserExe . ' --new-window --app="' . finalUrl . '"')
    } catch as err {
        SysUtils.ShowTip("❌ 启动 YouGlish 失败: " . err.Message, 2000)
    }
}

TriggerEverythingSearch(*) {
    RadialCluster.HideAll()
    SearchEverythingWithClipboard()
}

SearchEverythingWithClipboard() {
    global APP_Everything, g_LastCopiedText
    if !FileExist(APP_Everything) {
        SysUtils.ShowTip("❌ 未找到 Everything 路径：`n" . APP_Everything, 2000)
        return
    }

    kw := Trim(g_LastCopiedText != "" ? g_LastCopiedText : SysUtils.SafeGetClipboard(), " `t`r`n")
    SplitPath(APP_Everything,, &workDir)

    if (kw != "") {
        Run('"' APP_Everything '" -s "' kw '"', workDir)
        targetWin := "ahk_exe Everything.exe"
        if WinWait(targetWin, , 2) {
            SysUtils.BringToTop(WinExist(targetWin))
        }
    } else {
        SysUtils.SmartRun(APP_Everything)
    }
}

TriggerAnytxtSearch(*) {
    RadialCluster.HideAll()
    SearchAnytxtWithClipboard()
}

SearchAnytxtWithClipboard() {
    global APP_Anytxt, g_LastCopiedText
    if !FileExist(APP_Anytxt) {
        SysUtils.ShowTip("❌ 未找到 AnyTXT 路径：`n" . APP_Anytxt, 2000)
        return
    }

    kw := Trim(g_LastCopiedText != "" ? g_LastCopiedText : SysUtils.SafeGetClipboard(), " `t`r`n")
    SplitPath(APP_Anytxt,, &workDir)

    if (kw != "") {
        safeKw := StrReplace(kw, '"', '\"')
        targetWin := "ahk_exe ATGUI.exe"

        try {
            Run('"' APP_Anytxt '" /s "' safeKw '"', workDir)
            if WinWait(targetWin, , 3) {
                SysUtils.BringToTop(WinExist(targetWin))
            }
        } catch as err {
            SysUtils.ShowTip("❌ AnyTXT 启动失败：" . err.Message, 2500)
        }
    } else {
        SysUtils.SmartRun(APP_Anytxt)
    }
}

TriggerBatchGoogleLens(*) {
    global PORT_GoogleLensService
    RadialCluster.HideAll()

    EnsureLensServerRunning()

    bestDir := GetBestExplorerPath()
    actExplorer := WinActive("ahk_class CabinetWClass")
    selImages := actExplorer ? GetExplorerSelectedImages(actExplorer) : []

    payload := '{"dir": "' . HttpHelper.EscapeJson(bestDir) . '"'
    if (selImages.Length > 0) {
        payload .= ', "selected": ['
        for idx, p in selImages {
            payload .= (idx > 1 ? ', "' : '"') . HttpHelper.EscapeJson(p) . '"'
        }
        payload .= ']'
    }
    payload .= '}'

    port := IsSet(PORT_GoogleLensService) ? PORT_GoogleLensService : "15056"
    res := HttpHelper.PostJson("http://127.0.0.1:" . port . "/show_menu", payload, false, 300)
    if (res == "") {
        Sleep(400)
        res := HttpHelper.PostJson("http://127.0.0.1:" . port . "/show_menu", payload, false, 300)
    }
    if (res == "") {
        SysUtils.ShowTip("⚠️ Google Lens 后台服务未响应 (端口 " . port . ")", -2000)
    }
}

EnsureLensServerRunning() {
    global PORT_GoogleLensService, APP_GoogleLensServerPy
    port := IsSet(PORT_GoogleLensService) ? PORT_GoogleLensService : "15056"

    try {
        http := ComObject("WinHttp.WinHttpRequest.5.1")
        http.Open("GET", "http://127.0.0.1:" . port . "/ping", false)
        http.SetTimeouts(80, 80, 80, 120)
        http.Send()
        if (http.Status == 200)
            return true
    }

    serverScript := IsSet(APP_GoogleLensServerPy) ? APP_GoogleLensServerPy : (A_ScriptDir "\all_for_ahk\google_lens_batch\lens_server.py")
    if !FileExist(serverScript)
        return false

    SplitPath(serverScript,, &workDir)
    pywExe := ResolveValidPythonw(workDir)

    try {
        Run('"' pywExe '" "' serverScript '"', workDir, "Hide")
        Loop 15 {
            Sleep(100)
            try {
                http := ComObject("WinHttp.WinHttpRequest.5.1")
                http.Open("GET", "http://127.0.0.1:" . port . "/ping", false)
                http.SetTimeouts(80, 80, 80, 120)
                http.Send()
                if (http.Status == 200)
                    return true
            }
        }
    }
    return true
}

ResolveValidPythonw(workDir) {
    candidates := [
        workDir "\venv\Scripts\pythonw.exe",
        A_ScriptDir "\venv\Scripts\pythonw.exe",
        A_ScriptDir "\.venv\Scripts\pythonw.exe"
    ]
    for p in candidates {
        if FileExist(p)
            return p
    }

    Loop Files, EnvGet("LOCALAPPDATA") "\Programs\Python\Python*\pythonw.exe", "D" {
        if FileExist(A_LoopFileFullPath)
            return A_LoopFileFullPath
    }
    Loop Files, "C:\Python*\pythonw.exe", "D" {
        if FileExist(A_LoopFileFullPath)
            return A_LoopFileFullPath
    }
    Loop Files, EnvGet("ProgramFiles") "\Python*\pythonw.exe", "D" {
        if FileExist(A_LoopFileFullPath)
            return A_LoopFileFullPath
    }
    return "pythonw.exe"
}

GetExplorerSelectedImages(explorerHwnd) {
    imgList := []
    if (!explorerHwnd || !WinExist("ahk_id " . explorerHwnd))
        return imgList

    try {
        shell := ComObject("Shell.Application")
        fallbackItems := ""

        for win in shell.Windows {
            if !win
                continue
            wHwnd := 0
            try wHwnd := win.HWND
            if (wHwnd != explorerHwnd)
                continue

            sel := ""
            try sel := win.Document.SelectedItems()
            if (!sel || sel.Count == 0)
                continue

            if (fallbackItems == "")
                fallbackItems := sel

            if IsExplorerTabActive(win) {
                fallbackItems := sel
                break
            }
        }

        if (fallbackItems != "") {
            for item in fallbackItems {
                p := item.Path
                if (p != "" && FileExist(p) && !InStr(FileExist(p), "D")) {
                    if RegExMatch(p, "i)\.(png|jpg|jpeg|webp|bmp|gif|jfif)$") {
                        imgList.Push(p)
                    }
                }
            }
        }
    }
    return imgList
}

GetClipboardImageFiles() {
    imgList := []
    if !DllCall("IsClipboardFormatAvailable", "UInt", 15)
        return imgList

    clipText := SysUtils.SafeGetClipboard()
    if (clipText == "")
        return imgList

    Loop Parse, clipText, "`n", "`r" {
        cleanPath := Trim(A_LoopField, ' "`t')
        if (cleanPath != "" && FileExist(cleanPath) && !InStr(FileExist(cleanPath), "D")) {
            if RegExMatch(cleanPath, "i)\.(png|jpg|jpeg|webp|bmp|gif|jfif)$") {
                imgList.Push(cleanPath)
            }
        }
    }
    return imgList
}

````

---

### 24. `Z-Modules\TranslateService.ahk`

* **文件名**：`TranslateService.ahk`
* **相对路径**：`Z-Modules\TranslateService.ahk`
* **绝对路径**：`C:\Users\raymond\Desktop\Hotkey-R\Z-Modules\TranslateService.ahk`
* **文件类型**：AutoHotkey 脚本 (`.ahk`)
* **代码行数**：294 行

````autohotkey
#Requires AutoHotkey v2.0
; ==============================================================================
; 文件: Z-Modules\TranslateService.ahk
; 说明: DeepSeek 翻译与原地替换引擎、纯英词典联动、TTS 播报与生词本原句沉淀
; ==============================================================================

; --- 划词直接翻译并替换 ---
TranslateSelected() {
    global g_TransIsBusy, g_TransTargetHwnd
    if (g_TransIsBusy)
        return
    g_TransIsBusy := true

    try {
        g_TransTargetHwnd := WinExist("A")
        text := GetSelectedTextSafely()
        if (text != "")
            DoTranslateAndReplace(text)
    } finally {
        g_TransIsBusy := false
    }
}

; --- 全文 (Ctrl+A) 翻译并替换 ---
TranslateAll() {
    global g_TransIsBusy, g_TransTargetHwnd
    if (g_TransIsBusy)
        return
    g_TransIsBusy := true

    try {
        g_TransTargetHwnd := WinExist("A")

        if GetKeyState("Shift", "P")
            KeyWait("Shift", "T0.4")
        if GetKeyState("Ctrl", "P")
            KeyWait("Ctrl", "T0.4")

        Send("{Ctrl Up}{Shift Up}{Alt Up}")
        Sleep(40)
        Send("^a")
        Sleep(150)

        text := GetSelectedTextSafely()
        if (text != "")
            DoTranslateAndReplace(text)
    } finally {
        g_TransIsBusy := false
    }
}

GetSelectedTextSafely() {
    if GetKeyState("Shift", "P")
        KeyWait("Shift", "T0.4")
    if GetKeyState("Ctrl", "P")
        KeyWait("Ctrl", "T0.4")

    Send("{Ctrl Up}{Shift Up}{Alt Up}")
    Sleep(30)

    ClipSaved := SysUtils.SafeGetClipboardAll()
    SysUtils.SafeSetClipboard("")

    Send("^c")

    if !ClipWait(0.8, 1) {
        SysUtils.SafeSetClipboard(ClipSaved)
        SysUtils.ShowTip("⚠ 未选中文本", -1500)
        return ""
    }

    return SysUtils.SafeGetClipboard()
}

DoTranslateAndReplace(text) {
    global g_TransOriginalText, g_TransTargetHwnd
    g_TransOriginalText := text

    leadWs := ""
    trailWs := ""
    if RegExMatch(text, "^([ \t\r\n]+)", &mLead)
        leadWs := mLead[1]
    if RegExMatch(text, "([ \t\r\n]+)$", &mTrail)
        trailWs := mTrail[1]

    cleanText := Trim(text, " `t`r`n")
    if (cleanText == "")
        return

    SysUtils.ShowLoading("⏳ 正在翻译...")
    resp := SendTranslateRequest("/translate", cleanText)
    SysUtils.HideLoading()

    if (resp == "") {
        SysUtils.ShowTip("❌ 连接翻译后端失败", -2500)
        return
    }

    translatedText := HttpHelper.ParseJsonResult(resp)
    if (translatedText != "") {
        finalText := leadWs . Trim(translatedText, " `t`r`n") . trailWs

        ClipSaved := SysUtils.SafeGetClipboardAll()
        SysUtils.SafeSetClipboard("")
        SysUtils.SafeSetClipboard(finalText)
        if !ClipWait(1, 1) {
            SysUtils.ShowTip("❌ 剪贴板载入失败", -2000)
            return
        }

        if (g_TransTargetHwnd && WinExist("ahk_id " . g_TransTargetHwnd)) {
            if (WinActive("A") != g_TransTargetHwnd) {
                WinActivate("ahk_id " . g_TransTargetHwnd)
                WinWaitActive("ahk_id " . g_TransTargetHwnd, , 1)
            }
        }

        Send("{Ctrl Up}{Shift Up}{Alt Up}")
        Sleep(30)
        Send("^v")

        Sleep(600)
        SysUtils.SafeSetClipboard(ClipSaved) 
        EnableUndoHook()

        SysUtils.ShowTip("✅ 已翻译并替换 (Ctrl+Z 可撤销)", -2500)
    } else {
        MsgBox("【抓到报错了】Python 后端返回信息如下：`n`n" . resp, "后端报错日志", 16)
        SysUtils.ShowTip("❌ 翻译失败: API 返回异常", -2500)
    }
}

SendTranslateRequest(endpoint, text) {
    global PORT_Translate
    safeText := HttpHelper.EscapeJson(text)
    jsonString := '{"text": "' . safeText . '"}'
    return HttpHelper.PostJson("http://127.0.0.1:" . PORT_Translate . endpoint, jsonString, false, 15000)
}

; --- Ctrl+Z 临时撤销钩子 ---
EnableUndoHook() {
    global g_TransTargetHwnd
    HotIfWinActive("ahk_id " . g_TransTargetHwnd)
    Hotkey("^z", UndoAction, "On")
    SetTimer(DisableUndoHook, -12000)
}

DisableUndoHook() {
    global g_TransTargetHwnd
    SetTimer(DisableUndoHook, 0)
    try {
        HotIfWinActive("ahk_id " . g_TransTargetHwnd)
        Hotkey("^z", "Off")
    }
}

UndoAction(ThisHotkey) {
    global g_TransTargetHwnd
    DisableUndoHook()
    
    if (g_TransTargetHwnd && WinActive("A") != g_TransTargetHwnd)
        WinActivate("ahk_id " . g_TransTargetHwnd)

    Send("{Ctrl Up}{Shift Up}{Alt Up}")
    Sleep(30)
    Send("^z")
    SysUtils.ShowTip("↩️ 已撤销并还原文本", -2000)
}

; --- DeepSeek 直接翻译悬浮窗调用 (端口 54321) ---
TriggerDeepSeekTranslate(*) {
    global g_LastCopiedText
    RadialCluster.HideAll()
    
    targetText := Trim(g_LastCopiedText != "" ? g_LastCopiedText : SysUtils.SafeGetClipboard(), " `t`r`n")
    if (targetText == "")
        return
    
    res := HttpHelper.Post("http://127.0.0.1:54321", targetText)
    if (res == "") {
        SysUtils.ShowTip("⚠️ 呼叫翻译失败，请检查 Python 后台是否已启动！")
    }
}

; --- 纯英英英词典悬浮窗调用 (端口 54325) ---
TriggerEnglishDictLookup(*) {
    global g_LastCopiedText, PORT_EnglishDict, APP_TranslatorEnPy
    RadialCluster.HideAll()
    
    targetText := Trim(g_LastCopiedText != "" ? g_LastCopiedText : SysUtils.SafeGetClipboard(), " `t`r`n")
    if (targetText == "")
        return
    
    res := HttpHelper.Post("http://127.0.0.1:" . PORT_EnglishDict, targetText)
    if (res == "") {
        ; 后台未启动时静默尝试拉起 translator-en.py
        if (IsSet(APP_TranslatorEnPy) && FileExist(APP_TranslatorEnPy)) {
            try {
                SplitPath(APP_TranslatorEnPy,, &workDir)
                pywExe := SysUtils.ResolveValidPythonw(workDir)
                Run('"' pywExe '" "' APP_TranslatorEnPy '"', workDir, "Hide")
                SysUtils.ShowTip("🚀 正在唤醒英英词典后端服务，请稍候...", -2500)
                return
            }
        }
        SysUtils.ShowTip("⚠️ 呼叫英英词典失败，请确认 translator-en.py 已运行于端口 " . PORT_EnglishDict, -2500)
    }
}

; --- 划选文本直接呼叫英英词典 (配合快捷键) ---
EnglishDictSelected() {
    text := GetSelectedTextSafely()
    if (text != "") {
        global g_LastCopiedText := text
        TriggerEnglishDictLookup()
    }
}

; --- 保存原句至生词本 (自动智能分流：中文生词本 or 纯英语境本) ---
TriggerSaveOriginal(*) {
    global g_LastCopiedText, PATH_RecordFlag, PATH_RecordFlagEn, PORT_EnglishDict
    RadialCluster.HideAll()
    
    targetSentence := Trim(g_LastCopiedText != "" ? g_LastCopiedText : SysUtils.SafeGetClipboard(), " `t`r`n")
    if (targetSentence == "") {
        SysUtils.ShowTip("⚠ 划选文本为空，未保存", -1500)
        return
    }

    targetPort := "54321"
    activeFlag := ""
    isEnglish := false

    if (IsSet(PATH_RecordFlagEn) && FileExist(PATH_RecordFlagEn)) {
        targetPort := PORT_EnglishDict
        activeFlag := PATH_RecordFlagEn
        isEnglish := true
    } else if (IsSet(PATH_RecordFlag) && FileExist(PATH_RecordFlag)) {
        targetPort := "54321"
        activeFlag := PATH_RecordFlag
        isEnglish := false
    } else {
        targetPort := "54321"
    }

    resp := HttpHelper.Post("http://127.0.0.1:" . targetPort . "/save_original", targetSentence, "text/plain;charset=UTF-8", false, 5000)
    if (resp != "") {
        if (InStr(resp, "OK") || InStr(resp, "SUCCESS")) {
            tipMsg := isEnglish ? "✅ Context saved to English Notebook!" : "✅ 原句已成功记录至生词本！"
            SysUtils.ShowTip(tipMsg, -2500)
            if (activeFlag != "" && FileExist(activeFlag)) {
                try FileDelete(activeFlag)
            }
        } else {
            SysUtils.ShowTip(resp, -2500)
        }
    } else {
        tipErr := isEnglish ? "⚠ 呼叫保存失败，请检查英英助手后台是否启动！" : "⚠ 呼叫保存失败，请检查 Python 翻译后台是否已启动！"
        SysUtils.ShowTip(tipErr, -2500)
    }
}

; --- Kokoro 与 ChatTTS 语音播报 ---
TriggerKokoroTTS(*) {
    global g_LastCopiedText, PORT_KokoroTTS
    RadialCluster.HideAll()
    
    targetText := Trim(g_LastCopiedText != "" ? g_LastCopiedText : SysUtils.SafeGetClipboard(), " `t`r`n")
    if (targetText == "")
        return
    
    resp := HttpHelper.Post("http://127.0.0.1:" . PORT_KokoroTTS . "/tts", targetText, "text/plain;charset=UTF-8", false, 5000)
    if (resp != "") {
        SysUtils.ShowTip("▶️ 已精准推送至 Kokoro TTS (端口 " . PORT_KokoroTTS . ")", -2000)
    } else {
        SysUtils.ShowTip("⚠️ 呼叫 Kokoro TTS 失败，请检查播放器是否启动！", -2500)
    }
}

TriggerChatTTS(*) {
    global g_LastCopiedText, PORT_ChatTTS
    RadialCluster.HideAll()
    
    targetText := Trim(g_LastCopiedText != "" ? g_LastCopiedText : SysUtils.SafeGetClipboard(), " `t`r`n")
    if (targetText == "")
        return
    
    resp := HttpHelper.Post("http://127.0.0.1:" . PORT_ChatTTS . "/tts", targetText, "text/plain;charset=UTF-8", false, 5000)
    if (resp != "") {
        SysUtils.ShowTip("▶️ 已精准推送至 ChatTTS (端口 " . PORT_ChatTTS . ")", -2000)
    } else {
        SysUtils.ShowTip("⚠️ 呼叫 ChatTTS 失败，请检查播放器是否启动！", -2500)
    }
}
````

---

### 25. `Z-Modules\WindowListManager.ahk`

* **文件名**：`WindowListManager.ahk`
* **相对路径**：`Z-Modules\WindowListManager.ahk`
* **绝对路径**：`C:\Users\raymond\Desktop\Hotkey-R\Z-Modules\WindowListManager.ahk`
* **文件类型**：AutoHotkey 脚本 (`.ahk`)
* **代码行数**：72 行

````autohotkey
#Requires AutoHotkey v2.0
; ==============================================================================
; 文件: Z-Modules\WindowListManager.ahk
; 说明: 桌面窗口列表管理器的 AHK 桥接调度器 (负责唤醒独立 Python 服务与传递鼠标屏幕坐标)
; ==============================================================================

class WindowListManager {
    static Show() {
        global PORT_WindowList
        RadialCluster.HideAll()

        port := IsSet(PORT_WindowList) ? PORT_WindowList : "15058"

        oldCoord := A_CoordModeMouse
        CoordMode("Mouse", "Screen")
        MouseGetPos(&mX, &mY)
        CoordMode("Mouse", oldCoord)

        payload := '{"x": ' . mX . ', "y": ' . mY . '}'
        res := HttpHelper.PostJson("http://127.0.0.1:" . port . "/show", payload, false, 200)
        if (res != "" && InStr(res, "OK"))
            return

        if this.EnsureServerRunning() {
            res2 := HttpHelper.PostJson("http://127.0.0.1:" . port . "/show", payload, false, 400)
            if (res2 != "" && InStr(res2, "OK"))
                return
        }

        SysUtils.ShowTip("?? 桌面窗口列表服务未响应 (端口 " . port . ")", -2000)
    }

    static EnsureServerRunning() {
        global PORT_WindowList, APP_WindowListServerPy
        port := IsSet(PORT_WindowList) ? PORT_WindowList : "15058"

        try {
            http := ComObject("WinHttp.WinHttpRequest.5.1")
            http.Open("GET", "http://127.0.0.1:" . port . "/ping", false)
            http.SetTimeouts(80, 80, 80, 120)
            http.Send()
            if (http.Status == 200)
                return true
        }

        serverScript := IsSet(APP_WindowListServerPy) ? APP_WindowListServerPy : (A_ScriptDir "\Z-Modules\window_list_server.py")
        if !FileExist(serverScript)
            return false

        SplitPath(serverScript,, &workDir)
        pywExe := SysUtils.ResolveValidPythonw(workDir)

        try {
            Run('"' pywExe '" "' serverScript '"', workDir, "Hide")
            Loop 18 {
                Sleep(100)
                try {
                    http := ComObject("WinHttp.WinHttpRequest.5.1")
                    http.Open("GET", "http://127.0.0.1:" . port . "/ping", false)
                    http.SetTimeouts(80, 80, 80, 120)
                    http.Send()
                    if (http.Status == 200)
                        return true
                }
            }
        }
        return false
    }
}

; 全局别名供 RadialCluster 调用
TriggerMonitorWindowList(*) => WindowListManager.Show()
````

---

### 26. `Z-Modules\WindowTileManager.ahk`

* **文件名**：`WindowTileManager.ahk`
* **相对路径**：`Z-Modules\WindowTileManager.ahk`
* **绝对路径**：`C:\Users\raymond\Desktop\Hotkey-R\Z-Modules\WindowTileManager.ahk`
* **文件类型**：AutoHotkey 脚本 (`.ahk`)
* **代码行数**：2867 行

````autohotkey
#Requires AutoHotkey v2.0
; ==============================================================================
; 文件: Z-Modules\WindowTileManager.ahk
; 说明: 桌面多窗口智能分屏平铺、新窗口自适应(支持5/6重叠分屏按激活顺序吸附)、槽位固定置顶(12px间隙/即刻疏散)、普通窗口1px间隙(6分屏左右30px间隙)、即时尺寸解绑、释放槽位优先承接与单槽位被覆盖窗口轮换
; 修复:
;   1. 彻底隔离置顶窗口所在槽位：任何窗口激活(含Win+Tab弹跳)、单槽位兜底唤醒、全槽位顺时针轮转均严禁进入置顶槽位，确保置顶窗口下方零窗口残留
;   2. 增强 TogglePinHoverWindow 置顶后的底层疏散复检，防止异步重绘窗口滞留置顶槽位
;   3. 支持 CycleSlotUnderMouse(preserveSize := true)：鼠标侧键 + 左键短击时严格保持目标窗口原有尺寸，即使存在全屏窗口也不触发自动全屏
;   4. 支持 F2+5 (5窗重叠堆叠) 与 F2+6 (6窗居中叠加，左右边缘保持30px间隙) 识别，新窗口严格按窗口激活先后顺序自动吸附对应槽位
; ==============================================================================

class WindowTileManager {
    static DEFAULT_SPLIT_MODE := 4   ; 默认分屏槽位数 (4槽位: 2×2 田字网格)
    static lastSplitModes     := Map()
    static processedHwnds     := Map()
    static pinnedWindows      := Map()   ; hwnd -> { mon: curMon, slotIdx: sIdx, slot: targetSlot, time: tick, w: cardW, h: cardH, graceTime: tick }
    static PINNED_GAP         := 12      ; 置顶卡片窗口内缩间距 (像素)
    static NORMAL_GAP         := 1       ; 普通非置顶窗口之间的物理间距 (像素)
    static SPLIT6_CENTER_GAP  := 30      ; 6槽位分屏下左右两侧窗口之间的水平间隙 (像素)

    ; 刚释放置顶的槽位记忆（确保新窗口绝对优先占领此槽位）
    static recentlyVacatedSlots := Map() ; mon -> slotIdx

    ; Win+Tab / Task View 状态捕获与槽位历史快照
    static isTaskViewActive             := false
    static taskViewTime                 := 0
    static lastActiveHwndBeforeTaskView := 0
    static lastActiveSlotBeforeTaskView := 0
    static slotTopWinBeforeTaskView     := Map() ; "mon_slotIdx" -> hwnd
    static slotLastActiveTime           := Map() ; "mon_slotIdx" -> 激活顺序时间戳

    ; 单槽位 Z-序被覆盖窗口轮换引擎状态 (` + 鼠标左键 / 侧键 + 鼠标左键短击)
    static SLOT_CYCLE_TIMEOUT_MS     := 5000 ; 超过5秒未继续点击则重置轮换快照
    static slotCycleList             := []
    static slotCycleIndex            := 0
    static slotCycleLastTick         := 0
    static slotCycleKey              := ""
    static suppressAutoResizeHwnd    := 0
    static suppressAutoResizeUntil   := 0

    ; ==========================================================================
    ;   【按槽位顺时针(左->右) / 逆时针(右->左)移动目标窗口】
    ; ==========================================================================

    static MoveWindowSlotCounterClockwise() {
        this.MoveWindowBySlotStep(-1)
    }

    static MoveWindowSlotClockwise() {
        this.MoveWindowBySlotStep(1)
    }

    static MoveWindowBySlotStep(step := 1) {
        ; 1. 优先锁定鼠标悬停下的窗口，其次回退到当前活动窗口
        oldCoord := A_CoordModeMouse
        CoordMode("Mouse", "Screen")
        MouseGetPos(&mX, &mY, &rawHwnd)
        CoordMode("Mouse", oldCoord)

        targetHwnd := 0
        if (rawHwnd) {
            rootHwnd := DllCall("User32\GetAncestor", "Ptr", rawHwnd, "UInt", 2, "Ptr")
            candHwnd := (rootHwnd && WinExist("ahk_id " . rootHwnd)) ? rootHwnd : rawHwnd
            if this.IsValidWindowForEvacuate(candHwnd)
                targetHwnd := candHwnd
        }

        if (!targetHwnd) {
            actHwnd := WinActive("A")
            if (actHwnd && this.IsValidWindowForEvacuate(actHwnd))
                targetHwnd := actHwnd
        }

        if (!targetHwnd || !WinExist("ahk_id " . targetHwnd)) {
            SysUtils.ShowTip("ℹ 当前无可用移动窗口", 1200)
            return
        }

        mon := this.GetWindowMonitor(targetHwnd)
        slots := this.GetActiveMonitorSlots(mon)
        slotCount := slots.Length
        if (slotCount < 2) {
            SysUtils.ShowTip("ℹ 当前屏幕至少需要 2 个分屏槽位", 1200)
            return
        }

        ; 2. 确定当前窗口所在槽位 (若未匹配到具体槽位则从第 1 槽位起算)
        curSlotIdx := this.GetWindowSlotIndex(targetHwnd, mon)
        if (curSlotIdx < 1 || curSlotIdx > slotCount)
            curSlotIdx := 1

        ; 3. 构造槽位循环序：横向布局(2/3/5)天然为从左到右；网格布局(4/6)映射为顺时针环形序
        order := this.BuildSlotCycleOrder(slotCount)
        posInOrder := 1
        for idx, sIdx in order {
            if (sIdx == curSlotIdx) {
                posInOrder := idx
                break
            }
        }

        nextPos := posInOrder + (step >= 0 ? 1 : -1)
        if (nextPos > order.Length)
            nextPos := 1
        else if (nextPos < 1)
            nextPos := order.Length

        targetSlotIdx := order[nextPos]
        targetSlot := slots[targetSlotIdx]

        ; 4. 若窗口处于最大化/最小化则先恢复正常态，再移动至目标槽位
        try {
            if (WinGetMinMax("ahk_id " . targetHwnd) != 0)
                WinRestore("ahk_id " . targetHwnd)

            WinMove(targetSlot.x, targetSlot.y, targetSlot.w, targetSlot.h, "ahk_id " . targetHwnd)
            this.slotLastActiveTime[mon . "_" . targetSlotIdx] := A_TickCount

            ; 同步更新置顶(Pin)窗口缓存坐标与槽位
            if (this.pinnedWindows.Has(targetHwnd)) {
                p := this.pinnedWindows[targetHwnd]
                p.mon := mon
                p.slotIdx := targetSlotIdx
                p.slot := targetSlot
                p.w := targetSlot.w
                p.h := targetSlot.h
                p.graceTime := A_TickCount + 800
            }

            SysUtils.BringToTop(targetHwnd)
            arrowIcon := (step >= 0) ? "➡️ 顺时针/右移至槽位 " : "⬅️ 逆时针/左移至槽位 "
            SysUtils.ShowTip(arrowIcon . targetSlotIdx . "/" . slotCount, 1000)
        } catch {
            SysUtils.ShowTip("❌ 移动窗口槽位失败", 1200)
        }
    }

    static BuildSlotCycleOrder(slotCount) {
        if (slotCount == 4)
            return [1, 2, 4, 3]       ; 2x2 网格：左上 -> 右上 -> 右下 -> 左下 (顺时针)
        if (slotCount == 6)
            return [1, 2, 3, 6, 5, 4] ; 2x3 网格：上排左中右 -> 下排右中左 (顺时针)

        order := []
        Loop slotCount
            order.Push(A_Index)
        return order
    }

    static GetActiveMonitorSlots(mon) {
        ; 若 WindowTileManager 内部已缓存当前屏幕槽位表则直接读取；否则按当前屏幕窗口数回退生成 2/3 分屏槽位
        if (this.HasOwnProp("monitorSlots") && IsObject(this.monitorSlots) && this.monitorSlots.Has(mon)) {
            cached := this.monitorSlots[mon]
            if (IsObject(cached) && cached.Length >= 2)
                return cached
        }

        MonitorGetWorkArea(mon, &wL, &wT, &wR, &wB)
        totalW := wR - wL
        totalH := wB - wT

        ; 检查当前屏幕是否存在已对齐的 3 槽位窗口，否则默认 2 槽位左右分屏
        count := 2
        for hwnd in WinGetList() {
            if !this.IsValidWindowForEvacuate(hwnd)
                continue
            if (this.GetWindowMonitor(hwnd) != mon)
                continue
            try {
                WinGetPos(,, &ww, , "ahk_id " . hwnd)
                if (Abs(ww - (totalW // 3)) <= 35) {
                    count := 3
                    break
                }
            }
        }

        slots := []
        slotW := totalW // count
        Loop count {
            sx := wL + (A_Index - 1) * slotW
            sw := (A_Index == count) ? (wR - sx) : slotW
            slots.Push({ x: sx, y: wT, w: sw, h: totalH })
        }
        return slots
    }

    ; ==============================================================================
    ;           【一、 系统级 ShellHook 监听与自适应 / 焦点避让 / 巡检引擎】
    ; ==============================================================================

    static InitShellHook() {
        ; 预设所有物理显示器的默认分屏状态为 4 槽位
        Loop MonitorGetCount() {
            this.lastSplitModes[A_Index] := this.DEFAULT_SPLIT_MODE
        }

        DllCall("User32\RegisterShellHookWindow", "Ptr", A_ScriptHwnd)
        static msgId := DllCall("User32\RegisterWindowMessage", "Str", "SHELLHOOK", "UInt")
        OnMessage(msgId, (wParam, lParam, *) => WindowTileManager.OnShellHook(wParam, lParam))

        ; 高频巡检：监听置顶窗口尺寸是否被手动拖拽改变
        SetTimer(() => WindowTileManager.TrackPinnedWindows(), 180)
    }

    static NotifyTaskView() {
        this.isTaskViewActive := true
        this.taskViewTime := A_TickCount

        actHwnd := WinActive("A")
        if (actHwnd && WinExist("ahk_id " . actHwnd)) {
            this.lastActiveHwndBeforeTaskView := actHwnd
            curMon := this.GetWindowMonitor(actHwnd)
            this.lastActiveSlotBeforeTaskView := this.GetWindowSlotIndex(actHwnd, curMon)
        }

        this.slotTopWinBeforeTaskView := Map()
        Loop MonitorGetCount() {
            mon := A_Index
            candidates := this.GetCandidateWindows(mon)
            for h in candidates {
                if (this.pinnedWindows.Has(h))
                    continue
                minMax := 0
                try minMax := WinGetMinMax("ahk_id " . h)
                catch
                    continue
                if (minMax != 0)
                    continue
                sIdx := this.GetWindowSlotIndex(h, mon)
                if (sIdx == 0)
                    continue
                key := mon . "_" . sIdx
                if !this.slotTopWinBeforeTaskView.Has(key) {
                    this.slotTopWinBeforeTaskView[key] := h
                }
            }
        }
    }

    static OnShellHook(wParam, lParam) {
        global g_IsScriptPaused
        if (g_IsScriptPaused || A_IsSuspended || A_IsPaused)
            return

        if (wParam == 1 && lParam) {
            ; 1 = HSHELL_WINDOWCREATED (新窗口创建自适应)
            SetTimer(() => WindowTileManager.HandleAutoTile(lParam), -40)
        } else if ((wParam == 4 || wParam == 32772) && lParam) {
            ; 4 = HSHELL_WINDOWACTIVATED, 32772 = HSHELL_RUDEAPPACTIVATED
            class := ""
            try class := WinGetClass("ahk_id " . lParam)
            if (class == "MultitaskingViewFrame" || class == "XamlExplorerHostIslandWindow" || InStr(class, "TaskView")) {
                this.NotifyTaskView()
                return
            }

            SetTimer(() => WindowTileManager.HandleWindowActivated(lParam), -50)
        }
    }

    ; --- 获取指定显示器当前所有置顶窗口占用的槽位映射 (slotIdx -> pinnedHwnd) ---
    static GetPinnedSlotMap(mon) {
        this.CleanPinnedWindows()
        pinnedSlotMap := Map()
        for pHwnd, pData in this.pinnedWindows {
            if (pData.mon == mon) {
                pinnedSlotMap[pData.slotIdx] := pHwnd
            }
        }
        return pinnedSlotMap
    }

    ; --- 从非置顶槽位中选择最优目标槽位 (优先空槽位，其次最久未使用槽位) ---
    static PickBestNonPinnedSlot(mon, slots, excludeSlotIdx := 0, excludeHwnd := 0) {
        pinnedSlotMap := this.GetPinnedSlotMap(mon)
        eligibleSlots := []
        for sIdx, s in slots {
            if (sIdx == excludeSlotIdx || pinnedSlotMap.Has(sIdx))
                continue
            eligibleSlots.Push(sIdx)
        }

        if (eligibleSlots.Length == 0)
            return 0

        candidates := this.GetCandidateWindows(mon)
        bestTargetSlotIdx := eligibleSlots[1]
        oldestTime := 0x7FFFFFFFFFFFFFFF

        for sIdx in eligibleSlots {
            sKey := mon . "_" . sIdx
            lastTime := this.slotLastActiveTime.Has(sKey) ? this.slotLastActiveTime[sKey] : 0

            hasAnyWin := false
            for h in candidates {
                if (h == excludeHwnd || this.pinnedWindows.Has(h))
                    continue
                mState := 0
                try mState := WinGetMinMax("ahk_id " . h)
                if (mState == 0 && this.GetWindowSlotIndex(h, mon) == sIdx) {
                    hasAnyWin := true
                    break
                }
            }
            if (!hasAnyWin)
                lastTime := 0

            if (lastTime < oldestTime) {
                oldestTime := lastTime
                bestTargetSlotIdx := sIdx
            }
        }
        return bestTargetSlotIdx
    }

    ; --- 巡检定时器入口 ---
    static TrackPinnedWindows() {
        global g_IsScriptPaused
        if (g_IsScriptPaused || A_IsSuspended || A_IsPaused)
            return

        if (GetKeyState("LButton", "P") || this.isTaskViewActive || WinActive("ahk_class MultitaskingViewFrame"))
            return

        this.SyncPinnedWindowsState()
    }

    ; --- 核心同步器：全量同步并纠正置顶窗口状态（在 HandleAutoTile 前会强制即时同步调用）---
    static SyncPinnedWindowsState() {
        if (this.pinnedWindows.Count == 0)
            return

        this.CleanPinnedWindows()

        for pHwnd, pData in this.pinnedWindows.Clone() {
            if !WinExist("ahk_id " . pHwnd)
                continue

            if (pData.HasOwnProp("graceTime") && A_TickCount < pData.graceTime)
                continue

            minMax := 0
            try minMax := WinGetMinMax("ahk_id " . pHwnd)
            catch {
                this.pinnedWindows.Delete(pHwnd)
                continue
            }

            if (minMax == -1)
                continue

            if (minMax == 1) {
                this.recentlyVacatedSlots[pData.mon] := pData.slotIdx
                this.UnpinWindow(pHwnd, false)
                continue
            }

            try {
                wx := 0, wy := 0, ww := 0, wh := 0
                WinGetPos(&wx, &wy, &ww, &wh, "ahk_id " . pHwnd)
                if (wx <= -1000 || wy <= -1000)
                    continue

                ; 1. 改变置顶窗口大小检测：偏差超过 18px 阈值，立刻解除置顶，并记录此槽位被释放
                if (pData.HasOwnProp("w") && pData.HasOwnProp("h")) {
                    if (Abs(ww - pData.w) > 18 || Abs(wh - pData.h) > 18) {
                        this.recentlyVacatedSlots[pData.mon] := pData.slotIdx
                        this.UnpinWindow(pHwnd, false)
                        continue
                    }
                }

                ; 2. 检查位置变动
                curMon := this.GetWindowMonitor(pHwnd)
                wL := 0, wT := 0, wR := 0, wB := 0
                if !MonitorGetWorkArea(curMon, &wL, &wT, &wR, &wB)
                    continue

                splitCount := this.lastSplitModes.Has(curMon) ? this.lastSplitModes[curMon] : this.DEFAULT_SPLIT_MODE
                slots := this.CalculateSlots(splitCount, wL, wT, wR - wL, wB - wT, (wR - wL) < (wB - wT))
                if (slots.Length == 0)
                    continue

                midX := wx + (ww // 2)
                midY := wy + (wh // 2)
                newSlotIdx := 1
                minDistSq := 0x7FFFFFFFFFFFFFFF
                for idx, s in slots {
                    sMidX := s.x + (s.w // 2)
                    sMidY := s.y + (s.h // 2)
                    d := ((midX - sMidX) ** 2) + ((midY - sMidY) ** 2)
                    if (d < minDistSq) {
                        minDistSq := d
                        newSlotIdx := idx
                    }
                }

                if (newSlotIdx != pData.slotIdx || curMon != pData.mon) {
                    this.recentlyVacatedSlots[pData.mon] := pData.slotIdx

                    pData.mon := curMon
                    pData.slotIdx := newSlotIdx
                    pData.slot := slots[newSlotIdx]
                    pData.time := A_TickCount
                    pData.graceTime := A_TickCount + 800

                    tSlot := slots[newSlotIdx]
                    cardGap := this.PINNED_GAP
                    comp := this.GetDwmFrameCompensation(pHwnd)
                    finalX := (tSlot.x + cardGap) - comp.left
                    finalY := (tSlot.y + cardGap) - comp.top
                    finalW := (tSlot.w - cardGap * 2) + comp.left + comp.right
                    finalH := (tSlot.h - cardGap * 2) + comp.top + comp.bottom
                    WinMove(finalX, finalY, finalW, finalH, "ahk_id " . pHwnd)

                    actW := 0, actH := 0
                    WinGetPos(,, &actW, &actH, "ahk_id " . pHwnd)
                    pData.w := actW
                    pData.h := actH

                    this.EvacuateSlot(curMon, newSlotIdx, pHwnd)
                }
            }
        }
    }

    ; --- 焦点切换监听：支持 Win+Tab 激活底层窗口自动转移至最久未使用的非置顶槽位，并绝对保护置顶槽位不被侵入 ---
    static HandleWindowActivated(hwnd) {
        if (!hwnd || !WinExist("ahk_id " . hwnd))
            return

        this.CleanPinnedWindows()
        if (this.pinnedWindows.Has(hwnd))
            return

        if !this.IsValidWindowForEvacuate(hwnd)
            return

        if (this.suppressAutoResizeHwnd == hwnd && A_TickCount <= this.suppressAutoResizeUntil) {
            this.suppressAutoResizeHwnd := 0
            return
        }

        minMax := 0
        try minMax := WinGetMinMax("ahk_id " . hwnd)
        catch
            return

        ; 【关键屏障 1】：若激活窗口处于最大化状态，平铺与槽位调度绝不应干涉，直接退出！
        if (minMax == 1)
            return

        ; 唤醒最小化窗口
        if (minMax == -1) {
            try WinRestore("ahk_id " . hwnd)
            Loop 12 {
                Sleep(25)
                try minMax := WinGetMinMax("ahk_id " . hwnd)
                if (minMax != -1)
                    break
            }
        }

        ; 再次校验，确保唤醒后为最大化的窗口不被降级重排
        if (minMax == 1)
            return

        curMon := this.GetWindowMonitor(hwnd)
        wL := 0, wT := 0, wR := 0, wB := 0
        if !MonitorGetWorkArea(curMon, &wL, &wT, &wR, &wB)
            return

        workW := wR - wL
        workH := wB - wT
        isVertical := (workW < workH)
        splitCount := this.lastSplitModes.Has(curMon) ? this.lastSplitModes[curMon] : this.DEFAULT_SPLIT_MODE
        slots := this.CalculateSlots(splitCount, wL, wT, workW, workH, isVertical)
        if (slots.Length <= 1)
            return

        curSlotIdx := this.GetWindowSlotIndex(hwnd, curMon)
        if (curSlotIdx == 0)
            return

        pinnedSlotMap := this.GetPinnedSlotMap(curMon)

        isFromWinTab := (this.isTaskViewActive || (this.taskViewTime > 0 && (A_TickCount - this.taskViewTime < 15000)))
        this.isTaskViewActive := false
        this.taskViewTime := 0

        slotKey := curMon . "_" . curSlotIdx
        wasCoveredBeforeTaskView := false
        if this.slotTopWinBeforeTaskView.Has(slotKey) {
            topHwndBefore := this.slotTopWinBeforeTaskView[slotKey]
            if (topHwndBefore != hwnd && WinExist("ahk_id " . topHwndBefore)) {
                wasCoveredBeforeTaskView := true
            }
        }

        ; 【核心防护 1】：只要当前窗口落在已被置顶窗口占用的槽位内（无论何种方式激活），
        ; 必须立即将其迁移至最近的非置顶空闲/最久未使用槽位，确保置顶窗口下绝无任何窗口！
        if (pinnedSlotMap.Has(curSlotIdx)) {
            bestTargetSlotIdx := this.PickBestNonPinnedSlot(curMon, slots, curSlotIdx, hwnd)
            if (bestTargetSlotIdx > 0) {
                tSlot := slots[bestTargetSlotIdx]
                comp := this.GetDwmFrameCompensation(hwnd)
                finalX := tSlot.x - comp.left
                finalY := tSlot.y - comp.top
                finalW := tSlot.w + comp.left + comp.right
                finalH := tSlot.h + comp.top + comp.bottom

                try WinMove(finalX, finalY, finalW, finalH, "ahk_id " . hwnd)
                try WinSetAlwaysOnTop(0, "ahk_id " . hwnd)
                this.BringToTop(hwnd)
                this.slotLastActiveTime[curMon . "_" . bestTargetSlotIdx] := A_TickCount
            }
            return
        }

        ; 【核心防护 2】：Win+Tab 激活普通槽位中被覆盖的窗口时，弹跳至其他非置顶槽位（绝对排除 pinnedSlotMap）
        isInRecentSlot := (curSlotIdx == this.lastActiveSlotBeforeTaskView)
        if (isFromWinTab && wasCoveredBeforeTaskView && isInRecentSlot) {
            bestTargetSlotIdx := this.PickBestNonPinnedSlot(curMon, slots, curSlotIdx, hwnd)
            if (bestTargetSlotIdx > 0) {
                tSlot := slots[bestTargetSlotIdx]
                comp := this.GetDwmFrameCompensation(hwnd)
                finalX := tSlot.x - comp.left
                finalY := tSlot.y - comp.top
                finalW := tSlot.w + comp.left + comp.right
                finalH := tSlot.h + comp.top + comp.bottom

                try WinMove(finalX, finalY, finalW, finalH, "ahk_id " . hwnd)
                try WinSetAlwaysOnTop(0, "ahk_id " . hwnd)
                this.BringToTop(hwnd)

                this.slotLastActiveTime[curMon . "_" . bestTargetSlotIdx] := A_TickCount
                return
            }
        }

        ; 窗口正常位于非置顶槽位且未被置顶遮挡时，刷新所属槽位活跃时间戳
        this.slotLastActiveTime[curMon . "_" . curSlotIdx] := A_TickCount
    }

    ; --- 新窗口智能吸附分屏：F2+5 / F2+6 重叠布局按窗口激活顺序吸附 ---
    static HandleAutoTile(hwnd) {
        if (!hwnd || !WinExist("ahk_id " . hwnd))
            return

        ; 创建新窗口瞬间立刻同步置顶窗口大小状态
        this.SyncPinnedWindowsState()

        startTime := A_TickCount
        isReady := false
        while (A_TickCount - startTime < 400) {
            if !WinExist("ahk_id " . hwnd)
                return

            if DllCall("User32\IsWindowVisible", "Ptr", hwnd) {
                try {
                    w := 0, h := 0
                    WinGetPos(,, &w, &h, "ahk_id " . hwnd)
                    if (w > 120 && h > 120) {
                        isReady := true
                        break
                    }
                }
            }
            Sleep(30)
        }

        if (!isReady || !this.IsValidNewWindow(hwnd))
            return

        if this.processedHwnds.Has(hwnd)
            return
        this.processedHwnds[hwnd] := A_TickCount

        now := A_TickCount
        for h, t in this.processedHwnds {
            if (now - t > 15000)
                this.processedHwnds.Delete(h)
        }

        targetMon := this.GetCurrentMouseMonitor()
        wL := 0, wT := 0, wR := 0, wB := 0
        if !MonitorGetWorkArea(targetMon, &wL, &wT, &wR, &wB)
            return

        workW := wR - wL
        workH := wB - wT

        visibleWins := []
        dominantMode := this.DetectDominantMode(targetMon, hwnd, &visibleWins)
        this.lastSplitModes[targetMon] := dominantMode

        if (dominantMode == 1) {
            try WinMove(wL + (workW // 4), wT + (workH // 4), workW // 2, workH // 2, "ahk_id " . hwnd)
            try WinMaximize("ahk_id " . hwnd)
            SetTimer(() => WindowTileManager.EnforcePosition(hwnd, 0, 0, 0, 0, 1), -250)
            return
        }

        slots := this.CalculateSlots(dominantMode, wL, wT, workW, workH, (workW < workH))
        slotCount := slots.Length
        if (slotCount == 0)
            return

        pinnedOccupiedSlots := this.GetPinnedSlotMap(targetMon)
        isOverlappingMode := (dominantMode == 5 || dominantMode == 6)

        slotTopRank := Map()
        occupiedMap := Map()

        for zIdx, exHwnd in visibleWins {
            if (this.pinnedWindows.Has(exHwnd))
                continue

            try {
                bestSlot := this.GetWindowSlotIndex(exHwnd, targetMon, dominantMode)
                if (bestSlot == 0)
                    continue

                ex := 0, ey := 0, ew := 0, eh := 0
                WinGetPos(&ex, &ey, &ew, &eh, "ahk_id " . exHwnd)
                tSlot := slots[bestSlot]

                if (isOverlappingMode) {
                    ; 重叠布局下通过中心点对齐容差与宽高比例精准识别槽位占用
                    sMidX := tSlot.x + (tSlot.w // 2)
                    sMidY := tSlot.y + (tSlot.h // 2)
                    wMidX := ex + (ew // 2)
                    wMidY := ey + (eh // 2)
                    if (Abs(wMidX - sMidX) > 75 || Abs(wMidY - sMidY) > 75) {
                        if (ew < tSlot.w * 0.65 || eh < tSlot.h * 0.65)
                            continue
                    }
                } else {
                    if (ew < tSlot.w * 0.70 || eh < tSlot.h * 0.70)
                        continue
                }

                occupiedMap[bestSlot] := true
                if !slotTopRank.Has(bestSlot) {
                    slotTopRank[bestSlot] := zIdx
                }

                ; 若某槽位尚无激活时间记录（如脚本刚重载），按当前 Z 序补全激活先后基线
                sKey := targetMon . "_" . bestSlot
                if !this.slotLastActiveTime.Has(sKey) {
                    this.slotLastActiveTime[sKey] := now - (zIdx * 100)
                }
            }
        }

        chosenSlotIdx := 0

        ; 规则 1：优先承接刚因“尺寸改变”或“解绑/移动”释放出的旧置顶槽位
        if (this.recentlyVacatedSlots.Has(targetMon)) {
            vacatedSlot := this.recentlyVacatedSlots[targetMon]
            this.recentlyVacatedSlots.Delete(targetMon)
            if (!pinnedOccupiedSlots.Has(vacatedSlot) && vacatedSlot <= slotCount) {
                chosenSlotIdx := vacatedSlot
            }
        }

        ; 规则 2：分配至未被占领且未置顶的空闲槽位
        ;   - F2+5 (5窗堆叠) 按从右至左叠放序列 (5 -> 4 -> 3 -> 2 -> 1) 顺延补位
        ;   - 其余布局按标准槽位序 (1 -> N) 补位
        if (chosenSlotIdx == 0) {
            if (dominantMode == 5) {
                Loop slotCount {
                    sIdx := slotCount - A_Index + 1
                    if (!occupiedMap.Has(sIdx) && !pinnedOccupiedSlots.Has(sIdx)) {
                        chosenSlotIdx := sIdx
                        break
                    }
                }
            } else {
                for sIdx, s in slots {
                    if (!occupiedMap.Has(sIdx) && !pinnedOccupiedSlots.Has(sIdx)) {
                        chosenSlotIdx := sIdx
                        break
                    }
                }
            }
        }

        ; 规则 3：槽位全满时
        ;   - F2+5 / F2+6 重叠布局：严格按窗口激活顺序 (最早激活的槽位最先被新窗口吸附替换，形成循环激活队列)
        ;   - 常规平铺布局：按 Z 序最久未置顶 (LRU) 覆盖非置顶槽位
        if (chosenSlotIdx == 0) {
            if (isOverlappingMode) {
                oldestActiveTime := 0x7FFFFFFFFFFFFFFF
                oldestZRank := -1
                for sIdx, s in slots {
                    if pinnedOccupiedSlots.Has(sIdx)
                        continue
                    sKey := targetMon . "_" . sIdx
                    actTime := this.slotLastActiveTime.Has(sKey) ? this.slotLastActiveTime[sKey] : 0
                    zRank := slotTopRank.Has(sIdx) ? slotTopRank[sIdx] : 999999
                    if (actTime < oldestActiveTime || (actTime == oldestActiveTime && zRank > oldestZRank)) {
                        oldestActiveTime := actTime
                        oldestZRank := zRank
                        chosenSlotIdx := sIdx
                    }
                }
            } else {
                maxRank := -1
                for sIdx, s in slots {
                    if pinnedOccupiedSlots.Has(sIdx)
                        continue
                    rank := slotTopRank.Has(sIdx) ? slotTopRank[sIdx] : 999999
                    if (rank > maxRank) {
                        maxRank := rank
                        chosenSlotIdx := sIdx
                    }
                }
            }

            if (chosenSlotIdx == 0) {
                for sIdx, s in slots {
                    if !pinnedOccupiedSlots.Has(sIdx) {
                        chosenSlotIdx := sIdx
                        break
                    }
                }
            }
        }

        if (chosenSlotIdx == 0)
            chosenSlotIdx := slotCount

        minMax := 0
        try minMax := WinGetMinMax("ahk_id " . hwnd)
        if (minMax != 0) {
            try WinRestore("ahk_id " . hwnd)
            Sleep(20)
        }

        targetSlot := slots[chosenSlotIdx]
        comp := this.GetDwmFrameCompensation(hwnd)
        finalX := targetSlot.x - comp.left
        finalY := targetSlot.y - comp.top
        finalW := targetSlot.w + comp.left + comp.right
        finalH := targetSlot.h + comp.top + comp.bottom

        try WinMove(finalX, finalY, finalW, finalH, "ahk_id " . hwnd)
        this.BringToTop(hwnd)
        this.slotLastActiveTime[targetMon . "_" . chosenSlotIdx] := A_TickCount

        SetTimer(() => WindowTileManager.EnforcePosition(hwnd, finalX, finalY, finalW, finalH, dominantMode), -250)
    }

    ; ==============================================================================
    ;           【二、 F2 + 鼠标左/右键：卡片式置顶与即时置底疏散引擎】
    ; ==============================================================================

    static TogglePinHoverWindow() {
        this.CleanPinnedWindows()

        MouseGetPos(,, &rawHwnd)
        if !rawHwnd
            return

        hoverWin := DllCall("User32\GetAncestor", "Ptr", rawHwnd, "UInt", 2, "Ptr")
        if !hoverWin || !WinExist("ahk_id " . hoverWin)
            hoverWin := rawHwnd

        if !this.IsValidWindowForEvacuate(hoverWin)
            return

        if (this.pinnedWindows.Has(hoverWin)) {
            this.UnpinWindow(hoverWin, true)
            return
        }

        targetMon := this.GetWindowMonitor(hoverWin)
        wL := 0, wT := 0, wR := 0, wB := 0
        if !MonitorGetWorkArea(targetMon, &wL, &wT, &wR, &wB)
            return

        workW := wR - wL
        workH := wB - wT
        isVertical := (workW < workH)

        splitCount := this.lastSplitModes.Has(targetMon) ? this.lastSplitModes[targetMon] : 0
        if (splitCount <= 0) {
            visibleWins := []
            splitCount := this.DetectDominantMode(targetMon, hoverWin, &visibleWins)
            this.lastSplitModes[targetMon] := splitCount
        }

        maxQuota := (splitCount >= 2) ? (splitCount - 1) : 0
        if (maxQuota <= 0)
            return

        slots := this.CalculateSlots(splitCount, wL, wT, workW, workH, isVertical)
        if (slots.Length == 0)
            return

        chosenSlotIdx := this.GetWindowSlotIndex(hoverWin, targetMon)
        if (chosenSlotIdx == 0)
            chosenSlotIdx := 1

        pinnedOnMon := []
        for h, data in this.pinnedWindows {
            if (data.mon == targetMon)
                pinnedOnMon.Push({ hwnd: h, data: data })
        }

        if (pinnedOnMon.Length >= maxQuota) {
            oldestHwnd := 0
            oldestTime := 0x7FFFFFFFFFFFFFFF
            for item in pinnedOnMon {
                if (item.data.time < oldestTime) {
                    oldestTime := item.data.time
                    oldestHwnd := item.hwnd
                }
            }
            if (oldestHwnd)
                this.UnpinWindow(oldestHwnd, true)
        } else {
            for item in pinnedOnMon {
                if (item.data.slotIdx == chosenSlotIdx) {
                    this.UnpinWindow(item.hwnd, true)
                    break
                }
            }
        }

        minMax := 0
        try minMax := WinGetMinMax("ahk_id " . hoverWin)
        if (minMax != 0) {
            try WinRestore("ahk_id " . hoverWin)
            Sleep(20)
        }

        targetSlot := slots[chosenSlotIdx]
        cardGap := this.PINNED_GAP
        slotX := targetSlot.x + cardGap
        slotY := targetSlot.y + cardGap
        slotW := targetSlot.w - (cardGap * 2)
        slotH := targetSlot.h - (cardGap * 2)

        comp := this.GetDwmFrameCompensation(hoverWin)
        finalX := slotX - comp.left
        finalY := slotY - comp.top
        finalW := slotW + comp.left + comp.right
        finalH := slotH + comp.top + comp.bottom

        try WinMove(finalX, finalY, finalW, finalH, "ahk_id " . hoverWin)
        try WinSetAlwaysOnTop(1, "ahk_id " . hoverWin)
        this.BringToTop(hoverWin)

        Sleep(35)
        actW := slotW, actH := slotH
        try WinGetPos(,, &actW, &actH, "ahk_id " . hoverWin)

        this.pinnedWindows[hoverWin] := {
            mon: targetMon,
            slotIdx: chosenSlotIdx,
            slot: targetSlot,
            time: A_TickCount,
            w: actW,
            h: actH,
            graceTime: A_TickCount + 600
        }

        this.slotLastActiveTime[targetMon . "_" . chosenSlotIdx] := A_TickCount
        this.EvacuateSlot(targetMon, chosenSlotIdx, hoverWin)

        ; 延迟复检一次，防止 Electron/浏览器等异步重绘窗口在首轮疏散后残留在置顶槽位下
        SetTimer(() => WindowTileManager.EvacuateSlot(targetMon, chosenSlotIdx, hoverWin), -120)
    }

    static UnpinWindow(hwnd, restoreSlotSize := true) {
        if !this.pinnedWindows.Has(hwnd)
            return

        data := this.pinnedWindows[hwnd]
        this.pinnedWindows.Delete(hwnd)

        if !WinExist("ahk_id " . hwnd)
            return

        try WinSetAlwaysOnTop(0, "ahk_id " . hwnd)

        if (restoreSlotSize && data.HasOwnProp("slot")) {
            s := data.slot
            comp := this.GetDwmFrameCompensation(hwnd)
            finalX := s.x - comp.left
            finalY := s.y - comp.top
            finalW := s.w + comp.left + comp.right
            finalH := s.h + comp.top + comp.bottom
            try WinMove(finalX, finalY, finalW, finalH, "ahk_id " . hwnd)
        }
    }

    static EvacuateSlot(targetMon, fromSlotIdx, pinnedHwnd) {
        if (!pinnedHwnd || !WinExist("ahk_id " . pinnedHwnd) || !this.pinnedWindows.Has(pinnedHwnd))
            return

        wL := 0, wT := 0, wR := 0, wB := 0
        if !MonitorGetWorkArea(targetMon, &wL, &wT, &wR, &wB)
            return

        workW := wR - wL
        workH := wB - wT
        isVertical := (workW < workH)
        splitCount := this.lastSplitModes.Has(targetMon) ? this.lastSplitModes[targetMon] : this.DEFAULT_SPLIT_MODE
        slots := this.CalculateSlots(splitCount, wL, wT, workW, workH, isVertical)
        if (slots.Length == 0)
            return

        pinnedSlotMap := this.GetPinnedSlotMap(targetMon)

        freeSlotIndices := []
        for sIdx, s in slots {
            if !pinnedSlotMap.Has(sIdx)
                freeSlotIndices.Push(sIdx)
        }

        if (freeSlotIndices.Length == 0)
            return

        candidates := this.GetCandidateWindows(targetMon)
        if (candidates.Length == 0)
            return

        for h in candidates {
            if (h == pinnedHwnd || this.pinnedWindows.Has(h))
                continue

            ; 最大化窗口绝对不参与槽位避让挤压
            minMax := 0
            try minMax := WinGetMinMax("ahk_id " . h)
            catch
                continue
            if (minMax == 1)
                continue

            try {
                bestSlot := this.GetWindowSlotIndex(h, targetMon)

                if (bestSlot == fromSlotIdx) {
                    targetSlotIdx := freeSlotIndices[1]
                    minDistSq := 0x7FFFFFFFFFFFFFFF
                    oMidX := slots[fromSlotIdx].x + (slots[fromSlotIdx].w // 2)
                    oMidY := slots[fromSlotIdx].y + (slots[fromSlotIdx].h // 2)

                    for candIdx in freeSlotIndices {
                        tMidX := slots[candIdx].x + (slots[candIdx].w // 2)
                        tMidY := slots[candIdx].y + (slots[candIdx].h // 2)
                        d := ((oMidX - tMidX) ** 2) + ((oMidY - tMidY) ** 2)
                        if (d < minDistSq) {
                            minDistSq := d
                            targetSlotIdx := candIdx
                        }
                    }

                    if (minMax == -1) {
                        try WinRestore("ahk_id " . h)
                        Sleep(20)
                    }

                    tSlot := slots[targetSlotIdx]
                    comp := this.GetDwmFrameCompensation(h)
                    finalX := tSlot.x - comp.left
                    finalY := tSlot.y - comp.top
                    finalW := tSlot.w + comp.left + comp.right
                    finalH := tSlot.h + comp.top + comp.bottom

                    try WinMove(finalX, finalY, finalW, finalH, "ahk_id " . h)

                    DllCall("User32\SetWindowPos", "Ptr", h, "Ptr", 1, "Int", 0, "Int", 0, "Int", 0, "Int", 0, "UInt", 0x0013)
                }
            }
        }

        if WinExist("ahk_id " . pinnedHwnd) {
            try WinSetAlwaysOnTop(1, "ahk_id " . pinnedHwnd)
            this.BringToTop(pinnedHwnd)
        }
    }

    static EvacuateUnderPinnedWindows() {
        this.CleanPinnedWindows()
        curMon := this.GetCurrentMouseMonitor()

        pinnedSlotMap := this.GetPinnedSlotMap(curMon)
        if (pinnedSlotMap.Count == 0) {
            this.CycleAllSlotsClockwise()
            return
        }

        wL := 0, wT := 0, wR := 0, wB := 0
        if !MonitorGetWorkArea(curMon, &wL, &wT, &wR, &wB)
            return

        workW := wR - wL
        workH := wB - wT
        isVertical := (workW < workH)
        splitCount := this.lastSplitModes.Has(curMon) ? this.lastSplitModes[curMon] : this.DEFAULT_SPLIT_MODE
        slots := this.CalculateSlots(splitCount, wL, wT, workW, workH, isVertical)
        if (slots.Length == 0)
            return

        candidates := this.GetCandidateWindows(curMon)
        if (candidates.Length == 0)
            return

        freeSlotIndices := []
        for sIdx, s in slots {
            if !pinnedSlotMap.Has(sIdx)
                freeSlotIndices.Push(sIdx)
        }

        if (freeSlotIndices.Length == 0)
            return

        evacuateList := []
        for h in candidates {
            if this.pinnedWindows.Has(h)
                continue

            ; 最大化窗口绝对不参与被动避让
            minMax := 0
            try minMax := WinGetMinMax("ahk_id " . h)
            catch
                continue
            if (minMax == 1)
                continue

            try {
                bestSlot := this.GetWindowSlotIndex(h, curMon)
                if pinnedSlotMap.Has(bestSlot) {
                    evacuateList.Push({ hwnd: h, originSlot: bestSlot })
                }
            }
        }

        if (evacuateList.Length == 0)
            return

        for item in evacuateList {
            h := item.hwnd
            oSlot := item.originSlot

            bestTargetSlotIdx := freeSlotIndices[1]
            minDistSq := 0x7FFFFFFFFFFFFFFF
            oMidX := slots[oSlot].x + (slots[oSlot].w // 2)
            oMidY := slots[oSlot].y + (slots[oSlot].h // 2)

            for candIdx in freeSlotIndices {
                tMidX := slots[candIdx].x + (slots[candIdx].w // 2)
                tMidY := slots[candIdx].y + (slots[candIdx].h // 2)
                d := ((oMidX - tMidX) ** 2) + ((oMidY - tMidY) ** 2)
                if (d < minDistSq) {
                    minDistSq := d
                    bestTargetSlotIdx := candIdx
                }
            }

            try {
                if (WinGetMinMax("ahk_id " . h) == -1) {
                    try WinRestore("ahk_id " . h)
                    Sleep(20)
                }

                tSlot := slots[bestTargetSlotIdx]
                comp := this.GetDwmFrameCompensation(h)
                finalX := tSlot.x - comp.left
                finalY := tSlot.y - comp.top
                finalW := tSlot.w + comp.left + comp.right
                finalH := tSlot.h + comp.top + comp.bottom

                WinMove(finalX, finalY, finalW, finalH, "ahk_id " . h)

                DllCall("User32\SetWindowPos", "Ptr", h, "Ptr", 1, "Int", 0, "Int", 0, "Int", 0, "Int", 0, "UInt", 0x0013)
            }
        }
    }

    static CleanPinnedWindows() {
        for h, data in this.pinnedWindows.Clone() {
            if !WinExist("ahk_id " . h)
                this.pinnedWindows.Delete(h)
        }
    }

    ; ==============================================================================
    ;           【三、 槽位定向移动 (支持置顶槽位平移释放与底层窗口即刻疏散)】
    ; ==============================================================================

    static MoveActiveWindow(direction) {
        actHwnd := WinActive("A")
        if (!actHwnd || !WinExist("ahk_id " . actHwnd))
            return

        myPID := ProcessExist()
        try {
            if (WinGetPID(actHwnd) == myPID)
                return
        } catch {
            return
        }

        curMon := this.GetWindowMonitor(actHwnd)
        wL := 0, wT := 0, wR := 0, wB := 0
        if !MonitorGetWorkArea(curMon, &wL, &wT, &wR, &wB)
            return

        workW := wR - wL
        workH := wB - wT
        isVertical := (workW < workH)

        splitCount := this.lastSplitModes.Has(curMon) ? this.lastSplitModes[curMon] : this.DEFAULT_SPLIT_MODE
        if (splitCount == 1)
            return

        slots := this.CalculateSlots(splitCount, wL, wT, workW, workH, isVertical)
        if (slots.Length == 0)
            return

        curSlotIdx := this.GetWindowSlotIndex(actHwnd, curMon)
        targetSlotIdx := curSlotIdx

        ; 若当前窗口原本处于全屏/最大化，按键时平滑降级并定向进入首个对应槽位
        if (curSlotIdx == 0) {
            if (direction == "Left")
                targetSlotIdx := 1
            else if (direction == "Right")
                targetSlotIdx := 2
            else if (direction == "Up")
                targetSlotIdx := 1
            else if (direction == "Down")
                targetSlotIdx := (splitCount == 6) ? (isVertical ? 3 : 4) : (splitCount == 5) ? 5 : (splitCount == 4) ? 3 : 2
        } else {
            switch splitCount {
                case 2:
                    if (!isVertical) {
                        if (direction == "Left")
                            targetSlotIdx := 1
                        else if (direction == "Right")
                            targetSlotIdx := 2
                    } else {
                        if (direction == "Up")
                            targetSlotIdx := 1
                        else if (direction == "Down")
                            targetSlotIdx := 2
                    }

                case 3:
                    if (!isVertical) {
                        if (direction == "Left")
                            targetSlotIdx := Max(1, curSlotIdx - 1)
                        else if (direction == "Right")
                            targetSlotIdx := Min(3, curSlotIdx + 1)
                    } else {
                        if (direction == "Up")
                            targetSlotIdx := Max(1, curSlotIdx - 1)
                        else if (direction == "Down")
                            targetSlotIdx := Min(3, curSlotIdx + 1)
                    }

                case 4:
                    row := (curSlotIdx > 2) ? 1 : 0
                    col := Mod(curSlotIdx - 1, 2)

                    if (direction == "Left")
                        col := Max(0, col - 1)
                    else if (direction == "Right")
                        col := Min(1, col + 1)
                    else if (direction == "Up")
                        row := Max(0, row - 1)
                    else if (direction == "Down")
                        row := Min(1, row + 1)

                    targetSlotIdx := (row * 2) + col + 1

                case 5:
                    if (direction == "Left")
                        targetSlotIdx := Max(1, curSlotIdx - 1)
                    else if (direction == "Right")
                        targetSlotIdx := Min(5, curSlotIdx + 1)

                case 6:
                    if (!isVertical) {
                        row := (curSlotIdx > 3) ? 1 : 0
                        col := Mod(curSlotIdx - 1, 3)

                        if (direction == "Left")
                            col := Max(0, col - 1)
                        else if (direction == "Right")
                            col := Min(2, col + 1)
                        else if (direction == "Up")
                            row := Max(0, row - 1)
                        else if (direction == "Down")
                            row := Min(1, row + 1)

                        targetSlotIdx := (row * 3) + col + 1
                    } else {
                        row := (curSlotIdx - 1) // 2
                        col := Mod(curSlotIdx - 1, 2)

                        if (direction == "Left")
                            col := Max(0, col - 1)
                        else if (direction == "Right")
                            col := Min(1, col + 1)
                        else if (direction == "Up")
                            row := Max(0, row - 1)
                        else if (direction == "Down")
                            row := Min(2, row + 1)

                        targetSlotIdx := (row * 2) + col + 1
                    }
            }
        }

        minMax := 0
        try minMax := WinGetMinMax("ahk_id " . actHwnd)
        catch
            return

        if (targetSlotIdx == curSlotIdx && minMax == 0)
            return

        if (minMax != 0) {
            try WinRestore("ahk_id " . actHwnd)
            Sleep(30)
        }

        targetSlot := slots[targetSlotIdx]
        comp := this.GetDwmFrameCompensation(actHwnd)

        if (this.pinnedWindows.Has(actHwnd)) {
            this.recentlyVacatedSlots[curMon] := this.pinnedWindows[actHwnd].slotIdx

            this.pinnedWindows[actHwnd].mon := curMon
            this.pinnedWindows[actHwnd].slotIdx := targetSlotIdx
            this.pinnedWindows[actHwnd].slot := targetSlot
            this.pinnedWindows[actHwnd].time := A_TickCount
            this.pinnedWindows[actHwnd].graceTime := A_TickCount + 800

            cardGap := this.PINNED_GAP
            slotX := targetSlot.x + cardGap
            slotY := targetSlot.y + cardGap
            slotW := targetSlot.w - (cardGap * 2)
            slotH := targetSlot.h - (cardGap * 2)

            finalX := slotX - comp.left
            finalY := slotY - comp.top
            finalW := slotW + comp.left + comp.right
            finalH := slotH + comp.top + comp.bottom
            try WinMove(finalX, finalY, finalW, finalH, "ahk_id " . actHwnd)
            try WinSetAlwaysOnTop(1, "ahk_id " . actHwnd)
            this.BringToTop(actHwnd)

            actW := 0, actH := 0
            try WinGetPos(,, &actW, &actH, "ahk_id " . actHwnd)
            this.pinnedWindows[actHwnd].w := actW
            this.pinnedWindows[actHwnd].h := actH

            this.slotLastActiveTime[curMon . "_" . targetSlotIdx] := A_TickCount
            this.EvacuateSlot(curMon, targetSlotIdx, actHwnd)
            return
        }

        finalX := targetSlot.x - comp.left
        finalY := targetSlot.y - comp.top
        finalW := targetSlot.w + comp.left + comp.right
        finalH := targetSlot.h + comp.top + comp.bottom

        try WinMove(finalX, finalY, finalW, finalH, "ahk_id " . actHwnd)
        this.BringToTop(actHwnd)
        this.slotLastActiveTime[curMon . "_" . targetSlotIdx] := A_TickCount
    }

    ; ==============================================================================
    ;           【四、 核心槽位网格计算 (普通窗口默认 1px 间隙，6分屏左右 30px 间隙)】
    ; ==============================================================================

    static CalculateSlots(splitCount, left, top, width, height, isVertical) {
        slots := []
        gap := this.NORMAL_GAP

        switch splitCount {
            case 2:
                if (!isVertical) {
                    availW := width - gap
                    w1 := availW // 2
                    w2 := availW - w1
                    slots.Push({ x: left,          y: top, w: w1, h: height })
                    slots.Push({ x: left + w1 + gap, y: top, w: w2, h: height })
                } else {
                    availH := height - gap
                    h1 := availH // 2
                    h2 := availH - h1
                    slots.Push({ x: left, y: top,          w: width, h: h1 })
                    slots.Push({ x: left, y: top + h1 + gap, w: width, h: h2 })
                }

            case 3:
                if (!isVertical) {
                    availW := width - (gap * 2)
                    w0 := availW // 3
                    w3 := availW - (w0 * 2)
                    slots.Push({ x: left,              y: top, w: w0, h: height })
                    slots.Push({ x: left + w0 + gap,     y: top, w: w0, h: height })
                    slots.Push({ x: left + (w0+gap)*2,   y: top, w: w3, h: height })
                } else {
                    availH := height - (gap * 2)
                    h0 := availH // 3
                    h3 := availH - (h0 * 2)
                    slots.Push({ x: left, y: top,              w: width, h: h0 })
                    slots.Push({ x: left, y: top + h0 + gap,     w: width, h: h0 })
                    slots.Push({ x: left, y: top + (h0+gap)*2,   w: width, h: h3 })
                }

            case 4:
                availW := width - gap
                w1 := availW // 2
                w2 := availW - w1

                availH := height - gap
                h1 := availH // 2
                h2 := availH - h1

                slots.Push({ x: left,          y: top,          w: w1, h: h1 })  ; 1: 左上
                slots.Push({ x: left + w1 + gap, y: top,          w: w2, h: h1 })  ; 2: 右上
                slots.Push({ x: left,          y: top + h1 + gap, w: w1, h: h2 })  ; 3: 左下
                slots.Push({ x: left + w1 + gap, y: top + h1 + gap, w: w2, h: h2 })  ; 4: 右下

            case 5:
                sideGap := IsSet(CFG_Stack5SideGap) ? CFG_Stack5SideGap : 15
                slotW := width / 3
                winW := Round(slotW - 2 * sideGap)
                step := (width - winW) / 4
                Loop 5 {
                    pos := A_Index - 1
                    slots.Push({ x: left + Round(step * pos), y: top, w: winW, h: height })
                }

            case 6:
                if (!isVertical) {
                    lrGap := this.SPLIT6_CENTER_GAP
                    availW := width - lrGap
                    w1 := availW // 2
                    w2 := availW - w1
                    wMid := w1

                    xLeft  := left
                    xMid   := left + ((width - wMid) // 2)
                    xRight := left + w1 + lrGap

                    availH := height - gap
                    h1 := availH // 2
                    h2 := availH - h1
                    y2 := top + h1 + gap

                    slots.Push({ x: xLeft,  y: top, w: w1,   h: h1 })  ; 1: 左上 (1/4屏)
                    slots.Push({ x: xMid,   y: top, w: wMid, h: h1 })  ; 2: 中上 (1/4屏, 居中叠加)
                    slots.Push({ x: xRight, y: top, w: w2,   h: h1 })  ; 3: 右上 (1/4屏)
                    slots.Push({ x: xLeft,  y: y2,  w: w1,   h: h2 })  ; 4: 左下 (1/4屏)
                    slots.Push({ x: xMid,   y: y2,  w: wMid, h: h2 })  ; 5: 中下 (1/4屏, 居中叠加)
                    slots.Push({ x: xRight, y: y2,  w: w2,   h: h2 })  ; 6: 右下 (1/4屏)
                } else {
                    availW := width - gap
                    w1 := availW // 2
                    w2 := availW - w1
                    x2 := left + w1 + gap

                    availH := height - gap
                    h1 := availH // 2
                    h2 := availH - h1
                    hMid := h1

                    yTop := top
                    yMid := top + ((height - hMid) // 2)
                    yBot := top + h1 + gap

                    slots.Push({ x: left, y: yTop, w: w1, h: h1 })
                    slots.Push({ x: x2,   y: yTop, w: w2, h: h1 })
                    slots.Push({ x: left, y: yMid, w: w1, h: hMid })
                    slots.Push({ x: x2,   y: yMid, w: w2, h: hMid })
                    slots.Push({ x: left, y: yBot, w: w1, h: h2 })
                    slots.Push({ x: x2,   y: yBot, w: w2, h: h2 })
                }
        }
        return slots
    }

    static GetWindowSlotIndex(hwnd, mon, overrideSplitCount := 0) {
        if !hwnd || !WinExist("ahk_id " . hwnd)
            return 0

        minMax := 0
        try minMax := WinGetMinMax("ahk_id " . hwnd)
        catch
            return 0

        ; 【关键屏障 3】：最大化窗口覆盖全屏，绝不属于任何子槽位
        if (minMax == 1)
            return 0

        wL := 0, wT := 0, wR := 0, wB := 0
        if !MonitorGetWorkArea(mon, &wL, &wT, &wR, &wB)
            return 0

        workW := wR - wL
        workH := wB - wT
        isVertical := (workW < workH)
        splitCount := (overrideSplitCount > 0) ? overrideSplitCount : (this.lastSplitModes.Has(mon) ? this.lastSplitModes[mon] : this.DEFAULT_SPLIT_MODE)
        slots := this.CalculateSlots(splitCount, wL, wT, workW, workH, isVertical)
        if (slots.Length == 0)
            return 0

        wx := 0, wy := 0, ww := 0, wh := 0
        if (minMax == -1) {
            wp := Buffer(44, 0)
            NumPut("UInt", 44, wp, 0)
            if DllCall("User32\GetWindowPlacement", "Ptr", hwnd, "Ptr", wp) {
                rcL := NumGet(wp, 28, "Int")
                rcT := NumGet(wp, 32, "Int")
                rcR := NumGet(wp, 36, "Int")
                rcB := NumGet(wp, 40, "Int")
                wx := rcL, wy := rcT, ww := rcR - rcL, wh := rcB - rcT
            }
        } else {
            try WinGetPos(&wx, &wy, &ww, &wh, "ahk_id " . hwnd)
        }

        if (ww <= 0 || wh <= 0 || wx <= -10000 || wy <= -10000)
            return 0

        midX := wx + (ww // 2)
        midY := wy + (wh // 2)

        bestSlot := 1
        minDistSq := 0x7FFFFFFFFFFFFFFF
        for idx, s in slots {
            sMidX := s.x + (s.w // 2)
            sMidY := s.y + (s.h // 2)
            d := ((midX - sMidX) ** 2) + ((midY - sMidY) ** 2)
            if (d < minDistSq) {
                minDistSq := d
                bestSlot := idx
            }
        }
        return bestSlot
    }

    ; ==============================================================================
    ;           【五、 分屏平铺、单槽位被覆盖窗口轮换与窗口轮换原生接口】
    ; ==============================================================================

    static MaximizeAll() {
        this.ResetSlotCycle()
        curMon := this.GetCurrentMouseMonitor()

        for pHwnd, pData in this.pinnedWindows.Clone() {
            if (pData.mon == curMon) {
                this.UnpinWindow(pHwnd, false)
            }
        }

        candidates := this.GetCandidateWindows(curMon)
        if (candidates.Length == 0)
            return

        this.lastSplitModes[curMon] := 1
        winCount := candidates.Length

        Loop winCount {
            idx := winCount - A_Index + 1
            hwnd := candidates[idx]
            try {
                if (WinGetMinMax("ahk_id " . hwnd) == -1) {
                    try WinRestore("ahk_id " . hwnd)
                }
                WinMaximize("ahk_id " . hwnd)
            }
        }

        if (candidates.Length > 0) {
            this.BringToTop(candidates[1])
        }
    }

    static Tile(splitCount) {
        if (splitCount == 1) {
            this.MaximizeAll()
            return
        }

        this.ResetSlotCycle()
        curMon := this.GetCurrentMouseMonitor()

        for pHwnd, pData in this.pinnedWindows.Clone() {
            if (pData.mon == curMon) {
                this.UnpinWindow(pHwnd, false)
            }
        }

        wL := 0, wT := 0, wR := 0, wB := 0
        if !MonitorGetWorkArea(curMon, &wL, &wT, &wR, &wB)
            return

        this.lastSplitModes[curMon] := splitCount

        workW := wR - wL
        workH := wB - wT
        isVertical := (workW < workH)

        slots := this.CalculateSlots(splitCount, wL, wT, workW, workH, isVertical)
        if (slots.Length == 0)
            return

        candidates := this.GetCandidateWindows(curMon)
        if (candidates.Length == 0)
            return

        for hwnd in candidates {
            try {
                if (WinGetMinMax("ahk_id " . hwnd) != 0) {
                    WinRestore("ahk_id " . hwnd)
                }
            }
        }
        Sleep(40)

        winCount := candidates.Length
        slotCount := slots.Length
        baseTick := A_TickCount

        Loop winCount {
            idx := winCount - A_Index + 1
            hwnd := candidates[idx]

            slotIdx := Mod(idx - 1, slotCount) + 1
            targetSlot := slots[slotIdx]

            comp := this.GetDwmFrameCompensation(hwnd)
            finalX := targetSlot.x - comp.left
            finalY := targetSlot.y - comp.top
            finalW := targetSlot.w + comp.left + comp.right
            finalH := targetSlot.h + comp.top + comp.bottom

            try WinMove(finalX, finalY, finalW, finalH, "ahk_id " . hwnd)
            DllCall("User32\BringWindowToTop", "Ptr", hwnd)
            if (idx <= slotCount) {
                this.slotLastActiveTime[curMon . "_" . slotIdx] := baseTick - ((idx - 1) * 10)
            }
        }

        if (splitCount == 6) {
            ; 6槽位中，居中槽位 (横屏为 2/5，竖屏为 3/4) 需置于两侧槽位之上，避免被左右窗口遮挡
            midSlotA := isVertical ? 3 : 2
            midSlotB := isVertical ? 4 : 5
            if (winCount >= midSlotB)
                DllCall("User32\BringWindowToTop", "Ptr", candidates[midSlotB])
            if (winCount >= midSlotA)
                this.BringToTop(candidates[midSlotA])
            else if (winCount > 0)
                this.BringToTop(candidates[1])
        } else if (candidates.Length > 0) {
            this.BringToTop(candidates[1])
        }
    }

    ; 将当前显示器所有窗口调整为 1/3 屏宽、全高，等距排布为 5 个重叠位置 (左右各留 CFG_Stack5SideGap px)
    static StackFive() {
        this.ResetSlotCycle()
        curMon := this.GetCurrentMouseMonitor()

        for pHwnd, pData in this.pinnedWindows.Clone() {
            if (pData.mon == curMon)
                this.UnpinWindow(pHwnd, false)
        }

        wL := 0, wT := 0, wR := 0, wB := 0
        if !MonitorGetWorkArea(curMon, &wL, &wT, &wR, &wB)
            return

        this.lastSplitModes[curMon] := 5

        candidates := this.GetCandidateWindows(curMon)
        if (candidates.Length == 0)
            return

        gap := IsSet(CFG_Stack5SideGap) ? CFG_Stack5SideGap : 15
        workW := wR - wL
        workH := wB - wT
        slotW := workW / 3                 ; 每个槽位 1/3 屏宽
        winW := Round(slotW - 2 * gap)     ; 窗口在槽位内左右各留 gap
        step := (workW - winW) / 4         ; 首窗左缘贴屏幕左侧、末窗右缘贴屏幕右侧

        for hwnd in candidates {
            try {
                if (WinGetMinMax("ahk_id " . hwnd) != 0)
                    WinRestore("ahk_id " . hwnd)
            }
        }
        Sleep(40)

        ; candidates[1] 为最前窗口；从最右位置开始依次向左放，最后统一按从左到右置顶，使右侧窗口在上层
        winCount := candidates.Length
        placed := []
        baseTick := A_TickCount
        Loop winCount {
            hwnd := candidates[A_Index]
            pos := 4 - Mod(A_Index - 1, 5)          ; 0..4，0 为最左
            x := wL + Round(step * pos)
            comp := this.GetDwmFrameCompensation(hwnd)
            try WinMove(x - comp.left, wT - comp.top, winW + comp.left + comp.right, workH + comp.top + comp.bottom, "ahk_id " . hwnd)
            placed.Push({hwnd: hwnd, pos: pos})
            if (A_Index <= 5) {
                this.slotLastActiveTime[curMon . "_" . (pos + 1)] := baseTick - ((A_Index - 1) * 10)
            }
        }

        ; 从左到右置顶 (先处理后放入的同位置窗口)
        Loop 5 {
            p := A_Index - 1
            i := placed.Length
            while (i >= 1) {
                if (placed[i].pos == p)
                    DllCall("User32\BringWindowToTop", "Ptr", placed[i].hwnd)
                i--
            }
        }
        this.BringToTop(candidates[1])
    }

    static CycleAllSlotsClockwise() {
        this.ResetSlotCycle()
        curMon := this.GetCurrentMouseMonitor()
        wL := 0, wT := 0, wR := 0, wB := 0
        if !MonitorGetWorkArea(curMon, &wL, &wT, &wR, &wB)
            return

        workW := wR - wL
        workH := wB - wT
        isVertical := (workW < workH)

        splitCount := this.lastSplitModes.Has(curMon) ? this.lastSplitModes[curMon] : 0
        if (splitCount <= 1) {
            visibleWins := []
            splitCount := this.DetectDominantMode(curMon, 0, &visibleWins)
            if (splitCount <= 1)
                splitCount := this.DEFAULT_SPLIT_MODE
            this.lastSplitModes[curMon] := splitCount
        }

        slots := this.CalculateSlots(splitCount, wL, wT, workW, workH, isVertical)
        if (slots.Length == 0)
            return

        pinnedSlotMap := this.GetPinnedSlotMap(curMon)
        candidates := this.GetCandidateWindows(curMon)
        if (candidates.Length == 0)
            return

        slotTopWin := Map()
        for hwnd in candidates {
            if (this.pinnedWindows.Has(hwnd))
                continue
            minMax := 0
            try minMax := WinGetMinMax("ahk_id " . hwnd)
            catch
                continue
            if (minMax != 0)
                continue

            try {
                bestSlot := this.GetWindowSlotIndex(hwnd, curMon)
                if (bestSlot > 0 && !pinnedSlotMap.Has(bestSlot) && !slotTopWin.Has(bestSlot)) {
                    slotTopWin[bestSlot] := hwnd
                }
            }
        }

        if (slotTopWin.Count == 0)
            return

        ; 仅在非置顶槽位之间顺时针轮换，严禁将普通窗口旋转进置顶窗口槽位
        clockwiseOrder := (splitCount == 6) ? (isVertical ? [1, 2, 4, 6, 5, 3] : [1, 2, 3, 6, 5, 4])
                        : (splitCount == 5) ? [1, 2, 3, 4, 5]
                        : (splitCount == 4) ? [1, 2, 4, 3]
                        : (splitCount == 3) ? [1, 2, 3]
                        : [1, 2]
        freeRing := []
        for sIdx in clockwiseOrder {
            if (!pinnedSlotMap.Has(sIdx) && sIdx <= slots.Length)
                freeRing.Push(sIdx)
        }

        if (freeRing.Length <= 1)
            return

        moveTasks := []
        for idx, curSlotIdx in freeRing {
            if !slotTopWin.Has(curSlotIdx)
                continue
            nextRingIdx := (idx >= freeRing.Length) ? 1 : (idx + 1)
            targetSlotIdx := freeRing[nextRingIdx]
            moveTasks.Push({
                hwnd: slotTopWin[curSlotIdx],
                targetSlot: slots[targetSlotIdx]
            })
        }

        for task in moveTasks {
            h := task.hwnd
            ts := task.targetSlot

            try {
                if (WinGetMinMax("ahk_id " . h) == -1) {
                    WinRestore("ahk_id " . h)
                    Sleep(15)
                }

                comp := this.GetDwmFrameCompensation(h)
                finalX := ts.x - comp.left
                finalY := ts.y - comp.top
                finalW := ts.w + comp.left + comp.right
                finalH := ts.h + comp.top + comp.bottom

                WinMove(finalX, finalY, finalW, finalH, "ahk_id " . h)
            }
        }

        actHwnd := WinActive("A")
        if (actHwnd && WinExist("ahk_id " . actHwnd)) {
            this.BringToTop(actHwnd)
        }
    }

    ; --- 判断窗口是否处于最大化或占满屏幕（如 F11 全屏）状态 ---
    static IsWindowCoveringScreen(hwnd, workW, workH) {
        if !hwnd || !WinExist("ahk_id " . hwnd)
            return false

        minMax := 0
        try minMax := WinGetMinMax("ahk_id " . hwnd)
        catch
            return false

        if (minMax == 1)
            return true
        if (minMax == -1)
            return false

        ww := 0, wh := 0
        try WinGetPos(,, &ww, &wh, "ahk_id " . hwnd)
        return (ww >= workW * 0.85 && wh >= workH * 0.85)
    }

    ; --- 实时识别当前屏幕与悬停窗口所属的分屏布局模式 (1 / 2 / 3 / 4 / 5 / 6) ---
    static DetectLayoutForCycle(curMon, hoverWin, hoverMinMax) {
        if (hoverMinMax == 1)
            return 1

        wL := 0, wT := 0, wR := 0, wB := 0
        if !MonitorGetWorkArea(curMon, &wL, &wT, &wR, &wB)
            return this.DEFAULT_SPLIT_MODE

        workW := wR - wL
        workH := wB - wT
        isVertical := (workW < workH)

        ; 1. 优先直接识别鼠标正下方窗口的实际几何分屏比例 (彻底规避脚本重载后默认4分屏误判)
        if (hoverWin && WinExist("ahk_id " . hoverWin) && hoverMinMax == 0) {
            hx := 0, hy := 0, hw := 0, hh := 0
            try WinGetPos(&hx, &hy, &hw, &hh, "ahk_id " . hoverWin)
            if (hw > 60 && hh > 60) {
                if this.IsQuarterWindowInMiddle(hx, hy, hw, hh, wL, wT, workW, workH, isVertical)
                    return 6

                ratioW := hw / workW
                ratioH := hh / workH

                if (!isVertical) {
                    stack5Gap := IsSet(CFG_Stack5SideGap) ? CFG_Stack5SideGap : 15
                    stack5WinW := Round((workW / 3) - 2 * stack5Gap)
                    if (ratioH >= 0.70 && Abs(hw - stack5WinW) <= 45) {
                        isStd3Col := (Abs(hx - wL) <= 25) || (Abs(hx - (wL + workW / 3)) <= 25) || (Abs(hx - (wL + 2 * workW / 3)) <= 25)
                        if (!isStd3Col || (this.lastSplitModes.Has(curMon) && this.lastSplitModes[curMon] == 5))
                            return 5
                    }
                    if (Abs(ratioW - 0.25) <= 0.08 && Abs(ratioH - 0.5) <= 0.15)
                        return 6
                    if (Abs(ratioW - 0.333) <= 0.08 && ratioH >= 0.70)
                        return 3
                    if (Abs(ratioW - 0.5) <= 0.12 && Abs(ratioH - 0.5) <= 0.15) {
                        visibleWins := []
                        return (this.DetectDominantMode(curMon, 0, &visibleWins) == 6) ? 6 : 4
                    }
                    if (Abs(ratioW - 0.5) <= 0.12 && ratioH >= 0.70)
                        return 2
                    if (ratioW >= 0.85 && ratioH >= 0.85)
                        return 1
                } else {
                    if (Abs(ratioH - 0.25) <= 0.08 && Abs(ratioW - 0.5) <= 0.15)
                        return 6
                    if (Abs(ratioH - 0.333) <= 0.08 && ratioW >= 0.70)
                        return 3
                    if (Abs(ratioW - 0.5) <= 0.12 && Abs(ratioH - 0.5) <= 0.15) {
                        visibleWins := []
                        return (this.DetectDominantMode(curMon, 0, &visibleWins) == 6) ? 6 : 4
                    }
                    if (Abs(ratioH - 0.5) <= 0.12 && ratioW >= 0.70)
                        return 2
                    if (ratioW >= 0.85 && ratioH >= 0.85)
                        return 1
                }
            }
        }

        ; 2. 悬停窗口尺寸非标准比例或鼠标位于空白区域时，扫描当前屏幕所有可见窗口自动判定主分屏模式
        visibleWins := []
        return this.DetectDominantMode(curMon, 0, &visibleWins)
    }

    ; --- 单槽位被覆盖窗口轮换 (` + 鼠标左键 / 侧键 + 鼠标左键短击) ---
    ; 参数 preserveSize:
    ;   - false (默认，` + 鼠标左键): 自动对齐目标槽位尺寸，全屏模式下自动最大化目标窗口
    ;   - true (侧键 + 鼠标左键短击): 严格保持目标窗口原有尺寸与状态，绝不改变窗口大小或自动全屏
    static CycleSlotUnderMouse(preserveSize := false) {
        this.CleanPinnedWindows()

        oldCoord := A_CoordModeMouse
        CoordMode("Mouse", "Screen")
        MouseGetPos(&mX, &mY, &rawHwnd)
        CoordMode("Mouse", oldCoord)

        curMon := this.GetCurrentMouseMonitor()
        wL := 0, wT := 0, wR := 0, wB := 0
        if !MonitorGetWorkArea(curMon, &wL, &wT, &wR, &wB)
            return

        workW := wR - wL
        workH := wB - wT
        isVertical := (workW < workH)

        ; 探测鼠标悬停顶层窗口（鼠标位于桌面壁纸/图标/任务栏时 isValidHover 为 false）
        hoverWin := 0
        if (rawHwnd) {
            hoverWin := DllCall("User32\GetAncestor", "Ptr", rawHwnd, "UInt", 2, "Ptr")
            if (!hoverWin || !WinExist("ahk_id " . hoverWin))
                hoverWin := rawHwnd
        }

        isValidHover := (hoverWin && WinExist("ahk_id " . hoverWin) && this.IsValidWindowForEvacuate(hoverWin))
        hoverMinMax := 0
        if (isValidHover) {
            try hoverMinMax := WinGetMinMax("ahk_id " . hoverWin)
        }
        isHoverCovering := isValidHover && this.IsWindowCoveringScreen(hoverWin, workW, workH)

        ; 实时探测当前分屏模式并同步至 lastSplitModes
        splitCount := this.DetectLayoutForCycle(curMon, (isValidHover && !isHoverCovering) ? hoverWin : 0, isHoverCovering ? 0 : hoverMinMax)
        if (preserveSize && splitCount <= 1) {
            prevMode := this.lastSplitModes.Has(curMon) ? this.lastSplitModes[curMon] : 0
            splitCount := (prevMode > 1) ? prevMode : this.DEFAULT_SPLIT_MODE
        }
        if (!preserveSize || !isHoverCovering) {
            this.lastSplitModes[curMon] := splitCount
        }

        isMaximizedMode := (!preserveSize) && (splitCount == 1 || hoverMinMax == 1)
        slots := []
        targetSlotIdx := 0
        cycleKey := ""
        isGlobalFallback := false
        candidates := this.GetCandidateWindows(curMon)
        pinnedSlotMap := this.GetPinnedSlotMap(curMon)
        slotWins := []

        if (isMaximizedMode) {
            cycleKey := curMon . "_max"
            minimizedWins := []
            normalWins := []
            for h in candidates {
                if (this.pinnedWindows.Has(h))
                    continue
                mState := 0
                try mState := WinGetMinMax("ahk_id " . h)
                if (mState == -1)
                    minimizedWins.Push(h)
                else
                    normalWins.Push(h)
            }
            if (!isValidHover && minimizedWins.Length > 0) {
                for h in minimizedWins
                    slotWins.Push(h)
                for h in normalWins
                    slotWins.Push(h)
            } else {
                for h in candidates {
                    if (!this.pinnedWindows.Has(h))
                        slotWins.Push(h)
                }
            }
        } else {
            slots := this.CalculateSlots(splitCount, wL, wT, workW, workH, isVertical)
            if (slots.Length == 0)
                return

            ; 若鼠标悬停在有效非置顶且非全屏/最大化普通窗口上，直接锁定该窗口所属槽位，确保顶层与底层窗口归槽完全一致
            if (isValidHover && hoverMinMax == 0 && !isHoverCovering && !this.pinnedWindows.Has(hoverWin)) {
                targetSlotIdx := this.GetWindowSlotIndex(hoverWin, curMon, splitCount)
            }
            if (targetSlotIdx == 0) {
                targetSlotIdx := this.GetSlotAtPoint(mX, mY, slots)
            }
            if (targetSlotIdx == 0)
                return

            if (!pinnedSlotMap.Has(targetSlotIdx)) {
                for h in candidates {
                    if (this.pinnedWindows.Has(h))
                        continue
                    if (this.IsWindowCoveringScreen(h, workW, workH))
                        continue
                    if (this.GetWindowSlotIndex(h, curMon, splitCount) == targetSlotIdx)
                        slotWins.Push(h)
                }
            }

            if (slotWins.Length > 0) {
                cycleKey := curMon . "_" . targetSlotIdx
            } else {
                ; 同屏全局兜底：当前空槽位或置顶槽位无可用普通窗口时，扫描同屏所有非置顶窗口（优先唤醒最小化窗口）
                isGlobalFallback := true
                cycleKey := curMon . "_global"
                minimizedWins := []
                normalWins := []
                for h in candidates {
                    if (this.pinnedWindows.Has(h))
                        continue
                    mState := 0
                    try mState := WinGetMinMax("ahk_id " . h)
                    if (mState == -1)
                        minimizedWins.Push(h)
                    else
                        normalWins.Push(h)
                }
                for h in minimizedWins
                    slotWins.Push(h)
                for h in normalWins
                    slotWins.Push(h)
            }
        }

        now := A_TickCount
        isContinuing := (this.slotCycleKey == cycleKey)
                     && (this.slotCycleLastTick > 0)
                     && ((now - this.slotCycleLastTick) <= this.SLOT_CYCLE_TIMEOUT_MS)
                     && (this.slotCycleList.Length > 1)

        if (isContinuing) {
            validList := []
            for h in this.slotCycleList {
                if (WinExist("ahk_id " . h) && !this.pinnedWindows.Has(h))
                    validList.Push(h)
            }
            this.slotCycleList := validList

            if (this.slotCycleList.Length <= 1) {
                this.ResetSlotCycle()
                SysUtils.ShowTip(isGlobalFallback ? "ℹ️ 当前屏幕无被覆盖或最小化窗口" : "ℹ️ 当前槽位无被覆盖窗口", 1000)
                return
            }

            this.slotCycleIndex++
            if (this.slotCycleIndex > this.slotCycleList.Length)
                this.slotCycleIndex := 1
        } else {
            if (slotWins.Length == 0) {
                this.ResetSlotCycle()
                SysUtils.ShowTip(isGlobalFallback ? "ℹ️ 当前屏幕无被覆盖或最小化窗口" : "ℹ️ 当前槽位无被覆盖窗口", 1000)
                return
            }

            ; 检测首位窗口是否处于最小化状态，或当前正被全屏/其他窗口遮挡（未处于鼠标处最顶层）
            isTopMinimized := false
            try isTopMinimized := (WinGetMinMax("ahk_id " . slotWins[1]) == -1)
            isTopCoveredByOther := (!isGlobalFallback && isValidHover && slotWins[1] != hoverWin)
            startAtFirst := (isTopMinimized || isTopCoveredByOther)

            if (!startAtFirst && slotWins.Length <= 1) {
                this.ResetSlotCycle()
                SysUtils.ShowTip(isGlobalFallback ? "ℹ️ 当前屏幕无被覆盖或最小化窗口" : "ℹ️ 当前槽位无被覆盖窗口", 1000)
                return
            }

            this.slotCycleList  := slotWins
            this.slotCycleKey   := cycleKey
            this.slotCycleIndex := startAtFirst ? 1 : 2 ; 首位已最小化或被全屏遮挡时直接唤醒第 1 个，否则跳过当前顶层窗口从第 2 个开始轮换
        }

        targetHwnd := this.slotCycleList[this.slotCycleIndex]
        if (!targetHwnd || !WinExist("ahk_id " . targetHwnd)) {
            this.ResetSlotCycle()
            return
        }

        minMax := 0
        try minMax := WinGetMinMax("ahk_id " . targetHwnd)

        if (preserveSize) {
            ; 严格保持窗口原有大小与最大化/普通状态，仅在最小化时恢复原状并前置窗口
            if (minMax == -1) {
                try WinRestore("ahk_id " . targetHwnd)
                Sleep(30)
            }
            this.suppressAutoResizeHwnd  := targetHwnd
            this.suppressAutoResizeUntil := A_TickCount + 300
            this.BringToTop(targetHwnd)
            if (!isGlobalFallback && targetSlotIdx > 0) {
                this.slotLastActiveTime[curMon . "_" . targetSlotIdx] := A_TickCount
            }
        } else if (isMaximizedMode) {
            if (minMax == -1) {
                try WinRestore("ahk_id " . targetHwnd)
                Sleep(30)
            }
            try {
                if (WinGetMinMax("ahk_id " . targetHwnd) != 1)
                    WinMaximize("ahk_id " . targetHwnd)
            }
            this.BringToTop(targetHwnd)
        } else {
            if (minMax != 0) {
                try WinRestore("ahk_id " . targetHwnd)
                Sleep(30)
                try {
                    if (WinGetMinMax("ahk_id " . targetHwnd) == 1) {
                        WinRestore("ahk_id " . targetHwnd)
                        Sleep(20)
                    }
                }
            }

            alignSlotIdx := targetSlotIdx
            if (isGlobalFallback) {
                winSlot := this.GetWindowSlotIndex(targetHwnd, curMon, splitCount)
                if (winSlot > 0 && winSlot <= slots.Length && !pinnedSlotMap.Has(winSlot)) {
                    alignSlotIdx := winSlot
                } else {
                    bestFree := this.PickBestNonPinnedSlot(curMon, slots, 0, targetHwnd)
                    if (bestFree > 0)
                        alignSlotIdx := bestFree
                }
            }

            if (pinnedSlotMap.Has(alignSlotIdx)) {
                bestFree := this.PickBestNonPinnedSlot(curMon, slots, alignSlotIdx, targetHwnd)
                if (bestFree > 0)
                    alignSlotIdx := bestFree
            }

            targetSlot := slots[alignSlotIdx]
            comp := this.GetDwmFrameCompensation(targetHwnd)
            finalX := targetSlot.x - comp.left
            finalY := targetSlot.y - comp.top
            finalW := targetSlot.w + comp.left + comp.right
            finalH := targetSlot.h + comp.top + comp.bottom

            try WinMove(finalX, finalY, finalW, finalH, "ahk_id " . targetHwnd)
            this.BringToTop(targetHwnd)
            this.slotLastActiveTime[curMon . "_" . alignSlotIdx] := A_TickCount
        }

        this.slotCycleLastTick := A_TickCount
        SetTimer(() => WindowTileManager.ResetSlotCycle(), -this.SLOT_CYCLE_TIMEOUT_MS)

        winTitle := ""
        try winTitle := WinGetTitle("ahk_id " . targetHwnd)
        if (winTitle == "")
            winTitle := "未命名窗口"
        SysUtils.ShowTip("🪟 [" . this.slotCycleIndex . "/" . this.slotCycleList.Length . "] " . winTitle, 1400)
    }

    static ResetSlotCycle() {
        SetTimer(() => WindowTileManager.ResetSlotCycle(), 0)
        this.slotCycleList     := []
        this.slotCycleIndex    := 0
        this.slotCycleLastTick := 0
        this.slotCycleKey      := ""
    }

    static GetSlotAtPoint(ptX, ptY, slots) {
        if (slots.Length == 0)
            return 0

        bestIdx := 0
        minDistSq := 0x7FFFFFFFFFFFFFFF
        for idx, s in slots {
            if (ptX >= s.x && ptX < (s.x + s.w) && ptY >= s.y && ptY < (s.y + s.h)) {
                sMidX := s.x + (s.w // 2)
                sMidY := s.y + (s.h // 2)
                d := ((ptX - sMidX) ** 2) + ((ptY - sMidY) ** 2)
                if (d < minDistSq) {
                    minDistSq := d
                    bestIdx := idx
                }
            }
        }
        if (bestIdx > 0)
            return bestIdx

        ; 若指针恰好落在缝隙上，匹配中心最近的槽位
        bestIdx := 1
        minDistSq := 0x7FFFFFFFFFFFFFFF
        for idx, s in slots {
            sMidX := s.x + (s.w // 2)
            sMidY := s.y + (s.h // 2)
            d := ((ptX - sMidX) ** 2) + ((ptY - sMidY) ** 2)
            if (d < minDistSq) {
                minDistSq := d
                bestIdx := idx
            }
        }
        return bestIdx
    }

    ; ==============================================================================
    ;           【六、 辅助几何计算与系统底层工具】
    ; ==============================================================================

    static IsValidWindowForEvacuate(hwnd) {
        if !hwnd || !WinExist("ahk_id " . hwnd)
            return false

        myPID := ProcessExist()
        try {
            if (WinGetPID("ahk_id " . hwnd) == myPID)
                return false
        } catch {
            return false
        }

        class := ""
        try class := WinGetClass("ahk_id " . hwnd)
        catch
            return false

        static systemClasses := Map(
            "Progman", true,
            "WorkerW", true,
            "Shell_TrayWnd", true,
            "Shell_SecondaryTrayWnd", true,
            "Windows.UI.Core.CoreWindow", true,
            "XamlExplorerHostIslandWindow", true,
            "TPd6k3yfK9GC8Xa2gUWQYDbrJDfVrQmjhWd", true,
            "MultitaskingViewFrame", true,
            "ForegroundStaging", true,
            "Shell_InputSwitchTopLevelWindow", true
        )
        if systemClasses.Has(class) || InStr(class, "Popup")
            return false

        title := ""
        try title := WinGetTitle("ahk_id " . hwnd)
        catch
            return false
        if (title == "")
            return false

        return true
    }

    static EnforcePosition(hwnd, expX, expY, expW, expH, mode) {
        if !hwnd || !WinExist("ahk_id " . hwnd)
            return

        minMax := 0
        try minMax := WinGetMinMax("ahk_id " . hwnd)
        catch
            return

        if (mode == 1) {
            if (minMax != 1)
                try WinMaximize("ahk_id " . hwnd)
            return
        }

        if (minMax != 0)
            return

        try {
            WinGetPos(&cx, &cy, &cw, &ch, "ahk_id " . hwnd)
            if (Abs(cx - expX) > 40 || Abs(cy - expY) > 40 || Abs(cw - expW) > 40 || Abs(ch - expH) > 40) {
                WinMove(expX, expY, expW, expH, "ahk_id " . hwnd)
            }
        }
    }

    static IsQuarterWindowInMiddle(wx, wy, ww, wh, wL, wT, workW, workH, isVertical) {
        ratioW := ww / workW
        ratioH := wh / workH
        if (Abs(ratioW - 0.5) > 0.12 || Abs(ratioH - 0.5) > 0.15)
            return false

        if (!isVertical) {
            midX := wx + (ww / 2)
            return Abs(midX - (wL + (workW / 2))) <= (workW * 0.12)
        } else {
            midY := wy + (wh / 2)
            return Abs(midY - (wT + (workH / 2))) <= (workH * 0.12)
        }
    }

    static GetWindowNormalRect(hwnd, &ww, &wh, &isMaximized, &wx := 0, &wy := 0) {
        wx := 0, wy := 0, ww := 0, wh := 0, isMaximized := false

        minMax := 0
        try minMax := WinGetMinMax("ahk_id " . hwnd)
        catch
            return false

        if (minMax == 1) {
            isMaximized := true
            return true
        }

        if (minMax == -1) {
            wp := Buffer(44, 0)
            NumPut("UInt", 44, wp, 0)
            if DllCall("User32\GetWindowPlacement", "Ptr", hwnd, "Ptr", wp) {
                flags := NumGet(wp, 4, "UInt")
                if (flags & 0x0002) {
                    isMaximized := true
                    return true
                }
                rcL := NumGet(wp, 28, "Int")
                rcT := NumGet(wp, 32, "Int")
                rcR := NumGet(wp, 36, "Int")
                rcB := NumGet(wp, 40, "Int")
                wx := rcL
                wy := rcT
                ww := rcR - rcL
                wh := rcB - rcT
                if (ww > 60 && wh > 60)
                    return true
            }
            return false
        }

        try {
            WinGetPos(&wx, &wy, &ww, &wh, "ahk_id " . hwnd)
            return (ww > 60 && wh > 60)
        }
        return false
    }

    static DetectDominantMode(targetMon, newHwnd, &visibleWins) {
        visibleWins := []
        rawCandidates := this.GetCandidateWindows(targetMon)

        countMap := Map(1, 0, 2, 0, 3, 0, 4, 0, 5, 0, 6, 0)
        validTotal := 0
        hasCenterQuarterWin := false

        wL := 0, wT := 0, wR := 0, wB := 0
        if !MonitorGetWorkArea(targetMon, &wL, &wT, &wR, &wB)
            return this.DEFAULT_SPLIT_MODE

        workW := wR - wL
        workH := wB - wT
        isVertical := (workW < workH)
        stack5Gap := IsSet(CFG_Stack5SideGap) ? CFG_Stack5SideGap : 15
        stack5WinW := Round((workW / 3) - 2 * stack5Gap)

        for h in rawCandidates {
            if (h == newHwnd)
                continue

            minMax := 0
            try minMax := WinGetMinMax("ahk_id " . h)
            catch
                continue
            if (minMax != -1) {
                visibleWins.Push(h)
            }

            wx := 0, wy := 0, ww := 0, wh := 0, isMax := false
            if !this.GetWindowNormalRect(h, &ww, &wh, &isMax, &wx, &wy)
                continue

            validTotal++
            if (isMax) {
                countMap[1]++
                continue
            }

            ; 只要屏幕中间存在 1/4 窗口 (非最小化)，直接判定为自动 6 槽位
            if (minMax == 0 && this.IsQuarterWindowInMiddle(wx, wy, ww, wh, wL, wT, workW, workH, isVertical)) {
                hasCenterQuarterWin := true
                countMap[6]++
                continue
            }

            ratioW := ww / workW
            ratioH := wh / workH

            if (!isVertical) {
                isStd3Col := (Abs(wx - wL) <= 25) || (Abs(wx - (wL + workW / 3)) <= 25) || (Abs(wx - (wL + 2 * workW / 3)) <= 25)
                if (ratioH >= 0.70 && Abs(ww - stack5WinW) <= 45 && (!isStd3Col || (this.lastSplitModes.Has(targetMon) && this.lastSplitModes[targetMon] == 5))) {
                    countMap[5]++
                } else if (Abs(ratioW - 0.25) <= 0.08 && Abs(ratioH - 0.5) <= 0.15) {
                    countMap[6]++
                } else if ((Abs(ratioW - 0.5) <= 0.12 && Abs(ratioH - 0.5) <= 0.15) || (ratioW <= 0.28 && ratioH >= 0.70)) {
                    countMap[4]++
                } else if (Abs(ratioW - 0.333) <= 0.08 && ratioH >= 0.70) {
                    countMap[3]++
                } else if (Abs(ratioW - 0.5) <= 0.12 && ratioH >= 0.70) {
                    countMap[2]++
                } else if (ratioW >= 0.85 && ratioH >= 0.85) {
                    countMap[1]++
                } else {
                    areaRatio := (ww * wh) / (workW * workH)
                    if (areaRatio >= 0.75)
                        countMap[1]++
                    else if (areaRatio >= 0.40)
                        countMap[2]++
                    else if (areaRatio >= 0.28)
                        countMap[3]++
                    else
                        countMap[4]++
                }
            } else {
                if (Abs(ratioH - 0.25) <= 0.08 && Abs(ratioW - 0.5) <= 0.15) {
                    countMap[6]++
                } else if ((Abs(ratioW - 0.5) <= 0.12 && Abs(ratioH - 0.5) <= 0.15) || (ratioH <= 0.28 && ratioW >= 0.70)) {
                    countMap[4]++
                } else if (Abs(ratioH - 0.333) <= 0.08 && ratioW >= 0.70) {
                    countMap[3]++
                } else if (Abs(ratioH - 0.5) <= 0.12 && ratioW >= 0.70) {
                    countMap[2]++
                } else if (ratioW >= 0.85 && ratioH >= 0.85) {
                    countMap[1]++
                } else {
                    areaRatio := (ww * wh) / (workW * workH)
                    if (areaRatio >= 0.75)
                        countMap[1]++
                    else if (areaRatio >= 0.40)
                        countMap[2]++
                    else if (areaRatio >= 0.28)
                        countMap[3]++
                    else
                        countMap[4]++
                }
            }
        }

        if (hasCenterQuarterWin)
            return 6

        if (validTotal == 0)
            return this.lastSplitModes.Has(targetMon) ? this.lastSplitModes[targetMon] : this.DEFAULT_SPLIT_MODE

        bestMode := this.DEFAULT_SPLIT_MODE
        maxCount := 0
        for m in [6, 5, 4, 3, 2, 1] {
            if (countMap[m] > maxCount) {
                maxCount := countMap[m]
                bestMode := m
            }
        }

        return (maxCount > 0) ? bestMode : (this.lastSplitModes.Has(targetMon) ? this.lastSplitModes[targetMon] : this.DEFAULT_SPLIT_MODE)
    }

    static IsValidNewWindow(hwnd) {
        if !hwnd || !WinExist("ahk_id " . hwnd)
            return false

        myPID := ProcessExist()
        try {
            if (WinGetPID("ahk_id " . hwnd) == myPID)
                return false
        } catch {
            return false
        }

        if !DllCall("User32\IsWindowVisible", "Ptr", hwnd)
            return false

        cloaked := 0
        DllCall("dwmapi\DwmGetWindowAttribute", "Ptr", hwnd, "UInt", 14, "UInt*", &cloaked, "UInt", 4)
        if (cloaked != 0)
            return false

        title := ""
        try title := WinGetTitle("ahk_id " . hwnd)
        catch
            return false
        if (title == "")
            return false

        exStyle := 0
        try exStyle := WinGetExStyle("ahk_id " . hwnd)
        catch
            return false
        if ((exStyle & 0x00000080) && !(exStyle & 0x00040000))
            return false

        owner := DllCall("User32\GetWindow", "Ptr", hwnd, "UInt", 4, "Ptr")
        if (owner != 0 && DllCall("User32\IsWindowVisible", "Ptr", owner))
            return false

        style := 0
        try style := WinGetStyle("ahk_id " . hwnd)
        catch
            return false
        if !(style & 0x00010000) || !(style & 0x00040000)
            return false

        class := ""
        try class := WinGetClass("ahk_id " . hwnd)
        catch
            return false
        static ignoreClasses := Map(
            "Progman", true,
            "WorkerW", true,
            "Shell_TrayWnd", true,
            "Shell_SecondaryTrayWnd", true,
            "Windows.UI.Core.CoreWindow", true,
            "XamlExplorerHostIslandWindow", true,
            "TPd6k3yfK9GC8Xa2gUWQYDbrJDfVrQmjhWd", true,
            "MultitaskingViewFrame", true,
            "ForegroundStaging", true,
            "Shell_InputSwitchTopLevelWindow", true,
            "#32770", true
        )
        if ignoreClasses.Has(class) || InStr(class, "Popup")
            return false

        procName := ""
        try procName := StrLower(WinGetProcessName("ahk_id " . hwnd))
        catch
            return false
        static ignoreProcs := Map(
            "snipaste.exe", true,
            "pixpin.exe", true,
            "snippingtool.exe", true,
            "snippingtoolapp.exe", true,
            "powertoys.exe", true
        )
        if ignoreProcs.Has(procName)
            return false

        return true
    }

    static SwapMonitors() {
        this.ResetSlotCycle()
        monCount := MonitorGetCount()
        if (monCount < 2)
            return

        curMon := this.GetCurrentMouseMonitor()
        monA := curMon
        monB := (curMon == 1) ? 2 : 1

        aL := 0, aT := 0, aR := 0, aB := 0
        bL := 0, bT := 0, bR := 0, bB := 0
        if !MonitorGetWorkArea(monA, &aL, &aT, &aR, &aB) || !MonitorGetWorkArea(monB, &bL, &bT, &bR, &bB)
            return

        aW := aR - aL, aH := aB - aT
        bW := bR - bL, bH := bB - bT

        winsA := this.GetCandidateWindows(monA)
        winsB := this.GetCandidateWindows(monB)

        if (winsA.Length == 0 && winsB.Length == 0)
            return

        activeHwnd := WinActive("A")

        Loop winsA.Length {
            hwnd := winsA[winsA.Length - A_Index + 1]
            this.TransferWindow(hwnd, aL, aT, aW, aH, bL, bT, bW, bH, bR, bB)
        }

        Loop winsB.Length {
            hwnd := winsB[winsB.Length - A_Index + 1]
            this.TransferWindow(hwnd, bL, bT, bW, bH, aL, aT, aW, aH, aR, aB)
        }

        if (activeHwnd && WinExist("ahk_id " . activeHwnd)) {
            this.BringToTop(activeHwnd)
        }
    }

    static TransferWindow(hwnd, srcL, srcT, srcW, srcH, dstL, dstT, dstW, dstH, dstR, dstB) {
        if !WinExist("ahk_id " . hwnd)
            return

        minMax := 0
        try minMax := WinGetMinMax("ahk_id " . hwnd)
        catch
            return

        if (minMax == 1) {
            try WinRestore("ahk_id " . hwnd)
            Sleep(20)
            try WinMove(dstL + (dstW // 4), dstT + (dstH // 4), dstW // 2, dstH // 2, "ahk_id " . hwnd)
            try WinMaximize("ahk_id " . hwnd)
            return
        }

        if (minMax == -1) {
            wp := Buffer(44, 0)
            NumPut("UInt", 44, wp, 0)
            if DllCall("User32\GetWindowPlacement", "Ptr", hwnd, "Ptr", wp) {
                rcL := NumGet(wp, 28, "Int")
                rcT := NumGet(wp, 32, "Int")
                rcR := NumGet(wp, 36, "Int")
                rcB := NumGet(wp, 40, "Int")
                ww := rcR - rcL
                wh := rcB - rcT

                relX := (rcL - srcL) / srcW
                relY := (rcT - srcT) / srcH
                relW := ww / srcW
                relH := wh / srcH

                newW := Max(200, Min(dstW, Round(relW * dstW)))
                newH := Max(150, Min(dstH, Round(relH * dstH)))
                newX := dstL + Round(relX * dstW)
                newY := dstT + Round(relY * dstH)
                newX := Max(dstL, Min(newX, dstR - newW))
                newY := Max(dstT, Min(newY, dstB - newH))

                NumPut("Int", newX, wp, 28)
                NumPut("Int", newY, wp, 32)
                NumPut("Int", newX + newW, wp, 36)
                NumPut("Int", newY + newH, wp, 40)
                DllCall("User32\SetWindowPlacement", "Ptr", hwnd, "Ptr", wp)
            }
            return
        }

        try {
            WinGetPos(&wx, &wy, &ww, &wh, "ahk_id " . hwnd)
            relX := (wx - srcL) / srcW
            relY := (wy - srcT) / srcH
            relW := ww / srcW
            relH := wh / srcH

            newW := Max(200, Min(dstW, Round(relW * dstW)))
            newH := Max(150, Min(dstH, Round(relH * dstH)))
            newX := dstL + Round(relX * dstW)
            newY := dstT + Round(relY * dstH)
            newX := Max(dstL, Min(newX, dstR - newW))
            newY := Max(dstT, Min(newY, dstB - newH))

            WinMove(newX, newY, newW, newH, "ahk_id " . hwnd)
        }
    }

    static ToggleWindowsZoom() {
        this.ResetSlotCycle()
        curMon := this.GetCurrentMouseMonitor()
        candidates := this.GetCandidateWindows(curMon)
        if (candidates.Length == 0)
            return

        hasVisible := false
        for hwnd in candidates {
            minMax := 0
            try minMax := WinGetMinMax("ahk_id " . hwnd)
            catch
                continue
            if (minMax != -1) {
                hasVisible := true
                break
            }
        }

        if (hasVisible)
            this.MinimizeAll()
        else
            this.RestoreAll()
    }

    static MinimizeAll() {
        curMon := this.GetCurrentMouseMonitor()
        candidates := this.GetCandidateWindows(curMon)
        if (candidates.Length == 0)
            return

        Loop candidates.Length {
            hwnd := candidates[A_Index]
            try {
                if (WinGetMinMax("ahk_id " . hwnd) != -1) {
                    WinMinimize("ahk_id " . hwnd)
                }
            }
        }
    }

    static RestoreAll() {
        curMon := this.GetCurrentMouseMonitor()
        candidates := this.GetCandidateWindows(curMon)
        if (candidates.Length == 0)
            return

        winCount := candidates.Length
        Loop winCount {
            idx := winCount - A_Index + 1
            hwnd := candidates[idx]
            try {
                if (WinGetMinMax("ahk_id " . hwnd) == -1) {
                    WinRestore("ahk_id " . hwnd)
                }
            }
        }

        for hwnd in candidates {
            try {
                if WinExist("ahk_id " . hwnd) && (WinGetMinMax("ahk_id " . hwnd) != -1) {
                    this.BringToTop(hwnd)
                    break
                }
            }
        }
    }

    ; --- 安全前置激活窗口，彻底移除 SW_RESTORE 避免误杀最大化 ---
    static BringToTop(hwnd) {
        if !hwnd || !WinExist("ahk_id " . hwnd)
            return

        minMax := 0
        try minMax := WinGetMinMax("ahk_id " . hwnd)
        catch
            return

        ; 仅针对真实最小化窗口执行恢复，绝不执行额外 ShowWindow(9)
        if (minMax == -1) {
            try WinRestore("ahk_id " . hwnd)
            Sleep(30)
        }

        curThread := DllCall("Kernel32\GetCurrentThreadId", "UInt")
        fgHwnd := DllCall("User32\GetForegroundWindow", "Ptr")
        fgThread := DllCall("User32\GetWindowThreadProcessId", "Ptr", fgHwnd, "Ptr", 0, "UInt")

        if (fgThread != 0 && fgThread != curThread)
            DllCall("User32\AttachThreadInput", "UInt", curThread, "UInt", fgThread, "Int", 1)

        DllCall("User32\BringWindowToTop", "Ptr", hwnd)
        DllCall("User32\SetForegroundWindow", "Ptr", hwnd)
        try WinActivate("ahk_id " . hwnd)

        if (fgThread != 0 && fgThread != curThread)
            DllCall("User32\AttachThreadInput", "UInt", curThread, "UInt", fgThread, "Int", 0)
    }

    static GetWindowMonitor(hwnd) {
        if !hwnd || !WinExist("ahk_id " . hwnd)
            return this.GetCurrentMouseMonitor()

        wx := 0, wy := 0, ww := 0, wh := 0
        minMax := 0
        try minMax := WinGetMinMax("ahk_id " . hwnd)
        catch
            return this.GetCurrentMouseMonitor()

        if (minMax == -1) {
            wp := Buffer(44, 0)
            NumPut("UInt", 44, wp, 0)
            if DllCall("User32\GetWindowPlacement", "Ptr", hwnd, "Ptr", wp) {
                rcL := NumGet(wp, 28, "Int")
                rcT := NumGet(wp, 32, "Int")
                rcR := NumGet(wp, 36, "Int")
                rcB := NumGet(wp, 40, "Int")
                wx := rcL, wy := rcT, ww := rcR - rcL, wh := rcB - rcT
            }
        } else {
            try WinGetPos(&wx, &wy, &ww, &wh, "ahk_id " . hwnd)
        }

        if (ww > 0 && wh > 0 && wx > -10000 && wy > -10000) {
            midX := wx + (ww // 2)
            midY := wy + (wh // 2)

            Loop MonitorGetCount() {
                wL := 0, wT := 0, wR := 0, wB := 0
                MonitorGetWorkArea(A_Index, &wL, &wT, &wR, &wB)
                if (midX >= wL && midX < wR && midY >= wT && midY < wB)
                    return A_Index
            }
        }
        return this.GetCurrentMouseMonitor()
    }

    static GetCurrentMouseMonitor() {
        oldCoord := A_CoordModeMouse
        CoordMode("Mouse", "Screen")
        MouseGetPos(&mX, &mY)
        CoordMode("Mouse", oldCoord)

        Loop MonitorGetCount() {
            wL := 0, wT := 0, wR := 0, wB := 0
            MonitorGetWorkArea(A_Index, &wL, &wT, &wR, &wB)
            if (mX >= wL && mX < wR && mY >= wT && mY < wB)
                return A_Index
        }
        return MonitorGetPrimary()
    }

    static GetCandidateWindows(targetMon) {
        mL := 0, mT := 0, mR := 0, mB := 0
        MonitorGet(targetMon, &mL, &mT, &mR, &mB)
        candidates := []
        myPID := ProcessExist()

        static ignoreClasses := Map(
            "Progman", true,
            "WorkerW", true,
            "Shell_TrayWnd", true,
            "Shell_SecondaryTrayWnd", true,
            "Windows.UI.Core.CoreWindow", true,
            "XamlExplorerHostIslandWindow", true,
            "TPd6k3yfK9GC8Xa2gUWQYDbrJDfVrQmjhWd", true,
            "MultitaskingViewFrame", true,
            "ForegroundStaging", true,
            "Shell_InputSwitchTopLevelWindow", true
        )

        for hwnd in WinGetList() {
            if !WinExist("ahk_id " . hwnd)
                continue

            try {
                if (WinGetPID(hwnd) == myPID)
                    continue
            } catch {
                continue
            }

            className := ""
            try className := WinGetClass(hwnd)
            catch
                continue
            if ignoreClasses.Has(className) || InStr(className, "Popup")
                continue

            title := ""
            try title := WinGetTitle(hwnd)
            catch
                continue
            if (title == "")
                continue

            exStyle := 0
            try exStyle := WinGetExStyle(hwnd)
            catch
                continue
            if ((exStyle & 0x00000080) && !(exStyle & 0x00040000))
                continue

            owner := DllCall("User32\GetWindow", "Ptr", hwnd, "UInt", 4, "Ptr")
            if (owner != 0 && DllCall("User32\IsWindowVisible", "Ptr", owner))
                continue

            if !DllCall("User32\IsWindowVisible", "Ptr", hwnd)
                continue

            cloaked := 0
            DllCall("dwmapi\DwmGetWindowAttribute", "Ptr", hwnd, "UInt", 14, "UInt*", &cloaked, "UInt", 4)
            if (cloaked != 0)
                continue

            if !this.IsWindowBelongToMonitor(hwnd, mL, mT, mR, mB)
                continue

            candidates.Push(hwnd)
        }
        return candidates
    }

    static IsWindowBelongToMonitor(hwnd, mL, mT, mR, mB) {
        minMax := 0
        try minMax := WinGetMinMax(hwnd)
        catch
            return false

        if (minMax == -1) {
            wp := Buffer(44, 0)
            NumPut("UInt", 44, wp, 0)
            if DllCall("User32\GetWindowPlacement", "Ptr", hwnd, "Ptr", wp) {
                rcL := NumGet(wp, 28, "Int")
                rcT := NumGet(wp, 32, "Int")
                rcR := NumGet(wp, 36, "Int")
                rcB := NumGet(wp, 40, "Int")

                if ((rcR - rcL) < 60 || (rcB - rcT) < 60)
                    return false

                midX := (rcL + rcR) // 2
                midY := (rcT + rcB) // 2
                return (midX >= mL && midX < mR && midY >= mT && midY < mB)
            }
            return false
        }

        try {
            wX := 0, wy := 0, ww := 0, wh := 0
            WinGetPos(&wX, &wy, &ww, &wh, "ahk_id " . hwnd)
            if (wW < 60 || wh < 60)
                return false

            midX := wX + (wW // 2)
            midY := wy + (wh // 2)
            return (midX >= mL && midX < mR && midY >= mT && midY < mB)
        }
        return false
    }

    static GetDwmFrameCompensation(hwnd) {
        comp := { left: 0, top: 0, right: 0, bottom: 0 }
        rectBuf := Buffer(16, 0)
        if (DllCall("dwmapi\DwmGetWindowAttribute", "Ptr", hwnd, "UInt", 9, "Ptr", rectBuf, "UInt", 16) == 0) {
            fL := NumGet(rectBuf, 0, "Int")
            fT := NumGet(rectBuf, 4, "Int")
            fR := NumGet(rectBuf, 8, "Int")
            fB := NumGet(rectBuf, 12, "Int")

            try {
                wX := 0, wy := 0, ww := 0, wh := 0
                WinGetPos(&wX, &wy, &ww, &wh, "ahk_id " . hwnd)
                if (wX > -1000 && wy > -1000 && ww > 50 && wh > 50) {
                    cL := fL - wX
                    cT := fT - wy
                    cR := (wX + ww) - fR
                    cB := (wy + wh) - fB

                    comp.left   := Max(0, Min(25, cL))
                    comp.top    := Max(0, Min(25, cT))
                    comp.right  := Max(0, Min(25, cR))
                    comp.bottom := Max(0, Min(25, cB))
                }
            }
        }
        return comp
    }
}

; ==============================================================================
;           【悬浮图标分屏触发包装器 (与 F2 + 1/2/3/4/5/6 行为完全一致)】
; ==============================================================================
TriggerTile1(*) => WindowTileManager.MaximizeAll()
TriggerTile2(*) => WindowTileManager.Tile(2)
TriggerTile3(*) => WindowTileManager.Tile(3)
TriggerTile4(*) => WindowTileManager.Tile(4)
TriggerTile5(*) => WindowTileManager.StackFive()
TriggerTile6(*) => WindowTileManager.Tile(6)
````

---

### 27. `Z-Modules\notification_server.py`

* **文件名**：`notification_server.py`
* **相对路径**：`Z-Modules\notification_server.py`
* **绝对路径**：`C:\Users\raymond\Desktop\Hotkey-R\Z-Modules\notification_server.py`
* **文件类型**：Python 脚本 (`.py`)
* **代码行数**：576 行

````python
# -*- coding: utf-8 -*-
"""
Independent Notification & Toast Service for Hotkey-R Project
Path: Z-Modules/notification_server.py
Port: 127.0.0.1:15057
"""

import os
import sys
import re
import json
import math
import time
import wave
import socket
import struct
import atexit
import tempfile
import winsound
import subprocess
import threading
from pathlib import Path
from http.server import HTTPServer, BaseHTTPRequestHandler

import ctypes
from ctypes import wintypes

PORT = 15057
SCRIPT_DIR = Path(__file__).resolve().parent
PROJECT_DIR = SCRIPT_DIR.parent
LOG_FILE = SCRIPT_DIR / "notification_server.log"
MUTEX_NAME = "Local\\Raymond_NotificationService_Mutex_15057"

# ------------------------------------------------------------------------------
# 1. Strictly-typed Win32 API & Pre-emptive Single-Instance Guard
# ------------------------------------------------------------------------------
kernel32 = ctypes.WinDLL("kernel32", use_last_error=True)
user32 = ctypes.WinDLL("user32", use_last_error=True)

class MONITORINFOEXW(ctypes.Structure):
    _fields_ = [
        ("cbSize", wintypes.DWORD),
        ("rcMonitor", wintypes.RECT),
        ("rcWork", wintypes.RECT),
        ("dwFlags", wintypes.DWORD),
        ("szDevice", wintypes.WCHAR * 32),
    ]

kernel32.CreateMutexW.argtypes = [wintypes.LPVOID, wintypes.BOOL, wintypes.LPCWSTR]
kernel32.CreateMutexW.restype = wintypes.HANDLE
kernel32.CloseHandle.argtypes = [wintypes.HANDLE]
kernel32.CloseHandle.restype = wintypes.BOOL

user32.SetWindowPos.argtypes = [wintypes.HWND, wintypes.HWND, ctypes.c_int, ctypes.c_int, ctypes.c_int, ctypes.c_int, wintypes.UINT]
user32.SetWindowPos.restype = wintypes.BOOL
user32.MonitorFromPoint.argtypes = [wintypes.POINT, wintypes.DWORD]
user32.MonitorFromPoint.restype = wintypes.HMONITOR
user32.GetMonitorInfoW.argtypes = [wintypes.HMONITOR, ctypes.POINTER(MONITORINFOEXW)]
user32.GetMonitorInfoW.restype = wintypes.BOOL

g_mutex = None

def enforce_strict_single_instance():
    global g_mutex
    try:
        with socket.create_connection(("127.0.0.1", PORT), timeout=0.25) as s:
            s.sendall(b"GET /ping HTTP/1.1\r\nHost: 127.0.0.1\r\nConnection: close\r\n\r\n")
            resp = s.recv(512)
            if b"OK" in resp:
                sys.exit(0)
    except Exception:
        pass

    ERROR_ALREADY_EXISTS = 183
    g_mutex = kernel32.CreateMutexW(None, True, MUTEX_NAME)
    if ctypes.get_last_error() == ERROR_ALREADY_EXISTS:
        sys.exit(0)

enforce_strict_single_instance()

def cleanup_mutex():
    global g_mutex
    if g_mutex:
        kernel32.CloseHandle(g_mutex)
        g_mutex = None

atexit.register(cleanup_mutex)

# ------------------------------------------------------------------------------
# 2. Dynamic Qt Framework Detection & Adaptive Import
# ------------------------------------------------------------------------------
try:
    from PySide6 import QtCore, QtGui, QtWidgets
    from PySide6.QtCore import Qt, QTimer, Signal
    from PySide6.QtWidgets import (QApplication, QWidget, QVBoxLayout, QHBoxLayout,
                                   QLabel, QGraphicsDropShadowEffect,
                                   QSystemTrayIcon, QMenu)
    from PySide6.QtGui import QIcon, QFont, QCursor, QColor, QPixmap, QPainter, QBrush, QPen
    QT_FRAMEWORK = "PySide6"
except ImportError:
    try:
        from PyQt6 import QtCore, QtGui, QtWidgets
        from PyQt6.QtCore import Qt, QTimer, pyqtSignal as Signal
        from PyQt6.QtWidgets import (QApplication, QWidget, QVBoxLayout, QHBoxLayout,
                                       QLabel, QGraphicsDropShadowEffect,
                                       QSystemTrayIcon, QMenu)
        from PyQt6.QtGui import QIcon, QFont, QCursor, QColor, QPixmap, QPainter, QBrush, QPen
        QT_FRAMEWORK = "PyQt6"
    except ImportError:
        try:
            from PyQt5 import QtCore, QtGui, QtWidgets
            from PyQt5.QtCore import Qt, QTimer, pyqtSignal as Signal
            from PyQt5.QtWidgets import (QApplication, QWidget, QVBoxLayout, QHBoxLayout,
                                           QLabel, QGraphicsDropShadowEffect,
                                           QSystemTrayIcon, QMenu)
            from PyQt5.QtGui import QIcon, QFont, QCursor, QColor, QPixmap, QPainter, QBrush, QPen
            QT_FRAMEWORK = "PyQt5"
        except ImportError:
            sys.exit(1)

if hasattr(Qt, "WindowType"):
    FLAG_FRAMELESS_TOOL = Qt.WindowType.FramelessWindowHint | Qt.WindowType.WindowStaysOnTopHint | Qt.WindowType.Tool
    WA_TRANSLUCENT = Qt.WidgetAttribute.WA_TranslucentBackground
    WA_SHOW_NO_ACTIVATE = Qt.WidgetAttribute.WA_ShowWithoutActivating
    TRAY_TRIGGER = QSystemTrayIcon.ActivationReason.Trigger
else:
    FLAG_FRAMELESS_TOOL = Qt.FramelessWindowHint | Qt.WindowStaysOnTopHint | Qt.Tool
    WA_TRANSLUCENT = Qt.WA_TranslucentBackground
    WA_SHOW_NO_ACTIVATE = Qt.WA_ShowWithoutActivating
    TRAY_TRIGGER = QSystemTrayIcon.Trigger

def log(msg: str):
    ts = time.strftime("%Y-%m-%d %H:%M:%S")
    line = f"[{ts}] {msg}"
    try:
        with open(LOG_FILE, "a", encoding="utf-8") as f:
            f.write(line + "\n")
    except Exception:
        pass

def normalize_hex_color(raw: str) -> str:
    if not raw or not isinstance(raw, str):
        return ""
    val = raw.strip().lstrip("#")
    if re.fullmatch(r"[0-9a-fA-F]{6}", val):
        return f"#{val.upper()}"
    return ""

def resolve_notification_icon() -> QIcon:
    candidates = [
        Path(r"C:\Users\raymond\Desktop\Hotkey-R\Z-Resources\photo\notification.png"),
        PROJECT_DIR / "Z-Resources" / "photo" / "notification.png",
        PROJECT_DIR / "photo" / "notification.png",
        SCRIPT_DIR / "notification.png",
    ]
    for p in candidates:
        if p.exists():
            ico = QIcon(str(p))
            if not ico.isNull():
                return ico

    pm = QPixmap(32, 32)
    pm.fill(Qt.GlobalColor.transparent if hasattr(Qt, "GlobalColor") else Qt.transparent)
    painter = QPainter(pm)
    painter.setRenderHint(QPainter.RenderHint.Antialiasing if hasattr(QPainter, "RenderHint") else QPainter.Antialiasing)
    painter.setBrush(QBrush(QColor("#0EA5E9")))
    painter.setPen(Qt.PenStyle.NoPen if hasattr(Qt, "PenStyle") else Qt.NoPen)
    painter.drawEllipse(3, 3, 26, 26)
    painter.setBrush(QBrush(QColor("#FFFFFF")))
    painter.drawEllipse(13, 8, 6, 10)
    painter.drawEllipse(13, 20, 6, 4)
    painter.end()
    return QIcon(pm)

# ------------------------------------------------------------------------------
# 3. Crisp Notification Sound Synthesizer & Non-Blocking Player
# ------------------------------------------------------------------------------
class SoundPlayer:
    WAV_PATH = Path(tempfile.gettempdir()) / "hotkey_r_notification_ding_v3.wav"
    _lock = threading.Lock()

    @staticmethod
    def parse_sound_name(raw_sound) -> str:
        if isinstance(raw_sound, bool):
            return "ding" if raw_sound else ""
        if raw_sound is None:
            return ""
        name = str(raw_sound).strip().lower()
        if name in ("", "none", "false", "0"):
            return ""
        if name in ("true", "1", "default"):
            return "ding"
        return name

    @staticmethod
    def _synthesize_ding_pcm(sample_rate: int = 44100, duration: float = 0.36) -> bytes:
        total_samples = int(sample_rate * duration)
        attack_samples = max(1, int(sample_rate * 0.0022))
        tail_samples = max(1, int(sample_rate * 0.035))
        f0 = 1318.51  # E6: crisp, clear, pleasant iOS-style celesta/glass chime
        two_pi = 2.0 * math.pi

        left_buf = [0.0] * total_samples
        right_buf = [0.0] * total_samples

        for i in range(total_samples):
            t = i / sample_rate

            # Smooth raised-cosine strike prevents digital click while keeping crisp attack
            att = 0.5 * (1.0 - math.cos(math.pi * i / attack_samples)) if i < attack_samples else 1.0
            tail = 0.5 * (1.0 + math.cos(math.pi * (i - (total_samples - tail_samples)) / tail_samples)) if i >= total_samples - tail_samples else 1.0
            win = att * tail

            # Dual-stage amplitude envelope: snappy percussive hit + silky crystal tail
            amp_env = (0.52 * math.exp(-26.0 * t) + 0.48 * math.exp(-9.5 * t)) * win

            # FM modulation index sweeps down rapidly: bright glassy strike -> pure warm ring
            fm_idx_2 = 1.65 * math.exp(-48.0 * t)
            fm_idx_1 = 0.55 * math.exp(-28.0 * t)

            # Soft woody/felt mallet body at sub-octave (eliminates harsh electronic beep feel)
            mallet_body = 0.22 * math.exp(-55.0 * t) * math.sin(two_pi * (f0 * 0.5) * t)

            # Subtle stereo detune (±0.6 Hz) for Apple-like spatial richness
            f_l = f0 - 0.6
            f_r = f0 + 0.6
            mod_l = fm_idx_2 * math.sin(two_pi * (f_l * 2.0) * t) + fm_idx_1 * math.sin(two_pi * f_l * t)
            mod_r = fm_idx_2 * math.sin(two_pi * (f_r * 2.0) * t) + fm_idx_1 * math.sin(two_pi * f_r * t)

            core_l = 0.78 * math.sin(two_pi * f_l * t + mod_l) + 0.16 * math.exp(-22.0 * t) * math.sin(two_pi * (f_l * 2.0) * t)
            core_r = 0.78 * math.sin(two_pi * f_r * t + mod_r) + 0.16 * math.exp(-22.0 * t) * math.sin(two_pi * (f_r * 2.0) * t)

            left_buf[i] = (core_l * amp_env) + (mallet_body * win)
            right_buf[i] = (core_r * amp_env) + (mallet_body * win)

        # Subtle stereo early-reflection ambience (11ms / 17ms)
        d1 = int(sample_rate * 0.011)
        d2 = int(sample_rate * 0.017)
        frames = bytearray(total_samples * 4)
        gain = 0.44 * 32767.0

        for i in range(total_samples):
            s_l = left_buf[i] + (0.14 * right_buf[i - d1] if i >= d1 else 0.0) + (0.08 * left_buf[i - d2] if i >= d2 else 0.0)
            s_r = right_buf[i] + (0.14 * left_buf[i - d1] if i >= d1 else 0.0) + (0.08 * right_buf[i - d2] if i >= d2 else 0.0)
            val_l = int(max(-32767, min(32767, s_l * gain)))
            val_r = int(max(-32767, min(32767, s_r * gain)))
            struct.pack_into("<hh", frames, i * 4, val_l, val_r)

        return bytes(frames)

    @classmethod
    def ensure_ding_wav(cls) -> Path:
        with cls._lock:
            if cls.WAV_PATH.exists() and cls.WAV_PATH.stat().st_size > 44:
                return cls.WAV_PATH
            pcm_data = cls._synthesize_ding_pcm()
            tmp_path = cls.WAV_PATH.with_suffix(".tmp")
            with wave.open(str(tmp_path), "wb") as wf:
                wf.setnchannels(2)
                wf.setsampwidth(2)
                wf.setframerate(44100)
                wf.writeframes(pcm_data)
            os.replace(tmp_path, cls.WAV_PATH)
            return cls.WAV_PATH

    @classmethod
    def play(cls, sound_name: str = "ding"):
        parsed = cls.parse_sound_name(sound_name)
        if not parsed:
            return
        try:
            wav_path = cls.ensure_ding_wav()
            flags = winsound.SND_FILENAME | winsound.SND_ASYNC | winsound.SND_NODEFAULT
            winsound.PlaySound(str(wav_path), flags)
        except Exception as e:
            log(f"Sound playback failed ({parsed}): {e}")
            try:
                winsound.MessageBeep(winsound.MB_OK)
            except Exception:
                pass


# ------------------------------------------------------------------------------
# 4. Modern White-Card Toast with Optional Per-Call Style Overrides
# ------------------------------------------------------------------------------
class NotificationBridge(QtCore.QObject):
    show_toast_signal = Signal(dict)
    hide_toast_signal = Signal()
    play_sound_signal = Signal(str)

g_bridge = NotificationBridge()

class ModernWhiteToast(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowFlags(FLAG_FRAMELESS_TOOL)
        self.setAttribute(WA_TRANSLUCENT)
        self.setAttribute(WA_SHOW_NO_ACTIVATE)

        self.layout_outer = QVBoxLayout(self)
        self.layout_outer.setContentsMargins(16, 16, 16, 16)

        self.card = QWidget(self)
        self.card.setObjectName("toastCard")
        self.card_layout = QHBoxLayout(self.card)
        self.card_layout.setContentsMargins(16, 10, 18, 10)
        self.card_layout.setSpacing(10)

        self.icon_label = QLabel(self.card)
        self.icon_label.setFont(QFont("Segoe UI Emoji", 12))

        self.text_label = QLabel(self.card)
        self.text_label.setFont(QFont("Microsoft YaHei UI", 10, QFont.Weight.Medium if hasattr(QFont, "Weight") else 57))
        self.text_label.setWordWrap(False)

        self.card_layout.addWidget(self.icon_label)
        self.card_layout.addWidget(self.text_label)
        self.layout_outer.addWidget(self.card)

        shadow = QGraphicsDropShadowEffect(self)
        shadow.setBlurRadius(24)
        shadow.setOffset(0, 6)
        shadow.setColor(QColor(15, 23, 42, 42))
        self.card.setGraphicsEffect(shadow)

        self.hide_timer = QTimer(self)
        self.hide_timer.setSingleShot(True)
        self.hide_timer.timeout.connect(self.hide_toast)

    def show_toast(self, data: dict):
        sound_name = SoundPlayer.parse_sound_name(data.get("sound"))
        if sound_name:
            SoundPlayer.play(sound_name)

        text = str(data.get("text", "")).strip()
        if not text:
            return
        duration = int(data.get("duration", 1600))
        if duration <= 0:
            duration = 1600

        font_name = str(data.get("font", "Microsoft YaHei UI")).strip() or "Microsoft YaHei UI"
        font_size = float(data.get("fontSize", 10))
        font_bold = bool(data.get("fontBold", False))
        weight = (QFont.Weight.Bold if font_bold else QFont.Weight.Medium) if hasattr(QFont, "Weight") else (75 if font_bold else 57)

        text_color = normalize_hex_color(data.get("textColor", "")) or "#1E293B"
        bg_color = normalize_hex_color(data.get("bgColor", "")) or "#FFFFFF"
        border_color = normalize_hex_color(data.get("borderColor", "")) or "#E2E8F0"
        pad_x = int(data.get("paddingX", 16))
        pad_y = int(data.get("paddingY", 10))
        radius = int(data.get("radius", 12))

        self.card_layout.setContentsMargins(pad_x, pad_y, pad_x + 2, pad_y)
        self.card.setStyleSheet(f"""
            QWidget#toastCard {{
                background-color: {bg_color};
                border: 1px solid {border_color};
                border-radius: {radius}px;
            }}
        """)

        self.icon_label.hide()
        self.text_label.setFont(QFont(font_name, round(font_size), weight))
        self.text_label.setStyleSheet(f"color: {text_color}; background: transparent;")
        self.text_label.setText(text)

        self.adjustSize()

        anchor = str(data.get("anchor", "")).strip()
        if anchor == "caret" and "x" in data and "y" in data:
            ref_x = int(data["x"])
            ref_y = int(data["y"])
            caret_h = int(data.get("caretHeight", 20))
        else:
            cur = QCursor.pos()
            ref_x, ref_y = cur.x(), cur.y()
            caret_h = 0

        pt = wintypes.POINT(ref_x, ref_y)
        hmon = user32.MonitorFromPoint(pt, 2)
        mi = MONITORINFOEXW()
        mi.cbSize = ctypes.sizeof(MONITORINFOEXW)
        if user32.GetMonitorInfoW(hmon, ctypes.byref(mi)):
            wL, wT, wR, wB = mi.rcWork.left, mi.rcWork.top, mi.rcWork.right, mi.rcWork.bottom
        else:
            wL, wT, wR, wB = 0, 0, 1920, 1080

        gw, gh = self.width(), self.height()
        if anchor == "caret":
            pos_x = max(wL + 8, min(ref_x, wR - gw - 8))
            pos_y = ref_y + 6
            if pos_y + gh > wB:
                pos_y = max(wT + 8, (ref_y - caret_h) - gh - 6)
        else:
            pos_x = ref_x + 14
            pos_y = ref_y + 14
            if pos_x + gw > wR:
                pos_x = ref_x - gw - 8
            if pos_y + gh > wB:
                pos_y = ref_y - gh - 8
            pos_x = max(wL + 8, min(pos_x, wR - gw - 8))
            pos_y = max(wT + 8, min(pos_y, wB - gh - 8))

        self.move(pos_x, pos_y)
        self.show()

        hwnd = int(self.winId())
        # HWND_TOPMOST (-1), SWP_NOSIZE | SWP_NOMOVE | SWP_NOACTIVATE | SWP_SHOWWINDOW = 0x0053
        user32.SetWindowPos(hwnd, -1, 0, 0, 0, 0, 0x0053)

        self.hide_timer.start(duration)

    def hide_toast(self):
        self.hide_timer.stop()
        self.hide()


class NotificationTrayController:
    def __init__(self, app: QApplication, toast: ModernWhiteToast):
        self.app = app
        self.toast = toast
        self.tray = QSystemTrayIcon(resolve_notification_icon(), self.app)
        self.tray.setToolTip("Raymond 独立通知中心 (端口 15057)")

        self.menu = QMenu()
        self.menu.setStyleSheet("""
            QMenu {
                background-color: #FFFFFF;
                border: 1px solid #CBD5E1;
                border-radius: 8px;
                padding: 4px;
            }
            QMenu::item {
                padding: 6px 18px;
                border-radius: 5px;
                color: #1E293B;
            }
            QMenu::item:selected {
                background-color: #EFF6FF;
                color: #1D4ED8;
            }
        """)

        act_test = self.menu.addAction("🔔 测试通知气泡")
        act_test_ding = self.menu.addAction("🔊 测试提示音 (叮)")
        act_reload = self.menu.addAction("🔄 重载通知中心")
        self.menu.addSeparator()
        act_exit = self.menu.addAction("❌ 退出通知中心")

        act_test.triggered.connect(self.test_toast)
        act_test_ding.triggered.connect(self.test_ding)
        act_reload.triggered.connect(self.reload_service)
        act_exit.triggered.connect(self.exit_service)

        self.tray.setContextMenu(self.menu)
        self.tray.activated.connect(self.on_tray_activated)
        self.tray.show()

    def on_tray_activated(self, reason):
        if reason == TRAY_TRIGGER:
            self.test_toast()

    def test_toast(self):
        self.toast.show_toast({
            "text": "✅ Raymond 独立通知中心 (127.0.0.1:15057) 运行正常！",
            "duration": 1800,
            "type": "info"
        })

    def test_ding(self):
        self.toast.show_toast({
            "text": "🔔 提示音测试 (叮)",
            "duration": 1400,
            "type": "info",
            "sound": "ding"
        })

    def reload_service(self):
        cleanup_mutex()
        pyw = sys.executable
        if pyw.lower().endswith("python.exe"):
            cand = Path(pyw).with_name("pythonw.exe")
            if cand.exists():
                pyw = str(cand)
        creation_flags = getattr(subprocess, "CREATE_NO_WINDOW", 0x08000000)
        subprocess.Popen([pyw, str(Path(__file__).resolve())], cwd=str(SCRIPT_DIR), creationflags=creation_flags)
        self.tray.hide()
        self.app.quit()

    def exit_service(self):
        self.tray.hide()
        cleanup_mutex()
        self.app.quit()


# ------------------------------------------------------------------------------
# 5. Local HTTP Control Server (127.0.0.1:15057)
# ------------------------------------------------------------------------------
class NotificationHandler(BaseHTTPRequestHandler):
    def log_message(self, format, *args):
        pass

    def _send_ok(self, body: str = "OK"):
        data = body.encode("utf-8")
        self.send_response(200)
        self.send_header("Content-Type", "text/plain; charset=utf-8")
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)

    def do_GET(self):
        if self.path == "/ping":
            self._send_ok("OK")
        else:
            self._send_ok("READY")

    def do_POST(self):
        content_len = int(self.headers.get("Content-Length", 0))
        raw = self.rfile.read(content_len).decode("utf-8", errors="ignore") if content_len > 0 else "{}"
        if self.path == "/toast":
            try:
                data = json.loads(raw)
                if isinstance(data, dict):
                    g_bridge.show_toast_signal.emit(data)
            except Exception as e:
                log(f"Invalid toast json: {e}")
            self._send_ok("OK")
        elif self.path == "/sound":
            sound_name = "ding"
            try:
                data = json.loads(raw) if raw.strip() else {}
                if isinstance(data, dict):
                    parsed = SoundPlayer.parse_sound_name(data.get("sound", "ding"))
                    sound_name = parsed or "ding"
            except Exception as e:
                log(f"Invalid sound json: {e}")
            g_bridge.play_sound_signal.emit(sound_name)
            self._send_ok("OK")
        elif self.path == "/hide_toast":
            g_bridge.hide_toast_signal.emit()
            self._send_ok("OK")
        else:
            self._send_ok("OK")


def run_http_server():
    server = HTTPServer(("127.0.0.1", PORT), NotificationHandler)
    server.serve_forever()


def main():
    try:
        SoundPlayer.ensure_ding_wav()
    except Exception as e:
        log(f"Failed to prebuild ding wav: {e}")

    app = QApplication(sys.argv)
    app.setQuitOnLastWindowClosed(False)
    app.setWindowIcon(resolve_notification_icon())

    toast = ModernWhiteToast()
    g_bridge.show_toast_signal.connect(toast.show_toast)
    g_bridge.hide_toast_signal.connect(toast.hide_toast)
    g_bridge.play_sound_signal.connect(SoundPlayer.play)

    tray_ctrl = NotificationTrayController(app, toast)

    t = threading.Thread(target=run_http_server, daemon=True)
    t.start()

    sys.exit(app.exec())


if __name__ == "__main__":
    main()
````

---

### 28. `Z-Modules\pinned_cluster_config.json`

* **文件名**：`pinned_cluster_config.json`
* **相对路径**：`Z-Modules\pinned_cluster_config.json`
* **绝对路径**：`C:\Users\raymond\Desktop\Hotkey-R\Z-Modules\pinned_cluster_config.json`
* **文件类型**：JSON 配置文件 (`.json`)
* **代码行数**：3 行

````json
{
  "transparency": 95
}
````

---

### 29. `Z-Modules\pinned_cluster_server.py`

* **文件名**：`pinned_cluster_server.py`
* **相对路径**：`Z-Modules\pinned_cluster_server.py`
* **绝对路径**：`C:\Users\raymond\Desktop\Hotkey-R\Z-Modules\pinned_cluster_server.py`
* **文件类型**：Python 脚本 (`.py`)
* **代码行数**：1215 行

````python
# -*- coding: utf-8 -*-
"""
Pinned Radial Cluster Window Service for Hotkey-R Project
Path: Z-Modules/pinned_cluster_server.py
Port: 127.0.0.1:15060
"""

import os
import re
import sys
import json
import time
import socket
import atexit
import subprocess
import threading
from pathlib import Path
from http.server import HTTPServer, BaseHTTPRequestHandler

import ctypes
from ctypes import wintypes

PORT = 15060
DEFAULT_TRANSPARENCY = 30      # Default 30% transparency (70% opacity)
EDGE_PADDING = 10              # Strict 10px padding around icon bounding box
WINDOW_TITLE = "RaymondPinnedCluster"
ACTION_MSG_NAME = "RAYMOND_PINNED_CLUSTER_ACTION"

SCRIPT_DIR = Path(__file__).resolve().parent
PROJECT_DIR = SCRIPT_DIR.parent
CONFIG_FILE = SCRIPT_DIR / "pinned_cluster_config.json"
ACTION_FILE = SCRIPT_DIR / "pinned_action.json"
MUTEX_NAME = "Local\\Raymond_PinnedClusterService_Mutex_15060"

# ------------------------------------------------------------------------------
# 1. Win32 API & Single Instance Guard
# ------------------------------------------------------------------------------
kernel32 = ctypes.WinDLL("kernel32", use_last_error=True)
user32 = ctypes.WinDLL("user32", use_last_error=True)

class MONITORINFOEXW(ctypes.Structure):
    _fields_ = [
        ("cbSize", wintypes.DWORD),
        ("rcMonitor", wintypes.RECT),
        ("rcWork", wintypes.RECT),
        ("dwFlags", wintypes.DWORD),
        ("szDevice", wintypes.WCHAR * 32),
    ]

kernel32.CreateMutexW.argtypes = [wintypes.LPVOID, wintypes.BOOL, wintypes.LPCWSTR]
kernel32.CreateMutexW.restype = wintypes.HANDLE
kernel32.CloseHandle.argtypes = [wintypes.HANDLE]
kernel32.CloseHandle.restype = wintypes.BOOL

user32.MonitorFromPoint.argtypes = [wintypes.POINT, wintypes.DWORD]
user32.MonitorFromPoint.restype = wintypes.HMONITOR
user32.GetMonitorInfoW.argtypes = [wintypes.HMONITOR, ctypes.POINTER(MONITORINFOEXW)]
user32.GetMonitorInfoW.restype = wintypes.BOOL
user32.GetCursorPos.argtypes = [ctypes.POINTER(wintypes.POINT)]
user32.GetCursorPos.restype = wintypes.BOOL
user32.SetWindowPos.argtypes = [
    wintypes.HWND, wintypes.HWND,
    ctypes.c_int, ctypes.c_int, ctypes.c_int, ctypes.c_int,
    wintypes.UINT
]
user32.SetWindowPos.restype = wintypes.BOOL
user32.GetWindowLongPtrW.argtypes = [wintypes.HWND, ctypes.c_int]
user32.GetWindowLongPtrW.restype = ctypes.c_ssize_t
user32.SetWindowLongPtrW.argtypes = [wintypes.HWND, ctypes.c_int, ctypes.c_ssize_t]
user32.SetWindowLongPtrW.restype = ctypes.c_ssize_t
user32.RegisterWindowMessageW.argtypes = [wintypes.LPCWSTR]
user32.RegisterWindowMessageW.restype = wintypes.UINT
user32.PostMessageW.argtypes = [wintypes.HWND, wintypes.UINT, wintypes.WPARAM, wintypes.LPARAM]
user32.PostMessageW.restype = wintypes.BOOL
user32.IsWindow.argtypes = [wintypes.HWND]
user32.IsWindow.restype = wintypes.BOOL

WM_PINNED_ACTION = user32.RegisterWindowMessageW(ACTION_MSG_NAME)
g_mutex = None


def enforce_strict_single_instance():
    global g_mutex
    try:
        with socket.create_connection(("127.0.0.1", PORT), timeout=0.25) as s:
            s.sendall(b"GET /ping HTTP/1.1\r\nHost: 127.0.0.1\r\nConnection: close\r\n\r\n")
            resp = s.recv(512)
            if b"OK" in resp:
                sys.exit(0)
    except Exception:
        pass

    g_mutex = kernel32.CreateMutexW(None, True, MUTEX_NAME)
    if ctypes.get_last_error() == 183:
        sys.exit(0)


enforce_strict_single_instance()


def cleanup_mutex():
    global g_mutex
    if g_mutex:
        kernel32.CloseHandle(g_mutex)
        g_mutex = None


atexit.register(cleanup_mutex)


# ------------------------------------------------------------------------------
# 2. Qt Adaptive Import (PySide6 / PyQt6 / PyQt5)
# ------------------------------------------------------------------------------
try:
    from PySide6 import QtCore, QtGui, QtWidgets
    from PySide6.QtCore import Qt, QTimer, Signal, QRect
    from PySide6.QtWidgets import (
        QApplication, QWidget, QVBoxLayout, QHBoxLayout, QLabel,
        QPushButton, QMenu, QSystemTrayIcon, QSlider, QFrame
    )
    from PySide6.QtGui import QIcon, QFont, QCursor, QColor, QPixmap, QPainter, QBrush
except ImportError:
    try:
        from PyQt6 import QtCore, QtGui, QtWidgets
        from PyQt6.QtCore import Qt, QTimer, pyqtSignal as Signal, QRect
        from PyQt6.QtWidgets import (
            QApplication, QWidget, QVBoxLayout, QHBoxLayout, QLabel,
            QPushButton, QMenu, QSystemTrayIcon, QSlider, QFrame
        )
        from PyQt6.QtGui import QIcon, QFont, QCursor, QColor, QPixmap, QPainter, QBrush
    except ImportError:
        from PyQt5 import QtCore, QtGui, QtWidgets
        from PyQt5.QtCore import Qt, QTimer, pyqtSignal as Signal, QRect
        from PyQt5.QtWidgets import (
            QApplication, QWidget, QVBoxLayout, QHBoxLayout, QLabel,
            QPushButton, QMenu, QSystemTrayIcon, QSlider, QFrame
        )
        from PyQt5.QtGui import QIcon, QFont, QCursor, QColor, QPixmap, QPainter, QBrush

if hasattr(Qt, "WindowType"):
    FLAG_POPUP = (
        Qt.WindowType.FramelessWindowHint
        | Qt.WindowType.WindowStaysOnTopHint
        | Qt.WindowType.Tool
    )
    if hasattr(Qt.WindowType, "WindowDoesNotAcceptFocus"):
        FLAG_POPUP |= Qt.WindowType.WindowDoesNotAcceptFocus
    WA_TRANSLUCENT = Qt.WidgetAttribute.WA_TranslucentBackground
    CURSOR_POINTER = Qt.CursorShape.PointingHandCursor
    CURSOR_SIZEALL = Qt.CursorShape.SizeAllCursor
    MOUSE_LEFT = Qt.MouseButton.LeftButton
    MOUSE_RIGHT = Qt.MouseButton.RightButton
    TRAY_TRIGGER = QSystemTrayIcon.ActivationReason.Trigger
    ORIENT_HORIZONTAL = Qt.Orientation.Horizontal
    ALIGN_CENTER = Qt.AlignmentFlag.AlignCenter
    SMOOTH_TRANSFORM = Qt.TransformationMode.SmoothTransformation
    KEEP_ASPECT = Qt.AspectRatioMode.KeepAspectRatio
else:
    FLAG_POPUP = Qt.FramelessWindowHint | Qt.WindowStaysOnTopHint | Qt.Tool
    if hasattr(Qt, "WindowDoesNotAcceptFocus"):
        FLAG_POPUP |= Qt.WindowDoesNotAcceptFocus
    WA_TRANSLUCENT = Qt.WA_TranslucentBackground
    CURSOR_POINTER = Qt.PointingHandCursor
    CURSOR_SIZEALL = Qt.SizeAllCursor
    MOUSE_LEFT = Qt.LeftButton
    MOUSE_RIGHT = Qt.RightButton
    TRAY_TRIGGER = QSystemTrayIcon.Trigger
    ORIENT_HORIZONTAL = Qt.Horizontal
    ALIGN_CENTER = Qt.AlignCenter
    SMOOTH_TRANSFORM = Qt.SmoothTransformation
    KEEP_ASPECT = Qt.KeepAspectRatio

FONT_STYLE_BASE = 'font-family: "Consolas", "Microsoft YaHei UI", monospace;'
PALETTE_BLACK = "#18181B"
PALETTE_ROSE = "#E11D48"
PALETTE_ROSE_LIGHT = "#FB7185"
PALETTE_ORANGE = "#C2410C"
PALETTE_ORANGE_LIGHT = "#FB923C"
BLOOD_ORANGE = "#FF4500"
BLOOD_ORANGE_HOVER = "#FF6A33"
BLOOD_ORANGE_ACTIVE = "#DC2626"


def make_ui_font(pt_size: float, bold: bool = False) -> QFont:
    f = QFont()
    f.setFamilies(["Consolas", "Microsoft YaHei UI"])
    f.setPointSizeF(pt_size)
    if bold:
        f.setBold(True)
    return f


def clamp_transparency(val: int) -> int:
    try:
        v = int(val)
    except Exception:
        v = DEFAULT_TRANSPARENCY
    return max(0, min(95, v))


def load_saved_transparency() -> int:
    if CONFIG_FILE.exists():
        try:
            data = json.loads(CONFIG_FILE.read_text(encoding="utf-8"))
            if isinstance(data, dict) and "transparency" in data:
                return clamp_transparency(data["transparency"])
        except Exception:
            pass
    return DEFAULT_TRANSPARENCY


def save_transparency_config(transparency: int):
    try:
        data = {}
        if CONFIG_FILE.exists():
            try:
                old = json.loads(CONFIG_FILE.read_text(encoding="utf-8"))
                if isinstance(old, dict):
                    data = old
            except Exception:
                pass
        data["transparency"] = clamp_transparency(transparency)
        CONFIG_FILE.write_text(json.dumps(data, indent=2, ensure_ascii=False), encoding="utf-8")
    except Exception:
        pass


def resolve_tray_icon() -> QIcon:
    candidates = [
        PROJECT_DIR / "Z-Resources" / "photo" / "padlock.png",
        PROJECT_DIR / "photo" / "padlock.png",
        PROJECT_DIR / "Z-Resources" / "photo" / "raymond.png",
    ]
    for p in candidates:
        if p.exists():
            ico = QIcon(str(p))
            if not ico.isNull():
                return ico

    pm = QPixmap(32, 32)
    pm.fill(Qt.GlobalColor.transparent if hasattr(Qt, "GlobalColor") else Qt.transparent)
    painter = QPainter(pm)
    painter.setRenderHint(
        QPainter.RenderHint.Antialiasing if hasattr(QPainter, "RenderHint") else QPainter.Antialiasing
    )
    painter.setBrush(QBrush(QColor(PALETTE_BLACK)))
    painter.setPen(Qt.PenStyle.NoPen if hasattr(Qt, "PenStyle") else Qt.NoPen)
    painter.drawRoundedRect(4, 12, 24, 16, 4, 4)
    painter.setBrush(QBrush(QColor(PALETTE_ROSE)))
    painter.drawRoundedRect(10, 4, 12, 10, 5, 5)
    painter.end()
    return QIcon(pm)


def _resolve_icon_candidate(raw_token: str) -> str:
    """Resolve an AHK icon filename or relative path fragment to an existing image file."""
    cleaned = raw_token.strip().strip('"').strip("'").lstrip("\\/")
    if not cleaned:
        return ""

    # Normalize relative fragments such as "Z-Resources\photo\foo.png" or "photo\foo.png"
    rel_path = Path(cleaned)
    candidates = []
    if rel_path.is_absolute():
        candidates.append(rel_path)
    else:
        candidates.append(PROJECT_DIR / rel_path)
        name_only = rel_path.name
        candidates.extend([
            PROJECT_DIR / "Z-Resources" / "photo" / name_only,
            PROJECT_DIR / "photo" / name_only,
            PROJECT_DIR / name_only,
        ])

    for cand in candidates:
        if cand.is_file():
            return str(cand)
    return ""


def _parse_ahk_icon_map(site_cfg_path: Path) -> dict:
    """Parse ICON_* definitions (both ResolveIconPath(...) and direct paths) from SiteConfigs.ahk."""
    icons_map = {}
    if not site_cfg_path.exists():
        return icons_map

    text = site_cfg_path.read_text(encoding="utf-8", errors="ignore")
    # Strip single-line ';' comments so commented paths don't interfere
    text_no_comments = re.sub(r'(?m)(?:^|\s);[^\r\n]*', '', text)

    # 1. Match single-line or multi-line ResolveIconPath("a.png", ... "b.png")
    resolve_pat = re.compile(
        r'(?:global\s+)?(ICON_[A-Za-z0-9_]+)\s*:=\s*ResolveIconPath\s*\((.*?)\)',
        re.DOTALL,
    )
    for m in resolve_pat.finditer(text_no_comments):
        var_name = m.group(1)
        args_body = m.group(2)
        for qm in re.finditer(r'"([^"\r\n]+)"', args_body):
            resolved = _resolve_icon_candidate(qm.group(1))
            if resolved:
                icons_map[var_name] = resolved
                break

    # 2. Fallback: direct path assignments containing image filenames (e.g. A_ScriptDir "\...\foo.png")
    direct_pat = re.compile(
        r'(?:global\s+)?(ICON_[A-Za-z0-9_]+)\s*:=\s*([^\r\n]+)'
    )
    for m in direct_pat.finditer(text_no_comments):
        var_name = m.group(1)
        if var_name in icons_map:
            continue
        rhs = m.group(2)
        for qm in re.finditer(r'"([^"\r\n]+\.(?:png|ico|jpg|jpeg|bmp|webp))"', rhs, re.IGNORECASE):
            resolved = _resolve_icon_candidate(qm.group(1))
            if resolved:
                icons_map[var_name] = resolved
                break

    return icons_map


# ------------------------------------------------------------------------------
# 3. Fallback AHK Cluster Definition Loader (Syncs with Settings/SiteConfigs/RadialCluster)
# ------------------------------------------------------------------------------
def load_cluster_items_from_ahk() -> list:
    settings_path = PROJECT_DIR / "Z-Config" / "Settings.ahk"
    site_cfg_path = PROJECT_DIR / "Z-Config" / "SiteConfigs.ahk"
    cluster_path = PROJECT_DIR / "Z-Lib" / "RadialCluster.ahk"

    vars_map = {}
    if settings_path.exists():
        text = settings_path.read_text(encoding="utf-8", errors="ignore")
        for m in re.finditer(r'global\s+(CFG_[A-Za-z0-9_]+)\s*:=\s*([^\r\n;]+)', text):
            name = m.group(1)
            raw_val = m.group(2).strip()
            if raw_val.startswith('"') and raw_val.endswith('"'):
                vars_map[name] = raw_val.strip('"')
            else:
                try:
                    vars_map[name] = int(raw_val)
                except ValueError:
                    vars_map[name] = raw_val

    icons_map = _parse_ahk_icon_map(site_cfg_path)

    items = []
    if cluster_path.exists():
        text = cluster_path.read_text(encoding="utf-8", errors="ignore")
        pattern = re.compile(
            r'this\.AddItem\(\s*"([^"]+)"\s*,\s*"([^"]+)"\s*,\s*(ICON_[A-Za-z0-9_]+)\s*,'
            r'\s*(CFG_[A-Za-z0-9_]+)\s*,\s*(CFG_[A-Za-z0-9_]+)\s*,\s*"([^"]*)"\s*,'
            r'\s*"([^"]*)"\s*(?:,\s*"([^"]*)")?\s*(?:,\s*"([^"]*)")?\s*(?:,\s*(true|false))?'
        )
        for m in pattern.finditer(text):
            item_id = m.group(1)
            if item_id == "original":
                continue
            title = m.group(2)
            icon_var = m.group(3)
            off_x = vars_map.get(m.group(4), 0)
            off_y = vars_map.get(m.group(5), 0)
            size_opt = m.group(8) or "h44 w-1"
            fallback = m.group(9) or item_id
            is_special = (m.group(10) == "true")

            if not isinstance(off_x, int) or not isinstance(off_y, int):
                continue
            if off_y >= 230:
                continue

            h_match = re.search(r'h(\d+)', size_opt)
            target_h = int(h_match.group(1)) if h_match else 44
            icon_path = icons_map.get(icon_var, "")

            w, h = target_h, target_h
            if icon_path and os.path.exists(icon_path):
                pm = QPixmap(icon_path)
                if not pm.isNull() and pm.height() > 0:
                    w = max(16, int(round(pm.width() * (target_h / pm.height()))))
                    h = target_h

            rel_x = off_x - w if is_special else off_x
            rel_y = off_y - (h // 2) if is_special else off_y

            items.append({
                "id": item_id,
                "title": title,
                "icon_path": icon_path,
                "x": rel_x,
                "y": rel_y,
                "w": w,
                "h": h,
                "fallback": fallback,
            })

    if not any(it["id"] == "padlock" for it in items):
        pad_path = ""
        for base in (PROJECT_DIR / "Z-Resources" / "photo", PROJECT_DIR / "photo"):
            cand = base / "padlock.png"
            if cand.exists():
                pad_path = str(cand)
                break
        items.append({
            "id": "padlock",
            "title": "Unpin Cluster",
            "icon_path": pad_path,
            "x": 182,
            "y": -162,
            "w": 42,
            "h": 42,
            "fallback": "Lock",
        })

    return items


# ------------------------------------------------------------------------------
# 4. Interactive Cluster Icon Widget
# ------------------------------------------------------------------------------
class ClusterIconButton(QLabel):
    clicked = Signal(str, str)  # (item_id, "left" | "right")

    def __init__(self, item: dict, is_dark: bool = True, parent=None):
        super().__init__(parent)
        self.item_id = item["id"]
        self.item_title = item.get("title", self.item_id)
        self.icon_path = item.get("icon_path", "")
        self.fallback = item.get("fallback", self.item_id)
        self.target_w = max(16, int(item.get("w", 44)))
        self.target_h = max(16, int(item.get("h", 44)))
        self.is_dark = is_dark

        self.setFixedSize(self.target_w, self.target_h)
        self.setAlignment(ALIGN_CENTER)
        self.setCursor(CURSOR_POINTER)
        self.setToolTip(
            "取消固定并关闭窗口" if self.item_id == "padlock" else self.item_title
        )

        self._load_visual()
        self.update_theme(is_dark)

    def _load_visual(self):
        resolved_path = self.icon_path
        if not (resolved_path and os.path.exists(resolved_path)) and resolved_path:
            resolved_path = _resolve_icon_candidate(os.path.basename(resolved_path))

        if resolved_path and os.path.exists(resolved_path):
            pm = QPixmap(resolved_path)
            if not pm.isNull():
                scaled = pm.scaled(
                    self.target_w,
                    self.target_h,
                    KEEP_ASPECT,
                    SMOOTH_TRANSFORM,
                )
                self.setPixmap(scaled)
                return
        self.setText(self.fallback)
        self.setFont(make_ui_font(8.0, bold=True))
        self.setMaximumWidth(16777215)
        self.adjustSize()
        self.setFixedSize(max(self.target_w, self.width() + 6), self.target_h)

    def update_theme(self, is_dark: bool):
        self.is_dark = is_dark
        fg = "#F4F4F5" if is_dark else PALETTE_BLACK
        hover_bg = (
            "rgba(244, 63, 94, 48)"
            if self.item_id == "padlock"
            else ("rgba(255, 255, 255, 32)" if is_dark else "rgba(24, 24, 27, 20)")
        )
        self.setStyleSheet(f"""
            QLabel {{
                {FONT_STYLE_BASE}
                color: {fg};
                background-color: transparent;
                border-radius: 7px;
            }}
            QLabel:hover {{
                background-color: {hover_bg};
            }}
        """)

    def mousePressEvent(self, event):
        btn = event.button()
        if btn in (MOUSE_LEFT, MOUSE_RIGHT):
            event.accept()
            return
        super().mousePressEvent(event)

    def mouseReleaseEvent(self, event):
        btn = event.button()
        if btn == MOUSE_LEFT:
            event.accept()
            if self.rect().contains(event.pos()):
                self.clicked.emit(self.item_id, "left")
            return
        if btn == MOUSE_RIGHT:
            event.accept()
            if self.rect().contains(event.pos()):
                self.clicked.emit(self.item_id, "right")
            return
        super().mouseReleaseEvent(event)


# ------------------------------------------------------------------------------
# 5. Thread-Safe HTTP Bridge & Pinned Cluster Window
# ------------------------------------------------------------------------------
class PinnedBridge(QtCore.QObject):
    show_signal = Signal(dict)
    move_signal = Signal(dict)
    hide_signal = Signal()
    toggle_setting_signal = Signal()


g_bridge = PinnedBridge()


class PinnedClusterWindow(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle(WINDOW_TITLE)
        self.setWindowFlags(FLAG_POPUP)
        self.setAttribute(WA_TRANSLUCENT)
        self.setMouseTracking(True)

        self.transparency = load_saved_transparency()
        self.is_setting_open = False
        self.ahk_hwnd = 0
        self.icon_widgets = []

        self._is_dragging = False
        self._drag_offset = None

        self.save_config_timer = QTimer(self)
        self.save_config_timer.setSingleShot(True)
        self.save_config_timer.timeout.connect(
            lambda: save_transparency_config(self.transparency)
        )

        self.init_ui()
        self.apply_transparency_theme(self.transparency, save=False)

    def init_ui(self):
        outer = QVBoxLayout(self)
        outer.setContentsMargins(0, 0, 0, 0)
        outer.setSpacing(0)

        self.card = QWidget(self)
        self.card.setObjectName("mainCard")
        self.card.setMouseTracking(True)
        outer.addWidget(self.card)

        # Top-right borderless "setting" text button in blood-orange color
        self.setting_btn = QPushButton("setting", self.card)
        self.setting_btn.setFlat(True)
        self.setting_btn.setCursor(CURSOR_POINTER)
        self.setting_btn.setToolTip("Setting (\u900f\u660e\u5ea6\u8c03\u8282)")
        self.setting_btn.setFont(make_ui_font(8.5, bold=True))
        self.setting_btn.adjustSize()
        self.setting_btn.setFixedSize(max(48, self.setting_btn.width() + 2), 20)
        self.setting_btn.clicked.connect(self.toggle_setting_panel)

        # Collapsible Setting Panel (opens right below the top-right "setting" text)
        self.setting_panel = QFrame(self.card)
        self.setting_panel.setObjectName("settingPanel")
        self.setting_panel.setVisible(False)
        self.setting_panel.setFixedSize(256, 92)

        cp_layout = QVBoxLayout(self.setting_panel)
        cp_layout.setContentsMargins(10, 8, 10, 8)
        cp_layout.setSpacing(6)

        cp_top = QHBoxLayout()
        cp_top.setContentsMargins(0, 0, 0, 0)
        cp_top.setSpacing(6)

        self.cp_title_lbl = QLabel("Setting \u00b7 \u900f\u660e\u5ea6", self.setting_panel)
        self.cp_title_lbl.setFont(make_ui_font(8.5, bold=True))

        self.opacity_val_lbl = QLabel("", self.setting_panel)
        self.opacity_val_lbl.setFont(make_ui_font(8.0, bold=True))

        cp_top.addWidget(self.cp_title_lbl)
        cp_top.addStretch(1)
        cp_top.addWidget(self.opacity_val_lbl)
        cp_layout.addLayout(cp_top)

        self.opacity_slider = QSlider(ORIENT_HORIZONTAL, self.setting_panel)
        self.opacity_slider.setRange(0, 95)
        self.opacity_slider.setSingleStep(1)
        self.opacity_slider.setPageStep(5)
        self.opacity_slider.setValue(self.transparency)
        self.opacity_slider.setCursor(CURSOR_POINTER)
        self.opacity_slider.valueChanged.connect(self.on_opacity_slider_changed)
        cp_layout.addWidget(self.opacity_slider)

        preset_row = QHBoxLayout()
        preset_row.setContentsMargins(0, 0, 0, 0)
        preset_row.setSpacing(4)

        presets = [
            ("0%\u767d", 0),
            ("20%", 20),
            ("30%", 30),
            ("50%", 50),
            ("80%", 80),
        ]
        self.preset_buttons = []
        for label_txt, preset_val in presets:
            btn = QPushButton(label_txt, self.setting_panel)
            btn.setCursor(CURSOR_POINTER)
            btn.setFont(make_ui_font(7.5, bold=True))
            btn.clicked.connect(
                lambda checked=False, v=preset_val: self.set_transparency_from_preset(v)
            )
            preset_row.addWidget(btn)
            self.preset_buttons.append((btn, preset_val))

        cp_layout.addLayout(preset_row)

    def _apply_noactivate_topmost(self):
        hwnd = int(self.winId()) if self.winId() else 0
        if not hwnd:
            return
        GWL_EXSTYLE = -20
        WS_EX_TOPMOST = 0x00000008
        WS_EX_TOOLWINDOW = 0x00000080
        WS_EX_NOACTIVATE = 0x08000000
        ex_style = user32.GetWindowLongPtrW(hwnd, GWL_EXSTYLE)
        new_style = ex_style | WS_EX_TOPMOST | WS_EX_TOOLWINDOW | WS_EX_NOACTIVATE
        if new_style != ex_style:
            user32.SetWindowLongPtrW(hwnd, GWL_EXSTYLE, new_style)
        # HWND_TOPMOST (-1), SWP_NOSIZE(0x01) | SWP_NOMOVE(0x02) | SWP_NOACTIVATE(0x10) | SWP_SHOWWINDOW(0x40) = 0x0053
        user32.SetWindowPos(hwnd, -1, 0, 0, 0, 0, 0x0053)

    def _clamp_to_cursor_screen(self, desired_x: int, desired_y: int, card_w: int, card_h: int):
        """
        Strictly clamp the window rect within the available work area of the monitor
        where the mouse cursor is currently located, preventing any edge overflow.
        """
        q_pos = QCursor.pos()
        screen = QApplication.screenAt(q_pos) or QApplication.primaryScreen()
        if screen is not None:
            avail = screen.availableGeometry()
            wL = avail.left()
            wT = avail.top()
            wR = avail.left() + avail.width()
            wB = avail.top() + avail.height()
        else:
            pt = wintypes.POINT()
            user32.GetCursorPos(ctypes.byref(pt))
            hmon = user32.MonitorFromPoint(pt, 2)
            mi = MONITORINFOEXW()
            mi.cbSize = ctypes.sizeof(MONITORINFOEXW)
            if user32.GetMonitorInfoW(hmon, ctypes.byref(mi)):
                wL, wT, wR, wB = mi.rcWork.left, mi.rcWork.top, mi.rcWork.right, mi.rcWork.bottom
            else:
                wL, wT, wR, wB = 0, 0, 1920, 1080

        margin = 6
        max_x = max(wL + margin, wR - card_w - margin)
        max_y = max(wT + margin, wB - card_h - margin)
        clamped_x = max(wL + margin, min(desired_x, max_x))
        clamped_y = max(wT + margin, min(desired_y, max_y))
        return clamped_x, clamped_y

    def rebuild_icons(self, items: list):
        for w in self.icon_widgets:
            w.hide()
            w.deleteLater()
        self.icon_widgets.clear()

        if not items:
            items = load_cluster_items_from_ahk()

        valid_items = [
            it for it in items
            if int(it.get("w", 0)) > 0 and int(it.get("h", 0)) > 0
        ]
        if not valid_items:
            return None

        min_x = min(int(it["x"]) for it in valid_items)
        min_y = min(int(it["y"]) for it in valid_items)
        max_x = max(int(it["x"]) + int(it["w"]) for it in valid_items)
        max_y = max(int(it["y"]) + int(it["h"]) for it in valid_items)

        content_w = max_x - min_x
        content_h = max_y - min_y

        card_w = content_w + EDGE_PADDING * 2
        card_h = content_h + EDGE_PADDING * 2

        is_dark = (self.transparency > 0)
        placed_rects = []

        for it in valid_items:
            lx = EDGE_PADDING + (int(it["x"]) - min_x)
            ly = EDGE_PADDING + (int(it["y"]) - min_y)
            btn = ClusterIconButton(it, is_dark=is_dark, parent=self.card)
            btn.move(lx, ly)
            btn.clicked.connect(self.on_icon_clicked)
            btn.show()
            self.icon_widgets.append(btn)
            placed_rects.append(QRect(lx, ly, btn.width(), btn.height()))

        # Place borderless blood-orange "setting" text in top-right corner (10px from top & right edges)
        sb_w = self.setting_btn.width()
        sb_h = self.setting_btn.height()
        sb_x = card_w - EDGE_PADDING - sb_w
        sb_y = EDGE_PADDING
        sb_rect = QRect(sb_x - 3, sb_y - 3, sb_w + 6, sb_h + 6)

        # If top-right corner ever collides with an icon, shift left to nearest free slot
        if any(sb_rect.intersects(r) for r in placed_rects):
            for step_x in range(sb_x - 8, EDGE_PADDING, -8):
                cand_rect = QRect(step_x - 3, sb_y - 3, sb_w + 6, sb_h + 6)
                if not any(cand_rect.intersects(r) for r in placed_rects):
                    sb_x = step_x
                    break

        self.setting_btn.move(sb_x, sb_y)
        self.setting_btn.raise_()

        # Position collapsible setting panel directly below the top-right "setting" button
        sp_w = self.setting_panel.width()
        sp_x = max(EDGE_PADDING, min(card_w - EDGE_PADDING - sp_w, sb_x + sb_w - sp_w))
        sp_y = sb_y + sb_h + 6
        self.setting_panel.move(sp_x, sp_y)
        self.setting_panel.raise_()

        self.card.setFixedSize(card_w, card_h)
        self.setFixedSize(card_w, card_h)

        return min_x, min_y, card_w, card_h

    def show_cluster(self, payload: dict):
        if "ahk_hwnd" in payload:
            try:
                self.ahk_hwnd = int(payload["ahk_hwnd"])
            except Exception:
                pass

        items = payload.get("items") or []
        anchor_x = int(payload.get("anchor_x", 0))
        anchor_y = int(payload.get("anchor_y", 0))

        # Toggle off if already visible and user clicks padlock again
        if payload.get("toggle", False) and self.isVisible():
            self.hide_cluster()
            return

        bounds = self.rebuild_icons(items)
        if not bounds:
            return
        min_x, min_y, card_w, card_h = bounds

        if anchor_x == 0 and anchor_y == 0:
            q_pos = QCursor.pos()
            desired_x = q_pos.x() - (card_w // 2)
            desired_y = q_pos.y() - (card_h // 2)
        else:
            desired_x = anchor_x + min_x - EDGE_PADDING
            desired_y = anchor_y + min_y - EDGE_PADDING

        target_x, target_y = self._clamp_to_cursor_screen(desired_x, desired_y, card_w, card_h)
        self.move(target_x, target_y)
        self.show()
        self._apply_noactivate_topmost()

    def move_near_mouse(self, payload: dict):
        """
        When already pinned, move the pinned window near the current mouse position
        and clamp strictly within the mouse's current monitor work area.
        """
        if "ahk_hwnd" in payload:
            try:
                self.ahk_hwnd = int(payload["ahk_hwnd"])
            except Exception:
                pass

        items = payload.get("items") or []
        if items:
            bounds = self.rebuild_icons(items)
            if not bounds:
                return
            _, _, card_w, card_h = bounds
        else:
            if not self.icon_widgets:
                bounds = self.rebuild_icons([])
                if not bounds:
                    return
            card_w = self.width()
            card_h = self.height()

        q_pos = QCursor.pos()
        desired_x = q_pos.x() - (card_w // 2)
        desired_y = q_pos.y() - (card_h // 2)

        target_x, target_y = self._clamp_to_cursor_screen(desired_x, desired_y, card_w, card_h)
        self.move(target_x, target_y)
        if not self.isVisible():
            self.show()
        self._apply_noactivate_topmost()

    def hide_cluster(self):
        self.is_setting_open = False
        self.setting_panel.setVisible(False)
        self._update_setting_btn_style()
        self.hide()

    def on_icon_clicked(self, item_id: str, button: str):
        if item_id == "padlock":
            self.hide_cluster()
            self._dispatch_to_ahk("padlock", "unpin")
            return

        # Keep pinned window visible & topmost, execute AHK action in background
        self._dispatch_to_ahk(item_id, button)
        QTimer.singleShot(40, self._apply_noactivate_topmost)

    def _dispatch_to_ahk(self, item_id: str, button: str):
        try:
            tmp_file = ACTION_FILE.with_suffix(".tmp")
            data = json.dumps(
                {"id": item_id, "button": button, "ts": time.time()},
                ensure_ascii=False,
            )
            tmp_file.write_text(data, encoding="utf-8")
            os.replace(str(tmp_file), str(ACTION_FILE))
        except Exception:
            pass

        if WM_PINNED_ACTION:
            target_hwnd = self.ahk_hwnd if (self.ahk_hwnd and user32.IsWindow(self.ahk_hwnd)) else 0xFFFF
            user32.PostMessageW(target_hwnd, WM_PINNED_ACTION, 0, 0)

    # --- Setting Panel & Borderless Blood-Orange "setting" Text ---
    def toggle_setting_panel(self):
        self.is_setting_open = not self.is_setting_open
        self.setting_panel.setVisible(self.is_setting_open)
        if self.is_setting_open:
            self.setting_panel.raise_()
        self._update_setting_btn_style()

    def _update_setting_btn_style(self):
        text_col = BLOOD_ORANGE_ACTIVE if self.is_setting_open else BLOOD_ORANGE
        self.setting_btn.setStyleSheet(f"""
            QPushButton {{
                {FONT_STYLE_BASE}
                background-color: transparent;
                color: {text_col};
                border: none;
                outline: none;
                padding: 0px 2px;
            }}
            QPushButton:hover {{
                background-color: transparent;
                color: {BLOOD_ORANGE_HOVER};
                border: none;
            }}
            QPushButton:pressed {{
                background-color: transparent;
                color: {BLOOD_ORANGE_ACTIVE};
                border: none;
            }}
        """)

    def on_opacity_slider_changed(self, value: int):
        self.apply_transparency_theme(value, save=True)

    def set_transparency_from_preset(self, value: int):
        clamped = clamp_transparency(value)
        if self.opacity_slider.value() != clamped:
            self.opacity_slider.setValue(clamped)
        else:
            self.apply_transparency_theme(clamped, save=True)

    def apply_transparency_theme(self, transparency: int, save: bool = True):
        t = clamp_transparency(transparency)
        self.transparency = t
        opacity_pct = 100 - t
        is_dark = (t > 0)

        if t == 0:
            self.opacity_val_lbl.setText("0% (\u767d\u5e95)")
        elif t == 95:
            self.opacity_val_lbl.setText("95% (\u6700\u4f4e5%)")
        else:
            self.opacity_val_lbl.setText(f"{t}% (\u53ef\u89c1{opacity_pct}%)")

        rose_pill_bg = "rgba(255, 69, 0, 34)" if is_dark else "rgba(255, 69, 0, 22)"
        self.cp_title_lbl.setStyleSheet(
            f"{FONT_STYLE_BASE} color: {BLOOD_ORANGE}; background: transparent; border: none;"
        )
        self.opacity_val_lbl.setStyleSheet(
            f"{FONT_STYLE_BASE} color: {BLOOD_ORANGE}; background: {rose_pill_bg}; "
            f"border-radius: 5px; padding: 2px 6px;"
        )

        groove_bg = "rgba(255, 255, 255, 34)" if is_dark else "rgba(24, 24, 27, 38)"
        handle_bg = "#18181B" if is_dark else "#FFFFFF"
        self.opacity_slider.setStyleSheet(f"""
            QSlider::groove:horizontal {{
                height: 5px;
                background: {groove_bg};
                border-radius: 2px;
            }}
            QSlider::sub-page:horizontal {{
                background: {BLOOD_ORANGE};
                border-radius: 2px;
            }}
            QSlider::handle:horizontal {{
                background: {handle_bg};
                border: 2px solid {BLOOD_ORANGE};
                width: 13px;
                height: 13px;
                margin: -4px 0;
                border-radius: 7px;
            }}
            QSlider::handle:horizontal:hover {{
                border: 2px solid {BLOOD_ORANGE_HOVER};
            }}
        """)

        for btn, p_val in self.preset_buttons:
            is_cur = (p_val == t)
            if is_cur:
                btn.setStyleSheet(f"""
                    QPushButton {{
                        {FONT_STYLE_BASE}
                        background-color: {BLOOD_ORANGE};
                        color: #FFFFFF;
                        border: none;
                        border-radius: 5px;
                        padding: 3px 5px;
                    }}
                """)
            else:
                p_bg = "rgba(255, 255, 255, 18)" if is_dark else "rgba(24, 24, 27, 14)"
                p_fg = "#E4E4E7" if is_dark else PALETTE_BLACK
                p_hv = "rgba(255, 69, 0, 34)" if is_dark else "rgba(255, 69, 0, 22)"
                btn.setStyleSheet(f"""
                    QPushButton {{
                        {FONT_STYLE_BASE}
                        background-color: {p_bg};
                        color: {p_fg};
                        border: none;
                        border-radius: 5px;
                        padding: 3px 5px;
                    }}
                    QPushButton:hover {{
                        background-color: {p_hv};
                        color: {BLOOD_ORANGE};
                    }}
                """)

        if not is_dark:
            # 0% Transparency -> Pure White Solid Background (#FFFFFF)
            self.card.setStyleSheet(f"""
                QWidget#mainCard {{
                    {FONT_STYLE_BASE}
                    background-color: #FFFFFF;
                    border: 1px solid #E4E4E7;
                    border-radius: 12px;
                }}
            """)
            cp_bg = "#FAFAFA"
            cp_border = "1px solid #E4E4E7"
        else:
            # >0% Transparency -> Crystal-Clear Dark Black-Gray Glass (Default 30% -> alpha 179)
            card_alpha = max(13, int(round(255 * opacity_pct / 100.0)))
            edge_alpha = max(16, min(52, int(card_alpha * 0.22)))
            self.card.setStyleSheet(f"""
                QWidget#mainCard {{
                    {FONT_STYLE_BASE}
                    background-color: rgba(18, 20, 24, {card_alpha});
                    border: 1px solid rgba(255, 255, 255, {edge_alpha});
                    border-radius: 12px;
                }}
            """)
            cp_bg = "rgba(24, 26, 32, 236)"
            cp_border = "1px solid rgba(255, 255, 255, 42)"

        self.setting_panel.setStyleSheet(f"""
            QFrame#settingPanel {{
                background-color: {cp_bg};
                border: {cp_border};
                border-radius: 8px;
            }}
        """)

        self._update_setting_btn_style()
        for w in self.icon_widgets:
            w.update_theme(is_dark)

        if save:
            self.save_config_timer.start(220)

    # --- Drag-to-Move & Double-Click Empty Area to Close ---
    def _is_empty_area_at(self, local_pos) -> bool:
        child = self.childAt(local_pos)
        if isinstance(child, (ClusterIconButton, QPushButton, QSlider)):
            return False
        if child is not None and (child is self.setting_panel or self.setting_panel.isAncestorOf(child)):
            return False
        return True

    def mousePressEvent(self, event):
        if event.button() == MOUSE_LEFT:
            gpos = event.globalPosition().toPoint() if hasattr(event, "globalPosition") else event.globalPos()
            lpos = self.mapFromGlobal(gpos)
            if self._is_empty_area_at(lpos):
                self._is_dragging = True
                self._drag_offset = gpos - self.frameGeometry().topLeft()
                self.setCursor(CURSOR_SIZEALL)
                event.accept()
                return
        super().mousePressEvent(event)

    def mouseDoubleClickEvent(self, event):
        if event.button() == MOUSE_LEFT:
            gpos = event.globalPosition().toPoint() if hasattr(event, "globalPosition") else event.globalPos()
            lpos = self.mapFromGlobal(gpos)
            if self._is_empty_area_at(lpos):
                self._is_dragging = False
                self._drag_offset = None
                self.unsetCursor()
                self.hide_cluster()
                self._dispatch_to_ahk("padlock", "unpin")
                event.accept()
                return
        super().mouseDoubleClickEvent(event)

    def mouseMoveEvent(self, event):
        if self._is_dragging and self._drag_offset is not None:
            gpos = event.globalPosition().toPoint() if hasattr(event, "globalPosition") else event.globalPos()
            self.move(gpos - self._drag_offset)
            event.accept()
            return
        super().mouseMoveEvent(event)

    def mouseReleaseEvent(self, event):
        if event.button() == MOUSE_LEFT and self._is_dragging:
            self._is_dragging = False
            self._drag_offset = None
            self.unsetCursor()
            event.accept()
            return
        super().mouseReleaseEvent(event)

    def closeEvent(self, event):
        event.ignore()
        self.hide_cluster()


# ------------------------------------------------------------------------------
# 6. System Tray Controller
# ------------------------------------------------------------------------------
class PinnedClusterTrayController:
    def __init__(self, app: QApplication, window: PinnedClusterWindow):
        self.app = app
        self.window = window
        self.tray = QSystemTrayIcon(resolve_tray_icon(), self.app)
        self.tray.setToolTip("Raymond Pinned Cluster Service (Port 15060)")

        self.menu = QMenu()
        self.menu.setFont(make_ui_font(9, bold=False))
        self.menu.setStyleSheet(f"""
            QMenu {{
                {FONT_STYLE_BASE}
                background-color: #181A1F;
                border: 1px solid rgba(255, 255, 255, 36);
                border-radius: 8px;
                padding: 4px;
            }}
            QMenu::item {{
                padding: 6px 18px;
                border-radius: 5px;
                color: #F4F4F5;
            }}
            QMenu::item:selected {{
                background-color: rgba(255, 69, 0, 42);
                color: {BLOOD_ORANGE};
            }}
        """)

        act_show = self.menu.addAction("Show Pinned Cluster")
        act_hide = self.menu.addAction("Hide Pinned Cluster")
        self.menu.addSeparator()
        act_reload = self.menu.addAction("Reload Service")
        act_exit = self.menu.addAction("Exit Service")

        act_show.triggered.connect(lambda: self.window.show_cluster({}))
        act_hide.triggered.connect(self.window.hide_cluster)
        act_reload.triggered.connect(self.reload_service)
        act_exit.triggered.connect(self.exit_service)

        self.tray.setContextMenu(self.menu)
        self.tray.activated.connect(self.on_tray_activated)
        self.tray.show()

    def on_tray_activated(self, reason):
        if reason == TRAY_TRIGGER:
            if self.window.isVisible():
                self.window.hide_cluster()
            else:
                self.window.show_cluster({})

    def reload_service(self):
        cleanup_mutex()
        pyw = sys.executable
        if pyw.lower().endswith("python.exe"):
            cand = Path(pyw).with_name("pythonw.exe")
            if cand.exists():
                pyw = str(cand)
        creation_flags = getattr(subprocess, "CREATE_NO_WINDOW", 0x08000000)
        subprocess.Popen([pyw, str(Path(__file__).resolve())], cwd=str(SCRIPT_DIR), creationflags=creation_flags)
        self.tray.hide()
        self.app.quit()

    def exit_service(self):
        self.tray.hide()
        cleanup_mutex()
        self.app.quit()


# ------------------------------------------------------------------------------
# 7. Local HTTP Control Server (127.0.0.1:15060)
# ------------------------------------------------------------------------------
class RequestHandler(BaseHTTPRequestHandler):
    def log_message(self, format, *args):
        pass

    def _send_ok(self, body: str = "OK"):
        data = body.encode("utf-8")
        self.send_response(200)
        self.send_header("Content-Type", "text/plain; charset=utf-8")
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)

    def do_GET(self):
        if self.path == "/ping":
            self._send_ok("OK")
        elif self.path == "/show":
            g_bridge.show_signal.emit({})
            self._send_ok("OK")
        elif self.path == "/move":
            g_bridge.move_signal.emit({})
            self._send_ok("OK")
        elif self.path == "/hide":
            g_bridge.hide_signal.emit()
            self._send_ok("OK")
        elif self.path == "/setting":
            g_bridge.toggle_setting_signal.emit()
            self._send_ok("OK")
        else:
            self._send_ok("READY")

    def do_POST(self):
        content_len = int(self.headers.get("Content-Length", 0))
        raw = self.rfile.read(content_len).decode("utf-8", errors="ignore") if content_len > 0 else "{}"
        try:
            payload = json.loads(raw)
            if not isinstance(payload, dict):
                payload = {}
        except Exception:
            payload = {}

        if self.path == "/show":
            g_bridge.show_signal.emit(payload)
            self._send_ok("OK")
        elif self.path == "/move":
            g_bridge.move_signal.emit(payload)
            self._send_ok("OK")
        elif self.path == "/hide":
            g_bridge.hide_signal.emit()
            self._send_ok("OK")
        elif self.path == "/setting":
            g_bridge.toggle_setting_signal.emit()
            self._send_ok("OK")
        else:
            self._send_ok("OK")


def run_http_server():
    server = HTTPServer(("127.0.0.1", PORT), RequestHandler)
    server.serve_forever()


def main():
    app = QApplication(sys.argv)
    app.setQuitOnLastWindowClosed(False)
    app.setWindowIcon(resolve_tray_icon())

    win = PinnedClusterWindow()
    g_bridge.show_signal.connect(win.show_cluster)
    g_bridge.move_signal.connect(win.move_near_mouse)
    g_bridge.hide_signal.connect(win.hide_cluster)
    g_bridge.toggle_setting_signal.connect(win.toggle_setting_panel)

    tray_ctrl = PinnedClusterTrayController(app, win)

    t = threading.Thread(target=run_http_server, daemon=True)
    t.start()

    sys.exit(app.exec())


if __name__ == "__main__":
    main()
````

---

### 30. `Z-Modules\window_list_config.json`

* **文件名**：`window_list_config.json`
* **相对路径**：`Z-Modules\window_list_config.json`
* **绝对路径**：`C:\Users\raymond\Desktop\Hotkey-R\Z-Modules\window_list_config.json`
* **文件类型**：JSON 配置文件 (`.json`)
* **代码行数**：4 行

````json
{
  "transparency": 15,
  "sort_mode": "app_group"
}
````

---

### 31. `Z-Modules\window_list_server.py`

* **文件名**：`window_list_server.py`
* **相对路径**：`Z-Modules\window_list_server.py`
* **绝对路径**：`C:\Users\raymond\Desktop\Hotkey-R\Z-Modules\window_list_server.py`
* **文件类型**：Python 脚本 (`.py`)
* **代码行数**：2398 行

````python
# -*- coding: utf-8 -*-
"""
Independent Monitor Window List Manager for Hotkey-R Project
Path: Z-Modules/window_list_server.py
Port: 127.0.0.1:15058
Architecture: 100% Pure ASCII source code (immune to GBK/ANSI/UTF-8 encoding mismatches).
"""

import os
import sys
import json
import time
import socket
import atexit
import subprocess
import threading
import urllib.request
from pathlib import Path
from http.server import HTTPServer, BaseHTTPRequestHandler

import ctypes
from ctypes import wintypes

PORT = 15058
NOTIFICATION_PORT = 15057
DEFAULT_PANEL_WIDTH = 500
DEFAULT_PANEL_HEIGHT = 809
DEFAULT_TRANSPARENCY = 50      # 0% = pure white opaque, 1%~95% = dark black-gray translucent (5% min opacity)
DEFAULT_SORT_MODE = "recent"   # Default sort: most recently used window order
VALID_SORT_MODES = {"recent", "left_to_right", "app_group"}
INACTIVITY_TIMEOUT_MS = 8000   # Auto-hide after 8 seconds of inactivity

SCRIPT_DIR = Path(__file__).resolve().parent
PROJECT_DIR = SCRIPT_DIR.parent
LOG_FILE = SCRIPT_DIR / "window_list_server.log"
CONFIG_FILE = SCRIPT_DIR / "window_list_config.json"
MUTEX_NAME = "Local\\Raymond_WindowListService_Mutex_15058"

# ------------------------------------------------------------------------------
# 1. Win32 API & Single Instance Guard
# ------------------------------------------------------------------------------
kernel32 = ctypes.WinDLL("kernel32", use_last_error=True)
user32 = ctypes.WinDLL("user32", use_last_error=True)
dwmapi = ctypes.WinDLL("dwmapi", use_last_error=True)
gdi32 = ctypes.WinDLL("gdi32", use_last_error=True)
shell32 = ctypes.WinDLL("shell32", use_last_error=True)

class MONITORINFOEXW(ctypes.Structure):
    _fields_ = [
        ("cbSize", wintypes.DWORD),
        ("rcMonitor", wintypes.RECT),
        ("rcWork", wintypes.RECT),
        ("dwFlags", wintypes.DWORD),
        ("szDevice", wintypes.WCHAR * 32),
    ]

class WINDOWPLACEMENT(ctypes.Structure):
    _fields_ = [
        ("length", wintypes.UINT),
        ("flags", wintypes.UINT),
        ("showCmd", wintypes.UINT),
        ("ptMinPosition", wintypes.POINT),
        ("ptMaxPosition", wintypes.POINT),
        ("rcNormalPosition", wintypes.RECT),
    ]

class ICONINFO(ctypes.Structure):
    _fields_ = [
        ("fIcon", wintypes.BOOL),
        ("xHotspot", wintypes.DWORD),
        ("yHotspot", wintypes.DWORD),
        ("hbmMask", wintypes.HBITMAP),
        ("hbmColor", wintypes.HBITMAP),
    ]

class BITMAP(ctypes.Structure):
    _fields_ = [
        ("bmType", wintypes.LONG),
        ("bmWidth", wintypes.LONG),
        ("bmHeight", wintypes.LONG),
        ("bmWidthBytes", wintypes.LONG),
        ("bmPlanes", wintypes.WORD),
        ("bmBitsPixel", wintypes.WORD),
        ("bmBits", wintypes.LPVOID),
    ]

class BITMAPINFOHEADER(ctypes.Structure):
    _fields_ = [
        ("biSize", wintypes.DWORD),
        ("biWidth", wintypes.LONG),
        ("biHeight", wintypes.LONG),
        ("biPlanes", wintypes.WORD),
        ("biBitCount", wintypes.WORD),
        ("biCompression", wintypes.DWORD),
        ("biSizeImage", wintypes.DWORD),
        ("biXPelsPerMeter", wintypes.LONG),
        ("biYPelsPerMeter", wintypes.LONG),
        ("biClrUsed", wintypes.DWORD),
        ("biClrImportant", wintypes.DWORD),
    ]

WNDENUMPROC = ctypes.WINFUNCTYPE(wintypes.BOOL, wintypes.HWND, wintypes.LPARAM)

kernel32.CreateMutexW.argtypes = [wintypes.LPVOID, wintypes.BOOL, wintypes.LPCWSTR]
kernel32.CreateMutexW.restype = wintypes.HANDLE
kernel32.CloseHandle.argtypes = [wintypes.HANDLE]
kernel32.CloseHandle.restype = wintypes.BOOL
kernel32.OpenProcess.argtypes = [wintypes.DWORD, wintypes.BOOL, wintypes.DWORD]
kernel32.OpenProcess.restype = wintypes.HANDLE
kernel32.QueryFullProcessImageNameW.argtypes = [wintypes.HANDLE, wintypes.DWORD, wintypes.LPWSTR, ctypes.POINTER(wintypes.DWORD)]
kernel32.QueryFullProcessImageNameW.restype = wintypes.BOOL
kernel32.GetCurrentThreadId.argtypes = []
kernel32.GetCurrentThreadId.restype = wintypes.DWORD

user32.MonitorFromPoint.argtypes = [wintypes.POINT, wintypes.DWORD]
user32.MonitorFromPoint.restype = wintypes.HMONITOR
user32.MonitorFromWindow.argtypes = [wintypes.HWND, wintypes.DWORD]
user32.MonitorFromWindow.restype = wintypes.HMONITOR
user32.MonitorFromRect.argtypes = [ctypes.POINTER(wintypes.RECT), wintypes.DWORD]
user32.MonitorFromRect.restype = wintypes.HMONITOR
user32.GetMonitorInfoW.argtypes = [wintypes.HMONITOR, ctypes.POINTER(MONITORINFOEXW)]
user32.GetMonitorInfoW.restype = wintypes.BOOL
user32.EnumWindows.argtypes = [WNDENUMPROC, wintypes.LPARAM]
user32.EnumWindows.restype = wintypes.BOOL
user32.IsWindow.argtypes = [wintypes.HWND]
user32.IsWindow.restype = wintypes.BOOL
user32.IsWindowVisible.argtypes = [wintypes.HWND]
user32.IsWindowVisible.restype = wintypes.BOOL
user32.IsIconic.argtypes = [wintypes.HWND]
user32.IsIconic.restype = wintypes.BOOL
user32.IsZoomed.argtypes = [wintypes.HWND]
user32.IsZoomed.restype = wintypes.BOOL
user32.GetWindowTextLengthW.argtypes = [wintypes.HWND]
user32.GetWindowTextLengthW.restype = ctypes.c_int
user32.GetWindowTextW.argtypes = [wintypes.HWND, wintypes.LPWSTR, ctypes.c_int]
user32.GetWindowTextW.restype = ctypes.c_int
user32.GetClassNameW.argtypes = [wintypes.HWND, wintypes.LPWSTR, ctypes.c_int]
user32.GetClassNameW.restype = ctypes.c_int
user32.GetWindowLongPtrW.argtypes = [wintypes.HWND, ctypes.c_int]
user32.GetWindowLongPtrW.restype = ctypes.c_ssize_t
user32.GetWindow.argtypes = [wintypes.HWND, wintypes.UINT]
user32.GetWindow.restype = wintypes.HWND
user32.GetWindowRect.argtypes = [wintypes.HWND, ctypes.POINTER(wintypes.RECT)]
user32.GetWindowRect.restype = wintypes.BOOL
user32.GetWindowPlacement.argtypes = [wintypes.HWND, ctypes.POINTER(WINDOWPLACEMENT)]
user32.GetWindowPlacement.restype = wintypes.BOOL
user32.GetWindowThreadProcessId.argtypes = [wintypes.HWND, ctypes.POINTER(wintypes.DWORD)]
user32.GetWindowThreadProcessId.restype = wintypes.DWORD
user32.GetForegroundWindow.argtypes = []
user32.GetForegroundWindow.restype = wintypes.HWND
user32.SetForegroundWindow.argtypes = [wintypes.HWND]
user32.SetForegroundWindow.restype = wintypes.BOOL
user32.BringWindowToTop.argtypes = [wintypes.HWND]
user32.BringWindowToTop.restype = wintypes.BOOL
user32.ShowWindow.argtypes = [wintypes.HWND, ctypes.c_int]
user32.ShowWindow.restype = wintypes.BOOL
user32.PostMessageW.argtypes = [wintypes.HWND, wintypes.UINT, wintypes.WPARAM, wintypes.LPARAM]
user32.PostMessageW.restype = wintypes.BOOL
user32.SendMessageTimeoutW.argtypes = [wintypes.HWND, wintypes.UINT, wintypes.WPARAM, wintypes.LPARAM, wintypes.UINT, wintypes.UINT, ctypes.POINTER(ctypes.c_size_t)]
user32.SendMessageTimeoutW.restype = ctypes.c_ssize_t
user32.GetClassLongPtrW.argtypes = [wintypes.HWND, ctypes.c_int]
user32.GetClassLongPtrW.restype = ctypes.c_ssize_t
user32.GetIconInfo.argtypes = [wintypes.HICON, ctypes.POINTER(ICONINFO)]
user32.GetIconInfo.restype = wintypes.BOOL
user32.DestroyIcon.argtypes = [wintypes.HICON]
user32.DestroyIcon.restype = wintypes.BOOL
user32.GetDC.argtypes = [wintypes.HWND]
user32.GetDC.restype = wintypes.HDC
user32.ReleaseDC.argtypes = [wintypes.HWND, wintypes.HDC]
user32.ReleaseDC.restype = ctypes.c_int
user32.AttachThreadInput.argtypes = [wintypes.DWORD, wintypes.DWORD, wintypes.BOOL]
user32.AttachThreadInput.restype = wintypes.BOOL
user32.GetCursorPos.argtypes = [ctypes.POINTER(wintypes.POINT)]
user32.GetCursorPos.restype = wintypes.BOOL
user32.SetWindowPos.argtypes = [wintypes.HWND, wintypes.HWND, ctypes.c_int, ctypes.c_int, ctypes.c_int, ctypes.c_int, wintypes.UINT]
user32.SetWindowPos.restype = wintypes.BOOL
user32.GetAsyncKeyState.argtypes = [ctypes.c_int]
user32.GetAsyncKeyState.restype = ctypes.c_short

dwmapi.DwmGetWindowAttribute.argtypes = [wintypes.HWND, wintypes.DWORD, wintypes.LPVOID, wintypes.DWORD]
dwmapi.DwmGetWindowAttribute.restype = ctypes.HRESULT

gdi32.GetObjectW.argtypes = [wintypes.HGDIOBJ, ctypes.c_int, wintypes.LPVOID]
gdi32.GetObjectW.restype = ctypes.c_int
gdi32.GetDIBits.argtypes = [wintypes.HDC, wintypes.HBITMAP, wintypes.UINT, wintypes.UINT, wintypes.LPVOID, ctypes.POINTER(BITMAPINFOHEADER), wintypes.UINT]
gdi32.GetDIBits.restype = ctypes.c_int
gdi32.DeleteObject.argtypes = [wintypes.HGDIOBJ]
gdi32.DeleteObject.restype = wintypes.BOOL

shell32.ExtractIconExW.argtypes = [wintypes.LPCWSTR, ctypes.c_int, ctypes.POINTER(wintypes.HICON), ctypes.POINTER(wintypes.HICON), wintypes.UINT]
shell32.ExtractIconExW.restype = wintypes.UINT

g_mutex = None

def enforce_strict_single_instance():
    global g_mutex
    try:
        with socket.create_connection(("127.0.0.1", PORT), timeout=0.25) as s:
            s.sendall(b"GET /ping HTTP/1.1\r\nHost: 127.0.0.1\r\nConnection: close\r\n\r\n")
            resp = s.recv(512)
            if b"OK" in resp:
                sys.exit(0)
    except Exception:
        pass

    g_mutex = kernel32.CreateMutexW(None, True, MUTEX_NAME)
    if ctypes.get_last_error() == 183:
        sys.exit(0)

enforce_strict_single_instance()

def cleanup_mutex():
    global g_mutex
    if g_mutex:
        kernel32.CloseHandle(g_mutex)
        g_mutex = None

atexit.register(cleanup_mutex)

# ------------------------------------------------------------------------------
# 2. Qt Adaptive Import (PySide6 / PyQt6 / PyQt5)
# ------------------------------------------------------------------------------
try:
    from PySide6 import QtCore, QtGui, QtWidgets
    from PySide6.QtCore import Qt, QTimer, Signal, QSize, QRectF, QRect
    from PySide6.QtWidgets import (
        QApplication, QWidget, QVBoxLayout, QHBoxLayout, QLabel,
        QPushButton, QListWidget, QListWidgetItem, QGraphicsDropShadowEffect,
        QMenu, QComboBox, QLineEdit, QAbstractItemView, QSystemTrayIcon,
        QSlider, QFrame
    )
    from PySide6.QtGui import QIcon, QFont, QCursor, QColor, QPixmap, QImage, QPainter, QBrush
except ImportError:
    try:
        from PyQt6 import QtCore, QtGui, QtWidgets
        from PyQt6.QtCore import Qt, QTimer, pyqtSignal as Signal, QSize, QRectF, QRect
        from PyQt6.QtWidgets import (
            QApplication, QWidget, QVBoxLayout, QHBoxLayout, QLabel,
            QPushButton, QListWidget, QListWidgetItem, QGraphicsDropShadowEffect,
            QMenu, QComboBox, QLineEdit, QAbstractItemView, QSystemTrayIcon,
            QSlider, QFrame
        )
        from PyQt6.QtGui import QIcon, QFont, QCursor, QColor, QPixmap, QImage, QPainter, QBrush
    except ImportError:
        from PyQt5 import QtCore, QtGui, QtWidgets
        from PyQt5.QtCore import Qt, QTimer, pyqtSignal as Signal, QSize, QRectF, QRect
        from PyQt5.QtWidgets import (
            QApplication, QWidget, QVBoxLayout, QHBoxLayout, QLabel,
            QPushButton, QListWidget, QListWidgetItem, QGraphicsDropShadowEffect,
            QMenu, QComboBox, QLineEdit, QAbstractItemView, QSystemTrayIcon,
            QSlider, QFrame
        )
        from PyQt5.QtGui import QIcon, QFont, QCursor, QColor, QPixmap, QImage, QPainter, QBrush

if hasattr(Qt, "WindowType"):
    FLAG_POPUP = Qt.WindowType.FramelessWindowHint | Qt.WindowType.WindowStaysOnTopHint | Qt.WindowType.Tool
    WA_TRANSLUCENT = Qt.WidgetAttribute.WA_TranslucentBackground
    KEY_ESC = Qt.Key.Key_Escape
    KEY_RETURN = Qt.Key.Key_Return
    KEY_ENTER = Qt.Key.Key_Enter
    KEY_DELETE = Qt.Key.Key_Delete
    CONTEXT_CUSTOM = Qt.ContextMenuPolicy.CustomContextMenu
    SCROLL_PER_PIXEL = QAbstractItemView.ScrollMode.ScrollPerPixel
    CURSOR_POINTER = Qt.CursorShape.PointingHandCursor
    CURSOR_SIZEALL = Qt.CursorShape.SizeAllCursor
    CURSOR_HOR = Qt.CursorShape.SizeHorCursor
    CURSOR_VER = Qt.CursorShape.SizeVerCursor
    CURSOR_FDIAG = Qt.CursorShape.SizeFDiagCursor
    CURSOR_BDIAG = Qt.CursorShape.SizeBDiagCursor
    CURSOR_ARROW = Qt.CursorShape.ArrowCursor
    MOUSE_LEFT = Qt.MouseButton.LeftButton
    TRAY_TRIGGER = QSystemTrayIcon.ActivationReason.Trigger
    ORIENT_HORIZONTAL = Qt.Orientation.Horizontal
else:
    FLAG_POPUP = Qt.FramelessWindowHint | Qt.WindowStaysOnTopHint | Qt.Tool
    WA_TRANSLUCENT = Qt.WA_TranslucentBackground
    KEY_ESC = Qt.Key_Escape
    KEY_RETURN = Qt.Key_Return
    KEY_ENTER = Qt.Key_Enter
    KEY_DELETE = Qt.Key_Delete
    CONTEXT_CUSTOM = Qt.CustomContextMenu
    SCROLL_PER_PIXEL = QAbstractItemView.ScrollPerPixel
    CURSOR_POINTER = Qt.PointingHandCursor
    CURSOR_SIZEALL = Qt.SizeAllCursor
    CURSOR_HOR = Qt.SizeHorCursor
    CURSOR_VER = Qt.SizeVerCursor
    CURSOR_FDIAG = Qt.SizeFDiagCursor
    CURSOR_BDIAG = Qt.SizeBDiagCursor
    CURSOR_ARROW = Qt.ArrowCursor
    MOUSE_LEFT = Qt.LeftButton
    TRAY_TRIGGER = QSystemTrayIcon.Trigger
    ORIENT_HORIZONTAL = Qt.Horizontal

# Dual-font helper: Consolas for English/Numbers/Symbols, Microsoft YaHei UI for Chinese fallback
FONT_STYLE_BASE = 'font-family: "Consolas", "Microsoft YaHei UI", monospace;'

# Unified Accent Palette: Black, Rose Red, Dark Orange
PALETTE_BLACK = "#18181B"
PALETTE_BLACK_SUB = "#52525B"
PALETTE_ROSE = "#E11D48"
PALETTE_ROSE_LIGHT = "#FB7185"
PALETTE_ROSE_DEEP = "#BE123C"
PALETTE_ORANGE = "#C2410C"
PALETTE_ORANGE_LIGHT = "#FB923C"
PALETTE_ORANGE_DEEP = "#9A3412"

def make_ui_font(pt_size: float, bold: bool = False) -> QFont:
    f = QFont()
    f.setFamilies(["Consolas", "Microsoft YaHei UI"])
    f.setPointSizeF(pt_size)
    if bold:
        f.setBold(True)
    return f

def clamp_transparency(val: int) -> int:
    try:
        v = int(val)
    except Exception:
        v = DEFAULT_TRANSPARENCY
    # 0% = pure white opaque (#FFFFFF); max 95% = minimum 5% remaining opacity
    return max(0, min(95, v))

def normalize_sort_mode(mode) -> str:
    if isinstance(mode, str) and mode in VALID_SORT_MODES:
        return mode
    return DEFAULT_SORT_MODE

def load_saved_transparency() -> int:
    if CONFIG_FILE.exists():
        try:
            data = json.loads(CONFIG_FILE.read_text(encoding="utf-8"))
            if isinstance(data, dict) and "transparency" in data:
                return clamp_transparency(data["transparency"])
        except Exception:
            pass
    return DEFAULT_TRANSPARENCY

def load_saved_sort_mode() -> str:
    if CONFIG_FILE.exists():
        try:
            data = json.loads(CONFIG_FILE.read_text(encoding="utf-8"))
            if isinstance(data, dict) and "sort_mode" in data:
                return normalize_sort_mode(data["sort_mode"])
        except Exception:
            pass
    return DEFAULT_SORT_MODE

def save_transparency_config(transparency: int):
    try:
        data = {}
        if CONFIG_FILE.exists():
            try:
                old = json.loads(CONFIG_FILE.read_text(encoding="utf-8"))
                if isinstance(old, dict):
                    data = old
            except Exception:
                pass
        data["transparency"] = clamp_transparency(transparency)
        CONFIG_FILE.write_text(json.dumps(data, indent=2, ensure_ascii=False), encoding="utf-8")
    except Exception:
        pass

def save_sort_mode_config(sort_mode: str):
    try:
        data = {}
        if CONFIG_FILE.exists():
            try:
                old = json.loads(CONFIG_FILE.read_text(encoding="utf-8"))
                if isinstance(old, dict):
                    data = old
            except Exception:
                pass
        data["sort_mode"] = normalize_sort_mode(sort_mode)
        CONFIG_FILE.write_text(json.dumps(data, indent=2, ensure_ascii=False), encoding="utf-8")
    except Exception:
        pass

SLOT_ACTIVE_COLORS = {
    "top_left":     PALETTE_ROSE,
    "top_right":    PALETTE_ROSE,
    "bottom_right": PALETTE_ROSE,
    "bottom_left":  PALETTE_ROSE,
    "left":         PALETTE_ROSE,
    "center":       PALETTE_ROSE,
    "right":        PALETTE_ROSE,
    "top":          PALETTE_ROSE,
    "bottom":       PALETTE_ROSE,
    "full":         PALETTE_ORANGE,
}

# ------------------------------------------------------------------------------
# 3. Companion Notification Service Integration (127.0.0.1:15057)
# ------------------------------------------------------------------------------
def send_toast_notification(text: str, duration: int = 1600, tip_type: str = "info", ensure_server: bool = False):
    def _worker():
        payload = json.dumps({
            "text": text,
            "duration": duration,
            "type": tip_type
        }, ensure_ascii=False).encode("utf-8")

        url = f"http://127.0.0.1:{NOTIFICATION_PORT}/toast"
        req = urllib.request.Request(url, data=payload, headers={"Content-Type": "application/json; charset=utf-8"}, method="POST")
        try:
            with urllib.request.urlopen(req, timeout=0.35) as resp:
                if resp.status == 200:
                    return
        except Exception:
            pass

        if ensure_server:
            notif_script = SCRIPT_DIR / "notification_server.py"
            if notif_script.exists():
                pyw = sys.executable
                if pyw.lower().endswith("python.exe"):
                    cand = Path(pyw).with_name("pythonw.exe")
                    if cand.exists():
                        pyw = str(cand)
                creation_flags = getattr(subprocess, "CREATE_NO_WINDOW", 0x08000000)
                try:
                    subprocess.Popen([pyw, str(notif_script)], cwd=str(SCRIPT_DIR), creationflags=creation_flags)
                    time.sleep(0.45)
                    req2 = urllib.request.Request(url, data=payload, headers={"Content-Type": "application/json; charset=utf-8"}, method="POST")
                    with urllib.request.urlopen(req2, timeout=0.5):
                        pass
                except Exception:
                    pass

    threading.Thread(target=_worker, daemon=True).start()


def resolve_tray_icon() -> QIcon:
    candidates = [
        Path(r"C:\Users\raymond\Desktop\Hotkey-R\Z-Resources\photo\windows.png"),
        PROJECT_DIR / "Z-Resources" / "photo" / "windows.png",
        PROJECT_DIR / "photo" / "windows.png",
        SCRIPT_DIR / "windows.png",
    ]
    for p in candidates:
        if p.exists():
            ico = QIcon(str(p))
            if not ico.isNull():
                return ico

    pm = QPixmap(32, 32)
    pm.fill(Qt.GlobalColor.transparent if hasattr(Qt, "GlobalColor") else Qt.transparent)
    painter = QPainter(pm)
    painter.setRenderHint(QPainter.RenderHint.Antialiasing if hasattr(QPainter, "RenderHint") else QPainter.Antialiasing)
    painter.setBrush(QBrush(QColor(PALETTE_BLACK)))
    painter.setPen(Qt.PenStyle.NoPen if hasattr(Qt, "PenStyle") else Qt.NoPen)
    painter.drawRoundedRect(2, 4, 28, 24, 6, 6)
    painter.setBrush(QBrush(QColor(PALETTE_ROSE)))
    painter.drawRoundedRect(5, 10, 10, 6, 2, 2)
    painter.setBrush(QBrush(QColor(PALETTE_ORANGE)))
    painter.drawRoundedRect(17, 10, 10, 6, 2, 2)
    painter.setBrush(QBrush(QColor("#FFFFFF")))
    painter.drawRoundedRect(5, 18, 10, 6, 2, 2)
    painter.drawRoundedRect(17, 18, 10, 6, 2, 2)
    painter.end()
    return QIcon(pm)

# ------------------------------------------------------------------------------
# 4. Win32 Window Inspection, Icon Extraction & Activation Utilities
# ------------------------------------------------------------------------------
IGNORE_CLASSES = {
    "Progman",
    "WorkerW",
    "Shell_TrayWnd",
    "Shell_SecondaryTrayWnd",
    "Windows.UI.Core.CoreWindow",
    "Shell_InputSwitchTopLevelWindow",
    "TopLevelWindowForOverflowXamlIsland",
    "XamlExplorerHostIslandWindow",
    "MultitaskingViewFrame",
    "ForegroundStaging",
}

def get_window_text(hwnd: int) -> str:
    length = user32.GetWindowTextLengthW(hwnd)
    if length <= 0:
        return ""
    buf = ctypes.create_unicode_buffer(length + 1)
    user32.GetWindowTextW(hwnd, buf, length + 1)
    return buf.value.strip()

def get_window_class(hwnd: int) -> str:
    buf = ctypes.create_unicode_buffer(256)
    user32.GetClassNameW(hwnd, buf, 256)
    return buf.value

def get_process_path(pid: int) -> str:
    if not pid:
        return ""
    PROCESS_QUERY_LIMITED_INFORMATION = 0x1000
    h_proc = kernel32.OpenProcess(PROCESS_QUERY_LIMITED_INFORMATION, False, pid)
    if not h_proc:
        return ""
    try:
        buf_len = wintypes.DWORD(1024)
        buf = ctypes.create_unicode_buffer(1024)
        if kernel32.QueryFullProcessImageNameW(h_proc, 0, buf, ctypes.byref(buf_len)):
            return buf.value
        return ""
    finally:
        kernel32.CloseHandle(h_proc)

def hicon_to_pixmap(hicon: int) -> QPixmap:
    if not hicon:
        return QPixmap()
    icon_info = ICONINFO()
    if not user32.GetIconInfo(hicon, ctypes.byref(icon_info)):
        return QPixmap()
    try:
        hbmp = icon_info.hbmColor if icon_info.hbmColor else icon_info.hbmMask
        if not hbmp:
            return QPixmap()
        bmp = BITMAP()
        if not gdi32.GetObjectW(hbmp, ctypes.sizeof(BITMAP), ctypes.byref(bmp)):
            return QPixmap()

        w = bmp.bmWidth
        h = abs(bmp.bmHeight)
        if w <= 0 or h <= 0 or w > 256 or h > 256:
            return QPixmap()

        bmi = BITMAPINFOHEADER()
        bmi.biSize = ctypes.sizeof(BITMAPINFOHEADER)
        bmi.biWidth = w
        bmi.biHeight = -h
        bmi.biPlanes = 1
        bmi.biBitCount = 32
        bmi.biCompression = 0

        buf_size = w * h * 4
        pixel_buf = ctypes.create_string_buffer(buf_size)
        hdc = user32.GetDC(0)
        try:
            res = gdi32.GetDIBits(hdc, hbmp, 0, h, pixel_buf, ctypes.byref(bmi), 0)
        finally:
            user32.ReleaseDC(0, hdc)

        if not res:
            return QPixmap()

        fmt = QImage.Format.Format_ARGB32 if hasattr(QImage, "Format") else QImage.Format_ARGB32
        img = QImage(pixel_buf.raw, w, h, w * 4, fmt).copy()
        return QPixmap.fromImage(img)
    finally:
        if icon_info.hbmColor:
            gdi32.DeleteObject(icon_info.hbmColor)
        if icon_info.hbmMask:
            gdi32.DeleteObject(icon_info.hbmMask)

_icon_cache = {}

def get_window_icon(hwnd: int, proc_path: str) -> QIcon:
    hicon = 0
    result = ctypes.c_size_t(0)
    for icon_type in (1, 0, 2):
        if user32.SendMessageTimeoutW(hwnd, 0x007F, icon_type, 0, 0x0002, 40, ctypes.byref(result)):
            if result.value:
                hicon = result.value
                break

    if not hicon:
        hicon = user32.GetClassLongPtrW(hwnd, -14)
    if not hicon:
        hicon = user32.GetClassLongPtrW(hwnd, -34)

    if hicon:
        pm = hicon_to_pixmap(hicon)
        if not pm.isNull():
            return QIcon(pm)

    if proc_path:
        key = proc_path.lower()
        if key in _icon_cache:
            return _icon_cache[key]
        large_icon = wintypes.HICON()
        small_icon = wintypes.HICON()
        cnt = shell32.ExtractIconExW(proc_path, 0, ctypes.byref(large_icon), ctypes.byref(small_icon), 1)
        if cnt > 0:
            target_h = large_icon.value or small_icon.value
            pm = hicon_to_pixmap(target_h)
            if large_icon.value:
                user32.DestroyIcon(large_icon.value)
            if small_icon.value:
                user32.DestroyIcon(small_icon.value)
            if not pm.isNull():
                ico = QIcon(pm)
                _icon_cache[key] = ico
                return ico

    pm = QPixmap(20, 20)
    pm.fill(Qt.GlobalColor.transparent if hasattr(Qt, "GlobalColor") else Qt.transparent)
    painter = QPainter(pm)
    painter.setRenderHint(QPainter.RenderHint.Antialiasing if hasattr(QPainter, "RenderHint") else QPainter.Antialiasing)
    painter.setBrush(QBrush(QColor("#A1A1AA")))
    painter.setPen(Qt.PenStyle.NoPen if hasattr(Qt, "PenStyle") else Qt.NoPen)
    painter.drawRoundedRect(2, 2, 16, 16, 4, 4)
    painter.end()
    return QIcon(pm)

def detect_ratio_class(rect_tuple, work_rect, is_maximized: bool) -> str:
    if is_maximized:
        return "1/1"
    wL, wT, wR, wB = work_rect
    work_w = max(1, wR - wL)
    work_h = max(1, wB - wT)

    x1, y1, x2, y2 = rect_tuple
    ww = max(1, x2 - x1)
    wh = max(1, y2 - y1)

    ratio_w = ww / work_w
    ratio_h = wh / work_h
    area_ratio = (ww * wh) / (work_w * work_h)
    is_vertical = work_w < work_h

    if ratio_w >= 0.85 and ratio_h >= 0.85:
        return "1/1"

    if not is_vertical:
        if (abs(ratio_w - 0.5) <= 0.14 and abs(ratio_h - 0.5) <= 0.16) or (ratio_w <= 0.28 and ratio_h >= 0.70):
            return "1/4"
        if abs(ratio_w - 0.333) <= 0.09 and ratio_h >= 0.70:
            return "1/3"
        if abs(ratio_w - 0.5) <= 0.14 and ratio_h >= 0.70:
            return "1/2"
    else:
        if (abs(ratio_w - 0.5) <= 0.14 and abs(ratio_h - 0.5) <= 0.16) or (ratio_h <= 0.28 and ratio_w >= 0.70):
            return "1/4"
        if abs(ratio_h - 0.333) <= 0.09 and ratio_w >= 0.70:
            return "1/3"
        if abs(ratio_h - 0.5) <= 0.14 and ratio_w >= 0.70:
            return "1/2"

    if area_ratio >= 0.75:
        return "1/1"
    elif area_ratio >= 0.42:
        return "1/2"
    elif area_ratio >= 0.28:
        return "1/3"
    else:
        return "1/4"

def compute_slot_layout_info(mid_x: int, mid_y: int, work_rect, ratio_class: str, dominant_mode: int):
    wL, wT, wR, wB = work_rect
    work_w = max(1, wR - wL)
    work_h = max(1, wB - wT)
    is_vertical = work_w < work_h

    center_x = (wL + wR) / 2.0
    center_y = (wT + wB) / 2.0
    is_right = mid_x >= center_x
    is_bottom = mid_y >= center_y

    if not is_bottom and not is_right:
        cw_idx = 0
        quad_name = "\u5de6\u4e0a"
        quad_theme = "top_left"
        a_row, a_col = 0, 0
    elif not is_bottom and is_right:
        cw_idx = 1
        quad_name = "\u53f3\u4e0a"
        quad_theme = "top_right"
        a_row, a_col = 0, 1
    elif is_bottom and is_right:
        cw_idx = 2
        quad_name = "\u53f3\u4e0b"
        quad_theme = "bottom_right"
        a_row, a_col = 1, 1
    else:
        cw_idx = 3
        quad_name = "\u5de6\u4e0b"
        quad_theme = "bottom_left"
        a_row, a_col = 1, 0

    effective_mode = ratio_class if ratio_class in ("1/1", "1/2", "1/3", "1/4") else (
        "1/1" if dominant_mode == 1 else ("1/2" if dominant_mode == 2 else ("1/3" if dominant_mode == 3 else "1/4"))
    )

    if effective_mode == "1/1":
        return cw_idx, "\u5168\u5c4f (1/1)", "full", {"rows": 1, "cols": 1, "active_row": 0, "active_col": 0}

    if effective_mode == "1/2":
        if not is_vertical:
            pos_name = "\u53f3" if is_right else "\u5de6"
            order_idx = 1 if is_right else 0
            theme_key = "right" if is_right else "left"
            return order_idx, f"{pos_name} (1/2)", theme_key, {"rows": 1, "cols": 2, "active_row": 0, "active_col": order_idx}
        else:
            pos_name = "\u4e0b" if is_bottom else "\u4e0a"
            order_idx = 1 if is_bottom else 0
            theme_key = "bottom" if is_bottom else "top"
            return order_idx, f"{pos_name} (1/2)", theme_key, {"rows": 2, "cols": 1, "active_row": order_idx, "active_col": 0}

    if effective_mode == "1/3":
        if not is_vertical:
            rel = (mid_x - wL) / work_w
            if rel < 1.0 / 3.0:
                return 0, "\u5de6 (1/3)", "left", {"rows": 1, "cols": 3, "active_row": 0, "active_col": 0}
            elif rel < 2.0 / 3.0:
                return 1, "\u4e2d (1/3)", "center", {"rows": 1, "cols": 3, "active_row": 0, "active_col": 1}
            else:
                return 2, "\u53f3 (1/3)", "right", {"rows": 1, "cols": 3, "active_row": 0, "active_col": 2}
        else:
            rel = (mid_y - wT) / work_h
            if rel < 1.0 / 3.0:
                return 0, "\u4e0a (1/3)", "top", {"rows": 3, "cols": 1, "active_row": 0, "active_col": 0}
            elif rel < 2.0 / 3.0:
                return 1, "\u4e2d (1/3)", "center", {"rows": 3, "cols": 1, "active_row": 1, "active_col": 0}
            else:
                return 2, "\u4e0b (1/3)", "bottom", {"rows": 3, "cols": 1, "active_row": 2, "active_col": 0}

    return cw_idx, f"{quad_name} (1/4)", quad_theme, {"rows": 2, "cols": 2, "active_row": a_row, "active_col": a_col}

def rects_intersect(r1, r2) -> bool:
    l1, t1, r1_x, b1 = r1[0] + 6, r1[1] + 6, r1[2] - 6, r1[3] - 6
    l2, t2, r2_x, b2 = r2[0] + 6, r2[1] + 6, r2[2] - 6, r2[3] - 6
    if l1 >= r1_x or t1 >= b1 or l2 >= r2_x or t2 >= b2:
        return False
    return not (r1_x <= l2 or r2_x <= l1 or b1 <= t2 or b2 <= t1)

def get_monitor_windows(pt_x: int, pt_y: int, exclude_hwnd: int = 0):
    pt = wintypes.POINT(pt_x, pt_y)
    hmon = user32.MonitorFromPoint(pt, 2)
    mi = MONITORINFOEXW()
    mi.cbSize = ctypes.sizeof(MONITORINFOEXW)
    if not user32.GetMonitorInfoW(hmon, ctypes.byref(mi)):
        return [], (0, 0, 1920, 1080), (0, 0, 1920, 1080)

    mon_rect = (mi.rcMonitor.left, mi.rcMonitor.top, mi.rcMonitor.right, mi.rcMonitor.bottom)
    work_rect = (mi.rcWork.left, mi.rcWork.top, mi.rcWork.right, mi.rcWork.bottom)

    my_pid = os.getpid()
    raw_items = []
    z_counter = [0]

    def enum_cb(hwnd, lparam):
        if hwnd == exclude_hwnd:
            return True
        if not user32.IsWindowVisible(hwnd):
            return True

        cloaked = wintypes.DWORD(0)
        dwmapi.DwmGetWindowAttribute(hwnd, 14, ctypes.byref(cloaked), ctypes.sizeof(cloaked))
        if cloaked.value != 0:
            return True

        cls_name = get_window_class(hwnd)
        if cls_name in IGNORE_CLASSES or "Popup" in cls_name:
            return True

        title = get_window_text(hwnd)
        if not title:
            return True

        ex_style = user32.GetWindowLongPtrW(hwnd, -20)
        WS_EX_TOOLWINDOW = 0x00000080
        WS_EX_APPWINDOW = 0x00040000
        WS_EX_TOPMOST = 0x00000008
        if (ex_style & WS_EX_TOOLWINDOW) and not (ex_style & WS_EX_APPWINDOW):
            return True

        owner = user32.GetWindow(hwnd, 4)
        if owner != 0 and user32.IsWindowVisible(owner):
            return True

        pid = wintypes.DWORD(0)
        user32.GetWindowThreadProcessId(hwnd, ctypes.byref(pid))
        if not pid.value or pid.value == my_pid:
            return True

        is_minimized = bool(user32.IsIconic(hwnd))
        is_maximized = bool(user32.IsZoomed(hwnd))
        is_topmost = bool(ex_style & WS_EX_TOPMOST)

        if is_minimized:
            wp = WINDOWPLACEMENT()
            wp.length = ctypes.sizeof(WINDOWPLACEMENT)
            if not user32.GetWindowPlacement(hwnd, ctypes.byref(wp)):
                return True
            rc = wp.rcNormalPosition
            if (rc.right - rc.left) < 60 or (rc.bottom - rc.top) < 60:
                return True
            win_hmon = user32.MonitorFromRect(ctypes.byref(rc), 2)
            rect_tuple = (rc.left, rc.top, rc.right, rc.bottom)
        else:
            rc = wintypes.RECT()
            if not user32.GetWindowRect(hwnd, ctypes.byref(rc)):
                return True
            if (rc.right - rc.left) < 60 or (rc.bottom - rc.top) < 60:
                return True
            win_hmon = user32.MonitorFromWindow(hwnd, 2)
            rect_tuple = (rc.left, rc.top, rc.right, rc.bottom)

        if win_hmon != hmon:
            return True

        proc_path = get_process_path(pid.value)
        proc_name = os.path.basename(proc_path) if proc_path else "unknown.exe"
        proc_display = os.path.splitext(proc_name)[0]

        mid_x = (rect_tuple[0] + rect_tuple[2]) // 2
        mid_y = (rect_tuple[1] + rect_tuple[3]) // 2
        ratio_class = detect_ratio_class(rect_tuple, work_rect, is_maximized)

        raw_items.append({
            "hwnd": hwnd,
            "pid": pid.value,
            "title": title,
            "class_name": cls_name,
            "proc_path": proc_path,
            "proc_name": proc_name,
            "proc_display": proc_display,
            "rect": rect_tuple,
            "mid_x": mid_x,
            "mid_y": mid_y,
            "is_minimized": is_minimized,
            "is_maximized": is_maximized,
            "is_topmost": is_topmost,
            "ratio_class": ratio_class,
            "size_label": "",
            "badge_theme": "top_left",
            "grid_spec": {"rows": 2, "cols": 2, "active_row": 0, "active_col": 0},
            "cw_slot": 0,
            "z_order": z_counter[0],
            "is_screen_top": False,
        })
        z_counter[0] += 1
        return True

    user32.EnumWindows(WNDENUMPROC(enum_cb), 0)

    mode_counts = {1: 0, 2: 0, 3: 0, 4: 0}
    for it in raw_items:
        rc_str = it["ratio_class"]
        if rc_str == "1/1":
            mode_counts[1] += 1
        elif rc_str == "1/2":
            mode_counts[2] += 1
        elif rc_str == "1/3":
            mode_counts[3] += 1
        else:
            mode_counts[4] += 1

    dominant_mode = 4
    best_cnt = 0
    for m in (4, 3, 2, 1):
        if mode_counts[m] > best_cnt:
            best_cnt = mode_counts[m]
            dominant_mode = m

    for it in raw_items:
        cw_idx, tip_lbl, theme_key, grid_spec = compute_slot_layout_info(
            it["mid_x"], it["mid_y"], work_rect, it["ratio_class"], dominant_mode
        )
        it["cw_slot"] = cw_idx
        it["size_label"] = tip_lbl
        it["badge_theme"] = theme_key
        it["grid_spec"] = grid_spec

    normal_above_rects = []
    topmost_above_rects = []
    primary_top_assigned = False

    for item in raw_items:
        if item["is_minimized"]:
            continue
        r = item["rect"]
        if item["is_topmost"]:
            topmost_above_rects.append(r)
            continue

        covered_by_normal = any(rects_intersect(r, above) for above in normal_above_rects)
        covered_by_topmost = any(rects_intersect(r, above) for above in topmost_above_rects)

        if not covered_by_normal and not covered_by_topmost and not primary_top_assigned:
            item["is_screen_top"] = True
            primary_top_assigned = True

        normal_above_rects.append(r)

    return raw_items, mon_rect, work_rect

def activate_window_force(hwnd: int):
    if not hwnd or not user32.IsWindow(hwnd):
        return
    if user32.IsIconic(hwnd):
        user32.ShowWindow(hwnd, 9)

    cur_thread = kernel32.GetCurrentThreadId()
    fg_hwnd = user32.GetForegroundWindow()
    fg_thread = user32.GetWindowThreadProcessId(fg_hwnd, None) if fg_hwnd else 0

    if fg_thread and fg_thread != cur_thread:
        user32.AttachThreadInput(cur_thread, fg_thread, True)

    user32.BringWindowToTop(hwnd)
    user32.SetForegroundWindow(hwnd)

    if fg_thread and fg_thread != cur_thread:
        user32.AttachThreadInput(cur_thread, fg_thread, False)

def close_window_safe(hwnd: int):
    if not hwnd or not user32.IsWindow(hwnd):
        return
    user32.PostMessageW(hwnd, 0x0010, 0, 0)

# ------------------------------------------------------------------------------
# 5. Miniature Layout Grid Icon & Transparent Window List Row
# ------------------------------------------------------------------------------
class SlotLayoutIconWidget(QWidget):
    def __init__(self, grid_spec: dict, active_hex: str, tooltip_text: str, is_dark: bool = True, parent=None):
        super().__init__(parent)
        self.rows = max(1, int(grid_spec.get("rows", 2)))
        self.cols = max(1, int(grid_spec.get("cols", 2)))
        self.active_row = int(grid_spec.get("active_row", 0))
        self.active_col = int(grid_spec.get("active_col", 0))
        self.active_color = QColor(active_hex)
        self.inactive_color = QColor(255, 255, 255, 42) if is_dark else QColor(24, 24, 27, 36)

        self.setFixedSize(32, 22)
        self.setToolTip(tooltip_text)

    def set_theme_colors(self, active_hex: str, is_dark: bool):
        self.active_color = QColor(active_hex)
        self.inactive_color = QColor(255, 255, 255, 42) if is_dark else QColor(24, 24, 27, 36)
        self.update()

    def paintEvent(self, event):
        painter = QPainter(self)
        painter.setRenderHint(QPainter.RenderHint.Antialiasing if hasattr(QPainter, "RenderHint") else QPainter.Antialiasing)
        painter.setPen(Qt.PenStyle.NoPen if hasattr(Qt, "PenStyle") else Qt.NoPen)

        pad = 1.5
        gap = 2.0
        avail_w = self.width() - pad * 2 - gap * (self.cols - 1)
        avail_h = self.height() - pad * 2 - gap * (self.rows - 1)
        cell_w = max(2.0, avail_w / self.cols)
        cell_h = max(2.0, avail_h / self.rows)

        for r in range(self.rows):
            for c in range(self.cols):
                x = pad + c * (cell_w + gap)
                y = pad + r * (cell_h + gap)
                is_active = (r == self.active_row and c == self.active_col)
                painter.setBrush(QBrush(self.active_color if is_active else self.inactive_color))
                painter.drawRoundedRect(QRectF(x, y, cell_w, cell_h), 2.2, 2.2)

        painter.end()


class WindowRowWidget(QWidget):
    activate_clicked = Signal(int)
    close_clicked = Signal(int)

    def __init__(self, index: int, info: dict, icon: QIcon, transparency: int = DEFAULT_TRANSPARENCY, parent=None):
        super().__init__(parent)
        self.index = index
        self.hwnd = info["hwnd"]
        self.info = info
        self.is_selected = False
        self.is_screen_top = info["is_screen_top"]
        self.transparency = clamp_transparency(transparency)

        self.setObjectName("windowRow")
        self.setFixedHeight(38)
        self.setAttribute(Qt.WidgetAttribute.WA_StyledBackground if hasattr(Qt, "WidgetAttribute") else Qt.WA_StyledBackground, True)

        layout = QHBoxLayout(self)
        layout.setContentsMargins(6, 3, 4, 3)
        layout.setSpacing(6)

        # Sequential Index Number (01, 02, ...)
        self.index_lbl = QLabel(f"{self.index:02d}", self)
        self.index_lbl.setFixedWidth(22)
        self.index_lbl.setFont(make_ui_font(8.5, bold=True))
        self.index_lbl.setAlignment(Qt.AlignmentFlag.AlignCenter if hasattr(Qt, "AlignmentFlag") else Qt.AlignCenter)
        layout.addWidget(self.index_lbl)

        self.icon_lbl = QLabel(self)
        self.icon_lbl.setFixedSize(20, 20)
        self.icon_lbl.setPixmap(icon.pixmap(QSize(20, 20)))
        self.icon_lbl.setAlignment(Qt.AlignmentFlag.AlignCenter if hasattr(Qt, "AlignmentFlag") else Qt.AlignCenter)
        layout.addWidget(self.icon_lbl)

        text_box = QVBoxLayout()
        text_box.setContentsMargins(0, 0, 0, 0)
        text_box.setSpacing(1)

        title_text = info["title"]
        if info["is_minimized"]:
            title_text = f"[MIN] {title_text}"

        self.title_lbl = QLabel(title_text, self)
        self.title_lbl.setFont(make_ui_font(8.5, bold=True))
        self.title_lbl.setToolTip(info["title"])

        proc_str = f"{info['proc_display']} ({info['proc_name']})"
        self.proc_lbl = QLabel(proc_str, self)
        self.proc_lbl.setFont(make_ui_font(7.5, bold=False))

        text_box.addWidget(self.title_lbl)
        text_box.addWidget(self.proc_lbl)
        layout.addLayout(text_box, 1)

        is_dark = (self.transparency > 0)
        active_hex = self._resolve_slot_hex(is_dark)
        self.slot_icon = SlotLayoutIconWidget(info["grid_spec"], active_hex, info["size_label"], is_dark=is_dark, parent=self)
        layout.addWidget(self.slot_icon)

        # Direct Activate Button (keeps panel visible)
        self.activate_btn = QPushButton("\u2197", self)
        self.activate_btn.setFixedSize(30, 30)
        self.activate_btn.setCursor(CURSOR_POINTER)
        self.activate_btn.setToolTip("Activate Window (Keep Panel Open)")
        self.activate_btn.setFont(make_ui_font(12, bold=True))
        self.activate_btn.clicked.connect(lambda: self.activate_clicked.emit(self.hwnd))
        layout.addWidget(self.activate_btn)

        # Close Button
        self.close_btn = QPushButton("\u00d7", self)
        self.close_btn.setFixedSize(32, 32)
        self.close_btn.setCursor(CURSOR_POINTER)
        self.close_btn.setToolTip("Close Window")
        self.close_btn.setFont(make_ui_font(16, bold=True))
        self.close_btn.clicked.connect(lambda: self.close_clicked.emit(self.hwnd))
        layout.addWidget(self.close_btn)

        self.update_style(False, self.transparency)

    def _resolve_slot_hex(self, is_dark: bool) -> str:
        theme_key = self.info.get("badge_theme", "top_left")
        if self.is_screen_top or theme_key == "full":
            return PALETTE_ORANGE_LIGHT if is_dark else PALETTE_ORANGE
        return PALETTE_ROSE_LIGHT if is_dark else PALETTE_ROSE

    def update_style(self, selected: bool, transparency: int = None):
        self.is_selected = selected
        if transparency is not None:
            self.transparency = clamp_transparency(transparency)

        is_dark = (self.transparency > 0)
        self.slot_icon.set_theme_colors(self._resolve_slot_hex(is_dark), is_dark)

        if not is_dark:
            # 0% Transparency -> Light Mode on Pure White Background (#FFFFFF)
            if selected:
                bg = "rgba(225, 29, 72, 22)"
                hover_bg = "rgba(225, 29, 72, 34)"
                idx_col = PALETTE_ROSE
                title_col = PALETTE_ROSE_DEEP
                proc_col = PALETTE_ROSE
            elif self.is_screen_top:
                bg = "transparent"
                hover_bg = "rgba(194, 65, 12, 20)"
                idx_col = PALETTE_ORANGE
                title_col = PALETTE_ORANGE_DEEP
                proc_col = PALETTE_ORANGE
            else:
                bg = "transparent"
                hover_bg = "rgba(24, 24, 27, 14)"
                idx_col = PALETTE_BLACK_SUB
                title_col = PALETTE_BLACK
                proc_col = PALETTE_BLACK_SUB

            btn_base_col = PALETTE_BLACK_SUB
            act_hover_bg = "rgba(194, 65, 12, 28)"
            act_hover_col = PALETTE_ORANGE
            cls_hover_bg = "rgba(225, 29, 72, 28)"
            cls_hover_col = PALETTE_ROSE
        else:
            # >0% Transparency -> Crystal-Clear Dark Black-Gray Glass Mode
            if selected:
                bg = "rgba(244, 63, 94, 38)"
                hover_bg = "rgba(244, 63, 94, 54)"
                idx_col = PALETTE_ROSE_LIGHT
                title_col = "#FFE4E6"
                proc_col = PALETTE_ROSE_LIGHT
            elif self.is_screen_top:
                bg = "transparent"
                hover_bg = "rgba(251, 146, 60, 28)"
                idx_col = PALETTE_ORANGE_LIGHT
                title_col = "#FED7AA"
                proc_col = PALETTE_ORANGE_LIGHT
            else:
                bg = "transparent"
                hover_bg = "rgba(255, 255, 255, 22)"
                idx_col = "#A1A1AA"
                title_col = "#F4F4F5"
                proc_col = "#A1A1AA"

            btn_base_col = "#A1A1AA"
            act_hover_bg = "rgba(251, 146, 60, 38)"
            act_hover_col = PALETTE_ORANGE_LIGHT
            cls_hover_bg = "rgba(244, 63, 94, 38)"
            cls_hover_col = PALETTE_ROSE_LIGHT

        self.setStyleSheet(f"""
            QWidget#windowRow {{
                background-color: {bg};
                border: none;
                border-radius: 7px;
            }}
            QWidget#windowRow:hover {{
                background-color: {hover_bg};
                border: none;
            }}
        """)
        self.index_lbl.setStyleSheet(f"{FONT_STYLE_BASE} color: {idx_col}; background: transparent; border: none;")
        self.title_lbl.setStyleSheet(f"{FONT_STYLE_BASE} color: {title_col}; background: transparent; border: none;")
        self.proc_lbl.setStyleSheet(f"{FONT_STYLE_BASE} color: {proc_col}; background: transparent; border: none;")

        self.activate_btn.setStyleSheet(f"""
            QPushButton {{
                {FONT_STYLE_BASE}
                background-color: transparent;
                color: {btn_base_col};
                border: none;
                border-radius: 7px;
            }}
            QPushButton:hover {{
                background-color: {act_hover_bg};
                color: {act_hover_col};
            }}
        """)

        self.close_btn.setStyleSheet(f"""
            QPushButton {{
                {FONT_STYLE_BASE}
                background-color: transparent;
                color: {btn_base_col};
                border: none;
                border-radius: 7px;
            }}
            QPushButton:hover {{
                background-color: {cls_hover_bg};
                color: {cls_hover_col};
            }}
        """)


class PanelBridge(QtCore.QObject):
    show_signal = Signal(int, int)
    show_control_signal = Signal()

g_bridge = PanelBridge()


class MonitorWindowListPopup(QWidget):
    RESIZE_MARGIN = 12

    def __init__(self):
        super().__init__()
        self.setWindowFlags(FLAG_POPUP)
        self.setAttribute(WA_TRANSLUCENT)
        self.setMouseTracking(True)

        self.anchor_x = 0
        self.anchor_y = 0
        self.all_windows = []
        self.selected_hwnd = 0
        self.is_confirming_close_all = False
        self.is_context_menu_open = False
        self.has_initialized_size = False
        self._keep_open_guard_until = 0.0
        self._prev_mouse_down = False

        # Transparency state: 0% = pure white opaque, 1%~95% = clear black-gray translucent
        self.transparency = load_saved_transparency()
        self.sort_mode = load_saved_sort_mode()
        self.is_setting_open = False

        # Drag & Edge-Resize state
        self._is_dragging = False
        self._drag_offset = None
        self._resize_edges = ""
        self._resize_start_global = None
        self._resize_start_geom = None

        self.confirm_reset_timer = QTimer(self)
        self.confirm_reset_timer.setSingleShot(True)
        self.confirm_reset_timer.timeout.connect(self.reset_close_all_confirm)

        self.save_config_timer = QTimer(self)
        self.save_config_timer.setSingleShot(True)
        self.save_config_timer.timeout.connect(lambda: save_transparency_config(self.transparency))

        # 8-second inactivity auto-hide timer
        self.inactivity_timer = QTimer(self)
        self.inactivity_timer.setSingleShot(True)
        self.inactivity_timer.setInterval(INACTIVITY_TIMEOUT_MS)
        self.inactivity_timer.timeout.connect(self._on_inactivity_timeout)

        # Outside-click immediate dismissal watcher
        self.outside_click_timer = QTimer(self)
        self.outside_click_timer.setInterval(30)
        self.outside_click_timer.timeout.connect(self._check_outside_click)

        self.init_ui()
        self.apply_transparency_theme(self.transparency, save=False)
        QApplication.instance().installEventFilter(self)

    def init_ui(self):
        outer = QVBoxLayout(self)
        outer.setContentsMargins(10, 10, 10, 10)

        self.card = QWidget(self)
        self.card.setObjectName("mainCard")
        self.card.setMouseTracking(True)

        self.shadow_effect = QGraphicsDropShadowEffect(self)
        self.shadow_effect.setBlurRadius(26)
        self.shadow_effect.setOffset(0, 6)
        self.shadow_effect.setColor(QColor(24, 24, 27, 48))
        self.card.setGraphicsEffect(self.shadow_effect)

        card_layout = QVBoxLayout(self.card)
        card_layout.setContentsMargins(12, 10, 12, 10)
        card_layout.setSpacing(7)

        # --- Draggable Header Bar (Total Count + Sort + "setting" button) ---
        self.header_bar = QWidget(self.card)
        self.header_bar.setMouseTracking(True)
        self.header_bar.setCursor(CURSOR_SIZEALL)
        header = QHBoxLayout(self.header_bar)
        header.setContentsMargins(2, 0, 2, 0)
        header.setSpacing(6)

        self.count_lbl = QLabel("0 win", self.header_bar)
        self.count_lbl.setFont(make_ui_font(8.5, bold=True))

        self.sort_combo = QComboBox(self.header_bar)
        self.sort_combo.setFont(make_ui_font(8, bold=False))
        self.sort_combo.setCursor(CURSOR_POINTER)
        self.sort_combo.addItem("Sort: Recent", "recent")
        self.sort_combo.addItem("Sort: Left to Right", "left_to_right")
        self.sort_combo.addItem("Sort: App Group", "app_group")

        init_sort_idx = self.sort_combo.findData(self.sort_mode)
        self.sort_combo.setCurrentIndex(init_sort_idx if init_sort_idx >= 0 else 0)
        self.sort_combo.currentIndexChanged.connect(self.on_sort_mode_changed)

        # Text "setting" Toggle Button (replaces gear button)
        self.setting_btn = QPushButton("setting", self.header_bar)
        self.setting_btn.setCursor(CURSOR_POINTER)
        self.setting_btn.setToolTip("Setting (\u900f\u660e\u5ea6\u8c03\u8282)")
        self.setting_btn.setFont(make_ui_font(8, bold=True))
        self.setting_btn.clicked.connect(self.toggle_setting_panel)

        header.addWidget(self.count_lbl)
        header.addStretch(1)
        header.addWidget(self.sort_combo)
        header.addWidget(self.setting_btn)
        card_layout.addWidget(self.header_bar)

        # --- Collapsible Setting Panel (0% Solid White / >0% Clear Black-Gray Translucent) ---
        self.setting_panel = QFrame(self.card)
        self.setting_panel.setObjectName("settingPanel")
        self.setting_panel.setVisible(False)
        cp_layout = QVBoxLayout(self.setting_panel)
        cp_layout.setContentsMargins(10, 8, 10, 8)
        cp_layout.setSpacing(6)

        cp_top = QHBoxLayout()
        cp_top.setContentsMargins(0, 0, 0, 0)
        cp_top.setSpacing(6)

        self.cp_title_lbl = QLabel("Setting \u00b7 \u900f\u660e\u5ea6", self.setting_panel)
        self.cp_title_lbl.setFont(make_ui_font(8.5, bold=True))

        self.opacity_val_lbl = QLabel("", self.setting_panel)
        self.opacity_val_lbl.setFont(make_ui_font(8, bold=True))

        cp_top.addWidget(self.cp_title_lbl)
        cp_top.addStretch(1)
        cp_top.addWidget(self.opacity_val_lbl)
        cp_layout.addLayout(cp_top)

        self.opacity_slider = QSlider(ORIENT_HORIZONTAL, self.setting_panel)
        self.opacity_slider.setRange(0, 95)
        self.opacity_slider.setSingleStep(1)
        self.opacity_slider.setPageStep(5)
        self.opacity_slider.setValue(self.transparency)
        self.opacity_slider.setCursor(CURSOR_POINTER)
        self.opacity_slider.valueChanged.connect(self.on_opacity_slider_changed)
        cp_layout.addWidget(self.opacity_slider)

        # Quick Transparency Presets
        preset_row = QHBoxLayout()
        preset_row.setContentsMargins(0, 0, 0, 0)
        preset_row.setSpacing(5)

        presets = [
            ("0% \u767d\u5e95", 0),
            ("20%", 20),
            ("40%", 40),
            ("70%", 70),
            ("95% (\u6700\u4f4e5%)", 95),
        ]
        self.preset_buttons = []
        for label_txt, preset_val in presets:
            btn = QPushButton(label_txt, self.setting_panel)
            btn.setCursor(CURSOR_POINTER)
            btn.setFont(make_ui_font(7.5, bold=True))
            btn.clicked.connect(lambda checked=False, v=preset_val: self.set_transparency_from_preset(v))
            preset_row.addWidget(btn)
            self.preset_buttons.append((btn, preset_val))

        cp_layout.addLayout(preset_row)
        card_layout.addWidget(self.setting_panel)

        # --- Borderless Clean Search Box (No Focus Border Highlight) ---
        self.search_input = QLineEdit(self.card)
        self.search_input.setFont(make_ui_font(9, bold=False))
        self.search_input.setPlaceholderText("filter")
        self.search_input.setClearButtonEnabled(True)
        self.search_input.textChanged.connect(self.render_list)
        card_layout.addWidget(self.search_input)

        # --- Transparent Window List ---
        self.list_widget = QListWidget(self.card)
        self.list_widget.setVerticalScrollMode(SCROLL_PER_PIXEL)
        self.list_widget.setHorizontalScrollBarPolicy(Qt.ScrollBarPolicy.ScrollBarAlwaysOff if hasattr(Qt, "ScrollBarPolicy") else Qt.ScrollBarAlwaysOff)
        self.list_widget.setSpacing(2)
        self.list_widget.setContextMenuPolicy(CONTEXT_CUSTOM)
        self.list_widget.currentRowChanged.connect(self.on_row_selected)
        self.list_widget.itemClicked.connect(self.on_item_clicked)
        self.list_widget.itemDoubleClicked.connect(self.on_item_double_clicked)
        self.list_widget.customContextMenuRequested.connect(self.on_context_menu)
        card_layout.addWidget(self.list_widget, 1)

        # --- Footer Bar ---
        footer = QHBoxLayout()
        footer.setSpacing(6)

        self.refresh_btn = QPushButton("Refresh", self.card)
        self.refresh_btn.setCursor(CURSOR_POINTER)
        self.refresh_btn.setFont(make_ui_font(8, bold=True))
        self.refresh_btn.clicked.connect(lambda: self.refresh_windows(reposition=False))

        self.activate_selected_btn = QPushButton("Activate", self.card)
        self.activate_selected_btn.setCursor(CURSOR_POINTER)
        self.activate_selected_btn.setFont(make_ui_font(8, bold=True))
        self.activate_selected_btn.clicked.connect(self.activate_current_selected_keep_open)

        self.close_all_btn = QPushButton("Close All", self.card)
        self.close_all_btn.setCursor(CURSOR_POINTER)
        self.close_all_btn.setFont(make_ui_font(8, bold=True))
        self.close_all_btn.clicked.connect(self.on_close_all_clicked)

        footer.addWidget(self.refresh_btn)
        footer.addWidget(self.activate_selected_btn)
        footer.addStretch(1)
        footer.addWidget(self.close_all_btn)
        card_layout.addLayout(footer)

        outer.addWidget(self.card)

        self.setMinimumSize(360, 280)
        self.resize(DEFAULT_PANEL_WIDTH, DEFAULT_PANEL_HEIGHT)

    # --- Inactivity Auto-Hide & Outside Click Immediate Dismissal ---
    def reset_inactivity_timer(self):
        if self.isVisible():
            self.inactivity_timer.start(INACTIVITY_TIMEOUT_MS)

    def _on_inactivity_timeout(self):
        if not self.isVisible():
            return
        if self.is_context_menu_open or self._is_dragging or self._resize_edges:
            self.reset_inactivity_timer()
            return
        self.hide()

    def _check_outside_click(self):
        if not self.isVisible() or self.is_context_menu_open:
            self._prev_mouse_down = False
            return

        l_down = bool(user32.GetAsyncKeyState(0x01) & 0x8000)
        r_down = bool(user32.GetAsyncKeyState(0x02) & 0x8000)
        m_down = bool(user32.GetAsyncKeyState(0x04) & 0x8000)
        any_down = l_down or r_down or m_down

        if any_down and not self._prev_mouse_down:
            self._prev_mouse_down = True
            if not self.frameGeometry().contains(QCursor.pos()):
                self.hide()
                return
        elif not any_down:
            self._prev_mouse_down = False

    def hideEvent(self, event):
        self.inactivity_timer.stop()
        self.outside_click_timer.stop()
        self._prev_mouse_down = False
        super().hideEvent(event)

    # --- Setting Panel & 0% White / >0% Crystal-Clear Black-Gray Glass Theme ---
    def toggle_setting_panel(self):
        self.reset_inactivity_timer()
        self.is_setting_open = not self.is_setting_open
        self.setting_panel.setVisible(self.is_setting_open)
        self._update_setting_btn_style()

    def open_with_setting_panel(self):
        if not self.isVisible():
            pt = wintypes.POINT()
            if user32.GetCursorPos(ctypes.byref(pt)):
                self.show_at(pt.x, pt.y)
            else:
                pos = QCursor.pos()
                self.show_at(pos.x(), pos.y())
        self.is_setting_open = True
        self.setting_panel.setVisible(True)
        self._update_setting_btn_style()
        self.reset_inactivity_timer()

    def _update_setting_btn_style(self):
        is_dark = (self.transparency > 0)
        if self.is_setting_open:
            bg = "rgba(244, 63, 94, 42)" if is_dark else "rgba(225, 29, 72, 26)"
            fg = PALETTE_ROSE_LIGHT if is_dark else PALETTE_ROSE
            hover_bg = "rgba(244, 63, 94, 62)" if is_dark else "rgba(225, 29, 72, 42)"
            self.setting_btn.setStyleSheet(f"""
                QPushButton {{
                    {FONT_STYLE_BASE}
                    background-color: {bg};
                    color: {fg};
                    border: none;
                    border-radius: 6px;
                    padding: 3px 9px;
                }}
                QPushButton:hover {{
                    background-color: {hover_bg};
                }}
            """)
        else:
            bg = "rgba(255, 255, 255, 18)" if is_dark else "#F4F4F5"
            fg = "#E4E4E7" if is_dark else PALETTE_BLACK
            hover_bg = "rgba(255, 255, 255, 34)" if is_dark else "#E4E4E7"
            hover_fg = PALETTE_ROSE_LIGHT if is_dark else PALETTE_ROSE
            self.setting_btn.setStyleSheet(f"""
                QPushButton {{
                    {FONT_STYLE_BASE}
                    background-color: {bg};
                    color: {fg};
                    border: none;
                    border-radius: 6px;
                    padding: 3px 9px;
                }}
                QPushButton:hover {{
                    background-color: {hover_bg};
                    color: {hover_fg};
                }}
            """)

    def on_opacity_slider_changed(self, value: int):
        self.reset_inactivity_timer()
        self.apply_transparency_theme(value, save=True)

    def set_transparency_from_preset(self, value: int):
        self.reset_inactivity_timer()
        clamped = clamp_transparency(value)
        if self.opacity_slider.value() != clamped:
            self.opacity_slider.setValue(clamped)
        else:
            self.apply_transparency_theme(clamped, save=True)

    def apply_transparency_theme(self, transparency: int, save: bool = True):
        t = clamp_transparency(transparency)
        self.transparency = t
        opacity_pct = 100 - t
        is_dark = (t > 0)

        # Update status label inside Setting Panel
        if t == 0:
            self.opacity_val_lbl.setText("0% (\u767d\u5e95)")
        elif t == 95:
            self.opacity_val_lbl.setText("95% (\u6700\u4f4e5%\u53ef\u89c1)")
        else:
            self.opacity_val_lbl.setText(f"{t}% (\u53ef\u89c1{opacity_pct}%)")

        rose_accent = PALETTE_ROSE_LIGHT if is_dark else PALETTE_ROSE
        rose_pill_bg = "rgba(244, 63, 94, 34)" if is_dark else "rgba(225, 29, 72, 24)"
        self.cp_title_lbl.setStyleSheet(
            f"{FONT_STYLE_BASE} color: {'#F4F4F5' if is_dark else PALETTE_BLACK}; background: transparent; border: none;"
        )
        self.opacity_val_lbl.setStyleSheet(
            f"{FONT_STYLE_BASE} color: {rose_accent}; background: {rose_pill_bg}; "
            f"border-radius: 5px; padding: 2px 7px;"
        )

        # Update slider styling
        groove_bg = "rgba(255, 255, 255, 34)" if is_dark else "rgba(24, 24, 27, 38)"
        handle_bg = "#18181B" if is_dark else "#FFFFFF"
        self.opacity_slider.setStyleSheet(f"""
            QSlider::groove:horizontal {{
                height: 5px;
                background: {groove_bg};
                border-radius: 2px;
            }}
            QSlider::sub-page:horizontal {{
                background: {rose_accent};
                border-radius: 2px;
            }}
            QSlider::handle:horizontal {{
                background: {handle_bg};
                border: 2px solid {rose_accent};
                width: 13px;
                height: 13px;
                margin: -4px 0;
                border-radius: 7px;
            }}
            QSlider::handle:horizontal:hover {{
                border: 2px solid {PALETTE_ORANGE_LIGHT if is_dark else PALETTE_ORANGE};
            }}
        """)

        # Update preset pill highlights
        for btn, p_val in self.preset_buttons:
            is_cur = (p_val == t)
            if is_cur:
                btn.setStyleSheet(f"""
                    QPushButton {{
                        {FONT_STYLE_BASE}
                        background-color: {PALETTE_ROSE};
                        color: #FFFFFF;
                        border: none;
                        border-radius: 5px;
                        padding: 3px 6px;
                    }}
                """)
            else:
                p_bg = "rgba(255, 255, 255, 18)" if is_dark else "rgba(24, 24, 27, 14)"
                p_fg = "#E4E4E7" if is_dark else PALETTE_BLACK
                p_hv = "rgba(244, 63, 94, 34)" if is_dark else "rgba(225, 29, 72, 24)"
                btn.setStyleSheet(f"""
                    QPushButton {{
                        {FONT_STYLE_BASE}
                        background-color: {p_bg};
                        color: {p_fg};
                        border: none;
                        border-radius: 5px;
                        padding: 3px 6px;
                    }}
                    QPushButton:hover {{
                        background-color: {p_hv};
                        color: {rose_accent};
                    }}
                """)

        if not is_dark:
            # 0% Transparency -> Pure White Solid Background (#FFFFFF)
            self.shadow_effect.setEnabled(True)
            self.card.setStyleSheet(f"""
                QWidget#mainCard {{
                    {FONT_STYLE_BASE}
                    background-color: #FFFFFF;
                    border: none;
                    border-radius: 12px;
                }}
            """)
            ctrl_bg = "#F4F4F5"
            ctrl_hover = "#E4E4E7"
            text_fg = PALETTE_BLACK
            cp_bg = "#FAFAFA"
            cp_border = "1px solid #E4E4E7"
            count_bg = PALETTE_BLACK
            count_fg = "#FFFFFF"
            count_border = "none"
            scroll_col = "rgba(24, 24, 27, 70)"
            combo_popup_bg = "#FAFAFA"
            combo_popup_border = "1px solid #D4D4D8"
            combo_popup_fg = PALETTE_BLACK
        else:
            # >0% Transparency -> Crystal-Clear Dark Black-Gray Glass (rgba(18, 20, 24, alpha))
            self.shadow_effect.setEnabled(False)
            card_alpha = max(13, int(round(255 * opacity_pct / 100.0)))
            edge_alpha = max(16, min(52, int(card_alpha * 0.22)))

            self.card.setStyleSheet(f"""
                QWidget#mainCard {{
                    {FONT_STYLE_BASE}
                    background-color: rgba(18, 20, 24, {card_alpha});
                    border: 1px solid rgba(255, 255, 255, {edge_alpha});
                    border-radius: 12px;
                }}
            """)
            sub_alpha = max(12, min(30, int(card_alpha * 0.14)))
            sub_hover = max(22, min(48, int(card_alpha * 0.24)))
            ctrl_bg = f"rgba(255, 255, 255, {sub_alpha})"
            ctrl_hover = f"rgba(255, 255, 255, {sub_hover})"
            text_fg = "#F4F4F5"
            cp_bg = f"rgba(255, 255, 255, {max(14, min(34, int(card_alpha * 0.16)))})"
            cp_border = f"1px solid rgba(255, 255, 255, {max(16, min(46, int(card_alpha * 0.20)))})"
            count_bg = f"rgba(255, 255, 255, {max(18, min(42, int(card_alpha * 0.18)))})"
            count_fg = "#F4F4F5"
            count_border = f"1px solid rgba(255, 255, 255, {max(16, min(44, int(card_alpha * 0.20)))})"
            scroll_col = "rgba(255, 255, 255, 58)"
            combo_popup_bg = "#181A1F"
            combo_popup_border = "1px solid rgba(255, 255, 255, 36)"
            combo_popup_fg = "#F4F4F5"

        self.setting_panel.setStyleSheet(f"""
            QFrame#settingPanel {{
                background-color: {cp_bg};
                border: {cp_border};
                border-radius: 8px;
            }}
        """)

        self.count_lbl.setStyleSheet(
            f"{FONT_STYLE_BASE} color: {count_fg}; background: {count_bg}; "
            f"border: {count_border}; border-radius: 5px; padding: 2px 8px;"
        )

        self.sort_combo.setStyleSheet(f"""
            QComboBox {{
                {FONT_STYLE_BASE}
                background-color: {ctrl_bg};
                color: {text_fg};
                border: none;
                border-radius: 6px;
                padding: 3px 9px;
                min-width: 142px;
            }}
            QComboBox:hover {{
                background-color: {ctrl_hover};
            }}
            QComboBox::drop-down {{
                border: none;
            }}
            QComboBox QAbstractItemView {{
                background-color: {combo_popup_bg};
                color: {combo_popup_fg};
                border: {combo_popup_border};
                selection-background-color: rgba(244, 63, 94, 42);
                selection-color: {rose_accent};
                outline: none;
            }}
        """)

        # Borderless search box with zero focus border highlight
        self.search_input.setStyleSheet(f"""
            QLineEdit {{
                {FONT_STYLE_BASE}
                background-color: {ctrl_bg};
                color: {text_fg};
                border: none;
                outline: none;
                border-radius: 7px;
                padding: 6px 10px;
            }}
            QLineEdit:focus {{
                background-color: {ctrl_hover};
                border: none;
                outline: none;
            }}
        """)

        self.list_widget.setStyleSheet(f"""
            QListWidget {{
                background-color: transparent;
                border: none;
                outline: none;
            }}
            QListWidget::item {{
                background-color: transparent;
                border: none;
                padding: 0px;
            }}
            QScrollBar:vertical {{
                width: 5px;
                background: transparent;
            }}
            QScrollBar::handle:vertical {{
                background: {scroll_col};
                border-radius: 2px;
                min-height: 24px;
            }}
            QScrollBar::add-line:vertical, QScrollBar::sub-line:vertical {{
                height: 0px;
            }}
        """)

        self.refresh_btn.setStyleSheet(f"""
            QPushButton {{
                {FONT_STYLE_BASE}
                background-color: {ctrl_bg};
                color: {text_fg};
                border: none;
                border-radius: 6px;
                padding: 5px 12px;
            }}
            QPushButton:hover {{
                background-color: {ctrl_hover};
                color: {rose_accent};
            }}
        """)

        act_bg = "rgba(251, 146, 60, 32)" if is_dark else "rgba(194, 65, 12, 26)"
        act_hv = "rgba(251, 146, 60, 52)" if is_dark else "rgba(194, 65, 12, 46)"
        act_fg = PALETTE_ORANGE_LIGHT if is_dark else PALETTE_ORANGE
        self.activate_selected_btn.setStyleSheet(f"""
            QPushButton {{
                {FONT_STYLE_BASE}
                background-color: {act_bg};
                color: {act_fg};
                border: none;
                border-radius: 6px;
                padding: 5px 14px;
            }}
            QPushButton:hover {{
                background-color: {act_hv};
            }}
        """)

        if self.is_confirming_close_all:
            self.apply_close_all_confirm_style()
        else:
            self.apply_close_all_normal_style()

        self._update_setting_btn_style()

        # Update all existing list rows immediately
        cur_row = self.list_widget.currentRow()
        for i in range(self.list_widget.count()):
            item = self.list_widget.item(i)
            widget = self.list_widget.itemWidget(item)
            if isinstance(widget, WindowRowWidget):
                widget.update_style(i == cur_row, t)

        if save:
            self.save_config_timer.start(220)

    # --- All-Edge Borderless Resize, Drag-to-Move & Activity Reset Event Filter ---
    def _detect_resize_edges(self, local_pos) -> str:
        x, y = local_pos.x(), local_pos.y()
        w, h = self.width(), self.height()
        m = self.RESIZE_MARGIN
        edges = ""
        if y <= m:
            edges += "T"
        elif y >= h - m:
            edges += "B"
        if x <= m:
            edges += "L"
        elif x >= w - m:
            edges += "R"
        return edges

    def _apply_edge_cursor(self, edges: str):
        if edges in ("TL", "BR"):
            self.setCursor(CURSOR_FDIAG)
        elif edges in ("TR", "BL"):
            self.setCursor(CURSOR_BDIAG)
        elif edges in ("L", "R"):
            self.setCursor(CURSOR_HOR)
        elif edges in ("T", "B"):
            self.setCursor(CURSOR_VER)
        else:
            self.unsetCursor()

    def eventFilter(self, obj, event):
        if not self.isVisible():
            return super().eventFilter(obj, event)

        ev_type = event.type()
        t_move = QtCore.QEvent.Type.MouseMove if hasattr(QtCore.QEvent, "Type") else QtCore.QEvent.MouseMove
        t_press = QtCore.QEvent.Type.MouseButtonPress if hasattr(QtCore.QEvent, "Type") else QtCore.QEvent.MouseButtonPress
        t_release = QtCore.QEvent.Type.MouseButtonRelease if hasattr(QtCore.QEvent, "Type") else QtCore.QEvent.MouseButtonRelease
        t_wheel = QtCore.QEvent.Type.Wheel if hasattr(QtCore.QEvent, "Type") else QtCore.QEvent.Wheel
        t_key = QtCore.QEvent.Type.KeyPress if hasattr(QtCore.QEvent, "Type") else QtCore.QEvent.KeyPress

        if ev_type in (t_move, t_press, t_release, t_wheel, t_key):
            if isinstance(obj, QWidget) and (obj is self or self.isAncestorOf(obj)):
                self.reset_inactivity_timer()

                if ev_type in (t_move, t_press, t_release):
                    gpos = event.globalPosition().toPoint() if hasattr(event, "globalPosition") else event.globalPos()
                    lpos = self.mapFromGlobal(gpos)

                    if ev_type == t_move:
                        if self._resize_edges and self._resize_start_geom is not None:
                            dx = gpos.x() - self._resize_start_global.x()
                            dy = gpos.y() - self._resize_start_global.y()
                            geom = QRect(self._resize_start_geom)
                            min_w, min_h = self.minimumWidth(), self.minimumHeight()

                            if "L" in self._resize_edges:
                                new_left = min(geom.right() - min_w + 1, geom.left() + dx)
                                geom.setLeft(new_left)
                            if "R" in self._resize_edges:
                                new_w = max(min_w, geom.width() + dx)
                                geom.setWidth(new_w)
                            if "T" in self._resize_edges:
                                new_top = min(geom.bottom() - min_h + 1, geom.top() + dy)
                                geom.setTop(new_top)
                            if "B" in self._resize_edges:
                                new_h = max(min_h, geom.height() + dy)
                                geom.setHeight(new_h)

                            self.setGeometry(geom)
                            return True

                        if self._is_dragging and self._drag_offset is not None:
                            self.move(gpos - self._drag_offset)
                            return True

                        edges = self._detect_resize_edges(lpos)
                        self._apply_edge_cursor(edges)

                    elif ev_type == t_press and event.button() == MOUSE_LEFT:
                        edges = self._detect_resize_edges(lpos)
                        if edges:
                            self._resize_edges = edges
                            self._resize_start_global = gpos
                            self._resize_start_geom = QRect(self.geometry())
                            return True

                        child = self.childAt(lpos)
                        if not isinstance(child, (QPushButton, QComboBox, QLineEdit, QSlider)) and not self.list_widget.isAncestorOf(child):
                            self._is_dragging = True
                            self._drag_offset = gpos - self.frameGeometry().topLeft()
                            return True

                    elif ev_type == t_release and event.button() == MOUSE_LEFT:
                        if self._resize_edges:
                            self._resize_edges = ""
                            self._resize_start_global = None
                            self._resize_start_geom = None
                            return True
                        if self._is_dragging:
                            self._is_dragging = False
                            self._drag_offset = None
                            return True

        return super().eventFilter(obj, event)

    def apply_close_all_normal_style(self):
        is_dark = (self.transparency > 0)
        bg = "rgba(244, 63, 94, 32)" if is_dark else "rgba(225, 29, 72, 24)"
        hv = "rgba(244, 63, 94, 52)" if is_dark else "rgba(225, 29, 72, 44)"
        fg = PALETTE_ROSE_LIGHT if is_dark else PALETTE_ROSE
        self.close_all_btn.setText("Close All")
        self.close_all_btn.setStyleSheet(f"""
            QPushButton {{
                {FONT_STYLE_BASE}
                background-color: {bg};
                color: {fg};
                border: none;
                border-radius: 6px;
                padding: 5px 12px;
            }}
            QPushButton:hover {{
                background-color: {hv};
            }}
        """)

    def apply_close_all_confirm_style(self):
        self.close_all_btn.setText("Confirm Close All?")
        self.close_all_btn.setStyleSheet(f"""
            QPushButton {{
                {FONT_STYLE_BASE}
                background-color: {PALETTE_ROSE};
                color: #FFFFFF;
                border: none;
                border-radius: 6px;
                padding: 5px 12px;
            }}
            QPushButton:hover {{
                background-color: {PALETTE_ROSE_DEEP};
            }}
        """)

    def reset_close_all_confirm(self):
        self.is_confirming_close_all = False
        self.apply_close_all_normal_style()

    def schedule_multi_stage_refresh(self):
        for delay_ms in (180, 480, 950):
            QTimer.singleShot(delay_ms, lambda: self.refresh_windows(reposition=False))

    def show_at(self, x: int, y: int):
        if x == 0 and y == 0:
            pt = wintypes.POINT()
            if user32.GetCursorPos(ctypes.byref(pt)):
                x, y = pt.x, pt.y
        self.anchor_x = x
        self.anchor_y = y
        self.selected_hwnd = 0
        self.search_input.clear()
        self.reset_close_all_confirm()

        if not self.has_initialized_size:
            self.resize(DEFAULT_PANEL_WIDTH, DEFAULT_PANEL_HEIGHT)
            self.has_initialized_size = True

        self.refresh_windows(reposition=True)

        self._prev_mouse_down = bool(
            (user32.GetAsyncKeyState(0x01) & 0x8000)
            or (user32.GetAsyncKeyState(0x02) & 0x8000)
            or (user32.GetAsyncKeyState(0x04) & 0x8000)
        )

        self.show()
        self.raise_()
        self.activateWindow()
        self.search_input.setFocus()

        self.reset_inactivity_timer()
        self.outside_click_timer.start()

    def refresh_windows(self, reposition: bool = False):
        self.reset_inactivity_timer()
        my_hwnd = int(self.winId()) if self.winId() else 0
        wins, mon_rect, work_rect = get_monitor_windows(self.anchor_x, self.anchor_y, exclude_hwnd=my_hwnd)
        self.all_windows = wins

        kw = self.search_input.text().strip().lower()
        if kw and len(wins) > 0:
            has_match = any(
                kw in it["title"].lower() or kw in it["proc_name"].lower() or kw in it["proc_display"].lower()
                for it in wins
            )
            if not has_match:
                self.search_input.blockSignals(True)
                self.search_input.clear()
                self.search_input.blockSignals(False)

        self.render_list()

        if reposition:
            wL, wT, wR, wB = work_rect
            avail_w = max(360, wR - wL - 24)
            avail_h = max(280, wB - wT - 24)
            panel_w = min(self.width(), avail_w)
            panel_h = min(self.height(), avail_h)
            if panel_w != self.width() or panel_h != self.height():
                self.resize(panel_w, panel_h)

            pos_x = max(wL + 12, min(self.anchor_x - panel_w // 2, wR - panel_w - 12))
            pos_y = max(wT + 12, min(self.anchor_y - 40, wB - panel_h - 12))
            self.move(pos_x, pos_y)

    def on_sort_mode_changed(self):
        mode = normalize_sort_mode(self.sort_combo.currentData())
        self.sort_mode = mode
        save_sort_mode_config(mode)
        self.render_list()

    def sort_windows(self, items: list) -> list:
        mode = normalize_sort_mode(self.sort_combo.currentData())
        if mode == "left_to_right":
            # 1. Left-to-right, then top-to-bottom (20px tolerance prevents DWM shadow border jitter)
            return sorted(
                items,
                key=lambda it: (round(it["rect"][0] / 20), round(it["rect"][1] / 20), it["z_order"]),
            )
        elif mode == "app_group":
            # 3. Group identical applications together (groups & items ordered by most recent usage)
            app_min_z = {}
            for it in items:
                key = (it["proc_display"].lower(), it["proc_name"].lower())
                if key not in app_min_z or it["z_order"] < app_min_z[key]:
                    app_min_z[key] = it["z_order"]
            return sorted(
                items,
                key=lambda it: (
                    app_min_z[(it["proc_display"].lower(), it["proc_name"].lower())],
                    it["proc_display"].lower(),
                    it["proc_name"].lower(),
                    it["z_order"],
                ),
            )
        else:
            # 2. Default (recent): Most recently used window order (Z-Order)
            return sorted(items, key=lambda it: it["z_order"])

    def render_list(self):
        self.reset_inactivity_timer()
        prev_hwnd = self.selected_hwnd
        if not prev_hwnd:
            cur_item = self.list_widget.currentItem()
            if cur_item:
                prev_hwnd = cur_item.data(Qt.ItemDataRole.UserRole if hasattr(Qt, "ItemDataRole") else Qt.UserRole) or 0

        kw = self.search_input.text().strip().lower()
        filtered = []
        for it in self.all_windows:
            if kw:
                if kw not in it["title"].lower() and kw not in it["proc_name"].lower() and kw not in it["proc_display"].lower():
                    continue
            filtered.append(it)

        sorted_items = self.sort_windows(filtered)
        self.list_widget.clear()

        target_row = 0
        for idx, info in enumerate(sorted_items):
            ico = get_window_icon(info["hwnd"], info["proc_path"])
            row_widget = WindowRowWidget(idx + 1, info, ico, self.transparency, self.list_widget)
            row_widget.activate_clicked.connect(self.activate_window_keep_open)
            row_widget.close_clicked.connect(self.close_single_window)

            item = QListWidgetItem(self.list_widget)
            item.setSizeHint(QSize(0, 40))
            item.setData(Qt.ItemDataRole.UserRole if hasattr(Qt, "ItemDataRole") else Qt.UserRole, info["hwnd"])
            self.list_widget.addItem(item)
            self.list_widget.setItemWidget(item, row_widget)

            if prev_hwnd and info["hwnd"] == prev_hwnd:
                target_row = idx
            elif not prev_hwnd and info["is_screen_top"]:
                target_row = idx

        total_all = len(self.all_windows)
        if kw and len(sorted_items) != total_all:
            self.count_lbl.setText(f"{len(sorted_items)}/{total_all} win")
        else:
            self.count_lbl.setText(f"{total_all} win")

        if len(sorted_items) > 0:
            self.list_widget.setCurrentRow(target_row)
            cur = self.list_widget.item(target_row)
            if cur:
                self.selected_hwnd = cur.data(Qt.ItemDataRole.UserRole if hasattr(Qt, "ItemDataRole") else Qt.UserRole) or 0
        else:
            self.selected_hwnd = 0

    def on_row_selected(self, row: int):
        self.reset_inactivity_timer()
        for i in range(self.list_widget.count()):
            item = self.list_widget.item(i)
            widget = self.list_widget.itemWidget(item)
            if isinstance(widget, WindowRowWidget):
                widget.update_style(i == row, self.transparency)

    def on_item_clicked(self, item: QListWidgetItem):
        self.reset_inactivity_timer()
        hwnd = item.data(Qt.ItemDataRole.UserRole if hasattr(Qt, "ItemDataRole") else Qt.UserRole) or 0
        if not hwnd:
            return
        if hwnd == self.selected_hwnd:
            self.activate_window_and_hide(hwnd)
        else:
            self.selected_hwnd = hwnd

    def on_item_double_clicked(self, item: QListWidgetItem):
        hwnd = item.data(Qt.ItemDataRole.UserRole if hasattr(Qt, "ItemDataRole") else Qt.UserRole) or 0
        if hwnd:
            self.activate_window_and_hide(hwnd)

    def activate_window_and_hide(self, hwnd: int):
        if hwnd:
            self.hide()
            activate_window_force(hwnd)

    def activate_window_keep_open(self, hwnd: int):
        """
        Activate target window in foreground while keeping this panel visible and topmost.
        """
        if not hwnd:
            return
        self.reset_inactivity_timer()
        self.selected_hwnd = hwnd
        self._keep_open_guard_until = time.monotonic() + 0.65

        activate_window_force(hwnd)

        def _reassert_topmost():
            if not self.isVisible():
                self.show()
            my_hwnd = int(self.winId()) if self.winId() else 0
            if my_hwnd:
                # HWND_TOPMOST (-1), SWP_NOSIZE | SWP_NOMOVE | SWP_NOACTIVATE | SWP_SHOWWINDOW = 0x0053
                user32.SetWindowPos(my_hwnd, -1, 0, 0, 0, 0, 0x0053)
            self.raise_()
            self.refresh_windows(reposition=False)

        QTimer.singleShot(60, _reassert_topmost)
        QTimer.singleShot(200, _reassert_topmost)

    def activate_current_selected_keep_open(self):
        cur = self.list_widget.currentItem()
        if cur:
            hwnd = cur.data(Qt.ItemDataRole.UserRole if hasattr(Qt, "ItemDataRole") else Qt.UserRole) or 0
            if hwnd:
                self.activate_window_keep_open(hwnd)

    def close_single_window(self, hwnd: int):
        self.reset_inactivity_timer()
        close_window_safe(hwnd)
        self.schedule_multi_stage_refresh()

    def close_same_app_windows(self, proc_name: str, proc_path: str, proc_display: str):
        self.reset_inactivity_timer()
        target_proc = proc_name.lower()
        target_path = proc_path.lower() if proc_path else ""
        targets = []
        for it in self.all_windows:
            same_proc = (it["proc_name"].lower() == target_proc)
            same_path = (target_path != "" and it["proc_path"].lower() == target_path)
            if same_proc or same_path:
                targets.append(it["hwnd"])

        for h in targets:
            close_window_safe(h)

        send_toast_notification(f"Closed {len(targets)} {proc_display} windows", 1500)
        self.schedule_multi_stage_refresh()

    def on_close_all_clicked(self):
        self.reset_inactivity_timer()
        if not self.all_windows:
            return
        if not self.is_confirming_close_all:
            self.is_confirming_close_all = True
            self.apply_close_all_confirm_style()
            self.confirm_reset_timer.start(3500)
            return

        self.confirm_reset_timer.stop()
        self.reset_close_all_confirm()
        total = len(self.all_windows)
        for it in self.all_windows:
            close_window_safe(it["hwnd"])
        send_toast_notification(f"Closed all {total} windows on display", 1600)
        self.schedule_multi_stage_refresh()

    def on_context_menu(self, pos):
        self.reset_inactivity_timer()
        item = self.list_widget.itemAt(pos)
        if not item:
            return
        widget = self.list_widget.itemWidget(item)
        if not isinstance(widget, WindowRowWidget):
            return

        info = widget.info
        hwnd = info["hwnd"]
        proc_name = info["proc_name"]
        proc_path = info["proc_path"]
        proc_display = info["proc_display"]
        same_count = sum(1 for it in self.all_windows if it["proc_name"].lower() == proc_name.lower())

        is_dark = (self.transparency > 0)
        menu_bg = "#181A1F" if is_dark else "#FAFAFA"
        menu_bd = "1px solid rgba(255, 255, 255, 36)" if is_dark else "1px solid #D4D4D8"
        menu_fg = "#F4F4F5" if is_dark else PALETTE_BLACK
        menu_sel_bg = "rgba(244, 63, 94, 42)" if is_dark else "rgba(225, 29, 72, 26)"
        menu_sel_fg = PALETTE_ROSE_LIGHT if is_dark else PALETTE_ROSE

        self.is_context_menu_open = True
        menu = QMenu(self)
        menu.setFont(make_ui_font(9, bold=False))
        menu.setStyleSheet(f"""
            QMenu {{
                {FONT_STYLE_BASE}
                background-color: {menu_bg};
                border: {menu_bd};
                border-radius: 8px;
                padding: 4px;
            }}
            QMenu::item {{
                padding: 6px 18px;
                border-radius: 5px;
                color: {menu_fg};
            }}
            QMenu::item:selected {{
                background-color: {menu_sel_bg};
                color: {menu_sel_fg};
            }}
        """)

        act_activate = menu.addAction("Activate Window")
        act_close = menu.addAction("Close Window")
        act_close_same = menu.addAction(f"Close All {proc_display} ({same_count})")
        menu.addSeparator()
        act_min = menu.addAction("Minimize Window")
        act_max = menu.addAction("Maximize / Restore")
        menu.addSeparator()
        act_setting = menu.addAction("Setting (\u900f\u660e\u5ea6\u8c03\u8282)")

        chosen = menu.exec(self.list_widget.mapToGlobal(pos))
        self.is_context_menu_open = False
        self.reset_inactivity_timer()

        if chosen == act_activate:
            self.activate_window_keep_open(hwnd)
        elif chosen == act_close:
            self.close_single_window(hwnd)
        elif chosen == act_close_same:
            self.close_same_app_windows(proc_name, proc_path, proc_display)
        elif chosen == act_min:
            user32.ShowWindow(hwnd, 6)
            self.schedule_multi_stage_refresh()
        elif chosen == act_max:
            if user32.IsZoomed(hwnd):
                user32.ShowWindow(hwnd, 9)
            else:
                user32.ShowWindow(hwnd, 3)
            self.schedule_multi_stage_refresh()
        elif chosen == act_setting:
            self.open_with_setting_panel()

    def keyPressEvent(self, event):
        self.reset_inactivity_timer()
        key = event.key()
        if key == KEY_ESC:
            self.hide()
            return
        if key in (KEY_RETURN, KEY_ENTER):
            cur = self.list_widget.currentItem()
            if cur:
                hwnd = cur.data(Qt.ItemDataRole.UserRole if hasattr(Qt, "ItemDataRole") else Qt.UserRole) or 0
                if hwnd:
                    self.activate_window_and_hide(hwnd)
            return
        if key == KEY_DELETE:
            cur = self.list_widget.currentItem()
            if cur:
                hwnd = cur.data(Qt.ItemDataRole.UserRole if hasattr(Qt, "ItemDataRole") else Qt.UserRole)
                if hwnd:
                    self.close_single_window(hwnd)
            return
        super().keyPressEvent(event)

    def changeEvent(self, event):
        ev_type = event.type()
        act_change = QtCore.QEvent.Type.ActivationChange if hasattr(QtCore.QEvent, "Type") else QtCore.QEvent.ActivationChange
        if ev_type == act_change:
            if time.monotonic() < self._keep_open_guard_until:
                return
            if not self.isActiveWindow() and not self.is_context_menu_open:
                self.hide()
        super().changeEvent(event)


# ------------------------------------------------------------------------------
# 6. System Tray Controller (Left-Click Show List, Setting, Test Toast, Reload, Exit)
# ------------------------------------------------------------------------------
class WindowListTrayController:
    def __init__(self, app: QApplication, popup: MonitorWindowListPopup):
        self.app = app
        self.popup = popup
        self.tray = QSystemTrayIcon(resolve_tray_icon(), self.app)
        self.tray.setToolTip("Raymond Window List Manager (Click to Open)")

        self.menu = QMenu()
        self.menu.setFont(make_ui_font(9, bold=False))
        self.menu.setStyleSheet(f"""
            QMenu {{
                {FONT_STYLE_BASE}
                background-color: #181A1F;
                border: 1px solid rgba(255, 255, 255, 36);
                border-radius: 8px;
                padding: 4px;
            }}
            QMenu::item {{
                padding: 6px 18px;
                border-radius: 5px;
                color: #F4F4F5;
            }}
            QMenu::item:selected {{
                background-color: rgba(244, 63, 94, 42);
                color: {PALETTE_ROSE_LIGHT};
            }}
        """)

        act_open = self.menu.addAction("Open Window List")
        act_setting = self.menu.addAction("Setting (Opacity)")
        act_test_toast = self.menu.addAction("Test Toast Notification")
        self.menu.addSeparator()
        act_reload = self.menu.addAction("Reload Service")
        act_exit = self.menu.addAction("Exit Service")

        act_open.triggered.connect(self.open_at_cursor)
        act_setting.triggered.connect(self.open_setting_panel)
        act_test_toast.triggered.connect(self.test_notification)
        act_reload.triggered.connect(self.reload_service)
        act_exit.triggered.connect(self.exit_service)

        self.tray.setContextMenu(self.menu)
        self.tray.activated.connect(self.on_tray_activated)
        self.tray.show()

    def open_at_cursor(self):
        pt = wintypes.POINT()
        if user32.GetCursorPos(ctypes.byref(pt)):
            self.popup.show_at(pt.x, pt.y)
        else:
            pos = QCursor.pos()
            self.popup.show_at(pos.x(), pos.y())

    def open_setting_panel(self):
        self.popup.open_with_setting_panel()

    def on_tray_activated(self, reason):
        if reason == TRAY_TRIGGER:
            self.open_at_cursor()

    def test_notification(self):
        send_toast_notification("Window List Service (Port 15058) is running.", 2000, "info", ensure_server=True)

    def reload_service(self):
        cleanup_mutex()
        pyw = sys.executable
        if pyw.lower().endswith("python.exe"):
            cand = Path(pyw).with_name("pythonw.exe")
            if cand.exists():
                pyw = str(cand)
        creation_flags = getattr(subprocess, "CREATE_NO_WINDOW", 0x08000000)
        subprocess.Popen([pyw, str(Path(__file__).resolve())], cwd=str(SCRIPT_DIR), creationflags=creation_flags)
        self.tray.hide()
        self.app.quit()

    def exit_service(self):
        self.tray.hide()
        cleanup_mutex()
        self.app.quit()


# ------------------------------------------------------------------------------
# 7. Local HTTP Control Server (127.0.0.1:15058)
# ------------------------------------------------------------------------------
class RequestHandler(BaseHTTPRequestHandler):
    def log_message(self, format, *args):
        pass

    def _send_ok(self, body: str = "OK"):
        data = body.encode("utf-8")
        self.send_response(200)
        self.send_header("Content-Type", "text/plain; charset=utf-8")
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)

    def do_GET(self):
        if self.path == "/ping":
            self._send_ok("OK")
        elif self.path == "/show":
            g_bridge.show_signal.emit(0, 0)
            self._send_ok("OK")
        elif self.path in ("/control", "/setting"):
            g_bridge.show_control_signal.emit()
            self._send_ok("OK")
        else:
            self._send_ok("READY")

    def do_POST(self):
        content_len = int(self.headers.get("Content-Length", 0))
        raw = self.rfile.read(content_len).decode("utf-8", errors="ignore") if content_len > 0 else "{}"
        if self.path == "/show":
            try:
                payload = json.loads(raw)
                mx = int(payload.get("x", 0))
                my = int(payload.get("y", 0))
            except Exception:
                mx, my = 0, 0
            g_bridge.show_signal.emit(mx, my)
            self._send_ok("OK")
        elif self.path in ("/control", "/setting"):
            g_bridge.show_control_signal.emit()
            self._send_ok("OK")
        else:
            self._send_ok("OK")


def run_http_server():
    server = HTTPServer(("127.0.0.1", PORT), RequestHandler)
    server.serve_forever()


def main():
    app = QApplication(sys.argv)
    app.setQuitOnLastWindowClosed(False)
    app.setWindowIcon(resolve_tray_icon())

    popup = MonitorWindowListPopup()
    g_bridge.show_signal.connect(popup.show_at)
    g_bridge.show_control_signal.connect(popup.open_with_setting_panel)

    tray_ctrl = WindowListTrayController(app, popup)

    t = threading.Thread(target=run_http_server, daemon=True)
    t.start()

    sys.exit(app.exec())


if __name__ == "__main__":
    main()
````

---

### 32. `Z-Modules\icon_layout\icon_layout.py`

* **文件名**：`icon_layout.py`
* **相对路径**：`Z-Modules\icon_layout\icon_layout.py`
* **绝对路径**：`C:\Users\raymond\Desktop\Hotkey-R\Z-Modules\icon_layout\icon_layout.py`
* **文件类型**：Python 脚本 (`.py`)
* **代码行数**：1386 行

````python
# -*- coding: utf-8 -*-
"""
Visual Radial Cluster Layout Designer for Hotkey-R Project
Target Path: C:/Users/raymond/Desktop/Hotkey-R/icon_layout.py
Companion Style: Z-Modules/window_list_server.py (Frameless Glass / Pure White Dual Theme, Rose & Orange Accents)
"""

import os
import re
import sys
import json
import math
import time
import subprocess
import threading
import urllib.request
from pathlib import Path

import ctypes
from ctypes import wintypes

# ------------------------------------------------------------------------------
# 1. Constants, Palette & Single Instance Guard
# ------------------------------------------------------------------------------
NOTIFICATION_PORT = 15057
DEFAULT_WINDOW_WIDTH = 1340
DEFAULT_WINDOW_HEIGHT = 860
DEFAULT_TRANSPARENCY = 0       # 0% = pure white opaque (#FFFFFF), 1%~95% = dark black-gray translucent
AHK_CANVAS_W = 640             # Matches RadialCluster.ahk canvasW
AHK_CANVAS_H = 460             # Matches RadialCluster.ahk canvasH
AHK_ORIGIN_X = 320             # Matches RadialCluster.ahk originX
AHK_ORIGIN_Y = 230             # Matches RadialCluster.ahk originY
AHK_DEADZONE_R = 90            # Center deadzone radius (px)

SCRIPT_DIR = Path(__file__).resolve().parent
CONFIG_FILE = SCRIPT_DIR / "icon_layout_config.json"
MUTEX_NAME = "Local\\Raymond_IconLayoutDesigner_Mutex"
WINDOW_TITLE = "Raymond Radial Cluster Layout Designer"

# Unified Accent Palette (Synced with window_list_server.py)
FONT_STYLE_BASE = 'font-family: "Consolas", "Microsoft YaHei UI", monospace;'
PALETTE_BLACK = "#18181B"
PALETTE_BLACK_SUB = "#52525B"
PALETTE_ROSE = "#E11D48"
PALETTE_ROSE_LIGHT = "#FB7185"
PALETTE_ROSE_DEEP = "#BE123C"
PALETTE_ORANGE = "#C2410C"
PALETTE_ORANGE_LIGHT = "#FB923C"
PALETTE_ORANGE_DEEP = "#9A3412"

IMAGE_MODE_IDS = {"prompt", "gemini", "google_lens", "snipaste_paste", "wechat"}

# Human-friendly display names for all 45 RadialCluster items
FRIENDLY_LABELS = {
    "prompt": "Gemini Prompt",
    "snipaste_paste": "Snipaste 贴图(直达)",
    "gemini": "Gemini 上传",
    "quick-all": "聚合全网搜索",
    "pixpin": "PixPin 截图",
    "snipaste": "Snipaste 截图/贴图",
    "ocr": "PowerToys OCR",
    "excerpt": "MarkText 摘抄",
    "ai": "AI 意图翻译顾问",
    "douyin": "抖音搜索",
    "tiktok": "TikTok 搜索",
    "x": "X (Twitter)",
    "reddit": "Reddit 搜索",
    "zhihu": "知乎搜索",
    "bilibili": "Bilibili 搜索",
    "youtube": "YouTube 搜索",
    "github": "GitHub 仓库搜索",
    "google": "Google 搜索",
    "google_image": "Google 图片搜索",
    "google_lens": "Google Lens",
    "edge": "Edge 搜索",
    "firefox": "Firefox 搜索",
    "shopping": "电商比价 (淘/闲/京)",
    "translate": "DeepSeek 翻译",
    "english_dict": "纯英英词典",
    "original": "生词本原句保存",
    "youglish": "YouGlish 发音",
    "kokoro_tts": "Kokoro TTS 朗读",
    "chat_tts": "ChatTTS 朗读",
    "everything": "Everything 搜索",
    "anytxt": "AnyTXT 全文搜索",
    "windows_list": "屏幕窗口列表",
    "copy": "快速复制",
    "paste": "快速粘贴",
    "backspace": "退格删除",
    "undo": "撤销 / 重做",
    "copyq": "CopyQ 剪贴板历史",
    "wetype": "微信输入法",
    "wechat": "微信 (Ctrl+Alt+W)",
    "pause": "脚本暂停控制",
    "pin_window": "窗口固定置顶",
    "maximize_win": "窗口最大化",
    "show_desktop": "显示桌面",
    "padlock": "固定圆盘",
    "openai": "ChatGPT 上传",
    "xiaohongshu": "小红书搜索",
    "prompt_manager": "提示词库",
    "tile_1": "分屏 1 (全屏)",
    "tile_2": "分屏 2 (二分屏)",
    "tile_3": "分屏 3 (三分屏)",
    "tile_4": "分屏 4 (四分屏)",
    "tile_5": "分屏 5 (1/3 宽五叠)",
    "vscode": "VS Code 打开目录",
}

if os.name == "nt":
    kernel32 = ctypes.WinDLL("kernel32", use_last_error=True)
    user32 = ctypes.WinDLL("user32", use_last_error=True)

    kernel32.CreateMutexW.argtypes = [wintypes.LPVOID, wintypes.BOOL, wintypes.LPCWSTR]
    kernel32.CreateMutexW.restype = wintypes.HANDLE
    user32.FindWindowW.argtypes = [wintypes.LPCWSTR, wintypes.LPCWSTR]
    user32.FindWindowW.restype = wintypes.HWND
    user32.ShowWindow.argtypes = [wintypes.HWND, ctypes.c_int]
    user32.ShowWindow.restype = wintypes.BOOL
    user32.SetForegroundWindow.argtypes = [wintypes.HWND]
    user32.SetForegroundWindow.restype = wintypes.BOOL
    user32.IsIconic.argtypes = [wintypes.HWND]
    user32.IsIconic.restype = wintypes.BOOL
else:
    kernel32 = None
    user32 = None

g_mutex = None


def enforce_single_instance():
    global g_mutex
    if os.name != "nt" or kernel32 is None:
        return
    g_mutex = kernel32.CreateMutexW(None, True, MUTEX_NAME)
    if ctypes.get_last_error() == 183:  # ERROR_ALREADY_EXISTS
        hwnd = user32.FindWindowW(None, WINDOW_TITLE)
        if hwnd:
            if user32.IsIconic(hwnd):
                user32.ShowWindow(hwnd, 9)
            user32.SetForegroundWindow(hwnd)
        sys.exit(0)


# ------------------------------------------------------------------------------
# 2. Qt Adaptive Import (PySide6 / PyQt6 / PyQt5)
# ------------------------------------------------------------------------------
try:
    from PySide6 import QtCore, QtGui, QtWidgets
    from PySide6.QtCore import Qt, QTimer, Signal, QSize, QRectF, QRect, QPointF
    from PySide6.QtWidgets import (
        QApplication, QWidget, QVBoxLayout, QHBoxLayout, QLabel,
        QPushButton, QListWidget, QListWidgetItem, QGraphicsDropShadowEffect,
        QLineEdit, QAbstractItemView, QSlider, QFrame, QSpinBox, QFileDialog
    )
    from PySide6.QtGui import (
        QIcon, QFont, QColor, QPixmap, QPainter, QBrush, QPen
    )
except ImportError:
    try:
        from PyQt6 import QtCore, QtGui, QtWidgets
        from PyQt6.QtCore import Qt, QTimer, pyqtSignal as Signal, QSize, QRectF, QRect, QPointF
        from PyQt6.QtWidgets import (
            QApplication, QWidget, QVBoxLayout, QHBoxLayout, QLabel,
            QPushButton, QListWidget, QListWidgetItem, QGraphicsDropShadowEffect,
            QLineEdit, QAbstractItemView, QSlider, QFrame, QSpinBox, QFileDialog
        )
        from PyQt6.QtGui import (
            QIcon, QFont, QColor, QPixmap, QPainter, QBrush, QPen
        )
    except ImportError:
        from PyQt5 import QtCore, QtGui, QtWidgets
        from PyQt5.QtCore import Qt, QTimer, pyqtSignal as Signal, QSize, QRectF, QRect, QPointF
        from PyQt5.QtWidgets import (
            QApplication, QWidget, QVBoxLayout, QHBoxLayout, QLabel,
            QPushButton, QListWidget, QListWidgetItem, QGraphicsDropShadowEffect,
            QLineEdit, QAbstractItemView, QSlider, QFrame, QSpinBox, QFileDialog
        )
        from PyQt5.QtGui import (
            QIcon, QFont, QColor, QPixmap, QPainter, QBrush, QPen
        )

if hasattr(Qt, "WindowType"):
    FLAG_FRAMELESS = Qt.WindowType.FramelessWindowHint
    WA_TRANSLUCENT = Qt.WidgetAttribute.WA_TranslucentBackground
    WA_STYLED_BG = Qt.WidgetAttribute.WA_StyledBackground
    KEY_ESC = Qt.Key.Key_Escape
    KEY_SPACE = Qt.Key.Key_Space
    KEY_UP = Qt.Key.Key_Up
    KEY_DOWN = Qt.Key.Key_Down
    KEY_LEFT = Qt.Key.Key_Left
    KEY_RIGHT = Qt.Key.Key_Right
    KEY_PLUS = Qt.Key.Key_Plus
    KEY_EQUAL = Qt.Key.Key_Equal
    KEY_MINUS = Qt.Key.Key_Minus
    KEY_Z = Qt.Key.Key_Z
    KEY_Y = Qt.Key.Key_Y
    KEY_S = Qt.Key.Key_S
    KEY_A = Qt.Key.Key_A
    MOD_CTRL = Qt.KeyboardModifier.ControlModifier
    MOD_SHIFT = Qt.KeyboardModifier.ShiftModifier
    MOUSE_LEFT = Qt.MouseButton.LeftButton
    MOUSE_MID = Qt.MouseButton.MiddleButton
    SCROLL_PER_PIXEL = QAbstractItemView.ScrollMode.ScrollPerPixel
    SCROLL_OFF = Qt.ScrollBarPolicy.ScrollBarAlwaysOff
    ALIGN_CENTER = Qt.AlignmentFlag.AlignCenter
    ALIGN_RIGHT = Qt.AlignmentFlag.AlignRight
    ALIGN_VCENTER = Qt.AlignmentFlag.AlignVCenter
    ORIENT_H = Qt.Orientation.Horizontal
    PEN_DASH = Qt.PenStyle.DashLine
    PEN_DOT = Qt.PenStyle.DotLine
    PEN_SOLID = Qt.PenStyle.SolidLine
    NO_BRUSH = Qt.BrushStyle.NoBrush
    ANTIALIAS = QPainter.RenderHint.Antialiasing
    SMOOTH_PIXMAP = QPainter.RenderHint.SmoothPixmapTransform
    TRANSFORM_SMOOTH = Qt.TransformationMode.SmoothTransformation
    ASPECT_KEEP = Qt.AspectRatioMode.KeepAspectRatio
    ASPECT_IGNORE = Qt.AspectRatioMode.IgnoreAspectRatio
    CURSOR_POINTER = Qt.CursorShape.PointingHandCursor
    CURSOR_SIZEALL = Qt.CursorShape.SizeAllCursor
    CURSOR_OPENHAND = Qt.CursorShape.OpenHandCursor
    CURSOR_CLOSEDHAND = Qt.CursorShape.ClosedHandCursor
    CURSOR_HOR = Qt.CursorShape.SizeHorCursor
    CURSOR_VER = Qt.CursorShape.SizeVerCursor
    CURSOR_FDIAG = Qt.CursorShape.SizeFDiagCursor
    CURSOR_BDIAG = Qt.CursorShape.SizeBDiagCursor
else:
    FLAG_FRAMELESS = Qt.FramelessWindowHint
    WA_TRANSLUCENT = Qt.WA_TranslucentBackground
    WA_STYLED_BG = Qt.WA_StyledBackground
    KEY_ESC = Qt.Key_Escape
    KEY_SPACE = Qt.Key_Space
    KEY_UP = Qt.Key_Up
    KEY_DOWN = Qt.Key_Down
    KEY_LEFT = Qt.Key_Left
    KEY_RIGHT = Qt.Key_Right
    KEY_PLUS = Qt.Key_Plus
    KEY_EQUAL = Qt.Key_Equal
    KEY_MINUS = Qt.Key_Minus
    KEY_Z = Qt.Key_Z
    KEY_Y = Qt.Key_Y
    KEY_S = Qt.Key_S
    KEY_A = Qt.Key_A
    MOD_CTRL = Qt.ControlModifier
    MOD_SHIFT = Qt.ShiftModifier
    MOUSE_LEFT = Qt.LeftButton
    MOUSE_MID = Qt.MiddleButton
    SCROLL_PER_PIXEL = QAbstractItemView.ScrollPerPixel
    SCROLL_OFF = Qt.ScrollBarAlwaysOff
    ALIGN_CENTER = Qt.AlignCenter
    ALIGN_RIGHT = Qt.AlignRight
    ALIGN_VCENTER = Qt.AlignVCenter
    ORIENT_H = Qt.Horizontal
    PEN_DASH = Qt.DashLine
    PEN_DOT = Qt.DotLine
    PEN_SOLID = Qt.SolidLine
    NO_BRUSH = Qt.NoBrush
    ANTIALIAS = QPainter.Antialiasing
    SMOOTH_PIXMAP = QPainter.SmoothPixmapTransform
    TRANSFORM_SMOOTH = Qt.SmoothTransformation
    ASPECT_KEEP = Qt.KeepAspectRatio
    ASPECT_IGNORE = Qt.IgnoreAspectRatio
    CURSOR_POINTER = Qt.CursorShape.PointingHandCursor
    CURSOR_SIZEALL = Qt.SizeAllCursor
    CURSOR_OPENHAND = Qt.OpenHandCursor
    CURSOR_CLOSEDHAND = Qt.ClosedHandCursor
    CURSOR_HOR = Qt.SizeHorCursor
    CURSOR_VER = Qt.SizeVerCursor
    CURSOR_FDIAG = Qt.SizeFDiagCursor
    CURSOR_BDIAG = Qt.SizeBDiagCursor


def make_ui_font(pt_size: float, bold: bool = False) -> QFont:
    f = QFont()
    f.setFamilies(["Consolas", "Microsoft YaHei UI"])
    f.setPointSizeF(pt_size)
    if bold:
        f.setBold(True)
    return f


def clamp_transparency(val: int) -> int:
    try:
        v = int(val)
    except Exception:
        v = DEFAULT_TRANSPARENCY
    return max(0, min(95, v))


def load_ui_config() -> dict:
    defaults = {
        "transparency": DEFAULT_TRANSPARENCY,
        "lock_aspect": True,
        "auto_save": True,
        "auto_reload_ahk": True,
        "show_polar_grid": True,
        "snap_guides": True,
    }
    if CONFIG_FILE.exists():
        try:
            data = json.loads(CONFIG_FILE.read_text(encoding="utf-8"))
            if isinstance(data, dict):
                defaults.update(data)
        except Exception:
            pass
    defaults["transparency"] = clamp_transparency(defaults.get("transparency", DEFAULT_TRANSPARENCY))
    return defaults


def save_ui_config(cfg: dict):
    try:
        CONFIG_FILE.write_text(json.dumps(cfg, indent=2, ensure_ascii=False), encoding="utf-8")
    except Exception:
        pass


# ------------------------------------------------------------------------------
# 3. Companion Notification Service (127.0.0.1:15057 - Non-Blocking Toasts)
# ------------------------------------------------------------------------------
def send_toast_notification(text: str, duration: int = 1600, tip_type: str = "info"):
    def _worker():
        payload = json.dumps({
            "text": text,
            "duration": duration,
            "type": tip_type
        }, ensure_ascii=False).encode("utf-8")
        url = f"http://127.0.0.1:{NOTIFICATION_PORT}/toast"
        req = urllib.request.Request(
            url, data=payload,
            headers={"Content-Type": "application/json; charset=utf-8"},
            method="POST"
        )
        try:
            with urllib.request.urlopen(req, timeout=0.35):
                pass
        except Exception:
            pass

    threading.Thread(target=_worker, daemon=True).start()


# ------------------------------------------------------------------------------
# 4. Modular AHK Codebase Sync Engine (SiteConfigs + Settings + RadialCluster)
# ------------------------------------------------------------------------------
class CodebaseSyncEngine:
    def __init__(self, project_root: Path = None):
        self.project_root = self.detect_project_root(project_root)
        self.update_paths(self.project_root)
        self._reload_lock = threading.Lock()
        self._is_reloading = False

    @staticmethod
    def detect_project_root(hint: Path = None) -> Path:
        candidates = []
        if hint:
            candidates.append(Path(hint))
        candidates.extend([
            SCRIPT_DIR,
            SCRIPT_DIR.parent,
            SCRIPT_DIR.parent.parent,
            Path(r"C:\Users\raymond\Desktop\Hotkey-R"),
            Path.cwd(),
        ])
        for c in candidates:
            try:
                c_res = c.resolve()
                if (c_res / "Hotkey-R.ahk").is_file() or (c_res / "Z-Config").is_dir():
                    return c_res
            except Exception:
                continue
        return Path(r"C:\Users\raymond\Desktop\Hotkey-R")

    def update_paths(self, root: Path):
        self.project_root = Path(root).resolve()
        self.path_main_ahk = self.project_root / "Hotkey-R.ahk"
        self.path_settings = self.project_root / "Z-Config" / "Settings.ahk"
        self.path_site_configs = self.project_root / "Z-Config" / "SiteConfigs.ahk"
        self.path_cluster = self.project_root / "Z-Lib" / "RadialCluster.ahk"
        self.photo_dir = self.project_root / "Z-Resources" / "photo"

    def resolve_icon_map(self) -> dict:
        """
        Parse Z-Config/SiteConfigs.ahk to map ICON_* variable names to actual PNG files.
        Eliminates missing icons and broken aspect ratios.
        """
        var_to_candidates = {}
        if self.path_site_configs.is_file():
            try:
                text = self.path_site_configs.read_text(encoding="utf-8")
                for m in re.finditer(r'(?:global\s+)?(ICON_\w+)\s*:=\s*(.+)', text):
                    var_name = m.group(1)
                    rhs = m.group(2)
                    pngs = re.findall(r'([^\\/"\']+\.png)', rhs, flags=re.IGNORECASE)
                    if pngs:
                        var_to_candidates.setdefault(var_name, []).extend(pngs)
            except Exception:
                pass

        search_dirs = [
            self.photo_dir,
            self.project_root / "photo",
            self.project_root / "translator-en" / "photo",
            self.project_root / "translator-en",
            self.project_root,
        ]

        resolved = {}
        for var_name, filenames in var_to_candidates.items():
            found_path = ""
            for fn in filenames:
                for d in search_dirs:
                    if not d.is_dir():
                        continue
                    cand = d / fn
                    if cand.is_file():
                        found_path = str(cand)
                        break
                    alt_fn = fn.replace("_", "-") if "_" in fn else fn.replace("-", "_")
                    alt_cand = d / alt_fn
                    if alt_cand.is_file():
                        found_path = str(alt_cand)
                        break
                if found_path:
                    break
            resolved[var_name] = found_path
        return resolved

    def find_fallback_icon(self, item_id: str) -> str:
        search_dirs = [self.photo_dir, self.project_root / "photo", self.project_root]
        names = [f"{item_id}.png", f"{item_id.replace('_', '-')}.png", f"{item_id.replace('-', '_')}.png"]
        for d in search_dirs:
            if not d.is_dir():
                continue
            for fn in names:
                p = d / fn
                if p.is_file():
                    return str(p)
        return ""

    @staticmethod
    def parse_args_respecting_quotes(s: str) -> list:
        args = []
        cur = []
        in_quote = False
        quote_char = ""
        for ch in s:
            if not in_quote:
                if ch in ('"', "'"):
                    in_quote = True
                    quote_char = ch
                    cur.append(ch)
                elif ch == ",":
                    args.append("".join(cur).strip())
                    cur = []
                else:
                    cur.append(ch)
            else:
                cur.append(ch)
                if ch == quote_char:
                    in_quote = False
        if cur:
            args.append("".join(cur).strip())
        return args

    def load_all_items(self) -> list:
        """
        Dynamically loads all items registered in RadialCluster.ahk, paired with
        exact coordinates from Settings.ahk and real PNG assets from SiteConfigs.ahk.
        """
        if not self.path_settings.is_file() or not self.path_cluster.is_file():
            return []

        settings_text = self.path_settings.read_text(encoding="utf-8")
        cluster_lines = self.path_cluster.read_text(encoding="utf-8").splitlines()
        icon_map = self.resolve_icon_map()

        offset_vars = {}
        for m in re.finditer(r'global\s+(CFG_\w+Offset[XY])\s*:=\s*(-?\d+)', settings_text):
            offset_vars[m.group(1)] = int(m.group(2))

        size_vars = {}
        for m in re.finditer(r'global\s+(CFG_\w+Size)\s*:=\s*"([^"]*)"', settings_text):
            size_vars[m.group(1)] = m.group(2)

        items = []
        for line in cluster_lines:
            stripped = line.strip()
            if stripped.startswith(";"):
                continue
            m = re.search(r'(?:this\.)?AddItem\s*\(\s*(?=["\'])', line)
            if not m or re.search(r'\bstatic\s+AddItem', line):
                continue
            start_idx = m.end()
            end_idx = line.rfind(")")
            if end_idx == -1:
                continue
            args = self.parse_args_respecting_quotes(line[start_idx:end_idx])
            if len(args) < 6:
                continue

            item_id = args[0].strip("'\"")
            raw_title = args[1].strip("'\"")
            icon_var = args[2].strip()
            offx_var = args[3].strip()
            offy_var = args[4].strip()
            action = args[5].strip("'\"")
            r_action = args[6].strip("'\"") if len(args) > 6 else ""
            size_opt = args[7].strip("'\"") if len(args) > 7 else "h44 w-1"
            fallback_text = args[8].strip("'\"") if len(args) > 8 else item_id
            is_special = (args[9].strip().lower() == "true") if len(args) > 9 else False

            if size_opt in size_vars:
                size_opt = size_vars[size_opt]

            x_val = offset_vars.get(offx_var, 0)
            y_val = offset_vars.get(offy_var, 0)

            img_path = icon_map.get(icon_var, "") or self.find_fallback_icon(item_id)
            pixmap = QPixmap()
            orig_w, orig_h = 44, 44
            if img_path and os.path.isfile(img_path):
                pm = QPixmap(img_path)
                if not pm.isNull():
                    pixmap = pm
                    orig_w, orig_h = pm.width(), pm.height()

            aspect_ratio = orig_w / max(1, orig_h)
            w, h = self.compute_dimensions_from_size_opt(size_opt, aspect_ratio)
            size_var = offx_var.replace("OffsetX", "Size") if offx_var.endswith("OffsetX") else ""

            items.append({
                "index": len(items) + 1,
                "id": item_id,
                "title": FRIENDLY_LABELS.get(item_id, raw_title or item_id),
                "raw_title": raw_title,
                "icon_var": icon_var,
                "img_path": img_path,
                "pixmap": pixmap,
                "offx_var": offx_var,
                "offy_var": offy_var,
                "size_var": size_var,
                "x": x_val,
                "y": y_val,
                "w": w,
                "h": h,
                "aspect_ratio": aspect_ratio,
                "size_opt": size_opt,
                "fallback_text": fallback_text,
                "is_special_align": is_special,
                "action": action,
                "r_action": r_action,
            })

        return items

    @staticmethod
    def compute_dimensions_from_size_opt(size_opt: str, aspect_ratio: float) -> tuple:
        mh_w1 = re.search(r'h(\d+)\s+w-1', size_opt)
        mw_h1 = re.search(r'w(\d+)\s+h-1', size_opt)
        mwh = re.search(r'w(\d+)\s+h(\d+)', size_opt)
        mhw = re.search(r'h(\d+)\s+w(\d+)', size_opt)

        if mh_w1:
            h_val = max(16, int(mh_w1.group(1)))
            w_val = max(16, int(round(h_val * aspect_ratio)))
            return w_val, h_val
        elif mw_h1:
            w_val = max(16, int(mw_h1.group(1)))
            h_val = max(16, int(round(w_val / max(0.1, aspect_ratio))))
            return w_val, h_val
        elif mwh:
            return max(16, int(mwh.group(1))), max(16, int(mwh.group(2)))
        elif mhw:
            return max(16, int(mhw.group(2))), max(16, int(mhw.group(1)))
        return 44, 44

    @staticmethod
    def update_item_size_in_line(line: str, new_size_opt: str) -> str:
        m = re.search(r'(?:this\.)?AddItem\s*\(', line)
        if not m:
            return line
        start_idx = m.end()
        end_idx = line.rfind(")")
        if end_idx == -1:
            return line
        inside = line[start_idx:end_idx]

        args_spans = []
        cur_start = 0
        in_quote = False
        quote_char = ""
        for i, ch in enumerate(inside):
            if not in_quote:
                if ch in ('"', "'"):
                    in_quote = True
                    quote_char = ch
                elif ch == ",":
                    args_spans.append((cur_start, i))
                    cur_start = i + 1
            else:
                if ch == quote_char:
                    in_quote = False
        args_spans.append((cur_start, len(inside)))

        if len(args_spans) > 7:
            s_pos, e_pos = args_spans[7]
            arg_str = inside[s_pos:e_pos]
            lead_ws = re.match(r'^\s*', arg_str).group(0)
            trail_ws = re.search(r'\s*$', arg_str).group(0)
            new_arg_str = f'{lead_ws}"{new_size_opt}"{trail_ws}'
            new_inside = inside[:s_pos] + new_arg_str + inside[e_pos:]
            return line[:start_idx] + new_inside + line[end_idx:]
        return line

    def save_items(self, items: list, lock_aspect: bool = True) -> tuple:
        """
        Safely writes updated coordinates to Settings.ahk and sizes to RadialCluster.ahk.
        Returns (success: bool, error_msg: str).
        """
        if not self.path_settings.is_file() or not self.path_cluster.is_file():
            return False, "Missing Settings.ahk or RadialCluster.ahk"

        try:
            settings_text = self.path_settings.read_text(encoding="utf-8")
            items_by_id = {}

            for it in items:
                items_by_id[it["id"]] = it
                offx_var = it["offx_var"]
                offy_var = it["offy_var"]
                size_var = it.get("size_var", "")

                if lock_aspect:
                    orig_opt = it.get("size_opt", "h44 w-1")
                    if "h-1" in orig_opt:
                        new_opt = f"w{it['w']} h-1"
                    else:
                        new_opt = f"h{it['h']} w-1"
                else:
                    new_opt = f"w{it['w']} h{it['h']}"
                it["size_opt"] = new_opt

                pat_x = rf'(global\s+{re.escape(offx_var)}\s*:=\s*)-?\d+'
                pat_y = rf'(global\s+{re.escape(offy_var)}\s*:=\s*)-?\d+'

                has_x = bool(re.search(pat_x, settings_text))
                has_y = bool(re.search(pat_y, settings_text))

                if has_x:
                    settings_text = re.sub(pat_x, rf'\g<1>{int(it["x"])}', settings_text)
                if has_y:
                    settings_text = re.sub(pat_y, rf'\g<1>{int(it["y"])}', settings_text)

                if size_var:
                    pat_sz = rf'(global\s+{re.escape(size_var)}\s*:=\s*)"[^"]*"'
                    if re.search(pat_sz, settings_text):
                        settings_text = re.sub(pat_sz, rf'\g<1>"{new_opt}"', settings_text)

                # Only append missing globals for genuine CFG_*Offset variables (never for parsed junk)
                valid_vars = all(re.fullmatch(r'CFG_\w+Offset[XY]', v or "") for v in (offx_var, offy_var))
                if (not has_x or not has_y) and valid_vars:
                    safe_x_var = re.sub(r'[^a-zA-Z0-9_]', '_', offx_var)
                    safe_y_var = re.sub(r'[^a-zA-Z0-9_]', '_', offy_var)
                    safe_sz_var = re.sub(r'[^a-zA-Z0-9_]', '_', size_var or f"CFG_{it['id']}Size")
                    snippet = (
                        f"\nglobal {safe_x_var} := {int(it['x'])}\n"
                        f"global {safe_y_var} := {int(it['y'])}\n"
                        f"global {safe_sz_var} := \"{new_opt}\"\n"
                    )
                    settings_text += snippet

            self.path_settings.write_text(settings_text, encoding="utf-8")

            cluster_lines = self.path_cluster.read_text(encoding="utf-8").splitlines(keepends=True)
            new_cluster_lines = []
            for line in cluster_lines:
                m_id = re.search(r'(?:this\.)?AddItem\s*\(\s*"([^"]+)"', line)
                if m_id and m_id.group(1) in items_by_id:
                    it = items_by_id[m_id.group(1)]
                    line = self.update_item_size_in_line(line, it["size_opt"])
                new_cluster_lines.append(line)

            self.path_cluster.write_text("".join(new_cluster_lines), encoding="utf-8")
            return True, ""
        except Exception as e:
            return False, str(e)

    @staticmethod
    def resolve_ahk_exe() -> str:
        candidates = [
            r"C:\Program Files\AutoHotkey\v2\AutoHotkey64.exe",
            r"C:\Program Files\AutoHotkey\v2\AutoHotkey32.exe",
            os.path.join(os.environ.get("ProgramFiles", r"C:\Program Files"), "AutoHotkey", "v2", "AutoHotkey64.exe"),
            os.path.join(os.environ.get("LOCALAPPDATA", ""), "Programs", "AutoHotkey", "v2", "AutoHotkey64.exe"),
        ]
        for c in candidates:
            if c and os.path.isfile(c):
                return c
        return "AutoHotkey64.exe"

    def trigger_safe_ahk_reload(self, on_done=None):
        """
        Validates syntax first (/validate /ErrorStdOut) with CREATE_NO_WINDOW,
        then performs a single coalesced /restart without shell=True to prevent AHK popup storms.
        """
        if not self.path_main_ahk.is_file():
            return

        def _worker():
            with self._reload_lock:
                if self._is_reloading:
                    return
                self._is_reloading = True
            try:
                ahk_exe = self.resolve_ahk_exe()
                creation_flags = getattr(subprocess, "CREATE_NO_WINDOW", 0x08000000)

                val_proc = subprocess.run(
                    [ahk_exe, "/validate", "/ErrorStdOut", str(self.path_main_ahk)],
                    cwd=str(self.project_root),
                    capture_output=True,
                    text=True,
                    encoding="utf-8",
                    errors="ignore",
                    creationflags=creation_flags,
                    timeout=5
                )
                if val_proc.returncode != 0:
                    err_msg = (val_proc.stderr or "Syntax validation failed").strip()[:120]
                    send_toast_notification(f"AHK Reload Aborted: {err_msg}", 3000, "error")
                    if on_done:
                        on_done(False, err_msg)
                    return

                flag_path = Path(os.environ.get("TEMP", "")) / "ahk_reload_success.flag"
                try:
                    flag_path.write_text("1", encoding="utf-8")
                except Exception:
                    pass

                subprocess.Popen(
                    [ahk_exe, "/restart", str(self.path_main_ahk)],
                    cwd=str(self.project_root),
                    creationflags=creation_flags
                )
                if on_done:
                    on_done(True, "AHK Reloaded")
            except Exception as e:
                if on_done:
                    on_done(False, str(e))
            finally:
                time.sleep(0.35)
                with self._reload_lock:
                    self._is_reloading = False

        threading.Thread(target=_worker, daemon=True).start()



# ------------------------------------------------------------------------------
# 5. Qt helpers
# ------------------------------------------------------------------------------
HIDE_Y_THRESHOLD = 230   # RadialCluster.ahk: items with offY >= 230 are hidden


def evt_pos(e) -> QPointF:
    if hasattr(e, "position"):
        return QPointF(e.position())
    return QPointF(e.pos())


def evt_mods(e):
    return e.modifiers()


def has_mod(mods, flag) -> bool:
    try:
        return bool(mods & flag)
    except TypeError:
        return bool(int(mods) & int(flag))


def item_top_left(it: dict) -> tuple:
    """Mirror RadialCluster.ahk anchor logic (offset = icon top-left relative to cursor)."""
    x, y = it["x"], it["y"]
    if it.get("is_special_align"):
        x -= it["w"]
        y -= it["h"] // 2
    return x, y


def set_item_top_left(it: dict, tlx: int, tly: int):
    if it.get("is_special_align"):
        tlx += it["w"]
        tly += it["h"] // 2
    it["x"], it["y"] = int(round(tlx)), int(round(tly))


# ------------------------------------------------------------------------------
# 6. Layout canvas
# ------------------------------------------------------------------------------
class LayoutCanvas(QWidget):
    selectionChanged = Signal(object)      # emits item id (str) or None
    itemsEdited = Signal()                 # emitted after a finished drag / resize
    itemsEditing = Signal()                # emitted continuously while dragging

    HANDLE = 8

    def __init__(self, parent=None):
        super().__init__(parent)
        self.items = []
        self.selected_id = None
        self.zoom = 1.6
        self.pan = QPointF(0, 0)
        self.dark = False
        self.show_grid = True
        self.snap = True
        self.lock_aspect = True
        self._drag_mode = None             # "move" / "resize" / "pan"
        self._drag_start = QPointF()
        self._drag_orig = None
        self._moved = False
        self.setMouseTracking(True)
        self.setFocusPolicy(Qt.FocusPolicy.StrongFocus if hasattr(Qt, "FocusPolicy") else Qt.StrongFocus)
        self.setMinimumSize(600, 500)

    # --- coordinate transforms ------------------------------------------------
    def origin_px(self) -> QPointF:
        return QPointF(self.width() / 2 + self.pan.x(), self.height() / 2 + self.pan.y())

    def to_screen(self, x, y) -> QPointF:
        o = self.origin_px()
        return QPointF(o.x() + x * self.zoom, o.y() + y * self.zoom)

    def to_layout(self, p: QPointF) -> QPointF:
        o = self.origin_px()
        return QPointF((p.x() - o.x()) / self.zoom, (p.y() - o.y()) / self.zoom)

    def item_rect(self, it) -> QRectF:
        tlx, tly = item_top_left(it)
        tl = self.to_screen(tlx, tly)
        return QRectF(tl.x(), tl.y(), it["w"] * self.zoom, it["h"] * self.zoom)

    def selected(self):
        for it in self.items:
            if it["id"] == self.selected_id:
                return it
        return None

    def set_items(self, items):
        self.items = items
        if not self.selected():
            self.selected_id = None
        self.update()

    def select(self, item_id):
        self.selected_id = item_id
        self.update()

    def hit_test(self, p: QPointF):
        sel = self.selected()
        if sel:
            r = self.item_rect(sel)
            h = QRectF(r.right() - self.HANDLE, r.bottom() - self.HANDLE, self.HANDLE * 2, self.HANDLE * 2)
            if h.contains(p):
                return sel, "resize"
        for it in reversed(self.items):
            if self.item_rect(it).contains(p):
                return it, "move"
        return None, None

    # --- painting -------------------------------------------------------------
    def paintEvent(self, _):
        p = QPainter(self)
        p.setRenderHint(ANTIALIAS)
        p.setRenderHint(SMOOTH_PIXMAP)
        bg = QColor("#1F1F23") if self.dark else QColor("#FFFFFF")
        fg = QColor("#E4E4E7") if self.dark else QColor(PALETTE_BLACK)
        grid = QColor(255, 255, 255, 28) if self.dark else QColor(0, 0, 0, 22)
        p.fillRect(self.rect(), bg)
        o = self.origin_px()

        # Grid (10px layout units) + polar rings
        if self.show_grid:
            p.setPen(QPen(grid, 1))
            step = 10 * self.zoom
            if step >= 6:
                x = o.x() % step
                while x < self.width():
                    p.drawLine(QPointF(x, 0), QPointF(x, self.height()))
                    x += step
                y = o.y() % step
                while y < self.height():
                    p.drawLine(QPointF(0, y), QPointF(self.width(), y))
                    y += step
            p.setPen(QPen(QColor(PALETTE_ORANGE_LIGHT), 1, PEN_DOT))
            p.setBrush(QBrush(NO_BRUSH))
            for r in (50, 100, 150, 200):
                p.drawEllipse(o, r * self.zoom, r * self.zoom)

        # Deadzone, axes, hidden line
        p.setPen(QPen(QColor(PALETTE_ROSE_LIGHT), 1, PEN_DASH))
        p.drawEllipse(o, AHK_DEADZONE_R * self.zoom, AHK_DEADZONE_R * self.zoom)
        p.setPen(QPen(QColor(PALETTE_ROSE), 1))
        p.drawLine(QPointF(o.x() - 12, o.y()), QPointF(o.x() + 12, o.y()))
        p.drawLine(QPointF(o.x(), o.y() - 12), QPointF(o.x(), o.y() + 12))
        hy = self.to_screen(0, HIDE_Y_THRESHOLD).y()
        p.setPen(QPen(QColor(PALETTE_BLACK_SUB), 1, PEN_DASH))
        p.drawLine(QPointF(0, hy), QPointF(self.width(), hy))
        p.setFont(make_ui_font(8))
        p.drawText(QPointF(6, hy - 4), f"y >= {HIDE_Y_THRESHOLD}: 隐藏区 (不显示在圆盘中)")

        # Items
        p.setFont(make_ui_font(8, True))
        for it in self.items:
            r = self.item_rect(it)
            hidden = it["y"] >= HIDE_Y_THRESHOLD
            p.setOpacity(0.35 if hidden else 1.0)
            pm = it.get("pixmap")
            if pm is not None and not pm.isNull():
                p.drawPixmap(r.toRect(), pm)
            else:
                p.setPen(QPen(fg, 1))
                p.setBrush(QBrush(QColor(PALETTE_ORANGE_LIGHT)))
                p.drawRoundedRect(r, 6, 6)
                p.drawText(r, int(ALIGN_CENTER), it.get("fallback_text") or it["id"])
            p.setOpacity(1.0)
            if it["id"] == self.selected_id:
                p.setPen(QPen(QColor(PALETTE_ROSE), 2))
                p.setBrush(QBrush(NO_BRUSH))
                p.drawRect(r.adjusted(-2, -2, 2, 2))
                p.setBrush(QBrush(QColor(PALETTE_ROSE)))
                p.drawRect(QRectF(r.right() - 4, r.bottom() - 4, 8, 8))
                p.setPen(QPen(fg, 1))
                p.drawText(QPointF(r.left(), r.top() - 6),
                           f"{it['title']}  ({it['x']}, {it['y']})  {it['w']}x{it['h']}")
        p.end()

    # --- mouse ----------------------------------------------------------------
    def mousePressEvent(self, e):
        self.setFocus()
        pos = evt_pos(e)
        if e.button() == MOUSE_MID:
            self._drag_mode = "pan"
            self._drag_start = pos
            self._drag_orig = QPointF(self.pan)
            self.setCursor(CURSOR_CLOSEDHAND)
            return
        if e.button() != MOUSE_LEFT:
            return
        it, mode = self.hit_test(pos)
        self.selected_id = it["id"] if it else None
        self.selectionChanged.emit(self.selected_id)
        if it:
            self._drag_mode = mode
            self._drag_start = pos
            self._drag_orig = dict(x=it["x"], y=it["y"], w=it["w"], h=it["h"], tl=item_top_left(it))
            self._moved = False
        self.update()

    def mouseMoveEvent(self, e):
        pos = evt_pos(e)
        if self._drag_mode == "pan":
            d = pos - self._drag_start
            self.pan = QPointF(self._drag_orig.x() + d.x(), self._drag_orig.y() + d.y())
            self.update()
            return
        it = self.selected()
        if self._drag_mode and it:
            dx = (pos.x() - self._drag_start.x()) / self.zoom
            dy = (pos.y() - self._drag_start.y()) / self.zoom
            grid = 5 if (self.snap and not has_mod(evt_mods(e), MOD_SHIFT)) else 1
            if self._drag_mode == "move":
                tlx = round((self._drag_orig["tl"][0] + dx) / grid) * grid
                tly = round((self._drag_orig["tl"][1] + dy) / grid) * grid
                set_item_top_left(it, tlx, tly)
            else:
                tl = self._drag_orig["tl"]
                if self.lock_aspect:
                    nh = max(16, int(round(self._drag_orig["h"] + dy)))
                    nw = max(16, int(round(nh * it["aspect_ratio"])))
                else:
                    nw = max(16, int(round(self._drag_orig["w"] + dx)))
                    nh = max(16, int(round(self._drag_orig["h"] + dy)))
                it["w"], it["h"] = nw, nh
                set_item_top_left(it, tl[0], tl[1])
            self._moved = True
            self.itemsEditing.emit()
            self.update()
            return
        _, mode = self.hit_test(pos)
        self.setCursor(CURSOR_FDIAG if mode == "resize" else CURSOR_SIZEALL if mode == "move" else Qt.CursorShape.ArrowCursor if hasattr(Qt, "CursorShape") else Qt.ArrowCursor)

    def mouseReleaseEvent(self, e):
        was = self._drag_mode
        self._drag_mode = None
        self.unsetCursor()
        if was in ("move", "resize") and self._moved:
            self.itemsEdited.emit()

    def wheelEvent(self, e):
        delta = e.angleDelta().y()
        if delta == 0:
            return
        factor = 1.12 if delta > 0 else 1 / 1.12
        new_zoom = max(0.5, min(5.0, self.zoom * factor))
        # keep the layout point under the cursor fixed
        pos = evt_pos(e)
        before = self.to_layout(pos)
        self.zoom = new_zoom
        after = self.to_screen(before.x(), before.y())
        self.pan = QPointF(self.pan.x() + pos.x() - after.x(), self.pan.y() + pos.y() - after.y())
        self.update()


# ------------------------------------------------------------------------------
# 7. Main window
# ------------------------------------------------------------------------------
class LayoutDesigner(QWidget):
    def __init__(self):
        super().__init__()
        self.cfg = load_ui_config()
        self.engine = CodebaseSyncEngine()
        self.items = []
        self.undo_stack = []
        self.redo_stack = []
        self.dirty = False
        self._syncing_ui = False

        self.setWindowTitle(WINDOW_TITLE)
        self.resize(DEFAULT_WINDOW_WIDTH, DEFAULT_WINDOW_HEIGHT)
        icon_path = self.engine.photo_dir / "quick-all.png"
        if icon_path.is_file():
            self.setWindowIcon(QIcon(str(icon_path)))

        self.save_timer = QTimer(self)
        self.save_timer.setSingleShot(True)
        self.save_timer.timeout.connect(self.save)

        self._build_ui()
        self.reload_items()

    # --- UI -------------------------------------------------------------------
    def _build_ui(self):
        root = QHBoxLayout(self)
        root.setContentsMargins(10, 10, 10, 10)
        root.setSpacing(10)

        # Left: search + list
        left = QVBoxLayout()
        self.search = QLineEdit()
        self.search.setPlaceholderText("搜索图标 (id / 名称)...")
        self.search.textChanged.connect(self.refresh_list)
        self.list = QListWidget()
        self.list.setIconSize(QSize(24, 24))
        self.list.setVerticalScrollMode(SCROLL_PER_PIXEL)
        self.list.currentItemChanged.connect(self.on_list_selected)
        self.list.setFixedWidth(260)
        left.addWidget(self.search)
        left.addWidget(self.list)
        root.addLayout(left)

        # Center: canvas
        self.canvas = LayoutCanvas()
        self.canvas.lock_aspect = bool(self.cfg.get("lock_aspect", True))
        self.canvas.show_grid = bool(self.cfg.get("show_polar_grid", True))
        self.canvas.snap = bool(self.cfg.get("snap_guides", True))
        self.canvas.dark = self.cfg.get("transparency", 0) > 0
        self.canvas.selectionChanged.connect(self.on_canvas_selected)
        self.canvas.itemsEditing.connect(self.sync_editor)
        self.canvas.itemsEdited.connect(self.on_edit_committed)
        self._press_snapshot = None
        orig_press = self.canvas.mousePressEvent

        def press_with_snapshot(e):
            self._press_snapshot = self.snapshot()
            orig_press(e)
        self.canvas.mousePressEvent = press_with_snapshot
        root.addWidget(self.canvas, 1)

        # Right: editor panel
        right = QVBoxLayout()
        right.setSpacing(6)
        self.lbl_title = QLabel("未选择图标")
        self.lbl_title.setFont(make_ui_font(11, True))
        self.lbl_title.setWordWrap(True)
        self.lbl_info = QLabel("")
        self.lbl_info.setWordWrap(True)
        self.lbl_info.setStyleSheet(f"color:{PALETTE_BLACK_SUB};")
        right.addWidget(self.lbl_title)
        right.addWidget(self.lbl_info)

        def spin(lo, hi):
            s = QSpinBox()
            s.setRange(lo, hi)
            s.valueChanged.connect(self.on_spin_changed)
            return s
        self.sp_x, self.sp_y = spin(-2000, 2000), spin(-2000, 2000)
        self.sp_w, self.sp_h = spin(16, 400), spin(16, 400)
        for label, w in (("X 偏移", self.sp_x), ("Y 偏移", self.sp_y), ("宽 W", self.sp_w), ("高 H", self.sp_h)):
            row = QHBoxLayout()
            lb = QLabel(label)
            lb.setFixedWidth(60)
            row.addWidget(lb)
            row.addWidget(w)
            right.addLayout(row)

        self.btn_hide = QPushButton("隐藏 / 显示该图标")
        self.btn_hide.clicked.connect(self.toggle_hidden)
        right.addWidget(self.btn_hide)

        line = QFrame()
        line.setFrameShape(QFrame.Shape.HLine if hasattr(QFrame, "Shape") else QFrame.HLine)
        right.addWidget(line)

        def toggle(text, key, attr=None):
            b = QPushButton()
            b.setCheckable(True)
            b.setChecked(bool(self.cfg.get(key, True)))

            def upd():
                b.setText(f"{text}: {'开' if b.isChecked() else '关'}")
                self.cfg[key] = b.isChecked()
                if attr:
                    setattr(self.canvas, attr, b.isChecked())
                    self.canvas.update()
                save_ui_config(self.cfg)
            b.toggled.connect(lambda _: upd())
            upd()
            right.addWidget(b)
            return b
        toggle("锁定宽高比", "lock_aspect", "lock_aspect")
        toggle("网格/极坐标", "show_polar_grid", "show_grid")
        toggle("5px 吸附 (Shift 临时关闭)", "snap_guides", "snap")
        toggle("自动保存", "auto_save")
        toggle("保存后重载 AHK", "auto_reload_ahk")

        self.btn_theme = QPushButton("切换深色 / 浅色画布")
        self.btn_theme.clicked.connect(self.toggle_theme)
        right.addWidget(self.btn_theme)

        right.addStretch(1)
        for text, fn in (("撤销 (Ctrl+Z)", self.undo), ("重做 (Ctrl+Y)", self.redo),
                         ("重新读取 AHK 配置", self.reload_items), ("居中视图", self.reset_view),
                         ("保存 (Ctrl+S)", self.save)):
            b = QPushButton(text)
            b.clicked.connect(fn)
            right.addWidget(b)
        self.lbl_status = QLabel("")
        self.lbl_status.setWordWrap(True)
        right.addWidget(self.lbl_status)
        hint = QLabel("拖动=移动 · 拖右下角=缩放 · 方向键=微调 (Shift×10)\n滚轮=缩放画布 · 中键拖动=平移 · Esc=退出")
        hint.setWordWrap(True)
        hint.setStyleSheet(f"color:{PALETTE_BLACK_SUB};")
        right.addWidget(hint)

        panel = QWidget()
        panel.setLayout(right)
        panel.setFixedWidth(250)
        root.addWidget(panel)

    # --- data -----------------------------------------------------------------
    def reload_items(self):
        sel = self.canvas.selected_id
        self.items = self.engine.load_all_items()
        self.canvas.set_items(self.items)
        if sel:
            self.canvas.select(sel)
        self.undo_stack.clear()
        self.redo_stack.clear()
        self.dirty = False
        self.refresh_list()
        self.sync_editor()
        if not self.items:
            self.status(f"未读取到图标: 请检查 {self.engine.path_cluster}", error=True)
        else:
            self.status(f"已加载 {len(self.items)} 个图标")

    def snapshot(self):
        return [(it["x"], it["y"], it["w"], it["h"]) for it in self.items]

    def restore(self, snap):
        for it, (x, y, w, h) in zip(self.items, snap):
            it["x"], it["y"], it["w"], it["h"] = x, y, w, h
        self.canvas.update()
        self.sync_editor()
        self.mark_dirty()

    def push_undo(self, snap):
        if snap is None or snap == self.snapshot():
            return
        self.undo_stack.append(snap)
        self.undo_stack = self.undo_stack[-200:]
        self.redo_stack.clear()

    def undo(self):
        if self.undo_stack:
            self.redo_stack.append(self.snapshot())
            self.restore(self.undo_stack.pop())

    def redo(self):
        if self.redo_stack:
            self.undo_stack.append(self.snapshot())
            self.restore(self.redo_stack.pop())

    def mark_dirty(self):
        self.dirty = True
        self.status("有未保存的修改" + (" (将自动保存)" if self.cfg.get("auto_save") else ""))
        if self.cfg.get("auto_save"):
            self.save_timer.start(1200)

    def save(self):
        self.save_timer.stop()
        if not self.items:
            return
        ok, err = self.engine.save_items(self.items, self.cfg.get("lock_aspect", True))
        if not ok:
            self.status(f"保存失败: {err}", error=True)
            send_toast_notification(f"图标布局保存失败: {err}", 2500, "error")
            return
        self.dirty = False
        self.status("已保存到 Settings.ahk / RadialCluster.ahk")
        if self.cfg.get("auto_reload_ahk"):
            self.engine.trigger_safe_ahk_reload(
                lambda ok2, msg: send_toast_notification(
                    "图标布局已保存并重载" if ok2 else f"重载失败: {msg}", 1600, "info" if ok2 else "error"))
        else:
            send_toast_notification("图标布局已保存", 1400, "info")

    # --- UI sync --------------------------------------------------------------
    def status(self, text, error=False):
        self.lbl_status.setText(text)
        self.lbl_status.setStyleSheet(f"color:{PALETTE_ROSE if error else PALETTE_ORANGE};")

    def refresh_list(self):
        kw = self.search.text().strip().lower()
        self._syncing_ui = True
        self.list.clear()
        for it in self.items:
            if kw and kw not in it["id"].lower() and kw not in it["title"].lower():
                continue
            hidden = "  [隐藏]" if it["y"] >= HIDE_Y_THRESHOLD else ""
            li = QListWidgetItem(f"{it['title']}{hidden}")
            li.setData(Qt.ItemDataRole.UserRole if hasattr(Qt, "ItemDataRole") else Qt.UserRole, it["id"])
            pm = it.get("pixmap")
            if pm is not None and not pm.isNull():
                li.setIcon(QIcon(pm))
            self.list.addItem(li)
            if it["id"] == self.canvas.selected_id:
                self.list.setCurrentItem(li)
        self._syncing_ui = False

    def sync_editor(self):
        it = self.canvas.selected()
        self._syncing_ui = True
        for s in (self.sp_x, self.sp_y, self.sp_w, self.sp_h, self.btn_hide):
            s.setEnabled(it is not None)
        if it:
            self.lbl_title.setText(it["title"])
            self.lbl_info.setText(f"id: {it['id']}\n变量: {it['offx_var']} / {it['offy_var']}\n尺寸: {it['size_opt']}")
            self.sp_x.setValue(it["x"])
            self.sp_y.setValue(it["y"])
            self.sp_w.setValue(it["w"])
            self.sp_h.setValue(it["h"])
        else:
            self.lbl_title.setText("未选择图标")
            self.lbl_info.setText("")
        self._syncing_ui = False

    def on_list_selected(self, cur, _prev):
        if self._syncing_ui or cur is None:
            return
        role = Qt.ItemDataRole.UserRole if hasattr(Qt, "ItemDataRole") else Qt.UserRole
        self.canvas.select(cur.data(role))
        self.sync_editor()

    def on_canvas_selected(self, _id):
        self.refresh_list()
        self.sync_editor()

    def on_edit_committed(self):
        self.push_undo(self._press_snapshot)
        self.sync_editor()
        self.refresh_list()
        self.mark_dirty()

    def on_spin_changed(self, _v):
        if self._syncing_ui:
            return
        it = self.canvas.selected()
        if not it:
            return
        snap = self.snapshot()
        sender = self.sender()
        if sender is self.sp_w and self.canvas.lock_aspect:
            it["w"] = self.sp_w.value()
            it["h"] = max(16, int(round(it["w"] / max(0.1, it["aspect_ratio"]))))
        elif sender is self.sp_h and self.canvas.lock_aspect:
            it["h"] = self.sp_h.value()
            it["w"] = max(16, int(round(it["h"] * it["aspect_ratio"])))
        else:
            it["x"], it["y"] = self.sp_x.value(), self.sp_y.value()
            it["w"], it["h"] = self.sp_w.value(), self.sp_h.value()
        self.push_undo(snap)
        self.canvas.update()
        self.sync_editor()
        self.mark_dirty()

    def toggle_hidden(self):
        it = self.canvas.selected()
        if not it:
            return
        snap = self.snapshot()
        if it["y"] >= HIDE_Y_THRESHOLD:
            it["y"] = HIDE_Y_THRESHOLD - 100
        else:
            it["y"] = HIDE_Y_THRESHOLD + 20
        self.push_undo(snap)
        self.canvas.update()
        self.sync_editor()
        self.refresh_list()
        self.mark_dirty()

    def toggle_theme(self):
        self.canvas.dark = not self.canvas.dark
        self.cfg["transparency"] = 15 if self.canvas.dark else 0
        save_ui_config(self.cfg)
        self.canvas.update()

    def reset_view(self):
        self.canvas.zoom = 1.6
        self.canvas.pan = QPointF(0, 0)
        self.canvas.update()

    # --- keyboard -------------------------------------------------------------
    def keyPressEvent(self, e):
        k, mods = e.key(), e.modifiers()
        ctrl = has_mod(mods, MOD_CTRL)
        if ctrl and k == KEY_S:
            self.save()
        elif ctrl and k == KEY_Z:
            self.undo()
        elif ctrl and k == KEY_Y:
            self.redo()
        elif k == KEY_ESC:
            self.close()
        elif k in (KEY_LEFT, KEY_RIGHT, KEY_UP, KEY_DOWN) and self.canvas.selected() and not self.search.hasFocus():
            it = self.canvas.selected()
            step = 10 if has_mod(mods, MOD_SHIFT) else 1
            snap = self.snapshot()
            if k == KEY_LEFT:
                it["x"] -= step
            elif k == KEY_RIGHT:
                it["x"] += step
            elif k == KEY_UP:
                it["y"] -= step
            else:
                it["y"] += step
            self.push_undo(snap)
            self.canvas.update()
            self.sync_editor()
            self.mark_dirty()
        else:
            super().keyPressEvent(e)

    def closeEvent(self, e):
        if self.dirty:
            self.save()
        save_ui_config(self.cfg)
        super().closeEvent(e)


# ------------------------------------------------------------------------------
# 8. Entry point
# ------------------------------------------------------------------------------
def main():
    enforce_single_instance()
    app = QApplication.instance() or QApplication(sys.argv)
    app.setFont(make_ui_font(9))
    win = LayoutDesigner()
    win.show()
    sys.exit(app.exec() if hasattr(app, "exec") else app.exec_())


if __name__ == "__main__":
    main()

````

---

### 33. `Z-Modules\icon_layout\icon_layout_config.json`

* **文件名**：`icon_layout_config.json`
* **相对路径**：`Z-Modules\icon_layout\icon_layout_config.json`
* **绝对路径**：`C:\Users\raymond\Desktop\Hotkey-R\Z-Modules\icon_layout\icon_layout_config.json`
* **文件类型**：JSON 配置文件 (`.json`)
* **代码行数**：8 行

````json
{
  "transparency": 15,
  "lock_aspect": true,
  "auto_save": true,
  "auto_reload_ahk": true,
  "show_polar_grid": true,
  "snap_guides": true
}
````

---

### 34. `Z-Modules\icon_layout\run_test_Python.bat`

* **文件名**：`run_test_Python.bat`
* **相对路径**：`Z-Modules\icon_layout\run_test_Python.bat`
* **绝对路径**：`C:\Users\raymond\Desktop\Hotkey-R\Z-Modules\icon_layout\run_test_Python.bat`
* **文件类型**：Windows 批处理 (`.bat`)
* **代码行数**：75 行

````batch
@echo off
chcp 65001 >nul
cd /d "%~dp0"
setlocal enabledelayedexpansion

set "py_count=0"

:: 遍历当前目录下的所有 .py 文件并记录编号
for %%f in (*.py) do (
    set /a py_count+=1
    set "py_!py_count!=%%f"
)

:: 判断文件数量
if !py_count! equ 0 goto :no_py
if !py_count! equ 1 (
    set "target_py=!py_1!"
    goto :run_py
)

:: 存在多个 Python 文件时，进入交互选择菜单
:select_py
cls
echo ========================================================
echo 检测到当前目录下存在 !py_count! 个 Python 脚本，请选择：
echo ========================================================
for /l %%i in (1, 1, !py_count!) do (
    echo   [%%i] !py_%%i!
)
echo ========================================================
echo.

set "choice="
set /p "choice=请输入要运行的脚本序号 (1-!py_count!): "

:: 校验输入有效性
if not defined choice goto :invalid_choice
for /f "delims=0123456789" %%a in ("!choice!") do goto :invalid_choice
if !choice! lss 1 goto :invalid_choice
if !choice! gtr !py_count! goto :invalid_choice

set "target_py=!py_%choice%!"
goto :run_py

:invalid_choice
echo.
echo [错误] 输入的序号无效，按任意键重新选择...
pause >nul
goto :select_py

:run_py
echo.
echo ========================================================
echo [已选定] !target_py!
echo [运行中] 正在启动 Python 脚本...
echo ========================================================
echo.

:: 运行选定的 Python 脚本
python "!target_py!"

echo.
echo ========================================================
echo [提示] 脚本执行完毕。终端保持就绪状态，可继续输入命令。
echo ========================================================
goto :keep_terminal

:no_py
echo ========================================================
echo [错误] 当前目录下未找到任何 .py 文件！
echo ========================================================
goto :keep_terminal

:keep_terminal
cmd /k
````

---

### 35. `Z-Modules\symbol-input\run_symbol.vbs`

* **文件名**：`run_symbol.vbs`
* **相对路径**：`Z-Modules\symbol-input\run_symbol.vbs`
* **绝对路径**：`C:\Users\raymond\Desktop\Hotkey-R\Z-Modules\symbol-input\run_symbol.vbs`
* **文件类型**：VBScript 脚本 (`.vbs`)
* **代码行数**：13 行

````vbscript
Set WshShell = CreateObject("WScript.Shell")
Set fso = CreateObject("Scripting.FileSystemObject")

scriptDir = fso.GetParentFolderName(WScript.ScriptFullName)
pyScript = Chr(34) & scriptDir & "\symbol_input.py" & Chr(34)

pageArg = "0"
If WScript.Arguments.Count > 0 Then
    pageArg = WScript.Arguments(0)
End If

cmd = "pythonw.exe " & pyScript & " --page " & pageArg
WshShell.Run cmd, 0, False
````

---

### 36. `Z-Modules\symbol-input\run_test_Python.bat`

* **文件名**：`run_test_Python.bat`
* **相对路径**：`Z-Modules\symbol-input\run_test_Python.bat`
* **绝对路径**：`C:\Users\raymond\Desktop\Hotkey-R\Z-Modules\symbol-input\run_test_Python.bat`
* **文件类型**：Windows 批处理 (`.bat`)
* **代码行数**：70 行

````batch
@echo off
chcp 65001 >nul
cd /d "%~dp0"
setlocal enabledelayedexpansion

set "py_count=0"

:: 遍历当前目录下的所有 .py 文件并记录编号
for %%f in (*.py) do (
    set /a py_count+=1
    set "py_!py_count!=%%f"
)

:: 判断文件数量
if !py_count! equ 0 goto :no_py
if !py_count! equ 1 (
    set "target_py=!py_1!"
    goto :run_py
)

:: 存在多个 Python 文件时，进入交互选择菜单
:select_py
cls
echo ========================================================
echo 检测到当前目录下存在 !py_count! 个 Python 脚本，请选择：
echo ========================================================
for /l %%i in (1, 1, !py_count!) do (
    echo   [%%i] !py_%%i!
)
echo ========================================================
echo.

set "choice="
set /p "choice=请输入要运行的脚本序号 (1-!py_count!): "

:: 校验输入有效性
if not defined choice goto :invalid_choice
for /f "delims=0123456789" %%a in ("!choice!") do goto :invalid_choice
if !choice! lss 1 goto :invalid_choice
if !choice! gtr !py_count! goto :invalid_choice

set "target_py=!py_%choice%!"
goto :run_py

:invalid_choice
echo.
echo [错误] 输入的序号无效，按任意键重新选择...
pause >nul
goto :select_py

:run_py
echo.
echo ========================================================
echo [已选定] !target_py!
echo [运行中] 正在启动 Python 脚本...
echo ========================================================
echo.

:: 运行选定的 Python 脚本
python "!target_py!"

:: 执行完毕后立即退出并关闭窗口
exit

:no_py
echo ========================================================
echo [错误] 当前目录下未找到任何 .py 文件！
echo ========================================================
timeout /t 2 >nul
exit
````

---

### 37. `Z-Modules\symbol-input\symbol_input.py`

* **文件名**：`symbol_input.py`
* **相对路径**：`Z-Modules\symbol-input\symbol_input.py`
* **绝对路径**：`C:\Users\raymond\Desktop\Hotkey-R\Z-Modules\symbol-input\symbol_input.py`
* **文件类型**：Python 脚本 (`.py`)
* **代码行数**：1111 行

````python
# -*- coding: utf-8 -*-
"""
Hotkey-R - Iridescent Light Acrylic Symbol Input Palette
高透亮色亚克力单页符号面板 (独立钩子线程防失灵 + 64位指针安全 + 单实例互斥版)
"""

import sys
import os
import time
import json
import queue
import atexit
import argparse
import threading
import ctypes
from ctypes import wintypes
import tkinter as tk
import tkinter.font as tkFont

# ==============================================================================
# 0. 全局异常防护与日志记录
# ==============================================================================
def handle_fatal_exception(exc_type, exc_value, exc_traceback):
    import traceback
    err_msg = "".join(traceback.format_exception(exc_type, exc_value, exc_traceback))
    log_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "symbol_error.log")
    try:
        with open(log_path, "a", encoding="utf-8") as f:
            f.write(f"[{time.strftime('%Y-%m-%d %H:%M:%S')}]\n{err_msg}\n{'-'*60}\n")
    except Exception:
        pass
    ctypes.windll.user32.MessageBoxW(0, f"Symbol Input error:\n\n{err_msg[:600]}", "Symbol Input Error", 0x10)

sys.excepthook = handle_fatal_exception

# ==============================================================================
# 1. 核心 Unicode 上下角标字典
# ==============================================================================
SUPERSCRIPT_MAP = {
    '0': '⁰', '1': '¹', '2': '²', '3': '³', '4': '⁴',
    '5': '⁵', '6': '⁶', '7': '⁷', '8': '⁸', '9': '⁹',
    '+': '⁺', '-': '⁻', '=': '⁼', '(': '⁽', ')': '⁾',
    'n': 'ⁿ', 'i': 'ⁱ', 'x': 'ˣ', 'y': 'ʸ', 'z': 'ᶻ',
    'a': 'ᵃ', 'b': 'ᵇ', 'c': 'ᶜ', 'd': 'ᵈ', 'e': 'ᵉ',
    'f': 'ᶠ', 'g': 'ᵍ', 'h': 'ʰ', 'j': 'ʲ', 'k': 'ᵏ',
    'l': 'ˡ', 'm': 'ᵐ', 'o': 'ᵒ', 'p': 'ᵖ', 'r': 'ʳ',
    's': 'ˢ', 't': 'ᵗ', 'u': 'ᵘ', 'v': 'ᵛ', 'w': 'ʷ',
    'A': 'ᴬ', 'B': 'ᴮ', 'D': 'ᴰ', 'E': 'ᴱ', 'G': 'ᴳ',
    'H': 'ᴴ', 'I': 'ᴵ', 'J': 'ᴶ', 'K': 'ᴷ', 'L': 'ᴸ',
    'M': 'ᴹ', 'N': 'ᴺ', 'O': 'ᴼ', 'P': 'ᴾ', 'R': 'ᴿ',
    'T': 'ᵀ', 'U': 'ᵁ', 'V': 'ⱽ', 'W': 'ᵂ'
}

SUBSCRIPT_MAP = {
    '0': '₀', '1': '₁', '2': '₂', '3': '₃', '4': '₄',
    '5': '₅', '6': '₆', '7': '₇', '8': '₈', '9': '₉',
    '+': '₊', '-': '₋', '=': '₌', '(': '₍', ')': '₎',
    'a': 'ₐ', 'e': 'ₑ', 'h': 'ₕ', 'i': 'ᵢ', 'j': 'ⱼ',
    'k': 'ₖ', 'l': 'ₗ', 'm': 'ₘ', 'n': 'ₙ', 'o': 'ₒ',
    'p': 'ₚ', 'r': 'ᵣ', 's': 'ₛ', 't': 'ₜ', 'u': 'ᵤ',
    'v': 'ᵥ', 'x': 'ₓ'
}

def convert_to_superscript(text: str) -> str:
    return "".join(SUPERSCRIPT_MAP.get(ch, ch) for ch in text)

def convert_to_subscript(text: str) -> str:
    return "".join(SUBSCRIPT_MAP.get(ch, ch) for ch in text)

# ==============================================================================
# 2. 默认 32 个精选单页符号排布 (4行 x 8列) 与配置管理
# ==============================================================================
CONFIG_FILE_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "symbols_config.json")

DEFAULT_SINGLE_PAGE_CONFIG = [
    [
        [{"disp": "“ ”", "out": "“”", "offset": 1}, {"disp": "‘ ’", "out": "‘’", "offset": 1}, {"disp": "《》", "out": "《》", "offset": 1}, {"disp": "【】", "out": "【】", "offset": 1}, {"disp": "—", "out": "—"}, {"disp": "•", "out": "•"}, {"disp": "§", "out": "§"}, {"disp": "℃", "out": "℃"}],
        [{"disp": "→", "out": "→"}, {"disp": "←", "out": "←"}, {"disp": "↑", "out": "↑"}, {"disp": "↓", "out": "↓"}, {"disp": "↔", "out": "↔"}, {"disp": "⇒", "out": "⇒"}, {"disp": "⇐", "out": "⇐"}, {"disp": "►", "out": "►"}],
        [{"disp": "✓", "out": "✓"}, {"disp": "✗", "out": "✗"}, {"disp": "±", "out": "±"}, {"disp": "×", "out": "×"}, {"disp": "÷", "out": "÷"}, {"disp": "≠", "out": "≠"}, {"disp": "≈", "out": "≈"}, {"disp": "°", "out": "°"}],
        [{"disp": "≤", "out": "≤"}, {"disp": "≥", "out": "≥"}, {"disp": "√", "out": "√"}, {"disp": "²", "out": "²"}, {"disp": "³", "out": "³"}, {"disp": "ⁿ", "out": "ⁿ"}, {"disp": "xⁿ", "act": "custom_super"}, {"disp": "xₙ", "act": "custom_sub"}]
    ]
]

def load_pages_config():
    if os.path.exists(CONFIG_FILE_PATH):
        try:
            with open(CONFIG_FILE_PATH, "r", encoding="utf-8") as f:
                data = json.load(f)
                if isinstance(data, list) and len(data) == 1 and len(data[0]) == 4 and len(data[0][0]) == 8:
                    return data
        except Exception:
            pass
    save_pages_config(DEFAULT_SINGLE_PAGE_CONFIG)
    return DEFAULT_SINGLE_PAGE_CONFIG

def save_pages_config(config_data):
    try:
        with open(CONFIG_FILE_PATH, "w", encoding="utf-8") as f:
            json.dump(config_data, f, ensure_ascii=False, indent=2)
    except Exception:
        pass

COLUMN_COLORS = [
    "#E65100",  # 列 0: 暖阳琥珀橙
    "#E91E63",  # 列 1: 珊瑚粉红
    "#8E24AA",  # 列 2: 晶石紫晶
    "#0288D1",  # 列 3: 电光天青
    "#00897B",  # 列 4: 冰透翡翠
    "#F57C00",  # 列 5: 耀金琥珀
    "#D81B60",  # 列 6: 玫瑰晶红
    "#0097A7"   # 列 7: 孔雀深青
]

# ==============================================================================
# 3. Windows 底层 API 严格 64 位类型绑定与穿透激活引擎
# ==============================================================================
user32 = ctypes.WinDLL("user32", use_last_error=True)
kernel32 = ctypes.WinDLL("kernel32", use_last_error=True)

LRESULT = ctypes.c_ssize_t
ULONG_PTR = ctypes.c_size_t

class GUITHREADINFO(ctypes.Structure):
    _fields_ = [
        ("cbSize", wintypes.DWORD),
        ("flags", wintypes.DWORD),
        ("hwndActive", wintypes.HWND),
        ("hwndFocus", wintypes.HWND),
        ("hwndCapture", wintypes.HWND),
        ("hwndMenuOwner", wintypes.HWND),
        ("hwndMoveSize", wintypes.HWND),
        ("hwndCaret", wintypes.HWND),
        ("rcCaret", wintypes.RECT)
    ]

class MOUSEINPUT(ctypes.Structure):
    _fields_ = [
        ("dx", wintypes.LONG),
        ("dy", wintypes.LONG),
        ("mouseData", wintypes.DWORD),
        ("dwFlags", wintypes.DWORD),
        ("time", wintypes.DWORD),
        ("dwExtraInfo", ULONG_PTR)
    ]

class KEYBDINPUT(ctypes.Structure):
    _fields_ = [
        ("wVk", wintypes.WORD),
        ("wScan", wintypes.WORD),
        ("dwFlags", wintypes.DWORD),
        ("time", wintypes.DWORD),
        ("dwExtraInfo", ULONG_PTR)
    ]

class HARDWAREINPUT(ctypes.Structure):
    _fields_ = [
        ("uMsg", wintypes.DWORD),
        ("wParamL", wintypes.WORD),
        ("wParamH", wintypes.WORD)
    ]

class INPUT_UNION(ctypes.Union):
    _fields_ = [
        ("mi", MOUSEINPUT),
        ("ki", KEYBDINPUT),
        ("hi", HARDWAREINPUT)
    ]

class INPUT(ctypes.Structure):
    _fields_ = [
        ("type", wintypes.DWORD),
        ("u", INPUT_UNION)
    ]

class KBDLLHOOKSTRUCT(ctypes.Structure):
    _fields_ = [
        ("vkCode", wintypes.DWORD),
        ("scanCode", wintypes.DWORD),
        ("flags", wintypes.DWORD),
        ("time", wintypes.DWORD),
        ("dwExtraInfo", ULONG_PTR)
    ]

INPUT_KEYBOARD = 1
KEYEVENTF_KEYUP = 0x0002
KEYEVENTF_UNICODE = 0x0004
VK_LEFT = 0x25

WH_KEYBOARD_LL = 13
WM_KEYDOWN = 0x0100
WM_KEYUP = 0x0101
WM_SYSKEYDOWN = 0x0104
WM_SYSKEYUP = 0x0105
WM_QUIT = 0x0012
WM_CLOSE = 0x0010

HOOKPROC = ctypes.WINFUNCTYPE(LRESULT, ctypes.c_int, wintypes.WPARAM, wintypes.LPARAM)

# Kernel32 64-bit safe prototypes
kernel32.GetModuleHandleW.argtypes = [wintypes.LPCWSTR]
kernel32.GetModuleHandleW.restype = wintypes.HMODULE
kernel32.GetCurrentThreadId.argtypes = []
kernel32.GetCurrentThreadId.restype = wintypes.DWORD
kernel32.CreateMutexW.argtypes = [wintypes.LPVOID, wintypes.BOOL, wintypes.LPCWSTR]
kernel32.CreateMutexW.restype = wintypes.HANDLE
kernel32.CloseHandle.argtypes = [wintypes.HANDLE]
kernel32.CloseHandle.restype = wintypes.BOOL

# User32 64-bit safe prototypes
user32.SendInput.argtypes = [wintypes.UINT, ctypes.POINTER(INPUT), ctypes.c_int]
user32.SendInput.restype = wintypes.UINT
user32.CallNextHookEx.argtypes = [wintypes.HHOOK, ctypes.c_int, wintypes.WPARAM, wintypes.LPARAM]
user32.CallNextHookEx.restype = LRESULT
user32.SetWindowsHookExW.argtypes = [ctypes.c_int, HOOKPROC, wintypes.HINSTANCE, wintypes.DWORD]
user32.SetWindowsHookExW.restype = wintypes.HHOOK
user32.UnhookWindowsHookEx.argtypes = [wintypes.HHOOK]
user32.UnhookWindowsHookEx.restype = wintypes.BOOL
user32.GetMessageW.argtypes = [ctypes.POINTER(wintypes.MSG), wintypes.HWND, wintypes.UINT, wintypes.UINT]
user32.GetMessageW.restype = wintypes.BOOL
user32.TranslateMessage.argtypes = [ctypes.POINTER(wintypes.MSG)]
user32.TranslateMessage.restype = wintypes.BOOL
user32.DispatchMessageW.argtypes = [ctypes.POINTER(wintypes.MSG)]
user32.DispatchMessageW.restype = LRESULT
user32.PostThreadMessageW.argtypes = [wintypes.DWORD, wintypes.UINT, wintypes.WPARAM, wintypes.LPARAM]
user32.PostThreadMessageW.restype = wintypes.BOOL
user32.GetForegroundWindow.argtypes = []
user32.GetForegroundWindow.restype = wintypes.HWND
user32.IsWindow.argtypes = [wintypes.HWND]
user32.IsWindow.restype = wintypes.BOOL
user32.SetForegroundWindow.argtypes = [wintypes.HWND]
user32.SetForegroundWindow.restype = wintypes.BOOL
user32.BringWindowToTop.argtypes = [wintypes.HWND]
user32.BringWindowToTop.restype = wintypes.BOOL
user32.GetWindowThreadProcessId.argtypes = [wintypes.HWND, ctypes.POINTER(wintypes.DWORD)]
user32.GetWindowThreadProcessId.restype = wintypes.DWORD
user32.AttachThreadInput.argtypes = [wintypes.DWORD, wintypes.DWORD, wintypes.BOOL]
user32.AttachThreadInput.restype = wintypes.BOOL
user32.GetGUIThreadInfo.argtypes = [wintypes.DWORD, ctypes.POINTER(GUITHREADINFO)]
user32.GetGUIThreadInfo.restype = wintypes.BOOL
user32.ClientToScreen.argtypes = [wintypes.HWND, ctypes.POINTER(wintypes.POINT)]
user32.ClientToScreen.restype = wintypes.BOOL
user32.GetCursorPos.argtypes = [ctypes.POINTER(wintypes.POINT)]
user32.GetCursorPos.restype = wintypes.BOOL
user32.GetParent.argtypes = [wintypes.HWND]
user32.GetParent.restype = wintypes.HWND
user32.GetWindowLongW.argtypes = [wintypes.HWND, ctypes.c_int]
user32.GetWindowLongW.restype = wintypes.LONG
user32.SetWindowLongW.argtypes = [wintypes.HWND, ctypes.c_int, wintypes.LONG]
user32.SetWindowLongW.restype = wintypes.LONG
user32.FindWindowW.argtypes = [wintypes.LPCWSTR, wintypes.LPCWSTR]
user32.FindWindowW.restype = wintypes.HWND
user32.PostMessageW.argtypes = [wintypes.HWND, wintypes.UINT, wintypes.WPARAM, wintypes.LPARAM]
user32.PostMessageW.restype = wintypes.BOOL

WINDOW_TITLE = "RaymondSymbolPalette"
MUTEX_NAME = "Local\\Raymond_SymbolPalette_SingleInstance_Mutex"
g_instance_mutex = None

def acquire_single_instance_and_close_previous():
    """清理可能残留的旧符号面板实例并建立单实例互斥锁，防止钩子冲突"""
    global g_instance_mutex
    old_hwnd = user32.FindWindowW(None, WINDOW_TITLE)
    if old_hwnd and user32.IsWindow(old_hwnd):
        user32.PostMessageW(old_hwnd, WM_CLOSE, 0, 0)
        time.sleep(0.04)

    g_instance_mutex = kernel32.CreateMutexW(None, True, MUTEX_NAME)

def release_single_instance_mutex():
    global g_instance_mutex
    if g_instance_mutex:
        try:
            kernel32.CloseHandle(g_instance_mutex)
        except Exception:
            pass
        g_instance_mutex = None

atexit.register(release_single_instance_mutex)

def focus_target_window(target_hwnd: int):
    if not target_hwnd or not user32.IsWindow(target_hwnd):
        return
    fg = user32.GetForegroundWindow()
    if fg == target_hwnd:
        return

    cur_tid = kernel32.GetCurrentThreadId()
    fg_tid = user32.GetWindowThreadProcessId(fg, None) if fg else 0
    tgt_tid = user32.GetWindowThreadProcessId(target_hwnd, None)

    attached_fg = False
    attached_tgt = False
    try:
        if fg_tid and fg_tid != cur_tid:
            attached_fg = bool(user32.AttachThreadInput(cur_tid, fg_tid, True))
        if tgt_tid and tgt_tid != cur_tid:
            attached_tgt = bool(user32.AttachThreadInput(cur_tid, tgt_tid, True))

        user32.BringWindowToTop(target_hwnd)
        user32.SetForegroundWindow(target_hwnd)
    finally:
        if attached_fg:
            user32.AttachThreadInput(cur_tid, fg_tid, False)
        if attached_tgt:
            user32.AttachThreadInput(cur_tid, tgt_tid, False)

def send_text_and_offset(text_to_send: str, target_hwnd: int, cursor_offset: int = 0):
    if not text_to_send:
        return

    if target_hwnd and user32.GetForegroundWindow() != target_hwnd and user32.IsWindow(target_hwnd):
        focus_target_window(target_hwnd)
        time.sleep(0.025)

    # 1. 注入 Unicode 字符串
    inputs_list = []
    for ch in text_to_send:
        code = ord(ch)
        inp_down = INPUT(type=INPUT_KEYBOARD)
        inp_down.u.ki = KEYBDINPUT(wVk=0, wScan=code, dwFlags=KEYEVENTF_UNICODE, time=0, dwExtraInfo=0)
        inp_up = INPUT(type=INPUT_KEYBOARD)
        inp_up.u.ki = KEYBDINPUT(wVk=0, wScan=code, dwFlags=KEYEVENTF_UNICODE | KEYEVENTF_KEYUP, time=0, dwExtraInfo=0)
        inputs_list.extend([inp_down, inp_up])

    c_inputs = (INPUT * len(inputs_list))(*inputs_list)
    user32.SendInput(len(inputs_list), c_inputs, ctypes.sizeof(INPUT))

    # 2. 成对符号回退光标（左退格）
    if cursor_offset > 0:
        time.sleep(0.02)
        left_inputs = []
        for _ in range(cursor_offset):
            k_down = INPUT(type=INPUT_KEYBOARD)
            k_down.u.ki = KEYBDINPUT(wVk=VK_LEFT, wScan=0, dwFlags=0, time=0, dwExtraInfo=0)
            k_up = INPUT(type=INPUT_KEYBOARD)
            k_up.u.ki = KEYBDINPUT(wVk=VK_LEFT, wScan=0, dwFlags=KEYEVENTF_KEYUP, time=0, dwExtraInfo=0)
            left_inputs.extend([k_down, k_up])

        c_left = (INPUT * len(left_inputs))(*left_inputs)
        user32.SendInput(len(left_inputs), c_left, ctypes.sizeof(INPUT))

def get_caret_anchor() -> tuple:
    fg_hwnd = user32.GetForegroundWindow()
    try:
        gui_info = GUITHREADINFO()
        gui_info.cbSize = ctypes.sizeof(GUITHREADINFO)
        fg_thread = user32.GetWindowThreadProcessId(fg_hwnd, None)

        if fg_thread and user32.GetGUIThreadInfo(fg_thread, ctypes.byref(gui_info)):
            if gui_info.hwndCaret:
                pt = wintypes.POINT(gui_info.rcCaret.left, gui_info.rcCaret.bottom + 4)
                user32.ClientToScreen(gui_info.hwndCaret, ctypes.byref(pt))
                if pt.x > 0 or pt.y > 0:
                    return pt.x, pt.y, fg_hwnd
    except Exception:
        pass

    pt_cursor = wintypes.POINT()
    user32.GetCursorPos(ctypes.byref(pt_cursor))
    return pt_cursor.x + 14, pt_cursor.y + 18, fg_hwnd

# ==============================================================================
# 4. 独立低级键盘钩子线程 (彻底隔离 UI 渲染延迟，杜绝 Windows 超时摘除钩子)
# ==============================================================================
g_hook_capture_grid = False
g_hook_event_queue = queue.SimpleQueue()
g_swallowed_vks = set()

INTERCEPT_VKS = {
    0x1B: "esc",    # Escape
    0x0D: "enter",  # Return
    0x20: "space",  # Space
    0x26: "up",     # Up
    0x28: "down",   # Down
    0x25: "left",   # Left
    0x27: "right",  # Right
}

def _low_level_keyboard_proc(nCode, wParam, lParam):
    global g_hook_capture_grid, g_swallowed_vks
    if nCode >= 0:
        kb = KBDLLHOOKSTRUCT.from_address(lParam)
        vk = kb.vkCode

        if vk in INTERCEPT_VKS:
            if wParam in (WM_KEYDOWN, WM_SYSKEYDOWN):
                if g_hook_capture_grid:
                    g_swallowed_vks.add(vk)
                    g_hook_event_queue.put(INTERCEPT_VKS[vk])
                    return 1
            elif wParam in (WM_KEYUP, WM_SYSKEYUP):
                if vk in g_swallowed_vks:
                    g_swallowed_vks.discard(vk)
                    return 1

    return user32.CallNextHookEx(None, nCode, wParam, lParam)

# 保持全局强引用防止 C 回调函数被 Python GC 回收
HOOK_PROC_DELEGATE = HOOKPROC(_low_level_keyboard_proc)

class KeyboardHookWorker:
    def __init__(self):
        self.thread = None
        self.thread_id = 0
        self.hook_handle = None
        self._ready_event = threading.Event()

    def start(self):
        if self.thread and self.thread.is_alive():
            return
        self._ready_event.clear()
        self.thread = threading.Thread(target=self._run_loop, name="SymbolHookThread", daemon=True)
        self.thread.start()
        self._ready_event.wait(timeout=0.5)

    def _run_loop(self):
        self.thread_id = kernel32.GetCurrentThreadId()
        # 对于 WH_KEYBOARD_LL (dwThreadId=0)，hMod 传入 None 最安全且完全免疫 ASLR 基址问题
        self.hook_handle = user32.SetWindowsHookExW(WH_KEYBOARD_LL, HOOK_PROC_DELEGATE, None, 0)
        if not self.hook_handle:
            h_mod = kernel32.GetModuleHandleW(None)
            self.hook_handle = user32.SetWindowsHookExW(WH_KEYBOARD_LL, HOOK_PROC_DELEGATE, h_mod, 0)

        self._ready_event.set()
        if not self.hook_handle:
            return

        msg = wintypes.MSG()
        try:
            while user32.GetMessageW(ctypes.byref(msg), None, 0, 0) > 0:
                user32.TranslateMessage(ctypes.byref(msg))
                user32.DispatchMessageW(ctypes.byref(msg))
        finally:
            if self.hook_handle:
                user32.UnhookWindowsHookEx(self.hook_handle)
                self.hook_handle = None

    def stop(self):
        global g_hook_capture_grid
        g_hook_capture_grid = False
        if self.thread_id:
            try:
                user32.PostThreadMessageW(self.thread_id, WM_QUIT, 0, 0)
            except Exception:
                pass
            self.thread_id = 0

# ==============================================================================
# 5. 亮色亚克力水晶单页面板管理器
# ==============================================================================
class SymbolPaletteApp:
    def __init__(self, target_hwnd: int = 0, caret_x=None, caret_y=None):
        global g_hook_capture_grid

        try:
            ctypes.windll.shcore.SetProcessDpiAwareness(1)
        except Exception:
            pass

        self.root = tk.Tk()
        self.root.title(WINDOW_TITLE)
        self.root.overrideredirect(True)
        self.root.attributes("-topmost", True)
        self.root.attributes("-alpha", 0.94)
        self.root.protocol("WM_DELETE_WINDOW", self.safe_destroy)

        self.pages_config = load_pages_config()
        self.current_page = 0
        self.selected_row = 0
        self.selected_col = 0
        self.mode = "grid"             # "grid", "custom_script", "edit_mode", "closing"
        self.script_target = "super"

        self.swap_source = None
        self.editing_slot = None
        self._destroyed = False

        # 4行 x 8列 几何尺寸
        self.cell_w = 46
        self.cell_h = 40
        self.spacing = 6
        self.pad_x = 14
        self.pad_top = 44
        self.pad_bottom = 28

        self.grid_rows = 4
        self.grid_cols = 8

        self.win_w = self.pad_x * 2 + (self.grid_cols * self.cell_w) + ((self.grid_cols - 1) * self.spacing)
        self.win_h = self.pad_top + self.pad_bottom + (self.grid_rows * self.cell_h) + ((self.grid_rows - 1) * self.spacing)

        # 捕获启动时的真实目标输入窗口与锚点坐标
        detected_x, detected_y, detected_hwnd = get_caret_anchor()
        self.target_hwnd = target_hwnd if (target_hwnd and user32.IsWindow(target_hwnd)) else detected_hwnd
        anchor_x = caret_x if caret_x is not None else detected_x
        anchor_y = caret_y if caret_y is not None else detected_y

        screen_w = self.root.winfo_screenwidth()
        screen_h = self.root.winfo_screenheight()

        pos_x = anchor_x
        pos_y = anchor_y
        if pos_x + self.win_w > screen_w - 12:
            pos_x = screen_w - self.win_w - 12
        if pos_x < 12:
            pos_x = 12

        if pos_y + self.win_h > screen_h - 12:
            pos_y = anchor_y - self.win_h - 26
        if pos_y < 12:
            pos_y = 12

        self.root.geometry(f"{self.win_w}x{self.win_h}+{pos_x}+{pos_y}")
        self.root.configure(bg="#F1F3F9")

        # 设置 WS_EX_NOACTIVATE 避免点击抢占输入框焦点
        self.apply_no_activate()

        self.canvas = tk.Canvas(
            self.root,
            width=self.win_w,
            height=self.win_h,
            bg="#F1F3F9",
            highlightthickness=0
        )
        self.canvas.pack(fill="both", expand=True)

        # 字体
        self.font_btn = tkFont.Font(family="Segoe UI", size=8, weight="bold")
        self.font_title = tkFont.Font(family="Segoe UI", size=9, weight="bold")
        self.font_symbol = tkFont.Font(family="Segoe UI Symbol", size=14, weight="bold")
        self.font_symbol_pair = tkFont.Font(family="Segoe UI Symbol", size=10, weight="bold")
        self.font_symbol_sel = tkFont.Font(family="Segoe UI Symbol", size=15, weight="bold")
        self.font_tip = tkFont.Font(family="Segoe UI", size=8)

        # 自定义角标输入框
        self.entry_var = tk.StringVar()
        self.entry_var.trace_add("write", self.on_custom_input_change)
        self.custom_entry = tk.Entry(
            self.root,
            textvariable=self.entry_var,
            font=("Segoe UI", 12, "bold"),
            justify="center",
            bg="#FFFFFF",
            fg="#1E293B",
            relief="solid",
            bd=1,
            highlightcolor="#0288D1",
            highlightthickness=2
        )
        self.custom_entry.bind("<Return>", lambda e: self.commit_selection())
        self.custom_entry.bind("<Escape>", lambda e: self.exit_custom_mode())

        # 详细修改卡片
        self.edit_frame = tk.Frame(self.root, bg="#FFFFFF", bd=1, relief="solid", highlightthickness=1, highlightbackground="#0288D1")
        self.init_edit_frame_widgets()

        # 事件监听
        self.root.bind("<Key>", self.on_key_press)
        self.canvas.bind("<Motion>", self.on_mouse_move)
        self.canvas.bind("<Button-1>", self.on_mouse_click)
        self.canvas.bind("<Button-3>", self.on_mouse_right_click)

        # 启动独立后台钩子线程并激活 grid 拦截
        self.hook_worker = KeyboardHookWorker()
        self.hook_worker.start()
        g_hook_capture_grid = True
        atexit.register(self.hook_worker.stop)

        # 10ms 高频轮询无锁按键事件队列
        self.root.after(10, self.poll_hook_queue)

        # 10秒无操作自毁定时器
        self.auto_close_id = self.root.after(10000, self.safe_destroy)

        self.render()

    def apply_no_activate(self):
        self.root.update_idletasks()
        hwnd = user32.GetParent(self.root.winfo_id())
        if not hwnd:
            hwnd = self.root.winfo_id()
        self.panel_hwnd = hwnd
        GWL_EXSTYLE = -20
        WS_EX_NOACTIVATE = 0x08000000
        WS_EX_TOPMOST = 0x00000008
        WS_EX_TOOLWINDOW = 0x00000080
        style = user32.GetWindowLongW(hwnd, GWL_EXSTYLE)
        user32.SetWindowLongW(hwnd, GWL_EXSTYLE, style | WS_EX_NOACTIVATE | WS_EX_TOPMOST | WS_EX_TOOLWINDOW)

    def set_hook_enabled(self, enabled: bool):
        global g_hook_capture_grid
        g_hook_capture_grid = enabled

    def poll_hook_queue(self):
        if self._destroyed:
            return
        try:
            while True:
                action = g_hook_event_queue.get_nowait()
                if self.mode != "grid":
                    continue
                if action == "esc":
                    self.safe_destroy()
                    return
                elif action in ("enter", "space"):
                    self.commit_selection()
                    return
                elif action == "up":
                    self.move_selection(-1, 0)
                elif action == "down":
                    self.move_selection(1, 0)
                elif action == "left":
                    self.move_selection(0, -1)
                elif action == "right":
                    self.move_selection(0, 1)
        except queue.Empty:
            pass

        if not self._destroyed:
            self.root.after(10, self.poll_hook_queue)

    def reset_timer(self):
        if self.mode in ("edit_mode", "closing") or self._destroyed:
            return
        if self.auto_close_id:
            try:
                self.root.after_cancel(self.auto_close_id)
            except Exception:
                pass
        self.auto_close_id = self.root.after(10000, self.safe_destroy)

    def safe_destroy(self):
        if self._destroyed:
            return
        self._destroyed = True
        self.mode = "closing"
        self.set_hook_enabled(False)
        if getattr(self, "hook_worker", None):
            self.hook_worker.stop()
        release_single_instance_mutex()
        try:
            self.root.destroy()
        except Exception:
            pass

    def move_selection(self, dr, dc):
        if self.mode != "grid":
            return
        self.reset_timer()
        self.selected_row = (self.selected_row + dr) % self.grid_rows
        self.selected_col = (self.selected_col + dc) % self.grid_cols
        self.render()

    def init_edit_frame_widgets(self):
        title_lbl = tk.Label(self.edit_frame, text="Customize Symbol", font=("Segoe UI", 9, "bold"), bg="#FFFFFF", fg="#1E293B")
        title_lbl.pack(pady=(6, 4))

        form_frame = tk.Frame(self.edit_frame, bg="#FFFFFF")
        form_frame.pack(padx=10, pady=2)

        tk.Label(form_frame, text="Display Name:", font=("Segoe UI", 8), bg="#FFFFFF", fg="#64748B").grid(row=0, column=0, sticky="w", pady=2)
        self.edit_disp_entry = tk.Entry(form_frame, font=("Segoe UI", 9), width=14, bd=1, relief="solid")
        self.edit_disp_entry.grid(row=0, column=1, pady=2, padx=(4, 0))

        tk.Label(form_frame, text="Output Text:", font=("Segoe UI", 8), bg="#FFFFFF", fg="#64748B").grid(row=1, column=0, sticky="w", pady=2)
        self.edit_out_entry = tk.Entry(form_frame, font=("Segoe UI", 9), width=14, bd=1, relief="solid")
        self.edit_out_entry.grid(row=1, column=1, pady=2, padx=(4, 0))

        tk.Label(form_frame, text="Cursor Offset:", font=("Segoe UI", 8), bg="#FFFFFF", fg="#64748B").grid(row=2, column=0, sticky="w", pady=2)
        self.edit_offset_entry = tk.Entry(form_frame, font=("Segoe UI", 9), width=14, bd=1, relief="solid")
        self.edit_offset_entry.grid(row=2, column=1, pady=2, padx=(4, 0))

        btn_box = tk.Frame(self.edit_frame, bg="#FFFFFF")
        btn_box.pack(pady=(6, 8))

        save_btn = tk.Button(btn_box, text="Save", font=("Segoe UI", 8, "bold"), bg="#0288D1", fg="#FFFFFF", relief="flat", padx=10, command=self.save_slot_edit)
        save_btn.pack(side="left", padx=4)

        cancel_btn = tk.Button(btn_box, text="Cancel", font=("Segoe UI", 8), bg="#E2E8F0", fg="#475569", relief="flat", padx=8, command=self.close_slot_edit)
        cancel_btn.pack(side="left", padx=4)

    def draw_round_rect(self, x1, y1, x2, y2, radius=10, **kwargs):
        points = [
            x1 + radius, y1,
            x2 - radius, y1,
            x2, y1,
            x2, y1 + radius,
            x2, y2 - radius,
            x2, y2,
            x2 - radius, y2,
            x1 + radius, y2,
            x1, y2,
            x1, y2 - radius,
            x1, y1 + radius,
            x1, y1
        ]
        return self.canvas.create_polygon(points, smooth=True, **kwargs)

    def render(self):
        if self._destroyed:
            return
        self.canvas.delete("all")
        w, h = self.win_w, self.win_h

        # 1. 冰晶浅色亚克力底板
        self.draw_round_rect(2, 2, w - 2, h - 2, radius=16, fill="#FBFBFE", outline="#DCE2EE", width=1.5)

        # 2. 顶部棱镜折射渐变光条
        seg = (w - 48) / 3
        x_start = 24
        self.canvas.create_line(x_start, 2, x_start + seg, 2, fill="#FFA726", width=2)
        self.canvas.create_line(x_start + seg, 2, x_start + seg * 2, 2, fill="#FF4081", width=2)
        self.canvas.create_line(x_start + seg * 2, 2, x_start + seg * 3, 2, fill="#00E5FF", width=2)

        if self.mode == "custom_script":
            self.render_custom_mode()
        else:
            self.render_grid_mode()

    def render_grid_mode(self):
        w, h = self.win_w, self.win_h
        self.custom_entry.place_forget()

        if self.mode == "edit_mode":
            self.draw_round_rect(12, 13, 62, 31, radius=5, fill="#E0F2FE", outline="#0288D1", width=1)
            self.canvas.create_text(37, 22, text="✓ Done", font=self.font_btn, fill="#0288D1")

            self.draw_round_rect(68, 13, 114, 31, radius=5, fill="#F1F5F9", outline="#CBD5E1", width=1)
            self.canvas.create_text(91, 22, text="+ Add", font=self.font_btn, fill="#475569")

            self.canvas.create_text(122, 22, text="Edit Mode", font=self.font_title, fill="#E65100", anchor="w")
        else:
            self.draw_round_rect(12, 13, 60, 31, radius=5, fill="#F1F5F9", outline="#CBD5E1", width=1)
            self.canvas.create_text(36, 22, text="⚙ Edit", font=self.font_btn, fill="#64748B")

            self.canvas.create_text(68, 22, text="Symbol Palette", font=self.font_title, fill="#374151", anchor="w")

        page_items = self.pages_config[0]

        for r in range(self.grid_rows):
            for c in range(self.grid_cols):
                item = page_items[r][c]
                disp_text = item["disp"]
                cx = self.pad_x + c * (self.cell_w + self.spacing)
                cy = self.pad_top + r * (self.cell_h + self.spacing)

                is_cursor_selected = (r == self.selected_row and c == self.selected_col)
                is_swap_source = (self.swap_source == (r, c))
                col_accent = COLUMN_COLORS[c % len(COLUMN_COLORS)]

                font_to_use = self.font_symbol_pair if len(disp_text) > 1 else self.font_symbol
                if is_cursor_selected:
                    font_to_use = self.font_symbol_sel

                if is_swap_source:
                    self.draw_round_rect(
                        cx, cy, cx + self.cell_w, cy + self.cell_h,
                        radius=8,
                        fill="#FCE4EC",
                        outline="#E91E63",
                        width=2.5
                    )
                    self.canvas.create_text(
                        cx + self.cell_w // 2, cy + self.cell_h // 2,
                        text=disp_text,
                        font=font_to_use,
                        fill="#E91E63"
                    )
                elif is_cursor_selected:
                    self.draw_round_rect(
                        cx, cy, cx + self.cell_w, cy + self.cell_h,
                        radius=8,
                        fill="#FFF3E0",
                        outline=col_accent,
                        width=2.5
                    )
                    self.canvas.create_text(
                        cx + self.cell_w // 2, cy + self.cell_h // 2,
                        text=disp_text,
                        font=font_to_use,
                        fill=col_accent
                    )
                else:
                    self.draw_round_rect(
                        cx, cy, cx + self.cell_w, cy + self.cell_h,
                        radius=8,
                        fill="#EEF2F6",
                        outline="#E2E8F0",
                        width=1
                    )
                    self.canvas.create_text(
                        cx + self.cell_w // 2, cy + self.cell_h // 2,
                        text=disp_text,
                        font=font_to_use,
                        fill=col_accent
                    )

        if self.mode == "edit_mode":
            bottom_hint = "Click 2 to Swap | Right-Click to Edit | '+ Add' Top"
        else:
            bottom_hint = "Enter / Space Confirm  |  Click to Send  |  10s Auto Close"

        self.canvas.create_text(
            w // 2, h - 14,
            text=bottom_hint,
            font=self.font_tip,
            fill="#94A3B8",
            anchor="center"
        )

    def render_custom_mode(self):
        w, h = self.win_w, self.win_h
        title_text = "Custom Superscript (xⁿ)" if self.script_target == "super" else "Custom Subscript (xₙ)"
        accent_color = "#E65100" if self.script_target == "super" else "#00897B"

        self.canvas.create_text(
            self.pad_x + 4, 22,
            text=title_text,
            font=self.font_title,
            fill=accent_color,
            anchor="w"
        )

        self.canvas.create_text(
            w // 2, 54,
            text="Type characters below (e.g. 2, 3, +, -, n):",
            font=self.font_tip,
            fill="#64748B",
            anchor="center"
        )

        entry_w = 170
        entry_h = 30
        self.custom_entry.place(x=(w - entry_w) // 2, y=72, width=entry_w, height=entry_h)
        focus_target_window(self.panel_hwnd)
        self.custom_entry.focus_set()

        raw_val = self.entry_var.get()
        converted = convert_to_superscript(raw_val) if self.script_target == "super" else convert_to_subscript(raw_val)
        preview_text = converted if converted else "(empty)"

        self.draw_round_rect(
            (w - 200) // 2, 118, (w + 200) // 2, 170,
            radius=9, fill="#EEF2F6", outline="#CBD5E1", width=1
        )
        self.canvas.create_text(
            w // 2, 132,
            text="Real-time Preview",
            font=self.font_tip,
            fill="#94A3B8",
            anchor="center"
        )
        self.canvas.create_text(
            w // 2, 154,
            text=preview_text,
            font=("Segoe UI Symbol", 16, "bold"),
            fill=accent_color,
            anchor="center"
        )

        self.canvas.create_text(
            w // 2, h - 14,
            text="Enter Send  |  Esc Cancel",
            font=self.font_tip,
            fill="#94A3B8",
            anchor="center"
        )

    def on_custom_input_change(self, *args):
        self.reset_timer()
        if self.mode == "custom_script":
            self.render()

    def enter_custom_mode(self, target_type: str):
        self.mode = "custom_script"
        self.set_hook_enabled(False)
        self.script_target = target_type
        self.entry_var.set("")
        self.render()

    def exit_custom_mode(self):
        self.mode = "grid"
        self.set_hook_enabled(True)
        self.reset_timer()
        self.render()

    def toggle_edit_mode(self):
        if self.mode == "edit_mode":
            self.mode = "grid"
            self.set_hook_enabled(True)
            self.swap_source = None
            self.close_slot_edit()
            self.reset_timer()
        else:
            self.mode = "edit_mode"
            self.set_hook_enabled(False)
            self.swap_source = None
            if self.auto_close_id:
                try:
                    self.root.after_cancel(self.auto_close_id)
                except Exception:
                    pass
        self.render()

    def open_slot_edit(self, r, c):
        self.editing_slot = (r, c)
        item = self.pages_config[0][r][c]

        self.edit_disp_entry.delete(0, tk.END)
        self.edit_disp_entry.insert(0, item.get("disp", ""))

        self.edit_out_entry.delete(0, tk.END)
        self.edit_out_entry.insert(0, item.get("out", item.get("disp", "")))

        self.edit_offset_entry.delete(0, tk.END)
        self.edit_offset_entry.insert(0, str(item.get("offset", 0)))

        frame_w = 210
        frame_h = 138
        self.edit_frame.place(x=(self.win_w - frame_w) // 2, y=(self.win_h - frame_h) // 2, width=frame_w, height=frame_h)
        focus_target_window(self.panel_hwnd)
        self.edit_disp_entry.focus_set()

    def close_slot_edit(self):
        self.edit_frame.place_forget()
        self.editing_slot = None

    def save_slot_edit(self):
        if not self.editing_slot:
            return
        r, c = self.editing_slot
        disp = self.edit_disp_entry.get().strip()
        out = self.edit_out_entry.get().strip()
        try:
            offset = int(self.edit_offset_entry.get().strip())
        except Exception:
            offset = 0

        if disp:
            self.pages_config[0][r][c] = {
                "disp": disp,
                "out": out if out else disp,
                "offset": offset
            }
            save_pages_config(self.pages_config)

        self.close_slot_edit()
        self.render()

    def commit_selection(self):
        if self.mode == "closing" or self._destroyed:
            return

        saved_hwnd = self.target_hwnd

        if self.mode == "custom_script":
            self.mode = "closing"
            self.set_hook_enabled(False)
            raw_val = self.entry_var.get()
            converted = convert_to_superscript(raw_val) if self.script_target == "super" else convert_to_subscript(raw_val)
            self.root.withdraw()
            self.root.update()
            if converted:
                send_text_and_offset(converted, saved_hwnd, 0)
            self.safe_destroy()
            return

        item = self.pages_config[0][self.selected_row][self.selected_col]
        if "act" in item:
            if item["act"] == "custom_super":
                self.enter_custom_mode("super")
                return
            elif item["act"] == "custom_sub":
                self.enter_custom_mode("sub")
                return

        self.mode = "closing"
        self.set_hook_enabled(False)
        out_text = item["out"]
        offset = item.get("offset", 0)

        self.root.withdraw()
        self.root.update()
        send_text_and_offset(out_text, saved_hwnd, offset)
        self.safe_destroy()

    def on_key_press(self, event):
        self.reset_timer()
        k = event.keysym

        if self.mode == "custom_script":
            if k == "Escape":
                self.exit_custom_mode()
                return
            elif k in ("Return", "KP_Enter"):
                self.commit_selection()
                return
            return

        if self.mode == "edit_mode":
            if k == "Escape":
                if self.edit_frame.winfo_ismapped():
                    self.close_slot_edit()
                else:
                    self.toggle_edit_mode()
                return

        if k == "Escape":
            self.safe_destroy()
            return
        elif k in ("Return", "KP_Enter", "space"):
            self.commit_selection()
            return
        elif k == "Up":
            self.move_selection(-1, 0)
        elif k == "Down":
            self.move_selection(1, 0)
        elif k == "Left":
            self.move_selection(0, -1)
        elif k == "Right":
            self.move_selection(0, 1)

    def on_mouse_move(self, event):
        self.reset_timer()
        if self.mode not in ("grid", "edit_mode"):
            return
        mx, my = event.x, event.y
        for r in range(self.grid_rows):
            for c in range(self.grid_cols):
                cx = self.pad_x + c * (self.cell_w + self.spacing)
                cy = self.pad_top + r * (self.cell_h + self.spacing)
                if cx <= mx <= cx + self.cell_w and cy <= my <= cy + self.cell_h:
                    if self.selected_row != r or self.selected_col != c:
                        self.selected_row = r
                        self.selected_col = c
                        self.render()
                    return

    def on_mouse_click(self, event):
        mx, my = event.x, event.y

        if 12 <= mx <= 62 and 13 <= my <= 31:
            self.toggle_edit_mode()
            return

        if self.mode == "edit_mode" and 68 <= mx <= 114 and 13 <= my <= 31:
            self.open_slot_edit(self.selected_row, self.selected_col)
            return

        for r in range(self.grid_rows):
            for c in range(self.grid_cols):
                cx = self.pad_x + c * (self.cell_w + self.spacing)
                cy = self.pad_top + r * (self.cell_h + self.spacing)
                if cx <= mx <= cx + self.cell_w and cy <= my <= cy + self.cell_h:
                    self.selected_row = r
                    self.selected_col = c

                    if self.mode == "edit_mode":
                        if self.swap_source is None:
                            self.swap_source = (r, c)
                        elif self.swap_source == (r, c):
                            self.swap_source = None
                        else:
                            sr, sc = self.swap_source
                            self.pages_config[0][sr][sc], self.pages_config[0][r][c] = (
                                self.pages_config[0][r][c],
                                self.pages_config[0][sr][sc]
                            )
                            save_pages_config(self.pages_config)
                            self.swap_source = None
                        self.render()
                        return

                    elif self.mode == "grid":
                        self.commit_selection()
                        return

    def on_mouse_right_click(self, event):
        if self.mode != "edit_mode":
            return
        mx, my = event.x, event.y
        for r in range(self.grid_rows):
            for c in range(self.grid_cols):
                cx = self.pad_x + c * (self.cell_w + self.spacing)
                cy = self.pad_top + r * (self.cell_h + self.spacing)
                if cx <= mx <= cx + self.cell_w and cy <= my <= cy + self.cell_h:
                    self.open_slot_edit(r, c)
                    return

    def run(self):
        self.root.mainloop()

# ==============================================================================
# 6. 启动入口
# ==============================================================================
if __name__ == "__main__":
    parser = argparse.ArgumentParser(add_help=False)
    parser.add_argument("--page", type=int, default=0)
    parser.add_argument("--target-hwnd", type=int, default=0)
    parser.add_argument("--caret-x", type=int, default=None)
    parser.add_argument("--caret-y", type=int, default=None)
    args, _ = parser.parse_known_args()

    acquire_single_instance_and_close_previous()
    app = SymbolPaletteApp(
        target_hwnd=args.target_hwnd,
        caret_x=args.caret_x,
        caret_y=args.caret_y
    )
    app.run()
````

---

### 38. `Z-Modules\symbol-input\symbols_config.json`

* **文件名**：`symbols_config.json`
* **相对路径**：`Z-Modules\symbol-input\symbols_config.json`
* **绝对路径**：`C:\Users\raymond\Desktop\Hotkey-R\Z-Modules\symbol-input\symbols_config.json`
* **文件类型**：JSON 配置文件 (`.json`)
* **代码行数**：146 行

````json
[
  [
    [
      {
        "disp": "，cn",
        "out": "，",
        "offset": 0
      },
      {
        "disp": "。cn",
        "out": "。",
        "offset": 0
      },
      {
        "disp": "、cn",
        "out": "、",
        "offset": 0
      },
      {
        "disp": "《》",
        "out": "《》",
        "offset": 1
      },
      {
        "disp": "—",
        "out": "—"
      },
      {
        "disp": "•",
        "out": "•"
      },
      {
        "disp": "≥",
        "out": "≥"
      },
      {
        "disp": "≤",
        "out": "≤"
      }
    ],
    [
      {
        "disp": "⇒",
        "out": "⇒"
      },
      {
        "disp": "⇐",
        "out": "⇐"
      },
      {
        "disp": "↔",
        "out": "↔"
      },
      {
        "disp": "←",
        "out": "←"
      },
      {
        "disp": "↑",
        "out": "↑"
      },
      {
        "disp": "↓",
        "out": "↓"
      },
      {
        "disp": "→",
        "out": "→"
      },
      {
        "disp": "℃",
        "out": "℃"
      }
    ],
    [
      {
        "disp": "xⁿ",
        "act": "custom_super"
      },
      {
        "disp": "xₙ",
        "act": "custom_sub"
      },
      {
        "disp": "ⁿ",
        "out": "ⁿ"
      },
      {
        "disp": "²",
        "out": "²"
      },
      {
        "disp": "³",
        "out": "³"
      },
      {
        "disp": "§",
        "out": "§"
      },
      {
        "disp": "✓",
        "out": "✓"
      },
      {
        "disp": "✗",
        "out": "✗"
      }
    ],
    [
      {
        "disp": "“ ”",
        "out": "“”",
        "offset": 1
      },
      {
        "disp": "‘ ’",
        "out": "‘’",
        "offset": 1
      },
      {
        "disp": "×",
        "out": "×"
      },
      {
        "disp": "±",
        "out": "±"
      },
      {
        "disp": "°",
        "out": "°"
      },
      {
        "disp": "√",
        "out": "√"
      },
      {
        "disp": "≈",
        "out": "≈"
      },
      {
        "disp": "≠",
        "out": "≠"
      }
    ]
  ]
]
````

---
