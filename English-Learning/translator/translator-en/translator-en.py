import os
import sys
import subprocess
import warnings

from PyQt6.QtWidgets import QApplication, QSystemTrayIcon, QMenu, QMessageBox
from PyQt6.QtGui import QIcon, QCursor
from PyQt6.QtCore import QTimer

from modules.platform_utils import (
    get_base_dir,
    get_config_dir,
    get_data_dir,
    setup_console_streams,
    SingleInstanceMutex,
    find_icon_path,
    find_tts_player_script,
)
from modules.config_manager import ConfigManager
from modules.vocab_manager import VocabManager
from modules.http_server import HttpServerThread
from modules.auto_reloader import AutoReloader
from modules.translator_window import EnglishCardWindow
from modules.settings_dialog import SettingsDialog
from modules.i18n import tr

PORT_NUMBER = 54325
MUTEX_NAME = "Local\\DeepSeek_Qt_Translator_EN_Mutex"


def check_dependencies(app: QApplication) -> bool:
    try:
        import openai  # noqa: F401
        return True
    except Exception as import_err:
        QMessageBox.critical(
            None,
            tr("dep_error_title"),
            tr("dep_error_msg", err=import_err),
        )
        return False


def main():
    base_dir = get_base_dir()
    data_dir = get_data_dir(base_dir)
    setup_console_streams(os.path.join(data_dir, "translator-en.log"))

    warnings.filterwarnings("ignore")
    os.environ["HF_HUB_DISABLE_PROGRESS_BARS"] = "1"
    os.environ["TOKENIZERS_PARALLELISM"] = "false"

    mutex = SingleInstanceMutex(MUTEX_NAME)
    if not mutex.acquire():
        mutex.notify_existing_instance_and_exit(PORT_NUMBER)

    app = QApplication(sys.argv)
    app.setQuitOnLastWindowClosed(False)

    if not check_dependencies(app):
        mutex.release()
        sys.exit(1)

    config_dir = get_config_dir(base_dir)
    config_mgr = ConfigManager(
        config_path=os.path.join(config_dir, "config.json"),
        secrets_path=os.path.join(config_dir, "secrets.json"),
        example_path=os.path.join(config_dir, "config.example.json"),
        secrets_example_path=os.path.join(config_dir, "secrets.example.json"),
    )
    vocab_mgr = VocabManager(base_dir=base_dir, data_dir=data_dir)
    tts_player_script = find_tts_player_script(base_dir)
    icon_path = find_icon_path(base_dir)

    active_windows: list[EnglishCardWindow] = []

    tray_icon = QSystemTrayIcon(QIcon(icon_path) if icon_path else QIcon(), app)
    tray_icon.setToolTip(tr("tray_tooltip", port=PORT_NUMBER))

    server_thread = HttpServerThread(port=PORT_NUMBER, vocab_manager=vocab_mgr)

    def on_window_closed(win: EnglishCardWindow):
        if win in active_windows:
            active_windows.remove(win)

    def create_new_card_window(text: str):
        cfg = config_mgr.load()
        win = EnglishCardWindow(
            text=text,
            config=cfg,
            vocab_manager=vocab_mgr,
            tts_player_script=tts_player_script,
            on_close_callback=on_window_closed,
            config_manager=config_mgr,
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

    def reload_config_action(
        show_msg: bool = True,
        title: str | None = None,
        desc: str | None = None,
    ):
        config_mgr.load()
        if show_msg:
            tray_icon.showMessage(
                title or tr("tray_msg_reloaded_title"),
                desc or tr("tray_msg_reloaded_desc"),
                QSystemTrayIcon.MessageIcon.Information,
                2000,
            )

    def restart_application():
        tray_icon.showMessage(
            tr("tray_msg_restarting_title"),
            tr("tray_msg_restarting_desc"),
            QSystemTrayIcon.MessageIcon.Information,
            1500,
        )
        mutex.release()

        server_thread.stop()
        server_thread.wait(500)
        tray_icon.hide()

        args = [sys.executable] + [arg for arg in sys.argv if arg != "--reloaded"]
        args.append("--reloaded")

        flags = 0
        if sys.platform == "win32" and "pythonw" in sys.executable.lower():
            flags = subprocess.CREATE_NO_WINDOW

        subprocess.Popen(args, cwd=base_dir, close_fds=True, creationflags=flags)
        QApplication.quit()
        sys.exit(0)

    def quit_application():
        mutex.release()
        server_thread.stop()
        server_thread.wait(500)
        tray_icon.hide()
        app.quit()
        sys.exit(0)

    def open_settings():
        dialog = SettingsDialog(config_mgr)
        dialog.exec()

    menu = QMenu()
    title_action = menu.addAction(tr("tray_menu_title", port=PORT_NUMBER))
    title_action.setEnabled(False)
    menu.addSeparator()

    reload_action = menu.addAction(tr("tray_menu_reload"))
    restart_action = menu.addAction(tr("tray_menu_restart"))
    settings_action = menu.addAction(tr("tray_menu_settings"))
    menu.addSeparator()
    quit_action = menu.addAction(tr("tray_menu_exit"))

    tray_icon.setContextMenu(menu)
    tray_icon.show()

    settings_action.triggered.connect(open_settings)
    reload_action.triggered.connect(lambda: reload_config_action(show_msg=True))
    restart_action.triggered.connect(restart_application)
    quit_action.triggered.connect(quit_application)

    server_thread.app_signal.connect(create_new_card_window)
    server_thread.original_saved_signal.connect(notify_windows_original_saved)
    server_thread.reload_signal.connect(
        lambda: reload_config_action(
            show_msg=True,
            title=tr("tray_msg_ext_reload_title"),
            desc=tr("tray_msg_ext_reload_desc"),
        )
    )
    server_thread.start()

    watch_targets = [
        os.path.abspath(__file__),
        os.path.join(base_dir, "modules"),
    ]
    _reloader = AutoReloader(watch_paths=watch_targets, restart_callback=restart_application)
    app.aboutToQuit.connect(mutex.release)

    if "--reloaded" in sys.argv:
        QTimer.singleShot(
            400,
            lambda: tray_icon.showMessage(
                tr("tray_msg_ready_title"),
                tr("tray_msg_ready_desc"),
                QSystemTrayIcon.MessageIcon.Information,
                2500,
            ),
        )

    sys.exit(app.exec())


if __name__ == "__main__":
    main()