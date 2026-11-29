# -*- coding: utf-8 -*-
"""
配置文件 (config/config.json)、密钥文件 (config/secrets.json) 与提示词预设库 (config/presets.json) 持久化管理模块
保持标准 JSON 双引号与 indent=4 缩进，支持自动从旧版根目录迁移与主项目全局配置继承
"""
import os
import json
import shutil
import logging
import threading
from typing import Dict, Any, Optional

from .i18n import DEFAULT_PROMPT_ZH, get_builtin_presets, normalize_lang
from .platform_utils import PathResolver

SECRET_KEYS = {"api_key"}
_PLACEHOLDER_KEYS = {
    "YOUR_DEEPSEEK_API_KEY_HERE",
    "YOUR_API_KEY_HERE",
    "REPLACE_WITH_YOUR_API_KEY",
}

DEFAULT_CONFIG: Dict[str, Any] = {
    "base_url": "https://api.deepseek.com",
    "model_translate": "deepseek-chat",
    "prompt_translate": DEFAULT_PROMPT_ZH,
    "ui_lang": "zh_CN",
    "bypass_proxy": False,
    "timeout_connect": 8,
    "timeout_read": 60,
    "use_stream": True,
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


class PresetManager:
    """用户自定义提示词库持久化管理器"""

    def __init__(self, presets_path: str, legacy_presets_path: Optional[str] = None):
        self.presets_path = os.path.abspath(presets_path)
        self.legacy_presets_path = (
            os.path.abspath(legacy_presets_path)
            if legacy_presets_path
            else os.path.abspath(str(PathResolver.get_service_dir() / "presets.json"))
        )
        self._lock = threading.Lock()
        self._migrate_legacy_presets()

    def _migrate_legacy_presets(self):
        if (
            self.legacy_presets_path != self.presets_path
            and os.path.exists(self.legacy_presets_path)
            and not os.path.exists(self.presets_path)
        ):
            try:
                os.makedirs(os.path.dirname(self.presets_path), exist_ok=True)
                shutil.copy2(self.legacy_presets_path, self.presets_path)
                logging.info(f"已迁移提示词预设库至: {self.presets_path}")
            except Exception as e:
                logging.warning(f"迁移旧版提示词预设库失败: {e}")

    def load_all_presets(self, lang: str = "zh_CN") -> Dict[str, str]:
        presets = get_builtin_presets(lang)
        with self._lock:
            if os.path.exists(self.presets_path):
                try:
                    user_custom = _read_json_dict(self.presets_path)
                    if user_custom is not None:
                        presets.update(user_custom)
                except Exception as e:
                    logging.warning(f"读取用户自定义提示词预设异常: {e}")
        return presets

    def save_user_preset(self, name: str, content: str) -> bool:
        try:
            with self._lock:
                user_custom: Dict[str, str] = {}
                if os.path.exists(self.presets_path):
                    try:
                        loaded = _read_json_dict(self.presets_path)
                        if loaded is not None:
                            user_custom = loaded
                    except Exception:
                        user_custom = {}

                user_custom[f"⭐ {name}"] = content.strip()
                _write_json_dict(self.presets_path, user_custom)
            return True
        except Exception as e:
            logging.error(f"保存自定义提示词失败: {e}")
            return False

    def delete_user_preset(self, key: str) -> bool:
        try:
            with self._lock:
                if not os.path.exists(self.presets_path):
                    return False
                user_custom = _read_json_dict(self.presets_path) or {}
                if key in user_custom:
                    del user_custom[key]
                    _write_json_dict(self.presets_path, user_custom)
                    return True
            return False
        except Exception as e:
            logging.error(f"删除自定义预设失败: {e}")
            return False


class ConfigManager:
    """配置管理器：分离非敏感配置与 API 密钥，支持自动迁移、模板初始化、热重载及全局密钥继承"""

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

        self._cached_config: Dict[str, Any] = {}
        self._cached_secrets: Dict[str, Any] = {}
        self._last_config_mtime: float = 0.0
        self._last_secrets_mtime: float = 0.0
        self._lock = threading.Lock()

        self._migrate_legacy_config()
        self._ensure_config_exists()
        self.reload_if_changed(force=True)

    def _migrate_legacy_config(self):
        """从旧版根目录 config.json 或混存字段中自动拆分 api_key 到 config/secrets.json"""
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
                    existing_key = _normalize_api_key(existing_secrets.get("api_key", ""))
                    if extracted_key and not existing_key:
                        existing_secrets["api_key"] = extracted_key
                        _write_json_dict(self.secrets_path, existing_secrets)
                    logging.info(f"已自动将旧版配置拆分迁移至: {os.path.dirname(self.config_path)}")
        except Exception as e:
            logging.warning(f"迁移旧版配置失败: {e}")

        # 若 config/config.json 中意外仍保留 api_key，自动剥离至 secrets.json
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
        except Exception as e:
            logging.warning(f"剥离配置中的冗余密钥字段失败: {e}")

    def _ensure_config_exists(self):
        if not os.path.exists(self.config_path):
            try:
                initial_data = DEFAULT_CONFIG.copy()
                if self.example_path and os.path.exists(self.example_path):
                    try:
                        tpl_data = _read_json_dict(self.example_path)
                        if tpl_data is not None:
                            for k, v in tpl_data.items():
                                if k not in SECRET_KEYS:
                                    initial_data[k] = v
                    except Exception as tpl_err:
                        logging.warning(f"读取配置模板失败，使用内置默认值: {tpl_err}")

                _write_json_dict(self.config_path, initial_data)
                logging.info(f"已自动生成默认配置文件: {self.config_path}")
            except Exception as e:
                logging.error(f"生成默认配置文件失败: {e}")

        if not os.path.exists(self.secrets_path):
            try:
                initial_secrets = DEFAULT_SECRETS.copy()
                if self.secrets_example_path and os.path.exists(self.secrets_example_path):
                    try:
                        tpl_sec = _read_json_dict(self.secrets_example_path)
                        if tpl_sec is not None:
                            initial_secrets.update(tpl_sec)
                            initial_secrets["api_key"] = _normalize_api_key(initial_secrets.get("api_key", ""))
                    except Exception as sec_err:
                        logging.warning(f"读取密钥模板失败，使用内置默认值: {sec_err}")

                _write_json_dict(self.secrets_path, initial_secrets)
                logging.info(f"已自动生成默认密钥配置文件: {self.secrets_path}")
            except Exception as e:
                logging.error(f"生成默认密钥配置文件失败: {e}")

    def reload_if_changed(self, force: bool = False) -> bool:
        self._ensure_config_exists()
        cfg_exists = os.path.exists(self.config_path)
        sec_exists = os.path.exists(self.secrets_path)
        if not cfg_exists and not sec_exists:
            return False

        try:
            cfg_mtime = os.path.getmtime(self.config_path) if cfg_exists else 0.0
            sec_mtime = os.path.getmtime(self.secrets_path) if sec_exists else 0.0

            cfg_changed = force or cfg_mtime > self._last_config_mtime or not self._cached_config
            sec_changed = force or sec_mtime > self._last_secrets_mtime or not self._cached_secrets

            if not cfg_changed and not sec_changed:
                return False

            new_cfg = None
            new_sec = None

            if cfg_changed and cfg_exists:
                loaded_cfg = _read_json_dict(self.config_path)
                if loaded_cfg is not None:
                    # 防御性检查：若用户手动将 api_key 填入 config.json，顺手迁移到 secrets.json
                    if any(k in loaded_cfg for k in SECRET_KEYS):
                        extra_key = _normalize_api_key(loaded_cfg.get("api_key", ""))
                        loaded_cfg = {k: v for k, v in loaded_cfg.items() if k not in SECRET_KEYS}
                        _write_json_dict(self.config_path, loaded_cfg)
                        cfg_mtime = os.path.getmtime(self.config_path)
                        if extra_key:
                            cur_sec = _read_json_dict(self.secrets_path) or DEFAULT_SECRETS.copy()
                            if not _normalize_api_key(cur_sec.get("api_key", "")):
                                cur_sec["api_key"] = extra_key
                                _write_json_dict(self.secrets_path, cur_sec)
                                sec_changed = True
                                sec_mtime = os.path.getmtime(self.secrets_path)
                    merged_cfg = DEFAULT_CONFIG.copy()
                    merged_cfg.update(loaded_cfg)
                    new_cfg = merged_cfg

            if sec_changed and sec_exists:
                loaded_sec = _read_json_dict(self.secrets_path)
                if loaded_sec is not None:
                    merged_sec = DEFAULT_SECRETS.copy()
                    merged_sec.update(loaded_sec)
                    merged_sec["api_key"] = _normalize_api_key(merged_sec.get("api_key", ""))
                    new_sec = merged_sec

            with self._lock:
                if new_cfg is not None:
                    self._cached_config = new_cfg
                    self._last_config_mtime = cfg_mtime
                if new_sec is not None:
                    self._cached_secrets = new_sec
                    self._last_secrets_mtime = sec_mtime

            logging.info("配置文件加载成功")
            return True
        except Exception as e:
            logging.error(f"加载配置文件异常: {e}")
            return False

    @staticmethod
    def _read_global_fallback_key() -> str:
        global_cfg_path = PathResolver.find_global_config_path()
        if not global_cfg_path:
            return ""
        try:
            gdata = _read_json_dict(str(global_cfg_path))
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
                val = _normalize_api_key(self._cached_secrets.get(key, ""))
            if not val:
                fallback_key = self._read_global_fallback_key()
                if fallback_key:
                    return fallback_key
            return val if key in self._cached_secrets or val else default

        with self._lock:
            return self._cached_config.get(key, default)

    def save_settings(
        self,
        new_api_key: Optional[str] = None,
        new_prompt: Optional[str] = None,
        new_base_url: Optional[str] = None,
        new_model: Optional[str] = None,
        new_ui_lang: Optional[str] = None,
    ) -> bool:
        """
        高兼容局部更新机制：
        - 非敏感配置写入 config/config.json（绝不写入 api_key）
        - API 密钥单独写入 config/secrets.json（严格保持标准 JSON 双引号与 indent=4 缩进）
        """
        try:
            with self._lock:
                # 1. 更新非敏感配置 (config/config.json)
                if any(v is not None for v in (new_prompt, new_base_url, new_model, new_ui_lang)):
                    current_data: Dict[str, Any] = {}
                    if os.path.exists(self.config_path):
                        try:
                            current_data = _read_json_dict(self.config_path) or {}
                        except Exception:
                            current_data = self._cached_config.copy()
                    else:
                        current_data = DEFAULT_CONFIG.copy()

                    for secret_k in SECRET_KEYS:
                        current_data.pop(secret_k, None)

                    if new_prompt is not None:
                        current_data["prompt_translate"] = new_prompt.strip()
                    if new_base_url is not None and new_base_url.strip():
                        current_data["base_url"] = new_base_url.strip()
                    if new_model is not None and new_model.strip():
                        current_data["model_translate"] = new_model.strip()
                    if new_ui_lang is not None:
                        current_data["ui_lang"] = normalize_lang(new_ui_lang)

                    _write_json_dict(self.config_path, current_data)
                    merged_cfg = DEFAULT_CONFIG.copy()
                    merged_cfg.update(current_data)
                    self._cached_config = merged_cfg
                    self._last_config_mtime = os.path.getmtime(self.config_path)

                # 2. 更新密钥配置 (config/secrets.json)
                if new_api_key is not None:
                    current_secrets: Dict[str, Any] = {}
                    if os.path.exists(self.secrets_path):
                        try:
                            current_secrets = _read_json_dict(self.secrets_path) or {}
                        except Exception:
                            current_secrets = self._cached_secrets.copy()
                    else:
                        current_secrets = DEFAULT_SECRETS.copy()

                    current_secrets["api_key"] = _normalize_api_key(new_api_key)
                    _write_json_dict(self.secrets_path, current_secrets)

                    merged_sec = DEFAULT_SECRETS.copy()
                    merged_sec.update(current_secrets)
                    self._cached_secrets = merged_sec
                    self._last_secrets_mtime = os.path.getmtime(self.secrets_path)

            logging.info("配置中心数据已成功写入 config/config.json 与 config/secrets.json")
            return True
        except Exception as e:
            logging.error(f"写入配置文件异常: {e}")
            return False

    @property
    def snapshot(self) -> Dict[str, Any]:
        with self._lock:
            snap = self._cached_config.copy()
            api_key = _normalize_api_key(self._cached_secrets.get("api_key", ""))
        if not api_key:
            api_key = self._read_global_fallback_key()
        snap["api_key"] = api_key
        return snap
