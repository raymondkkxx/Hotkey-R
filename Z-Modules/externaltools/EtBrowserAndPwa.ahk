#Requires AutoHotkey v2.0
; ==============================================================================
; 文件: Z-Modules\externaltools\EtBrowserAndPwa.ahk
; 说明: 浏览器新窗口唤起、Chrome PWA 强开与管理器调起、
;       浏览器标签页快捷关闭/恢复 (close-session.png)、百度网盘 PWA、WPS 云盘与 WPS 听记普通网页窗口
; ==============================================================================

OpenChromeNewWindow() {
    global PATH_Chrome
    targetExe := (IsSet(PATH_Chrome) && PATH_Chrome != "" && FileExist(PATH_Chrome)) ? PATH_Chrome : ""
    if (targetExe == "") {
        for p in [A_ProgramFiles "\Google\Chrome\Application\chrome.exe", EnvGet("LOCALAPPDATA") "\Google\Chrome\Application\chrome.exe"] {
            if (p != "" && FileExist(p)) {
                targetExe := p
                break
            }
        }
    }

    if (targetExe == "" || !FileExist(targetExe)) {
        SysUtils.ShowTip("无法启动：未在系统中找到 Chrome 浏览器")
        return
    }
    try {
        Run('"' targetExe '" --new-window')
    } catch as err {
        SysUtils.ShowTip("启动 Chrome 失败: " . err.Message)
    }
}

OpenFirefoxNewWindow() {
    global PATH_Firefox
    targetExe := (IsSet(PATH_Firefox) && PATH_Firefox != "" && FileExist(PATH_Firefox)) ? PATH_Firefox : ""
    if (targetExe == "") {
        for p in [A_ProgramFiles "\Mozilla Firefox\firefox.exe", EnvGet("ProgramFiles(x86)") "\Mozilla Firefox\firefox.exe"] {
            if (p != "" && FileExist(p)) {
                targetExe := p
                break
            }
        }
    }

    if (targetExe == "" || !FileExist(targetExe)) {
        SysUtils.ShowTip("无法启动：未在系统中找到 Firefox 浏览器")
        return
    }
    try {
        Run('"' targetExe '" -new-window')
    } catch as err {
        SysUtils.ShowTip("启动 Firefox 失败: " . err.Message)
    }
}

OpenEdgeNewWindow() {
    global PATH_Edge
    targetExe := (IsSet(PATH_Edge) && PATH_Edge != "" && FileExist(PATH_Edge)) ? PATH_Edge : ""
    if (targetExe == "") {
        for p in [EnvGet("ProgramFiles(x86)") "\Microsoft\Edge\Application\msedge.exe", A_ProgramFiles "\Microsoft\Edge\Application\msedge.exe"] {
            if (p != "" && FileExist(p)) {
                targetExe := p
                break
            }
        }
    }

    if (targetExe == "" || !FileExist(targetExe)) {
        SysUtils.ShowTip("无法启动：未在系统中找到 Edge 浏览器")
        return
    }
    try {
        Run('"' targetExe '" --new-window')
    } catch as err {
        SysUtils.ShowTip("启动 Edge 失败: " . err.Message)
    }
}

; --- 无论按几次，无脑新开独立 PWA 窗口 (--new-window --app) ---
RunChromePWA(URL) {
    global PATH_Chrome
    if (PATH_Chrome != "" && FileExist(PATH_Chrome)) {
        try {
            Run('"' PATH_Chrome '" --new-window --app="' URL '"')
        } catch as err {
            SysUtils.ShowTip("❌ 启动 PWA 失败: " . err.Message, -2000)
        }
    } else {
        SysUtils.ShowTip("无法启动：未在系统中找到 Chrome 浏览器`n" . PATH_Chrome, -2500)
    }
}

; --- 调起 Python PWA 可视化管理器 ---
LaunchPWAManager() {
    global PATH_PWAManagerVbs, PATH_PWAManagerPy
    SplitPath(PATH_PWAManagerPy,, &workDir)

    if FileExist(PATH_PWAManagerVbs) {
        try {
            Run('wscript.exe "' PATH_PWAManagerVbs '"', workDir)
            SysUtils.ShowTip("⚙️ 正在打开 PWA 快捷启动管理器...", -1200)
            return
        }
    }

    if FileExist(PATH_PWAManagerPy) {
        pywExe := SysUtils.ResolveValidPythonw(workDir)
        try {
            Run('"' pywExe '" "' PATH_PWAManagerPy '"', workDir)
            SysUtils.ShowTip("⚙️ 正在打开 PWA 快捷启动管理器...", -1200)
            return
        }
    }

    SysUtils.ShowTip("❌ 未找到 PWA 管理器脚本：`n" . PATH_PWAManagerPy, -2500)
}

; ==============================================================================
;           【浏览器标签页快捷关闭 / 恢复 (close-session.png)】
;   - 支持 Chrome / Edge / Firefox 及 Chrome --app PWA 独立窗口
;   - 空间位置优先：以唤起悬浮面板时的初始鼠标坐标为参考点精准定位浏览器窗口
;   - 静默执行无 Toast 提示，完成后刷新 3s 专属保活延时并恢复面板置顶
; ==============================================================================

IsValidBrowserTabTargetWindow(hwnd, myPID := 0) {
    if (!hwnd || !WinExist("ahk_id " . hwnd))
        return false

    if (!myPID)
        myPID := ProcessExist()

    try {
        if (WinGetPID("ahk_id " . hwnd) == myPID)
            return false
    } catch {
        return false
    }

    title := ""
    try title := Trim(WinGetTitle("ahk_id " . hwnd))
    catch
        return false
    if (title == "" || title == "RaymondPinnedCluster")
        return false

    if !DllCall("User32\IsWindowVisible", "Ptr", hwnd)
        return false

    minMax := 0
    try minMax := WinGetMinMax("ahk_id " . hwnd)
    catch
        return false
    if (minMax == -1)
        return false

    cloaked := 0
    DllCall("dwmapi\DwmGetWindowAttribute", "Ptr", hwnd, "UInt", 14, "UInt*", &cloaked, "UInt", 4)
    if (cloaked != 0)
        return false

    exStyle := 0
    try exStyle := WinGetExStyle("ahk_id " . hwnd)
    catch
        return false
    if ((exStyle & 0x00000080) && !(exStyle & 0x00040000))
        return false

    owner := DllCall("User32\GetWindow", "Ptr", hwnd, "UInt", 4, "Ptr")
    if (owner != 0)
        return false

    ww := 0, wh := 0
    try WinGetPos(,, &ww, &wh, "ahk_id " . hwnd)
    catch
        return false
    if (ww < 150 || wh < 120)
        return false

    proc := ""
    cls  := ""
    try {
        proc := StrLower(WinGetProcessName("ahk_id " . hwnd))
        cls  := WinGetClass("ahk_id " . hwnd)
    } catch {
        return false
    }

    isBrowser := ((proc == "chrome.exe" || proc == "msedge.exe") && cls == "Chrome_WidgetWin_1")
              || (proc == "firefox.exe" && cls == "MozillaWindowClass")
    if (!isBrowser)
        return false

    ; 排除开发者工具 (DevTools) 与画中画 (Picture-in-Picture)，允许普通窗口与 PWA 独立窗口
    if RegExMatch(title, "i)^(DevTools|开发者工具)(\s|-|$)")
        return false
    if RegExMatch(title, "i)^(Picture in picture|Picture-in-Picture|画中画)(\s|$)")
        return false

    return true
}

ResolveBrowserTabTargetWindow() {
    global g_LastActiveTargetWin
    myPID := ProcessExist()

    ; 优先使用鼠标唤起悬浮面板时的初始位置作为空间参考点；从固定面板触发时回退到当前鼠标位置
    refX := 0, refY := 0
    if (RadialCluster.hasInvokePos) {
        refX := RadialCluster.invokeMouseX
        refY := RadialCluster.invokeMouseY
    } else {
        oldCoord := A_CoordModeMouse
        CoordMode("Mouse", "Screen")
        MouseGetPos(&refX, &refY)
        CoordMode("Mouse", oldCoord)
    }

    static skipClasses := Map(
        "Progman", true,
        "WorkerW", true,
        "Shell_TrayWnd", true,
        "Shell_SecondaryTrayWnd", true,
        "Windows.UI.Core.CoreWindow", true,
        "XamlExplorerHostIslandWindow", true,
        "Shell_InputSwitchTopLevelWindow", true,
        "NotifyIconOverflowWindow", true,
        "TaskListThumbnailWnd", true,
        "MultitaskingViewFrame", true,
        "ForegroundStaging", true
    )

    ; 1. 空间位置优先：沿 Z 序检查参考点正下方最顶层的常规应用窗口；同时记录其后方的浏览器作兜底
    sawTopAppWindow := false
    underlyingBrowser := 0

    for hwnd in WinGetList() {
        if (!hwnd || !WinExist("ahk_id " . hwnd))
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
        catch
            continue
        if (cls == "" || skipClasses.Has(cls))
            continue

        title := ""
        try title := Trim(WinGetTitle("ahk_id " . hwnd))
        catch
            continue
        if (title == "" || title == "RaymondPinnedCluster")
            continue

        wx := 0, wy := 0, ww := 0, wh := 0
        try WinGetPos(&wx, &wy, &ww, &wh, "ahk_id " . hwnd)
        catch
            continue
        if (ww <= 0 || wh <= 0)
            continue

        if (refX >= wx && refX < (wx + ww) && refY >= wy && refY < (wy + wh)) {
            if (IsValidBrowserTabTargetWindow(hwnd, myPID)) {
                if (!sawTopAppWindow)
                    return hwnd
                if (!underlyingBrowser)
                    underlyingBrowser := hwnd
            }
            sawTopAppWindow := true
        }
    }

    ; 2. 参考点正顶层不是浏览器时，回退至当前前景窗口
    actHwnd := WinActive("A")
    if (actHwnd) {
        rootAct := DllCall("User32\GetAncestor", "Ptr", actHwnd, "UInt", 2, "Ptr")
        candAct := (rootAct && WinExist("ahk_id " . rootAct)) ? rootAct : actHwnd
        if (IsValidBrowserTabTargetWindow(candAct, myPID))
            return candAct
    }

    ; 3. 回退至最近活动目标窗口
    if (IsSet(g_LastActiveTargetWin) && g_LastActiveTargetWin) {
        rootLast := DllCall("User32\GetAncestor", "Ptr", g_LastActiveTargetWin, "UInt", 2, "Ptr")
        candLast := (rootLast && WinExist("ahk_id " . rootLast)) ? rootLast : g_LastActiveTargetWin
        if (IsValidBrowserTabTargetWindow(candLast, myPID))
            return candLast
    }

    ; 4. 最后回退至参考点下方被遮挡的最顶层浏览器窗口
    if (underlyingBrowser && IsValidBrowserTabTargetWindow(underlyingBrowser, myPID))
        return underlyingBrowser

    return 0
}

SendBrowserTabShortcut(actionType := "close") {
    global g_FloatingGuisActive
    static isBusy := false

    if (isBusy)
        return

    isBusy := true
    try {
        targetHwnd := ResolveBrowserTabTargetWindow()
        if (!targetHwnd || !WinExist("ahk_id " . targetHwnd))
            return

        wasActive := (WinActive("A") == targetHwnd)
        if (!wasActive) {
            SysUtils.BringToTop(targetHwnd)
            WinWaitActive("ahk_id " . targetHwnd, , 0.35)
        }

        ; 严格焦点门控：仅当前台窗口确实是已校验的浏览器窗口时才发送快捷键
        if (!WinExist("ahk_id " . targetHwnd) || WinActive("A") != targetHwnd || !IsValidBrowserTabTargetWindow(targetHwnd))
            return

        Sleep(wasActive ? 15 : 25)
        SendEvent("{Blind}{Ctrl Up}{Shift Up}{Alt Up}{LWin Up}{RWin Up}")
        Sleep(10)

        if (actionType == "restore") {
            ; vk54 = T，确保中英文输入法下均稳定触发 Ctrl+Shift+T
            SendEvent("{Ctrl Down}{Shift Down}")
            Sleep(15)
            SendEvent("{vk54}")
            Sleep(15)
            SendEvent("{Shift Up}{Ctrl Up}")
        } else {
            ; vk57 = W，确保中英文输入法下均稳定触发 Ctrl+W
            SendEvent("{Ctrl Down}")
            Sleep(15)
            SendEvent("{vk57}")
            Sleep(15)
            SendEvent("{Ctrl Up}")
        }
    } finally {
        isBusy := false
        if (g_FloatingGuisActive) {
            RadialCluster.ExtendDisplay(RadialCluster.GetCloseSessionDuration())
        }
    }
}

; 左键：精准关闭浏览器标签页 / PWA 窗口 (Ctrl+W)
TriggerCloseBrowserTab(*) => SendBrowserTabShortcut("close")

; 右键：精准恢复刚关闭的浏览器标签页 / 窗口 (Ctrl+Shift+T)
TriggerRestoreBrowserTab(*) => SendBrowserTabShortcut("restore")

; ==============================================================================
;           【百度网盘 PWA 独立网页窗口 (baidunetdisk.png / \ + b)】
; ==============================================================================

TriggerBaiduNetdiskPwa(*) {
    global URL_BaiduNetdisk
    RadialCluster.HideAll()
    targetUrl := (IsSet(URL_BaiduNetdisk) && URL_BaiduNetdisk != "")
        ? URL_BaiduNetdisk
        : "https://pan.baidu.com/disk/main#/index?category=all"
    RunChromePWA(targetUrl)
}

; ==============================================================================
;           【WPS 云盘普通网页窗口 (wps.png)】
; ==============================================================================

TriggerWpsDrive(*) {
    global URL_WpsDrive, PATH_Chrome, PATH_Edge
    RadialCluster.HideAll()
    targetUrl := (IsSet(URL_WpsDrive) && URL_WpsDrive != "")
        ? URL_WpsDrive
        : "https://www.kdocs.cn/mine/605766337559"

    targetExe := (IsSet(PATH_Chrome) && PATH_Chrome != "" && FileExist(PATH_Chrome)) ? PATH_Chrome : ""
    if (targetExe == "") {
        for p in [
            EnvGet("LOCALAPPDATA") "\Google\Chrome\Application\chrome.exe",
            A_ProgramFiles "\Google\Chrome\Application\chrome.exe",
            EnvGet("ProgramFiles(x86)") "\Google\Chrome\Application\chrome.exe"
        ] {
            if (p != "" && FileExist(p)) {
                targetExe := p
                break
            }
        }
    }
    if (targetExe == "" && IsSet(PATH_Edge) && PATH_Edge != "" && FileExist(PATH_Edge)) {
        targetExe := PATH_Edge
    }

    if (targetExe == "" || !FileExist(targetExe)) {
        SysUtils.ShowTip("无法启动：未在系统中找到 Chrome 或 Edge 浏览器", -2000)
        return
    }

    try {
        Run('"' targetExe '" --new-window "' targetUrl '"')
    } catch as err {
        SysUtils.ShowTip("❌ 打开 WPS 云盘失败: " . err.Message, -2000)
    }
}

; ==============================================================================
;           【WPS 听记/速记普通网页窗口 (wps-tingji.png)】
; ==============================================================================

TriggerWpsTingji(*) {
    global URL_WpsSuji, PATH_Chrome, PATH_Edge
    RadialCluster.HideAll()
    targetUrl := (IsSet(URL_WpsSuji) && URL_WpsSuji != "")
        ? URL_WpsSuji
        : "https://suji.wps.cn/"

    targetExe := (IsSet(PATH_Chrome) && PATH_Chrome != "" && FileExist(PATH_Chrome)) ? PATH_Chrome : ""
    if (targetExe == "") {
        for p in [
            EnvGet("LOCALAPPDATA") "\Google\Chrome\Application\chrome.exe",
            A_ProgramFiles "\Google\Chrome\Application\chrome.exe",
            EnvGet("ProgramFiles(x86)") "\Google\Chrome\Application\chrome.exe"
        ] {
            if (p != "" && FileExist(p)) {
                targetExe := p
                break
            }
        }
    }
    if (targetExe == "" && IsSet(PATH_Edge) && PATH_Edge != "" && FileExist(PATH_Edge)) {
        targetExe := PATH_Edge
    }

    if (targetExe == "" || !FileExist(targetExe)) {
        SysUtils.ShowTip("无法启动：未在系统中找到 Chrome 或 Edge 浏览器", -2000)
        return
    }

    try {
        Run('"' targetExe '" --new-window "' targetUrl '"')
    } catch as err {
        SysUtils.ShowTip("❌ 打开 WPS 听记失败: " . err.Message, -2000)
    }
}