#Requires AutoHotkey v2.0
; ==============================================================================
; 文件: Z-Modules\externaltools\EtAppLaunchers.ahk
; 说明: 桌面文件夹/指定项目置顶打开、录音机、记事本自动保存、CopyQ、微信输入法与微信快速唤起
; ==============================================================================

OpenDesktopFolderTop() {
    OpenFolderWindowTop(A_Desktop)
}

OpenDesktopItemTop(itemName) {
    cleanName := Trim(String(itemName), " `t`r`n\/")
    if (cleanName == "")
        return

    desktopRoot := RTrim(A_Desktop, "\")
    targetPath  := desktopRoot "\" cleanName

    ; 1. 优先作为桌面文件夹打开（沿用 #e 的置顶与自动分屏逻辑）
    if DirExist(targetPath) {
        OpenFolderWindowTop(targetPath, cleanName)
        return
    }

    ; 2. 若桌面上是同名文件（无后缀或已带后缀），直接调起
    exactAttr := FileExist(targetPath)
    if (exactAttr != "" && !InStr(exactAttr, "D")) {
        SysUtils.SmartRun(targetPath)
        return
    }

    ; 3. 兜底匹配桌面上的同名快捷方式 (.lnk) 或其它常规文件
    lnkPath := targetPath ".lnk"
    if FileExist(lnkPath) {
        try {
            Run('"' lnkPath '"')
        } catch as err {
            SysUtils.ShowTip("❌ 打开快捷方式失败：" . err.Message, -2200)
        }
        return
    }

    matchedFile := ""
    Loop Files, targetPath ".*", "F" {
        if (A_LoopFileAttrib ~= "[HS]")
            continue
        matchedFile := A_LoopFileFullPath
        break
    }
    if (matchedFile != "") {
        SysUtils.SmartRun(matchedFile)
        return
    }

    SysUtils.ShowTip("⚠️ 桌面上未找到：" . cleanName . "`n(" . targetPath . ")", -2200)
}

OpenFolderWindowTop(folderPath, displayName := "") {
    if !DirExist(folderPath) {
        label := (displayName != "") ? displayName : folderPath
        SysUtils.ShowTip("⚠️ 文件夹不存在：" . label . "`n" . folderPath, -2200)
        return
    }

    existingWins := Map()
    try {
        for hwnd in WinGetList("ahk_class CabinetWClass") {
            existingWins[hwnd] := true
        }
    }

    try {
        Run('explorer.exe /n, "' . folderPath . '"')
    } catch as err {
        SysUtils.ShowTip("❌ 打开文件夹失败：" . err.Message, -2200)
        return
    }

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