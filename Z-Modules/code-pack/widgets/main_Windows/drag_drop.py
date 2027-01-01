# -*- coding: utf-8 -*-
"""
拖放导入控制模块:
- 普通权限: 全子控件启用 Qt OLE 拖放，经 eventFilter 统一解析并显示防抖高亮遮罩
  (支持 QUrl / text/uri-list / Windows FileNameW / 本地文本路径)
- 管理员权限: 关闭 Qt OLE 注册，改用 DragAcceptFiles + QAbstractNativeEventFilter
  接收 WM_DROPFILES，避免 UIPI 拦截
"""

from __future__ import annotations

import sys
from pathlib import Path
from typing import Callable, Optional

from modules.qt_compat import (
    ACTION_COPY,
    EV_DRAG_ENTER,
    EV_DRAG_LEAVE,
    EV_DRAG_MOVE,
    EV_DROP,
    QAbstractNativeEventFilter,
    QApplication,
    QTimer,
    QUrl,
    QWidget,
)
from modules.win_utils import enable_win32_file_drop, extract_paths_from_hdrop
from widgets.drop_overlay import DropOverlay

_WM_DROPFILES = 0x0233
if sys.platform == "win32":
    import ctypes
    from ctypes import wintypes

    class _WinMSG(ctypes.Structure):
        _fields_ = [
            ("hwnd", wintypes.HWND),
            ("message", wintypes.UINT),
            ("wParam", wintypes.WPARAM),
            ("lParam", wintypes.LPARAM),
            ("time", wintypes.DWORD),
            ("pt", wintypes.POINT),
        ]
else:
    _WinMSG = None


def safe_path_exists(candidate: str) -> bool:
    if not candidate:
        return False
    try:
        return Path(candidate).exists()
    except OSError:
        return False


def extract_local_paths(mime_data) -> list[Path]:
    """从 Qt QMimeData 中兼容提取本地文件与文件夹路径"""
    if mime_data is None:
        return []

    paths: list[Path] = []
    seen: set[str] = set()

    def _append_path(raw: str) -> None:
        cleaned = (raw or "").strip().strip('"\'')
        if not cleaned or not safe_path_exists(cleaned):
            return
        key = cleaned.lower()
        if key not in seen:
            seen.add(key)
            paths.append(Path(cleaned))

    # 1. 标准 QUrl 列表（资源管理器、桌面等主要来源）
    if mime_data.hasUrls():
        for url in mime_data.urls():
            local = url.toLocalFile() if (url.isLocalFile() or url.scheme().lower() == "file") else ""
            if local:
                _append_path(local)

    # 2. text/uri-list 原始字节兜底（VS Code / 跨工具来源）
    if not paths and mime_data.hasFormat("text/uri-list"):
        raw_bytes = bytes(mime_data.data("text/uri-list"))
        for line in raw_bytes.decode("utf-8", errors="ignore").splitlines():
            line = line.strip()
            if not line or line.startswith("#"):
                continue
            url = QUrl(line)
            local = url.toLocalFile() if (url.isLocalFile() or url.scheme().lower() == "file") else ""
            if local:
                _append_path(local)

    # 3. Windows FileNameW 格式兜底
    if not paths and mime_data.hasFormat('application/x-qt-windows-mime;value="FileNameW"'):
        raw_bytes = bytes(mime_data.data('application/x-qt-windows-mime;value="FileNameW"'))
        for chunk in raw_bytes.decode("utf-16-le", errors="ignore").split("\x00"):
            _append_path(chunk)

    # 4. 纯文本路径兜底（仅接收真实存在的本地路径）
    if not paths and mime_data.hasText():
        for line in mime_data.text().splitlines():
            _append_path(line)

    return paths


class _WinDropNativeFilter(QAbstractNativeEventFilter):
    """仅在管理员模式下安装的原生事件过滤器，用于安全接收 WM_DROPFILES"""

    def __init__(self, target_hwnd_getter: Callable[[], int], on_paths_dropped: Callable[[list[Path]], None]):
        super().__init__()
        self._get_hwnd = target_hwnd_getter
        self._on_paths_dropped = on_paths_dropped

    def nativeEventFilter(self, eventType, message):
        if sys.platform == "win32" and _WinMSG is not None:
            try:
                ev_name = eventType.data() if hasattr(eventType, "data") else bytes(eventType)
                if ev_name in (b"windows_generic_MSG", b"windows_dispatcher_MSG"):
                    msg_ptr = int(message)
                    if msg_ptr:
                        msg = _WinMSG.from_address(msg_ptr)
                        if msg.message == _WM_DROPFILES:
                            target_hwnd = int(self._get_hwnd() or 0)
                            msg_hwnd = int(msg.hwnd or 0)
                            if target_hwnd and msg_hwnd == target_hwnd:
                                dropped = extract_paths_from_hdrop(int(msg.wParam))
                                if dropped:
                                    self._on_paths_dropped(dropped)
                                return True, 0
            except Exception:
                pass
        return False, 0


class DragDropController:
    """统一管理普通权限 Qt OLE 拖放与管理员权限 WM_DROPFILES 兼容拖放"""

    def __init__(
        self,
        window: QWidget,
        overlay: DropOverlay,
        parent_card: QWidget,
        is_elevated: bool,
        on_paths_dropped: Callable[[list[Path]], None],
        on_elevated_ready: Optional[Callable[[], None]] = None,
        is_closing_getter: Optional[Callable[[], bool]] = None,
    ):
        self._window = window
        self._overlay = overlay
        self._parent_card = parent_card
        self._is_elevated = is_elevated
        self._on_paths_dropped = on_paths_dropped
        self._on_elevated_ready = on_elevated_ready
        self._is_closing = is_closing_getter or (lambda: False)

        self._drop_hwnd = 0
        self._native_configured = False
        self._native_filter: Optional[_WinDropNativeFilter] = None

        # 拖放遮罩防抖隐藏定时器，避免鼠标跨子控件时闪烁
        self._hide_timer = QTimer(window)
        self._hide_timer.setSingleShot(True)
        self._hide_timer.timeout.connect(self.hide_overlay)

    @property
    def is_elevated(self) -> bool:
        return self._is_elevated

    def configure_targets(self, enabled: Optional[bool] = None) -> None:
        """
        普通权限: 全部子控件（除 DropOverlay）开启 Qt OLE 拖放接收
        管理员权限: 全部关闭 Qt OLE 注册，避免与 WM_DROPFILES / UIPI 冲突
        """
        if enabled is None:
            enabled = not self._is_elevated
        for w in [self._window, *self._window.findChildren(QWidget)]:
            if w is self._overlay:
                w.setAcceptDrops(False)
                continue
            w.setAcceptDrops(enabled)

    def reset_native_state(self) -> None:
        self._drop_hwnd = 0
        self._native_configured = False

    def _dispatch_paths_async(self, paths: list[Path]) -> None:
        if self._is_closing() or not paths:
            return
        QTimer.singleShot(0, lambda p=list(paths): self._on_paths_dropped(p))

    def install_elevated_support(self) -> bool:
        """仅在管理员模式下启用 DragAcceptFiles + QAbstractNativeEventFilter"""
        if self._is_closing() or not self._is_elevated or sys.platform != "win32":
            return False
        try:
            hwnd = int(self._window.winId())
        except Exception:
            return False
        if not hwnd:
            return False

        if hwnd == self._drop_hwnd and self._native_configured:
            return True

        self._drop_hwnd = hwnd
        mode = enable_win32_file_drop(hwnd, use_wm_dropfiles=True, revoke_ole=False)
        self._native_configured = (mode == "wm_dropfiles")

        if self._native_configured and self._native_filter is None:
            app = QApplication.instance()
            if app is not None:
                self._native_filter = _WinDropNativeFilter(
                    target_hwnd_getter=lambda: self._drop_hwnd,
                    on_paths_dropped=self._dispatch_paths_async,
                )
                app.installNativeEventFilter(self._native_filter)

        if self._native_configured and self._on_elevated_ready is not None:
            self._on_elevated_ready()

        return self._native_configured

    def sync_overlay_geometry(self) -> None:
        self._overlay.setGeometry(self._parent_card.rect())
        if self._overlay.isVisible():
            self._overlay.raise_()

    def hide_overlay(self) -> None:
        self._overlay.setVisible(False)

    def schedule_hide_overlay(self) -> None:
        self._hide_timer.start(80)

    def _accept_drag_event(self, event) -> None:
        if hasattr(event, "possibleActions") and bool(event.possibleActions() & ACTION_COPY):
            event.setDropAction(ACTION_COPY)
            event.accept()
        else:
            event.acceptProposedAction()

    def handle_drag_enter(self, event) -> None:
        if self._is_elevated:
            event.ignore()
            return
        paths = extract_local_paths(event.mimeData())
        if paths:
            self._hide_timer.stop()
            self._accept_drag_event(event)
            self.sync_overlay_geometry()
            self._overlay.set_drop_info(item_count=len(paths))
            self._overlay.setVisible(True)
            self._overlay.raise_()
        else:
            event.ignore()

    def handle_drag_move(self, event) -> None:
        if self._is_elevated:
            event.ignore()
            return
        if extract_local_paths(event.mimeData()):
            self._hide_timer.stop()
            self._accept_drag_event(event)
        else:
            event.ignore()

    def handle_drop(self, event) -> None:
        self._hide_timer.stop()
        self._overlay.setVisible(False)
        if self._is_elevated:
            event.ignore()
            return
        paths = extract_local_paths(event.mimeData())
        if not paths:
            event.ignore()
            return
        self._accept_drag_event(event)
        self._dispatch_paths_async(paths)

    def handle_event(self, ev_type, obj, event) -> bool:
        """供主窗口 eventFilter 调用，统一拦截主窗口及其子控件的拖放事件"""
        if ev_type not in (EV_DRAG_ENTER, EV_DRAG_MOVE, EV_DRAG_LEAVE, EV_DROP):
            return False
        if self._is_elevated:
            return False
        if not (
            isinstance(obj, QWidget)
            and obj is not self._overlay
            and (obj is self._window or (not obj.isWindow() and self._window.isAncestorOf(obj)))
        ):
            return False

        if ev_type == EV_DRAG_ENTER:
            self.handle_drag_enter(event)
        elif ev_type == EV_DRAG_MOVE:
            self.handle_drag_move(event)
        elif ev_type == EV_DRAG_LEAVE:
            self.schedule_hide_overlay()
        else:
            self.handle_drop(event)
        return True

    def cleanup(self) -> None:
        self._hide_timer.stop()
        if self._native_filter is not None:
            app = QApplication.instance()
            if app is not None:
                try:
                    app.removeNativeEventFilter(self._native_filter)
                except Exception:
                    pass
            self._native_filter = None