# -*- coding: utf-8 -*-
"""
Batch Launcher Generator UI for Hotkey-R Project
Visual & Interaction Architecture: Derived from window_list_server.py
Supports: .py, .pyw, .vbs, .bat, .cmd, .exe, .ahk, .au3, .ps1, .lnk
Features:
- Keep terminal open without auto-closing or countdown by default, displaying full error logs & exit codes
- Per-item synchronous wait (start "" /wait) vs async launch, with smart defaults
  (.bat/.cmd/.ps1 wait synchronously; .py/.pyw/.exe launch asynchronously)
  and one-click toggle pill right on each list row
- Automatic Administrator UAC self-elevation so taskkill & system tasks run without restrictions
- Portable Windows environment variable path substitution (%USERPROFILE%, %APPDATA%, etc.)
  to strip hardcoded usernames while remaining location-independent
- Custom BAT script filename & CMD window title, default save to Windows Desktop
- Auto-copy both the generated .bat file (for Explorer Ctrl+V) and script text (for Editor Ctrl+V) to clipboard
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
    from PySide6.QtCore import Qt, QTimer, Signal, QSize, QRect, QMimeData, QUrl
    from PySide6.QtWidgets import (
        QApplication, QWidget, QVBoxLayout, QHBoxLayout, QLabel,
        QPushButton, QListWidget, QListWidgetItem, QGraphicsDropShadowEffect,
        QMenu, QComboBox, QLineEdit, QAbstractItemView, QSlider, QFrame,
        QFileDialog, QDialog, QCheckBox, QPlainTextEdit, QSpinBox
    )
    from PySide6.QtGui import QIcon, QFont, QCursor, QColor, QPixmap, QPainter, QBrush
except ImportError:
    try:
        from PyQt6 import QtCore, QtGui, QtWidgets
        from PyQt6.QtCore import Qt, QTimer, pyqtSignal as Signal, QSize, QRect, QMimeData, QUrl
        from PyQt6.QtWidgets import (
            QApplication, QWidget, QVBoxLayout, QHBoxLayout, QLabel,
            QPushButton, QListWidget, QListWidgetItem, QGraphicsDropShadowEffect,
            QMenu, QComboBox, QLineEdit, QAbstractItemView, QSlider, QFrame,
            QFileDialog, QDialog, QCheckBox, QPlainTextEdit, QSpinBox
        )
        from PyQt6.QtGui import QIcon, QFont, QCursor, QColor, QPixmap, QPainter, QBrush
    except ImportError:
        from PyQt5 import QtCore, QtGui, QtWidgets
        from PyQt5.QtCore import Qt, QTimer, pyqtSignal as Signal, QSize, QRect, QMimeData, QUrl
        from PyQt5.QtWidgets import (
            QApplication, QWidget, QVBoxLayout, QHBoxLayout, QLabel,
            QPushButton, QListWidget, QListWidgetItem, QGraphicsDropShadowEffect,
            QMenu, QComboBox, QLineEdit, QAbstractItemView, QSlider, QFrame,
            QFileDialog, QDialog, QCheckBox, QPlainTextEdit, QSpinBox
        )
        from PyQt5.QtGui import QIcon, QFont, QCursor, QColor, QPixmap, QPainter, QBrush

if hasattr(Qt, "WindowType"):
    FLAG_WINDOW = Qt.WindowType.FramelessWindowHint | Qt.WindowType.Window
    FLAG_DIALOG = Qt.WindowType.FramelessWindowHint | Qt.WindowType.Dialog
    WA_TRANSLUCENT = Qt.WidgetAttribute.WA_TranslucentBackground
    KEY_ESC = Qt.Key.Key_Escape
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
else:
    FLAG_WINDOW = Qt.FramelessWindowHint | Qt.Window
    FLAG_DIALOG = Qt.FramelessWindowHint | Qt.Dialog
    WA_TRANSLUCENT = Qt.WA_TranslucentBackground
    KEY_ESC = Qt.Key_Escape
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

# ------------------------------------------------------------------------------
# 2. Constants, Palette, Desktop Helper & Config Persistence
# ------------------------------------------------------------------------------
NOTIFICATION_PORT = 15057
DEFAULT_PANEL_WIDTH = 640
DEFAULT_PANEL_HEIGHT = 860
DEFAULT_TRANSPARENCY = 0      # Default solid white card for comfortable editing; adjustable 0~95%
DEFAULT_LAUNCH_INTERVAL = 0   # Extra delay in ms between consecutive items
DEFAULT_CLOSE_DELAY = 0       # 0 = Keep terminal open (no countdown, no auto-close)
CONFIG_VERSION = 5

SCRIPT_DIR = Path(__file__).resolve().parent
PROJECT_DIR = SCRIPT_DIR.parent.parent.parent if SCRIPT_DIR.parent.parent.name.lower() == "z-python" else SCRIPT_DIR.parent
CONFIG_FILE = SCRIPT_DIR / "bat_launcher_config.json"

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
    "EXE": ("#E11D48", "#FB7185"),
    "AHK": ("#059669", "#34D399"),
    "AU3": ("#D97706", "#FBBF24"),
    "PS1": ("#2563EB", "#60A5FA"),
    "CMD": ("#4F46E5", "#818CF8"),
    "APP": ("#52525B", "#A1A1AA"),
}

# Portable Windows environment variables checked when abstracting user/system paths
PORTABLE_ENV_VARS = [
    "LOCALAPPDATA",
    "APPDATA",
    "OneDrive",
    "OneDriveConsumer",
    "OneDriveCommercial",
    "USERPROFILE",
    "PUBLIC",
    "ProgramData",
    "ProgramFiles(x86)",
    "ProgramFiles",
]


def get_desktop_dir() -> Path:
    """Resolve the real user Desktop folder (supports redirected Desktop / OneDrive)."""
    if os.name == "nt":
        try:
            import winreg
            with winreg.OpenKey(
                winreg.HKEY_CURRENT_USER,
                r"Software\Microsoft\Windows\CurrentVersion\Explorer\User Shell Folders"
            ) as key:
                val, _ = winreg.QueryValueEx(key, "Desktop")
                expanded = Path(os.path.expandvars(val))
                if expanded.exists():
                    return expanded.resolve()
        except Exception:
            pass
    desktop = Path.home() / "Desktop"
    return desktop.resolve() if desktop.exists() else Path.home().resolve()


def sanitize_bat_filename(raw_name: str, fallback: str = "一键启动工作台") -> str:
    """Clean illegal Windows filename characters and ensure .bat extension."""
    cleaned = re.sub(r'[\\/:*?"<>|]+', "_", (raw_name or "").strip())
    cleaned = cleaned.rstrip(". ")
    if not cleaned:
        cleaned = fallback
    if not cleaned.lower().endswith(".bat"):
        cleaned += ".bat"
    return cleaned


def detect_default_wait_complete(file_path: str) -> bool:
    """
    One-shot preparation/cleanup scripts (.bat, .cmd, .ps1, .msi, .reg) default to
    synchronous blocking wait so subsequent tasks only launch after they finish.
    Persistent GUI/background services (.py, .pyw, .exe, .lnk) default to async launch.
    """
    if not file_path:
        return False
    p = Path(os.path.expandvars(file_path))
    if p.exists() and p.is_dir():
        return False
    return p.suffix.lower() in (".bat", ".cmd", ".ps1", ".msi", ".reg")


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


def load_config() -> dict:
    desktop_dir = get_desktop_dir()
    default_name = "一键启动工作台"
    default_out = str((desktop_dir / f"{default_name}.bat").resolve())
    data = {
        "config_version": CONFIG_VERSION,
        "transparency": DEFAULT_TRANSPARENCY,
        "bat_filename": default_name,
        "bat_title": "按序管理员权限快捷启动工作台",
        "output_dir": str(desktop_dir),
        "output_bat_path": default_out,
        "close_delay": DEFAULT_CLOSE_DELAY,
        "launch_interval_ms": DEFAULT_LAUNCH_INTERVAL,
        "run_as_admin": True,        # Default ON: auto-elevate BAT via UAC so all child tasks have full Admin rights
        "use_env_vars": True,        # Default ON: replace C:\Users\<username> with %USERPROFILE% etc.
        "use_relative_dp0": False,   # Default OFF: prevents breakage when moving/pasting .bat elsewhere
        "items": []
    }
    if CONFIG_FILE.exists():
        try:
            loaded = json.loads(CONFIG_FILE.read_text(encoding="utf-8"))
            if isinstance(loaded, dict):
                old_ver = loaded.get("config_version", 1)
                data.update(loaded)
                if "output_dir" not in loaded:
                    data["output_dir"] = str(desktop_dir)
                if "bat_filename" not in loaded:
                    legacy_path = loaded.get("output_bat_path", "")
                    stem = Path(legacy_path).stem if legacy_path else default_name
                    data["bat_filename"] = stem or default_name
                if old_ver < CONFIG_VERSION:
                    data["close_delay"] = DEFAULT_CLOSE_DELAY
                    data["run_as_admin"] = True
                    data["use_env_vars"] = True
                    data["use_relative_dp0"] = False
                    data["config_version"] = CONFIG_VERSION
                for it in data.get("items", []):
                    if "wait_complete" not in it:
                        it["wait_complete"] = detect_default_wait_complete(it.get("target_path", ""))
        except Exception:
            pass
    data["transparency"] = clamp_transparency(data.get("transparency", DEFAULT_TRANSPARENCY))
    try:
        data["launch_interval_ms"] = max(0, min(60000, int(data.get("launch_interval_ms", DEFAULT_LAUNCH_INTERVAL))))
    except Exception:
        data["launch_interval_ms"] = DEFAULT_LAUNCH_INTERVAL
    try:
        data["close_delay"] = max(0, min(300, int(data.get("close_delay", DEFAULT_CLOSE_DELAY))))
    except Exception:
        data["close_delay"] = DEFAULT_CLOSE_DELAY
    return data


def save_config(data: dict):
    try:
        data["config_version"] = CONFIG_VERSION
        CONFIG_FILE.write_text(json.dumps(data, indent=2, ensure_ascii=False), encoding="utf-8")
    except Exception:
        pass


def copy_bat_to_clipboard(out_path: Path, script_text: str):
    """
    Copy BOTH the generated .bat file (for Explorer Ctrl+V) and the full script text
    (for text editor Ctrl+V) into the system clipboard simultaneously.
    """
    clipboard = QApplication.clipboard()
    mime = QMimeData()
    mime.setText(script_text)
    if out_path and out_path.exists():
        mime.setUrls([QUrl.fromLocalFile(str(out_path.resolve()))])
    clipboard.setMimeData(mime)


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
# 3. File Inspection, Smart Command Builder & BAT Script Generator
# ------------------------------------------------------------------------------
def detect_file_category(file_path: str) -> str:
    ext = Path(file_path).suffix.lower().lstrip(".")
    mapping = {
        "py": "PY",
        "pyw": "PY",
        "vbs": "VBS",
        "bat": "BAT",
        "cmd": "CMD",
        "exe": "EXE",
        "ahk": "AHK",
        "au3": "AU3",
        "ps1": "PS1",
    }
    return mapping.get(ext, "APP")


def detect_default_launch_mode(file_path: str) -> str:
    ext = Path(file_path).suffix.lower()
    if ext in (".py", ".pyw"):
        return "pythonw"
    if ext in (".bat", ".cmd"):
        return "call_bat"
    if ext == ".ps1":
        return "powershell_hidden"
    return "start_direct"


def build_default_item_from_path(file_path: str) -> dict:
    expanded = os.path.expandvars(file_path)
    p = Path(expanded).resolve()
    cat = detect_file_category(str(p))
    launch_mode = detect_default_launch_mode(str(p))
    wait_complete = detect_default_wait_complete(str(p))
    stem = p.stem

    return {
        "name": f"启动 {stem}",
        "target_path": str(p),
        "work_dir": str(p.parent),
        "args": "",
        "category": cat,
        "launch_mode": launch_mode,
        "wait_complete": wait_complete,
        "check_exists": True,
        "enabled": True,
    }


def _match_portable_env_var(target: Path) -> str:
    """
    Replace user-specific prefixes (e.g., C:\\Users\\raymond) with Windows environment
    variables (%USERPROFILE%, %APPDATA%, %LOCALAPPDATA%, %OneDrive%, etc.) using the
    most specific (longest) matching base directory.
    """
    candidates = []
    for var_name in PORTABLE_ENV_VARS:
        raw_val = os.environ.get(var_name, "").strip()
        if not raw_val:
            continue
        try:
            env_path = Path(raw_val).resolve()
            candidates.append((len(str(env_path)), var_name, env_path))
        except Exception:
            continue

    candidates.sort(key=lambda x: x[0], reverse=True)

    for _, var_name, env_path in candidates:
        try:
            rel = os.path.relpath(str(target), str(env_path))
            if rel == ".":
                return f"%{var_name}%"
            if not rel.startswith("..") and not os.path.isabs(rel):
                return f"%{var_name}%\\{rel}"
        except Exception:
            continue

    return ""


def format_bat_path(
    raw_path: str,
    bat_dir: Path,
    use_relative_dp0: bool = False,
    use_env_vars: bool = True
) -> str:
    """
    Format path for BAT output:
    1. Keep explicit %...% expressions intact.
    2. If use_relative_dp0 is explicitly enabled (and not Desktop), convert same-dir paths to %~dp0...
    3. If use_env_vars is enabled (default), replace C:\\Users\\<name> with %USERPROFILE% etc.
    4. Fallback to full resolved path.
    """
    if not raw_path:
        return "%~dp0"
    if "%~dp0" in raw_path or "%" in raw_path:
        return raw_path

    try:
        target = Path(raw_path).resolve()
        base = bat_dir.resolve()
        desktop = get_desktop_dir().resolve()

        if use_relative_dp0 and base != desktop:
            if target == base:
                return "%~dp0"
            rel = os.path.relpath(str(target), str(base))
            if not rel.startswith("..") and not os.path.isabs(rel):
                return f"%~dp0{rel}"

        if use_env_vars:
            env_formatted = _match_portable_env_var(target)
            if env_formatted:
                return env_formatted

        return str(target)
    except Exception:
        return raw_path


def generate_single_command_lines(
    item: dict,
    idx: int,
    total: int,
    bat_dir: Path,
    use_relative_dp0: bool,
    use_env_vars: bool
) -> list:
    name = item.get("name", "未命名任务").strip() or "未命名任务"
    target_raw = item.get("target_path", "").strip()
    workdir_raw = item.get("work_dir", "").strip()
    args = item.get("args", "").strip()
    launch_mode = item.get("launch_mode", "start_direct")
    wait_complete = bool(item.get("wait_complete", detect_default_wait_complete(target_raw)))
    check_exists = bool(item.get("check_exists", True))

    target_bat = format_bat_path(target_raw, bat_dir, use_relative_dp0, use_env_vars)
    if not workdir_raw and target_raw:
        workdir_raw = str(Path(target_raw).parent)
    workdir_bat = format_bat_path(workdir_raw, bat_dir, use_relative_dp0, use_env_vars)
    filename_only = Path(target_raw).name if target_raw else ""
    args_suffix = f" {args}" if args else ""
    wait_flag = "/wait " if wait_complete else ""
    step_mode_label = "同步等待完成后继续" if wait_complete else "异步启动后继续"
    done_label = f"STEP_DONE_{idx}"

    lines = []
    lines.append(f":: {idx}. {name} ({step_mode_label})")
    lines.append(f"echo [{idx}/{total}] 正在{name} [{step_mode_label}] ...")

    if check_exists and target_bat:
        lines.append(f'if not exist "{target_bat}" (')
        lines.append(f'    echo     [报错] 未找到目标文件: "{target_bat}"')
        lines.append("    set /a ERR_COUNT+=1")
        lines.append(f"    goto :{done_label}")
        lines.append(")")

    if workdir_bat:
        lines.append(f'if not exist "{workdir_bat}" (')
        lines.append(f'    echo     [警告] 工作目录不存在，将使用默认目录: "{workdir_bat}"')
        lines.append("    set /a WARN_COUNT+=1")
        lines.append(")")

    if launch_mode == "pythonw":
        lines.append("where pythonw >nul 2>&1")
        lines.append("if errorlevel 1 (")
        lines.append("    echo     [报错] 未在系统 PATH 中检测到 pythonw.exe，无法启动 Python 后台服务！")
        lines.append("    set /a ERR_COUNT+=1")
        lines.append(f"    goto :{done_label}")
        lines.append(")")
        lines.append(f'start "" {wait_flag}/d "{workdir_bat}" pythonw "{filename_only}"{args_suffix}')
    elif launch_mode == "python_console":
        lines.append("where python >nul 2>&1")
        lines.append("if errorlevel 1 (")
        lines.append("    echo     [报错] 未在系统 PATH 中检测到 python.exe，无法运行 Python 脚本！")
        lines.append("    set /a ERR_COUNT+=1")
        lines.append(f"    goto :{done_label}")
        lines.append(")")
        lines.append(f'start "" {wait_flag}/d "{workdir_bat}" python "{filename_only}"{args_suffix}')
    elif launch_mode == "call_bat":
        # Run in an isolated child cmd.exe process so an 'exit' inside the target .bat
        # does not prematurely terminate the parent orchestrator batch script.
        if args:
            lines.append(f'start "" {wait_flag}/d "{workdir_bat}" cmd.exe /c ""{target_bat}"{args_suffix}"')
        else:
            lines.append(f'start "" {wait_flag}/d "{workdir_bat}" cmd.exe /c ""{target_bat}""')
    elif launch_mode == "start_min":
        lines.append(f'start "" {wait_flag}/min /d "{workdir_bat}" "{target_bat}"{args_suffix}')
    elif launch_mode == "powershell_hidden":
        lines.append(
            f'start "" {wait_flag}/d "{workdir_bat}" powershell -NoProfile '
            f'-ExecutionPolicy Bypass -WindowStyle Hidden -File "{target_bat}"{args_suffix}'
        )
    else:
        lines.append(f'start "" {wait_flag}/d "{workdir_bat}" "{target_bat}"{args_suffix}')

    # Evaluated at top level (outside parentheses) so %errorlevel% reflects runtime exit code accurately
    lines.append("if errorlevel 1 (")
    lines.append(f'    echo     [报错] 任务 "{name}" 启动或执行异常，返回错误码 ^(ErrorLevel^): %errorlevel%')
    lines.append("    set /a ERR_COUNT+=1")
    lines.append(") else (")
    lines.append("    set /a OK_COUNT+=1")
    lines.append(")")
    lines.append(f":{done_label}")
    lines.append("")
    return lines


def resolve_output_bat_path(config: dict) -> Path:
    out_dir_str = os.path.expandvars((config.get("output_dir") or "").strip())
    out_dir = Path(out_dir_str) if out_dir_str else get_desktop_dir()
    raw_name = (config.get("bat_filename") or "").strip()
    if not raw_name:
        raw_name = (config.get("bat_title") or "一键启动工作台").strip()
    safe_filename = sanitize_bat_filename(raw_name)
    return (out_dir / safe_filename).resolve()


def build_full_bat_script(config: dict) -> str:
    raw_name = (config.get("bat_filename") or "一键启动工作台").strip()
    stem_name = Path(sanitize_bat_filename(raw_name)).stem
    title = (config.get("bat_title") or "").strip() or stem_name
    out_path = resolve_output_bat_path(config)
    bat_dir = out_path.parent
    run_as_admin = bool(config.get("run_as_admin", True))
    use_rel = bool(config.get("use_relative_dp0", False))
    use_env = bool(config.get("use_env_vars", True))
    interval_ms = max(0, int(config.get("launch_interval_ms", DEFAULT_LAUNCH_INTERVAL)))
    delay = max(0, int(config.get("close_delay", DEFAULT_CLOSE_DELAY)))

    active_items = [it for it in config.get("items", []) if it.get("enabled", True)]
    total = len(active_items)

    lines = [
        "@echo off",
        "chcp 65001 >nul",
        f"title {title}",
        "",
    ]

    if run_as_admin:
        lines.extend([
            ":: --- 自动申请管理员最高权限 (UAC Elevation，无权限限制) ---",
            "net session >nul 2>&1",
            "if %errorlevel% neq 0 (",
            '    set "BAT_SELF=%~f0"',
            '    powershell -NoProfile -ExecutionPolicy Bypass -Command "Start-Process -FilePath $env:BAT_SELF -Verb RunAs"',
            "    if errorlevel 1 (",
            "        echo [报错] 管理员权限申请被拒绝或失败，请右键以管理员身份运行此脚本！",
            "        pause",
            "    )",
            "    exit /b",
            ")",
            "",
        ])

    lines.extend([
        'cd /d "%~dp0"',
        "set /a OK_COUNT=0",
        "set /a ERR_COUNT=0",
        "set /a WARN_COUNT=0",
        "",
        "echo ========================================================",
        f"echo           正在运行: {title} (共 {total} 项 · {'管理员最高权限' if run_as_admin else '标准权限'})...",
        "echo ========================================================",
        "",
    ])

    for idx, it in enumerate(active_items, start=1):
        lines.extend(generate_single_command_lines(it, idx, total, bat_dir, use_rel, use_env))
        if interval_ms > 0 and idx < total:
            lines.append(f":: 项间额外延迟 {interval_ms} ms")
            lines.append(f'powershell -NoProfile -Command "Start-Sleep -Milliseconds {interval_ms}" >nul 2>&1')
            lines.append("")

    lines.append("echo ========================================================")
    lines.append(f"echo 执行汇总: 成功 %OK_COUNT%/{total} 项 ^| 报错 %ERR_COUNT% 项 ^| 警告 %WARN_COUNT% 项")
    lines.append("if %ERR_COUNT% gtr 0 (")
    lines.append("    echo [异常提示] 以上列表中有 %ERR_COUNT% 项出现报错，请检查上方 [报错] 信息！")
    lines.append(")")
    lines.append("echo ========================================================")

    if delay > 0:
        lines.append("setlocal enabledelayedexpansion")
        lines.append('for /f "delims=" %%a in (\'copy /Z "%COMSPEC%" nul\') do if not defined CR set "CR=%%a"')
        lines.append('set "CR=!CR:~0,1!"')
        lines.append(f"for /l %%i in ({delay},-1,1) do (")
        lines.append('    <nul set /p "=所有启动项已按序执行完毕！窗口将在 %%i 秒后自动关闭!   !CR!"')
        lines.append("    timeout /t 1 /nobreak >nul")
        lines.append(")")
        lines.append("endlocal")
        lines.append("echo 所有启动项已按序执行完毕！窗口将在 0 秒后自动关闭!   ")
        lines.append("echo ========================================================")
        lines.append("exit")
    else:
        # Default: keep terminal open with no countdown and no auto-close
        lines.append("echo 终端已保持打开（不自动关闭、无倒计时），上方已保留完整运行与报错日志。")
        lines.append("echo 如需关闭窗口，请直接点击右上角 × 或按任意键退出...")
        lines.append("pause >nul")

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
class ItemEditorDialog(QDialog):
    def __init__(self, item_data: dict = None, is_dark: bool = False, parent=None):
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
            "launch_mode": "start_direct",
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
        self.title_lbl = QLabel("配置按序启动项 / Edit Launch Item", self.card)
        self.title_lbl.setFont(make_ui_font(9.5, bold=True))
        header.addWidget(self.title_lbl)
        header.addStretch(1)
        layout.addLayout(header)

        path_row = QHBoxLayout()
        path_row.setSpacing(6)
        self.path_input = QLineEdit(self.item_data.get("target_path", ""), self.card)
        self.path_input.setFont(make_ui_font(8.5))
        self.path_input.setPlaceholderText("目标脚本/程序路径 (.py / .vbs / .bat / .exe / .ahk ...)")
        self.path_input.textChanged.connect(self.on_path_changed)

        self.browse_btn = QPushButton("浏览文件...", self.card)
        self.browse_btn.setCursor(CURSOR_POINTER)
        self.browse_btn.setFont(make_ui_font(8, bold=True))
        self.browse_btn.clicked.connect(self.browse_target_file)

        path_row.addWidget(self.path_input, 1)
        path_row.addWidget(self.browse_btn)
        layout.addLayout(path_row)

        self.name_input = QLineEdit(self.item_data.get("name", ""), self.card)
        self.name_input.setFont(make_ui_font(8.5))
        self.name_input.setPlaceholderText("显示名称 / 注释描述 (例如: 清理旧 Python 进程)")
        layout.addWidget(self.name_input)

        mode_row = QHBoxLayout()
        mode_row.setSpacing(6)

        self.mode_combo = QComboBox(self.card)
        self.mode_combo.setFont(make_ui_font(8))
        self.mode_combo.setCursor(CURSOR_POINTER)
        self.mode_combo.addItem("模式: 标准独立启动 (start \"\" / vbs,exe,ahk)", "start_direct")
        self.mode_combo.addItem("模式: Python 无黑框后台 (pythonw)", "pythonw")
        self.mode_combo.addItem("模式: Python 保留终端窗口 (python)", "python_console")
        self.mode_combo.addItem("模式: 独立调用批处理 (cmd /c .bat/.cmd)", "call_bat")
        self.mode_combo.addItem("模式: 最小化窗口启动 (start /min)", "start_min")
        self.mode_combo.addItem("模式: PowerShell 隐藏运行 (-WindowStyle Hidden)", "powershell_hidden")

        cur_mode = self.item_data.get("launch_mode", "start_direct")
        m_idx = self.mode_combo.findData(cur_mode)
        self.mode_combo.setCurrentIndex(m_idx if m_idx >= 0 else 0)

        mode_row.addWidget(self.mode_combo, 1)
        layout.addLayout(mode_row)

        wd_row = QHBoxLayout()
        wd_row.setSpacing(6)
        self.workdir_input = QLineEdit(self.item_data.get("work_dir", ""), self.card)
        self.workdir_input.setFont(make_ui_font(8.5))
        self.workdir_input.setPlaceholderText("工作目录 (/d 起始路径，留空默认使用文件所在文件夹)")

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
        self.wait_chk = QCheckBox("等待此项执行完毕再启动下一项 (start /wait 同步阻塞；常驻服务请勿勾选)", self.card)
        self.wait_chk.setFont(make_ui_font(8, bold=True))
        default_wait = detect_default_wait_complete(self.item_data.get("target_path", ""))
        self.wait_chk.setChecked(bool(self.item_data.get("wait_complete", default_wait)))
        wait_row.addWidget(self.wait_chk)
        layout.addLayout(wait_row)

        opt_row = QHBoxLayout()
        self.exists_chk = QCheckBox("生成 if not exist 文件存在性报错校验 (推荐)", self.card)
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
        p = Path(os.path.expandvars(p_str))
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
        start_dir = str(PROJECT_DIR)
        cur = os.path.expandvars(self.path_input.text().strip().strip('"'))
        if cur and Path(cur).parent.exists():
            start_dir = str(Path(cur).parent)

        file_path, _ = QFileDialog.getOpenFileName(
            self,
            "选择要快捷启动的脚本或程序",
            start_dir,
            "所有支持类型 (*.py *.pyw *.vbs *.bat *.cmd *.exe *.ahk *.au3 *.ps1 *.lnk);;Python 脚本 (*.py *.pyw);;VBScript / 批处理 (*.vbs *.bat *.cmd);;可执行程序 (*.exe);;所有文件 (*.*)"
        )
        if file_path:
            norm = str(Path(file_path).resolve())
            self.path_input.setText(norm)
            self.workdir_input.setText(str(Path(norm).parent))
            if not self.name_input.text().strip():
                self.name_input.setText(f"启动 {Path(norm).stem}")

    def browse_work_dir(self):
        start_dir = os.path.expandvars(self.workdir_input.text().strip()) or str(PROJECT_DIR)
        folder = QFileDialog.getExistingDirectory(self, "选择工作目录", start_dir)
        if folder:
            self.workdir_input.setText(str(Path(folder).resolve()))

    def on_accept(self):
        target = self.path_input.text().strip().strip('"')
        if not target:
            self.path_input.setFocus()
            return
        resolved_target = os.path.expandvars(target)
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
# 5. Live BAT Script Preview Dialog
# ------------------------------------------------------------------------------
class BatPreviewDialog(QDialog):
    def __init__(self, script_text: str, out_path: Path = None, is_dark: bool = False, parent=None):
        super().__init__(parent)
        self.setWindowFlags(FLAG_DIALOG)
        self.setAttribute(WA_TRANSLUCENT)
        self.script_text = script_text
        self.out_path = out_path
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

        title = QLabel("BAT 按序启动脚本实时预览 (UTF-8 / CRLF)", card)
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
        copy_btn.clicked.connect(self._on_copy)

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

    def _on_copy(self):
        copy_bat_to_clipboard(self.out_path, self.script_text)
        send_toast_notification("已复制 BAT 代码到剪贴板", 1500)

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
class LauncherRowWidget(QWidget):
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

        mode_tag = item_data.get("launch_mode", "start_direct")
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
class BatLauncherBuilderPanel(QWidget):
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
        self._last_synced_name = self.cfg.get("bat_filename", "一键启动工作台")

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
        self.update_path_preview()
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

        self.header_title_lbl = QLabel("BAT 按序快捷启动生成器", self.header_bar)
        self.header_title_lbl.setFont(make_ui_font(8.5, bold=True))

        self.import_bat_btn = QPushButton("导入BAT", self.header_bar)
        self.import_bat_btn.setCursor(CURSOR_POINTER)
        self.import_bat_btn.setToolTip("从现有 .bat 脚本解析导入启动项")
        self.import_bat_btn.setFont(make_ui_font(8, bold=True))
        self.import_bat_btn.clicked.connect(self.import_from_existing_bat)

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
        header.addWidget(self.import_bat_btn)
        header.addWidget(self.setting_btn)
        header.addWidget(self.close_win_btn)
        card_layout.addWidget(self.header_bar)

        # --- 2. Collapsible Setting Panel (Transparency + Path Portability Rules) ---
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
        for label_txt, preset_val in [("0% 白底", 0), ("20%", 20), ("40%", 40), ("70%", 70), ("95%", 95)]:
            btn = QPushButton(label_txt, self.setting_panel)
            btn.setCursor(CURSOR_POINTER)
            btn.setFont(make_ui_font(7.5, bold=True))
            btn.clicked.connect(lambda checked=False, v=preset_val: self.opacity_slider.setValue(v))
            preset_row.addWidget(btn)
            self.preset_buttons.append((btn, preset_val))
        cp_layout.addLayout(preset_row)

        self.env_var_chk = QCheckBox("忽略系统用户名 (自动转为 %USERPROFILE% / %APPDATA% 等变量，便于跨机迁移)", self.setting_panel)
        self.env_var_chk.setFont(make_ui_font(8))
        self.env_var_chk.setChecked(bool(self.cfg.get("use_env_vars", True)))
        self.env_var_chk.stateChanged.connect(self.on_meta_changed)
        cp_layout.addWidget(self.env_var_chk)

        self.rel_path_chk = QCheckBox("非桌面同目录转 %~dp0 相对路径 (仅限脚本与目标始终放在同一文件夹时)", self.setting_panel)
        self.rel_path_chk.setFont(make_ui_font(8))
        self.rel_path_chk.setChecked(bool(self.cfg.get("use_relative_dp0", False)))
        self.rel_path_chk.stateChanged.connect(self.on_meta_changed)
        cp_layout.addWidget(self.rel_path_chk)

        card_layout.addWidget(self.setting_panel)

        # --- 3. Custom BAT Name, Save Directory, Close Behavior, Interval & Privilege ---
        meta_box = QVBoxLayout()
        meta_box.setSpacing(5)

        # Row A: Custom BAT Filename + CMD Window Title
        name_row = QHBoxLayout()
        name_row.setSpacing(6)

        self.bat_name_input = QLineEdit(self.cfg.get("bat_filename", "一键启动工作台"), self.card)
        self.bat_name_input.setFont(make_ui_font(8.5, bold=True))
        self.bat_name_input.setPlaceholderText("自定义 BAT 文件名 (自动补全 .bat)")
        self.bat_name_input.setToolTip("自定义生成的 .bat 脚本文件名，无需手动输入 .bat 后缀")
        self.bat_name_input.textChanged.connect(self.on_bat_name_changed)

        self.bat_title_input = QLineEdit(self.cfg.get("bat_title", "按序管理员权限快捷启动工作台"), self.card)
        self.bat_title_input.setFont(make_ui_font(8.5))
        self.bat_title_input.setPlaceholderText("CMD 窗口标题 (留空默认同文件名)")
        self.bat_title_input.setToolTip("运行 BAT 时命令行窗口顶部显示的标题")
        self.bat_title_input.textChanged.connect(self.on_meta_changed)

        name_row.addWidget(self.bat_name_input, 1)
        name_row.addWidget(self.bat_title_input, 1)
        meta_box.addLayout(name_row)

        # Row B: Save Directory (Defaults to Desktop) + Reset Desktop + Browse Folder + Search
        dir_row = QHBoxLayout()
        dir_row.setSpacing(6)

        self.output_dir_input = QLineEdit(self.cfg.get("output_dir", str(get_desktop_dir())), self.card)
        self.output_dir_input.setFont(make_ui_font(8.5))
        self.output_dir_input.setPlaceholderText("BAT 保存文件夹 (默认桌面)")
        self.output_dir_input.textChanged.connect(self.on_output_dir_changed)

        self.desktop_btn = QPushButton("桌面", self.card)
        self.desktop_btn.setCursor(CURSOR_POINTER)
        self.desktop_btn.setToolTip("一键恢复默认保存到桌面")
        self.desktop_btn.setFont(make_ui_font(8, bold=True))
        self.desktop_btn.clicked.connect(self.reset_to_desktop_dir)

        self.select_out_btn = QPushButton("保存位置", self.card)
        self.select_out_btn.setCursor(CURSOR_POINTER)
        self.select_out_btn.setToolTip("自定义选择 BAT 脚本保存目录")
        self.select_out_btn.setFont(make_ui_font(8, bold=True))
        self.select_out_btn.clicked.connect(self.choose_output_dir)

        self.search_input = QLineEdit(self.card)
        self.search_input.setFont(make_ui_font(8.5))
        self.search_input.setPlaceholderText("filter 过滤...")
        self.search_input.setClearButtonEnabled(True)
        self.search_input.textChanged.connect(self.render_list)

        dir_row.addWidget(self.output_dir_input, 3)
        dir_row.addWidget(self.desktop_btn)
        dir_row.addWidget(self.select_out_btn)
        dir_row.addWidget(self.search_input, 2)
        meta_box.addLayout(dir_row)

        # Row C: Keep Terminal Open (0 = default) + Step Interval + Admin UAC Toggle
        timing_priv_row = QHBoxLayout()
        timing_priv_row.setSpacing(6)

        self.delay_spin = QSpinBox(self.card)
        self.delay_spin.setRange(0, 300)
        self.delay_spin.setValue(max(0, int(self.cfg.get("close_delay", DEFAULT_CLOSE_DELAY))))
        self.delay_spin.setPrefix("完结自动关闭: ")
        self.delay_spin.setSuffix(" 秒")
        self.delay_spin.setSpecialValueText("不自动关闭 (无倒计时)")
        self.delay_spin.setFont(make_ui_font(8, bold=True))
        self.delay_spin.setToolTip("默认 0：终端不自动关闭、无倒计时，完整保留运行与报错信息；设为大于 0 则按秒数倒计时关闭")
        self.delay_spin.valueChanged.connect(self.on_meta_changed)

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
        self.admin_chk.setToolTip("开启后，运行生成的 .bat 时自动申请管理员权限，无限制执行 taskkill 及系统命令")
        self.admin_chk.setChecked(bool(self.cfg.get("run_as_admin", True)))
        self.admin_chk.stateChanged.connect(self.on_meta_changed)

        timing_priv_row.addWidget(self.delay_spin)
        timing_priv_row.addWidget(self.interval_spin)
        timing_priv_row.addWidget(self.admin_chk, 1)
        meta_box.addLayout(timing_priv_row)

        # Live Target Path Preview Strip
        self.path_preview_lbl = QLabel("", self.card)
        self.path_preview_lbl.setFont(make_ui_font(7.5))
        meta_box.addWidget(self.path_preview_lbl)

        card_layout.addLayout(meta_box)

        # --- 4. Quick Add / Reorder Toolbar ---
        action_bar = QHBoxLayout()
        action_bar.setSpacing(5)

        self.add_files_btn = QPushButton("+ 批量添加文件 (支持直接拖入窗口)", self.card)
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

        # --- 6. Inline Feedback Status & Footer Action Bar ---
        self.status_lbl = QLabel("提示: 点击生成将默认保存到桌面，并自动复制文件与代码到剪贴板", self.card)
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
        self.copy_code_btn.setToolTip("复制 BAT 脚本代码与文件到剪贴板")
        self.copy_code_btn.setFont(make_ui_font(8, bold=True))
        self.copy_code_btn.clicked.connect(self.copy_bat_script_only)

        self.test_bat_btn = QPushButton("生成并运行", self.card)
        self.test_bat_btn.setCursor(CURSOR_POINTER)
        self.test_bat_btn.setToolTip("生成 BAT 并立即以设定的权限运行（若首项含 taskkill 会同时关闭本生成器界面）")
        self.test_bat_btn.setFont(make_ui_font(8, bold=True))
        self.test_bat_btn.clicked.connect(lambda: self.generate_bat_file(run_after=True))

        self.generate_btn = QPushButton("生成并复制 BAT", self.card)
        self.generate_btn.setCursor(CURSOR_POINTER)
        self.generate_btn.setFont(make_ui_font(8.5, bold=True))
        self.generate_btn.clicked.connect(lambda: self.generate_bat_file(run_after=False))

        footer.addWidget(self.preview_btn)
        footer.addWidget(self.copy_code_btn)
        footer.addStretch(1)
        footer.addWidget(self.test_bat_btn)
        footer.addWidget(self.generate_btn)
        card_layout.addLayout(footer)

        outer.addWidget(self.card)
        self.setMinimumSize(510, 520)
        self.resize(DEFAULT_PANEL_WIDTH, DEFAULT_PANEL_HEIGHT)

    # --- Drag-and-Drop Files into Panel ---
    def dragEnterEvent(self, event):
        if event.mimeData().hasUrls():
            event.acceptProposedAction()

    def dropEvent(self, event):
        urls = event.mimeData().urls()
        added = 0
        for u in urls:
            local_p = u.toLocalFile()
            if local_p and os.path.isfile(local_p):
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

    def update_path_preview(self):
        out_path = resolve_output_bat_path(self.cfg)
        self.cfg["output_bat_path"] = str(out_path)
        tags = []
        tags.append("管理员最高权限" if self.cfg.get("run_as_admin", True) else "标准权限")
        cd = int(self.cfg.get("close_delay", DEFAULT_CLOSE_DELAY))
        tags.append("终端常驻·展示报错" if cd == 0 else f"{cd}秒倒计时关闭")
        if self.cfg.get("use_env_vars", True):
            tags.append("%USERPROFILE%变量")
        self.path_preview_lbl.setText(f"输出目标: {out_path}  [{' · '.join(tags)}]")
        self.path_preview_lbl.setToolTip(str(out_path))

    def on_bat_name_changed(self, text: str):
        clean_stem = Path(sanitize_bat_filename(text)).stem if text.strip() else "一键启动工作台"
        cur_title = self.bat_title_input.text().strip()
        if not cur_title or cur_title == self._last_synced_name:
            self.bat_title_input.blockSignals(True)
            self.bat_title_input.setText(clean_stem)
            self.bat_title_input.blockSignals(False)
        self._last_synced_name = clean_stem
        self.on_meta_changed()

    def on_output_dir_changed(self, text: str):
        p_str = text.strip().strip('"')
        if p_str.lower().endswith(".bat"):
            p = Path(p_str)
            self.output_dir_input.blockSignals(True)
            self.output_dir_input.setText(str(p.parent))
            self.output_dir_input.blockSignals(False)
            self.bat_name_input.setText(p.stem)
        self.on_meta_changed()

    def on_meta_changed(self):
        self.cfg["bat_filename"] = self.bat_name_input.text().strip() or "一键启动工作台"
        self.cfg["bat_title"] = self.bat_title_input.text().strip()
        self.cfg["output_dir"] = self.output_dir_input.text().strip() or str(get_desktop_dir())
        self.cfg["run_as_admin"] = self.admin_chk.isChecked()
        self.cfg["use_env_vars"] = self.env_var_chk.isChecked()
        self.cfg["use_relative_dp0"] = self.rel_path_chk.isChecked()
        self.cfg["close_delay"] = int(self.delay_spin.value())
        self.cfg["launch_interval_ms"] = int(self.interval_spin.value())
        self.update_path_preview()
        self.save_timer.start(250)

    def persist_config(self):
        self.cfg["transparency"] = self.transparency
        save_config(self.cfg)

    def reset_to_desktop_dir(self):
        desktop = str(get_desktop_dir())
        self.output_dir_input.setText(desktop)
        self.set_status(f"已切换保存位置为桌面: {desktop}")
        send_toast_notification("已恢复默认保存到桌面", 1400)

    def choose_output_dir(self):
        cur_dir = os.path.expandvars(self.output_dir_input.text().strip()) or str(get_desktop_dir())
        folder = QFileDialog.getExistingDirectory(
            self, "选择生成的 BAT 脚本保存文件夹", cur_dir
        )
        if folder:
            resolved = str(Path(folder).resolve())
            self.output_dir_input.setText(resolved)
            self.set_status(f"已自定义保存位置: {resolved}")

    # --- Add / Edit / Move / Remove / Toggle Wait Items ---
    def add_files_batch(self):
        files, _ = QFileDialog.getOpenFileNames(
            self,
            "批量选择要快捷启动的文件 (可多选)",
            str(PROJECT_DIR),
            "所有支持类型 (*.py *.pyw *.vbs *.bat *.cmd *.exe *.ahk *.au3 *.ps1 *.lnk);;Python (*.py *.pyw);;VBS / BAT (*.vbs *.bat *.cmd);;EXE 程序 (*.exe);;所有文件 (*.*)"
        )
        if not files:
            return
        for f in files:
            self.cfg["items"].append(build_default_item_from_path(f))
        self.persist_config()
        self.render_list()
        self.set_status(f"已批量添加 {len(files)} 个启动项")
        send_toast_notification(f"已添加 {len(files)} 个启动项", 1500)

    def add_item_manually(self):
        dlg = ItemEditorDialog(None, is_dark=(self.transparency > 0), parent=self)
        if dlg.exec():
            self.cfg["items"].append(dlg.item_data)
            self.persist_config()
            self.render_list(select_idx=len(self.cfg["items"]) - 1)

    def edit_item_at(self, idx: int):
        items = self.cfg.get("items", [])
        if idx < 0 or idx >= len(items):
            return
        dlg = ItemEditorDialog(items[idx], is_dark=(self.transparency > 0), parent=self)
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
        target = os.path.expandvars(it.get("target_path", ""))
        if not target or not os.path.exists(target):
            send_toast_notification(f"未找到目标文件: {target}", 2000, "error")
            return

        wd = os.path.expandvars(it.get("work_dir") or "") or str(Path(target).parent)
        mode = it.get("launch_mode", "start_direct")
        args = it.get("args", "").strip()
        arg_list = args.split() if args else []
        use_admin = (os.name == "nt" and self.admin_chk.isChecked())

        try:
            if use_admin:
                if mode == "call_bat":
                    params = f'/c ""{target}" {args}"' if args else f'/c ""{target}""'
                    ctypes.windll.shell32.ShellExecuteW(None, "runas", "cmd.exe", params, wd, 1)
                elif mode in ("pythonw", "python_console"):
                    exe_name = "pythonw.exe" if mode == "pythonw" else "python.exe"
                    show_cmd = 0 if mode == "pythonw" else 1
                    params = f'"{target}" {args}'.strip()
                    ctypes.windll.shell32.ShellExecuteW(None, "runas", exe_name, params, wd, show_cmd)
                elif mode == "powershell_hidden":
                    params = f'-NoProfile -ExecutionPolicy Bypass -WindowStyle Hidden -File "{target}" {args}'.strip()
                    ctypes.windll.shell32.ShellExecuteW(None, "runas", "powershell.exe", params, wd, 0)
                else:
                    show_cmd = 7 if mode == "start_min" else 1
                    ctypes.windll.shell32.ShellExecuteW(None, "runas", target, args, wd, show_cmd)
            else:
                if mode == "pythonw":
                    subprocess.Popen(["pythonw", target] + arg_list, cwd=wd)
                elif mode == "python_console":
                    subprocess.Popen(["python", target] + arg_list, cwd=wd, creationflags=subprocess.CREATE_NEW_CONSOLE)
                elif mode == "powershell_hidden":
                    subprocess.Popen(
                        ["powershell", "-NoProfile", "-ExecutionPolicy", "Bypass", "-WindowStyle", "Hidden", "-File", target] + arg_list,
                        cwd=wd
                    )
                else:
                    os.startfile(target)
            send_toast_notification(f"已触发测试启动: {it.get('name', '')}", 1600)
        except Exception as e:
            send_toast_notification(f"启动失败: {e}", 2200, "error")

    def import_from_existing_bat(self):
        bat_file, _ = QFileDialog.getOpenFileName(
            self, "选择要导入解析的 BAT 文件", str(get_desktop_dir()), "Batch Files (*.bat *.cmd)"
        )
        if not bat_file:
            return
        bat_path = Path(bat_file).resolve()
        bat_dir = bat_path.parent
        try:
            content = bat_path.read_text(encoding="utf-8", errors="ignore")
        except Exception:
            return

        imported = []
        pending_comment = ""
        pending_wait = None
        for raw_line in content.splitlines():
            line = raw_line.strip()
            if line.startswith("::"):
                if "同步等待" in line:
                    pending_wait = True
                elif "异步启动" in line:
                    pending_wait = False
                cleaned = re.sub(r"^::\s*\d+\.\s*", "", line)
                cleaned = re.sub(r"\s*\((?:同步|异步)[^)]*\)\s*$", "", cleaned).strip()
                if cleaned and not cleaned.startswith("---"):
                    pending_comment = cleaned
                continue
            if "start " in line.lower() or line.lower().startswith("call "):
                if "Start-Process -FilePath $env:BAT_SELF" in line:
                    continue
                resolved_line = os.path.expandvars(line.replace("%~dp0", str(bat_dir) + os.sep))
                has_wait = "/wait" in resolved_line.lower() or line.lower().startswith("call ")
                quoted = re.findall(r'"([^"]+)"', resolved_line)
                paths = [q for q in quoted if q.strip()]
                if not paths:
                    continue

                if "pythonw" in resolved_line.lower() and len(paths) >= 2:
                    wd = paths[0]
                    target = str(Path(wd) / paths[1])
                    mode = "pythonw"
                elif "python " in resolved_line.lower() and len(paths) >= 2:
                    wd = paths[0]
                    target = str(Path(wd) / paths[1])
                    mode = "python_console"
                elif "/d" in resolved_line.lower() and len(paths) >= 2:
                    wd = paths[0]
                    target = paths[1]
                    mode = "call_bat" if Path(target).suffix.lower() in (".bat", ".cmd") else "start_direct"
                else:
                    target = paths[-1]
                    wd = str(Path(target).parent)
                    mode = "call_bat" if (line.lower().startswith("call ") or Path(target).suffix.lower() in (".bat", ".cmd")) else "start_direct"

                item = build_default_item_from_path(target)
                item["work_dir"] = wd
                item["launch_mode"] = mode
                item["wait_complete"] = pending_wait if pending_wait is not None else has_wait
                pending_wait = None
                if pending_comment:
                    item["name"] = pending_comment
                    pending_comment = ""
                imported.append(item)

        if imported:
            self.cfg["items"].extend(imported)
            self.bat_name_input.setText(bat_path.stem)
            self.output_dir_input.setText(str(bat_dir))
            self.persist_config()
            self.render_list()
            self.set_status(f"已从 {bat_path.name} 导入 {len(imported)} 个启动项")
            send_toast_notification(f"成功从 BAT 导入 {len(imported)} 个启动项", 1800)
        else:
            send_toast_notification("未在所选 BAT 中识别到可解析的启动行", 1800)

    # --- Preview & Generate Final BAT File ---
    def open_preview_dialog(self):
        script_text = build_full_bat_script(self.cfg)
        out_path = resolve_output_bat_path(self.cfg)
        dlg = BatPreviewDialog(script_text, out_path=out_path, is_dark=(self.transparency > 0), parent=self)
        dlg.exec()

    def copy_bat_script_only(self):
        script_text = build_full_bat_script(self.cfg)
        out_path = resolve_output_bat_path(self.cfg)
        copy_bat_to_clipboard(out_path, script_text)
        self.set_status("BAT 脚本代码（及已生成文件）已复制到剪贴板")
        send_toast_notification("BAT 脚本代码已复制到剪贴板！", 1600)

    def generate_bat_file(self, run_after: bool = False):
        if not self.cfg.get("items"):
            send_toast_notification("列表为空，请先添加要启动的文件或脚本！", 2000, "error")
            return

        self.on_meta_changed()
        out_path = resolve_output_bat_path(self.cfg)
        out_path.parent.mkdir(parents=True, exist_ok=True)
        script_text = build_full_bat_script(self.cfg)

        try:
            # Write UTF-8 without BOM (matches chcp 65001 in Windows CMD)
            out_path.write_text(script_text, encoding="utf-8", newline="")
            # Automatically copy BOTH the .bat file and its code to clipboard
            copy_bat_to_clipboard(out_path, script_text)
            self.persist_config()

            ok_msg = f"✓ 已生成 [{out_path.name}] 到 {out_path.parent}，并自动复制到剪贴板"
            self.set_status(ok_msg)
            send_toast_notification(f"已生成 {out_path.name} 并复制到剪贴板", 2200)

            if run_after:
                subprocess.Popen(["cmd.exe", "/c", "start", "", str(out_path)], cwd=str(out_path.parent))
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

            row_widget = LauncherRowWidget(idx, info, self.transparency, self.list_widget)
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
            if isinstance(widget, LauncherRowWidget):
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
        act_copy_cmd = menu.addAction("复制单项 BAT 代码")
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
            bat_dir = resolve_output_bat_path(self.cfg).parent
            lines = generate_single_command_lines(
                self.cfg["items"][idx], 1, 1, bat_dir,
                self.rel_path_chk.isChecked(), self.env_var_chk.isChecked()
            )
            QApplication.clipboard().setText("\r\n".join(lines))
            send_toast_notification("单项 BAT 代码已复制到剪贴板", 1500)
        elif chosen == act_open_dir:
            target = os.path.expandvars(self.cfg["items"][idx].get("target_path", ""))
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
            sub_fg = PALETTE_BLACK_SUB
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
            sub_fg = "#A1A1AA"
            cp_bg = f"rgba(255, 255, 255, {sub_alpha})"
            cp_border = f"1px solid rgba(255, 255, 255, {edge_alpha})"
            count_bg = f"rgba(255, 255, 255, {sub_hover})"
            count_fg = "#F4F4F5"
            scroll_col = "rgba(255, 255, 255, 58)"

        self.setting_panel.setStyleSheet(f"QFrame#settingPanel {{ background-color: {cp_bg}; border: {cp_border}; border-radius: 8px; }}")
        self.count_lbl.setStyleSheet(f"{FONT_STYLE_BASE} color: {count_fg}; background: {count_bg}; border-radius: 5px; padding: 2px 8px;")
        self.header_title_lbl.setStyleSheet(f"{FONT_STYLE_BASE} color: {text_fg}; background: transparent;")
        self.admin_chk.setStyleSheet(f"{FONT_STYLE_BASE} color: {rose_accent}; background: transparent;")
        self.env_var_chk.setStyleSheet(f"{FONT_STYLE_BASE} color: {text_fg}; background: transparent;")
        self.rel_path_chk.setStyleSheet(f"{FONT_STYLE_BASE} color: {text_fg}; background: transparent;")
        self.path_preview_lbl.setStyleSheet(f"{FONT_STYLE_BASE} color: {sub_fg}; background: transparent; padding-left: 2px;")
        self.status_lbl.setStyleSheet(f"{FONT_STYLE_BASE} color: {rose_accent}; background: transparent; padding-left: 2px;")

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
        self.delay_spin.setStyleSheet(spin_ss)
        self.interval_spin.setStyleSheet(spin_ss)

        input_ss = f"""
            QLineEdit {{ {FONT_STYLE_BASE} background-color: {ctrl_bg}; color: {text_fg}; border: none; border-radius: 7px; padding: 5px 9px; }}
            QLineEdit:focus {{ background-color: {ctrl_hover}; }}
        """
        for inp in (self.bat_name_input, self.bat_title_input, self.output_dir_input, self.search_input):
            inp.setStyleSheet(input_ss)

        neutral_btn_ss = f"""
            QPushButton {{ {FONT_STYLE_BASE} background-color: {ctrl_bg}; color: {text_fg}; border: none; border-radius: 6px; padding: 4px 10px; }}
            QPushButton:hover {{ background-color: {ctrl_hover}; color: {rose_accent}; }}
        """
        for b in (self.import_bat_btn, self.desktop_btn, self.select_out_btn, self.add_custom_btn, self.up_btn, self.down_btn, self.preview_btn, self.copy_code_btn):
            b.setStyleSheet(neutral_btn_ss)

        self.close_win_btn.setStyleSheet(f"""
            QPushButton {{ {FONT_STYLE_BASE} background: transparent; color: {text_fg}; border: none; border-radius: 6px; }}
            QPushButton:hover {{ background-color: rgba(225, 29, 72, 32); color: {rose_accent}; }}
        """)

        orange_bg = "rgba(251, 146, 60, 32)" if is_dark else "rgba(194, 65, 12, 24)"
        orange_hv = "rgba(251, 146, 60, 50)" if is_dark else "rgba(194, 65, 12, 42)"
        orange_fg = PALETTE_ORANGE_LIGHT if is_dark else PALETTE_ORANGE
        for b in (self.add_files_btn, self.test_bat_btn):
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
            if isinstance(widget, LauncherRowWidget):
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
    panel = BatLauncherBuilderPanel()
    panel.show()
    sys.exit(app.exec())


if __name__ == "__main__":
    main()