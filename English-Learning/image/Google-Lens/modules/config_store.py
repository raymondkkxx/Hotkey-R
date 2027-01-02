# -*- coding: utf-8 -*-
"""
Constants, logging, exception hooks, persistent JSON config management,
Direction-A custom root/folder naming, _2 auto-rollover, real-time image counting,
and pause-mode save directory & sequential date naming helpers.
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
MAX_RECENT_PAUSE_DIRS = 8
MAX_COMMON_PAUSE_DIRS = 5
CLIPBOARD_WATCH_TIMEOUT_SEC = 60.0
CAPTURE_COOLDOWN_SEC = 0.85
KEY_RELEASE_MAX_WAIT_SEC = 0.55

IMAGE_EXTENSIONS = (
    ".png", ".jpg", ".jpeg", ".webp", ".bmp", ".gif",
    ".jfif", ".tif", ".tiff", ".ico", ".avif",
)
WIN_RESERVED_NAMES = {
    "CON", "PRN", "AUX", "NUL",
    *(f"COM{i}" for i in range(1, 10)),
    *(f"LPT{i}" for i in range(1, 10)),
}

# modules/config_store.py -> parent.parent is English-Learning/image/Google-Lens/
SCRIPT_DIR = Path(__file__).resolve().parent.parent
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
NUMERIC_IMG_RE = re.compile(r"^(\d{1,6})$")
LEGACY_SCREENSHOT_IMG_RE = re.compile(r"^screenshot_(\d{1,6})$", re.IGNORECASE)
ROLLOVER_SUFFIX_RE = re.compile(r"^(.*)_([2-9]|[1-9]\d{1,2})$")
# Match 1-6 digit sequence + valid YYYYMMDD date + end or non-digit suffix (e.g. _1, " (1)")
PAUSE_IMG_SEQ_RE = re.compile(
    r"^(\d{1,6})-(?:19|20)\d{2}(?:0[1-9]|1[0-2])(?:0[1-9]|[12]\d|3[01])(?:$|[^0-9])"
)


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
# Value Formatting, Path Normalization & Clamping Helpers
# ------------------------------------------------------------------------------
def _norm_path(path_val: str | Path) -> str:
    return os.path.normcase(os.path.normpath(str(path_val)))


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
            data = json.loads(CONFIG_FILE.read_text(encoding="utf-8-sig"))
            if isinstance(data, dict):
                return data
        except Exception:
            pass
    return {}


def update_config_dict(**kwargs):
    tmp = CONFIG_FILE.with_suffix(".json.tmp")
    try:
        data = load_config_dict()
        data.update(kwargs)
        tmp.write_text(json.dumps(data, indent=2, ensure_ascii=False), encoding="utf-8")
        os.replace(str(tmp), str(CONFIG_FILE))
    except Exception as e:
        try:
            if tmp.exists():
                tmp.unlink()
        except OSError:
            pass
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


# ------------------------------------------------------------------------------
# Windows Known Folders Resolution
# ------------------------------------------------------------------------------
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
                ("Data4", ctypes.c_ubyte * 8),
            ]

        folder_id = GUID(d1, d2, d3, (ctypes.c_ubyte * 8)(*d4))
        p_path = ctypes.c_wchar_p()
        shell32 = ctypes.WinDLL("shell32", use_last_error=True)
        ole32 = ctypes.WinDLL("ole32", use_last_error=True)
        shell32.SHGetKnownFolderPath.argtypes = [
            ctypes.POINTER(GUID), wintypes.DWORD, wintypes.HANDLE, ctypes.POINTER(ctypes.c_wchar_p)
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


# ------------------------------------------------------------------------------
# Pause-Mode Save Directory, Common MRU-5 Folders & Sequential Date Naming
# ------------------------------------------------------------------------------
def load_pause_save_dir_raw() -> str:
    data = load_config_dict()
    val = data.get("pause_save_dir", "")
    return str(val).strip() if val else ""


def load_recent_pause_save_dirs() -> list[str]:
    data = load_config_dict()
    raw = data.get("recent_pause_save_dirs", [])
    if not isinstance(raw, list):
        return []
    out = []
    seen = set()
    for item in raw:
        s = str(item).strip()
        if not s:
            continue
        norm = _norm_path(s)
        if norm not in seen:
            seen.add(norm)
            out.append(s)
    return out[:MAX_RECENT_PAUSE_DIRS]


def record_recent_pause_save_dir(dir_path: Path):
    try:
        target = dir_path.resolve()
        norm_target = _norm_path(target)
        if norm_target == _norm_path(get_desktop_dir()):
            return
        existing = load_recent_pause_save_dirs()
        new_list = [str(target)]
        for item in existing:
            if _norm_path(item) != norm_target:
                new_list.append(item)
        update_config_dict(recent_pause_save_dirs=new_list[:MAX_RECENT_PAUSE_DIRS])
    except Exception as e:
        log(f"record_recent_pause_save_dir error: {e}")


def load_recent_used_pause_dirs() -> list[str]:
    """
    Load the MRU-5 common/frequently-used folders for pause-mode quick jump.
    Allows Desktop root. On first migration (key absent), seeds from active
    pause_save_dir and recent_pause_save_dirs without overwriting disk.
    """
    data = load_config_dict()
    if "recent_used_pause_dirs" in data and isinstance(data.get("recent_used_pause_dirs"), list):
        out = []
        seen = set()
        for item in data["recent_used_pause_dirs"]:
            s = str(item).strip()
            if not s:
                continue
            norm = _norm_path(s)
            if norm not in seen:
                seen.add(norm)
                out.append(s)
        return out[:MAX_COMMON_PAUSE_DIRS]

    seed = []
    seen = set()

    def _add(val: str):
        s = str(val or "").strip()
        if not s:
            return
        norm = _norm_path(s)
        if norm not in seen:
            seen.add(norm)
            seed.append(s)

    raw_cur = str(data.get("pause_save_dir", "") or "").strip()
    if raw_cur:
        _add(raw_cur)
    else:
        _add(str(get_desktop_dir()))

    raw_recent = data.get("recent_pause_save_dirs", [])
    if isinstance(raw_recent, list):
        for item in raw_recent:
            _add(str(item))

    return seed[:MAX_COMMON_PAUSE_DIRS]


def record_recent_used_pause_dir(dir_path: Path):
    """Promote dir_path to the front of the MRU-5 common folders list."""
    try:
        try:
            target = dir_path.resolve()
        except Exception:
            target = dir_path
        norm_target = _norm_path(target)
        existing = load_recent_used_pause_dirs()
        new_list = [str(target)]
        for item in existing:
            if _norm_path(item) != norm_target:
                new_list.append(item)
        update_config_dict(recent_used_pause_dirs=new_list[:MAX_COMMON_PAUSE_DIRS])
    except Exception as e:
        log(f"record_recent_used_pause_dir error: {e}")


def remove_recent_used_pause_dir(raw_path: str):
    """Remove one entry from the MRU-5 common folders list without affecting pause_save_dir."""
    norm_del = _norm_path(raw_path)
    kept = [p for p in load_recent_used_pause_dirs() if _norm_path(p) != norm_del]
    update_config_dict(recent_used_pause_dirs=kept)


def clear_recent_used_pause_dirs():
    """Explicitly clear the MRU-5 common folders list (prevents auto re-seeding)."""
    update_config_dict(recent_used_pause_dirs=[])


def save_pause_save_dir(path_str: str, record_recent: bool = True):
    """Persist custom pause-mode save directory; Desktop root resets to default ''."""
    raw = str(path_str or "").strip()
    desktop_dir = get_desktop_dir()
    if not raw:
        update_config_dict(pause_save_dir="")
        if record_recent:
            record_recent_used_pause_dir(desktop_dir)
        return
    try:
        target = Path(raw).resolve()
    except Exception:
        target = Path(raw)

    if _norm_path(target) == _norm_path(desktop_dir):
        update_config_dict(pause_save_dir="")
        if record_recent:
            record_recent_used_pause_dir(desktop_dir)
        return

    update_config_dict(pause_save_dir=str(target))
    if record_recent and target.is_dir():
        record_recent_pause_save_dir(target)
        record_recent_used_pause_dir(target)


def reset_pause_save_dir(record_recent: bool = True):
    """One-click restore of paused screenshot location back to Desktop root."""
    update_config_dict(pause_save_dir="")
    if record_recent:
        record_recent_used_pause_dir(get_desktop_dir())


def resolve_pause_save_dir_info(create_if_missing: bool = False) -> dict:
    """
    Resolve effective pause-mode save directory without touching non-paused config.
    Returns dict with dir_path, configured_raw, is_default, fallback, display_name, full_path.
    """
    desktop_dir = get_desktop_dir()
    raw = load_pause_save_dir_raw()

    if not raw:
        return {
            "dir_path": desktop_dir,
            "configured_raw": "",
            "is_default": True,
            "fallback": False,
            "display_name": "桌面根目录",
            "full_path": str(desktop_dir),
        }

    cand = Path(raw)
    if _norm_path(cand) == _norm_path(desktop_dir):
        return {
            "dir_path": desktop_dir,
            "configured_raw": "",
            "is_default": True,
            "fallback": False,
            "display_name": "桌面根目录",
            "full_path": str(desktop_dir),
        }

    if cand.is_dir():
        return {
            "dir_path": cand,
            "configured_raw": raw,
            "is_default": False,
            "fallback": False,
            "display_name": cand.name or str(cand),
            "full_path": str(cand),
        }

    if create_if_missing:
        try:
            cand.mkdir(parents=True, exist_ok=True)
            if cand.is_dir():
                return {
                    "dir_path": cand,
                    "configured_raw": raw,
                    "is_default": False,
                    "fallback": False,
                    "display_name": cand.name or str(cand),
                    "full_path": str(cand),
                }
        except Exception as e:
            log(f"resolve_pause_save_dir_info mkdir failed for {cand}: {e}")

    return {
        "dir_path": desktop_dir,
        "configured_raw": raw,
        "is_default": True,
        "fallback": True,
        "display_name": "桌面根目录 (原自定义目录不可用)",
        "full_path": str(desktop_dir),
    }


def get_pause_save_dir(create_if_missing: bool = False) -> Path:
    return resolve_pause_save_dir_info(create_if_missing=create_if_missing)["dir_path"]


def get_next_pause_image_index(target_dir: Path) -> int:
    """
    Scan target_dir directly and return max existing sequence number + 1
    for image files matching '<1..6 digits>-<YYYYMMDD>[non-digit suffix].<ext>'.
    Global cumulative increment across dates; deleted images never lower max index.
    """
    max_num = 0
    if not target_dir.is_dir():
        return 1
    try:
        with os.scandir(target_dir) as it:
            for entry in it:
                try:
                    if not entry.is_file():
                        continue
                    stem, ext = os.path.splitext(entry.name)
                    if ext.lower() not in IMAGE_EXTENSIONS:
                        continue
                    m = PAUSE_IMG_SEQ_RE.match(stem)
                    if m:
                        val = int(m.group(1))
                        if val > max_num:
                            max_num = val
                except Exception:
                    continue
    except Exception as e:
        log(f"get_next_pause_image_index error: {e}")
    return max_num + 1


def allocate_pause_screenshot_path(target_dir: Path, date_str: str | None = None) -> Path:
    """
    Build the next unique paused-mode screenshot path:
      <NNN>-<YYYYMMDD>.png  (zero-padded to 3 digits below 1000; 1000+ expands naturally).
    """
    stamp = date_str if date_str else time.strftime("%Y%m%d")
    next_idx = get_next_pause_image_index(target_dir)
    cand = target_dir / f"{next_idx:03d}-{stamp}.png"
    while cand.exists():
        next_idx += 1
        cand = target_dir / f"{next_idx:03d}-{stamp}.png"
    return cand


def peek_next_pause_screenshot_name(target_dir: Path, date_str: str | None = None) -> str:
    return allocate_pause_screenshot_path(target_dir, date_str=date_str).name


# ------------------------------------------------------------------------------
# Non-Paused Capture Config
# ------------------------------------------------------------------------------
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
        norm = _norm_path(s)
        if norm not in seen:
            seen.add(norm)
            out.append(s)
    return out[:MAX_RECENT_DIRS]


def record_recent_capture_dir(dir_path: Path):
    try:
        target = str(dir_path.resolve())
        norm_target = _norm_path(target)
        existing = load_recent_capture_dirs()
        new_list = [target]
        for item in existing:
            if _norm_path(item) != norm_target:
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