# -*- coding: utf-8 -*-
"""
Modular Qt UI package for Google Lens Local Microservice.
"""

from __future__ import annotations

from .tray_and_toast import (
    create_fallback_icon,
    resolve_tray_icon,
    make_grayscale_icon,
    render_badged_tray_icon,
    ModernToastWidget,
)
from .batch_menu_dialog import BatchLensMenuDialog
from .pause_manager_dialog import PauseSaveManagerDialog

__all__ = [
    "create_fallback_icon",
    "resolve_tray_icon",
    "make_grayscale_icon",
    "render_badged_tray_icon",
    "ModernToastWidget",
    "BatchLensMenuDialog",
    "PauseSaveManagerDialog",
]