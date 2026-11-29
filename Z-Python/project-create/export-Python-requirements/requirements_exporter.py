# -*- coding: utf-8 -*-
"""
Python Requirements Exporter Entrypoint
Path: Z-Python/project-create/export-Python-requirements/requirements_exporter.py
Invoked via run.vbs, run_test_Python.bat, or direct CLI (with optional source path).
"""

import ctypes
import os
import sys
from pathlib import Path

SCRIPT_DIR = Path(__file__).resolve().parent
if str(SCRIPT_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPT_DIR))

# Enable Per-Monitor DPI awareness on Windows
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

from modules.ui_panel import run_exporter_panel


def main() -> None:
    initial_source = ""
    raw_args = [a for a in sys.argv[1:] if a.strip()]
    if raw_args:
        candidate = os.path.normpath(" ".join(raw_args).strip("\"'"))
        if os.path.isdir(candidate):
            initial_source = candidate
        elif os.path.isfile(candidate):
            initial_source = os.path.dirname(candidate)

    sys.exit(run_exporter_panel(initial_source=initial_source))


if __name__ == "__main__":
    main()
