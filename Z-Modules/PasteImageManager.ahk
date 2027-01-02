#Requires AutoHotkey v2.0
; ==============================================================================
; 文件: Z-Modules\PasteImageManager.ahk
; 说明: 剪贴板图片无损粘贴为 PNG 后台服务桥接引擎 (端口 127.0.0.1:15062)
;       - 左键图标：定位鼠标所在资源管理器当前打开的标签页文件夹（无打开窗口则桌面）
;       - 右键图标：弹出原生文件资源管理器另存为对话框，自定义保存地址与文件名
;       - 随主 AHK 启动/重载优雅重启 Python 后台服务（无 PowerShell 常驻开销）
;       - 显式声明依赖（由 Hotkey-R.ahk 引入时 AHK v2 自动去重；单独运行会自动拉起主脚本）
; ==============================================================================

#Include %A_LineFile%\..\..\Z-Lib\SysUtils.ahk
#Include %A_LineFile%\..\..\Z-Lib\HttpHelper.ahk
#Include %A_LineFile%\..\externaltools\EtExplorerAndCommon.ahk

class PasteImageManager {
    static isRestarting         := false
    static lastServerLaunchTick := 0
    static serverLaunchCooldown := 15000

    static GetPort() {
        global PORT_PasteImage
        return IsSet(PORT_PasteImage) ? PORT_PasteImage : "15062"
    }

    static GetServerScript() {
        global APP_PasteImageServerPy
        if (IsSet(APP_PasteImageServerPy) && APP_PasteImageServerPy != "")
            return APP_PasteImageServerPy
        SplitPath(A_LineFile, , &modDir)
        return RTrim(modDir, "\") "\paste-image\paste_image_server.py"
    }

    static GetPidFile() {
        serverScript := this.GetServerScript()
        SplitPath(serverScript, , &workDir)
        return RTrim(workDir, "\") "\paste_image.pid"
    }

    ; --- 探测坐标所属的 HMONITOR 句柄 ---
    static GetMonitorHandleAtPoint(ptX, ptY) {
        pt := ((ptY & 0xFFFFFFFF) << 32) | (ptX & 0xFFFFFFFF)
        return DllCall("User32\MonitorFromPoint", "Int64", pt, "UInt", 2, "Ptr")
    }

    ; --- 探测窗口所属的 HMONITOR 句柄（兼容最小化窗口） ---
    static GetWindowMonitorHandle(hwnd) {
        if (!hwnd || !WinExist("ahk_id " . hwnd))
            return 0

        minMax := 0
        try minMax := WinGetMinMax("ahk_id " . hwnd)
        catch
            return 0

        if (minMax == -1) {
            wp := Buffer(44, 0)
            NumPut("UInt", 44, wp, 0)
            if DllCall("User32\GetWindowPlacement", "Ptr", hwnd, "Ptr", wp) {
                return DllCall("User32\MonitorFromRect", "Ptr", wp.Ptr + 28, "UInt", 2, "Ptr")
            }
            return 0
        }
        return DllCall("User32\MonitorFromWindow", "Ptr", hwnd, "UInt", 2, "Ptr")
    }

    ; --- 沿着 Z 序命中指定坐标正下方的资源管理器窗口（跳过本脚本与固定悬浮面板） ---
    static FindExplorerAtPoint(refX, refY) {
        myPID := ProcessExist()
        static ignoreShell := Map(
            "Progman", true,
            "WorkerW", true,
            "Shell_TrayWnd", true,
            "Shell_SecondaryTrayWnd", true,
            "Windows.UI.Core.CoreWindow", true,
            "XamlExplorerHostIslandWindow", true,
            "NotifyIconOverflowWindow", true,
            "TopLevelWindowForOverflowXamlIsland", true,
            "TaskListThumbnailWnd", true,
            "MultitaskingViewFrame", true,
            "ForegroundStaging", true
        )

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

            title := ""
            try title := Trim(WinGetTitle("ahk_id " . hwnd))
            if (title == "" || title == "RaymondPinnedCluster")
                continue

            cls := ""
            try cls := WinGetClass("ahk_id " . hwnd)
            if (cls == "" || ignoreShell.Has(cls))
                continue

            exStyle := 0
            try exStyle := WinGetExStyle("ahk_id " . hwnd)
            if ((exStyle & 0x00000080) && !(exStyle & 0x00040000))
                continue

            wx := 0, wy := 0, ww := 0, wh := 0
            try WinGetPos(&wx, &wy, &ww, &wh, "ahk_id " . hwnd)
            catch
                continue
            if (ww < 100 || wh < 100)
                continue

            if (refX >= wx && refX < (wx + ww) && refY >= wy && refY < (wy + wh)) {
                if (cls == "CabinetWClass" || cls == "ExploreWClass")
                    return hwnd
                ; 正下方最顶层的常规应用窗口并非资源管理器
                return 0
            }
        }
        return 0
    }

    ; --- 综合定位目标文件夹（鼠标下资源管理器 > 同屏 MRU > 全局 MRU > 桌面） ---
    static ResolveTargetFolder(&anchorX, &anchorY) {
        global RcState, GetExplorerDisplayedPath, GetValidExplorerWindows

        oldCoord := A_CoordModeMouse
        CoordMode("Mouse", "Screen")
        MouseGetPos(&curX, &curY)
        CoordMode("Mouse", oldCoord)

        refX := curX
        refY := curY
        if (IsSet(RcState) && RcState.HasOwnProp("hasLastInvokePos") && RcState.hasLastInvokePos
         && (A_TickCount - RcState.lastInvokeTick <= 10000)) {
            refX := RcState.lastInvokeMouseX
            refY := RcState.lastInvokeMouseY
        }

        anchorX := refX
        anchorY := refY

        ; 1. 优先取鼠标（或唤起悬浮面板瞬间）正下方的资源管理器当前标签页路径
        hitHwnd := this.FindExplorerAtPoint(refX, refY)
        if (!hitHwnd && (refX != curX || refY != curY)) {
            hitHwnd := this.FindExplorerAtPoint(curX, curY)
        }
        if (hitHwnd) {
            hitPath := GetExplorerDisplayedPath(hitHwnd)
            if (hitPath != "" && InStr(FileExist(hitPath), "D"))
                return hitPath
        }

        ; 2. 鼠标下不是资源管理器（如浏览器遮挡）时，回退至当前屏幕 MRU 资源管理器，其次全局 MRU
        explorers := GetValidExplorerWindows()
        if (explorers.Length > 0) {
            targetMon := this.GetMonitorHandleAtPoint(refX, refY)
            if (targetMon) {
                for hwnd in explorers {
                    if (this.GetWindowMonitorHandle(hwnd) == targetMon) {
                        p := GetExplorerDisplayedPath(hwnd)
                        if (p != "" && InStr(FileExist(p), "D"))
                            return p
                    }
                }
            }
            for hwnd in explorers {
                p := GetExplorerDisplayedPath(hwnd)
                if (p != "" && InStr(FileExist(p), "D"))
                    return p
            }
        }

        ; 3. 没有任何打开的有效资源管理器时，自动回退桌面
        return A_Desktop
    }

    ; --- 发送左键/右键动作到后台服务 ---
    static Dispatch(endpoint := "/paste") {
        port := this.GetPort()
        anchorX := 0, anchorY := 0
        targetDir := this.ResolveTargetFolder(&anchorX, &anchorY)

        payload := '{"target_dir":"' . HttpHelper.EscapeJson(targetDir)
            . '","x":' . anchorX
            . ',"y":' . anchorY . '}'

        DllCall("User32\AllowSetForegroundWindow", "Int", -1)
        res := HttpHelper.PostJson("http://127.0.0.1:" . port . endpoint, payload, false, 250)
        if (res != "" && (InStr(res, "OK") || InStr(res, "BUSY")))
            return true

        if this.EnsureServerRunning(true) {
            DllCall("User32\AllowSetForegroundWindow", "Int", -1)
            res2 := HttpHelper.PostJson("http://127.0.0.1:" . port . endpoint, payload, false, 600)
            if (res2 != "" && (InStr(res2, "OK") || InStr(res2, "BUSY")))
                return true
        }

        SysUtils.ShowTip("⚠️ 粘贴图片服务未响应 (端口 " . port . ")", -2000)
        return false
    }

    ; --- 查询运行中服务 PID（失败返回 0） ---
    static PingServer(&outPid) {
        outPid := 0
        port := this.GetPort()
        try {
            http := ComObject("WinHttp.WinHttpRequest.5.1")
            http.Open("GET", "http://127.0.0.1:" . port . "/ping", false)
            http.SetTimeouts(80, 80, 80, 120)
            http.Send()
            if (http.Status == 200) {
                resp := http.ResponseText
                if RegExMatch(resp, '"pid"\s*:\s*(\d+)', &mPid)
                    outPid := Integer(mPid[1])
                return true
            }
        }
        return false
    }

    ; --- 优雅停止旧进程并拉起全新服务（主 AHK 启动/重载及 py 保存热重载共用） ---
    static RestartServer(waitReady := false) {
        if (this.isRestarting)
            return false

        this.isRestarting := true
        try {
            port := this.GetPort()
            oldPid := 0
            isAlive := this.PingServer(&oldPid)

            if (isAlive) {
                HttpHelper.PostJson("http://127.0.0.1:" . port . "/shutdown", "{}", false, 200)
                if (oldPid > 0) {
                    closed := ProcessWaitClose(oldPid, 1.5)
                    if (closed != 0) {
                        try ProcessClose(oldPid)
                        Sleep(80)
                    }
                } else {
                    Sleep(150)
                }
            } else {
                ; 若 /ping 未响应，检查残留 PID 文件（仅当进程命令行确认是本脚本时才清理）
                pidFile := this.GetPidFile()
                if FileExist(pidFile) {
                    staleRaw := ""
                    try staleRaw := Trim(FileRead(pidFile, "UTF-8"), " `t`r`n")
                    if (staleRaw != "" && IsInteger(staleRaw)) {
                        stalePid := Integer(staleRaw)
                        if (stalePid > 0 && ProcessExist(stalePid)) {
                            psKill := "$p = Get-CimInstance Win32_Process -Filter 'ProcessId=" . stalePid . "'; if ($p -and $p.CommandLine -like '*paste_image_server.py*') { Stop-Process -Id " . stalePid . " -Force -ErrorAction SilentlyContinue }"
                            try RunWait('powershell.exe -NoProfile -WindowStyle Hidden -Command "' . psKill . '"', , "Hide")
                            Sleep(80)
                        }
                    }
                    try FileDelete(pidFile)
                }
            }

            this.lastServerLaunchTick := 0
            return this.SpawnServer(waitReady)
        } finally {
            this.isRestarting := false
        }
    }

    static SpawnServer(waitReady := false) {
        serverScript := this.GetServerScript()
        if !FileExist(serverScript)
            return false

        this.lastServerLaunchTick := A_TickCount
        SplitPath(serverScript, , &workDir)
        pywExe := SysUtils.ResolveValidPythonw(workDir)

        try {
            Run('"' . pywExe . '" "' . serverScript . '"', workDir, "Hide")
            if (!waitReady)
                return true

            Loop 20 {
                Sleep(80)
                pid := 0
                if this.PingServer(&pid) {
                    this.lastServerLaunchTick := 0
                    return true
                }
            }
        } catch {
            return false
        }
        return false
    }

    ; --- 确保服务在线（不强制重启，供点击时自愈） ---
    static EnsureServerRunning(waitReady := true) {
        pid := 0
        if this.PingServer(&pid) {
            this.lastServerLaunchTick := 0
            return true
        }
        if (this.lastServerLaunchTick > 0 && (A_TickCount - this.lastServerLaunchTick < this.serverLaunchCooldown))
            return false
        return this.SpawnServer(waitReady)
    }
}

; --- 全局回调入口（供 RadialCluster 悬浮图标左右键调用） ---
TriggerPasteImage(*)       => PasteImageManager.Dispatch("/paste")
TriggerPasteImageSaveAs(*) => PasteImageManager.Dispatch("/save_as")

; --- 防误触保护：若被单独双击或直接运行，自动切换启动/重载主脚本 Hotkey-R.ahk ---
if (A_ScriptFullPath = A_LineFile) {
    SplitPath(A_LineFile, , &modDir)
    SplitPath(modDir, , &rootDir)
    mainScript := RTrim(rootDir, "\") "\Hotkey-R.ahk"
    if FileExist(mainScript) {
        ahkExe := SysUtils.GetAhkExe()
        try Run('"' ahkExe '" /restart "' mainScript '"')
    }
    ExitApp()
}