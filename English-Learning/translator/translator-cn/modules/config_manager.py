# -*- coding: utf-8 -*-
"""
配置管理器：将非敏感配置 (config/config.json) 与 API 密钥 (config/secrets.json) 拆分管理
支持旧版根目录配置自动迁移、首次运行从模板生成、双文件热重载及主项目全局 API Key 继承
"""
import os
import json
import threading
from typing import Dict, Any, Optional

from .i18n import DEFAULT_WORD_PROMPT_ZH, DEFAULT_SENTENCE_PROMPT_ZH, normalize_lang
from .platform_utils import PathResolver

SECRET_KEYS = {"api_key"}
_PLACEHOLDER_KEYS = {
    "YOUR_DEEPSEEK_API_KEY_HERE",
    "YOUR_API_KEY_HERE",
    "REPLACE_WITH_YOUR_API_KEY",
}

DEFAULT_CONFIG: Dict[str, Any] = {
    "base_url": "https://api.deepseek.com",
    "model": "deepseek-chat",
    "ui_lang": "zh_CN",
    "auto_kokoro": True,
    "kokoro_silent": True,
    "word_prompt": DEFAULT_WORD_PROMPT_ZH,
    "sentence_prompt": DEFAULT_SENTENCE_PROMPT_ZH,
}

DEFAULT_SECRETS: Dict[str, Any] = {
    "api_key": "",
}


def _normalize_api_key(val: Any) -> str:
    text = str(val or "").strip()
    if text in _PLACEHOLDER_KEYS:
        return ""
    return text


def _read_json_dict(path: str) -> Optional[Dict[str, Any]]:
    if not path or not os.path.exists(path):
        return None
    with open(path, "r", encoding="utf-8") as f:
        data = json.load(f)
    return data if isinstance(data, dict) else None


def _write_json_dict(path: str, data: Dict[str, Any]):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=4)


class ConfigManager:
    def __init__(
        self,
        config_path: str,
        secrets_path: Optional[str] = None,
        example_path: Optional[str] = None,
        secrets_example_path: Optional[str] = None,
        legacy_config_path: Optional[str] = None,
    ):
        self.config_path = os.path.abspath(config_path)
        config_dir = os.path.dirname(self.config_path)
        self.secrets_path = os.path.abspath(secrets_path) if secrets_path else os.path.join(config_dir, "secrets.json")
        self.example_path = os.path.abspath(example_path) if example_path else None
        self.secrets_example_path = (
            os.path.abspath(secrets_example_path) if secrets_example_path else None
        )
        self.legacy_config_path = (
            os.path.abspath(legacy_config_path)
            if legacy_config_path
            else os.path.abspath(str(PathResolver.get_service_dir() / "config.json"))
        )

        self._lock = threading.RLock()
        self._cache: Dict[str, Any] = {}
        self._secrets_cache: Dict[str, Any] = {}
        self._last_config_mtime: float = 0.0
        self._last_secrets_mtime: float = 0.0

        self._migrate_legacy_config()
        self._ensure_exists()
        self.reload_if_changed(force=True)

    def _migrate_legacy_config(self):
        try:
            if (
                self.legacy_config_path != self.config_path
                and os.path.exists(self.legacy_config_path)
                and not os.path.exists(self.config_path)
            ):
                legacy_data = _read_json_dict(self.legacy_config_path)
                if legacy_data is not None:
                    extracted_key = _normalize_api_key(legacy_data.get("api_key", ""))
                    non_secret = {k: v for k, v in legacy_data.items() if k not in SECRET_KEYS}
                    _write_json_dict(self.config_path, non_secret)

                    existing_secrets = _read_json_dict(self.secrets_path) or {}
                    if extracted_key and not _normalize_api_key(existing_secrets.get("api_key", "")):
                        existing_secrets["api_key"] = extracted_key
                        _write_json_dict(self.secrets_path, existing_secrets)
        except Exception:
            pass

        try:
            if os.path.exists(self.config_path):
                cfg_data = _read_json_dict(self.config_path)
                if cfg_data is not None and any(k in cfg_data for k in SECRET_KEYS):
                    extracted_key = _normalize_api_key(cfg_data.get("api_key", ""))
                    clean_cfg = {k: v for k, v in cfg_data.items() if k not in SECRET_KEYS}
                    _write_json_dict(self.config_path, clean_cfg)
                    if extracted_key:
                        sec_data = _read_json_dict(self.secrets_path) or DEFAULT_SECRETS.copy()
                        if not _normalize_api_key(sec_data.get("api_key", "")):
                            sec_data["api_key"] = extracted_key
                            _write_json_dict(self.secrets_path, sec_data)
        except Exception:
            pass

    def _ensure_exists(self):
        if not os.path.exists(self.config_path):
            initial = DEFAULT_CONFIG.copy()
            if self.example_path and os.path.exists(self.example_path):
                try:
                    tpl = _read_json_dict(self.example_path)
                    if tpl is not None:
                        for k, v in tpl.items():
                            if k not in SECRET_KEYS:
                                initial[k] = v
                except Exception:
                    pass
            self._write_non_secret_unlocked(initial)

        if not os.path.exists(self.secrets_path):
            initial_sec = DEFAULT_SECRETS.copy()
            if self.secrets_example_path and os.path.exists(self.secrets_example_path):
                try:
                    tpl_sec = _read_json_dict(self.secrets_example_path)
                    if tpl_sec is not None:
                        initial_sec.update(tpl_sec)
                        initial_sec["api_key"] = _normalize_api_key(initial_sec.get("api_key", ""))
                except Exception:
                    pass
            self._write_secrets_unlocked(initial_sec)

    def _write_non_secret_unlocked(self, config_data: Dict[str, Any]):
        merged = DEFAULT_CONFIG.copy()
        for k, v in config_data.items():
            if k not in SECRET_KEYS:
                merged[k] = v
        merged["ui_lang"] = normalize_lang(merged.get("ui_lang", "zh_CN"))
        _write_json_dict(self.config_path, merged)
        self._cache = merged
        self._last_config_mtime = os.path.getmtime(self.config_path)

    def _write_secrets_unlocked(self, secrets_data: Dict[str, Any]):
        merged = DEFAULT_SECRETS.copy()
        merged.update(secrets_data)
        merged["api_key"] = _normalize_api_key(merged.get("api_key", ""))
        _write_json_dict(self.secrets_path, merged)
        self._secrets_cache = merged
        self._last_secrets_mtime = os.path.getmtime(self.secrets_path)

    def reload_if_changed(self, force: bool = False) -> Dict[str, Any]:
        self._ensure_exists()
        try:
            cfg_mtime = os.path.getmtime(self.config_path) if os.path.exists(self.config_path) else 0.0
            sec_mtime = os.path.getmtime(self.secrets_path) if os.path.exists(self.secrets_path) else 0.0

            cfg_changed = force or cfg_mtime > self._last_config_mtime or not self._cache
            sec_changed = force or sec_mtime > self._last_secrets_mtime or not self._secrets_cache

            if cfg_changed and os.path.exists(self.config_path):
                data = _read_json_dict(self.config_path)
                if data is not None:
                    if any(k in data for k in SECRET_KEYS):
                        extra_key = _normalize_api_key(data.get("api_key", ""))
                        data = {k: v for k, v in data.items() if k not in SECRET_KEYS}
                        _write_json_dict(self.config_path, data)
                        cfg_mtime = os.path.getmtime(self.config_path)
                        if extra_key:
                            cur_sec = _read_json_dict(self.secrets_path) or DEFAULT_SECRETS.copy()
                            if not _normalize_api_key(cur_sec.get("api_key", "")):
                                cur_sec["api_key"] = extra_key
                                _write_json_dict(self.secrets_path, cur_sec)
                                sec_changed = True
                                sec_mtime = os.path.getmtime(self.secrets_path)
                    merged = DEFAULT_CONFIG.copy()
                    merged.update(data)
                    with self._lock:
                        self._cache = merged
                        self._last_config_mtime = cfg_mtime

            if sec_changed and os.path.exists(self.secrets_path):
                sec_data = _read_json_dict(self.secrets_path)
                if sec_data is not None:
                    merged_sec = DEFAULT_SECRETS.copy()
                    merged_sec.update(sec_data)
                    merged_sec["api_key"] = _normalize_api_key(merged_sec.get("api_key", ""))
                    with self._lock:
                        self._secrets_cache = merged_sec
                        self._last_secrets_mtime = sec_mtime
        except Exception:
            with self._lock:
                if not self._cache:
                    self._cache = DEFAULT_CONFIG.copy()
                if not self._secrets_cache:
                    self._secrets_cache = DEFAULT_SECRETS.copy()
        return self.snapshot

    @staticmethod
    def _read_global_fallback_key() -> str:
        global_cfg = PathResolver.find_global_config_path()
        if not global_cfg:
            return ""
        try:
            gdata = _read_json_dict(str(global_cfg))
            if gdata:
                if gdata.get("api_key"):
                    return _normalize_api_key(gdata["api_key"])
                ai_sec = gdata.get("ai")
                if isinstance(ai_sec, dict) and ai_sec.get("api_key"):
                    return _normalize_api_key(ai_sec["api_key"])
        except Exception:
            pass
        return ""

    @property
    def lang(self) -> str:
        return normalize_lang(self.get("ui_lang", "zh_CN"))

    def get(self, key: str, default: Any = None) -> Any:
        if key in SECRET_KEYS:
            with self._lock:
                val = _normalize_api_key(self._secrets_cache.get(key, ""))
            if not val:
                fallback = self._read_global_fallback_key()
                if fallback:
                    return fallback
            return val if key in self._secrets_cache or val else default

        with self._lock:
            return self._cache.get(key, default)

    @property
    def snapshot(self) -> Dict[str, Any]:
        with self._lock:
            snap = self._cache.copy()
            api_key = _normalize_api_key(self._secrets_cache.get("api_key", ""))
        if not api_key:
            api_key = self._read_global_fallback_key()
        snap["api_key"] = api_key
        return snap

    def save_config(self, config_data: Dict[str, Any]):
        with self._lock:
            non_secret = {k: v for k, v in config_data.items() if k not in SECRET_KEYS}
            self._write_non_secret_unlocked(non_secret)
            if "api_key" in config_data:
                sec_data = self._secrets_cache.copy()
                sec_data["api_key"] = _normalize_api_key(config_data.get("api_key", ""))
                self._write_secrets_unlocked(sec_data)

    def save_partial(self, updates: Dict[str, Any]):
        self.reload_if_changed()
        with self._lock:
            non_secret_updates = {k: v for k, v in updates.items() if k not in SECRET_KEYS}
            if non_secret_updates:
                raw_local = self._cache.copy()
                raw_local.update(non_secret_updates)
                self._write_non_secret_unlocked(raw_local)

            if "api_key" in updates:
                raw_sec = self._secrets_cache.copy()
                raw_sec["api_key"] = _normalize_api_key(updates.get("api_key", ""))
                self._write_secrets_unlocked(raw_sec)
