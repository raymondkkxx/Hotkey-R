# -*- coding: utf-8 -*-
"""
配置文件 (config.json) 与提示词预设库 (presets.json) 持久化管理模块
保持与外部 API Key 批量更新脚本 100% 正则兼容，并支持主项目全局配置继承
"""
import os
import json
import logging
import threading
from typing import Dict, Any, Optional

from .i18n import DEFAULT_PROMPT_ZH, get_builtin_presets, normalize_lang
from .platform_utils import PathResolver

DEFAULT_CONFIG: Dict[str, Any] = {
    "api_key": "",
    "base_url": "https://api.deepseek.com",
    "model_translate": "deepseek-chat",
    "prompt_translate": DEFAULT_PROMPT_ZH,
    "ui_lang": "zh_CN",
    "bypass_proxy": False,
    "timeout_connect": 8,
    "timeout_read": 60,
    "use_stream": True,
}


class PresetManager:
    """用户自定义提示词库持久化管理器"""

    def __init__(self, presets_path: str):
        self.presets_path = os.path.abspath(presets_path)
        self._lock = threading.Lock()

    def load_all_presets(self, lang: str = "zh_CN") -> Dict[str, str]:
        presets = get_builtin_presets(lang)
        with self._lock:
            if os.path.exists(self.presets_path):
                try:
                    with open(self.presets_path, "r", encoding="utf-8") as f:
                        user_custom = json.load(f)
                        if isinstance(user_custom, dict):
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
                        with open(self.presets_path, "r", encoding="utf-8") as f:
                            user_custom = json.load(f)
                    except Exception:
                        user_custom = {}

                user_custom[f"⭐ {name}"] = content.strip()
                with open(self.presets_path, "w", encoding="utf-8") as f:
                    json.dump(user_custom, f, ensure_ascii=False, indent=4)
            return True
        except Exception as e:
            logging.error(f"保存自定义提示词失败: {e}")
            return False

    def delete_user_preset(self, key: str) -> bool:
        try:
            with self._lock:
                if not os.path.exists(self.presets_path):
                    return False
                with open(self.presets_path, "r", encoding="utf-8") as f:
                    user_custom = json.load(f)
                if key in user_custom:
                    del user_custom[key]
                    with open(self.presets_path, "w", encoding="utf-8") as f:
                        json.dump(user_custom, f, ensure_ascii=False, indent=4)
                    return True
            return False
        except Exception as e:
            logging.error(f"删除自定义预设失败: {e}")
            return False


class ConfigManager:
    """配置管理器：支持首次运行自动从模板生成、热重载及全局密钥继承"""

    def __init__(self, config_path: str, example_path: Optional[str] = None):
        self.config_path = os.path.abspath(config_path)
        self.example_path = os.path.abspath(example_path) if example_path else None
        self._cached_config: Dict[str, Any] = {}
        self._last_mtime: float = 0.0
        self._lock = threading.Lock()
        self._ensure_config_exists()
        self.reload_if_changed(force=True)

    def _ensure_config_exists(self):
        if os.path.exists(self.config_path):
            return
        try:
            initial_data = DEFAULT_CONFIG.copy()
            if self.example_path and os.path.exists(self.example_path):
                try:
                    with open(self.example_path, "r", encoding="utf-8") as src:
                        tpl_data = json.load(src)
                        if isinstance(tpl_data, dict):
                            initial_data.update(tpl_data)
                except Exception as tpl_err:
                    logging.warning(f"读取配置模板失败，使用内置默认值: {tpl_err}")

            with open(self.config_path, "w", encoding="utf-8") as dst:
                json.dump(initial_data, dst, ensure_ascii=False, indent=4)
            logging.info(f"已自动生成默认配置文件: {self.config_path}")
        except Exception as e:
            logging.error(f"生成默认配置文件失败: {e}")

    def reload_if_changed(self, force: bool = False) -> bool:
        if not os.path.exists(self.config_path):
            return False
        try:
            current_mtime = os.path.getmtime(self.config_path)
            if force or current_mtime > self._last_mtime:
                with open(self.config_path, "r", encoding="utf-8") as f:
                    new_data = json.load(f)
                with self._lock:
                    self._cached_config = new_data
                    self._last_mtime = current_mtime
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
            with open(global_cfg_path, "r", encoding="utf-8") as f:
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
            val = self._cached_config.get(key, default)

        # 若本地未填写 api_key，自动尝试从主项目全局配置继承
        if key == "api_key" and not str(val or "").strip():
            fallback_key = self._read_global_fallback_key()
            if fallback_key:
                return fallback_key
        return val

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
        严格保持标准 JSON 双引号与 indent=4 缩进，兼容外部批量更新 api_key 的正则替换脚本
        """
        try:
            with self._lock:
                current_data: Dict[str, Any] = {}
                if os.path.exists(self.config_path):
                    try:
                        with open(self.config_path, "r", encoding="utf-8") as f:
                            current_data = json.load(f)
                    except Exception:
                        current_data = self._cached_config.copy()
                else:
                    current_data = DEFAULT_CONFIG.copy()

                if new_api_key is not None:
                    current_data["api_key"] = new_api_key.strip()
                if new_prompt is not None:
                    current_data["prompt_translate"] = new_prompt.strip()
                if new_base_url is not None and new_base_url.strip():
                    current_data["base_url"] = new_base_url.strip()
                if new_model is not None and new_model.strip():
                    current_data["model_translate"] = new_model.strip()
                if new_ui_lang is not None:
                    current_data["ui_lang"] = normalize_lang(new_ui_lang)

                with open(self.config_path, "w", encoding="utf-8") as f:
                    json.dump(current_data, f, ensure_ascii=False, indent=4)

                self._cached_config = current_data
                self._last_mtime = os.path.getmtime(self.config_path)

            logging.info("配置中心数据已成功写入 config.json")
            return True
        except Exception as e:
            logging.error(f"写入 config.json 异常: {e}")
            return False

    @property
    def snapshot(self) -> Dict[str, Any]:
        with self._lock:
            snap = self._cached_config.copy()
        if not str(snap.get("api_key", "")).strip():
            fallback_key = self._read_global_fallback_key()
            if fallback_key:
                snap["api_key"] = fallback_key
        return snap