# -*- coding: utf-8 -*-
"""
可折叠外观与窗口设置面板（参考 window_list_server.py 的 setting_panel）
支持 0%~95% 透明度滑块、快捷预设按钮、窗口置顶开关与重置窗口尺寸。
"""

from __future__ import annotations

from .constants import (
    DEFAULT_TRANSPARENCY,
    FONT_STYLE_BASE,
    MAX_TRANSPARENCY,
    MIN_TRANSPARENCY,
    TRANSPARENCY_PRESETS,
    clamp_transparency,
)
from .qt_compat import (
    CURSOR_POINTER,
    ORIENT_HORIZONTAL,
    QFrame,
    QHBoxLayout,
    QLabel,
    QPushButton,
    QSlider,
    QVBoxLayout,
    QWidget,
    Signal,
    make_ui_font,
)
from .theme import (
    build_button_qss,
    build_palette,
    build_pill_label_qss,
    build_setting_panel_qss,
    build_slider_qss,
    format_transparency_label,
)


class SettingPanel(QFrame):
    """可折叠 Setting 面板：控制主窗口透明度、置顶与尺寸重置。"""

    transparency_changed = Signal(int)
    always_on_top_toggled = Signal(bool)
    reset_window_size_clicked = Signal()

    def __init__(
        self,
        initial_transparency: int = DEFAULT_TRANSPARENCY,
        always_on_top: bool = False,
        parent: QWidget | None = None,
    ) -> None:
        super().__init__(parent)
        self.setObjectName("settingPanel")
        self._transparency = clamp_transparency(initial_transparency)
        self._always_on_top = bool(always_on_top)
        self.preset_buttons: list[tuple[QPushButton, int]] = []

        self._build_ui()
        self.apply_theme(self._transparency)

    def _build_ui(self) -> None:
        layout = QVBoxLayout(self)
        layout.setContentsMargins(12, 9, 12, 9)
        layout.setSpacing(7)

        # 顶行：标题 + 实时数值徽标 + 右侧快捷开关
        top_row = QHBoxLayout()
        top_row.setContentsMargins(0, 0, 0, 0)
        top_row.setSpacing(8)

        self.lbl_title = QLabel("Setting · 透明度与窗口", self)
        self.lbl_title.setFont(make_ui_font(8.5, bold=True))
        top_row.addWidget(self.lbl_title)

        self.lbl_value = QLabel(format_transparency_label(self._transparency), self)
        self.lbl_value.setFont(make_ui_font(7.8, bold=True))
        top_row.addWidget(self.lbl_value)

        top_row.addStretch(1)

        self.btn_topmost = QPushButton(self)
        self.btn_topmost.setCursor(CURSOR_POINTER)
        self.btn_topmost.setFont(make_ui_font(7.6, bold=True))
        self.btn_topmost.setToolTip("切换窗口是否保持在最前")
        self.btn_topmost.clicked.connect(self._on_topmost_clicked)
        top_row.addWidget(self.btn_topmost)

        self.btn_reset_size = QPushButton("重置窗口大小", self)
        self.btn_reset_size.setCursor(CURSOR_POINTER)
        self.btn_reset_size.setFont(make_ui_font(7.6, bold=True))
        self.btn_reset_size.setToolTip("恢复默认面板宽高")
        self.btn_reset_size.clicked.connect(self.reset_window_size_clicked.emit)
        top_row.addWidget(self.btn_reset_size)

        layout.addLayout(top_row)

        # 滑块行 + 快捷预设
        slider_row = QHBoxLayout()
        slider_row.setContentsMargins(0, 0, 0, 0)
        slider_row.setSpacing(10)

        self.slider = QSlider(ORIENT_HORIZONTAL, self)
        self.slider.setRange(MIN_TRANSPARENCY, MAX_TRANSPARENCY)
        self.slider.setSingleStep(1)
        self.slider.setPageStep(5)
        self.slider.setValue(self._transparency)
        self.slider.setCursor(CURSOR_POINTER)
        self.slider.valueChanged.connect(self._on_slider_changed)
        slider_row.addWidget(self.slider, 2)

        preset_box = QHBoxLayout()
        preset_box.setContentsMargins(0, 0, 0, 0)
        preset_box.setSpacing(5)
        for label_txt, val in TRANSPARENCY_PRESETS:
            btn = QPushButton(label_txt, self)
            btn.setCursor(CURSOR_POINTER)
            btn.setFont(make_ui_font(7.4, bold=True))
            btn.clicked.connect(lambda _checked=False, v=val: self._on_preset_clicked(v))
            preset_box.addWidget(btn)
            self.preset_buttons.append((btn, val))
        slider_row.addLayout(preset_box, 1)

        layout.addLayout(slider_row)

        # 底部提示
        self.lbl_hint = QLabel(
            "0% 为纯白实体底色，1%~95% 为深黑灰通透玻璃  ·  快捷键: Ctrl+S 保存配置 / Esc 收起本面板",
            self,
        )
        self.lbl_hint.setFont(make_ui_font(7.2, bold=False))
        layout.addWidget(self.lbl_hint)

    def _on_slider_changed(self, value: int) -> None:
        clamped = clamp_transparency(value)
        self._transparency = clamped
        self.apply_theme(clamped)
        self.transparency_changed.emit(clamped)

    def _on_preset_clicked(self, value: int) -> None:
        clamped = clamp_transparency(value)
        if self.slider.value() != clamped:
            self.slider.setValue(clamped)
        else:
            self._transparency = clamped
            self.apply_theme(clamped)
            self.transparency_changed.emit(clamped)

    def _on_topmost_clicked(self) -> None:
        self._always_on_top = not self._always_on_top
        self._update_topmost_button(build_palette(self._transparency))
        self.always_on_top_toggled.emit(self._always_on_top)

    def set_transparency(self, value: int, emit_signal: bool = False) -> None:
        clamped = clamp_transparency(value)
        self._transparency = clamped
        self.slider.blockSignals(True)
        self.slider.setValue(clamped)
        self.slider.blockSignals(False)
        self.apply_theme(clamped)
        if emit_signal:
            self.transparency_changed.emit(clamped)

    def set_always_on_top(self, enabled: bool) -> None:
        self._always_on_top = bool(enabled)
        self._update_topmost_button(build_palette(self._transparency))

    def _update_topmost_button(self, p: dict) -> None:
        if self._always_on_top:
            self.btn_topmost.setText("置顶: 开")
            self.btn_topmost.setStyleSheet(build_button_qss(p, variant="orange", padding="3px 9px", radius=5))
        else:
            self.btn_topmost.setText("置顶: 关")
            self.btn_topmost.setStyleSheet(build_button_qss(p, variant="neutral", padding="3px 9px", radius=5))

    def apply_theme(self, transparency: int) -> None:
        t = clamp_transparency(transparency)
        self._transparency = t
        p = build_palette(t)

        self.setStyleSheet(build_setting_panel_qss(p))
        self.lbl_title.setStyleSheet(
            f"{FONT_STYLE_BASE} color: {p['text_primary']}; background: transparent; border: none;"
        )
        self.lbl_value.setText(format_transparency_label(t))
        self.lbl_value.setStyleSheet(
            build_pill_label_qss(p, variant="rose", padding="2px 7px", radius=5)
        )
        self.lbl_hint.setStyleSheet(
            f"{FONT_STYLE_BASE} color: {p['text_muted']}; background: transparent; border: none;"
        )
        self.slider.setStyleSheet(build_slider_qss(p))
        self.btn_reset_size.setStyleSheet(
            build_button_qss(p, variant="neutral", padding="3px 9px", radius=5)
        )
        self._update_topmost_button(p)

        for btn, preset_val in self.preset_buttons:
            variant = "rose_solid" if preset_val == t else "neutral"
            btn.setStyleSheet(build_button_qss(p, variant=variant, padding="3px 8px", radius=5))