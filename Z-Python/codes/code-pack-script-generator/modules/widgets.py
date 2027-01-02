# -*- coding: utf-8 -*-
"""微缩目标类型徽章与单行目标条目组件。"""

from pathlib import Path

from .config import (
    DEFAULT_TRANSPARENCY,
    FONT_STYLE_BASE,
    PALETTE_BLACK,
    PALETTE_BLACK_SUB,
    PALETTE_ORANGE,
    PALETTE_ORANGE_LIGHT,
    PALETTE_ROSE,
    PALETTE_ROSE_DEEP,
    PALETTE_ROSE_LIGHT,
    clamp_transparency,
    make_ui_font,
)
from .qt_compat import (
    ALIGN_CENTER,
    CURSOR_POINTER,
    PEN_NONE,
    QBrush,
    QColor,
    QHBoxLayout,
    QLabel,
    QPainter,
    QPen,
    QPushButton,
    QRectF,
    QVBoxLayout,
    QWidget,
    RENDER_AA,
    Signal,
    WA_STYLED_BG,
)


class TargetBadgeWidget(QWidget):
    def __init__(self, kind: str, is_dark: bool = True, parent=None):
        super().__init__(parent)
        self.kind = kind
        self.is_dark = is_dark
        self.setFixedSize(34, 22)
        self.setToolTip("文件夹（自动递归包含所有子目录）" if kind == "DIR" else "单独指定打包的文件")

    def set_dark(self, is_dark: bool):
        self.is_dark = is_dark
        self.update()

    def paintEvent(self, event):
        painter = QPainter(self)
        painter.setRenderHint(RENDER_AA)
        painter.setPen(PEN_NONE)

        if self.kind == "DIR":
            bg = QColor(251, 146, 60, 42) if self.is_dark else QColor(194, 65, 12, 28)
            fg = QColor(PALETTE_ORANGE_LIGHT if self.is_dark else PALETTE_ORANGE)
            label = "DIR"
        else:
            bg = QColor(251, 113, 133, 42) if self.is_dark else QColor(225, 29, 72, 26)
            fg = QColor(PALETTE_ROSE_LIGHT if self.is_dark else PALETTE_ROSE)
            label = "FILE"

        painter.setBrush(QBrush(bg))
        painter.drawRoundedRect(QRectF(1, 2, 32, 18), 5.0, 5.0)

        painter.setPen(QPen(fg))
        painter.setFont(make_ui_font(7.2, bold=True))
        painter.drawText(QRectF(1, 2, 32, 18), ALIGN_CENTER, label)
        painter.end()


class TargetRowWidget(QWidget):
    move_up_clicked = Signal(int)
    move_down_clicked = Signal(int)
    remove_clicked = Signal(int)

    def __init__(
        self,
        row_idx: int,
        kind: str,
        path_str: str,
        transparency: int = DEFAULT_TRANSPARENCY,
        parent=None,
    ):
        super().__init__(parent)
        self.row_idx = row_idx
        self.kind = kind
        self.path_str = path_str
        self.is_selected = False
        self.transparency = clamp_transparency(transparency)

        self.setObjectName("targetRow")
        self.setFixedHeight(40)
        self.setAttribute(WA_STYLED_BG, True)

        layout = QHBoxLayout(self)
        layout.setContentsMargins(6, 3, 4, 3)
        layout.setSpacing(6)

        self.index_lbl = QLabel(f"{row_idx + 1:02d}", self)
        self.index_lbl.setFixedWidth(22)
        self.index_lbl.setFont(make_ui_font(8.5, bold=True))
        self.index_lbl.setAlignment(ALIGN_CENTER)
        layout.addWidget(self.index_lbl)

        is_dark = (self.transparency > 0)
        self.badge = TargetBadgeWidget(kind, is_dark=is_dark, parent=self)
        layout.addWidget(self.badge)

        text_box = QVBoxLayout()
        text_box.setContentsMargins(0, 0, 0, 0)
        text_box.setSpacing(1)

        p = Path(path_str)
        name_text = p.name if p.name else path_str
        if kind == "DIR":
            name_text = f"{name_text}/"

        self.name_lbl = QLabel(name_text, self)
        self.name_lbl.setFont(make_ui_font(8.5, bold=True))
        self.name_lbl.setToolTip(path_str)

        sub_prefix = "递归目录 · " if kind == "DIR" else "独立文件 · "
        self.path_lbl = QLabel(f"{sub_prefix}{path_str}", self)
        self.path_lbl.setFont(make_ui_font(7.5, bold=False))
        self.path_lbl.setToolTip(path_str)

        text_box.addWidget(self.name_lbl)
        text_box.addWidget(self.path_lbl)
        layout.addLayout(text_box, 1)

        self.up_btn = QPushButton("↑", self)
        self.up_btn.setFixedSize(26, 26)
        self.up_btn.setCursor(CURSOR_POINTER)
        self.up_btn.setToolTip("上移优先级")
        self.up_btn.setFont(make_ui_font(9.5, bold=True))
        self.up_btn.clicked.connect(lambda: self.move_up_clicked.emit(self.row_idx))
        layout.addWidget(self.up_btn)

        self.down_btn = QPushButton("↓", self)
        self.down_btn.setFixedSize(26, 26)
        self.down_btn.setCursor(CURSOR_POINTER)
        self.down_btn.setToolTip("下移优先级")
        self.down_btn.setFont(make_ui_font(9.5, bold=True))
        self.down_btn.clicked.connect(lambda: self.move_down_clicked.emit(self.row_idx))
        layout.addWidget(self.down_btn)

        self.del_btn = QPushButton("×", self)
        self.del_btn.setFixedSize(28, 28)
        self.del_btn.setCursor(CURSOR_POINTER)
        self.del_btn.setToolTip("移除此项")
        self.del_btn.setFont(make_ui_font(13, bold=True))
        self.del_btn.clicked.connect(lambda: self.remove_clicked.emit(self.row_idx))
        layout.addWidget(self.del_btn)

        self.update_style(False, self.transparency)

    def update_style(self, selected: bool, transparency: int = None):
        self.is_selected = selected
        if transparency is not None:
            self.transparency = clamp_transparency(transparency)

        is_dark = (self.transparency > 0)
        self.badge.set_dark(is_dark)

        if not is_dark:
            if selected:
                bg = "rgba(225, 29, 72, 22)"
                hover_bg = "rgba(225, 29, 72, 34)"
                idx_col = PALETTE_ROSE
                name_col = PALETTE_ROSE_DEEP
                path_col = PALETTE_ROSE
            elif self.kind == "DIR":
                bg = "transparent"
                hover_bg = "rgba(194, 65, 12, 18)"
                idx_col = PALETTE_ORANGE
                name_col = PALETTE_BLACK
                path_col = PALETTE_BLACK_SUB
            else:
                bg = "transparent"
                hover_bg = "rgba(24, 24, 27, 14)"
                idx_col = PALETTE_BLACK_SUB
                name_col = PALETTE_BLACK
                path_col = PALETTE_BLACK_SUB

            btn_base = PALETTE_BLACK_SUB
            move_hv_bg = "rgba(194, 65, 12, 26)"
            move_hv_col = PALETTE_ORANGE
            del_hv_bg = "rgba(225, 29, 72, 26)"
            del_hv_col = PALETTE_ROSE
        else:
            if selected:
                bg = "rgba(244, 63, 94, 38)"
                hover_bg = "rgba(244, 63, 94, 54)"
                idx_col = PALETTE_ROSE_LIGHT
                name_col = "#FFE4E6"
                path_col = PALETTE_ROSE_LIGHT
            elif self.kind == "DIR":
                bg = "transparent"
                hover_bg = "rgba(251, 146, 60, 24)"
                idx_col = PALETTE_ORANGE_LIGHT
                name_col = "#F4F4F5"
                path_col = "#A1A1AA"
            else:
                bg = "transparent"
                hover_bg = "rgba(255, 255, 255, 20)"
                idx_col = "#A1A1AA"
                name_col = "#F4F4F5"
                path_col = "#A1A1AA"

            btn_base = "#A1A1AA"
            move_hv_bg = "rgba(251, 146, 60, 34)"
            move_hv_col = PALETTE_ORANGE_LIGHT
            del_hv_bg = "rgba(244, 63, 94, 36)"
            del_hv_col = PALETTE_ROSE_LIGHT

        self.setStyleSheet(f"""
            QWidget#targetRow {{
                background-color: {bg};
                border: none;
                border-radius: 7px;
            }}
            QWidget#targetRow:hover {{
                background-color: {hover_bg};
                border: none;
            }}
        """)
        self.index_lbl.setStyleSheet(f"{FONT_STYLE_BASE} color: {idx_col}; background: transparent; border: none;")
        self.name_lbl.setStyleSheet(f"{FONT_STYLE_BASE} color: {name_col}; background: transparent; border: none;")
        self.path_lbl.setStyleSheet(f"{FONT_STYLE_BASE} color: {path_col}; background: transparent; border: none;")

        move_style = f"""
            QPushButton {{
                {FONT_STYLE_BASE}
                background-color: transparent;
                color: {btn_base};
                border: none;
                border-radius: 6px;
            }}
            QPushButton:hover {{
                background-color: {move_hv_bg};
                color: {move_hv_col};
            }}
        """
        self.up_btn.setStyleSheet(move_style)
        self.down_btn.setStyleSheet(move_style)

        self.del_btn.setStyleSheet(f"""
            QPushButton {{
                {FONT_STYLE_BASE}
                background-color: transparent;
                color: {btn_base};
                border: none;
                border-radius: 6px;
            }}
            QPushButton:hover {{
                background-color: {del_hv_bg};
                color: {del_hv_col};
            }}
        """)