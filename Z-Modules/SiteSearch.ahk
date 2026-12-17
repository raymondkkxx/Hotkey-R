#Requires AutoHotkey v2.0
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
;   【Claude (cladue.png) 悬浮图标：完全复刻 Gemini 左键当前窗口 / 右键新窗口投递】
; ==============================================================================

TriggerClaudeUpload(*) {
    global g_IsImageReady, g_IsTextReady, g_SavedImageClip, g_LastImageCopyTime, g_LastCopiedText, URL_Claude, PATH_Chrome
    RadialCluster.HideAll()
    g_IsImageReady := false
    g_IsTextReady  := false
    
    try {
        SendEvent("{Blind}{Ctrl Up}{Shift Up}{Alt Up}{LWin Up}{RWin Up}")
        Sleep(30)

        oldMode := A_TitleMatchMode
        SetTitleMatchMode(2)
        targetTitle := "Claude"
        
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
            Run(browserExe ' --app="' URL_Claude '"')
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
        MsgBox("无法启动或投递至 Claude：`n" . err.Message, "启动错误")
    }
}

TriggerClaudeUploadNewWindow(customText := "", autoSend := false) {
    global g_LastCopiedText, g_SavedImageClip, g_LastImageCopyTime, g_IsImageReady, g_IsTextReady, URL_Claude, PATH_Chrome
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
        for hwnd in WinGetList("Claude")
            existingWins[hwnd] := true
    }

    browserExe := FileExist(PATH_Chrome) ? ('"' PATH_Chrome '"') : "chrome.exe"
    try {
        Run(browserExe ' --new-window --app="' URL_Claude '"')
    } catch as err {
        MsgBox("无法启动 Claude，请检查路径。`n" . URL_Claude, "启动错误")
        return
    }

    newHwnd := 0
    startTime := A_TickCount
    while (A_TickCount - startTime < 10000) {
        try {
            for hwnd in WinGetList("Claude") {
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
        SysUtils.ShowTip("打开 Claude 新窗口超时，请重试。", 2000)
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
