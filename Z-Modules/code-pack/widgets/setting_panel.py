# -*- coding: utf-8 -*-
"""
可折叠 Setting 设置面板 (参考 window_list_server.py):
- 透明度滑块 (0% 白底实体 / 1%~95% 深灰黑通透玻璃) 与快捷预设
- 常用行为开关: 置顶窗口 / 自动复制文件对象 / 扫描全部文本 / 15057 通知 / 完成后询问定位 / 目录树 / 图片索引
"""

from modules.config import AppConfig, clamp_transparency
from modules.qt_compat import (
    CURSOR_POINTER,
    FOCUS_NO,
    ORIENT_HORIZONTAL,
    QCheckBox,
    QFrame,
    QHBoxLayout,
    QLabel,
    QPushButton,
    QSlider,
    QVBoxLayout,
    Signal,
    make_ui_font,
)
from modules.theme import (
    ThemeTokens,
    button_qss,
    checkbox_qss,
    pill_badge_qss,
    setting_panel_qss,
    slider_qss,
)

PRESETS = [
    ("0% 白底", 0),
    ("20%", 20),
    ("40%", 40),
    ("70%", 70),
    ("95% (最低5%)", 95),
]


class SettingPanel(QFrame):
    transparency_changed = Signal(int)
    option_changed = Signal(str, bool)

    def __init__(self, config: AppConfig, parent=None):
        super().__init__(parent)
        self.setObjectName("settingPanel")
        self.setVisible(False)
        self._transparency = clamp_transparency(config.transparency)
        self._tokens: ThemeTokens = None

        self._init_ui(config)

    def _init_ui(self, config: AppConfig) -> None:
        root = QVBoxLayout(self)
        root.setContentsMargins(12, 10, 12, 10)
        root.setSpacing(8)

        # ---- 顶部标题与当前透明度标签 ----
        top_row = QHBoxLayout()
        top_row.setContentsMargins(0, 0, 0, 0)
        top_row.setSpacing(6)

        self.title_lbl = QLabel("Setting · 透明度与偏好", self)
        self.title_lbl.setFont(make_ui_font(8.5, bold=True))

        self.opacity_lbl = QLabel("", self)
        self.opacity_lbl.setFont(make_ui_font(8, bold=True))

        top_row.addWidget(self.title_lbl)
        top_row.addStretch(1)
        top_row.addWidget(self.opacity_lbl)
        root.addLayout(top_row)

        # ---- 滑块 ----
        self.opacity_slider = QSlider(ORIENT_HORIZONTAL, self)
        self.opacity_slider.setRange(0, 95)
        self.opacity_slider.setSingleStep(1)
        self.opacity_slider.setPageStep(5)
        self.opacity_slider.setValue(self._transparency)
        self.opacity_slider.setCursor(CURSOR_POINTER)
        self.opacity_slider.setFocusPolicy(FOCUS_NO)
        self.opacity_slider.valueChanged.connect(self._on_slider_changed)
        root.addWidget(self.opacity_slider)

        # ---- 快捷透明度预设 ----
        preset_row = QHBoxLayout()
        preset_row.setContentsMargins(0, 0, 0, 0)
        preset_row.setSpacing(6)

        self.preset_buttons: list[tuple[QPushButton, int]] = []
        for label_txt, val in PRESETS:
            btn = QPushButton(label_txt, self)
            btn.setCursor(CURSOR_POINTER)
            btn.setFocusPolicy(FOCUS_NO)
            btn.setFont(make_ui_font(7.5, bold=True))
            btn.clicked.connect(lambda checked=False, v=val: self._on_preset_clicked(v))
            preset_row.addWidget(btn)
            self.preset_buttons.append((btn, val))
        root.addLayout(preset_row)

        # ---- 分隔线 ----
        self.divider = QFrame(self)
        self.divider.setFixedHeight(1)
        root.addWidget(self.divider)

        # ---- 行为开关组 (三行布局，适配最小窗口宽度) ----
        self.option_checks: dict[str, QCheckBox] = {}
        options_rows = [
            [
                ("always_on_top", "置顶窗口", "方便从资源管理器连续拖入文件/文件夹"),
                ("auto_copy_file", "自动复制 .md 文件对象", "打包完成后以 CF_HDROP 文件对象写入剪贴板"),
                ("scan_all_text", "扫描全部文本文件", "导入文件夹时收录非白名单的纯文本文件"),
            ],
            [
                ("toast_enabled", "15057 Toast 通知", "向伴随通知服务推送状态提示"),
                ("reveal_prompt", "打包后询问定位", "完成后弹窗询问是否在资源管理器选中文件"),
            ],
            [
                ("include_dir_tree", "生成目录树", "在 Markdown 开头生成混合目录树（代码与 [IMG] 图片）"),
                ("include_image_index", "生成图片索引", "扫描并独立列出图片索引表（含 .svg，仅索引不打包内容）"),
            ],
        ]

        for row_defs in options_rows:
            opts_row = QHBoxLayout()
            opts_row.setContentsMargins(0, 0, 0, 0)
            opts_row.setSpacing(16)
            for field_name, label, tip in row_defs:
                chk = QCheckBox(label, self)
                chk.setCursor(CURSOR_POINTER)
                chk.setFocusPolicy(FOCUS_NO)
                chk.setFont(make_ui_font(8, bold=False))
                chk.setToolTip(tip)
                chk.setChecked(bool(getattr(config, field_name, False)))
                chk.toggled.connect(lambda state, key=field_name: self.option_changed.emit(key, bool(state)))
                opts_row.addWidget(chk)
                self.option_checks[field_name] = chk
            opts_row.addStretch(1)
            root.addLayout(opts_row)

        self._update_opacity_label()

    def _update_opacity_label(self) -> None:
        t = self._transparency
        if t == 0:
            self.opacity_lbl.setText("0% (白底)")
        elif t == 95:
            self.opacity_lbl.setText("95% (最低5%可见)")
        else:
            self.opacity_lbl.setText(f"{t}% (可见{100 - t}%)")

    def _on_slider_changed(self, value: int) -> None:
        self._transparency = clamp_transparency(value)
        self._update_opacity_label()
        self.transparency_changed.emit(self._transparency)

    def _on_preset_clicked(self, value: int) -> None:
        clamped = clamp_transparency(value)
        if self.opacity_slider.value() != clamped:
            self.opacity_slider.setValue(clamped)
        else:
            self._transparency = clamped
            self._update_opacity_label()
            self.transparency_changed.emit(clamped)

    def set_transparency(self, value: int, emit_signal: bool = False) -> None:
        clamped = clamp_transparency(value)
        self._transparency = clamped
        self.opacity_slider.blockSignals(True)
        self.opacity_slider.setValue(clamped)
        self.opacity_slider.blockSignals(False)
        self._update_opacity_label()
        if self._tokens is not None:
            self._refresh_preset_styles(self._tokens)
        if emit_signal:
            self.transparency_changed.emit(clamped)

    def sync_from_config(self, config: AppConfig) -> None:
        self.set_transparency(config.transparency, emit_signal=False)
        for key, chk in self.option_checks.items():
            chk.blockSignals(True)
            chk.setChecked(bool(getattr(config, key, False)))
            chk.blockSignals(False)

    def _refresh_preset_styles(self, tokens: ThemeTokens) -> None:
        for btn, p_val in self.preset_buttons:
            variant = "primary_rose" if p_val == self._transparency else "neutral"
            btn.setStyleSheet(button_qss(tokens, variant=variant, padding="3px 8px", radius=5))

    def apply_theme(self, tokens: ThemeTokens) -> None:
        self._tokens = tokens
        self.setStyleSheet(setting_panel_qss(tokens))
        self.title_lbl.setStyleSheet(f"color: {tokens.text_primary}; background: transparent; border: none;")
        self.opacity_lbl.setStyleSheet(pill_badge_qss(tokens, variant="rose"))
        self.opacity_slider.setStyleSheet(slider_qss(tokens))
        self.divider.setStyleSheet(f"background-color: {tokens.divider}; border: none;")
        self._refresh_preset_styles(tokens)

        chk_style = checkbox_qss(tokens)
        for chk in self.option_checks.values():
            chk.setStyleSheet(chk_style)