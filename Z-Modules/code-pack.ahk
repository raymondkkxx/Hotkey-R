#Requires AutoHotkey v2.0
; ==============================================================================
; 文件: Z-Modules\code-pack.ahk
; 说明: CodeContext 代码打包工具调度模块
;       - 悬浮图标 code-pack.png 或快捷键 F2 + c 触发 Z-Modules\code-pack\run.vbs
;       - 自动锁定当前资源管理器目录（无有效窗口时回退桌面），通过命令行参数传给 run.vbs
;       - 以普通用户权限降权启动（匹配手动双击 run.vbs），使 CodeContext 走原生 Qt OLE 拖放
;       - 通过 --ahk-py= 命令行参数传递 SysUtils.ResolveValidPythonw() 解析到的有效 pythonw，
;         规避 PATH 中精简版 Python 劫持，同时兼容降权后的进程环境隔离
; ==============================================================================

class CodePack {
    static GetVbsPath() {
        global APP_CodePackVbs
        return (IsSet(APP_CodePackVbs) && APP_CodePackVbs != "")
            ? APP_CodePackVbs
            : (A_ScriptDir "\Z-Modules\code-pack\run.vbs")
    }

    static NormalizeDisplayDir(rawPath) {
        cleaned := Trim(String(rawPath), ' "`t`r`n')
        if (cleaned == "")
            cleaned := A_Desktop
        cleaned := RTrim(cleaned, "\")
        if RegExMatch(cleaned, "^[A-Za-z]:$")
            cleaned .= "\"
        return cleaned
    }

    static FormatQuotedArg(rawValue) {
        val := String(rawValue)
        if (val == "")
            return ""
        ; Windows CommandLineToArgvW 规则：闭合引号前的反斜杠需成对转义，防止 "C:\" 吞掉引号
        argVal := RegExReplace(val, "(\\+)$", "$1$1")
        return '"' . argVal . '"'
    }

    static ResolveTargetDir() {
        rawDir := ""
        try rawDir := GetBestExplorerPath()
        displayDir := this.NormalizeDisplayDir(rawDir)
        if !DirExist(displayDir)
            displayDir := this.NormalizeDisplayDir(A_Desktop)
        return displayDir
    }

    static BuildLaunchArgs(vbsPath, workDir, targetDir) {
        args := this.FormatQuotedArg(vbsPath)

        pywExe := Trim(SysUtils.ResolveValidPythonw(workDir), ' "`t`r`n')
        if (pywExe != "" && InStr(pywExe, "\") && FileExist(pywExe))
            args .= " " . this.FormatQuotedArg("--ahk-py=" . pywExe)

        if (targetDir != "")
            args .= " " . this.FormatQuotedArg(targetDir)

        return args
    }

    ; --- 降权通道 1：通过桌面 Explorer 的 IShellWindows -> ShellExecute 以普通用户权限启动 ---
    static RunUnelevatedViaShell(exePath, args, workDir, show := 1) {
        try {
            shellWindows := ComObject("Shell.Application").Windows
            ; SWC_DESKTOP = 8, SWFO_NEEDDISPATCH = 1, VT_BYREF|VT_I4 = 0x4003
            hwndBuf := Buffer(8, 0)
            desktop := shellWindows.FindWindowSW(0, ComValue(0, 0), 8, ComValue(0x4003, hwndBuf.Ptr), 1)
            if (!desktop)
                return false

            ; 优先直接通过桌面对象调用 ShellExecute
            try {
                desktop.Document.Application.ShellExecute(exePath, args, workDir, "open", show)
                return true
            }

            ; 备用：SID_STopLevelBrowser -> IShellBrowser::QueryActiveShellView -> GetItemObject
            pBrowser := ComObjQuery(
                desktop,
                "{4C96BE40-915C-11CF-99D3-00AA004AE837}",
                "{000214E2-0000-0000-C000-000000000046}"
            )
            if (!pBrowser)
                return false

            pView := 0
            if (ComCall(15, pBrowser, "Ptr*", &pView) != 0 || !pView)
                return false

            try {
                iidDisp := Buffer(16, 0)
                DllCall("ole32\CLSIDFromString", "WStr", "{00020400-0000-0000-C000-000000000046}", "Ptr", iidDisp)
                pDisp := 0
                ; IShellView::GetItemObject(SVGIO_BACKGROUND = 0, IID_IDispatch, &pDisp)
                if (ComCall(15, pView, "UInt", 0, "Ptr", iidDisp, "Ptr*", &pDisp) != 0 || !pDisp)
                    return false
                viewDisp := ComValue(9, pDisp)
                viewDisp.Application.ShellExecute(exePath, args, workDir, "open", show)
                return true
            } finally {
                ObjRelease(pView)
            }
        } catch {
            return false
        }
    }

    ; --- 降权通道 2：复制 explorer.exe 的普通用户主令牌调用 CreateProcessWithTokenW ---
    static RunUnelevatedViaToken(exePath, args, workDir) {
        shellHwnd := DllCall("User32\GetShellWindow", "Ptr")
        if (!shellHwnd)
            return false

        shellPid := 0
        DllCall("User32\GetWindowThreadProcessId", "Ptr", shellHwnd, "UInt*", &shellPid)
        if (!shellPid)
            return false

        ; PROCESS_QUERY_LIMITED_INFORMATION = 0x1000
        hProc := DllCall("Kernel32\OpenProcess", "UInt", 0x1000, "Int", 0, "UInt", shellPid, "Ptr")
        if (!hProc)
            return false

        hToken := 0
        hDupToken := 0
        try {
            ; TOKEN_DUPLICATE = 0x0002
            if !DllCall("Advapi32\OpenProcessToken", "Ptr", hProc, "UInt", 0x0002, "Ptr*", &hToken)
                return false

            ; MAXIMUM_ALLOWED = 0x02000000, SecurityImpersonation = 2, TokenPrimary = 1
            if !DllCall("Advapi32\DuplicateTokenEx", "Ptr", hToken, "UInt", 0x02000000, "Ptr", 0, "Int", 2, "Int", 1, "Ptr*", &hDupToken)
                return false

            fullCmd := this.FormatQuotedArg(exePath) . (args != "" ? (" " . args) : "")
            cmdBuf := Buffer(StrPut(fullCmd, "UTF-16"), 0)
            StrPut(fullCmd, cmdBuf, "UTF-16")

            siSize := (A_PtrSize == 8) ? 104 : 68
            si := Buffer(siSize, 0)
            NumPut("UInt", siSize, si, 0)
            ; STARTF_USESHOWWINDOW = 0x1, SW_SHOWNORMAL = 1
            NumPut("UInt", 0x1, si, (A_PtrSize == 8) ? 60 : 44)
            NumPut("UShort", 1, si, (A_PtrSize == 8) ? 64 : 48)
            pi := Buffer((A_PtrSize == 8) ? 24 : 16, 0)

            ok := DllCall("Advapi32\CreateProcessWithTokenW"
                , "Ptr", hDupToken
                , "UInt", 0
                , "Ptr", 0
                , "Ptr", cmdBuf.Ptr
                , "UInt", 0
                , "Ptr", 0
                , "WStr", workDir
                , "Ptr", si.Ptr
                , "Ptr", pi.Ptr
                , "Int")
            if (!ok)
                return false

            hNewProc := NumGet(pi, 0, "Ptr")
            hNewThread := NumGet(pi, A_PtrSize, "Ptr")
            if (hNewThread)
                DllCall("Kernel32\CloseHandle", "Ptr", hNewThread)
            if (hNewProc)
                DllCall("Kernel32\CloseHandle", "Ptr", hNewProc)
            return true
        } catch {
            return false
        } finally {
            if (hDupToken)
                DllCall("Kernel32\CloseHandle", "Ptr", hDupToken)
            if (hToken)
                DllCall("Kernel32\CloseHandle", "Ptr", hToken)
            DllCall("Kernel32\CloseHandle", "Ptr", hProc)
        }
    }

    static Launch(hidePanel := true) {
        if (hidePanel)
            RadialCluster.HideAll()

        vbsPath := this.GetVbsPath()
        if !FileExist(vbsPath) {
            SysUtils.ShowTip("❌ 未找到代码打包启动脚本：`n" . vbsPath, -2500)
            return false
        }

        SplitPath(vbsPath, , &workDir)
        targetDir := this.ResolveTargetDir()
        wscriptExe := A_WinDir "\System32\wscript.exe"
        if !FileExist(wscriptExe)
            wscriptExe := "wscript.exe"

        args := this.BuildLaunchArgs(vbsPath, workDir, targetDir)
        cmdLine := this.FormatQuotedArg(wscriptExe) . " " . args
        usedElevatedFallback := false

        try {
            ; 放行新启动的普通权限进程获取前台焦点
            DllCall("User32\AllowSetForegroundWindow", "Int", -1)

            if (A_IsAdmin) {
                launched := this.RunUnelevatedViaShell(wscriptExe, args, workDir, 1)
                if (!launched)
                    launched := this.RunUnelevatedViaToken(wscriptExe, args, workDir)
                if (!launched) {
                    Run(cmdLine, workDir)
                    usedElevatedFallback := true
                }
            } else {
                Run(cmdLine, workDir)
            }

            isDesktop := (StrLower(RTrim(targetDir, "\")) == StrLower(RTrim(A_Desktop, "\")))
            if (usedElevatedFallback) {
                tipMsg := "⚠️ 降权启动失败，已按管理员权限启动（拖放可能受限）`n" . targetDir
            } else {
                tipMsg := isDesktop
                    ? "🚀 代码打包工作台已启动 (默认桌面)"
                    : ("📁 已锁定目录：`n" . targetDir)
            }
            SysUtils.ShowTip(tipMsg, usedElevatedFallback ? -3000 : -2000)
            return true
        } catch as err {
            SysUtils.ShowTip("❌ 启动失败：" . err.Message, -2500)
            return false
        }
    }
}

; 全局触发入口（供 RadialCluster 悬浮图标 code-pack.png、固定面板与 F2 + c 调用）
TriggerCodePack(*) => CodePack.Launch(true)