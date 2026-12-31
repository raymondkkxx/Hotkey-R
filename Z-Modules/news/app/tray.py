# -*- coding: utf-8 -*-
"""
System tray controller with quick launch, reload and safe shutdown.
"""

from .constants import PORT, SCRIPT_DIR, cleanup_mutex
from .launcher import open_folder_in_explorer, spawn_background_self
from .qt_compat import (
    QApplication,
    QMenu,
    QSystemTrayIcon,
    TRAY_TRIGGER,
    make_ui_font,
    resolve_tray_icon,
)
from .theme import build_tray_menu_css


class NewsTrayController:
    def __init__(self, app: QApplication, popup, http_ctrl):
        self.app = app
        self.popup = popup
        self.http_ctrl = http_ctrl

        self.tray = QSystemTrayIcon(resolve_tray_icon(), self.app)
        self.tray.setToolTip(f"Raymond News Manager (端口 {PORT})")

        self.menu = QMenu()
        self.menu.setFont(make_ui_font(9, bold=False))
        self.menu.setStyleSheet(build_tray_menu_css())

        act_show = self.menu.addAction("打开新闻管理面板")
        act_open_tech = self.menu.addAction("打开 Tech 全部新闻")
        act_setting = self.menu.addAction("Setting (透明度/浏览器)")
        self.menu.addSeparator()
        act_dir = self.menu.addAction("打开 news 文件夹")
        act_reload = self.menu.addAction("重载新闻管理服务")
        act_exit = self.menu.addAction("退出新闻管理服务")

        act_show.triggered.connect(lambda _=False: self.popup.show_panel())
        act_open_tech.triggered.connect(lambda _=False: self.popup.open_category_and_toast("tech"))
        act_setting.triggered.connect(lambda _=False: self.popup.open_with_setting())
        act_dir.triggered.connect(lambda _=False: open_folder_in_explorer(SCRIPT_DIR))
        act_reload.triggered.connect(self.reload_service)
        act_exit.triggered.connect(self.exit_service)

        self.tray.setContextMenu(self.menu)
        self.tray.activated.connect(self.on_tray_activated)
        self.tray.show()

    def on_tray_activated(self, reason):
        if reason == TRAY_TRIGGER:
            self.popup.show_panel()

    def _shutdown_resources(self):
        self.popup.flush_ui_config()
        if self.http_ctrl is not None:
            self.http_ctrl.stop(timeout=1.0)
        cleanup_mutex()

    def reload_service(self):
        self._shutdown_resources()
        spawn_background_self()
        self.tray.hide()
        self.app.quit()

    def exit_service(self):
        self._shutdown_resources()
        self.tray.hide()
        self.app.quit()