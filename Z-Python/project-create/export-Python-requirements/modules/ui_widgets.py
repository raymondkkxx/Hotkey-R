# -*- coding: utf-8 -*-
"""
Adaptive Qt Compatibility Layer & Custom Widgets for Requirements Exporter.
Visual style aligned with Hotkey-R (window_list_server.py).
"""

try:
    from PySide6 import QtCore, QtGui, QtWidgets
    from PySide6.QtCore import Qt, QTimer, Signal, QSize, QRect
    from PySide6.QtWidgets import (
        QApplication,
        QWidget,
        QVBoxLayout,
        QHBoxLayout,
        QGridLayout,
        QLabel,
        QPushButton,
        QListWidget,
        QListWidgetItem,
        QGraphicsDropShadowEffect,
        QMenu,
        QComboBox,
        QLineEdit,
        QCheckBox,
        QAbstractItemView,
        QSlider,
        QFrame,
        QFileDialog,
        QInputDialog,
        QPlainTextEdit,
        QProgressBar,
        QStackedWidget,
    )
    from PySide6.QtGui import QFont, QCursor, QColor, QDesktopServices
    from PySide6.QtCore import QUrl
except ImportError:
    try:
        from PyQt6 import QtCore, QtGui, QtWidgets
        from PyQt6.QtCore import Qt, QTimer, pyqtSignal as Signal, QSize, QRect
        from PyQt6.QtWidgets import (
            QApplication,
            QWidget,
            QVBoxLayout,
            QHBoxLayout,
            QGridLayout,
            QLabel,
            QPushButton,
            QListWidget,
            QListWidgetItem,
            QGraphicsDropShadowEffect,
            QMenu,
            QComboBox,
            QLineEdit,
            QCheckBox,
            QAbstractItemView,
            QSlider,
            QFrame,
            QFileDialog,
            QInputDialog,
            QPlainTextEdit,
            QProgressBar,
            QStackedWidget,
        )
        from PyQt6.QtGui import QFont, QCursor, QColor, QDesktopServices
        from PyQt6.QtCore import QUrl
    except ImportError:
        from PyQt5 import QtCore, QtGui, QtWidgets
        from PyQt5.QtCore import Qt, QTimer, pyqtSignal as Signal, QSize, QRect
        from PyQt5.QtWidgets import (
            QApplication,
            QWidget,
            QVBoxLayout,
            QHBoxLayout,
            QGridLayout,
            QLabel,
            QPushButton,
            QListWidget,
            QListWidgetItem,
            QGraphicsDropShadowEffect,
            QMenu,
            QComboBox,
            QLineEdit,
            QCheckBox,
            QAbstractItemView,
            QSlider,
            QFrame,
            QFileDialog,
            QInputDialog,
            QPlainTextEdit,
            QProgressBar,
            QStackedWidget,
        )
        from PyQt5.QtGui import QFont, QCursor, QColor, QDesktopServices
        from PyQt5.QtCore import QUrl

from .config import (
    DEFAULT_TRANSPARENCY,
    PALETTE_BLACK,
    PALETTE_BLACK_SUB,
    PALETTE_ORANGE,
    PALETTE_ORANGE_DEEP,
    PALETTE_ORANGE_LIGHT,
    PALETTE_ROSE,
    PALETTE_ROSE_DEEP,
    PALETTE_ROSE_LIGHT,
    clamp_transparency,
)
from .models import PackageEntry

if hasattr(Qt, "WindowType"):
    FLAG_PANEL_BASE = Qt.WindowType.FramelessWindowHint
    FLAG_TOPMOST = Qt.WindowType.WindowStaysOnTopHint
    WA_TRANSLUCENT = Qt.WidgetAttribute.WA_TranslucentBackground
    WA_STYLED_BG = Qt.WidgetAttribute.WA_StyledBackground
    KEY_ESC = Qt.Key.Key_Escape
    KEY_RETURN = Qt.Key.Key_Return
    KEY_ENTER = Qt.Key.Key_Enter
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
    ORIENT_HORIZONTAL = Qt.Orientation.Horizontal
    ALIGN_CENTER = Qt.AlignmentFlag.AlignCenter
    USER_ROLE = Qt.ItemDataRole.UserRole
else:
    FLAG_PANEL_BASE = Qt.FramelessWindowHint
    FLAG_TOPMOST = Qt.WindowStaysOnTopHint
    WA_TRANSLUCENT = Qt.WA_TranslucentBackground
    WA_STYLED_BG = Qt.WA_StyledBackground
    KEY_ESC = Qt.Key_Escape
    KEY_RETURN = Qt.Key_Return
    KEY_ENTER = Qt.Key_Enter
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
    ORIENT_HORIZONTAL = Qt.Horizontal
    ALIGN_CENTER = Qt.AlignCenter
    USER_ROLE = Qt.UserRole

FONT_STYLE_BASE = 'font-family: "Consolas", "Microsoft YaHei UI", monospace;'


def make_ui_font(pt_size: float, bold: bool = False) -> QFont:
    f = QFont()
    f.setFamilies(["Consolas", "Microsoft YaHei UI"])
    f.setPointSizeF(pt_size)
    if bold:
        f.setBold(True)
    return f


class PackageRowWidget(QWidget):
    """Single dependency row modeled after window_list_server.py's WindowRowWidget."""

    toggle_requested = Signal(int)
    edit_requested = Signal(int)

    def __init__(
        self,
        entry_idx: int,
        display_num: int,
        entry: PackageEntry,
        transparency: int = DEFAULT_TRANSPARENCY,
        parent=None,
    ):
        super().__init__(parent)
        self.entry_idx = entry_idx
        self.display_num = display_num
        self.entry = entry
        self.transparency = clamp_transparency(transparency)
        self.is_selected = False

        self.setObjectName("packageRow")
        self.setFixedHeight(42)
        self.setAttribute(WA_STYLED_BG, True)

        layout = QHBoxLayout(self)
        layout.setContentsMargins(8, 3, 6, 3)
        layout.setSpacing(7)

        # Include toggle pill button
        self.toggle_btn = QPushButton("✓" if entry.included else " ", self)
        self.toggle_btn.setFixedSize(20, 20)
        self.toggle_btn.setCursor(CURSOR_POINTER)
        self.toggle_btn.setFont(make_ui_font(8.5, bold=True))
        self.toggle_btn.setToolTip("点击切换是否写入 requirements.txt")
        self.toggle_btn.clicked.connect(lambda: self.toggle_requested.emit(self.entry_idx))
        layout.addWidget(self.toggle_btn)

        # Sequential Index (01, 02, ...)
        self.index_lbl = QLabel(f"{self.display_num:02d}", self)
        self.index_lbl.setFixedWidth(22)
        self.index_lbl.setFont(make_ui_font(8.2, bold=True))
        self.index_lbl.setAlignment(ALIGN_CENTER)
        layout.addWidget(self.index_lbl)

        # Package spec & detail text
        text_box = QVBoxLayout()
        text_box.setContentsMargins(0, 0, 0, 0)
        text_box.setSpacing(1)

        spec_display = entry.line if entry.included else f"[已排除] {entry.line}"
        self.spec_lbl = QLabel(spec_display, self)
        self.spec_lbl.setFont(make_ui_font(8.6, bold=True))
        self.spec_lbl.setToolTip(entry.line)

        sub_text = entry.message or ("等待校验" if entry.status == "pending" else "已就绪")
        if entry.cuda_tag:
            sub_text = f"[{entry.cuda_tag}] {sub_text}"
        self.sub_lbl = QLabel(sub_text, self)
        self.sub_lbl.setFont(make_ui_font(7.4, bold=False))
        self.sub_lbl.setToolTip(sub_text)

        text_box.addWidget(self.spec_lbl)
        text_box.addWidget(self.sub_lbl)
        layout.addLayout(text_box, 1)

        # Status Badge
        badge_map = {
            "ok": "OK",
            "fixed": "FIXED",
            "warning": "WARN",
            "pending": "WAIT",
            "skipped": "SKIP",
        }
        self.status_lbl = QLabel(badge_map.get(entry.status, "WAIT"), self)
        self.status_lbl.setFont(make_ui_font(7.3, bold=True))
        self.status_lbl.setAlignment(ALIGN_CENTER)
        self.status_lbl.setFixedWidth(48)
        layout.addWidget(self.status_lbl)

        # Quick Edit Button
        self.edit_btn = QPushButton("✎", self)
        self.edit_btn.setFixedSize(26, 26)
        self.edit_btn.setCursor(CURSOR_POINTER)
        self.edit_btn.setFont(make_ui_font(9.5, bold=True))
        self.edit_btn.setToolTip("编辑此依赖条目")
        self.edit_btn.clicked.connect(lambda: self.edit_requested.emit(self.entry_idx))
        layout.addWidget(self.edit_btn)

        self.update_style(False, self.transparency)

    def update_style(self, selected: bool, transparency: int = None):
        self.is_selected = selected
        if transparency is not None:
            self.transparency = clamp_transparency(transparency)

        is_dark = self.transparency > 0
        included = self.entry.included
        status = self.entry.status

        if not is_dark:
            if not included:
                bg = "transparent"
                hover_bg = "rgba(24, 24, 27, 10)"
                idx_col = "#A1A1AA"
                spec_col = "#A1A1AA"
                sub_col = "#A1A1AA"
            elif selected:
                bg = "rgba(225, 29, 72, 20)"
                hover_bg = "rgba(225, 29, 72, 32)"
                idx_col = PALETTE_ROSE
                spec_col = PALETTE_ROSE_DEEP
                sub_col = PALETTE_ROSE
            elif status == "warning":
                bg = "rgba(225, 29, 72, 10)"
                hover_bg = "rgba(225, 29, 72, 22)"
                idx_col = PALETTE_ROSE
                spec_col = PALETTE_ROSE_DEEP
                sub_col = PALETTE_ROSE
            elif status == "fixed":
                bg = "transparent"
                hover_bg = "rgba(194, 65, 12, 18)"
                idx_col = PALETTE_ORANGE
                spec_col = PALETTE_ORANGE_DEEP
                sub_col = PALETTE_ORANGE
            else:
                bg = "transparent"
                hover_bg = "rgba(24, 24, 27, 12)"
                idx_col = PALETTE_BLACK_SUB
                spec_col = PALETTE_BLACK
                sub_col = PALETTE_BLACK_SUB

            btn_base = PALETTE_BLACK_SUB
            btn_hv_bg = "rgba(194, 65, 12, 24)"
            btn_hv_fg = PALETTE_ORANGE
            chk_unchecked_bg = "#F4F4F5"
            chk_unchecked_bd = "1px solid #D4D4D8"
        else:
            if not included:
                bg = "transparent"
                hover_bg = "rgba(255, 255, 255, 14)"
                idx_col = "#71717A"
                spec_col = "#71717A"
                sub_col = "#71717A"
            elif selected:
                bg = "rgba(244, 63, 94, 36)"
                hover_bg = "rgba(244, 63, 94, 52)"
                idx_col = PALETTE_ROSE_LIGHT
                spec_col = "#FFE4E6"
                sub_col = PALETTE_ROSE_LIGHT
            elif status == "warning":
                bg = "rgba(244, 63, 94, 20)"
                hover_bg = "rgba(244, 63, 94, 34)"
                idx_col = PALETTE_ROSE_LIGHT
                spec_col = "#FFE4E6"
                sub_col = PALETTE_ROSE_LIGHT
            elif status == "fixed":
                bg = "transparent"
                hover_bg = "rgba(251, 146, 60, 26)"
                idx_col = PALETTE_ORANGE_LIGHT
                spec_col = "#FED7AA"
                sub_col = PALETTE_ORANGE_LIGHT
            else:
                bg = "transparent"
                hover_bg = "rgba(255, 255, 255, 20)"
                idx_col = "#A1A1AA"
                spec_col = "#F4F4F5"
                sub_col = "#A1A1AA"

            btn_base = "#A1A1AA"
            btn_hv_bg = "rgba(251, 146, 60, 34)"
            btn_hv_fg = PALETTE_ORANGE_LIGHT
            chk_unchecked_bg = "rgba(255, 255, 255, 18)"
            chk_unchecked_bd = "1px solid rgba(255, 255, 255, 36)"

        self.setStyleSheet(f"""
            QWidget#packageRow {{
                background-color: {bg};
                border: none;
                border-radius: 7px;
            }}
            QWidget#packageRow:hover {{
                background-color: {hover_bg};
                border: none;
            }}
        """)

        if included:
            self.toggle_btn.setStyleSheet(f"""
                QPushButton {{
                    {FONT_STYLE_BASE}
                    background-color: {PALETTE_ROSE};
                    color: #FFFFFF;
                    border: none;
                    border-radius: 5px;
                }}
                QPushButton:hover {{
                    background-color: {PALETTE_ROSE_DEEP};
                }}
            """)
        else:
            self.toggle_btn.setStyleSheet(f"""
                QPushButton {{
                    {FONT_STYLE_BASE}
                    background-color: {chk_unchecked_bg};
                    color: transparent;
                    border: {chk_unchecked_bd};
                    border-radius: 5px;
                }}
                QPushButton:hover {{
                    border: 1px solid {PALETTE_ROSE};
                }}
            """)

        self.index_lbl.setStyleSheet(
            f"{FONT_STYLE_BASE} color: {idx_col}; background: transparent; border: none;"
        )
        self.spec_lbl.setStyleSheet(
            f"{FONT_STYLE_BASE} color: {spec_col}; background: transparent; border: none;"
        )
        self.sub_lbl.setStyleSheet(
            f"{FONT_STYLE_BASE} color: {sub_col}; background: transparent; border: none;"
        )

        # Status badge styling
        if status == "ok":
            st_bg = "rgba(16, 185, 129, 32)" if is_dark else "rgba(5, 150, 105, 22)"
            st_fg = "#34D399" if is_dark else "#047857"
        elif status == "fixed":
            st_bg = "rgba(251, 146, 60, 34)" if is_dark else "rgba(194, 65, 12, 24)"
            st_fg = PALETTE_ORANGE_LIGHT if is_dark else PALETTE_ORANGE
        elif status == "warning":
            st_bg = "rgba(244, 63, 94, 34)" if is_dark else "rgba(225, 29, 72, 24)"
            st_fg = PALETTE_ROSE_LIGHT if is_dark else PALETTE_ROSE
        else:
            st_bg = "rgba(255, 255, 255, 20)" if is_dark else "rgba(24, 24, 27, 14)"
            st_fg = "#A1A1AA" if is_dark else PALETTE_BLACK_SUB

        self.status_lbl.setStyleSheet(
            f"{FONT_STYLE_BASE} background-color: {st_bg}; color: {st_fg}; "
            f"border-radius: 5px; padding: 2px 4px;"
        )

        self.edit_btn.setStyleSheet(f"""
            QPushButton {{
                {FONT_STYLE_BASE}
                background-color: transparent;
                color: {btn_base};
                border: none;
                border-radius: 6px;
            }}
            QPushButton:hover {{
                background-color: {btn_hv_bg};
                color: {btn_hv_fg};
            }}
        """)
