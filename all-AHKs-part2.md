# Hotkey-R Codebase — 第 2/3 卷 (完整模块化代码归档)

> **生成时间**：2026-12-31 16:32:46  
> **根目录位置**：`C:\Users\raymond\Desktop\Hotkey-R`  
> **当前分卷**：`all-AHKs-part2.md`（序号 **33 ~ 50** | **18** 个文件 | **9767** 行 | 源码大小 **355.9 KB**）  
> **全局总计**：共 **3** 卷 | **87** 个模块与脚本 | 总行数：**27436** 行 | 源码总大小：**1050.97 KB**  

---

## 📦 分卷总览 (Volume Map)

| 分卷 | 文件名 | 序号范围 | 文件数 | 代码行数 | 源码大小 (KB) |
| :---: | :--- | :---: | :---: | :---: | :---: |
| 1/3 | `all-AHKs-part1.md` | 01 ~ 32 | 32 | 7984 | 351.17 |
| 2/3 | `all-AHKs-part2.md` **(当前卷)** | 33 ~ 50 | 18 | 9767 | 355.9 |
| 3/3 | `all-AHKs-part3.md` | 51 ~ 87 | 37 | 9685 | 343.9 |

---

## 📑 本卷模块与文件索引 (Part 2/3)

| 序号 | 文件名 | 相对路径 | 文件类型 | 大小 (KB) | 代码行数 |
| :---: | :--- | :--- | :---: | :---: | :---: |
| 33 | `pinned_cluster_config.json` | `Z-Modules\pinned_cluster_config.json` | JSON 配置文件 | 0.03 | 3 |
| 34 | `pinned_cluster_server.py` | `Z-Modules\pinned_cluster_server.py` | Python 脚本 | 44.63 | 1215 |
| 35 | `window_list_config.json` | `Z-Modules\window_list_config.json` | JSON 配置文件 | 0.05 | 4 |
| 36 | `window_list_server.py` | `Z-Modules\window_list_server.py` | Python 脚本 | 93.93 | 2398 |
| 37 | `HkAutoReload.ahk` | `Z-Modules\Hotkeys\HkAutoReload.ahk` | AutoHotkey 脚本 | 11.55 | 272 |
| 38 | `HkFunctionKeys.ahk` | `Z-Modules\Hotkeys\HkFunctionKeys.ahk` | AutoHotkey 脚本 | 11.18 | 432 |
| 39 | `HkMouseAndSideButtons.ahk` | `Z-Modules\Hotkeys\HkMouseAndSideButtons.ahk` | AutoHotkey 脚本 | 23.77 | 654 |
| 40 | `HkMultiTap.ahk` | `Z-Modules\Hotkeys\HkMultiTap.ahk` | AutoHotkey 脚本 | 2.75 | 117 |
| 41 | `HkPrefixLayers.ahk` | `Z-Modules\Hotkeys\HkPrefixLayers.ahk` | AutoHotkey 脚本 | 5.16 | 182 |
| 42 | `HkState.ahk` | `Z-Modules\Hotkeys\HkState.ahk` | AutoHotkey 脚本 | 10.05 | 284 |
| 43 | `HkWindowAndTile.ahk` | `Z-Modules\Hotkeys\HkWindowAndTile.ahk` | AutoHotkey 脚本 | 18.6 | 581 |
| 44 | `WtmAutoTile.ahk` | `Z-Modules\WindowTileManager\WtmAutoTile.ahk` | AutoHotkey 脚本 | 28.14 | 743 |
| 45 | `WtmGeometry.ahk` | `Z-Modules\WindowTileManager\WtmGeometry.ahk` | AutoHotkey 脚本 | 20.64 | 510 |
| 46 | `WtmPinManager.ahk` | `Z-Modules\WindowTileManager\WtmPinManager.ahk` | AutoHotkey 脚本 | 15.17 | 433 |
| 47 | `WtmState.ahk` | `Z-Modules\WindowTileManager\WtmState.ahk` | AutoHotkey 脚本 | 7.62 | 196 |
| 48 | `WtmTileActions.ahk` | `Z-Modules\WindowTileManager\WtmTileActions.ahk` | AutoHotkey 脚本 | 39.29 | 1044 |
| 49 | `WtmWinUtil.ahk` | `Z-Modules\WindowTileManager\WtmWinUtil.ahk` | AutoHotkey 脚本 | 18.12 | 554 |
| 50 | `AzSearch.ahk` | `Z-Modules\browser\AzSearch.ahk` | AutoHotkey 脚本 | 5.21 | 145 |

---

## 💻 本卷代码正文详情 (Part 2/3)

### 33. `Z-Modules\pinned_cluster_config.json`

* **文件名**：`pinned_cluster_config.json`
* **相对路径**：`Z-Modules\pinned_cluster_config.json`
* **绝对路径**：`C:\Users\raymond\Desktop\Hotkey-R\Z-Modules\pinned_cluster_config.json`
* **文件类型**：JSON 配置文件 (`.json`)
* **代码行数**：3 行

````json
{
  "transparency": 95
}
````

---

### 34. `Z-Modules\pinned_cluster_server.py`

* **文件名**：`pinned_cluster_server.py`
* **相对路径**：`Z-Modules\pinned_cluster_server.py`
* **绝对路径**：`C:\Users\raymond\Desktop\Hotkey-R\Z-Modules\pinned_cluster_server.py`
* **文件类型**：Python 脚本 (`.py`)
* **代码行数**：1215 行

````python
# -*- coding: utf-8 -*-
"""
Pinned Radial Cluster Window Service for Hotkey-R Project
Path: Z-Modules/pinned_cluster_server.py
Port: 127.0.0.1:15060
"""

import os
import re
import sys
import json
import time
import socket
import atexit
import subprocess
import threading
from pathlib import Path
from http.server import HTTPServer, BaseHTTPRequestHandler

import ctypes
from ctypes import wintypes

PORT = 15060
DEFAULT_TRANSPARENCY = 30      # Default 30% transparency (70% opacity)
EDGE_PADDING = 10              # Strict 10px padding around icon bounding box
WINDOW_TITLE = "RaymondPinnedCluster"
ACTION_MSG_NAME = "RAYMOND_PINNED_CLUSTER_ACTION"

SCRIPT_DIR = Path(__file__).resolve().parent
PROJECT_DIR = SCRIPT_DIR.parent
CONFIG_FILE = SCRIPT_DIR / "pinned_cluster_config.json"
ACTION_FILE = SCRIPT_DIR / "pinned_action.json"
MUTEX_NAME = "Local\\Raymond_PinnedClusterService_Mutex_15060"

# ------------------------------------------------------------------------------
# 1. Win32 API & Single Instance Guard
# ------------------------------------------------------------------------------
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

kernel32.CreateMutexW.argtypes = [wintypes.LPVOID, wintypes.BOOL, wintypes.LPCWSTR]
kernel32.CreateMutexW.restype = wintypes.HANDLE
kernel32.CloseHandle.argtypes = [wintypes.HANDLE]
kernel32.CloseHandle.restype = wintypes.BOOL

user32.MonitorFromPoint.argtypes = [wintypes.POINT, wintypes.DWORD]
user32.MonitorFromPoint.restype = wintypes.HMONITOR
user32.GetMonitorInfoW.argtypes = [wintypes.HMONITOR, ctypes.POINTER(MONITORINFOEXW)]
user32.GetMonitorInfoW.restype = wintypes.BOOL
user32.GetCursorPos.argtypes = [ctypes.POINTER(wintypes.POINT)]
user32.GetCursorPos.restype = wintypes.BOOL
user32.SetWindowPos.argtypes = [
    wintypes.HWND, wintypes.HWND,
    ctypes.c_int, ctypes.c_int, ctypes.c_int, ctypes.c_int,
    wintypes.UINT
]
user32.SetWindowPos.restype = wintypes.BOOL
user32.GetWindowLongPtrW.argtypes = [wintypes.HWND, ctypes.c_int]
user32.GetWindowLongPtrW.restype = ctypes.c_ssize_t
user32.SetWindowLongPtrW.argtypes = [wintypes.HWND, ctypes.c_int, ctypes.c_ssize_t]
user32.SetWindowLongPtrW.restype = ctypes.c_ssize_t
user32.RegisterWindowMessageW.argtypes = [wintypes.LPCWSTR]
user32.RegisterWindowMessageW.restype = wintypes.UINT
user32.PostMessageW.argtypes = [wintypes.HWND, wintypes.UINT, wintypes.WPARAM, wintypes.LPARAM]
user32.PostMessageW.restype = wintypes.BOOL
user32.IsWindow.argtypes = [wintypes.HWND]
user32.IsWindow.restype = wintypes.BOOL

WM_PINNED_ACTION = user32.RegisterWindowMessageW(ACTION_MSG_NAME)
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
    from PySide6.QtCore import Qt, QTimer, Signal, QRect
    from PySide6.QtWidgets import (
        QApplication, QWidget, QVBoxLayout, QHBoxLayout, QLabel,
        QPushButton, QMenu, QSystemTrayIcon, QSlider, QFrame
    )
    from PySide6.QtGui import QIcon, QFont, QCursor, QColor, QPixmap, QPainter, QBrush
except ImportError:
    try:
        from PyQt6 import QtCore, QtGui, QtWidgets
        from PyQt6.QtCore import Qt, QTimer, pyqtSignal as Signal, QRect
        from PyQt6.QtWidgets import (
            QApplication, QWidget, QVBoxLayout, QHBoxLayout, QLabel,
            QPushButton, QMenu, QSystemTrayIcon, QSlider, QFrame
        )
        from PyQt6.QtGui import QIcon, QFont, QCursor, QColor, QPixmap, QPainter, QBrush
    except ImportError:
        from PyQt5 import QtCore, QtGui, QtWidgets
        from PyQt5.QtCore import Qt, QTimer, pyqtSignal as Signal, QRect
        from PyQt5.QtWidgets import (
            QApplication, QWidget, QVBoxLayout, QHBoxLayout, QLabel,
            QPushButton, QMenu, QSystemTrayIcon, QSlider, QFrame
        )
        from PyQt5.QtGui import QIcon, QFont, QCursor, QColor, QPixmap, QPainter, QBrush

if hasattr(Qt, "WindowType"):
    FLAG_POPUP = (
        Qt.WindowType.FramelessWindowHint
        | Qt.WindowType.WindowStaysOnTopHint
        | Qt.WindowType.Tool
    )
    if hasattr(Qt.WindowType, "WindowDoesNotAcceptFocus"):
        FLAG_POPUP |= Qt.WindowType.WindowDoesNotAcceptFocus
    WA_TRANSLUCENT = Qt.WidgetAttribute.WA_TranslucentBackground
    CURSOR_POINTER = Qt.CursorShape.PointingHandCursor
    CURSOR_SIZEALL = Qt.CursorShape.SizeAllCursor
    MOUSE_LEFT = Qt.MouseButton.LeftButton
    MOUSE_RIGHT = Qt.MouseButton.RightButton
    TRAY_TRIGGER = QSystemTrayIcon.ActivationReason.Trigger
    ORIENT_HORIZONTAL = Qt.Orientation.Horizontal
    ALIGN_CENTER = Qt.AlignmentFlag.AlignCenter
    SMOOTH_TRANSFORM = Qt.TransformationMode.SmoothTransformation
    KEEP_ASPECT = Qt.AspectRatioMode.KeepAspectRatio
else:
    FLAG_POPUP = Qt.FramelessWindowHint | Qt.WindowStaysOnTopHint | Qt.Tool
    if hasattr(Qt, "WindowDoesNotAcceptFocus"):
        FLAG_POPUP |= Qt.WindowDoesNotAcceptFocus
    WA_TRANSLUCENT = Qt.WA_TranslucentBackground
    CURSOR_POINTER = Qt.PointingHandCursor
    CURSOR_SIZEALL = Qt.SizeAllCursor
    MOUSE_LEFT = Qt.LeftButton
    MOUSE_RIGHT = Qt.RightButton
    TRAY_TRIGGER = QSystemTrayIcon.Trigger
    ORIENT_HORIZONTAL = Qt.Horizontal
    ALIGN_CENTER = Qt.AlignCenter
    SMOOTH_TRANSFORM = Qt.SmoothTransformation
    KEEP_ASPECT = Qt.KeepAspectRatio

FONT_STYLE_BASE = 'font-family: "Consolas", "Microsoft YaHei UI", monospace;'
PALETTE_BLACK = "#18181B"
PALETTE_ROSE = "#E11D48"
PALETTE_ROSE_LIGHT = "#FB7185"
PALETTE_ORANGE = "#C2410C"
PALETTE_ORANGE_LIGHT = "#FB923C"
BLOOD_ORANGE = "#FF4500"
BLOOD_ORANGE_HOVER = "#FF6A33"
BLOOD_ORANGE_ACTIVE = "#DC2626"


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
    return max(0, min(95, v))


def load_saved_transparency() -> int:
    if CONFIG_FILE.exists():
        try:
            data = json.loads(CONFIG_FILE.read_text(encoding="utf-8"))
            if isinstance(data, dict) and "transparency" in data:
                return clamp_transparency(data["transparency"])
        except Exception:
            pass
    return DEFAULT_TRANSPARENCY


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


def resolve_tray_icon() -> QIcon:
    candidates = [
        PROJECT_DIR / "Z-Resources" / "photo" / "padlock.png",
        PROJECT_DIR / "photo" / "padlock.png",
        PROJECT_DIR / "Z-Resources" / "photo" / "raymond.png",
    ]
    for p in candidates:
        if p.exists():
            ico = QIcon(str(p))
            if not ico.isNull():
                return ico

    pm = QPixmap(32, 32)
    pm.fill(Qt.GlobalColor.transparent if hasattr(Qt, "GlobalColor") else Qt.transparent)
    painter = QPainter(pm)
    painter.setRenderHint(
        QPainter.RenderHint.Antialiasing if hasattr(QPainter, "RenderHint") else QPainter.Antialiasing
    )
    painter.setBrush(QBrush(QColor(PALETTE_BLACK)))
    painter.setPen(Qt.PenStyle.NoPen if hasattr(Qt, "PenStyle") else Qt.NoPen)
    painter.drawRoundedRect(4, 12, 24, 16, 4, 4)
    painter.setBrush(QBrush(QColor(PALETTE_ROSE)))
    painter.drawRoundedRect(10, 4, 12, 10, 5, 5)
    painter.end()
    return QIcon(pm)


def _resolve_icon_candidate(raw_token: str) -> str:
    """Resolve an AHK icon filename or relative path fragment to an existing image file."""
    cleaned = raw_token.strip().strip('"').strip("'").lstrip("\\/")
    if not cleaned:
        return ""

    # Normalize relative fragments such as "Z-Resources\photo\foo.png" or "photo\foo.png"
    rel_path = Path(cleaned)
    candidates = []
    if rel_path.is_absolute():
        candidates.append(rel_path)
    else:
        candidates.append(PROJECT_DIR / rel_path)
        name_only = rel_path.name
        candidates.extend([
            PROJECT_DIR / "Z-Resources" / "photo" / name_only,
            PROJECT_DIR / "photo" / name_only,
            PROJECT_DIR / name_only,
        ])

    for cand in candidates:
        if cand.is_file():
            return str(cand)
    return ""


def _parse_ahk_icon_map(site_cfg_path: Path) -> dict:
    """Parse ICON_* definitions (both ResolveIconPath(...) and direct paths) from SiteConfigs.ahk."""
    icons_map = {}
    if not site_cfg_path.exists():
        return icons_map

    text = site_cfg_path.read_text(encoding="utf-8", errors="ignore")
    # Strip single-line ';' comments so commented paths don't interfere
    text_no_comments = re.sub(r'(?m)(?:^|\s);[^\r\n]*', '', text)

    # 1. Match single-line or multi-line ResolveIconPath("a.png", ... "b.png")
    resolve_pat = re.compile(
        r'(?:global\s+)?(ICON_[A-Za-z0-9_]+)\s*:=\s*ResolveIconPath\s*\((.*?)\)',
        re.DOTALL,
    )
    for m in resolve_pat.finditer(text_no_comments):
        var_name = m.group(1)
        args_body = m.group(2)
        for qm in re.finditer(r'"([^"\r\n]+)"', args_body):
            resolved = _resolve_icon_candidate(qm.group(1))
            if resolved:
                icons_map[var_name] = resolved
                break

    # 2. Fallback: direct path assignments containing image filenames (e.g. A_ScriptDir "\...\foo.png")
    direct_pat = re.compile(
        r'(?:global\s+)?(ICON_[A-Za-z0-9_]+)\s*:=\s*([^\r\n]+)'
    )
    for m in direct_pat.finditer(text_no_comments):
        var_name = m.group(1)
        if var_name in icons_map:
            continue
        rhs = m.group(2)
        for qm in re.finditer(r'"([^"\r\n]+\.(?:png|ico|jpg|jpeg|bmp|webp))"', rhs, re.IGNORECASE):
            resolved = _resolve_icon_candidate(qm.group(1))
            if resolved:
                icons_map[var_name] = resolved
                break

    return icons_map


# ------------------------------------------------------------------------------
# 3. Fallback AHK Cluster Definition Loader (Syncs with Settings/SiteConfigs/RadialCluster)
# ------------------------------------------------------------------------------
def load_cluster_items_from_ahk() -> list:
    settings_path = PROJECT_DIR / "Z-Config" / "Settings.ahk"
    site_cfg_path = PROJECT_DIR / "Z-Config" / "SiteConfigs.ahk"
    cluster_path = PROJECT_DIR / "Z-Lib" / "RadialCluster.ahk"

    vars_map = {}
    if settings_path.exists():
        text = settings_path.read_text(encoding="utf-8", errors="ignore")
        for m in re.finditer(r'global\s+(CFG_[A-Za-z0-9_]+)\s*:=\s*([^\r\n;]+)', text):
            name = m.group(1)
            raw_val = m.group(2).strip()
            if raw_val.startswith('"') and raw_val.endswith('"'):
                vars_map[name] = raw_val.strip('"')
            else:
                try:
                    vars_map[name] = int(raw_val)
                except ValueError:
                    vars_map[name] = raw_val

    icons_map = _parse_ahk_icon_map(site_cfg_path)

    items = []
    if cluster_path.exists():
        text = cluster_path.read_text(encoding="utf-8", errors="ignore")
        pattern = re.compile(
            r'this\.AddItem\(\s*"([^"]+)"\s*,\s*"([^"]+)"\s*,\s*(ICON_[A-Za-z0-9_]+)\s*,'
            r'\s*(CFG_[A-Za-z0-9_]+)\s*,\s*(CFG_[A-Za-z0-9_]+)\s*,\s*"([^"]*)"\s*,'
            r'\s*"([^"]*)"\s*(?:,\s*"([^"]*)")?\s*(?:,\s*"([^"]*)")?\s*(?:,\s*(true|false))?'
        )
        for m in pattern.finditer(text):
            item_id = m.group(1)
            if item_id == "original":
                continue
            title = m.group(2)
            icon_var = m.group(3)
            off_x = vars_map.get(m.group(4), 0)
            off_y = vars_map.get(m.group(5), 0)
            size_opt = m.group(8) or "h44 w-1"
            fallback = m.group(9) or item_id
            is_special = (m.group(10) == "true")

            if not isinstance(off_x, int) or not isinstance(off_y, int):
                continue
            if off_y >= 230:
                continue

            h_match = re.search(r'h(\d+)', size_opt)
            target_h = int(h_match.group(1)) if h_match else 44
            icon_path = icons_map.get(icon_var, "")

            w, h = target_h, target_h
            if icon_path and os.path.exists(icon_path):
                pm = QPixmap(icon_path)
                if not pm.isNull() and pm.height() > 0:
                    w = max(16, int(round(pm.width() * (target_h / pm.height()))))
                    h = target_h

            rel_x = off_x - w if is_special else off_x
            rel_y = off_y - (h // 2) if is_special else off_y

            items.append({
                "id": item_id,
                "title": title,
                "icon_path": icon_path,
                "x": rel_x,
                "y": rel_y,
                "w": w,
                "h": h,
                "fallback": fallback,
            })

    if not any(it["id"] == "padlock" for it in items):
        pad_path = ""
        for base in (PROJECT_DIR / "Z-Resources" / "photo", PROJECT_DIR / "photo"):
            cand = base / "padlock.png"
            if cand.exists():
                pad_path = str(cand)
                break
        items.append({
            "id": "padlock",
            "title": "Unpin Cluster",
            "icon_path": pad_path,
            "x": 182,
            "y": -162,
            "w": 42,
            "h": 42,
            "fallback": "Lock",
        })

    return items


# ------------------------------------------------------------------------------
# 4. Interactive Cluster Icon Widget
# ------------------------------------------------------------------------------
class ClusterIconButton(QLabel):
    clicked = Signal(str, str)  # (item_id, "left" | "right")

    def __init__(self, item: dict, is_dark: bool = True, parent=None):
        super().__init__(parent)
        self.item_id = item["id"]
        self.item_title = item.get("title", self.item_id)
        self.icon_path = item.get("icon_path", "")
        self.fallback = item.get("fallback", self.item_id)
        self.target_w = max(16, int(item.get("w", 44)))
        self.target_h = max(16, int(item.get("h", 44)))
        self.is_dark = is_dark

        self.setFixedSize(self.target_w, self.target_h)
        self.setAlignment(ALIGN_CENTER)
        self.setCursor(CURSOR_POINTER)
        self.setToolTip(
            "取消固定并关闭窗口" if self.item_id == "padlock" else self.item_title
        )

        self._load_visual()
        self.update_theme(is_dark)

    def _load_visual(self):
        resolved_path = self.icon_path
        if not (resolved_path and os.path.exists(resolved_path)) and resolved_path:
            resolved_path = _resolve_icon_candidate(os.path.basename(resolved_path))

        if resolved_path and os.path.exists(resolved_path):
            pm = QPixmap(resolved_path)
            if not pm.isNull():
                scaled = pm.scaled(
                    self.target_w,
                    self.target_h,
                    KEEP_ASPECT,
                    SMOOTH_TRANSFORM,
                )
                self.setPixmap(scaled)
                return
        self.setText(self.fallback)
        self.setFont(make_ui_font(8.0, bold=True))
        self.setMaximumWidth(16777215)
        self.adjustSize()
        self.setFixedSize(max(self.target_w, self.width() + 6), self.target_h)

    def update_theme(self, is_dark: bool):
        self.is_dark = is_dark
        fg = "#F4F4F5" if is_dark else PALETTE_BLACK
        hover_bg = (
            "rgba(244, 63, 94, 48)"
            if self.item_id == "padlock"
            else ("rgba(255, 255, 255, 32)" if is_dark else "rgba(24, 24, 27, 20)")
        )
        self.setStyleSheet(f"""
            QLabel {{
                {FONT_STYLE_BASE}
                color: {fg};
                background-color: transparent;
                border-radius: 7px;
            }}
            QLabel:hover {{
                background-color: {hover_bg};
            }}
        """)

    def mousePressEvent(self, event):
        btn = event.button()
        if btn in (MOUSE_LEFT, MOUSE_RIGHT):
            event.accept()
            return
        super().mousePressEvent(event)

    def mouseReleaseEvent(self, event):
        btn = event.button()
        if btn == MOUSE_LEFT:
            event.accept()
            if self.rect().contains(event.pos()):
                self.clicked.emit(self.item_id, "left")
            return
        if btn == MOUSE_RIGHT:
            event.accept()
            if self.rect().contains(event.pos()):
                self.clicked.emit(self.item_id, "right")
            return
        super().mouseReleaseEvent(event)


# ------------------------------------------------------------------------------
# 5. Thread-Safe HTTP Bridge & Pinned Cluster Window
# ------------------------------------------------------------------------------
class PinnedBridge(QtCore.QObject):
    show_signal = Signal(dict)
    move_signal = Signal(dict)
    hide_signal = Signal()
    toggle_setting_signal = Signal()


g_bridge = PinnedBridge()


class PinnedClusterWindow(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle(WINDOW_TITLE)
        self.setWindowFlags(FLAG_POPUP)
        self.setAttribute(WA_TRANSLUCENT)
        self.setMouseTracking(True)

        self.transparency = load_saved_transparency()
        self.is_setting_open = False
        self.ahk_hwnd = 0
        self.icon_widgets = []

        self._is_dragging = False
        self._drag_offset = None

        self.save_config_timer = QTimer(self)
        self.save_config_timer.setSingleShot(True)
        self.save_config_timer.timeout.connect(
            lambda: save_transparency_config(self.transparency)
        )

        self.init_ui()
        self.apply_transparency_theme(self.transparency, save=False)

    def init_ui(self):
        outer = QVBoxLayout(self)
        outer.setContentsMargins(0, 0, 0, 0)
        outer.setSpacing(0)

        self.card = QWidget(self)
        self.card.setObjectName("mainCard")
        self.card.setMouseTracking(True)
        outer.addWidget(self.card)

        # Top-right borderless "setting" text button in blood-orange color
        self.setting_btn = QPushButton("setting", self.card)
        self.setting_btn.setFlat(True)
        self.setting_btn.setCursor(CURSOR_POINTER)
        self.setting_btn.setToolTip("Setting (\u900f\u660e\u5ea6\u8c03\u8282)")
        self.setting_btn.setFont(make_ui_font(8.5, bold=True))
        self.setting_btn.adjustSize()
        self.setting_btn.setFixedSize(max(48, self.setting_btn.width() + 2), 20)
        self.setting_btn.clicked.connect(self.toggle_setting_panel)

        # Collapsible Setting Panel (opens right below the top-right "setting" text)
        self.setting_panel = QFrame(self.card)
        self.setting_panel.setObjectName("settingPanel")
        self.setting_panel.setVisible(False)
        self.setting_panel.setFixedSize(256, 92)

        cp_layout = QVBoxLayout(self.setting_panel)
        cp_layout.setContentsMargins(10, 8, 10, 8)
        cp_layout.setSpacing(6)

        cp_top = QHBoxLayout()
        cp_top.setContentsMargins(0, 0, 0, 0)
        cp_top.setSpacing(6)

        self.cp_title_lbl = QLabel("Setting \u00b7 \u900f\u660e\u5ea6", self.setting_panel)
        self.cp_title_lbl.setFont(make_ui_font(8.5, bold=True))

        self.opacity_val_lbl = QLabel("", self.setting_panel)
        self.opacity_val_lbl.setFont(make_ui_font(8.0, bold=True))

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

        preset_row = QHBoxLayout()
        preset_row.setContentsMargins(0, 0, 0, 0)
        preset_row.setSpacing(4)

        presets = [
            ("0%\u767d", 0),
            ("20%", 20),
            ("30%", 30),
            ("50%", 50),
            ("80%", 80),
        ]
        self.preset_buttons = []
        for label_txt, preset_val in presets:
            btn = QPushButton(label_txt, self.setting_panel)
            btn.setCursor(CURSOR_POINTER)
            btn.setFont(make_ui_font(7.5, bold=True))
            btn.clicked.connect(
                lambda checked=False, v=preset_val: self.set_transparency_from_preset(v)
            )
            preset_row.addWidget(btn)
            self.preset_buttons.append((btn, preset_val))

        cp_layout.addLayout(preset_row)

    def _apply_noactivate_topmost(self):
        hwnd = int(self.winId()) if self.winId() else 0
        if not hwnd:
            return
        GWL_EXSTYLE = -20
        WS_EX_TOPMOST = 0x00000008
        WS_EX_TOOLWINDOW = 0x00000080
        WS_EX_NOACTIVATE = 0x08000000
        ex_style = user32.GetWindowLongPtrW(hwnd, GWL_EXSTYLE)
        new_style = ex_style | WS_EX_TOPMOST | WS_EX_TOOLWINDOW | WS_EX_NOACTIVATE
        if new_style != ex_style:
            user32.SetWindowLongPtrW(hwnd, GWL_EXSTYLE, new_style)
        # HWND_TOPMOST (-1), SWP_NOSIZE(0x01) | SWP_NOMOVE(0x02) | SWP_NOACTIVATE(0x10) | SWP_SHOWWINDOW(0x40) = 0x0053
        user32.SetWindowPos(hwnd, -1, 0, 0, 0, 0, 0x0053)

    def _clamp_to_cursor_screen(self, desired_x: int, desired_y: int, card_w: int, card_h: int):
        """
        Strictly clamp the window rect within the available work area of the monitor
        where the mouse cursor is currently located, preventing any edge overflow.
        """
        q_pos = QCursor.pos()
        screen = QApplication.screenAt(q_pos) or QApplication.primaryScreen()
        if screen is not None:
            avail = screen.availableGeometry()
            wL = avail.left()
            wT = avail.top()
            wR = avail.left() + avail.width()
            wB = avail.top() + avail.height()
        else:
            pt = wintypes.POINT()
            user32.GetCursorPos(ctypes.byref(pt))
            hmon = user32.MonitorFromPoint(pt, 2)
            mi = MONITORINFOEXW()
            mi.cbSize = ctypes.sizeof(MONITORINFOEXW)
            if user32.GetMonitorInfoW(hmon, ctypes.byref(mi)):
                wL, wT, wR, wB = mi.rcWork.left, mi.rcWork.top, mi.rcWork.right, mi.rcWork.bottom
            else:
                wL, wT, wR, wB = 0, 0, 1920, 1080

        margin = 6
        max_x = max(wL + margin, wR - card_w - margin)
        max_y = max(wT + margin, wB - card_h - margin)
        clamped_x = max(wL + margin, min(desired_x, max_x))
        clamped_y = max(wT + margin, min(desired_y, max_y))
        return clamped_x, clamped_y

    def rebuild_icons(self, items: list):
        for w in self.icon_widgets:
            w.hide()
            w.deleteLater()
        self.icon_widgets.clear()

        if not items:
            items = load_cluster_items_from_ahk()

        valid_items = [
            it for it in items
            if int(it.get("w", 0)) > 0 and int(it.get("h", 0)) > 0
        ]
        if not valid_items:
            return None

        min_x = min(int(it["x"]) for it in valid_items)
        min_y = min(int(it["y"]) for it in valid_items)
        max_x = max(int(it["x"]) + int(it["w"]) for it in valid_items)
        max_y = max(int(it["y"]) + int(it["h"]) for it in valid_items)

        content_w = max_x - min_x
        content_h = max_y - min_y

        card_w = content_w + EDGE_PADDING * 2
        card_h = content_h + EDGE_PADDING * 2

        is_dark = (self.transparency > 0)
        placed_rects = []

        for it in valid_items:
            lx = EDGE_PADDING + (int(it["x"]) - min_x)
            ly = EDGE_PADDING + (int(it["y"]) - min_y)
            btn = ClusterIconButton(it, is_dark=is_dark, parent=self.card)
            btn.move(lx, ly)
            btn.clicked.connect(self.on_icon_clicked)
            btn.show()
            self.icon_widgets.append(btn)
            placed_rects.append(QRect(lx, ly, btn.width(), btn.height()))

        # Place borderless blood-orange "setting" text in top-right corner (10px from top & right edges)
        sb_w = self.setting_btn.width()
        sb_h = self.setting_btn.height()
        sb_x = card_w - EDGE_PADDING - sb_w
        sb_y = EDGE_PADDING
        sb_rect = QRect(sb_x - 3, sb_y - 3, sb_w + 6, sb_h + 6)

        # If top-right corner ever collides with an icon, shift left to nearest free slot
        if any(sb_rect.intersects(r) for r in placed_rects):
            for step_x in range(sb_x - 8, EDGE_PADDING, -8):
                cand_rect = QRect(step_x - 3, sb_y - 3, sb_w + 6, sb_h + 6)
                if not any(cand_rect.intersects(r) for r in placed_rects):
                    sb_x = step_x
                    break

        self.setting_btn.move(sb_x, sb_y)
        self.setting_btn.raise_()

        # Position collapsible setting panel directly below the top-right "setting" button
        sp_w = self.setting_panel.width()
        sp_x = max(EDGE_PADDING, min(card_w - EDGE_PADDING - sp_w, sb_x + sb_w - sp_w))
        sp_y = sb_y + sb_h + 6
        self.setting_panel.move(sp_x, sp_y)
        self.setting_panel.raise_()

        self.card.setFixedSize(card_w, card_h)
        self.setFixedSize(card_w, card_h)

        return min_x, min_y, card_w, card_h

    def show_cluster(self, payload: dict):
        if "ahk_hwnd" in payload:
            try:
                self.ahk_hwnd = int(payload["ahk_hwnd"])
            except Exception:
                pass

        items = payload.get("items") or []
        anchor_x = int(payload.get("anchor_x", 0))
        anchor_y = int(payload.get("anchor_y", 0))

        # Toggle off if already visible and user clicks padlock again
        if payload.get("toggle", False) and self.isVisible():
            self.hide_cluster()
            return

        bounds = self.rebuild_icons(items)
        if not bounds:
            return
        min_x, min_y, card_w, card_h = bounds

        if anchor_x == 0 and anchor_y == 0:
            q_pos = QCursor.pos()
            desired_x = q_pos.x() - (card_w // 2)
            desired_y = q_pos.y() - (card_h // 2)
        else:
            desired_x = anchor_x + min_x - EDGE_PADDING
            desired_y = anchor_y + min_y - EDGE_PADDING

        target_x, target_y = self._clamp_to_cursor_screen(desired_x, desired_y, card_w, card_h)
        self.move(target_x, target_y)
        self.show()
        self._apply_noactivate_topmost()

    def move_near_mouse(self, payload: dict):
        """
        When already pinned, move the pinned window near the current mouse position
        and clamp strictly within the mouse's current monitor work area.
        """
        if "ahk_hwnd" in payload:
            try:
                self.ahk_hwnd = int(payload["ahk_hwnd"])
            except Exception:
                pass

        items = payload.get("items") or []
        if items:
            bounds = self.rebuild_icons(items)
            if not bounds:
                return
            _, _, card_w, card_h = bounds
        else:
            if not self.icon_widgets:
                bounds = self.rebuild_icons([])
                if not bounds:
                    return
            card_w = self.width()
            card_h = self.height()

        q_pos = QCursor.pos()
        desired_x = q_pos.x() - (card_w // 2)
        desired_y = q_pos.y() - (card_h // 2)

        target_x, target_y = self._clamp_to_cursor_screen(desired_x, desired_y, card_w, card_h)
        self.move(target_x, target_y)
        if not self.isVisible():
            self.show()
        self._apply_noactivate_topmost()

    def hide_cluster(self):
        self.is_setting_open = False
        self.setting_panel.setVisible(False)
        self._update_setting_btn_style()
        self.hide()

    def on_icon_clicked(self, item_id: str, button: str):
        if item_id == "padlock":
            self.hide_cluster()
            self._dispatch_to_ahk("padlock", "unpin")
            return

        # Keep pinned window visible & topmost, execute AHK action in background
        self._dispatch_to_ahk(item_id, button)
        QTimer.singleShot(40, self._apply_noactivate_topmost)

    def _dispatch_to_ahk(self, item_id: str, button: str):
        try:
            tmp_file = ACTION_FILE.with_suffix(".tmp")
            data = json.dumps(
                {"id": item_id, "button": button, "ts": time.time()},
                ensure_ascii=False,
            )
            tmp_file.write_text(data, encoding="utf-8")
            os.replace(str(tmp_file), str(ACTION_FILE))
        except Exception:
            pass

        if WM_PINNED_ACTION:
            target_hwnd = self.ahk_hwnd if (self.ahk_hwnd and user32.IsWindow(self.ahk_hwnd)) else 0xFFFF
            user32.PostMessageW(target_hwnd, WM_PINNED_ACTION, 0, 0)

    # --- Setting Panel & Borderless Blood-Orange "setting" Text ---
    def toggle_setting_panel(self):
        self.is_setting_open = not self.is_setting_open
        self.setting_panel.setVisible(self.is_setting_open)
        if self.is_setting_open:
            self.setting_panel.raise_()
        self._update_setting_btn_style()

    def _update_setting_btn_style(self):
        text_col = BLOOD_ORANGE_ACTIVE if self.is_setting_open else BLOOD_ORANGE
        self.setting_btn.setStyleSheet(f"""
            QPushButton {{
                {FONT_STYLE_BASE}
                background-color: transparent;
                color: {text_col};
                border: none;
                outline: none;
                padding: 0px 2px;
            }}
            QPushButton:hover {{
                background-color: transparent;
                color: {BLOOD_ORANGE_HOVER};
                border: none;
            }}
            QPushButton:pressed {{
                background-color: transparent;
                color: {BLOOD_ORANGE_ACTIVE};
                border: none;
            }}
        """)

    def on_opacity_slider_changed(self, value: int):
        self.apply_transparency_theme(value, save=True)

    def set_transparency_from_preset(self, value: int):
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

        if t == 0:
            self.opacity_val_lbl.setText("0% (\u767d\u5e95)")
        elif t == 95:
            self.opacity_val_lbl.setText("95% (\u6700\u4f4e5%)")
        else:
            self.opacity_val_lbl.setText(f"{t}% (\u53ef\u89c1{opacity_pct}%)")

        rose_pill_bg = "rgba(255, 69, 0, 34)" if is_dark else "rgba(255, 69, 0, 22)"
        self.cp_title_lbl.setStyleSheet(
            f"{FONT_STYLE_BASE} color: {BLOOD_ORANGE}; background: transparent; border: none;"
        )
        self.opacity_val_lbl.setStyleSheet(
            f"{FONT_STYLE_BASE} color: {BLOOD_ORANGE}; background: {rose_pill_bg}; "
            f"border-radius: 5px; padding: 2px 6px;"
        )

        groove_bg = "rgba(255, 255, 255, 34)" if is_dark else "rgba(24, 24, 27, 38)"
        handle_bg = "#18181B" if is_dark else "#FFFFFF"
        self.opacity_slider.setStyleSheet(f"""
            QSlider::groove:horizontal {{
                height: 5px;
                background: {groove_bg};
                border-radius: 2px;
            }}
            QSlider::sub-page:horizontal {{
                background: {BLOOD_ORANGE};
                border-radius: 2px;
            }}
            QSlider::handle:horizontal {{
                background: {handle_bg};
                border: 2px solid {BLOOD_ORANGE};
                width: 13px;
                height: 13px;
                margin: -4px 0;
                border-radius: 7px;
            }}
            QSlider::handle:horizontal:hover {{
                border: 2px solid {BLOOD_ORANGE_HOVER};
            }}
        """)

        for btn, p_val in self.preset_buttons:
            is_cur = (p_val == t)
            if is_cur:
                btn.setStyleSheet(f"""
                    QPushButton {{
                        {FONT_STYLE_BASE}
                        background-color: {BLOOD_ORANGE};
                        color: #FFFFFF;
                        border: none;
                        border-radius: 5px;
                        padding: 3px 5px;
                    }}
                """)
            else:
                p_bg = "rgba(255, 255, 255, 18)" if is_dark else "rgba(24, 24, 27, 14)"
                p_fg = "#E4E4E7" if is_dark else PALETTE_BLACK
                p_hv = "rgba(255, 69, 0, 34)" if is_dark else "rgba(255, 69, 0, 22)"
                btn.setStyleSheet(f"""
                    QPushButton {{
                        {FONT_STYLE_BASE}
                        background-color: {p_bg};
                        color: {p_fg};
                        border: none;
                        border-radius: 5px;
                        padding: 3px 5px;
                    }}
                    QPushButton:hover {{
                        background-color: {p_hv};
                        color: {BLOOD_ORANGE};
                    }}
                """)

        if not is_dark:
            # 0% Transparency -> Pure White Solid Background (#FFFFFF)
            self.card.setStyleSheet(f"""
                QWidget#mainCard {{
                    {FONT_STYLE_BASE}
                    background-color: #FFFFFF;
                    border: 1px solid #E4E4E7;
                    border-radius: 12px;
                }}
            """)
            cp_bg = "#FAFAFA"
            cp_border = "1px solid #E4E4E7"
        else:
            # >0% Transparency -> Crystal-Clear Dark Black-Gray Glass (Default 30% -> alpha 179)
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
            cp_bg = "rgba(24, 26, 32, 236)"
            cp_border = "1px solid rgba(255, 255, 255, 42)"

        self.setting_panel.setStyleSheet(f"""
            QFrame#settingPanel {{
                background-color: {cp_bg};
                border: {cp_border};
                border-radius: 8px;
            }}
        """)

        self._update_setting_btn_style()
        for w in self.icon_widgets:
            w.update_theme(is_dark)

        if save:
            self.save_config_timer.start(220)

    # --- Drag-to-Move & Double-Click Empty Area to Close ---
    def _is_empty_area_at(self, local_pos) -> bool:
        child = self.childAt(local_pos)
        if isinstance(child, (ClusterIconButton, QPushButton, QSlider)):
            return False
        if child is not None and (child is self.setting_panel or self.setting_panel.isAncestorOf(child)):
            return False
        return True

    def mousePressEvent(self, event):
        if event.button() == MOUSE_LEFT:
            gpos = event.globalPosition().toPoint() if hasattr(event, "globalPosition") else event.globalPos()
            lpos = self.mapFromGlobal(gpos)
            if self._is_empty_area_at(lpos):
                self._is_dragging = True
                self._drag_offset = gpos - self.frameGeometry().topLeft()
                self.setCursor(CURSOR_SIZEALL)
                event.accept()
                return
        super().mousePressEvent(event)

    def mouseDoubleClickEvent(self, event):
        if event.button() == MOUSE_LEFT:
            gpos = event.globalPosition().toPoint() if hasattr(event, "globalPosition") else event.globalPos()
            lpos = self.mapFromGlobal(gpos)
            if self._is_empty_area_at(lpos):
                self._is_dragging = False
                self._drag_offset = None
                self.unsetCursor()
                self.hide_cluster()
                self._dispatch_to_ahk("padlock", "unpin")
                event.accept()
                return
        super().mouseDoubleClickEvent(event)

    def mouseMoveEvent(self, event):
        if self._is_dragging and self._drag_offset is not None:
            gpos = event.globalPosition().toPoint() if hasattr(event, "globalPosition") else event.globalPos()
            self.move(gpos - self._drag_offset)
            event.accept()
            return
        super().mouseMoveEvent(event)

    def mouseReleaseEvent(self, event):
        if event.button() == MOUSE_LEFT and self._is_dragging:
            self._is_dragging = False
            self._drag_offset = None
            self.unsetCursor()
            event.accept()
            return
        super().mouseReleaseEvent(event)

    def closeEvent(self, event):
        event.ignore()
        self.hide_cluster()


# ------------------------------------------------------------------------------
# 6. System Tray Controller
# ------------------------------------------------------------------------------
class PinnedClusterTrayController:
    def __init__(self, app: QApplication, window: PinnedClusterWindow):
        self.app = app
        self.window = window
        self.tray = QSystemTrayIcon(resolve_tray_icon(), self.app)
        self.tray.setToolTip("Raymond Pinned Cluster Service (Port 15060)")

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
                background-color: rgba(255, 69, 0, 42);
                color: {BLOOD_ORANGE};
            }}
        """)

        act_show = self.menu.addAction("Show Pinned Cluster")
        act_hide = self.menu.addAction("Hide Pinned Cluster")
        self.menu.addSeparator()
        act_reload = self.menu.addAction("Reload Service")
        act_exit = self.menu.addAction("Exit Service")

        act_show.triggered.connect(lambda: self.window.show_cluster({}))
        act_hide.triggered.connect(self.window.hide_cluster)
        act_reload.triggered.connect(self.reload_service)
        act_exit.triggered.connect(self.exit_service)

        self.tray.setContextMenu(self.menu)
        self.tray.activated.connect(self.on_tray_activated)
        self.tray.show()

    def on_tray_activated(self, reason):
        if reason == TRAY_TRIGGER:
            if self.window.isVisible():
                self.window.hide_cluster()
            else:
                self.window.show_cluster({})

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
# 7. Local HTTP Control Server (127.0.0.1:15060)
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
            g_bridge.show_signal.emit({})
            self._send_ok("OK")
        elif self.path == "/move":
            g_bridge.move_signal.emit({})
            self._send_ok("OK")
        elif self.path == "/hide":
            g_bridge.hide_signal.emit()
            self._send_ok("OK")
        elif self.path == "/setting":
            g_bridge.toggle_setting_signal.emit()
            self._send_ok("OK")
        else:
            self._send_ok("READY")

    def do_POST(self):
        content_len = int(self.headers.get("Content-Length", 0))
        raw = self.rfile.read(content_len).decode("utf-8", errors="ignore") if content_len > 0 else "{}"
        try:
            payload = json.loads(raw)
            if not isinstance(payload, dict):
                payload = {}
        except Exception:
            payload = {}

        if self.path == "/show":
            g_bridge.show_signal.emit(payload)
            self._send_ok("OK")
        elif self.path == "/move":
            g_bridge.move_signal.emit(payload)
            self._send_ok("OK")
        elif self.path == "/hide":
            g_bridge.hide_signal.emit()
            self._send_ok("OK")
        elif self.path == "/setting":
            g_bridge.toggle_setting_signal.emit()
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

    win = PinnedClusterWindow()
    g_bridge.show_signal.connect(win.show_cluster)
    g_bridge.move_signal.connect(win.move_near_mouse)
    g_bridge.hide_signal.connect(win.hide_cluster)
    g_bridge.toggle_setting_signal.connect(win.toggle_setting_panel)

    tray_ctrl = PinnedClusterTrayController(app, win)

    t = threading.Thread(target=run_http_server, daemon=True)
    t.start()

    sys.exit(app.exec())


if __name__ == "__main__":
    main()
````

---

### 35. `Z-Modules\window_list_config.json`

* **文件名**：`window_list_config.json`
* **相对路径**：`Z-Modules\window_list_config.json`
* **绝对路径**：`C:\Users\raymond\Desktop\Hotkey-R\Z-Modules\window_list_config.json`
* **文件类型**：JSON 配置文件 (`.json`)
* **代码行数**：4 行

````json
{
  "transparency": 15,
  "sort_mode": "app_group"
}
````

---

### 36. `Z-Modules\window_list_server.py`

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

### 37. `Z-Modules\Hotkeys\HkAutoReload.ahk`

* **文件名**：`HkAutoReload.ahk`
* **相对路径**：`Z-Modules\Hotkeys\HkAutoReload.ahk`
* **绝对路径**：`C:\Users\raymond\Desktop\Hotkey-R\Z-Modules\Hotkeys\HkAutoReload.ahk`
* **文件类型**：AutoHotkey 脚本 (`.ahk`)
* **代码行数**：272 行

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
        } else if InStr(activeTitle, "prompt_server") {
            targetPyPath := APP_PromptServerPy
            targetPyName := "prompt_server.py"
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
        } else if (pyFileName = "prompt_server.py") {
            RestartPythonProcessByScript(pyFileName, targetPyPath, pyDir)
            Sleep(250)
            SysUtils.ShowTip("📝 " . pyFileName . " 语法检测通过！`n提示词管理服务已自动热重载完成。", -2200)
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

    global APP_GoogleLensServerPy, APP_NotificationServerPy, APP_WindowListServerPy, APP_PinnedClusterServerPy, APP_PromptServerPy, APP_PWAManagerPy, APP_LauncherManagerPy, APP_BatLauncherBuilderPy, APP_VbsLauncherBuilderPy
    global APP_TranslatorEnPy, APP_TranslatorCnPy, APP_TranslateReplacePy, APP_CodePacker, APP_CodePackGeneratorPy, APP_CreateBlank, APP_CreateShortcut, APP_CopyTemplate, APP_AssetsGalleryMd, APP_SymbolInputPy

    knownPaths := [
        IsSet(APP_NotificationServerPy) ? APP_NotificationServerPy : "",
        A_ScriptDir "\Z-Modules\notification_server.py",
        IsSet(APP_WindowListServerPy) ? APP_WindowListServerPy : "",
        A_ScriptDir "\Z-Modules\window_list_server.py",
        IsSet(APP_PinnedClusterServerPy) ? APP_PinnedClusterServerPy : "",
        A_ScriptDir "\Z-Modules\pinned_cluster_server.py",
        IsSet(APP_PromptServerPy) ? APP_PromptServerPy : "",
        A_ScriptDir "\Z-Python\AI\prompt-manager\prompt_server.py",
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
        A_ScriptDir "\Z-Python\codes\codes_pack\codes_pack.py",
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

RestartPythonProcessByScript(scriptName, scriptPath, workDir, restartIfNotFound := true) {
    psKill := "Get-CimInstance Win32_Process | Where-Object { $_.CommandLine -like '*" . scriptName . "*' } | ForEach-Object { Stop-Process -Id $_.ProcessId -Force -ErrorAction SilentlyContinue }"
    try RunWait('powershell.exe -NoProfile -WindowStyle Hidden -Command "' . psKill . '"', , "Hide")
    Sleep(120)

    if (restartIfNotFound) {
        pywExe := SysUtils.ResolveValidPythonw(workDir)
        try Run('"' pywExe '" "' scriptPath '"', workDir, "Hide")
        return true
    }
    return false
}

````

---

### 38. `Z-Modules\Hotkeys\HkFunctionKeys.ahk`

* **文件名**：`HkFunctionKeys.ahk`
* **相对路径**：`Z-Modules\Hotkeys\HkFunctionKeys.ahk`
* **绝对路径**：`C:\Users\raymond\Desktop\Hotkey-R\Z-Modules\Hotkeys\HkFunctionKeys.ahk`
* **文件类型**：AutoHotkey 脚本 (`.ahk`)
* **代码行数**：432 行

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

; --- F12：单击任务管理器 (^+{Esc}) / 快速 4 连击运行 start-with-windows.bat ---
$F12::HandleF12Key()

HandleF12Key(*) {
    global g_F12TapCount
    KeyWait("F12", "T2.0")

    g_F12TapCount++

    if (g_F12TapCount >= 4) {
        g_F12TapCount := 0
        SetTimer(ProcessSingleF12, 0)
        RunStartWithWindowsBat()
        return
    }

    SetTimer(ProcessSingleF12, -300)
}

ProcessSingleF12() {
    global g_F12TapCount
    tapCount := g_F12TapCount
    g_F12TapCount := 0

    if (tapCount == 1) {
        Send("^+{Esc}")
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

### 39. `Z-Modules\Hotkeys\HkMouseAndSideButtons.ahk`

* **文件名**：`HkMouseAndSideButtons.ahk`
* **相对路径**：`Z-Modules\Hotkeys\HkMouseAndSideButtons.ahk`
* **绝对路径**：`C:\Users\raymond\Desktop\Hotkey-R\Z-Modules\Hotkeys\HkMouseAndSideButtons.ahk`
* **文件类型**：AutoHotkey 脚本 (`.ahk`)
* **代码行数**：654 行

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
        if (!g_HomePromptFiredThisHold) {
            g_HomePromptFiredThisHold := true
            g_LastHomePromptTick := A_TickCount
            SetTimer(() => TriggerCopyQByHotkey(), -1)
        }
        KeyWait("RButton", "T10.0")
        g_LastHomePromptTick := A_TickCount
        return
    }

    if (g_HomePromptFiredThisHold || (g_LastHomePromptTick > 0 && (A_TickCount - g_LastHomePromptTick < 500)))
        return

    g_HomePromptFiredThisHold := true
    g_LastHomePromptTick := A_TickCount

    SetTimer(() => PromptManager.Show(), -1)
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

### 40. `Z-Modules\Hotkeys\HkMultiTap.ahk`

* **文件名**：`HkMultiTap.ahk`
* **相对路径**：`Z-Modules\Hotkeys\HkMultiTap.ahk`
* **绝对路径**：`C:\Users\raymond\Desktop\Hotkey-R\Z-Modules\Hotkeys\HkMultiTap.ahk`
* **文件类型**：AutoHotkey 脚本 (`.ahk`)
* **代码行数**：117 行

````autohotkey
#Requires AutoHotkey v2.0
; ==============================================================================
; 文件: Z-Modules\Hotkeys\HkMultiTap.ahk
; 说明: 多击与长按核心引擎 (MultiTap) 注册表及全部回调动作
; ==============================================================================

RegisterMultiTap("q",       3, TripleQAction)
RegisterMultiTap("z",       4, QuadZAction)
RegisterMultiTap("r",       3, TripleRAction)
RegisterMultiTap("y",       3, TripleYAction)
RegisterMultiTap("e",       4, QuadEAction)
RegisterMultiTap("Space",   4, QuadSpaceAction)
RegisterMultiTap("n",       5, PentaNAction)
RegisterMultiTap("m",       4, QuadMAction)
RegisterMultiTap("g",       4, QuadGAction)
RegisterMultiTap("d",       4, QuadDAction, 280, 200, LongPressDAction, D_LONG_PRESS_MS)
RegisterMultiTap("c",       4, QuadCAction)
RegisterMultiTap("s",       4, QuadSAction)
RegisterMultiTap("v",       4, QuadVAction)
RegisterMultiTap("i",       4, QuadIAction)
RegisterMultiTap("p",       4, QuadPAction)

TripleQAction() {
    Send("{Backspace 3}")
    SysUtils.SmartRun(APP_QuickOpenURL)
}

QuadZAction() {
    Send("{Backspace 4}")
    RunChromePWA(URL_ZLibrary)
}

TripleRAction() {
    Send("{Backspace 3}")
    RunChromePWA(URL_Reddit)
}

TripleYAction() {
    Send("{Backspace 3}")
    RunChromePWA(URL_YouTube)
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

PentaNAction() {
    Send("{Backspace 5}")
    SysUtils.SmartRun(APP_Notepad)
}

QuadMAction() {
    Send("{Backspace 4}")
    OpenNewMarkTextWindow()
}

QuadGAction() {
    Send("{Backspace 4}")
    RunChromePWA(URL_GithubTrending)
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

QuadCAction() {
    Send("{Backspace 4}")
    LaunchCodePacker()
}

QuadPAction() {
    Send("{Backspace 4}")
    LaunchAssetsGalleryMd()
}

QuadSAction() {
    Send("{Backspace 4}")
    SysUtils.SmartRun(APP_SecurityCenter)
}

QuadVAction() {
    Send("{Backspace 4}")
    OpenVoiceRecorder()
}

QuadIAction() {
    Send("{Backspace 4}")
    SysUtils.SmartRun(APP_FuckIDM)
}
````

---

### 41. `Z-Modules\Hotkeys\HkPrefixLayers.ahk`

* **文件名**：`HkPrefixLayers.ahk`
* **相对路径**：`Z-Modules\Hotkeys\HkPrefixLayers.ahk`
* **绝对路径**：`C:\Users\raymond\Desktop\Hotkey-R\Z-Modules\Hotkeys\HkPrefixLayers.ahk`
* **文件类型**：AutoHotkey 脚本 (`.ahk`)
* **代码行数**：182 行

````autohotkey
#Requires AutoHotkey v2.0
; ==============================================================================
; 文件: Z-Modules\Hotkeys\HkPrefixLayers.ahk
; 说明: 反引号 ( ` ) 复合导航映射层、反斜杠 ( \ ) 开发者指令层与脚本暂停/恢复/退出控制
; ==============================================================================

; --- 1. 反引号 ( ` ) 复合导航映射层 (PWA 已移交 JSON 动态管理) ---
` & q::SysUtils.SmartRun(APP_QuickOpenURL)
` & 1::OpenChromeNewWindow()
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
` & r::RunXournalPP()
` & b::LaunchCreateBlank()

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
\ & s::SysUtils.SmartRun(APP_StartupQuickAdd)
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

### 42. `Z-Modules\Hotkeys\HkState.ahk`

* **文件名**：`HkState.ahk`
* **相对路径**：`Z-Modules\Hotkeys\HkState.ahk`
* **绝对路径**：`C:\Users\raymond\Desktop\Hotkey-R\Z-Modules\Hotkeys\HkState.ahk`
* **文件类型**：AutoHotkey 脚本 (`.ahk`)
* **代码行数**：284 行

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
global g_F12TapCount   := 0
global g_EndTapCount   := 0
global g_EndIsTextMode := false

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

### 43. `Z-Modules\Hotkeys\HkWindowAndTile.ahk`

* **文件名**：`HkWindowAndTile.ahk`
* **相对路径**：`Z-Modules\Hotkeys\HkWindowAndTile.ahk`
* **绝对路径**：`C:\Users\raymond\Desktop\Hotkey-R\Z-Modules\Hotkeys\HkWindowAndTile.ahk`
* **文件类型**：AutoHotkey 脚本 (`.ahk`)
* **代码行数**：581 行

````autohotkey
#Requires AutoHotkey v2.0
; ==============================================================================
; 文件: Z-Modules\Hotkeys\HkWindowAndTile.ahk
; 说明: F2/Win 分屏平铺、Win/Alt+左键槽位切换、长按 Esc+左键关标签、方向键+左键组合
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

; --- 1.1 Win + H / S / C / G 打开桌面指定项目（$ 强制走键盘钩子，屏蔽系统原功能） ---
#HotIf !(A_IsSuspended || A_IsPaused || g_IsScriptPaused)
$#h::HandleWinDesktopShortcut("Hotkey-R", "h")
$#s::HandleWinDesktopShortcut("software-guide", "s")
$#c::HandleWinDesktopShortcut("career", "c")
$#g::HandleWinDesktopShortcut("graduation-project", "g")
#HotIf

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

### 44. `Z-Modules\WindowTileManager\WtmAutoTile.ahk`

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

### 45. `Z-Modules\WindowTileManager\WtmGeometry.ahk`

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

### 46. `Z-Modules\WindowTileManager\WtmPinManager.ahk`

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

### 47. `Z-Modules\WindowTileManager\WtmState.ahk`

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

### 48. `Z-Modules\WindowTileManager\WtmTileActions.ahk`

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

### 49. `Z-Modules\WindowTileManager\WtmWinUtil.ahk`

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
        "xournalpp.exe", true,
        "xournalpp-wrapper.exe", true,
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

### 50. `Z-Modules\browser\AzSearch.ahk`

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
