# -*- coding: utf-8 -*-
"""
Strictly-typed Win32 API bindings, single-instance mutex guard,
screenshot overlay detection, Alt+; hotkey dispatch, and Plan-C standalone
tabbed Chrome window (--new-window) launch & HWND-locked auto-paste engine.
"""

from __future__ import annotations

import os
import sys
import time
import shutil
import socket
import atexit
import winreg
import ctypes
import threading
import webbrowser
import subprocess
from ctypes import wintypes
from pathlib import Path

from .config_store import PORT, LENS_URL, MUTEX_NAME, log
from .qt_compat import g_bridge

# ------------------------------------------------------------------------------
# 1. Strictly-Typed Win32 API Bindings
# ------------------------------------------------------------------------------
kernel32 = ctypes.WinDLL("kernel32", use_last_error=True)
user32 = ctypes.WinDLL("user32", use_last_error=True)

WNDENUMPROC = ctypes.WINFUNCTYPE(wintypes.BOOL, wintypes.HWND, wintypes.LPARAM)

kernel32.CreateMutexW.argtypes = [wintypes.LPVOID, wintypes.BOOL, wintypes.LPCWSTR]
kernel32.CreateMutexW.restype = wintypes.HANDLE
kernel32.CloseHandle.argtypes = [wintypes.HANDLE]
kernel32.CloseHandle.restype = wintypes.BOOL
kernel32.GetCurrentThreadId.argtypes = []
kernel32.GetCurrentThreadId.restype = wintypes.DWORD
kernel32.OpenProcess.argtypes = [wintypes.DWORD, wintypes.BOOL, wintypes.DWORD]
kernel32.OpenProcess.restype = wintypes.HANDLE
kernel32.QueryFullProcessImageNameW.argtypes = [
    wintypes.HANDLE, wintypes.DWORD, wintypes.LPWSTR, ctypes.POINTER(wintypes.DWORD)
]
kernel32.QueryFullProcessImageNameW.restype = wintypes.BOOL

user32.GetClipboardSequenceNumber.argtypes = []
user32.GetClipboardSequenceNumber.restype = wintypes.DWORD
user32.GetCursorPos.argtypes = [ctypes.POINTER(wintypes.POINT)]
user32.GetCursorPos.restype = wintypes.BOOL
user32.GetAsyncKeyState.argtypes = [ctypes.c_int]
user32.GetAsyncKeyState.restype = ctypes.c_short
user32.MapVirtualKeyW.argtypes = [wintypes.UINT, wintypes.UINT]
user32.MapVirtualKeyW.restype = wintypes.UINT
user32.keybd_event.argtypes = [wintypes.BYTE, wintypes.BYTE, wintypes.DWORD, ctypes.c_size_t]
user32.keybd_event.restype = None
user32.EnumWindows.argtypes = [WNDENUMPROC, wintypes.LPARAM]
user32.EnumWindows.restype = wintypes.BOOL
user32.IsWindow.argtypes = [wintypes.HWND]
user32.IsWindow.restype = wintypes.BOOL
user32.IsWindowVisible.argtypes = [wintypes.HWND]
user32.IsWindowVisible.restype = wintypes.BOOL
user32.IsIconic.argtypes = [wintypes.HWND]
user32.IsIconic.restype = wintypes.BOOL
user32.ShowWindow.argtypes = [wintypes.HWND, ctypes.c_int]
user32.ShowWindow.restype = wintypes.BOOL
user32.GetWindowRect.argtypes = [wintypes.HWND, ctypes.POINTER(wintypes.RECT)]
user32.GetWindowRect.restype = wintypes.BOOL
user32.GetWindow.argtypes = [wintypes.HWND, wintypes.UINT]
user32.GetWindow.restype = wintypes.HWND
user32.GetWindowTextLengthW.argtypes = [wintypes.HWND]
user32.GetWindowTextLengthW.restype = ctypes.c_int
user32.GetWindowTextW.argtypes = [wintypes.HWND, wintypes.LPWSTR, ctypes.c_int]
user32.GetWindowTextW.restype = ctypes.c_int
user32.GetClassNameW.argtypes = [wintypes.HWND, wintypes.LPWSTR, ctypes.c_int]
user32.GetClassNameW.restype = ctypes.c_int
user32.GetForegroundWindow.argtypes = []
user32.GetForegroundWindow.restype = wintypes.HWND
user32.SetForegroundWindow.argtypes = [wintypes.HWND]
user32.SetForegroundWindow.restype = wintypes.BOOL
user32.BringWindowToTop.argtypes = [wintypes.HWND]
user32.BringWindowToTop.restype = wintypes.BOOL
user32.GetWindowThreadProcessId.argtypes = [wintypes.HWND, ctypes.POINTER(wintypes.DWORD)]
user32.GetWindowThreadProcessId.restype = wintypes.DWORD
user32.AttachThreadInput.argtypes = [wintypes.DWORD, wintypes.DWORD, wintypes.BOOL]
user32.AttachThreadInput.restype = wintypes.BOOL

_g_mutex = None


# ------------------------------------------------------------------------------
# 2. Single-Instance Mutex Guard
# ------------------------------------------------------------------------------
def enforce_single_instance():
    global _g_mutex
    try:
        with socket.create_connection(("127.0.0.1", PORT), timeout=0.25) as s:
            s.sendall(b"GET /ping HTTP/1.1\r\nHost: 127.0.0.1\r\nConnection: close\r\n\r\n")
            if b"OK" in s.recv(512):
                log(f"[Notice] lens_server is ALREADY running on port {PORT}. Exiting duplicate instance.")
                sys.exit(0)
    except Exception:
        pass

    _g_mutex = kernel32.CreateMutexW(None, True, MUTEX_NAME)
    if ctypes.get_last_error() == 183:
        log("[Notice] Another process holds the mutex. Exiting duplicate instance.")
        sys.exit(0)

    atexit.register(cleanup_mutex)


def cleanup_mutex():
    global _g_mutex
    if _g_mutex:
        try:
            kernel32.CloseHandle(_g_mutex)
        except Exception:
            pass
        _g_mutex = None


# ------------------------------------------------------------------------------
# 3. Window Introspection & Hotkey Simulation
# ------------------------------------------------------------------------------
def get_process_exe_name_by_hwnd(hwnd: int) -> str:
    try:
        if not hwnd:
            return ""
        pid = wintypes.DWORD(0)
        user32.GetWindowThreadProcessId(hwnd, ctypes.byref(pid))
        if not pid.value:
            return ""
        h_proc = kernel32.OpenProcess(0x1000, False, pid.value)  # PROCESS_QUERY_LIMITED_INFORMATION
        if not h_proc:
            return ""
        try:
            buf_len = wintypes.DWORD(512)
            buf = ctypes.create_unicode_buffer(512)
            if kernel32.QueryFullProcessImageNameW(h_proc, 0, buf, ctypes.byref(buf_len)):
                return Path(buf.value).name.lower()
        finally:
            kernel32.CloseHandle(h_proc)
    except Exception:
        pass
    return ""


def is_screenshot_overlay_active() -> bool:
    """Detect if Snipaste / PixPin / Windows Snipping Tool overlay is currently foreground."""
    fg = user32.GetForegroundWindow()
    exe_name = get_process_exe_name_by_hwnd(fg)
    return exe_name in (
        "snipaste.exe",
        "pixpin.exe",
        "snippingtool.exe",
        "snippingtoolapp.exe",
        "screenclippinghost.exe",
    )


def trigger_alt_semicolon_hotkey():
    """Send Alt + ; (VK_MENU 0x12 + VK_OEM_1 0xBA) using hardware scan codes."""
    try:
        VK_MENU = 0x12
        VK_OEM_1 = 0xBA
        KEYEVENTF_KEYUP = 0x0002

        scan_alt = user32.MapVirtualKeyW(VK_MENU, 0) & 0xFF
        scan_semi = user32.MapVirtualKeyW(VK_OEM_1, 0) & 0xFF

        user32.keybd_event(VK_MENU, scan_alt, 0, 0)
        time.sleep(0.025)
        user32.keybd_event(VK_OEM_1, scan_semi, 0, 0)
        time.sleep(0.035)
        user32.keybd_event(VK_OEM_1, scan_semi, KEYEVENTF_KEYUP, 0)
        time.sleep(0.025)
        user32.keybd_event(VK_MENU, scan_alt, KEYEVENTF_KEYUP, 0)
    except Exception as e:
        log(f"trigger_alt_semicolon_hotkey error: {e}")


# ------------------------------------------------------------------------------
# 4. Plan-C Dedicated Tabbed Chrome Window Launch & Auto-Paste
# ------------------------------------------------------------------------------
def resolve_chrome_exe() -> str:
    reg_targets = [
        (winreg.HKEY_CURRENT_USER, r"Software\Microsoft\Windows\CurrentVersion\App Paths\chrome.exe"),
        (winreg.HKEY_LOCAL_MACHINE, r"SOFTWARE\Microsoft\Windows\CurrentVersion\App Paths\chrome.exe"),
    ]
    for root, subkey in reg_targets:
        try:
            with winreg.OpenKey(root, subkey) as k:
                val, _ = winreg.QueryValueEx(k, "")
                clean_val = str(val).strip().strip('"')
                if clean_val and Path(clean_val).is_file():
                    return clean_val
        except Exception:
            pass

    candidates = [
        Path(r"C:\Program Files\Google\Chrome\Application\chrome.exe"),
        Path(r"C:\Program Files (x86)\Google\Chrome\Application\chrome.exe"),
        Path(os.environ.get("LOCALAPPDATA", "")) / "Google" / "Chrome" / "Application" / "chrome.exe",
        Path(os.environ.get("ProgramFiles", "")) / "Google" / "Chrome" / "Application" / "chrome.exe",
        Path(os.environ.get("ProgramFiles(x86)", "")) / "Google" / "Chrome" / "Application" / "chrome.exe",
    ]
    for c in candidates:
        if str(c) and c.is_file():
            return str(c)

    which_chrome = shutil.which("chrome") or shutil.which("chrome.exe")
    if which_chrome and Path(which_chrome).is_file():
        return which_chrome

    edge_candidates = [
        Path(r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"),
        Path(r"C:\Program Files\Microsoft\Edge\Application\msedge.exe"),
        Path(os.environ.get("LOCALAPPDATA", "")) / "Microsoft" / "Edge" / "Application" / "msedge.exe",
    ]
    for c in edge_candidates:
        if str(c) and c.is_file():
            return str(c)

    return ""


def _get_win_title(hwnd: int) -> str:
    length = user32.GetWindowTextLengthW(hwnd)
    if length <= 0:
        return ""
    buf = ctypes.create_unicode_buffer(length + 1)
    user32.GetWindowTextW(hwnd, buf, length + 1)
    return buf.value.strip()


def _get_win_class(hwnd: int) -> str:
    buf = ctypes.create_unicode_buffer(256)
    user32.GetClassNameW(hwnd, buf, 256)
    return buf.value


def _enum_chromium_top_hwnds() -> set[int]:
    found = set()

    def enum_cb(hwnd, lparam):
        if not user32.IsWindowVisible(hwnd):
            return True
        if _get_win_class(hwnd) != "Chrome_WidgetWin_1":
            return True
        owner = user32.GetWindow(hwnd, 4)  # GW_OWNER
        if owner and user32.IsWindowVisible(owner):
            return True
        exe_name = get_process_exe_name_by_hwnd(hwnd)
        if exe_name:
            if exe_name not in ("chrome.exe", "msedge.exe"):
                return True
        else:
            t_low = _get_win_title(hwnd).lower()
            if not any(tok in t_low for tok in ("chrome", "edge", "google", "lens", "new tab", "新标签页")):
                return True
        rect = wintypes.RECT()
        if user32.GetWindowRect(hwnd, ctypes.byref(rect)):
            if (rect.right - rect.left) >= 200 and (rect.bottom - rect.top) >= 150:
                found.add(int(hwnd))
        return True

    user32.EnumWindows(WNDENUMPROC(enum_cb), 0)
    return found


def _bring_window_foreground(hwnd: int):
    if not hwnd or not user32.IsWindow(hwnd):
        return
    try:
        if user32.IsIconic(hwnd):
            user32.ShowWindow(hwnd, 9)  # SW_RESTORE
        cur_thread = kernel32.GetCurrentThreadId()
        fg_hwnd = user32.GetForegroundWindow()
        fg_thread = user32.GetWindowThreadProcessId(fg_hwnd, None) if fg_hwnd else 0
        if fg_thread and fg_thread != cur_thread:
            user32.AttachThreadInput(cur_thread, fg_thread, True)
        user32.BringWindowToTop(hwnd)
        user32.SetForegroundWindow(hwnd)
        if fg_thread and fg_thread != cur_thread:
            user32.AttachThreadInput(cur_thread, fg_thread, False)
    except Exception as e:
        log(f"_bring_window_foreground warning: {e}")


def _send_ctrl_v():
    VK_CONTROL = 0x11
    VK_V = 0x56
    KEYEVENTF_KEYUP = 0x0002

    scan_ctrl = user32.MapVirtualKeyW(VK_CONTROL, 0) & 0xFF
    scan_v = user32.MapVirtualKeyW(VK_V, 0) & 0xFF

    user32.keybd_event(VK_CONTROL, scan_ctrl, 0, 0)
    time.sleep(0.02)
    user32.keybd_event(VK_V, scan_v, 0, 0)
    time.sleep(0.05)
    user32.keybd_event(VK_V, scan_v, KEYEVENTF_KEYUP, 0)
    time.sleep(0.02)
    user32.keybd_event(VK_CONTROL, scan_ctrl, KEYEVENTF_KEYUP, 0)


def _is_initial_lens_title(title: str) -> bool:
    low = title.lower()
    if not low:
        return True
    if "new tab" in low or "新标签页" in low:
        return True
    if "lens.google.com" in low:
        return True
    if low in ("google", "google - google chrome", "google lens", "google lens - google chrome"):
        return True
    if low.startswith("google search") or low.startswith("google 搜索"):
        return True
    return False


def _wait_new_window_and_paste(existing_hwnds: set[int], min_delay_sec: float = 1.15):
    try:
        start_t = time.monotonic()
        new_hwnd = 0

        detect_deadline = start_t + 8.0
        while time.monotonic() < detect_deadline:
            cur_hwnds = _enum_chromium_top_hwnds()
            diff = cur_hwnds - existing_hwnds
            if diff:
                picked = 0
                for h in diff:
                    t = _get_win_title(h).lower()
                    if "google" in t or "lens" in t:
                        picked = h
                        break
                new_hwnd = picked or next(iter(diff))
                break
            time.sleep(0.08)

        if not new_hwnd or not user32.IsWindow(new_hwnd):
            log("[PlanC] Timed out waiting for new Chrome window; aborting auto-paste.")
            g_bridge.show_toast_signal.emit(
                "未检测到新 Chrome 窗口，图片已在剪贴板就绪",
                2200,
                "error",
            )
            return

        load_deadline = time.monotonic() + 6.0
        while time.monotonic() < load_deadline:
            if not user32.IsWindow(new_hwnd):
                return
            t = _get_win_title(new_hwnd).lower()
            elapsed = time.monotonic() - start_t
            if ("google" in t or "lens" in t) and elapsed >= min_delay_sec:
                break
            time.sleep(0.12)

        if not user32.IsWindow(new_hwnd):
            return

        _bring_window_foreground(new_hwnd)
        time.sleep(0.55)

        initial_title = _get_win_title(new_hwnd)

        for attempt in range(4):
            if not user32.IsWindow(new_hwnd):
                return
            _bring_window_foreground(new_hwnd)
            time.sleep(0.08)
            _send_ctrl_v()
            time.sleep(0.45)

            if not user32.IsWindow(new_hwnd):
                return
            cur_title = _get_win_title(new_hwnd)
            if cur_title and cur_title != initial_title and not _is_initial_lens_title(cur_title):
                log(f"[PlanC] Paste succeeded on attempt {attempt + 1} (title={cur_title!r})")
                return
    except Exception as e:
        log(f"_wait_new_window_and_paste error: {e}")


def launch_lens_new_window_and_paste(min_delay_sec: float = 1.15):
    existing_hwnds = _enum_chromium_top_hwnds()
    chrome_exe = resolve_chrome_exe()

    if chrome_exe:
        try:
            log(f"[PlanC] Launching standalone tabbed window: {chrome_exe} --new-window {LENS_URL}")
            subprocess.Popen([chrome_exe, "--new-window", LENS_URL], close_fds=True)
        except Exception as e:
            log(f"launch_lens_new_window_and_paste Popen failed: {e}")
            webbrowser.open(LENS_URL, new=1)
    else:
        log("[PlanC] Chrome/Edge executable not found; falling back to default browser.")
        try:
            webbrowser.open(LENS_URL, new=1)
        except Exception:
            os.startfile(LENS_URL)

    threading.Thread(
        target=_wait_new_window_and_paste,
        args=(existing_hwnds, min_delay_sec),
        daemon=True,
    ).start()