# -*- coding: utf-8 -*-
"""
Windows .lnk Builder & Clipboard Synchronizer:
- Dual COM engines (IShellLink primary, WScript.Shell fallback)
- Automatic explorer.exe proxy for CloudDrive2 / WinFsp virtual paths and Start Menu documents
- Multi-destination creation (Desktop / Start Menu / Hotkey-R / Multiple Custom folders)
- CF_HDROP + CF_UNICODETEXT clipboard export for instant Ctrl+V pasting
"""

import os
import time
import struct
from pathlib import Path
from typing import List, Tuple, Optional
import win32com.client
import win32clipboard
import pythoncom
from win32com.shell import shell

from .path_resolver import is_virtual_or_cloud_path, get_safe_base_name
from .icon_engine import prepare_shortcut_icon


def get_special_folders() -> Tuple[str, str]:
    """Return (desktop_dir, start_menu_programs_dir) for the current Windows user."""
    ws_shell = win32com.client.Dispatch("WScript.Shell")
    desktop_dir = ws_shell.SpecialFolders("Desktop")
    start_menu_dir = ws_shell.SpecialFolders("Programs")
    return desktop_dir, start_menu_dir


def create_single_shortcut(
    target_path: str,
    dest_dir: str,
    safe_name: str,
    is_dir: bool = False,
    icon_tuple: Optional[Tuple[str, int]] = None,
    is_start_menu: bool = False,
) -> str:
    """
    Create a single .lnk file in dest_dir, automatically proxying CloudDrive2/WinFsp
    paths and Start Menu non-executables via explorer.exe.
    """
    os.makedirs(dest_dir, exist_ok=True)
    lnk_path = os.path.join(dest_dir, f"{safe_name}.lnk")

    ext = os.path.splitext(target_path)[1].lower()
    is_executable = ext in (".exe", ".bat", ".cmd", ".msc", ".cpl", ".ps1") or is_dir
    is_cloud_target = is_virtual_or_cloud_path(target_path)

    if (is_start_menu and not is_executable) or is_cloud_target:
        final_target = os.path.expandvars(r"%SystemRoot%\explorer.exe")
        final_args = f'"{target_path}"'
        work_dir = os.path.expandvars("%USERPROFILE%")
    else:
        final_target = target_path
        final_args = ""
        work_dir = target_path if is_dir else os.path.dirname(target_path)

    icon_path, icon_index = icon_tuple if icon_tuple else (None, 0)

    # Engine 1: Native IShellLink COM interface
    try:
        sl = pythoncom.CoCreateInstance(
            shell.CLSID_ShellLink,
            None,
            pythoncom.CLSCTX_INPROC_SERVER,
            shell.IID_IShellLink,
        )
        sl.SetPath(final_target)
        if final_args:
            sl.SetArguments(final_args)
        if work_dir:
            sl.SetWorkingDirectory(work_dir)
        if icon_path and os.path.isfile(icon_path):
            sl.SetIconLocation(icon_path, int(icon_index))

        pf = sl.QueryInterface(pythoncom.IID_IPersistFile)
        pf.Save(lnk_path, True)
        return lnk_path
    except Exception:
        pass

    # Engine 2: Fallback WScript.Shell
    ws_shell = win32com.client.Dispatch("WScript.Shell")
    shortcut = ws_shell.CreateShortcut(lnk_path)
    shortcut.TargetPath = final_target
    if final_args:
        shortcut.Arguments = final_args
    if work_dir:
        shortcut.WorkingDirectory = work_dir
    if icon_path and os.path.isfile(icon_path):
        shortcut.IconLocation = f"{icon_path},{int(icon_index)}"

    shortcut.Save()
    return lnk_path


def create_shortcuts_in_destinations(
    target_path: str,
    shortcut_name: str,
    destinations: List[Tuple[str, str, bool]],
    is_dir: bool = False,
    custom_image_path: Optional[str] = None,
    hotkey_r_root: Optional[Path] = None,
) -> Tuple[List[str], List[str], str]:
    """
    Create .lnk files across all requested destinations (deduplicating identical folders).
    Parameters:
      destinations: list of (label, directory_path, is_start_menu)
    Returns:
      (created_lnk_paths, error_messages, icon_storage_mode_desc)
    """
    safe_name = (
        get_safe_base_name(shortcut_name, is_dir=False)
        or get_safe_base_name(target_path, is_dir=is_dir)
    )

    unique_dests: List[Tuple[str, str, bool]] = []
    seen_dirs = set()
    for label, folder, is_sm in destinations:
        if not folder:
            continue
        norm_folder = os.path.normpath(folder)
        key = os.path.normcase(os.path.abspath(norm_folder))
        if key in seen_dirs:
            continue
        seen_dirs.add(key)
        unique_dests.append((label, norm_folder, is_sm))

    save_dirs = [d[1] for d in unique_dests]
    effective_icon, storage_mode = prepare_shortcut_icon(
        target_path=target_path,
        save_dirs=save_dirs,
        base_name=safe_name,
        is_dir=is_dir,
        custom_image_path=custom_image_path,
        hotkey_r_root=hotkey_r_root,
    )

    created_paths: List[str] = []
    errors: List[str] = []

    for label, folder, is_sm in unique_dests:
        try:
            lnk = create_single_shortcut(
                target_path=target_path,
                dest_dir=folder,
                safe_name=safe_name,
                is_dir=is_dir,
                icon_tuple=effective_icon,
                is_start_menu=is_sm,
            )
            created_paths.append(lnk)
        except Exception as exc:
            errors.append(f"[{label}] 写入失败: {exc}")

    return created_paths, errors, storage_mode


def copy_files_to_clipboard(file_paths: List[str]) -> bool:
    """Place created .lnk files onto Windows clipboard in CF_HDROP format for direct Ctrl+V."""
    if not file_paths:
        return False

    offset = 20
    files_bytes = ("\0".join(file_paths) + "\0\0").encode("utf-16le")
    dropfiles_header = struct.pack("IIIII", offset, 0, 0, 0, 1)
    hdrop_data = dropfiles_header + files_bytes

    for _ in range(5):
        is_opened = False
        try:
            win32clipboard.OpenClipboard()
            is_opened = True
            win32clipboard.EmptyClipboard()
            win32clipboard.SetClipboardData(win32clipboard.CF_HDROP, hdrop_data)
            win32clipboard.SetClipboardText("\r\n".join(file_paths), win32clipboard.CF_UNICODETEXT)
            return True
        except Exception:
            time.sleep(0.1)
        finally:
            if is_opened:
                win32clipboard.CloseClipboard()
    return False