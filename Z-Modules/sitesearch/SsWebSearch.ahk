#Requires AutoHotkey v2.0
; ==============================================================================
; 文件: Z-Modules\sitesearch\SsWebSearch.ahk
; 说明: 聚合搜索、电商比价、单站搜索、Edge/Firefox、Google 图片/学术+知网、Z-Library/WeLib 与 YouGlish
; ==============================================================================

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

TriggerGoogleScholarSearch(*) {
    global g_LastCopiedText, PATH_Chrome
    global URL_GoogleScholar, URL_GoogleScholarSearch, PATH_GoogleScholarActivePrompt
    global URL_Cnki, URL_CnkiSearch
    RadialCluster.HideAll()

    clipText := Trim(SysUtils.SafeGetClipboard(), " `t`r`n")
    rawText := (clipText != "") ? clipText : Trim(g_LastCopiedText, " `t`r`n")

    scholarHome := (IsSet(URL_GoogleScholar) && URL_GoogleScholar != "")
        ? URL_GoogleScholar
        : "https://scholar.google.com/"
    scholarTpl := (IsSet(URL_GoogleScholarSearch) && URL_GoogleScholarSearch != "")
        ? URL_GoogleScholarSearch
        : "https://scholar.google.com/scholar?hl=en&as_sdt=0%2C5&q={q}"

    cnkiHome := (IsSet(URL_Cnki) && URL_Cnki != "")
        ? URL_Cnki
        : "https://www.cnki.net/"
    cnkiTpl := (IsSet(URL_CnkiSearch) && URL_CnkiSearch != "")
        ? URL_CnkiSearch
        : "https://kns.cnki.net/kns8s/defaultresult/index?crossids=YSTT4HG0%2CLSTPFY1C%2CEMRPGLPA%2CJUP3MUPD%2CMPMFIG1A%2CWQ0UVIAA%2CBLZOG7CK%2CPWFIRAGL%2CNLBO1Z6R%2CNN3FJMUV&korder=SU&kw={q}"

    browserExe := FileExist(PATH_Chrome) ? ('"' PATH_Chrome '"') : "chrome.exe"

    if (rawText == "") {
        try {
            Run(browserExe . ' --new-window "' . scholarHome . '" "' . cnkiHome . '"')
            SysUtils.ShowTip("🎓 剪贴板为空，已打开 Google Scholar & 中国知网首页", 1600)
        } catch as err {
            SysUtils.ShowTip("❌ 打开 Google Scholar / 中国知网失败: " . err.Message, 2200)
        }
        return
    }

    template := (IsSet(PATH_GoogleScholarActivePrompt) && FileExist(PATH_GoogleScholarActivePrompt))
        ? Trim(FileRead(PATH_GoogleScholarActivePrompt, "UTF-8"), " `t`r`n")
        : "{text}"
    if (template == "")
        template := "{text}"

    finalQuery := InStr(template, "{text}")
        ? StrReplace(template, "{text}", rawText)
        : (rawText . " " . template)
    finalQuery := Trim(RegExReplace(finalQuery, "\s+", " "))
    if (finalQuery == "")
        finalQuery := rawText

    ; 若前后缀含 Google 专属语法 (site:/filetype:/allintitle:/大写 OR 等)，知网侧自动回退为原始关键词
    affixOnly := StrReplace(template, "{text}", "")
    hasGoogleOnlySyntax := RegExMatch(affixOnly, "i)(^|[\s(])(site|filetype|ext|allintitle|intitle|inurl|allinurl|intext|allintext|author|source|related):|(?-i:\bOR\b)")
    cnkiQuery := hasGoogleOnlySyntax ? rawText : finalQuery

    scholarUrl := StrReplace(scholarTpl, "{q}", SysUtils.UriEncode(finalQuery))
    cnkiUrl    := StrReplace(cnkiTpl, "{q}", SysUtils.UriEncode(cnkiQuery))

    try {
        Run(browserExe . ' --new-window "' . scholarUrl . '" "' . cnkiUrl . '"')
        preview := (StrLen(rawText) > 24) ? (SubStr(rawText, 1, 24) . "…") : rawText
        tipMsg := hasGoogleOnlySyntax
            ? ("🎓 学术搜索（知网已用原词）：" . preview)
            : ("🎓 学术搜索（Scholar + 知网）：" . preview)
        SysUtils.ShowTip(tipMsg, 1600)
    } catch as err {
        SysUtils.ShowTip("❌ 打开 Google Scholar / 中国知网搜索失败: " . err.Message, 2500)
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

    baseUrl := (IsSet(URL_Anna) && URL_Anna != "") ? RTrim(URL_Anna, "/") : "https://welib.gl"
    browserExe := FileExist(PATH_Chrome) ? ('"' PATH_Chrome '"') : "chrome.exe"

    if (rawText == "") {
        try {
            Run(browserExe . ' --new-window "' . baseUrl . '/"')
            SysUtils.ShowTip("🏛️ 剪贴板为空，已直接打开 WeLib 首页", 1500)
        } catch as err {
            SysUtils.ShowTip("❌ 打开 WeLib 失败: " . err.Message, 2000)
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
        SysUtils.ShowTip("❌ 打开 WeLib 搜索失败: " . err.Message, 2500)
    }
}

OpenAnnaHome(*) {
    global URL_Anna
    RadialCluster.HideAll()
    targetUrl := (IsSet(URL_Anna) && URL_Anna != "") ? URL_Anna : "https://welib.gl/"
    RunChromePWA(targetUrl)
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