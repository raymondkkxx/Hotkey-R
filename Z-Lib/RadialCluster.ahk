#Requires AutoHotkey v2.0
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
    static CLOSE_SESSION_DURATION  := 3000      ; close-session.png 专属保活延时默认值 (ms)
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
    static invokeMouseX       := 0
    static invokeMouseY       := 0
    static hasInvokePos       := false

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

    static CaptureInvokeMousePos() {
        oldCoord := A_CoordModeMouse
        CoordMode("Mouse", "Screen")
        MouseGetPos(&mX, &mY)
        CoordMode("Mouse", oldCoord)
        this.invokeMouseX := mX
        this.invokeMouseY := mY
        this.hasInvokePos := true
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
                RadialCluster.ExtendDisplay(RadialCluster.GetKeepAliveDuration(this.id))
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
                RadialCluster.ExtendDisplay(RadialCluster.GetKeepAliveDuration(this.id))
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
        this.AddItem("prompt_manager", "PromptManagerLauncher",   ICON_PromptManager, CFG_PromptManagerOffsetX, CFG_PromptManagerOffsetY, "TriggerPromptManager",        "OpenPromptManagerSetting",     "h38 w-1", "词库")
        this.AddItem("prompt",         "PromptUploader",          ICON_Prompt,        CFG_PromptOffsetX,        CFG_PromptOffsetY,        "TriggerPromptUpload",         "OpenGeminiPromptUI",           "h30 w-1")
        this.AddItem("snipaste_paste", "SnipastePasteDirect",     ICON_SnipastePaste, CFG_SnipastePasteOffsetX, CFG_SnipastePasteOffsetY, "TriggerSnipastePin",          "TriggerSnipasteSnip",          "h46 w-1", "贴图")
        this.AddItem("openai",         "OpenAIUploader",          ICON_OpenAI,        CFG_OpenAIOffsetX,        CFG_OpenAIOffsetY,        "TriggerOpenAIUpload",         "TriggerOpenAIUploadNewWindow", "h41 w-1", "GPT")
        this.AddItem("wechat",         "WeChatLauncher",          ICON_WeChat,        CFG_WeChatOffsetX,        CFG_WeChatOffsetY,        "TriggerWeChat",               "",                             "h43 w-1", "微信")
        this.AddItem("gemini",         "GeminiUploader",          ICON_Gemini,        CFG_GeminiOffsetX,        CFG_GeminiOffsetY,        "TriggerUpload",               "TriggerUploadNewWindow",       "h44 w-1")
        this.AddItem("claude",         "ClaudeUploader",          ICON_Claude,        CFG_ClaudeOffsetX,        CFG_ClaudeOffsetY,        "TriggerClaudeUpload",         "TriggerClaudeUploadNewWindow", "h44 w-1", "Claude")
        this.AddItem("padlock",        "PinRadialCluster",        ICON_Padlock,       CFG_PadlockOffsetX,       CFG_PadlockOffsetY,       "TriggerPinRadialCluster",     "",                             "h43 w-1", "固定")

        ; 2. 聚合全网多模态搜索核心
        this.AddItem("quick-all",    "QuickAllSearcher",        ICON_QuickAll,    CFG_QuickAllOffsetX,    CFG_QuickAllOffsetY,    "TriggerQuickAllSearch",     "OpenQuickAllPromptUI",    "h44 w-1", "ALL")

        ; 3. 截屏贴图、OCR 与 MarkText 摘抄
        this.AddItem("pixpin",       "PixPinLauncher",          ICON_PixPin,      CFG_PixPinOffsetX,      CFG_PixPinOffsetY,      "TriggerPixPin",             "",                        "h39 w-1", "Pin")
        this.AddItem("snipaste",     "SnipasteLauncher",        ICON_Snipaste,    CFG_SnipasteOffsetX,    CFG_SnipasteOffsetY,    "TriggerSnipasteSnip",       "TriggerSnipastePin",      "h42 w-1", "Snip")
        this.AddItem("ocr",          "PowerToysOcrLauncher",    ICON_Ocr,         CFG_OcrOffsetX,         CFG_OcrOffsetY,         "TriggerPowerToysOCR",       "",                        "h44 w-1", "OCR")
        this.AddItem("excerpt",      "ExcerptSaver",            ICON_Excerpt,     CFG_ExcerptOffsetX,     CFG_ExcerptOffsetY,     "TriggerExcerptSave",        "TriggerExcerptSaveNew",   "h44 w-1", "摘")

        ; 4. 长短视频与全网搜索
        this.AddItem("douyin",       "DouYinSearcher",          ICON_DouYin,      CFG_DouYinOffsetX,      CFG_DouYinOffsetY,      "TriggerDouYinSearch",       "OpenDouYinPromptUI",      "h42 w-1")
        this.AddItem("tiktok",       "TikTokSearcher",          ICON_TikTok,      CFG_TikTokOffsetX,      CFG_TikTokOffsetY,      "TriggerTikTokSearch",       "OpenTikTokPromptUI",      "h50 w-1", "TT")
        this.AddItem("x",            "XSearcher",               ICON_X,           CFG_XOffsetX,           CFG_XOffsetY,           "TriggerXSearch",            "OpenXPromptUI",           "h45 w-1", "X")
        this.AddItem("reddit",       "RedditSearcher",          ICON_Reddit,      CFG_RedditOffsetX,      CFG_RedditOffsetY,      "TriggerRedditSearch",       "OpenRedditPromptUI",      "h42 w-1", "RD")
        this.AddItem("zhihu",        "ZhihuSearcher",           ICON_Zhihu,       CFG_ZhihuOffsetX,       CFG_ZhihuOffsetY,       "TriggerZhihuSearch",        "OpenZhihuPromptUI",       "h44 w-1", "知")
        this.AddItem("bilibili",     "BilibiliSearcher",        ICON_Bilibili,    CFG_BilibiliOffsetX,    CFG_BilibiliOffsetY,    "TriggerBilibiliSearch",     "OpenBilibiliPromptUI",    "h37 w-1")
        this.AddItem("xiaohongshu",  "XiaohongshuSearcher",     ICON_Xiaohongshu, CFG_XiaohongshuOffsetX, CFG_XiaohongshuOffsetY, "TriggerXiaohongshuSearch",  "OpenXiaohongshuPromptUI", "h44 w-1", "红书")
        this.AddItem("youtube",      "YouTubeSearcher",         ICON_YouTube,     CFG_YouTubeOffsetX,     CFG_YouTubeOffsetY,     "TriggerYouTubeSearch",      "OpenYouTubePromptUI",     "h37 w-1", "▶ YT")
        this.AddItem("github",       "GithubSearcher",          ICON_Github,      CFG_GithubOffsetX,      CFG_GithubOffsetY,      "TriggerGithubSearch",       "OpenGithubPromptUI",      "h44 w-1", "GH")
        this.AddItem("google",       "GoogleSearcher",          ICON_Google,      CFG_GoogleOffsetX,      CFG_GoogleOffsetY,      "TriggerGoogleSearch",       "OpenGooglePromptUI",      "h46 w-1")
        this.AddItem("google_image", "GoogleImageSearcher",     ICON_GoogleImage, CFG_GoogleImageOffsetX, CFG_GoogleImageOffsetY, "TriggerGoogleImageSearch", "",                        "h46 w-1")
        this.AddItem("google_lens",  "GoogleLensSearcher",      ICON_GoogleLens,  CFG_GoogleLensOffsetX,  CFG_GoogleLensOffsetY,  "TriggerGoogleLensPwa",      "TriggerGoogleLensCapture", "h45 w-1", "Lens")

        ; 5. Edge 与 Firefox 悬浮搜索
        this.AddItem("edge",         "EdgeSearcher",            ICON_Edge,        CFG_EdgeOffsetX,        CFG_EdgeOffsetY,        "TriggerEdgeSearch",         "OpenEdgePromptUI",        "h44 w-1", "Edge")
        this.AddItem("firefox",      "FirefoxSearcher",         ICON_Firefox,     CFG_FirefoxOffsetX,     CFG_FirefoxOffsetY,     "TriggerFirefoxSearch",      "OpenFirefoxPromptUI",     "h44 w-1", "FF")

        ; 6. 国内三大电商比价搜索
        this.AddItem("shopping",     "ShoppingSearcher",        ICON_Shopping,    CFG_ShoppingOffsetX,    CFG_ShoppingOffsetY,    "TriggerShoppingSearch",     "OpenShoppingPromptUI",    "h42 w-1", "购")

        ; 6.1 Z-Library 电子书搜索
        this.AddItem("zlibrary",     "ZLibrarySearcher",        ICON_ZLibrary,    CFG_ZLibraryOffsetX,    CFG_ZLibraryOffsetY,    "TriggerZLibrarySearch",     "OpenZLibraryPromptUI",    "h36 w-1", "ZL")

        ; 6.2 Anna's Archive 电子书搜索
        this.AddItem("anna",         "AnnaSearcher",            ICON_Anna,        CFG_AnnaOffsetX,        CFG_AnnaOffsetY,        "TriggerAnnaSearch",         "OpenAnnaPromptUI",        "h36 w-1", "Anna")

        ; 6.3 硬件工程师元器件与芯片资料搜索 (半岛小芯 + 立创商城)
        this.AddItem("semiconductor", "SemiconductorSearcher",  ICON_Semiconductor, CFG_SemiconductorOffsetX, CFG_SemiconductorOffsetY, "TriggerSemiconductorSearch", "", "h62 w-1", "芯")

        ; 6.4 3D 数学函数绘图 (CalcPlot3D: gi + 全选 + 粘贴)
        this.AddItem("math",         "CalcPlot3DLauncher",      ICON_Math,        CFG_MathOffsetX,        CFG_MathOffsetY,        "TriggerCalcPlot3DSearch",   "TriggerCalcPlot3DNewWindow", "h44 w-1", "Math")

        ; 6.5 TI 参考设计 / PCB 搜索 (左键带 famid 过滤，右键全品类搜索，普通网页窗口打开)
        this.AddItem("pcb",          "PcbRefDesignSearcher",    ICON_Pcb,         CFG_PcbOffsetX,         CFG_PcbOffsetY,         "TriggerPcbSearch",          "TriggerPcbSearchAll",        "h44 w-1", "PCB")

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
        this.AddItem("windows_list", "MonitorWindowList",       ICON_WindowsList, CFG_WindowsListOffsetX, CFG_WindowsListOffsetY, "TriggerMonitorWindowList",  "",                              "h43 w-1", "窗口")
        this.AddItem("find",         "QuickFindLauncher",       ICON_Find,        CFG_FindOffsetX,        CFG_FindOffsetY,        "TriggerFindAction",         "TriggerFindNextAction",         "h42 w-1", "查找")
        this.AddItem("copy",         "QuickCopyLauncher",       ICON_Copy,        CFG_CopyOffsetX,        CFG_CopyOffsetY,        "TriggerCopyAction",         "TriggerSelectAllCopyAction",    "h42 w-1", "复制")
        this.AddItem("paste",        "QuickPasteLauncher",      ICON_Paste,       CFG_PasteOffsetX,       CFG_PasteOffsetY,       "TriggerPasteAction",        "TriggerSelectAllPasteAction",   "h40 w-1", "粘贴")
        this.AddItem("backspace",    "QuickBackspaceLauncher",  ICON_Backspace,   CFG_BackspaceOffsetX,   CFG_BackspaceOffsetY,   "TriggerBackspaceAction",    "TriggerSelectAllBackspaceAction", "h47 w-1", "删除")
        this.AddItem("undo",         "QuickUndoLauncher",       ICON_Undo,        CFG_UndoOffsetX,        CFG_UndoOffsetY,        "TriggerUndoAction",         "TriggerRedoAction",             "h34 w-1", "撤销")
        this.AddItem("copyq",        "CopyQLauncher",           ICON_CopyQ,       CFG_CopyQOffsetX,       CFG_CopyQOffsetY,       "TriggerCopyQ",              "",                              "h39 w-1", "CopyQ")

        ; 10.1 微信输入法快速启动
        this.AddItem("wetype",       "WeTypeLauncher",          ICON_WeType,      CFG_WeTypeOffsetX,      CFG_WeTypeOffsetY,      "TriggerWeType",             "",                        "h44 w-1", "微信")

        ; 11. 脚本暂停控制
        this.AddItem("pause",        "PauseScriptLauncher",     ICON_Pause,       CFG_PauseOffsetX,       CFG_PauseOffsetY,       "TriggerPauseScript",        "",                        "h28 w-1", "暂停")

        ; 12. 桌面全量分屏与窗口控制
        this.AddItem("maximize_win", "MaximizeHoverWindow",     ICON_Maximize,    CFG_MaximizeOffsetX,    CFG_MaximizeOffsetY,    "TriggerMaximizeWindow",     "TriggerMinimizeWindow",   "h45 w-1", "最大")
        this.AddItem("pin_window",   "TogglePinHoverWindow",    ICON_PinWindow,   CFG_PinWindowOffsetX,   CFG_PinWindowOffsetY,   "TriggerTogglePinWindow",    "",                        "h44 w-1", "钉")
        this.AddItem("show_desktop", "MinimizeMonitorWindows",  ICON_Desktop,     CFG_DesktopOffsetX,     CFG_DesktopOffsetY,     "TriggerMinimizeMonitorAll", "",                        "h42 w-1", "桌面")
        this.AddItem("tile_1",       "TileMaximizeAll",         ICON_Tile1,       CFG_Tile1OffsetX,       CFG_Tile1OffsetY,       "TriggerTile1",              "",                        "h38 w-1", "1")
        this.AddItem("tile_2",       "TileSplitTwo",            ICON_Tile2,       CFG_Tile2OffsetX,       CFG_Tile2OffsetY,       "TriggerTile2",              "",                        "h37 w-1", "2")
        this.AddItem("tile_3",       "TileSplitThree",          ICON_Tile3,       CFG_Tile3OffsetX,       CFG_Tile3OffsetY,       "TriggerTile3",              "",                        "h38 w-1", "3")
        this.AddItem("tile_4",       "TileSplitFour",           ICON_Tile4,       CFG_Tile4OffsetX,       CFG_Tile4OffsetY,       "TriggerTile4",              "",                        "h40 w-1", "4")
        this.AddItem("tile_5",       "TileStackFive",           ICON_Tile5,       CFG_Tile5OffsetX,       CFG_Tile5OffsetY,       "TriggerTile5",              "",                        "h39 w-1", "5")
        this.AddItem("tile_6",       "TileSplitSix",            ICON_Tile6,       CFG_Tile6OffsetX,       CFG_Tile6OffsetY,       "TriggerTile6",              "",                        "h36 w-1", "6")

        ; 13. VS Code 智能唤起
        this.AddItem("vscode",       "VSCodeLauncher",          ICON_VSCode,      CFG_VSCodeOffsetX,      CFG_VSCodeOffsetY,      "OpenExplorerInVSCode",      "",                        "h44 w-1", "VS")

        ; 14. 浏览器标签页快捷关闭/恢复 (支持 PWA 窗口，左键 Ctrl+W / 右键 Ctrl+Shift+T，独立 3s 保活)
        this.AddItem("close_session", "CloseBrowserTab",        ICON_CloseSession, CFG_CloseSessionOffsetX, CFG_CloseSessionOffsetY, "TriggerCloseBrowserTab", "TriggerRestoreBrowserTab", "h39 w-1", "关闭")

        ; 15. 百度网盘 PWA 独立网页窗口 (baidunetdisk.png / \ + b)
        this.AddItem("baidunetdisk", "BaiduNetdiskPWA",         ICON_BaiduNetdisk, CFG_BaiduNetdiskOffsetX, CFG_BaiduNetdiskOffsetY, "TriggerBaiduNetdiskPwa", "", "h37 w-1", "网盘")

        ; 16. 酷播影视搜索 (kubo.png：左键搜索剪贴板影视名称/为空打开首页，右键打开首页，普通浏览器新窗口)
        this.AddItem("kubo",         "KuboSearcher",            ICON_Kubo,        CFG_KuboOffsetX,        CFG_KuboOffsetY,        "TriggerKuboSearch",         "TriggerKuboHome",            "h36 w-1", "酷播")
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

        this.CaptureInvokeMousePos()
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

        this.CaptureInvokeMousePos()
        SysUtils.CalcSafeAnchor()

        g_PromptShowX := g_AnchorX
        g_PromptShowY := g_AnchorY
        g_IsPromptGuiVisible := true

        for id, item in this.items {
            if (isPureFile) {
                isTarget := (id == "prompt" || id == "gemini" || id == "claude" || id == "openai" || id == "padlock")
            } else {
                isTarget := (id == "prompt" || id == "gemini" || id == "claude" || id == "openai" || id == "wechat" || id == "google_lens" || id == "snipaste_paste" || id == "padlock")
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
        wasActive := g_FloatingGuisActive
        g_FloatingGuisActive := true
        this.currentMode     := "item"
        this.ResetBlankClickState()

        if (!wasActive || !this.hasInvokePos) {
            this.CaptureInvokeMousePos()
        }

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
        this.invokeMouseX := 0
        this.invokeMouseY := 0
        this.hasInvokePos := false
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
ShowClaudeIcon(duration := -1)       => RadialCluster.ShowItem("claude", duration)
HideClaudeIcon(*)                      => RadialCluster.HideItem("claude")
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
ShowPcbIcon(duration := -1)          => RadialCluster.ShowItem("pcb", duration)
HidePcbIcon(*)                         => RadialCluster.HideItem("pcb")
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
ShowCloseSessionIcon(duration := -1) => RadialCluster.ShowItem("close_session", duration)
HideCloseSessionIcon(*)              => RadialCluster.HideItem("close_session")
ShowBaiduNetdiskIcon(duration := -1) => RadialCluster.ShowItem("baidunetdisk", duration)
HideBaiduNetdiskIcon(*)              => RadialCluster.HideItem("baidunetdisk")
ShowKuboIcon(duration := -1)         => RadialCluster.ShowItem("kubo", duration)
HideKuboIcon(*)                      => RadialCluster.HideItem("kubo")