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