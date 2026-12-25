#Requires AutoHotkey v2.0
; ==============================================================================
; 文件: Z-Modules\ExternalTools.ahk
; 说明: 开发者专属辅助工具 (MarkText 划词穿透存入、独立新窗口唤起、工程文件工具、PWA强开调度、浏览器标签页快捷关闭/恢复)
; ==============================================================================

; --- 内部辅助：统一探测可用的 python.exe (优先虚拟环境 -> 用户安装目录 -> 全局 PATH) ---
ResolvePythonExe(workDir) {
    candidates := [
        workDir "\venv\Scripts\python.exe",
        A_ScriptDir "\venv\Scripts\python.exe",
        A_ScriptDir "\.venv\Scripts\python.exe"
    ]
    for p in candidates {
        if FileExist(p)
            return p
    }

    Loop Files, EnvGet("LOCALAPPDATA") "\Programs\Python\Python*\python.exe", "D" {
        if FileExist(A_LoopFileFullPath)
            return A_LoopFileFullPath
    }
    Loop Files, A_ProgramFiles "\Python*\python.exe", "D" {
        if FileExist(A_LoopFileFullPath)
            return A_LoopFileFullPath
    }
    return "python.exe"
}

; --- 定时记录 MarkText 最近活动窗口 ---
TrackActiveMarkText() {
    global g_LastMarkTextHwnd
    if actHwnd := WinActive("ahk_exe marktext.exe") {
        if IsValidMarkTextWindow(actHwnd)
            g_LastMarkTextHwnd := actHwnd
    }
}

; --- MarkText 划词摘抄左键入口 (有窗口则追加，无窗口则新建) ---
TriggerExcerptSave(*) {
    global g_LastCopiedText, g_LastActiveTargetWin
    RadialCluster.HideAll()

    rawText := Trim(g_LastCopiedText != "" ? g_LastCopiedText : SysUtils.SafeGetClipboard(), " `t`r`n")
    if (rawText == "") {
        SysUtils.ShowTip("⚠️ 未检测到有效摘抄文本", -1500)
        return
    }

    ; 1. 记录触发摘抄的源窗口 (如 Chrome 浏览器)
    sourceHwnd := (g_LastActiveTargetWin && WinExist("ahk_id " . g_LastActiveTargetWin)) ? g_LastActiveTargetWin : WinActive("A")
    if (sourceHwnd && WinGetProcessName("ahk_id " . sourceHwnd) = "marktext.exe") {
        sourceHwnd := 0
    }

    ; 2. 探测 MarkText 顶层真身窗口 (MRU 优先)
    mruHwnd := GetMruMarkTextHwnd()

    if (!mruHwnd) {
        CreateAndOpenNewExcerptFile(rawText)
        return
    }

    ; 强行穿透前台锁，唤醒目标 MarkText 并追加文本
    if !ActivateAndFocusMarkText(mruHwnd) {
        SysUtils.ShowTip("❌ 唤醒并聚焦 MarkText 失败", -1500)
        return
    }

    oldClip := SysUtils.SafeGetClipboardAll()
    SysUtils.SafeSetClipboard(rawText)
    if !ClipWait(0.5, 1) {
        SysUtils.SafeSetClipboard(oldClip)
        SysUtils.ShowTip("❌ 剪贴板设置失败", -1500)
        return
    }

    SendEvent("{Blind}{Ctrl Up}{Shift Up}{Alt Up}{LWin Up}{RWin Up}")
    Sleep(40)

    ; 3. 移动到文末 -> 单次 Shift+Enter 软换行 (仅加入一个换行符，避免段落空行) -> 粘贴文本
    SetKeyDelay(20, 20)
    SendEvent("^{End}")
    Sleep(50)
    SendEvent("+{Enter}")
    Sleep(50)
    SendEvent("^v")
    Sleep(250)
    SetKeyDelay(10, -1)

    SendEvent("{Blind}{Ctrl Up}{Shift Up}{Alt Up}{LWin Up}{RWin Up}")

    SysUtils.SafeSetClipboard(oldClip)
    SysUtils.ShowTip("📋 已追加摘抄至 MarkText", -2000)

    ; 4. 平滑恢复到原本的源窗口
    if (sourceHwnd && WinExist("ahk_id " . sourceHwnd)) {
        Sleep(60)
        SysUtils.BringToTop(sourceHwnd)
    }
}

; --- MarkText 划词摘抄右键入口 (强制新建独立文件，无视是否已开窗口) ---
TriggerExcerptSaveNew(*) {
    global g_LastCopiedText
    RadialCluster.HideAll()

    rawText := Trim(g_LastCopiedText != "" ? g_LastCopiedText : SysUtils.SafeGetClipboard(), " `t`r`n")
    if (rawText == "") {
        SysUtils.ShowTip("⚠️ 未检测到有效摘抄文本", -1500)
        return
    }

    SendEvent("{Blind}{Ctrl Up}{Shift Up}{Alt Up}{LWin Up}{RWin Up}")
    CreateAndOpenNewExcerptFile(rawText)
}

; --- 通用：在桌面创建独立 Markdown 文件并使用 MarkText 打开 ---
CreateAndOpenNewExcerptFile(rawText) {
    cleanTitle := SubStr(rawText, 1, 20)
    cleanTitle := RegExReplace(cleanTitle, '[\\/:*?"<>|\r\n\t]+', "_")
    cleanTitle := Trim(cleanTitle, " _`t`r`n")
    if (cleanTitle == "") {
        cleanTitle := "摘抄_" . FormatTime(A_Now, "yyyyMMdd_HHmm")
    }

    basePath := A_Desktop "\" cleanTitle
    targetFile := basePath . ".md"
    if FileExist(targetFile) {
        idx := 1
        while FileExist(basePath . "_" . idx . ".md") {
            idx++
        }
        targetFile := basePath . "_" . idx . ".md"
    }

    try {
        FileAppend(rawText . "`n", targetFile, "UTF-8")
    } catch as err {
        SysUtils.ShowTip("❌ 创建摘抄文件失败: " . err.Message, -2500)
        return
    }

    realExe := GetMarkTextExePath()
    try {
        Run('"' realExe '" "' targetFile '"')
        SysUtils.ShowTip("📝 已新建独立摘抄文件：`n" . cleanTitle . ".md", -2000)
    } catch as err {
        SysUtils.ShowTip("❌ 启动 MarkText 失败: " . err.Message, -2500)
    }
}

; --- 突破 Windows 前台锁与最小化状态，强行激活并物理聚焦 MarkText 编辑区 ---
ActivateAndFocusMarkText(hwnd) {
    if !hwnd || !WinExist("ahk_id " . hwnd)
        return false

    if (WinGetMinMax("ahk_id " . hwnd) == -1) {
        DllCall("User32\ShowWindow", "Ptr", hwnd, "Int", 9)
        Sleep(100)
    }

    hCurWnd := DllCall("User32\GetForegroundWindow", "Ptr")
    curThread := DllCall("Kernel32\GetCurrentThreadId", "UInt")
    fgThread := DllCall("User32\GetWindowThreadProcessId", "Ptr", hCurWnd, "Ptr", 0, "UInt")
    appThread := DllCall("User32\GetWindowThreadProcessId", "Ptr", hwnd, "Ptr", 0, "UInt")

    if (fgThread != 0 && fgThread != curThread)
        DllCall("User32\AttachThreadInput", "UInt", curThread, "UInt", fgThread, "Int", 1)
    if (appThread != 0 && appThread != curThread)
        DllCall("User32\AttachThreadInput", "UInt", curThread, "UInt", appThread, "Int", 1)

    DllCall("User32\keybd_event", "UChar", 0x12, "UChar", 0, "UInt", 0, "UPtr", 0)
    DllCall("User32\keybd_event", "UChar", 0x12, "UChar", 0, "UInt", 2, "UPtr", 0)

    DllCall("User32\BringWindowToTop", "Ptr", hwnd)
    DllCall("User32\SetForegroundWindow", "Ptr", hwnd)
    WinActivate("ahk_id " . hwnd)

    if (fgThread != 0 && fgThread != curThread)
        DllCall("User32\AttachThreadInput", "UInt", curThread, "UInt", fgThread, "Int", 0)
    if (appThread != 0 && appThread != curThread)
        DllCall("User32\AttachThreadInput", "UInt", curThread, "UInt", appThread, "Int", 0)

    if !WinWaitActive("ahk_id " . hwnd, , 2) {
        WinActivate("ahk_id " . hwnd)
        Sleep(100)
    }

    CoordMode("Mouse", "Screen")
    MouseGetPos(&oldX, &oldY)
    WinGetPos(&wx, &wy, &ww, &wh, "ahk_id " . hwnd)

    clickX := wx + Round(ww * 0.5)
    clickY := wy + Round(wh * 0.4)

    DllCall("User32\SetCursorPos", "Int", clickX, "Int", clickY)
    DllCall("User32\mouse_event", "UInt", 0x0002, "UInt", 0, "UInt", 0, "UInt", 0, "UPtr", 0)
    DllCall("User32\mouse_event", "UInt", 0x0004, "UInt", 0, "UInt", 0, "UInt", 0, "UPtr", 0)
    DllCall("User32\SetCursorPos", "Int", oldX, "Int", oldY)

    Sleep(120)
    return true
}

GetMruMarkTextHwnd() {
    global g_LastMarkTextHwnd

    if (g_LastMarkTextHwnd && WinExist("ahk_id " . g_LastMarkTextHwnd)) {
        if IsValidMarkTextWindow(g_LastMarkTextHwnd)
            return g_LastMarkTextHwnd
    }

    for hwnd in WinGetList("ahk_exe marktext.exe") {
        if IsValidMarkTextWindow(hwnd) {
            g_LastMarkTextHwnd := hwnd
            return hwnd
        }
    }
    return 0
}

IsValidMarkTextWindow(hwnd) {
    if !WinExist("ahk_id " . hwnd)
        return false

    title := WinGetTitle("ahk_id " . hwnd)
    if (title == "")
        return false

    exStyle := WinGetExStyle("ahk_id " . hwnd)
    if ((exStyle & 0x00000080) && !(exStyle & 0x00040000))
        return false

    class := WinGetClass("ahk_id " . hwnd)
    if (class != "Chrome_WidgetWin_1" && !InStr(class, "Widget"))
        return false

    owner := DllCall("User32\GetWindow", "Ptr", hwnd, "UInt", 4, "Ptr")
    if (owner != 0 && DllCall("User32\IsWindowVisible", "Ptr", owner))
        return false

    if (WinGetMinMax("ahk_id " . hwnd) != -1) {
        WinGetPos(,, &w, &h, "ahk_id " . hwnd)
        if (w < 200 || h < 200)
            return false
    }

    return true
}

OpenNewMarkTextWindow() {
    mruHwnd := GetMruMarkTextHwnd()

    if (mruHwnd) {
        if ActivateAndFocusMarkText(mruHwnd) {
            SendEvent("{Ctrl Up}{Shift Up}{Alt Up}{LWin Up}{RWin Up}")
            Sleep(60)
            SetKeyDelay(35, 35)
            SendEvent("{Ctrl Down}{Shift Down}n{Shift Up}{Ctrl Up}")
            SetKeyDelay(10, -1)
            SysUtils.ShowTip("🪟 已打开 MarkText 新窗口", -1500)
            return
        }
    }

    realExe := GetMarkTextExePath()
    try {
        Run('"' realExe '"')
        SysUtils.ShowTip("🚀 正在启动 MarkText 新窗口...", -1500)
    } catch as err {
        SysUtils.ShowTip("❌ 启动 MarkText 失败: " . err.Message, -2500)
    }
}

GetMarkTextExePath() {
    global APP_MarkText
    if hwnd := WinExist("ahk_exe marktext.exe") {
        try {
            procPath := WinGetProcessPath("ahk_id " . hwnd)
            if FileExist(procPath)
                return procPath
        }
    }
    if FileExist(APP_MarkText)
        return APP_MarkText

    candidates := [
        EnvGet("LOCALAPPDATA") "\Programs\marktext\MarkText.exe",
        EnvGet("LOCALAPPDATA") "\Programs\MarkText\MarkText.exe",
        EnvGet("ProgramFiles") "\MarkText\MarkText.exe",
        EnvGet("ProgramFiles") "\marktext\marktext.exe",
        EnvGet("ProgramFiles(x86)") "\MarkText\MarkText.exe"
    ]
    for p in candidates {
        if (p != "" && FileExist(p))
            return p
    }
    return "marktext.exe"
}

QuickCopyLastTemplate() {
    global APP_CopyTemplate
    if !FileExist(APP_CopyTemplate) {
        SysUtils.ShowTip("❌ 未找到模板选择器脚本：`n" . APP_CopyTemplate, -2500)
        return
    }

    SplitPath(APP_CopyTemplate,, &workDir)
    pywExe := SysUtils.ResolveValidPythonw(workDir)

    try {
        Run('"' pywExe '" "' APP_CopyTemplate '" --last', workDir, "Hide")
    } catch as err {
        SysUtils.ShowTip("❌ 快速复制启动失败：" . err.Message, -2500)
    }
}

LaunchDeveloperTemplateSelector() {
    global APP_CopyTemplate
    if !FileExist(APP_CopyTemplate) {
        SysUtils.ShowTip("❌ 未找到模板选择器脚本：`n" . APP_CopyTemplate, -2500)
        return
    }

    SplitPath(APP_CopyTemplate,, &workDir)
    pyExe := ResolvePythonExe(workDir)

    try {
        Run('cmd.exe /c start "Developer Template Selector" "' pyExe '" "' APP_CopyTemplate '"', workDir)
    } catch as err {
        SysUtils.ShowTip("❌ 启动失败：" . err.Message, -2500)
    }
}

LaunchCodePacker() {
    global APP_CodePacker
    if !FileExist(APP_CodePacker) {
        SysUtils.ShowTip("❌ 未找到代码打包脚本：`n" . APP_CodePacker, -2500)
        return
    }

    SplitPath(APP_CodePacker,, &workDir)
    pyExe := SysUtils.ResolveValidPythonw(workDir)
    if (pyExe = "pythonw.exe")
        pyExe := ResolvePythonExe(workDir)

    targetDir := GetBestExplorerPath()

    try {
        Run('"' pyExe '" "' APP_CodePacker '" "' targetDir '"', workDir)
        isDesktop := (targetDir == A_Desktop)
        tipMsg := isDesktop ? "🚀 代码打包工作台已启动 (默认桌面)" : ("📁 已锁定目录：`n" . targetDir)
        SysUtils.ShowTip(tipMsg, -2000)
    } catch as err {
        SysUtils.ShowTip("❌ 启动失败：" . err.Message, -2500)
    }
}

LaunchAssetsGalleryMd() {
    global APP_AssetsGalleryMd
    if !FileExist(APP_AssetsGalleryMd) {
        SysUtils.ShowTip("❌ 未找到图片表格生成器脚本：`n" . APP_AssetsGalleryMd, -2500)
        return
    }

    SplitPath(APP_AssetsGalleryMd,, &workDir)
    pywExe := SysUtils.ResolveValidPythonw(workDir)

    targetDir := GetBestExplorerPath()
    cleanTarget := RTrim(targetDir, "\")
    if (StrLen(cleanTarget) == 2 && SubStr(cleanTarget, 2, 1) == ":")
        cleanTarget .= "\"

    try {
        Run('"' pywExe '" "' APP_AssetsGalleryMd '" "' cleanTarget '"', workDir)
        isDesktop := (RTrim(cleanTarget, "\") == RTrim(A_Desktop, "\"))
        tipMsg := isDesktop ? "🖼️ 图片表格生成器已启动 (默认桌面)" : ("🖼️ 已锁定目录：`n" . cleanTarget)
        SysUtils.ShowTip(tipMsg, -2000)
    } catch as err {
        SysUtils.ShowTip("❌ 启动失败：" . err.Message, -2500)
    }
}

LaunchCreateBlank() {
    global APP_CreateBlank, APP_PowerShell
    if !FileExist(APP_CreateBlank) {
        SysUtils.ShowTip("❌ 未找到空白文件生成器脚本：`n" . APP_CreateBlank, -2500)
        return
    }

    SplitPath(APP_CreateBlank,, &workDir)
    pyExe := ResolvePythonExe(workDir)

    targetDir := GetBestExplorerPath()
    cleanTarget := RTrim(targetDir, "\")

    safePy     := StrReplace(pyExe, "'", "''")
    safeScript := StrReplace(APP_CreateBlank, "'", "''")
    safeTarget := StrReplace(cleanTarget, "'", "''")

    innerCmd := "& '" safePy "' '" safeScript "' '" safeTarget "'"

    isDesktop := (cleanTarget == RTrim(A_Desktop, "\"))
    tipMsg := isDesktop ? "📄 已定位【桌面】准备新建空白文件..." : ("📁 已定位当前目录准备新建：`n" . cleanTarget)
    SysUtils.ShowTip(tipMsg, -1800)

    try {
        if (FileExist(APP_PowerShell) && InStr(APP_PowerShell, "wt.exe")) {
            Run('"' APP_PowerShell '" -d "' cleanTarget '" powershell.exe -NoLogo -ExecutionPolicy Bypass -Command "' innerCmd '"', cleanTarget)
        } else {
            Run('wt.exe -d "' cleanTarget '" powershell.exe -NoLogo -ExecutionPolicy Bypass -Command "' innerCmd '"', cleanTarget)
        }
    } catch {
        try {
            Run('powershell.exe -NoLogo -ExecutionPolicy Bypass -Command "' innerCmd '"', cleanTarget)
        } catch as err {
            SysUtils.ShowTip("❌ 启动失败：" . err.Message, -2500)
        }
    }
}

; ==============================================================================
;           【资源管理器目录智能感测引擎 (单窗口 / 多窗口MRU / 桌面回退)】
; ==============================================================================

GetBestExplorerPath() {
    validExplorers := GetValidExplorerWindows()

    if (validExplorers.Length == 0) {
        return A_Desktop
    }

    targetHwnd := validExplorers[1]
    folderPath := GetExplorerDisplayedPath(targetHwnd)

    if (folderPath != "" && InStr(FileExist(folderPath), "D")) {
        return folderPath
    }

    if (validExplorers.Length > 1) {
        for idx, hwnd in validExplorers {
            if (idx == 1)
                continue
            altPath := GetExplorerDisplayedPath(hwnd)
            if (altPath != "" && InStr(FileExist(altPath), "D"))
                return altPath
        }
    }

    return A_Desktop
}

GetValidExplorerWindows() {
    validList := []

    for hwnd in WinGetList("ahk_class CabinetWClass") {
        if !WinExist("ahk_id " . hwnd)
            continue

        if !DllCall("User32\IsWindowVisible", "Ptr", hwnd)
            continue

        cloaked := 0
        DllCall("dwmapi\DwmGetWindowAttribute", "Ptr", hwnd, "UInt", 14, "UInt*", &cloaked, "UInt", 4)
        if (cloaked != 0)
            continue

        exStyle := WinGetExStyle("ahk_id " . hwnd)
        if ((exStyle & 0x00000080) && !(exStyle & 0x00040000))
            continue

        if (WinGetMinMax("ahk_id " . hwnd) != -1) {
            WinGetPos(,, &w, &h, "ahk_id " . hwnd)
            if (w < 100 || h < 100)
                continue
        }

        validList.Push(hwnd)
    }

    return validList
}

GetExplorerDisplayedPath(targetHwnd) {
    if !targetHwnd || !WinExist("ahk_id " . targetHwnd)
        return ""

    try {
        shell := ComObject("Shell.Application")
        activeTabPath := ""
        firstValidPath := ""

        for win in shell.Windows {
            if !win
                continue

            wHwnd := 0
            try wHwnd := win.HWND
            if (wHwnd != targetHwnd)
                continue

            curPath := ""
            try curPath := win.Document.Folder.Self.Path
            if (curPath == "" || !InStr(FileExist(curPath), "D"))
                continue

            if (firstValidPath == "")
                firstValidPath := curPath

            if IsExplorerTabActive(win) {
                activeTabPath := curPath
                break
            }
        }

        if (activeTabPath != "")
            return activeTabPath
        if (firstValidPath != "")
            return firstValidPath
    }

    return GetExplorerAddressBarPath(targetHwnd)
}

IsExplorerTabActive(win) {
    try {
        sp := ComObjQuery(win, "{6d5140c1-7436-11ce-8034-00aa00248321}")
        if !sp
            return false

        guidService := Buffer(16)
        DllCall("ole32\CLSIDFromString", "Str", "{4C96BE40-915C-11CF-99D3-00AA004AE837}", "Ptr", guidService)
        iidSB := Buffer(16)
        DllCall("ole32\CLSIDFromString", "Str", "{000214E2-0000-0000-C000-000000000046}", "Ptr", iidSB)

        pSB := 0
        hr := ComCall(3, sp, "Ptr", guidService, "Ptr", iidSB, "Ptr*", &pSB)
        if (hr == 0 && pSB) {
            tabHwnd := 0
            ComCall(3, pSB, "Ptr*", &tabHwnd)
            ObjRelease(pSB)

            if (tabHwnd && DllCall("User32\IsWindowVisible", "Ptr", tabHwnd))
                return true
        }
    }
    return false
}

GetExplorerAddressBarPath(hwnd) {
    if !hwnd || !WinExist("ahk_id " . hwnd)
        return ""

    candidateControls := [
        "Address Band Root",
        "ToolbarWindow323",
        "ToolbarWindow322",
        "Edit1"
    ]
    for ctrl in candidateControls {
        try {
            txt := ControlGetText(ctrl, "ahk_id " . hwnd)
            if (txt != "") {
                cleanTxt := RegExReplace(txt, "^(地址:\s*|Address:\s*)", "")
                cleanTxt := Trim(cleanTxt, " `t`r`n")
                if (cleanTxt != "" && InStr(FileExist(cleanTxt), "D"))
                    return cleanTxt
            }
        }
    }
    return ""
}

; ==============================================================================
;           【脚本源码剪贴板复制、快捷方式与常用工具】
; ==============================================================================

CopyScriptToClipboard() {
    targetPath := FindTargetScript()
    if (targetPath == "") {
        SysUtils.ShowTip("❌ 未找到 run_test_Python.bat 或 run_test.bat`n请确认文件存在于项目目录中", -3000)
        return
    }

    SplitPath(targetPath, &fileName)

    fileText := ""
    try {
        fileText := FileRead(targetPath, "UTF-8")
    } catch {
        try {
            fileText := FileRead(targetPath)
        }
    }

    success := SetClipboardFileAndText(targetPath, fileText)

    if success {
        SysUtils.ShowTip("📋 已复制 " . fileName . " 到剪贴板！`n📁 资源管理器中按 Ctrl+V 可直接粘贴文件`n📝 编辑器中按 Ctrl+V 可直接粘贴脚本源码", -3000)
    } else {
        SysUtils.SafeSetClipboard(fileText)
        SysUtils.ShowTip("📋 已复制 " . fileName . " 文本内容到剪贴板！", -2000)
    }
}

FindTargetScript() {
    names := ["run_test_Python.bat", "run_test.bat"]

    quickDirs := [
        A_ScriptDir "\.bat\",
        A_ScriptDir "\",
        A_ScriptDir "\python\",
        A_ScriptDir "\scripts\"
    ]
    for name in names {
        for dir in quickDirs {
            checkPath := dir . name
            if FileExist(checkPath)
                return checkPath
        }
    }

    for name in names {
        Loop Files, A_ScriptDir "\" name, "R" {
            return A_LoopFileFullPath
        }
    }

    Loop Files, A_ScriptDir "\*run_test*.bat", "R" {
        return A_LoopFileFullPath
    }

    for name in names {
        if FileExist(A_Desktop "\" name)
            return A_Desktop "\" name
        if FileExist(A_Desktop "\.bat\" name)
            return A_Desktop "\.bat\" name
    }

    return ""
}

SetClipboardFileAndText(filePath, fileText) {
    if !FileExist(filePath)
        return false

    dropSize := 20 + (StrLen(filePath) + 2) * 2
    hDrop := DllCall("GlobalAlloc", "UInt", 0x0042, "UPtr", dropSize, "Ptr")
    if (hDrop) {
        pDrop := DllCall("GlobalLock", "Ptr", hDrop, "Ptr")
        NumPut("UInt", 20, pDrop, 0)
        NumPut("UInt", 1, pDrop, 16)
        StrPut(filePath, pDrop + 20, "UTF-16")
        DllCall("GlobalUnlock", "Ptr", hDrop)
    }

    hText := 0
    if (fileText != "") {
        textSize := (StrLen(fileText) + 1) * 2
        hText := DllCall("GlobalAlloc", "UInt", 0x0042, "UPtr", textSize, "Ptr")
        if (hText) {
            pText := DllCall("GlobalLock", "Ptr", hText, "Ptr")
            StrPut(fileText, pText, "UTF-16")
            DllCall("GlobalUnlock", "Ptr", hText)
        }
    }

    opened := false
    Loop 10 {
        if DllCall("OpenClipboard", "Ptr", A_ScriptHwnd) {
            opened := true
            break
        }
        Sleep(20)
    }

    if (!opened) {
        if (hDrop)
            DllCall("GlobalFree", "Ptr", hDrop)
        if (hText)
            DllCall("GlobalFree", "Ptr", hText)
        return false
    }

    DllCall("EmptyClipboard")
    if (hDrop)
        DllCall("SetClipboardData", "UInt", 15, "Ptr", hDrop)
    if (hText)
        DllCall("SetClipboardData", "UInt", 13, "Ptr", hText)
    DllCall("CloseClipboard")
    return true
}

RunCreateShortcut() {
    global APP_CreateShortcut
    if !FileExist(APP_CreateShortcut) {
        SysUtils.ShowTip("❌ 未找到脚本文件：`n" . APP_CreateShortcut, -2500)
        return
    }

    SplitPath(APP_CreateShortcut,, &workDir)
    pyExe := ResolvePythonExe(workDir)

    targetPath := GetActiveExplorerPath()
    paramArg := (targetPath != "") ? (' "' targetPath '"') : ""

    try {
        Run('cmd.exe /c start "Shortcut Creator" "' pyExe '" "' APP_CreateShortcut '"' paramArg, workDir)
        if (targetPath != "") {
            isDir := InStr(FileExist(targetPath), "D")
            SysUtils.ShowTip((isDir ? "📁 已锁定目录：" : "📄 已锁定文件：") . "`n" . targetPath, -2000)
        } else {
            SysUtils.ShowTip("🚀 已启动快捷方式生成器", -1500)
        }
    } catch as err {
        SysUtils.ShowTip("❌ 启动失败：" . err.Message, -2500)
    }
}

GetActiveExplorerPath() {
    explorerHwnd := WinActive("ahk_class CabinetWClass")
    if (!explorerHwnd)
        return ""

    try {
        shell := ComObject("Shell.Application")
        for win in shell.Windows {
            if (win.HWND == explorerHwnd) {
                sel := win.Document.SelectedItems()
                if (sel.Count > 0) {
                    for item in sel {
                        return item.Path
                    }
                }
                return win.Document.Folder.Self.Path
            }
        }
    }
    return ""
}

OpenPowerShellSmart() {
    global APP_PowerShell
    targetDir := GetBestExplorerPath()
    cleanTarget := RTrim(targetDir, "\")

    if InStr(APP_PowerShell, "wt.exe") {
        Run('"' APP_PowerShell '" -d "' cleanTarget '"')
    } else {
        Run('"' APP_PowerShell '"', cleanTarget)
    }
}

OpenDesktopFolderTop() {
    desktopPath := A_Desktop

    existingWins := Map()
    try {
        for hwnd in WinGetList("ahk_class CabinetWClass") {
            existingWins[hwnd] := true
        }
    }

    Run('explorer.exe /n, "' . desktopPath . '"')

    newHwnd := 0
    startTime := A_TickCount
    while (A_TickCount - startTime < 3000) {
        try {
            for hwnd in WinGetList("ahk_class CabinetWClass") {
                if !existingWins.Has(hwnd) {
                    newHwnd := hwnd
                    break 2
                }
            }
        }
        Sleep(50)
    }

    if (newHwnd && WinExist("ahk_id " . newHwnd)) {
        SysUtils.BringToTop(newHwnd)
        WindowTileManager.ScheduleAutoTile(newHwnd, 40)
    } else {
        if WinExist("ahk_class CabinetWClass") {
            WinActivate("ahk_class CabinetWClass")
        }
    }
}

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

OpenVoiceRecorder() {
    global APP_VoiceRecorder
    if (APP_VoiceRecorder != "" && FileExist(APP_VoiceRecorder)) {
        try {
            Run('"' APP_VoiceRecorder '"')
            return
        }
    }
    try {
        Run("explorer.exe shell:AppsFolder\Microsoft.WindowsSoundRecorder_8wekyb3d8bbwe!App")
    } catch as err {
        SysUtils.ShowTip("无法启动录音机：" . err.Message)
    }
}

AutoSaveNotepad() {
    if (!WinActive("ahk_exe Notepad.exe") || (A_TimeIdleKeyboard < 2000)) {
        return
    }
    if (GetKeyState("Ctrl") || GetKeyState("Shift") || GetKeyState("Alt")) {
        return
    }
    title := WinGetTitle("A")
    if (InStr(title, "•") || InStr(title, "*")) {
        try {
            PostMessage(0x0111, 3, 0, , "ahk_exe Notepad.exe")
        } catch {
            SendKeyDelay := A_KeyDelay
            SetKeyDelay(10, 10)
            ControlSend("{Ctrl down}s{Ctrl up}", , "ahk_exe Notepad.exe")
            SetKeyDelay(SendKeyDelay)
        }
        SysUtils.ShowTip("已自动保存")
    }
}

; ==============================================================================
;           【VS Code 智能唤起联动 (最近资源管理器目录 / 桌面回退)】
; ==============================================================================

OpenExplorerInVSCode() {
    global APP_VSCode
    targetDir := GetBestExplorerPath()
    cleanTarget := RTrim(targetDir, "\")

    vscodeExe := (IsSet(APP_VSCode) && APP_VSCode != "") ? APP_VSCode : "code"

    try {
        Run('"' vscodeExe '" "' cleanTarget '"')
        isDesktop := (cleanTarget == RTrim(A_Desktop, "\"))
        tipMsg := isDesktop ? "💻 已在 VS Code 打开【桌面】" : ("💻 已在 VS Code 打开目录：`n" . cleanTarget)
        SysUtils.ShowTip(tipMsg, -2000)
    } catch {
        try {
            Run('cmd.exe /c code "' cleanTarget '"', , "Hide")
            SysUtils.ShowTip("💻 正在启动 VS Code...", -1500)
        } catch as err {
            SysUtils.ShowTip("❌ 启动 VS Code 失败：" . err.Message, -2500)
        }
    }
}

; ==============================================================================
;           【CopyQ 剪贴板历史管理器快速唤起】
; ==============================================================================

TriggerCopyQ(*) {
    global APP_CopyQ
    RadialCluster.HideAll()

    if !FileExist(APP_CopyQ) {
        SysUtils.ShowTip("❌ 未找到 CopyQ 程序：`n" . APP_CopyQ, -2500)
        return
    }

    if hwnd := WinExist("ahk_exe copyq.exe") {
        SysUtils.BringToTop(hwnd)
        return
    }

    SplitPath(APP_CopyQ,, &workDir)
    try {
        Run('"' APP_CopyQ '" show', workDir)
        if WinWait("ahk_exe copyq.exe", , 3) {
            Sleep(50)
            SysUtils.BringToTop(WinExist("ahk_exe copyq.exe"))
        }
    } catch as err {
        SysUtils.ShowTip("❌ 启动 CopyQ 失败：" . err.Message, -2500)
    }
}

; ==============================================================================
;           【微信输入法快速启动】
; ==============================================================================

TriggerWeType(*) {
    global APP_WeType
    RadialCluster.HideAll()

    if !FileExist(APP_WeType) {
        SysUtils.ShowTip("❌ 未找到微信输入法快捷方式：`n" . APP_WeType, -2500)
        return
    }

    try {
        Run('"' APP_WeType '"')
        SysUtils.ShowTip("⌨️ 正在打开微信输入法...", -1500)
    } catch as err {
        SysUtils.ShowTip("❌ 启动微信输入法失败：" . err.Message, -2500)
    }
}

; ==============================================================================
;           【微信快速打开 (Ctrl+Alt+W)】
; ==============================================================================

TriggerWeChat(*) {
    RadialCluster.HideAll()
    SendEvent("^!w")
}

; ==============================================================================
;           【当前激活窗口极速 Ctrl+F 剪贴板内容查询 (find.png)】
; ==============================================================================

IsValidFindTargetWindow(hwnd, myPID := 0) {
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

    cls := ""
    try cls := WinGetClass("ahk_id " . hwnd)
    static shellClasses := Map(
        "Progman", true,
        "WorkerW", true,
        "Shell_TrayWnd", true,
        "Shell_SecondaryTrayWnd", true,
        "Windows.UI.Core.CoreWindow", true,
        "XamlExplorerHostIslandWindow", true,
        "NotifyIconOverflowWindow", true,
        "MultitaskingViewFrame", true,
        "ForegroundStaging", true
    )
    if (cls == "" || shellClasses.Has(cls))
        return false

    return true
}

ResolveFindTargetWindow() {
    global g_LastActiveTargetWin
    myPID := ProcessExist()

    ; 1. 优先锁定当前激活窗口（自动穿透子控件至顶层主窗口）
    actHwnd := WinActive("A")
    if (actHwnd) {
        rootHwnd := DllCall("User32\GetAncestor", "Ptr", actHwnd, "UInt", 2, "Ptr")
        candHwnd := (rootHwnd && WinExist("ahk_id " . rootHwnd)) ? rootHwnd : actHwnd
        if IsValidFindTargetWindow(candHwnd, myPID)
            return candHwnd
    }

    ; 2. 失焦或从托盘呼出时，回退至最近划词/活动目标窗口
    if (IsSet(g_LastActiveTargetWin) && g_LastActiveTargetWin) {
        rootLast := DllCall("User32\GetAncestor", "Ptr", g_LastActiveTargetWin, "UInt", 2, "Ptr")
        candLast := (rootLast && WinExist("ahk_id " . rootLast)) ? rootLast : g_LastActiveTargetWin
        if IsValidFindTargetWindow(candLast, myPID)
            return candLast
    }

    ; 3. 兜底检测鼠标指针所在窗口
    oldCoord := A_CoordModeMouse
    CoordMode("Mouse", "Screen")
    MouseGetPos(,, &hoverHwnd)
    CoordMode("Mouse", oldCoord)

    if (hoverHwnd) {
        rootHover := DllCall("User32\GetAncestor", "Ptr", hoverHwnd, "UInt", 2, "Ptr")
        candHover := (rootHover && WinExist("ahk_id " . rootHover)) ? rootHover : hoverHwnd
        if IsValidFindTargetWindow(candHover, myPID)
            return candHover
    }

    return 0
}

ExtractFindQueryText(&isImageOnly := false) {
    global g_LastCopiedText
    isImageOnly := false

    ; 1. 若剪贴板为资源管理器复制的文件 (CF_HDROP: 15)，提取首个有效文件名作为搜索词
    if DllCall("IsClipboardFormatAvailable", "UInt", 15) {
        rawPaths := SysUtils.SafeGetClipboard()
        if (rawPaths != "") {
            lines := StrSplit(rawPaths, "`n", "`r")
            for line in lines {
                cleanPath := Trim(line, ' "`t')
                if (cleanPath != "" && FileExist(cleanPath)) {
                    SplitPath(cleanPath, &outFileName)
                    if (outFileName != "")
                        return outFileName
                }
            }
        }
    }

    ; 2. 读取当前剪贴板纯文本
    rawClip := SysUtils.SafeGetClipboard()
    trimmed := Trim(rawClip, " `t`r`n")

    if (trimmed == "") {
        ; 检测是否为纯位图图像 (CF_BITMAP: 2, CF_DIB: 8, CF_DIBV5: 17)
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

    ; 3. 多行与连续空白收敛为单空格，并限制最大长度防止撑爆单行搜索框
    queryText := RegExReplace(trimmed, "[\r\n\t]+", " ")
    queryText := RegExReplace(queryText, "\s{2,}", " ")
    queryText := Trim(queryText, " ")

    if (StrLen(queryText) > 200)
        queryText := SubStr(queryText, 1, 200)

    return queryText
}

; --- 左键点击 find.png：在目标窗口触发 Ctrl+F 并自动填入剪贴板查询词 ---
TriggerFindAction(*) {
    RadialCluster.HideAll()

    isImageOnly := false
    queryText := ExtractFindQueryText(&isImageOnly)
    if (queryText == "") {
        SysUtils.ShowTip(isImageOnly ? "⚠️ 当前剪贴板为图片，无可用查找文本" : "⚠️ 剪贴板中无有效查询文本", 1500)
        return
    }

    targetHwnd := ResolveFindTargetWindow()
    if (targetHwnd) {
        SysUtils.BringToTop(targetHwnd)
        WinWaitActive("ahk_id " . targetHwnd, , 0.45)
        Sleep(25)
    }

    rawClip := SysUtils.SafeGetClipboard()
    needRestoreClip := false
    oldClip := ""
    if (rawClip !== queryText) {
        oldClip := SysUtils.SafeGetClipboardAll()
        ClipboardWatcher.SuppressAutoImage(1200)
        if SysUtils.SafeSetClipboard(queryText) {
            needRestoreClip := true
        }
    }

    try {
        SendEvent("{Blind}{Ctrl Up}{Shift Up}{Alt Up}{LWin Up}{RWin Up}")
        Sleep(20)
        SendEvent("^f")
        Sleep(120)
        SendEvent("^a")
        Sleep(25)
        SendEvent("^v")
        Sleep(45)

        preview := (StrLen(queryText) > 24) ? (SubStr(queryText, 1, 24) . "…") : queryText
        SysUtils.ShowTip("🔍 已查找：" . preview, 1200)
    } finally {
        if (needRestoreClip && IsObject(oldClip)) {
            ClipboardWatcher.SuppressAutoImage(1200)
            SysUtils.SafeSetClipboard(oldClip)
        }
    }
}

; --- 右键点击 find.png：在当前激活窗口发送 F3 跳转到下一个匹配项 ---
TriggerFindNextAction(*) {
    RadialCluster.HideAll()

    targetHwnd := ResolveFindTargetWindow()
    if (targetHwnd) {
        SysUtils.BringToTop(targetHwnd)
        WinWaitActive("ahk_id " . targetHwnd, , 0.45)
        Sleep(20)
    }

    SendEvent("{Blind}{Ctrl Up}{Shift Up}{Alt Up}{LWin Up}{RWin Up}")
    Sleep(15)
    SendEvent("{F3}")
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