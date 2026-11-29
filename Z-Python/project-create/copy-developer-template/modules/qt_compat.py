# -*- coding: utf-8 -*-
"""
Adaptive Qt Compatibility Layer (PySide6 / PyQt6 / PyQt5) & Font Helpers.
Aligned with Hotkey-R (window_list_server.py).
"""

try:
    from PySide6 import QtCore, QtGui, QtWidgets
    from PySide6.QtCore import Qt, QTimer, Signal, QSize, QRect, QRectF, QEvent
    from PySide6.QtNetwork import QLocalServer, QLocalSocket
    from PySide6.QtWidgets import (
        QApplication,
        QWidget,
        QVBoxLayout,
        QHBoxLayout,
        QGridLayout,
        QLabel,
        QPushButton,
        QScrollArea,
        QGraphicsDropShadowEffect,
        QMenu,
        QComboBox,
        QLineEdit,
        QSlider,
        QFrame,
        QSizePolicy,
    )
    from PySide6.QtGui import QFont, QFontMetrics, QCursor, QColor, QIcon, QPixmap, QPainter, QBrush
except ImportError:
    try:
        from PyQt6 import QtCore, QtGui, QtWidgets
        from PyQt6.QtCore import Qt, QTimer, pyqtSignal as Signal, QSize, QRect, QRectF, QEvent
        from PyQt6.QtNetwork import QLocalServer, QLocalSocket
        from PyQt6.QtWidgets import (
            QApplication,
            QWidget,
            QVBoxLayout,
            QHBoxLayout,
            QGridLayout,
            QLabel,
            QPushButton,
            QScrollArea,
            QGraphicsDropShadowEffect,
            QMenu,
            QComboBox,
            QLineEdit,
            QSlider,
            QFrame,
            QSizePolicy,
        )
        from PyQt6.QtGui import QFont, QFontMetrics, QCursor, QColor, QIcon, QPixmap, QPainter, QBrush
    except ImportError:
        from PyQt5 import QtCore, QtGui, QtWidgets
        from PyQt5.QtCore import Qt, QTimer, pyqtSignal as Signal, QSize, QRect, QRectF, QEvent
        from PyQt5.QtNetwork import QLocalServer, QLocalSocket
        from PyQt5.QtWidgets import (
            QApplication,
            QWidget,
            QVBoxLayout,
            QHBoxLayout,
            QGridLayout,
            QLabel,
            QPushButton,
            QScrollArea,
            QGraphicsDropShadowEffect,
            QMenu,
            QComboBox,
            QLineEdit,
            QSlider,
            QFrame,
            QSizePolicy,
        )
        from PyQt5.QtGui import QFont, QFontMetrics, QCursor, QColor, QIcon, QPixmap, QPainter, QBrush

if hasattr(Qt, "WindowType"):
    FLAG_PANEL_BASE = Qt.WindowType.FramelessWindowHint | Qt.WindowType.WindowStaysOnTopHint
    WA_TRANSLUCENT = Qt.WidgetAttribute.WA_TranslucentBackground
    WA_STYLED_BG = Qt.WidgetAttribute.WA_StyledBackground
    FOCUS_STRONG = Qt.FocusPolicy.StrongFocus
    FOCUS_NO = Qt.FocusPolicy.NoFocus
    CONTEXT_CUSTOM = Qt.ContextMenuPolicy.CustomContextMenu
    SCROLL_OFF = Qt.ScrollBarPolicy.ScrollBarAlwaysOff
    SCROLL_AS_NEEDED = Qt.ScrollBarPolicy.ScrollBarAsNeeded
    CURSOR_POINTER = Qt.CursorShape.PointingHandCursor
    CURSOR_SIZEALL = Qt.CursorShape.SizeAllCursor
    CURSOR_HOR = Qt.CursorShape.SizeHorCursor
    CURSOR_VER = Qt.CursorShape.SizeVerCursor
    CURSOR_FDIAG = Qt.CursorShape.SizeFDiagCursor
    CURSOR_BDIAG = Qt.CursorShape.SizeBDiagCursor
    MOUSE_LEFT = Qt.MouseButton.LeftButton
    MOUSE_RIGHT = Qt.MouseButton.RightButton
    ORIENT_HORIZONTAL = Qt.Orientation.Horizontal
    ALIGN_CENTER = Qt.AlignmentFlag.AlignCenter
    ALIGN_LEFT = Qt.AlignmentFlag.AlignLeft
    ALIGN_VCENTER = Qt.AlignmentFlag.AlignVCenter
    ELIDE_RIGHT = Qt.TextElideMode.ElideRight
    PEN_NO = Qt.PenStyle.NoPen
    COLOR_TRANSPARENT = Qt.GlobalColor.transparent
    ANTIALIASING = QPainter.RenderHint.Antialiasing

    KEY_ESC = Qt.Key.Key_Escape
    KEY_RETURN = Qt.Key.Key_Return
    KEY_ENTER = Qt.Key.Key_Enter
    KEY_SPACE = Qt.Key.Key_Space
    KEY_UP = Qt.Key.Key_Up
    KEY_DOWN = Qt.Key.Key_Down
    KEY_LEFT = Qt.Key.Key_Left
    KEY_RIGHT = Qt.Key.Key_Right
    KEY_HOME = Qt.Key.Key_Home
    KEY_END = Qt.Key.Key_End
    KEY_TAB = Qt.Key.Key_Tab
    KEY_F = Qt.Key.Key_F
    KEY_SLASH = Qt.Key.Key_Slash
    KEY_R = Qt.Key.Key_R
    MOD_CTRL = Qt.KeyboardModifier.ControlModifier
    EV_MOVE = QEvent.Type.MouseMove
    EV_PRESS = QEvent.Type.MouseButtonPress
    EV_RELEASE = QEvent.Type.MouseButtonRelease
    EV_KEY = QEvent.Type.KeyPress
    EV_TOOLTIP = QEvent.Type.ToolTip
else:
    FLAG_PANEL_BASE = Qt.FramelessWindowHint | Qt.WindowStaysOnTopHint
    WA_TRANSLUCENT = Qt.WA_TranslucentBackground
    WA_STYLED_BG = Qt.WA_StyledBackground
    FOCUS_STRONG = Qt.StrongFocus
    FOCUS_NO = Qt.NoFocus
    CONTEXT_CUSTOM = Qt.CustomContextMenu
    SCROLL_OFF = Qt.ScrollBarAlwaysOff
    SCROLL_AS_NEEDED = Qt.ScrollBarAsNeeded
    CURSOR_POINTER = Qt.PointingHandCursor
    CURSOR_SIZEALL = Qt.SizeAllCursor
    CURSOR_HOR = Qt.SizeHorCursor
    CURSOR_VER = Qt.SizeVerCursor
    CURSOR_FDIAG = Qt.SizeFDiagCursor
    CURSOR_BDIAG = Qt.SizeBDiagCursor
    MOUSE_LEFT = Qt.LeftButton
    MOUSE_RIGHT = Qt.RightButton
    ORIENT_HORIZONTAL = Qt.Horizontal
    ALIGN_CENTER = Qt.AlignCenter
    ALIGN_LEFT = Qt.AlignLeft
    ALIGN_VCENTER = Qt.AlignVCenter
    ELIDE_RIGHT = Qt.ElideRight
    PEN_NO = Qt.NoPen
    COLOR_TRANSPARENT = Qt.transparent
    ANTIALIASING = QPainter.Antialiasing

    KEY_ESC = Qt.Key_Escape
    KEY_RETURN = Qt.Key_Return
    KEY_ENTER = Qt.Key_Enter
    KEY_SPACE = Qt.Key_Space
    KEY_UP = Qt.Key_Up
    KEY_DOWN = Qt.Key_Down
    KEY_LEFT = Qt.Key_Left
    KEY_RIGHT = Qt.Key_Right
    KEY_HOME = Qt.Key_Home
    KEY_END = Qt.Key_End
    KEY_TAB = Qt.Key_Tab
    KEY_F = Qt.Key_F
    KEY_SLASH = Qt.Key_Slash
    KEY_R = Qt.Key_R
    MOD_CTRL = Qt.ControlModifier
    EV_MOVE = QEvent.MouseMove
    EV_PRESS = QEvent.MouseButtonPress
    EV_RELEASE = QEvent.MouseButtonRelease
    EV_KEY = QEvent.KeyPress
    EV_TOOLTIP = QEvent.ToolTip

FONT_STYLE_BASE = 'font-family: "Consolas", "Microsoft YaHei UI", monospace;'


def make_ui_font(pt_size: float, bold: bool = False) -> QFont:
    f = QFont()
    f.setFamilies(["Consolas", "Microsoft YaHei UI"])
    f.setPointSizeF(pt_size)
    if bold:
        f.setBold(True)
    return f
