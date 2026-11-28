# -*- coding: utf-8 -*-
"""
VBScript Sequential & Silent Launcher Generator UI
Visual & Interaction Architecture: Derived from window_list_server.py
Features:
- Silent completion by default (no countdown popup unless configured > 0s), with full
  diagnostic MsgBox displaying exit codes & error details whenever any item fails or is missing
- Per-item synchronous wait (wait until finished before starting next) vs async launch,
  with smart defaults (.bat/.cmd/.ps1 wait synchronously; .py/.pyw/.exe launch asynchronously)
  and one-click toggle pill right on each list row
- Automatic Administrator UAC elevation so taskkill & system tasks run without restrictions
- Portable environment variables (%USERPROFILE%, %APPDATA%, etc.) with zero hardcoded usernames
- Default Desktop backup + custom output directory + auto-copy generated .vbs file to clipboard
"""

import os
import re
import sys
import json
import ctypes
import subprocess
import threading
import urllib.request
from pathlib import Path

# ------------------------------------------------------------------------------
# 1. Qt Adaptive Import (PySide6 / PyQt6 / PyQt5)
# ------------------------------------------------------------------------------
try:
    from PySide6 import QtCore, QtGui, QtWidgets
    from PySide6.QtCore import Qt, QTimer, Signal, QSize, QRect, QMimeData, QUrl, QByteArray
    from PySide6.QtWidgets import (
        QApplication, QWidget, QVBoxLayout, QHBoxLayout, QLabel,
        QPushButton, QListWidget, QListWidgetItem, QGraphicsDropShadowEffect,
        QMenu, QComboBox, QLineEdit, QAbstractItemView, QSlider, QFrame,
        QFileDialog, QDialog, QCheckBox, QPlainTextEdit, QSpinBox
    )
    from PySide6.QtGui import QFont, QColor, QPixmap, QPainter, QBrush
except ImportError:
    try:
        from PyQt6 import QtCore, QtGui, QtWidgets
        from PyQt6.QtCore import Qt, QTimer, pyqtSignal as Signal, QSize, QRect, QMimeData, QUrl, QByteArray
        from PyQt6.QtWidgets import (
            QApplication, QWidget, QVBoxLayout, QHBoxLayout, QLabel,
            QPushButton, QListWidget, QListWidgetItem, QGraphicsDropShadowEffect,
            QMenu, QComboBox, QLineEdit, QAbstractItemView, QSlider, QFrame,
            QFileDialog, QDialog, QCheckBox, QPlainTextEdit, QSpinBox
        )
        from PyQt6.QtGui import QFont, QColor, QPixmap, QPainter, QBrush
    except ImportError:
        from PyQt5 import QtCore, QtGui, QtWidgets
        from PyQt5.QtCore import Qt, QTimer, pyqtSignal as Signal, QSize, QRect, QMimeData, QUrl, QByteArray
        from PyQt5.QtWidgets import (
            QApplication, QWidget, QVBoxLayout, QHBoxLayout, QLabel,
            QPushButton, QListWidget, QListWidgetItem, QGraphicsDropShadowEffect,
            QMenu, QComboBox, QLineEdit, QAbstractItemView, QSlider, QFrame,
            QFileDialog, QDialog, QCheckBox, QPlainTextEdit, QSpinBox
        )
        from PyQt5.QtGui import QFont, QColor, QPixmap, QPainter, QBrush

if hasattr(Qt, "WindowType"):
    FLAG_WINDOW = Qt.WindowType.FramelessWindowHint | Qt.WindowType.Window
    FLAG_DIALOG = Qt.WindowType.FramelessWindowHint | Qt.WindowType.Dialog
    WA_TRANSLUCENT = Qt.WidgetAttribute.WA_TranslucentBackground
    KEY_DELETE = Qt.Key.Key_Delete
    CONTEXT_CUSTOM = Qt.ContextMenuPolicy.CustomContextMenu
    SCROLL_PER_PIXEL = QAbstractItemView.ScrollMode.ScrollPerPixel
    CURSOR_POINTER = Qt.CursorShape.PointingHandCursor
    CURSOR_SIZEALL = Qt.CursorShape.SizeAllCursor
    CURSOR_HOR = Qt.CursorShape.SizeHorCursor
    CURSOR_VER = Qt.CursorShape.SizeVerCursor
    CURSOR_FDIAG = Qt.CursorShape.SizeFDiagCursor
    CURSOR_BDIAG = Qt.CursorShape.SizeBDiagCursor
    MOUSE_LEFT = Qt.MouseButton.LeftButton
    ORIENT_HORIZONTAL = Qt.Orientation.Horizontal
    OPT_NO_DEREF_LINKS = QFileDialog.Option.DontResolveSymlinks
else:
    FLAG_WINDOW = Qt.FramelessWindowHint | Qt.Window
    FLAG_DIALOG = Qt.FramelessWindowHint | Qt.Dialog
    WA_TRANSLUCENT = Qt.WA_TranslucentBackground
    KEY_DELETE = Qt.Key_Delete
    CONTEXT_CUSTOM = Qt.CustomContextMenu
    SCROLL_PER_PIXEL = QAbstractItemView.ScrollPerPixel
    CURSOR_POINTER = Qt.PointingHandCursor
    CURSOR_SIZEALL = Qt.SizeAllCursor
    CURSOR_HOR = Qt.SizeHorCursor
    CURSOR_VER = Qt.SizeVerCursor
    CURSOR_FDIAG = Qt.SizeFDiagCursor
    CURSOR_BDIAG = Qt.SizeBDiagCursor
    MOUSE_LEFT = Qt.LeftButton
    ORIENT_HORIZONTAL = Qt.Horizontal
    OPT_NO_DEREF_LINKS = QFileDialog.DontResolveSymlinks

# ------------------------------------------------------------------------------
# 2. Dynamic Paths, Constants & Palette (Zero Hardcoded Usernames)
# ------------------------------------------------------------------------------
def _get_notification_port() -> int:
    try:
        return int(os.environ.get("NOTIFICATION_PORT", "15057"))
    except ValueError:
        return 15057


def _resolve_default_workspace_dir() -> Path:
    script_dir = Path(__file__).resolve().parent
    if script_dir.parent.name.lower() in ("z-python", "all_for_ahk", "develop-files-lib", "all_for_developer"):
        return script_dir.parent.parent
    if script_dir.parent.parent.name.lower() in ("z-python", "all_for_ahk", "develop-files-lib", "all_for_developer"):
        return script_dir.parent.parent.parent
    if script_dir.name.lower() in ("z-modules", "modules", "scripts"):
        return script_dir.parent
    return script_dir


def get_desktop_dir() -> Path:
    """Dynamically resolve current user's Windows Desktop path (supports OneDrive redirection)."""
    if os.name == "nt":
        try:
            class GUID(ctypes.Structure):
                _fields_ = [
                    ("Data1", ctypes.c_ulong),
                    ("Data2", ctypes.c_ushort),
                    ("Data3", ctypes.c_ushort),
                    ("Data4", ctypes.c_ubyte * 8),
                ]

            fid = GUID(
                0xB4BFCC3A, 0xDB2C, 0x424C,
                (ctypes.c_ubyte * 8)(0xB0, 0x29, 0x7F, 0xE9, 0x9A, 0x87, 0xC6, 0x41)
            )
            p_path = ctypes.c_wchar_p()
            hr = ctypes.windll.shell32.SHGetKnownFolderPath(
                ctypes.byref(fid), 0, None, ctypes.byref(p_path)
            )
            if hr == 0 and p_path.value:
                res = Path(p_path.value)
                ctypes.windll.ole32.CoTaskMemFree(p_path)
                if res.exists():
                    return res
        except Exception:
            pass
    return Path.home() / "Desktop"


NOTIFICATION_PORT = _get_notification_port()
DEFAULT_PANEL_WIDTH = 640
DEFAULT_PANEL_HEIGHT = 860
DEFAULT_TRANSPARENCY = 30     # Default 30% transparency (dark translucent glass)
DEFAULT_LAUNCH_INTERVAL = 0   # Extra delay in ms between consecutive items
DEFAULT_CLOSE_DELAY = 0       # 0 = Silent completion (no countdown popup), show dialog only on errors
CONFIG_VERSION = 5

SCRIPT_DIR = Path(__file__).resolve().parent
DEFAULT_WORKSPACE_DIR = _resolve_default_workspace_dir()
CONFIG_FILE = SCRIPT_DIR / "vbs_launcher_config.json"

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

TYPE_BADGE_COLORS = {
    "PY":  ("#0284C7", "#38BDF8"),
    "VBS": ("#7C3AED", "#A78BFA"),
    "BAT": ("#C2410C", "#FB923C"),
    "CMD": ("#4F46E5", "#818CF8"),
    "EXE": ("#E11D48", "#FB7185"),
    "LNK": ("#0D9488", "#2DD4BF"),
    "URL": ("#0891B2", "#22D3EE"),
    "AHK": ("#059669", "#34D399"),
    "AU3": ("#D97706", "#FBBF24"),
    "PS1": ("#2563EB", "#60A5FA"),
    "JAR": ("#B45309", "#F59E0B"),
    "MSI": ("#9333EA", "#C084FC"),
    "JS":  ("#CA8A04", "#FACC15"),
    "REG": ("#BE123C", "#F43F5E"),
    "DIR": ("#475569", "#94A3B8"),
    "APP": ("#52525B", "#A1A1AA"),
}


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


def normalize_vbs_filename(raw_name: str) -> str:
    name = (raw_name or "").strip().strip('"').strip("\\/")
    if not name:
        name = "run_silent_launcher.vbs"
    if not name.lower().endswith((".vbs", ".vbe")):
        name += ".vbs"
    return name


def copy_file_to_clipboard(file_path: Path) -> bool:
    """Place generated file onto Windows clipboard as CF_HDROP so Ctrl+V pastes the file."""
    try:
        abs_path = os.path.abspath(str(file_path))
        if not os.path.exists(abs_path):
            return False
        mime = QMimeData()
        mime.setUrls([QUrl.fromLocalFile(abs_path)])
        mime.setData("Preferred DropEffect", QByteArray(b"\x01\x00\x00\x00"))
        clipboard = QApplication.clipboard()
        clipboard.clear()
        clipboard.setMimeData(mime)
        return True
    except Exception:
        return False


def detect_default_wait_complete(file_path: str) -> bool:
    """
    One-shot preparation/cleanup scripts (.bat, .cmd, .ps1, .msi, .reg) default to
    synchronous blocking wait so subsequent tasks only launch after they finish.
    Persistent GUI/background services (.py, .pyw, .exe, .lnk) default to async launch.
    """
    if not file_path:
        return False
    p = Path(resolve_user_path(file_path))
    if p.exists() and p.is_dir():
        return False
    return p.suffix.lower() in (".bat", ".cmd", ".ps1", ".msi", ".reg")


def load_config() -> dict:
    data = {
        "config_version": CONFIG_VERSION,
        "transparency": DEFAULT_TRANSPARENCY,
        "script_desc": "按序管理员权限静默启动组件",
        "output_dir": str(DEFAULT_WORKSPACE_DIR),
        "vbs_filename": "run_silent_launcher.vbs",
        "launch_interval_ms": DEFAULT_LAUNCH_INTERVAL,
        "close_delay": DEFAULT_CLOSE_DELAY,
        "run_as_admin": True,        # Default ON: auto-elevate VBS via UAC so all child tasks have full Admin rights
        "use_relative_dir": False,   # Default OFF: prevents path drift when pasted/moved anywhere
        "use_env_vars": True,        # Default ON: replaces C:\Users\<username> with %USERPROFILE% etc.
        "backup_to_desktop": True,
        "auto_copy_file": True,
        "notify_on_complete": False,
        "items": []
    }
    if CONFIG_FILE.exists():
        try:
            loaded = json.loads(CONFIG_FILE.read_text(encoding="utf-8"))
            if isinstance(loaded, dict):
                old_ver = loaded.get("config_version", 1)
                data.update(loaded)
                if old_ver < CONFIG_VERSION:
                    data["close_delay"] = DEFAULT_CLOSE_DELAY
                    data["run_as_admin"] = True
                    data["use_relative_dir"] = False
                    data["use_env_vars"] = True
                    data["config_version"] = CONFIG_VERSION
                for it in data.get("items", []):
                    if "wait_complete" not in it:
                        it["wait_complete"] = detect_default_wait_complete(it.get("target_path", ""))
        except Exception:
            pass
    data["transparency"] = clamp_transparency(data.get("transparency", DEFAULT_TRANSPARENCY))
    data["vbs_filename"] = normalize_vbs_filename(data.get("vbs_filename", "run_silent_launcher.vbs"))
    try:
        data["launch_interval_ms"] = max(0, min(60000, int(data.get("launch_interval_ms", DEFAULT_LAUNCH_INTERVAL))))
    except Exception:
        data["launch_interval_ms"] = DEFAULT_LAUNCH_INTERVAL
    try:
        data["close_delay"] = max(0, min(300, int(data.get("close_delay", DEFAULT_CLOSE_DELAY))))
    except Exception:
        data["close_delay"] = DEFAULT_CLOSE_DELAY
    if not data.get("output_dir"):
        data["output_dir"] = str(DEFAULT_WORKSPACE_DIR)
    return data


def save_config(data: dict):
    try:
        data["config_version"] = CONFIG_VERSION
        CONFIG_FILE.write_text(json.dumps(data, indent=2, ensure_ascii=False), encoding="utf-8")
    except Exception:
        pass


def send_toast_notification(text: str, duration: int = 1800, tip_type: str = "info"):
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
            with urllib.request.urlopen(req, timeout=0.35):
                pass
        except Exception:
            pass

    threading.Thread(target=_worker, daemon=True).start()


# ------------------------------------------------------------------------------
# 3. Dynamic Path Variable Mapping & VBScript Code Generator (Zero Hardcoding)
# ------------------------------------------------------------------------------
def get_env_path_substitutions() -> list:
    candidates = [
        ("LOCALAPPDATA", "%LOCALAPPDATA%"),
        ("APPDATA", "%APPDATA%"),
        ("OneDrive", "%OneDrive%"),
        ("OneDriveConsumer", "%OneDriveConsumer%"),
        ("OneDriveCommercial", "%OneDriveCommercial%"),
        ("USERPROFILE", "%USERPROFILE%"),
        ("PUBLIC", "%PUBLIC%"),
        ("ProgramData", "%ProgramData%"),
        ("ProgramFiles(x86)", "%ProgramFiles(x86)%"),
        ("ProgramFiles", "%ProgramFiles%"),
    ]
    pairs = []
    for env_key, token in candidates:
        val = os.environ.get(env_key, "").strip()
        if val and os.path.isabs(val):
            pairs.append((os.path.normpath(os.path.abspath(val)), token))
    home_str = os.path.normpath(os.path.abspath(str(Path.home())))
    if home_str and not any(p[0].lower() == home_str.lower() for p in pairs):
        pairs.append((home_str, "%USERPROFILE%"))
    pairs.sort(key=lambda x: len(x[0]), reverse=True)
    return pairs


def resolve_user_path(raw_path: str) -> str:
    if not raw_path:
        return ""
    return os.path.expandvars(raw_path)


def vbs_escape_str(s: str) -> str:
    return (s or "").replace('"', '""')


def substitute_env_vars(norm_path: str) -> str:
    """Replace user/system path prefixes (e.g. C:\\Users\\raymond) with Windows %ENV% tokens."""
    target_lower = norm_path.lower()
    for env_dir, env_token in get_env_path_substitutions():
        env_lower = env_dir.lower()
        if target_lower == env_lower:
            return env_token
        if target_lower.startswith(env_lower + os.sep):
            suffix = norm_path[len(env_dir):]
            return f"{env_token}{suffix}"
    return norm_path


def build_path_vbs_expr(raw_path: str, vbs_dir: Path, use_relative_dir: bool, use_env_vars: bool = True) -> str:
    if not raw_path:
        return "scriptDir"

    try:
        expanded = os.path.expandvars(raw_path)
        target = Path(os.path.abspath(expanded))
        base = Path(os.path.abspath(str(vbs_dir)))
        desktop = Path(os.path.abspath(str(get_desktop_dir())))

        norm_target = os.path.normpath(str(target))
        portable_path = substitute_env_vars(norm_target) if use_env_vars else norm_target

        if use_relative_dir and base != desktop:
            rel_str = ""
            if target == base:
                rel_str = "."
            else:
                try:
                    rel = os.path.relpath(str(target), str(base))
                    if not rel.startswith("..") and not os.path.isabs(rel):
                        rel_str = rel
                except ValueError:
                    pass
            if rel_str:
                return f'ResolveTarget("{vbs_escape_str(rel_str)}", "{vbs_escape_str(portable_path)}")'

        if "%" in portable_path:
            return f'shell.ExpandEnvironmentStrings("{vbs_escape_str(portable_path)}")'
        return f'"{vbs_escape_str(portable_path)}"'
    except Exception:
        return f'shell.ExpandEnvironmentStrings("{vbs_escape_str(raw_path)}")'


def detect_file_category(file_path: str) -> str:
    p = Path(resolve_user_path(file_path))
    if p.exists() and p.is_dir():
        return "DIR"
    ext = p.suffix.lower().lstrip(".")
    mapping = {
        "py": "PY",
        "pyw": "PY",
        "vbs": "VBS",
        "vbe": "VBS",
        "bat": "BAT",
        "cmd": "CMD",
        "exe": "EXE",
        "lnk": "LNK",
        "url": "URL",
        "ahk": "AHK",
        "au3": "AU3",
        "ps1": "PS1",
        "jar": "JAR",
        "msi": "MSI",
        "wsf": "JS",
        "js": "JS",
        "jse": "JS",
        "reg": "REG",
        "msc": "APP",
    }
    return mapping.get(ext, "APP")


def _bat_requires_visible_console(bat_path: Path) -> bool:
    """Detect interactive pause/prompt statements in a .bat/.cmd file so it won't hang invisibly."""
    if not bat_path.exists() or not bat_path.is_file():
        return False
    for enc in ("utf-8", "gbk", "utf-16"):
        try:
            text = bat_path.read_text(encoding=enc)
            if re.search(r"(?im)^\s*(pause\b|set\s+/p\b|choice\b)", text):
                return True
            return False
        except Exception:
            continue
    return False


def detect_default_launch_mode(file_path: str) -> str:
    p = Path(resolve_user_path(file_path))
    if p.exists() and p.is_dir():
        return "open_folder"
    ext = p.suffix.lower()
    if ext in (".py", ".pyw"):
        return "pythonw_silent"
    if ext in (".bat", ".cmd"):
        return "bat_visible" if _bat_requires_visible_console(p) else "bat_hidden"
    if ext in (".vbs", ".vbe", ".wsf", ".js", ".jse"):
        return "vbs_silent"
    if ext == ".ps1":
        return "ps1_hidden"
    if ext == ".jar":
        return "javaw_jar"
    if ext == ".msi":
        return "msi_install"
    if ext == ".reg":
        return "regedit_silent"
    return "exe_normal"


def build_default_item_from_path(file_path: str) -> dict:
    p = Path(os.path.abspath(resolve_user_path(file_path)))
    cat = detect_file_category(str(p))
    launch_mode = detect_default_launch_mode(str(p))
    wait_complete = detect_default_wait_complete(str(p))
    stem = p.name if p.is_dir() else p.stem
    work_dir = str(p) if p.is_dir() else str(p.parent)

    return {
        "name": f"启动 {stem}" if cat != "DIR" else f"打开目录 {stem}",
        "target_path": str(p),
        "work_dir": work_dir,
        "args": "",
        "category": cat,
        "launch_mode": launch_mode,
        "wait_complete": wait_complete,
        "check_exists": True,
        "enabled": True,
    }


def _emit_shell_run_line(indent: str, cmd_expr: str, window_style: int, wait_complete: bool) -> str:
    if wait_complete:
        return f"{indent}retCode = shell.Run({cmd_expr}, {window_style}, True)"
    return f"{indent}shell.Run {cmd_expr}, {window_style}, False"


def generate_single_vbs_block(
    item: dict, idx: int, total: int, vbs_dir: Path, use_relative_dir: bool, use_env_vars: bool = True
) -> list:
    name = item.get("name", "未命名任务").strip() or "未命名任务"
    target_raw = item.get("target_path", "").strip()
    workdir_raw = item.get("work_dir", "").strip()
    args = item.get("args", "").strip()
    launch_mode = item.get("launch_mode", "exe_normal")
    wait_complete = bool(item.get("wait_complete", detect_default_wait_complete(target_raw)))
    check_exists = bool(item.get("check_exists", True))

    if not workdir_raw and target_raw:
        workdir_raw = str(Path(target_raw).parent)

    target_expr = build_path_vbs_expr(target_raw, vbs_dir, use_relative_dir, use_env_vars)
    workdir_expr = build_path_vbs_expr(workdir_raw, vbs_dir, use_relative_dir, use_env_vars)
    args_vbs = f' & " {vbs_escape_str(args)}"' if args else ""
    arg_str_expr = f'"{vbs_escape_str(args)}"' if args else '""'
    step_mode_label = "同步等待完成后继续" if wait_complete else "异步启动后继续"

    lines = []
    lines.append(f"' --- [{idx}/{total}] {name} ({step_mode_label}) ---")
    lines.append(f"targetPath = {target_expr}")
    lines.append(f"workDir = {workdir_expr}")

    exists_cond = "fso.FolderExists(targetPath)" if launch_mode == "open_folder" else "fso.FileExists(targetPath)"
    indent = "    " if (check_exists and target_raw) else ""

    if check_exists and target_raw:
        lines.append(f"If {exists_cond} Then")

    lines.append(f"{indent}On Error Resume Next")
    lines.append(f"{indent}Err.Clear")
    lines.append(f"{indent}retCode = 0")
    lines.append(f"{indent}If fso.FolderExists(workDir) Then shell.CurrentDirectory = workDir")

    if launch_mode == "pythonw_silent":
        lines.append(f"{indent}pythonwExe = ResolvePythonw(workDir)")
        cmd_expr = f'"""" & pythonwExe & """ """ & targetPath & """"{args_vbs}'
        lines.append(_emit_shell_run_line(indent, cmd_expr, 0, wait_complete))
    elif launch_mode == "python_console":
        lines.append(f"{indent}pythonExe = ResolvePython(workDir)")
        cmd_expr = f'"""" & pythonExe & """ """ & targetPath & """"{args_vbs}'
        lines.append(_emit_shell_run_line(indent, cmd_expr, 1, wait_complete))
    elif launch_mode == "bat_hidden":
        if args:
            cmd_expr = f'"cmd.exe /c """"" & targetPath & """"{args_vbs} & """"'
        else:
            cmd_expr = f'"cmd.exe /c """"" & targetPath & """"""'
        lines.append(_emit_shell_run_line(indent, cmd_expr, 0, wait_complete))
    elif launch_mode == "bat_visible":
        if args:
            cmd_expr = f'"cmd.exe /c """"" & targetPath & """"{args_vbs} & """"'
        else:
            cmd_expr = f'"cmd.exe /c """"" & targetPath & """"""'
        lines.append(_emit_shell_run_line(indent, cmd_expr, 1, wait_complete))
    elif launch_mode == "vbs_silent":
        cmd_expr = f'"wscript.exe """ & targetPath & """"{args_vbs}'
        lines.append(_emit_shell_run_line(indent, cmd_expr, 0, wait_complete))
    elif launch_mode == "ps1_hidden":
        cmd_expr = (
            f'"powershell.exe -NoProfile -ExecutionPolicy Bypass -WindowStyle Hidden '
            f'-File """ & targetPath & """"{args_vbs}'
        )
        lines.append(_emit_shell_run_line(indent, cmd_expr, 0, wait_complete))
    elif launch_mode == "javaw_jar":
        cmd_expr = f'"javaw.exe -jar """ & targetPath & """"{args_vbs}'
        lines.append(_emit_shell_run_line(indent, cmd_expr, 0, wait_complete))
    elif launch_mode == "msi_install":
        cmd_expr = f'"msiexec.exe /i """ & targetPath & """"{args_vbs}'
        lines.append(_emit_shell_run_line(indent, cmd_expr, 1, wait_complete))
    elif launch_mode == "regedit_silent":
        cmd_expr = f'"regedit.exe /s """ & targetPath & """"{args_vbs}'
        lines.append(_emit_shell_run_line(indent, cmd_expr, 0, wait_complete))
    elif launch_mode == "exe_hidden":
        cmd_expr = f'"""" & targetPath & """"{args_vbs}'
        lines.append(_emit_shell_run_line(indent, cmd_expr, 0, wait_complete))
    elif launch_mode == "run_admin":
        lines.append(f'{indent}appShell.ShellExecute targetPath, {arg_str_expr}, workDir, "runas", 1')
    elif launch_mode == "open_folder":
        lines.append(f'{indent}appShell.ShellExecute targetPath, "", "", "open", 1')
    else:
        ext_lower = Path(target_raw).suffix.lower() if target_raw else ""
        if wait_complete or ext_lower in (".exe", ".com", ".ahk", ".au3"):
            cmd_expr = f'"""" & targetPath & """"{args_vbs}'
            lines.append(_emit_shell_run_line(indent, cmd_expr, 1, wait_complete))
        else:
            lines.append(f'{indent}appShell.ShellExecute targetPath, {arg_str_expr}, workDir, "open", 1')

    lines.append(f"{indent}If Err.Number <> 0 Then")
    lines.append(f"{indent}    failCount = failCount + 1")
    lines.append(f'{indent}    failLog = failLog & vbCrLf & "- [启动失败] {vbs_escape_str(name)}: " & Err.Description & " (错误码: " & Err.Number & ")"')
    lines.append(f"{indent}    Err.Clear")
    lines.append(f"{indent}ElseIf retCode <> 0 Then")
    lines.append(f"{indent}    failCount = failCount + 1")
    lines.append(f'{indent}    failLog = failLog & vbCrLf & "- [执行异常] {vbs_escape_str(name)}: 进程返回非零退出码 " & retCode')
    lines.append(f"{indent}Else")
    lines.append(f"{indent}    okCount = okCount + 1")
    lines.append(f"{indent}End If")
    lines.append(f"{indent}On Error GoTo 0")

    if check_exists and target_raw:
        lines.append("Else")
        lines.append(f"    missingCount = missingCount + 1")
        lines.append(f'{indent}failLog = failLog & vbCrLf & "- [未找到] {vbs_escape_str(name)}: " & targetPath')
        lines.append("End If")

    lines.append("")
    return lines


def build_full_vbs_script(config: dict, target_vbs_dir: Path = None) -> str:
    desc = config.get("script_desc", "按序管理员权限静默启动组件").strip() or "按序管理员权限静默启动组件"
    if target_vbs_dir is not None:
        vbs_dir = Path(os.path.abspath(str(target_vbs_dir)))
    else:
        out_dir_str = config.get("output_dir", "").strip() or str(DEFAULT_WORKSPACE_DIR)
        vbs_dir = Path(os.path.abspath(resolve_user_path(out_dir_str)))

    run_as_admin = bool(config.get("run_as_admin", True))
    use_rel = bool(config.get("use_relative_dir", False))
    use_env = bool(config.get("use_env_vars", True))
    interval_ms = max(0, int(config.get("launch_interval_ms", DEFAULT_LAUNCH_INTERVAL)))
    close_delay = max(0, int(config.get("close_delay", DEFAULT_CLOSE_DELAY)))
    notify_done = bool(config.get("notify_on_complete", False))

    active_items = [it for it in config.get("items", []) if it.get("enabled", True)]
    total = len(active_items)
    needs_pythonw = any(it.get("launch_mode") == "pythonw_silent" for it in active_items)
    needs_python = any(it.get("launch_mode") == "python_console" for it in active_items)

    lines = [
        "' ============================================================================",
        f"' {desc} (共 {total} 项 - {'管理员最高权限' if run_as_admin else '标准权限'}按序启动脚本)",
        "' 由 VBS Silent Launcher Builder 自动生成 (零硬编码用户名 / 任意目录可用)",
        "' ============================================================================",
        "Option Explicit",
        "",
        "Dim fso, shell, appShell, scriptDir, targetPath, workDir, retCode",
        "Dim okCount, failCount, missingCount, failLog",
        'Set fso = CreateObject("Scripting.FileSystemObject")',
        'Set shell = CreateObject("WScript.Shell")',
        'Set appShell = CreateObject("Shell.Application")',
        "scriptDir = fso.GetParentFolderName(WScript.ScriptFullName)",
        "okCount = 0 : failCount = 0 : missingCount = 0 : retCode = 0 : failLog = \"\"",
    ]

    if needs_pythonw:
        lines.append("Dim pythonwExe")
    if needs_python:
        lines.append("Dim pythonExe")

    lines.append("")

    if run_as_admin:
        lines.extend([
            "Function IsAdmin()",
            "    On Error Resume Next",
            "    Err.Clear",
            '    shell.RegRead "HKEY_USERS\\S-1-5-19\\Environment\\TEMP"',
            "    IsAdmin = (Err.Number = 0)",
            "    Err.Clear",
            "    On Error GoTo 0",
            "End Function",
            "",
            "' --- 自动申请管理员最高权限 (UAC Elevation，无权限限制) ---",
            "If Not IsAdmin() Then",
            '    If Not WScript.Arguments.Named.Exists("elevated") Then',
            "        On Error Resume Next",
            '        appShell.ShellExecute "wscript.exe", """" & WScript.ScriptFullName & """ /elevated", "", "runas", 1',
            "        On Error GoTo 0",
            "        WScript.Quit 0",
            "    End If",
            "End If",
            "",
        ])

    if use_rel:
        lines.extend([
            "Function ResolveTarget(relPath, fallbackPath)",
            "    Dim p1, p2",
            '    If relPath <> "" Then',
            '        If relPath = "." Then',
            "            p1 = scriptDir",
            "        Else",
            "            p1 = fso.BuildPath(scriptDir, relPath)",
            "        End If",
            "        If fso.FileExists(p1) Or fso.FolderExists(p1) Then",
            "            ResolveTarget = p1",
            "            Exit Function",
            "        End If",
            "    End If",
            "    p2 = shell.ExpandEnvironmentStrings(fallbackPath)",
            "    ResolveTarget = p2",
            "End Function",
            "",
        ])

    if needs_pythonw or needs_python:
        lines.extend([
            "Function FindPythonBinary(baseDir, exeName)",
            "    Dim p1, p2, candidates, c, envDirs, d, folder, candExe, sysDrive",
            "    p1 = fso.GetParentFolderName(baseDir)",
            "    p2 = fso.GetParentFolderName(p1)",
            "    candidates = Array( _",
            '        fso.BuildPath(baseDir, "venv\\Scripts\\" & exeName), _',
            '        fso.BuildPath(baseDir, ".venv\\Scripts\\" & exeName), _',
            '        fso.BuildPath(p1, "venv\\Scripts\\" & exeName), _',
            '        fso.BuildPath(p1, ".venv\\Scripts\\" & exeName), _',
            '        fso.BuildPath(p2, "venv\\Scripts\\" & exeName), _',
            '        fso.BuildPath(p2, ".venv\\Scripts\\" & exeName), _',
            '        fso.BuildPath(scriptDir, "venv\\Scripts\\" & exeName), _',
            '        fso.BuildPath(scriptDir, ".venv\\Scripts\\" & exeName) _',
            "    )",
            "    For Each c In candidates",
            "        If fso.FileExists(c) Then",
            "            FindPythonBinary = c",
            "            Exit Function",
            "        End If",
            "    Next",
            "",
            '    sysDrive = shell.ExpandEnvironmentStrings("%SystemDrive%")',
            "    envDirs = Array( _",
            '        fso.BuildPath(shell.ExpandEnvironmentStrings("%LOCALAPPDATA%"), "Programs\\Python"), _',
            '        shell.ExpandEnvironmentStrings("%ProgramFiles%"), _',
            '        shell.ExpandEnvironmentStrings("%ProgramFiles(x86)%"), _',
            "        sysDrive _",
            "    )",
            "    For Each d In envDirs",
            "        If fso.FolderExists(d) Then",
            "            On Error Resume Next",
            "            For Each folder In fso.GetFolder(d).SubFolders",
            '                If LCase(Left(folder.Name, 6)) = "python" Then',
            "                    candExe = fso.BuildPath(folder.Path, exeName)",
            "                    If fso.FileExists(candExe) Then",
            "                        FindPythonBinary = candExe",
            "                        Exit Function",
            "                    End If",
            "                End If",
            "            Next",
            "            On Error GoTo 0",
            "        End If",
            "    Next",
            "    FindPythonBinary = exeName",
            "End Function",
            "",
        ])

    if needs_pythonw:
        lines.extend([
            "Function ResolvePythonw(baseDir)",
            '    ResolvePythonw = FindPythonBinary(baseDir, "pythonw.exe")',
            "End Function",
            "",
        ])

    if needs_python:
        lines.extend([
            "Function ResolvePython(baseDir)",
            '    ResolvePython = FindPythonBinary(baseDir, "python.exe")',
            "End Function",
            "",
        ])

    for idx, it in enumerate(active_items, start=1):
        lines.extend(generate_single_vbs_block(it, idx, total, vbs_dir, use_rel, use_env))
        if interval_ms > 0 and idx < total:
            lines.append(f"WScript.Sleep {interval_ms}")
            lines.append("")

    if notify_done:
        lines.extend([
            "' 发送完成气泡至本地通知中心 (端口 15057，未开启则静默跳过)",
            "On Error Resume Next",
            "Dim http, jsonBody",
            'Set http = CreateObject("WinHttp.WinHttpRequest.5.1")',
            'http.Open "POST", "http://127.0.0.1:15057/toast", False',
            'http.SetRequestHeader "Content-Type", "application/json; charset=utf-8"',
            "http.SetTimeouts 100, 100, 100, 150",
            'jsonBody = "{""text"":""VBS 已按序执行 " & okCount & " 项 (报错/缺失 " & (failCount + missingCount) & " 项)"",""duration"":1800,""type"":""info""}"',
            "http.Send jsonBody",
            "On Error GoTo 0",
            "",
        ])

    lines.extend([
        "' 只要有任意一项报错或缺失，立即置顶弹出完整异常明细并停留等待确认",
        "If (failCount + missingCount) > 0 Then",
        f'    MsgBox "执行汇总：成功 " & okCount & "/{total} 项 | 报错 " & failCount & " 项 | 未找到 " & missingCount & " 项" & vbCrLf & vbCrLf & "异常详情：" & failLog, vbExclamation + vbSystemModal, "VBS 按序启动 - 报错详情"',
    ])

    if close_delay > 0:
        safe_title = vbs_escape_str(desc).replace("'", "")
        lines.extend([
            "Else",
            "    ' 全部启动项无报错执行完毕后，弹出实时数字跳动倒计时提示窗",
            "    Dim cdCmd",
            f'    cdCmd = "mshta.exe ""about:<meta http-equiv=\'X-UA-Compatible\' content=\'IE=edge\'><title>{safe_title}</title>" & _',
            '            "<body scroll=\'no\' style=\'margin:0;padding-top:24px;background:#18181B;color:#F4F4F5;font-family:Microsoft YaHei UI,Consolas,sans-serif;text-align:center;overflow:hidden\'>" & _',
            f'            "<div style=\'font-size:13px;font-weight:bold\'>所有启动项已按序执行完毕 (成功 " & okCount & "/{total} 项)</div>" & _',
            f'            "<div style=\'margin-top:8px;font-size:12px;color:#A1A1AA\'>窗口将在 <b id=\'n\' style=\'color:#FB7185;font-size:18px\'>{close_delay}</b> 秒后自动关闭...</div>" & _',
            f'            "<script>window.resizeTo(380,130);window.moveTo((screen.width-380)/2,(screen.height-130)/2);var c={close_delay};setInterval(function(){{c--;if(c<=0){{window.close();}}else{{document.getElementById(\'n\').innerText=c;}}}},1000);</script></body>"""',
            "    On Error Resume Next",
            "    shell.Run cdCmd, 1, False",
            "    On Error GoTo 0",
        ])

    lines.extend([
        "End If",
        "WScript.Quit 0",
    ])
    return "\r\n".join(lines) + "\r\n"


def create_category_badge_pixmap(category: str, is_dark: bool) -> QPixmap:
    cat = (category or "APP").upper()
    light_hex, dark_hex = TYPE_BADGE_COLORS.get(cat, ("#52525B", "#A1A1AA"))
    col = QColor(dark_hex if is_dark else light_hex)

    pm = QPixmap(34, 20)
    pm.fill(Qt.GlobalColor.transparent if hasattr(Qt, "GlobalColor") else Qt.transparent)
    painter = QPainter(pm)
    painter.setRenderHint(QPainter.RenderHint.Antialiasing if hasattr(QPainter, "RenderHint") else QPainter.Antialiasing)

    bg_col = QColor(col)
    bg_col.setAlpha(42 if is_dark else 26)
    painter.setBrush(QBrush(bg_col))
    painter.setPen(Qt.PenStyle.NoPen if hasattr(Qt, "PenStyle") else Qt.NoPen)
    painter.drawRoundedRect(0, 1, 34, 18, 5, 5)

    painter.setPen(col)
    painter.setFont(make_ui_font(7.5, bold=True))
    align_center = Qt.AlignmentFlag.AlignCenter if hasattr(Qt, "AlignmentFlag") else Qt.AlignCenter
    painter.drawText(QRect(0, 0, 34, 20), align_center, cat[:3])
    painter.end()
    return pm


# ------------------------------------------------------------------------------
# 4. Item Edit & Add Dialog (Styled identically to Main Card)
# ------------------------------------------------------------------------------
class VbsItemEditorDialog(QDialog):
    def __init__(self, item_data: dict = None, is_dark: bool = True, parent=None):
        super().__init__(parent)
        self.setWindowFlags(FLAG_DIALOG)
        self.setAttribute(WA_TRANSLUCENT)
        self.is_dark = is_dark
        self.item_data = dict(item_data) if item_data else {
            "name": "",
            "target_path": "",
            "work_dir": "",
            "args": "",
            "category": "APP",
            "launch_mode": "exe_normal",
            "wait_complete": False,
            "check_exists": True,
            "enabled": True,
        }
        self._drag_pos = None
        self.init_ui()
        self.apply_style()

    def init_ui(self):
        outer = QVBoxLayout(self)
        outer.setContentsMargins(10, 10, 10, 10)

        self.card = QWidget(self)
        self.card.setObjectName("dialogCard")
        shadow = QGraphicsDropShadowEffect(self)
        shadow.setBlurRadius(24)
        shadow.setOffset(0, 6)
        shadow.setColor(QColor(24, 24, 27, 65))
        self.card.setGraphicsEffect(shadow)

        layout = QVBoxLayout(self.card)
        layout.setContentsMargins(16, 14, 16, 14)
        layout.setSpacing(10)

        header = QHBoxLayout()
        self.title_lbl = QLabel("配置 VBS 按序启动项 / Edit Launch Item", self.card)
        self.title_lbl.setFont(make_ui_font(9.5, bold=True))
        header.addWidget(self.title_lbl)
        header.addStretch(1)
        layout.addLayout(header)

        path_row = QHBoxLayout()
        path_row.setSpacing(6)
        self.path_input = QLineEdit(self.item_data.get("target_path", ""), self.card)
        self.path_input.setFont(make_ui_font(8.5))
        self.path_input.setPlaceholderText("目标路径 (.py / .bat / .vbs / .exe / .lnk / .ahk / .ps1 / 文件夹)")
        self.path_input.textChanged.connect(self.on_path_changed)

        self.browse_btn = QPushButton("选择文件...", self.card)
        self.browse_btn.setCursor(CURSOR_POINTER)
        self.browse_btn.setFont(make_ui_font(8, bold=True))
        self.browse_btn.clicked.connect(self.browse_target_file)

        path_row.addWidget(self.path_input, 1)
        path_row.addWidget(self.browse_btn)
        layout.addLayout(path_row)

        self.name_input = QLineEdit(self.item_data.get("name", ""), self.card)
        self.name_input.setFont(make_ui_font(8.5))
        self.name_input.setPlaceholderText("注释名称 (例如: 清理旧 Python 进程)")
        layout.addWidget(self.name_input)

        mode_row = QHBoxLayout()
        mode_row.setSpacing(6)

        self.mode_combo = QComboBox(self.card)
        self.mode_combo.setFont(make_ui_font(8))
        self.mode_combo.setCursor(CURSOR_POINTER)
        self.mode_combo.addItem("模式: Python 无黑框后台静默 (pythonw, 0)", "pythonw_silent")
        self.mode_combo.addItem("模式: BAT/CMD 隐藏黑框静默运行 (cmd /c, 0)", "bat_hidden")
        self.mode_combo.addItem("模式: BAT/CMD 显示终端窗口运行 (cmd /c, 1)", "bat_visible")
        self.mode_combo.addItem("模式: 程序/快捷方式正常界面启动 (exe, lnk, ahk, 1)", "exe_normal")
        self.mode_combo.addItem("模式: 程序/脚本完全隐藏后台启动 (exe/ahk, 0)", "exe_hidden")
        self.mode_combo.addItem("模式: VBS/WSH 脚本静默运行 (wscript, 0)", "vbs_silent")
        self.mode_combo.addItem("模式: PowerShell 隐藏无窗运行 (Hidden, 0)", "ps1_hidden")
        self.mode_combo.addItem("模式: Python 保留终端窗口 (python, 1)", "python_console")
        self.mode_combo.addItem("模式: Java 后台无窗程序 (javaw -jar, 0)", "javaw_jar")
        self.mode_combo.addItem("模式: 管理员权限提权启动 (ShellExecute runas)", "run_admin")
        self.mode_combo.addItem("模式: MSI 安装包启动 (msiexec /i)", "msi_install")
        self.mode_combo.addItem("模式: 注册表静默导入 (regedit /s, 0)", "regedit_silent")
        self.mode_combo.addItem("模式: 资源管理器打开文件夹 (explorer.exe)", "open_folder")

        cur_mode = self.item_data.get("launch_mode", "exe_normal")
        m_idx = self.mode_combo.findData(cur_mode)
        self.mode_combo.setCurrentIndex(m_idx if m_idx >= 0 else 0)

        mode_row.addWidget(self.mode_combo, 1)
        layout.addLayout(mode_row)

        wd_row = QHBoxLayout()
        wd_row.setSpacing(6)
        self.workdir_input = QLineEdit(self.item_data.get("work_dir", ""), self.card)
        self.workdir_input.setFont(make_ui_font(8.5))
        self.workdir_input.setPlaceholderText("工作目录 (CurrentDirectory，留空默认文件所在目录)")

        self.wd_btn = QPushButton("选择目录", self.card)
        self.wd_btn.setCursor(CURSOR_POINTER)
        self.wd_btn.setFont(make_ui_font(8, bold=True))
        self.wd_btn.clicked.connect(self.browse_work_dir)

        wd_row.addWidget(self.workdir_input, 1)
        wd_row.addWidget(self.wd_btn)
        layout.addLayout(wd_row)

        self.args_input = QLineEdit(self.item_data.get("args", ""), self.card)
        self.args_input.setFont(make_ui_font(8.5))
        self.args_input.setPlaceholderText("附加启动参数 (可选，例如: --port 8080 --silent)")
        layout.addWidget(self.args_input)

        wait_row = QHBoxLayout()
        self.wait_chk = QCheckBox("等待此项执行完毕再启动下一项 (同步阻塞；常驻后台服务请勿勾选)", self.card)
        self.wait_chk.setFont(make_ui_font(8, bold=True))
        default_wait = detect_default_wait_complete(self.item_data.get("target_path", ""))
        self.wait_chk.setChecked(bool(self.item_data.get("wait_complete", default_wait)))
        wait_row.addWidget(self.wait_chk)
        layout.addLayout(wait_row)

        opt_row = QHBoxLayout()
        self.exists_chk = QCheckBox("生成 If fso.FileExists 存在性报错校验 (推荐)", self.card)
        self.exists_chk.setFont(make_ui_font(8))
        self.exists_chk.setChecked(bool(self.item_data.get("check_exists", True)))

        self.enabled_chk = QCheckBox("启用此项", self.card)
        self.enabled_chk.setFont(make_ui_font(8))
        self.enabled_chk.setChecked(bool(self.item_data.get("enabled", True)))

        opt_row.addWidget(self.exists_chk)
        opt_row.addStretch(1)
        opt_row.addWidget(self.enabled_chk)
        layout.addLayout(opt_row)

        footer = QHBoxLayout()
        footer.setSpacing(8)
        self.cancel_btn = QPushButton("取消", self.card)
        self.cancel_btn.setCursor(CURSOR_POINTER)
        self.cancel_btn.setFont(make_ui_font(8.5, bold=True))
        self.cancel_btn.clicked.connect(self.reject)

        self.save_btn = QPushButton("确定保存", self.card)
        self.save_btn.setCursor(CURSOR_POINTER)
        self.save_btn.setFont(make_ui_font(8.5, bold=True))
        self.save_btn.clicked.connect(self.on_accept)

        footer.addStretch(1)
        footer.addWidget(self.cancel_btn)
        footer.addWidget(self.save_btn)
        layout.addLayout(footer)

        outer.addWidget(self.card)
        self.resize(550, 380)

    def apply_style(self):
        if self.is_dark:
            bg = "#181A1F"
            bd = "1px solid rgba(255, 255, 255, 42)"
            fg = "#F4F4F5"
            ctrl_bg = "rgba(255, 255, 255, 22)"
            ctrl_hv = "rgba(255, 255, 255, 36)"
            rose = PALETTE_ROSE_LIGHT
            orange = PALETTE_ORANGE_LIGHT
        else:
            bg = "#FFFFFF"
            bd = "1px solid #E4E4E7"
            fg = PALETTE_BLACK
            ctrl_bg = "#F4F4F5"
            ctrl_hv = "#E4E4E7"
            rose = PALETTE_ROSE
            orange = PALETTE_ORANGE

        self.card.setStyleSheet(f"""
            QWidget#dialogCard {{
                {FONT_STYLE_BASE}
                background-color: {bg};
                border: {bd};
                border-radius: 12px;
            }}
        """)
        self.title_lbl.setStyleSheet(f"{FONT_STYLE_BASE} color: {fg}; background: transparent;")
        input_ss = f"""
            QLineEdit {{
                {FONT_STYLE_BASE}
                background-color: {ctrl_bg};
                color: {fg};
                border: none;
                border-radius: 6px;
                padding: 6px 10px;
            }}
            QLineEdit:focus {{
                background-color: {ctrl_hv};
            }}
        """
        for inp in (self.path_input, self.name_input, self.workdir_input, self.args_input):
            inp.setStyleSheet(input_ss)

        self.mode_combo.setStyleSheet(f"""
            QComboBox {{
                {FONT_STYLE_BASE}
                background-color: {ctrl_bg};
                color: {fg};
                border: none;
                border-radius: 6px;
                padding: 6px 10px;
            }}
            QComboBox QAbstractItemView {{
                background-color: {bg};
                color: {fg};
                selection-background-color: rgba(225, 29, 72, 35);
                selection-color: {rose};
            }}
        """)
        self.wait_chk.setStyleSheet(f"{FONT_STYLE_BASE} color: {orange}; background: transparent;")
        for chk in (self.exists_chk, self.enabled_chk):
            chk.setStyleSheet(f"{FONT_STYLE_BASE} color: {fg}; background: transparent;")

        sec_btn_ss = f"""
            QPushButton {{
                {FONT_STYLE_BASE}
                background-color: {ctrl_bg};
                color: {fg};
                border: none;
                border-radius: 6px;
                padding: 6px 12px;
            }}
            QPushButton:hover {{
                background-color: {ctrl_hv};
                color: {rose};
            }}
        """
        for b in (self.browse_btn, self.wd_btn, self.cancel_btn):
            b.setStyleSheet(sec_btn_ss)

        self.save_btn.setStyleSheet(f"""
            QPushButton {{
                {FONT_STYLE_BASE}
                background-color: {PALETTE_ROSE};
                color: #FFFFFF;
                border: none;
                border-radius: 6px;
                padding: 6px 16px;
            }}
            QPushButton:hover {{
                background-color: {PALETTE_ROSE_DEEP};
            }}
        """)

    def on_path_changed(self, text: str):
        p_str = text.strip().strip('"')
        if not p_str:
            return
        p = Path(resolve_user_path(p_str))
        if not self.name_input.text().strip() and p.stem:
            self.name_input.setText(f"启动 {p.stem}")
        if not self.workdir_input.text().strip() and p.parent and str(p.parent) != ".":
            self.workdir_input.setText(str(p.parent))

        mode = detect_default_launch_mode(p_str)
        idx = self.mode_combo.findData(mode)
        if idx >= 0:
            self.mode_combo.setCurrentIndex(idx)
        self.wait_chk.setChecked(detect_default_wait_complete(p_str))

    def browse_target_file(self):
        start_dir = str(DEFAULT_WORKSPACE_DIR)
        cur = resolve_user_path(self.path_input.text().strip().strip('"'))
        if cur and Path(cur).parent.exists():
            start_dir = str(Path(cur).parent)

        file_path, _ = QFileDialog.getOpenFileName(
            self,
            "选择要静默启动的脚本、快捷方式或程序",
            start_dir,
            "所有支持类型 (*.py *.pyw *.bat *.cmd *.vbs *.vbe *.exe *.lnk *.url *.ahk *.au3 *.ps1 *.jar *.msi *.wsf *.js *.reg *.msc);;Python 脚本 (*.py *.pyw);;批处理 / VBS (*.bat *.cmd *.vbs);;快捷方式 / 程序 (*.lnk *.url *.exe);;所有文件 (*.*)",
            options=OPT_NO_DEREF_LINKS
        )
        if file_path:
            norm = os.path.abspath(file_path)
            self.path_input.setText(norm)
            self.workdir_input.setText(str(Path(norm).parent))
            if not self.name_input.text().strip():
                self.name_input.setText(f"启动 {Path(norm).stem}")

    def browse_work_dir(self):
        start_dir = resolve_user_path(self.workdir_input.text().strip()) or str(DEFAULT_WORKSPACE_DIR)
        folder = QFileDialog.getExistingDirectory(self, "选择工作目录", start_dir)
        if folder:
            self.workdir_input.setText(os.path.abspath(folder))

    def on_accept(self):
        target = self.path_input.text().strip().strip('"')
        if not target:
            self.path_input.setFocus()
            return
        resolved_target = resolve_user_path(target)
        name = self.name_input.text().strip() or f"启动 {Path(resolved_target).stem}"
        wd = self.workdir_input.text().strip().strip('"') or str(Path(resolved_target).parent)

        self.item_data = {
            "name": name,
            "target_path": target,
            "work_dir": wd,
            "args": self.args_input.text().strip(),
            "category": detect_file_category(target),
            "launch_mode": self.mode_combo.currentData(),
            "wait_complete": self.wait_chk.isChecked(),
            "check_exists": self.exists_chk.isChecked(),
            "enabled": self.enabled_chk.isChecked(),
        }
        self.accept()

    def mousePressEvent(self, event):
        if event.button() == MOUSE_LEFT:
            gpos = event.globalPosition().toPoint() if hasattr(event, "globalPosition") else event.globalPos()
            self._drag_pos = gpos - self.frameGeometry().topLeft()

    def mouseMoveEvent(self, event):
        if self._drag_pos is not None:
            gpos = event.globalPosition().toPoint() if hasattr(event, "globalPosition") else event.globalPos()
            self.move(gpos - self._drag_pos)

    def mouseReleaseEvent(self, event):
        self._drag_pos = None


# ------------------------------------------------------------------------------
# 5. Live VBS Script Preview Dialog
# ------------------------------------------------------------------------------
class VbsPreviewDialog(QDialog):
    def __init__(self, script_text: str, is_dark: bool = True, parent=None):
        super().__init__(parent)
        self.setWindowFlags(FLAG_DIALOG)
        self.setAttribute(WA_TRANSLUCENT)
        self.script_text = script_text
        self.is_dark = is_dark
        self._drag_pos = None
        self.init_ui()

    def init_ui(self):
        outer = QVBoxLayout(self)
        outer.setContentsMargins(10, 10, 10, 10)

        card = QWidget(self)
        card.setObjectName("previewCard")
        shadow = QGraphicsDropShadowEffect(self)
        shadow.setBlurRadius(24)
        shadow.setOffset(0, 6)
        shadow.setColor(QColor(24, 24, 27, 65))
        card.setGraphicsEffect(shadow)

        layout = QVBoxLayout(card)
        layout.setContentsMargins(14, 12, 14, 12)
        layout.setSpacing(8)

        title = QLabel("VBS 按序启动脚本实时预览 (UTF-16 LE / WSH)", card)
        title.setFont(make_ui_font(9.5, bold=True))
        layout.addWidget(title)

        editor = QPlainTextEdit(card)
        editor.setPlainText(self.script_text)
        editor.setReadOnly(True)
        editor.setFont(make_ui_font(8.5))
        layout.addWidget(editor, 1)

        footer = QHBoxLayout()
        copy_btn = QPushButton("复制全部代码", card)
        copy_btn.setCursor(CURSOR_POINTER)
        copy_btn.setFont(make_ui_font(8.5, bold=True))
        copy_btn.clicked.connect(self._copy_and_notify)

        close_btn = QPushButton("关闭预览", card)
        close_btn.setCursor(CURSOR_POINTER)
        close_btn.setFont(make_ui_font(8.5, bold=True))
        close_btn.clicked.connect(self.accept)

        footer.addStretch(1)
        footer.addWidget(copy_btn)
        footer.addWidget(close_btn)
        layout.addLayout(footer)
        outer.addWidget(card)

        bg = "#181A1F" if self.is_dark else "#FFFFFF"
        bd = "1px solid rgba(255, 255, 255, 42)" if self.is_dark else "1px solid #E4E4E7"
        fg = "#F4F4F5" if self.is_dark else PALETTE_BLACK
        ed_bg = "rgba(255, 255, 255, 16)" if self.is_dark else "#F4F4F5"

        card.setStyleSheet(f"QWidget#previewCard {{ {FONT_STYLE_BASE} background-color: {bg}; border: {bd}; border-radius: 12px; }}")
        title.setStyleSheet(f"{FONT_STYLE_BASE} color: {fg}; background: transparent;")
        editor.setStyleSheet(f"QPlainTextEdit {{ {FONT_STYLE_BASE} background-color: {ed_bg}; color: {fg}; border: none; border-radius: 8px; padding: 8px; }}")
        copy_btn.setStyleSheet(f"QPushButton {{ {FONT_STYLE_BASE} background-color: {PALETTE_ORANGE}; color: #FFFFFF; border: none; border-radius: 6px; padding: 6px 14px; }}")
        close_btn.setStyleSheet(f"QPushButton {{ {FONT_STYLE_BASE} background-color: {PALETTE_ROSE}; color: #FFFFFF; border: none; border-radius: 6px; padding: 6px 14px; }}")

        self.resize(650, 540)

    def _copy_and_notify(self):
        QApplication.clipboard().setText(self.script_text)
        send_toast_notification("VBS 脚本源码已复制到剪贴板", 1500)

    def mousePressEvent(self, event):
        if event.button() == MOUSE_LEFT:
            gpos = event.globalPosition().toPoint() if hasattr(event, "globalPosition") else event.globalPos()
            self._drag_pos = gpos - self.frameGeometry().topLeft()

    def mouseMoveEvent(self, event):
        if self._drag_pos is not None:
            gpos = event.globalPosition().toPoint() if hasattr(event, "globalPosition") else event.globalPos()
            self.move(gpos - self._drag_pos)

    def mouseReleaseEvent(self, event):
        self._drag_pos = None


# ------------------------------------------------------------------------------
# 6. Launcher Item Row Widget (with One-Click Sync/Async Toggle Pill)
# ------------------------------------------------------------------------------
class VbsLauncherRowWidget(QWidget):
    test_clicked = Signal(int)
    edit_clicked = Signal(int)
    delete_clicked = Signal(int)
    wait_toggled = Signal(int)

    def __init__(self, row_idx: int, item_data: dict, transparency: int = DEFAULT_TRANSPARENCY, parent=None):
        super().__init__(parent)
        self.row_idx = row_idx
        self.item_data = item_data
        self.is_selected = False
        self.transparency = clamp_transparency(transparency)

        self.setObjectName("launcherRow")
        self.setFixedHeight(44)
        self.setAttribute(Qt.WidgetAttribute.WA_StyledBackground if hasattr(Qt, "WidgetAttribute") else Qt.WA_StyledBackground, True)

        layout = QHBoxLayout(self)
        layout.setContentsMargins(6, 3, 4, 3)
        layout.setSpacing(6)

        self.index_lbl = QLabel(f"{self.row_idx + 1:02d}", self)
        self.index_lbl.setFixedWidth(22)
        self.index_lbl.setFont(make_ui_font(8.5, bold=True))
        self.index_lbl.setAlignment(Qt.AlignmentFlag.AlignCenter if hasattr(Qt, "AlignmentFlag") else Qt.AlignCenter)
        layout.addWidget(self.index_lbl)

        self.badge_lbl = QLabel(self)
        self.badge_lbl.setFixedSize(34, 20)
        self.badge_lbl.setAlignment(Qt.AlignmentFlag.AlignCenter if hasattr(Qt, "AlignmentFlag") else Qt.AlignCenter)
        layout.addWidget(self.badge_lbl)

        text_box = QVBoxLayout()
        text_box.setContentsMargins(0, 0, 0, 0)
        text_box.setSpacing(1)

        enabled = item_data.get("enabled", True)
        title_str = item_data.get("name", "未命名")
        if not enabled:
            title_str = f"[禁用] {title_str}"

        self.title_lbl = QLabel(title_str, self)
        self.title_lbl.setFont(make_ui_font(8.5, bold=True))
        self.title_lbl.setToolTip(item_data.get("target_path", ""))

        mode_tag = item_data.get("launch_mode", "exe_normal")
        sub_str = f"[{mode_tag}] {item_data.get('target_path', '')}"
        self.sub_lbl = QLabel(sub_str, self)
        self.sub_lbl.setFont(make_ui_font(7.5, bold=False))
        self.sub_lbl.setToolTip(sub_str)

        text_box.addWidget(self.title_lbl)
        text_box.addWidget(self.sub_lbl)
        layout.addLayout(text_box, 1)

        # One-Click Sync Wait vs Async Pill Button
        is_wait = bool(item_data.get("wait_complete", detect_default_wait_complete(item_data.get("target_path", ""))))
        self.wait_btn = QPushButton("同步等待" if is_wait else "异步拉起", self)
        self.wait_btn.setFixedHeight(22)
        self.wait_btn.setCursor(CURSOR_POINTER)
        self.wait_btn.setFont(make_ui_font(7.5, bold=True))
        self.wait_btn.setToolTip(
            "当前：同步等待此项彻底执行完毕后再启动下一项（点击切换为异步拉起）"
            if is_wait else
            "当前：异步拉起后立即继续下一项，适合常驻后台服务（点击切换为同步等待）"
        )
        self.wait_btn.clicked.connect(lambda: self.wait_toggled.emit(self.row_idx))
        layout.addWidget(self.wait_btn)

        self.run_btn = QPushButton("\u25b6", self)
        self.run_btn.setFixedSize(26, 26)
        self.run_btn.setCursor(CURSOR_POINTER)
        self.run_btn.setToolTip("立即测试启动此项")
        self.run_btn.setFont(make_ui_font(9.5, bold=True))
        self.run_btn.clicked.connect(lambda: self.test_clicked.emit(self.row_idx))
        layout.addWidget(self.run_btn)

        self.edit_btn = QPushButton("\u270e", self)
        self.edit_btn.setFixedSize(26, 26)
        self.edit_btn.setCursor(CURSOR_POINTER)
        self.edit_btn.setToolTip("编辑路径与启动参数")
        self.edit_btn.setFont(make_ui_font(11, bold=True))
        self.edit_btn.clicked.connect(lambda: self.edit_clicked.emit(self.row_idx))
        layout.addWidget(self.edit_btn)

        self.del_btn = QPushButton("\u00d7", self)
        self.del_btn.setFixedSize(26, 26)
        self.del_btn.setCursor(CURSOR_POINTER)
        self.del_btn.setToolTip("移除此项")
        self.del_btn.setFont(make_ui_font(14, bold=True))
        self.del_btn.clicked.connect(lambda: self.delete_clicked.emit(self.row_idx))
        layout.addWidget(self.del_btn)

        self.update_style(False, self.transparency)

    def update_style(self, selected: bool, transparency: int = None):
        self.is_selected = selected
        if transparency is not None:
            self.transparency = clamp_transparency(transparency)

        is_dark = (self.transparency > 0)
        enabled = self.item_data.get("enabled", True)
        is_wait = bool(self.item_data.get("wait_complete", detect_default_wait_complete(self.item_data.get("target_path", ""))))
        self.badge_lbl.setPixmap(create_category_badge_pixmap(self.item_data.get("category", "APP"), is_dark))

        if not is_dark:
            if selected:
                bg = "rgba(225, 29, 72, 22)"
                hover_bg = "rgba(225, 29, 72, 34)"
                idx_col = PALETTE_ROSE
                title_col = PALETTE_ROSE_DEEP
                sub_col = PALETTE_ROSE
            elif not enabled:
                bg = "transparent"
                hover_bg = "rgba(24, 24, 27, 12)"
                idx_col = "#A1A1AA"
                title_col = "#A1A1AA"
                sub_col = "#A1A1AA"
            else:
                bg = "transparent"
                hover_bg = "rgba(24, 24, 27, 14)"
                idx_col = PALETTE_BLACK_SUB
                title_col = PALETTE_BLACK
                sub_col = PALETTE_BLACK_SUB

            btn_base = PALETTE_BLACK_SUB
            run_hv_bg = "rgba(194, 65, 12, 26)"
            run_hv_fg = PALETTE_ORANGE
            del_hv_bg = "rgba(225, 29, 72, 26)"
            del_hv_fg = PALETTE_ROSE
            if is_wait:
                wait_bg = "rgba(194, 65, 12, 28)"
                wait_fg = PALETTE_ORANGE
                wait_hv = "rgba(194, 65, 12, 46)"
            else:
                wait_bg = "rgba(24, 24, 27, 14)"
                wait_fg = PALETTE_BLACK_SUB
                wait_hv = "rgba(24, 24, 27, 26)"
        else:
            if selected:
                bg = "rgba(244, 63, 94, 38)"
                hover_bg = "rgba(244, 63, 94, 54)"
                idx_col = PALETTE_ROSE_LIGHT
                title_col = "#FFE4E6"
                sub_col = PALETTE_ROSE_LIGHT
            elif not enabled:
                bg = "transparent"
                hover_bg = "rgba(255, 255, 255, 16)"
                idx_col = "#71717A"
                title_col = "#71717A"
                sub_col = "#71717A"
            else:
                bg = "transparent"
                hover_bg = "rgba(255, 255, 255, 22)"
                idx_col = "#A1A1AA"
                title_col = "#F4F4F5"
                sub_col = "#A1A1AA"

            btn_base = "#A1A1AA"
            run_hv_bg = "rgba(251, 146, 60, 38)"
            run_hv_fg = PALETTE_ORANGE_LIGHT
            del_hv_bg = "rgba(244, 63, 94, 38)"
            del_hv_fg = PALETTE_ROSE_LIGHT
            if is_wait:
                wait_bg = "rgba(251, 146, 60, 36)"
                wait_fg = PALETTE_ORANGE_LIGHT
                wait_hv = "rgba(251, 146, 60, 56)"
            else:
                wait_bg = "rgba(255, 255, 255, 18)"
                wait_fg = "#A1A1AA"
                wait_hv = "rgba(255, 255, 255, 32)"

        self.setStyleSheet(f"""
            QWidget#launcherRow {{
                background-color: {bg};
                border: none;
                border-radius: 7px;
            }}
            QWidget#launcherRow:hover {{
                background-color: {hover_bg};
                border: none;
            }}
        """)
        self.index_lbl.setStyleSheet(f"{FONT_STYLE_BASE} color: {idx_col}; background: transparent;")
        self.title_lbl.setStyleSheet(f"{FONT_STYLE_BASE} color: {title_col}; background: transparent;")
        self.sub_lbl.setStyleSheet(f"{FONT_STYLE_BASE} color: {sub_col}; background: transparent;")

        self.wait_btn.setStyleSheet(f"""
            QPushButton {{
                {FONT_STYLE_BASE}
                background-color: {wait_bg};
                color: {wait_fg};
                border: none;
                border-radius: 5px;
                padding: 2px 7px;
            }}
            QPushButton:hover {{
                background-color: {wait_hv};
            }}
        """)

        self.run_btn.setStyleSheet(f"""
            QPushButton {{ {FONT_STYLE_BASE} background: transparent; color: {btn_base}; border: none; border-radius: 6px; }}
            QPushButton:hover {{ background-color: {run_hv_bg}; color: {run_hv_fg}; }}
        """)
        self.edit_btn.setStyleSheet(f"""
            QPushButton {{ {FONT_STYLE_BASE} background: transparent; color: {btn_base}; border: none; border-radius: 6px; }}
            QPushButton:hover {{ background-color: {run_hv_bg}; color: {run_hv_fg}; }}
        """)
        self.del_btn.setStyleSheet(f"""
            QPushButton {{ {FONT_STYLE_BASE} background: transparent; color: {btn_base}; border: none; border-radius: 6px; }}
            QPushButton:hover {{ background-color: {del_hv_bg}; color: {del_hv_fg}; }}
        """)


# ------------------------------------------------------------------------------
# 7. Main Panel Window
# ------------------------------------------------------------------------------
class VbsLauncherBuilderPanel(QWidget):
    RESIZE_MARGIN = 12

    def __init__(self):
        super().__init__()
        self.setWindowFlags(FLAG_WINDOW)
        self.setAttribute(WA_TRANSLUCENT)
        self.setMouseTracking(True)
        self.setAcceptDrops(True)

        self.cfg = load_config()
        self.transparency = clamp_transparency(self.cfg.get("transparency", DEFAULT_TRANSPARENCY))
        self.is_setting_open = False

        # Drag & Edge-Resize state
        self._is_dragging = False
        self._drag_offset = None
        self._resize_edges = ""
        self._resize_start_global = None
        self._resize_start_geom = None

        self.save_timer = QTimer(self)
        self.save_timer.setSingleShot(True)
        self.save_timer.timeout.connect(self.persist_config)

        self.init_ui()
        self.update_status_preview()
        self.apply_transparency_theme(self.transparency, save=False)
        self.render_list()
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

        # --- 1. Draggable Header Bar ---
        self.header_bar = QWidget(self.card)
        self.header_bar.setMouseTracking(True)
        self.header_bar.setCursor(CURSOR_SIZEALL)
        header = QHBoxLayout(self.header_bar)
        header.setContentsMargins(2, 0, 2, 0)
        header.setSpacing(6)

        self.count_lbl = QLabel("0 items", self.header_bar)
        self.count_lbl.setFont(make_ui_font(8.5, bold=True))

        self.header_title_lbl = QLabel("VBS 按序静默启动生成器", self.header_bar)
        self.header_title_lbl.setFont(make_ui_font(8.5, bold=True))

        self.import_vbs_btn = QPushButton("导入VBS", self.header_bar)
        self.import_vbs_btn.setCursor(CURSOR_POINTER)
        self.import_vbs_btn.setToolTip("从现有 .vbs 脚本解析导入启动项")
        self.import_vbs_btn.setFont(make_ui_font(8, bold=True))
        self.import_vbs_btn.clicked.connect(self.import_from_existing_vbs)

        self.setting_btn = QPushButton("setting", self.header_bar)
        self.setting_btn.setCursor(CURSOR_POINTER)
        self.setting_btn.setToolTip("设置窗口透明度与路径变量规则")
        self.setting_btn.setFont(make_ui_font(8, bold=True))
        self.setting_btn.clicked.connect(self.toggle_setting_panel)

        self.close_win_btn = QPushButton("\u00d7", self.header_bar)
        self.close_win_btn.setFixedSize(24, 24)
        self.close_win_btn.setCursor(CURSOR_POINTER)
        self.close_win_btn.setToolTip("关闭窗口")
        self.close_win_btn.setFont(make_ui_font(13, bold=True))
        self.close_win_btn.clicked.connect(self.close)

        header.addWidget(self.count_lbl)
        header.addWidget(self.header_title_lbl)
        header.addStretch(1)
        header.addWidget(self.import_vbs_btn)
        header.addWidget(self.setting_btn)
        header.addWidget(self.close_win_btn)
        card_layout.addWidget(self.header_bar)

        # --- 2. Collapsible Setting Panel (Transparency + Path & Backup Rules) ---
        self.setting_panel = QFrame(self.card)
        self.setting_panel.setObjectName("settingPanel")
        self.setting_panel.setVisible(False)
        cp_layout = QVBoxLayout(self.setting_panel)
        cp_layout.setContentsMargins(10, 8, 10, 8)
        cp_layout.setSpacing(6)

        cp_top = QHBoxLayout()
        self.cp_title_lbl = QLabel("Setting · 界面透明度", self.setting_panel)
        self.cp_title_lbl.setFont(make_ui_font(8.5, bold=True))
        self.opacity_val_lbl = QLabel("", self.setting_panel)
        self.opacity_val_lbl.setFont(make_ui_font(8, bold=True))
        cp_top.addWidget(self.cp_title_lbl)
        cp_top.addStretch(1)
        cp_top.addWidget(self.opacity_val_lbl)
        cp_layout.addLayout(cp_top)

        self.opacity_slider = QSlider(ORIENT_HORIZONTAL, self.setting_panel)
        self.opacity_slider.setRange(0, 95)
        self.opacity_slider.setValue(self.transparency)
        self.opacity_slider.setCursor(CURSOR_POINTER)
        self.opacity_slider.valueChanged.connect(lambda v: self.apply_transparency_theme(v, save=True))
        cp_layout.addWidget(self.opacity_slider)

        preset_row = QHBoxLayout()
        preset_row.setSpacing(5)
        self.preset_buttons = []
        for label_txt, preset_val in [("0% 白底", 0), ("30% 默认", 30), ("50%", 50), ("70%", 70), ("95%", 95)]:
            btn = QPushButton(label_txt, self.setting_panel)
            btn.setCursor(CURSOR_POINTER)
            btn.setFont(make_ui_font(7.5, bold=True))
            btn.clicked.connect(lambda checked=False, v=preset_val: self.opacity_slider.setValue(v))
            preset_row.addWidget(btn)
            self.preset_buttons.append((btn, preset_val))
        cp_layout.addLayout(preset_row)

        vbs_opt_row1 = QHBoxLayout()
        vbs_opt_row1.setSpacing(10)
        self.env_var_chk = QCheckBox("忽略系统用户名 (转 %USERPROFILE% / %APPDATA% 变量，便于跨机迁移)", self.setting_panel)
        self.env_var_chk.setFont(make_ui_font(8))
        self.env_var_chk.setToolTip("自动将当前系统用户路径转为通用环境变量，复制粘贴到任意文件夹或电脑均可定位")
        self.env_var_chk.setChecked(bool(self.cfg.get("use_env_vars", True)))
        self.env_var_chk.stateChanged.connect(self.on_meta_changed)

        self.notify_chk = QCheckBox("完成发通知", self.setting_panel)
        self.notify_chk.setFont(make_ui_font(8))
        self.notify_chk.setToolTip("VBS 启动全部项目后向 15057 端口发送一条轻提示")
        self.notify_chk.setChecked(bool(self.cfg.get("notify_on_complete", False)))
        self.notify_chk.stateChanged.connect(self.on_meta_changed)

        vbs_opt_row1.addWidget(self.env_var_chk)
        vbs_opt_row1.addWidget(self.notify_chk)
        vbs_opt_row1.addStretch(1)
        cp_layout.addLayout(vbs_opt_row1)

        vbs_opt_row2 = QHBoxLayout()
        vbs_opt_row2.setSpacing(10)
        self.rel_path_chk = QCheckBox("同目录优先 scriptDir 相对路径 (默认关闭)", self.setting_panel)
        self.rel_path_chk.setFont(make_ui_font(8))
        self.rel_path_chk.setToolTip("仅当 VBS 与目标程序始终放在同一文件夹时开启；默认关闭以避免复制移动后路径漂移")
        self.rel_path_chk.setChecked(bool(self.cfg.get("use_relative_dir", False)))
        self.rel_path_chk.stateChanged.connect(self.on_meta_changed)

        self.desktop_backup_chk = QCheckBox("生成时备份到桌面", self.setting_panel)
        self.desktop_backup_chk.setFont(make_ui_font(8))
        self.desktop_backup_chk.setToolTip("生成 VBS 时自动在当前用户桌面保存一份副本")
        self.desktop_backup_chk.setChecked(bool(self.cfg.get("backup_to_desktop", True)))
        self.desktop_backup_chk.stateChanged.connect(self.on_meta_changed)

        self.auto_copy_file_chk = QCheckBox("复制文件到剪贴板", self.setting_panel)
        self.auto_copy_file_chk.setFont(make_ui_font(8))
        self.auto_copy_file_chk.setToolTip("生成 .vbs 文件后自动将文件本身放入剪贴板，可直接 Ctrl+V 粘贴到任意文件夹")
        self.auto_copy_file_chk.setChecked(bool(self.cfg.get("auto_copy_file", True)))
        self.auto_copy_file_chk.stateChanged.connect(self.on_meta_changed)

        vbs_opt_row2.addWidget(self.rel_path_chk)
        vbs_opt_row2.addWidget(self.desktop_backup_chk)
        vbs_opt_row2.addWidget(self.auto_copy_file_chk)
        vbs_opt_row2.addStretch(1)
        cp_layout.addLayout(vbs_opt_row2)

        card_layout.addWidget(self.setting_panel)

        # --- 3. Custom Script Filename, Description, Countdown, Interval, Admin & Directory ---
        meta_box = QVBoxLayout()
        meta_box.setSpacing(5)

        name_title_row = QHBoxLayout()
        name_title_row.setSpacing(6)

        self.vbs_filename_input = QLineEdit(self.cfg.get("vbs_filename", "run_silent_launcher.vbs"), self.card)
        self.vbs_filename_input.setFont(make_ui_font(8.5, bold=True))
        self.vbs_filename_input.setPlaceholderText("自定义脚本名 (例如: run.vbs)")
        self.vbs_filename_input.setToolTip("输入新生成的 .vbs 脚本文件名（自动补全 .vbs 后缀）")
        self.vbs_filename_input.textChanged.connect(self.on_meta_changed)

        self.script_desc_input = QLineEdit(self.cfg.get("script_desc", "按序管理员权限静默启动组件"), self.card)
        self.script_desc_input.setFont(make_ui_font(8.5))
        self.script_desc_input.setPlaceholderText("VBS 脚本注释描述")
        self.script_desc_input.textChanged.connect(self.on_meta_changed)

        name_title_row.addWidget(self.vbs_filename_input, 1)
        name_title_row.addWidget(self.script_desc_input, 1)
        meta_box.addLayout(name_title_row)

        dir_filter_row = QHBoxLayout()
        dir_filter_row.setSpacing(6)

        self.output_dir_input = QLineEdit(self.cfg.get("output_dir", str(DEFAULT_WORKSPACE_DIR)), self.card)
        self.output_dir_input.setFont(make_ui_font(8.5))
        self.output_dir_input.setPlaceholderText("保存目录路径...")
        self.output_dir_input.textChanged.connect(self.on_meta_changed)

        self.desktop_dir_btn = QPushButton("桌面", self.card)
        self.desktop_dir_btn.setCursor(CURSOR_POINTER)
        self.desktop_dir_btn.setToolTip("将主保存目录设为桌面")
        self.desktop_dir_btn.setFont(make_ui_font(8, bold=True))
        self.desktop_dir_btn.clicked.connect(self.set_output_to_desktop)

        self.select_dir_btn = QPushButton("目录", self.card)
        self.select_dir_btn.setCursor(CURSOR_POINTER)
        self.select_dir_btn.setToolTip("选择 .vbs 保存文件夹")
        self.select_dir_btn.setFont(make_ui_font(8, bold=True))
        self.select_dir_btn.clicked.connect(self.choose_output_dir)

        self.search_input = QLineEdit(self.card)
        self.search_input.setFont(make_ui_font(8.5))
        self.search_input.setPlaceholderText("filter 过滤...")
        self.search_input.setClearButtonEnabled(True)
        self.search_input.textChanged.connect(self.render_list)

        dir_filter_row.addWidget(self.output_dir_input, 3)
        dir_filter_row.addWidget(self.desktop_dir_btn)
        dir_filter_row.addWidget(self.select_dir_btn)
        dir_filter_row.addWidget(self.search_input, 2)
        meta_box.addLayout(dir_filter_row)

        # Timing & Privilege Row: Post-Completion Behavior + Step Interval + Admin UAC
        timing_priv_row = QHBoxLayout()
        timing_priv_row.setSpacing(6)

        self.close_delay_spin = QSpinBox(self.card)
        self.close_delay_spin.setFont(make_ui_font(8, bold=True))
        self.close_delay_spin.setRange(0, 300)
        self.close_delay_spin.setPrefix("完结倒计时: ")
        self.close_delay_spin.setSuffix(" 秒")
        self.close_delay_spin.setSpecialValueText("不弹窗倒计时 (仅报错提示)")
        self.close_delay_spin.setToolTip("默认 0：正常执行完毕后静默结束不弹窗，仅在发生报错时弹出详细报错框；设为大于 0 则完成后显示实时倒计时提示窗")
        self.close_delay_spin.setValue(int(self.cfg.get("close_delay", DEFAULT_CLOSE_DELAY)))
        self.close_delay_spin.valueChanged.connect(self.on_meta_changed)

        self.interval_spin = QSpinBox(self.card)
        self.interval_spin.setFont(make_ui_font(8))
        self.interval_spin.setRange(0, 60000)
        self.interval_spin.setSingleStep(100)
        self.interval_spin.setPrefix("项间额外延迟: ")
        self.interval_spin.setSuffix(" ms")
        self.interval_spin.setSpecialValueText("项间延迟: 0 ms")
        self.interval_spin.setToolTip("前一项完成后，额外等待多少毫秒再启动下一项")
        self.interval_spin.setValue(int(self.cfg.get("launch_interval_ms", DEFAULT_LAUNCH_INTERVAL)))
        self.interval_spin.valueChanged.connect(self.on_meta_changed)

        self.admin_chk = QCheckBox("管理员最高权限 (UAC)", self.card)
        self.admin_chk.setFont(make_ui_font(8, bold=True))
        self.admin_chk.setToolTip("开启后，运行生成的 .vbs 时自动申请管理员权限，无限制执行 taskkill 及系统命令")
        self.admin_chk.setChecked(bool(self.cfg.get("run_as_admin", True)))
        self.admin_chk.stateChanged.connect(self.on_meta_changed)

        timing_priv_row.addWidget(self.close_delay_spin)
        timing_priv_row.addWidget(self.interval_spin)
        timing_priv_row.addWidget(self.admin_chk, 1)
        meta_box.addLayout(timing_priv_row)

        card_layout.addLayout(meta_box)

        # --- 4. Quick Add / Reorder Toolbar ---
        action_bar = QHBoxLayout()
        action_bar.setSpacing(5)

        self.add_files_btn = QPushButton("+ 添加文件 / 快捷方式 (支持直接拖入)", self.card)
        self.add_files_btn.setCursor(CURSOR_POINTER)
        self.add_files_btn.setFont(make_ui_font(8, bold=True))
        self.add_files_btn.clicked.connect(self.add_files_batch)

        self.add_custom_btn = QPushButton("+ 手动填写", self.card)
        self.add_custom_btn.setCursor(CURSOR_POINTER)
        self.add_custom_btn.setFont(make_ui_font(8, bold=True))
        self.add_custom_btn.clicked.connect(self.add_item_manually)

        self.up_btn = QPushButton("↑", self.card)
        self.up_btn.setFixedWidth(28)
        self.up_btn.setCursor(CURSOR_POINTER)
        self.up_btn.setToolTip("上移顺序")
        self.up_btn.setFont(make_ui_font(8.5, bold=True))
        self.up_btn.clicked.connect(lambda: self.move_selected_item(-1))

        self.down_btn = QPushButton("↓", self.card)
        self.down_btn.setFixedWidth(28)
        self.down_btn.setCursor(CURSOR_POINTER)
        self.down_btn.setToolTip("下移顺序")
        self.down_btn.setFont(make_ui_font(8.5, bold=True))
        self.down_btn.clicked.connect(lambda: self.move_selected_item(1))

        action_bar.addWidget(self.add_files_btn, 1)
        action_bar.addWidget(self.add_custom_btn)
        action_bar.addWidget(self.up_btn)
        action_bar.addWidget(self.down_btn)
        card_layout.addLayout(action_bar)

        # --- 5. Launcher Items List ---
        self.list_widget = QListWidget(self.card)
        self.list_widget.setVerticalScrollMode(SCROLL_PER_PIXEL)
        self.list_widget.setHorizontalScrollBarPolicy(
            Qt.ScrollBarPolicy.ScrollBarAlwaysOff if hasattr(Qt, "ScrollBarPolicy") else Qt.ScrollBarAlwaysOff
        )
        self.list_widget.setSpacing(2)
        self.list_widget.setContextMenuPolicy(CONTEXT_CUSTOM)
        self.list_widget.currentRowChanged.connect(self.on_row_selected)
        self.list_widget.itemDoubleClicked.connect(self.on_item_double_clicked)
        self.list_widget.customContextMenuRequested.connect(self.on_context_menu)
        card_layout.addWidget(self.list_widget, 1)

        # --- 6. Live Status & Footer Action Bar ---
        self.status_lbl = QLabel("", self.card)
        self.status_lbl.setFont(make_ui_font(7.5))
        card_layout.addWidget(self.status_lbl)

        footer = QHBoxLayout()
        footer.setSpacing(6)

        self.preview_btn = QPushButton("预览代码", self.card)
        self.preview_btn.setCursor(CURSOR_POINTER)
        self.preview_btn.setFont(make_ui_font(8, bold=True))
        self.preview_btn.clicked.connect(self.open_preview_dialog)

        self.copy_code_btn = QPushButton("复制代码", self.card)
        self.copy_code_btn.setCursor(CURSOR_POINTER)
        self.copy_code_btn.setToolTip("复制 VBS 脚本纯文本代码到剪贴板")
        self.copy_code_btn.setFont(make_ui_font(8, bold=True))
        self.copy_code_btn.clicked.connect(self.copy_vbs_script_only)

        self.test_vbs_btn = QPushButton("生成并运行", self.card)
        self.test_vbs_btn.setCursor(CURSOR_POINTER)
        self.test_vbs_btn.setToolTip("生成 VBS 并立即以设定的权限运行（若首项含 taskkill 会同时关闭本生成器界面）")
        self.test_vbs_btn.setFont(make_ui_font(8, bold=True))
        self.test_vbs_btn.clicked.connect(lambda: self.generate_vbs_file(run_after=True))

        self.generate_btn = QPushButton("生成并复制文件", self.card)
        self.generate_btn.setCursor(CURSOR_POINTER)
        self.generate_btn.setToolTip("保存到目标目录 + 备份一份到桌面 + 将 .vbs 文件复制到剪贴板")
        self.generate_btn.setFont(make_ui_font(8.5, bold=True))
        self.generate_btn.clicked.connect(lambda: self.generate_vbs_file(run_after=False))

        footer.addWidget(self.preview_btn)
        footer.addWidget(self.copy_code_btn)
        footer.addStretch(1)
        footer.addWidget(self.test_vbs_btn)
        footer.addWidget(self.generate_btn)
        card_layout.addLayout(footer)

        outer.addWidget(self.card)
        self.setMinimumSize(510, 520)
        self.resize(DEFAULT_PANEL_WIDTH, DEFAULT_PANEL_HEIGHT)

    # --- Drag-and-Drop Files / Shortcuts / Folders into Panel ---
    def dragEnterEvent(self, event):
        if event.mimeData().hasUrls():
            event.acceptProposedAction()

    def dropEvent(self, event):
        urls = event.mimeData().urls()
        added = 0
        for u in urls:
            local_p = u.toLocalFile()
            if local_p and os.path.exists(local_p):
                self.cfg["items"].append(build_default_item_from_path(local_p))
                added += 1
        if added > 0:
            self.persist_config()
            self.render_list()
            self.set_status(f"已拖入添加 {added} 个启动项")
            send_toast_notification(f"已添加 {added} 个启动项", 1500)

    # --- Config & Metadata Sync ---
    def set_status(self, msg: str):
        self.status_lbl.setText(msg)
        self.status_lbl.setToolTip(msg)

    def update_status_preview(self):
        out_path = self.get_resolved_output_path()
        priv = "管理员最高权限" if self.admin_chk.isChecked() else "标准权限"
        cd = int(self.close_delay_spin.value())
        cd_txt = f"完结倒计时 {cd}s" if cd > 0 else "无倒计时·仅报错弹窗"
        self.set_status(f"输出: {out_path}  [{priv} · {cd_txt}]")

    def get_resolved_output_path(self) -> Path:
        out_dir = resolve_user_path(self.output_dir_input.text().strip()) or str(DEFAULT_WORKSPACE_DIR)
        fname = normalize_vbs_filename(self.vbs_filename_input.text())
        return Path(os.path.abspath(out_dir)) / fname

    def on_meta_changed(self):
        self.cfg["vbs_filename"] = self.vbs_filename_input.text().strip()
        self.cfg["output_dir"] = self.output_dir_input.text().strip()
        self.cfg["script_desc"] = self.script_desc_input.text().strip()
        self.cfg["launch_interval_ms"] = int(self.interval_spin.value())
        self.cfg["close_delay"] = int(self.close_delay_spin.value())
        self.cfg["run_as_admin"] = self.admin_chk.isChecked()
        self.cfg["use_relative_dir"] = self.rel_path_chk.isChecked()
        self.cfg["use_env_vars"] = self.env_var_chk.isChecked()
        self.cfg["notify_on_complete"] = self.notify_chk.isChecked()
        self.cfg["backup_to_desktop"] = self.desktop_backup_chk.isChecked()
        self.cfg["auto_copy_file"] = self.auto_copy_file_chk.isChecked()
        self.update_status_preview()
        self.save_timer.start(250)

    def persist_config(self):
        self.cfg["transparency"] = self.transparency
        save_config(self.cfg)

    def set_output_to_desktop(self):
        desktop = os.path.abspath(str(get_desktop_dir()))
        self.output_dir_input.setText(desktop)
        self.on_meta_changed()
        send_toast_notification("已将保存目录设为桌面", 1400)

    def choose_output_dir(self):
        cur_dir = resolve_user_path(self.output_dir_input.text().strip()) or str(DEFAULT_WORKSPACE_DIR)
        folder = QFileDialog.getExistingDirectory(self, "选择生成的 VBS 脚本保存目录", cur_dir)
        if folder:
            self.output_dir_input.setText(os.path.abspath(folder))
            self.on_meta_changed()

    # --- Add / Edit / Move / Remove / Toggle Wait Items ---
    def add_files_batch(self):
        files, _ = QFileDialog.getOpenFileNames(
            self,
            "批量选择要静默启动的文件或快捷方式 (可多选)",
            str(DEFAULT_WORKSPACE_DIR),
            "所有支持类型 (*.py *.pyw *.bat *.cmd *.vbs *.vbe *.exe *.lnk *.url *.ahk *.au3 *.ps1 *.jar *.msi *.wsf *.js *.reg *.msc);;Python (*.py *.pyw);;批处理 / VBS (*.bat *.cmd *.vbs);;快捷方式 / 程序 (*.lnk *.url *.exe);;所有文件 (*.*)",
            options=OPT_NO_DEREF_LINKS
        )
        if not files:
            return
        for f in files:
            self.cfg["items"].append(build_default_item_from_path(f))
        self.persist_config()
        self.render_list()
        self.set_status(f"已添加 {len(files)} 个启动项")
        send_toast_notification(f"已添加 {len(files)} 个启动项", 1500)

    def add_item_manually(self):
        dlg = VbsItemEditorDialog(None, is_dark=(self.transparency > 0), parent=self)
        if dlg.exec():
            self.cfg["items"].append(dlg.item_data)
            self.persist_config()
            self.render_list(select_idx=len(self.cfg["items"]) - 1)

    def edit_item_at(self, idx: int):
        items = self.cfg.get("items", [])
        if idx < 0 or idx >= len(items):
            return
        dlg = VbsItemEditorDialog(items[idx], is_dark=(self.transparency > 0), parent=self)
        if dlg.exec():
            items[idx] = dlg.item_data
            self.persist_config()
            self.render_list(select_idx=idx)

    def toggle_wait_at(self, idx: int):
        items = self.cfg.get("items", [])
        if 0 <= idx < len(items):
            cur_val = bool(items[idx].get("wait_complete", detect_default_wait_complete(items[idx].get("target_path", ""))))
            new_val = not cur_val
            items[idx]["wait_complete"] = new_val
            self.persist_config()
            self.render_list(select_idx=idx)
            state_str = "同步等待完成后继续" if new_val else "异步拉起后立即继续"
            self.set_status(f"[{items[idx].get('name', '')}] 已切换为: {state_str}")

    def delete_item_at(self, idx: int):
        items = self.cfg.get("items", [])
        if 0 <= idx < len(items):
            items.pop(idx)
            self.persist_config()
            self.render_list(select_idx=min(idx, len(items) - 1))

    def move_selected_item(self, delta: int):
        if self.search_input.text().strip():
            send_toast_notification("请先清空过滤关键词再调整顺序", 1600)
            return
        cur = self.list_widget.currentRow()
        items = self.cfg.get("items", [])
        target = cur + delta
        if 0 <= cur < len(items) and 0 <= target < len(items):
            items[cur], items[target] = items[target], items[cur]
            self.persist_config()
            self.render_list(select_idx=target)

    def test_launch_item(self, idx: int):
        items = self.cfg.get("items", [])
        if idx < 0 or idx >= len(items):
            return
        it = items[idx]
        target = resolve_user_path(it.get("target_path", ""))
        if not target or not os.path.exists(target):
            send_toast_notification(f"未找到目标路径: {target}", 2000, "error")
            return

        wd = resolve_user_path(it.get("work_dir", "")) or str(Path(target).parent)
        mode = it.get("launch_mode", "exe_normal")
        args = it.get("args", "").strip()
        arg_list = args.split() if args else []
        no_win = getattr(subprocess, "CREATE_NO_WINDOW", 0x08000000)
        use_admin = (os.name == "nt" and self.admin_chk.isChecked())

        try:
            if use_admin:
                if mode in ("bat_hidden", "bat_visible"):
                    show_cmd = 0 if mode == "bat_hidden" else 1
                    params = f'/c "{target}" {args}'.strip()
                    ctypes.windll.shell32.ShellExecuteW(None, "runas", "cmd.exe", params, wd, show_cmd)
                elif mode in ("pythonw_silent", "python_console"):
                    exe_name = "pythonw.exe" if mode == "pythonw_silent" else "python.exe"
                    show_cmd = 0 if mode == "pythonw_silent" else 1
                    params = f'"{target}" {args}'.strip()
                    ctypes.windll.shell32.ShellExecuteW(None, "runas", exe_name, params, wd, show_cmd)
                else:
                    ctypes.windll.shell32.ShellExecuteW(None, "runas", target, args, wd, 1)
            else:
                if mode == "pythonw_silent":
                    subprocess.Popen(["pythonw", target] + arg_list, cwd=wd, creationflags=no_win)
                elif mode == "python_console":
                    subprocess.Popen(["python", target] + arg_list, cwd=wd, creationflags=subprocess.CREATE_NEW_CONSOLE)
                elif mode == "bat_hidden":
                    subprocess.Popen(["cmd.exe", "/c", target] + arg_list, cwd=wd, creationflags=no_win)
                elif mode == "bat_visible":
                    subprocess.Popen(["cmd.exe", "/c", target] + arg_list, cwd=wd, creationflags=subprocess.CREATE_NEW_CONSOLE)
                elif mode == "ps1_hidden":
                    subprocess.Popen(
                        ["powershell.exe", "-NoProfile", "-ExecutionPolicy", "Bypass", "-WindowStyle", "Hidden", "-File", target] + arg_list,
                        cwd=wd, creationflags=no_win
                    )
                elif mode == "javaw_jar":
                    subprocess.Popen(["javaw", "-jar", target] + arg_list, cwd=wd, creationflags=no_win)
                elif mode == "vbs_silent":
                    subprocess.Popen(["wscript.exe", target] + arg_list, cwd=wd)
                else:
                    os.startfile(target)
            send_toast_notification(f"已触发测试启动: {it.get('name', '')}", 1600)
        except Exception as e:
            send_toast_notification(f"启动失败: {e}", 2200, "error")

    def import_from_existing_vbs(self):
        vbs_file, _ = QFileDialog.getOpenFileName(
            self, "选择要导入解析的 VBS 文件", str(DEFAULT_WORKSPACE_DIR), "VBScript Files (*.vbs *.vbe)"
        )
        if not vbs_file:
            return
        vbs_path = Path(os.path.abspath(vbs_file))
        vbs_dir = vbs_path.parent

        content = ""
        for enc in ("utf-16", "utf-8-sig", "utf-8", "gbk"):
            try:
                content = vbs_path.read_text(encoding=enc)
                break
            except Exception:
                continue
        if not content:
            return

        imported = []
        pending_comment = ""
        pending_wait = None
        for raw_line in content.splitlines():
            line = raw_line.strip()
            if line.startswith("'"):
                if "同步等待" in line:
                    pending_wait = True
                elif "异步启动" in line:
                    pending_wait = False
                m_cmt = re.match(r"^'\s*(?:---\s*\[\d+/\d+\]\s*)?(.+?)(?:\s*\((?:同步|异步)[^)]*\))?(?:\s*---)?$", line)
                if m_cmt:
                    cand = m_cmt.group(1).strip()
                    if cand and not cand.startswith("=") and "自动生成" not in cand:
                        pending_comment = cand
                continue

            m_dual = re.search(r'targetPath\s*=\s*ResolveTarget\s*\(\s*"([^"]*)"\s*,\s*"([^"]*)"\s*\)', line, re.I)
            m_rel = re.search(r'targetPath\s*=\s*fso\.BuildPath\s*\(\s*scriptDir\s*,\s*"([^"]+)"\s*\)', line, re.I)
            m_env = re.search(r'targetPath\s*=\s*shell\.ExpandEnvironmentStrings\s*\(\s*"([^"]+)"\s*\)', line, re.I)
            m_lit = re.search(r'targetPath\s*=\s*"([^"]+)"', line, re.I)

            extracted_path = ""
            if m_dual:
                rel_p = m_dual.group(1).replace('""', '"')
                fb_p = m_dual.group(2).replace('""', '"')
                if rel_p and rel_p != "." and (vbs_dir / rel_p).exists():
                    extracted_path = str((vbs_dir / rel_p).resolve())
                else:
                    extracted_path = resolve_user_path(fb_p)
            elif m_rel:
                extracted_path = str((vbs_dir / m_rel.group(1).replace('""', '"')).resolve())
            elif m_env:
                extracted_path = resolve_user_path(m_env.group(1).replace('""', '"'))
            elif m_lit:
                extracted_path = resolve_user_path(m_lit.group(1).replace('""', '"'))
            elif "shell.run" in line.lower() and "mshta.exe" not in line.lower():
                quoted = re.findall(r'""([^"]+)""', line)
                if not quoted:
                    quoted = re.findall(r'"([^"]+)"', line)
                for q in reversed(quoted):
                    cand = resolve_user_path(q)
                    if Path(cand).suffix.lower() in (".py", ".pyw", ".bat", ".cmd", ".vbs", ".exe", ".ahk", ".au3", ".ps1", ".lnk"):
                        if not os.path.isabs(cand):
                            cand = str((vbs_dir / cand).resolve())
                        extracted_path = cand
                        break

            if extracted_path:
                item = build_default_item_from_path(extracted_path)
                if pending_comment:
                    item["name"] = pending_comment
                    pending_comment = ""
                if pending_wait is not None:
                    item["wait_complete"] = pending_wait
                    pending_wait = None
                imported.append(item)

        if imported:
            self.cfg["items"].extend(imported)
            self.output_dir_input.setText(str(vbs_dir))
            self.vbs_filename_input.setText(vbs_path.name)
            self.persist_config()
            self.render_list()
            self.set_status(f"成功从 {vbs_path.name} 导入 {len(imported)} 个启动项")
            send_toast_notification(f"成功从 VBS 导入 {len(imported)} 个启动项", 1800)
        else:
            send_toast_notification("未在所选 VBS 中识别到可解析的启动目标", 1800)

    # --- Preview, Copy & Generate Final VBS File (with Desktop Backup & File Clipboard) ---
    def open_preview_dialog(self):
        script_text = build_full_vbs_script(self.cfg)
        dlg = VbsPreviewDialog(script_text, is_dark=(self.transparency > 0), parent=self)
        dlg.exec()

    def copy_vbs_script_only(self):
        script_text = build_full_vbs_script(self.cfg)
        QApplication.clipboard().setText(script_text)
        self.set_status("VBS 脚本源码已复制到剪贴板")
        send_toast_notification("VBS 脚本源码已复制到剪贴板！", 1800)

    def generate_vbs_file(self, run_after: bool = False):
        if not self.cfg.get("items"):
            send_toast_notification("列表为空，请先添加要启动的文件或快捷方式！", 2000, "error")
            return

        norm_fname = normalize_vbs_filename(self.vbs_filename_input.text())
        if self.vbs_filename_input.text().strip() != norm_fname:
            self.vbs_filename_input.setText(norm_fname)

        out_path = self.get_resolved_output_path()
        out_path.parent.mkdir(parents=True, exist_ok=True)
        script_text = build_full_vbs_script(self.cfg, target_vbs_dir=out_path.parent)

        try:
            # 1. Write UTF-16 LE with BOM (native WSH encoding, 100% immune to Chinese path mojibake)
            out_path.write_text(script_text, encoding="utf-16", newline="")
            self.persist_config()

            status_parts = [f"已生成 {out_path.name}"]

            # 2. Save a backup copy to Desktop (using dynamic KnownFolder path)
            clipboard_target = out_path
            if self.desktop_backup_chk.isChecked():
                desktop_dir = get_desktop_dir()
                desktop_dir.mkdir(parents=True, exist_ok=True)
                desktop_backup_path = desktop_dir / out_path.name
                try:
                    if os.path.abspath(str(desktop_backup_path)).lower() != os.path.abspath(str(out_path)).lower():
                        desktop_script = build_full_vbs_script(self.cfg, target_vbs_dir=desktop_dir)
                        desktop_backup_path.write_text(desktop_script, encoding="utf-16", newline="")
                        status_parts.append("已备份至桌面")
                        clipboard_target = desktop_backup_path
                    else:
                        status_parts.append("已保存至桌面")
                except Exception:
                    pass

            # 3. Copy the generated .vbs file object (CF_HDROP) to system clipboard for Ctrl+V pasting
            if self.auto_copy_file_chk.isChecked():
                if copy_file_to_clipboard(clipboard_target):
                    status_parts.append("文件已复制到剪贴板 (可直接 Ctrl+V 粘贴)")

            full_msg = " · ".join(status_parts)
            self.set_status(f"✓ {full_msg}")
            send_toast_notification(full_msg, 2600)

            if run_after:
                subprocess.Popen(["wscript.exe", str(out_path)], cwd=str(out_path.parent))
        except Exception as e:
            err_msg = f"写入失败: {e}"
            self.set_status(err_msg)
            send_toast_notification(err_msg, 2400, "error")

    # --- List Rendering & Context Menu ---
    def render_list(self, select_idx: int = None):
        kw = self.search_input.text().strip().lower()
        items = self.cfg.get("items", [])
        self.list_widget.clear()

        visible_count = 0
        for idx, info in enumerate(items):
            if kw:
                haystack = f"{info.get('name', '')} {info.get('target_path', '')} {info.get('category', '')}".lower()
                if kw not in haystack:
                    continue

            row_widget = VbsLauncherRowWidget(idx, info, self.transparency, self.list_widget)
            row_widget.wait_toggled.connect(self.toggle_wait_at)
            row_widget.test_clicked.connect(self.test_launch_item)
            row_widget.edit_clicked.connect(self.edit_item_at)
            row_widget.delete_clicked.connect(self.delete_item_at)

            item = QListWidgetItem(self.list_widget)
            item.setSizeHint(QSize(0, 46))
            item.setData(Qt.ItemDataRole.UserRole if hasattr(Qt, "ItemDataRole") else Qt.UserRole, idx)
            self.list_widget.addItem(item)
            self.list_widget.setItemWidget(item, row_widget)
            visible_count += 1

        total = len(items)
        self.count_lbl.setText(f"{visible_count}/{total} items" if kw and visible_count != total else f"{total} items")

        if self.list_widget.count() > 0:
            target_r = 0 if select_idx is None else max(0, min(select_idx, self.list_widget.count() - 1))
            self.list_widget.setCurrentRow(target_r)

    def on_row_selected(self, row: int):
        for i in range(self.list_widget.count()):
            item = self.list_widget.item(i)
            widget = self.list_widget.itemWidget(item)
            if isinstance(widget, VbsLauncherRowWidget):
                widget.update_style(i == row, self.transparency)

    def on_item_double_clicked(self, item: QListWidgetItem):
        idx = item.data(Qt.ItemDataRole.UserRole if hasattr(Qt, "ItemDataRole") else Qt.UserRole)
        if idx is not None:
            self.edit_item_at(idx)

    def on_context_menu(self, pos):
        item = self.list_widget.itemAt(pos)
        if not item:
            return
        idx = item.data(Qt.ItemDataRole.UserRole if hasattr(Qt, "ItemDataRole") else Qt.UserRole)
        if idx is None or idx >= len(self.cfg["items"]):
            return

        is_dark = (self.transparency > 0)
        menu_bg = "#181A1F" if is_dark else "#FAFAFA"
        menu_bd = "1px solid rgba(255, 255, 255, 36)" if is_dark else "1px solid #D4D4D8"
        menu_fg = "#F4F4F5" if is_dark else PALETTE_BLACK
        menu_sel_bg = "rgba(244, 63, 94, 42)" if is_dark else "rgba(225, 29, 72, 26)"
        menu_sel_fg = PALETTE_ROSE_LIGHT if is_dark else PALETTE_ROSE

        menu = QMenu(self)
        menu.setFont(make_ui_font(9))
        menu.setStyleSheet(f"""
            QMenu {{ {FONT_STYLE_BASE} background-color: {menu_bg}; border: {menu_bd}; border-radius: 8px; padding: 4px; }}
            QMenu::item {{ padding: 6px 18px; border-radius: 5px; color: {menu_fg}; }}
            QMenu::item:selected {{ background-color: {menu_sel_bg}; color: {menu_sel_fg}; }}
        """)

        act_run = menu.addAction("立即测试启动")
        act_edit = menu.addAction("编辑配置")
        act_wait = menu.addAction("切换：同步等待 / 异步拉起")
        act_toggle = menu.addAction("禁用 / 启用此项")
        act_copy_cmd = menu.addAction("复制单项 VBS 代码")
        act_open_dir = menu.addAction("打开所在文件夹")
        menu.addSeparator()
        act_del = menu.addAction("删除此项")

        chosen = menu.exec(self.list_widget.mapToGlobal(pos))
        if chosen == act_run:
            self.test_launch_item(idx)
        elif chosen == act_edit:
            self.edit_item_at(idx)
        elif chosen == act_wait:
            self.toggle_wait_at(idx)
        elif chosen == act_toggle:
            cur_val = self.cfg["items"][idx].get("enabled", True)
            self.cfg["items"][idx]["enabled"] = not cur_val
            self.persist_config()
            self.render_list(select_idx=idx)
        elif chosen == act_copy_cmd:
            vbs_dir = self.get_resolved_output_path().parent
            lines = generate_single_vbs_block(
                self.cfg["items"][idx], 1, 1, vbs_dir,
                self.rel_path_chk.isChecked(), self.env_var_chk.isChecked()
            )
            QApplication.clipboard().setText("\r\n".join(lines))
            send_toast_notification("单项 VBS 代码已复制到剪贴板", 1500)
        elif chosen == act_open_dir:
            target = resolve_user_path(self.cfg["items"][idx].get("target_path", ""))
            if target and Path(target).parent.exists():
                os.startfile(str(Path(target).parent))
        elif chosen == act_del:
            self.delete_item_at(idx)

    # --- Theme & Transparency Engine ---
    def toggle_setting_panel(self):
        self.is_setting_open = not self.is_setting_open
        self.setting_panel.setVisible(self.is_setting_open)
        self._update_setting_btn_style()

    def _update_setting_btn_style(self):
        is_dark = (self.transparency > 0)
        if self.is_setting_open:
            bg = "rgba(244, 63, 94, 42)" if is_dark else "rgba(225, 29, 72, 26)"
            fg = PALETTE_ROSE_LIGHT if is_dark else PALETTE_ROSE
        else:
            bg = "rgba(255, 255, 255, 18)" if is_dark else "#F4F4F5"
            fg = "#E4E4E7" if is_dark else PALETTE_BLACK
        self.setting_btn.setStyleSheet(f"""
            QPushButton {{ {FONT_STYLE_BASE} background-color: {bg}; color: {fg}; border: none; border-radius: 6px; padding: 3px 9px; }}
            QPushButton:hover {{ background-color: rgba(225, 29, 72, 34); color: {PALETTE_ROSE_LIGHT if is_dark else PALETTE_ROSE}; }}
        """)

    def apply_transparency_theme(self, transparency: int, save: bool = True):
        t = clamp_transparency(transparency)
        self.transparency = t
        opacity_pct = 100 - t
        is_dark = (t > 0)

        self.opacity_val_lbl.setText("0% (白底)" if t == 0 else f"{t}% (可见{opacity_pct}%)")
        rose_accent = PALETTE_ROSE_LIGHT if is_dark else PALETTE_ROSE
        rose_pill_bg = "rgba(244, 63, 94, 34)" if is_dark else "rgba(225, 29, 72, 24)"

        self.cp_title_lbl.setStyleSheet(f"{FONT_STYLE_BASE} color: {'#F4F4F5' if is_dark else PALETTE_BLACK}; background: transparent;")
        self.opacity_val_lbl.setStyleSheet(f"{FONT_STYLE_BASE} color: {rose_accent}; background: {rose_pill_bg}; border-radius: 5px; padding: 2px 7px;")

        groove_bg = "rgba(255, 255, 255, 34)" if is_dark else "rgba(24, 24, 27, 38)"
        handle_bg = "#18181B" if is_dark else "#FFFFFF"
        self.opacity_slider.setStyleSheet(f"""
            QSlider::groove:horizontal {{ height: 5px; background: {groove_bg}; border-radius: 2px; }}
            QSlider::sub-page:horizontal {{ background: {rose_accent}; border-radius: 2px; }}
            QSlider::handle:horizontal {{ background: {handle_bg}; border: 2px solid {rose_accent}; width: 13px; height: 13px; margin: -4px 0; border-radius: 7px; }}
        """)

        for btn, p_val in self.preset_buttons:
            if p_val == t:
                btn.setStyleSheet(f"QPushButton {{ {FONT_STYLE_BASE} background-color: {PALETTE_ROSE}; color: #FFFFFF; border: none; border-radius: 5px; padding: 3px 6px; }}")
            else:
                p_bg = "rgba(255, 255, 255, 18)" if is_dark else "rgba(24, 24, 27, 14)"
                p_fg = "#E4E4E7" if is_dark else PALETTE_BLACK
                btn.setStyleSheet(f"QPushButton {{ {FONT_STYLE_BASE} background-color: {p_bg}; color: {p_fg}; border: none; border-radius: 5px; padding: 3px 6px; }}")

        if not is_dark:
            self.shadow_effect.setEnabled(True)
            self.card.setStyleSheet(f"QWidget#mainCard {{ {FONT_STYLE_BASE} background-color: #FFFFFF; border: 1px solid #E4E4E7; border-radius: 12px; }}")
            ctrl_bg = "#F4F4F5"
            ctrl_hover = "#E4E4E7"
            text_fg = PALETTE_BLACK
            cp_bg = "#FAFAFA"
            cp_border = "1px solid #E4E4E7"
            count_bg = PALETTE_BLACK
            count_fg = "#FFFFFF"
            scroll_col = "rgba(24, 24, 27, 70)"
        else:
            self.shadow_effect.setEnabled(False)
            card_alpha = max(13, int(round(255 * opacity_pct / 100.0)))
            edge_alpha = max(16, min(52, int(card_alpha * 0.22)))
            self.card.setStyleSheet(f"QWidget#mainCard {{ {FONT_STYLE_BASE} background-color: rgba(18, 20, 24, {card_alpha}); border: 1px solid rgba(255, 255, 255, {edge_alpha}); border-radius: 12px; }}")
            sub_alpha = max(14, min(32, int(card_alpha * 0.16)))
            sub_hover = max(24, min(48, int(card_alpha * 0.26)))
            ctrl_bg = f"rgba(255, 255, 255, {sub_alpha})"
            ctrl_hover = f"rgba(255, 255, 255, {sub_hover})"
            text_fg = "#F4F4F5"
            cp_bg = f"rgba(255, 255, 255, {sub_alpha})"
            cp_border = f"1px solid rgba(255, 255, 255, {edge_alpha})"
            count_bg = f"rgba(255, 255, 255, {sub_hover})"
            count_fg = "#F4F4F5"
            scroll_col = "rgba(255, 255, 255, 58)"

        self.setting_panel.setStyleSheet(f"QFrame#settingPanel {{ background-color: {cp_bg}; border: {cp_border}; border-radius: 8px; }}")
        self.count_lbl.setStyleSheet(f"{FONT_STYLE_BASE} color: {count_fg}; background: {count_bg}; border-radius: 5px; padding: 2px 8px;")
        self.header_title_lbl.setStyleSheet(f"{FONT_STYLE_BASE} color: {text_fg}; background: transparent;")
        self.admin_chk.setStyleSheet(f"{FONT_STYLE_BASE} color: {rose_accent}; background: transparent;")
        self.status_lbl.setStyleSheet(f"{FONT_STYLE_BASE} color: {rose_accent}; background: transparent; padding-left: 2px;")
        for chk in (self.rel_path_chk, self.env_var_chk, self.notify_chk, self.desktop_backup_chk, self.auto_copy_file_chk):
            chk.setStyleSheet(f"{FONT_STYLE_BASE} color: {text_fg}; background: transparent;")

        input_ss = f"""
            QLineEdit {{ {FONT_STYLE_BASE} background-color: {ctrl_bg}; color: {text_fg}; border: none; border-radius: 7px; padding: 5px 9px; }}
            QLineEdit:focus {{ background-color: {ctrl_hover}; }}
        """
        for inp in (self.vbs_filename_input, self.output_dir_input, self.script_desc_input, self.search_input):
            inp.setStyleSheet(input_ss)

        spin_ss = f"""
            QSpinBox {{
                {FONT_STYLE_BASE}
                background-color: {ctrl_bg};
                color: {text_fg};
                border: none;
                border-radius: 7px;
                padding: 4px 8px;
                min-width: 146px;
            }}
            QSpinBox:hover, QSpinBox:focus {{
                background-color: {ctrl_hover};
            }}
            QSpinBox::up-button, QSpinBox::down-button {{
                width: 14px;
                border: none;
                background: transparent;
            }}
        """
        self.close_delay_spin.setStyleSheet(spin_ss)
        self.interval_spin.setStyleSheet(spin_ss)

        neutral_btn_ss = f"""
            QPushButton {{ {FONT_STYLE_BASE} background-color: {ctrl_bg}; color: {text_fg}; border: none; border-radius: 6px; padding: 4px 10px; }}
            QPushButton:hover {{ background-color: {ctrl_hover}; color: {rose_accent}; }}
        """
        for b in (self.import_vbs_btn, self.desktop_dir_btn, self.select_dir_btn, self.add_custom_btn, self.up_btn, self.down_btn, self.preview_btn, self.copy_code_btn):
            b.setStyleSheet(neutral_btn_ss)

        self.close_win_btn.setStyleSheet(f"""
            QPushButton {{ {FONT_STYLE_BASE} background: transparent; color: {text_fg}; border: none; border-radius: 6px; }}
            QPushButton:hover {{ background-color: rgba(225, 29, 72, 32); color: {rose_accent}; }}
        """)

        orange_bg = "rgba(251, 146, 60, 32)" if is_dark else "rgba(194, 65, 12, 24)"
        orange_hv = "rgba(251, 146, 60, 50)" if is_dark else "rgba(194, 65, 12, 42)"
        orange_fg = PALETTE_ORANGE_LIGHT if is_dark else PALETTE_ORANGE
        for b in (self.add_files_btn, self.test_vbs_btn):
            b.setStyleSheet(f"""
                QPushButton {{ {FONT_STYLE_BASE} background-color: {orange_bg}; color: {orange_fg}; border: none; border-radius: 6px; padding: 5px 12px; }}
                QPushButton:hover {{ background-color: {orange_hv}; }}
            """)

        self.generate_btn.setStyleSheet(f"""
            QPushButton {{ {FONT_STYLE_BASE} background-color: {PALETTE_ROSE}; color: #FFFFFF; border: none; border-radius: 6px; padding: 5px 14px; }}
            QPushButton:hover {{ background-color: {PALETTE_ROSE_DEEP}; }}
        """)

        self.list_widget.setStyleSheet(f"""
            QListWidget {{ background-color: transparent; border: none; outline: none; }}
            QListWidget::item {{ background-color: transparent; border: none; padding: 0px; }}
            QScrollBar:vertical {{ width: 5px; background: transparent; }}
            QScrollBar::handle:vertical {{ background: {scroll_col}; border-radius: 2px; min-height: 24px; }}
            QScrollBar::add-line:vertical, QScrollBar::sub-line:vertical {{ height: 0px; }}
        """)

        self._update_setting_btn_style()

        cur_row = self.list_widget.currentRow()
        for i in range(self.list_widget.count()):
            item = self.list_widget.item(i)
            widget = self.list_widget.itemWidget(item)
            if isinstance(widget, VbsLauncherRowWidget):
                widget.update_style(i == cur_row, t)

        if save:
            self.save_timer.start(220)

    # --- All-Edge Resize & Drag-to-Move Event Filter ---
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

        if ev_type in (t_move, t_press, t_release):
            if isinstance(obj, QWidget) and (obj is self or self.isAncestorOf(obj)):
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
                        return True

                    if self._is_dragging and self._drag_offset is not None:
                        self.move(gpos - self._drag_offset)
                        return True

                    self._apply_edge_cursor(self._detect_resize_edges(lpos))

                elif ev_type == t_press and event.button() == MOUSE_LEFT:
                    edges = self._detect_resize_edges(lpos)
                    if edges:
                        self._resize_edges = edges
                        self._resize_start_global = gpos
                        self._resize_start_geom = QRect(self.geometry())
                        return True

                    child = self.childAt(lpos)
                    if not isinstance(child, (QPushButton, QComboBox, QLineEdit, QSlider, QCheckBox, QSpinBox)) and not self.list_widget.isAncestorOf(child):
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

    def keyPressEvent(self, event):
        key = event.key()
        if key == KEY_DELETE:
            cur = self.list_widget.currentRow()
            if cur >= 0 and not self.search_input.text().strip():
                self.delete_item_at(cur)
            return
        super().keyPressEvent(event)


def main():
    app = QApplication(sys.argv)
    panel = VbsLauncherBuilderPanel()
    panel.show()
    sys.exit(app.exec())


if __name__ == "__main__":
    main()