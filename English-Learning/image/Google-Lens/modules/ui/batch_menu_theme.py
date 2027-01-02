# -*- coding: utf-8 -*-
"""
UI builder, QSS theme engine, count-pill styler, and quick location switch
menu for BatchLensMenuDialog.
"""

from __future__ import annotations

import os
from pathlib import Path

from ..config_store import (
    log,
    clamp_transparency,
    load_max_images_per_md,
    load_custom_folder_name,
    load_recent_capture_dirs,
    count_images_in_archive,
    get_active_capture_status,
    list_archive_folders_in_root,
)
from ..qt_compat import (
    QPoint,
    QMenu,
    QWidget,
    QVBoxLayout,
    QHBoxLayout,
    QLabel,
    QPushButton,
    QGraphicsDropShadowEffect,
    QSlider,
    QFrame,
    QSpinBox,
    QLineEdit,
    QColor,
    QKeySequence,
    QShortcut,
    CURSOR_POINTER,
    CURSOR_SIZEALL,
    ORIENT_HORIZONTAL,
    FONT_STYLE_BASE,
    PALETTE_BLACK,
    PALETTE_BLACK_SUB,
    PALETTE_ROSE,
    PALETTE_ROSE_LIGHT,
    PALETTE_ROSE_DEEP,
    PALETTE_ORANGE,
    PALETTE_ORANGE_LIGHT,
    PALETTE_ORANGE_DEEP,
    make_ui_font,
)


def _pill_btn_qss(
    bg: str,
    fg: str,
    hv_bg: str,
    hv_fg: str,
    padding: str = "2px 7px",
    radius: int = 5,
) -> str:
    return f"""
        QPushButton {{
            {FONT_STYLE_BASE}
            background-color: {bg};
            color: {fg};
            border: none;
            border-radius: {radius}px;
            padding: {padding};
        }}
        QPushButton:hover {{
            background-color: {hv_bg};
            color: {hv_fg};
        }}
    """


def build_batch_menu_ui(d):
    """Construct all widgets, layouts, and signals for BatchLensMenuDialog."""
    d.layout_outer = QVBoxLayout(d)
    d.layout_outer.setContentsMargins(12, 12, 12, 12)

    d.card = QWidget(d)
    d.card.setObjectName("menuCard")
    d.card.setMouseTracking(True)

    d.shadow = QGraphicsDropShadowEffect(d)
    d.shadow.setBlurRadius(26)
    d.shadow.setColor(QColor(24, 24, 27, 48))
    d.shadow.setOffset(0, 6)
    d.card.setGraphicsEffect(d.shadow)

    d.card_layout = QVBoxLayout(d.card)
    d.card_layout.setContentsMargins(14, 12, 14, 12)
    d.card_layout.setSpacing(7)

    # --- Draggable Header Bar ---
    d.header_bar = QWidget(d.card)
    d.header_bar.setCursor(CURSOR_SIZEALL)
    hdr = QHBoxLayout(d.header_bar)
    hdr.setContentsMargins(2, 0, 2, 0)
    hdr.setSpacing(6)

    d.badge_lbl = QLabel("Google Lens", d.header_bar)
    d.badge_lbl.setFont(make_ui_font(8.5, bold=True))

    d.dir_label = QLabel("Pictures", d.header_bar)
    d.dir_label.setFont(make_ui_font(8, bold=False))

    d.setting_btn = QPushButton("setting", d.header_bar)
    d.setting_btn.setCursor(CURSOR_POINTER)
    d.setting_btn.setToolTip("Setting (透明度 / 上限 / 保存目录与命名 / 还原默认)")
    d.setting_btn.setFont(make_ui_font(8, bold=True))
    d.setting_btn.clicked.connect(d.toggle_setting_panel)

    d.close_x_btn = QPushButton("×", d.header_bar)
    d.close_x_btn.setFixedSize(24, 24)
    d.close_x_btn.setCursor(CURSOR_POINTER)
    d.close_x_btn.setToolTip("Close (Esc)")
    d.close_x_btn.setFont(make_ui_font(12, bold=True))
    d.close_x_btn.clicked.connect(d.hide)

    hdr.addWidget(d.badge_lbl)
    hdr.addWidget(d.dir_label)
    hdr.addStretch(1)
    hdr.addWidget(d.setting_btn)
    hdr.addWidget(d.close_x_btn)
    d.card_layout.addWidget(d.header_bar)

    # --- Collapsible Setting Panel ---
    d.setting_panel = QFrame(d.card)
    d.setting_panel.setObjectName("settingPanel")
    d.setting_panel.setFixedWidth(d.CARD_BTN_WIDTH)
    d.setting_panel.setVisible(False)
    cp = QVBoxLayout(d.setting_panel)
    cp.setContentsMargins(10, 8, 10, 9)
    cp.setSpacing(6)

    # 1) Opacity Controls
    cp_top = QHBoxLayout()
    cp_top.setContentsMargins(0, 0, 0, 0)
    cp_top.setSpacing(6)
    d.cp_title_lbl = QLabel("Setting · 透明度", d.setting_panel)
    d.cp_title_lbl.setFont(make_ui_font(8, bold=True))
    d.opacity_val_lbl = QLabel("", d.setting_panel)
    d.opacity_val_lbl.setFont(make_ui_font(8, bold=True))
    cp_top.addWidget(d.cp_title_lbl)
    cp_top.addStretch(1)
    cp_top.addWidget(d.opacity_val_lbl)
    cp.addLayout(cp_top)

    d.opacity_slider = QSlider(ORIENT_HORIZONTAL, d.setting_panel)
    d.opacity_slider.setRange(0, 95)
    d.opacity_slider.setSingleStep(1)
    d.opacity_slider.setPageStep(5)
    d.opacity_slider.setValue(d.transparency)
    d.opacity_slider.setCursor(CURSOR_POINTER)
    d.opacity_slider.valueChanged.connect(d.on_opacity_slider_changed)
    cp.addWidget(d.opacity_slider)

    preset_row = QHBoxLayout()
    preset_row.setContentsMargins(0, 0, 0, 0)
    preset_row.setSpacing(4)
    d.preset_buttons = []
    for label_txt, preset_val in (("0%白", 0), ("20%", 20), ("40%", 40), ("70%", 70), ("95%", 95)):
        btn = QPushButton(label_txt, d.setting_panel)
        btn.setCursor(CURSOR_POINTER)
        btn.setFont(make_ui_font(7.5, bold=True))
        btn.clicked.connect(lambda checked=False, v=preset_val: d.set_transparency_from_preset(v))
        preset_row.addWidget(btn)
        d.preset_buttons.append((btn, preset_val))
    cp.addLayout(preset_row)

    d.cp_divider = QFrame(d.setting_panel)
    d.cp_divider.setFixedHeight(1)
    cp.addWidget(d.cp_divider)

    # 2) Max Images Per Folder Controls
    limit_top = QHBoxLayout()
    limit_top.setContentsMargins(0, 0, 0, 0)
    limit_top.setSpacing(6)
    d.limit_title_lbl = QLabel("单文件夹图片上限", d.setting_panel)
    d.limit_title_lbl.setFont(make_ui_font(8, bold=True))
    d.limit_val_lbl = QLabel("", d.setting_panel)
    d.limit_val_lbl.setFont(make_ui_font(8, bold=True))
    limit_top.addWidget(d.limit_title_lbl)
    limit_top.addStretch(1)
    limit_top.addWidget(d.limit_val_lbl)
    cp.addLayout(limit_top)

    limit_row = QHBoxLayout()
    limit_row.setContentsMargins(0, 0, 0, 0)
    limit_row.setSpacing(4)
    d.max_img_spin = QSpinBox(d.setting_panel)
    d.max_img_spin.setRange(1, 9999)
    d.max_img_spin.setSingleStep(5)
    d.max_img_spin.setSuffix(" 张")
    d.max_img_spin.setValue(d.max_images_per_md)
    d.max_img_spin.setFont(make_ui_font(8, bold=True))
    d.max_img_spin.setFixedWidth(84)
    d.max_img_spin.valueChanged.connect(d.on_max_images_changed)
    limit_row.addWidget(d.max_img_spin)

    d.limit_preset_buttons = []
    for count_val in (20, 50, 100, 200):
        l_btn = QPushButton(f"{count_val}", d.setting_panel)
        l_btn.setCursor(CURSOR_POINTER)
        l_btn.setFont(make_ui_font(7.5, bold=True))
        l_btn.clicked.connect(lambda checked=False, v=count_val: d.set_max_images_from_preset(v))
        limit_row.addWidget(l_btn)
        d.limit_preset_buttons.append((l_btn, count_val))
    cp.addLayout(limit_row)

    d.cp_divider2 = QFrame(d.setting_panel)
    d.cp_divider2.setFixedHeight(1)
    cp.addWidget(d.cp_divider2)

    # 3) Custom Save Root Directory, Custom Folder Name & Plan-A Reset
    save_top = QHBoxLayout()
    save_top.setContentsMargins(0, 0, 0, 0)
    save_top.setSpacing(6)
    d.save_title_lbl = QLabel("截图保存目录与命名", d.setting_panel)
    d.save_title_lbl.setFont(make_ui_font(8, bold=True))
    d.reset_default_btn = QPushButton("还原默认", d.setting_panel)
    d.reset_default_btn.setCursor(CURSOR_POINTER)
    d.reset_default_btn.setToolTip("一键还原默认保存位置、目录名和上限（保留透明度与历史目录）")
    d.reset_default_btn.setFont(make_ui_font(7.5, bold=True))
    d.reset_default_btn.clicked.connect(d.act_reset_defaults)
    save_top.addWidget(d.save_title_lbl)
    save_top.addStretch(1)
    save_top.addWidget(d.reset_default_btn)
    cp.addLayout(save_top)

    root_row = QHBoxLayout()
    root_row.setContentsMargins(0, 0, 0, 0)
    root_row.setSpacing(5)
    d.root_tag_lbl = QLabel("父目录", d.setting_panel)
    d.root_tag_lbl.setFont(make_ui_font(7.5, bold=False))
    d.root_tag_lbl.setFixedWidth(40)
    d.root_path_lbl = QLabel("", d.setting_panel)
    d.root_path_lbl.setFont(make_ui_font(7.5, bold=False))
    d.browse_root_btn = QPushButton("浏览", d.setting_panel)
    d.browse_root_btn.setCursor(CURSOR_POINTER)
    d.browse_root_btn.setToolTip("选择截图归档的自定义父目录")
    d.browse_root_btn.setFont(make_ui_font(7.5, bold=True))
    d.browse_root_btn.clicked.connect(d.act_choose_root_dir)
    root_row.addWidget(d.root_tag_lbl)
    root_row.addWidget(d.root_path_lbl, 1)
    root_row.addWidget(d.browse_root_btn)
    cp.addLayout(root_row)

    name_row = QHBoxLayout()
    name_row.setContentsMargins(0, 0, 0, 0)
    name_row.setSpacing(5)
    d.name_tag_lbl = QLabel("目录名", d.setting_panel)
    d.name_tag_lbl.setFont(make_ui_font(7.5, bold=False))
    d.name_tag_lbl.setFixedWidth(40)
    d.custom_name_edit = QLineEdit(d.setting_panel)
    d.custom_name_edit.setPlaceholderText("留空=默认时间戳 (满额自动 _2)")
    d.custom_name_edit.setFont(make_ui_font(7.8, bold=False))
    d.custom_name_edit.setText(load_custom_folder_name())
    d.custom_name_edit.returnPressed.connect(d.act_apply_custom_folder_name)
    d.apply_name_btn = QPushButton("应用", d.setting_panel)
    d.apply_name_btn.setCursor(CURSOR_POINTER)
    d.apply_name_btn.setToolTip("应用自定义归档文件夹名（Markdown 自动同名）")
    d.apply_name_btn.setFont(make_ui_font(7.5, bold=True))
    d.apply_name_btn.clicked.connect(d.act_apply_custom_folder_name)
    name_row.addWidget(d.name_tag_lbl)
    name_row.addWidget(d.custom_name_edit, 1)
    name_row.addWidget(d.apply_name_btn)
    cp.addLayout(name_row)

    active_row = QHBoxLayout()
    active_row.setContentsMargins(0, 0, 0, 0)
    active_row.setSpacing(5)
    d.active_folder_lbl = QLabel("", d.setting_panel)
    d.active_folder_lbl.setFont(make_ui_font(7.5, bold=False))
    d.setting_switch_btn = QPushButton("切换", d.setting_panel)
    d.setting_switch_btn.setCursor(CURSOR_POINTER)
    d.setting_switch_btn.setToolTip("切换已有保存目录或选择任意文件夹")
    d.setting_switch_btn.setFont(make_ui_font(7.5, bold=True))
    d.setting_switch_btn.clicked.connect(lambda: d.show_switch_location_menu(d.setting_switch_btn))
    d.new_folder_btn = QPushButton("新建目录", d.setting_panel)
    d.new_folder_btn.setCursor(CURSOR_POINTER)
    d.new_folder_btn.setToolTip("立即创建新的截图归档文件夹（同名自动顺延 _2）")
    d.new_folder_btn.setFont(make_ui_font(7.5, bold=True))
    d.new_folder_btn.clicked.connect(d.act_force_new_capture_folder)
    active_row.addWidget(d.active_folder_lbl, 1)
    active_row.addWidget(d.setting_switch_btn)
    active_row.addWidget(d.new_folder_btn)
    cp.addLayout(active_row)

    d.card_layout.addWidget(d.setting_panel)

    # --- Primary Immediate Action [1] ---
    d.btn_capture = QPushButton("[1] 截图并立即上传 (Alt+;)  ↗", d.card)
    d.btn_capture.setFixedWidth(d.CARD_BTN_WIDTH)
    d.btn_capture.setCursor(CURSOR_POINTER)
    d.btn_capture.setFont(make_ui_font(9, bold=True))
    d.card_layout.addWidget(d.btn_capture)

    # --- Always-Visible Compact Target Status & Quick Switch Bar ---
    d.target_bar = QFrame(d.card)
    d.target_bar.setObjectName("targetBar")
    d.target_bar.setFixedWidth(d.CARD_BTN_WIDTH)
    tb = QHBoxLayout(d.target_bar)
    tb.setContentsMargins(9, 5, 7, 5)
    tb.setSpacing(6)
    d.target_name_lbl = QLabel("", d.target_bar)
    d.target_name_lbl.setFont(make_ui_font(7.8, bold=False))
    d.target_count_lbl = QLabel("0/50", d.target_bar)
    d.target_count_lbl.setFont(make_ui_font(7.8, bold=True))
    d.bar_switch_btn = QPushButton("切换", d.target_bar)
    d.bar_switch_btn.setCursor(CURSOR_POINTER)
    d.bar_switch_btn.setToolTip("切换图片保存位置")
    d.bar_switch_btn.setFont(make_ui_font(7.5, bold=True))
    d.bar_switch_btn.clicked.connect(lambda: d.show_switch_location_menu(d.bar_switch_btn))
    d.bar_open_btn = QPushButton("打开", d.target_bar)
    d.bar_open_btn.setCursor(CURSOR_POINTER)
    d.bar_open_btn.setToolTip("在资源管理器中打开当前截图保存目录")
    d.bar_open_btn.setFont(make_ui_font(7.5, bold=True))
    d.bar_open_btn.clicked.connect(d.act_open_active_folder)
    tb.addWidget(d.target_name_lbl, 1)
    tb.addWidget(d.target_count_lbl)
    tb.addWidget(d.bar_switch_btn)
    tb.addWidget(d.bar_open_btn)
    d.card_layout.addWidget(d.target_bar)

    d.divider = QFrame(d.card)
    d.divider.setFixedHeight(1)
    d.card_layout.addWidget(d.divider)

    # --- Batch Archive Actions [2] ~ [5] ---
    d.btn1 = QPushButton("[2] 资源管理器选中项", d.card)
    d.btn2 = QPushButton("[3] 当前目录全部 (0 张)", d.card)
    d.btn3 = QPushButton("[4] 剪贴板 (空)", d.card)
    d.btn4 = QPushButton("[5] 浏览本地文件...", d.card)
    d.archive_buttons = [d.btn1, d.btn2, d.btn3, d.btn4]
    for b in d.archive_buttons:
        b.setFixedWidth(d.CARD_BTN_WIDTH)
        b.setCursor(CURSOR_POINTER)
        b.setFont(make_ui_font(8.5, bold=False))
        d.card_layout.addWidget(b)

    # --- Footer Bar ---
    footer = QHBoxLayout()
    footer.setContentsMargins(2, 2, 2, 0)
    footer.setSpacing(6)
    d.hint_lbl = QLabel("Keys: 1-5 · Esc", d.card)
    d.hint_lbl.setFont(make_ui_font(7.5, bold=False))
    d.btn_cancel = QPushButton("Cancel", d.card)
    d.btn_cancel.setCursor(CURSOR_POINTER)
    d.btn_cancel.setFont(make_ui_font(8, bold=True))
    footer.addWidget(d.hint_lbl)
    footer.addStretch(1)
    footer.addWidget(d.btn_cancel)
    d.card_layout.addLayout(footer)

    d.layout_outer.addWidget(d.card)

    # Action bindings
    d.btn_capture.clicked.connect(d.act_capture_and_upload)
    d.btn1.clicked.connect(d.act_explorer_selected)
    d.btn2.clicked.connect(d.act_folder_all)
    d.btn3.clicked.connect(d.act_clipboard)
    d.btn4.clicked.connect(d.act_browse)
    d.btn_cancel.clicked.connect(d.hide)
    QShortcut(QKeySequence("Esc"), d, d.hide)


def update_target_count_pill_style(d, cur_cnt: int, limit: int):
    is_dark = (d.transparency > 0)
    if cur_cnt >= limit:
        fg = PALETTE_ROSE_LIGHT if is_dark else PALETTE_ROSE
        bg = "rgba(244, 63, 94, 40)" if is_dark else "rgba(225, 29, 72, 24)"
    elif cur_cnt > 0:
        fg = PALETTE_ORANGE_LIGHT if is_dark else PALETTE_ORANGE
        bg = "rgba(251, 146, 60, 34)" if is_dark else "rgba(194, 65, 12, 22)"
    else:
        fg = "#A1A1AA" if is_dark else PALETTE_BLACK_SUB
        bg = "rgba(255, 255, 255, 16)" if is_dark else "rgba(24, 24, 27, 12)"

    d.target_count_lbl.setStyleSheet(
        f"{FONT_STYLE_BASE} color: {fg}; background: {bg}; border-radius: 5px; padding: 2px 6px;"
    )


def apply_batch_menu_theme(d, transparency: int, save: bool = True):
    try:
        t = clamp_transparency(transparency)
        d.transparency = t
        opacity_pct = 100 - t
        is_dark = (t > 0)

        if t == 0:
            d.opacity_val_lbl.setText("0% (白底)")
        elif t == 95:
            d.opacity_val_lbl.setText("95% (最低5%)")
        else:
            d.opacity_val_lbl.setText(f"{t}% (可见{opacity_pct}%)")

        rose_accent = PALETTE_ROSE_LIGHT if is_dark else PALETTE_ROSE
        orange_accent = PALETTE_ORANGE_LIGHT if is_dark else PALETTE_ORANGE
        rose_pill_bg = "rgba(244, 63, 94, 34)" if is_dark else "rgba(225, 29, 72, 24)"
        orange_pill_bg = "rgba(251, 146, 60, 34)" if is_dark else "rgba(194, 65, 12, 22)"
        title_fg = "#F4F4F5" if is_dark else PALETTE_BLACK

        for lbl in (d.cp_title_lbl, d.limit_title_lbl, d.save_title_lbl):
            lbl.setStyleSheet(f"{FONT_STYLE_BASE} color: {title_fg}; background: transparent;")

        d.opacity_val_lbl.setStyleSheet(
            f"{FONT_STYLE_BASE} color: {rose_accent}; background: {rose_pill_bg}; border-radius: 5px; padding: 2px 6px;"
        )
        d.limit_val_lbl.setStyleSheet(
            f"{FONT_STYLE_BASE} color: {orange_accent}; background: {orange_pill_bg}; border-radius: 5px; padding: 2px 6px;"
        )

        groove_bg = "rgba(255, 255, 255, 34)" if is_dark else "rgba(24, 24, 27, 38)"
        handle_bg = "#18181B" if is_dark else "#FFFFFF"
        d.opacity_slider.setStyleSheet(f"""
            QSlider::groove:horizontal {{ height: 5px; background: {groove_bg}; border-radius: 2px; }}
            QSlider::sub-page:horizontal {{ background: {rose_accent}; border-radius: 2px; }}
            QSlider::handle:horizontal {{
                background: {handle_bg}; border: 2px solid {rose_accent};
                width: 13px; height: 13px; margin: -4px 0; border-radius: 7px;
            }}
            QSlider::handle:horizontal:hover {{ border: 2px solid {orange_accent}; }}
        """)

        p_bg = "rgba(255, 255, 255, 18)" if is_dark else "rgba(24, 24, 27, 14)"
        p_fg = "#E4E4E7" if is_dark else PALETTE_BLACK
        p_hv = "rgba(244, 63, 94, 34)" if is_dark else "rgba(225, 29, 72, 24)"

        for btn, p_val in d.preset_buttons:
            if p_val == t:
                btn.setStyleSheet(_pill_btn_qss(PALETTE_ROSE, "#FFFFFF", PALETTE_ROSE, "#FFFFFF", "3px 6px"))
            else:
                btn.setStyleSheet(_pill_btn_qss(p_bg, p_fg, p_hv, rose_accent, "3px 6px"))

        for l_btn, c_val in d.limit_preset_buttons:
            if c_val == d.max_images_per_md:
                l_btn.setStyleSheet(_pill_btn_qss(PALETTE_ORANGE, "#FFFFFF", PALETTE_ORANGE, "#FFFFFF", "3px 6px"))
            else:
                l_btn.setStyleSheet(_pill_btn_qss(p_bg, p_fg, orange_pill_bg, orange_accent, "3px 6px"))

        input_bg = "rgba(255, 255, 255, 22)" if is_dark else "#FFFFFF"
        input_border = "rgba(255, 255, 255, 42)" if is_dark else "#D4D4D8"
        d.max_img_spin.setStyleSheet(f"""
            QSpinBox {{
                {FONT_STYLE_BASE} background-color: {input_bg}; color: {title_fg};
                border: 1px solid {input_border}; border-radius: 5px; padding: 2px 6px;
            }}
            QSpinBox:focus {{ border: 1px solid {orange_accent}; }}
        """)
        d.custom_name_edit.setStyleSheet(f"""
            QLineEdit {{
                {FONT_STYLE_BASE} background-color: {input_bg}; color: {title_fg};
                border: 1px solid {input_border}; border-radius: 5px; padding: 2px 6px;
            }}
            QLineEdit:focus {{ border: 1px solid {orange_accent}; }}
        """)

        orange_qss = _pill_btn_qss(orange_pill_bg, orange_accent, PALETTE_ORANGE, "#FFFFFF", "2px 8px")
        subtle_qss = _pill_btn_qss(p_bg, p_fg, orange_pill_bg, orange_accent, "2px 7px")
        rose_qss = _pill_btn_qss(rose_pill_bg, rose_accent, PALETTE_ROSE, "#FFFFFF", "2px 8px")

        d.new_folder_btn.setStyleSheet(orange_qss)
        d.apply_name_btn.setStyleSheet(orange_qss)
        for btn in (d.browse_root_btn, d.setting_switch_btn, d.bar_switch_btn, d.bar_open_btn):
            btn.setStyleSheet(subtle_qss)
        d.reset_default_btn.setStyleSheet(rose_qss)

        if not is_dark:
            d.shadow.setEnabled(True)
            d.card.setStyleSheet(
                f"QWidget#menuCard {{ {FONT_STYLE_BASE} background-color: #FFFFFF; border: none; border-radius: 12px; }}"
            )
            badge_bg, badge_fg, dir_fg = PALETTE_BLACK, "#FFFFFF", PALETTE_BLACK_SUB
            ctrl_bg, ctrl_hv, text_fg = "#F4F4F5", "#E4E4E7", PALETTE_BLACK
            cp_bg, cp_border = "#FAFAFA", "1px solid #E4E4E7"
            tb_bg, tb_border, div_col = "#FAFAFA", "1px solid #E4E4E7", "#E4E4E7"
            cap_bg, cap_hv, cap_fg = "rgba(225, 29, 72, 22)", "rgba(225, 29, 72, 38)", PALETTE_ROSE_DEEP
            btn_bg, btn_hv, btn_hv_fg = "#F4F4F5", "rgba(194, 65, 12, 22)", PALETTE_ORANGE_DEEP
        else:
            d.shadow.setEnabled(False)
            card_alpha = max(13, int(round(255 * opacity_pct / 100.0)))
            edge_alpha = max(16, min(52, int(card_alpha * 0.22)))
            sub_alpha = max(14, min(32, int(card_alpha * 0.16)))
            sub_hv = max(24, min(52, int(card_alpha * 0.26)))
            d.card.setStyleSheet(f"""
                QWidget#menuCard {{
                    {FONT_STYLE_BASE}
                    background-color: rgba(18, 20, 24, {card_alpha});
                    border: 1px solid rgba(255, 255, 255, {edge_alpha});
                    border-radius: 12px;
                }}
            """)
            badge_bg = f"rgba(255, 255, 255, {max(20, min(46, int(card_alpha * 0.20)))})"
            badge_fg, dir_fg = "#F4F4F5", "#A1A1AA"
            ctrl_bg, ctrl_hv, text_fg = f"rgba(255, 255, 255, {sub_alpha})", f"rgba(255, 255, 255, {sub_hv})", "#F4F4F5"
            cp_bg = f"rgba(255, 255, 255, {max(14, min(34, int(card_alpha * 0.16)))})"
            cp_border = f"1px solid rgba(255, 255, 255, {max(16, min(46, int(card_alpha * 0.20)))})"
            tb_bg = f"rgba(255, 255, 255, {max(12, min(28, int(card_alpha * 0.13)))})"
            tb_border = f"1px solid rgba(255, 255, 255, {max(14, min(38, int(card_alpha * 0.18)))})"
            div_col = "rgba(255, 255, 255, 28)"
            cap_bg, cap_hv, cap_fg = "rgba(244, 63, 94, 42)", "rgba(244, 63, 94, 64)", "#FFE4E6"
            btn_bg, btn_hv, btn_hv_fg = ctrl_bg, "rgba(251, 146, 60, 32)", PALETTE_ORANGE_LIGHT

        d.badge_lbl.setStyleSheet(
            f"{FONT_STYLE_BASE} color: {badge_fg}; background: {badge_bg}; border-radius: 5px; padding: 2px 8px;"
        )
        for lbl in (d.dir_label, d.active_folder_lbl, d.root_tag_lbl, d.name_tag_lbl, d.hint_lbl):
            lbl.setStyleSheet(f"{FONT_STYLE_BASE} color: {dir_fg}; background: transparent;")
        for lbl in (d.root_path_lbl, d.target_name_lbl):
            lbl.setStyleSheet(f"{FONT_STYLE_BASE} color: {text_fg}; background: transparent;")

        s_bg = ("rgba(244, 63, 94, 42)" if is_dark else "rgba(225, 29, 72, 26)") if d.is_setting_open else ctrl_bg
        s_fg = rose_accent if d.is_setting_open else text_fg
        d.setting_btn.setStyleSheet(_pill_btn_qss(s_bg, s_fg, ctrl_hv, rose_accent, "3px 8px", 6))
        d.close_x_btn.setStyleSheet(
            _pill_btn_qss("transparent", dir_fg, "rgba(225, 29, 72, 32)", rose_accent, "0px", 6)
        )

        d.setting_panel.setStyleSheet(
            f"QFrame#settingPanel {{ background-color: {cp_bg}; border: {cp_border}; border-radius: 8px; }}"
        )
        d.target_bar.setStyleSheet(
            f"QFrame#targetBar {{ background-color: {tb_bg}; border: {tb_border}; border-radius: 7px; }}"
        )
        for div in (d.cp_divider, d.cp_divider2, d.divider):
            div.setStyleSheet(f"background-color: {div_col}; border: none;")

        d.btn_capture.setStyleSheet(f"""
            QPushButton {{
                {FONT_STYLE_BASE} background-color: {cap_bg}; border: none; border-radius: 8px;
                padding: 9px 12px; text-align: left; color: {cap_fg};
            }}
            QPushButton:hover {{ background-color: {cap_hv}; }}
        """)
        archive_qss = f"""
            QPushButton {{
                {FONT_STYLE_BASE} background-color: {btn_bg}; border: none; border-radius: 7px;
                padding: 8px 12px; text-align: left; color: {text_fg};
            }}
            QPushButton:hover {{ background-color: {btn_hv}; color: {btn_hv_fg}; }}
        """
        for b in d.archive_buttons:
            b.setStyleSheet(archive_qss)

        cancel_bg = "rgba(244, 63, 94, 32)" if is_dark else "rgba(225, 29, 72, 20)"
        cancel_hv = "rgba(244, 63, 94, 52)" if is_dark else "rgba(225, 29, 72, 38)"
        d.btn_cancel.setStyleSheet(_pill_btn_qss(cancel_bg, rose_accent, cancel_hv, rose_accent, "4px 12px", 6))

        st = get_active_capture_status()
        update_target_count_pill_style(d, st["count"], st["limit"])

        if save:
            d.save_config_timer.start(220)
    except Exception as e:
        log(f"apply_batch_menu_theme error: {e}")


def show_switch_location_menu(d, anchor_btn: QPushButton):
    d.is_popup_menu_open = True
    try:
        menu = QMenu(d)
        menu.setFont(make_ui_font(8.2, bold=False))
        is_dark = (d.transparency > 0)
        if is_dark:
            menu.setStyleSheet(f"""
                QMenu {{
                    {FONT_STYLE_BASE} background-color: #181A1F;
                    border: 1px solid rgba(255, 255, 255, 42); border-radius: 8px;
                    padding: 4px; color: #F4F4F5;
                }}
                QMenu::item {{ padding: 5px 14px; border-radius: 5px; }}
                QMenu::item:selected {{ background-color: rgba(251, 146, 60, 36); color: {PALETTE_ORANGE_LIGHT}; }}
                QMenu::separator {{ height: 1px; background: rgba(255, 255, 255, 26); margin: 4px 6px; }}
            """)
        else:
            menu.setStyleSheet(f"""
                QMenu {{
                    {FONT_STYLE_BASE} background-color: #FFFFFF;
                    border: 1px solid #E4E4E7; border-radius: 8px;
                    padding: 4px; color: {PALETTE_BLACK};
                }}
                QMenu::item {{ padding: 5px 14px; border-radius: 5px; }}
                QMenu::item:selected {{ background-color: rgba(194, 65, 12, 20); color: {PALETTE_ORANGE_DEEP}; }}
                QMenu::separator {{ height: 1px; background: #E4E4E7; margin: 4px 6px; }}
            """)

        st = get_active_capture_status()
        active_norm = (
            os.path.normcase(os.path.normpath(str(st["dir_path"])))
            if st["dir_path"] is not None
            else ""
        )
        limit = st["limit"]
        root_dir = st["root_dir"]
        shown_norms = set()

        root_folders = list_archive_folders_in_root(root_dir, max_items=10)
        if root_folders:
            hdr = menu.addAction(f"── {root_dir.name} 下的归档 ──")
            hdr.setEnabled(False)
            for p in root_folders:
                norm_p = os.path.normcase(os.path.normpath(str(p)))
                shown_norms.add(norm_p)
                cnt = count_images_in_archive(p)
                mark = "✓ " if norm_p == active_norm else "   "
                act = menu.addAction(f"{mark}{p.name}  ({cnt}/{limit})")
                act.triggered.connect(lambda checked=False, target=p: d.switch_to_existing_folder(target))

        recent_others = []
        for raw_p in load_recent_capture_dirs():
            p = Path(raw_p)
            if not p.is_dir():
                continue
            norm_p = os.path.normcase(os.path.normpath(str(p)))
            if norm_p in shown_norms:
                continue
            shown_norms.add(norm_p)
            recent_others.append(p)

        if recent_others:
            menu.addSeparator()
            hdr2 = menu.addAction("── 最近使用过的其他位置 ──")
            hdr2.setEnabled(False)
            for p in recent_others[:6]:
                cnt = count_images_in_archive(p)
                mark = "✓ " if os.path.normcase(os.path.normpath(str(p))) == active_norm else "   "
                parent_lbl = p.parent.name or str(p.parent)
                act = menu.addAction(f"{mark}{parent_lbl}/{p.name}  ({cnt}/{limit})")
                act.triggered.connect(lambda checked=False, target=p: d.switch_to_existing_folder(target))

        if root_folders or recent_others:
            menu.addSeparator()

        act_pick = menu.addAction("📂 选择任意文件夹作为保存位置...")
        act_pick.triggered.connect(d.act_pick_any_target_folder)

        act_root = menu.addAction("📁 更改默认保存父目录...")
        act_root.triggered.connect(d.act_choose_root_dir)

        act_new = menu.addAction("✨ 立即新建归档目录")
        act_new.triggered.connect(d.act_force_new_capture_folder)

        pos = anchor_btn.mapToGlobal(QPoint(0, anchor_btn.height() + 4))
        if hasattr(menu, "exec"):
            menu.exec(pos)
        else:
            menu.exec_(pos)
    finally:
        d.is_popup_menu_open = False
        d._popup_helper.prev_mouse_down = False