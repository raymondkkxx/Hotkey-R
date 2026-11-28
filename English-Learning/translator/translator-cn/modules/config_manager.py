# -*- coding: utf-8 -*-
"""
配置管理器：支持首次运行从模板自动生成、热重载及主项目全局 API Key 继承
保持标准 JSON 双引号与 indent=4 缩进，兼容外部 api_key 批量更新脚本
"""
import os
import json
import threading
from typing import Dict, Any, Optional

from .i18n import DEFAULT_WORD_PROMPT_ZH, DEFAULT_SENTENCE_PROMPT_ZH, normalize_lang
from .platform_utils import PathResolver

DEFAULT_CONFIG: Dict[str, Any] = {
    "api_key": "",
    "base_url": "https://api.deepseek.com",
    "model": "deepseek-chat",
    "ui_lang": "zh_CN",
    "auto_kokoro": True,
    "kokoro_silent": True,
    "word_prompt": DEFAULT_WORD_PROMPT_ZH,
    "sentence_prompt": DEFAULT_SENTENCE_PROMPT_ZH,
}


class ConfigManager:
    def __init__(self, config_path: str, example_path: Optional[str] = None):
        self.config_path = os.path.abspath(config_path)
        self.example_path = os.path.abspath(example_path) if example_path else None
        self._lock = threading.Lock()
        self._cache: Dict[str, Any] = {}
        self._last_mtime: float = 0.0
        self._ensure_exists()
        self.reload_if_changed(force=True)

    def _ensure_exists(self):
        if os.path.exists(self.config_path):
            return
        initial = DEFAULT_CONFIG.copy()
        if self.example_path and os.path.exists(self.example_path):
            try:
                with open(self.example_path, "r", encoding="utf-8") as f:
                    tpl = json.load(f)
                    if isinstance(tpl, dict):
                        initial.update(tpl)
            except Exception:
                pass
        self.save_config(initial)

    def reload_if_changed(self, force: bool = False) -> Dict[str, Any]:
        if not os.path.exists(self.config_path):
            self._ensure_exists()
        try:
            mtime = os.path.getmtime(self.config_path)
            if force or mtime > self._last_mtime or not self._cache:
                with open(self.config_path, "r", encoding="utf-8") as f:
                    data = json.load(f)
                merged = DEFAULT_CONFIG.copy()
                if isinstance(data, dict):
                    merged.update(data)
                with self._lock:
                    self._cache = merged
                    self._last_mtime = mtime
        except Exception:
            if not self._cache:
                with self._lock:
                    self._cache = DEFAULT_CONFIG.copy()
        return self.snapshot

    @staticmethod
    def _read_global_fallback_key() -> str:
        global_cfg = PathResolver.find_global_config_path()
        if not global_cfg:
            return ""
        try:
            with open(global_cfg, "r", encoding="utf-8") as f:
                gdata = json.load(f)
            if isinstance(gdata, dict):
                if gdata.get("api_key"):
                    return str(gdata["api_key"]).strip()
                ai_sec = gdata.get("ai")
                if isinstance(ai_sec, dict) and ai_sec.get("api_key"):
                    return str(ai_sec["api_key"]).strip()
        except Exception:
            pass
        return ""

    @property
    def lang(self) -> str:
        return normalize_lang(self.get("ui_lang", "zh_CN"))

    def get(self, key: str, default: Any = None) -> Any:
        with self._lock:
            val = self._cache.get(key, default)
        if key == "api_key" and not str(val or "").strip():
            fallback = self._read_global_fallback_key()
            if fallback:
                return fallback
        return val

    @property
    def snapshot(self) -> Dict[str, Any]:
        with self._lock:
            snap = self._cache.copy()
        if not str(snap.get("api_key", "")).strip():
            fallback = self._read_global_fallback_key()
            if fallback:
                snap["api_key"] = fallback
        return snap

    def save_config(self, config_data: Dict[str, Any]):
        with self._lock:
            merged = DEFAULT_CONFIG.copy()
            merged.update(config_data)
            merged["ui_lang"] = normalize_lang(merged.get("ui_lang", "zh_CN"))
            with open(self.config_path, "w", encoding="utf-8") as f:
                json.dump(merged, f, ensure_ascii=False, indent=4)
            self._cache = merged
            self._last_mtime = os.path.getmtime(self.config_path)

    def save_partial(self, updates: Dict[str, Any]):
        self.reload_if_changed()
        with self._lock:
            raw_local = self._cache.copy()
        raw_local.update(updates)
        self.save_config(raw_local)