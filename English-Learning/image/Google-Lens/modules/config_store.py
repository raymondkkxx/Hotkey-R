# -*- coding: utf-8 -*-
"""
Constants, logging, exception hooks, persistent JSON config management,
Direction-A custom root/folder naming, _2 auto-rollover, and real-time image counting.
"""

from __future__ import annotations

import os
import re
import sys
import time
import json
import ctypes
import threading
import traceback
from ctypes import wintypes
from pathlib import Path

# ------------------------------------------------------------------------------
# Global Constants & Paths
# ------------------------------------------------------------------------------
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

# modules/config_store.py -> parent.parent is English-Learning/image/Google-lens/
SCRIPT_DIR = Path(__file__).resolve().parent.parent
PROJECT_DIR = SCRIPT_DIR.parent


def _resolve_hotkey_root_dir() -> Path:
    """Walk upward from SCRIPT_DIR to locate the Hotkey-R root directory."""
    for parent in SCRIPT_DIR.parents:
        if (parent / "Z-Resources").is_dir() or (parent / "raymond_hotkey.ahk").is_file():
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


# ------------------------------------------------------------------------------
# Logging & Global Exception Hooks
# ------------------------------------------------------------------------------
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


# ------------------------------------------------------------------------------
# Value Formatting & Clamping Helpers
# ------------------------------------------------------------------------------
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


# ------------------------------------------------------------------------------
# Persistent Config JSON Store
# ------------------------------------------------------------------------------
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


def get_pictures_dir() -> Path:
    """
    Resolve Windows system Pictures directory via SHGetKnownFolderPath(FOLDERID_Pictures),
    falling back to Path.home() / 'Pictures'.
    """
    try:
        class GUID(ctypes.Structure):
            _fields_ = [
                ("Data1", wintypes.DWORD),
                ("Data2", wintypes.WORD),
                ("Data3", wintypes.WORD),
                ("Data4", wintypes.BYTE * 8),
            ]

        folder_id = GUID(
            0x33E28130,
            0x4E1E,
            0x4676,
            (wintypes.BYTE * 8)(0x83, 0x5A, 0x98, 0x39, 0x5C, 0x3B, 0xC3, 0xBB),
        )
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

    fallback = Path.home() / "Pictures"
    fallback.mkdir(parents=True, exist_ok=True)
    return fallback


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


# ------------------------------------------------------------------------------
# Archive Inspection, Naming & Real-Time Image Counting
# ------------------------------------------------------------------------------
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