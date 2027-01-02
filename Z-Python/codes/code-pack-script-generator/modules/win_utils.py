# -*- coding: utf-8 -*-
"""Windows 原生系统级工具 (真实桌面 / 磁盘枚举 / 剪贴板文件注入 / 句柄解锁)。"""

import ctypes
from ctypes import wintypes
import subprocess
import sys
from pathlib import Path


def get_windows_desktop() -> Path:
    """获取当前用户的 Windows 真实桌面路径"""
    if sys.platform == "win32":
        try:
            shell32 = ctypes.windll.shell32
            shell32.SHGetFolderPathW.argtypes = [
                wintypes.HWND, ctypes.c_int, wintypes.HANDLE, wintypes.DWORD, wintypes.LPWSTR
            ]
            shell32.SHGetFolderPathW.restype = ctypes.c_long
            buf = ctypes.create_unicode_buffer(wintypes.MAX_PATH)
            if shell32.SHGetFolderPathW(None, 0x0000, None, 0, buf) == 0:
                p = Path(buf.value)
                if p.exists():
                    return p
        except Exception:
            pass
    return Path.home() / "Desktop"


def get_system_drives() -> list[Path]:
    """获取本地可用磁盘根目录列表"""
    if sys.platform == "win32":
        drives = []
        bitmask = ctypes.windll.kernel32.GetLogicalDrives()
        for idx in range(26):
            if bitmask & (1 << idx):
                letter = chr(ord("A") + idx)
                p = Path(f"{letter}:\\")
                if p.exists():
                    drives.append(p)
        if drives:
            return drives
    return [Path("/")]


def copy_file_to_clipboard(file_path: Path) -> bool:
    """调用 PowerShell .NET WinForms 将文件实体 (CF_HDROP) 写入剪贴板"""
    if not file_path.exists():
        return False

    abs_path = str(file_path.resolve()).replace("'", "''")
    ps_cmd = (
        "Add-Type -AssemblyName System.Windows.Forms; "
        "$files = New-Object System.Collections.Specialized.StringCollection; "
        f"$files.Add('{abs_path}'); "
        "[System.Windows.Forms.Clipboard]::SetFileDropList($files); "
        "if ([System.Windows.Forms.Clipboard]::ContainsFileDropList()) { exit 0 } else { exit 1 }"
    )

    try:
        creation_flags = 0x08000000 if sys.platform == "win32" else 0
        proc = subprocess.run(
            ["powershell", "-NoProfile", "-Sta", "-Command", ps_cmd],
            capture_output=True,
            text=True,
            creationflags=creation_flags
        )
        return proc.returncode == 0
    except Exception:
        return False


def force_close_and_release(file_path: Path):
    """调用 Windows Restart Manager 解除目标文件占用"""
    if not file_path.exists():
        return
    try:
        with open(file_path, "a", encoding="utf-8"):
            pass
        return
    except PermissionError:
        pass
    except Exception:
        return

    if sys.platform != "win32":
        return

    try:
        rstrtmgr = ctypes.WinDLL("rstrtmgr")
    except Exception:
        subprocess.run(["taskkill", "/F", "/IM", "Typora.exe"], capture_output=True)
        return

    session_key = (wintypes.WCHAR * 33)()
    session_handle = wintypes.DWORD()
    if rstrtmgr.RmStartSession(ctypes.byref(session_handle), 0, session_key) != 0:
        return

    try:
        file_paths = (wintypes.LPCWSTR * 1)(str(file_path.resolve()))
        if rstrtmgr.RmRegisterResources(session_handle, 1, file_paths, 0, None, 0, None) != 0:
            return

        n_proc_needed = wintypes.UINT(0)
        n_proc = wintypes.UINT(0)
        reboot_reasons = wintypes.DWORD()
        res = rstrtmgr.RmGetList(
            session_handle, ctypes.byref(n_proc_needed), ctypes.byref(n_proc), None, ctypes.byref(reboot_reasons)
        )
        if res == 234 or n_proc_needed.value > 0:
            class RM_UNIQUE_PROCESS(ctypes.Structure):
                _fields_ = [("dwProcessId", wintypes.DWORD), ("ProcessStartTime", wintypes.FILETIME)]

            class RM_PROCESS_INFO(ctypes.Structure):
                _fields_ = [
                    ("Process", RM_UNIQUE_PROCESS),
                    ("strAppName", wintypes.WCHAR * 256),
                    ("strServiceShortName", wintypes.WCHAR * 64),
                    ("ApplicationType", wintypes.DWORD),
                    ("AppStatus", wintypes.DWORD),
                    ("TSSessionId", wintypes.DWORD),
                    ("bRestartable", wintypes.BOOL)
                ]

            n_proc = wintypes.UINT(n_proc_needed.value)
            proc_info = (RM_PROCESS_INFO * n_proc.value)()
            if rstrtmgr.RmGetList(
                session_handle, ctypes.byref(n_proc_needed), ctypes.byref(n_proc), proc_info, ctypes.byref(reboot_reasons)
            ) == 0:
                for i in range(n_proc.value):
                    pid = proc_info[i].Process.dwProcessId
                    subprocess.run(["taskkill", "/F", "/PID", str(pid)], capture_output=True)
    finally:
        rstrtmgr.RmEndSession(session_handle)