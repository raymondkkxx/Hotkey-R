# -*- coding: utf-8 -*-
"""
Independent Prompt Manager Service for Hotkey-R Project
Path: Z-Python/AI/prompt-manager/prompt_server.py
Port: 127.0.0.1:15059
"""

import os
import re
import sys
import json
import time
import shutil
import socket
import atexit
import subprocess
import threading
import urllib.request
from datetime import datetime
from pathlib import Path
from http.server import HTTPServer, BaseHTTPRequestHandler

import ctypes
from ctypes import wintypes

PORT = 15059
NOTIFICATION_PORT = 15057
DEFAULT_PANEL_WIDTH = 520
DEFAULT_PANEL_HEIGHT = 760
DEFAULT_TRANSPARENCY = 50      # 0% = pure white opaque, 1%~95% = dark black-gray translucent
INACTIVITY_TIMEOUT_MS = 10000  # Auto-hide after 10 seconds of inactivity

SCRIPT_DIR = Path(__file__).resolve().parent
PROJECT_DIR = next(
    (p for p in [SCRIPT_DIR, *SCRIPT_DIR.parents] if (p / "Hotkey-R.ahk").is_file() or (p / "Z-Config").is_dir()),
    SCRIPT_DIR.parent.parent.parent,
)
PROMPT_DIR = PROJECT_DIR / "Z-Resources" / "prompts"
CONFIG_FILE = PROMPT_DIR / "prompt_config.json"
SELECTED_PROMPT_FILE = PROMPT_DIR / "selected_prompt.json"
MUTEX_NAME = "Local\\Raymond_PromptManagerService_Mutex_15059"
AHK_PASTE_MSG_NAME = "RAYMOND_PROMPT_PASTE_TRIGGER"

DEFAULT_CATEGORIES = ["General", "Coding", "Writing", "Translate"]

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
kernel32.GetCurrentThreadId.argtypes = []
kernel32.GetCurrentThreadId.restype = wintypes.DWORD

user32.MonitorFromPoint.argtypes = [wintypes.POINT, wintypes.DWORD]
user32.MonitorFromPoint.restype = wintypes.HMONITOR
user32.GetMonitorInfoW.argtypes = [wintypes.HMONITOR, ctypes.POINTER(MONITORINFOEXW)]
user32.GetMonitorInfoW.restype = wintypes.BOOL
user32.GetCursorPos.argtypes = [ctypes.POINTER(wintypes.POINT)]
user32.GetCursorPos.restype = wintypes.BOOL
user32.GetAsyncKeyState.argtypes = [ctypes.c_int]
user32.GetAsyncKeyState.restype = ctypes.c_short
user32.SetWindowPos.argtypes = [wintypes.HWND, wintypes.HWND, ctypes.c_int, ctypes.c_int, ctypes.c_int, ctypes.c_int, wintypes.UINT]
user32.SetWindowPos.restype = wintypes.BOOL
user32.IsWindow.argtypes = [wintypes.HWND]
user32.IsWindow.restype = wintypes.BOOL
user32.IsIconic.argtypes = [wintypes.HWND]
user32.IsIconic.restype = wintypes.BOOL
user32.ShowWindow.argtypes = [wintypes.HWND, ctypes.c_int]
user32.ShowWindow.restype = wintypes.BOOL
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
user32.RegisterWindowMessageW.argtypes = [wintypes.LPCWSTR]
user32.RegisterWindowMessageW.restype = wintypes.UINT
user32.PostMessageW.argtypes = [wintypes.HWND, wintypes.UINT, wintypes.WPARAM, wintypes.LPARAM]
user32.PostMessageW.restype = wintypes.BOOL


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

WM_RAYMOND_PROMPT_PASTE = user32.RegisterWindowMessageW(AHK_PASTE_MSG_NAME)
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
    from PySide6.QtCore import Qt, QTimer, Signal, QSize, QRect
    from PySide6.QtWidgets import (
        QApplication, QWidget, QVBoxLayout, QHBoxLayout, QLabel,
        QPushButton, QListWidget, QListWidgetItem, QGraphicsDropShadowEffect,
        QMenu, QComboBox, QLineEdit, QPlainTextEdit, QAbstractItemView,
        QSystemTrayIcon, QSlider, QFrame, QFileDialog
    )
    from PySide6.QtGui import QIcon, QFont, QCursor, QColor, QPixmap, QPainter, QBrush
except ImportError:
    try:
        from PyQt6 import QtCore, QtGui, QtWidgets
        from PyQt6.QtCore import Qt, QTimer, pyqtSignal as Signal, QSize, QRect
        from PyQt6.QtWidgets import (
            QApplication, QWidget, QVBoxLayout, QHBoxLayout, QLabel,
            QPushButton, QListWidget, QListWidgetItem, QGraphicsDropShadowEffect,
            QMenu, QComboBox, QLineEdit, QPlainTextEdit, QAbstractItemView,
            QSystemTrayIcon, QSlider, QFrame, QFileDialog
        )
        from PyQt6.QtGui import QIcon, QFont, QCursor, QColor, QPixmap, QPainter, QBrush
    except ImportError:
        from PyQt5 import QtCore, QtGui, QtWidgets
        from PyQt5.QtCore import Qt, QTimer, pyqtSignal as Signal, QSize, QRect
        from PyQt5.QtWidgets import (
            QApplication, QWidget, QVBoxLayout, QHBoxLayout, QLabel,
            QPushButton, QListWidget, QListWidgetItem, QGraphicsDropShadowEffect,
            QMenu, QComboBox, QLineEdit, QPlainTextEdit, QAbstractItemView,
            QSystemTrayIcon, QSlider, QFrame, QFileDialog
        )
        from PyQt5.QtGui import QIcon, QFont, QCursor, QColor, QPixmap, QPainter, QBrush

if hasattr(Qt, "WindowType"):
    FLAG_POPUP = Qt.WindowType.FramelessWindowHint | Qt.WindowType.WindowStaysOnTopHint | Qt.WindowType.Tool
    WA_TRANSLUCENT = Qt.WidgetAttribute.WA_TranslucentBackground
    KEY_ESC = Qt.Key.Key_Escape
    KEY_RETURN = Qt.Key.Key_Return
    KEY_ENTER = Qt.Key.Key_Enter
    KEY_SPACE = Qt.Key.Key_Space
    KEY_UP = Qt.Key.Key_Up
    KEY_DOWN = Qt.Key.Key_Down
    KEY_LEFT = Qt.Key.Key_Left
    KEY_RIGHT = Qt.Key.Key_Right
    KEY_BACKSPACE = Qt.Key.Key_Backspace
    KEY_DELETE = Qt.Key.Key_Delete
    KEY_TAB = Qt.Key.Key_Tab
    KEY_P = Qt.Key.Key_P
    KEY_S = Qt.Key.Key_S
    KEY_F = Qt.Key.Key_F
    KEY_N = Qt.Key.Key_N
    MOD_CTRL = Qt.KeyboardModifier.ControlModifier
    MOD_ALT = Qt.KeyboardModifier.AltModifier
    MOD_META = Qt.KeyboardModifier.MetaModifier
    CONTEXT_CUSTOM = Qt.ContextMenuPolicy.CustomContextMenu
    SCROLL_PER_PIXEL = QAbstractItemView.ScrollMode.ScrollPerPixel
    CURSOR_POINTER = Qt.CursorShape.PointingHandCursor
    CURSOR_SIZEALL = Qt.CursorShape.SizeAllCursor
    CURSOR_HOR = Qt.CursorShape.SizeHorCursor
    CURSOR_VER = Qt.CursorShape.SizeVerCursor
    CURSOR_FDIAG = Qt.CursorShape.SizeFDiagCursor
    CURSOR_BDIAG = Qt.CursorShape.SizeBDIAGCursor if hasattr(Qt.CursorShape, "SizeBDIAGCursor") else Qt.CursorShape.SizeBDiagCursor
    MOUSE_LEFT = Qt.MouseButton.LeftButton
    TRAY_TRIGGER = QSystemTrayIcon.ActivationReason.Trigger
    ORIENT_HORIZONTAL = Qt.Orientation.Horizontal
    USER_ROLE = Qt.ItemDataRole.UserRole
    NO_FOCUS = Qt.FocusPolicy.NoFocus
else:
    FLAG_POPUP = Qt.FramelessWindowHint | Qt.WindowStaysOnTopHint | Qt.Tool
    WA_TRANSLUCENT = Qt.WA_TranslucentBackground
    KEY_ESC = Qt.Key_Escape
    KEY_RETURN = Qt.Key_Return
    KEY_ENTER = Qt.Key_Enter
    KEY_SPACE = Qt.Key_Space
    KEY_UP = Qt.Key_Up
    KEY_DOWN = Qt.Key_Down
    KEY_LEFT = Qt.Key_Left
    KEY_RIGHT = Qt.Key_Right
    KEY_BACKSPACE = Qt.Key_Backspace
    KEY_DELETE = Qt.Key_Delete
    KEY_TAB = Qt.Key_Tab
    KEY_P = Qt.Key_P
    KEY_S = Qt.Key_S
    KEY_F = Qt.Key_F
    KEY_N = Qt.Key_N
    MOD_CTRL = Qt.ControlModifier
    MOD_ALT = Qt.AltModifier
    MOD_META = Qt.MetaModifier
    CONTEXT_CUSTOM = Qt.CustomContextMenu
    SCROLL_PER_PIXEL = QAbstractItemView.ScrollPerPixel
    CURSOR_POINTER = Qt.PointingHandCursor
    CURSOR_SIZEALL = Qt.SizeAllCursor
    CURSOR_HOR = Qt.SizeHorCursor
    CURSOR_VER = Qt.SizeVerCursor
    CURSOR_FDIAG = Qt.SizeFDiagCursor
    CURSOR_BDIAG = Qt.SizeBDiagCursor
    MOUSE_LEFT = Qt.LeftButton
    TRAY_TRIGGER = QSystemTrayIcon.Trigger
    ORIENT_HORIZONTAL = Qt.Horizontal
    USER_ROLE = Qt.UserRole
    NO_FOCUS = Qt.NoFocus

# Unified Font: Microsoft YaHei UI
FONT_STYLE_BASE = 'font-family: "Microsoft YaHei UI", "Microsoft YaHei", sans-serif;'

# Unified Accent Palette: Blood Orange, Pink, and Gray (3-Tier Hierarchy)
BLOOD_ORANGE = "#FF4500"
BLOOD_ORANGE_BRIGHT = "#FF6333"
BLOOD_ORANGE_SUB = "#FF7A4D"
BLOOD_ORANGE_DEEP = "#D83B01"
PINK_BRIGHT = "#FF6B9D"
PINK_LIGHT = "#FF85B3"
PINK_DEEP = "#E11D48"
GRAY_DARK_UI = "#A8B0BD"
GRAY_DARK_SUB = "#9CA3AF"
GRAY_LIGHT_UI = "#64748B"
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
    f.setFamilies(["Microsoft YaHei UI", "Microsoft YaHei"])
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


def load_config() -> dict:
    default_cfg = {
        "transparency": DEFAULT_TRANSPARENCY,
        "pinned": [],
        "panel_width": DEFAULT_PANEL_WIDTH,
        "panel_height": DEFAULT_PANEL_HEIGHT,
    }
    if CONFIG_FILE.exists():
        try:
            data = json.loads(CONFIG_FILE.read_text(encoding="utf-8"))
            if isinstance(data, dict):
                default_cfg["transparency"] = clamp_transparency(data.get("transparency", DEFAULT_TRANSPARENCY))
                pinned = data.get("pinned", [])
                if isinstance(pinned, list):
                    default_cfg["pinned"] = [str(p).replace("\\", "/") for p in pinned if p]
                w = int(data.get("panel_width", DEFAULT_PANEL_WIDTH))
                h = int(data.get("panel_height", DEFAULT_PANEL_HEIGHT))
                default_cfg["panel_width"] = max(380, min(1200, w))
                default_cfg["panel_height"] = max(320, min(1200, h))
        except Exception:
            pass
    return default_cfg


def save_config(cfg: dict):
    try:
        clean = {
            "transparency": clamp_transparency(cfg.get("transparency", DEFAULT_TRANSPARENCY)),
            "pinned": sorted(list(set(str(p).replace("\\", "/") for p in cfg.get("pinned", []) if p))),
            "panel_width": max(380, min(1200, int(cfg.get("panel_width", DEFAULT_PANEL_WIDTH)))),
            "panel_height": max(320, min(1200, int(cfg.get("panel_height", DEFAULT_PANEL_HEIGHT)))),
        }
        CONFIG_FILE.write_text(json.dumps(clean, indent=2, ensure_ascii=False), encoding="utf-8")
    except Exception:
        pass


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
        req = urllib.request.Request(
            url, data=payload,
            headers={"Content-Type": "application/json; charset=utf-8"},
            method="POST"
        )
        try:
            with urllib.request.urlopen(req, timeout=0.35) as resp:
                if resp.status == 200:
                    return
        except Exception:
            pass

        if ensure_server:
            notif_script = PROJECT_DIR / "Z-Modules" / "notification_server.py"
            if notif_script.exists():
                pyw = sys.executable
                if pyw.lower().endswith("python.exe"):
                    cand = Path(pyw).with_name("pythonw.exe")
                    if cand.exists():
                        pyw = str(cand)
                creation_flags = getattr(subprocess, "CREATE_NO_WINDOW", 0x08000000)
                try:
                    subprocess.Popen([pyw, str(notif_script)], cwd=str(notif_script.parent), creationflags=creation_flags)
                    time.sleep(0.45)
                    req2 = urllib.request.Request(
                        url, data=payload,
                        headers={"Content-Type": "application/json; charset=utf-8"},
                        method="POST"
                    )
                    with urllib.request.urlopen(req2, timeout=0.5):
                        pass
                except Exception:
                    pass

    threading.Thread(target=_worker, daemon=True).start()


def resolve_tray_icon() -> QIcon:
    candidates = [
        PROJECT_DIR / "Z-Resources" / "photo" / "prompt.png",
        PROJECT_DIR / "photo" / "prompt.png",
        PROMPT_DIR / "prompt.png",
        PROJECT_DIR / "Z-Resources" / "photo" / "gemini_prompt.png",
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
    painter.drawRoundedRect(2, 3, 28, 26, 6, 6)
    painter.setBrush(QBrush(QColor(PALETTE_ROSE)))
    painter.drawRoundedRect(6, 8, 12, 4, 2, 2)
    painter.setBrush(QBrush(QColor(PALETTE_ORANGE)))
    painter.drawRoundedRect(6, 14, 20, 4, 2, 2)
    painter.setBrush(QBrush(QColor("#FFFFFF")))
    painter.drawRoundedRect(6, 20, 16, 4, 2, 2)
    painter.end()
    return QIcon(pm)


# ------------------------------------------------------------------------------
# 4. File-System Markdown Prompt Scanner & Helpers
# ------------------------------------------------------------------------------
def sanitize_filename(name: str) -> str:
    cleaned = re.sub(r'[\\/:*?"<>|\r\n\t]+', "_", name).strip(" .")
    return cleaned if cleaned else f"Prompt_{datetime.now().strftime('%Y%m%d_%H%M%S')}"


def ensure_default_structure():
    has_any_dir = any(
        d.is_dir() and not d.name.startswith((".", "_")) and d.name != "__pycache__"
        for d in PROMPT_DIR.iterdir()
    )
    if not has_any_dir:
        for cat in DEFAULT_CATEGORIES:
            (PROMPT_DIR / cat).mkdir(parents=True, exist_ok=True)


def scan_prompts_and_categories(pinned_set: set):
    """
    Scan prompt/ subdirectories as categories and *.md files as prompts.
    Returns (categories: list[str], prompts: list[dict], fs_signature: tuple)
    """
    ensure_default_structure()

    cat_names = []
    prompts = []
    sig_entries = []

    for entry in sorted(PROMPT_DIR.iterdir(), key=lambda p: p.name.lower()):
        if entry.name.startswith((".", "_")) or entry.name == "__pycache__":
            continue

        if entry.is_dir():
            cat_name = entry.name
            cat_names.append(cat_name)
            sig_entries.append(("D", cat_name, 0, 0))

            for md_file in entry.rglob("*.md"):
                if any(part.startswith((".", "_")) for part in md_file.relative_to(entry).parts):
                    continue
                stat = md_file.stat()
                rel_id = md_file.relative_to(PROMPT_DIR).as_posix()
                sig_entries.append(("F", rel_id, stat.st_mtime_ns, stat.st_size))

                try:
                    raw_text = md_file.read_text(encoding="utf-8")
                except Exception:
                    try:
                        raw_text = md_file.read_text(encoding="gbk", errors="ignore")
                    except Exception:
                        raw_text = ""

                preview = " ".join(line.strip() for line in raw_text.splitlines() if line.strip())
                if not preview:
                    preview = "(Empty Markdown Prompt)"

                prompts.append({
                    "id": rel_id,
                    "title": md_file.stem,
                    "category": cat_name,
                    "file_path": md_file,
                    "content": raw_text,
                    "preview": preview,
                    "mtime": stat.st_mtime,
                    "mtime_str": datetime.fromtimestamp(stat.st_mtime).strftime("%m-%d %H:%M"),
                    "is_pinned": (rel_id in pinned_set),
                })

        elif entry.is_file() and entry.suffix.lower() == ".md":
            # Support root-level .md files placed directly inside prompt/
            if "General" not in cat_names:
                cat_names.insert(0, "General")
            stat = entry.stat()
            rel_id = entry.relative_to(PROMPT_DIR).as_posix()
            sig_entries.append(("F", rel_id, stat.st_mtime_ns, stat.st_size))

            try:
                raw_text = entry.read_text(encoding="utf-8")
            except Exception:
                raw_text = ""

            preview = " ".join(line.strip() for line in raw_text.splitlines() if line.strip()) or "(Empty Markdown Prompt)"
            prompts.append({
                "id": rel_id,
                "title": entry.stem,
                "category": "General",
                "file_path": entry,
                "content": raw_text,
                "preview": preview,
                "mtime": stat.st_mtime,
                "mtime_str": datetime.fromtimestamp(stat.st_mtime).strftime("%m-%d %H:%M"),
                "is_pinned": (rel_id in pinned_set),
            })

    # Sort: Pinned first -> Most Recently Modified (mtime desc) -> Title asc
    prompts.sort(key=lambda it: (0 if it["is_pinned"] else 1, -it["mtime"], it["title"].lower()))
    return cat_names, prompts, tuple(sig_entries)


def set_windows_clipboard_text(text: str) -> bool:
    try:
        cb = QApplication.clipboard()
        if cb is not None:
            cb.setText(text)
            return True
    except Exception:
        pass
    return False


# ------------------------------------------------------------------------------
# 5. Prompt List Row Widget (Matches WindowRowWidget Aesthetics)
# ------------------------------------------------------------------------------
class PromptRowWidget(QWidget):
    confirm_clicked = Signal(str)
    pin_clicked = Signal(str)
    edit_clicked = Signal(str)

    def __init__(self, index: int, info: dict, transparency: int = DEFAULT_TRANSPARENCY, parent=None):
        super().__init__(parent)
        self.index = index
        self.prompt_id = info["id"]
        self.info = info
        self.is_selected = False
        self.is_pinned = info["is_pinned"]
        self.transparency = clamp_transparency(transparency)

        self.setObjectName("promptRow")
        self.setFixedHeight(42)
        self.setMouseTracking(True)
        self.setAttribute(Qt.WidgetAttribute.WA_StyledBackground if hasattr(Qt, "WidgetAttribute") else Qt.WA_StyledBackground, True)

        layout = QHBoxLayout(self)
        layout.setContentsMargins(7, 3, 5, 3)
        layout.setSpacing(6)

        # Sequential Index (01, 02, ...)
        self.index_lbl = QLabel(f"{self.index:02d}", self)
        self.index_lbl.setFixedWidth(22)
        self.index_lbl.setFont(make_ui_font(8.5, bold=True))
        self.index_lbl.setAlignment(Qt.AlignmentFlag.AlignCenter if hasattr(Qt, "AlignmentFlag") else Qt.AlignCenter)
        layout.addWidget(self.index_lbl)

        # Two-line Text Info (Title + Content Preview)
        text_box = QVBoxLayout()
        text_box.setContentsMargins(0, 0, 0, 0)
        text_box.setSpacing(1)

        title_row = QHBoxLayout()
        title_row.setContentsMargins(0, 0, 0, 0)
        title_row.setSpacing(5)

        self.title_lbl = QLabel(info["title"], self)
        self.title_lbl.setFont(make_ui_font(8.8, bold=True))
        tooltip_preview = info["content"][:600] + ("..." if len(info["content"]) > 600 else "")
        self.setToolTip(f"[{info['category']}] {info['title']} ({info['mtime_str']})\n\n{tooltip_preview}")

        title_row.addWidget(self.title_lbl, 1)

        self.preview_lbl = QLabel(info["preview"], self)
        self.preview_lbl.setFont(make_ui_font(7.6, bold=False))

        text_box.addLayout(title_row)
        text_box.addWidget(self.preview_lbl)
        layout.addLayout(text_box, 1)

        # Category Pill Badge
        self.cat_lbl = QLabel(info["category"], self)
        self.cat_lbl.setFont(make_ui_font(7.3, bold=True))
        self.cat_lbl.setAlignment(Qt.AlignmentFlag.AlignCenter if hasattr(Qt, "AlignmentFlag") else Qt.AlignCenter)
        layout.addWidget(self.cat_lbl)

        # Pin Toggle Button
        self.pin_btn = QPushButton("PIN" if self.is_pinned else "\u25cb", self)
        self.pin_btn.setFixedSize(32, 24)
        self.pin_btn.setFocusPolicy(NO_FOCUS)
        self.pin_btn.setCursor(CURSOR_POINTER)
        self.pin_btn.setToolTip("Unpin Prompt" if self.is_pinned else "Pin Prompt to Top")
        self.pin_btn.setFont(make_ui_font(7.3 if self.is_pinned else 9.5, bold=True))
        self.pin_btn.clicked.connect(lambda: self.pin_clicked.emit(self.prompt_id))
        layout.addWidget(self.pin_btn)

        # Edit Button
        self.edit_btn = QPushButton("\u270e", self)
        self.edit_btn.setFixedSize(26, 26)
        self.edit_btn.setFocusPolicy(NO_FOCUS)
        self.edit_btn.setCursor(CURSOR_POINTER)
        self.edit_btn.setToolTip("Edit Prompt")
        self.edit_btn.setFont(make_ui_font(10.5, bold=True))
        self.edit_btn.clicked.connect(lambda: self.edit_clicked.emit(self.prompt_id))
        layout.addWidget(self.edit_btn)

        # Instant Confirm / Paste Button
        self.paste_btn = QPushButton("\u21b5", self)
        self.paste_btn.setFixedSize(28, 26)
        self.paste_btn.setFocusPolicy(NO_FOCUS)
        self.paste_btn.setCursor(CURSOR_POINTER)
        self.paste_btn.setToolTip("Insert / Copy Prompt (Space / Enter)")
        self.paste_btn.setFont(make_ui_font(11.5, bold=True))
        self.paste_btn.clicked.connect(lambda: self.confirm_clicked.emit(self.prompt_id))
        layout.addWidget(self.paste_btn)

        self.update_style(False, self.transparency)

    def update_style(self, selected: bool, transparency: int = None):
        self.is_selected = selected
        if transparency is not None:
            self.transparency = clamp_transparency(transparency)

        is_dark = (self.transparency > 0)

        if not is_dark:
            # 0% Transparency -> Light Mode (Blood Orange / Pink / Gray)
            if selected:
                bg = "rgba(225, 29, 72, 20)"
                hover_bg = "rgba(225, 29, 72, 32)"
                idx_col = PINK_DEEP
                title_col = PINK_DEEP
                prev_col = GRAY_LIGHT_UI
            elif self.is_pinned:
                bg = "rgba(255, 69, 0, 14)"
                hover_bg = "rgba(255, 69, 0, 26)"
                idx_col = BLOOD_ORANGE
                title_col = BLOOD_ORANGE_DEEP
                prev_col = GRAY_LIGHT_UI
            else:
                bg = "transparent"
                hover_bg = "rgba(255, 69, 0, 12)"
                idx_col = GRAY_LIGHT_UI
                title_col = BLOOD_ORANGE_DEEP
                prev_col = GRAY_LIGHT_UI

            cat_bg = "rgba(225, 29, 72, 16)" if selected else "rgba(225, 29, 72, 12)"
            cat_fg = PINK_DEEP
            pin_bg = "rgba(255, 69, 0, 24)" if self.is_pinned else "transparent"
            pin_fg = BLOOD_ORANGE_DEEP if self.is_pinned else GRAY_LIGHT_UI
            btn_fg = GRAY_LIGHT_UI
            edit_hv_bg = "rgba(255, 69, 0, 20)"
            edit_hv_fg = BLOOD_ORANGE
            paste_hv_bg = "rgba(225, 29, 72, 22)"
            paste_hv_fg = PINK_DEEP
        else:
            # >0% Transparency -> Dark Translucent Glass (Blood Orange / Pink / Gray)
            if selected:
                bg = "rgba(255, 107, 157, 34)"
                hover_bg = "rgba(255, 107, 157, 50)"
                idx_col = PINK_BRIGHT
                title_col = PINK_LIGHT
                prev_col = GRAY_DARK_UI
            elif self.is_pinned:
                bg = "rgba(255, 69, 0, 22)"
                hover_bg = "rgba(255, 69, 0, 36)"
                idx_col = BLOOD_ORANGE_BRIGHT
                title_col = BLOOD_ORANGE_BRIGHT
                prev_col = GRAY_DARK_SUB
            else:
                bg = "transparent"
                hover_bg = "rgba(255, 69, 0, 20)"
                idx_col = GRAY_DARK_SUB
                title_col = BLOOD_ORANGE_BRIGHT
                prev_col = GRAY_DARK_SUB

            cat_bg = "rgba(255, 107, 157, 28)" if selected else "rgba(255, 107, 157, 20)"
            cat_fg = PINK_BRIGHT
            pin_bg = "rgba(255, 69, 0, 32)" if self.is_pinned else "transparent"
            pin_fg = BLOOD_ORANGE_BRIGHT if self.is_pinned else GRAY_DARK_SUB
            btn_fg = GRAY_DARK_SUB
            edit_hv_bg = "rgba(255, 69, 0, 30)"
            edit_hv_fg = BLOOD_ORANGE_BRIGHT
            paste_hv_bg = "rgba(255, 107, 157, 36)"
            paste_hv_fg = PINK_BRIGHT

        self.setStyleSheet(f"""
            QWidget#promptRow {{
                background-color: {bg};
                border: none;
                border-radius: 7px;
            }}
            QWidget#promptRow:hover {{
                background-color: {hover_bg};
                border: none;
            }}
        """)
        self.index_lbl.setStyleSheet(f"{FONT_STYLE_BASE} color: {idx_col}; background: transparent; border: none;")
        self.title_lbl.setStyleSheet(f"{FONT_STYLE_BASE} color: {title_col}; background: transparent; border: none;")
        self.preview_lbl.setStyleSheet(f"{FONT_STYLE_BASE} color: {prev_col}; background: transparent; border: none;")
        self.cat_lbl.setStyleSheet(
            f"{FONT_STYLE_BASE} color: {cat_fg}; background-color: {cat_bg}; "
            f"border-radius: 5px; padding: 2px 6px;"
        )
        self.pin_btn.setStyleSheet(f"""
            QPushButton {{
                {FONT_STYLE_BASE}
                background-color: {pin_bg};
                color: {pin_fg};
                border: none;
                border-radius: 5px;
            }}
            QPushButton:hover {{
                background-color: rgba(251, 146, 60, 44);
                color: {PALETTE_ORANGE_LIGHT if is_dark else PALETTE_ORANGE};
            }}
        """)
        self.edit_btn.setStyleSheet(f"""
            QPushButton {{
                {FONT_STYLE_BASE}
                background-color: transparent;
                color: {btn_fg};
                border: none;
                border-radius: 6px;
            }}
            QPushButton:hover {{
                background-color: {edit_hv_bg};
                color: {edit_hv_fg};
            }}
        """)
        self.paste_btn.setStyleSheet(f"""
            QPushButton {{
                {FONT_STYLE_BASE}
                background-color: transparent;
                color: {btn_fg};
                border: none;
                border-radius: 6px;
            }}
            QPushButton:hover {{
                background-color: {paste_hv_bg};
                color: {paste_hv_fg};
            }}
        """)


class PanelBridge(QtCore.QObject):
    show_signal = Signal(int, int, int)
    show_control_signal = Signal()
    reload_signal = Signal()


g_bridge = PanelBridge()


# ------------------------------------------------------------------------------
# 6. Main Prompt Manager Floating Popup
# ------------------------------------------------------------------------------
class PromptManagerPopup(QWidget):
    RESIZE_MARGIN = 12

    def __init__(self):
        super().__init__()
        self.setWindowTitle("prompt_server - Prompt Manager")
        self.setWindowFlags(FLAG_POPUP)
        self.setAttribute(WA_TRANSLUCENT)
        self.setMouseTracking(True)

        self.anchor_x = 0
        self.anchor_y = 0
        self.target_hwnd = 0

        self.cfg = load_config()
        self.transparency = self.cfg["transparency"]
        self.pinned_set = set(self.cfg["pinned"])

        self.categories = []
        self.all_prompts = []
        self.fs_signature = ()
        self.current_category = "All"
        self.selected_prompt_id = ""
        self.editing_prompt_id = ""

        self.is_setting_open = False
        self.is_editor_open = False
        self.is_context_menu_open = False
        self.is_dialog_open = False
        self.has_initialized_size = False
        self._prev_mouse_down = False

        # Drag & Edge-Resize state
        self._is_dragging = False
        self._drag_offset = None
        self._resize_edges = ""
        self._resize_start_global = None
        self._resize_start_geom = None

        self.save_config_timer = QTimer(self)
        self.save_config_timer.setSingleShot(True)
        self.save_config_timer.timeout.connect(self._flush_config)

        # Inactivity auto-hide timer (10s)
        self.inactivity_timer = QTimer(self)
        self.inactivity_timer.setSingleShot(True)
        self.inactivity_timer.setInterval(INACTIVITY_TIMEOUT_MS)
        self.inactivity_timer.timeout.connect(self._on_inactivity_timeout)

        # Outside-click immediate dismissal watcher
        self.outside_click_timer = QTimer(self)
        self.outside_click_timer.setInterval(30)
        self.outside_click_timer.timeout.connect(self._check_outside_click)

        # Real-time directory watcher (detects new folders / dropped .md files)
        self.fs_watch_timer = QTimer(self)
        self.fs_watch_timer.setInterval(1200)
        self.fs_watch_timer.timeout.connect(self._check_fs_changes)

        self.init_ui()
        self.reload_prompts_from_disk(force=True)
        self.apply_transparency_theme(self.transparency, save=False)
        QApplication.instance().installEventFilter(self)

    def _flush_config(self):
        self.cfg["transparency"] = self.transparency
        self.cfg["pinned"] = list(self.pinned_set)
        self.cfg["panel_width"] = self.width()
        self.cfg["panel_height"] = self.height()
        save_config(self.cfg)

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

        # --- Draggable Header Bar (Count + Category Selector + setting) ---
        self.header_bar = QWidget(self.card)
        self.header_bar.setMouseTracking(True)
        self.header_bar.setCursor(CURSOR_SIZEALL)
        header = QHBoxLayout(self.header_bar)
        header.setContentsMargins(2, 0, 2, 0)
        header.setSpacing(6)

        self.count_lbl = QLabel("0 md", self.header_bar)
        self.count_lbl.setFont(make_ui_font(8.5, bold=True))

        self.cat_hint_lbl = QLabel("\u2190/\u2192", self.header_bar)
        self.cat_hint_lbl.setFont(make_ui_font(7.8, bold=False))
        self.cat_hint_lbl.setToolTip("Left / Right Arrow to Switch Category")

        self.category_combo = QComboBox(self.header_bar)
        self.category_combo.setFont(make_ui_font(8, bold=False))
        self.category_combo.setFocusPolicy(NO_FOCUS)
        self.category_combo.setCursor(CURSOR_POINTER)
        self.category_combo.currentIndexChanged.connect(self.on_category_changed)
        self._hook_combo_popup_activity(self.category_combo)

        self.setting_btn = QPushButton("setting", self.header_bar)
        self.setting_btn.setFocusPolicy(NO_FOCUS)
        self.setting_btn.setCursor(CURSOR_POINTER)
        self.setting_btn.setToolTip("Setting (\u900f\u660e\u5ea6\u8c03\u8282)")
        self.setting_btn.setFont(make_ui_font(8, bold=True))
        self.setting_btn.clicked.connect(self.toggle_setting_panel)

        header.addWidget(self.count_lbl)
        header.addStretch(1)
        header.addWidget(self.cat_hint_lbl)
        header.addWidget(self.category_combo)
        header.addWidget(self.setting_btn)
        card_layout.addWidget(self.header_bar)

        # --- Collapsible Setting Panel (0% White / >0% Clear Black-Gray Glass) ---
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

        # --- Borderless Clean Search Box (Auto-activated on non-arrow typing) ---
        self.search_input = QLineEdit(self.card)
        self.search_input.setFont(make_ui_font(9, bold=False))
        self.search_input.setPlaceholderText("")
        self.search_input.setClearButtonEnabled(True)
        self.search_input.textChanged.connect(self.render_list)
        card_layout.addWidget(self.search_input)

        # --- Inline Markdown Prompt Editor Panel ---
        self.editor_panel = QFrame(self.card)
        self.editor_panel.setObjectName("editorPanel")
        self.editor_panel.setVisible(False)
        ed_layout = QVBoxLayout(self.editor_panel)
        ed_layout.setContentsMargins(10, 8, 10, 8)
        ed_layout.setSpacing(6)

        ed_top = QHBoxLayout()
        ed_top.setSpacing(6)

        self.ed_title_input = QLineEdit(self.editor_panel)
        self.ed_title_input.setFont(make_ui_font(8.8, bold=True))
        self.ed_title_input.setPlaceholderText("Prompt title (.md filename)")

        self.ed_cat_combo = QComboBox(self.editor_panel)
        self.ed_cat_combo.setEditable(True)
        self.ed_cat_combo.setFont(make_ui_font(8.2, bold=False))
        self.ed_cat_combo.setMinimumWidth(125)
        self._hook_combo_popup_activity(self.ed_cat_combo)

        ed_top.addWidget(self.ed_title_input, 1)
        ed_top.addWidget(self.ed_cat_combo)
        ed_layout.addLayout(ed_top)

        self.ed_content_edit = QPlainTextEdit(self.editor_panel)
        self.ed_content_edit.setFont(make_ui_font(8.8, bold=False))
        self.ed_content_edit.setPlaceholderText("Write Markdown prompt content here...")
        self.ed_content_edit.setFixedHeight(140)
        ed_layout.addWidget(self.ed_content_edit)

        ed_btns = QHBoxLayout()
        ed_btns.setSpacing(6)
        self.ed_cancel_btn = QPushButton("Cancel", self.editor_panel)
        self.ed_cancel_btn.setCursor(CURSOR_POINTER)
        self.ed_cancel_btn.setFont(make_ui_font(8, bold=True))
        self.ed_cancel_btn.clicked.connect(self.close_inline_editor)

        self.ed_save_btn = QPushButton("Save .md", self.editor_panel)
        self.ed_save_btn.setCursor(CURSOR_POINTER)
        self.ed_save_btn.setFont(make_ui_font(8, bold=True))
        self.ed_save_btn.clicked.connect(self.save_inline_editor)

        ed_btns.addStretch(1)
        ed_btns.addWidget(self.ed_cancel_btn)
        ed_btns.addWidget(self.ed_save_btn)
        ed_layout.addLayout(ed_btns)

        card_layout.addWidget(self.editor_panel)

        # --- Transparent Prompt List ---
        self.list_widget = QListWidget(self.card)
        self.list_widget.setMouseTracking(True)
        if self.list_widget.viewport() is not None:
            self.list_widget.viewport().setMouseTracking(True)
        self.list_widget.setVerticalScrollMode(SCROLL_PER_PIXEL)
        self.list_widget.setHorizontalScrollBarPolicy(
            Qt.ScrollBarPolicy.ScrollBarAlwaysOff if hasattr(Qt, "ScrollBarPolicy") else Qt.ScrollBarAlwaysOff
        )
        self.list_widget.setSpacing(2)
        self.list_widget.setContextMenuPolicy(CONTEXT_CUSTOM)
        self.list_widget.currentRowChanged.connect(self.on_row_selected)
        self.list_widget.itemClicked.connect(self.on_item_clicked)
        self.list_widget.itemDoubleClicked.connect(self.on_item_double_clicked)
        self.list_widget.customContextMenuRequested.connect(self.on_context_menu)
        card_layout.addWidget(self.list_widget, 1)

        # --- Footer Action Bar ---
        footer = QHBoxLayout()
        footer.setSpacing(6)

        self.import_btn = QPushButton("+ Import .md", self.card)
        self.import_btn.setFocusPolicy(NO_FOCUS)
        self.import_btn.setCursor(CURSOR_POINTER)
        self.import_btn.setToolTip("Import Markdown files from File Explorer (Default: Desktop)")
        self.import_btn.setFont(make_ui_font(8, bold=True))
        self.import_btn.clicked.connect(self.import_markdown_from_explorer)

        self.new_btn = QPushButton("+ New", self.card)
        self.new_btn.setFocusPolicy(NO_FOCUS)
        self.new_btn.setCursor(CURSOR_POINTER)
        self.new_btn.setToolTip("Create a new Markdown prompt")
        self.new_btn.setFont(make_ui_font(8, bold=True))
        self.new_btn.clicked.connect(self.open_new_prompt_editor)

        self.open_dir_btn = QPushButton("Folder", self.card)
        self.open_dir_btn.setFocusPolicy(NO_FOCUS)
        self.open_dir_btn.setCursor(CURSOR_POINTER)
        self.open_dir_btn.setToolTip("Open prompt/ directory in Explorer")
        self.open_dir_btn.setFont(make_ui_font(8, bold=True))
        self.open_dir_btn.clicked.connect(self.open_prompt_folder)

        self.confirm_btn = QPushButton("Paste (Enter)", self.card)
        self.confirm_btn.setFocusPolicy(NO_FOCUS)
        self.confirm_btn.setCursor(CURSOR_POINTER)
        self.confirm_btn.setToolTip("Confirm and paste selected prompt (Space / Enter)")
        self.confirm_btn.setFont(make_ui_font(8, bold=True))
        self.confirm_btn.clicked.connect(self.confirm_selected_prompt)

        footer.addWidget(self.import_btn)
        footer.addWidget(self.new_btn)
        footer.addWidget(self.open_dir_btn)
        footer.addStretch(1)
        footer.addWidget(self.confirm_btn)
        card_layout.addLayout(footer)

        outer.addWidget(self.card)

        self.setMinimumSize(380, 320)
        self.resize(self.cfg["panel_width"], self.cfg["panel_height"])

    # --- Dropdown Popup Activity & Inactivity Management ---
    def _hook_combo_popup_activity(self, combo: QComboBox):
        orig_show = combo.showPopup
        orig_hide = combo.hidePopup

        def _wrapped_show():
            self.inactivity_timer.stop()
            orig_show()

        def _wrapped_hide():
            orig_hide()
            self.reset_inactivity_timer()

        combo.showPopup = _wrapped_show
        combo.hidePopup = _wrapped_hide

    def _is_dropdown_open(self) -> bool:
        try:
            if self.category_combo.view() and self.category_combo.view().isVisible():
                return True
            if self.ed_cat_combo.view() and self.ed_cat_combo.view().isVisible():
                return True
        except Exception:
            pass
        return False

    def reset_inactivity_timer(self):
        if (
            self.isVisible()
            and not self.is_editor_open
            and not self.is_dialog_open
            and not self.is_context_menu_open
            and not self._is_dropdown_open()
        ):
            self.inactivity_timer.start(INACTIVITY_TIMEOUT_MS)
        else:
            self.inactivity_timer.stop()

    def _on_inactivity_timeout(self):
        if not self.isVisible():
            return
        if (
            self.is_context_menu_open
            or self.is_editor_open
            or self.is_dialog_open
            or self._is_dropdown_open()
            or self._is_dragging
            or self._resize_edges
        ):
            self.reset_inactivity_timer()
            return
        self.hide()

    def _check_outside_click(self):
        if (
            not self.isVisible()
            or self.is_context_menu_open
            or self.is_dialog_open
            or self._is_dropdown_open()
        ):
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
        self.fs_watch_timer.stop()
        self._prev_mouse_down = False
        super().hideEvent(event)

    # --- Directory & Markdown Scanning ---
    def _check_fs_changes(self):
        if not self.isVisible() or self.is_dialog_open:
            return
        self.reload_prompts_from_disk(force=False)

    def reload_prompts_from_disk(self, force: bool = False):
        cats, items, sig = scan_prompts_and_categories(self.pinned_set)
        if not force and sig == self.fs_signature:
            return

        self.fs_signature = sig
        self.categories = cats
        self.all_prompts = items

        # Prune stale pinned IDs that no longer exist on disk
        valid_ids = {it["id"] for it in items}
        stale = self.pinned_set - valid_ids
        if stale:
            self.pinned_set -= stale
            self.save_config_timer.start(200)

        # Update Category ComboBox
        prev_cat = self.current_category
        self.category_combo.blockSignals(True)
        self.category_combo.clear()
        self.category_combo.addItem("Category: All", "All")
        for c in cats:
            cnt = sum(1 for it in items if it["category"] == c)
            self.category_combo.addItem(f"{c} ({cnt})", c)

        idx = self.category_combo.findData(prev_cat)
        if idx >= 0:
            self.category_combo.setCurrentIndex(idx)
            self.current_category = prev_cat
        else:
            self.category_combo.setCurrentIndex(0)
            self.current_category = "All"
        self.category_combo.blockSignals(False)

        self.render_list()

    def on_category_changed(self):
        self.reset_inactivity_timer()
        data = self.category_combo.currentData()
        self.current_category = str(data) if data else "All"
        self.render_list()
        if not self.is_editor_open:
            self.list_widget.setFocus()

    def switch_category_by_step(self, step: int):
        total = self.category_combo.count()
        if total <= 1:
            return
        cur = self.category_combo.currentIndex()
        nxt = (cur + step) % total
        self.category_combo.setCurrentIndex(nxt)

    # --- Rendering List ---
    def render_list(self):
        self.reset_inactivity_timer()
        prev_id = self.selected_prompt_id

        kw = self.search_input.text().strip().lower()
        filtered = []
        for it in self.all_prompts:
            if self.current_category != "All" and it["category"] != self.current_category:
                continue
            if kw:
                if (
                    kw not in it["title"].lower()
                    and kw not in it["category"].lower()
                    and kw not in it["content"].lower()
                ):
                    continue
            filtered.append(it)

        self.list_widget.clear()
        target_row = 0

        for idx, info in enumerate(filtered):
            row_widget = PromptRowWidget(idx + 1, info, self.transparency, self.list_widget)
            row_widget.confirm_clicked.connect(self.confirm_prompt_by_id)
            row_widget.pin_clicked.connect(self.toggle_pin_prompt)
            row_widget.edit_clicked.connect(self.open_edit_prompt_editor)

            item = QListWidgetItem(self.list_widget)
            item.setSizeHint(QSize(0, 44))
            item.setData(USER_ROLE, info["id"])
            self.list_widget.addItem(item)
            self.list_widget.setItemWidget(item, row_widget)

            if prev_id and info["id"] == prev_id:
                target_row = idx

        total_in_cat = sum(
            1 for it in self.all_prompts
            if self.current_category == "All" or it["category"] == self.current_category
        )
        if kw and len(filtered) != total_in_cat:
            self.count_lbl.setText(f"{len(filtered)}/{total_in_cat} md")
        else:
            self.count_lbl.setText(f"{total_in_cat} md")

        if len(filtered) > 0:
            self.list_widget.setCurrentRow(target_row)
            cur = self.list_widget.item(target_row)
            if cur:
                self.selected_prompt_id = cur.data(USER_ROLE) or ""
        else:
            self.selected_prompt_id = ""

    def on_row_selected(self, row: int):
        self.reset_inactivity_timer()
        cur = self.list_widget.item(row)
        if cur:
            self.selected_prompt_id = cur.data(USER_ROLE) or ""
        for i in range(self.list_widget.count()):
            item = self.list_widget.item(i)
            widget = self.list_widget.itemWidget(item)
            if isinstance(widget, PromptRowWidget):
                widget.update_style(i == row, self.transparency)

    def on_item_clicked(self, item: QListWidgetItem):
        self.reset_inactivity_timer()
        pid = item.data(USER_ROLE) or ""
        if pid:
            self.selected_prompt_id = pid
        if not self.is_editor_open:
            self.list_widget.setFocus()

    def on_item_double_clicked(self, item: QListWidgetItem):
        pid = item.data(USER_ROLE) or ""
        if pid:
            self.confirm_prompt_by_id(pid)

    # --- Confirm & Paste Execution ---
    def _find_prompt_by_id(self, pid: str):
        for it in self.all_prompts:
            if it["id"] == pid:
                return it
        return None

    def confirm_selected_prompt(self):
        cur = self.list_widget.currentItem()
        if cur:
            pid = cur.data(USER_ROLE) or ""
            if pid:
                self.confirm_prompt_by_id(pid)
                return
        if self.list_widget.count() > 0:
            first = self.list_widget.item(0)
            pid = first.data(USER_ROLE) or ""
            if pid:
                self.confirm_prompt_by_id(pid)

    def confirm_prompt_by_id(self, pid: str):
        info = self._find_prompt_by_id(pid)
        if not info:
            return

        file_path: Path = info["file_path"]
        try:
            content = file_path.read_text(encoding="utf-8")
        except Exception:
            content = info["content"]

        # Strip trailing single newline if needed while preserving multi-line structure
        if content.endswith("\r\n"):
            content = content[:-2]
        elif content.endswith("\n"):
            content = content[:-1]

        if not content:
            send_toast_notification(f"Empty prompt: {info['title']}", 1500)
            return

        # 1. Immediately put prompt content into Windows Clipboard (guarantees fallback Ctrl+V)
        set_windows_clipboard_text(content)

        # 2. Write payload for AHK bridge
        payload = {
            "id": info["id"],
            "title": info["title"],
            "category": info["category"],
            "content": content,
            "target_hwnd": self.target_hwnd,
            "timestamp": time.time(),
        }
        try:
            SELECTED_PROMPT_FILE.write_text(json.dumps(payload, ensure_ascii=False, indent=2), encoding="utf-8")
        except Exception:
            pass

        # 3. Hide popup first so focus returns cleanly
        self.hide()

        # 4. Notify AHK via registered Win32 message for instant <1ms paste into target_hwnd
        if WM_RAYMOND_PROMPT_PASTE:
            user32.PostMessageW(0xFFFF, WM_RAYMOND_PROMPT_PASTE, wintypes.WPARAM(self.target_hwnd), 0)

    # --- Pin / Unpin ---
    def toggle_pin_prompt(self, pid: str):
        self.reset_inactivity_timer()
        if not pid:
            return
        if pid in self.pinned_set:
            self.pinned_set.remove(pid)
            msg = "Unpinned prompt"
        else:
            self.pinned_set.add(pid)
            msg = "Pinned prompt to top"

        self.selected_prompt_id = pid
        self.save_config_timer.start(150)
        self.reload_prompts_from_disk(force=True)
        send_toast_notification(msg, 1200)
        if not self.is_editor_open:
            self.list_widget.setFocus()

    # --- Import Markdown from File Explorer (Default: Desktop) ---
    def import_markdown_from_explorer(self):
        self.is_dialog_open = True
        self.inactivity_timer.stop()

        desktop_dir = Path.home() / "Desktop"
        if not desktop_dir.exists():
            desktop_dir = PROMPT_DIR

        try:
            files, _ = QFileDialog.getOpenFileNames(
                self,
                "Import Markdown Prompts (.md)",
                str(desktop_dir),
                "Markdown Files (*.md);;All Files (*.*)"
            )
        finally:
            self.is_dialog_open = False
            self.raise_()
            self.activateWindow()
            self.reset_inactivity_timer()

        if not files:
            self.list_widget.setFocus()
            return

        target_cat = self.current_category if self.current_category != "All" else "General"
        target_dir = PROMPT_DIR / target_cat
        target_dir.mkdir(parents=True, exist_ok=True)

        imported_count = 0
        last_rel_id = ""

        for f_str in files:
            src = Path(f_str)
            if not src.exists() or not src.is_file():
                continue

            stem = sanitize_filename(src.stem)
            dst = target_dir / f"{stem}.md"
            idx = 1
            while dst.exists():
                dst = target_dir / f"{stem}_{idx}.md"
                idx += 1

            try:
                shutil.copy2(str(src), str(dst))
                os.utime(str(dst), None)  # Touch mtime so newly imported item appears at top
                imported_count += 1
                last_rel_id = dst.relative_to(PROMPT_DIR).as_posix()
            except Exception:
                pass

        if imported_count > 0:
            if last_rel_id:
                self.selected_prompt_id = last_rel_id
            self.reload_prompts_from_disk(force=True)
            send_toast_notification(f"Imported {imported_count} .md prompt(s) to [{target_cat}]", 1800)

        self.list_widget.setFocus()

    # --- Inline New / Edit / Delete ---
    def _populate_editor_categories(self, selected_cat: str):
        self.ed_cat_combo.clear()
        cats = list(self.categories) if self.categories else list(DEFAULT_CATEGORIES)
        for c in cats:
            self.ed_cat_combo.addItem(c)
        idx = self.ed_cat_combo.findText(selected_cat)
        if idx >= 0:
            self.ed_cat_combo.setCurrentIndex(idx)
        else:
            self.ed_cat_combo.setEditText(selected_cat or "General")

    def open_new_prompt_editor(self):
        self.editing_prompt_id = ""
        default_cat = self.current_category if self.current_category != "All" else "General"
        self._populate_editor_categories(default_cat)
        self.ed_title_input.clear()
        self.ed_content_edit.clear()
        self.is_editor_open = True
        self.editor_panel.setVisible(True)
        self.inactivity_timer.stop()
        self.ed_title_input.setFocus()

    def open_edit_prompt_editor(self, pid: str):
        info = self._find_prompt_by_id(pid)
        if not info:
            return
        self.editing_prompt_id = pid
        self._populate_editor_categories(info["category"])
        self.ed_title_input.setText(info["title"])
        try:
            txt = info["file_path"].read_text(encoding="utf-8")
        except Exception:
            txt = info["content"]
        self.ed_content_edit.setPlainText(txt)
        self.is_editor_open = True
        self.editor_panel.setVisible(True)
        self.inactivity_timer.stop()
        self.ed_content_edit.setFocus()

    def close_inline_editor(self):
        self.is_editor_open = False
        self.editing_prompt_id = ""
        self.editor_panel.setVisible(False)
        self.reset_inactivity_timer()
        self.list_widget.setFocus()

    def save_inline_editor(self):
        raw_title = self.ed_title_input.text().strip()
        raw_cat = sanitize_filename(self.ed_cat_combo.currentText().strip() or "General")
        content = self.ed_content_edit.toPlainText()

        if not raw_title:
            first_line = next((ln.strip() for ln in content.splitlines() if ln.strip()), "")
            raw_title = first_line[:24] if first_line else ""
        safe_title = sanitize_filename(raw_title)

        target_dir = PROMPT_DIR / raw_cat
        target_dir.mkdir(parents=True, exist_ok=True)
        new_file = target_dir / f"{safe_title}.md"

        old_info = self._find_prompt_by_id(self.editing_prompt_id) if self.editing_prompt_id else None
        was_pinned = False

        if old_info:
            old_path: Path = old_info["file_path"]
            was_pinned = old_info["id"] in self.pinned_set
            if old_path.resolve() != new_file.resolve():
                idx = 1
                while new_file.exists():
                    new_file = target_dir / f"{safe_title}_{idx}.md"
                    idx += 1
                try:
                    if old_path.exists():
                        old_path.unlink()
                except Exception:
                    pass
                if was_pinned:
                    self.pinned_set.discard(old_info["id"])
        else:
            idx = 1
            while new_file.exists():
                new_file = target_dir / f"{safe_title}_{idx}.md"
                idx += 1

        try:
            new_file.write_text(content, encoding="utf-8")
            new_rel_id = new_file.relative_to(PROMPT_DIR).as_posix()
            if was_pinned:
                self.pinned_set.add(new_rel_id)
                self.save_config_timer.start(150)
            self.selected_prompt_id = new_rel_id
            self.close_inline_editor()
            self.reload_prompts_from_disk(force=True)
            send_toast_notification(f"Saved: {new_file.name}", 1400)
        except Exception as err:
            send_toast_notification(f"Save failed: {err}", 2000)

    def delete_prompt_by_id(self, pid: str):
        info = self._find_prompt_by_id(pid)
        if not info:
            return
        try:
            if info["file_path"].exists():
                info["file_path"].unlink()
            self.pinned_set.discard(pid)
            self.save_config_timer.start(150)
            self.reload_prompts_from_disk(force=True)
            send_toast_notification(f"Deleted: {info['title']}.md", 1400)
        except Exception as err:
            send_toast_notification(f"Delete failed: {err}", 1800)

    def open_prompt_folder(self):
        target = PROMPT_DIR / self.current_category if (self.current_category != "All" and (PROMPT_DIR / self.current_category).exists()) else PROMPT_DIR
        try:
            os.startfile(str(target))
        except Exception:
            pass

    # --- Show & Position ---
    def show_at(self, x: int, y: int, target_hwnd: int = 0):
        if x == 0 and y == 0:
            pt = wintypes.POINT()
            if user32.GetCursorPos(ctypes.byref(pt)):
                x, y = pt.x, pt.y
        self.anchor_x = x
        self.anchor_y = y
        if target_hwnd:
            self.target_hwnd = target_hwnd

        self.close_inline_editor()
        self.search_input.blockSignals(True)
        self.search_input.clear()
        self.search_input.blockSignals(False)

        if not self.has_initialized_size:
            self.resize(self.cfg["panel_width"], self.cfg["panel_height"])
            self.has_initialized_size = True

        self.reload_prompts_from_disk(force=True)

        # Position within the current monitor work area
        pt = wintypes.POINT(self.anchor_x, self.anchor_y)
        hmon = user32.MonitorFromPoint(pt, 2)
        mi = MONITORINFOEXW()
        mi.cbSize = ctypes.sizeof(MONITORINFOEXW)
        if user32.GetMonitorInfoW(hmon, ctypes.byref(mi)):
            wL, wT, wR, wB = mi.rcWork.left, mi.rcWork.top, mi.rcWork.right, mi.rcWork.bottom
        else:
            wL, wT, wR, wB = 0, 0, 1920, 1080

        avail_w = max(380, wR - wL - 24)
        avail_h = max(320, wB - wT - 24)
        panel_w = min(self.width(), avail_w)
        panel_h = min(self.height(), avail_h)
        if panel_w != self.width() or panel_h != self.height():
            self.resize(panel_w, panel_h)

        pos_x = max(wL + 12, min(self.anchor_x - panel_w // 2, wR - panel_w - 12))
        pos_y = max(wT + 12, min(self.anchor_y - 40, wB - panel_h - 12))
        self.move(pos_x, pos_y)

        self._prev_mouse_down = bool(
            (user32.GetAsyncKeyState(0x01) & 0x8000)
            or (user32.GetAsyncKeyState(0x02) & 0x8000)
            or (user32.GetAsyncKeyState(0x04) & 0x8000)
        )

        self.show()
        self.raise_()
        activate_window_force(int(self.winId()))
        self.activateWindow()

        # Default focus is in the prompt list
        if self.list_widget.count() > 0:
            self.list_widget.setCurrentRow(0)
        self.list_widget.setFocus()
        QTimer.singleShot(0, self.list_widget.setFocus)

        self.reset_inactivity_timer()
        self.outside_click_timer.start()
        self.fs_watch_timer.start()

    # --- Setting Panel & Theme (0% Solid White / >0% Clear Black-Gray Glass) ---
    def toggle_setting_panel(self):
        self.reset_inactivity_timer()
        self.is_setting_open = not self.is_setting_open
        self.setting_panel.setVisible(self.is_setting_open)
        self._update_setting_btn_style()

    def open_with_setting_panel(self):
        if not self.isVisible():
            pt = wintypes.POINT()
            if user32.GetCursorPos(ctypes.byref(pt)):
                self.show_at(pt.x, pt.y, self.target_hwnd)
            else:
                pos = QCursor.pos()
                self.show_at(pos.x(), pos.y(), self.target_hwnd)
        self.is_setting_open = True
        self.setting_panel.setVisible(True)
        self._update_setting_btn_style()
        self.reset_inactivity_timer()

    def _update_setting_btn_style(self):
        is_dark = (self.transparency > 0)
        if self.is_setting_open:
            bg = "rgba(255, 107, 157, 38)" if is_dark else "rgba(225, 29, 72, 22)"
            fg = PINK_BRIGHT if is_dark else PINK_DEEP
            hover_bg = "rgba(255, 107, 157, 56)" if is_dark else "rgba(225, 29, 72, 36)"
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
            bg = "rgba(255, 69, 0, 20)" if is_dark else "rgba(255, 69, 0, 12)"
            fg = BLOOD_ORANGE_BRIGHT if is_dark else BLOOD_ORANGE_DEEP
            hover_bg = "rgba(255, 107, 157, 32)" if is_dark else "rgba(225, 29, 72, 20)"
            hover_fg = PINK_BRIGHT if is_dark else PINK_DEEP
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

        if t == 0:
            self.opacity_val_lbl.setText("0% (\u767d\u5e95)")
        elif t == 95:
            self.opacity_val_lbl.setText("95% (\u6700\u4f4e5%\u53ef\u89c1)")
        else:
            self.opacity_val_lbl.setText(f"{t}% (\u53ef\u89c1{opacity_pct}%)")

        orange_fg = BLOOD_ORANGE_BRIGHT if is_dark else BLOOD_ORANGE_DEEP
        pink_fg = PINK_BRIGHT if is_dark else PINK_DEEP
        gray_fg = GRAY_DARK_UI if is_dark else GRAY_LIGHT_UI
        pink_pill_bg = "rgba(255, 107, 157, 30)" if is_dark else "rgba(225, 29, 72, 16)"

        self.cp_title_lbl.setStyleSheet(
            f"{FONT_STYLE_BASE} color: {orange_fg}; background: transparent; border: none;"
        )
        self.opacity_val_lbl.setStyleSheet(
            f"{FONT_STYLE_BASE} color: {pink_fg}; background: {pink_pill_bg}; "
            f"border-radius: 5px; padding: 2px 7px;"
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
                background: {pink_fg};
                border-radius: 2px;
            }}
            QSlider::handle:horizontal {{
                background: {handle_bg};
                border: 2px solid {pink_fg};
                width: 13px;
                height: 13px;
                margin: -4px 0;
                border-radius: 7px;
            }}
            QSlider::handle:horizontal:hover {{
                border: 2px solid {orange_fg};
            }}
        """)

        for btn, p_val in self.preset_buttons:
            is_cur = (p_val == t)
            if is_cur:
                cur_bg = "rgba(255, 107, 157, 42)" if is_dark else "rgba(225, 29, 72, 20)"
                btn.setStyleSheet(f"""
                    QPushButton {{
                        {FONT_STYLE_BASE}
                        background-color: {cur_bg};
                        color: {pink_fg};
                        border: 1px solid {pink_fg};
                        border-radius: 5px;
                        padding: 3px 6px;
                    }}
                """)
            else:
                p_bg = "rgba(255, 255, 255, 16)" if is_dark else "rgba(100, 116, 139, 14)"
                p_hv = "rgba(255, 69, 0, 30)" if is_dark else "rgba(255, 69, 0, 18)"
                btn.setStyleSheet(f"""
                    QPushButton {{
                        {FONT_STYLE_BASE}
                        background-color: {p_bg};
                        color: {gray_fg};
                        border: none;
                        border-radius: 5px;
                        padding: 3px 6px;
                    }}
                    QPushButton:hover {{
                        background-color: {p_hv};
                        color: {orange_fg};
                    }}
                """)

        if not is_dark:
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
            text_fg = BLOOD_ORANGE_DEEP
            sub_fg = GRAY_LIGHT_UI
            placeholder_col = QColor(100, 116, 139, 155)
            cp_bg = "#FAFAFA"
            cp_border = "1px solid #E4E4E7"
            count_bg = "rgba(225, 29, 72, 14)"
            count_fg = PINK_DEEP
            count_border = "1px solid rgba(225, 29, 72, 55)"
            scroll_col = "rgba(100, 116, 139, 100)"
            combo_popup_bg = "#FAFAFA"
            combo_popup_border = "1px solid #D4D4D8"
            combo_popup_fg = BLOOD_ORANGE_DEEP
        else:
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
            text_fg = BLOOD_ORANGE_BRIGHT
            sub_fg = GRAY_DARK_UI
            placeholder_col = QColor(156, 163, 175, 165)
            cp_bg = f"rgba(255, 255, 255, {max(14, min(34, int(card_alpha * 0.16)))})"
            cp_border = f"1px solid rgba(255, 255, 255, {max(16, min(46, int(card_alpha * 0.20)))})"
            count_bg = "rgba(255, 107, 157, 24)"
            count_fg = PINK_BRIGHT
            count_border = "1px solid rgba(255, 107, 157, 80)"
            scroll_col = "rgba(156, 163, 175, 110)"
            combo_popup_bg = "#181A1F"
            combo_popup_border = "1px solid rgba(255, 107, 157, 68)"
            combo_popup_fg = BLOOD_ORANGE_BRIGHT

        self.setting_panel.setStyleSheet(f"""
            QFrame#settingPanel {{
                background-color: {cp_bg};
                border: {cp_border};
                border-radius: 8px;
            }}
        """)

        self.editor_panel.setStyleSheet(f"""
            QFrame#editorPanel {{
                background-color: {cp_bg};
                border: {cp_border};
                border-radius: 8px;
            }}
        """)

        self.count_lbl.setStyleSheet(
            f"{FONT_STYLE_BASE} color: {count_fg}; background: {count_bg}; "
            f"border: {count_border}; border-radius: 5px; padding: 2px 8px;"
        )
        self.cat_hint_lbl.setStyleSheet(f"{FONT_STYLE_BASE} color: {sub_fg}; background: transparent; border: none;")

        combo_style = f"""
            QComboBox {{
                {FONT_STYLE_BASE}
                background-color: {ctrl_bg};
                color: {text_fg};
                border: none;
                border-radius: 6px;
                padding: 3px 9px;
                min-width: 132px;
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
                selection-background-color: rgba(255, 107, 157, 38);
                selection-color: {pink_fg};
                outline: none;
            }}
        """
        self.category_combo.setStyleSheet(combo_style)
        self.ed_cat_combo.setStyleSheet(combo_style)

        input_style = f"""
            QLineEdit, QPlainTextEdit {{
                {FONT_STYLE_BASE}
                background-color: {ctrl_bg};
                color: {text_fg};
                border: none;
                outline: none;
                border-radius: 7px;
                padding: 6px 10px;
            }}
            QLineEdit:focus, QPlainTextEdit:focus {{
                background-color: {ctrl_hover};
                border: none;
                outline: none;
            }}
        """
        self.search_input.setStyleSheet(input_style)
        self.ed_title_input.setStyleSheet(input_style)
        self.ed_content_edit.setStyleSheet(input_style)
        ph_role = QtGui.QPalette.ColorRole.PlaceholderText if hasattr(QtGui.QPalette, "ColorRole") else QtGui.QPalette.PlaceholderText
        for inp in (self.search_input, self.ed_title_input, self.ed_content_edit):
            pal = inp.palette()
            pal.setColor(ph_role, placeholder_col)
            inp.setPalette(pal)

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

        neutral_btn_style = f"""
            QPushButton {{
                {FONT_STYLE_BASE}
                background-color: {ctrl_bg};
                color: {sub_fg};
                border: none;
                border-radius: 6px;
                padding: 5px 10px;
            }}
            QPushButton:hover {{
                background-color: {ctrl_hover};
                color: {orange_fg};
            }}
        """
        self.new_btn.setStyleSheet(neutral_btn_style)
        self.open_dir_btn.setStyleSheet(neutral_btn_style)
        self.ed_cancel_btn.setStyleSheet(neutral_btn_style)

        imp_bg = "rgba(255, 69, 0, 28)" if is_dark else "rgba(255, 69, 0, 16)"
        imp_hv = "rgba(255, 69, 0, 46)" if is_dark else "rgba(255, 69, 0, 32)"
        self.import_btn.setStyleSheet(f"""
            QPushButton {{
                {FONT_STYLE_BASE}
                background-color: {imp_bg};
                color: {orange_fg};
                border: none;
                border-radius: 6px;
                padding: 5px 10px;
            }}
            QPushButton:hover {{
                background-color: {imp_hv};
            }}
        """)

        cfm_bg = "rgba(255, 107, 157, 30)" if is_dark else "rgba(225, 29, 72, 18)"
        cfm_hv = "rgba(255, 107, 157, 50)" if is_dark else "rgba(225, 29, 72, 34)"
        confirm_btn_style = f"""
            QPushButton {{
                {FONT_STYLE_BASE}
                background-color: {cfm_bg};
                color: {pink_fg};
                border: none;
                border-radius: 6px;
                padding: 5px 12px;
            }}
            QPushButton:hover {{
                background-color: {cfm_hv};
            }}
        """
        self.confirm_btn.setStyleSheet(confirm_btn_style)
        self.ed_save_btn.setStyleSheet(confirm_btn_style)

        self._update_setting_btn_style()

        cur_row = self.list_widget.currentRow()
        for i in range(self.list_widget.count()):
            item = self.list_widget.item(i)
            widget = self.list_widget.itemWidget(item)
            if isinstance(widget, PromptRowWidget):
                widget.update_style(i == cur_row, t)

        if save:
            self.save_config_timer.start(220)

    # --- All-Edge Resize, Drag-to-Move & Keyboard Routing Event Filter ---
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
        t_hover_move = QtCore.QEvent.Type.HoverMove if hasattr(QtCore.QEvent, "Type") else QtCore.QEvent.HoverMove
        t_press = QtCore.QEvent.Type.MouseButtonPress if hasattr(QtCore.QEvent, "Type") else QtCore.QEvent.MouseButtonPress
        t_release = QtCore.QEvent.Type.MouseButtonRelease if hasattr(QtCore.QEvent, "Type") else QtCore.QEvent.MouseButtonRelease
        t_wheel = QtCore.QEvent.Type.Wheel if hasattr(QtCore.QEvent, "Type") else QtCore.QEvent.Wheel
        t_key = QtCore.QEvent.Type.KeyPress if hasattr(QtCore.QEvent, "Type") else QtCore.QEvent.KeyPress

        if isinstance(obj, QWidget) and (obj is self or self.isAncestorOf(obj)):
            if ev_type in (t_move, t_hover_move, t_press, t_release, t_wheel, t_key):
                self.reset_inactivity_timer()

            # --- Mouse Drag & Edge Resize ---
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
                            geom.setLeft(min(geom.right() - min_w + 1, geom.left() + dx))
                        if "R" in self._resize_edges:
                            geom.setWidth(max(min_w, geom.width() + dx))
                        if "T" in self._resize_edges:
                            geom.setTop(min(geom.bottom() - min_h + 1, geom.top() + dy))
                        if "B" in self._resize_edges:
                            geom.setHeight(max(min_h, geom.height() + dy))

                        self.setGeometry(geom)
                        self.save_config_timer.start(300)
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
                    if (
                        not isinstance(child, (QPushButton, QComboBox, QLineEdit, QPlainTextEdit, QSlider))
                        and not self.list_widget.isAncestorOf(child)
                    ):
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

            # --- Keyboard Routing ---
            if ev_type == t_key:
                key = event.key()
                mods = event.modifiers()
                has_ctrl_or_alt = bool(mods & (MOD_CTRL | MOD_ALT | MOD_META))

                # 1. Inline Editor Mode
                if self.is_editor_open:
                    if key == KEY_ESC:
                        self.close_inline_editor()
                        return True
                    if (mods & MOD_CTRL) and key == KEY_S:
                        self.save_inline_editor()
                        return True
                    return super().eventFilter(obj, event)

                # 1.5 Let open category dropdown handle navigation normally
                if self._is_dropdown_open():
                    return super().eventFilter(obj, event)

                # 2. Escape handling
                if key == KEY_ESC:
                    if self.search_input.text():
                        self.search_input.clear()
                        self.list_widget.setFocus()
                    else:
                        self.hide()
                    return True

                # 3. Ctrl+P to toggle Pin on current row
                if (mods & MOD_CTRL) and key == KEY_P:
                    if self.selected_prompt_id:
                        self.toggle_pin_prompt(self.selected_prompt_id)
                    return True

                # 4. Left / Right arrows switch categories
                if key in (KEY_LEFT, KEY_RIGHT) and not has_ctrl_or_alt:
                    if obj is self.opacity_slider:
                        return super().eventFilter(obj, event)
                    if obj is not self.search_input or self.search_input.text() == "":
                        self.switch_category_by_step(-1 if key == KEY_LEFT else 1)
                        return True

                # 5. Up / Down arrows navigate the prompt list
                if key in (KEY_UP, KEY_DOWN) and not has_ctrl_or_alt:
                    cnt = self.list_widget.count()
                    if cnt > 0:
                        if obj is self.search_input:
                            self.list_widget.setFocus()
                        cur = self.list_widget.currentRow()
                        if cur < 0:
                            nxt = 0 if key == KEY_DOWN else cnt - 1
                        elif key == KEY_DOWN:
                            nxt = (cur + 1) % cnt
                        else:
                            nxt = (cur - 1) % cnt
                        self.list_widget.setCurrentRow(nxt)
                        item = self.list_widget.item(nxt)
                        if item:
                            self.list_widget.scrollToItem(item)
                        return True

                # 6. Space & Enter confirm when list is focused; Enter also confirms in search box
                if key in (KEY_RETURN, KEY_ENTER) and not has_ctrl_or_alt:
                    self.confirm_selected_prompt()
                    return True

                if key == KEY_SPACE and not has_ctrl_or_alt:
                    if obj is not self.search_input:
                        self.confirm_selected_prompt()
                        return True

                # 7. Non-arrow printable key or Backspace while list is focused -> auto-route into search box!
                if obj is not self.search_input and not has_ctrl_or_alt:
                    txt = event.text()
                    if key == KEY_BACKSPACE:
                        self.search_input.setFocus()
                        self.search_input.backspace()
                        return True
                    if txt and txt.isprintable() and key not in (KEY_TAB,):
                        self.search_input.setFocus()
                        self.search_input.insert(txt)
                        return True

        return super().eventFilter(obj, event)

    # --- Context Menu ---
    def on_context_menu(self, pos):
        self.reset_inactivity_timer()
        item = self.list_widget.itemAt(pos)
        if not item:
            return
        pid = item.data(USER_ROLE) or ""
        info = self._find_prompt_by_id(pid)
        if not info:
            return

        is_dark = (self.transparency > 0)
        menu_bg = "#181A1F" if is_dark else "#FAFAFA"
        menu_bd = "1px solid rgba(255, 107, 157, 68)" if is_dark else "1px solid #D4D4D8"
        menu_fg = GRAY_DARK_UI if is_dark else GRAY_LIGHT_UI
        menu_sel_bg = "rgba(255, 107, 157, 36)" if is_dark else "rgba(225, 29, 72, 18)"
        menu_sel_fg = PINK_BRIGHT if is_dark else PINK_DEEP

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

        act_confirm = menu.addAction("Insert / Paste Prompt (Enter)")
        act_pin = menu.addAction("Unpin Prompt" if info["is_pinned"] else "Pin to Top (Ctrl+P)")
        menu.addSeparator()
        act_edit = menu.addAction("Edit Markdown")
        act_reveal = menu.addAction("Open Containing Folder")
        menu.addSeparator()
        act_delete = menu.addAction("Delete .md File")

        chosen = menu.exec(self.list_widget.mapToGlobal(pos))
        self.is_context_menu_open = False
        self.reset_inactivity_timer()

        if chosen == act_confirm:
            self.confirm_prompt_by_id(pid)
        elif chosen == act_pin:
            self.toggle_pin_prompt(pid)
        elif chosen == act_edit:
            self.open_edit_prompt_editor(pid)
        elif chosen == act_reveal:
            try:
                subprocess.Popen(["explorer.exe", "/select,", str(info["file_path"])])
            except Exception:
                pass
        elif chosen == act_delete:
            self.delete_prompt_by_id(pid)


# ------------------------------------------------------------------------------
# 7. System Tray Controller
# ------------------------------------------------------------------------------
class PromptTrayController:
    def __init__(self, app: QApplication, popup: PromptManagerPopup):
        self.app = app
        self.popup = popup
        self.tray = QSystemTrayIcon(resolve_tray_icon(), self.app)
        self.tray.setToolTip("Raymond Prompt Manager (` + d)")

        self.menu = QMenu()
        self.menu.setFont(make_ui_font(9, bold=False))
        self.menu.setStyleSheet(f"""
            QMenu {{
                {FONT_STYLE_BASE}
                background-color: #181A1F;
                border: 1px solid rgba(255, 107, 157, 68);
                border-radius: 8px;
                padding: 4px;
            }}
            QMenu::item {{
                padding: 6px 18px;
                border-radius: 5px;
                color: {GRAY_DARK_UI};
            }}
            QMenu::item:selected {{
                background-color: rgba(255, 107, 157, 36);
                color: {PINK_BRIGHT};
            }}
        """)

        act_open = self.menu.addAction("Open Prompt Manager")
        act_setting = self.menu.addAction("Setting (Opacity)")
        act_folder = self.menu.addAction("Open prompt/ Folder")
        self.menu.addSeparator()
        act_reload = self.menu.addAction("Reload Service")
        act_exit = self.menu.addAction("Exit Service")

        act_open.triggered.connect(self.open_at_cursor)
        act_setting.triggered.connect(self.popup.open_with_setting_panel)
        act_folder.triggered.connect(self.popup.open_prompt_folder)
        act_reload.triggered.connect(self.reload_service)
        act_exit.triggered.connect(self.exit_service)

        self.tray.setContextMenu(self.menu)
        self.tray.activated.connect(self.on_tray_activated)
        self.tray.show()

    def open_at_cursor(self):
        pt = wintypes.POINT()
        if user32.GetCursorPos(ctypes.byref(pt)):
            self.popup.show_at(pt.x, pt.y, 0)
        else:
            pos = QCursor.pos()
            self.popup.show_at(pos.x(), pos.y(), 0)

    def on_tray_activated(self, reason):
        if reason == TRAY_TRIGGER:
            self.open_at_cursor()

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
# 8. Local HTTP Control Server (127.0.0.1:15059)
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
            g_bridge.show_signal.emit(0, 0, 0)
            self._send_ok("OK")
        elif self.path in ("/control", "/setting"):
            g_bridge.show_control_signal.emit()
            self._send_ok("OK")
        elif self.path == "/reload":
            g_bridge.reload_signal.emit()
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
                thwnd = int(payload.get("target_hwnd", 0))
            except Exception:
                mx, my, thwnd = 0, 0, 0
            g_bridge.show_signal.emit(mx, my, thwnd)
            self._send_ok("OK")
        elif self.path in ("/control", "/setting"):
            g_bridge.show_control_signal.emit()
            self._send_ok("OK")
        elif self.path == "/reload":
            g_bridge.reload_signal.emit()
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

    popup = PromptManagerPopup()
    g_bridge.show_signal.connect(popup.show_at)
    g_bridge.show_control_signal.connect(popup.open_with_setting_panel)
    g_bridge.reload_signal.connect(lambda: popup.reload_prompts_from_disk(force=True))

    tray_ctrl = PromptTrayController(app, popup)

    t = threading.Thread(target=run_http_server, daemon=True)
    t.start()

    sys.exit(app.exec())


if __name__ == "__main__":
    main()