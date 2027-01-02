# -*- coding: utf-8 -*-
"""
无边框主题弹窗集合：
- EngineEditDialog: 添加 / 编辑常用搜索引擎（含图标实时预览）
- ProfileEditDialog: 新建 / 重命名常用 PWA 窗口组合存档
"""

from __future__ import annotations

from .constants import ICON_SEARCH_DIRS, KNOWN_ICONS, FONT_STYLE_BASE
from .qt_compat import (
    ALIGN_CENTER,
    ASPECT_KEEP,
    CURSOR_POINTER,
    CURSOR_SIZEALL,
    FLAG_FRAMELESS_DIALOG,
    MOUSE_LEFT,
    TRANSFORM_SMOOTH,
    WA_TRANSLUCENT,
    QCheckBox,
    QColor,
    QComboBox,
    QDialog,
    QGraphicsDropShadowEffect,
    QHBoxLayout,
    QLabel,
    QLineEdit,
    QMessageBox,
    QPixmap,
    QPushButton,
    QVBoxLayout,
    QWidget,
    global_pos_from_event,
    make_ui_font,
)
from .storage import find_icon_path
from .theme import (
    build_button_qss,
    build_combo_box_qss,
    build_dialog_palette,
    build_line_edit_qss,
    build_main_card_qss,
    build_pill_label_qss,
)

_IMAGE_EXTS = {".png", ".jpg", ".jpeg", ".ico", ".bmp", ".webp"}


def _discover_available_icons(current_icon: str = "") -> list[str]:
    """合并预置图标与资源目录中实际存在的图片文件名。"""
    items: list[str] = []
    seen: set[str] = set()

    def _add(name: str) -> None:
        cleaned = str(name or "").strip()
        if not cleaned:
            return
        key = cleaned.lower()
        if key not in seen:
            seen.add(key)
            items.append(cleaned)

    for ic in KNOWN_ICONS:
        _add(ic)

    for folder in ICON_SEARCH_DIRS:
        if not folder.exists() or not folder.is_dir():
            continue
        try:
            for entry in sorted(folder.iterdir()):
                if entry.is_file() and entry.suffix.lower() in _IMAGE_EXTS:
                    _add(entry.name)
        except OSError:
            continue

    if current_icon:
        _add(current_icon)
    return items


class BaseThemedDialog(QDialog):
    """无边框圆角可拖拽弹窗基类，与主窗口深浅主题极性一致。"""

    def __init__(
        self,
        title: str,
        subtitle: str = "",
        parent: QWidget | None = None,
        transparency: int = 0,
        width: int = 470,
    ) -> None:
        super().__init__(parent)
        self.setWindowFlags(FLAG_FRAMELESS_DIALOG)
        self.setAttribute(WA_TRANSLUCENT)
        self.setModal(True)
        self.setMinimumWidth(width)

        self._palette = build_dialog_palette(transparency)
        self._is_dragging = False
        self._drag_offset = None

        outer = QVBoxLayout(self)
        outer.setContentsMargins(12, 12, 12, 12)

        self.card = QWidget(self)
        self.card.setObjectName("dialogCard")

        self.shadow = QGraphicsDropShadowEffect(self)
        self.shadow.setBlurRadius(24)
        self.shadow.setOffset(0, 6)
        self.shadow.setColor(QColor(24, 24, 27, 56))
        self.shadow.setEnabled(not self._palette["is_dark"])
        self.card.setGraphicsEffect(self.shadow)

        self.card_layout = QVBoxLayout(self.card)
        self.card_layout.setContentsMargins(18, 14, 18, 16)
        self.card_layout.setSpacing(12)

        # 可拖拽标题栏
        self.header_bar = QWidget(self.card)
        self.header_bar.setCursor(CURSOR_SIZEALL)
        header = QHBoxLayout(self.header_bar)
        header.setContentsMargins(0, 0, 0, 0)
        header.setSpacing(8)

        title_col = QVBoxLayout()
        title_col.setContentsMargins(0, 0, 0, 0)
        title_col.setSpacing(2)

        self.lbl_title = QLabel(title, self.header_bar)
        self.lbl_title.setFont(make_ui_font(10.5, bold=True))
        title_col.addWidget(self.lbl_title)

        self.lbl_subtitle = QLabel(subtitle, self.header_bar)
        self.lbl_subtitle.setFont(make_ui_font(7.8, bold=False))
        self.lbl_subtitle.setVisible(bool(subtitle))
        title_col.addWidget(self.lbl_subtitle)

        header.addLayout(title_col, 1)

        self.btn_close = QPushButton("×", self.header_bar)
        self.btn_close.setFixedSize(28, 28)
        self.btn_close.setCursor(CURSOR_POINTER)
        self.btn_close.setFont(make_ui_font(13, bold=True))
        self.btn_close.clicked.connect(self.reject)
        header.addWidget(self.btn_close)

        self.card_layout.addWidget(self.header_bar)

        # 正文容器
        self.body_layout = QVBoxLayout()
        self.body_layout.setContentsMargins(0, 0, 0, 0)
        self.body_layout.setSpacing(10)
        self.card_layout.addLayout(self.body_layout)

        # 底部操作按钮容器
        self.footer_layout = QHBoxLayout()
        self.footer_layout.setContentsMargins(0, 4, 0, 0)
        self.footer_layout.setSpacing(8)
        self.footer_layout.addStretch(1)
        self.card_layout.addLayout(self.footer_layout)

        outer.addWidget(self.card)
        self._apply_base_styles()

    def _apply_base_styles(self) -> None:
        p = self._palette
        self.card.setStyleSheet(build_main_card_qss(p, object_name="dialogCard", radius=12))
        self.lbl_title.setStyleSheet(
            f"{FONT_STYLE_BASE} color: {p['text_primary']}; background: transparent; border: none;"
        )
        self.lbl_subtitle.setStyleSheet(
            f"{FONT_STYLE_BASE} color: {p['text_muted']}; background: transparent; border: none;"
        )
        self.btn_close.setStyleSheet(build_button_qss(p, variant="ghost_rose", padding="0px", radius=6))

    def make_field_label(self, text: str) -> QLabel:
        p = self._palette
        lbl = QLabel(text, self.card)
        lbl.setFont(make_ui_font(8.5, bold=True))
        lbl.setStyleSheet(
            f"{FONT_STYLE_BASE} color: {p['text_secondary']}; background: transparent; border: none;"
        )
        return lbl

    def add_footer_buttons(self, ok_text: str, cancel_text: str = "取消") -> tuple[QPushButton, QPushButton]:
        p = self._palette
        btn_cancel = QPushButton(cancel_text, self.card)
        btn_cancel.setCursor(CURSOR_POINTER)
        btn_cancel.setFont(make_ui_font(8.5, bold=True))
        btn_cancel.setStyleSheet(build_button_qss(p, variant="neutral", padding="6px 16px", radius=7))
        btn_cancel.clicked.connect(self.reject)

        btn_ok = QPushButton(ok_text, self.card)
        btn_ok.setCursor(CURSOR_POINTER)
        btn_ok.setFont(make_ui_font(8.5, bold=True))
        btn_ok.setStyleSheet(build_button_qss(p, variant="rose_solid", padding="6px 18px", radius=7))
        btn_ok.clicked.connect(self.on_accept)

        self.footer_layout.addWidget(btn_cancel)
        self.footer_layout.addWidget(btn_ok)
        return btn_cancel, btn_ok

    def on_accept(self) -> None:
        self.accept()

    def mousePressEvent(self, event) -> None:
        if event.button() == MOUSE_LEFT:
            local_pos = event.pos()
            child = self.childAt(local_pos)
            if child in (self.header_bar, self.lbl_title, self.lbl_subtitle):
                self._is_dragging = True
                self._drag_offset = global_pos_from_event(event) - self.frameGeometry().topLeft()
                event.accept()
                return
        super().mousePressEvent(event)

    def mouseMoveEvent(self, event) -> None:
        if self._is_dragging and self._drag_offset is not None:
            self.move(global_pos_from_event(event) - self._drag_offset)
            event.accept()
            return
        super().mouseMoveEvent(event)

    def mouseReleaseEvent(self, event) -> None:
        if event.button() == MOUSE_LEFT and self._is_dragging:
            self._is_dragging = False
            self._drag_offset = None
            event.accept()
            return
        super().mouseReleaseEvent(event)


class EngineEditDialog(BaseThemedDialog):
    """添加或编辑常用搜索条目。"""

    def __init__(
        self,
        parent: QWidget | None = None,
        engine: dict | None = None,
        transparency: int = 0,
    ) -> None:
        self.engine = dict(engine) if engine else {}
        is_edit = bool(engine)
        super().__init__(
            title="编辑常用搜索" if is_edit else "添加常用搜索",
            subtitle="配置搜索名称、{q} 关键词占位网址与打开方式",
            parent=parent,
            transparency=transparency,
            width=490,
        )
        self._build_form()
        self.add_footer_buttons("保存修改" if is_edit else "添加搜索")
        self.resize(500, 340)

    def _build_form(self) -> None:
        p = self._palette

        # 名称
        self.body_layout.addWidget(self.make_field_label("搜索名称"))
        self.edt_name = QLineEdit(self.engine.get("name", ""), self.card)
        self.edt_name.setFont(make_ui_font(9, bold=False))
        self.edt_name.setPlaceholderText("例如: 百度搜索 / V2EX")
        self.edt_name.setStyleSheet(build_line_edit_qss(p, padding="7px 10px"))
        self.body_layout.addWidget(self.edt_name)

        # URL
        self.body_layout.addWidget(self.make_field_label("搜索网址（使用 {q} 作为关键词占位符）"))
        self.edt_url = QLineEdit(self.engine.get("url", ""), self.card)
        self.edt_url.setFont(make_ui_font(8.8, bold=False))
        self.edt_url.setPlaceholderText("例如: https://www.baidu.com/s?wd={q}")
        self.edt_url.setStyleSheet(build_line_edit_qss(p, padding="7px 10px"))
        self.body_layout.addWidget(self.edt_url)

        # 打开方式
        self.body_layout.addWidget(self.make_field_label("打开方式"))
        self.combo_type = QComboBox(self.card)
        self.combo_type.setFont(make_ui_font(8.8, bold=False))
        self.combo_type.setCursor(CURSOR_POINTER)
        self.combo_type.addItem("独立 PWA / 应用窗口 (--app)", True)
        self.combo_type.addItem("常规网页标签 / 窗口", False)
        if not self.engine.get("app", True):
            self.combo_type.setCurrentIndex(1)
        self.combo_type.setStyleSheet(build_combo_box_qss(p))
        self.body_layout.addWidget(self.combo_type)

        # 图标选择与实时预览
        self.body_layout.addWidget(self.make_field_label("关联图标文件名"))
        icon_row = QHBoxLayout()
        icon_row.setSpacing(8)

        self.lbl_icon_preview = QLabel(self.card)
        self.lbl_icon_preview.setFixedSize(32, 32)
        self.lbl_icon_preview.setAlignment(ALIGN_CENTER)
        self.lbl_icon_preview.setStyleSheet(
            f"background-color: {p['ctrl_bg']}; border-radius: 7px; border: none;"
        )
        icon_row.addWidget(self.lbl_icon_preview)

        self.combo_icon = QComboBox(self.card)
        self.combo_icon.setEditable(True)
        self.combo_icon.setFont(make_ui_font(8.8, bold=False))
        self.combo_icon.setStyleSheet(build_combo_box_qss(p))
        cur_icon = str(self.engine.get("icon", "search.png") or "search.png")
        for ic in _discover_available_icons(cur_icon):
            self.combo_icon.addItem(ic)
        self.combo_icon.setEditText(cur_icon)
        self.combo_icon.editTextChanged.connect(self._update_icon_preview)
        icon_row.addWidget(self.combo_icon, 1)

        self.body_layout.addLayout(icon_row)
        self._update_icon_preview(cur_icon)

        self.edt_name.setFocus()

    def _update_icon_preview(self, icon_name: str) -> None:
        path = find_icon_path(icon_name)
        if path:
            pix = QPixmap(path)
            if not pix.isNull():
                scaled = pix.scaled(22, 22, ASPECT_KEEP, TRANSFORM_SMOOTH)
                self.lbl_icon_preview.setPixmap(scaled)
                self.lbl_icon_preview.setToolTip(path)
                return
        self.lbl_icon_preview.clear()
        self.lbl_icon_preview.setText("🔍")
        self.lbl_icon_preview.setToolTip("未找到对应图标文件，将使用默认图标")

    def on_accept(self) -> None:
        name = self.edt_name.text().strip()
        url = self.edt_url.text().strip()
        if not name:
            QMessageBox.warning(self, "提示", "请输入搜索名称。")
            self.edt_name.setFocus()
            return
        if not url:
            QMessageBox.warning(self, "提示", "请输入搜索网址 URL。")
            self.edt_url.setFocus()
            return

        lower_url = url.lower()
        if not (lower_url.startswith("http://") or lower_url.startswith("https://")):
            ans = QMessageBox.question(
                self,
                "网址协议提示",
                "网址未以 http:// 或 https:// 开头，仍要保存吗？",
            )
            yes_val = QMessageBox.StandardButton.Yes if hasattr(QMessageBox, "StandardButton") else QMessageBox.Yes
            if ans != yes_val:
                self.edt_url.setFocus()
                return

        if "{q}" not in url and not self.engine.get("is_gemini", False):
            ans = QMessageBox.question(
                self,
                "占位符提示",
                "网址中未包含 {q} 关键词占位符，仍要保存吗？",
            )
            yes_val = QMessageBox.StandardButton.Yes if hasattr(QMessageBox, "StandardButton") else QMessageBox.Yes
            if ans != yes_val:
                self.edt_url.setFocus()
                return

        self.accept()

    def get_data(self) -> dict:
        return {
            "name": self.edt_name.text().strip(),
            "url": self.edt_url.text().strip(),
            "app": bool(self.combo_type.currentData()),
            "icon": self.combo_icon.currentText().strip() or "search.png",
        }


class ProfileEditDialog(BaseThemedDialog):
    """新建或编辑常用 PWA 窗口组合存档弹窗。"""

    def __init__(
        self,
        parent: QWidget | None = None,
        profile: dict | None = None,
        stats_text: str = "",
        transparency: int = 0,
    ) -> None:
        self.profile = dict(profile) if profile else {}
        self.is_edit = bool(profile)
        self._stats_text = stats_text

        super().__init__(
            title="编辑组合存档" if self.is_edit else "保存为新组合存档",
            subtitle="一键切换不同场景下的 PWA 与网页窗口集合",
            parent=parent,
            transparency=transparency,
            width=430,
        )
        self._build_form()
        self.add_footer_buttons("保存修改" if self.is_edit else "创建存档")
        self.resize(440, 270 if self.is_edit else 245)

    def _build_form(self) -> None:
        p = self._palette

        if self._stats_text:
            badge = QLabel(self._stats_text, self.card)
            badge.setFont(make_ui_font(8, bold=True))
            badge.setStyleSheet(build_pill_label_qss(p, variant="orange", padding="4px 9px", radius=6))
            self.body_layout.addWidget(badge)

        self.body_layout.addWidget(self.make_field_label("组合名称"))
        self.edt_name = QLineEdit(self.profile.get("name", ""), self.card)
        self.edt_name.setFont(make_ui_font(9, bold=False))
        self.edt_name.setPlaceholderText("例如: 开发排查组 / 晚间资讯组")
        self.edt_name.setStyleSheet(build_line_edit_qss(p, padding="7px 10px"))
        self.edt_name.returnPressed.connect(self.on_accept)
        self.body_layout.addWidget(self.edt_name)

        self.body_layout.addWidget(self.make_field_label("备注说明（可选）"))
        self.edt_desc = QLineEdit(self.profile.get("desc", ""), self.card)
        self.edt_desc.setFont(make_ui_font(8.5, bold=False))
        self.edt_desc.setPlaceholderText("例如: 查源码、看文档、排除干扰")
        self.edt_desc.setStyleSheet(build_line_edit_qss(p, padding="7px 10px"))
        self.edt_desc.returnPressed.connect(self.on_accept)
        self.body_layout.addWidget(self.edt_desc)

        self.chk_update_items: QCheckBox | None = None
        if self.is_edit:
            self.chk_update_items = QCheckBox("同时用当前勾选列表覆盖此存档的窗口组合", self.card)
            self.chk_update_items.setFont(make_ui_font(8, bold=False))
            self.chk_update_items.setChecked(False)
            self.chk_update_items.setStyleSheet(
                f"{FONT_STYLE_BASE} color: {p['text_secondary']}; spacing: 6px;"
            )
            self.body_layout.addWidget(self.chk_update_items)

        self.edt_name.setFocus()
        self.edt_name.selectAll()

    def on_accept(self) -> None:
        if not self.edt_name.text().strip():
            QMessageBox.warning(self, "提示", "请输入组合存档名称。")
            self.edt_name.setFocus()
            return
        self.accept()

    def get_data(self) -> dict:
        return {
            "name": self.edt_name.text().strip(),
            "desc": self.edt_desc.text().strip(),
            "update_items": bool(self.chk_update_items.isChecked()) if self.chk_update_items else True,
        }