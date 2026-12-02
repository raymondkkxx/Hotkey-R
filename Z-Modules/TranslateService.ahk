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