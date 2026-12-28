#Requires AutoHotkey v2.0
; ==============================================================================
; 文件: Z-Lib\SysUtils.ahk
; 说明: 系统级辅助工具集合 (DPI感测、安全锚点、防死锁剪贴板、无响应防护置顶、输入法切换、非阻塞通知服务与可靠 Python 寻址)
; ==============================================================================

class SysUtils {
    static fallbackToastGui     := ""
    static nextTipOverride      := ""
    static lastServerLaunchTick := 0
    static lastToastFailTick    := 0
    static hideFallbackTimerFn  := ""
    static hideToolTipTimerFn   := ""
    static ensureServerTimerFn  := ""
    static cachedSystemPyw      := ""
    static cachedSystemPy       := ""
    static lastPywProbeTick     := 0
    static lastPyProbeTick      := 0
    static serverLaunchCooldown := 30000
    static toastFailCooldown    := 15000

    ; --- 设定下一次 ShowTip 的单次覆写参数 (用于短时状态提示与跟随鼠标展示) ---
    static SetNextTipOverride(durationMs, followMouse := true, validWindowMs := 1500) {
        this.nextTipOverride := {
            duration: durationMs,
            followMouse: followMouse,
            expireTick: A_TickCount + validWindowMs
        }
    }

    ; --- 剪贴板安全操作，彻底规避争用报错 ---
    static SafeGetClipboard(maxAttempts := 6, delayMs := 35) {
        Loop maxAttempts {
            try {
                return A_Clipboard
            } catch {
                Sleep(delayMs)
            }
        }
        return ""
    }

    static SafeSetClipboard(val, maxAttempts := 6, delayMs := 35) {
        Loop maxAttempts {
            try {
                A_Clipboard := val
                return true
            } catch {
                Sleep(delayMs)
            }
        }
        return false
    }

    static SafeGetClipboardAll(maxAttempts := 8, delayMs := 35) {
        Loop maxAttempts {
            try {
                return ClipboardAll()
            } catch {
                Sleep(delayMs)
            }
        }
        return ""
    }

    ; --- 鼠标与屏幕多 DPI 自适应计算 ---
    static GetMonitorDpi(mX, mY) {
        pt := ((mY & 0xFFFFFFFF) << 32) | (mX & 0xFFFFFFFF)
        hMon := DllCall("User32\MonitorFromPoint", "Int64", pt, "UInt", 2, "Ptr")
        if !hMon
            return A_ScreenDPI

        dpiX := 0, dpiY := 0
        hr := DllCall("Shcore\GetDpiForMonitor", "Ptr", hMon, "Int", 0, "UInt*", &dpiX, "UInt*", &dpiY, "HRESULT")
        return (hr == 0 && dpiX > 0) ? dpiX : A_ScreenDPI
    }

    static CalcSafeAnchor() {
        global g_AnchorX, g_AnchorY, g_CurrentScale
        global g_MonLeft, g_MonTop, g_MonRight, g_MonBottom

        oldCoord := A_CoordModeMouse
        CoordMode("Mouse", "Screen")
        MouseGetPos(&mX, &mY)
        CoordMode("Mouse", oldCoord)

        monIndex := 1
        Loop MonitorGetCount() {
            MonitorGetWorkArea(A_Index, &wL, &wT, &wR, &wB)
            if (mX >= wL && mX < wR && mY >= wT && mY < wB) {
                monIndex := A_Index
                break
            }
        }
        MonitorGetWorkArea(monIndex, &monLeft, &monTop, &monRight, &monBottom)

        g_MonLeft   := monLeft
        g_MonTop    := monTop
        g_MonRight  := monRight
        g_MonBottom := monBottom

        curDpi := this.GetMonitorDpi(mX, mY)
        g_CurrentScale := curDpi / 96.0

        padLeft   := Round(270 * g_CurrentScale)
        padRight  := Round(260 * g_CurrentScale)
        padTop    := Round(210 * g_CurrentScale)
        padBottom := Round(200 * g_CurrentScale)

        g_AnchorX := Max(monLeft + padLeft, Min(mX, monRight - padRight))
        g_AnchorY := Max(monTop + padTop, Min(mY, monBottom - padBottom))
    }

    ; --- 高速内存二进制 URL 编码 ---
    static UriEncode(str) {
        if (str == "")
            return ""
        static safeChars := "0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz-_.~"
        buf := Buffer(StrPut(str, "UTF-8"))
        StrPut(str, buf, "UTF-8")

        out := ""
        Loop buf.Size - 1 {
            byte := NumGet(buf, A_Index - 1, "UChar")
            char := Chr(byte)
            if InStr(safeChars, char)
                out .= char
            else
                out .= "%" . Format("{:02X}", byte)
        }
        return out
    }

    ; --- 快速检测目标窗口是否无响应 (避免 AttachThreadInput 跨线程连坐卡死主线程) ---
    static IsWindowHung(hwnd) {
        if (!hwnd || !WinExist("ahk_id " . hwnd))
            return true
        if DllCall("User32\IsHungAppWindow", "Ptr", hwnd, "Int")
            return true
        res := 0
        ; WM_NULL (0x0000), SMTO_ABORTIFHUNG (0x0002), timeout = 50ms
        return !DllCall("User32\SendMessageTimeoutW", "Ptr", hwnd, "UInt", 0, "UPtr", 0, "Ptr", 0, "UInt", 0x0002, "UInt", 50, "UPtr*", &res)
    }

    ; --- 智能窗口前置与激活 (带无响应防护、双端跨线程输入绑定与 Z 序强制置顶) ---
    static BringToTop(hwnd) {
        if !hwnd || !WinExist("ahk_id " . hwnd)
            return

        if this.IsWindowHung(hwnd) {
            ; 目标窗口无响应时禁止 WinRestore/AttachThreadInput，改用异步置顶防止拖死 AHK 主线程
            ; SWP_NOSIZE (0x0001) | SWP_NOMOVE (0x0002) | SWP_SHOWWINDOW (0x0040) | SWP_ASYNCWINDOWPOS (0x4000) = 0x4043
            DllCall("User32\SetWindowPos", "Ptr", hwnd, "Ptr", 0, "Int", 0, "Int", 0, "Int", 0, "Int", 0, "UInt", 0x4043)
            return
        }

        try {
            if (WinGetMinMax("ahk_id " . hwnd) == -1)
                WinRestore("ahk_id " . hwnd)
        }

        curThread := DllCall("Kernel32\GetCurrentThreadId", "UInt")
        fgHwnd := DllCall("User32\GetForegroundWindow", "Ptr")
        fgHung := (fgHwnd && fgHwnd != hwnd) ? this.IsWindowHung(fgHwnd) : false
        fgThread := (fgHwnd && !fgHung) ? DllCall("User32\GetWindowThreadProcessId", "Ptr", fgHwnd, "Ptr", 0, "UInt") : 0
        targetThread := DllCall("User32\GetWindowThreadProcessId", "Ptr", hwnd, "Ptr", 0, "UInt")

        attachedFg := false
        attachedTgt := false
        try {
            if (fgThread && fgThread != curThread)
                attachedFg := DllCall("User32\AttachThreadInput", "UInt", curThread, "UInt", fgThread, "Int", 1) ? true : false
            if (targetThread && targetThread != curThread && targetThread != fgThread)
                attachedTgt := DllCall("User32\AttachThreadInput", "UInt", curThread, "UInt", targetThread, "Int", 1) ? true : false

            ; HWND_TOP (0) + SWP_NOSIZE (0x0001) | SWP_NOMOVE (0x0002) | SWP_SHOWWINDOW (0x0040) = 0x0043
            DllCall("User32\SetWindowPos", "Ptr", hwnd, "Ptr", 0, "Int", 0, "Int", 0, "Int", 0, "Int", 0, "UInt", 0x0043)
            DllCall("User32\BringWindowToTop", "Ptr", hwnd)
            DllCall("User32\SetForegroundWindow", "Ptr", hwnd)
            if (DllCall("User32\GetForegroundWindow", "Ptr") != hwnd) {
                try WinActivate("ahk_id " . hwnd)
            }
        } finally {
            if (attachedTgt)
                DllCall("User32\AttachThreadInput", "UInt", curThread, "UInt", targetThread, "Int", 0)
            if (attachedFg)
                DllCall("User32\AttachThreadInput", "UInt", curThread, "UInt", fgThread, "Int", 0)
        }
    }

    ; --- 读取 UIA TextRange 的 SafeArray 矩形 ---
    static ReadSafeArrayRect(pRange, &caretX, &caretY, &caretW, &caretH) {
        psa := 0
        try {
            ComCall(10, pRange, "Ptr*", &psa) ; IUIAutomationTextRange::GetBoundingRectangles
        } catch {
            return false
        }
        if !psa
            return false

        try {
            lBound := 0, uBound := -1
            DllCall("OleAut32\SafeArrayGetLBound", "Ptr", psa, "UInt", 1, "Int*", &lBound)
            DllCall("OleAut32\SafeArrayGetUBound", "Ptr", psa, "UInt", 1, "Int*", &uBound)
            if (uBound - lBound + 1 >= 4) {
                pvData := 0
                if (DllCall("OleAut32\SafeArrayAccessData", "Ptr", psa, "Ptr*", &pvData) == 0 && pvData) {
                    try {
                        rL := NumGet(pvData, 0, "Double")
                        rT := NumGet(pvData, 8, "Double")
                        rW := NumGet(pvData, 16, "Double")
                        rH := NumGet(pvData, 24, "Double")
                        if (rH > 0 && (rL != 0 || rT != 0)) {
                            caretX := Round(rL)
                            caretY := Round(rT)
                            caretW := Max(1, Round(rW))
                            caretH := Max(12, Round(rH))
                            return true
                        }
                    } finally {
                        DllCall("OleAut32\SafeArrayUnaccessData", "Ptr", psa)
                    }
                }
            }
        } finally {
            DllCall("OleAut32\SafeArrayDestroy", "Ptr", psa)
        }
        return false
    }

    static ExtractTextRangeRect(pRange, &caretX, &caretY, &caretW, &caretH) {
        if this.ReadSafeArrayRect(pRange, &caretX, &caretY, &caretW, &caretH)
            return true

        ; 若折叠光标范围返回空矩形，克隆后扩展 1 个字符 (TextUnit_Character = 0) 读取字符位置
        pClone := 0
        try {
            ComCall(3, pRange, "Ptr*", &pClone) ; Clone
            if pClone {
                try {
                    ComCall(6, pClone, "Int", 0) ; ExpandToEnclosingUnit(TextUnit_Character)
                    if this.ReadSafeArrayRect(pClone, &caretX, &caretY, &caretW, &caretH)
                        return true
                } finally {
                    ObjRelease(pClone)
                }
            }
        }
        return false
    }

    ; --- 通过 Windows UI Automation 获取现代应用 (Chrome/Edge/VS Code/Electron/Win11记事本) 光标位置 ---
    static GetUiaCaretRect(&caretX, &caretY, &caretW, &caretH) {
        caretX := 0, caretY := 0, caretW := 0, caretH := 0
        try {
            uia := ComObject("{ff48dba4-60ef-4201-aa87-54103eef594e}", "{30cbe57d-d9d0-452a-ab13-7ac5ac4825ee}")
            if !uia
                return false

            pElem := 0
            ComCall(8, uia, "Ptr*", &pElem) ; GetFocusedElement
            if !pElem
                return false

            try {
                ; 1. 优先尝试 TextPattern2 (10024) -> GetCaretRange
                pTextPat2 := 0
                try ComCall(16, pElem, "Int", 10024, "Ptr*", &pTextPat2)
                if pTextPat2 {
                    try {
                        isActive := 0
                        pRange := 0
                        try ComCall(10, pTextPat2, "Int*", &isActive, "Ptr*", &pRange)
                        if pRange {
                            try {
                                if this.ExtractTextRangeRect(pRange, &caretX, &caretY, &caretW, &caretH)
                                    return true
                            } finally {
                                ObjRelease(pRange)
                            }
                        }
                    } finally {
                        ObjRelease(pTextPat2)
                    }
                }

                ; 2. 回退尝试 TextPattern (10014) -> GetSelection
                pTextPat := 0
                try ComCall(16, pElem, "Int", 10014, "Ptr*", &pTextPat)
                if pTextPat {
                    try {
                        pRangeArr := 0
                        try ComCall(5, pTextPat, "Ptr*", &pRangeArr)
                        if pRangeArr {
                            try {
                                len := 0
                                ComCall(3, pRangeArr, "Int*", &len)
                                if (len > 0) {
                                    pRange := 0
                                    ComCall(4, pRangeArr, "Int", 0, "Ptr*", &pRange)
                                    if pRange {
                                        try {
                                            if this.ExtractTextRangeRect(pRange, &caretX, &caretY, &caretW, &caretH)
                                                return true
                                        } finally {
                                            ObjRelease(pRange)
                                        }
                                    }
                                }
                            } finally {
                                ObjRelease(pRangeArr)
                            }
                        }
                    } finally {
                        ObjRelease(pTextPat)
                    }
                }

                ; 3. 若光标矩形为空 (如空搜索框)，回退到聚焦输入框控件本身的屏幕边框
                rectBuf := Buffer(16, 0)
                if (ComCall(43, pElem, "Ptr", rectBuf) == 0) {
                    rL := NumGet(rectBuf, 0, "Int")
                    rT := NumGet(rectBuf, 4, "Int")
                    rR := NumGet(rectBuf, 8, "Int")
                    rB := NumGet(rectBuf, 12, "Int")
                    rW := rR - rL
                    rH := rB - rT
                    if (rW > 10 && rH >= 12 && rH <= 260 && (rL != 0 || rT != 0)) {
                        caretX := rL + 6
                        caretY := rT
                        caretW := 2
                        caretH := rH
                        return true
                    }
                }
            } finally {
                ObjRelease(pElem)
            }
        }
        return false
    }

    ; --- 四级联动获取当前文本输入光标 (Caret) 的屏幕物理坐标与尺寸 ---
    static GetCaretScreenRect(&caretX, &caretY, &caretW, &caretH) {
        caretX := 0, caretY := 0, caretW := 0, caretH := 0

        ; 1. Win32 GetGUIThreadInfo (传统 Win32 编辑框、对话框、资源管理器重命名)
        fgHwnd := DllCall("User32\GetForegroundWindow", "Ptr")
        focusHwnd := fgHwnd
        if (fgHwnd) {
            fgThread := DllCall("User32\GetWindowThreadProcessId", "Ptr", fgHwnd, "Ptr", 0, "UInt")
            if (fgThread) {
                gtiSize := 8 + (6 * A_PtrSize) + 16
                gti := Buffer(gtiSize, 0)
                NumPut("UInt", gtiSize, gti, 0)
                if DllCall("User32\GetGUIThreadInfo", "UInt", fgThread, "Ptr", gti) {
                    fHwnd := NumGet(gti, 8 + A_PtrSize, "Ptr")
                    if (fHwnd && DllCall("User32\IsWindow", "Ptr", fHwnd))
                        focusHwnd := fHwnd

                    hwndCaret := NumGet(gti, 8 + (5 * A_PtrSize), "Ptr")
                    rcOff := 8 + (6 * A_PtrSize)
                    cL := NumGet(gti, rcOff + 0, "Int")
                    cT := NumGet(gti, rcOff + 4, "Int")
                    cR := NumGet(gti, rcOff + 8, "Int")
                    cB := NumGet(gti, rcOff + 12, "Int")
                    if (hwndCaret && cB > cT) {
                        pt := Buffer(8, 0)
                        NumPut("Int", cL, pt, 0)
                        NumPut("Int", cT, pt, 4)
                        if DllCall("User32\ClientToScreen", "Ptr", hwndCaret, "Ptr", pt) {
                            sx := NumGet(pt, 0, "Int")
                            sy := NumGet(pt, 4, "Int")
                            if (sx != 0 || sy != 0) {
                                caretX := sx
                                caretY := sy
                                caretW := Max(1, cR - cL)
                                caretH := cB - cT
                                return true
                            }
                        }
                    }
                }
            }
        }

        ; 2. Windows UI Automation (Chrome / Edge / VS Code / Electron / Office / Win11 记事本)
        if this.GetUiaCaretRect(&caretX, &caretY, &caretW, &caretH)
            return true

        ; 3. MSAA IAccessible OBJID_CARET (0xFFFFFFF8)
        if (focusHwnd) {
            try {
                iidAcc := Buffer(16)
                DllCall("ole32\CLSIDFromString", "Str", "{618736E0-3C3D-11CF-810C-00AA00389B71}", "Ptr", iidAcc)
                pAcc := 0
                if (DllCall("oleacc\AccessibleObjectFromWindow", "Ptr", focusHwnd, "UInt", 0xFFFFFFF8, "Ptr", iidAcc, "Ptr*", &pAcc) == 0 && pAcc) {
                    acc := ComValue(9, pAcc)
                    px := 0, py := 0, pw := 0, ph := 0
                    acc.accLocation(&px, &py, &pw, &ph, 0)
                    if (ph > 0 && (px != 0 || py != 0)) {
                        caretX := px
                        caretY := py
                        caretW := Max(1, pw)
                        caretH := ph
                        return true
                    }
                }
            }
        }

        ; 4. AHK v2 内置 CaretGetPos(&x, &y)
        cX := 0, cY := 0
        oldMode := A_CoordModeCaret
        CoordMode("Caret", "Screen")
        found := CaretGetPos(&cX, &cY)
        CoordMode("Caret", oldMode)

        if (found && (cX != 0 || cY != 0)) {
            dpi := this.GetMonitorDpi(cX, cY)
            caretX := cX
            caretY := cY
            caretW := Max(1, Round(2 * (dpi / 96.0)))
            caretH := Max(16, Round(22 * (dpi / 96.0)))
            return true
        }

        return false
    }

    ; ==============================================================================
    ;     【当前输入法名称探测与标准化 (如 English(US) / Chinese(Wetype))】
    ; ==============================================================================

    static GuidPtrToString(pGuid) {
        buf := Buffer(80, 0)
        len := DllCall("ole32\StringFromGUID2", "Ptr", pGuid, "Ptr", buf, "Int", 40, "Int")
        return (len > 0) ? StrGet(buf, "UTF-16") : ""
    }

    static LookupTipDescription(clsidStr, langId, guidStr) {
        if (clsidStr == "" || clsidStr == "{00000000-0000-0000-0000-000000000000}")
            return ""

        langHex := Format("0x{:08X}", langId)
        desc := ""

        if (guidStr != "" && guidStr != "{00000000-0000-0000-0000-000000000000}") {
            tipKey := "HKEY_LOCAL_MACHINE\SOFTWARE\Microsoft\CTF\TIP\" . clsidStr . "\LanguageProfile\" . langHex . "\" . guidStr
            try desc := RegRead(tipKey, "Description")
            if (desc == "") {
                try {
                    rawDisp := RegRead(tipKey, "Display Description")
                    if (rawDisp != "") {
                        outBuf := Buffer(256, 0)
                        if (DllCall("Shlwapi\SHLoadIndirectString", "Str", rawDisp, "Ptr", outBuf, "UInt", 128, "Ptr", 0) == 0)
                            desc := StrGet(outBuf, "UTF-16")
                    }
                }
            }
        }

        if (desc == "") {
            try desc := RegRead("HKEY_CLASSES_ROOT\CLSID\" . clsidStr)
        }
        return Trim(String(desc))
    }

    static LookupKeyboardLayoutName(layoutId) {
        klid := Format("{:08X}", layoutId)
        try {
            subKlid := RegRead("HKEY_CURRENT_USER\Keyboard Layout\Substitutes", klid)
            if (subKlid != "")
                klid := subKlid
        }

        keyPath := "HKEY_LOCAL_MACHINE\SYSTEM\CurrentControlSet\Control\Keyboard Layouts\" . klid
        layoutText := ""
        try {
            dispName := RegRead(keyPath, "Layout Display Name")
            if (dispName != "") {
                outBuf := Buffer(256, 0)
                if (DllCall("Shlwapi\SHLoadIndirectString", "Str", dispName, "Ptr", outBuf, "UInt", 128, "Ptr", 0) == 0)
                    layoutText := StrGet(outBuf, "UTF-16")
            }
        }
        if (layoutText == "") {
            try layoutText := RegRead(keyPath, "Layout Text")
        }
        return Trim(String(layoutText))
    }

    static GetEnglishLanguageName(langId) {
        primLang := langId & 0x3FF
        switch primLang {
            case 0x09: return "English"
            case 0x04: return "Chinese"
            case 0x11: return "Japanese"
            case 0x12: return "Korean"
            case 0x0C: return "French"
            case 0x07: return "German"
            case 0x0A: return "Spanish"
            case 0x19: return "Russian"
        }

        buf := Buffer(128, 0)
        if DllCall("Kernel32\GetLocaleInfoW", "UInt", langId, "UInt", 0x00001001, "Ptr", buf, "Int", 64, "Int") > 0 {
            name := Trim(StrGet(buf, "UTF-16"))
            if (name != "")
                return name
        }
        return "Input"
    }

    static FormatInputMethodLabel(langId, layoutId, rawName) {
        langName := this.GetEnglishLanguageName(langId)
        clean := Trim(String(rawName))

        ; 微信输入法 -> Chinese(Wetype)
        if RegExMatch(clean, "i)(微信|wetype|wechat)") {
            return langName . "(Wetype)"
        }

        ; 美式键盘 -> English(US)
        if (layoutId == 0x0409 && (clean == "" || RegExMatch(clean, "i)^(US|美式键盘|United States)$"))) {
            return "English(US)"
        }

        ; 常见第三方/系统输入法英文简称标准化
        if RegExMatch(clean, "i)(微软拼音|Microsoft Pinyin)")
            clean := "Microsoft Pinyin"
        else if RegExMatch(clean, "i)(微软五笔|Microsoft Wubi)")
            clean := "Microsoft Wubi"
        else if RegExMatch(clean, "i)(搜狗|Sogou)")
            clean := "Sogou"
        else if RegExMatch(clean, "i)(百度|Baidu)")
            clean := "Baidu"
        else if RegExMatch(clean, "i)(讯飞|iFly)")
            clean := "iFlytek"
        else if RegExMatch(clean, "i)(QQ拼音|QQ五笔|QQ输入法)")
            clean := "QQ"
        else if RegExMatch(clean, "i)(小狼毫|Rime|Weasel)")
            clean := "Rime"
        else if RegExMatch(clean, "i)(手心|PalmInput)")
            clean := "PalmInput"
        else if RegExMatch(clean, "i)(谷歌|Google)")
            clean := "Google"
        else if RegExMatch(clean, "i)^(US|美式键盘)$")
            clean := "US"

        ; 去除冗长的语言前缀 (如 "中文(简体) - " 或 "Chinese (Simplified) - ")
        clean := RegExReplace(clean, "^.*?\s-\s", "")
        clean := Trim(clean)

        if (clean == "")
            return langName

        return langName . "(" . clean . ")"
    }

    static GetCurrentInputMethodName(fgThread := 0) {
        if (!fgThread) {
            fgHwnd := DllCall("User32\GetForegroundWindow", "Ptr")
            if (fgHwnd)
                fgThread := DllCall("User32\GetWindowThreadProcessId", "Ptr", fgHwnd, "Ptr", 0, "UInt")
        }

        hkl := DllCall("User32\GetKeyboardLayout", "UInt", fgThread, "UPtr")
        if (!hkl)
            hkl := DllCall("User32\GetKeyboardLayout", "UInt", 0, "UPtr")

        langId := hkl & 0xFFFF
        layoutId := (hkl >> 16) & 0xFFFF
        rawDesc := ""

        ; 1. 查询 Windows TSF 活跃输入法配置 (ITfInputProcessorProfileMgr::GetActiveProfile)
        pMgr := 0
        try {
            if (DllCall("msctf\TF_CreateInputProcessorProfileMgr", "Ptr*", &pMgr, "HRESULT") == 0 && pMgr) {
                try {
                    catid := Buffer(16, 0)
                    DllCall("ole32\CLSIDFromString", "Str", "{34745C63-B2F0-4784-8B67-5E12C8701A31}", "Ptr", catid)
                    prof := Buffer(88, 0)
                    if (ComCall(8, pMgr, "Ptr", catid, "Ptr", prof) == 0) {
                        profType := NumGet(prof, 0, "UInt")
                        profLangId := NumGet(prof, 4, "UShort")
                        if (profType == 1 && (profLangId == langId || langId == 0)) {
                            if (langId == 0)
                                langId := profLangId
                            clsidStr := this.GuidPtrToString(prof.Ptr + 8)
                            guidStr := this.GuidPtrToString(prof.Ptr + 24)
                            rawDesc := this.LookupTipDescription(clsidStr, profLangId, guidStr)
                        }
                    }
                } finally {
                    ObjRelease(pMgr)
                }
            }
        }

        ; 2. 回退读取当前语言在 CTF Assemblies 中的默认活跃 TSF TIP 配置
        if (rawDesc == "" && langId != 0 && layoutId != 0x0409) {
            asmKey := "HKEY_CURRENT_USER\Software\Microsoft\CTF\Assemblies\" . Format("0x{:08X}", langId) . "\{34745C63-B2F0-4784-8B67-5E12C8701A31}"
            clsidStr := "", guidStr := ""
            try clsidStr := RegRead(asmKey, "Default")
            try guidStr := RegRead(asmKey, "Profile")
            if (clsidStr != "" && clsidStr != "{00000000-0000-0000-0000-000000000000}") {
                rawDesc := this.LookupTipDescription(clsidStr, langId, guidStr)
            }
        }

        ; 3. 若为纯键盘布局 (如美式键盘 0x04090409)，读取系统键盘布局名称
        if (rawDesc == "" && layoutId != 0) {
            rawDesc := this.LookupKeyboardLayoutName(layoutId)
        }

        return this.FormatInputMethodLabel(langId, layoutId, rawDesc)
    }

    ; ==============================================================================
    ;     【输入法极速切换引擎 (WM_INPUTLANGCHANGEREQUEST 优先 + Win+Space 兜底)】
    ; ==============================================================================

    static SwitchInputMethod(playSound := false) {
        static isSwitching := false
        if (isSwitching)
            return
        isSwitching := true

        try {
            switched := false
            fgHwnd := DllCall("User32\GetForegroundWindow", "Ptr")
            fgThread := 0

            if (fgHwnd) {
                fgThread := DllCall("User32\GetWindowThreadProcessId", "Ptr", fgHwnd, "Ptr", 0, "UInt")
                if (fgThread) {
                    curHKL := DllCall("User32\GetKeyboardLayout", "UInt", fgThread, "UPtr")

                    targetHwnd := fgHwnd
                    gtiSize := 8 + (6 * A_PtrSize) + 16
                    gti := Buffer(gtiSize, 0)
                    NumPut("UInt", gtiSize, gti, 0)
                    if DllCall("User32\GetGUIThreadInfo", "UInt", fgThread, "Ptr", gti) {
                        focusHwnd := NumGet(gti, 8 + A_PtrSize, "Ptr")
                        if (focusHwnd && DllCall("User32\IsWindow", "Ptr", focusHwnd))
                            targetHwnd := focusHwnd
                    }

                    count := DllCall("User32\GetKeyboardLayoutList", "Int", 0, "Ptr", 0, "Int")
                    if (count >= 2) {
                        hklBuf := Buffer(count * A_PtrSize, 0)
                        actual := DllCall("User32\GetKeyboardLayoutList", "Int", count, "Ptr", hklBuf, "Int")
                        nextHKL := 0

                        Loop actual {
                            hkl := NumGet(hklBuf, (A_Index - 1) * A_PtrSize, "UPtr")
                            if (hkl == curHKL) {
                                nextIdx := (A_Index < actual) ? (A_Index + 1) : 1
                                nextHKL := NumGet(hklBuf, (nextIdx - 1) * A_PtrSize, "UPtr")
                                break
                            }
                        }

                        if (!nextHKL && actual >= 2) {
                            firstHKL := NumGet(hklBuf, 0, "UPtr")
                            secondHKL := NumGet(hklBuf, A_PtrSize, "UPtr")
                            nextHKL := (firstHKL == curHKL) ? secondHKL : firstHKL
                        }

                        if (nextHKL && nextHKL != curHKL) {
                            DllCall("User32\PostMessage", "Ptr", targetHwnd, "UInt", 0x0050, "UPtr", 0, "Ptr", nextHKL)
                            Sleep(25)
                            newHKL := DllCall("User32\GetKeyboardLayout", "UInt", fgThread, "UPtr")
                            if (newHKL != curHKL) {
                                switched := true
                            }
                        }
                    }
                }
            }

            if (!switched) {
                SendEvent("{Blind}{Ctrl Up}{Shift Up}{Alt Up}")
                Sleep(15)
                SendEvent("{LWin Down}")
                Sleep(20)
                SendEvent("{Space}")
                Sleep(20)
                SendEvent("{LWin Up}")
                Sleep(45)
            }

            imeLabel := this.GetCurrentInputMethodName(fgThread)

            ; 显示在文本光标下方，持续 1.5 秒，面板与字体保持协调紧凑风格
            toastOpts := {
                fontSize: 10.5,
                paddingX: 11,
                paddingY: 7,
                radius: 9,
                textColor: "#15803D",
                borderColor: "#BBF7D0"
            }
            if (playSound)
                toastOpts.sound := "ding"
            caretX := 0, caretY := 0, caretW := 0, caretH := 0
            if this.GetCaretScreenRect(&caretX, &caretY, &caretW, &caretH) {
                toastOpts.anchor := "caret"
                toastOpts.x := caretX
                toastOpts.y := caretY + caretH
                toastOpts.caretHeight := caretH
            }
            this.ShowTip("⌨️ " . imeLabel, 1500, toastOpts)
        } finally {
            isSwitching := false
        }
    }

    ; --- 外部软件安全调起执行器 ---
    static SmartRun(Path) {
        if !FileExist(Path) {
            this.ShowTip("找不到文件: " . Path, -2000)
            return
        }

        SplitPath(Path, &outFileName, &outDir, &outExt)

        if RegExMatch(outExt, "i)^(bat|cmd)$") {
            Run('cmd.exe /c start "" "' Path '"', outDir)
            return
        } else if RegExMatch(outExt, "i)^vbs$") {
            Run('wscript.exe "' Path '"', outDir)
            return
        }

        if RegExMatch(outExt, "i)^exe$") {
            targetWin := "ahk_exe " . outFileName

            if WinExist(targetWin) {
                this.BringToTop(WinExist(targetWin))
                return
            }

            try {
                Run('"' Path '"', outDir)
                if WinWait(targetWin, , 4) {
                    Sleep(80)
                    this.BringToTop(WinExist(targetWin))
                }
            } catch as err {
                this.ShowTip("启动失败: " . err.Message, -2000)
            }
            return
        }

        Run('"' Path '"', outDir)
    }

    ; ==============================================================================
    ;     【通知系统：默认保持原样式；传入 options 时仅针对单次调用局部定制】
    ; ==============================================================================

    static HasToastOption(opts, key) {
        if !IsObject(opts)
            return false
        if (opts is Map)
            return opts.Has(key)
        return opts.HasOwnProp(key)
    }

    static GetToastOption(opts, key, defaultVal) {
        if !IsObject(opts)
            return defaultVal
        if (opts is Map)
            return opts.Has(key) ? opts[key] : defaultVal
        return opts.HasOwnProp(key) ? opts.%key% : defaultVal
    }

    static NormalizeHexColor(rawCol, allowEmpty := true) {
        col := Trim(String(rawCol), " `t`r`n")
        if (col == "")
            return allowEmpty ? "" : "#1E293B"
        col := RegExReplace(col, "^(#|0x)", "")
        if RegExMatch(col, "i)^[0-9a-f]{6}$")
            return "#" . StrUpper(col)
        return allowEmpty ? "" : "#1E293B"
    }

    static ScheduleEnsureNotificationServer() {
        if (this.ensureServerTimerFn == "")
            this.ensureServerTimerFn := () => SysUtils.EnsureNotificationServerRunning()
        SetTimer(this.ensureServerTimerFn, -1)
    }

    static ShowTip(text, duration := 1500, options := "") {
        global PORT_Notification

        ; 消费单次通知覆写参数（用于短时状态提示与跟随鼠标展示）
        if IsObject(this.nextTipOverride) {
            ov := this.nextTipOverride
            this.nextTipOverride := ""
            if (A_TickCount <= ov.expireTick) {
                if (ov.duration > 0)
                    duration := ov.duration
                if (ov.followMouse) {
                    oldCoord := A_CoordModeMouse
                    CoordMode("Mouse", "Screen")
                    MouseGetPos(&mX, &mY)
                    CoordMode("Mouse", oldCoord)

                    if !IsObject(options) {
                        options := { anchor: "mouse", x: mX + 16, y: mY + 16 }
                    } else if (options is Map) {
                        if !options.Has("anchor")
                            options["anchor"] := "mouse"
                        if !options.Has("x")
                            options["x"] := mX + 16
                        if !options.Has("y")
                            options["y"] := mY + 16
                    } else {
                        if !options.HasOwnProp("anchor")
                            options.anchor := "mouse"
                        if !options.HasOwnProp("x")
                            options.x := mX + 16
                        if !options.HasOwnProp("y")
                            options.y := mY + 16
                    }
                }
            }
        }

        dur := Abs(duration)
        if (dur <= 0)
            dur := 1500

        port := IsSet(PORT_Notification) ? PORT_Notification : "15057"
        safeText := HttpHelper.EscapeJson(text)

        ; 未传入单条定制参数时，100% 沿用原始默认通知载荷与行为
        if !IsObject(options) {
            if (this.lastToastFailTick == 0 || (A_TickCount - this.lastToastFailTick >= this.toastFailCooldown)) {
                payload := '{"text": "' . safeText . '", "duration": ' . dur . ', "type": "info"}'
                res := HttpHelper.PostJson("http://127.0.0.1:" . port . "/toast", payload, false, 80)
                if (res != "" && InStr(res, "OK")) {
                    this.lastToastFailTick := 0
                    return
                }
                this.lastToastFailTick := A_TickCount
            }

            ; 异步自愈通知微服务，严禁在热键钩子线程中同步 Sleep 阻塞
            this.ScheduleEnsureNotificationServer()
            if (this.hideToolTipTimerFn == "")
                this.hideToolTipTimerFn := () => ToolTip()
            ToolTip(text)
            SetTimer(this.hideToolTipTimerFn, -dur)
            return
        }

        ; 仅当显式传入 options 时，附加单条覆盖字段
        tipType := Trim(String(this.GetToastOption(options, "type", "info")))
        if (tipType == "")
            tipType := "info"

        payload := '{"text": "' . safeText . '", "duration": ' . dur . ', "type": "' . HttpHelper.EscapeJson(tipType) . '"'

        if (this.HasToastOption(options, "font")) {
            fName := Trim(String(this.GetToastOption(options, "font", "")))
            if (fName != "")
                payload .= ', "font": "' . HttpHelper.EscapeJson(fName) . '"'
        }
        if (this.HasToastOption(options, "fontSize")) {
            fSize := Number(this.GetToastOption(options, "fontSize", 0))
            if (fSize > 0)
                payload .= ', "fontSize": ' . fSize
        }
        if (this.HasToastOption(options, "fontBold")) {
            fBold := this.GetToastOption(options, "fontBold", false) ? "true" : "false"
            payload .= ', "fontBold": ' . fBold
        }
        if (this.HasToastOption(options, "textColor")) {
            tCol := this.NormalizeHexColor(this.GetToastOption(options, "textColor", ""), true)
            if (tCol != "")
                payload .= ', "textColor": "' . tCol . '"'
        }
        if (this.HasToastOption(options, "bgColor")) {
            bCol := this.NormalizeHexColor(this.GetToastOption(options, "bgColor", ""), true)
            if (bCol != "")
                payload .= ', "bgColor": "' . bCol . '"'
        }
        if (this.HasToastOption(options, "borderColor")) {
            bdCol := this.NormalizeHexColor(this.GetToastOption(options, "borderColor", ""), true)
            if (bdCol != "")
                payload .= ', "borderColor": "' . bdCol . '"'
        }
        if (this.HasToastOption(options, "width")) {
            pW := Integer(this.GetToastOption(options, "width", 0))
            if (pW > 0)
                payload .= ', "width": ' . pW
        }
        if (this.HasToastOption(options, "height")) {
            pH := Integer(this.GetToastOption(options, "height", 0))
            if (pH > 0)
                payload .= ', "height": ' . pH
        }
        if (this.HasToastOption(options, "paddingX")) {
            padX := Integer(this.GetToastOption(options, "paddingX", -1))
            if (padX >= 0)
                payload .= ', "paddingX": ' . padX
        }
        if (this.HasToastOption(options, "paddingY")) {
            padY := Integer(this.GetToastOption(options, "paddingY", -1))
            if (padY >= 0)
                payload .= ', "paddingY": ' . padY
        }
        if (this.HasToastOption(options, "radius")) {
            rad := Integer(this.GetToastOption(options, "radius", -1))
            if (rad >= 0)
                payload .= ', "radius": ' . rad
        }
        if (this.HasToastOption(options, "anchor")) {
            anc := Trim(String(this.GetToastOption(options, "anchor", "")))
            if (anc != "")
                payload .= ', "anchor": "' . HttpHelper.EscapeJson(anc) . '"'
        }
        if (this.HasToastOption(options, "x")) {
            posX := Integer(this.GetToastOption(options, "x", 0))
            payload .= ', "x": ' . posX
        }
        if (this.HasToastOption(options, "y")) {
            posY := Integer(this.GetToastOption(options, "y", 0))
            payload .= ', "y": ' . posY
        }
        if (this.HasToastOption(options, "caretHeight")) {
            cH := Integer(this.GetToastOption(options, "caretHeight", 0))
            if (cH > 0)
                payload .= ', "caretHeight": ' . cH
        }
        if (this.HasToastOption(options, "sound")) {
            sndVal := this.GetToastOption(options, "sound", "")
            if (sndVal is Integer && sndVal == 1) {
                payload .= ', "sound": "ding"'
            } else {
                sndName := Trim(String(sndVal))
                if (sndName != "" && sndName != "0" && StrLower(sndName) != "false" && StrLower(sndName) != "none")
                    payload .= ', "sound": "' . HttpHelper.EscapeJson(sndName) . '"'
            }
        }

        payload .= '}'

        if (this.lastToastFailTick == 0 || (A_TickCount - this.lastToastFailTick >= this.toastFailCooldown)) {
            res := HttpHelper.PostJson("http://127.0.0.1:" . port . "/toast", payload, false, 80)
            if (res != "" && InStr(res, "OK")) {
                this.lastToastFailTick := 0
                return
            }
            this.lastToastFailTick := A_TickCount
        }

        this.ScheduleEnsureNotificationServer()
        this.ShowFallbackToast(text, dur, options)
    }

    static ShowFallbackToast(text, durationMs, options) {
        this.HideFallbackToast()

        fName  := Trim(String(this.GetToastOption(options, "font", "Microsoft YaHei UI")))
        fSize  := Number(this.GetToastOption(options, "fontSize", 10))
        fBold  := this.GetToastOption(options, "fontBold", false) ? "bold" : "norm"
        tCol   := this.NormalizeHexColor(this.GetToastOption(options, "textColor", "#1E293B"), false)
        bCol   := this.NormalizeHexColor(this.GetToastOption(options, "bgColor", "#FFFFFF"), false)
        pW     := Integer(this.GetToastOption(options, "width", 0))
        pH     := Integer(this.GetToastOption(options, "height", 0))
        padX   := Integer(this.GetToastOption(options, "paddingX", 16))
        padY   := Integer(this.GetToastOption(options, "paddingY", 10))

        if (fName == "")
            fName := "Microsoft YaHei UI"
        if (fSize <= 0)
            fSize := 10
        if (padX < 0)
            padX := 16
        if (padY < 0)
            padY := 10

        g := Gui("+AlwaysOnTop -Caption +ToolWindow +Border +E0x20")
        g.BackColor := SubStr(bCol, 2)
        g.MarginX := padX
        g.MarginY := padY
        g.SetFont("s" . Round(fSize) . " " . fBold . " c" . SubStr(tCol, 2), fName)

        txtOpts := ""
        if (pW > 0)
            txtOpts .= " w" . Max(40, pW - (padX * 2)) . " Center"
        if (pH > 0)
            txtOpts .= " h" . Max(20, pH - (padY * 2)) . " +0x200"

        g.Add("Text", Trim(txtOpts), text)
        g.Show("Hide")
        gw := 0, gh := 0
        g.GetPos(,, &gw, &gh)

        refX := 0, refY := 0
        hasCustomPos := this.HasToastOption(options, "x") && this.HasToastOption(options, "y")
        if (hasCustomPos) {
            refX := Integer(this.GetToastOption(options, "x", 0))
            refY := Integer(this.GetToastOption(options, "y", 0))
        } else {
            oldCoord := A_CoordModeMouse
            CoordMode("Mouse", "Screen")
            MouseGetPos(&refX, &refY)
            CoordMode("Mouse", oldCoord)
        }

        wL := 0, wT := 0, wR := 0, wB := 0
        MonitorGetWorkArea(MonitorGetPrimary(), &wL, &wT, &wR, &wB)
        Loop MonitorGetCount() {
            mL := 0, mT := 0, mR := 0, mB := 0
            MonitorGetWorkArea(A_Index, &mL, &mT, &mR, &mB)
            if (refX >= mL && refX < mR && refY >= mT && refY < mB) {
                wL := mL, wT := mT, wR := mR, wB := mB
                break
            }
        }

        if (hasCustomPos) {
            anchorType := Trim(String(this.GetToastOption(options, "anchor", "")))
            caretH := Integer(this.GetToastOption(options, "caretHeight", 0))
            if (anchorType == "caret") {
                posX := Max(wL + 8, Min(refX, wR - gw - 8))
                posY := refY + 6
                if (posY + gh > wB) {
                    posY := Max(wT + 8, (refY - caretH) - gh - 6)
                }
            } else {
                posX := Max(wL + 8, Min(refX, wR - gw - 8))
                posY := Max(wT + 8, Min(refY, wB - gh - 8))
            }
        } else {
            posX := refX + 16
            posY := refY + 16
            if (posX + gw > wR)
                posX := refX - gw - 8
            if (posY + gh > wB)
                posY := refY - gh - 8
            posX := Max(wL + 8, Min(posX, wR - gw - 8))
            posY := Max(wT + 8, Min(posY, wB - gh - 8))
        }

        g.Show("x" . posX . " y" . posY . " NoActivate")
        this.fallbackToastGui := g
        if (this.hideFallbackTimerFn == "")
            this.hideFallbackTimerFn := () => SysUtils.HideFallbackToast()
        SetTimer(this.hideFallbackTimerFn, -durationMs)
    }

    static HideFallbackToast(*) {
        if (this.hideFallbackTimerFn != "")
            SetTimer(this.hideFallbackTimerFn, 0)
        if (this.fallbackToastGui) {
            try this.fallbackToastGui.Destroy()
            this.fallbackToastGui := ""
        }
    }

    static ShowLoading(msg := "处理中...", options := "") {
        this.ShowTip("⏳ " . msg, 3000, options)
    }

    static HideLoading() {
        global PORT_Notification
        this.HideFallbackToast()
        port := IsSet(PORT_Notification) ? PORT_Notification : "15057"
        HttpHelper.PostJson("http://127.0.0.1:" . port . "/hide_toast", "{}", true, 80)
    }

    ; --- 独立通知服务运行状态自检与非阻塞唤醒 (127.0.0.1:15057，30s 冷却防雪崩) ---
    static EnsureNotificationServerRunning() {
        global PORT_Notification, APP_NotificationServerPy
        if (this.lastServerLaunchTick > 0 && (A_TickCount - this.lastServerLaunchTick < this.serverLaunchCooldown))
            return false

        port := IsSet(PORT_Notification) ? PORT_Notification : "15057"

        try {
            http := ComObject("WinHttp.WinHttpRequest.5.1")
            http.Open("GET", "http://127.0.0.1:" . port . "/ping", false)
            http.SetTimeouts(50, 50, 50, 80)
            http.Send()
            if (http.Status == 200) {
                this.lastToastFailTick := 0
                this.lastServerLaunchTick := 0
                return true
            }
        }

        serverScript := IsSet(APP_NotificationServerPy) ? APP_NotificationServerPy : (A_ScriptDir "\Z-Modules\notification_server.py")
        if !FileExist(serverScript)
            return false

        this.lastServerLaunchTick := A_TickCount
        SplitPath(serverScript,, &workDir)
        pywExe := this.ResolveValidPythonw(workDir)

        try {
            Run('"' pywExe '" "' serverScript '"', workDir, "Hide")
            return true
        } catch {
            return false
        }
    }

    ; --- 可靠 Python 解释器解析 (避开 Inkscape 等软件捆绑的精简 Python) ---
    static ParsePythonVersionScore(text) {
        if RegExMatch(text, "(\d+)\.(\d+)", &m)
            return Integer(m[1]) * 1000 + Integer(m[2])
        if RegExMatch(text, "(\d)(\d+)", &m)
            return Integer(m[1]) * 1000 + Integer(m[2])
        if RegExMatch(text, "(\d+)", &m)
            return Integer(m[1])
        return 0
    }

    static GetLatestRegistryPython(exeName := "pythonw.exe") {
        bestPath := ""
        bestScore := -1
        isWindowed := (StrLower(exeName) == "pythonw.exe")
        roots := [
            "HKEY_CURRENT_USER\Software\Python\PythonCore",
            "HKEY_LOCAL_MACHINE\SOFTWARE\Python\PythonCore"
        ]
        for root in roots {
            try {
                Loop Reg, root, "K" {
                    verName := A_LoopRegName
                    installKey := root "\" verName "\InstallPath"
                    cand := ""
                    try {
                        if (isWindowed) {
                            try cand := Trim(RegRead(installKey, "WindowedExecutablePath"), ' "')
                        } else {
                            try cand := Trim(RegRead(installKey, "ExecutablePath"), ' "')
                        }
                        if (cand == "") {
                            ip := Trim(RegRead(installKey), ' "')
                            if (ip != "")
                                cand := RTrim(ip, "\") "\" exeName
                        }
                    }
                    if (cand != "" && FileExist(cand) && !InStr(StrLower(cand), "inkscape")) {
                        score := this.ParsePythonVersionScore(verName)
                        if (score > bestScore) {
                            bestScore := score
                            bestPath := cand
                        }
                    }
                }
            }
        }
        return bestPath
    }

    static ResolvePythonBinary(workDir := "", exeName := "pythonw.exe") {
        isWindowed := (StrLower(exeName) == "pythonw.exe")

        ; 1. 优先项目/模块虚拟环境
        candidates := []
        if (workDir != "")
            candidates.Push(RTrim(workDir, "\") "\venv\Scripts\" exeName)
        candidates.Push(A_ScriptDir "\venv\Scripts\" exeName)
        candidates.Push(A_ScriptDir "\.venv\Scripts\" exeName)
        for p in candidates {
            if FileExist(p)
                return p
        }

        ; 2. 系统级解释器缓存 (60 秒内且文件仍存在时直接复用)
        cachedVal := isWindowed ? this.cachedSystemPyw : this.cachedSystemPy
        lastTick  := isWindowed ? this.lastPywProbeTick : this.lastPyProbeTick
        if (cachedVal != "" && FileExist(cachedVal) && (A_TickCount - lastTick < 60000))
            return cachedVal

        ; 3. 优先查询 Python 官方注册表 PythonCore (不会被 Inkscape PATH 劫持)
        bestPath := this.GetLatestRegistryPython(exeName)

        ; 4. 修复原 "D" 枚举缺陷: 先枚举 Python* 目录，再拼接可执行文件名
        if (bestPath == "") {
            scanRoots := [
                EnvGet("LOCALAPPDATA") "\Programs\Python",
                "C:",
                EnvGet("ProgramFiles"),
                EnvGet("ProgramFiles(x86)")
            ]
            bestScore := -1
            for rootDir in scanRoots {
                if (rootDir == "")
                    continue
                try {
                    Loop Files, RTrim(rootDir, "\") "\Python*", "D" {
                        exe := RTrim(A_LoopFileFullPath, "\") "\" exeName
                        if (FileExist(exe) && !InStr(StrLower(exe), "inkscape")) {
                            score := this.ParsePythonVersionScore(A_LoopFileName)
                            if (score > bestScore) {
                                bestScore := score
                                bestPath := exe
                            }
                        }
                    }
                }
            }
        }

        ; 5. 回退尝试官方 Python Launcher (pyw.exe / py.exe)
        if (bestPath == "") {
            launcherName := isWindowed ? "pyw.exe" : "py.exe"
            for lp in [A_WinDir "\" launcherName, EnvGet("LOCALAPPDATA") "\Programs\Python\Launcher\" launcherName] {
                if (lp != "" && FileExist(lp)) {
                    bestPath := lp
                    break
                }
            }
        }

        if (bestPath != "") {
            if (isWindowed) {
                this.cachedSystemPyw  := bestPath
                this.lastPywProbeTick := A_TickCount
            } else {
                this.cachedSystemPy  := bestPath
                this.lastPyProbeTick := A_TickCount
            }
            return bestPath
        }

        if (isWindowed)
            this.lastPywProbeTick := A_TickCount
        else
            this.lastPyProbeTick := A_TickCount

        return exeName
    }

    static ResolveValidPythonw(workDir := "") {
        return this.ResolvePythonBinary(workDir, "pythonw.exe")
    }

    static ResolveValidPython(workDir := "") {
        return this.ResolvePythonBinary(workDir, "python.exe")
    }

    static GetAhkExe() {
        ahkExe := A_AhkPath
        if !FileExist(ahkExe) || InStr(ahkExe, "AutoHotkeyUX.exe") {
            candidates := [
                "C:\Program Files\AutoHotkey\v2\AutoHotkey64.exe",
                "C:\Program Files\AutoHotkey\v2\AutoHotkey32.exe",
                A_ProgramFiles "\AutoHotkey\v2\AutoHotkey64.exe",
                A_ProgramFiles "\AutoHotkey\v2\AutoHotkey32.exe"
            ]
            for p in candidates {
                if FileExist(p)
                    return p
            }
        }
        return ahkExe
    }

    static ShowReloadSuccessGui() {
        this.ShowTip("脚本已重载", 1400)
    }

    static ShowReloadFailedGui(msg) {
        this.ShowTip("语法错误，重载已取消`n" . msg, 3200)
    }
}

; 保持向下兼容的全局包装别名
SafeGetClipboard(maxAttempts := 6, delayMs := 35) => SysUtils.SafeGetClipboard(maxAttempts, delayMs)
SafeSetClipboard(val, maxAttempts := 6, delayMs := 35) => SysUtils.SafeSetClipboard(val, maxAttempts, delayMs)
SafeGetClipboardAll(maxAttempts := 8, delayMs := 35) => SysUtils.SafeGetClipboardAll(maxAttempts, delayMs)
UriEncode(str) => SysUtils.UriEncode(str)
BringToTop(hwnd) => SysUtils.BringToTop(hwnd)
SwitchInputMethod(playSound := false) => SysUtils.SwitchInputMethod(playSound)
SmartRun(Path) => SysUtils.SmartRun(Path)
ShowTip(text, duration := 1500, options := "") => SysUtils.ShowTip(text, duration, options)
GetAhkExe() => SysUtils.GetAhkExe()
GetMonitorDpi(mX, mY) => SysUtils.GetMonitorDpi(mX, mY)
CalcSafeAnchor() => SysUtils.CalcSafeAnchor()
ShowLoading(msg := "处理中...", options := "") => SysUtils.ShowLoading(msg, options)
HideLoading() => SysUtils.HideLoading()
ShowReloadSuccessGui() => SysUtils.ShowReloadSuccessGui()
ShowReloadFailedGui(msg) => SysUtils.ShowReloadFailedGui(msg)
EnsureNotificationServerRunning() => SysUtils.EnsureNotificationServerRunning()
