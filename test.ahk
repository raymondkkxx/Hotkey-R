#Requires AutoHotkey v2.0
#SingleInstance Force

; ==============================================================================
; Hotkey-R 第一梯队优化前后对比基准脚本 (只读安全测试，不修改配置、不碰剪贴板)
; 建议: 放在 Hotkey-R 根目录，并以管理员权限运行 (与 Hotkey-R.ahk 权限一致)
; ==============================================================================

global REPORT_FILE := A_ScriptDir "\perf_report.txt"

Main()

Main() {
    lines := []
    lines.Push("==================================================================")
    lines.Push("  Hotkey-R 第一梯队优化前后性能对比报告")
    lines.Push("  时间: " . FormatTime(A_Now, "yyyy-MM-dd HH:mm:ss"))
    lines.Push("  管理员权限: " . (A_IsAdmin ? "是 (与主脚本一致)" : "否 (部分管理员窗口探测可能提前跳过)"))
    lines.Push("  测试目录: " . A_ScriptDir)
    lines.Push("==================================================================")
    lines.Push("")

    r1 := BenchFlagPolling()
    lines.Push(r1)
    lines.Push("")

    r2 := BenchWindowScan()
    lines.Push(r2)
    lines.Push("")

    r3 := BenchUtf8Copy()
    lines.Push(r3)
    lines.Push("")

    r4 := BenchHttpTimeout()
    lines.Push(r4)
    lines.Push("")

    r5 := BenchCanvasKeepAlive()
    lines.Push(r5)
    lines.Push("")

    lines.Push("==================================================================")
    lines.Push("提示: 以上对比均为本机当前负载下的实测值；数值会随后台程序数量波动。")
    lines.Push("报告已保存至: " . REPORT_FILE)

    reportText := ""
    for line in lines {
        reportText .= line . "`r`n"
    }

    try {
        if FileExist(REPORT_FILE)
            FileDelete(REPORT_FILE)
        FileAppend(reportText, REPORT_FILE, "UTF-8")
    }

    ShowReportGui(reportText)
}

QpcNow() {
    c := 0
    DllCall("Kernel32\QueryPerformanceCounter", "Int64*", &c)
    return c
}

QpcDiffMs(startCnt, endCnt) {
    static freq := 0
    if !freq
        DllCall("Kernel32\QueryPerformanceFrequency", "Int64*", &freq)
    return (endCnt - startCnt) * 1000.0 / freq
}

FmtRatio(oldVal, newVal) {
    if (newVal <= 0.0001)
        return "极高 (新方案耗时接近 0)"
    return Format("{:.1f}x", oldVal / newVal)
}

; ------------------------------------------------------------------------------
; 1. 旗语监听对比: 22 路径 FileExist 轮询 vs FindFirstChangeNotificationW 事件检测
; ------------------------------------------------------------------------------
BenchFlagPolling() {
    suffixRoot := A_ScriptDir "\Z-Python\search-info\search-add-suffix"
    urlDir     := A_ScriptDir "\Z-Config"
    usedFallback := false
    if !DirExist(suffixRoot) {
        suffixRoot := A_Temp
        usedFallback := true
    }
    if !DirExist(urlDir) {
        urlDir := A_Temp
        usedFallback := true
    }

    siteDirs := [
        "Gemini", "douyin", "tiktok", "x", "reddit", "bilibili", "xiaohongshu",
        "youtube", "github", "zhihu", "google", "edge", "firefox", "quick-all",
        "shopping", "zlibrary", "anna", "semiconductor", "math", "pcb", "kubo"
    ]
    paths := [urlDir "\url_reload.flag"]
    for d in siteDirs {
        paths.Push(suffixRoot "\" d "\trigger_prompt.flag")
    }

    ticks := 200 ; 模拟 150ms 间隔下约 30 秒的空转
    oldCalls := 0
    t0 := QpcNow()
    Loop ticks {
        for p in paths {
            FileExist(p)
            oldCalls++
        }
    }
    oldMs := QpcDiffMs(t0, QpcNow())

    hSuffix := DllCall("Kernel32\FindFirstChangeNotificationW", "WStr", suffixRoot, "Int", 1, "UInt", 0x11, "Ptr")
    hUrl    := DllCall("Kernel32\FindFirstChangeNotificationW", "WStr", urlDir,     "Int", 0, "UInt", 0x11, "Ptr")

    newMs := 0.0
    if (hSuffix != 0 && hSuffix != -1 && hUrl != 0 && hUrl != -1) {
        t1 := QpcNow()
        Loop ticks {
            DllCall("Kernel32\WaitForSingleObject", "Ptr", hSuffix, "UInt", 0, "UInt")
            DllCall("Kernel32\WaitForSingleObject", "Ptr", hUrl,    "UInt", 0, "UInt")
        }
        newMs := QpcDiffMs(t1, QpcNow())
        DllCall("Kernel32\FindCloseChangeNotification", "Ptr", hSuffix, "Int")
        DllCall("Kernel32\FindCloseChangeNotification", "Ptr", hUrl,    "Int")
    }

    out := "【测试 1】旗语监听空转 (模拟 " . ticks . " 轮 = 30 秒静默)" . (usedFallback ? " [目录不存在，已用 A_Temp 代替]" : "") . "`r`n"
    out .= "  优化前 (FileExist 扫 " . paths.Length . " 个路径): " . Format("{:.3f}", oldMs) . " ms | 磁盘存在性探测 " . oldCalls . " 次`r`n"
    out .= "  优化后 (目录变更通知 WaitForSingleObject): " . Format("{:.3f}", newMs) . " ms | 磁盘存在性探测 0 次`r`n"
    out .= "  对比: CPU/调用耗时下降约 " . FmtRatio(oldMs, newMs) . " (每小时少敲硬盘约 " . Round(paths.Length * (3600 / 0.15)) . " 次)"
    return out
}

; ------------------------------------------------------------------------------
; 2. 漏网新窗口巡检对比: 无免检名单反复查属性 vs 免检名单 + 2000ms 周期
; ------------------------------------------------------------------------------
BenchWindowScan() {
    static sysClasses := Map(
        "Progman", true, "WorkerW", true, "Shell_TrayWnd", true, "Shell_SecondaryTrayWnd", true,
        "Windows.UI.Core.CoreWindow", true, "XamlExplorerHostIslandWindow", true,
        "TPd6k3yfK9GC8Xa2gUWQYDbrJDfVrQmjhWd", true, "MultitaskingViewFrame", true,
        "ForegroundStaging", true, "Shell_InputSwitchTopLevelWindow", true,
        "NotifyIconOverflowWindow", true, "TaskListThumbnailWnd", true
    )
    static ignoreProcs := Map(
        "snipaste.exe", true, "pixpin.exe", true, "snippingtool.exe", true,
        "snippingtoolapp.exe", true, "powertoys.exe", true
    )

    myPID := ProcessExist()
    ticks := 50
    topWinCount := WinGetList().Length

    ; 旧方案: 无免检缓存，每轮重查所有可见窗口的全部属性
    oldQueries := 0
    t0 := QpcNow()
    Loop ticks {
        for hwnd in WinGetList() {
            if (!hwnd || !WinExist("ahk_id " . hwnd))
                continue
            oldQueries++
            try {
                if (WinGetPID("ahk_id " . hwnd) == myPID)
                    continue
            } catch {
                continue
            }
            oldQueries++
            if !DllCall("User32\IsWindowVisible", "Ptr", hwnd)
                continue
            oldQueries++
            cloaked := 0
            DllCall("dwmapi\DwmGetWindowAttribute", "Ptr", hwnd, "UInt", 14, "UInt*", &cloaked, "UInt", 4)
            if (cloaked != 0)
                continue
            oldQueries++
            title := ""
            try title := WinGetTitle("ahk_id " . hwnd)
            catch
                continue
            if (title == "")
                continue
            oldQueries++
            exStyle := 0
            try exStyle := WinGetExStyle("ahk_id " . hwnd)
            catch
                continue
            if ((exStyle & 0x00000080) && !(exStyle & 0x00040000))
                continue
            oldQueries++
            owner := DllCall("User32\GetWindow", "Ptr", hwnd, "UInt", 4, "Ptr")
            if (owner != 0 && DllCall("User32\IsWindowVisible", "Ptr", owner))
                continue
            oldQueries++
            style := 0
            try style := WinGetStyle("ahk_id " . hwnd)
            catch
                continue
            if !(style & 0x00010000) || !(style & 0x00040000)
                continue
            oldQueries++
            cls := ""
            try cls := WinGetClass("ahk_id " . hwnd)
            catch
                continue
            if (sysClasses.Has(cls) || cls == "#32770" || InStr(cls, "Popup"))
                continue
            oldQueries++
            proc := ""
            try proc := StrLower(WinGetProcessName("ahk_id " . hwnd))
            catch
                continue
            if ignoreProcs.Has(proc)
                continue
        }
    }
    oldMs := QpcDiffMs(t0, QpcNow())

    ; 新方案: 预热将现存窗口记入免检名单后，稳态每轮仅校验已知句柄是否存活
    known := Map()
    for hwnd in WinGetList() {
        if !hwnd
            continue
        if !DllCall("User32\IsWindowVisible", "Ptr", hwnd)
            continue
        cloaked := 0
        DllCall("dwmapi\DwmGetWindowAttribute", "Ptr", hwnd, "UInt", 14, "UInt*", &cloaked, "UInt", 4)
        if (cloaked == 0)
            known[hwnd] := true
    }

    newQueries := 0
    t1 := QpcNow()
    Loop ticks {
        dead := []
        for h, _ in known {
            newQueries++
            if !DllCall("User32\IsWindow", "Ptr", h)
                dead.Push(h)
        }
        for h in dead
            known.Delete(h)

        for hwnd in WinGetList() {
            if (!hwnd || known.Has(hwnd))
                continue
            if DllCall("User32\IsIconic", "Ptr", hwnd)
                continue
            newQueries++
            if !DllCall("User32\IsWindowVisible", "Ptr", hwnd)
                continue
            newQueries++
            cloaked := 0
            DllCall("dwmapi\DwmGetWindowAttribute", "Ptr", hwnd, "UInt", 14, "UInt*", &cloaked, "UInt", 4)
            if (cloaked != 0)
                continue
            known[hwnd] := true
        }
    }
    newMs := QpcDiffMs(t1, QpcNow())

    ; 按每分钟实际触发频率折算 (旧: 450ms -> 约 133 次/分; 新: 2000ms -> 30 次/分)
    oldPerMinMs := (oldMs / ticks) * (60000 / 450)
    newPerMinMs := (newMs / ticks) * (60000 / 2000)

    out := "【测试 2】新窗口兜底扫描 (当前桌面顶层窗口约 " . topWinCount . " 个，稳态 " . ticks . " 轮)`r`n"
    out .= "  优化前 (无免检名单，同轮数): " . Format("{:.3f}", oldMs) . " ms | 跨进程/属性查询 " . oldQueries . " 次`r`n"
    out .= "  优化后 (免检名单稳态，同轮数): " . Format("{:.3f}", newMs) . " ms | 句柄/基础查询 " . newQueries . " 次`r`n"
    out .= "  单轮加速: " . FmtRatio(oldMs, newMs) . " | 叠加 450ms->2000ms 降频后，每分钟耗时约 " . Format("{:.2f}", oldPerMinMs) . " ms -> " . Format("{:.2f}", newPerMinMs) . " ms (" . FmtRatio(oldPerMinMs, newPerMinMs) . ")"
    return out
}

; ------------------------------------------------------------------------------
; 3. UTF-8 安全数组拷贝对比: 解释型逐字节循环 vs RtlMoveMemory 整块拷贝
; ------------------------------------------------------------------------------
BenchUtf8Copy() {
    chunk := "Hotkey-R 性能基准测试文本 Performance Benchmark 0123456789`n"
    payload := ""
    Loop 600
        payload .= chunk

    utf8Len := Max(0, StrPut(payload, "UTF-8") - 1)
    buf := Buffer(utf8Len + 1)
    StrPut(payload, buf, "UTF-8")
    iters := 10

    firstOld := -1, lastOld := -1
    t0 := QpcNow()
    Loop iters {
        sa := ComObjArray(0x11, utf8Len)
        Loop utf8Len {
            sa[A_Index - 1] := NumGet(buf, A_Index - 1, "UChar")
        }
        if (A_Index == 1) {
            firstOld := sa[0]
            lastOld  := sa[utf8Len - 1]
        }
    }
    oldMs := QpcDiffMs(t0, QpcNow())

    firstNew := -1, lastNew := -1
    t1 := QpcNow()
    Loop iters {
        sa := ComObjArray(0x11, utf8Len)
        psa := ComObjValue(sa)
        pvData := 0
        if (DllCall("OleAut32\SafeArrayAccessData", "Ptr", psa, "Ptr*", &pvData) == 0 && pvData) {
            try DllCall("Kernel32\RtlMoveMemory", "Ptr", pvData, "Ptr", buf.Ptr, "UPtr", utf8Len)
            finally DllCall("OleAut32\SafeArrayUnaccessData", "Ptr", psa)
        }
        if (A_Index == 1) {
            firstNew := sa[0]
            lastNew  := sa[utf8Len - 1]
        }
    }
    newMs := QpcDiffMs(t1, QpcNow())
    sameCheck := (firstOld == firstNew && lastOld == lastNew) ? "通过" : "不一致!"

    out := "【测试 3】HTTP UTF-8 载荷打包 (约 " . Round(utf8Len / 1024, 1) . " KB 长文本 × " . iters . " 次 | 字节校验: " . sameCheck . ")`r`n"
    out .= "  优化前 (AHK 逐字节循环写入): " . Format("{:.3f}", oldMs) . " ms (单次约 " . Format("{:.2f}", oldMs / iters) . " ms)`r`n"
    out .= "  优化后 (RtlMoveMemory 整块复制): " . Format("{:.3f}", newMs) . " ms (单次约 " . Format("{:.3f}", newMs / iters) . " ms)`r`n"
    out .= "  对比: 提速约 " . FmtRatio(oldMs, newMs)
    return out
}

; ------------------------------------------------------------------------------
; 4. 本地通知服务未响应时的阻塞时长对比 (测向未占用端口 127.0.0.1:15999 发送 POST)
; ------------------------------------------------------------------------------
BenchHttpTimeout() {
    url := "http://127.0.0.1:15999/toast"
    body := '{"text":"perf_test"}'

    oldStatus := "异常(预期)"
    t0 := QpcNow()
    try {
        h1 := ComObject("WinHttp.WinHttpRequest.5.1")
        h1.Open("POST", url, false)
        h1.SetRequestHeader("Content-Type", "application/json; charset=utf-8")
        h1.SetTimeouts(2000, 2000, 80, 80)
        h1.Send(body)
        oldStatus := "收到响应(端口被占用)"
    }
    oldMs := QpcDiffMs(t0, QpcNow())

    newStatus := "异常(预期)"
    t1 := QpcNow()
    try {
        h2 := ComObject("WinHttp.WinHttpRequest.5.1")
        h2.Open("POST", url, false)
        h2.SetRequestHeader("Content-Type", "application/json; charset=utf-8")
        h2.SetTimeouts(80, 80, 80, 80)
        h2.Send(body)
        newStatus := "收到响应(端口被占用)"
    }
    newMs := QpcDiffMs(t1, QpcNow())

    asyncKeep := ""
    t2 := QpcNow()
    try {
        h3 := ComObject("WinHttp.WinHttpRequest.5.1")
        h3.Open("POST", url, true)
        h3.SetRequestHeader("Content-Type", "application/json; charset=utf-8")
        h3.SetTimeouts(80, 80, 80, 80)
        h3.Send(body)
        asyncKeep := h3
    }
    asyncMs := QpcDiffMs(t2, QpcNow())

    out := "【测试 4】通知服务离线/无响应时主线程卡顿 (端口 127.0.0.1:15999)`r`n"
    out .= "  优化前 (连接超时 2000ms, 同步): " . Format("{:.1f}", oldMs) . " ms [" . oldStatus . "]`r`n"
    out .= "  优化后 (连接超时 80ms, 同步):   " . Format("{:.1f}", newMs) . " ms [" . newStatus . "]`r`n"
    out .= "  异步即发即忘 (如 HideLoading):  " . Format("{:.2f}", asyncMs) . " ms`r`n"
    out .= "  注: WinHTTP 回环连接失败粒度受 Windows TCP 栈影响，实测以本机为准。"
    return out
}

; ------------------------------------------------------------------------------
; 5. 悬浮盘保活续命对比: 全量 GDI+ 重绘 + UpdateLayeredWindow vs SetWindowPos(0x0013)
; ------------------------------------------------------------------------------
BenchCanvasKeepAlive() {
    canvasW := 520, canvasH := 360
    iters := 15

    DllCall("Kernel32\LoadLibraryW", "WStr", "gdiplus.dll", "Ptr")
    si := Buffer(24, 0)
    NumPut("UInt", 1, si, 0)
    token := 0
    if (DllCall("gdiplus\GdiplusStartup", "UPtr*", &token, "Ptr", si, "Ptr", 0) != 0)
        return "【测试 5】GDI+ 初始化失败，已跳过。"

    bitmaps := []
    photoDir := A_ScriptDir "\Z-Resources\photo"
    if DirExist(photoDir) {
        Loop Files, photoDir "\*.png" {
            pStream := 0, pBmp := 0
            if (DllCall("shlwapi\SHCreateStreamOnFileEx", "WStr", A_LoopFileFullPath, "UInt", 0, "UInt", 0x80, "Int", 0, "Ptr", 0, "Ptr*", &pStream) == 0 && pStream) {
                DllCall("gdiplus\GdipLoadImageFromStream", "Ptr", pStream, "Ptr*", &pBmp)
                ObjRelease(pStream)
            }
            if (pBmp)
                bitmaps.Push(pBmp)
            if (bitmaps.Length >= 40)
                break
        }
    }

    items := []
    Loop 40 {
        col := Mod(A_Index - 1, 8)
        row := (A_Index - 1) // 8
        items.Push({
            x: 20 + col * 60,
            y: 20 + row * 64,
            w: 44,
            h: 44,
            bmp: (A_Index <= bitmaps.Length) ? bitmaps[A_Index] : 0
        })
    }

    g := Gui("+AlwaysOnTop -Caption +ToolWindow -DPIScale +E0x80000", "PerfBenchCanvas")
    g.Show("x-10000 y-10000 w" canvasW " h" canvasH " NoActivate")
    hwnd := g.Hwnd

    oldMs := 0.0, newMs := 0.0
    try {
        t0 := QpcNow()
        Loop iters {
            RenderBenchCanvas(hwnd, canvasW, canvasH, items)
        }
        oldMs := QpcDiffMs(t0, QpcNow())

        t1 := QpcNow()
        Loop iters {
            ; 等同 ExtendDisplay() 新实现：只维持置顶，不重绘
            DllCall("User32\SetWindowPos", "Ptr", hwnd, "Ptr", -1, "Int", 0, "Int", 0, "Int", 0, "Int", 0, "UInt", 0x0013)
        }
        newMs := QpcDiffMs(t1, QpcNow())
    } finally {
        g.Destroy()
        for b in bitmaps {
            try DllCall("gdiplus\GdipDisposeImage", "Ptr", b)
        }
        DllCall("gdiplus\GdiplusShutdown", "UPtr", token)
    }

    bmpNote := (bitmaps.Length > 0) ? ("已载入 " . bitmaps.Length . " 张真实 PNG") : "无本地 PNG，已用纯色块代替"
    out := "【测试 5】悬浮盘保活续命 (" . canvasW . "×" . canvasH . " 画布 / 40 图标 × " . iters . " 次 | " . bmpNote . ")`r`n"
    out .= "  优化前 (全量 GDI+ 双三次重绘): " . Format("{:.3f}", oldMs) . " ms (单次约 " . Format("{:.2f}", oldMs / iters) . " ms)`r`n"
    out .= "  优化后 (仅置顶 SetWindowPos):  " . Format("{:.3f}", newMs) . " ms (单次约 " . Format("{:.3f}", newMs / iters) . " ms)`r`n"
    out .= "  对比: 提速约 " . FmtRatio(oldMs, newMs)
    return out
}

RenderBenchCanvas(hwnd, canvasW, canvasH, items) {
    hdcScreen := DllCall("User32\GetDC", "Ptr", 0, "Ptr")
    hdcMem    := DllCall("Gdi32\CreateCompatibleDC", "Ptr", hdcScreen, "Ptr")

    bi := Buffer(40, 0)
    NumPut("UInt", 40, bi, 0)
    NumPut("Int", canvasW, bi, 4)
    NumPut("Int", -canvasH, bi, 8)
    NumPut("UShort", 1, bi, 12)
    NumPut("UShort", 32, bi, 14)

    pBits := 0
    hbm := DllCall("Gdi32\CreateDIBSection", "Ptr", hdcMem, "Ptr", bi, "UInt", 0, "Ptr*", &pBits, "Ptr", 0, "UInt", 0, "Ptr")
    obm := DllCall("Gdi32\SelectObject", "Ptr", hdcMem, "Ptr", hbm, "Ptr")

    pGraphics := 0
    DllCall("gdiplus\GdipCreateFromHDC", "Ptr", hdcMem, "Ptr*", &pGraphics)
    if (pGraphics) {
        DllCall("gdiplus\GdipSetSmoothingMode", "Ptr", pGraphics, "Int", 4)
        DllCall("gdiplus\GdipSetInterpolationMode", "Ptr", pGraphics, "Int", 7)
        DllCall("gdiplus\GdipSetPixelOffsetMode", "Ptr", pGraphics, "Int", 2)
        DllCall("gdiplus\GdipGraphicsClear", "Ptr", pGraphics, "UInt", 0x00000000)

        pPath := CreateBenchRoundRect(0, 0, canvasW, canvasH, 16)
        if (pPath) {
            pBg := 0
            DllCall("gdiplus\GdipCreateSolidFill", "UInt", 0x0D808080, "Ptr*", &pBg)
            if (pBg) {
                DllCall("gdiplus\GdipFillPath", "Ptr", pGraphics, "Ptr", pBg, "Ptr", pPath)
                DllCall("gdiplus\GdipDeleteBrush", "Ptr", pBg)
            }
            DllCall("gdiplus\GdipDeletePath", "Ptr", pPath)
        }

        pFallback := 0
        for it in items {
            if (it.bmp) {
                DllCall("gdiplus\GdipDrawImageRectI", "Ptr", pGraphics, "Ptr", it.bmp, "Int", it.x, "Int", it.y, "Int", it.w, "Int", it.h)
            } else {
                if !pFallback
                    DllCall("gdiplus\GdipCreateSolidFill", "UInt", 0x806699FF, "Ptr*", &pFallback)
                if pFallback
                    DllCall("gdiplus\GdipFillRectangleI", "Ptr", pGraphics, "Ptr", pFallback, "Int", it.x, "Int", it.y, "Int", it.w, "Int", it.h)
            }
        }
        if pFallback
            DllCall("gdiplus\GdipDeleteBrush", "Ptr", pFallback)

        DllCall("gdiplus\GdipDeleteGraphics", "Ptr", pGraphics)
    }

    ptDst := Buffer(8, 0), NumPut("Int", -10000, ptDst, 0), NumPut("Int", -10000, ptDst, 4)
    szWnd := Buffer(8, 0), NumPut("Int", canvasW, szWnd, 0), NumPut("Int", canvasH, szWnd, 4)
    ptSrc := Buffer(8, 0)
    blend := Buffer(4, 0), NumPut("UChar", 0, blend, 0), NumPut("UChar", 255, blend, 2), NumPut("UChar", 1, blend, 3)

    DllCall("User32\UpdateLayeredWindow", "Ptr", hwnd, "Ptr", hdcScreen, "Ptr", ptDst, "Ptr", szWnd, "Ptr", hdcMem, "Ptr", ptSrc, "UInt", 0, "Ptr", blend, "UInt", 0x00000002)

    DllCall("Gdi32\SelectObject", "Ptr", hdcMem, "Ptr", obm)
    DllCall("Gdi32\DeleteObject", "Ptr", hbm)
    DllCall("Gdi32\DeleteDC", "Ptr", hdcMem)
    DllCall("User32\ReleaseDC", "Ptr", 0, "Ptr", hdcScreen)
}

CreateBenchRoundRect(x, y, w, h, radius) {
    pPath := 0
    if (DllCall("gdiplus\GdipCreatePath", "Int", 0, "Ptr*", &pPath) != 0 || !pPath)
        return 0
    r := Min(Float(radius), Float(w) / 2.0, Float(h) / 2.0)
    fx := Float(x), fy := Float(y), fw := Float(w), fh := Float(h), d := r * 2.0
    DllCall("gdiplus\GdipAddPathArc", "Ptr", pPath, "Float", fx,          "Float", fy,          "Float", d, "Float", d, "Float", 180.0, "Float", 90.0)
    DllCall("gdiplus\GdipAddPathArc", "Ptr", pPath, "Float", fx + fw - d, "Float", fy,          "Float", d, "Float", d, "Float", 270.0, "Float", 90.0)
    DllCall("gdiplus\GdipAddPathArc", "Ptr", pPath, "Float", fx + fw - d, "Float", fy + fh - d, "Float", d, "Float", d, "Float", 0.0,   "Float", 90.0)
    DllCall("gdiplus\GdipAddPathArc", "Ptr", pPath, "Float", fx,          "Float", fy + fh - d, "Float", d, "Float", d, "Float", 90.0,  "Float", 90.0)
    DllCall("gdiplus\GdipClosePathFigure", "Ptr", pPath)
    return pPath
}

ShowReportGui(text) {
    g := Gui("+ToolWindow +Resize", "Hotkey-R 性能对比报告")
    g.SetFont("s10", "Consolas")
    g.Add("Edit", "w780 h470 ReadOnly Multi -Wrap HScroll VScroll", text)
    btnClose := g.Add("Button", "w100 Default", "关闭")
    btnClose.OnEvent("Click", (*) => ExitApp())
    g.OnEvent("Close", (*) => ExitApp())
    g.OnEvent("Escape", (*) => ExitApp())
    g.Show()
    btnClose.Focus()
}