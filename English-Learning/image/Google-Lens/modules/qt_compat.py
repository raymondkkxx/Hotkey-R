# -*- coding: utf-8 -*-
"""
Qt GUI dynamic detection (PySide6 -> PyQt6 -> PyQt5), cross-version enum aliases,
unified typography/palette constants, and thread-safe main-thread event bridge.
"""

from __future__ import annotations

import sys
import threading

try:
    from PySide6 import QtCore, QtGui, QtWidgets
    from PySide6.QtCore import Qt, QTimer, Signal, QPoint, QRectF
    from PySide6.QtWidgets import (
        QApplication, QWidget, QVBoxLayout, QHBoxLayout,
        QLabel, QPushButton, QGraphicsDropShadowEffect,
        QSystemTrayIcon, QMenu, QFileDialog, QSlider, QFrame,
        QSpinBox, QAbstractSpinBox, QLineEdit,
    )
    from PySide6.QtGui import (
        QIcon, QFont, QFontMetrics, QCursor, QColor, QKeySequence, QShortcut,
        QPixmap, QImage, QPainter, QBrush, QPen,
    )
    QT_FRAMEWORK = "PySide6"
except ImportError:
    try:
        from PyQt6 import QtCore, QtGui, QtWidgets
        from PyQt6.QtCore import Qt, QTimer, pyqtSignal as Signal, QPoint, QRectF
        from PyQt6.QtWidgets import (
            QApplication, QWidget, QVBoxLayout, QHBoxLayout,
            QLabel, QPushButton, QGraphicsDropShadowEffect,
            QSystemTrayIcon, QMenu, QFileDialog, QSlider, QFrame,
            QSpinBox, QAbstractSpinBox, QLineEdit,
        )
        from PyQt6.QtGui import (
            QIcon, QFont, QFontMetrics, QCursor, QColor, QKeySequence, QShortcut,
            QPixmap, QImage, QPainter, QBrush, QPen,
        )
        QT_FRAMEWORK = "PyQt6"
    except ImportError:
        try:
            from PyQt5 import QtCore, QtGui, QtWidgets
            from PyQt5.QtCore import Qt, QTimer, pyqtSignal as Signal, QPoint, QRectF
            from PyQt5.QtWidgets import (
                QApplication, QWidget, QVBoxLayout, QHBoxLayout,
                QLabel, QPushButton, QGraphicsDropShadowEffect,
                QSystemTrayIcon, QMenu, QFileDialog, QSlider, QFrame,
                QSpinBox, QAbstractSpinBox, QLineEdit,
            )
            from PyQt5.QtGui import (
                QIcon, QFont, QFontMetrics, QCursor, QColor, QKeySequence, QShortcut,
                QPixmap, QImage, QPainter, QBrush, QPen,
            )
            QT_FRAMEWORK = "PyQt5"
        except ImportError:
            print("[Fatal] Please install PySide6, PyQt6, or PyQt5 to enable Modern UI.")
            sys.exit(1)

# Cross-version Qt Enum Compatibility
if hasattr(Qt, "WindowType"):
    FLAG_FRAMELESS_TOOL = (
        Qt.WindowType.FramelessWindowHint
        | Qt.WindowType.WindowStaysOnTopHint
        | Qt.WindowType.Tool
    )
    WA_TRANSLUCENT = Qt.WidgetAttribute.WA_TranslucentBackground
    WA_SHOW_NO_ACTIVATE = Qt.WidgetAttribute.WA_ShowWithoutActivating
    CURSOR_POINTER = Qt.CursorShape.PointingHandCursor
    CURSOR_SIZEALL = Qt.CursorShape.SizeAllCursor
    MOUSE_LEFT = Qt.MouseButton.LeftButton
    ORIENT_HORIZONTAL = Qt.Orientation.Horizontal
    TRAY_TRIGGER = QSystemTrayIcon.ActivationReason.Trigger
    PEN_NONE = Qt.PenStyle.NoPen
    COLOR_TRANSPARENT = Qt.GlobalColor.transparent
    RENDER_AA = QPainter.RenderHint.Antialiasing
    RENDER_TEXT_AA = QPainter.RenderHint.TextAntialiasing
    RENDER_SMOOTH = QPainter.RenderHint.SmoothPixmapTransform
    ALIGN_CENTER = Qt.AlignmentFlag.AlignCenter
    ELIDE_MIDDLE = Qt.TextElideMode.ElideMiddle
    ELIDE_RIGHT = Qt.TextElideMode.ElideRight
    IMG_FORMAT_RGB888 = QImage.Format.Format_RGB888
    IMG_FORMAT_ARGB32 = QImage.Format.Format_ARGB32
    IMG_FORMAT_GRAYSCALE8 = QImage.Format.Format_Grayscale8
    COMP_SOURCE_OVER = QPainter.CompositionMode.CompositionMode_SourceOver
    COMP_DEST_IN = QPainter.CompositionMode.CompositionMode_DestinationIn
    EV_MOUSE_MOVE = QtCore.QEvent.Type.MouseMove
    EV_MOUSE_PRESS = QtCore.QEvent.Type.MouseButtonPress
    EV_MOUSE_RELEASE = QtCore.QEvent.Type.MouseButtonRelease
    KEY_1 = Qt.Key.Key_1
    KEY_2 = Qt.Key.Key_2
    KEY_3 = Qt.Key.Key_3
    KEY_4 = Qt.Key.Key_4
    KEY_5 = Qt.Key.Key_5
    KEY_ESC = Qt.Key.Key_Escape
else:
    FLAG_FRAMELESS_TOOL = Qt.FramelessWindowHint | Qt.WindowStaysOnTopHint | Qt.Tool
    WA_TRANSLUCENT = Qt.WA_TranslucentBackground
    WA_SHOW_NO_ACTIVATE = Qt.WA_ShowWithoutActivating
    CURSOR_POINTER = Qt.PointingHandCursor
    CURSOR_SIZEALL = Qt.SizeAllCursor
    MOUSE_LEFT = Qt.LeftButton
    ORIENT_HORIZONTAL = Qt.Horizontal
    TRAY_TRIGGER = QSystemTrayIcon.Trigger
    PEN_NONE = Qt.NoPen
    COLOR_TRANSPARENT = Qt.transparent
    RENDER_AA = QPainter.Antialiasing
    RENDER_TEXT_AA = QPainter.TextAntialiasing
    RENDER_SMOOTH = QPainter.SmoothPixmapTransform
    ALIGN_CENTER = Qt.AlignCenter
    ELIDE_MIDDLE = Qt.ElideMiddle
    ELIDE_RIGHT = Qt.ElideRight
    IMG_FORMAT_RGB888 = QImage.Format_RGB888
    IMG_FORMAT_ARGB32 = QImage.Format_ARGB32
    IMG_FORMAT_GRAYSCALE8 = QImage.Format_Grayscale8
    COMP_SOURCE_OVER = QPainter.CompositionMode_SourceOver
    COMP_DEST_IN = QPainter.CompositionMode_DestinationIn
    EV_MOUSE_MOVE = QtCore.QEvent.MouseMove
    EV_MOUSE_PRESS = QtCore.QEvent.MouseButtonPress
    EV_MOUSE_RELEASE = QtCore.QEvent.MouseButtonRelease
    KEY_1 = Qt.Key_1
    KEY_2 = Qt.Key_2
    KEY_3 = Qt.Key_3
    KEY_4 = Qt.Key_4
    KEY_5 = Qt.Key_5
    KEY_ESC = Qt.Key_Escape

# Unified Typography & Accent Palette
FONT_STYLE_BASE = 'font-family: "Consolas", "Microsoft YaHei UI", monospace;'

PALETTE_BLACK = "#18181B"
PALETTE_BLACK_SUB = "#52525B"
PALETTE_ROSE = "#E11D48"
PALETTE_ROSE_LIGHT = "#FB7185"
PALETTE_ROSE_DEEP = "#BE123C"
PALETTE_ORANGE = "#C2410C"
PALETTE_ORANGE_LIGHT = "#FB923C"
PALETTE_ORANGE_DEEP = "#9A3412"


def make_ui_font(pt_size: float, bold: bool = False) -> QFont:
    f = QFont()
    f.setFamilies(["Consolas", "Microsoft YaHei UI"])
    f.setPointSizeF(pt_size)
    if bold:
        f.setBold(True)
    return f


class AppBridge(QtCore.QObject):
    """Cross-thread Qt signal hub used by HTTP worker threads and Win32 workers."""
    show_toast_signal = Signal(str, int, str)
    show_center_toast_signal = Signal(str, int, str)
    hide_toast_signal = Signal()
    show_menu_signal = Signal(dict)
    show_pause_mgr_signal = Signal(dict)
    pause_dir_changed_signal = Signal()
    start_capture_signal = Signal()
    set_clipboard_signal = Signal(str)
    run_on_main_signal = Signal(object)


g_bridge = AppBridge()


def run_on_main_sync(fn, timeout: float = 5.0):
    """Execute a callable synchronously on the Qt main thread from any worker thread."""
    done = threading.Event()
    box = {"result": None, "error": None}

    def _wrapped():
        try:
            box["result"] = fn()
        except Exception as exc:
            box["error"] = exc
        finally:
            done.set()

    g_bridge.run_on_main_signal.emit(_wrapped)
    if not done.wait(timeout):
        raise TimeoutError("Main thread execution timed out")
    if box["error"] is not None:
        raise box["error"]
    return box["result"]