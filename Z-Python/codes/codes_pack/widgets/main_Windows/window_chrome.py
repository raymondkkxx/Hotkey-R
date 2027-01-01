# -*- coding: utf-8 -*-
"""
无边框窗口外框与行为控制模块:
- Win32 SetWindowPos 无闪烁置顶切换
- 多屏适配居中显示（优先定位到当前鼠标所在显示器）
- 四边与四角自由拖拽缩放
- 空白区与标题栏拖动移动 + 双击标题栏最大化/还原
"""

from __future__ import annotations

import sys
from typing import Callable, Optional

from modules.config import MIN_WINDOW_HEIGHT, MIN_WINDOW_WIDTH, RESIZE_MARGIN
from modules.qt_compat import (
    CURSOR_BDIAG,
    CURSOR_FDIAG,
    CURSOR_HOR,
    CURSOR_VER,
    EV_DBLCLICK,
    EV_MOUSE_MOVE,
    EV_MOUSE_PRESS,
    EV_MOUSE_RELEASE,
    MOUSE_LEFT,
    QApplication,
    QCheckBox,
    QComboBox,
    QCursor,
    QLineEdit,
    QPushButton,
    QRect,
    QSlider,
    QWidget,
    event_global_pos,
)


def set_win32_topmost(hwnd: int, on_top: bool) -> bool:
    """Windows 下使用 SetWindowPos 无闪烁切换置顶，避免重建句柄丢失拖放注册"""
    if sys.platform != "win32" or not hwnd:
        return False
    try:
        import ctypes
        from ctypes import wintypes

        user32 = ctypes.WinDLL("user32", use_last_error=True)
        user32.SetWindowPos.argtypes = [
            wintypes.HWND,
            wintypes.HWND,
            ctypes.c_int,
            ctypes.c_int,
            ctypes.c_int,
            ctypes.c_int,
            wintypes.UINT,
        ]
        user32.SetWindowPos.restype = wintypes.BOOL
        # HWND_TOPMOST=-1, HWND_NOTOPMOST=-2; SWP_NOSIZE|SWP_NOMOVE|SWP_NOACTIVATE=0x0013
        insert_after = wintypes.HWND(-1 if on_top else -2)
        return bool(user32.SetWindowPos(wintypes.HWND(hwnd), insert_after, 0, 0, 0, 0, 0x0013))
    except Exception:
        return False


def center_window_on_cursor_screen(
    window: QWidget,
    min_width: int = MIN_WINDOW_WIDTH,
    min_height: int = MIN_WINDOW_HEIGHT,
) -> None:
    """将窗口居中显示在当前鼠标所在显示器（失败时回退主显示器）"""
    screen = None
    try:
        if hasattr(QApplication, "screenAt"):
            screen = QApplication.screenAt(QCursor.pos())
    except Exception:
        screen = None

    if screen is None:
        screen = QApplication.primaryScreen()
    if screen is None:
        return

    avail = screen.availableGeometry()
    w = min(window.width(), max(min_width, avail.width() - 40))
    h = min(window.height(), max(min_height, avail.height() - 40))
    if w != window.width() or h != window.height():
        window.resize(w, h)
    x = avail.x() + (avail.width() - w) // 2
    y = avail.y() + (avail.height() - h) // 2
    window.move(x, y)


class WindowChromeController:
    """管理无边框窗口拖动、四边/四角缩放与标题栏双击最大化"""

    def __init__(
        self,
        window: QWidget,
        min_width: int = MIN_WINDOW_WIDTH,
        min_height: int = MIN_WINDOW_HEIGHT,
        resize_margin: int = RESIZE_MARGIN,
        interactive_check: Optional[Callable[[Optional[QWidget]], bool]] = None,
        on_toggle_maximize: Optional[Callable[[], None]] = None,
        on_size_committed: Optional[Callable[[int, int], None]] = None,
    ):
        self._window = window
        self._min_width = min_width
        self._min_height = min_height
        self._resize_margin = resize_margin
        self._header_bar: Optional[QWidget] = None
        self._interactive_check = interactive_check
        self._on_toggle_maximize = on_toggle_maximize
        self._on_size_committed = on_size_committed

        self._is_dragging = False
        self._drag_offset = None
        self._resize_edges = ""
        self._resize_start_global = None
        self._resize_start_geom: Optional[QRect] = None
        self._cursor_overridden = False

    def set_header_bar(self, header_bar: Optional[QWidget]) -> None:
        self._header_bar = header_bar

    def reset(self) -> None:
        self._is_dragging = False
        self._drag_offset = None
        self._resize_edges = ""
        self._resize_start_global = None
        self._resize_start_geom = None
        if self._cursor_overridden:
            self._window.unsetCursor()
            self._cursor_overridden = False

    def _is_interactive_widget(self, widget: Optional[QWidget]) -> bool:
        if self._interactive_check is not None:
            return self._interactive_check(widget)
        curr = widget
        while curr is not None and curr is not self._window:
            if isinstance(curr, (QPushButton, QLineEdit, QSlider, QCheckBox, QComboBox)):
                return True
            curr = curr.parentWidget()
        return False

    def detect_resize_edges(self, local_pos) -> str:
        if self._window.isMaximized():
            return ""
        x, y = local_pos.x(), local_pos.y()
        w, h = self._window.width(), self._window.height()
        m = self._resize_margin
        edges = ""
        if y <= m:
            edges += "T"
        elif y >= h - m:
            edges += "B"
        if x <= m:
            edges += "L"
        elif x >= w - m:
            edges += "R"
        return edges

    def apply_edge_cursor(self, edges: str) -> None:
        if edges in ("TL", "BR"):
            self._window.setCursor(CURSOR_FDIAG)
            self._cursor_overridden = True
        elif edges in ("TR", "BL"):
            self._window.setCursor(CURSOR_BDIAG)
            self._cursor_overridden = True
        elif edges in ("L", "R"):
            self._window.setCursor(CURSOR_HOR)
            self._cursor_overridden = True
        elif edges in ("T", "B"):
            self._window.setCursor(CURSOR_VER)
            self._cursor_overridden = True
        elif self._cursor_overridden:
            self._window.unsetCursor()
            self._cursor_overridden = False

    def handle_mouse_event(self, ev_type, obj, event) -> bool:
        if ev_type not in (EV_MOUSE_MOVE, EV_MOUSE_PRESS, EV_MOUSE_RELEASE, EV_DBLCLICK):
            return False

        # 排除独立弹窗 (QMenu / QFileDialog / QMessageBox)
        if not isinstance(obj, QWidget):
            return False
        if obj is not self._window and (obj.isWindow() or not self._window.isAncestorOf(obj)):
            return False

        gpos = event_global_pos(event)
        lpos = self._window.mapFromGlobal(gpos)

        if ev_type == EV_DBLCLICK and event.button() == MOUSE_LEFT:
            child = self._window.childAt(lpos)
            on_header = (
                self._header_bar is not None
                and (child is self._header_bar or self._header_bar.isAncestorOf(child))
            )
            if on_header and not self._is_interactive_widget(child):
                if self._on_toggle_maximize is not None:
                    self._on_toggle_maximize()
                return True
            return False

        if ev_type == EV_MOUSE_MOVE:
            if self._resize_edges and self._resize_start_geom is not None:
                dx = gpos.x() - self._resize_start_global.x()
                dy = gpos.y() - self._resize_start_global.y()
                geom = QRect(self._resize_start_geom)

                if "L" in self._resize_edges:
                    geom.setLeft(min(geom.right() - self._min_width + 1, geom.left() + dx))
                if "R" in self._resize_edges:
                    geom.setWidth(max(self._min_width, geom.width() + dx))
                if "T" in self._resize_edges:
                    geom.setTop(min(geom.bottom() - self._min_height + 1, geom.top() + dy))
                if "B" in self._resize_edges:
                    geom.setHeight(max(self._min_height, geom.height() + dy))

                self._window.setGeometry(geom)
                return True

            if self._is_dragging and self._drag_offset is not None:
                self._window.move(gpos - self._drag_offset)
                return True

            self.apply_edge_cursor(self.detect_resize_edges(lpos))
            return False

        if ev_type == EV_MOUSE_PRESS and event.button() == MOUSE_LEFT:
            edges = self.detect_resize_edges(lpos)
            if edges:
                self._resize_edges = edges
                self._resize_start_global = gpos
                self._resize_start_geom = QRect(self._window.geometry())
                return True

            if not self._window.isMaximized():
                child = self._window.childAt(lpos)
                if not self._is_interactive_widget(child):
                    self._is_dragging = True
                    self._drag_offset = gpos - self._window.frameGeometry().topLeft()
                    return True
            return False

        if ev_type == EV_MOUSE_RELEASE and event.button() == MOUSE_LEFT:
            if self._resize_edges:
                self._resize_edges = ""
                self._resize_start_global = None
                self._resize_start_geom = None
                if self._on_size_committed is not None:
                    self._on_size_committed(self._window.width(), self._window.height())
                return True
            if self._is_dragging:
                self._is_dragging = False
                self._drag_offset = None
                return True

        return False