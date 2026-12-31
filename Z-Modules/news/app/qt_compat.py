# -*- coding: utf-8 -*-
"""
Adaptive Qt import layer (PySide6 / PyQt6 / PyQt5), font helper,
icon pixmap cache and window topmost helper.
"""

from pathlib import Path

from .constants import (
    PALETTE_BLACK,
    PALETTE_ORANGE,
    PALETTE_ROSE,
    PROJECT_DIR,
    SCRIPT_DIR,
    bring_window_topmost_hwnd,
)

try:
    from PySide6 import QtCore, QtGui, QtWidgets
    from PySide6.QtCore import Qt, QTimer, Signal, QSize, QRect
    from PySide6.QtWidgets import (
        QApplication, QWidget, QVBoxLayout, QHBoxLayout, QGridLayout,
        QLabel, QPushButton, QListWidget, QListWidgetItem,
        QGraphicsDropShadowEffect, QMenu, QComboBox, QLineEdit,
        QAbstractItemView, QSystemTrayIcon, QSlider, QFrame,
        QCheckBox, QAbstractSlider, QAbstractButton, QAbstractSpinBox,
        QSizePolicy,
    )
    from PySide6.QtGui import (
        QIcon, QFont, QColor, QPixmap, QPainter, QBrush, QFontMetrics,
    )
    QT_FRAMEWORK = "PySide6"
except ImportError:
    try:
        from PyQt6 import QtCore, QtGui, QtWidgets
        from PyQt6.QtCore import Qt, QTimer, pyqtSignal as Signal, QSize, QRect
        from PyQt6.QtWidgets import (
            QApplication, QWidget, QVBoxLayout, QHBoxLayout, QGridLayout,
            QLabel, QPushButton, QListWidget, QListWidgetItem,
            QGraphicsDropShadowEffect, QMenu, QComboBox, QLineEdit,
            QAbstractItemView, QSystemTrayIcon, QSlider, QFrame,
            QCheckBox, QAbstractSlider, QAbstractButton, QAbstractSpinBox,
            QSizePolicy,
        )
        from PyQt6.QtGui import (
            QIcon, QFont, QColor, QPixmap, QPainter, QBrush, QFontMetrics,
        )
        QT_FRAMEWORK = "PyQt6"
    except ImportError:
        from PyQt5 import QtCore, QtGui, QtWidgets
        from PyQt5.QtCore import Qt, QTimer, pyqtSignal as Signal, QSize, QRect
        from PyQt5.QtWidgets import (
            QApplication, QWidget, QVBoxLayout, QHBoxLayout, QGridLayout,
            QLabel, QPushButton, QListWidget, QListWidgetItem,
            QGraphicsDropShadowEffect, QMenu, QComboBox, QLineEdit,
            QAbstractItemView, QSystemTrayIcon, QSlider, QFrame,
            QCheckBox, QAbstractSlider, QAbstractButton, QAbstractSpinBox,
            QSizePolicy,
        )
        from PyQt5.QtGui import (
            QIcon, QFont, QColor, QPixmap, QPainter, QBrush, QFontMetrics,
        )
        QT_FRAMEWORK = "PyQt5"

if hasattr(Qt, "WindowType"):
    FLAG_POPUP = Qt.WindowType.FramelessWindowHint | Qt.WindowType.WindowStaysOnTopHint | Qt.WindowType.Tool
    WA_TRANSLUCENT = Qt.WidgetAttribute.WA_TranslucentBackground
    WA_STYLED_BG = Qt.WidgetAttribute.WA_StyledBackground
    KEY_ESC = Qt.Key.Key_Escape
    KEY_RETURN = Qt.Key.Key_Return
    KEY_ENTER = Qt.Key.Key_Enter
    KEY_DELETE = Qt.Key.Key_Delete
    KEY_S = Qt.Key.Key_S
    MOD_CTRL = Qt.KeyboardModifier.ControlModifier
    CONTEXT_CUSTOM = Qt.ContextMenuPolicy.CustomContextMenu
    SCROLL_PER_PIXEL = QAbstractItemView.ScrollMode.ScrollPerPixel
    SCROLL_OFF = Qt.ScrollBarPolicy.ScrollBarAlwaysOff
    CURSOR_POINTER = Qt.CursorShape.PointingHandCursor
    CURSOR_SIZEALL = Qt.CursorShape.SizeAllCursor
    CURSOR_HOR = Qt.CursorShape.SizeHorCursor
    CURSOR_VER = Qt.CursorShape.SizeVerCursor
    CURSOR_FDIAG = Qt.CursorShape.SizeFDiagCursor
    CURSOR_BDIAG = Qt.CursorShape.SizeBDiagCursor
    MOUSE_LEFT = Qt.MouseButton.LeftButton
    TRAY_TRIGGER = QSystemTrayIcon.ActivationReason.Trigger
    ORIENT_HORIZONTAL = Qt.Orientation.Horizontal
    ALIGN_CENTER = Qt.AlignmentFlag.AlignCenter
    ALIGN_LEFT_VCENTER = Qt.AlignmentFlag.AlignLeft | Qt.AlignmentFlag.AlignVCenter
    ROLE_USER = Qt.ItemDataRole.UserRole
    GLOBAL_TRANSPARENT = Qt.GlobalColor.transparent
    RENDER_AA = QPainter.RenderHint.Antialiasing
    PEN_NONE = Qt.PenStyle.NoPen
    SMOOTH_TRANSFORM = Qt.TransformationMode.SmoothTransformation
    KEEP_ASPECT = Qt.AspectRatioMode.KeepAspectRatio
    ELIDE_RIGHT = Qt.TextElideMode.ElideRight
    SIZE_IGNORED = QSizePolicy.Policy.Ignored
    SIZE_PREFERRED = QSizePolicy.Policy.Preferred
    EV_MOVE = QtCore.QEvent.Type.MouseMove
    EV_PRESS = QtCore.QEvent.Type.MouseButtonPress
    EV_RELEASE = QtCore.QEvent.Type.MouseButtonRelease
else:
    FLAG_POPUP = Qt.FramelessWindowHint | Qt.WindowStaysOnTopHint | Qt.Tool
    WA_TRANSLUCENT = Qt.WA_TranslucentBackground
    WA_STYLED_BG = Qt.WA_StyledBackground
    KEY_ESC = Qt.Key_Escape
    KEY_RETURN = Qt.Key_Return
    KEY_ENTER = Qt.Key_Enter
    KEY_DELETE = Qt.Key_Delete
    KEY_S = Qt.Key_S
    MOD_CTRL = Qt.ControlModifier
    CONTEXT_CUSTOM = Qt.CustomContextMenu
    SCROLL_PER_PIXEL = QAbstractItemView.ScrollPerPixel
    SCROLL_OFF = Qt.ScrollBarAlwaysOff
    CURSOR_POINTER = Qt.PointingHandCursor
    CURSOR_SIZEALL = Qt.SizeAllCursor
    CURSOR_HOR = Qt.SizeHorCursor
    CURSOR_VER = Qt.SizeVerCursor
    CURSOR_FDIAG = Qt.SizeFDiagCursor
    CURSOR_BDIAG = Qt.SizeBDiagCursor
    MOUSE_LEFT = Qt.LeftButton
    TRAY_TRIGGER = QSystemTrayIcon.Trigger
    ORIENT_HORIZONTAL = Qt.Horizontal
    ALIGN_CENTER = Qt.AlignCenter
    ALIGN_LEFT_VCENTER = Qt.AlignLeft | Qt.AlignVCenter
    ROLE_USER = Qt.UserRole
    GLOBAL_TRANSPARENT = Qt.transparent
    RENDER_AA = QPainter.Antialiasing
    PEN_NONE = Qt.NoPen
    SMOOTH_TRANSFORM = Qt.SmoothTransformation
    KEEP_ASPECT = Qt.KeepAspectRatio
    ELIDE_RIGHT = Qt.ElideRight
    SIZE_IGNORED = QSizePolicy.Ignored
    SIZE_PREFERRED = QSizePolicy.Preferred
    EV_MOVE = QtCore.QEvent.MouseMove
    EV_PRESS = QtCore.QEvent.MouseButtonPress
    EV_RELEASE = QtCore.QEvent.MouseButtonRelease


def exec_menu(menu: QMenu, global_pos):
    return menu.exec(global_pos) if hasattr(menu, "exec") else menu.exec_(global_pos)


def run_app(app: QApplication):
    return app.exec() if hasattr(app, "exec") else app.exec_()


def has_mod(mods, flag) -> bool:
    try:
        return bool(mods & flag)
    except TypeError:
        return bool(int(mods) & int(flag))


def event_global_pos(event):
    return event.globalPosition().toPoint() if hasattr(event, "globalPosition") else event.globalPos()


def make_ui_font(pt_size: float, bold: bool = False) -> QFont:
    f = QFont()
    f.setFamilies(["Consolas", "Microsoft YaHei UI"])
    f.setPointSizeF(pt_size)
    if bold:
        f.setBold(True)
    return f


def bring_window_topmost(widget: QWidget):
    hwnd = int(widget.winId()) if widget.winId() else 0
    if hwnd:
        bring_window_topmost_hwnd(hwnd)


_pixmap_cache = {}


def resolve_icon_pixmap(icon_name: str, cat_id: str = "") -> QPixmap:
    key = (str(icon_name or "").strip().lower(), str(cat_id or "").strip().lower())
    candidates = []
    if icon_name:
        p_name = Path(icon_name)
        if p_name.is_absolute():
            candidates.append(p_name)
        else:
            candidates.extend([
                PROJECT_DIR / "Z-Resources" / "photo" / icon_name,
                PROJECT_DIR / "photo" / icon_name,
                SCRIPT_DIR / cat_id / icon_name if cat_id else SCRIPT_DIR / icon_name,
                SCRIPT_DIR / icon_name,
                PROJECT_DIR / icon_name,
            ])

    for p in candidates:
        if p.is_file():
            try:
                mtime = p.stat().st_mtime
            except OSError:
                mtime = 0
            cached = _pixmap_cache.get(key)
            if cached and cached[0] == str(p) and cached[1] == mtime:
                return cached[2]
            pm = QPixmap(str(p))
            if not pm.isNull():
                _pixmap_cache[key] = (str(p), mtime, pm)
                return pm
    return QPixmap()


def make_fallback_badge_icon(label: str = "N", size: int = 32) -> QIcon:
    pm = QPixmap(size, size)
    pm.fill(GLOBAL_TRANSPARENT)
    painter = QPainter(pm)
    painter.setRenderHint(RENDER_AA)
    painter.setBrush(QBrush(QColor(PALETTE_BLACK)))
    painter.setPen(PEN_NONE)
    painter.drawRoundedRect(2, 2, size - 4, size - 4, 7, 7)
    painter.setBrush(QBrush(QColor(PALETTE_ROSE)))
    painter.drawRoundedRect(6, 7, size - 12, 5, 2, 2)
    painter.setBrush(QBrush(QColor(PALETTE_ORANGE)))
    painter.drawRoundedRect(6, 15, size - 16, 4, 2, 2)
    painter.setBrush(QBrush(QColor("#FFFFFF")))
    painter.drawRoundedRect(6, 22, size - 12, 3, 1, 1)
    painter.end()
    return QIcon(pm)


def resolve_tray_icon() -> QIcon:
    pm = resolve_icon_pixmap("news-tech.png", "tech")
    if not pm.isNull():
        return QIcon(pm)
    return make_fallback_badge_icon("N", 32)