# -*- coding: utf-8 -*-
"""
Windows Path Resolver:
- Long path (\\\\?\\) normalization
- Cross-UAC Explorer Shell COM verification
- CloudDrive2 / WinFsp / Dokan / WebDAV virtual mount detection
- Z-order active Explorer window target extraction
"""

import os
import ctypes
from typing import Tuple, Optional
import win32com.client


def to_extended_path(path: str) -> str:
    """Convert path to Windows extended-length prefix format (\\\\?\\)."""
    norm = os.path.normpath(path)
    if norm.startswith("\\\\?\\"):
        return norm
    if norm.startswith("\\\\"):
        return "\\\\?\\UNC\\" + norm[2:]
    if len(norm) >= 2 and norm[1] == ":":
        return "\\\\?\\" + norm
    return norm


def safe_exists(path: str) -> bool:
    """Existence check compatible with standard paths and virtual mount points."""
    if not path:
        return False
    if os.path.exists(path):
        return True
    try:
        return os.path.exists(to_extended_path(path))
    except Exception:
        return False


def safe_isdir(path: str) -> bool:
    """Directory check compatible with standard paths and virtual mount points."""
    if not path:
        return False
    if os.path.isdir(path):
        return True
    try:
        return os.path.isdir(to_extended_path(path))
    except Exception:
        return False


def check_via_explorer_shell(path: str) -> Tuple[bool, bool]:
    """
    Verify path across UAC privilege sessions via desktop Explorer COM interface.
    Returns: (exists: bool, is_dir: bool)
    """
    try:
        norm = os.path.normpath(path)
        parent = os.path.dirname(norm)
        name = os.path.basename(norm)
        shell_app = win32com.client.Dispatch("Shell.Application")

        if not name:  # Drive root, e.g. O:\
            ns = shell_app.NameSpace(norm)
            return (ns is not None), (ns is not None)

        ns = shell_app.NameSpace(parent)
        if ns is not None:
            item = ns.ParseName(name)
            if item is not None:
                return True, bool(item.IsFolder)
    except Exception:
        pass
    return False, False


def is_virtual_or_cloud_path(path: str) -> bool:
    """
    Detect whether a path resides on CloudDrive2 (WinFsp), Dokan, FUSE, WebDAV,
    a network share, or a reparse point / mount point.
    """
    try:
        norm_path = os.path.normpath(path)
        if norm_path.startswith("\\\\"):
            return True

        drive, _ = os.path.splitdrive(norm_path)
        if drive:
            root = drive + "\\"
            if not safe_exists(root):
                return True

            # 0=UNKNOWN, 1=NO_ROOT_DIR, 4=REMOTE
            drive_type = ctypes.windll.kernel32.GetDriveTypeW(ctypes.c_wchar_p(root))
            if drive_type in (0, 1, 4):
                return True

            fs_name_buf = ctypes.create_unicode_buffer(256)
            ok = ctypes.windll.kernel32.GetVolumeInformationW(
                ctypes.c_wchar_p(root), None, 0, None, None, None, fs_name_buf, 256
            )
            if not ok:
                return True
            fs_name = fs_name_buf.value.upper()
            if any(tag in fs_name for tag in ("WINFSP", "DOKAN", "FUSE", "WEBDAV", "CLOUD")):
                return True

        INVALID_FILE_ATTRIBUTES = 0xFFFFFFFF
        FILE_ATTRIBUTE_REPARSE_POINT = 0x0400
        curr = norm_path
        while curr and curr != os.path.dirname(curr):
            attrs = ctypes.windll.kernel32.GetFileAttributesW(ctypes.c_wchar_p(curr))
            if attrs not in (-1, INVALID_FILE_ATTRIBUTES) and (attrs & FILE_ATTRIBUTE_REPARSE_POINT):
                return True
            curr = os.path.dirname(curr)
    except Exception:
        return True
    return False


def resolve_target_path(raw_arg: str) -> Tuple[Optional[str], bool, Optional[str]]:
    """
    Resolve a CLI or user-supplied target path, supporting cross-UAC virtual drives.
    Returns: (normalized_path, is_dir, info_message)
    """
    clean = raw_arg.strip("\"'")
    if not clean:
        return None, False, "参数为空"

    norm = os.path.normpath(clean)

    if safe_exists(norm):
        return norm, safe_isdir(norm), None

    exists_in_shell, is_dir_in_shell = check_via_explorer_shell(norm)
    if exists_in_shell:
        return norm, is_dir_in_shell, "检测到跨权限会话挂载盘，已通过 Explorer 接口识别目标。"

    drive, _ = os.path.splitdrive(norm)
    if drive and len(norm) >= 3 and norm[1:3] == ":\\":
        guessed_is_dir = (os.path.splitext(norm)[1] == "")
        return norm, guessed_is_dir, f"当前进程与 [{drive}\\] 处于不同权限会话，已自动启用 Explorer 代理模式。"

    return None, False, "指定路径不存在"


def get_active_explorer_path() -> Tuple[Optional[str], bool]:
    """
    Inspect open File Explorer windows ordered by Z-order and return the top-most
    selected item (or current folder if nothing is selected).
    """
    def get_z_rank(hwnd: int) -> int:
        rank = 0
        curr = ctypes.windll.user32.GetTopWindow(0)
        while curr:
            if curr == hwnd:
                return rank
            curr = ctypes.windll.user32.GetWindow(curr, 2)  # GW_HWNDNEXT = 2
            rank += 1
        return 999999

    try:
        shell_app = win32com.client.Dispatch("Shell.Application")
        candidates = []

        for window in shell_app.Windows():
            try:
                doc = getattr(window, "Document", None)
                if doc is None:
                    continue

                sel = doc.SelectedItems()
                item_path = None
                is_dir = False
                if sel.Count > 0:
                    for item in sel:
                        if item.Path:
                            item_path = os.path.normpath(item.Path)
                            is_dir = bool(item.IsFolder)
                            break

                if not item_path:
                    folder = doc.Folder
                    if folder and hasattr(folder, "Self") and folder.Self.Path:
                        item_path = os.path.normpath(folder.Self.Path)
                        is_dir = True

                if item_path:
                    candidates.append((get_z_rank(window.HWND), item_path, is_dir))
            except Exception:
                continue

        if candidates:
            candidates.sort(key=lambda x: x[0])
            return candidates[0][1], candidates[0][2]
    except Exception:
        pass
    return None, False


def get_safe_base_name(target_path: str, is_dir: bool = False) -> str:
    """Extract a clean, filesystem-safe shortcut base name (preserving dotfiles like .env)."""
    if is_dir:
        raw_name = os.path.basename(os.path.normpath(target_path)) or "Folder"
    else:
        filename = os.path.basename(target_path)
        if filename.startswith(".") and filename.count(".") == 1:
            raw_name = filename[1:] or "File"
        else:
            raw_name = os.path.splitext(filename)[0] or "File"

    invalid_chars = '<>:"/\\|?*'
    safe_name = "".join(c for c in raw_name if c not in invalid_chars).strip(" .\t\r\n")
    return safe_name or "Shortcut"