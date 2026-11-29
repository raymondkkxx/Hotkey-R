# -*- coding: utf-8 -*-
"""
AI 划词与句子沉浸式翻译助手主入口 (Modular Edition)
默认监听: 127.0.0.1:54321
"""
import os
import sys
import warnings
import subprocess

# 1. 最优先初始化控制台安全流与底层环境变量，防止 pythonw 无终端下 WinError 6 崩溃
from modules.platform_utils import PathResolver, WindowsPlatform, setup_safe_streams

DATA_DIR = PathResolver.get_data_dir()
LOG_FILE = DATA_DIR / "translator.log"
setup_safe_streams(str(LOG_FILE))

warnings.filterwarnings("ignore")

# 2. 单实例互斥锁检测（若已运行则触发热重载并秒退）
PORT = 54321
MUTEX_NAME = "Local\\DeepSeek_Qt_Translator_Mutex"

if not WindowsPlatform.acquire_single_instance_mutex(MUTEX_NAME):
    WindowsPlatform.notify_existing_instance_and_exit(PORT)

# 3. 导入 PyQt6 与业务子模块
from PyQt6.QtWidgets import QApplication, QSystemTrayIcon, QMenu, QMessageBox
from PyQt6.QtCore import QTimer, Qt
from PyQt6.QtGui import QIcon, QCursor, QPixmap, QPainter, QColor, QFont

try:
    import openai  # noqa: F401
except Exception as import_err:
    _pre_app = QApplication.instance() or QApplication(sys.argv)
    QMessageBox.critical(
        None,
        "Python Environment Error / Python 依赖环境异常",
        f"Failed to import openai (pydantic version mismatch):\n\n{import_err}\n\n"
        "Run:\npython -m pip install --upgrade --force-reinstall pydantic pydantic-core",
    )
    WindowsPlatform.release_mutex()
    sys.exit(1)

from modules import (
    tr,
    ConfigManager,
    VocabManager,
    HttpServerThread,
    TranslatorWindow,
    SettingsDialog,
    AutoReloader,
)


def create_tray_icon() -> QIcon:
    """加载 translator.png；若未找到则动态绘制默认托盘图标"""
    icon_path = PathResolver.find_icon_path("translator.png")
    if icon_path:
        return QIcon(str(icon_path))

    pixmap = QPixmap(64, 64)
    pixmap.fill(Qt.GlobalColor.transparent)
    painter = QPainter(pixmap)
    painter.setRenderHint(QPainter.RenderHint.Antialiasing)
    painter.setBrush(QColor("#0288D1"))
    painter.setPen(Qt.PenStyle.NoPen)
    painter.drawRoundedRect(4, 4, 56, 56, 14, 14)
    painter.setPen(QColor("#FFFFFF"))
    painter.setFont(QFont("Microsoft YaHei", 26, QFont.Weight.Bold))
    painter.drawText(pixmap.rect(), Qt.AlignmentFlag.AlignCenter, "译")
    painter.end()
    return QIcon(pixmap)


def main():
    app = QApplication(sys.argv)
    app.setQuitOnLastWindowClosed(False)

    service_dir = PathResolver.get_service_dir()
    config_dir = PathResolver.get_config_dir()
    config_mgr = ConfigManager(
        config_path=str(config_dir / "config.json"),
        secrets_path=str(config_dir / "secrets.json"),
        example_path=str(config_dir / "config.example.json"),
        secrets_example_path=str(config_dir / "secrets.example.json"),
    )
    vocab_mgr = VocabManager(service_dir=service_dir, data_dir=DATA_DIR)

    active_windows: list[TranslatorWindow] = []

    tray_icon = QSystemTrayIcon(create_tray_icon(), app)
    tray_icon.setToolTip(tr("tray_tooltip", config_mgr.lang, port=PORT))

    server_thread = HttpServerThread(vocab_mgr=vocab_mgr, port=PORT)

    def create_new_translator_window(text: str):
        cfg = config_mgr.reload_if_changed()
        win = TranslatorWindow(
            text=text,
            config_mgr=config_mgr,
            config_snapshot=cfg,
            vocab_mgr=vocab_mgr,
            active_windows=active_windows,
        )
        active_windows.append(win)

        cursor_pos = QCursor.pos()
        win.auto_position(cursor_pos)
        win.show()
        win.ensure_within_screen()
        win.activateWindow()

    def notify_windows_original_saved(word: str, sentence: str):
        for win in list(active_windows):
            try:
                win.on_original_saved_event(word, sentence)
            except Exception:
                pass

    def reload_config_action(show_msg: bool = True, custom_title: str = "", custom_desc: str = ""):
        config_mgr.reload_if_changed(force=True)
        refresh_tray_menu()
        if show_msg:
            lang = config_mgr.lang
            title = custom_title or tr("msg_reloaded_title", lang)
            desc = custom_desc or tr("msg_reloaded_desc", lang)
            tray_icon.showMessage(title, desc, QSystemTrayIcon.MessageIcon.Information, 2000)

    def restart_application():
        lang = config_mgr.lang
        tray_icon.showMessage(
            tr("msg_restarting_title", lang),
            tr("msg_restarting_desc", lang),
            QSystemTrayIcon.MessageIcon.Information,
            1500,
        )
        WindowsPlatform.release_mutex()

        server_thread.stop()
        server_thread.wait(500)
        tray_icon.hide()

        script_path = os.path.abspath(__file__)
        args = [sys.executable, script_path] + [arg for arg in sys.argv[1:] if arg != "--reloaded"]
        args.append("--reloaded")

        flags = 0
        if sys.platform == "win32" and "pythonw" in sys.executable.lower():
            flags = subprocess.CREATE_NO_WINDOW

        subprocess.Popen(args, cwd=str(service_dir), close_fds=True, creationflags=flags)
        QApplication.quit()
        sys.exit(0)

    def quit_application():
        WindowsPlatform.release_mutex()
        server_thread.stop()
        server_thread.wait(500)
        tray_icon.hide()
        app.quit()
        sys.exit(0)

    def toggle_language():
        next_lang = "en_US" if config_mgr.lang == "zh_CN" else "zh_CN"
        config_mgr.save_partial({"ui_lang": next_lang})
        refresh_tray_menu()
        tray_icon.showMessage(
            tr("msg_saved_title", next_lang),
            tr("msg_saved_desc", next_lang),
            QSystemTrayIcon.MessageIcon.Information,
            1800,
        )

    def open_settings():
        dialog = SettingsDialog(config_mgr=config_mgr, on_saved_cb=refresh_tray_menu)
        dialog.exec()

    tray_menu = QMenu()

    def refresh_tray_menu():
        lang = config_mgr.lang
        tray_icon.setToolTip(tr("tray_tooltip", lang, port=PORT))
        tray_menu.clear()

        title_action = tray_menu.addAction(tr("tray_header", lang, port=PORT))
        title_action.setEnabled(False)
        tray_menu.addSeparator()

        reload_action = tray_menu.addAction(tr("tray_reload", lang))
        restart_action = tray_menu.addAction(tr("tray_restart", lang))
        settings_action = tray_menu.addAction(tr("tray_settings", lang))
        lang_action = tray_menu.addAction(tr("tray_switch_lang", lang))
        tray_menu.addSeparator()
        quit_action = tray_menu.addAction(tr("tray_exit", lang))

        reload_action.triggered.connect(lambda: reload_config_action(show_msg=True))
        restart_action.triggered.connect(restart_application)
        settings_action.triggered.connect(open_settings)
        lang_action.triggered.connect(toggle_language)
        quit_action.triggered.connect(quit_application)

    refresh_tray_menu()
    tray_icon.setContextMenu(tray_menu)
    tray_icon.show()

    server_thread.app_signal.connect(create_new_translator_window)
    server_thread.original_saved_signal.connect(notify_windows_original_saved)
    server_thread.reload_signal.connect(
        lambda: reload_config_action(
            show_msg=True,
            custom_title=tr("msg_ext_reload_title", config_mgr.lang),
            custom_desc=tr("msg_ext_reload_desc", config_mgr.lang),
        )
    )
    server_thread.start()

    # 监听主入口与 modules/ 下所有子模块改动，语法检测通过后自动热重启
    watch_files = [os.path.abspath(__file__)]
    modules_dir = service_dir / "modules"
    if modules_dir.is_dir():
        watch_files.extend(str(p) for p in sorted(modules_dir.glob("*.py")))

    reloader = AutoReloader(watch_paths=watch_files, restart_callback=restart_application)
    app.aboutToQuit.connect(WindowsPlatform.release_mutex)

    if "--reloaded" in sys.argv:
        lang = config_mgr.lang
        QTimer.singleShot(
            400,
            lambda: tray_icon.showMessage(
                tr("msg_hot_reload_title", lang),
                tr("msg_hot_reload_desc", lang),
                QSystemTrayIcon.MessageIcon.Information,
                2500,
            ),
        )

    sys.exit(app.exec())


if __name__ == "__main__":
    main()