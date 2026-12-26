#Requires AutoHotkey v2.0
; ==============================================================================
; 文件: Z-Modules\browser\CalcPlot3DSearch.ahk
; 说明: CalcPlot3D 3D 数学绘图独立普通窗口调度模块
;       始终新建独立普通 Chrome 窗口 -> 句柄差集锁定新窗口 -> gi 聚焦输入框 -> 全选 -> 粘贴 -> Enter 回车
; ==============================================================================

class CalcPlot3DSearch {
    static isBusy := false

    ; --- 提取剪贴板数学表达式文本 (兼容多行表达式收敛与图像拦截) ---
    static ExtractMathExpression(&isImageOnly := false) {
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

        ; 将多行表达式收敛为单行（CalcPlot3D 函数输入框为单行 <input>）
        expr := RegExReplace(trimmed, "[\r\n\t]+", " ")
        expr := RegExReplace(expr, "\s{2,}", " ")
        return Trim(expr, " ")
    }

    ; --- 解析 Chrome 可执行文件路径 ---
    static ResolveChromeExe() {
        global PATH_Chrome
        if (IsSet(PATH_Chrome) && PATH_Chrome != "" && FileExist(PATH_Chrome))
            return PATH_Chrome

        candidates := [
            EnvGet("LOCALAPPDATA") "\Google\Chrome\Application\chrome.exe",
            A_ProgramFiles "\Google\Chrome\Application\chrome.exe",
            EnvGet("ProgramFiles(x86)") "\Google\Chrome\Application\chrome.exe"
        ]
        for p in candidates {
            if (p != "" && FileExist(p))
                return p
        }
        return "chrome.exe"
    }

    ; --- 采集当前所有 Chrome 顶层窗口句柄集合 (用于启动后差集捕获新窗口) ---
    static GetAllChromeTopWindows() {
        winMap := Map()
        for hwnd in WinGetList("ahk_exe chrome.exe") {
            if !WinExist("ahk_id " . hwnd)
                continue
            cls := ""
            try cls := WinGetClass("ahk_id " . hwnd)
            if (cls == "Chrome_WidgetWin_1") {
                winMap[hwnd] := true
            }
        }
        return winMap
    }

    ; --- 校验是否为合法的新建独立普通浏览器窗口 (排除子弹窗/工具浮窗/已存在PWA) ---
    static IsValidNewBrowserWindow(hwnd) {
        if (!hwnd || !WinExist("ahk_id " . hwnd))
            return false

        proc := ""
        cls  := ""
        try {
            proc := StrLower(WinGetProcessName("ahk_id " . hwnd))
            cls  := WinGetClass("ahk_id " . hwnd)
        } catch {
            return false
        }

        if (proc != "chrome.exe" || cls != "Chrome_WidgetWin_1")
            return false

        if !DllCall("User32\IsWindowVisible", "Ptr", hwnd)
            return false

        ; 排除附属子弹窗/扩展浮窗
        owner := DllCall("User32\GetWindow", "Ptr", hwnd, "UInt", 4, "Ptr")
        if (owner != 0)
            return false

        exStyle := 0
        try exStyle := WinGetExStyle("ahk_id " . hwnd)
        if ((exStyle & 0x00000080) && !(exStyle & 0x00040000))
            return false

        ww := 0, wh := 0
        try WinGetPos(,, &ww, &wh, "ahk_id " . hwnd)
        if (ww < 200 || wh < 150)
            return false

        return true
    }

    ; --- 轮询等待并返回刚创建的全新 Chrome 窗口句柄 ---
    static WaitForNewChromeWindow(existingHwnds, timeoutMs := 8000) {
        startTick := A_TickCount
        while (A_TickCount - startTick < timeoutMs) {
            for hwnd in WinGetList("ahk_exe chrome.exe") {
                if existingHwnds.Has(hwnd)
                    continue
                if this.IsValidNewBrowserWindow(hwnd) {
                    return hwnd
                }
            }
            Sleep(50)
        }
        return 0
    }

    ; --- 等待新窗口完成目标网页导航与标题提交 ---
    static WaitForPageLoaded(hwnd, timeoutMs := 8000) {
        startTick := A_TickCount
        while (A_TickCount - startTick < timeoutMs) {
            if !WinExist("ahk_id " . hwnd)
                return false

            title := ""
            try title := Trim(WinGetTitle("ahk_id " . hwnd))

            ; 排除空白新标签页过渡状态，确认已开始/完成加载目标网页
            if (title != ""
             && !RegExMatch(title, "i)^(New Tab|新标签页|Untitled|无标题|about:blank)(\s*-\s*Google Chrome)?$")) {
                if (InStr(title, "CalcPlot3D") || InStr(title, "LibreTexts") || InStr(title, "c3d.libretexts.org")) {
                    return true
                }
                ; 若标题已更新为具体网页标题且已过 600ms，亦视为页面已提交
                if (A_TickCount - startTick >= 600) {
                    return true
                }
            }
            Sleep(80)
        }
        return WinExist("ahk_id " . hwnd) ? true : false
    }

    ; --- 在确认激活的目标新窗口中执行 gi -> Ctrl+A -> Ctrl+V -> Enter ---
    static FocusInputAndPaste(targetHwnd, exprText) {
        if (!targetHwnd || !WinExist("ahk_id " . targetHwnd))
            return

        SysUtils.BringToTop(targetHwnd)
        WinWaitActive("ahk_id " . targetHwnd, , 2.0)

        ; 严格门控：确保当前前台焦点窗口就是刚打开的新普通网页窗口，绝不误传给其它窗口
        if (WinActive("A") != targetHwnd) {
            SysUtils.ShowTip("⚠️ 未能聚焦到新建的 CalcPlot3D 窗口，已取消输入", 1800)
            return
        }

        rawClip := SysUtils.SafeGetClipboard()
        needRestoreClip := false
        oldClip := ""

        if (rawClip !== exprText) {
            oldClip := SysUtils.SafeGetClipboardAll()
            ClipboardWatcher.SuppressAutoImage(1500)
            if SysUtils.SafeSetClipboard(exprText) {
                needRestoreClip := true
            }
        }

        try {
            ; 1. 彻底释放粘滞修饰键，防止 g / i 变成组合快捷键
            SendEvent("{Blind}{Ctrl Up}{Shift Up}{Alt Up}{LWin Up}{RWin Up}")
            Sleep(35)

            ; 2. 触发 Vimium 快捷键 gi 聚焦页面首个输入框
            SendEvent("g")
            Sleep(65)
            SendEvent("i")
            Sleep(130)

            ; 3. 全选输入框已有内容 (Ctrl+A) -> 粘贴剪贴板文本 (Ctrl+V) -> 回车确认 ({Enter})
            SendEvent("^a")
            Sleep(50)
            SendEvent("^v")
            Sleep(70)
            SendEvent("{Enter}")
            Sleep(50)

            preview := (StrLen(exprText) > 28) ? (SubStr(exprText, 1, 28) . "…") : exprText
            SysUtils.ShowTip("📐 已填入并绘制：" . preview, 1500)
        } finally {
            if (needRestoreClip && IsObject(oldClip)) {
                ClipboardWatcher.SuppressAutoImage(1500)
                SysUtils.SafeSetClipboard(oldClip)
            }
        }
    }

    ; --- 主调度入口：始终使用新的独立普通网页窗口打开并自动填入剪贴板文本 ---
    static Execute(*) {
        global URL_CalcPlot3D
        RadialCluster.HideAll()

        if (this.isBusy)
            return

        isImageOnly := false
        exprText := this.ExtractMathExpression(&isImageOnly)
        if (exprText == "") {
            SysUtils.ShowTip(isImageOnly ? "⚠️ 当前剪贴板为图片，无可用数学表达式文本" : "⚠️ 剪贴板中无有效文本", 1500)
            return
        }

        this.isBusy := true
        try {
            targetUrl := (IsSet(URL_CalcPlot3D) && URL_CalcPlot3D != "")
                ? URL_CalcPlot3D
                : "https://c3d.libretexts.org/CalcPlot3D/index.html"

            chromeExe := this.ResolveChromeExe()

            ; 1. 启动前记录现有全部 Chrome 顶层句柄，杜绝与 Gemini PWA 等已有窗口混淆
            existingHwnds := this.GetAllChromeTopWindows()

            ; 2. 强制以新的独立普通浏览器窗口打开目标网址 (--new-window，不加 --app)
            try {
                Run('"' . chromeExe . '" --new-window "' . targetUrl . '"')
            } catch as err {
                SysUtils.ShowTip("❌ 启动 Chrome 打开 CalcPlot3D 失败：" . err.Message, 2200)
                return
            }

            ; 3. 捕获新增的独立普通浏览器窗口句柄
            newHwnd := this.WaitForNewChromeWindow(existingHwnds, 8000)
            if (!newHwnd) {
                SysUtils.ShowTip("⚠️ 等待新建 CalcPlot3D 窗口超时", 1800)
                return
            }

            ; 4. 等待网页加载提交并留出前端渲染与 Vimium 注入时间
            this.WaitForPageLoaded(newHwnd, 8000)
            Sleep(1200)

            ; 5. 聚焦新窗口并执行 gi + 全选 + 粘贴 + Enter
            this.FocusInputAndPaste(newHwnd, exprText)
        } finally {
            this.isBusy := false
        }
    }
}

; ==============================================================================
;           【全局悬浮图标回调入口】
; ==============================================================================
TriggerCalcPlot3DSearch(*)    => CalcPlot3DSearch.Execute()
TriggerCalcPlot3DNewWindow(*) => CalcPlot3DSearch.Execute()