# -*- coding: utf-8 -*-
"""
Independent Monitor Window List Manager for Hotkey-R Project
Path: Z-Modules/window_list_server.py
Port: 127.0.0.1:15058
Architecture: 100% Pure ASCII source code (immune to GBK/ANSI/UTF-8 encoding mismatches).
"""

import os
import sys
import json
import time
import socket
import atexit
import subprocess
import threading
import urllib.request
from pathlib import Path
from http.server import HTTPServer, BaseHTTPRequestHandler

import ctypes
from ctypes import wintypes

PORT = 15058
NOTIFICATION_PORT = 15057
DEFAULT_PANEL_WIDTH = 500
DEFAULT_PANEL_HEIGHT = 809
DEFAULT_TRANSPARENCY = 50      # 0% = pure white opaque, 1%~95% = dark black-gray translucent (5% min opacity)
DEFAULT_SORT_MODE = "recent"   # Default sort: most recently used window order
VALID_SORT_MODES = {"recent", "left_to_right", "app_group"}
INACTIVITY_TIMEOUT_MS = 8000   # Auto-hide after 8 seconds of inactivity

SCRIPT_DIR = Path(__file__).resolve().parent
PROJECT_DIR = SCRIPT_DIR.parent
LOG_FILE = SCRIPT_DIR / "window_list_server.log"
CONFIG_FILE = SCRIPT_DIR / "window_list_config.json"
MUTEX_NAME = "Local\\Raymond_WindowListService_Mutex_15058"

# ------------------------------------------------------------------------------
# 1. Win32 API & Single Instance Guard
# ------------------------------------------------------------------------------
kernel32 = ctypes.WinDLL("kernel32", use_last_error=True)
user32 = ctypes.WinDLL("user32", use_last_error=True)
dwmapi = ctypes.WinDLL("dwmapi", use_last_error=True)
gdi32 = ctypes.WinDLL("gdi32", use_last_error=True)
shell32 = ctypes.WinDLL("shell32", use_last_error=True)

class MONITORINFOEXW(ctypes.Structure):
    _fields_ = [
        ("cbSize", wintypes.DWORD),
        ("rcMonitor", wintypes.RECT),
        ("rcWork", wintypes.RECT),
        ("dwFlags", wintypes.DWORD),
        ("szDevice", wintypes.WCHAR * 32),
    ]

class WINDOWPLACEMENT(ctypes.Structure):
    _fields_ = [
        ("length", wintypes.UINT),
        ("flags", wintypes.UINT),
        ("showCmd", wintypes.UINT),
        ("ptMinPosition", wintypes.POINT),
        ("ptMaxPosition", wintypes.POINT),
        ("rcNormalPosition", wintypes.RECT),
    ]

class ICONINFO(ctypes.Structure):
    _fields_ = [
        ("fIcon", wintypes.BOOL),
        ("xHotspot", wintypes.DWORD),
        ("yHotspot", wintypes.DWORD),
        ("hbmMask", wintypes.HBITMAP),
        ("hbmColor", wintypes.HBITMAP),
    ]

class BITMAP(ctypes.Structure):
    _fields_ = [
        ("bmType", wintypes.LONG),
        ("bmWidth", wintypes.LONG),
        ("bmHeight", wintypes.LONG),
        ("bmWidthBytes", wintypes.LONG),
        ("bmPlanes", wintypes.WORD),
        ("bmBitsPixel", wintypes.WORD),
        ("bmBits", wintypes.LPVOID),
    ]

class BITMAPINFOHEADER(ctypes.Structure):
    _fields_ = [
        ("biSize", wintypes.DWORD),
        ("biWidth", wintypes.LONG),
        ("biHeight", wintypes.LONG),
        ("biPlanes", wintypes.WORD),
        ("biBitCount", wintypes.WORD),
        ("biCompression", wintypes.DWORD),
        ("biSizeImage", wintypes.DWORD),
        ("biXPelsPerMeter", wintypes.LONG),
        ("biYPelsPerMeter", wintypes.LONG),
        ("biClrUsed", wintypes.DWORD),
        ("biClrImportant", wintypes.DWORD),
    ]

WNDENUMPROC = ctypes.WINFUNCTYPE(wintypes.BOOL, wintypes.HWND, wintypes.LPARAM)

kernel32.CreateMutexW.argtypes = [wintypes.LPVOID, wintypes.BOOL, wintypes.LPCWSTR]
kernel32.CreateMutexW.restype = wintypes.HANDLE
kernel32.CloseHandle.argtypes = [wintypes.HANDLE]
kernel32.CloseHandle.restype = wintypes.BOOL
kernel32.OpenProcess.argtypes = [wintypes.DWORD, wintypes.BOOL, wintypes.DWORD]
kernel32.OpenProcess.restype = wintypes.HANDLE
kernel32.QueryFullProcessImageNameW.argtypes = [wintypes.HANDLE, wintypes.DWORD, wintypes.LPWSTR, ctypes.POINTER(wintypes.DWORD)]
kernel32.QueryFullProcessImageNameW.restype = wintypes.BOOL
kernel32.GetCurrentThreadId.argtypes = []
kernel32.GetCurrentThreadId.restype = wintypes.DWORD

user32.MonitorFromPoint.argtypes = [wintypes.POINT, wintypes.DWORD]
user32.MonitorFromPoint.restype = wintypes.HMONITOR
user32.MonitorFromWindow.argtypes = [wintypes.HWND, wintypes.DWORD]
user32.MonitorFromWindow.restype = wintypes.HMONITOR
user32.MonitorFromRect.argtypes = [ctypes.POINTER(wintypes.RECT), wintypes.DWORD]
user32.MonitorFromRect.restype = wintypes.HMONITOR
user32.GetMonitorInfoW.argtypes = [wintypes.HMONITOR, ctypes.POINTER(MONITORINFOEXW)]
user32.GetMonitorInfoW.restype = wintypes.BOOL
user32.EnumWindows.argtypes = [WNDENUMPROC, wintypes.LPARAM]
user32.EnumWindows.restype = wintypes.BOOL
user32.IsWindow.argtypes = [wintypes.HWND]
user32.IsWindow.restype = wintypes.BOOL
user32.IsWindowVisible.argtypes = [wintypes.HWND]
user32.IsWindowVisible.restype = wintypes.BOOL
user32.IsIconic.argtypes = [wintypes.HWND]
user32.IsIconic.restype = wintypes.BOOL
user32.IsZoomed.argtypes = [wintypes.HWND]
user32.IsZoomed.restype = wintypes.BOOL
user32.GetWindowTextLengthW.argtypes = [wintypes.HWND]
user32.GetWindowTextLengthW.restype = ctypes.c_int
user32.GetWindowTextW.argtypes = [wintypes.HWND, wintypes.LPWSTR, ctypes.c_int]
user32.GetWindowTextW.restype = ctypes.c_int
user32.GetClassNameW.argtypes = [wintypes.HWND, wintypes.LPWSTR, ctypes.c_int]
user32.GetClassNameW.restype = ctypes.c_int
user32.GetWindowLongPtrW.argtypes = [wintypes.HWND, ctypes.c_int]
user32.GetWindowLongPtrW.restype = ctypes.c_ssize_t
user32.GetWindow.argtypes = [wintypes.HWND, wintypes.UINT]
user32.GetWindow.restype = wintypes.HWND
user32.GetWindowRect.argtypes = [wintypes.HWND, ctypes.POINTER(wintypes.RECT)]
user32.GetWindowRect.restype = wintypes.BOOL
user32.GetWindowPlacement.argtypes = [wintypes.HWND, ctypes.POINTER(WINDOWPLACEMENT)]
user32.GetWindowPlacement.restype = wintypes.BOOL
user32.GetWindowThreadProcessId.argtypes = [wintypes.HWND, ctypes.POINTER(wintypes.DWORD)]
user32.GetWindowThreadProcessId.restype = wintypes.DWORD
user32.GetForegroundWindow.argtypes = []
user32.GetForegroundWindow.restype = wintypes.HWND
user32.SetForegroundWindow.argtypes = [wintypes.HWND]
user32.SetForegroundWindow.restype = wintypes.BOOL
user32.BringWindowToTop.argtypes = [wintypes.HWND]
user32.BringWindowToTop.restype = wintypes.BOOL
user32.ShowWindow.argtypes = [wintypes.HWND, ctypes.c_int]
user32.ShowWindow.restype = wintypes.BOOL
user32.PostMessageW.argtypes = [wintypes.HWND, wintypes.UINT, wintypes.WPARAM, wintypes.LPARAM]
user32.PostMessageW.restype = wintypes.BOOL
user32.SendMessageTimeoutW.argtypes = [wintypes.HWND, wintypes.UINT, wintypes.WPARAM, wintypes.LPARAM, wintypes.UINT, wintypes.UINT, ctypes.POINTER(ctypes.c_size_t)]
user32.SendMessageTimeoutW.restype = ctypes.c_ssize_t
user32.GetClassLongPtrW.argtypes = [wintypes.HWND, ctypes.c_int]
user32.GetClassLongPtrW.restype = ctypes.c_ssize_t
user32.GetIconInfo.argtypes = [wintypes.HICON, ctypes.POINTER(ICONINFO)]
user32.GetIconInfo.restype = wintypes.BOOL
user32.DestroyIcon.argtypes = [wintypes.HICON]
user32.DestroyIcon.restype = wintypes.BOOL
user32.GetDC.argtypes = [wintypes.HWND]
user32.GetDC.restype = wintypes.HDC
user32.ReleaseDC.argtypes = [wintypes.HWND, wintypes.HDC]
user32.ReleaseDC.restype = ctypes.c_int
user32.AttachThreadInput.argtypes = [wintypes.DWORD, wintypes.DWORD, wintypes.BOOL]
user32.AttachThreadInput.restype = wintypes.BOOL
user32.GetCursorPos.argtypes = [ctypes.POINTER(wintypes.POINT)]
user32.GetCursorPos.restype = wintypes.BOOL
user32.SetWindowPos.argtypes = [wintypes.HWND, wintypes.HWND, ctypes.c_int, ctypes.c_int, ctypes.c_int, ctypes.c_int, wintypes.UINT]
user32.SetWindowPos.restype = wintypes.BOOL
user32.GetAsyncKeyState.argtypes = [ctypes.c_int]
user32.GetAsyncKeyState.restype = ctypes.c_short

dwmapi.DwmGetWindowAttribute.argtypes = [wintypes.HWND, wintypes.DWORD, wintypes.LPVOID, wintypes.DWORD]
dwmapi.DwmGetWindowAttribute.restype = ctypes.HRESULT

gdi32.GetObjectW.argtypes = [wintypes.HGDIOBJ, ctypes.c_int, wintypes.LPVOID]
gdi32.GetObjectW.restype = ctypes.c_int
gdi32.GetDIBits.argtypes = [wintypes.HDC, wintypes.HBITMAP, wintypes.UINT, wintypes.UINT, wintypes.LPVOID, ctypes.POINTER(BITMAPINFOHEADER), wintypes.UINT]
gdi32.GetDIBits.restype = ctypes.c_int
gdi32.DeleteObject.argtypes = [wintypes.HGDIOBJ]
gdi32.DeleteObject.restype = wintypes.BOOL

shell32.ExtractIconExW.argtypes = [wintypes.LPCWSTR, ctypes.c_int, ctypes.POINTER(wintypes.HICON), ctypes.POINTER(wintypes.HICON), wintypes.UINT]
shell32.ExtractIconExW.restype = wintypes.UINT

g_mutex = None

def enforce_strict_single_instance():
    global g_mutex
    try:
        with socket.create_connection(("127.0.0.1", PORT), timeout=0.25) as s:
            s.sendall(b"GET /ping HTTP/1.1\r\nHost: 127.0.0.1\r\nConnection: close\r\n\r\n")
            resp = s.recv(512)
            if b"OK" in resp:
                sys.exit(0)
    except Exception:
        pass

    g_mutex = kernel32.CreateMutexW(None, True, MUTEX_NAME)
    if ctypes.get_last_error() == 183:
        sys.exit(0)

enforce_strict_single_instance()

def cleanup_mutex():
    global g_mutex
    if g_mutex:
        kernel32.CloseHandle(g_mutex)
        g_mutex = None

atexit.register(cleanup_mutex)

# ------------------------------------------------------------------------------
# 2. Qt Adaptive Import (PySide6 / PyQt6 / PyQt5)
# ------------------------------------------------------------------------------
try:
    from PySide6 import QtCore, QtGui, QtWidgets
    from PySide6.QtCore import Qt, QTimer, Signal, QSize, QRectF, QRect
    from PySide6.QtWidgets import (
        QApplication, QWidget, QVBoxLayout, QHBoxLayout, QLabel,
        QPushButton, QListWidget, QListWidgetItem, QGraphicsDropShadowEffect,
        QMenu, QComboBox, QLineEdit, QAbstractItemView, QSystemTrayIcon,
        QSlider, QFrame
    )
    from PySide6.QtGui import QIcon, QFont, QCursor, QColor, QPixmap, QImage, QPainter, QBrush
except ImportError:
    try:
        from PyQt6 import QtCore, QtGui, QtWidgets
        from PyQt6.QtCore import Qt, QTimer, pyqtSignal as Signal, QSize, QRectF, QRect
        from PyQt6.QtWidgets import (
            QApplication, QWidget, QVBoxLayout, QHBoxLayout, QLabel,
            QPushButton, QListWidget, QListWidgetItem, QGraphicsDropShadowEffect,
            QMenu, QComboBox, QLineEdit, QAbstractItemView, QSystemTrayIcon,
            QSlider, QFrame
        )
        from PyQt6.QtGui import QIcon, QFont, QCursor, QColor, QPixmap, QImage, QPainter, QBrush
    except ImportError:
        from PyQt5 import QtCore, QtGui, QtWidgets
        from PyQt5.QtCore import Qt, QTimer, pyqtSignal as Signal, QSize, QRectF, QRect
        from PyQt5.QtWidgets import (
            QApplication, QWidget, QVBoxLayout, QHBoxLayout, QLabel,
            QPushButton, QListWidget, QListWidgetItem, QGraphicsDropShadowEffect,
            QMenu, QComboBox, QLineEdit, QAbstractItemView, QSystemTrayIcon,
            QSlider, QFrame
        )
        from PyQt5.QtGui import QIcon, QFont, QCursor, QColor, QPixmap, QImage, QPainter, QBrush

if hasattr(Qt, "WindowType"):
    FLAG_POPUP = Qt.WindowType.FramelessWindowHint | Qt.WindowType.WindowStaysOnTopHint | Qt.WindowType.Tool
    WA_TRANSLUCENT = Qt.WidgetAttribute.WA_TranslucentBackground
    KEY_ESC = Qt.Key.Key_Escape
    KEY_RETURN = Qt.Key.Key_Return
    KEY_ENTER = Qt.Key.Key_Enter
    KEY_DELETE = Qt.Key.Key_Delete
    CONTEXT_CUSTOM = Qt.ContextMenuPolicy.CustomContextMenu
    SCROLL_PER_PIXEL = QAbstractItemView.ScrollMode.ScrollPerPixel
    CURSOR_POINTER = Qt.CursorShape.PointingHandCursor
    CURSOR_SIZEALL = Qt.CursorShape.SizeAllCursor
    CURSOR_HOR = Qt.CursorShape.SizeHorCursor
    CURSOR_VER = Qt.CursorShape.SizeVerCursor
    CURSOR_FDIAG = Qt.CursorShape.SizeFDiagCursor
    CURSOR_BDIAG = Qt.CursorShape.SizeBDiagCursor
    CURSOR_ARROW = Qt.CursorShape.ArrowCursor
    MOUSE_LEFT = Qt.MouseButton.LeftButton
    TRAY_TRIGGER = QSystemTrayIcon.ActivationReason.Trigger
    ORIENT_HORIZONTAL = Qt.Orientation.Horizontal
else:
    FLAG_POPUP = Qt.FramelessWindowHint | Qt.WindowStaysOnTopHint | Qt.Tool
    WA_TRANSLUCENT = Qt.WA_TranslucentBackground
    KEY_ESC = Qt.Key_Escape
    KEY_RETURN = Qt.Key_Return
    KEY_ENTER = Qt.Key_Enter
    KEY_DELETE = Qt.Key_Delete
    CONTEXT_CUSTOM = Qt.CustomContextMenu
    SCROLL_PER_PIXEL = QAbstractItemView.ScrollPerPixel
    CURSOR_POINTER = Qt.PointingHandCursor
    CURSOR_SIZEALL = Qt.SizeAllCursor
    CURSOR_HOR = Qt.SizeHorCursor
    CURSOR_VER = Qt.SizeVerCursor
    CURSOR_FDIAG = Qt.SizeFDiagCursor
    CURSOR_BDIAG = Qt.SizeBDiagCursor
    CURSOR_ARROW = Qt.ArrowCursor
    MOUSE_LEFT = Qt.LeftButton
    TRAY_TRIGGER = QSystemTrayIcon.Trigger
    ORIENT_HORIZONTAL = Qt.Horizontal

# Dual-font helper: Consolas for English/Numbers/Symbols, Microsoft YaHei UI for Chinese fallback
FONT_STYLE_BASE = 'font-family: "Consolas", "Microsoft YaHei UI", monospace;'

# Unified Accent Palette: Black, Rose Red, Dark Orange
PALETTE_BLACK = "#18181B"
PALETTE_BLACK_SUB = "#52525B"
PALETTE_ROSE = "#E11D48"
PALETTE_ROSE_LIGHT = "#FB7185"
PALETTE_ROSE_DEEP = "#BE123C"
PALETTE_ORANGE = "#C2410C"
PALETTE_ORANGE_LIGHT = "#FB923C"
PALETTE_ORANGE_DEEP = "#9A3412"

def make_ui_font(pt_size: float, bold: bool = False) -> QFont:
    f = QFont()
    f.setFamilies(["Consolas", "Microsoft YaHei UI"])
    f.setPointSizeF(pt_size)
    if bold:
        f.setBold(True)
    return f

def clamp_transparency(val: int) -> int:
    try:
        v = int(val)
    except Exception:
        v = DEFAULT_TRANSPARENCY
    # 0% = pure white opaque (#FFFFFF); max 95% = minimum 5% remaining opacity
    return max(0, min(95, v))

def normalize_sort_mode(mode) -> str:
    if isinstance(mode, str) and mode in VALID_SORT_MODES:
        return mode
    return DEFAULT_SORT_MODE

def load_saved_transparency() -> int:
    if CONFIG_FILE.exists():
        try:
            data = json.loads(CONFIG_FILE.read_text(encoding="utf-8"))
            if isinstance(data, dict) and "transparency" in data:
                return clamp_transparency(data["transparency"])
        except Exception:
            pass
    return DEFAULT_TRANSPARENCY

def load_saved_sort_mode() -> str:
    if CONFIG_FILE.exists():
        try:
            data = json.loads(CONFIG_FILE.read_text(encoding="utf-8"))
            if isinstance(data, dict) and "sort_mode" in data:
                return normalize_sort_mode(data["sort_mode"])
        except Exception:
            pass
    return DEFAULT_SORT_MODE

def save_transparency_config(transparency: int):
    try:
        data = {}
        if CONFIG_FILE.exists():
            try:
                old = json.loads(CONFIG_FILE.read_text(encoding="utf-8"))
                if isinstance(old, dict):
                    data = old
            except Exception:
                pass
        data["transparency"] = clamp_transparency(transparency)
        CONFIG_FILE.write_text(json.dumps(data, indent=2, ensure_ascii=False), encoding="utf-8")
    except Exception:
        pass

def save_sort_mode_config(sort_mode: str):
    try:
        data = {}
        if CONFIG_FILE.exists():
            try:
                old = json.loads(CONFIG_FILE.read_text(encoding="utf-8"))
                if isinstance(old, dict):
                    data = old
            except Exception:
                pass
        data["sort_mode"] = normalize_sort_mode(sort_mode)
        CONFIG_FILE.write_text(json.dumps(data, indent=2, ensure_ascii=False), encoding="utf-8")
    except Exception:
        pass

SLOT_ACTIVE_COLORS = {
    "top_left":     PALETTE_ROSE,
    "top_right":    PALETTE_ROSE,
    "bottom_right": PALETTE_ROSE,
    "bottom_left":  PALETTE_ROSE,
    "left":         PALETTE_ROSE,
    "center":       PALETTE_ROSE,
    "right":        PALETTE_ROSE,
    "top":          PALETTE_ROSE,
    "bottom":       PALETTE_ROSE,
    "full":         PALETTE_ORANGE,
}

# ------------------------------------------------------------------------------
# 3. Companion Notification Service Integration (127.0.0.1:15057)
# ------------------------------------------------------------------------------
def send_toast_notification(text: str, duration: int = 1600, tip_type: str = "info", ensure_server: bool = False):
    def _worker():
        payload = json.dumps({
            "text": text,
            "duration": duration,
            "type": tip_type
        }, ensure_ascii=False).encode("utf-8")

        url = f"http://127.0.0.1:{NOTIFICATION_PORT}/toast"
        req = urllib.request.Request(url, data=payload, headers={"Content-Type": "application/json; charset=utf-8"}, method="POST")
        try:
            with urllib.request.urlopen(req, timeout=0.35) as resp:
                if resp.status == 200:
                    return
        except Exception:
            pass

        if ensure_server:
            notif_script = SCRIPT_DIR / "notification_server.py"
            if notif_script.exists():
                pyw = sys.executable
                if pyw.lower().endswith("python.exe"):
                    cand = Path(pyw).with_name("pythonw.exe")
                    if cand.exists():
                        pyw = str(cand)
                creation_flags = getattr(subprocess, "CREATE_NO_WINDOW", 0x08000000)
                try:
                    subprocess.Popen([pyw, str(notif_script)], cwd=str(SCRIPT_DIR), creationflags=creation_flags)
                    time.sleep(0.45)
                    req2 = urllib.request.Request(url, data=payload, headers={"Content-Type": "application/json; charset=utf-8"}, method="POST")
                    with urllib.request.urlopen(req2, timeout=0.5):
                        pass
                except Exception:
                    pass

    threading.Thread(target=_worker, daemon=True).start()


def resolve_tray_icon() -> QIcon:
    candidates = [
        Path(r"C:\Users\raymond\Desktop\Hotkey-R\Z-Resources\photo\windows.png"),
        PROJECT_DIR / "Z-Resources" / "photo" / "windows.png",
        PROJECT_DIR / "photo" / "windows.png",
        SCRIPT_DIR / "windows.png",
    ]
    for p in candidates:
        if p.exists():
            ico = QIcon(str(p))
            if not ico.isNull():
                return ico

    pm = QPixmap(32, 32)
    pm.fill(Qt.GlobalColor.transparent if hasattr(Qt, "GlobalColor") else Qt.transparent)
    painter = QPainter(pm)
    painter.setRenderHint(QPainter.RenderHint.Antialiasing if hasattr(QPainter, "RenderHint") else QPainter.Antialiasing)
    painter.setBrush(QBrush(QColor(PALETTE_BLACK)))
    painter.setPen(Qt.PenStyle.NoPen if hasattr(Qt, "PenStyle") else Qt.NoPen)
    painter.drawRoundedRect(2, 4, 28, 24, 6, 6)
    painter.setBrush(QBrush(QColor(PALETTE_ROSE)))
    painter.drawRoundedRect(5, 10, 10, 6, 2, 2)
    painter.setBrush(QBrush(QColor(PALETTE_ORANGE)))
    painter.drawRoundedRect(17, 10, 10, 6, 2, 2)
    painter.setBrush(QBrush(QColor("#FFFFFF")))
    painter.drawRoundedRect(5, 18, 10, 6, 2, 2)
    painter.drawRoundedRect(17, 18, 10, 6, 2, 2)
    painter.end()
    return QIcon(pm)

# ------------------------------------------------------------------------------
# 4. Win32 Window Inspection, Icon Extraction & Activation Utilities
# ------------------------------------------------------------------------------
IGNORE_CLASSES = {
    "Progman",
    "WorkerW",
    "Shell_TrayWnd",
    "Shell_SecondaryTrayWnd",
    "Windows.UI.Core.CoreWindow",
    "Shell_InputSwitchTopLevelWindow",
    "TopLevelWindowForOverflowXamlIsland",
    "XamlExplorerHostIslandWindow",
    "MultitaskingViewFrame",
    "ForegroundStaging",
}

def get_window_text(hwnd: int) -> str:
    length = user32.GetWindowTextLengthW(hwnd)
    if length <= 0:
        return ""
    buf = ctypes.create_unicode_buffer(length + 1)
    user32.GetWindowTextW(hwnd, buf, length + 1)
    return buf.value.strip()

def get_window_class(hwnd: int) -> str:
    buf = ctypes.create_unicode_buffer(256)
    user32.GetClassNameW(hwnd, buf, 256)
    return buf.value

def get_process_path(pid: int) -> str:
    if not pid:
        return ""
    PROCESS_QUERY_LIMITED_INFORMATION = 0x1000
    h_proc = kernel32.OpenProcess(PROCESS_QUERY_LIMITED_INFORMATION, False, pid)
    if not h_proc:
        return ""
    try:
        buf_len = wintypes.DWORD(1024)
        buf = ctypes.create_unicode_buffer(1024)
        if kernel32.QueryFullProcessImageNameW(h_proc, 0, buf, ctypes.byref(buf_len)):
            return buf.value
        return ""
    finally:
        kernel32.CloseHandle(h_proc)

def hicon_to_pixmap(hicon: int) -> QPixmap:
    if not hicon:
        return QPixmap()
    icon_info = ICONINFO()
    if not user32.GetIconInfo(hicon, ctypes.byref(icon_info)):
        return QPixmap()
    try:
        hbmp = icon_info.hbmColor if icon_info.hbmColor else icon_info.hbmMask
        if not hbmp:
            return QPixmap()
        bmp = BITMAP()
        if not gdi32.GetObjectW(hbmp, ctypes.sizeof(BITMAP), ctypes.byref(bmp)):
            return QPixmap()

        w = bmp.bmWidth
        h = abs(bmp.bmHeight)
        if w <= 0 or h <= 0 or w > 256 or h > 256:
            return QPixmap()

        bmi = BITMAPINFOHEADER()
        bmi.biSize = ctypes.sizeof(BITMAPINFOHEADER)
        bmi.biWidth = w
        bmi.biHeight = -h
        bmi.biPlanes = 1
        bmi.biBitCount = 32
        bmi.biCompression = 0

        buf_size = w * h * 4
        pixel_buf = ctypes.create_string_buffer(buf_size)
        hdc = user32.GetDC(0)
        try:
            res = gdi32.GetDIBits(hdc, hbmp, 0, h, pixel_buf, ctypes.byref(bmi), 0)
        finally:
            user32.ReleaseDC(0, hdc)

        if not res:
            return QPixmap()

        fmt = QImage.Format.Format_ARGB32 if hasattr(QImage, "Format") else QImage.Format_ARGB32
        img = QImage(pixel_buf.raw, w, h, w * 4, fmt).copy()
        return QPixmap.fromImage(img)
    finally:
        if icon_info.hbmColor:
            gdi32.DeleteObject(icon_info.hbmColor)
        if icon_info.hbmMask:
            gdi32.DeleteObject(icon_info.hbmMask)

_icon_cache = {}

def get_window_icon(hwnd: int, proc_path: str) -> QIcon:
    hicon = 0
    result = ctypes.c_size_t(0)
    for icon_type in (1, 0, 2):
        if user32.SendMessageTimeoutW(hwnd, 0x007F, icon_type, 0, 0x0002, 40, ctypes.byref(result)):
            if result.value:
                hicon = result.value
                break

    if not hicon:
        hicon = user32.GetClassLongPtrW(hwnd, -14)
    if not hicon:
        hicon = user32.GetClassLongPtrW(hwnd, -34)

    if hicon:
        pm = hicon_to_pixmap(hicon)
        if not pm.isNull():
            return QIcon(pm)

    if proc_path:
        key = proc_path.lower()
        if key in _icon_cache:
            return _icon_cache[key]
        large_icon = wintypes.HICON()
        small_icon = wintypes.HICON()
        cnt = shell32.ExtractIconExW(proc_path, 0, ctypes.byref(large_icon), ctypes.byref(small_icon), 1)
        if cnt > 0:
            target_h = large_icon.value or small_icon.value
            pm = hicon_to_pixmap(target_h)
            if large_icon.value:
                user32.DestroyIcon(large_icon.value)
            if small_icon.value:
                user32.DestroyIcon(small_icon.value)
            if not pm.isNull():
                ico = QIcon(pm)
                _icon_cache[key] = ico
                return ico

    pm = QPixmap(20, 20)
    pm.fill(Qt.GlobalColor.transparent if hasattr(Qt, "GlobalColor") else Qt.transparent)
    painter = QPainter(pm)
    painter.setRenderHint(QPainter.RenderHint.Antialiasing if hasattr(QPainter, "RenderHint") else QPainter.Antialiasing)
    painter.setBrush(QBrush(QColor("#A1A1AA")))
    painter.setPen(Qt.PenStyle.NoPen if hasattr(Qt, "PenStyle") else Qt.NoPen)
    painter.drawRoundedRect(2, 2, 16, 16, 4, 4)
    painter.end()
    return QIcon(pm)

def detect_ratio_class(rect_tuple, work_rect, is_maximized: bool) -> str:
    if is_maximized:
        return "1/1"
    wL, wT, wR, wB = work_rect
    work_w = max(1, wR - wL)
    work_h = max(1, wB - wT)

    x1, y1, x2, y2 = rect_tuple
    ww = max(1, x2 - x1)
    wh = max(1, y2 - y1)

    ratio_w = ww / work_w
    ratio_h = wh / work_h
    area_ratio = (ww * wh) / (work_w * work_h)
    is_vertical = work_w < work_h

    if ratio_w >= 0.85 and ratio_h >= 0.85:
        return "1/1"

    if not is_vertical:
        if (abs(ratio_w - 0.5) <= 0.14 and abs(ratio_h - 0.5) <= 0.16) or (ratio_w <= 0.28 and ratio_h >= 0.70):
            return "1/4"
        if abs(ratio_w - 0.333) <= 0.09 and ratio_h >= 0.70:
            return "1/3"
        if abs(ratio_w - 0.5) <= 0.14 and ratio_h >= 0.70:
            return "1/2"
    else:
        if (abs(ratio_w - 0.5) <= 0.14 and abs(ratio_h - 0.5) <= 0.16) or (ratio_h <= 0.28 and ratio_w >= 0.70):
            return "1/4"
        if abs(ratio_h - 0.333) <= 0.09 and ratio_w >= 0.70:
            return "1/3"
        if abs(ratio_h - 0.5) <= 0.14 and ratio_w >= 0.70:
            return "1/2"

    if area_ratio >= 0.75:
        return "1/1"
    elif area_ratio >= 0.42:
        return "1/2"
    elif area_ratio >= 0.28:
        return "1/3"
    else:
        return "1/4"

def compute_slot_layout_info(mid_x: int, mid_y: int, work_rect, ratio_class: str, dominant_mode: int):
    wL, wT, wR, wB = work_rect
    work_w = max(1, wR - wL)
    work_h = max(1, wB - wT)
    is_vertical = work_w < work_h

    center_x = (wL + wR) / 2.0
    center_y = (wT + wB) / 2.0
    is_right = mid_x >= center_x
    is_bottom = mid_y >= center_y

    if not is_bottom and not is_right:
        cw_idx = 0
        quad_name = "\u5de6\u4e0a"
        quad_theme = "top_left"
        a_row, a_col = 0, 0
    elif not is_bottom and is_right:
        cw_idx = 1
        quad_name = "\u53f3\u4e0a"
        quad_theme = "top_right"
        a_row, a_col = 0, 1
    elif is_bottom and is_right:
        cw_idx = 2
        quad_name = "\u53f3\u4e0b"
        quad_theme = "bottom_right"
        a_row, a_col = 1, 1
    else:
        cw_idx = 3
        quad_name = "\u5de6\u4e0b"
        quad_theme = "bottom_left"
        a_row, a_col = 1, 0

    effective_mode = ratio_class if ratio_class in ("1/1", "1/2", "1/3", "1/4") else (
        "1/1" if dominant_mode == 1 else ("1/2" if dominant_mode == 2 else ("1/3" if dominant_mode == 3 else "1/4"))
    )

    if effective_mode == "1/1":
        return cw_idx, "\u5168\u5c4f (1/1)", "full", {"rows": 1, "cols": 1, "active_row": 0, "active_col": 0}

    if effective_mode == "1/2":
        if not is_vertical:
            pos_name = "\u53f3" if is_right else "\u5de6"
            order_idx = 1 if is_right else 0
            theme_key = "right" if is_right else "left"
            return order_idx, f"{pos_name} (1/2)", theme_key, {"rows": 1, "cols": 2, "active_row": 0, "active_col": order_idx}
        else:
            pos_name = "\u4e0b" if is_bottom else "\u4e0a"
            order_idx = 1 if is_bottom else 0
            theme_key = "bottom" if is_bottom else "top"
            return order_idx, f"{pos_name} (1/2)", theme_key, {"rows": 2, "cols": 1, "active_row": order_idx, "active_col": 0}

    if effective_mode == "1/3":
        if not is_vertical:
            rel = (mid_x - wL) / work_w
            if rel < 1.0 / 3.0:
                return 0, "\u5de6 (1/3)", "left", {"rows": 1, "cols": 3, "active_row": 0, "active_col": 0}
            elif rel < 2.0 / 3.0:
                return 1, "\u4e2d (1/3)", "center", {"rows": 1, "cols": 3, "active_row": 0, "active_col": 1}
            else:
                return 2, "\u53f3 (1/3)", "right", {"rows": 1, "cols": 3, "active_row": 0, "active_col": 2}
        else:
            rel = (mid_y - wT) / work_h
            if rel < 1.0 / 3.0:
                return 0, "\u4e0a (1/3)", "top", {"rows": 3, "cols": 1, "active_row": 0, "active_col": 0}
            elif rel < 2.0 / 3.0:
                return 1, "\u4e2d (1/3)", "center", {"rows": 3, "cols": 1, "active_row": 1, "active_col": 0}
            else:
                return 2, "\u4e0b (1/3)", "bottom", {"rows": 3, "cols": 1, "active_row": 2, "active_col": 0}

    return cw_idx, f"{quad_name} (1/4)", quad_theme, {"rows": 2, "cols": 2, "active_row": a_row, "active_col": a_col}

def rects_intersect(r1, r2) -> bool:
    l1, t1, r1_x, b1 = r1[0] + 6, r1[1] + 6, r1[2] - 6, r1[3] - 6
    l2, t2, r2_x, b2 = r2[0] + 6, r2[1] + 6, r2[2] - 6, r2[3] - 6
    if l1 >= r1_x or t1 >= b1 or l2 >= r2_x or t2 >= b2:
        return False
    return not (r1_x <= l2 or r2_x <= l1 or b1 <= t2 or b2 <= t1)

def get_monitor_windows(pt_x: int, pt_y: int, exclude_hwnd: int = 0):
    pt = wintypes.POINT(pt_x, pt_y)
    hmon = user32.MonitorFromPoint(pt, 2)
    mi = MONITORINFOEXW()
    mi.cbSize = ctypes.sizeof(MONITORINFOEXW)
    if not user32.GetMonitorInfoW(hmon, ctypes.byref(mi)):
        return [], (0, 0, 1920, 1080), (0, 0, 1920, 1080)

    mon_rect = (mi.rcMonitor.left, mi.rcMonitor.top, mi.rcMonitor.right, mi.rcMonitor.bottom)
    work_rect = (mi.rcWork.left, mi.rcWork.top, mi.rcWork.right, mi.rcWork.bottom)

    my_pid = os.getpid()
    raw_items = []
    z_counter = [0]

    def enum_cb(hwnd, lparam):
        if hwnd == exclude_hwnd:
            return True
        if not user32.IsWindowVisible(hwnd):
            return True

        cloaked = wintypes.DWORD(0)
        dwmapi.DwmGetWindowAttribute(hwnd, 14, ctypes.byref(cloaked), ctypes.sizeof(cloaked))
        if cloaked.value != 0:
            return True

        cls_name = get_window_class(hwnd)
        if cls_name in IGNORE_CLASSES or "Popup" in cls_name:
            return True

        title = get_window_text(hwnd)
        if not title:
            return True

        ex_style = user32.GetWindowLongPtrW(hwnd, -20)
        WS_EX_TOOLWINDOW = 0x00000080
        WS_EX_APPWINDOW = 0x00040000
        WS_EX_TOPMOST = 0x00000008
        if (ex_style & WS_EX_TOOLWINDOW) and not (ex_style & WS_EX_APPWINDOW):
            return True

        owner = user32.GetWindow(hwnd, 4)
        if owner != 0 and user32.IsWindowVisible(owner):
            return True

        pid = wintypes.DWORD(0)
        user32.GetWindowThreadProcessId(hwnd, ctypes.byref(pid))
        if not pid.value or pid.value == my_pid:
            return True

        is_minimized = bool(user32.IsIconic(hwnd))
        is_maximized = bool(user32.IsZoomed(hwnd))
        is_topmost = bool(ex_style & WS_EX_TOPMOST)

        if is_minimized:
            wp = WINDOWPLACEMENT()
            wp.length = ctypes.sizeof(WINDOWPLACEMENT)
            if not user32.GetWindowPlacement(hwnd, ctypes.byref(wp)):
                return True
            rc = wp.rcNormalPosition
            if (rc.right - rc.left) < 60 or (rc.bottom - rc.top) < 60:
                return True
            win_hmon = user32.MonitorFromRect(ctypes.byref(rc), 2)
            rect_tuple = (rc.left, rc.top, rc.right, rc.bottom)
        else:
            rc = wintypes.RECT()
            if not user32.GetWindowRect(hwnd, ctypes.byref(rc)):
                return True
            if (rc.right - rc.left) < 60 or (rc.bottom - rc.top) < 60:
                return True
            win_hmon = user32.MonitorFromWindow(hwnd, 2)
            rect_tuple = (rc.left, rc.top, rc.right, rc.bottom)

        if win_hmon != hmon:
            return True

        proc_path = get_process_path(pid.value)
        proc_name = os.path.basename(proc_path) if proc_path else "unknown.exe"
        proc_display = os.path.splitext(proc_name)[0]

        mid_x = (rect_tuple[0] + rect_tuple[2]) // 2
        mid_y = (rect_tuple[1] + rect_tuple[3]) // 2
        ratio_class = detect_ratio_class(rect_tuple, work_rect, is_maximized)

        raw_items.append({
            "hwnd": hwnd,
            "pid": pid.value,
            "title": title,
            "class_name": cls_name,
            "proc_path": proc_path,
            "proc_name": proc_name,
            "proc_display": proc_display,
            "rect": rect_tuple,
            "mid_x": mid_x,
            "mid_y": mid_y,
            "is_minimized": is_minimized,
            "is_maximized": is_maximized,
            "is_topmost": is_topmost,
            "ratio_class": ratio_class,
            "size_label": "",
            "badge_theme": "top_left",
            "grid_spec": {"rows": 2, "cols": 2, "active_row": 0, "active_col": 0},
            "cw_slot": 0,
            "z_order": z_counter[0],
            "is_screen_top": False,
        })
        z_counter[0] += 1
        return True

    user32.EnumWindows(WNDENUMPROC(enum_cb), 0)

    mode_counts = {1: 0, 2: 0, 3: 0, 4: 0}
    for it in raw_items:
        rc_str = it["ratio_class"]
        if rc_str == "1/1":
            mode_counts[1] += 1
        elif rc_str == "1/2":
            mode_counts[2] += 1
        elif rc_str == "1/3":
            mode_counts[3] += 1
        else:
            mode_counts[4] += 1

    dominant_mode = 4
    best_cnt = 0
    for m in (4, 3, 2, 1):
        if mode_counts[m] > best_cnt:
            best_cnt = mode_counts[m]
            dominant_mode = m

    for it in raw_items:
        cw_idx, tip_lbl, theme_key, grid_spec = compute_slot_layout_info(
            it["mid_x"], it["mid_y"], work_rect, it["ratio_class"], dominant_mode
        )
        it["cw_slot"] = cw_idx
        it["size_label"] = tip_lbl
        it["badge_theme"] = theme_key
        it["grid_spec"] = grid_spec

    normal_above_rects = []
    topmost_above_rects = []
    primary_top_assigned = False

    for item in raw_items:
        if item["is_minimized"]:
            continue
        r = item["rect"]
        if item["is_topmost"]:
            topmost_above_rects.append(r)
            continue

        covered_by_normal = any(rects_intersect(r, above) for above in normal_above_rects)
        covered_by_topmost = any(rects_intersect(r, above) for above in topmost_above_rects)

        if not covered_by_normal and not covered_by_topmost and not primary_top_assigned:
            item["is_screen_top"] = True
            primary_top_assigned = True

        normal_above_rects.append(r)

    return raw_items, mon_rect, work_rect

def activate_window_force(hwnd: int):
    if not hwnd or not user32.IsWindow(hwnd):
        return
    if user32.IsIconic(hwnd):
        user32.ShowWindow(hwnd, 9)

    cur_thread = kernel32.GetCurrentThreadId()
    fg_hwnd = user32.GetForegroundWindow()
    fg_thread = user32.GetWindowThreadProcessId(fg_hwnd, None) if fg_hwnd else 0

    if fg_thread and fg_thread != cur_thread:
        user32.AttachThreadInput(cur_thread, fg_thread, True)

    user32.BringWindowToTop(hwnd)
    user32.SetForegroundWindow(hwnd)

    if fg_thread and fg_thread != cur_thread:
        user32.AttachThreadInput(cur_thread, fg_thread, False)

def close_window_safe(hwnd: int):
    if not hwnd or not user32.IsWindow(hwnd):
        return
    user32.PostMessageW(hwnd, 0x0010, 0, 0)

# ------------------------------------------------------------------------------
# 5. Miniature Layout Grid Icon & Transparent Window List Row
# ------------------------------------------------------------------------------
class SlotLayoutIconWidget(QWidget):
    def __init__(self, grid_spec: dict, active_hex: str, tooltip_text: str, is_dark: bool = True, parent=None):
        super().__init__(parent)
        self.rows = max(1, int(grid_spec.get("rows", 2)))
        self.cols = max(1, int(grid_spec.get("cols", 2)))
        self.active_row = int(grid_spec.get("active_row", 0))
        self.active_col = int(grid_spec.get("active_col", 0))
        self.active_color = QColor(active_hex)
        self.inactive_color = QColor(255, 255, 255, 42) if is_dark else QColor(24, 24, 27, 36)

        self.setFixedSize(32, 22)
        self.setToolTip(tooltip_text)

    def set_theme_colors(self, active_hex: str, is_dark: bool):
        self.active_color = QColor(active_hex)
        self.inactive_color = QColor(255, 255, 255, 42) if is_dark else QColor(24, 24, 27, 36)
        self.update()

    def paintEvent(self, event):
        painter = QPainter(self)
        painter.setRenderHint(QPainter.RenderHint.Antialiasing if hasattr(QPainter, "RenderHint") else QPainter.Antialiasing)
        painter.setPen(Qt.PenStyle.NoPen if hasattr(Qt, "PenStyle") else Qt.NoPen)

        pad = 1.5
        gap = 2.0
        avail_w = self.width() - pad * 2 - gap * (self.cols - 1)
        avail_h = self.height() - pad * 2 - gap * (self.rows - 1)
        cell_w = max(2.0, avail_w / self.cols)
        cell_h = max(2.0, avail_h / self.rows)

        for r in range(self.rows):
            for c in range(self.cols):
                x = pad + c * (cell_w + gap)
                y = pad + r * (cell_h + gap)
                is_active = (r == self.active_row and c == self.active_col)
                painter.setBrush(QBrush(self.active_color if is_active else self.inactive_color))
                painter.drawRoundedRect(QRectF(x, y, cell_w, cell_h), 2.2, 2.2)

        painter.end()


class WindowRowWidget(QWidget):
    activate_clicked = Signal(int)
    close_clicked = Signal(int)

    def __init__(self, index: int, info: dict, icon: QIcon, transparency: int = DEFAULT_TRANSPARENCY, parent=None):
        super().__init__(parent)
        self.index = index
        self.hwnd = info["hwnd"]
        self.info = info
        self.is_selected = False
        self.is_screen_top = info["is_screen_top"]
        self.transparency = clamp_transparency(transparency)

        self.setObjectName("windowRow")
        self.setFixedHeight(38)
        self.setAttribute(Qt.WidgetAttribute.WA_StyledBackground if hasattr(Qt, "WidgetAttribute") else Qt.WA_StyledBackground, True)

        layout = QHBoxLayout(self)
        layout.setContentsMargins(6, 3, 4, 3)
        layout.setSpacing(6)

        # Sequential Index Number (01, 02, ...)
        self.index_lbl = QLabel(f"{self.index:02d}", self)
        self.index_lbl.setFixedWidth(22)
        self.index_lbl.setFont(make_ui_font(8.5, bold=True))
        self.index_lbl.setAlignment(Qt.AlignmentFlag.AlignCenter if hasattr(Qt, "AlignmentFlag") else Qt.AlignCenter)
        layout.addWidget(self.index_lbl)

        self.icon_lbl = QLabel(self)
        self.icon_lbl.setFixedSize(20, 20)
        self.icon_lbl.setPixmap(icon.pixmap(QSize(20, 20)))
        self.icon_lbl.setAlignment(Qt.AlignmentFlag.AlignCenter if hasattr(Qt, "AlignmentFlag") else Qt.AlignCenter)
        layout.addWidget(self.icon_lbl)

        text_box = QVBoxLayout()
        text_box.setContentsMargins(0, 0, 0, 0)
        text_box.setSpacing(1)

        title_text = info["title"]
        if info["is_minimized"]:
            title_text = f"[MIN] {title_text}"

        self.title_lbl = QLabel(title_text, self)
        self.title_lbl.setFont(make_ui_font(8.5, bold=True))
        self.title_lbl.setToolTip(info["title"])

        proc_str = f"{info['proc_display']} ({info['proc_name']})"
        self.proc_lbl = QLabel(proc_str, self)
        self.proc_lbl.setFont(make_ui_font(7.5, bold=False))

        text_box.addWidget(self.title_lbl)
        text_box.addWidget(self.proc_lbl)
        layout.addLayout(text_box, 1)

        is_dark = (self.transparency > 0)
        active_hex = self._resolve_slot_hex(is_dark)
        self.slot_icon = SlotLayoutIconWidget(info["grid_spec"], active_hex, info["size_label"], is_dark=is_dark, parent=self)
        layout.addWidget(self.slot_icon)

        # Direct Activate Button (keeps panel visible)
        self.activate_btn = QPushButton("\u2197", self)
        self.activate_btn.setFixedSize(30, 30)
        self.activate_btn.setCursor(CURSOR_POINTER)
        self.activate_btn.setToolTip("Activate Window (Keep Panel Open)")
        self.activate_btn.setFont(make_ui_font(12, bold=True))
        self.activate_btn.clicked.connect(lambda: self.activate_clicked.emit(self.hwnd))
        layout.addWidget(self.activate_btn)

        # Close Button
        self.close_btn = QPushButton("\u00d7", self)
        self.close_btn.setFixedSize(32, 32)
        self.close_btn.setCursor(CURSOR_POINTER)
        self.close_btn.setToolTip("Close Window")
        self.close_btn.setFont(make_ui_font(16, bold=True))
        self.close_btn.clicked.connect(lambda: self.close_clicked.emit(self.hwnd))
        layout.addWidget(self.close_btn)

        self.update_style(False, self.transparency)

    def _resolve_slot_hex(self, is_dark: bool) -> str:
        theme_key = self.info.get("badge_theme", "top_left")
        if self.is_screen_top or theme_key == "full":
            return PALETTE_ORANGE_LIGHT if is_dark else PALETTE_ORANGE
        return PALETTE_ROSE_LIGHT if is_dark else PALETTE_ROSE

    def update_style(self, selected: bool, transparency: int = None):
        self.is_selected = selected
        if transparency is not None:
            self.transparency = clamp_transparency(transparency)

        is_dark = (self.transparency > 0)
        self.slot_icon.set_theme_colors(self._resolve_slot_hex(is_dark), is_dark)

        if not is_dark:
            # 0% Transparency -> Light Mode on Pure White Background (#FFFFFF)
            if selected:
                bg = "rgba(225, 29, 72, 22)"
                hover_bg = "rgba(225, 29, 72, 34)"
                idx_col = PALETTE_ROSE
                title_col = PALETTE_ROSE_DEEP
                proc_col = PALETTE_ROSE
            elif self.is_screen_top:
                bg = "transparent"
                hover_bg = "rgba(194, 65, 12, 20)"
                idx_col = PALETTE_ORANGE
                title_col = PALETTE_ORANGE_DEEP
                proc_col = PALETTE_ORANGE
            else:
                bg = "transparent"
                hover_bg = "rgba(24, 24, 27, 14)"
                idx_col = PALETTE_BLACK_SUB
                title_col = PALETTE_BLACK
                proc_col = PALETTE_BLACK_SUB

            btn_base_col = PALETTE_BLACK_SUB
            act_hover_bg = "rgba(194, 65, 12, 28)"
            act_hover_col = PALETTE_ORANGE
            cls_hover_bg = "rgba(225, 29, 72, 28)"
            cls_hover_col = PALETTE_ROSE
        else:
            # >0% Transparency -> Crystal-Clear Dark Black-Gray Glass Mode
            if selected:
                bg = "rgba(244, 63, 94, 38)"
                hover_bg = "rgba(244, 63, 94, 54)"
                idx_col = PALETTE_ROSE_LIGHT
                title_col = "#FFE4E6"
                proc_col = PALETTE_ROSE_LIGHT
            elif self.is_screen_top:
                bg = "transparent"
                hover_bg = "rgba(251, 146, 60, 28)"
                idx_col = PALETTE_ORANGE_LIGHT
                title_col = "#FED7AA"
                proc_col = PALETTE_ORANGE_LIGHT
            else:
                bg = "transparent"
                hover_bg = "rgba(255, 255, 255, 22)"
                idx_col = "#A1A1AA"
                title_col = "#F4F4F5"
                proc_col = "#A1A1AA"

            btn_base_col = "#A1A1AA"
            act_hover_bg = "rgba(251, 146, 60, 38)"
            act_hover_col = PALETTE_ORANGE_LIGHT
            cls_hover_bg = "rgba(244, 63, 94, 38)"
            cls_hover_col = PALETTE_ROSE_LIGHT

        self.setStyleSheet(f"""
            QWidget#windowRow {{
                background-color: {bg};
                border: none;
                border-radius: 7px;
            }}
            QWidget#windowRow:hover {{
                background-color: {hover_bg};
                border: none;
            }}
        """)
        self.index_lbl.setStyleSheet(f"{FONT_STYLE_BASE} color: {idx_col}; background: transparent; border: none;")
        self.title_lbl.setStyleSheet(f"{FONT_STYLE_BASE} color: {title_col}; background: transparent; border: none;")
        self.proc_lbl.setStyleSheet(f"{FONT_STYLE_BASE} color: {proc_col}; background: transparent; border: none;")

        self.activate_btn.setStyleSheet(f"""
            QPushButton {{
                {FONT_STYLE_BASE}
                background-color: transparent;
                color: {btn_base_col};
                border: none;
                border-radius: 7px;
            }}
            QPushButton:hover {{
                background-color: {act_hover_bg};
                color: {act_hover_col};
            }}
        """)

        self.close_btn.setStyleSheet(f"""
            QPushButton {{
                {FONT_STYLE_BASE}
                background-color: transparent;
                color: {btn_base_col};
                border: none;
                border-radius: 7px;
            }}
            QPushButton:hover {{
                background-color: {cls_hover_bg};
                color: {cls_hover_col};
            }}
        """)


class PanelBridge(QtCore.QObject):
    show_signal = Signal(int, int)
    show_control_signal = Signal()

g_bridge = PanelBridge()


class MonitorWindowListPopup(QWidget):
    RESIZE_MARGIN = 12

    def __init__(self):
        super().__init__()
        self.setWindowFlags(FLAG_POPUP)
        self.setAttribute(WA_TRANSLUCENT)
        self.setMouseTracking(True)

        self.anchor_x = 0
        self.anchor_y = 0
        self.all_windows = []
        self.selected_hwnd = 0
        self.is_confirming_close_all = False
        self.is_context_menu_open = False
        self.has_initialized_size = False
        self._keep_open_guard_until = 0.0
        self._prev_mouse_down = False

        # Transparency state: 0% = pure white opaque, 1%~95% = clear black-gray translucent
        self.transparency = load_saved_transparency()
        self.sort_mode = load_saved_sort_mode()
        self.is_setting_open = False

        # Drag & Edge-Resize state
        self._is_dragging = False
        self._drag_offset = None
        self._resize_edges = ""
        self._resize_start_global = None
        self._resize_start_geom = None

        self.confirm_reset_timer = QTimer(self)
        self.confirm_reset_timer.setSingleShot(True)
        self.confirm_reset_timer.timeout.connect(self.reset_close_all_confirm)

        self.save_config_timer = QTimer(self)
        self.save_config_timer.setSingleShot(True)
        self.save_config_timer.timeout.connect(lambda: save_transparency_config(self.transparency))

        # 8-second inactivity auto-hide timer
        self.inactivity_timer = QTimer(self)
        self.inactivity_timer.setSingleShot(True)
        self.inactivity_timer.setInterval(INACTIVITY_TIMEOUT_MS)
        self.inactivity_timer.timeout.connect(self._on_inactivity_timeout)

        # Outside-click immediate dismissal watcher
        self.outside_click_timer = QTimer(self)
        self.outside_click_timer.setInterval(30)
        self.outside_click_timer.timeout.connect(self._check_outside_click)

        self.init_ui()
        self.apply_transparency_theme(self.transparency, save=False)
        QApplication.instance().installEventFilter(self)

    def init_ui(self):
        outer = QVBoxLayout(self)
        outer.setContentsMargins(10, 10, 10, 10)

        self.card = QWidget(self)
        self.card.setObjectName("mainCard")
        self.card.setMouseTracking(True)

        self.shadow_effect = QGraphicsDropShadowEffect(self)
        self.shadow_effect.setBlurRadius(26)
        self.shadow_effect.setOffset(0, 6)
        self.shadow_effect.setColor(QColor(24, 24, 27, 48))
        self.card.setGraphicsEffect(self.shadow_effect)

        card_layout = QVBoxLayout(self.card)
        card_layout.setContentsMargins(12, 10, 12, 10)
        card_layout.setSpacing(7)

        # --- Draggable Header Bar (Total Count + Sort + "setting" button) ---
        self.header_bar = QWidget(self.card)
        self.header_bar.setMouseTracking(True)
        self.header_bar.setCursor(CURSOR_SIZEALL)
        header = QHBoxLayout(self.header_bar)
        header.setContentsMargins(2, 0, 2, 0)
        header.setSpacing(6)

        self.count_lbl = QLabel("0 win", self.header_bar)
        self.count_lbl.setFont(make_ui_font(8.5, bold=True))

        self.sort_combo = QComboBox(self.header_bar)
        self.sort_combo.setFont(make_ui_font(8, bold=False))
        self.sort_combo.setCursor(CURSOR_POINTER)
        self.sort_combo.addItem("Sort: Recent", "recent")
        self.sort_combo.addItem("Sort: Left to Right", "left_to_right")
        self.sort_combo.addItem("Sort: App Group", "app_group")

        init_sort_idx = self.sort_combo.findData(self.sort_mode)
        self.sort_combo.setCurrentIndex(init_sort_idx if init_sort_idx >= 0 else 0)
        self.sort_combo.currentIndexChanged.connect(self.on_sort_mode_changed)

        # Text "setting" Toggle Button (replaces gear button)
        self.setting_btn = QPushButton("setting", self.header_bar)
        self.setting_btn.setCursor(CURSOR_POINTER)
        self.setting_btn.setToolTip("Setting (\u900f\u660e\u5ea6\u8c03\u8282)")
        self.setting_btn.setFont(make_ui_font(8, bold=True))
        self.setting_btn.clicked.connect(self.toggle_setting_panel)

        header.addWidget(self.count_lbl)
        header.addStretch(1)
        header.addWidget(self.sort_combo)
        header.addWidget(self.setting_btn)
        card_layout.addWidget(self.header_bar)

        # --- Collapsible Setting Panel (0% Solid White / >0% Clear Black-Gray Translucent) ---
        self.setting_panel = QFrame(self.card)
        self.setting_panel.setObjectName("settingPanel")
        self.setting_panel.setVisible(False)
        cp_layout = QVBoxLayout(self.setting_panel)
        cp_layout.setContentsMargins(10, 8, 10, 8)
        cp_layout.setSpacing(6)

        cp_top = QHBoxLayout()
        cp_top.setContentsMargins(0, 0, 0, 0)
        cp_top.setSpacing(6)

        self.cp_title_lbl = QLabel("Setting \u00b7 \u900f\u660e\u5ea6", self.setting_panel)
        self.cp_title_lbl.setFont(make_ui_font(8.5, bold=True))

        self.opacity_val_lbl = QLabel("", self.setting_panel)
        self.opacity_val_lbl.setFont(make_ui_font(8, bold=True))

        cp_top.addWidget(self.cp_title_lbl)
        cp_top.addStretch(1)
        cp_top.addWidget(self.opacity_val_lbl)
        cp_layout.addLayout(cp_top)

        self.opacity_slider = QSlider(ORIENT_HORIZONTAL, self.setting_panel)
        self.opacity_slider.setRange(0, 95)
        self.opacity_slider.setSingleStep(1)
        self.opacity_slider.setPageStep(5)
        self.opacity_slider.setValue(self.transparency)
        self.opacity_slider.setCursor(CURSOR_POINTER)
        self.opacity_slider.valueChanged.connect(self.on_opacity_slider_changed)
        cp_layout.addWidget(self.opacity_slider)

        # Quick Transparency Presets
        preset_row = QHBoxLayout()
        preset_row.setContentsMargins(0, 0, 0, 0)
        preset_row.setSpacing(5)

        presets = [
            ("0% \u767d\u5e95", 0),
            ("20%", 20),
            ("40%", 40),
            ("70%", 70),
            ("95% (\u6700\u4f4e5%)", 95),
        ]
        self.preset_buttons = []
        for label_txt, preset_val in presets:
            btn = QPushButton(label_txt, self.setting_panel)
            btn.setCursor(CURSOR_POINTER)
            btn.setFont(make_ui_font(7.5, bold=True))
            btn.clicked.connect(lambda checked=False, v=preset_val: self.set_transparency_from_preset(v))
            preset_row.addWidget(btn)
            self.preset_buttons.append((btn, preset_val))

        cp_layout.addLayout(preset_row)
        card_layout.addWidget(self.setting_panel)

        # --- Borderless Clean Search Box (No Focus Border Highlight) ---
        self.search_input = QLineEdit(self.card)
        self.search_input.setFont(make_ui_font(9, bold=False))
        self.search_input.setPlaceholderText("filter")
        self.search_input.setClearButtonEnabled(True)
        self.search_input.textChanged.connect(self.render_list)
        card_layout.addWidget(self.search_input)

        # --- Transparent Window List ---
        self.list_widget = QListWidget(self.card)
        self.list_widget.setVerticalScrollMode(SCROLL_PER_PIXEL)
        self.list_widget.setHorizontalScrollBarPolicy(Qt.ScrollBarPolicy.ScrollBarAlwaysOff if hasattr(Qt, "ScrollBarPolicy") else Qt.ScrollBarAlwaysOff)
        self.list_widget.setSpacing(2)
        self.list_widget.setContextMenuPolicy(CONTEXT_CUSTOM)
        self.list_widget.currentRowChanged.connect(self.on_row_selected)
        self.list_widget.itemClicked.connect(self.on_item_clicked)
        self.list_widget.itemDoubleClicked.connect(self.on_item_double_clicked)
        self.list_widget.customContextMenuRequested.connect(self.on_context_menu)
        card_layout.addWidget(self.list_widget, 1)

        # --- Footer Bar ---
        footer = QHBoxLayout()
        footer.setSpacing(6)

        self.refresh_btn = QPushButton("Refresh", self.card)
        self.refresh_btn.setCursor(CURSOR_POINTER)
        self.refresh_btn.setFont(make_ui_font(8, bold=True))
        self.refresh_btn.clicked.connect(lambda: self.refresh_windows(reposition=False))

        self.activate_selected_btn = QPushButton("Activate", self.card)
        self.activate_selected_btn.setCursor(CURSOR_POINTER)
        self.activate_selected_btn.setFont(make_ui_font(8, bold=True))
        self.activate_selected_btn.clicked.connect(self.activate_current_selected_keep_open)

        self.close_all_btn = QPushButton("Close All", self.card)
        self.close_all_btn.setCursor(CURSOR_POINTER)
        self.close_all_btn.setFont(make_ui_font(8, bold=True))
        self.close_all_btn.clicked.connect(self.on_close_all_clicked)

        footer.addWidget(self.refresh_btn)
        footer.addWidget(self.activate_selected_btn)
        footer.addStretch(1)
        footer.addWidget(self.close_all_btn)
        card_layout.addLayout(footer)

        outer.addWidget(self.card)

        self.setMinimumSize(360, 280)
        self.resize(DEFAULT_PANEL_WIDTH, DEFAULT_PANEL_HEIGHT)

    # --- Inactivity Auto-Hide & Outside Click Immediate Dismissal ---
    def reset_inactivity_timer(self):
        if self.isVisible():
            self.inactivity_timer.start(INACTIVITY_TIMEOUT_MS)

    def _on_inactivity_timeout(self):
        if not self.isVisible():
            return
        if self.is_context_menu_open or self._is_dragging or self._resize_edges:
            self.reset_inactivity_timer()
            return
        self.hide()

    def _check_outside_click(self):
        if not self.isVisible() or self.is_context_menu_open:
            self._prev_mouse_down = False
            return

        l_down = bool(user32.GetAsyncKeyState(0x01) & 0x8000)
        r_down = bool(user32.GetAsyncKeyState(0x02) & 0x8000)
        m_down = bool(user32.GetAsyncKeyState(0x04) & 0x8000)
        any_down = l_down or r_down or m_down

        if any_down and not self._prev_mouse_down:
            self._prev_mouse_down = True
            if not self.frameGeometry().contains(QCursor.pos()):
                self.hide()
                return
        elif not any_down:
            self._prev_mouse_down = False

    def hideEvent(self, event):
        self.inactivity_timer.stop()
        self.outside_click_timer.stop()
        self._prev_mouse_down = False
        super().hideEvent(event)

    # --- Setting Panel & 0% White / >0% Crystal-Clear Black-Gray Glass Theme ---
    def toggle_setting_panel(self):
        self.reset_inactivity_timer()
        self.is_setting_open = not self.is_setting_open
        self.setting_panel.setVisible(self.is_setting_open)
        self._update_setting_btn_style()

    def open_with_setting_panel(self):
        if not self.isVisible():
            pt = wintypes.POINT()
            if user32.GetCursorPos(ctypes.byref(pt)):
                self.show_at(pt.x, pt.y)
            else:
                pos = QCursor.pos()
                self.show_at(pos.x(), pos.y())
        self.is_setting_open = True
        self.setting_panel.setVisible(True)
        self._update_setting_btn_style()
        self.reset_inactivity_timer()

    def _update_setting_btn_style(self):
        is_dark = (self.transparency > 0)
        if self.is_setting_open:
            bg = "rgba(244, 63, 94, 42)" if is_dark else "rgba(225, 29, 72, 26)"
            fg = PALETTE_ROSE_LIGHT if is_dark else PALETTE_ROSE
            hover_bg = "rgba(244, 63, 94, 62)" if is_dark else "rgba(225, 29, 72, 42)"
            self.setting_btn.setStyleSheet(f"""
                QPushButton {{
                    {FONT_STYLE_BASE}
                    background-color: {bg};
                    color: {fg};
                    border: none;
                    border-radius: 6px;
                    padding: 3px 9px;
                }}
                QPushButton:hover {{
                    background-color: {hover_bg};
                }}
            """)
        else:
            bg = "rgba(255, 255, 255, 18)" if is_dark else "#F4F4F5"
            fg = "#E4E4E7" if is_dark else PALETTE_BLACK
            hover_bg = "rgba(255, 255, 255, 34)" if is_dark else "#E4E4E7"
            hover_fg = PALETTE_ROSE_LIGHT if is_dark else PALETTE_ROSE
            self.setting_btn.setStyleSheet(f"""
                QPushButton {{
                    {FONT_STYLE_BASE}
                    background-color: {bg};
                    color: {fg};
                    border: none;
                    border-radius: 6px;
                    padding: 3px 9px;
                }}
                QPushButton:hover {{
                    background-color: {hover_bg};
                    color: {hover_fg};
                }}
            """)

    def on_opacity_slider_changed(self, value: int):
        self.reset_inactivity_timer()
        self.apply_transparency_theme(value, save=True)

    def set_transparency_from_preset(self, value: int):
        self.reset_inactivity_timer()
        clamped = clamp_transparency(value)
        if self.opacity_slider.value() != clamped:
            self.opacity_slider.setValue(clamped)
        else:
            self.apply_transparency_theme(clamped, save=True)

    def apply_transparency_theme(self, transparency: int, save: bool = True):
        t = clamp_transparency(transparency)
        self.transparency = t
        opacity_pct = 100 - t
        is_dark = (t > 0)

        # Update status label inside Setting Panel
        if t == 0:
            self.opacity_val_lbl.setText("0% (\u767d\u5e95)")
        elif t == 95:
            self.opacity_val_lbl.setText("95% (\u6700\u4f4e5%\u53ef\u89c1)")
        else:
            self.opacity_val_lbl.setText(f"{t}% (\u53ef\u89c1{opacity_pct}%)")

        rose_accent = PALETTE_ROSE_LIGHT if is_dark else PALETTE_ROSE
        rose_pill_bg = "rgba(244, 63, 94, 34)" if is_dark else "rgba(225, 29, 72, 24)"
        self.cp_title_lbl.setStyleSheet(
            f"{FONT_STYLE_BASE} color: {'#F4F4F5' if is_dark else PALETTE_BLACK}; background: transparent; border: none;"
        )
        self.opacity_val_lbl.setStyleSheet(
            f"{FONT_STYLE_BASE} color: {rose_accent}; background: {rose_pill_bg}; "
            f"border-radius: 5px; padding: 2px 7px;"
        )

        # Update slider styling
        groove_bg = "rgba(255, 255, 255, 34)" if is_dark else "rgba(24, 24, 27, 38)"
        handle_bg = "#18181B" if is_dark else "#FFFFFF"
        self.opacity_slider.setStyleSheet(f"""
            QSlider::groove:horizontal {{
                height: 5px;
                background: {groove_bg};
                border-radius: 2px;
            }}
            QSlider::sub-page:horizontal {{
                background: {rose_accent};
                border-radius: 2px;
            }}
            QSlider::handle:horizontal {{
                background: {handle_bg};
                border: 2px solid {rose_accent};
                width: 13px;
                height: 13px;
                margin: -4px 0;
                border-radius: 7px;
            }}
            QSlider::handle:horizontal:hover {{
                border: 2px solid {PALETTE_ORANGE_LIGHT if is_dark else PALETTE_ORANGE};
            }}
        """)

        # Update preset pill highlights
        for btn, p_val in self.preset_buttons:
            is_cur = (p_val == t)
            if is_cur:
                btn.setStyleSheet(f"""
                    QPushButton {{
                        {FONT_STYLE_BASE}
                        background-color: {PALETTE_ROSE};
                        color: #FFFFFF;
                        border: none;
                        border-radius: 5px;
                        padding: 3px 6px;
                    }}
                """)
            else:
                p_bg = "rgba(255, 255, 255, 18)" if is_dark else "rgba(24, 24, 27, 14)"
                p_fg = "#E4E4E7" if is_dark else PALETTE_BLACK
                p_hv = "rgba(244, 63, 94, 34)" if is_dark else "rgba(225, 29, 72, 24)"
                btn.setStyleSheet(f"""
                    QPushButton {{
                        {FONT_STYLE_BASE}
                        background-color: {p_bg};
                        color: {p_fg};
                        border: none;
                        border-radius: 5px;
                        padding: 3px 6px;
                    }}
                    QPushButton:hover {{
                        background-color: {p_hv};
                        color: {rose_accent};
                    }}
                """)

        if not is_dark:
            # 0% Transparency -> Pure White Solid Background (#FFFFFF)
            self.shadow_effect.setEnabled(True)
            self.card.setStyleSheet(f"""
                QWidget#mainCard {{
                    {FONT_STYLE_BASE}
                    background-color: #FFFFFF;
                    border: none;
                    border-radius: 12px;
                }}
            """)
            ctrl_bg = "#F4F4F5"
            ctrl_hover = "#E4E4E7"
            text_fg = PALETTE_BLACK
            cp_bg = "#FAFAFA"
            cp_border = "1px solid #E4E4E7"
            count_bg = PALETTE_BLACK
            count_fg = "#FFFFFF"
            count_border = "none"
            scroll_col = "rgba(24, 24, 27, 70)"
            combo_popup_bg = "#FAFAFA"
            combo_popup_border = "1px solid #D4D4D8"
            combo_popup_fg = PALETTE_BLACK
        else:
            # >0% Transparency -> Crystal-Clear Dark Black-Gray Glass (rgba(18, 20, 24, alpha))
            self.shadow_effect.setEnabled(False)
            card_alpha = max(13, int(round(255 * opacity_pct / 100.0)))
            edge_alpha = max(16, min(52, int(card_alpha * 0.22)))

            self.card.setStyleSheet(f"""
                QWidget#mainCard {{
                    {FONT_STYLE_BASE}
                    background-color: rgba(18, 20, 24, {card_alpha});
                    border: 1px solid rgba(255, 255, 255, {edge_alpha});
                    border-radius: 12px;
                }}
            """)
            sub_alpha = max(12, min(30, int(card_alpha * 0.14)))
            sub_hover = max(22, min(48, int(card_alpha * 0.24)))
            ctrl_bg = f"rgba(255, 255, 255, {sub_alpha})"
            ctrl_hover = f"rgba(255, 255, 255, {sub_hover})"
            text_fg = "#F4F4F5"
            cp_bg = f"rgba(255, 255, 255, {max(14, min(34, int(card_alpha * 0.16)))})"
            cp_border = f"1px solid rgba(255, 255, 255, {max(16, min(46, int(card_alpha * 0.20)))})"
            count_bg = f"rgba(255, 255, 255, {max(18, min(42, int(card_alpha * 0.18)))})"
            count_fg = "#F4F4F5"
            count_border = f"1px solid rgba(255, 255, 255, {max(16, min(44, int(card_alpha * 0.20)))})"
            scroll_col = "rgba(255, 255, 255, 58)"
            combo_popup_bg = "#181A1F"
            combo_popup_border = "1px solid rgba(255, 255, 255, 36)"
            combo_popup_fg = "#F4F4F5"

        self.setting_panel.setStyleSheet(f"""
            QFrame#settingPanel {{
                background-color: {cp_bg};
                border: {cp_border};
                border-radius: 8px;
            }}
        """)

        self.count_lbl.setStyleSheet(
            f"{FONT_STYLE_BASE} color: {count_fg}; background: {count_bg}; "
            f"border: {count_border}; border-radius: 5px; padding: 2px 8px;"
        )

        self.sort_combo.setStyleSheet(f"""
            QComboBox {{
                {FONT_STYLE_BASE}
                background-color: {ctrl_bg};
                color: {text_fg};
                border: none;
                border-radius: 6px;
                padding: 3px 9px;
                min-width: 142px;
            }}
            QComboBox:hover {{
                background-color: {ctrl_hover};
            }}
            QComboBox::drop-down {{
                border: none;
            }}
            QComboBox QAbstractItemView {{
                background-color: {combo_popup_bg};
                color: {combo_popup_fg};
                border: {combo_popup_border};
                selection-background-color: rgba(244, 63, 94, 42);
                selection-color: {rose_accent};
                outline: none;
            }}
        """)

        # Borderless search box with zero focus border highlight
        self.search_input.setStyleSheet(f"""
            QLineEdit {{
                {FONT_STYLE_BASE}
                background-color: {ctrl_bg};
                color: {text_fg};
                border: none;
                outline: none;
                border-radius: 7px;
                padding: 6px 10px;
            }}
            QLineEdit:focus {{
                background-color: {ctrl_hover};
                border: none;
                outline: none;
            }}
        """)

        self.list_widget.setStyleSheet(f"""
            QListWidget {{
                background-color: transparent;
                border: none;
                outline: none;
            }}
            QListWidget::item {{
                background-color: transparent;
                border: none;
                padding: 0px;
            }}
            QScrollBar:vertical {{
                width: 5px;
                background: transparent;
            }}
            QScrollBar::handle:vertical {{
                background: {scroll_col};
                border-radius: 2px;
                min-height: 24px;
            }}
            QScrollBar::add-line:vertical, QScrollBar::sub-line:vertical {{
                height: 0px;
            }}
        """)

        self.refresh_btn.setStyleSheet(f"""
            QPushButton {{
                {FONT_STYLE_BASE}
                background-color: {ctrl_bg};
                color: {text_fg};
                border: none;
                border-radius: 6px;
                padding: 5px 12px;
            }}
            QPushButton:hover {{
                background-color: {ctrl_hover};
                color: {rose_accent};
            }}
        """)

        act_bg = "rgba(251, 146, 60, 32)" if is_dark else "rgba(194, 65, 12, 26)"
        act_hv = "rgba(251, 146, 60, 52)" if is_dark else "rgba(194, 65, 12, 46)"
        act_fg = PALETTE_ORANGE_LIGHT if is_dark else PALETTE_ORANGE
        self.activate_selected_btn.setStyleSheet(f"""
            QPushButton {{
                {FONT_STYLE_BASE}
                background-color: {act_bg};
                color: {act_fg};
                border: none;
                border-radius: 6px;
                padding: 5px 14px;
            }}
            QPushButton:hover {{
                background-color: {act_hv};
            }}
        """)

        if self.is_confirming_close_all:
            self.apply_close_all_confirm_style()
        else:
            self.apply_close_all_normal_style()

        self._update_setting_btn_style()

        # Update all existing list rows immediately
        cur_row = self.list_widget.currentRow()
        for i in range(self.list_widget.count()):
            item = self.list_widget.item(i)
            widget = self.list_widget.itemWidget(item)
            if isinstance(widget, WindowRowWidget):
                widget.update_style(i == cur_row, t)

        if save:
            self.save_config_timer.start(220)

    # --- All-Edge Borderless Resize, Drag-to-Move & Activity Reset Event Filter ---
    def _detect_resize_edges(self, local_pos) -> str:
        x, y = local_pos.x(), local_pos.y()
        w, h = self.width(), self.height()
        m = self.RESIZE_MARGIN
        edges = ""
        if y <= m:
            edges += "T"
        elif y >= h - m:
            edges += "B"
        if x <= m:
            edges += "L"
        elif x >= w - m:
            edges += "R"
        return edges

    def _apply_edge_cursor(self, edges: str):
        if edges in ("TL", "BR"):
            self.setCursor(CURSOR_FDIAG)
        elif edges in ("TR", "BL"):
            self.setCursor(CURSOR_BDIAG)
        elif edges in ("L", "R"):
            self.setCursor(CURSOR_HOR)
        elif edges in ("T", "B"):
            self.setCursor(CURSOR_VER)
        else:
            self.unsetCursor()

    def eventFilter(self, obj, event):
        if not self.isVisible():
            return super().eventFilter(obj, event)

        ev_type = event.type()
        t_move = QtCore.QEvent.Type.MouseMove if hasattr(QtCore.QEvent, "Type") else QtCore.QEvent.MouseMove
        t_press = QtCore.QEvent.Type.MouseButtonPress if hasattr(QtCore.QEvent, "Type") else QtCore.QEvent.MouseButtonPress
        t_release = QtCore.QEvent.Type.MouseButtonRelease if hasattr(QtCore.QEvent, "Type") else QtCore.QEvent.MouseButtonRelease
        t_wheel = QtCore.QEvent.Type.Wheel if hasattr(QtCore.QEvent, "Type") else QtCore.QEvent.Wheel
        t_key = QtCore.QEvent.Type.KeyPress if hasattr(QtCore.QEvent, "Type") else QtCore.QEvent.KeyPress

        if ev_type in (t_move, t_press, t_release, t_wheel, t_key):
            if isinstance(obj, QWidget) and (obj is self or self.isAncestorOf(obj)):
                self.reset_inactivity_timer()

                if ev_type in (t_move, t_press, t_release):
                    gpos = event.globalPosition().toPoint() if hasattr(event, "globalPosition") else event.globalPos()
                    lpos = self.mapFromGlobal(gpos)

                    if ev_type == t_move:
                        if self._resize_edges and self._resize_start_geom is not None:
                            dx = gpos.x() - self._resize_start_global.x()
                            dy = gpos.y() - self._resize_start_global.y()
                            geom = QRect(self._resize_start_geom)
                            min_w, min_h = self.minimumWidth(), self.minimumHeight()

                            if "L" in self._resize_edges:
                                new_left = min(geom.right() - min_w + 1, geom.left() + dx)
                                geom.setLeft(new_left)
                            if "R" in self._resize_edges:
                                new_w = max(min_w, geom.width() + dx)
                                geom.setWidth(new_w)
                            if "T" in self._resize_edges:
                                new_top = min(geom.bottom() - min_h + 1, geom.top() + dy)
                                geom.setTop(new_top)
                            if "B" in self._resize_edges:
                                new_h = max(min_h, geom.height() + dy)
                                geom.setHeight(new_h)

                            self.setGeometry(geom)
                            return True

                        if self._is_dragging and self._drag_offset is not None:
                            self.move(gpos - self._drag_offset)
                            return True

                        edges = self._detect_resize_edges(lpos)
                        self._apply_edge_cursor(edges)

                    elif ev_type == t_press and event.button() == MOUSE_LEFT:
                        edges = self._detect_resize_edges(lpos)
                        if edges:
                            self._resize_edges = edges
                            self._resize_start_global = gpos
                            self._resize_start_geom = QRect(self.geometry())
                            return True

                        child = self.childAt(lpos)
                        if not isinstance(child, (QPushButton, QComboBox, QLineEdit, QSlider)) and not self.list_widget.isAncestorOf(child):
                            self._is_dragging = True
                            self._drag_offset = gpos - self.frameGeometry().topLeft()
                            return True

                    elif ev_type == t_release and event.button() == MOUSE_LEFT:
                        if self._resize_edges:
                            self._resize_edges = ""
                            self._resize_start_global = None
                            self._resize_start_geom = None
                            return True
                        if self._is_dragging:
                            self._is_dragging = False
                            self._drag_offset = None
                            return True

        return super().eventFilter(obj, event)

    def apply_close_all_normal_style(self):
        is_dark = (self.transparency > 0)
        bg = "rgba(244, 63, 94, 32)" if is_dark else "rgba(225, 29, 72, 24)"
        hv = "rgba(244, 63, 94, 52)" if is_dark else "rgba(225, 29, 72, 44)"
        fg = PALETTE_ROSE_LIGHT if is_dark else PALETTE_ROSE
        self.close_all_btn.setText("Close All")
        self.close_all_btn.setStyleSheet(f"""
            QPushButton {{
                {FONT_STYLE_BASE}
                background-color: {bg};
                color: {fg};
                border: none;
                border-radius: 6px;
                padding: 5px 12px;
            }}
            QPushButton:hover {{
                background-color: {hv};
            }}
        """)

    def apply_close_all_confirm_style(self):
        self.close_all_btn.setText("Confirm Close All?")
        self.close_all_btn.setStyleSheet(f"""
            QPushButton {{
                {FONT_STYLE_BASE}
                background-color: {PALETTE_ROSE};
                color: #FFFFFF;
                border: none;
                border-radius: 6px;
                padding: 5px 12px;
            }}
            QPushButton:hover {{
                background-color: {PALETTE_ROSE_DEEP};
            }}
        """)

    def reset_close_all_confirm(self):
        self.is_confirming_close_all = False
        self.apply_close_all_normal_style()

    def schedule_multi_stage_refresh(self):
        for delay_ms in (180, 480, 950):
            QTimer.singleShot(delay_ms, lambda: self.refresh_windows(reposition=False))

    def show_at(self, x: int, y: int):
        if x == 0 and y == 0:
            pt = wintypes.POINT()
            if user32.GetCursorPos(ctypes.byref(pt)):
                x, y = pt.x, pt.y
        self.anchor_x = x
        self.anchor_y = y
        self.selected_hwnd = 0
        self.search_input.clear()
        self.reset_close_all_confirm()

        if not self.has_initialized_size:
            self.resize(DEFAULT_PANEL_WIDTH, DEFAULT_PANEL_HEIGHT)
            self.has_initialized_size = True

        self.refresh_windows(reposition=True)

        self._prev_mouse_down = bool(
            (user32.GetAsyncKeyState(0x01) & 0x8000)
            or (user32.GetAsyncKeyState(0x02) & 0x8000)
            or (user32.GetAsyncKeyState(0x04) & 0x8000)
        )

        self.show()
        self.raise_()
        self.activateWindow()
        self.search_input.setFocus()

        self.reset_inactivity_timer()
        self.outside_click_timer.start()

    def refresh_windows(self, reposition: bool = False):
        self.reset_inactivity_timer()
        my_hwnd = int(self.winId()) if self.winId() else 0
        wins, mon_rect, work_rect = get_monitor_windows(self.anchor_x, self.anchor_y, exclude_hwnd=my_hwnd)
        self.all_windows = wins

        kw = self.search_input.text().strip().lower()
        if kw and len(wins) > 0:
            has_match = any(
                kw in it["title"].lower() or kw in it["proc_name"].lower() or kw in it["proc_display"].lower()
                for it in wins
            )
            if not has_match:
                self.search_input.blockSignals(True)
                self.search_input.clear()
                self.search_input.blockSignals(False)

        self.render_list()

        if reposition:
            wL, wT, wR, wB = work_rect
            avail_w = max(360, wR - wL - 24)
            avail_h = max(280, wB - wT - 24)
            panel_w = min(self.width(), avail_w)
            panel_h = min(self.height(), avail_h)
            if panel_w != self.width() or panel_h != self.height():
                self.resize(panel_w, panel_h)

            pos_x = max(wL + 12, min(self.anchor_x - panel_w // 2, wR - panel_w - 12))
            pos_y = max(wT + 12, min(self.anchor_y - 40, wB - panel_h - 12))
            self.move(pos_x, pos_y)

    def on_sort_mode_changed(self):
        mode = normalize_sort_mode(self.sort_combo.currentData())
        self.sort_mode = mode
        save_sort_mode_config(mode)
        self.render_list()

    def sort_windows(self, items: list) -> list:
        mode = normalize_sort_mode(self.sort_combo.currentData())
        if mode == "left_to_right":
            # 1. Left-to-right, then top-to-bottom (20px tolerance prevents DWM shadow border jitter)
            return sorted(
                items,
                key=lambda it: (round(it["rect"][0] / 20), round(it["rect"][1] / 20), it["z_order"]),
            )
        elif mode == "app_group":
            # 3. Group identical applications together (groups & items ordered by most recent usage)
            app_min_z = {}
            for it in items:
                key = (it["proc_display"].lower(), it["proc_name"].lower())
                if key not in app_min_z or it["z_order"] < app_min_z[key]:
                    app_min_z[key] = it["z_order"]
            return sorted(
                items,
                key=lambda it: (
                    app_min_z[(it["proc_display"].lower(), it["proc_name"].lower())],
                    it["proc_display"].lower(),
                    it["proc_name"].lower(),
                    it["z_order"],
                ),
            )
        else:
            # 2. Default (recent): Most recently used window order (Z-Order)
            return sorted(items, key=lambda it: it["z_order"])

    def render_list(self):
        self.reset_inactivity_timer()
        prev_hwnd = self.selected_hwnd
        if not prev_hwnd:
            cur_item = self.list_widget.currentItem()
            if cur_item:
                prev_hwnd = cur_item.data(Qt.ItemDataRole.UserRole if hasattr(Qt, "ItemDataRole") else Qt.UserRole) or 0

        kw = self.search_input.text().strip().lower()
        filtered = []
        for it in self.all_windows:
            if kw:
                if kw not in it["title"].lower() and kw not in it["proc_name"].lower() and kw not in it["proc_display"].lower():
                    continue
            filtered.append(it)

        sorted_items = self.sort_windows(filtered)
        self.list_widget.clear()

        target_row = 0
        for idx, info in enumerate(sorted_items):
            ico = get_window_icon(info["hwnd"], info["proc_path"])
            row_widget = WindowRowWidget(idx + 1, info, ico, self.transparency, self.list_widget)
            row_widget.activate_clicked.connect(self.activate_window_keep_open)
            row_widget.close_clicked.connect(self.close_single_window)

            item = QListWidgetItem(self.list_widget)
            item.setSizeHint(QSize(0, 40))
            item.setData(Qt.ItemDataRole.UserRole if hasattr(Qt, "ItemDataRole") else Qt.UserRole, info["hwnd"])
            self.list_widget.addItem(item)
            self.list_widget.setItemWidget(item, row_widget)

            if prev_hwnd and info["hwnd"] == prev_hwnd:
                target_row = idx
            elif not prev_hwnd and info["is_screen_top"]:
                target_row = idx

        total_all = len(self.all_windows)
        if kw and len(sorted_items) != total_all:
            self.count_lbl.setText(f"{len(sorted_items)}/{total_all} win")
        else:
            self.count_lbl.setText(f"{total_all} win")

        if len(sorted_items) > 0:
            self.list_widget.setCurrentRow(target_row)
            cur = self.list_widget.item(target_row)
            if cur:
                self.selected_hwnd = cur.data(Qt.ItemDataRole.UserRole if hasattr(Qt, "ItemDataRole") else Qt.UserRole) or 0
        else:
            self.selected_hwnd = 0

    def on_row_selected(self, row: int):
        self.reset_inactivity_timer()
        for i in range(self.list_widget.count()):
            item = self.list_widget.item(i)
            widget = self.list_widget.itemWidget(item)
            if isinstance(widget, WindowRowWidget):
                widget.update_style(i == row, self.transparency)

    def on_item_clicked(self, item: QListWidgetItem):
        self.reset_inactivity_timer()
        hwnd = item.data(Qt.ItemDataRole.UserRole if hasattr(Qt, "ItemDataRole") else Qt.UserRole) or 0
        if not hwnd:
            return
        if hwnd == self.selected_hwnd:
            self.activate_window_and_hide(hwnd)
        else:
            self.selected_hwnd = hwnd

    def on_item_double_clicked(self, item: QListWidgetItem):
        hwnd = item.data(Qt.ItemDataRole.UserRole if hasattr(Qt, "ItemDataRole") else Qt.UserRole) or 0
        if hwnd:
            self.activate_window_and_hide(hwnd)

    def activate_window_and_hide(self, hwnd: int):
        if hwnd:
            self.hide()
            activate_window_force(hwnd)

    def activate_window_keep_open(self, hwnd: int):
        """
        Activate target window in foreground while keeping this panel visible and topmost.
        """
        if not hwnd:
            return
        self.reset_inactivity_timer()
        self.selected_hwnd = hwnd
        self._keep_open_guard_until = time.monotonic() + 0.65

        activate_window_force(hwnd)

        def _reassert_topmost():
            if not self.isVisible():
                self.show()
            my_hwnd = int(self.winId()) if self.winId() else 0
            if my_hwnd:
                # HWND_TOPMOST (-1), SWP_NOSIZE | SWP_NOMOVE | SWP_NOACTIVATE | SWP_SHOWWINDOW = 0x0053
                user32.SetWindowPos(my_hwnd, -1, 0, 0, 0, 0, 0x0053)
            self.raise_()
            self.refresh_windows(reposition=False)

        QTimer.singleShot(60, _reassert_topmost)
        QTimer.singleShot(200, _reassert_topmost)

    def activate_current_selected_keep_open(self):
        cur = self.list_widget.currentItem()
        if cur:
            hwnd = cur.data(Qt.ItemDataRole.UserRole if hasattr(Qt, "ItemDataRole") else Qt.UserRole) or 0
            if hwnd:
                self.activate_window_keep_open(hwnd)

    def close_single_window(self, hwnd: int):
        self.reset_inactivity_timer()
        close_window_safe(hwnd)
        self.schedule_multi_stage_refresh()

    def close_same_app_windows(self, proc_name: str, proc_path: str, proc_display: str):
        self.reset_inactivity_timer()
        target_proc = proc_name.lower()
        target_path = proc_path.lower() if proc_path else ""
        targets = []
        for it in self.all_windows:
            same_proc = (it["proc_name"].lower() == target_proc)
            same_path = (target_path != "" and it["proc_path"].lower() == target_path)
            if same_proc or same_path:
                targets.append(it["hwnd"])

        for h in targets:
            close_window_safe(h)

        send_toast_notification(f"Closed {len(targets)} {proc_display} windows", 1500)
        self.schedule_multi_stage_refresh()

    def on_close_all_clicked(self):
        self.reset_inactivity_timer()
        if not self.all_windows:
            return
        if not self.is_confirming_close_all:
            self.is_confirming_close_all = True
            self.apply_close_all_confirm_style()
            self.confirm_reset_timer.start(3500)
            return

        self.confirm_reset_timer.stop()
        self.reset_close_all_confirm()
        total = len(self.all_windows)
        for it in self.all_windows:
            close_window_safe(it["hwnd"])
        send_toast_notification(f"Closed all {total} windows on display", 1600)
        self.schedule_multi_stage_refresh()

    def on_context_menu(self, pos):
        self.reset_inactivity_timer()
        item = self.list_widget.itemAt(pos)
        if not item:
            return
        widget = self.list_widget.itemWidget(item)
        if not isinstance(widget, WindowRowWidget):
            return

        info = widget.info
        hwnd = info["hwnd"]
        proc_name = info["proc_name"]
        proc_path = info["proc_path"]
        proc_display = info["proc_display"]
        same_count = sum(1 for it in self.all_windows if it["proc_name"].lower() == proc_name.lower())

        is_dark = (self.transparency > 0)
        menu_bg = "#181A1F" if is_dark else "#FAFAFA"
        menu_bd = "1px solid rgba(255, 255, 255, 36)" if is_dark else "1px solid #D4D4D8"
        menu_fg = "#F4F4F5" if is_dark else PALETTE_BLACK
        menu_sel_bg = "rgba(244, 63, 94, 42)" if is_dark else "rgba(225, 29, 72, 26)"
        menu_sel_fg = PALETTE_ROSE_LIGHT if is_dark else PALETTE_ROSE

        self.is_context_menu_open = True
        menu = QMenu(self)
        menu.setFont(make_ui_font(9, bold=False))
        menu.setStyleSheet(f"""
            QMenu {{
                {FONT_STYLE_BASE}
                background-color: {menu_bg};
                border: {menu_bd};
                border-radius: 8px;
                padding: 4px;
            }}
            QMenu::item {{
                padding: 6px 18px;
                border-radius: 5px;
                color: {menu_fg};
            }}
            QMenu::item:selected {{
                background-color: {menu_sel_bg};
                color: {menu_sel_fg};
            }}
        """)

        act_activate = menu.addAction("Activate Window")
        act_close = menu.addAction("Close Window")
        act_close_same = menu.addAction(f"Close All {proc_display} ({same_count})")
        menu.addSeparator()
        act_min = menu.addAction("Minimize Window")
        act_max = menu.addAction("Maximize / Restore")
        menu.addSeparator()
        act_setting = menu.addAction("Setting (\u900f\u660e\u5ea6\u8c03\u8282)")

        chosen = menu.exec(self.list_widget.mapToGlobal(pos))
        self.is_context_menu_open = False
        self.reset_inactivity_timer()

        if chosen == act_activate:
            self.activate_window_keep_open(hwnd)
        elif chosen == act_close:
            self.close_single_window(hwnd)
        elif chosen == act_close_same:
            self.close_same_app_windows(proc_name, proc_path, proc_display)
        elif chosen == act_min:
            user32.ShowWindow(hwnd, 6)
            self.schedule_multi_stage_refresh()
        elif chosen == act_max:
            if user32.IsZoomed(hwnd):
                user32.ShowWindow(hwnd, 9)
            else:
                user32.ShowWindow(hwnd, 3)
            self.schedule_multi_stage_refresh()
        elif chosen == act_setting:
            self.open_with_setting_panel()

    def keyPressEvent(self, event):
        self.reset_inactivity_timer()
        key = event.key()
        if key == KEY_ESC:
            self.hide()
            return
        if key in (KEY_RETURN, KEY_ENTER):
            cur = self.list_widget.currentItem()
            if cur:
                hwnd = cur.data(Qt.ItemDataRole.UserRole if hasattr(Qt, "ItemDataRole") else Qt.UserRole) or 0
                if hwnd:
                    self.activate_window_and_hide(hwnd)
            return
        if key == KEY_DELETE:
            cur = self.list_widget.currentItem()
            if cur:
                hwnd = cur.data(Qt.ItemDataRole.UserRole if hasattr(Qt, "ItemDataRole") else Qt.UserRole)
                if hwnd:
                    self.close_single_window(hwnd)
            return
        super().keyPressEvent(event)

    def changeEvent(self, event):
        ev_type = event.type()
        act_change = QtCore.QEvent.Type.ActivationChange if hasattr(QtCore.QEvent, "Type") else QtCore.QEvent.ActivationChange
        if ev_type == act_change:
            if time.monotonic() < self._keep_open_guard_until:
                return
            if not self.isActiveWindow() and not self.is_context_menu_open:
                self.hide()
        super().changeEvent(event)


# ------------------------------------------------------------------------------
# 6. System Tray Controller (Left-Click Show List, Setting, Test Toast, Reload, Exit)
# ------------------------------------------------------------------------------
class WindowListTrayController:
    def __init__(self, app: QApplication, popup: MonitorWindowListPopup):
        self.app = app
        self.popup = popup
        self.tray = QSystemTrayIcon(resolve_tray_icon(), self.app)
        self.tray.setToolTip("Raymond Window List Manager (Click to Open)")

        self.menu = QMenu()
        self.menu.setFont(make_ui_font(9, bold=False))
        self.menu.setStyleSheet(f"""
            QMenu {{
                {FONT_STYLE_BASE}
                background-color: #181A1F;
                border: 1px solid rgba(255, 255, 255, 36);
                border-radius: 8px;
                padding: 4px;
            }}
            QMenu::item {{
                padding: 6px 18px;
                border-radius: 5px;
                color: #F4F4F5;
            }}
            QMenu::item:selected {{
                background-color: rgba(244, 63, 94, 42);
                color: {PALETTE_ROSE_LIGHT};
            }}
        """)

        act_open = self.menu.addAction("Open Window List")
        act_setting = self.menu.addAction("Setting (Opacity)")
        act_test_toast = self.menu.addAction("Test Toast Notification")
        self.menu.addSeparator()
        act_reload = self.menu.addAction("Reload Service")
        act_exit = self.menu.addAction("Exit Service")

        act_open.triggered.connect(self.open_at_cursor)
        act_setting.triggered.connect(self.open_setting_panel)
        act_test_toast.triggered.connect(self.test_notification)
        act_reload.triggered.connect(self.reload_service)
        act_exit.triggered.connect(self.exit_service)

        self.tray.setContextMenu(self.menu)
        self.tray.activated.connect(self.on_tray_activated)
        self.tray.show()

    def open_at_cursor(self):
        pt = wintypes.POINT()
        if user32.GetCursorPos(ctypes.byref(pt)):
            self.popup.show_at(pt.x, pt.y)
        else:
            pos = QCursor.pos()
            self.popup.show_at(pos.x(), pos.y())

    def open_setting_panel(self):
        self.popup.open_with_setting_panel()

    def on_tray_activated(self, reason):
        if reason == TRAY_TRIGGER:
            self.open_at_cursor()

    def test_notification(self):
        send_toast_notification("Window List Service (Port 15058) is running.", 2000, "info", ensure_server=True)

    def reload_service(self):
        cleanup_mutex()
        pyw = sys.executable
        if pyw.lower().endswith("python.exe"):
            cand = Path(pyw).with_name("pythonw.exe")
            if cand.exists():
                pyw = str(cand)
        creation_flags = getattr(subprocess, "CREATE_NO_WINDOW", 0x08000000)
        subprocess.Popen([pyw, str(Path(__file__).resolve())], cwd=str(SCRIPT_DIR), creationflags=creation_flags)
        self.tray.hide()
        self.app.quit()

    def exit_service(self):
        self.tray.hide()
        cleanup_mutex()
        self.app.quit()


# ------------------------------------------------------------------------------
# 7. Local HTTP Control Server (127.0.0.1:15058)
# ------------------------------------------------------------------------------
class RequestHandler(BaseHTTPRequestHandler):
    def log_message(self, format, *args):
        pass

    def _send_ok(self, body: str = "OK"):
        data = body.encode("utf-8")
        self.send_response(200)
        self.send_header("Content-Type", "text/plain; charset=utf-8")
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)

    def do_GET(self):
        if self.path == "/ping":
            self._send_ok("OK")
        elif self.path == "/show":
            g_bridge.show_signal.emit(0, 0)
            self._send_ok("OK")
        elif self.path in ("/control", "/setting"):
            g_bridge.show_control_signal.emit()
            self._send_ok("OK")
        else:
            self._send_ok("READY")

    def do_POST(self):
        content_len = int(self.headers.get("Content-Length", 0))
        raw = self.rfile.read(content_len).decode("utf-8", errors="ignore") if content_len > 0 else "{}"
        if self.path == "/show":
            try:
                payload = json.loads(raw)
                mx = int(payload.get("x", 0))
                my = int(payload.get("y", 0))
            except Exception:
                mx, my = 0, 0
            g_bridge.show_signal.emit(mx, my)
            self._send_ok("OK")
        elif self.path in ("/control", "/setting"):
            g_bridge.show_control_signal.emit()
            self._send_ok("OK")
        else:
            self._send_ok("OK")


def run_http_server():
    server = HTTPServer(("127.0.0.1", PORT), RequestHandler)
    server.serve_forever()


def main():
    app = QApplication(sys.argv)
    app.setQuitOnLastWindowClosed(False)
    app.setWindowIcon(resolve_tray_icon())

    popup = MonitorWindowListPopup()
    g_bridge.show_signal.connect(popup.show_at)
    g_bridge.show_control_signal.connect(popup.open_with_setting_panel)

    tray_ctrl = WindowListTrayController(app, popup)

    t = threading.Thread(target=run_http_server, daemon=True)
    t.start()

    sys.exit(app.exec())


if __name__ == "__main__":
    main()