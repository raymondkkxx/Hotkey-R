# -*- coding: utf-8 -*-
"""
Windows 系统底层交互、单实例互斥体、跨层级路径解析与非阻塞气泡通知
"""
import os
import sys
import time
import ctypes
import tempfile
import subprocess
from pathlib import Path
from typing import Optional, List


class PathResolver:
    """动态路径寻踪器：消除所有硬编码用户名与目录深度依赖"""

    @staticmethod
    def get_service_dir() -> Path:
        """返回当前服务目录 (<ProjectRoot>/English-Learning/translator/replace)"""
        return Path(__file__).resolve().parent.parent

    @classmethod
    def get_config_dir(cls) -> Path:
        """返回配置目录 (<ServiceDir>/config)"""
        config_dir = cls.get_service_dir() / "config"
        config_dir.mkdir(parents=True, exist_ok=True)
        return config_dir

    @classmethod
    def get_project_root(cls) -> Path:
        """
        向上递归查找主项目根目录（通过特征文件/目录识别，兼容任意嵌套深度）
        """
        service_dir = cls.get_service_dir()
        root_markers = ("Hotkey-R.ahk", "Z-Resources", "Z-Config", "ahk_core", "main.ahk")

        for candidate in [service_dir, *service_dir.parents]:
            if any((candidate / m).exists() for m in root_markers):
                return candidate

        # 仅在父级目录中回退检查 config 目录，避免命中当前服务自身的 config/
        for candidate in service_dir.parents:
            if (candidate / "config").exists():
                return candidate

        # 回退三级目录 (<Root>/English-Learning/translator/replace -> <Root>)
        if len(service_dir.parents) >= 3:
            return service_dir.parents[2]
        return service_dir.parent

    @classmethod
    def find_icon_path(cls, icon_filename: str = "replace.png") -> Optional[Path]:
        """多级智能寻踪托盘图标路径"""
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

        for path in candidates:
            if path.is_file():
                return path
        return None

    @classmethod
    def find_global_config_path(cls) -> Optional[Path]:
        """查找主项目统一全局配置文件（供 API Key 跨模块自动继承）"""
        project_root = cls.get_project_root()
        candidates = [
            project_root / "config" / "secrets.json",
            project_root / "config" / "user_config.json",
            project_root / "Z-Config" / "api_config.json",
            project_root / "Z-Config" / "config.json",
        ]
        for path in candidates:
            if path.is_file():
                return path
        return None

    @staticmethod
    def resolve_ahk_v2_exe() -> Optional[str]:
        """动态定位本机 AutoHotkey v2 解释器路径"""
        pf = os.environ.get("ProgramFiles", r"C:\Program Files")
        pf86 = os.environ.get("ProgramFiles(x86)", r"C:\Program Files (x86)")
        local_app = os.environ.get("LOCALAPPDATA", "")

        candidates = [
            os.path.join(pf, "AutoHotkey", "v2", "AutoHotkey64.exe"),
            os.path.join(pf, "AutoHotkey", "v2", "AutoHotkey32.exe"),
            os.path.join(pf86, "AutoHotkey", "v2", "AutoHotkey64.exe"),
            os.path.join(pf86, "AutoHotkey", "v2", "AutoHotkey32.exe"),
            os.path.join(local_app, "Programs", "AutoHotkey", "v2", "AutoHotkey64.exe"),
        ]
        for exe in candidates:
            if exe and os.path.isfile(exe):
                return exe
        return None


class WindowsPlatform:
    """Windows 原生 API 封装与环境初始化"""

    _mutex_handle = None

    @staticmethod
    def init_dpi_awareness():
        """启用 Windows Per-Monitor V2 高 DPI 感知，确保托盘图标与 GUI 字体清晰锐利"""
        try:
            ctypes.windll.user32.SetProcessDpiAwarenessContext(ctypes.c_void_p(-4))
        except Exception:
            try:
                ctypes.windll.shcore.SetProcessDpiAwareness(2)
            except Exception:
                pass

    @classmethod
    def acquire_single_instance_mutex(
        cls,
        mutex_name: str = "Local\\DeepSeek_Translate_Service_Mutex",
        retries: int = 3,
        delay: float = 0.25,
    ) -> bool:
        """利用系统内核互斥体确保单进程运行，避免端口冲突"""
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
        """安全释放系统互斥体"""
        if cls._mutex_handle:
            try:
                ctypes.windll.kernel32.CloseHandle(cls._mutex_handle)
            except Exception:
                pass
            cls._mutex_handle = None

    @staticmethod
    def show_message_box(title: str, message: str, flags: int = 0x00000010):
        ctypes.windll.user32.MessageBoxW(0, message, title, flags)

    @staticmethod
    def show_ahk_bubble(message: str, duration_ms: int = 2000):
        """跨进程调用 AHK v2 气泡通知 (非阻塞，优先直接调用 AHK 解释器)"""
        escaped = str(message).replace('"', '`"').replace("\n", "`n")
        ahk_code = (
            "#Requires AutoHotkey v2.0\n"
            "#NoTrayIcon\n"
            f'ToolTip("{escaped}")\n'
            f"Sleep({int(duration_ms)})\n"
            "ExitApp()\n"
        )
        try:
            bubble_file = os.path.join(tempfile.gettempdir(), "replace_translator_bubble.ahk")
            with open(bubble_file, "w", encoding="utf-8-sig") as f:
                f.write(ahk_code)

            ahk_exe = PathResolver.resolve_ahk_v2_exe()
            if ahk_exe:
                creation_flags = 0x08000000 if sys.platform == "win32" else 0
                subprocess.Popen([ahk_exe, bubble_file], creationflags=creation_flags)
            else:
                os.startfile(bubble_file)
        except Exception:
            pass