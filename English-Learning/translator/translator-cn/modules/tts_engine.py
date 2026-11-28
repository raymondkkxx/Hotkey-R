# -*- coding: utf-8 -*-
"""
Kokoro TTS 后台直读桥接模块
向端口 54322 的 Kokoro TTS 服务推送文本并直接后台朗读，不弹出 Kokoro 面板
"""
import os
import sys
import time
import ctypes
import subprocess
import urllib.request
from ctypes import wintypes
from typing import Optional, Set

from PyQt6.QtCore import QThread, pyqtSignal

from .i18n import tr
from .platform_utils import PathResolver


class SendToKokoroPlayerThread(QThread):
    """向端口 54322 的 Kokoro TTS 服务静默推送朗读文本（未启动时后台拉起，不展示 GUI 面板）"""

    success_signal = pyqtSignal()
    error_signal = pyqtSignal(str)

    def __init__(
        self,
        text: str,
        lang: str = "zh_CN",
        script_path: Optional[str] = None,
        silent: bool = True,
    ):
        super().__init__()
        self.text = text
        self.lang = lang
        self.silent = silent
        self.script_path = script_path or str(PathResolver.find_kokoro_player_script())

    @staticmethod
    def _find_visible_kokoro_windows() -> Set[int]:
        """枚举当前所有可见的外部 Kokoro TTS 顶层窗口句柄（排除本进程窗口）"""
        hwnds: Set[int] = set()
        if sys.platform != "win32":
            return hwnds

        user32 = ctypes.windll.user32
        own_pid = os.getpid()
        WNDENUMPROC = ctypes.WINFUNCTYPE(wintypes.BOOL, wintypes.HWND, wintypes.LPARAM)

        def _enum_cb(hwnd, lparam):
            if not user32.IsWindowVisible(hwnd):
                return True
            pid = wintypes.DWORD()
            user32.GetWindowThreadProcessId(hwnd, ctypes.byref(pid))
            if pid.value == own_pid:
                return True

            length = user32.GetWindowTextLengthW(hwnd)
            if length > 0:
                buf = ctypes.create_unicode_buffer(length + 1)
                user32.GetWindowTextW(hwnd, buf, length + 1)
                title = buf.value.lower()
                if "kokoro" in title:
                    hwnds.add(int(hwnd))
            return True

        try:
            user32.EnumWindows(WNDENUMPROC(_enum_cb), 0)
        except Exception:
            pass
        return hwnds

    @classmethod
    def _hide_new_kokoro_windows(cls, pre_existing_hwnds: Set[int]):
        """隐藏本次触发期间新弹出的 Kokoro 窗口，保留音频与托盘常驻"""
        if sys.platform != "win32":
            return
        user32 = ctypes.windll.user32
        current_hwnds = cls._find_visible_kokoro_windows()
        for hwnd in current_hwnds:
            if hwnd not in pre_existing_hwnds:
                try:
                    user32.ShowWindow(wintypes.HWND(hwnd), 0)
                except Exception:
                    pass

    def _suppress_popup_briefly(self, pre_existing_hwnds: Set[int], duration_sec: float = 0.5):
        if not self.silent or sys.platform != "win32":
            return
        steps = max(1, int(duration_sec / 0.05))
        for _ in range(steps):
            self._hide_new_kokoro_windows(pre_existing_hwnds)
            time.sleep(0.05)

    def _launch_kokoro_silently(self):
        python_exe = sys.executable.replace("python.exe", "pythonw.exe")
        if not os.path.exists(python_exe):
            python_exe = sys.executable

        cmd = [python_exe, self.script_path]
        if self.silent:
            cmd.append("--silent")

        kwargs = {
            "cwd": os.path.dirname(self.script_path),
            "close_fds": True,
        }
        if sys.platform == "win32":
            startupinfo = subprocess.STARTUPINFO()
            startupinfo.dwFlags |= subprocess.STARTF_USESHOWWINDOW
            startupinfo.wShowWindow = 0  # SW_HIDE
            kwargs["startupinfo"] = startupinfo
            kwargs["creationflags"] = subprocess.CREATE_NO_WINDOW

        subprocess.Popen(cmd, **kwargs)

    def run(self):
        url = "http://127.0.0.1:54322/tts"
        data = self.text.encode("utf-8")
        pre_visible = self._find_visible_kokoro_windows() if self.silent else set()

        headers = {
            "Content-Type": "text/plain; charset=utf-8",
        }
        if self.silent:
            headers["X-Silent"] = "1"
            headers["X-No-Show"] = "1"

        def try_send() -> bool:
            req = urllib.request.Request(url, data=data, headers=headers, method="POST")
            with urllib.request.urlopen(req, timeout=1.0) as resp:
                return resp.status == 200

        try:
            if try_send():
                self._suppress_popup_briefly(pre_visible, duration_sec=0.3)
                self.success_signal.emit()
                return
        except Exception:
            pass

        if not os.path.exists(self.script_path):
            self.error_signal.emit(tr("kokoro_not_found", self.lang, path=self.script_path))
            return

        try:
            self._launch_kokoro_silently()
        except Exception as exc:
            self.error_signal.emit(tr("kokoro_launch_fail", self.lang, err=exc))
            return

        for _ in range(16):
            if self.silent:
                self._hide_new_kokoro_windows(pre_visible)
            time.sleep(0.3)
            try:
                if try_send():
                    self._suppress_popup_briefly(pre_visible, duration_sec=0.3)
                    self.success_signal.emit()
                    return
            except Exception:
                continue

        self.error_signal.emit(tr("kokoro_timeout", self.lang))