# -*- coding: utf-8 -*-
"""
Persistent UI configuration (with automatic migration from icon_layout_config.json)
and non-blocking toast notification helper.
"""

import json
import threading
import urllib.request

from .constants import (
    CONFIG_FILE,
    DEFAULT_TRANSPARENCY,
    LEGACY_CONFIG_FILE,
    NOTIFICATION_PORT,
)

VALID_PREVIEW_MODES = ("full", "image", "pure_file")


def clamp_transparency(val) -> int:
    try:
        v = int(val)
    except Exception:
        v = DEFAULT_TRANSPARENCY
    return max(0, min(95, v))


def normalize_preview_mode(mode) -> str:
    if isinstance(mode, str) and mode in VALID_PREVIEW_MODES:
        return mode
    return "full"


def load_ui_config() -> dict:
    defaults = {
        "transparency": DEFAULT_TRANSPARENCY,
        "lock_aspect": True,
        "auto_save": True,
        "auto_reload_ahk": True,
        "show_polar_grid": True,
        "snap_guides": True,
        "show_panel_bounds": True,
        "preview_mode": "full",
    }

    source_file = CONFIG_FILE if CONFIG_FILE.is_file() else (
        LEGACY_CONFIG_FILE if LEGACY_CONFIG_FILE.is_file() else None
    )
    if source_file is not None:
        try:
            data = json.loads(source_file.read_text(encoding="utf-8"))
            if isinstance(data, dict):
                defaults.update(data)
        except Exception:
            pass

    defaults["transparency"] = clamp_transparency(defaults.get("transparency", DEFAULT_TRANSPARENCY))
    defaults["preview_mode"] = normalize_preview_mode(defaults.get("preview_mode", "full"))

    # Auto-persist migrated config into icon-layout_config.json
    if source_file == LEGACY_CONFIG_FILE and not CONFIG_FILE.is_file():
        save_ui_config(defaults)

    return defaults


def save_ui_config(cfg: dict):
    try:
        CONFIG_FILE.write_text(json.dumps(cfg, indent=2, ensure_ascii=False), encoding="utf-8")
    except Exception:
        pass


def send_toast_notification(text: str, duration: int = 1600, tip_type: str = "info"):
    def _worker():
        payload = json.dumps({
            "text": text,
            "duration": duration,
            "type": tip_type,
        }, ensure_ascii=False).encode("utf-8")
        url = f"http://127.0.0.1:{NOTIFICATION_PORT}/toast"
        req = urllib.request.Request(
            url,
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