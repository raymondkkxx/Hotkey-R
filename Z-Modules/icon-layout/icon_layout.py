# -*- coding: utf-8 -*-
"""
Visual Radial Cluster Layout Designer for Hotkey-R Project
Path: Z-Modules/icon-layout/icon-layout.py
Companion Style: Z-Modules/window_list_server.py (Pure White / Dark Glass, Rose & Orange Accents)
"""

import sys
from pathlib import Path

SCRIPT_DIR = Path(__file__).resolve().parent
if str(SCRIPT_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPT_DIR))

from app.constants import enforce_single_instance
from app.qt_compat import QApplication, make_ui_font
from app.designer_window import LayoutDesigner


def main():
    enforce_single_instance()
    app = QApplication.instance() or QApplication(sys.argv)
    app.setFont(make_ui_font(9))
    win = LayoutDesigner()
    win.show()
    sys.exit(app.exec() if hasattr(app, "exec") else app.exec_())


if __name__ == "__main__":
    main()