#Requires AutoHotkey v2.0
; ==============================================================================
; 文件: Z-Modules\browser\AzSearch.ahk
; 说明: AZNude 站点搜索 (az.png) 独立普通浏览器窗口调度模块
;       - 左键：搜索剪贴板/最近划词文本 (https://www.aznude.com/search.html?q={q})，为空时打开首页
;       - 右键：直接打开首页 (https://www.aznude.com/)
; ==============================================================================

class AzSearch {
    static isBusy := false

    ; --- 提取剪贴板 / 最近划词文本 (兼容多行收敛与图片剪贴板拦截) ---
    static ExtractSearchKeyword(&isImageOnly := false) {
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

        keyword := RegExReplace(trimmed, "[\r\n\t]+", " ")
        keyword := RegExReplace(keyword, "\s{2,}", " ")
        keyword := Trim(keyword, " ")

        if (StrLen(keyword) > 200)
            keyword := SubStr(keyword, 1, 200)

        return keyword
    }

    ; --- 解析用于普通网页窗口打开的浏览器可执行路径 (Chrome 优先，Edge 兜底) ---
    static ResolveBrowserExe() {
        global PATH_Chrome, PATH_Edge
        if (IsSet(PATH_Chrome) && PATH_Chrome != "" && FileExist(PATH_Chrome))
            return PATH_Chrome

        chromeCandidates := [
            EnvGet("LOCALAPPDATA") "\Google\Chrome\Application\chrome.exe",
            A_ProgramFiles "\Google\Chrome\Application\chrome.exe",
            EnvGet("ProgramFiles(x86)") "\Google\Chrome\Application\chrome.exe"
        ]
        for p in chromeCandidates {
            if (p != "" && FileExist(p))
                return p
        }

        if (IsSet(PATH_Edge) && PATH_Edge != "" && FileExist(PATH_Edge))
            return PATH_Edge

        return "chrome.exe"
    }

    ; --- 构建搜索 URL (UTF-8 URL 编码) ---
    static BuildSearchUrl(keyword) {
        global URL_Az, URL_AzSearch
        encoded := SysUtils.UriEncode(keyword)

        if (IsSet(URL_AzSearch) && URL_AzSearch != "")
            return StrReplace(URL_AzSearch, "{q}", encoded)

        baseUrl := (IsSet(URL_Az) && URL_Az != "")
            ? RTrim(URL_Az, "/")
            : "https://www.aznude.com"
        return baseUrl . "/search.html?q=" . encoded
    }

    ; --- 内部方法：使用普通浏览器新窗口 (--new-window，不加 --app) 打开目标地址 ---
    static OpenUrlWindow(targetUrl, tipText) {
        browserExe := this.ResolveBrowserExe()
        newWinFlag := InStr(StrLower(browserExe), "firefox.exe") ? "-new-window" : "--new-window"

        try {
            Run('"' . browserExe . '" ' . newWinFlag . ' "' . targetUrl . '"')
            SysUtils.ShowTip(tipText, 1600)
        } catch as err {
            SysUtils.ShowTip("❌ 启动浏览器打开 AZNude 失败：" . err.Message, 2200)
        }
    }

    ; --- 右键入口：直接打开 AZNude 首页 ---
    static OpenHome(*) {
        global URL_Az
        RadialCluster.HideAll()

        if (this.isBusy)
            return

        this.isBusy := true
        try {
            homeUrl := (IsSet(URL_Az) && URL_Az != "") ? URL_Az : "https://www.aznude.com/"
            this.OpenUrlWindow(homeUrl, "🔎 已打开 AZNude 首页")
        } finally {
            this.isBusy := false
        }
    }

    ; --- 左键主调度入口：在普通浏览器新窗口执行搜索 ---
    static Execute(*) {
        global URL_Az
        RadialCluster.HideAll()

        if (this.isBusy)
            return

        isImageOnly := false
        keyword := this.ExtractSearchKeyword(&isImageOnly)
        if (keyword == "" && isImageOnly) {
            SysUtils.ShowTip("⚠️ 当前剪贴板为图片，无可用搜索文本", 1500)
            return
        }

        this.isBusy := true
        try {
            if (keyword == "") {
                homeUrl := (IsSet(URL_Az) && URL_Az != "") ? URL_Az : "https://www.aznude.com/"
                this.OpenUrlWindow(homeUrl, "🔎 剪贴板为空，已打开 AZNude 首页")
                return
            }

            targetUrl := this.BuildSearchUrl(keyword)
            preview := (StrLen(keyword) > 28) ? (SubStr(keyword, 1, 28) . "…") : keyword
            this.OpenUrlWindow(targetUrl, "🔎 AZNude 搜索：" . preview)
        } finally {
            this.isBusy := false
        }
    }
}

; ==============================================================================
;           【全局悬浮图标回调入口】
; ==============================================================================
TriggerAzSearch(*) => AzSearch.Execute()
TriggerAzHome(*)   => AzSearch.OpenHome()