# -*- coding: utf-8 -*-
"""
统一主题与 QSS 生成器
配色与透明度切换规则对齐 window_list_server.py：
- 0% 透明度：纯白实体卡片 (#FFFFFF) + 阴影
- 1%~95% 透明度：深黑灰通透玻璃 (rgba(18, 20, 24, alpha))，最低保留 5% 不透明度
"""

from __future__ import annotations

from .constants import (
    FONT_STYLE_BASE,
    PALETTE_BLACK,
    PALETTE_BLACK_SUB,
    PALETTE_ORANGE,
    PALETTE_ORANGE_DEEP,
    PALETTE_ORANGE_LIGHT,
    PALETTE_ROSE,
    PALETTE_ROSE_DEEP,
    PALETTE_ROSE_LIGHT,
    clamp_transparency,
)


def format_transparency_label(transparency: int) -> str:
    """生成与 window_list_server.py 一致的透明度状态文案。"""
    t = clamp_transparency(transparency)
    if t == 0:
        return "0% (白底)"
    if t == 95:
        return "95% (最低5%可见)"
    return f"{t}% (可见{100 - t}%)"


def build_palette(transparency: int) -> dict:
    """根据透明度数值 (0~95) 计算当前主题的全部颜色令牌。"""
    t = clamp_transparency(transparency)
    opacity_pct = 100 - t
    is_dark = t > 0

    if not is_dark:
        return {
            "transparency": t,
            "opacity_pct": opacity_pct,
            "is_dark": False,
            "card_bg": "#FFFFFF",
            "card_border": "none",
            "section_bg": "#FAFAFA",
            "section_border": "1px solid #E4E4E7",
            "ctrl_bg": "#F4F4F5",
            "ctrl_hover": "#E4E4E7",
            "ctrl_active": "#D4D4D8",
            "text_primary": PALETTE_BLACK,
            "text_secondary": PALETTE_BLACK_SUB,
            "text_muted": "#71717A",
            "text_dim": "#A1A1AA",
            "rose": PALETTE_ROSE,
            "rose_solid": PALETTE_ROSE,
            "rose_deep": PALETTE_ROSE_DEEP,
            "rose_bg": "rgba(225, 29, 72, 22)",
            "rose_hover": "rgba(225, 29, 72, 38)",
            "orange": PALETTE_ORANGE,
            "orange_solid": PALETTE_ORANGE,
            "orange_deep": PALETTE_ORANGE_DEEP,
            "orange_bg": "rgba(194, 65, 12, 22)",
            "orange_hover": "rgba(194, 65, 12, 38)",
            "count_bg": PALETTE_BLACK,
            "count_fg": "#FFFFFF",
            "count_border": "none",
            "scroll_thumb": "rgba(24, 24, 27, 70)",
            "scroll_thumb_hover": "rgba(24, 24, 27, 110)",
            "popup_bg": "#FAFAFA",
            "popup_border": "1px solid #D4D4D8",
            "popup_fg": PALETTE_BLACK,
            "divider": "rgba(24, 24, 27, 22)",
            "row_bg": "#FFFFFF",
            "row_border": "1px solid #E8E8EC",
            "row_off_bg": "#F7F7F8",
            "row_hover_bg": "rgba(24, 24, 27, 10)",
            "row_hover_border": "1px solid rgba(225, 29, 72, 76)",
            "row_gemini_hover_border": "1px solid rgba(194, 65, 12, 82)",
            "editor_bg": "#F4F4F5",
            "editor_focus_bg": "#ECECEF",
            "hint_fg": PALETTE_ORANGE,
            "list_sel_bg": "rgba(225, 29, 72, 22)",
            "list_sel_border": PALETTE_ROSE,
            "list_hover_bg": "rgba(24, 24, 27, 12)",
            "chk_border": "rgba(24, 24, 27, 92)",
            "chk_bg": "#FFFFFF",
            "handle_bg": "#FFFFFF",
            "groove_bg": "rgba(24, 24, 27, 38)",
            "shadow_alpha": 48,
        }

    card_alpha = max(13, int(round(255 * opacity_pct / 100.0)))
    edge_alpha = max(16, min(52, int(card_alpha * 0.22)))
    sub_alpha = max(12, min(30, int(card_alpha * 0.14)))
    sub_hover = max(22, min(48, int(card_alpha * 0.24)))
    sec_alpha = max(10, min(28, int(card_alpha * 0.12)))
    sec_edge = max(14, min(42, int(card_alpha * 0.18)))
    row_alpha = max(10, min(24, int(card_alpha * 0.11)))
    row_off_alpha = max(5, min(14, int(card_alpha * 0.06)))
    row_edge = max(14, min(38, int(card_alpha * 0.16)))

    return {
        "transparency": t,
        "opacity_pct": opacity_pct,
        "is_dark": True,
        "card_bg": f"rgba(18, 20, 24, {card_alpha})",
        "card_border": f"1px solid rgba(255, 255, 255, {edge_alpha})",
        "section_bg": f"rgba(255, 255, 255, {sec_alpha})",
        "section_border": f"1px solid rgba(255, 255, 255, {sec_edge})",
        "ctrl_bg": f"rgba(255, 255, 255, {sub_alpha})",
        "ctrl_hover": f"rgba(255, 255, 255, {sub_hover})",
        "ctrl_active": f"rgba(255, 255, 255, {min(64, sub_hover + 14)})",
        "text_primary": "#F4F4F5",
        "text_secondary": "#D4D4D8",
        "text_muted": "#A1A1AA",
        "text_dim": "#71717A",
        "rose": PALETTE_ROSE_LIGHT,
        "rose_solid": PALETTE_ROSE,
        "rose_deep": PALETTE_ROSE_DEEP,
        "rose_bg": "rgba(244, 63, 94, 34)",
        "rose_hover": "rgba(244, 63, 94, 54)",
        "orange": PALETTE_ORANGE_LIGHT,
        "orange_solid": PALETTE_ORANGE,
        "orange_deep": PALETTE_ORANGE_DEEP,
        "orange_bg": "rgba(251, 146, 60, 32)",
        "orange_hover": "rgba(251, 146, 60, 52)",
        "count_bg": f"rgba(255, 255, 255, {max(18, min(42, int(card_alpha * 0.18)))})",
        "count_fg": "#F4F4F5",
        "count_border": f"1px solid rgba(255, 255, 255, {max(16, min(44, int(card_alpha * 0.20)))})",
        "scroll_thumb": "rgba(255, 255, 255, 58)",
        "scroll_thumb_hover": "rgba(255, 255, 255, 96)",
        "popup_bg": "#181A1F",
        "popup_border": "1px solid rgba(255, 255, 255, 36)",
        "popup_fg": "#F4F4F5",
        "divider": "rgba(255, 255, 255, 22)",
        "row_bg": f"rgba(255, 255, 255, {row_alpha})",
        "row_border": f"1px solid rgba(255, 255, 255, {row_edge})",
        "row_off_bg": f"rgba(255, 255, 255, {row_off_alpha})",
        "row_hover_bg": "rgba(244, 63, 94, 24)",
        "row_hover_border": "1px solid rgba(251, 113, 133, 86)",
        "row_gemini_hover_border": "1px solid rgba(251, 146, 60, 90)",
        "editor_bg": f"rgba(255, 255, 255, {sub_alpha})",
        "editor_focus_bg": f"rgba(255, 255, 255, {sub_hover})",
        "hint_fg": PALETTE_ORANGE_LIGHT,
        "list_sel_bg": "rgba(244, 63, 94, 38)",
        "list_sel_border": PALETTE_ROSE_LIGHT,
        "list_hover_bg": "rgba(255, 255, 255, 20)",
        "chk_border": "rgba(255, 255, 255, 95)",
        "chk_bg": "rgba(24, 24, 27, 80)",
        "handle_bg": "#18181B",
        "groove_bg": "rgba(255, 255, 255, 34)",
        "shadow_alpha": 0,
    }


def build_dialog_palette(parent_transparency: int) -> dict:
    """弹窗透明度收敛到易读区间：浅色保持纯白，深色最高 18% 透明以保证表单清晰。"""
    t = clamp_transparency(parent_transparency)
    if t <= 0:
        return build_palette(0)
    return build_palette(min(t, 18))


def build_scrollbar_qss(p: dict) -> str:
    return f"""
        QScrollBar:vertical {{
            width: 5px;
            background: transparent;
            margin: 2px 0px;
        }}
        QScrollBar::handle:vertical {{
            background: {p["scroll_thumb"]};
            border-radius: 2px;
            min-height: 24px;
        }}
        QScrollBar::handle:vertical:hover {{
            background: {p["scroll_thumb_hover"]};
        }}
        QScrollBar::add-line:vertical, QScrollBar::sub-line:vertical {{
            height: 0px;
        }}
        QScrollBar::add-page:vertical, QScrollBar::sub-page:vertical {{
            background: transparent;
        }}
        QScrollBar:horizontal {{
            height: 5px;
            background: transparent;
            margin: 0px 2px;
        }}
        QScrollBar::handle:horizontal {{
            background: {p["scroll_thumb"]};
            border-radius: 2px;
            min-width: 24px;
        }}
        QScrollBar::handle:horizontal:hover {{
            background: {p["scroll_thumb_hover"]};
        }}
        QScrollBar::add-line:horizontal, QScrollBar::sub-line:horizontal {{
            width: 0px;
        }}
        QScrollBar::add-page:horizontal, QScrollBar::sub-page:horizontal {{
            background: transparent;
        }}
    """


def build_main_card_qss(p: dict, object_name: str = "mainCard", radius: int = 12) -> str:
    return f"""
        QWidget#{object_name} {{
            {FONT_STYLE_BASE}
            background-color: {p["card_bg"]};
            border: {p["card_border"]};
            border-radius: {radius}px;
        }}
        QToolTip {{
            {FONT_STYLE_BASE}
            background-color: {p["popup_bg"]};
            color: {p["popup_fg"]};
            border: {p["popup_border"]};
            border-radius: 5px;
            padding: 3px 7px;
        }}
    """


def build_section_panel_qss(p: dict, object_name: str = "sectionPanel", radius: int = 10) -> str:
    return f"""
        QFrame#{object_name} {{
            background-color: {p["section_bg"]};
            border: {p["section_border"]};
            border-radius: {radius}px;
        }}
    """


def build_setting_panel_qss(p: dict) -> str:
    return build_section_panel_qss(p, object_name="settingPanel", radius=9)


def build_pill_label_qss(p: dict, variant: str = "neutral", padding: str = "2px 7px", radius: int = 5) -> str:
    if variant == "count":
        bg, fg, bd = p["count_bg"], p["count_fg"], p["count_border"]
    elif variant == "rose":
        bg, fg, bd = p["rose_bg"], p["rose"], "none"
    elif variant == "orange":
        bg, fg, bd = p["orange_bg"], p["orange"], "none"
    else:
        bg, fg, bd = p["ctrl_bg"], p["text_secondary"], "none"
    return (
        f"{FONT_STYLE_BASE} color: {fg}; background-color: {bg}; "
        f"border: {bd}; border-radius: {radius}px; padding: {padding};"
    )


def build_button_qss(
    p: dict,
    variant: str = "neutral",
    padding: str = "4px 10px",
    radius: int = 6,
) -> str:
    if variant == "rose":
        bg, hv, fg, bd = p["rose_bg"], p["rose_hover"], p["rose"], "none"
        hv_fg = fg
    elif variant == "rose_solid":
        bg, hv, fg, bd = PALETTE_ROSE, PALETTE_ROSE_DEEP, "#FFFFFF", "none"
        hv_fg = "#FFFFFF"
    elif variant == "orange":
        bg, hv, fg, bd = p["orange_bg"], p["orange_hover"], p["orange"], "none"
        hv_fg = fg
    elif variant == "orange_solid":
        bg, hv, fg, bd = PALETTE_ORANGE, PALETTE_ORANGE_DEEP, "#FFFFFF", "none"
        hv_fg = "#FFFFFF"
    elif variant == "tab_active":
        bg, hv, fg, bd = p["rose_bg"], p["rose_hover"], p["rose"], f"1px solid {p['rose']}"
        hv_fg = fg
    elif variant == "tab_inactive":
        bg, hv, fg, bd = p["ctrl_bg"], p["ctrl_hover"], p["text_primary"], "1px solid transparent"
        hv_fg = p["rose"]
    elif variant == "ghost":
        bg, hv, fg, bd = "transparent", p["ctrl_hover"], p["text_muted"], "none"
        hv_fg = p["text_primary"]
    elif variant == "ghost_rose":
        bg, hv, fg, bd = "transparent", p["rose_bg"], p["text_muted"], "none"
        hv_fg = p["rose"]
    elif variant == "ghost_orange":
        bg, hv, fg, bd = "transparent", p["orange_bg"], p["text_muted"], "none"
        hv_fg = p["orange"]
    else:
        bg, hv, fg, bd = p["ctrl_bg"], p["ctrl_hover"], p["text_primary"], "none"
        hv_fg = p["rose"]

    return f"""
        QPushButton {{
            {FONT_STYLE_BASE}
            background-color: {bg};
            color: {fg};
            border: {bd};
            border-radius: {radius}px;
            padding: {padding};
        }}
        QPushButton:hover {{
            background-color: {hv};
            color: {hv_fg};
        }}
        QPushButton:pressed {{
            background-color: {p["ctrl_active"]};
        }}
        QPushButton:disabled {{
            background-color: transparent;
            color: {p["text_dim"]};
        }}
    """


def build_line_edit_qss(p: dict, radius: int = 7, padding: str = "6px 10px") -> str:
    return f"""
        QLineEdit {{
            {FONT_STYLE_BASE}
            background-color: {p["editor_bg"]};
            color: {p["text_primary"]};
            selection-background-color: {p["rose_bg"]};
            selection-color: {p["rose"]};
            border: none;
            outline: none;
            border-radius: {radius}px;
            padding: {padding};
        }}
        QLineEdit:focus {{
            background-color: {p["editor_focus_bg"]};
            border: none;
            outline: none;
        }}
    """


def build_combo_box_qss(p: dict, min_width: int = 0) -> str:
    mw_rule = f"min-width: {min_width}px;" if min_width > 0 else ""
    return f"""
        QComboBox {{
            {FONT_STYLE_BASE}
            background-color: {p["ctrl_bg"]};
            color: {p["text_primary"]};
            border: none;
            border-radius: 6px;
            padding: 4px 10px;
            {mw_rule}
        }}
        QComboBox:hover {{
            background-color: {p["ctrl_hover"]};
        }}
        QComboBox::drop-down {{
            border: none;
            width: 18px;
        }}
        QComboBox QAbstractItemView {{
            {FONT_STYLE_BASE}
            background-color: {p["popup_bg"]};
            color: {p["popup_fg"]};
            border: {p["popup_border"]};
            selection-background-color: {p["rose_bg"]};
            selection-color: {p["rose"]};
            outline: none;
            padding: 3px;
        }}
    """


def build_text_area_qss(p: dict) -> str:
    scroll = build_scrollbar_qss(p)
    return f"""
        QTextEdit, QTextBrowser {{
            {FONT_STYLE_BASE}
            background-color: {p["editor_bg"]};
            color: {p["text_primary"]};
            selection-background-color: {p["rose_bg"]};
            selection-color: {p["rose"]};
            border: none;
            border-radius: 8px;
            padding: 8px 10px;
        }}
        QTextEdit:focus {{
            background-color: {p["editor_focus_bg"]};
            border: none;
        }}
        {scroll}
    """


def build_list_widget_qss(p: dict) -> str:
    scroll = build_scrollbar_qss(p)
    return f"""
        QListWidget {{
            {FONT_STYLE_BASE}
            background-color: transparent;
            border: none;
            outline: none;
        }}
        QListWidget::item {{
            color: {p["text_primary"]};
            background-color: transparent;
            border: none;
            border-left: 3px solid transparent;
            border-radius: 6px;
            padding: 8px 10px;
            margin: 1px 0px;
        }}
        QListWidget::item:hover {{
            background-color: {p["list_hover_bg"]};
        }}
        QListWidget::item:selected {{
            background-color: {p["list_sel_bg"]};
            color: {p["rose"]};
            font-weight: bold;
            border-left: 3px solid {p["list_sel_border"]};
        }}
        {scroll}
    """


def build_scroll_area_qss(p: dict) -> str:
    scroll = build_scrollbar_qss(p)
    return f"""
        QScrollArea {{
            background-color: transparent;
            border: none;
        }}
        QScrollArea > QWidget > QWidget {{
            background-color: transparent;
        }}
        {scroll}
    """


def build_slider_qss(p: dict) -> str:
    return f"""
        QSlider::groove:horizontal {{
            height: 5px;
            background: {p["groove_bg"]};
            border-radius: 2px;
        }}
        QSlider::sub-page:horizontal {{
            background: {p["rose"]};
            border-radius: 2px;
        }}
        QSlider::handle:horizontal {{
            background: {p["handle_bg"]};
            border: 2px solid {p["rose"]};
            width: 13px;
            height: 13px;
            margin: -4px 0;
            border-radius: 7px;
        }}
        QSlider::handle:horizontal:hover {{
            border: 2px solid {p["orange"]};
        }}
    """


def build_radio_qss(p: dict) -> str:
    return f"""
        QRadioButton {{
            {FONT_STYLE_BASE}
            color: {p["text_secondary"]};
            background: transparent;
            spacing: 7px;
        }}
        QRadioButton:hover {{
            color: {p["text_primary"]};
        }}
        QRadioButton::indicator {{
            width: 14px;
            height: 14px;
            border-radius: 7px;
            border: 1.5px solid {p["chk_border"]};
            background-color: {p["chk_bg"]};
        }}
        QRadioButton::indicator:checked {{
            border: 4px solid {p["rose"]};
            background-color: #FFFFFF;
        }}
    """


def build_splitter_qss(p: dict) -> str:
    return f"""
        QSplitter::handle {{
            background-color: {p["divider"]};
            border-radius: 2px;
            margin: 8px 2px;
        }}
        QSplitter::handle:hover {{
            background-color: {p["rose"]};
        }}
    """


def build_menu_qss(p: dict) -> str:
    return f"""
        QMenu {{
            {FONT_STYLE_BASE}
            background-color: {p["popup_bg"]};
            border: {p["popup_border"]};
            border-radius: 8px;
            padding: 4px;
        }}
        QMenu::item {{
            padding: 6px 18px;
            border-radius: 5px;
            color: {p["popup_fg"]};
        }}
        QMenu::item:selected {{
            background-color: {p["rose_bg"]};
            color: {p["rose"]};
        }}
        QMenu::separator {{
            height: 1px;
            background: {p["divider"]};
            margin: 4px 8px;
        }}
    """


def build_divider_qss(p: dict) -> str:
    return f"background-color: {p['divider']}; border: none;"