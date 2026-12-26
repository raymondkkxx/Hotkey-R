#Requires AutoHotkey v2.0
; ==============================================================================
; 文件: Z-Modules\pwa-manager\PwaModeConverter.ahk
; 说明: Chrome 标签页 <-> 独立应用窗口 (--app) 双向互转主流程调度器
; ==============================================================================

class PwaModeConverter {
    static isConverting := false

    ; --- 双向互转主入口 (支持 F2 + c 与悬浮图标 pwa.png 触发) ---
    static ToggleChromeAppMode(fromFloatingIcon := false) {
        if (this.isConverting)
            return

        this.isConverting := true
        try {
            if (fromFloatingIcon) {
                RadialCluster.HideAll()
                Sleep(30)
            } else if GetKeyState("F2", "P") {
                KeyWait("F2", "T0.25")
            }

            ; 1. 定位并校验目标 Chrome 窗口
            origHwnd := PwaWindowGuard.ResolveTargetChromeHwnd(fromFloatingIcon)
            errMsg := ""
            if !PwaWindowGuard.ValidateChromeWindow(&origHwnd, &errMsg) {
                SysUtils.ShowTip(errMsg, 1800)
                return
            }

            ; 2. 判定窗口形态 (标准窗口 vs 应用窗口) 并多通道提取当前页面 URL
            isAppWindow := false
            url := PwaUrlExtractor.DetectModeAndGetUrl(origHwnd, &isAppWindow)
            if !PwaWindowGuard.ValidateTargetUrl(url, &errMsg) {
                SysUtils.ShowTip(errMsg, 2000)
                return
            }

            safeUrl := StrReplace(Trim(url, " `t`r`n"), '"', "%22")

            ; 3. 完整采集原窗口所属显示器、槽位、几何尺寸、最大化与置顶状态
            slotState := PwaSlotTransfer.CaptureWindowSlotState(origHwnd)
            chromeExe := PwaWindowGuard.ResolveChromeExe()

            ; 4. 启动前记录现有全部 Chrome 顶层句柄用于毫秒级差集捕获
            existingWins := PwaWindowGuard.GetAllChromeTopWindows()

            if (isAppWindow) {
                this.ConvertAppToStandard(chromeExe, safeUrl, existingWins, origHwnd, slotState)
            } else {
                this.ConvertStandardToApp(chromeExe, safeUrl, existingWins, origHwnd, slotState)
            }
        } finally {
            this.isConverting := false
        }
    }

    ; --- 方向 A：应用窗口 (--app) -> 反向还原为带标签栏的标准单标签窗口 ---
    static ConvertAppToStandard(chromeExe, safeUrl, existingWins, origHwnd, slotState) {
        try {
            Run('"' . chromeExe . '" --new-window "' . safeUrl . '"')
        } catch as err {
            SysUtils.ShowTip("❌ 启动 Chrome 标准窗口失败：" . err.Message, 2200)
            return
        }

        newHwnd := PwaSlotTransfer.WaitAndClaimNewChromeWindow(existingWins, origHwnd, 6000)
        if (!newHwnd) {
            SysUtils.ShowTip("⚠️ 等待新标准窗口超时", 1800)
            return
        }

        ; 继承原槽位并无缝剥离关闭原应用窗口
        PwaSlotTransfer.ApplyInheritedSlotState(newHwnd, origHwnd, slotState, true)
        if WinExist("ahk_id " . origHwnd) {
            try WinClose("ahk_id " . origHwnd)
        }

        SetTimer(() => PwaSlotTransfer.ReassertInheritedSlotState(newHwnd, slotState), -220)
        SysUtils.ShowTip("🌐 已还原为带标签栏的标准窗口", 1600)
    }

    ; --- 方向 B：标准窗口当前标签页 -> 剥离原标签并在原槽位转为独立应用窗口 ---
    static ConvertStandardToApp(chromeExe, safeUrl, existingWins, origHwnd, slotState) {
        if (WinActive("A") != origHwnd) {
            SysUtils.BringToTop(origHwnd)
            WinWaitActive("ahk_id " . origHwnd, , 0.6)
            Sleep(30)
        }

        ; 剥离原标签页（多标签时仅关当前标签，单标签时原窗口自动关闭）
        SendEvent("{Blind}{Ctrl Up}{Shift Up}{Alt Up}{LWin Up}{RWin Up}")
        Sleep(15)
        SendEvent("{Ctrl Down}w{Ctrl Up}")
        Sleep(45)

        try {
            Run('"' . chromeExe . '" --new-window --app="' . safeUrl . '"')
        } catch as err {
            SysUtils.ShowTip("❌ 启动 Chrome 应用窗口失败：" . err.Message, 2200)
            return
        }

        newHwnd := PwaSlotTransfer.WaitAndClaimNewChromeWindow(existingWins, origHwnd, 6000)
        if (!newHwnd) {
            SysUtils.ShowTip("⚠️ 等待新应用窗口超时", 1800)
            return
        }

        ; 继承原窗口的槽位/尺寸/最大化/置顶状态
        PwaSlotTransfer.ApplyInheritedSlotState(newHwnd, origHwnd, slotState, false)

        SetTimer(() => PwaSlotTransfer.ReassertInheritedSlotState(newHwnd, slotState), -220)
        SysUtils.ShowTip("📱 已转换为独立应用窗口", 1600)
    }
}