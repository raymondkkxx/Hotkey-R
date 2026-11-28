# -*- coding: utf-8 -*-
import os
import sys
import json
import ctypes
from ctypes import wintypes
import subprocess
from pathlib import Path

# ==============================================================================
# 1. Qt 自适应导入 (PySide6 / PyQt6 / PyQt5)
# ==============================================================================
try:
    from PySide6 import QtCore, QtGui, QtWidgets
    from PySide6.QtCore import Qt, QTimer, Signal, QSize, QRectF, QRect, QFileInfo
    from PySide6.QtWidgets import (
        QApplication, QWidget, QVBoxLayout, QHBoxLayout, QGridLayout, QLabel,
        QPushButton, QListWidget, QListWidgetItem, QGraphicsDropShadowEffect,
        QMenu, QLineEdit, QPlainTextEdit, QAbstractItemView, QSlider, QFrame,
        QCheckBox, QDialog, QStackedWidget, QMessageBox, QTreeWidget,
        QTreeWidgetItem, QHeaderView, QFileIconProvider
    )
    from PySide6.QtGui import QFont, QColor, QPainter, QBrush, QPen
except ImportError:
    try:
        from PyQt6 import QtCore, QtGui, QtWidgets
        from PyQt6.QtCore import Qt, QTimer, pyqtSignal as Signal, QSize, QRectF, QRect, QFileInfo
        from PyQt6.QtWidgets import (
            QApplication, QWidget, QVBoxLayout, QHBoxLayout, QGridLayout, QLabel,
            QPushButton, QListWidget, QListWidgetItem, QGraphicsDropShadowEffect,
            QMenu, QLineEdit, QPlainTextEdit, QAbstractItemView, QSlider, QFrame,
            QCheckBox, QDialog, QStackedWidget, QMessageBox, QTreeWidget,
            QTreeWidgetItem, QHeaderView, QFileIconProvider
        )
        from PyQt6.QtGui import QFont, QColor, QPainter, QBrush, QPen
    except ImportError:
        from PyQt5 import QtCore, QtGui, QtWidgets
        from PyQt5.QtCore import Qt, QTimer, pyqtSignal as Signal, QSize, QRectF, QRect, QFileInfo
        from PyQt5.QtWidgets import (
            QApplication, QWidget, QVBoxLayout, QHBoxLayout, QGridLayout, QLabel,
            QPushButton, QListWidget, QListWidgetItem, QGraphicsDropShadowEffect,
            QMenu, QLineEdit, QPlainTextEdit, QAbstractItemView, QSlider, QFrame,
            QCheckBox, QDialog, QStackedWidget, QMessageBox, QTreeWidget,
            QTreeWidgetItem, QHeaderView, QFileIconProvider
        )
        from PyQt5.QtGui import QFont, QColor, QPainter, QBrush, QPen

if hasattr(Qt, "WindowType"):
    FLAG_CARD_WINDOW = Qt.WindowType.FramelessWindowHint | Qt.WindowType.Window
    FLAG_DIALOG = Qt.WindowType.FramelessWindowHint | Qt.WindowType.Dialog
    WA_TRANSLUCENT = Qt.WidgetAttribute.WA_TranslucentBackground
    WA_STYLED_BG = Qt.WidgetAttribute.WA_StyledBackground
    ALIGN_CENTER = Qt.AlignmentFlag.AlignCenter
    ALIGN_RIGHT = Qt.AlignmentFlag.AlignRight | Qt.AlignmentFlag.AlignVCenter
    ORIENT_HORIZONTAL = Qt.Orientation.Horizontal
    SCROLL_PER_PIXEL = QAbstractItemView.ScrollMode.ScrollPerPixel
    SCROLLBAR_OFF = Qt.ScrollBarPolicy.ScrollBarAlwaysOff
    CONTEXT_CUSTOM = Qt.ContextMenuPolicy.CustomContextMenu
    SELECT_EXTENDED = QAbstractItemView.SelectionMode.ExtendedSelection
    CURSOR_POINTER = Qt.CursorShape.PointingHandCursor
    CURSOR_SIZEALL = Qt.CursorShape.SizeAllCursor
    CURSOR_HOR = Qt.CursorShape.SizeHorCursor
    CURSOR_VER = Qt.CursorShape.SizeVerCursor
    CURSOR_FDIAG = Qt.CursorShape.SizeFDiagCursor
    CURSOR_BDIAG = Qt.CursorShape.SizeBDiagCursor
    MOUSE_LEFT = Qt.MouseButton.LeftButton
    KEY_ESC = Qt.Key.Key_Escape
    KEY_DELETE = Qt.Key.Key_Delete
    KEY_V = Qt.Key.Key_V
    KEY_UP = Qt.Key.Key_Up
    KEY_DOWN = Qt.Key.Key_Down
    MOD_CTRL = Qt.KeyboardModifier.ControlModifier
    MOD_ALT = Qt.KeyboardModifier.AltModifier
    PEN_NONE = Qt.PenStyle.NoPen
    RENDER_AA = QPainter.RenderHint.Antialiasing
    CHECK_UNCHECKED = Qt.CheckState.Unchecked
    CHECK_PARTIAL = Qt.CheckState.PartiallyChecked
    CHECK_CHECKED = Qt.CheckState.Checked
    ITEM_FLAG_ENABLED = Qt.ItemFlag.ItemIsEnabled
    ITEM_FLAG_SELECTABLE = Qt.ItemFlag.ItemIsSelectable
    ITEM_FLAG_CHECKABLE = Qt.ItemFlag.ItemIsUserCheckable
    ROLE_USER = Qt.ItemDataRole.UserRole
    HEADER_STRETCH = QHeaderView.ResizeMode.Stretch
    HEADER_RESIZE_CONTENTS = QHeaderView.ResizeMode.ResizeToContents
else:
    FLAG_CARD_WINDOW = Qt.FramelessWindowHint | Qt.Window
    FLAG_DIALOG = Qt.FramelessWindowHint | Qt.Dialog
    WA_TRANSLUCENT = Qt.WA_TranslucentBackground
    WA_STYLED_BG = Qt.WA_StyledBackground
    ALIGN_CENTER = Qt.AlignCenter
    ALIGN_RIGHT = Qt.AlignRight | Qt.AlignVCenter
    ORIENT_HORIZONTAL = Qt.Horizontal
    SCROLL_PER_PIXEL = QAbstractItemView.ScrollPerPixel
    SCROLLBAR_OFF = Qt.ScrollBarAlwaysOff
    CONTEXT_CUSTOM = Qt.CustomContextMenu
    SELECT_EXTENDED = QAbstractItemView.ExtendedSelection
    CURSOR_POINTER = Qt.PointingHandCursor
    CURSOR_SIZEALL = Qt.SizeAllCursor
    CURSOR_HOR = Qt.SizeHorCursor
    CURSOR_VER = Qt.SizeVerCursor
    CURSOR_FDIAG = Qt.SizeFDiagCursor
    CURSOR_BDIAG = Qt.SizeBDiagCursor
    MOUSE_LEFT = Qt.LeftButton
    KEY_ESC = Qt.Key_Escape
    KEY_DELETE = Qt.Key_Delete
    KEY_V = Qt.Key_V
    KEY_UP = Qt.Key_Up
    KEY_DOWN = Qt.Key_Down
    MOD_CTRL = Qt.ControlModifier
    MOD_ALT = Qt.AltModifier
    PEN_NONE = Qt.NoPen
    RENDER_AA = QPainter.Antialiasing
    CHECK_UNCHECKED = Qt.Unchecked
    CHECK_PARTIAL = Qt.PartiallyChecked
    CHECK_CHECKED = Qt.Checked
    ITEM_FLAG_ENABLED = Qt.ItemIsEnabled
    ITEM_FLAG_SELECTABLE = Qt.ItemIsSelectable
    ITEM_FLAG_CHECKABLE = Qt.ItemIsUserCheckable
    ROLE_USER = Qt.UserRole
    HEADER_STRETCH = QHeaderView.Stretch
    HEADER_RESIZE_CONTENTS = QHeaderView.ResizeToContents

# ==============================================================================
# 2. 视觉样式与配置常量 (黑 / 玫红 / 深橙配色体系)
# ==============================================================================
FONT_STYLE_BASE = 'font-family: "Consolas", "Microsoft YaHei UI", monospace;'

PALETTE_BLACK = "#18181B"
PALETTE_BLACK_SUB = "#52525B"
PALETTE_ROSE = "#E11D48"
PALETTE_ROSE_LIGHT = "#FB7185"
PALETTE_ROSE_DEEP = "#BE123C"
PALETTE_ORANGE = "#C2410C"
PALETTE_ORANGE_LIGHT = "#FB923C"
PALETTE_ORANGE_DEEP = "#9A3412"

DEFAULT_PANEL_WIDTH = 760
DEFAULT_PANEL_HEIGHT = 760
DEFAULT_TRANSPARENCY = 12  # 0% = 纯白不透明卡片, 1%~95% = 深色半透明玻璃
SCRIPT_DIR = Path(__file__).resolve().parent
UI_CONFIG_FILE = SCRIPT_DIR / "codepacker_ui_config.json"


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
    if UI_CONFIG_FILE.exists():
        try:
            data = json.loads(UI_CONFIG_FILE.read_text(encoding="utf-8"))
            if isinstance(data, dict) and "transparency" in data:
                return clamp_transparency(data["transparency"])
        except Exception:
            pass
    return DEFAULT_TRANSPARENCY


def save_transparency_config(transparency: int):
    try:
        data = {}
        if UI_CONFIG_FILE.exists():
            try:
                old = json.loads(UI_CONFIG_FILE.read_text(encoding="utf-8"))
                if isinstance(old, dict):
                    data = old
            except Exception:
                pass
        data["transparency"] = clamp_transparency(transparency)
        with open(UI_CONFIG_FILE, "w", encoding="utf-8", newline="\n") as f:
            f.write(json.dumps(data, indent=2, ensure_ascii=False))
    except Exception:
        pass


# ==============================================================================
# 3. Windows 原生系统级工具 (真实桌面 / 剪贴板文件注入 / 句柄解锁 / 磁盘枚举)
# ==============================================================================
def get_windows_desktop() -> Path:
    """获取当前用户的 Windows 真实桌面路径"""
    if sys.platform == "win32":
        try:
            shell32 = ctypes.windll.shell32
            shell32.SHGetFolderPathW.argtypes = [
                wintypes.HWND, ctypes.c_int, wintypes.HANDLE, wintypes.DWORD, wintypes.LPWSTR
            ]
            shell32.SHGetFolderPathW.restype = ctypes.c_long
            buf = ctypes.create_unicode_buffer(wintypes.MAX_PATH)
            if shell32.SHGetFolderPathW(None, 0x0000, None, 0, buf) == 0:
                p = Path(buf.value)
                if p.exists():
                    return p
        except Exception:
            pass
    return Path.home() / "Desktop"


def get_system_drives() -> list[Path]:
    """获取本地可用磁盘根目录列表"""
    if sys.platform == "win32":
        drives = []
        bitmask = ctypes.windll.kernel32.GetLogicalDrives()
        for idx in range(26):
            if bitmask & (1 << idx):
                letter = chr(ord("A") + idx)
                p = Path(f"{letter}:\\")
                if p.exists():
                    drives.append(p)
        if drives:
            return drives
    return [Path("/")]


def copy_file_to_clipboard(file_path: Path) -> bool:
    """调用 PowerShell .NET WinForms 将文件实体 (CF_HDROP) 写入剪贴板"""
    if not file_path.exists():
        return False

    abs_path = str(file_path.resolve()).replace("'", "''")
    ps_cmd = (
        "Add-Type -AssemblyName System.Windows.Forms; "
        "$files = New-Object System.Collections.Specialized.StringCollection; "
        f"$files.Add('{abs_path}'); "
        "[System.Windows.Forms.Clipboard]::SetFileDropList($files); "
        "if ([System.Windows.Forms.Clipboard]::ContainsFileDropList()) { exit 0 } else { exit 1 }"
    )

    try:
        creation_flags = 0x08000000 if sys.platform == "win32" else 0
        proc = subprocess.run(
            ["powershell", "-NoProfile", "-Sta", "-Command", ps_cmd],
            capture_output=True,
            text=True,
            creationflags=creation_flags
        )
        return proc.returncode == 0
    except Exception:
        return False


def force_close_and_release(file_path: Path):
    """调用 Windows Restart Manager 解除目标文件占用"""
    if not file_path.exists():
        return
    try:
        with open(file_path, "a", encoding="utf-8"):
            pass
        return
    except PermissionError:
        pass
    except Exception:
        return

    if sys.platform != "win32":
        return

    try:
        rstrtmgr = ctypes.WinDLL("rstrtmgr")
    except Exception:
        subprocess.run(["taskkill", "/F", "/IM", "Typora.exe"], capture_output=True)
        return

    session_key = (wintypes.WCHAR * 33)()
    session_handle = wintypes.DWORD()
    if rstrtmgr.RmStartSession(ctypes.byref(session_handle), 0, session_key) != 0:
        return

    try:
        file_paths = (wintypes.LPCWSTR * 1)(str(file_path.resolve()))
        if rstrtmgr.RmRegisterResources(session_handle, 1, file_paths, 0, None, 0, None) != 0:
            return

        n_proc_needed = wintypes.UINT(0)
        n_proc = wintypes.UINT(0)
        reboot_reasons = wintypes.DWORD()
        res = rstrtmgr.RmGetList(
            session_handle, ctypes.byref(n_proc_needed), ctypes.byref(n_proc), None, ctypes.byref(reboot_reasons)
        )
        if res == 234 or n_proc_needed.value > 0:
            class RM_UNIQUE_PROCESS(ctypes.Structure):
                _fields_ = [("dwProcessId", wintypes.DWORD), ("ProcessStartTime", wintypes.FILETIME)]

            class RM_PROCESS_INFO(ctypes.Structure):
                _fields_ = [
                    ("Process", RM_UNIQUE_PROCESS),
                    ("strAppName", wintypes.WCHAR * 256),
                    ("strServiceShortName", wintypes.WCHAR * 64),
                    ("ApplicationType", wintypes.DWORD),
                    ("AppStatus", wintypes.DWORD),
                    ("TSSessionId", wintypes.DWORD),
                    ("bRestartable", wintypes.BOOL)
                ]

            n_proc = wintypes.UINT(n_proc_needed.value)
            proc_info = (RM_PROCESS_INFO * n_proc.value)()
            if rstrtmgr.RmGetList(
                session_handle, ctypes.byref(n_proc_needed), ctypes.byref(n_proc), proc_info, ctypes.byref(reboot_reasons)
            ) == 0:
                for i in range(n_proc.value):
                    pid = proc_info[i].Process.dwProcessId
                    subprocess.run(["taskkill", "/F", "/PID", str(pid)], capture_output=True)
    finally:
        rstrtmgr.RmEndSession(session_handle)


# ==============================================================================
# 4. 独立打包脚本代码模板 (内置 UTF-8 控制台重配置，兼容 cp1252 等任意系统代码页)
# ==============================================================================
STANDALONE_SCRIPT_TEMPLATE = r'''import os
import sys
import time
import ctypes
from ctypes import wintypes
import subprocess
from datetime import datetime
from pathlib import Path

# ==============================================================================
# 0. 强制 UTF-8 标准输出配置 (彻底解决英文 Windows cp1252 代码页打印中文报错)
# ==============================================================================
if sys.platform == "win32":
    try:
        ctypes.windll.kernel32.SetConsoleOutputCP(65001)
        ctypes.windll.kernel32.SetConsoleCP(65001)
    except Exception:
        pass

for _stream in (sys.stdout, sys.stderr):
    if hasattr(_stream, "reconfigure"):
        try:
            _stream.reconfigure(encoding="utf-8", errors="replace")
        except Exception:
            pass

# ==============================================================================
# 1. 核心配置与目标定义
# ==============================================================================
PROJECT_TITLE = __PROJECT_TITLE__
OUTPUT_FILENAME = __OUTPUT_FILENAME__
ROOT_DIR = Path(__ROOT_DIR__)


def get_desktop_dir() -> Path:
    if sys.platform == "win32":
        try:
            shell32 = ctypes.windll.shell32
            shell32.SHGetFolderPathW.argtypes = [
                wintypes.HWND, ctypes.c_int, wintypes.HANDLE, wintypes.DWORD, wintypes.LPWSTR
            ]
            shell32.SHGetFolderPathW.restype = ctypes.c_long
            buf = ctypes.create_unicode_buffer(wintypes.MAX_PATH)
            if shell32.SHGetFolderPathW(None, 0x0000, None, 0, buf) == 0:
                p = Path(buf.value)
                if p.exists():
                    return p
        except Exception:
            pass
    return Path.home() / "Desktop"


# 生成的 Markdown 文件自动保存在桌面
OUTPUT_FILE = get_desktop_dir() / OUTPUT_FILENAME

# 扫描目标（严格按优先级顺序排列，文件夹自动包含所有子目录）
TARGET_PATHS = [
__TARGET_PATHS__
]

# 扫描时自动忽略的无关缓存/版本控制目录
IGNORE_DIRS = {
    ".git", ".svn", ".hg", "__pycache__", ".venv", "venv",
    "node_modules", ".idea", ".vscode", ".vs"
}

# 明确跳过的二进制文件后缀
BINARY_EXTENSIONS = {
    ".exe", ".dll", ".so", ".dylib", ".bin", ".obj", ".o", ".a", ".lib",
    ".pyc", ".pyo", ".pyd", ".class", ".jar", ".war",
    ".zip", ".rar", ".7z", ".tar", ".gz", ".bz2", ".xz", ".iso",
    ".png", ".jpg", ".jpeg", ".gif", ".bmp", ".ico", ".webp", ".svg", ".psd",
    ".mp3", ".wav", ".flac", ".aac", ".ogg", ".mp4", ".avi", ".mkv", ".mov",
    ".pdf", ".doc", ".docx", ".xls", ".xlsx", ".ppt", ".pptx",
    ".db", ".sqlite", ".sqlite3", ".mdb", ".ttf", ".otf", ".woff", ".woff2"
}

# True = 自动纳入所有可读文本/代码文件；False = 仅限 ALLOWED_EXTENSIONS 白名单
INCLUDE_ALL_TEXT_FILES = __INCLUDE_ALL_TEXT__

# 允许纳入打包的代码与文本扩展名（当 INCLUDE_ALL_TEXT_FILES = False 时生效）
ALLOWED_EXTENSIONS = {
__ALLOWED_EXTENSIONS__
}

# 语言高亮标签映射
LANG_TAG_MAP = {
    ".ahk": "autohotkey",
    ".json": "json",
    ".py": "python",
    ".bat": "batch",
    ".cmd": "batch",
    ".vbs": "vbscript",
    ".ps1": "powershell",
    ".ini": "ini",
    ".txt": "text",
    ".md": "markdown",
    ".yaml": "yaml",
    ".yml": "yaml",
    ".xml": "xml",
    ".html": "html",
    ".css": "css",
    ".js": "javascript",
    ".ts": "typescript",
    ".tsx": "tsx",
    ".jsx": "jsx",
    ".c": "c",
    ".cpp": "cpp",
    ".h": "c",
    ".cs": "csharp",
    ".java": "java",
    ".go": "go",
    ".rs": "rust",
    ".sql": "sql",
    ".sh": "bash",
    ".toml": "toml",
    ".lua": "lua",
    ".php": "php",
    ".rb": "ruby"
}

# 文件类型中文描述
TYPE_DESC_MAP = {
    ".ahk": "AutoHotkey 脚本",
    ".json": "JSON 配置文件",
    ".py": "Python 脚本",
    ".bat": "Windows 批处理",
    ".cmd": "Windows 批处理",
    ".vbs": "VBScript 脚本",
    ".ps1": "PowerShell 脚本",
    ".ini": "配置文件",
    ".txt": "文本文件",
    ".md": "Markdown 文档",
    ".yaml": "YAML 配置",
    ".yml": "YAML 配置",
    ".xml": "XML 数据文件",
    ".html": "HTML 网页",
    ".css": "CSS 样式表",
    ".js": "JavaScript 脚本",
    ".ts": "TypeScript 脚本",
    ".c": "C 源码",
    ".cpp": "C++ 源码",
    ".h": "C/C++ 头文件",
    ".cs": "C# 源码",
    ".java": "Java 源码",
    ".go": "Go 源码",
    ".rs": "Rust 源码",
    ".sql": "SQL 脚本",
    ".sh": "Shell 脚本",
    ".toml": "TOML 配置",
    ".lua": "Lua 脚本"
}


# ==============================================================================
# 2. Windows 原生文件对象剪贴板引擎 (PowerShell STA .NET 驱动)
# ==============================================================================
def copy_file_to_clipboard(file_path: Path) -> bool:
    if not file_path.exists():
        return False

    abs_path = str(file_path.resolve()).replace("'", "''")

    ps_cmd = (
        "Add-Type -AssemblyName System.Windows.Forms; "
        "$files = New-Object System.Collections.Specialized.StringCollection; "
        f"$files.Add('{abs_path}'); "
        "[System.Windows.Forms.Clipboard]::SetFileDropList($files); "
        "if ([System.Windows.Forms.Clipboard]::ContainsFileDropList()) { exit 0 } else { exit 1 }"
    )

    try:
        creation_flags = 0x08000000 if sys.platform == "win32" else 0
        proc = subprocess.run(
            ["powershell", "-NoProfile", "-Sta", "-Command", ps_cmd],
            capture_output=True,
            text=True,
            encoding="utf-8",
            errors="replace",
            creationflags=creation_flags
        )
        return proc.returncode == 0
    except Exception as e:
        print(f"[!] 剪贴板调用异常: {e}")
        return False


# ==============================================================================
# 3. Windows 句柄强制释放与进程强杀引擎 (调用系统 Restart Manager API)
# ==============================================================================
def force_close_and_release(file_path: Path):
    if not file_path.exists():
        return

    try:
        with open(file_path, "a", encoding="utf-8"):
            pass
        return
    except PermissionError:
        print(f"[!] 检测到 {file_path.name} 正在被其他程序占用，正在执行强制关闭...")
    except Exception:
        pass

    try:
        rstrtmgr = ctypes.WinDLL("rstrtmgr")
    except Exception:
        subprocess.run(["taskkill", "/F", "/IM", "Typora.exe"], capture_output=True)
        return

    CCH_RM_SESSION_KEY = 32
    session_key = (wintypes.WCHAR * (CCH_RM_SESSION_KEY + 1))()
    session_handle = wintypes.DWORD()

    if rstrtmgr.RmStartSession(ctypes.byref(session_handle), 0, session_key) != 0:
        return

    try:
        file_paths = (wintypes.LPCWSTR * 1)(str(file_path.resolve()))
        if rstrtmgr.RmRegisterResources(session_handle, 1, file_paths, 0, None, 0, None) != 0:
            return

        n_proc_needed = wintypes.UINT(0)
        n_proc = wintypes.UINT(0)
        reboot_reasons = wintypes.DWORD()

        res = rstrtmgr.RmGetList(
            session_handle,
            ctypes.byref(n_proc_needed),
            ctypes.byref(n_proc),
            None,
            ctypes.byref(reboot_reasons)
        )

        if res == 234 or n_proc_needed.value > 0:
            class RM_UNIQUE_PROCESS(ctypes.Structure):
                _fields_ = [
                    ("dwProcessId", wintypes.DWORD),
                    ("ProcessStartTime", wintypes.FILETIME)
                ]

            class RM_PROCESS_INFO(ctypes.Structure):
                _fields_ = [
                    ("Process", RM_UNIQUE_PROCESS),
                    ("strAppName", wintypes.WCHAR * 256),
                    ("strServiceShortName", wintypes.WCHAR * 64),
                    ("ApplicationType", wintypes.DWORD),
                    ("AppStatus", wintypes.DWORD),
                    ("TSSessionId", wintypes.DWORD),
                    ("bRestartable", wintypes.BOOL)
                ]

            n_proc = wintypes.UINT(n_proc_needed.value)
            proc_info = (RM_PROCESS_INFO * n_proc.value)()

            if rstrtmgr.RmGetList(
                session_handle,
                ctypes.byref(n_proc_needed),
                ctypes.byref(n_proc),
                proc_info,
                ctypes.byref(reboot_reasons)
            ) == 0:
                for i in range(n_proc.value):
                    pid = proc_info[i].Process.dwProcessId
                    app_name = proc_info[i].strAppName
                    print(f"[*] 发现锁定进程: {app_name} (PID: {pid})，正在强制终止...")
                    subprocess.run(["taskkill", "/F", "/PID", str(pid)], capture_output=True)
    finally:
        rstrtmgr.RmEndSession(session_handle)

    try:
        if file_path.exists():
            file_path.unlink()
    except Exception:
        pass


# ==============================================================================
# 4. 递归文件收集与排序引擎
# ==============================================================================
def is_text_file(fpath: Path) -> bool:
    if fpath.suffix.lower() in BINARY_EXTENSIONS:
        return False
    try:
        with open(fpath, "rb") as f:
            chunk = f.read(4096)
        return b"\x00" not in chunk
    except Exception:
        return False


def is_allowed_file(fpath: Path, explicitly_selected: bool = False) -> bool:
    if fpath.resolve() == OUTPUT_FILE.resolve():
        return False
    if explicitly_selected:
        return is_text_file(fpath)
    if INCLUDE_ALL_TEXT_FILES:
        return is_text_file(fpath)
    return fpath.suffix.lower() in ALLOWED_EXTENSIONS


def collect_code_files(targets):
    file_list = []
    seen_paths = set()

    for target in targets:
        if not target.exists():
            print(f"[!] 警告：路径未找到，已跳过 -> {target}")
            continue

        if target.is_file():
            resolved = target.resolve()
            if is_allowed_file(target, explicitly_selected=True) and resolved not in seen_paths:
                file_list.append((target, target))
                seen_paths.add(resolved)
        elif target.is_dir():
            for root, dirs, files in os.walk(target):
                dirs[:] = sorted(d for d in dirs if d not in IGNORE_DIRS)
                for f in sorted(files):
                    fpath = Path(root) / f
                    resolved = fpath.resolve()
                    if is_allowed_file(fpath, explicitly_selected=False) and resolved not in seen_paths:
                        file_list.append((fpath, target))
                        seen_paths.add(resolved)

    return file_list


def format_relative_path(fpath: Path, target: Path) -> str:
    try:
        rel = fpath.relative_to(ROOT_DIR)
        if str(rel) != ".":
            return str(rel)
    except ValueError:
        pass
    if target.is_dir():
        return str(Path(target.name) / fpath.relative_to(target))
    return fpath.name


def read_text_smart(fpath: Path) -> str:
    raw = fpath.read_bytes()
    if raw.startswith((b"\xff\xfe", b"\xfe\xff")):
        text = raw.decode("utf-16", errors="replace")
    else:
        text = None
        for enc in ("utf-8-sig", "utf-8", "gbk"):
            try:
                text = raw.decode(enc)
                break
            except UnicodeDecodeError:
                continue
        if text is None:
            text = raw.decode("utf-8", errors="replace")
    # 统一将 Windows CRLF (\r\n) 与旧版 Mac CR (\r) 归一化为标准 LF (\n)，防止出现 \r\r\n 双重换行
    return text.replace("\r\n", "\n").replace("\r", "\n")


def make_code_fence(content: str) -> str:
    """动态计算反引号围栏长度：默认使用标准 3 个反引号，若源码内含反引号则自动递增避免提前闭合"""
    max_ticks = 2
    cur_ticks = 0
    for ch in content:
        if ch == "`":
            cur_ticks += 1
            if cur_ticks > max_ticks:
                max_ticks = cur_ticks
        else:
            cur_ticks = 0
    return "`" * (max_ticks + 1)


# ==============================================================================
# 5. Markdown 打包写入主流程
# ==============================================================================
def main() -> bool:
    print("=" * 65)
    print(f"        {PROJECT_TITLE} -> {OUTPUT_FILE.name}")
    print("=" * 65)
    print(f"[*] 项目根目录: {ROOT_DIR}")
    print(f"[*] 目标保存至: {OUTPUT_FILE}")

    force_close_and_release(OUTPUT_FILE)

    files = collect_code_files(TARGET_PATHS)
    if not files:
        print("[x] 错误：未检索到任何符合条件的代码文件！")
        print("    -> 请检查目标文件夹是否为空，或扩展名过滤规则是否过严。")
        return False

    print(f"[*] 共检索到 {len(files)} 个代码文件，正在读取内容与元数据...")

    records = []
    total_lines = 0
    total_size_bytes = 0

    for idx, (fpath, target) in enumerate(files, 1):
        rel_path = format_relative_path(fpath, target)
        ext = fpath.suffix.lower()
        size_kb = round(fpath.stat().st_size / 1024, 2)
        total_size_bytes += fpath.stat().st_size

        content = read_text_smart(fpath)
        line_count = len(content.splitlines())
        total_lines += line_count

        records.append({
            "idx": idx,
            "path": fpath,
            "rel": rel_path,
            "name": fpath.name,
            "ext": ext if ext else "(无后缀)",
            "type_desc": TYPE_DESC_MAP.get(ext, "其他文本代码"),
            "lang": LANG_TAG_MAP.get(ext, "text"),
            "size_kb": size_kb,
            "lines": line_count,
            "content": content.rstrip("\n")
        })

    now_str = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    total_size_kb = round(total_size_bytes / 1024, 2)

    md_lines = [
        f"# {PROJECT_TITLE} (完整模块化代码归档)",
        "",
        f"> **生成时间**：{now_str}  ",
        f"> **根目录位置**：`{ROOT_DIR}`  ",
        f"> **归档文件清单**：共 **{len(records)}** 个模块与脚本 | 总行数：**{total_lines}** 行 | 总大小：**{total_size_kb} KB**  ",
        "",
        "---",
        "",
        "## 📑 模块与文件索引 (Table of Contents)",
        "",
        "| 序号 | 文件名 | 相对路径 | 文件类型 | 大小 (KB) | 代码行数 |",
        "| :---: | :--- | :--- | :---: | :---: | :---: |"
    ]

    for r in records:
        md_lines.append(
            f"| {r['idx']:02d} | `{r['name']}` | `{r['rel']}` | {r['type_desc']} | {r['size_kb']} | {r['lines']} |"
        )

    md_lines.extend([
        "",
        "---",
        "",
        "## 💻 代码正文详情",
        ""
    ])

    for r in records:
        print(f"[{r['idx']:02d}/{len(records):02d}] 正在打包: {r['rel']}")
        fence = make_code_fence(r["content"])
        md_lines.extend([
            f"### {r['idx']:02d}. `{r['rel']}`",
            "",
            f"* **文件名**：`{r['name']}`",
            f"* **相对路径**：`{r['rel']}`",
            f"* **绝对路径**：`{r['path']}`",
            f"* **文件类型**：{r['type_desc']} (`{r['ext']}`)",
            f"* **代码行数**：{r['lines']} 行",
            "",
            f"{fence}{r['lang']}",
            r["content"],
            fence,
            "",
            "---",
            ""
        ])

    OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)
    # 显式指定 newline="\n"，防止 Windows 文本模式二次插入 \r 导致双重换行
    with open(OUTPUT_FILE, "w", encoding="utf-8", newline="\n") as out_f:
        out_f.write("\n".join(md_lines))
    print("=" * 65)
    print(f"[√] 成功打包完成！目标文件已保存至桌面：\n    -> {OUTPUT_FILE}")

    if copy_file_to_clipboard(OUTPUT_FILE):
        print(f"[√] 剪贴板注入成功：已将 {OUTPUT_FILE.name} 作为【文件实体】存入剪贴板！")
        print("    -> 现在可直接在任意文件夹、微信、QQ、浏览器或邮件中按 Ctrl + V 粘贴该文件。")
        print("=" * 65)
        return True
    else:
        print("[x] 警告：未能将文件放入剪贴板，请检查是否有后台剪贴板监听程序锁定了通道。")
        print("=" * 65)
        return False


if __name__ == "__main__":
    ok = False
    try:
        ok = main()
    except Exception as exc:
        print(f"\n[x] 运行发生异常: {exc}")
        ok = False

    if "--no-pause" not in sys.argv:
        if ok:
            print("窗口将在 3 秒后自动关闭...")
            time.sleep(3)
        else:
            input("按回车键退出...")
'''


def compute_common_root(target_paths: list[str]) -> str:
    if not target_paths:
        return str(get_windows_desktop())
    try:
        common = Path(os.path.commonpath(target_paths))
        if common.is_file():
            return str(common.parent)
        if len(target_paths) == 1 and common == Path(target_paths[0]):
            return str(common.parent)
        return str(common)
    except ValueError:
        return str(Path(target_paths[0]).parent)


def build_standalone_script_code(
    project_title: str,
    md_filename: str,
    target_paths: list[str],
    allowed_exts: list[str],
    include_all_text: bool
) -> str:
    root_dir = compute_common_root(target_paths)
    targets_block = ",\n".join(f"    Path({json.dumps(p, ensure_ascii=False)})" for p in target_paths)
    unique_exts = sorted(set(allowed_exts))
    exts_block = ",\n".join(f"    {json.dumps(e, ensure_ascii=False)}" for e in unique_exts)

    code = STANDALONE_SCRIPT_TEMPLATE
    code = code.replace("__PROJECT_TITLE__", json.dumps(project_title, ensure_ascii=False))
    code = code.replace("__OUTPUT_FILENAME__", json.dumps(md_filename, ensure_ascii=False))
    code = code.replace("__ROOT_DIR__", json.dumps(root_dir, ensure_ascii=False))
    code = code.replace("__TARGET_PATHS__", targets_block)
    code = code.replace("__ALLOWED_EXTENSIONS__", exts_block)
    code = code.replace("__INCLUDE_ALL_TEXT__", repr(include_all_text))
    return code


# ==============================================================================
# 5. 微缩目标类型徽章 & 单行条目组件
# ==============================================================================
class TargetBadgeWidget(QWidget):
    def __init__(self, kind: str, is_dark: bool = True, parent=None):
        super().__init__(parent)
        self.kind = kind
        self.is_dark = is_dark
        self.setFixedSize(34, 22)
        self.setToolTip("文件夹（自动递归包含所有子目录）" if kind == "DIR" else "单独指定打包的文件")

    def set_dark(self, is_dark: bool):
        self.is_dark = is_dark
        self.update()

    def paintEvent(self, event):
        painter = QPainter(self)
        painter.setRenderHint(RENDER_AA)
        painter.setPen(PEN_NONE)

        if self.kind == "DIR":
            bg = QColor(251, 146, 60, 42) if self.is_dark else QColor(194, 65, 12, 28)
            fg = QColor(PALETTE_ORANGE_LIGHT if self.is_dark else PALETTE_ORANGE)
            label = "DIR"
        else:
            bg = QColor(251, 113, 133, 42) if self.is_dark else QColor(225, 29, 72, 26)
            fg = QColor(PALETTE_ROSE_LIGHT if self.is_dark else PALETTE_ROSE)
            label = "FILE"

        painter.setBrush(QBrush(bg))
        painter.drawRoundedRect(QRectF(1, 2, 32, 18), 5.0, 5.0)

        painter.setPen(QPen(fg))
        painter.setFont(make_ui_font(7.2, bold=True))
        painter.drawText(QRectF(1, 2, 32, 18), ALIGN_CENTER, label)
        painter.end()


class TargetRowWidget(QWidget):
    move_up_clicked = Signal(int)
    move_down_clicked = Signal(int)
    remove_clicked = Signal(int)

    def __init__(self, row_idx: int, kind: str, path_str: str, transparency: int = DEFAULT_TRANSPARENCY, parent=None):
        super().__init__(parent)
        self.row_idx = row_idx
        self.kind = kind
        self.path_str = path_str
        self.is_selected = False
        self.transparency = clamp_transparency(transparency)

        self.setObjectName("targetRow")
        self.setFixedHeight(40)
        self.setAttribute(WA_STYLED_BG, True)

        layout = QHBoxLayout(self)
        layout.setContentsMargins(6, 3, 4, 3)
        layout.setSpacing(6)

        self.index_lbl = QLabel(f"{row_idx + 1:02d}", self)
        self.index_lbl.setFixedWidth(22)
        self.index_lbl.setFont(make_ui_font(8.5, bold=True))
        self.index_lbl.setAlignment(ALIGN_CENTER)
        layout.addWidget(self.index_lbl)

        is_dark = (self.transparency > 0)
        self.badge = TargetBadgeWidget(kind, is_dark=is_dark, parent=self)
        layout.addWidget(self.badge)

        text_box = QVBoxLayout()
        text_box.setContentsMargins(0, 0, 0, 0)
        text_box.setSpacing(1)

        p = Path(path_str)
        name_text = p.name if p.name else path_str
        if kind == "DIR":
            name_text = f"{name_text}/"

        self.name_lbl = QLabel(name_text, self)
        self.name_lbl.setFont(make_ui_font(8.5, bold=True))
        self.name_lbl.setToolTip(path_str)

        sub_prefix = "递归目录 · " if kind == "DIR" else "独立文件 · "
        self.path_lbl = QLabel(f"{sub_prefix}{path_str}", self)
        self.path_lbl.setFont(make_ui_font(7.5, bold=False))
        self.path_lbl.setToolTip(path_str)

        text_box.addWidget(self.name_lbl)
        text_box.addWidget(self.path_lbl)
        layout.addLayout(text_box, 1)

        self.up_btn = QPushButton("↑", self)
        self.up_btn.setFixedSize(26, 26)
        self.up_btn.setCursor(CURSOR_POINTER)
        self.up_btn.setToolTip("上移优先级")
        self.up_btn.setFont(make_ui_font(9.5, bold=True))
        self.up_btn.clicked.connect(lambda: self.move_up_clicked.emit(self.row_idx))
        layout.addWidget(self.up_btn)

        self.down_btn = QPushButton("↓", self)
        self.down_btn.setFixedSize(26, 26)
        self.down_btn.setCursor(CURSOR_POINTER)
        self.down_btn.setToolTip("下移优先级")
        self.down_btn.setFont(make_ui_font(9.5, bold=True))
        self.down_btn.clicked.connect(lambda: self.move_down_clicked.emit(self.row_idx))
        layout.addWidget(self.down_btn)

        self.del_btn = QPushButton("×", self)
        self.del_btn.setFixedSize(28, 28)
        self.del_btn.setCursor(CURSOR_POINTER)
        self.del_btn.setToolTip("移除此项")
        self.del_btn.setFont(make_ui_font(13, bold=True))
        self.del_btn.clicked.connect(lambda: self.remove_clicked.emit(self.row_idx))
        layout.addWidget(self.del_btn)

        self.update_style(False, self.transparency)

    def update_style(self, selected: bool, transparency: int = None):
        self.is_selected = selected
        if transparency is not None:
            self.transparency = clamp_transparency(transparency)

        is_dark = (self.transparency > 0)
        self.badge.set_dark(is_dark)

        if not is_dark:
            if selected:
                bg = "rgba(225, 29, 72, 22)"
                hover_bg = "rgba(225, 29, 72, 34)"
                idx_col = PALETTE_ROSE
                name_col = PALETTE_ROSE_DEEP
                path_col = PALETTE_ROSE
            elif self.kind == "DIR":
                bg = "transparent"
                hover_bg = "rgba(194, 65, 12, 18)"
                idx_col = PALETTE_ORANGE
                name_col = PALETTE_BLACK
                path_col = PALETTE_BLACK_SUB
            else:
                bg = "transparent"
                hover_bg = "rgba(24, 24, 27, 14)"
                idx_col = PALETTE_BLACK_SUB
                name_col = PALETTE_BLACK
                path_col = PALETTE_BLACK_SUB

            btn_base = PALETTE_BLACK_SUB
            move_hv_bg = "rgba(194, 65, 12, 26)"
            move_hv_col = PALETTE_ORANGE
            del_hv_bg = "rgba(225, 29, 72, 26)"
            del_hv_col = PALETTE_ROSE
        else:
            if selected:
                bg = "rgba(244, 63, 94, 38)"
                hover_bg = "rgba(244, 63, 94, 54)"
                idx_col = PALETTE_ROSE_LIGHT
                name_col = "#FFE4E6"
                path_col = PALETTE_ROSE_LIGHT
            elif self.kind == "DIR":
                bg = "transparent"
                hover_bg = "rgba(251, 146, 60, 24)"
                idx_col = PALETTE_ORANGE_LIGHT
                name_col = "#F4F4F5"
                path_col = "#A1A1AA"
            else:
                bg = "transparent"
                hover_bg = "rgba(255, 255, 255, 20)"
                idx_col = "#A1A1AA"
                name_col = "#F4F4F5"
                path_col = "#A1A1AA"

            btn_base = "#A1A1AA"
            move_hv_bg = "rgba(251, 146, 60, 34)"
            move_hv_col = PALETTE_ORANGE_LIGHT
            del_hv_bg = "rgba(244, 63, 94, 36)"
            del_hv_col = PALETTE_ROSE_LIGHT

        self.setStyleSheet(f"""
            QWidget#targetRow {{
                background-color: {bg};
                border: none;
                border-radius: 7px;
            }}
            QWidget#targetRow:hover {{
                background-color: {hover_bg};
                border: none;
            }}
        """)
        self.index_lbl.setStyleSheet(f"{FONT_STYLE_BASE} color: {idx_col}; background: transparent; border: none;")
        self.name_lbl.setStyleSheet(f"{FONT_STYLE_BASE} color: {name_col}; background: transparent; border: none;")
        self.path_lbl.setStyleSheet(f"{FONT_STYLE_BASE} color: {path_col}; background: transparent; border: none;")

        move_style = f"""
            QPushButton {{
                {FONT_STYLE_BASE}
                background-color: transparent;
                color: {btn_base};
                border: none;
                border-radius: 6px;
            }}
            QPushButton:hover {{
                background-color: {move_hv_bg};
                color: {move_hv_col};
            }}
        """
        self.up_btn.setStyleSheet(move_style)
        self.down_btn.setStyleSheet(move_style)

        self.del_btn.setStyleSheet(f"""
            QPushButton {{
                {FONT_STYLE_BASE}
                background-color: transparent;
                color: {btn_base};
                border: none;
                border-radius: 6px;
            }}
            QPushButton:hover {{
                background-color: {del_hv_bg};
                color: {del_hv_col};
            }}
        """)


# ==============================================================================
# 6. 统一文件 & 文件夹同时勾选对话框 (一步同时勾选文件和文件夹，无需分步)
# ==============================================================================
class UnifiedFileFolderPickerDialog(QDialog):
    """
    单一入口资源树选择器：
    - 文件夹与文件同屏展示，全部自带复选框，可一次性混合勾选多个文件夹和多个文件
    - 懒加载展开目录，自动三态联动（勾选父文件夹自动全选子项；取消某子项自动转为半选）
    """
    def __init__(self, parent=None, transparency: int = DEFAULT_TRANSPARENCY):
        super().__init__(parent)
        self.setWindowFlags(FLAG_DIALOG)
        self.setAttribute(WA_TRANSLUCENT)
        self.resize(700, 560)
        self.selected_paths: list[str] = []
        self._updating_checks = False
        self.icon_provider = QFileIconProvider()

        self.is_dark = (clamp_transparency(transparency) > 0)
        outer = QVBoxLayout(self)
        outer.setContentsMargins(10, 10, 10, 10)

        card = QWidget(self)
        card.setObjectName("pickerCard")
        shadow = QGraphicsDropShadowEffect(self)
        shadow.setBlurRadius(26)
        shadow.setOffset(0, 6)
        shadow.setColor(QColor(0, 0, 0, 110))
        card.setGraphicsEffect(shadow)

        bg_card = "#181A1F" if self.is_dark else "#FFFFFF"
        bd_card = "1px solid rgba(255, 255, 255, 36)" if self.is_dark else "1px solid #E4E4E7"
        fg_main = "#F4F4F5" if self.is_dark else PALETTE_BLACK
        fg_sub = "#A1A1AA" if self.is_dark else PALETTE_BLACK_SUB
        bg_ctrl = "rgba(255, 255, 255, 16)" if self.is_dark else "#F4F4F5"
        bg_ctrl_hv = "rgba(255, 255, 255, 28)" if self.is_dark else "#E4E4E7"
        rose = PALETTE_ROSE_LIGHT if self.is_dark else PALETTE_ROSE
        orange = PALETTE_ORANGE_LIGHT if self.is_dark else PALETTE_ORANGE
        scroll_col = "rgba(255, 255, 255, 58)" if self.is_dark else "rgba(24, 24, 27, 70)"

        card.setStyleSheet(f"""
            QWidget#pickerCard {{
                {FONT_STYLE_BASE}
                background-color: {bg_card};
                border: {bd_card};
                border-radius: 12px;
            }}
        """)

        vbox = QVBoxLayout(card)
        vbox.setContentsMargins(14, 12, 14, 12)
        vbox.setSpacing(8)

        # 快捷位置导航条 + 关闭按钮
        nav_bar = QHBoxLayout()
        nav_bar.setSpacing(6)

        quick_btn_style = f"""
            QPushButton {{
                {FONT_STYLE_BASE}
                background-color: {bg_ctrl};
                color: {fg_main};
                border: none;
                border-radius: 6px;
                padding: 4px 10px;
            }}
            QPushButton:hover {{
                background-color: {bg_ctrl_hv};
                color: {rose};
            }}
        """

        btn_root_all = QPushButton("全部位置", card)
        btn_root_all.setCursor(CURSOR_POINTER)
        btn_root_all.setFont(make_ui_font(8, bold=True))
        btn_root_all.setStyleSheet(quick_btn_style)
        btn_root_all.clicked.connect(self.load_default_roots)

        btn_desktop = QPushButton("桌面", card)
        btn_desktop.setCursor(CURSOR_POINTER)
        btn_desktop.setFont(make_ui_font(8, bold=True))
        btn_desktop.setStyleSheet(quick_btn_style)
        btn_desktop.clicked.connect(lambda: self.navigate_to_directory(get_windows_desktop()))

        btn_home = QPushButton("用户目录", card)
        btn_home.setCursor(CURSOR_POINTER)
        btn_home.setFont(make_ui_font(8, bold=True))
        btn_home.setStyleSheet(quick_btn_style)
        btn_home.clicked.connect(lambda: self.navigate_to_directory(Path.home()))

        close_x = QPushButton("×", card)
        close_x.setFixedSize(26, 24)
        close_x.setCursor(CURSOR_POINTER)
        close_x.setFont(make_ui_font(12, bold=True))
        close_x.setStyleSheet(f"""
            QPushButton {{
                {FONT_STYLE_BASE}
                background: transparent;
                color: {fg_sub};
                border: none;
                border-radius: 6px;
            }}
            QPushButton:hover {{
                background-color: rgba(244, 63, 94, 42);
                color: {rose};
            }}
        """)
        close_x.clicked.connect(self.reject)

        nav_bar.addWidget(btn_root_all)
        nav_bar.addWidget(btn_desktop)
        nav_bar.addWidget(btn_home)
        for drv in get_system_drives():
            b_drv = QPushButton(str(drv).rstrip("\\"), card)
            b_drv.setCursor(CURSOR_POINTER)
            b_drv.setFont(make_ui_font(8, bold=True))
            b_drv.setStyleSheet(quick_btn_style)
            b_drv.clicked.connect(lambda checked=False, p=drv: self.navigate_to_directory(p))
            nav_bar.addWidget(b_drv)
        nav_bar.addStretch(1)
        nav_bar.addWidget(close_x)
        vbox.addLayout(nav_bar)

        # 路径直达框 + 关键词过滤框
        search_bar = QHBoxLayout()
        search_bar.setSpacing(6)

        input_css = f"""
            QLineEdit {{
                {FONT_STYLE_BASE}
                background-color: {bg_ctrl};
                color: {fg_main};
                border: none;
                outline: none;
                border-radius: 6px;
                padding: 5px 9px;
            }}
            QLineEdit:focus {{
                background-color: {bg_ctrl_hv};
            }}
        """

        self.path_input = QLineEdit(card)
        self.path_input.setFont(make_ui_font(8.5, bold=False))
        self.path_input.setPlaceholderText("输入或粘贴任意文件夹路径后按 Enter 直达...")
        self.path_input.setStyleSheet(input_css)
        self.path_input.returnPressed.connect(self._on_path_entered)

        self.filter_input = QLineEdit(card)
        self.filter_input.setFixedWidth(190)
        self.filter_input.setFont(make_ui_font(8.5, bold=False))
        self.filter_input.setPlaceholderText("过滤名称...")
        self.filter_input.setClearButtonEnabled(True)
        self.filter_input.setStyleSheet(input_css)
        self.filter_input.textChanged.connect(self._apply_filter)

        search_bar.addWidget(self.path_input, 1)
        search_bar.addWidget(self.filter_input)
        vbox.addLayout(search_bar)

        # 树形文件+文件夹混合多选列表
        self.tree = QTreeWidget(card)
        self.tree.setHeaderLabels(["勾选文件夹或文件（文件夹自动包含所有子目录）", "类型 / 大小"])
        self.tree.header().setStretchLastSection(False)
        self.tree.header().setSectionResizeMode(0, HEADER_STRETCH)
        self.tree.header().setSectionResizeMode(1, HEADER_RESIZE_CONTENTS)
        self.tree.setFont(make_ui_font(8.8, bold=False))
        self.tree.setIconSize(QSize(18, 18))
        self.tree.setUniformRowHeights(True)
        self.tree.setAnimated(False)
        self.tree.setIndentation(20)
        self.tree.itemExpanded.connect(self._on_item_expanded)
        self.tree.itemChanged.connect(self._on_item_changed)

        sel_bg = "rgba(244, 63, 94, 38)" if self.is_dark else "rgba(225, 29, 72, 22)"
        sel_fg = "#FFE4E6" if self.is_dark else PALETTE_ROSE_DEEP
        hdr_bg = "rgba(255, 255, 255, 10)" if self.is_dark else "#EFEFF1"

        self.tree.setStyleSheet(f"""
            QTreeWidget {{
                {FONT_STYLE_BASE}
                background-color: {bg_ctrl};
                color: {fg_main};
                border: none;
                outline: none;
                border-radius: 8px;
                padding: 4px;
            }}
            QTreeWidget::item {{
                height: 26px;
                border-radius: 5px;
                padding: 1px 4px;
            }}
            QTreeWidget::item:hover {{
                background-color: {bg_ctrl_hv};
            }}
            QTreeWidget::item:selected {{
                background-color: {sel_bg};
                color: {sel_fg};
            }}
            QHeaderView::section {{
                {FONT_STYLE_BASE}
                background-color: {hdr_bg};
                color: {fg_sub};
                border: none;
                padding: 4px 8px;
                font-size: 8pt;
            }}
            QScrollBar:vertical {{
                width: 6px;
                background: transparent;
            }}
            QScrollBar::handle:vertical {{
                background: {scroll_col};
                border-radius: 3px;
                min-height: 24px;
            }}
            QScrollBar::add-line:vertical, QScrollBar::sub-line:vertical {{
                height: 0px;
            }}
        """)
        vbox.addWidget(self.tree, 1)

        # 底部状态统计 + 确认添加按钮
        bottom_bar = QHBoxLayout()
        bottom_bar.setSpacing(8)

        self.summary_lbl = QLabel("已勾选 0 个文件夹、0 个文件", card)
        self.summary_lbl.setFont(make_ui_font(8.3, bold=True))
        self.summary_lbl.setStyleSheet(f"{FONT_STYLE_BASE} color: {orange}; background: transparent;")

        btn_cancel = QPushButton("取消", card)
        btn_cancel.setCursor(CURSOR_POINTER)
        btn_cancel.setFont(make_ui_font(8.5, bold=True))
        btn_cancel.setStyleSheet(quick_btn_style)
        btn_cancel.clicked.connect(self.reject)

        btn_confirm = QPushButton("✔ 确认添加已勾选项", card)
        btn_confirm.setCursor(CURSOR_POINTER)
        btn_confirm.setFont(make_ui_font(8.5, bold=True))
        btn_confirm.setStyleSheet(f"""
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
        btn_confirm.clicked.connect(self._on_confirm)

        bottom_bar.addWidget(self.summary_lbl, 1)
        bottom_bar.addWidget(btn_cancel)
        bottom_bar.addWidget(btn_confirm)
        vbox.addLayout(bottom_bar)
        outer.addWidget(card)

        self.load_default_roots()

    def _format_size(self, size_bytes: int) -> str:
        if size_bytes < 1024:
            return f"{size_bytes} B"
        if size_bytes < 1024 * 1024:
            return f"{size_bytes / 1024:.1f} KB"
        return f"{size_bytes / (1024 * 1024):.1f} MB"

    def _create_fs_item(self, path_obj: Path, display_name: str = None, checked: bool = False) -> QTreeWidgetItem:
        is_dir = path_obj.is_dir()
        label = display_name if display_name else (path_obj.name or str(path_obj))
        if is_dir and not label.endswith(("/", "\\")):
            label = f"{label}/"

        type_str = "文件夹" if is_dir else ""
        if not is_dir:
            try:
                type_str = self._format_size(path_obj.stat().st_size)
            except Exception:
                type_str = "文件"

        item = QTreeWidgetItem([label, type_str])
        item.setFlags(ITEM_FLAG_ENABLED | ITEM_FLAG_SELECTABLE | ITEM_FLAG_CHECKABLE)
        item.setCheckState(0, CHECK_CHECKED if checked else CHECK_UNCHECKED)
        item.setTextAlignment(1, ALIGN_RIGHT)
        item.setToolTip(0, str(path_obj))
        item.setIcon(0, self.icon_provider.icon(QFileInfo(str(path_obj))))

        if is_dir:
            item.setForeground(0, QColor(PALETTE_ORANGE_LIGHT if self.is_dark else PALETTE_ORANGE))
            item.setForeground(1, QColor(PALETTE_ORANGE_LIGHT if self.is_dark else PALETTE_ORANGE))
            item.setData(0, ROLE_USER, {"path": str(path_obj), "is_dir": True, "loaded": False})
            # 添加占位子节点以显示展开箭头
            dummy = QTreeWidgetItem(["加载中...", ""])
            dummy.setData(0, ROLE_USER, None)
            item.addChild(dummy)
        else:
            item.setData(0, ROLE_USER, {"path": str(path_obj), "is_dir": False, "loaded": True})

        return item

    def load_default_roots(self):
        self._updating_checks = True
        self.tree.clear()
        self.path_input.clear()

        desktop = get_windows_desktop()
        desktop_item = self._create_fs_item(desktop, display_name=f"桌面 ({desktop.name})")
        self.tree.addTopLevelItem(desktop_item)

        home = Path.home()
        if home.resolve() != desktop.resolve():
            home_item = self._create_fs_item(home, display_name=f"用户目录 ({home.name})")
            self.tree.addTopLevelItem(home_item)

        for drv in get_system_drives():
            drv_item = self._create_fs_item(drv, display_name=f"本地磁盘 ({str(drv).rstrip(chr(92))})")
            self.tree.addTopLevelItem(drv_item)

        self._updating_checks = False
        desktop_item.setExpanded(True)
        self._update_summary()

    def navigate_to_directory(self, target_dir: Path):
        if not target_dir.exists() or not target_dir.is_dir():
            return
        self._updating_checks = True
        self.tree.clear()
        self.path_input.setText(str(target_dir.resolve()))

        # 允许直接勾选当前所在根目录本身
        root_item = self._create_fs_item(target_dir, display_name=f"[当前目录] {target_dir.name or str(target_dir)}")
        self.tree.addTopLevelItem(root_item)
        self._updating_checks = False

        root_item.setExpanded(True)
        self._update_summary()

    def _on_path_entered(self):
        raw = self.path_input.text().strip().strip('"').strip("'")
        if not raw:
            return
        p = Path(raw)
        if p.is_file():
            p = p.parent
        if p.exists() and p.is_dir():
            self.navigate_to_directory(p)

    def _on_item_expanded(self, item: QTreeWidgetItem):
        meta = item.data(0, ROLE_USER)
        if not meta or not meta.get("is_dir") or meta.get("loaded"):
            return

        self._updating_checks = True
        try:
            item.takeChildren()
            dir_path = Path(meta["path"])
            inherit_checked = (item.checkState(0) == CHECK_CHECKED)

            dirs = []
            files = []
            try:
                with os.scandir(dir_path) as it:
                    for entry in it:
                        name = entry.name
                        if name in ("$RECYCLE.BIN", "System Volume Information"):
                            continue
                        p = Path(entry.path)
                        try:
                            if entry.is_dir(follow_symlinks=False):
                                dirs.append(p)
                            elif entry.is_file(follow_symlinks=False):
                                files.append(p)
                        except OSError:
                            continue
            except PermissionError:
                pass

            dirs.sort(key=lambda x: x.name.lower())
            files.sort(key=lambda x: x.name.lower())

            for d in dirs:
                item.addChild(self._create_fs_item(d, checked=inherit_checked))
            for f in files:
                item.addChild(self._create_fs_item(f, checked=inherit_checked))

            meta["loaded"] = True
            item.setData(0, ROLE_USER, meta)
        finally:
            self._updating_checks = False

        if self.filter_input.text().strip():
            self._apply_filter(self.filter_input.text())

    def _set_descendants_state(self, item: QTreeWidgetItem, state):
        for i in range(item.childCount()):
            child = item.child(i)
            if child.data(0, ROLE_USER) is None:
                continue
            child.setCheckState(0, state)
            self._set_descendants_state(child, state)

    def _update_ancestors_state(self, item: QTreeWidgetItem):
        parent = item.parent()
        while parent is not None:
            valid_children = [
                parent.child(i) for i in range(parent.childCount())
                if parent.child(i).data(0, ROLE_USER) is not None
            ]
            if valid_children:
                checked_cnt = sum(1 for c in valid_children if c.checkState(0) == CHECK_CHECKED)
                unchecked_cnt = sum(1 for c in valid_children if c.checkState(0) == CHECK_UNCHECKED)
                if checked_cnt == len(valid_children):
                    parent.setCheckState(0, CHECK_CHECKED)
                elif unchecked_cnt == len(valid_children):
                    parent.setCheckState(0, CHECK_UNCHECKED)
                else:
                    parent.setCheckState(0, CHECK_PARTIAL)
            parent = parent.parent()

    def _on_item_changed(self, item: QTreeWidgetItem, column: int):
        if self._updating_checks or column != 0:
            return
        meta = item.data(0, ROLE_USER)
        if not meta:
            return

        self._updating_checks = True
        try:
            state = item.checkState(0)
            if meta.get("is_dir") and state in (CHECK_CHECKED, CHECK_UNCHECKED):
                self._set_descendants_state(item, state)
            self._update_ancestors_state(item)
        finally:
            self._updating_checks = False

        self._update_summary()

    def _collect_checked_entries(self) -> list[tuple[bool, str]]:
        """遍历整棵树收集最顶层已勾选节点：若整个目录全选则直接收该目录，若半选则深入收集子项"""
        collected: list[tuple[bool, str]] = []

        def walk(node: QTreeWidgetItem):
            meta = node.data(0, ROLE_USER)
            if not meta:
                return
            state = node.checkState(0)
            if state == CHECK_CHECKED:
                collected.append((bool(meta["is_dir"]), meta["path"]))
            elif state == CHECK_PARTIAL:
                for idx in range(node.childCount()):
                    walk(node.child(idx))

        for top_idx in range(self.tree.topLevelItemCount()):
            walk(self.tree.topLevelItem(top_idx))
        return collected

    def _update_summary(self):
        entries = self._collect_checked_entries()
        dir_cnt = sum(1 for is_d, _ in entries if is_d)
        file_cnt = len(entries) - dir_cnt
        self.summary_lbl.setText(f"已勾选 {dir_cnt} 个文件夹、{file_cnt} 个文件")

    def _apply_filter(self, text: str):
        kw = text.strip().lower()

        def filter_node(node: QTreeWidgetItem) -> bool:
            meta = node.data(0, ROLE_USER)
            if not meta:
                return True
            matched_self = (not kw) or (kw in node.text(0).lower())
            matched_child = False
            for i in range(node.childCount()):
                child = node.child(i)
                if child.data(0, ROLE_USER) is None:
                    continue
                if filter_node(child):
                    matched_child = True
            visible = matched_self or matched_child
            node.setHidden(not visible)
            return visible

        for idx in range(self.tree.topLevelItemCount()):
            filter_node(self.tree.topLevelItem(idx))

    def _on_confirm(self):
        self.selected_paths = [p for _, p in self._collect_checked_entries()]
        self.accept()


# ==============================================================================
# 7. 同风格无边框批量粘贴路径对话框
# ==============================================================================
class PastePathsDialog(QDialog):
    def __init__(self, parent=None, transparency: int = DEFAULT_TRANSPARENCY):
        super().__init__(parent)
        self.setWindowFlags(FLAG_DIALOG)
        self.setAttribute(WA_TRANSLUCENT)
        self.resize(580, 340)
        self.result_lines: list[str] = []

        is_dark = (clamp_transparency(transparency) > 0)
        outer = QVBoxLayout(self)
        outer.setContentsMargins(10, 10, 10, 10)

        card = QWidget(self)
        card.setObjectName("pasteCard")
        shadow = QGraphicsDropShadowEffect(self)
        shadow.setBlurRadius(24)
        shadow.setOffset(0, 6)
        shadow.setColor(QColor(0, 0, 0, 90))
        card.setGraphicsEffect(shadow)

        bg_card = "#181A1F" if is_dark else "#FFFFFF"
        bd_card = "1px solid rgba(255, 255, 255, 36)" if is_dark else "1px solid #E4E4E7"
        fg_main = "#F4F4F5" if is_dark else PALETTE_BLACK
        fg_sub = "#A1A1AA" if is_dark else PALETTE_BLACK_SUB
        bg_edit = "rgba(255, 255, 255, 16)" if is_dark else "#F4F4F5"
        rose = PALETTE_ROSE_LIGHT if is_dark else PALETTE_ROSE

        card.setStyleSheet(f"""
            QWidget#pasteCard {{
                {FONT_STYLE_BASE}
                background-color: {bg_card};
                border: {bd_card};
                border-radius: 12px;
            }}
        """)

        vbox = QVBoxLayout(card)
        vbox.setContentsMargins(14, 12, 14, 12)
        vbox.setSpacing(8)

        hint_lbl = QLabel("每行粘贴一个文件或文件夹路径（自动识别类型并去除双引号）：", card)
        hint_lbl.setFont(make_ui_font(8.3, bold=False))
        hint_lbl.setStyleSheet(f"{FONT_STYLE_BASE} color: {fg_sub}; background: transparent;")
        vbox.addWidget(hint_lbl)

        self.editor = QPlainTextEdit(card)
        self.editor.setFont(make_ui_font(9, bold=False))
        self.editor.setPlaceholderText(
            '例如：\n"C:\\Users\\raymond\\Desktop\\Hotkey-R\\Z-Modules"\n'
            '"C:\\Users\\raymond\\Desktop\\Hotkey-R\\main.ahk"'
        )
        self.editor.setStyleSheet(f"""
            QPlainTextEdit {{
                {FONT_STYLE_BASE}
                background-color: {bg_edit};
                color: {fg_main};
                border: none;
                border-radius: 8px;
                padding: 8px;
            }}
        """)
        vbox.addWidget(self.editor, 1)

        btn_row = QHBoxLayout()
        btn_row.setSpacing(8)
        btn_row.addStretch(1)

        btn_cancel = QPushButton("取消", card)
        btn_cancel.setCursor(CURSOR_POINTER)
        btn_cancel.setFont(make_ui_font(8.5, bold=True))
        btn_cancel.setStyleSheet(f"""
            QPushButton {{
                {FONT_STYLE_BASE}
                background-color: {bg_edit};
                color: {fg_main};
                border: none;
                border-radius: 6px;
                padding: 6px 14px;
            }}
            QPushButton:hover {{
                color: {rose};
            }}
        """)
        btn_cancel.clicked.connect(self.reject)

        btn_ok = QPushButton("确认导入", card)
        btn_ok.setCursor(CURSOR_POINTER)
        btn_ok.setFont(make_ui_font(8.5, bold=True))
        btn_ok.setStyleSheet(f"""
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
        btn_ok.clicked.connect(self._on_confirm)

        btn_row.addWidget(btn_cancel)
        btn_row.addWidget(btn_ok)
        vbox.addLayout(btn_row)
        outer.addWidget(card)
        self.editor.setFocus()

    def _on_confirm(self):
        self.result_lines = self.editor.toPlainText().splitlines()
        self.accept()


# ==============================================================================
# 8. 主悬浮面板：CodePacker 独立打包脚本生成器 (左上角无标题极简布局)
# ==============================================================================
class CodePackerGeneratorPopup(QWidget):
    RESIZE_MARGIN = 12
    DEFAULT_EXTENSIONS = ".ahk, .json, .py, .bat, .cmd, .vbs, .ps1, .ini, .txt, .md, .yaml, .yml, .html, .css, .js, .ts"

    def __init__(self):
        super().__init__()
        self.setWindowFlags(FLAG_CARD_WINDOW)
        self.setAttribute(WA_TRANSLUCENT)
        self.setAcceptDrops(True)
        self.setMouseTracking(True)

        self.selected_items: list[tuple[str, str]] = []
        self.desktop_dir = get_windows_desktop()
        self.transparency = load_saved_transparency()
        self.is_setting_open = False
        self.is_confirming_clear = False
        self.current_tab_idx = 0

        self._is_dragging = False
        self._drag_offset = None
        self._resize_edges = ""
        self._resize_start_global = None
        self._resize_start_geom = None

        self.clear_confirm_timer = QTimer(self)
        self.clear_confirm_timer.setSingleShot(True)
        self.clear_confirm_timer.timeout.connect(self.reset_clear_confirm)

        self.save_config_timer = QTimer(self)
        self.save_config_timer.setSingleShot(True)
        self.save_config_timer.timeout.connect(lambda: save_transparency_config(self.transparency))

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
        card_layout.setContentsMargins(14, 12, 14, 12)
        card_layout.setSpacing(8)

        # --- 顶部可拖拽控制栏 (已取消左上角所有标题文本) ---
        self.header_bar = QWidget(self.card)
        self.header_bar.setMouseTracking(True)
        self.header_bar.setCursor(CURSOR_SIZEALL)
        header = QHBoxLayout(self.header_bar)
        header.setContentsMargins(2, 0, 2, 0)
        header.setSpacing(6)

        self.tab_config_btn = QPushButton("pack-script-generator", self.header_bar)
        self.tab_config_btn.setCursor(CURSOR_POINTER)
        self.tab_config_btn.setFont(make_ui_font(8, bold=True))
        self.tab_config_btn.clicked.connect(lambda: self.switch_tab(0))

        self.tab_preview_btn = QPushButton("previw", self.header_bar)
        self.tab_preview_btn.setCursor(CURSOR_POINTER)
        self.tab_preview_btn.setFont(make_ui_font(8, bold=True))
        self.tab_preview_btn.clicked.connect(lambda: self.switch_tab(1))

        self.setting_btn = QPushButton("setting", self.header_bar)
        self.setting_btn.setCursor(CURSOR_POINTER)
        self.setting_btn.setToolTip("Setting (透明度与明暗底色调节)")
        self.setting_btn.setFont(make_ui_font(8, bold=True))
        self.setting_btn.clicked.connect(self.toggle_setting_panel)

        self.min_btn = QPushButton("—", self.header_bar)
        self.min_btn.setFixedSize(26, 24)
        self.min_btn.setCursor(CURSOR_POINTER)
        self.min_btn.setToolTip("最小化")
        self.min_btn.setFont(make_ui_font(8.5, bold=True))
        self.min_btn.clicked.connect(self.showMinimized)

        self.win_close_btn = QPushButton("×", self.header_bar)
        self.win_close_btn.setFixedSize(26, 24)
        self.win_close_btn.setCursor(CURSOR_POINTER)
        self.win_close_btn.setToolTip("关闭窗口")
        self.win_close_btn.setFont(make_ui_font(12, bold=True))
        self.win_close_btn.clicked.connect(self.close)

        header.addWidget(self.tab_config_btn)
        header.addWidget(self.tab_preview_btn)
        header.addStretch(1)
        header.addWidget(self.setting_btn)
        header.addWidget(self.min_btn)
        header.addWidget(self.win_close_btn)
        card_layout.addWidget(self.header_bar)

        # --- 可折叠 Setting 面板 ---
        self.setting_panel = QFrame(self.card)
        self.setting_panel.setObjectName("settingPanel")
        self.setting_panel.setVisible(False)
        cp_layout = QVBoxLayout(self.setting_panel)
        cp_layout.setContentsMargins(10, 8, 10, 8)
        cp_layout.setSpacing(6)

        cp_top = QHBoxLayout()
        cp_top.setContentsMargins(0, 0, 0, 0)
        cp_top.setSpacing(6)

        self.cp_title_lbl = QLabel("Setting · 面板透明度", self.setting_panel)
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
        self.opacity_slider.valueChanged.connect(lambda v: self.apply_transparency_theme(v, save=True))
        cp_layout.addWidget(self.opacity_slider)

        preset_row = QHBoxLayout()
        preset_row.setContentsMargins(0, 0, 0, 0)
        preset_row.setSpacing(5)

        presets = [
            ("0% 白底", 0),
            ("12%", 12),
            ("30%", 30),
            ("60%", 60),
            ("85%", 85),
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

        # --- 主内容堆叠区 ---
        self.stack = QStackedWidget(self.card)
        card_layout.addWidget(self.stack, 1)

        # ==================== 页面 0: 配置规则 ====================
        page_config = QWidget(self.stack)
        cfg_layout = QVBoxLayout(page_config)
        cfg_layout.setContentsMargins(0, 0, 0, 0)
        cfg_layout.setSpacing(8)

        # 区块 1: 基本命名配置
        self.sec_naming = QFrame(page_config)
        self.sec_naming.setObjectName("subSection")
        naming_grid = QGridLayout(self.sec_naming)
        naming_grid.setContentsMargins(10, 8, 10, 8)
        naming_grid.setHorizontalSpacing(10)
        naming_grid.setVerticalSpacing(6)
        naming_grid.setColumnStretch(1, 1)
        naming_grid.setColumnStretch(3, 1)

        self.lbl_script_name = QLabel("脚本名", self.sec_naming)
        self.lbl_script_name.setFont(make_ui_font(8, bold=True))
        self.input_script_name = QLineEdit("custom-pack.py", self.sec_naming)
        self.input_script_name.setFont(make_ui_font(8.8, bold=False))

        self.lbl_md_name = QLabel("输出名", self.sec_naming)
        self.lbl_md_name.setFont(make_ui_font(8, bold=True))
        self.input_md_name = QLineEdit("all-packed.md", self.sec_naming)
        self.input_md_name.setFont(make_ui_font(8.8, bold=False))

        self.lbl_title = QLabel("归档标题", self.sec_naming)
        self.lbl_title.setFont(make_ui_font(8, bold=True))
        self.input_project_title = QLineEdit("Project Modular Codebase", self.sec_naming)
        self.input_project_title.setFont(make_ui_font(8.8, bold=False))

        naming_grid.addWidget(self.lbl_script_name, 0, 0)
        naming_grid.addWidget(self.input_script_name, 0, 1)
        naming_grid.addWidget(self.lbl_md_name, 0, 2)
        naming_grid.addWidget(self.input_md_name, 0, 3)
        naming_grid.addWidget(self.lbl_title, 1, 0)
        naming_grid.addWidget(self.input_project_title, 1, 1, 1, 3)

        cfg_layout.addWidget(self.sec_naming)

        # 区块 2: 统一文件与文件夹列表区
        self.sec_targets = QFrame(page_config)
        self.sec_targets.setObjectName("subSection")
        tgt_layout = QVBoxLayout(self.sec_targets)
        tgt_layout.setContentsMargins(10, 8, 10, 8)
        tgt_layout.setSpacing(6)

        toolbar = QHBoxLayout()
        toolbar.setContentsMargins(0, 0, 0, 0)
        toolbar.setSpacing(6)

        # 单一入口按钮：点击直接弹出可同时勾选文件与文件夹的树形对话框
        self.add_unified_btn = QPushButton("+ 添加文件 / 文件夹", self.sec_targets)
        self.add_unified_btn.setCursor(CURSOR_POINTER)
        self.add_unified_btn.setFont(make_ui_font(8.5, bold=True))
        self.add_unified_btn.setToolTip("打开统一选择器，一步同时勾选文件夹和文件")
        self.add_unified_btn.clicked.connect(self.open_unified_picker)

        self.paste_btn = QPushButton("粘贴路径", self.sec_targets)
        self.paste_btn.setCursor(CURSOR_POINTER)
        self.paste_btn.setFont(make_ui_font(8, bold=True))
        self.paste_btn.setToolTip("批量粘贴多行路径，或直接在列表按 Ctrl+V")
        self.paste_btn.clicked.connect(self.open_paste_dialog)

        self.clear_btn = QPushButton("清空", self.sec_targets)
        self.clear_btn.setCursor(CURSOR_POINTER)
        self.clear_btn.setFont(make_ui_font(8, bold=True))
        self.clear_btn.clicked.connect(self.on_clear_clicked)

        self.count_lbl = QLabel("0 项", self.sec_targets)
        self.count_lbl.setFont(make_ui_font(8, bold=True))

        toolbar.addWidget(self.add_unified_btn)
        toolbar.addWidget(self.paste_btn)
        toolbar.addWidget(self.clear_btn)
        toolbar.addStretch(1)
        toolbar.addWidget(self.count_lbl)
        tgt_layout.addLayout(toolbar)

        self.list_stack = QStackedWidget(self.sec_targets)

        self.empty_drop_lbl = QLabel(
            "点击上方「+ 添加文件 / 文件夹」一步同时勾选文件与文件夹\n"
            "也支持直接从资源管理器拖拽混合文件/文件夹到此区域或 Ctrl+V 粘贴",
            self.list_stack
        )
        self.empty_drop_lbl.setAlignment(ALIGN_CENTER)
        self.empty_drop_lbl.setFont(make_ui_font(8.5, bold=False))

        self.list_widget = QListWidget(self.list_stack)
        self.list_widget.setVerticalScrollMode(SCROLL_PER_PIXEL)
        self.list_widget.setHorizontalScrollBarPolicy(SCROLLBAR_OFF)
        self.list_widget.setSelectionMode(SELECT_EXTENDED)
        self.list_widget.setSpacing(2)
        self.list_widget.setContextMenuPolicy(CONTEXT_CUSTOM)
        self.list_widget.currentRowChanged.connect(self.on_row_selected)
        self.list_widget.customContextMenuRequested.connect(self.on_list_context_menu)

        self.list_stack.addWidget(self.empty_drop_lbl)
        self.list_stack.addWidget(self.list_widget)
        tgt_layout.addWidget(self.list_stack, 1)

        cfg_layout.addWidget(self.sec_targets, 1)

        # 区块 3: 文件扫描过滤规则
        self.sec_filter = QFrame(page_config)
        self.sec_filter.setObjectName("subSection")
        flt_layout = QVBoxLayout(self.sec_filter)
        flt_layout.setContentsMargins(10, 8, 10, 8)
        flt_layout.setSpacing(5)

        self.chk_all_text = QCheckBox(
            "自动打包文件夹内所有可读文本文件",
            self.sec_filter
        )
        self.chk_all_text.setChecked(True)
        self.chk_all_text.setCursor(CURSOR_POINTER)
        self.chk_all_text.setFont(make_ui_font(8.2, bold=False))
        self.chk_all_text.toggled.connect(self._toggle_ext_input)

        self.input_exts = QLineEdit(self.DEFAULT_EXTENSIONS, self.sec_filter)
        self.input_exts.setFont(make_ui_font(8.2, bold=False))
        self.input_exts.setEnabled(False)

        flt_layout.addWidget(self.chk_all_text)
        flt_layout.addWidget(self.input_exts)
        cfg_layout.addWidget(self.sec_filter)

        self.stack.addWidget(page_config)

        # ==================== 页面 1: 生成的 Python 脚本预览 ====================
        page_preview = QWidget(self.stack)
        prv_layout = QVBoxLayout(page_preview)
        prv_layout.setContentsMargins(0, 0, 0, 0)
        prv_layout.setSpacing(6)

        self.sec_preview = QFrame(page_preview)
        self.sec_preview.setObjectName("subSection")
        prv_inner = QVBoxLayout(self.sec_preview)
        prv_inner.setContentsMargins(10, 8, 10, 8)
        prv_inner.setSpacing(6)

        prv_bar = QHBoxLayout()
        prv_bar.setContentsMargins(0, 0, 0, 0)
        self.prv_info_lbl = QLabel("实时生成的独立打包脚本源码", self.sec_preview)
        self.prv_info_lbl.setFont(make_ui_font(8, bold=True))

        self.copy_code_btn = QPushButton("复制脚本源码", self.sec_preview)
        self.copy_code_btn.setCursor(CURSOR_POINTER)
        self.copy_code_btn.setFont(make_ui_font(8, bold=True))
        self.copy_code_btn.clicked.connect(self.copy_preview_source)

        prv_bar.addWidget(self.prv_info_lbl)
        prv_bar.addStretch(1)
        prv_bar.addWidget(self.copy_code_btn)
        prv_inner.addLayout(prv_bar)

        self.txt_preview = QPlainTextEdit(self.sec_preview)
        self.txt_preview.setReadOnly(True)
        self.txt_preview.setFont(make_ui_font(8.5, bold=False))
        self.txt_preview.setLineWrapMode(
            QPlainTextEdit.LineWrapMode.NoWrap if hasattr(QPlainTextEdit, "LineWrapMode") else QPlainTextEdit.NoWrap
        )
        prv_inner.addWidget(self.txt_preview, 1)

        prv_layout.addWidget(self.sec_preview, 1)
        self.stack.addWidget(page_preview)

        # --- 底部操作栏 ---
        footer = QHBoxLayout()
        footer.setContentsMargins(2, 0, 2, 0)
        footer.setSpacing(6)

        self.status_lbl = QLabel("", self.card)
        self.status_lbl.setFont(make_ui_font(8, bold=False))

        self.test_run_btn = QPushButton("▶ test", self.card)
        self.test_run_btn.setCursor(CURSOR_POINTER)
        self.test_run_btn.setFont(make_ui_font(8.5, bold=True))
        self.test_run_btn.clicked.connect(self.run_generated_script)

        self.generate_btn = QPushButton("🚀 generate", self.card)
        self.generate_btn.setCursor(CURSOR_POINTER)
        self.generate_btn.setFont(make_ui_font(8.5, bold=True))
        self.generate_btn.clicked.connect(lambda: self.generate_script(silent=False))

        footer.addWidget(self.status_lbl, 1)
        footer.addWidget(self.test_run_btn)
        footer.addWidget(self.generate_btn)
        card_layout.addLayout(footer)

        outer.addWidget(self.card)

        self.setMinimumSize(620, 540)
        self.resize(DEFAULT_PANEL_WIDTH, DEFAULT_PANEL_HEIGHT)
        self._update_tab_buttons()

    # ==========================================================================
    # 统一入口：一步同时勾选文件与文件夹 + 拖拽 + 批量粘贴
    # ==========================================================================
    def open_unified_picker(self):
        dlg = UnifiedFileFolderPickerDialog(self, transparency=self.transparency)
        if dlg.exec() and dlg.selected_paths:
            d, f = self._ingest_paths(dlg.selected_paths)
            self._report_added(d, f)

    def _ingest_paths(self, raw_paths: list[str]) -> tuple[int, int]:
        added_dirs = 0
        added_files = 0
        existing_set = {existing for _, existing in self.selected_items}

        for raw in raw_paths:
            cleaned = str(raw).strip().strip('"').strip("'")
            if not cleaned:
                continue
            p = Path(cleaned)
            if not p.exists():
                continue
            norm = str(p.resolve())
            if norm in existing_set:
                continue
            if p.is_dir():
                self.selected_items.append(("DIR", norm))
                existing_set.add(norm)
                added_dirs += 1
            elif p.is_file():
                self.selected_items.append(("FILE", norm))
                existing_set.add(norm)
                added_files += 1

        if added_dirs > 0 or added_files > 0:
            self.refresh_list()
        return added_dirs, added_files

    def _report_added(self, added_dirs: int, added_files: int):
        total = added_dirs + added_files
        if total <= 0:
            self._set_status("未新增项目（路径不存在或已在列表中）", warn=True)
            return
        parts = []
        if added_dirs:
            parts.append(f"{added_dirs} 个文件夹")
        if added_files:
            parts.append(f"{added_files} 个文件")
        self._set_status(f"✔ 已添加 {'、'.join(parts)}")

    def open_paste_dialog(self):
        dlg = PastePathsDialog(self, transparency=self.transparency)
        if dlg.exec():
            d, f = self._ingest_paths(dlg.result_lines)
            self._report_added(d, f)

    def dragEnterEvent(self, event):
        mime = event.mimeData()
        if mime.hasUrls() or mime.hasText():
            event.acceptProposedAction()
        else:
            event.ignore()

    def dropEvent(self, event):
        mime = event.mimeData()
        paths = []
        if mime.hasUrls():
            for url in mime.urls():
                if url.isLocalFile():
                    paths.append(url.toLocalFile())
        elif mime.hasText():
            paths.extend(mime.text().splitlines())

        if paths:
            d, f = self._ingest_paths(paths)
            self._report_added(d, f)
            event.acceptProposedAction()

    # ==========================================================================
    # 列表渲染、排序与上下文操作
    # ==========================================================================
    def refresh_list(self):
        cur_row = self.list_widget.currentRow()
        self.list_widget.clear()

        for idx, (kind, path_str) in enumerate(self.selected_items):
            row_widget = TargetRowWidget(idx, kind, path_str, self.transparency, self.list_widget)
            row_widget.move_up_clicked.connect(lambda r: self.move_item(r, -1))
            row_widget.move_down_clicked.connect(lambda r: self.move_item(r, 1))
            row_widget.remove_clicked.connect(self.remove_item_at)

            item = QListWidgetItem(self.list_widget)
            item.setSizeHint(QSize(0, 42))
            self.list_widget.addItem(item)
            self.list_widget.setItemWidget(item, row_widget)

        total = len(self.selected_items)
        dir_cnt = sum(1 for k, _ in self.selected_items if k == "DIR")
        file_cnt = total - dir_cnt
        if total == 0:
            self.count_lbl.setText("0 项")
            self.list_stack.setCurrentIndex(0)
        else:
            self.count_lbl.setText(f"{total} 项 ({dir_cnt}目录/{file_cnt}文件)")
            self.list_stack.setCurrentIndex(1)
            target_row = max(0, min(cur_row if cur_row >= 0 else 0, total - 1))
            self.list_widget.setCurrentRow(target_row)

        if self.current_tab_idx == 1:
            self._update_preview_content()

    def on_row_selected(self, row: int):
        for i in range(self.list_widget.count()):
            item = self.list_widget.item(i)
            w = self.list_widget.itemWidget(item)
            if isinstance(w, TargetRowWidget):
                w.update_style(i == row, self.transparency)

    def move_item(self, idx: int, direction: int):
        new_idx = idx + direction
        if 0 <= idx < len(self.selected_items) and 0 <= new_idx < len(self.selected_items):
            self.selected_items[idx], self.selected_items[new_idx] = (
                self.selected_items[new_idx],
                self.selected_items[idx]
            )
            self.refresh_list()
            self.list_widget.setCurrentRow(new_idx)

    def move_item_to_top(self, idx: int):
        if 0 < idx < len(self.selected_items):
            entry = self.selected_items.pop(idx)
            self.selected_items.insert(0, entry)
            self.refresh_list()
            self.list_widget.setCurrentRow(0)

    def remove_item_at(self, idx: int):
        if 0 <= idx < len(self.selected_items):
            del self.selected_items[idx]
            self.refresh_list()
            self._set_status("已移除 1 项")

    def remove_selected_rows(self):
        rows = sorted({idx.row() for idx in self.list_widget.selectedIndexes()}, reverse=True)
        if not rows:
            cur = self.list_widget.currentRow()
            if cur >= 0:
                rows = [cur]
        if not rows:
            return
        for r in rows:
            if 0 <= r < len(self.selected_items):
                del self.selected_items[r]
        self.refresh_list()
        self._set_status(f"已移除 {len(rows)} 项")

    def on_clear_clicked(self):
        if not self.selected_items:
            return
        if not self.is_confirming_clear:
            self.is_confirming_clear = True
            self._apply_clear_btn_style()
            self.clear_confirm_timer.start(3500)
            return
        self.clear_confirm_timer.stop()
        self.reset_clear_confirm()
        self.selected_items.clear()
        self.refresh_list()
        self._set_status("已清空所有打包目标")

    def reset_clear_confirm(self):
        self.is_confirming_clear = False
        self._apply_clear_btn_style()

    def on_list_context_menu(self, pos):
        item = self.list_widget.itemAt(pos)
        if not item:
            return
        row = self.list_widget.row(item)
        if row < 0 or row >= len(self.selected_items):
            return
        _, path_str = self.selected_items[row]

        is_dark = (self.transparency > 0)
        menu_bg = "#181A1F" if is_dark else "#FAFAFA"
        menu_bd = "1px solid rgba(255, 255, 255, 36)" if is_dark else "1px solid #D4D4D8"
        menu_fg = "#F4F4F5" if is_dark else PALETTE_BLACK
        menu_sel_bg = "rgba(244, 63, 94, 42)" if is_dark else "rgba(225, 29, 72, 26)"
        menu_sel_fg = PALETTE_ROSE_LIGHT if is_dark else PALETTE_ROSE

        menu = QMenu(self)
        menu.setFont(make_ui_font(8.5, bold=False))
        menu.setStyleSheet(f"""
            QMenu {{
                {FONT_STYLE_BASE}
                background-color: {menu_bg};
                border: {menu_bd};
                border-radius: 8px;
                padding: 4px;
            }}
            QMenu::item {{
                padding: 6px 16px;
                border-radius: 5px;
                color: {menu_fg};
            }}
            QMenu::item:selected {{
                background-color: {menu_sel_bg};
                color: {menu_sel_fg};
            }}
        """)

        act_reveal = menu.addAction("在资源管理器中定位")
        menu.addSeparator()
        act_top = menu.addAction("移至最顶部")
        act_up = menu.addAction("上移一项")
        act_down = menu.addAction("下移一项")
        menu.addSeparator()
        act_del = menu.addAction("移除此项")

        chosen = menu.exec(self.list_widget.mapToGlobal(pos))
        if chosen == act_reveal and sys.platform == "win32":
            subprocess.Popen(["explorer", "/select,", str(Path(path_str))])
        elif chosen == act_top:
            self.move_item_to_top(row)
        elif chosen == act_up:
            self.move_item(row, -1)
        elif chosen == act_down:
            self.move_item(row, 1)
        elif chosen == act_del:
            self.remove_item_at(row)

    # ==========================================================================
    # 视图切换、预览、脚本生成与运行测试
    # ==========================================================================
    def switch_tab(self, idx: int):
        self.current_tab_idx = idx
        self.stack.setCurrentIndex(idx)
        self._update_tab_buttons()
        if idx == 1:
            self._update_preview_content()

    def _toggle_ext_input(self, checked: bool):
        self.input_exts.setEnabled(not checked)

    def _build_current_code(self) -> tuple[str, str, str]:
        script_name = self.input_script_name.text().strip() or "custom-pack.py"
        if not script_name.lower().endswith(".py"):
            script_name += ".py"

        md_name = self.input_md_name.text().strip() or "all-packed.md"
        if not md_name.lower().endswith(".md"):
            md_name += ".md"

        project_title = self.input_project_title.text().strip() or "Project Modular Codebase"
        raw_exts = [e.strip().lower() for e in self.input_exts.text().split(",") if e.strip()]
        allowed_exts = [e if e.startswith(".") else f".{e}" for e in raw_exts]
        target_paths = [p for _, p in self.selected_items]

        code = build_standalone_script_code(
            project_title=project_title,
            md_filename=md_name,
            target_paths=target_paths,
            allowed_exts=allowed_exts,
            include_all_text=self.chk_all_text.isChecked()
        )
        return script_name, md_name, code

    def _update_preview_content(self):
        script_name, md_name, code = self._build_current_code()
        self.txt_preview.setPlainText(code)
        lines = len(code.splitlines())
        size_kb = round(len(code.encode("utf-8")) / 1024, 1)
        self.prv_info_lbl.setText(f"{script_name} → {md_name}  ({lines} 行 · {size_kb} KB)")

    def copy_preview_source(self):
        _, _, code = self._build_current_code()
        QApplication.clipboard().setText(code)
        self._set_status("✔ 已复制生成脚本源码到剪贴板")

    def _set_status(self, text: str, ok: bool = False, warn: bool = False, err: bool = False):
        is_dark = (self.transparency > 0)
        if err:
            col = PALETTE_ROSE_LIGHT if is_dark else PALETTE_ROSE
        elif warn or ok:
            col = PALETTE_ORANGE_LIGHT if is_dark else PALETTE_ORANGE
        else:
            col = "#A1A1AA" if is_dark else PALETTE_BLACK_SUB
        self.status_lbl.setText(text)
        self.status_lbl.setStyleSheet(f"{FONT_STYLE_BASE} color: {col}; background: transparent;")

    def generate_script(self, silent: bool = False) -> Path | None:
        if not self.selected_items:
            QMessageBox.warning(self, "提示", "请至少添加一个文件夹或文件！")
            return None

        script_name, md_name, script_code = self._build_current_code()
        output_script_path = self.desktop_dir / script_name

        try:
            compile(script_code, str(output_script_path), "exec")
        except SyntaxError as se:
            QMessageBox.critical(self, "脚本生成校验失败", f"生成的脚本存在语法错误：\n{se}")
            return None

        try:
            force_close_and_release(output_script_path)
            with open(output_script_path, "w", encoding="utf-8", newline="\n") as out_f:
                out_f.write(script_code)
        except Exception as e:
            QMessageBox.critical(self, "写入失败", f"无法保存脚本至桌面：\n{e}")
            return None

        clip_ok = copy_file_to_clipboard(output_script_path)
        if clip_ok:
            self._set_status(f"✔ 已保存至桌面并复制文件实体：{script_name}", ok=True)
            if not silent:
                QMessageBox.information(
                    self,
                    "生成并复制成功",
                    f"定制打包脚本已保存至桌面：\n{output_script_path}\n\n"
                    f"✔ 该脚本【文件实体】已复制到剪贴板（可直接 Ctrl+V 粘贴发送）。\n"
                    f"✔ 运行此脚本后，会自动扫描所选文件及所有子目录，将生成的 {md_name} 保存到桌面并复制文件到剪贴板。"
                )
        else:
            self._set_status(f"⚠ 脚本已保存至桌面，但剪贴板写入受阻：{script_name}", warn=True)
            if not silent:
                QMessageBox.warning(
                    self,
                    "已保存但剪贴板异常",
                    f"脚本已保存至桌面：\n{output_script_path}\n\n但未能写入系统剪贴板，请检查是否有剪贴板管理软件冲突。"
                )
        return output_script_path

    def run_generated_script(self):
        script_path = self.generate_script(silent=True)
        if not script_path or not script_path.exists():
            return
        self._set_status("正在执行打包测试...")
        QApplication.processEvents()
        try:
            creation_flags = 0x08000000 if sys.platform == "win32" else 0
            env = os.environ.copy()
            env["PYTHONUTF8"] = "1"
            env["PYTHONIOENCODING"] = "utf-8"
            proc = subprocess.run(
                [sys.executable, str(script_path), "--no-pause"],
                capture_output=True,
                text=True,
                encoding="utf-8",
                errors="replace",
                env=env,
                creationflags=creation_flags
            )
            log_text = (proc.stdout or "") + ("\n[STDERR]\n" + proc.stderr if proc.stderr else "")
            if proc.returncode == 0:
                self._set_status("✔ 测试运行成功，Markdown 已保存至桌面并复制到剪贴板！", ok=True)
                QMessageBox.information(self, "测试运行成功", log_text.strip() or "打包完成！")
            else:
                self._set_status("✖ 测试运行出现异常", err=True)
                QMessageBox.critical(self, "运行输出异常", log_text.strip() or f"退出码: {proc.returncode}")
        except Exception as e:
            self._set_status("✖ 无法启动生成的脚本", err=True)
            QMessageBox.critical(self, "运行失败", f"无法启动生成的脚本：\n{e}")

    # ==========================================================================
    # Setting 透明度主题与样式刷新
    # ==========================================================================
    def toggle_setting_panel(self):
        self.is_setting_open = not self.is_setting_open
        self.setting_panel.setVisible(self.is_setting_open)
        self._update_setting_btn_style()

    def set_transparency_from_preset(self, value: int):
        clamped = clamp_transparency(value)
        if self.opacity_slider.value() != clamped:
            self.opacity_slider.setValue(clamped)
        else:
            self.apply_transparency_theme(clamped, save=True)

    def _update_tab_buttons(self):
        is_dark = (self.transparency > 0)
        rose = PALETTE_ROSE_LIGHT if is_dark else PALETTE_ROSE
        active_bg = "rgba(244, 63, 94, 38)" if is_dark else "rgba(225, 29, 72, 24)"
        idle_bg = "rgba(255, 255, 255, 16)" if is_dark else "#F4F4F5"
        idle_fg = "#E4E4E7" if is_dark else PALETTE_BLACK
        idle_hv = "rgba(255, 255, 255, 30)" if is_dark else "#E4E4E7"

        for idx, btn in enumerate((self.tab_config_btn, self.tab_preview_btn)):
            if idx == self.current_tab_idx:
                btn.setStyleSheet(f"""
                    QPushButton {{
                        {FONT_STYLE_BASE}
                        background-color: {active_bg};
                        color: {rose};
                        border: none;
                        border-radius: 6px;
                        padding: 3px 9px;
                    }}
                """)
            else:
                btn.setStyleSheet(f"""
                    QPushButton {{
                        {FONT_STYLE_BASE}
                        background-color: {idle_bg};
                        color: {idle_fg};
                        border: none;
                        border-radius: 6px;
                        padding: 3px 9px;
                    }}
                    QPushButton:hover {{
                        background-color: {idle_hv};
                        color: {rose};
                    }}
                """)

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

    def _apply_clear_btn_style(self):
        is_dark = (self.transparency > 0)
        if self.is_confirming_clear:
            self.clear_btn.setText("确认清空?")
            self.clear_btn.setStyleSheet(f"""
                QPushButton {{
                    {FONT_STYLE_BASE}
                    background-color: {PALETTE_ROSE};
                    color: #FFFFFF;
                    border: none;
                    border-radius: 6px;
                    padding: 4px 10px;
                }}
                QPushButton:hover {{
                    background-color: {PALETTE_ROSE_DEEP};
                }}
            """)
        else:
            self.clear_btn.setText("清空")
            bg = "rgba(255, 255, 255, 16)" if is_dark else "#F4F4F5"
            fg = "#E4E4E7" if is_dark else PALETTE_BLACK
            hv_bg = "rgba(244, 63, 94, 36)" if is_dark else "rgba(225, 29, 72, 24)"
            hv_fg = PALETTE_ROSE_LIGHT if is_dark else PALETTE_ROSE
            self.clear_btn.setStyleSheet(f"""
                QPushButton {{
                    {FONT_STYLE_BASE}
                    background-color: {bg};
                    color: {fg};
                    border: none;
                    border-radius: 6px;
                    padding: 4px 10px;
                }}
                QPushButton:hover {{
                    background-color: {hv_bg};
                    color: {hv_fg};
                }}
            """)

    def apply_transparency_theme(self, transparency: int, save: bool = True):
        t = clamp_transparency(transparency)
        self.transparency = t
        opacity_pct = 100 - t
        is_dark = (t > 0)

        if t == 0:
            self.opacity_val_lbl.setText("0% (白底)")
        else:
            self.opacity_val_lbl.setText(f"{t}% (可见{opacity_pct}%)")

        rose_accent = PALETTE_ROSE_LIGHT if is_dark else PALETTE_ROSE
        orange_accent = PALETTE_ORANGE_LIGHT if is_dark else PALETTE_ORANGE
        rose_pill_bg = "rgba(244, 63, 94, 34)" if is_dark else "rgba(225, 29, 72, 24)"

        self.cp_title_lbl.setStyleSheet(
            f"{FONT_STYLE_BASE} color: {'#F4F4F5' if is_dark else PALETTE_BLACK}; background: transparent; border: none;"
        )
        self.opacity_val_lbl.setStyleSheet(
            f"{FONT_STYLE_BASE} color: {rose_accent}; background: {rose_pill_bg}; border-radius: 5px; padding: 2px 7px;"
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
            self.shadow_effect.setEnabled(True)
            self.card.setStyleSheet(f"""
                QWidget#mainCard {{
                    {FONT_STYLE_BASE}
                    background-color: #FFFFFF;
                    border: none;
                    border-radius: 12px;
                }}
            """)
            sec_bg = "#FAFAFA"
            sec_bd = "1px solid #ECECEE"
            ctrl_bg = "#F4F4F5"
            ctrl_hover = "#E4E4E7"
            text_fg = PALETTE_BLACK
            sub_fg = PALETTE_BLACK_SUB
            scroll_col = "rgba(24, 24, 27, 70)"
        else:
            self.shadow_effect.setEnabled(False)
            card_alpha = max(13, int(round(255 * opacity_pct / 100.0)))
            edge_alpha = max(16, min(52, int(card_alpha * 0.22)))
            sub_alpha = max(12, min(28, int(card_alpha * 0.12)))
            ctrl_alpha = max(14, min(32, int(card_alpha * 0.15)))
            ctrl_hv_alpha = max(24, min(48, int(card_alpha * 0.24)))

            self.card.setStyleSheet(f"""
                QWidget#mainCard {{
                    {FONT_STYLE_BASE}
                    background-color: rgba(18, 20, 24, {card_alpha});
                    border: 1px solid rgba(255, 255, 255, {edge_alpha});
                    border-radius: 12px;
                }}
            """)
            sec_bg = f"rgba(255, 255, 255, {sub_alpha})"
            sec_bd = f"1px solid rgba(255, 255, 255, {max(14, min(40, int(card_alpha * 0.16)))})"
            ctrl_bg = f"rgba(255, 255, 255, {ctrl_alpha})"
            ctrl_hover = f"rgba(255, 255, 255, {ctrl_hv_alpha})"
            text_fg = "#F4F4F5"
            sub_fg = "#A1A1AA"
            scroll_col = "rgba(255, 255, 255, 58)"

        self.setting_panel.setStyleSheet(f"""
            QFrame#settingPanel {{
                background-color: {sec_bg};
                border: {sec_bd};
                border-radius: 8px;
            }}
        """)

        for sec in (self.sec_naming, self.sec_targets, self.sec_filter, self.sec_preview):
            sec.setStyleSheet(f"""
                QFrame#subSection {{
                    background-color: {sec_bg};
                    border: {sec_bd};
                    border-radius: 9px;
                }}
            """)

        for lbl in (self.lbl_script_name, self.lbl_md_name, self.lbl_title, self.prv_info_lbl):
            lbl.setStyleSheet(f"{FONT_STYLE_BASE} color: {sub_fg}; background: transparent; border: none;")

        input_style = f"""
            QLineEdit {{
                {FONT_STYLE_BASE}
                background-color: {ctrl_bg};
                color: {text_fg};
                border: none;
                outline: none;
                border-radius: 6px;
                padding: 5px 9px;
            }}
            QLineEdit:focus {{
                background-color: {ctrl_hover};
            }}
            QLineEdit:disabled {{
                color: {sub_fg};
            }}
        """
        for inp in (self.input_script_name, self.input_md_name, self.input_project_title, self.input_exts):
            inp.setStyleSheet(input_style)

        self.add_unified_btn.setStyleSheet(f"""
            QPushButton {{
                {FONT_STYLE_BASE}
                background-color: {PALETTE_ROSE};
                color: #FFFFFF;
                border: none;
                border-radius: 6px;
                padding: 4px 12px;
            }}
            QPushButton:hover {{
                background-color: {PALETTE_ROSE_DEEP};
            }}
        """)

        sub_btn_style = f"""
            QPushButton {{
                {FONT_STYLE_BASE}
                background-color: {ctrl_bg};
                color: {text_fg};
                border: none;
                border-radius: 6px;
                padding: 4px 10px;
            }}
            QPushButton:hover {{
                background-color: {ctrl_hover};
                color: {rose_accent};
            }}
        """
        self.paste_btn.setStyleSheet(sub_btn_style)
        self.copy_code_btn.setStyleSheet(sub_btn_style)

        self.count_lbl.setStyleSheet(
            f"{FONT_STYLE_BASE} color: {rose_accent}; background: {rose_pill_bg}; border-radius: 5px; padding: 2px 8px;"
        )

        self.empty_drop_lbl.setStyleSheet(f"{FONT_STYLE_BASE} color: {sub_fg}; background: transparent; border: none;")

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

        self.txt_preview.setStyleSheet(f"""
            QPlainTextEdit {{
                {FONT_STYLE_BASE}
                background-color: {ctrl_bg};
                color: {text_fg};
                border: none;
                border-radius: 7px;
                padding: 8px;
            }}
            QScrollBar:vertical {{
                width: 6px;
                background: transparent;
            }}
            QScrollBar::handle:vertical {{
                background: {scroll_col};
                border-radius: 3px;
            }}
            QScrollBar:horizontal {{
                height: 6px;
                background: transparent;
            }}
            QScrollBar::handle:horizontal {{
                background: {scroll_col};
                border-radius: 3px;
            }}
        """)

        self.chk_all_text.setStyleSheet(f"""
            QCheckBox {{
                {FONT_STYLE_BASE}
                color: {text_fg};
                background: transparent;
                spacing: 6px;
            }}
        """)

        self.min_btn.setStyleSheet(f"""
            QPushButton {{
                {FONT_STYLE_BASE}
                background-color: transparent;
                color: {sub_fg};
                border: none;
                border-radius: 6px;
            }}
            QPushButton:hover {{
                background-color: {ctrl_hover};
                color: {text_fg};
            }}
        """)
        self.win_close_btn.setStyleSheet(f"""
            QPushButton {{
                {FONT_STYLE_BASE}
                background-color: transparent;
                color: {sub_fg};
                border: none;
                border-radius: 6px;
            }}
            QPushButton:hover {{
                background-color: rgba(244, 63, 94, 42);
                color: {rose_accent};
            }}
        """)

        test_bg = "rgba(251, 146, 60, 32)" if is_dark else "rgba(194, 65, 12, 24)"
        test_hv = "rgba(251, 146, 60, 52)" if is_dark else "rgba(194, 65, 12, 42)"
        self.test_run_btn.setStyleSheet(f"""
            QPushButton {{
                {FONT_STYLE_BASE}
                background-color: {test_bg};
                color: {orange_accent};
                border: none;
                border-radius: 6px;
                padding: 6px 14px;
            }}
            QPushButton:hover {{
                background-color: {test_hv};
            }}
        """)

        self.generate_btn.setStyleSheet(f"""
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

        self.status_lbl.setStyleSheet(f"{FONT_STYLE_BASE} color: {sub_fg}; background: transparent;")
        self._update_tab_buttons()
        self._update_setting_btn_style()
        self._apply_clear_btn_style()

        cur_row = self.list_widget.currentRow()
        for i in range(self.list_widget.count()):
            item = self.list_widget.item(i)
            w = self.list_widget.itemWidget(item)
            if isinstance(w, TargetRowWidget):
                w.update_style(i == cur_row, t)

        if save:
            self.save_config_timer.start(220)

    # ==========================================================================
    # 无边框窗口全边缘缩放、拖拽移动 & 键盘快捷键
    # ==========================================================================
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
        if not self.isVisible() or not self.isActiveWindow():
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
                    interactive = (QPushButton, QLineEdit, QSlider, QCheckBox, QPlainTextEdit)
                    if not isinstance(child, interactive) and not self.list_widget.isAncestorOf(child):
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
        mods = event.modifiers()
        focus_w = QApplication.focusWidget()

        if key == KEY_DELETE and not isinstance(focus_w, QLineEdit):
            self.remove_selected_rows()
            return

        if (mods & MOD_CTRL) and key == KEY_V and not isinstance(focus_w, QLineEdit):
            mime = QApplication.clipboard().mimeData()
            paths = []
            if mime.hasUrls():
                paths.extend(u.toLocalFile() for u in mime.urls() if u.isLocalFile())
            elif mime.hasText():
                paths.extend(mime.text().splitlines())
            if paths:
                d, f = self._ingest_paths(paths)
                self._report_added(d, f)
            return

        if (mods & MOD_ALT) and key in (KEY_UP, KEY_DOWN):
            cur = self.list_widget.currentRow()
            if cur >= 0:
                self.move_item(cur, -1 if key == KEY_UP else 1)
            return

        super().keyPressEvent(event)


def main():
    app = QApplication(sys.argv)
    win = CodePackerGeneratorPopup()
    win.show()
    sys.exit(app.exec())


if __name__ == "__main__":
    main()