# -*- coding: utf-8 -*-
"""
Configuration, Theme Constants & Persistent Preferences for Developer Template Selector.
Visual palette and glass transparency aligned with Hotkey-R (window_list_server.py).
"""

import json
import os
from dataclasses import asdict, dataclass
from pathlib import Path

APP_TITLE = "Developer Template Selector"
NOTIFICATION_PORT = 15057
MUTEX_NAME = "Local\\Raymond_DeveloperTemplateSelector_Mutex"
IPC_SERVER_NAME = "Raymond_DeveloperTemplateSelector_IPC"

# Paths
MODULES_DIR = Path(__file__).resolve().parent
PROJECT_DIR = MODULES_DIR.parent
TEMPLATE_ROOT = (PROJECT_DIR / ".." / ".." / ".." / "Z-Resources" / "Develop-Files-Lib").resolve()
LAST_RECORD_FILE = PROJECT_DIR / "last_selected_template.txt"

# Persistent user settings in %LOCALAPPDATA% (keeps git workspace clean)
_LOCAL_APP_DATA = Path(os.environ.get("LOCALAPPDATA", os.path.expanduser("~")))
APP_STATE_DIR = _LOCAL_APP_DATA / "DeveloperTemplateSelector"
APP_CONFIG_PATH = APP_STATE_DIR / "selector_config.json"

# Unified Accent Palette (aligned with window_list_server.py)
PALETTE_BLACK = "#18181B"
PALETTE_BLACK_SUB = "#52525B"
PALETTE_ROSE = "#E11D48"
PALETTE_ROSE_LIGHT = "#FB7185"
PALETTE_ROSE_DEEP = "#BE123C"
PALETTE_ORANGE = "#C2410C"
PALETTE_ORANGE_LIGHT = "#FB923C"
PALETTE_ORANGE_DEEP = "#9A3412"

DEFAULT_TRANSPARENCY = 12      # 0 = pure white opaque, 1..95 = crystal dark glass (12% = crisp 88% opacity)
DEFAULT_PANEL_WIDTH = 740
DEFAULT_PANEL_HEIGHT = 540
DEFAULT_GRID_COLUMNS = 2       # 1, 2, or 3 columns
DEFAULT_SORT_MODE = "recent"
VALID_SORT_MODES = {"recent", "name_asc", "name_desc", "items_desc"}


def clamp_transparency(val: int) -> int:
    try:
        v = int(val)
    except Exception:
        v = DEFAULT_TRANSPARENCY
    return max(0, min(95, v))


def clamp_grid_columns(val: int) -> int:
    try:
        v = int(val)
    except Exception:
        v = DEFAULT_GRID_COLUMNS
    return max(1, min(3, v))


def normalize_sort_mode(mode: str) -> str:
    if isinstance(mode, str) and mode in VALID_SORT_MODES:
        return mode
    return DEFAULT_SORT_MODE


@dataclass
class AppConfig:
    transparency: int = DEFAULT_TRANSPARENCY
    sort_mode: str = DEFAULT_SORT_MODE
    grid_columns: int = DEFAULT_GRID_COLUMNS
    panel_width: int = DEFAULT_PANEL_WIDTH
    panel_height: int = DEFAULT_PANEL_HEIGHT
    copy_contents: bool = True


def load_app_config() -> AppConfig:
    cfg = AppConfig()

    if APP_CONFIG_PATH.is_file():
        try:
            data = json.loads(APP_CONFIG_PATH.read_text(encoding="utf-8"))
            if isinstance(data, dict):
                if "transparency" in data:
                    cfg.transparency = clamp_transparency(data["transparency"])
                if "sort_mode" in data:
                    cfg.sort_mode = normalize_sort_mode(data["sort_mode"])
                if "grid_columns" in data:
                    cfg.grid_columns = clamp_grid_columns(data["grid_columns"])
                if "panel_width" in data:
                    cfg.panel_width = max(440, min(1400, int(data["panel_width"])))
                if "panel_height" in data:
                    cfg.panel_height = max(340, min(1100, int(data["panel_height"])))
                if "copy_contents" in data:
                    cfg.copy_contents = bool(data["copy_contents"])
        except Exception:
            pass

    return cfg


def save_app_config(cfg: AppConfig) -> None:
    try:
        APP_STATE_DIR.mkdir(parents=True, exist_ok=True)
        payload = asdict(cfg)
        payload["transparency"] = clamp_transparency(cfg.transparency)
        payload["sort_mode"] = normalize_sort_mode(cfg.sort_mode)
        payload["grid_columns"] = clamp_grid_columns(cfg.grid_columns)
        APP_CONFIG_PATH.write_text(
            json.dumps(payload, indent=2, ensure_ascii=False),
            encoding="utf-8",
        )
    except Exception:
        pass
