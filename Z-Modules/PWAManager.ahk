#Requires AutoHotkey v2.0
; ==============================================================================
; 文件: Z-Modules\PWAManager.ahk
; 说明: Chrome PWA 自定义快捷键动态挂载引擎 + Chrome 标签页/应用窗口双向互转引擎
;       支持 F2 + c 与悬浮图标 (pwa.png) 触发：
;         - 标准窗口标签页 -> 剥离原标签并在原槽位转为独立应用窗口 (--app)
;         - 应用窗口 (--app) -> 剥离原窗口并在原槽位还原为带标签栏的标准单标签窗口
;         - 主动唤醒 Chromium 渲染器无障碍树 + UIA/MSAA/PWA菜单三级提取 URL
;         - 精准拦截非 Chrome、无痕/访客、DevTools、画中画及内置特殊页面
;         - 完整继承原窗口显示器、分屏槽位、最大化与置顶(Pin)状态
; ==============================================================================

class PWAManager {
    static registeredHotkeys := []
    static isConverting      := false

    ; --- 启动时初始化并挂载所有已启用的 PWA 快捷键与 F2 + c 双向转换热键 ---
    static Init() {
        global PATH_PWAConfigs
        configs := this.LoadConfigs(PATH_PWAConfigs)
        this.RegisterAll(configs)

        ; 固定挂载 F2 + c 为 Chrome 标签页 <-> 应用窗口双向互转热键 (高优先级防覆盖)
        try {
            Hotkey("F2 & c", (*) => PWAManager.ToggleChromeAppMode(false), "On")
            this.registeredHotkeys.Push("F2 & c")
        }
    }

    ; --- 读取并解析 pwa_configs.json ---
    static LoadConfigs(cfgPath) {
        configs := []
        if !FileExist(cfgPath)
            return configs

        content := ""
        try content := FileRead(cfgPath, "UTF-8")
        if (content == "")
            return configs

        ; 1. 优先使用 Windows htmlfile COM 原生 JSON.parse
        try {
            html := ComObject("htmlfile")
            html.write("<meta http-equiv='X-UA-Compatible' content='IE=edge'>")
            jsObj := html.parentWindow.JSON.parse(content)
            len := jsObj.length
            Loop len {
                item := jsObj[A_Index - 1]
                p := String(item.prefix)
                k := String(item.key)
                u := String(item.url)
                n := String(item.name)
                en := (item.enabled == true)

                if (p != "" && k != "" && u != "") {
                    configs.Push({
                        name: n,
                        prefix: p,
                        key: k,
                        url: u,
                        enabled: en
                    })
                }
            }
            if (configs.Length > 0)
                return configs
        }

        ; 2. 兜底回退：正则健壮容错解析器 (彻底杜绝系统环境/COM 缺失异常)
        return this.ParseJsonFallback(content)
    }

    ; --- 正则容错解析 ---
    static ParseJsonFallback(content) {
        configs := []
        pos := 1
        while RegExMatch(content, 's)\{([^{}]+)\}', &blockMatch, pos) {
            block := blockMatch[1]
            pos := blockMatch.Pos + blockMatch.Len

            name := "", prefix := "", key := "", url := "", enabled := true
            if RegExMatch(block, '"name"\s*:\s*"([^"]+)"', &m)
                name := m[1]
            if RegExMatch(block, '"prefix"\s*:\s*"([^"]+)"', &m)
                prefix := StrReplace(m[1], "\\", "\")
            if RegExMatch(block, '"key"\s*:\s*"([^"]+)"', &m)
                key := m[1]
            if RegExMatch(block, '"url"\s*:\s*"([^"]+)"', &m)
                url := m[1]
            if RegExMatch(block, '"enabled"\s*:\s*(true|false)', &m)
                enabled := (StrLower(m[1]) == "true")

            if (prefix != "" && key != "" && url != "") {
                configs.Push({
                    name: name,
                    prefix: prefix,
                    key: key,
                    url: url,
                    enabled: enabled
                })
            }
        }
        return configs
    }

    ; --- 批量动态注册热键 ---
    static RegisterAll(configs) {
        this.registeredHotkeys := []

        for item in configs {
            if (!item.enabled)
                continue

            prefix := item.prefix
            if (StrLower(prefix) == "f2") {
                prefix := "F2"
            }

            if (prefix != "``" && prefix != "\" && prefix != "F2") {
                continue
            }

            ; 保留 F2 & c 专用于 Chrome 标签页/应用窗口双向转换
            if (prefix == "F2" && StrLower(item.key) == "c") {
                continue
            }

            hotkeyStr := prefix . " & " . item.key
            url := item.url

            try {
                Hotkey(hotkeyStr, ((targetUrl, *) => RunChromePWA(targetUrl)).Bind(url), "On")
                this.registeredHotkeys.Push(hotkeyStr)
            } catch as err {
                ; 忽略单个非法按键，保证其他应用正常注册
            }
        }
    }

    ; ==========================================================================
    ;       【Chrome 标签页 <-> 独立应用窗口 (--app) 双向互转引擎】
    ; ==========================================================================

    static ToggleChromeAppMode(fromFloatingIcon := false) {
        global PATH_Chrome
        if (this.isConverting)
            return

        this.isConverting := true
        try {
            if (fromFloatingIcon) {
                RadialCluster.HideAll()
                Sleep(30)
            } else if GetKeyState("F2", "P") {
                KeyWait("F2", "T0.25")
            }

            ; 1. 定位目标 Chrome 窗口
            origHwnd := this.ResolveTargetChromeHwnd(fromFloatingIcon)
            errMsg := ""
            if !this.ValidateChromeWindow(&origHwnd, &errMsg) {
                SysUtils.ShowTip(errMsg, 1800)
                return
            }

            ; 2. 判定窗口形态 (标准窗口 vs 应用窗口) 并多通道提取当前页面 URL
            isAppWindow := false
            url := this.DetectModeAndGetUrl(origHwnd, &isAppWindow)

            if !this.ValidateTargetUrl(url, &errMsg) {
                SysUtils.ShowTip(errMsg, 2000)
                return
            }

            safeUrl := StrReplace(Trim(url, " `t`r`n"), '"', "%22")

            ; 3. 完整采集原窗口所属显示器、槽位、几何尺寸、最大化与置顶状态
            slotState := this.CaptureWindowSlotState(origHwnd)

            chromeExe := (IsSet(PATH_Chrome) && PATH_Chrome != "" && FileExist(PATH_Chrome))
                ? PATH_Chrome
                : "C:\Program Files\Google\Chrome\Application\chrome.exe"
            if !FileExist(chromeExe)
                chromeExe := "chrome.exe"

            ; 4. 启动前记录现有全部 Chrome 顶层句柄用于毫秒级差集捕获
            existingWins := this.GetAllChromeTopWindows()

            if (isAppWindow) {
                ; --- 方向 A：应用窗口 (--app) -> 反向还原为带标签栏的标准单标签窗口 ---
                try {
                    Run('"' . chromeExe . '" --new-window "' . safeUrl . '"')
                } catch as err {
                    SysUtils.ShowTip("❌ 启动 Chrome 标准窗口失败：" . err.Message, 2200)
                    return
                }

                newHwnd := this.WaitAndClaimNewChromeWindow(existingWins, origHwnd, 6000)
                if (!newHwnd) {
                    SysUtils.ShowTip("⚠️ 等待新标准窗口超时", 1800)
                    return
                }

                ; 继承原槽位并无缝剥离关闭原应用窗口
                this.ApplyInheritedSlotState(newHwnd, origHwnd, slotState, true)
                if WinExist("ahk_id " . origHwnd) {
                    try WinClose("ahk_id " . origHwnd)
                }

                SetTimer(() => PWAManager.ReassertInheritedSlotState(newHwnd, slotState), -220)
                SysUtils.ShowTip("🌐 已还原为带标签栏的标准窗口", 1600)
            } else {
                ; --- 方向 B：标准窗口当前标签页 -> 剥离原标签并在原槽位转为独立应用窗口 ---
                if (WinActive("A") != origHwnd) {
                    SysUtils.BringToTop(origHwnd)
                    WinWaitActive("ahk_id " . origHwnd, , 0.6)
                    Sleep(30)
                }

                ; 剥离原标签页（多标签时仅关当前标签，单标签时原窗口自动关闭）
                SendEvent("{Blind}{Ctrl Up}{Shift Up}{Alt Up}{LWin Up}{RWin Up}")
                Sleep(15)
                SendEvent("{Ctrl Down}w{Ctrl Up}")
                Sleep(45)

                try {
                    Run('"' . chromeExe . '" --new-window --app="' . safeUrl . '"')
                } catch as err {
                    SysUtils.ShowTip("❌ 启动 Chrome 应用窗口失败：" . err.Message, 2200)
                    return
                }

                newHwnd := this.WaitAndClaimNewChromeWindow(existingWins, origHwnd, 6000)
                if (!newHwnd) {
                    SysUtils.ShowTip("⚠️ 等待新应用窗口超时", 1800)
                    return
                }

                ; 继承原窗口的槽位/尺寸/最大化/置顶状态
                this.ApplyInheritedSlotState(newHwnd, origHwnd, slotState, false)

                SetTimer(() => PWAManager.ReassertInheritedSlotState(newHwnd, slotState), -220)
                SysUtils.ShowTip("📱 已转换为独立应用窗口", 1600)
            }
        } finally {
            this.isConverting := false
        }
    }

    ; --- 解析目标 Chrome 窗口 (快捷键取前台；悬浮图标支持前台 -> 最近焦点 -> 鼠标下方) ---
    static ResolveTargetChromeHwnd(fromFloatingIcon := false) {
        global g_LastActiveTargetWin

        actHwnd := WinActive("A")
        if (!fromFloatingIcon) {
            return actHwnd
        }

        if this.IsChromeTopWindow(actHwnd)
            return actHwnd

        if (IsSet(g_LastActiveTargetWin) && g_LastActiveTargetWin && this.IsChromeTopWindow(g_LastActiveTargetWin))
            return g_LastActiveTargetWin

        oldCoord := A_CoordModeMouse
        CoordMode("Mouse", "Screen")
        MouseGetPos(&mX, &mY)
        CoordMode("Mouse", oldCoord)

        hoverHwnd := GetTargetWindowUnderMouse(mX, mY)
        if this.IsChromeTopWindow(hoverHwnd)
            return hoverHwnd

        return actHwnd
    }

    static IsChromeTopWindow(hwnd) {
        if (!hwnd || !WinExist("ahk_id " . hwnd))
            return false
        rootHwnd := DllCall("User32\GetAncestor", "Ptr", hwnd, "UInt", 2, "Ptr")
        if (rootHwnd && WinExist("ahk_id " . rootHwnd))
            hwnd := rootHwnd
        try {
            if (StrLower(WinGetProcessName("ahk_id " . hwnd)) != "chrome.exe")
                return false
            return (WinGetClass("ahk_id " . hwnd) == "Chrome_WidgetWin_1")
        }
        return false
    }

    ; --- 严格校验窗口合法性并拦截特殊 Chrome 窗口 ---
    static ValidateChromeWindow(&hwnd, &errMsg) {
        errMsg := ""
        if (!hwnd || !WinExist("ahk_id " . hwnd)) {
            errMsg := "⚠️ 未检测到可转换的窗口"
            return false
        }

        rootHwnd := DllCall("User32\GetAncestor", "Ptr", hwnd, "UInt", 2, "Ptr")
        if (rootHwnd && WinExist("ahk_id " . rootHwnd))
            hwnd := rootHwnd

        proc := ""
        cls  := ""
        try {
            proc := StrLower(WinGetProcessName("ahk_id " . hwnd))
            cls  := WinGetClass("ahk_id " . hwnd)
        } catch {
            errMsg := "⚠️ 读取窗口信息失败"
            return false
        }

        if (proc != "chrome.exe") {
            errMsg := "⚠️ 当前窗口不是 Chrome 浏览器"
            return false
        }

        if (cls != "Chrome_WidgetWin_1") {
            errMsg := "🚫 已拦截：非 Chrome 主窗口"
            return false
        }

        ; 拦截子弹窗、扩展浮窗与工具条窗口
        owner := DllCall("User32\GetWindow", "Ptr", hwnd, "UInt", 4, "Ptr")
        if (owner != 0) {
            errMsg := "🚫 已拦截：子弹窗/扩展浮窗不支持转换"
            return false
        }

        exStyle := 0
        try exStyle := WinGetExStyle("ahk_id " . hwnd)
        if ((exStyle & 0x00000080) && !(exStyle & 0x00040000)) {
            errMsg := "🚫 已拦截：工具浮窗不支持转换"
            return false
        }

        minMax := 0
        try minMax := WinGetMinMax("ahk_id " . hwnd)
        if (minMax == -1) {
            errMsg := "⚠️ 窗口已最小化，请先恢复后再转换"
            return false
        }

        ww := 0, wh := 0
        try WinGetPos(,, &ww, &wh, "ahk_id " . hwnd)
        if (ww < 200 || wh < 150) {
            errMsg := "🚫 已拦截：微型浮窗不支持转换"
            return false
        }

        title := ""
        try title := Trim(WinGetTitle("ahk_id " . hwnd))
        if (title == "") {
            errMsg := "🚫 已拦截：无效空白窗口"
            return false
        }

        ; 拦截开发者工具 (DevTools)
        if RegExMatch(title, "i)^(DevTools|开发者工具)(\s|-|$)") {
            errMsg := "🚫 已拦截：开发者工具窗口不支持转换"
            return false
        }

        ; 拦截画中画 (Picture-in-Picture)
        if RegExMatch(title, "i)^(Picture in picture|Picture-in-Picture|画中画)(\s|$)") {
            errMsg := "🚫 已拦截：画中画窗口不支持转换"
            return false
        }

        ; 拦截无痕模式与访客模式窗口
        if RegExMatch(title, "i)(Incognito|无痕|\(Guest\)|（访客）|\s-\sGuest$|\s-\s访客$)") {
            errMsg := "🚫 已拦截：无痕/访客窗口不支持转换"
            return false
        }

        return true
    }

    ; ==========================================================================
    ;   【窗口形态精准识别 + 三级 URL 提取 (Chromium 无障碍唤醒 / UIA / MSAA / PWA菜单)】
    ; ==========================================================================

    static DetectModeAndGetUrl(hwnd, &isAppWindow) {
        hasVisibleBrowserChrome := false
        hasWebAppToolbar := false
        omniboxUrl := ""

        ; 1. 先检查顶层框架控件 (严格校验可见性与非零尺寸，防止隐藏节点误判)
        this.InspectBrowserFrameUia(hwnd, &hasVisibleBrowserChrome, &hasWebAppToolbar, &omniboxUrl)

        title := ""
        try title := Trim(WinGetTitle("ahk_id " . hwnd))
        hasChromeTitleSuffix := RegExMatch(title, "i)\s-\sGoogle Chrome$") ? true : false

        if (hasVisibleBrowserChrome) {
            isAppWindow := false
        } else if (hasWebAppToolbar) {
            isAppWindow := true
        } else {
            isAppWindow := !hasChromeTitleSuffix
        }

        ; 2. 查找渲染子窗口并立即主动唤醒 Chromium 网页无障碍树
        renderHwnds := this.GetChromeRenderHwnds(hwnd)
        this.WakeChromiumAccessibility(hwnd, renderHwnds)

        ; 3. 通道 1 & 2：轮询 UIA 全量 Document 节点 (30045 + 30093) 与 MSAA accValue(0)
        ;    首次唤醒 Chromium AXTree 为异步过程，最多给 ~950ms 缓冲（通常 1~2 轮即命中）
        bestSpecialUrl := ""
        maxLoops := isAppWindow ? 12 : 4
        Loop maxLoops {
            ; 通道 1：UIA 遍历渲染子窗口 + 顶层窗口全部 Document 节点
            docUrl := this.ReadDocumentUrlViaUia(hwnd, renderHwnds)
            if (docUrl != "") {
                if RegExMatch(docUrl, "i)^https?://")
                    return docUrl
                if (bestSpecialUrl == "")
                    bestSpecialUrl := docUrl
            }

            ; 通道 2：MSAA 直接读取 Chrome_RenderWidgetHostHWND 根文档 accValue(0)
            msaaUrl := this.ReadUrlViaMsaa(hwnd, renderHwnds)
            if (msaaUrl != "") {
                if RegExMatch(msaaUrl, "i)^https?://")
                    return msaaUrl
                if (bestSpecialUrl == "")
                    bestSpecialUrl := msaaUrl
            }

            if (A_Index == 2 || A_Index == 5) {
                this.WakeChromiumAccessibility(hwnd, renderHwnds)
            }
            if (A_Index < maxLoops)
                Sleep(80)
        }

        if (bestSpecialUrl != "")
            return bestSpecialUrl

        ; 4. 通道 3：按窗口形态走专属兜底
        if (!isAppWindow) {
            if (omniboxUrl != "" && RegExMatch(omniboxUrl, "i)^[a-zA-Z][a-zA-Z0-9+\-.]*:")) {
                return Trim(omniboxUrl, " `t`r`n")
            }
            return this.ReadUrlViaAddressBarFallback(hwnd)
        } else {
            ; PWA / --app 窗口专属兜底：触发右上角应用菜单中的「复制网址 / Copy URL」
            return this.ReadPwaUrlViaAppMenuFallback(hwnd)
        }
    }

    ; --- 查找所有 Chrome_RenderWidgetHostHWND 渲染子窗口 ---
    static GetChromeRenderHwnds(hwnd) {
        list := []
        child := 0
        Loop 8 {
            child := DllCall("User32\FindWindowExW", "Ptr", hwnd, "Ptr", child, "Str", "Chrome_RenderWidgetHostHWND", "Ptr", 0, "Ptr")
            if (!child)
                break
            list.Push(child)
        }
        return list
    }

    ; --- 发送非阻塞 WM_GETOBJECT 唤醒 Chromium 渲染器网页无障碍树 (kWebContents) ---
    static WakeChromiumAccessibility(hwnd, renderHwnds) {
        ; WM_GETOBJECT = 0x003D, SMTO_ABORTIFHUNG = 0x0002
        ; lParam = 1 (Chromium MSAA 唤醒信号), -4 (OBJID_CLIENT), -25 (UiaRootObjectId)
        res := 0
        for rh in renderHwnds {
            try DllCall("User32\SendMessageTimeoutW", "Ptr", rh, "UInt", 0x003D, "UPtr", 0, "Ptr", 1, "UInt", 0x0002, "UInt", 150, "UPtr*", &res)
            try DllCall("User32\SendMessageTimeoutW", "Ptr", rh, "UInt", 0x003D, "UPtr", 0, "Ptr", -4, "UInt", 0x0002, "UInt", 150, "UPtr*", &res)
            try DllCall("User32\SendMessageTimeoutW", "Ptr", rh, "UInt", 0x003D, "UPtr", 0, "Ptr", -25, "UInt", 0x0002, "UInt", 150, "UPtr*", &res)
        }
        try DllCall("User32\SendMessageTimeoutW", "Ptr", hwnd, "UInt", 0x003D, "UPtr", 0, "Ptr", 1, "UInt", 0x0002, "UInt", 150, "UPtr*", &res)
        try DllCall("User32\SendMessageTimeoutW", "Ptr", hwnd, "UInt", 0x003D, "UPtr", 0, "Ptr", -4, "UInt", 0x0002, "UInt", 150, "UPtr*", &res)
    }

    ; --- 探测 Chrome 顶层框架：区分标准窗口控件与 PWA 应用工具栏 ---
    static InspectBrowserFrameUia(hwnd, &hasVisibleBrowserChrome, &hasWebAppToolbar, &omniboxUrl) {
        hasVisibleBrowserChrome := false
        hasWebAppToolbar := false
        omniboxUrl := ""

        try {
            uia := ComObject("{ff48dba4-60ef-4201-aa87-54103eef594e}", "{30cbe57d-d9d0-452a-ab13-7ac5ac4825ee}")
            if !uia
                return

            pRoot := 0
            ComCall(6, uia, "Ptr", hwnd, "Ptr*", &pRoot)
            if !pRoot
                return

            try {
                ; 1. 检查可见的地址栏 (OmniboxViewViews)
                pOmni := this.FindUiaElementByClassName(uia, pRoot, "OmniboxViewViews")
                if (pOmni) {
                    try {
                        if this.IsUiaElementVisibleOnScreen(pOmni) {
                            hasVisibleBrowserChrome := true
                            omniboxUrl := this.ReadUiaStringProp(pOmni, 30045)
                            if (omniboxUrl == "")
                                omniboxUrl := this.ReadUiaStringProp(pOmni, 30093)
                        }
                    } finally {
                        ObjRelease(pOmni)
                    }
                }

                ; 2. 检查可见的标签栏 (TabStrip)
                if (!hasVisibleBrowserChrome) {
                    pTabStrip := this.FindUiaElementByClassName(uia, pRoot, "TabStrip")
                    if (pTabStrip) {
                        try {
                            if this.IsUiaElementVisibleOnScreen(pTabStrip) {
                                hasVisibleBrowserChrome := true
                            }
                        } finally {
                            ObjRelease(pTabStrip)
                        }
                    }
                }

                ; 3. 检查 PWA / --app 专属工具栏或应用菜单按钮
                if (!hasVisibleBrowserChrome) {
                    for appCls in ["WebAppFrameToolbarView", "WebAppMenuButton"] {
                        pAppCtrl := this.FindUiaElementByClassName(uia, pRoot, appCls)
                        if (pAppCtrl) {
                            try {
                                if this.IsUiaElementVisibleOnScreen(pAppCtrl) {
                                    hasWebAppToolbar := true
                                    break
                                }
                            } finally {
                                ObjRelease(pAppCtrl)
                            }
                        }
                    }
                }
            } finally {
                ObjRelease(pRoot)
            }
        }
    }

    ; --- 通道 1：通过 UIA 遍历渲染子窗口及顶层窗口的所有 Document 节点提取 URL ---
    static ReadDocumentUrlViaUia(hwnd, renderHwnds) {
        bestSpecial := ""
        try {
            uia := ComObject("{ff48dba4-60ef-4201-aa87-54103eef594e}", "{30cbe57d-d9d0-452a-ab13-7ac5ac4825ee}")
            if !uia
                return ""

            ; 构造 ControlType == UIA_DocumentControlTypeId (50030) 条件
            varType := Buffer(24, 0)
            NumPut("UShort", 3, varType, 0)     ; VT_I4
            NumPut("Int", 50030, varType, 8)    ; UIA_DocumentControlTypeId
            pCondDoc := 0
            ComCall(23, uia, "Int", 30003, "Ptr", varType, "Ptr*", &pCondDoc)
            if !pCondDoc
                return ""

            try {
                ; 优先扫描 Chrome_RenderWidgetHostHWND，再扫描顶层 hwnd
                targets := []
                for rh in renderHwnds
                    targets.Push(rh)
                targets.Push(hwnd)

                for target in targets {
                    pRoot := 0
                    try ComCall(6, uia, "Ptr", target, "Ptr*", &pRoot)
                    if !pRoot
                        continue

                    try {
                        ; 先直接检查 pRoot 本身是否暴露 URL
                        rootUrl := this.ExtractUrlFromUiaElement(pRoot)
                        if (rootUrl != "") {
                            if RegExMatch(rootUrl, "i)^https?://")
                                return rootUrl
                            if (bestSpecial == "")
                                bestSpecial := rootUrl
                        }

                        ; 使用 TreeScope_Subtree (7) + FindAll 扫描所有 Document 节点，避免命中空白 iframe
                        pArr := 0
                        try ComCall(6, pRoot, "Int", 7, "Ptr", pCondDoc, "Ptr*", &pArr)
                        if (pArr) {
                            try {
                                arrLen := 0
                                ComCall(3, pArr, "Int*", &arrLen)
                                Loop Min(arrLen, 16) {
                                    pDoc := 0
                                    ComCall(4, pArr, "Int", A_Index - 1, "Ptr*", &pDoc)
                                    if !pDoc
                                        continue
                                    try {
                                        u := this.ExtractUrlFromUiaElement(pDoc)
                                        if (u != "") {
                                            if RegExMatch(u, "i)^https?://")
                                                return u
                                            if (bestSpecial == "" && !RegExMatch(u, "i)^about:blank$"))
                                                bestSpecial := u
                                        }
                                    } finally {
                                        ObjRelease(pDoc)
                                    }
                                }
                            } finally {
                                ObjRelease(pArr)
                            }
                        }
                    } finally {
                        ObjRelease(pRoot)
                    }
                }
            } finally {
                ObjRelease(pCondDoc)
            }
        }
        return bestSpecial
    }

    static ExtractUrlFromUiaElement(pElem) {
        if !pElem
            return ""
        ; 依次尝试 UIA_ValueValuePropertyId (30045) 与 UIA_LegacyIAccessibleValuePropertyId (30093)
        for propId in [30045, 30093] {
            val := Trim(this.ReadUiaStringProp(pElem, propId), " `t`r`n")
            if (val != "" && RegExMatch(val, "i)^[a-zA-Z][a-zA-Z0-9+\-.]*:"))
                return val
        }
        return ""
    }

    ; --- 通道 2：通过 MSAA IAccessible 直读 Chrome_RenderWidgetHostHWND 根文档 URL ---
    static ReadUrlViaMsaa(hwnd, renderHwnds) {
        bestSpecial := ""
        try {
            iidAcc := Buffer(16)
            DllCall("ole32\CLSIDFromString", "Str", "{618736E0-3C3D-11CF-810C-00AA00389B71}", "Ptr", iidAcc)

            targets := []
            for rh in renderHwnds
                targets.Push(rh)
            targets.Push(hwnd)

            for target in targets {
                pAcc := 0
                if (DllCall("oleacc\AccessibleObjectFromWindow", "Ptr", target, "UInt", 0xFFFFFFFC, "Ptr", iidAcc, "Ptr*", &pAcc) == 0 && pAcc) {
                    try {
                        acc := ComValue(9, pAcc)
                        try _ := acc.accName(0)
                        val := ""
                        try val := Trim(String(acc.accValue(0)), " `t`r`n")
                        if (val != "" && RegExMatch(val, "i)^[a-zA-Z][a-zA-Z0-9+\-.]*:")) {
                            if RegExMatch(val, "i)^https?://")
                                return val
                            if (bestSpecial == "" && !RegExMatch(val, "i)^about:blank$"))
                                bestSpecial := val
                        }
                    }
                }
            }
        }
        return bestSpecial
    }

    ; --- 通道 3（PWA 专属兜底）：通过 UIA 触发右上角应用菜单中的「复制网址 / Copy URL」 ---
    static ReadPwaUrlViaAppMenuFallback(hwnd) {
        global g_IsManualShowing
        url := ""

        try {
            uia := ComObject("{ff48dba4-60ef-4201-aa87-54103eef594e}", "{30cbe57d-d9d0-452a-ab13-7ac5ac4825ee}")
            if !uia
                return ""

            pRoot := 0
            ComCall(6, uia, "Ptr", hwnd, "Ptr*", &pRoot)
            if !pRoot
                return ""

            pMenuBtn := 0
            try {
                for btnCls in ["WebAppMenuButton", "BrowserAppMenuButton", "AppMenuButton"] {
                    pCand := this.FindUiaElementByClassName(uia, pRoot, btnCls)
                    if (pCand) {
                        if this.IsUiaElementVisibleOnScreen(pCand) {
                            pMenuBtn := pCand
                            break
                        }
                        ObjRelease(pCand)
                    }
                }
            } finally {
                ObjRelease(pRoot)
            }

            if !pMenuBtn
                return ""

            g_IsManualShowing := true
            SetTimer(() => (g_IsManualShowing := false), -1200)
            oldClip := SysUtils.SafeGetClipboardAll()

            menuOpened := false
            try {
                if (WinActive("A") != hwnd) {
                    SysUtils.BringToTop(hwnd)
                    WinWaitActive("ahk_id " . hwnd, , 0.6)
                    Sleep(30)
                }

                SysUtils.SafeSetClipboard("")

                ; 优先通过 InvokePattern (10000) 打开应用菜单
                pInvoke := 0
                try ComCall(16, pMenuBtn, "Int", 10000, "Ptr*", &pInvoke)
                if (pInvoke) {
                    try {
                        if (ComCall(3, pInvoke) == 0)
                            menuOpened := true
                    } finally {
                        ObjRelease(pInvoke)
                    }
                }

                ; 回退：使用 ExpandCollapsePattern (10005)
                if (!menuOpened) {
                    pExpand := 0
                    try ComCall(16, pMenuBtn, "Int", 10005, "Ptr*", &pExpand)
                    if (pExpand) {
                        try {
                            if (ComCall(3, pExpand) == 0)
                                menuOpened := true
                        } finally {
                            ObjRelease(pExpand)
                        }
                    }
                }

                if (menuOpened) {
                    Sleep(140)
                    clicked := false
                    Loop 5 {
                        if this.ClickChromeMenuCopyUrlItem(uia) {
                            clicked := true
                            break
                        }
                        Sleep(70)
                    }

                    if (clicked) {
                        if ClipWait(0.5, 1) {
                            url := Trim(SysUtils.SafeGetClipboard(), " `t`r`n")
                        }
                    } else {
                        SendEvent("{Esc}")
                        Sleep(30)
                    }
                }
            } finally {
                ObjRelease(pMenuBtn)
                SysUtils.SafeSetClipboard(oldClip)
            }
        }
        return url
    }

    ; --- 在当前可见的 Chrome 弹出菜单中定位并触发「复制网址 / Copy URL」 ---
    static ClickChromeMenuCopyUrlItem(uia) {
        varType := Buffer(24, 0)
        NumPut("UShort", 3, varType, 0)     ; VT_I4
        NumPut("Int", 50011, varType, 8)    ; UIA_MenuItemControlTypeId
        pCondItem := 0
        ComCall(23, uia, "Int", 30003, "Ptr", varType, "Ptr*", &pCondItem)
        if !pCondItem
            return false

        try {
            for winHwnd in WinGetList("ahk_exe chrome.exe") {
                if !WinExist("ahk_id " . winHwnd)
                    continue
                if !DllCall("User32\IsWindowVisible", "Ptr", winHwnd)
                    continue

                cls := ""
                try cls := WinGetClass("ahk_id " . winHwnd)
                if !InStr(cls, "Chrome_WidgetWin_")
                    continue

                pWinRoot := 0
                try ComCall(6, uia, "Ptr", winHwnd, "Ptr*", &pWinRoot)
                if !pWinRoot
                    continue

                try {
                    pArr := 0
                    try ComCall(6, pWinRoot, "Int", 4, "Ptr", pCondItem, "Ptr*", &pArr)
                    if !pArr
                        continue

                    try {
                        arrLen := 0
                        ComCall(3, pArr, "Int*", &arrLen)
                        Loop arrLen {
                            pItem := 0
                            ComCall(4, pArr, "Int", A_Index - 1, "Ptr*", &pItem)
                            if !pItem
                                continue
                            try {
                                itemName := Trim(this.ReadUiaStringProp(pItem, 30005))
                                if RegExMatch(itemName, "i)^(复制网址|复制链接|Copy URL)(\s|$|\()|复制网址|Copy URL") {
                                    pInvoke := 0
                                    try ComCall(16, pItem, "Int", 10000, "Ptr*", &pInvoke)
                                    if (pInvoke) {
                                        try {
                                            ComCall(3, pInvoke)
                                            return true
                                        } finally {
                                            ObjRelease(pInvoke)
                                        }
                                    }
                                }
                            } finally {
                                ObjRelease(pItem)
                            }
                        }
                    } finally {
                        ObjRelease(pArr)
                    }
                } finally {
                    ObjRelease(pWinRoot)
                }
            }
        } finally {
            ObjRelease(pCondItem)
        }
        return false
    }

    static IsUiaElementVisibleOnScreen(pElem) {
        if (!pElem)
            return false

        ; 1. 检查 UIA_IsOffscreenPropertyId (30022)
        outVar := Buffer(24, 0)
        if (ComCall(10, pElem, "Int", 30022, "Ptr", outVar) == 0) {
            isOffscreen := false
            if (NumGet(outVar, 0, "UShort") == 11) { ; VT_BOOL
                isOffscreen := (NumGet(outVar, 8, "Short") != 0)
            }
            DllCall("OleAut32\VariantClear", "Ptr", outVar)
            if (isOffscreen)
                return false
        }

        ; 2. 检查 BoundingRectangle 宽高必须 > 5px (过滤折叠/零尺寸占位控件)
        rectBuf := Buffer(16, 0)
        if (ComCall(43, pElem, "Ptr", rectBuf) == 0) {
            rL := NumGet(rectBuf, 0, "Int")
            rT := NumGet(rectBuf, 4, "Int")
            rR := NumGet(rectBuf, 8, "Int")
            rB := NumGet(rectBuf, 12, "Int")
            if ((rR - rL) > 5 && (rB - rT) > 5)
                return true
        }
        return false
    }

    static FindUiaElementByClassName(uia, pRoot, clsName) {
        bstr := DllCall("OleAut32\SysAllocString", "WStr", clsName, "Ptr")
        if !bstr
            return 0

        pFound := 0
        try {
            varCls := Buffer(24, 0)
            NumPut("UShort", 8, varCls, 0) ; VT_BSTR
            NumPut("Ptr", bstr, varCls, 8)

            pCond := 0
            ComCall(23, uia, "Int", 30012, "Ptr", varCls, "Ptr*", &pCond) ; UIA_ClassNamePropertyId
            if (pCond) {
                try {
                    ComCall(5, pRoot, "Int", 4, "Ptr", pCond, "Ptr*", &pFound) ; FindFirst(Descendants)
                } finally {
                    ObjRelease(pCond)
                }
            }
        } finally {
            DllCall("OleAut32\SysFreeString", "Ptr", bstr)
        }
        return pFound
    }

    static ReadUiaStringProp(pElem, propId) {
        val := ""
        outVar := Buffer(24, 0)
        if (ComCall(10, pElem, "Int", propId, "Ptr", outVar) == 0) {
            try {
                if (NumGet(outVar, 0, "UShort") == 8) { ; VT_BSTR
                    bstr := NumGet(outVar, 8, "Ptr")
                    if (bstr) {
                        val := StrGet(bstr, "UTF-16")
                    }
                }
            } finally {
                DllCall("OleAut32\VariantClear", "Ptr", outVar)
            }
        }
        return val
    }

    ; --- 标准窗口地址栏无痕兜底读 URL (临时屏蔽 ClipboardWatcher，读完恢复原剪贴板) ---
    static ReadUrlViaAddressBarFallback(hwnd) {
        global g_IsManualShowing
        url := ""

        g_IsManualShowing := true
        SetTimer(() => (g_IsManualShowing := false), -750)

        oldClip := SysUtils.SafeGetClipboardAll()
        try {
            if (WinActive("A") != hwnd) {
                SysUtils.BringToTop(hwnd)
                WinWaitActive("ahk_id " . hwnd, , 0.6)
                Sleep(30)
            }

            SysUtils.SafeSetClipboard("")
            SendEvent("{Blind}{Ctrl Up}{Shift Up}{Alt Up}{LWin Up}{RWin Up}")
            Sleep(20)
            SendEvent("{Ctrl Down}l{Ctrl Up}")
            Sleep(65)
            SendEvent("{Ctrl Down}c{Ctrl Up}")

            if ClipWait(0.35, 1) {
                url := Trim(SysUtils.SafeGetClipboard(), " `t`r`n")
            }
            SendEvent("{Esc}")
            Sleep(20)
        } finally {
            SysUtils.SafeSetClipboard(oldClip)
        }
        return url
    }

    ; --- 校验目标 URL，拦截浏览器内置页面与非法协议 ---
    static ValidateTargetUrl(url, &errMsg) {
        errMsg := ""
        cleanUrl := Trim(url, " `t`r`n")
        if (cleanUrl == "") {
            errMsg := "🚫 已拦截：当前为空白页或无法读取网页地址"
            return false
        }

        if RegExMatch(cleanUrl, "i)^(chrome|chrome-extension|chrome-search|chrome-untrusted|devtools|edge|about|view-source|javascript|data|blob):") {
            errMsg := "🚫 已拦截：浏览器内置/特殊页面不支持转换"
            return false
        }

        if RegExMatch(cleanUrl, "i)^file://") {
            errMsg := "🚫 已拦截：本地文件页面不支持转换"
            return false
        }

        if !RegExMatch(cleanUrl, "i)^https?://") {
            errMsg := "🚫 已拦截：仅支持普通网页 (http/https) 转换"
            return false
        }

        return true
    }

    ; --- 采集原窗口完整槽位与布局快照 ---
    static CaptureWindowSlotState(hwnd) {
        minMax := 0
        wx := 0, wy := 0, ww := 0, wh := 0
        try minMax := WinGetMinMax("ahk_id " . hwnd)
        try WinGetPos(&wx, &wy, &ww, &wh, "ahk_id " . hwnd)

        mon := 1
        slotIdx := 0
        try mon := WindowTileManager.GetWindowMonitor(hwnd)
        try slotIdx := WindowTileManager.GetWindowSlotIndex(hwnd, mon)

        wasPinned := WindowTileManager.pinnedWindows.Has(hwnd)
        pinSnapshot := ""
        if (wasPinned) {
            p := WindowTileManager.pinnedWindows[hwnd]
            pinSnapshot := {
                mon: p.mon,
                slotIdx: p.slotIdx,
                slot: p.slot,
                w: p.HasOwnProp("w") ? p.w : ww,
                h: p.HasOwnProp("h") ? p.h : wh
            }
        }

        return {
            minMax: minMax,
            x: wx,
            y: wy,
            w: ww,
            h: wh,
            mon: mon,
            slotIdx: slotIdx,
            wasPinned: wasPinned,
            pin: pinSnapshot
        }
    }

    ; --- 采集当前全部 Chrome 顶层主窗口句柄 ---
    static GetAllChromeTopWindows() {
        winMap := Map()
        try {
            for hwnd in WinGetList("ahk_class Chrome_WidgetWin_1") {
                if !WinExist("ahk_id " . hwnd)
                    continue
                proc := ""
                try proc := StrLower(WinGetProcessName("ahk_id " . hwnd))
                if (proc == "chrome.exe") {
                    winMap[hwnd] := true
                }
            }
        }
        return winMap
    }

    ; --- 高频轮询锁定刚创建的新 Chrome 窗口并第一时间阻止 WindowTileManager 自动分屏改槽 ---
    static WaitAndClaimNewChromeWindow(existingWins, origHwnd, timeoutMs := 6000) {
        newHwnd := 0
        startTime := A_TickCount

        while (A_TickCount - startTime < timeoutMs) {
            curWins := this.GetAllChromeTopWindows()
            for hwnd, _ in curWins {
                if (!existingWins.Has(hwnd) && hwnd != origHwnd) {
                    WindowTileManager.SuppressAutoTile(hwnd, 3000)

                    if !DllCall("User32\IsWindowVisible", "Ptr", hwnd)
                        continue

                    owner := DllCall("User32\GetWindow", "Ptr", hwnd, "UInt", 4, "Ptr")
                    if (owner != 0)
                        continue

                    w := 0, h := 0
                    try WinGetPos(,, &w, &h, "ahk_id " . hwnd)
                    if (w > 120 && h > 120) {
                        newHwnd := hwnd
                        break 2
                    }
                }
            }
            Sleep(15)
        }
        return newHwnd
    }

    ; --- 将新窗口精准定位至原窗口继承的显示器、槽位、最大化或置顶状态 ---
    static ApplyInheritedSlotState(newHwnd, origHwnd, state, isClosingOrig := false) {
        if (!newHwnd || !WinExist("ahk_id " . newHwnd))
            return

        WindowTileManager.SuppressAutoTile(newHwnd, 3000)

        if (state.wasPinned && IsObject(state.pin)) {
            if (WindowTileManager.pinnedWindows.Has(origHwnd)) {
                WindowTileManager.pinnedWindows.Delete(origHwnd)
                if WinExist("ahk_id " . origHwnd) {
                    try WinSetAlwaysOnTop(0, "ahk_id " . origHwnd)
                }
            }

            if (WinGetMinMax("ahk_id " . newHwnd) != 0)
                try WinRestore("ahk_id " . newHwnd)

            try WinMove(state.x, state.y, state.w, state.h, "ahk_id " . newHwnd)
            try WinSetAlwaysOnTop(1, "ahk_id " . newHwnd)

            actW := 0, actH := 0
            try WinGetPos(,, &actW, &actH, "ahk_id " . newHwnd)

            WindowTileManager.pinnedWindows[newHwnd] := {
                mon: state.pin.mon,
                slotIdx: state.pin.slotIdx,
                slot: state.pin.slot,
                time: A_TickCount,
                w: (actW > 0 ? actW : state.w),
                h: (actH > 0 ? actH : state.h),
                graceTime: A_TickCount + 1500
            }

            if (!isClosingOrig && origHwnd && WinExist("ahk_id " . origHwnd)) {
                try WindowTileManager.EvacuateSlot(state.pin.mon, state.pin.slotIdx, newHwnd)
            }
        } else if (state.minMax == 1) {
            curMinMax := 0
            try curMinMax := WinGetMinMax("ahk_id " . newHwnd)
            if (curMinMax == -1 || (curMinMax == 1 && state.mon > 0 && WindowTileManager.GetWindowMonitor(newHwnd) != state.mon)) {
                try WinRestore("ahk_id " . newHwnd)
                Sleep(20)
                curMinMax := 0
            }
            mwL := state.x, mwT := state.y, mwR := state.x + state.w, mwB := state.y + state.h
            if (state.mon > 0)
                try MonitorGetWorkArea(state.mon, &mwL, &mwT, &mwR, &mwB)
            if (curMinMax != 1) {
                try WinMove(mwL, mwT, mwR - mwL, mwB - mwT, "ahk_id " . newHwnd)
                Sleep(20)
            }
            try WinMaximize("ahk_id " . newHwnd)
            if (WinExist("ahk_id " . newHwnd) && WinGetMinMax("ahk_id " . newHwnd) != 1)
                DllCall("User32\ShowWindow", "Ptr", newHwnd, "Int", 3) ; SW_MAXIMIZE 兜底
        } else {
            if (WinGetMinMax("ahk_id " . newHwnd) != 0)
                try WinRestore("ahk_id " . newHwnd)

            try WinMove(state.x, state.y, state.w, state.h, "ahk_id " . newHwnd)
        }

        if (state.mon > 0 && state.slotIdx > 0) {
            WindowTileManager.slotLastActiveTime[state.mon . "_" . state.slotIdx] := A_TickCount
        }

        SysUtils.BringToTop(newHwnd)
    }

    ; --- 延迟复检：防止 Chrome 首帧自绘时回写上次默认窗口坐标覆盖继承槽位 ---
    static ReassertInheritedSlotState(newHwnd, state) {
        if (!newHwnd || !WinExist("ahk_id " . newHwnd))
            return

        if (state.minMax == 1) {
            curMinMax := 0
            try curMinMax := WinGetMinMax("ahk_id " . newHwnd)
            wrongMon := (curMinMax == 1 && state.mon > 0 && WindowTileManager.GetWindowMonitor(newHwnd) != state.mon)
            if (curMinMax != 1 || wrongMon) {
                if (curMinMax == -1 || wrongMon) {
                    try WinRestore("ahk_id " . newHwnd)
                    Sleep(20)
                }
                mwL := state.x, mwT := state.y, mwR := state.x + state.w, mwB := state.y + state.h
                if (state.mon > 0)
                    try MonitorGetWorkArea(state.mon, &mwL, &mwT, &mwR, &mwB)
                try WinMove(mwL, mwT, mwR - mwL, mwB - mwT, "ahk_id " . newHwnd)
                Sleep(20)
                try WinMaximize("ahk_id " . newHwnd)
                if (WinExist("ahk_id " . newHwnd) && WinGetMinMax("ahk_id " . newHwnd) != 1)
                    DllCall("User32\ShowWindow", "Ptr", newHwnd, "Int", 3) ; SW_MAXIMIZE 兜底
            }
        } else {
            cx := 0, cy := 0, cw := 0, ch := 0
            try WinGetPos(&cx, &cy, &cw, &ch, "ahk_id " . newHwnd)
            if (Abs(cx - state.x) > 8 || Abs(cy - state.y) > 8 || Abs(cw - state.w) > 8 || Abs(ch - state.h) > 8) {
                if (WinGetMinMax("ahk_id " . newHwnd) != 0)
                    try WinRestore("ahk_id " . newHwnd)
                try WinMove(state.x, state.y, state.w, state.h, "ahk_id " . newHwnd)
            }

            if (state.wasPinned && WindowTileManager.pinnedWindows.Has(newHwnd)) {
                actW := 0, actH := 0
                try WinGetPos(,, &actW, &actH, "ahk_id " . newHwnd)
                pData := WindowTileManager.pinnedWindows[newHwnd]
                if (actW > 0 && actH > 0) {
                    pData.w := actW
                    pData.h := actH
                }
                pData.graceTime := A_TickCount + 1000
            }
        }
        SysUtils.BringToTop(newHwnd)
    }
}

; 全局别名供 RadialCluster 悬浮图标 (pwa.png) 调用
TriggerToggleChromeAppMode(*) => PWAManager.ToggleChromeAppMode(true)