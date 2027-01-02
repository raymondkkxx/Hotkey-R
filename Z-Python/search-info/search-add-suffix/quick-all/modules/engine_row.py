# -*- coding: utf-8 -*-
"""
搜索引擎列表行控件（参考 window_list_server.py 的 WindowRowWidget 风格）
包含：序号、自绘勾选框、图标、名称/域名、类型徽标([PWA]/[网页]/[AI])、上移/下移、编辑/删除。
Gemini 条目延续原脚本保护策略，隐藏编辑与删除按钮以确保稳定性。
"""

from __future__ import annotations

from urllib.parse import urlparse

from .constants import FONT_STYLE_BASE, PALETTE_ORANGE, PALETTE_ROSE
from .qt_compat import (
    ALIGN_CENTER,
    ASPECT_KEEP,
    CURSOR_POINTER,
    MOUSE_LEFT,
    PEN_NONE,
    RENDER_ANTIALIAS,
    TRANSFORM_SMOOTH,
    WA_STYLED_BG,
    QBrush,
    QCheckBox,
    QColor,
    QFontMetrics,
    QFrame,
    QHBoxLayout,
    QLabel,
    QPainter,
    QPen,
    QPixmap,
    QPushButton,
    QRectF,
    Qt,
    QVBoxLayout,
    QWidget,
    Signal,
    make_ui_font,
)
from .storage import find_icon_path
from .theme import build_button_qss, build_palette, build_pill_label_qss


def _extract_host(url: str) -> str:
    """从搜索 URL 提取简短域名用于副标题展示。"""
    raw = str(url or "").strip()
    if not raw:
        return ""
    try:
        parsed = urlparse(raw)
        host = parsed.netloc or ""
        if host.startswith("www."):
            host = host[4:]
        return host
    except Exception:
        return ""


class CheckIndicator(QCheckBox):
    """自绘圆角复选框：无需外部图片资源，在 PySide6/PyQt6/PyQt5 下清晰一致。"""

    def __init__(self, accent_hex: str = PALETTE_ROSE, parent: QWidget | None = None) -> None:
        super().__init__(parent)
        self.setFixedSize(20, 20)
        self.setCursor(CURSOR_POINTER)
        self._accent_color = QColor(accent_hex)
        self._border_color = QColor(24, 24, 27, 92)
        self._unchecked_bg = QColor("#FFFFFF")

    def set_theme(self, accent_hex: str, border_rgba: str, unchecked_bg: str) -> None:
        self._accent_color = QColor(accent_hex)
        self._border_color = _parse_color(border_rgba, QColor(120, 120, 128, 120))
        self._unchecked_bg = _parse_color(unchecked_bg, QColor(255, 255, 255, 30))
        self.update()

    def paintEvent(self, event) -> None:
        painter = QPainter(self)
        painter.setRenderHint(RENDER_ANTIALIAS)

        rect = QRectF(2.0, 2.0, 16.0, 16.0)
        if self.isChecked():
            painter.setPen(PEN_NONE)
            painter.setBrush(QBrush(self._accent_color))
            painter.drawRoundedRect(rect, 4.5, 4.5)

            cap_style = Qt.PenCapStyle.RoundCap if hasattr(Qt, "PenCapStyle") else Qt.RoundCap
            join_style = Qt.PenJoinStyle.RoundJoin if hasattr(Qt, "PenJoinStyle") else Qt.RoundJoin
            pen = QPen(QColor("#FFFFFF"), 2.0)
            pen.setCapStyle(cap_style)
            pen.setJoinStyle(join_style)
            painter.setPen(pen)
            painter.drawLine(5.8, 10.2, 8.8, 13.0)
            painter.drawLine(8.8, 13.0, 14.2, 6.8)
        else:
            no_brush = Qt.BrushStyle.NoBrush if hasattr(Qt, "BrushStyle") else Qt.NoBrush
            painter.setPen(QPen(self._border_color, 1.4))
            painter.setBrush(QBrush(self._unchecked_bg) if self._unchecked_bg.alpha() > 0 else no_brush)
            painter.drawRoundedRect(rect, 4.5, 4.5)

        painter.end()


def _parse_color(spec: str, fallback: QColor) -> QColor:
    """支持 '#RRGGBB' 与 'rgba(r, g, b, a)' (a 取 0~255) 的颜色解析。"""
    s = str(spec or "").strip()
    if s.startswith("rgba(") and s.endswith(")"):
        parts = [pt.strip() for pt in s[5:-1].split(",")]
        if len(parts) == 4:
            try:
                r, g, b, a = int(float(parts[0])), int(float(parts[1])), int(float(parts[2])), int(float(parts[3]))
                return QColor(r, g, b, max(0, min(255, a)))
            except ValueError:
                return fallback
    col = QColor(s)
    return col if col.isValid() else fallback


class EngineRowWidget(QFrame):
    """单个搜索引擎配置卡片行。"""

    toggled_changed = Signal(int, bool)
    move_up_clicked = Signal(int)
    move_down_clicked = Signal(int)
    edit_clicked = Signal(int)
    delete_clicked = Signal(int)

    def __init__(
        self,
        index: int,
        engine: dict,
        transparency: int = 0,
        can_move_up: bool = True,
        can_move_down: bool = True,
        parent: QWidget | None = None,
    ) -> None:
        super().__init__(parent)
        self.index = index
        self.engine = engine
        self.transparency = transparency
        self.is_gemini = bool(engine.get("is_gemini", False))
        self.is_app = bool(engine.get("app", True))
        self._full_name = str(engine.get("name", "未命名"))
        self._host_text = _extract_host(engine.get("url", ""))

        self.setObjectName("engineRow")
        self.setAttribute(WA_STYLED_BG, True)
        self.setFixedHeight(46)

        self._build_ui(can_move_up, can_move_down)
        self.update_style(transparency)

    def _build_ui(self, can_move_up: bool, can_move_down: bool) -> None:
        layout = QHBoxLayout(self)
        layout.setContentsMargins(7, 4, 6, 4)
        layout.setSpacing(5)

        # 序号 (01, 02...)
        self.lbl_index = QLabel(f"{self.index + 1:02d}", self)
        self.lbl_index.setFixedWidth(18)
        self.lbl_index.setAlignment(ALIGN_CENTER)
        self.lbl_index.setFont(make_ui_font(7.8, bold=True))
        layout.addWidget(self.lbl_index)

        # 勾选框
        accent_init = PALETTE_ORANGE if self.is_gemini else PALETTE_ROSE
        self.chk_enabled = CheckIndicator(accent_hex=accent_init, parent=self)
        self.chk_enabled.setChecked(bool(self.engine.get("enabled", True)))
        self.chk_enabled.toggled.connect(self._on_toggled)
        layout.addWidget(self.chk_enabled)

        # 图标
        self.lbl_icon = QLabel(self)
        self.lbl_icon.setFixedSize(20, 20)
        self.lbl_icon.setAlignment(ALIGN_CENTER)
        icon_file = find_icon_path(self.engine.get("icon", ""))
        if icon_file:
            pix = QPixmap(icon_file)
            if not pix.isNull():
                self.lbl_icon.setPixmap(pix.scaled(19, 19, ASPECT_KEEP, TRANSFORM_SMOOTH))
            else:
                self.lbl_icon.setText("🔍")
        else:
            self.lbl_icon.setText("🔍")
        layout.addWidget(self.lbl_icon)

        # 名称与域名
        text_box = QVBoxLayout()
        text_box.setContentsMargins(2, 0, 0, 0)
        text_box.setSpacing(0)

        self.lbl_name = QLabel(self._full_name, self)
        self.lbl_name.setFont(make_ui_font(8.5, bold=True))
        tip_url = self.engine.get("url", "")
        self.lbl_name.setToolTip(f"{self._full_name}\n{tip_url}" if tip_url else self._full_name)
        text_box.addWidget(self.lbl_name)

        self.lbl_host = QLabel(self._host_text or "custom", self)
        self.lbl_host.setFont(make_ui_font(7.0, bold=False))
        self.lbl_host.setToolTip(tip_url)
        text_box.addWidget(self.lbl_host)

        layout.addLayout(text_box, 1)

        # 类型徽标
        if self.is_gemini:
            badge_text = "AI"
        elif self.is_app:
            badge_text = "PWA"
        else:
            badge_text = "网页"
        self.lbl_badge = QLabel(badge_text, self)
        self.lbl_badge.setFixedWidth(36)
        self.lbl_badge.setAlignment(ALIGN_CENTER)
        self.lbl_badge.setFont(make_ui_font(6.8, bold=True))
        layout.addWidget(self.lbl_badge)

        # 排序按钮
        self.btn_up = QPushButton("↑", self)
        self.btn_up.setFixedSize(18, 22)
        self.btn_up.setCursor(CURSOR_POINTER)
        self.btn_up.setToolTip("上移启动顺序")
        self.btn_up.setFont(make_ui_font(8.0, bold=True))
        self.btn_up.setEnabled(can_move_up)
        self.btn_up.clicked.connect(lambda: self.move_up_clicked.emit(self.index))
        layout.addWidget(self.btn_up)

        self.btn_down = QPushButton("↓", self)
        self.btn_down.setFixedSize(18, 22)
        self.btn_down.setCursor(CURSOR_POINTER)
        self.btn_down.setToolTip("下移启动顺序")
        self.btn_down.setFont(make_ui_font(8.0, bold=True))
        self.btn_down.setEnabled(can_move_down)
        self.btn_down.clicked.connect(lambda: self.move_down_clicked.emit(self.index))
        layout.addWidget(self.btn_down)

        # 编辑与删除（Gemini 受保护，保持列宽对齐）
        if not self.is_gemini:
            self.btn_edit = QPushButton("✎", self)
            self.btn_edit.setFixedSize(21, 22)
            self.btn_edit.setCursor(CURSOR_POINTER)
            self.btn_edit.setToolTip("编辑此搜索")
            self.btn_edit.setFont(make_ui_font(8.5, bold=False))
            self.btn_edit.clicked.connect(lambda: self.edit_clicked.emit(self.index))
            layout.addWidget(self.btn_edit)

            self.btn_del = QPushButton("×", self)
            self.btn_del.setFixedSize(21, 22)
            self.btn_del.setCursor(CURSOR_POINTER)
            self.btn_del.setToolTip("删除此搜索")
            self.btn_del.setFont(make_ui_font(11.0, bold=True))
            self.btn_del.clicked.connect(lambda: self.delete_clicked.emit(self.index))
            layout.addWidget(self.btn_del)
            self.lbl_lock: QLabel | None = None
        else:
            self.btn_edit = None
            self.btn_del = None
            self.lbl_lock = QLabel("固定", self)
            self.lbl_lock.setFixedWidth(47)
            self.lbl_lock.setAlignment(ALIGN_CENTER)
            self.lbl_lock.setFont(make_ui_font(7.0, bold=True))
            self.lbl_lock.setToolTip("Gemini 项受保护，不可删除")
            layout.addWidget(self.lbl_lock)

    def _on_toggled(self, checked: bool) -> None:
        self.update_style(self.transparency)
        self.toggled_changed.emit(self.index, bool(checked))

    def set_checked_silent(self, checked: bool) -> None:
        """静默更新勾选态与行样式（不触发信号）。"""
        self.chk_enabled.blockSignals(True)
        self.chk_enabled.setChecked(bool(checked))
        self.chk_enabled.blockSignals(False)
        self.update_style(self.transparency)

    def set_move_bounds(self, can_move_up: bool, can_move_down: bool) -> None:
        self.btn_up.setEnabled(bool(can_move_up))
        self.btn_down.setEnabled(bool(can_move_down))

    def is_checked(self) -> bool:
        return bool(self.chk_enabled.isChecked())

    def mousePressEvent(self, event) -> None:
        # 点击行内空白/名称/图标区域时直接切换勾选状态，提高配置效率
        if event.button() == MOUSE_LEFT:
            child = self.childAt(event.pos())
            if child not in (self.btn_up, self.btn_down, self.btn_edit, self.btn_del, self.chk_enabled):
                self.chk_enabled.toggle()
                event.accept()
                return
        super().mousePressEvent(event)

    def resizeEvent(self, event) -> None:
        super().resizeEvent(event)
        self._refresh_elided_texts()

    def _refresh_elided_texts(self) -> None:
        elide_mode = Qt.TextElideMode.ElideRight if hasattr(Qt, "TextElideMode") else Qt.ElideRight
        avail_w = max(54, self.lbl_name.width())
        fm_name = QFontMetrics(self.lbl_name.font())
        self.lbl_name.setText(fm_name.elidedText(self._full_name, elide_mode, avail_w))

        fm_host = QFontMetrics(self.lbl_host.font())
        host_src = self._host_text or "custom"
        self.lbl_host.setText(fm_host.elidedText(host_src, elide_mode, avail_w))

    def update_style(self, transparency: int) -> None:
        self.transparency = transparency
        p = build_palette(transparency)
        checked = self.chk_enabled.isChecked()

        if checked:
            row_bg = p["row_bg"]
            border = p["row_border"]
            hover_border = p["row_gemini_hover_border"] if self.is_gemini else p["row_hover_border"]
            idx_col = p["orange"] if self.is_gemini else p["rose"]
            title_col = p["text_primary"]
            host_col = p["text_muted"]
        else:
            row_bg = p["row_off_bg"]
            border = "1px solid transparent"
            hover_border = p["row_border"]
            idx_col = p["text_dim"]
            title_col = p["text_muted"]
            host_col = p["text_dim"]

        self.setStyleSheet(f"""
            QFrame#engineRow {{
                background-color: {row_bg};
                border: {border};
                border-radius: 7px;
            }}
            QFrame#engineRow:hover {{
                background-color: {p["row_hover_bg"]};
                border: {hover_border};
            }}
        """)

        accent_hex = p["orange"] if self.is_gemini else p["rose"]
        self.chk_enabled.set_theme(accent_hex, p["chk_border"], p["chk_bg"])

        self.lbl_index.setStyleSheet(
            f"{FONT_STYLE_BASE} color: {idx_col}; background: transparent; border: none;"
        )
        self.lbl_name.setStyleSheet(
            f"{FONT_STYLE_BASE} color: {title_col}; background: transparent; border: none;"
        )
        self.lbl_host.setStyleSheet(
            f"{FONT_STYLE_BASE} color: {host_col}; background: transparent; border: none;"
        )
        self.lbl_icon.setStyleSheet("background: transparent; border: none;")

        if not checked:
            badge_variant = "neutral"
        elif self.is_gemini:
            badge_variant = "orange"
        elif self.is_app:
            badge_variant = "rose"
        else:
            badge_variant = "neutral"
        self.lbl_badge.setStyleSheet(
            build_pill_label_qss(p, variant=badge_variant, padding="1px 4px", radius=4)
        )

        btn_ghost = build_button_qss(p, variant="ghost", padding="0px", radius=4)
        self.btn_up.setStyleSheet(btn_ghost)
        self.btn_down.setStyleSheet(btn_ghost)

        if self.btn_edit is not None:
            self.btn_edit.setStyleSheet(build_button_qss(p, variant="ghost_orange", padding="0px", radius=4))
        if self.btn_del is not None:
            self.btn_del.setStyleSheet(build_button_qss(p, variant="ghost_rose", padding="0px", radius=4))
        if self.lbl_lock is not None:
            self.lbl_lock.setStyleSheet(
                build_pill_label_qss(p, variant="orange" if checked else "neutral", padding="1px 5px", radius=4)
            )