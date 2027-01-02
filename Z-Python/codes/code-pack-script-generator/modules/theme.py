# -*- coding: utf-8 -*-
"""主面板明暗透明度主题与 QSS 样式刷新引擎。"""

from .config import (
    FONT_STYLE_BASE,
    PALETTE_BLACK,
    PALETTE_BLACK_SUB,
    PALETTE_ORANGE,
    PALETTE_ORANGE_LIGHT,
    PALETTE_ROSE,
    PALETTE_ROSE_DEEP,
    PALETTE_ROSE_LIGHT,
    clamp_transparency,
)
from .widgets import TargetRowWidget


def update_tab_buttons(win):
    is_dark = (win.transparency > 0)
    rose = PALETTE_ROSE_LIGHT if is_dark else PALETTE_ROSE
    active_bg = "rgba(244, 63, 94, 38)" if is_dark else "rgba(225, 29, 72, 24)"
    idle_bg = "rgba(255, 255, 255, 16)" if is_dark else "#F4F4F5"
    idle_fg = "#E4E4E7" if is_dark else PALETTE_BLACK
    idle_hv = "rgba(255, 255, 255, 30)" if is_dark else "#E4E4E7"

    for idx, btn in enumerate((win.tab_config_btn, win.tab_preview_btn)):
        if idx == win.current_tab_idx:
            btn.setStyleSheet(f"""
                QPushButton {{
                    {FONT_STYLE_BASE}
                    background-color: {active_bg};
                    color: {rose};
                    border: none;
                    border-radius: 6px;
                    padding: 3px 9px;
                }}
            """)
        else:
            btn.setStyleSheet(f"""
                QPushButton {{
                    {FONT_STYLE_BASE}
                    background-color: {idle_bg};
                    color: {idle_fg};
                    border: none;
                    border-radius: 6px;
                    padding: 3px 9px;
                }}
                QPushButton:hover {{
                    background-color: {idle_hv};
                    color: {rose};
                }}
            """)


def update_setting_btn_style(win):
    is_dark = (win.transparency > 0)
    if win.is_setting_open:
        bg = "rgba(244, 63, 94, 42)" if is_dark else "rgba(225, 29, 72, 26)"
        fg = PALETTE_ROSE_LIGHT if is_dark else PALETTE_ROSE
        hover_bg = "rgba(244, 63, 94, 62)" if is_dark else "rgba(225, 29, 72, 42)"
        win.setting_btn.setStyleSheet(f"""
            QPushButton {{
                {FONT_STYLE_BASE}
                background-color: {bg};
                color: {fg};
                border: none;
                border-radius: 6px;
                padding: 3px 9px;
            }}
            QPushButton:hover {{
                background-color: {hover_bg};
            }}
        """)
    else:
        bg = "rgba(255, 255, 255, 18)" if is_dark else "#F4F4F5"
        fg = "#E4E4E7" if is_dark else PALETTE_BLACK
        hover_bg = "rgba(255, 255, 255, 34)" if is_dark else "#E4E4E7"
        hover_fg = PALETTE_ROSE_LIGHT if is_dark else PALETTE_ROSE
        win.setting_btn.setStyleSheet(f"""
            QPushButton {{
                {FONT_STYLE_BASE}
                background-color: {bg};
                color: {fg};
                border: none;
                border-radius: 6px;
                padding: 3px 9px;
            }}
            QPushButton:hover {{
                background-color: {hover_bg};
                color: {hover_fg};
            }}
        """)


def apply_clear_btn_style(win):
    is_dark = (win.transparency > 0)
    if win.is_confirming_clear:
        win.clear_btn.setText("确认清空?")
        win.clear_btn.setStyleSheet(f"""
            QPushButton {{
                {FONT_STYLE_BASE}
                background-color: {PALETTE_ROSE};
                color: #FFFFFF;
                border: none;
                border-radius: 6px;
                padding: 4px 10px;
            }}
            QPushButton:hover {{
                background-color: {PALETTE_ROSE_DEEP};
            }}
        """)
    else:
        win.clear_btn.setText("清空")
        bg = "rgba(255, 255, 255, 16)" if is_dark else "#F4F4F5"
        fg = "#E4E4E7" if is_dark else PALETTE_BLACK
        hv_bg = "rgba(244, 63, 94, 36)" if is_dark else "rgba(225, 29, 72, 24)"
        hv_fg = PALETTE_ROSE_LIGHT if is_dark else PALETTE_ROSE
        win.clear_btn.setStyleSheet(f"""
            QPushButton {{
                {FONT_STYLE_BASE}
                background-color: {bg};
                color: {fg};
                border: none;
                border-radius: 6px;
                padding: 4px 10px;
            }}
            QPushButton:hover {{
                background-color: {hv_bg};
                color: {hv_fg};
            }}
        """)


def apply_status_style(win, text: str, ok: bool = False, warn: bool = False, err: bool = False):
    is_dark = (win.transparency > 0)
    if err:
        col = PALETTE_ROSE_LIGHT if is_dark else PALETTE_ROSE
    elif warn or ok:
        col = PALETTE_ORANGE_LIGHT if is_dark else PALETTE_ORANGE
    else:
        col = "#A1A1AA" if is_dark else PALETTE_BLACK_SUB
    win.status_lbl.setText(text)
    win.status_lbl.setStyleSheet(f"{FONT_STYLE_BASE} color: {col}; background: transparent;")


def build_context_menu_style(is_dark: bool) -> str:
    menu_bg = "#181A1F" if is_dark else "#FAFAFA"
    menu_bd = "1px solid rgba(255, 255, 255, 36)" if is_dark else "1px solid #D4D4D8"
    menu_fg = "#F4F4F5" if is_dark else PALETTE_BLACK
    menu_sel_bg = "rgba(244, 63, 94, 42)" if is_dark else "rgba(225, 29, 72, 26)"
    menu_sel_fg = PALETTE_ROSE_LIGHT if is_dark else PALETTE_ROSE
    return f"""
        QMenu {{
            {FONT_STYLE_BASE}
            background-color: {menu_bg};
            border: {menu_bd};
            border-radius: 8px;
            padding: 4px;
        }}
        QMenu::item {{
            padding: 6px 16px;
            border-radius: 5px;
            color: {menu_fg};
        }}
        QMenu::item:selected {{
            background-color: {menu_sel_bg};
            color: {menu_sel_fg};
        }}
    """


def _apply_slider_and_presets(win, t: int, is_dark: bool, rose_accent: str, orange_accent: str):
    groove_bg = "rgba(255, 255, 255, 34)" if is_dark else "rgba(24, 24, 27, 38)"
    handle_bg = "#18181B" if is_dark else "#FFFFFF"
    win.opacity_slider.setStyleSheet(f"""
        QSlider::groove:horizontal {{
            height: 5px;
            background: {groove_bg};
            border-radius: 2px;
        }}
        QSlider::sub-page:horizontal {{
            background: {rose_accent};
            border-radius: 2px;
        }}
        QSlider::handle:horizontal {{
            background: {handle_bg};
            border: 2px solid {rose_accent};
            width: 13px;
            height: 13px;
            margin: -4px 0;
            border-radius: 7px;
        }}
        QSlider::handle:horizontal:hover {{
            border: 2px solid {orange_accent};
        }}
    """)

    for btn, p_val in win.preset_buttons:
        if p_val == t:
            btn.setStyleSheet(f"""
                QPushButton {{
                    {FONT_STYLE_BASE}
                    background-color: {PALETTE_ROSE};
                    color: #FFFFFF;
                    border: none;
                    border-radius: 5px;
                    padding: 3px 6px;
                }}
            """)
        else:
            p_bg = "rgba(255, 255, 255, 18)" if is_dark else "rgba(24, 24, 27, 14)"
            p_fg = "#E4E4E7" if is_dark else PALETTE_BLACK
            p_hv = "rgba(244, 63, 94, 34)" if is_dark else "rgba(225, 29, 72, 24)"
            btn.setStyleSheet(f"""
                QPushButton {{
                    {FONT_STYLE_BASE}
                    background-color: {p_bg};
                    color: {p_fg};
                    border: none;
                    border-radius: 5px;
                    padding: 3px 6px;
                }}
                QPushButton:hover {{
                    background-color: {p_hv};
                    color: {rose_accent};
                }}
            """)


def apply_transparency_theme(win, transparency: int, save: bool = True):
    t = clamp_transparency(transparency)
    win.transparency = t
    opacity_pct = 100 - t
    is_dark = (t > 0)

    win.opacity_val_lbl.setText("0% (白底)" if t == 0 else f"{t}% (可见{opacity_pct}%)")

    rose_accent = PALETTE_ROSE_LIGHT if is_dark else PALETTE_ROSE
    orange_accent = PALETTE_ORANGE_LIGHT if is_dark else PALETTE_ORANGE
    rose_pill_bg = "rgba(244, 63, 94, 34)" if is_dark else "rgba(225, 29, 72, 24)"

    win.cp_title_lbl.setStyleSheet(
        f"{FONT_STYLE_BASE} color: {'#F4F4F5' if is_dark else PALETTE_BLACK}; background: transparent; border: none;"
    )
    win.opacity_val_lbl.setStyleSheet(
        f"{FONT_STYLE_BASE} color: {rose_accent}; background: {rose_pill_bg}; border-radius: 5px; padding: 2px 7px;"
    )
    _apply_slider_and_presets(win, t, is_dark, rose_accent, orange_accent)

    if not is_dark:
        win.shadow_effect.setEnabled(True)
        win.card.setStyleSheet(f"""
            QWidget#mainCard {{
                {FONT_STYLE_BASE}
                background-color: #FFFFFF;
                border: none;
                border-radius: 12px;
            }}
        """)
        sec_bg = "#FAFAFA"
        sec_bd = "1px solid #ECECEE"
        ctrl_bg = "#F4F4F5"
        ctrl_hover = "#E4E4E7"
        text_fg = PALETTE_BLACK
        sub_fg = PALETTE_BLACK_SUB
        scroll_col = "rgba(24, 24, 27, 70)"
    else:
        win.shadow_effect.setEnabled(False)
        card_alpha = max(13, int(round(255 * opacity_pct / 100.0)))
        edge_alpha = max(16, min(52, int(card_alpha * 0.22)))
        sub_alpha = max(12, min(28, int(card_alpha * 0.12)))
        ctrl_alpha = max(14, min(32, int(card_alpha * 0.15)))
        ctrl_hv_alpha = max(24, min(48, int(card_alpha * 0.24)))

        win.card.setStyleSheet(f"""
            QWidget#mainCard {{
                {FONT_STYLE_BASE}
                background-color: rgba(18, 20, 24, {card_alpha});
                border: 1px solid rgba(255, 255, 255, {edge_alpha});
                border-radius: 12px;
            }}
        """)
        sec_bg = f"rgba(255, 255, 255, {sub_alpha})"
        sec_bd = f"1px solid rgba(255, 255, 255, {max(14, min(40, int(card_alpha * 0.16)))})"
        ctrl_bg = f"rgba(255, 255, 255, {ctrl_alpha})"
        ctrl_hover = f"rgba(255, 255, 255, {ctrl_hv_alpha})"
        text_fg = "#F4F4F5"
        sub_fg = "#A1A1AA"
        scroll_col = "rgba(255, 255, 255, 58)"

    win.setting_panel.setStyleSheet(f"""
        QFrame#settingPanel {{
            background-color: {sec_bg};
            border: {sec_bd};
            border-radius: 8px;
        }}
    """)
    for sec in (win.sec_naming, win.sec_targets, win.sec_filter, win.sec_preview):
        sec.setStyleSheet(f"""
            QFrame#subSection {{
                background-color: {sec_bg};
                border: {sec_bd};
                border-radius: 9px;
            }}
        """)

    for lbl in (win.lbl_script_name, win.lbl_md_name, win.lbl_title, win.prv_info_lbl):
        lbl.setStyleSheet(f"{FONT_STYLE_BASE} color: {sub_fg}; background: transparent; border: none;")

    input_style = f"""
        QLineEdit {{
            {FONT_STYLE_BASE}
            background-color: {ctrl_bg};
            color: {text_fg};
            border: none;
            outline: none;
            border-radius: 6px;
            padding: 5px 9px;
        }}
        QLineEdit:focus {{ background-color: {ctrl_hover}; }}
        QLineEdit:disabled {{ color: {sub_fg}; }}
    """
    for inp in (
        win.input_script_name,
        win.input_md_name,
        win.input_project_title,
        win.input_exts,
        win.input_ignore_dirs,
    ):
        inp.setStyleSheet(input_style)

    win.add_unified_btn.setStyleSheet(f"""
        QPushButton {{
            {FONT_STYLE_BASE}
            background-color: {PALETTE_ROSE};
            color: #FFFFFF;
            border: none;
            border-radius: 6px;
            padding: 4px 12px;
        }}
        QPushButton:hover {{ background-color: {PALETTE_ROSE_DEEP}; }}
    """)

    sub_btn_style = f"""
        QPushButton {{
            {FONT_STYLE_BASE}
            background-color: {ctrl_bg};
            color: {text_fg};
            border: none;
            border-radius: 6px;
            padding: 4px 10px;
        }}
        QPushButton:hover {{ background-color: {ctrl_hover}; color: {rose_accent}; }}
        QPushButton:disabled {{ color: {sub_fg}; }}
    """
    compact_btn_style = f"""
        QPushButton {{
            {FONT_STYLE_BASE}
            background-color: {ctrl_bg};
            color: {text_fg};
            border: none;
            border-radius: 5px;
            padding: 2px 9px;
        }}
        QPushButton:hover {{ background-color: {ctrl_hover}; color: {rose_accent}; }}
        QPushButton:disabled {{ color: {sub_fg}; }}
    """
    win.paste_btn.setStyleSheet(sub_btn_style)
    win.copy_code_btn.setStyleSheet(sub_btn_style)
    win.pick_ignore_btn.setStyleSheet(compact_btn_style)
    win.reset_ignore_btn.setStyleSheet(compact_btn_style)

    win.count_lbl.setStyleSheet(
        f"{FONT_STYLE_BASE} color: {rose_accent}; background: {rose_pill_bg}; border-radius: 5px; padding: 2px 8px;"
    )
    win.empty_drop_lbl.setStyleSheet(f"{FONT_STYLE_BASE} color: {sub_fg}; background: transparent; border: none;")

    win.list_widget.setStyleSheet(f"""
        QListWidget {{ background-color: transparent; border: none; outline: none; }}
        QListWidget::item {{ background-color: transparent; border: none; padding: 0px; }}
        QScrollBar:vertical {{ width: 5px; background: transparent; }}
        QScrollBar::handle:vertical {{ background: {scroll_col}; border-radius: 2px; min-height: 24px; }}
        QScrollBar::add-line:vertical, QScrollBar::sub-line:vertical {{ height: 0px; }}
    """)
    win.txt_preview.setStyleSheet(f"""
        QPlainTextEdit {{
            {FONT_STYLE_BASE}
            background-color: {ctrl_bg};
            color: {text_fg};
            border: none;
            border-radius: 7px;
            padding: 8px;
        }}
        QScrollBar:vertical {{ width: 6px; background: transparent; }}
        QScrollBar::handle:vertical {{ background: {scroll_col}; border-radius: 3px; }}
        QScrollBar:horizontal {{ height: 6px; background: transparent; }}
        QScrollBar::handle:horizontal {{ background: {scroll_col}; border-radius: 3px; }}
    """)

    checkbox_style = f"""
        QCheckBox {{
            {FONT_STYLE_BASE}
            color: {text_fg};
            background: transparent;
            spacing: 6px;
        }}
    """
    for chk in (win.chk_all_text, win.chk_image_index, win.chk_ignore_dirs):
        chk.setStyleSheet(checkbox_style)

    win.min_btn.setStyleSheet(f"""
        QPushButton {{ {FONT_STYLE_BASE} background-color: transparent; color: {sub_fg}; border: none; border-radius: 6px; }}
        QPushButton:hover {{ background-color: {ctrl_hover}; color: {text_fg}; }}
    """)
    win.win_close_btn.setStyleSheet(f"""
        QPushButton {{ {FONT_STYLE_BASE} background-color: transparent; color: {sub_fg}; border: none; border-radius: 6px; }}
        QPushButton:hover {{ background-color: rgba(244, 63, 94, 42); color: {rose_accent}; }}
    """)

    test_bg = "rgba(251, 146, 60, 32)" if is_dark else "rgba(194, 65, 12, 24)"
    test_hv = "rgba(251, 146, 60, 52)" if is_dark else "rgba(194, 65, 12, 42)"
    win.test_run_btn.setStyleSheet(f"""
        QPushButton {{
            {FONT_STYLE_BASE}
            background-color: {test_bg};
            color: {orange_accent};
            border: none;
            border-radius: 6px;
            padding: 6px 14px;
        }}
        QPushButton:hover {{ background-color: {test_hv}; }}
    """)
    win.generate_btn.setStyleSheet(f"""
        QPushButton {{
            {FONT_STYLE_BASE}
            background-color: {PALETTE_ROSE};
            color: #FFFFFF;
            border: none;
            border-radius: 6px;
            padding: 6px 16px;
        }}
        QPushButton:hover {{ background-color: {PALETTE_ROSE_DEEP}; }}
    """)

    win.status_lbl.setStyleSheet(f"{FONT_STYLE_BASE} color: {sub_fg}; background: transparent;")
    update_tab_buttons(win)
    update_setting_btn_style(win)
    apply_clear_btn_style(win)

    cur_row = win.list_widget.currentRow()
    for i in range(win.list_widget.count()):
        item = win.list_widget.item(i)
        w = win.list_widget.itemWidget(item)
        if isinstance(w, TargetRowWidget):
            w.update_style(i == cur_row, t)

    if save:
        win.save_config_timer.start(220)