#Requires AutoHotkey v2.0
; ==============================================================================
; 文件: Z-Lib\radialcluster\RcGdipRenderer.ahk
; 说明: GDI+ 运行时管理、无锁 PNG 位图加载、预缩放位图缓存与 32 位逐像素 Alpha 圆角画布渲染
; ==============================================================================

class RcGdipRenderer {
    static scaledCache := Map()

    ; --- 初始化 GDI+ 运行时 ---
    static InitGdip() {
        if (RcState.gdipToken != 0)
            return true

        RcState.gdipModule := DllCall("Kernel32\LoadLibraryW", "WStr", "gdiplus.dll", "Ptr")
        if (!RcState.gdipModule)
            return false

        si := Buffer(24, 0)
        NumPut("UInt", 1, si, 0)
        token := 0
        if (DllCall("gdiplus\GdiplusStartup", "UPtr*", &token, "Ptr", si, "Ptr", 0) != 0)
            return false

        RcState.gdipToken := token
        OnExit((*) => RcGdipRenderer.ShutdownGdip())
        return true
    }

    static ClearScaledCache() {
        for id, entry in this.scaledCache {
            if (entry.pBmp) {
                try DllCall("gdiplus\GdipDisposeImage", "Ptr", entry.pBmp)
            }
        }
        this.scaledCache := Map()
    }

    static ShutdownGdip() {
        this.ClearScaledCache()
        for id, item in RcState.items {
            if (item.pBitmap) {
                try DllCall("gdiplus\GdipDisposeImage", "Ptr", item.pBitmap)
                item.pBitmap := 0
            }
        }
        if (RcState.gdipToken != 0) {
            try DllCall("gdiplus\GdiplusShutdown", "UPtr", RcState.gdipToken)
            RcState.gdipToken := 0
        }
    }

    ; --- 无文件锁加载 PNG 到内存 GDI+ Bitmap ---
    static LoadBitmapNoLock(filePath, &origW, &origH) {
        origW := 0
        origH := 0
        if (filePath == "" || !FileExist(filePath))
            return 0

        pBitmap := 0
        pStream := 0
        if (DllCall("shlwapi\SHCreateStreamOnFileEx", "WStr", filePath, "UInt", 0, "UInt", 0x80, "Int", 0, "Ptr", 0, "Ptr*", &pStream) == 0 && pStream) {
            DllCall("gdiplus\GdipLoadImageFromStream", "Ptr", pStream, "Ptr*", &pBitmap)
            ObjRelease(pStream)
        }
        if (!pBitmap) {
            DllCall("gdiplus\GdipLoadImageFromFile", "WStr", filePath, "Ptr*", &pBitmap)
        }
        if (pBitmap) {
            DllCall("gdiplus\GdipGetImageWidth", "Ptr", pBitmap, "UInt*", &origW)
            DllCall("gdiplus\GdipGetImageHeight", "Ptr", pBitmap, "UInt*", &origH)
        }
        return pBitmap
    }

    ; --- 按目标尺寸一次性预缩放缓存 (避免每次呼出面板都对 60+ 图标做 HighQualityBicubic) ---
    static GetScaledBitmap(id, item, iw, ih) {
        if (!item.pBitmap || iw <= 0 || ih <= 0)
            return 0

        if (item.origW == iw && item.origH == ih)
            return item.pBitmap

        if (this.scaledCache.Has(id)) {
            entry := this.scaledCache[id]
            if (entry.src == item.pBitmap && entry.w == iw && entry.h == ih && entry.pBmp)
                return entry.pBmp
            if (entry.pBmp) {
                try DllCall("gdiplus\GdipDisposeImage", "Ptr", entry.pBmp)
            }
            this.scaledCache.Delete(id)
        }

        pScaled := 0
        ; PixelFormat32bppARGB = 0x0026200A
        if (DllCall("gdiplus\GdipCreateBitmapFromScan0", "Int", iw, "Int", ih, "Int", 0, "Int", 0x0026200A, "Ptr", 0, "Ptr*", &pScaled) != 0 || !pScaled)
            return item.pBitmap

        pGfx := 0
        if (DllCall("gdiplus\GdipGetImageGraphicsContext", "Ptr", pScaled, "Ptr*", &pGfx) == 0 && pGfx) {
            DllCall("gdiplus\GdipSetSmoothingMode", "Ptr", pGfx, "Int", 4)      ; SmoothingModeAntiAlias
            DllCall("gdiplus\GdipSetInterpolationMode", "Ptr", pGfx, "Int", 7)  ; HighQualityBicubic (仅执行一次)
            DllCall("gdiplus\GdipSetPixelOffsetMode", "Ptr", pGfx, "Int", 2)    ; HighQuality
            DllCall("gdiplus\GdipGraphicsClear", "Ptr", pGfx, "UInt", 0x00000000)
            DllCall("gdiplus\GdipDrawImageRectI", "Ptr", pGfx, "Ptr", item.pBitmap, "Int", 0, "Int", 0, "Int", iw, "Int", ih)
            DllCall("gdiplus\GdipDeleteGraphics", "Ptr", pGfx)
            this.scaledCache[id] := { src: item.pBitmap, w: iw, h: ih, pBmp: pScaled }
            return pScaled
        }

        DllCall("gdiplus\GdipDisposeImage", "Ptr", pScaled)
        return item.pBitmap
    }

    ; --- 按 sizeOpt ("h44 w-1") 与当前 DPI 缩放核算图标尺寸 ---
    static CalcItemScaledSize(item, scale) {
        baseH := -1
        baseW := -1
        if RegExMatch(item.sizeOpt, "i)\bh(\d+)", &mH)
            baseH := Integer(mH[1])
        if RegExMatch(item.sizeOpt, "i)\bw(\d+)", &mW)
            baseW := Integer(mW[1])

        if (item.origW > 0 && item.origH > 0) {
            if (baseH > 0 && baseW <= 0) {
                h := Max(1, Round(baseH * scale))
                w := Max(1, Round(item.origW * (h / item.origH)))
            } else if (baseW > 0 && baseH <= 0) {
                w := Max(1, Round(baseW * scale))
                h := Max(1, Round(item.origH * (w / item.origW)))
            } else if (baseW > 0 && baseH > 0) {
                w := Max(1, Round(baseW * scale))
                h := Max(1, Round(baseH * scale))
            } else {
                h := Max(1, Round(44 * scale))
                w := Max(1, Round(item.origW * (h / item.origH)))
            }
        } else {
            h := Max(1, Round((baseH > 0 ? baseH : 40) * scale))
            w := Max(1, Round((baseW > 0 ? baseW : 44) * scale))
        }
        item.customW := w
        item.customH := h
    }

    ; --- 缺失图标时的文字兜底渲染 ---
    static DrawFallbackLabel(pGraphics, text, x, y, w, h, scale) {
        if (text == "")
            return

        pFamily := 0
        DllCall("gdiplus\GdipCreateFontFamilyFromName", "WStr", "Microsoft YaHei UI", "Ptr", 0, "Ptr*", &pFamily)
        if (!pFamily)
            return

        pFont := 0
        fontPx := Max(10.0, 12.0 * scale)
        DllCall("gdiplus\GdipCreateFont", "Ptr", pFamily, "Float", fontPx, "Int", 1, "Int", 2, "Ptr*", &pFont)

        pFmt := 0
        DllCall("gdiplus\GdipCreateStringFormat", "Int", 0, "UShort", 0, "Ptr*", &pFmt)
        if (pFmt) {
            DllCall("gdiplus\GdipSetStringFormatAlign", "Ptr", pFmt, "Int", 1)
            DllCall("gdiplus\GdipSetStringFormatLineAlign", "Ptr", pFmt, "Int", 1)
        }

        pTxtBrush := 0
        DllCall("gdiplus\GdipCreateSolidFill", "UInt", 0xFFFFFFFF, "Ptr*", &pTxtBrush)

        if (pFont && pTxtBrush) {
            rc := Buffer(16, 0)
            NumPut("Float", x, rc, 0)
            NumPut("Float", y, rc, 4)
            NumPut("Float", w, rc, 8)
            NumPut("Float", h, rc, 12)
            DllCall("gdiplus\GdipDrawString", "Ptr", pGraphics, "WStr", text, "Int", -1, "Ptr", pFont, "Ptr", rc, "Ptr", pFmt, "Ptr", pTxtBrush)
        }

        if (pTxtBrush)
            DllCall("gdiplus\GdipDeleteBrush", "Ptr", pTxtBrush)
        if (pFmt)
            DllCall("gdiplus\GdipDeleteStringFormat", "Ptr", pFmt)
        if (pFont)
            DllCall("gdiplus\GdipDeleteFont", "Ptr", pFont)
        DllCall("gdiplus\GdipDeleteFontFamily", "Ptr", pFamily)
    }

    ; --- 构建 GDI+ 四周圆角矩形路径 ---
    static CreateRoundedRectPath(x, y, w, h, radius) {
        pPath := 0
        if (DllCall("gdiplus\GdipCreatePath", "Int", 0, "Ptr*", &pPath) != 0 || !pPath)
            return 0

        r := Min(Float(radius), Float(w) / 2.0, Float(h) / 2.0)
        fx := Float(x), fy := Float(y), fw := Float(w), fh := Float(h)

        if (r <= 0.5) {
            DllCall("gdiplus\GdipAddPathRectangle", "Ptr", pPath, "Float", fx, "Float", fy, "Float", fw, "Float", fh)
            return pPath
        }

        d := r * 2.0
        DllCall("gdiplus\GdipAddPathArc", "Ptr", pPath, "Float", fx,          "Float", fy,          "Float", d, "Float", d, "Float", 180.0, "Float", 90.0)
        DllCall("gdiplus\GdipAddPathArc", "Ptr", pPath, "Float", fx + fw - d, "Float", fy,          "Float", d, "Float", d, "Float", 270.0, "Float", 90.0)
        DllCall("gdiplus\GdipAddPathArc", "Ptr", pPath, "Float", fx + fw - d, "Float", fy + fh - d, "Float", d, "Float", d, "Float", 0.0,   "Float", 90.0)
        DllCall("gdiplus\GdipAddPathArc", "Ptr", pPath, "Float", fx,          "Float", fy + fh - d, "Float", d, "Float", d, "Float", 90.0,  "Float", 90.0)
        DllCall("gdiplus\GdipClosePathFigure", "Ptr", pPath)
        return pPath
    }

    ; --- 32位 ARGB 分层画布：绘制 95% 透明灰四周圆角背景（无硬边框，边缘自然淡化）与预缩放缓存图标 ---
    static RenderCanvas() {
        global g_CurrentScale
        if (!RcState.gui || RcState.canvasW <= 0 || RcState.canvasH <= 0)
            return

        this.InitGdip()

        scale := (IsSet(g_CurrentScale) && g_CurrentScale > 0) ? g_CurrentScale : 1.0

        ; 计算 95% 透明灰色背景 ARGB (Alpha = 13 => 0x0D808080)
        transPct := Max(0, Min(100, RcState.BG_TRANSPARENCY_PERCENT))
        alphaVal := Round(255 * (100 - transPct) / 100.0)
        bgArgb   := ((alphaVal & 0xFF) << 24) | (RcState.BG_COLOR_RGB & 0xFFFFFF)
        cornerR  := RcState.BG_CORNER_RADIUS * scale

        hdcScreen := DllCall("User32\GetDC", "Ptr", 0, "Ptr")
        hdcMem    := DllCall("Gdi32\CreateCompatibleDC", "Ptr", hdcScreen, "Ptr")

        bi := Buffer(40, 0)
        NumPut("UInt",   40,               bi, 0)
        NumPut("Int",    RcState.canvasW,  bi, 4)
        NumPut("Int",   -RcState.canvasH,  bi, 8)  ; 负值表示自顶向下 DIB
        NumPut("UShort", 1,                bi, 12)
        NumPut("UShort", 32,               bi, 14) ; 32位 ARGB
        NumPut("UInt",   0,                bi, 16)

        pBits := 0
        hbm := DllCall("Gdi32\CreateDIBSection", "Ptr", hdcMem, "Ptr", bi, "UInt", 0, "Ptr*", &pBits, "Ptr", 0, "UInt", 0, "Ptr")
        obm := DllCall("Gdi32\SelectObject", "Ptr", hdcMem, "Ptr", hbm, "Ptr")

        pGraphics := 0
        DllCall("gdiplus\GdipCreateFromHDC", "Ptr", hdcMem, "Ptr*", &pGraphics)
        if (pGraphics) {
            DllCall("gdiplus\GdipSetSmoothingMode", "Ptr", pGraphics, "Int", 4)      ; SmoothingModeAntiAlias (圆角边缘)
            DllCall("gdiplus\GdipSetInterpolationMode", "Ptr", pGraphics, "Int", 3)  ; Bilinear (配合预缩放缓存大幅降耗时)
            DllCall("gdiplus\GdipSetPixelOffsetMode", "Ptr", pGraphics, "Int", 2)    ; HighQuality

            ; 1. 清空画布为完全透明，确保四周圆角外部区域自然穿透
            DllCall("gdiplus\GdipGraphicsClear", "Ptr", pGraphics, "UInt", 0x00000000)

            ; 2. 绘制 95% 透明灰四周圆角矩形底色（不描硬边，保持边缘柔和偏淡）
            pPath := this.CreateRoundedRectPath(0, 0, RcState.canvasW, RcState.canvasH, cornerR)
            if (pPath) {
                pBgBrush := 0
                DllCall("gdiplus\GdipCreateSolidFill", "UInt", bgArgb, "Ptr*", &pBgBrush)
                if (pBgBrush) {
                    DllCall("gdiplus\GdipFillPath", "Ptr", pGraphics, "Ptr", pBgBrush, "Ptr", pPath)
                    DllCall("gdiplus\GdipDeleteBrush", "Ptr", pBgBrush)
                }
                DllCall("gdiplus\GdipDeletePath", "Ptr", pPath)
            }

            ; 3. 在圆角背景之上绘制所有可见图标 (优先使用 1:1 预缩放缓存)
            for id, item in RcState.items {
                if (!item.visible || item.offY >= 230)
                    continue

                iw := (item.customW > 0) ? item.customW : Round(44 * scale)
                ih := (item.customH > 0) ? item.customH : Round(44 * scale)

                if (item.pBitmap) {
                    pDrawBmp := this.GetScaledBitmap(id, item, iw, ih)
                    if (pDrawBmp) {
                        DllCall("gdiplus\GdipDrawImageRectI", "Ptr", pGraphics, "Ptr", pDrawBmp, "Int", item.relX, "Int", item.relY, "Int", iw, "Int", ih)
                    }
                } else if (item.fallbackText != "") {
                    this.DrawFallbackLabel(pGraphics, item.fallbackText, item.relX, item.relY, iw, ih, scale)
                }
            }

            DllCall("gdiplus\GdipDeleteGraphics", "Ptr", pGraphics)
        }

        ptDst := Buffer(8, 0)
        NumPut("Int", RcState.canvasX, ptDst, 0)
        NumPut("Int", RcState.canvasY, ptDst, 4)

        szWnd := Buffer(8, 0)
        NumPut("Int", RcState.canvasW, szWnd, 0)
        NumPut("Int", RcState.canvasH, szWnd, 4)

        ptSrc := Buffer(8, 0)

        blend := Buffer(4, 0)
        NumPut("UChar", 0,   blend, 0) ; AC_SRC_OVER
        NumPut("UChar", 0,   blend, 1)
        NumPut("UChar", 255, blend, 2) ; SourceConstantAlpha = 255 (启用逐像素 Alpha)
        NumPut("UChar", 1,   blend, 3) ; AC_SRC_ALPHA

        ; ULW_ALPHA = 0x00000002
        DllCall("User32\UpdateLayeredWindow"
            , "Ptr",  RcState.gui.Hwnd
            , "Ptr",  hdcScreen
            , "Ptr",  ptDst
            , "Ptr",  szWnd
            , "Ptr",  hdcMem
            , "Ptr",  ptSrc
            , "UInt", 0
            , "Ptr",  blend
            , "UInt", 0x00000002)

        DllCall("Gdi32\SelectObject", "Ptr", hdcMem, "Ptr", obm)
        DllCall("Gdi32\DeleteObject", "Ptr", hbm)
        DllCall("Gdi32\DeleteDC", "Ptr", hdcMem)
        DllCall("User32\ReleaseDC", "Ptr", 0, "Ptr", hdcScreen)
    }

    ; --- 物理级强制置顶显示紧贴矩形画布 ---
    static DisplayCanvas() {
        RcLayout.UpdateLayout()
        if (RcState.canvasW <= 0 || RcState.canvasH <= 0)
            return

        this.RenderCanvas()
        RcState.gui.Show("x" RcState.canvasX " y" RcState.canvasY " w" RcState.canvasW " h" RcState.canvasH " NoActivate")
        try WinSetAlwaysOnTop(1, RcState.gui)
        DllCall("User32\SetWindowPos", "Ptr", RcState.gui.Hwnd, "Ptr", -1, "Int", RcState.canvasX, "Int", RcState.canvasY, "Int", RcState.canvasW, "Int", RcState.canvasH, "UInt", 0x0010)
    }
}
