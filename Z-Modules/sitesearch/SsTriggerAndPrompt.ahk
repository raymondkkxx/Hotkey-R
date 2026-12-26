#Requires AutoHotkey v2.0
; ==============================================================================
; 文件: Z-Modules\sitesearch\SsTriggerAndPrompt.ahk
; 说明: Gemini 历史记录、电子书网址热同步、旗语文件轮询与各站点前后缀管理器 UI 调度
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

CheckGeminiTriggerFlag() {
    global SITE_CONFIGS, g_LastCopiedText, g_IsTextReady

    ; 优先检测 Python 面板触发的 Z-Library / Anna(WeLib) 网址热同步旗语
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