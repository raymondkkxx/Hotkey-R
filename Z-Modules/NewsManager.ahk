#Requires AutoHotkey v2.0
; ==============================================================================
; 文件: Z-Modules\NewsManager.ahk
; 说明: 新闻网站集合管理器 AHK 桥接引擎 (端口 127.0.0.1:15061)
;       - 左键图标：优先请求本地 HTTP /open，服务未就绪时直接解析 sites.json 用普通网页窗口批量打开
;       - 右键图标：呼出独立新闻管理面板并定位到对应分类文件夹
;       - 启动时以 --background 非阻塞预热，配合 30s 冷却防重复拉起
; ==============================================================================

class NewsManager {
    static lastServerLaunchTick := 0
    static serverLaunchCooldown := 30000
    static isOpening            := false

    static GetPort() {
        global PORT_NewsManager
        return IsSet(PORT_NewsManager) ? PORT_NewsManager : "15061"
    }

    static GetNewsDir() {
        global PATH_NewsDir
        return (IsSet(PATH_NewsDir) && PATH_NewsDir != "") ? PATH_NewsDir : (A_ScriptDir "\Z-Modules\news")
    }

    static GetConfigFile() {
        global PATH_NewsConfig
        return (IsSet(PATH_NewsConfig) && PATH_NewsConfig != "") ? PATH_NewsConfig : (this.GetNewsDir() "\news_config.json")
    }

    static GetServerScript() {
        global APP_NewsManagerPy
        return (IsSet(APP_NewsManagerPy) && APP_NewsManagerPy != "") ? APP_NewsManagerPy : (this.GetNewsDir() "\news_manager.py")
    }

    static NormalizeCategoryId(catId := "tech") {
        cid := StrLower(Trim(String(catId), " `t`r`n"))
        if (cid != "" && RegExMatch(cid, "^[a-z0-9][a-z0-9_-]*$"))
            return cid
        return ""
    }

    ; --- 呼出新闻管理面板 (可指定默认选中的分类或直接展开 setting 面板) ---
    static Show(catId := "", openSetting := false) {
        global PATH_NewsManagerVbs
        RadialCluster.HideAll()

        cid := (catId != "") ? this.NormalizeCategoryId(catId) : ""
        port := this.GetPort()

        oldCoord := A_CoordModeMouse
        CoordMode("Mouse", "Screen")
        MouseGetPos(&mX, &mY)
        CoordMode("Mouse", oldCoord)

        endpoint := openSetting ? "/setting" : "/show"
        payload := '{"category": "' . HttpHelper.EscapeJson(cid) . '", "x": ' . mX . ', "y": ' . mY . '}'

        DllCall("User32\AllowSetForegroundWindow", "Int", -1)
        res := HttpHelper.PostJson("http://127.0.0.1:" . port . endpoint, payload, false, 200)
        if (res != "" && InStr(res, "OK"))
            return true

        if this.EnsureServerRunning(true) {
            res2 := HttpHelper.PostJson("http://127.0.0.1:" . port . endpoint, payload, false, 450)
            if (res2 != "" && InStr(res2, "OK"))
                return true
        }

        ; 最终兜底：直接通过 VBS 或 pythonw 拉起前台面板
        serverScript := this.GetServerScript()
        SplitPath(serverScript, , &workDir)
        argStr := openSetting ? "--setting" : "--show"
        if (cid != "")
            argStr .= ' --category "' . cid . '"'

        vbsPath := (IsSet(PATH_NewsManagerVbs) && PATH_NewsManagerVbs != "")
            ? PATH_NewsManagerVbs
            : (this.GetNewsDir() "\run_news_manager.vbs")
        if FileExist(vbsPath) {
            try {
                Run('wscript.exe "' . vbsPath . '" ' . argStr, workDir)
                return true
            }
        }

        if FileExist(serverScript) {
            pywExe := SysUtils.ResolveValidPythonw(workDir)
            try {
                Run('"' . pywExe . '" "' . serverScript . '" ' . argStr, workDir, "Hide")
                return true
            }
        }

        SysUtils.ShowTip("⚠️ 新闻管理面板服务未响应 (端口 " . port . ")", -2000)
        return false
    }

    ; --- 用普通浏览器窗口打开指定分类下全部已启用的新闻网站 ---
    static OpenCategory(catId := "tech") {
        RadialCluster.HideAll()

        if (this.isOpening)
            return

        cid := this.NormalizeCategoryId(catId)
        if (cid == "")
            cid := "tech"

        this.isOpening := true
        try {
            port := this.GetPort()
            payload := '{"category": "' . HttpHelper.EscapeJson(cid) . '"}'
            res := HttpHelper.PostJson("http://127.0.0.1:" . port . "/open", payload, false, 200)
            if (res != "" && InStr(res, "OK"))
                return

            ; 服务未就绪时由 AHK 直接解析 sites.json 秒开，并异步预热后台服务
            this.OpenCategoryDirect(cid)
            SetTimer(() => NewsManager.EnsureServerRunning(false), -50)
        } finally {
            this.isOpening := false
        }
    }

    ; --- 直接读取 Z-Modules\news\<catId>\sites.json 并在普通网页窗口批量打开 ---
    static OpenCategoryDirect(catId := "tech") {
        sitesFile := this.GetNewsDir() "\" catId "\sites.json"
        if !FileExist(sitesFile) {
            SysUtils.ShowTip("⚠️ 未找到新闻分类配置：`n" . sitesFile, 2200)
            return false
        }

        content := ""
        try content := FileRead(sitesFile, "UTF-8")
        if (Trim(content, " `t`r`n") == "") {
            SysUtils.ShowTip("⚠️ 新闻分类配置为空：" . catId, 2000)
            return false
        }

        defaultBrowser := this.LoadDefaultBrowser()
        parsed := this.ParseSitesJson(content, catId, defaultBrowser)
        if (parsed.urls.Length == 0) {
            SysUtils.ShowTip("⚠️ 分类 [" . parsed.name . "] 下没有已启用的有效网站", 2000)
            return false
        }

        browserExe := this.ResolveBrowserExe(parsed.browser)
        if (browserExe == "") {
            SysUtils.ShowTip("❌ 未在系统中找到可用的 Chrome / Edge / Firefox 浏览器", 2200)
            return false
        }

        urlArgs := ""
        for u in parsed.urls {
            safeUrl := StrReplace(u, '"', "%22")
            urlArgs .= ' "' . safeUrl . '"'
        }

        newWinFlag := InStr(StrLower(browserExe), "firefox.exe") ? "-new-window" : "--new-window"
        try {
            Run('"' . browserExe . '" ' . newWinFlag . urlArgs)
            SysUtils.ShowTip("📰 已在普通网页窗口打开 [" . parsed.name . "] 的 " . parsed.urls.Length . " 个网站", 1800)
            return true
        } catch as err {
            SysUtils.ShowTip("❌ 打开新闻网站失败：" . err.Message, 2200)
            return false
        }
    }

    static LoadDefaultBrowser() {
        cfgFile := this.GetConfigFile()
        if !FileExist(cfgFile)
            return "chrome"

        content := ""
        try content := FileRead(cfgFile, "UTF-8")
        if (content == "")
            return "chrome"

        if RegExMatch(content, 'i)"default_browser"\s*:\s*"(chrome|edge|firefox)"', &m)
            return StrLower(m[1])
        return "chrome"
    }

    static ParseSitesJson(content, fallbackName := "tech", defaultBrowser := "chrome") {
        res := { name: fallbackName, browser: defaultBrowser, urls: [] }

        ; 1. 优先使用 Windows htmlfile COM 原生 JSON.parse
        try {
            html := ComObject("htmlfile")
            html.write("<meta http-equiv='X-UA-Compatible' content='IE=edge'>")
            jsObj := html.parentWindow.JSON.parse(content)

            try {
                rawName := jsObj.name
                if (Type(rawName) == "String" && Trim(rawName) != "")
                    res.name := Trim(rawName)
            }
            try {
                rawBrowser := jsObj.browser
                if (Type(rawBrowser) == "String" && RegExMatch(Trim(rawBrowser), "i)^(chrome|edge|firefox)$"))
                    res.browser := StrLower(Trim(rawBrowser))
            }

            jsSites := jsObj
            try {
                if IsObject(jsObj.sites)
                    jsSites := jsObj.sites
            }

            len := 0
            try len := Integer(jsSites.length)
            Loop len {
                item := jsSites[A_Index - 1]
                isEnabled := true
                try {
                    rawEn := item.enabled
                    if (rawEn != "")
                        isEnabled := rawEn ? true : false
                }
                if (!isEnabled)
                    continue

                rawUrl := ""
                try rawUrl := item.url
                if (Type(rawUrl) != "String")
                    continue
                cleanUrl := this.SanitizeUrl(rawUrl)
                if (cleanUrl != "")
                    res.urls.Push(cleanUrl)
            }
            return res
        }

        ; 2. 兜底回退：正则容错解析
        return this.ParseSitesJsonFallback(content, fallbackName, defaultBrowser)
    }

    static ParseSitesJsonFallback(content, fallbackName := "tech", defaultBrowser := "chrome") {
        res := { name: fallbackName, browser: defaultBrowser, urls: [] }

        sitesPos := InStr(content, '"sites"')
        headPart := (sitesPos > 1) ? SubStr(content, 1, sitesPos - 1) : content
        if RegExMatch(headPart, '"name"\s*:\s*"([^"]+)"', &mName)
            res.name := this.UnescapeJsonStr(mName[1])
        if RegExMatch(headPart, 'i)"browser"\s*:\s*"(chrome|edge|firefox)"', &mBr)
            res.browser := StrLower(mBr[1])

        pos := 1
        while RegExMatch(content, 's)\{([^{}]+)\}', &blockMatch, pos) {
            block := blockMatch[1]
            pos := blockMatch.Pos + blockMatch.Len

            if !RegExMatch(block, '"url"\s*:\s*"([^"]+)"', &mUrl)
                continue

            isEnabled := true
            if RegExMatch(block, 'i)"enabled"\s*:\s*(true|false)', &mEn)
                isEnabled := (StrLower(mEn[1]) == "true")
            if (!isEnabled)
                continue

            cleanUrl := this.SanitizeUrl(this.UnescapeJsonStr(mUrl[1]))
            if (cleanUrl != "")
                res.urls.Push(cleanUrl)
        }
        return res
    }

    static SanitizeUrl(rawUrl) {
        u := Trim(RegExReplace(String(rawUrl), "[\r\n\t]+", ""), " ")
        if (u == "")
            return ""
        if (SubStr(u, 1, 2) == "//")
            u := "https:" . u
        else if !InStr(u, "://")
            u := "https://" . u
        u := StrReplace(StrReplace(u, " ", "%20"), '"', "%22")
        if !RegExMatch(u, "i)^https?://")
            return ""
        return u
    }

    static UnescapeJsonStr(str) {
        str := StrReplace(str, "\/", "/")
        str := StrReplace(str, '\"', '"')
        str := StrReplace(str, "\\", "\")
        return str
    }

    static ResolveBrowserExe(browserPref := "chrome") {
        global PATH_Chrome, PATH_Edge, PATH_Firefox

        pref := StrLower(Trim(String(browserPref)))
        if (pref != "edge" && pref != "firefox")
            pref := "chrome"

        order := [pref]
        for b in ["chrome", "edge", "firefox"] {
            if (b != pref)
                order.Push(b)
        }

        for b in order {
            switch b {
                case "chrome":
                    if (IsSet(PATH_Chrome) && PATH_Chrome != "" && FileExist(PATH_Chrome))
                        return PATH_Chrome
                    for p in [
                        EnvGet("LOCALAPPDATA") "\Google\Chrome\Application\chrome.exe",
                        A_ProgramFiles "\Google\Chrome\Application\chrome.exe",
                        EnvGet("ProgramFiles(x86)") "\Google\Chrome\Application\chrome.exe"
                    ] {
                        if (p != "" && FileExist(p))
                            return p
                    }
                case "edge":
                    if (IsSet(PATH_Edge) && PATH_Edge != "" && FileExist(PATH_Edge))
                        return PATH_Edge
                    for p in [
                        EnvGet("ProgramFiles(x86)") "\Microsoft\Edge\Application\msedge.exe",
                        A_ProgramFiles "\Microsoft\Edge\Application\msedge.exe",
                        EnvGet("LOCALAPPDATA") "\Microsoft\Edge\Application\msedge.exe"
                    ] {
                        if (p != "" && FileExist(p))
                            return p
                    }
                case "firefox":
                    if (IsSet(PATH_Firefox) && PATH_Firefox != "" && FileExist(PATH_Firefox))
                        return PATH_Firefox
                    for p in [
                        A_ProgramFiles "\Mozilla Firefox\firefox.exe",
                        EnvGet("ProgramFiles(x86)") "\Mozilla Firefox\firefox.exe",
                        EnvGet("LOCALAPPDATA") "\Mozilla Firefox\firefox.exe"
                    ] {
                        if (p != "" && FileExist(p))
                            return p
                    }
            }
        }
        return ""
    }

    ; --- 确保本地 Python 新闻管理服务后台运行 (127.0.0.1:15061，30s 冷却 + 非阻塞可选) ---
    static EnsureServerRunning(waitReady := true) {
        port := this.GetPort()

        try {
            http := ComObject("WinHttp.WinHttpRequest.5.1")
            http.Open("GET", "http://127.0.0.1:" . port . "/ping", false)
            http.SetTimeouts(80, 80, 80, 120)
            http.Send()
            if (http.Status == 200) {
                this.lastServerLaunchTick := 0
                return true
            }
        }

        if (this.lastServerLaunchTick > 0 && (A_TickCount - this.lastServerLaunchTick < this.serverLaunchCooldown))
            return false

        serverScript := this.GetServerScript()
        if !FileExist(serverScript)
            return false

        this.lastServerLaunchTick := A_TickCount
        SplitPath(serverScript, , &workDir)
        pywExe := SysUtils.ResolveValidPythonw(workDir)

        try {
            Run('"' . pywExe . '" "' . serverScript . '" --background', workDir, "Hide")
            if (!waitReady)
                return false

            Loop 20 {
                Sleep(100)
                try {
                    http := ComObject("WinHttp.WinHttpRequest.5.1")
                    http.Open("GET", "http://127.0.0.1:" . port . "/ping", false)
                    http.SetTimeouts(80, 80, 80, 120)
                    http.Send()
                    if (http.Status == 200) {
                        this.lastServerLaunchTick := 0
                        return true
                    }
                }
            }
        } catch {
            return false
        }
        return false
    }
}

; --- 全局回调别名 (供 RadialCluster 悬浮图标与后续新分类复用) ---
TriggerNewsTech(*)             => NewsManager.OpenCategory("tech")
TriggerNewsTechManage(*)       => NewsManager.Show("tech")
TriggerNewsCategory(catId)     => NewsManager.OpenCategory(catId)
OpenNewsCategoryManager(catId) => NewsManager.Show(catId)
TriggerNewsManager(*)          => NewsManager.Show("")
OpenNewsManagerSetting(*)      => NewsManager.Show("", true)