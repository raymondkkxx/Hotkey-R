# -*- coding: utf-8 -*-
"""
Translator-CN Modular Package
"""

from .i18n import (
    tr,
    normalize_lang,
    DEFAULT_WORD_PROMPT_ZH,
    DEFAULT_SENTENCE_PROMPT_ZH,
    DEFAULT_WORD_PROMPT_EN,
    DEFAULT_SENTENCE_PROMPT_EN,
)
from .platform_utils import PathResolver, WindowsPlatform, setup_safe_streams
from .config_manager import ConfigManager, DEFAULT_CONFIG, DEFAULT_SECRETS
from .vocab_manager import VocabManager
from .tts_engine import SendToKokoroPlayerThread
from .translator_worker import TranslatorThread
from .http_server import HttpServerThread
from .translator_window import TranslatorWindow
from .settings_dialog import SettingsDialog
from .auto_reloader import AutoReloader

__all__ = [
    "tr",
    "normalize_lang",
    "DEFAULT_WORD_PROMPT_ZH",
    "DEFAULT_SENTENCE_PROMPT_ZH",
    "DEFAULT_WORD_PROMPT_EN",
    "DEFAULT_SENTENCE_PROMPT_EN",
    "PathResolver",
    "WindowsPlatform",
    "setup_safe_streams",
    "ConfigManager",
    "DEFAULT_CONFIG",
    "DEFAULT_SECRETS",
    "VocabManager",
    "SendToKokoroPlayerThread",
    "TranslatorThread",
    "HttpServerThread",
    "TranslatorWindow",
    "SettingsDialog",
    "AutoReloader",
]