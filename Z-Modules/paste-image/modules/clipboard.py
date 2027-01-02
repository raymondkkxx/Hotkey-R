# -*- coding: utf-8 -*-
"""
Windows clipboard image snapshot reader.
Priority: CF_HDROP image files -> registered "PNG" -> CF_DIBV5 -> CF_DIB -> CF_BITMAP.
"""

from __future__ import annotations

import ctypes
import io
from pathlib import Path

from .config import (
    BI_RGB,
    BITMAP,
    BITMAPINFOHEADER,
    CF_BITMAP,
    CF_DIB,
    CF_DIBV5,
    CF_HDROP,
    CF_PNG,
    IMAGE_EXTENSIONS,
    PNG_SIGNATURE,
    gdi32,
    kernel32,
    shell32,
    user32,
)
from .png_codec import dib_bytes_to_png, get_png_dimensions


def _read_global_handle_bytes(h_data: int) -> bytes:
    if not h_data:
        return b""
    size = kernel32.GlobalSize(h_data)
    if size <= 0:
        return b""
    ptr = kernel32.GlobalLock(h_data)
    if not ptr:
        return b""
    try:
        return ctypes.string_at(ptr, size)
    finally:
        kernel32.GlobalUnlock(h_data)


def _read_cf_bitmap_as_dib(h_bmp: int) -> bytes:
    if not h_bmp:
        return b""
    bmp = BITMAP()
    if not gdi32.GetObjectW(h_bmp, ctypes.sizeof(BITMAP), ctypes.byref(bmp)):
        return b""
    w = int(bmp.bmWidth)
    h = abs(int(bmp.bmHeight))
    if w <= 0 or h <= 0:
        return b""

    bih = BITMAPINFOHEADER()
    bih.biSize = ctypes.sizeof(BITMAPINFOHEADER)
    bih.biWidth = w
    bih.biHeight = -h
    bih.biPlanes = 1
    bih.biBitCount = 32
    bih.biCompression = BI_RGB

    pixel_buf = ctypes.create_string_buffer(w * h * 4)
    hdc = user32.GetDC(0)
    try:
        rows = gdi32.GetDIBits(hdc, h_bmp, 0, h, pixel_buf, ctypes.byref(bih), 0)
    finally:
        user32.ReleaseDC(0, hdc)
    if not rows:
        return b""
    return bytes(bih) + pixel_buf.raw


def read_clipboard_payload(compress_level: int = 1, raw_png_passthrough: bool = True) -> dict:
    """
    Snapshot clipboard image content before opening any Save dialog.
    Returns one of:
      {"kind": "files", "paths": [Path, ...]}
      {"kind": "image", "png_bytes": bytes, "width": int, "height": int, "source_fmt": str}
      {"kind": "empty", "reason": str}
    """
    opened = False
    for _ in range(15):
        if user32.OpenClipboard(0):
            opened = True
            break
        kernel32.Sleep(20)

    if not opened:
        return {"kind": "empty", "reason": "剪贴板正被其他程序占用，请稍后重试"}

    raw_png = b""
    dib_bytes = b""
    dib_fmt = ""
    hdrop_paths: list[Path] = []

    try:
        # 1. Check CF_HDROP first (preserves exact source image files)
        if user32.IsClipboardFormatAvailable(CF_HDROP):
            h_drop = user32.GetClipboardData(CF_HDROP)
            if h_drop:
                count = shell32.DragQueryFileW(h_drop, 0xFFFFFFFF, None, 0)
                for i in range(count):
                    needed = shell32.DragQueryFileW(h_drop, i, None, 0)
                    if needed > 0:
                        buf = ctypes.create_unicode_buffer(needed + 1)
                        shell32.DragQueryFileW(h_drop, i, buf, needed + 1)
                        p = Path(buf.value)
                        if p.is_file() and p.suffix.lower() in IMAGE_EXTENSIONS:
                            hdrop_paths.append(p)

        if not hdrop_paths:
            # 2. Prefer registered "PNG" clipboard format (lossless raw PNG stream with alpha)
            if CF_PNG and user32.IsClipboardFormatAvailable(CF_PNG):
                data = _read_global_handle_bytes(user32.GetClipboardData(CF_PNG))
                if data.startswith(PNG_SIGNATURE):
                    raw_png = data

            # 3. Fallback to CF_DIBV5 -> CF_DIB
            if not raw_png and user32.IsClipboardFormatAvailable(CF_DIBV5):
                dib_bytes = _read_global_handle_bytes(user32.GetClipboardData(CF_DIBV5))
                if len(dib_bytes) >= 40:
                    dib_fmt = "CF_DIBV5"

            if not raw_png and not dib_bytes and user32.IsClipboardFormatAvailable(CF_DIB):
                dib_bytes = _read_global_handle_bytes(user32.GetClipboardData(CF_DIB))
                if len(dib_bytes) >= 40:
                    dib_fmt = "CF_DIB"

            # 4. Last resort: CF_BITMAP handle read via GetDIBits
            if not raw_png and not dib_bytes and user32.IsClipboardFormatAvailable(CF_BITMAP):
                bmp_dib = _read_cf_bitmap_as_dib(user32.GetClipboardData(CF_BITMAP))
                if len(bmp_dib) >= 40:
                    dib_bytes = bmp_dib
                    dib_fmt = "CF_BITMAP"
    finally:
        user32.CloseClipboard()

    if hdrop_paths:
        return {"kind": "files", "paths": hdrop_paths}

    if raw_png:
        w, h = get_png_dimensions(raw_png)
        if raw_png_passthrough:
            return {"kind": "image", "png_bytes": raw_png, "width": w, "height": h, "source_fmt": "PNG"}
        try:
            from PIL import Image

            with Image.open(io.BytesIO(raw_png)) as im:
                im.load()
                icc = im.info.get("icc_profile")
                out = io.BytesIO()
                kwargs = {"format": "PNG", "compress_level": max(0, min(9, int(compress_level)))}
                if icc:
                    kwargs["icc_profile"] = icc
                im.save(out, **kwargs)
                return {
                    "kind": "image",
                    "png_bytes": out.getvalue(),
                    "width": im.width,
                    "height": im.height,
                    "source_fmt": "PNG",
                }
        except Exception:
            return {"kind": "image", "png_bytes": raw_png, "width": w, "height": h, "source_fmt": "PNG"}

    if dib_bytes:
        try:
            png_bytes, w, h = dib_bytes_to_png(dib_bytes, compress_level=compress_level)
            return {"kind": "image", "png_bytes": png_bytes, "width": w, "height": h, "source_fmt": dib_fmt}
        except Exception as exc:
            return {"kind": "empty", "reason": f"解析剪贴板图片失败: {exc}"}

    return {"kind": "empty", "reason": "剪贴板中没有有效图片或图片文件"}