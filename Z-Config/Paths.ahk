#Requires AutoHotkey v2.0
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