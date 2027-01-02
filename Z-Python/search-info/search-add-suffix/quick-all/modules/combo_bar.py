# -*- coding: utf-8 -*-
"""
常用 PWA 窗口组合存档快捷切换栏
支持一键切换多组不同的搜索/PWA 窗口组合，支持横向滚轮浏览、未保存差异提示与右键菜单。
"""

from __future__ import annotations

from .constants import FONT_STYLE_BASE
from .qt_compat import (
    CONTEXT_CUSTOM,
    CURSOR_POINTER,
    EV_WHEEL,
    SCROLLBAR_ALWAYS_OFF,
    SCROLLBAR_AS_NEEDED,
    SP_FIXED,
    SP_PREFERRED,
    QFrame,
    QHBoxLayout,
    QLabel,
    QMenu,
    QPushButton,
    QScrollArea,
    QTimer,
    QVBoxLayout,
    QWidget,
    Signal,
    clear_layout,
    exec_obj,
    make_ui_font,
)
from .theme import (
    build_button_qss,
    build_menu_qss,
    build_palette,
    build_pill_label_qss,
    build_scroll_area_qss,
    build_section_panel_qss,
)


class ComboBar(QFrame):
    """顶部组合存档快捷栏：一键切换、覆盖保存、另存新存档、重命名与删除。"""

    profile_selected = Signal(str)
    profile_save_clicked = Signal()
    profile_new_clicked = Signal()
    profile_edit_clicked = Signal()
    profile_delete_clicked = Signal()
    profile_context_action = Signal(str, str)  # (action, profile_id)

    def __init__(self, transparency: int = 0, parent: QWidget | None = None) -> None:
        super().__init__(parent)
        self.setObjectName("comboPanel")
        self._transparency = transparency
        self._profiles: list[dict] = []
        self._active_profile_id = ""
        self._is_dirty = False
        self._stats_text = ""
        self._pill_buttons: list[tuple[str, QPushButton]] = []
        self._active_btn: QPushButton | None = None

        self._build_ui()
        self.apply_theme(transparency)

    def _build_ui(self) -> None:
        root = QVBoxLayout(self)
        root.setContentsMargins(12, 8, 12, 8)
        root.setSpacing(6)

        # 顶行：标题 + 统计徽标 + 未保存提示 + 管理按钮
        top_row = QHBoxLayout()
        top_row.setContentsMargins(0, 0, 0, 0)
        top_row.setSpacing(7)

        self.lbl_title = QLabel("常用组合存档", self)
        self.lbl_title.setFont(make_ui_font(8.8, bold=True))
        top_row.addWidget(self.lbl_title)

        self.lbl_stats = QLabel("", self)
        self.lbl_stats.setFont(make_ui_font(7.5, bold=True))
        top_row.addWidget(self.lbl_stats)

        self.lbl_dirty = QLabel("● 当前勾选有未保存改动", self)
        self.lbl_dirty.setFont(make_ui_font(7.4, bold=True))
        self.lbl_dirty.setVisible(False)
        top_row.addWidget(self.lbl_dirty)

        top_row.addStretch(1)

        self.btn_overwrite = QPushButton("更新当前存档", self)
        self.btn_overwrite.setCursor(CURSOR_POINTER)
        self.btn_overwrite.setFont(make_ui_font(7.6, bold=True))
        self.btn_overwrite.setToolTip("将当前左侧搜索勾选状态覆盖写入选中的组合存档")
        self.btn_overwrite.clicked.connect(self.profile_save_clicked.emit)
        top_row.addWidget(self.btn_overwrite)

        self.btn_new = QPushButton("＋ 另存新组合", self)
        self.btn_new.setCursor(CURSOR_POINTER)
        self.btn_new.setFont(make_ui_font(7.6, bold=True))
        self.btn_new.setToolTip("将当前勾选状态保存为一个新的快捷组合存档")
        self.btn_new.clicked.connect(self.profile_new_clicked.emit)
        top_row.addWidget(self.btn_new)

        self.btn_edit = QPushButton("✎", self)
        self.btn_edit.setFixedSize(26, 24)
        self.btn_edit.setCursor(CURSOR_POINTER)
        self.btn_edit.setFont(make_ui_font(8.5, bold=False))
        self.btn_edit.setToolTip("编辑当前组合名称与备注")
        self.btn_edit.clicked.connect(self.profile_edit_clicked.emit)
        top_row.addWidget(self.btn_edit)

        self.btn_delete = QPushButton("×", self)
        self.btn_delete.setFixedSize(26, 24)
        self.btn_delete.setCursor(CURSOR_POINTER)
        self.btn_delete.setFont(make_ui_font(11.0, bold=True))
        self.btn_delete.setToolTip("删除当前选中的组合存档")
        self.btn_delete.clicked.connect(self.profile_delete_clicked.emit)
        top_row.addWidget(self.btn_delete)

        root.addLayout(top_row)

        # 底行：横向滚动组合按钮栏
        self.scroll_area = QScrollArea(self)
        self.scroll_area.setWidgetResizable(True)
        self.scroll_area.setVerticalScrollBarPolicy(SCROLLBAR_ALWAYS_OFF)
        self.scroll_area.setHorizontalScrollBarPolicy(SCROLLBAR_AS_NEEDED)
        self.scroll_area.setFixedHeight(38)
        self.scroll_area.viewport().installEventFilter(self)

        self.strip_widget = QWidget(self.scroll_area)
        self.strip_layout = QHBoxLayout(self.strip_widget)
        self.strip_layout.setContentsMargins(0, 1, 0, 5)
        self.strip_layout.setSpacing(6)
        self.scroll_area.setWidget(self.strip_widget)

        root.addWidget(self.scroll_area)

    def eventFilter(self, obj, event):
        # 支持鼠标滚轮在组合按钮栏上横向滚动
        if obj is self.scroll_area.viewport() and event.type() == EV_WHEEL:
            hbar = self.scroll_area.horizontalScrollBar()
            if hbar.maximum() > 0:
                delta = event.angleDelta().y()
                if delta == 0:
                    delta = event.angleDelta().x()
                if delta != 0:
                    hbar.setValue(hbar.value() - int(delta * 0.6))
                    return True
        return super().eventFilter(obj, event)

    def set_profiles(
        self,
        profiles: list[dict],
        active_profile_id: str,
        is_dirty: bool = False,
        stats_text: str = "",
    ) -> None:
        self._profiles = list(profiles)
        self._active_profile_id = str(active_profile_id or "")
        self._is_dirty = bool(is_dirty)
        self._stats_text = str(stats_text or "")

        self._rebuild_pills()
        self.apply_theme(self._transparency)

        if self._active_btn is not None:
            target = self._active_btn
            QTimer.singleShot(0, lambda btn=target: self._ensure_visible_safe(btn))

    def _ensure_visible_safe(self, btn: QPushButton) -> None:
        if btn is not self._active_btn:
            return
        try:
            self.scroll_area.ensureWidgetVisible(btn, 24, 0)
        except RuntimeError:
            pass

    def _rebuild_pills(self) -> None:
        clear_layout(self.strip_layout)
        self._pill_buttons = []
        self._active_btn = None

        for profile in self._profiles:
            pid = str(profile.get("id", ""))
            name = str(profile.get("name", "未命名组合")).strip() or "未命名组合"
            desc = str(profile.get("desc", "")).strip()
            count = len(profile.get("enabled_ids", []))
            is_active = pid == self._active_profile_id

            display = f"{name} · {count}"
            if is_active and self._is_dirty:
                display += " *"

            btn = QPushButton(display, self.strip_widget)
            btn.setCursor(CURSOR_POINTER)
            btn.setFont(make_ui_font(8.1, bold=is_active))
            btn.setSizePolicy(SP_PREFERRED, SP_FIXED)
            btn.setFixedHeight(28)
            btn.setContextMenuPolicy(CONTEXT_CUSTOM)

            tip_parts = [f"组合：{name}", f"包含：{count} 项"]
            if desc:
                tip_parts.append(f"说明：{desc}")
            if is_active and self._is_dirty:
                tip_parts.append("状态：当前勾选与该存档不一致，点击可恢复或点“更新当前存档”覆盖")
            else:
                tip_parts.append("提示：左键一键切换，右键查看更多操作")
            btn.setToolTip("\n".join(tip_parts))

            btn.clicked.connect(lambda _checked=False, target_id=pid: self.profile_selected.emit(target_id))
            btn.customContextMenuRequested.connect(
                lambda pos, target_id=pid, source_btn=btn: self._open_pill_menu(target_id, source_btn, pos)
            )

            self.strip_layout.addWidget(btn)
            self._pill_buttons.append((pid, btn))
            if is_active:
                self._active_btn = btn

        self.strip_layout.addStretch(1)

        has_active = any(str(p.get("id", "")) == self._active_profile_id for p in self._profiles)
        self.btn_overwrite.setEnabled(has_active)
        self.btn_edit.setEnabled(has_active)
        self.btn_delete.setEnabled(has_active and len(self._profiles) > 1)

    def _open_pill_menu(self, profile_id: str, source_btn: QPushButton, pos) -> None:
        p = build_palette(self._transparency)
        menu = QMenu(self)
        menu.setFont(make_ui_font(8.5, bold=False))
        menu.setStyleSheet(build_menu_qss(p))

        act_switch = menu.addAction("切换至此组合")
        act_overwrite = menu.addAction("用当前勾选覆盖此组合")
        menu.addSeparator()
        act_edit = menu.addAction("重命名 / 编辑说明")
        act_delete = menu.addAction("删除此组合存档")
        act_delete.setEnabled(len(self._profiles) > 1)

        chosen = exec_obj(menu) if False else menu.exec(source_btn.mapToGlobal(pos)) if hasattr(menu, "exec") else menu.exec_(source_btn.mapToGlobal(pos))
        if chosen == act_switch:
            self.profile_selected.emit(profile_id)
        elif chosen == act_overwrite:
            self.profile_context_action.emit("overwrite", profile_id)
        elif chosen == act_edit:
            self.profile_context_action.emit("edit", profile_id)
        elif chosen == act_delete:
            self.profile_context_action.emit("delete", profile_id)

    def apply_theme(self, transparency: int) -> None:
        self._transparency = transparency
        p = build_palette(transparency)

        self.setStyleSheet(build_section_panel_qss(p, object_name="comboPanel", radius=10))
        self.lbl_title.setStyleSheet(
            f"{FONT_STYLE_BASE} color: {p['text_primary']}; background: transparent; border: none;"
        )

        self.lbl_stats.setText(self._stats_text or f"{len(self._profiles)} 组")
        self.lbl_stats.setStyleSheet(
            build_pill_label_qss(p, variant="count", padding="2px 8px", radius=5)
        )

        self.lbl_dirty.setVisible(self._is_dirty)
        self.lbl_dirty.setStyleSheet(
            build_pill_label_qss(p, variant="orange", padding="2px 8px", radius=5)
        )

        overwrite_variant = "orange" if self._is_dirty else "neutral"
        self.btn_overwrite.setStyleSheet(
            build_button_qss(p, variant=overwrite_variant, padding="3px 10px", radius=6)
        )
        self.btn_new.setStyleSheet(
            build_button_qss(p, variant="rose", padding="3px 10px", radius=6)
        )
        self.btn_edit.setStyleSheet(
            build_button_qss(p, variant="ghost_orange", padding="0px", radius=6)
        )
        self.btn_delete.setStyleSheet(
            build_button_qss(p, variant="ghost_rose", padding="0px", radius=6)
        )

        self.scroll_area.setStyleSheet(build_scroll_area_qss(p))
        self.strip_widget.setStyleSheet("background: transparent; border: none;")

        for pid, btn in self._pill_buttons:
            variant = "tab_active" if pid == self._active_profile_id else "tab_inactive"
            btn.setStyleSheet(
                build_button_qss(p, variant=variant, padding="0px 12px", radius=14)
            )