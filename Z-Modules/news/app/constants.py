# -*- coding: utf-8 -*-
"""
Constants, palette, default seed data, logging, Win32 helpers, IPC client
and single-instance mutex guard for News Collection Manager.
"""

import atexit
import ctypes
import os
import socket
import sys
import time
import traceback
import urllib.parse
from ctypes import wintypes
from pathlib import Path

# ------------------------------------------------------------------------------
# Service & Layout Constants
# ------------------------------------------------------------------------------
PORT = 15061
NOTIFICATION_PORT = 15057
DEFAULT_PANEL_WIDTH = 860
DEFAULT_PANEL_HEIGHT = 600
MIN_PANEL_WIDTH = 700
MIN_PANEL_HEIGHT = 500
DEFAULT_TRANSPARENCY = 15
DEFAULT_BROWSER = "chrome"
VALID_BROWSERS = ("chrome", "edge", "firefox")
VALID_CATEGORY_BROWSERS = ("default", "chrome", "edge", "firefox")
MAX_HTTP_BODY_BYTES = 65536
OPEN_ALL_COOLDOWN_SEC = 0.45

# ------------------------------------------------------------------------------
# Paths & Identifiers
# ------------------------------------------------------------------------------
APP_DIR = Path(__file__).resolve().parent          # Z-Modules\news\app
SCRIPT_DIR = APP_DIR.parent                        # Z-Modules\news
ZMODULES_DIR = SCRIPT_DIR.parent                   # Z-Modules
PROJECT_DIR = ZMODULES_DIR.parent                  # Hotkey-R
ENTRY_SCRIPT = SCRIPT_DIR / "news_manager.py"
CONFIG_FILE = SCRIPT_DIR / "news_config.json"
LOG_FILE = SCRIPT_DIR / "news_manager.log"
MUTEX_NAME = "Local\\Raymond_NewsManagerService_Mutex_15061"
WINDOW_TITLE = "Raymond News Manager"

RESERVED_WIN_NAMES = {
    "con", "prn", "aux", "nul",
    *(f"com{i}" for i in range(1, 10)),
    *(f"lpt{i}" for i in range(1, 10)),
}
# Protect Python package / bytecode directories inside Z-Modules\news\
RESERVED_CATEGORY_IDS = {"app", "__pycache__"}

# ------------------------------------------------------------------------------
# Unified Palette (Synced with Z-Modules/window_list_server.py)
# ------------------------------------------------------------------------------
FONT_STYLE_BASE = 'font-family: "Consolas", "Microsoft YaHei UI", monospace;'
PALETTE_BLACK = "#18181B"
PALETTE_BLACK_SUB = "#52525B"
PALETTE_ROSE = "#E11D48"
PALETTE_ROSE_LIGHT = "#FB7185"
PALETTE_ROSE_DEEP = "#BE123C"
PALETTE_ORANGE = "#C2410C"
PALETTE_ORANGE_LIGHT = "#FB923C"
PALETTE_ORANGE_DEEP = "#9A3412"

# ------------------------------------------------------------------------------
# Seed Data for Default Category (tech)
# ------------------------------------------------------------------------------
DEFAULT_TECH_SITES = {
    "id": "tech",
    "name": "Tech 新闻",
    "icon": "news-tech.png",
    "description": "科技、AI、开源与创投资讯聚合",
    "browser": "default",
    "sites": [
        {
            "name": "NewsNow | 关注",
            "url": "https://newsnow.busiyi.world/c/focus",
            "enabled": True,
            "note": "聚合热点关注",
        },
        {
            "name": "Hacker News 中文摘要",
            "url": "https://zeli.app/zh",
            "enabled": True,
            "note": "每日 AI / HN 中文摘要",
        },
        {
            "name": "Daily Papers - Hugging Face",
            "url": "https://huggingface.co/papers",
            "enabled": True,
            "note": "每日热门 AI 论文",
        },
        {
            "name": "Hacker News",
            "url": "https://news.ycombinator.com",
            "enabled": True,
            "note": "HN 英文原站",
        },
        {
            "name": "Product Hunt",
            "url": "https://www.producthunt.com",
            "enabled": True,
            "note": "新产品发布榜单",
        },
        {
            "name": "GitHub Trending (Daily)",
            "url": "https://github.com/trending?since=daily",
            "enabled": True,
            "note": "GitHub 每日趋势仓库",
        },
        {
            "name": "Artificial Analysis",
            "url": "https://artificialanalysis.ai",
            "enabled": True,
            "note": "AI 模型与 API 性能评测",
        },
        {
            "name": "crunch news - Google Search",
            "url": "https://www.google.com/search?q=crunch+news",
            "enabled": True,
            "note": "已清理截断的搜索附加参数",
        },
        {
            "name": "Crunchbase News",
            "url": "https://news.crunchbase.com/page/1/",
            "enabled": True,
            "note": "创投与初创公司资讯",
        },
    ],
}

# ------------------------------------------------------------------------------
# Utilities, Logging & Exception Hook
# ------------------------------------------------------------------------------
def safe_int(val, default: int) -> int:
    try:
        return int(val)
    except (TypeError, ValueError):
        return default


def log(msg: str):
    ts = time.strftime("%Y-%m-%d %H:%M:%S")
    try:
        with open(LOG_FILE, "a", encoding="utf-8") as f:
            f.write(f"[{ts}] {msg}\n")
    except Exception:
        pass


def install_excepthook(notify_fn=None):
    def _hook(exc_type, exc_value, exc_tb):
        if issubclass(exc_type, KeyboardInterrupt):
            sys.__excepthook__(exc_type, exc_value, exc_tb)
            return
        detail = "".join(traceback.format_exception(exc_type, exc_value, exc_tb))
        log(f"UNCAUGHT EXCEPTION:\n{detail.rstrip()}")
        if notify_fn is not None:
            try:
                notify_fn(f"News Manager 异常: {exc_value}", 2400, "error")
            except Exception:
                pass

    sys.excepthook = _hook


# ------------------------------------------------------------------------------
# Win32 Helpers & Single-Instance Named Mutex
# ------------------------------------------------------------------------------
if os.name == "nt":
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
        wintypes.UINT,
    ]
    user32.SetWindowPos.restype = wintypes.BOOL
else:
    kernel32 = None
    user32 = None

_g_mutex = None


def acquire_single_instance_mutex() -> bool:
    global _g_mutex
    if os.name != "nt" or kernel32 is None:
        return True
    handle = kernel32.CreateMutexW(None, True, MUTEX_NAME)
    if not handle:
        return True
    if ctypes.get_last_error() == 183:  # ERROR_ALREADY_EXISTS
        kernel32.CloseHandle(handle)
        return False
    _g_mutex = handle
    return True


def cleanup_mutex():
    global _g_mutex
    if _g_mutex and kernel32 is not None:
        handle = _g_mutex
        _g_mutex = None
        try:
            kernel32.CloseHandle(handle)
        except Exception:
            pass


atexit.register(cleanup_mutex)


def forward_to_running_instance(action: str, category: str = "") -> bool:
    try:
        query = f"?category={urllib.parse.quote(category)}" if category else ""
        path = f"/{action}{query}"
        req = f"GET {path} HTTP/1.1\r\nHost: 127.0.0.1\r\nConnection: close\r\n\r\n"
        with socket.create_connection(("127.0.0.1", PORT), timeout=0.35) as s:
            s.sendall(req.encode("utf-8"))
            resp = s.recv(512)
            first_line = resp.split(b"\r\n", 1)[0]
            return first_line.startswith(b"HTTP/") and b" 200 " in first_line
    except Exception:
        return False


def get_cursor_work_area(anchor_x: int = 0, anchor_y: int = 0) -> tuple:
    if os.name == "nt" and user32 is not None:
        if anchor_x == 0 and anchor_y == 0:
            pt = wintypes.POINT()
            if user32.GetCursorPos(ctypes.byref(pt)):
                anchor_x, anchor_y = pt.x, pt.y
        pt = wintypes.POINT(anchor_x, anchor_y)
        hmon = user32.MonitorFromPoint(pt, 2)
        mi = MONITORINFOEXW()
        mi.cbSize = ctypes.sizeof(MONITORINFOEXW)
        if user32.GetMonitorInfoW(hmon, ctypes.byref(mi)):
            return (
                anchor_x,
                anchor_y,
                (mi.rcWork.left, mi.rcWork.top, mi.rcWork.right, mi.rcWork.bottom),
            )
    return anchor_x, anchor_y, (0, 0, 1920, 1080)


def bring_window_topmost_hwnd(hwnd: int):
    if os.name == "nt" and user32 is not None and hwnd:
        # HWND_TOPMOST (-1), SWP_NOSIZE (0x01) | SWP_NOMOVE (0x02) | SWP_SHOWWINDOW (0x40) = 0x0043
        user32.SetWindowPos(hwnd, -1, 0, 0, 0, 0, 0x0043)