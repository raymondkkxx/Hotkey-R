# -*- coding: utf-8 -*-
"""
双主题视觉系统 (参考 window_list_server.py):
- 0% 透明度: 纯白实体卡片 (#FFFFFF) + 柔和阴影
- 1%~95% 透明度: 黑灰通透玻璃 (rgba(18, 20, 24, alpha), 最低保留 5% 可见度)
- 统一强调色板: 黑 / 玫红 / 深橙
- 提供统一 QSS 生成器与矢量图标绘制
"""

from dataclasses import dataclass

from modules.config import (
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
from modules.qt_compat import (
    COLOR_TRANSPARENT,
    PEN_NONE,
    RENDER_AA,
    QBrush,
    QColor,
    QIcon,
    QPainter,
    QPen,
    QPixmap,
    QRectF,
)


@dataclass
class ThemeTokens:
    transparency: int
    opacity_pct: int
    is_dark: bool

    card_bg: str
    card_border: str
    panel_bg: str
    panel_border: str
    divider: str

    ctrl_bg: str
    ctrl_hover: str
    header_bg: str
    row_hover: str
    row_selected: str

    text_primary: str
    text_secondary: str
    text_muted: str

    rose: str
    rose_deep: str
    rose_soft_bg: str
    rose_soft_hover: str

    orange: str
    orange_deep: str
    orange_soft_bg: str
    orange_soft_hover: str

    badge_dark_bg: str
    badge_dark_fg: str
    badge_dark_border: str

    scrollbar_thumb: str
    menu_bg: str
    menu_border: str

    slider_groove: str
    slider_handle: str

    overlay_bg: str
    overlay_border: str
    chevron_color: str
    chevron_active: str


def build_theme_tokens(transparency: int) -> ThemeTokens:
    """根据透明度 (0~95) 动态计算全套视觉 Token"""
    t = clamp_transparency(transparency)
    opacity_pct = 100 - t
    is_dark = t > 0

    if not is_dark:
        return ThemeTokens(
            transparency=t,
            opacity_pct=opacity_pct,
            is_dark=False,
            card_bg="#FFFFFF",
            card_border="none",
            panel_bg="#FAFAFA",
            panel_border="1px solid #E4E4E7",
            divider="rgba(24, 24, 27, 20)",
            ctrl_bg="#F4F4F5",
            ctrl_hover="#E4E4E7",
            header_bg="#FAFAFA",
            row_hover="rgba(24, 24, 27, 13)",
            row_selected="rgba(225, 29, 72, 22)",
            text_primary=PALETTE_BLACK,
            text_secondary=PALETTE_BLACK_SUB,
            text_muted="#9CA3AF",
            rose=PALETTE_ROSE,
            rose_deep=PALETTE_ROSE_DEEP,
            rose_soft_bg="rgba(225, 29, 72, 22)",
            rose_soft_hover="rgba(225, 29, 72, 40)",
            orange=PALETTE_ORANGE,
            orange_deep=PALETTE_ORANGE_DEEP,
            orange_soft_bg="rgba(194, 65, 12, 22)",
            orange_soft_hover="rgba(194, 65, 12, 40)",
            badge_dark_bg=PALETTE_BLACK,
            badge_dark_fg="#FFFFFF",
            badge_dark_border="none",
            scrollbar_thumb="rgba(24, 24, 27, 72)",
            menu_bg="#FAFAFA",
            menu_border="1px solid #D4D4D8",
            slider_groove="rgba(24, 24, 27, 38)",
            slider_handle="#FFFFFF",
            overlay_bg="rgba(255, 241, 242, 228)",
            overlay_border=PALETTE_ROSE,
            chevron_color="#71717A",
            chevron_active=PALETTE_ROSE,
        )

    card_alpha = max(13, int(round(255 * opacity_pct / 100.0)))
    edge_alpha = max(16, min(52, int(card_alpha * 0.24)))
    sub_alpha = max(12, min(32, int(card_alpha * 0.14)))
    sub_hover = max(22, min(52, int(card_alpha * 0.25)))
    panel_alpha = max(14, min(36, int(card_alpha * 0.17)))
    header_alpha = max(12, min(28, int(card_alpha * 0.12)))
    divider_alpha = max(16, min(42, int(card_alpha * 0.18)))

    return ThemeTokens(
        transparency=t,
        opacity_pct=opacity_pct,
        is_dark=True,
        card_bg=f"rgba(18, 20, 24, {card_alpha})",
        card_border=f"1px solid rgba(255, 255, 255, {edge_alpha})",
        panel_bg=f"rgba(255, 255, 255, {panel_alpha})",
        panel_border=f"1px solid rgba(255, 255, 255, {max(16, min(46, int(card_alpha * 0.22)))})",
        divider=f"rgba(255, 255, 255, {divider_alpha})",
        ctrl_bg=f"rgba(255, 255, 255, {sub_alpha})",
        ctrl_hover=f"rgba(255, 255, 255, {sub_hover})",
        header_bg=f"rgba(255, 255, 255, {header_alpha})",
        row_hover="rgba(255, 255, 255, 20)",
        row_selected="rgba(244, 63, 94, 42)",
        text_primary="#F4F4F5",
        text_secondary="#A1A1AA",
        text_muted="#71717A",
        rose=PALETTE_ROSE_LIGHT,
        rose_deep=PALETTE_ROSE,
        rose_soft_bg="rgba(244, 63, 94, 34)",
        rose_soft_hover="rgba(244, 63, 94, 56)",
        orange=PALETTE_ORANGE_LIGHT,
        orange_deep=PALETTE_ORANGE,
        orange_soft_bg="rgba(251, 146, 60, 30)",
        orange_soft_hover="rgba(251, 146, 60, 52)",
        badge_dark_bg=f"rgba(255, 255, 255, {max(18, min(42, int(card_alpha * 0.20)))})",
        badge_dark_fg="#F4F4F5",
        badge_dark_border=f"1px solid rgba(255, 255, 255, {max(16, min(44, int(card_alpha * 0.22)))})",
        scrollbar_thumb="rgba(255, 255, 255, 62)",
        menu_bg="#181A1F",
        menu_border="1px solid rgba(255, 255, 255, 36)",
        slider_groove="rgba(255, 255, 255, 36)",
        slider_handle="#18181B",
        overlay_bg="rgba(24, 24, 27, 222)",
        overlay_border=PALETTE_ROSE_LIGHT,
        chevron_color="#A1A1AA",
        chevron_active=PALETTE_ROSE_LIGHT,
    )


def card_qss(tokens: ThemeTokens, obj_name: str = "mainCard") -> str:
    return f"""
        QWidget#{obj_name} {{
            {FONT_STYLE_BASE}
            background-color: {tokens.card_bg};
            border: {tokens.card_border};
            border-radius: 12px;
        }}
    """


def setting_panel_qss(tokens: ThemeTokens, obj_name: str = "settingPanel") -> str:
    return f"""
        QFrame#{obj_name} {{
            background-color: {tokens.panel_bg};
            border: {tokens.panel_border};
            border-radius: 8px;
        }}
    """


def pill_badge_qss(tokens: ThemeTokens, variant: str = "neutral") -> str:
    if variant == "dark":
        bg, fg, bd = tokens.badge_dark_bg, tokens.badge_dark_fg, tokens.badge_dark_border
    elif variant == "rose":
        bg, fg, bd = tokens.rose_soft_bg, tokens.rose, "none"
    elif variant == "orange":
        bg, fg, bd = tokens.orange_soft_bg, tokens.orange, "none"
    elif variant == "solid_rose":
        bg, fg, bd = PALETTE_ROSE, "#FFFFFF", "none"
    else:
        bg, fg, bd = tokens.ctrl_bg, tokens.text_primary, "none"

    return (
        f"{FONT_STYLE_BASE} color: {fg}; background-color: {bg}; "
        f"border: {bd}; border-radius: 6px; padding: 3px 9px;"
    )


def path_tag_qss(tokens: ThemeTokens, variant: str = "neutral") -> str:
    if variant == "orange":
        bg, fg = tokens.orange_soft_bg, tokens.orange
    elif variant == "rose":
        bg, fg = tokens.rose_soft_bg, tokens.rose
    else:
        bg, fg = tokens.ctrl_bg, tokens.text_primary
    return (
        f"{FONT_STYLE_BASE} color: {fg}; background-color: {bg}; "
        f"border: none; border-radius: 5px; padding: 2px 7px;"
    )


def button_qss(
    tokens: ThemeTokens,
    variant: str = "neutral",
    padding: str = "5px 12px",
    radius: int = 6,
) -> str:
    if variant == "primary_rose":
        bg, fg, hv, hv_fg = PALETTE_ROSE, "#FFFFFF", PALETTE_ROSE_DEEP, "#FFFFFF"
    elif variant == "soft_rose":
        bg, fg, hv, hv_fg = tokens.rose_soft_bg, tokens.rose, tokens.rose_soft_hover, tokens.rose
    elif variant == "soft_orange":
        bg, fg, hv, hv_fg = tokens.orange_soft_bg, tokens.orange, tokens.orange_soft_hover, tokens.orange
    elif variant == "ghost":
        bg, fg, hv, hv_fg = "transparent", tokens.text_secondary, tokens.ctrl_hover, tokens.text_primary
    elif variant == "win_close":
        bg, fg, hv, hv_fg = "transparent", tokens.text_secondary, tokens.rose_soft_hover, tokens.rose
    elif variant == "toggle_active":
        bg, fg, hv, hv_fg = tokens.rose_soft_bg, tokens.rose, tokens.rose_soft_hover, tokens.rose
    elif variant == "pin_active":
        bg, fg, hv, hv_fg = tokens.orange_soft_bg, tokens.orange, tokens.orange_soft_hover, tokens.orange
    else:
        bg, fg, hv, hv_fg = tokens.ctrl_bg, tokens.text_primary, tokens.ctrl_hover, tokens.rose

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
            background-color: {hv};
            color: {hv_fg};
        }}
        QPushButton:disabled {{
            color: {tokens.text_muted};
            background-color: {tokens.ctrl_bg};
        }}
    """


def search_input_qss(tokens: ThemeTokens) -> str:
    return f"""
        QLineEdit {{
            {FONT_STYLE_BASE}
            background-color: {tokens.ctrl_bg};
            color: {tokens.text_primary};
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
    """


def slider_qss(tokens: ThemeTokens) -> str:
    return f"""
        QSlider::groove:horizontal {{
            height: 5px;
            background: {tokens.slider_groove};
            border-radius: 2px;
        }}
        QSlider::sub-page:horizontal {{
            background: {tokens.rose};
            border-radius: 2px;
        }}
        QSlider::handle:horizontal {{
            background: {tokens.slider_handle};
            border: 2px solid {tokens.rose};
            width: 13px;
            height: 13px;
            margin: -4px 0;
            border-radius: 7px;
        }}
        QSlider::handle:horizontal:hover {{
            border: 2px solid {tokens.orange};
        }}
    """


def checkbox_qss(tokens: ThemeTokens) -> str:
    unchecked_bg = "rgba(255, 255, 255, 20)" if tokens.is_dark else "rgba(24, 24, 27, 16)"
    unchecked_bd = "rgba(255, 255, 255, 68)" if tokens.is_dark else "rgba(24, 24, 27, 72)"
    return f"""
        QCheckBox {{
            {FONT_STYLE_BASE}
            color: {tokens.text_primary};
            spacing: 6px;
            background: transparent;
            border: none;
        }}
        QCheckBox::indicator {{
            width: 14px;
            height: 14px;
            border-radius: 4px;
            background-color: {unchecked_bg};
            border: 1px solid {unchecked_bd};
        }}
        QCheckBox::indicator:hover {{
            border: 1px solid {tokens.rose};
        }}
        QCheckBox::indicator:checked {{
            background-color: {PALETTE_ROSE};
            border: 1px solid {PALETTE_ROSE};
        }}
    """


def tree_qss(tokens: ThemeTokens) -> str:
    return f"""
        QTreeWidget {{
            {FONT_STYLE_BASE}
            background-color: transparent;
            border: none;
            outline: none;
            color: {tokens.text_primary};
            alternate-background-color: transparent;
        }}
        QTreeWidget::item {{
            height: 30px;
            padding-top: 2px;
            padding-bottom: 2px;
            border: none;
            border-radius: 6px;
            background-color: transparent;
        }}
        QTreeWidget::item:hover {{
            background-color: {tokens.row_hover};
        }}
        QTreeWidget::item:selected {{
            background-color: {tokens.row_selected};
            color: {tokens.text_primary};
        }}
        QHeaderView {{
            background-color: transparent;
            border: none;
        }}
        QHeaderView::section {{
            {FONT_STYLE_BASE}
            background-color: {tokens.header_bg};
            color: {tokens.text_secondary};
            border: none;
            border-bottom: 1px solid {tokens.divider};
            padding: 6px 8px;
            font-weight: bold;
        }}
        QScrollBar:vertical {{
            width: 6px;
            background: transparent;
            margin: 2px 0;
        }}
        QScrollBar::handle:vertical {{
            background: {tokens.scrollbar_thumb};
            border-radius: 3px;
            min-height: 28px;
        }}
        QScrollBar::add-line:vertical, QScrollBar::sub-line:vertical {{
            height: 0px;
        }}
        QScrollBar::add-page:vertical, QScrollBar::sub-page:vertical {{
            background: transparent;
        }}
    """


def menu_qss(tokens: ThemeTokens) -> str:
    return f"""
        QMenu {{
            {FONT_STYLE_BASE}
            background-color: {tokens.menu_bg};
            border: {tokens.menu_border};
            border-radius: 8px;
            padding: 4px;
        }}
        QMenu::item {{
            padding: 6px 18px;
            border-radius: 5px;
            color: {tokens.text_primary};
        }}
        QMenu::item:selected {{
            background-color: {tokens.rose_soft_bg};
            color: {tokens.rose};
        }}
        QMenu::separator {{
            height: 1px;
            background: {tokens.divider};
            margin: 4px 8px;
        }}
    """


# -------------------- 矢量图标绘制 (零外部资源依赖) --------------------
def build_app_icon() -> QIcon:
    """绘制应用主图标 (黑底圆角 + 玫红/深橙/白 代码块矩阵)"""
    pm = QPixmap(64, 64)
    pm.fill(COLOR_TRANSPARENT)
    p = QPainter(pm)
    p.setRenderHint(RENDER_AA)
    p.setPen(PEN_NONE)

    p.setBrush(QBrush(QColor(PALETTE_BLACK)))
    p.drawRoundedRect(QRectF(4, 6, 56, 52), 12, 12)

    p.setBrush(QBrush(QColor(PALETTE_ROSE)))
    p.drawRoundedRect(QRectF(12, 15, 18, 8), 3, 3)
    p.setBrush(QBrush(QColor(PALETTE_ORANGE)))
    p.drawRoundedRect(QRectF(34, 15, 18, 8), 3, 3)

    p.setBrush(QBrush(QColor("#FFFFFF")))
    p.drawRoundedRect(QRectF(12, 29, 28, 7), 3, 3)
    p.setBrush(QBrush(QColor("#A1A1AA")))
    p.drawRoundedRect(QRectF(44, 29, 8, 7), 3, 3)

    p.setBrush(QBrush(QColor("#E4E4E7")))
    p.drawRoundedRect(QRectF(12, 42, 40, 7), 3, 3)
    p.end()
    return QIcon(pm)


def make_tree_icon(kind: str, is_dark: bool, active: bool = True) -> QIcon:
    """
    绘制树状视图矢量小图标 (18x18)
    kind: "folder_all" | "folder_partial" | "folder_none" | "file"
    """
    pm = QPixmap(18, 18)
    pm.fill(COLOR_TRANSPARENT)
    p = QPainter(pm)
    p.setRenderHint(RENDER_AA)
    p.setPen(PEN_NONE)

    if kind.startswith("folder"):
        if kind == "folder_all":
            body_col = QColor(PALETTE_ORANGE_LIGHT if is_dark else PALETTE_ORANGE)
            tab_col = QColor(PALETTE_ORANGE if is_dark else PALETTE_ORANGE_DEEP)
        elif kind == "folder_partial":
            body_col = QColor(PALETTE_ROSE_LIGHT if is_dark else PALETTE_ROSE)
            tab_col = QColor(PALETTE_ROSE if is_dark else PALETTE_ROSE_DEEP)
        else:
            body_col = QColor("#52525B" if is_dark else "#D4D4D8")
            tab_col = QColor("#3F3F46" if is_dark else "#A1A1AA")

        p.setBrush(QBrush(tab_col))
        p.drawRoundedRect(QRectF(1.5, 3.0, 6.5, 4.0), 1.5, 1.5)
        p.setBrush(QBrush(body_col))
        p.drawRoundedRect(QRectF(1.5, 5.2, 15.0, 10.2), 2.2, 2.2)

        if kind == "folder_partial":
            p.setBrush(QBrush(QColor("#FFFFFF")))
            p.drawRoundedRect(QRectF(5.5, 9.6, 7.0, 1.8), 0.9, 0.9)
    else:
        if active:
            page_col = QColor("#E4E4E7" if is_dark else "#F4F4F5")
            stroke_col = QColor(PALETTE_ROSE_LIGHT if is_dark else PALETTE_BLACK_SUB)
            line_col = QColor(PALETTE_ROSE_LIGHT if is_dark else PALETTE_ROSE)
        else:
            page_col = QColor(255, 255, 255, 26) if is_dark else QColor("#FAFAFA")
            stroke_col = QColor("#52525B" if is_dark else "#D4D4D8")
            line_col = QColor("#52525B" if is_dark else "#D4D4D8")

        pen = QPen(stroke_col, 1.2)
        p.setPen(pen)
        p.setBrush(QBrush(page_col))
        p.drawRoundedRect(QRectF(3.0, 1.8, 12.0, 14.4), 2.0, 2.0)

        p.setPen(PEN_NONE)
        p.setBrush(QBrush(line_col))
        p.drawRoundedRect(QRectF(5.4, 5.6, 7.2, 1.6), 0.8, 0.8)
        p.setBrush(QBrush(stroke_col))
        p.drawRoundedRect(QRectF(5.4, 8.8, 5.4, 1.5), 0.75, 0.75)
        p.drawRoundedRect(QRectF(5.4, 11.8, 6.4, 1.5), 0.75, 0.75)

    p.end()
    return QIcon(pm)