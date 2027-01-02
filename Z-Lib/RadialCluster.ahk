#Requires AutoHotkey v2.0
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