# -*- coding: utf-8 -*-
"""
Configuration, Theme Constants, Portable Environment Paths & Hotkey-R Auto-Discovery
"""

import os
import json
import winreg
import ctypes
from ctypes import wintypes
from dataclasses import dataclass, field, asdict
from pathlib import Path
from typing import Optional, List

# Companion Notification Service (Hotkey-R Z-Modules/notification_server.py)
NOTIFICATION_PORT = 15057

# Unified Accent Palette (aligned with Hotkey-R window_list_server.py)
PALETTE_BLACK = "#18181B"
PALETTE_BLACK_SUB = "#52525B"
PALETTE_ROSE = "#E11D48"
PALETTE_ROSE_LIGHT = "#FB7185"
PALETTE_ROSE_DEEP = "#BE123C"
PALETTE_ORANGE = "#C2410C"
PALETTE_ORANGE_LIGHT = "#FB923C"
PALETTE_ORANGE_DEEP = "#9A3412"

# System-level single-file DLL icon repository (%LOCALAPPDATA%\ShortcutCreator)
_LOCAL_APP_DATA = Path(os.environ.get("LOCALAPPDATA") or (Path.home() / "AppData" / "Local"))
SYSTEM_STORE_DIR = _LOCAL_APP_DATA / "ShortcutCreator"
SYSTEM_ICON_DLL_PATH = SYSTEM_STORE_DIR / "IconLibrary.dll"
SYSTEM_ICON_INDEX_PATH = SYSTEM_STORE_DIR / "icon_index.json"
APP_CONFIG_PATH = SYSTEM_STORE_DIR / "shortcut_creator_config.json"


@dataclass
class CustomDirEntry:
    path: str
    enabled: bool = True


@dataclass
class AppConfig:
    save_desktop: bool = True
    save_start_menu: bool = True
    save_hotkey_r: bool = False
    hotkey_r_custom_root: str = ""
    custom_dirs: List[CustomDirEntry] = field(default_factory=list)
    last_icon_dir: str = ""
    transparency: int = 0  # 0 = crisp pure white opaque, 1..95 = dark translucent glass


def clamp_transparency(val: int) -> int:
    try:
        v = int(val)
    except Exception:
        v = 0
    return max(0, min(95, v))


def to_portable_env_path(path: str) -> str:
    """
    Replace user-specific or system directory prefixes with portable Windows
    environment variables (%LOCALAPPDATA%, %APPDATA%, %USERPROFILE%, etc.)
    so generated .lnk files work across all Windows user accounts.
    """
    if not path:
        return path

    clean = str(path).strip("\"'")
    if clean.startswith("\\\\?\\"):
        clean = clean[4:]
    norm = os.path.normpath(clean)
    norm_case = os.path.normcase(norm)

    env_vars = [
        "LOCALAPPDATA",
        "APPDATA",
        "USERPROFILE",
        "PUBLIC",
        "ProgramData",
        "ProgramFiles",
        "ProgramFiles(x86)",
        "SystemRoot",
    ]

    candidates = []
    for var in env_vars:
        val = os.environ.get(var, "").strip()
        if val:
            base = os.path.normpath(val)
            candidates.append((len(base), var, os.path.normcase(base)))

    # Longest prefix match first so %LOCALAPPDATA% / %APPDATA% win over %USERPROFILE%
    candidates.sort(key=lambda item: item[0], reverse=True)

    for _, var, base_case in candidates:
        if norm_case == base_case:
            return f"%{var}%"
        prefix_case = base_case + os.sep
        if norm_case.startswith(prefix_case):
            rel = norm[len(base_case) + 1 :]
            return f"%{var}%\\{rel}"

    return norm


def load_app_config() -> AppConfig:
    cfg = AppConfig()
    if not APP_CONFIG_PATH.exists():
        hk_root = find_hotkey_r_root()
        if hk_root:
            wl_cfg = hk_root / "Z-Modules" / "window_list_config.json"
            if wl_cfg.exists():
                try:
                    data = json.loads(wl_cfg.read_text(encoding="utf-8"))
                    if isinstance(data, dict) and "transparency" in data:
                        cfg.transparency = clamp_transparency(data["transparency"])
                except Exception:
                    pass
        return cfg

    try:
        raw = json.loads(APP_CONFIG_PATH.read_text(encoding="utf-8"))
        if isinstance(raw, dict):
            cfg.save_desktop = bool(raw.get("save_desktop", True))
            cfg.save_start_menu = bool(raw.get("save_start_menu", True))
            cfg.save_hotkey_r = bool(raw.get("save_hotkey_r", False))
            cfg.hotkey_r_custom_root = str(raw.get("hotkey_r_custom_root", "") or "")
            cfg.last_icon_dir = str(raw.get("last_icon_dir", "") or "")
            cfg.transparency = clamp_transparency(raw.get("transparency", 0))

            parsed_dirs: List[CustomDirEntry] = []
            seen = set()
            raw_list = raw.get("custom_dirs", [])
            if isinstance(raw_list, list):
                for item in raw_list:
                    if isinstance(item, dict) and item.get("path"):
                        norm_p = os.path.normpath(os.path.expandvars(str(item["path"]).strip()))
                        key = os.path.normcase(norm_p)
                        if norm_p and key not in seen:
                            seen.add(key)
                            parsed_dirs.append(
                                CustomDirEntry(path=norm_p, enabled=bool(item.get("enabled", True)))
                            )
                    elif isinstance(item, str) and item.strip():
                        norm_p = os.path.normpath(os.path.expandvars(item.strip()))
                        key = os.path.normcase(norm_p)
                        if norm_p and key not in seen:
                            seen.add(key)
                            parsed_dirs.append(CustomDirEntry(path=norm_p, enabled=True))

            legacy_dir = str(raw.get("custom_dir", "") or "").strip()
            if legacy_dir:
                norm_legacy = os.path.normpath(os.path.expandvars(legacy_dir))
                key = os.path.normcase(norm_legacy)
                if key not in seen:
                    seen.add(key)
                    parsed_dirs.append(
                        CustomDirEntry(
                            path=norm_legacy,
                            enabled=bool(raw.get("save_custom_dir", True)),
                        )
                    )

            cfg.custom_dirs = parsed_dirs
    except Exception:
        pass
    return cfg


def save_app_config(cfg: AppConfig) -> None:
    try:
        SYSTEM_STORE_DIR.mkdir(parents=True, exist_ok=True)
        payload = {
            "save_desktop": bool(cfg.save_desktop),
            "save_start_menu": bool(cfg.save_start_menu),
            "save_hotkey_r": bool(cfg.save_hotkey_r),
            "hotkey_r_custom_root": str(cfg.hotkey_r_custom_root or ""),
            "custom_dirs": [asdict(entry) for entry in cfg.custom_dirs],
            "last_icon_dir": str(cfg.last_icon_dir or ""),
            "transparency": clamp_transparency(cfg.transparency),
        }
        APP_CONFIG_PATH.write_text(
            json.dumps(payload, indent=2, ensure_ascii=False),
            encoding="utf-8",
        )
    except Exception:
        pass


def _is_valid_hotkey_r_dir(p: Path) -> bool:
    try:
        if not p or not p.exists() or not p.is_dir():
            return False
        if p.name.lower() == "hotkey-r":
            return True
        if (p / "Z-Modules").is_dir() and (p / "Z-Resources").is_dir():
            return True
    except Exception:
        pass
    return False


def _get_windows_desktop_dir() -> Optional[Path]:
    try:
        sub_key = r"Software\Microsoft\Windows\CurrentVersion\Explorer\User Shell Folders"
        with winreg.OpenKey(winreg.HKEY_CURRENT_USER, sub_key) as key:
            val, _ = winreg.QueryValueEx(key, "Desktop")
            if val:
                expanded = os.path.expandvars(val)
                p = Path(expanded)
                if p.exists():
                    return p
    except Exception:
        pass
    fallback = Path.home() / "Desktop"
    return fallback if fallback.exists() else None


def _scan_running_processes_for_hotkey_r() -> Optional[Path]:
    """Inspect active processes (e.g. AutoHotkey / window_list_server.py) to locate Hotkey-R."""
    try:
        kernel32 = ctypes.WinDLL("kernel32", use_last_error=True)
        TH32CS_SNAPPROCESS = 0x00000002
        PROCESS_QUERY_LIMITED_INFORMATION = 0x1000

        class PROCESSENTRY32W(ctypes.Structure):
            _fields_ = [
                ("dwSize", wintypes.DWORD),
                ("cntUsage", wintypes.DWORD),
                ("th32ProcessID", wintypes.DWORD),
                ("th32DefaultHeapID", ctypes.POINTER(ctypes.c_ulong)),
                ("th32ModuleID", wintypes.DWORD),
                ("cntThreads", wintypes.DWORD),
                ("th32ParentProcessID", wintypes.DWORD),
                ("pcPriClassBase", wintypes.LONG),
                ("dwFlags", wintypes.DWORD),
                ("szExeFile", wintypes.WCHAR * 260),
            ]

        kernel32.CreateToolhelp32Snapshot.argtypes = [wintypes.DWORD, wintypes.DWORD]
        kernel32.CreateToolhelp32Snapshot.restype = wintypes.HANDLE
        kernel32.Process32FirstW.argtypes = [wintypes.HANDLE, ctypes.POINTER(PROCESSENTRY32W)]
        kernel32.Process32FirstW.restype = wintypes.BOOL
        kernel32.Process32NextW.argtypes = [wintypes.HANDLE, ctypes.POINTER(PROCESSENTRY32W)]
        kernel32.Process32NextW.restype = wintypes.BOOL
        kernel32.OpenProcess.argtypes = [wintypes.DWORD, wintypes.BOOL, wintypes.DWORD]
        kernel32.OpenProcess.restype = wintypes.HANDLE
        kernel32.QueryFullProcessImageNameW.argtypes = [
            wintypes.HANDLE, wintypes.DWORD, wintypes.LPWSTR, ctypes.POINTER(wintypes.DWORD)
        ]
        kernel32.QueryFullProcessImageNameW.restype = wintypes.BOOL
        kernel32.CloseHandle.argtypes = [wintypes.HANDLE]
        kernel32.CloseHandle.restype = wintypes.BOOL

        snap = kernel32.CreateToolhelp32Snapshot(TH32CS_SNAPPROCESS, 0)
        if not snap or snap == wintypes.HANDLE(-1).value:
            return None

        try:
            entry = PROCESSENTRY32W()
            entry.dwSize = ctypes.sizeof(PROCESSENTRY32W)
            ok = kernel32.Process32FirstW(snap, ctypes.byref(entry))
            while ok:
                pid = entry.th32ProcessID
                if pid > 4:
                    h_proc = kernel32.OpenProcess(PROCESS_QUERY_LIMITED_INFORMATION, False, pid)
                    if h_proc:
                        try:
                            buf_len = wintypes.DWORD(1024)
                            buf = ctypes.create_unicode_buffer(1024)
                            if kernel32.QueryFullProcessImageNameW(h_proc, 0, buf, ctypes.byref(buf_len)):
                                exe_path = Path(buf.value)
                                for parent in exe_path.parents:
                                    if parent.name.lower() == "hotkey-r" and _is_valid_hotkey_r_dir(parent):
                                        return parent
                        finally:
                            kernel32.CloseHandle(h_proc)
                ok = kernel32.Process32NextW(snap, ctypes.byref(entry))
        finally:
            kernel32.CloseHandle(snap)
    except Exception:
        pass
    return None


def find_hotkey_r_root(extra_hints: Optional[List[str]] = None) -> Optional[Path]:
    """
    Automatically locate the Hotkey-R project root directory for any Windows user
    across drives and standard user locations (zero hardcoded username).
    """
    candidates: List[Path] = []

    # 1. Walk upward from this module's location
    here = Path(__file__).resolve()
    candidates.extend([here.parent, *here.parents])

    # 2. Extra path hints (e.g., saved override, target_path, custom_dirs)
    if extra_hints:
        for h in extra_hints:
            if h:
                try:
                    hp = Path(os.path.normpath(os.path.expandvars(h)))
                    candidates.extend([hp, *hp.parents])
                except Exception:
                    pass

    # 3. Current user's Registry Desktop, Path.home() Desktop & Documents
    reg_desktop = _get_windows_desktop_dir()
    if reg_desktop:
        candidates.append(reg_desktop / "Hotkey-R")
    candidates.append(Path.home() / "Desktop" / "Hotkey-R")
    candidates.append(Path.home() / "Documents" / "Hotkey-R")
    candidates.append(Path.home() / "Hotkey-R")

    # 4. Common root/project folders across fixed drives C:..Z:
    for letter in "CDEFGHIJKLMNOPQRSTUVWXYZ":
        drive_root = Path(f"{letter}:\\")
        try:
            if drive_root.exists():
                candidates.append(drive_root / "Hotkey-R")
                candidates.append(drive_root / "Projects" / "Hotkey-R")
                candidates.append(drive_root / "Tools" / "Hotkey-R")
        except Exception:
            continue

    seen = set()
    for cand in candidates:
        try:
            norm_key = os.path.normcase(os.path.abspath(str(cand)))
            if norm_key in seen:
                continue
            seen.add(norm_key)
            if _is_valid_hotkey_r_dir(cand):
                return cand.resolve()
        except Exception:
            continue

    # 5. Inspect running processes (e.g. AutoHotkey executable inside Hotkey-R)
    proc_found = _scan_running_processes_for_hotkey_r()
    if proc_found:
        return proc_found.resolve()

    return None


def get_hotkey_r_shortcuts_dir(hotkey_r_root: Path) -> Path:
    """Target shortcut save folder inside Hotkey-R: <Hotkey-R>\\Z-Resources\\shortcuts"""
    return Path(hotkey_r_root) / "Z-Resources" / "shortcuts"


def get_hotkey_r_icon_dir(hotkey_r_root: Path) -> Path:
    """Project-local .ico cache folder: <Hotkey-R>\\Z-Resources\\shortcuts\\shortcuts-icon"""
    return Path(hotkey_r_root) / "Z-Resources" / "shortcuts" / "shortcuts-icon"


def is_path_inside_dir(candidate_path: Optional[str], base_dir: Optional[Path]) -> bool:
    """Safely check whether candidate_path equals or resides within base_dir."""
    if not candidate_path or not base_dir:
        return False
    try:
        clean = str(candidate_path).strip("\"'")
        if clean.startswith("\\\\?\\"):
            clean = clean[4:]
        cand_norm = os.path.normcase(os.path.abspath(clean))
        base_norm = os.path.normcase(os.path.abspath(str(base_dir)))
        return os.path.commonpath([cand_norm, base_norm]) == base_norm
    except Exception:
        return False


def should_use_hotkey_r_icon_cache(
    target_path: str,
    save_dirs: List[str],
    hotkey_r_root: Optional[Path] = None,
) -> bool:
    """
    Returns True if EITHER:
      1. Any destination directory where .lnk will be saved is inside Hotkey-R, OR
      2. The shortcut's target file/folder itself is inside Hotkey-R.
    """
    root = hotkey_r_root or find_hotkey_r_root([target_path, *save_dirs])
    if not root:
        return False

    if is_path_inside_dir(target_path, root):
        return True

    for d in save_dirs:
        if is_path_inside_dir(d, root):
            return True

    return False