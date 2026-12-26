#Requires AutoHotkey v2.0
; ==============================================================================
; 文件: Z-Modules\browser\SemiconductorSearch.ahk
; 说明: 硬件工程师专属元器件与芯片资料多站点普通窗口聚合搜索 (半岛小芯 + 立创商城)
; ==============================================================================

class SemiconductorSearch {
    ; --- 返回需要在一个普通浏览器窗口中同时打开的硬件资料站点列表 ---
    ; {q} 会被替换为 URL 编码后的剪贴板关键词；剪贴板为空时自动打开 homeUrl
    static GetSites() {
        global URL_Semiee, URL_Szlcsc
        semieeHome := (IsSet(URL_Semiee) && URL_Semiee != "") ? URL_Semiee : "https://www.semiee.com/"
        szlcscHome := (IsSet(URL_Szlcsc) && URL_Szlcsc != "") ? URL_Szlcsc : "https://www.szlcsc.com/"

        return [
            {
                name: "半岛小芯",
                searchUrl: "https://www.semiee.com/search?searchModel={q}",
                homeUrl: semieeHome
            },
            {
                name: "立创商城",
                searchUrl: "https://so.szlcsc.com/global.html?k={q}",
                homeUrl: szlcscHome
            }
        ]
    }

    ; --- 获取并清洗剪贴板搜索关键词 ---
    static GetSearchQuery() {
        global g_LastCopiedText
        rawText := Trim(SysUtils.SafeGetClipboard(), " `t`r`n")
        if (rawText == "" && IsSet(g_LastCopiedText) && g_LastCopiedText != "") {
            rawText := Trim(g_LastCopiedText, " `t`r`n")
        }
        ; 将多行换行与连续空白归一化为单个空格，避免型号换行导致 URL 异常
        cleanText := RegExReplace(rawText, "\s+", " ")
        return Trim(cleanText)
    }

    ; --- 解析普通桌面浏览器可执行文件路径 ---
    static ResolveBrowserExe() {
        global PATH_Chrome, PATH_Edge
        if (IsSet(PATH_Chrome) && PATH_Chrome != "" && FileExist(PATH_Chrome))
            return PATH_Chrome

        candidates := [
            EnvGet("LOCALAPPDATA") "\Google\Chrome\Application\chrome.exe",
            EnvGet("ProgramFiles") "\Google\Chrome\Application\chrome.exe",
            EnvGet("ProgramFiles(x86)") "\Google\Chrome\Application\chrome.exe",
            (IsSet(PATH_Edge) ? PATH_Edge : ""),
            EnvGet("ProgramFiles(x86)") "\Microsoft\Edge\Application\msedge.exe",
            EnvGet("ProgramFiles") "\Microsoft\Edge\Application\msedge.exe"
        ]
        for p in candidates {
            if (p != "" && FileExist(p))
                return p
        }
        return ""
    }

    ; --- 在单个普通浏览器窗口中打开全部配置网页并执行搜索 ---
    static SearchFromClipboard(*) {
        RadialCluster.HideAll()

        browserExe := this.ResolveBrowserExe()
        if (browserExe == "") {
            SysUtils.ShowTip("❌ 未找到可用的 Chrome / Edge 浏览器", -2200)
            return
        }

        query := this.GetSearchQuery()
        encodedQuery := (query != "") ? SysUtils.UriEncode(query) : ""

        urlArgs := ""
        for site in this.GetSites() {
            targetUrl := (encodedQuery != "")
                ? StrReplace(site.searchUrl, "{q}", encodedQuery)
                : site.homeUrl
            urlArgs .= ' "' . targetUrl . '"'
        }

        newWinFlag := InStr(browserExe, "firefox.exe") ? "-new-window" : "--new-window"

        try {
            Run('"' . browserExe . '" ' . newWinFlag . urlArgs)
            if (query != "") {
                preview := (StrLen(query) > 28) ? (SubStr(query, 1, 28) . "...") : query
                SysUtils.ShowTip("🔌 硬件资料检索：" . preview, 1600)
            } else {
                SysUtils.ShowTip("🔌 已打开半岛小芯 & 立创商城首页", 1600)
            }
        } catch as err {
            SysUtils.ShowTip("❌ 打开硬件检索窗口失败：" . err.Message, -2200)
        }
    }
}

; 供 RadialCluster 与 PinnedClusterManager 调用的全局触发入口
TriggerSemiconductorSearch(*) => SemiconductorSearch.SearchFromClipboard()