# -*- coding: utf-8 -*-
"""
Rose-accented theme tokens, QSS builders, segmented tab stylers, and
borderless two-line row renderers for PauseSaveManagerDialog (zero orange).
"""

from __future__ import annotations

from ..config_store import (
    _norm_path,
    clamp_transparency,
    load_saved_transparency,
)
from ..qt_compat import (
    QWidget,
    QHBoxLayout,
    QLabel,
    QPushButton,
    QFrame,
    QColor,
    QPixmap,
    CURSOR_POINTER,
    ALIGN_CENTER,
    FONT_STYLE_BASE,
    PALETTE_BLACK,
    PALETTE_BLACK_SUB,
    PALETTE_ROSE,
    PALETTE_ROSE_LIGHT,
    PALETTE_ROSE_DEEP,
    make_ui_font,
)
from .common_widgets import (
    make_vec_icon,
    clear_layout_widgets,
    split_folder_display,
    FolderItemButton,
)


def _icon_close_btn_qss(sub_fg: str, hv_bg: str, hv_fg: str, radius: int = 5) -> str:
    return f"""
        QPushButton {{
            {FONT_STYLE_BASE}
            background-color: transparent;
            color: {sub_fg};
            border: none;
            outline: none;
            border-radius: {radius}px;
        }}
        QPushButton:hover {{
            background-color: {hv_bg};
            color: {hv_fg};
        }}
    """


def _row_btn_qss(is_active: bool, rose_soft_bg: str, rose_soft_hv: str, row_hv: str) -> str:
    return f"""
        QPushButton {{
            background-color: {rose_soft_bg if is_active else 'transparent'};
            border: none;
            outline: none;
            border-radius: 7px;
        }}
        QPushButton:hover {{
            background-color: {rose_soft_hv if is_active else row_hv};
        }}
    """


def _build_row_accent_bar(is_active: bool, is_dark: bool, parent: QWidget) -> QFrame:
    bar = QFrame(parent)
    bar.setFixedSize(3, 22)
    color = (PALETTE_ROSE_LIGHT if is_dark else PALETTE_ROSE) if is_active else "transparent"
    bar.setStyleSheet(f"background-color: {color}; border: none; border-radius: 1px;")
    return bar


def update_mode_badge_style(d, is_paused: bool, is_dark: bool):
    if is_paused:
        badge_bg = "rgba(244, 63, 94, 34)" if is_dark else "rgba(225, 29, 72, 20)"
        badge_fg = PALETTE_ROSE_LIGHT if is_dark else PALETTE_ROSE
        d.badge_lbl.setText("PAUSE")
    else:
        badge_bg = "rgba(255, 255, 255, 20)" if is_dark else "#F4F4F5"
        badge_fg = "#D4D4D8" if is_dark else PALETTE_BLACK_SUB
        d.badge_lbl.setText("预设")

    d.badge_lbl.setStyleSheet(
        f"{FONT_STYLE_BASE} color: {badge_fg}; background: {badge_bg}; "
        f"border-radius: 5px; padding: 2px 7px;"
    )


def update_tab_styles(d):
    is_dark = (d.transparency > 0)
    rose_accent = PALETTE_ROSE_LIGHT if is_dark else PALETTE_ROSE
    sub_fg = "#A1A1AA" if is_dark else PALETTE_BLACK_SUB
    active_bg = "rgba(244, 63, 94, 34)" if is_dark else "#FFFFFF"
    hover_bg = "rgba(255, 255, 255, 16)" if is_dark else "rgba(24, 24, 27, 10)"
    title_fg = "#F4F4F5" if is_dark else PALETTE_BLACK

    active_qss = f"""
        QPushButton {{
            {FONT_STYLE_BASE}
            background-color: {active_bg};
            color: {rose_accent};
            border: none;
            outline: none;
            border-radius: 5px;
            padding: 2px 11px;
        }}
    """
    idle_qss = f"""
        QPushButton {{
            {FONT_STYLE_BASE}
            background-color: transparent;
            color: {sub_fg};
            border: none;
            outline: none;
            border-radius: 5px;
            padding: 2px 11px;
        }}
        QPushButton:hover {{
            background-color: {hover_bg};
            color: {title_fg};
        }}
    """

    is_common = (d._active_tab == "common")
    d.tab_common_btn.setStyleSheet(active_qss if is_common else idle_qss)
    d.tab_recent_btn.setStyleSheet(active_qss if not is_common else idle_qss)
    d.btn_clear_tab.setEnabled(bool(d._common_count if is_common else d._recent_count))
    d.btn_clear_tab.setToolTip(
        "清空常用文件夹记录（不影响当前目录）"
        if is_common
        else "清空历史自定义位置记录（不影响当前目录）"
    )


def apply_pause_manager_theme(d):
    d.transparency = load_saved_transparency()
    t = clamp_transparency(d.transparency)
    opacity_pct = 100 - t
    is_dark = (t > 0)
    is_paused = bool(getattr(d.main_app, "_pause_lens_upload", False))

    rose_accent = PALETTE_ROSE_LIGHT if is_dark else PALETTE_ROSE
    rose_solid_hv = "#F43F5E" if is_dark else PALETTE_ROSE_DEEP
    rose_soft_bg = "rgba(244, 63, 94, 30)" if is_dark else "rgba(225, 29, 72, 18)"
    rose_soft_hv = "rgba(244, 63, 94, 48)" if is_dark else "rgba(225, 29, 72, 30)"
    neutral_bg = "rgba(255, 255, 255, 18)" if is_dark else "#F4F4F5"
    neutral_hv = "rgba(255, 255, 255, 30)" if is_dark else "#E4E4E7"
    disabled_fg = "#71717A" if is_dark else "#A1A1AA"

    if not is_dark:
        d.shadow.setEnabled(True)
        d.card.setStyleSheet(
            f"QWidget#pauseMgrCard {{ {FONT_STYLE_BASE} background-color: #FFFFFF; border: none; border-radius: 13px; }}"
        )
        title_fg, sub_fg = PALETTE_BLACK, PALETTE_BLACK_SUB
        hero_bg, hero_border = "#FAFAFA", "1px solid #E4E4E7"
        panel_bg, panel_border = "#F4F4F5", "1px solid #E4E4E7"
        div_col, tab_bar_bg = "#E4E4E7", "#E4E4E7"
        input_bg, input_focus_bg = "#F4F4F5", "#FFFFFF"
        hero_icon_bg = QColor(225, 29, 72, 22)
    else:
        d.shadow.setEnabled(False)
        card_alpha = max(13, int(round(255 * opacity_pct / 100.0)))
        edge_alpha = max(18, min(54, int(card_alpha * 0.24)))
        sub_alpha = max(14, min(30, int(card_alpha * 0.14)))
        d.card.setStyleSheet(f"""
            QWidget#pauseMgrCard {{
                {FONT_STYLE_BASE}
                background-color: rgba(18, 20, 24, {card_alpha});
                border: 1px solid rgba(255, 255, 255, {edge_alpha});
                border-radius: 13px;
            }}
        """)
        title_fg, sub_fg = "#F4F4F5", "#A1A1AA"
        hero_bg = f"rgba(255, 255, 255, {min(34, sub_alpha + 4)})"
        hero_border = f"1px solid rgba(255, 255, 255, {max(14, min(34, int(card_alpha * 0.15)))})"
        panel_bg = f"rgba(255, 255, 255, {max(10, sub_alpha - 2)})"
        panel_border = f"1px solid rgba(255, 255, 255, {max(12, min(28, int(card_alpha * 0.12)))})"
        div_col, tab_bar_bg = "rgba(255, 255, 255, 20)", "rgba(255, 255, 255, 16)"
        input_bg, input_focus_bg = "rgba(255, 255, 255, 16)", "rgba(255, 255, 255, 24)"
        hero_icon_bg = QColor(244, 63, 94, 34)

    update_mode_badge_style(d, is_paused, is_dark)
    d.hero_icon_box.set_palette(hero_icon_bg, rose_accent)

    for lbl in (d.title_lbl, d.hero_name_lbl):
        lbl.setStyleSheet(f"{FONT_STYLE_BASE} color: {title_fg}; background: transparent;")
    for lbl in (d.cur_path_lbl, d.next_tag_lbl):
        lbl.setStyleSheet(f"{FONT_STYLE_BASE} color: {sub_fg}; background: transparent;")
    for lbl in (d.hint_lbl, d.footer_rule_lbl):
        lbl.setStyleSheet(f"{FONT_STYLE_BASE} color: {disabled_fg}; background: transparent;")
    d.fallback_warn_lbl.setStyleSheet(f"{FONT_STYLE_BASE} color: {rose_accent}; background: transparent;")

    d.next_name_lbl.setStyleSheet(
        f"{FONT_STYLE_BASE} color: {rose_accent}; background: {rose_soft_bg}; border-radius: 5px; padding: 2px 7px;"
    )

    d.info_box.setStyleSheet(
        f"QFrame#pauseInfoBox {{ background-color: {hero_bg}; border: {hero_border}; border-radius: 10px; }}"
    )
    d.hero_divider.setStyleSheet(f"background-color: {div_col}; border: none;")
    d.tab_bar.setStyleSheet(
        f"QFrame#pauseTabBar {{ background-color: {tab_bar_bg}; border: none; border-radius: 7px; }}"
    )
    d.list_panel.setStyleSheet(
        f"QFrame#pauseListPanel {{ background-color: {panel_bg}; border: {panel_border}; border-radius: 9px; }}"
    )

    d.close_x_btn.setStyleSheet(_icon_close_btn_qss(sub_fg, rose_soft_bg, rose_accent, radius=6))

    d.btn_open.setStyleSheet(f"""
        QPushButton {{
            {FONT_STYLE_BASE} background-color: {PALETTE_ROSE}; color: #FFFFFF;
            border: none; outline: none; border-radius: 7px; padding: 0px 10px;
        }}
        QPushButton:hover {{ background-color: {rose_solid_hv}; }}
    """)

    d.btn_pick.setIcon(make_vec_icon("folder_plus", rose_accent))
    d.btn_pick.setStyleSheet(f"""
        QPushButton {{
            {FONT_STYLE_BASE} background-color: {rose_soft_bg}; color: {rose_accent};
            border: none; outline: none; border-radius: 8px; padding: 0px 10px;
        }}
        QPushButton:hover {{ background-color: {rose_soft_hv}; }}
    """)

    d.btn_reset.setIcon(make_vec_icon("reset", title_fg))
    d.btn_reset.setStyleSheet(f"""
        QPushButton {{
            {FONT_STYLE_BASE} background-color: {neutral_bg}; color: {title_fg};
            border: none; outline: none; border-radius: 8px; padding: 0px 10px;
        }}
        QPushButton:hover {{ background-color: {neutral_hv}; }}
        QPushButton:disabled {{ color: {disabled_fg}; background-color: {panel_bg}; }}
    """)

    d.path_edit.setStyleSheet(f"""
        QLineEdit {{
            {FONT_STYLE_BASE} background-color: {input_bg}; color: {title_fg};
            selection-background-color: {PALETTE_ROSE}; selection-color: #FFFFFF;
            border: 1px solid transparent; border-radius: 7px; padding: 4px 10px;
        }}
        QLineEdit:focus {{ background-color: {input_focus_bg}; border: 1px solid {rose_accent}; }}
    """)
    d.btn_apply_path.setStyleSheet(f"""
        QPushButton {{
            {FONT_STYLE_BASE} background-color: {neutral_bg}; color: {title_fg};
            border: none; outline: none; border-radius: 7px; padding: 0px 12px;
        }}
        QPushButton:hover {{ background-color: {rose_soft_bg}; color: {rose_accent}; }}
    """)
    d.btn_clear_tab.setStyleSheet(f"""
        QPushButton {{
            {FONT_STYLE_BASE} background-color: transparent; color: {sub_fg};
            border: none; outline: none; border-radius: 5px; padding: 2px 7px;
        }}
        QPushButton:hover {{ background-color: {rose_soft_bg}; color: {rose_accent}; }}
        QPushButton:disabled {{ color: {disabled_fg}; }}
    """)

    update_tab_styles(d)
    d._update_footer_hint()


def rebuild_common_rows(d, entries: list, active_norm: str, desktop_norm: str, is_dark: bool):
    clear_layout_widgets(d.common_list_layout)
    sub_fg = "#A1A1AA" if is_dark else PALETTE_BLACK_SUB
    title_fg = "#F4F4F5" if is_dark else PALETTE_BLACK
    rose_accent = PALETTE_ROSE_LIGHT if is_dark else PALETTE_ROSE
    rose_soft_bg = "rgba(244, 63, 94, 24)" if is_dark else "rgba(225, 29, 72, 16)"
    rose_soft_hv = "rgba(244, 63, 94, 40)" if is_dark else "rgba(225, 29, 72, 26)"
    row_hv = "rgba(255, 255, 255, 16)" if is_dark else "#FFFFFF"
    neutral_bg = "rgba(255, 255, 255, 14)" if is_dark else "rgba(24, 24, 27, 12)"

    if not entries:
        empty_lbl = QLabel("暂无常用记录 · 打开或切换目录后自动添加", d.common_container)
        empty_lbl.setFont(make_ui_font(7.5, bold=False))
        empty_lbl.setAlignment(ALIGN_CENTER)
        empty_lbl.setStyleSheet(f"{FONT_STYLE_BASE} color: {sub_fg}; padding: 14px 4px; background: transparent;")
        d.common_list_layout.addWidget(empty_lbl)
        return

    del_qss = _icon_close_btn_qss(sub_fg, rose_soft_bg, rose_accent)
    for raw_p, p, exists in entries:
        is_active = exists and (_norm_path(p) == active_norm)
        row_w = QWidget(d.common_container)
        row_l = QHBoxLayout(row_w)
        row_l.setContentsMargins(0, 0, 2, 0)
        row_l.setSpacing(4)
        row_l.addWidget(_build_row_accent_bar(is_active, is_dark, row_w))

        name, sub = split_folder_display(p, desktop_norm)
        btn_jump = FolderItemButton(name, sub, is_active, is_dark, exists, show_arrow=True, parent=row_w)
        btn_jump.setToolTip(
            f"{raw_p}\n"
            + ("点击：用文件资源管理器打开并置顶常用记录\n右侧「设为」：设为当前暂停保存位置" if exists else "目录已不存在")
        )
        btn_jump.setStyleSheet(_row_btn_qss(is_active, rose_soft_bg, rose_soft_hv, row_hv))
        btn_jump.clicked.connect(lambda checked=False, target=p: d.act_open_common_dir(target))

        btn_set = QPushButton("当前" if (is_active and exists) else ("设为" if exists else "失效"), row_w)
        btn_set.setFixedSize(44, 24)
        btn_set.setFont(make_ui_font(7.1, bold=True))
        btn_set.setCursor(CURSOR_POINTER)
        if not exists or is_active:
            btn_set.setEnabled(False)
            btn_set.setToolTip("目录已不存在" if not exists else "当前暂停保存位置已指向此目录")
            btn_set.setStyleSheet(
                f"QPushButton {{ {FONT_STYLE_BASE} background-color: {rose_soft_bg}; color: {rose_accent}; "
                f"border: none; outline: none; border-radius: 5px; }}"
            )
        else:
            btn_set.setEnabled(True)
            btn_set.setToolTip("将此文件夹设为当前暂停保存位置")
            btn_set.setStyleSheet(f"""
                QPushButton {{
                    {FONT_STYLE_BASE} background-color: {neutral_bg}; color: {title_fg};
                    border: none; outline: none; border-radius: 5px;
                }}
                QPushButton:hover {{ background-color: {PALETTE_ROSE}; color: #FFFFFF; }}
            """)
            btn_set.clicked.connect(lambda checked=False, target=p: d._apply_directory(target))

        btn_del = QPushButton("×", row_w)
        btn_del.setFixedSize(22, 22)
        btn_del.setCursor(CURSOR_POINTER)
        btn_del.setToolTip("从常用文件夹中移除")
        btn_del.setFont(make_ui_font(9.5, bold=True))
        btn_del.setStyleSheet(del_qss)
        btn_del.clicked.connect(lambda checked=False, rp=raw_p: d.act_remove_common_dir(rp))

        row_l.addWidget(btn_jump, 1)
        row_l.addWidget(btn_set)
        row_l.addWidget(btn_del)
        d.common_list_layout.addWidget(row_w)


def rebuild_recent_rows(d, entries: list, active_norm: str, desktop_norm: str, is_dark: bool):
    clear_layout_widgets(d.recent_list_layout)
    sub_fg = "#A1A1AA" if is_dark else PALETTE_BLACK_SUB
    rose_accent = PALETTE_ROSE_LIGHT if is_dark else PALETTE_ROSE
    rose_soft_bg = "rgba(244, 63, 94, 24)" if is_dark else "rgba(225, 29, 72, 16)"
    rose_soft_hv = "rgba(244, 63, 94, 40)" if is_dark else "rgba(225, 29, 72, 26)"
    row_hv = "rgba(255, 255, 255, 16)" if is_dark else "#FFFFFF"

    if not entries:
        empty_lbl = QLabel("暂无自定义历史 · 选择目录后自动记录", d.recent_container)
        empty_lbl.setFont(make_ui_font(7.5, bold=False))
        empty_lbl.setAlignment(ALIGN_CENTER)
        empty_lbl.setStyleSheet(f"{FONT_STYLE_BASE} color: {sub_fg}; padding: 14px 4px; background: transparent;")
        d.recent_list_layout.addWidget(empty_lbl)
        return

    del_qss = _icon_close_btn_qss(sub_fg, rose_soft_bg, rose_accent)
    for raw_p, p, exists, nxt_idx in entries:
        is_active = exists and (_norm_path(p) == active_norm)
        row_w = QWidget(d.recent_container)
        row_l = QHBoxLayout(row_w)
        row_l.setContentsMargins(0, 0, 2, 0)
        row_l.setSpacing(4)
        row_l.addWidget(_build_row_accent_bar(is_active, is_dark, row_w))

        name, sub = split_folder_display(p, desktop_norm)
        btn_item = FolderItemButton(name, sub, is_active, is_dark, exists, show_arrow=False, parent=row_w)
        btn_item.setToolTip(
            f"{raw_p}\n" + (f"点击切换为保存位置 · 下次序号: {nxt_idx:03d}" if exists else "目录已不存在")
        )
        btn_item.setStyleSheet(_row_btn_qss(is_active, rose_soft_bg, rose_soft_hv, row_hv))
        btn_item.clicked.connect(lambda checked=False, target=p: d._apply_directory(target))

        tag_lbl = QLabel(f"#{nxt_idx:03d}" if exists else "失效", row_w)
        tag_lbl.setFont(make_ui_font(7.1, bold=True))
        tag_lbl.setFixedWidth(40)
        tag_lbl.setAlignment(ALIGN_CENTER)
        if not exists or is_active:
            tag_lbl.setStyleSheet(
                f"{FONT_STYLE_BASE} color: {rose_accent}; background: {rose_soft_bg}; border-radius: 4px; padding: 2px 3px;"
            )
        else:
            tag_lbl.setStyleSheet(f"{FONT_STYLE_BASE} color: {sub_fg}; background: transparent;")

        btn_open_row = QPushButton("", row_w)
        btn_open_row.setFixedSize(24, 24)
        btn_open_row.setEnabled(exists)
        btn_open_row.setCursor(CURSOR_POINTER)
        btn_open_row.setIcon(make_vec_icon("open", rose_accent if is_active else sub_fg))
        btn_open_row.setIconSize(QPixmap(12, 12).size())
        btn_open_row.setToolTip("在资源管理器中打开此目录" if exists else "目录已不存在")
        btn_open_row.setStyleSheet(
            f"QPushButton {{ background-color: transparent; border: none; outline: none; border-radius: 5px; }}"
            f"QPushButton:hover {{ background-color: {rose_soft_bg}; }}"
        )
        btn_open_row.clicked.connect(lambda checked=False, target=p: d.act_open_common_dir(target))

        btn_del = QPushButton("×", row_w)
        btn_del.setFixedSize(22, 22)
        btn_del.setCursor(CURSOR_POINTER)
        btn_del.setToolTip("从历史记录中移除")
        btn_del.setFont(make_ui_font(9.5, bold=True))
        btn_del.setStyleSheet(del_qss)
        btn_del.clicked.connect(lambda checked=False, rp=raw_p: d.act_remove_recent_dir(rp))

        row_l.addWidget(btn_item, 1)
        row_l.addWidget(tag_lbl)
        row_l.addWidget(btn_open_row)
        row_l.addWidget(btn_del)
        d.recent_list_layout.addWidget(row_w)