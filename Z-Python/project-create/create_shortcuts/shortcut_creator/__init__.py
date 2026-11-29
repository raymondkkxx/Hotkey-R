# -*- coding: utf-8 -*-
"""
Shortcut Creator Core Package
Modular architecture for Windows .lnk generation with dual-track icon storage.
"""

from .config import (
    AppConfig,
    CustomDirEntry,
    find_hotkey_r_root,
    get_hotkey_r_shortcuts_dir,
    get_hotkey_r_icon_dir,
    should_use_hotkey_r_icon_cache,
    load_app_config,
    save_app_config,
)
from .path_resolver import (
    resolve_target_path,
    get_active_explorer_path,
    is_virtual_or_cloud_path,
    get_safe_base_name,
)
from .icon_engine import (
    resolve_default_icon,
    prepare_shortcut_icon,
    extract_icon_png_bytes,
)
from .shortcut_builder import (
    create_shortcuts_in_destinations,
    copy_files_to_clipboard,
)

__all__ = [
    "AppConfig",
    "CustomDirEntry",
    "find_hotkey_r_root",
    "get_hotkey_r_shortcuts_dir",
    "get_hotkey_r_icon_dir",
    "should_use_hotkey_r_icon_cache",
    "load_app_config",
    "save_app_config",
    "resolve_target_path",
    "get_active_explorer_path",
    "is_virtual_or_cloud_path",
    "get_safe_base_name",
    "resolve_default_icon",
    "prepare_shortcut_icon",
    "extract_icon_png_bytes",
    "create_shortcuts_in_destinations",
    "copy_files_to_clipboard",
]