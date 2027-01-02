# -*- coding: utf-8 -*-
"""Modular core package for Hotkey-R paste-image service."""

from .clipboard import read_clipboard_payload
from .config import (
    MAX_BODY_BYTES,
    MUTEX_NAME,
    PID_FILE,
    PORT,
    load_config,
    resolve_valid_target_dir,
    save_config_key,
    send_toast,
    trim_working_set,
)
from .dialogs import (
    focus_owner_popup,
    show_native_pick_folder_dialog,
    show_native_save_png_dialog,
)
from .naming import (
    atomic_write_bytes,
    make_default_stem,
    make_unique_path,
    notify_shell_created,
    notify_shell_dir_updated,
)
from .png_codec import save_image_file_as_png

__all__ = [
    "MAX_BODY_BYTES",
    "MUTEX_NAME",
    "PID_FILE",
    "PORT",
    "atomic_write_bytes",
    "focus_owner_popup",
    "load_config",
    "make_default_stem",
    "make_unique_path",
    "notify_shell_created",
    "notify_shell_dir_updated",
    "read_clipboard_payload",
    "resolve_valid_target_dir",
    "save_config_key",
    "save_image_file_as_png",
    "send_toast",
    "show_native_pick_folder_dialog",
    "show_native_save_png_dialog",
    "trim_working_set",
]