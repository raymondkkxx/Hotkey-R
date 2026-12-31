# -*- coding: utf-8 -*-
"""
Reusable UI widgets: ElidedLabel, CategoryRowWidget and SiteRowWidget.
"""

from .constants import (
    FONT_STYLE_BASE,
    PALETTE_BLACK,
    PALETTE_BLACK_SUB,
    PALETTE_ORANGE,
    PALETTE_ORANGE_LIGHT,
    PALETTE_ROSE,
    PALETTE_ROSE_DEEP,
    PALETTE_ROSE_LIGHT,
)
from .qt_compat import (
    ALIGN_CENTER,
    ALIGN_LEFT_VCENTER,
    CURSOR_POINTER,
    ELIDE_RIGHT,
    KEEP_ASPECT,
    QHBoxLayout,
    QFont,
    QFontMetrics,
    QLabel,
    QPushButton,
    QVBoxLayout,
    QWidget,
    SIZE_IGNORED,
    SIZE_PREFERRED,
    SMOOTH_TRANSFORM,
    Signal,
    WA_STYLED_BG,
    make_fallback_badge_icon,
    make_ui_font,
    resolve_icon_pixmap,
)


class ElidedLabel(QLabel):
    def __init__(self, text: str = "", parent=None):
        super().__init__(parent)
        self._full_text = ""
        self.setSizePolicy(SIZE_IGNORED, SIZE_PREFERRED)
        self.setMinimumWidth(0)
        self.setAlignment(ALIGN_LEFT_VCENTER)
        self.setText(text)

    def setText(self, text: str):
        self._full_text = str(text or "")
        self._refresh_elide()

    def fullText(self) -> str:
        return self._full_text

    def setFont(self, font: QFont):
        super().setFont(font)
        if hasattr(self, "_full_text"):
            self._refresh_elide()

    def resizeEvent(self, event):
        super().resizeEvent(event)
        self._refresh_elide()

    def _refresh_elide(self):
        w = self.width()
        if w > 8 and self._full_text:
            fm = QFontMetrics(self.font())
            super().setText(fm.elidedText(self._full_text, ELIDE_RIGHT, w))
        else:
            super().setText(self._full_text)


class CategoryRowWidget(QWidget):
    def __init__(self, cat: dict, is_dark: bool = True, selected: bool = False, parent=None):
        super().__init__(parent)
        self.cat_id = cat["id"]
        self.is_selected = selected
        self.is_dark = is_dark
        self.has_error = bool(cat.get("_load_error"))

        self.setObjectName("catRow")
        self.setFixedHeight(44)
        self.setAttribute(WA_STYLED_BG, True)

        layout = QHBoxLayout(self)
        layout.setContentsMargins(8, 4, 8, 4)
        layout.setSpacing(8)

        self.icon_lbl = QLabel(self)
        self.icon_lbl.setFixedSize(22, 22)
        self.icon_lbl.setAlignment(ALIGN_CENTER)
        layout.addWidget(self.icon_lbl)

        text_box = QVBoxLayout()
        text_box.setContentsMargins(0, 0, 0, 0)
        text_box.setSpacing(1)

        self.name_lbl = ElidedLabel("", self)
        self.name_lbl.setFont(make_ui_font(8.5, bold=True))

        self.sub_lbl = ElidedLabel("", self)
        self.sub_lbl.setFont(make_ui_font(7.5, bold=False))

        text_box.addWidget(self.name_lbl)
        text_box.addWidget(self.sub_lbl)
        layout.addLayout(text_box, 1)

        self.update_content(cat)
        self.update_style(selected, is_dark)

    def update_content(self, cat: dict):
        self.has_error = bool(cat.get("_load_error"))
        pm = resolve_icon_pixmap(cat.get("icon", ""), cat["id"])
        if not pm.isNull():
            self.icon_lbl.setPixmap(pm.scaled(22, 22, KEEP_ASPECT, SMOOTH_TRANSFORM))
        else:
            self.icon_lbl.setPixmap(make_fallback_badge_icon(cat["id"][:1].upper(), 22).pixmap(22, 22))

        self.name_lbl.setText(cat["name"])
        if self.has_error:
            self.sub_lbl.setText(f"{cat['id']} · JSON错误")
        else:
            total = len(cat.get("sites", []))
            enabled_cnt = sum(1 for s in cat.get("sites", []) if s.get("enabled", True))
            self.sub_lbl.setText(f"{cat['id']} · {enabled_cnt}/{total}")
        self.setToolTip(cat.get("_load_error") or f"{cat['name']} ({cat['id']})")

    def update_style(self, selected: bool, is_dark: bool):
        self.is_selected = selected
        self.is_dark = is_dark
        if not is_dark:
            if selected:
                bg = "rgba(225, 29, 72, 22)"
                hv = "rgba(225, 29, 72, 34)"
                fg = PALETTE_ROSE_DEEP
                sub = PALETTE_ROSE
            else:
                bg = "transparent"
                hv = "rgba(24, 24, 27, 14)"
                fg = PALETTE_BLACK
                sub = PALETTE_ROSE if self.has_error else PALETTE_BLACK_SUB
        else:
            if selected:
                bg = "rgba(244, 63, 94, 38)"
                hv = "rgba(244, 63, 94, 54)"
                fg = "#FFE4E6"
                sub = PALETTE_ROSE_LIGHT
            else:
                bg = "transparent"
                hv = "rgba(255, 255, 255, 22)"
                fg = "#F4F4F5"
                sub = PALETTE_ROSE_LIGHT if self.has_error else "#A1A1AA"

        self.setStyleSheet(f"""
            QWidget#catRow {{
                background-color: {bg};
                border: none;
                border-radius: 7px;
            }}
            QWidget#catRow:hover {{
                background-color: {hv};
                border: none;
            }}
        """)
        self.name_lbl.setStyleSheet(f"{FONT_STYLE_BASE} color: {fg}; background: transparent; border: none;")
        self.sub_lbl.setStyleSheet(f"{FONT_STYLE_BASE} color: {sub}; background: transparent; border: none;")


class SiteRowWidget(QWidget):
    toggle_clicked = Signal(int)
    move_up_clicked = Signal(int)
    move_down_clicked = Signal(int)
    open_clicked = Signal(int)
    edit_clicked = Signal(int)
    delete_clicked = Signal(int)

    def __init__(
        self,
        display_idx: int,
        real_idx: int,
        site: dict,
        can_move_up: bool,
        can_move_down: bool,
        is_dark: bool = True,
        parent=None,
    ):
        super().__init__(parent)
        self.real_idx = real_idx
        self.is_enabled = bool(site.get("enabled", True))
        self.is_selected = False
        self.is_dark = is_dark

        self.setObjectName("siteRow")
        self.setFixedHeight(46)
        self.setAttribute(WA_STYLED_BG, True)

        layout = QHBoxLayout(self)
        layout.setContentsMargins(6, 3, 4, 3)
        layout.setSpacing(5)

        self.index_lbl = QLabel(f"{display_idx:02d}", self)
        self.index_lbl.setFixedWidth(22)
        self.index_lbl.setFont(make_ui_font(8.5, bold=True))
        self.index_lbl.setAlignment(ALIGN_CENTER)
        layout.addWidget(self.index_lbl)

        self.toggle_btn = QPushButton("●" if self.is_enabled else "○", self)
        self.toggle_btn.setFixedSize(24, 24)
        self.toggle_btn.setCursor(CURSOR_POINTER)
        self.toggle_btn.setFont(make_ui_font(10, bold=True))
        self.toggle_btn.setToolTip("点击停用此网站" if self.is_enabled else "点击启用此网站")
        self.toggle_btn.clicked.connect(lambda _=False: self.toggle_clicked.emit(self.real_idx))
        layout.addWidget(self.toggle_btn)

        text_box = QVBoxLayout()
        text_box.setContentsMargins(0, 0, 0, 0)
        text_box.setSpacing(1)

        title_txt = site.get("name", "")
        if not self.is_enabled:
            title_txt = f"[停用] {title_txt}"
        self.title_lbl = ElidedLabel(title_txt, self)
        self.title_lbl.setFont(make_ui_font(8.5, bold=True))

        note = site.get("note", "").strip()
        sub_txt = f"{site.get('url', '')}  ·  {note}" if note else site.get("url", "")
        self.url_lbl = ElidedLabel(sub_txt, self)
        self.url_lbl.setFont(make_ui_font(7.5, bold=False))

        tip_lines = [site.get("name", ""), site.get("url", "")]
        if note:
            tip_lines.append(f"备注: {note}")
        self.setToolTip("\n".join(tip_lines))

        text_box.addWidget(self.title_lbl)
        text_box.addWidget(self.url_lbl)
        layout.addLayout(text_box, 1)

        self.up_btn = QPushButton("↑", self)
        self.up_btn.setFixedSize(24, 26)
        self.up_btn.setCursor(CURSOR_POINTER)
        self.up_btn.setFont(make_ui_font(9, bold=True))
        self.up_btn.setEnabled(can_move_up)
        self.up_btn.setToolTip("上移（调整标签页顺序）")
        self.up_btn.clicked.connect(lambda _=False: self.move_up_clicked.emit(self.real_idx))
        layout.addWidget(self.up_btn)

        self.down_btn = QPushButton("↓", self)
        self.down_btn.setFixedSize(24, 26)
        self.down_btn.setCursor(CURSOR_POINTER)
        self.down_btn.setFont(make_ui_font(9, bold=True))
        self.down_btn.setEnabled(can_move_down)
        self.down_btn.setToolTip("下移（调整标签页顺序）")
        self.down_btn.clicked.connect(lambda _=False: self.move_down_clicked.emit(self.real_idx))
        layout.addWidget(self.down_btn)

        self.open_btn = QPushButton("↗", self)
        self.open_btn.setFixedSize(28, 28)
        self.open_btn.setCursor(CURSOR_POINTER)
        self.open_btn.setFont(make_ui_font(11, bold=True))
        self.open_btn.setToolTip("在浏览器新窗口打开此网站")
        self.open_btn.clicked.connect(lambda _=False: self.open_clicked.emit(self.real_idx))
        layout.addWidget(self.open_btn)

        self.edit_btn = QPushButton("✎", self)
        self.edit_btn.setFixedSize(28, 28)
        self.edit_btn.setCursor(CURSOR_POINTER)
        self.edit_btn.setFont(make_ui_font(10, bold=True))
        self.edit_btn.setToolTip("编辑此网站信息")
        self.edit_btn.clicked.connect(lambda _=False: self.edit_clicked.emit(self.real_idx))
        layout.addWidget(self.edit_btn)

        self.del_btn = QPushButton("×", self)
        self.del_btn.setFixedSize(28, 28)
        self.del_btn.setCursor(CURSOR_POINTER)
        self.del_btn.setFont(make_ui_font(14, bold=True))
        self.del_btn.setToolTip("删除此网站")
        self.del_btn.clicked.connect(lambda _=False: self.delete_clicked.emit(self.real_idx))
        layout.addWidget(self.del_btn)

        self.update_style(False, is_dark)

    def update_style(self, selected: bool, is_dark: bool):
        self.is_selected = selected
        self.is_dark = is_dark

        if not is_dark:
            if selected:
                bg = "rgba(225, 29, 72, 22)"
                hv = "rgba(225, 29, 72, 34)"
                idx_col = PALETTE_ROSE
                title_col = PALETTE_ROSE_DEEP
                url_col = PALETTE_ROSE
            elif not self.is_enabled:
                bg = "transparent"
                hv = "rgba(24, 24, 27, 10)"
                idx_col = "#A1A1AA"
                title_col = "#71717A"
                url_col = "#A1A1AA"
            else:
                bg = "transparent"
                hv = "rgba(24, 24, 27, 14)"
                idx_col = PALETTE_BLACK_SUB
                title_col = PALETTE_BLACK
                url_col = PALETTE_BLACK_SUB

            toggle_col = PALETTE_ORANGE if self.is_enabled else "#A1A1AA"
            btn_fg = PALETTE_BLACK_SUB
            btn_dis = "#D4D4D8"
            act_hv_bg = "rgba(194, 65, 12, 26)"
            act_hv_fg = PALETTE_ORANGE
            cls_hv_bg = "rgba(225, 29, 72, 26)"
            cls_hv_fg = PALETTE_ROSE
        else:
            if selected:
                bg = "rgba(244, 63, 94, 38)"
                hv = "rgba(244, 63, 94, 54)"
                idx_col = PALETTE_ROSE_LIGHT
                title_col = "#FFE4E6"
                url_col = PALETTE_ROSE_LIGHT
            elif not self.is_enabled:
                bg = "transparent"
                hv = "rgba(255, 255, 255, 14)"
                idx_col = "#71717A"
                title_col = "#71717A"
                url_col = "#71717A"
            else:
                bg = "transparent"
                hv = "rgba(255, 255, 255, 22)"
                idx_col = "#A1A1AA"
                title_col = "#F4F4F5"
                url_col = "#A1A1AA"

            toggle_col = PALETTE_ORANGE_LIGHT if self.is_enabled else "#71717A"
            btn_fg = "#A1A1AA"
            btn_dis = "rgba(255, 255, 255, 42)"
            act_hv_bg = "rgba(251, 146, 60, 38)"
            act_hv_fg = PALETTE_ORANGE_LIGHT
            cls_hv_bg = "rgba(244, 63, 94, 38)"
            cls_hv_fg = PALETTE_ROSE_LIGHT

        self.setStyleSheet(f"""
            QWidget#siteRow {{
                background-color: {bg};
                border: none;
                border-radius: 7px;
            }}
            QWidget#siteRow:hover {{
                background-color: {hv};
                border: none;
            }}
        """)
        self.index_lbl.setStyleSheet(f"{FONT_STYLE_BASE} color: {idx_col}; background: transparent; border: none;")
        self.title_lbl.setStyleSheet(f"{FONT_STYLE_BASE} color: {title_col}; background: transparent; border: none;")
        self.url_lbl.setStyleSheet(f"{FONT_STYLE_BASE} color: {url_col}; background: transparent; border: none;")

        self.toggle_btn.setStyleSheet(f"""
            QPushButton {{
                {FONT_STYLE_BASE}
                background-color: transparent;
                color: {toggle_col};
                border: none;
                outline: none;
                border-radius: 6px;
            }}
            QPushButton:hover {{
                background-color: {act_hv_bg};
            }}
        """)

        normal_btn_css = f"""
            QPushButton {{
                {FONT_STYLE_BASE}
                background-color: transparent;
                color: {btn_fg};
                border: none;
                outline: none;
                border-radius: 6px;
            }}
            QPushButton:hover {{
                background-color: {act_hv_bg};
                color: {act_hv_fg};
            }}
            QPushButton:disabled {{
                color: {btn_dis};
                background-color: transparent;
            }}
        """
        for b in (self.up_btn, self.down_btn, self.open_btn, self.edit_btn):
            b.setStyleSheet(normal_btn_css)

        self.del_btn.setStyleSheet(f"""
            QPushButton {{
                {FONT_STYLE_BASE}
                background-color: transparent;
                color: {btn_fg};
                border: none;
                outline: none;
                border-radius: 6px;
            }}
            QPushButton:hover {{
                background-color: {cls_hv_bg};
                color: {cls_hv_fg};
            }}
        """)