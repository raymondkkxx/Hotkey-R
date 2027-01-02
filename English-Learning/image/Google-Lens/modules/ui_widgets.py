# -*- coding: utf-8 -*-
"""
Modern Qt UI Components & Tray Badge Renderer (Facade Entry Point).
Keeps full backward compatibility with lens_server.py while delegating all
implementations to modular submodules under modules/ui/.
"""

from __future__ import annotations

from .ui import (
    create_fallback_icon,
    resolve_tray_icon,
    make_grayscale_icon,
    render_badged_tray_icon,
    ModernToastWidget,
    BatchLensMenuDialog,
    PauseSaveManagerDialog,
)

__all__ = [
    "create_fallback_icon",
    "resolve_tray_icon",
    "make_grayscale_icon",
    "render_badged_tray_icon",
    "ModernToastWidget",
    "BatchLensMenuDialog",
    "PauseSaveManagerDialog",
]