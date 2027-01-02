# -*- coding: utf-8 -*-
"""
Shared UI building blocks:
  - Vector icon painter (QPainter, zero external assets)
  - Folder display splitting, layout cleanup & sequential image counter
  - HeroFolderBadge & FolderItemButton (borderless two-line row button)
  - FramelessPopupHelper (shared drag-to-move & outside-click dismissal)
"""

from __future__ import annotations

import os
from pathlib import Path

from ..config_store import (
    IMAGE_EXTENSIONS,
    PAUSE_IMG_SEQ_RE,
    _norm_path,
)
from ..qt_compat import (
    QTimer,
    QPoint,
    QRectF,
    QWidget,
    QPushButton,
    QIcon,
    QFontMetrics,
    QCursor,
    QColor,
    QPixmap,
    QPainter,
    QBrush,
    QPen,
    CURSOR_POINTER,
    MOUSE_LEFT,
    PEN_NONE,
    COLOR_TRANSPARENT,
    RENDER_AA,
    RENDER_TEXT_AA,
    ELIDE_MIDDLE,
    ELIDE_RIGHT,
    EV_MOUSE_MOVE,
    EV_MOUSE_PRESS,
    EV_MOUSE_RELEASE,
    PALETTE_BLACK,
    PALETTE_BLACK_SUB,
    PALETTE_ROSE,
    PALETTE_ROSE_LIGHT,
    make_ui_font,
)
from ..win32_browser import user32


# ------------------------------------------------------------------------------
# 1. Crisp Vector Icon Painters
# ------------------------------------------------------------------------------
def paint_vector_icon(painter: QPainter, kind: str, color_hex: str, x: float, y: float, size: float):
    """Draw razor-sharp Lucide-style icons in a 48x48 logical box."""
    painter.save()
    painter.setRenderHint(RENDER_AA, True)
    painter.translate(x, y)
    painter.scale(size / 48.0, size / 48.0)

    c = QColor(color_hex)
    if kind == "folder":
        c_tab = QColor(c)
        c_tab.setAlpha(max(140, int(c.alpha() * 0.80)))
        painter.setPen(PEN_NONE)
        painter.setBrush(QBrush(c_tab))
        painter.drawRoundedRect(QRectF(5, 10, 19, 12), 3.5, 3.5)
        painter.setBrush(QBrush(c))
        painter.drawRoundedRect(QRectF(5, 16, 38, 24), 5.0, 5.0)
    elif kind == "folder_plus":
        pen = QPen(c, 3.6)
        painter.setPen(pen)
        painter.setBrush(QBrush())
        painter.drawLine(QPoint(7, 18), QPoint(7, 12))
        painter.drawLine(QPoint(7, 12), QPoint(19, 12))
        painter.drawLine(QPoint(19, 12), QPoint(23, 18))
        painter.drawLine(QPoint(23, 18), QPoint(41, 18))
        painter.drawLine(QPoint(41, 18), QPoint(41, 37))
        painter.drawLine(QPoint(41, 37), QPoint(7, 37))
        painter.drawLine(QPoint(7, 37), QPoint(7, 18))
        painter.drawLine(QPoint(24, 22), QPoint(24, 32))
        painter.drawLine(QPoint(19, 27), QPoint(29, 27))
    elif kind == "open":
        pen = QPen(c, 4.0)
        painter.setPen(pen)
        painter.drawLine(QPoint(14, 34), QPoint(34, 14))
        painter.drawLine(QPoint(20, 14), QPoint(34, 14))
        painter.drawLine(QPoint(34, 14), QPoint(34, 28))
    elif kind == "reset":
        pen = QPen(c, 3.6)
        painter.setPen(pen)
        painter.setBrush(QBrush())
        painter.drawLine(QPoint(12, 17), QPoint(27, 17))
        painter.drawLine(QPoint(12, 17), QPoint(20, 10))
        painter.drawLine(QPoint(12, 17), QPoint(20, 24))
        painter.drawArc(QRectF(18, 17, 18, 18), 90 * 16, -180 * 16)
        painter.drawLine(QPoint(27, 35), QPoint(14, 35))
    elif kind == "close":
        pen = QPen(c, 4.0)
        painter.setPen(pen)
        painter.drawLine(QPoint(15, 15), QPoint(33, 33))
        painter.drawLine(QPoint(33, 15), QPoint(15, 33))

    painter.restore()


def make_vec_icon(kind: str, color_hex: str, size_px: int = 48) -> QIcon:
    pix = QPixmap(size_px, size_px)
    pix.fill(COLOR_TRANSPARENT)
    p = QPainter(pix)
    paint_vector_icon(p, kind, color_hex, 0.0, 0.0, float(size_px))
    p.end()
    return QIcon(pix)


# ------------------------------------------------------------------------------
# 2. Folder & Layout Utility Helpers
# ------------------------------------------------------------------------------
def count_pause_seq_images(target_dir: Path) -> int:
    """Count image files inside target_dir matching '<seq>-<YYYYMMDD>.<ext>'."""
    if not target_dir.is_dir():
        return 0
    count = 0
    try:
        with os.scandir(target_dir) as it:
            for entry in it:
                try:
                    if not entry.is_file():
                        continue
                    stem, ext = os.path.splitext(entry.name)
                    if ext.lower() in IMAGE_EXTENSIONS and PAUSE_IMG_SEQ_RE.match(stem):
                        count += 1
                except Exception:
                    continue
    except Exception:
        pass
    return count


def clear_layout_widgets(layout):
    while layout.count():
        item = layout.takeAt(0)
        w = item.widget()
        if w is not None:
            w.deleteLater()


def split_folder_display(folder_path: Path, desktop_norm: str) -> tuple[str, str]:
    """Return (primary_folder_name, secondary_parent_breadcrumb)."""
    if _norm_path(folder_path) == desktop_norm:
        return "桌面根目录", str(folder_path)

    name = folder_path.name or str(folder_path)
    parent = folder_path.parent
    if not parent or _norm_path(parent) == _norm_path(folder_path):
        return name, ""
    if _norm_path(parent) == desktop_norm:
        return name, "桌面"

    p1 = parent.name or str(parent).rstrip("\\/")
    grand = parent.parent
    if grand and _norm_path(grand) != _norm_path(parent) and _norm_path(grand) != desktop_norm:
        p2 = grand.name
        if p2 and len(p2) <= 18:
            return name, f"{p2} / {p1}"
    return name, p1


# ------------------------------------------------------------------------------
# 3. Reusable Custom Widgets for Pause Save Manager
# ------------------------------------------------------------------------------
class HeroFolderBadge(QWidget):
    """Crisp rounded icon badge containing a vector folder silhouette."""

    def __init__(self, parent=None):
        super().__init__(parent)
        self.setFixedSize(36, 36)
        self._bg_color = QColor(244, 63, 94, 34)
        self._icon_hex = PALETTE_ROSE_LIGHT

    def set_palette(self, bg_color: QColor, icon_hex: str):
        self._bg_color = bg_color
        self._icon_hex = icon_hex
        self.update()

    def paintEvent(self, event):
        p = QPainter(self)
        p.setRenderHint(RENDER_AA, True)
        p.setPen(PEN_NONE)
        p.setBrush(QBrush(self._bg_color))
        p.drawRoundedRect(QRectF(0, 0, self.width(), self.height()), 9.0, 9.0)
        paint_vector_icon(p, "folder", self._icon_hex, 8.0, 8.0, 20.0)
        p.end()


class FolderItemButton(QPushButton):
    """
    Borderless two-line folder row button (keeps QPushButton semantics so
    dialog drag eventFilter ignores clicks naturally).
    """

    def __init__(
        self,
        title: str,
        subtitle: str,
        is_active: bool,
        is_dark: bool,
        exists: bool,
        show_arrow: bool = False,
        parent=None,
    ):
        super().__init__("", parent)
        self._title = title
        self._subtitle = subtitle
        self._is_active = is_active
        self._is_dark = is_dark
        self._exists = exists
        self._show_arrow = show_arrow
        self._hovered = False
        self.setFixedHeight(40)
        self.setEnabled(exists)
        self.setCursor(CURSOR_POINTER)

    def enterEvent(self, event):
        self._hovered = True
        self.update()
        super().enterEvent(event)

    def leaveEvent(self, event):
        self._hovered = False
        self.update()
        super().leaveEvent(event)

    def paintEvent(self, event):
        super().paintEvent(event)

        p = QPainter(self)
        p.setRenderHint(RENDER_AA, True)
        p.setRenderHint(RENDER_TEXT_AA, True)

        rose_fg = PALETTE_ROSE_LIGHT if self._is_dark else PALETTE_ROSE
        title_fg = "#F4F4F5" if self._is_dark else PALETTE_BLACK
        sub_fg = "#A1A1AA" if self._is_dark else PALETTE_BLACK_SUB
        muted_fg = "#71717A" if self._is_dark else "#A1A1AA"

        if not self._exists:
            icon_hex = muted_fg
            t_col = QColor(muted_fg)
            s_col = QColor(muted_fg)
        elif self._is_active or self._hovered:
            icon_hex = rose_fg
            t_col = QColor(rose_fg if self._is_active else title_fg)
            s_col = QColor(sub_fg)
        else:
            icon_hex = "#8E8E98" if self._is_dark else "#71717A"
            t_col = QColor(title_fg)
            s_col = QColor(sub_fg)

        icon_y = (self.height() - 16) / 2.0
        paint_vector_icon(p, "folder", icon_hex, 8.0, icon_y, 16.0)

        right_pad = 24 if (self._show_arrow and self._exists) else 8
        text_left = 30
        text_w = max(40, self.width() - text_left - right_pad)

        title_font = make_ui_font(8.4, bold=(self._is_active or self._exists))
        fm_t = QFontMetrics(title_font)

        if self._subtitle:
            sub_font = make_ui_font(7.0, bold=False)
            fm_s = QFontMetrics(sub_font)
            t_base = 5 + (17 + fm_t.ascent() - fm_t.descent()) // 2
            s_base = 21 + (14 + fm_s.ascent() - fm_s.descent()) // 2

            p.setFont(title_font)
            p.setPen(QPen(t_col))
            p.drawText(text_left, t_base, fm_t.elidedText(self._title, ELIDE_RIGHT, text_w))

            p.setFont(sub_font)
            p.setPen(QPen(s_col))
            p.drawText(text_left, s_base, fm_s.elidedText(self._subtitle, ELIDE_MIDDLE, text_w))
        else:
            t_base = (self.height() + fm_t.ascent() - fm_t.descent()) // 2
            p.setFont(title_font)
            p.setPen(QPen(t_col))
            p.drawText(text_left, t_base, fm_t.elidedText(self._title, ELIDE_RIGHT, text_w))

        if self._show_arrow and self._exists:
            arr_col = rose_fg if (self._hovered or self._is_active) else muted_fg
            arr_x = float(self.width() - 18)
            arr_y = (self.height() - 11.0) / 2.0
            paint_vector_icon(p, "open", arr_col, arr_x, arr_y, 11.0)

        p.end()


# ------------------------------------------------------------------------------
# 4. Shared Drag-to-Move & Outside-Click Dismissal Controller
# ------------------------------------------------------------------------------
class FramelessPopupHelper:
    """Encapsulates frameless window dragging and global outside-click hiding."""

    def __init__(self, widget: QWidget, drag_ignore_types: tuple, block_outside_fn=None):
        self.widget = widget
        self.drag_ignore_types = drag_ignore_types
        self.block_outside_fn = block_outside_fn
        self.is_dragging = False
        self.drag_offset = None
        self.prev_mouse_down = False

        self.outside_click_timer = QTimer(widget)
        self.outside_click_timer.setInterval(35)
        self.outside_click_timer.timeout.connect(self.check_outside_click)

    def sync_mouse_down(self):
        self.prev_mouse_down = bool(
            (user32.GetAsyncKeyState(0x01) & 0x8000)
            or (user32.GetAsyncKeyState(0x02) & 0x8000)
            or (user32.GetAsyncKeyState(0x04) & 0x8000)
        )

    def start(self):
        self.sync_mouse_down()
        self.outside_click_timer.start()

    def stop(self):
        self.outside_click_timer.stop()
        self.is_dragging = False
        self.drag_offset = None
        self.prev_mouse_down = False

    def check_outside_click(self):
        try:
            blocked = bool(self.block_outside_fn()) if callable(self.block_outside_fn) else False
            if not self.widget.isVisible() or blocked:
                self.prev_mouse_down = False
                return

            l_down = bool(user32.GetAsyncKeyState(0x01) & 0x8000)
            r_down = bool(user32.GetAsyncKeyState(0x02) & 0x8000)
            m_down = bool(user32.GetAsyncKeyState(0x04) & 0x8000)
            any_down = l_down or r_down or m_down

            if any_down and not self.prev_mouse_down:
                self.prev_mouse_down = True
                if not self.widget.frameGeometry().contains(QCursor.pos()):
                    self.widget.hide()
                    return
            elif not any_down:
                self.prev_mouse_down = False
        except Exception:
            pass

    def handle_event(self, obj, event) -> bool | None:
        try:
            if not self.widget.isVisible():
                return None

            ev_type = event.type()
            if ev_type not in (EV_MOUSE_MOVE, EV_MOUSE_PRESS, EV_MOUSE_RELEASE):
                return None
            if not (isinstance(obj, QWidget) and (obj is self.widget or self.widget.isAncestorOf(obj))):
                return None

            gpos = event.globalPosition().toPoint() if hasattr(event, "globalPosition") else event.globalPos()
            lpos = self.widget.mapFromGlobal(gpos)

            if ev_type == EV_MOUSE_PRESS and event.button() == MOUSE_LEFT:
                child = self.widget.childAt(lpos)
                if not isinstance(child, self.drag_ignore_types):
                    self.is_dragging = True
                    self.drag_offset = gpos - self.widget.frameGeometry().topLeft()
                    return True
            elif ev_type == EV_MOUSE_MOVE and self.is_dragging and self.drag_offset is not None:
                self.widget.move(gpos - self.drag_offset)
                return True
            elif ev_type == EV_MOUSE_RELEASE and event.button() == MOUSE_LEFT and self.is_dragging:
                self.is_dragging = False
                self.drag_offset = None
                return True
        except Exception:
            pass
        return None