# Hotkey-R Codebase — 第 2/3 卷 (完整模块化代码归档)

> **生成时间**：2027-01-03 00:25:53  
> **根目录位置**：`C:\Users\raymond\Desktop\Hotkey-R`  
> **当前分卷**：`all-AHKs-part2.md`（序号 **39 ~ 76** | **38** 个文件 | **14870** 行 | 源码大小 **537.37 KB**）  
> **全局总计**：共 **3** 卷 | **129** 个模块与脚本 | 总行数：**40473** 行 | 源码总大小：**1522.33 KB**  

---

## 📦 分卷总览 (Volume Map)

| 分卷 | 文件名 | 序号范围 | 文件数 | 代码行数 | 源码大小 (KB) |
| :---: | :--- | :---: | :---: | :---: | :---: |
| 1/3 | `all-AHKs-part1.md` | 01 ~ 38 | 38 | 10754 | 457.1 |
| 2/3 | `all-AHKs-part2.md` **(当前卷)** | 39 ~ 76 | 38 | 14870 | 537.37 |
| 3/3 | `all-AHKs-part3.md` | 77 ~ 129 | 53 | 14849 | 527.85 |

---

## 📑 本卷模块与文件索引 (Part 2/3)

| 序号 | 文件名 | 相对路径 | 文件类型 | 大小 (KB) | 代码行数 |
| :---: | :--- | :--- | :---: | :---: | :---: |
| 39 | `window_list_server.py` | `Z-Modules\window_list_server.py` | Python 脚本 | 93.93 | 2398 |
| 40 | `HkAutoReload.ahk` | `Z-Modules\Hotkeys\HkAutoReload.ahk` | AutoHotkey 脚本 | 13.42 | 301 |
| 41 | `HkFunctionKeys.ahk` | `Z-Modules\Hotkeys\HkFunctionKeys.ahk` | AutoHotkey 脚本 | 15.28 | 565 |
| 42 | `HkMouseAndSideButtons.ahk` | `Z-Modules\Hotkeys\HkMouseAndSideButtons.ahk` | AutoHotkey 脚本 | 32.48 | 925 |
| 43 | `HkMultiTap.ahk` | `Z-Modules\Hotkeys\HkMultiTap.ahk` | AutoHotkey 脚本 | 1.51 | 57 |
| 44 | `HkPrefixLayers.ahk` | `Z-Modules\Hotkeys\HkPrefixLayers.ahk` | AutoHotkey 脚本 | 5.35 | 186 |
| 45 | `HkState.ahk` | `Z-Modules\Hotkeys\HkState.ahk` | AutoHotkey 脚本 | 10.1 | 285 |
| 46 | `HkWindowAndTile.ahk` | `Z-Modules\Hotkeys\HkWindowAndTile.ahk` | AutoHotkey 脚本 | 19.28 | 606 |
| 47 | `WtmAutoTile.ahk` | `Z-Modules\WindowTileManager\WtmAutoTile.ahk` | AutoHotkey 脚本 | 28.14 | 743 |
| 48 | `WtmGeometry.ahk` | `Z-Modules\WindowTileManager\WtmGeometry.ahk` | AutoHotkey 脚本 | 20.64 | 510 |
| 49 | `WtmPinManager.ahk` | `Z-Modules\WindowTileManager\WtmPinManager.ahk` | AutoHotkey 脚本 | 15.17 | 433 |
| 50 | `WtmState.ahk` | `Z-Modules\WindowTileManager\WtmState.ahk` | AutoHotkey 脚本 | 7.62 | 196 |
| 51 | `WtmTileActions.ahk` | `Z-Modules\WindowTileManager\WtmTileActions.ahk` | AutoHotkey 脚本 | 39.29 | 1044 |
| 52 | `WtmWinUtil.ahk` | `Z-Modules\WindowTileManager\WtmWinUtil.ahk` | AutoHotkey 脚本 | 18.25 | 554 |
| 53 | `AzSearch.ahk` | `Z-Modules\browser\AzSearch.ahk` | AutoHotkey 脚本 | 5.21 | 145 |
| 54 | `CalcPlot3DSearch.ahk` | `Z-Modules\browser\CalcPlot3DSearch.ahk` | AutoHotkey 脚本 | 9.73 | 263 |
| 55 | `KuboSearch.ahk` | `Z-Modules\browser\KuboSearch.ahk` | AutoHotkey 脚本 | 6.48 | 177 |
| 56 | `PcbSearch.ahk` | `Z-Modules\browser\PcbSearch.ahk` | AutoHotkey 脚本 | 4.36 | 114 |
| 57 | `SemiconductorSearch.ahk` | `Z-Modules\browser\SemiconductorSearch.ahk` | AutoHotkey 脚本 | 14.79 | 355 |
| 58 | `code_pack_config.json` | `Z-Modules\code-pack\code_pack_config.json` | JSON 配置文件 | 0.31 | 13 |
| 59 | `codes_pack.py` | `Z-Modules\code-pack\codes_pack.py` | Python 脚本 | 6.69 | 187 |
| 60 | `run.vbs` | `Z-Modules\code-pack\run.vbs` | VBScript 脚本 | 4.62 | 132 |
| 61 | `run_test_Python.bat` | `Z-Modules\code-pack\run_test_Python.bat` | Windows 批处理 | 2.01 | 75 |
| 62 | `__init__.py` | `Z-Modules\code-pack\modules\__init__.py` | Python 脚本 | 0.41 | 9 |
| 63 | `config.py` | `Z-Modules\code-pack\modules\config.py` | Python 脚本 | 6.16 | 237 |
| 64 | `packager.py` | `Z-Modules\code-pack\modules\packager.py` | Python 脚本 | 23.35 | 641 |
| 65 | `qt_compat.py` | `Z-Modules\code-pack\modules\qt_compat.py` | Python 脚本 | 10.43 | 362 |
| 66 | `theme.py` | `Z-Modules\code-pack\modules\theme.py` | Python 脚本 | 16.63 | 512 |
| 67 | `win_utils.py` | `Z-Modules\code-pack\modules\win_utils.py` | Python 脚本 | 14.78 | 428 |
| 68 | `__init__.py` | `Z-Modules\code-pack\widgets\__init__.py` | Python 脚本 | 0.36 | 14 |
| 69 | `drop_overlay.py` | `Z-Modules\code-pack\widgets\drop_overlay.py` | Python 脚本 | 3.72 | 116 |
| 70 | `file_tree.py` | `Z-Modules\code-pack\widgets\file_tree.py` | Python 脚本 | 21.55 | 543 |
| 71 | `setting_panel.py` | `Z-Modules\code-pack\widgets\setting_panel.py` | Python 脚本 | 7.88 | 202 |
| 72 | `__init__.py` | `Z-Modules\code-pack\widgets\main_Windows\__init__.py` | Python 脚本 | 0.54 | 13 |
| 73 | `drag_drop.py` | `Z-Modules\code-pack\widgets\main_Windows\drag_drop.py` | Python 脚本 | 11.16 | 313 |
| 74 | `pack_actions.py` | `Z-Modules\code-pack\widgets\main_Windows\pack_actions.py` | Python 脚本 | 10.12 | 244 |
| 75 | `ui_builder.py` | `Z-Modules\code-pack\widgets\main_Windows\ui_builder.py` | Python 脚本 | 19.05 | 525 |
| 76 | `window.py` | `Z-Modules\code-pack\widgets\main_Windows\window.py` | Python 脚本 | 16.58 | 447 |

---

## 💻 本卷代码正文详情 (Part 2/3)

### 39. `Z-Modules\window_list_server.py`

* **文件名**：`window_list_server.py`
* **相对路径**：`Z-Modules\window_list_server.py`
* **绝对路径**：`C:\Users\raymond\Desktop\Hotkey-R\Z-Modules\window_list_server.py`
* **文件类型**：Python 脚本 (`.py`)
* **代码行数**：2398 行

````python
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
````

---

### 40. `Z-Modules\Hotkeys\HkAutoReload.ahk`

* **文件名**：`HkAutoReload.ahk`
* **相对路径**：`Z-Modules\Hotkeys\HkAutoReload.ahk`
* **绝对路径**：`C:\Users\raymond\Desktop\Hotkey-R\Z-Modules\Hotkeys\HkAutoReload.ahk`
* **文件类型**：AutoHotkey 脚本 (`.ahk`)
* **代码行数**：301 行

````autohotkey
﻿#Requires AutoHotkey v2.0
; ==============================================================================
; 文件: Z-Modules\Hotkeys\HkAutoReload.ahk
; 说明: 代码编辑器 Ctrl+S 保存语法自检与 AHK / Python 双热重载引擎
; ==============================================================================

#HotIf IsScriptEditorActive()
~^s:: {
    HandleEditorSave()
}
#HotIf

IsScriptEditorActive() {
    if !WinActive("A")
        return false
    try {
        title := WinGetTitle("A")
        process := WinGetProcessName("A")
    } catch {
        return false
    }

    if (title == "")
        return false

    static editorPattern := "i)^(notepad|notepad\+\+|code|cursor|windsurf|sublime_text|scite|codium|zed|fleet|atom|hbuilderx|devenv|pycharm.*|idea.*|webstorm.*|clion.*|rider.*)\.exe$"
    if !RegExMatch(process, editorPattern)
        return false

    scriptBaseName := RegExReplace(A_ScriptName, "\.[^.]+$", "")
    isAhk := InStr(title, ".ahk") || InStr(title, A_ScriptName) || InStr(title, scriptBaseName)
    isPy  := InStr(title, ".py")

    return isAhk || isPy
}

HandleEditorSave() {
    Sleep(250)
    if !WinActive("A")
        return

    try {
        title := WinGetTitle("A")
    } catch {
        return
    }

    scriptBaseName := RegExReplace(A_ScriptName, "\.[^.]+$", "")
    isAhk := InStr(title, ".ahk") || InStr(title, A_ScriptName) || InStr(title, scriptBaseName)
    isPy  := InStr(title, ".py")

    if (isAhk) {
        AutoReloadScript()
    } else if (isPy) {
        AutoReloadPythonScript(title)
    }
}

AutoReloadScript() {
    exe := SysUtils.GetAhkExe()
    validateCmd := '"' exe '" /validate /ErrorStdOut "' A_ScriptFullPath '"'

    exitCode := 0
    errDetail := ""
    try {
        shell := ComObject("WScript.Shell")
        exec := shell.Exec(validateCmd)
        while (exec.Status == 0) {
            Sleep(15)
        }
        exitCode := exec.ExitCode
        errDetail := Trim(exec.StdErr.ReadAll(), " `t`r`n")
    } catch {
        try {
            exitCode := RunWait(validateCmd, , "Hide")
        } catch {
            exitCode := -1
        }
    }

    if (exitCode != 0) {
        msg := "⚠️ AHK 脚本语法检测未通过，取消自动重载以防止崩溃！"
        if (errDetail != "")
            msg .= "`n" . errDetail
        else
            msg .= "`n请检查刚刚修改的代码语法后再次保存。"
        SysUtils.ShowReloadFailedGui(msg)
        return
    }

    try {
        FileOpen(PATH_ReloadFlag, "w").Write("1")
    }

    Reload()
}

AutoReloadPythonScript(activeTitle) {
    targetPyName := ""
    if RegExMatch(activeTitle, "i)([a-zA-Z0-9_\-\.]+\.py)", &mName) {
        targetPyName := mName[1]
    }

    targetPyPath := ResolvePythonScriptPath(targetPyName, activeTitle)
    if (targetPyPath == "" || !FileExist(targetPyPath)) {
        if InStr(activeTitle, "lens_server") {
            targetPyPath := APP_GoogleLensServerPy
            targetPyName := "lens_server.py"
        } else if InStr(activeTitle, "notification_server") {
            targetPyPath := APP_NotificationServerPy
            targetPyName := "notification_server.py"
        } else if InStr(activeTitle, "window_list_server") {
            targetPyPath := APP_WindowListServerPy
            targetPyName := "window_list_server.py"
        } else if InStr(activeTitle, "pinned_cluster_server") {
            targetPyPath := APP_PinnedClusterServerPy
            targetPyName := "pinned_cluster_server.py"
        } else if InStr(activeTitle, "paste_image_core") {
            targetPyPath := A_ScriptDir "\Z-Modules\paste-image\paste_image_core.py"
            targetPyName := "paste_image_core.py"
        } else if InStr(activeTitle, "paste_image_dialog") {
            targetPyPath := A_ScriptDir "\Z-Modules\paste-image\paste_image_dialog.py"
            targetPyName := "paste_image_dialog.py"
        } else if InStr(activeTitle, "paste_image_server") {
            targetPyPath := APP_PasteImageServerPy
            targetPyName := "paste_image_server.py"
        } else if InStr(activeTitle, "prompt_server") {
            targetPyPath := APP_PromptServerPy
            targetPyName := "prompt_server.py"
        } else if InStr(activeTitle, "news_manager") {
            targetPyPath := APP_NewsManagerPy
            targetPyName := "news_manager.py"
        } else if InStr(activeTitle, "bat_launcher_builder") {
            targetPyPath := APP_BatLauncherBuilderPy
            targetPyName := "bat_launcher_builder.py"
        } else if InStr(activeTitle, "vbs_launcher_builder") {
            targetPyPath := APP_VbsLauncherBuilderPy
            targetPyName := "vbs_launcher_builder.py"
        } else if InStr(activeTitle, "code-pack-script-generator") {
            targetPyPath := APP_CodePackGeneratorPy
            targetPyName := "code-pack-script-generator.py"
        } else if InStr(activeTitle, "codes_pack") {
            targetPyPath := APP_CodePacker
            targetPyName := "codes_pack.py"
        }
    }

    if (targetPyPath != "" && FileExist(targetPyPath)) {
        SplitPath(targetPyPath, &pyFileName, &pyDir)
        pyExe := ResolvePythonInterpreter(pyDir)

        checkCmd := '"' pyExe '" -m py_compile "' targetPyPath '"'
        exitCode := 0
        try {
            exitCode := RunWait(checkCmd, pyDir, "Hide")
        } catch {
            exitCode := -1
        }

        if (exitCode != 0) {
            SysUtils.ShowReloadFailedGui("⚠️ Python 语法检测未通过，取消热重载！`n文件：" . pyFileName . "`n请检查刚刚修改的 Python 代码语法后重新保存。")
            return
        }

        if (pyFileName = "notification_server.py") {
            RestartPythonProcessByScript(pyFileName, targetPyPath, pyDir)
            Sleep(250)
            SysUtils.ShowTip("🔔 " . pyFileName . " 语法检测通过！`n独立通知中心已自动热重载完成。", -2200)
        } else if (pyFileName = "window_list_server.py") {
            RestartPythonProcessByScript(pyFileName, targetPyPath, pyDir)
            Sleep(250)
            SysUtils.ShowTip("🪟 " . pyFileName . " 语法检测通过！`n桌面窗口列表服务已自动热重载完成。", -2200)
        } else if (pyFileName = "pinned_cluster_server.py") {
            RestartPythonProcessByScript(pyFileName, targetPyPath, pyDir)
            Sleep(250)
            SysUtils.ShowTip("📌 " . pyFileName . " 语法检测通过！`n固定悬浮图标服务已自动热重载完成。", -2200)
        } else if (pyFileName = "paste_image_server.py" || pyFileName = "paste_image_core.py" || pyFileName = "paste_image_dialog.py") {
            PasteImageManager.RestartServer(false)
            Sleep(250)
            SysUtils.ShowTip("🖼️ " . pyFileName . " 语法检测通过！`n剪贴板图片粘贴服务已自动热重载完成。", -2200)
        } else if (pyFileName = "prompt_server.py") {
            RestartPythonProcessByScript(pyFileName, targetPyPath, pyDir)
            Sleep(250)
            SysUtils.ShowTip("📝 " . pyFileName . " 语法检测通过！`n提示词管理服务已自动热重载完成。", -2200)
        } else if (pyFileName = "news_manager.py") {
            RestartPythonProcessByScript(pyFileName, targetPyPath, pyDir, true, "--background")
            Sleep(250)
            SysUtils.ShowTip("📰 " . pyFileName . " 语法检测通过！`n新闻网站管理服务已自动热重载完成。", -2200)
        } else if (pyFileName = "lens_server.py") {
            RestartLensServerProcess()
            SysUtils.ShowTip("🐍 " . pyFileName . " 语法检测通过！`nGoogle Lens 后台服务已自动热重载完成。", -2500)
        } else if (pyFileName = "translator-en.py") {
            RestartPythonProcessByScript(pyFileName, targetPyPath, pyDir)
            Sleep(250)
            SysUtils.ShowTip("🐍 " . pyFileName . " 语法检测通过！`n英英词典服务后台已自动热重载完成。", -2500)
        } else if (pyFileName = "translator-cn.py") {
            RestartPythonProcessByScript(pyFileName, targetPyPath, pyDir)
            Sleep(250)
            SysUtils.ShowTip("🐍 " . pyFileName . " 语法检测通过！`n中英翻译服务后台已自动热重载完成。", -2500)
        } else if (pyFileName = "replace.py") {
            RestartPythonProcessByScript(pyFileName, targetPyPath, pyDir)
            Sleep(250)
            SysUtils.ShowTip("🐍 " . pyFileName . " 语法检测通过！`n划词替换翻译服务已自动热重载完成。", -2500)
        } else {
            reloaded := RestartPythonProcessByScript(pyFileName, targetPyPath, pyDir, false)
            if reloaded {
                SysUtils.ShowTip("🐍 " . pyFileName . " 语法检测通过并已自动热重启！", -2200)
            } else {
                SysUtils.ShowTip("✅ " . pyFileName . " 语法检测通过，代码保存成功！", -1800)
            }
        }
    } else {
        SysUtils.ShowTip("✅ Python 代码已保存", -1500)
    }
}

ResolvePythonScriptPath(pyName, fullTitle) {
    if RegExMatch(fullTitle, 'i)([a-zA-Z]:\\[^:*?"<>|\r\n]+\.py)', &mPath) {
        if FileExist(mPath[1])
            return mPath[1]
    }

    if (pyName == "")
        return ""

    global APP_GoogleLensServerPy, APP_NotificationServerPy, APP_WindowListServerPy, APP_PinnedClusterServerPy, APP_PasteImageServerPy, APP_PromptServerPy, APP_NewsManagerPy, APP_PWAManagerPy, APP_LauncherManagerPy, APP_BatLauncherBuilderPy, APP_VbsLauncherBuilderPy
    global APP_TranslatorEnPy, APP_TranslatorCnPy, APP_TranslateReplacePy, APP_CodePacker, APP_CodePackGeneratorPy, APP_CreateBlank, APP_CreateShortcut, APP_CopyTemplate, APP_AssetsGalleryMd, APP_SymbolInputPy

    knownPaths := [
        IsSet(APP_NotificationServerPy) ? APP_NotificationServerPy : "",
        A_ScriptDir "\Z-Modules\notification_server.py",
        IsSet(APP_WindowListServerPy) ? APP_WindowListServerPy : "",
        A_ScriptDir "\Z-Modules\window_list_server.py",
        IsSet(APP_PinnedClusterServerPy) ? APP_PinnedClusterServerPy : "",
        A_ScriptDir "\Z-Modules\pinned_cluster_server.py",
        IsSet(APP_PasteImageServerPy) ? APP_PasteImageServerPy : "",
        A_ScriptDir "\Z-Modules\paste-image\paste_image_server.py",
        A_ScriptDir "\Z-Modules\paste-image\paste_image_core.py",
        A_ScriptDir "\Z-Modules\paste-image\paste_image_dialog.py",
        IsSet(APP_PromptServerPy) ? APP_PromptServerPy : "",
        A_ScriptDir "\Z-Python\AI\prompt-manager\prompt_server.py",
        IsSet(APP_NewsManagerPy) ? APP_NewsManagerPy : "",
        A_ScriptDir "\Z-Modules\news\news_manager.py",
        IsSet(APP_BatLauncherBuilderPy) ? APP_BatLauncherBuilderPy : "",
        A_ScriptDir "\Z-Python\launcher\bat_launcher_builder\bat_launcher_builder.py",
        IsSet(APP_VbsLauncherBuilderPy) ? APP_VbsLauncherBuilderPy : "",
        A_ScriptDir "\Z-Python\launcher\vbs_launcher_builder\vbs_launcher_builder.py",
        IsSet(APP_GoogleLensServerPy) ? APP_GoogleLensServerPy : "",
        A_ScriptDir "\English-Learning\image\Google-lens\lens_server.py",
        IsSet(APP_TranslatorEnPy) ? APP_TranslatorEnPy : "",
        IsSet(APP_TranslatorCnPy) ? APP_TranslatorCnPy : "",
        IsSet(APP_TranslateReplacePy) ? APP_TranslateReplacePy : "",
        IsSet(APP_PWAManagerPy) ? APP_PWAManagerPy : "",
        IsSet(APP_LauncherManagerPy) ? APP_LauncherManagerPy : "",
        IsSet(APP_SymbolInputPy) ? APP_SymbolInputPy : "",
        A_ScriptDir "\Z-Modules\symbol-input\symbol_input.py",
        A_ScriptDir "\Z-Modules\icon-layout\icon-layout.py",
        IsSet(APP_AssetsGalleryMd) ? APP_AssetsGalleryMd : "",
        IsSet(APP_CodePacker) ? APP_CodePacker : "",
        A_ScriptDir "\Z-Modules\code-pack\codes_pack.py",
        IsSet(APP_CodePackGeneratorPy) ? APP_CodePackGeneratorPy : "",
        A_ScriptDir "\Z-Python\codes\code-pack-script-generator\code-pack-script-generator.py",
        IsSet(APP_CreateBlank) ? APP_CreateBlank : "",
        A_ScriptDir "\Z-Python\project-create\create_new_blank\create_blank.py",
        IsSet(APP_CreateShortcut) ? APP_CreateShortcut : "",
        A_ScriptDir "\Z-Python\project-create\create_shortcuts\make_shortcuts.py",
        IsSet(APP_CopyTemplate) ? APP_CopyTemplate : "",
        A_ScriptDir "\Z-Python\project-create\copy-developer-template\copy_template.py"
    ]

    for p in knownPaths {
        if (p != "" && InStr(p, pyName) && FileExist(p))
            return p
    }

    Loop Files, A_ScriptDir "\" pyName, "R" {
        return A_LoopFileFullPath
    }

    return ""
}

ResolvePythonInterpreter(workDir := "") {
    return SysUtils.ResolveValidPython(workDir)
}

RestartPythonProcessByScript(scriptName, scriptPath, workDir, restartIfNotFound := true, extraArgs := "") {
    psKill := "Get-CimInstance Win32_Process | Where-Object { $_.CommandLine -like '*" . scriptName . "*' } | ForEach-Object { Stop-Process -Id $_.ProcessId -Force -ErrorAction SilentlyContinue }"
    try RunWait('powershell.exe -NoProfile -WindowStyle Hidden -Command "' . psKill . '"', , "Hide")
    Sleep(120)

    if (restartIfNotFound) {
        pywExe := SysUtils.ResolveValidPythonw(workDir)
        cmd := '"' pywExe '" "' scriptPath '"'
        if (extraArgs != "")
            cmd .= ' ' extraArgs
        try Run(cmd, workDir, "Hide")
        return true
    }
    return false
}
````

---

### 41. `Z-Modules\Hotkeys\HkFunctionKeys.ahk`

* **文件名**：`HkFunctionKeys.ahk`
* **相对路径**：`Z-Modules\Hotkeys\HkFunctionKeys.ahk`
* **绝对路径**：`C:\Users\raymond\Desktop\Hotkey-R\Z-Modules\Hotkeys\HkFunctionKeys.ahk`
* **文件类型**：AutoHotkey 脚本 (`.ahk`)
* **代码行数**：565 行

````autohotkey
#Requires AutoHotkey v2.0
; ==============================================================================
; 文件: Z-Modules\Hotkeys\HkFunctionKeys.ahk
; 说明: F1~F13 功能键、标点长短按 (; ' = [)、End/PgUp/PgDn/Alt+Z/X/Left 与滚轮映射
; ==============================================================================

; --- F1：短按复制并呼出面板 / 长按全选复制并呼出面板 ---
$F1::HandleF1Key()

HandleF1Key(*) {
    static isF1Held := false
    if (isF1Held)
        return

    isF1Held := true
    try {
        if KeyWait("F1", "T0.28") {
            ManualCopyAndShowIcons("^c")
        } else {
            SelectAllCopyAndShowIcons()
            KeyWait("F1", "T3.0")
        }
    } finally {
        isF1Held := false
    }
}

; --- F3：短按粘贴 (^v) / 长按全选再粘贴 (^a -> ^v) ---
$F3::HandleF3Key()

HandleF3Key(*) {
    global F3_LONG_PRESS_MS
    static isF3Held := false

    if (isF3Held)
        return

    isF3Held := true
    holdMs := IsSet(F3_LONG_PRESS_MS) ? F3_LONG_PRESS_MS : 280

    try {
        if KeyWait("F3", "T" . (holdMs / 1000.0)) {
            Send("^v")
        } else {
            SendEvent("{Blind}{Ctrl Up}{Shift Up}{Alt Up}{LWin Up}{RWin Up}")
            Sleep(15)
            SendEvent("^a")
            Sleep(45)
            SendEvent("^v")
            KeyWait("F3", "T3.0")
        }
    } finally {
        isF3Held := false
    }
}

; --- F4：短按全选 (^a) / 长按极速切换输入法 ---
$F4::HandleF4Key()

HandleF4Key(*) {
    global F4_LONG_PRESS_MS
    static isF4Held := false

    if (isF4Held)
        return

    isF4Held := true
    holdMs := IsSet(F4_LONG_PRESS_MS) ? F4_LONG_PRESS_MS : 240

    try {
        if KeyWait("F4", "T" . (holdMs / 1000.0)) {
            Send("^a")
        } else {
            SysUtils.SwitchInputMethod(true)
            KeyWait("F4", "T3.0")
        }
    } finally {
        isF4Held := false
    }
}

F5::Send("^z")

; --- F6：短按 Snipaste 贴图 (Alt+Shift+;) / 长按 PixPin 截图 (Ctrl+1) ---
$F6::HandleF6Key()

HandleF6Key(*) {
    global g_FloatingGuisActive, g_IsPromptGuiVisible
    static isF6Held := false

    if (isF6Held)
        return

    isF6Held := true
    try {
        if KeyWait("F6", "T0.28") {
            if (g_FloatingGuisActive || g_IsPromptGuiVisible)
                RadialCluster.HideAll()
            SendInput("!+;")
        } else {
            if (g_FloatingGuisActive || g_IsPromptGuiVisible)
                RadialCluster.HideAll()
            SendInput("^1")
            KeyWait("F6", "T3.0")
        }
    } finally {
        isF6Held := false
    }
}

~!;::
~!+;::RadialCluster.HideAll()

; --- 分号 (;)：短按输出分号 / 长按 Shift+Enter ---
$`;:: {
    global SEMICOLON_LONG_PRESS_MS
    if KeyWait(";", "T" . (SEMICOLON_LONG_PRESS_MS / 1000.0)) {
        Send("{Blind}{vkBA}")
    } else {
        Send("+{Enter}")
        KeyWait(";", "T3.0")
    }
}

; --- 单引号 (') / 等号 (=)：长按切换输入法 ---
$vkDE::HandleApostropheKey()

HandleApostropheKey(*) {
    global APOSTROPHE_LONG_PRESS_MS
    holdMs := IsSet(APOSTROPHE_LONG_PRESS_MS) ? APOSTROPHE_LONG_PRESS_MS : 240
    HandleLongPressKey("vkDE", holdMs, () => SysUtils.SwitchInputMethod(true))
}

$vkBB::HandleEqualKey()

HandleEqualKey(*) {
    global EQUAL_LONG_PRESS_MS
    holdMs := IsSet(EQUAL_LONG_PRESS_MS) ? EQUAL_LONG_PRESS_MS : 240
    HandleLongPressKey("vkBB", holdMs, () => SysUtils.SwitchInputMethod(true))
}

; --- 左方括号 ([)：长按呼出提示词面板 ---
$vkDB::HandleLBracketKey()

HandleLBracketKey(*) {
    global LBRACKET_LONG_PRESS_MS
    holdMs := IsSet(LBRACKET_LONG_PRESS_MS) ? LBRACKET_LONG_PRESS_MS : 240
    HandleLongPressKey("vkDB", holdMs, () => PromptManager.Show())
}

; --- F7：零延迟发送 Alt+; ---
$F7:: {
    global g_FloatingGuisActive, g_IsPromptGuiVisible
    if (g_FloatingGuisActive || g_IsPromptGuiVisible) {
        g_FloatingGuisActive := false
        g_IsPromptGuiVisible := false
        if (RadialCluster.gui)
            try RadialCluster.gui.Hide()
        SetTimer(() => RadialCluster.HideAll(), -1)
    }
    SendInput("!;")
}

; --- F8：短按单图 Google Lens / 长按 0.45s 批量归档 ---
$F8:: {
    if !KeyWait("F8", "T0.45") {
        RadialCluster.HideAll()
        TriggerBatchGoogleLens()
        KeyWait("F8", "T3.0")
    } else {
        RadialCluster.HideAll()
        SendEvent("{Blind}{Ctrl Up}{Shift Up}{Alt Up}")
        Sleep(20)
        TriggerGoogleLensPwa()
    }
}

; --- 常规功能热键 (Alt+' Lens / F10 英英词典 / F11 翻译替换) ---
!'::TriggerGoogleLensPwa()

$F10::
$!+\::TriggerEnglishDictFromClipboard()

$F11::TranslateSelected()

; --- F12：单击（鼠标在 Chrome 普通窗口 -> 开发者工具；其余位置 -> 任务管理器 ^+{Esc}）/ 快速 4 连击运行 start-with-windows.bat ---
$F12::HandleF12Key()

HandleF12Key(*) {
    global g_F12TapCount, g_F12TargetChromeHwnd

    ; 仅在首击瞬间锁定鼠标下方窗口，避免等待 300ms 连击判定期间鼠标移开导致误判
    if (g_F12TapCount == 0) {
        g_F12TargetChromeHwnd := GetNormalChromeWindowUnderMouse()
    }

    KeyWait("F12", "T2.0")

    g_F12TapCount++

    if (g_F12TapCount >= 4) {
        g_F12TapCount := 0
        g_F12TargetChromeHwnd := 0
        SetTimer(ProcessSingleF12, 0)
        RunStartWithWindowsBat()
        return
    }

    SetTimer(ProcessSingleF12, -300)
}

ProcessSingleF12() {
    global g_F12TapCount, g_F12TargetChromeHwnd
    tapCount := g_F12TapCount
    targetChromeHwnd := g_F12TargetChromeHwnd
    g_F12TapCount := 0
    g_F12TargetChromeHwnd := 0

    if (tapCount == 1) {
        if (targetChromeHwnd) {
            if WinExist("ahk_id " . targetChromeHwnd) {
                OpenChromeDevTools(targetChromeHwnd)
            }
        } else {
            Send("^+{Esc}")
        }
    }
}

GetNormalChromeWindowUnderMouse() {
    oldCoord := A_CoordModeMouse
    CoordMode("Mouse", "Screen")
    MouseGetPos(&mX, &mY, &rawHwnd)
    CoordMode("Mouse", oldCoord)

    targetHwnd := WindowCycle.ResolveTargetWindowAtPoint(mX, mY, rawHwnd)
    if (!targetHwnd)
        return 0

    return IsNormalChromeWindow(targetHwnd) ? targetHwnd : 0
}

IsNormalChromeWindow(hwnd) {
    if (!hwnd || !WinExist("ahk_id " . hwnd))
        return false

    proc := ""
    cls  := ""
    try {
        proc := StrLower(WinGetProcessName("ahk_id " . hwnd))
        cls  := WinGetClass("ahk_id " . hwnd)
    } catch {
        return false
    }

    if (proc != "chrome.exe" || cls != "Chrome_WidgetWin_1")
        return false

    ; 排除附属子弹窗与扩展浮窗
    owner := DllCall("User32\GetWindow", "Ptr", hwnd, "UInt", 4, "Ptr")
    if (owner != 0)
        return false

    exStyle := 0
    try exStyle := WinGetExStyle("ahk_id " . hwnd)
    catch
        return false
    if ((exStyle & 0x00000080) && !(exStyle & 0x00040000))
        return false

    minMax := 0
    try minMax := WinGetMinMax("ahk_id " . hwnd)
    catch
        return false
    if (minMax == -1)
        return false

    ww := 0, wh := 0
    try WinGetPos(,, &ww, &wh, "ahk_id " . hwnd)
    catch
        return false
    if (ww < 200 || wh < 150)
        return false

    title := ""
    try title := Trim(WinGetTitle("ahk_id " . hwnd))
    catch
        return false
    if (title == "")
        return false

    ; 排除独立的开发者工具窗口与画中画窗口
    if RegExMatch(title, "i)^(DevTools|开发者工具)(\s|-|$)")
        return false
    if RegExMatch(title, "i)^(Picture in picture|Picture-in-Picture|画中画)(\s|$)")
        return false

    ; 目标窗口无响应时直接返回 false，确保 F12 仍可立即呼出任务管理器
    if SysUtils.IsWindowHung(hwnd)
        return false

    ; 复用 PWAManager 的 UIA 探测逻辑，区分普通浏览器窗口与 --app/PWA 独立窗口
    hasVisibleBrowserChrome := false
    hasWebAppToolbar := false
    omniboxUrl := ""
    PWAManager.InspectBrowserFrameUia(hwnd, &hasVisibleBrowserChrome, &hasWebAppToolbar, &omniboxUrl)

    if (hasVisibleBrowserChrome)
        return true
    if (hasWebAppToolbar)
        return false

    ; UIA 未命中（例如 F11 全屏或瞬态未就绪）时回退至标题特征判定（兼容无痕/访客普通窗口）
    return RegExMatch(title, "i)(\s-\sGoogle Chrome(\s*-\s*(Incognito|无痕|Guest|访客)|\s*[（(](Incognito|无痕|Guest|访客)[）)])?|^Google Chrome)$") ? true : false
}

OpenChromeDevTools(targetHwnd) {
    global g_FloatingGuisActive
    if (!targetHwnd || !WinExist("ahk_id " . targetHwnd))
        return

    if (g_FloatingGuisActive)
        RadialCluster.HideAll()

    if (WinActive("A") != targetHwnd) {
        SysUtils.BringToTop(targetHwnd)
        if !WinWaitActive("ahk_id " . targetHwnd, , 0.45)
            return
        Sleep(25)
    }

    if (WinActive("A") != targetHwnd)
        return

    ; 发送 Ctrl+Shift+I (vk49) 开关开发者工具，避免向外部监听 (如 f12_guard.exe) 注入额外 F12 按键
    SendEvent("{Blind}{Ctrl Up}{Shift Up}{Alt Up}{LWin Up}{RWin Up}")
    Sleep(15)
    try {
        SendEvent("{Ctrl Down}{Shift Down}")
        Sleep(15)
        SendEvent("{vk49}")
        Sleep(15)
    } finally {
        SendEvent("{Shift Up}{Ctrl Up}")
    }
}

RunStartWithWindowsBat() {
    global APP_StartWithWindows
    batPath := (IsSet(APP_StartWithWindows) && APP_StartWithWindows != "")
        ? APP_StartWithWindows
        : (A_ScriptDir "\.bat\start-with-windows.bat")

    if !FileExist(batPath) {
        SysUtils.ShowTip("❌ File not found: " . batPath, -2500)
        return
    }

    ; Share the exact same 10-second exclusive lock file with f12_guard.exe
    lockFile := A_Temp "\HotkeyR_StartWithWindows.lock"
    nowTick := DllCall("Kernel32\GetTickCount64", "UInt64")
    acquired := false

    Loop 6 {
        try {
            f := FileOpen(lockFile, "rw -rwd", "UTF-8-RAW")
            try {
                content := Trim(f.Read(), " `t`r`n")
                if (content != "" && IsInteger(content)) {
                    lastTick := Integer(content)
                    if (lastTick > 0 && nowTick >= lastTick && (nowTick - lastTick) < 10000) {
                        return
                    }
                }
                f.Length := 0
                f.Pos := 0
                f.Write(String(nowTick))
                acquired := true
                break
            } finally {
                f.Close()
            }
        } catch {
            Sleep(15)
        }
    }

    if (!acquired)
        return

    SplitPath(batPath, , &workDir)
    SysUtils.ShowTip("🚀 Launching start-with-windows.bat ...", -1500)
    Run('"' batPath '" --locked', workDir)
}

; --- F13：启动 Xournal++ ---
$F13::RunXournalPP()

RunXournalPP(*) {
    global APP_XournalPP
    exePath := (IsSet(APP_XournalPP) && APP_XournalPP != "")
        ? APP_XournalPP
        : "C:\Program Files\Xournal++\bin\xournalpp-wrapper.exe"

    if !FileExist(exePath) {
        SysUtils.ShowTip("❌ 找不到文件: " . exePath, -2000)
        return
    }

    SplitPath(exePath, , &workDir)
    try {
        Run('"' exePath '"', workDir)
    } catch as err {
        SysUtils.ShowTip("❌ 启动 Xournal++ 失败: " . err.Message, -2000)
    }
}

TriggerEnglishDictFromClipboard(*) {
    global PORT_EnglishDict, APP_TranslatorEnPy
    RadialCluster.HideAll()

    clipText := Trim(SysUtils.SafeGetClipboard(), " `t`r`n")
    if (clipText == "") {
        SysUtils.ShowTip("⚠️ 剪贴板中无有效文本", -1500)
        return
    }

    res := HttpHelper.Post("http://127.0.0.1:" . PORT_EnglishDict, clipText)
    if (res != "")
        return

    if (IsSet(APP_TranslatorEnPy) && FileExist(APP_TranslatorEnPy)) {
        SplitPath(APP_TranslatorEnPy,, &workDir)
        pywExe := SysUtils.ResolveValidPythonw(workDir)
        Run('"' pywExe '" "' APP_TranslatorEnPy '"', workDir, "Hide")
        SysUtils.ShowTip("🚀 正在唤醒英英词典后端服务...", -2000)

        Loop 15 {
            Sleep(200)
            retryRes := HttpHelper.Post("http://127.0.0.1:" . PORT_EnglishDict, clipText)
            if (retryRes != "")
                return
        }
    }

    SysUtils.ShowTip("⚠️ 呼叫英英词典失败，请确认 translator-en.py 已运行于端口 " . PORT_EnglishDict, -2500)
}

; --- End：单击单窗跨屏防误触 / 快速 4 连击双屏所有窗口对调 ---
$End::HandleEndKey()

HandleEndKey() {
    global g_EndTapCount, g_EndIsTextMode

    isEditing := (A_Cursor = "IBeam" || CaretGetPos(&cx, &cy))
    if isEditing {
        Send("{End}")
        g_EndIsTextMode := true
    }

    g_EndTapCount++

    if (g_EndTapCount >= 4) {
        g_EndTapCount := 0
        g_EndIsTextMode := false
        SetTimer(ProcessSingleEnd, 0)
        WindowTileManager.SwapMonitors()
        return
    }

    SetTimer(ProcessSingleEnd, -280)
}

ProcessSingleEnd() {
    global g_EndTapCount, g_EndIsTextMode
    tapCount := g_EndTapCount
    wasTextMode := g_EndIsTextMode

    g_EndTapCount := 0
    g_EndIsTextMode := false

    if (wasTextMode)
        return

    if (tapCount == 1) {
        ExecuteSingleEndMove()
    }
}

ExecuteSingleEndMove() {
    if (MonitorGetCount() < 2) {
        SysUtils.ShowTip("ℹ 当前仅有 1 个显示器，无需跨屏移动", -1200)
        return
    }

    actHwnd := WinActive("A")
    if (!actHwnd || !WinExist("ahk_id " . actHwnd))
        return

    class := WinGetClass("ahk_id " . actHwnd)
    if (class == "Progman" || class == "WorkerW" || class == "Shell_TrayWnd"
     || class == "Shell_SecondaryTrayWnd" || class == "Windows.UI.Core.CoreWindow"
     || InStr(class, "Popup") || class == "XamlExplorerHostIslandWindow") {
        return
    }

    SendEvent("{Blind}{LWin Up}{RWin Up}{Shift Up}{Ctrl Up}{Alt Up}")
    Sleep(20)

    Send("#+{Right}")
    Sleep(120)
    try WinMaximize("ahk_id " . actHwnd)

    SysUtils.ShowTip("➡️ 窗口已移至另一屏幕并最大化", -1200)
}

; --- 翻页与快捷复制/投递 ---
PgUp:: {
    if (g_IsImageReady || g_IsTextReady || SysUtils.SafeGetClipboard() != "") {
        TriggerUpload()
    } else {
        SysUtils.ShowTip("剪贴板中无有效图片或文本")
    }
}

PgDn:: {
    Send("{Ctrl Up}{Shift Up}{Alt Up}")
    Sleep(20)
    SendInput("^a")
    Sleep(35)
    SendInput("^v")
}

!z:: {
    KeyWait("z", "T2.0")
    SelectAllCopyAndShowIcons()
    SendEvent("{Blind}{LAlt up}{RAlt up}{Alt up}")
}

!x:: {
    KeyWait("x", "T2.0")
    ManualCopyAndShowIcons("^c")
}

; --- Alt+Left 智能回退 / Alt 释放防粘滞 / 全局快捷键 / 浮窗开启时滚轮收起 ---
$!Left::NavigateBackUnderMouse(false)

~*Alt up:: {
    SendEvent("{Blind}{LAlt up}{RAlt up}{Alt up}")
}

#+g:: {
    if (g_IsImageReady || g_IsTextReady || SysUtils.SafeGetClipboard() != "") {
        TriggerUpload()
    }
}

^+y::TriggerYouGlish()

#HotIf g_FloatingGuisActive || g_IsPromptGuiVisible
~WheelUp::
~WheelDown:: {
    RadialCluster.HideAll()
}
#HotIf
````

---

### 42. `Z-Modules\Hotkeys\HkMouseAndSideButtons.ahk`

* **文件名**：`HkMouseAndSideButtons.ahk`
* **相对路径**：`Z-Modules\Hotkeys\HkMouseAndSideButtons.ahk`
* **绝对路径**：`C:\Users\raymond\Desktop\Hotkey-R\Z-Modules\Hotkeys\HkMouseAndSideButtons.ahk`
* **文件类型**：AutoHotkey 脚本 (`.ahk`)
* **代码行数**：925 行

````autohotkey
#Requires AutoHotkey v2.0
; ==============================================================================
; 文件: Z-Modules\Hotkeys\HkMouseAndSideButtons.ahk
; 说明: 鼠标右键长按/三击引擎、侧键 AppsKey(Menu) 与 Home 长短按及组合键防卡死状态机
; ==============================================================================

; --- 1. 鼠标右键长按 / 三击智能感知引擎 ---
#HotIf (A_IsSuspended || A_IsPaused || g_IsScriptPaused)

#SuspendExempt
~*RButton::HandlePausedRButtonTap()
#SuspendExempt False

#HotIf

#HotIf !(A_IsSuspended || A_IsPaused || g_IsScriptPaused) && !GetKeyState("LButton", "P") && !IsAppsKeySideButtonActive() && !IsHomeSideButtonActive() && !RadialCluster.IsMouseInPanel()

$RButton::HandleRButton()

#HotIf

HandlePausedRButtonTap() {
    global g_PausedRButtonTapCount, g_PausedRButtonLastTime

    now := A_TickCount
    if (g_PausedRButtonLastTime > 0 && (now - g_PausedRButtonLastTime > 450)) {
        g_PausedRButtonTapCount := 0
    }
    g_PausedRButtonLastTime := now
    g_PausedRButtonTapCount++

    if (g_PausedRButtonTapCount >= 3) {
        g_PausedRButtonTapCount := 0
        g_PausedRButtonLastTime := 0
        SetTimer(() => TripleRButtonAction(), -20)
    }
}

HandleRButton() {
    global RBUTTON_LONG_PRESS_MS, g_RButtonTapCount, g_IsScriptPaused
    global g_LastLButtonUpTime, g_LastLButtonHoldDuration

    if (A_IsSuspended || A_IsPaused || g_IsScriptPaused) {
        SendEvent("{Blind}{RButton Down}")
        KeyWait("RButton", "T10.0")
        SendEvent("{Blind}{RButton Up}")
        HandlePausedRButtonTap()
        return
    }

    wasLButtonLongPressed := (IsSet(g_LastLButtonUpTime) && (A_TickCount - g_LastLButtonUpTime < 200))
                          && (IsSet(g_LastLButtonHoldDuration) && g_LastLButtonHoldDuration >= 200)

    if GetKeyState("Ctrl", "P") || GetKeyState("Alt", "P") || GetKeyState("Shift", "P") || GetKeyState("LWin", "P") || GetKeyState("RWin", "P") || IsAppsKeySideButtonActive() || IsHomeSideButtonActive()
    || wasLButtonLongPressed {
        SendEvent("{Blind}{RButton Down}")
        KeyWait("RButton", "T10.0")
        SendEvent("{Blind}{RButton Up}")
        return
    }

    if WinActive("ahk_exe Snipaste.exe") || WinActive("ahk_exe PixPin.exe")
    || WinActive("ahk_exe SnippingTool.exe") || WinActive("ahk_exe SnippingToolApp.exe") {
        SendEvent("{Blind}{RButton Down}")
        KeyWait("RButton", "T10.0")
        SendEvent("{Blind}{RButton Up}")
        return
    }

    timeout := IsSet(RBUTTON_LONG_PRESS_MS) ? RBUTTON_LONG_PRESS_MS : 300
    dragThreshold := 8
    startTime := A_TickCount

    oldCoord := A_CoordModeMouse
    CoordMode("Mouse", "Screen")
    MouseGetPos(&x0, &y0)
    CoordMode("Mouse", oldCoord)

    isLongPressTriggered := false

    while GetKeyState("RButton", "P") {
        if GetKeyState("LButton", "P") || GetKeyState("LButton") {
            SendEvent("{Blind}{RButton Down}")
            KeyWait("RButton", "T10.0")
            SendEvent("{Blind}{RButton Up}")
            return
        }

        oldCoord := A_CoordModeMouse
        CoordMode("Mouse", "Screen")
        MouseGetPos(&cx, &cy)
        CoordMode("Mouse", oldCoord)

        dist := Sqrt(((cx - x0) ** 2) + ((cy - y0) ** 2))

        if (dist > dragThreshold) {
            SendEvent("{Blind}{RButton Down}")
            KeyWait("RButton", "T10.0")
            SendEvent("{Blind}{RButton Up}")
            return
        }

        if (A_TickCount - startTime >= timeout) {
            isLongPressTriggered := true
            break
        }

        Sleep(12)
    }

    if (isLongPressTriggered) {
        g_RButtonTapCount := 0
        ManualCopyAndShowIcons("^c")
        KeyWait("RButton", "T3.0")
        return
    }

    HandleRButtonTap(true)
}

HandleRButtonTap(sendClick := true) {
    global g_RButtonTapCount
    static lastTapTime := 0

    now := A_TickCount
    if (lastTapTime > 0 && (now - lastTapTime > 380)) {
        g_RButtonTapCount := 0
    }
    lastTapTime := now
    g_RButtonTapCount++

    if (sendClick) {
        SendEvent("{Blind}{RButton}")
    }

    if (g_RButtonTapCount >= 3) {
        g_RButtonTapCount := 0
        lastTapTime := 0
        SetTimer(ResetRButtonTapCount, 0)
        TripleRButtonAction()
        return
    }

    SetTimer(ResetRButtonTapCount, -380)
}

ResetRButtonTapCount() {
    global g_RButtonTapCount := 0
}

; --- 2. 鼠标侧键 (AppsKey / Menu) 长短按与组合键调度 ---
IsAppsKeySideButtonActive() {
    global g_AppsKeyDownTick, g_AppsKeyComboUsed, g_IsAppsKeyHeld
    global g_IsAppsKeyTrailingGraceActive, g_AppsKeyTrailingGraceDeadline
    global g_AppsKeyPassthrough, APPSKEY_MAX_HOLD_MS

    if (g_AppsKeyPassthrough)
        return false

    if (GetKeyState("Shift", "P") || GetKeyState("Ctrl", "P") || GetKeyState("Alt", "P") || GetKeyState("LWin", "P") || GetKeyState("RWin", "P"))
        return false

    maxHoldMs := IsSet(APPSKEY_MAX_HOLD_MS) ? APPSKEY_MAX_HOLD_MS : 3500
    if (g_AppsKeyDownTick > 0 && (A_TickCount - g_AppsKeyDownTick > maxHoldMs)) {
        g_IsAppsKeyHeld                := false
        g_IsAppsKeyTrailingGraceActive := false
        g_AppsKeyDownTick              := 0
        g_AppsKeyComboUsed             := false
        if GetKeyState("AppsKey")
            SendEvent("{Blind}{AppsKey Up}")
        return false
    }

    if (g_IsAppsKeyTrailingGraceActive) {
        if (A_TickCount <= g_AppsKeyTrailingGraceDeadline)
            return true
        g_IsAppsKeyTrailingGraceActive := false
    }

    if (g_IsAppsKeyHeld && GetKeyState("AppsKey", "P"))
        return true

    if GetKeyState("AppsKey", "P")
        return true

    return false
}

#HotIf !(A_IsSuspended || A_IsPaused || g_IsScriptPaused) && IsAppsKeySideButtonActive()

LButton:: {
    global g_AppsKeyComboUsed, g_AppsKeyDownTick, g_IsAppsKeyHeld, g_IsAppsKeyTrailingGraceActive
    global g_LastAppsKeyLButtonFireTick, g_LastAppsKeyComboFireTick
    global g_DragStartX := 0, g_DragStartY := 0, g_DragStartTime := 0, g_DragStartWin := 0
    global APPSKEY_LBUTTON_HOLD_MS, APPSKEY_COMBO_COOLDOWN_MS, APPSKEY_LBUTTON_MIN_CLICK_MS, APPSKEY_MAX_HOLD_MS

    lbtnDownTick := A_TickCount
    maxHoldMs    := IsSet(APPSKEY_MAX_HOLD_MS) ? APPSKEY_MAX_HOLD_MS : 3500

    if (!g_IsAppsKeyTrailingGraceActive && !GetKeyState("AppsKey", "P") && GetKeyState("AppsKey") && (g_AppsKeyDownTick > 0) && (lbtnDownTick - g_AppsKeyDownTick >= maxHoldMs)) {
        g_IsAppsKeyHeld    := false
        g_AppsKeyDownTick  := 0
        g_AppsKeyComboUsed := false
        SendEvent("{Blind}{AppsKey Up}")
        SendEvent("{Blind}{LButton Down}")
        KeyWait("LButton", "T10.0")
        SendEvent("{Blind}{LButton Up}")
        return
    }

    g_AppsKeyComboUsed         := true
    g_LastAppsKeyComboFireTick := lbtnDownTick

    holdMs     := IsSet(APPSKEY_LBUTTON_HOLD_MS) ? APPSKEY_LBUTTON_HOLD_MS : 260
    cooldownMs := IsSet(APPSKEY_COMBO_COOLDOWN_MS) ? APPSKEY_COMBO_COOLDOWN_MS : 450
    minClickMs := IsSet(APPSKEY_LBUTTON_MIN_CLICK_MS) ? APPSKEY_LBUTTON_MIN_CLICK_MS : 20

    if (g_LastAppsKeyLButtonFireTick > 0 && (A_TickCount - g_LastAppsKeyLButtonFireTick < cooldownMs)) {
        KeyWait("LButton", "T0.5")
        g_LastAppsKeyComboFireTick := A_TickCount
        return
    }

    isShortClick := KeyWait("LButton", "T" . (holdMs / 1000.0))
    lbtnDuration := A_TickCount - lbtnDownTick

    if (!isShortClick) {
        g_LastAppsKeyComboFireTick := A_TickCount
        RadialCluster.HideAll()
        WindowListManager.Show()
        KeyWait("LButton", "T10.0")
        g_LastAppsKeyComboFireTick := A_TickCount
    } else {
        if (lbtnDuration < minClickMs)
            return

        nowTick := A_TickCount
        if (g_LastAppsKeyLButtonFireTick > 0 && (nowTick - g_LastAppsKeyLButtonFireTick < cooldownMs))
            return

        g_LastAppsKeyLButtonFireTick := nowTick
        g_LastAppsKeyComboFireTick   := nowTick
        CycleOrMinimizeWindowUnderMouse(true)
    }
}

RButton:: {
    global g_AppsKeyComboUsed := true
    global g_LastAppsKeyComboFireTick := A_TickCount
    WindowCycle.CloseWindowUnderMouse()
}

#HotIf

*AppsKey Up:: {
    global g_IsAppsKeyHeld, g_AppsKeyLastUpTick, g_AppsKeyPassthrough
    ; 严禁加 ~ 前缀（防止弹出上下文菜单），也严禁在此清零组合判定标记
    g_IsAppsKeyHeld     := false
    g_AppsKeyLastUpTick := A_TickCount
    if (g_AppsKeyPassthrough) {
        g_AppsKeyPassthrough := false
        Send("{Blind}{AppsKey Up}")
    }
}

$*AppsKey::HandleAppsKey()

HandleAppsKey(*) {
    global g_AppsKeyComboUsed, g_AppsKeyDownTick, g_AppsKeyLastUpTick, g_AppsKeyPassthrough
    global g_IsAppsKeyHeld, g_IsAppsKeyTrailingGraceActive, g_AppsKeyTrailingGraceDeadline
    global g_LastAppsKeyLButtonFireTick, g_LastAppsKeyComboFireTick
    global g_DragStartTime, g_LastLButtonUpTime
    global APPSKEY_SHORT_PRESS_MS, APPSKEY_DEBOUNCE_MS, APPSKEY_RELEASE_COOLDOWN_MS, APPSKEY_COMBO_COOLDOWN_MS, APPSKEY_TRAILING_GRACE_MS, APPSKEY_MAX_HOLD_MS
    global g_IsScriptPaused
    static isAppsKeyHeld := false

    if (g_IsScriptPaused || A_IsSuspended || A_IsPaused) {
        g_AppsKeyPassthrough := true
        Send("{Blind}{AppsKey Down}")
        return
    }

    if (GetKeyState("Shift", "P") || GetKeyState("Ctrl", "P") || GetKeyState("Alt", "P") || GetKeyState("LWin", "P") || GetKeyState("RWin", "P")) {
        g_AppsKeyPassthrough := true
        Send("{Blind}{AppsKey Down}")
        return
    }

    maxHoldMs := IsSet(APPSKEY_MAX_HOLD_MS) ? APPSKEY_MAX_HOLD_MS : 3500
    if (isAppsKeyHeld) {
        if (g_AppsKeyDownTick > 0 && (A_TickCount - g_AppsKeyDownTick > maxHoldMs)) {
            isAppsKeyHeld   := false
            g_IsAppsKeyHeld := false
        } else {
            return
        }
    }

    nowTick           := A_TickCount
    releaseCooldownMs := IsSet(APPSKEY_RELEASE_COOLDOWN_MS) ? APPSKEY_RELEASE_COOLDOWN_MS : 140
    comboCooldownMs   := IsSet(APPSKEY_COMBO_COOLDOWN_MS)   ? APPSKEY_COMBO_COOLDOWN_MS   : 450
    debounceMs        := IsSet(APPSKEY_DEBOUNCE_MS)         ? APPSKEY_DEBOUNCE_MS         : 45
    shortMs           := IsSet(APPSKEY_SHORT_PRESS_MS)      ? APPSKEY_SHORT_PRESS_MS      : 250
    trailingGraceMs   := IsSet(APPSKEY_TRAILING_GRACE_MS)   ? APPSKEY_TRAILING_GRACE_MS   : 60

    if (g_AppsKeyLastUpTick > 0 && (nowTick - g_AppsKeyLastUpTick < releaseCooldownMs)) {
        return
    }

    isAppsKeyHeld                  := true
    g_IsAppsKeyHeld                := true
    g_IsAppsKeyTrailingGraceActive := false
    g_AppsKeyTrailingGraceDeadline := 0
    g_AppsKeyPassthrough           := false
    g_AppsKeyComboUsed             := false
    g_AppsKeyDownTick              := nowTick

    if (GetKeyState("LButton", "P") || GetKeyState("RButton", "P")
     || (IsSet(g_DragStartTime) && g_DragStartTime > 0 && (nowTick - g_DragStartTime <= 120))
     || (IsSet(g_LastLButtonUpTime) && g_LastLButtonUpTime > 0 && (nowTick - g_LastLButtonUpTime <= 100))) {
        g_AppsKeyComboUsed := true
    }

    if ((g_LastAppsKeyComboFireTick > 0 && (nowTick - g_LastAppsKeyComboFireTick < comboCooldownMs))
     || (g_LastAppsKeyLButtonFireTick > 0 && (nowTick - g_LastAppsKeyLButtonFireTick < comboCooldownMs))) {
        g_AppsKeyComboUsed := true
    }

    try {
        if KeyWait("AppsKey", "T" . (shortMs / 1000.0)) {
            holdDuration := A_TickCount - nowTick

            if (!g_AppsKeyComboUsed && holdDuration >= debounceMs) {
                if (trailingGraceMs > 0) {
                    g_IsAppsKeyTrailingGraceActive := true
                    g_AppsKeyTrailingGraceDeadline := A_TickCount + trailingGraceMs
                    while (A_TickCount < g_AppsKeyTrailingGraceDeadline) {
                        if (g_AppsKeyComboUsed || GetKeyState("LButton", "P") || GetKeyState("RButton", "P") || GetKeyState("AppsKey", "P")) {
                            g_AppsKeyComboUsed := true
                            break
                        }
                        Sleep(10)
                    }
                    g_IsAppsKeyTrailingGraceActive := false
                    g_AppsKeyTrailingGraceDeadline := 0
                }

                if (!g_AppsKeyComboUsed
                 && (g_LastAppsKeyComboFireTick == 0 || (A_TickCount - g_LastAppsKeyComboFireTick >= comboCooldownMs))
                 && (g_LastAppsKeyLButtonFireTick == 0 || (A_TickCount - g_LastAppsKeyLButtonFireTick >= comboCooldownMs))) {
                    OpenDesktopFolderTop()
                }
            }
        } else {
            remainingMaxMs := Max(200, maxHoldMs - shortMs)
            KeyWait("AppsKey", "T" . (remainingMaxMs / 1000.0))
        }
    } finally {
        isAppsKeyHeld                  := false
        g_IsAppsKeyHeld                := false
        g_IsAppsKeyTrailingGraceActive := false
        g_AppsKeyTrailingGraceDeadline := 0
        g_AppsKeyDownTick              := 0
        g_AppsKeyComboUsed             := false
        g_AppsKeyLastUpTick            := A_TickCount
    }
}

; --- 3. 鼠标侧键 (Home) 长短按与组合键调度 ---
IsHomeSideButtonActive() {
    global g_LastHomeDownTick, g_IsHomeKeyHeld, g_IsHomeTrailingGraceActive, HOME_MAX_HOLD_MS
    maxHoldMs := IsSet(HOME_MAX_HOLD_MS) ? HOME_MAX_HOLD_MS : 3500

    if (g_LastHomeDownTick > 0 && (A_TickCount - g_LastHomeDownTick > maxHoldMs)) {
        g_IsHomeKeyHeld             := false
        g_IsHomeTrailingGraceActive := false
        g_LastHomeDownTick          := 0
        if GetKeyState("Home")
            SendEvent("{Blind}{Home Up}")
        return false
    }

    if (g_IsHomeTrailingGraceActive)
        return true
    if (g_IsHomeKeyHeld && GetKeyState("Home", "P"))
        return true
    if GetKeyState("Home", "P")
        return true
    return false
}

#HotIf !(A_IsSuspended || A_IsPaused || g_IsScriptPaused) && IsHomeSideButtonActive() && !IsScreenshotOverlayActive()

LButton:: {
    global g_HomeKeyComboUsed, g_HomeCaptureFiredThisHold, g_LastLensCaptureTick, g_LastHomeDownTick
    global g_DragStartX := 0, g_DragStartY := 0, g_DragStartTime := 0, g_DragStartWin := 0
    global HOME_LBUTTON_HOLD_MS, HOME_LENS_TOGGLE_TIP_MS, HOME_MAX_HOLD_MS

    maxHoldMs := IsSet(HOME_MAX_HOLD_MS) ? HOME_MAX_HOLD_MS : 3500
    if (!GetKeyState("Home", "P") && GetKeyState("Home") && (g_LastHomeDownTick > 0) && (A_TickCount - g_LastHomeDownTick >= maxHoldMs)) {
        g_LastHomeDownTick := 0
        SendEvent("{Blind}{Home Up}")
        SendEvent("{Blind}{LButton Down}")
        KeyWait("LButton", "T10.0")
        SendEvent("{Blind}{LButton Up}")
        return
    }

    g_HomeKeyComboUsed := true

    if (g_HomeCaptureFiredThisHold || (A_TickCount - g_LastLensCaptureTick < 900)) {
        KeyWait("LButton", "T0.5")
        return
    }

    holdMs := IsSet(HOME_LBUTTON_HOLD_MS) ? HOME_LBUTTON_HOLD_MS : 1150
    isShortClick := KeyWait("LButton", "T" . (holdMs / 1000.0))
    if (!isShortClick) {
        if (!g_HomeCaptureFiredThisHold) {
            g_HomeCaptureFiredThisHold := true
            g_LastLensCaptureTick := A_TickCount
            tipDur := IsSet(HOME_LENS_TOGGLE_TIP_MS) ? HOME_LENS_TOGGLE_TIP_MS : 750
            SetTimer(() => (
                SysUtils.SetNextTipOverride(tipDur, true),
                ToggleGoogleLensPauseMode()
            ), -1)
        }
        KeyWait("LButton", "T10.0")
        g_LastLensCaptureTick := A_TickCount
        return
    }

    if (g_HomeCaptureFiredThisHold || (A_TickCount - g_LastLensCaptureTick < 900))
        return

    g_HomeCaptureFiredThisHold := true
    g_LastLensCaptureTick := A_TickCount

    SetTimer(() => TriggerGoogleLensCapture(), -1)
}

RButton:: {
    global g_HomeKeyComboUsed, g_HomePromptFiredThisHold, g_LastHomePromptTick, g_LastHomeDownTick
    global g_DragStartX := 0, g_DragStartY := 0, g_DragStartTime := 0, g_RButtonTapCount := 0
    global HOME_MAX_HOLD_MS, HOME_RBUTTON_HOLD_MS

    maxHoldMs := IsSet(HOME_MAX_HOLD_MS) ? HOME_MAX_HOLD_MS : 3500
    if (!GetKeyState("Home", "P") && GetKeyState("Home") && (g_LastHomeDownTick > 0) && (A_TickCount - g_LastHomeDownTick >= maxHoldMs)) {
        g_LastHomeDownTick := 0
        SendEvent("{Blind}{Home Up}")
        SendEvent("{Blind}{RButton Down}")
        KeyWait("RButton", "T10.0")
        SendEvent("{Blind}{RButton Up}")
        return
    }

    g_HomeKeyComboUsed := true

    if (g_HomePromptFiredThisHold || (g_LastHomePromptTick > 0 && (A_TickCount - g_LastHomePromptTick < 500))) {
        KeyWait("RButton", "T0.5")
        return
    }

    holdMs := IsSet(HOME_RBUTTON_HOLD_MS) ? HOME_RBUTTON_HOLD_MS : 350
    isShortClick := KeyWait("RButton", "T" . (holdMs / 1000.0))
    if (!isShortClick) {
        ; 长按：打开「暂停保存位置管理」面板
        if (!g_HomePromptFiredThisHold) {
            g_HomePromptFiredThisHold := true
            g_LastHomePromptTick := A_TickCount
            SetTimer(() => OpenPauseSaveManagerByHotkey(), -1)
        }
        KeyWait("RButton", "T10.0")
        g_LastHomePromptTick := A_TickCount
        return
    }

    if (g_HomePromptFiredThisHold || (g_LastHomePromptTick > 0 && (A_TickCount - g_LastHomePromptTick < 500)))
        return

    g_HomePromptFiredThisHold := true
    g_LastHomePromptTick := A_TickCount

    ; 短按：用文件资源管理器打开暂停时保存的目标文件夹
    SetTimer(() => OpenPauseSaveDirByHotkey(), -1)
}

#HotIf

~*Home Up:: {
    global g_HomeCaptureFiredThisHold := false
    global g_HomePromptFiredThisHold  := false
    global g_IsHomeKeyHeld            := false
    global g_LastHomeDownTick         := 0
    global g_LastHomeUpTick           := A_TickCount
}

$Home::HandleHomeKey()

HandleHomeKey(*) {
    global g_HomeKeyComboUsed, g_HomeCaptureFiredThisHold, g_HomePromptFiredThisHold
    global g_LastHomeDownTick, g_LastHomeUpTick, g_IsHomeKeyHeld, g_IsHomeTrailingGraceActive
    global g_LastLensCaptureTick, g_LastHomePromptTick
    global g_DragStartTime, g_LastLButtonUpTime
    global HOME_SHORT_PRESS_MS, HOME_DEBOUNCE_MS, HOME_RELEASE_COOLDOWN_MS, HOME_COMBO_COOLDOWN_MS, HOME_TRAILING_GRACE_MS, HOME_MAX_HOLD_MS
    global g_IsScriptPaused
    static isHomeKeyHeld := false

    if (g_IsScriptPaused || A_IsSuspended || A_IsPaused) {
        Send("{Blind}{Home}")
        return
    }

    if (GetKeyState("Shift", "P") || GetKeyState("Ctrl", "P") || GetKeyState("Alt", "P") || GetKeyState("LWin", "P") || GetKeyState("RWin", "P")) {
        Send("{Blind}{Home}")
        return
    }

    maxHoldMs := IsSet(HOME_MAX_HOLD_MS) ? HOME_MAX_HOLD_MS : 3500
    if (isHomeKeyHeld) {
        if (g_LastHomeDownTick > 0 && (A_TickCount - g_LastHomeDownTick > maxHoldMs)) {
            isHomeKeyHeld   := false
            g_IsHomeKeyHeld := false
        } else {
            return
        }
    }

    nowTick := A_TickCount
    releaseCooldownMs := IsSet(HOME_RELEASE_COOLDOWN_MS) ? HOME_RELEASE_COOLDOWN_MS : 140
    comboCooldownMs   := IsSet(HOME_COMBO_COOLDOWN_MS)   ? HOME_COMBO_COOLDOWN_MS   : 600
    debounceMs        := IsSet(HOME_DEBOUNCE_MS)         ? HOME_DEBOUNCE_MS         : 55
    shortMs           := IsSet(HOME_SHORT_PRESS_MS)      ? HOME_SHORT_PRESS_MS      : 250
    trailingGraceMs   := IsSet(HOME_TRAILING_GRACE_MS)   ? HOME_TRAILING_GRACE_MS   : 50

    if (g_LastHomeUpTick > 0 && (nowTick - g_LastHomeUpTick < releaseCooldownMs)) {
        return
    }

    isHomeKeyHeld               := true
    g_IsHomeKeyHeld             := true
    g_IsHomeTrailingGraceActive := false
    g_HomeKeyComboUsed          := false
    g_HomeCaptureFiredThisHold  := false
    g_HomePromptFiredThisHold   := false
    g_LastHomeDownTick          := nowTick

    if (GetKeyState("LButton", "P") || GetKeyState("RButton", "P")
     || (IsSet(g_DragStartTime) && g_DragStartTime > 0 && (nowTick - g_DragStartTime <= 120))
     || (IsSet(g_LastLButtonUpTime) && g_LastLButtonUpTime > 0 && (nowTick - g_LastLButtonUpTime <= 100))) {
        g_HomeKeyComboUsed := true
    }

    if ((g_LastLensCaptureTick > 0 && (nowTick - g_LastLensCaptureTick < comboCooldownMs))
     || (g_LastHomePromptTick > 0 && (nowTick - g_LastHomePromptTick < comboCooldownMs))) {
        g_HomeKeyComboUsed := true
    }

    try {
        if KeyWait("Home", "T" . (shortMs / 1000.0)) {
            holdDuration := A_TickCount - nowTick

            if (!g_HomeKeyComboUsed && holdDuration >= debounceMs) {
                if (trailingGraceMs > 0) {
                    g_IsHomeTrailingGraceActive := true
                    graceDeadline := A_TickCount + trailingGraceMs
                    while (A_TickCount < graceDeadline) {
                        if (g_HomeKeyComboUsed || GetKeyState("LButton", "P") || GetKeyState("RButton", "P") || GetKeyState("Home", "P")) {
                            g_HomeKeyComboUsed := true
                            break
                        }
                        Sleep(10)
                    }
                    g_IsHomeTrailingGraceActive := false
                }

                if (!g_HomeKeyComboUsed) {
                    NavigateBackUnderMouse(true)
                }
            }
        } else {
            remainingMaxMs := Max(200, maxHoldMs - shortMs)
            KeyWait("Home", "T" . (remainingMaxMs / 1000.0))
        }
    } finally {
        isHomeKeyHeld               := false
        g_IsHomeKeyHeld             := false
        g_IsHomeTrailingGraceActive := false
        g_HomeCaptureFiredThisHold  := false
        g_HomePromptFiredThisHold   := false
        g_LastHomeDownTick          := 0
        g_LastHomeUpTick            := A_TickCount
    }
}

; --- 4. 侧键 (Home) + 右键：打开暂停保存目录 / 唤起暂停保存位置管理面板 ---
OpenPauseSaveDirByHotkey() {
    global PORT_GoogleLensService
    RadialCluster.HideAll()

    port := IsSet(PORT_GoogleLensService) ? PORT_GoogleLensService : "15056"
    targetPath    := ""
    dispName      := ""
    usedFallback  := false
    gotFromServer := false

    ; 1. 优先通过 Google Lens 本地服务解析当前生效目录并记录至常用文件夹(最近 5 个)
    try {
        http := ComObject("WinHttp.WinHttpRequest.5.1")
        http.Open("GET", "http://127.0.0.1:" . port . "/pause_save_dir?create=1&record=1", false)
        http.SetTimeouts(120, 150, 200, 350)
        http.Send()
        if (http.Status == 200) {
            resp := http.ResponseText
            if (ParsePauseDirJson(resp, &targetPath, &dispName, &usedFallback)) {
                gotFromServer := true
            }
        }
    }

    ; 2. 服务未响应时直接读取 lens_config.json 离线解析，并后台静默唤醒服务
    if (!gotFromServer || targetPath == "") {
        cfgInfo      := ResolvePauseSaveDirFromConfig()
        targetPath   := cfgInfo.path
        dispName     := cfgInfo.displayName
        usedFallback := cfgInfo.fallback
        SetTimer(() => EnsurePauseLensServerQuiet(false), -30)
    }

    if (targetPath == "") {
        targetPath := A_Desktop
        dispName   := "桌面根目录"
    }

    if !DirExist(targetPath) {
        try DirCreate(targetPath)
    }
    if !DirExist(targetPath) {
        targetPath   := A_Desktop
        dispName     := "桌面根目录"
        usedFallback := true
    }

    OpenFolderWindowTop(targetPath, dispName)
    if (usedFallback) {
        SysUtils.ShowTip("📁 原暂停保存目录不可用，已打开桌面根目录", 1800)
    }
}

OpenPauseSaveManagerByHotkey() {
    global PORT_GoogleLensService
    RadialCluster.HideAll()

    port := IsSet(PORT_GoogleLensService) ? PORT_GoogleLensService : "15056"

    oldCoord := A_CoordModeMouse
    CoordMode("Mouse", "Screen")
    MouseGetPos(&mX, &mY)
    CoordMode("Mouse", oldCoord)

    payload := '{"x": ' . mX . ', "y": ' . mY . '}'
    DllCall("User32\AllowSetForegroundWindow", "Int", -1)

    res := HttpHelper.PostJson("http://127.0.0.1:" . port . "/show_pause_mgr", payload, false, 250)
    if (res != "" && InStr(res, "OK"))
        return

    if EnsurePauseLensServerQuiet(true) {
        res2 := HttpHelper.PostJson("http://127.0.0.1:" . port . "/show_pause_mgr", payload, false, 600)
        if (res2 != "" && InStr(res2, "OK"))
            return
    }

    SysUtils.ShowTip("⚠️ Google Lens 服务未响应 (端口 " . port . ")，无法打开暂停保存位置管理面板", -2200)
}

ParsePauseDirJson(jsonStr, &outPath, &outDisp, &outFallback) {
    outPath     := ""
    outDisp     := ""
    outFallback := false
    if (Trim(String(jsonStr), " `t`r`n") == "")
        return false

    try {
        html := ComObject("htmlfile")
        html.write("<meta http-equiv='X-UA-Compatible' content='IE=edge'>")
        obj := html.parentWindow.JSON.parse(jsonStr)
        try {
            if (Type(obj.path) == "String")
                outPath := Trim(obj.path, " `t`r`n")
        }
        try {
            if (Type(obj.display_name) == "String")
                outDisp := Trim(obj.display_name, " `t`r`n")
        }
        try outFallback := (obj.fallback == true)
        if (outPath != "")
            return true
    }

    if RegExMatch(jsonStr, '"path"\s*:\s*"((?:\\.|[^"\\])*)"', &mP)
        outPath := Trim(UnescapeSimpleJsonStr(mP[1]), " `t`r`n")
    if RegExMatch(jsonStr, '"display_name"\s*:\s*"((?:\\.|[^"\\])*)"', &mD)
        outDisp := Trim(UnescapeSimpleJsonStr(mD[1]), " `t`r`n")
    if RegExMatch(jsonStr, 'i)"fallback"\s*:\s*true')
        outFallback := true
    return (outPath != "")
}

UnescapeSimpleJsonStr(str) {
    out := ""
    len := StrLen(str)
    i := 1
    while (i <= len) {
        ch := SubStr(str, i, 1)
        if (ch == "\" && i < len) {
            nxt := SubStr(str, i + 1, 1)
            if (nxt == "\") {
                out .= "\"
                i += 2
                continue
            } else if (nxt == '"') {
                out .= '"'
                i += 2
                continue
            } else if (nxt == "/") {
                out .= "/"
                i += 2
                continue
            } else if (nxt == "n") {
                out .= "`n"
                i += 2
                continue
            } else if (nxt == "r") {
                out .= "`r"
                i += 2
                continue
            } else if (nxt == "t") {
                out .= "`t"
                i += 2
                continue
            } else if (nxt == "u" && i + 5 <= len) {
                hexStr := SubStr(str, i + 2, 4)
                if RegExMatch(hexStr, "i)^[0-9a-f]{4}$") {
                    out .= Chr(Integer("0x" . hexStr))
                    i += 6
                    continue
                }
            }
        }
        out .= ch
        i += 1
    }
    return out
}

ResolvePauseSaveDirFromConfig() {
    global APP_GoogleLensServerPy
    res := { path: A_Desktop, displayName: "桌面根目录", fallback: false }

    lensDir := A_ScriptDir "\English-Learning\image\Google-lens"
    if (IsSet(APP_GoogleLensServerPy) && APP_GoogleLensServerPy != "") {
        SplitPath(APP_GoogleLensServerPy, , &tmpDir)
        if (tmpDir != "")
            lensDir := tmpDir
    }
    cfgPath := RTrim(lensDir, "\") "\lens_config.json"
    if !FileExist(cfgPath)
        return res

    rawJson := ""
    try rawJson := FileRead(cfgPath, "UTF-8")
    if (Trim(rawJson, " `t`r`n") == "")
        return res

    rawDir := ""
    try {
        html := ComObject("htmlfile")
        html.write("<meta http-equiv='X-UA-Compatible' content='IE=edge'>")
        obj := html.parentWindow.JSON.parse(rawJson)
        try {
            if (Type(obj.pause_save_dir) == "String")
                rawDir := Trim(obj.pause_save_dir, " `t`r`n")
        }
    } catch {
        if RegExMatch(rawJson, '"pause_save_dir"\s*:\s*"((?:\\.|[^"\\])*)"', &mDir) {
            rawDir := Trim(UnescapeSimpleJsonStr(mDir[1]), " `t`r`n")
        }
    }

    if (rawDir == "")
        return res

    cleanDesk := RTrim(A_Desktop, "\/")
    cleanRaw  := RTrim(rawDir, "\/")
    if (StrLower(cleanRaw) == StrLower(cleanDesk))
        return res

    if DirExist(rawDir) {
        folderName := ""
        if RegExMatch(cleanRaw, "^[A-Za-z]:$")
            folderName := cleanRaw "\"
        else
            SplitPath(cleanRaw, &folderName)
        return { path: rawDir, displayName: (folderName != "" ? folderName : rawDir), fallback: false }
    }

    return { path: A_Desktop, displayName: "桌面根目录", fallback: true }
}

EnsurePauseLensServerQuiet(waitReady := true) {
    global PORT_GoogleLensService, APP_GoogleLensServerPy
    static lastLaunchTick := 0
    cooldownMs := 10000

    port := IsSet(PORT_GoogleLensService) ? PORT_GoogleLensService : "15056"
    try {
        http := ComObject("WinHttp.WinHttpRequest.5.1")
        http.Open("GET", "http://127.0.0.1:" . port . "/ping", false)
        http.SetTimeouts(80, 80, 80, 120)
        http.Send()
        if (http.Status == 200) {
            lastLaunchTick := 0
            return true
        }
    }

    if (lastLaunchTick > 0 && (A_TickCount - lastLaunchTick < cooldownMs))
        return false

    serverScript := (IsSet(APP_GoogleLensServerPy) && APP_GoogleLensServerPy != "")
        ? APP_GoogleLensServerPy
        : (A_ScriptDir "\English-Learning\image\Google-lens\lens_server.py")
    if !FileExist(serverScript)
        return false

    lastLaunchTick := A_TickCount
    SplitPath(serverScript, , &workDir)
    pywExe := SysUtils.ResolveValidPythonw(workDir)

    try {
        Run('"' pywExe '" "' serverScript '"', workDir, "Hide")
        if (!waitReady)
            return false

        Loop 25 {
            Sleep(120)
            try {
                http := ComObject("WinHttp.WinHttpRequest.5.1")
                http.Open("GET", "http://127.0.0.1:" . port . "/ping", false)
                http.SetTimeouts(80, 80, 80, 120)
                http.Send()
                if (http.Status == 200) {
                    lastLaunchTick := 0
                    return true
                }
            }
        }
    } catch {
        return false
    }
    return false
}

TriggerCopyQByHotkey() {
    global APP_CopyQ
    RadialCluster.HideAll()

    copyqPid := ProcessExist("copyq.exe")
    if (!copyqPid) {
        TriggerCopyQ()
        return
    }

    wasActive  := WinActive("ahk_exe copyq.exe") ? true : false
    wasVisible := WinExist("ahk_exe copyq.exe") ? true : false

    ; 仅释放标准修饰键，严禁发送 {Home Up} 导致 AHK 逻辑 Home 状态与物理状态脱节
    SendEvent("{Blind}{Ctrl Up}{Shift Up}{LWin Up}{RWin Up}{Alt Up}")
    Sleep(15)
    ; 同时指定虚拟键 vk43 与扫描码 sc02E，兼容中英文输入法及底层快捷键监听
    SendEvent("{LAlt Down}")
    Sleep(20)
    SendEvent("{vk43sc02E}")
    Sleep(20)
    SendEvent("{LAlt Up}")

    ; 若触发前 CopyQ 已处于前台，说明 Alt+C 可能用于关闭/切换菜单，不做强制 show 兜底
    if (wasActive)
        return

    ; 检测 Alt+C 是否成功唤起 CopyQ（主窗口激活或从托盘变为可见）
    if (WinWaitActive("ahk_exe copyq.exe", , 0.25))
        return
    if (!wasVisible && WinExist("ahk_exe copyq.exe"))
        return

    ; Alt+C 未响应时，直接通过 copyq.exe show 兜底唤起并提示
    copyqPath := ""
    if (IsSet(APP_CopyQ) && APP_CopyQ != "" && FileExist(APP_CopyQ)) {
        copyqPath := APP_CopyQ
    } else {
        oldDHW := DetectHiddenWindows(true)
        try copyqPath := WinGetProcessPath("ahk_pid " . copyqPid)
        DetectHiddenWindows(oldDHW)
    }

    if (copyqPath != "" && FileExist(copyqPath)) {
        SplitPath(copyqPath,, &workDir)
        try {
            Run('"' copyqPath '" show', workDir)
            if WinWait("ahk_exe copyq.exe", , 2) {
                Sleep(40)
                SysUtils.BringToTop(WinExist("ahk_exe copyq.exe"))
            }
            SysUtils.ShowTip("ℹ️ Alt+C 未响应，已直接唤起 CopyQ", 1400)
            return
        } catch as err {
            SysUtils.ShowTip("❌ 唤起 CopyQ 失败：" . err.Message, -2200)
            return
        }
    }

    SysUtils.ShowTip("⚠️ Alt+C 未唤起 CopyQ，且未定位到 copyq.exe 路径", -2200)
}
````

---

### 43. `Z-Modules\Hotkeys\HkMultiTap.ahk`

* **文件名**：`HkMultiTap.ahk`
* **相对路径**：`Z-Modules\Hotkeys\HkMultiTap.ahk`
* **绝对路径**：`C:\Users\raymond\Desktop\Hotkey-R\Z-Modules\Hotkeys\HkMultiTap.ahk`
* **文件类型**：AutoHotkey 脚本 (`.ahk`)
* **代码行数**：57 行

````autohotkey
#Requires AutoHotkey v2.0
; ==============================================================================
; 文件: Z-Modules\Hotkeys\HkMultiTap.ahk
; 说明: 多击与长按核心引擎 (MultiTap) 注册表及全部回调动作
; ==============================================================================

RegisterMultiTap("q",       3, TripleQAction)
RegisterMultiTap("z",       4, QuadZAction)
RegisterMultiTap("e",       4, QuadEAction)
RegisterMultiTap("Space",   4, QuadSpaceAction)
RegisterMultiTap("d",       4, QuadDAction, 280, 200, LongPressDAction, D_LONG_PRESS_MS)

TripleQAction() {
    Send("{Backspace 3}")
    SysUtils.SmartRun(APP_QuickOpenURL)
}

QuadZAction() {
    Send("{Backspace 4}")
    RunChromePWA(URL_ZLibrary)
}

QuadEAction() {
    Send("{Backspace 4}")
    SearchEverythingWithClipboard()
}

QuadSpaceAction() {
    Send("{Ctrl Up}{Shift Up}{Alt Up}{Backspace 3}")
    Sleep(150)
    TranslateAll()
}

QuadDAction() {
    Send("{Backspace 4}")
    SysUtils.SafeSetClipboard("")
    SysUtils.ShowTip("🗑️ 剪贴板已强制清空")
}

LongPressDAction() {
    Send("{Backspace}")
    SysUtils.SafeSetClipboard("")
    SysUtils.ShowTip("🗑 剪贴板已强制清空")
}

TripleRButtonAction() {
    global g_IsScriptPaused
    if (A_IsSuspended || A_IsPaused || g_IsScriptPaused) {
        ResumeScript()
    }
    if GetKeyState("RButton", "P") {
        KeyWait("RButton", "T0.3")
    }
    Send("{Esc}")
    Sleep(60)
    ManualCopyAndShowIcons("^c")
}
````

---

### 44. `Z-Modules\Hotkeys\HkPrefixLayers.ahk`

* **文件名**：`HkPrefixLayers.ahk`
* **相对路径**：`Z-Modules\Hotkeys\HkPrefixLayers.ahk`
* **绝对路径**：`C:\Users\raymond\Desktop\Hotkey-R\Z-Modules\Hotkeys\HkPrefixLayers.ahk`
* **文件类型**：AutoHotkey 脚本 (`.ahk`)
* **代码行数**：186 行

````autohotkey
#Requires AutoHotkey v2.0
; ==============================================================================
; 文件: Z-Modules\Hotkeys\HkPrefixLayers.ahk
; 说明: 反引号 ( ` ) 复合导航映射层、反斜杠 ( \ ) 开发者指令层与脚本暂停/恢复/退出控制
; ==============================================================================

; --- 1. 反引号 ( ` ) 复合导航映射层 (PWA 已移交 JSON 动态管理) ---
` & q::SysUtils.SmartRun(APP_QuickOpenURL)
` & 1::OpenChromeNewWindow()
` & 4::RunXournalPP()
` & 8::SysUtils.SmartRun(APP_Telegram)
` & 9::SysUtils.SmartRun(APP_Restart)
` & 0::SysUtils.SmartRun(APP_Shutdown)
` & n::SysUtils.SmartRun(APP_Ethernet)
` & g::TriggerGoogleOrLensFromClipboard()
` & p::OpenPowerShellSmart()
` & c::SysUtils.SmartRun(APP_CodePackGeneratorVBS)
` & a::SysUtils.SmartRun(APP_Antigravity)
` & k::SysUtils.SmartRun(APP_KokoroVBS)
` & v::OpenExplorerInVSCode()
` & w::SysUtils.SmartRun(APP_WorkBuddy)
` & s::RunCreateShortcut()
` & r::RunChromePWA(URL_Reddit)
` & b::LaunchCreateBlank()
` & y::RunChromePWA(URL_YouTube)

` & vkBC::LaunchSymbolInput(0)
` & vkBE::LaunchSymbolInput(1)

LaunchSymbolInput(page := 0) {
    global APP_SymbolInputPy
    scriptPath := IsSet(APP_SymbolInputPy) ? APP_SymbolInputPy : (A_ScriptDir "\Z-Modules\symbol-input\symbol_input.py")
    if !FileExist(scriptPath) {
        SysUtils.ShowTip("❌ 未找到符号输入脚本：`n" . scriptPath, -2000)
        return
    }
    SplitPath(scriptPath,, &workDir)
    pywExe := SysUtils.ResolveValidPythonw(workDir)
    Run('"' pywExe '" "' scriptPath '" --page ' . page, workDir, "Hide")
}

` & Left:: {
    MarkArrowPostMoveSuppress()
    WindowTileManager.MoveActiveWindow("Left")
}
` & Right:: {
    MarkArrowPostMoveSuppress()
    WindowTileManager.MoveActiveWindow("Right")
}
` & Up:: {
    MarkArrowPostMoveSuppress()
    WindowTileManager.MoveActiveWindow("Up")
}
` & Down:: {
    MarkArrowPostMoveSuppress()
    WindowTileManager.MoveActiveWindow("Down")
}

` & LButton::WindowTileManager.CycleSlotUnderMouse()
` & RButton::WindowCycle.CloseWindowUnderMouse()
` & F2::WindowCycle.Cycle()

`::HandleBacktickTap()
+`::SendText("~")

HandleBacktickTap() {
    global g_BacktickTapCount
    g_BacktickTapCount++

    if (g_BacktickTapCount >= 8) {
        g_BacktickTapCount := 0
        SetTimer(ResetBacktickTapCount, 0)
        Send("{Backspace 7}")
        LaunchPWAManager()
        return
    }

    SendText("``")
    SetTimer(ResetBacktickTapCount, -350)
}

ResetBacktickTapCount() {
    global g_BacktickTapCount := 0
}

; --- 2. 反斜杠 ( \ ) 开发者指令映射层与脚本启停控制 ---
\ & a::SysUtils.SmartRun(APP_RerunAnki)
; \ & b::SysUtils.SmartRun(APP_BatLauncherBuilderVBS)  ; 已释放给 Z-Config\pwa_configs.json 中的百度网盘 PWA (\ + b)
\ & v::SysUtils.SmartRun(APP_VbsLauncherBuilderVBS)
\ & p::SysUtils.SmartRun(APP_KillPython)
\ & t::CopyScriptToClipboard()
\ & c::LaunchDeveloperTemplateSelector()
\ & m::SysUtils.SmartRun(APP_Obsidian)
\ & g:: {
    if (g_IsImageReady || g_IsTextReady || SysUtils.SafeGetClipboard() != "") {
        TriggerUpload()
    } else {
        SysUtils.ShowTip("剪贴板中无有效图片或文本")
    }
}
\ & f::OpenFirefoxNewWindow()
\ & e::OpenEdgeNewWindow()
\ & i::SysUtils.SmartRun(APP_FuckIDM)
; \ & s::SysUtils.SmartRun(APP_StartupQuickAdd)  ; 已释放给 \ + s (APP_SecurityCenter)
\ & s::SysUtils.SmartRun(APP_SecurityCenter)
\ & RButton::WindowTileManager.CycleAllSlotsClockwise()

TriggerPauseScript(*) {
    PauseScript()
}

PauseScript() {
    global g_IsScriptPaused, g_PausedRButtonTapCount, g_PausedRButtonLastTime, g_RButtonTapCount
    RadialCluster.HideAll()
    g_IsScriptPaused := true
    g_PausedRButtonTapCount := 0
    g_PausedRButtonLastTime := 0
    g_RButtonTapCount := 0
    Suspend(true)
    A_IconTip := "Hotkey-R (已暂停 - 右键快速三击恢复)"
    SysUtils.ShowTip("⏸️ 脚本已暂停", -1500)
}

ResumeScript() {
    global g_IsScriptPaused, g_PausedRButtonTapCount, g_PausedRButtonLastTime, g_RButtonTapCount
    g_IsScriptPaused := false
    g_PausedRButtonTapCount := 0
    g_PausedRButtonLastTime := 0
    g_RButtonTapCount := 0
    if (A_IsPaused) {
        Pause(false)
    }
    Suspend(false)
    A_IconTip := "Hotkey-R - 点击打开工具集群"
    SysUtils.ShowTip("▶️ 脚本已启用", -1500)
}

#SuspendExempt

\ & 0::ToggleScriptStatus()

ToggleScriptStatus() {
    global g_IsScriptPaused
    if (A_IsSuspended || A_IsPaused || g_IsScriptPaused) {
        ResumeScript()
    } else {
        PauseScript()
    }
}

\ & Delete:: {
    DetectHiddenWindows true
    ahkList := WinGetList("ahk_class AutoHotkey")

    for hwnd in ahkList {
        if (hwnd != A_ScriptHwnd) {
            try WinClose("ahk_id " hwnd)
        }
    }
    ExitApp()
}

#SuspendExempt False

\::HandleBackslashTap()
+\::SendText("|")

HandleBackslashTap() {
    global g_BackslashTapCount
    g_BackslashTapCount++

    if (g_BackslashTapCount >= 8) {
        g_BackslashTapCount := 0
        SetTimer(ResetBackslashTapCount, 0)
        Send("{Backspace 7}")
        LaunchPWAManager()
        return
    }

    SendText("\")
    SetTimer(ResetBackslashTapCount, -350)
}

ResetBackslashTapCount() {
    global g_BackslashTapCount := 0
}
````

---

### 45. `Z-Modules\Hotkeys\HkState.ahk`

* **文件名**：`HkState.ahk`
* **相对路径**：`Z-Modules\Hotkeys\HkState.ahk`
* **绝对路径**：`C:\Users\raymond\Desktop\Hotkey-R\Z-Modules\Hotkeys\HkState.ahk`
* **文件类型**：AutoHotkey 脚本 (`.ahk`)
* **代码行数**：285 行

````autohotkey
#Requires AutoHotkey v2.0
; ==============================================================================
; 文件: Z-Modules\Hotkeys\HkState.ahk
; 说明: 热键模块集中状态声明与跨模块共享辅助函数
; ==============================================================================

; --- 窗口移动后方向键残留连发抑制 ---
global g_ArrowPostMoveSuppressUntil := 0

; --- Win / Alt + 鼠标左键冷却状态 ---
global g_LastWinLButtonFireTick := 0
global g_LastAltLButtonFireTick := 0

; --- 长按 Esc + 左键状态机 ---
global g_EscHeld              := false
global g_EscPassthrough       := false
global g_EscComboUsed         := false
global g_EscDownTick          := 0
global g_EscHoldSeq           := 0
global g_LastEscComboFireTick := 0
global g_EscInCloseAction     := false

; --- 方向键 + 鼠标左键组合状态 ---
global g_ArrowHoldState := Map(
    "Left",  { held: false, downTick: 0, comboUsed: false, lastFireTick: 0 },
    "Right", { held: false, downTick: 0, comboUsed: false, lastFireTick: 0 },
    "Up",    { held: false, downTick: 0, comboUsed: false, lastFireTick: 0 },
    "Down",  { held: false, downTick: 0, comboUsed: false, lastFireTick: 0 }
)

; --- F12 / End 连击状态 ---
global g_F12TapCount         := 0
global g_F12TargetChromeHwnd := 0
global g_EndTapCount         := 0
global g_EndIsTextMode       := false

; --- 鼠标右键长按/三击状态 ---
global g_RButtonTapCount       := 0
global g_PausedRButtonTapCount := 0
global g_PausedRButtonLastTime := 0

; --- 反引号 / 反斜杠连击状态 ---
global g_BacktickTapCount  := 0
global g_BackslashTapCount := 0

; --- 鼠标侧键 (AppsKey / Menu) 状态机 ---
global g_AppsKeyComboUsed             := false
global g_AppsKeyDownTick              := 0
global g_AppsKeyLastUpTick            := 0
global g_IsAppsKeyHeld                := false
global g_IsAppsKeyTrailingGraceActive := false
global g_AppsKeyTrailingGraceDeadline := 0
global g_LastAppsKeyLButtonFireTick   := 0
global g_LastAppsKeyComboFireTick     := 0
global g_AppsKeyPassthrough           := false

; --- 鼠标侧键 (Home) 状态机 ---
global g_HomeKeyComboUsed          := false
global g_HomeCaptureFiredThisHold  := false
global g_LastLensCaptureTick       := 0
global g_HomePromptFiredThisHold   := false
global g_LastHomePromptTick        := 0
global g_LastHomeDownTick          := 0
global g_LastHomeUpTick            := 0
global g_IsHomeKeyHeld             := false
global g_IsHomeTrailingGraceActive := false

; ==============================================================================
;                         【跨模块共享辅助函数】
; ==============================================================================

MarkArrowPostMoveSuppress() {
    global g_ArrowPostMoveSuppressUntil, ARROW_POST_MOVE_SUPPRESS_MS
    suppressMs := IsSet(ARROW_POST_MOVE_SUPPRESS_MS) ? ARROW_POST_MOVE_SUPPRESS_MS : 220
    g_ArrowPostMoveSuppressUntil := A_TickCount + suppressMs
}

IsScreenshotOverlayActive() {
    return WinActive("ahk_exe Snipaste.exe")
        || WinActive("ahk_exe PixPin.exe")
        || WinActive("ahk_exe SnippingTool.exe")
        || WinActive("ahk_exe SnippingToolApp.exe")
        || WinActive("ahk_exe ScreenClippingHost.exe")
}

HandleLongPressKey(vk, holdMs, onLongPress) {
    global g_IsScriptPaused
    static heldKeys := Map()

    if (g_IsScriptPaused || A_IsSuspended || A_IsPaused) {
        Send("{Blind}{" . vk . "}")
        return
    }

    if (GetKeyState("Shift", "P") || GetKeyState("Ctrl", "P") || GetKeyState("Alt", "P") || GetKeyState("LWin", "P") || GetKeyState("RWin", "P")) {
        Send("{Blind}{" . vk . "}")
        return
    }

    if (heldKeys.Get(vk, false))
        return

    heldKeys[vk] := true
    try {
        if KeyWait(vk, "T" . (holdMs / 1000.0)) {
            Send("{Blind}{" . vk . "}")
        } else {
            onLongPress()
            KeyWait(vk, "T3.0")
        }
    } finally {
        heldKeys[vk] := false
    }
}

SelectAllCopyAndShowIcons() {
    global g_LastCopiedText, g_IsTextReady, g_IsImageReady, g_SavedImageClip, g_LastImageCopyTime
    global g_PriorClipboardAll, g_PriorClipboardText, g_LastActiveTargetWin

    if !ClipboardWatcher.AcquireCopyLock() {
        RadialCluster.ShowAll(4000)
        return
    }

    try {
        ClipboardWatcher.SuppressAutoImage(1000)

        g_LastActiveTargetWin := WinExist("A")
        g_PriorClipboardText  := SysUtils.SafeGetClipboard()
        g_PriorClipboardAll   := SysUtils.SafeGetClipboardAll()
        oldClip := g_PriorClipboardAll
        SysUtils.SafeSetClipboard("")

        SendEvent("{Blind}{Ctrl Up}{Shift Up}{Alt Up}{LWin Up}{RWin Up}")
        Sleep(15)
        SendEvent("^a")
        Sleep(55)
        SendEvent("^c")
        Sleep(15)

        if ClipWait(0.08, 1) {
            if (DllCall("IsClipboardFormatAvailable", "UInt", 2)
             || DllCall("IsClipboardFormatAvailable", "UInt", 8)
             || DllCall("IsClipboardFormatAvailable", "UInt", 17)) {
                g_LastImageCopyTime := A_TickCount
                g_SavedImageClip    := SysUtils.SafeGetClipboardAll()
                g_LastCopiedText    := ""
                g_IsImageReady      := true
                g_IsTextReady       := false
            } else if (DllCall("IsClipboardFormatAvailable", "UInt", 15)) {
                trimmedFiles := Trim(SysUtils.SafeGetClipboard(), " `t`r`n")
                if (trimmedFiles != "") {
                    g_LastImageCopyTime := A_TickCount
                    g_SavedImageClip    := SysUtils.SafeGetClipboardAll()
                    g_LastCopiedText    := trimmedFiles
                    g_IsTextReady       := true
                    g_IsImageReady      := true
                } else {
                    ClipboardWatcher.RestorePriorClipboard(oldClip)
                }
            } else {
                trimmedText := Trim(SysUtils.SafeGetClipboard(), " `t`r`n")
                if (trimmedText != "") {
                    g_LastCopiedText := trimmedText
                    g_IsTextReady    := true
                    g_IsImageReady   := false
                } else {
                    ClipboardWatcher.RestorePriorClipboard(oldClip)
                }
            }
        } else {
            ClipboardWatcher.RestorePriorClipboard(oldClip)
        }

        RadialCluster.ShowAll(4000)
    } finally {
        ClipboardWatcher.ReleaseCopyLock()
    }
}

CycleOrMinimizeWindowUnderMouse(showDesktopAfterAll := false) {
    global g_FloatingGuisActive
    if (g_FloatingGuisActive)
        RadialCluster.HideAll()

    oldCoord := A_CoordModeMouse
    CoordMode("Mouse", "Screen")
    MouseGetPos(&mX, &mY, &rawHwnd)
    CoordMode("Mouse", oldCoord)

    hoverWin := 0
    if (rawHwnd) {
        hoverWin := DllCall("User32\GetAncestor", "Ptr", rawHwnd, "UInt", 2, "Ptr")
        if (!hoverWin || !WinExist("ahk_id " . hoverWin))
            hoverWin := rawHwnd
    }

    prevCycleTick := WindowTileManager.slotCycleLastTick
    prevCycleKey  := WindowTileManager.slotCycleKey
    prevCycleIdx  := WindowTileManager.slotCycleIndex
    WindowTileManager.CycleSlotUnderMouse(true, showDesktopAfterAll)

    didSwitch := (WindowTileManager.slotCycleLastTick > 0
               && (WindowTileManager.slotCycleLastTick != prevCycleTick
                || WindowTileManager.slotCycleKey != prevCycleKey
                || WindowTileManager.slotCycleIndex != prevCycleIdx))
    if (!didSwitch && hoverWin && WinExist("ahk_id " . hoverWin)) {
        if WindowTileManager.IsValidWindowForEvacuate(hoverWin) {
            try {
                if (WinGetMinMax("ahk_id " . hoverWin) != -1) {
                    WinMinimize("ahk_id " . hoverWin)
                    SysUtils.ShowTip("🔽 已最小化当前窗口", 1200)
                }
            } catch {
                SysUtils.ShowTip("❌ 最小化窗口失败", 1200)
            }
        }
    }
}

NavigateBackUnderMouse(fromSideButton := false) {
    global g_HomeCaptureFiredThisHold, g_LastLensCaptureTick
    global g_HomePromptFiredThisHold, g_LastHomePromptTick
    global HOME_COMBO_COOLDOWN_MS

    if (fromSideButton) {
        comboCooldownMs := IsSet(HOME_COMBO_COOLDOWN_MS) ? HOME_COMBO_COOLDOWN_MS : 600
        if IsScreenshotOverlayActive()
            return
        if (GetKeyState("LButton", "P") || GetKeyState("RButton", "P"))
            return
        if (g_HomeCaptureFiredThisHold || (g_LastLensCaptureTick > 0 && (A_TickCount - g_LastLensCaptureTick < comboCooldownMs)))
            return
        if (g_HomePromptFiredThisHold || (g_LastHomePromptTick > 0 && (A_TickCount - g_LastHomePromptTick < comboCooldownMs)))
            return
    }

    MouseGetPos(,, &rawHwnd)
    if !rawHwnd
        return

    hoverWin := DllCall("User32\GetAncestor", "Ptr", rawHwnd, "UInt", 2, "Ptr")
    if (!hoverWin || !WinExist("ahk_id " . hoverWin))
        hoverWin := rawHwnd

    actHwnd := WinActive("A")

    ; 严禁使用 {Blind}{Left}，避免 Alt 提前抬起时退化为向输入框发送向左方向键
    if (actHwnd && actHwnd == hoverWin) {
        SendInput("!{Left}")
        return
    }

    class := ""
    try class := WinGetClass("ahk_id " . hoverWin)
    static ignoreClasses := Map(
        "Progman", true,
        "WorkerW", true,
        "Shell_TrayWnd", true,
        "Shell_SecondaryTrayWnd", true,
        "Windows.UI.Core.CoreWindow", true,
        "XamlExplorerHostIslandWindow", true
    )
    if ignoreClasses.Has(class) {
        if (!fromSideButton)
            SendInput("!{Left}")
        return
    }

    myPID := ProcessExist()
    try {
        if (WinGetPID("ahk_id " . hoverWin) == myPID) {
            if (!fromSideButton)
                SendInput("!{Left}")
            return
        }
    } catch {
        return
    }

    DllCall("User32\PostMessage", "Ptr", hoverWin, "UInt", 0x0319, "Ptr", hoverWin, "Ptr", 0x10000)

    DllCall("User32\SetForegroundWindow", "Ptr", hoverWin)
    try WinActivate("ahk_id " . hoverWin)
}
````

---

### 46. `Z-Modules\Hotkeys\HkWindowAndTile.ahk`

* **文件名**：`HkWindowAndTile.ahk`
* **相对路径**：`Z-Modules\Hotkeys\HkWindowAndTile.ahk`
* **绝对路径**：`C:\Users\raymond\Desktop\Hotkey-R\Z-Modules\Hotkeys\HkWindowAndTile.ahk`
* **文件类型**：AutoHotkey 脚本 (`.ahk`)
* **代码行数**：606 行

````autohotkey
#Requires AutoHotkey v2.0
; ==============================================================================
; 文件: Z-Modules\Hotkeys\HkWindowAndTile.ahk
; 说明: F2/Win 分屏平铺、Win+D 当前屏最小化/恢复、Win/Alt+左键槽位切换、长按 Esc+左键关标签、方向键+左键组合
; ==============================================================================

; --- 1. 桌面全量分屏与槽位定向移动 (F2/Win 生态 & Windows Zoom) ---
#z::WindowTileManager.ToggleWindowsZoom()
~#Tab::WindowTileManager.NotifyTaskView()

F2 & 1::WindowTileManager.MaximizeAll()
F2 & 2::WindowTileManager.Tile(2)
F2 & 3::WindowTileManager.Tile(3)
F2 & 4::WindowTileManager.Tile(4)
F2 & 5::WindowTileManager.StackFive()
F2 & 6::WindowTileManager.Tile(6)

F2 & Left:: {
    MarkArrowPostMoveSuppress()
    WindowTileManager.MoveActiveWindow("Left")
}
F2 & Right:: {
    MarkArrowPostMoveSuppress()
    WindowTileManager.MoveActiveWindow("Right")
}
F2 & Up:: {
    MarkArrowPostMoveSuppress()
    WindowTileManager.MoveActiveWindow("Up")
}
F2 & Down:: {
    MarkArrowPostMoveSuppress()
    WindowTileManager.MoveActiveWindow("Down")
}

#HotIf !(A_IsSuspended || A_IsPaused || g_IsScriptPaused)
$#Left:: {
    MarkArrowPostMoveSuppress()
    WindowTileManager.MoveActiveWindow("Left")
}
$#Right:: {
    MarkArrowPostMoveSuppress()
    WindowTileManager.MoveActiveWindow("Right")
}
$#Up:: {
    MarkArrowPostMoveSuppress()
    WindowTileManager.MoveActiveWindow("Up")
}
$#Down:: {
    MarkArrowPostMoveSuppress()
    WindowTileManager.MoveActiveWindow("Down")
}
#HotIf

F2 & LButton::WindowTileManager.TogglePinHoverWindow()
F2 & RButton::WindowTileManager.EvacuateUnderPinnedWindows()

TriggerTogglePinWindow(*) {
    RadialCluster.HideAll()
    Sleep(25)
    WindowTileManager.TogglePinHoverWindow()
}

$F2::Send("{F2}")

#e::OpenDesktopFolderTop()
F2 & a::SysUtils.SmartRun(APP_QuickStart)
F2 & w::RunChromePWA(URL_WpsSuji)
F2 & p::Run('explorer.exe "' EnvGet("ProgramData") '\Microsoft\Windows\Start Menu\Programs"')
F2 & r::Run('explorer.exe "' A_ScriptDir '"')
F2 & c::TriggerCodePack()  ; 调用 Z-Modules\code-pack.ahk 启动 Z-Modules\code-pack\run.vbs

; --- 1.1 Win + D 仅最小化/恢复当前鼠标所在屏幕 & Win + H / S / C / G 打开桌面指定项目（$ 强制走键盘钩子，屏蔽系统原功能） ---
#HotIf !(A_IsSuspended || A_IsPaused || g_IsScriptPaused)
$#d::HandleWinD()
$#h::HandleWinDesktopShortcut("Hotkey-R", "h")
$#s::HandleWinDesktopShortcut("software-guide", "s")
$#c::HandleWinDesktopShortcut("career", "c")
$#g::HandleWinDesktopShortcut("graduation-project", "g")
#HotIf

HandleWinD() {
    static lastFireTick := 0
    static isRunning := false
    if (isRunning)
        return

    nowTick := A_TickCount
    if (lastFireTick > 0 && (nowTick - lastFireTick < 250)) {
        KeyWait("d", "T2.0")
        return
    }

    isRunning := true
    lastFireTick := nowTick
    try {
        RadialCluster.HideAll()
        WindowCycle.ToggleShowDesktopOnMouseMonitor()
        KeyWait("d", "T2.0")
    } finally {
        isRunning := false
    }
}

HandleWinDesktopShortcut(itemName, keyName) {
    static lastLaunchTicks := Map()
    nowTick := A_TickCount
    lastTick := lastLaunchTicks.Has(itemName) ? lastLaunchTicks[itemName] : 0

    ; 防长按连发重复弹出多个窗口，同时持续拦截按键防止触发系统原功能
    if (lastTick == 0 || (nowTick - lastTick >= 450)) {
        lastLaunchTicks[itemName] := nowTick
        SetTimer(OpenDesktopItemTop.Bind(itemName), -1)
    }

    KeyWait(keyName, "T2.0")
}

; --- 2. Win + 鼠标左键 (短击切换槽位/最小化，长按窗口列表) ---
#HotIf !(A_IsSuspended || A_IsPaused || g_IsScriptPaused) && !IsAppsKeySideButtonActive() && !IsHomeSideButtonActive()

$#LButton::HandleWinLButton()

#HotIf

HandleWinLButton() {
    global g_LastWinLButtonFireTick
    global g_DragStartX := 0, g_DragStartY := 0, g_DragStartTime := 0, g_DragStartWin := 0
    global WIN_LBUTTON_HOLD_MS, WIN_LBUTTON_MIN_CLICK_MS, WIN_COMBO_COOLDOWN_MS

    lbtnDownTick := A_TickCount
    holdMs       := IsSet(WIN_LBUTTON_HOLD_MS)      ? WIN_LBUTTON_HOLD_MS      : 260
    minClickMs   := IsSet(WIN_LBUTTON_MIN_CLICK_MS) ? WIN_LBUTTON_MIN_CLICK_MS : 20
    cooldownMs   := IsSet(WIN_COMBO_COOLDOWN_MS)    ? WIN_COMBO_COOLDOWN_MS    : 200

    if (g_LastWinLButtonFireTick > 0 && (lbtnDownTick - g_LastWinLButtonFireTick < cooldownMs)) {
        KeyWait("LButton", "T0.5")
        g_DragStartX := 0, g_DragStartY := 0, g_DragStartTime := 0, g_DragStartWin := 0
        return
    }

    isShortClick := KeyWait("LButton", "T" . (holdMs / 1000.0))
    lbtnDuration := A_TickCount - lbtnDownTick

    g_DragStartX := 0, g_DragStartY := 0, g_DragStartTime := 0, g_DragStartWin := 0

    if (!isShortClick) {
        g_LastWinLButtonFireTick := A_TickCount
        RadialCluster.HideAll()
        WindowListManager.Show()
        KeyWait("LButton", "T10.0")
        g_LastWinLButtonFireTick := A_TickCount
        return
    }

    if (lbtnDuration < minClickMs)
        return

    nowTick := A_TickCount
    if (g_LastWinLButtonFireTick > 0 && (nowTick - g_LastWinLButtonFireTick < cooldownMs))
        return

    g_LastWinLButtonFireTick := nowTick
    CycleOrMinimizeWindowUnderMouse()
}

; --- 3. Alt + 鼠标左键短击 (切换鼠标所在槽位的窗口) ---
#HotIf !(A_IsSuspended || A_IsPaused || g_IsScriptPaused) && !IsAppsKeySideButtonActive() && !IsHomeSideButtonActive()

!LButton::HandleAltLButton()

#HotIf

HandleAltLButton() {
    global g_LastAltLButtonFireTick
    global g_DragStartX := 0, g_DragStartY := 0, g_DragStartTime := 0, g_DragStartWin := 0
    global ALT_LBUTTON_SHORT_CLICK_MS, ALT_LBUTTON_MIN_CLICK_MS, ALT_COMBO_COOLDOWN_MS

    downTick   := A_TickCount
    shortMs    := IsSet(ALT_LBUTTON_SHORT_CLICK_MS) ? ALT_LBUTTON_SHORT_CLICK_MS : 260
    minClickMs := IsSet(ALT_LBUTTON_MIN_CLICK_MS)   ? ALT_LBUTTON_MIN_CLICK_MS   : 20
    cooldownMs := IsSet(ALT_COMBO_COOLDOWN_MS)      ? ALT_COMBO_COOLDOWN_MS      : 200

    if (g_LastAltLButtonFireTick > 0 && (downTick - g_LastAltLButtonFireTick < cooldownMs)) {
        KeyWait("LButton", "T0.5")
        g_DragStartX := 0, g_DragStartY := 0, g_DragStartTime := 0, g_DragStartWin := 0
        return
    }

    oldCoord := A_CoordModeMouse
    CoordMode("Mouse", "Screen")
    MouseGetPos(&x0, &y0)
    CoordMode("Mouse", oldCoord)

    dragThreshold := 6
    isPassthrough := false

    while GetKeyState("LButton", "P") {
        oldCoord := A_CoordModeMouse
        CoordMode("Mouse", "Screen")
        MouseGetPos(&cx, &cy)
        CoordMode("Mouse", oldCoord)

        dist := Sqrt(((cx - x0) ** 2) + ((cy - y0) ** 2))
        if (dist > dragThreshold || (A_TickCount - downTick >= shortMs)) {
            isPassthrough := true
            break
        }
        Sleep(10)
    }

    if (isPassthrough) {
        SendEvent("{Blind}{LButton Down}")
        KeyWait("LButton", "T10.0")
        SendEvent("{Blind}{LButton Up}")
        g_DragStartX := 0, g_DragStartY := 0, g_DragStartTime := 0, g_DragStartWin := 0
        return
    }

    lbtnDuration := A_TickCount - downTick
    g_DragStartX := 0, g_DragStartY := 0, g_DragStartTime := 0, g_DragStartWin := 0

    if (lbtnDuration < minClickMs)
        return

    nowTick := A_TickCount
    if (g_LastAltLButtonFireTick > 0 && (nowTick - g_LastAltLButtonFireTick < cooldownMs))
        return

    g_LastAltLButtonFireTick := nowTick
    CycleOrMinimizeWindowUnderMouse()
}

; --- 4. 长按 Esc + 鼠标左键单击 (模拟 Ctrl+W 关闭当前标签页，短按与修饰键透传) ---
IsEscHoldComboActive() {
    global g_EscHeld, g_EscPassthrough, g_EscComboUsed, g_EscDownTick
    global ESC_COMBO_ARM_MS, ESC_MAX_HOLD_MS

    if (!g_EscHeld || g_EscPassthrough)
        return false

    if (GetKeyState("Shift", "P") || GetKeyState("Ctrl", "P") || GetKeyState("Alt", "P") || GetKeyState("LWin", "P") || GetKeyState("RWin", "P"))
        return false

    ; 若系统切换焦点/UAC 吞掉 Esc Up，检测到物理 Esc 已松开则立即自愈清锁
    if !GetKeyState("Esc", "P") {
        g_EscHeld      := false
        g_EscDownTick  := 0
        g_EscComboUsed := false
        return false
    }

    nowTick   := A_TickCount
    maxHoldMs := IsSet(ESC_MAX_HOLD_MS) ? ESC_MAX_HOLD_MS : 8000
    if (g_EscDownTick > 0 && (nowTick - g_EscDownTick > maxHoldMs)) {
        g_EscHeld      := false
        g_EscDownTick  := 0
        g_EscComboUsed := false
        return false
    }

    armMs := IsSet(ESC_COMBO_ARM_MS) ? ESC_COMBO_ARM_MS : 140
    return (g_EscDownTick > 0 && (nowTick - g_EscDownTick >= armMs))
}

$*Esc::HandleEscKey()
$*Esc Up::HandleEscKeyUp()

HandleEscKey(*) {
    global g_IsScriptPaused, g_EscHeld, g_EscPassthrough, g_EscComboUsed
    global g_EscDownTick, g_EscHoldSeq, ESC_MAX_HOLD_MS

    if (g_IsScriptPaused || A_IsSuspended || A_IsPaused) {
        g_EscPassthrough := true
        Send("{Blind}{Esc Down}")
        return
    }

    maxHoldMs := IsSet(ESC_MAX_HOLD_MS) ? ESC_MAX_HOLD_MS : 8000
    nowTick   := A_TickCount

    if (g_EscHeld && g_EscDownTick > 0 && (nowTick - g_EscDownTick > maxHoldMs)) {
        g_EscHeld        := false
        g_EscPassthrough := false
        g_EscComboUsed   := false
        g_EscDownTick    := 0
    }

    if (g_EscHeld) {
        if (g_EscPassthrough) {
            Send("{Blind}{Esc Down}")
        }
        return
    }

    RadialCluster.HideAll()

    if (GetKeyState("Shift", "P") || GetKeyState("Ctrl", "P") || GetKeyState("Alt", "P")
     || GetKeyState("LWin", "P") || GetKeyState("RWin", "P")
     || GetKeyState("LButton", "P") || GetKeyState("RButton", "P")) {
        g_EscHeld        := true
        g_EscPassthrough := true
        g_EscComboUsed   := false
        g_EscDownTick    := nowTick
        g_EscHoldSeq++
        Send("{Blind}{Esc Down}")
        return
    }

    g_EscHeld        := true
    g_EscPassthrough := false
    g_EscComboUsed   := false
    g_EscDownTick    := nowTick
    g_EscHoldSeq++
}

HandleEscKeyUp(*) {
    global g_IsScriptPaused, g_EscHeld, g_EscPassthrough, g_EscComboUsed
    global g_EscDownTick, g_EscHoldSeq, ESC_SHORT_PRESS_MS

    wasHeld        := g_EscHeld
    wasPassthrough := g_EscPassthrough
    wasComboUsed   := g_EscComboUsed
    downTick       := g_EscDownTick

    g_EscHeld        := false
    g_EscPassthrough := false
    g_EscComboUsed   := false
    g_EscDownTick    := 0
    g_EscHoldSeq++

    if (g_IsScriptPaused || A_IsSuspended || A_IsPaused) {
        if (wasPassthrough)
            Send("{Blind}{Esc Up}")
        return
    }

    if (wasPassthrough) {
        Send("{Blind}{Esc Up}")
        return
    }

    if (wasComboUsed)
        return

    shortMs := IsSet(ESC_SHORT_PRESS_MS) ? ESC_SHORT_PRESS_MS : 350
    if (wasHeld && downTick > 0 && (A_TickCount - downTick <= shortMs)) {
        SendEvent("{Esc}")
        OnEscTapRelease()
    }
}

#HotIf !(A_IsSuspended || A_IsPaused || g_IsScriptPaused) && !IsAppsKeySideButtonActive() && !IsHomeSideButtonActive() && (GetActiveArrowHoldDir() == "") && IsEscHoldComboActive()

LButton::HandleEscLButton()

#HotIf

HandleEscLButton() {
    global g_EscHoldSeq, g_EscComboUsed, g_LastEscComboFireTick
    global g_DragStartX := 0, g_DragStartY := 0, g_DragStartTime := 0, g_DragStartWin := 0
    global ESC_LBUTTON_SHORT_CLICK_MS, ESC_LBUTTON_MIN_CLICK_MS, ESC_LBUTTON_DRAG_PX, ESC_COMBO_COOLDOWN_MS

    holdSeq    := g_EscHoldSeq
    downTick   := A_TickCount
    shortMs    := IsSet(ESC_LBUTTON_SHORT_CLICK_MS) ? ESC_LBUTTON_SHORT_CLICK_MS : 300
    minClickMs := IsSet(ESC_LBUTTON_MIN_CLICK_MS)   ? ESC_LBUTTON_MIN_CLICK_MS   : 15
    dragPx     := IsSet(ESC_LBUTTON_DRAG_PX)        ? ESC_LBUTTON_DRAG_PX        : 8
    cooldownMs := IsSet(ESC_COMBO_COOLDOWN_MS)      ? ESC_COMBO_COOLDOWN_MS      : 180

    g_EscComboUsed := true
    ResetEscTapCount()

    if (g_LastEscComboFireTick > 0 && (downTick - g_LastEscComboFireTick < cooldownMs)) {
        KeyWait("LButton", "T0.5")
        g_DragStartX := 0, g_DragStartY := 0, g_DragStartTime := 0, g_DragStartWin := 0
        return
    }

    oldCoord := A_CoordModeMouse
    CoordMode("Mouse", "Screen")
    MouseGetPos(&x0, &y0)
    CoordMode("Mouse", oldCoord)

    isAborted := false
    while GetKeyState("LButton", "P") {
        oldCoord := A_CoordModeMouse
        CoordMode("Mouse", "Screen")
        MouseGetPos(&cx, &cy)
        CoordMode("Mouse", oldCoord)

        dist := Sqrt(((cx - x0) ** 2) + ((cy - y0) ** 2))
        if (dist > dragPx || (A_TickCount - downTick > shortMs)) {
            isAborted := true
            break
        }
        Sleep(10)
    }

    lbtnDuration := A_TickCount - downTick
    g_DragStartX := 0, g_DragStartY := 0, g_DragStartTime := 0, g_DragStartWin := 0

    if (isAborted) {
        KeyWait("LButton", "T10.0")
        return
    }

    if (lbtnDuration < minClickMs)
        return

    nowTick := A_TickCount
    if (g_LastEscComboFireTick > 0 && (nowTick - g_LastEscComboFireTick < cooldownMs))
        return

    if (g_EscHoldSeq != holdSeq && g_EscHoldSeq != holdSeq + 1)
        return

    g_LastEscComboFireTick := nowTick
    CloseTabUnderMouse()
}

CloseTabUnderMouse() {
    global g_FloatingGuisActive, g_EscInCloseAction
    if (g_EscInCloseAction)
        return

    g_EscInCloseAction := true
    try {
        if (g_FloatingGuisActive)
            RadialCluster.HideAll()

        oldCoord := A_CoordModeMouse
        CoordMode("Mouse", "Screen")
        MouseGetPos(&mX, &mY, &rawHwnd)
        CoordMode("Mouse", oldCoord)

        targetHwnd := WindowCycle.ResolveTargetWindowAtPoint(mX, mY, rawHwnd)
        if (!targetHwnd || !WinExist("ahk_id " . targetHwnd))
            return

        if (WinActive("A") != targetHwnd) {
            SysUtils.BringToTop(targetHwnd)
            WinWaitActive("ahk_id " . targetHwnd, , 0.35)
            if (WinActive("A") != targetHwnd)
                return
            Sleep(20)
        }

        SendEvent("{Blind}{Shift Up}{Alt Up}{LWin Up}{RWin Up}")
        Sleep(10)
        SendEvent("{Ctrl Down}")
        Sleep(15)
        SendEvent("{vk57}")
        Sleep(15)
        SendEvent("{Ctrl Up}")
    } finally {
        g_EscInCloseAction := false
    }
}

; --- 5. 方向键 (左/右/上/下) + 鼠标左键组合调度 (纯原生透传 + 超时自愈版) ---
GetActiveArrowHoldDir() {
    global g_ArrowHoldState, ARROW_MAX_HOLD_MS
    maxHoldMs := IsSet(ARROW_MAX_HOLD_MS) ? ARROW_MAX_HOLD_MS : 2500
    for dir in ["Left", "Right", "Up", "Down"] {
        st := g_ArrowHoldState[dir]
        if (st.held) {
            if (!GetKeyState(dir, "P") || (st.downTick > 0 && (A_TickCount - st.downTick > maxHoldMs))) {
                st.held      := false
                st.downTick  := 0
                st.comboUsed := false
                continue
            }
            return dir
        }
    }
    return ""
}

#HotIf !(A_IsSuspended || A_IsPaused || g_IsScriptPaused) && (A_TickCount < g_ArrowPostMoveSuppressUntil) && !GetKeyState("F2", "P") && !GetKeyState("``", "P") && !GetKeyState("LWin", "P") && !GetKeyState("RWin", "P")
*Left::return
*Right::return
*Up::return
*Down::return
#HotIf

#HotIf !(A_IsSuspended || A_IsPaused || g_IsScriptPaused) && !IsAppsKeySideButtonActive() && !IsHomeSideButtonActive() && (GetActiveArrowHoldDir() != "")

LButton::HandleArrowLButtonCombo()

#HotIf

HandleArrowLButtonCombo() {
    global g_ArrowHoldState
    global g_DragStartX := 0, g_DragStartY := 0, g_DragStartTime := 0, g_DragStartWin := 0
    global g_FloatingGuisActive
    global ARROW_LBUTTON_SHORT_CLICK_MS, ARROW_UD_LBUTTON_CLICK_MS, ARROW_LBUTTON_MIN_CLICK_MS, ARROW_COMBO_COOLDOWN_MS

    dir := GetActiveArrowHoldDir()
    if (dir == "") {
        SendEvent("{Blind}{LButton Down}")
        KeyWait("LButton", "T10.0")
        SendEvent("{Blind}{LButton Up}")
        return
    }

    st := g_ArrowHoldState[dir]
    st.comboUsed := true

    lbtnDownTick := A_TickCount
    maxClickMs   := (dir == "Left" || dir == "Right")
        ? (IsSet(ARROW_LBUTTON_SHORT_CLICK_MS) ? ARROW_LBUTTON_SHORT_CLICK_MS : 280)
        : (IsSet(ARROW_UD_LBUTTON_CLICK_MS)    ? ARROW_UD_LBUTTON_CLICK_MS    : 450)
    minClickMs   := IsSet(ARROW_LBUTTON_MIN_CLICK_MS) ? ARROW_LBUTTON_MIN_CLICK_MS : 15
    cooldownMs   := IsSet(ARROW_COMBO_COOLDOWN_MS)    ? ARROW_COMBO_COOLDOWN_MS    : 180

    if (st.lastFireTick > 0 && (lbtnDownTick - st.lastFireTick < cooldownMs)) {
        KeyWait("LButton", "T0.5")
        g_DragStartX := 0, g_DragStartY := 0, g_DragStartTime := 0, g_DragStartWin := 0
        return
    }

    isValidClick := KeyWait("LButton", "T" . (maxClickMs / 1000.0))
    lbtnDuration := A_TickCount - lbtnDownTick

    g_DragStartX := 0, g_DragStartY := 0, g_DragStartTime := 0, g_DragStartWin := 0

    if (!isValidClick) {
        KeyWait("LButton", "T10.0")
        return
    }

    if (lbtnDuration < minClickMs)
        return

    nowTick := A_TickCount
    if (st.lastFireTick > 0 && (nowTick - st.lastFireTick < cooldownMs))
        return

    st.lastFireTick := nowTick
    if (g_FloatingGuisActive)
        RadialCluster.HideAll()

    switch dir {
        case "Left":
            WindowTileManager.MoveWindowSlotCounterClockwise()
        case "Right":
            WindowTileManager.MoveWindowSlotClockwise()
        case "Down":
            WindowCycle.MinimizeWindowUnderMouse(true)
        case "Up":
            WindowCycle.MaximizeWindowUnderMouse(true)
    }
}

~*Left::OnArrowKeyDown("Left")
~*Right::OnArrowKeyDown("Right")
~*Up::OnArrowKeyDown("Up")
~*Down::OnArrowKeyDown("Down")

OnArrowKeyDown(dir) {
    global g_IsScriptPaused, g_ArrowHoldState
    if (g_IsScriptPaused || A_IsSuspended || A_IsPaused)
        return

    st := g_ArrowHoldState[dir]
    if (GetKeyState("Shift", "P") || GetKeyState("Ctrl", "P") || GetKeyState("Alt", "P") || GetKeyState("LWin", "P") || GetKeyState("RWin", "P") || GetKeyState("F2", "P") || GetKeyState("``", "P")) {
        st.held      := false
        st.downTick  := 0
        st.comboUsed := false
        return
    }

    if (!st.held) {
        st.held      := true
        st.downTick  := A_TickCount
        st.comboUsed := GetKeyState("LButton", "P") ? true : false
    }
}

~*Left Up:: {
    global g_ArrowHoldState, g_ArrowPostMoveSuppressUntil
    st := g_ArrowHoldState["Left"]
    st.held := false, st.downTick := 0, st.comboUsed := false
    g_ArrowPostMoveSuppressUntil := 0
}

~*Right Up:: {
    global g_ArrowHoldState, g_ArrowPostMoveSuppressUntil
    st := g_ArrowHoldState["Right"]
    st.held := false, st.downTick := 0, st.comboUsed := false
    g_ArrowPostMoveSuppressUntil := 0
}

~*Up Up:: {
    global g_ArrowHoldState, g_ArrowPostMoveSuppressUntil
    st := g_ArrowHoldState["Up"]
    st.held := false, st.downTick := 0, st.comboUsed := false
    g_ArrowPostMoveSuppressUntil := 0
}

~*Down Up:: {
    global g_ArrowHoldState, g_ArrowPostMoveSuppressUntil
    st := g_ArrowHoldState["Down"]
    st.held := false, st.downTick := 0, st.comboUsed := false
    g_ArrowPostMoveSuppressUntil := 0
}
````

---

### 47. `Z-Modules\WindowTileManager\WtmAutoTile.ahk`

* **文件名**：`WtmAutoTile.ahk`
* **相对路径**：`Z-Modules\WindowTileManager\WtmAutoTile.ahk`
* **绝对路径**：`C:\Users\raymond\Desktop\Hotkey-R\Z-Modules\WindowTileManager\WtmAutoTile.ahk`
* **文件类型**：AutoHotkey 脚本 (`.ahk`)
* **代码行数**：743 行

````autohotkey
#Requires AutoHotkey v2.0
; ==============================================================================
; 文件: Z-Modules\WindowTileManager\WtmAutoTile.ahk
; 说明: ShellHook 监听、Explorer 重启重注册、非阻塞重试队列、免检名单漏网巡检、
;       新窗口智能槽位吸附与多阶段防回弹居中校正引擎
; ==============================================================================

class WtmAutoTile {
    static SCAN_INTERVAL_MS  := 2000  ; 兜底扫描周期拉长至 2 秒，主力由 ShellHook 即时触发
    static UNREADY_IGNORE_MS := 4000  ; 非永久忽略但持续不合格的可见窗口，观察 4 秒后加入免检名单
    static rejectedSince     := Map() ; hwnd -> 首次判定为 pending 的 tick

    static InitShellHook() {
        ; 预设所有物理显示器的默认分屏状态为 4 槽位
        Loop MonitorGetCount() {
            WtmState.lastSplitModes[A_Index] := WtmState.DEFAULT_SPLIT_MODE
        }

        ; 启动/重载时快照所有现存顶层窗口，防止重载后误重排旧窗口
        this.SnapshotExistingWindows()

        DllCall("User32\RegisterShellHookWindow", "Ptr", A_ScriptHwnd)
        if (!WtmState.shellHookMsgId) {
            WtmState.shellHookMsgId := DllCall("User32\RegisterWindowMessage", "Str", "SHELLHOOK", "UInt")
            OnMessage(WtmState.shellHookMsgId, (wParam, lParam, *) => WtmAutoTile.OnShellHook(wParam, lParam))
        }

        ; 监听 Explorer 重启 (TaskbarCreated)，自动重新注册 ShellHook
        if (!WtmState.taskbarCreatedId) {
            WtmState.taskbarCreatedId := DllCall("User32\RegisterWindowMessage", "Str", "TaskbarCreated", "UInt")
            OnMessage(WtmState.taskbarCreatedId, (*) => WtmAutoTile.OnTaskbarCreated())
        }

        ; 高频巡检：监听置顶窗口尺寸是否被手动拖拽改变
        SetTimer(() => WtmPinManager.TrackPinnedWindows(), 180)
        ; 低频兜底巡检：捕获 Win11 资源管理器 / Electron 等绕过 ShellHook 或异步去遮罩的新窗口
        SetTimer(() => WtmAutoTile.ScanUnseenNewWindows(), this.SCAN_INTERVAL_MS)
    }

    static OnTaskbarCreated() {
        try DllCall("User32\RegisterShellHookWindow", "Ptr", A_ScriptHwnd)
    }

    static SnapshotExistingWindows() {
        for hwnd in WinGetList() {
            if (!hwnd || !DllCall("User32\IsWindow", "Ptr", hwnd))
                continue
            if (!DllCall("User32\IsWindowVisible", "Ptr", hwnd))
                continue
            cloaked := 0
            DllCall("dwmapi\DwmGetWindowAttribute", "Ptr", hwnd, "UInt", 14, "UInt*", &cloaked, "UInt", 4)
            ; 登记当前可见窗口与其它虚拟桌面上的已存在窗口 (DWM_CLOAKED_SHELL = 2)
            if (cloaked == 0 || cloaked == 2) {
                WtmState.knownHwnds[hwnd] := true
            }
        }
    }

    static PruneRejectedSince() {
        if (this.rejectedSince.Count == 0)
            return
        dead := []
        for h, _ in this.rejectedSince {
            if (!h || WtmState.knownHwnds.Has(h) || WtmState.processedHwnds.Has(h) || !DllCall("User32\IsWindow", "Ptr", h))
                dead.Push(h)
        }
        for h in dead {
            if this.rejectedSince.Has(h)
                this.rejectedSince.Delete(h)
        }
    }

    static ScanUnseenNewWindows() {
        global g_IsScriptPaused
        if (g_IsScriptPaused || A_IsSuspended || A_IsPaused)
            return

        if (WtmState.isTaskViewActive || WinActive("ahk_class MultitaskingViewFrame"))
            return

        WtmState.PruneProcessedHwnds()
        this.PruneRejectedSince()

        now := A_TickCount
        myPID := WtmWinUtil.GetMyPID()

        for hwnd in WinGetList() {
            if (!hwnd)
                continue

            if (WtmState.processedHwnds.Has(hwnd)) {
                WtmState.knownHwnds[hwnd] := true
                if this.rejectedSince.Has(hwnd)
                    this.rejectedSince.Delete(hwnd)
                continue
            }
            if (WtmState.knownHwnds.Has(hwnd) || WtmState.pendingAutoTile.Has(hwnd))
                continue
            if (WtmState.IsAutoTileSuppressed(hwnd) || WtmState.pinnedWindows.Has(hwnd)) {
                WtmState.knownHwnds[hwnd] := true
                if this.rejectedSince.Has(hwnd)
                    this.rejectedSince.Delete(hwnd)
                continue
            }

            ; 最小化窗口暂不展开属性探测，待恢复显示后再判定
            if DllCall("User32\IsIconic", "Ptr", hwnd)
                continue

            state := WtmWinUtil.ClassifyNewWindow(hwnd, myPID)
            if (state == "ignore") {
                WtmState.knownHwnds[hwnd] := true
                if this.rejectedSince.Has(hwnd)
                    this.rejectedSince.Delete(hwnd)
                continue
            }
            if (state == "pending") {
                if !this.rejectedSince.Has(hwnd) {
                    this.rejectedSince[hwnd] := now
                } else if (now - this.rejectedSince[hwnd] >= this.UNREADY_IGNORE_MS) {
                    WtmState.knownHwnds[hwnd] := true
                    this.rejectedSince.Delete(hwnd)
                }
                continue
            }
            if (state != "valid")
                continue

            if this.rejectedSince.Has(hwnd)
                this.rejectedSince.Delete(hwnd)

            ; 若当前屏幕本就是全屏(1)模式且新窗口已自行最大化，直接登记跳过
            if DllCall("User32\IsZoomed", "Ptr", hwnd) {
                curMon := WtmWinUtil.GetWindowMonitor(hwnd)
                curMode := WtmState.lastSplitModes.Has(curMon) ? WtmState.lastSplitModes[curMon] : WtmState.DEFAULT_SPLIT_MODE
                if (curMode == 1) {
                    WtmState.knownHwnds[hwnd] := true
                    continue
                }
            }

            this.ScheduleAutoTile(hwnd, 20)
        }
    }

    static NotifyTaskView() {
        WtmState.isTaskViewActive := true
        WtmState.taskViewTime := A_TickCount

        actHwnd := WinActive("A")
        if (actHwnd && WinExist("ahk_id " . actHwnd)) {
            WtmState.lastActiveHwndBeforeTaskView := actHwnd
            curMon := WtmWinUtil.GetWindowMonitor(actHwnd)
            WtmState.lastActiveSlotBeforeTaskView := WtmGeometry.GetWindowSlotIndex(actHwnd, curMon)
        }

        WtmState.slotTopWinBeforeTaskView := Map()
        Loop MonitorGetCount() {
            mon := A_Index
            candidates := WtmWinUtil.GetCandidateWindows(mon)
            for h in candidates {
                if (WtmState.pinnedWindows.Has(h))
                    continue
                minMax := 0
                try minMax := WinGetMinMax("ahk_id " . h)
                catch
                    continue
                if (minMax != 0)
                    continue
                sIdx := WtmGeometry.GetWindowSlotIndex(h, mon)
                if (sIdx == 0)
                    continue
                key := mon . "_" . sIdx
                if !WtmState.slotTopWinBeforeTaskView.Has(key) {
                    WtmState.slotTopWinBeforeTaskView[key] := h
                }
            }
        }
    }

    static OnShellHook(wParam, lParam) {
        global g_IsScriptPaused
        if (g_IsScriptPaused || A_IsSuspended || A_IsPaused)
            return

        if (!lParam)
            return

        if (wParam == 1) {
            ; 1 = HSHELL_WINDOWCREATED (新窗口创建自适应，进入非阻塞重试队列)
            this.ScheduleAutoTile(lParam, 40)
        } else if (wParam == 2) {
            ; 2 = HSHELL_WINDOWDESTROYED (清理缓存，防止 HWND 复用造成误判)
            if this.rejectedSince.Has(lParam)
                this.rejectedSince.Delete(lParam)
            WtmState.OnWindowDestroyed(lParam)
        } else if (wParam == 4 || wParam == 32772) {
            ; 4 = HSHELL_WINDOWACTIVATED, 32772 = HSHELL_RUDEAPPACTIVATED
            cls := ""
            try cls := WinGetClass("ahk_id " . lParam)
            if (cls == "MultitaskingViewFrame" || cls == "XamlExplorerHostIslandWindow" || InStr(cls, "TaskView")) {
                this.NotifyTaskView()
                return
            }

            ; 兜底漏发 HSHELL_WINDOWCREATED 的新窗口 (如 Win11 标签页资源管理器 / 复用进程应用)
            if (!WtmState.knownHwnds.Has(lParam)
             && !WtmState.processedHwnds.Has(lParam)
             && !WtmState.pendingAutoTile.Has(lParam)
             && !WtmState.IsAutoTileSuppressed(lParam)) {
                this.ScheduleAutoTile(lParam, 35)
                return
            }

            SetTimer(() => WtmAutoTile.HandleWindowActivated(lParam), -50)
        }
    }

    ; --- 焦点切换监听：保护置顶槽位不被侵入，并支持 Win+Tab 激活底层窗口弹跳 ---
    static HandleWindowActivated(hwnd) {
        if (!hwnd || !WinExist("ahk_id " . hwnd))
            return

        WtmState.CleanPinnedWindows()
        if (WtmState.pinnedWindows.Has(hwnd))
            return

        if !WtmWinUtil.IsValidWindowForEvacuate(hwnd)
            return

        if (WtmState.IsAutoTileSuppressed(hwnd))
            return

        minMax := 0
        try minMax := WinGetMinMax("ahk_id " . hwnd)
        catch
            return

        ; 激活窗口处于最大化状态时直接退出
        if (minMax == 1)
            return

        ; 唤醒最小化窗口
        if (minMax == -1) {
            try WinRestore("ahk_id " . hwnd)
            Loop 12 {
                Sleep(25)
                try minMax := WinGetMinMax("ahk_id " . hwnd)
                if (minMax != -1)
                    break
            }
        }

        if (minMax == 1)
            return

        curMon := WtmWinUtil.GetWindowMonitor(hwnd)
        wL := 0, wT := 0, wR := 0, wB := 0
        if !MonitorGetWorkArea(curMon, &wL, &wT, &wR, &wB)
            return

        workW := wR - wL
        workH := wB - wT
        isVertical := (workW < workH)
        splitCount := WtmState.lastSplitModes.Has(curMon) ? WtmState.lastSplitModes[curMon] : WtmState.DEFAULT_SPLIT_MODE
        slots := WtmGeometry.CalculateSlots(splitCount, wL, wT, workW, workH, isVertical)
        if (slots.Length <= 1)
            return

        curSlotIdx := WtmGeometry.GetWindowSlotIndex(hwnd, curMon)
        if (curSlotIdx == 0)
            return

        pinnedSlotMap := WtmPinManager.GetPinnedSlotMap(curMon)

        isFromWinTab := (WtmState.isTaskViewActive || (WtmState.taskViewTime > 0 && (A_TickCount - WtmState.taskViewTime < 15000)))
        WtmState.isTaskViewActive := false
        WtmState.taskViewTime := 0

        slotKey := curMon . "_" . curSlotIdx
        wasCoveredBeforeTaskView := false
        if WtmState.slotTopWinBeforeTaskView.Has(slotKey) {
            topHwndBefore := WtmState.slotTopWinBeforeTaskView[slotKey]
            if (topHwndBefore != hwnd && WinExist("ahk_id " . topHwndBefore)) {
                wasCoveredBeforeTaskView := true
            }
        }

        ; 核心防护 1：落在已被置顶窗口占用的槽位内时，立即迁往非置顶空闲/最久未使用槽位
        if (pinnedSlotMap.Has(curSlotIdx)) {
            bestTargetSlotIdx := WtmGeometry.PickBestNonPinnedSlot(curMon, slots, curSlotIdx, hwnd)
            if (bestTargetSlotIdx > 0) {
                WtmState.CancelEnforceForHwnd(hwnd)
                WtmWinUtil.ApplySlotToWindow(hwnd, slots[bestTargetSlotIdx])
                try WinSetAlwaysOnTop(0, "ahk_id " . hwnd)
                WtmWinUtil.BringToTop(hwnd)
                WtmState.slotLastActiveTime[curMon . "_" . bestTargetSlotIdx] := A_TickCount
            }
            return
        }

        ; 核心防护 2：Win+Tab 激活普通槽位中被覆盖窗口时，弹跳至其他非置顶槽位
        isInRecentSlot := (curSlotIdx == WtmState.lastActiveSlotBeforeTaskView)
        if (isFromWinTab && wasCoveredBeforeTaskView && isInRecentSlot) {
            bestTargetSlotIdx := WtmGeometry.PickBestNonPinnedSlot(curMon, slots, curSlotIdx, hwnd)
            if (bestTargetSlotIdx > 0) {
                WtmState.CancelEnforceForHwnd(hwnd)
                WtmWinUtil.ApplySlotToWindow(hwnd, slots[bestTargetSlotIdx])
                try WinSetAlwaysOnTop(0, "ahk_id " . hwnd)
                WtmWinUtil.BringToTop(hwnd)
                WtmState.slotLastActiveTime[curMon . "_" . bestTargetSlotIdx] := A_TickCount
                return
            }
        }

        WtmState.slotLastActiveTime[curMon . "_" . curSlotIdx] := A_TickCount
    }

    static HandleAutoTile(hwnd) {
        this.ScheduleAutoTile(hwnd, 0)
    }

    ; --- 非阻塞延迟重试调度器：防止因短暂 cloaked/无标题/尺寸未提交而漏吸附 ---
    static ScheduleAutoTile(hwnd, delayMs := 40) {
        global g_IsScriptPaused
        if (!hwnd || g_IsScriptPaused || A_IsSuspended || A_IsPaused)
            return

        if !DllCall("User32\IsWindow", "Ptr", hwnd)
            return

        if (WtmState.IsAutoTileSuppressed(hwnd)) {
            WtmState.knownHwnds[hwnd] := true
            return
        }

        if (WtmState.processedHwnds.Has(hwnd) || WtmState.pinnedWindows.Has(hwnd)) {
            WtmState.knownHwnds[hwnd] := true
            return
        }

        if (WtmState.pendingAutoTile.Has(hwnd))
            return

        timerFn := () => WtmAutoTile.TryAutoTileStep(hwnd)
        WtmState.pendingAutoTile[hwnd] := {
            startTick: A_TickCount,
            attempts: 0,
            timerFn: timerFn
        }

        if (delayMs <= 0) {
            this.TryAutoTileStep(hwnd)
        } else {
            SetTimer(timerFn, -delayMs)
        }
    }

    static TryAutoTileStep(hwnd) {
        global g_IsScriptPaused
        if (!hwnd || g_IsScriptPaused || A_IsSuspended || A_IsPaused) {
            WtmState.CancelPendingAutoTile(hwnd)
            return
        }

        if (!DllCall("User32\IsWindow", "Ptr", hwnd)) {
            if this.rejectedSince.Has(hwnd)
                this.rejectedSince.Delete(hwnd)
            WtmState.CancelPendingAutoTile(hwnd)
            return
        }

        if (WtmState.IsAutoTileSuppressed(hwnd) || WtmState.processedHwnds.Has(hwnd) || WtmState.pinnedWindows.Has(hwnd)) {
            WtmState.knownHwnds[hwnd] := true
            if this.rejectedSince.Has(hwnd)
                this.rejectedSince.Delete(hwnd)
            WtmState.CancelPendingAutoTile(hwnd)
            return
        }

        if (!WtmState.pendingAutoTile.Has(hwnd))
            return

        info := WtmState.pendingAutoTile[hwnd]
        info.attempts++
        elapsed := A_TickCount - info.startTick

        state := WtmWinUtil.ClassifyNewWindow(hwnd)
        if (state == "dead") {
            if this.rejectedSince.Has(hwnd)
                this.rejectedSince.Delete(hwnd)
            WtmState.CancelPendingAutoTile(hwnd)
            return
        }

        ; 永久忽略的系统类或截图工具直接中止并登记免检名单，避免无效轮询
        if (state == "ignore") {
            WtmState.knownHwnds[hwnd] := true
            if this.rejectedSince.Has(hwnd)
                this.rejectedSince.Delete(hwnd)
            WtmState.CancelPendingAutoTile(hwnd)
            return
        }

        ready := false
        if (state == "valid") {
            w := 0, h := 0
            try WinGetPos(,, &w, &h, "ahk_id " . hwnd)
            if (w > 120 && h > 120) {
                ready := true
            }
        }

        if (!ready) {
            if (elapsed >= WtmState.AUTO_TILE_MAX_WAIT_MS) {
                ; 若窗口已可见且无遮罩但超时仍未通过校验（如小型浮窗/不可缩放框），标记已见避免反复入队
                if (state == "pending" || state == "valid") {
                    WtmState.knownHwnds[hwnd] := true
                    if this.rejectedSince.Has(hwnd)
                        this.rejectedSince.Delete(hwnd)
                }
                WtmState.CancelPendingAutoTile(hwnd)
                return
            }
            SetTimer(info.timerFn, -WtmState.AUTO_TILE_RETRY_MS)
            return
        }

        if this.rejectedSince.Has(hwnd)
            this.rejectedSince.Delete(hwnd)
        WtmState.CancelPendingAutoTile(hwnd)
        this.ExecuteAutoTile(hwnd)
    }

    ; --- 新窗口智能吸附分屏核心执行 ---
    static ExecuteAutoTile(hwnd) {
        if (!hwnd || !DllCall("User32\IsWindow", "Ptr", hwnd))
            return

        WtmPinManager.SyncPinnedWindowsState()

        if (WtmState.IsAutoTileSuppressed(hwnd) || WtmState.processedHwnds.Has(hwnd) || WtmState.pinnedWindows.Has(hwnd))
            return

        if (!WtmWinUtil.IsValidNewWindow(hwnd))
            return

        now := A_TickCount
        WtmState.processedHwnds[hwnd] := now
        WtmState.knownHwnds[hwnd] := true
        WtmState.PruneProcessedHwnds(15000)

        targetMon := WtmWinUtil.GetCurrentMouseMonitor()
        wL := 0, wT := 0, wR := 0, wB := 0
        if !MonitorGetWorkArea(targetMon, &wL, &wT, &wR, &wB)
            return

        workW := wR - wL
        workH := wB - wT

        visibleWins := []
        dominantMode := WtmGeometry.DetectDominantMode(targetMon, hwnd, &visibleWins)
        WtmState.lastSplitModes[targetMon] := dominantMode

        if (dominantMode == 1) {
            minMax := 0
            try minMax := WinGetMinMax("ahk_id " . hwnd)
            fullSlot := { x: wL, y: wT, w: workW, h: workH }
            seq := WtmState.NextAutoTileSeq(hwnd)
            tiledTick := A_TickCount

            if (minMax == -1 || (minMax == 1 && WtmWinUtil.GetWindowMonitor(hwnd) != targetMon)) {
                WtmWinUtil.EnsureNormal(hwnd, 25)
                minMax := 0
            }

            if (minMax != 1) {
                ; 先贴合目标显示器完整工作区（不再缩成居中 1/2x1/2），再最大化并附带 SW_MAXIMIZE 兜底
                WtmWinUtil.ApplySlotToWindow(hwnd, fullSlot)
                WtmWinUtil.EnsureMaximized(hwnd, 25)
            }

            WtmWinUtil.BringToTop(hwnd)
            this.ScheduleEnforceSequence(hwnd, fullSlot, 1, seq, tiledTick)
            return
        }

        slots := WtmGeometry.CalculateSlots(dominantMode, wL, wT, workW, workH, (workW < workH))
        slotCount := slots.Length
        if (slotCount == 0)
            return

        pinnedOccupiedSlots := WtmPinManager.GetPinnedSlotMap(targetMon)
        isOverlappingMode := (dominantMode == 5 || dominantMode == 6)

        slotTopRank := Map()
        occupiedMap := Map()

        for zIdx, exHwnd in visibleWins {
            if (WtmState.pinnedWindows.Has(exHwnd))
                continue

            try {
                bestSlot := WtmGeometry.GetWindowSlotIndex(exHwnd, targetMon, dominantMode)
                if (bestSlot == 0)
                    continue

                ex := 0, ey := 0, ew := 0, eh := 0
                WinGetPos(&ex, &ey, &ew, &eh, "ahk_id " . exHwnd)
                tSlot := slots[bestSlot]

                if (isOverlappingMode) {
                    sMidX := tSlot.x + (tSlot.w // 2)
                    sMidY := tSlot.y + (tSlot.h // 2)
                    wMidX := ex + (ew // 2)
                    wMidY := ey + (eh // 2)
                    if (Abs(wMidX - sMidX) > 75 || Abs(wMidY - sMidY) > 75) {
                        if (ew < tSlot.w * 0.65 || eh < tSlot.h * 0.65)
                            continue
                    }
                } else {
                    if (ew < tSlot.w * 0.70 || eh < tSlot.h * 0.70)
                        continue
                }

                occupiedMap[bestSlot] := true
                if !slotTopRank.Has(bestSlot) {
                    slotTopRank[bestSlot] := zIdx
                }

                sKey := targetMon . "_" . bestSlot
                if !WtmState.slotLastActiveTime.Has(sKey) {
                    WtmState.slotLastActiveTime[sKey] := now - (zIdx * 100)
                }
            }
        }

        chosenSlotIdx := 0

        ; 规则 1：优先承接刚释放出的旧置顶槽位
        if (WtmState.recentlyVacatedSlots.Has(targetMon)) {
            vacatedSlot := WtmState.recentlyVacatedSlots[targetMon]
            WtmState.recentlyVacatedSlots.Delete(targetMon)
            if (!pinnedOccupiedSlots.Has(vacatedSlot) && vacatedSlot <= slotCount) {
                chosenSlotIdx := vacatedSlot
            }
        }

        ; 规则 2：分配至未被占领且未置顶的空闲槽位
        if (chosenSlotIdx == 0) {
            if (dominantMode == 5) {
                Loop slotCount {
                    sIdx := slotCount - A_Index + 1
                    if (!occupiedMap.Has(sIdx) && !pinnedOccupiedSlots.Has(sIdx)) {
                        chosenSlotIdx := sIdx
                        break
                    }
                }
            } else {
                for sIdx, s in slots {
                    if (!occupiedMap.Has(sIdx) && !pinnedOccupiedSlots.Has(sIdx)) {
                        chosenSlotIdx := sIdx
                        break
                    }
                }
            }
        }

        ; 规则 3：槽位全满时 (重叠布局按最早激活顺序替换，常规布局按 Z 序 LRU 替换)
        if (chosenSlotIdx == 0) {
            if (isOverlappingMode) {
                oldestActiveTime := 0x7FFFFFFFFFFFFFFF
                oldestZRank := -1
                for sIdx, s in slots {
                    if pinnedOccupiedSlots.Has(sIdx)
                        continue
                    sKey := targetMon . "_" . sIdx
                    actTime := WtmState.slotLastActiveTime.Has(sKey) ? WtmState.slotLastActiveTime[sKey] : 0
                    zRank := slotTopRank.Has(sIdx) ? slotTopRank[sIdx] : 999999
                    if (actTime < oldestActiveTime || (actTime == oldestActiveTime && zRank > oldestZRank)) {
                        oldestActiveTime := actTime
                        oldestZRank := zRank
                        chosenSlotIdx := sIdx
                    }
                }
            } else {
                maxRank := -1
                for sIdx, s in slots {
                    if pinnedOccupiedSlots.Has(sIdx)
                        continue
                    rank := slotTopRank.Has(sIdx) ? slotTopRank[sIdx] : 999999
                    if (rank > maxRank) {
                        maxRank := rank
                        chosenSlotIdx := sIdx
                    }
                }
            }

            if (chosenSlotIdx == 0) {
                for sIdx, s in slots {
                    if !pinnedOccupiedSlots.Has(sIdx) {
                        chosenSlotIdx := sIdx
                        break
                    }
                }
            }
        }

        if (chosenSlotIdx == 0)
            chosenSlotIdx := slotCount

        WtmWinUtil.EnsureNormal(hwnd, 25)

        targetSlot := slots[chosenSlotIdx]
        seq := WtmState.NextAutoTileSeq(hwnd)
        tiledTick := A_TickCount

        WtmWinUtil.ApplySlotToWindow(hwnd, targetSlot)
        WtmWinUtil.BringToTop(hwnd)
        WtmState.slotLastActiveTime[targetMon . "_" . chosenSlotIdx] := A_TickCount

        ; 多阶段回弹校正：防止应用在启动后异步恢复居中默认位置/尺寸
        this.ScheduleEnforceSequence(hwnd, targetSlot, dominantMode, seq, tiledTick)
    }

    static ScheduleEnforceSequence(hwnd, targetSlot, mode, seq, tiledTick) {
        timerList := []
        delays := WtmState.ENFORCE_DELAYS_MS
        total := delays.Length
        for idx, delayMs in delays {
            isFinal := (idx == total)
            fn := ((h, slotObj, m, s, tTick, fin, *) => WtmAutoTile.EnforcePosition(h, slotObj.x, slotObj.y, slotObj.w, slotObj.h, m, s, true, tTick, fin)).Bind(hwnd, targetSlot, mode, seq, tiledTick, isFinal)
            timerList.Push(fn)
            SetTimer(fn, -delayMs)
        }
        WtmState.enforceTimers[hwnd] := timerList
    }

    ; --- 多阶段回弹校正 (带序列令牌验证与左键拖拽让步) ---
    static EnforcePosition(hwnd, expX, expY, expW, expH, mode, seq := 0, isSlotCoords := true, tiledTick := 0, isFinal := true) {
        if (isFinal && WtmState.enforceTimers.Has(hwnd)) {
            if (seq == 0 || (WtmState.autoTileSeq.Has(hwnd) && WtmState.autoTileSeq[hwnd] == seq))
                WtmState.enforceTimers.Delete(hwnd)
        }

        if (!hwnd || !DllCall("User32\IsWindow", "Ptr", hwnd)) {
            WtmState.CancelEnforceForHwnd(hwnd)
            return
        }

        ; 过期校验令牌直接丢弃，不干扰后续手动操作
        if (seq > 0 && (!WtmState.autoTileSeq.Has(hwnd) || WtmState.autoTileSeq[hwnd] != seq))
            return

        if (WtmState.IsAutoTileSuppressed(hwnd) || WtmState.pinnedWindows.Has(hwnd)) {
            WtmState.CancelEnforceForHwnd(hwnd)
            return
        }

        ; 用户正在按住左键拖拽/缩放该窗口时，立刻放弃后续自动回拉
        if (GetKeyState("LButton", "P")) {
            actHwnd := WinActive("A")
            hoverRoot := 0
            MouseGetPos(,, &mRaw)
            if (mRaw) {
                hoverRoot := DllCall("User32\GetAncestor", "Ptr", mRaw, "UInt", 2, "Ptr")
                if (!hoverRoot)
                    hoverRoot := mRaw
            }
            if (actHwnd == hwnd || hoverRoot == hwnd) {
                WtmState.CancelEnforceForHwnd(hwnd)
                return
            }
        }

        minMax := 0
        try minMax := WinGetMinMax("ahk_id " . hwnd)
        catch
            return

        if (minMax == -1) {
            WtmState.CancelEnforceForHwnd(hwnd)
            return
        }

        if (mode == 1) {
            needFix := (minMax != 1)
            if (!needFix && expW > 0 && expH > 0) {
                ptX := expX + (expW // 2)
                ptY := expY + (expH // 2)
                pt := ((ptY & 0xFFFFFFFF) << 32) | (ptX & 0xFFFFFFFF)
                expMonH := DllCall("User32\MonitorFromPoint", "Int64", pt, "UInt", 2, "Ptr")
                curMonH := DllCall("User32\MonitorFromWindow", "Ptr", hwnd, "UInt", 2, "Ptr")
                if (expMonH && curMonH && expMonH != curMonH)
                    needFix := true
            }

            if (needFix) {
                if (minMax == 1)
                    WtmWinUtil.EnsureNormal(hwnd, 20)
                if (expW > 0 && expH > 0)
                    WtmWinUtil.ApplySlotToWindow(hwnd, { x: expX, y: expY, w: expW, h: expH })
                WtmWinUtil.EnsureMaximized(hwnd, 20)
            }
            return
        }

        ; 分屏模式下若应用在刚创建 1.8 秒内自行最大化，恢复正常态并重新贴合槽位
        if (minMax == 1) {
            if (tiledTick > 0 && (A_TickCount - tiledTick) <= 1800) {
                if !WtmWinUtil.EnsureNormal(hwnd, 20)
                    return
            } else {
                WtmState.CancelEnforceForHwnd(hwnd)
                return
            }
        }

        if (isSlotCoords) {
            comp := WtmWinUtil.GetDwmFrameCompensation(hwnd)
            targetX := expX - comp.left
            targetY := expY - comp.top
            targetW := expW + comp.left + comp.right
            targetH := expH + comp.top + comp.bottom
        } else {
            targetX := expX
            targetY := expY
            targetW := expW
            targetH := expH
        }

        tol := WtmState.ENFORCE_TOLERANCE_PX
        try {
            cx := 0, cy := 0, cw := 0, ch := 0
            WinGetPos(&cx, &cy, &cw, &ch, "ahk_id " . hwnd)
            if (cx <= -10000 || cy <= -10000)
                return
            if (Abs(cx - targetX) > tol || Abs(cy - targetY) > tol || Abs(cw - targetW) > tol || Abs(ch - targetH) > tol) {
                WinMove(targetX, targetY, targetW, targetH, "ahk_id " . hwnd)
            }
        }
    }
}
````

---

### 48. `Z-Modules\WindowTileManager\WtmGeometry.ahk`

* **文件名**：`WtmGeometry.ahk`
* **相对路径**：`Z-Modules\WindowTileManager\WtmGeometry.ahk`
* **绝对路径**：`C:\Users\raymond\Desktop\Hotkey-R\Z-Modules\WindowTileManager\WtmGeometry.ahk`
* **文件类型**：AutoHotkey 脚本 (`.ahk`)
* **代码行数**：510 行

````autohotkey
#Requires AutoHotkey v2.0
; ==============================================================================
; 文件: Z-Modules\WindowTileManager\WtmGeometry.ahk
; 说明: 槽位网格计算、归槽判定、居中叠加识别、主分屏模式投票与非置顶最优槽位选择
; ==============================================================================

class WtmGeometry {
    static CalculateSlots(splitCount, left, top, width, height, isVertical) {
        slots := []
        gap := WtmState.NORMAL_GAP

        switch splitCount {
            case 2:
                if (!isVertical) {
                    availW := width - gap
                    w1 := availW // 2
                    w2 := availW - w1
                    slots.Push({ x: left,            y: top, w: w1, h: height })
                    slots.Push({ x: left + w1 + gap, y: top, w: w2, h: height })
                } else {
                    availH := height - gap
                    h1 := availH // 2
                    h2 := availH - h1
                    slots.Push({ x: left, y: top,            w: width, h: h1 })
                    slots.Push({ x: left, y: top + h1 + gap, w: width, h: h2 })
                }

            case 3:
                if (!isVertical) {
                    availW := width - (gap * 2)
                    w0 := availW // 3
                    w3 := availW - (w0 * 2)
                    slots.Push({ x: left,               y: top, w: w0, h: height })
                    slots.Push({ x: left + w0 + gap,    y: top, w: w0, h: height })
                    slots.Push({ x: left + (w0+gap)*2,  y: top, w: w3, h: height })
                } else {
                    availH := height - (gap * 2)
                    h0 := availH // 3
                    h3 := availH - (h0 * 2)
                    slots.Push({ x: left, y: top,               w: width, h: h0 })
                    slots.Push({ x: left, y: top + h0 + gap,    w: width, h: h0 })
                    slots.Push({ x: left, y: top + (h0+gap)*2,  w: width, h: h3 })
                }

            case 4:
                availW := width - gap
                w1 := availW // 2
                w2 := availW - w1

                availH := height - gap
                h1 := availH // 2
                h2 := availH - h1

                slots.Push({ x: left,            y: top,            w: w1, h: h1 })  ; 1: 左上
                slots.Push({ x: left,            y: top + h1 + gap, w: w1, h: h2 })  ; 2: 左下
                slots.Push({ x: left + w1 + gap, y: top,            w: w2, h: h1 })  ; 3: 右上
                slots.Push({ x: left + w1 + gap, y: top + h1 + gap, w: w2, h: h2 })  ; 4: 右下

            case 5:
                sideGap := IsSet(CFG_Stack5SideGap) ? CFG_Stack5SideGap : 15
                slotW := width / 3
                winW := Round(slotW - 2 * sideGap)
                step := (width - winW) / 4
                Loop 5 {
                    pos := A_Index - 1
                    slots.Push({ x: left + Round(step * pos), y: top, w: winW, h: height })
                }

            case 6:
                if (!isVertical) {
                    lrGap := WtmState.SPLIT6_CENTER_GAP
                    availW := width - lrGap
                    w1 := availW // 2
                    w2 := availW - w1
                    wMid := w1

                    xLeft  := left
                    xMid   := left + ((width - wMid) // 2)
                    xRight := left + w1 + lrGap

                    availH := height - gap
                    h1 := availH // 2
                    h2 := availH - h1
                    y2 := top + h1 + gap

                    slots.Push({ x: xLeft,  y: top, w: w1,   h: h1 })  ; 1: 左上 (1/4屏面积)
                    slots.Push({ x: xLeft,  y: y2,  w: w1,   h: h2 })  ; 2: 左下 (1/4屏面积)
                    slots.Push({ x: xMid,   y: top, w: wMid, h: h1 })  ; 3: 中上 (1/4屏面积, 居中叠加)
                    slots.Push({ x: xMid,   y: y2,  w: wMid, h: h2 })  ; 4: 中下 (1/4屏面积, 居中叠加)
                    slots.Push({ x: xRight, y: top, w: w2,   h: h1 })  ; 5: 右上 (1/4屏面积)
                    slots.Push({ x: xRight, y: y2,  w: w2,   h: h2 })  ; 6: 右下 (1/4屏面积)
                } else {
                    availW := width - gap
                    w1 := availW // 2
                    w2 := availW - w1
                    x2 := left + w1 + gap

                    availH := height - gap
                    h1 := availH // 2
                    h2 := availH - h1
                    hMid := h1

                    yTop := top
                    yMid := top + ((height - hMid) // 2)
                    yBot := top + h1 + gap

                    slots.Push({ x: left, y: yTop, w: w1, h: h1 })    ; 1: 左上
                    slots.Push({ x: x2,   y: yTop, w: w2, h: h1 })    ; 2: 右上
                    slots.Push({ x: left, y: yMid, w: w1, h: hMid })  ; 3: 左中
                    slots.Push({ x: x2,   y: yMid, w: w2, h: hMid })  ; 4: 右中
                    slots.Push({ x: left, y: yBot, w: w1, h: h2 })    ; 5: 左下
                    slots.Push({ x: x2,   y: yBot, w: w2, h: h2 })    ; 6: 右下
                }
        }
        return slots
    }

    static GetActiveMonitorSlots(mon) {
        if (WtmState.HasOwnProp("monitorSlots") && IsObject(WtmState.monitorSlots) && WtmState.monitorSlots.Has(mon)) {
            cached := WtmState.monitorSlots[mon]
            if (IsObject(cached) && cached.Length >= 2)
                return cached
        }

        wL := 0, wT := 0, wR := 0, wB := 0
        if !MonitorGetWorkArea(mon, &wL, &wT, &wR, &wB)
            return []

        workW := wR - wL
        workH := wB - wT
        isVertical := (workW < workH)

        splitCount := WtmState.lastSplitModes.Has(mon) ? WtmState.lastSplitModes[mon] : 0
        if (splitCount < 2) {
            visibleWins := []
            splitCount := this.DetectDominantMode(mon, 0, &visibleWins)
        }
        if (splitCount >= 2) {
            return this.CalculateSlots(splitCount, wL, wT, workW, workH, isVertical)
        }
        return []
    }

    static BuildSlotCycleOrder(slotCount, isVertical := false) {
        if (slotCount == 4)
            return [1, 3, 4, 2]       ; 2x2 网格：左上(1) -> 右上(3) -> 右下(4) -> 左下(2) (顺时针)
        if (slotCount == 6)
            return isVertical ? [1, 2, 4, 6, 5, 3] : [1, 3, 5, 6, 4, 2] ; 竖屏: 左上->右上->右中->右下->左下->左中；横屏: 左上->中上->右上->右下->中下->左下 (顺时针)

        order := []
        Loop slotCount
            order.Push(A_Index)
        return order
    }

    static GetWindowSlotIndex(hwnd, mon, overrideSplitCount := 0) {
        if !hwnd || !WinExist("ahk_id " . hwnd)
            return 0

        minMax := 0
        try minMax := WinGetMinMax("ahk_id " . hwnd)
        catch
            return 0

        ; 最大化窗口覆盖全屏，绝不属于任何子槽位
        if (minMax == 1)
            return 0

        wL := 0, wT := 0, wR := 0, wB := 0
        if !MonitorGetWorkArea(mon, &wL, &wT, &wR, &wB)
            return 0

        workW := wR - wL
        workH := wB - wT
        isVertical := (workW < workH)
        splitCount := (overrideSplitCount > 0) ? overrideSplitCount : (WtmState.lastSplitModes.Has(mon) ? WtmState.lastSplitModes[mon] : WtmState.DEFAULT_SPLIT_MODE)
        slots := this.CalculateSlots(splitCount, wL, wT, workW, workH, isVertical)
        if (slots.Length == 0)
            return 0

        wx := 0, wy := 0, ww := 0, wh := 0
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

        ; 兼容主屏左侧/上方的负坐标副屏 (仅过滤最小化幽灵坐标 -32000)
        if (ww <= 0 || wh <= 0 || wx <= -10000 || wy <= -10000)
            return 0

        midX := wx + (ww // 2)
        midY := wy + (wh // 2)

        bestSlot := 1
        minDistSq := 0x7FFFFFFFFFFFFFFF
        for idx, s in slots {
            sMidX := s.x + (s.w // 2)
            sMidY := s.y + (s.h // 2)
            d := ((midX - sMidX) ** 2) + ((midY - sMidY) ** 2)
            if (d < minDistSq) {
                minDistSq := d
                bestSlot := idx
            }
        }
        return bestSlot
    }

    static GetSlotAtPoint(ptX, ptY, slots) {
        if (slots.Length == 0)
            return 0

        bestIdx := 0
        minDistSq := 0x7FFFFFFFFFFFFFFF
        for idx, s in slots {
            if (ptX >= s.x && ptX < (s.x + s.w) && ptY >= s.y && ptY < (s.y + s.h)) {
                sMidX := s.x + (s.w // 2)
                sMidY := s.y + (s.h // 2)
                d := ((ptX - sMidX) ** 2) + ((ptY - sMidY) ** 2)
                if (d < minDistSq) {
                    minDistSq := d
                    bestIdx := idx
                }
            }
        }
        if (bestIdx > 0)
            return bestIdx

        ; 若指针恰好落在缝隙上，匹配中心最近的槽位
        bestIdx := 1
        minDistSq := 0x7FFFFFFFFFFFFFFF
        for idx, s in slots {
            sMidX := s.x + (s.w // 2)
            sMidY := s.y + (s.h // 2)
            d := ((ptX - sMidX) ** 2) + ((ptY - sMidY) ** 2)
            if (d < minDistSq) {
                minDistSq := d
                bestIdx := idx
            }
        }
        return bestIdx
    }

    ; --- 收紧 6 槽位居中叠加识别：必须匹配 1/4 屏面积比例、居中且贴合上下/左右屏边，防止居中浮窗误判 ---
    static IsQuarterWindowInMiddle(wx, wy, ww, wh, wL, wT, workW, workH, isVertical) {
        if (workW <= 0 || workH <= 0)
            return false

        ratioW := ww / workW
        ratioH := wh / workH
        if (Abs(ratioW - 0.5) > 0.06 || Abs(ratioH - 0.5) > 0.06)
            return false

        edgeTol := 24
        if (!isVertical) {
            midX := wx + (ww / 2)
            centerTolX := Max(36, workW * 0.04)
            if (Abs(midX - (wL + (workW / 2))) > centerTolX)
                return false

            nearTop := (Abs(wy - wT) <= edgeTol)
            nearBot := (Abs((wy + wh) - (wT + workH)) <= edgeTol)
            return (nearTop || nearBot)
        } else {
            midY := wy + (wh / 2)
            centerTolY := Max(36, workH * 0.04)
            if (Abs(midY - (wT + (workH / 2))) > centerTolY)
                return false

            nearLeft  := (Abs(wx - wL) <= edgeTol)
            nearRight := (Abs((wx + ww) - (wL + workW)) <= edgeTol)
            return (nearLeft || nearRight)
        }
    }

    ; --- 识别主分屏模式：仅让符合标准分屏比例或最大化的窗口参与投票，防止任意居中浮窗污染 lastSplitModes ---
    static DetectDominantMode(targetMon, newHwnd, &visibleWins) {
        visibleWins := []
        rawCandidates := WtmWinUtil.GetCandidateWindows(targetMon)

        countMap := Map(1, 0, 2, 0, 3, 0, 4, 0, 5, 0, 6, 0)
        matchedTotal := 0
        hasCenterQuarterWin := false

        wL := 0, wT := 0, wR := 0, wB := 0
        if !MonitorGetWorkArea(targetMon, &wL, &wT, &wR, &wB)
            return WtmState.DEFAULT_SPLIT_MODE

        workW := wR - wL
        workH := wB - wT
        isVertical := (workW < workH)
        stack5Gap := IsSet(CFG_Stack5SideGap) ? CFG_Stack5SideGap : 15
        stack5WinW := Round((workW / 3) - 2 * stack5Gap)

        for h in rawCandidates {
            if (h == newHwnd)
                continue

            minMax := 0
            try minMax := WinGetMinMax("ahk_id " . h)
            catch
                continue
            if (minMax != -1) {
                visibleWins.Push(h)
            }

            wx := 0, wy := 0, ww := 0, wh := 0, isMax := false
            if !WtmWinUtil.GetWindowNormalRect(h, &ww, &wh, &isMax, &wx, &wy)
                continue

            if (isMax) {
                countMap[1]++
                matchedTotal++
                continue
            }

            ; 仅当窗口贴合上下/左右屏边且水平/垂直居中时才判定为 6 槽位居中叠加
            if (minMax == 0 && this.IsQuarterWindowInMiddle(wx, wy, ww, wh, wL, wT, workW, workH, isVertical)) {
                hasCenterQuarterWin := true
                countMap[6]++
                matchedTotal++
                continue
            }

            ratioW := ww / workW
            ratioH := wh / workH

            if (!isVertical) {
                isStd3Col := (Abs(wx - wL) <= 25) || (Abs(wx - (wL + workW / 3)) <= 25) || (Abs(wx - (wL + 2 * workW / 3)) <= 25)
                if (ratioH >= 0.70 && Abs(ww - stack5WinW) <= 45 && (!isStd3Col || (WtmState.lastSplitModes.Has(targetMon) && WtmState.lastSplitModes[targetMon] == 5))) {
                    countMap[5]++
                    matchedTotal++
                } else if (Abs(ratioW - 0.25) <= 0.08 && Abs(ratioH - 0.5) <= 0.15) {
                    countMap[6]++
                    matchedTotal++
                } else if ((Abs(ratioW - 0.5) <= 0.12 && Abs(ratioH - 0.5) <= 0.15) || (ratioW <= 0.28 && ratioH >= 0.70)) {
                    countMap[4]++
                    matchedTotal++
                } else if (Abs(ratioW - 0.333) <= 0.08 && ratioH >= 0.70) {
                    countMap[3]++
                    matchedTotal++
                } else if (Abs(ratioW - 0.5) <= 0.12 && ratioH >= 0.70) {
                    countMap[2]++
                    matchedTotal++
                } else if (ratioW >= 0.85 && ratioH >= 0.85) {
                    countMap[1]++
                    matchedTotal++
                }
            } else {
                if (Abs(ratioH - 0.25) <= 0.08 && Abs(ratioW - 0.5) <= 0.15) {
                    countMap[6]++
                    matchedTotal++
                } else if ((Abs(ratioW - 0.5) <= 0.12 && Abs(ratioH - 0.5) <= 0.15) || (ratioH <= 0.28 && ratioW >= 0.70)) {
                    countMap[4]++
                    matchedTotal++
                } else if (Abs(ratioH - 0.333) <= 0.08 && ratioW >= 0.70) {
                    countMap[3]++
                    matchedTotal++
                } else if (Abs(ratioH - 0.5) <= 0.12 && ratioW >= 0.70) {
                    countMap[2]++
                    matchedTotal++
                } else if (ratioW >= 0.85 && ratioH >= 0.85) {
                    countMap[1]++
                    matchedTotal++
                }
            }
        }

        if (hasCenterQuarterWin)
            return 6

        if (matchedTotal == 0)
            return WtmState.lastSplitModes.Has(targetMon) ? WtmState.lastSplitModes[targetMon] : WtmState.DEFAULT_SPLIT_MODE

        bestMode := WtmState.DEFAULT_SPLIT_MODE
        maxCount := 0
        for m in [6, 5, 4, 3, 2, 1] {
            if (countMap[m] > maxCount) {
                maxCount := countMap[m]
                bestMode := m
            }
        }

        ; 6槽位按「左上-左下-中上-中下-右上-右下」填充时，前 2 个窗口尚未占据中列；
        ; 若当前屏幕已处于 6 槽位且仅存在 ≤2 个 1/4 尺寸窗口，保持 6 槽位避免被误降级为 4 槽位
        if (bestMode == 4 && countMap[4] <= 2 && matchedTotal == countMap[4]
         && WtmState.lastSplitModes.Has(targetMon) && WtmState.lastSplitModes[targetMon] == 6) {
            return 6
        }

        return (maxCount > 0) ? bestMode : (WtmState.lastSplitModes.Has(targetMon) ? WtmState.lastSplitModes[targetMon] : WtmState.DEFAULT_SPLIT_MODE)
    }

    ; --- 实时识别当前屏幕与悬停窗口所属的分屏布局模式 (1 / 2 / 3 / 4 / 5 / 6) ---
    static DetectLayoutForCycle(curMon, hoverWin, hoverMinMax) {
        if (hoverMinMax == 1)
            return 1

        wL := 0, wT := 0, wR := 0, wB := 0
        if !MonitorGetWorkArea(curMon, &wL, &wT, &wR, &wB)
            return WtmState.DEFAULT_SPLIT_MODE

        workW := wR - wL
        workH := wB - wT
        isVertical := (workW < workH)

        ; 1. 优先识别鼠标正下方窗口的实际几何分屏比例
        if (hoverWin && WinExist("ahk_id " . hoverWin) && hoverMinMax == 0) {
            hx := 0, hy := 0, hw := 0, hh := 0
            try WinGetPos(&hx, &hy, &hw, &hh, "ahk_id " . hoverWin)
            if (hw > 60 && hh > 60) {
                if this.IsQuarterWindowInMiddle(hx, hy, hw, hh, wL, wT, workW, workH, isVertical)
                    return 6

                ratioW := hw / workW
                ratioH := hh / workH

                if (!isVertical) {
                    stack5Gap := IsSet(CFG_Stack5SideGap) ? CFG_Stack5SideGap : 15
                    stack5WinW := Round((workW / 3) - 2 * stack5Gap)
                    if (ratioH >= 0.70 && Abs(hw - stack5WinW) <= 45) {
                        isStd3Col := (Abs(hx - wL) <= 25) || (Abs(hx - (wL + workW / 3)) <= 25) || (Abs(hx - (wL + 2 * workW / 3)) <= 25)
                        if (!isStd3Col || (WtmState.lastSplitModes.Has(curMon) && WtmState.lastSplitModes[curMon] == 5))
                            return 5
                    }
                    if (Abs(ratioW - 0.25) <= 0.08 && Abs(ratioH - 0.5) <= 0.15)
                        return 6
                    if (Abs(ratioW - 0.333) <= 0.08 && ratioH >= 0.70)
                        return 3
                    if (Abs(ratioW - 0.5) <= 0.12 && Abs(ratioH - 0.5) <= 0.15) {
                        visibleWins := []
                        return (this.DetectDominantMode(curMon, 0, &visibleWins) == 6) ? 6 : 4
                    }
                    if (Abs(ratioW - 0.5) <= 0.12 && ratioH >= 0.70)
                        return 2
                    if (ratioW >= 0.85 && ratioH >= 0.85)
                        return 1
                } else {
                    if (Abs(ratioH - 0.25) <= 0.08 && Abs(ratioW - 0.5) <= 0.15)
                        return 6
                    if (Abs(ratioH - 0.333) <= 0.08 && ratioW >= 0.70)
                        return 3
                    if (Abs(ratioW - 0.5) <= 0.12 && Abs(ratioH - 0.5) <= 0.15) {
                        visibleWins := []
                        return (this.DetectDominantMode(curMon, 0, &visibleWins) == 6) ? 6 : 4
                    }
                    if (Abs(ratioH - 0.5) <= 0.12 && ratioW >= 0.70)
                        return 2
                    if (ratioW >= 0.85 && ratioH >= 0.85)
                        return 1
                }
            }
        }

        ; 2. 悬停窗口尺寸非标准比例或鼠标位于空白区域时，扫描当前屏幕所有可见窗口自动判定
        visibleWins := []
        return this.DetectDominantMode(curMon, 0, &visibleWins)
    }

    ; --- 从非置顶槽位中选择最优目标槽位 (优先空槽位，其次最久未使用槽位) ---
    static PickBestNonPinnedSlot(mon, slots, excludeSlotIdx := 0, excludeHwnd := 0) {
        pinnedSlotMap := WtmPinManager.GetPinnedSlotMap(mon)
        eligibleSlots := []
        for sIdx, s in slots {
            if (sIdx == excludeSlotIdx || pinnedSlotMap.Has(sIdx))
                continue
            eligibleSlots.Push(sIdx)
        }

        if (eligibleSlots.Length == 0)
            return 0

        candidates := WtmWinUtil.GetCandidateWindows(mon)
        bestTargetSlotIdx := eligibleSlots[1]
        oldestTime := 0x7FFFFFFFFFFFFFFF

        for sIdx in eligibleSlots {
            sKey := mon . "_" . sIdx
            lastTime := WtmState.slotLastActiveTime.Has(sKey) ? WtmState.slotLastActiveTime[sKey] : 0

            hasAnyWin := false
            for h in candidates {
                if (h == excludeHwnd || WtmState.pinnedWindows.Has(h))
                    continue
                mState := 0
                try mState := WinGetMinMax("ahk_id " . h)
                if (mState == 0 && this.GetWindowSlotIndex(h, mon) == sIdx) {
                    hasAnyWin := true
                    break
                }
            }
            if (!hasAnyWin)
                lastTime := 0

            if (lastTime < oldestTime) {
                oldestTime := lastTime
                bestTargetSlotIdx := sIdx
            }
        }
        return bestTargetSlotIdx
    }
}
````

---

### 49. `Z-Modules\WindowTileManager\WtmPinManager.ahk`

* **文件名**：`WtmPinManager.ahk`
* **相对路径**：`Z-Modules\WindowTileManager\WtmPinManager.ahk`
* **绝对路径**：`C:\Users\raymond\Desktop\Hotkey-R\Z-Modules\WindowTileManager\WtmPinManager.ahk`
* **文件类型**：AutoHotkey 脚本 (`.ahk`)
* **代码行数**：433 行

````autohotkey
#Requires AutoHotkey v2.0
; ==============================================================================
; 文件: Z-Modules\WindowTileManager\WtmPinManager.ahk
; 说明: 槽位卡片式置顶、解绑、尺寸/位置拖拽巡检同步与置顶槽位底层疏散引擎
; ==============================================================================

class WtmPinManager {
    ; --- 获取指定显示器当前所有置顶窗口占用的槽位映射 (slotIdx -> pinnedHwnd) ---
    static GetPinnedSlotMap(mon) {
        WtmState.CleanPinnedWindows()
        pinnedSlotMap := Map()
        for pHwnd, pData in WtmState.pinnedWindows {
            if (pData.mon == mon) {
                pinnedSlotMap[pData.slotIdx] := pHwnd
            }
        }
        return pinnedSlotMap
    }

    ; --- 巡检定时器入口 ---
    static TrackPinnedWindows() {
        global g_IsScriptPaused
        if (g_IsScriptPaused || A_IsSuspended || A_IsPaused)
            return

        if (GetKeyState("LButton", "P") || WtmState.isTaskViewActive || WinActive("ahk_class MultitaskingViewFrame"))
            return

        this.SyncPinnedWindowsState()
    }

    ; --- 全量同步并纠正置顶窗口状态 (ExecuteAutoTile 前会强制即时调用) ---
    static SyncPinnedWindowsState() {
        if (WtmState.pinnedWindows.Count == 0)
            return

        WtmState.CleanPinnedWindows()

        for pHwnd, pData in WtmState.pinnedWindows.Clone() {
            if !WinExist("ahk_id " . pHwnd)
                continue

            if (pData.HasOwnProp("graceTime") && A_TickCount < pData.graceTime)
                continue

            minMax := 0
            try minMax := WinGetMinMax("ahk_id " . pHwnd)
            catch {
                if WtmState.pinnedWindows.Has(pHwnd)
                    WtmState.pinnedWindows.Delete(pHwnd)
                continue
            }

            if (minMax == -1)
                continue

            if (minMax == 1) {
                WtmState.recentlyVacatedSlots[pData.mon] := pData.slotIdx
                this.UnpinWindow(pHwnd, false)
                continue
            }

            try {
                wx := 0, wy := 0, ww := 0, wh := 0
                WinGetPos(&wx, &wy, &ww, &wh, "ahk_id " . pHwnd)
                ; 兼容主屏左侧/上方的负坐标副屏 (仅过滤最小化幽灵坐标 -32000)
                if (wx <= -10000 || wy <= -10000)
                    continue

                ; 1. 改变置顶窗口大小检测：偏差超过 18px 阈值，立刻解除置顶并记录释放槽位
                if (pData.HasOwnProp("w") && pData.HasOwnProp("h")) {
                    if (Abs(ww - pData.w) > 18 || Abs(wh - pData.h) > 18) {
                        WtmState.recentlyVacatedSlots[pData.mon] := pData.slotIdx
                        this.UnpinWindow(pHwnd, false)
                        continue
                    }
                }

                ; 2. 检查位置变动
                curMon := WtmWinUtil.GetWindowMonitor(pHwnd)
                wL := 0, wT := 0, wR := 0, wB := 0
                if !MonitorGetWorkArea(curMon, &wL, &wT, &wR, &wB)
                    continue

                splitCount := WtmState.lastSplitModes.Has(curMon) ? WtmState.lastSplitModes[curMon] : WtmState.DEFAULT_SPLIT_MODE
                slots := WtmGeometry.CalculateSlots(splitCount, wL, wT, wR - wL, wB - wT, (wR - wL) < (wB - wT))
                if (slots.Length == 0)
                    continue

                midX := wx + (ww // 2)
                midY := wy + (wh // 2)
                newSlotIdx := 1
                minDistSq := 0x7FFFFFFFFFFFFFFF
                for idx, s in slots {
                    sMidX := s.x + (s.w // 2)
                    sMidY := s.y + (s.h // 2)
                    d := ((midX - sMidX) ** 2) + ((midY - sMidY) ** 2)
                    if (d < minDistSq) {
                        minDistSq := d
                        newSlotIdx := idx
                    }
                }

                if (newSlotIdx != pData.slotIdx || curMon != pData.mon) {
                    WtmState.recentlyVacatedSlots[pData.mon] := pData.slotIdx

                    pData.mon := curMon
                    pData.slotIdx := newSlotIdx
                    pData.slot := slots[newSlotIdx]
                    pData.time := A_TickCount
                    pData.graceTime := A_TickCount + 800

                    tSlot := slots[newSlotIdx]
                    cardGap := WtmState.PINNED_GAP
                    cardSlot := {
                        x: tSlot.x + cardGap,
                        y: tSlot.y + cardGap,
                        w: Max(1, tSlot.w - (cardGap * 2)),
                        h: Max(1, tSlot.h - (cardGap * 2))
                    }
                    WtmWinUtil.ApplySlotToWindow(pHwnd, cardSlot)

                    actW := 0, actH := 0
                    WinGetPos(,, &actW, &actH, "ahk_id " . pHwnd)
                    pData.w := actW
                    pData.h := actH

                    this.EvacuateSlot(curMon, newSlotIdx, pHwnd)
                }
            }
        }
    }

    static TogglePinHoverWindow() {
        WtmState.CleanPinnedWindows()

        MouseGetPos(,, &rawHwnd)
        if !rawHwnd
            return

        hoverWin := DllCall("User32\GetAncestor", "Ptr", rawHwnd, "UInt", 2, "Ptr")
        if (!hoverWin || !WinExist("ahk_id " . hoverWin))
            hoverWin := rawHwnd

        if !WtmWinUtil.IsValidWindowForEvacuate(hoverWin)
            return

        WtmState.MarkManuallyManaged(hoverWin)

        if (WtmState.pinnedWindows.Has(hoverWin)) {
            this.UnpinWindow(hoverWin, true)
            return
        }

        targetMon := WtmWinUtil.GetWindowMonitor(hoverWin)
        wL := 0, wT := 0, wR := 0, wB := 0
        if !MonitorGetWorkArea(targetMon, &wL, &wT, &wR, &wB)
            return

        workW := wR - wL
        workH := wB - wT
        isVertical := (workW < workH)

        splitCount := WtmState.lastSplitModes.Has(targetMon) ? WtmState.lastSplitModes[targetMon] : 0
        if (splitCount <= 0) {
            visibleWins := []
            splitCount := WtmGeometry.DetectDominantMode(targetMon, hoverWin, &visibleWins)
            WtmState.lastSplitModes[targetMon] := splitCount
        }

        maxQuota := (splitCount >= 2) ? (splitCount - 1) : 0
        if (maxQuota <= 0)
            return

        slots := WtmGeometry.CalculateSlots(splitCount, wL, wT, workW, workH, isVertical)
        if (slots.Length == 0)
            return

        chosenSlotIdx := WtmGeometry.GetWindowSlotIndex(hoverWin, targetMon)
        if (chosenSlotIdx == 0)
            chosenSlotIdx := 1

        pinnedOnMon := []
        for h, data in WtmState.pinnedWindows {
            if (data.mon == targetMon)
                pinnedOnMon.Push({ hwnd: h, data: data })
        }

        if (pinnedOnMon.Length >= maxQuota) {
            oldestHwnd := 0
            oldestTime := 0x7FFFFFFFFFFFFFFF
            for item in pinnedOnMon {
                if (item.data.time < oldestTime) {
                    oldestTime := item.data.time
                    oldestHwnd := item.hwnd
                }
            }
            if (oldestHwnd)
                this.UnpinWindow(oldestHwnd, true)
        } else {
            for item in pinnedOnMon {
                if (item.data.slotIdx == chosenSlotIdx) {
                    this.UnpinWindow(item.hwnd, true)
                    break
                }
            }
        }

        WtmWinUtil.EnsureNormal(hoverWin, 25)

        targetSlot := slots[chosenSlotIdx]
        cardGap := WtmState.PINNED_GAP
        cardSlot := {
            x: targetSlot.x + cardGap,
            y: targetSlot.y + cardGap,
            w: Max(1, targetSlot.w - (cardGap * 2)),
            h: Max(1, targetSlot.h - (cardGap * 2))
        }

        WtmWinUtil.ApplySlotToWindow(hoverWin, cardSlot)
        try WinSetAlwaysOnTop(1, "ahk_id " . hoverWin)
        WtmWinUtil.BringToTop(hoverWin)

        Sleep(35)
        actW := cardSlot.w, actH := cardSlot.h
        try WinGetPos(,, &actW, &actH, "ahk_id " . hoverWin)

        WtmState.pinnedWindows[hoverWin] := {
            mon: targetMon,
            slotIdx: chosenSlotIdx,
            slot: targetSlot,
            time: A_TickCount,
            w: actW,
            h: actH,
            graceTime: A_TickCount + 600
        }

        WtmState.slotLastActiveTime[targetMon . "_" . chosenSlotIdx] := A_TickCount
        this.EvacuateSlot(targetMon, chosenSlotIdx, hoverWin)

        ; 延迟复检一次，防止 Electron/浏览器等异步重绘窗口在首轮疏散后残留在置顶槽位下
        SetTimer(() => WtmPinManager.EvacuateSlot(targetMon, chosenSlotIdx, hoverWin), -120)
    }

    static UnpinWindow(hwnd, restoreSlotSize := true) {
        if !WtmState.pinnedWindows.Has(hwnd)
            return

        data := WtmState.pinnedWindows[hwnd]
        WtmState.pinnedWindows.Delete(hwnd)

        if !WinExist("ahk_id " . hwnd)
            return

        WtmState.CancelEnforceForHwnd(hwnd)
        try WinSetAlwaysOnTop(0, "ahk_id " . hwnd)

        if (restoreSlotSize && data.HasOwnProp("slot")) {
            WtmWinUtil.ApplySlotToWindow(hwnd, data.slot)
        }
    }

    static EvacuateSlot(targetMon, fromSlotIdx, pinnedHwnd) {
        if (!pinnedHwnd || !WinExist("ahk_id " . pinnedHwnd) || !WtmState.pinnedWindows.Has(pinnedHwnd))
            return

        wL := 0, wT := 0, wR := 0, wB := 0
        if !MonitorGetWorkArea(targetMon, &wL, &wT, &wR, &wB)
            return

        workW := wR - wL
        workH := wB - wT
        isVertical := (workW < workH)
        splitCount := WtmState.lastSplitModes.Has(targetMon) ? WtmState.lastSplitModes[targetMon] : WtmState.DEFAULT_SPLIT_MODE
        slots := WtmGeometry.CalculateSlots(splitCount, wL, wT, workW, workH, isVertical)
        if (slots.Length == 0)
            return

        pinnedSlotMap := this.GetPinnedSlotMap(targetMon)

        freeSlotIndices := []
        for sIdx, s in slots {
            if !pinnedSlotMap.Has(sIdx)
                freeSlotIndices.Push(sIdx)
        }

        if (freeSlotIndices.Length == 0)
            return

        candidates := WtmWinUtil.GetCandidateWindows(targetMon)
        if (candidates.Length == 0)
            return

        for h in candidates {
            if (h == pinnedHwnd || WtmState.pinnedWindows.Has(h))
                continue

            ; 最大化窗口绝对不参与槽位避让挤压
            minMax := 0
            try minMax := WinGetMinMax("ahk_id " . h)
            catch
                continue
            if (minMax == 1)
                continue

            try {
                bestSlot := WtmGeometry.GetWindowSlotIndex(h, targetMon)

                if (bestSlot == fromSlotIdx) {
                    targetSlotIdx := freeSlotIndices[1]
                    minDistSq := 0x7FFFFFFFFFFFFFFF
                    oMidX := slots[fromSlotIdx].x + (slots[fromSlotIdx].w // 2)
                    oMidY := slots[fromSlotIdx].y + (slots[fromSlotIdx].h // 2)

                    for candIdx in freeSlotIndices {
                        tMidX := slots[candIdx].x + (slots[candIdx].w // 2)
                        tMidY := slots[candIdx].y + (slots[candIdx].h // 2)
                        d := ((oMidX - tMidX) ** 2) + ((oMidY - tMidY) ** 2)
                        if (d < minDistSq) {
                            minDistSq := d
                            targetSlotIdx := candIdx
                        }
                    }

                    WtmState.MarkManuallyManaged(h)

                    if (minMax == -1) {
                        WtmWinUtil.EnsureNormal(h, 20)
                    }

                    WtmWinUtil.ApplySlotToWindow(h, slots[targetSlotIdx])
                    DllCall("User32\SetWindowPos", "Ptr", h, "Ptr", 1, "Int", 0, "Int", 0, "Int", 0, "Int", 0, "UInt", 0x0013)
                }
            }
        }

        if WinExist("ahk_id " . pinnedHwnd) {
            try WinSetAlwaysOnTop(1, "ahk_id " . pinnedHwnd)
            WtmWinUtil.BringToTop(pinnedHwnd)
        }
    }

    static EvacuateUnderPinnedWindows() {
        WtmState.CleanPinnedWindows()
        curMon := WtmWinUtil.GetCurrentMouseMonitor()

        pinnedSlotMap := this.GetPinnedSlotMap(curMon)
        if (pinnedSlotMap.Count == 0) {
            WtmTileActions.CycleAllSlotsClockwise()
            return
        }

        wL := 0, wT := 0, wR := 0, wB := 0
        if !MonitorGetWorkArea(curMon, &wL, &wT, &wR, &wB)
            return

        workW := wR - wL
        workH := wB - wT
        isVertical := (workW < workH)
        splitCount := WtmState.lastSplitModes.Has(curMon) ? WtmState.lastSplitModes[curMon] : WtmState.DEFAULT_SPLIT_MODE
        slots := WtmGeometry.CalculateSlots(splitCount, wL, wT, workW, workH, isVertical)
        if (slots.Length == 0)
            return

        candidates := WtmWinUtil.GetCandidateWindows(curMon)
        if (candidates.Length == 0)
            return

        freeSlotIndices := []
        for sIdx, s in slots {
            if !pinnedSlotMap.Has(sIdx)
                freeSlotIndices.Push(sIdx)
        }

        if (freeSlotIndices.Length == 0)
            return

        evacuateList := []
        for h in candidates {
            if WtmState.pinnedWindows.Has(h)
                continue

            ; 最大化窗口绝对不参与被动避让
            minMax := 0
            try minMax := WinGetMinMax("ahk_id " . h)
            catch
                continue
            if (minMax == 1)
                continue

            try {
                bestSlot := WtmGeometry.GetWindowSlotIndex(h, curMon)
                if pinnedSlotMap.Has(bestSlot) {
                    evacuateList.Push({ hwnd: h, originSlot: bestSlot })
                }
            }
        }

        if (evacuateList.Length == 0)
            return

        for item in evacuateList {
            h := item.hwnd
            oSlot := item.originSlot

            bestTargetSlotIdx := freeSlotIndices[1]
            minDistSq := 0x7FFFFFFFFFFFFFFF
            oMidX := slots[oSlot].x + (slots[oSlot].w // 2)
            oMidY := slots[oSlot].y + (slots[oSlot].h // 2)

            for candIdx in freeSlotIndices {
                tMidX := slots[candIdx].x + (slots[candIdx].w // 2)
                tMidY := slots[candIdx].y + (slots[candIdx].h // 2)
                d := ((oMidX - tMidX) ** 2) + ((oMidY - tMidY) ** 2)
                if (d < minDistSq) {
                    minDistSq := d
                    bestTargetSlotIdx := candIdx
                }
            }

            try {
                WtmState.MarkManuallyManaged(h)

                if (WinGetMinMax("ahk_id " . h) == -1) {
                    WtmWinUtil.EnsureNormal(h, 20)
                }

                WtmWinUtil.ApplySlotToWindow(h, slots[bestTargetSlotIdx])
                DllCall("User32\SetWindowPos", "Ptr", h, "Ptr", 1, "Int", 0, "Int", 0, "Int", 0, "Int", 0, "UInt", 0x0013)
            }
        }
    }
}
````

---

### 50. `Z-Modules\WindowTileManager\WtmState.ahk`

* **文件名**：`WtmState.ahk`
* **相对路径**：`Z-Modules\WindowTileManager\WtmState.ahk`
* **绝对路径**：`C:\Users\raymond\Desktop\Hotkey-R\Z-Modules\WindowTileManager\WtmState.ahk`
* **文件类型**：AutoHotkey 脚本 (`.ahk`)
* **代码行数**：196 行

````autohotkey
#Requires AutoHotkey v2.0
; ==============================================================================
; 文件: Z-Modules\WindowTileManager\WtmState.ahk
; 说明: 全局常量、共享运行时状态、抑制控制、令牌/定时器管理与句柄安全清理
; ==============================================================================

class WtmState {
    ; --- 核心布局与调优常量 ---
    static DEFAULT_SPLIT_MODE    := 4
    static PINNED_GAP            := 12     ; 置顶卡片窗口内缩间距 (像素)
    static NORMAL_GAP            := 1      ; 普通非置顶窗口之间的物理间距 (像素)
    static SPLIT6_CENTER_GAP     := 30     ; 6槽位分屏下左右两侧窗口之间的水平间隙 (像素)
    static AUTO_TILE_MAX_WAIT_MS := 2600   ; 等待慢启动/延迟去遮罩窗口的最大时长 (ms)
    static AUTO_TILE_RETRY_MS    := 70     ; 非阻塞重试间隔 (ms)
    static ENFORCE_TOLERANCE_PX  := 12     ; 回弹校验容差 (px)
    static ENFORCE_DELAYS_MS     := [160, 420, 850, 1450] ; 多阶段回弹校正时间点 (ms)
    static SLOT_CYCLE_TIMEOUT_MS := 5000   ; 超过5秒未继续点击则重置单槽位轮换快照

    ; --- 显示器布局与置顶窗口状态 ---
    static lastSplitModes       := Map()   ; mon -> splitCount
    static processedHwnds       := Map()   ; hwnd -> tick (短期去重缓存)
    static pinnedWindows        := Map()   ; hwnd -> { mon, slotIdx, slot, time, w, h, graceTime }
    static recentlyVacatedSlots := Map()   ; mon -> slotIdx (刚释放置顶的槽位记忆)

    ; --- 防漏吸附与防居中回退状态 ---
    static knownHwnds      := Map()        ; hwnd -> true (启动快照 + 已处理/永久忽略窗口)
    static pendingAutoTile := Map()        ; hwnd -> { startTick, attempts, timerFn }
    static autoTileSeq     := Map()        ; hwnd -> 递增序列令牌 (防止过期校正覆盖手动操作)
    static enforceTimers   := Map()        ; hwnd -> Array<Func>
    static suppressMap     := Map()        ; hwnd -> expireTick
    static shellHookMsgId  := 0
    static taskbarCreatedId := 0

    ; --- Win+Tab / Task View 快照与激活时序 ---
    static isTaskViewActive             := false
    static taskViewTime                 := 0
    static lastActiveHwndBeforeTaskView := 0
    static lastActiveSlotBeforeTaskView := 0
    static slotTopWinBeforeTaskView     := Map() ; "mon_slotIdx" -> hwnd
    static slotLastActiveTime           := Map() ; "mon_slotIdx" -> tick

    ; --- 单槽位被覆盖窗口轮换状态 ---
    static slotCycleList           := []
    static slotCycleIndex          := 0
    static slotCycleLastTick       := 0
    static slotCycleKey            := ""
    static suppressAutoResizeHwnd  := 0
    static suppressAutoResizeUntil := 0

    ; --- 标记窗口为手动接管：取消待吸附/校正定时器并登记 knownHwnds ---
    static MarkManuallyManaged(hwnd) {
        if (!hwnd)
            return
        this.CancelPendingAutoTile(hwnd)
        this.CancelEnforceForHwnd(hwnd)
        this.knownHwnds[hwnd] := true
    }

    ; --- 供外部模块 (如 PWAManager / 轮换) 统一抑制指定窗口的自动吸附 ---
    static SuppressAutoTile(hwnd, durationMs := 3000) {
        if (!hwnd)
            return
        expire := A_TickCount + durationMs
        this.suppressMap[hwnd] := expire
        this.processedHwnds[hwnd] := A_TickCount
        this.knownHwnds[hwnd] := true
        this.suppressAutoResizeHwnd := hwnd
        this.suppressAutoResizeUntil := expire
        this.CancelPendingAutoTile(hwnd)
        this.CancelEnforceForHwnd(hwnd)
    }

    static IsAutoTileSuppressed(hwnd) {
        now := A_TickCount
        if (this.suppressAutoResizeHwnd == hwnd && now <= this.suppressAutoResizeUntil)
            return true
        if (this.suppressMap.Has(hwnd)) {
            if (now <= this.suppressMap[hwnd])
                return true
            this.suppressMap.Delete(hwnd)
        }
        return false
    }

    static CancelPendingAutoTile(hwnd) {
        if (this.pendingAutoTile.Has(hwnd)) {
            info := this.pendingAutoTile[hwnd]
            if (info.HasOwnProp("timerFn") && info.timerFn != "") {
                try SetTimer(info.timerFn, 0)
            }
            this.pendingAutoTile.Delete(hwnd)
        }
    }

    static CancelEnforceForHwnd(hwnd) {
        this.autoTileSeq[hwnd] := this.autoTileSeq.Has(hwnd) ? (this.autoTileSeq[hwnd] + 1) : 1
        if (this.enforceTimers.Has(hwnd)) {
            for fn in this.enforceTimers[hwnd] {
                try SetTimer(fn, 0)
            }
            this.enforceTimers.Delete(hwnd)
        }
    }

    static NextAutoTileSeq(hwnd) {
        this.CancelEnforceForHwnd(hwnd)
        return this.autoTileSeq[hwnd]
    }

    ; --- 窗口销毁时统一清除关联缓存，防止 HWND 复用造成误判 ---
    static OnWindowDestroyed(hwnd) {
        if (!hwnd)
            return
        this.CancelPendingAutoTile(hwnd)
        this.CancelEnforceForHwnd(hwnd)
        if (this.knownHwnds.Has(hwnd))
            this.knownHwnds.Delete(hwnd)
        if (this.processedHwnds.Has(hwnd))
            this.processedHwnds.Delete(hwnd)
        if (this.suppressMap.Has(hwnd))
            this.suppressMap.Delete(hwnd)
        if (this.pinnedWindows.Has(hwnd))
            this.pinnedWindows.Delete(hwnd)
    }

    ; --- 两阶段安全删除失效句柄 (避免遍历 Map 时直接 Delete) ---
    static PruneMapDeadHwnds(targetMap) {
        dead := []
        for h, _ in targetMap {
            if (!h || !DllCall("User32\IsWindow", "Ptr", h))
                dead.Push(h)
        }
        for h in dead {
            if (targetMap.Has(h))
                targetMap.Delete(h)
        }
    }

    static PruneProcessedHwnds(maxAgeMs := 15000) {
        now := A_TickCount
        expired := []
        for h, t in this.processedHwnds {
            if (!h || !DllCall("User32\IsWindow", "Ptr", h)) {
                expired.Push(h)
            } else {
                ; 同步登记外部直接写入 processedHwnds 的存活窗口，避免过期后被漏网巡检误判为新窗
                this.knownHwnds[h] := true
                if (now - t > maxAgeMs)
                    expired.Push(h)
            }
        }
        for h in expired {
            if (this.processedHwnds.Has(h))
                this.processedHwnds.Delete(h)
        }

        this.PruneMapDeadHwnds(this.knownHwnds)
        this.PruneMapDeadHwnds(this.autoTileSeq)

        expiredSup := []
        for h, expTick in this.suppressMap {
            if (!h || now > expTick || !DllCall("User32\IsWindow", "Ptr", h))
                expiredSup.Push(h)
        }
        for h in expiredSup {
            if (this.suppressMap.Has(h))
                this.suppressMap.Delete(h)
        }
    }

    static CleanPinnedWindows() {
        dead := []
        for h, _ in this.pinnedWindows {
            if !WinExist("ahk_id " . h)
                dead.Push(h)
        }
        for h in dead {
            if this.pinnedWindows.Has(h)
                this.pinnedWindows.Delete(h)
        }
    }

    ; --- 复用同一静态闭包句柄调度或取消单槽位轮换重置定时器 ---
    static SetSlotCycleResetTimer(timeoutMs) {
        static timerFn := () => WtmState.ResetSlotCycle()
        SetTimer(timerFn, timeoutMs)
    }

    static ResetSlotCycle() {
        this.SetSlotCycleResetTimer(0)
        this.slotCycleList     := []
        this.slotCycleIndex    := 0
        this.slotCycleLastTick := 0
        this.slotCycleKey      := ""
    }
}
````

---

### 51. `Z-Modules\WindowTileManager\WtmTileActions.ahk`

* **文件名**：`WtmTileActions.ahk`
* **相对路径**：`Z-Modules\WindowTileManager\WtmTileActions.ahk`
* **绝对路径**：`C:\Users\raymond\Desktop\Hotkey-R\Z-Modules\WindowTileManager\WtmTileActions.ahk`
* **文件类型**：AutoHotkey 脚本 (`.ahk`)
* **代码行数**：1044 行

````autohotkey
#Requires AutoHotkey v2.0
; ==============================================================================
; 文件: Z-Modules\WindowTileManager\WtmTileActions.ahk
; 说明: 全屏/分屏平铺、五窗重叠堆叠、定向与环形槽位移动、单槽位轮换与跨屏对调
; ==============================================================================

class WtmTileActions {
    ; ==========================================================================
    ;   【一、 按槽位顺时针(左->右) / 逆时针(右->左)移动目标窗口】
    ; ==========================================================================

    static MoveWindowSlotCounterClockwise() {
        this.MoveWindowBySlotStep(-1)
    }

    static MoveWindowSlotClockwise() {
        this.MoveWindowBySlotStep(1)
    }

    static MoveWindowBySlotStep(step := 1) {
        oldCoord := A_CoordModeMouse
        CoordMode("Mouse", "Screen")
        MouseGetPos(&mX, &mY, &rawHwnd)
        CoordMode("Mouse", oldCoord)

        targetHwnd := 0
        if (rawHwnd) {
            rootHwnd := DllCall("User32\GetAncestor", "Ptr", rawHwnd, "UInt", 2, "Ptr")
            candHwnd := (rootHwnd && WinExist("ahk_id " . rootHwnd)) ? rootHwnd : rawHwnd
            if WtmWinUtil.IsValidWindowForEvacuate(candHwnd)
                targetHwnd := candHwnd
        }

        if (!targetHwnd) {
            actHwnd := WinActive("A")
            if (actHwnd && WtmWinUtil.IsValidWindowForEvacuate(actHwnd))
                targetHwnd := actHwnd
        }

        if (!targetHwnd || !WinExist("ahk_id " . targetHwnd)) {
            SysUtils.ShowTip("ℹ 当前无可用移动窗口", 1200)
            return
        }

        mon := WtmWinUtil.GetWindowMonitor(targetHwnd)
        slots := WtmGeometry.GetActiveMonitorSlots(mon)
        slotCount := slots.Length
        if (slotCount < 2) {
            SysUtils.ShowTip("ℹ 当前屏幕至少需要 2 个分屏槽位", 1200)
            return
        }

        curSlotIdx := WtmGeometry.GetWindowSlotIndex(targetHwnd, mon)
        if (curSlotIdx < 1 || curSlotIdx > slotCount)
            curSlotIdx := 1

        wL := 0, wT := 0, wR := 0, wB := 0
        isVertical := false
        if MonitorGetWorkArea(mon, &wL, &wT, &wR, &wB)
            isVertical := ((wR - wL) < (wB - wT))
        order := WtmGeometry.BuildSlotCycleOrder(slotCount, isVertical)
        posInOrder := 1
        for idx, sIdx in order {
            if (sIdx == curSlotIdx) {
                posInOrder := idx
                break
            }
        }

        nextPos := posInOrder + (step >= 0 ? 1 : -1)
        if (nextPos > order.Length)
            nextPos := 1
        else if (nextPos < 1)
            nextPos := order.Length

        targetSlotIdx := order[nextPos]
        targetSlot := slots[targetSlotIdx]

        try {
            WtmState.MarkManuallyManaged(targetHwnd)
            WtmWinUtil.EnsureNormal(targetHwnd, 20)

            if (WtmState.pinnedWindows.Has(targetHwnd)) {
                p := WtmState.pinnedWindows[targetHwnd]
                WtmState.recentlyVacatedSlots[p.mon] := p.slotIdx
                p.mon := mon
                p.slotIdx := targetSlotIdx
                p.slot := targetSlot
                p.time := A_TickCount
                p.graceTime := A_TickCount + 800

                cardGap := WtmState.PINNED_GAP
                cardSlot := {
                    x: targetSlot.x + cardGap,
                    y: targetSlot.y + cardGap,
                    w: Max(1, targetSlot.w - (cardGap * 2)),
                    h: Max(1, targetSlot.h - (cardGap * 2))
                }
                WtmWinUtil.ApplySlotToWindow(targetHwnd, cardSlot)
                try WinSetAlwaysOnTop(1, "ahk_id " . targetHwnd)
                WtmWinUtil.BringToTop(targetHwnd)

                actW := 0, actH := 0
                try WinGetPos(,, &actW, &actH, "ahk_id " . targetHwnd)
                p.w := actW
                p.h := actH

                WtmState.slotLastActiveTime[mon . "_" . targetSlotIdx] := A_TickCount
                WtmPinManager.EvacuateSlot(mon, targetSlotIdx, targetHwnd)
            } else {
                WtmWinUtil.ApplySlotToWindow(targetHwnd, targetSlot)
                WtmState.slotLastActiveTime[mon . "_" . targetSlotIdx] := A_TickCount
                WtmWinUtil.BringToTop(targetHwnd)
            }

            arrowIcon := (step >= 0) ? "➡️ 顺时针/右移至槽位 " : "⬅️ 逆时针/左移至槽位 "
            SysUtils.ShowTip(arrowIcon . targetSlotIdx . "/" . slotCount, 1000)
        } catch {
            SysUtils.ShowTip("❌ 移动窗口槽位失败", 1200)
        }
    }

    ; ==========================================================================
    ;   【二、 方向键槽位定向移动 (支持置顶槽位平移释放与底层窗口即刻疏散)】
    ; ==========================================================================

    static MoveActiveWindow(direction) {
        actHwnd := WinActive("A")
        if (!actHwnd || !WinExist("ahk_id " . actHwnd))
            return

        myPID := ProcessExist()
        try {
            if (WinGetPID(actHwnd) == myPID)
                return
        } catch {
            return
        }

        curMon := WtmWinUtil.GetWindowMonitor(actHwnd)
        wL := 0, wT := 0, wR := 0, wB := 0
        if !MonitorGetWorkArea(curMon, &wL, &wT, &wR, &wB)
            return

        workW := wR - wL
        workH := wB - wT
        isVertical := (workW < workH)

        splitCount := WtmState.lastSplitModes.Has(curMon) ? WtmState.lastSplitModes[curMon] : WtmState.DEFAULT_SPLIT_MODE
        if (splitCount == 1)
            return

        slots := WtmGeometry.CalculateSlots(splitCount, wL, wT, workW, workH, isVertical)
        if (slots.Length == 0)
            return

        curSlotIdx := WtmGeometry.GetWindowSlotIndex(actHwnd, curMon)
        targetSlotIdx := curSlotIdx

        if (curSlotIdx == 0) {
            if (direction == "Left")
                targetSlotIdx := 1
            else if (direction == "Right")
                targetSlotIdx := (splitCount == 4 || (splitCount == 6 && !isVertical)) ? 3 : 2
            else if (direction == "Up")
                targetSlotIdx := 1
            else if (direction == "Down")
                targetSlotIdx := (splitCount == 6 && isVertical) ? 3 : (splitCount == 5) ? 5 : 2
        } else {
            switch splitCount {
                case 2:
                    if (!isVertical) {
                        if (direction == "Left")
                            targetSlotIdx := 1
                        else if (direction == "Right")
                            targetSlotIdx := 2
                    } else {
                        if (direction == "Up")
                            targetSlotIdx := 1
                        else if (direction == "Down")
                            targetSlotIdx := 2
                    }

                case 3:
                    if (!isVertical) {
                        if (direction == "Left")
                            targetSlotIdx := Max(1, curSlotIdx - 1)
                        else if (direction == "Right")
                            targetSlotIdx := Min(3, curSlotIdx + 1)
                    } else {
                        if (direction == "Up")
                            targetSlotIdx := Max(1, curSlotIdx - 1)
                        else if (direction == "Down")
                            targetSlotIdx := Min(3, curSlotIdx + 1)
                    }

                case 4:
                    ; 列优先顺序：1=左上, 2=左下, 3=右上, 4=右下
                    col := (curSlotIdx - 1) // 2
                    row := Mod(curSlotIdx - 1, 2)
                    if (direction == "Left")
                        col := Max(0, col - 1)
                    else if (direction == "Right")
                        col := Min(1, col + 1)
                    else if (direction == "Up")
                        row := Max(0, row - 1)
                    else if (direction == "Down")
                        row := Min(1, row + 1)
                    targetSlotIdx := (col * 2) + row + 1

                case 5:
                    if (direction == "Left")
                        targetSlotIdx := Max(1, curSlotIdx - 1)
                    else if (direction == "Right")
                        targetSlotIdx := Min(5, curSlotIdx + 1)

                case 6:
                    if (!isVertical) {
                        ; 列优先顺序：1=左上, 2=左下, 3=中上, 4=中下, 5=右上, 6=右下
                        col := (curSlotIdx - 1) // 2
                        row := Mod(curSlotIdx - 1, 2)
                        if (direction == "Left")
                            col := Max(0, col - 1)
                        else if (direction == "Right")
                            col := Min(2, col + 1)
                        else if (direction == "Up")
                            row := Max(0, row - 1)
                        else if (direction == "Down")
                            row := Min(1, row + 1)
                        targetSlotIdx := (col * 2) + row + 1
                    } else {
                        ; 竖屏保持行优先：1=左上, 2=右上, 3=左中, 4=右中, 5=左下, 6=右下
                        row := (curSlotIdx - 1) // 2
                        col := Mod(curSlotIdx - 1, 2)
                        if (direction == "Left")
                            col := Max(0, col - 1)
                        else if (direction == "Right")
                            col := Min(1, col + 1)
                        else if (direction == "Up")
                            row := Max(0, row - 1)
                        else if (direction == "Down")
                            row := Min(2, row + 1)
                        targetSlotIdx := (row * 2) + col + 1
                    }
            }
        }

        minMax := 0
        try minMax := WinGetMinMax("ahk_id " . actHwnd)
        catch
            return

        if (targetSlotIdx == curSlotIdx && minMax == 0)
            return

        WtmState.MarkManuallyManaged(actHwnd)
        WtmWinUtil.EnsureNormal(actHwnd, 25)

        targetSlot := slots[targetSlotIdx]

        if (WtmState.pinnedWindows.Has(actHwnd)) {
            WtmState.recentlyVacatedSlots[curMon] := WtmState.pinnedWindows[actHwnd].slotIdx

            WtmState.pinnedWindows[actHwnd].mon := curMon
            WtmState.pinnedWindows[actHwnd].slotIdx := targetSlotIdx
            WtmState.pinnedWindows[actHwnd].slot := targetSlot
            WtmState.pinnedWindows[actHwnd].time := A_TickCount
            WtmState.pinnedWindows[actHwnd].graceTime := A_TickCount + 800

            cardGap := WtmState.PINNED_GAP
            cardSlot := {
                x: targetSlot.x + cardGap,
                y: targetSlot.y + cardGap,
                w: Max(1, targetSlot.w - (cardGap * 2)),
                h: Max(1, targetSlot.h - (cardGap * 2))
            }

            WtmWinUtil.ApplySlotToWindow(actHwnd, cardSlot)
            try WinSetAlwaysOnTop(1, "ahk_id " . actHwnd)
            WtmWinUtil.BringToTop(actHwnd)

            actW := 0, actH := 0
            try WinGetPos(,, &actW, &actH, "ahk_id " . actHwnd)
            WtmState.pinnedWindows[actHwnd].w := actW
            WtmState.pinnedWindows[actHwnd].h := actH

            WtmState.slotLastActiveTime[curMon . "_" . targetSlotIdx] := A_TickCount
            WtmPinManager.EvacuateSlot(curMon, targetSlotIdx, actHwnd)
            return
        }

        WtmWinUtil.ApplySlotToWindow(actHwnd, targetSlot)
        WtmWinUtil.BringToTop(actHwnd)
        WtmState.slotLastActiveTime[curMon . "_" . targetSlotIdx] := A_TickCount
    }

    ; ==========================================================================
    ;   【三、 全屏 / 分屏平铺 / 5 窗重叠堆叠】
    ; ==========================================================================

    static MaximizeAll() {
        WtmState.ResetSlotCycle()
        curMon := WtmWinUtil.GetCurrentMouseMonitor()

        for pHwnd, pData in WtmState.pinnedWindows.Clone() {
            if (pData.mon == curMon) {
                WtmPinManager.UnpinWindow(pHwnd, false)
            }
        }

        candidates := WtmWinUtil.GetCandidateWindows(curMon)
        if (candidates.Length == 0)
            return

        WtmState.lastSplitModes[curMon] := 1
        winCount := candidates.Length

        Loop winCount {
            idx := winCount - A_Index + 1
            hwnd := candidates[idx]
            WtmState.MarkManuallyManaged(hwnd)
            try {
                if (WinGetMinMax("ahk_id " . hwnd) == -1) {
                    try WinRestore("ahk_id " . hwnd)
                }
                WtmWinUtil.EnsureMaximized(hwnd, 0)
            }
        }

        if (candidates.Length > 0) {
            WtmWinUtil.BringToTop(candidates[1])
        }
    }

    static Tile(splitCount) {
        if (splitCount == 1) {
            this.MaximizeAll()
            return
        }

        WtmState.ResetSlotCycle()
        curMon := WtmWinUtil.GetCurrentMouseMonitor()

        for pHwnd, pData in WtmState.pinnedWindows.Clone() {
            if (pData.mon == curMon) {
                WtmPinManager.UnpinWindow(pHwnd, false)
            }
        }

        wL := 0, wT := 0, wR := 0, wB := 0
        if !MonitorGetWorkArea(curMon, &wL, &wT, &wR, &wB)
            return

        WtmState.lastSplitModes[curMon] := splitCount

        workW := wR - wL
        workH := wB - wT
        isVertical := (workW < workH)

        slots := WtmGeometry.CalculateSlots(splitCount, wL, wT, workW, workH, isVertical)
        if (slots.Length == 0)
            return

        candidates := WtmWinUtil.GetCandidateWindows(curMon)
        if (candidates.Length == 0)
            return

        for hwnd in candidates {
            WtmState.MarkManuallyManaged(hwnd)
            WtmWinUtil.EnsureNormal(hwnd, 0)
        }
        Sleep(40)

        winCount := candidates.Length
        slotCount := slots.Length
        baseTick := A_TickCount

        Loop winCount {
            idx := winCount - A_Index + 1
            hwnd := candidates[idx]

            slotIdx := Mod(idx - 1, slotCount) + 1
            WtmWinUtil.ApplySlotToWindow(hwnd, slots[slotIdx])
            DllCall("User32\BringWindowToTop", "Ptr", hwnd)
            if (idx <= slotCount) {
                WtmState.slotLastActiveTime[curMon . "_" . slotIdx] := baseTick - ((idx - 1) * 10)
            }
        }

        if (splitCount == 6) {
            ; 6槽位中，居中槽位 (横屏为 3=中上/4=中下，竖屏为 3=左中/4=右中) 置于两侧槽位之上
            midSlotA := 3
            midSlotB := 4
            if (winCount >= midSlotB)
                DllCall("User32\BringWindowToTop", "Ptr", candidates[midSlotB])
            if (winCount >= midSlotA)
                WtmWinUtil.BringToTop(candidates[midSlotA])
            else if (winCount > 0)
                WtmWinUtil.BringToTop(candidates[1])
        } else if (candidates.Length > 0) {
            WtmWinUtil.BringToTop(candidates[1])
        }
    }

    static StackFive() {
        WtmState.ResetSlotCycle()
        curMon := WtmWinUtil.GetCurrentMouseMonitor()

        for pHwnd, pData in WtmState.pinnedWindows.Clone() {
            if (pData.mon == curMon)
                WtmPinManager.UnpinWindow(pHwnd, false)
        }

        wL := 0, wT := 0, wR := 0, wB := 0
        if !MonitorGetWorkArea(curMon, &wL, &wT, &wR, &wB)
            return

        WtmState.lastSplitModes[curMon] := 5

        candidates := WtmWinUtil.GetCandidateWindows(curMon)
        if (candidates.Length == 0)
            return

        gap := IsSet(CFG_Stack5SideGap) ? CFG_Stack5SideGap : 15
        workW := wR - wL
        workH := wB - wT
        slotW := workW / 3
        winW := Round(slotW - 2 * gap)
        step := (workW - winW) / 4

        for hwnd in candidates {
            WtmState.MarkManuallyManaged(hwnd)
            WtmWinUtil.EnsureNormal(hwnd, 0)
        }
        Sleep(40)

        winCount := candidates.Length
        placed := []
        baseTick := A_TickCount
        Loop winCount {
            hwnd := candidates[A_Index]
            pos := 4 - Mod(A_Index - 1, 5)
            slotObj := { x: wL + Round(step * pos), y: wT, w: winW, h: workH }
            WtmWinUtil.ApplySlotToWindow(hwnd, slotObj)
            placed.Push({ hwnd: hwnd, pos: pos })
            if (A_Index <= 5) {
                WtmState.slotLastActiveTime[curMon . "_" . (pos + 1)] := baseTick - ((A_Index - 1) * 10)
            }
        }

        Loop 5 {
            p := A_Index - 1
            i := placed.Length
            while (i >= 1) {
                if (placed[i].pos == p)
                    DllCall("User32\BringWindowToTop", "Ptr", placed[i].hwnd)
                i--
            }
        }
        WtmWinUtil.BringToTop(candidates[1])
    }

    ; ==========================================================================
    ;   【四、 全槽位顺时针轮转与单槽位被覆盖窗口轮换】
    ; ==========================================================================

    static CycleAllSlotsClockwise() {
        WtmState.ResetSlotCycle()
        curMon := WtmWinUtil.GetCurrentMouseMonitor()
        wL := 0, wT := 0, wR := 0, wB := 0
        if !MonitorGetWorkArea(curMon, &wL, &wT, &wR, &wB)
            return

        workW := wR - wL
        workH := wB - wT
        isVertical := (workW < workH)

        splitCount := WtmState.lastSplitModes.Has(curMon) ? WtmState.lastSplitModes[curMon] : 0
        if (splitCount <= 1) {
            visibleWins := []
            splitCount := WtmGeometry.DetectDominantMode(curMon, 0, &visibleWins)
            if (splitCount <= 1)
                splitCount := WtmState.DEFAULT_SPLIT_MODE
            WtmState.lastSplitModes[curMon] := splitCount
        }

        slots := WtmGeometry.CalculateSlots(splitCount, wL, wT, workW, workH, isVertical)
        if (slots.Length == 0)
            return

        pinnedSlotMap := WtmPinManager.GetPinnedSlotMap(curMon)
        candidates := WtmWinUtil.GetCandidateWindows(curMon)
        if (candidates.Length == 0)
            return

        slotTopWin := Map()
        for hwnd in candidates {
            if (WtmState.pinnedWindows.Has(hwnd))
                continue
            minMax := 0
            try minMax := WinGetMinMax("ahk_id " . hwnd)
            catch
                continue
            if (minMax != 0)
                continue

            try {
                bestSlot := WtmGeometry.GetWindowSlotIndex(hwnd, curMon)
                if (bestSlot > 0 && !pinnedSlotMap.Has(bestSlot) && !slotTopWin.Has(bestSlot)) {
                    slotTopWin[bestSlot] := hwnd
                }
            }
        }

        if (slotTopWin.Count == 0)
            return

        clockwiseOrder := WtmGeometry.BuildSlotCycleOrder(splitCount, isVertical)
        freeRing := []
        for sIdx in clockwiseOrder {
            if (!pinnedSlotMap.Has(sIdx) && sIdx <= slots.Length)
                freeRing.Push(sIdx)
        }

        if (freeRing.Length <= 1)
            return

        moveTasks := []
        for idx, curSlotIdx in freeRing {
            if !slotTopWin.Has(curSlotIdx)
                continue
            nextRingIdx := (idx >= freeRing.Length) ? 1 : (idx + 1)
            targetSlotIdx := freeRing[nextRingIdx]
            moveTasks.Push({
                hwnd: slotTopWin[curSlotIdx],
                targetSlot: slots[targetSlotIdx],
                slotIdx: targetSlotIdx
            })
        }

        for task in moveTasks {
            h := task.hwnd
            WtmState.MarkManuallyManaged(h)
            try {
                if (WinGetMinMax("ahk_id " . h) == -1) {
                    WtmWinUtil.EnsureNormal(h, 15)
                }
                WtmWinUtil.ApplySlotToWindow(h, task.targetSlot)
                WtmState.slotLastActiveTime[curMon . "_" . task.slotIdx] := A_TickCount
            }
        }

        actHwnd := WinActive("A")
        if (actHwnd && WinExist("ahk_id " . actHwnd)) {
            WtmWinUtil.BringToTop(actHwnd)
        }
    }

    static MinimizeSlotToDesktop(slotList, candidates, curMon, splitCount, isGlobalFallback, isMaximizedMode, targetSlotIdx, workW, workH) {
        minimizeTargets := []
        seenTargets := Map()

        idx := slotList.Length
        while (idx >= 1) {
            h := slotList[idx]
            idx--
            if (h && !seenTargets.Has(h) && WinExist("ahk_id " . h) && !WtmState.pinnedWindows.Has(h) && WtmWinUtil.IsValidWindowForEvacuate(h)) {
                seenTargets[h] := true
                minimizeTargets.Push(h)
            }
        }

        ; 补充清理轮换期间新进入该槽位的非置顶可见窗口 (排除覆盖全屏的最大化窗口以免影响其他槽位)
        if (!isGlobalFallback && !isMaximizedMode && targetSlotIdx > 0) {
            idx := candidates.Length
            while (idx >= 1) {
                h := candidates[idx]
                idx--
                if (!h || seenTargets.Has(h) || WtmState.pinnedWindows.Has(h))
                    continue
                if (WtmWinUtil.IsWindowCoveringScreen(h, workW, workH))
                    continue
                if (WtmGeometry.GetWindowSlotIndex(h, curMon, splitCount) == targetSlotIdx && WtmWinUtil.IsValidWindowForEvacuate(h)) {
                    seenTargets[h] := true
                    minimizeTargets.Push(h)
                }
            }
        }

        for h in minimizeTargets {
            if (!h || !WinExist("ahk_id " . h))
                continue
            WtmState.MarkManuallyManaged(h)
            try {
                if (WinGetMinMax("ahk_id " . h) != -1) {
                    DllCall("User32\ShowWindow", "Ptr", h, "Int", 7) ; SW_SHOWMINNOACTIVE，避免底层窗口闪现或抢焦点
                    if (WinExist("ahk_id " . h) && WinGetMinMax("ahk_id " . h) != -1) {
                        WinMinimize("ahk_id " . h)
                    }
                    if (WinExist("ahk_id " . h) && WinGetMinMax("ahk_id " . h) != -1) {
                        DllCall("User32\ShowWindow", "Ptr", h, "Int", 6) ; SW_MINIMIZE 兜底
                    }
                }
            }
        }
    }

    static CycleSlotUnderMouse(preserveSize := false, showDesktopAfterAll := false) {
        WtmState.CleanPinnedWindows()

        oldCoord := A_CoordModeMouse
        CoordMode("Mouse", "Screen")
        MouseGetPos(&mX, &mY, &rawHwnd)
        CoordMode("Mouse", oldCoord)

        curMon := WtmWinUtil.GetCurrentMouseMonitor()
        wL := 0, wT := 0, wR := 0, wB := 0
        if !MonitorGetWorkArea(curMon, &wL, &wT, &wR, &wB)
            return

        workW := wR - wL
        workH := wB - wT
        isVertical := (workW < workH)

        hoverWin := 0
        if (rawHwnd) {
            hoverWin := DllCall("User32\GetAncestor", "Ptr", rawHwnd, "UInt", 2, "Ptr")
            if (!hoverWin || !WinExist("ahk_id " . hoverWin))
                hoverWin := rawHwnd
        }

        isValidHover := (hoverWin && WinExist("ahk_id " . hoverWin) && WtmWinUtil.IsValidWindowForEvacuate(hoverWin))
        hoverMinMax := 0
        if (isValidHover) {
            try hoverMinMax := WinGetMinMax("ahk_id " . hoverWin)
        }
        isHoverCovering := isValidHover && WtmWinUtil.IsWindowCoveringScreen(hoverWin, workW, workH)

        ; 刚切换至槽位桌面且指针仍停留在空白桌面时，沿用当前屏幕分屏模式防止 6 槽位等布局误重判
        isRecentSameMonCycle := !isValidHover
                             && (WtmState.slotCycleLastTick > 0)
                             && ((A_TickCount - WtmState.slotCycleLastTick) <= WtmState.SLOT_CYCLE_TIMEOUT_MS)
                             && (WtmState.slotCycleList.Length > 0)
                             && (InStr(WtmState.slotCycleKey, curMon . "_") == 1)
                             && WtmState.lastSplitModes.Has(curMon)
                             && (WtmState.lastSplitModes[curMon] > 1)
        if (isRecentSameMonCycle) {
            splitCount := WtmState.lastSplitModes[curMon]
        } else {
            splitCount := WtmGeometry.DetectLayoutForCycle(curMon, (isValidHover && !isHoverCovering) ? hoverWin : 0, isHoverCovering ? 0 : hoverMinMax)
        }

        if (preserveSize && splitCount <= 1) {
            prevMode := WtmState.lastSplitModes.Has(curMon) ? WtmState.lastSplitModes[curMon] : 0
            splitCount := (prevMode > 1) ? prevMode : WtmState.DEFAULT_SPLIT_MODE
        }
        if (!preserveSize || !isHoverCovering) {
            WtmState.lastSplitModes[curMon] := splitCount
        }

        isMaximizedMode := (!preserveSize) && (splitCount == 1 || hoverMinMax == 1)
        slots := []
        targetSlotIdx := 0
        cycleKey := ""
        isGlobalFallback := false
        candidates := WtmWinUtil.GetCandidateWindows(curMon)
        pinnedSlotMap := WtmPinManager.GetPinnedSlotMap(curMon)
        slotWins := []

        if (isMaximizedMode) {
            cycleKey := curMon . "_max"
            minimizedWins := []
            normalWins := []
            for h in candidates {
                if (WtmState.pinnedWindows.Has(h))
                    continue
                mState := 0
                try mState := WinGetMinMax("ahk_id " . h)
                if (mState == -1)
                    minimizedWins.Push(h)
                else
                    normalWins.Push(h)
            }
            if (!isValidHover && minimizedWins.Length > 0) {
                for h in minimizedWins
                    slotWins.Push(h)
                for h in normalWins
                    slotWins.Push(h)
            } else {
                for h in candidates {
                    if (!WtmState.pinnedWindows.Has(h))
                        slotWins.Push(h)
                }
            }
        } else {
            slots := WtmGeometry.CalculateSlots(splitCount, wL, wT, workW, workH, isVertical)
            if (slots.Length == 0)
                return

            if (isValidHover && hoverMinMax == 0 && !isHoverCovering && !WtmState.pinnedWindows.Has(hoverWin)) {
                targetSlotIdx := WtmGeometry.GetWindowSlotIndex(hoverWin, curMon, splitCount)
            }
            if (targetSlotIdx == 0) {
                targetSlotIdx := WtmGeometry.GetSlotAtPoint(mX, mY, slots)
            }
            if (targetSlotIdx == 0)
                return

            if (!pinnedSlotMap.Has(targetSlotIdx)) {
                for h in candidates {
                    if (WtmState.pinnedWindows.Has(h))
                        continue
                    if (WtmWinUtil.IsWindowCoveringScreen(h, workW, workH))
                        continue
                    if (WtmGeometry.GetWindowSlotIndex(h, curMon, splitCount) == targetSlotIdx)
                        slotWins.Push(h)
                }
            }

            if (slotWins.Length > 0) {
                cycleKey := curMon . "_" . targetSlotIdx
            } else {
                isGlobalFallback := true
                cycleKey := curMon . "_global"
                minimizedWins := []
                normalWins := []
                for h in candidates {
                    if (WtmState.pinnedWindows.Has(h))
                        continue
                    mState := 0
                    try mState := WinGetMinMax("ahk_id " . h)
                    if (mState == -1)
                        minimizedWins.Push(h)
                    else
                        normalWins.Push(h)
                }
                for h in minimizedWins
                    slotWins.Push(h)
                for h in normalWins
                    slotWins.Push(h)
            }
        }

        now := A_TickCount
        minContinueLen := showDesktopAfterAll ? 1 : 2
        isContinuing := (WtmState.slotCycleKey == cycleKey)
                     && (WtmState.slotCycleLastTick > 0)
                     && ((now - WtmState.slotCycleLastTick) <= WtmState.SLOT_CYCLE_TIMEOUT_MS)
                     && (WtmState.slotCycleList.Length >= minContinueLen)

        if (isContinuing) {
            validList := []
            for h in WtmState.slotCycleList {
                if (WinExist("ahk_id " . h) && !WtmState.pinnedWindows.Has(h))
                    validList.Push(h)
            }
            WtmState.slotCycleList := validList

            if (WtmState.slotCycleList.Length == 0 || (!showDesktopAfterAll && WtmState.slotCycleList.Length <= 1)) {
                WtmState.ResetSlotCycle()
                SysUtils.ShowTip(isGlobalFallback ? "ℹ️ 当前屏幕无被覆盖或最小化窗口" : "ℹ️ 当前槽位无被覆盖窗口", 1000)
                return
            }

            maxCycleIndex := showDesktopAfterAll ? (WtmState.slotCycleList.Length + 1) : WtmState.slotCycleList.Length
            WtmState.slotCycleIndex++
            if (WtmState.slotCycleIndex > maxCycleIndex)
                WtmState.slotCycleIndex := 1
        } else {
            if (slotWins.Length == 0) {
                WtmState.ResetSlotCycle()
                SysUtils.ShowTip(isGlobalFallback ? "ℹ️ 当前屏幕无被覆盖或最小化窗口" : "ℹ️ 当前槽位无被覆盖窗口", 1000)
                return
            }

            isTopMinimized := false
            try isTopMinimized := (WinGetMinMax("ahk_id " . slotWins[1]) == -1)
            isTopCoveredByOther := (!isGlobalFallback && isValidHover && slotWins[1] != hoverWin)
            startAtFirst := (isTopMinimized || isTopCoveredByOther)

            if (!startAtFirst && slotWins.Length <= 1 && !showDesktopAfterAll) {
                WtmState.ResetSlotCycle()
                SysUtils.ShowTip(isGlobalFallback ? "ℹ️ 当前屏幕无被覆盖或最小化窗口" : "ℹ️ 当前槽位无被覆盖窗口", 1000)
                return
            }

            WtmState.slotCycleList  := slotWins
            WtmState.slotCycleKey   := cycleKey
            WtmState.slotCycleIndex := startAtFirst ? 1 : 2
        }

        if (showDesktopAfterAll && WtmState.slotCycleIndex == WtmState.slotCycleList.Length + 1) {
            this.MinimizeSlotToDesktop(WtmState.slotCycleList, candidates, curMon, splitCount, isGlobalFallback, isMaximizedMode, targetSlotIdx, workW, workH)
            WtmState.slotCycleLastTick := A_TickCount
            WtmState.SetSlotCycleResetTimer(-WtmState.SLOT_CYCLE_TIMEOUT_MS)
            SysUtils.ShowTip((isGlobalFallback || isMaximizedMode) ? "🖥️ [桌面] 已显示当前屏幕桌面" : "🖥️ [桌面] 已显示该槽位桌面", 1400)
            return
        }

        targetHwnd := WtmState.slotCycleList[WtmState.slotCycleIndex]
        if (!targetHwnd || !WinExist("ahk_id " . targetHwnd)) {
            WtmState.ResetSlotCycle()
            return
        }

        WtmState.MarkManuallyManaged(targetHwnd)

        minMax := 0
        try minMax := WinGetMinMax("ahk_id " . targetHwnd)

        if (preserveSize) {
            if (minMax == -1) {
                try WinRestore("ahk_id " . targetHwnd)
                Sleep(30)
            }
            WtmState.SuppressAutoTile(targetHwnd, 350)
            WtmWinUtil.BringToTop(targetHwnd)
            if (!isGlobalFallback && targetSlotIdx > 0) {
                WtmState.slotLastActiveTime[curMon . "_" . targetSlotIdx] := A_TickCount
            }
        } else if (isMaximizedMode) {
            if (minMax == -1) {
                try WinRestore("ahk_id " . targetHwnd)
                Sleep(30)
            }
            WtmWinUtil.EnsureMaximized(targetHwnd, 20)
            WtmWinUtil.BringToTop(targetHwnd)
        } else {
            WtmWinUtil.EnsureNormal(targetHwnd, 25)

            alignSlotIdx := targetSlotIdx
            if (isGlobalFallback) {
                winSlot := WtmGeometry.GetWindowSlotIndex(targetHwnd, curMon, splitCount)
                if (winSlot > 0 && winSlot <= slots.Length && !pinnedSlotMap.Has(winSlot)) {
                    alignSlotIdx := winSlot
                } else {
                    bestFree := WtmGeometry.PickBestNonPinnedSlot(curMon, slots, 0, targetHwnd)
                    if (bestFree > 0)
                        alignSlotIdx := bestFree
                }
            }

            if (pinnedSlotMap.Has(alignSlotIdx)) {
                bestFree := WtmGeometry.PickBestNonPinnedSlot(curMon, slots, alignSlotIdx, targetHwnd)
                if (bestFree > 0)
                    alignSlotIdx := bestFree
            }

            WtmWinUtil.ApplySlotToWindow(targetHwnd, slots[alignSlotIdx])
            WtmWinUtil.BringToTop(targetHwnd)
            WtmState.slotLastActiveTime[curMon . "_" . alignSlotIdx] := A_TickCount
        }

        WtmState.slotCycleLastTick := A_TickCount
        WtmState.SetSlotCycleResetTimer(-WtmState.SLOT_CYCLE_TIMEOUT_MS)

        winTitle := ""
        try winTitle := WinGetTitle("ahk_id " . targetHwnd)
        if (winTitle == "")
            winTitle := "未命名窗口"
        SysUtils.ShowTip("🪟 [" . WtmState.slotCycleIndex . "/" . WtmState.slotCycleList.Length . "] " . winTitle, 1400)
    }

    ; ==========================================================================
    ;   【五、 双屏窗口对调与全局最小化 / 恢复】
    ; ==========================================================================

    static SwapMonitors() {
        WtmState.ResetSlotCycle()
        monCount := MonitorGetCount()
        if (monCount < 2)
            return

        curMon := WtmWinUtil.GetCurrentMouseMonitor()
        monA := curMon
        monB := (curMon == 1) ? 2 : 1

        aL := 0, aT := 0, aR := 0, aB := 0
        bL := 0, bT := 0, bR := 0, bB := 0
        if !MonitorGetWorkArea(monA, &aL, &aT, &aR, &aB) || !MonitorGetWorkArea(monB, &bL, &bT, &bR, &bB)
            return

        aW := aR - aL, aH := aB - aT
        bW := bR - bL, bH := bB - bT

        winsA := WtmWinUtil.GetCandidateWindows(monA)
        winsB := WtmWinUtil.GetCandidateWindows(monB)

        if (winsA.Length == 0 && winsB.Length == 0)
            return

        activeHwnd := WinActive("A")

        Loop winsA.Length {
            hwnd := winsA[winsA.Length - A_Index + 1]
            this.TransferWindow(hwnd, aL, aT, aW, aH, bL, bT, bW, bH, bR, bB)
        }

        Loop winsB.Length {
            hwnd := winsB[winsB.Length - A_Index + 1]
            this.TransferWindow(hwnd, bL, bT, bW, bH, aL, aT, aW, aH, aR, aB)
        }

        if (activeHwnd && WinExist("ahk_id " . activeHwnd)) {
            WtmWinUtil.BringToTop(activeHwnd)
        }
    }

    static TransferWindow(hwnd, srcL, srcT, srcW, srcH, dstL, dstT, dstW, dstH, dstR, dstB) {
        if !WinExist("ahk_id " . hwnd)
            return

        WtmState.MarkManuallyManaged(hwnd)

        minMax := 0
        try minMax := WinGetMinMax("ahk_id " . hwnd)
        catch
            return

        if (minMax == 1) {
            WtmWinUtil.EnsureNormal(hwnd, 25)
            ; 贴合目标屏幕完整工作区后再最大化，避免停留在居中 1/2x1/2 区域
            WtmWinUtil.ApplySlotToWindow(hwnd, { x: dstL, y: dstT, w: dstW, h: dstH })
            WtmWinUtil.EnsureMaximized(hwnd, 25)
            return
        }

        if (minMax == -1) {
            wp := Buffer(44, 0)
            NumPut("UInt", 44, wp, 0)
            if DllCall("User32\GetWindowPlacement", "Ptr", hwnd, "Ptr", wp) {
                rcL := NumGet(wp, 28, "Int")
                rcT := NumGet(wp, 32, "Int")
                rcR := NumGet(wp, 36, "Int")
                rcB := NumGet(wp, 40, "Int")
                ww := rcR - rcL
                wh := rcB - rcT

                relX := (rcL - srcL) / srcW
                relY := (rcT - srcT) / srcH
                relW := ww / srcW
                relH := wh / srcH

                newW := Max(200, Min(dstW, Round(relW * dstW)))
                newH := Max(150, Min(dstH, Round(relH * dstH)))
                newX := Max(dstL, Min(dstL + Round(relX * dstW), dstR - newW))
                newY := Max(dstT, Min(dstT + Round(relY * dstH), dstB - newH))

                NumPut("Int", newX, wp, 28)
                NumPut("Int", newY, wp, 32)
                NumPut("Int", newX + newW, wp, 36)
                NumPut("Int", newY + newH, wp, 40)
                DllCall("User32\SetWindowPlacement", "Ptr", hwnd, "Ptr", wp)
            }
            return
        }

        try {
            wx := 0, wy := 0, ww := 0, wh := 0
            WinGetPos(&wx, &wy, &ww, &wh, "ahk_id " . hwnd)
            relX := (wx - srcL) / srcW
            relY := (wy - srcT) / srcH
            relW := ww / srcW
            relH := wh / srcH

            newW := Max(200, Min(dstW, Round(relW * dstW)))
            newH := Max(150, Min(dstH, Round(relH * dstH)))
            newX := Max(dstL, Min(dstL + Round(relX * dstW), dstR - newW))
            newY := Max(dstT, Min(dstT + Round(relY * dstH), dstB - newH))

            WinMove(newX, newY, newW, newH, "ahk_id " . hwnd)
        }
    }

    static ToggleWindowsZoom() {
        WtmState.ResetSlotCycle()
        curMon := WtmWinUtil.GetCurrentMouseMonitor()
        candidates := WtmWinUtil.GetCandidateWindows(curMon)
        if (candidates.Length == 0)
            return

        hasVisible := false
        for hwnd in candidates {
            minMax := 0
            try minMax := WinGetMinMax("ahk_id " . hwnd)
            catch
                continue
            if (minMax != -1) {
                hasVisible := true
                break
            }
        }

        if (hasVisible)
            this.MinimizeAll()
        else
            this.RestoreAll()
    }

    static MinimizeAll() {
        curMon := WtmWinUtil.GetCurrentMouseMonitor()
        candidates := WtmWinUtil.GetCandidateWindows(curMon)
        if (candidates.Length == 0)
            return

        Loop candidates.Length {
            hwnd := candidates[A_Index]
            WtmState.CancelPendingAutoTile(hwnd)
            WtmState.CancelEnforceForHwnd(hwnd)
            try {
                if (WinGetMinMax("ahk_id " . hwnd) != -1) {
                    WinMinimize("ahk_id " . hwnd)
                }
            }
        }
    }

    static RestoreAll() {
        curMon := WtmWinUtil.GetCurrentMouseMonitor()
        candidates := WtmWinUtil.GetCandidateWindows(curMon)
        if (candidates.Length == 0)
            return

        winCount := candidates.Length
        Loop winCount {
            idx := winCount - A_Index + 1
            hwnd := candidates[idx]
            try {
                if (WinGetMinMax("ahk_id " . hwnd) == -1) {
                    WinRestore("ahk_id " . hwnd)
                }
            }
        }

        for hwnd in candidates {
            try {
                if WinExist("ahk_id " . hwnd) && (WinGetMinMax("ahk_id " . hwnd) != -1) {
                    WtmWinUtil.BringToTop(hwnd)
                    break
                }
            }
        }
    }
}
````

---

### 52. `Z-Modules\WindowTileManager\WtmWinUtil.ahk`

* **文件名**：`WtmWinUtil.ahk`
* **相对路径**：`Z-Modules\WindowTileManager\WtmWinUtil.ahk`
* **绝对路径**：`C:\Users\raymond\Desktop\Hotkey-R\Z-Modules\WindowTileManager\WtmWinUtil.ahk`
* **文件类型**：AutoHotkey 脚本 (`.ahk`)
* **代码行数**：554 行

````autohotkey
﻿#Requires AutoHotkey v2.0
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
````

---

### 53. `Z-Modules\browser\AzSearch.ahk`

* **文件名**：`AzSearch.ahk`
* **相对路径**：`Z-Modules\browser\AzSearch.ahk`
* **绝对路径**：`C:\Users\raymond\Desktop\Hotkey-R\Z-Modules\browser\AzSearch.ahk`
* **文件类型**：AutoHotkey 脚本 (`.ahk`)
* **代码行数**：145 行

````autohotkey
#Requires AutoHotkey v2.0
; ==============================================================================
; 文件: Z-Modules\browser\AzSearch.ahk
; 说明: AZNude 站点搜索 (az.png) 独立普通浏览器窗口调度模块
;       - 左键：搜索剪贴板/最近划词文本 (https://www.aznude.com/search.html?q={q})，为空时打开首页
;       - 右键：直接打开首页 (https://www.aznude.com/)
; ==============================================================================

class AzSearch {
    static isBusy := false

    ; --- 提取剪贴板 / 最近划词文本 (兼容多行收敛与图片剪贴板拦截) ---
    static ExtractSearchKeyword(&isImageOnly := false) {
        global g_LastCopiedText
        isImageOnly := false

        rawClip := SysUtils.SafeGetClipboard()
        trimmed := Trim(rawClip, " `t`r`n")

        if (trimmed == "") {
            if (DllCall("IsClipboardFormatAvailable", "UInt", 2)
             || DllCall("IsClipboardFormatAvailable", "UInt", 8)
             || DllCall("IsClipboardFormatAvailable", "UInt", 17)) {
                isImageOnly := true
                return ""
            }
            trimmed := Trim(g_LastCopiedText, " `t`r`n")
        }

        if (trimmed == "")
            return ""

        keyword := RegExReplace(trimmed, "[\r\n\t]+", " ")
        keyword := RegExReplace(keyword, "\s{2,}", " ")
        keyword := Trim(keyword, " ")

        if (StrLen(keyword) > 200)
            keyword := SubStr(keyword, 1, 200)

        return keyword
    }

    ; --- 解析用于普通网页窗口打开的浏览器可执行路径 (Chrome 优先，Edge 兜底) ---
    static ResolveBrowserExe() {
        global PATH_Chrome, PATH_Edge
        if (IsSet(PATH_Chrome) && PATH_Chrome != "" && FileExist(PATH_Chrome))
            return PATH_Chrome

        chromeCandidates := [
            EnvGet("LOCALAPPDATA") "\Google\Chrome\Application\chrome.exe",
            A_ProgramFiles "\Google\Chrome\Application\chrome.exe",
            EnvGet("ProgramFiles(x86)") "\Google\Chrome\Application\chrome.exe"
        ]
        for p in chromeCandidates {
            if (p != "" && FileExist(p))
                return p
        }

        if (IsSet(PATH_Edge) && PATH_Edge != "" && FileExist(PATH_Edge))
            return PATH_Edge

        return "chrome.exe"
    }

    ; --- 构建搜索 URL (UTF-8 URL 编码) ---
    static BuildSearchUrl(keyword) {
        global URL_Az, URL_AzSearch
        encoded := SysUtils.UriEncode(keyword)

        if (IsSet(URL_AzSearch) && URL_AzSearch != "")
            return StrReplace(URL_AzSearch, "{q}", encoded)

        baseUrl := (IsSet(URL_Az) && URL_Az != "")
            ? RTrim(URL_Az, "/")
            : "https://www.aznude.com"
        return baseUrl . "/search.html?q=" . encoded
    }

    ; --- 内部方法：使用普通浏览器新窗口 (--new-window，不加 --app) 打开目标地址 ---
    static OpenUrlWindow(targetUrl, tipText) {
        browserExe := this.ResolveBrowserExe()
        newWinFlag := InStr(StrLower(browserExe), "firefox.exe") ? "-new-window" : "--new-window"

        try {
            Run('"' . browserExe . '" ' . newWinFlag . ' "' . targetUrl . '"')
            SysUtils.ShowTip(tipText, 1600)
        } catch as err {
            SysUtils.ShowTip("❌ 启动浏览器打开 AZNude 失败：" . err.Message, 2200)
        }
    }

    ; --- 右键入口：直接打开 AZNude 首页 ---
    static OpenHome(*) {
        global URL_Az
        RadialCluster.HideAll()

        if (this.isBusy)
            return

        this.isBusy := true
        try {
            homeUrl := (IsSet(URL_Az) && URL_Az != "") ? URL_Az : "https://www.aznude.com/"
            this.OpenUrlWindow(homeUrl, "🔎 已打开 AZNude 首页")
        } finally {
            this.isBusy := false
        }
    }

    ; --- 左键主调度入口：在普通浏览器新窗口执行搜索 ---
    static Execute(*) {
        global URL_Az
        RadialCluster.HideAll()

        if (this.isBusy)
            return

        isImageOnly := false
        keyword := this.ExtractSearchKeyword(&isImageOnly)
        if (keyword == "" && isImageOnly) {
            SysUtils.ShowTip("⚠️ 当前剪贴板为图片，无可用搜索文本", 1500)
            return
        }

        this.isBusy := true
        try {
            if (keyword == "") {
                homeUrl := (IsSet(URL_Az) && URL_Az != "") ? URL_Az : "https://www.aznude.com/"
                this.OpenUrlWindow(homeUrl, "🔎 剪贴板为空，已打开 AZNude 首页")
                return
            }

            targetUrl := this.BuildSearchUrl(keyword)
            preview := (StrLen(keyword) > 28) ? (SubStr(keyword, 1, 28) . "…") : keyword
            this.OpenUrlWindow(targetUrl, "🔎 AZNude 搜索：" . preview)
        } finally {
            this.isBusy := false
        }
    }
}

; ==============================================================================
;           【全局悬浮图标回调入口】
; ==============================================================================
TriggerAzSearch(*) => AzSearch.Execute()
TriggerAzHome(*)   => AzSearch.OpenHome()
````

---

### 54. `Z-Modules\browser\CalcPlot3DSearch.ahk`

* **文件名**：`CalcPlot3DSearch.ahk`
* **相对路径**：`Z-Modules\browser\CalcPlot3DSearch.ahk`
* **绝对路径**：`C:\Users\raymond\Desktop\Hotkey-R\Z-Modules\browser\CalcPlot3DSearch.ahk`
* **文件类型**：AutoHotkey 脚本 (`.ahk`)
* **代码行数**：263 行

````autohotkey
#Requires AutoHotkey v2.0
; ==============================================================================
; 文件: Z-Modules\browser\CalcPlot3DSearch.ahk
; 说明: CalcPlot3D 3D 数学绘图独立普通窗口调度模块
;       始终新建独立普通 Chrome 窗口 -> 句柄差集锁定新窗口 -> gi 聚焦输入框 -> 全选 -> 粘贴 -> Enter 回车
; ==============================================================================

class CalcPlot3DSearch {
    static isBusy := false

    ; --- 提取剪贴板数学表达式文本 (兼容多行表达式收敛与图像拦截) ---
    static ExtractMathExpression(&isImageOnly := false) {
        global g_LastCopiedText
        isImageOnly := false

        rawClip := SysUtils.SafeGetClipboard()
        trimmed := Trim(rawClip, " `t`r`n")

        if (trimmed == "") {
            if (DllCall("IsClipboardFormatAvailable", "UInt", 2)
             || DllCall("IsClipboardFormatAvailable", "UInt", 8)
             || DllCall("IsClipboardFormatAvailable", "UInt", 17)) {
                isImageOnly := true
                return ""
            }
            trimmed := Trim(g_LastCopiedText, " `t`r`n")
        }

        if (trimmed == "")
            return ""

        ; 将多行表达式收敛为单行（CalcPlot3D 函数输入框为单行 <input>）
        expr := RegExReplace(trimmed, "[\r\n\t]+", " ")
        expr := RegExReplace(expr, "\s{2,}", " ")
        return Trim(expr, " ")
    }

    ; --- 解析 Chrome 可执行文件路径 ---
    static ResolveChromeExe() {
        global PATH_Chrome
        if (IsSet(PATH_Chrome) && PATH_Chrome != "" && FileExist(PATH_Chrome))
            return PATH_Chrome

        candidates := [
            EnvGet("LOCALAPPDATA") "\Google\Chrome\Application\chrome.exe",
            A_ProgramFiles "\Google\Chrome\Application\chrome.exe",
            EnvGet("ProgramFiles(x86)") "\Google\Chrome\Application\chrome.exe"
        ]
        for p in candidates {
            if (p != "" && FileExist(p))
                return p
        }
        return "chrome.exe"
    }

    ; --- 采集当前所有 Chrome 顶层窗口句柄集合 (用于启动后差集捕获新窗口) ---
    static GetAllChromeTopWindows() {
        winMap := Map()
        for hwnd in WinGetList("ahk_exe chrome.exe") {
            if !WinExist("ahk_id " . hwnd)
                continue
            cls := ""
            try cls := WinGetClass("ahk_id " . hwnd)
            if (cls == "Chrome_WidgetWin_1") {
                winMap[hwnd] := true
            }
        }
        return winMap
    }

    ; --- 校验是否为合法的新建独立普通浏览器窗口 (排除子弹窗/工具浮窗/已存在PWA) ---
    static IsValidNewBrowserWindow(hwnd) {
        if (!hwnd || !WinExist("ahk_id " . hwnd))
            return false

        proc := ""
        cls  := ""
        try {
            proc := StrLower(WinGetProcessName("ahk_id " . hwnd))
            cls  := WinGetClass("ahk_id " . hwnd)
        } catch {
            return false
        }

        if (proc != "chrome.exe" || cls != "Chrome_WidgetWin_1")
            return false

        if !DllCall("User32\IsWindowVisible", "Ptr", hwnd)
            return false

        ; 排除附属子弹窗/扩展浮窗
        owner := DllCall("User32\GetWindow", "Ptr", hwnd, "UInt", 4, "Ptr")
        if (owner != 0)
            return false

        exStyle := 0
        try exStyle := WinGetExStyle("ahk_id " . hwnd)
        if ((exStyle & 0x00000080) && !(exStyle & 0x00040000))
            return false

        ww := 0, wh := 0
        try WinGetPos(,, &ww, &wh, "ahk_id " . hwnd)
        if (ww < 200 || wh < 150)
            return false

        return true
    }

    ; --- 轮询等待并返回刚创建的全新 Chrome 窗口句柄 ---
    static WaitForNewChromeWindow(existingHwnds, timeoutMs := 8000) {
        startTick := A_TickCount
        while (A_TickCount - startTick < timeoutMs) {
            for hwnd in WinGetList("ahk_exe chrome.exe") {
                if existingHwnds.Has(hwnd)
                    continue
                if this.IsValidNewBrowserWindow(hwnd) {
                    return hwnd
                }
            }
            Sleep(50)
        }
        return 0
    }

    ; --- 等待新窗口完成目标网页导航与标题提交 ---
    static WaitForPageLoaded(hwnd, timeoutMs := 8000) {
        startTick := A_TickCount
        while (A_TickCount - startTick < timeoutMs) {
            if !WinExist("ahk_id " . hwnd)
                return false

            title := ""
            try title := Trim(WinGetTitle("ahk_id " . hwnd))

            ; 排除空白新标签页过渡状态，确认已开始/完成加载目标网页
            if (title != ""
             && !RegExMatch(title, "i)^(New Tab|新标签页|Untitled|无标题|about:blank)(\s*-\s*Google Chrome)?$")) {
                if (InStr(title, "CalcPlot3D") || InStr(title, "LibreTexts") || InStr(title, "c3d.libretexts.org")) {
                    return true
                }
                ; 若标题已更新为具体网页标题且已过 600ms，亦视为页面已提交
                if (A_TickCount - startTick >= 600) {
                    return true
                }
            }
            Sleep(80)
        }
        return WinExist("ahk_id " . hwnd) ? true : false
    }

    ; --- 在确认激活的目标新窗口中执行 gi -> Ctrl+A -> Ctrl+V -> Enter ---
    static FocusInputAndPaste(targetHwnd, exprText) {
        if (!targetHwnd || !WinExist("ahk_id " . targetHwnd))
            return

        SysUtils.BringToTop(targetHwnd)
        WinWaitActive("ahk_id " . targetHwnd, , 2.0)

        ; 严格门控：确保当前前台焦点窗口就是刚打开的新普通网页窗口，绝不误传给其它窗口
        if (WinActive("A") != targetHwnd) {
            SysUtils.ShowTip("⚠️ 未能聚焦到新建的 CalcPlot3D 窗口，已取消输入", 1800)
            return
        }

        rawClip := SysUtils.SafeGetClipboard()
        needRestoreClip := false
        oldClip := ""

        if (rawClip !== exprText) {
            oldClip := SysUtils.SafeGetClipboardAll()
            ClipboardWatcher.SuppressAutoImage(1500)
            if SysUtils.SafeSetClipboard(exprText) {
                needRestoreClip := true
            }
        }

        try {
            ; 1. 彻底释放粘滞修饰键，防止 g / i 变成组合快捷键
            SendEvent("{Blind}{Ctrl Up}{Shift Up}{Alt Up}{LWin Up}{RWin Up}")
            Sleep(35)

            ; 2. 触发 Vimium 快捷键 gi 聚焦页面首个输入框
            SendEvent("g")
            Sleep(65)
            SendEvent("i")
            Sleep(130)

            ; 3. 全选输入框已有内容 (Ctrl+A) -> 粘贴剪贴板文本 (Ctrl+V) -> 回车确认 ({Enter})
            SendEvent("^a")
            Sleep(50)
            SendEvent("^v")
            Sleep(70)
            SendEvent("{Enter}")
            Sleep(50)

            preview := (StrLen(exprText) > 28) ? (SubStr(exprText, 1, 28) . "…") : exprText
            SysUtils.ShowTip("📐 已填入并绘制：" . preview, 1500)
        } finally {
            if (needRestoreClip && IsObject(oldClip)) {
                ClipboardWatcher.SuppressAutoImage(1500)
                SysUtils.SafeSetClipboard(oldClip)
            }
        }
    }

    ; --- 主调度入口：始终使用新的独立普通网页窗口打开并自动填入剪贴板文本 ---
    static Execute(*) {
        global URL_CalcPlot3D
        RadialCluster.HideAll()

        if (this.isBusy)
            return

        isImageOnly := false
        exprText := this.ExtractMathExpression(&isImageOnly)
        if (exprText == "") {
            SysUtils.ShowTip(isImageOnly ? "⚠️ 当前剪贴板为图片，无可用数学表达式文本" : "⚠️ 剪贴板中无有效文本", 1500)
            return
        }

        this.isBusy := true
        try {
            targetUrl := (IsSet(URL_CalcPlot3D) && URL_CalcPlot3D != "")
                ? URL_CalcPlot3D
                : "https://c3d.libretexts.org/CalcPlot3D/index.html"

            chromeExe := this.ResolveChromeExe()

            ; 1. 启动前记录现有全部 Chrome 顶层句柄，杜绝与 Gemini PWA 等已有窗口混淆
            existingHwnds := this.GetAllChromeTopWindows()

            ; 2. 强制以新的独立普通浏览器窗口打开目标网址 (--new-window，不加 --app)
            try {
                Run('"' . chromeExe . '" --new-window "' . targetUrl . '"')
            } catch as err {
                SysUtils.ShowTip("❌ 启动 Chrome 打开 CalcPlot3D 失败：" . err.Message, 2200)
                return
            }

            ; 3. 捕获新增的独立普通浏览器窗口句柄
            newHwnd := this.WaitForNewChromeWindow(existingHwnds, 8000)
            if (!newHwnd) {
                SysUtils.ShowTip("⚠️ 等待新建 CalcPlot3D 窗口超时", 1800)
                return
            }

            ; 4. 等待网页加载提交并留出前端渲染与 Vimium 注入时间
            this.WaitForPageLoaded(newHwnd, 8000)
            Sleep(1200)

            ; 5. 聚焦新窗口并执行 gi + 全选 + 粘贴 + Enter
            this.FocusInputAndPaste(newHwnd, exprText)
        } finally {
            this.isBusy := false
        }
    }
}

; ==============================================================================
;           【全局悬浮图标回调入口】
; ==============================================================================
TriggerCalcPlot3DSearch(*)    => CalcPlot3DSearch.Execute()
TriggerCalcPlot3DNewWindow(*) => CalcPlot3DSearch.Execute()
````

---

### 55. `Z-Modules\browser\KuboSearch.ahk`

* **文件名**：`KuboSearch.ahk`
* **相对路径**：`Z-Modules\browser\KuboSearch.ahk`
* **绝对路径**：`C:\Users\raymond\Desktop\Hotkey-R\Z-Modules\browser\KuboSearch.ahk`
* **文件类型**：AutoHotkey 脚本 (`.ahk`)
* **代码行数**：177 行

````autohotkey
#Requires AutoHotkey v2.0
; ==============================================================================
; 文件: Z-Modules\browser\KuboSearch.ahk
; 说明: 影视多站点聚合搜索 (kubo.png) 独立普通浏览器窗口调度模块
;       同一个普通浏览器新窗口 (--new-window) 同时打开酷播 + Vidhub：
;       - 左键：搜索剪贴板/最近划词影视名称，为空时打开两个站点首页
;       - 右键：直接打开两个站点首页
; ==============================================================================

class KuboSearch {
    static isBusy := false

    ; --- 返回需要在同一个普通浏览器窗口中同时打开的影视站点列表 ---
    ; {q} 会被替换为 UTF-8 URL 编码后的关键词；为空时打开 homeUrl
    static GetSites() {
        global URL_Kubo, URL_KuboSearch, URL_Vidhub, URL_VidhubSearch

        kuboHome := (IsSet(URL_Kubo) && URL_Kubo != "") ? URL_Kubo : "https://kubb.tv/"
        kuboSearch := (IsSet(URL_KuboSearch) && URL_KuboSearch != "")
            ? URL_KuboSearch
            : (RTrim(kuboHome, "/") . "/search/{q}")

        vidhubHome := (IsSet(URL_Vidhub) && URL_Vidhub != "") ? URL_Vidhub : "https://vidhub.cc/"
        vidhubSearch := (IsSet(URL_VidhubSearch) && URL_VidhubSearch != "")
            ? URL_VidhubSearch
            : (RTrim(vidhubHome, "/") . "/vodsearch/-------------.html?wd={q}")

        return [
            {
                name: "酷播",
                searchUrl: kuboSearch,
                homeUrl: kuboHome
            },
            {
                name: "Vidhub",
                searchUrl: vidhubSearch,
                homeUrl: vidhubHome
            }
        ]
    }

    ; --- 提取剪贴板 / 最近划词文本 (兼容多行收敛与图片剪贴板拦截) ---
    static ExtractSearchKeyword(&isImageOnly := false) {
        global g_LastCopiedText
        isImageOnly := false

        rawClip := SysUtils.SafeGetClipboard()
        trimmed := Trim(rawClip, " `t`r`n")

        if (trimmed == "") {
            if (DllCall("IsClipboardFormatAvailable", "UInt", 2)
             || DllCall("IsClipboardFormatAvailable", "UInt", 8)
             || DllCall("IsClipboardFormatAvailable", "UInt", 17)) {
                isImageOnly := true
                return ""
            }
            trimmed := Trim(g_LastCopiedText, " `t`r`n")
        }

        if (trimmed == "")
            return ""

        keyword := RegExReplace(trimmed, "[\r\n\t]+", " ")
        keyword := RegExReplace(keyword, "\s{2,}", " ")
        keyword := Trim(keyword, " ")

        if (StrLen(keyword) > 200)
            keyword := SubStr(keyword, 1, 200)

        return keyword
    }

    ; --- 解析用于普通网页窗口打开的浏览器可执行路径 (Chrome 优先，Edge 兜底) ---
    static ResolveBrowserExe() {
        global PATH_Chrome, PATH_Edge
        if (IsSet(PATH_Chrome) && PATH_Chrome != "" && FileExist(PATH_Chrome))
            return PATH_Chrome

        chromeCandidates := [
            EnvGet("LOCALAPPDATA") "\Google\Chrome\Application\chrome.exe",
            A_ProgramFiles "\Google\Chrome\Application\chrome.exe",
            EnvGet("ProgramFiles(x86)") "\Google\Chrome\Application\chrome.exe"
        ]
        for p in chromeCandidates {
            if (p != "" && FileExist(p))
                return p
        }

        if (IsSet(PATH_Edge) && PATH_Edge != "" && FileExist(PATH_Edge))
            return PATH_Edge

        return "chrome.exe"
    }

    ; --- 拼接多站点命令行 URL 参数 (同一个窗口多标签打开) ---
    static BuildUrlArgs(encodedQuery := "") {
        urlArgs := ""
        for site in this.GetSites() {
            targetUrl := (encodedQuery != "")
                ? StrReplace(site.searchUrl, "{q}", encodedQuery)
                : site.homeUrl
            urlArgs .= ' "' . targetUrl . '"'
        }
        return urlArgs
    }

    ; --- 内部方法：使用普通浏览器新窗口 (--new-window，不加 --app) 同时打开全部站点 ---
    static OpenSitesWindow(encodedQuery := "", keyword := "", fromEmptyClip := false) {
        browserExe := this.ResolveBrowserExe()
        urlArgs := this.BuildUrlArgs(encodedQuery)
        newWinFlag := InStr(browserExe, "firefox.exe") ? "-new-window" : "--new-window"

        try {
            Run('"' . browserExe . '" ' . newWinFlag . urlArgs)
            if (encodedQuery != "") {
                preview := (StrLen(keyword) > 28) ? (SubStr(keyword, 1, 28) . "…") : keyword
                SysUtils.ShowTip("🎬 影视搜索（酷播 + Vidhub）：" . preview, 1600)
            } else {
                tipMsg := fromEmptyClip
                    ? "🎬 剪贴板为空，已打开酷播 & Vidhub 首页"
                    : "🎬 已打开酷播 & Vidhub 首页"
                SysUtils.ShowTip(tipMsg, 1600)
            }
        } catch as err {
            SysUtils.ShowTip("❌ 启动浏览器打开影视站点失败：" . err.Message, 2200)
        }
    }

    ; --- 右键入口：直接打开酷播 & Vidhub 首页 ---
    static OpenHome(*) {
        RadialCluster.HideAll()

        if (this.isBusy)
            return

        this.isBusy := true
        try {
            this.OpenSitesWindow("", "", false)
        } finally {
            this.isBusy := false
        }
    }

    ; --- 左键主调度入口：在同一个普通浏览器新窗口同时搜索酷播 + Vidhub ---
    static Execute(*) {
        RadialCluster.HideAll()

        if (this.isBusy)
            return

        isImageOnly := false
        keyword := this.ExtractSearchKeyword(&isImageOnly)
        if (keyword == "" && isImageOnly) {
            SysUtils.ShowTip("⚠️ 当前剪贴板为图片，无可用搜索文本", 1500)
            return
        }

        this.isBusy := true
        try {
            if (keyword == "") {
                this.OpenSitesWindow("", "", true)
                return
            }

            encoded := SysUtils.UriEncode(keyword)
            this.OpenSitesWindow(encoded, keyword, false)
        } finally {
            this.isBusy := false
        }
    }
}

; ==============================================================================
;           【全局悬浮图标回调入口】
; ==============================================================================
TriggerKuboSearch(*) => KuboSearch.Execute()
TriggerKuboHome(*)   => KuboSearch.OpenHome()
````

---

### 56. `Z-Modules\browser\PcbSearch.ahk`

* **文件名**：`PcbSearch.ahk`
* **相对路径**：`Z-Modules\browser\PcbSearch.ahk`
* **绝对路径**：`C:\Users\raymond\Desktop\Hotkey-R\Z-Modules\browser\PcbSearch.ahk`
* **文件类型**：AutoHotkey 脚本 (`.ahk`)
* **代码行数**：114 行

````autohotkey
#Requires AutoHotkey v2.0
; ==============================================================================
; 文件: Z-Modules\browser\PcbSearch.ahk
; 说明: TI 参考设计库 (pcb.png) 独立普通浏览器窗口搜索模块
;       统一使用无 famid 过滤的全品类搜索：#search?keyword={q}
; ==============================================================================

class PcbSearch {
    static isBusy := false

    ; --- 提取剪贴板 / 最近划词文本 (兼容多行收敛与图片剪贴板拦截) ---
    static ExtractSearchKeyword(&isImageOnly := false) {
        global g_LastCopiedText
        isImageOnly := false

        rawClip := SysUtils.SafeGetClipboard()
        trimmed := Trim(rawClip, " `t`r`n")

        if (trimmed == "") {
            if (DllCall("IsClipboardFormatAvailable", "UInt", 2)
             || DllCall("IsClipboardFormatAvailable", "UInt", 8)
             || DllCall("IsClipboardFormatAvailable", "UInt", 17)) {
                isImageOnly := true
                return ""
            }
            trimmed := Trim(g_LastCopiedText, " `t`r`n")
        }

        if (trimmed == "")
            return ""

        keyword := RegExReplace(trimmed, "[\r\n\t]+", " ")
        keyword := RegExReplace(keyword, "\s{2,}", " ")
        keyword := Trim(keyword, " ")

        if (StrLen(keyword) > 200)
            keyword := SubStr(keyword, 1, 200)

        return keyword
    }

    ; --- 解析用于普通网页窗口打开的浏览器可执行路径 (Chrome 优先，Edge 兜底) ---
    static ResolveBrowserExe() {
        global PATH_Chrome, PATH_Edge
        if (IsSet(PATH_Chrome) && PATH_Chrome != "" && FileExist(PATH_Chrome))
            return PATH_Chrome

        chromeCandidates := [
            EnvGet("LOCALAPPDATA") "\Google\Chrome\Application\chrome.exe",
            A_ProgramFiles "\Google\Chrome\Application\chrome.exe",
            EnvGet("ProgramFiles(x86)") "\Google\Chrome\Application\chrome.exe"
        ]
        for p in chromeCandidates {
            if (p != "" && FileExist(p))
                return p
        }

        if (IsSet(PATH_Edge) && PATH_Edge != "" && FileExist(PATH_Edge))
            return PATH_Edge

        return "chrome.exe"
    }

    ; --- 构建 TI 参考设计搜索 URL (UTF-8 URL 编码，无 famid 过滤) ---
    static BuildSearchUrl(keyword) {
        global URL_TiRefDesign, URL_TiRefDesignSearch
        encoded := SysUtils.UriEncode(keyword)

        if (IsSet(URL_TiRefDesignSearch) && URL_TiRefDesignSearch != "")
            return StrReplace(URL_TiRefDesignSearch, "{q}", encoded)

        baseUrl := (IsSet(URL_TiRefDesign) && URL_TiRefDesign != "")
            ? URL_TiRefDesign
            : "https://www.ti.com.cn/cn/reference-designs/index.html"
        return baseUrl . "#search?keyword=" . encoded
    }

    ; --- 主调度入口：始终使用普通浏览器新窗口 (--new-window，不加 --app) 打开 ---
    static Execute(*) {
        RadialCluster.HideAll()

        if (this.isBusy)
            return

        isImageOnly := false
        keyword := this.ExtractSearchKeyword(&isImageOnly)
        if (keyword == "") {
            SysUtils.ShowTip(isImageOnly ? "⚠️ 当前剪贴板为图片，无可用搜索文本" : "⚠️ 剪贴板中无有效搜索文本", 1500)
            return
        }

        this.isBusy := true
        try {
            targetUrl := this.BuildSearchUrl(keyword)
            browserExe := this.ResolveBrowserExe()

            try {
                Run('"' . browserExe . '" --new-window "' . targetUrl . '"')
                preview := (StrLen(keyword) > 28) ? (SubStr(keyword, 1, 28) . "…") : keyword
                SysUtils.ShowTip("🔧 TI 参考设计：" . preview, 1500)
            } catch as err {
                SysUtils.ShowTip("❌ 启动浏览器打开 TI 参考设计失败：" . err.Message, 2200)
            }
        } finally {
            this.isBusy := false
        }
    }
}

; ==============================================================================
;           【全局悬浮图标回调入口】
; ==============================================================================
TriggerPcbSearch(*)    => PcbSearch.Execute()
TriggerPcbSearchAll(*) => PcbSearch.Execute()  ; 兼容 RadialCluster.ahk 旧右键绑定，避免未改该文件时报错
````

---

### 57. `Z-Modules\browser\SemiconductorSearch.ahk`

* **文件名**：`SemiconductorSearch.ahk`
* **相对路径**：`Z-Modules\browser\SemiconductorSearch.ahk`
* **绝对路径**：`C:\Users\raymond\Desktop\Hotkey-R\Z-Modules\browser\SemiconductorSearch.ahk`
* **文件类型**：AutoHotkey 脚本 (`.ahk`)
* **代码行数**：355 行

````autohotkey
#Requires AutoHotkey v2.0
; ==============================================================================
; 文件: Z-Modules\browser\SemiconductorSearch.ahk
; 说明: 硬件工程师专属元器件与芯片资料多站点普通窗口聚合搜索
;       顺序: 立创商城 (第 1 优先展示) -> 半导小芯 (第 2) -> 金山文档 (第 3 固定页面)
; ==============================================================================

class SemiconductorSearch {
    static focusTimerFn       := ""
    static focusDeadline      := 0
    static focusExeName       := ""
    static focusExisting      := Map()
    static focusTargetHwnd    := 0
    static focusVerifyCount   := 0
    static focusNextCheck     := 0
    static focusExpectedTabs  := 3

    ; --- 返回需要在一个普通浏览器窗口中同时打开的硬件资料站点列表 ---
    ; {q} 会被替换为 URL 编码后的剪贴板关键词；不含 {q} 的网址 (如金山文档) 直接打开固定页面
    static GetSites() {
        global URL_Semiee, URL_Szlcsc, URL_SemiconductorKdocs
        szlcscHome := (IsSet(URL_Szlcsc) && URL_Szlcsc != "") ? URL_Szlcsc : "https://www.szlcsc.com/"
        semieeHome := (IsSet(URL_Semiee) && URL_Semiee != "") ? URL_Semiee : "https://www.semiee.com/"
        kdocsUrl   := (IsSet(URL_SemiconductorKdocs) && URL_SemiconductorKdocs != "")
            ? URL_SemiconductorKdocs
            : "https://www.kdocs.cn/l/chiA9neXsr1C"

        return [
            {
                name: "立创商城",
                searchUrl: "https://so.szlcsc.com/global.html?k={q}",
                homeUrl: szlcscHome
            },
            {
                name: "半导小芯",
                searchUrl: "https://www.semiee.com/search?searchModel={q}",
                homeUrl: semieeHome
            },
            {
                name: "金山文档",
                searchUrl: kdocsUrl,
                homeUrl: kdocsUrl
            }
        ]
    }

    ; --- 获取并清洗剪贴板搜索关键词 ---
    static GetSearchQuery() {
        global g_LastCopiedText
        rawText := Trim(SysUtils.SafeGetClipboard(), " `t`r`n")
        if (rawText == "" && IsSet(g_LastCopiedText) && g_LastCopiedText != "") {
            rawText := Trim(g_LastCopiedText, " `t`r`n")
        }
        ; 将多行换行与连续空白归一化为单个空格，避免型号换行导致 URL 异常
        cleanText := RegExReplace(rawText, "\s+", " ")
        return Trim(cleanText)
    }

    ; --- 解析普通桌面浏览器可执行文件路径 ---
    static ResolveBrowserExe() {
        global PATH_Chrome, PATH_Edge
        if (IsSet(PATH_Chrome) && PATH_Chrome != "" && FileExist(PATH_Chrome))
            return PATH_Chrome

        candidates := [
            EnvGet("LOCALAPPDATA") "\Google\Chrome\Application\chrome.exe",
            EnvGet("ProgramFiles") "\Google\Chrome\Application\chrome.exe",
            EnvGet("ProgramFiles(x86)") "\Google\Chrome\Application\chrome.exe",
            (IsSet(PATH_Edge) ? PATH_Edge : ""),
            EnvGet("ProgramFiles(x86)") "\Microsoft\Edge\Application\msedge.exe",
            EnvGet("ProgramFiles") "\Microsoft\Edge\Application\msedge.exe"
        ]
        for p in candidates {
            if (p != "" && FileExist(p))
                return p
        }
        return ""
    }

    ; --- 采集目标浏览器的顶层窗口句柄集合 (用于差集锁定新窗口) ---
    static GetBrowserTopWindows(exeName, isBaseline := false) {
        winMap := Map()
        if (exeName == "")
            return winMap

        targetCls := InStr(StrLower(exeName), "firefox") ? "MozillaWindowClass" : "Chrome_WidgetWin_1"
        try {
            for hwnd in WinGetList("ahk_exe " . exeName) {
                if !WinExist("ahk_id " . hwnd)
                    continue
                cls := ""
                try cls := WinGetClass("ahk_id " . hwnd)
                if (cls != targetCls)
                    continue

                if (!isBaseline) {
                    if !DllCall("User32\IsWindowVisible", "Ptr", hwnd)
                        continue
                    owner := DllCall("User32\GetWindow", "Ptr", hwnd, "UInt", 4, "Ptr")
                    if (owner != 0)
                        continue
                    w := 0, h := 0
                    try WinGetPos(,, &w, &h, "ahk_id " . hwnd)
                    if (w < 200 || h < 150)
                        continue
                }
                winMap[hwnd] := true
            }
        }
        return winMap
    }

    ; --- 停止标签页焦点校验定时器并重置状态 ---
    static StopFocusTimer() {
        if (this.focusTimerFn != "")
            try SetTimer(this.focusTimerFn, 0)
        this.focusDeadline     := 0
        this.focusExeName      := ""
        this.focusExisting     := Map()
        this.focusTargetHwnd   := 0
        this.focusVerifyCount  := 0
        this.focusNextCheck    := 0
        this.focusExpectedTabs := 3
    }

    ; --- 启动非阻塞轮询，确保新建 Chromium 窗口优先展示第 1 个标签页 (立创商城) ---
    static StartFocusFirstTab(exeName, existingHwnds, expectedTabCount := 3) {
        if (exeName == "" || InStr(StrLower(exeName), "firefox"))
            return
        this.StopFocusTimer()
        this.focusExeName      := exeName
        this.focusExisting     := existingHwnds
        this.focusDeadline     := A_TickCount + 6000
        this.focusTargetHwnd   := 0
        this.focusVerifyCount  := 0
        this.focusNextCheck    := 0
        this.focusExpectedTabs := Max(2, expectedTabCount)
        if (this.focusTimerFn == "")
            this.focusTimerFn := () => SemiconductorSearch.PollAndFocusFirstTab()
        SetTimer(this.focusTimerFn, 100)
    }

    static PollAndFocusFirstTab() {
        if (this.focusDeadline == 0 || A_TickCount >= this.focusDeadline) {
            this.StopFocusTimer()
            return
        }

        if (!this.focusTargetHwnd) {
            curWins := this.GetBrowserTopWindows(this.focusExeName, false)
            for hwnd, _ in curWins {
                if !this.focusExisting.Has(hwnd) {
                    this.focusTargetHwnd := hwnd
                    break
                }
            }
            if (!this.focusTargetHwnd)
                return
        }

        if !WinExist("ahk_id " . this.focusTargetHwnd) {
            this.StopFocusTimer()
            return
        }

        if (this.focusNextCheck > 0 && A_TickCount < this.focusNextCheck)
            return

        tabCount := 0
        if this.SelectFirstTabViaUia(this.focusTargetHwnd, &tabCount) {
            if (tabCount >= this.focusExpectedTabs || A_TickCount >= this.focusDeadline - 2000) {
                this.focusVerifyCount++
                if (this.focusVerifyCount >= 2) {
                    this.StopFocusTimer()
                    return
                }
            }
            ; 约 350ms 后复检一次，防止后续标签页创建完毕时短暂抢占焦点
            this.focusNextCheck := A_TickCount + 350
        }
    }

    ; --- 通过 Windows UIA 静默选中立创商城标签页 (不发送 Ctrl+1，避免触发 PixPin 截图热键) ---
    static SelectFirstTabViaUia(hwnd, &tabCount) {
        tabCount := 0
        if (!hwnd || !WinExist("ahk_id " . hwnd))
            return false
        if (!IsSet(PwaUiaHelper))
            return false

        try {
            uia := PwaUiaHelper.CreateUia()
            if (!uia)
                return false

            pRoot := 0
            ComCall(6, uia, "Ptr", hwnd, "Ptr*", &pRoot) ; ElementFromHandle
            if (!pRoot)
                return false

            try {
                pTabStrip := PwaUiaHelper.FindUiaElementByClassName(uia, pRoot, "TabStrip")
                if (!pTabStrip)
                    return false

                try {
                    ; UIA_ControlTypePropertyId (30003) == UIA_TabItemControlTypeId (50019)
                    pCondTab := PwaUiaHelper.CreateIntCondition(uia, 30003, 50019)
                    if (!pCondTab)
                        return false

                    try {
                        pArr := 0
                        ; TreeScope_Descendants = 4
                        ComCall(6, pTabStrip, "Int", 4, "Ptr", pCondTab, "Ptr*", &pArr)
                        if (!pArr)
                            return false

                        try {
                            len := 0
                            ComCall(3, pArr, "Int*", &len)
                            tabCount := len
                            if (len < 2)
                                return false

                            pMatchedTab  := 0
                            pLeftmostTab := 0
                            minLeft      := 0x7FFFFFFF
                            minTop       := 0x7FFFFFFF

                            try {
                                Loop len {
                                    pTab := 0
                                    ComCall(4, pArr, "Int", A_Index - 1, "Ptr*", &pTab)
                                    if (!pTab)
                                        continue

                                    keepTab := false
                                    try {
                                        tabName := PwaUiaHelper.ReadUiaStringProp(pTab, 30005) ; UIA_NamePropertyId
                                        if (!pMatchedTab && tabName != "" && RegExMatch(tabName, "i)(立创|szlcsc|lcsc)")) {
                                            pMatchedTab := pTab
                                            keepTab := true
                                        }

                                        rectBuf := Buffer(16, 0)
                                        if (ComCall(43, pTab, "Ptr", rectBuf) == 0) {
                                            rL := NumGet(rectBuf, 0, "Int")
                                            rT := NumGet(rectBuf, 4, "Int")
                                            rR := NumGet(rectBuf, 8, "Int")
                                            ; 兼容横排标签栏 (比较 left) 与竖排标签栏 (同 left 时比较 top)
                                            if (rR > rL && (rL < minLeft || (rL == minLeft && rT < minTop))) {
                                                minLeft := rL
                                                minTop  := rT
                                                if (pLeftmostTab && pLeftmostTab != pMatchedTab)
                                                    ObjRelease(pLeftmostTab)
                                                pLeftmostTab := pTab
                                                keepTab := true
                                            }
                                        }
                                    } finally {
                                        if (!keepTab)
                                            ObjRelease(pTab)
                                    }
                                }

                                ; 优先选中标题/地址匹配立创商城的标签页，否则兜底选中第 1 个标签页
                                pTargetTab := pMatchedTab ? pMatchedTab : pLeftmostTab
                                if (!pTargetTab)
                                    return false

                                ; UIA_SelectionItemPatternId = 10010
                                pSelItem := 0
                                try ComCall(16, pTargetTab, "Int", 10010, "Ptr*", &pSelItem)
                                if (!pSelItem)
                                    return false

                                try {
                                    isSelected := 0
                                    try ComCall(6, pSelItem, "Int*", &isSelected) ; get_CurrentIsSelected
                                    if (!isSelected)
                                        ComCall(3, pSelItem) ; Select()
                                    return true
                                } finally {
                                    ObjRelease(pSelItem)
                                }
                            } finally {
                                if (pMatchedTab && pMatchedTab != pLeftmostTab)
                                    ObjRelease(pMatchedTab)
                                if (pLeftmostTab)
                                    ObjRelease(pLeftmostTab)
                            }
                        } finally {
                            ObjRelease(pArr)
                        }
                    } finally {
                        ObjRelease(pCondTab)
                    }
                } finally {
                    ObjRelease(pTabStrip)
                }
            } finally {
                ObjRelease(pRoot)
            }
        } catch {
            return false
        }
    }

    ; --- 在单个普通浏览器窗口中打开全部配置网页并执行搜索 ---
    static SearchFromClipboard(*) {
        RadialCluster.HideAll()

        browserExe := this.ResolveBrowserExe()
        if (browserExe == "") {
            SysUtils.ShowTip("❌ 未找到可用的 Chrome / Edge 浏览器", -2200)
            return
        }

        query := this.GetSearchQuery()
        encodedQuery := (query != "") ? SysUtils.UriEncode(query) : ""

        sites := this.GetSites()
        urlArgs := ""
        for site in sites {
            targetUrl := (encodedQuery != "")
                ? StrReplace(site.searchUrl, "{q}", encodedQuery)
                : site.homeUrl
            urlArgs .= ' "' . targetUrl . '"'
        }

        SplitPath(browserExe, &exeName)
        isFirefox := InStr(StrLower(exeName), "firefox")
        existingHwnds := isFirefox ? Map() : this.GetBrowserTopWindows(exeName, true)
        newWinFlag := isFirefox ? "-new-window" : "--new-window"

        try {
            Run('"' . browserExe . '" ' . newWinFlag . urlArgs)
            if (!isFirefox)
                this.StartFocusFirstTab(exeName, existingHwnds, sites.Length)
            if (query != "") {
                preview := (StrLen(query) > 28) ? (SubStr(query, 1, 28) . "...") : query
                SysUtils.ShowTip("🔌 硬件资料检索（立创优先）：" . preview, 1600)
            } else {
                SysUtils.ShowTip("🔌 已打开立创商城、半导小芯 & 金山文档", 1600)
            }
        } catch as err {
            this.StopFocusTimer()
            SysUtils.ShowTip("❌ 打开硬件检索窗口失败：" . err.Message, -2200)
        }
    }
}

; 供 RadialCluster 与 PinnedClusterManager 调用的全局触发入口
TriggerSemiconductorSearch(*) => SemiconductorSearch.SearchFromClipboard()
````

---

### 58. `Z-Modules\code-pack\code_pack_config.json`

* **文件名**：`code_pack_config.json`
* **相对路径**：`Z-Modules\code-pack\code_pack_config.json`
* **绝对路径**：`C:\Users\raymond\Desktop\Hotkey-R\Z-Modules\code-pack\code_pack_config.json`
* **文件类型**：JSON 配置文件 (`.json`)
* **代码行数**：13 行

````json
{
  "transparency": 20,
  "always_on_top": true,
  "auto_copy_file": true,
  "toast_enabled": true,
  "scan_all_text": false,
  "reveal_prompt": false,
  "include_dir_tree": true,
  "include_image_index": true,
  "output_dir": "C:\\Users\\raymond\\Desktop",
  "window_width": 916,
  "window_height": 703
}
````

---

### 59. `Z-Modules\code-pack\codes_pack.py`

* **文件名**：`codes_pack.py`
* **相对路径**：`Z-Modules\code-pack\codes_pack.py`
* **绝对路径**：`C:\Users\raymond\Desktop\Hotkey-R\Z-Modules\code-pack\codes_pack.py`
* **文件类型**：Python 脚本 (`.py`)
* **代码行数**：187 行

````python
# -*- coding: utf-8 -*-
"""
CodeContext 启动入口

用法:
  python codes_pack.py                        # 启动工作台，默认工作区为真实桌面
  python codes_pack.py D:\\MyProject          # 指定 Root 工作区基准目录
  python codes_pack.py --import D:\\MyProject # 指定工作区并立即扫描导入该目录
  python codes_pack.py a.py b.py              # 自动将传入的文件导入列表
"""

from __future__ import annotations

import faulthandler
import sys
import traceback
from pathlib import Path

# 启用 faulthandler，便于在控制台调试时捕获 C 层段错误/访问冲突堆栈
try:
    if sys.stderr is not None and hasattr(sys.stderr, "fileno"):
        faulthandler.enable(file=sys.stderr, all_threads=True)
except Exception:
    pass

# 确保无论从哪个工作目录启动（如 AHK / run.vbs / 快捷方式），模块导入都能正确解析
SCRIPT_DIR = Path(__file__).resolve().parent
if str(SCRIPT_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPT_DIR))


def _show_fatal_error(message: str, title: str = "CodeContext 启动失败") -> None:
    """致命错误时的控制台 + Windows 弹窗提示（run.vbs 静默模式下也可见）"""
    try:
        if sys.stderr is not None:
            print(message, file=sys.stderr, flush=True)
    except Exception:
        pass
    if sys.platform == "win32":
        try:
            import ctypes
            ctypes.windll.user32.MessageBoxW(None, message, title, 0x10)
        except Exception:
            pass


def _log_info(message: str) -> None:
    try:
        if sys.stdout is not None:
            print(message, flush=True)
    except Exception:
        pass


def parse_startup_args(argv: list[str]) -> tuple[Path, list[Path]]:
    """
    解析启动参数:
    - 无参数: project_root=真实桌面, initial_imports=[]
    - 传入文件: 自动把文件加入导入列表，基准目录取首个文件的父目录
    - 传入目录: 设为 project_root；如携带 --import / -i，则一并递归扫描导入
    """
    force_import = False
    raw_paths: list[Path] = []

    for arg in argv[1:]:
        cleaned = str(arg).strip().strip('"\'')
        if not cleaned:
            continue
        if cleaned in ("--import", "-i"):
            force_import = True
            continue
        candidate = Path(cleaned)
        if candidate.exists():
            raw_paths.append(candidate.resolve())

    if not raw_paths:
        from modules.win_utils import get_desktop_path
        return get_desktop_path(), []

    first = raw_paths[0]
    project_root = first if first.is_dir() else first.parent

    if force_import:
        return project_root, raw_paths

    # 未带 --import 时：仅自动导入直接传入的文件，目录作为 Root 工作区（兼容旧版 AHK 参数习惯）
    file_imports = [p for p in raw_paths if p.is_file()]
    return project_root, file_imports


def main() -> None:
    # 1. 加载 Qt 兼容层
    try:
        from modules.qt_compat import QT_BINDING, QApplication, Qt, run_qt_app
    except ImportError as exc:
        top_mod = (getattr(exc, "name", "") or "").split(".")[0]
        if top_mod in ("PySide6", "PyQt6", "PyQt5"):
            _show_fatal_error(
                "缺少 Qt 运行依赖，无法启动 CodeContext。\n\n"
                f"错误详情: {exc}\n\n"
                "请安装以下任意一种 Qt 绑定:\n"
                "  pip install PySide6\n"
                "  (或 PyQt6 / PyQt5)"
            )
        else:
            _show_fatal_error(
                "本地模块导入失败，请检查 modules/ 目录与文件名。\n\n"
                f"当前启动目录: {SCRIPT_DIR}\n"
                f"错误详情: {exc}"
            )
        sys.exit(1)
    except Exception:
        tb = traceback.format_exc()
        _show_fatal_error(
            "加载 Qt 兼容层时发生语法或运行时异常：\n\n"
            f"当前启动目录: {SCRIPT_DIR}\n\n{tb}"
        )
        sys.exit(1)

    # 2. 加载本地模块与主窗口包（捕获全部 Exception，防止 SyntaxError 等被 run.vbs 吞掉）
    try:
        from modules.config import APP_NAME, load_app_config
        from modules.theme import build_app_icon
        from modules.win_utils import is_process_elevated
        from widgets.main_Windows import CodePackMainWindow
    except ImportError as exc:
        _show_fatal_error(
            "本地模块导入失败，请检查 modules/ 与 widgets/main_Windows/ 目录下的文件是否完整且拼写正确。\n\n"
            f"当前启动目录: {SCRIPT_DIR}\n"
            f"错误详情: {exc}"
        )
        sys.exit(1)
    except Exception:
        tb = traceback.format_exc()
        _show_fatal_error(
            "导入本地模块时发生异常（可能是文件截断或语法错误）：\n\n"
            f"当前启动目录: {SCRIPT_DIR}\n\n{tb}"
        )
        sys.exit(1)

    # 3. 创建应用并进入事件循环
    try:
        elevated = is_process_elevated()
        _log_info(f"[INFO] Qt Binding : {QT_BINDING}")
        _log_info(f"[INFO] Elevated   : {elevated}")

        # 仅在 Qt 5 (PyQt5) 下显式开启 High DPI 属性；
        # Qt 6 (PySide6 / PyQt6) 默认已启用 DPI_AWARENESS_CONTEXT_PER_MONITOR_AWARE_V2。
        if QT_BINDING == "PyQt5":
            for attr_name in ("AA_EnableHighDpiScaling", "AA_UseHighDpiPixmaps"):
                attr = getattr(Qt, attr_name, None)
                if attr is not None:
                    QApplication.setAttribute(attr, True)

        app = QApplication(sys.argv)
        app.setApplicationName(APP_NAME)
        app.setWindowIcon(build_app_icon())
        app.setStyle("Fusion")

        project_root, initial_imports = parse_startup_args(sys.argv)
        cfg = load_app_config()

        _log_info(f"[INFO] Root Dir   : {project_root}")
        _log_info(f"[INFO] Drop Mode  : {'WM_DROPFILES (elevated)' if elevated else 'Qt OLE'}")

        window = CodePackMainWindow(
            project_root=project_root,
            initial_imports=initial_imports,
            config=cfg,
        )
        window.show()
        _log_info("[INFO] Main window shown, entering Qt event loop...")
        exit_code = run_qt_app(app)
        _log_info(f"[INFO] Event loop exited with code {exit_code}")
        sys.exit(exit_code)
    except Exception:
        tb = traceback.format_exc()
        _show_fatal_error(
            "CodeContext 运行时发生未捕获异常：\n\n"
            f"{tb}",
            title="CodeContext 运行错误",
        )
        sys.exit(1)


if __name__ == "__main__":
    main()
````

---

### 60. `Z-Modules\code-pack\run.vbs`

* **文件名**：`run.vbs`
* **相对路径**：`Z-Modules\code-pack\run.vbs`
* **绝对路径**：`C:\Users\raymond\Desktop\Hotkey-R\Z-Modules\code-pack\run.vbs`
* **文件类型**：VBScript 脚本 (`.vbs`)
* **代码行数**：132 行

````vbscript
Option Explicit
Dim ws, fso, currentDir, folder, file
Dim pyFileCount, pyFiles(), i, targetPy
Dim promptText, userInput, chosenIdx
Dim argStr, argIdx, rawArg, customPy, customPyName, cmdLine

Set ws = CreateObject("WScript.Shell")
Set fso = CreateObject("Scripting.FileSystemObject")

' 1. 获取当前脚本所在绝对目录
currentDir = fso.GetParentFolderName(WScript.ScriptFullName)
ws.CurrentDirectory = currentDir

' 2. 统计当前目录下的 .py 文件数量
Set folder = fso.GetFolder(currentDir)
pyFileCount = 0

For Each file In folder.Files
    If LCase(fso.GetExtensionName(file.Name)) = "py" Then
        pyFileCount = pyFileCount + 1
    End If
Next

' 3. 校验并选择入口脚本
If pyFileCount = 0 Then
    MsgBox "No Python (.py) scripts found in the current folder!", vbCritical, "Launch Error"
    WScript.Quit
ElseIf pyFileCount = 1 Then
    ' 唯一脚本直接运行
    For Each file In folder.Files
        If LCase(fso.GetExtensionName(file.Name)) = "py" Then
            targetPy = file.Name
            Exit For
        End If
    Next
Else
    ' 多个脚本弹窗询问序号
    ReDim pyFiles(pyFileCount)
    promptText = "Multiple Python scripts found. Enter the index to launch:" & vbCrLf & vbCrLf
    
    i = 1
    For Each file In folder.Files
        If LCase(fso.GetExtensionName(file.Name)) = "py" Then
            pyFiles(i) = file.Name
            promptText = promptText & "[" & i & "] " & file.Name & vbCrLf
            i = i + 1
        End If
    Next

    Do
        userInput = InputBox(promptText, "Select Python Script", "1")
        If userInput = "" Then WScript.Quit
        
        If IsNumeric(userInput) Then
            chosenIdx = CInt(userInput)
            If chosenIdx >= 1 And chosenIdx <= pyFileCount Then
                targetPy = pyFiles(chosenIdx)
                Exit Do
            End If
        End If
        MsgBox "Invalid index! Please enter a valid number.", vbExclamation, "Prompt"
    Loop
End If

' 4. 解析并转发命令行参数：
'    - 提取 AHK 传入的 --ahk-py=<路径>（不传给 codes_pack.py，兼容降权后无法继承进程环境变量的场景）
'    - 其余参数（如资源管理器当前目录、--import 等）按原顺序安全转义并转发
argStr = ""
customPy = ""
For argIdx = 0 To WScript.Arguments.Count - 1
    rawArg = CStr(WScript.Arguments(argIdx))
    If LCase(Left(rawArg, 9)) = "--ahk-py=" Then
        customPy = Trim(Mid(rawArg, 10))
        If Len(customPy) >= 2 And Left(customPy, 1) = """" And Right(customPy, 1) = """" Then
            customPy = Mid(customPy, 2, Len(customPy) - 2)
        End If
    Else
        argStr = argStr & " " & QuoteWinArg(rawArg)
    End If
Next

' 若命令行未指定，回退读取进程环境变量（兼容外部脚本直接通过环境变量指定）
If customPy = "" Then
    customPy = Trim(ws.Environment("Process")("HOTKEYR_CODEPACK_PYTHON"))
End If

' 5. 优先使用有效 pythonw/pyw 直启（无 cmd 闪窗、规避 PATH 中精简版 Python 劫持）
'    独立双击 run.vbs 运行时自动回退至默认 python 静默执行，绝不生成 log 文件
If customPy <> "" And fso.FileExists(customPy) Then
    customPyName = LCase(fso.GetFileName(customPy))
    If InStr(customPyName, "pythonw") > 0 Or InStr(customPyName, "pyw") > 0 Then
        cmdLine = QuoteWinArg(customPy) & " " & QuoteWinArg(targetPy) & argStr
        ws.Run cmdLine, 0, False
    Else
        cmdLine = "cmd /c """ & QuoteWinArg(customPy) & " " & QuoteWinArg(targetPy) & argStr & " > nul 2>&1"""
        ws.Run cmdLine, 0, False
    End If
Else
    cmdLine = "cmd /c python " & QuoteWinArg(targetPy) & argStr & " > nul 2>&1"
    ws.Run cmdLine, 0, False
End If

Set folder = Nothing
Set fso = Nothing
Set ws = Nothing

' 按 Windows CommandLineToArgvW 规则转义反斜杠与双引号，避免 "C:\" 吞掉闭合引号
Function QuoteWinArg(val)
    Dim s, outStr, backslashes, idx, ch
    s = CStr(val)
    outStr = ""
    backslashes = 0
    For idx = 1 To Len(s)
        ch = Mid(s, idx, 1)
        If ch = "\" Then
            backslashes = backslashes + 1
        ElseIf ch = """" Then
            outStr = outStr & String(backslashes * 2 + 1, "\") & """"
            backslashes = 0
        Else
            If backslashes > 0 Then
                outStr = outStr & String(backslashes, "\")
                backslashes = 0
            End If
            outStr = outStr & ch
        End If
    Next
    If backslashes > 0 Then
        outStr = outStr & String(backslashes * 2, "\")
    End If
    QuoteWinArg = """" & outStr & """"
End Function
````

---

### 61. `Z-Modules\code-pack\run_test_Python.bat`

* **文件名**：`run_test_Python.bat`
* **相对路径**：`Z-Modules\code-pack\run_test_Python.bat`
* **绝对路径**：`C:\Users\raymond\Desktop\Hotkey-R\Z-Modules\code-pack\run_test_Python.bat`
* **文件类型**：Windows 批处理 (`.bat`)
* **代码行数**：75 行

````batch
@echo off
chcp 65001 >nul
cd /d "%~dp0"
setlocal enabledelayedexpansion

set "py_count=0"

:: 遍历当前目录下的所有 .py 文件并记录编号
for %%f in (*.py) do (
    set /a py_count+=1
    set "py_!py_count!=%%f"
)

:: 判断文件数量
if !py_count! equ 0 goto :no_py
if !py_count! equ 1 (
    set "target_py=!py_1!"
    goto :run_py
)

:: 存在多个 Python 文件时，进入交互选择菜单
:select_py
cls
echo ========================================================
echo 检测到当前目录下存在 !py_count! 个 Python 脚本，请选择：
echo ========================================================
for /l %%i in (1, 1, !py_count!) do (
    echo   [%%i] !py_%%i!
)
echo ========================================================
echo.

set "choice="
set /p "choice=请输入要运行的脚本序号 (1-!py_count!): "

:: 校验输入有效性
if not defined choice goto :invalid_choice
for /f "delims=0123456789" %%a in ("!choice!") do goto :invalid_choice
if !choice! lss 1 goto :invalid_choice
if !choice! gtr !py_count! goto :invalid_choice

set "target_py=!py_%choice%!"
goto :run_py

:invalid_choice
echo.
echo [错误] 输入的序号无效，按任意键重新选择...
pause >nul
goto :select_py

:run_py
echo.
echo ========================================================
echo [已选定] !target_py!
echo [运行中] 正在启动 Python 脚本...
echo ========================================================
echo.

:: 运行选定的 Python 脚本
python "!target_py!"

echo.
echo ========================================================
echo [提示] 脚本执行完毕。终端保持就绪状态，可继续输入命令。
echo ========================================================
goto :keep_terminal

:no_py
echo ========================================================
echo [错误] 当前目录下未找到任何 .py 文件！
echo ========================================================
goto :keep_terminal

:keep_terminal
cmd /k
````

---

### 62. `Z-Modules\code-pack\modules\__init__.py`

* **文件名**：`__init__.py`
* **相对路径**：`Z-Modules\code-pack\modules\__init__.py`
* **绝对路径**：`C:\Users\raymond\Desktop\Hotkey-R\Z-Modules\code-pack\modules\__init__.py`
* **文件类型**：Python 脚本 (`.py`)
* **代码行数**：9 行

````python
# -*- coding: utf-8 -*-
"""
CodeContext 核心与基础设施模块包:
- config: 配色、语言映射与 JSON 配置持久化
- qt_compat: PySide6 / PyQt6 / PyQt5 自适应兼容层
- win_utils: DPI、真实桌面、CF_HDROP 剪贴板、资源管理器定位与 Toast 通知
- packager: 混合路径导入、Trie 目录树与 Markdown 打包引擎
- theme: 双主题 QSS 生成器与矢量图标绘制
"""
````

---

### 63. `Z-Modules\code-pack\modules\config.py`

* **文件名**：`config.py`
* **相对路径**：`Z-Modules\code-pack\modules\config.py`
* **绝对路径**：`C:\Users\raymond\Desktop\Hotkey-R\Z-Modules\code-pack\modules\config.py`
* **文件类型**：Python 脚本 (`.py`)
* **代码行数**：237 行

````python
# -*- coding: utf-8 -*-
"""
全局配置、常量映射、配色体系与 JSON 持久化管理
配置文件位置: 项目根目录 / code_pack_config.json
"""

import json
from dataclasses import asdict, dataclass, fields
from pathlib import Path

APP_NAME = "CodeContext"
APP_SUBTITLE = "Hierarchy Code Pack Studio"
CONFIG_FILENAME = "code_pack_config.json"

MODULES_DIR = Path(__file__).resolve().parent
ROOT_DIR = MODULES_DIR.parent
CONFIG_FILE = ROOT_DIR / CONFIG_FILENAME

# 与 window_list_server.py 对齐的伴随通知服务端口
NOTIFICATION_PORT = 15057

# 窗口几何默认值
DEFAULT_WINDOW_WIDTH = 980
DEFAULT_WINDOW_HEIGHT = 720
MIN_WINDOW_WIDTH = 740
MIN_WINDOW_HEIGHT = 500
RESIZE_MARGIN = 12

# 透明度: 0% = 纯白实体, 1%~95% = 黑灰通透玻璃 (最低保留 5% 可见度)
DEFAULT_TRANSPARENCY = 50

# 双字体设置: Consolas 渲染英文/数字/符号，Microsoft YaHei UI 回退中文
FONT_FAMILY_PRIMARY = "Consolas"
FONT_FAMILY_CJK = "Microsoft YaHei UI"
FONT_STYLE_BASE = 'font-family: "Consolas", "Microsoft YaHei UI", monospace;'

# 统一强调色板: 黑 / 玫红 / 深橙 (参考 window_list_server.py)
PALETTE_BLACK = "#18181B"
PALETTE_BLACK_SUB = "#52525B"
PALETTE_ROSE = "#E11D48"
PALETTE_ROSE_LIGHT = "#FB7185"
PALETTE_ROSE_DEEP = "#BE123C"
PALETTE_ORANGE = "#C2410C"
PALETTE_ORANGE_LIGHT = "#FB923C"
PALETTE_ORANGE_DEEP = "#9A3412"

# 目录扫描默认忽略名单 (统一小写比对)
IGNORE_DIRS = {
    ".git",
    "node_modules",
    "dist",
    "build",
    "__pycache__",
    ".venv",
    "venv",
    ".idea",
    ".vscode",
    "target",
    "codes_pack",
    ".next",
    ".nuxt",
    "bin",
    "obj",
    ".turbo",
    "coverage",
    ".pytest_cache",
    ".mypy_cache",
}

# 常见图片资源后缀 (统一小写比对；.svg 强制仅归入图片索引，不作为代码打包)
IMAGE_EXTS = {
    ".png",
    ".jpg",
    ".jpeg",
    ".webp",
    ".gif",
    ".ico",
    ".bmp",
    ".tif",
    ".tiff",
    ".avif",
    ".svg",
}

# 扩展名 -> Markdown 代码块语言映射
LANG_MAP = {
    ".py": "python",
    ".js": "javascript",
    ".mjs": "javascript",
    ".cjs": "javascript",
    ".ts": "typescript",
    ".tsx": "tsx",
    ".jsx": "jsx",
    ".vue": "vue",
    ".svelte": "svelte",
    ".astro": "astro",
    ".html": "html",
    ".css": "css",
    ".scss": "scss",
    ".go": "go",
    ".java": "java",
    ".kt": "kotlin",
    ".kts": "kotlin",
    ".swift": "swift",
    ".cs": "csharp",
    ".php": "php",
    ".rb": "ruby",
    ".lua": "lua",
    ".dart": "dart",
    ".r": "r",
    ".c": "c",
    ".h": "c",
    ".cpp": "cpp",
    ".hpp": "cpp",
    ".rs": "rust",
    ".sql": "sql",
    ".sh": "bash",
    ".json": "json",
    ".jsonc": "jsonc",
    ".yaml": "yaml",
    ".yml": "yaml",
    ".md": "markdown",
    ".xml": "xml",
    ".toml": "toml",
    ".ini": "ini",
    ".cfg": "ini",
    ".conf": "conf",
    ".env": "dotenv",
    ".txt": "text",
    ".proto": "protobuf",
    ".graphql": "graphql",
    ".gradle": "gradle",
    ".cmake": "cmake",
    ".ahk": "autohotkey",
    ".bat": "bat",
    ".cmd": "bat",
    ".vbs": "vbscript",
    ".ps1": "powershell",
    ".reg": "ini",
}

# 无常见后缀的常见工程文件名 -> 语言映射
SPECIAL_FILENAMES = {
    "dockerfile": "dockerfile",
    "makefile": "makefile",
    "cmakelists.txt": "cmake",
    "readme": "markdown",
    "license": "text",
    ".gitignore": "gitignore",
    ".gitattributes": "text",
    ".editorconfig": "ini",
    ".env": "dotenv",
    ".env.example": "dotenv",
}


def clamp_transparency(val) -> int:
    """将透明度限制在 0% ~ 95% 区间"""
    try:
        v = int(val)
    except Exception:
        v = DEFAULT_TRANSPARENCY
    return max(0, min(95, v))


@dataclass
class AppConfig:
    transparency: int = DEFAULT_TRANSPARENCY
    always_on_top: bool = True
    auto_copy_file: bool = True
    toast_enabled: bool = True
    scan_all_text: bool = False
    reveal_prompt: bool = False
    include_dir_tree: bool = True
    include_image_index: bool = True
    output_dir: str = ""
    window_width: int = DEFAULT_WINDOW_WIDTH
    window_height: int = DEFAULT_WINDOW_HEIGHT


def load_app_config(config_path: Path = CONFIG_FILE) -> AppConfig:
    """从 JSON 读取配置，缺失或异常字段自动回退默认值"""
    cfg = AppConfig()
    if not config_path.exists():
        return cfg

    try:
        raw = json.loads(config_path.read_text(encoding="utf-8"))
        if not isinstance(raw, dict):
            return cfg

        valid_keys = {f.name for f in fields(AppConfig)}
        for key, value in raw.items():
            if key not in valid_keys:
                continue
            if key == "transparency":
                cfg.transparency = clamp_transparency(value)
            elif key in (
                "always_on_top",
                "auto_copy_file",
                "toast_enabled",
                "scan_all_text",
                "reveal_prompt",
                "include_dir_tree",
                "include_image_index",
            ):
                setattr(cfg, key, bool(value))
            elif key == "output_dir":
                cfg.output_dir = str(value).strip() if value else ""
            elif key == "window_width":
                try:
                    cfg.window_width = max(MIN_WINDOW_WIDTH, int(value))
                except Exception:
                    pass
            elif key == "window_height":
                try:
                    cfg.window_height = max(MIN_WINDOW_HEIGHT, int(value))
                except Exception:
                    pass
    except Exception:
        pass

    return cfg


def save_app_config(cfg: AppConfig, config_path: Path = CONFIG_FILE) -> bool:
    """将配置安全写入 JSON 文件"""
    try:
        data = asdict(cfg)
        data["transparency"] = clamp_transparency(cfg.transparency)
        config_path.write_text(
            json.dumps(data, indent=2, ensure_ascii=False),
            encoding="utf-8",
        )
        return True
    except Exception:
        return False
````

---

### 64. `Z-Modules\code-pack\modules\packager.py`

* **文件名**：`packager.py`
* **相对路径**：`Z-Modules\code-pack\modules\packager.py`
* **绝对路径**：`C:\Users\raymond\Desktop\Hotkey-R\Z-Modules\code-pack\modules\packager.py`
* **文件类型**：Python 脚本 (`.py`)
* **代码行数**：641 行

````python
# -*- coding: utf-8 -*-
"""
核心业务引擎 (无 GUI 依赖):
1. 混合文件/文件夹导入与跨盘符层级保留 (代码与图片独立登记)
2. 二进制检测、元数据统计与 Token 估算
3. Trie 多级目录树构建与 Markdown 混合目录树渲染 (A-Z)
4. 动态围栏 Markdown 打包、图片资产索引与序号命名
"""

import os
import re
from dataclasses import dataclass, field
from datetime import datetime
from pathlib import Path, PurePosixPath
from typing import Iterable, Optional

from modules.config import IGNORE_DIRS, IMAGE_EXTS, LANG_MAP, SPECIAL_FILENAMES

_PACK_SEQ_RE = re.compile(r"^codes_pack_(\d+)")
_IGNORE_DIRS_LOWER = {d.lower() for d in IGNORE_DIRS}
_IMAGE_EXTS_LOWER = {ext.lower() for ext in IMAGE_EXTS}


@dataclass
class CodeFileEntry:
    path: Path
    name: str
    rel_path: str
    lines: int
    size_bytes: int
    size_label: str
    chars: int
    ext: str
    included: bool = True


@dataclass
class ImageFileEntry:
    path: Path
    name: str
    rel_path: str
    size_bytes: int
    size_label: str
    ext: str


@dataclass
class TrieNode:
    name: str
    node_key: str
    dirs: dict[str, "TrieNode"] = field(default_factory=dict)
    files: list[CodeFileEntry] = field(default_factory=list)
    descendants: list[Path] = field(default_factory=list)


@dataclass
class _RenderTreeNode:
    dirs: dict[str, "_RenderTreeNode"] = field(default_factory=dict)
    items: list[tuple[str, str]] = field(default_factory=list)  # (sort_name, display_label)


@dataclass
class ImportResult:
    added_count: int = 0
    added_images_count: int = 0
    skipped_count: int = 0
    ignored_count: int = 0
    added_files: list[Path] = field(default_factory=list)
    added_images: list[Path] = field(default_factory=list)


@dataclass
class PackMetrics:
    total_files: int = 0
    included_files: int = 0
    total_images: int = 0
    total_lines: int = 0
    total_chars: int = 0
    total_bytes: int = 0
    est_tokens: int = 0
    image_bytes: int = 0


@dataclass
class PackResult:
    success: bool
    target_path: Optional[Path] = None
    file_count: int = 0
    image_count: int = 0
    total_lines: int = 0
    content_bytes: int = 0
    error: str = ""


def format_size(size_bytes: int) -> str:
    """将字节数格式化为紧凑文本"""
    if size_bytes < 1024:
        return f"{size_bytes} B"
    if size_bytes < 1024 * 1024:
        return f"{size_bytes / 1024:.1f} KB"
    return f"{size_bytes / (1024 * 1024):.2f} MB"


def is_probably_binary(path: Path, sample_size: int = 2048) -> bool:
    """采样检测文件是否包含空字节，过滤常见二进制文件"""
    try:
        with path.open("rb") as f:
            chunk = f.read(sample_size)
        return b"\x00" in chunk
    except OSError:
        return True


def is_image_file(path: Path) -> bool:
    """判断文件后缀是否属于常见图片资源（含 .svg）"""
    return path.suffix.lower() in _IMAGE_EXTS_LOWER


def detect_language(path: Path) -> str:
    """根据后缀或工程文件名推断 Markdown 代码块语言标签"""
    ext = path.suffix.lower()
    if ext in LANG_MAP:
        return LANG_MAP[ext]
    return SPECIAL_FILENAMES.get(path.name.lower(), "")


def is_supported_code_file(path: Path, scan_all_text: bool = False) -> bool:
    """判断目录扫描时是否收录该代码文件（排除图片后缀，确保 .svg 仅走索引）"""
    if is_image_file(path):
        return False
    ext = path.suffix.lower()
    name_lower = path.name.lower()
    if ext in LANG_MAP or name_lower in SPECIAL_FILENAMES:
        return not is_probably_binary(path)
    if scan_all_text:
        return not is_probably_binary(path)
    return False


def choose_markdown_fence(content: str) -> str:
    """动态计算反引号围栏长度，避免被打包的 .md 等文件破坏外层代码块"""
    matches = re.findall(r"`{3,}", content)
    if not matches:
        return "```"
    return "`" * (max(len(m) for m in matches) + 1)


def build_directory_tree_text(
    code_entries: Iterable[CodeFileEntry],
    image_entries: Iterable[ImageFileEntry] = (),
) -> str:
    """
    构建用于 Markdown 展示的 Unicode 混合目录树（目录优先、同级 A-Z）：
    - 代码文件直接显示文件名
    - 图片文件附加 [IMG, 大小] 标识
    - 自动折叠顶层单一空目录链路，避免冗余缩进
    """
    root = _RenderTreeNode()
    has_any = False

    def _insert(rel_path: str, sort_name: str, label: str) -> None:
        nonlocal has_any
        normalized = rel_path.replace("\\", "/")
        parts = [p for p in PurePosixPath(normalized).parts if p not in ("", "/", ".")]
        if not parts:
            parts = [sort_name]
        curr = root
        for folder in parts[:-1]:
            if folder not in curr.dirs:
                curr.dirs[folder] = _RenderTreeNode()
            curr = curr.dirs[folder]
        curr.items.append((sort_name, label))
        has_any = True

    for entry in code_entries:
        _insert(entry.rel_path, entry.name, entry.name)

    for img in image_entries:
        _insert(img.rel_path, img.name, f"{img.name}  [IMG, {img.size_label}]")

    if not has_any:
        return ""

    curr = root
    prefix_parts: list[str] = []
    while len(curr.dirs) == 1 and not curr.items:
        only_dir_name, only_dir_node = next(iter(curr.dirs.items()))
        prefix_parts.append(only_dir_name)
        curr = only_dir_node

    root_label = f"{'/'.join(prefix_parts)}/" if prefix_parts else "."
    lines: list[str] = [root_label]

    def _walk(node: _RenderTreeNode, prefix: str = "") -> None:
        children: list[tuple[str, str, Optional[_RenderTreeNode]]] = []
        for d_name in sorted(node.dirs.keys(), key=str.lower):
            children.append(("dir", f"{d_name}/", node.dirs[d_name]))
        for _s_name, disp in sorted(node.items, key=lambda x: (x[0].lower(), x[1].lower())):
            children.append(("file", disp, None))

        total = len(children)
        for idx, (kind, disp, sub_node) in enumerate(children):
            is_last = idx == total - 1
            connector = "└── " if is_last else "├── "
            lines.append(f"{prefix}{connector}{disp}")
            if kind == "dir" and sub_node is not None:
                ext_prefix = "    " if is_last else "│   "
                _walk(sub_node, prefix + ext_prefix)

    _walk(curr)
    return "\n".join(lines)


class CodePackagerEngine:
    def __init__(self, project_root: Path, output_dir: Path):
        self.project_root = Path(project_root).resolve()
        self.output_dir = Path(output_dir).resolve()
        self.output_dir.mkdir(parents=True, exist_ok=True)

        self.entries: dict[Path, CodeFileEntry] = {}
        self.image_entries: dict[Path, ImageFileEntry] = {}
        self.last_generated_file: Optional[Path] = None

    def set_project_root(self, new_root: Path) -> None:
        self.project_root = Path(new_root).resolve()

    def set_output_dir(self, new_dir: Path) -> None:
        resolved = Path(new_dir).resolve()
        resolved.mkdir(parents=True, exist_ok=True)
        self.output_dir = resolved

    def _is_own_pack_output(self, path: Path) -> bool:
        """避免拖入桌面等输出目录时误打包先前生成的 codes_pack_*.md"""
        try:
            return (
                path.parent.resolve() == self.output_dir
                and path.suffix.lower() == ".md"
                and _PACK_SEQ_RE.match(path.stem) is not None
            )
        except Exception:
            return False

    def _resolve_rel_path(self, file_path: Path, anchor_dir: Optional[Path] = None) -> str:
        """
        生成稳定的相对层级路径:
        1. 若位于 project_root 内，使用相对 project_root 的路径
        2. 若来自拖入的外部文件夹，保留该文件夹名称作为顶层目录，防止扁平化
        3. 独立外部文件优先用文件名，重名时逐级补全父目录
        """
        try:
            return file_path.relative_to(self.project_root).as_posix()
        except ValueError:
            pass

        if anchor_dir is not None:
            try:
                base = anchor_dir.parent if anchor_dir.parent != anchor_dir else anchor_dir
                return file_path.relative_to(base).as_posix()
            except ValueError:
                pass

        candidate = file_path.name
        existing_rels = {
            e.rel_path for p, e in self.entries.items() if p != file_path
        } | {
            e.rel_path for p, e in self.image_entries.items() if p != file_path
        }
        if candidate not in existing_rels:
            return candidate

        parent_candidate = f"{file_path.parent.name}/{file_path.name}" if file_path.parent.name else candidate
        if parent_candidate not in existing_rels:
            return parent_candidate

        return file_path.as_posix().replace(":", "")

    def _register_image(
        self,
        file_path: Path,
        anchor_dir: Optional[Path] = None,
    ) -> str:
        """
        注册单个图片资源（轻量版，仅记录路径、格式与大小，不读取文件内容）。
        返回值: "added" | "skipped" | "ignored"
        """
        try:
            resolved = file_path.resolve()
        except Exception:
            return "ignored"

        if not resolved.is_file():
            return "ignored"
        if not is_image_file(resolved):
            return "ignored"
        if resolved in self.image_entries:
            return "skipped"

        try:
            size_bytes = resolved.stat().st_size
        except OSError:
            return "ignored"

        rel_path = self._resolve_rel_path(resolved, anchor_dir=anchor_dir)
        self.image_entries[resolved] = ImageFileEntry(
            path=resolved,
            name=resolved.name,
            rel_path=rel_path,
            size_bytes=size_bytes,
            size_label=format_size(size_bytes),
            ext=resolved.suffix.lower(),
        )
        return "added"

    def _register_file(
        self,
        file_path: Path,
        anchor_dir: Optional[Path] = None,
        allow_unknown_ext: bool = False,
        scan_all_text: bool = False,
    ) -> str:
        """
        注册单个代码/文本文件。
        返回值: "added" | "skipped" | "ignored"
        """
        try:
            resolved = file_path.resolve()
        except Exception:
            return "ignored"

        if not resolved.is_file():
            return "ignored"
        if is_image_file(resolved):
            return "ignored"
        if resolved in self.entries:
            return "skipped"
        if self._is_own_pack_output(resolved):
            return "ignored"

        if allow_unknown_ext:
            if is_probably_binary(resolved):
                return "ignored"
        else:
            if not is_supported_code_file(resolved, scan_all_text=scan_all_text):
                return "ignored"

        try:
            stat = resolved.stat()
            size_bytes = stat.st_size
            content = resolved.read_text(encoding="utf-8", errors="ignore")
            lines = len(content.splitlines())
            chars = len(content)
        except Exception:
            return "ignored"

        rel_path = self._resolve_rel_path(resolved, anchor_dir=anchor_dir)
        ext = resolved.suffix.lower() if resolved.suffix else "file"

        self.entries[resolved] = CodeFileEntry(
            path=resolved,
            name=resolved.name,
            rel_path=rel_path,
            lines=lines,
            size_bytes=size_bytes,
            size_label=format_size(size_bytes),
            chars=chars,
            ext=ext,
            included=True,
        )
        return "added"

    def import_paths(
        self,
        paths: Iterable[Path],
        scan_all_text: bool = False,
    ) -> ImportResult:
        """统一处理对话框选择或拖入的任意文件与文件夹混合列表"""
        res = ImportResult()

        for item in paths:
            try:
                target = Path(item).resolve()
            except Exception:
                res.ignored_count += 1
                continue

            if not target.exists():
                res.ignored_count += 1
                continue

            if target.is_file():
                if is_image_file(target):
                    status = self._register_image(target, anchor_dir=None)
                    if status == "added":
                        res.added_images_count += 1
                        res.added_images.append(target)
                    elif status == "skipped":
                        res.skipped_count += 1
                    else:
                        res.ignored_count += 1
                else:
                    status = self._register_file(
                        target,
                        anchor_dir=None,
                        allow_unknown_ext=True,
                    )
                    if status == "added":
                        res.added_count += 1
                        res.added_files.append(target)
                    elif status == "skipped":
                        res.skipped_count += 1
                    else:
                        res.ignored_count += 1

            elif target.is_dir():
                for root_str, dirs, files in os.walk(target):
                    # 过滤忽略目录 (大小写不敏感)
                    dirs[:] = sorted(
                        (d for d in dirs if d.lower() not in _IGNORE_DIRS_LOWER),
                        key=str.lower,
                    )
                    root_path = Path(root_str)
                    for fname in sorted(files, key=str.lower):
                        f_path = root_path / fname
                        if is_image_file(f_path):
                            status = self._register_image(f_path, anchor_dir=target)
                            if status == "added":
                                res.added_images_count += 1
                                res.added_images.append(f_path.resolve())
                            elif status == "skipped":
                                res.skipped_count += 1
                            else:
                                res.ignored_count += 1
                        else:
                            status = self._register_file(
                                f_path,
                                anchor_dir=target,
                                allow_unknown_ext=False,
                                scan_all_text=scan_all_text,
                            )
                            if status == "added":
                                res.added_count += 1
                                res.added_files.append(f_path.resolve())
                            elif status == "skipped":
                                res.skipped_count += 1
                            else:
                                res.ignored_count += 1

        return res

    def build_trie(self) -> TrieNode:
        """根据当前代码 entries 构建多级目录树数据结构 (供 UI 树形视图渲染)"""
        root = TrieNode(name="", node_key="")

        for p, entry in self.entries.items():
            parts = [part for part in PurePosixPath(entry.rel_path).parts if part not in ("", "/", ".")]
            if not parts:
                parts = [entry.name]

            curr = root
            curr.descendants.append(p)
            key_acc = ""

            for folder in parts[:-1]:
                key_acc = f"{key_acc}/{folder}" if key_acc else folder
                if folder not in curr.dirs:
                    curr.dirs[folder] = TrieNode(name=folder, node_key=f"dir:{key_acc}")
                curr = curr.dirs[folder]
                curr.descendants.append(p)

            curr.files.append(entry)

        return root

    def calculate_metrics(self) -> PackMetrics:
        """计算当前已选中代码文件的行数/字符/字节/Token 估算及图片统计"""
        inc = [e for e in self.entries.values() if e.included]
        total_lines = sum(e.lines for e in inc)
        total_chars = sum(e.chars for e in inc)
        total_bytes = sum(e.size_bytes for e in inc)
        image_bytes = sum(img.size_bytes for img in self.image_entries.values())
        return PackMetrics(
            total_files=len(self.entries),
            included_files=len(inc),
            total_images=len(self.image_entries),
            total_lines=total_lines,
            total_chars=total_chars,
            total_bytes=total_bytes,
            est_tokens=int(total_chars / 3.2),
            image_bytes=image_bytes,
        )

    def calculate_next_filename(self) -> str:
        """按 codes_pack_{序号}_{月-日}_{时.分}.md 动态递增序号"""
        max_seq = 0
        for f in self.output_dir.glob("codes_pack_*.md"):
            match = _PACK_SEQ_RE.match(f.stem)
            if match:
                try:
                    seq = int(match.group(1))
                    if seq > max_seq:
                        max_seq = seq
                except ValueError:
                    pass
        now = datetime.now()
        return f"codes_pack_{max_seq + 1}_{now.strftime('%m-%d')}_{now.strftime('%H.%M')}.md"

    def find_latest_pack(self) -> Optional[Path]:
        """定位最近生成的打包文件"""
        if self.last_generated_file and self.last_generated_file.exists():
            return self.last_generated_file
        existing = sorted(
            self.output_dir.glob("codes_pack_*.md"),
            key=lambda f: f.stat().st_mtime,
            reverse=True,
        )
        return existing[0] if existing else None

    def generate_markdown_pack(
        self,
        target_path: Optional[Path] = None,
        include_dir_tree: bool = True,
        include_image_index: bool = True,
    ) -> PackResult:
        """将所有已勾选代码文件与可选的目录树、图片索引打包为单个 Markdown 文件"""
        active = [e for e in self.entries.values() if e.included]
        if not active:
            return PackResult(success=False, error="当前未勾选任何文件。")

        self.output_dir.mkdir(parents=True, exist_ok=True)
        out_path = Path(target_path) if target_path else (self.output_dir / self.calculate_next_filename())

        sorted_active = sorted(active, key=lambda e: (e.rel_path.lower(), e.name.lower()))
        sorted_images = (
            sorted(self.image_entries.values(), key=lambda e: (e.rel_path.lower(), e.name.lower()))
            if include_image_index
            else []
        )
        metrics = self.calculate_metrics()

        summary_parts = [f"{metrics.included_files} files"]
        if sorted_images:
            summary_parts.append(f"{len(sorted_images)} images")
        summary_parts.append(f"{metrics.total_lines:,} lines")
        summary_parts.append(f"~{metrics.est_tokens:,} tokens")
        summary_line = " · ".join(summary_parts)

        try:
            parts: list[str] = [
                "# Project Code Context Aggregation\n\n",
                f"- **Generated At**: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n",
                f"- **Root Workspace**: `{self.project_root.as_posix()}`\n",
                f"- **Output Location**: `{out_path.as_posix()}`\n",
                f"- **Summary**: {summary_line}\n\n",
            ]

            if include_dir_tree:
                tree_text = build_directory_tree_text(sorted_active, sorted_images)
                if tree_text:
                    tree_fence = choose_markdown_fence(tree_text)
                    parts.append("## Directory Structure\n\n")
                    parts.append(f"{tree_fence}text\n{tree_text}\n{tree_fence}\n\n")

            if include_image_index and sorted_images:
                img_total_bytes = sum(img.size_bytes for img in sorted_images)
                parts.append("## Image Assets Index\n\n")
                parts.append(f"Total: {len(sorted_images)} images · {format_size(img_total_bytes)}\n\n")
                parts.append("| # | Relative Path | Format | Size |\n")
                parts.append("|---|---------------|--------|------|\n")
                for idx, img in enumerate(sorted_images, 1):
                    fmt = img.ext.lstrip(".").upper() or "IMAGE"
                    parts.append(f"| {idx} | `{img.rel_path}` | `{fmt}` | {img.size_label} |\n")
                parts.append("\n")

            parts.append("## Included Files Index (A-Z)\n")
            for entry in sorted_active:
                parts.append(f"- `{entry.rel_path}` ({entry.lines} lines, {entry.size_label})\n")

            parts.append("\n---\n\n## Source Code Contents\n\n")

            for idx, entry in enumerate(sorted_active, 1):
                lang = detect_language(entry.path)
                try:
                    code_str = entry.path.read_text(encoding="utf-8", errors="ignore").rstrip("\n")
                except Exception as read_err:
                    code_str = f"// Read Error: {read_err}"

                fence = choose_markdown_fence(code_str)
                parts.append(f"### [{idx}] `{entry.name}`\n")
                parts.append(f"- **Relative Path**: `{entry.rel_path}`\n")
                parts.append(f"- **Physical Path**: `{entry.path.as_posix()}`\n\n")
                parts.append(f"{fence}{lang}\n{code_str}\n{fence}\n\n")

            full_content = "".join(parts)
            out_path.write_text(full_content, encoding="utf-8")
            self.last_generated_file = out_path

            return PackResult(
                success=True,
                target_path=out_path,
                file_count=len(sorted_active),
                image_count=len(sorted_images),
                total_lines=metrics.total_lines,
                content_bytes=len(full_content.encode("utf-8")),
            )
        except Exception as exc:
            return PackResult(success=False, error=str(exc))

    # -------------------- 勾选与列表操作 --------------------
    def toggle_paths(self, paths: Iterable[Path], target_state: Optional[bool] = None) -> None:
        valid = [p for p in paths if p in self.entries]
        if not valid:
            return
        if target_state is None:
            all_on = all(self.entries[p].included for p in valid)
            target_state = not all_on
        for p in valid:
            self.entries[p].included = target_state

    def select_all(self) -> None:
        for entry in self.entries.values():
            entry.included = True

    def deselect_all(self) -> None:
        for entry in self.entries.values():
            entry.included = False

    def invert_selection(self) -> None:
        for entry in self.entries.values():
            entry.included = not entry.included

    def remove_paths(self, paths: Iterable[Path]) -> int:
        removed = 0
        for p in list(paths):
            if p in self.entries:
                del self.entries[p]
                removed += 1
        return removed

    def clear_all(self) -> None:
        self.entries.clear()
        self.image_entries.clear()
````

---

### 65. `Z-Modules\code-pack\modules\qt_compat.py`

* **文件名**：`qt_compat.py`
* **相对路径**：`Z-Modules\code-pack\modules\qt_compat.py`
* **绝对路径**：`C:\Users\raymond\Desktop\Hotkey-R\Z-Modules\code-pack\modules\qt_compat.py`
* **文件类型**：Python 脚本 (`.py`)
* **代码行数**：362 行

````python
# -*- coding: utf-8 -*-
"""
Qt 自适应绑定与 Qt5 / Qt6 枚举兼容性封装
优先级: PySide6 -> PyQt6 -> PyQt5
"""

from modules.config import FONT_FAMILY_CJK, FONT_FAMILY_PRIMARY

try:
    from PySide6 import QtCore, QtGui, QtWidgets
    from PySide6.QtCore import (
        QAbstractNativeEventFilter,
        QEvent,
        QMimeData,
        QObject,
        QPoint,
        QRect,
        QRectF,
        QSize,
        Qt,
        QTimer,
        QUrl,
        Signal,
        Slot,
    )
    from PySide6.QtGui import (
        QAction,
        QBrush,
        QColor,
        QCursor,
        QFont,
        QIcon,
        QKeySequence,
        QPainter,
        QPen,
        QPixmap,
        QShortcut,
    )
    from PySide6.QtWidgets import (
        QAbstractItemView,
        QApplication,
        QCheckBox,
        QComboBox,
        QFileDialog,
        QFrame,
        QGraphicsDropShadowEffect,
        QHBoxLayout,
        QHeaderView,
        QLabel,
        QLineEdit,
        QMenu,
        QMessageBox,
        QPushButton,
        QSizePolicy,
        QSlider,
        QStyle,
        QTreeWidget,
        QTreeWidgetItem,
        QVBoxLayout,
        QWidget,
    )
    QT_BINDING = "PySide6"
except ImportError:
    try:
        from PyQt6 import QtCore, QtGui, QtWidgets
        from PyQt6.QtCore import (
            QAbstractNativeEventFilter,
            QEvent,
            QMimeData,
            QObject,
            QPoint,
            QRect,
            QRectF,
            QSize,
            Qt,
            QTimer,
            QUrl,
            pyqtSignal as Signal,
            pyqtSlot as Slot,
        )
        from PyQt6.QtGui import (
            QAction,
            QBrush,
            QColor,
            QCursor,
            QFont,
            QIcon,
            QKeySequence,
            QPainter,
            QPen,
            QPixmap,
            QShortcut,
        )
        from PyQt6.QtWidgets import (
            QAbstractItemView,
            QApplication,
            QCheckBox,
            QComboBox,
            QFileDialog,
            QFrame,
            QGraphicsDropShadowEffect,
            QHBoxLayout,
            QHeaderView,
            QLabel,
            QLineEdit,
            QMenu,
            QMessageBox,
            QPushButton,
            QSizePolicy,
            QSlider,
            QStyle,
            QTreeWidget,
            QTreeWidgetItem,
            QVBoxLayout,
            QWidget,
        )
        QT_BINDING = "PyQt6"
    except ImportError:
        from PyQt5 import QtCore, QtGui, QtWidgets
        from PyQt5.QtCore import (
            QAbstractNativeEventFilter,
            QEvent,
            QMimeData,
            QObject,
            QPoint,
            QRect,
            QRectF,
            QSize,
            Qt,
            QTimer,
            QUrl,
            pyqtSignal as Signal,
            pyqtSlot as Slot,
        )
        from PyQt5.QtGui import (
            QBrush,
            QColor,
            QCursor,
            QFont,
            QIcon,
            QKeySequence,
            QPainter,
            QPen,
            QPixmap,
        )
        from PyQt5.QtWidgets import (
            QAbstractItemView,
            QAction,
            QApplication,
            QCheckBox,
            QComboBox,
            QFileDialog,
            QFrame,
            QGraphicsDropShadowEffect,
            QHBoxLayout,
            QHeaderView,
            QLabel,
            QLineEdit,
            QMenu,
            QMessageBox,
            QPushButton,
            QShortcut,
            QSizePolicy,
            QSlider,
            QStyle,
            QTreeWidget,
            QTreeWidgetItem,
            QVBoxLayout,
            QWidget,
        )
        QT_BINDING = "PyQt5"

# -------------------- 枚举兼容常量 --------------------
if hasattr(Qt, "WindowType"):
    # Qt6 强类型枚举
    FLAG_WINDOW = Qt.WindowType.Window
    FLAG_FRAMELESS = Qt.WindowType.FramelessWindowHint
    FLAG_TOPMOST = Qt.WindowType.WindowStaysOnTopHint
    FLAG_MIN_BTN = Qt.WindowType.WindowMinimizeButtonHint

    WA_TRANSLUCENT = Qt.WidgetAttribute.WA_TranslucentBackground
    WA_STYLED_BG = Qt.WidgetAttribute.WA_StyledBackground
    WA_TRANSPARENT_FOR_MOUSE = Qt.WidgetAttribute.WA_TransparentForMouseEvents

    KEY_ESC = Qt.Key.Key_Escape
    KEY_RETURN = Qt.Key.Key_Return
    KEY_ENTER = Qt.Key.Key_Enter
    KEY_DELETE = Qt.Key.Key_Delete
    KEY_SPACE = Qt.Key.Key_Space
    KEY_F5 = Qt.Key.Key_F5

    ROLE_USER = Qt.ItemDataRole.UserRole

    ALIGN_LEFT = Qt.AlignmentFlag.AlignLeft
    ALIGN_RIGHT = Qt.AlignmentFlag.AlignRight
    ALIGN_CENTER = Qt.AlignmentFlag.AlignCenter
    ALIGN_VCENTER = Qt.AlignmentFlag.AlignVCenter

    ORIENT_HORIZONTAL = Qt.Orientation.Horizontal
    SCROLLBAR_OFF = Qt.ScrollBarPolicy.ScrollBarAlwaysOff
    SCROLLBAR_AS_NEEDED = Qt.ScrollBarPolicy.ScrollBarAsNeeded
    CONTEXT_CUSTOM = Qt.ContextMenuPolicy.CustomContextMenu

    ACTION_COPY = Qt.DropAction.CopyAction
    NO_DRAG_DROP = QAbstractItemView.DragDropMode.NoDragDrop
    SELECTION_EXTENDED = QAbstractItemView.SelectionMode.ExtendedSelection
    SCROLL_PER_PIXEL = QAbstractItemView.ScrollMode.ScrollPerPixel

    CURSOR_POINTER = Qt.CursorShape.PointingHandCursor
    CURSOR_SIZEALL = Qt.CursorShape.SizeAllCursor
    CURSOR_HOR = Qt.CursorShape.SizeHorCursor
    CURSOR_VER = Qt.CursorShape.SizeVerCursor
    CURSOR_FDIAG = Qt.CursorShape.SizeFDiagCursor
    CURSOR_BDIAG = Qt.CursorShape.SizeBDiagCursor
    CURSOR_ARROW = Qt.CursorShape.ArrowCursor

    MOUSE_LEFT = Qt.MouseButton.LeftButton
    MOUSE_RIGHT = Qt.MouseButton.RightButton

    PEN_NONE = Qt.PenStyle.NoPen
    PEN_DASH = Qt.PenStyle.DashLine
    COLOR_TRANSPARENT = Qt.GlobalColor.transparent
    RENDER_AA = QPainter.RenderHint.Antialiasing

    RESIZE_STRETCH = QHeaderView.ResizeMode.Stretch
    RESIZE_FIXED = QHeaderView.ResizeMode.Fixed
    RESIZE_INTERACTIVE = QHeaderView.ResizeMode.Interactive
    RESIZE_CONTENTS = QHeaderView.ResizeMode.ResizeToContents

    EV_MOUSE_MOVE = QEvent.Type.MouseMove
    EV_MOUSE_PRESS = QEvent.Type.MouseButtonPress
    EV_MOUSE_RELEASE = QEvent.Type.MouseButtonRelease
    EV_DBLCLICK = QEvent.Type.MouseButtonDblClick
    EV_KEY_PRESS = QEvent.Type.KeyPress
    EV_RESIZE = QEvent.Type.Resize
    EV_WIN_STATE = QEvent.Type.WindowStateChange
    EV_DRAG_ENTER = QEvent.Type.DragEnter
    EV_DRAG_MOVE = QEvent.Type.DragMove
    EV_DRAG_LEAVE = QEvent.Type.DragLeave
    EV_DROP = QEvent.Type.Drop

    SP_EXPANDING = QSizePolicy.Policy.Expanding
    SP_FIXED = QSizePolicy.Policy.Fixed
    SP_PREFERRED = QSizePolicy.Policy.Preferred
    SP_MINIMUM = QSizePolicy.Policy.Minimum

    FOCUS_NO = Qt.FocusPolicy.NoFocus
    FOCUS_STRONG = Qt.FocusPolicy.StrongFocus
    MSG_YES = QMessageBox.StandardButton.Yes
    MSG_NO = QMessageBox.StandardButton.No
else:
    # Qt5 旧版扁平枚举
    FLAG_WINDOW = Qt.Window
    FLAG_FRAMELESS = Qt.FramelessWindowHint
    FLAG_TOPMOST = Qt.WindowStaysOnTopHint
    FLAG_MIN_BTN = Qt.WindowMinimizeButtonHint

    WA_TRANSLUCENT = Qt.WA_TranslucentBackground
    WA_STYLED_BG = Qt.WA_StyledBackground
    WA_TRANSPARENT_FOR_MOUSE = Qt.WA_TransparentForMouseEvents

    KEY_ESC = Qt.Key_Escape
    KEY_RETURN = Qt.Key_Return
    KEY_ENTER = Qt.Key_Enter
    KEY_DELETE = Qt.Key_Delete
    KEY_SPACE = Qt.Key_Space
    KEY_F5 = Qt.Key_F5

    ROLE_USER = Qt.UserRole

    ALIGN_LEFT = Qt.AlignLeft
    ALIGN_RIGHT = Qt.AlignRight
    ALIGN_CENTER = Qt.AlignCenter
    ALIGN_VCENTER = Qt.AlignVCenter

    ORIENT_HORIZONTAL = Qt.Horizontal
    SCROLLBAR_OFF = Qt.ScrollBarAlwaysOff
    SCROLLBAR_AS_NEEDED = Qt.ScrollBarAsNeeded
    CONTEXT_CUSTOM = Qt.CustomContextMenu

    ACTION_COPY = Qt.CopyAction
    NO_DRAG_DROP = QAbstractItemView.NoDragDrop
    SELECTION_EXTENDED = QAbstractItemView.ExtendedSelection
    SCROLL_PER_PIXEL = QAbstractItemView.ScrollPerPixel

    CURSOR_POINTER = Qt.PointingHandCursor
    CURSOR_SIZEALL = Qt.SizeAllCursor
    CURSOR_HOR = Qt.SizeHorCursor
    CURSOR_VER = Qt.SizeVerCursor
    CURSOR_FDIAG = Qt.SizeFDiagCursor
    CURSOR_BDIAG = Qt.SizeBDiagCursor
    CURSOR_ARROW = Qt.ArrowCursor

    MOUSE_LEFT = Qt.LeftButton
    MOUSE_RIGHT = Qt.RightButton

    PEN_NONE = Qt.NoPen
    PEN_DASH = Qt.DashLine
    COLOR_TRANSPARENT = Qt.transparent
    RENDER_AA = QPainter.Antialiasing

    RESIZE_STRETCH = QHeaderView.Stretch
    RESIZE_FIXED = QHeaderView.Fixed
    RESIZE_INTERACTIVE = QHeaderView.Interactive
    RESIZE_CONTENTS = QHeaderView.ResizeToContents

    EV_MOUSE_MOVE = QEvent.MouseMove
    EV_MOUSE_PRESS = QEvent.MouseButtonPress
    EV_MOUSE_RELEASE = QEvent.MouseButtonRelease
    EV_DBLCLICK = QEvent.MouseButtonDblClick
    EV_KEY_PRESS = QEvent.KeyPress
    EV_RESIZE = QEvent.Resize
    EV_WIN_STATE = QEvent.WindowStateChange
    EV_DRAG_ENTER = QEvent.DragEnter
    EV_DRAG_MOVE = QEvent.DragMove
    EV_DRAG_LEAVE = QEvent.DragLeave
    EV_DROP = QEvent.Drop

    SP_EXPANDING = QSizePolicy.Expanding
    SP_FIXED = QSizePolicy.Fixed
    SP_PREFERRED = QSizePolicy.Preferred
    SP_MINIMUM = QSizePolicy.Minimum

    FOCUS_NO = Qt.NoFocus
    FOCUS_STRONG = Qt.StrongFocus
    MSG_YES = QMessageBox.Yes
    MSG_NO = QMessageBox.No


# -------------------- 跨版本辅助函数 --------------------
def make_ui_font(pt_size: float, bold: bool = False) -> QFont:
    """构建双字体 (Consolas 优先，中文回退 Microsoft YaHei UI)"""
    f = QFont()
    if hasattr(f, "setFamilies"):
        f.setFamilies([FONT_FAMILY_PRIMARY, FONT_FAMILY_CJK])
    else:
        f.setFamily(FONT_FAMILY_PRIMARY)
    f.setPointSizeF(pt_size)
    if bold:
        f.setBold(True)
    return f


def event_global_pos(event) -> QPoint:
    """兼容 Qt6 globalPosition() 与 Qt5 globalPos()"""
    if hasattr(event, "globalPosition"):
        return event.globalPosition().toPoint()
    return event.globalPos()


def exec_menu(menu: QMenu, global_pos: QPoint):
    """兼容 Qt6 menu.exec() 与 Qt5 menu.exec_()"""
    if hasattr(menu, "exec"):
        return menu.exec(global_pos)
    return menu.exec_(global_pos)


def run_qt_app(app: QApplication) -> int:
    """兼容 Qt6 app.exec() 与 Qt5 app.exec_()"""
    if hasattr(app, "exec"):
        return app.exec()
    return app.exec_()
````

---

### 66. `Z-Modules\code-pack\modules\theme.py`

* **文件名**：`theme.py`
* **相对路径**：`Z-Modules\code-pack\modules\theme.py`
* **绝对路径**：`C:\Users\raymond\Desktop\Hotkey-R\Z-Modules\code-pack\modules\theme.py`
* **文件类型**：Python 脚本 (`.py`)
* **代码行数**：512 行

````python
# -*- coding: utf-8 -*-
"""
双主题视觉系统 (参考 window_list_server.py):
- 0% 透明度: 纯白实体卡片 (#FFFFFF) + 柔和阴影
- 1%~95% 透明度: 黑灰通透玻璃 (rgba(18, 20, 24, alpha), 最低保留 5% 可见度)
- 统一强调色板: 黑 / 玫红 / 深橙
- 提供统一 QSS 生成器与矢量图标绘制
"""

from dataclasses import dataclass

from modules.config import (
    FONT_STYLE_BASE,
    PALETTE_BLACK,
    PALETTE_BLACK_SUB,
    PALETTE_ORANGE,
    PALETTE_ORANGE_DEEP,
    PALETTE_ORANGE_LIGHT,
    PALETTE_ROSE,
    PALETTE_ROSE_DEEP,
    PALETTE_ROSE_LIGHT,
    clamp_transparency,
)
from modules.qt_compat import (
    COLOR_TRANSPARENT,
    PEN_NONE,
    RENDER_AA,
    QBrush,
    QColor,
    QIcon,
    QPainter,
    QPen,
    QPixmap,
    QRectF,
)


@dataclass
class ThemeTokens:
    transparency: int
    opacity_pct: int
    is_dark: bool

    card_bg: str
    card_border: str
    panel_bg: str
    panel_border: str
    divider: str

    ctrl_bg: str
    ctrl_hover: str
    header_bg: str
    row_hover: str
    row_selected: str

    text_primary: str
    text_secondary: str
    text_muted: str

    rose: str
    rose_deep: str
    rose_soft_bg: str
    rose_soft_hover: str

    orange: str
    orange_deep: str
    orange_soft_bg: str
    orange_soft_hover: str

    badge_dark_bg: str
    badge_dark_fg: str
    badge_dark_border: str

    scrollbar_thumb: str
    menu_bg: str
    menu_border: str

    slider_groove: str
    slider_handle: str

    overlay_bg: str
    overlay_border: str
    chevron_color: str
    chevron_active: str


def build_theme_tokens(transparency: int) -> ThemeTokens:
    """根据透明度 (0~95) 动态计算全套视觉 Token"""
    t = clamp_transparency(transparency)
    opacity_pct = 100 - t
    is_dark = t > 0

    if not is_dark:
        return ThemeTokens(
            transparency=t,
            opacity_pct=opacity_pct,
            is_dark=False,
            card_bg="#FFFFFF",
            card_border="none",
            panel_bg="#FAFAFA",
            panel_border="1px solid #E4E4E7",
            divider="rgba(24, 24, 27, 20)",
            ctrl_bg="#F4F4F5",
            ctrl_hover="#E4E4E7",
            header_bg="#FAFAFA",
            row_hover="rgba(24, 24, 27, 13)",
            row_selected="rgba(225, 29, 72, 22)",
            text_primary=PALETTE_BLACK,
            text_secondary=PALETTE_BLACK_SUB,
            text_muted="#9CA3AF",
            rose=PALETTE_ROSE,
            rose_deep=PALETTE_ROSE_DEEP,
            rose_soft_bg="rgba(225, 29, 72, 22)",
            rose_soft_hover="rgba(225, 29, 72, 40)",
            orange=PALETTE_ORANGE,
            orange_deep=PALETTE_ORANGE_DEEP,
            orange_soft_bg="rgba(194, 65, 12, 22)",
            orange_soft_hover="rgba(194, 65, 12, 40)",
            badge_dark_bg=PALETTE_BLACK,
            badge_dark_fg="#FFFFFF",
            badge_dark_border="none",
            scrollbar_thumb="rgba(24, 24, 27, 72)",
            menu_bg="#FAFAFA",
            menu_border="1px solid #D4D4D8",
            slider_groove="rgba(24, 24, 27, 38)",
            slider_handle="#FFFFFF",
            overlay_bg="rgba(255, 241, 242, 228)",
            overlay_border=PALETTE_ROSE,
            chevron_color="#71717A",
            chevron_active=PALETTE_ROSE,
        )

    card_alpha = max(13, int(round(255 * opacity_pct / 100.0)))
    edge_alpha = max(16, min(52, int(card_alpha * 0.24)))
    sub_alpha = max(12, min(32, int(card_alpha * 0.14)))
    sub_hover = max(22, min(52, int(card_alpha * 0.25)))
    panel_alpha = max(14, min(36, int(card_alpha * 0.17)))
    header_alpha = max(12, min(28, int(card_alpha * 0.12)))
    divider_alpha = max(16, min(42, int(card_alpha * 0.18)))

    return ThemeTokens(
        transparency=t,
        opacity_pct=opacity_pct,
        is_dark=True,
        card_bg=f"rgba(18, 20, 24, {card_alpha})",
        card_border=f"1px solid rgba(255, 255, 255, {edge_alpha})",
        panel_bg=f"rgba(255, 255, 255, {panel_alpha})",
        panel_border=f"1px solid rgba(255, 255, 255, {max(16, min(46, int(card_alpha * 0.22)))})",
        divider=f"rgba(255, 255, 255, {divider_alpha})",
        ctrl_bg=f"rgba(255, 255, 255, {sub_alpha})",
        ctrl_hover=f"rgba(255, 255, 255, {sub_hover})",
        header_bg=f"rgba(255, 255, 255, {header_alpha})",
        row_hover="rgba(255, 255, 255, 20)",
        row_selected="rgba(244, 63, 94, 42)",
        text_primary="#F4F4F5",
        text_secondary="#A1A1AA",
        text_muted="#71717A",
        rose=PALETTE_ROSE_LIGHT,
        rose_deep=PALETTE_ROSE,
        rose_soft_bg="rgba(244, 63, 94, 34)",
        rose_soft_hover="rgba(244, 63, 94, 56)",
        orange=PALETTE_ORANGE_LIGHT,
        orange_deep=PALETTE_ORANGE,
        orange_soft_bg="rgba(251, 146, 60, 30)",
        orange_soft_hover="rgba(251, 146, 60, 52)",
        badge_dark_bg=f"rgba(255, 255, 255, {max(18, min(42, int(card_alpha * 0.20)))})",
        badge_dark_fg="#F4F4F5",
        badge_dark_border=f"1px solid rgba(255, 255, 255, {max(16, min(44, int(card_alpha * 0.22)))})",
        scrollbar_thumb="rgba(255, 255, 255, 62)",
        menu_bg="#181A1F",
        menu_border="1px solid rgba(255, 255, 255, 36)",
        slider_groove="rgba(255, 255, 255, 36)",
        slider_handle="#18181B",
        overlay_bg="rgba(24, 24, 27, 222)",
        overlay_border=PALETTE_ROSE_LIGHT,
        chevron_color="#A1A1AA",
        chevron_active=PALETTE_ROSE_LIGHT,
    )


def card_qss(tokens: ThemeTokens, obj_name: str = "mainCard") -> str:
    return f"""
        QWidget#{obj_name} {{
            {FONT_STYLE_BASE}
            background-color: {tokens.card_bg};
            border: {tokens.card_border};
            border-radius: 12px;
        }}
    """


def setting_panel_qss(tokens: ThemeTokens, obj_name: str = "settingPanel") -> str:
    return f"""
        QFrame#{obj_name} {{
            background-color: {tokens.panel_bg};
            border: {tokens.panel_border};
            border-radius: 8px;
        }}
    """


def pill_badge_qss(tokens: ThemeTokens, variant: str = "neutral") -> str:
    if variant == "dark":
        bg, fg, bd = tokens.badge_dark_bg, tokens.badge_dark_fg, tokens.badge_dark_border
    elif variant == "rose":
        bg, fg, bd = tokens.rose_soft_bg, tokens.rose, "none"
    elif variant == "orange":
        bg, fg, bd = tokens.orange_soft_bg, tokens.orange, "none"
    elif variant == "solid_rose":
        bg, fg, bd = PALETTE_ROSE, "#FFFFFF", "none"
    else:
        bg, fg, bd = tokens.ctrl_bg, tokens.text_primary, "none"

    return (
        f"{FONT_STYLE_BASE} color: {fg}; background-color: {bg}; "
        f"border: {bd}; border-radius: 6px; padding: 3px 9px;"
    )


def path_tag_qss(tokens: ThemeTokens, variant: str = "neutral") -> str:
    if variant == "orange":
        bg, fg = tokens.orange_soft_bg, tokens.orange
    elif variant == "rose":
        bg, fg = tokens.rose_soft_bg, tokens.rose
    else:
        bg, fg = tokens.ctrl_bg, tokens.text_primary
    return (
        f"{FONT_STYLE_BASE} color: {fg}; background-color: {bg}; "
        f"border: none; border-radius: 5px; padding: 2px 7px;"
    )


def button_qss(
    tokens: ThemeTokens,
    variant: str = "neutral",
    padding: str = "5px 12px",
    radius: int = 6,
) -> str:
    if variant == "primary_rose":
        bg, fg, hv, hv_fg = PALETTE_ROSE, "#FFFFFF", PALETTE_ROSE_DEEP, "#FFFFFF"
    elif variant == "soft_rose":
        bg, fg, hv, hv_fg = tokens.rose_soft_bg, tokens.rose, tokens.rose_soft_hover, tokens.rose
    elif variant == "soft_orange":
        bg, fg, hv, hv_fg = tokens.orange_soft_bg, tokens.orange, tokens.orange_soft_hover, tokens.orange
    elif variant == "ghost":
        bg, fg, hv, hv_fg = "transparent", tokens.text_secondary, tokens.ctrl_hover, tokens.text_primary
    elif variant == "win_close":
        bg, fg, hv, hv_fg = "transparent", tokens.text_secondary, tokens.rose_soft_hover, tokens.rose
    elif variant == "toggle_active":
        bg, fg, hv, hv_fg = tokens.rose_soft_bg, tokens.rose, tokens.rose_soft_hover, tokens.rose
    elif variant == "pin_active":
        bg, fg, hv, hv_fg = tokens.orange_soft_bg, tokens.orange, tokens.orange_soft_hover, tokens.orange
    else:
        bg, fg, hv, hv_fg = tokens.ctrl_bg, tokens.text_primary, tokens.ctrl_hover, tokens.rose

    return f"""
        QPushButton {{
            {FONT_STYLE_BASE}
            background-color: {bg};
            color: {fg};
            border: none;
            border-radius: {radius}px;
            padding: {padding};
        }}
        QPushButton:hover {{
            background-color: {hv};
            color: {hv_fg};
        }}
        QPushButton:disabled {{
            color: {tokens.text_muted};
            background-color: {tokens.ctrl_bg};
        }}
    """


def search_input_qss(tokens: ThemeTokens) -> str:
    return f"""
        QLineEdit {{
            {FONT_STYLE_BASE}
            background-color: {tokens.ctrl_bg};
            color: {tokens.text_primary};
            border: none;
            outline: none;
            border-radius: 7px;
            padding: 6px 10px;
        }}
        QLineEdit:focus {{
            background-color: {tokens.ctrl_hover};
            border: none;
            outline: none;
        }}
    """


def slider_qss(tokens: ThemeTokens) -> str:
    return f"""
        QSlider::groove:horizontal {{
            height: 5px;
            background: {tokens.slider_groove};
            border-radius: 2px;
        }}
        QSlider::sub-page:horizontal {{
            background: {tokens.rose};
            border-radius: 2px;
        }}
        QSlider::handle:horizontal {{
            background: {tokens.slider_handle};
            border: 2px solid {tokens.rose};
            width: 13px;
            height: 13px;
            margin: -4px 0;
            border-radius: 7px;
        }}
        QSlider::handle:horizontal:hover {{
            border: 2px solid {tokens.orange};
        }}
    """


def checkbox_qss(tokens: ThemeTokens) -> str:
    unchecked_bg = "rgba(255, 255, 255, 20)" if tokens.is_dark else "rgba(24, 24, 27, 16)"
    unchecked_bd = "rgba(255, 255, 255, 68)" if tokens.is_dark else "rgba(24, 24, 27, 72)"
    return f"""
        QCheckBox {{
            {FONT_STYLE_BASE}
            color: {tokens.text_primary};
            spacing: 6px;
            background: transparent;
            border: none;
        }}
        QCheckBox::indicator {{
            width: 14px;
            height: 14px;
            border-radius: 4px;
            background-color: {unchecked_bg};
            border: 1px solid {unchecked_bd};
        }}
        QCheckBox::indicator:hover {{
            border: 1px solid {tokens.rose};
        }}
        QCheckBox::indicator:checked {{
            background-color: {PALETTE_ROSE};
            border: 1px solid {PALETTE_ROSE};
        }}
    """


def tree_qss(tokens: ThemeTokens) -> str:
    return f"""
        QTreeWidget {{
            {FONT_STYLE_BASE}
            background-color: transparent;
            border: none;
            outline: none;
            color: {tokens.text_primary};
            alternate-background-color: transparent;
        }}
        QTreeWidget::item {{
            height: 30px;
            padding-top: 2px;
            padding-bottom: 2px;
            border: none;
            border-radius: 6px;
            background-color: transparent;
        }}
        QTreeWidget::item:hover {{
            background-color: {tokens.row_hover};
        }}
        QTreeWidget::item:selected {{
            background-color: {tokens.row_selected};
            color: {tokens.text_primary};
        }}
        QHeaderView {{
            background-color: transparent;
            border: none;
        }}
        QHeaderView::section {{
            {FONT_STYLE_BASE}
            background-color: {tokens.header_bg};
            color: {tokens.text_secondary};
            border: none;
            border-bottom: 1px solid {tokens.divider};
            padding: 6px 8px;
            font-weight: bold;
        }}
        QScrollBar:vertical {{
            width: 6px;
            background: transparent;
            margin: 2px 0;
        }}
        QScrollBar::handle:vertical {{
            background: {tokens.scrollbar_thumb};
            border-radius: 3px;
            min-height: 28px;
        }}
        QScrollBar::add-line:vertical, QScrollBar::sub-line:vertical {{
            height: 0px;
        }}
        QScrollBar::add-page:vertical, QScrollBar::sub-page:vertical {{
            background: transparent;
        }}
    """


def menu_qss(tokens: ThemeTokens) -> str:
    return f"""
        QMenu {{
            {FONT_STYLE_BASE}
            background-color: {tokens.menu_bg};
            border: {tokens.menu_border};
            border-radius: 8px;
            padding: 4px;
        }}
        QMenu::item {{
            padding: 6px 18px;
            border-radius: 5px;
            color: {tokens.text_primary};
        }}
        QMenu::item:selected {{
            background-color: {tokens.rose_soft_bg};
            color: {tokens.rose};
        }}
        QMenu::separator {{
            height: 1px;
            background: {tokens.divider};
            margin: 4px 8px;
        }}
    """


# -------------------- 矢量图标绘制 (零外部资源依赖) --------------------
def build_app_icon() -> QIcon:
    """绘制应用主图标 (黑底圆角 + 玫红/深橙/白 代码块矩阵)"""
    pm = QPixmap(64, 64)
    pm.fill(COLOR_TRANSPARENT)
    p = QPainter(pm)
    p.setRenderHint(RENDER_AA)
    p.setPen(PEN_NONE)

    p.setBrush(QBrush(QColor(PALETTE_BLACK)))
    p.drawRoundedRect(QRectF(4, 6, 56, 52), 12, 12)

    p.setBrush(QBrush(QColor(PALETTE_ROSE)))
    p.drawRoundedRect(QRectF(12, 15, 18, 8), 3, 3)
    p.setBrush(QBrush(QColor(PALETTE_ORANGE)))
    p.drawRoundedRect(QRectF(34, 15, 18, 8), 3, 3)

    p.setBrush(QBrush(QColor("#FFFFFF")))
    p.drawRoundedRect(QRectF(12, 29, 28, 7), 3, 3)
    p.setBrush(QBrush(QColor("#A1A1AA")))
    p.drawRoundedRect(QRectF(44, 29, 8, 7), 3, 3)

    p.setBrush(QBrush(QColor("#E4E4E7")))
    p.drawRoundedRect(QRectF(12, 42, 40, 7), 3, 3)
    p.end()
    return QIcon(pm)


def make_tree_icon(kind: str, is_dark: bool, active: bool = True) -> QIcon:
    """
    绘制树状视图矢量小图标 (18x18)
    kind: "folder_all" | "folder_partial" | "folder_none" | "file"
    """
    pm = QPixmap(18, 18)
    pm.fill(COLOR_TRANSPARENT)
    p = QPainter(pm)
    p.setRenderHint(RENDER_AA)
    p.setPen(PEN_NONE)

    if kind.startswith("folder"):
        if kind == "folder_all":
            body_col = QColor(PALETTE_ORANGE_LIGHT if is_dark else PALETTE_ORANGE)
            tab_col = QColor(PALETTE_ORANGE if is_dark else PALETTE_ORANGE_DEEP)
        elif kind == "folder_partial":
            body_col = QColor(PALETTE_ROSE_LIGHT if is_dark else PALETTE_ROSE)
            tab_col = QColor(PALETTE_ROSE if is_dark else PALETTE_ROSE_DEEP)
        else:
            body_col = QColor("#52525B" if is_dark else "#D4D4D8")
            tab_col = QColor("#3F3F46" if is_dark else "#A1A1AA")

        p.setBrush(QBrush(tab_col))
        p.drawRoundedRect(QRectF(1.5, 3.0, 6.5, 4.0), 1.5, 1.5)
        p.setBrush(QBrush(body_col))
        p.drawRoundedRect(QRectF(1.5, 5.2, 15.0, 10.2), 2.2, 2.2)

        if kind == "folder_partial":
            p.setBrush(QBrush(QColor("#FFFFFF")))
            p.drawRoundedRect(QRectF(5.5, 9.6, 7.0, 1.8), 0.9, 0.9)
    else:
        if active:
            page_col = QColor("#E4E4E7" if is_dark else "#F4F4F5")
            stroke_col = QColor(PALETTE_ROSE_LIGHT if is_dark else PALETTE_BLACK_SUB)
            line_col = QColor(PALETTE_ROSE_LIGHT if is_dark else PALETTE_ROSE)
        else:
            page_col = QColor(255, 255, 255, 26) if is_dark else QColor("#FAFAFA")
            stroke_col = QColor("#52525B" if is_dark else "#D4D4D8")
            line_col = QColor("#52525B" if is_dark else "#D4D4D8")

        pen = QPen(stroke_col, 1.2)
        p.setPen(pen)
        p.setBrush(QBrush(page_col))
        p.drawRoundedRect(QRectF(3.0, 1.8, 12.0, 14.4), 2.0, 2.0)

        p.setPen(PEN_NONE)
        p.setBrush(QBrush(line_col))
        p.drawRoundedRect(QRectF(5.4, 5.6, 7.2, 1.6), 0.8, 0.8)
        p.setBrush(QBrush(stroke_col))
        p.drawRoundedRect(QRectF(5.4, 8.8, 5.4, 1.5), 0.75, 0.75)
        p.drawRoundedRect(QRectF(5.4, 11.8, 6.4, 1.5), 0.75, 0.75)

    p.end()
    return QIcon(pm)
````

---

### 67. `Z-Modules\code-pack\modules\win_utils.py`

* **文件名**：`win_utils.py`
* **相对路径**：`Z-Modules\code-pack\modules\win_utils.py`
* **绝对路径**：`C:\Users\raymond\Desktop\Hotkey-R\Z-Modules\code-pack\modules\win_utils.py`
* **文件类型**：Python 脚本 (`.py`)
* **代码行数**：428 行

````python
# -*- coding: utf-8 -*-
"""
Windows 平台工具层:
1. High DPI 兼容占位 (Qt 6 默认托管 Per-Monitor V2，避免提前锁定导致警告)
2. 真实桌面与命令行初始路径解析
3. 进程提权检测与 WM_DROPFILES 安全启用 (避免外部随意 RevokeDragDrop 干扰 Qt)
4. 64 位安全 CF_HDROP + Preferred DropEffect 文件对象剪贴板写入 (非文本)
5. 资源管理器高亮定位
6. 与 Hotkey-R 通知服务 (127.0.0.1:15057) 的非阻塞 Toast 对接
"""

from __future__ import annotations

import json
import os
import struct
import subprocess
import sys
import threading
import time
import urllib.request
from pathlib import Path

from modules.config import NOTIFICATION_PORT


def enable_high_dpi_awareness(force_legacy: bool = False) -> None:
    """
    保留用于兼容旧版调用。
    Qt 6 (PySide6 / PyQt6) 默认已启用 DPI_AWARENESS_CONTEXT_PER_MONITOR_AWARE_V2，
    若提前手动调用 SetProcessDpiAwareness(2)，Windows 会拒绝 Qt 的上下文设置并打印警告。
    仅在明确需要兼容无内置 High DPI 的旧环境 (如 Tkinter) 时传入 force_legacy=True。
    """
    if not force_legacy or sys.platform != "win32":
        return
    try:
        import ctypes
        ctypes.WinDLL("shcore").SetProcessDpiAwareness(2)
    except Exception:
        try:
            import ctypes
            ctypes.WinDLL("user32").SetProcessDPIAware()
        except Exception:
            pass


def is_process_elevated() -> bool:
    """检测当前进程是否以管理员权限 (High Integrity) 运行"""
    if sys.platform != "win32":
        return False
    try:
        import ctypes
        from ctypes import wintypes

        TOKEN_QUERY = 0x0008
        TOKEN_ELEVATION = 20

        kernel32 = ctypes.WinDLL("kernel32", use_last_error=True)
        advapi32 = ctypes.WinDLL("advapi32", use_last_error=True)

        kernel32.GetCurrentProcess.argtypes = []
        kernel32.GetCurrentProcess.restype = wintypes.HANDLE
        kernel32.CloseHandle.argtypes = [wintypes.HANDLE]
        kernel32.CloseHandle.restype = wintypes.BOOL

        advapi32.OpenProcessToken.argtypes = [
            wintypes.HANDLE,
            wintypes.DWORD,
            ctypes.POINTER(wintypes.HANDLE),
        ]
        advapi32.OpenProcessToken.restype = wintypes.BOOL
        advapi32.GetTokenInformation.argtypes = [
            wintypes.HANDLE,
            ctypes.c_int,
            wintypes.LPVOID,
            wintypes.DWORD,
            ctypes.POINTER(wintypes.DWORD),
        ]
        advapi32.GetTokenInformation.restype = wintypes.BOOL

        h_token = wintypes.HANDLE()
        if not advapi32.OpenProcessToken(kernel32.GetCurrentProcess(), TOKEN_QUERY, ctypes.byref(h_token)):
            return False
        try:
            elevation = wintypes.DWORD(0)
            ret_len = wintypes.DWORD(0)
            ok = advapi32.GetTokenInformation(
                h_token,
                TOKEN_ELEVATION,
                ctypes.byref(elevation),
                ctypes.sizeof(elevation),
                ctypes.byref(ret_len),
            )
            return bool(ok and elevation.value != 0)
        finally:
            kernel32.CloseHandle(h_token)
    except Exception:
        return False


def enable_win32_file_drop(
    hwnd: int,
    use_wm_dropfiles: bool = False,
    revoke_ole: bool = False,
) -> str:
    """
    为顶层窗口安全启用 WM_DROPFILES 接收（主要供管理员权限模式使用）。
    - use_wm_dropfiles=False: 不干预 Qt 的 OLE 拖放，直接返回 "ole"
    - use_wm_dropfiles=True: 放行 UIPI 拖放消息并调用 DragAcceptFiles(hwnd, True)
    - revoke_ole=False (默认): 绝不擅自撤销 Qt 已注册的 COM IDropTarget

    返回值: "ole" | "wm_dropfiles" | "non_windows" | "error"
    """
    if sys.platform != "win32" or not hwnd:
        return "non_windows"
    if not use_wm_dropfiles:
        return "ole"

    try:
        import ctypes
        from ctypes import wintypes

        MSGFLT_ALLOW = 1
        WM_DROPFILES = 0x0233
        WM_COPYGLOBALDATA = 0x0049
        WM_COPYDATA = 0x004A

        user32 = ctypes.WinDLL("user32", use_last_error=True)
        shell32 = ctypes.WinDLL("shell32", use_last_error=True)

        user32.ChangeWindowMessageFilterEx.argtypes = [
            wintypes.HWND,
            wintypes.UINT,
            wintypes.DWORD,
            wintypes.LPVOID,
        ]
        user32.ChangeWindowMessageFilterEx.restype = wintypes.BOOL

        shell32.DragAcceptFiles.argtypes = [wintypes.HWND, wintypes.BOOL]
        shell32.DragAcceptFiles.restype = None

        h_wnd = wintypes.HWND(hwnd)

        for msg_id in (WM_DROPFILES, WM_COPYGLOBALDATA, WM_COPYDATA):
            try:
                user32.ChangeWindowMessageFilterEx(h_wnd, msg_id, MSGFLT_ALLOW, None)
            except Exception:
                pass

        if revoke_ole:
            try:
                ole32 = ctypes.WinDLL("ole32", use_last_error=True)
                user32.GetPropW.argtypes = [wintypes.HWND, wintypes.LPCWSTR]
                user32.GetPropW.restype = wintypes.HANDLE
                ole32.RevokeDragDrop.argtypes = [wintypes.HWND]
                ole32.RevokeDragDrop.restype = ctypes.c_long
                if user32.GetPropW(h_wnd, "OleDropTargetInterface"):
                    ole32.RevokeDragDrop(h_wnd)
            except Exception:
                pass

        shell32.DragAcceptFiles(h_wnd, True)
        return "wm_dropfiles"
    except Exception:
        return "error"


def extract_paths_from_hdrop(hdrop_val: int) -> list[Path]:
    """从 WM_DROPFILES 的 wParam (HDROP) 中提取全部文件与文件夹路径"""
    if sys.platform != "win32" or not hdrop_val:
        return []
    try:
        import ctypes
        from ctypes import wintypes

        shell32 = ctypes.WinDLL("shell32", use_last_error=True)
        shell32.DragQueryFileW.argtypes = [
            wintypes.HANDLE,
            wintypes.UINT,
            wintypes.LPWSTR,
            wintypes.UINT,
        ]
        shell32.DragQueryFileW.restype = wintypes.UINT
        shell32.DragFinish.argtypes = [wintypes.HANDLE]
        shell32.DragFinish.restype = None

        hdrop = wintypes.HANDLE(hdrop_val)
        paths: list[Path] = []
        try:
            count = shell32.DragQueryFileW(hdrop, 0xFFFFFFFF, None, 0)
            for idx in range(count):
                char_len = shell32.DragQueryFileW(hdrop, idx, None, 0)
                if char_len <= 0:
                    continue
                buf = ctypes.create_unicode_buffer(char_len + 1)
                if shell32.DragQueryFileW(hdrop, idx, buf, char_len + 1) > 0 and buf.value:
                    paths.append(Path(buf.value))
        finally:
            shell32.DragFinish(hdrop)
        return paths
    except Exception:
        return []


def get_desktop_path() -> Path:
    """获取真实桌面路径 (兼容 OneDrive 重定向与中英文路径)"""
    if sys.platform == "win32":
        try:
            import winreg
            key = winreg.OpenKey(
                winreg.HKEY_CURRENT_USER,
                r"Software\Microsoft\Windows\CurrentVersion\Explorer\User Shell Folders",
            )
            desktop_val, _ = winreg.QueryValueEx(key, "Desktop")
            desktop_path = Path(os.path.expandvars(desktop_val))
            if desktop_path.exists():
                return desktop_path
        except Exception:
            pass

    for candidate in (Path.home() / "Desktop", Path.home() / "桌面"):
        if candidate.exists():
            return candidate
    return Path.home() / "Desktop"


def get_initial_dir(argv=None) -> Path:
    """解析初始工作区根目录：优先读取命令行参数，否则回退真实桌面"""
    args = sys.argv if argv is None else argv
    if len(args) > 1 and str(args[1]).strip():
        raw_arg = str(args[1]).strip().strip('"\'')
        candidate = Path(raw_arg).resolve()
        if candidate.is_dir():
            return candidate
        if candidate.is_file():
            return candidate.parent
    return get_desktop_path()


def get_cli_import_paths(argv=None) -> list[Path]:
    """解析命令行传入的全部有效文件或文件夹路径"""
    args = sys.argv if argv is None else argv
    results: list[Path] = []
    for raw in args[1:]:
        cleaned = str(raw).strip().strip('"\'')
        if not cleaned:
            continue
        p = Path(cleaned)
        if p.exists():
            results.append(p.resolve())
    return results


def _copy_file_via_qt_fallback(file_path: Path) -> bool:
    """非 Windows 或 Win32 API 冲突时的 Qt QMimeData 文件对象兜底"""
    try:
        from modules.qt_compat import QApplication, QMimeData, QUrl
        app = QApplication.instance()
        if app is None:
            return False
        mime = QMimeData()
        mime.setUrls([QUrl.fromLocalFile(str(file_path.resolve()))])
        clipboard = app.clipboard()
        if clipboard is None:
            return False
        clipboard.setMimeData(mime)
        return True
    except Exception:
        return False


def copy_file_object_to_clipboard(file_path: Path, hwnd: int = 0) -> bool:
    """
    将文件对象本身以 CF_HDROP 格式写入 Windows 系统剪贴板 (而非文件文本内容)。
    同时写入 Preferred DropEffect=DROPEFFECT_COPY，便于直接 Ctrl+V 粘贴到
    资源管理器、微信、网页 AI 对话框等目标中作为文件附件发送。
    """
    target = Path(file_path)
    if not target.is_file():
        return False

    if sys.platform != "win32":
        return _copy_file_via_qt_fallback(target)

    try:
        import ctypes
        from ctypes import wintypes

        CF_HDROP = 15
        GHND = 0x0042           # GMEM_MOVEABLE | GMEM_ZEROINIT
        DROPEFFECT_COPY = 1

        kernel32 = ctypes.WinDLL("kernel32", use_last_error=True)
        user32 = ctypes.WinDLL("user32", use_last_error=True)

        # 显式声明 64 位签名，防止内存句柄截断
        kernel32.GlobalAlloc.argtypes = [wintypes.UINT, ctypes.c_size_t]
        kernel32.GlobalAlloc.restype = wintypes.HGLOBAL

        kernel32.GlobalLock.argtypes = [wintypes.HGLOBAL]
        kernel32.GlobalLock.restype = ctypes.c_void_p

        kernel32.GlobalUnlock.argtypes = [wintypes.HGLOBAL]
        kernel32.GlobalUnlock.restype = wintypes.BOOL

        kernel32.GlobalFree.argtypes = [wintypes.HGLOBAL]
        kernel32.GlobalFree.restype = wintypes.HGLOBAL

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

        def _alloc_and_set(fmt_id: int, payload: bytes) -> bool:
            h_mem = kernel32.GlobalAlloc(GHND, len(payload))
            if not h_mem:
                return False
            p_mem = kernel32.GlobalLock(h_mem)
            if not p_mem:
                kernel32.GlobalFree(h_mem)
                return False
            ctypes.memmove(p_mem, payload, len(payload))
            kernel32.GlobalUnlock(h_mem)
            if not user32.SetClipboardData(fmt_id, h_mem):
                kernel32.GlobalFree(h_mem)
                return False
            return True

        resolved_path = str(target.resolve())
        header = struct.pack("<IiiII", 20, 0, 0, 0, 1)
        drop_bytes = header + (resolved_path + "\0\0").encode("utf-16-le")
        effect_bytes = struct.pack("<I", DROPEFFECT_COPY)
        cf_drop_effect = user32.RegisterClipboardFormatW("Preferred DropEffect")

        owner_hwnd = wintypes.HWND(hwnd) if hwnd else None

        opened = False
        for _ in range(8):
            if user32.OpenClipboard(owner_hwnd):
                opened = True
                break
            time.sleep(0.04)

        if not opened:
            return _copy_file_via_qt_fallback(target)

        try:
            if not user32.EmptyClipboard():
                return False
            if not _alloc_and_set(CF_HDROP, drop_bytes):
                return False
            if cf_drop_effect:
                _alloc_and_set(cf_drop_effect, effect_bytes)
            return True
        finally:
            user32.CloseClipboard()
    except Exception:
        return _copy_file_via_qt_fallback(target)


def reveal_in_explorer(target_path: Path) -> bool:
    """在系统文件管理器中打开目录或选中目标文件"""
    target = Path(target_path)
    if not target.exists():
        return False
    try:
        if sys.platform == "win32":
            if target.is_file():
                subprocess.Popen(f'explorer /select,"{target.resolve()}"')
            else:
                os.startfile(str(target.resolve()))
            return True
        elif sys.platform == "darwin":
            if target.is_file():
                subprocess.Popen(["open", "-R", str(target.resolve())])
            else:
                subprocess.Popen(["open", str(target.resolve())])
            return True
        else:
            folder = target.parent if target.is_file() else target
            subprocess.Popen(["xdg-open", str(folder.resolve())])
            return True
    except Exception:
        try:
            if sys.platform == "win32":
                os.startfile(str(target.parent if target.is_file() else target))
                return True
        except Exception:
            pass
        return False


def send_toast_notification(
    text: str,
    duration: int = 1800,
    tip_type: str = "info",
    port: int = NOTIFICATION_PORT,
) -> None:
    """非阻塞向本地通知服务 (127.0.0.1:15057) 推送 Toast，服务未启动时静默跳过"""
    def _worker():
        payload = json.dumps(
            {"text": text, "duration": duration, "type": tip_type},
            ensure_ascii=False,
        ).encode("utf-8")
        url = f"http://127.0.0.1:{port}/toast"
        req = urllib.request.Request(
            url,
            data=payload,
            headers={"Content-Type": "application/json; charset=utf-8"},
            method="POST",
        )
        try:
            with urllib.request.urlopen(req, timeout=0.35):
                pass
        except Exception:
            pass

    threading.Thread(target=_worker, daemon=True).start()
````

---

### 68. `Z-Modules\code-pack\widgets\__init__.py`

* **文件名**：`__init__.py`
* **相对路径**：`Z-Modules\code-pack\widgets\__init__.py`
* **绝对路径**：`C:\Users\raymond\Desktop\Hotkey-R\Z-Modules\code-pack\widgets\__init__.py`
* **文件类型**：Python 脚本 (`.py`)
* **代码行数**：14 行

````python
# -*- coding: utf-8 -*-
"""UI 组件与主工作台导出"""

from widgets.drop_overlay import DropOverlay
from widgets.file_tree import FileTreeWidget
from widgets.main_Windows import CodePackMainWindow
from widgets.setting_panel import SettingPanel

__all__ = [
    "SettingPanel",
    "DropOverlay",
    "FileTreeWidget",
    "CodePackMainWindow",
]
````

---

### 69. `Z-Modules\code-pack\widgets\drop_overlay.py`

* **文件名**：`drop_overlay.py`
* **相对路径**：`Z-Modules\code-pack\widgets\drop_overlay.py`
* **绝对路径**：`C:\Users\raymond\Desktop\Hotkey-R\Z-Modules\code-pack\widgets\drop_overlay.py`
* **文件类型**：Python 脚本 (`.py`)
* **代码行数**：116 行

````python
# -*- coding: utf-8 -*-
"""
全局拖拽高亮遮罩层:
- WA_TransparentForMouseEvents=True，避免拦截拖放离开/放下事件造成闪烁
- 使用 QPainter 自绘虚线边框与导入图标，适配明暗双主题
"""

from modules.qt_compat import (
    ALIGN_CENTER,
    PEN_DASH,
    PEN_NONE,
    RENDER_AA,
    WA_TRANSPARENT_FOR_MOUSE,
    QBrush,
    QColor,
    QPainter,
    QPen,
    QRectF,
    QtCore,
    QtGui,
    QWidget,
    make_ui_font,
)
from modules.theme import ThemeTokens


class DropOverlay(QWidget):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setAttribute(WA_TRANSPARENT_FOR_MOUSE, True)
        self.setVisible(False)

        self._tokens: ThemeTokens = None
        self._title = "松开以导入文件或文件夹"
        self._subtitle = "支持混合拖入 · 文件夹自动递归并保留目录层级"

    def set_drop_info(self, item_count: int = 0, title: str = "", subtitle: str = "") -> None:
        if title:
            self._title = title
        elif item_count > 0:
            self._title = f"松开以导入 {item_count} 个项目"
        else:
            self._title = "松开以导入文件或文件夹"

        if subtitle:
            self._subtitle = subtitle
        else:
            self._subtitle = "文件夹自动忽略 .git / node_modules / __pycache__ 并保留层级"
        self.update()

    def apply_theme(self, tokens: ThemeTokens) -> None:
        self._tokens = tokens
        self.update()

    def paintEvent(self, event) -> None:
        if self._tokens is None:
            return

        p = QPainter(self)
        p.setRenderHint(RENDER_AA)

        rect = QRectF(self.rect()).adjusted(6, 6, -6, -6)
        fill_col = QColor(24, 24, 27, 224) if self._tokens.is_dark else QColor(255, 241, 242, 232)
        border_col = QColor(self._tokens.overlay_border)
        title_col = QColor(self._tokens.text_primary)
        sub_col = QColor(self._tokens.text_secondary)

        # 半透明圆角底 + 玫红虚线框
        p.setBrush(QBrush(fill_col))
        pen = QPen(border_col, 2.2, PEN_DASH)
        p.setPen(pen)
        p.drawRoundedRect(rect, 11, 11)

        cx = rect.center().x()
        cy = rect.center().y() - 18

        # 矢量托盘 + 向下箭头图标
        p.setPen(PEN_NONE)
        badge_rect = QRectF(cx - 28, cy - 34, 56, 56)
        badge_bg = QColor(244, 63, 94, 48) if self._tokens.is_dark else QColor(225, 29, 72, 28)
        p.setBrush(QBrush(badge_bg))
        p.drawRoundedRect(badge_rect, 14, 14)

        arrow_pen = QPen(border_col, 3.0)
        p.setPen(arrow_pen)
        p.drawLine(QtCore.QPointF(cx, cy - 20), QtCore.QPointF(cx, cy + 4))

        arrow_head = QtGui.QPolygonF([
            QtCore.QPointF(cx - 9, cy - 4),
            QtCore.QPointF(cx, cy + 6),
            QtCore.QPointF(cx + 9, cy - 4),
        ])
        p.drawPolyline(arrow_head)

        # 底部托盘横线
        tray_line = QtGui.QPolygonF([
            QtCore.QPointF(cx - 14, cy + 6),
            QtCore.QPointF(cx - 14, cy + 12),
            QtCore.QPointF(cx + 14, cy + 12),
            QtCore.QPointF(cx + 14, cy + 6),
        ])
        p.drawPolyline(tray_line)

        # 主标题
        p.setPen(title_col)
        p.setFont(make_ui_font(12.5, bold=True))
        title_rect = QRectF(rect.left() + 24, cy + 32, rect.width() - 48, 30)
        p.drawText(title_rect, ALIGN_CENTER, self._title)

        # 副标题
        p.setPen(sub_col)
        p.setFont(make_ui_font(8.5, bold=False))
        sub_rect = QRectF(rect.left() + 24, cy + 62, rect.width() - 48, 24)
        p.drawText(sub_rect, ALIGN_CENTER, self._subtitle)

        p.end()
````

---

### 70. `Z-Modules\code-pack\widgets\file_tree.py`

* **文件名**：`file_tree.py`
* **相对路径**：`Z-Modules\code-pack\widgets\file_tree.py`
* **绝对路径**：`C:\Users\raymond\Desktop\Hotkey-R\Z-Modules\code-pack\widgets\file_tree.py`
* **文件类型**：Python 脚本 (`.py`)
* **代码行数**：543 行

````python
# -*- coding: utf-8 -*-
"""
多级可折叠三态勾选树组件:
- 自绘展开/折叠三角指示器 (明暗双主题清晰可见)
- 矢量文件夹/文件状态图标
- 单击 Include 列即时切换，双击文件切换 / 文件夹展开，Space 批量切换，Delete 移除
- 关键词过滤时不破坏原有展开/折叠状态
- 空状态直接在 viewport 内绘制拖拽引导文案
"""

from pathlib import Path
from typing import Iterable, Optional

from modules.packager import CodePackagerEngine, TrieNode
from modules.qt_compat import (
    ALIGN_CENTER,
    ALIGN_LEFT,
    ALIGN_RIGHT,
    ALIGN_VCENTER,
    CONTEXT_CUSTOM,
    KEY_DELETE,
    KEY_SPACE,
    MOUSE_LEFT,
    NO_DRAG_DROP,
    PEN_NONE,
    RENDER_AA,
    RESIZE_FIXED,
    RESIZE_STRETCH,
    ROLE_USER,
    SCROLL_PER_PIXEL,
    SCROLLBAR_OFF,
    SELECTION_EXTENDED,
    QBrush,
    QColor,
    QMenu,
    QPainter,
    QSize,
    QTreeWidget,
    QTreeWidgetItem,
    QtCore,
    QtGui,
    Signal,
    exec_menu,
    make_ui_font,
)
from modules.theme import ThemeTokens, make_tree_icon, menu_qss, tree_qss


class FileTreeWidget(QTreeWidget):
    # Signal 必须在类体定义阶段声明，供 Qt5/Qt6 元对象系统注册
    state_changed = Signal(str)
    reveal_requested = Signal(object)
    import_folder_requested = Signal()
    import_files_requested = Signal()

    def __init__(self, engine: CodePackagerEngine, parent=None):
        super().__init__(parent)
        self.engine = engine
        self._tokens: Optional[ThemeTokens] = None
        self._filter_text: str = ""
        self._expanded_states: dict[str, bool] = {}
        self._is_rebuilding: bool = False
        self._icon_cache: dict[tuple[str, bool, bool], QtGui.QIcon] = {}

        # 禁用内部节点拖拽，并放在其后开启外部拖放接收 (由主窗口 eventFilter 统一处理)
        self.setDragEnabled(False)
        self.setDragDropMode(NO_DRAG_DROP)
        self.setAcceptDrops(True)
        self.viewport().setAcceptDrops(True)

        self.setColumnCount(5)
        self.setHeaderLabels(["Folder & File Structure (A-Z)", "Include", "Lines", "Size", "Type"])
        self.setSelectionMode(SELECTION_EXTENDED)
        self.setVerticalScrollMode(SCROLL_PER_PIXEL)
        self.setHorizontalScrollBarPolicy(SCROLLBAR_OFF)
        self.setContextMenuPolicy(CONTEXT_CUSTOM)
        self.setUniformRowHeights(True)
        self.setAnimated(False)
        self.setIndentation(18)
        self.setIconSize(QSize(16, 16))
        self.setRootIsDecorated(True)
        self.setAllColumnsShowFocus(False)

        header = self.header()
        header.setStretchLastSection(False)
        header.setSectionResizeMode(0, RESIZE_STRETCH)
        for col, width in ((1, 98), (2, 78), (3, 84), (4, 72)):
            header.setSectionResizeMode(col, RESIZE_FIXED)
            self.setColumnWidth(col, width)
        header.setDefaultAlignment(ALIGN_CENTER)

        h_item = self.headerItem()
        if h_item is not None:
            h_item.setTextAlignment(0, ALIGN_LEFT | ALIGN_VCENTER)
            h_item.setTextAlignment(1, ALIGN_CENTER)
            h_item.setTextAlignment(2, ALIGN_RIGHT | ALIGN_VCENTER)
            h_item.setTextAlignment(3, ALIGN_RIGHT | ALIGN_VCENTER)
            h_item.setTextAlignment(4, ALIGN_CENTER)

        self.itemExpanded.connect(self._on_item_expanded)
        self.itemCollapsed.connect(self._on_item_collapsed)
        self.customContextMenuRequested.connect(self._on_context_menu)

    # -------------------- 主题与图标 --------------------
    def _get_icon(self, kind: str, is_dark: bool, active: bool = True) -> QtGui.QIcon:
        key = (kind, is_dark, active)
        if key not in self._icon_cache:
            self._icon_cache[key] = make_tree_icon(kind, is_dark=is_dark, active=active)
        return self._icon_cache[key]

    def apply_theme(self, tokens: ThemeTokens) -> None:
        self._tokens = tokens
        self.setStyleSheet(tree_qss(tokens))
        self.rebuild()

    # -------------------- 过滤与重建 --------------------
    def set_filter(self, keyword: str) -> None:
        new_kw = keyword.strip().lower()
        if new_kw == self._filter_text:
            return
        self._filter_text = new_kw
        self.rebuild()

    def _on_item_expanded(self, item: QTreeWidgetItem) -> None:
        if self._is_rebuilding or self._filter_text:
            return
        meta = item.data(0, ROLE_USER)
        if isinstance(meta, dict) and meta.get("type") == "dir":
            self._expanded_states[meta["key"]] = True

    def _on_item_collapsed(self, item: QTreeWidgetItem) -> None:
        if self._is_rebuilding or self._filter_text:
            return
        meta = item.data(0, ROLE_USER)
        if isinstance(meta, dict) and meta.get("type") == "dir":
            self._expanded_states[meta["key"]] = False

    def _node_has_match(self, node: TrieNode, kw: str) -> bool:
        if not kw:
            return True
        if kw in node.name.lower():
            return True
        for entry in node.files:
            if kw in entry.name.lower() or kw in entry.rel_path.lower():
                return True
        return any(self._node_has_match(sub, kw) for sub in node.dirs.values())

    def rebuild(self) -> None:
        """依据 engine.build_trie() 重建多级目录树并保持滚动与展开状态"""
        if self._tokens is None:
            return

        vscroll = self.verticalScrollBar().value()
        prev_keys = {
            item.data(0, ROLE_USER).get("key")
            for item in self.selectedItems()
            if isinstance(item.data(0, ROLE_USER), dict)
        }

        self._is_rebuilding = True
        self.setUpdatesEnabled(False)
        try:
            self.clear()
            trie_root = self.engine.build_trie()
            is_dark = self._tokens.is_dark
            kw = self._filter_text

            dir_font = make_ui_font(8.5, bold=True)
            file_font = make_ui_font(8.5, bold=False)
            status_font = make_ui_font(8.0, bold=True)

            col_primary = QColor(self._tokens.text_primary)
            col_secondary = QColor(self._tokens.text_secondary)
            col_muted = QColor(self._tokens.text_muted)
            col_rose = QColor(self._tokens.rose)
            col_orange = QColor(self._tokens.orange)

            def _insert_children(parent_widget, node: TrieNode, parent_matched: bool = False) -> None:
                # 1. 目录优先 A-Z 排序
                for d_name in sorted(node.dirs.keys(), key=str.lower):
                    dir_node = node.dirs[d_name]
                    dir_self_match = bool(kw) and (kw in d_name.lower())
                    if kw and not parent_matched and not self._node_has_match(dir_node, kw):
                        continue

                    desc = dir_node.descendants
                    inc_files = [p for p in desc if p in self.engine.entries and self.engine.entries[p].included]
                    total_cnt = len(desc)
                    inc_cnt = len(inc_files)

                    if total_cnt > 0 and inc_cnt == total_cnt:
                        status_txt = "[✔] All"
                        icon_kind = "folder_all"
                        status_col = col_orange
                        name_col = col_primary
                    elif inc_cnt == 0:
                        status_txt = "[ ] None"
                        icon_kind = "folder_none"
                        status_col = col_muted
                        name_col = col_secondary
                    else:
                        status_txt = f"[-] {inc_cnt}/{total_cnt}"
                        icon_kind = "folder_partial"
                        status_col = col_rose
                        name_col = col_primary

                    sum_lines = sum(self.engine.entries[p].lines for p in inc_files)
                    item = QTreeWidgetItem([
                        d_name,
                        status_txt,
                        f"{sum_lines:,}" if sum_lines > 0 else "-",
                        "-",
                        "Folder",
                    ])
                    item.setIcon(0, self._get_icon(icon_kind, is_dark))
                    item.setFont(0, dir_font)
                    item.setFont(1, status_font)
                    item.setFont(2, file_font)
                    item.setFont(3, file_font)
                    item.setFont(4, file_font)

                    item.setForeground(0, QBrush(name_col))
                    item.setForeground(1, QBrush(status_col))
                    item.setForeground(2, QBrush(col_secondary))
                    item.setForeground(3, QBrush(col_muted))
                    item.setForeground(4, QBrush(col_muted))

                    item.setTextAlignment(1, ALIGN_CENTER)
                    item.setTextAlignment(2, ALIGN_RIGHT | ALIGN_VCENTER)
                    item.setTextAlignment(3, ALIGN_RIGHT | ALIGN_VCENTER)
                    item.setTextAlignment(4, ALIGN_CENTER)

                    meta = {
                        "type": "dir",
                        "key": dir_node.node_key,
                        "name": d_name,
                        "descendants": list(desc),
                    }
                    item.setData(0, ROLE_USER, meta)
                    item.setToolTip(0, f"文件夹: {d_name} ({inc_cnt}/{total_cnt} 已选中)")

                    if isinstance(parent_widget, QTreeWidget):
                        parent_widget.addTopLevelItem(item)
                    else:
                        parent_widget.addChild(item)

                    should_expand = True if kw else self._expanded_states.get(dir_node.node_key, True)
                    item.setExpanded(should_expand)

                    if dir_node.node_key in prev_keys:
                        item.setSelected(True)

                    _insert_children(item, dir_node, parent_matched=(parent_matched or dir_self_match))

                # 2. 文件 A-Z 排序
                for entry in sorted(node.files, key=lambda e: e.name.lower()):
                    if kw and not parent_matched:
                        if kw not in entry.name.lower() and kw not in entry.rel_path.lower():
                            continue

                    inc = entry.included
                    status_txt = "[✔] Yes" if inc else "[ ] No"
                    item = QTreeWidgetItem([
                        entry.name,
                        status_txt,
                        f"{entry.lines:,}",
                        entry.size_label,
                        entry.ext,
                    ])
                    item.setIcon(0, self._get_icon("file", is_dark, active=inc))
                    item.setFont(0, file_font)
                    item.setFont(1, status_font)
                    item.setFont(2, file_font)
                    item.setFont(3, file_font)
                    item.setFont(4, file_font)

                    name_col = col_primary if inc else col_muted
                    status_col = col_rose if inc else col_muted
                    aux_col = col_secondary if inc else col_muted

                    item.setForeground(0, QBrush(name_col))
                    item.setForeground(1, QBrush(status_col))
                    item.setForeground(2, QBrush(aux_col))
                    item.setForeground(3, QBrush(aux_col))
                    item.setForeground(4, QBrush(aux_col))

                    item.setTextAlignment(1, ALIGN_CENTER)
                    item.setTextAlignment(2, ALIGN_RIGHT | ALIGN_VCENTER)
                    item.setTextAlignment(3, ALIGN_RIGHT | ALIGN_VCENTER)
                    item.setTextAlignment(4, ALIGN_CENTER)

                    f_key = f"file:{entry.path}"
                    item.setData(0, ROLE_USER, {
                        "type": "file",
                        "key": f_key,
                        "path": entry.path,
                        "descendants": [entry.path],
                    })
                    item.setToolTip(0, entry.rel_path)

                    if isinstance(parent_widget, QTreeWidget):
                        parent_widget.addTopLevelItem(item)
                    else:
                        parent_widget.addChild(item)

                    if f_key in prev_keys:
                        item.setSelected(True)

            _insert_children(self, trie_root)
            self.verticalScrollBar().setValue(vscroll)
        finally:
            self.setUpdatesEnabled(True)
            self._is_rebuilding = False
            self.viewport().update()

    # -------------------- 展开/折叠全部 --------------------
    def expand_all_nodes(self) -> None:
        self._expanded_states = {k: True for k in self._expanded_states}
        self._is_rebuilding = True
        try:
            self.expandAll()
            self._record_all_expanded(True)
        finally:
            self._is_rebuilding = False

    def collapse_all_nodes(self) -> None:
        self._is_rebuilding = True
        try:
            self.collapseAll()
            self._record_all_expanded(False)
        finally:
            self._is_rebuilding = False

    def _record_all_expanded(self, state: bool) -> None:
        def _walk(item: QTreeWidgetItem) -> None:
            meta = item.data(0, ROLE_USER)
            if isinstance(meta, dict) and meta.get("type") == "dir":
                self._expanded_states[meta["key"]] = state
            for i in range(item.childCount()):
                _walk(item.child(i))

        for idx in range(self.topLevelItemCount()):
            _walk(self.topLevelItem(idx))

    # -------------------- 自绘分支三角 & 空态提示 --------------------
    def drawBranches(self, painter: QPainter, rect: QtCore.QRect, index: QtCore.QModelIndex) -> None:
        if not self.model().hasChildren(index):
            return

        painter.save()
        painter.setRenderHint(RENDER_AA)
        painter.setPen(PEN_NONE)

        if self._tokens is not None:
            col = QColor(self._tokens.chevron_active if self.isExpanded(index) else self._tokens.chevron_color)
        else:
            col = QColor("#A1A1AA")
        painter.setBrush(QBrush(col))

        cx = float(rect.right()) - 8.0
        cy = float(rect.center().y()) + 0.5

        if self.isExpanded(index):
            tri = QtGui.QPolygonF([
                QtCore.QPointF(cx - 4.2, cy - 2.3),
                QtCore.QPointF(cx + 4.2, cy - 2.3),
                QtCore.QPointF(cx, cy + 3.1),
            ])
        else:
            tri = QtGui.QPolygonF([
                QtCore.QPointF(cx - 2.5, cy - 4.2),
                QtCore.QPointF(cx + 3.0, cy),
                QtCore.QPointF(cx - 2.5, cy + 4.2),
            ])
        painter.drawPolygon(tri)
        painter.restore()

    def paintEvent(self, event) -> None:
        super().paintEvent(event)
        if self.topLevelItemCount() > 0 or self._tokens is None:
            return

        p = QPainter(self.viewport())
        p.setRenderHint(RENDER_AA)
        rect = self.viewport().rect()

        if not self.engine.entries:
            title = "拖入文件夹或代码文件开始打包"
            sub = "支持多选混合拖放，或点击下方按钮导入"
        else:
            title = "未找到匹配的候选文件"
            sub = f"当前筛选关键词: {self._filter_text}"

        p.setPen(QColor(self._tokens.text_secondary))
        p.setFont(make_ui_font(10.5, bold=True))
        p.drawText(rect.adjusted(20, -18, -20, -18), ALIGN_CENTER, title)

        p.setPen(QColor(self._tokens.text_muted))
        p.setFont(make_ui_font(8.5, bold=False))
        p.drawText(rect.adjusted(20, 26, -20, 26), ALIGN_CENTER, sub)
        p.end()

    # -------------------- 鼠标与键盘交互 --------------------
    def _collect_paths(self, items: Iterable[QTreeWidgetItem]) -> list[Path]:
        seen: set[Path] = set()
        result: list[Path] = []
        for item in items:
            meta = item.data(0, ROLE_USER)
            if not isinstance(meta, dict):
                continue
            for p in meta.get("descendants", []):
                if p not in seen:
                    seen.add(p)
                    result.append(p)
        return result

    def mousePressEvent(self, event) -> None:
        if event.button() == MOUSE_LEFT:
            idx = self.indexAt(event.pos())
            if idx.isValid() and idx.column() == 1:
                item = self.itemFromIndex(idx)
                if item is not None:
                    self._toggle_item_and_notify(item)
                    return
        super().mousePressEvent(event)

    def mouseDoubleClickEvent(self, event) -> None:
        if event.button() == MOUSE_LEFT:
            idx = self.indexAt(event.pos())
            if idx.isValid():
                if idx.column() == 1:
                    return
                item = self.itemFromIndex(idx)
                if item is not None:
                    meta = item.data(0, ROLE_USER)
                    if isinstance(meta, dict) and meta.get("type") == "file":
                        self._toggle_item_and_notify(item)
                        return
        super().mouseDoubleClickEvent(event)

    def keyPressEvent(self, event) -> None:
        key = event.key()
        if key == KEY_SPACE:
            self.toggle_selected_items()
            return
        if key == KEY_DELETE:
            self.remove_selected_items()
            return
        super().keyPressEvent(event)

    def _toggle_item_and_notify(self, item: QTreeWidgetItem) -> None:
        paths = self._collect_paths([item])
        if paths:
            self.engine.toggle_paths(paths)
            self.rebuild()
            self._emit_changed()

    def toggle_selected_items(self) -> None:
        paths = self._collect_paths(self.selectedItems())
        if paths:
            self.engine.toggle_paths(paths)
            self.rebuild()
            self._emit_changed()

    def remove_selected_items(self) -> None:
        paths = self._collect_paths(self.selectedItems())
        if paths:
            removed = self.engine.remove_paths(paths)
            if removed > 0:
                self.rebuild()
                self._emit_changed(f"已从列表移除 {removed} 个文件")

    # -------------------- 右键菜单 --------------------
    def _on_context_menu(self, pos) -> None:
        if self._tokens is None:
            return
        item = self.itemAt(pos)
        menu = QMenu(self)
        menu.setFont(make_ui_font(8.5, bold=False))
        menu.setStyleSheet(menu_qss(self._tokens))

        if item is not None:
            if not item.isSelected():
                self.clearSelection()
                item.setSelected(True)
            selected_paths = self._collect_paths(self.selectedItems())
            meta = item.data(0, ROLE_USER) or {}
            is_file = meta.get("type") == "file"

            act_toggle = menu.addAction("切换勾选状态 (Space)")
            act_inc = menu.addAction("全部勾选")
            act_exc = menu.addAction("全部取消勾选")
            menu.addSeparator()
            act_reveal = menu.addAction("在资源管理器中定位")
            act_remove = menu.addAction(f"从列表中移除 ({len(selected_paths)})")
            menu.addSeparator()
            act_expand = menu.addAction("展开全部")
            act_collapse = menu.addAction("折叠全部")

            chosen = exec_menu(menu, self.viewport().mapToGlobal(pos))
            if chosen == act_toggle:
                self.engine.toggle_paths(selected_paths)
                self.rebuild()
                self._emit_changed()
            elif chosen == act_inc:
                self.engine.toggle_paths(selected_paths, target_state=True)
                self.rebuild()
                self._emit_changed()
            elif chosen == act_exc:
                self.engine.toggle_paths(selected_paths, target_state=False)
                self.rebuild()
                self._emit_changed()
            elif chosen == act_reveal and selected_paths:
                target = meta["path"] if is_file and "path" in meta else selected_paths[0].parent
                self.reveal_requested.emit(target)
            elif chosen == act_remove:
                removed = self.engine.remove_paths(selected_paths)
                self.rebuild()
                self._emit_changed(f"已从列表移除 {removed} 个文件")
            elif chosen == act_expand:
                self.expand_all_nodes()
            elif chosen == act_collapse:
                self.collapse_all_nodes()
        else:
            act_add_dir = menu.addAction("导入文件夹...")
            act_add_files = menu.addAction("添加文件...")
            menu.addSeparator()
            act_expand = menu.addAction("展开全部")
            act_collapse = menu.addAction("折叠全部")

            chosen = exec_menu(menu, self.viewport().mapToGlobal(pos))
            if chosen == act_add_dir:
                self.import_folder_requested.emit()
            elif chosen == act_add_files:
                self.import_files_requested.emit()
            elif chosen == act_expand:
                self.expand_all_nodes()
            elif chosen == act_collapse:
                self.collapse_all_nodes()

    # -------------------- 信号发射 --------------------
    def _emit_changed(self, note: str = "") -> None:
        self.state_changed.emit(note)
````

---

### 71. `Z-Modules\code-pack\widgets\setting_panel.py`

* **文件名**：`setting_panel.py`
* **相对路径**：`Z-Modules\code-pack\widgets\setting_panel.py`
* **绝对路径**：`C:\Users\raymond\Desktop\Hotkey-R\Z-Modules\code-pack\widgets\setting_panel.py`
* **文件类型**：Python 脚本 (`.py`)
* **代码行数**：202 行

````python
# -*- coding: utf-8 -*-
"""
可折叠 Setting 设置面板 (参考 window_list_server.py):
- 透明度滑块 (0% 白底实体 / 1%~95% 深灰黑通透玻璃) 与快捷预设
- 常用行为开关: 置顶窗口 / 自动复制文件对象 / 扫描全部文本 / 15057 通知 / 完成后询问定位 / 目录树 / 图片索引
"""

from modules.config import AppConfig, clamp_transparency
from modules.qt_compat import (
    CURSOR_POINTER,
    FOCUS_NO,
    ORIENT_HORIZONTAL,
    QCheckBox,
    QFrame,
    QHBoxLayout,
    QLabel,
    QPushButton,
    QSlider,
    QVBoxLayout,
    Signal,
    make_ui_font,
)
from modules.theme import (
    ThemeTokens,
    button_qss,
    checkbox_qss,
    pill_badge_qss,
    setting_panel_qss,
    slider_qss,
)

PRESETS = [
    ("0% 白底", 0),
    ("20%", 20),
    ("40%", 40),
    ("70%", 70),
    ("95% (最低5%)", 95),
]


class SettingPanel(QFrame):
    transparency_changed = Signal(int)
    option_changed = Signal(str, bool)

    def __init__(self, config: AppConfig, parent=None):
        super().__init__(parent)
        self.setObjectName("settingPanel")
        self.setVisible(False)
        self._transparency = clamp_transparency(config.transparency)
        self._tokens: ThemeTokens = None

        self._init_ui(config)

    def _init_ui(self, config: AppConfig) -> None:
        root = QVBoxLayout(self)
        root.setContentsMargins(12, 10, 12, 10)
        root.setSpacing(8)

        # ---- 顶部标题与当前透明度标签 ----
        top_row = QHBoxLayout()
        top_row.setContentsMargins(0, 0, 0, 0)
        top_row.setSpacing(6)

        self.title_lbl = QLabel("Setting · 透明度与偏好", self)
        self.title_lbl.setFont(make_ui_font(8.5, bold=True))

        self.opacity_lbl = QLabel("", self)
        self.opacity_lbl.setFont(make_ui_font(8, bold=True))

        top_row.addWidget(self.title_lbl)
        top_row.addStretch(1)
        top_row.addWidget(self.opacity_lbl)
        root.addLayout(top_row)

        # ---- 滑块 ----
        self.opacity_slider = QSlider(ORIENT_HORIZONTAL, self)
        self.opacity_slider.setRange(0, 95)
        self.opacity_slider.setSingleStep(1)
        self.opacity_slider.setPageStep(5)
        self.opacity_slider.setValue(self._transparency)
        self.opacity_slider.setCursor(CURSOR_POINTER)
        self.opacity_slider.setFocusPolicy(FOCUS_NO)
        self.opacity_slider.valueChanged.connect(self._on_slider_changed)
        root.addWidget(self.opacity_slider)

        # ---- 快捷透明度预设 ----
        preset_row = QHBoxLayout()
        preset_row.setContentsMargins(0, 0, 0, 0)
        preset_row.setSpacing(6)

        self.preset_buttons: list[tuple[QPushButton, int]] = []
        for label_txt, val in PRESETS:
            btn = QPushButton(label_txt, self)
            btn.setCursor(CURSOR_POINTER)
            btn.setFocusPolicy(FOCUS_NO)
            btn.setFont(make_ui_font(7.5, bold=True))
            btn.clicked.connect(lambda checked=False, v=val: self._on_preset_clicked(v))
            preset_row.addWidget(btn)
            self.preset_buttons.append((btn, val))
        root.addLayout(preset_row)

        # ---- 分隔线 ----
        self.divider = QFrame(self)
        self.divider.setFixedHeight(1)
        root.addWidget(self.divider)

        # ---- 行为开关组 (三行布局，适配最小窗口宽度) ----
        self.option_checks: dict[str, QCheckBox] = {}
        options_rows = [
            [
                ("always_on_top", "置顶窗口", "方便从资源管理器连续拖入文件/文件夹"),
                ("auto_copy_file", "自动复制 .md 文件对象", "打包完成后以 CF_HDROP 文件对象写入剪贴板"),
                ("scan_all_text", "扫描全部文本文件", "导入文件夹时收录非白名单的纯文本文件"),
            ],
            [
                ("toast_enabled", "15057 Toast 通知", "向伴随通知服务推送状态提示"),
                ("reveal_prompt", "打包后询问定位", "完成后弹窗询问是否在资源管理器选中文件"),
            ],
            [
                ("include_dir_tree", "生成目录树", "在 Markdown 开头生成混合目录树（代码与 [IMG] 图片）"),
                ("include_image_index", "生成图片索引", "扫描并独立列出图片索引表（含 .svg，仅索引不打包内容）"),
            ],
        ]

        for row_defs in options_rows:
            opts_row = QHBoxLayout()
            opts_row.setContentsMargins(0, 0, 0, 0)
            opts_row.setSpacing(16)
            for field_name, label, tip in row_defs:
                chk = QCheckBox(label, self)
                chk.setCursor(CURSOR_POINTER)
                chk.setFocusPolicy(FOCUS_NO)
                chk.setFont(make_ui_font(8, bold=False))
                chk.setToolTip(tip)
                chk.setChecked(bool(getattr(config, field_name, False)))
                chk.toggled.connect(lambda state, key=field_name: self.option_changed.emit(key, bool(state)))
                opts_row.addWidget(chk)
                self.option_checks[field_name] = chk
            opts_row.addStretch(1)
            root.addLayout(opts_row)

        self._update_opacity_label()

    def _update_opacity_label(self) -> None:
        t = self._transparency
        if t == 0:
            self.opacity_lbl.setText("0% (白底)")
        elif t == 95:
            self.opacity_lbl.setText("95% (最低5%可见)")
        else:
            self.opacity_lbl.setText(f"{t}% (可见{100 - t}%)")

    def _on_slider_changed(self, value: int) -> None:
        self._transparency = clamp_transparency(value)
        self._update_opacity_label()
        self.transparency_changed.emit(self._transparency)

    def _on_preset_clicked(self, value: int) -> None:
        clamped = clamp_transparency(value)
        if self.opacity_slider.value() != clamped:
            self.opacity_slider.setValue(clamped)
        else:
            self._transparency = clamped
            self._update_opacity_label()
            self.transparency_changed.emit(clamped)

    def set_transparency(self, value: int, emit_signal: bool = False) -> None:
        clamped = clamp_transparency(value)
        self._transparency = clamped
        self.opacity_slider.blockSignals(True)
        self.opacity_slider.setValue(clamped)
        self.opacity_slider.blockSignals(False)
        self._update_opacity_label()
        if self._tokens is not None:
            self._refresh_preset_styles(self._tokens)
        if emit_signal:
            self.transparency_changed.emit(clamped)

    def sync_from_config(self, config: AppConfig) -> None:
        self.set_transparency(config.transparency, emit_signal=False)
        for key, chk in self.option_checks.items():
            chk.blockSignals(True)
            chk.setChecked(bool(getattr(config, key, False)))
            chk.blockSignals(False)

    def _refresh_preset_styles(self, tokens: ThemeTokens) -> None:
        for btn, p_val in self.preset_buttons:
            variant = "primary_rose" if p_val == self._transparency else "neutral"
            btn.setStyleSheet(button_qss(tokens, variant=variant, padding="3px 8px", radius=5))

    def apply_theme(self, tokens: ThemeTokens) -> None:
        self._tokens = tokens
        self.setStyleSheet(setting_panel_qss(tokens))
        self.title_lbl.setStyleSheet(f"color: {tokens.text_primary}; background: transparent; border: none;")
        self.opacity_lbl.setStyleSheet(pill_badge_qss(tokens, variant="rose"))
        self.opacity_slider.setStyleSheet(slider_qss(tokens))
        self.divider.setStyleSheet(f"background-color: {tokens.divider}; border: none;")
        self._refresh_preset_styles(tokens)

        chk_style = checkbox_qss(tokens)
        for chk in self.option_checks.values():
            chk.setStyleSheet(chk_style)
````

---

### 72. `Z-Modules\code-pack\widgets\main_Windows\__init__.py`

* **文件名**：`__init__.py`
* **相对路径**：`Z-Modules\code-pack\widgets\main_Windows\__init__.py`
* **绝对路径**：`C:\Users\raymond\Desktop\Hotkey-R\Z-Modules\code-pack\widgets\main_Windows\__init__.py`
* **文件类型**：Python 脚本 (`.py`)
* **代码行数**：13 行

````python
# -*- coding: utf-8 -*-
"""
CodeContext 主窗口模块化包:
- window_chrome: 无边框边缘缩放、拖动移动、双击最大化与 Win32 置顶切换
- drag_drop: Qt OLE 多格式拖放与管理员模式 WM_DROPFILES 原生过滤器
- ui_builder: 界面控件装配与双主题 QSS 应用
- pack_actions: 导入、目录切换、批量勾选、打包、剪贴板文件复制与定位
- window: CodePackMainWindow 主窗口协调器
"""

from widgets.main_Windows.window import CodePackMainWindow

__all__ = ["CodePackMainWindow"]
````

---

### 73. `Z-Modules\code-pack\widgets\main_Windows\drag_drop.py`

* **文件名**：`drag_drop.py`
* **相对路径**：`Z-Modules\code-pack\widgets\main_Windows\drag_drop.py`
* **绝对路径**：`C:\Users\raymond\Desktop\Hotkey-R\Z-Modules\code-pack\widgets\main_Windows\drag_drop.py`
* **文件类型**：Python 脚本 (`.py`)
* **代码行数**：313 行

````python
# -*- coding: utf-8 -*-
"""
拖放导入控制模块:
- 普通权限: 全子控件启用 Qt OLE 拖放，经 eventFilter 统一解析并显示防抖高亮遮罩
  (支持 QUrl / text/uri-list / Windows FileNameW / 本地文本路径)
- 管理员权限: 关闭 Qt OLE 注册，改用 DragAcceptFiles + QAbstractNativeEventFilter
  接收 WM_DROPFILES，避免 UIPI 拦截
"""

from __future__ import annotations

import sys
from pathlib import Path
from typing import Callable, Optional

from modules.qt_compat import (
    ACTION_COPY,
    EV_DRAG_ENTER,
    EV_DRAG_LEAVE,
    EV_DRAG_MOVE,
    EV_DROP,
    QAbstractNativeEventFilter,
    QApplication,
    QTimer,
    QUrl,
    QWidget,
)
from modules.win_utils import enable_win32_file_drop, extract_paths_from_hdrop
from widgets.drop_overlay import DropOverlay

_WM_DROPFILES = 0x0233
if sys.platform == "win32":
    import ctypes
    from ctypes import wintypes

    class _WinMSG(ctypes.Structure):
        _fields_ = [
            ("hwnd", wintypes.HWND),
            ("message", wintypes.UINT),
            ("wParam", wintypes.WPARAM),
            ("lParam", wintypes.LPARAM),
            ("time", wintypes.DWORD),
            ("pt", wintypes.POINT),
        ]
else:
    _WinMSG = None


def safe_path_exists(candidate: str) -> bool:
    if not candidate:
        return False
    try:
        return Path(candidate).exists()
    except OSError:
        return False


def extract_local_paths(mime_data) -> list[Path]:
    """从 Qt QMimeData 中兼容提取本地文件与文件夹路径"""
    if mime_data is None:
        return []

    paths: list[Path] = []
    seen: set[str] = set()

    def _append_path(raw: str) -> None:
        cleaned = (raw or "").strip().strip('"\'')
        if not cleaned or not safe_path_exists(cleaned):
            return
        key = cleaned.lower()
        if key not in seen:
            seen.add(key)
            paths.append(Path(cleaned))

    # 1. 标准 QUrl 列表（资源管理器、桌面等主要来源）
    if mime_data.hasUrls():
        for url in mime_data.urls():
            local = url.toLocalFile() if (url.isLocalFile() or url.scheme().lower() == "file") else ""
            if local:
                _append_path(local)

    # 2. text/uri-list 原始字节兜底（VS Code / 跨工具来源）
    if not paths and mime_data.hasFormat("text/uri-list"):
        raw_bytes = bytes(mime_data.data("text/uri-list"))
        for line in raw_bytes.decode("utf-8", errors="ignore").splitlines():
            line = line.strip()
            if not line or line.startswith("#"):
                continue
            url = QUrl(line)
            local = url.toLocalFile() if (url.isLocalFile() or url.scheme().lower() == "file") else ""
            if local:
                _append_path(local)

    # 3. Windows FileNameW 格式兜底
    if not paths and mime_data.hasFormat('application/x-qt-windows-mime;value="FileNameW"'):
        raw_bytes = bytes(mime_data.data('application/x-qt-windows-mime;value="FileNameW"'))
        for chunk in raw_bytes.decode("utf-16-le", errors="ignore").split("\x00"):
            _append_path(chunk)

    # 4. 纯文本路径兜底（仅接收真实存在的本地路径）
    if not paths and mime_data.hasText():
        for line in mime_data.text().splitlines():
            _append_path(line)

    return paths


class _WinDropNativeFilter(QAbstractNativeEventFilter):
    """仅在管理员模式下安装的原生事件过滤器，用于安全接收 WM_DROPFILES"""

    def __init__(self, target_hwnd_getter: Callable[[], int], on_paths_dropped: Callable[[list[Path]], None]):
        super().__init__()
        self._get_hwnd = target_hwnd_getter
        self._on_paths_dropped = on_paths_dropped

    def nativeEventFilter(self, eventType, message):
        if sys.platform == "win32" and _WinMSG is not None:
            try:
                ev_name = eventType.data() if hasattr(eventType, "data") else bytes(eventType)
                if ev_name in (b"windows_generic_MSG", b"windows_dispatcher_MSG"):
                    msg_ptr = int(message)
                    if msg_ptr:
                        msg = _WinMSG.from_address(msg_ptr)
                        if msg.message == _WM_DROPFILES:
                            target_hwnd = int(self._get_hwnd() or 0)
                            msg_hwnd = int(msg.hwnd or 0)
                            if target_hwnd and msg_hwnd == target_hwnd:
                                dropped = extract_paths_from_hdrop(int(msg.wParam))
                                if dropped:
                                    self._on_paths_dropped(dropped)
                                return True, 0
            except Exception:
                pass
        return False, 0


class DragDropController:
    """统一管理普通权限 Qt OLE 拖放与管理员权限 WM_DROPFILES 兼容拖放"""

    def __init__(
        self,
        window: QWidget,
        overlay: DropOverlay,
        parent_card: QWidget,
        is_elevated: bool,
        on_paths_dropped: Callable[[list[Path]], None],
        on_elevated_ready: Optional[Callable[[], None]] = None,
        is_closing_getter: Optional[Callable[[], bool]] = None,
    ):
        self._window = window
        self._overlay = overlay
        self._parent_card = parent_card
        self._is_elevated = is_elevated
        self._on_paths_dropped = on_paths_dropped
        self._on_elevated_ready = on_elevated_ready
        self._is_closing = is_closing_getter or (lambda: False)

        self._drop_hwnd = 0
        self._native_configured = False
        self._native_filter: Optional[_WinDropNativeFilter] = None

        # 拖放遮罩防抖隐藏定时器，避免鼠标跨子控件时闪烁
        self._hide_timer = QTimer(window)
        self._hide_timer.setSingleShot(True)
        self._hide_timer.timeout.connect(self.hide_overlay)

    @property
    def is_elevated(self) -> bool:
        return self._is_elevated

    def configure_targets(self, enabled: Optional[bool] = None) -> None:
        """
        普通权限: 全部子控件（除 DropOverlay）开启 Qt OLE 拖放接收
        管理员权限: 全部关闭 Qt OLE 注册，避免与 WM_DROPFILES / UIPI 冲突
        """
        if enabled is None:
            enabled = not self._is_elevated
        for w in [self._window, *self._window.findChildren(QWidget)]:
            if w is self._overlay:
                w.setAcceptDrops(False)
                continue
            w.setAcceptDrops(enabled)

    def reset_native_state(self) -> None:
        self._drop_hwnd = 0
        self._native_configured = False

    def _dispatch_paths_async(self, paths: list[Path]) -> None:
        if self._is_closing() or not paths:
            return
        QTimer.singleShot(0, lambda p=list(paths): self._on_paths_dropped(p))

    def install_elevated_support(self) -> bool:
        """仅在管理员模式下启用 DragAcceptFiles + QAbstractNativeEventFilter"""
        if self._is_closing() or not self._is_elevated or sys.platform != "win32":
            return False
        try:
            hwnd = int(self._window.winId())
        except Exception:
            return False
        if not hwnd:
            return False

        if hwnd == self._drop_hwnd and self._native_configured:
            return True

        self._drop_hwnd = hwnd
        mode = enable_win32_file_drop(hwnd, use_wm_dropfiles=True, revoke_ole=False)
        self._native_configured = (mode == "wm_dropfiles")

        if self._native_configured and self._native_filter is None:
            app = QApplication.instance()
            if app is not None:
                self._native_filter = _WinDropNativeFilter(
                    target_hwnd_getter=lambda: self._drop_hwnd,
                    on_paths_dropped=self._dispatch_paths_async,
                )
                app.installNativeEventFilter(self._native_filter)

        if self._native_configured and self._on_elevated_ready is not None:
            self._on_elevated_ready()

        return self._native_configured

    def sync_overlay_geometry(self) -> None:
        self._overlay.setGeometry(self._parent_card.rect())
        if self._overlay.isVisible():
            self._overlay.raise_()

    def hide_overlay(self) -> None:
        self._overlay.setVisible(False)

    def schedule_hide_overlay(self) -> None:
        self._hide_timer.start(80)

    def _accept_drag_event(self, event) -> None:
        if hasattr(event, "possibleActions") and bool(event.possibleActions() & ACTION_COPY):
            event.setDropAction(ACTION_COPY)
            event.accept()
        else:
            event.acceptProposedAction()

    def handle_drag_enter(self, event) -> None:
        if self._is_elevated:
            event.ignore()
            return
        paths = extract_local_paths(event.mimeData())
        if paths:
            self._hide_timer.stop()
            self._accept_drag_event(event)
            self.sync_overlay_geometry()
            self._overlay.set_drop_info(item_count=len(paths))
            self._overlay.setVisible(True)
            self._overlay.raise_()
        else:
            event.ignore()

    def handle_drag_move(self, event) -> None:
        if self._is_elevated:
            event.ignore()
            return
        if extract_local_paths(event.mimeData()):
            self._hide_timer.stop()
            self._accept_drag_event(event)
        else:
            event.ignore()

    def handle_drop(self, event) -> None:
        self._hide_timer.stop()
        self._overlay.setVisible(False)
        if self._is_elevated:
            event.ignore()
            return
        paths = extract_local_paths(event.mimeData())
        if not paths:
            event.ignore()
            return
        self._accept_drag_event(event)
        self._dispatch_paths_async(paths)

    def handle_event(self, ev_type, obj, event) -> bool:
        """供主窗口 eventFilter 调用，统一拦截主窗口及其子控件的拖放事件"""
        if ev_type not in (EV_DRAG_ENTER, EV_DRAG_MOVE, EV_DRAG_LEAVE, EV_DROP):
            return False
        if self._is_elevated:
            return False
        if not (
            isinstance(obj, QWidget)
            and obj is not self._overlay
            and (obj is self._window or (not obj.isWindow() and self._window.isAncestorOf(obj)))
        ):
            return False

        if ev_type == EV_DRAG_ENTER:
            self.handle_drag_enter(event)
        elif ev_type == EV_DRAG_MOVE:
            self.handle_drag_move(event)
        elif ev_type == EV_DRAG_LEAVE:
            self.schedule_hide_overlay()
        else:
            self.handle_drop(event)
        return True

    def cleanup(self) -> None:
        self._hide_timer.stop()
        if self._native_filter is not None:
            app = QApplication.instance()
            if app is not None:
                try:
                    app.removeNativeEventFilter(self._native_filter)
                except Exception:
                    pass
            self._native_filter = None
````

---

### 74. `Z-Modules\code-pack\widgets\main_Windows\pack_actions.py`

* **文件名**：`pack_actions.py`
* **相对路径**：`Z-Modules\code-pack\widgets\main_Windows\pack_actions.py`
* **绝对路径**：`C:\Users\raymond\Desktop\Hotkey-R\Z-Modules\code-pack\widgets\main_Windows\pack_actions.py`
* **文件类型**：Python 脚本 (`.py`)
* **代码行数**：244 行

````python
# -*- coding: utf-8 -*-
"""
业务交互动作控制器:
- 文件夹/文件导入与树刷新 (同步展示图片索引数)
- 工作区根目录与导出目录切换
- 批量全选 / 全不选 / 反选 / 清空
- Markdown 打包、CF_HDROP 文件对象自动写入剪贴板与资源管理器定位
"""

from __future__ import annotations

from pathlib import Path
from typing import Callable

from modules.config import AppConfig
from modules.packager import CodePackagerEngine, ImportResult
from modules.qt_compat import MSG_NO, MSG_YES, QFileDialog, QMessageBox, QWidget
from modules.win_utils import copy_file_object_to_clipboard, reveal_in_explorer
from widgets.file_tree import FileTreeWidget


class PackActionsController:
    def __init__(
        self,
        window: QWidget,
        engine: CodePackagerEngine,
        config: AppConfig,
        tree: FileTreeWidget,
        on_status: Callable[[str, str], None],
        on_refresh_workspace: Callable[[], None],
        on_refresh_metrics: Callable[[], None],
        on_schedule_save: Callable[[], None],
        on_notify: Callable[[str, str], None],
    ):
        self._window = window
        self._engine = engine
        self._config = config
        self._tree = tree
        self._on_status = on_status
        self._on_refresh_workspace = on_refresh_workspace
        self._on_refresh_metrics = on_refresh_metrics
        self._on_schedule_save = on_schedule_save
        self._on_notify = on_notify

    # -------------------- 导入与目录切换 --------------------
    def import_paths(self, paths: list[Path], source_label: str = "导入") -> None:
        res: ImportResult = self._engine.import_paths(
            paths,
            scan_all_text=self._config.scan_all_text,
        )
        self._tree.rebuild()
        self._on_refresh_metrics()

        parts: list[str] = []
        if res.added_count > 0 or res.added_images_count == 0:
            parts.append(f"{source_label}新增 {res.added_count} 个文件")
        if res.added_images_count > 0:
            parts.append(f"索引图片 {res.added_images_count} 张")
        if res.skipped_count > 0:
            parts.append(f"跳过重复 {res.skipped_count}")
        if res.ignored_count > 0:
            parts.append(f"忽略不支持/二进制 {res.ignored_count}")
        msg = " · ".join(parts)

        accent = "primary" if (res.added_count > 0 or res.added_images_count > 0) else "orange"
        self._on_status(msg, accent)
        if res.added_count > 0 and res.added_images_count > 0:
            self._on_notify(f"已导入 {res.added_count} 个文件 · 索引 {res.added_images_count} 张图片", "success")
        elif res.added_count > 0:
            self._on_notify(f"已导入 {res.added_count} 个文件", "success")
        elif res.added_images_count > 0:
            self._on_notify(f"已索引 {res.added_images_count} 张图片", "info")

    def select_folder_dialog(self) -> None:
        target = QFileDialog.getExistingDirectory(
            self._window,
            "选择要导入的文件夹",
            str(self._engine.project_root),
        )
        if not target:
            return
        self.import_paths([Path(target)], source_label="目录扫描")

    def select_files_dialog(self) -> None:
        files, _ = QFileDialog.getOpenFileNames(
            self._window,
            "选择要添加的文件",
            str(self._engine.project_root),
        )
        if not files:
            return
        self.import_paths([Path(f) for f in files], source_label="手动添加")

    def change_root_directory(self) -> None:
        target = QFileDialog.getExistingDirectory(
            self._window,
            "切换 Root 工作区基准目录",
            str(self._engine.project_root),
        )
        if not target:
            return
        new_root = Path(target).resolve()
        self._engine.set_project_root(new_root)
        # 对落在新基准目录内的代码与图片条目重算相对路径，外部目录保留原有层级
        for p, entry in self._engine.entries.items():
            try:
                entry.rel_path = p.relative_to(new_root).as_posix()
            except ValueError:
                pass
        for p, img_entry in self._engine.image_entries.items():
            try:
                img_entry.rel_path = p.relative_to(new_root).as_posix()
            except ValueError:
                pass
        self._on_refresh_workspace()
        self._tree.rebuild()
        self._on_refresh_metrics()
        self._on_status(f"已切换基准目录: {new_root.name}", "primary")

    def change_output_directory(self) -> None:
        target = QFileDialog.getExistingDirectory(
            self._window,
            "选择 Markdown 导出目录",
            str(self._engine.output_dir),
        )
        if not target:
            return
        new_dir = Path(target).resolve()
        self._engine.set_output_dir(new_dir)
        self._config.output_dir = str(new_dir)
        self._on_schedule_save()
        self._on_refresh_workspace()
        self._on_refresh_metrics()
        self._on_status(f"导出目录已更新: {new_dir.name}", "orange")

    # -------------------- 勾选操作 --------------------
    def select_all(self) -> None:
        self._engine.select_all()
        self._tree.rebuild()
        self._on_refresh_metrics()
        self._on_status("已全选全部候选文件", "primary")

    def deselect_all(self) -> None:
        self._engine.deselect_all()
        self._tree.rebuild()
        self._on_refresh_metrics()
        self._on_status("已取消全部勾选", "normal")

    def invert_selection(self) -> None:
        self._engine.invert_selection()
        self._tree.rebuild()
        self._on_refresh_metrics()
        self._on_status("已反转勾选状态", "primary")

    def clear_all(self) -> None:
        if not self._engine.entries and not self._engine.image_entries:
            return
        self._engine.clear_all()
        self._tree.rebuild()
        self._on_refresh_metrics()
        self._on_status("列表与图片索引已清空 · 可继续拖入新文件或文件夹", "normal")

    # -------------------- 打包、剪贴板文件复制与定位 --------------------
    def generate_and_copy_pack(self) -> None:
        result = self._engine.generate_markdown_pack(
            include_dir_tree=self._config.include_dir_tree,
            include_image_index=self._config.include_image_index,
        )
        if not result.success or result.target_path is None:
            msg = result.error or "未知错误"
            self._on_status(f"打包失败: {msg}", "rose")
            QMessageBox.warning(self._window, "无法打包", msg)
            return

        target = result.target_path
        copied = False
        if self._config.auto_copy_file:
            copied = copy_file_object_to_clipboard(target, hwnd=0)

        self._on_refresh_metrics()
        img_suffix = f", {result.image_count} images" if result.image_count > 0 else ""

        if self._config.auto_copy_file:
            if copied:
                msg = f"已生成并复制 .md 文件对象: {target.name} ({result.file_count} files{img_suffix}) · 可直接 Ctrl+V"
                self._on_status(msg, "rose")
                self._on_notify(f"已打包并复制文件: {target.name}", "success")
            else:
                msg = f"已保存 {target.name}，但剪贴板文件写入失败"
                self._on_status(msg, "orange")
                self._on_notify(msg, "warning")
        else:
            msg = f"已保存: {target.name} ({result.file_count} files{img_suffix})"
            self._on_status(msg, "primary")
            self._on_notify(msg, "info")

        if self._config.reveal_prompt:
            copy_note = (
                "已将 Markdown 文件对象本身写入剪贴板，可在资源管理器、微信或 AI 对话框直接 Ctrl+V 粘贴附件。"
                if copied
                else ("已关闭自动复制文件对象。" if not self._config.auto_copy_file else "文件已保存，但剪贴板写入失败。")
            )
            img_line = f"索引图片: {result.image_count} 张\n" if result.image_count > 0 else ""
            ans = QMessageBox.question(
                self._window,
                "打包完成",
                f"生成文件: {target.name}\n"
                f"保存路径: {target.parent}\n"
                f"包含文件: {result.file_count} 个 · {result.total_lines:,} 行\n"
                f"{img_line}\n"
                f"{copy_note}\n\n"
                "是否在资源管理器中定位并选中该文件？",
                MSG_YES | MSG_NO,
                MSG_NO,
            )
            if ans == MSG_YES:
                reveal_in_explorer(target)

    def copy_latest_pack_manual(self) -> None:
        target = self._engine.find_latest_pack()
        if target is None:
            self._on_status("尚未生成打包文件，请先点击“打包并复制文件”", "orange")
            return

        if copy_file_object_to_clipboard(target, hwnd=0):
            self._engine.last_generated_file = target
            self._on_status(f"已复制文件对象到剪贴板: {target.name} · Ctrl+V 直接粘贴", "rose")
            self._on_notify(f"已复制文件对象: {target.name}", "success")
        else:
            self._on_status(f"复制失败: {target.name}", "rose")
            QMessageBox.warning(self._window, "复制失败", f"无法将文件对象写入剪贴板:\n{target}")

    def reveal_latest_pack(self) -> None:
        target = self._engine.find_latest_pack()
        if target is not None:
            reveal_in_explorer(target)
            self._on_status(f"已在资源管理器中定位: {target.name}", "primary")
        else:
            reveal_in_explorer(self._engine.output_dir)
            self._on_status("已打开导出目录", "normal")

    def reveal_target(self, target) -> None:
        if isinstance(target, Path):
            reveal_in_explorer(target)
````

---

### 75. `Z-Modules\code-pack\widgets\main_Windows\ui_builder.py`

* **文件名**：`ui_builder.py`
* **相对路径**：`Z-Modules\code-pack\widgets\main_Windows\ui_builder.py`
* **绝对路径**：`C:\Users\raymond\Desktop\Hotkey-R\Z-Modules\code-pack\widgets\main_Windows\ui_builder.py`
* **文件类型**：Python 脚本 (`.py`)
* **代码行数**：525 行

````python
# -*- coding: utf-8 -*-
"""
主窗口界面构建与主题应用模块:
- 装配无边框卡片、标题栏、工作区信息条、Setting 面板、筛选栏、树视图、工具栏与底栏
- 统一管理 ThemeTokens -> QSS 样式映射与状态文案/统计胶囊刷新
"""

from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path

from modules.config import APP_NAME, APP_SUBTITLE, AppConfig
from modules.packager import CodePackagerEngine, format_size
from modules.qt_compat import (
    CURSOR_POINTER,
    CURSOR_SIZEALL,
    FOCUS_NO,
    SP_EXPANDING,
    SP_PREFERRED,
    QColor,
    QFrame,
    QGraphicsDropShadowEffect,
    QHBoxLayout,
    QLabel,
    QLineEdit,
    QPushButton,
    QVBoxLayout,
    QWidget,
    make_ui_font,
)
from modules.theme import (
    ThemeTokens,
    button_qss,
    card_qss,
    path_tag_qss,
    pill_badge_qss,
    search_input_qss,
)
from widgets.drop_overlay import DropOverlay
from widgets.file_tree import FileTreeWidget
from widgets.setting_panel import SettingPanel


def elide_middle(text: str, max_len: int = 38) -> str:
    """长路径中间省略，保留盘符头部与末端目录名"""
    if len(text) <= max_len:
        return text
    keep = max(8, (max_len - 5) // 2)
    return f"{text[:keep]} ... {text[-keep:]}"


@dataclass
class MainWindowUI:
    outer_layout: QVBoxLayout
    card: QWidget
    shadow_effect: QGraphicsDropShadowEffect

    header_bar: QWidget
    lbl_title: QLabel
    lbl_subtitle: QLabel
    pill_target: QLabel
    btn_pin: QPushButton
    btn_setting: QPushButton
    btn_min: QPushButton
    btn_max: QPushButton
    btn_close: QPushButton

    workspace_bar: QWidget
    lbl_root_key: QLabel
    lbl_root_val: QLabel
    btn_change_root: QPushButton
    lbl_out_key: QLabel
    lbl_out_val: QLabel
    btn_change_out: QPushButton

    setting_panel: SettingPanel

    search_input: QLineEdit
    pill_count: QLabel
    pill_lines: QLabel
    pill_tokens: QLabel
    pill_images: QLabel

    tree_frame: QFrame
    tree: FileTreeWidget

    btn_add_dir: QPushButton
    btn_add_files: QPushButton
    btn_expand: QPushButton
    btn_collapse: QPushButton
    btn_sel_all: QPushButton
    btn_desel_all: QPushButton
    btn_invert: QPushButton
    btn_clear: QPushButton

    bottom_divider: QFrame
    lbl_status: QLabel
    btn_reveal: QPushButton
    btn_copy_latest: QPushButton
    btn_pack: QPushButton

    drop_overlay: DropOverlay


def build_main_window_ui(
    window: QWidget,
    config: AppConfig,
    engine: CodePackagerEngine,
) -> MainWindowUI:
    """构建主窗口全部子控件与布局，返回集中引用容器"""
    outer_layout = QVBoxLayout(window)
    outer_layout.setContentsMargins(10, 10, 10, 10)

    card = QWidget(window)
    card.setObjectName("mainCard")
    card.setMouseTracking(True)

    shadow_effect = QGraphicsDropShadowEffect(window)
    shadow_effect.setBlurRadius(26)
    shadow_effect.setOffset(0, 6)
    shadow_effect.setColor(QColor(24, 24, 27, 48))
    card.setGraphicsEffect(shadow_effect)

    card_layout = QVBoxLayout(card)
    card_layout.setContentsMargins(14, 12, 14, 12)
    card_layout.setSpacing(8)

    # ---------------- 1. 顶部可拖动标题栏 ----------------
    header_bar = QWidget(card)
    header_bar.setMouseTracking(True)
    header_bar.setCursor(CURSOR_SIZEALL)
    header_row = QHBoxLayout(header_bar)
    header_row.setContentsMargins(2, 0, 0, 0)
    header_row.setSpacing(7)

    lbl_title = QLabel(APP_NAME, header_bar)
    lbl_title.setFont(make_ui_font(12, bold=True))

    lbl_subtitle = QLabel(APP_SUBTITLE, header_bar)
    lbl_subtitle.setFont(make_ui_font(8, bold=False))

    pill_target = QLabel("", header_bar)
    pill_target.setFont(make_ui_font(8, bold=True))

    btn_pin = QPushButton("Pin" if config.always_on_top else "Unpin", header_bar)
    btn_pin.setCursor(CURSOR_POINTER)
    btn_pin.setFocusPolicy(FOCUS_NO)
    btn_pin.setFont(make_ui_font(8, bold=True))
    btn_pin.setToolTip("切换窗口置顶状态 (默认置顶，方便连续拖放文件)")

    btn_setting = QPushButton("setting", header_bar)
    btn_setting.setCursor(CURSOR_POINTER)
    btn_setting.setFocusPolicy(FOCUS_NO)
    btn_setting.setFont(make_ui_font(8, bold=True))
    btn_setting.setToolTip("展开/收起透明度与偏好设置")

    btn_min = QPushButton("—", header_bar)
    btn_min.setFixedSize(28, 24)
    btn_min.setCursor(CURSOR_POINTER)
    btn_min.setFocusPolicy(FOCUS_NO)
    btn_min.setFont(make_ui_font(9, bold=True))
    btn_min.setToolTip("最小化")

    btn_max = QPushButton("□", header_bar)
    btn_max.setFixedSize(28, 24)
    btn_max.setCursor(CURSOR_POINTER)
    btn_max.setFocusPolicy(FOCUS_NO)
    btn_max.setFont(make_ui_font(9.5, bold=True))
    btn_max.setToolTip("最大化 / 还原")

    btn_close = QPushButton("×", header_bar)
    btn_close.setFixedSize(30, 24)
    btn_close.setCursor(CURSOR_POINTER)
    btn_close.setFocusPolicy(FOCUS_NO)
    btn_close.setFont(make_ui_font(12, bold=True))
    btn_close.setToolTip("退出")

    header_row.addWidget(lbl_title)
    header_row.addWidget(lbl_subtitle)
    header_row.addStretch(1)
    header_row.addWidget(pill_target)
    header_row.addWidget(btn_pin)
    header_row.addWidget(btn_setting)
    header_row.addWidget(btn_min)
    header_row.addWidget(btn_max)
    header_row.addWidget(btn_close)
    card_layout.addWidget(header_bar)

    # ---------------- 2. 工作区与导出目录信息条 ----------------
    workspace_bar = QWidget(card)
    ws_row = QHBoxLayout(workspace_bar)
    ws_row.setContentsMargins(2, 0, 2, 0)
    ws_row.setSpacing(6)

    lbl_root_key = QLabel("Root:", workspace_bar)
    lbl_root_key.setFont(make_ui_font(8, bold=True))
    lbl_root_val = QLabel("", workspace_bar)
    lbl_root_val.setFont(make_ui_font(8, bold=False))

    btn_change_root = QPushButton("Switch", workspace_bar)
    btn_change_root.setCursor(CURSOR_POINTER)
    btn_change_root.setFocusPolicy(FOCUS_NO)
    btn_change_root.setFont(make_ui_font(7.5, bold=True))
    btn_change_root.setToolTip("切换工作区基准目录 (影响相对路径计算)")

    lbl_out_key = QLabel("Export:", workspace_bar)
    lbl_out_key.setFont(make_ui_font(8, bold=True))
    lbl_out_val = QLabel("", workspace_bar)
    lbl_out_val.setFont(make_ui_font(8, bold=False))

    btn_change_out = QPushButton("Change", workspace_bar)
    btn_change_out.setCursor(CURSOR_POINTER)
    btn_change_out.setFocusPolicy(FOCUS_NO)
    btn_change_out.setFont(make_ui_font(7.5, bold=True))
    btn_change_out.setToolTip("更改生成的 Markdown 导出目录")

    ws_row.addWidget(lbl_root_key)
    ws_row.addWidget(lbl_root_val)
    ws_row.addWidget(btn_change_root)
    ws_row.addSpacing(10)
    ws_row.addWidget(lbl_out_key)
    ws_row.addWidget(lbl_out_val)
    ws_row.addWidget(btn_change_out)
    ws_row.addStretch(1)
    card_layout.addWidget(workspace_bar)

    # ---------------- 3. 可折叠 Setting 设置面板 ----------------
    setting_panel = SettingPanel(config, card)
    card_layout.addWidget(setting_panel)

    # ---------------- 4. 无边框搜索框 + 统计胶囊 ----------------
    filter_row = QHBoxLayout()
    filter_row.setContentsMargins(0, 0, 0, 0)
    filter_row.setSpacing(6)

    search_input = QLineEdit(card)
    search_input.setFont(make_ui_font(8.8, bold=False))
    search_input.setPlaceholderText("filter files or folders (Ctrl+F)")
    search_input.setClearButtonEnabled(True)

    pill_count = QLabel("Selected: 0 / 0", card)
    pill_count.setFont(make_ui_font(8, bold=True))

    pill_lines = QLabel("Lines: 0", card)
    pill_lines.setFont(make_ui_font(8, bold=True))

    pill_tokens = QLabel("Tokens: ~0", card)
    pill_tokens.setFont(make_ui_font(8, bold=True))

    pill_images = QLabel("Images: 0", card)
    pill_images.setFont(make_ui_font(8, bold=True))

    filter_row.addWidget(search_input, 1)
    filter_row.addWidget(pill_count)
    filter_row.addWidget(pill_lines)
    filter_row.addWidget(pill_tokens)
    filter_row.addWidget(pill_images)
    card_layout.addLayout(filter_row)

    # ---------------- 5. 多级可折叠三态勾选树 ----------------
    tree_frame = QFrame(card)
    tree_frame.setObjectName("treeContainer")
    tree_box = QVBoxLayout(tree_frame)
    tree_box.setContentsMargins(4, 4, 4, 4)

    tree = FileTreeWidget(engine, tree_frame)
    tree_box.addWidget(tree)
    card_layout.addWidget(tree_frame, 1)

    # ---------------- 6. 快捷导入与树操作工具栏 ----------------
    toolbar_row = QHBoxLayout()
    toolbar_row.setContentsMargins(0, 0, 0, 0)
    toolbar_row.setSpacing(6)

    btn_add_dir = QPushButton("导入文件夹", card)
    btn_add_dir.setToolTip("选择目录递归扫描 (Ctrl+O) · 也支持直接拖入多个文件夹")

    btn_add_files = QPushButton("添加文件", card)
    btn_add_files.setToolTip("多选添加任意文本/代码文件 (Ctrl+Shift+O)")

    btn_expand = QPushButton("展开", card)
    btn_collapse = QPushButton("折叠", card)
    btn_sel_all = QPushButton("全选", card)
    btn_desel_all = QPushButton("全不选", card)
    btn_invert = QPushButton("反选", card)
    btn_clear = QPushButton("清空", card)

    for btn in (
        btn_add_dir,
        btn_add_files,
        btn_expand,
        btn_collapse,
        btn_sel_all,
        btn_desel_all,
        btn_invert,
        btn_clear,
    ):
        btn.setCursor(CURSOR_POINTER)
        btn.setFocusPolicy(FOCUS_NO)
        btn.setFont(make_ui_font(8, bold=True))

    toolbar_row.addWidget(btn_add_dir)
    toolbar_row.addWidget(btn_add_files)
    toolbar_row.addSpacing(4)
    toolbar_row.addWidget(btn_expand)
    toolbar_row.addWidget(btn_collapse)
    toolbar_row.addSpacing(4)
    toolbar_row.addWidget(btn_sel_all)
    toolbar_row.addWidget(btn_desel_all)
    toolbar_row.addWidget(btn_invert)
    toolbar_row.addStretch(1)
    toolbar_row.addWidget(btn_clear)
    card_layout.addLayout(toolbar_row)

    # ---------------- 7. 底部状态与打包执行栏 ----------------
    bottom_divider = QFrame(card)
    bottom_divider.setFixedHeight(1)
    card_layout.addWidget(bottom_divider)

    footer_row = QHBoxLayout()
    footer_row.setContentsMargins(2, 0, 0, 0)
    footer_row.setSpacing(8)

    lbl_status = QLabel("就绪 · 可直接拖入文件夹或文件导入", card)
    lbl_status.setFont(make_ui_font(8.2, bold=False))
    lbl_status.setSizePolicy(SP_EXPANDING, SP_PREFERRED)
    lbl_status.setMinimumWidth(100)

    btn_reveal = QPushButton("定位文件", card)
    btn_reveal.setToolTip("在资源管理器中选中最近生成的 .md 文件")

    btn_copy_latest = QPushButton("复制文件", card)
    btn_copy_latest.setToolTip("将最近生成的 .md 文件对象重新写入剪贴板 (Ctrl+Shift+C)")

    btn_pack = QPushButton("打包并复制文件", card)
    btn_pack.setToolTip("生成 Markdown 归档并自动将文件对象写入剪贴板 (Ctrl+Enter)")

    for btn in (btn_reveal, btn_copy_latest, btn_pack):
        btn.setCursor(CURSOR_POINTER)
        btn.setFocusPolicy(FOCUS_NO)
    btn_reveal.setFont(make_ui_font(8.2, bold=True))
    btn_copy_latest.setFont(make_ui_font(8.2, bold=True))
    btn_pack.setFont(make_ui_font(8.8, bold=True))

    footer_row.addWidget(lbl_status, 1)
    footer_row.addWidget(btn_reveal)
    footer_row.addWidget(btn_copy_latest)
    footer_row.addWidget(btn_pack)
    card_layout.addLayout(footer_row)

    outer_layout.addWidget(card)

    # 全局拖拽高亮遮罩层 (覆盖在 mainCard 上，不拦截鼠标事件)
    drop_overlay = DropOverlay(card)
    drop_overlay.setGeometry(card.rect())

    return MainWindowUI(
        outer_layout=outer_layout,
        card=card,
        shadow_effect=shadow_effect,
        header_bar=header_bar,
        lbl_title=lbl_title,
        lbl_subtitle=lbl_subtitle,
        pill_target=pill_target,
        btn_pin=btn_pin,
        btn_setting=btn_setting,
        btn_min=btn_min,
        btn_max=btn_max,
        btn_close=btn_close,
        workspace_bar=workspace_bar,
        lbl_root_key=lbl_root_key,
        lbl_root_val=lbl_root_val,
        btn_change_root=btn_change_root,
        lbl_out_key=lbl_out_key,
        lbl_out_val=lbl_out_val,
        btn_change_out=btn_change_out,
        setting_panel=setting_panel,
        search_input=search_input,
        pill_count=pill_count,
        pill_lines=pill_lines,
        pill_tokens=pill_tokens,
        pill_images=pill_images,
        tree_frame=tree_frame,
        tree=tree,
        btn_add_dir=btn_add_dir,
        btn_add_files=btn_add_files,
        btn_expand=btn_expand,
        btn_collapse=btn_collapse,
        btn_sel_all=btn_sel_all,
        btn_desel_all=btn_desel_all,
        btn_invert=btn_invert,
        btn_clear=btn_clear,
        bottom_divider=bottom_divider,
        lbl_status=lbl_status,
        btn_reveal=btn_reveal,
        btn_copy_latest=btn_copy_latest,
        btn_pack=btn_pack,
        drop_overlay=drop_overlay,
    )


def update_pin_button_style(ui: MainWindowUI, tokens: ThemeTokens, on_top: bool) -> None:
    ui.btn_pin.setText("Pin" if on_top else "Unpin")
    variant = "pin_active" if on_top else "neutral"
    ui.btn_pin.setStyleSheet(button_qss(tokens, variant=variant, padding="3px 9px", radius=6))


def update_setting_button_style(ui: MainWindowUI, tokens: ThemeTokens, is_open: bool) -> None:
    variant = "toggle_active" if is_open else "neutral"
    ui.btn_setting.setStyleSheet(button_qss(tokens, variant=variant, padding="3px 9px", radius=6))


def apply_status_style(
    ui: MainWindowUI,
    tokens: ThemeTokens,
    message: str,
    accent: str = "normal",
) -> None:
    ui.lbl_status.setText(message)
    ui.lbl_status.setToolTip(message)
    if accent == "rose":
        col = tokens.rose
    elif accent == "orange":
        col = tokens.orange
    elif accent == "primary":
        col = tokens.text_primary
    else:
        col = tokens.text_secondary
    ui.lbl_status.setStyleSheet(f"color: {col}; background: transparent; border: none;")


def apply_main_window_theme(
    ui: MainWindowUI,
    tokens: ThemeTokens,
    always_on_top: bool,
    is_setting_open: bool,
    is_maximized: bool,
) -> None:
    """将 ThemeTokens 应用至主窗口全部控件与子组件"""
    ui.shadow_effect.setEnabled((not tokens.is_dark) and (not is_maximized))
    ui.card.setStyleSheet(card_qss(tokens, "mainCard"))

    ui.lbl_title.setStyleSheet(f"color: {tokens.text_primary}; background: transparent; border: none;")
    ui.lbl_subtitle.setStyleSheet(f"color: {tokens.text_muted}; background: transparent; border: none;")
    ui.pill_target.setStyleSheet(pill_badge_qss(tokens, variant="dark"))

    ui.lbl_root_key.setStyleSheet(f"color: {tokens.text_secondary}; background: transparent; border: none;")
    ui.lbl_root_val.setStyleSheet(path_tag_qss(tokens, variant="neutral"))
    ui.lbl_out_key.setStyleSheet(f"color: {tokens.text_secondary}; background: transparent; border: none;")
    ui.lbl_out_val.setStyleSheet(path_tag_qss(tokens, variant="orange"))

    ui.btn_change_root.setStyleSheet(button_qss(tokens, variant="neutral", padding="2px 7px", radius=5))
    ui.btn_change_out.setStyleSheet(button_qss(tokens, variant="neutral", padding="2px 7px", radius=5))

    update_pin_button_style(ui, tokens, always_on_top)
    update_setting_button_style(ui, tokens, is_setting_open)

    ui.btn_min.setStyleSheet(button_qss(tokens, variant="ghost", padding="2px 4px", radius=5))
    ui.btn_max.setStyleSheet(button_qss(tokens, variant="ghost", padding="2px 4px", radius=5))
    ui.btn_close.setStyleSheet(button_qss(tokens, variant="win_close", padding="2px 4px", radius=5))

    ui.search_input.setStyleSheet(search_input_qss(tokens))
    ui.pill_count.setStyleSheet(pill_badge_qss(tokens, variant="neutral"))
    ui.pill_lines.setStyleSheet(pill_badge_qss(tokens, variant="orange"))
    ui.pill_tokens.setStyleSheet(pill_badge_qss(tokens, variant="rose"))
    ui.pill_images.setStyleSheet(pill_badge_qss(tokens, variant="dark"))

    ui.tree_frame.setStyleSheet(
        f"QFrame#treeContainer {{ background-color: {tokens.panel_bg}; "
        f"border: {tokens.panel_border}; border-radius: 9px; }}"
    )

    ui.btn_add_dir.setStyleSheet(button_qss(tokens, variant="soft_orange", padding="5px 12px", radius=6))
    ui.btn_add_files.setStyleSheet(button_qss(tokens, variant="neutral", padding="5px 12px", radius=6))
    for btn in (ui.btn_expand, ui.btn_collapse, ui.btn_sel_all, ui.btn_desel_all, ui.btn_invert):
        btn.setStyleSheet(button_qss(tokens, variant="neutral", padding="5px 10px", radius=6))
    ui.btn_clear.setStyleSheet(button_qss(tokens, variant="soft_rose", padding="5px 11px", radius=6))

    ui.bottom_divider.setStyleSheet(f"background-color: {tokens.divider}; border: none;")
    ui.lbl_status.setStyleSheet(f"color: {tokens.text_secondary}; background: transparent; border: none;")
    ui.btn_reveal.setStyleSheet(button_qss(tokens, variant="neutral", padding="6px 12px", radius=7))
    ui.btn_copy_latest.setStyleSheet(button_qss(tokens, variant="soft_orange", padding="6px 12px", radius=7))
    ui.btn_pack.setStyleSheet(button_qss(tokens, variant="primary_rose", padding="7px 16px", radius=7))

    ui.setting_panel.apply_theme(tokens)
    ui.drop_overlay.apply_theme(tokens)
    ui.tree.apply_theme(tokens)


def refresh_workspace_labels(ui: MainWindowUI, project_root: Path, output_dir: Path) -> None:
    root_str = str(project_root)
    ui.lbl_root_val.setText(elide_middle(root_str, 34))
    ui.lbl_root_val.setToolTip(root_str)

    out_str = str(output_dir)
    ui.lbl_out_val.setText(elide_middle(out_str, 34))
    ui.lbl_out_val.setToolTip(out_str)


def refresh_metrics_and_target(ui: MainWindowUI, engine: CodePackagerEngine) -> None:
    m = engine.calculate_metrics()
    ui.pill_count.setText(f"Selected: {m.included_files} / {m.total_files}")
    ui.pill_lines.setText(f"Lines: {m.total_lines:,}")
    ui.pill_tokens.setText(f"Tokens: ~{m.est_tokens:,}")
    ui.pill_images.setText(f"Images: {m.total_images}")

    if m.total_images > 0:
        sorted_imgs = sorted(
            engine.image_entries.values(),
            key=lambda e: (e.rel_path.lower(), e.name.lower()),
        )
        preview_limit = 15
        tip_lines = [f"已索引图片: {m.total_images} 张 ({format_size(m.image_bytes)})"]
        for img in sorted_imgs[:preview_limit]:
            tip_lines.append(f"• {img.rel_path} ({img.size_label})")
        if m.total_images > preview_limit:
            tip_lines.append(f"... 其余 {m.total_images - preview_limit} 张")
        ui.pill_images.setToolTip("\n".join(tip_lines))
    else:
        ui.pill_images.setToolTip("当前未扫描到图片资源（导入或拖入时自动索引，含 .svg）")

    next_name = engine.calculate_next_filename()
    ui.pill_target.setText(f"Target: {next_name}")
    ui.pill_target.setToolTip(str(engine.output_dir / next_name))
````

---

### 76. `Z-Modules\code-pack\widgets\main_Windows\window.py`

* **文件名**：`window.py`
* **相对路径**：`Z-Modules\code-pack\widgets\main_Windows\window.py`
* **绝对路径**：`C:\Users\raymond\Desktop\Hotkey-R\Z-Modules\code-pack\widgets\main_Windows\window.py`
* **文件类型**：Python 脚本 (`.py`)
* **代码行数**：447 行

````python
# -*- coding: utf-8 -*-
"""
CodeContext 主窗口装配器 (CodePackMainWindow):
协调 UI 构建 (ui_builder)、业务动作 (pack_actions)、无边框外框 (window_chrome)
与拖放控制器 (drag_drop)，管理信号绑定、快捷键、主题切换与窗口生命周期。
"""

from __future__ import annotations

from pathlib import Path
from typing import Optional

from modules.config import (
    APP_NAME,
    APP_SUBTITLE,
    DEFAULT_WINDOW_HEIGHT,
    DEFAULT_WINDOW_WIDTH,
    MIN_WINDOW_HEIGHT,
    MIN_WINDOW_WIDTH,
    AppConfig,
    clamp_transparency,
    load_app_config,
    save_app_config,
)
from modules.packager import CodePackagerEngine
from modules.qt_compat import (
    EV_RESIZE,
    EV_WIN_STATE,
    FLAG_FRAMELESS,
    FLAG_MIN_BTN,
    FLAG_TOPMOST,
    FLAG_WINDOW,
    KEY_ESC,
    KEY_F5,
    WA_TRANSLUCENT,
    QApplication,
    QCheckBox,
    QComboBox,
    QKeySequence,
    QLineEdit,
    QPushButton,
    QShortcut,
    QSlider,
    QTimer,
    QWidget,
)
from modules.theme import ThemeTokens, build_app_icon, build_theme_tokens
from modules.win_utils import get_desktop_path, is_process_elevated, send_toast_notification
from widgets.main_Windows.drag_drop import DragDropController
from widgets.main_Windows.pack_actions import PackActionsController
from widgets.main_Windows.ui_builder import (
    MainWindowUI,
    apply_main_window_theme,
    apply_status_style,
    build_main_window_ui,
    refresh_metrics_and_target,
    refresh_workspace_labels,
    update_pin_button_style,
    update_setting_button_style,
)
from widgets.main_Windows.window_chrome import (
    WindowChromeController,
    center_window_on_cursor_screen,
    set_win32_topmost,
)


def _resolve_output_dir(configured_dir: str) -> Path:
    """解析导出目录：优先使用配置值，无效或不可创建时回退真实桌面"""
    if configured_dir:
        try:
            cand = Path(configured_dir).expanduser()
            if cand.is_dir():
                return cand.resolve()
            if cand.parent.is_dir():
                cand.mkdir(parents=True, exist_ok=True)
                return cand.resolve()
        except Exception:
            pass
    return get_desktop_path()


class CodePackMainWindow(QWidget):
    def __init__(
        self,
        project_root: Path,
        initial_imports: Optional[list[Path]] = None,
        config: Optional[AppConfig] = None,
    ):
        super().__init__()
        self.config = config if config is not None else load_app_config()

        output_dir = _resolve_output_dir(self.config.output_dir)
        self.config.output_dir = str(output_dir)

        self.engine = CodePackagerEngine(project_root=project_root, output_dir=output_dir)
        self.tokens: ThemeTokens = build_theme_tokens(self.config.transparency)
        self.is_setting_open = False
        self._is_closing = False
        self._is_elevated = is_process_elevated()
        self._shortcuts: list[QShortcut] = []

        # 防抖保存定时器
        self.save_timer = QTimer(self)
        self.save_timer.setSingleShot(True)
        self.save_timer.timeout.connect(lambda: save_app_config(self.config))

        self._configure_window()
        self.ui: MainWindowUI = build_main_window_ui(self, self.config, self.engine)

        # 子控制器装配
        self.chrome = WindowChromeController(
            window=self,
            min_width=MIN_WINDOW_WIDTH,
            min_height=MIN_WINDOW_HEIGHT,
            interactive_check=self._is_interactive_widget,
            on_toggle_maximize=self.toggle_maximize,
            on_size_committed=self._on_window_size_committed,
        )
        self.chrome.set_header_bar(self.ui.header_bar)

        self.actions = PackActionsController(
            window=self,
            engine=self.engine,
            config=self.config,
            tree=self.ui.tree,
            on_status=self._set_status,
            on_refresh_workspace=self._refresh_workspace_labels,
            on_refresh_metrics=self._refresh_metrics_and_target,
            on_schedule_save=self._schedule_save,
            on_notify=self._notify,
        )

        self.drag_drop = DragDropController(
            window=self,
            overlay=self.ui.drop_overlay,
            parent_card=self.ui.card,
            is_elevated=self._is_elevated,
            on_paths_dropped=self._on_paths_dropped,
            on_elevated_ready=self._on_elevated_drop_ready,
            is_closing_getter=lambda: self._is_closing,
        )
        self.drag_drop.configure_targets()

        self._connect_signals()
        self._init_shortcuts()
        self._apply_theme(self.config.transparency, save=False)

        self.setMinimumSize(MIN_WINDOW_WIDTH, MIN_WINDOW_HEIGHT)
        init_w = max(MIN_WINDOW_WIDTH, self.config.window_width or DEFAULT_WINDOW_WIDTH)
        init_h = max(MIN_WINDOW_HEIGHT, self.config.window_height or DEFAULT_WINDOW_HEIGHT)
        self.resize(init_w, init_h)
        center_window_on_cursor_screen(self, MIN_WINDOW_WIDTH, MIN_WINDOW_HEIGHT)

        self._refresh_workspace_labels()
        self._refresh_metrics_and_target()

        app = QApplication.instance()
        if app is not None:
            app.installEventFilter(self)

        if initial_imports:
            QTimer.singleShot(
                80,
                lambda p=list(initial_imports): self.actions.import_paths(p, source_label="命令行导入"),
            )

    # -------------------- 初始化与绑定 --------------------
    def _configure_window(self) -> None:
        self.setWindowTitle(f"{APP_NAME} — {APP_SUBTITLE}")
        self.setWindowIcon(build_app_icon())

        flags = FLAG_WINDOW | FLAG_FRAMELESS | FLAG_MIN_BTN
        if self.config.always_on_top:
            flags |= FLAG_TOPMOST
        self.setWindowFlags(flags)
        self.setAttribute(WA_TRANSLUCENT, True)
        self.setAcceptDrops(not self._is_elevated)
        self.setMouseTracking(True)

    def _connect_signals(self) -> None:
        ui = self.ui
        # 标题栏
        ui.btn_pin.clicked.connect(self._toggle_always_on_top)
        ui.btn_setting.clicked.connect(self.toggle_setting_panel)
        ui.btn_min.clicked.connect(self.showMinimized)
        ui.btn_max.clicked.connect(self.toggle_maximize)
        ui.btn_close.clicked.connect(self.close)

        # 工作区与导出目录
        ui.btn_change_root.clicked.connect(self.actions.change_root_directory)
        ui.btn_change_out.clicked.connect(self.actions.change_output_directory)

        # Setting 设置面板
        ui.setting_panel.transparency_changed.connect(self._on_transparency_changed)
        ui.setting_panel.option_changed.connect(self._on_option_changed)

        # 搜索框与树视图
        ui.search_input.textChanged.connect(ui.tree.set_filter)
        ui.tree.state_changed.connect(self._on_tree_state_changed)
        ui.tree.reveal_requested.connect(self.actions.reveal_target)
        ui.tree.import_folder_requested.connect(self.actions.select_folder_dialog)
        ui.tree.import_files_requested.connect(self.actions.select_files_dialog)

        # 工具栏
        ui.btn_add_dir.clicked.connect(self.actions.select_folder_dialog)
        ui.btn_add_files.clicked.connect(self.actions.select_files_dialog)
        ui.btn_expand.clicked.connect(ui.tree.expand_all_nodes)
        ui.btn_collapse.clicked.connect(ui.tree.collapse_all_nodes)
        ui.btn_sel_all.clicked.connect(self.actions.select_all)
        ui.btn_desel_all.clicked.connect(self.actions.deselect_all)
        ui.btn_invert.clicked.connect(self.actions.invert_selection)
        ui.btn_clear.clicked.connect(self.actions.clear_all)

        # 底部执行栏
        ui.btn_reveal.clicked.connect(self.actions.reveal_latest_pack)
        ui.btn_copy_latest.clicked.connect(self.actions.copy_latest_pack_manual)
        ui.btn_pack.clicked.connect(self.actions.generate_and_copy_pack)

    def _init_shortcuts(self) -> None:
        bindings = [
            ("Ctrl+O", self.actions.select_folder_dialog),
            ("Ctrl+Shift+O", self.actions.select_files_dialog),
            ("Ctrl+Return", self.actions.generate_and_copy_pack),
            ("Ctrl+Enter", self.actions.generate_and_copy_pack),
            ("Ctrl+S", self.actions.generate_and_copy_pack),
            ("Ctrl+F", self._focus_filter),
            ("Ctrl+Shift+C", self.actions.copy_latest_pack_manual),
        ]
        for seq, handler in bindings:
            sc = QShortcut(QKeySequence(seq), self)
            sc.activated.connect(handler)
            self._shortcuts.append(sc)

    # -------------------- 内部回调 --------------------
    def _is_interactive_widget(self, widget: Optional[QWidget]) -> bool:
        curr = widget
        while curr is not None and curr is not self:
            if isinstance(curr, (QPushButton, QLineEdit, QSlider, QCheckBox, QComboBox)):
                return True
            if curr is self.ui.tree:
                return True
            curr = curr.parentWidget()
        return False

    def _on_window_size_committed(self, width: int, height: int) -> None:
        self.config.window_width = max(MIN_WINDOW_WIDTH, width)
        self.config.window_height = max(MIN_WINDOW_HEIGHT, height)
        self._schedule_save()

    def _on_paths_dropped(self, paths: list[Path]) -> None:
        if not self._is_closing and paths:
            self.actions.import_paths(paths, source_label="拖放导入")

    def _on_elevated_drop_ready(self) -> None:
        if not self.engine.entries:
            self._set_status("管理员模式已启用 WM_DROPFILES 兼容拖放 · 直接松开即可导入", "orange")

    def _schedule_save(self) -> None:
        self.save_timer.start(220)

    def _set_status(self, message: str, accent: str = "normal") -> None:
        apply_status_style(self.ui, self.tokens, message, accent=accent)

    def _notify(self, text: str, tip_type: str = "info") -> None:
        if self.config.toast_enabled:
            send_toast_notification(text, duration=1800, tip_type=tip_type)

    def _refresh_workspace_labels(self) -> None:
        refresh_workspace_labels(self.ui, self.engine.project_root, self.engine.output_dir)

    def _refresh_metrics_and_target(self) -> None:
        refresh_metrics_and_target(self.ui, self.engine)

    def _focus_filter(self) -> None:
        self.ui.search_input.setFocus()
        self.ui.search_input.selectAll()

    def _on_tree_state_changed(self, note: str) -> None:
        self._refresh_metrics_and_target()
        if note:
            self._set_status(note, "primary")

    # -------------------- 主题、设置与窗口状态 --------------------
    def _apply_theme(self, transparency: int, save: bool = True) -> None:
        t = clamp_transparency(transparency)
        self.config.transparency = t
        self.tokens = build_theme_tokens(t)
        apply_main_window_theme(
            ui=self.ui,
            tokens=self.tokens,
            always_on_top=self.config.always_on_top,
            is_setting_open=self.is_setting_open,
            is_maximized=self.isMaximized(),
        )
        if save:
            self._schedule_save()

    def toggle_setting_panel(self) -> None:
        self.is_setting_open = not self.is_setting_open
        self.ui.setting_panel.setVisible(self.is_setting_open)
        update_setting_button_style(self.ui, self.tokens, self.is_setting_open)

    def _on_transparency_changed(self, value: int) -> None:
        self._apply_theme(value, save=True)

    def _on_option_changed(self, key: str, value: bool) -> None:
        if hasattr(self.config, key):
            setattr(self.config, key, bool(value))
            if key == "always_on_top":
                self._apply_always_on_top(bool(value))
            self._schedule_save()

    def _toggle_always_on_top(self) -> None:
        new_state = not self.config.always_on_top
        self.config.always_on_top = new_state
        self.ui.setting_panel.sync_from_config(self.config)
        self._apply_always_on_top(new_state)
        self._schedule_save()

    def _apply_always_on_top(self, on_top: bool) -> None:
        update_pin_button_style(self.ui, self.tokens, on_top)
        hwnd = 0
        try:
            hwnd = int(self.winId())
        except Exception:
            hwnd = 0

        if not set_win32_topmost(hwnd, on_top):
            was_max = self.isMaximized()
            geom = self.geometry()
            flags = FLAG_WINDOW | FLAG_FRAMELESS | FLAG_MIN_BTN
            if on_top:
                flags |= FLAG_TOPMOST
            self.drag_drop.reset_native_state()
            self.setWindowFlags(flags)
            self.setAttribute(WA_TRANSLUCENT, True)
            self.drag_drop.configure_targets()
            if was_max:
                self.showMaximized()
            else:
                self.setGeometry(geom)
                self.show()
            self.raise_()
            if self._is_elevated:
                QTimer.singleShot(80, self.drag_drop.install_elevated_support)

        self._set_status("已开启窗口置顶" if on_top else "已取消窗口置顶", "orange" if on_top else "normal")

    def toggle_maximize(self) -> None:
        if self.isMaximized():
            self.showNormal()
        else:
            self.showMaximized()

    def _sync_window_state_ui(self) -> None:
        if self.isMaximized():
            self.ui.outer_layout.setContentsMargins(0, 0, 0, 0)
            self.ui.btn_max.setText("❐")
            self.ui.shadow_effect.setEnabled(False)
        else:
            self.ui.outer_layout.setContentsMargins(10, 10, 10, 10)
            self.ui.btn_max.setText("□")
            self.ui.shadow_effect.setEnabled(not self.tokens.is_dark)

    # -------------------- 拖放与全局事件分发 --------------------
    def dragEnterEvent(self, event) -> None:
        self.drag_drop.handle_drag_enter(event)

    def dragMoveEvent(self, event) -> None:
        self.drag_drop.handle_drag_move(event)

    def dragLeaveEvent(self, event) -> None:
        if not self._is_elevated:
            self.drag_drop.schedule_hide_overlay()
        event.accept()

    def dropEvent(self, event) -> None:
        self.drag_drop.handle_drop(event)

    def eventFilter(self, obj, event):
        if self._is_closing:
            return super().eventFilter(obj, event)

        ev_type = event.type()
        if obj is self.ui.card and ev_type == EV_RESIZE:
            self.drag_drop.sync_overlay_geometry()
            return super().eventFilter(obj, event)

        if self.drag_drop.handle_event(ev_type, obj, event):
            return True

        if self.chrome.handle_mouse_event(ev_type, obj, event):
            return True

        return super().eventFilter(obj, event)

    # -------------------- 键盘与生命周期 --------------------
    def showEvent(self, event) -> None:
        super().showEvent(event)
        if self._is_elevated:
            self.drag_drop.install_elevated_support()
            QTimer.singleShot(120, self.drag_drop.install_elevated_support)

    def keyPressEvent(self, event) -> None:
        key = event.key()
        if key == KEY_ESC:
            if self.ui.search_input.text():
                self.ui.search_input.clear()
                return
            if self.is_setting_open:
                self.toggle_setting_panel()
                return
        elif key == KEY_F5:
            self.ui.tree.rebuild()
            self._refresh_metrics_and_target()
            self._set_status("已刷新目录树与统计", "normal")
            return
        super().keyPressEvent(event)

    def changeEvent(self, event) -> None:
        if event.type() == EV_WIN_STATE:
            self._sync_window_state_ui()
        super().changeEvent(event)

    def resizeEvent(self, event) -> None:
        super().resizeEvent(event)
        self.drag_drop.sync_overlay_geometry()

    def closeEvent(self, event) -> None:
        self._is_closing = True
        self.save_timer.stop()
        self.chrome.reset()
        self.drag_drop.cleanup()

        app = QApplication.instance()
        if app is not None:
            try:
                app.removeEventFilter(self)
            except Exception:
                pass

        if not self.isMaximized():
            self.config.window_width = max(MIN_WINDOW_WIDTH, self.width())
            self.config.window_height = max(MIN_WINDOW_HEIGHT, self.height())
        save_app_config(self.config)
        super().closeEvent(event)
````

---
