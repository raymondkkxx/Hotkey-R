# -*- coding: utf-8 -*-
"""
Windows 平台工具层:
1. High DPI 兼容占位 (Qt 6 默认托管 Per-Monitor V2，避免提前锁定导致警告)
2. 真实桌面与命令行初始路径解析
3. 进程提权检测与 WM_DROPFILES 安全启用 (避免外部随意 RevokeDragDrop 干扰 Qt)
4. 64 位安全 CF_HDROP + Preferred DropEffect 文件对象剪贴板写入 (非文本)
5. 资源管理器高亮定位
6. 与 Hotkey-R 通知服务 (127.0.0.1:15057) 的非阻塞 Toast 对接
"""

from __future__ import annotations

import json
import os
import struct
import subprocess
import sys
import threading
import time
import urllib.request
from pathlib import Path

from modules.config import NOTIFICATION_PORT


def enable_high_dpi_awareness(force_legacy: bool = False) -> None:
    """
    保留用于兼容旧版调用。
    Qt 6 (PySide6 / PyQt6) 默认已启用 DPI_AWARENESS_CONTEXT_PER_MONITOR_AWARE_V2，
    若提前手动调用 SetProcessDpiAwareness(2)，Windows 会拒绝 Qt 的上下文设置并打印警告。
    仅在明确需要兼容无内置 High DPI 的旧环境 (如 Tkinter) 时传入 force_legacy=True。
    """
    if not force_legacy or sys.platform != "win32":
        return
    try:
        import ctypes
        ctypes.WinDLL("shcore").SetProcessDpiAwareness(2)
    except Exception:
        try:
            import ctypes
            ctypes.WinDLL("user32").SetProcessDPIAware()
        except Exception:
            pass


def is_process_elevated() -> bool:
    """检测当前进程是否以管理员权限 (High Integrity) 运行"""
    if sys.platform != "win32":
        return False
    try:
        import ctypes
        from ctypes import wintypes

        TOKEN_QUERY = 0x0008
        TOKEN_ELEVATION = 20

        kernel32 = ctypes.WinDLL("kernel32", use_last_error=True)
        advapi32 = ctypes.WinDLL("advapi32", use_last_error=True)

        kernel32.GetCurrentProcess.argtypes = []
        kernel32.GetCurrentProcess.restype = wintypes.HANDLE
        kernel32.CloseHandle.argtypes = [wintypes.HANDLE]
        kernel32.CloseHandle.restype = wintypes.BOOL

        advapi32.OpenProcessToken.argtypes = [
            wintypes.HANDLE,
            wintypes.DWORD,
            ctypes.POINTER(wintypes.HANDLE),
        ]
        advapi32.OpenProcessToken.restype = wintypes.BOOL
        advapi32.GetTokenInformation.argtypes = [
            wintypes.HANDLE,
            ctypes.c_int,
            wintypes.LPVOID,
            wintypes.DWORD,
            ctypes.POINTER(wintypes.DWORD),
        ]
        advapi32.GetTokenInformation.restype = wintypes.BOOL

        h_token = wintypes.HANDLE()
        if not advapi32.OpenProcessToken(kernel32.GetCurrentProcess(), TOKEN_QUERY, ctypes.byref(h_token)):
            return False
        try:
            elevation = wintypes.DWORD(0)
            ret_len = wintypes.DWORD(0)
            ok = advapi32.GetTokenInformation(
                h_token,
                TOKEN_ELEVATION,
                ctypes.byref(elevation),
                ctypes.sizeof(elevation),
                ctypes.byref(ret_len),
            )
            return bool(ok and elevation.value != 0)
        finally:
            kernel32.CloseHandle(h_token)
    except Exception:
        return False


def enable_win32_file_drop(
    hwnd: int,
    use_wm_dropfiles: bool = False,
    revoke_ole: bool = False,
) -> str:
    """
    为顶层窗口安全启用 WM_DROPFILES 接收（主要供管理员权限模式使用）。
    - use_wm_dropfiles=False: 不干预 Qt 的 OLE 拖放，直接返回 "ole"
    - use_wm_dropfiles=True: 放行 UIPI 拖放消息并调用 DragAcceptFiles(hwnd, True)
    - revoke_ole=False (默认): 绝不擅自撤销 Qt 已注册的 COM IDropTarget

    返回值: "ole" | "wm_dropfiles" | "non_windows" | "error"
    """
    if sys.platform != "win32" or not hwnd:
        return "non_windows"
    if not use_wm_dropfiles:
        return "ole"

    try:
        import ctypes
        from ctypes import wintypes

        MSGFLT_ALLOW = 1
        WM_DROPFILES = 0x0233
        WM_COPYGLOBALDATA = 0x0049
        WM_COPYDATA = 0x004A

        user32 = ctypes.WinDLL("user32", use_last_error=True)
        shell32 = ctypes.WinDLL("shell32", use_last_error=True)

        user32.ChangeWindowMessageFilterEx.argtypes = [
            wintypes.HWND,
            wintypes.UINT,
            wintypes.DWORD,
            wintypes.LPVOID,
        ]
        user32.ChangeWindowMessageFilterEx.restype = wintypes.BOOL

        shell32.DragAcceptFiles.argtypes = [wintypes.HWND, wintypes.BOOL]
        shell32.DragAcceptFiles.restype = None

        h_wnd = wintypes.HWND(hwnd)

        for msg_id in (WM_DROPFILES, WM_COPYGLOBALDATA, WM_COPYDATA):
            try:
                user32.ChangeWindowMessageFilterEx(h_wnd, msg_id, MSGFLT_ALLOW, None)
            except Exception:
                pass

        if revoke_ole:
            try:
                ole32 = ctypes.WinDLL("ole32", use_last_error=True)
                user32.GetPropW.argtypes = [wintypes.HWND, wintypes.LPCWSTR]
                user32.GetPropW.restype = wintypes.HANDLE
                ole32.RevokeDragDrop.argtypes = [wintypes.HWND]
                ole32.RevokeDragDrop.restype = ctypes.c_long
                if user32.GetPropW(h_wnd, "OleDropTargetInterface"):
                    ole32.RevokeDragDrop(h_wnd)
            except Exception:
                pass

        shell32.DragAcceptFiles(h_wnd, True)
        return "wm_dropfiles"
    except Exception:
        return "error"


def extract_paths_from_hdrop(hdrop_val: int) -> list[Path]:
    """从 WM_DROPFILES 的 wParam (HDROP) 中提取全部文件与文件夹路径"""
    if sys.platform != "win32" or not hdrop_val:
        return []
    try:
        import ctypes
        from ctypes import wintypes

        shell32 = ctypes.WinDLL("shell32", use_last_error=True)
        shell32.DragQueryFileW.argtypes = [
            wintypes.HANDLE,
            wintypes.UINT,
            wintypes.LPWSTR,
            wintypes.UINT,
        ]
        shell32.DragQueryFileW.restype = wintypes.UINT
        shell32.DragFinish.argtypes = [wintypes.HANDLE]
        shell32.DragFinish.restype = None

        hdrop = wintypes.HANDLE(hdrop_val)
        paths: list[Path] = []
        try:
            count = shell32.DragQueryFileW(hdrop, 0xFFFFFFFF, None, 0)
            for idx in range(count):
                char_len = shell32.DragQueryFileW(hdrop, idx, None, 0)
                if char_len <= 0:
                    continue
                buf = ctypes.create_unicode_buffer(char_len + 1)
                if shell32.DragQueryFileW(hdrop, idx, buf, char_len + 1) > 0 and buf.value:
                    paths.append(Path(buf.value))
        finally:
            shell32.DragFinish(hdrop)
        return paths
    except Exception:
        return []


def get_desktop_path() -> Path:
    """获取真实桌面路径 (兼容 OneDrive 重定向与中英文路径)"""
    if sys.platform == "win32":
        try:
            import winreg
            key = winreg.OpenKey(
                winreg.HKEY_CURRENT_USER,
                r"Software\Microsoft\Windows\CurrentVersion\Explorer\User Shell Folders",
            )
            desktop_val, _ = winreg.QueryValueEx(key, "Desktop")
            desktop_path = Path(os.path.expandvars(desktop_val))
            if desktop_path.exists():
                return desktop_path
        except Exception:
            pass

    for candidate in (Path.home() / "Desktop", Path.home() / "桌面"):
        if candidate.exists():
            return candidate
    return Path.home() / "Desktop"


def get_initial_dir(argv=None) -> Path:
    """解析初始工作区根目录：优先读取命令行参数，否则回退真实桌面"""
    args = sys.argv if argv is None else argv
    if len(args) > 1 and str(args[1]).strip():
        raw_arg = str(args[1]).strip().strip('"\'')
        candidate = Path(raw_arg).resolve()
        if candidate.is_dir():
            return candidate
        if candidate.is_file():
            return candidate.parent
    return get_desktop_path()


def get_cli_import_paths(argv=None) -> list[Path]:
    """解析命令行传入的全部有效文件或文件夹路径"""
    args = sys.argv if argv is None else argv
    results: list[Path] = []
    for raw in args[1:]:
        cleaned = str(raw).strip().strip('"\'')
        if not cleaned:
            continue
        p = Path(cleaned)
        if p.exists():
            results.append(p.resolve())
    return results


def _copy_file_via_qt_fallback(file_path: Path) -> bool:
    """非 Windows 或 Win32 API 冲突时的 Qt QMimeData 文件对象兜底"""
    try:
        from modules.qt_compat import QApplication, QMimeData, QUrl
        app = QApplication.instance()
        if app is None:
            return False
        mime = QMimeData()
        mime.setUrls([QUrl.fromLocalFile(str(file_path.resolve()))])
        clipboard = app.clipboard()
        if clipboard is None:
            return False
        clipboard.setMimeData(mime)
        return True
    except Exception:
        return False


def copy_file_object_to_clipboard(file_path: Path, hwnd: int = 0) -> bool:
    """
    将文件对象本身以 CF_HDROP 格式写入 Windows 系统剪贴板 (而非文件文本内容)。
    同时写入 Preferred DropEffect=DROPEFFECT_COPY，便于直接 Ctrl+V 粘贴到
    资源管理器、微信、网页 AI 对话框等目标中作为文件附件发送。
    """
    target = Path(file_path)
    if not target.is_file():
        return False

    if sys.platform != "win32":
        return _copy_file_via_qt_fallback(target)

    try:
        import ctypes
        from ctypes import wintypes

        CF_HDROP = 15
        GHND = 0x0042           # GMEM_MOVEABLE | GMEM_ZEROINIT
        DROPEFFECT_COPY = 1

        kernel32 = ctypes.WinDLL("kernel32", use_last_error=True)
        user32 = ctypes.WinDLL("user32", use_last_error=True)

        # 显式声明 64 位签名，防止内存句柄截断
        kernel32.GlobalAlloc.argtypes = [wintypes.UINT, ctypes.c_size_t]
        kernel32.GlobalAlloc.restype = wintypes.HGLOBAL

        kernel32.GlobalLock.argtypes = [wintypes.HGLOBAL]
        kernel32.GlobalLock.restype = ctypes.c_void_p

        kernel32.GlobalUnlock.argtypes = [wintypes.HGLOBAL]
        kernel32.GlobalUnlock.restype = wintypes.BOOL

        kernel32.GlobalFree.argtypes = [wintypes.HGLOBAL]
        kernel32.GlobalFree.restype = wintypes.HGLOBAL

        user32.OpenClipboard.argtypes = [wintypes.HWND]
        user32.OpenClipboard.restype = wintypes.BOOL

        user32.EmptyClipboard.argtypes = []
        user32.EmptyClipboard.restype = wintypes.BOOL

        user32.SetClipboardData.argtypes = [wintypes.UINT, wintypes.HANDLE]
        user32.SetClipboardData.restype = wintypes.HANDLE

        user32.CloseClipboard.argtypes = []
        user32.CloseClipboard.restype = wintypes.BOOL

        user32.RegisterClipboardFormatW.argtypes = [wintypes.LPCWSTR]
        user32.RegisterClipboardFormatW.restype = wintypes.UINT

        def _alloc_and_set(fmt_id: int, payload: bytes) -> bool:
            h_mem = kernel32.GlobalAlloc(GHND, len(payload))
            if not h_mem:
                return False
            p_mem = kernel32.GlobalLock(h_mem)
            if not p_mem:
                kernel32.GlobalFree(h_mem)
                return False
            ctypes.memmove(p_mem, payload, len(payload))
            kernel32.GlobalUnlock(h_mem)
            if not user32.SetClipboardData(fmt_id, h_mem):
                kernel32.GlobalFree(h_mem)
                return False
            return True

        resolved_path = str(target.resolve())
        header = struct.pack("<IiiII", 20, 0, 0, 0, 1)
        drop_bytes = header + (resolved_path + "\0\0").encode("utf-16-le")
        effect_bytes = struct.pack("<I", DROPEFFECT_COPY)
        cf_drop_effect = user32.RegisterClipboardFormatW("Preferred DropEffect")

        owner_hwnd = wintypes.HWND(hwnd) if hwnd else None

        opened = False
        for _ in range(8):
            if user32.OpenClipboard(owner_hwnd):
                opened = True
                break
            time.sleep(0.04)

        if not opened:
            return _copy_file_via_qt_fallback(target)

        try:
            if not user32.EmptyClipboard():
                return False
            if not _alloc_and_set(CF_HDROP, drop_bytes):
                return False
            if cf_drop_effect:
                _alloc_and_set(cf_drop_effect, effect_bytes)
            return True
        finally:
            user32.CloseClipboard()
    except Exception:
        return _copy_file_via_qt_fallback(target)


def reveal_in_explorer(target_path: Path) -> bool:
    """在系统文件管理器中打开目录或选中目标文件"""
    target = Path(target_path)
    if not target.exists():
        return False
    try:
        if sys.platform == "win32":
            if target.is_file():
                subprocess.Popen(f'explorer /select,"{target.resolve()}"')
            else:
                os.startfile(str(target.resolve()))
            return True
        elif sys.platform == "darwin":
            if target.is_file():
                subprocess.Popen(["open", "-R", str(target.resolve())])
            else:
                subprocess.Popen(["open", str(target.resolve())])
            return True
        else:
            folder = target.parent if target.is_file() else target
            subprocess.Popen(["xdg-open", str(folder.resolve())])
            return True
    except Exception:
        try:
            if sys.platform == "win32":
                os.startfile(str(target.parent if target.is_file() else target))
                return True
        except Exception:
            pass
        return False


def send_toast_notification(
    text: str,
    duration: int = 1800,
    tip_type: str = "info",
    port: int = NOTIFICATION_PORT,
) -> None:
    """非阻塞向本地通知服务 (127.0.0.1:15057) 推送 Toast，服务未启动时静默跳过"""
    def _worker():
        payload = json.dumps(
            {"text": text, "duration": duration, "type": tip_type},
            ensure_ascii=False,
        ).encode("utf-8")
        url = f"http://127.0.0.1:{port}/toast"
        req = urllib.request.Request(
            url,
            data=payload,
            headers={"Content-Type": "application/json; charset=utf-8"},
            method="POST",
        )
        try:
            with urllib.request.urlopen(req, timeout=0.35):
                pass
        except Exception:
            pass

    threading.Thread(target=_worker, daemon=True).start()