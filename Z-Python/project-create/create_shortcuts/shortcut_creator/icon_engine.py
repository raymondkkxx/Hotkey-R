# -*- coding: utf-8 -*-
"""
Dual-Track Icon Storage & PE Resource Injection Engine:
  Track A (Hotkey-R Rule):
    When target_path OR any destination folder is inside Hotkey-R, store standalone
    multi-resolution .ico files in <Hotkey-R>\\Z-Resources\\shortcuts\\shortcuts-icon.
  Track B (System-Mimicking PE DLL Repository):
    For all other locations, inject deduplicated RT_GROUP_ICON + RT_ICON resources
    into %LOCALAPPDATA%\\ShortcutCreator\\IconLibrary.dll using native Win32 APIs.
"""

import io
import os
import json
import time
import shutil
import struct
import hashlib
import winreg
import ctypes
from ctypes import wintypes
from pathlib import Path
from typing import Tuple, Optional, List
from PIL import Image

from .config import (
    SYSTEM_STORE_DIR,
    SYSTEM_ICON_DLL_PATH,
    SYSTEM_ICON_INDEX_PATH,
    find_hotkey_r_root,
    get_hotkey_r_icon_dir,
    should_use_hotkey_r_icon_cache,
)
from .path_resolver import is_virtual_or_cloud_path, get_safe_base_name

# ------------------------------------------------------------------------------
# Win32 Resource Update & Icon Extraction APIs (64-bit pointer-safe signatures)
# ------------------------------------------------------------------------------
kernel32 = ctypes.WinDLL("kernel32", use_last_error=True)
user32 = ctypes.WinDLL("user32", use_last_error=True)
gdi32 = ctypes.WinDLL("gdi32", use_last_error=True)
shell32 = ctypes.WinDLL("shell32", use_last_error=True)

RT_ICON = 3
RT_GROUP_ICON = 14
LANG_NEUTRAL = 0x0000
FILE_ATTRIBUTE_READONLY = 0x01
FILE_ATTRIBUTE_HIDDEN = 0x02
FILE_ATTRIBUTE_SYSTEM = 0x04
FILE_ATTRIBUTE_NORMAL = 0x80
INVALID_FILE_ATTRIBUTES = 0xFFFFFFFF

kernel32.BeginUpdateResourceW.argtypes = [wintypes.LPCWSTR, wintypes.BOOL]
kernel32.BeginUpdateResourceW.restype = wintypes.HANDLE

kernel32.UpdateResourceW.argtypes = [
    wintypes.HANDLE,
    wintypes.LPCWSTR,
    wintypes.LPCWSTR,
    wintypes.WORD,
    wintypes.LPVOID,
    wintypes.DWORD,
]
kernel32.UpdateResourceW.restype = wintypes.BOOL

kernel32.EndUpdateResourceW.argtypes = [wintypes.HANDLE, wintypes.BOOL]
kernel32.EndUpdateResourceW.restype = wintypes.BOOL

kernel32.GetFileAttributesW.argtypes = [wintypes.LPCWSTR]
kernel32.GetFileAttributesW.restype = wintypes.DWORD

kernel32.SetFileAttributesW.argtypes = [wintypes.LPCWSTR, wintypes.DWORD]
kernel32.SetFileAttributesW.restype = wintypes.BOOL

shell32.ExtractIconExW.argtypes = [
    wintypes.LPCWSTR,
    ctypes.c_int,
    ctypes.POINTER(wintypes.HICON),
    ctypes.POINTER(wintypes.HICON),
    wintypes.UINT,
]
shell32.ExtractIconExW.restype = wintypes.UINT

user32.DestroyIcon.argtypes = [wintypes.HICON]
user32.DestroyIcon.restype = wintypes.BOOL

_LANCZOS = getattr(getattr(Image, "Resampling", Image), "LANCZOS", 1)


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


user32.GetIconInfo.argtypes = [wintypes.HICON, ctypes.POINTER(ICONINFO)]
user32.GetIconInfo.restype = wintypes.BOOL
user32.GetDC.argtypes = [wintypes.HWND]
user32.GetDC.restype = wintypes.HDC
user32.ReleaseDC.argtypes = [wintypes.HWND, wintypes.HDC]
user32.ReleaseDC.restype = ctypes.c_int
gdi32.GetObjectW.argtypes = [wintypes.HGDIOBJ, ctypes.c_int, wintypes.LPVOID]
gdi32.GetObjectW.restype = ctypes.c_int
gdi32.GetDIBits.argtypes = [
    wintypes.HDC,
    wintypes.HBITMAP,
    wintypes.UINT,
    wintypes.UINT,
    wintypes.LPVOID,
    ctypes.POINTER(BITMAPINFOHEADER),
    wintypes.UINT,
]
gdi32.GetDIBits.restype = ctypes.c_int
gdi32.DeleteObject.argtypes = [wintypes.HGDIOBJ]
gdi32.DeleteObject.restype = wintypes.BOOL


def _make_int_resource(res_id: int) -> wintypes.LPCWSTR:
    return ctypes.cast(ctypes.c_void_p(res_id & 0xFFFF), wintypes.LPCWSTR)


def _set_hidden_attribute(path: Path) -> None:
    try:
        kernel32.SetFileAttributesW(str(path), FILE_ATTRIBUTE_HIDDEN)
    except Exception:
        pass


def _clear_restrictive_attributes(path: Path) -> None:
    """Clear HIDDEN / READONLY / SYSTEM attributes before writing or Win32 resource updates."""
    if not path.exists():
        return
    try:
        attrs = kernel32.GetFileAttributesW(str(path))
        if attrs != INVALID_FILE_ATTRIBUTES:
            cleaned = attrs & ~(FILE_ATTRIBUTE_READONLY | FILE_ATTRIBUTE_HIDDEN | FILE_ATTRIBUTE_SYSTEM)
            if cleaned == 0:
                cleaned = FILE_ATTRIBUTE_NORMAL
            if cleaned != attrs:
                kernel32.SetFileAttributesW(str(path), cleaned)
    except Exception:
        pass


# ------------------------------------------------------------------------------
# 1. Minimal Valid PE32+ Resource-Only DLL Generator
# ------------------------------------------------------------------------------
def _build_minimal_pe32plus_resource_dll() -> bytes:
    """
    Construct a 1024-byte (2-sector) spec-compliant PE32+ resource-only DLL
    containing an empty .rsrc section so Win32 BeginUpdateResourceW can
    natively inject RT_ICON and RT_GROUP_ICON entries.
    """
    buf = bytearray(0x400)  # 0x200 headers + 0x200 .rsrc raw data

    # DOS Header (e_magic = "MZ", e_lfanew = 0x80)
    struct.pack_into("<H", buf, 0x00, 0x5A4D)
    struct.pack_into("<I", buf, 0x3C, 0x80)

    # PE Signature ("PE\0\0") at 0x80
    struct.pack_into("<I", buf, 0x80, 0x00004550)

    # COFF File Header at 0x84 (20 bytes)
    struct.pack_into("<HHIIIHH", buf, 0x84, 0x8664, 1, 0, 0, 0, 0x00F0, 0x2022)

    # Optional Header (PE32+, Magic = 0x020B) at 0x98 (240 bytes)
    opt = 0x98
    struct.pack_into("<HBB", buf, opt, 0x020B, 14, 0)
    struct.pack_into("<I", buf, opt + 0x10, 0)
    struct.pack_into("<Q", buf, opt + 0x18, 0x180000000)
    struct.pack_into("<II", buf, opt + 0x20, 0x1000, 0x200)
    struct.pack_into("<HHHH", buf, opt + 0x28, 6, 0, 0, 0)
    struct.pack_into("<HH", buf, opt + 0x30, 6, 0)
    struct.pack_into("<II", buf, opt + 0x38, 0x2000, 0x200)
    struct.pack_into("<HH", buf, opt + 0x44, 2, 0x0160)
    struct.pack_into("<QQQQ", buf, opt + 0x48, 0x100000, 0x1000, 0x100000, 0x1000)
    struct.pack_into("<II", buf, opt + 0x68, 0, 16)

    # DataDirectory[2] = Resource Table
    struct.pack_into("<II", buf, opt + 0x80, 0x1000, 0x10)

    # Section Header ".rsrc" at 0x188 (40 bytes)
    sec = 0x188
    buf[sec : sec + 5] = b".rsrc"
    struct.pack_into(
        "<IIIIIIHHI",
        buf,
        sec + 8,
        0x10,
        0x1000,
        0x200,
        0x200,
        0,
        0,
        0,
        0,
        0x40000040,
    )

    return bytes(buf)


def ensure_system_icon_dll() -> Path:
    """Create and validate %LOCALAPPDATA%\\ShortcutCreator\\IconLibrary.dll if missing."""
    SYSTEM_STORE_DIR.mkdir(parents=True, exist_ok=True)
    if not SYSTEM_ICON_DLL_PATH.exists() or SYSTEM_ICON_DLL_PATH.stat().st_size < 0x400:
        _clear_restrictive_attributes(SYSTEM_ICON_DLL_PATH)
        SYSTEM_ICON_DLL_PATH.write_bytes(_build_minimal_pe32plus_resource_dll())
        _set_hidden_attribute(SYSTEM_ICON_DLL_PATH)
    return SYSTEM_ICON_DLL_PATH


# ------------------------------------------------------------------------------
# 2. Image -> Multi-Resolution Standard ICO Conversion
# ------------------------------------------------------------------------------
def image_to_ico_bytes(source_image_path: str) -> bytes:
    """
    Convert PNG/JPG/JPEG/BMP/WEBP or existing ICO into a normalized multi-resolution
    Windows .ico byte stream (256, 128, 64, 48, 32, 16).
    """
    ext = os.path.splitext(source_image_path)[1].lower()
    if ext == ".ico":
        with open(source_image_path, "rb") as f:
            raw = f.read()
        if len(raw) >= 22:
            reserved, res_type, count = struct.unpack_from("<HHH", raw, 0)
            if reserved == 0 and res_type == 1 and count >= 1:
                return raw

    with Image.open(source_image_path) as img:
        img = img.convert("RGBA")
        max_dim = max(img.size)
        padded = Image.new("RGBA", (max_dim, max_dim), (0, 0, 0, 0))
        offset = ((max_dim - img.width) // 2, (max_dim - img.height) // 2)
        padded.paste(img, offset)

        resolutions = [
            (256, 256),
            (128, 128),
            (64, 64),
            (48, 48),
            (32, 32),
            (16, 16),
        ]
        bio = io.BytesIO()
        padded.save(bio, format="ICO", sizes=resolutions)
        return bio.getvalue()


# ------------------------------------------------------------------------------
# 3. Track B: Inject ICO Bytes into IconLibrary.dll (Deduplicated by SHA-256)
# ------------------------------------------------------------------------------
def _load_dll_index_db() -> dict:
    if SYSTEM_ICON_INDEX_PATH.exists():
        try:
            data = json.loads(SYSTEM_ICON_INDEX_PATH.read_text(encoding="utf-8"))
            if isinstance(data, dict) and "items" in data:
                return data
        except Exception:
            pass
    return {"next_group_id": 1, "next_icon_id": 1, "items": {}}


def _save_dll_index_db(db: dict) -> None:
    SYSTEM_STORE_DIR.mkdir(parents=True, exist_ok=True)
    _clear_restrictive_attributes(SYSTEM_ICON_INDEX_PATH)
    SYSTEM_ICON_INDEX_PATH.write_text(
        json.dumps(db, indent=2, ensure_ascii=False),
        encoding="utf-8",
    )
    _set_hidden_attribute(SYSTEM_ICON_INDEX_PATH)


def inject_ico_into_system_dll(ico_bytes: bytes) -> Tuple[str, int]:
    """
    Inject an .ico binary stream into IconLibrary.dll as RT_GROUP_ICON + RT_ICON.
    Returns: (str(SYSTEM_ICON_DLL_PATH), zero_based_icon_index)
    """
    dll_path = ensure_system_icon_dll()
    digest = hashlib.sha256(ico_bytes).hexdigest()

    db = _load_dll_index_db()
    items = db.setdefault("items", {})
    if digest in items:
        rec = items[digest]
        return str(dll_path), int(rec["zero_index"])

    reserved, res_type, count = struct.unpack_from("<HHH", ico_bytes, 0)
    if reserved != 0 or res_type != 1 or count < 1:
        raise ValueError("Invalid ICO header structure")

    group_id = int(db.get("next_group_id", 1))
    next_icon_id = int(db.get("next_icon_id", 1))

    grp_header = bytearray(struct.pack("<HHH", 0, 1, count))
    icon_payloads: List[Tuple[int, bytes]] = []

    for i in range(count):
        entry_offset = 6 + i * 16
        (
            b_width,
            b_height,
            b_color_count,
            b_reserved,
            w_planes,
            w_bit_count,
            dw_bytes_in_res,
            dw_image_offset,
        ) = struct.unpack_from("<BBBBHHII", ico_bytes, entry_offset)

        if w_planes == 0:
            w_planes = 1
        if w_bit_count == 0:
            w_bit_count = 32

        frame_blob = ico_bytes[dw_image_offset : dw_image_offset + dw_bytes_in_res]
        if len(frame_blob) != dw_bytes_in_res:
            raise ValueError("Corrupted ICO frame slice")

        cur_icon_id = next_icon_id
        next_icon_id += 1
        icon_payloads.append((cur_icon_id, frame_blob))

        grp_header.extend(
            struct.pack(
                "<BBBBHHIH",
                b_width,
                b_height,
                b_color_count,
                b_reserved,
                w_planes,
                w_bit_count,
                dw_bytes_in_res,
                cur_icon_id,
            )
        )

    # Clear HIDDEN/READONLY/SYSTEM attributes; Windows BeginUpdateResourceW rejects hidden/read-only files.
    _clear_restrictive_attributes(dll_path)

    h_update = None
    last_err = 0
    for _ in range(3):
        h_update = kernel32.BeginUpdateResourceW(str(dll_path), False)
        if h_update:
            break
        last_err = ctypes.get_last_error()
        if last_err in (5, 32):  # ERROR_ACCESS_DENIED / ERROR_SHARING_VIOLATION
            time.sleep(0.1)
            continue
        break

    if not h_update:
        _set_hidden_attribute(dll_path)
        raise OSError(f"BeginUpdateResourceW failed (Win32 error {last_err})")

    discard = True
    try:
        for icon_id, blob in icon_payloads:
            raw_buf = ctypes.create_string_buffer(blob, len(blob))
            ok = kernel32.UpdateResourceW(
                h_update,
                _make_int_resource(RT_ICON),
                _make_int_resource(icon_id),
                LANG_NEUTRAL,
                raw_buf,
                len(blob),
            )
            if not ok:
                err = ctypes.get_last_error()
                raise OSError(f"UpdateResourceW(RT_ICON={icon_id}) failed (Win32 error {err})")

        grp_buf = ctypes.create_string_buffer(bytes(grp_header), len(grp_header))
        ok_grp = kernel32.UpdateResourceW(
            h_update,
            _make_int_resource(RT_GROUP_ICON),
            _make_int_resource(group_id),
            LANG_NEUTRAL,
            grp_buf,
            len(grp_header),
        )
        if not ok_grp:
            err = ctypes.get_last_error()
            raise OSError(f"UpdateResourceW(RT_GROUP_ICON={group_id}) failed (Win32 error {err})")

        discard = False
    finally:
        end_ok = kernel32.EndUpdateResourceW(h_update, discard)
        _set_hidden_attribute(dll_path)
        if not discard and not end_ok:
            err = ctypes.get_last_error()
            raise OSError(f"EndUpdateResourceW failed (Win32 error {err})")

    zero_index = group_id - 1
    items[digest] = {
        "group_id": group_id,
        "zero_index": zero_index,
        "frames": count,
    }
    db["next_group_id"] = group_id + 1
    db["next_icon_id"] = next_icon_id
    _save_dll_index_db(db)

    return str(dll_path), zero_index


# ------------------------------------------------------------------------------
# 4. Track A: Store Standalone .ico in Hotkey-R\Z-Resources\shortcuts\shortcuts-icon
# ------------------------------------------------------------------------------
def store_ico_in_hotkey_r(
    source_image_path: str,
    ico_bytes: bytes,
    base_name: str,
    hotkey_r_root: Path,
) -> Tuple[str, int]:
    """
    Save standalone multi-resolution .ico into:
      <Hotkey-R>\\Z-Resources\\shortcuts\\shortcuts-icon
    If source_image_path is already an .ico inside that directory, reuse it directly.
    """
    icon_dir = get_hotkey_r_icon_dir(hotkey_r_root)
    icon_dir.mkdir(parents=True, exist_ok=True)

    src_path = Path(source_image_path)
    try:
        if (
            src_path.suffix.lower() == ".ico"
            and src_path.exists()
            and os.path.normcase(os.path.abspath(str(src_path.parent)))
            == os.path.normcase(os.path.abspath(str(icon_dir)))
        ):
            return str(src_path.resolve()), 0
    except Exception:
        pass

    short_hash = hashlib.sha256(ico_bytes).hexdigest()[:8]
    safe_stem = get_safe_base_name(base_name, is_dir=False) or "icon"
    dest_ico = icon_dir / f"{safe_stem}_{short_hash}.ico"

    if not dest_ico.exists():
        if src_path.suffix.lower() == ".ico" and src_path.exists():
            shutil.copy2(str(src_path), str(dest_ico))
        else:
            dest_ico.write_bytes(ico_bytes)

    return str(dest_ico.resolve()), 0


# ------------------------------------------------------------------------------
# 5. Unified Entrypoints: Default Icon Resolution, Custom Icon Routing & Preview
# ------------------------------------------------------------------------------
def resolve_default_icon(target_path: str, is_dir: bool = False) -> Tuple[str, int]:
    """
    Resolve Windows default icon (icon_path, icon_index) without forcing cloud
    drives (CloudDrive2 / WinFsp) to download remote executables.
    """
    sys_root = os.environ.get("SystemRoot", r"C:\Windows")
    default_doc_icon = (os.path.join(sys_root, r"System32\shell32.dll"), 0)
    default_exe_icon = (os.path.join(sys_root, r"System32\shell32.dll"), 2)
    folder_icon = (os.path.join(sys_root, r"System32\shell32.dll"), 3)

    if is_dir:
        return folder_icon

    ext = os.path.splitext(target_path)[1].lower()
    if ext in (".exe", ".ico"):
        if is_virtual_or_cloud_path(target_path):
            return default_exe_icon
        return (target_path, 0)

    if ext:
        try:
            with winreg.OpenKey(winreg.HKEY_CLASSES_ROOT, ext) as key:
                prog_id, _ = winreg.QueryValueEx(key, "")
            if prog_id:
                with winreg.OpenKey(winreg.HKEY_CLASSES_ROOT, f"{prog_id}\\DefaultIcon") as icon_key:
                    icon_val, _ = winreg.QueryValueEx(icon_key, "")
                    if icon_val:
                        icon_val = os.path.expandvars(icon_val.strip("\"'"))
                        if "," in icon_val:
                            p, idx = icon_val.rsplit(",", 1)
                            return (p.strip(), int(idx.strip()))
                        return (icon_val.strip(), 0)
        except Exception:
            pass

    return default_doc_icon


def prepare_shortcut_icon(
    target_path: str,
    save_dirs: List[str],
    base_name: str,
    is_dir: bool = False,
    custom_image_path: Optional[str] = None,
    hotkey_r_root: Optional[Path] = None,
) -> Tuple[Tuple[str, int], str]:
    """
    Determine final (icon_path, icon_index) and human-readable storage mode tag.
    Returns: ((icon_path, icon_index), mode_description)
    """
    if not custom_image_path or not os.path.isfile(custom_image_path):
        return resolve_default_icon(target_path, is_dir=is_dir), "系统关联默认图标"

    ico_bytes = image_to_ico_bytes(custom_image_path)
    hk_root = hotkey_r_root or find_hotkey_r_root([target_path, *save_dirs])

    if hk_root and should_use_hotkey_r_icon_cache(target_path, save_dirs, hk_root):
        icon_tuple = store_ico_in_hotkey_r(custom_image_path, ico_bytes, base_name, hk_root)
        return icon_tuple, "Hotkey-R 项目独立图标 (Z-Resources\\shortcuts\\shortcuts-icon)"

    icon_tuple = inject_ico_into_system_dll(ico_bytes)
    return icon_tuple, f"系统级单文件资源库 (IconLibrary.dll #{icon_tuple[1]})"


def extract_icon_png_bytes(icon_path: str, icon_index: int = 0, size: int = 48) -> Optional[bytes]:
    """
    Extract any (file_path, icon_index) or image path into PNG bytes for UI preview.
    """
    if not icon_path or not os.path.exists(icon_path):
        return None

    ext = os.path.splitext(icon_path)[1].lower()
    if ext in (".png", ".jpg", ".jpeg", ".bmp", ".webp", ".ico"):
        try:
            with Image.open(icon_path) as img:
                img = img.convert("RGBA")
                img.thumbnail((size, size), _LANCZOS)
                bio = io.BytesIO()
                img.save(bio, format="PNG")
                return bio.getvalue()
        except Exception:
            pass

    large_icon = wintypes.HICON()
    small_icon = wintypes.HICON()
    cnt = shell32.ExtractIconExW(
        icon_path,
        int(icon_index),
        ctypes.byref(large_icon),
        ctypes.byref(small_icon),
        1,
    )
    if cnt == 0:
        return None

    hicon = large_icon.value or small_icon.value
    try:
        if not hicon:
            return None
        icon_info = ICONINFO()
        if not user32.GetIconInfo(hicon, ctypes.byref(icon_info)):
            return None
        try:
            hbmp = icon_info.hbmColor if icon_info.hbmColor else icon_info.hbmMask
            if not hbmp:
                return None
            bmp = BITMAP()
            if not gdi32.GetObjectW(hbmp, ctypes.sizeof(BITMAP), ctypes.byref(bmp)):
                return None

            w = bmp.bmWidth
            h = abs(bmp.bmHeight)
            if w <= 0 or h <= 0 or w > 512 or h > 512:
                return None

            bmi = BITMAPINFOHEADER()
            bmi.biSize = ctypes.sizeof(BITMAPINFOHEADER)
            bmi.biWidth = w
            bmi.biHeight = -h
            bmi.biPlanes = 1
            bmi.biBitCount = 32
            bmi.biCompression = 0

            pixel_buf = ctypes.create_string_buffer(w * h * 4)
            hdc = user32.GetDC(0)
            try:
                res = gdi32.GetDIBits(hdc, hbmp, 0, h, pixel_buf, ctypes.byref(bmi), 0)
            finally:
                user32.ReleaseDC(0, hdc)

            if not res:
                return None

            img = Image.frombuffer("RGBA", (w, h), pixel_buf.raw, "raw", "BGRA", 0, 1).copy()
            if (w, h) != (size, size):
                img = img.resize((size, size), _LANCZOS)
            bio = io.BytesIO()
            img.save(bio, format="PNG")
            return bio.getvalue()
        finally:
            if icon_info.hbmColor:
                gdi32.DeleteObject(icon_info.hbmColor)
            if icon_info.hbmMask:
                gdi32.DeleteObject(icon_info.hbmMask)
    finally:
        if large_icon.value:
            user32.DestroyIcon(large_icon.value)
        if small_icon.value:
            user32.DestroyIcon(small_icon.value)