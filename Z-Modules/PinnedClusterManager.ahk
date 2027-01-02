#Requires AutoHotkey v2.0
; ==============================================================================
; 文件: Z-Modules\PinnedClusterManager.ahk
; 说明: 固定置顶悬浮图标窗口管理桥接引擎 (端口 127.0.0.1:15060，消息主通道 + 非阻塞预热 + 30s 冷却)
; ==============================================================================

class PinnedClusterManager {
    static isBusy               := false
    static pollTimerFn          := ""
    static processTimerFn       := ""
    static hWatchDir            := 0
    static msgRegistered        := false
    static exitRegistered       := false
    static pollStartTick        := 0
    static lastVisCheckTick     := 0
    static lastServerLaunchTick := 0
    static serverLaunchCooldown := 30000

    static GetActionFile() => A_ScriptDir "\Z-Modules\pinned_action.json"

    static IsValidHandle(h) => (h != 0 && h != -1)

    ; --- 初始化：注册 Win32 动作回调消息监听 (并放行 UIPI 跨权限消息) ---
    static Init() {
        this.processTimerFn := () => PinnedClusterManager.ProcessAction()
        this.pollTimerFn    := () => PinnedClusterManager.PollFallback()

        static msgAction := DllCall("User32\RegisterWindowMessage", "Str", "RAYMOND_PINNED_CLUSTER_ACTION", "UInt")
        if (msgAction) {
            if (A_ScriptHwnd) {
                ; MSGFLT_ALLOW (1) / MSGFLT_ADD (1)：兼容管理员 AHK 与非提权 Python 进程间的 PostMessageW
                if !DllCall("User32\ChangeWindowMessageFilterEx", "Ptr", A_ScriptHwnd, "UInt", msgAction, "UInt", 1, "Ptr", 0, "Int") {
                    try DllCall("User32\ChangeWindowMessageFilter", "UInt", msgAction, "UInt", 1, "Int")
                }
            }
            OnMessage(msgAction, (*) => SetTimer(PinnedClusterManager.processTimerFn, -1))
            this.msgRegistered := true
        }

        if (!this.exitRegistered) {
            OnExit((*) => PinnedClusterManager.StopFallbackPoll())
            this.exitRegistered := true
        }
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
        global g_CurrentScale
        RadialCluster.Init()
        scale := (IsSet(g_CurrentScale) && g_CurrentScale > 0) ? g_CurrentScale : 1.0

        hasPendingOriginal := RadialCluster.IsRecordOriginalPending()
        itemsJson := "["
        first := true

        for id, item in RadialCluster.items {
            if (id == "original" && !hasPendingOriginal)
                continue
            if (item.offY >= 230)
                continue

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

        if this.EnsureServerRunning(true) {
            res2 := HttpHelper.PostJson("http://127.0.0.1:" . port . "/show", payload, false, 600)
            if (res2 != "" && InStr(res2, "OK")) {
                this.StartFallbackPoll()
                return
            }
        }

        SysUtils.ShowTip("⚠️ 固定悬浮窗口服务未响应 (端口 " . port . ")", -2000)
    }

    ; --- 隐藏固定窗口并立即释放兜底监听 ---
    static Hide(*) {
        global PORT_PinnedCluster
        port := IsSet(PORT_PinnedCluster) ? PORT_PinnedCluster : "15060"
        HttpHelper.PostJson("http://127.0.0.1:" . port . "/hide", "{}", false, 150)
        this.StopFallbackPoll()
    }

    ; --- 目录变更通知兜底 (仅在固定窗口可见期间挂载，空闲零 FileExist 扫盘) ---
    static StartFallbackPoll() {
        if (this.pollTimerFn == "")
            this.pollTimerFn := () => PinnedClusterManager.PollFallback()
        if (this.processTimerFn == "")
            this.processTimerFn := () => PinnedClusterManager.ProcessAction()

        if (!this.exitRegistered) {
            OnExit((*) => PinnedClusterManager.StopFallbackPoll())
            this.exitRegistered := true
        }

        this.pollStartTick    := A_TickCount
        this.lastVisCheckTick := A_TickCount

        if (!this.IsValidHandle(this.hWatchDir)) {
            watchDir := RTrim(A_ScriptDir "\Z-Modules", "\")
            if DirExist(watchDir) {
                ; FILE_NOTIFY_CHANGE_FILE_NAME (0x01) | FILE_NOTIFY_CHANGE_LAST_WRITE (0x10) = 0x11
                h := DllCall("Kernel32\FindFirstChangeNotificationW", "WStr", watchDir, "Int", 0, "UInt", 0x00000011, "Ptr")
                this.hWatchDir := this.IsValidHandle(h) ? h : 0
            }
        }

        if this.IsValidHandle(this.hWatchDir) {
            SetTimer(this.pollTimerFn, 250)
        } else if (!this.msgRegistered) {
            ; 仅当 Win32 消息和目录通知双双不可用时，才退回低频文件轮询
            SetTimer(this.pollTimerFn, 500)
        } else {
            SetTimer(this.pollTimerFn, 0)
        }
    }

    static StopFallbackPoll() {
        if (this.pollTimerFn != "")
            try SetTimer(this.pollTimerFn, 0)
        if this.IsValidHandle(this.hWatchDir) {
            try DllCall("Kernel32\FindCloseChangeNotification", "Ptr", this.hWatchDir, "Int")
            this.hWatchDir := 0
        }
    }

    static PollFallback() {
        if this.IsValidHandle(this.hWatchDir) {
            waitRes := DllCall("Kernel32\WaitForSingleObject", "Ptr", this.hWatchDir, "UInt", 0, "UInt")
            if (waitRes == 0) {
                if !DllCall("Kernel32\FindNextChangeNotification", "Ptr", this.hWatchDir, "Int") {
                    try DllCall("Kernel32\FindCloseChangeNotification", "Ptr", this.hWatchDir, "Int")
                    this.hWatchDir := 0
                }
                if FileExist(this.GetActionFile()) {
                    this.ProcessAction()
                    return
                }
            } else if (waitRes == 0xFFFFFFFF) {
                try DllCall("Kernel32\FindCloseChangeNotification", "Ptr", this.hWatchDir, "Int")
                this.hWatchDir := 0
            }

            ; 每秒做一次内存级可见性检测 (避开 Qt 异步 show 的前 1.5s 缓冲)，关闭后自动停表
            if ((A_TickCount - this.lastVisCheckTick >= 1000) && (A_TickCount - this.pollStartTick >= 1500)) {
                this.lastVisCheckTick := A_TickCount
                if (!this.IsPinnedVisible() && !FileExist(this.GetActionFile())) {
                    this.StopFallbackPoll()
                }
            }
            return
        }

        if (!this.msgRegistered) {
            this.ProcessAction()
        } else {
            this.StopFallbackPoll()
        }
    }

    ; --- 执行 Python 固定面板传回的图标点击动作 (不关闭固定面板) ---
    static ProcessAction() {
        global g_LastActiveTargetWin

        actionFile := this.GetActionFile()
        if (!WinExist("RaymondPinnedCluster") && !FileExist(actionFile)) {
            this.StopFallbackPoll()
            return
        }

        if (this.isBusy) {
            if (FileExist(actionFile) && this.processTimerFn != "")
                SetTimer(this.processTimerFn, -30)
            return
        }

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

            ; 从固定面板点击时清除临时圆盘的唤起坐标缓存，确保 paste-image.png 等按当前鼠标位置定位目标
            if (IsSet(RcState)) {
                RcState.hasLastInvokePos := false
                RcState.lastInvokeTick   := 0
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

    ; --- 确保本地 Python 固定悬浮窗微服务常驻运行 (127.0.0.1:15060，30s 冷却 + 非阻塞可选) ---
    static EnsureServerRunning(waitReady := true) {
        global PORT_PinnedCluster, APP_PinnedClusterServerPy
        port := IsSet(PORT_PinnedCluster) ? PORT_PinnedCluster : "15060"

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

        serverScript := IsSet(APP_PinnedClusterServerPy) ? APP_PinnedClusterServerPy : (A_ScriptDir "\Z-Modules\pinned_cluster_server.py")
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

; --- 全局别名供 RadialCluster 悬浮图标 (padlock.png) 调用 ---
TriggerPinRadialCluster(*) => PinnedClusterManager.ShowFromRadialCluster()