# -*- coding: utf-8 -*-
"""
Replace Translator Service Modular Package
"""

from .i18n import tr, get_builtin_presets, normalize_lang, DEFAULT_PROMPT_ZH, DEFAULT_PROMPT_EN
from .platform_utils import WindowsPlatform, PathResolver
from .config_manager import ConfigManager, PresetManager, DEFAULT_CONFIG, DEFAULT_SECRETS
from .translator_engine import DeepSeekTranslateEngine
from .settings_ui import SettingsDialog
from .tray_service import SystemTrayService, MultiFileWatcher, ServerThread

__all__ = [
    "tr",
    "get_builtin_presets",
    "normalize_lang",
    "DEFAULT_PROMPT_ZH",
    "DEFAULT_PROMPT_EN",
    "WindowsPlatform",
    "PathResolver",
    "ConfigManager",
    "PresetManager",
    "DEFAULT_CONFIG",
    "DEFAULT_SECRETS",
    "DeepSeekTranslateEngine",
    "SettingsDialog",
    "SystemTrayService",
    "MultiFileWatcher",
    "ServerThread",
]