# -*- coding: utf-8 -*-
"""
Constants, Win32 API declarations (64-bit pointer-safe), JSON config store,
companion toast notifier, monitor/desktop helpers and working-set trimming.
"""

from __future__ import annotations

import ctypes
from ctypes import wintypes
import datetime
import gc
import json
import os
from pathlib import Path
import re
import threading
import urllib.request

# ------------------------------------------------------------------------------
# Paths & Service Constants
# ------------------------------------------------------------------------------
MODULES_DIR = Path(__file__).resolve().parent
SCRIPT_DIR = MODULES_DIR.parent
CONFIG_FILE = SCRIPT_DIR / "paste_image_config.json"
PID_FILE = SCRIPT_DIR / "paste_image.pid"

PORT = 15062
NOTIFICATION_PORT = 15057
MUTEX_NAME = "Local\\Raymond_PasteImageService_Mutex_15062"
MAX_BODY_BYTES = 16384

PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"

IMAGE_EXTENSIONS = {
    ".png", ".jpg", ".jpeg", ".webp", ".bmp", ".gif",
    ".jfif", ".tif", ".tiff", ".ico", ".avif",
}

INVALID_FILENAME_RE = re.compile(r'[\\/:*?"<>|\x00-\x1f]')

CF_BITMAP = 2
CF_DIB = 8
CF_HDROP = 15
CF_DIBV5 = 17

BI_RGB = 0
BI_BITFIELDS = 3
BI_ALPHABITFIELDS = 6

# Common File Dialog / Explorer COM constants
COINIT_APARTMENTTHREADED = 0x2
CLSCTX_INPROC_SERVER = 0x1
SIGDN_FILESYSPATH = 0x80058000

FOS_OVERWRITEPROMPT = 0x00000002
FOS_NOCHANGEDIR = 0x00000008
FOS_PICKFOLDERS = 0x00000020
FOS_FORCEFILESYSTEM = 0x00000040
FOS_PATHMUSTEXIST = 0x00000800

CLSID_FILE_SAVE_DIALOG = "{C0B4E2F3-BA21-4773-8DBA-335EC946EB8B}"
IID_FILE_SAVE_DIALOG = "{84BCCD23-5FDE-4CDB-AEA4-AF64B83D78AB}"
CLSID_FILE_OPEN_DIALOG = "{DC1C5A9C-E88A-4DDE-A5A1-60F82A20AEF7}"
IID_FILE_OPEN_DIALOG = "{D57C7288-D4AD-4768-BE02-9D969532D960}"
IID_FILE_DIALOG_EVENTS = "{973510DB-7D7F-452B-8975-74A85828D354}"
IID_SHELL_ITEM = "{43826D1E-E718-42EE-BC55-A1E261C37BFE}"
IID_IUNKNOWN = "{00000000-0000-0000-C000-000000000046}"

OFN_OVERWRITEPROMPT = 0x00000002
OFN_NOCHANGEDIR = 0x00000008
OFN_PATHMUSTEXIST = 0x00000800
OFN_EXPLORER = 0x00080000

WS_POPUP = 0x80000000
WS_EX_TOPMOST = 0x00000008
WS_EX_TOOLWINDOW = 0x00000080

SHCNE_CREATE = 0x00000002
SHCNE_UPDATEDIR = 0x00001000
SHCNF_PATHW = 0x0005

DEFAULT_CONFIG = {
    "png_compress_level": 1,
    "raw_png_passthrough": True,
    "name_date_format": "%Y%m%d",
    "seq_digits": 3,
    "seq_start": 0,
    "seq_reset_daily": False,
    "rename_copied_files": False,
    "auto_trim_working_set": True,
    "last_save_dir": "",
}

# ------------------------------------------------------------------------------
# Win32 DLLs & Structures
# ------------------------------------------------------------------------------
kernel32 = ctypes.WinDLL("kernel32", use_last_error=True)
user32 = ctypes.WinDLL("user32", use_last_error=True)
gdi32 = ctypes.WinDLL("gdi32", use_last_error=True)
shell32 = ctypes.WinDLL("shell32", use_last_error=True)
ole32 = ctypes.WinDLL("ole32", use_last_error=True)
comdlg32 = ctypes.WinDLL("comdlg32", use_last_error=True)


class GUID(ctypes.Structure):
    _fields_ = [
        ("Data1", wintypes.DWORD),
        ("Data2", wintypes.WORD),
        ("Data3", wintypes.WORD),
        ("Data4", ctypes.c_ubyte * 8),
    ]


class COMDLG_FILTERSPEC(ctypes.Structure):
    _fields_ = [
        ("pszName", wintypes.LPCWSTR),
        ("pszSpec", wintypes.LPCWSTR),
    ]


class MONITORINFOEXW(ctypes.Structure):
    _fields_ = [
        ("cbSize", wintypes.DWORD),
        ("rcMonitor", wintypes.RECT),
        ("rcWork", wintypes.RECT),
        ("dwFlags", wintypes.DWORD),
        ("szDevice", wintypes.WCHAR * 32),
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


class OPENFILENAMEW(ctypes.Structure):
    _fields_ = [
        ("lStructSize", wintypes.DWORD),
        ("hwndOwner", wintypes.HWND),
        ("hInstance", wintypes.HINSTANCE),
        ("lpstrFilter", wintypes.LPWSTR),
        ("lpstrCustomFilter", wintypes.LPWSTR),
        ("nMaxCustFilter", wintypes.DWORD),
        ("nFilterIndex", wintypes.DWORD),
        ("lpstrFile", wintypes.LPWSTR),
        ("nMaxFile", wintypes.DWORD),
        ("lpstrFileTitle", wintypes.LPWSTR),
        ("nMaxFileTitle", wintypes.DWORD),
        ("lpstrInitialDir", wintypes.LPCWSTR),
        ("lpstrTitle", wintypes.LPCWSTR),
        ("Flags", wintypes.DWORD),
        ("nFileOffset", wintypes.WORD),
        ("nFileExtension", wintypes.WORD),
        ("lpstrDefExt", wintypes.LPCWSTR),
        ("lCustData", wintypes.LPARAM),
        ("lpfnHook", wintypes.LPVOID),
        ("lpTemplateName", wintypes.LPCWSTR),
        ("pvReserved", wintypes.LPVOID),
        ("dwReserved", wintypes.DWORD),
        ("FlagsEx", wintypes.DWORD),
    ]


kernel32.GlobalLock.argtypes = [wintypes.HGLOBAL]
kernel32.GlobalLock.restype = wintypes.LPVOID
kernel32.GlobalUnlock.argtypes = [wintypes.HGLOBAL]
kernel32.GlobalUnlock.restype = wintypes.BOOL
kernel32.GlobalSize.argtypes = [wintypes.HGLOBAL]
kernel32.GlobalSize.restype = ctypes.c_size_t
kernel32.GetCurrentProcess.argtypes = []
kernel32.GetCurrentProcess.restype = wintypes.HANDLE
kernel32.SetProcessWorkingSetSize.argtypes = [wintypes.HANDLE, ctypes.c_size_t, ctypes.c_size_t]
kernel32.SetProcessWorkingSetSize.restype = wintypes.BOOL

user32.OpenClipboard.argtypes = [wintypes.HWND]
user32.OpenClipboard.restype = wintypes.BOOL
user32.CloseClipboard.argtypes = []
user32.CloseClipboard.restype = wintypes.BOOL
user32.IsClipboardFormatAvailable.argtypes = [wintypes.UINT]
user32.IsClipboardFormatAvailable.restype = wintypes.BOOL
user32.GetClipboardData.argtypes = [wintypes.UINT]
user32.GetClipboardData.restype = wintypes.HANDLE
user32.RegisterClipboardFormatW.argtypes = [wintypes.LPCWSTR]
user32.RegisterClipboardFormatW.restype = wintypes.UINT
user32.GetDC.argtypes = [wintypes.HWND]
user32.GetDC.restype = wintypes.HDC
user32.ReleaseDC.argtypes = [wintypes.HWND, wintypes.HDC]
user32.ReleaseDC.restype = ctypes.c_int
user32.GetCursorPos.argtypes = [ctypes.POINTER(wintypes.POINT)]
user32.GetCursorPos.restype = wintypes.BOOL
user32.MonitorFromPoint.argtypes = [wintypes.POINT, wintypes.DWORD]
user32.MonitorFromPoint.restype = wintypes.HMONITOR
user32.GetMonitorInfoW.argtypes = [wintypes.HMONITOR, ctypes.POINTER(MONITORINFOEXW)]
user32.GetMonitorInfoW.restype = wintypes.BOOL
user32.CreateWindowExW.argtypes = [
    wintypes.DWORD, wintypes.LPCWSTR, wintypes.LPCWSTR, wintypes.DWORD,
    ctypes.c_int, ctypes.c_int, ctypes.c_int, ctypes.c_int,
    wintypes.HWND, wintypes.HMENU, wintypes.HINSTANCE, wintypes.LPVOID,
]
user32.CreateWindowExW.restype = wintypes.HWND
user32.DestroyWindow.argtypes = [wintypes.HWND]
user32.DestroyWindow.restype = wintypes.BOOL
user32.SetForegroundWindow.argtypes = [wintypes.HWND]
user32.SetForegroundWindow.restype = wintypes.BOOL
user32.GetLastActivePopup.argtypes = [wintypes.HWND]
user32.GetLastActivePopup.restype = wintypes.HWND

gdi32.GetObjectW.argtypes = [wintypes.HGDIOBJ, ctypes.c_int, wintypes.LPVOID]
gdi32.GetObjectW.restype = ctypes.c_int
gdi32.GetDIBits.argtypes = [
    wintypes.HDC, wintypes.HBITMAP, wintypes.UINT, wintypes.UINT,
    wintypes.LPVOID, wintypes.LPVOID, wintypes.UINT,
]
gdi32.GetDIBits.restype = ctypes.c_int

shell32.DragQueryFileW.argtypes = [wintypes.HANDLE, wintypes.UINT, wintypes.LPWSTR, wintypes.UINT]
shell32.DragQueryFileW.restype = wintypes.UINT
shell32.SHChangeNotify.argtypes = [ctypes.c_long, wintypes.UINT, wintypes.LPCWSTR, wintypes.LPCWSTR]
shell32.SHChangeNotify.restype = None
shell32.SHGetKnownFolderPath.argtypes = [
    ctypes.POINTER(GUID), wintypes.DWORD, wintypes.HANDLE, ctypes.POINTER(ctypes.c_void_p)
]
shell32.SHGetKnownFolderPath.restype = ctypes.HRESULT
shell32.SHCreateItemFromParsingName.argtypes = [
    wintypes.LPCWSTR, wintypes.LPVOID, ctypes.POINTER(GUID), ctypes.POINTER(ctypes.c_void_p)
]
shell32.SHCreateItemFromParsingName.restype = ctypes.c_long

ole32.CoInitializeEx.argtypes = [wintypes.LPVOID, wintypes.DWORD]
ole32.CoInitializeEx.restype = ctypes.c_long
ole32.CoUninitialize.argtypes = []
ole32.CoUninitialize.restype = None
ole32.CLSIDFromString.argtypes = [wintypes.LPCWSTR, ctypes.POINTER(GUID)]
ole32.CLSIDFromString.restype = ctypes.c_long
ole32.CoCreateInstance.argtypes = [
    ctypes.POINTER(GUID), wintypes.LPVOID, wintypes.DWORD,
    ctypes.POINTER(GUID), ctypes.POINTER(ctypes.c_void_p),
]
ole32.CoCreateInstance.restype = ctypes.c_long
ole32.CoTaskMemFree.argtypes = [wintypes.LPVOID]
ole32.CoTaskMemFree.restype = None

comdlg32.GetSaveFileNameW.argtypes = [ctypes.POINTER(OPENFILENAMEW)]
comdlg32.GetSaveFileNameW.restype = wintypes.BOOL

CF_PNG = user32.RegisterClipboardFormatW("PNG")

# FOLDERID_Desktop = {B4BFCC3A-DB2C-424C-B029-7FE99A87C641}
FOLDERID_DESKTOP = GUID(
    0xB4BFCC3A, 0xDB2C, 0x424C,
    (ctypes.c_ubyte * 8)(0xB0, 0x29, 0x7F, 0xE9, 0x9A, 0x87, 0xC6, 0x41),
)


# ------------------------------------------------------------------------------
# Config Store & Runtime Helpers
# ------------------------------------------------------------------------------
def load_config() -> dict:
    cfg = dict(DEFAULT_CONFIG)
    if CONFIG_FILE.is_file():
        try:
            loaded = json.loads(CONFIG_FILE.read_text(encoding="utf-8-sig"))
            if isinstance(loaded, dict):
                cfg.update(loaded)
        except Exception:
            pass
    try:
        cfg["png_compress_level"] = max(0, min(9, int(cfg.get("png_compress_level", 1))))
    except Exception:
        cfg["png_compress_level"] = 1
    try:
        cfg["seq_digits"] = max(1, min(6, int(cfg.get("seq_digits", 3))))
    except Exception:
        cfg["seq_digits"] = 3
    try:
        cfg["seq_start"] = max(0, int(cfg.get("seq_start", 0)))
    except Exception:
        cfg["seq_start"] = 0

    date_fmt = str(cfg.get("name_date_format", "%Y%m%d") or "%Y%m%d")
    try:
        datetime.datetime.now().strftime(date_fmt)
    except Exception:
        date_fmt = "%Y%m%d"
    cfg["name_date_format"] = date_fmt

    cfg["seq_reset_daily"] = bool(cfg.get("seq_reset_daily", False))
    cfg["raw_png_passthrough"] = bool(cfg.get("raw_png_passthrough", True))
    cfg["rename_copied_files"] = bool(cfg.get("rename_copied_files", False))
    cfg["auto_trim_working_set"] = bool(cfg.get("auto_trim_working_set", True))
    cfg["last_save_dir"] = str(cfg.get("last_save_dir", "") or "")
    return cfg


def save_config_key(key: str, value) -> None:
    try:
        cfg = load_config()
        cfg[key] = value
        tmp = CONFIG_FILE.with_suffix(".json.tmp")
        tmp.write_text(json.dumps(cfg, indent=2, ensure_ascii=False), encoding="utf-8")
        os.replace(str(tmp), str(CONFIG_FILE))
    except Exception:
        pass


def send_toast(text: str, duration: int = 1800, tip_type: str = "info") -> None:
    def _worker():
        payload = json.dumps({
            "text": text,
            "duration": duration,
            "type": tip_type,
        }, ensure_ascii=False).encode("utf-8")
        req = urllib.request.Request(
            f"http://127.0.0.1:{NOTIFICATION_PORT}/toast",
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


def trim_working_set() -> None:
    """Release idle resident pages back to Windows standby memory."""
    try:
        gc.collect()
        kernel32.SetProcessWorkingSetSize(
            kernel32.GetCurrentProcess(),
            ctypes.c_size_t(-1),
            ctypes.c_size_t(-1),
        )
    except Exception:
        pass


def get_real_desktop_path() -> Path:
    p_path = ctypes.c_void_p()
    try:
        hr = shell32.SHGetKnownFolderPath(ctypes.byref(FOLDERID_DESKTOP), 0, None, ctypes.byref(p_path))
        if hr == 0 and p_path.value:
            val = ctypes.wstring_at(p_path.value)
            if val and Path(val).is_dir():
                return Path(val)
    except Exception:
        pass
    finally:
        if p_path.value:
            ole32.CoTaskMemFree(p_path)
    return Path.home() / "Desktop"


def resolve_valid_target_dir(raw_dir: str) -> tuple[Path, bool]:
    """Return (dir_path, used_desktop_fallback)."""
    cleaned = str(raw_dir or "").strip().strip('"')
    if cleaned:
        p = Path(cleaned)
        try:
            if p.is_dir():
                return p, False
        except OSError:
            pass
    return get_real_desktop_path(), True


def get_monitor_work_area(anchor_x: int = 0, anchor_y: int = 0) -> tuple[int, int, tuple[int, int, int, int]]:
    if anchor_x == 0 and anchor_y == 0:
        pt = wintypes.POINT()
        if user32.GetCursorPos(ctypes.byref(pt)):
            anchor_x, anchor_y = pt.x, pt.y
    pt = wintypes.POINT(int(anchor_x), int(anchor_y))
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