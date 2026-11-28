# -*- coding: utf-8 -*-
"""
系统托盘服务、多线程 WSGI 监听线程与多文件源码热更新监听器
"""
import os
import time
import threading
from pathlib import Path
from typing import Callable, Iterable, List, Optional

from PIL import Image
import pystray
from pystray import MenuItem as item
from werkzeug.serving import make_server

from .config_manager import ConfigManager
from .i18n import tr
from .platform_utils import PathResolver


class SystemTrayService:
    """Windows 任务栏托盘交互服务（支持双语菜单动态刷新）"""

    def __init__(
        self,
        port: int,
        config_mgr: ConfigManager,
        on_open_settings_cb: Optional[Callable[[], None]] = None,
        on_reload_config_cb: Optional[Callable[[], None]] = None,
        on_restart_service_cb: Optional[Callable[[], None]] = None,
        on_switch_lang_cb: Optional[Callable[[], None]] = None,
        on_exit_cb: Optional[Callable[[], None]] = None,
    ):
        self.port = port
        self.config_mgr = config_mgr
        self.on_open_settings_cb = on_open_settings_cb
        self.on_reload_config_cb = on_reload_config_cb
        self.on_restart_service_cb = on_restart_service_cb
        self.on_switch_lang_cb = on_switch_lang_cb
        self.on_exit_cb = on_exit_cb
        self.icon: Optional[pystray.Icon] = None
        self._is_running = False

    @staticmethod
    def _load_icon_image() -> Image.Image:
        icon_path = PathResolver.find_icon_path("replace.png")
        if icon_path:
            try:
                loaded = Image.open(icon_path).convert("RGBA")
                return loaded.resize((64, 64), Image.Resampling.LANCZOS)
            except Exception:
                pass
        return Image.new("RGBA", (64, 64), color=(245, 184, 56, 255))

    def _build_menu(self) -> pystray.Menu:
        lang = self.config_mgr.lang

        def _menu_settings(icon, menu_item):
            if self.on_open_settings_cb:
                self.on_open_settings_cb()

        def _menu_reload(icon, menu_item):
            if self.on_reload_config_cb:
                self.on_reload_config_cb()

        def _menu_restart(icon, menu_item):
            if self.on_restart_service_cb:
                threading.Thread(target=self.on_restart_service_cb, daemon=True).start()

        def _menu_switch_lang(icon, menu_item):
            if self.on_switch_lang_cb:
                self.on_switch_lang_cb()

        def _menu_exit(icon, menu_item):
            self.stop()
            if self.on_exit_cb:
                self.on_exit_cb()

        return pystray.Menu(
            item(tr("tray_header", lang, port=self.port), lambda: None, enabled=False),
            pystray.Menu.SEPARATOR,
            item(tr("tray_settings", lang), _menu_settings),
            item(tr("tray_reload", lang), _menu_reload),
            item(tr("tray_restart", lang), _menu_restart),
            item(tr("tray_switch_lang", lang), _menu_switch_lang),
            pystray.Menu.SEPARATOR,
            item(tr("tray_exit", lang), _menu_exit),
        )

    def refresh_menu(self):
        if self.icon and self._is_running:
            try:
                lang = self.config_mgr.lang
                self.icon.title = tr("tray_tooltip", lang, port=self.port)
                self.icon.menu = self._build_menu()
                self.icon.update_menu()
            except Exception:
                pass

    def run(self):
        img = self._load_icon_image()
        lang = self.config_mgr.lang

        self.icon = pystray.Icon(
            name="Replace-Translate-Service",
            icon=img,
            title=tr("tray_tooltip", lang, port=self.port),
            menu=self._build_menu(),
        )
        self._is_running = True
        self.icon.run()

    def stop(self):
        if self.icon and self._is_running:
            self._is_running = False
            try:
                self.icon.visible = False
                self.icon.stop()
            except Exception:
                pass


class MultiFileWatcher(threading.Thread):
    """监听主脚本及 modules/ 下所有子模块改动并自动热重启"""

    def __init__(self, watch_paths: Iterable[Path], on_change_callback: Callable[[], None], interval: float = 1.0):
        super().__init__(daemon=True)
        self.watch_paths: List[str] = [str(p) for p in watch_paths]
        self.on_change_callback = on_change_callback
        self.interval = interval
        self.mtimes = {
            p: (os.path.getmtime(p) if os.path.exists(p) else 0.0)
            for p in self.watch_paths
        }

    def run(self):
        while True:
            time.sleep(self.interval)
            for path in self.watch_paths:
                if os.path.exists(path):
                    current_mtime = os.path.getmtime(path)
                    if current_mtime > self.mtimes.get(path, 0.0):
                        self.mtimes[path] = current_mtime
                        self.on_change_callback()
                        return


class ServerThread(threading.Thread):
    """后台多线程 WSGI HTTP 服务器"""

    def __init__(self, app, host: str, port: int):
        super().__init__(daemon=True)
        self.host = host
        self.port = port
        self.app = app
        try:
            self.server = make_server(host, port, app, threaded=True)
        except OSError as exc:
            raise OSError(f"Port {port} bind failed: {exc}")

    def run(self):
        self.server.serve_forever()

    def shutdown(self):
        if hasattr(self, "server") and self.server:
            try:
                self.server.shutdown()
            except Exception:
                pass