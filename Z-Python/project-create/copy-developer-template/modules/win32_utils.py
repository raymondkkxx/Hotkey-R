# -*- coding: utf-8 -*-
"""
64-bit Win32 API Utilities:
- Strict single-instance Windows Named Mutex guard
- CF_HDROP clipboard file writer
- Console visibility helper
- Cursor, monitor work-area, and window foreground activation
"""

import atexit
import ctypes
import os
import struct
import time
from ctypes import wintypes
from typing import List, Tuple

GMEM_MOVEABLE = 0x0002
GMEM_ZEROINIT = 0x0040
GHND = GMEM_MOVEABLE | GMEM_ZEROINIT
CF_HDROP = 15
DROPEFFECT_COPY = 1
SW_HIDE = 0
ERROR_ALREADY_EXISTS = 183

kernel32 = ctypes.WinDLL("kernel32", use_last_error=True)
user32 = ctypes.WinDLL("user32", use_last_error=True)


class MONITORINFOEXW(ctypes.Structure):
    _fields_ = [
        ("cbSize", wintypes.DWORD),
        ("rcMonitor", wintypes.RECT),
        ("rcWork", wintypes.RECT),
        ("dwFlags", wintypes.DWORD),
        ("szDevice", wintypes.WCHAR * 32),
    ]


# Explicit 64-bit pointer signatures
kernel32.CreateMutexW.argtypes = [wintypes.LPVOID, wintypes.BOOL, wintypes.LPCWSTR]
kernel32.CreateMutexW.restype = wintypes.HANDLE

kernel32.CloseHandle.argtypes = [wintypes.HANDLE]
kernel32.CloseHandle.restype = wintypes.BOOL

kernel32.GetCurrentThreadId.argtypes = []
kernel32.GetCurrentThreadId.restype = wintypes.DWORD

kernel32.GlobalAlloc.argtypes = [wintypes.UINT, ctypes.c_size_t]
kernel32.GlobalAlloc.restype = wintypes.HGLOBAL

kernel32.GlobalLock.argtypes = [wintypes.HGLOBAL]
kernel32.GlobalLock.restype = ctypes.c_void_p

kernel32.GlobalUnlock.argtypes = [wintypes.HGLOBAL]
kernel32.GlobalUnlock.restype = wintypes.BOOL

kernel32.GlobalFree.argtypes = [wintypes.HGLOBAL]
kernel32.GlobalFree.restype = wintypes.HGLOBAL

kernel32.GetConsoleWindow.argtypes = []
kernel32.GetConsoleWindow.restype = wintypes.HWND

kernel32.GetConsoleProcessList.argtypes = [ctypes.POINTER(wintypes.DWORD), wintypes.DWORD]
kernel32.GetConsoleProcessList.restype = wintypes.DWORD

user32.ShowWindow.argtypes = [wintypes.HWND, ctypes.c_int]
user32.ShowWindow.restype = wintypes.BOOL

user32.OpenClipboard.argtypes = [wintypes.HWND]
user32.OpenClipboard.restype = wintypes.BOOL

user32.EmptyClipboard.argtypes = []
user32.EmptyClipboard.restype = wintypes.BOOL

user32.SetClipboardData.argtypes = [wintypes.UINT, wintypes.HANDLE]
user32.SetClipboardData.restype = wintypes.HANDLE

user32.CloseClipboard.argtypes = []
user32.CloseClipboard.restype = wintypes.BOOL

user32.RegisterClipboardFormatW.argtypes = [wintypes.LPCWSTR]
user32.RegisterClipboardFormatW.restype = wintypes.UINT

user32.GetCursorPos.argtypes = [ctypes.POINTER(wintypes.POINT)]
user32.GetCursorPos.restype = wintypes.BOOL

user32.MonitorFromPoint.argtypes = [wintypes.POINT, wintypes.DWORD]
user32.MonitorFromPoint.restype = wintypes.HMONITOR

user32.GetMonitorInfoW.argtypes = [wintypes.HMONITOR, ctypes.POINTER(MONITORINFOEXW)]
user32.GetMonitorInfoW.restype = wintypes.BOOL

user32.GetForegroundWindow.argtypes = []
user32.GetForegroundWindow.restype = wintypes.HWND

user32.GetWindowThreadProcessId.argtypes = [wintypes.HWND, ctypes.POINTER(wintypes.DWORD)]
user32.GetWindowThreadProcessId.restype = wintypes.DWORD

user32.AttachThreadInput.argtypes = [wintypes.DWORD, wintypes.DWORD, wintypes.BOOL]
user32.AttachThreadInput.restype = wintypes.BOOL

user32.BringWindowToTop.argtypes = [wintypes.HWND]
user32.BringWindowToTop.restype = wintypes.BOOL

user32.SetForegroundWindow.argtypes = [wintypes.HWND]
user32.SetForegroundWindow.restype = wintypes.BOOL

_instance_mutex = None


def acquire_single_instance_mutex(mutex_name: str) -> bool:
    """Acquire a process-lifetime named mutex. Returns False if another instance is running."""
    global _instance_mutex
    if _instance_mutex:
        return True

    handle = kernel32.CreateMutexW(None, True, mutex_name)
    last_err = ctypes.get_last_error()
    if not handle:
        return False
    if last_err == ERROR_ALREADY_EXISTS:
        kernel32.CloseHandle(handle)
        return False

    _instance_mutex = handle
    return True


def release_single_instance_mutex() -> None:
    global _instance_mutex
    if _instance_mutex:
        kernel32.CloseHandle(_instance_mutex)
        _instance_mutex = None


atexit.register(release_single_instance_mutex)


def force_foreground_window(hwnd: int) -> None:
    """Bring an existing Qt/Win32 window reliably to the foreground."""
    if not hwnd:
        return
    cur_thread = kernel32.GetCurrentThreadId()
    fg_hwnd = user32.GetForegroundWindow()
    fg_thread = user32.GetWindowThreadProcessId(fg_hwnd, None) if fg_hwnd else 0

    if fg_thread and fg_thread != cur_thread:
        user32.AttachThreadInput(cur_thread, fg_thread, True)
    try:
        user32.ShowWindow(hwnd, 9)
        user32.BringWindowToTop(hwnd)
        user32.SetForegroundWindow(hwnd)
    finally:
        if fg_thread and fg_thread != cur_thread:
            user32.AttachThreadInput(cur_thread, fg_thread, False)


def hide_console_window(only_if_sole_process: bool = False) -> None:
    """Hide attached console window (skipping shared interactive test consoles when requested)."""
    hwnd = kernel32.GetConsoleWindow()
    if not hwnd:
        return
    if only_if_sole_process:
        pids = (wintypes.DWORD * 4)()
        count = kernel32.GetConsoleProcessList(pids, 4)
        if count > 1:
            return
    user32.ShowWindow(hwnd, SW_HIDE)


def get_cursor_pos() -> Tuple[int, int]:
    pt = wintypes.POINT()
    if user32.GetCursorPos(ctypes.byref(pt)):
        return int(pt.x), int(pt.y)
    return 0, 0


def get_work_area_for_point(x: int, y: int) -> Tuple[int, int, int, int]:
    pt = wintypes.POINT(x, y)
    hmon = user32.MonitorFromPoint(pt, 2)
    mi = MONITORINFOEXW()
    mi.cbSize = ctypes.sizeof(MONITORINFOEXW)
    if user32.GetMonitorInfoW(hmon, ctypes.byref(mi)):
        rc = mi.rcWork
        return int(rc.left), int(rc.top), int(rc.right), int(rc.bottom)
    return 0, 0, 1920, 1080


def set_clipboard_files(file_paths: List[str]) -> bool:
    """Write file/folder paths to the Windows Clipboard as CF_HDROP (copy mode)."""
    if not file_paths:
        return False

    path_bytes = bytearray()
    for path in file_paths:
        abs_path = os.path.abspath(path)
        path_bytes.extend(abs_path.encode("utf-16le"))
        path_bytes.extend(b"\x00\x00")
    path_bytes.extend(b"\x00\x00")

    dropfiles_header = struct.pack("<IIIII", 20, 0, 0, 0, 1)
    total_data = dropfiles_header + bytes(path_bytes)

    h_drop = kernel32.GlobalAlloc(GHND, len(total_data))
    if not h_drop:
        return False

    p_drop = kernel32.GlobalLock(h_drop)
    if not p_drop:
        kernel32.GlobalFree(h_drop)
        return False

    ctypes.memmove(p_drop, total_data, len(total_data))
    kernel32.GlobalUnlock(h_drop)

    h_effect = None
    cf_effect = user32.RegisterClipboardFormatW("Preferred DropEffect")
    if cf_effect:
        h_effect = kernel32.GlobalAlloc(GHND, 4)
        if h_effect:
            p_effect = kernel32.GlobalLock(h_effect)
            if p_effect:
                ctypes.memmove(p_effect, struct.pack("<I", DROPEFFECT_COPY), 4)
                kernel32.GlobalUnlock(h_effect)

    opened = False
    for _ in range(20):
        if user32.OpenClipboard(None):
            opened = True
            break
        time.sleep(0.04)

    if not opened:
        kernel32.GlobalFree(h_drop)
        if h_effect:
            kernel32.GlobalFree(h_effect)
        return False

    try:
        user32.EmptyClipboard()
        if not user32.SetClipboardData(CF_HDROP, h_drop):
            kernel32.GlobalFree(h_drop)
            return False

        if h_effect and cf_effect:
            if not user32.SetClipboardData(cf_effect, h_effect):
                kernel32.GlobalFree(h_effect)

        return True
    finally:
        user32.CloseClipboard()
