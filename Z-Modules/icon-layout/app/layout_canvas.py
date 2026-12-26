# -*- coding: utf-8 -*-
"""
Interactive visual layout canvas mirroring RcLayout.UpdateLayout() and RcGdipRenderer.RenderCanvas().
"""

from .ahk_sync import RadialClusterSpec
from .constants import (
    AHK_DEADZONE_R,
    PALETTE_BLACK,
    PALETTE_BLACK_SUB,
    PALETTE_ORANGE_LIGHT,
    PALETTE_ROSE,
    PALETTE_ROSE_LIGHT,
)
from .qt_compat import (
    ALIGN_CENTER,
    ANTIALIAS,
    CURSOR_ARROW,
    CURSOR_CLOSEDHAND,
    CURSOR_FDIAG,
    CURSOR_SIZEALL,
    FOCUS_STRONG,
    MOD_SHIFT,
    MOUSE_LEFT,
    MOUSE_MID,
    NO_BRUSH,
    PEN_DASH,
    PEN_DOT,
    QBrush,
    QColor,
    QPainter,
    QPen,
    QPointF,
    QRectF,
    QWidget,
    SMOOTH_PIXMAP,
    Signal,
    evt_mods,
    evt_pos,
    has_mod,
    make_ui_font,
)


def item_top_left(it: dict) -> tuple:
    """Mirror RcLayout.ahk anchor logic (offset = icon top-left relative to cursor)."""
    x, y = it["x"], it["y"]
    if it.get("is_special_align"):
        x -= it["w"]
        y -= it["h"] // 2
    return x, y


def set_item_top_left(it: dict, tlx: int, tly: int):
    if it.get("is_special_align"):
        tlx += it["w"]
        tly += it["h"] // 2
    it["x"], it["y"] = int(round(tlx)), int(round(tly))


class LayoutCanvas(QWidget):
    selectionChanged = Signal(object)      # emits item id (str) or None
    dragStarted = Signal()                 # emitted before move / resize modifies items
    itemsEdited = Signal()                 # emitted after a finished drag / resize
    itemsEditing = Signal()                # emitted continuously while dragging

    HANDLE = 8

    def __init__(self, parent=None):
        super().__init__(parent)
        self.items = []
        self.spec = RadialClusterSpec()
        self.selected_id = None
        self.zoom = 1.6
        self.pan = QPointF(0, 0)
        self.dark = False
        self.show_grid = True
        self.show_panel_bounds = True
        self.snap = True
        self.lock_aspect = True
        self.preview_mode = "full"         # "full" | "image" | "pure_file"
        self._drag_mode = None             # "move" | "resize" | "pan"
        self._drag_start = QPointF()
        self._drag_orig = None
        self._moved = False

        self.setMouseTracking(True)
        self.setFocusPolicy(FOCUS_STRONG)
        self.setMinimumSize(600, 500)

    # --- Coordinate Transforms ------------------------------------------------
    def origin_px(self) -> QPointF:
        return QPointF(self.width() / 2 + self.pan.x(), self.height() / 2 + self.pan.y())

    def to_screen(self, x, y) -> QPointF:
        o = self.origin_px()
        return QPointF(o.x() + x * self.zoom, o.y() + y * self.zoom)

    def item_rect(self, it: dict) -> QRectF:
        tlx, tly = item_top_left(it)
        tl = self.to_screen(tlx, tly)
        return QRectF(tl.x(), tl.y(), it["w"] * self.zoom, it["h"] * self.zoom)

    def is_item_in_preview(self, it: dict) -> bool:
        if it["y"] >= self.spec.hide_y_threshold:
            return False
        if self.preview_mode == "image":
            return it["id"] in self.spec.image_mode_ids
        if self.preview_mode == "pure_file":
            return it["id"] in self.spec.pure_file_mode_ids
        return True

    def selected(self):
        for it in self.items:
            if it["id"] == self.selected_id:
                return it
        return None

    def set_items(self, items: list, spec: RadialClusterSpec = None):
        self.items = items
        if spec is not None:
            self.spec = spec
        if not self.selected():
            self.selected_id = None
        self.update()

    def select(self, item_id):
        self.selected_id = item_id
        self.update()

    def hit_test(self, p: QPointF):
        sel = self.selected()
        if sel:
            r = self.item_rect(sel)
            h = QRectF(r.right() - self.HANDLE, r.bottom() - self.HANDLE, self.HANDLE * 2, self.HANDLE * 2)
            if h.contains(p):
                return sel, "resize"
        for it in reversed(self.items):
            if self.item_rect(it).contains(p):
                return it, "move"
        return None, None

    # --- Panel Bounding Box (Mirrors RcLayout.UpdateLayout) -------------------
    def _compute_panel_box_layout(self):
        min_x = 999999
        min_y = 999999
        max_x = -999999
        max_y = -999999
        found = False

        for it in self.items:
            if not self.is_item_in_preview(it):
                continue
            tlx, tly = item_top_left(it)
            min_x = min(min_x, tlx)
            min_y = min(min_y, tly)
            max_x = max(max_x, tlx + it["w"])
            max_y = max(max_y, tly + it["h"])
            found = True

        if not found:
            return None

        pad = self.spec.bg_padding
        return QRectF(min_x - pad, min_y - pad, (max_x - min_x) + pad * 2, (max_y - min_y) + pad * 2)

    # --- Painting -------------------------------------------------------------
    def paintEvent(self, _):
        p = QPainter(self)
        p.setRenderHint(ANTIALIAS)
        p.setRenderHint(SMOOTH_PIXMAP)

        bg = QColor("#1F1F23") if self.dark else QColor("#FFFFFF")
        fg = QColor("#E4E4E7") if self.dark else QColor(PALETTE_BLACK)
        grid = QColor(255, 255, 255, 28) if self.dark else QColor(0, 0, 0, 22)
        p.fillRect(self.rect(), bg)
        o = self.origin_px()

        # 1. Grid (10px layout units) + polar rings
        if self.show_grid:
            p.setPen(QPen(grid, 1))
            step = 10 * self.zoom
            if step >= 6:
                x = o.x() % step
                while x < self.width():
                    p.drawLine(QPointF(x, 0), QPointF(x, self.height()))
                    x += step
                y = o.y() % step
                while y < self.height():
                    p.drawLine(QPointF(0, y), QPointF(self.width(), y))
                    y += step
            p.setPen(QPen(QColor(PALETTE_ORANGE_LIGHT), 1, PEN_DOT))
            p.setBrush(QBrush(NO_BRUSH))
            for r in (50, 100, 150, 200):
                p.drawEllipse(o, r * self.zoom, r * self.zoom)

        # 2. Live Rounded-Rect Panel Preview (RcLayout + RcGdipRenderer)
        if self.show_panel_bounds:
            box = self._compute_panel_box_layout()
            if box is not None:
                tl = self.to_screen(box.left(), box.top())
                screen_box = QRectF(tl.x(), tl.y(), box.width() * self.zoom, box.height() * self.zoom)
                rgb = self.spec.bg_color_rgb
                br = (rgb >> 16) & 0xFF
                bg_c = (rgb >> 8) & 0xFF
                bb = rgb & 0xFF
                real_alpha = round(255 * (100 - self.spec.bg_transparency) / 100.0)
                preview_alpha = max(24, min(72, real_alpha + 14))
                radius_px = self.spec.bg_corner_radius * self.zoom

                p.setBrush(QBrush(QColor(br, bg_c, bb, preview_alpha)))
                p.setPen(QPen(QColor(148, 163, 184, 150), 1.2, PEN_DASH))
                p.drawRoundedRect(screen_box, radius_px, radius_px)

                p.setFont(make_ui_font(7.5))
                p.setPen(QPen(QColor("#A1A1AA") if self.dark else QColor(PALETTE_BLACK_SUB), 1))
                mode_label = {"full": "完整面板", "image": "图片模式", "pure_file": "纯文件模式"}.get(self.preview_mode, self.preview_mode)
                p.drawText(
                    QPointF(screen_box.left() + 6, screen_box.top() - 5),
                    f"{mode_label} {int(round(box.width()))}×{int(round(box.height()))} "
                    f"(pad={self.spec.bg_padding}, r={self.spec.bg_corner_radius}, {self.spec.bg_transparency}%透明)",
                )

        # 3. Deadzone, origin axes, hidden line
        p.setBrush(QBrush(NO_BRUSH))
        p.setPen(QPen(QColor(PALETTE_ROSE_LIGHT), 1, PEN_DASH))
        p.drawEllipse(o, AHK_DEADZONE_R * self.zoom, AHK_DEADZONE_R * self.zoom)
        p.setPen(QPen(QColor(PALETTE_ROSE), 1))
        p.drawLine(QPointF(o.x() - 12, o.y()), QPointF(o.x() + 12, o.y()))
        p.drawLine(QPointF(o.x(), o.y() - 12), QPointF(o.x(), o.y() + 12))

        hide_y = self.spec.hide_y_threshold
        hy = self.to_screen(0, hide_y).y()
        p.setPen(QPen(QColor(PALETTE_BLACK_SUB), 1, PEN_DASH))
        p.drawLine(QPointF(0, hy), QPointF(self.width(), hy))
        p.setFont(make_ui_font(8))
        p.drawText(QPointF(6, hy - 4), f"y >= {hide_y}: 隐藏区 (不显示在圆盘中)")

        # 4. Items
        p.setFont(make_ui_font(8, True))
        for it in self.items:
            r = self.item_rect(it)
            hidden = it["y"] >= hide_y
            in_preview = self.is_item_in_preview(it)

            if hidden:
                p.setOpacity(0.32)
            elif not in_preview:
                p.setOpacity(0.20)
            else:
                p.setOpacity(1.0)

            pm = it.get("pixmap")
            if pm is not None and not pm.isNull():
                p.drawPixmap(r.toRect(), pm)
            else:
                p.setPen(QPen(fg, 1))
                p.setBrush(QBrush(QColor(PALETTE_ORANGE_LIGHT)))
                p.drawRoundedRect(r, 6, 6)
                p.drawText(r, int(ALIGN_CENTER), it.get("fallback_text") or it["id"])

            p.setOpacity(1.0)
            if it["id"] == self.selected_id:
                p.setPen(QPen(QColor(PALETTE_ROSE), 2))
                p.setBrush(QBrush(NO_BRUSH))
                p.drawRect(r.adjusted(-2, -2, 2, 2))
                p.setBrush(QBrush(QColor(PALETTE_ROSE)))
                p.drawRect(QRectF(r.right() - 4, r.bottom() - 4, 8, 8))
                p.setPen(QPen(fg, 1))
                tags = []
                if it.get("is_keep_alive"):
                    tags.append("保活")
                if it.get("is_special_align"):
                    tags.append("右对齐")
                if hidden:
                    tags.append("隐藏")
                tag_str = ("  [" + "/".join(tags) + "]") if tags else ""
                p.drawText(
                    QPointF(r.left(), r.top() - 6),
                    f"{it['title']}  ({it['x']}, {it['y']})  {it['w']}×{it['h']}{tag_str}",
                )
        p.end()

    # --- Mouse Interaction ----------------------------------------------------
    def mousePressEvent(self, e):
        self.setFocus()
        pos = evt_pos(e)
        if e.button() == MOUSE_MID:
            self._drag_mode = "pan"
            self._drag_start = pos
            self._drag_orig = QPointF(self.pan)
            self.setCursor(CURSOR_CLOSEDHAND)
            return
        if e.button() != MOUSE_LEFT:
            return
        it, mode = self.hit_test(pos)
        self.selected_id = it["id"] if it else None
        self.selectionChanged.emit(self.selected_id)
        if it:
            self.dragStarted.emit()
            self._drag_mode = mode
            self._drag_start = pos
            self._drag_orig = dict(x=it["x"], y=it["y"], w=it["w"], h=it["h"], tl=item_top_left(it))
            self._moved = False
        self.update()

    def mouseMoveEvent(self, e):
        pos = evt_pos(e)
        if self._drag_mode == "pan":
            d = pos - self._drag_start
            self.pan = QPointF(self._drag_orig.x() + d.x(), self._drag_orig.y() + d.y())
            self.update()
            return
        it = self.selected()
        if self._drag_mode and it:
            dx = (pos.x() - self._drag_start.x()) / self.zoom
            dy = (pos.y() - self._drag_start.y()) / self.zoom
            grid = 5 if (self.snap and not has_mod(evt_mods(e), MOD_SHIFT)) else 1
            if self._drag_mode == "move":
                tlx = round((self._drag_orig["tl"][0] + dx) / grid) * grid
                tly = round((self._drag_orig["tl"][1] + dy) / grid) * grid
                set_item_top_left(it, tlx, tly)
            else:
                tl = self._drag_orig["tl"]
                if self.lock_aspect:
                    nh = max(16, int(round(self._drag_orig["h"] + dy)))
                    nw = max(16, int(round(nh * it["aspect_ratio"])))
                else:
                    nw = max(16, int(round(self._drag_orig["w"] + dx)))
                    nh = max(16, int(round(self._drag_orig["h"] + dy)))
                it["w"], it["h"] = nw, nh
                set_item_top_left(it, tl[0], tl[1])
            self._moved = True
            self.itemsEditing.emit()
            self.update()
            return
        _, mode = self.hit_test(pos)
        self.setCursor(CURSOR_FDIAG if mode == "resize" else CURSOR_SIZEALL if mode == "move" else CURSOR_ARROW)

    def mouseReleaseEvent(self, _e):
        was = self._drag_mode
        self._drag_mode = None
        self.unsetCursor()
        if was in ("move", "resize") and self._moved:
            self.itemsEdited.emit()

    def wheelEvent(self, e):
        delta = e.angleDelta().y()
        if delta == 0:
            return
        factor = 1.12 if delta > 0 else 1 / 1.12
        new_zoom = max(0.5, min(5.0, self.zoom * factor))
        pos = evt_pos(e)
        o_before = self.origin_px()
        lx = (pos.x() - o_before.x()) / self.zoom
        ly = (pos.y() - o_before.y()) / self.zoom
        self.zoom = new_zoom
        after = self.to_screen(lx, ly)
        self.pan = QPointF(self.pan.x() + pos.x() - after.x(), self.pan.y() + pos.y() - after.y())
        self.update()