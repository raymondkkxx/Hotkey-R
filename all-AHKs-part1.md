# Hotkey-R Codebase — 第 1/3 卷 (完整模块化代码归档)

> **生成时间**：2027-01-03 00:25:53  
> **根目录位置**：`C:\Users\raymond\Desktop\Hotkey-R`  
> **当前分卷**：`all-AHKs-part1.md`（序号 **01 ~ 38** | **38** 个文件 | **10754** 行 | 源码大小 **457.1 KB**）  
> **全局总计**：共 **3** 卷 | **129** 个模块与脚本 | 总行数：**40473** 行 | 源码总大小：**1522.33 KB**  

---

## 📦 分卷总览 (Volume Map)

| 分卷 | 文件名 | 序号范围 | 文件数 | 代码行数 | 源码大小 (KB) |
| :---: | :--- | :---: | :---: | :---: | :---: |
| 1/3 | `all-AHKs-part1.md` **(当前卷)** | 01 ~ 38 | 38 | 10754 | 457.1 |
| 2/3 | `all-AHKs-part2.md` | 39 ~ 76 | 38 | 14870 | 537.37 |
| 3/3 | `all-AHKs-part3.md` | 77 ~ 129 | 53 | 14849 | 527.85 |

---

## 📑 本卷模块与文件索引 (Part 1/3)

| 序号 | 文件名 | 相对路径 | 文件类型 | 大小 (KB) | 代码行数 |
| :---: | :--- | :--- | :---: | :---: | :---: |
| 01 | `Hotkey-R.ahk` | `Hotkey-R.ahk` | AutoHotkey 脚本 | 5.82 | 146 |
| 02 | `Paths.ahk` | `Z-Config\Paths.ahk` | AutoHotkey 脚本 | 23.8 | 409 |
| 03 | `Settings.ahk` | `Z-Config\Settings.ahk` | AutoHotkey 脚本 | 25.82 | 434 |
| 04 | `SiteConfigs.ahk` | `Z-Config\SiteConfigs.ahk` | AutoHotkey 脚本 | 11.48 | 162 |
| 05 | `launcher_configs.json` | `Z-Config\launcher_configs.json` | JSON 配置文件 | 0.89 | 42 |
| 06 | `pwa_configs.json` | `Z-Config\pwa_configs.json` | JSON 配置文件 | 2.52 | 121 |
| 07 | `HttpHelper.ahk` | `Z-Lib\HttpHelper.ahk` | AutoHotkey 脚本 | 4.28 | 105 |
| 08 | `MultiTap.ahk` | `Z-Lib\MultiTap.ahk` | AutoHotkey 脚本 | 2.93 | 86 |
| 09 | `RadialCluster.ahk` | `Z-Lib\RadialCluster.ahk` | AutoHotkey 脚本 | 24.28 | 293 |
| 10 | `SysUtils.ahk` | `Z-Lib\SysUtils.ahk` | AutoHotkey 脚本 | 52.13 | 1296 |
| 11 | `WindowCycle.ahk` | `Z-Lib\WindowCycle.ahk` | AutoHotkey 脚本 | 49.63 | 1293 |
| 12 | `RcAliases.ahk` | `Z-Lib\radialcluster\RcAliases.ahk` | AutoHotkey 脚本 | 12.21 | 155 |
| 13 | `RcController.ahk` | `Z-Lib\radialcluster\RcController.ahk` | AutoHotkey 脚本 | 8.87 | 254 |
| 14 | `RcGdipRenderer.ahk` | `Z-Lib\radialcluster\RcGdipRenderer.ahk` | AutoHotkey 脚本 | 14.12 | 330 |
| 15 | `RcHotkeys.ahk` | `Z-Lib\radialcluster\RcHotkeys.ahk` | AutoHotkey 脚本 | 1.84 | 50 |
| 16 | `RcInteraction.ahk` | `Z-Lib\radialcluster\RcInteraction.ahk` | AutoHotkey 脚本 | 8.88 | 210 |
| 17 | `RcItem.ahk` | `Z-Lib\radialcluster\RcItem.ahk` | AutoHotkey 脚本 | 1.66 | 50 |
| 18 | `RcLayout.ahk` | `Z-Lib\radialcluster\RcLayout.ahk` | AutoHotkey 脚本 | 2.75 | 78 |
| 19 | `RcState.ahk` | `Z-Lib\radialcluster\RcState.ahk` | AutoHotkey 脚本 | 5.96 | 153 |
| 20 | `ClipboardWatcher.ahk` | `Z-Modules\ClipboardWatcher.ahk` | AutoHotkey 脚本 | 20.78 | 526 |
| 21 | `ExternalTools.ahk` | `Z-Modules\ExternalTools.ahk` | AutoHotkey 脚本 | 0.79 | 14 |
| 22 | `FastEscCloseMonitorWindows.ahk` | `Z-Modules\FastEscCloseMonitorWindows.ahk` | AutoHotkey 脚本 | 10.09 | 269 |
| 23 | `Hotkeys.ahk` | `Z-Modules\Hotkeys.ahk` | AutoHotkey 脚本 | 0.86 | 17 |
| 24 | `LauncherManager.ahk` | `Z-Modules\LauncherManager.ahk` | AutoHotkey 脚本 | 6.57 | 192 |
| 25 | `NewsManager.ahk` | `Z-Modules\NewsManager.ahk` | AutoHotkey 脚本 | 15.02 | 401 |
| 26 | `PWAManager.ahk` | `Z-Modules\PWAManager.ahk` | AutoHotkey 脚本 | 4.55 | 72 |
| 27 | `PasteImageManager.ahk` | `Z-Modules\PasteImageManager.ahk` | AutoHotkey 脚本 | 12.09 | 323 |
| 28 | `PinnedClusterManager.ahk` | `Z-Modules\PinnedClusterManager.ahk` | AutoHotkey 脚本 | 14.28 | 377 |
| 29 | `PromptManager.ahk` | `Z-Modules\PromptManager.ahk` | AutoHotkey 脚本 | 11.8 | 322 |
| 30 | `SiteSearch.ahk` | `Z-Modules\SiteSearch.ahk` | AutoHotkey 脚本 | 0.9 | 15 |
| 31 | `TranslateService.ahk` | `Z-Modules\TranslateService.ahk` | AutoHotkey 脚本 | 9.53 | 294 |
| 32 | `WindowListManager.ahk` | `Z-Modules\WindowListManager.ahk` | AutoHotkey 脚本 | 3.12 | 88 |
| 33 | `WindowTileManager.ahk` | `Z-Modules\WindowTileManager.ahk` | AutoHotkey 脚本 | 11.1 | 146 |
| 34 | `code-pack.ahk` | `Z-Modules\code-pack.ahk` | AutoHotkey 脚本 | 9.21 | 233 |
| 35 | `notification_server.py` | `Z-Modules\notification_server.py` | Python 脚本 | 21.82 | 576 |
| 36 | `pinned_cluster_config.json` | `Z-Modules\pinned_cluster_config.json` | JSON 配置文件 | 0.03 | 3 |
| 37 | `pinned_cluster_server.py` | `Z-Modules\pinned_cluster_server.py` | Python 脚本 | 44.63 | 1215 |
| 38 | `window_list_config.json` | `Z-Modules\window_list_config.json` | JSON 配置文件 | 0.05 | 4 |

---

## 💻 本卷代码正文详情 (Part 1/3)

### 01. `Hotkey-R.ahk`

* **文件名**：`Hotkey-R.ahk`
* **相对路径**：`Hotkey-R.ahk`
* **绝对路径**：`C:\Users\raymond\Desktop\Hotkey-R\Hotkey-R.ahk`
* **文件类型**：AutoHotkey 脚本 (`.ahk`)
* **代码行数**：146 行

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
````

---

### 02. `Z-Config\Paths.ahk`

* **文件名**：`Paths.ahk`
* **相对路径**：`Z-Config\Paths.ahk`
* **绝对路径**：`C:\Users\raymond\Desktop\Hotkey-R\Z-Config\Paths.ahk`
* **文件类型**：AutoHotkey 脚本 (`.ahk`)
* **代码行数**：409 行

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

global PATH_GoogleScholarPromptVbs    := A_ScriptDir "\Z-Python\search-info\search-add-suffix\google-scholar\run_google_scholar_manager.vbs"
global PATH_GoogleScholarPromptBat    := A_ScriptDir "\Z-Python\search-info\search-add-suffix\google-scholar\run_google_scholar_manager.bat"
global PATH_GoogleScholarEditor       := A_ScriptDir "\Z-Python\search-info\search-add-suffix\google-scholar\google_scholar_prompt_manager.py"
global PATH_GoogleScholarActivePrompt := A_ScriptDir "\Z-Python\search-info\search-add-suffix\google-scholar\active_prompt.txt"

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

; --- Anna's Archive (已替换为 WeLib) 电子书搜索专属管理器路径配置 ---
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
global URL_Gemini              := "https://gemini.google.com/app"
global URL_Claude              := "https://claude.ai/new"
global URL_ChatGPT             := "https://chatgpt.com/"
global URL_GoogleLens          := "https://lens.google.com/"
global URL_GoogleScholar       := "https://scholar.google.com/"
global URL_GoogleScholarSearch := "https://scholar.google.com/scholar?hl=en&as_sdt=0%2C5&q={q}"
global URL_Cnki                := "https://www.cnki.net/"
global URL_CnkiSearch          := "https://kns.cnki.net/kns8s/defaultresult/index?crossids=YSTT4HG0%2CLSTPFY1C%2CEMRPGLPA%2CJUP3MUPD%2CMPMFIG1A%2CWQ0UVIAA%2CBLZOG7CK%2CPWFIRAGL%2CNLBO1Z6R%2CNN3FJMUV&korder=SU&kw={q}"
global URL_YouGlish            := "https://youglish.com/"
global URL_DouYin              := "https://www.douyin.com/"
global URL_TikTok              := "https://www.tiktok.com/"
global URL_YouTube             := "https://www.youtube.com/"
global URL_Bilibili            := "https://www.bilibili.com/"
global URL_Xiaohongshu         := "https://www.xiaohongshu.com/"
global URL_Github              := "https://github.com/repos?q=owner%3A%40me+sort%3Aupdated"
global URL_GithubTrending      := "https://github.com/trending"
global URL_GiteeProjects       := "https://gitee.com/dashboard/projects"
global URL_Zhihu               := "https://www.zhihu.com/"
global URL_Reddit              := "https://www.reddit.com/"
global URL_GoogleCalendar      := "https://calendar.google.com/calendar/u/0/r?pli=1"
global URL_Yopu                := "https://yopu.co/explore#view=category&subView=artist"
global URL_X                   := "https://x.com/explore"
global URL_Threads             := "https://www.threads.com/?hl=en"
global URL_WPS                 := "https://www.kdocs.cn/?show=all"
global URL_WpsSuji             := "https://suji.wps.cn/"
global URL_WpsDrive            := "https://www.kdocs.cn/mine/605766337559"
global URL_KnowledgeFXG        := "https://en.knowledgefxg.com/"
global URL_ZLibrary            := "https://1lib.sk/"
global URL_Anna                := "https://welib.gl/" ; 替代原 Anna's Archive
global URL_Semiee              := "https://www.semiee.com/"
global URL_Szlcsc              := "https://www.szlcsc.com/"
global URL_SemiconductorKdocs  := "https://www.kdocs.cn/l/chiA9neXsr1C"
global URL_CalcPlot3D          := "https://c3d.libretexts.org/CalcPlot3D/index.html"
global URL_TiRefDesign         := "https://www.ti.com.cn/cn/reference-designs/index.html"
global URL_TiRefDesignSearch   := "https://www.ti.com.cn/cn/reference-designs/index.html#search?keyword={q}"
global URL_BaiduNetdisk        := "https://pan.baidu.com/disk/main#/index?category=all"
global URL_Kubo                := "https://kubb.tv/"
global URL_KuboSearch          := "https://kubb.tv/search/{q}"
global URL_Vidhub              := "https://vidhub.cc/"
global URL_VidhubSearch        := "https://vidhub.cc/vodsearch/-------------.html?wd={q}"
global URL_Az                  := "https://www.aznude.com/"
global URL_AzSearch            := "https://www.aznude.com/search.html?q={q}"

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
global APP_CodePackDir           := A_ScriptDir "\Z-Modules\code-pack"
global APP_CodePackVbs           := A_ScriptDir "\Z-Modules\code-pack\run.vbs"
global APP_CodePacker            := A_ScriptDir "\Z-Modules\code-pack\codes_pack.py"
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
global APP_PasteImageServerPy    := A_ScriptDir "\Z-Modules\paste-image\paste_image_server.py"

global PATH_NewsDir              := A_ScriptDir "\Z-Modules\news"
global PATH_NewsConfig           := A_ScriptDir "\Z-Modules\news\news_config.json"
global PATH_NewsManagerVbs       := A_ScriptDir "\Z-Modules\news\run_news_manager.vbs"
global APP_NewsManagerPy         := A_ScriptDir "\Z-Modules\news\news_manager.py"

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
* **代码行数**：434 行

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
global CFG_CloseSessionDisplayMs    := 3000     ; 关闭/恢复浏览器标签页图标 (close-session.png) 专属保活延时 (ms)：点击后 3 秒无操作自动隐藏面板

; --- 全局环形疏散布局 (12点钟表对称分布，中心死区 ≥90px，图标间距 ≥25px) ---

; [顶部：AI 生产力三核 & 剪贴板图片即时贴图 & 固定置顶锁]
global CFG_PromptManagerOffsetX := -200     ; 独立提示词管理器 (h42)：位于 CopyQ 与 Undo 之间，避免与横向工具栏重叠
global CFG_PromptManagerOffsetY := 30
global CFG_PromptManagerSize    := "w47 h47"
global CFG_PromptOffsetX        := -50     ; 提示词悬浮窗 (h30)：12点钟偏左 (冠顶外圈)
global CFG_PromptOffsetY        := 425
global CFG_PromptSize           := "w89 h30"
global CFG_SnipastePasteOffsetX := -155     ; Snipaste 贴图 (h46)：位于 Gemini 左侧紧邻位置
global CFG_SnipastePasteOffsetY := -155
global CFG_SnipastePasteSize    := "w36 h46"
global CFG_OpenAIOffsetX        := -208      ; OpenAI ChatGPT (h46)：紧邻 Snipaste 贴图右侧与 Gemini 上方，零重叠
global CFG_OpenAIOffsetY        := -104
global CFG_OpenAISize           := "w41 h41"
global CFG_WeChatOffsetX        := -110        ; 微信 (h46)：位于 OpenAI 右侧，剪贴板传入新图片时同步展示
global CFG_WeChatOffsetY        := -154
global CFG_WeChatSize           := "w44 h43"
global CFG_GeminiOffsetX        := -109      ; 原生 Gemini (48x48)：12点钟偏右，与 Prompt 对称并排
global CFG_GeminiOffsetY        := -106
global CFG_GeminiSize           := "w44 h44"
global CFG_ClaudeOffsetX        := -160     ; Claude (cladue.png)：复刻 Gemini 功能，可通过 icon_layout.py 拖动微调
global CFG_ClaudeOffsetY        := -110
global CFG_ClaudeSize           := "w44 h44"
global CFG_PadlockOffsetX       := -63     ; 固定置顶锁 (padlock.png)：位于右上角，紧邻 setting 左侧
global CFG_PadlockOffsetY       := -106
global CFG_PadlockSize          := "w43 h43"

; [聚合多功能全网搜索中心]
global CFG_QuickAllOffsetX      := -109       ; 聚合搜索 (h44)：12点钟正上方核心带
global CFG_QuickAllOffsetY      := -53
global CFG_QuickAllSize         := "w42 h49"

; [截屏与贴图组]
global CFG_PixPinOffsetX        := 79       ; PixPin 截图：11点方向偏内圈
global CFG_PixPinOffsetY        := 88
global CFG_PixPinSize           := "w38 h39"
global CFG_SnipasteOffsetX      := 38       ; Snipaste 贴图：与 PixPin 相邻呼应
global CFG_SnipasteOffsetY      := 86
global CFG_SnipasteSize         := "w33 h42"

; [OCR 文本识别与 MarkText 摘抄组]
global CFG_OcrOffsetX           := 210      ; 位于 PixPin(71) 顺时针外侧，避免重叠
global CFG_OcrOffsetY           := 485
global CFG_OcrSize              := "w41 h44"
global CFG_ExcerptOffsetX       := 120      ; 摘抄图标：位于 OCR(119) 顺时针同轴外侧
global CFG_ExcerptOffsetY       := 85
global CFG_ExcerptSize          := "w34 h44"

; [右上至正右：长/短视频与全网搜索组]
global CFG_YouTubeOffsetX       := 96       ; YouTube (84x84)：11点半至12点方向
global CFG_YouTubeOffsetY       := -50
global CFG_YouTubeSize          := "w89 h37"
global CFG_GithubOffsetX        := -15      ; GitHub 仓库搜索 (h44)：11点方向，与 YouTube 镜像对称
global CFG_GithubOffsetY        := -105
global CFG_GithubSize           := "w47 h44"
global CFG_XOffsetX             := 79       ; X (Twitter) (h44)：12点半方向
global CFG_XOffsetY             := -104
global CFG_XSize                := "w46 h45"
global CFG_TikTokOffsetX        := 40      ; TikTok (h44)：2点方向
global CFG_TikTokOffsetY        := 310
global CFG_TikTokSize           := "w38 h50"
global CFG_RedditOffsetX        := 35       ; Reddit (h44)：2点方向外圈
global CFG_RedditOffsetY        := -102
global CFG_RedditSize           := "w41 h42"
global CFG_DouYinOffsetX        := 51       ; 抖音 (h44)：2点半方向
global CFG_DouYinOffsetY        := -55
global CFG_DouYinSize           := "w38 h42"
global CFG_GoogleOffsetX        := 148      ; Google 搜索 (37x37)：3点半方向
global CFG_GoogleOffsetY        := 32
global CFG_GoogleSize           := "w46 h46"
global CFG_GoogleImageOffsetX   := 200      ; Google 图片 (h52)：4点钟方向
global CFG_GoogleImageOffsetY   := 32
global CFG_GoogleImageSize      := "w46 h46"

global CFG_GoogleLensOffsetX    := -210     ; Google Lens 独立镜头：紧邻 Google 图片内侧 (等间距 54px)
global CFG_GoogleLensOffsetY    := -155
global CFG_GoogleLensSize       := "w45 h45"

; [Edge 与 Firefox 默认引擎浏览器搜索 (紧邻 Google 附近布局)]
global CFG_EdgeOffsetX          := -55      ; Edge 搜索：位于 Google 顺时针外侧
global CFG_EdgeOffsetY          := 85
global CFG_EdgeSize             := "w40 h40"
global CFG_FirefoxOffsetX       := 311      ; Firefox 搜索：位于 Edge 下方，与全网搜索组呼应
global CFG_FirefoxOffsetY       := 640
global CFG_FirefoxSize          := "w43 h44"

; [国内三大电商比价搜索：淘宝、闲鱼、京东 (紧邻 Firefox 右侧顺延布局)]
global CFG_ShoppingOffsetX      := 225      ; 电商搜索 (h44)：紧邻 Firefox(213) 顺延外侧
global CFG_ShoppingOffsetY      := -100
global CFG_ShoppingSize         := "w42 h42"

; [Z-Library 电子书搜索 (紧邻电商搜索右侧顺延布局)]
global CFG_ZLibraryOffsetX      := 169      ; Z-Library (h44)：紧邻 Shopping(203) 右侧顺延
global CFG_ZLibraryOffsetY      := -7
global CFG_ZLibrarySize         := "w87 h36"

; [Anna's Archive 电子书搜索 (紧邻 Z-Library 右侧水平并排，零重叠)]
global CFG_AnnaOffsetX          := 54       ; Anna's Archive (h44)：紧邻 Z-Library(191, -22) 右侧 51px
global CFG_AnnaOffsetY          := -4
global CFG_AnnaSize             := "w105 h36"

; [硬件工程师元器件与芯片资料搜索：半岛小芯 + 立创商城]
global CFG_SemiconductorOffsetX := 155      ; 硬件搜索 (h42)：紧邻 Z-Library 右侧、Shopping 下方空位
global CFG_SemiconductorOffsetY := -170
global CFG_SemiconductorSize    := "w64 h62"

; [TI 参考设计 / PCB 搜索 (pcb.png)：位于悬浮面板右上角，紧邻半导体图标右侧]
global CFG_PcbOffsetX           := 220      ; PCB / TI 参考设计 (h44)：右上角，与 semiconductor 垂直居中对齐
global CFG_PcbOffsetY           := -175
global CFG_PcbSize              := "w45 h66"

; [3D 数学函数绘图：CalcPlot3D (gi + 全选 + 粘贴)]
global CFG_MathOffsetX          := 204      ; CalcPlot3D 数学绘图 (math.png)：位于 Edge 下方、VS Code 右侧空位
global CFG_MathOffsetY          := 87
global CFG_MathSize             := "w56 h44"

global CFG_ZhihuOffsetX         := 176      ; 知乎 (h44)：位于 X 与 TikTok 之间
global CFG_ZhihuOffsetY         := -103
global CFG_ZhihuSize            := "w44 h44"

; [右下至正下：翻译、纯英英英词典与生词本沉淀组]
global CFG_TranslateOffsetX     := -160     ; 中英翻译悬浮窗 (48x48)：5点钟偏外
global CFG_TranslateOffsetY     := -52
global CFG_TranslateSize        := "w51 h46"
global CFG_EnglishDictOffsetX   := -210     ; 纯英英英词典 (48x48)：紧邻中英翻译左侧，保持黄金交互距
global CFG_EnglishDictOffsetY   := -52
global CFG_EnglishDictSize      := "w44 h44"
global CFG_OriginalOffsetX      := -265     ; 原句保存 (48x48)：6点钟正下方
global CFG_OriginalOffsetY      := -55
global CFG_OriginalSize         := "w49 h48"

; [左下至正左：双 TTS 与多模态发音组]
global CFG_KokoroOffsetX        := -210     ; Kokoro TTS (h40)：7点钟方向
global CFG_KokoroOffsetY        := -10
global CFG_KokoroSize           := "w46 h40"
global CFG_ChatTTSOffsetX       := -48      ; ChatTTS (h55)：8点钟方向
global CFG_ChatTTSOffsetY       := 665
global CFG_ChatTTSSize          := "w46 h38"
global CFG_YouGlishOffsetX      := -53      ; YouGlish (h32)：9点钟正左侧
global CFG_YouGlishOffsetY      := 17
global CFG_YouGlishSize         := "w109 h34"

; [左下偏外：本地全文与文件搜索组 (Everything & AnyTXT)]
global CFG_EverythingOffsetX    := -64      ; Everything 悬浮窗 (h40)
global CFG_EverythingOffsetY    := -51
global CFG_EverythingSize       := "w45 h44"
global CFG_AnytxtOffsetX        := -160     ; AnyTxt 悬浮窗 (h40)
global CFG_AnytxtOffsetY        := 670
global CFG_AnytxtSize           := "w29 h29"

; [左上/右上内容社区搜索：Bilibili & 小红书]
global CFG_BilibiliOffsetX      := 187      ; Bilibili (h78)：11点钟方向
global CFG_BilibiliOffsetY      := -50
global CFG_BilibiliSize         := "w75 h37"
global CFG_XiaohongshuOffsetX   := 127      ; 小红书 (h44)：位于 Bilibili 右侧、知乎下方空位
global CFG_XiaohongshuOffsetY   := -102
global CFG_XiaohongshuSize      := "w45 h44"

; [剪贴板极速查找、复制、粘贴、删除退格、撤销重做与当前屏幕窗口列表管理器]
global CFG_PwaOffsetX           := -11      ; Chrome 标签页与 PWA 应用窗口互转 (h44)：位于窗口列表图标左侧
global CFG_PwaOffsetY           := 83
global CFG_PwaSize              := "w44 h44"
global CFG_WindowsListOffsetX   := -155     ; 屏幕窗口列表图标 (h44)：位于复制图标左侧空位
global CFG_WindowsListOffsetY   := 83
global CFG_WindowsListSize      := "w49 h43"
global CFG_FindOffsetX          := -46      ; 查找图标 (find.png, h42)：紧邻复制图标左侧，左键 Ctrl+F 搜索剪贴板文本 / 右键 F3 查找下一个
global CFG_FindOffsetY          := -6
global CFG_FindSize             := "w50 h42"
global CFG_CopyOffsetX          := -75      ; 复制图标 (h44)：紧邻中心偏下左侧
global CFG_CopyOffsetY          := 38
global CFG_CopySize             := "w42 h42"
global CFG_PasteOffsetX         := -28        ; 粘贴图标 (h44)：紧邻复制图标右侧
global CFG_PasteOffsetY         := 39
global CFG_PasteSize            := "w33 h40"
global CFG_BackspaceOffsetX     := 10       ; 删除退格图标 (h44)：位于粘贴图标右侧
global CFG_BackspaceOffsetY     := 35
global CFG_BackspaceSize        := "w39 h47"
global CFG_UndoOffsetX          := -113     ; 撤销/重做图标 (h42)：位于查找图标左侧，左键Undo / 右键Redo
global CFG_UndoOffsetY          := 42
global CFG_UndoSize             := "w36 h34"

; [CopyQ 剪贴板历史管理器]
global CFG_CopyQOffsetX         := -150     ; CopyQ 图标 (h44)：位于 PromptManager 左侧空位
global CFG_CopyQOffsetY         := 39
global CFG_CopyQSize            := "w36 h39"

; [微信输入法快速启动]
global CFG_WeTypeOffsetX        := 168      ; 微信输入法图标 (h44)：位于左下 ChatTTS 左侧空位
global CFG_WeTypeOffsetY        := 662
global CFG_WeTypeSize           := "w44 h44"

; [脚本暂停控制]
global CFG_PauseOffsetX         := 16        ; 脚本暂停图标 (h44)：左下双 TTS 左侧
global CFG_PauseOffsetY         := 0
global CFG_PauseSize            := "w29 h28"

; [桌面分屏与窗口控制组 (Maximize / Pin / Desktop / 1~6分屏)]
global CFG_MaximizeOffsetX      := 100      ; 最大化鼠标所在窗口 (maximize.png)：位于 PinWindow 左侧
global CFG_MaximizeOffsetY      := 36
global CFG_MaximizeSize         := "w41 h42"

global CFG_PinWindowOffsetX     := -105
global CFG_PinWindowOffsetY     := 130
global CFG_PinWindowSize        := "w44 h44"

global CFG_DesktopOffsetX       := -106     ; 最小化鼠标所在屏幕全部窗口 (desktop.png)：位于 PinWindow 右侧
global CFG_DesktopOffsetY       := 83
global CFG_DesktopSize          := "w43 h42"

global CFG_Tile1OffsetX         := -57
global CFG_Tile1OffsetY         := 132
global CFG_Tile1Size            := "w23 h38"

global CFG_Tile2OffsetX         := -26
global CFG_Tile2OffsetY         := 132
global CFG_Tile2Size            := "w27 h37"

global CFG_Tile3OffsetX         := 3
global CFG_Tile3OffsetY         := 132
global CFG_Tile3Size            := "w28 h38"

global CFG_Tile4OffsetX         := 35
global CFG_Tile4OffsetY         := 132
global CFG_Tile4Size            := "w31 h40"

; [1/3 屏宽 5 窗口重叠堆叠 (等同于 F2 + 5)]
global CFG_Tile5OffsetX         := 67
global CFG_Tile5OffsetY         := 132
global CFG_Tile5Size            := "w30 h39"
global CFG_Stack5SideGap        := 15   ; 每个窗口在其 1/3 槽位内左右各留白 (px)

; [6 槽位居中叠加分屏 (等同于 F2 + 6，紧邻 5.png 右侧)]
global CFG_Tile6OffsetX         := 99
global CFG_Tile6OffsetY         := 134
global CFG_Tile6Size            := "w32 h36"

; [VS Code 智能打开当前资源管理器目录/桌面 (等同于 ` + v)]
global CFG_VSCodeOffsetX        := 158
global CFG_VSCodeOffsetY        := 88
global CFG_VSCodeSize           := "w44 h44"

; [PowerShell 智能打开当前资源管理器目录/桌面 (等同于 ` + p，直接调用不模拟按键，可通过 icon_layout.py 拖动微调)]
global CFG_PowerShellOffsetX    := -200
global CFG_PowerShellOffsetY    := 88
global CFG_PowerShellSize       := "w44 h34"

; [浏览器标签页快捷关闭/恢复 (close-session.png)：左键 Ctrl+W / 右键 Ctrl+Shift+T，支持 PWA 窗口，可通过 icon_layout.py 拖动微调]
global CFG_CloseSessionOffsetX  := 55
global CFG_CloseSessionOffsetY  := 39
global CFG_CloseSessionSize     := "w39 h39"

; [百度网盘 PWA 独立网页窗口 (baidunetdisk.png)：位于顶部 WeChat 与 DouYin 之间、Github 上方空位，可通过 icon_layout.py 拖动微调]
global CFG_BaiduNetdiskOffsetX  := -61
global CFG_BaiduNetdiskOffsetY  := -151
global CFG_BaiduNetdiskSize     := "w48 h37"

; [酷播影视搜索 (kubo.png)：位于顶部 DouYin 左侧、Reddit 上方空位，可通过 icon_layout.py 拖动微调]
global CFG_KuboOffsetX          := -4
global CFG_KuboOffsetY          := -50
global CFG_KuboSize             := "w46 h36"

; [WPS 云盘普通网页窗口 (wps.png)：紧邻 baidunetdisk 右侧空位，可通过 icon_layout.py 拖动微调]
global CFG_WpsOffsetX           := -10
global CFG_WpsOffsetY           := -150
global CFG_WpsSize              := "w52 h36"

; [WPS 听记/速记普通网页窗口 (wps-tingji.png)：紧邻 wps 右侧空位，可通过 icon_layout.py 拖动微调]
global CFG_WpsTingjiOffsetX     := 43
global CFG_WpsTingjiOffsetY     := -152
global CFG_WpsTingjiSize        := "w39 h39"

; [AZNude 站点搜索 (az.png)：位于顶部 wps-tingji 与 semiconductor 之间空位，可通过 icon_layout.py 拖动微调]
global CFG_AzOffsetX            := 135
global CFG_AzOffsetY            := 133
global CFG_AzSize               := "w38 h38"

; [Google Scholar 学术搜索 (google-scholar.png)：紧邻 az 右侧空位，可通过 icon_layout.py 拖动微调]
global CFG_GoogleScholarOffsetX := 90
global CFG_GoogleScholarOffsetY := -158
global CFG_GoogleScholarSize    := "w53 h49"

; [Tech 新闻网站集合 (news-tech.png)：左键打开全部启用网站，右键呼出管理面板，可通过 icon_layout.py 拖动微调]
global CFG_NewsTechOffsetX      := -155
global CFG_NewsTechOffsetY      := 130
global CFG_NewsTechSize         := "w44 h44"

; [CodeContext 代码打包工具 (code-pack.png / F2 + c)：运行 Z-Modules\code-pack\run.vbs 并锁定当前资源管理器目录，可通过 icon_layout.py 拖动微调]
global CFG_CodePackOffsetX      := -205
global CFG_CodePackOffsetY      := 130
global CFG_CodePackSize         := "w44 h44"

; [剪贴板图片无损粘贴为 PNG (paste-image.png)：紧邻 google_lens 左侧，左键粘贴至鼠标下资源管理器/桌面，右键另存为，可通过 icon_layout.py 拖动微调]
global CFG_PasteImageOffsetX    := -260
global CFG_PasteImageOffsetY    := -155
global CFG_PasteImageSize       := "w44 h44"

; --- 拖拽与长按阈值 ---
global MIN_DRAG_X                   := 35
global MIN_DRAG_Y                   := 45
global MIN_DRAG_TIME_MS             := 50
global MAX_DRAG_TIME_MS             := 15000
global F3_LONG_PRESS_MS             := 280      ; F3 键长按触发全选粘贴判定阈值 (毫秒，短按为普通粘贴)
global F4_LONG_PRESS_MS             := 240      ; F4 键长按触发切换输入法判定阈值 (毫秒，短按为全选)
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
global WIN_LBUTTON_HOLD_MS          := 260      ; Win+鼠标左键长按呼出桌面窗口列表阈值 (毫秒，与 Menu+左键一致)
global WIN_LBUTTON_MIN_CLICK_MS     := 20       ; Win+鼠标左键有效短击最小时长 (毫秒，过滤微动毛刺)
global WIN_COMBO_COOLDOWN_MS        := 200      ; Win+鼠标左键触发后的冷却时间 (毫秒，防止连击二次误触)
global ESC_SHORT_PRESS_MS           := 350      ; Esc 键短按放行判定阈值 (毫秒，未触发组合键且在此时间内弹起则补发原生 Esc)
global ESC_COMBO_ARM_MS             := 140      ; 长按 Esc 激活“Esc+左键关闭标签页”的最短按住预热时长 (毫秒，避免短按 Esc 与左键重叠误触)
global ESC_LBUTTON_SHORT_CLICK_MS   := 300      ; 长按 Esc+鼠标左键短击触发 Ctrl+W 的时长上限 (毫秒，超时视为放弃)
global ESC_LBUTTON_MIN_CLICK_MS     := 15       ; 长按 Esc+鼠标左键有效点击最小时长 (毫秒，过滤微动毛刺)
global ESC_LBUTTON_DRAG_PX          := 8        ; 长按 Esc+鼠标左键允许的最大抖动位移 (px，超过视为拖拽放弃触发)
global ESC_COMBO_COOLDOWN_MS        := 180      ; 长按 Esc+鼠标左键触发 Ctrl+W 后的冷却时间 (毫秒，防止微动连击误关多标签)
global ESC_MAX_HOLD_MS              := 8000     ; Esc 键组合态硬超时上限 (毫秒，超时自动复位状态锁彻底杜绝卡死)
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
global PORT_NewsManager         := "15061"  ; 新闻网站集合管理微服务端口
global PORT_PasteImage          := "15062"  ; 剪贴板图片无损粘贴 PNG 微服务端口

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
* **代码行数**：162 行

````autohotkey
﻿#Requires AutoHotkey v2.0
; ==============================================================================
; 文件: Z-Config\SiteConfigs.ahk
; 说明: 多网站提示词搜索调度字典及图标多级动态寻踪 (零硬编码版)
; ==============================================================================

global SITE_CONFIGS := Map(
    "gemini",         { dir: "Gemini",         bat: PATH_GeminiPromptBat,           py: PATH_GeminiEditor,        prompt: PATH_ActivePrompt,              name: "Gemini" },
    "douyin",         { dir: "douyin",         bat: PATH_DouYinPromptBat,           py: PATH_DouYinEditor,        prompt: PATH_DouYinActivePrompt,        name: "抖音",     url: "https://www.douyin.com/search/{q}",         app: true },
    "tiktok",         { dir: "tiktok",         bat: PATH_TikTokPromptBat,           py: PATH_TikTokEditor,        prompt: PATH_TikTokActivePrompt,        name: "TikTok",   url: "https://www.tiktok.com/search?q={q}",         app: true },
    "x",              { dir: "x",              bat: PATH_XPromptBat,                py: PATH_XEditor,             prompt: PATH_XActivePrompt,             name: "X",        url: "https://x.com/search?q={q}",                app: true },
    "reddit",         { dir: "reddit",         bat: PATH_RedditPromptBat,           py: PATH_RedditEditor,        prompt: PATH_RedditActivePrompt,        name: "Reddit",   url: "https://www.reddit.com/search/?q={q}",      app: true },
    "bilibili",       { dir: "bilibili",       bat: PATH_BilibiliPromptBat,         py: PATH_BilibiliEditor,      prompt: PATH_BilibiliActivePrompt,      name: "Bilibili", url: "https://search.bilibili.com/all?keyword={q}", app: true },
    "xiaohongshu",    { dir: "xiaohongshu",    bat: PATH_XiaohongshuPromptBat,      py: PATH_XiaohongshuEditor,   prompt: PATH_XiaohongshuActivePrompt,   name: "小红书",   url: "https://www.xiaohongshu.com/search_result?keyword={q}&source=web_search_result_notes", app: true },
    "youtube",        { dir: "youtube",        bat: PATH_YouTubePromptBat,          py: PATH_YouTubeEditor,       prompt: PATH_YouTubeActivePrompt,       name: "YouTube",  url: "https://www.youtube.com/results?search_query={q}", app: true },
    "github",         { dir: "github",         bat: PATH_GithubPromptBat,           py: PATH_GithubEditor,        prompt: PATH_GithubActivePrompt,        name: "GitHub",   url: "https://github.com/search?q={q}&type=repositories", app: true },
    "zhihu",          { dir: "zhihu",          bat: PATH_ZhihuPromptBat,            py: PATH_ZhihuEditor,         prompt: PATH_ZhihuActivePrompt,         name: "知乎",     url: "https://www.zhihu.com/search?type=content&q={q}", app: true },
    "google",         { dir: "google",         bat: PATH_GooglePromptBat,           py: PATH_GoogleEditor,        prompt: PATH_GoogleActivePrompt,        name: "Google",   url: "https://www.google.com/search?q={q}",       app: false },
    "google-scholar", { dir: "google-scholar", vbs: PATH_GoogleScholarPromptVbs,    bat: PATH_GoogleScholarPromptBat, py: PATH_GoogleScholarEditor, prompt: PATH_GoogleScholarActivePrompt, name: "Google Scholar", url: URL_GoogleScholarSearch, app: false },
    "edge",           { dir: "edge",           vbs: PATH_EdgePromptVbs,             bat: PATH_EdgePromptBat,      py: PATH_EdgeEditor,                prompt: PATH_EdgeActivePrompt,          name: "Edge",     url: "", app: false },
    "firefox",        { dir: "firefox",        vbs: PATH_FirefoxPromptVbs,          bat: PATH_FirefoxPromptBat,   py: PATH_FirefoxEditor,             prompt: PATH_FirefoxActivePrompt,       name: "Firefox",  url: "", app: false },
    "quick-all",      { dir: "quick-all",      vbs: PATH_QuickAllPromptVbs,         bat: PATH_QuickAllPromptBat,  py: PATH_QuickAllEditor,            prompt: PATH_QuickAllActivePrompt,      name: "聚合搜索", url: "", app: false },
    "shopping",       { dir: "shopping",       vbs: PATH_ShoppingPromptVbs,         bat: PATH_ShoppingPromptBat,  py: PATH_ShoppingEditor,            prompt: PATH_ShoppingActivePrompt,      name: "电商搜索", url: "", app: false },
    "zlibrary",       { dir: "zlibrary",       vbs: PATH_ZLibraryPromptVbs,         bat: PATH_ZLibraryPromptBat,  py: PATH_ZLibraryEditor,            prompt: PATH_ZLibraryActivePrompt,      name: "Z-Library", url: "https://1lib.sk/s/{q}", app: false },
    "anna",           { dir: "anna",           vbs: PATH_AnnaPromptVbs,             bat: PATH_AnnaPromptBat,      py: PATH_AnnaEditor,                prompt: PATH_AnnaActivePrompt,          name: "WeLib", url: "https://welib.gl/search?q={q}", app: false },
    "semiconductor",  { dir: "semiconductor",  vbs: "", bat: "", py: "", prompt: "", name: "硬件搜索", url: "", app: false },
    "math",           { dir: "math",           vbs: "", bat: "", py: "", prompt: "", name: "CalcPlot3D", url: "https://c3d.libretexts.org/CalcPlot3D/index.html", app: false },
    "pcb",            { dir: "pcb",            vbs: "", bat: "", py: "", prompt: "", name: "TI 参考设计", url: URL_TiRefDesignSearch, app: false },
    "kubo",           { dir: "kubo",           vbs: "", bat: "", py: "", prompt: "", name: "酷播", url: URL_KuboSearch, app: false },
    "az",             { dir: "az",             vbs: "", bat: "", py: "", prompt: "", name: "AZNude", url: URL_AzSearch, app: false }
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
global ICON_Claude        := ResolveIconPath("cladue.png", PATH_AppDir "photo\claude.png")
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
global ICON_Pcb           := ResolveIconPath("pcb.png")
global ICON_Kubo          := ResolveIconPath("kubo.png")
global ICON_Az            := ResolveIconPath("az.png")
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
global ICON_GoogleScholar := ResolveIconPath("google-scholar.png", PATH_AppDir "photo\google_scholar.png")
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
global ICON_PowerShell    := ResolveIconPath("powershell.png")
global ICON_Pwa           := ResolveIconPath("pwa.png")
global ICON_BaiduNetdisk  := ResolveIconPath("baidunetdisk.png")
global ICON_Wps           := ResolveIconPath("wps.png")
global ICON_WpsTingji     := ResolveIconPath("wps-tingji.png")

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
global ICON_CloseSession  := ResolveIconPath("close-session.png")

; --- 新闻网站集合图标 ---
global ICON_NewsTech      := ResolveIconPath(
    "news-tech.png",
    A_ScriptDir "\Z-Modules\news\tech\news-tech.png",
    A_ScriptDir "\Z-Modules\news\news-tech.png"
)

; --- CodeContext 代码打包工具图标 ---
global ICON_CodePack      := ResolveIconPath("code-pack.png")

; --- 剪贴板图片无损粘贴为 PNG 图标 ---
global ICON_PasteImage    := ResolveIconPath(
    "paste-image.png",
    A_ScriptDir "\Z-Modules\paste-image\paste-image.png"
)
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
* **代码行数**：121 行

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
    "enabled": false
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
  },
  {
    "name": "百度网盘 (Baidu Netdisk)",
    "prefix": "\\",
    "key": "b",
    "url": "https://pan.baidu.com/disk/main#/index?category=all",
    "enabled": true
  }
]
````

---

### 07. `Z-Lib\HttpHelper.ahk`

* **文件名**：`HttpHelper.ahk`
* **相对路径**：`Z-Lib\HttpHelper.ahk`
* **绝对路径**：`C:\Users\raymond\Desktop\Hotkey-R\Z-Lib\HttpHelper.ahk`
* **文件类型**：AutoHotkey 脚本 (`.ahk`)
* **代码行数**：105 行

````autohotkey
#Requires AutoHotkey v2.0
; ==============================================================================
; 文件: Z-Lib\HttpHelper.ahk
; 说明: 统一 HTTP 请求工具，将 WinHttp、短超时对齐、异步保活与内存级 UTF-8 拷贝深度封装
; ==============================================================================

class HttpHelper {
    static asyncKeepAlive := []
    static asyncCleanFn   := ""

    ; --- 保留异步 WinHttp 实例直至请求发出完成，避免局部变量析构提前中止回环请求 ---
    static RetainAsyncRequest(http) {
        this.asyncKeepAlive.Push(http)
        if (this.asyncKeepAlive.Length > 16)
            this.asyncKeepAlive.RemoveAt(1)
        if (this.asyncCleanFn == "")
            this.asyncCleanFn := () => HttpHelper.ClearAsyncRequests()
        SetTimer(this.asyncCleanFn, -2000)
    }

    static ClearAsyncRequests() {
        this.asyncKeepAlive := []
    }

    ; --- 发送 POST 请求 (支持纯文本/二进制流与同步/异步) ---
    static Post(url, payload, contentType := "text/plain;charset=UTF-8", isAsync := false, timeoutMs := 5000) {
        try {
            tMs := Max(20, Round(Number(timeoutMs)))
            resolveMs := Min(tMs, 2000)
            connectMs := Min(tMs, 2000)

            http := ComObject("WinHttp.WinHttpRequest.5.1")
            http.Open("POST", url, isAsync)
            http.SetRequestHeader("Content-Type", contentType)
            http.SetTimeouts(resolveMs, connectMs, tMs, tMs)

            ; 内存 UTF-8 安全数组流转换 (优先 RtlMoveMemory 整块拷贝，失败回退逐字节写入)
            utf8BytesLen := Max(0, StrPut(payload, "UTF-8") - 1)
            safeArray := ComObjArray(0x11, utf8BytesLen)
            if (utf8BytesLen > 0) {
                buf := Buffer(utf8BytesLen + 1)
                StrPut(payload, buf, "UTF-8")
                psa := ComObjValue(safeArray)
                pvData := 0
                if (DllCall("OleAut32\SafeArrayAccessData", "Ptr", psa, "Ptr*", &pvData) == 0 && pvData) {
                    try {
                        DllCall("Kernel32\RtlMoveMemory", "Ptr", pvData, "Ptr", buf.Ptr, "UPtr", utf8BytesLen)
                    } finally {
                        DllCall("OleAut32\SafeArrayUnaccessData", "Ptr", psa)
                    }
                } else {
                    Loop utf8BytesLen {
                        safeArray[A_Index - 1] := NumGet(buf, A_Index - 1, "UChar")
                    }
                }
            }

            http.Send(safeArray)
            if (isAsync) {
                this.RetainAsyncRequest(http)
                return true
            }
            return http.ResponseText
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
* **代码行数**：293 行

````autohotkey
﻿#Requires AutoHotkey v2.0
; ==============================================================================
; 文件: Z-Lib\RadialCluster.ahk
; 说明: RadialCluster 模块化重构统一门面入口 (Facade)
;       子模块目录: Z-Lib\radialcluster\
;       说明: RegisterAllItems() 保留于此文件，确保 icon_layout.py 与
;             pinned_cluster_server.py 正则读写无需改动即可完全兼容
; ==============================================================================

#Include %A_LineFile%\..\radialcluster\RcState.ahk
#Include %A_LineFile%\..\radialcluster\RcItem.ahk
#Include %A_LineFile%\..\radialcluster\RcGdipRenderer.ahk
#Include %A_LineFile%\..\radialcluster\RcLayout.ahk
#Include %A_LineFile%\..\radialcluster\RcInteraction.ahk
#Include %A_LineFile%\..\radialcluster\RcController.ahk

class RadialCluster {
    ; --- 兼容嵌套类构造与类型判断 ---
    class Item extends RcItem {
    }

    ; --- 只读常量与共享 Map 引用转发 ---
    static BG_TRANSPARENCY_PERCENT => RcState.BG_TRANSPARENCY_PERCENT
    static BG_COLOR_RGB            => RcState.BG_COLOR_RGB
    static BG_PADDING              => RcState.BG_PADDING
    static BG_CORNER_RADIUS        => RcState.BG_CORNER_RADIUS
    static FULL_DISPLAY_DURATION   => RcState.FULL_DISPLAY_DURATION
    static BRIEF_DISPLAY_DURATION  => RcState.BRIEF_DISPLAY_DURATION
    static ITEM_DISPLAY_DURATION   => RcState.ITEM_DISPLAY_DURATION
    static CLOSE_SESSION_DURATION  => RcState.CLOSE_SESSION_DURATION
    static BLANK_DBLCLICK_MAX_MS   => RcState.BLANK_DBLCLICK_MAX_MS
    static BLANK_DBLCLICK_MAX_DIST => RcState.BLANK_DBLCLICK_MAX_DIST

    static items      => RcState.items
    static itemTimers => RcState.itemTimers

    ; --- 可读写运行时状态属性转发 ---
    static gui {
        get => RcState.gui
        set => RcState.gui := value
    }
    static isInitialized {
        get => RcState.isInitialized
        set => RcState.isInitialized := value
    }
    static isDragging {
        get => RcState.isDragging
        set => RcState.isDragging := value
    }
    static currentMode {
        get => RcState.currentMode
        set => RcState.currentMode := value
    }
    static gdipModule {
        get => RcState.gdipModule
        set => RcState.gdipModule := value
    }
    static gdipToken {
        get => RcState.gdipToken
        set => RcState.gdipToken := value
    }
    static canvasW {
        get => RcState.canvasW
        set => RcState.canvasW := value
    }
    static canvasH {
        get => RcState.canvasH
        set => RcState.canvasH := value
    }
    static originX {
        get => RcState.originX
        set => RcState.originX := value
    }
    static originY {
        get => RcState.originY
        set => RcState.originY := value
    }
    static canvasX {
        get => RcState.canvasX
        set => RcState.canvasX := value
    }
    static canvasY {
        get => RcState.canvasY
        set => RcState.canvasY := value
    }
    static hideTimerFn {
        get => RcState.hideTimerFn
        set => RcState.hideTimerFn := value
    }
    static lastBlankClickTime {
        get => RcState.lastBlankClickTime
        set => RcState.lastBlankClickTime := value
    }
    static lastBlankClickX {
        get => RcState.lastBlankClickX
        set => RcState.lastBlankClickX := value
    }
    static lastBlankClickY {
        get => RcState.lastBlankClickY
        set => RcState.lastBlankClickY := value
    }
    static invokeMouseX {
        get => RcState.invokeMouseX
        set => RcState.invokeMouseX := value
    }
    static invokeMouseY {
        get => RcState.invokeMouseY
        set => RcState.invokeMouseY := value
    }
    static hasInvokePos {
        get => RcState.hasInvokePos
        set => RcState.hasInvokePos := value
    }

    ; --- 状态与时长配置 ---
    static GetFullDisplayDuration()  => RcState.GetFullDisplayDuration()
    static GetBriefDisplayDuration() => RcState.GetBriefDisplayDuration()
    static GetItemDisplayDuration()  => RcState.GetItemDisplayDuration()
    static GetCloseSessionDuration() => RcState.GetCloseSessionDuration()
    static GetKeepAliveDuration(id)  => RcState.GetKeepAliveDuration(id)
    static CaptureInvokeMousePos()   => RcState.CaptureInvokeMousePos()
    static IsKeepAliveItem(id)       => RcState.IsKeepAliveItem(id)
    static ResetBlankClickState()    => RcState.ResetBlankClickState()
    static ClearItemTimers()         => RcState.ClearItemTimers()
    static ScheduleHide(durationMs)  => RcState.ScheduleHide(durationMs)
    static IsRecordOriginalPending() => RcState.IsRecordOriginalPending()

    ; --- GDI+ 与分层画布渲染 ---
    static InitGdip()                                          => RcGdipRenderer.InitGdip()
    static ShutdownGdip()                                      => RcGdipRenderer.ShutdownGdip()
    static LoadBitmapNoLock(filePath, &origW, &origH)          => RcGdipRenderer.LoadBitmapNoLock(filePath, &origW, &origH)
    static CalcItemScaledSize(item, scale)                     => RcGdipRenderer.CalcItemScaledSize(item, scale)
    static DrawFallbackLabel(pGraphics, text, x, y, w, h, scale) => RcGdipRenderer.DrawFallbackLabel(pGraphics, text, x, y, w, h, scale)
    static CreateRoundedRectPath(x, y, w, h, radius)           => RcGdipRenderer.CreateRoundedRectPath(x, y, w, h, radius)
    static RenderCanvas()                                      => RcGdipRenderer.RenderCanvas()
    static DisplayCanvas()                                     => RcGdipRenderer.DisplayCanvas()

    ; --- 布局核算 ---
    static UpdateLayout() => RcLayout.UpdateLayout()

    ; --- 碰撞检测与空白处拖拽 ---
    static GetHovered()                 => RcInteraction.GetHovered()
    static IsMouseInPanel()             => RcInteraction.IsMouseInPanel()
    static HandleBlankLeftClickOrDrag() => RcInteraction.HandleBlankLeftClickOrDrag()

    ; --- 初始化与显隐调度 ---
    static Init()                       => RcController.Init(() => RadialCluster.RegisterAllItems())
    static ExtendDisplay(durationMs := -1) => RcController.ExtendDisplay(durationMs)
    static ShowAll(duration := -1, movePinned := true) => RcController.ShowAll(duration, movePinned)
    static ShowImageMode(promptDuration := -1, geminiDuration := -1, lensDuration := -1, isPureFile := false, movePinned := true)
        => RcController.ShowImageMode(promptDuration, geminiDuration, lensDuration, isPureFile, movePinned)
    static ShowItem(id, duration := -1) => RcController.ShowItem(id, duration)
    static HideItem(id)                 => RcController.HideItem(id)
    static HideAll(*)                   => RcController.HideAll()

    ; --- 全部悬浮图标注册清单 (供 icon_layout.py / pinned_cluster_server.py 同步读写) ---
    static RegisterAllItems() {
        ; 1. AI 生产力三核 & 独立提示词管理器 & Snipaste 贴图快捷入口 & 固定置顶锁
        this.AddItem("prompt_manager", "PromptManagerLauncher",   ICON_PromptManager, CFG_PromptManagerOffsetX, CFG_PromptManagerOffsetY, "TriggerPromptManager",        "OpenPromptManagerSetting",     "w47 h47", "词库")
        this.AddItem("prompt",         "PromptUploader",          ICON_Prompt,        CFG_PromptOffsetX,        CFG_PromptOffsetY,        "TriggerPromptUpload",         "OpenGeminiPromptUI",           "w89 h30")
        this.AddItem("snipaste_paste", "SnipastePasteDirect",     ICON_SnipastePaste, CFG_SnipastePasteOffsetX, CFG_SnipastePasteOffsetY, "TriggerSnipastePin",          "TriggerSnipasteSnip",          "w36 h46", "贴图")
        this.AddItem("openai",         "OpenAIUploader",          ICON_OpenAI,        CFG_OpenAIOffsetX,        CFG_OpenAIOffsetY,        "TriggerOpenAIUpload",         "TriggerOpenAIUploadNewWindow", "w41 h41", "GPT")
        this.AddItem("wechat",         "WeChatLauncher",          ICON_WeChat,        CFG_WeChatOffsetX,        CFG_WeChatOffsetY,        "TriggerWeChat",               "",                             "w44 h43", "微信")
        this.AddItem("gemini",         "GeminiUploader",          ICON_Gemini,        CFG_GeminiOffsetX,        CFG_GeminiOffsetY,        "TriggerUpload",               "TriggerUploadNewWindow",       "w44 h44")
        this.AddItem("claude",         "ClaudeUploader",          ICON_Claude,        CFG_ClaudeOffsetX,        CFG_ClaudeOffsetY,        "TriggerClaudeUpload",         "TriggerClaudeUploadNewWindow", "w44 h44", "Claude")
        this.AddItem("padlock",        "PinRadialCluster",        ICON_Padlock,       CFG_PadlockOffsetX,       CFG_PadlockOffsetY,       "TriggerPinRadialCluster",     "",                             "w43 h43", "固定")

        ; 2. 聚合全网多模态搜索核心
        this.AddItem("quick-all",    "QuickAllSearcher",        ICON_QuickAll,    CFG_QuickAllOffsetX,    CFG_QuickAllOffsetY,    "TriggerQuickAllSearch",     "OpenQuickAllPromptUI",    "w42 h49", "ALL")

        ; 3. 截屏贴图、OCR 与 MarkText 摘抄
        this.AddItem("pixpin",       "PixPinLauncher",          ICON_PixPin,      CFG_PixPinOffsetX,      CFG_PixPinOffsetY,      "TriggerPixPin",             "",                        "w38 h39", "Pin")
        this.AddItem("snipaste",     "SnipasteLauncher",        ICON_Snipaste,    CFG_SnipasteOffsetX,    CFG_SnipasteOffsetY,    "TriggerSnipasteSnip",       "TriggerSnipastePin",      "w33 h42", "Snip")
        this.AddItem("ocr",          "PowerToysOcrLauncher",    ICON_Ocr,         CFG_OcrOffsetX,         CFG_OcrOffsetY,         "TriggerPowerToysOCR",       "",                        "w41 h44", "OCR")
        this.AddItem("excerpt",      "ExcerptSaver",            ICON_Excerpt,     CFG_ExcerptOffsetX,     CFG_ExcerptOffsetY,     "TriggerExcerptSave",        "TriggerExcerptSaveNew",   "w34 h44", "摘")

        ; 4. 长短视频与全网搜索
        this.AddItem("douyin",         "DouYinSearcher",          ICON_DouYin,        CFG_DouYinOffsetX,        CFG_DouYinOffsetY,        "TriggerDouYinSearch",        "OpenDouYinPromptUI",        "w38 h42")
        this.AddItem("tiktok",         "TikTokSearcher",          ICON_TikTok,        CFG_TikTokOffsetX,        CFG_TikTokOffsetY,        "TriggerTikTokSearch",        "OpenTikTokPromptUI",        "w38 h50", "TT")
        this.AddItem("x",              "XSearcher",               ICON_X,             CFG_XOffsetX,             CFG_XOffsetY,             "TriggerXSearch",             "OpenXPromptUI",             "w46 h45", "X")
        this.AddItem("reddit",         "RedditSearcher",          ICON_Reddit,        CFG_RedditOffsetX,        CFG_RedditOffsetY,        "TriggerRedditSearch",        "OpenRedditPromptUI",        "w41 h42", "RD")
        this.AddItem("zhihu",          "ZhihuSearcher",           ICON_Zhihu,         CFG_ZhihuOffsetX,         CFG_ZhihuOffsetY,         "TriggerZhihuSearch",         "OpenZhihuPromptUI",         "w44 h44", "知")
        this.AddItem("bilibili",       "BilibiliSearcher",        ICON_Bilibili,      CFG_BilibiliOffsetX,      CFG_BilibiliOffsetY,      "TriggerBilibiliSearch",      "OpenBilibiliPromptUI",      "w75 h37")
        this.AddItem("xiaohongshu",    "XiaohongshuSearcher",     ICON_Xiaohongshu,   CFG_XiaohongshuOffsetX,   CFG_XiaohongshuOffsetY,   "TriggerXiaohongshuSearch",   "OpenXiaohongshuPromptUI",   "w45 h44", "红书")
        this.AddItem("youtube",        "YouTubeSearcher",         ICON_YouTube,       CFG_YouTubeOffsetX,       CFG_YouTubeOffsetY,       "TriggerYouTubeSearch",       "OpenYouTubePromptUI",       "w89 h37", "▶ YT")
        this.AddItem("github",         "GithubSearcher",          ICON_Github,        CFG_GithubOffsetX,        CFG_GithubOffsetY,        "TriggerGithubSearch",        "OpenGithubPromptUI",        "w47 h44", "GH")
        this.AddItem("google",         "GoogleSearcher",          ICON_Google,        CFG_GoogleOffsetX,        CFG_GoogleOffsetY,        "TriggerGoogleSearch",        "OpenGooglePromptUI",        "w46 h46")
        this.AddItem("google_image",   "GoogleImageSearcher",     ICON_GoogleImage,   CFG_GoogleImageOffsetX,   CFG_GoogleImageOffsetY,   "TriggerGoogleImageSearch",   "",                          "w46 h46")
        this.AddItem("google_lens",    "GoogleLensSearcher",      ICON_GoogleLens,    CFG_GoogleLensOffsetX,    CFG_GoogleLensOffsetY,    "TriggerGoogleLensPwa",       "TriggerGoogleLensCapture",  "w45 h45", "Lens")
        this.AddItem("google_scholar", "GoogleScholarSearcher",   ICON_GoogleScholar, CFG_GoogleScholarOffsetX, CFG_GoogleScholarOffsetY, "TriggerGoogleScholarSearch", "OpenGoogleScholarPromptUI", "w53 h49", "学术")

        ; 5. Edge 与 Firefox 悬浮搜索
        this.AddItem("edge",         "EdgeSearcher",            ICON_Edge,        CFG_EdgeOffsetX,        CFG_EdgeOffsetY,        "TriggerEdgeSearch",         "OpenEdgePromptUI",        "w40 h40", "Edge")
        this.AddItem("firefox",      "FirefoxSearcher",         ICON_Firefox,     CFG_FirefoxOffsetX,     CFG_FirefoxOffsetY,     "TriggerFirefoxSearch",      "OpenFirefoxPromptUI",     "w43 h44", "FF")

        ; 6. 国内三大电商比价搜索
        this.AddItem("shopping",     "ShoppingSearcher",        ICON_Shopping,    CFG_ShoppingOffsetX,    CFG_ShoppingOffsetY,    "TriggerShoppingSearch",     "OpenShoppingPromptUI",    "w42 h42", "购")

        ; 6.1 Z-Library 电子书搜索
        this.AddItem("zlibrary",     "ZLibrarySearcher",        ICON_ZLibrary,    CFG_ZLibraryOffsetX,    CFG_ZLibraryOffsetY,    "TriggerZLibrarySearch",     "OpenZLibraryPromptUI",    "w87 h36", "ZL")

        ; 6.2 Anna's Archive 电子书搜索
        this.AddItem("anna",         "AnnaSearcher",            ICON_Anna,        CFG_AnnaOffsetX,        CFG_AnnaOffsetY,        "TriggerAnnaSearch",         "OpenAnnaPromptUI",        "w105 h36", "Anna")

        ; 6.3 硬件工程师元器件与芯片资料搜索 (半岛小芯 + 立创商城)
        this.AddItem("semiconductor", "SemiconductorSearcher",  ICON_Semiconductor, CFG_SemiconductorOffsetX, CFG_SemiconductorOffsetY, "TriggerSemiconductorSearch", "", "w64 h62", "芯")

        ; 6.4 3D 数学函数绘图 (CalcPlot3D: gi + 全选 + 粘贴)
        this.AddItem("math",         "CalcPlot3DLauncher",      ICON_Math,        CFG_MathOffsetX,        CFG_MathOffsetY,        "TriggerCalcPlot3DSearch",   "TriggerCalcPlot3DNewWindow", "w56 h44", "Math")

        ; 6.5 TI 参考设计 / PCB 搜索 (左键带 famid 过滤，右键全品类搜索，普通网页窗口打开)
        this.AddItem("pcb",          "PcbRefDesignSearcher",    ICON_Pcb,         CFG_PcbOffsetX,         CFG_PcbOffsetY,         "TriggerPcbSearch",          "TriggerPcbSearchAll",        "w45 h66", "PCB")

        ; 7. 翻译、纯英英英词典与生词沉淀
        this.AddItem("translate",    "TranslateSearcher",       ICON_Translate,   CFG_TranslateOffsetX,   CFG_TranslateOffsetY,   "TriggerDeepSeekTranslate",  "",                        "w51 h46")
        this.AddItem("english_dict", "EnglishDictLookup",       ICON_EnglishDict, CFG_EnglishDictOffsetX, CFG_EnglishDictOffsetY, "TriggerEnglishDictLookup",  "",                        "w44 h44", "EN")
        this.AddItem("original",     "OriginalSentenceSaver",   ICON_Original,    CFG_OriginalOffsetX,    CFG_OriginalOffsetY,    "TriggerSaveOriginal",       "",                        "w49 h48")

        ; 8. 双 TTS 与发音模态
        this.AddItem("youglish",     "YouGlishUploader",        ICON_YouGlish,    CFG_YouGlishOffsetX,    CFG_YouGlishOffsetY,    "TriggerYouGlish",           "",                        "w109 h34", "", true)
        this.AddItem("kokoro_tts",   "KokoroTTSUploader",       ICON_KokoroTTS,   CFG_KokoroOffsetX,      CFG_KokoroOffsetY,      "TriggerKokoroTTS",          "",                        "w46 h40")
        this.AddItem("chat_tts",     "ChatTTSUploader",         ICON_ChatTTS,     CFG_ChatTTSOffsetX,     CFG_ChatTTSOffsetY,     "TriggerChatTTS",            "",                        "w46 h38")

        ; 9. 本地双引擎搜索
        this.AddItem("everything",   "EverythingLauncher",      ICON_Everything,  CFG_EverythingOffsetX,  CFG_EverythingOffsetY,  "TriggerEverythingSearch",   "",                        "w45 h44", "ET")
        this.AddItem("anytxt",       "AnytxtLauncher",          ICON_Anytxt,      CFG_AnytxtOffsetX,      CFG_AnytxtOffsetY,      "TriggerAnytxtSearch",       "",                        "w29 h29", "AT")

        ; 10. Chrome PWA 双向转换、桌面窗口列表管理、剪贴板查找/复制/粘贴/退格/撤销与 CopyQ 管理器
        this.AddItem("pwa",          "ChromePwaModeToggle",     ICON_Pwa,         CFG_PwaOffsetX,         CFG_PwaOffsetY,         "TriggerToggleChromeAppMode", "",                              "w44 h44", "PWA")
        this.AddItem("windows_list", "MonitorWindowList",       ICON_WindowsList, CFG_WindowsListOffsetX, CFG_WindowsListOffsetY, "TriggerMonitorWindowList",  "",                              "w49 h43", "窗口")
        this.AddItem("find",         "QuickFindLauncher",       ICON_Find,        CFG_FindOffsetX,        CFG_FindOffsetY,        "TriggerFindAction",         "TriggerFindNextAction",         "w50 h42", "查找")
        this.AddItem("copy",         "QuickCopyLauncher",       ICON_Copy,        CFG_CopyOffsetX,        CFG_CopyOffsetY,        "TriggerCopyAction",         "TriggerSelectAllCopyAction",    "w42 h42", "复制")
        this.AddItem("paste",        "QuickPasteLauncher",      ICON_Paste,       CFG_PasteOffsetX,       CFG_PasteOffsetY,       "TriggerPasteAction",        "TriggerSelectAllPasteAction",   "w33 h40", "粘贴")
        this.AddItem("backspace",    "QuickBackspaceLauncher",  ICON_Backspace,   CFG_BackspaceOffsetX,   CFG_BackspaceOffsetY,   "TriggerBackspaceAction",    "TriggerSelectAllBackspaceAction", "w39 h47", "删除")
        this.AddItem("undo",         "QuickUndoLauncher",       ICON_Undo,        CFG_UndoOffsetX,        CFG_UndoOffsetY,        "TriggerUndoAction",         "TriggerRedoAction",             "w36 h34", "撤销")
        this.AddItem("copyq",        "CopyQLauncher",           ICON_CopyQ,       CFG_CopyQOffsetX,       CFG_CopyQOffsetY,       "TriggerCopyQ",              "",                              "w36 h39", "CopyQ")

        ; 10.1 微信输入法快速启动
        this.AddItem("wetype",       "WeTypeLauncher",          ICON_WeType,      CFG_WeTypeOffsetX,      CFG_WeTypeOffsetY,      "TriggerWeType",             "",                        "w44 h44", "微信")

        ; 11. 脚本暂停控制
        this.AddItem("pause",        "PauseScriptLauncher",     ICON_Pause,       CFG_PauseOffsetX,       CFG_PauseOffsetY,       "TriggerPauseScript",        "",                        "w29 h28", "暂停")

        ; 12. 桌面全量分屏与窗口控制
        this.AddItem("maximize_win", "MaximizeHoverWindow",     ICON_Maximize,    CFG_MaximizeOffsetX,    CFG_MaximizeOffsetY,    "TriggerMaximizeWindow",     "TriggerMinimizeWindow",   "w41 h42", "最大")
        this.AddItem("pin_window",   "TogglePinHoverWindow",    ICON_PinWindow,   CFG_PinWindowOffsetX,   CFG_PinWindowOffsetY,   "TriggerTogglePinWindow",    "",                        "w44 h44", "钉")
        this.AddItem("show_desktop", "MinimizeMonitorWindows",  ICON_Desktop,     CFG_DesktopOffsetX,     CFG_DesktopOffsetY,     "TriggerMinimizeMonitorAll", "",                        "w43 h42", "桌面")
        this.AddItem("tile_1",       "TileMaximizeAll",         ICON_Tile1,       CFG_Tile1OffsetX,       CFG_Tile1OffsetY,       "TriggerTile1",              "",                        "w23 h38", "1")
        this.AddItem("tile_2",       "TileSplitTwo",            ICON_Tile2,       CFG_Tile2OffsetX,       CFG_Tile2OffsetY,       "TriggerTile2",              "",                        "w27 h37", "2")
        this.AddItem("tile_3",       "TileSplitThree",          ICON_Tile3,       CFG_Tile3OffsetX,       CFG_Tile3OffsetY,       "TriggerTile3",              "",                        "w28 h38", "3")
        this.AddItem("tile_4",       "TileSplitFour",           ICON_Tile4,       CFG_Tile4OffsetX,       CFG_Tile4OffsetY,       "TriggerTile4",              "",                        "w31 h40", "4")
        this.AddItem("tile_5",       "TileStackFive",           ICON_Tile5,       CFG_Tile5OffsetX,       CFG_Tile5OffsetY,       "TriggerTile5",              "",                        "w30 h39", "5")
        this.AddItem("tile_6",       "TileSplitSix",            ICON_Tile6,       CFG_Tile6OffsetX,       CFG_Tile6OffsetY,       "TriggerTile6",              "",                        "w32 h36", "6")

        ; 13. VS Code 与 PowerShell 智能唤起
        this.AddItem("vscode",       "VSCodeLauncher",          ICON_VSCode,      CFG_VSCodeOffsetX,      CFG_VSCodeOffsetY,      "OpenExplorerInVSCode",      "",                        "w44 h44", "VS")
        this.AddItem("powershell",   "PowerShellLauncher",      ICON_PowerShell,  CFG_PowerShellOffsetX,  CFG_PowerShellOffsetY,  "TriggerPowerShell",         "",                        "w44 h34", "PS")

        ; 14. 浏览器标签页快捷关闭/恢复 (支持 PWA 窗口，左键 Ctrl+W / 右键 Ctrl+Shift+T，独立 3s 保活)
        this.AddItem("close_session", "CloseBrowserTab",        ICON_CloseSession, CFG_CloseSessionOffsetX, CFG_CloseSessionOffsetY, "TriggerCloseBrowserTab", "TriggerRestoreBrowserTab", "w39 h39", "关闭")

        ; 15. 百度网盘 PWA 独立网页窗口 (baidunetdisk.png / \ + b)
        this.AddItem("baidunetdisk", "BaiduNetdiskPWA",         ICON_BaiduNetdisk, CFG_BaiduNetdiskOffsetX, CFG_BaiduNetdiskOffsetY, "TriggerBaiduNetdiskPwa", "", "w48 h37", "网盘")

        ; 16. 酷播影视搜索 (kubo.png：左键搜索剪贴板影视名称/为空打开首页，右键打开首页，普通浏览器新窗口)
        this.AddItem("kubo",         "KuboSearcher",            ICON_Kubo,        CFG_KuboOffsetX,        CFG_KuboOffsetY,        "TriggerKuboSearch",         "TriggerKuboHome",            "w46 h36", "酷播")

        ; 17. WPS 云盘普通网页窗口 (wps.png：左键以普通浏览器新窗口打开指定云盘地址)
        this.AddItem("wps",          "WpsCloudDrive",           ICON_Wps,         CFG_WpsOffsetX,         CFG_WpsOffsetY,         "TriggerWpsDrive",           "",                           "w52 h36", "WPS")

        ; 18. WPS 听记/速记普通网页窗口 (wps-tingji.png：左键以普通浏览器新窗口打开 https://suji.wps.cn/)
        this.AddItem("wps_tingji",   "WpsTingji",               ICON_WpsTingji,   CFG_WpsTingjiOffsetX,   CFG_WpsTingjiOffsetY,   "TriggerWpsTingji",          "",                           "w39 h39", "听记")

        ; 19. AZNude 站点搜索 (az.png：左键搜索剪贴板关键词/为空打开首页，右键打开首页，普通浏览器新窗口)
        this.AddItem("az",           "AzSearcher",              ICON_Az,          CFG_AzOffsetX,          CFG_AzOffsetY,          "TriggerAzSearch",           "TriggerAzHome",              "w38 h38", "AZ")

        ; 20. Tech 新闻网站集合 (news-tech.png：左键在普通网页窗口打开全部启用网站，右键呼出管理面板)
        this.AddItem("news_tech",    "NewsTechLauncher",        ICON_NewsTech,    CFG_NewsTechOffsetX,    CFG_NewsTechOffsetY,    "TriggerNewsTech",           "TriggerNewsTechManage",      "w44 h44", "新闻")

        ; 21. CodeContext 代码打包工具 (code-pack.png / F2 + c：运行 Z-Modules\code-pack\run.vbs 并锁定当前资源管理器目录)
        this.AddItem("code_pack",    "CodePackLauncher",        ICON_CodePack,    CFG_CodePackOffsetX,    CFG_CodePackOffsetY,    "TriggerCodePack",           "",                           "w44 h44", "打包")

        ; 22. 剪贴板图片无损粘贴为 PNG (paste-image.png：左键粘贴至鼠标下资源管理器当前文件夹/桌面，右键另存为)
        this.AddItem("paste_image",  "PasteImageToPng",         ICON_PasteImage,  CFG_PasteImageOffsetX,  CFG_PasteImageOffsetY,  "TriggerPasteImage",         "TriggerPasteImageSaveAs",    "w44 h44", "贴图PNG")
    }

    static AddItem(id, title, iconPath, offX, offY, action, rAction := "", sizeOpt := "h44 w-1", fallbackText := "", isSpecialAlign := false) {
        RcState.items[id] := RadialCluster.Item(id, title, iconPath, offX, offY, action, rAction, sizeOpt, fallbackText, isSpecialAlign)
    }
}

#Include %A_LineFile%\..\radialcluster\RcHotkeys.ahk
#Include %A_LineFile%\..\radialcluster\RcAliases.ahk
````

---

### 10. `Z-Lib\SysUtils.ahk`

* **文件名**：`SysUtils.ahk`
* **相对路径**：`Z-Lib\SysUtils.ahk`
* **绝对路径**：`C:\Users\raymond\Desktop\Hotkey-R\Z-Lib\SysUtils.ahk`
* **文件类型**：AutoHotkey 脚本 (`.ahk`)
* **代码行数**：1296 行

````autohotkey
﻿#Requires AutoHotkey v2.0
; ==============================================================================
; 文件: Z-Lib\SysUtils.ahk
; 说明: 系统级辅助工具集合 (DPI感测、安全锚点、防死锁剪贴板、无响应防护置顶、输入法切换、非阻塞通知服务与可靠 Python 寻址)
; ==============================================================================

class SysUtils {
    static fallbackToastGui     := ""
    static nextTipOverride      := ""
    static lastServerLaunchTick := 0
    static lastToastFailTick    := 0
    static hideFallbackTimerFn  := ""
    static hideToolTipTimerFn   := ""
    static ensureServerTimerFn  := ""
    static cachedSystemPyw      := ""
    static cachedSystemPy       := ""
    static lastPywProbeTick     := 0
    static lastPyProbeTick      := 0
    static serverLaunchCooldown := 30000
    static toastFailCooldown    := 15000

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

    ; --- 快速检测目标窗口是否无响应 (避免 AttachThreadInput 跨线程连坐卡死主线程) ---
    static IsWindowHung(hwnd) {
        if (!hwnd || !WinExist("ahk_id " . hwnd))
            return true
        if DllCall("User32\IsHungAppWindow", "Ptr", hwnd, "Int")
            return true
        res := 0
        ; WM_NULL (0x0000), SMTO_ABORTIFHUNG (0x0002), timeout = 50ms
        return !DllCall("User32\SendMessageTimeoutW", "Ptr", hwnd, "UInt", 0, "UPtr", 0, "Ptr", 0, "UInt", 0x0002, "UInt", 50, "UPtr*", &res)
    }

    ; --- 智能窗口前置与激活 (带无响应防护、双端跨线程输入绑定与 Z 序强制置顶) ---
    static BringToTop(hwnd) {
        if !hwnd || !WinExist("ahk_id " . hwnd)
            return

        if this.IsWindowHung(hwnd) {
            ; 目标窗口无响应时禁止 WinRestore/AttachThreadInput，改用异步置顶防止拖死 AHK 主线程
            ; SWP_NOSIZE (0x0001) | SWP_NOMOVE (0x0002) | SWP_SHOWWINDOW (0x0040) | SWP_ASYNCWINDOWPOS (0x4000) = 0x4043
            DllCall("User32\SetWindowPos", "Ptr", hwnd, "Ptr", 0, "Int", 0, "Int", 0, "Int", 0, "Int", 0, "UInt", 0x4043)
            return
        }

        try {
            if (WinGetMinMax("ahk_id " . hwnd) == -1)
                WinRestore("ahk_id " . hwnd)
        }

        curThread := DllCall("Kernel32\GetCurrentThreadId", "UInt")
        fgHwnd := DllCall("User32\GetForegroundWindow", "Ptr")
        fgHung := (fgHwnd && fgHwnd != hwnd) ? this.IsWindowHung(fgHwnd) : false
        fgThread := (fgHwnd && !fgHung) ? DllCall("User32\GetWindowThreadProcessId", "Ptr", fgHwnd, "Ptr", 0, "UInt") : 0
        targetThread := DllCall("User32\GetWindowThreadProcessId", "Ptr", hwnd, "Ptr", 0, "UInt")

        attachedFg := false
        attachedTgt := false
        try {
            if (fgThread && fgThread != curThread)
                attachedFg := DllCall("User32\AttachThreadInput", "UInt", curThread, "UInt", fgThread, "Int", 1) ? true : false
            if (targetThread && targetThread != curThread && targetThread != fgThread)
                attachedTgt := DllCall("User32\AttachThreadInput", "UInt", curThread, "UInt", targetThread, "Int", 1) ? true : false

            ; HWND_TOP (0) + SWP_NOSIZE (0x0001) | SWP_NOMOVE (0x0002) | SWP_SHOWWINDOW (0x0040) = 0x0043
            DllCall("User32\SetWindowPos", "Ptr", hwnd, "Ptr", 0, "Int", 0, "Int", 0, "Int", 0, "Int", 0, "UInt", 0x0043)
            DllCall("User32\BringWindowToTop", "Ptr", hwnd)
            DllCall("User32\SetForegroundWindow", "Ptr", hwnd)
            if (DllCall("User32\GetForegroundWindow", "Ptr") != hwnd) {
                try WinActivate("ahk_id " . hwnd)
            }
        } finally {
            if (attachedTgt)
                DllCall("User32\AttachThreadInput", "UInt", curThread, "UInt", targetThread, "Int", 0)
            if (attachedFg)
                DllCall("User32\AttachThreadInput", "UInt", curThread, "UInt", fgThread, "Int", 0)
        }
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

    static ScheduleEnsureNotificationServer() {
        if (this.ensureServerTimerFn == "")
            this.ensureServerTimerFn := () => SysUtils.EnsureNotificationServerRunning()
        SetTimer(this.ensureServerTimerFn, -1)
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
            if (this.lastToastFailTick == 0 || (A_TickCount - this.lastToastFailTick >= this.toastFailCooldown)) {
                payload := '{"text": "' . safeText . '", "duration": ' . dur . ', "type": "info"}'
                res := HttpHelper.PostJson("http://127.0.0.1:" . port . "/toast", payload, false, 80)
                if (res != "" && InStr(res, "OK")) {
                    this.lastToastFailTick := 0
                    return
                }
                this.lastToastFailTick := A_TickCount
            }

            ; 异步自愈通知微服务，严禁在热键钩子线程中同步 Sleep 阻塞
            this.ScheduleEnsureNotificationServer()
            if (this.hideToolTipTimerFn == "")
                this.hideToolTipTimerFn := () => ToolTip()
            ToolTip(text)
            SetTimer(this.hideToolTipTimerFn, -dur)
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

        if (this.lastToastFailTick == 0 || (A_TickCount - this.lastToastFailTick >= this.toastFailCooldown)) {
            res := HttpHelper.PostJson("http://127.0.0.1:" . port . "/toast", payload, false, 80)
            if (res != "" && InStr(res, "OK")) {
                this.lastToastFailTick := 0
                return
            }
            this.lastToastFailTick := A_TickCount
        }

        this.ScheduleEnsureNotificationServer()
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
        if (this.hideFallbackTimerFn == "")
            this.hideFallbackTimerFn := () => SysUtils.HideFallbackToast()
        SetTimer(this.hideFallbackTimerFn, -durationMs)
    }

    static HideFallbackToast(*) {
        if (this.hideFallbackTimerFn != "")
            SetTimer(this.hideFallbackTimerFn, 0)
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
        HttpHelper.PostJson("http://127.0.0.1:" . port . "/hide_toast", "{}", true, 80)
    }

    ; --- 独立通知服务运行状态自检与非阻塞唤醒 (127.0.0.1:15057，30s 冷却防雪崩) ---
    static EnsureNotificationServerRunning() {
        global PORT_Notification, APP_NotificationServerPy
        if (this.lastServerLaunchTick > 0 && (A_TickCount - this.lastServerLaunchTick < this.serverLaunchCooldown))
            return false

        port := IsSet(PORT_Notification) ? PORT_Notification : "15057"

        try {
            http := ComObject("WinHttp.WinHttpRequest.5.1")
            http.Open("GET", "http://127.0.0.1:" . port . "/ping", false)
            http.SetTimeouts(50, 50, 50, 80)
            http.Send()
            if (http.Status == 200) {
                this.lastToastFailTick := 0
                this.lastServerLaunchTick := 0
                return true
            }
        }

        serverScript := IsSet(APP_NotificationServerPy) ? APP_NotificationServerPy : (A_ScriptDir "\Z-Modules\notification_server.py")
        if !FileExist(serverScript)
            return false

        this.lastServerLaunchTick := A_TickCount
        SplitPath(serverScript,, &workDir)
        pywExe := this.ResolveValidPythonw(workDir)

        try {
            Run('"' pywExe '" "' serverScript '"', workDir, "Hide")
            return true
        } catch {
            return false
        }
    }

    ; --- 可靠 Python 解释器解析 (避开 Inkscape 等软件捆绑的精简 Python) ---
    static ParsePythonVersionScore(text) {
        if RegExMatch(text, "(\d+)\.(\d+)", &m)
            return Integer(m[1]) * 1000 + Integer(m[2])
        if RegExMatch(text, "(\d)(\d+)", &m)
            return Integer(m[1]) * 1000 + Integer(m[2])
        if RegExMatch(text, "(\d+)", &m)
            return Integer(m[1])
        return 0
    }

    static GetLatestRegistryPython(exeName := "pythonw.exe") {
        bestPath := ""
        bestScore := -1
        isWindowed := (StrLower(exeName) == "pythonw.exe")
        roots := [
            "HKEY_CURRENT_USER\Software\Python\PythonCore",
            "HKEY_LOCAL_MACHINE\SOFTWARE\Python\PythonCore"
        ]
        for root in roots {
            try {
                Loop Reg, root, "K" {
                    verName := A_LoopRegName
                    installKey := root "\" verName "\InstallPath"
                    cand := ""
                    try {
                        if (isWindowed) {
                            try cand := Trim(RegRead(installKey, "WindowedExecutablePath"), ' "')
                        } else {
                            try cand := Trim(RegRead(installKey, "ExecutablePath"), ' "')
                        }
                        if (cand == "") {
                            ip := Trim(RegRead(installKey), ' "')
                            if (ip != "")
                                cand := RTrim(ip, "\") "\" exeName
                        }
                    }
                    if (cand != "" && FileExist(cand) && !InStr(StrLower(cand), "inkscape")) {
                        score := this.ParsePythonVersionScore(verName)
                        if (score > bestScore) {
                            bestScore := score
                            bestPath := cand
                        }
                    }
                }
            }
        }
        return bestPath
    }

    static ResolvePythonBinary(workDir := "", exeName := "pythonw.exe") {
        isWindowed := (StrLower(exeName) == "pythonw.exe")

        ; 1. 优先项目/模块虚拟环境
        candidates := []
        if (workDir != "")
            candidates.Push(RTrim(workDir, "\") "\venv\Scripts\" exeName)
        candidates.Push(A_ScriptDir "\venv\Scripts\" exeName)
        candidates.Push(A_ScriptDir "\.venv\Scripts\" exeName)
        for p in candidates {
            if FileExist(p)
                return p
        }

        ; 2. 系统级解释器缓存 (60 秒内且文件仍存在时直接复用)
        cachedVal := isWindowed ? this.cachedSystemPyw : this.cachedSystemPy
        lastTick  := isWindowed ? this.lastPywProbeTick : this.lastPyProbeTick
        if (cachedVal != "" && FileExist(cachedVal) && (A_TickCount - lastTick < 60000))
            return cachedVal

        ; 3. 优先查询 Python 官方注册表 PythonCore (不会被 Inkscape PATH 劫持)
        bestPath := this.GetLatestRegistryPython(exeName)

        ; 4. 修复原 "D" 枚举缺陷: 先枚举 Python* 目录，再拼接可执行文件名
        if (bestPath == "") {
            scanRoots := [
                EnvGet("LOCALAPPDATA") "\Programs\Python",
                "C:",
                EnvGet("ProgramFiles"),
                EnvGet("ProgramFiles(x86)")
            ]
            bestScore := -1
            for rootDir in scanRoots {
                if (rootDir == "")
                    continue
                try {
                    Loop Files, RTrim(rootDir, "\") "\Python*", "D" {
                        exe := RTrim(A_LoopFileFullPath, "\") "\" exeName
                        if (FileExist(exe) && !InStr(StrLower(exe), "inkscape")) {
                            score := this.ParsePythonVersionScore(A_LoopFileName)
                            if (score > bestScore) {
                                bestScore := score
                                bestPath := exe
                            }
                        }
                    }
                }
            }
        }

        ; 5. 回退尝试官方 Python Launcher (pyw.exe / py.exe)
        if (bestPath == "") {
            launcherName := isWindowed ? "pyw.exe" : "py.exe"
            for lp in [A_WinDir "\" launcherName, EnvGet("LOCALAPPDATA") "\Programs\Python\Launcher\" launcherName] {
                if (lp != "" && FileExist(lp)) {
                    bestPath := lp
                    break
                }
            }
        }

        if (bestPath != "") {
            if (isWindowed) {
                this.cachedSystemPyw  := bestPath
                this.lastPywProbeTick := A_TickCount
            } else {
                this.cachedSystemPy  := bestPath
                this.lastPyProbeTick := A_TickCount
            }
            return bestPath
        }

        if (isWindowed)
            this.lastPywProbeTick := A_TickCount
        else
            this.lastPyProbeTick := A_TickCount

        return exeName
    }

    static ResolveValidPythonw(workDir := "") {
        return this.ResolvePythonBinary(workDir, "pythonw.exe")
    }

    static ResolveValidPython(workDir := "") {
        return this.ResolvePythonBinary(workDir, "python.exe")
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
* **代码行数**：1293 行

````autohotkey
#Requires AutoHotkey v2.0
; ==============================================================================
; 文件: Lib\WindowCycle.ahk
; 说明: 多显示器感知、屏幕窗口焦点历史循环轮换游标引擎与窗口手势工具
; ==============================================================================

class WindowCycle {
    ; 按 HMONITOR 记录由 desktop.png 最小化的窗口，兜底跨屏最大化窗口 rcNormalPosition 偏移场景
    static lastDesktopMinimized := Map()

    ; 按 HMONITOR 独立记录 Win+D 状态快照：窗口状态 (0/1)、坐标尺寸、显示器句柄、Z 序与活动窗口
    static winDSnapshot        := Map()  ; hwnd -> { minMax, x, y, w, h, monHandle, zOrder }
    static winDOrderByMon      := Map()  ; hMon -> Array<hwnd>
    static winDLastActiveByMon := Map()  ; hMon -> hwnd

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

    ; --- 根据 HMONITOR 句柄读取显示器工作区边界 (校验显示器是否仍然在线) ---
    static GetMonitorWorkAreaByHandle(hMon, &wL, &wT, &wR, &wB) {
        wL := 0, wT := 0, wR := 0, wB := 0
        if (!hMon)
            return false

        mi := Buffer(40, 0)
        NumPut("UInt", 40, mi, 0)
        if !DllCall("User32\GetMonitorInfoW", "Ptr", hMon, "Ptr", mi)
            return false

        wL := NumGet(mi, 20, "Int")
        wT := NumGet(mi, 24, "Int")
        wR := NumGet(mi, 28, "Int")
        wB := NumGet(mi, 32, "Int")
        return (wR > wL && wB > wT)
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

    ; --- 校验是否为 Win+D 可管理的常规桌面应用窗口 (排除桌面挂件/PecoFence 无窗口组件/悬浮工具栏) ---
    static IsValidWinDWindow(hwnd, myPID := 0) {
        if !this.IsValidNormalWindow(hwnd, myPID)
            return false

        cls     := ""
        title   := ""
        style   := 0
        exStyle := 0
        minMax  := 0
        try {
            cls     := WinGetClass("ahk_id " . hwnd)
            title   := Trim(WinGetTitle("ahk_id " . hwnd))
            style   := WinGetStyle("ahk_id " . hwnd)
            exStyle := WinGetExStyle("ahk_id " . hwnd)
            minMax  := WinGetMinMax("ahk_id " . hwnd)
        } catch {
            return false
        }

        if (title == "" || title == "RaymondPinnedCluster")
            return false

        if (cls == "TopLevelWindowForOverflowXamlIsland" || InStr(cls, "Popup"))
            return false

        ; 跳过子窗口 (WS_CHILD) 与无焦点浮层 (未显式声明 WS_EX_APPWINDOW)
        if (style & 0x40000000)
            return false

        hasAppWindow := (exStyle & 0x00040000) != 0  ; WS_EX_APPWINDOW
        if ((exStyle & 0x08000000) && !hasAppWindow) ; WS_EX_NOACTIVATE
            return false

        ; 跳过附着于桌面 (Progman/WorkerW) 的桌面栅栏/挂件
        parentHwnd := DllCall("User32\GetParent", "Ptr", hwnd, "Ptr")
        if (parentHwnd) {
            pCls := ""
            try pCls := WinGetClass("ahk_id " . parentHwnd)
            if (pCls == "Progman" || pCls == "WorkerW")
                return false
        }

        ; 跳过隶属于桌面或可见主窗口的子对话框 (主窗口最小化/恢复时会自动跟随)
        ownerHwnd := DllCall("User32\GetWindow", "Ptr", hwnd, "UInt", 4, "Ptr") ; GW_OWNER
        if (ownerHwnd && !hasAppWindow) {
            oCls := ""
            try oCls := WinGetClass("ahk_id " . ownerHwnd)
            if (oCls == "Progman" || oCls == "WorkerW")
                return false
            if DllCall("User32\IsWindowVisible", "Ptr", ownerHwnd)
                return false
        }

        ; 仅接管具备最小化按钮、标准标题栏菜单或显式声明为应用窗口的真实窗体
        hasCaption := (style & 0x00C00000) == 0x00C00000 ; WS_CAPTION
        hasSysMenu := (style & 0x00080000) != 0          ; WS_SYSMENU
        hasMinBox  := (style & 0x00020000) != 0          ; WS_MINIMIZEBOX
        if !(hasMinBox || (hasCaption && hasSysMenu) || hasAppWindow)
            return false

        ; 专属保护：过滤 PecoFence 无窗口桌面栅栏组件 (放行 PecoFence Settings)
        procName := ""
        try procName := WinGetProcessName("ahk_id " . hwnd)
        if (procName != "" && RegExMatch(procName, "i)pecofence") && !this.IsStandardAppWindow(hwnd))
            return false

        ; 尺寸校验 (最小化窗口读取 rcNormalPosition，兼容主屏左侧负坐标副屏)
        if (minMax == -1) {
            wp := Buffer(44, 0)
            NumPut("UInt", 44, wp, 0)
            if !DllCall("User32\GetWindowPlacement", "Ptr", hwnd, "Ptr", wp)
                return false
            rcL := NumGet(wp, 28, "Int")
            rcT := NumGet(wp, 32, "Int")
            rcR := NumGet(wp, 36, "Int")
            rcB := NumGet(wp, 40, "Int")
            if ((rcR - rcL) <= 60 || (rcB - rcT) <= 60)
                return false
        } else {
            wx := 0, wy := 0, ww := 0, wh := 0
            try WinGetPos(&wx, &wy, &ww, &wh, "ahk_id " . hwnd)
            catch
                return false
            if (ww <= 60 || wh <= 60 || wx <= -10000 || wy <= -10000)
                return false
        }

        return true
    }

    ; --- 清理已销毁或已被用户提前恢复的 Win+D 快照与分屏记录 ---
    static PruneWinDState() {
        stale := []
        for h, _ in this.winDSnapshot {
            if (!h || !WinExist("ahk_id " . h)) {
                stale.Push(h)
                continue
            }
            try {
                if (WinGetMinMax("ahk_id " . h) != -1)
                    stale.Push(h)
            } catch {
                stale.Push(h)
            }
        }
        for h in stale {
            if this.winDSnapshot.Has(h)
                this.winDSnapshot.Delete(h)
        }

        emptyMons := []
        for monKey, ordList in this.winDOrderByMon {
            kept := []
            for h in ordList {
                if (this.winDSnapshot.Has(h) && this.winDSnapshot[h].monHandle == monKey)
                    kept.Push(h)
            }
            if (kept.Length == 0)
                emptyMons.Push(monKey)
            else
                this.winDOrderByMon[monKey] := kept
        }
        for monKey in emptyMons {
            if this.winDOrderByMon.Has(monKey)
                this.winDOrderByMon.Delete(monKey)
        }

        staleActMons := []
        for monKey, actHwnd in this.winDLastActiveByMon {
            if (!actHwnd || !this.winDSnapshot.Has(actHwnd) || this.winDSnapshot[actHwnd].monHandle != monKey)
                staleActMons.Push(monKey)
        }
        for monKey in staleActMons {
            if this.winDLastActiveByMon.Has(monKey)
                this.winDLastActiveByMon.Delete(monKey)
        }
    }

    static RemoveHwndFromOtherWinDMonitors(keepMonHandle, hwndSet) {
        if (hwndSet.Count == 0)
            return

        emptyMons := []
        for monKey, ordList in this.winDOrderByMon {
            if (monKey == keepMonHandle)
                continue
            filtered := []
            for h in ordList {
                if !hwndSet.Has(h)
                    filtered.Push(h)
            }
            if (filtered.Length == 0)
                emptyMons.Push(monKey)
            else
                this.winDOrderByMon[monKey] := filtered
        }
        for monKey in emptyMons {
            if this.winDOrderByMon.Has(monKey)
                this.winDOrderByMon.Delete(monKey)
        }

        staleAct := []
        for monKey, actHwnd in this.winDLastActiveByMon {
            if (monKey != keepMonHandle && hwndSet.Has(actHwnd))
                staleAct.Push(monKey)
        }
        for monKey in staleAct {
            if this.winDLastActiveByMon.Has(monKey)
                this.winDLastActiveByMon.Delete(monKey)
        }
    }

    static CaptureWinDSnapshot(hwnd, minMax, monHandle, zOrder) {
        wx := 0, wy := 0, ww := 0, wh := 0
        try WinGetPos(&wx, &wy, &ww, &wh, "ahk_id " . hwnd)
        return {
            minMax: minMax,
            x: wx,
            y: wy,
            w: ww,
            h: wh,
            monHandle: monHandle,
            zOrder: zOrder
        }
    }

    static MinimizeSingleWindow(hwnd) {
        if (!hwnd || !WinExist("ahk_id " . hwnd))
            return false

        if SysUtils.IsWindowHung(hwnd) {
            DllCall("User32\ShowWindowAsync", "Ptr", hwnd, "Int", 7) ; SW_SHOWMINNOACTIVE
            return true
        }

        try {
            if (WinGetMinMax("ahk_id " . hwnd) == -1)
                return true

            ; 优先 SW_SHOWMINNOACTIVE (7)，避免批量最小化期间中间窗口闪烁抢焦点
            DllCall("User32\ShowWindow", "Ptr", hwnd, "Int", 7)
            if (WinExist("ahk_id " . hwnd) && WinGetMinMax("ahk_id " . hwnd) != -1)
                WinMinimize("ahk_id " . hwnd)
            if (WinExist("ahk_id " . hwnd) && WinGetMinMax("ahk_id " . hwnd) != -1)
                DllCall("User32\ShowWindow", "Ptr", hwnd, "Int", 6) ; SW_MINIMIZE 兜底

            return (WinExist("ahk_id " . hwnd) && WinGetMinMax("ahk_id " . hwnd) == -1)
        } catch {
            return false
        }
    }

    static RestoreSingleWindow(hwnd, snap := "") {
        if (!hwnd || !WinExist("ahk_id " . hwnd))
            return false

        ; 恢复期间短暂抑制 WindowTileManager 自动吸附，避免触发置顶槽位驱逐或 Win+Tab 弹跳
        if IsSet(WindowTileManager)
            WindowTileManager.SuppressAutoTile(hwnd, 1000)

        if SysUtils.IsWindowHung(hwnd) {
            DllCall("User32\ShowWindowAsync", "Ptr", hwnd, "Int", 9) ; SW_RESTORE
            return true
        }

        try {
            if (WinGetMinMax("ahk_id " . hwnd) != -1)
                return false

            WinRestore("ahk_id " . hwnd)
            if (WinExist("ahk_id " . hwnd) && WinGetMinMax("ahk_id " . hwnd) == -1)
                DllCall("User32\ShowWindow", "Ptr", hwnd, "Int", 9) ; SW_RESTORE 兜底

            if (!WinExist("ahk_id " . hwnd) || WinGetMinMax("ahk_id " . hwnd) == -1)
                return false

            if IsObject(snap) {
                curMinMax := WinGetMinMax("ahk_id " . hwnd)
                wL := 0, wT := 0, wR := 0, wB := 0
                hasMon := this.GetMonitorWorkAreaByHandle(snap.monHandle, &wL, &wT, &wR, &wB)

                if (snap.minMax == 1) {
                    curMonH := DllCall("User32\MonitorFromWindow", "Ptr", hwnd, "UInt", 2, "Ptr")
                    if (curMinMax != 1 || (hasMon && curMonH && curMonH != snap.monHandle)) {
                        if (curMinMax == 1) {
                            DllCall("User32\ShowWindow", "Ptr", hwnd, "Int", 1) ; SW_SHOWNORMAL
                            Sleep(10)
                        }
                        if (hasMon) {
                            WinMove(wL, wT, wR - wL, wB - wT, "ahk_id " . hwnd)
                            Sleep(10)
                        }
                        WinMaximize("ahk_id " . hwnd)
                        if (WinExist("ahk_id " . hwnd) && WinGetMinMax("ahk_id " . hwnd) != 1)
                            DllCall("User32\ShowWindow", "Ptr", hwnd, "Int", 3) ; SW_MAXIMIZE 兜底
                    }
                } else if (snap.minMax == 0) {
                    if (curMinMax == 1) {
                        DllCall("User32\ShowWindow", "Ptr", hwnd, "Int", 1) ; SW_SHOWNORMAL
                        Sleep(10)
                    }
                    if (hasMon && snap.w > 60 && snap.h > 60 && snap.x > -10000 && snap.y > -10000) {
                        cx := 0, cy := 0, cw := 0, ch := 0
                        WinGetPos(&cx, &cy, &cw, &ch, "ahk_id " . hwnd)
                        if (Abs(cx - snap.x) > 2 || Abs(cy - snap.y) > 2 || Abs(cw - snap.w) > 2 || Abs(ch - snap.h) > 2) {
                            WinMove(snap.x, snap.y, snap.w, snap.h, "ahk_id " . hwnd)
                        }
                    }
                }
            }
            return true
        } catch {
            return false
        }
    }

    static ClearFromDesktopMinCache(hwndSet) {
        if (hwndSet.Count == 0 || this.lastDesktopMinimized.Count == 0)
            return

        emptyMons := []
        for monKey, prevList in this.lastDesktopMinimized {
            filtered := []
            for h in prevList {
                if (!hwndSet.Has(h) && WinExist("ahk_id " . h))
                    filtered.Push(h)
            }
            if (filtered.Length == 0)
                emptyMons.Push(monKey)
            else
                this.lastDesktopMinimized[monKey] := filtered
        }
        for monKey in emptyMons {
            if this.lastDesktopMinimized.Has(monKey)
                this.lastDesktopMinimized.Delete(monKey)
        }
    }

    ; --- Win+D 仅作用于当前鼠标所在屏幕：有窗口则最小化本屏窗口；无可见窗口且有最小化窗口则恢复本屏至原大小与位置 ---
    static ToggleShowDesktopOnMouseMonitor() {
        oldCoord := A_CoordModeMouse
        CoordMode("Mouse", "Screen")
        MouseGetPos(&mX, &mY)
        CoordMode("Mouse", oldCoord)

        ; 使用 Win32 原生 HMONITOR 句柄锁定鼠标所在显示器 (MONITOR_DEFAULTTONEAREST = 2)
        pt := ((mY & 0xFFFFFFFF) << 32) | (mX & 0xFFFFFFFF)
        targetMonHandle := DllCall("User32\MonitorFromPoint", "Int64", pt, "UInt", 2, "Ptr")
        if !targetMonHandle
            return

        this.PruneWinDState()

        myPID := ProcessExist()
        visibleWins   := []
        minimizedWins := []
        seenMinMap    := Map()

        for hwnd in WinGetList() {
            if !this.IsValidWinDWindow(hwnd, myPID)
                continue

            minMax := 0
            try minMax := WinGetMinMax("ahk_id " . hwnd)
            catch
                continue

            ; 对已被 Win+D 记录的最小化窗口优先使用快照里的显示器句柄 (避免跨屏最大化窗口 rcNormalPosition 偏移)
            winMonHandle := 0
            if (minMax == -1 && this.winDSnapshot.Has(hwnd)) {
                snapMon := this.winDSnapshot[hwnd].monHandle
                tmpL := 0, tmpT := 0, tmpR := 0, tmpB := 0
                if this.GetMonitorWorkAreaByHandle(snapMon, &tmpL, &tmpT, &tmpR, &tmpB)
                    winMonHandle := snapMon
            }
            if (!winMonHandle)
                winMonHandle := this.GetWindowMonitorHandle(hwnd)

            if (winMonHandle != targetMonHandle)
                continue

            if (minMax == -1) {
                minimizedWins.Push(hwnd)
                seenMinMap[hwnd] := true
            } else {
                visibleWins.Push({ hwnd: hwnd, minMax: minMax })
            }
        }

        ; 分支 A：当前鼠标所在屏幕仍有非最小化窗口 -> 仅最小化本屏窗口并记录本屏快照
        if (visibleWins.Length > 0) {
            fgHwnd         := DllCall("User32\GetForegroundWindow", "Ptr")
            minimizedCount := 0
            newOrder       := []
            newlyMinSet    := Map()
            newActive      := 0

            for idx, item in visibleWins {
                hwnd := item.hwnd
                snap := this.CaptureWinDSnapshot(hwnd, item.minMax, targetMonHandle, idx)

                if IsSet(WindowTileManager) {
                    WindowTileManager.CancelPendingAutoTile(hwnd)
                    WindowTileManager.CancelEnforceForHwnd(hwnd)
                }

                if this.MinimizeSingleWindow(hwnd) {
                    this.winDSnapshot[hwnd] := snap
                    newOrder.Push(hwnd)
                    newlyMinSet[hwnd] := true
                    minimizedCount++
                    if (hwnd == fgHwnd)
                        newActive := hwnd
                }
            }

            if (minimizedCount > 0) {
                this.ClearFromDesktopMinCache(newlyMinSet)
                this.RemoveHwndFromOtherWinDMonitors(targetMonHandle, newlyMinSet)

                ; 若当前屏幕此前仍有由 Win+D 最小化且未恢复的窗口，追加至列表尾部保持原有层级
                if (this.winDOrderByMon.Has(targetMonHandle)) {
                    for h in this.winDOrderByMon[targetMonHandle] {
                        if (!newlyMinSet.Has(h) && this.winDSnapshot.Has(h) && this.winDSnapshot[h].monHandle == targetMonHandle)
                            newOrder.Push(h)
                    }
                }
                this.winDOrderByMon[targetMonHandle]      := newOrder
                this.winDLastActiveByMon[targetMonHandle] := newActive ? newActive : newOrder[1]

                ; 仅当前台焦点原本就在被最小化的当前屏幕时，才切换至 Progman，避免干扰其它屏幕焦点
                if (fgHwnd && newlyMinSet.Has(fgHwnd) && WinExist("ahk_class Progman")) {
                    try WinActivate("ahk_class Progman")
                }
                SysUtils.ShowTip("🖥️ 已最小化当前屏幕的 " . minimizedCount . " 个窗口", 1400)
                return
            }

            SysUtils.ShowTip("⚠ 未能最小化当前屏幕窗口", 1200)
            return
        }

        ; 分支 B：当前屏幕无可见窗口且存在最小化窗口 -> 合并本屏 desktop.png 缓存并按逆 Z 序恢复原大小与位置
        if (this.lastDesktopMinimized.Has(targetMonHandle)) {
            for cachedHwnd in this.lastDesktopMinimized[targetMonHandle] {
                if (seenMinMap.Has(cachedHwnd) || !WinExist("ahk_id " . cachedHwnd))
                    continue
                if (this.winDSnapshot.Has(cachedHwnd) && this.winDSnapshot[cachedHwnd].monHandle != targetMonHandle)
                    continue
                if !this.IsValidWinDWindow(cachedHwnd, myPID)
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
            monOrder := this.winDOrderByMon.Has(targetMonHandle) ? this.winDOrderByMon[targetMonHandle] : []
            inOrderSet := Map()
            for h in monOrder {
                inOrderSet[h] := true
            }

            restoreQueue := []

            ; 1. 先恢复非本次 monOrder 记录的本屏最小化窗口 (如手动最小化或 desktop.png 最小化)
            idx := minimizedWins.Length
            while (idx >= 1) {
                hwnd := minimizedWins[idx]
                idx--
                if (!inOrderSet.Has(hwnd))
                    restoreQueue.Push(hwnd)
            }

            ; 2. 再按 monOrder 逆序恢复 (从底层到顶层)，还原当前屏幕最小化前的层叠先后顺序
            idx := monOrder.Length
            while (idx >= 1) {
                hwnd := monOrder[idx]
                idx--
                if (seenMinMap.Has(hwnd))
                    restoreQueue.Push(hwnd)
            }

            restoredCount   := 0
            topRestoredHwnd := 0
            restoredSet     := Map()

            for hwnd in restoreQueue {
                snap := this.winDSnapshot.Has(hwnd) ? this.winDSnapshot[hwnd] : ""
                if this.RestoreSingleWindow(hwnd, snap) {
                    restoredCount++
                    restoredSet[hwnd] := true
                    topRestoredHwnd := hwnd
                }
            }

            monLastActive := this.winDLastActiveByMon.Has(targetMonHandle) ? this.winDLastActiveByMon[targetMonHandle] : 0
            focusHwnd := 0
            if (monLastActive && restoredSet.Has(monLastActive) && WinExist("ahk_id " . monLastActive))
                focusHwnd := monLastActive
            else if (topRestoredHwnd && WinExist("ahk_id " . topRestoredHwnd))
                focusHwnd := topRestoredHwnd

            this.ClearFromDesktopMinCache(restoredSet)
            for h, _ in restoredSet {
                if this.winDSnapshot.Has(h)
                    this.winDSnapshot.Delete(h)
            }
            this.PruneWinDState()

            if (focusHwnd) {
                SysUtils.BringToTop(focusHwnd)
            }

            if (restoredCount > 0) {
                SysUtils.ShowTip("🔄 已恢复当前屏幕的 " . restoredCount . " 个窗口", 1400)
                return
            }
        }

        SysUtils.ShowTip("ℹ 当前屏幕没有可操作的窗口", 1200)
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

; #LButton 已迁移至 Z-Modules\Hotkeys.ahk ($#LButton::HandleWinLButton)，实现与 Menu+左键一致的槽位窗口切换与长按窗口列表
#`::WindowCycle.Cycle()

#j::WindowCycle.RestoreAllMinimized()

; 全局别名与悬浮图标触发入口
CycleMonitorWindows(*)            => WindowCycle.Cycle()
ResetCycleState()                 => WindowCycle.ResetState()
TriggerToggleShowDesktopMonitor(*) => WindowCycle.ToggleShowDesktopOnMouseMonitor()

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

### 12. `Z-Lib\radialcluster\RcAliases.ahk`

* **文件名**：`RcAliases.ahk`
* **相对路径**：`Z-Lib\radialcluster\RcAliases.ahk`
* **绝对路径**：`C:\Users\raymond\Desktop\Hotkey-R\Z-Lib\radialcluster\RcAliases.ahk`
* **文件类型**：AutoHotkey 脚本 (`.ahk`)
* **代码行数**：155 行

````autohotkey
#Requires AutoHotkey v2.0
; ==============================================================================
; 文件: Z-Lib\radialcluster\RcAliases.ahk
; 说明: 完全向下兼容的全局调度别名 (Show* / Hide*)
; ==============================================================================

ShowAllFloatingIcons(duration := -1, movePinned := true) => RadialCluster.ShowAll(duration, movePinned)
HideAllFloatingGuis(*)                 => RadialCluster.HideAll()
GetHoveredFloatingGui()                => RadialCluster.GetHovered()
IsRecordOriginalPending()              => RadialCluster.IsRecordOriginalPending()

ShowPadlockIcon(duration := -1)       => RadialCluster.ShowItem("padlock", duration)
HidePadlockIcon(*)                      => RadialCluster.HideItem("padlock")
ShowPromptManagerIcon(duration := -1) => RadialCluster.ShowItem("prompt_manager", duration)
HidePromptManagerIcon(*)                => RadialCluster.HideItem("prompt_manager")
ShowPromptIcon(duration := -1)        => RadialCluster.ShowItem("prompt", duration)
HidePromptIcon(*)                       => RadialCluster.HideItem("prompt")
ShowSnipastePasteIcon(duration := -1) => RadialCluster.ShowItem("snipaste_paste", duration)
HideSnipastePasteIcon(*)                => RadialCluster.HideItem("snipaste_paste")
ShowOpenAIIcon(duration := -1)        => RadialCluster.ShowItem("openai", duration)
HideOpenAIIcon(*)                       => RadialCluster.HideItem("openai")
ShowWeChatIcon(duration := -1)        => RadialCluster.ShowItem("wechat", duration)
HideWeChatIcon(*)                       => RadialCluster.HideItem("wechat")
ShowFloatingIcon(duration := -1)      => RadialCluster.ShowItem("gemini", duration)
HideFloatingIcon(*)                     => RadialCluster.HideItem("gemini")
ShowClaudeIcon(duration := -1)        => RadialCluster.ShowItem("claude", duration)
HideClaudeIcon(*)                       => RadialCluster.HideItem("claude")
ShowQuickAllIcon(duration := -1)      => RadialCluster.ShowItem("quick-all", duration)
HideQuickAllIcon(*)                     => RadialCluster.HideItem("quick-all")
ShowPixPinIcon(duration := -1)        => RadialCluster.ShowItem("pixpin", duration)
HidePixPinIcon(*)                       => RadialCluster.HideItem("pixpin")
ShowSnipasteIcon(duration := -1)      => RadialCluster.ShowItem("snipaste", duration)
HideSnipasteIcon(*)                     => RadialCluster.HideItem("snipaste")
ShowOcrIcon(duration := -1)           => RadialCluster.ShowItem("ocr", duration)
HideOcrIcon(*)                          => RadialCluster.HideItem("ocr")
ShowExcerptIcon(duration := -1)       => RadialCluster.ShowItem("excerpt", duration)
HideExcerptIcon(*)                      => RadialCluster.HideItem("excerpt")
ShowDouYinIcon(duration := -1)        => RadialCluster.ShowItem("douyin", duration)
HideDouYinIcon(*)                       => RadialCluster.HideItem("douyin")
ShowTikTokIcon(duration := -1)        => RadialCluster.ShowItem("tiktok", duration)
HideTikTokIcon(*)                       => RadialCluster.HideItem("tiktok")
ShowXIcon(duration := -1)             => RadialCluster.ShowItem("x", duration)
HideXIcon(*)                            => RadialCluster.HideItem("x")
ShowRedditIcon(duration := -1)        => RadialCluster.ShowItem("reddit", duration)
HideRedditIcon(*)                       => RadialCluster.HideItem("reddit")
ShowZhihuIcon(duration := -1)         => RadialCluster.ShowItem("zhihu", duration)
HideZhihuIcon(*)                        => RadialCluster.HideItem("zhihu")
ShowBilibiliIcon(duration := -1)      => RadialCluster.ShowItem("bilibili", duration)
HideBilibiliIcon(*)                     => RadialCluster.HideItem("bilibili")
ShowXiaohongshuIcon(duration := -1)   => RadialCluster.ShowItem("xiaohongshu", duration)
HideXiaohongshuIcon(*)                  => RadialCluster.HideItem("xiaohongshu")
ShowYouTubeIcon(duration := -1)       => RadialCluster.ShowItem("youtube", duration)
HideYouTubeIcon(*)                      => RadialCluster.HideItem("youtube")
ShowGithubIcon(duration := -1)        => RadialCluster.ShowItem("github", duration)
HideGithubIcon(*)                       => RadialCluster.HideItem("github")
ShowGoogleIcon(duration := -1)        => RadialCluster.ShowItem("google", duration)
HideGoogleIcon(*)                       => RadialCluster.HideItem("google")
ShowGoogleImageIcon(duration := -1)   => RadialCluster.ShowItem("google_image", duration)
HideGoogleImageIcon(*)                  => RadialCluster.HideItem("google_image")
ShowGoogleLensIcon(duration := -1)    => RadialCluster.ShowItem("google_lens", duration)
HideGoogleLensIcon(*)                   => RadialCluster.HideItem("google_lens")
ShowGoogleScholarIcon(duration := -1) => RadialCluster.ShowItem("google_scholar", duration)
HideGoogleScholarIcon(*)                => RadialCluster.HideItem("google_scholar")
ShowEdgeIcon(duration := -1)          => RadialCluster.ShowItem("edge", duration)
HideEdgeIcon(*)                         => RadialCluster.HideItem("edge")
ShowFirefoxIcon(duration := -1)       => RadialCluster.ShowItem("firefox", duration)
HideFirefoxIcon(*)                      => RadialCluster.HideItem("firefox")
ShowShoppingIcon(duration := -1)      => RadialCluster.ShowItem("shopping", duration)
HideShoppingIcon(*)                     => RadialCluster.HideItem("shopping")
ShowZLibraryIcon(duration := -1)      => RadialCluster.ShowItem("zlibrary", duration)
HideZLibraryIcon(*)                     => RadialCluster.HideItem("zlibrary")
ShowAnnaIcon(duration := -1)          => RadialCluster.ShowItem("anna", duration)
HideAnnaIcon(*)                         => RadialCluster.HideItem("anna")
ShowSemiconductorIcon(duration := -1) => RadialCluster.ShowItem("semiconductor", duration)
HideSemiconductorIcon(*)                => RadialCluster.HideItem("semiconductor")
ShowMathIcon(duration := -1)          => RadialCluster.ShowItem("math", duration)
HideMathIcon(*)                         => RadialCluster.HideItem("math")
ShowPcbIcon(duration := -1)           => RadialCluster.ShowItem("pcb", duration)
HidePcbIcon(*)                          => RadialCluster.HideItem("pcb")
ShowTranslateIcon(duration := -1)     => RadialCluster.ShowItem("translate", duration)
HideTranslateIcon(*)                    => RadialCluster.HideItem("translate")
ShowEnglishDictIcon(duration := -1)   => RadialCluster.ShowItem("english_dict", duration)
HideEnglishDictIcon(*)                  => RadialCluster.HideItem("english_dict")
ShowYouGlishIcon(duration := -1)      => RadialCluster.ShowItem("youglish", duration)
HideYouGlishIcon(*)                     => RadialCluster.HideItem("youglish")
ShowKokoroTtsIcon(duration := -1)     => RadialCluster.ShowItem("kokoro_tts", duration)
HideKokoroTtsIcon(*)                    => RadialCluster.HideItem("kokoro_tts")
ShowChatTtsIcon(duration := -1)       => RadialCluster.ShowItem("chat_tts", duration)
HideChatTtsIcon(*)                      => RadialCluster.HideItem("chat_tts")
ShowOriginalIcon(duration := -1)      => RadialCluster.ShowItem("original", duration)
HideOriginalIcon(*)                     => RadialCluster.HideItem("original")
ShowEverythingIcon(duration := -1)    => RadialCluster.ShowItem("everything", duration)
HideEverythingIcon(*)                   => RadialCluster.HideItem("everything")
ShowAnytxtIcon(duration := -1)        => RadialCluster.ShowItem("anytxt", duration)
HideAnytxtIcon(*)                       => RadialCluster.HideItem("anytxt")
ShowPwaIcon(duration := -1)           => RadialCluster.ShowItem("pwa", duration)
HidePwaIcon(*)                          => RadialCluster.HideItem("pwa")
ShowWindowsListIcon(duration := -1)   => RadialCluster.ShowItem("windows_list", duration)
HideWindowsListIcon(*)                  => RadialCluster.HideItem("windows_list")
ShowFindIcon(duration := -1)          => RadialCluster.ShowItem("find", duration)
HideFindIcon(*)                         => RadialCluster.HideItem("find")
ShowCopyIcon(duration := -1)          => RadialCluster.ShowItem("copy", duration)
HideCopyIcon(*)                         => RadialCluster.HideItem("copy")
ShowPasteIcon(duration := -1)         => RadialCluster.ShowItem("paste", duration)
HidePasteIcon(*)                        => RadialCluster.HideItem("paste")
ShowBackspaceIcon(duration := -1)     => RadialCluster.ShowItem("backspace", duration)
HideBackspaceIcon(*)                    => RadialCluster.HideItem("backspace")
ShowUndoIcon(duration := -1)          => RadialCluster.ShowItem("undo", duration)
HideUndoIcon(*)                         => RadialCluster.HideItem("undo")
ShowCopyQIcon(duration := -1)         => RadialCluster.ShowItem("copyq", duration)
HideCopyQIcon(*)                        => RadialCluster.HideItem("copyq")
ShowWeTypeIcon(duration := -1)        => RadialCluster.ShowItem("wetype", duration)
HideWeTypeIcon(*)                       => RadialCluster.HideItem("wetype")
ShowPauseIcon(duration := -1)         => RadialCluster.ShowItem("pause", duration)
HidePauseIcon(*)                        => RadialCluster.HideItem("pause")
ShowMaximizeIcon(duration := -1)      => RadialCluster.ShowItem("maximize_win", duration)
HideMaximizeIcon(*)                     => RadialCluster.HideItem("maximize_win")
ShowPinWindowIcon(duration := -1)     => RadialCluster.ShowItem("pin_window", duration)
HidePinWindowIcon(*)                    => RadialCluster.HideItem("pin_window")
ShowDesktopIcon(duration := -1)       => RadialCluster.ShowItem("show_desktop", duration)
HideDesktopIcon(*)                      => RadialCluster.HideItem("show_desktop")
ShowTile1Icon(duration := -1)         => RadialCluster.ShowItem("tile_1", duration)
HideTile1Icon(*)                        => RadialCluster.HideItem("tile_1")
ShowTile2Icon(duration := -1)         => RadialCluster.ShowItem("tile_2", duration)
HideTile2Icon(*)                        => RadialCluster.HideItem("tile_2")
ShowTile3Icon(duration := -1)         => RadialCluster.ShowItem("tile_3", duration)
HideTile3Icon(*)                        => RadialCluster.HideItem("tile_3")
ShowTile4Icon(duration := -1)         => RadialCluster.ShowItem("tile_4", duration)
HideTile4Icon(*)                        => RadialCluster.HideItem("tile_4")
ShowTile5Icon(duration := -1)         => RadialCluster.ShowItem("tile_5", duration)
HideTile5Icon(*)                        => RadialCluster.HideItem("tile_5")
ShowTile6Icon(duration := -1)         => RadialCluster.ShowItem("tile_6", duration)
HideTile6Icon(*)                        => RadialCluster.HideItem("tile_6")
ShowVSCodeIcon(duration := -1)        => RadialCluster.ShowItem("vscode", duration)
HideVSCodeIcon(*)                       => RadialCluster.HideItem("vscode")
ShowPowerShellIcon(duration := -1)    => RadialCluster.ShowItem("powershell", duration)
HidePowerShellIcon(*)                   => RadialCluster.HideItem("powershell")
ShowCloseSessionIcon(duration := -1)  => RadialCluster.ShowItem("close_session", duration)
HideCloseSessionIcon(*)                 => RadialCluster.HideItem("close_session")
ShowBaiduNetdiskIcon(duration := -1)  => RadialCluster.ShowItem("baidunetdisk", duration)
HideBaiduNetdiskIcon(*)                 => RadialCluster.HideItem("baidunetdisk")
ShowKuboIcon(duration := -1)          => RadialCluster.ShowItem("kubo", duration)
HideKuboIcon(*)                         => RadialCluster.HideItem("kubo")
ShowWpsIcon(duration := -1)           => RadialCluster.ShowItem("wps", duration)
HideWpsIcon(*)                          => RadialCluster.HideItem("wps")
ShowWpsTingjiIcon(duration := -1)     => RadialCluster.ShowItem("wps_tingji", duration)
HideWpsTingjiIcon(*)                    => RadialCluster.HideItem("wps_tingji")
ShowAzIcon(duration := -1)            => RadialCluster.ShowItem("az", duration)
HideAzIcon(*)                           => RadialCluster.HideItem("az")
ShowNewsTechIcon(duration := -1)      => RadialCluster.ShowItem("news_tech", duration)
HideNewsTechIcon(*)                     => RadialCluster.HideItem("news_tech")
ShowCodePackIcon(duration := -1)      => RadialCluster.ShowItem("code_pack", duration)
HideCodePackIcon(*)                     => RadialCluster.HideItem("code_pack")
ShowPasteImageIcon(duration := -1)    => RadialCluster.ShowItem("paste_image", duration)
HidePasteImageIcon(*)                   => RadialCluster.HideItem("paste_image")
````

---

### 13. `Z-Lib\radialcluster\RcController.ahk`

* **文件名**：`RcController.ahk`
* **相对路径**：`Z-Lib\radialcluster\RcController.ahk`
* **绝对路径**：`C:\Users\raymond\Desktop\Hotkey-R\Z-Lib\radialcluster\RcController.ahk`
* **文件类型**：AutoHotkey 脚本 (`.ahk`)
* **代码行数**：254 行

````autohotkey
#Requires AutoHotkey v2.0
; ==============================================================================
; 文件: Z-Lib\radialcluster\RcController.ahk
; 说明: 悬浮窗单例初始化、全量/图片/单图标显隐控制与零重绘保活延时调度器
; ==============================================================================

class RcController {
    ; --- 静态单例初始化：预加载全部 PNG 位图并创建 WS_EX_LAYERED 分层矩形窗口 ---
    static Init(registerItemsFn := "") {
        if (RcState.isInitialized)
            return

        RcGdipRenderer.InitGdip()
        RcState.hideTimerFn := () => RcController.HideAll()

        ; +E0x80000 (WS_EX_LAYERED) 支持 UpdateLayeredWindow 32位逐像素 Alpha 混合
        RcState.gui := Gui("+AlwaysOnTop -Caption +ToolWindow -DPIScale +E0x80000", "RadialClusterCanvas")

        if (IsObject(registerItemsFn)) {
            registerItemsFn()
        } else {
            RadialCluster.RegisterAllItems()
        }

        for id, item in RcState.items {
            if (item.iconPath != "" && FileExist(item.iconPath)) {
                origW := 0, origH := 0
                item.pBitmap := RcGdipRenderer.LoadBitmapNoLock(item.iconPath, &origW, &origH)
                item.origW := origW
                item.origH := origH
            }
            RcGdipRenderer.CalcItemScaledSize(item, 1.0)
            item.visible := false
        }

        RcState.isInitialized := true
    }

    ; --- 延长当前所有可见悬浮图标的展示时间 (画布已可见时仅维持置顶与重置定时器，免重绘) ---
    static ExtendDisplay(durationMs := -1, forceRedraw := false) {
        global g_FloatingGuisActive
        if (!g_FloatingGuisActive || !RcState.gui)
            return
        if (durationMs < 0)
            durationMs := RcState.GetFullDisplayDuration()
        if (RcState.itemTimers.Count > 0)
            RcState.ClearItemTimers()

        if (!forceRedraw && RcState.canvasW > 0 && RcState.canvasH > 0 && DllCall("User32\IsWindowVisible", "Ptr", RcState.gui.Hwnd)) {
            ; HWND_TOPMOST (-1), SWP_NOSIZE (0x0001) | SWP_NOMOVE (0x0002) | SWP_NOACTIVATE (0x0010) = 0x0013
            DllCall("User32\SetWindowPos", "Ptr", RcState.gui.Hwnd, "Ptr", -1, "Int", 0, "Int", 0, "Int", 0, "Int", 0, "UInt", 0x0013)
        } else {
            RcGdipRenderer.DisplayCanvas()
        }
        RcState.ScheduleHide(durationMs)
    }

    ; --- 极速全量显示：若已固定则按 movePinned 决定是否将固定窗口位移至鼠标附近 ---
    static ShowAll(duration := -1, movePinned := true) {
        if (duration < 0)
            duration := RcState.GetFullDisplayDuration()

        if PinnedClusterManager.IsPinnedVisible() {
            this.HideAll()
            if (movePinned) {
                PinnedClusterManager.MoveToMouse()
            }
            return
        }

        this.Init()
        global g_FloatingGuisActive, g_IsPromptGuiVisible, g_PromptShowX, g_PromptShowY, g_AnchorX, g_AnchorY
        g_FloatingGuisActive := true
        RcState.isDragging   := false
        RcState.currentMode  := "full"
        RcState.ResetBlankClickState()
        RcState.ClearItemTimers()

        RcState.CaptureInvokeMousePos()
        SysUtils.CalcSafeAnchor()

        hasPendingOriginal := RcState.IsRecordOriginalPending()

        for id, item in RcState.items {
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

        RcGdipRenderer.DisplayCanvas()
        RcState.ScheduleHide(duration)
    }

    ; --- 图片/本地文件就绪模式（仅剪贴板被动变化时自动调用）：若已固定则按 movePinned 决定是否位移 ---
    static ShowImageMode(promptDuration := -1, geminiDuration := -1, lensDuration := -1, isPureFile := false, movePinned := true) {
        briefDur := RcState.GetBriefDisplayDuration()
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
        global g_FloatingGuisActive, g_IsPromptGuiVisible, g_PromptShowX, g_PromptShowY, g_AnchorX, g_AnchorY
        g_FloatingGuisActive := true
        RcState.isDragging   := false
        RcState.currentMode  := "image"
        RcState.ResetBlankClickState()
        RcState.ClearItemTimers()

        RcState.CaptureInvokeMousePos()
        SysUtils.CalcSafeAnchor()

        g_PromptShowX := g_AnchorX
        g_PromptShowY := g_AnchorY
        g_IsPromptGuiVisible := true

        for id, item in RcState.items {
            if (isPureFile) {
                isTarget := (id == "prompt" || id == "gemini" || id == "claude" || id == "openai" || id == "padlock")
            } else {
                isTarget := (id == "prompt" || id == "gemini" || id == "claude" || id == "openai" || id == "wechat" || id == "google_lens" || id == "snipaste_paste" || id == "paste_image" || id == "padlock")
            }
            item.visible := (isTarget && item.offY < 230)
        }

        RcGdipRenderer.DisplayCanvas()

        maxDur := Max(promptDuration, geminiDuration, lensDuration)
        RcState.ScheduleHide(maxDur)
    }

    ; --- 显示单个图标 (默认读取 CFG_RadialItemDisplayMs) ---
    static ShowItem(id, duration := -1) {
        if (duration < 0)
            duration := RcState.GetItemDisplayDuration()

        this.Init()
        if !RcState.items.Has(id)
            return

        global g_FloatingGuisActive, g_IsPromptGuiVisible, g_PromptShowX, g_PromptShowY, g_AnchorX, g_AnchorY
        wasActive := g_FloatingGuisActive
        g_FloatingGuisActive := true
        RcState.currentMode  := "item"
        RcState.ResetBlankClickState()

        if (!wasActive || !RcState.hasInvokePos) {
            RcState.CaptureInvokeMousePos()
        }

        SysUtils.CalcSafeAnchor()

        targetItem := RcState.items[id]
        if (id == "prompt") {
            g_PromptShowX := g_AnchorX
            g_PromptShowY := g_AnchorY
            g_IsPromptGuiVisible := true
        }
        targetItem.visible := true

        RcGdipRenderer.DisplayCanvas()

        if (RcState.itemTimers.Has(id) && RcState.itemTimers[id] != "") {
            SetTimer(RcState.itemTimers[id], 0)
        }
        if (duration > 0) {
            timerObj := () => RcController.HideItem(id)
            RcState.itemTimers[id] := timerObj
            SetTimer(timerObj, -duration)
        }
    }

    ; --- 隐藏单个图标 ---
    static HideItem(id) {
        global g_IsPromptGuiVisible
        if (id == "prompt")
            g_IsPromptGuiVisible := false

        if (RcState.itemTimers.Has(id)) {
            RcState.itemTimers.Delete(id)
        }

        if RcState.items.Has(id) {
            item := RcState.items[id]
            item.visible := false
        }

        hasAnyVisible := false
        for k, it in RcState.items {
            if (it.visible && it.offY < 230) {
                hasAnyVisible := true
                break
            }
        }
        if (!hasAnyVisible) {
            this.HideAll()
        } else {
            RcGdipRenderer.DisplayCanvas()
        }
    }

    ; --- 隐藏所有浮窗 ---
    static HideAll(*) {
        global g_FloatingGuisActive, g_IsPromptGuiVisible
        wasActive := g_FloatingGuisActive || g_IsPromptGuiVisible
        g_FloatingGuisActive := false
        g_IsPromptGuiVisible := false
        RcState.isDragging   := false
        RcState.currentMode  := "none"
        RcState.ResetBlankClickState()
        RcState.invokeMouseX := 0
        RcState.invokeMouseY := 0
        RcState.hasInvokePos := false
        RcState.canvasW      := 0
        RcState.canvasH      := 0

        if (!wasActive) {
            if (SysUtils.fallbackToastGui)
                SysUtils.HideFallbackToast()
            return
        }

        RcState.ClearItemTimers()
        if (RcState.hideTimerFn != "") {
            SetTimer(RcState.hideTimerFn, 0)
        }

        if (RcState.gui) {
            try RcState.gui.Hide()
        }
        for id, item in RcState.items {
            item.visible := false
        }
        SysUtils.HideFallbackToast()
        SetTimer(() => SysUtils.HideLoading(), -1)
    }
}
````

---

### 14. `Z-Lib\radialcluster\RcGdipRenderer.ahk`

* **文件名**：`RcGdipRenderer.ahk`
* **相对路径**：`Z-Lib\radialcluster\RcGdipRenderer.ahk`
* **绝对路径**：`C:\Users\raymond\Desktop\Hotkey-R\Z-Lib\radialcluster\RcGdipRenderer.ahk`
* **文件类型**：AutoHotkey 脚本 (`.ahk`)
* **代码行数**：330 行

````autohotkey
﻿#Requires AutoHotkey v2.0
; ==============================================================================
; 文件: Z-Lib\radialcluster\RcGdipRenderer.ahk
; 说明: GDI+ 运行时管理、无锁 PNG 位图加载、预缩放位图缓存与 32 位逐像素 Alpha 圆角画布渲染
; ==============================================================================

class RcGdipRenderer {
    static scaledCache := Map()

    ; --- 初始化 GDI+ 运行时 ---
    static InitGdip() {
        if (RcState.gdipToken != 0)
            return true

        RcState.gdipModule := DllCall("Kernel32\LoadLibraryW", "WStr", "gdiplus.dll", "Ptr")
        if (!RcState.gdipModule)
            return false

        si := Buffer(24, 0)
        NumPut("UInt", 1, si, 0)
        token := 0
        if (DllCall("gdiplus\GdiplusStartup", "UPtr*", &token, "Ptr", si, "Ptr", 0) != 0)
            return false

        RcState.gdipToken := token
        OnExit((*) => RcGdipRenderer.ShutdownGdip())
        return true
    }

    static ClearScaledCache() {
        for id, entry in this.scaledCache {
            if (entry.pBmp) {
                try DllCall("gdiplus\GdipDisposeImage", "Ptr", entry.pBmp)
            }
        }
        this.scaledCache := Map()
    }

    static ShutdownGdip() {
        this.ClearScaledCache()
        for id, item in RcState.items {
            if (item.pBitmap) {
                try DllCall("gdiplus\GdipDisposeImage", "Ptr", item.pBitmap)
                item.pBitmap := 0
            }
        }
        if (RcState.gdipToken != 0) {
            try DllCall("gdiplus\GdiplusShutdown", "UPtr", RcState.gdipToken)
            RcState.gdipToken := 0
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

    ; --- 按目标尺寸一次性预缩放缓存 (避免每次呼出面板都对 60+ 图标做 HighQualityBicubic) ---
    static GetScaledBitmap(id, item, iw, ih) {
        if (!item.pBitmap || iw <= 0 || ih <= 0)
            return 0

        if (item.origW == iw && item.origH == ih)
            return item.pBitmap

        if (this.scaledCache.Has(id)) {
            entry := this.scaledCache[id]
            if (entry.src == item.pBitmap && entry.w == iw && entry.h == ih && entry.pBmp)
                return entry.pBmp
            if (entry.pBmp) {
                try DllCall("gdiplus\GdipDisposeImage", "Ptr", entry.pBmp)
            }
            this.scaledCache.Delete(id)
        }

        pScaled := 0
        ; PixelFormat32bppARGB = 0x0026200A
        if (DllCall("gdiplus\GdipCreateBitmapFromScan0", "Int", iw, "Int", ih, "Int", 0, "Int", 0x0026200A, "Ptr", 0, "Ptr*", &pScaled) != 0 || !pScaled)
            return item.pBitmap

        pGfx := 0
        if (DllCall("gdiplus\GdipGetImageGraphicsContext", "Ptr", pScaled, "Ptr*", &pGfx) == 0 && pGfx) {
            DllCall("gdiplus\GdipSetSmoothingMode", "Ptr", pGfx, "Int", 4)      ; SmoothingModeAntiAlias
            DllCall("gdiplus\GdipSetInterpolationMode", "Ptr", pGfx, "Int", 7)  ; HighQualityBicubic (仅执行一次)
            DllCall("gdiplus\GdipSetPixelOffsetMode", "Ptr", pGfx, "Int", 2)    ; HighQuality
            DllCall("gdiplus\GdipGraphicsClear", "Ptr", pGfx, "UInt", 0x00000000)
            DllCall("gdiplus\GdipDrawImageRectI", "Ptr", pGfx, "Ptr", item.pBitmap, "Int", 0, "Int", 0, "Int", iw, "Int", ih)
            DllCall("gdiplus\GdipDeleteGraphics", "Ptr", pGfx)
            this.scaledCache[id] := { src: item.pBitmap, w: iw, h: ih, pBmp: pScaled }
            return pScaled
        }

        DllCall("gdiplus\GdipDisposeImage", "Ptr", pScaled)
        return item.pBitmap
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

    ; --- 32位 ARGB 分层画布：绘制 95% 透明灰四周圆角背景（无硬边框，边缘自然淡化）与预缩放缓存图标 ---
    static RenderCanvas() {
        global g_CurrentScale
        if (!RcState.gui || RcState.canvasW <= 0 || RcState.canvasH <= 0)
            return

        this.InitGdip()

        scale := (IsSet(g_CurrentScale) && g_CurrentScale > 0) ? g_CurrentScale : 1.0

        ; 计算 95% 透明灰色背景 ARGB (Alpha = 13 => 0x0D808080)
        transPct := Max(0, Min(100, RcState.BG_TRANSPARENCY_PERCENT))
        alphaVal := Round(255 * (100 - transPct) / 100.0)
        bgArgb   := ((alphaVal & 0xFF) << 24) | (RcState.BG_COLOR_RGB & 0xFFFFFF)
        cornerR  := RcState.BG_CORNER_RADIUS * scale

        hdcScreen := DllCall("User32\GetDC", "Ptr", 0, "Ptr")
        hdcMem    := DllCall("Gdi32\CreateCompatibleDC", "Ptr", hdcScreen, "Ptr")

        bi := Buffer(40, 0)
        NumPut("UInt",   40,               bi, 0)
        NumPut("Int",    RcState.canvasW,  bi, 4)
        NumPut("Int",   -RcState.canvasH,  bi, 8)  ; 负值表示自顶向下 DIB
        NumPut("UShort", 1,                bi, 12)
        NumPut("UShort", 32,               bi, 14) ; 32位 ARGB
        NumPut("UInt",   0,                bi, 16)

        pBits := 0
        hbm := DllCall("Gdi32\CreateDIBSection", "Ptr", hdcMem, "Ptr", bi, "UInt", 0, "Ptr*", &pBits, "Ptr", 0, "UInt", 0, "Ptr")
        obm := DllCall("Gdi32\SelectObject", "Ptr", hdcMem, "Ptr", hbm, "Ptr")

        pGraphics := 0
        DllCall("gdiplus\GdipCreateFromHDC", "Ptr", hdcMem, "Ptr*", &pGraphics)
        if (pGraphics) {
            DllCall("gdiplus\GdipSetSmoothingMode", "Ptr", pGraphics, "Int", 4)      ; SmoothingModeAntiAlias (圆角边缘)
            DllCall("gdiplus\GdipSetInterpolationMode", "Ptr", pGraphics, "Int", 3)  ; Bilinear (配合预缩放缓存大幅降耗时)
            DllCall("gdiplus\GdipSetPixelOffsetMode", "Ptr", pGraphics, "Int", 2)    ; HighQuality

            ; 1. 清空画布为完全透明，确保四周圆角外部区域自然穿透
            DllCall("gdiplus\GdipGraphicsClear", "Ptr", pGraphics, "UInt", 0x00000000)

            ; 2. 绘制 95% 透明灰四周圆角矩形底色（不描硬边，保持边缘柔和偏淡）
            pPath := this.CreateRoundedRectPath(0, 0, RcState.canvasW, RcState.canvasH, cornerR)
            if (pPath) {
                pBgBrush := 0
                DllCall("gdiplus\GdipCreateSolidFill", "UInt", bgArgb, "Ptr*", &pBgBrush)
                if (pBgBrush) {
                    DllCall("gdiplus\GdipFillPath", "Ptr", pGraphics, "Ptr", pBgBrush, "Ptr", pPath)
                    DllCall("gdiplus\GdipDeleteBrush", "Ptr", pBgBrush)
                }
                DllCall("gdiplus\GdipDeletePath", "Ptr", pPath)
            }

            ; 3. 在圆角背景之上绘制所有可见图标 (优先使用 1:1 预缩放缓存)
            for id, item in RcState.items {
                if (!item.visible || item.offY >= 230)
                    continue

                iw := (item.customW > 0) ? item.customW : Round(44 * scale)
                ih := (item.customH > 0) ? item.customH : Round(44 * scale)

                if (item.pBitmap) {
                    pDrawBmp := this.GetScaledBitmap(id, item, iw, ih)
                    if (pDrawBmp) {
                        DllCall("gdiplus\GdipDrawImageRectI", "Ptr", pGraphics, "Ptr", pDrawBmp, "Int", item.relX, "Int", item.relY, "Int", iw, "Int", ih)
                    }
                } else if (item.fallbackText != "") {
                    this.DrawFallbackLabel(pGraphics, item.fallbackText, item.relX, item.relY, iw, ih, scale)
                }
            }

            DllCall("gdiplus\GdipDeleteGraphics", "Ptr", pGraphics)
        }

        ptDst := Buffer(8, 0)
        NumPut("Int", RcState.canvasX, ptDst, 0)
        NumPut("Int", RcState.canvasY, ptDst, 4)

        szWnd := Buffer(8, 0)
        NumPut("Int", RcState.canvasW, szWnd, 0)
        NumPut("Int", RcState.canvasH, szWnd, 4)

        ptSrc := Buffer(8, 0)

        blend := Buffer(4, 0)
        NumPut("UChar", 0,   blend, 0) ; AC_SRC_OVER
        NumPut("UChar", 0,   blend, 1)
        NumPut("UChar", 255, blend, 2) ; SourceConstantAlpha = 255 (启用逐像素 Alpha)
        NumPut("UChar", 1,   blend, 3) ; AC_SRC_ALPHA

        ; ULW_ALPHA = 0x00000002
        DllCall("User32\UpdateLayeredWindow"
            , "Ptr",  RcState.gui.Hwnd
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
        RcLayout.UpdateLayout()
        if (RcState.canvasW <= 0 || RcState.canvasH <= 0)
            return

        this.RenderCanvas()
        RcState.gui.Show("x" RcState.canvasX " y" RcState.canvasY " w" RcState.canvasW " h" RcState.canvasH " NoActivate")
        try WinSetAlwaysOnTop(1, RcState.gui)
        DllCall("User32\SetWindowPos", "Ptr", RcState.gui.Hwnd, "Ptr", -1, "Int", RcState.canvasX, "Int", RcState.canvasY, "Int", RcState.canvasW, "Int", RcState.canvasH, "UInt", 0x0010)
    }
}

````

---

### 15. `Z-Lib\radialcluster\RcHotkeys.ahk`

* **文件名**：`RcHotkeys.ahk`
* **相对路径**：`Z-Lib\radialcluster\RcHotkeys.ahk`
* **绝对路径**：`C:\Users\raymond\Desktop\Hotkey-R\Z-Lib\radialcluster\RcHotkeys.ahk`
* **文件类型**：AutoHotkey 脚本 (`.ahk`)
* **代码行数**：50 行

````autohotkey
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
````

---

### 16. `Z-Lib\radialcluster\RcInteraction.ahk`

* **文件名**：`RcInteraction.ahk`
* **相对路径**：`Z-Lib\radialcluster\RcInteraction.ahk`
* **绝对路径**：`C:\Users\raymond\Desktop\Hotkey-R\Z-Lib\radialcluster\RcInteraction.ahk`
* **文件类型**：AutoHotkey 脚本 (`.ahk`)
* **代码行数**：210 行

````autohotkey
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
````

---

### 17. `Z-Lib\radialcluster\RcItem.ahk`

* **文件名**：`RcItem.ahk`
* **相对路径**：`Z-Lib\radialcluster\RcItem.ahk`
* **绝对路径**：`C:\Users\raymond\Desktop\Hotkey-R\Z-Lib\radialcluster\RcItem.ahk`
* **文件类型**：AutoHotkey 脚本 (`.ahk`)
* **代码行数**：50 行

````autohotkey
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
````

---

### 18. `Z-Lib\radialcluster\RcLayout.ahk`

* **文件名**：`RcLayout.ahk`
* **相对路径**：`Z-Lib\radialcluster\RcLayout.ahk`
* **绝对路径**：`C:\Users\raymond\Desktop\Hotkey-R\Z-Lib\radialcluster\RcLayout.ahk`
* **文件类型**：AutoHotkey 脚本 (`.ahk`)
* **代码行数**：78 行

````autohotkey
#Requires AutoHotkey v2.0
; ==============================================================================
; 文件: Z-Lib\radialcluster\RcLayout.ahk
; 说明: 动态计算可见图标紧贴外接矩形、屏幕工作区防溢出裁剪与相对坐标核算
; ==============================================================================

class RcLayout {
    ; --- 动态计算所有可见图标的紧贴外接矩形，四周留出 10px 边距 ---
    static UpdateLayout() {
        global g_AnchorX, g_AnchorY, g_CurrentScale
        global g_MonLeft, g_MonTop, g_MonRight, g_MonBottom

        scale := (IsSet(g_CurrentScale) && g_CurrentScale > 0) ? g_CurrentScale : 1.0
        pad   := Round(RcState.BG_PADDING * scale)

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
````

---

### 19. `Z-Lib\radialcluster\RcState.ahk`

* **文件名**：`RcState.ahk`
* **相对路径**：`Z-Lib\radialcluster\RcState.ahk`
* **绝对路径**：`C:\Users\raymond\Desktop\Hotkey-R\Z-Lib\radialcluster\RcState.ahk`
* **文件类型**：AutoHotkey 脚本 (`.ahk`)
* **代码行数**：153 行

````autohotkey
#Requires AutoHotkey v2.0
; ==============================================================================
; 文件: Z-Lib\radialcluster\RcState.ahk
; 说明: RadialCluster 样式/时长常量、共享运行时状态、定时器与原句标记时效检查
; ==============================================================================

class RcState {
    ; --- 圆角背景窗口样式与默认时长配置 (优先读取 Settings.ahk 中的 CFG_Radial* 全局配置) ---
    static BG_TRANSPARENCY_PERCENT := 95        ; 95% 透明 (Alpha = 13，边缘自然柔和偏淡)
    static BG_COLOR_RGB            := 0x808080  ; 纯灰背景 (RRGGBB)
    static BG_PADDING              := 10        ; 圆角面板相对最外侧图标保留的边缘距离 (px)
    static BG_CORNER_RADIUS        := 16        ; 四周圆角半径 (逻辑 px，随 DPI 缩放)
    static FULL_DISPLAY_DURATION   := 5500      ; 全量呼出 / 拖拽松手 / 短击空白处统一重置周期默认值 (ms)
    static BRIEF_DISPLAY_DURATION  := 4000      ; 划词 / 图片模式展示时长默认值 (ms)
    static ITEM_DISPLAY_DURATION   := 3500      ; 单个图标展示时长默认值 (ms)
    static CLOSE_SESSION_DURATION  := 3000      ; close-session.png 专属保活延时默认值 (ms)
    static BLANK_DBLCLICK_MAX_MS   := 450       ; 空白处快速双击最大时间间隔 (ms)
    static BLANK_DBLCLICK_MAX_DIST := 10        ; 空白处快速双击允许的最大位移 (逻辑 px，随 DPI 缩放)

    ; --- 运行时共享状态 ---
    static gui                := ""
    static items              := Map()
    static isInitialized      := false
    static isDragging         := false
    static currentMode        := "none"         ; "none" | "image" | "full" | "item"
    static gdipModule         := 0
    static gdipToken          := 0
    static canvasW            := 0
    static canvasH            := 0
    static originX            := 0
    static originY            := 0
    static canvasX            := 0
    static canvasY            := 0
    static hideTimerFn        := ""
    static itemTimers         := Map()
    static lastBlankClickTime := 0
    static lastBlankClickX    := 0
    static lastBlankClickY    := 0
    static invokeMouseX       := 0
    static invokeMouseY       := 0
    static hasInvokePos       := false
    static lastInvokeMouseX   := 0
    static lastInvokeMouseY   := 0
    static lastInvokeTick     := 0
    static hasLastInvokePos   := false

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

    static GetCloseSessionDuration() {
        global CFG_CloseSessionDisplayMs
        return (IsSet(CFG_CloseSessionDisplayMs) && CFG_CloseSessionDisplayMs > 0) ? CFG_CloseSessionDisplayMs : this.CLOSE_SESSION_DURATION
    }

    static GetKeepAliveDuration(id) {
        if (id == "close_session")
            return this.GetCloseSessionDuration()
        return this.GetFullDisplayDuration()
    }

    ; --- 判断点击后是否需要保留所有图标并延长展示周期 ---
    static IsKeepAliveItem(id) {
        static keepAliveMap := Map(
            "copy", true,
            "paste", true,
            "backspace", true,
            "undo", true,
            "close_session", true
        )
        return keepAliveMap.Has(id)
    }

    static CaptureInvokeMousePos() {
        oldCoord := A_CoordModeMouse
        CoordMode("Mouse", "Screen")
        MouseGetPos(&mX, &mY)
        CoordMode("Mouse", oldCoord)
        this.invokeMouseX     := mX
        this.invokeMouseY     := mY
        this.hasInvokePos     := true
        this.lastInvokeMouseX := mX
        this.lastInvokeMouseY := mY
        this.lastInvokeTick   := A_TickCount
        this.hasLastInvokePos := true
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
                this.hideTimerFn := () => RcController.HideAll()
            }
            SetTimer(this.hideTimerFn, -durationMs)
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
````

---

### 20. `Z-Modules\ClipboardWatcher.ahk`

* **文件名**：`ClipboardWatcher.ahk`
* **相对路径**：`Z-Modules\ClipboardWatcher.ahk`
* **绝对路径**：`C:\Users\raymond\Desktop\Hotkey-R\Z-Modules\ClipboardWatcher.ahk`
* **文件类型**：AutoHotkey 脚本 (`.ahk`)
* **代码行数**：526 行

````autohotkey
﻿#Requires AutoHotkey v2.0
; ==============================================================================
; 文件: Z-Modules\ClipboardWatcher.ahk
; 说明: 剪贴板变化监听引擎与鼠标划词拖拽智能几何感知 (防重入互斥、专业软件白名单与大图跳过版)
; ==============================================================================

class ClipboardWatcher {
    static suppressAutoImageUntil := 0
    static isCopying              := false
    static copyLockTick           := 0

    ; 拖拽画布/手写/专业工具期间跳过被动划词 ^c，避免抢剪贴板或阻塞鼠标低级钩子
    static DRAG_IGNORE_PROCS := Map(
        "snippingtool.exe", true,
        "snippingtoolapp.exe", true,
        "snipaste.exe", true,
        "pixpin.exe", true,
        "inkscape.exe", true,
        "stm32cubeide.exe", true,
        "stm32cubemx.exe", true,
        "stm32cubeprogrammer.exe", true,
        "stm32cubeprg.exe", true,
        "stlink-server.exe", true,
        "uv4.exe", true,
        "jlink.exe", true,
        "jlinkguiserver.exe", true,
        "jlinkarm.exe", true,
        "lceda-pro.exe", true,
        "lceda.exe", true,
        "easyeda-pro.exe", true,
        "easyeda.exe", true,
        "kicad.exe", true,
        "pcbnew.exe", true,
        "eeschema.exe", true,
        "altium.exe", true,
        "x2.exe", true,
        "pads.exe", true,
        "allegro.exe", true,
        "orcad.exe", true,
        "proteus.exe", true,
        "xournalpp.exe", true,
        "xournalpp-wrapper.exe", true,
        "wacom_tabletuser.exe", true,
        "wacomcenter.exe", true,
        "wacom_desktopcenter.exe", true,
        "wintab.exe", true,
        "wps.exe", true,
        "et.exe", true,
        "wpp.exe", true,
        "promecefpluginhost.exe", true,
        "baidunetdisk.exe", true,
        "baidunetdiskhost.exe", true,
        "baidunetdiskunite.exe", true,
        "wetype_server.exe", true,
        "wetype_update.exe", true
    )

    static IsDragIgnoredWindow(hwnd := 0) {
        if (!hwnd)
            return false
        proc := ""
        try proc := StrLower(WinGetProcessName("ahk_id " . hwnd))
        if (proc == "")
            return false
        return this.DRAG_IGNORE_PROCS.Has(proc)
    }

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

    ; --- 判断当前是否处于侧键/Esc/方向键/修饰键组合状态（避免划词监听器抢占或注入 ^c） ---
    static IsComboModifierHeld() {
        return GetKeyState("AppsKey", "P")
            || GetKeyState("Home", "P")
            || GetKeyState("Esc", "P")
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
    static RestorePriorClipboard(oldClip, maxAttempts := 6, delayMs := 35) {
        global g_IsImageReady, g_IsTextReady, g_SavedImageClip, g_LastImageCopyTime, g_LastCopiedText
        this.SuppressAutoImage(1000)
        if !IsObject(oldClip)
            return
        SysUtils.SafeSetClipboard(oldClip, maxAttempts, delayMs)
        isPureFile := false
        if (this.DetectClipboardMedia(&isPureFile)) {
            g_IsImageReady      := true
            g_IsTextReady       := isPureFile
            g_SavedImageClip    := SysUtils.SafeGetClipboardAll(maxAttempts, delayMs)
            g_LastImageCopyTime := A_TickCount
            g_LastCopiedText    := isPureFile ? Trim(SysUtils.SafeGetClipboard(maxAttempts, delayMs), " `t`r`n") : ""
        } else {
            restoredTrimmed := Trim(SysUtils.SafeGetClipboard(maxAttempts, delayMs), " `t`r`n")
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

    ; 侧键 / Esc / 方向键 / 修饰键组合期间不记录普通划词起点，避免污染状态或误判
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
    || ClipboardWatcher.IsDragIgnoredWindow(startWin)
    || ClipboardWatcher.IsDragIgnoredWindow(WinExist("A")) {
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

    if (!startWin || startWin != endWin || ClipboardWatcher.IsDragIgnoredWindow(endWin))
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
        ; 剪贴板当前含位图或文件列表时跳过被动划词，避免在鼠标钩子线程搬运大体积数据 (F1 / 长按右键仍可主动复制)
        if (DllCall("IsClipboardFormatAvailable", "UInt", 2)
         || DllCall("IsClipboardFormatAvailable", "UInt", 8)
         || DllCall("IsClipboardFormatAvailable", "UInt", 17)
         || DllCall("IsClipboardFormatAvailable", "UInt", 15)) {
            return
        }

        isBusy := false
        Loop 2 {
            Sleep(20)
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
            priorText := SysUtils.SafeGetClipboard(2, 15)

            g_LastActiveTargetWin := endWin
            g_PriorClipboardText  := priorText
            g_PriorClipboardAll   := SysUtils.SafeGetClipboardAll(2, 15)
            oldClip := g_PriorClipboardAll
            ClipboardWatcher.SuppressAutoImage(1000)
            SysUtils.SafeSetClipboard("", 2, 15)

            if (isTerminal && (WinActive("ahk_exe WindowsTerminal.exe") || WinActive("ahk_exe wt.exe") || WinActive("ahk_class CASCADIA_HOSTING_WINDOW_CLASS"))) {
                Send("^+c")
            } else {
                Send("^c")
            }

            if ClipWait(0.08, 1) {
                if DllCall("IsClipboardFormatAvailable", "UInt", 15)
                || DllCall("IsClipboardFormatAvailable", "UInt", 2)
                || DllCall("IsClipboardFormatAvailable", "UInt", 8)
                || DllCall("IsClipboardFormatAvailable", "UInt", 17) {
                    ClipboardWatcher.RestorePriorClipboard(oldClip, 2, 15)
                    return
                }

                clipContent := SysUtils.SafeGetClipboard(2, 15)
                trimmedText := Trim(clipContent, " `t`r`n")
                if (trimmedText == "") {
                    ClipboardWatcher.RestorePriorClipboard(oldClip, 2, 15)
                    return
                }

                if (deltaY < 25 && (InStr(clipContent, "`n") || InStr(clipContent, "`r"))) {
                    ClipboardWatcher.RestorePriorClipboard(oldClip, 2, 15)
                    return
                }

                if (trimmedText != priorText) {
                    g_LastCopiedText := trimmedText
                    g_IsTextReady    := true
                    ; 固定状态下划词复制仅更新剪贴板文本，不移动固定面板位置 (读取 CFG_RadialBriefDisplayMs)
                    RadialCluster.ShowAll(RadialCluster.GetBriefDisplayDuration(), false)
                } else {
                    ClipboardWatcher.RestorePriorClipboard(oldClip, 2, 15)
                }
            } else {
                ClipboardWatcher.RestorePriorClipboard(oldClip, 2, 15)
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

### 21. `Z-Modules\ExternalTools.ahk`

* **文件名**：`ExternalTools.ahk`
* **相对路径**：`Z-Modules\ExternalTools.ahk`
* **绝对路径**：`C:\Users\raymond\Desktop\Hotkey-R\Z-Modules\ExternalTools.ahk`
* **文件类型**：AutoHotkey 脚本 (`.ahk`)
* **代码行数**：14 行

````autohotkey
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
````

---

### 22. `Z-Modules\FastEscCloseMonitorWindows.ahk`

* **文件名**：`FastEscCloseMonitorWindows.ahk`
* **相对路径**：`Z-Modules\FastEscCloseMonitorWindows.ahk`
* **绝对路径**：`C:\Users\raymond\Desktop\Hotkey-R\Z-Modules\FastEscCloseMonitorWindows.ahk`
* **文件类型**：AutoHotkey 脚本 (`.ahk`)
* **代码行数**：269 行

````autohotkey
#Requires AutoHotkey v2.0
; ==============================================================================
; Hotkey-R - Fast Esc 10x Monitor Window Terminator (多屏精准隔离修复版)
;
; 修复说明：
;   1. 彻底解决跨屏同进程多窗口 (如 Chrome/VS Code) 被 ProcessClose 连坐误杀的 Bug。
;   2. 采用 Win32 MonitorFromWindow / MonitorFromRect 原生句柄比对，杜绝坐标计算漂移。
;   3. 对单屏独占进程保持瞬断强杀特性；对跨屏共用进程仅精准 WinClose 目标屏幕窗口。
;   4. 导出 OnEscTapRelease()，被 Hotkey-R.ahk 引入时交由 Hotkeys.ahk 统一管理 *Esc Up，
;      避免与“长按 Esc + 左键关闭标签页”产生热键冲突或误计数，独立运行时保持原样。
; ==============================================================================

#SingleInstance Force

; --- 核心参数配置 ---
global ESC_TRIGGER_COUNT   := 10      ; 触发所需的连续敲击次数
global ESC_TAP_TIMEOUT_MS  := 350     ; 单次敲击允许的最大间隔超时 (毫秒)
global HUD_DURATION_MS     := 1500    ; 悬浮提示窗停留时间 (毫秒)
global g_FastEscStandalone := (A_ScriptFullPath == A_LineFile)

; --- 内部计数状态 ---
global g_EscTapCount := 0

; ==============================================================================
; 1. Esc 连击检测引擎 (物理弹起驱动 + 长按连发免疫 + 兼容 Hotkeys 统一调度)
; ==============================================================================
#HotIf g_FastEscStandalone
~*Esc up::OnEscTapRelease()
#HotIf

OnEscTapRelease() {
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
    SetTimer(ResetEscTapCount, 0)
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

### 23. `Z-Modules\Hotkeys.ahk`

* **文件名**：`Hotkeys.ahk`
* **相对路径**：`Z-Modules\Hotkeys.ahk`
* **绝对路径**：`C:\Users\raymond\Desktop\Hotkey-R\Z-Modules\Hotkeys.ahk`
* **文件类型**：AutoHotkey 脚本 (`.ahk`)
* **代码行数**：17 行

````autohotkey
﻿#Requires AutoHotkey v2.0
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
````

---

### 24. `Z-Modules\LauncherManager.ahk`

* **文件名**：`LauncherManager.ahk`
* **相对路径**：`Z-Modules\LauncherManager.ahk`
* **绝对路径**：`C:\Users\raymond\Desktop\Hotkey-R\Z-Modules\LauncherManager.ahk`
* **文件类型**：AutoHotkey 脚本 (`.ahk`)
* **代码行数**：192 行

`````autohotkey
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
`````

---

### 25. `Z-Modules\NewsManager.ahk`

* **文件名**：`NewsManager.ahk`
* **相对路径**：`Z-Modules\NewsManager.ahk`
* **绝对路径**：`C:\Users\raymond\Desktop\Hotkey-R\Z-Modules\NewsManager.ahk`
* **文件类型**：AutoHotkey 脚本 (`.ahk`)
* **代码行数**：401 行

````autohotkey
#Requires AutoHotkey v2.0
; ==============================================================================
; 文件: Z-Modules\NewsManager.ahk
; 说明: 新闻网站集合管理器 AHK 桥接引擎 (端口 127.0.0.1:15061)
;       - 左键图标：优先请求本地 HTTP /open，服务未就绪时直接解析 sites.json 用普通网页窗口批量打开
;       - 右键图标：呼出独立新闻管理面板并定位到对应分类文件夹
;       - 启动时以 --background 非阻塞预热，配合 30s 冷却防重复拉起
; ==============================================================================

class NewsManager {
    static lastServerLaunchTick := 0
    static serverLaunchCooldown := 30000
    static isOpening            := false

    static GetPort() {
        global PORT_NewsManager
        return IsSet(PORT_NewsManager) ? PORT_NewsManager : "15061"
    }

    static GetNewsDir() {
        global PATH_NewsDir
        return (IsSet(PATH_NewsDir) && PATH_NewsDir != "") ? PATH_NewsDir : (A_ScriptDir "\Z-Modules\news")
    }

    static GetConfigFile() {
        global PATH_NewsConfig
        return (IsSet(PATH_NewsConfig) && PATH_NewsConfig != "") ? PATH_NewsConfig : (this.GetNewsDir() "\news_config.json")
    }

    static GetServerScript() {
        global APP_NewsManagerPy
        return (IsSet(APP_NewsManagerPy) && APP_NewsManagerPy != "") ? APP_NewsManagerPy : (this.GetNewsDir() "\news_manager.py")
    }

    static NormalizeCategoryId(catId := "tech") {
        cid := StrLower(Trim(String(catId), " `t`r`n"))
        if (cid != "" && RegExMatch(cid, "^[a-z0-9][a-z0-9_-]*$"))
            return cid
        return ""
    }

    ; --- 呼出新闻管理面板 (可指定默认选中的分类或直接展开 setting 面板) ---
    static Show(catId := "", openSetting := false) {
        global PATH_NewsManagerVbs
        RadialCluster.HideAll()

        cid := (catId != "") ? this.NormalizeCategoryId(catId) : ""
        port := this.GetPort()

        oldCoord := A_CoordModeMouse
        CoordMode("Mouse", "Screen")
        MouseGetPos(&mX, &mY)
        CoordMode("Mouse", oldCoord)

        endpoint := openSetting ? "/setting" : "/show"
        payload := '{"category": "' . HttpHelper.EscapeJson(cid) . '", "x": ' . mX . ', "y": ' . mY . '}'

        DllCall("User32\AllowSetForegroundWindow", "Int", -1)
        res := HttpHelper.PostJson("http://127.0.0.1:" . port . endpoint, payload, false, 200)
        if (res != "" && InStr(res, "OK"))
            return true

        if this.EnsureServerRunning(true) {
            res2 := HttpHelper.PostJson("http://127.0.0.1:" . port . endpoint, payload, false, 450)
            if (res2 != "" && InStr(res2, "OK"))
                return true
        }

        ; 最终兜底：直接通过 VBS 或 pythonw 拉起前台面板
        serverScript := this.GetServerScript()
        SplitPath(serverScript, , &workDir)
        argStr := openSetting ? "--setting" : "--show"
        if (cid != "")
            argStr .= ' --category "' . cid . '"'

        vbsPath := (IsSet(PATH_NewsManagerVbs) && PATH_NewsManagerVbs != "")
            ? PATH_NewsManagerVbs
            : (this.GetNewsDir() "\run_news_manager.vbs")
        if FileExist(vbsPath) {
            try {
                Run('wscript.exe "' . vbsPath . '" ' . argStr, workDir)
                return true
            }
        }

        if FileExist(serverScript) {
            pywExe := SysUtils.ResolveValidPythonw(workDir)
            try {
                Run('"' . pywExe . '" "' . serverScript . '" ' . argStr, workDir, "Hide")
                return true
            }
        }

        SysUtils.ShowTip("⚠️ 新闻管理面板服务未响应 (端口 " . port . ")", -2000)
        return false
    }

    ; --- 用普通浏览器窗口打开指定分类下全部已启用的新闻网站 ---
    static OpenCategory(catId := "tech") {
        RadialCluster.HideAll()

        if (this.isOpening)
            return

        cid := this.NormalizeCategoryId(catId)
        if (cid == "")
            cid := "tech"

        this.isOpening := true
        try {
            port := this.GetPort()
            payload := '{"category": "' . HttpHelper.EscapeJson(cid) . '"}'
            res := HttpHelper.PostJson("http://127.0.0.1:" . port . "/open", payload, false, 200)
            if (res != "" && InStr(res, "OK"))
                return

            ; 服务未就绪时由 AHK 直接解析 sites.json 秒开，并异步预热后台服务
            this.OpenCategoryDirect(cid)
            SetTimer(() => NewsManager.EnsureServerRunning(false), -50)
        } finally {
            this.isOpening := false
        }
    }

    ; --- 直接读取 Z-Modules\news\<catId>\sites.json 并在普通网页窗口批量打开 ---
    static OpenCategoryDirect(catId := "tech") {
        sitesFile := this.GetNewsDir() "\" catId "\sites.json"
        if !FileExist(sitesFile) {
            SysUtils.ShowTip("⚠️ 未找到新闻分类配置：`n" . sitesFile, 2200)
            return false
        }

        content := ""
        try content := FileRead(sitesFile, "UTF-8")
        if (Trim(content, " `t`r`n") == "") {
            SysUtils.ShowTip("⚠️ 新闻分类配置为空：" . catId, 2000)
            return false
        }

        defaultBrowser := this.LoadDefaultBrowser()
        parsed := this.ParseSitesJson(content, catId, defaultBrowser)
        if (parsed.urls.Length == 0) {
            SysUtils.ShowTip("⚠️ 分类 [" . parsed.name . "] 下没有已启用的有效网站", 2000)
            return false
        }

        browserExe := this.ResolveBrowserExe(parsed.browser)
        if (browserExe == "") {
            SysUtils.ShowTip("❌ 未在系统中找到可用的 Chrome / Edge / Firefox 浏览器", 2200)
            return false
        }

        urlArgs := ""
        for u in parsed.urls {
            safeUrl := StrReplace(u, '"', "%22")
            urlArgs .= ' "' . safeUrl . '"'
        }

        newWinFlag := InStr(StrLower(browserExe), "firefox.exe") ? "-new-window" : "--new-window"
        try {
            Run('"' . browserExe . '" ' . newWinFlag . urlArgs)
            SysUtils.ShowTip("📰 已在普通网页窗口打开 [" . parsed.name . "] 的 " . parsed.urls.Length . " 个网站", 1800)
            return true
        } catch as err {
            SysUtils.ShowTip("❌ 打开新闻网站失败：" . err.Message, 2200)
            return false
        }
    }

    static LoadDefaultBrowser() {
        cfgFile := this.GetConfigFile()
        if !FileExist(cfgFile)
            return "chrome"

        content := ""
        try content := FileRead(cfgFile, "UTF-8")
        if (content == "")
            return "chrome"

        if RegExMatch(content, 'i)"default_browser"\s*:\s*"(chrome|edge|firefox)"', &m)
            return StrLower(m[1])
        return "chrome"
    }

    static ParseSitesJson(content, fallbackName := "tech", defaultBrowser := "chrome") {
        res := { name: fallbackName, browser: defaultBrowser, urls: [] }

        ; 1. 优先使用 Windows htmlfile COM 原生 JSON.parse
        try {
            html := ComObject("htmlfile")
            html.write("<meta http-equiv='X-UA-Compatible' content='IE=edge'>")
            jsObj := html.parentWindow.JSON.parse(content)

            try {
                rawName := jsObj.name
                if (Type(rawName) == "String" && Trim(rawName) != "")
                    res.name := Trim(rawName)
            }
            try {
                rawBrowser := jsObj.browser
                if (Type(rawBrowser) == "String" && RegExMatch(Trim(rawBrowser), "i)^(chrome|edge|firefox)$"))
                    res.browser := StrLower(Trim(rawBrowser))
            }

            jsSites := jsObj
            try {
                if IsObject(jsObj.sites)
                    jsSites := jsObj.sites
            }

            len := 0
            try len := Integer(jsSites.length)
            Loop len {
                item := jsSites[A_Index - 1]
                isEnabled := true
                try {
                    rawEn := item.enabled
                    if (rawEn != "")
                        isEnabled := rawEn ? true : false
                }
                if (!isEnabled)
                    continue

                rawUrl := ""
                try rawUrl := item.url
                if (Type(rawUrl) != "String")
                    continue
                cleanUrl := this.SanitizeUrl(rawUrl)
                if (cleanUrl != "")
                    res.urls.Push(cleanUrl)
            }
            return res
        }

        ; 2. 兜底回退：正则容错解析
        return this.ParseSitesJsonFallback(content, fallbackName, defaultBrowser)
    }

    static ParseSitesJsonFallback(content, fallbackName := "tech", defaultBrowser := "chrome") {
        res := { name: fallbackName, browser: defaultBrowser, urls: [] }

        sitesPos := InStr(content, '"sites"')
        headPart := (sitesPos > 1) ? SubStr(content, 1, sitesPos - 1) : content
        if RegExMatch(headPart, '"name"\s*:\s*"([^"]+)"', &mName)
            res.name := this.UnescapeJsonStr(mName[1])
        if RegExMatch(headPart, 'i)"browser"\s*:\s*"(chrome|edge|firefox)"', &mBr)
            res.browser := StrLower(mBr[1])

        pos := 1
        while RegExMatch(content, 's)\{([^{}]+)\}', &blockMatch, pos) {
            block := blockMatch[1]
            pos := blockMatch.Pos + blockMatch.Len

            if !RegExMatch(block, '"url"\s*:\s*"([^"]+)"', &mUrl)
                continue

            isEnabled := true
            if RegExMatch(block, 'i)"enabled"\s*:\s*(true|false)', &mEn)
                isEnabled := (StrLower(mEn[1]) == "true")
            if (!isEnabled)
                continue

            cleanUrl := this.SanitizeUrl(this.UnescapeJsonStr(mUrl[1]))
            if (cleanUrl != "")
                res.urls.Push(cleanUrl)
        }
        return res
    }

    static SanitizeUrl(rawUrl) {
        u := Trim(RegExReplace(String(rawUrl), "[\r\n\t]+", ""), " ")
        if (u == "")
            return ""
        if (SubStr(u, 1, 2) == "//")
            u := "https:" . u
        else if !InStr(u, "://")
            u := "https://" . u
        u := StrReplace(StrReplace(u, " ", "%20"), '"', "%22")
        if !RegExMatch(u, "i)^https?://")
            return ""
        return u
    }

    static UnescapeJsonStr(str) {
        str := StrReplace(str, "\/", "/")
        str := StrReplace(str, '\"', '"')
        str := StrReplace(str, "\\", "\")
        return str
    }

    static ResolveBrowserExe(browserPref := "chrome") {
        global PATH_Chrome, PATH_Edge, PATH_Firefox

        pref := StrLower(Trim(String(browserPref)))
        if (pref != "edge" && pref != "firefox")
            pref := "chrome"

        order := [pref]
        for b in ["chrome", "edge", "firefox"] {
            if (b != pref)
                order.Push(b)
        }

        for b in order {
            switch b {
                case "chrome":
                    if (IsSet(PATH_Chrome) && PATH_Chrome != "" && FileExist(PATH_Chrome))
                        return PATH_Chrome
                    for p in [
                        EnvGet("LOCALAPPDATA") "\Google\Chrome\Application\chrome.exe",
                        A_ProgramFiles "\Google\Chrome\Application\chrome.exe",
                        EnvGet("ProgramFiles(x86)") "\Google\Chrome\Application\chrome.exe"
                    ] {
                        if (p != "" && FileExist(p))
                            return p
                    }
                case "edge":
                    if (IsSet(PATH_Edge) && PATH_Edge != "" && FileExist(PATH_Edge))
                        return PATH_Edge
                    for p in [
                        EnvGet("ProgramFiles(x86)") "\Microsoft\Edge\Application\msedge.exe",
                        A_ProgramFiles "\Microsoft\Edge\Application\msedge.exe",
                        EnvGet("LOCALAPPDATA") "\Microsoft\Edge\Application\msedge.exe"
                    ] {
                        if (p != "" && FileExist(p))
                            return p
                    }
                case "firefox":
                    if (IsSet(PATH_Firefox) && PATH_Firefox != "" && FileExist(PATH_Firefox))
                        return PATH_Firefox
                    for p in [
                        A_ProgramFiles "\Mozilla Firefox\firefox.exe",
                        EnvGet("ProgramFiles(x86)") "\Mozilla Firefox\firefox.exe",
                        EnvGet("LOCALAPPDATA") "\Mozilla Firefox\firefox.exe"
                    ] {
                        if (p != "" && FileExist(p))
                            return p
                    }
            }
        }
        return ""
    }

    ; --- 确保本地 Python 新闻管理服务后台运行 (127.0.0.1:15061，30s 冷却 + 非阻塞可选) ---
    static EnsureServerRunning(waitReady := true) {
        port := this.GetPort()

        try {
            http := ComObject("WinHttp.WinHttpRequest.5.1")
            http.Open("GET", "http://127.0.0.1:" . port . "/ping", false)
            http.SetTimeouts(80, 80, 80, 120)
            http.Send()
            if (http.Status == 200) {
                this.lastServerLaunchTick := 0
                return true
            }
        }

        if (this.lastServerLaunchTick > 0 && (A_TickCount - this.lastServerLaunchTick < this.serverLaunchCooldown))
            return false

        serverScript := this.GetServerScript()
        if !FileExist(serverScript)
            return false

        this.lastServerLaunchTick := A_TickCount
        SplitPath(serverScript, , &workDir)
        pywExe := SysUtils.ResolveValidPythonw(workDir)

        try {
            Run('"' . pywExe . '" "' . serverScript . '" --background', workDir, "Hide")
            if (!waitReady)
                return false

            Loop 20 {
                Sleep(100)
                try {
                    http := ComObject("WinHttp.WinHttpRequest.5.1")
                    http.Open("GET", "http://127.0.0.1:" . port . "/ping", false)
                    http.SetTimeouts(80, 80, 80, 120)
                    http.Send()
                    if (http.Status == 200) {
                        this.lastServerLaunchTick := 0
                        return true
                    }
                }
            }
        } catch {
            return false
        }
        return false
    }
}

; --- 全局回调别名 (供 RadialCluster 悬浮图标与后续新分类复用) ---
TriggerNewsTech(*)             => NewsManager.OpenCategory("tech")
TriggerNewsTechManage(*)       => NewsManager.Show("tech")
TriggerNewsCategory(catId)     => NewsManager.OpenCategory(catId)
OpenNewsCategoryManager(catId) => NewsManager.Show(catId)
TriggerNewsManager(*)          => NewsManager.Show("")
OpenNewsManagerSetting(*)      => NewsManager.Show("", true)
````

---

### 26. `Z-Modules\PWAManager.ahk`

* **文件名**：`PWAManager.ahk`
* **相对路径**：`Z-Modules\PWAManager.ahk`
* **绝对路径**：`C:\Users\raymond\Desktop\Hotkey-R\Z-Modules\PWAManager.ahk`
* **文件类型**：AutoHotkey 脚本 (`.ahk`)
* **代码行数**：72 行

````autohotkey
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
````

---

### 27. `Z-Modules\PasteImageManager.ahk`

* **文件名**：`PasteImageManager.ahk`
* **相对路径**：`Z-Modules\PasteImageManager.ahk`
* **绝对路径**：`C:\Users\raymond\Desktop\Hotkey-R\Z-Modules\PasteImageManager.ahk`
* **文件类型**：AutoHotkey 脚本 (`.ahk`)
* **代码行数**：323 行

````autohotkey
#Requires AutoHotkey v2.0
; ==============================================================================
; 文件: Z-Modules\PasteImageManager.ahk
; 说明: 剪贴板图片无损粘贴为 PNG 后台服务桥接引擎 (端口 127.0.0.1:15062)
;       - 左键图标：定位鼠标所在资源管理器当前打开的标签页文件夹（无打开窗口则桌面）
;       - 右键图标：弹出原生文件资源管理器另存为对话框，自定义保存地址与文件名
;       - 随主 AHK 启动/重载优雅重启 Python 后台服务（无 PowerShell 开销）
; ==============================================================================

class PasteImageManager {
    static isRestarting         := false
    static lastServerLaunchTick := 0
    static serverLaunchCooldown := 15000

    static GetPort() {
        global PORT_PasteImage
        return IsSet(PORT_PasteImage) ? PORT_PasteImage : "15062"
    }

    static GetServerScript() {
        global APP_PasteImageServerPy
        return (IsSet(APP_PasteImageServerPy) && APP_PasteImageServerPy != "")
            ? APP_PasteImageServerPy
            : (A_ScriptDir "\Z-Modules\paste-image\paste_image_server.py")
    }

    static GetPidFile() {
        serverScript := this.GetServerScript()
        SplitPath(serverScript, , &workDir)
        return RTrim(workDir, "\") "\paste_image.pid"
    }

    ; --- 探测坐标所属的 HMONITOR 句柄 ---
    static GetMonitorHandleAtPoint(ptX, ptY) {
        pt := ((ptY & 0xFFFFFFFF) << 32) | (ptX & 0xFFFFFFFF)
        return DllCall("User32\MonitorFromPoint", "Int64", pt, "UInt", 2, "Ptr")
    }

    ; --- 探测窗口所属的 HMONITOR 句柄（兼容最小化窗口） ---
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
                return DllCall("User32\MonitorFromRect", "Ptr", wp.Ptr + 28, "UInt", 2, "Ptr")
            }
            return 0
        }
        return DllCall("User32\MonitorFromWindow", "Ptr", hwnd, "UInt", 2, "Ptr")
    }

    ; --- 沿着 Z 序命中指定坐标正下方的资源管理器窗口（跳过本脚本与固定悬浮面板） ---
    static FindExplorerAtPoint(refX, refY) {
        myPID := ProcessExist()
        static ignoreShell := Map(
            "Progman", true,
            "WorkerW", true,
            "Shell_TrayWnd", true,
            "Shell_SecondaryTrayWnd", true,
            "Windows.UI.Core.CoreWindow", true,
            "XamlExplorerHostIslandWindow", true,
            "NotifyIconOverflowWindow", true,
            "TopLevelWindowForOverflowXamlIsland", true,
            "TaskListThumbnailWnd", true,
            "MultitaskingViewFrame", true,
            "ForegroundStaging", true
        )

        for hwnd in WinGetList() {
            if (!hwnd || !WinExist("ahk_id " . hwnd))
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

            title := ""
            try title := Trim(WinGetTitle("ahk_id " . hwnd))
            if (title == "RaymondPinnedCluster")
                continue

            cls := ""
            try cls := WinGetClass("ahk_id " . hwnd)
            if (cls == "" || ignoreShell.Has(cls))
                continue

            exStyle := 0
            try exStyle := WinGetExStyle("ahk_id " . hwnd)
            if ((exStyle & 0x00000080) && !(exStyle & 0x00040000))
                continue

            wx := 0, wy := 0, ww := 0, wh := 0
            try WinGetPos(&wx, &wy, &ww, &wh, "ahk_id " . hwnd)
            catch
                continue
            if (ww < 100 || wh < 100)
                continue

            if (refX >= wx && refX < (wx + ww) && refY >= wy && refY < (wy + wh)) {
                if (cls == "CabinetWClass" || cls == "ExploreWClass")
                    return hwnd
                ; 正下方最顶层的常规应用窗口并非资源管理器
                return 0
            }
        }
        return 0
    }

    ; --- 综合定位目标文件夹（鼠标下资源管理器 > 同屏 MRU > 全局 MRU > 桌面） ---
    static ResolveTargetFolder(&anchorX, &anchorY) {
        oldCoord := A_CoordModeMouse
        CoordMode("Mouse", "Screen")
        MouseGetPos(&curX, &curY)
        CoordMode("Mouse", oldCoord)

        refX := curX
        refY := curY
        if (IsSet(RcState) && RcState.HasOwnProp("hasLastInvokePos") && RcState.hasLastInvokePos
         && (A_TickCount - RcState.lastInvokeTick <= 10000)) {
            refX := RcState.lastInvokeMouseX
            refY := RcState.lastInvokeMouseY
        }

        anchorX := refX
        anchorY := refY

        ; 1. 优先取鼠标（或唤起悬浮面板瞬间）正下方的资源管理器当前标签页路径
        hitHwnd := this.FindExplorerAtPoint(refX, refY)
        if (!hitHwnd && (refX != curX || refY != curY)) {
            hitHwnd := this.FindExplorerAtPoint(curX, curY)
        }
        if (hitHwnd) {
            hitPath := GetExplorerDisplayedPath(hitHwnd)
            if (hitPath != "" && InStr(FileExist(hitPath), "D"))
                return hitPath
        }

        ; 2. 鼠标下不是资源管理器（如浏览器遮挡）时，回退至当前屏幕 MRU 资源管理器，其次全局 MRU
        explorers := GetValidExplorerWindows()
        if (explorers.Length > 0) {
            targetMon := this.GetMonitorHandleAtPoint(refX, refY)
            if (targetMon) {
                for hwnd in explorers {
                    if (this.GetWindowMonitorHandle(hwnd) == targetMon) {
                        p := GetExplorerDisplayedPath(hwnd)
                        if (p != "" && InStr(FileExist(p), "D"))
                            return p
                    }
                }
            }
            for hwnd in explorers {
                p := GetExplorerDisplayedPath(hwnd)
                if (p != "" && InStr(FileExist(p), "D"))
                    return p
            }
        }

        ; 3. 没有任何打开的有效资源管理器时，自动回退桌面
        return A_Desktop
    }

    ; --- 发送左键/右键动作到后台服务 ---
    static Dispatch(endpoint := "/paste") {
        port := this.GetPort()
        anchorX := 0, anchorY := 0
        targetDir := this.ResolveTargetFolder(&anchorX, &anchorY)

        payload := '{"target_dir":"' . HttpHelper.EscapeJson(targetDir)
            . '","x":' . anchorX
            . ',"y":' . anchorY . '}'

        DllCall("User32\AllowSetForegroundWindow", "Int", -1)
        res := HttpHelper.PostJson("http://127.0.0.1:" . port . endpoint, payload, false, 250)
        if (res != "" && (InStr(res, "OK") || InStr(res, "BUSY")))
            return true

        if this.EnsureServerRunning(true) {
            DllCall("User32\AllowSetForegroundWindow", "Int", -1)
            res2 := HttpHelper.PostJson("http://127.0.0.1:" . port . endpoint, payload, false, 600)
            if (res2 != "" && (InStr(res2, "OK") || InStr(res2, "BUSY")))
                return true
        }

        SysUtils.ShowTip("⚠️ 粘贴图片服务未响应 (端口 " . port . ")", -2000)
        return false
    }

    ; --- 查询运行中服务 PID（失败返回 0） ---
    static PingServer(&outPid) {
        outPid := 0
        port := this.GetPort()
        try {
            http := ComObject("WinHttp.WinHttpRequest.5.1")
            http.Open("GET", "http://127.0.0.1:" . port . "/ping", false)
            http.SetTimeouts(80, 80, 80, 120)
            http.Send()
            if (http.Status == 200) {
                resp := http.ResponseText
                if RegExMatch(resp, '"pid"\s*:\s*(\d+)', &mPid)
                    outPid := Integer(mPid[1])
                return true
            }
        }
        return false
    }

    ; --- 优雅停止旧进程并拉起全新服务（主 AHK 启动/重载及 py 保存热重载共用） ---
    static RestartServer(waitReady := false) {
        if (this.isRestarting)
            return false

        this.isRestarting := true
        try {
            port := this.GetPort()
            oldPid := 0
            isAlive := this.PingServer(&oldPid)

            if (isAlive) {
                HttpHelper.PostJson("http://127.0.0.1:" . port . "/shutdown", "{}", false, 200)
                if (oldPid > 0) {
                    closed := ProcessWaitClose(oldPid, 1.5)
                    if (closed != 0) {
                        try ProcessClose(oldPid)
                        Sleep(80)
                    }
                } else {
                    Sleep(150)
                }
            } else {
                ; 若 /ping 未响应，检查残留 PID 文件（仅当进程命令行确认是本脚本时才清理）
                pidFile := this.GetPidFile()
                if FileExist(pidFile) {
                    staleRaw := ""
                    try staleRaw := Trim(FileRead(pidFile, "UTF-8"), " `t`r`n")
                    if (staleRaw != "" && IsInteger(staleRaw)) {
                        stalePid := Integer(staleRaw)
                        if (stalePid > 0 && ProcessExist(stalePid)) {
                            psKill := "if ((Get-CimInstance Win32_Process -Filter 'ProcessId=" . stalePid . "').CommandLine -like '*paste_image_server.py*') { Stop-Process -Id " . stalePid . " -Force -ErrorAction SilentlyContinue }"
                            try RunWait('powershell.exe -NoProfile -WindowStyle Hidden -Command "' . psKill . '"', , "Hide")
                            Sleep(80)
                        }
                    }
                    try FileDelete(pidFile)
                }
            }

            this.lastServerLaunchTick := 0
            return this.SpawnServer(waitReady)
        } finally {
            this.isRestarting := false
        }
    }

    static SpawnServer(waitReady := false) {
        serverScript := this.GetServerScript()
        if !FileExist(serverScript)
            return false

        this.lastServerLaunchTick := A_TickCount
        SplitPath(serverScript, , &workDir)
        pywExe := SysUtils.ResolveValidPythonw(workDir)

        try {
            Run('"' . pywExe . '" "' . serverScript . '"', workDir, "Hide")
            if (!waitReady)
                return true

            Loop 20 {
                Sleep(80)
                pid := 0
                if this.PingServer(&pid) {
                    this.lastServerLaunchTick := 0
                    return true
                }
            }
        } catch {
            return false
        }
        return false
    }

    ; --- 确保服务在线（不强制重启，供点击时自愈） ---
    static EnsureServerRunning(waitReady := true) {
        pid := 0
        if this.PingServer(&pid) {
            this.lastServerLaunchTick := 0
            return true
        }
        if (this.lastServerLaunchTick > 0 && (A_TickCount - this.lastServerLaunchTick < this.serverLaunchCooldown))
            return false
        return this.SpawnServer(waitReady)
    }
}

; --- 全局回调入口（供 RadialCluster 悬浮图标左右键调用） ---
TriggerPasteImage(*)       => PasteImageManager.Dispatch("/paste")
TriggerPasteImageSaveAs(*) => PasteImageManager.Dispatch("/save_as")
````

---

### 28. `Z-Modules\PinnedClusterManager.ahk`

* **文件名**：`PinnedClusterManager.ahk`
* **相对路径**：`Z-Modules\PinnedClusterManager.ahk`
* **绝对路径**：`C:\Users\raymond\Desktop\Hotkey-R\Z-Modules\PinnedClusterManager.ahk`
* **文件类型**：AutoHotkey 脚本 (`.ahk`)
* **代码行数**：377 行

````autohotkey
﻿#Requires AutoHotkey v2.0
; ==============================================================================
; 文件: Z-Modules\PinnedClusterManager.ahk
; 说明: 固定置顶悬浮图标窗口管理桥接引擎 (端口 127.0.0.1:15060，消息主通道 + 非阻塞预热 + 30s 冷却)
; ==============================================================================

class PinnedClusterManager {
    static isBusy               := false
    static pollTimerFn          := ""
    static processTimerFn       := ""
    static hWatchDir            := 0
    static msgRegistered        := false
    static exitRegistered       := false
    static pollStartTick        := 0
    static lastVisCheckTick     := 0
    static lastServerLaunchTick := 0
    static serverLaunchCooldown := 30000

    static GetActionFile() => A_ScriptDir "\Z-Modules\pinned_action.json"

    static IsValidHandle(h) => (h != 0 && h != -1)

    ; --- 初始化：注册 Win32 动作回调消息监听 (并放行 UIPI 跨权限消息) ---
    static Init() {
        this.processTimerFn := () => PinnedClusterManager.ProcessAction()
        this.pollTimerFn    := () => PinnedClusterManager.PollFallback()

        static msgAction := DllCall("User32\RegisterWindowMessage", "Str", "RAYMOND_PINNED_CLUSTER_ACTION", "UInt")
        if (msgAction) {
            if (A_ScriptHwnd) {
                ; MSGFLT_ALLOW (1) / MSGFLT_ADD (1)：兼容管理员 AHK 与非提权 Python 进程间的 PostMessageW
                if !DllCall("User32\ChangeWindowMessageFilterEx", "Ptr", A_ScriptHwnd, "UInt", msgAction, "UInt", 1, "Ptr", 0, "Int") {
                    try DllCall("User32\ChangeWindowMessageFilter", "UInt", msgAction, "UInt", 1, "Int")
                }
            }
            OnMessage(msgAction, (*) => SetTimer(PinnedClusterManager.processTimerFn, -1))
            this.msgRegistered := true
        }

        if (!this.exitRegistered) {
            OnExit((*) => PinnedClusterManager.StopFallbackPoll())
            this.exitRegistered := true
        }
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

        if this.EnsureServerRunning(true) {
            res2 := HttpHelper.PostJson("http://127.0.0.1:" . port . "/show", payload, false, 600)
            if (res2 != "" && InStr(res2, "OK")) {
                this.StartFallbackPoll()
                return
            }
        }

        SysUtils.ShowTip("⚠️ 固定悬浮窗口服务未响应 (端口 " . port . ")", -2000)
    }

    ; --- 隐藏固定窗口并立即释放兜底监听 ---
    static Hide(*) {
        global PORT_PinnedCluster
        port := IsSet(PORT_PinnedCluster) ? PORT_PinnedCluster : "15060"
        HttpHelper.PostJson("http://127.0.0.1:" . port . "/hide", "{}", false, 150)
        this.StopFallbackPoll()
    }

    ; --- 目录变更通知兜底 (仅在固定窗口可见期间挂载，空闲零 FileExist 扫盘) ---
    static StartFallbackPoll() {
        if (this.pollTimerFn == "")
            this.pollTimerFn := () => PinnedClusterManager.PollFallback()
        if (this.processTimerFn == "")
            this.processTimerFn := () => PinnedClusterManager.ProcessAction()

        if (!this.exitRegistered) {
            OnExit((*) => PinnedClusterManager.StopFallbackPoll())
            this.exitRegistered := true
        }

        this.pollStartTick    := A_TickCount
        this.lastVisCheckTick := A_TickCount

        if (!this.IsValidHandle(this.hWatchDir)) {
            watchDir := RTrim(A_ScriptDir "\Z-Modules", "\")
            if DirExist(watchDir) {
                ; FILE_NOTIFY_CHANGE_FILE_NAME (0x01) | FILE_NOTIFY_CHANGE_LAST_WRITE (0x10) = 0x11
                h := DllCall("Kernel32\FindFirstChangeNotificationW", "WStr", watchDir, "Int", 0, "UInt", 0x00000011, "Ptr")
                this.hWatchDir := this.IsValidHandle(h) ? h : 0
            }
        }

        if this.IsValidHandle(this.hWatchDir) {
            SetTimer(this.pollTimerFn, 250)
        } else if (!this.msgRegistered) {
            ; 仅当 Win32 消息和目录通知双双不可用时，才退回低频文件轮询
            SetTimer(this.pollTimerFn, 500)
        } else {
            SetTimer(this.pollTimerFn, 0)
        }
    }

    static StopFallbackPoll() {
        if (this.pollTimerFn != "")
            try SetTimer(this.pollTimerFn, 0)
        if this.IsValidHandle(this.hWatchDir) {
            try DllCall("Kernel32\FindCloseChangeNotification", "Ptr", this.hWatchDir, "Int")
            this.hWatchDir := 0
        }
    }

    static PollFallback() {
        if this.IsValidHandle(this.hWatchDir) {
            waitRes := DllCall("Kernel32\WaitForSingleObject", "Ptr", this.hWatchDir, "UInt", 0, "UInt")
            if (waitRes == 0) {
                if !DllCall("Kernel32\FindNextChangeNotification", "Ptr", this.hWatchDir, "Int") {
                    try DllCall("Kernel32\FindCloseChangeNotification", "Ptr", this.hWatchDir, "Int")
                    this.hWatchDir := 0
                }
                if FileExist(this.GetActionFile()) {
                    this.ProcessAction()
                    return
                }
            } else if (waitRes == 0xFFFFFFFF) {
                try DllCall("Kernel32\FindCloseChangeNotification", "Ptr", this.hWatchDir, "Int")
                this.hWatchDir := 0
            }

            ; 每秒做一次内存级可见性检测 (避开 Qt 异步 show 的前 1.5s 缓冲)，关闭后自动停表
            if ((A_TickCount - this.lastVisCheckTick >= 1000) && (A_TickCount - this.pollStartTick >= 1500)) {
                this.lastVisCheckTick := A_TickCount
                if (!this.IsPinnedVisible() && !FileExist(this.GetActionFile())) {
                    this.StopFallbackPoll()
                }
            }
            return
        }

        if (!this.msgRegistered) {
            this.ProcessAction()
        } else {
            this.StopFallbackPoll()
        }
    }

    ; --- 执行 Python 固定面板传回的图标点击动作 (不关闭固定面板) ---
    static ProcessAction() {
        global g_LastActiveTargetWin

        actionFile := this.GetActionFile()
        if (!WinExist("RaymondPinnedCluster") && !FileExist(actionFile)) {
            this.StopFallbackPoll()
            return
        }

        if (this.isBusy) {
            if (FileExist(actionFile) && this.processTimerFn != "")
                SetTimer(this.processTimerFn, -30)
            return
        }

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

            ; 从固定面板点击时清除临时圆盘的唤起坐标缓存，确保 paste-image.png 等按当前鼠标位置定位目标
            if (IsSet(RcState)) {
                RcState.hasLastInvokePos := false
                RcState.lastInvokeTick   := 0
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

    ; --- 确保本地 Python 固定悬浮窗微服务常驻运行 (127.0.0.1:15060，30s 冷却 + 非阻塞可选) ---
    static EnsureServerRunning(waitReady := true) {
        global PORT_PinnedCluster, APP_PinnedClusterServerPy
        port := IsSet(PORT_PinnedCluster) ? PORT_PinnedCluster : "15060"

        try {
            http := ComObject("WinHttp.WinHttpRequest.5.1")
            http.Open("GET", "http://127.0.0.1:" . port . "/ping", false)
            http.SetTimeouts(80, 80, 80, 120)
            http.Send()
            if (http.Status == 200) {
                this.lastServerLaunchTick := 0
                return true
            }
        }

        if (this.lastServerLaunchTick > 0 && (A_TickCount - this.lastServerLaunchTick < this.serverLaunchCooldown))
            return false

        serverScript := IsSet(APP_PinnedClusterServerPy) ? APP_PinnedClusterServerPy : (A_ScriptDir "\Z-Modules\pinned_cluster_server.py")
        if !FileExist(serverScript)
            return false

        this.lastServerLaunchTick := A_TickCount
        SplitPath(serverScript,, &workDir)
        pywExe := SysUtils.ResolveValidPythonw(workDir)

        try {
            Run('"' pywExe '" "' serverScript '"', workDir, "Hide")
            if (!waitReady)
                return false

            Loop 18 {
                Sleep(100)
                try {
                    http := ComObject("WinHttp.WinHttpRequest.5.1")
                    http.Open("GET", "http://127.0.0.1:" . port . "/ping", false)
                    http.SetTimeouts(80, 80, 80, 120)
                    http.Send()
                    if (http.Status == 200) {
                        this.lastServerLaunchTick := 0
                        return true
                    }
                }
            }
        } catch {
            return false
        }
        return false
    }
}

; --- 全局别名供 RadialCluster 悬浮图标 (padlock.png) 调用 ---
TriggerPinRadialCluster(*) => PinnedClusterManager.ShowFromRadialCluster()
````

---

### 29. `Z-Modules\PromptManager.ahk`

* **文件名**：`PromptManager.ahk`
* **相对路径**：`Z-Modules\PromptManager.ahk`
* **绝对路径**：`C:\Users\raymond\Desktop\Hotkey-R\Z-Modules\PromptManager.ahk`
* **文件类型**：AutoHotkey 脚本 (`.ahk`)
* **代码行数**：322 行

````autohotkey
﻿#Requires AutoHotkey v2.0
; ==============================================================================
; 文件: Z-Modules\PromptManager.ahk
; 说明: 独立提示词管理器 AHK 桥接引擎 (服务非阻塞预热、30s 冷却、前景窗口锁定、自动粘贴与剪贴板保底)
; ==============================================================================

class PromptManager {
    static lastTargetHwnd       := 0
    static pollCount            := 0
    static isPasting            := false
    static pollTimerFn          := ""
    static lastServerLaunchTick := 0
    static serverLaunchCooldown := 30000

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

        if this.EnsureServerRunning(true) {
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

    ; --- 确保本地 Python 提示词服务常驻运行 (127.0.0.1:15059，30s 冷却 + 非阻塞可选) ---
    static EnsureServerRunning(waitReady := true) {
        global PORT_PromptManager, APP_PromptServerPy
        port := IsSet(PORT_PromptManager) ? PORT_PromptManager : "15059"

        try {
            http := ComObject("WinHttp.WinHttpRequest.5.1")
            http.Open("GET", "http://127.0.0.1:" . port . "/ping", false)
            http.SetTimeouts(80, 80, 80, 120)
            http.Send()
            if (http.Status == 200) {
                this.lastServerLaunchTick := 0
                return true
            }
        }

        if (this.lastServerLaunchTick > 0 && (A_TickCount - this.lastServerLaunchTick < this.serverLaunchCooldown))
            return false

        serverScript := IsSet(APP_PromptServerPy) ? APP_PromptServerPy : (A_ScriptDir "\Z-Python\AI\prompt-manager\prompt_server.py")
        if !FileExist(serverScript)
            return false

        this.lastServerLaunchTick := A_TickCount
        SplitPath(serverScript,, &workDir)
        pywExe := SysUtils.ResolveValidPythonw(workDir)

        try {
            Run('"' pywExe '" "' serverScript '"', workDir, "Hide")
            if (!waitReady)
                return false

            Loop 18 {
                Sleep(100)
                try {
                    http := ComObject("WinHttp.WinHttpRequest.5.1")
                    http.Open("GET", "http://127.0.0.1:" . port . "/ping", false)
                    http.SetTimeouts(80, 80, 80, 120)
                    http.Send()
                    if (http.Status == 200) {
                        this.lastServerLaunchTick := 0
                        return true
                    }
                }
            }
        } catch {
            return false
        }
        return false
    }
}

; --- 全局别名供 RadialCluster 悬浮图标左键/右键调用 ---
TriggerPromptManager(*)     => PromptManager.Show(false)
OpenPromptManagerSetting(*) => PromptManager.Show(true)

````

---

### 30. `Z-Modules\SiteSearch.ahk`

* **文件名**：`SiteSearch.ahk`
* **相对路径**：`Z-Modules\SiteSearch.ahk`
* **绝对路径**：`C:\Users\raymond\Desktop\Hotkey-R\Z-Modules\SiteSearch.ahk`
* **文件类型**：AutoHotkey 脚本 (`.ahk`)
* **代码行数**：15 行

````autohotkey
﻿#Requires AutoHotkey v2.0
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
````

---

### 31. `Z-Modules\TranslateService.ahk`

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

### 32. `Z-Modules\WindowListManager.ahk`

* **文件名**：`WindowListManager.ahk`
* **相对路径**：`Z-Modules\WindowListManager.ahk`
* **绝对路径**：`C:\Users\raymond\Desktop\Hotkey-R\Z-Modules\WindowListManager.ahk`
* **文件类型**：AutoHotkey 脚本 (`.ahk`)
* **代码行数**：88 行

````autohotkey
﻿#Requires AutoHotkey v2.0
; ==============================================================================
; 文件: Z-Modules\WindowListManager.ahk
; 说明: 桌面窗口列表管理器的 AHK 桥接调度器 (非阻塞启动预热 + 30s 重拉冷却)
; ==============================================================================

class WindowListManager {
    static lastServerLaunchTick := 0
    static serverLaunchCooldown := 30000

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

        if this.EnsureServerRunning(true) {
            res2 := HttpHelper.PostJson("http://127.0.0.1:" . port . "/show", payload, false, 400)
            if (res2 != "" && InStr(res2, "OK"))
                return
        }

        SysUtils.ShowTip("⚠️ 桌面窗口列表服务未响应 (端口 " . port . ")", -2000)
    }

    static EnsureServerRunning(waitReady := true) {
        global PORT_WindowList, APP_WindowListServerPy
        port := IsSet(PORT_WindowList) ? PORT_WindowList : "15058"

        try {
            http := ComObject("WinHttp.WinHttpRequest.5.1")
            http.Open("GET", "http://127.0.0.1:" . port . "/ping", false)
            http.SetTimeouts(80, 80, 80, 120)
            http.Send()
            if (http.Status == 200) {
                this.lastServerLaunchTick := 0
                return true
            }
        }

        if (this.lastServerLaunchTick > 0 && (A_TickCount - this.lastServerLaunchTick < this.serverLaunchCooldown))
            return false

        serverScript := IsSet(APP_WindowListServerPy) ? APP_WindowListServerPy : (A_ScriptDir "\Z-Modules\window_list_server.py")
        if !FileExist(serverScript)
            return false

        this.lastServerLaunchTick := A_TickCount
        SplitPath(serverScript,, &workDir)
        pywExe := SysUtils.ResolveValidPythonw(workDir)

        try {
            Run('"' pywExe '" "' serverScript '"', workDir, "Hide")
            if (!waitReady)
                return false

            Loop 18 {
                Sleep(100)
                try {
                    http := ComObject("WinHttp.WinHttpRequest.5.1")
                    http.Open("GET", "http://127.0.0.1:" . port . "/ping", false)
                    http.SetTimeouts(80, 80, 80, 120)
                    http.Send()
                    if (http.Status == 200) {
                        this.lastServerLaunchTick := 0
                        return true
                    }
                }
            }
        } catch {
            return false
        }
        return false
    }
}

; 全局别名供 RadialCluster 调用
TriggerMonitorWindowList(*) => WindowListManager.Show()

````

---

### 33. `Z-Modules\WindowTileManager.ahk`

* **文件名**：`WindowTileManager.ahk`
* **相对路径**：`Z-Modules\WindowTileManager.ahk`
* **绝对路径**：`C:\Users\raymond\Desktop\Hotkey-R\Z-Modules\WindowTileManager.ahk`
* **文件类型**：AutoHotkey 脚本 (`.ahk`)
* **代码行数**：146 行

````autohotkey
#Requires AutoHotkey v2.0
; ==============================================================================
; 文件: Z-Modules\WindowTileManager.ahk
; 说明: WindowTileManager 模块化重构统一门面入口 (Facade)
;       子模块目录: Z-Modules\WindowTileManager\
;       保持对 Hotkey-R.ahk / Hotkeys.ahk / PWAManager.ahk / ExternalTools.ahk 的完全兼容
; ==============================================================================

#Include %A_LineFile%\..\WindowTileManager\WtmState.ahk
#Include %A_LineFile%\..\WindowTileManager\WtmWinUtil.ahk
#Include %A_LineFile%\..\WindowTileManager\WtmGeometry.ahk
#Include %A_LineFile%\..\WindowTileManager\WtmPinManager.ahk
#Include %A_LineFile%\..\WindowTileManager\WtmAutoTile.ahk
#Include %A_LineFile%\..\WindowTileManager\WtmTileActions.ahk

class WindowTileManager {
    ; --- 只读常量与共享 Map 引用转发 (外部读写 Map 元素直接作用于 WtmState) ---
    static DEFAULT_SPLIT_MODE    => WtmState.DEFAULT_SPLIT_MODE
    static PINNED_GAP            => WtmState.PINNED_GAP
    static NORMAL_GAP            => WtmState.NORMAL_GAP
    static SPLIT6_CENTER_GAP     => WtmState.SPLIT6_CENTER_GAP
    static SLOT_CYCLE_TIMEOUT_MS => WtmState.SLOT_CYCLE_TIMEOUT_MS

    static lastSplitModes       => WtmState.lastSplitModes
    static processedHwnds       => WtmState.processedHwnds
    static pinnedWindows        => WtmState.pinnedWindows
    static recentlyVacatedSlots => WtmState.recentlyVacatedSlots
    static slotLastActiveTime   => WtmState.slotLastActiveTime

    ; --- 可读写状态属性转发 (兼容 Hotkeys.ahk / PWAManager.ahk 直接读写) ---
    static slotCycleList {
        get => WtmState.slotCycleList
        set => WtmState.slotCycleList := value
    }
    static slotCycleIndex {
        get => WtmState.slotCycleIndex
        set => WtmState.slotCycleIndex := value
    }
    static slotCycleLastTick {
        get => WtmState.slotCycleLastTick
        set => WtmState.slotCycleLastTick := value
    }
    static slotCycleKey {
        get => WtmState.slotCycleKey
        set => WtmState.slotCycleKey := value
    }
    static suppressAutoResizeHwnd {
        get => WtmState.suppressAutoResizeHwnd
        set => WtmState.suppressAutoResizeHwnd := value
    }
    static suppressAutoResizeUntil {
        get => WtmState.suppressAutoResizeUntil
        set => WtmState.suppressAutoResizeUntil := value
    }

    ; --- 状态控制与抑制 ---
    static SuppressAutoTile(hwnd, durationMs := 3000) => WtmState.SuppressAutoTile(hwnd, durationMs)
    static IsAutoTileSuppressed(hwnd)                 => WtmState.IsAutoTileSuppressed(hwnd)
    static CancelPendingAutoTile(hwnd)                => WtmState.CancelPendingAutoTile(hwnd)
    static CancelEnforceForHwnd(hwnd)                 => WtmState.CancelEnforceForHwnd(hwnd)
    static CleanPinnedWindows()                       => WtmState.CleanPinnedWindows()
    static ResetSlotCycle()                           => WtmState.ResetSlotCycle()

    ; --- ShellHook、异步重试队列与自适应吸附 ---
    static InitShellHook()                                                                                         => WtmAutoTile.InitShellHook()
    static OnTaskbarCreated()                                                                                      => WtmAutoTile.OnTaskbarCreated()
    static SnapshotExistingWindows()                                                                               => WtmAutoTile.SnapshotExistingWindows()
    static ScanUnseenNewWindows()                                                                                  => WtmAutoTile.ScanUnseenNewWindows()
    static NotifyTaskView()                                                                                        => WtmAutoTile.NotifyTaskView()
    static OnShellHook(wParam, lParam)                                                                             => WtmAutoTile.OnShellHook(wParam, lParam)
    static HandleWindowActivated(hwnd)                                                                             => WtmAutoTile.HandleWindowActivated(hwnd)
    static HandleAutoTile(hwnd)                                                                                    => WtmAutoTile.HandleAutoTile(hwnd)
    static ScheduleAutoTile(hwnd, delayMs := 40)                                                                   => WtmAutoTile.ScheduleAutoTile(hwnd, delayMs)
    static TryAutoTileStep(hwnd)                                                                                   => WtmAutoTile.TryAutoTileStep(hwnd)
    static ExecuteAutoTile(hwnd)                                                                                   => WtmAutoTile.ExecuteAutoTile(hwnd)
    static ScheduleEnforceSequence(hwnd, targetSlot, mode, seq, tiledTick)                                         => WtmAutoTile.ScheduleEnforceSequence(hwnd, targetSlot, mode, seq, tiledTick)
    static EnforcePosition(hwnd, expX, expY, expW, expH, mode, seq := 0, isSlotCoords := true, tiledTick := 0, isFinal := true)
        => WtmAutoTile.EnforcePosition(hwnd, expX, expY, expW, expH, mode, seq, isSlotCoords, tiledTick, isFinal)

    ; --- 卡片置顶与底层疏散 ---
    static GetPinnedSlotMap(mon)                       => WtmPinManager.GetPinnedSlotMap(mon)
    static TrackPinnedWindows()                        => WtmPinManager.TrackPinnedWindows()
    static SyncPinnedWindowsState()                    => WtmPinManager.SyncPinnedWindowsState()
    static TogglePinHoverWindow()                      => WtmPinManager.TogglePinHoverWindow()
    static UnpinWindow(hwnd, restoreSlotSize := true)  => WtmPinManager.UnpinWindow(hwnd, restoreSlotSize)
    static EvacuateSlot(targetMon, fromSlotIdx, pinnedHwnd) => WtmPinManager.EvacuateSlot(targetMon, fromSlotIdx, pinnedHwnd)
    static EvacuateUnderPinnedWindows()                => WtmPinManager.EvacuateUnderPinnedWindows()

    ; --- 分屏平铺、定向移动、跨屏与槽位轮换 ---
    static MoveWindowSlotCounterClockwise()               => WtmTileActions.MoveWindowSlotCounterClockwise()
    static MoveWindowSlotClockwise()                      => WtmTileActions.MoveWindowSlotClockwise()
    static MoveWindowBySlotStep(step := 1)                => WtmTileActions.MoveWindowBySlotStep(step)
    static MoveActiveWindow(direction)                    => WtmTileActions.MoveActiveWindow(direction)
    static MaximizeAll()                                  => WtmTileActions.MaximizeAll()
    static Tile(splitCount)                               => WtmTileActions.Tile(splitCount)
    static StackFive()                                    => WtmTileActions.StackFive()
    static CycleAllSlotsClockwise()                       => WtmTileActions.CycleAllSlotsClockwise()
    static CycleSlotUnderMouse(preserveSize := false, showDesktopAfterAll := false)
        => WtmTileActions.CycleSlotUnderMouse(preserveSize, showDesktopAfterAll)
    static SwapMonitors()                                 => WtmTileActions.SwapMonitors()
    static TransferWindow(hwnd, srcL, srcT, srcW, srcH, dstL, dstT, dstW, dstH, dstR, dstB)
        => WtmTileActions.TransferWindow(hwnd, srcL, srcT, srcW, srcH, dstL, dstT, dstW, dstH, dstR, dstB)
    static ToggleWindowsZoom()                            => WtmTileActions.ToggleWindowsZoom()
    static MinimizeAll()                                  => WtmTileActions.MinimizeAll()
    static RestoreAll()                                   => WtmTileActions.RestoreAll()

    ; --- 槽位几何与布局识别 ---
    static CalculateSlots(splitCount, left, top, width, height, isVertical) => WtmGeometry.CalculateSlots(splitCount, left, top, width, height, isVertical)
    static GetActiveMonitorSlots(mon)                                       => WtmGeometry.GetActiveMonitorSlots(mon)
    static BuildSlotCycleOrder(slotCount, isVertical := false)              => WtmGeometry.BuildSlotCycleOrder(slotCount, isVertical)
    static GetWindowSlotIndex(hwnd, mon, overrideSplitCount := 0)           => WtmGeometry.GetWindowSlotIndex(hwnd, mon, overrideSplitCount)
    static GetSlotAtPoint(ptX, ptY, slots)                                  => WtmGeometry.GetSlotAtPoint(ptX, ptY, slots)
    static IsQuarterWindowInMiddle(wx, wy, ww, wh, wL, wT, workW, workH, isVertical)
        => WtmGeometry.IsQuarterWindowInMiddle(wx, wy, ww, wh, wL, wT, workW, workH, isVertical)
    static DetectDominantMode(targetMon, newHwnd, &visibleWins)             => WtmGeometry.DetectDominantMode(targetMon, newHwnd, &visibleWins)
    static DetectLayoutForCycle(curMon, hoverWin, hoverMinMax)              => WtmGeometry.DetectLayoutForCycle(curMon, hoverWin, hoverMinMax)
    static PickBestNonPinnedSlot(mon, slots, excludeSlotIdx := 0, excludeHwnd := 0)
        => WtmGeometry.PickBestNonPinnedSlot(mon, slots, excludeSlotIdx, excludeHwnd)

    ; --- Win32 底层窗口辅助 ---
    static IsValidWindowForEvacuate(hwnd)                                     => WtmWinUtil.IsValidWindowForEvacuate(hwnd)
    static IsValidNewWindow(hwnd)                                             => WtmWinUtil.IsValidNewWindow(hwnd)
    static IsPermanentlyIgnoredWindow(hwnd)                                   => WtmWinUtil.IsPermanentlyIgnoredWindow(hwnd)
    static GetCurrentMouseMonitor()                                           => WtmWinUtil.GetCurrentMouseMonitor()
    static GetWindowMonitor(hwnd)                                             => WtmWinUtil.GetWindowMonitor(hwnd)
    static GetCandidateWindows(targetMon)                                     => WtmWinUtil.GetCandidateWindows(targetMon)
    static IsWindowBelongToMonitor(hwnd, mL, mT, mR, mB)                      => WtmWinUtil.IsWindowBelongToMonitor(hwnd, mL, mT, mR, mB)
    static GetWindowNormalRect(hwnd, &ww, &wh, &isMaximized, &wx := 0, &wy := 0)
        => WtmWinUtil.GetWindowNormalRect(hwnd, &ww, &wh, &isMaximized, &wx, &wy)
    static IsWindowCoveringScreen(hwnd, workW, workH)                         => WtmWinUtil.IsWindowCoveringScreen(hwnd, workW, workH)
    static GetDwmFrameCompensation(hwnd)                                      => WtmWinUtil.GetDwmFrameCompensation(hwnd)
    static ApplySlotToWindow(hwnd, targetSlot)                                => WtmWinUtil.ApplySlotToWindow(hwnd, targetSlot)
    static EnsureNormal(hwnd, waitMs := 25)                                   => WtmWinUtil.EnsureNormal(hwnd, waitMs)
    static EnsureMaximized(hwnd, waitMs := 25)                                => WtmWinUtil.EnsureMaximized(hwnd, waitMs)
    static BringToTop(hwnd)                                                   => WtmWinUtil.BringToTop(hwnd)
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

### 34. `Z-Modules\code-pack.ahk`

* **文件名**：`code-pack.ahk`
* **相对路径**：`Z-Modules\code-pack.ahk`
* **绝对路径**：`C:\Users\raymond\Desktop\Hotkey-R\Z-Modules\code-pack.ahk`
* **文件类型**：AutoHotkey 脚本 (`.ahk`)
* **代码行数**：233 行

````autohotkey
#Requires AutoHotkey v2.0
; ==============================================================================
; 文件: Z-Modules\code-pack.ahk
; 说明: CodeContext 代码打包工具调度模块
;       - 悬浮图标 code-pack.png 或快捷键 F2 + c 触发 Z-Modules\code-pack\run.vbs
;       - 自动锁定当前资源管理器目录（无有效窗口时回退桌面），通过命令行参数传给 run.vbs
;       - 以普通用户权限降权启动（匹配手动双击 run.vbs），使 CodeContext 走原生 Qt OLE 拖放
;       - 通过 --ahk-py= 命令行参数传递 SysUtils.ResolveValidPythonw() 解析到的有效 pythonw，
;         规避 PATH 中精简版 Python 劫持，同时兼容降权后的进程环境隔离
; ==============================================================================

class CodePack {
    static GetVbsPath() {
        global APP_CodePackVbs
        return (IsSet(APP_CodePackVbs) && APP_CodePackVbs != "")
            ? APP_CodePackVbs
            : (A_ScriptDir "\Z-Modules\code-pack\run.vbs")
    }

    static NormalizeDisplayDir(rawPath) {
        cleaned := Trim(String(rawPath), ' "`t`r`n')
        if (cleaned == "")
            cleaned := A_Desktop
        cleaned := RTrim(cleaned, "\")
        if RegExMatch(cleaned, "^[A-Za-z]:$")
            cleaned .= "\"
        return cleaned
    }

    static FormatQuotedArg(rawValue) {
        val := String(rawValue)
        if (val == "")
            return ""
        ; Windows CommandLineToArgvW 规则：闭合引号前的反斜杠需成对转义，防止 "C:\" 吞掉引号
        argVal := RegExReplace(val, "(\\+)$", "$1$1")
        return '"' . argVal . '"'
    }

    static ResolveTargetDir() {
        rawDir := ""
        try rawDir := GetBestExplorerPath()
        displayDir := this.NormalizeDisplayDir(rawDir)
        if !DirExist(displayDir)
            displayDir := this.NormalizeDisplayDir(A_Desktop)
        return displayDir
    }

    static BuildLaunchArgs(vbsPath, workDir, targetDir) {
        args := this.FormatQuotedArg(vbsPath)

        pywExe := Trim(SysUtils.ResolveValidPythonw(workDir), ' "`t`r`n')
        if (pywExe != "" && InStr(pywExe, "\") && FileExist(pywExe))
            args .= " " . this.FormatQuotedArg("--ahk-py=" . pywExe)

        if (targetDir != "")
            args .= " " . this.FormatQuotedArg(targetDir)

        return args
    }

    ; --- 降权通道 1：通过桌面 Explorer 的 IShellWindows -> ShellExecute 以普通用户权限启动 ---
    static RunUnelevatedViaShell(exePath, args, workDir, show := 1) {
        try {
            shellWindows := ComObject("Shell.Application").Windows
            ; SWC_DESKTOP = 8, SWFO_NEEDDISPATCH = 1, VT_BYREF|VT_I4 = 0x4003
            hwndBuf := Buffer(8, 0)
            desktop := shellWindows.FindWindowSW(0, ComValue(0, 0), 8, ComValue(0x4003, hwndBuf.Ptr), 1)
            if (!desktop)
                return false

            ; 优先直接通过桌面对象调用 ShellExecute
            try {
                desktop.Document.Application.ShellExecute(exePath, args, workDir, "open", show)
                return true
            }

            ; 备用：SID_STopLevelBrowser -> IShellBrowser::QueryActiveShellView -> GetItemObject
            pBrowser := ComObjQuery(
                desktop,
                "{4C96BE40-915C-11CF-99D3-00AA004AE837}",
                "{000214E2-0000-0000-C000-000000000046}"
            )
            if (!pBrowser)
                return false

            pView := 0
            if (ComCall(15, pBrowser, "Ptr*", &pView) != 0 || !pView)
                return false

            try {
                iidDisp := Buffer(16, 0)
                DllCall("ole32\CLSIDFromString", "WStr", "{00020400-0000-0000-C000-000000000046}", "Ptr", iidDisp)
                pDisp := 0
                ; IShellView::GetItemObject(SVGIO_BACKGROUND = 0, IID_IDispatch, &pDisp)
                if (ComCall(15, pView, "UInt", 0, "Ptr", iidDisp, "Ptr*", &pDisp) != 0 || !pDisp)
                    return false
                viewDisp := ComValue(9, pDisp)
                viewDisp.Application.ShellExecute(exePath, args, workDir, "open", show)
                return true
            } finally {
                ObjRelease(pView)
            }
        } catch {
            return false
        }
    }

    ; --- 降权通道 2：复制 explorer.exe 的普通用户主令牌调用 CreateProcessWithTokenW ---
    static RunUnelevatedViaToken(exePath, args, workDir) {
        shellHwnd := DllCall("User32\GetShellWindow", "Ptr")
        if (!shellHwnd)
            return false

        shellPid := 0
        DllCall("User32\GetWindowThreadProcessId", "Ptr", shellHwnd, "UInt*", &shellPid)
        if (!shellPid)
            return false

        ; PROCESS_QUERY_LIMITED_INFORMATION = 0x1000
        hProc := DllCall("Kernel32\OpenProcess", "UInt", 0x1000, "Int", 0, "UInt", shellPid, "Ptr")
        if (!hProc)
            return false

        hToken := 0
        hDupToken := 0
        try {
            ; TOKEN_DUPLICATE = 0x0002
            if !DllCall("Advapi32\OpenProcessToken", "Ptr", hProc, "UInt", 0x0002, "Ptr*", &hToken)
                return false

            ; MAXIMUM_ALLOWED = 0x02000000, SecurityImpersonation = 2, TokenPrimary = 1
            if !DllCall("Advapi32\DuplicateTokenEx", "Ptr", hToken, "UInt", 0x02000000, "Ptr", 0, "Int", 2, "Int", 1, "Ptr*", &hDupToken)
                return false

            fullCmd := this.FormatQuotedArg(exePath) . (args != "" ? (" " . args) : "")
            cmdBuf := Buffer(StrPut(fullCmd, "UTF-16"), 0)
            StrPut(fullCmd, cmdBuf, "UTF-16")

            siSize := (A_PtrSize == 8) ? 104 : 68
            si := Buffer(siSize, 0)
            NumPut("UInt", siSize, si, 0)
            ; STARTF_USESHOWWINDOW = 0x1, SW_SHOWNORMAL = 1
            NumPut("UInt", 0x1, si, (A_PtrSize == 8) ? 60 : 44)
            NumPut("UShort", 1, si, (A_PtrSize == 8) ? 64 : 48)
            pi := Buffer((A_PtrSize == 8) ? 24 : 16, 0)

            ok := DllCall("Advapi32\CreateProcessWithTokenW"
                , "Ptr", hDupToken
                , "UInt", 0
                , "Ptr", 0
                , "Ptr", cmdBuf.Ptr
                , "UInt", 0
                , "Ptr", 0
                , "WStr", workDir
                , "Ptr", si.Ptr
                , "Ptr", pi.Ptr
                , "Int")
            if (!ok)
                return false

            hNewProc := NumGet(pi, 0, "Ptr")
            hNewThread := NumGet(pi, A_PtrSize, "Ptr")
            if (hNewThread)
                DllCall("Kernel32\CloseHandle", "Ptr", hNewThread)
            if (hNewProc)
                DllCall("Kernel32\CloseHandle", "Ptr", hNewProc)
            return true
        } catch {
            return false
        } finally {
            if (hDupToken)
                DllCall("Kernel32\CloseHandle", "Ptr", hDupToken)
            if (hToken)
                DllCall("Kernel32\CloseHandle", "Ptr", hToken)
            DllCall("Kernel32\CloseHandle", "Ptr", hProc)
        }
    }

    static Launch(hidePanel := true) {
        if (hidePanel)
            RadialCluster.HideAll()

        vbsPath := this.GetVbsPath()
        if !FileExist(vbsPath) {
            SysUtils.ShowTip("❌ 未找到代码打包启动脚本：`n" . vbsPath, -2500)
            return false
        }

        SplitPath(vbsPath, , &workDir)
        targetDir := this.ResolveTargetDir()
        wscriptExe := A_WinDir "\System32\wscript.exe"
        if !FileExist(wscriptExe)
            wscriptExe := "wscript.exe"

        args := this.BuildLaunchArgs(vbsPath, workDir, targetDir)
        cmdLine := this.FormatQuotedArg(wscriptExe) . " " . args
        usedElevatedFallback := false

        try {
            ; 放行新启动的普通权限进程获取前台焦点
            DllCall("User32\AllowSetForegroundWindow", "Int", -1)

            if (A_IsAdmin) {
                launched := this.RunUnelevatedViaShell(wscriptExe, args, workDir, 1)
                if (!launched)
                    launched := this.RunUnelevatedViaToken(wscriptExe, args, workDir)
                if (!launched) {
                    Run(cmdLine, workDir)
                    usedElevatedFallback := true
                }
            } else {
                Run(cmdLine, workDir)
            }

            isDesktop := (StrLower(RTrim(targetDir, "\")) == StrLower(RTrim(A_Desktop, "\")))
            if (usedElevatedFallback) {
                tipMsg := "⚠️ 降权启动失败，已按管理员权限启动（拖放可能受限）`n" . targetDir
            } else {
                tipMsg := isDesktop
                    ? "🚀 代码打包工作台已启动 (默认桌面)"
                    : ("📁 已锁定目录：`n" . targetDir)
            }
            SysUtils.ShowTip(tipMsg, usedElevatedFallback ? -3000 : -2000)
            return true
        } catch as err {
            SysUtils.ShowTip("❌ 启动失败：" . err.Message, -2500)
            return false
        }
    }
}

; 全局触发入口（供 RadialCluster 悬浮图标 code-pack.png、固定面板与 F2 + c 调用）
TriggerCodePack(*) => CodePack.Launch(true)
````

---

### 35. `Z-Modules\notification_server.py`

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

### 36. `Z-Modules\pinned_cluster_config.json`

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

### 37. `Z-Modules\pinned_cluster_server.py`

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

### 38. `Z-Modules\window_list_config.json`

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
