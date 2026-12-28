#Requires AutoHotkey v2.0
; ==============================================================================
; 文件: Z-Modules\browser\SemiconductorSearch.ahk
; 说明: 硬件工程师专属元器件与芯片资料多站点普通窗口聚合搜索
;       顺序: 立创商城 (第 1 优先展示) -> 半导小芯 (第 2) -> 金山文档 (第 3 固定页面)
; ==============================================================================

class SemiconductorSearch {
    static focusTimerFn       := ""
    static focusDeadline      := 0
    static focusExeName       := ""
    static focusExisting      := Map()
    static focusTargetHwnd    := 0
    static focusVerifyCount   := 0
    static focusNextCheck     := 0
    static focusExpectedTabs  := 3

    ; --- 返回需要在一个普通浏览器窗口中同时打开的硬件资料站点列表 ---
    ; {q} 会被替换为 URL 编码后的剪贴板关键词；不含 {q} 的网址 (如金山文档) 直接打开固定页面
    static GetSites() {
        global URL_Semiee, URL_Szlcsc, URL_SemiconductorKdocs
        szlcscHome := (IsSet(URL_Szlcsc) && URL_Szlcsc != "") ? URL_Szlcsc : "https://www.szlcsc.com/"
        semieeHome := (IsSet(URL_Semiee) && URL_Semiee != "") ? URL_Semiee : "https://www.semiee.com/"
        kdocsUrl   := (IsSet(URL_SemiconductorKdocs) && URL_SemiconductorKdocs != "")
            ? URL_SemiconductorKdocs
            : "https://www.kdocs.cn/l/chiA9neXsr1C"

        return [
            {
                name: "立创商城",
                searchUrl: "https://so.szlcsc.com/global.html?k={q}",
                homeUrl: szlcscHome
            },
            {
                name: "半导小芯",
                searchUrl: "https://www.semiee.com/search?searchModel={q}",
                homeUrl: semieeHome
            },
            {
                name: "金山文档",
                searchUrl: kdocsUrl,
                homeUrl: kdocsUrl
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

    ; --- 采集目标浏览器的顶层窗口句柄集合 (用于差集锁定新窗口) ---
    static GetBrowserTopWindows(exeName, isBaseline := false) {
        winMap := Map()
        if (exeName == "")
            return winMap

        targetCls := InStr(StrLower(exeName), "firefox") ? "MozillaWindowClass" : "Chrome_WidgetWin_1"
        try {
            for hwnd in WinGetList("ahk_exe " . exeName) {
                if !WinExist("ahk_id " . hwnd)
                    continue
                cls := ""
                try cls := WinGetClass("ahk_id " . hwnd)
                if (cls != targetCls)
                    continue

                if (!isBaseline) {
                    if !DllCall("User32\IsWindowVisible", "Ptr", hwnd)
                        continue
                    owner := DllCall("User32\GetWindow", "Ptr", hwnd, "UInt", 4, "Ptr")
                    if (owner != 0)
                        continue
                    w := 0, h := 0
                    try WinGetPos(,, &w, &h, "ahk_id " . hwnd)
                    if (w < 200 || h < 150)
                        continue
                }
                winMap[hwnd] := true
            }
        }
        return winMap
    }

    ; --- 停止标签页焦点校验定时器并重置状态 ---
    static StopFocusTimer() {
        if (this.focusTimerFn != "")
            try SetTimer(this.focusTimerFn, 0)
        this.focusDeadline     := 0
        this.focusExeName      := ""
        this.focusExisting     := Map()
        this.focusTargetHwnd   := 0
        this.focusVerifyCount  := 0
        this.focusNextCheck    := 0
        this.focusExpectedTabs := 3
    }

    ; --- 启动非阻塞轮询，确保新建 Chromium 窗口优先展示第 1 个标签页 (立创商城) ---
    static StartFocusFirstTab(exeName, existingHwnds, expectedTabCount := 3) {
        if (exeName == "" || InStr(StrLower(exeName), "firefox"))
            return
        this.StopFocusTimer()
        this.focusExeName      := exeName
        this.focusExisting     := existingHwnds
        this.focusDeadline     := A_TickCount + 6000
        this.focusTargetHwnd   := 0
        this.focusVerifyCount  := 0
        this.focusNextCheck    := 0
        this.focusExpectedTabs := Max(2, expectedTabCount)
        if (this.focusTimerFn == "")
            this.focusTimerFn := () => SemiconductorSearch.PollAndFocusFirstTab()
        SetTimer(this.focusTimerFn, 100)
    }

    static PollAndFocusFirstTab() {
        if (this.focusDeadline == 0 || A_TickCount >= this.focusDeadline) {
            this.StopFocusTimer()
            return
        }

        if (!this.focusTargetHwnd) {
            curWins := this.GetBrowserTopWindows(this.focusExeName, false)
            for hwnd, _ in curWins {
                if !this.focusExisting.Has(hwnd) {
                    this.focusTargetHwnd := hwnd
                    break
                }
            }
            if (!this.focusTargetHwnd)
                return
        }

        if !WinExist("ahk_id " . this.focusTargetHwnd) {
            this.StopFocusTimer()
            return
        }

        if (this.focusNextCheck > 0 && A_TickCount < this.focusNextCheck)
            return

        tabCount := 0
        if this.SelectFirstTabViaUia(this.focusTargetHwnd, &tabCount) {
            if (tabCount >= this.focusExpectedTabs || A_TickCount >= this.focusDeadline - 2000) {
                this.focusVerifyCount++
                if (this.focusVerifyCount >= 2) {
                    this.StopFocusTimer()
                    return
                }
            }
            ; 约 350ms 后复检一次，防止后续标签页创建完毕时短暂抢占焦点
            this.focusNextCheck := A_TickCount + 350
        }
    }

    ; --- 通过 Windows UIA 静默选中立创商城标签页 (不发送 Ctrl+1，避免触发 PixPin 截图热键) ---
    static SelectFirstTabViaUia(hwnd, &tabCount) {
        tabCount := 0
        if (!hwnd || !WinExist("ahk_id " . hwnd))
            return false
        if (!IsSet(PwaUiaHelper))
            return false

        try {
            uia := PwaUiaHelper.CreateUia()
            if (!uia)
                return false

            pRoot := 0
            ComCall(6, uia, "Ptr", hwnd, "Ptr*", &pRoot) ; ElementFromHandle
            if (!pRoot)
                return false

            try {
                pTabStrip := PwaUiaHelper.FindUiaElementByClassName(uia, pRoot, "TabStrip")
                if (!pTabStrip)
                    return false

                try {
                    ; UIA_ControlTypePropertyId (30003) == UIA_TabItemControlTypeId (50019)
                    pCondTab := PwaUiaHelper.CreateIntCondition(uia, 30003, 50019)
                    if (!pCondTab)
                        return false

                    try {
                        pArr := 0
                        ; TreeScope_Descendants = 4
                        ComCall(6, pTabStrip, "Int", 4, "Ptr", pCondTab, "Ptr*", &pArr)
                        if (!pArr)
                            return false

                        try {
                            len := 0
                            ComCall(3, pArr, "Int*", &len)
                            tabCount := len
                            if (len < 2)
                                return false

                            pMatchedTab  := 0
                            pLeftmostTab := 0
                            minLeft      := 0x7FFFFFFF
                            minTop       := 0x7FFFFFFF

                            try {
                                Loop len {
                                    pTab := 0
                                    ComCall(4, pArr, "Int", A_Index - 1, "Ptr*", &pTab)
                                    if (!pTab)
                                        continue

                                    keepTab := false
                                    try {
                                        tabName := PwaUiaHelper.ReadUiaStringProp(pTab, 30005) ; UIA_NamePropertyId
                                        if (!pMatchedTab && tabName != "" && RegExMatch(tabName, "i)(立创|szlcsc|lcsc)")) {
                                            pMatchedTab := pTab
                                            keepTab := true
                                        }

                                        rectBuf := Buffer(16, 0)
                                        if (ComCall(43, pTab, "Ptr", rectBuf) == 0) {
                                            rL := NumGet(rectBuf, 0, "Int")
                                            rT := NumGet(rectBuf, 4, "Int")
                                            rR := NumGet(rectBuf, 8, "Int")
                                            ; 兼容横排标签栏 (比较 left) 与竖排标签栏 (同 left 时比较 top)
                                            if (rR > rL && (rL < minLeft || (rL == minLeft && rT < minTop))) {
                                                minLeft := rL
                                                minTop  := rT
                                                if (pLeftmostTab && pLeftmostTab != pMatchedTab)
                                                    ObjRelease(pLeftmostTab)
                                                pLeftmostTab := pTab
                                                keepTab := true
                                            }
                                        }
                                    } finally {
                                        if (!keepTab)
                                            ObjRelease(pTab)
                                    }
                                }

                                ; 优先选中标题/地址匹配立创商城的标签页，否则兜底选中第 1 个标签页
                                pTargetTab := pMatchedTab ? pMatchedTab : pLeftmostTab
                                if (!pTargetTab)
                                    return false

                                ; UIA_SelectionItemPatternId = 10010
                                pSelItem := 0
                                try ComCall(16, pTargetTab, "Int", 10010, "Ptr*", &pSelItem)
                                if (!pSelItem)
                                    return false

                                try {
                                    isSelected := 0
                                    try ComCall(6, pSelItem, "Int*", &isSelected) ; get_CurrentIsSelected
                                    if (!isSelected)
                                        ComCall(3, pSelItem) ; Select()
                                    return true
                                } finally {
                                    ObjRelease(pSelItem)
                                }
                            } finally {
                                if (pMatchedTab && pMatchedTab != pLeftmostTab)
                                    ObjRelease(pMatchedTab)
                                if (pLeftmostTab)
                                    ObjRelease(pLeftmostTab)
                            }
                        } finally {
                            ObjRelease(pArr)
                        }
                    } finally {
                        ObjRelease(pCondTab)
                    }
                } finally {
                    ObjRelease(pTabStrip)
                }
            } finally {
                ObjRelease(pRoot)
            }
        } catch {
            return false
        }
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

        sites := this.GetSites()
        urlArgs := ""
        for site in sites {
            targetUrl := (encodedQuery != "")
                ? StrReplace(site.searchUrl, "{q}", encodedQuery)
                : site.homeUrl
            urlArgs .= ' "' . targetUrl . '"'
        }

        SplitPath(browserExe, &exeName)
        isFirefox := InStr(StrLower(exeName), "firefox")
        existingHwnds := isFirefox ? Map() : this.GetBrowserTopWindows(exeName, true)
        newWinFlag := isFirefox ? "-new-window" : "--new-window"

        try {
            Run('"' . browserExe . '" ' . newWinFlag . urlArgs)
            if (!isFirefox)
                this.StartFocusFirstTab(exeName, existingHwnds, sites.Length)
            if (query != "") {
                preview := (StrLen(query) > 28) ? (SubStr(query, 1, 28) . "...") : query
                SysUtils.ShowTip("🔌 硬件资料检索（立创优先）：" . preview, 1600)
            } else {
                SysUtils.ShowTip("🔌 已打开立创商城、半导小芯 & 金山文档", 1600)
            }
        } catch as err {
            this.StopFocusTimer()
            SysUtils.ShowTip("❌ 打开硬件检索窗口失败：" . err.Message, -2200)
        }
    }
}

; 供 RadialCluster 与 PinnedClusterManager 调用的全局触发入口
TriggerSemiconductorSearch(*) => SemiconductorSearch.SearchFromClipboard()