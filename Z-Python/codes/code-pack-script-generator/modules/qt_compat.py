# -*- coding: utf-8 -*-
"""Qt 自适应导入层 (PySide6 / PyQt6 / PyQt5) 与枚举/事件兼容常量。"""

try:
    from PySide6 import QtCore, QtGui, QtWidgets
    from PySide6.QtCore import Qt, QTimer, Signal, QSize, QRectF, QRect, QFileInfo
    from PySide6.QtWidgets import (
        QApplication, QWidget, QVBoxLayout, QHBoxLayout, QGridLayout, QLabel,
        QPushButton, QListWidget, QListWidgetItem, QGraphicsDropShadowEffect,
        QMenu, QLineEdit, QPlainTextEdit, QAbstractItemView, QSlider, QFrame,
        QCheckBox, QDialog, QStackedWidget, QMessageBox, QTreeWidget,
        QTreeWidgetItem, QHeaderView, QFileIconProvider
    )
    from PySide6.QtGui import QFont, QColor, QPainter, QBrush, QPen
except ImportError:
    try:
        from PyQt6 import QtCore, QtGui, QtWidgets
        from PyQt6.QtCore import Qt, QTimer, pyqtSignal as Signal, QSize, QRectF, QRect, QFileInfo
        from PyQt6.QtWidgets import (
            QApplication, QWidget, QVBoxLayout, QHBoxLayout, QGridLayout, QLabel,
            QPushButton, QListWidget, QListWidgetItem, QGraphicsDropShadowEffect,
            QMenu, QLineEdit, QPlainTextEdit, QAbstractItemView, QSlider, QFrame,
            QCheckBox, QDialog, QStackedWidget, QMessageBox, QTreeWidget,
            QTreeWidgetItem, QHeaderView, QFileIconProvider
        )
        from PyQt6.QtGui import QFont, QColor, QPainter, QBrush, QPen
    except ImportError:
        from PyQt5 import QtCore, QtGui, QtWidgets
        from PyQt5.QtCore import Qt, QTimer, pyqtSignal as Signal, QSize, QRectF, QRect, QFileInfo
        from PyQt5.QtWidgets import (
            QApplication, QWidget, QVBoxLayout, QHBoxLayout, QGridLayout, QLabel,
            QPushButton, QListWidget, QListWidgetItem, QGraphicsDropShadowEffect,
            QMenu, QLineEdit, QPlainTextEdit, QAbstractItemView, QSlider, QFrame,
            QCheckBox, QDialog, QStackedWidget, QMessageBox, QTreeWidget,
            QTreeWidgetItem, QHeaderView, QFileIconProvider
        )
        from PyQt5.QtGui import QFont, QColor, QPainter, QBrush, QPen

if hasattr(Qt, "WindowType"):
    FLAG_CARD_WINDOW = Qt.WindowType.FramelessWindowHint | Qt.WindowType.Window
    FLAG_DIALOG = Qt.WindowType.FramelessWindowHint | Qt.WindowType.Dialog
    WA_TRANSLUCENT = Qt.WidgetAttribute.WA_TranslucentBackground
    WA_STYLED_BG = Qt.WidgetAttribute.WA_StyledBackground
    ALIGN_CENTER = Qt.AlignmentFlag.AlignCenter
    ALIGN_RIGHT = Qt.AlignmentFlag.AlignRight | Qt.AlignmentFlag.AlignVCenter
    ORIENT_HORIZONTAL = Qt.Orientation.Horizontal
    SCROLL_PER_PIXEL = QAbstractItemView.ScrollMode.ScrollPerPixel
    SCROLLBAR_OFF = Qt.ScrollBarPolicy.ScrollBarAlwaysOff
    CONTEXT_CUSTOM = Qt.ContextMenuPolicy.CustomContextMenu
    SELECT_EXTENDED = QAbstractItemView.SelectionMode.ExtendedSelection
    CURSOR_POINTER = Qt.CursorShape.PointingHandCursor
    CURSOR_SIZEALL = Qt.CursorShape.SizeAllCursor
    CURSOR_HOR = Qt.CursorShape.SizeHorCursor
    CURSOR_VER = Qt.CursorShape.SizeVerCursor
    CURSOR_FDIAG = Qt.CursorShape.SizeFDiagCursor
    CURSOR_BDIAG = Qt.CursorShape.SizeBDiagCursor
    MOUSE_LEFT = Qt.MouseButton.LeftButton
    KEY_ESC = Qt.Key.Key_Escape
    KEY_DELETE = Qt.Key.Key_Delete
    KEY_V = Qt.Key.Key_V
    KEY_UP = Qt.Key.Key_Up
    KEY_DOWN = Qt.Key.Key_Down
    MOD_CTRL = Qt.KeyboardModifier.ControlModifier
    MOD_ALT = Qt.KeyboardModifier.AltModifier
    PEN_NONE = Qt.PenStyle.NoPen
    RENDER_AA = QPainter.RenderHint.Antialiasing
    CHECK_UNCHECKED = Qt.CheckState.Unchecked
    CHECK_PARTIAL = Qt.CheckState.PartiallyChecked
    CHECK_CHECKED = Qt.CheckState.Checked
    ITEM_FLAG_ENABLED = Qt.ItemFlag.ItemIsEnabled
    ITEM_FLAG_SELECTABLE = Qt.ItemFlag.ItemIsSelectable
    ITEM_FLAG_CHECKABLE = Qt.ItemFlag.ItemIsUserCheckable
    ROLE_USER = Qt.ItemDataRole.UserRole
    HEADER_STRETCH = QHeaderView.ResizeMode.Stretch
    HEADER_RESIZE_CONTENTS = QHeaderView.ResizeMode.ResizeToContents
else:
    FLAG_CARD_WINDOW = Qt.FramelessWindowHint | Qt.Window
    FLAG_DIALOG = Qt.FramelessWindowHint | Qt.Dialog
    WA_TRANSLUCENT = Qt.WA_TranslucentBackground
    WA_STYLED_BG = Qt.WA_StyledBackground
    ALIGN_CENTER = Qt.AlignCenter
    ALIGN_RIGHT = Qt.AlignRight | Qt.AlignVCenter
    ORIENT_HORIZONTAL = Qt.Horizontal
    SCROLL_PER_PIXEL = QAbstractItemView.ScrollPerPixel
    SCROLLBAR_OFF = Qt.ScrollBarAlwaysOff
    CONTEXT_CUSTOM = Qt.CustomContextMenu
    SELECT_EXTENDED = QAbstractItemView.ExtendedSelection
    CURSOR_POINTER = Qt.PointingHandCursor
    CURSOR_SIZEALL = Qt.SizeAllCursor
    CURSOR_HOR = Qt.SizeHorCursor
    CURSOR_VER = Qt.SizeVerCursor
    CURSOR_FDIAG = Qt.SizeFDiagCursor
    CURSOR_BDIAG = Qt.SizeBDiagCursor
    MOUSE_LEFT = Qt.LeftButton
    KEY_ESC = Qt.Key_Escape
    KEY_DELETE = Qt.Key_Delete
    KEY_V = Qt.Key_V
    KEY_UP = Qt.Key_Up
    KEY_DOWN = Qt.Key_Down
    MOD_CTRL = Qt.ControlModifier
    MOD_ALT = Qt.AltModifier
    PEN_NONE = Qt.NoPen
    RENDER_AA = QPainter.Antialiasing
    CHECK_UNCHECKED = Qt.Unchecked
    CHECK_PARTIAL = Qt.PartiallyChecked
    CHECK_CHECKED = Qt.Checked
    ITEM_FLAG_ENABLED = Qt.ItemIsEnabled
    ITEM_FLAG_SELECTABLE = Qt.ItemIsSelectable
    ITEM_FLAG_CHECKABLE = Qt.ItemIsUserCheckable
    ROLE_USER = Qt.UserRole
    HEADER_STRETCH = QHeaderView.Stretch
    HEADER_RESIZE_CONTENTS = QHeaderView.ResizeToContents

if hasattr(QtCore.QEvent, "Type"):
    EVENT_MOUSE_MOVE = QtCore.QEvent.Type.MouseMove
    EVENT_MOUSE_PRESS = QtCore.QEvent.Type.MouseButtonPress
    EVENT_MOUSE_RELEASE = QtCore.QEvent.Type.MouseButtonRelease
else:
    EVENT_MOUSE_MOVE = QtCore.QEvent.MouseMove
    EVENT_MOUSE_PRESS = QtCore.QEvent.MouseButtonPress
    EVENT_MOUSE_RELEASE = QtCore.QEvent.MouseButtonRelease

if hasattr(QPlainTextEdit, "LineWrapMode"):
    LINE_WRAP_NONE = QPlainTextEdit.LineWrapMode.NoWrap
else:
    LINE_WRAP_NONE = QPlainTextEdit.NoWrap