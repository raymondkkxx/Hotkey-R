# -*- coding: utf-8 -*-
"""
Configuration, Theme Constants, Pip Mirrors & Hotkey-R Integration.
"""

import json
import os
import platform
from dataclasses import dataclass, asdict
from pathlib import Path
from typing import Dict, Optional, Tuple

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

DEFAULT_TRANSPARENCY = 0  # 0 = crisp pure white opaque, 1..95 = crystal dark glass
DEFAULT_PANEL_WIDTH = 640
DEFAULT_PANEL_HEIGHT = 720

# Pip mirror presets: key -> (display_label, index_url, trusted_host)
PIP_MIRRORS: Dict[str, Tuple[str, str, str]] = {
    "tsinghua": (
        "清华 TUNA 镜像",
        "https://pypi.tuna.tsinghua.edu.cn/simple",
        "pypi.tuna.tsinghua.edu.cn",
    ),
    "aliyun": (
        "阿里云镜像",
        "https://mirrors.aliyun.com/pypi/simple/",
        "mirrors.aliyun.com",
    ),
    "ustc": (
        "中科大 USTC 镜像",
        "https://pypi.mirrors.ustc.edu.cn/simple/",
        "pypi.mirrors.ustc.edu.cn",
    ),
    "official": (
        "PyPI 官方默认源",
        "",
        "",
    ),
}

DEFAULT_MIRROR_KEY = "tsinghua"

# Persistent user settings path in %LOCALAPPDATA% (keeps git repo clean)
_LOCAL_APP_DATA = Path(os.environ.get("LOCALAPPDATA", os.path.expanduser("~")))
APP_STATE_DIR = _LOCAL_APP_DATA / "PythonRequirementsExporter"
APP_CONFIG_PATH = APP_STATE_DIR / "exporter_config.json"

# Project-local optional default/override config
PROJECT_ROOT = Path(__file__).resolve().parent.parent
LOCAL_CONFIG_PATH = PROJECT_ROOT / "config" / "config.json"


def get_desktop_path() -> str:
    """Safely locate Desktop path (compatible with Windows OneDrive redirection & macOS/Linux)."""
    if platform.system() == "Windows":
        try:
            import winreg

            for subkey in (
                r"Software\Microsoft\Windows\CurrentVersion\Explorer\User Shell Folders",
                r"Software\Microsoft\Windows\CurrentVersion\Explorer\Shell Folders",
            ):
                try:
                    with winreg.OpenKey(winreg.HKEY_CURRENT_USER, subkey) as key:
                        desktop, _ = winreg.QueryValueEx(key, "Desktop")
                        if desktop:
                            expanded = os.path.expandvars(desktop)
                            if os.path.exists(expanded):
                                return os.path.normpath(expanded)
                except Exception:
                    continue
        except Exception:
            pass
    return os.path.normpath(os.path.join(os.path.expanduser("~"), "Desktop"))


def clamp_transparency(val: int) -> int:
    try:
        v = int(val)
    except Exception:
        v = DEFAULT_TRANSPARENCY
    return max(0, min(95, v))


def normalize_mirror_key(key: str) -> str:
    if isinstance(key, str) and key in PIP_MIRRORS:
        return key
    return DEFAULT_MIRROR_KEY


def _find_hotkey_r_window_list_transparency() -> Optional[int]:
    """Read initial transparency preference from Hotkey-R Z-Modules/window_list_config.json if available."""
    here = Path(__file__).resolve()
    for parent in here.parents:
        cand = parent / "Z-Modules" / "window_list_config.json"
        if cand.is_file():
            try:
                data = json.loads(cand.read_text(encoding="utf-8"))
                if isinstance(data, dict) and "transparency" in data:
                    return clamp_transparency(data["transparency"])
            except Exception:
                pass
            break
    return None


@dataclass
class AppConfig:
    last_source_dir: str = ""
    output_dir: str = ""
    gen_bat: bool = True
    verify_online: bool = True
    prefix_name: bool = False
    ignore_venv: bool = True
    mirror_key: str = DEFAULT_MIRROR_KEY
    transparency: int = DEFAULT_TRANSPARENCY
    panel_width: int = DEFAULT_PANEL_WIDTH
    panel_height: int = DEFAULT_PANEL_HEIGHT

    def __post_init__(self) -> None:
        if not self.output_dir or not os.path.isdir(self.output_dir):
            self.output_dir = get_desktop_path()
        self.mirror_key = normalize_mirror_key(self.mirror_key)
        self.transparency = clamp_transparency(self.transparency)
        self.panel_width = max(540, int(self.panel_width or DEFAULT_PANEL_WIDTH))
        self.panel_height = max(520, int(self.panel_height or DEFAULT_PANEL_HEIGHT))


def _apply_dict_to_config(cfg: AppConfig, raw: dict) -> None:
    if "last_source_dir" in raw and isinstance(raw["last_source_dir"], str):
        cfg.last_source_dir = raw["last_source_dir"].strip()
    if "output_dir" in raw and isinstance(raw["output_dir"], str):
        candidate = raw["output_dir"].strip()
        if candidate and os.path.isdir(candidate):
            cfg.output_dir = os.path.normpath(candidate)
    if "gen_bat" in raw:
        cfg.gen_bat = bool(raw["gen_bat"])
    if "verify_online" in raw:
        cfg.verify_online = bool(raw["verify_online"])
    if "prefix_name" in raw:
        cfg.prefix_name = bool(raw["prefix_name"])
    if "ignore_venv" in raw:
        cfg.ignore_venv = bool(raw["ignore_venv"])
    if "mirror_key" in raw:
        cfg.mirror_key = normalize_mirror_key(raw["mirror_key"])
    if "transparency" in raw:
        cfg.transparency = clamp_transparency(raw["transparency"])
    if "panel_width" in raw:
        try:
            cfg.panel_width = max(540, int(raw["panel_width"]))
        except Exception:
            pass
    if "panel_height" in raw:
        try:
            cfg.panel_height = max(520, int(raw["panel_height"]))
        except Exception:
            pass


def load_app_config() -> AppConfig:
    cfg = AppConfig()
    # Optional repo-local defaults first
    if LOCAL_CONFIG_PATH.is_file():
        try:
            raw = json.loads(LOCAL_CONFIG_PATH.read_text(encoding="utf-8"))
            if isinstance(raw, dict):
                _apply_dict_to_config(cfg, raw)
        except Exception:
            pass

    if APP_CONFIG_PATH.is_file():
        try:
            raw = json.loads(APP_CONFIG_PATH.read_text(encoding="utf-8"))
            if isinstance(raw, dict):
                _apply_dict_to_config(cfg, raw)
                return cfg
        except Exception:
            pass

    # First launch: inherit Hotkey-R panel transparency if available
    inherited_t = _find_hotkey_r_window_list_transparency()
    if inherited_t is not None:
        cfg.transparency = inherited_t
    return cfg


def save_app_config(cfg: AppConfig) -> None:
    try:
        APP_STATE_DIR.mkdir(parents=True, exist_ok=True)
        payload = asdict(cfg)
        APP_CONFIG_PATH.write_text(
            json.dumps(payload, indent=2, ensure_ascii=False),
            encoding="utf-8",
        )
    except Exception:
        pass
