#Requires AutoHotkey v2.0
; ==============================================================================
; 文件: Z-Modules\WindowTileManager\WtmWinUtil.ahk
; 说明: Win32 窗口校验、单次新窗分类、显示器归属判定、DWM 边框补偿、状态切换兜底与无响应防护安全置顶
; ==============================================================================

class WtmWinUtil {
    static myPID := 0

    static SYSTEM_CLASSES := Map(
        "Progman", true,
        "WorkerW", true,
        "Shell_TrayWnd", true,
        "Shell_SecondaryTrayWnd", true,
        "Windows.UI.Core.CoreWindow", true,
        "XamlExplorerHostIslandWindow", true,
        "TPd6k3yfK9GC8Xa2gUWQYDbrJDfVrQmjhWd", true,
        "MultitaskingViewFrame", true,
        "ForegroundStaging", true,
        "Shell_InputSwitchTopLevelWindow", true,
        "NotifyIconOverflowWindow", true,
        "TaskListThumbnailWnd", true
    )

    static IGNORE_PROCS := Map(
        "snipaste.exe", true,
        "pixpin.exe", true,
        "snippingtool.exe", true,
        "snippingtoolapp.exe", true,
        "powertoys.exe", true,
        "inkscape.exe", true,
        "stm32cubeide.exe", true,
        "stm32cubemx.exe", true,
        "stm32cubeprogrammer.exe", true,
        "stm32cubeprg.exe", true,
        "stlink-server.exe", true,
        "uv4.exe", true,
        "jlink.exe", true,
        "jlinkguiserver.exe", true,
        "jlinkarm.exe", true,
        "lceda-pro.exe", true,
        "lceda.exe", true,
        "easyeda-pro.exe", true,
        "easyeda.exe", true,
        "kicad.exe", true,
        "pcbnew.exe", true,
        "eeschema.exe", true,
        "altium.exe", true,
        "x2.exe", true,
        "pads.exe", true,
        "allegro.exe", true,
        "orcad.exe", true,
        "proteus.exe", true,
        ; "xournalpp.exe", true,          ; 已移除忽略，启用新开窗口自动槽位吸附
        ; "xournalpp-wrapper.exe", true,  ; 已移除忽略，启用新开窗口自动槽位吸附
        "wacom_tabletuser.exe", true,
        "wacomcenter.exe", true,
        "wacom_desktopcenter.exe", true,
        "wintab.exe", true,
        "wps.exe", true,
        "et.exe", true,
        "wpp.exe", true,
        "promecefpluginhost.exe", true,
        "baidunetdisk.exe", true,
        "baidunetdiskhost.exe", true,
        "baidunetdiskunite.exe", true,
        "wetype_server.exe", true,
        "wetype_update.exe", true
    )

    static GetMyPID() => (this.myPID ? this.myPID : (this.myPID := ProcessExist()))

    static IsValidWindowForEvacuate(hwnd) {
        if !hwnd || !WinExist("ahk_id " . hwnd)
            return false

        myPID := this.GetMyPID()
        try {
            if (WinGetPID("ahk_id " . hwnd) == myPID)
                return false
        } catch {
            return false
        }

        cls := ""
        try cls := WinGetClass("ahk_id " . hwnd)
        catch
            return false
        if (this.SYSTEM_CLASSES.Has(cls) || InStr(cls, "Popup"))
            return false

        title := ""
        try title := WinGetTitle("ahk_id " . hwnd)
        catch
            return false
        return (title != "")
    }

    static IsPermanentlyIgnoredWindow(hwnd) {
        if (!hwnd || !DllCall("User32\IsWindow", "Ptr", hwnd))
            return true

        myPID := this.GetMyPID()
        try {
            if (WinGetPID("ahk_id " . hwnd) == myPID)
                return true
        } catch {
            return true
        }

        cls := ""
        try cls := WinGetClass("ahk_id " . hwnd)
        if (cls != "" && (this.SYSTEM_CLASSES.Has(cls) || cls == "#32770" || InStr(cls, "Popup")))
            return true

        procName := ""
        try procName := StrLower(WinGetProcessName("ahk_id " . hwnd))
        return (procName != "" && this.IGNORE_PROCS.Has(procName))
    }

    ; --- 单次分类判定新窗口状态: "dead" | "ignore" | "hidden" | "cloaked" | "pending" | "valid" ---
    static ClassifyNewWindow(hwnd, myPID := 0) {
        if (!hwnd || !DllCall("User32\IsWindow", "Ptr", hwnd))
            return "dead"

        if (!myPID)
            myPID := this.GetMyPID()

        try {
            if (WinGetPID("ahk_id " . hwnd) == myPID)
                return "ignore"
        } catch {
            return "dead"
        }

        if !DllCall("User32\IsWindowVisible", "Ptr", hwnd)
            return "hidden"

        cloaked := 0
        DllCall("dwmapi\DwmGetWindowAttribute", "Ptr", hwnd, "UInt", 14, "UInt*", &cloaked, "UInt", 4)
        if (cloaked != 0)
            return "cloaked"

        cls := ""
        try cls := WinGetClass("ahk_id " . hwnd)
        catch
            return "dead"
        if (cls != "" && (this.SYSTEM_CLASSES.Has(cls) || cls == "#32770" || InStr(cls, "Popup")))
            return "ignore"

        procName := ""
        try procName := StrLower(WinGetProcessName("ahk_id " . hwnd))
        catch
            return "dead"
        if (procName != "" && this.IGNORE_PROCS.Has(procName))
            return "ignore"

        exStyle := 0
        try exStyle := WinGetExStyle("ahk_id " . hwnd)
        catch
            return "dead"
        if ((exStyle & 0x00000080) && !(exStyle & 0x00040000))
            return "pending"

        owner := DllCall("User32\GetWindow", "Ptr", hwnd, "UInt", 4, "Ptr")
        if (owner != 0 && DllCall("User32\IsWindowVisible", "Ptr", owner))
            return "pending"

        style := 0
        try style := WinGetStyle("ahk_id " . hwnd)
        catch
            return "dead"
        if !(style & 0x00010000) || !(style & 0x00040000)
            return "pending"

        title := ""
        try title := WinGetTitle("ahk_id " . hwnd)
        catch
            return "dead"
        if (title == "")
            return "pending"

        return "valid"
    }

    static IsValidNewWindow(hwnd) {
        return (this.ClassifyNewWindow(hwnd) == "valid")
    }

    static GetCurrentMouseMonitor() {
        oldCoord := A_CoordModeMouse
        CoordMode("Mouse", "Screen")
        MouseGetPos(&mX, &mY)
        CoordMode("Mouse", oldCoord)

        monCount := MonitorGetCount()
        Loop monCount {
            wL := 0, wT := 0, wR := 0, wB := 0
            MonitorGetWorkArea(A_Index, &wL, &wT, &wR, &wB)
            if (mX >= wL && mX < wR && mY >= wT && mY < wB)
                return A_Index
        }

        ; 回退：兼容鼠标停留在副屏任务栏边缘的场景
        Loop monCount {
            mL := 0, mT := 0, mR := 0, mB := 0
            MonitorGet(A_Index, &mL, &mT, &mR, &mB)
            if (mX >= mL && mX < mR && mY >= mT && mY < mB)
                return A_Index
        }
        return MonitorGetPrimary()
    }

    static GetWindowMonitor(hwnd) {
        if !hwnd || !WinExist("ahk_id " . hwnd)
            return this.GetCurrentMouseMonitor()

        wx := 0, wy := 0, ww := 0, wh := 0
        minMax := 0
        try minMax := WinGetMinMax("ahk_id " . hwnd)
        catch
            return this.GetCurrentMouseMonitor()

        if (minMax == -1) {
            wp := Buffer(44, 0)
            NumPut("UInt", 44, wp, 0)
            if DllCall("User32\GetWindowPlacement", "Ptr", hwnd, "Ptr", wp) {
                rcL := NumGet(wp, 28, "Int")
                rcT := NumGet(wp, 32, "Int")
                rcR := NumGet(wp, 36, "Int")
                rcB := NumGet(wp, 40, "Int")
                wx := rcL, wy := rcT, ww := rcR - rcL, wh := rcB - rcT
            }
        } else {
            try WinGetPos(&wx, &wy, &ww, &wh, "ahk_id " . hwnd)
        }

        if (ww > 0 && wh > 0 && wx > -10000 && wy > -10000) {
            midX := wx + (ww // 2)
            midY := wy + (wh // 2)
            monCount := MonitorGetCount()

            Loop monCount {
                wL := 0, wT := 0, wR := 0, wB := 0
                MonitorGetWorkArea(A_Index, &wL, &wT, &wR, &wB)
                if (midX >= wL && midX < wR && midY >= wT && midY < wB)
                    return A_Index
            }

            ; 回退：兼容中心点落在任务栏区域的窗口
            Loop monCount {
                mL := 0, mT := 0, mR := 0, mB := 0
                MonitorGet(A_Index, &mL, &mT, &mR, &mB)
                if (midX >= mL && midX < mR && midY >= mT && midY < mB)
                    return A_Index
            }
        }
        return this.GetCurrentMouseMonitor()
    }

    static GetCandidateWindows(targetMon) {
        mL := 0, mT := 0, mR := 0, mB := 0
        MonitorGet(targetMon, &mL, &mT, &mR, &mB)
        candidates := []
        myPID := this.GetMyPID()

        for hwnd in WinGetList() {
            if !WinExist("ahk_id " . hwnd)
                continue

            try {
                if (WinGetPID(hwnd) == myPID)
                    continue
            } catch {
                continue
            }

            cls := ""
            try cls := WinGetClass(hwnd)
            catch
                continue
            if (this.SYSTEM_CLASSES.Has(cls) || InStr(cls, "Popup"))
                continue

            title := ""
            try title := WinGetTitle(hwnd)
            catch
                continue
            if (title == "")
                continue

            exStyle := 0
            try exStyle := WinGetExStyle(hwnd)
            catch
                continue
            if ((exStyle & 0x00000080) && !(exStyle & 0x00040000))
                continue

            owner := DllCall("User32\GetWindow", "Ptr", hwnd, "UInt", 4, "Ptr")
            if (owner != 0 && DllCall("User32\IsWindowVisible", "Ptr", owner))
                continue

            if !DllCall("User32\IsWindowVisible", "Ptr", hwnd)
                continue

            cloaked := 0
            DllCall("dwmapi\DwmGetWindowAttribute", "Ptr", hwnd, "UInt", 14, "UInt*", &cloaked, "UInt", 4)
            if (cloaked != 0)
                continue

            if !this.IsWindowBelongToMonitor(hwnd, mL, mT, mR, mB)
                continue

            candidates.Push(hwnd)
        }
        return candidates
    }

    static IsWindowBelongToMonitor(hwnd, mL, mT, mR, mB) {
        minMax := 0
        try minMax := WinGetMinMax(hwnd)
        catch
            return false

        if (minMax == -1) {
            wp := Buffer(44, 0)
            NumPut("UInt", 44, wp, 0)
            if DllCall("User32\GetWindowPlacement", "Ptr", hwnd, "Ptr", wp) {
                rcL := NumGet(wp, 28, "Int")
                rcT := NumGet(wp, 32, "Int")
                rcR := NumGet(wp, 36, "Int")
                rcB := NumGet(wp, 40, "Int")

                if ((rcR - rcL) < 60 || (rcB - rcT) < 60)
                    return false

                midX := (rcL + rcR) // 2
                midY := (rcT + rcB) // 2
                return (midX >= mL && midX < mR && midY >= mT && midY < mB)
            }
            return false
        }

        try {
            wx := 0, wy := 0, ww := 0, wh := 0
            WinGetPos(&wx, &wy, &ww, &wh, "ahk_id " . hwnd)
            if (ww < 60 || wh < 60 || wx <= -10000 || wy <= -10000)
                return false

            midX := wx + (ww // 2)
            midY := wy + (wh // 2)
            return (midX >= mL && midX < mR && midY >= mT && midY < mB)
        }
        return false
    }

    static GetWindowNormalRect(hwnd, &ww, &wh, &isMaximized, &wx := 0, &wy := 0) {
        wx := 0, wy := 0, ww := 0, wh := 0, isMaximized := false

        minMax := 0
        try minMax := WinGetMinMax("ahk_id " . hwnd)
        catch
            return false

        if (minMax == 1) {
            isMaximized := true
            return true
        }

        if (minMax == -1) {
            wp := Buffer(44, 0)
            NumPut("UInt", 44, wp, 0)
            if DllCall("User32\GetWindowPlacement", "Ptr", hwnd, "Ptr", wp) {
                flags := NumGet(wp, 4, "UInt")
                if (flags & 0x0002) {
                    isMaximized := true
                    return true
                }
                rcL := NumGet(wp, 28, "Int")
                rcT := NumGet(wp, 32, "Int")
                rcR := NumGet(wp, 36, "Int")
                rcB := NumGet(wp, 40, "Int")
                wx := rcL, wy := rcT
                ww := rcR - rcL
                wh := rcB - rcT
                if (ww > 60 && wh > 60)
                    return true
            }
            return false
        }

        try {
            WinGetPos(&wx, &wy, &ww, &wh, "ahk_id " . hwnd)
            return (ww > 60 && wh > 60)
        }
        return false
    }

    ; --- 判断窗口是否处于最大化或占满屏幕 (如 F11 全屏) 状态 ---
    static IsWindowCoveringScreen(hwnd, workW, workH) {
        if !hwnd || !WinExist("ahk_id " . hwnd)
            return false

        minMax := 0
        try minMax := WinGetMinMax("ahk_id " . hwnd)
        catch
            return false

        if (minMax == 1)
            return true
        if (minMax == -1)
            return false

        ww := 0, wh := 0
        try WinGetPos(,, &ww, &wh, "ahk_id " . hwnd)
        return (ww >= workW * 0.85 && wh >= workH * 0.85)
    }

    static GetDwmFrameCompensation(hwnd) {
        comp := { left: 0, top: 0, right: 0, bottom: 0 }
        rectBuf := Buffer(16, 0)
        if (DllCall("dwmapi\DwmGetWindowAttribute", "Ptr", hwnd, "UInt", 9, "Ptr", rectBuf, "UInt", 16) == 0) {
            fL := NumGet(rectBuf, 0, "Int")
            fT := NumGet(rectBuf, 4, "Int")
            fR := NumGet(rectBuf, 8, "Int")
            fB := NumGet(rectBuf, 12, "Int")

            try {
                wx := 0, wy := 0, ww := 0, wh := 0
                WinGetPos(&wx, &wy, &ww, &wh, "ahk_id " . hwnd)
                ; 兼容主屏左侧/上方的负坐标副屏 (仅过滤最小化幽灵坐标 -32000)
                if (wx > -10000 && wy > -10000 && ww > 50 && wh > 50) {
                    comp.left   := Max(0, Min(25, fL - wx))
                    comp.top    := Max(0, Min(25, fT - wy))
                    comp.right  := Max(0, Min(25, (wx + ww) - fR))
                    comp.bottom := Max(0, Min(25, (wy + wh) - fB))
                }
            }
        }
        return comp
    }

    static ApplySlotToWindow(hwnd, targetSlot) {
        if (!hwnd || !DllCall("User32\IsWindow", "Ptr", hwnd))
            return false

        comp := this.GetDwmFrameCompensation(hwnd)
        finalX := targetSlot.x - comp.left
        finalY := targetSlot.y - comp.top
        finalW := targetSlot.w + comp.left + comp.right
        finalH := targetSlot.h + comp.top + comp.bottom

        try {
            WinMove(finalX, finalY, finalW, finalH, "ahk_id " . hwnd)
            return true
        } catch {
            return false
        }
    }

    ; --- 确保窗口恢复为普通非最小化/非最大化状态 (两轮重试兼容 -1 -> 1 -> 0) ---
    static EnsureNormal(hwnd, waitMs := 25) {
        if (!hwnd || !WinExist("ahk_id " . hwnd))
            return false

        minMax := 0
        try minMax := WinGetMinMax("ahk_id " . hwnd)
        catch
            return false
        if (minMax == 0)
            return true

        Loop 2 {
            try WinRestore("ahk_id " . hwnd)
            if (waitMs > 0)
                Sleep(waitMs)
            if (!WinExist("ahk_id " . hwnd))
                return false
            try minMax := WinGetMinMax("ahk_id " . hwnd)
            catch
                return false
            if (minMax == 0)
                return true

            DllCall("User32\ShowWindow", "Ptr", hwnd, "Int", 9) ; SW_RESTORE 兜底
            Sleep(20)
            try minMax := WinGetMinMax("ahk_id " . hwnd)
            catch
                return false
            if (minMax == 0)
                return true
        }
        return false
    }

    ; --- 确保窗口最大化 (附带 SW_MAXIMIZE 兜底) ---
    static EnsureMaximized(hwnd, waitMs := 25) {
        if (!hwnd || !WinExist("ahk_id " . hwnd))
            return false
        try {
            if (WinGetMinMax("ahk_id " . hwnd) != 1) {
                WinMaximize("ahk_id " . hwnd)
                if (waitMs > 0)
                    Sleep(waitMs)
                if (WinExist("ahk_id " . hwnd) && WinGetMinMax("ahk_id " . hwnd) != 1)
                    DllCall("User32\ShowWindow", "Ptr", hwnd, "Int", 3) ; SW_MAXIMIZE 兜底
            }
            return (WinExist("ahk_id " . hwnd) && WinGetMinMax("ahk_id " . hwnd) == 1)
        } catch {
            return false
        }
    }

    ; --- 安全前置激活窗口，仅恢复最小化窗口，不误伤最大化状态，并规避无响应窗口跨线程连坐 ---
    static BringToTop(hwnd) {
        if !hwnd || !WinExist("ahk_id " . hwnd)
            return

        if SysUtils.IsWindowHung(hwnd) {
            ; 目标窗口无响应时禁止 AttachThreadInput，改用异步置顶防止拖死 AHK 主线程
            DllCall("User32\SetWindowPos", "Ptr", hwnd, "Ptr", 0, "Int", 0, "Int", 0, "Int", 0, "Int", 0, "UInt", 0x4043)
            return
        }

        minMax := 0
        try minMax := WinGetMinMax("ahk_id " . hwnd)
        catch
            return

        if (minMax == -1) {
            try WinRestore("ahk_id " . hwnd)
            Sleep(30)
        }

        curThread := DllCall("Kernel32\GetCurrentThreadId", "UInt")
        fgHwnd := DllCall("User32\GetForegroundWindow", "Ptr")
        fgHung := (fgHwnd && fgHwnd != hwnd) ? SysUtils.IsWindowHung(fgHwnd) : false
        fgThread := (fgHwnd && !fgHung) ? DllCall("User32\GetWindowThreadProcessId", "Ptr", fgHwnd, "Ptr", 0, "UInt") : 0

        attached := false
        if (fgThread != 0 && fgThread != curThread) {
            attached := DllCall("User32\AttachThreadInput", "UInt", curThread, "UInt", fgThread, "Int", 1) ? true : false
        }

        try {
            DllCall("User32\BringWindowToTop", "Ptr", hwnd)
            DllCall("User32\SetForegroundWindow", "Ptr", hwnd)
            try WinActivate("ahk_id " . hwnd)
        } finally {
            if (attached)
                DllCall("User32\AttachThreadInput", "UInt", curThread, "UInt", fgThread, "Int", 0)
        }
    }
}