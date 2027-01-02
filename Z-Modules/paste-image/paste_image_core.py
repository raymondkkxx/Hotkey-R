# -*- coding: utf-8 -*-
"""
Core clipboard image extraction, lossless PNG conversion/passthrough,
sequential 000-YYYYMMDD naming, native Windows File Explorer Save/Folder dialogs
(IFileSaveDialog / IFileOpenDialog with SetFolder + legacy fallback),
shell notification and memory trimming.
Pure stdlib + Win32 ctypes at idle; Pillow is lazy-imported only when needed.
"""

from __future__ import annotations

import ctypes
from ctypes import wintypes
import datetime
import gc
import io
import json
import os
from pathlib import Path
import re
import shutil
import struct
import threading
import urllib.request
import zlib

# ------------------------------------------------------------------------------
# Paths & Constants
# ------------------------------------------------------------------------------
SCRIPT_DIR = Path(__file__).resolve().parent
CONFIG_FILE = SCRIPT_DIR / "paste_image_config.json"
NOTIFICATION_PORT = 15057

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
IID_SHELL_ITEM = "{43826D1E-E718-42EE-BC55-A1E261C37BFE}"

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
    "rename_copied_files": False,
    "auto_trim_working_set": True,
    "last_save_dir": "",
}

# ------------------------------------------------------------------------------
# Win32 API Declarations (64-bit pointer-safe)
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
# Config & System Helpers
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
        cfg["seq_digits"] = max(1, min(8, int(cfg.get("seq_digits", 3))))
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
    """Ask Windows to trim idle resident pages back to the standby list."""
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


def focus_owner_popup(owner_hwnd: int) -> bool:
    if not owner_hwnd:
        return False
    try:
        popup = user32.GetLastActivePopup(owner_hwnd)
        target = popup if popup else owner_hwnd
        return bool(user32.SetForegroundWindow(target))
    except Exception:
        return False


def notify_shell_created(file_path: Path) -> None:
    try:
        shell32.SHChangeNotify(SHCNE_CREATE, SHCNF_PATHW, str(file_path), None)
    except Exception:
        pass


def notify_shell_dir_updated(dir_path: Path) -> None:
    try:
        shell32.SHChangeNotify(SHCNE_UPDATEDIR, SHCNF_PATHW, str(dir_path), None)
    except Exception:
        pass


# ------------------------------------------------------------------------------
# Sequential Filename Helpers (000-YYYYMMDD) & Atomic Write
# ------------------------------------------------------------------------------
def sanitize_stem(raw_name: str) -> str:
    name = str(raw_name or "").strip()
    if name.lower().endswith(".png"):
        name = name[:-4]
    name = INVALID_FILENAME_RE.sub("_", name).strip(" .")
    return name


def ensure_png_extension(dest: Path) -> Path:
    low_ext = dest.suffix.lower()
    if low_ext == ".png":
        return dest
    if low_ext in IMAGE_EXTENSIONS:
        return dest.with_suffix(".png")
    return Path(f"{dest}.png")


def make_default_stem(
    target_dir: Path | None = None,
    date_format: str = "%Y%m%d",
    seq_digits: int = 3,
    seq_start: int = 0,
    extra_reserved: set[str] | None = None,
) -> str:
    """
    Generate default sequential stem in format 000-YYYYMMDD (e.g. 000-20270103).
    Scans target_dir for existing images matching today's date and returns max_seq + 1.
    """
    date_str = datetime.datetime.now().strftime(date_format or "%Y%m%d")
    digits = max(1, int(seq_digits))
    start_num = max(0, int(seq_start))
    max_seq = start_num - 1
    pat = re.compile(rf"^(\d{{{digits},}})-{re.escape(date_str)}(?:$|[^0-9])")

    if target_dir is not None:
        try:
            if target_dir.is_dir():
                for entry in os.scandir(str(target_dir)):
                    if not entry.is_file():
                        continue
                    stem, ext = os.path.splitext(entry.name)
                    if ext.lower() not in IMAGE_EXTENSIONS:
                        continue
                    m = pat.match(stem)
                    if m:
                        seq = int(m.group(1))
                        if seq > max_seq:
                            max_seq = seq
        except OSError:
            pass

    if extra_reserved:
        for stem in extra_reserved:
            m = pat.match(stem)
            if m:
                seq = int(m.group(1))
                if seq > max_seq:
                    max_seq = seq

    next_seq = max(start_num, max_seq + 1)
    return f"{next_seq:0{digits}d}-{date_str}"


def make_unique_path(target_dir: Path, stem: str, ext: str = ".png") -> Path:
    safe_stem = sanitize_stem(stem) or make_default_stem(target_dir)
    if not ext.startswith("."):
        ext = "." + ext
    candidate = target_dir / f"{safe_stem}{ext}"
    if not candidate.exists():
        return candidate
    idx = 1
    while True:
        candidate = target_dir / f"{safe_stem}_{idx}{ext}"
        if not candidate.exists():
            return candidate
        idx += 1


def atomic_write_bytes(dest: Path, data: bytes) -> None:
    dest.parent.mkdir(parents=True, exist_ok=True)
    tmp = dest.parent / f".{dest.name}.{os.getpid()}.tmp"
    try:
        with open(tmp, "wb") as f:
            f.write(data)
            f.flush()
        os.replace(str(tmp), str(dest))
    except Exception:
        try:
            if tmp.exists():
                tmp.unlink()
        except OSError:
            pass
        raise


def copy_file_atomic(src: Path, dest: Path) -> bool:
    """Lossless byte-exact copy. Returns False if src and dest are identical."""
    try:
        if os.path.normcase(os.path.abspath(str(src))) == os.path.normcase(os.path.abspath(str(dest))):
            return False
    except OSError:
        pass
    dest.parent.mkdir(parents=True, exist_ok=True)
    tmp = dest.parent / f".{dest.name}.{os.getpid()}.tmp"
    try:
        shutil.copy2(str(src), str(tmp))
        os.replace(str(tmp), str(dest))
        return True
    except Exception:
        try:
            if tmp.exists():
                tmp.unlink()
        except OSError:
            pass
        raise


# ------------------------------------------------------------------------------
# Pure-Python Lossless PNG Encoder & DIB/BMP Decoders
# ------------------------------------------------------------------------------
def _png_chunk(chunk_type: bytes, data: bytes) -> bytes:
    crc = zlib.crc32(chunk_type)
    crc = zlib.crc32(data, crc) & 0xFFFFFFFF
    return struct.pack(">I", len(data)) + chunk_type + data + struct.pack(">I", crc)


def get_png_dimensions(png_bytes: bytes) -> tuple[int, int]:
    if len(png_bytes) >= 24 and png_bytes[:8] == PNG_SIGNATURE and png_bytes[12:16] == b"IHDR":
        return struct.unpack(">II", png_bytes[16:24])
    return 0, 0


def _encode_png_raw(width: int, height: int, scanlines: bytes, color_type: int, compress_level: int) -> bytes:
    ihdr = struct.pack(">IIBBBBB", width, height, 8, color_type, 0, 0, 0)
    compressed = zlib.compress(scanlines, level=max(0, min(9, int(compress_level))))
    return PNG_SIGNATURE + _png_chunk(b"IHDR", ihdr) + _png_chunk(b"IDAT", compressed) + _png_chunk(b"IEND", b"")


def _dib_to_png_stdlib(dib_bytes: bytes, compress_level: int) -> tuple[bytes, int, int] | None:
    """
    Fast pure-Python lossless encoder for 24-bit/32-bit BI_RGB and standard 32-bit BI_BITFIELDS DIBs.
    Uses C-level slice assignment in bytearray so even 4K screenshots encode quickly.
    """
    if len(dib_bytes) < 40:
        return None
    bi_size, width, raw_height, _planes, bit_count, compression = struct.unpack_from("<IiiHHI", dib_bytes, 0)
    clr_used = struct.unpack_from("<I", dib_bytes, 32)[0]
    if bi_size < 40 or width <= 0 or raw_height == 0:
        return None

    top_down = raw_height < 0
    height = abs(raw_height)

    a_mask = 0
    if compression == BI_RGB:
        palette_bytes = (clr_used * 4) if clr_used > 0 else 0
        if bit_count <= 8:
            return None
        pixel_offset = bi_size + palette_bytes
    elif compression in (BI_BITFIELDS, BI_ALPHABITFIELDS) and bit_count == 32:
        if bi_size == 40:
            mask_count = 4 if compression == BI_ALPHABITFIELDS else 3
            if len(dib_bytes) < 40 + mask_count * 4:
                return None
            r_mask, g_mask, b_mask = struct.unpack_from("<III", dib_bytes, 40)
            a_mask = struct.unpack_from("<I", dib_bytes, 52)[0] if mask_count == 4 else 0
            pixel_offset = 40 + mask_count * 4 + (clr_used * 4 if clr_used > 0 else 0)
        elif bi_size >= 56:
            r_mask, g_mask, b_mask, a_mask = struct.unpack_from("<IIII", dib_bytes, 40)
            pixel_offset = bi_size + (clr_used * 4 if clr_used > 0 else 0)
        else:
            return None
        if (r_mask, g_mask, b_mask) != (0x00FF0000, 0x0000FF00, 0x000000FF) or a_mask not in (0, 0xFF000000):
            return None
    else:
        return None

    if bit_count not in (24, 32):
        return None

    row_stride = ((width * bit_count + 31) // 32) * 4
    expected_pixels = row_stride * height
    if bi_size >= 124 and len(dib_bytes) >= 120:
        prof_data, prof_size = struct.unpack_from("<II", dib_bytes, 112)
        if prof_data == pixel_offset and prof_size > 0:
            if pixel_offset + prof_size + expected_pixels <= len(dib_bytes):
                pixel_offset += prof_size

    if pixel_offset + expected_pixels > len(dib_bytes):
        return None

    mv = memoryview(dib_bytes)
    row_indices = range(height) if top_down else range(height - 1, -1, -1)

    if bit_count == 24:
        row_px_bytes = width * 3
        scanline_len = 1 + row_px_bytes
        out = bytearray(scanline_len * height)
        for dst_y, src_y in enumerate(row_indices):
            s_off = pixel_offset + src_y * row_stride
            d_off = dst_y * scanline_len
            row_view = mv[s_off : s_off + row_px_bytes]
            out[d_off] = 0
            out[d_off + 1 : d_off + scanline_len : 3] = row_view[2::3]
            out[d_off + 2 : d_off + scanline_len : 3] = row_view[1::3]
            out[d_off + 3 : d_off + scanline_len : 3] = row_view[0::3]
        png_bytes = _encode_png_raw(width, height, bytes(out), color_type=2, compress_level=compress_level)
        return png_bytes, width, height

    has_alpha = False
    if compression == BI_RGB or (compression == BI_BITFIELDS and a_mask == 0xFF000000) or compression == BI_ALPHABITFIELDS:
        zero_row = b"\x00" * width
        row_px_bytes = width * 4
        for src_y in row_indices:
            s_off = pixel_offset + src_y * row_stride
            if bytes(mv[s_off + 3 : s_off + row_px_bytes : 4]) != zero_row:
                has_alpha = True
                break

    row_px_bytes = width * 4
    if has_alpha:
        scanline_len = 1 + width * 4
        out = bytearray(scanline_len * height)
        for dst_y, src_y in enumerate(row_indices):
            s_off = pixel_offset + src_y * row_stride
            d_off = dst_y * scanline_len
            row_view = mv[s_off : s_off + row_px_bytes]
            out[d_off] = 0
            out[d_off + 1 : d_off + scanline_len : 4] = row_view[2::4]
            out[d_off + 2 : d_off + scanline_len : 4] = row_view[1::4]
            out[d_off + 3 : d_off + scanline_len : 4] = row_view[0::4]
            out[d_off + 4 : d_off + scanline_len : 4] = row_view[3::4]
        png_bytes = _encode_png_raw(width, height, bytes(out), color_type=6, compress_level=compress_level)
        return png_bytes, width, height

    scanline_len = 1 + width * 3
    out = bytearray(scanline_len * height)
    for dst_y, src_y in enumerate(row_indices):
        s_off = pixel_offset + src_y * row_stride
        d_off = dst_y * scanline_len
        row_view = mv[s_off : s_off + row_px_bytes]
        out[d_off] = 0
        out[d_off + 1 : d_off + scanline_len : 3] = row_view[2::4]
        out[d_off + 2 : d_off + scanline_len : 3] = row_view[1::4]
        out[d_off + 3 : d_off + scanline_len : 3] = row_view[0::4]
    png_bytes = _encode_png_raw(width, height, bytes(out), color_type=2, compress_level=compress_level)
    return png_bytes, width, height


def _build_bmp_file_bytes(dib_bytes: bytes) -> bytes:
    bi_size = struct.unpack_from("<I", dib_bytes, 0)[0]
    bit_count = struct.unpack_from("<H", dib_bytes, 14)[0]
    compression = struct.unpack_from("<I", dib_bytes, 16)[0]
    clr_used = struct.unpack_from("<I", dib_bytes, 32)[0]

    if clr_used > 0:
        palette_bytes = clr_used * 4
    elif bit_count <= 8:
        palette_bytes = (1 << bit_count) * 4
    elif bi_size == 40 and compression == BI_BITFIELDS:
        palette_bytes = 12
    elif bi_size == 40 and compression == BI_ALPHABITFIELDS:
        palette_bytes = 16
    else:
        palette_bytes = 0

    pixel_offset = 14 + bi_size + palette_bytes
    file_size = 14 + len(dib_bytes)
    bfh = struct.pack("<2sIHHI", b"BM", file_size, 0, 0, pixel_offset)
    return bfh + dib_bytes


def dib_bytes_to_png(dib_bytes: bytes, compress_level: int = 1) -> tuple[bytes, int, int]:
    """Decode CF_DIB / CF_DIBV5 to lossless PNG bytes."""
    fast = _dib_to_png_stdlib(dib_bytes, compress_level)
    if fast is not None:
        return fast

    from PIL import Image

    bmp_bytes = _build_bmp_file_bytes(dib_bytes)
    with Image.open(io.BytesIO(bmp_bytes)) as img:
        img.load()
        icc = img.info.get("icc_profile")
        if img.mode == "RGBA":
            if img.getextrema()[3] == (0, 0):
                img = img.convert("RGB")
        elif img.mode not in ("RGB", "RGBA", "L", "LA"):
            img = img.convert("RGBA" if "A" in img.mode or "transparency" in img.info else "RGB")

        buf = io.BytesIO()
        kwargs = {"format": "PNG", "compress_level": max(0, min(9, int(compress_level)))}
        if icc:
            kwargs["icc_profile"] = icc
        img.save(buf, **kwargs)
        return buf.getvalue(), img.width, img.height


def convert_image_file_to_png_bytes(src: Path, compress_level: int = 1) -> tuple[bytes, int, int]:
    """Convert a non-PNG image file to lossless PNG bytes while preserving orientation & ICC."""
    from PIL import Image, ImageOps

    with Image.open(str(src)) as raw_img:
        raw_img.load()
        img = ImageOps.exif_transpose(raw_img)
        icc = img.info.get("icc_profile") or raw_img.info.get("icc_profile")
        dpi = img.info.get("dpi") or raw_img.info.get("dpi")

        if img.mode in ("RGBA", "LA", "RGB", "L", "I;16", "I;16B", "I;16L", "I;16N"):
            out_img = img
        elif img.mode == "P":
            out_img = img.convert("RGBA" if "transparency" in img.info else "RGB")
        elif "A" in img.mode:
            out_img = img.convert("RGBA")
        else:
            out_img = img.convert("RGB")

        buf = io.BytesIO()
        kwargs = {"format": "PNG", "compress_level": max(0, min(9, int(compress_level)))}
        if icc:
            kwargs["icc_profile"] = icc
        if dpi:
            kwargs["dpi"] = dpi
        out_img.save(buf, **kwargs)
        return buf.getvalue(), out_img.width, out_img.height


# ------------------------------------------------------------------------------
# Clipboard Snapshot Reader
# ------------------------------------------------------------------------------
def _read_global_handle_bytes(h_data: int) -> bytes:
    if not h_data:
        return b""
    size = kernel32.GlobalSize(h_data)
    if size <= 0:
        return b""
    ptr = kernel32.GlobalLock(h_data)
    if not ptr:
        return b""
    try:
        return ctypes.string_at(ptr, size)
    finally:
        kernel32.GlobalUnlock(h_data)


def _read_cf_bitmap_as_dib(h_bmp: int) -> bytes:
    if not h_bmp:
        return b""
    bmp = BITMAP()
    if not gdi32.GetObjectW(h_bmp, ctypes.sizeof(BITMAP), ctypes.byref(bmp)):
        return b""
    w = int(bmp.bmWidth)
    h = abs(int(bmp.bmHeight))
    if w <= 0 or h <= 0:
        return b""

    bih = BITMAPINFOHEADER()
    bih.biSize = ctypes.sizeof(BITMAPINFOHEADER)
    bih.biWidth = w
    bih.biHeight = -h
    bih.biPlanes = 1
    bih.biBitCount = 32
    bih.biCompression = BI_RGB

    pixel_buf = ctypes.create_string_buffer(w * h * 4)
    hdc = user32.GetDC(0)
    try:
        rows = gdi32.GetDIBits(hdc, h_bmp, 0, h, pixel_buf, ctypes.byref(bih), 0)
    finally:
        user32.ReleaseDC(0, hdc)
    if not rows:
        return b""
    return bytes(bih) + pixel_buf.raw


def read_clipboard_payload(compress_level: int = 1, raw_png_passthrough: bool = True) -> dict:
    """
    Snapshot clipboard image content immediately before showing any File Explorer dialog.
    Returns one of:
      {"kind": "files", "paths": [Path, ...]}
      {"kind": "image", "png_bytes": bytes, "width": int, "height": int, "source_fmt": str}
      {"kind": "empty", "reason": str}
    """
    opened = False
    for _ in range(15):
        if user32.OpenClipboard(0):
            opened = True
            break
        kernel32.Sleep(20)

    if not opened:
        return {"kind": "empty", "reason": "剪贴板正被其他程序占用，请稍后重试"}

    raw_png = b""
    dib_bytes = b""
    dib_fmt = ""
    hdrop_paths: list[Path] = []

    try:
        # 1. Check CF_HDROP first (preserves exact source image files)
        if user32.IsClipboardFormatAvailable(CF_HDROP):
            h_drop = user32.GetClipboardData(CF_HDROP)
            if h_drop:
                count = shell32.DragQueryFileW(h_drop, 0xFFFFFFFF, None, 0)
                for i in range(count):
                    needed = shell32.DragQueryFileW(h_drop, i, None, 0)
                    if needed > 0:
                        buf = ctypes.create_unicode_buffer(needed + 1)
                        shell32.DragQueryFileW(h_drop, i, buf, needed + 1)
                        p = Path(buf.value)
                        if p.is_file() and p.suffix.lower() in IMAGE_EXTENSIONS:
                            hdrop_paths.append(p)

        if not hdrop_paths:
            # 2. Prefer registered "PNG" clipboard format (lossless raw PNG stream with alpha)
            if CF_PNG and user32.IsClipboardFormatAvailable(CF_PNG):
                data = _read_global_handle_bytes(user32.GetClipboardData(CF_PNG))
                if data.startswith(PNG_SIGNATURE):
                    raw_png = data

            # 3. Fallback to CF_DIBV5 -> CF_DIB
            if not raw_png and user32.IsClipboardFormatAvailable(CF_DIBV5):
                dib_bytes = _read_global_handle_bytes(user32.GetClipboardData(CF_DIBV5))
                if len(dib_bytes) >= 40:
                    dib_fmt = "CF_DIBV5"

            if not raw_png and not dib_bytes and user32.IsClipboardFormatAvailable(CF_DIB):
                dib_bytes = _read_global_handle_bytes(user32.GetClipboardData(CF_DIB))
                if len(dib_bytes) >= 40:
                    dib_fmt = "CF_DIB"

            # 4. Last resort: CF_BITMAP handle read via GetDIBits
            if not raw_png and not dib_bytes and user32.IsClipboardFormatAvailable(CF_BITMAP):
                bmp_dib = _read_cf_bitmap_as_dib(user32.GetClipboardData(CF_BITMAP))
                if len(bmp_dib) >= 40:
                    dib_bytes = bmp_dib
                    dib_fmt = "CF_BITMAP"
    finally:
        user32.CloseClipboard()

    if hdrop_paths:
        return {"kind": "files", "paths": hdrop_paths}

    if raw_png:
        w, h = get_png_dimensions(raw_png)
        if raw_png_passthrough:
            return {"kind": "image", "png_bytes": raw_png, "width": w, "height": h, "source_fmt": "PNG"}
        try:
            from PIL import Image

            with Image.open(io.BytesIO(raw_png)) as im:
                im.load()
                icc = im.info.get("icc_profile")
                out = io.BytesIO()
                kwargs = {"format": "PNG", "compress_level": max(0, min(9, int(compress_level)))}
                if icc:
                    kwargs["icc_profile"] = icc
                im.save(out, **kwargs)
                return {
                    "kind": "image",
                    "png_bytes": out.getvalue(),
                    "width": im.width,
                    "height": im.height,
                    "source_fmt": "PNG",
                }
        except Exception:
            return {"kind": "image", "png_bytes": raw_png, "width": w, "height": h, "source_fmt": "PNG"}

    if dib_bytes:
        try:
            png_bytes, w, h = dib_bytes_to_png(dib_bytes, compress_level=compress_level)
            return {"kind": "image", "png_bytes": png_bytes, "width": w, "height": h, "source_fmt": dib_fmt}
        except Exception as exc:
            return {"kind": "empty", "reason": f"解析剪贴板图片失败: {exc}"}

    return {"kind": "empty", "reason": "剪贴板中没有有效图片或图片文件"}


def save_image_file_as_png(
    src: Path,
    dest: Path,
    compress_level: int = 1,
    raw_png_passthrough: bool = True,
) -> tuple[bool, str]:
    """
    Save an existing image file to dest as lossless PNG.
    Returns (wrote_new_or_overwrote, status_note).
    """
    if src.suffix.lower() == ".png" and raw_png_passthrough:
        copied = copy_file_atomic(src, dest)
        if not copied:
            return False, "源文件与目标路径相同，已保留原文件"
        notify_shell_created(dest)
        return True, f"已保存原画质 PNG: {dest.name}"

    png_bytes, _w, _h = convert_image_file_to_png_bytes(src, compress_level=compress_level)
    atomic_write_bytes(dest, png_bytes)
    notify_shell_created(dest)
    return True, f"已无损转为 PNG: {dest.name}"


# ------------------------------------------------------------------------------
# Native Windows File Explorer Dialogs (IFileSaveDialog / IFileOpenDialog)
# ------------------------------------------------------------------------------
def _guid_from_str(guid_str: str) -> GUID:
    g = GUID()
    hr = ole32.CLSIDFromString(guid_str, ctypes.byref(g))
    if hr != 0:
        raise OSError(f"CLSIDFromString failed for {guid_str}: 0x{hr & 0xFFFFFFFF:08X}")
    return g


def _com_call(obj_addr: int, vtbl_index: int, restype, argtypes, *args):
    ptr = ctypes.c_void_p(obj_addr)
    vtbl = ctypes.cast(ptr, ctypes.POINTER(ctypes.POINTER(ctypes.c_void_p))).contents
    fn_type = ctypes.WINFUNCTYPE(restype, ctypes.c_void_p, *argtypes)
    return fn_type(vtbl[vtbl_index])(ptr, *args)


def _com_release(obj_addr: int) -> None:
    if obj_addr:
        try:
            _com_call(obj_addr, 2, ctypes.c_ulong, [])
        except Exception:
            pass


def _create_dialog_owner(anchor_x: int = 0, anchor_y: int = 0) -> int:
    """Create a hidden topmost owner centered on the target monitor."""
    _ax, _ay, (wL, wT, wR, wB) = get_monitor_work_area(anchor_x, anchor_y)
    cx = (wL + wR) // 2
    cy = (wT + wB) // 2
    owner_hwnd = user32.CreateWindowExW(
        WS_EX_TOPMOST | WS_EX_TOOLWINDOW,
        "STATIC", "", WS_POPUP,
        int(cx), int(cy), 0, 0,
        None, None, None, None,
    )
    if owner_hwnd:
        user32.SetForegroundWindow(owner_hwnd)
    return int(owner_hwnd or 0)


def _show_ifiledialog_save_png(
    initial_dir: Path,
    default_filename: str,
    title: str,
    anchor_x: int = 0,
    anchor_y: int = 0,
    on_owner_created=None,
) -> tuple[bool, Path | None]:
    """
    Returns (com_succeeded, chosen_path_or_none).
    Uses SetFolder() so Windows always opens the exact requested directory.
    """
    hr_init = ole32.CoInitializeEx(None, COINIT_APARTMENTTHREADED)
    need_uninit = hr_init in (0, 1)
    p_dlg = ctypes.c_void_p()
    owner_hwnd = 0
    try:
        clsid = _guid_from_str(CLSID_FILE_SAVE_DIALOG)
        iid = _guid_from_str(IID_FILE_SAVE_DIALOG)
        hr = ole32.CoCreateInstance(
            ctypes.byref(clsid), None, CLSCTX_INPROC_SERVER, ctypes.byref(iid), ctypes.byref(p_dlg)
        )
        if hr != 0 or not p_dlg.value:
            return False, None

        dlg = p_dlg.value
        opts = wintypes.DWORD(0)
        if _com_call(dlg, 10, ctypes.c_long, [ctypes.POINTER(wintypes.DWORD)], ctypes.byref(opts)) == 0:
            new_opts = opts.value | FOS_OVERWRITEPROMPT | FOS_FORCEFILESYSTEM | FOS_PATHMUSTEXIST | FOS_NOCHANGEDIR
            _com_call(dlg, 9, ctypes.c_long, [wintypes.DWORD], new_opts)

        specs = (COMDLG_FILTERSPEC * 2)(
            COMDLG_FILTERSPEC("PNG 图片 (*.png)", "*.png"),
            COMDLG_FILTERSPEC("所有文件 (*.*)", "*.*"),
        )
        _com_call(dlg, 4, ctypes.c_long, [wintypes.UINT, ctypes.POINTER(COMDLG_FILTERSPEC)], 2, specs)
        _com_call(dlg, 5, ctypes.c_long, [wintypes.UINT], 1)
        _com_call(dlg, 22, ctypes.c_long, [wintypes.LPCWSTR], "png")
        _com_call(dlg, 17, ctypes.c_long, [wintypes.LPCWSTR], title)

        clean_name = sanitize_stem(default_filename) or make_default_stem(initial_dir)
        _com_call(dlg, 15, ctypes.c_long, [wintypes.LPCWSTR], f"{clean_name}.png")

        folder_to_open = initial_dir if initial_dir.is_dir() else get_real_desktop_path()
        p_folder = ctypes.c_void_p()
        iid_item = _guid_from_str(IID_SHELL_ITEM)
        if shell32.SHCreateItemFromParsingName(
            str(folder_to_open), None, ctypes.byref(iid_item), ctypes.byref(p_folder)
        ) == 0 and p_folder.value:
            try:
                _com_call(dlg, 12, ctypes.c_long, [ctypes.c_void_p], p_folder)  # SetFolder
            finally:
                _com_release(p_folder.value)

        owner_hwnd = _create_dialog_owner(anchor_x, anchor_y)
        if on_owner_created is not None:
            on_owner_created(owner_hwnd)

        hr_show = _com_call(dlg, 3, ctypes.c_long, [wintypes.HWND], owner_hwnd)
        if hr_show != 0:
            # User clicked Cancel / closed dialog (ERROR_CANCELLED = 0x800704C7)
            return True, None

        p_res = ctypes.c_void_p()
        if _com_call(dlg, 20, ctypes.c_long, [ctypes.POINTER(ctypes.c_void_p)], ctypes.byref(p_res)) == 0 and p_res.value:
            try:
                p_name = ctypes.c_void_p()
                if _com_call(
                    p_res.value, 5, ctypes.c_long,
                    [wintypes.DWORD, ctypes.POINTER(ctypes.c_void_p)],
                    SIGDN_FILESYSPATH, ctypes.byref(p_name),
                ) == 0 and p_name.value:
                    try:
                        chosen = ctypes.wstring_at(p_name.value).strip()
                        if chosen:
                            return True, ensure_png_extension(Path(chosen))
                    finally:
                        ole32.CoTaskMemFree(p_name.value)
            finally:
                _com_release(p_res.value)

        return True, None
    except Exception:
        return False, None
    finally:
        if on_owner_created is not None:
            on_owner_created(0)
        if owner_hwnd:
            user32.DestroyWindow(owner_hwnd)
        if p_dlg.value:
            _com_release(p_dlg.value)
        if need_uninit:
            ole32.CoUninitialize()


def _show_legacy_save_png_dialog(
    initial_dir: Path,
    default_filename: str,
    title: str,
    anchor_x: int = 0,
    anchor_y: int = 0,
    on_owner_created=None,
) -> Path | None:
    clean_name = sanitize_stem(default_filename) or make_default_stem(initial_dir)
    init_file = f"{clean_name}.png"
    file_buf = ctypes.create_unicode_buffer(init_file, 32768)
    filter_buf = ctypes.create_unicode_buffer("PNG 图片 (*.png)\0*.png\0所有文件 (*.*)\0*.*\0\0")

    owner_hwnd = _create_dialog_owner(anchor_x, anchor_y)
    if on_owner_created is not None:
        on_owner_created(owner_hwnd)
    try:
        ofn = OPENFILENAMEW()
        ofn.lStructSize = ctypes.sizeof(OPENFILENAMEW)
        ofn.hwndOwner = owner_hwnd
        ofn.lpstrFilter = ctypes.cast(filter_buf, wintypes.LPWSTR)
        ofn.nFilterIndex = 1
        ofn.lpstrFile = ctypes.cast(file_buf, wintypes.LPWSTR)
        ofn.nMaxFile = len(file_buf)
        ofn.lpstrInitialDir = str(initial_dir) if initial_dir.is_dir() else str(get_real_desktop_path())
        ofn.lpstrTitle = title
        ofn.Flags = OFN_OVERWRITEPROMPT | OFN_NOCHANGEDIR | OFN_PATHMUSTEXIST | OFN_EXPLORER
        ofn.lpstrDefExt = "png"

        if not comdlg32.GetSaveFileNameW(ctypes.byref(ofn)):
            return None
        chosen = file_buf.value.strip()
        if not chosen:
            return None
        return ensure_png_extension(Path(chosen))
    finally:
        if on_owner_created is not None:
            on_owner_created(0)
        if owner_hwnd:
            user32.DestroyWindow(owner_hwnd)


def show_native_save_png_dialog(
    initial_dir: Path,
    default_filename: str,
    anchor_x: int = 0,
    anchor_y: int = 0,
    title: str = "保存无损 PNG 图片",
    on_owner_created=None,
) -> Path | None:
    """Open native Windows File Explorer Save As dialog, strictly honoring initial_dir."""
    ok, chosen = _show_ifiledialog_save_png(
        initial_dir=initial_dir,
        default_filename=default_filename,
        title=title,
        anchor_x=anchor_x,
        anchor_y=anchor_y,
        on_owner_created=on_owner_created,
    )
    if ok:
        return chosen
    return _show_legacy_save_png_dialog(
        initial_dir=initial_dir,
        default_filename=default_filename,
        title=title,
        anchor_x=anchor_x,
        anchor_y=anchor_y,
        on_owner_created=on_owner_created,
    )


def _show_ifiledialog_pick_folder(
    initial_dir: Path,
    title: str,
    anchor_x: int = 0,
    anchor_y: int = 0,
    on_owner_created=None,
) -> tuple[bool, Path | None]:
    hr_init = ole32.CoInitializeEx(None, COINIT_APARTMENTTHREADED)
    need_uninit = hr_init in (0, 1)
    p_dlg = ctypes.c_void_p()
    owner_hwnd = 0
    try:
        clsid = _guid_from_str(CLSID_FILE_OPEN_DIALOG)
        iid = _guid_from_str(IID_FILE_OPEN_DIALOG)
        hr = ole32.CoCreateInstance(
            ctypes.byref(clsid), None, CLSCTX_INPROC_SERVER, ctypes.byref(iid), ctypes.byref(p_dlg)
        )
        if hr != 0 or not p_dlg.value:
            return False, None

        dlg = p_dlg.value
        opts = wintypes.DWORD(0)
        if _com_call(dlg, 10, ctypes.c_long, [ctypes.POINTER(wintypes.DWORD)], ctypes.byref(opts)) == 0:
            new_opts = opts.value | FOS_PICKFOLDERS | FOS_FORCEFILESYSTEM | FOS_PATHMUSTEXIST | FOS_NOCHANGEDIR
            _com_call(dlg, 9, ctypes.c_long, [wintypes.DWORD], new_opts)

        _com_call(dlg, 17, ctypes.c_long, [wintypes.LPCWSTR], title)

        folder_to_open = initial_dir if initial_dir.is_dir() else get_real_desktop_path()
        p_folder = ctypes.c_void_p()
        iid_item = _guid_from_str(IID_SHELL_ITEM)
        if shell32.SHCreateItemFromParsingName(
            str(folder_to_open), None, ctypes.byref(iid_item), ctypes.byref(p_folder)
        ) == 0 and p_folder.value:
            try:
                _com_call(dlg, 12, ctypes.c_long, [ctypes.c_void_p], p_folder)
            finally:
                _com_release(p_folder.value)

        owner_hwnd = _create_dialog_owner(anchor_x, anchor_y)
        if on_owner_created is not None:
            on_owner_created(owner_hwnd)

        hr_show = _com_call(dlg, 3, ctypes.c_long, [wintypes.HWND], owner_hwnd)
        if hr_show != 0:
            return True, None

        p_res = ctypes.c_void_p()
        if _com_call(dlg, 20, ctypes.c_long, [ctypes.POINTER(ctypes.c_void_p)], ctypes.byref(p_res)) == 0 and p_res.value:
            try:
                p_name = ctypes.c_void_p()
                if _com_call(
                    p_res.value, 5, ctypes.c_long,
                    [wintypes.DWORD, ctypes.POINTER(ctypes.c_void_p)],
                    SIGDN_FILESYSPATH, ctypes.byref(p_name),
                ) == 0 and p_name.value:
                    try:
                        chosen = ctypes.wstring_at(p_name.value).strip()
                        if chosen:
                            return True, Path(chosen)
                    finally:
                        ole32.CoTaskMemFree(p_name.value)
            finally:
                _com_release(p_res.value)

        return True, None
    except Exception:
        return False, None
    finally:
        if on_owner_created is not None:
            on_owner_created(0)
        if owner_hwnd:
            user32.DestroyWindow(owner_hwnd)
        if p_dlg.value:
            _com_release(p_dlg.value)
        if need_uninit:
            ole32.CoUninitialize()


def show_native_pick_folder_dialog(
    initial_dir: Path,
    title: str = "选择批量保存 PNG 的目标文件夹",
    anchor_x: int = 0,
    anchor_y: int = 0,
    on_owner_created=None,
) -> Path | None:
    """Open native Windows File Explorer folder picker, falling back to tkinter only if COM fails."""
    ok, chosen = _show_ifiledialog_pick_folder(
        initial_dir=initial_dir,
        title=title,
        anchor_x=anchor_x,
        anchor_y=anchor_y,
        on_owner_created=on_owner_created,
    )
    if ok:
        return chosen

    import tkinter as tk
    from tkinter import filedialog

    root = tk.Tk()
    root.withdraw()
    root.attributes("-topmost", True)
    try:
        picked = filedialog.askdirectory(
            parent=root,
            title=title,
            initialdir=str(initial_dir) if initial_dir.is_dir() else str(get_real_desktop_path()),
            mustexist=True,
        )
        return Path(picked) if picked else None
    finally:
        try:
            root.destroy()
        except Exception:
            pass