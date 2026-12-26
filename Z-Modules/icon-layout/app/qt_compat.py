# -*- coding: utf-8 -*-
"""
Adaptive Qt import layer (PySide6 / PyQt6 / PyQt5) and shared UI helpers.
"""

try:
    from PySide6 import QtCore, QtGui, QtWidgets
    from PySide6.QtCore import Qt, QTimer, Signal, QSize, QRectF, QRect, QPointF
    from PySide6.QtWidgets import (
        QApplication, QWidget, QVBoxLayout, QHBoxLayout, QLabel,
        QPushButton, QListWidget, QListWidgetItem, QComboBox,
        QLineEdit, QAbstractItemView, QFrame, QSpinBox
    )
    from PySide6.QtGui import (
        QIcon, QFont, QColor, QPixmap, QPainter, QBrush, QPen
    )
    QT_FRAMEWORK = "PySide6"
except ImportError:
    try:
        from PyQt6 import QtCore, QtGui, QtWidgets
        from PyQt6.QtCore import Qt, QTimer, pyqtSignal as Signal, QSize, QRectF, QRect, QPointF
        from PyQt6.QtWidgets import (
            QApplication, QWidget, QVBoxLayout, QHBoxLayout, QLabel,
            QPushButton, QListWidget, QListWidgetItem, QComboBox,
            QLineEdit, QAbstractItemView, QFrame, QSpinBox
        )
        from PyQt6.QtGui import (
            QIcon, QFont, QColor, QPixmap, QPainter, QBrush, QPen
        )
        QT_FRAMEWORK = "PyQt6"
    except ImportError:
        from PyQt5 import QtCore, QtGui, QtWidgets
        from PyQt5.QtCore import Qt, QTimer, pyqtSignal as Signal, QSize, QRectF, QRect, QPointF
        from PyQt5.QtWidgets import (
            QApplication, QWidget, QVBoxLayout, QHBoxLayout, QLabel,
            QPushButton, QListWidget, QListWidgetItem, QComboBox,
            QLineEdit, QAbstractItemView, QFrame, QSpinBox
        )
        from PyQt5.QtGui import (
            QIcon, QFont, QColor, QPixmap, QPainter, QBrush, QPen
        )
        QT_FRAMEWORK = "PyQt5"

if hasattr(Qt, "WindowType"):
    KEY_ESC = Qt.Key.Key_Escape
    KEY_UP = Qt.Key.Key_Up
    KEY_DOWN = Qt.Key.Key_Down
    KEY_LEFT = Qt.Key.Key_Left
    KEY_RIGHT = Qt.Key.Key_Right
    KEY_Z = Qt.Key.Key_Z
    KEY_Y = Qt.Key.Key_Y
    KEY_S = Qt.Key.Key_S
    MOD_CTRL = Qt.KeyboardModifier.ControlModifier
    MOD_SHIFT = Qt.KeyboardModifier.ShiftModifier
    MOUSE_LEFT = Qt.MouseButton.LeftButton
    MOUSE_MID = Qt.MouseButton.MiddleButton
    SCROLL_PER_PIXEL = QAbstractItemView.ScrollMode.ScrollPerPixel
    ALIGN_CENTER = Qt.AlignmentFlag.AlignCenter
    PEN_DASH = Qt.PenStyle.DashLine
    PEN_DOT = Qt.PenStyle.DotLine
    NO_BRUSH = Qt.BrushStyle.NoBrush
    ANTIALIAS = QPainter.RenderHint.Antialiasing
    SMOOTH_PIXMAP = QPainter.RenderHint.SmoothPixmapTransform
    CURSOR_ARROW = Qt.CursorShape.ArrowCursor
    CURSOR_POINTER = Qt.CursorShape.PointingHandCursor
    CURSOR_SIZEALL = Qt.CursorShape.SizeAllCursor
    CURSOR_CLOSEDHAND = Qt.CursorShape.ClosedHandCursor
    CURSOR_FDIAG = Qt.CursorShape.SizeFDiagCursor
    ROLE_USER = Qt.ItemDataRole.UserRole
    SHAPE_HLINE = QFrame.Shape.HLine
    FOCUS_STRONG = Qt.FocusPolicy.StrongFocus
else:
    KEY_ESC = Qt.Key_Escape
    KEY_UP = Qt.Key_Up
    KEY_DOWN = Qt.Key_Down
    KEY_LEFT = Qt.Key_Left
    KEY_RIGHT = Qt.Key_Right
    KEY_Z = Qt.Key_Z
    KEY_Y = Qt.Key_Y
    KEY_S = Qt.Key_S
    MOD_CTRL = Qt.ControlModifier
    MOD_SHIFT = Qt.ShiftModifier
    MOUSE_LEFT = Qt.LeftButton
    MOUSE_MID = Qt.MiddleButton
    SCROLL_PER_PIXEL = QAbstractItemView.ScrollPerPixel
    ALIGN_CENTER = Qt.AlignCenter
    PEN_DASH = Qt.DashLine
    PEN_DOT = Qt.DotLine
    NO_BRUSH = Qt.NoBrush
    ANTIALIAS = QPainter.Antialiasing
    SMOOTH_PIXMAP = QPainter.SmoothPixmapTransform
    CURSOR_ARROW = Qt.ArrowCursor
    CURSOR_POINTER = Qt.PointingHandCursor
    CURSOR_SIZEALL = Qt.SizeAllCursor
    CURSOR_CLOSEDHAND = Qt.ClosedHandCursor
    CURSOR_FDIAG = Qt.SizeFDiagCursor
    ROLE_USER = Qt.UserRole
    SHAPE_HLINE = QFrame.HLine
    FOCUS_STRONG = Qt.StrongFocus


def make_ui_font(pt_size: float, bold: bool = False) -> QFont:
    f = QFont()
    f.setFamilies(["Consolas", "Microsoft YaHei UI"])
    f.setPointSizeF(pt_size)
    if bold:
        f.setBold(True)
    return f


def evt_pos(e) -> QPointF:
    if hasattr(e, "position"):
        return QPointF(e.position())
    return QPointF(e.pos())


def evt_mods(e):
    return e.modifiers()


def has_mod(mods, flag) -> bool:
    try:
        return bool(mods & flag)
    except TypeError:
        return bool(int(mods) & int(flag))