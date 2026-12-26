#Requires AutoHotkey v2.0
; ==============================================================================
; 文件: Z-Modules\PinnedClusterManager.ahk
; 说明: 固定置顶悬浮图标窗口管理桥接引擎 (端口 127.0.0.1:15060)
; ==============================================================================

class PinnedClusterManager {
    static isBusy      := false
    static pollTimerFn := ""

    ; --- 初始化：注册 Win32 动作回调消息监听 ---
    static Init() {
        static msgAction := DllCall("User32\RegisterWindowMessage", "Str", "RAYMOND_PINNED_CLUSTER_ACTION", "UInt")
        if (msgAction) {
            OnMessage(msgAction, (*) => SetTimer(() => PinnedClusterManager.ProcessAction(), -1))
        }
        this.pollTimerFn := () => PinnedClusterManager.ProcessAction()
    }

    ; --- 检测当前是否已处于固定窗口展示状态 ---
    static IsPinnedVisible() {
        hwnd := WinExist("RaymondPinnedCluster")
        if (!hwnd)
            return false
        return DllCall("User32\IsWindowVisible", "Ptr", hwnd) ? true : false
    }

    ; --- 构建当前所有启用图标的 JSON 数组 ---
    static BuildItemsJson() {
        global g_CurrentScale, CFG_RadialIconScale
        RadialCluster.Init()
        dpiScale  := (IsSet(g_CurrentScale) && g_CurrentScale > 0) ? g_CurrentScale : 1.0
        iconScale := (IsSet(CFG_RadialIconScale) && CFG_RadialIconScale > 0) ? CFG_RadialIconScale : 1.0
        scale     := dpiScale * iconScale

        hasPendingOriginal := RadialCluster.IsRecordOriginalPending()
        itemsJson := "["
        first := true

        for id, item in RadialCluster.items {
            if (id == "original" && !hasPendingOriginal)
                continue
            if (item.offY >= 230)
                continue

            RcGdipRenderer.CalcItemScaledSize(item, scale)
            iw := (item.customW > 0) ? item.customW : Round(44 * scale)
            ih := (item.customH > 0) ? item.customH : Round(44 * scale)
            ix := Round(item.offX * scale)
            iy := Round(item.offY * scale)
            if (item.isSpecialAlign && iw > 0) {
                ix -= iw
                iy -= (ih // 2)
            }

            if (!first)
                itemsJson .= ","
            first := false

            itemsJson .= '{'
                . '"id":"' . HttpHelper.EscapeJson(item.id) . '",'
                . '"title":"' . HttpHelper.EscapeJson(item.title) . '",'
                . '"icon_path":"' . HttpHelper.EscapeJson(item.iconPath) . '",'
                . '"x":' . ix . ','
                . '"y":' . iy . ','
                . '"w":' . iw . ','
                . '"h":' . ih . ','
                . '"fallback":"' . HttpHelper.EscapeJson(item.fallbackText) . '"'
                . '}'
        }
        itemsJson .= "]"
        return itemsJson
    }

    ; --- 已固定状态下：将固定窗口位移至鼠标附近并保证不溢出鼠标所在屏幕 ---
    static MoveToMouse() {
        global PORT_PinnedCluster, g_AnchorX, g_AnchorY

        SysUtils.CalcSafeAnchor()
        itemsJson := this.BuildItemsJson()
        payload := '{"anchor_x":' . g_AnchorX
            . ',"anchor_y":' . g_AnchorY
            . ',"ahk_hwnd":' . A_ScriptHwnd
            . ',"items":' . itemsJson . '}'

        port := IsSet(PORT_PinnedCluster) ? PORT_PinnedCluster : "15060"
        res := HttpHelper.PostJson("http://127.0.0.1:" . port . "/move", payload, false, 200)
        if (res != "" && InStr(res, "OK")) {
            this.StartFallbackPoll()
            return true
        }
        return false
    }

    ; --- 点击 padlock.png：将当前所有可见悬浮图标固定为置顶可拖拽透明窗口 ---
    static ShowFromRadialCluster(*) {
        global PORT_PinnedCluster, g_AnchorX, g_AnchorY, g_LastActiveTargetWin

        RadialCluster.Init()

        ; 记录触发前的有效前台窗口
        actHwnd := WinActive("A")
        if (actHwnd && WinExist("ahk_id " . actHwnd)) {
            tTitle := ""
            try tTitle := WinGetTitle("ahk_id " . actHwnd)
            if (tTitle != "RaymondPinnedCluster" && WinGetPID("ahk_id " . actHwnd) != ProcessExist()) {
                g_LastActiveTargetWin := actHwnd
            }
        }

        anchorX := g_AnchorX
        anchorY := g_AnchorY

        ; 立即隐藏临时 AHK 环形画布，无缝切换为 Python 独立置顶窗口
        RadialCluster.HideAll()

        itemsJson := this.BuildItemsJson()
        payload := '{"anchor_x":' . anchorX
            . ',"anchor_y":' . anchorY
            . ',"ahk_hwnd":' . A_ScriptHwnd
            . ',"toggle":true'
            . ',"items":' . itemsJson . '}'

        port := IsSet(PORT_PinnedCluster) ? PORT_PinnedCluster : "15060"
        res := HttpHelper.PostJson("http://127.0.0.1:" . port . "/show", payload, false, 250)
        if (res != "" && InStr(res, "OK")) {
            this.StartFallbackPoll()
            return
        }

        if this.EnsureServerRunning() {
            res2 := HttpHelper.PostJson("http://127.0.0.1:" . port . "/show", payload, false, 600)
            if (res2 != "" && InStr(res2, "OK")) {
                this.StartFallbackPoll()
                return
            }
        }

        SysUtils.ShowTip("⚠️ 固定悬浮窗口服务未响应 (端口 " . port . ")", -2000)
    }

    ; --- 隐藏固定窗口 ---
    static Hide(*) {
        global PORT_PinnedCluster
        port := IsSet(PORT_PinnedCluster) ? PORT_PinnedCluster : "15060"
        HttpHelper.PostJson("http://127.0.0.1:" . port . "/hide", "{}", false, 150)
    }

    ; --- 轻量兜底轮询 (固定窗口可见期间每 150ms 检查一次动作文件) ---
    static StartFallbackPoll() {
        if (this.pollTimerFn == "")
            this.pollTimerFn := () => PinnedClusterManager.ProcessAction()
        SetTimer(this.pollTimerFn, 150)
    }

    static StopFallbackPoll() {
        if (this.pollTimerFn != "")
            SetTimer(this.pollTimerFn, 0)
    }

    ; --- 执行 Python 固定面板传回的图标点击动作 (不关闭固定面板) ---
    static ProcessAction() {
        global g_LastActiveTargetWin

        if (!WinExist("RaymondPinnedCluster") && !FileExist(A_ScriptDir "\Z-Modules\pinned_action.json")) {
            this.StopFallbackPoll()
            return
        }

        if (this.isBusy)
            return

        actionFile := A_ScriptDir "\Z-Modules\pinned_action.json"
        if !FileExist(actionFile)
            return

        this.isBusy := true
        try {
            rawJson := ""
            try rawJson := FileRead(actionFile, "UTF-8")
            try FileDelete(actionFile)

            if (rawJson == "")
                return

            itemId := ""
            btnType := "left"
            if RegExMatch(rawJson, '"id"\s*:\s*"([^"]+)"', &mId)
                itemId := mId[1]
            if RegExMatch(rawJson, '"button"\s*:\s*"([^"]+)"', &mBtn)
                btnType := mBtn[1]

            if (itemId == "" || itemId == "padlock" || btnType == "unpin") {
                this.StopFallbackPoll()
                return
            }

            actHwnd := WinActive("A")
            if (actHwnd && WinExist("ahk_id " . actHwnd)) {
                tTitle := ""
                try tTitle := WinGetTitle("ahk_id " . actHwnd)
                if (tTitle != "RaymondPinnedCluster" && WinGetPID("ahk_id " . actHwnd) != ProcessExist()) {
                    g_LastActiveTargetWin := actHwnd
                }
            }

            RadialCluster.Init()
            if !RadialCluster.items.Has(itemId)
                return

            item := RadialCluster.items[itemId]
            fnToCall := (btnType == "right" && item.rAction != "") ? item.rAction : item.action
            if (fnToCall == "")
                return

            if (Type(fnToCall) == "String") {
                %fnToCall%()
            } else {
                (fnToCall)()
            }
        } finally {
            this.isBusy := false
        }
    }

    ; --- 确保本地 Python 固定悬浮窗微服务常驻运行 (127.0.0.1:15060) ---
    static EnsureServerRunning() {
        global PORT_PinnedCluster, APP_PinnedClusterServerPy
        port := IsSet(PORT_PinnedCluster) ? PORT_PinnedCluster : "15060"

        try {
            http := ComObject("WinHttp.WinHttpRequest.5.1")
            http.Open("GET", "http://127.0.0.1:" . port . "/ping", false)
            http.SetTimeouts(80, 80, 80, 120)
            http.Send()
            if (http.Status == 200)
                return true
        }

        serverScript := IsSet(APP_PinnedClusterServerPy) ? APP_PinnedClusterServerPy : (A_ScriptDir "\Z-Modules\pinned_cluster_server.py")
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

; --- 全局别名供 RadialCluster 悬浮图标 (padlock.png) 调用 ---
TriggerPinRadialCluster(*) => PinnedClusterManager.ShowFromRadialCluster()