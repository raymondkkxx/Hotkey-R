# -*- coding: utf-8 -*-
"""
Google Lens Local Microservice & Modern Qt UI Service (Standalone Single-File Edition)
Path: English-Learning/image/Google-Lens/lens_server.py
Port: 127.0.0.1:15056
"""

from __future__ import annotations

import os
import re
import io
import sys
import time
import json
import shutil
import socket
import atexit
import winreg
import ctypes
import tempfile
import threading
import traceback
import webbrowser
import subprocess
import urllib.parse
from ctypes import wintypes
from pathlib import Path
from http.server import HTTPServer, BaseHTTPRequestHandler

try:
    from PIL import Image, ImageGrab
    HAS_PIL = True
except ImportError:
    Image = None
    ImageGrab = None
    HAS_PIL = False

# ==============================================================================
# 1. Qt GUI Dynamic Detection & Cross-Version Compatibility
# ==============================================================================
try:
    from PySide6 import QtCore, QtGui, QtWidgets
    from PySide6.QtCore import Qt, QTimer, Signal, QPoint, QRectF
    from PySide6.QtWidgets import (
        QApplication, QWidget, QVBoxLayout, QHBoxLayout,
        QLabel, QPushButton, QGraphicsDropShadowEffect,
        QSystemTrayIcon, QMenu, QFileDialog, QSlider, QFrame,
        QSpinBox, QAbstractSpinBox, QLineEdit,
    )
    from PySide6.QtGui import (
        QIcon, QFont, QFontMetrics, QCursor, QColor, QKeySequence, QShortcut,
        QPixmap, QImage, QPainter, QBrush, QPen,
    )
    QT_FRAMEWORK = "PySide6"
except ImportError:
    try:
        from PyQt6 import QtCore, QtGui, QtWidgets
        from PyQt6.QtCore import Qt, QTimer, pyqtSignal as Signal, QPoint, QRectF
        from PyQt6.QtWidgets import (
            QApplication, QWidget, QVBoxLayout, QHBoxLayout,
            QLabel, QPushButton, QGraphicsDropShadowEffect,
            QSystemTrayIcon, QMenu, QFileDialog, QSlider, QFrame,
            QSpinBox, QAbstractSpinBox, QLineEdit,
        )
        from PyQt6.QtGui import (
            QIcon, QFont, QFontMetrics, QCursor, QColor, QKeySequence, QShortcut,
            QPixmap, QImage, QPainter, QBrush, QPen,
        )
        QT_FRAMEWORK = "PyQt6"
    except ImportError:
        try:
            from PyQt5 import QtCore, QtGui, QtWidgets
            from PyQt5.QtCore import Qt, QTimer, pyqtSignal as Signal, QPoint, QRectF
            from PyQt5.QtWidgets import (
                QApplication, QWidget, QVBoxLayout, QHBoxLayout,
                QLabel, QPushButton, QGraphicsDropShadowEffect,
                QSystemTrayIcon, QMenu, QFileDialog, QSlider, QFrame,
                QSpinBox, QAbstractSpinBox, QLineEdit,
            )
            from PyQt5.QtGui import (
                QIcon, QFont, QFontMetrics, QCursor, QColor, QKeySequence, QShortcut,
                QPixmap, QImage, QPainter, QBrush, QPen,
            )
            QT_FRAMEWORK = "PyQt5"
        except ImportError:
            print("[Fatal] Please install PySide6, PyQt6, or PyQt5 to enable Modern UI.")
            sys.exit(1)

if hasattr(Qt, "WindowType"):
    FLAG_FRAMELESS_TOOL = (
        Qt.WindowType.FramelessWindowHint
        | Qt.WindowType.WindowStaysOnTopHint
        | Qt.WindowType.Tool
    )
    WA_TRANSLUCENT = Qt.WidgetAttribute.WA_TranslucentBackground
    WA_SHOW_NO_ACTIVATE = Qt.WidgetAttribute.WA_ShowWithoutActivating
    CURSOR_POINTER = Qt.CursorShape.PointingHandCursor
    CURSOR_SIZEALL = Qt.CursorShape.SizeAllCursor
    MOUSE_LEFT = Qt.MouseButton.LeftButton
    ORIENT_HORIZONTAL = Qt.Orientation.Horizontal
    TRAY_TRIGGER = QSystemTrayIcon.ActivationReason.Trigger
    PEN_NONE = Qt.PenStyle.NoPen
    COLOR_TRANSPARENT = Qt.GlobalColor.transparent
    RENDER_AA = QPainter.RenderHint.Antialiasing
    RENDER_TEXT_AA = QPainter.RenderHint.TextAntialiasing
    RENDER_SMOOTH = QPainter.RenderHint.SmoothPixmapTransform
    ALIGN_CENTER = Qt.AlignmentFlag.AlignCenter
    ELIDE_MIDDLE = Qt.TextElideMode.ElideMiddle
    ELIDE_RIGHT = Qt.TextElideMode.ElideRight
    IMG_FORMAT_RGB888 = QImage.Format.Format_RGB888
    IMG_FORMAT_ARGB32 = QImage.Format.Format_ARGB32
    IMG_FORMAT_GRAYSCALE8 = QImage.Format.Format_Grayscale8
    COMP_SOURCE_OVER = QPainter.CompositionMode.CompositionMode_SourceOver
    COMP_DEST_IN = QPainter.CompositionMode.CompositionMode_DestinationIn
    EV_MOUSE_MOVE = QtCore.QEvent.Type.MouseMove
    EV_MOUSE_PRESS = QtCore.QEvent.Type.MouseButtonPress
    EV_MOUSE_RELEASE = QtCore.QEvent.Type.MouseButtonRelease
    KEY_1 = Qt.Key.Key_1
    KEY_2 = Qt.Key.Key_2
    KEY_3 = Qt.Key.Key_3
    KEY_4 = Qt.Key.Key_4
    KEY_5 = Qt.Key.Key_5
    KEY_ESC = Qt.Key.Key_Escape
else:
    FLAG_FRAMELESS_TOOL = Qt.FramelessWindowHint | Qt.WindowStaysOnTopHint | Qt.Tool
    WA_TRANSLUCENT = Qt.WA_TranslucentBackground
    WA_SHOW_NO_ACTIVATE = Qt.WA_ShowWithoutActivating
    CURSOR_POINTER = Qt.PointingHandCursor
    CURSOR_SIZEALL = Qt.SizeAllCursor
    MOUSE_LEFT = Qt.LeftButton
    ORIENT_HORIZONTAL = Qt.Horizontal
    TRAY_TRIGGER = QSystemTrayIcon.Trigger
    PEN_NONE = Qt.NoPen
    COLOR_TRANSPARENT = Qt.transparent
    RENDER_AA = QPainter.Antialiasing
    RENDER_TEXT_AA = QPainter.TextAntialiasing
    RENDER_SMOOTH = QPainter.SmoothPixmapTransform
    ALIGN_CENTER = Qt.AlignCenter
    ELIDE_MIDDLE = Qt.ElideMiddle
    ELIDE_RIGHT = Qt.ElideRight
    IMG_FORMAT_RGB888 = QImage.Format_RGB888
    IMG_FORMAT_ARGB32 = QImage.Format_ARGB32
    IMG_FORMAT_GRAYSCALE8 = QImage.Format_Grayscale8
    COMP_SOURCE_OVER = QPainter.CompositionMode_SourceOver
    COMP_DEST_IN = QPainter.CompositionMode_DestinationIn
    EV_MOUSE_MOVE = QtCore.QEvent.MouseMove
    EV_MOUSE_PRESS = QtCore.QEvent.MouseButtonPress
    EV_MOUSE_RELEASE = QtCore.QEvent.MouseButtonRelease
    KEY_1 = Qt.Key_1
    KEY_2 = Qt.Key_2
    KEY_3 = Qt.Key_3
    KEY_4 = Qt.Key_4
    KEY_5 = Qt.Key_5
    KEY_ESC = Qt.Key_Escape

FONT_STYLE_BASE = 'font-family: "Consolas", "Microsoft YaHei UI", monospace;'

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


class AppBridge(QtCore.QObject):
    """Cross-thread Qt signal hub used by HTTP worker threads and Win32 workers."""
    show_toast_signal = Signal(str, int, str)
    show_center_toast_signal = Signal(str, int, str)
    hide_toast_signal = Signal()
    show_menu_signal = Signal(dict)
    start_capture_signal = Signal()
    set_clipboard_signal = Signal(str)
    run_on_main_signal = Signal(object)


g_bridge = AppBridge()


def run_on_main_sync(fn, timeout: float = 5.0):
    """Execute a callable synchronously on the Qt main thread from any worker thread."""
    done = threading.Event()
    box = {"result": None, "error": None}

    def _wrapped():
        try:
            box["result"] = fn()
        except Exception as exc:
            box["error"] = exc
        finally:
            done.set()

    g_bridge.run_on_main_signal.emit(_wrapped)
    if not done.wait(timeout):
        raise TimeoutError("Main thread execution timed out")
    if box["error"] is not None:
        raise box["error"]
    return box["result"]


# ==============================================================================
# 2. Global Constants, Logging & Persistent Config Store
# ==============================================================================
PORT = 15056
MAX_BYTES = 1024 * 1024
LENS_URL = "https://lens.google.com/"
DEFAULT_TRANSPARENCY = 0          # 0% = pure white opaque, 1%~95% = dark translucent
DEFAULT_MAX_IMAGES_PER_MD = 50    # Auto-rollover to _2/_3 folder when count reaches this limit
MAX_RECENT_DIRS = 12
CLIPBOARD_WATCH_TIMEOUT_SEC = 60.0
CAPTURE_COOLDOWN_SEC = 0.85
KEY_RELEASE_MAX_WAIT_SEC = 0.55

IMAGE_EXTENSIONS = (".png", ".jpg", ".jpeg", ".webp", ".bmp", ".gif", ".jfif")
WIN_RESERVED_NAMES = {
    "CON", "PRN", "AUX", "NUL",
    *(f"COM{i}" for i in range(1, 10)),
    *(f"LPT{i}" for i in range(1, 10)),
}

SCRIPT_DIR = Path(__file__).resolve().parent
PROJECT_DIR = SCRIPT_DIR.parent


def _resolve_hotkey_root_dir() -> Path:
    """Walk upward from SCRIPT_DIR to locate the Hotkey-R root directory."""
    for parent in SCRIPT_DIR.parents:
        if (parent / "Z-Resources").is_dir() or (parent / "Hotkey-R.ahk").is_file():
            return parent
    return SCRIPT_DIR.parents[2] if len(SCRIPT_DIR.parents) > 2 else SCRIPT_DIR.parent


HOTKEY_ROOT_DIR = _resolve_hotkey_root_dir()
LOG_FILE = SCRIPT_DIR / "server.log"
CONFIG_FILE = SCRIPT_DIR / "lens_config.json"
MUTEX_NAME = "Local\\Raymond_GoogleLensService_Mutex_15056"

MD_TABLE_ROW_RE = re.compile(r"^\|\s*\*\*(\d+)\*\*\s*\|")
NUMERIC_IMG_RE = re.compile(r"^(\d+)$")
LEGACY_SCREENSHOT_IMG_RE = re.compile(r"^screenshot_(\d+)$", re.IGNORECASE)
ROLLOVER_SUFFIX_RE = re.compile(r"^(.*)_([2-9]|[1-9]\d{1,2})$")


def log(msg: str):
    ts = time.strftime("%Y-%m-%d %H:%M:%S")
    line = f"[{ts}] {msg}"
    try:
        print(line)
    except Exception:
        pass
    try:
        with open(LOG_FILE, "a", encoding="utf-8") as f:
            f.write(line + "\n")
    except Exception:
        pass


def install_global_exception_hooks():
    def _sys_hook(exc_type, exc_value, exc_tb):
        err_txt = "".join(traceback.format_exception(exc_type, exc_value, exc_tb))
        log(f"[Uncaught Exception]\n{err_txt}")

    def _thread_hook(args):
        err_txt = "".join(traceback.format_exception(args.exc_type, args.exc_value, args.exc_traceback))
        log(f"[Thread Exception in {args.thread.name}]\n{err_txt}")

    sys.excepthook = _sys_hook
    if hasattr(threading, "excepthook"):
        threading.excepthook = _thread_hook


def format_bytes_human(num_bytes: int) -> str:
    kb = num_bytes / 1024.0
    if kb < 1024.0:
        return f"{kb:.1f} KB"
    return f"{kb / 1024.0:.2f} MB"


def clamp_transparency(val: int) -> int:
    try:
        v = int(val)
    except Exception:
        v = DEFAULT_TRANSPARENCY
    return max(0, min(95, v))


def clamp_max_images(val: int) -> int:
    try:
        v = int(val)
    except Exception:
        v = DEFAULT_MAX_IMAGES_PER_MD
    return max(1, min(9999, v))


def sanitize_folder_name(raw_name: str) -> str:
    """Sanitize a custom folder name for Windows file systems. Returns '' if empty."""
    if not raw_name:
        return ""
    cleaned = re.sub(r'[<>:"/\\|?*\x00-\x1f]+', "_", str(raw_name).strip())
    cleaned = cleaned.strip(" .")
    if not cleaned:
        return ""
    if cleaned.upper() in WIN_RESERVED_NAMES:
        cleaned = f"{cleaned}_dir"
    return cleaned


def load_config_dict() -> dict:
    if CONFIG_FILE.exists():
        try:
            data = json.loads(CONFIG_FILE.read_text(encoding="utf-8"))
            if isinstance(data, dict):
                return data
        except Exception:
            pass
    return {}


def update_config_dict(**kwargs):
    try:
        data = load_config_dict()
        data.update(kwargs)
        CONFIG_FILE.write_text(json.dumps(data, indent=2, ensure_ascii=False), encoding="utf-8")
    except Exception as e:
        log(f"update_config_dict error: {e}")


def load_saved_transparency() -> int:
    data = load_config_dict()
    if "transparency" in data:
        return clamp_transparency(data["transparency"])
    return DEFAULT_TRANSPARENCY


def load_max_images_per_md() -> int:
    data = load_config_dict()
    if "max_images_per_md" in data:
        return clamp_max_images(data["max_images_per_md"])
    return DEFAULT_MAX_IMAGES_PER_MD


def load_pause_lens_upload() -> bool:
    data = load_config_dict()
    return bool(data.get("pause_lens_upload", False))


def save_pause_lens_upload(paused: bool):
    update_config_dict(pause_lens_upload=bool(paused))


def _get_known_folder_path(
    d1: int, d2: int, d3: int, d4: tuple[int, ...], fallback_name: str
) -> Path:
    """Resolve a Windows Known Folder via SHGetKnownFolderPath, with Path.home() fallback."""
    try:
        class GUID(ctypes.Structure):
            _fields_ = [
                ("Data1", wintypes.DWORD),
                ("Data2", wintypes.WORD),
                ("Data3", wintypes.WORD),
                ("Data4", wintypes.BYTE * 8),
            ]

        folder_id = GUID(d1, d2, d3, (wintypes.BYTE * 8)(*d4))
        p_path = ctypes.c_wchar_p()
        shell32 = ctypes.WinDLL("shell32", use_last_error=True)
        ole32 = ctypes.WinDLL("ole32", use_last_error=True)
        shell32.SHGetKnownFolderPath.argtypes = [
            ctypes.POINTER(GUID), wintypes.DWORD, wintypes.HANDLE, ctypes.POINTER(wintypes.c_wchar_p)
        ]
        shell32.SHGetKnownFolderPath.restype = ctypes.HRESULT
        ole32.CoTaskMemFree.argtypes = [wintypes.LPVOID]
        ole32.CoTaskMemFree.restype = None

        hr = shell32.SHGetKnownFolderPath(ctypes.byref(folder_id), 0, None, ctypes.byref(p_path))
        if hr == 0 and p_path.value:
            res = Path(p_path.value)
            ole32.CoTaskMemFree(p_path)
            res.mkdir(parents=True, exist_ok=True)
            return res
    except Exception:
        pass

    fallback = Path.home() / fallback_name
    fallback.mkdir(parents=True, exist_ok=True)
    return fallback


def get_pictures_dir() -> Path:
    """Resolve Windows system Pictures directory (FOLDERID_Pictures)."""
    return _get_known_folder_path(
        0x33E28130, 0x4E1E, 0x4676, (0x83, 0x5A, 0x98, 0x39, 0x5C, 0x3B, 0xC3, 0xBB), "Pictures"
    )


def get_desktop_dir() -> Path:
    """Resolve Windows system Desktop directory (FOLDERID_Desktop)."""
    return _get_known_folder_path(
        0xB4BFCC3A, 0xDB2C, 0x424C, (0xB0, 0x29, 0x7F, 0xE9, 0x9A, 0x87, 0xC6, 0x41), "Desktop"
    )


def load_capture_root_dir_raw() -> str:
    data = load_config_dict()
    val = data.get("capture_root_dir", "")
    return str(val).strip() if val else ""


def get_capture_root_dir() -> Path:
    raw = load_capture_root_dir_raw()
    if raw:
        try:
            p = Path(raw)
            if p.is_dir():
                return p
            p.mkdir(parents=True, exist_ok=True)
            return p
        except Exception:
            pass
    return get_pictures_dir()


def save_capture_root_dir(path_str: str):
    update_config_dict(capture_root_dir=str(path_str).strip())


def load_custom_folder_name() -> str:
    data = load_config_dict()
    val = data.get("custom_folder_name", "")
    return sanitize_folder_name(val)


def save_custom_folder_name(folder_name: str):
    update_config_dict(custom_folder_name=sanitize_folder_name(folder_name))


def load_recent_capture_dirs() -> list[str]:
    data = load_config_dict()
    raw = data.get("recent_capture_dirs", [])
    if not isinstance(raw, list):
        return []
    out = []
    seen = set()
    for item in raw:
        s = str(item).strip()
        if not s:
            continue
        norm = os.path.normcase(os.path.normpath(s))
        if norm not in seen:
            seen.add(norm)
            out.append(s)
    return out[:MAX_RECENT_DIRS]


def record_recent_capture_dir(dir_path: Path):
    try:
        target = str(dir_path.resolve())
        norm_target = os.path.normcase(os.path.normpath(target))
        existing = load_recent_capture_dirs()
        new_list = [target]
        for item in existing:
            if os.path.normcase(os.path.normpath(item)) != norm_target:
                new_list.append(item)
        update_config_dict(recent_capture_dirs=new_list[:MAX_RECENT_DIRS])
    except Exception as e:
        log(f"record_recent_capture_dir error: {e}")


def load_active_capture_dir() -> Path | None:
    """
    Load active capture archive directory full path.
    Backward-compatible with legacy 'active_capture_folder' key.
    """
    data = load_config_dict()
    raw_full = str(data.get("active_capture_dir", "") or "").strip()
    if raw_full:
        try:
            return Path(raw_full)
        except Exception:
            pass

    legacy_name = str(data.get("active_capture_folder", "") or "").strip()
    if legacy_name:
        cand = get_pictures_dir() / legacy_name
        if cand.is_dir():
            return cand
    return None


def save_active_capture_dir(dir_path: Path | None, record_recent: bool = True):
    if dir_path is None:
        update_config_dict(active_capture_dir="", active_capture_folder="")
        return
    full_str = str(dir_path)
    update_config_dict(active_capture_dir=full_str, active_capture_folder=dir_path.name)
    if record_recent and dir_path.is_dir():
        record_recent_capture_dir(dir_path)


def reset_capture_defaults_plan_a():
    """
    Plan A Reset:
      - Restore root dir -> Pictures
      - Restore custom folder name -> empty (timestamp default)
      - Restore max images per folder -> DEFAULT_MAX_IMAGES_PER_MD (50)
      - Reset active capture dir -> empty (next capture creates default folder)
      - Preserve transparency & recent_capture_dirs!
    """
    update_config_dict(
        capture_root_dir="",
        custom_folder_name="",
        max_images_per_md=DEFAULT_MAX_IMAGES_PER_MD,
        active_capture_dir="",
        active_capture_folder="",
    )


def get_archive_md_path(archive_dir: Path) -> Path:
    """
    Markdown file name matches folder name (<folder_name>.md).
    Falls back to legacy archive.md when reading older folders.
    """
    named_md = archive_dir / f"{archive_dir.name}.md"
    if named_md.is_file():
        return named_md
    legacy_md = archive_dir / "archive.md"
    if legacy_md.is_file():
        return legacy_md
    return named_md


def count_images_in_archive(archive_dir: Path | None) -> int:
    """Real-time image count inside <archive_dir>/photo/."""
    if archive_dir is None:
        return 0
    try:
        photo_dir = archive_dir / "photo"
        if not photo_dir.is_dir():
            return 0
        count = 0
        with os.scandir(photo_dir) as it:
            for entry in it:
                if entry.is_file():
                    _, ext = os.path.splitext(entry.name)
                    if ext.lower() in IMAGE_EXTENSIONS:
                        count += 1
        return count
    except Exception:
        return 0


def extract_markdown_table_rows(md_path: Path) -> list[str]:
    if not md_path.is_file():
        return []
    rows = []
    try:
        for line in md_path.read_text(encoding="utf-8", errors="ignore").splitlines():
            stripped = line.strip()
            if MD_TABLE_ROW_RE.match(stripped):
                rows.append(stripped)
    except Exception as e:
        log(f"extract_markdown_table_rows error: {e}")
    return rows


def allocate_next_folder_path(root_dir: Path, custom_base: str = "") -> Path:
    """
    Allocate next available folder path in root_dir:
      - Custom base: <base>, <base>_2, <base>_3, ...
      - Default: photos-archive-YY-MMDD-HHMM, _2, _3, ...
    """
    root_dir.mkdir(parents=True, exist_ok=True)
    clean_base = sanitize_folder_name(custom_base)
    base_name = clean_base if clean_base else time.strftime("photos-archive-%y-%m%d-%H%M")

    cand = root_dir / base_name
    if not cand.exists():
        return cand

    idx = 2
    while True:
        numbered = root_dir / f"{base_name}_{idx}"
        if not numbered.exists():
            return numbered
        idx += 1


def find_or_prepare_custom_named_dir(root_dir: Path, custom_name: str, max_limit: int) -> Path:
    """
    Resolve target path when a custom folder name is active:
      - Reuse <name> (or <name>_2...) if it exists and is under max_limit
      - Otherwise prepare the next unused slot.
    """
    clean_base = sanitize_folder_name(custom_name)
    if not clean_base:
        return allocate_next_folder_path(root_dir, "")

    first = root_dir / clean_base
    if not first.exists() or count_images_in_archive(first) < max_limit:
        return first

    idx = 2
    while True:
        cand = root_dir / f"{clean_base}_{idx}"
        if not cand.exists() or count_images_in_archive(cand) < max_limit:
            return cand
        idx += 1


def get_active_capture_status() -> dict:
    """Return unified real-time status dict for the active capture target."""
    limit = load_max_images_per_md()
    root_dir = get_capture_root_dir()
    custom_name = load_custom_folder_name()
    active_dir = load_active_capture_dir()

    if active_dir is not None:
        exists = active_dir.is_dir()
        cnt = count_images_in_archive(active_dir) if exists else 0
        if not exists and not custom_name:
            return {
                "dir_path": None,
                "display_name": "默认时间戳(待创建)",
                "full_path": str(root_dir),
                "count": 0,
                "limit": limit,
                "exists": False,
                "root_dir": root_dir,
                "custom_name": custom_name,
            }
        return {
            "dir_path": active_dir,
            "display_name": active_dir.name,
            "full_path": str(active_dir),
            "count": cnt,
            "limit": limit,
            "exists": exists,
            "root_dir": root_dir,
            "custom_name": custom_name,
        }

    if custom_name:
        target = find_or_prepare_custom_named_dir(root_dir, custom_name, limit)
        exists = target.is_dir()
        cnt = count_images_in_archive(target) if exists else 0
        return {
            "dir_path": target,
            "display_name": target.name,
            "full_path": str(target),
            "count": cnt,
            "limit": limit,
            "exists": exists,
            "root_dir": root_dir,
            "custom_name": custom_name,
        }

    return {
        "dir_path": None,
        "display_name": "默认时间戳(待创建)",
        "full_path": str(root_dir),
        "count": 0,
        "limit": limit,
        "exists": False,
        "root_dir": root_dir,
        "custom_name": "",
    }


def list_archive_folders_in_root(root_dir: Path, max_items: int = 12) -> list[Path]:
    """Discover existing archive folders under root_dir, sorted by latest modification time."""
    results = []
    if not root_dir.is_dir():
        return results
    try:
        with os.scandir(root_dir) as it:
            for entry in it:
                if not entry.is_dir():
                    continue
                p = Path(entry.path)
                has_photo = (p / "photo").is_dir()
                has_md = (p / f"{p.name}.md").is_file() or (p / "archive.md").is_file()
                if has_photo or has_md:
                    try:
                        mtime = entry.stat().st_mtime
                    except Exception:
                        mtime = 0.0
                    results.append((mtime, p))
        results.sort(key=lambda x: x[0], reverse=True)
    except Exception as e:
        log(f"list_archive_folders_in_root error: {e}")
    return [p for _, p in results[:max_items]]


# ==============================================================================
# 3. Win32 API Bindings, Single-Instance Guard & Chrome Standalone Window Launcher
# ==============================================================================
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


# ==============================================================================
# 4. Image Normalization, Dynamic JPEG Compression & Archive Manager
# ==============================================================================
def normalize_pil_rgb(im):
    if im.mode in ("RGBA", "LA", "P"):
        bg = Image.new("RGB", im.size, (255, 255, 255))
        if im.mode == "P":
            im = im.convert("RGBA")
        mask = im.split()[-1] if im.mode in ("RGBA", "LA") else None
        bg.paste(im, mask=mask)
        return bg
    elif im.mode != "RGB":
        return im.convert("RGB")
    return im.copy()


def compress_pil_to_jpeg_file(im, out_path: Path, max_bytes: int = MAX_BYTES) -> Path:
    work_im = normalize_pil_rgb(im)
    orig_w, orig_h = work_im.size
    quality = 92
    scale = 1.0

    data = b""
    for _ in range(14):
        cur_w = max(300, int(orig_w * scale))
        cur_h = max(300, int(orig_h * scale))
        resized = work_im.resize((cur_w, cur_h), Image.Resampling.LANCZOS) if scale < 0.99 else work_im
        buf = io.BytesIO()
        resized.save(buf, format="JPEG", quality=quality, optimize=True)
        data = buf.getvalue()

        if len(data) < max_bytes or (quality <= 45 and scale <= 0.4):
            out_path.write_bytes(data)
            return out_path

        if quality > 62:
            quality -= 6
        else:
            scale *= 0.85
            quality = 86

    if data:
        out_path.write_bytes(data)
    return out_path


def compress_image_if_needed(orig_path: Path, max_bytes: int = MAX_BYTES) -> tuple[Path, bool]:
    if not orig_path.is_file():
        return orig_path, False

    if orig_path.stat().st_size < max_bytes:
        return orig_path, False

    cache_dir = Path(tempfile.gettempdir()) / "lens_compressed_cache"
    cache_dir.mkdir(parents=True, exist_ok=True)
    out_path = cache_dir / f"lens_upload_{orig_path.stem}.jpg"

    if HAS_PIL:
        try:
            with Image.open(orig_path) as im:
                return compress_pil_to_jpeg_file(im, out_path, max_bytes), True
        except Exception as e:
            log(f"Pillow compress failed: {e}")

    return orig_path, False


def set_clipboard_image_clean(image_path: Path) -> bool:
    """Write clean PNG + CF_DIB image data to Windows clipboard. MUST run on Qt main thread."""
    abs_path = str(image_path.resolve())
    try:
        qimg = QImage(abs_path)
        if qimg.isNull() and HAS_PIL:
            with Image.open(image_path) as im:
                rgb = normalize_pil_rgb(im)
                w, h = rgb.size
                raw = rgb.tobytes("raw", "RGB")
                qimg = QImage(raw, w, h, w * 3, IMG_FORMAT_RGB888).copy()

        if qimg.isNull():
            log(f"set_clipboard_image_clean failed: could not load {abs_path}")
            return False

        cb = QApplication.clipboard()
        cb.clear()
        cb.setImage(qimg)
        QApplication.processEvents()

        return not cb.image().isNull()
    except Exception as e:
        log(f"set_clipboard_image_clean error: {e}")
    return False


def compress_clipboard_or_path_on_main(target_path_str: str = "", max_bytes: int = MAX_BYTES) -> tuple[bool, str, str]:
    """
    Compress target file or current clipboard image if >= max_bytes,
    then write clean bitmap back to Windows clipboard. MUST run on Qt main thread.
    """
    cache_dir = Path(tempfile.gettempdir()) / "lens_compressed_cache"
    cache_dir.mkdir(parents=True, exist_ok=True)

    if target_path_str:
        p = Path(target_path_str)
        if p.is_file():
            final_p, compressed = compress_image_if_needed(p, max_bytes)
            if set_clipboard_image_clean(final_p):
                sz = format_bytes_human(final_p.stat().st_size)
                return True, ("COMPRESSED" if compressed else "ORIGINAL"), sz
            return False, "", ""

    if HAS_PIL:
        try:
            clip_obj = ImageGrab.grabclipboard()
            if isinstance(clip_obj, list):
                for raw_item in clip_obj:
                    cand = Path(str(raw_item))
                    if cand.is_file() and cand.suffix.lower() in IMAGE_EXTENSIONS:
                        final_p, compressed = compress_image_if_needed(cand, max_bytes)
                        if set_clipboard_image_clean(final_p):
                            sz = format_bytes_human(final_p.stat().st_size)
                            return True, ("COMPRESSED" if compressed else "ORIGINAL"), sz
                        return False, "", ""
            elif isinstance(clip_obj, Image.Image):
                rgb = normalize_pil_rgb(clip_obj)
                png_buf = io.BytesIO()
                rgb.save(png_buf, format="PNG")
                orig_len = len(png_buf.getvalue())
                if orig_len < max_bytes:
                    tmp_png = cache_dir / "lens_clip_orig.png"
                    tmp_png.write_bytes(png_buf.getvalue())
                    if set_clipboard_image_clean(tmp_png):
                        return True, "ORIGINAL", format_bytes_human(orig_len)
                else:
                    tmp_jpg = cache_dir / "lens_clip_compressed.jpg"
                    out_p = compress_pil_to_jpeg_file(rgb, tmp_jpg, max_bytes)
                    if set_clipboard_image_clean(out_p):
                        return True, "COMPRESSED", format_bytes_human(out_p.stat().st_size)
        except Exception as e:
            log(f"compress_clipboard_or_path_on_main PIL warning: {e}")

    try:
        cb = QApplication.clipboard()
        qimg = cb.image()
        if not qimg.isNull():
            tmp_png = cache_dir / "lens_qt_clip.png"
            if qimg.save(str(tmp_png), "PNG") and tmp_png.is_file():
                final_p, compressed = compress_image_if_needed(tmp_png, max_bytes)
                if set_clipboard_image_clean(final_p):
                    sz = format_bytes_human(final_p.stat().st_size)
                    return True, ("COMPRESSED" if compressed else "ORIGINAL"), sz
    except Exception as e:
        log(f"compress_clipboard_or_path_on_main Qt fallback warning: {e}")

    return False, "", ""


class ArchiveManager:
    def create_new_capture_folder(
        self,
        root_override: Path | None = None,
        base_override: str | None = None,
    ) -> Path:
        """
        Create a fresh capture archive folder using custom folder name (auto _2, _3...)
        or default timestamp naming inside root_dir, and persist as active capture dir.
        """
        root_dir = root_override if root_override is not None else get_capture_root_dir()
        base_name = base_override if base_override is not None else load_custom_folder_name()
        archive_dir = allocate_next_folder_path(root_dir, base_name)
        archive_dir.mkdir(parents=True, exist_ok=True)
        (archive_dir / "photo").mkdir(parents=True, exist_ok=True)
        save_active_capture_dir(archive_dir, record_recent=True)
        return archive_dir

    def resolve_capture_archive_dir(self) -> tuple[Path, list[str], bool]:
        """
        Resolve active archive folder for [1] screenshot capture.
        Auto-rolls over to <base>_2, <base>_3... when image count >= max_limit.
        Returns (archive_dir, existing_md_rows, rolled_over).
        """
        max_limit = load_max_images_per_md()
        root_dir = get_capture_root_dir()
        custom_name = load_custom_folder_name()
        active_dir = load_active_capture_dir()

        if active_dir is not None:
            if active_dir.is_dir():
                cur_img_count = count_images_in_archive(active_dir)
                md_path = get_archive_md_path(active_dir)
                existing_rows = extract_markdown_table_rows(md_path)
                if cur_img_count < max_limit:
                    (active_dir / "photo").mkdir(parents=True, exist_ok=True)
                    return active_dir, existing_rows, False

                rollover_root = active_dir.parent if active_dir.parent.is_dir() else root_dir
                if custom_name and os.path.normcase(str(rollover_root)) == os.path.normcase(str(root_dir)):
                    rollover_base = custom_name
                elif active_dir.name.startswith("photos-archive-"):
                    rollover_root = root_dir
                    rollover_base = custom_name
                else:
                    m = ROLLOVER_SUFFIX_RE.match(active_dir.name)
                    rollover_base = m.group(1) if m else active_dir.name

                new_dir = self.create_new_capture_folder(
                    root_override=rollover_root,
                    base_override=rollover_base,
                )
                return new_dir, [], True
            else:
                if custom_name:
                    active_dir.mkdir(parents=True, exist_ok=True)
                    (active_dir / "photo").mkdir(parents=True, exist_ok=True)
                    save_active_capture_dir(active_dir, record_recent=True)
                    return active_dir, [], False

        if custom_name:
            target = find_or_prepare_custom_named_dir(root_dir, custom_name, max_limit)
            existed = target.is_dir()
            target.mkdir(parents=True, exist_ok=True)
            (target / "photo").mkdir(parents=True, exist_ok=True)
            save_active_capture_dir(target, record_recent=True)
            md_path = get_archive_md_path(target)
            existing_rows = extract_markdown_table_rows(md_path) if existed else []
            return target, existing_rows, False

        new_dir = self.create_new_capture_folder()
        return new_dir, [], False

    def _next_unique_filename(self, photo_dir: Path, base_name: str) -> str:
        stem = Path(base_name).stem
        suffix = Path(base_name).suffix or ".png"
        cand = f"{stem}{suffix}"
        counter = 1
        while (photo_dir / cand).exists():
            cand = f"{stem}_{counter:02d}{suffix}"
            counter += 1
        return cand

    def _next_numeric_capture_filename(self, photo_dir: Path, suffix: str = ".png") -> str:
        """
        Clean sequential numeric filenames without 'screenshot' prefix:
        001.png, 002.png, 003.png, ...
        """
        ext = suffix.lower() if suffix else ".png"
        if not ext.startswith("."):
            ext = "." + ext

        max_num = 0
        try:
            with os.scandir(photo_dir) as it:
                for entry in it:
                    if not entry.is_file():
                        continue
                    stem = Path(entry.name).stem
                    m = NUMERIC_IMG_RE.match(stem) or LEGACY_SCREENSHOT_IMG_RE.match(stem)
                    if m:
                        val = int(m.group(1))
                        if val > max_num:
                            max_num = val
        except Exception:
            pass

        next_idx = max_num + 1
        while (photo_dir / f"{next_idx:03d}{ext}").exists():
            next_idx += 1
        return f"{next_idx:03d}{ext}"

    def process_archive(
        self,
        img_paths: list[Path],
        clip_bitmap=None,
        qimage_capture: QImage | None = None,
        open_markdown: bool = True,
        use_shared_capture_folder: bool = False,
        return_meta: bool = False,
    ):
        rolled_over = False
        if use_shared_capture_folder:
            archive_dir, existing_rows, rolled_over = self.resolve_capture_archive_dir()
            md_path = get_archive_md_path(archive_dir)
        else:
            time_tag = time.strftime("photos-archive-%y-%m%d-%H%M")
            pictures_dir = get_pictures_dir()
            archive_dir = pictures_dir / time_tag
            idx = 1
            while archive_dir.exists():
                archive_dir = pictures_dir / f"{time_tag}_{idx}"
                idx += 1
            archive_dir.mkdir(parents=True, exist_ok=True)
            existing_rows = []
            md_path = archive_dir / "archive.md"

        photo_dir = archive_dir / "photo"
        photo_dir.mkdir(parents=True, exist_ok=True)

        start_index = len(existing_rows) + 1
        copied_items = []

        if qimage_capture is not None and not qimage_capture.isNull():
            fname = (
                self._next_numeric_capture_filename(photo_dir, ".png")
                if use_shared_capture_folder
                else self._next_unique_filename(photo_dir, f"screenshot_{start_index:03d}.png")
            )
            dest_img = photo_dir / fname
            if qimage_capture.save(str(dest_img), "PNG"):
                copied_items.append({"name": fname, "path": dest_img})
        elif clip_bitmap is not None:
            fname = (
                self._next_numeric_capture_filename(photo_dir, ".png")
                if use_shared_capture_folder
                else self._next_unique_filename(photo_dir, f"screenshot_{start_index:03d}.png")
            )
            dest_img = photo_dir / fname
            clip_bitmap.save(dest_img, format="PNG")
            copied_items.append({"name": fname, "path": dest_img})
        else:
            for p in img_paths:
                if p.is_file():
                    fname = (
                        self._next_numeric_capture_filename(photo_dir, p.suffix or ".png")
                        if use_shared_capture_folder
                        else self._next_unique_filename(photo_dir, p.name)
                    )
                    target = photo_dir / fname
                    target.write_bytes(p.read_bytes())
                    copied_items.append({"name": fname, "path": target})

        if not copied_items:
            g_bridge.show_toast_signal.emit("归档失败：未成功处理图像", 2000, "error")
            return ([], archive_dir, rolled_over) if return_meta else []

        now_str = time.strftime("%Y-%m-%d %H:%M:%S")
        total_count = len(existing_rows) + len(copied_items)

        new_rows = []
        for offset, item in enumerate(copied_items):
            row_idx = start_index + offset
            enc_path = urllib.parse.quote(str(item["path"]))
            lens_link = f"http://127.0.0.1:{PORT}/lens?path={enc_path}"
            f_size = item["path"].stat().st_size / 1024.0
            size_str = f"{f_size:.1f} KB" if f_size < 1024 else f"{f_size / 1024:.2f} MB"
            new_rows.append(
                f"| **{row_idx:02d}** | <img src='photo/{item['name']}' width='120'> | `{item['name']}` | {size_str} | [🚀 **Search Lens**]({lens_link}) |"
            )

        all_rows = existing_rows + new_rows

        md = "# 🔍 Google Lens Visual Search Archive\n\n"
        md += f"> **Last Updated**: `{now_str}`  \n"
        md += f"> **Local Archive Directory**: `{archive_dir}`  \n"
        md += f"> **Total Images**: **{total_count}** items\n\n---\n\n"
        md += "| Index | Thumbnail | File Name | Size | Quick Action |\n| :---: | :---: | :--- | :---: | :--- |\n"
        md += "\n".join(all_rows) + "\n"

        md_path.write_text(md, encoding="utf-8")

        if open_markdown:
            try:
                subprocess.Popen(["marktext.exe", str(md_path)])
            except Exception:
                os.startfile(str(md_path))
            g_bridge.show_toast_signal.emit(
                f"已归档 {len(copied_items)} 张图片并在 MarkText 中打开",
                2200,
                "success",
            )

        saved_list = [item["path"] for item in copied_items]
        return (saved_list, archive_dir, rolled_over) if return_meta else saved_list


# ==============================================================================
# 5. Modern Qt UI Components & Tray Badge Renderer
# ==============================================================================
def create_fallback_icon() -> QIcon:
    pix = QPixmap(64, 64)
    pix.fill(COLOR_TRANSPARENT)
    p = QPainter(pix)
    p.setRenderHint(RENDER_AA)
    p.setBrush(QBrush(QColor(PALETTE_BLACK)))
    p.setPen(PEN_NONE)
    p.drawRoundedRect(6, 12, 52, 42, 12, 12)
    p.setBrush(QBrush(QColor(PALETTE_ROSE)))
    p.drawEllipse(20, 21, 24, 24)
    p.setBrush(QBrush(QColor("#FFFFFF")))
    p.drawEllipse(26, 27, 12, 12)
    p.end()
    return QIcon(pix)


def resolve_tray_icon() -> QIcon:
    candidates = [
        SCRIPT_DIR / "google-lens.png",
        SCRIPT_DIR / "google_lens.png",
        HOTKEY_ROOT_DIR / "Z-Resources" / "photo" / "google-lens.png",
        HOTKEY_ROOT_DIR / "Z-Resources" / "photo" / "google_lens.png",
        PROJECT_DIR / "Z-Resources" / "photo" / "google-lens.png",
        PROJECT_DIR / "Z-Resources" / "photo" / "google_lens.png",
    ]
    for p in candidates:
        if p.is_file():
            ic = QIcon(str(p))
            if not ic.isNull():
                return ic
    return create_fallback_icon()


def make_grayscale_icon(base_icon: QIcon) -> QIcon:
    """Convert base_icon to a crisp grayscale QIcon while preserving alpha."""
    size = 64
    base_pix = base_icon.pixmap(size, size)
    if base_pix.isNull():
        return base_icon

    gray_img = (
        base_pix.toImage()
        .convertToFormat(IMG_FORMAT_GRAYSCALE8)
        .convertToFormat(IMG_FORMAT_ARGB32)
    )
    canvas = QPixmap(size, size)
    canvas.fill(COLOR_TRANSPARENT)

    painter = QPainter(canvas)
    painter.setRenderHint(RENDER_AA, True)
    painter.setRenderHint(RENDER_SMOOTH, True)
    painter.setCompositionMode(COMP_SOURCE_OVER)
    painter.drawImage(0, 0, gray_img)
    painter.setCompositionMode(COMP_DEST_IN)
    painter.drawPixmap(0, 0, size, size, base_pix)
    painter.end()
    return QIcon(canvas)


def render_badged_tray_icon(base_icon: QIcon, count: int, limit: int) -> QIcon:
    """
    Overlay a crisp high-contrast numeric badge onto the bottom-right of the tray icon.
    Returns clean base icon when count <= 0.
    """
    if count <= 0:
        return base_icon

    size = 64
    canvas = QPixmap(size, size)
    canvas.fill(COLOR_TRANSPARENT)

    painter = QPainter(canvas)
    painter.setRenderHint(RENDER_AA, True)
    painter.setRenderHint(RENDER_TEXT_AA, True)
    painter.setRenderHint(RENDER_SMOOTH, True)

    base_pix = base_icon.pixmap(size, size)
    if not base_pix.isNull():
        painter.drawPixmap(0, 0, size, size, base_pix)

    text = "999+" if count > 999 else str(count)
    n_chars = len(text)

    if n_chars == 1:
        badge_w, badge_h, font_px = 34, 34, 23
    elif n_chars == 2:
        badge_w, badge_h, font_px = 42, 34, 21
    elif n_chars == 3:
        badge_w, badge_h, font_px = 52, 32, 17
    else:
        badge_w, badge_h, font_px = 58, 30, 14

    margin = 1.5
    rect = QRectF(size - badge_w - margin, size - badge_h - margin, badge_w, badge_h)

    bg_color = QColor("#EA580C") if count >= limit else QColor(PALETTE_ROSE)
    painter.setBrush(QBrush(bg_color))
    painter.setPen(QPen(QColor("#FFFFFF"), 2.5))
    painter.drawRoundedRect(rect, badge_h / 2.0, badge_h / 2.0)

    font = QFont()
    font.setFamilies(["Segoe UI", "Arial", "Consolas"])
    font.setPixelSize(font_px)
    font.setBold(True)
    painter.setFont(font)
    painter.setPen(QPen(QColor("#FFFFFF")))
    painter.drawText(rect, ALIGN_CENTER, text)
    painter.end()

    return QIcon(canvas)


class ModernToastWidget(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowFlags(FLAG_FRAMELESS_TOOL)
        self.setAttribute(WA_TRANSLUCENT)
        self.setAttribute(WA_SHOW_NO_ACTIVATE)

        self.layout_outer = QVBoxLayout(self)
        self.layout_outer.setContentsMargins(12, 12, 12, 12)

        self.card = QWidget(self)
        self.card.setObjectName("toastCard")
        self.card_layout = QHBoxLayout(self.card)
        self.card_layout.setContentsMargins(14, 9, 16, 9)
        self.card_layout.setSpacing(8)

        self.badge_label = QLabel(self.card)
        self.badge_label.setFont(make_ui_font(8.5, bold=True))

        self.text_label = QLabel(self.card)
        self.text_label.setFont(make_ui_font(9, bold=True))
        self.text_label.setWordWrap(False)

        self.card_layout.addWidget(self.badge_label)
        self.card_layout.addWidget(self.text_label)
        self.layout_outer.addWidget(self.card)

        shadow = QGraphicsDropShadowEffect(self)
        shadow.setBlurRadius(22)
        shadow.setColor(QColor(24, 24, 27, 45))
        shadow.setOffset(0, 5)
        self.card.setGraphicsEffect(shadow)

        self.timer = QTimer(self)
        self.timer.setSingleShot(True)
        self.timer.timeout.connect(self.hide)

    def display_center(self, text: str, duration_ms: int = 3000, tip_type: str = "info"):
        self.display(text, duration_ms, tip_type, center=True)

    def display(self, text: str, duration_ms: int = 1600, tip_type: str = "info", center: bool = False):
        try:
            self.timer.stop()

            if tip_type == "pause":
                accent = "#71717A"
                pill_bg = "#F4F4F5"
                tag = "PAUSE"
            elif tip_type == "success" or "成功" in text or "已" in text:
                accent = PALETTE_ORANGE
                pill_bg = "rgba(194, 65, 12, 24)"
                tag = "OK"
            elif tip_type == "error" or "失败" in text or "取消" in text:
                accent = PALETTE_ROSE
                pill_bg = "rgba(225, 29, 72, 24)"
                tag = "!"
            else:
                accent = PALETTE_BLACK
                pill_bg = "#F4F4F5"
                tag = "LENS"

            self.card.setStyleSheet(f"""
                QWidget#toastCard {{
                    {FONT_STYLE_BASE}
                    background-color: #FFFFFF;
                    border: 1px solid #E4E4E7;
                    border-radius: 10px;
                }}
            """)
            self.badge_label.setStyleSheet(
                f"{FONT_STYLE_BASE} color: {accent}; background: {pill_bg}; "
                f"border-radius: 5px; padding: 2px 6px;"
            )
            self.badge_label.setText(tag)
            self.text_label.setStyleSheet(f"{FONT_STYLE_BASE} color: {PALETTE_BLACK};")
            self.text_label.setText(text)

            self.adjustSize()

            cursor_pos = QCursor.pos()
            sc = QApplication.screenAt(cursor_pos) or QApplication.primaryScreen()
            if sc is not None:
                screen = sc.availableGeometry()
                if center:
                    target_x = screen.center().x() - self.width() // 2
                    target_y = screen.center().y() - self.height() // 2
                else:
                    target_x = cursor_pos.x() + 16
                    target_y = cursor_pos.y() + 16

                    if target_x + self.width() > screen.right():
                        target_x = cursor_pos.x() - self.width() - 8
                    if target_y + self.height() > screen.bottom():
                        target_y = cursor_pos.y() - self.height() - 8

                self.move(target_x, target_y)

            self.show()
            self.timer.start(max(800, duration_ms))
        except Exception as e:
            log(f"ModernToastWidget.display error: {e}")


class BatchLensMenuDialog(QWidget):
    CARD_BTN_WIDTH = 336

    def __init__(self, main_app):
        super().__init__()
        self.main_app = main_app
        self.context_data = {}
        self.transparency = load_saved_transparency()
        self.max_images_per_md = load_max_images_per_md()
        self.is_setting_open = False
        self.is_file_dialog_open = False
        self.is_popup_menu_open = False
        self._is_dragging = False
        self._drag_offset = None
        self._prev_mouse_down = False
        self._last_live_signature = None

        self.setWindowFlags(FLAG_FRAMELESS_TOOL)
        self.setAttribute(WA_TRANSLUCENT)
        self.setMouseTracking(True)

        self.save_config_timer = QTimer(self)
        self.save_config_timer.setSingleShot(True)
        self.save_config_timer.timeout.connect(self._flush_saved_settings)

        self.outside_click_timer = QTimer(self)
        self.outside_click_timer.setInterval(35)
        self.outside_click_timer.timeout.connect(self._check_outside_click)

        self.live_refresh_timer = QTimer(self)
        self.live_refresh_timer.setInterval(900)
        self.live_refresh_timer.timeout.connect(self._poll_live_target_count)

        self.init_ui()
        self.apply_transparency_theme(self.transparency, save=False)
        self.refresh_active_folder_badge(force_tray=True)
        QApplication.instance().installEventFilter(self)

    def _flush_saved_settings(self):
        update_config_dict(
            transparency=clamp_transparency(self.transparency),
            max_images_per_md=clamp_max_images(self.max_images_per_md),
        )

    def init_ui(self):
        self.layout_outer = QVBoxLayout(self)
        self.layout_outer.setContentsMargins(12, 12, 12, 12)

        self.card = QWidget(self)
        self.card.setObjectName("menuCard")
        self.card.setMouseTracking(True)

        self.shadow = QGraphicsDropShadowEffect(self)
        self.shadow.setBlurRadius(26)
        self.shadow.setColor(QColor(24, 24, 27, 48))
        self.shadow.setOffset(0, 6)
        self.card.setGraphicsEffect(self.shadow)

        self.card_layout = QVBoxLayout(self.card)
        self.card_layout.setContentsMargins(14, 12, 14, 12)
        self.card_layout.setSpacing(7)

        self.header_bar = QWidget(self.card)
        self.header_bar.setCursor(CURSOR_SIZEALL)
        header_layout = QHBoxLayout(self.header_bar)
        header_layout.setContentsMargins(2, 0, 2, 0)
        header_layout.setSpacing(6)

        self.badge_lbl = QLabel("Google Lens", self.header_bar)
        self.badge_lbl.setFont(make_ui_font(8.5, bold=True))

        self.dir_label = QLabel("Pictures", self.header_bar)
        self.dir_label.setFont(make_ui_font(8, bold=False))

        self.setting_btn = QPushButton("setting", self.header_bar)
        self.setting_btn.setCursor(CURSOR_POINTER)
        self.setting_btn.setToolTip("Setting (透明度 / 上限 / 保存目录与命名 / 还原默认)")
        self.setting_btn.setFont(make_ui_font(8, bold=True))
        self.setting_btn.clicked.connect(self.toggle_setting_panel)

        self.close_x_btn = QPushButton("×", self.header_bar)
        self.close_x_btn.setFixedSize(24, 24)
        self.close_x_btn.setCursor(CURSOR_POINTER)
        self.close_x_btn.setToolTip("Close (Esc)")
        self.close_x_btn.setFont(make_ui_font(12, bold=True))
        self.close_x_btn.clicked.connect(self.hide)

        header_layout.addWidget(self.badge_lbl)
        header_layout.addWidget(self.dir_label)
        header_layout.addStretch(1)
        header_layout.addWidget(self.setting_btn)
        header_layout.addWidget(self.close_x_btn)
        self.card_layout.addWidget(self.header_bar)

        self.setting_panel = QFrame(self.card)
        self.setting_panel.setObjectName("settingPanel")
        self.setting_panel.setFixedWidth(self.CARD_BTN_WIDTH)
        self.setting_panel.setVisible(False)
        cp_layout = QVBoxLayout(self.setting_panel)
        cp_layout.setContentsMargins(10, 8, 10, 9)
        cp_layout.setSpacing(6)

        cp_top = QHBoxLayout()
        cp_top.setContentsMargins(0, 0, 0, 0)
        cp_top.setSpacing(6)

        self.cp_title_lbl = QLabel("Setting · 透明度", self.setting_panel)
        self.cp_title_lbl.setFont(make_ui_font(8, bold=True))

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
        preset_row.setSpacing(4)
        presets = [
            ("0%白", 0),
            ("20%", 20),
            ("40%", 40),
            ("70%", 70),
            ("95%", 95),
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

        self.cp_divider = QFrame(self.setting_panel)
        self.cp_divider.setFixedHeight(1)
        cp_layout.addWidget(self.cp_divider)

        limit_top = QHBoxLayout()
        limit_top.setContentsMargins(0, 0, 0, 0)
        limit_top.setSpacing(6)

        self.limit_title_lbl = QLabel("单文件夹图片上限", self.setting_panel)
        self.limit_title_lbl.setFont(make_ui_font(8, bold=True))

        self.limit_val_lbl = QLabel("", self.setting_panel)
        self.limit_val_lbl.setFont(make_ui_font(8, bold=True))

        limit_top.addWidget(self.limit_title_lbl)
        limit_top.addStretch(1)
        limit_top.addWidget(self.limit_val_lbl)
        cp_layout.addLayout(limit_top)

        limit_ctrl_row = QHBoxLayout()
        limit_ctrl_row.setContentsMargins(0, 0, 0, 0)
        limit_ctrl_row.setSpacing(4)

        self.max_img_spin = QSpinBox(self.setting_panel)
        self.max_img_spin.setRange(1, 9999)
        self.max_img_spin.setSingleStep(5)
        self.max_img_spin.setSuffix(" 张")
        self.max_img_spin.setValue(self.max_images_per_md)
        self.max_img_spin.setFont(make_ui_font(8, bold=True))
        self.max_img_spin.setFixedWidth(84)
        self.max_img_spin.valueChanged.connect(self.on_max_images_changed)
        limit_ctrl_row.addWidget(self.max_img_spin)

        self.limit_preset_buttons = []
        for count_val in (20, 50, 100, 200):
            l_btn = QPushButton(f"{count_val}", self.setting_panel)
            l_btn.setCursor(CURSOR_POINTER)
            l_btn.setFont(make_ui_font(7.5, bold=True))
            l_btn.clicked.connect(lambda checked=False, v=count_val: self.set_max_images_from_preset(v))
            limit_ctrl_row.addWidget(l_btn)
            self.limit_preset_buttons.append((l_btn, count_val))

        cp_layout.addLayout(limit_ctrl_row)

        self.cp_divider2 = QFrame(self.setting_panel)
        self.cp_divider2.setFixedHeight(1)
        cp_layout.addWidget(self.cp_divider2)

        save_top = QHBoxLayout()
        save_top.setContentsMargins(0, 0, 0, 0)
        save_top.setSpacing(6)

        self.save_title_lbl = QLabel("截图保存目录与命名", self.setting_panel)
        self.save_title_lbl.setFont(make_ui_font(8, bold=True))

        self.reset_default_btn = QPushButton("还原默认", self.setting_panel)
        self.reset_default_btn.setCursor(CURSOR_POINTER)
        self.reset_default_btn.setToolTip("一键还原默认保存位置、目录名和上限（保留透明度与历史目录）")
        self.reset_default_btn.setFont(make_ui_font(7.5, bold=True))
        self.reset_default_btn.clicked.connect(self.act_reset_defaults)

        save_top.addWidget(self.save_title_lbl)
        save_top.addStretch(1)
        save_top.addWidget(self.reset_default_btn)
        cp_layout.addLayout(save_top)

        root_row = QHBoxLayout()
        root_row.setContentsMargins(0, 0, 0, 0)
        root_row.setSpacing(5)

        self.root_tag_lbl = QLabel("父目录", self.setting_panel)
        self.root_tag_lbl.setFont(make_ui_font(7.5, bold=False))
        self.root_tag_lbl.setFixedWidth(40)

        self.root_path_lbl = QLabel("", self.setting_panel)
        self.root_path_lbl.setFont(make_ui_font(7.5, bold=False))

        self.browse_root_btn = QPushButton("浏览", self.setting_panel)
        self.browse_root_btn.setCursor(CURSOR_POINTER)
        self.browse_root_btn.setToolTip("选择截图归档的自定义父目录")
        self.browse_root_btn.setFont(make_ui_font(7.5, bold=True))
        self.browse_root_btn.clicked.connect(self.act_choose_root_dir)

        root_row.addWidget(self.root_tag_lbl)
        root_row.addWidget(self.root_path_lbl, 1)
        root_row.addWidget(self.browse_root_btn)
        cp_layout.addLayout(root_row)

        name_row = QHBoxLayout()
        name_row.setContentsMargins(0, 0, 0, 0)
        name_row.setSpacing(5)

        self.name_tag_lbl = QLabel("目录名", self.setting_panel)
        self.name_tag_lbl.setFont(make_ui_font(7.5, bold=False))
        self.name_tag_lbl.setFixedWidth(40)

        self.custom_name_edit = QLineEdit(self.setting_panel)
        self.custom_name_edit.setPlaceholderText("留空=默认时间戳 (满额自动 _2)")
        self.custom_name_edit.setFont(make_ui_font(7.8, bold=False))
        self.custom_name_edit.setText(load_custom_folder_name())
        self.custom_name_edit.returnPressed.connect(self.act_apply_custom_folder_name)

        self.apply_name_btn = QPushButton("应用", self.setting_panel)
        self.apply_name_btn.setCursor(CURSOR_POINTER)
        self.apply_name_btn.setToolTip("应用自定义归档文件夹名（Markdown 自动同名）")
        self.apply_name_btn.setFont(make_ui_font(7.5, bold=True))
        self.apply_name_btn.clicked.connect(self.act_apply_custom_folder_name)

        name_row.addWidget(self.name_tag_lbl)
        name_row.addWidget(self.custom_name_edit, 1)
        name_row.addWidget(self.apply_name_btn)
        cp_layout.addLayout(name_row)

        active_row = QHBoxLayout()
        active_row.setContentsMargins(0, 0, 0, 0)
        active_row.setSpacing(5)

        self.active_folder_lbl = QLabel("", self.setting_panel)
        self.active_folder_lbl.setFont(make_ui_font(7.5, bold=False))

        self.setting_switch_btn = QPushButton("切换", self.setting_panel)
        self.setting_switch_btn.setCursor(CURSOR_POINTER)
        self.setting_switch_btn.setToolTip("切换已有保存目录或选择任意文件夹")
        self.setting_switch_btn.setFont(make_ui_font(7.5, bold=True))
        self.setting_switch_btn.clicked.connect(lambda: self.show_switch_location_menu(self.setting_switch_btn))

        self.new_folder_btn = QPushButton("新建目录", self.setting_panel)
        self.new_folder_btn.setCursor(CURSOR_POINTER)
        self.new_folder_btn.setToolTip("立即创建新的截图归档文件夹（同名自动顺延 _2）")
        self.new_folder_btn.setFont(make_ui_font(7.5, bold=True))
        self.new_folder_btn.clicked.connect(self.act_force_new_capture_folder)

        active_row.addWidget(self.active_folder_lbl, 1)
        active_row.addWidget(self.setting_switch_btn)
        active_row.addWidget(self.new_folder_btn)
        cp_layout.addLayout(active_row)

        self.card_layout.addWidget(self.setting_panel)

        self.btn_capture = QPushButton("[1] 截图并立即上传 (Alt+;)  ↗", self.card)
        self.btn_capture.setFixedWidth(self.CARD_BTN_WIDTH)
        self.btn_capture.setCursor(CURSOR_POINTER)
        self.btn_capture.setFont(make_ui_font(9, bold=True))
        self.card_layout.addWidget(self.btn_capture)

        self.target_bar = QFrame(self.card)
        self.target_bar.setObjectName("targetBar")
        self.target_bar.setFixedWidth(self.CARD_BTN_WIDTH)
        tb_layout = QHBoxLayout(self.target_bar)
        tb_layout.setContentsMargins(9, 5, 7, 5)
        tb_layout.setSpacing(6)

        self.target_name_lbl = QLabel("", self.target_bar)
        self.target_name_lbl.setFont(make_ui_font(7.8, bold=False))

        self.target_count_lbl = QLabel("0/50", self.target_bar)
        self.target_count_lbl.setFont(make_ui_font(7.8, bold=True))

        self.bar_switch_btn = QPushButton("切换", self.target_bar)
        self.bar_switch_btn.setCursor(CURSOR_POINTER)
        self.bar_switch_btn.setToolTip("切换图片保存位置")
        self.bar_switch_btn.setFont(make_ui_font(7.5, bold=True))
        self.bar_switch_btn.clicked.connect(lambda: self.show_switch_location_menu(self.bar_switch_btn))

        self.bar_open_btn = QPushButton("打开", self.target_bar)
        self.bar_open_btn.setCursor(CURSOR_POINTER)
        self.bar_open_btn.setToolTip("在资源管理器中打开当前截图保存目录")
        self.bar_open_btn.setFont(make_ui_font(7.5, bold=True))
        self.bar_open_btn.clicked.connect(self.act_open_active_folder)

        tb_layout.addWidget(self.target_name_lbl, 1)
        tb_layout.addWidget(self.target_count_lbl)
        tb_layout.addWidget(self.bar_switch_btn)
        tb_layout.addWidget(self.bar_open_btn)
        self.card_layout.addWidget(self.target_bar)

        self.divider = QFrame(self.card)
        self.divider.setFixedHeight(1)
        self.card_layout.addWidget(self.divider)

        self.btn1 = QPushButton("[2] 资源管理器选中项", self.card)
        self.btn2 = QPushButton("[3] 当前目录全部 (0 张)", self.card)
        self.btn3 = QPushButton("[4] 剪贴板 (空)", self.card)
        self.btn4 = QPushButton("[5] 浏览本地文件...", self.card)

        self.archive_buttons = [self.btn1, self.btn2, self.btn3, self.btn4]
        for b in self.archive_buttons:
            b.setFixedWidth(self.CARD_BTN_WIDTH)
            b.setCursor(CURSOR_POINTER)
            b.setFont(make_ui_font(8.5, bold=False))
            self.card_layout.addWidget(b)

        footer = QHBoxLayout()
        footer.setContentsMargins(2, 2, 2, 0)
        footer.setSpacing(6)

        self.hint_lbl = QLabel("Keys: 1-5 · Esc", self.card)
        self.hint_lbl.setFont(make_ui_font(7.5, bold=False))

        self.btn_cancel = QPushButton("Cancel", self.card)
        self.btn_cancel.setCursor(CURSOR_POINTER)
        self.btn_cancel.setFont(make_ui_font(8, bold=True))

        footer.addWidget(self.hint_lbl)
        footer.addStretch(1)
        footer.addWidget(self.btn_cancel)
        self.card_layout.addLayout(footer)

        self.layout_outer.addWidget(self.card)

        self.btn_capture.clicked.connect(self.act_capture_and_upload)
        self.btn1.clicked.connect(self.act_explorer_selected)
        self.btn2.clicked.connect(self.act_folder_all)
        self.btn3.clicked.connect(self.act_clipboard)
        self.btn4.clicked.connect(self.act_browse)
        self.btn_cancel.clicked.connect(self.hide)

        QShortcut(QKeySequence("Esc"), self, self.hide)

    def keyPressEvent(self, event):
        focus_w = QApplication.focusWidget()
        if isinstance(focus_w, (QLineEdit, QAbstractSpinBox)):
            super().keyPressEvent(event)
            return

        k = event.key()
        if k == KEY_1:
            self.act_capture_and_upload()
            return
        elif k == KEY_2:
            self.act_explorer_selected()
            return
        elif k == KEY_3:
            self.act_folder_all()
            return
        elif k == KEY_4:
            self.act_clipboard()
            return
        elif k == KEY_5:
            self.act_browse()
            return
        elif k == KEY_ESC:
            self.hide()
            return
        super().keyPressEvent(event)

    def toggle_setting_panel(self):
        try:
            self.is_setting_open = not self.is_setting_open
            self.setting_panel.setVisible(self.is_setting_open)
            self.sync_setting_inputs()
            self.refresh_active_folder_badge()
            self.apply_transparency_theme(self.transparency, save=False)
            self.adjustSize()
        except Exception as e:
            log(f"toggle_setting_panel error: {e}")

    def sync_setting_inputs(self):
        self.max_images_per_md = load_max_images_per_md()
        self.max_img_spin.blockSignals(True)
        self.max_img_spin.setValue(self.max_images_per_md)
        self.max_img_spin.blockSignals(False)

        custom_name = load_custom_folder_name()
        if self.custom_name_edit.text() != custom_name:
            self.custom_name_edit.setText(custom_name)

        raw_root = load_capture_root_dir_raw()
        root_dir = get_capture_root_dir()
        root_disp = f"默认 ({root_dir.name})" if not raw_root else str(root_dir)
        fm = QFontMetrics(self.root_path_lbl.font())
        self.root_path_lbl.setText(fm.elidedText(root_disp, ELIDE_MIDDLE, 200))
        self.root_path_lbl.setToolTip(str(root_dir))

    def on_opacity_slider_changed(self, value: int):
        self.apply_transparency_theme(value, save=True)

    def set_transparency_from_preset(self, value: int):
        clamped = clamp_transparency(value)
        if self.opacity_slider.value() != clamped:
            self.opacity_slider.setValue(clamped)
        else:
            self.apply_transparency_theme(clamped, save=True)

    def on_max_images_changed(self, value: int):
        self.max_images_per_md = clamp_max_images(value)
        update_config_dict(max_images_per_md=self.max_images_per_md)
        self.refresh_active_folder_badge(force_tray=True)
        self.apply_transparency_theme(self.transparency, save=True)

    def set_max_images_from_preset(self, value: int):
        clamped = clamp_max_images(value)
        if self.max_img_spin.value() != clamped:
            self.max_img_spin.setValue(clamped)
        else:
            self.on_max_images_changed(clamped)

    def _poll_live_target_count(self):
        if not self.isVisible():
            return
        self.refresh_active_folder_badge(force_tray=True)

    def refresh_active_folder_badge(self, force_tray: bool = False):
        try:
            st = get_active_capture_status()
            cur_cnt = st["count"]
            limit = st["limit"]
            disp_name = st["display_name"]
            full_path = st["full_path"]

            self.limit_val_lbl.setText(f"{limit} 张/MD")

            short_name = disp_name.replace("photos-archive-", "")
            fm_bar = QFontMetrics(self.target_name_lbl.font())
            elided_bar = fm_bar.elidedText(short_name, ELIDE_RIGHT, 155)
            self.target_name_lbl.setText(f"📁 {elided_bar}")
            self.target_name_lbl.setToolTip(f"当前截图保存位置:\n{full_path}\n已添加 {cur_cnt} / {limit} 张")
            self.target_count_lbl.setText(f"{cur_cnt}/{limit}")

            fm_set = QFontMetrics(self.active_folder_lbl.font())
            elided_set = fm_set.elidedText(short_name, ELIDE_RIGHT, 125)
            self.active_folder_lbl.setText(f"当前: {elided_set} ({cur_cnt}/{limit})")
            self.active_folder_lbl.setToolTip(full_path)

            if st["dir_path"] is not None:
                self.btn_capture.setText(f"[1] 截图并立即上传 ({cur_cnt}/{limit})  ↗")
            else:
                self.btn_capture.setText(f"[1] 截图并立即上传 (0/{limit})  ↗")

            self._update_target_count_pill_style(cur_cnt, limit)

            sig = (full_path, cur_cnt, limit)
            if force_tray or sig != self._last_live_signature:
                self._last_live_signature = sig
                self.main_app.update_tray_badge(cur_cnt, limit, disp_name, full_path)
        except Exception as e:
            log(f"refresh_active_folder_badge error: {e}")

    def _update_target_count_pill_style(self, cur_cnt: int, limit: int):
        is_dark = (self.transparency > 0)
        if cur_cnt >= limit:
            fg = PALETTE_ROSE_LIGHT if is_dark else PALETTE_ROSE
            bg = "rgba(244, 63, 94, 40)" if is_dark else "rgba(225, 29, 72, 24)"
        elif cur_cnt > 0:
            fg = PALETTE_ORANGE_LIGHT if is_dark else PALETTE_ORANGE
            bg = "rgba(251, 146, 60, 34)" if is_dark else "rgba(194, 65, 12, 22)"
        else:
            fg = "#A1A1AA" if is_dark else PALETTE_BLACK_SUB
            bg = "rgba(255, 255, 255, 16)" if is_dark else "rgba(24, 24, 27, 12)"

        self.target_count_lbl.setStyleSheet(
            f"{FONT_STYLE_BASE} color: {fg}; background: {bg}; "
            f"border-radius: 5px; padding: 2px 6px;"
        )

    def act_choose_root_dir(self):
        self.is_file_dialog_open = True
        try:
            cur_root = str(get_capture_root_dir())
            picked = QFileDialog.getExistingDirectory(
                self,
                "选择截图归档的自定义父目录",
                cur_root,
            )
            if picked:
                new_root = Path(picked)
                save_capture_root_dir(str(new_root))
                custom_name = load_custom_folder_name()
                if custom_name:
                    target = find_or_prepare_custom_named_dir(new_root, custom_name, load_max_images_per_md())
                    save_active_capture_dir(target, record_recent=target.is_dir())
                else:
                    save_active_capture_dir(None)
                self.sync_setting_inputs()
                self.refresh_active_folder_badge(force_tray=True)
                g_bridge.show_toast_signal.emit(f"已切换保存父目录: {new_root.name}", 1800, "success")
        finally:
            self.is_file_dialog_open = False
            if self.isVisible():
                self.raise_()
                self.activateWindow()

    def act_apply_custom_folder_name(self):
        raw_txt = self.custom_name_edit.text().strip()
        cleaned = sanitize_folder_name(raw_txt)
        save_custom_folder_name(cleaned)
        self.custom_name_edit.setText(cleaned)

        root_dir = get_capture_root_dir()
        limit = load_max_images_per_md()

        if cleaned:
            target = find_or_prepare_custom_named_dir(root_dir, cleaned, limit)
            save_active_capture_dir(target, record_recent=target.is_dir())
            cnt = count_images_in_archive(target) if target.is_dir() else 0
            msg = f"目标目录已设为: {target.name} ({cnt}/{limit})"
        else:
            save_active_capture_dir(None)
            msg = "已恢复默认时间戳目录命名"

        self.custom_name_edit.clearFocus()
        self.refresh_active_folder_badge(force_tray=True)
        g_bridge.show_toast_signal.emit(msg, 1800, "success")

    def act_force_new_capture_folder(self):
        try:
            if self.is_setting_open:
                cleaned = sanitize_folder_name(self.custom_name_edit.text().strip())
                save_custom_folder_name(cleaned)
                self.custom_name_edit.setText(cleaned)

            new_dir = self.main_app.create_new_capture_folder()
            self.sync_setting_inputs()
            self.refresh_active_folder_badge(force_tray=True)
            g_bridge.show_toast_signal.emit(f"已新建归档目录: {new_dir.name}", 1800, "success")
        except Exception as e:
            log(f"act_force_new_capture_folder error: {e}")

    def act_reset_defaults(self):
        try:
            reset_capture_defaults_plan_a()
            self.sync_setting_inputs()
            self.refresh_active_folder_badge(force_tray=True)
            self.apply_transparency_theme(self.transparency, save=False)
            g_bridge.show_toast_signal.emit("已一键还原默认保存设置（已保留透明度）", 2000, "success")
        except Exception as e:
            log(f"act_reset_defaults error: {e}")

    def act_open_active_folder(self):
        try:
            st = get_active_capture_status()
            target = st["dir_path"]
            if target is not None and target.is_dir():
                os.startfile(str(target))
            else:
                os.startfile(str(st["root_dir"]))
        except Exception as e:
            log(f"act_open_active_folder error: {e}")
            g_bridge.show_toast_signal.emit("打开目录失败", 1600, "error")

    def switch_to_existing_folder(self, folder_path: Path):
        try:
            if not folder_path.is_dir():
                g_bridge.show_toast_signal.emit("目标目录不存在", 1600, "error")
                return
            save_active_capture_dir(folder_path, record_recent=True)
            self.sync_setting_inputs()
            self.refresh_active_folder_badge(force_tray=True)
            cnt = count_images_in_archive(folder_path)
            limit = load_max_images_per_md()
            g_bridge.show_toast_signal.emit(
                f"已切换保存位置: {folder_path.name} ({cnt}/{limit} 张)",
                1800,
                "success",
            )
        except Exception as e:
            log(f"switch_to_existing_folder error: {e}")

    def act_pick_any_target_folder(self):
        self.is_file_dialog_open = True
        try:
            st = get_active_capture_status()
            start_dir = (
                str(st["dir_path"])
                if (st["dir_path"] and st["dir_path"].is_dir())
                else str(st["root_dir"])
            )
            picked = QFileDialog.getExistingDirectory(
                self,
                "选择要切换到的图片保存目录",
                start_dir,
            )
            if picked:
                self.switch_to_existing_folder(Path(picked))
        finally:
            self.is_file_dialog_open = False
            if self.isVisible():
                self.raise_()
                self.activateWindow()

    def show_switch_location_menu(self, anchor_btn: QPushButton):
        self.is_popup_menu_open = True
        try:
            menu = QMenu(self)
            menu.setFont(make_ui_font(8.2, bold=False))
            is_dark = (self.transparency > 0)
            if is_dark:
                menu.setStyleSheet(f"""
                    QMenu {{
                        {FONT_STYLE_BASE}
                        background-color: #181A1F;
                        border: 1px solid rgba(255, 255, 255, 42);
                        border-radius: 8px;
                        padding: 4px;
                        color: #F4F4F5;
                    }}
                    QMenu::item {{
                        padding: 5px 14px;
                        border-radius: 5px;
                    }}
                    QMenu::item:selected {{
                        background-color: rgba(251, 146, 60, 36);
                        color: {PALETTE_ORANGE_LIGHT};
                    }}
                    QMenu::separator {{
                        height: 1px;
                        background: rgba(255, 255, 255, 26);
                        margin: 4px 6px;
                    }}
                """)
            else:
                menu.setStyleSheet(f"""
                    QMenu {{
                        {FONT_STYLE_BASE}
                        background-color: #FFFFFF;
                        border: 1px solid #E4E4E7;
                        border-radius: 8px;
                        padding: 4px;
                        color: {PALETTE_BLACK};
                    }}
                    QMenu::item {{
                        padding: 5px 14px;
                        border-radius: 5px;
                    }}
                    QMenu::item:selected {{
                        background-color: rgba(194, 65, 12, 20);
                        color: {PALETTE_ORANGE_DEEP};
                    }}
                    QMenu::separator {{
                        height: 1px;
                        background: #E4E4E7;
                        margin: 4px 6px;
                    }}
                """)

            st = get_active_capture_status()
            active_norm = (
                os.path.normcase(os.path.normpath(str(st["dir_path"])))
                if st["dir_path"] is not None
                else ""
            )
            limit = st["limit"]
            root_dir = st["root_dir"]

            shown_norms = set()

            root_folders = list_archive_folders_in_root(root_dir, max_items=10)
            if root_folders:
                hdr = menu.addAction(f"── {root_dir.name} 下的归档 ──")
                hdr.setEnabled(False)
                for p in root_folders:
                    norm_p = os.path.normcase(os.path.normpath(str(p)))
                    shown_norms.add(norm_p)
                    cnt = count_images_in_archive(p)
                    mark = "✓ " if norm_p == active_norm else "   "
                    act = menu.addAction(f"{mark}{p.name}  ({cnt}/{limit})")
                    act.triggered.connect(lambda checked=False, target=p: self.switch_to_existing_folder(target))

            recent_others = []
            for raw_p in load_recent_capture_dirs():
                p = Path(raw_p)
                if not p.is_dir():
                    continue
                norm_p = os.path.normcase(os.path.normpath(str(p)))
                if norm_p in shown_norms:
                    continue
                shown_norms.add(norm_p)
                recent_others.append(p)

            if recent_others:
                menu.addSeparator()
                hdr2 = menu.addAction("── 最近使用过的其他位置 ──")
                hdr2.setEnabled(False)
                for p in recent_others[:6]:
                    norm_p = os.path.normcase(os.path.normpath(str(p)))
                    cnt = count_images_in_archive(p)
                    mark = "✓ " if norm_p == active_norm else "   "
                    parent_lbl = p.parent.name or str(p.parent)
                    act = menu.addAction(f"{mark}{parent_lbl}/{p.name}  ({cnt}/{limit})")
                    act.triggered.connect(lambda checked=False, target=p: self.switch_to_existing_folder(target))

            if root_folders or recent_others:
                menu.addSeparator()

            act_pick = menu.addAction("📂 选择任意文件夹作为保存位置...")
            act_pick.triggered.connect(self.act_pick_any_target_folder)

            act_root = menu.addAction("📁 更改默认保存父目录...")
            act_root.triggered.connect(self.act_choose_root_dir)

            act_new = menu.addAction("✨ 立即新建归档目录")
            act_new.triggered.connect(self.act_force_new_capture_folder)

            pos = anchor_btn.mapToGlobal(QPoint(0, anchor_btn.height() + 4))
            if hasattr(menu, "exec"):
                menu.exec(pos)
            else:
                menu.exec_(pos)
        finally:
            self.is_popup_menu_open = False
            self._prev_mouse_down = False

    def apply_transparency_theme(self, transparency: int, save: bool = True):
        try:
            t = clamp_transparency(transparency)
            self.transparency = t
            opacity_pct = 100 - t
            is_dark = (t > 0)

            if t == 0:
                self.opacity_val_lbl.setText("0% (白底)")
            elif t == 95:
                self.opacity_val_lbl.setText("95% (最低5%)")
            else:
                self.opacity_val_lbl.setText(f"{t}% (可见{opacity_pct}%)")

            rose_accent = PALETTE_ROSE_LIGHT if is_dark else PALETTE_ROSE
            orange_accent = PALETTE_ORANGE_LIGHT if is_dark else PALETTE_ORANGE
            rose_pill_bg = "rgba(244, 63, 94, 34)" if is_dark else "rgba(225, 29, 72, 24)"
            orange_pill_bg = "rgba(251, 146, 60, 34)" if is_dark else "rgba(194, 65, 12, 22)"

            title_fg = "#F4F4F5" if is_dark else PALETTE_BLACK
            self.cp_title_lbl.setStyleSheet(f"{FONT_STYLE_BASE} color: {title_fg}; background: transparent;")
            self.limit_title_lbl.setStyleSheet(f"{FONT_STYLE_BASE} color: {title_fg}; background: transparent;")
            self.save_title_lbl.setStyleSheet(f"{FONT_STYLE_BASE} color: {title_fg}; background: transparent;")

            self.opacity_val_lbl.setStyleSheet(
                f"{FONT_STYLE_BASE} color: {rose_accent}; background: {rose_pill_bg}; "
                f"border-radius: 5px; padding: 2px 6px;"
            )
            self.limit_val_lbl.setStyleSheet(
                f"{FONT_STYLE_BASE} color: {orange_accent}; background: {orange_pill_bg}; "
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
                    border: 2px solid {orange_accent};
                }}
            """)

            p_bg = "rgba(255, 255, 255, 18)" if is_dark else "rgba(24, 24, 27, 14)"
            p_fg = "#E4E4F7" if is_dark else PALETTE_BLACK
            p_hv = "rgba(244, 63, 94, 34)" if is_dark else "rgba(225, 29, 72, 24)"

            for btn, p_val in self.preset_buttons:
                if p_val == t:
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

            for l_btn, c_val in self.limit_preset_buttons:
                if c_val == self.max_images_per_md:
                    l_btn.setStyleSheet(f"""
                        QPushButton {{
                            {FONT_STYLE_BASE}
                            background-color: {PALETTE_ORANGE};
                            color: #FFFFFF;
                            border: none;
                            border-radius: 5px;
                            padding: 3px 6px;
                        }}
                    """)
                else:
                    l_btn.setStyleSheet(f"""
                        QPushButton {{
                            {FONT_STYLE_BASE}
                            background-color: {p_bg};
                            color: {p_fg};
                            border: none;
                            border-radius: 5px;
                            padding: 3px 6px;
                        }}
                        QPushButton:hover {{
                            background-color: {orange_pill_bg};
                            color: {orange_accent};
                        }}
                    """)

            input_bg = "rgba(255, 255, 255, 22)" if is_dark else "#FFFFFF"
            input_border = "rgba(255, 255, 255, 42)" if is_dark else "#D4D4D8"

            self.max_img_spin.setStyleSheet(f"""
                QSpinBox {{
                    {FONT_STYLE_BASE}
                    background-color: {input_bg};
                    color: {title_fg};
                    border: 1px solid {input_border};
                    border-radius: 5px;
                    padding: 2px 6px;
                }}
                QSpinBox:focus {{
                    border: 1px solid {orange_accent};
                }}
            """)

            self.custom_name_edit.setStyleSheet(f"""
                QLineEdit {{
                    {FONT_STYLE_BASE}
                    background-color: {input_bg};
                    color: {title_fg};
                    border: 1px solid {input_border};
                    border-radius: 5px;
                    padding: 2px 6px;
                }}
                QLineEdit:focus {{
                    border: 1px solid {orange_accent};
                }}
            """)

            orange_btn_style = f"""
                QPushButton {{
                    {FONT_STYLE_BASE}
                    background-color: {orange_pill_bg};
                    color: {orange_accent};
                    border: none;
                    border-radius: 5px;
                    padding: 2px 8px;
                }}
                QPushButton:hover {{
                    background-color: {PALETTE_ORANGE};
                    color: #FFFFFF;
                }}
            """
            subtle_btn_style = f"""
                QPushButton {{
                    {FONT_STYLE_BASE}
                    background-color: {p_bg};
                    color: {p_fg};
                    border: none;
                    border-radius: 5px;
                    padding: 2px 7px;
                }}
                QPushButton:hover {{
                    background-color: {orange_pill_bg};
                    color: {orange_accent};
                }}
            """
            rose_btn_style = f"""
                QPushButton {{
                    {FONT_STYLE_BASE}
                    background-color: {rose_pill_bg};
                    color: {rose_accent};
                    border: none;
                    border-radius: 5px;
                    padding: 2px 8px;
                }}
                QPushButton:hover {{
                    background-color: {PALETTE_ROSE};
                    color: #FFFFFF;
                }}
            """

            self.new_folder_btn.setStyleSheet(orange_btn_style)
            self.apply_name_btn.setStyleSheet(orange_btn_style)
            self.browse_root_btn.setStyleSheet(subtle_btn_style)
            self.setting_switch_btn.setStyleSheet(subtle_btn_style)
            self.bar_switch_btn.setStyleSheet(subtle_btn_style)
            self.bar_open_btn.setStyleSheet(subtle_btn_style)
            self.reset_default_btn.setStyleSheet(rose_btn_style)

            if not is_dark:
                self.shadow.setEnabled(True)
                self.card.setStyleSheet(f"""
                    QWidget#menuCard {{
                        {FONT_STYLE_BASE}
                        background-color: #FFFFFF;
                        border: none;
                        border-radius: 12px;
                    }}
                """)
                badge_bg = PALETTE_BLACK
                badge_fg = "#FFFFFF"
                dir_fg = PALETTE_BLACK_SUB
                ctrl_bg = "#F4F4F5"
                ctrl_hv = "#E4E4E7"
                text_fg = PALETTE_BLACK
                cp_bg = "#FAFAFA"
                cp_border = "1px solid #E4E4E7"
                tb_bg = "#FAFAFA"
                tb_border = "1px solid #E4E4E7"
                div_col = "#E4E4E7"
                cap_bg = "rgba(225, 29, 72, 22)"
                cap_hv = "rgba(225, 29, 72, 38)"
                cap_fg = PALETTE_ROSE_DEEP
                btn_bg = "#F4F4F5"
                btn_hv = "rgba(194, 65, 12, 22)"
                btn_hv_fg = PALETTE_ORANGE_DEEP
            else:
                self.shadow.setEnabled(False)
                card_alpha = max(13, int(round(255 * opacity_pct / 100.0)))
                edge_alpha = max(16, min(52, int(card_alpha * 0.22)))
                sub_alpha = max(14, min(32, int(card_alpha * 0.16)))
                sub_hv = max(24, min(52, int(card_alpha * 0.26)))

                self.card.setStyleSheet(f"""
                    QWidget#menuCard {{
                        {FONT_STYLE_BASE}
                        background-color: rgba(18, 20, 24, {card_alpha});
                        border: 1px solid rgba(255, 255, 255, {edge_alpha});
                        border-radius: 12px;
                    }}
                """)
                badge_bg = f"rgba(255, 255, 255, {max(20, min(46, int(card_alpha * 0.20)))})"
                badge_fg = "#F4F4F5"
                dir_fg = "#A1A1AA"
                ctrl_bg = f"rgba(255, 255, 255, {sub_alpha})"
                ctrl_hv = f"rgba(255, 255, 255, {sub_hv})"
                text_fg = "#F4F4F5"
                cp_bg = f"rgba(255, 255, 255, {max(14, min(34, int(card_alpha * 0.16)))})"
                cp_border = f"1px solid rgba(255, 255, 255, {max(16, min(46, int(card_alpha * 0.20)))})"
                tb_bg = f"rgba(255, 255, 255, {max(12, min(28, int(card_alpha * 0.13)))})"
                tb_border = f"1px solid rgba(255, 255, 255, {max(14, min(38, int(card_alpha * 0.18)))})"
                div_col = "rgba(255, 255, 255, 28)"
                cap_bg = "rgba(244, 63, 94, 42)"
                cap_hv = "rgba(244, 63, 94, 64)"
                cap_fg = "#FFE4E6"
                btn_bg = ctrl_bg
                btn_hv = "rgba(251, 146, 60, 32)"
                btn_hv_fg = PALETTE_ORANGE_LIGHT

            self.badge_lbl.setStyleSheet(
                f"{FONT_STYLE_BASE} color: {badge_fg}; background: {badge_bg}; "
                f"border-radius: 5px; padding: 2px 8px;"
            )
            self.dir_label.setStyleSheet(f"{FONT_STYLE_BASE} color: {dir_fg}; background: transparent;")
            self.active_folder_lbl.setStyleSheet(f"{FONT_STYLE_BASE} color: {dir_fg}; background: transparent;")
            self.root_tag_lbl.setStyleSheet(f"{FONT_STYLE_BASE} color: {dir_fg}; background: transparent;")
            self.name_tag_lbl.setStyleSheet(f"{FONT_STYLE_BASE} color: {dir_fg}; background: transparent;")
            self.root_path_lbl.setStyleSheet(f"{FONT_STYLE_BASE} color: {text_fg}; background: transparent;")
            self.target_name_lbl.setStyleSheet(f"{FONT_STYLE_BASE} color: {text_fg}; background: transparent;")
            self.hint_lbl.setStyleSheet(f"{FONT_STYLE_BASE} color: {dir_fg}; background: transparent;")

            if self.is_setting_open:
                s_bg = "rgba(244, 63, 94, 42)" if is_dark else "rgba(225, 29, 72, 26)"
                s_fg = rose_accent
            else:
                s_bg = ctrl_bg
                s_fg = text_fg

            self.setting_btn.setStyleSheet(f"""
                QPushButton {{
                    {FONT_STYLE_BASE}
                    background-color: {s_bg};
                    color: {s_fg};
                    border: none;
                    border-radius: 6px;
                    padding: 3px 8px;
                }}
                QPushButton:hover {{
                    background-color: {ctrl_hv};
                    color: {rose_accent};
                }}
            """)

            self.close_x_btn.setStyleSheet(f"""
                QPushButton {{
                    {FONT_STYLE_BASE}
                    background-color: transparent;
                    color: {dir_fg};
                    border: none;
                    border-radius: 6px;
                }}
                QPushButton:hover {{
                    background-color: rgba(225, 29, 72, 32);
                    color: {rose_accent};
                }}
            """)

            self.setting_panel.setStyleSheet(f"""
                QFrame#settingPanel {{
                    background-color: {cp_bg};
                    border: {cp_border};
                    border-radius: 8px;
                }}
            """)

            self.target_bar.setStyleSheet(f"""
                QFrame#targetBar {{
                    background-color: {tb_bg};
                    border: {tb_border};
                    border-radius: 7px;
                }}
            """)

            self.cp_divider.setStyleSheet(f"background-color: {div_col}; border: none;")
            self.cp_divider2.setStyleSheet(f"background-color: {div_col}; border: none;")
            self.divider.setStyleSheet(f"background-color: {div_col}; border: none;")

            self.btn_capture.setStyleSheet(f"""
                QPushButton {{
                    {FONT_STYLE_BASE}
                    background-color: {cap_bg};
                    border: none;
                    border-radius: 8px;
                    padding: 9px 12px;
                    text-align: left;
                    color: {cap_fg};
                }}
                QPushButton:hover {{
                    background-color: {cap_hv};
                }}
            """)

            archive_style = f"""
                QPushButton {{
                    {FONT_STYLE_BASE}
                    background-color: {btn_bg};
                    border: none;
                    border-radius: 7px;
                    padding: 8px 12px;
                    text-align: left;
                    color: {text_fg};
                }}
                QPushButton:hover {{
                    background-color: {btn_hv};
                    color: {btn_hv_fg};
                }}
            """
            for b in self.archive_buttons:
                b.setStyleSheet(archive_style)

            cancel_bg = "rgba(244, 63, 94, 32)" if is_dark else "rgba(225, 29, 72, 20)"
            cancel_hv = "rgba(244, 63, 94, 52)" if is_dark else "rgba(225, 29, 72, 38)"
            self.btn_cancel.setStyleSheet(f"""
                QPushButton {{
                    {FONT_STYLE_BASE}
                    background-color: {cancel_bg};
                    border: none;
                    border-radius: 6px;
                    color: {rose_accent};
                    padding: 4px 12px;
                }}
                QPushButton:hover {{
                    background-color: {cancel_hv};
                }}
            """)

            st = get_active_capture_status()
            self._update_target_count_pill_style(st["count"], st["limit"])

            if save:
                self.save_config_timer.start(220)
        except Exception as e:
            log(f"apply_transparency_theme error: {e}")

    def _check_outside_click(self):
        try:
            if not self.isVisible() or self.is_file_dialog_open or self.is_popup_menu_open:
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
        except Exception:
            pass

    def hideEvent(self, event):
        self.outside_click_timer.stop()
        self.live_refresh_timer.stop()
        self._is_dragging = False
        self._drag_offset = None
        self._prev_mouse_down = False
        super().hideEvent(event)

    def eventFilter(self, obj, event):
        try:
            if not self.isVisible():
                return super().eventFilter(obj, event)

            ev_type = event.type()
            if ev_type in (EV_MOUSE_MOVE, EV_MOUSE_PRESS, EV_MOUSE_RELEASE):
                if isinstance(obj, QWidget) and (obj is self or self.isAncestorOf(obj)):
                    gpos = event.globalPosition().toPoint() if hasattr(event, "globalPosition") else event.globalPos()
                    lpos = self.mapFromGlobal(gpos)

                    if ev_type == EV_MOUSE_PRESS and event.button() == MOUSE_LEFT:
                        child = self.childAt(lpos)
                        if not isinstance(child, (QPushButton, QSlider, QAbstractSpinBox, QLineEdit)):
                            self._is_dragging = True
                            self._drag_offset = gpos - self.frameGeometry().topLeft()
                            return True
                    elif ev_type == EV_MOUSE_MOVE and self._is_dragging and self._drag_offset is not None:
                        self.move(gpos - self._drag_offset)
                        return True
                    elif ev_type == EV_MOUSE_RELEASE and event.button() == MOUSE_LEFT and self._is_dragging:
                        self._is_dragging = False
                        self._drag_offset = None
                        return True
        except Exception:
            pass

        return super().eventFilter(obj, event)

    def open_menu(self, context: dict):
        try:
            self.context_data = context or {}
            target_dir = self.context_data.get("dir", str(get_pictures_dir()))
            folder_name = Path(target_dir).name or target_dir
            self.dir_label.setText(folder_name)

            self.sync_setting_inputs()
            self.refresh_active_folder_badge(force_tray=True)
            self.apply_transparency_theme(self.transparency, save=False)

            selected_files = self.context_data.get("selected", [])
            if selected_files:
                self.btn1.setText(f"[2] 选中项 ({len(selected_files)} 张)")
            else:
                self.btn1.setText("[2] 资源管理器选中项")

            folder_imgs = []
            try:
                for ext in ("*.png", "*.jpg", "*.jpeg", "*.webp", "*.bmp"):
                    folder_imgs.extend(Path(target_dir).glob(ext))
            except Exception:
                pass
            self.btn2.setText(f"[3] 当前目录全部 ({len(folder_imgs)} 张)")
            self.context_data["folder_imgs"] = [str(x) for x in folder_imgs]

            clip_desc = "空"
            if HAS_PIL:
                try:
                    c = ImageGrab.grabclipboard()
                    if isinstance(c, list):
                        clip_desc = f"{len(c)} 张"
                    elif isinstance(c, Image.Image):
                        clip_desc = "截图"
                except Exception:
                    pass
            self.btn3.setText(f"[4] 剪贴板 ({clip_desc})")

            self.adjustSize()

            pt = wintypes.POINT()
            if user32.GetCursorPos(ctypes.byref(pt)):
                cx, cy = pt.x, pt.y
            else:
                cpos = QCursor.pos()
                cx, cy = cpos.x(), cpos.y()

            target_screen = QApplication.screenAt(QPoint(cx, cy)) or QApplication.primaryScreen()
            if target_screen is not None:
                avail = target_screen.availableGeometry()
                pos_x = max(avail.left() + 10, min(cx - self.width() // 2, avail.right() - self.width() - 10))
                pos_y = max(avail.top() + 10, min(cy - self.height() - 16, avail.bottom() - self.height() - 10))
                if pos_y < avail.top() + 10:
                    pos_y = avail.top() + 10
                self.move(pos_x, pos_y)

            self._prev_mouse_down = bool(
                (user32.GetAsyncKeyState(0x01) & 0x8000)
                or (user32.GetAsyncKeyState(0x02) & 0x8000)
                or (user32.GetAsyncKeyState(0x04) & 0x8000)
            )

            self.show()
            self.raise_()
            self.activateWindow()
            self.outside_click_timer.start()
            self.live_refresh_timer.start()
        except Exception as e:
            log(f"open_menu error: {e}")

    def open_with_setting_panel(self):
        if not self.isVisible():
            self.open_menu({})
        self.is_setting_open = True
        self.setting_panel.setVisible(True)
        self.sync_setting_inputs()
        self.refresh_active_folder_badge(force_tray=True)
        self.apply_transparency_theme(self.transparency, save=False)
        self.adjustSize()

    def act_capture_and_upload(self):
        self.hide()
        self.main_app.start_alt_semicolon_capture()

    def act_explorer_selected(self):
        self.hide()
        sel = self.context_data.get("selected", [])
        if sel:
            self.main_app.process_archive([Path(x) for x in sel], open_markdown=True)
        else:
            self.act_browse()

    def act_folder_all(self):
        self.hide()
        imgs = self.context_data.get("folder_imgs", [])
        if imgs:
            self.main_app.process_archive([Path(x) for x in imgs], open_markdown=True)
        else:
            g_bridge.show_toast_signal.emit("当前目录未发现图片", 1800, "error")

    def act_clipboard(self):
        self.hide()
        if HAS_PIL:
            try:
                c = ImageGrab.grabclipboard()
                if isinstance(c, list):
                    valid = [Path(str(x)) for x in c if Path(str(x)).is_file()]
                    if valid:
                        self.main_app.process_archive(valid, open_markdown=True)
                        return
                elif isinstance(c, Image.Image):
                    self.main_app.process_archive([], clip_bitmap=c, open_markdown=True)
                    return
            except Exception as e:
                log(f"act_clipboard error: {e}")
        g_bridge.show_toast_signal.emit("剪贴板未检测到有效图像", 1800, "error")

    def act_browse(self):
        self.is_file_dialog_open = True
        self.hide()
        try:
            files, _ = QFileDialog.getOpenFileNames(
                None,
                "选择需要 Google Lens 归档的图片",
                str(get_pictures_dir()),
                "Images (*.png *.jpg *.jpeg *.webp *.bmp *.gif)",
            )
            if files:
                self.main_app.process_archive([Path(x) for x in files], open_markdown=True)
        finally:
            self.is_file_dialog_open = False


# ==============================================================================
# 6. Local HTTP Backend Microservice (127.0.0.1:15056)
# ==============================================================================
class ReusableHTTPServer(HTTPServer):
    allow_reuse_address = True


class LensHttpHandler(BaseHTTPRequestHandler):
    def log_message(self, format, *args):
        pass

    def _send_text(self, status_code: int, body: str):
        data = body.encode("utf-8")
        self.send_response(status_code)
        self.send_header("Content-Type", "text/plain; charset=utf-8")
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)

    def _send_html(self, status_code: int, html: str):
        data = html.encode("utf-8")
        self.send_response(status_code)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)

    def _send_ok(self, body: str = "OK"):
        self._send_text(200, body)

    def do_GET(self):
        parsed = urllib.parse.urlparse(self.path)
        if parsed.path in ("/ping", "/health"):
            self._send_ok("OK")
            return

        if parsed.path == "/show_menu":
            g_bridge.show_menu_signal.emit({})
            self._send_ok("OK")
            return

        if parsed.path in ("/capture", "/screenshot"):
            g_bridge.start_capture_signal.emit()
            self._send_ok("OK")
            return

        if parsed.path == "/toggle_pause":
            try:
                new_paused = run_on_main_sync(
                    lambda: g_main_app.toggle_pause_lens_upload(show_center_toast=True)
                    if g_main_app is not None
                    else False,
                    timeout=3.0,
                )
                self._send_ok(json.dumps({"ok": True, "paused": bool(new_paused)}))
            except Exception as e:
                log(f"/toggle_pause error: {e}")
                self._send_text(500, "ERROR")
            return

        if parsed.path == "/compress_clipboard":
            query = urllib.parse.parse_qs(parsed.query)
            max_kb_raw = (query.get("max_kb") or ["1024"])[0]
            try:
                max_kb = max(64, min(10240, int(max_kb_raw)))
            except Exception:
                max_kb = 1024
            max_bytes = max_kb * 1024

            p_list = query.get("path") or query.get("file") or [""]
            target_path = p_list[0] if p_list else ""

            try:
                ok, mode, size_str = run_on_main_sync(
                    lambda: compress_clipboard_or_path_on_main(target_path, max_bytes),
                    timeout=6.0,
                )
                if ok:
                    self._send_ok(f"OK|{mode}|{size_str}")
                    return
            except Exception as e:
                log(f"/compress_clipboard error: {e}")

            self._send_text(404, "NO_IMAGE")
            return

        if parsed.path == "/lens":
            query = urllib.parse.parse_qs(parsed.query)
            p_list = query.get("path") or query.get("file")
            if p_list:
                img_path = Path(p_list[0])
                if img_path.is_file():
                    upload_target, _ = compress_image_if_needed(img_path, MAX_BYTES)
                    try:
                        run_on_main_sync(
                            lambda: set_clipboard_image_clean(upload_target),
                            timeout=4.0,
                        )
                    except Exception as e:
                        log(f"/lens set_clipboard sync warning: {e}")

                    launch_lens_new_window_and_paste(min_delay_sec=1.05)

                    close_html = (
                        "<!doctype html><html><head><meta charset='utf-8'>"
                        "<title>Google Lens Launched</title></head>"
                        "<body style='font-family:Segoe UI,Microsoft YaHei UI,sans-serif;"
                        "display:flex;align-items:center;justify-content:center;height:100vh;"
                        "margin:0;background:#f8fafc;color:#334155;'>"
                        "<div style='text-align:center;'>"
                        "<div style='font-size:15px;font-weight:600;'>"
                        "已在新的独立 Chrome 窗口中打开 Google Lens"
                        "</div>"
                        "<div style='font-size:12px;color:#64748b;margin-top:6px;'>"
                        "此过渡标签页可直接关闭"
                        "</div></div>"
                        "<script>setTimeout(function(){window.close();},120);</script>"
                        "</body></html>"
                    )
                    self._send_html(200, close_html)
                    return

            self._send_text(404, "NOT_FOUND")
            return

        self._send_text(404, "NOT_FOUND")

    def do_POST(self):
        parsed = urllib.parse.urlparse(self.path)
        content_len = int(self.headers.get("Content-Length", 0))
        post_body = (
            self.rfile.read(content_len).decode("utf-8", errors="ignore")
            if content_len > 0
            else "{}"
        )

        if parsed.path == "/toast":
            try:
                data = json.loads(post_body)
                text = data.get("text", "")
                dur = data.get("duration", 1600)
                t_type = data.get("type", "info")
                if text:
                    g_bridge.show_toast_signal.emit(text, dur, t_type)
            except Exception:
                pass
            self._send_ok("OK")
            return

        if parsed.path == "/hide_toast":
            g_bridge.hide_toast_signal.emit()
            self._send_ok("OK")
            return

        if parsed.path == "/show_menu":
            try:
                data = json.loads(post_body)
                g_bridge.show_menu_signal.emit(data)
            except Exception:
                g_bridge.show_menu_signal.emit({})
            self._send_ok("OK")
            return

        if parsed.path in ("/capture", "/screenshot"):
            g_bridge.start_capture_signal.emit()
            self._send_ok("OK")
            return

        if parsed.path == "/toggle_pause":
            try:
                new_paused = run_on_main_sync(
                    lambda: g_main_app.toggle_pause_lens_upload(show_center_toast=True)
                    if g_main_app is not None
                    else False,
                    timeout=3.0,
                )
                self._send_ok(json.dumps({"ok": True, "paused": bool(new_paused)}))
            except Exception as e:
                log(f"/toggle_pause error: {e}")
                self._send_text(500, "ERROR")
            return

        self._send_text(404, "NOT_FOUND")


def run_http_server():
    try:
        server = ReusableHTTPServer(("127.0.0.1", PORT), LensHttpHandler)
        server.serve_forever()
    except Exception as e:
        log(f"HTTP server error on port {PORT}: {e}")


def start_http_server_thread() -> threading.Thread:
    t = threading.Thread(target=run_http_server, name="LensHttpServer", daemon=True)
    t.start()
    return t


# ==============================================================================
# 7. Main Application Controller & Entry Point
# ==============================================================================
install_global_exception_hooks()
enforce_single_instance()


g_main_app: "LensMainApp | None" = None


class LensMainApp:
    def __init__(self):
        global g_main_app
        g_main_app = self
        self.app = QApplication.instance() or QApplication(sys.argv)
        self.app.setQuitOnLastWindowClosed(False)
        self._base_tray_icon = resolve_tray_icon()
        self.app.setWindowIcon(self._base_tray_icon)

        self.archive_mgr = ArchiveManager()
        self._pause_lens_upload = load_pause_lens_upload()
        self._last_tray_state = None
        self.tray = None

        self.toast = ModernToastWidget()
        self.setup_tray()
        self.menu_dialog = BatchLensMenuDialog(self)

        self._watch_active = False
        self._watch_baseline_seq = 0
        self._watch_deadline = 0.0
        self._clip_check_scheduled = False
        self._last_capture_req_ts = 0.0
        self._capture_wait_deadline = 0.0

        self.capture_fire_timer = QTimer(self.app)
        self.capture_fire_timer.setSingleShot(True)
        self.capture_fire_timer.timeout.connect(self._prepare_and_fire_alt_semicolon)

        self.clip_watch_timer = QTimer(self.app)
        self.clip_watch_timer.setInterval(150)
        self.clip_watch_timer.timeout.connect(self._poll_clipboard_for_screenshot)

        self.tray_sync_timer = QTimer(self.app)
        self.tray_sync_timer.setInterval(3000)
        self.tray_sync_timer.timeout.connect(self.sync_tray_badge_from_disk)
        self.tray_sync_timer.start()

        g_bridge.show_toast_signal.connect(self.toast.display)
        g_bridge.show_center_toast_signal.connect(self.toast.display_center)
        g_bridge.hide_toast_signal.connect(self.toast.hide)
        g_bridge.show_menu_signal.connect(self.menu_dialog.open_menu)
        g_bridge.start_capture_signal.connect(self.start_alt_semicolon_capture)
        g_bridge.set_clipboard_signal.connect(self._set_clipboard_from_path_str)
        g_bridge.run_on_main_signal.connect(self._execute_on_main)

        self.sync_tray_badge_from_disk()

    def create_new_capture_folder(self) -> Path:
        return self.archive_mgr.create_new_capture_folder()

    def process_archive(self, *args, **kwargs):
        return self.archive_mgr.process_archive(*args, **kwargs)

    def _execute_on_main(self, fn):
        try:
            if callable(fn):
                fn()
        except Exception as e:
            log(f"_execute_on_main error: {e}")

    def _set_clipboard_from_path_str(self, path_str: str):
        set_clipboard_image_clean(Path(path_str))

    def setup_tray(self):
        self.tray = QSystemTrayIcon(self._base_tray_icon, self.app)
        self.tray.setToolTip(f"Google Lens Service (Port {PORT})\n左键点击：截图上传 & 视觉检索归档")

        self.tray_menu = QMenu()
        self.tray_menu.setFont(make_ui_font(9, bold=False))
        self.tray_menu.setStyleSheet(f"""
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
            QMenu::indicator {{
                width: 14px;
                height: 14px;
                margin-left: 6px;
                border-radius: 3px;
                border: 1px solid rgba(255, 255, 255, 80);
                background-color: rgba(255, 255, 255, 16);
            }}
            QMenu::indicator:checked {{
                background-color: {PALETTE_ROSE};
                border: 1px solid {PALETTE_ROSE_LIGHT};
            }}
        """)

        self.act_tray_capture = self.tray_menu.addAction("截图并立即上传 (Alt+;)")
        self.act_tray_pause_lens = self.tray_menu.addAction("暂停触发 Google Lens (仅截图存桌面)")
        self.act_tray_pause_lens.setCheckable(True)
        self.act_tray_pause_lens.setChecked(self._pause_lens_upload)
        self.act_tray_batch = self.tray_menu.addAction("打开视觉检索面板 (长按 F8)")
        self.act_tray_open_dir = self.tray_menu.addAction("打开当前截图保存目录")
        self.act_tray_setting = self.tray_menu.addAction("Setting (目录 / 命名 / 透明度)")
        self.tray_menu.addSeparator()
        self.act_tray_ping = self.tray_menu.addAction("健康检查测试 (Health Check)")
        self.act_tray_reload = self.tray_menu.addAction("Reload Service")
        self.act_tray_exit = self.tray_menu.addAction("Exit Service")

        self.act_tray_capture.triggered.connect(self.start_alt_semicolon_capture)
        self.act_tray_pause_lens.toggled.connect(self.set_pause_lens_upload)
        self.act_tray_batch.triggered.connect(lambda: g_bridge.show_menu_signal.emit({}))
        self.act_tray_open_dir.triggered.connect(self._open_current_target_from_tray)
        self.act_tray_setting.triggered.connect(lambda: self.menu_dialog.open_with_setting_panel())
        self.act_tray_ping.triggered.connect(lambda: os.startfile(f"http://127.0.0.1:{PORT}/ping"))
        self.act_tray_reload.triggered.connect(self.reload_service)
        self.act_tray_exit.triggered.connect(self.exit_service)

        self.tray.setContextMenu(self.tray_menu)
        self.tray.activated.connect(self.on_tray_activated)
        self.tray.show()

    def _open_current_target_from_tray(self):
        st = get_active_capture_status()
        target = st["dir_path"]
        try:
            if target is not None and target.is_dir():
                os.startfile(str(target))
            else:
                os.startfile(str(st["root_dir"]))
        except Exception as e:
            log(f"_open_current_target_from_tray error: {e}")

    def sync_tray_badge_from_disk(self):
        try:
            st = get_active_capture_status()
            self.update_tray_badge(st["count"], st["limit"], st["display_name"], st["full_path"])
        except Exception as e:
            log(f"sync_tray_badge_from_disk error: {e}")

    def toggle_pause_lens_upload(self, show_center_toast: bool = True) -> bool:
        new_paused = not self._pause_lens_upload
        self.set_pause_lens_upload(new_paused, show_toast=not show_center_toast)
        if show_center_toast:
            if new_paused:
                g_bridge.show_center_toast_signal.emit(
                    "已暂停 Google Lens · 仅截图保存至桌面", 3000, "pause"
                )
            else:
                g_bridge.show_center_toast_signal.emit(
                    "已恢复 Google Lens 视觉检索", 3000, "success"
                )
        return new_paused

    def set_pause_lens_upload(self, paused: bool, show_toast: bool = True):
        paused = bool(paused)
        if paused == self._pause_lens_upload:
            return
        self._pause_lens_upload = paused
        save_pause_lens_upload(paused)

        if hasattr(self, "act_tray_pause_lens"):
            self.act_tray_pause_lens.blockSignals(True)
            self.act_tray_pause_lens.setChecked(paused)
            self.act_tray_pause_lens.blockSignals(False)

        self._last_tray_state = None
        self.sync_tray_badge_from_disk()

        if show_toast:
            if paused:
                g_bridge.show_toast_signal.emit(
                    "已暂停触发 Google Lens · 快捷键截图将保存至桌面", 2400, "pause"
                )
            else:
                g_bridge.show_toast_signal.emit("已恢复触发 Google Lens 视觉检索", 2000, "success")

    def update_tray_badge(self, count: int, limit: int, folder_name: str, full_path: str):
        if self.tray is None:
            return
        state = (count, limit, folder_name, full_path, self._pause_lens_upload)
        if state == self._last_tray_state:
            return
        self._last_tray_state = state

        try:
            if self._pause_lens_upload:
                self.tray.setIcon(make_grayscale_icon(self._base_tray_icon))
                self.tray.setToolTip(
                    f"Google Lens Service (Port {PORT}) [已暂停]\n"
                    f"侧键(Home)+左键：仅截图保存至桌面（不触发 Google Lens）\n"
                    f"右键托盘图标可恢复 Google Lens 功能"
                )
            else:
                badged_icon = render_badged_tray_icon(self._base_tray_icon, count, limit)
                self.tray.setIcon(badged_icon)
                short_name = folder_name.replace("photos-archive-", "")
                self.tray.setToolTip(
                    f"Google Lens Service (Port {PORT})\n"
                    f"目标目录: {short_name} ({count}/{limit} 张)\n"
                    f"路径: {full_path}\n"
                    f"左键点击：打开控制面板"
                )
        except Exception as e:
            log(f"update_tray_badge error: {e}")

    def on_tray_activated(self, reason):
        if reason == TRAY_TRIGGER:
            g_bridge.show_menu_signal.emit({})

    def start_alt_semicolon_capture(self):
        try:
            now = time.monotonic()
            if (now - self._last_capture_req_ts) < CAPTURE_COOLDOWN_SEC:
                log("[Capture] Duplicate /capture request ignored within cooldown.")
                return

            if is_screenshot_overlay_active():
                log("[Capture] Screenshot overlay already active; ignoring /capture.")
                return

            self._last_capture_req_ts = now
            self.capture_fire_timer.stop()
            self.clip_watch_timer.stop()
            self._watch_active = False
            self._clip_check_scheduled = False

            if self.menu_dialog.isVisible():
                self.menu_dialog.hide()

            self._capture_wait_deadline = now + KEY_RELEASE_MAX_WAIT_SEC
            self.capture_fire_timer.start(110)
        except Exception as e:
            log(f"start_alt_semicolon_capture error: {e}")

    def _prepare_and_fire_alt_semicolon(self):
        try:
            lbtn_down = bool(user32.GetAsyncKeyState(0x01) & 0x8000)
            home_down = bool(user32.GetAsyncKeyState(0x24) & 0x8000)
            if (lbtn_down or home_down) and time.monotonic() < self._capture_wait_deadline:
                self.capture_fire_timer.start(20)
                return

            if is_screenshot_overlay_active():
                log("[Capture] Screenshot overlay became active before firing Alt+;.")
                return

            self._fire_alt_semicolon_and_watch()
        except Exception as e:
            log(f"_prepare_and_fire_alt_semicolon error: {e}")

    def _fire_alt_semicolon_and_watch(self):
        try:
            self._watch_baseline_seq = int(user32.GetClipboardSequenceNumber())
            self._watch_deadline = time.monotonic() + CLIPBOARD_WATCH_TIMEOUT_SEC
            self._watch_active = True
            self._clip_check_scheduled = False

            trigger_alt_semicolon_hotkey()
            self.clip_watch_timer.start()
        except Exception as e:
            log(f"_fire_alt_semicolon_and_watch error: {e}")

    def _poll_clipboard_for_screenshot(self):
        try:
            if not self._watch_active:
                self.clip_watch_timer.stop()
                return

            if time.monotonic() > self._watch_deadline:
                self._watch_active = False
                self._clip_check_scheduled = False
                self.clip_watch_timer.stop()
                return

            cur_seq = int(user32.GetClipboardSequenceNumber())
            if cur_seq != self._watch_baseline_seq:
                self._watch_baseline_seq = cur_seq
                if not self._clip_check_scheduled:
                    self._clip_check_scheduled = True
                    QTimer.singleShot(160, self._handle_clipboard_updated)
        except Exception as e:
            log(f"_poll_clipboard_for_screenshot error: {e}")

    def _handle_clipboard_updated(self):
        try:
            self._clip_check_scheduled = False
            if not self._watch_active:
                return

            if HAS_PIL:
                try:
                    c = ImageGrab.grabclipboard()
                    if isinstance(c, list):
                        valid_imgs = [
                            Path(str(x))
                            for x in c
                            if Path(str(x)).is_file() and Path(str(x)).suffix.lower() in IMAGE_EXTENSIONS
                        ]
                        if valid_imgs:
                            self._watch_active = False
                            self.clip_watch_timer.stop()
                            self._dispatch_captured_screenshot(img_paths=[valid_imgs[0]])
                            return
                    elif isinstance(c, Image.Image):
                        self._watch_active = False
                        self.clip_watch_timer.stop()
                        self._dispatch_captured_screenshot(clip_bitmap=c)
                        return
                except Exception as e:
                    log(f"ImageGrab.grabclipboard check warning: {e}")

            qimg = QApplication.clipboard().image()
            if not qimg.isNull():
                self._watch_active = False
                self.clip_watch_timer.stop()
                self._dispatch_captured_screenshot(qimage_capture=qimg)
                return
        except Exception as e:
            log(f"_handle_clipboard_updated error: {e}")

    def _dispatch_captured_screenshot(self, img_paths=None, clip_bitmap=None, qimage_capture=None):
        if self._pause_lens_upload:
            self._save_captured_to_desktop(
                img_paths=img_paths,
                clip_bitmap=clip_bitmap,
                qimage_capture=qimage_capture,
            )
        else:
            self._archive_and_upload_captured(
                img_paths=img_paths,
                clip_bitmap=clip_bitmap,
                qimage_capture=qimage_capture,
            )

    def _save_captured_to_desktop(self, img_paths=None, clip_bitmap=None, qimage_capture=None):
        try:
            desktop_dir = get_desktop_dir()
            stamp = time.strftime("%Y%m%d_%H%M%S")

            def _next_desktop_path(ext: str) -> Path:
                cand = desktop_dir / f"Screenshot_{stamp}{ext}"
                idx = 1
                while cand.exists():
                    cand = desktop_dir / f"Screenshot_{stamp}_{idx}{ext}"
                    idx += 1
                return cand

            saved_path = None
            if qimage_capture is not None and not qimage_capture.isNull():
                dest = _next_desktop_path(".png")
                if qimage_capture.save(str(dest), "PNG"):
                    saved_path = dest
            elif clip_bitmap is not None:
                dest = _next_desktop_path(".png")
                clip_bitmap.save(dest, format="PNG")
                saved_path = dest
            elif img_paths:
                src = img_paths[0]
                if src.is_file():
                    dest = _next_desktop_path(src.suffix or ".png")
                    dest.write_bytes(src.read_bytes())
                    saved_path = dest

            if saved_path is None:
                g_bridge.show_toast_signal.emit("桌面截图保存失败", 1800, "error")
                return

            g_bridge.show_toast_signal.emit(f"已截图保存至桌面 · {saved_path.name}", 2200, "success")
        except Exception as e:
            log(f"_save_captured_to_desktop error: {e}")
            g_bridge.show_toast_signal.emit("桌面截图保存异常", 1800, "error")

    def _archive_and_upload_captured(self, img_paths=None, clip_bitmap=None, qimage_capture=None):
        try:
            saved_paths, archive_dir, rolled_over = self.archive_mgr.process_archive(
                img_paths or [],
                clip_bitmap=clip_bitmap,
                qimage_capture=qimage_capture,
                open_markdown=False,
                use_shared_capture_folder=True,
                return_meta=True,
            )
            if not saved_paths:
                g_bridge.show_toast_signal.emit("截图归档失败", 1800, "error")
                return

            captured_path = saved_paths[0]
            upload_target, _ = compress_image_if_needed(captured_path, MAX_BYTES)
            if not set_clipboard_image_clean(upload_target):
                log("Warning: clipboard image verification returned false.")

            launch_lens_new_window_and_paste(min_delay_sec=1.15)

            self.menu_dialog.refresh_active_folder_badge(force_tray=True)
            st = get_active_capture_status()
            cur_cnt = st["count"]
            max_limit = st["limit"]
            folder_disp = (archive_dir.name if archive_dir else st["display_name"]).replace("photos-archive-", "")

            if rolled_over:
                toast_msg = (
                    f"已满自动顺延至 [{folder_disp}] · {captured_path.name} "
                    f"(共 {cur_cnt}/{max_limit} 张)"
                )
            else:
                toast_msg = (
                    f"已存 {captured_path.name} 至 [{folder_disp}] "
                    f"(共 {cur_cnt}/{max_limit} 张)"
                )

            g_bridge.show_toast_signal.emit(toast_msg, 2400, "success")
        except Exception as e:
            log(f"_archive_and_upload_captured error: {e}")
            g_bridge.show_toast_signal.emit("截图上传异常", 1800, "error")

    def reload_service(self):
        cleanup_mutex()
        pyw = sys.executable
        if pyw.lower().endswith("python.exe"):
            cand = Path(pyw).with_name("pythonw.exe")
            if cand.exists():
                pyw = str(cand)
        creation_flags = getattr(subprocess, "CREATE_NO_WINDOW", 0x08000000)
        subprocess.Popen(
            [pyw, str(Path(__file__).resolve())],
            cwd=str(SCRIPT_DIR),
            creationflags=creation_flags,
        )
        self.tray.hide()
        self.app.quit()

    def exit_service(self):
        self.tray.hide()
        cleanup_mutex()
        self.app.quit()


def main():
    log("=== Google Lens Modern UI Service Started (Standalone Single-File Edition) ===")
    start_http_server_thread()

    main_app = LensMainApp()
    exit_code = main_app.app.exec() if hasattr(main_app.app, "exec") else main_app.app.exec_()
    log(f"=== Google Lens Modern UI Service Exited (code={exit_code}) ===")
    sys.exit(exit_code)


if __name__ == "__main__":
    main()