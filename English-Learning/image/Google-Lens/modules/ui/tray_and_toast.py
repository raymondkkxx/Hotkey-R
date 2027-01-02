# -*- coding: utf-8 -*-
"""
System tray icon loader, grayscale pause-mode converter, dynamic numeric badge
renderer, and frameless non-activating toast notification widget.
"""

from __future__ import annotations

from ..config_store import (
    SCRIPT_DIR,
    PROJECT_DIR,
    HOTKEY_ROOT_DIR,
    log,
)
from ..qt_compat import (
    QTimer,
    QRectF,
    QApplication,
    QWidget,
    QVBoxLayout,
    QHBoxLayout,
    QLabel,
    QGraphicsDropShadowEffect,
    QIcon,
    QFont,
    QCursor,
    QColor,
    QPixmap,
    QPainter,
    QBrush,
    QPen,
    FLAG_FRAMELESS_TOOL,
    WA_TRANSLUCENT,
    WA_SHOW_NO_ACTIVATE,
    PEN_NONE,
    COLOR_TRANSPARENT,
    RENDER_AA,
    RENDER_TEXT_AA,
    RENDER_SMOOTH,
    ALIGN_CENTER,
    IMG_FORMAT_ARGB32,
    IMG_FORMAT_GRAYSCALE8,
    COMP_SOURCE_OVER,
    COMP_DEST_IN,
    FONT_STYLE_BASE,
    PALETTE_BLACK,
    PALETTE_ROSE,
    PALETTE_ORANGE,
    make_ui_font,
)


# ------------------------------------------------------------------------------
# 1. Tray Icon Loader, Grayscale Converter & Dynamic Numeric Badge Renderer
# ------------------------------------------------------------------------------
def create_fallback_icon() -> QIcon:
    pix = QPixmap(64, 64)
    pix.fill(COLOR_TRANSPARENT)
    p = QPainter(pix)
    p.setRenderHint(RENDER_AA)
    p.setBrush(QBrush(QColor(PALETTE_BLACK)))
    p.setPen(PEN_NONE)
    p.drawRoundedRect(6, 12, 52, 42, 12, 12)
    p.setBrush(QBrush(QColor(PALETTE_ROSE)))
    p.drawEllipse(20, 21, 24, 24)
    p.setBrush(QBrush(QColor("#FFFFFF")))
    p.drawEllipse(26, 27, 12, 12)
    p.end()
    return QIcon(pix)


def resolve_tray_icon() -> QIcon:
    candidates = [
        SCRIPT_DIR / "google-lens.png",
        SCRIPT_DIR / "google_lens.png",
        HOTKEY_ROOT_DIR / "Z-Resources" / "photo" / "google-lens.png",
        HOTKEY_ROOT_DIR / "Z-Resources" / "photo" / "google_lens.png",
        PROJECT_DIR / "Z-Resources" / "photo" / "google-lens.png",
        PROJECT_DIR / "Z-Resources" / "photo" / "google_lens.png",
    ]
    for p in candidates:
        if p.is_file():
            ic = QIcon(str(p))
            if not ic.isNull():
                return ic
    return create_fallback_icon()


def make_grayscale_icon(base_icon: QIcon) -> QIcon:
    """Convert base_icon to a crisp grayscale QIcon while preserving alpha."""
    size = 64
    base_pix = base_icon.pixmap(size, size)
    if base_pix.isNull():
        return base_icon

    gray_img = (
        base_pix.toImage()
        .convertToFormat(IMG_FORMAT_GRAYSCALE8)
        .convertToFormat(IMG_FORMAT_ARGB32)
    )
    canvas = QPixmap(size, size)
    canvas.fill(COLOR_TRANSPARENT)

    painter = QPainter(canvas)
    painter.setRenderHint(RENDER_AA, True)
    painter.setRenderHint(RENDER_SMOOTH, True)
    painter.setCompositionMode(COMP_SOURCE_OVER)
    painter.drawImage(0, 0, gray_img)
    painter.setCompositionMode(COMP_DEST_IN)
    painter.drawPixmap(0, 0, size, size, base_pix)
    painter.end()
    return QIcon(canvas)


def render_badged_tray_icon(base_icon: QIcon, count: int, limit: int) -> QIcon:
    """
    Overlay a crisp high-contrast numeric badge onto the bottom-right of the tray icon.
    Returns clean base icon when count <= 0.
    """
    if count <= 0:
        return base_icon

    size = 64
    canvas = QPixmap(size, size)
    canvas.fill(COLOR_TRANSPARENT)

    painter = QPainter(canvas)
    painter.setRenderHint(RENDER_AA, True)
    painter.setRenderHint(RENDER_TEXT_AA, True)
    painter.setRenderHint(RENDER_SMOOTH, True)

    base_pix = base_icon.pixmap(size, size)
    if not base_pix.isNull():
        painter.drawPixmap(0, 0, size, size, base_pix)

    text = "999+" if count > 999 else str(count)
    n_chars = len(text)

    if n_chars == 1:
        badge_w, badge_h, font_px = 34, 34, 23
    elif n_chars == 2:
        badge_w, badge_h, font_px = 42, 34, 21
    elif n_chars == 3:
        badge_w, badge_h, font_px = 52, 32, 17
    else:
        badge_w, badge_h, font_px = 58, 30, 14

    margin = 1.5
    rect = QRectF(size - badge_w - margin, size - badge_h - margin, badge_w, badge_h)

    # Orange badge when folder reaches limit (signals next shot will rollover to _2)
    bg_color = QColor("#EA580C") if count >= limit else QColor(PALETTE_ROSE)
    painter.setBrush(QBrush(bg_color))
    painter.setPen(QPen(QColor("#FFFFFF"), 2.5))
    painter.drawRoundedRect(rect, badge_h / 2.0, badge_h / 2.0)

    font = QFont()
    font.setFamilies(["Segoe UI", "Arial", "Consolas"])
    font.setPixelSize(font_px)
    font.setBold(True)
    painter.setFont(font)
    painter.setPen(QPen(QColor("#FFFFFF")))
    painter.drawText(rect, ALIGN_CENTER, text)
    painter.end()

    return QIcon(canvas)


# ------------------------------------------------------------------------------
# 2. Modern Floating Toast Notification Widget
# ------------------------------------------------------------------------------
class ModernToastWidget(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowFlags(FLAG_FRAMELESS_TOOL)
        self.setAttribute(WA_TRANSLUCENT)
        self.setAttribute(WA_SHOW_NO_ACTIVATE)

        self.layout_outer = QVBoxLayout(self)
        self.layout_outer.setContentsMargins(12, 12, 12, 12)

        self.card = QWidget(self)
        self.card.setObjectName("toastCard")
        self.card_layout = QHBoxLayout(self.card)
        self.card_layout.setContentsMargins(14, 9, 16, 9)
        self.card_layout.setSpacing(8)

        self.badge_label = QLabel(self.card)
        self.badge_label.setFont(make_ui_font(8.5, bold=True))

        self.text_label = QLabel(self.card)
        self.text_label.setFont(make_ui_font(9, bold=True))
        self.text_label.setWordWrap(False)

        self.card_layout.addWidget(self.badge_label)
        self.card_layout.addWidget(self.text_label)
        self.layout_outer.addWidget(self.card)

        shadow = QGraphicsDropShadowEffect(self)
        shadow.setBlurRadius(22)
        shadow.setColor(QColor(24, 24, 27, 45))
        shadow.setOffset(0, 5)
        self.card.setGraphicsEffect(shadow)

        self.timer = QTimer(self)
        self.timer.setSingleShot(True)
        self.timer.timeout.connect(self.hide)

    def display_center(self, text: str, duration_ms: int = 3000, tip_type: str = "info"):
        self.display(text, duration_ms, tip_type, center=True)

    def display(self, text: str, duration_ms: int = 1600, tip_type: str = "info", center: bool = False):
        try:
            self.timer.stop()

            if tip_type == "pause":
                accent = "#71717A"
                pill_bg = "#F4F4F5"
                tag = "PAUSE"
            elif tip_type == "success" or "成功" in text or "已" in text:
                accent = PALETTE_ORANGE
                pill_bg = "rgba(194, 65, 12, 24)"
                tag = "OK"
            elif tip_type == "error" or "失败" in text or "取消" in text:
                accent = PALETTE_ROSE
                pill_bg = "rgba(225, 29, 72, 24)"
                tag = "!"
            else:
                accent = PALETTE_BLACK
                pill_bg = "#F4F4F5"
                tag = "LENS"

            self.card.setStyleSheet(f"""
                QWidget#toastCard {{
                    {FONT_STYLE_BASE}
                    background-color: #FFFFFF;
                    border: 1px solid #E4E4E7;
                    border-radius: 10px;
                }}
            """)
            self.badge_label.setStyleSheet(
                f"{FONT_STYLE_BASE} color: {accent}; background: {pill_bg}; "
                f"border-radius: 5px; padding: 2px 6px;"
            )
            self.badge_label.setText(tag)
            self.text_label.setStyleSheet(f"{FONT_STYLE_BASE} color: {PALETTE_BLACK};")
            self.text_label.setText(text)

            self.adjustSize()

            cursor_pos = QCursor.pos()
            sc = QApplication.screenAt(cursor_pos) or QApplication.primaryScreen()
            if sc is not None:
                screen = sc.availableGeometry()
                if center:
                    target_x = screen.center().x() - self.width() // 2
                    target_y = screen.center().y() - self.height() // 2
                else:
                    target_x = cursor_pos.x() + 16
                    target_y = cursor_pos.y() + 16

                    if target_x + self.width() > screen.right():
                        target_x = cursor_pos.x() - self.width() - 8
                    if target_y + self.height() > screen.bottom():
                        target_y = cursor_pos.y() - self.height() - 8

                self.move(target_x, target_y)

            self.show()
            self.timer.start(max(800, duration_ms))
        except Exception as e:
            log(f"ModernToastWidget.display error: {e}")