# -*- coding: utf-8 -*-
"""
Legacy .lnk User-Dependency Scanner & Portable Converter
- Inspects raw TargetPath, Arguments, WorkingDirectory, and IconLocation via IShellLink (SLGP_RAWPATH)
- Converts user-specific paths (<Drive>:\\Users\\<username>\\...) into %LOCALAPPDATA%, %APPDATA%,
  and %USERPROFILE%, plus C:\\Windows -> %SystemRoot%
- Strips volume serial & SID tracking blocks (SLDF_FORCE_NO_LINKINFO)
"""

import os
import re
import shutil
from dataclasses import dataclass, field
from pathlib import Path
from typing import List, Optional, Tuple
import win32com.client
import pythoncom
from win32com.shell import shell

SLGP_RAWPATH = 0x00000004
SLDF_FORCE_NO_LINKINFO = 0x00000100
SW_SHOWNORMAL = 1
SW_SHOWMINNOACTIVE = 7

# Matches <Drive>:\Users\<username>[\subpath] outside quotes
_USER_PATH_RE = re.compile(
    r'(?i)([a-z]:\\Users\\)([^\\/:*?"<>|\r\n]+)((?:\\[^"*?<>|\r\n]*)?)'
)
_WINDIR_RE = re.compile(
    r'(?i)([a-z]:\\Windows)((?:\\[^"*?<>|\r\n]*)?)'
)


@dataclass
class ShortcutInspection:
    lnk_path: str
    lnk_name: str
    matched_usernames: List[str] = field(default_factory=list)
    old_target: str = ""
    new_target: str = ""
    old_args: str = ""
    new_args: str = ""
    old_workdir: str = ""
    new_workdir: str = ""
    old_icon_path: str = ""
    new_icon_path: str = ""
    icon_index: int = 0
    show_cmd: int = SW_SHOWNORMAL
    new_show_cmd: int = SW_SHOWNORMAL
    description: str = ""
    needs_conversion: bool = False
    change_summary: List[str] = field(default_factory=list)


def convert_text_user_paths(
    text: str,
    target_username: Optional[str] = None,
) -> Tuple[str, List[str]]:
    """
    Replace hardcoded <Drive>:\\Users\\<username>\\... occurrences in `text`
    with %LOCALAPPDATA%, %APPDATA%, or %USERPROFILE%.
    If `target_username` is provided (e.g. 'raymond'), only that username is converted;
    if empty/None, any Windows profile username under \\Users\\ is converted.
    Returns: (converted_text, list_of_matched_usernames)
    """
    if not text:
        return text, []

    filter_user = target_username.strip().lower() if target_username else ""
    found_users: List[str] = []

    def _replace_user_match(m: re.Match) -> str:
        user_seg = m.group(2)
        sub_path = m.group(3) or ""

        if filter_user and user_seg.lower() != filter_user:
            return m.group(0)

        if user_seg not in found_users:
            found_users.append(user_seg)

        sub_lower = sub_path.lower()
        if sub_lower == r"\appdata\local":
            return "%LOCALAPPDATA%"
        if sub_lower.startswith("\\appdata\\local\\"):
            return "%LOCALAPPDATA%\\" + sub_path[14:]
        if sub_lower == r"\appdata\roaming":
            return "%APPDATA%"
        if sub_lower.startswith("\\appdata\\roaming\\"):
            return "%APPDATA%\\" + sub_path[16:]
        if not sub_path:
            return "%USERPROFILE%"
        return "%USERPROFILE%" + sub_path

    updated = _USER_PATH_RE.sub(_replace_user_match, text)

    # Also normalize C:\Windows -> %SystemRoot% if user paths were converted or target is Windows
    def _replace_windir(m: re.Match) -> str:
        sub = m.group(2) or ""
        return "%SystemRoot%" + sub

    updated = _WINDIR_RE.sub(_replace_windir, updated)
    return updated, found_users


def _read_raw_lnk_fields(lnk_path: str) -> Tuple[str, str, str, str, int, int, str]:
    """
    Read raw unexpanded fields from a .lnk file using IShellLink (SLGP_RAWPATH).
    Returns: (target, args, workdir, icon_path, icon_index, show_cmd, description)
    """
    try:
        sl = pythoncom.CoCreateInstance(
            shell.CLSID_ShellLink,
            None,
            pythoncom.CLSCTX_INPROC_SERVER,
            shell.IID_IShellLink,
        )
        pf = sl.QueryInterface(pythoncom.IID_IPersistFile)
        pf.Load(lnk_path, 0)  # STGM_READ = 0

        raw_target, _ = sl.GetPath(SLGP_RAWPATH)
        raw_args = sl.GetArguments() or ""
        raw_workdir = sl.GetWorkingDirectory() or ""
        raw_icon_path, icon_idx = sl.GetIconLocation()
        show_cmd = sl.GetShowCmd() or SW_SHOWNORMAL
        desc = sl.GetDescription() or ""
        return (
            raw_target or "",
            raw_args,
            raw_workdir,
            raw_icon_path or "",
            int(icon_idx or 0),
            int(show_cmd),
            desc,
        )
    except Exception:
        ws_shell = win32com.client.Dispatch("WScript.Shell")
        sc = ws_shell.CreateShortcut(lnk_path)
        icon_loc = sc.IconLocation or ""
        if "," in icon_loc:
            ip, idx_s = icon_loc.rsplit(",", 1)
            try:
                idx_i = int(idx_s.strip())
            except Exception:
                idx_i = 0
        else:
            ip, idx_i = icon_loc, 0
        return (
            sc.TargetPath or "",
            sc.Arguments or "",
            sc.WorkingDirectory or "",
            ip.strip(),
            idx_i,
            int(sc.WindowStyle or SW_SHOWNORMAL),
            sc.Description or "",
        )


def inspect_shortcut_file(
    lnk_path: str,
    target_username: Optional[str] = None,
) -> ShortcutInspection:
    """Analyze a single .lnk file for username-dependent paths."""
    raw_target, raw_args, raw_workdir, raw_icon_path, icon_idx, show_cmd, desc = _read_raw_lnk_fields(lnk_path)

    new_target, u1 = convert_text_user_paths(raw_target, target_username)
    new_args, u2 = convert_text_user_paths(raw_args, target_username)
    new_workdir, u3 = convert_text_user_paths(raw_workdir, target_username)
    new_icon_path, u4 = convert_text_user_paths(raw_icon_path, target_username)
    new_show_cmd = show_cmd

    # If explorer.exe is used as proxy and Arguments now contain %VAR%, route via cmd.exe /c start ""
    # because explorer.exe does not expand environment variables in command-line arguments.
    target_lower = new_target.lower()
    if (
        (target_lower.endswith("\\explorer.exe") or target_lower == "explorer.exe")
        and "%" in new_args
    ):
        clean_arg = new_args.strip()
        if not (clean_arg.startswith('"') and clean_arg.endswith('"')):
            clean_arg = f'"{clean_arg}"'
        new_target = r"%SystemRoot%\System32\cmd.exe"
        new_args = f'/c start "" {clean_arg}'
        new_show_cmd = SW_SHOWMINNOACTIVE

    all_users: List[str] = []
    for u in (*u1, *u2, *u3, *u4):
        if u not in all_users:
            all_users.append(u)

    changes: List[str] = []
    if new_target != raw_target:
        changes.append(f"目标: {raw_target} → {new_target}")
    if new_args != raw_args:
        changes.append(f"参数: {raw_args} → {new_args}")
    if new_workdir != raw_workdir:
        changes.append(f"起始位置: {raw_workdir} → {new_workdir}")
    if new_icon_path != raw_icon_path:
        changes.append(f"图标: {raw_icon_path} → {new_icon_path}")

    needs_conv = len(all_users) > 0 and len(changes) > 0

    return ShortcutInspection(
        lnk_path=os.path.normpath(lnk_path),
        lnk_name=os.path.basename(lnk_path),
        matched_usernames=all_users,
        old_target=raw_target,
        new_target=new_target,
        old_args=raw_args,
        new_args=new_args,
        old_workdir=raw_workdir,
        new_workdir=new_workdir,
        old_icon_path=raw_icon_path,
        new_icon_path=new_icon_path,
        icon_index=icon_idx,
        show_cmd=show_cmd,
        new_show_cmd=new_show_cmd,
        description=desc,
        needs_conversion=needs_conv,
        change_summary=changes,
    )


def scan_shortcuts_for_user_dependency(
    scan_path: str,
    target_username: Optional[str] = None,
    recursive: bool = True,
) -> List[ShortcutInspection]:
    """
    Scan a single .lnk file or a directory of .lnk files and return all items
    that depend on the specified username (or any Windows username if empty).
    """
    p = Path(os.path.normpath(scan_path))
    if not p.exists():
        return []

    lnk_files: List[Path] = []
    if p.is_file():
        if p.suffix.lower() == ".lnk":
            lnk_files.append(p)
    elif p.is_dir():
        iterator = p.rglob("*.lnk") if recursive else p.glob("*.lnk")
        for item in iterator:
            if item.is_file():
                lnk_files.append(item)

    results: List[ShortcutInspection] = []
    for f in sorted(lnk_files, key=lambda x: str(x).lower()):
        try:
            info = inspect_shortcut_file(str(f), target_username=target_username)
            if info.needs_conversion:
                results.append(info)
        except Exception:
            continue
    return results


def apply_shortcut_conversion(
    item: ShortcutInspection,
    create_backup: bool = True,
) -> Tuple[bool, str]:
    """
    Rewrite an inspected .lnk file using portable environment variables and strip
    machine/user LinkInfo tracking data.
    """
    lnk_path = item.lnk_path
    if not os.path.isfile(lnk_path):
        return False, f"文件不存在: {lnk_path}"

    if create_backup:
        bak_path = lnk_path + ".bak"
        try:
            if not os.path.exists(bak_path):
                shutil.copy2(lnk_path, bak_path)
        except Exception as exc:
            return False, f"创建备份失败 ({os.path.basename(lnk_path)}): {exc}"

    try:
        sl = pythoncom.CoCreateInstance(
            shell.CLSID_ShellLink,
            None,
            pythoncom.CLSCTX_INPROC_SERVER,
            shell.IID_IShellLink,
        )
        if item.new_target:
            sl.SetPath(item.new_target)
        if item.new_args:
            sl.SetArguments(item.new_args)
        if item.new_workdir:
            sl.SetWorkingDirectory(item.new_workdir)
        if item.new_icon_path:
            sl.SetIconLocation(item.new_icon_path, int(item.icon_index))
        if item.description:
            sl.SetDescription(item.description)
        sl.SetShowCmd(int(item.new_show_cmd))

        try:
            sldl = sl.QueryInterface(shell.IID_IShellLinkDataList)
            flags = sldl.GetFlags()
            sldl.SetFlags(flags | SLDF_FORCE_NO_LINKINFO)
        except Exception:
            pass

        pf = sl.QueryInterface(pythoncom.IID_IPersistFile)
        pf.Save(lnk_path, True)
        return True, lnk_path
    except Exception as exc:
        return False, f"写入失败 ({os.path.basename(lnk_path)}): {exc}"