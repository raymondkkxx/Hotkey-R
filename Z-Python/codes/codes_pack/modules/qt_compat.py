# -*- coding: utf-8 -*-
"""
Qt 自适应绑定与 Qt5 / Qt6 枚举兼容性封装
优先级: PySide6 -> PyQt6 -> PyQt5
"""

from modules.config import FONT_FAMILY_CJK, FONT_FAMILY_PRIMARY

try:
    from PySide6 import QtCore, QtGui, QtWidgets
    from PySide6.QtCore import (
        QAbstractNativeEventFilter,
        QEvent,
        QMimeData,
        QObject,
        QPoint,
        QRect,
        QRectF,
        QSize,
        Qt,
        QTimer,
        QUrl,
        Signal,
        Slot,
    )
    from PySide6.QtGui import (
        QAction,
        QBrush,
        QColor,
        QCursor,
        QFont,
        QIcon,
        QKeySequence,
        QPainter,
        QPen,
        QPixmap,
        QShortcut,
    )
    from PySide6.QtWidgets import (
        QAbstractItemView,
        QApplication,
        QCheckBox,
        QComboBox,
        QFileDialog,
        QFrame,
        QGraphicsDropShadowEffect,
        QHBoxLayout,
        QHeaderView,
        QLabel,
        QLineEdit,
        QMenu,
        QMessageBox,
        QPushButton,
        QSizePolicy,
        QSlider,
        QStyle,
        QTreeWidget,
        QTreeWidgetItem,
        QVBoxLayout,
        QWidget,
    )
    QT_BINDING = "PySide6"
except ImportError:
    try:
        from PyQt6 import QtCore, QtGui, QtWidgets
        from PyQt6.QtCore import (
            QAbstractNativeEventFilter,
            QEvent,
            QMimeData,
            QObject,
            QPoint,
            QRect,
            QRectF,
            QSize,
            Qt,
            QTimer,
            QUrl,
            pyqtSignal as Signal,
            pyqtSlot as Slot,
        )
        from PyQt6.QtGui import (
            QAction,
            QBrush,
            QColor,
            QCursor,
            QFont,
            QIcon,
            QKeySequence,
            QPainter,
            QPen,
            QPixmap,
            QShortcut,
        )
        from PyQt6.QtWidgets import (
            QAbstractItemView,
            QApplication,
            QCheckBox,
            QComboBox,
            QFileDialog,
            QFrame,
            QGraphicsDropShadowEffect,
            QHBoxLayout,
            QHeaderView,
            QLabel,
            QLineEdit,
            QMenu,
            QMessageBox,
            QPushButton,
            QSizePolicy,
            QSlider,
            QStyle,
            QTreeWidget,
            QTreeWidgetItem,
            QVBoxLayout,
            QWidget,
        )
        QT_BINDING = "PyQt6"
    except ImportError:
        from PyQt5 import QtCore, QtGui, QtWidgets
        from PyQt5.QtCore import (
            QAbstractNativeEventFilter,
            QEvent,
            QMimeData,
            QObject,
            QPoint,
            QRect,
            QRectF,
            QSize,
            Qt,
            QTimer,
            QUrl,
            pyqtSignal as Signal,
            pyqtSlot as Slot,
        )
        from PyQt5.QtGui import (
            QBrush,
            QColor,
            QCursor,
            QFont,
            QIcon,
            QKeySequence,
            QPainter,
            QPen,
            QPixmap,
        )
        from PyQt5.QtWidgets import (
            QAbstractItemView,
            QAction,
            QApplication,
            QCheckBox,
            QComboBox,
            QFileDialog,
            QFrame,
            QGraphicsDropShadowEffect,
            QHBoxLayout,
            QHeaderView,
            QLabel,
            QLineEdit,
            QMenu,
            QMessageBox,
            QPushButton,
            QShortcut,
            QSizePolicy,
            QSlider,
            QStyle,
            QTreeWidget,
            QTreeWidgetItem,
            QVBoxLayout,
            QWidget,
        )
        QT_BINDING = "PyQt5"

# -------------------- 枚举兼容常量 --------------------
if hasattr(Qt, "WindowType"):
    # Qt6 强类型枚举
    FLAG_WINDOW = Qt.WindowType.Window
    FLAG_FRAMELESS = Qt.WindowType.FramelessWindowHint
    FLAG_TOPMOST = Qt.WindowType.WindowStaysOnTopHint
    FLAG_MIN_BTN = Qt.WindowType.WindowMinimizeButtonHint

    WA_TRANSLUCENT = Qt.WidgetAttribute.WA_TranslucentBackground
    WA_STYLED_BG = Qt.WidgetAttribute.WA_StyledBackground
    WA_TRANSPARENT_FOR_MOUSE = Qt.WidgetAttribute.WA_TransparentForMouseEvents

    KEY_ESC = Qt.Key.Key_Escape
    KEY_RETURN = Qt.Key.Key_Return
    KEY_ENTER = Qt.Key.Key_Enter
    KEY_DELETE = Qt.Key.Key_Delete
    KEY_SPACE = Qt.Key.Key_Space
    KEY_F5 = Qt.Key.Key_F5

    ROLE_USER = Qt.ItemDataRole.UserRole

    ALIGN_LEFT = Qt.AlignmentFlag.AlignLeft
    ALIGN_RIGHT = Qt.AlignmentFlag.AlignRight
    ALIGN_CENTER = Qt.AlignmentFlag.AlignCenter
    ALIGN_VCENTER = Qt.AlignmentFlag.AlignVCenter

    ORIENT_HORIZONTAL = Qt.Orientation.Horizontal
    SCROLLBAR_OFF = Qt.ScrollBarPolicy.ScrollBarAlwaysOff
    SCROLLBAR_AS_NEEDED = Qt.ScrollBarPolicy.ScrollBarAsNeeded
    CONTEXT_CUSTOM = Qt.ContextMenuPolicy.CustomContextMenu

    ACTION_COPY = Qt.DropAction.CopyAction
    NO_DRAG_DROP = QAbstractItemView.DragDropMode.NoDragDrop
    SELECTION_EXTENDED = QAbstractItemView.SelectionMode.ExtendedSelection
    SCROLL_PER_PIXEL = QAbstractItemView.ScrollMode.ScrollPerPixel

    CURSOR_POINTER = Qt.CursorShape.PointingHandCursor
    CURSOR_SIZEALL = Qt.CursorShape.SizeAllCursor
    CURSOR_HOR = Qt.CursorShape.SizeHorCursor
    CURSOR_VER = Qt.CursorShape.SizeVerCursor
    CURSOR_FDIAG = Qt.CursorShape.SizeFDiagCursor
    CURSOR_BDIAG = Qt.CursorShape.SizeBDiagCursor
    CURSOR_ARROW = Qt.CursorShape.ArrowCursor

    MOUSE_LEFT = Qt.MouseButton.LeftButton
    MOUSE_RIGHT = Qt.MouseButton.RightButton

    PEN_NONE = Qt.PenStyle.NoPen
    PEN_DASH = Qt.PenStyle.DashLine
    COLOR_TRANSPARENT = Qt.GlobalColor.transparent
    RENDER_AA = QPainter.RenderHint.Antialiasing

    RESIZE_STRETCH = QHeaderView.ResizeMode.Stretch
    RESIZE_FIXED = QHeaderView.ResizeMode.Fixed
    RESIZE_INTERACTIVE = QHeaderView.ResizeMode.Interactive
    RESIZE_CONTENTS = QHeaderView.ResizeMode.ResizeToContents

    EV_MOUSE_MOVE = QEvent.Type.MouseMove
    EV_MOUSE_PRESS = QEvent.Type.MouseButtonPress
    EV_MOUSE_RELEASE = QEvent.Type.MouseButtonRelease
    EV_DBLCLICK = QEvent.Type.MouseButtonDblClick
    EV_KEY_PRESS = QEvent.Type.KeyPress
    EV_RESIZE = QEvent.Type.Resize
    EV_WIN_STATE = QEvent.Type.WindowStateChange
    EV_DRAG_ENTER = QEvent.Type.DragEnter
    EV_DRAG_MOVE = QEvent.Type.DragMove
    EV_DRAG_LEAVE = QEvent.Type.DragLeave
    EV_DROP = QEvent.Type.Drop

    SP_EXPANDING = QSizePolicy.Policy.Expanding
    SP_FIXED = QSizePolicy.Policy.Fixed
    SP_PREFERRED = QSizePolicy.Policy.Preferred
    SP_MINIMUM = QSizePolicy.Policy.Minimum

    FOCUS_NO = Qt.FocusPolicy.NoFocus
    FOCUS_STRONG = Qt.FocusPolicy.StrongFocus
    MSG_YES = QMessageBox.StandardButton.Yes
    MSG_NO = QMessageBox.StandardButton.No
else:
    # Qt5 旧版扁平枚举
    FLAG_WINDOW = Qt.Window
    FLAG_FRAMELESS = Qt.FramelessWindowHint
    FLAG_TOPMOST = Qt.WindowStaysOnTopHint
    FLAG_MIN_BTN = Qt.WindowMinimizeButtonHint

    WA_TRANSLUCENT = Qt.WA_TranslucentBackground
    WA_STYLED_BG = Qt.WA_StyledBackground
    WA_TRANSPARENT_FOR_MOUSE = Qt.WA_TransparentForMouseEvents

    KEY_ESC = Qt.Key_Escape
    KEY_RETURN = Qt.Key_Return
    KEY_ENTER = Qt.Key_Enter
    KEY_DELETE = Qt.Key_Delete
    KEY_SPACE = Qt.Key_Space
    KEY_F5 = Qt.Key_F5

    ROLE_USER = Qt.UserRole

    ALIGN_LEFT = Qt.AlignLeft
    ALIGN_RIGHT = Qt.AlignRight
    ALIGN_CENTER = Qt.AlignCenter
    ALIGN_VCENTER = Qt.AlignVCenter

    ORIENT_HORIZONTAL = Qt.Horizontal
    SCROLLBAR_OFF = Qt.ScrollBarAlwaysOff
    SCROLLBAR_AS_NEEDED = Qt.ScrollBarAsNeeded
    CONTEXT_CUSTOM = Qt.CustomContextMenu

    ACTION_COPY = Qt.CopyAction
    NO_DRAG_DROP = QAbstractItemView.NoDragDrop
    SELECTION_EXTENDED = QAbstractItemView.ExtendedSelection
    SCROLL_PER_PIXEL = QAbstractItemView.ScrollPerPixel

    CURSOR_POINTER = Qt.PointingHandCursor
    CURSOR_SIZEALL = Qt.SizeAllCursor
    CURSOR_HOR = Qt.SizeHorCursor
    CURSOR_VER = Qt.SizeVerCursor
    CURSOR_FDIAG = Qt.SizeFDiagCursor
    CURSOR_BDIAG = Qt.SizeBDiagCursor
    CURSOR_ARROW = Qt.ArrowCursor

    MOUSE_LEFT = Qt.LeftButton
    MOUSE_RIGHT = Qt.RightButton

    PEN_NONE = Qt.NoPen
    PEN_DASH = Qt.DashLine
    COLOR_TRANSPARENT = Qt.transparent
    RENDER_AA = QPainter.Antialiasing

    RESIZE_STRETCH = QHeaderView.Stretch
    RESIZE_FIXED = QHeaderView.Fixed
    RESIZE_INTERACTIVE = QHeaderView.Interactive
    RESIZE_CONTENTS = QHeaderView.ResizeToContents

    EV_MOUSE_MOVE = QEvent.MouseMove
    EV_MOUSE_PRESS = QEvent.MouseButtonPress
    EV_MOUSE_RELEASE = QEvent.MouseButtonRelease
    EV_DBLCLICK = QEvent.MouseButtonDblClick
    EV_KEY_PRESS = QEvent.KeyPress
    EV_RESIZE = QEvent.Resize
    EV_WIN_STATE = QEvent.WindowStateChange
    EV_DRAG_ENTER = QEvent.DragEnter
    EV_DRAG_MOVE = QEvent.DragMove
    EV_DRAG_LEAVE = QEvent.DragLeave
    EV_DROP = QEvent.Drop

    SP_EXPANDING = QSizePolicy.Expanding
    SP_FIXED = QSizePolicy.Fixed
    SP_PREFERRED = QSizePolicy.Preferred
    SP_MINIMUM = QSizePolicy.Minimum

    FOCUS_NO = Qt.NoFocus
    FOCUS_STRONG = Qt.StrongFocus
    MSG_YES = QMessageBox.Yes
    MSG_NO = QMessageBox.No


# -------------------- 跨版本辅助函数 --------------------
def make_ui_font(pt_size: float, bold: bool = False) -> QFont:
    """构建双字体 (Consolas 优先，中文回退 Microsoft YaHei UI)"""
    f = QFont()
    if hasattr(f, "setFamilies"):
        f.setFamilies([FONT_FAMILY_PRIMARY, FONT_FAMILY_CJK])
    else:
        f.setFamily(FONT_FAMILY_PRIMARY)
    f.setPointSizeF(pt_size)
    if bold:
        f.setBold(True)
    return f


def event_global_pos(event) -> QPoint:
    """兼容 Qt6 globalPosition() 与 Qt5 globalPos()"""
    if hasattr(event, "globalPosition"):
        return event.globalPosition().toPoint()
    return event.globalPos()


def exec_menu(menu: QMenu, global_pos: QPoint):
    """兼容 Qt6 menu.exec() 与 Qt5 menu.exec_()"""
    if hasattr(menu, "exec"):
        return menu.exec(global_pos)
    return menu.exec_(global_pos)


def run_qt_app(app: QApplication) -> int:
    """兼容 Qt6 app.exec() 与 Qt5 app.exec_()"""
    if hasattr(app, "exec"):
        return app.exec()
    return app.exec_()