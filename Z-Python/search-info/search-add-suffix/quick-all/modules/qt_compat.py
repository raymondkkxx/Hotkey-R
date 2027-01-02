# -*- coding: utf-8 -*-
"""
Qt 跨版本适配层 (PySide6 -> PyQt6 -> PyQt5)
与 window_list_server.py 的导入优先级保持一致，并集中封装枚举常量。
"""

from __future__ import annotations

try:
    from PySide6 import QtCore, QtGui, QtWidgets
    from PySide6.QtCore import QEvent, QObject, QPoint, QRect, QRectF, QSize, Qt, QTimer, Signal
    from PySide6.QtGui import (
        QBrush,
        QColor,
        QCursor,
        QFont,
        QFontMetrics,
        QIcon,
        QImage,
        QPainter,
        QPen,
        QPixmap,
    )
    from PySide6.QtWidgets import (
        QAbstractItemView,
        QApplication,
        QButtonGroup,
        QCheckBox,
        QComboBox,
        QDialog,
        QDialogButtonBox,
        QFrame,
        QGraphicsDropShadowEffect,
        QGridLayout,
        QHBoxLayout,
        QLabel,
        QLineEdit,
        QListWidget,
        QListWidgetItem,
        QMainWindow,
        QMenu,
        QMessageBox,
        QPushButton,
        QRadioButton,
        QScrollArea,
        QSizePolicy,
        QSlider,
        QSplitter,
        QTextBrowser,
        QTextEdit,
        QVBoxLayout,
        QWidget,
    )

    QT_LIB = "PySide6"
except ImportError:
    try:
        from PyQt6 import QtCore, QtGui, QtWidgets
        from PyQt6.QtCore import (
            QEvent,
            QObject,
            QPoint,
            QRect,
            QRectF,
            QSize,
            Qt,
            QTimer,
            pyqtSignal as Signal,
        )
        from PyQt6.QtGui import (
            QBrush,
            QColor,
            QCursor,
            QFont,
            QFontMetrics,
            QIcon,
            QImage,
            QPainter,
            QPen,
            QPixmap,
        )
        from PyQt6.QtWidgets import (
            QAbstractItemView,
            QApplication,
            QButtonGroup,
            QCheckBox,
            QComboBox,
            QDialog,
            QDialogButtonBox,
            QFrame,
            QGraphicsDropShadowEffect,
            QGridLayout,
            QHBoxLayout,
            QLabel,
            QLineEdit,
            QListWidget,
            QListWidgetItem,
            QMainWindow,
            QMenu,
            QMessageBox,
            QPushButton,
            QRadioButton,
            QScrollArea,
            QSizePolicy,
            QSlider,
            QSplitter,
            QTextBrowser,
            QTextEdit,
            QVBoxLayout,
            QWidget,
        )

        QT_LIB = "PyQt6"
    except ImportError:
        from PyQt5 import QtCore, QtGui, QtWidgets
        from PyQt5.QtCore import (
            QEvent,
            QObject,
            QPoint,
            QRect,
            QRectF,
            QSize,
            Qt,
            QTimer,
            pyqtSignal as Signal,
        )
        from PyQt5.QtGui import (
            QBrush,
            QColor,
            QCursor,
            QFont,
            QFontMetrics,
            QIcon,
            QImage,
            QPainter,
            QPen,
            QPixmap,
        )
        from PyQt5.QtWidgets import (
            QAbstractItemView,
            QApplication,
            QButtonGroup,
            QCheckBox,
            QComboBox,
            QDialog,
            QDialogButtonBox,
            QFrame,
            QGraphicsDropShadowEffect,
            QGridLayout,
            QHBoxLayout,
            QLabel,
            QLineEdit,
            QListWidget,
            QListWidgetItem,
            QMainWindow,
            QMenu,
            QMessageBox,
            QPushButton,
            QRadioButton,
            QScrollArea,
            QSizePolicy,
            QSlider,
            QSplitter,
            QTextBrowser,
            QTextEdit,
            QVBoxLayout,
            QWidget,
        )

        QT_LIB = "PyQt5"

# --- 窗口标志与属性 ---
if hasattr(Qt, "WindowType"):
    FLAG_FRAMELESS_WIN = Qt.WindowType.FramelessWindowHint | Qt.WindowType.Window
    FLAG_FRAMELESS_DIALOG = Qt.WindowType.FramelessWindowHint | Qt.WindowType.Dialog
    FLAG_STAYS_ON_TOP = Qt.WindowType.WindowStaysOnTopHint
    WA_TRANSLUCENT = Qt.WidgetAttribute.WA_TranslucentBackground
    WA_STYLED_BG = Qt.WidgetAttribute.WA_StyledBackground
    ALIGN_CENTER = Qt.AlignmentFlag.AlignCenter
    ALIGN_LEFT = Qt.AlignmentFlag.AlignLeft
    ALIGN_RIGHT = Qt.AlignmentFlag.AlignRight
    ALIGN_VCENTER = Qt.AlignmentFlag.AlignVCenter
    ORIENT_HORIZONTAL = Qt.Orientation.Horizontal
    ORIENT_VERTICAL = Qt.Orientation.Vertical
    KEY_ESC = Qt.Key.Key_Escape
    KEY_RETURN = Qt.Key.Key_Return
    KEY_ENTER = Qt.Key.Key_Enter
    KEY_DELETE = Qt.Key.Key_Delete
    KEY_S = Qt.Key.Key_S
    MOD_CTRL = Qt.KeyboardModifier.ControlModifier
    CURSOR_POINTER = Qt.CursorShape.PointingHandCursor
    CURSOR_SIZEALL = Qt.CursorShape.SizeAllCursor
    CURSOR_HOR = Qt.CursorShape.SizeHorCursor
    CURSOR_VER = Qt.CursorShape.SizeVerCursor
    CURSOR_FDIAG = Qt.CursorShape.SizeFDiagCursor
    CURSOR_BDIAG = Qt.CursorShape.SizeBDiagCursor
    CURSOR_ARROW = Qt.CursorShape.ArrowCursor
    MOUSE_LEFT = Qt.MouseButton.LeftButton
    MOUSE_RIGHT = Qt.MouseButton.RightButton
    SCROLLBAR_ALWAYS_OFF = Qt.ScrollBarPolicy.ScrollBarAlwaysOff
    SCROLLBAR_AS_NEEDED = Qt.ScrollBarPolicy.ScrollBarAsNeeded
    ASPECT_KEEP = Qt.AspectRatioMode.KeepAspectRatio
    TRANSFORM_SMOOTH = Qt.TransformationMode.SmoothTransformation
    ROLE_USER = Qt.ItemDataRole.UserRole
    CONTEXT_CUSTOM = Qt.ContextMenuPolicy.CustomContextMenu
    PEN_NONE = Qt.PenStyle.NoPen
    COLOR_TRANSPARENT = Qt.GlobalColor.transparent
else:
    FLAG_FRAMELESS_WIN = Qt.FramelessWindowHint | Qt.Window
    FLAG_FRAMELESS_DIALOG = Qt.FramelessWindowHint | Qt.Dialog
    FLAG_STAYS_ON_TOP = Qt.WindowStaysOnTopHint
    WA_TRANSLUCENT = Qt.WA_TranslucentBackground
    WA_STYLED_BG = Qt.WA_StyledBackground
    ALIGN_CENTER = Qt.AlignCenter
    ALIGN_LEFT = Qt.AlignLeft
    ALIGN_RIGHT = Qt.AlignRight
    ALIGN_VCENTER = Qt.AlignVCenter
    ORIENT_HORIZONTAL = Qt.Horizontal
    ORIENT_VERTICAL = Qt.Vertical
    KEY_ESC = Qt.Key_Escape
    KEY_RETURN = Qt.Key_Return
    KEY_ENTER = Qt.Key_Enter
    KEY_DELETE = Qt.Key_Delete
    KEY_S = Qt.Key_S
    MOD_CTRL = Qt.ControlModifier
    CURSOR_POINTER = Qt.PointingHandCursor
    CURSOR_SIZEALL = Qt.SizeAllCursor
    CURSOR_HOR = Qt.SizeHorCursor
    CURSOR_VER = Qt.SizeVerCursor
    CURSOR_FDIAG = Qt.SizeFDiagCursor
    CURSOR_BDIAG = Qt.SizeBDiagCursor
    CURSOR_ARROW = Qt.ArrowCursor
    MOUSE_LEFT = Qt.LeftButton
    MOUSE_RIGHT = Qt.RightButton
    SCROLLBAR_ALWAYS_OFF = Qt.ScrollBarAlwaysOff
    SCROLLBAR_AS_NEEDED = Qt.ScrollBarAsNeeded
    ASPECT_KEEP = Qt.KeepAspectRatio
    TRANSFORM_SMOOTH = Qt.SmoothTransformation
    ROLE_USER = Qt.UserRole
    CONTEXT_CUSTOM = Qt.CustomContextMenu
    PEN_NONE = Qt.NoPen
    COLOR_TRANSPARENT = Qt.transparent

SCROLL_PER_PIXEL = (
    QAbstractItemView.ScrollMode.ScrollPerPixel
    if hasattr(QAbstractItemView, "ScrollMode")
    else QAbstractItemView.ScrollPerPixel
)
MSG_YES = (
    QMessageBox.StandardButton.Yes
    if hasattr(QMessageBox, "StandardButton")
    else QMessageBox.Yes
)
MSG_NO = (
    QMessageBox.StandardButton.No
    if hasattr(QMessageBox, "StandardButton")
    else QMessageBox.No
)
BTN_OK = (
    QDialogButtonBox.StandardButton.Ok
    if hasattr(QDialogButtonBox, "StandardButton")
    else QDialogButtonBox.Ok
)
BTN_CANCEL = (
    QDialogButtonBox.StandardButton.Cancel
    if hasattr(QDialogButtonBox, "StandardButton")
    else QDialogButtonBox.Cancel
)
RENDER_ANTIALIAS = (
    QPainter.RenderHint.Antialiasing
    if hasattr(QPainter, "RenderHint")
    else QPainter.Antialiasing
)

if hasattr(QEvent, "Type"):
    EV_MOUSE_MOVE = QEvent.Type.MouseMove
    EV_MOUSE_PRESS = QEvent.Type.MouseButtonPress
    EV_MOUSE_RELEASE = QEvent.Type.MouseButtonRelease
    EV_WHEEL = QEvent.Type.Wheel
    EV_KEY_PRESS = QEvent.Type.KeyPress
else:
    EV_MOUSE_MOVE = QEvent.MouseMove
    EV_MOUSE_PRESS = QEvent.MouseButtonPress
    EV_MOUSE_RELEASE = QEvent.MouseButtonRelease
    EV_WHEEL = QEvent.Wheel
    EV_KEY_PRESS = QEvent.KeyPress

if hasattr(QSizePolicy, "Policy"):
    SP_EXPANDING = QSizePolicy.Policy.Expanding
    SP_PREFERRED = QSizePolicy.Policy.Preferred
    SP_MINIMUM = QSizePolicy.Policy.Minimum
    SP_FIXED = QSizePolicy.Policy.Fixed
else:
    SP_EXPANDING = QSizePolicy.Expanding
    SP_PREFERRED = QSizePolicy.Preferred
    SP_MINIMUM = QSizePolicy.Minimum
    SP_FIXED = QSizePolicy.Fixed


def make_ui_font(pt_size: float, bold: bool = False) -> QFont:
    """统一双字体构造器：英文/数字走 Consolas，中文回退 Microsoft YaHei UI。"""
    font = QFont()
    if hasattr(font, "setFamilies"):
        font.setFamilies(["Consolas", "Microsoft YaHei UI"])
    else:
        font.setFamily("Consolas")
    font.setPointSizeF(float(pt_size))
    font.setBold(bool(bold))
    return font


def exec_obj(obj) -> int:
    """兼容 PyQt5 的 exec_() 与 Qt6 的 exec()。"""
    return obj.exec() if hasattr(obj, "exec") else obj.exec_()


def global_pos_from_event(event) -> QPoint:
    """跨版本提取鼠标事件全局坐标。"""
    if hasattr(event, "globalPosition"):
        return event.globalPosition().toPoint()
    return event.globalPos()


def clear_layout(layout) -> None:
    """安全清空 Qt 布局中的所有子控件与子布局。"""
    if layout is None:
        return
    while layout.count():
        item = layout.takeAt(0)
        widget = item.widget()
        child_layout = item.layout()
        if widget is not None:
            widget.deleteLater()
        elif child_layout is not None:
            clear_layout(child_layout)