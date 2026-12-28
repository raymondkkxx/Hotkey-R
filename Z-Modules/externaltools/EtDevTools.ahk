#Requires AutoHotkey v2.0
; ==============================================================================
; 文件: Z-Modules\externaltools\EtDevTools.ahk
; 说明: 工程模板复制、代码打包、图片表格、空白文件创建、脚本源码剪贴板复制、
;       快捷方式生成器、PowerShell 智能唤起与 VS Code 目录联动
; ==============================================================================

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

OpenPowerShellSmart() {
    global APP_PowerShell
    targetDir := GetBestExplorerPath()
    cleanTarget := RTrim(targetDir, "\")
    isDriveRoot := (StrLen(cleanTarget) == 2 && SubStr(cleanTarget, 2, 1) == ":")

    psExe := (IsSet(APP_PowerShell) && APP_PowerShell != "" && FileExist(APP_PowerShell))
        ? APP_PowerShell
        : (A_WinDir "\System32\WindowsPowerShell\v1.0\powershell.exe")

    try {
        if InStr(psExe, "wt.exe") {
            ; Windows Terminal 命令行参数中，盘符根目录需转义为 "C:\\" 避免 \" 吞掉闭合引号
            wtDirArg := isDriveRoot ? (cleanTarget . "\\") : cleanTarget
            Run('"' psExe '" -d "' wtDirArg '"')
        } else {
            workDir := isDriveRoot ? (cleanTarget . "\") : cleanTarget
            Run('"' psExe '"', workDir)
        }
    } catch as err {
        SysUtils.ShowTip("❌ 启动 PowerShell 失败：" . err.Message, -2500)
    }
}

; 悬浮图标 powershell.png 回调入口 (直接调用底层逻辑，不模拟键盘输入)
TriggerPowerShell(*) {
    RadialCluster.HideAll()
    OpenPowerShellSmart()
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