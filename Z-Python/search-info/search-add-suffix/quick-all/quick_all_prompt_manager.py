# -*- coding: utf-8 -*-
"""
聚合悬浮搜索管理器 - 主入口脚本
位置与文件名保持不变: quick-all/quick_all_prompt_manager.py
兼容现有 run_quick_all_manager.vbs 与 run_test_Python.bat 调用方式。
"""

from __future__ import annotations

import datetime
import os
import sys
import traceback

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
if BASE_DIR not in sys.path:
    sys.path.insert(0, BASE_DIR)


def global_exception_handler(exctype, value, tb) -> None:
    """全局未捕获异常拦截器：防止任何错误导致窗口静默闪退。"""
    timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    detail = "".join(traceback.format_exception(exctype, value, tb))
    err_msg = f"[{timestamp}]\n{detail}"
    print(f"Error captured:\n{err_msg}")
    try:
        log_path = os.path.join(BASE_DIR, "manager_error.log")
        with open(log_path, "a", encoding="utf-8") as f:
            f.write(err_msg + "\n" + "=" * 50 + "\n")
    except Exception:
        pass


sys.excepthook = global_exception_handler


def _enable_high_dpi_if_needed(qt_lib: str, qt_cls, app_cls) -> None:
    """Qt5 下显式启用高分屏缩放；Qt6 默认已开启。"""
    if qt_lib != "PyQt5":
        return
    if hasattr(qt_cls, "AA_EnableHighDpiScaling"):
        try:
            app_cls.setAttribute(qt_cls.AA_EnableHighDpiScaling, True)
        except Exception:
            pass
    if hasattr(qt_cls, "AA_UseHighDpiPixmaps"):
        try:
            app_cls.setAttribute(qt_cls.AA_UseHighDpiPixmaps, True)
        except Exception:
            pass


def main() -> int:
    from modules.constants import APP_TITLE
    from modules.main_window import QuickAllMainWindow
    from modules.qt_compat import QT_LIB, QApplication, QIcon, Qt, exec_obj
    from modules.storage import find_icon_path

    _enable_high_dpi_if_needed(QT_LIB, Qt, QApplication)

    app = QApplication(sys.argv)
    app.setApplicationName(APP_TITLE)

    for candidate in ("search.png", "google.png", "windows.png"):
        icon_file = find_icon_path(candidate)
        if icon_file:
            ico = QIcon(icon_file)
            if not ico.isNull():
                app.setWindowIcon(ico)
                break

    win = QuickAllMainWindow()
    win.show()
    return exec_obj(app)


if __name__ == "__main__":
    sys.exit(main())