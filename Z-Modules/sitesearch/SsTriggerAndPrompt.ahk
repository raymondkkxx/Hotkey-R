#Requires AutoHotkey v2.0
; ==============================================================================
; 文件: Z-Modules\sitesearch\SsTriggerAndPrompt.ahk
; 说明: Gemini 历史记录、电子书网址热同步、目录变更通知旗语监听与各站点前后缀管理器 UI 调度
; ==============================================================================

class TriggerFlagWatcher {
    static validFlags       := []
    static hSuffixDir       := 0
    static hUrlDir          := 0
    static suffixRoot       := ""
    static urlDir           := ""
    static pollTimerFn      := ""
    static retrySuffixFn    := ""
    static fallbackSuffix   := false
    static fallbackUrl      := false
    static lastFallbackTick := 0
    static isCheckingSuffix := false
    static exitRegistered   := false
    static initialized      := false

    static IsValidHandle(h) => (h != 0 && h != -1)

    static NormalizeWatchDir(dirPath) {
        clean := RTrim(dirPath, "\")
        if (StrLen(clean) == 2 && SubStr(clean, 2, 1) == ":")
            clean .= "\"
        return clean
    }

    static OpenDirWatcher(dirPath, watchSubtree := false) {
        clean := this.NormalizeWatchDir(dirPath)
        if (clean == "" || !DirExist(clean))
            return 0
        ; FILE_NOTIFY_CHANGE_FILE_NAME (0x01) | FILE_NOTIFY_CHANGE_LAST_WRITE (0x10) = 0x11
        h := DllCall("Kernel32\FindFirstChangeNotificationW", "WStr", clean, "Int", watchSubtree ? 1 : 0, "UInt", 0x00000011, "Ptr")
        return this.IsValidHandle(h) ? h : 0
    }

    static CloseHandle(propName) {
        h := this.%propName%
        if this.IsValidHandle(h) {
            try DllCall("Kernel32\FindCloseChangeNotification", "Ptr", h, "Int")
        }
        this.%propName% := 0
    }

    ; 仅缓存真正配置了管理器的站点，跳过 semiconductor / math / pcb / kubo 等空条目
    static BuildValidFlagList() {
        global SITE_CONFIGS
        list := []
        for siteKey, cfg in SITE_CONFIGS {
            if !IsObject(cfg)
                continue
            if (!cfg.HasOwnProp("dir") || cfg.dir == "")
                continue
            hasPy  := cfg.HasOwnProp("py")  && cfg.py  != ""
            hasBat := cfg.HasOwnProp("bat") && cfg.bat != ""
            hasVbs := cfg.HasOwnProp("vbs") && cfg.vbs != ""
            if (!hasPy && !hasBat && !hasVbs)
                continue
            list.Push({
                key: siteKey,
                flagPath: A_ScriptDir "\Z-Python\search-info\search-add-suffix\" cfg.dir "\trigger_prompt.flag"
            })
        }
        return list
    }

    static Init() {
        global PATH_UrlReloadFlag
        this.validFlags := this.BuildValidFlagList()
        this.suffixRoot := A_ScriptDir "\Z-Python\search-info\search-add-suffix"

        urlFlagPath := IsSet(PATH_UrlReloadFlag) ? PATH_UrlReloadFlag : (A_ScriptDir "\Z-Config\url_reload.flag")
        SplitPath(urlFlagPath, , &uDir)
        this.urlDir := uDir

        if (this.pollTimerFn == "")
            this.pollTimerFn := () => TriggerFlagWatcher.Poll()
        if (this.retrySuffixFn == "")
            this.retrySuffixFn := () => TriggerFlagWatcher.CheckSuffixFlags()

        if (!this.exitRegistered) {
            OnExit((*) => TriggerFlagWatcher.Shutdown())
            this.exitRegistered := true
        }

        ; 启动时先先做一次兜底检查，处理重载前残留的待执行旗语
        CheckBookUrlHotReload()
        this.CheckSuffixFlags()

        this.CloseHandle("hSuffixDir")
        this.CloseHandle("hUrlDir")

        this.hSuffixDir     := this.OpenDirWatcher(this.suffixRoot, true)
        this.hUrlDir        := this.OpenDirWatcher(this.urlDir, false)
        this.fallbackSuffix := !this.IsValidHandle(this.hSuffixDir)
        this.fallbackUrl    := !this.IsValidHandle(this.hUrlDir)
        this.lastFallbackTick := A_TickCount
        this.initialized    := true

        ; 空闲期间仅执行内存级 WaitForSingleObject(h, 0)，不触碰磁盘 FileExist
        SetTimer(this.pollTimerFn, 150)
    }

    static EnsureActive() {
        if (!this.initialized) {
            this.Init()
            return
        }
        if (!this.IsValidHandle(this.hSuffixDir)) {
            this.hSuffixDir := this.OpenDirWatcher(this.suffixRoot, true)
            this.fallbackSuffix := !this.IsValidHandle(this.hSuffixDir)
        }
        if (!this.IsValidHandle(this.hUrlDir)) {
            this.hUrlDir := this.OpenDirWatcher(this.urlDir, false)
            this.fallbackUrl := !this.IsValidHandle(this.hUrlDir)
        }
    }

    static Shutdown() {
        if (this.pollTimerFn != "")
            try SetTimer(this.pollTimerFn, 0)
        if (this.retrySuffixFn != "")
            try SetTimer(this.retrySuffixFn, 0)
        this.CloseHandle("hSuffixDir")
        this.CloseHandle("hUrlDir")
        this.initialized := false
    }

    static Poll() {
        ; 1. 检查各站点前后缀管理器目录变更通知
        if this.IsValidHandle(this.hSuffixDir) {
            res := DllCall("Kernel32\WaitForSingleObject", "Ptr", this.hSuffixDir, "UInt", 0, "UInt")
            if (res == 0) {
                ; 先重武装再扫盘，避免并发写入在扫盘瞬间丢失事件
                if !DllCall("Kernel32\FindNextChangeNotification", "Ptr", this.hSuffixDir, "Int") {
                    this.CloseHandle("hSuffixDir")
                    this.fallbackSuffix := true
                }
                this.CheckSuffixFlags()
            } else if (res == 0xFFFFFFFF) {
                this.CloseHandle("hSuffixDir")
                this.fallbackSuffix := true
            }
        }

        ; 2. 检查电子书网址热同步目录变更通知
        if this.IsValidHandle(this.hUrlDir) {
            res := DllCall("Kernel32\WaitForSingleObject", "Ptr", this.hUrlDir, "UInt", 0, "UInt")
            if (res == 0) {
                if !DllCall("Kernel32\FindNextChangeNotification", "Ptr", this.hUrlDir, "Int") {
                    this.CloseHandle("hUrlDir")
                    this.fallbackUrl := true
                }
                CheckBookUrlHotReload()
            } else if (res == 0xFFFFFFFF) {
                this.CloseHandle("hUrlDir")
                this.fallbackUrl := true
            }
        }

        ; 3. 仅在目录通知句柄不可用（例如目录尚未创建）时低频降级检查并尝试自愈升级
        if ((this.fallbackSuffix || this.fallbackUrl) && (A_TickCount - this.lastFallbackTick >= 1000)) {
            this.lastFallbackTick := A_TickCount
            if (this.fallbackSuffix) {
                hNew := this.OpenDirWatcher(this.suffixRoot, true)
                if this.IsValidHandle(hNew) {
                    this.hSuffixDir := hNew
                    this.fallbackSuffix := false
                    this.CheckSuffixFlags()
                } else if DirExist(this.suffixRoot) {
                    this.CheckSuffixFlags()
                }
            }
            if (this.fallbackUrl) {
                hNew := this.OpenDirWatcher(this.urlDir, false)
                if this.IsValidHandle(hNew) {
                    this.hUrlDir := hNew
                    this.fallbackUrl := false
                    CheckBookUrlHotReload()
                } else if (this.urlDir != "" && DirExist(this.urlDir)) {
                    CheckBookUrlHotReload()
                }
            }
        }
    }

    static CheckSuffixFlags() {
        global g_LastCopiedText, g_IsTextReady
        if (this.isCheckingSuffix)
            return

        if (this.validFlags.Length == 0)
            this.validFlags := this.BuildValidFlagList()

        this.isCheckingSuffix := true
        shouldRetry := false
        try {
            for entry in this.validFlags {
                if !FileExist(entry.flagPath)
                    continue

                deleted := false
                try {
                    FileDelete(entry.flagPath)
                    deleted := true
                }

                clipText := Trim(SysUtils.SafeGetClipboard(), " `t`r`n")
                if (clipText != "") {
                    g_LastCopiedText := clipText
                    g_IsTextReady    := true
                }

                targetText := Trim(g_LastCopiedText != "" ? g_LastCopiedText : SysUtils.SafeGetClipboard(), " `t`r`n")
                if (targetText == "") {
                    SysUtils.ShowTip("✅ 已设为激活状态（剪贴板为空，未触发跳转）", 1500)
                    shouldRetry := deleted
                    return
                }

                shouldRetry := deleted
                switch entry.key {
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
                    case "google-scholar":
                        TriggerGoogleScholarSearch()
                    default:
                        ExecuteSiteSearch(entry.key)
                }
                break
            }
        } finally {
            this.isCheckingSuffix := false
            ; 仅在刚成功消费一个旗语后单次补检 50ms，避免多站点同时触发时遗漏
            if (shouldRetry && this.retrySuffixFn != "")
                SetTimer(this.retrySuffixFn, -50)
        }
    }
}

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
    ; 兼容创建与写入分两步完成的非原子操作，避免通知到达瞬间读到空文件
    if (Trim(content, " `t`r`n") == "") {
        Sleep(25)
        try content := FileRead(flagPath, "UTF-8")
    }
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
            updatedMsgs.Push("WeLib -> " . cleanRoot)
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

InitTriggerFlagWatcher() => TriggerFlagWatcher.Init()

CheckGeminiTriggerFlag() {
    CheckBookUrlHotReload()
    TriggerFlagWatcher.CheckSuffixFlags()
}

OpenSitePromptManager(siteKey) {
    global SITE_CONFIGS
    RadialCluster.HideAll()
    if !SITE_CONFIGS.Has(siteKey)
        return
    cfg := SITE_CONFIGS[siteKey]
    if !IsObject(cfg)
        return

    hasPy  := cfg.HasOwnProp("py")  && cfg.py  != ""
    hasBat := cfg.HasOwnProp("bat") && cfg.bat != ""
    hasVbs := cfg.HasOwnProp("vbs") && cfg.vbs != ""
    if (!cfg.HasOwnProp("dir") || cfg.dir == "" || (!hasPy && !hasBat && !hasVbs)) {
        SysUtils.ShowTip("ℹ " . (cfg.HasOwnProp("name") ? cfg.name : siteKey) . " 无需配置前后缀管理器", 1500)
        return
    }

    TriggerFlagWatcher.EnsureActive()
    workDir := A_ScriptDir "\Z-Python\search-info\search-add-suffix\" cfg.dir "\"

    vbsPath := cfg.HasOwnProp("vbs") ? cfg.vbs : (workDir "run_" cfg.dir "_manager.vbs")
    if (vbsPath != "" && FileExist(vbsPath)) {
        Run('wscript.exe "' vbsPath '"', workDir)
        return
    }

    if (cfg.HasOwnProp("bat") && cfg.bat != "" && FileExist(cfg.bat)) {
        Run('cmd.exe /c start "" "' cfg.bat '"', workDir, "Hide")
        return
    }

    if (cfg.HasOwnProp("py") && cfg.py != "" && FileExist(cfg.py)) {
        Run('pythonw.exe "' cfg.py '"', workDir)
        return
    }

    MsgBox("找不到 " cfg.name " 提示词管理器：`n" (cfg.HasOwnProp("py") ? cfg.py : ""), "缺少文件")
}

OpenQuickAllPromptUI(*)      => OpenSitePromptManager("quick-all")
OpenGeminiPromptUI(*)        => OpenSitePromptManager("gemini")
OpenDouYinPromptUI(*)        => OpenSitePromptManager("douyin")
OpenTikTokPromptUI(*)        => OpenSitePromptManager("tiktok")
OpenXPromptUI(*)             => OpenSitePromptManager("x")
OpenRedditPromptUI(*)        => OpenSitePromptManager("reddit")
OpenBilibiliPromptUI(*)      => OpenSitePromptManager("bilibili")
OpenXiaohongshuPromptUI(*)   => OpenSitePromptManager("xiaohongshu")
OpenYouTubePromptUI(*)       => OpenSitePromptManager("youtube")
OpenGithubPromptUI(*)        => OpenSitePromptManager("github")
OpenGooglePromptUI(*)        => OpenSitePromptManager("google")
OpenGoogleScholarPromptUI(*) => OpenSitePromptManager("google-scholar")
OpenZhihuPromptUI(*)         => OpenSitePromptManager("zhihu")
OpenEdgePromptUI(*)          => OpenSitePromptManager("edge")
OpenFirefoxPromptUI(*)       => OpenSitePromptManager("firefox")
OpenShoppingPromptUI(*)      => OpenSitePromptManager("shopping")
OpenZLibraryPromptUI(*)      => OpenSitePromptManager("zlibrary")
OpenAnnaPromptUI(*)          => OpenSitePromptManager("anna")
OpenPromptUI(*)              => OpenSitePromptManager("gemini")