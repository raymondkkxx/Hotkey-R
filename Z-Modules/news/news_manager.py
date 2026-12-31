# -*- coding: utf-8 -*-
"""
Independent News Collection Manager Service for Hotkey-R Project (Entrypoint)
Path: Z-Modules/news/news_manager.py
Port: 127.0.0.1:15061
Architecture: Mirrors Z-Modules/icon-layout/ (thin entrypoint + app/ package)
"""

import argparse
import sys
from pathlib import Path

SCRIPT_DIR = Path(__file__).resolve().parent
if str(SCRIPT_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPT_DIR))

from app.constants import (
    acquire_single_instance_mutex,
    forward_to_running_instance,
    install_excepthook,
)
from app.launcher import open_category_sites, send_toast_notification
from app.store import ensure_default_tech_category, load_ui_config


def parse_args():
    parser = argparse.ArgumentParser(add_help=False)
    parser.add_argument("--background", action="store_true")
    parser.add_argument("--show", action="store_true")
    parser.add_argument("--setting", action="store_true")
    parser.add_argument("--category", type=str, default="")
    parser.add_argument("--open", type=str, default="")
    args, _ = parser.parse_known_args()
    return args


def dispatch_args_to_running(args):
    if args.open:
        forward_to_running_instance("open", args.open)
    elif args.setting:
        forward_to_running_instance("setting", args.category or "")
    elif not args.background:
        forward_to_running_instance("show", args.category or "")


def enforce_single_instance(args):
    if forward_to_running_instance("ping"):
        dispatch_args_to_running(args)
        sys.exit(0)
    if not acquire_single_instance_mutex():
        dispatch_args_to_running(args)
        sys.exit(0)


def main():
    install_excepthook(send_toast_notification)
    args = parse_args()
    ensure_default_tech_category()

    # Fast CLI path: open category immediately without importing/loading Qt when offline
    if args.open and not forward_to_running_instance("ping"):
        cfg = load_ui_config()
        ok, msg = open_category_sites(args.open, cfg["default_browser"])
        send_toast_notification(msg, 1800, "info" if ok else "error")
        sys.exit(0 if ok else 1)

    enforce_single_instance(args)

    from app.http_server import LocalHttpController, NewsBridge
    from app.main_window import NewsManagerPopup
    from app.qt_compat import QApplication, QTimer, resolve_tray_icon, run_app
    from app.tray import NewsTrayController

    app = QApplication(sys.argv)
    app.setQuitOnLastWindowClosed(False)
    app.setWindowIcon(resolve_tray_icon())

    bridge = NewsBridge()
    popup = NewsManagerPopup()
    bridge.show_signal.connect(popup.show_panel)
    bridge.setting_signal.connect(popup.open_with_setting)
    bridge.open_cat_signal.connect(popup.open_category_and_toast)

    http_ctrl = LocalHttpController(bridge)
    http_ctrl.start()

    # Keep strong reference on app lifecycle so the tray icon stays alive
    tray_ctrl = NewsTrayController(app, popup, http_ctrl)
    app._news_tray_ctrl = tray_ctrl  # type: ignore[attr-defined]

    if args.setting:
        QTimer.singleShot(80, lambda: popup.open_with_setting(category=args.category))
    elif not args.background:
        QTimer.singleShot(80, lambda: popup.show_panel(category=args.category, x=0, y=0))

    sys.exit(run_app(app))


if __name__ == "__main__":
    main()