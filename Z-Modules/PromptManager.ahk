#Requires AutoHotkey v2.0
; ==============================================================================
; 文件: Z-Modules\PromptManager.ahk
; 说明: 独立提示词管理器 AHK 桥接引擎 (服务非阻塞预热、30s 冷却、前景窗口锁定、自动粘贴与剪贴板保底)
; ==============================================================================

class PromptManager {
    static lastTargetHwnd       := 0
    static pollCount            := 0
    static isPasting            := false
    static pollTimerFn          := ""
    static lastServerLaunchTick := 0
    static serverLaunchCooldown := 30000

    ; --- 初始化：注册 Win32 广播消息监听 ---
    static Init() {
        static msgPaste := DllCall("User32\RegisterWindowMessage", "Str", "RAYMOND_PROMPT_PASTE_TRIGGER", "UInt")
        if (msgPaste) {
            OnMessage(msgPaste, (wParam, lParam, msg, hwnd) => SetTimer(() => PromptManager.ProcessSelectedPrompt(wParam), -10))
        }
        this.pollTimerFn := () => PromptManager.PollSelectedPromptFile()
    }

    ; --- 呼出提示词管理器主面板 (` + d 或点击 prompt.png 悬浮图标) ---
    static Show(openSetting := false) {
        global PORT_PromptManager, g_LastActiveTargetWin
        RadialCluster.HideAll()

        port := IsSet(PORT_PromptManager) ? PORT_PromptManager : "15059"

        ; 1. 锁定触发前的目标前景窗口句柄，用于确认后自动回填粘贴
        actHwnd := WinExist("A")
        myPID := ProcessExist()
        if (actHwnd) {
            try {
                if (WinGetPID("ahk_id " . actHwnd) != myPID && !this.IsPromptServerWindow(actHwnd)) {
                    this.lastTargetHwnd := actHwnd
                }
            }
        }
        if (!this.lastTargetHwnd && IsSet(g_LastActiveTargetWin) && g_LastActiveTargetWin && WinExist("ahk_id " . g_LastActiveTargetWin)) {
            this.lastTargetHwnd := g_LastActiveTargetWin
        }

        ; 2. 获取鼠标当前屏幕物理坐标
        oldCoord := A_CoordModeMouse
        CoordMode("Mouse", "Screen")
        MouseGetPos(&mX, &mY)
        CoordMode("Mouse", oldCoord)

        ; 3. 清理残留的旧选择旗语文件并启动短时轮询兜底
        selFile := A_ScriptDir "\Z-Resources\prompts\selected_prompt.json"
        if FileExist(selFile) {
            try FileDelete(selFile)
        }
        this.StartFallbackPoll()

        endpoint := openSetting ? "/setting" : "/show"
        payload := '{"x": ' . mX . ', "y": ' . mY . ', "target_hwnd": ' . this.lastTargetHwnd . '}'

        DllCall("User32\AllowSetForegroundWindow", "Int", -1)
        res := HttpHelper.PostJson("http://127.0.0.1:" . port . endpoint, payload, false, 200)
        if (res != "" && InStr(res, "OK"))
            return

        if this.EnsureServerRunning(true) {
            res2 := HttpHelper.PostJson("http://127.0.0.1:" . port . endpoint, payload, false, 450)
            if (res2 != "" && InStr(res2, "OK"))
                return
        }

        SysUtils.ShowTip("⚠️ 提示词管理器服务未响应 (端口 " . port . ")", -2000)
    }

    ; --- 兜底轮询：面板打开期间每 120ms 检查一次 selected_prompt.json (最多持续 60 秒) ---
    static StartFallbackPoll() {
        this.pollCount := 0
        if (this.pollTimerFn == "")
            this.pollTimerFn := () => PromptManager.PollSelectedPromptFile()
        SetTimer(this.pollTimerFn, 120)
    }

    static StopFallbackPoll() {
        if (this.pollTimerFn != "")
            SetTimer(this.pollTimerFn, 0)
        this.pollCount := 0
    }

    static PollSelectedPromptFile() {
        this.pollCount++
        if (this.pollCount > 500) {
            this.StopFallbackPoll()
            return
        }
        selFile := A_ScriptDir "\Z-Resources\prompts\selected_prompt.json"
        if FileExist(selFile) {
            this.ProcessSelectedPrompt(this.lastTargetHwnd)
        }
    }

    ; --- 核心执行：读取选中的提示词 -> 写入剪贴板保底 -> 尝试原地自动粘贴 ---
    static ProcessSelectedPrompt(wParamHwnd := 0) {
        if (this.isPasting)
            return

        selFile := A_ScriptDir "\Z-Resources\prompts\selected_prompt.json"
        if !FileExist(selFile)
            return

        this.isPasting := true
        this.StopFallbackPoll()

        try {
            rawJson := ""
            try rawJson := FileRead(selFile, "UTF-8")
            try FileDelete(selFile)

            if (rawJson == "")
                return

            parsed := this.ParseSelectionJson(rawJson)
            content := parsed.content
            title   := parsed.title
            targetHwnd := (parsed.targetHwnd > 0) ? parsed.targetHwnd : (wParamHwnd > 0 ? wParamHwnd : this.lastTargetHwnd)

            if (content == "")
                return

            ; 1. 强制将提示词写入系统剪贴板并保留（即使后续粘贴失败，用户也可直接 Ctrl+V 粘贴）
            clipOk := SysUtils.SafeSetClipboard(content)
            if (clipOk) {
                ClipWait(0.4, 1)
            }

            ; 2. 校验目标窗口是否适合接收自动粘贴
            if (!this.IsValidPasteTarget(targetHwnd)) {
                SysUtils.ShowTip("📋 已复制到剪贴板（可直接 Ctrl+V 粘贴）：" . title, 2200)
                return
            }

            ; 3. 激活目标窗口并校验是否成功获得焦点
            SysUtils.BringToTop(targetHwnd)
            if !WinWaitActive("ahk_id " . targetHwnd, , 0.6) {
                SysUtils.ShowTip("📋 未聚焦目标窗口，已保存至剪贴板（可直接 Ctrl+V）：" . title, 2400)
                return
            }

            ; 针对 Electron / 浏览器 / 现代编辑器给予充足焦点稳定缓冲
            procName := ""
            try procName := StrLower(WinGetProcessName("ahk_id " . targetHwnd))
            if (procName == "chrome.exe" || procName == "msedge.exe" || procName == "firefox.exe"
             || procName == "code.exe" || procName == "cursor.exe" || procName == "windsurf.exe"
             || procName == "marktext.exe" || procName == "obsidian.exe" || procName == "antigravity.exe") {
                Sleep(85)
            } else {
                Sleep(40)
            }

            ; 4. 释放可能粘滞的修饰键并执行粘贴
            oldDelay := A_KeyDelay
            oldDur   := A_KeyDuration
            SetKeyDelay(25, 25)
            try {
                SendEvent("{Blind}{Ctrl Up}{Shift Up}{Alt Up}{LWin Up}{RWin Up}")
                Sleep(20)
                SendEvent("{Ctrl Down}v{Ctrl Up}")
            } finally {
                SetKeyDelay(oldDelay, oldDur)
            }

            ; 5. 保留剪贴板内容不覆盖，提示用户已粘贴且剪贴板可用
            SysUtils.ShowTip("✅ 已插入提示词（剪贴板已同步保留）：" . title, 1800)
        } finally {
            this.isPasting := false
        }
    }

    ; --- 解析 selected_prompt.json ---
    static ParseSelectionJson(rawJson) {
        res := { title: "", content: "", targetHwnd: 0 }

        try {
            html := ComObject("htmlfile")
            html.write("<meta http-equiv='X-UA-Compatible' content='IE=edge'>")
            obj := html.parentWindow.JSON.parse(rawJson)
            res.title := String(obj.title)
            res.content := String(obj.content)
            res.targetHwnd := Integer(obj.target_hwnd)
            if (res.content != "")
                return res
        }

        ; 兜底正则解析
        if RegExMatch(rawJson, 's)"title"\s*:\s*"(.*?)(?<!\\)"', &mT)
            res.title := this.UnescapeJsonStr(mT[1])
        if RegExMatch(rawJson, 's)"content"\s*:\s*"(.*?)(?<!\\)"', &mC)
            res.content := this.UnescapeJsonStr(mC[1])
        if RegExMatch(rawJson, '"target_hwnd"\s*:\s*(\d+)', &mH)
            res.targetHwnd := Integer(mH[1])

        return res
    }

    static UnescapeJsonStr(str) {
        str := StrReplace(str, "\r\n", "`r`n")
        str := StrReplace(str, "\n", "`n")
        str := StrReplace(str, "\r", "`r")
        str := StrReplace(str, "\t", "`t")
        str := StrReplace(str, '\"', '"')
        str := StrReplace(str, "\\", "\")
        return str
    }

    ; --- 校验目标窗口是否可接受自动粘贴 ---
    static IsValidPasteTarget(hwnd) {
        if (!hwnd || !WinExist("ahk_id " . hwnd))
            return false

        myPID := ProcessExist()
        try {
            if (WinGetPID("ahk_id " . hwnd) == myPID)
                return false
        } catch {
            return false
        }

        if (this.IsPromptServerWindow(hwnd))
            return false

        if !DllCall("User32\IsWindowVisible", "Ptr", hwnd)
            return false

        minMax := 0
        try minMax := WinGetMinMax("ahk_id " . hwnd)
        catch
            return false
        if (minMax == -1)
            return false

        cls := ""
        try cls := WinGetClass("ahk_id " . hwnd)
        static invalidClasses := Map(
            "Progman", true,
            "WorkerW", true,
            "Shell_TrayWnd", true,
            "Shell_SecondaryTrayWnd", true,
            "Windows.UI.Core.CoreWindow", true,
            "XamlExplorerHostIslandWindow", true,
            "MultitaskingViewFrame", true,
            "CabinetWClass", true,
            "ExploreWClass", true
        )
        if invalidClasses.Has(cls)
            return false

        return true
    }

    static IsPromptServerWindow(hwnd) {
        try {
            title := WinGetTitle("ahk_id " . hwnd)
            if InStr(title, "prompt_server")
                return true
        }
        return false
    }

    ; --- 确保本地 Python 提示词服务常驻运行 (127.0.0.1:15059，30s 冷却 + 非阻塞可选) ---
    static EnsureServerRunning(waitReady := true) {
        global PORT_PromptManager, APP_PromptServerPy
        port := IsSet(PORT_PromptManager) ? PORT_PromptManager : "15059"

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

        serverScript := IsSet(APP_PromptServerPy) ? APP_PromptServerPy : (A_ScriptDir "\Z-Python\AI\prompt-manager\prompt_server.py")
        if !FileExist(serverScript)
            return false

        this.lastServerLaunchTick := A_TickCount
        SplitPath(serverScript,, &workDir)
        pywExe := SysUtils.ResolveValidPythonw(workDir)

        try {
            Run('"' pywExe '" "' serverScript '"', workDir, "Hide")
            if (!waitReady)
                return false

            Loop 18 {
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

; --- 全局别名供 RadialCluster 悬浮图标左键/右键调用 ---
TriggerPromptManager(*)     => PromptManager.Show(false)
OpenPromptManagerSetting(*) => PromptManager.Show(true)
