#Requires AutoHotkey v2.0
; ==============================================================================
; 文件: Z-Modules\browser\KuboSearch.ahk
; 说明: 影视多站点聚合搜索 (kubo.png) 独立普通浏览器窗口调度模块
;       同一个普通浏览器新窗口 (--new-window) 同时打开酷播 + Vidhub：
;       - 左键：搜索剪贴板/最近划词影视名称，为空时打开两个站点首页
;       - 右键：直接打开两个站点首页
; ==============================================================================

class KuboSearch {
    static isBusy := false

    ; --- 返回需要在同一个普通浏览器窗口中同时打开的影视站点列表 ---
    ; {q} 会被替换为 UTF-8 URL 编码后的关键词；为空时打开 homeUrl
    static GetSites() {
        global URL_Kubo, URL_KuboSearch, URL_Vidhub, URL_VidhubSearch

        kuboHome := (IsSet(URL_Kubo) && URL_Kubo != "") ? URL_Kubo : "https://kubb.tv/"
        kuboSearch := (IsSet(URL_KuboSearch) && URL_KuboSearch != "")
            ? URL_KuboSearch
            : (RTrim(kuboHome, "/") . "/search/{q}")

        vidhubHome := (IsSet(URL_Vidhub) && URL_Vidhub != "") ? URL_Vidhub : "https://vidhub.cc/"
        vidhubSearch := (IsSet(URL_VidhubSearch) && URL_VidhubSearch != "")
            ? URL_VidhubSearch
            : (RTrim(vidhubHome, "/") . "/vodsearch/-------------.html?wd={q}")

        return [
            {
                name: "酷播",
                searchUrl: kuboSearch,
                homeUrl: kuboHome
            },
            {
                name: "Vidhub",
                searchUrl: vidhubSearch,
                homeUrl: vidhubHome
            }
        ]
    }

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

    ; --- 拼接多站点命令行 URL 参数 (同一个窗口多标签打开) ---
    static BuildUrlArgs(encodedQuery := "") {
        urlArgs := ""
        for site in this.GetSites() {
            targetUrl := (encodedQuery != "")
                ? StrReplace(site.searchUrl, "{q}", encodedQuery)
                : site.homeUrl
            urlArgs .= ' "' . targetUrl . '"'
        }
        return urlArgs
    }

    ; --- 内部方法：使用普通浏览器新窗口 (--new-window，不加 --app) 同时打开全部站点 ---
    static OpenSitesWindow(encodedQuery := "", keyword := "", fromEmptyClip := false) {
        browserExe := this.ResolveBrowserExe()
        urlArgs := this.BuildUrlArgs(encodedQuery)
        newWinFlag := InStr(browserExe, "firefox.exe") ? "-new-window" : "--new-window"

        try {
            Run('"' . browserExe . '" ' . newWinFlag . urlArgs)
            if (encodedQuery != "") {
                preview := (StrLen(keyword) > 28) ? (SubStr(keyword, 1, 28) . "…") : keyword
                SysUtils.ShowTip("🎬 影视搜索（酷播 + Vidhub）：" . preview, 1600)
            } else {
                tipMsg := fromEmptyClip
                    ? "🎬 剪贴板为空，已打开酷播 & Vidhub 首页"
                    : "🎬 已打开酷播 & Vidhub 首页"
                SysUtils.ShowTip(tipMsg, 1600)
            }
        } catch as err {
            SysUtils.ShowTip("❌ 启动浏览器打开影视站点失败：" . err.Message, 2200)
        }
    }

    ; --- 右键入口：直接打开酷播 & Vidhub 首页 ---
    static OpenHome(*) {
        RadialCluster.HideAll()

        if (this.isBusy)
            return

        this.isBusy := true
        try {
            this.OpenSitesWindow("", "", false)
        } finally {
            this.isBusy := false
        }
    }

    ; --- 左键主调度入口：在同一个普通浏览器新窗口同时搜索酷播 + Vidhub ---
    static Execute(*) {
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
                this.OpenSitesWindow("", "", true)
                return
            }

            encoded := SysUtils.UriEncode(keyword)
            this.OpenSitesWindow(encoded, keyword, false)
        } finally {
            this.isBusy := false
        }
    }
}

; ==============================================================================
;           【全局悬浮图标回调入口】
; ==============================================================================
TriggerKuboSearch(*) => KuboSearch.Execute()
TriggerKuboHome(*)   => KuboSearch.OpenHome()