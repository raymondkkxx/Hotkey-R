# -*- coding: utf-8 -*-
"""
Windows 平台底层适配、控制台标准流接管、内核单实例互斥锁与跨层级路径寻踪
"""
import os
import sys
import time
import ctypes
import urllib.request
from pathlib import Path
from typing import Optional, List


class SafeStream:
    """接管标准流，当终端关闭或 pythonw 句柄失效时自动重定向至日志文件，杜绝 WinError 6 静默闪退"""

    def __init__(self, original_stream, log_path: str):
        self.original_stream = original_stream
        self.log_path = log_path

    def write(self, s: str):
        if not s:
            return
        if self.original_stream is not None:
            try:
                self.original_stream.write(s)
                self.original_stream.flush()
                return
            except Exception:
                self.original_stream = None
        try:
            os.makedirs(os.path.dirname(self.log_path), exist_ok=True)
            with open(self.log_path, "a", encoding="utf-8", errors="ignore") as f:
                f.write(s)
        except Exception:
            pass

    def flush(self):
        if self.original_stream is not None:
            try:
                self.original_stream.flush()
            except Exception:
                self.original_stream = None

    def isatty(self) -> bool:
        return False


def setup_safe_streams(log_path: str):
    os.makedirs(os.path.dirname(log_path), exist_ok=True)
    sys.stdout = SafeStream(sys.stdout, log_path)
    sys.stderr = SafeStream(sys.stderr, log_path)


class PathResolver:
    """动态路径解析器：彻底消除用户名与目录嵌套层级硬编码"""

    @staticmethod
    def get_service_dir() -> Path:
        """返回当前模块目录 (<ProjectRoot>/English-Learning/translator/translator-cn)"""
        return Path(__file__).resolve().parent.parent

    @classmethod
    def get_config_dir(cls) -> Path:
        """返回配置目录 (<ServiceDir>/config)"""
        config_dir = cls.get_service_dir() / "config"
        config_dir.mkdir(parents=True, exist_ok=True)
        return config_dir

    @classmethod
    def get_data_dir(cls) -> Path:
        """返回运行时数据目录 (<ServiceDir>/data)"""
        data_dir = cls.get_service_dir() / "data"
        data_dir.mkdir(parents=True, exist_ok=True)
        return data_dir

    @classmethod
    def get_project_root(cls) -> Path:
        """向上递归查找主项目根目录（通过特征目录/入口文件识别）"""
        service_dir = cls.get_service_dir()
        root_markers = ("Hotkey-R.ahk", "Z-Resources", "Z-Config", "ahk_core", "main.ahk")

        for candidate in [service_dir, *service_dir.parents]:
            if any((candidate / m).exists() for m in root_markers):
                return candidate

        # 仅在父级目录中回退检查 config 目录，避免命中当前服务自身的 config/
        for candidate in service_dir.parents:
            if (candidate / "config").exists():
                return candidate

        if len(service_dir.parents) >= 3:
            return service_dir.parents[2]
        return service_dir.parent

    @classmethod
    def find_icon_path(cls, icon_filename: str = "translator.png") -> Optional[Path]:
        service_dir = cls.get_service_dir()
        project_root = cls.get_project_root()

        candidates: List[Path] = [
            service_dir / icon_filename,
            service_dir / "Z-Resources" / icon_filename,
            project_root / "Z-Resources" / "icons" / icon_filename,
            project_root / "Z-Resources" / "photo" / icon_filename,
            project_root / "photo" / icon_filename,
            project_root / icon_filename,
        ]
        for p in candidates:
            if p.is_file():
                return p
        return None

    @classmethod
    def find_kokoro_player_script(cls) -> Path:
        """动态寻踪 Kokoro TTS 独立播放器脚本"""
        service_dir = cls.get_service_dir()
        project_root = cls.get_project_root()

        candidates: List[Path] = [
            project_root / "kokoro_tts" / "tts_player.py",
            project_root / "English-Learning" / "kokoro_tts" / "tts_player.py",
            project_root / "tools" / "kokoro_tts" / "tts_player.py",
            service_dir.parent / "kokoro_tts" / "tts_player.py",
        ]
        for p in candidates:
            if p.is_file():
                return p
        return candidates[0]

    @classmethod
    def find_global_config_path(cls) -> Optional[Path]:
        """查找主项目统一全局配置文件（供 API Key 跨模块继承）"""
        project_root = cls.get_project_root()
        candidates = [
            project_root / "config" / "secrets.json",
            project_root / "config" / "user_config.json",
            project_root / "Z-Config" / "api_config.json",
            project_root / "Z-Config" / "config.json",
        ]
        for p in candidates:
            if p.is_file():
                return p
        return None


class WindowsPlatform:
    """Windows 原生单实例互斥锁与跨进程调度"""

    _mutex_handle = None

    @classmethod
    def acquire_single_instance_mutex(
        cls,
        mutex_name: str = "Local\\DeepSeek_Qt_Translator_Mutex",
        retries: int = 2,
        delay: float = 0.2,
    ) -> bool:
        if sys.platform != "win32":
            return True

        kernel32 = ctypes.windll.kernel32
        ERROR_ALREADY_EXISTS = 183

        for i in range(retries + 1):
            cls._mutex_handle = kernel32.CreateMutexW(None, False, mutex_name)
            last_error = kernel32.GetLastError()
            if last_error != ERROR_ALREADY_EXISTS:
                return True

            if cls._mutex_handle:
                kernel32.CloseHandle(cls._mutex_handle)
                cls._mutex_handle = None

            if i < retries:
                time.sleep(delay)

        return False

    @classmethod
    def release_mutex(cls):
        if sys.platform == "win32" and cls._mutex_handle:
            try:
                ctypes.windll.kernel32.CloseHandle(cls._mutex_handle)
            except Exception:
                pass
            cls._mutex_handle = None

    @staticmethod
    def notify_existing_instance_and_exit(port: int = 54321):
        try:
            req = urllib.request.Request(f"http://127.0.0.1:{port}/reload", data=b"", method="POST")
            with urllib.request.urlopen(req, timeout=1.5):
                pass
        except Exception:
            pass
        sys.exit(0)