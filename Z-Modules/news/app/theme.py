# -*- coding: utf-8 -*-
"""
Theme tokens and QSS stylesheet builders (0% pure white / 1%~95% dark glass,
matching Z-Modules/window_list_server.py visual style).
"""

from dataclasses import dataclass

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


@dataclass(frozen=True)
class ThemeTokens:
    transparency: int
    opacity_pct: int
    is_dark: bool
    rose_accent: str
    orange_accent: str
    rose_pill_bg: str
    groove_bg: str
    handle_bg: str
    preset_idle_bg: str
    preset_idle_fg: str
    preset_idle_hv: str
    card_bg: str
    card_border: str
    ctrl_bg: str
    ctrl_hover: str
    text_fg: str
    sub_fg: str
    cp_bg: str
    cp_border: str
    ed_bg: str
    ed_border: str
    ed_inp_bg: str
    ed_inp_focus: str
    count_bg: str
    count_fg: str
    count_border: str
    scroll_col: str
    combo_popup_bg: str
    combo_popup_border: str
    combo_popup_fg: str
    chk_bd: str
    err_bg: str
    err_bd: str
    close_hv_bg: str
    rose_btn_bg: str
    rose_btn_hv: str
    orange_bg: str
    orange_hv: str
    disabled_fg: str


def format_opacity_label(transparency: int) -> str:
    if transparency == 0:
        return "0% (白底)"
    if transparency == 95:
        return "95% (最低5%可见)"
    return f"{transparency}% (可见{100 - transparency}%)"


def build_theme_tokens(transparency: int) -> ThemeTokens:
    t = max(0, min(95, int(transparency)))
    opacity_pct = 100 - t
    is_dark = t > 0

    if not is_dark:
        return ThemeTokens(
            transparency=t,
            opacity_pct=opacity_pct,
            is_dark=False,
            rose_accent=PALETTE_ROSE,
            orange_accent=PALETTE_ORANGE,
            rose_pill_bg="rgba(225, 29, 72, 24)",
            groove_bg="rgba(24, 24, 27, 38)",
            handle_bg="#FFFFFF",
            preset_idle_bg="rgba(24, 24, 27, 14)",
            preset_idle_fg=PALETTE_BLACK,
            preset_idle_hv="rgba(225, 29, 72, 24)",
            card_bg="#FFFFFF",
            card_border="none",
            ctrl_bg="#F4F4F5",
            ctrl_hover="#E4E4E7",
            text_fg=PALETTE_BLACK,
            sub_fg=PALETTE_BLACK_SUB,
            cp_bg="#FAFAFA",
            cp_border="1px solid #E4E4E7",
            ed_bg="#FAFAFA",
            ed_border="1px solid #D4D4D8",
            ed_inp_bg="#FFFFFF",
            ed_inp_focus="#F4F4F5",
            count_bg=PALETTE_BLACK,
            count_fg="#FFFFFF",
            count_border="none",
            scroll_col="rgba(24, 24, 27, 70)",
            combo_popup_bg="#FAFAFA",
            combo_popup_border="1px solid #D4D4D8",
            combo_popup_fg=PALETTE_BLACK,
            chk_bd="#A1A1AA",
            err_bg="rgba(225, 29, 72, 22)",
            err_bd="1px solid rgba(225, 29, 72, 72)",
            close_hv_bg="rgba(225, 29, 72, 26)",
            rose_btn_bg="rgba(225, 29, 72, 24)",
            rose_btn_hv="rgba(225, 29, 72, 42)",
            orange_bg="rgba(194, 65, 12, 26)",
            orange_hv="rgba(194, 65, 12, 46)",
            disabled_fg="#A1A1AA",
        )

    card_alpha = max(13, int(round(255 * opacity_pct / 100.0)))
    edge_alpha = max(18, min(56, int(card_alpha * 0.24)))
    sub_alpha = max(18, min(36, int(card_alpha * 0.16)))
    sub_hover = max(28, min(52, int(card_alpha * 0.26)))
    panel_alpha = max(220, card_alpha)

    return ThemeTokens(
        transparency=t,
        opacity_pct=opacity_pct,
        is_dark=True,
        rose_accent=PALETTE_ROSE_LIGHT,
        orange_accent=PALETTE_ORANGE_LIGHT,
        rose_pill_bg="rgba(244, 63, 94, 34)",
        groove_bg="rgba(255, 255, 255, 34)",
        handle_bg="#18181B",
        preset_idle_bg="rgba(255, 255, 255, 20)",
        preset_idle_fg="#E4E4E7",
        preset_idle_hv="rgba(244, 63, 94, 34)",
        card_bg=f"rgba(18, 20, 24, {card_alpha})",
        card_border=f"1px solid rgba(255, 255, 255, {edge_alpha})",
        ctrl_bg=f"rgba(255, 255, 255, {sub_alpha})",
        ctrl_hover=f"rgba(255, 255, 255, {sub_hover})",
        text_fg="#F4F4F5",
        sub_fg="#A1A1AA",
        cp_bg=f"rgba(24, 26, 32, {panel_alpha})",
        cp_border="1px solid rgba(255, 255, 255, 42)",
        ed_bg=f"rgba(24, 26, 32, {max(230, card_alpha)})",
        ed_border="1px solid rgba(255, 255, 255, 48)",
        ed_inp_bg="rgba(255, 255, 255, 22)",
        ed_inp_focus="rgba(255, 255, 255, 34)",
        count_bg=f"rgba(255, 255, 255, {max(22, min(46, int(card_alpha * 0.20)))})",
        count_fg="#F4F4F5",
        count_border=f"1px solid rgba(255, 255, 255, {max(18, min(44, int(card_alpha * 0.20)))})",
        scroll_col="rgba(255, 255, 255, 62)",
        combo_popup_bg="#181A1F",
        combo_popup_border="1px solid rgba(255, 255, 255, 42)",
        combo_popup_fg="#F4F4F5",
        chk_bd="rgba(255, 255, 255, 96)",
        err_bg="rgba(225, 29, 72, 42)",
        err_bd="1px solid rgba(251, 113, 133, 96)",
        close_hv_bg="rgba(244, 63, 94, 38)",
        rose_btn_bg="rgba(244, 63, 94, 34)",
        rose_btn_hv="rgba(244, 63, 94, 54)",
        orange_bg="rgba(251, 146, 60, 32)",
        orange_hv="rgba(251, 146, 60, 52)",
        disabled_fg="#71717A",
    )


def build_setting_btn_css(tokens: ThemeTokens, is_open: bool) -> str:
    if is_open:
        bg = "rgba(244, 63, 94, 42)" if tokens.is_dark else "rgba(225, 29, 72, 26)"
        hv = "rgba(244, 63, 94, 62)" if tokens.is_dark else "rgba(225, 29, 72, 42)"
        return f"""
            QPushButton {{
                {FONT_STYLE_BASE}
                background-color: {bg};
                color: {tokens.rose_accent};
                border: none;
                outline: none;
                border-radius: 6px;
                padding: 3px 9px;
            }}
            QPushButton:hover {{
                background-color: {hv};
            }}
        """
    bg = "rgba(255, 255, 255, 20)" if tokens.is_dark else "#F4F4F5"
    fg = "#E4E4E7" if tokens.is_dark else PALETTE_BLACK
    hv = "rgba(255, 255, 255, 36)" if tokens.is_dark else "#E4E4E7"
    return f"""
        QPushButton {{
            {FONT_STYLE_BASE}
            background-color: {bg};
            color: {fg};
            border: none;
            outline: none;
            border-radius: 6px;
            padding: 3px 9px;
        }}
        QPushButton:hover {{
            background-color: {hv};
            color: {tokens.rose_accent};
        }}
    """


def build_menu_css(is_dark: bool) -> str:
    bg = "#181A1F" if is_dark else "#FAFAFA"
    bd = "1px solid rgba(255, 255, 255, 36)" if is_dark else "1px solid #D4D4D8"
    fg = "#F4F4F5" if is_dark else PALETTE_BLACK
    sel_bg = "rgba(244, 63, 94, 42)" if is_dark else "rgba(225, 29, 72, 26)"
    sel_fg = PALETTE_ROSE_LIGHT if is_dark else PALETTE_ROSE
    return f"""
        QMenu {{
            {FONT_STYLE_BASE}
            background-color: {bg};
            border: {bd};
            border-radius: 8px;
            padding: 4px;
        }}
        QMenu::item {{
            padding: 6px 18px;
            border-radius: 5px;
            color: {fg};
        }}
        QMenu::item:selected {{
            background-color: {sel_bg};
            color: {sel_fg};
        }}
    """


def build_tray_menu_css() -> str:
    return build_menu_css(is_dark=True)


def build_popup_stylesheets(tokens: ThemeTokens) -> dict:
    return {
        "main_card": f"""
            QWidget#mainCard {{
                {FONT_STYLE_BASE}
                background-color: {tokens.card_bg};
                border: {tokens.card_border};
                border-radius: 12px;
            }}
        """,
        "setting_panel": f"""
            QFrame#settingPanel {{
                background-color: {tokens.cp_bg};
                border: {tokens.cp_border};
                border-radius: 8px;
            }}
        """,
        "cp_title": f"{FONT_STYLE_BASE} color: {tokens.text_fg}; background: transparent; border: none;",
        "def_browser_lbl": f"{FONT_STYLE_BASE} color: {tokens.sub_fg}; background: transparent; border: none;",
        "opacity_val": (
            f"{FONT_STYLE_BASE} color: {tokens.rose_accent}; background: {tokens.rose_pill_bg}; "
            f"border-radius: 5px; padding: 2px 7px;"
        ),
        "slider": f"""
            QSlider::groove:horizontal {{
                height: 5px;
                background: {tokens.groove_bg};
                border-radius: 2px;
            }}
            QSlider::sub-page:horizontal {{
                background: {tokens.rose_accent};
                border-radius: 2px;
            }}
            QSlider::handle:horizontal {{
                background: {tokens.handle_bg};
                border: 2px solid {tokens.rose_accent};
                width: 13px;
                height: 13px;
                margin: -4px 0;
                border-radius: 7px;
            }}
            QSlider::handle:horizontal:hover {{
                border: 2px solid {tokens.orange_accent};
            }}
        """,
        "preset_active": f"""
            QPushButton {{
                {FONT_STYLE_BASE}
                background-color: {PALETTE_ROSE};
                color: #FFFFFF;
                border: none;
                outline: none;
                border-radius: 5px;
                padding: 3px 6px;
            }}
        """,
        "preset_idle": f"""
            QPushButton {{
                {FONT_STYLE_BASE}
                background-color: {tokens.preset_idle_bg};
                color: {tokens.preset_idle_fg};
                border: none;
                outline: none;
                border-radius: 5px;
                padding: 3px 6px;
            }}
            QPushButton:hover {{
                background-color: {tokens.preset_idle_hv};
                color: {tokens.rose_accent};
            }}
        """,
        "error_bar": f"""
            QFrame#errorBar {{
                background-color: {tokens.err_bg};
                border: {tokens.err_bd};
                border-radius: 8px;
            }}
        """,
        "error_lbl": f"{FONT_STYLE_BASE} color: {tokens.rose_accent}; background: transparent; border: none;",
        "confirm_bar": f"""
            QFrame#confirmBar {{
                background-color: {tokens.ed_bg};
                border: {tokens.err_bd};
                border-radius: 8px;
            }}
        """,
        "confirm_lbl": f"{FONT_STYLE_BASE} color: {tokens.text_fg}; background: transparent; border: none;",
        "editor_panel": f"""
            QFrame#editorPanel {{
                background-color: {tokens.ed_bg};
                border: {tokens.ed_border};
                border-radius: 8px;
            }}
            QLabel {{
                {FONT_STYLE_BASE}
                color: {tokens.sub_fg};
                background: transparent;
                border: none;
            }}
            QLineEdit {{
                {FONT_STYLE_BASE}
                background-color: {tokens.ed_inp_bg};
                color: {tokens.text_fg};
                selection-background-color: {PALETTE_ROSE};
                selection-color: #FFFFFF;
                border: none;
                outline: none;
                border-radius: 6px;
                padding: 5px 9px;
            }}
            QLineEdit:focus {{
                background-color: {tokens.ed_inp_focus};
                border: none;
                outline: none;
            }}
            QLineEdit:read-only {{
                color: {tokens.sub_fg};
            }}
            QComboBox {{
                {FONT_STYLE_BASE}
                background-color: {tokens.ed_inp_bg};
                color: {tokens.text_fg};
                border: none;
                outline: none;
                border-radius: 6px;
                padding: 4px 8px;
            }}
            QComboBox:hover {{
                background-color: {tokens.ed_inp_focus};
            }}
            QComboBox QLineEdit {{
                background: transparent;
                padding: 0px 2px;
                border-radius: 0px;
            }}
            QComboBox::drop-down {{
                border: none;
            }}
            QComboBox QAbstractItemView {{
                background-color: {tokens.combo_popup_bg};
                color: {tokens.combo_popup_fg};
                border: {tokens.combo_popup_border};
                selection-background-color: rgba(244, 63, 94, 42);
                selection-color: {tokens.rose_accent};
                outline: none;
            }}
            QCheckBox {{
                {FONT_STYLE_BASE}
                color: {tokens.text_fg};
                background: transparent;
                spacing: 6px;
            }}
            QCheckBox::indicator {{
                width: 14px;
                height: 14px;
                border-radius: 4px;
                border: 1px solid {tokens.chk_bd};
                background: transparent;
            }}
            QCheckBox::indicator:checked {{
                background-color: {PALETTE_ROSE};
                border: 1px solid {PALETTE_ROSE};
            }}
        """,
        "editor_title": f"{FONT_STYLE_BASE} color: {tokens.orange_accent}; background: transparent; border: none;",
        "editor_err": f"{FONT_STYLE_BASE} color: {tokens.rose_accent}; background: transparent; border: none;",
        "count_lbl": (
            f"{FONT_STYLE_BASE} color: {tokens.count_fg}; background: {tokens.count_bg}; "
            f"border: {tokens.count_border}; border-radius: 5px; padding: 2px 8px;"
        ),
        "header_title": f"{FONT_STYLE_BASE} color: {tokens.text_fg}; background: transparent; border: none;",
        "cat_hdr_lbl": f"{FONT_STYLE_BASE} color: {tokens.sub_fg}; background: transparent; border: none;",
        "cat_info_lbl": f"{FONT_STYLE_BASE} color: {tokens.sub_fg}; background: transparent; border: none;",
        "close_icon_btn": f"""
            QPushButton {{
                {FONT_STYLE_BASE}
                background-color: transparent;
                color: {tokens.sub_fg};
                border: none;
                outline: none;
                border-radius: 6px;
            }}
            QPushButton:hover {{
                background-color: {tokens.close_hv_bg};
                color: {tokens.rose_accent};
            }}
        """,
        "def_browser_combo": f"""
            QComboBox {{
                {FONT_STYLE_BASE}
                background-color: {tokens.ctrl_bg};
                color: {tokens.text_fg};
                border: none;
                outline: none;
                border-radius: 6px;
                padding: 3px 9px;
                min-width: 92px;
            }}
            QComboBox:hover {{
                background-color: {tokens.ctrl_hover};
            }}
            QComboBox::drop-down {{
                border: none;
            }}
            QComboBox QAbstractItemView {{
                background-color: {tokens.combo_popup_bg};
                color: {tokens.combo_popup_fg};
                border: {tokens.combo_popup_border};
                selection-background-color: rgba(244, 63, 94, 42);
                selection-color: {tokens.rose_accent};
                outline: none;
            }}
        """,
        "search_input": f"""
            QLineEdit {{
                {FONT_STYLE_BASE}
                background-color: {tokens.ctrl_bg};
                color: {tokens.text_fg};
                selection-background-color: {PALETTE_ROSE};
                selection-color: #FFFFFF;
                border: none;
                outline: none;
                border-radius: 7px;
                padding: 6px 10px;
            }}
            QLineEdit:focus {{
                background-color: {tokens.ctrl_hover};
                border: none;
                outline: none;
            }}
        """,
        "list_widget": f"""
            QListWidget {{
                background-color: transparent;
                border: none;
                outline: none;
            }}
            QListWidget::item {{
                background-color: transparent;
                border: none;
                padding: 0px;
            }}
            QScrollBar:vertical {{
                width: 5px;
                background: transparent;
            }}
            QScrollBar::handle:vertical {{
                background: {tokens.scroll_col};
                border-radius: 2px;
                min-height: 24px;
            }}
            QScrollBar::add-line:vertical, QScrollBar::sub-line:vertical {{
                height: 0px;
            }}
        """,
        "subtle_btn": f"""
            QPushButton {{
                {FONT_STYLE_BASE}
                background-color: {tokens.ctrl_bg};
                color: {tokens.text_fg};
                border: none;
                outline: none;
                border-radius: 6px;
                padding: 4px 10px;
            }}
            QPushButton:hover {{
                background-color: {tokens.ctrl_hover};
                color: {tokens.rose_accent};
            }}
            QPushButton:disabled {{
                color: {tokens.disabled_fg};
            }}
        """,
        "primary_rose_btn": f"""
            QPushButton {{
                {FONT_STYLE_BASE}
                background-color: {PALETTE_ROSE};
                color: #FFFFFF;
                border: none;
                outline: none;
                border-radius: 6px;
                padding: 4px 14px;
            }}
            QPushButton:hover {{
                background-color: {PALETTE_ROSE_DEEP};
            }}
        """,
        "add_site_btn": f"""
            QPushButton {{
                {FONT_STYLE_BASE}
                background-color: {tokens.rose_btn_bg};
                color: {tokens.rose_accent};
                border: none;
                outline: none;
                border-radius: 6px;
                padding: 5px 12px;
            }}
            QPushButton:hover {{
                background-color: {tokens.rose_btn_hv};
            }}
            QPushButton:disabled {{
                color: {tokens.disabled_fg};
            }}
        """,
        "open_all_btn": f"""
            QPushButton {{
                {FONT_STYLE_BASE}
                background-color: {tokens.orange_bg};
                color: {tokens.orange_accent};
                border: none;
                outline: none;
                border-radius: 6px;
                padding: 5px 14px;
            }}
            QPushButton:hover {{
                background-color: {tokens.orange_hv};
            }}
            QPushButton:disabled {{
                color: {tokens.disabled_fg};
            }}
        """,
    }