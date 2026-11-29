# -*- coding: utf-8 -*-
"""
Developer Template Selector Entrypoint
Path: Z-Python/project-create/copy-developer-template/copy_template.py
Supports:
  - Strict single-instance enforcement (at most one running instance at a time)
  - Normal mode: interactive frameless Qt panel (mouse + Up/Down/Left/Right + Enter/Space)
  - --last mode: silent quick-copy of the last selected template with floating toast feedback
"""

import ctypes
import os
import sys
from pathlib import Path

SCRIPT_DIR = Path(__file__).resolve().parent
if str(SCRIPT_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPT_DIR))

if sys.platform == "win32":
    try:
        ctypes.windll.shcore.SetProcessDpiAwareness(2)
    except Exception:
        try:
            ctypes.windll.user32.SetProcessDPIAware()
        except Exception:
            pass

    for stream in (sys.stdin, sys.stdout, sys.stderr):
        if stream is not None and hasattr(stream, "reconfigure"):
            try:
                stream.reconfigure(encoding="utf-8")
            except Exception:
                pass

from modules.config import MUTEX_NAME, TEMPLATE_ROOT, load_app_config
from modules.notifier import show_floating_toast
from modules.template_service import copy_template_to_clipboard, get_last_selected_folder
from modules.win32_utils import acquire_single_instance_mutex, hide_console_window


def run_quick_last_mode() -> int:
    """Silently copy the last selected template to clipboard and show floating toast."""
    hide_console_window(only_if_sole_process=False)
    last_folder = get_last_selected_folder(TEMPLATE_ROOT)
    if not last_folder:
        show_floating_toast(
            "Template Error",
            "None",
            ["\u672a\u627e\u5230\u53ef\u7528\u6a21\u677f\uff0c\u8bf7\u5148\u6253\u5f00\u6a21\u677f\u9009\u62e9\u5668\u9009\u62e9\u4e00\u6b21"],
            timeout_ms=3000,
        )
        return 0

    cfg = load_app_config()
    success, targets = copy_template_to_clipboard(
        last_folder,
        copy_contents=cfg.copy_contents,
        record_last=False,
    )
    root_name = os.path.basename(last_folder)
    if not success:
        show_floating_toast("Template Copy Failed", root_name, [last_folder], timeout_ms=3000)
        return 1

    show_floating_toast("Quick Copied (Last Used)", root_name, targets, timeout_ms=3000)
    return 0


def main() -> int:
    is_last_mode = (len(sys.argv) > 1 and sys.argv[1] == "--last")

    # Enforce strict single-instance across the entire application
    if not acquire_single_instance_mutex(MUTEX_NAME):
        if not is_last_mode:
            from modules.ui_panel import notify_existing_instance
            notify_existing_instance()
        return 0

    if is_last_mode:
        return run_quick_last_mode()

    hide_console_window(only_if_sole_process=True)

    from modules.ui_panel import run_selector_panel
    return run_selector_panel()


if __name__ == "__main__":
    sys.exit(main())
