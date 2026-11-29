# -*- coding: utf-8 -*-
"""
Shortcut Creator Entrypoint (Multi-User Portable & UAC Administrator Elevation)
Location: <Hotkey-R>\\Z-Python\\project-create\\create_shortcuts\\make_shortcuts.py
Invoked via run.vbs (` + s in Hotkey-R) or File Explorer context menu.
"""

import sys
import ctypes
import argparse
import subprocess
from pathlib import Path
from typing import List

# Ensure sibling package `shortcut_creator` is always importable regardless of cwd
SCRIPT_DIR = Path(__file__).resolve().parent
if str(SCRIPT_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPT_DIR))

# Enable Per-Monitor DPI awareness on Windows
try:
    ctypes.windll.shcore.SetProcessDpiAwareness(2)
except Exception:
    try:
        ctypes.windll.user32.SetProcessDPIAware()
    except Exception:
        pass

# Force UTF-8 streams when running with a console attached (safe under pythonw.exe)
if sys.platform == "win32":
    for stream in (sys.stdin, sys.stdout, sys.stderr):
        if stream is not None and hasattr(stream, "reconfigure"):
            try:
                stream.reconfigure(encoding="utf-8")
            except Exception:
                pass

from shortcut_creator.path_resolver import resolve_target_path, get_active_explorer_path
from shortcut_creator.shortcut_builder import get_special_folders
from shortcut_creator.ui_panel import run_shortcut_panel


def is_user_admin() -> bool:
    try:
        return bool(ctypes.windll.shell32.IsUserAnAdmin())
    except Exception:
        return False


def _resolve_gui_python_exe() -> str:
    exe = Path(sys.executable)
    if exe.name.lower() == "python.exe":
        pyw = exe.with_name("pythonw.exe")
        if pyw.exists():
            return str(pyw)
    return str(exe)


def relaunch_as_admin(forwarded_args: List[str]) -> bool:
    """
    Re-invoke this script with Administrator privileges via ShellExecuteW('runas'),
    preserving the initiating user's Desktop & Start Menu folders.
    """
    exe = _resolve_gui_python_exe()
    orig_desktop, orig_programs = get_special_folders()
    cmd_args = [
        str(Path(__file__).resolve()),
        "--elevated",
        "--orig-desktop",
        orig_desktop,
        "--orig-programs",
        orig_programs,
        *forwarded_args,
    ]
    params = subprocess.list2cmdline(cmd_args)
    try:
        ret = ctypes.windll.shell32.ShellExecuteW(
            None,
            "runas",
            exe,
            params,
            str(SCRIPT_DIR),
            1,  # SW_SHOWNORMAL
        )
        return int(ret) > 32
    except Exception:
        return False


def main() -> None:
    parser = argparse.ArgumentParser(add_help=False)
    parser.add_argument("--elevated", action="store_true")
    parser.add_argument("--no-elevate", action="store_true")
    parser.add_argument("--orig-desktop", default="")
    parser.add_argument("--orig-programs", default="")
    known, raw_args = parser.parse_known_args(sys.argv[1:])

    skip_elevation = known.elevated or known.no_elevate

    target_path = None
    is_dir = False
    info_msg = None

    if raw_args:
        full_arg = " ".join(raw_args)
        target_path, is_dir, info_msg = resolve_target_path(full_arg)
        if not target_path:
            target_path, is_dir, info_msg = resolve_target_path(raw_args[0])

    if not target_path:
        target_path, is_dir = get_active_explorer_path()

    admin_now = is_user_admin()
    if not admin_now and not skip_elevation:
        forward = [target_path] if target_path else raw_args
        if relaunch_as_admin(forward):
            sys.exit(0)

    sys.exit(
        run_shortcut_panel(
            target_path=target_path,
            is_dir=is_dir,
            info_msg=info_msg,
            is_admin=admin_now,
            override_desktop=known.orig_desktop or None,
            override_programs=known.orig_programs or None,
        )
    )


if __name__ == "__main__":
    main()