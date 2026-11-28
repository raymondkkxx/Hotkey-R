#Requires AutoHotkey v2.0
; ==============================================================================
; 文件: Z-Modules\WindowListManager.ahk
; 说明: 桌面窗口列表管理器的 AHK 桥接调度器 (负责唤醒独立 Python 服务与传递鼠标屏幕坐标)
; ==============================================================================

class WindowListManager {
    static Show() {
        global PORT_WindowList
        RadialCluster.HideAll()

        port := IsSet(PORT_WindowList) ? PORT_WindowList : "15058"

        oldCoord := A_CoordModeMouse
        CoordMode("Mouse", "Screen")
        MouseGetPos(&mX, &mY)
        CoordMode("Mouse", oldCoord)

        payload := '{"x": ' . mX . ', "y": ' . mY . '}'
        res := HttpHelper.PostJson("http://127.0.0.1:" . port . "/show", payload, false, 200)
        if (res != "" && InStr(res, "OK"))
            return

        if this.EnsureServerRunning() {
            res2 := HttpHelper.PostJson("http://127.0.0.1:" . port . "/show", payload, false, 400)
            if (res2 != "" && InStr(res2, "OK"))
                return
        }

        SysUtils.ShowTip("?? 桌面窗口列表服务未响应 (端口 " . port . ")", -2000)
    }

    static EnsureServerRunning() {
        global PORT_WindowList, APP_WindowListServerPy
        port := IsSet(PORT_WindowList) ? PORT_WindowList : "15058"

        try {
            http := ComObject("WinHttp.WinHttpRequest.5.1")
            http.Open("GET", "http://127.0.0.1:" . port . "/ping", false)
            http.SetTimeouts(80, 80, 80, 120)
            http.Send()
            if (http.Status == 200)
                return true
        }

        serverScript := IsSet(APP_WindowListServerPy) ? APP_WindowListServerPy : (A_ScriptDir "\Z-Modules\window_list_server.py")
        if !FileExist(serverScript)
            return false

        SplitPath(serverScript,, &workDir)
        pywExe := SysUtils.ResolveValidPythonw(workDir)

        try {
            Run('"' pywExe '" "' serverScript '"', workDir, "Hide")
            Loop 18 {
                Sleep(100)
                try {
                    http := ComObject("WinHttp.WinHttpRequest.5.1")
                    http.Open("GET", "http://127.0.0.1:" . port . "/ping", false)
                    http.SetTimeouts(80, 80, 80, 120)
                    http.Send()
                    if (http.Status == 200)
                        return true
                }
            }
        }
        return false
    }
}

; 全局别名供 RadialCluster 调用
TriggerMonitorWindowList(*) => WindowListManager.Show()