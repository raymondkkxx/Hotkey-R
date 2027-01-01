# -*- coding: utf-8 -*-
"""
全局拖拽高亮遮罩层:
- WA_TransparentForMouseEvents=True，避免拦截拖放离开/放下事件造成闪烁
- 使用 QPainter 自绘虚线边框与导入图标，适配明暗双主题
"""

from modules.qt_compat import (
    ALIGN_CENTER,
    PEN_DASH,
    PEN_NONE,
    RENDER_AA,
    WA_TRANSPARENT_FOR_MOUSE,
    QBrush,
    QColor,
    QPainter,
    QPen,
    QRectF,
    QtCore,
    QtGui,
    QWidget,
    make_ui_font,
)
from modules.theme import ThemeTokens


class DropOverlay(QWidget):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setAttribute(WA_TRANSPARENT_FOR_MOUSE, True)
        self.setVisible(False)

        self._tokens: ThemeTokens = None
        self._title = "松开以导入文件或文件夹"
        self._subtitle = "支持混合拖入 · 文件夹自动递归并保留目录层级"

    def set_drop_info(self, item_count: int = 0, title: str = "", subtitle: str = "") -> None:
        if title:
            self._title = title
        elif item_count > 0:
            self._title = f"松开以导入 {item_count} 个项目"
        else:
            self._title = "松开以导入文件或文件夹"

        if subtitle:
            self._subtitle = subtitle
        else:
            self._subtitle = "文件夹自动忽略 .git / node_modules / __pycache__ 并保留层级"
        self.update()

    def apply_theme(self, tokens: ThemeTokens) -> None:
        self._tokens = tokens
        self.update()

    def paintEvent(self, event) -> None:
        if self._tokens is None:
            return

        p = QPainter(self)
        p.setRenderHint(RENDER_AA)

        rect = QRectF(self.rect()).adjusted(6, 6, -6, -6)
        fill_col = QColor(24, 24, 27, 224) if self._tokens.is_dark else QColor(255, 241, 242, 232)
        border_col = QColor(self._tokens.overlay_border)
        title_col = QColor(self._tokens.text_primary)
        sub_col = QColor(self._tokens.text_secondary)

        # 半透明圆角底 + 玫红虚线框
        p.setBrush(QBrush(fill_col))
        pen = QPen(border_col, 2.2, PEN_DASH)
        p.setPen(pen)
        p.drawRoundedRect(rect, 11, 11)

        cx = rect.center().x()
        cy = rect.center().y() - 18

        # 矢量托盘 + 向下箭头图标
        p.setPen(PEN_NONE)
        badge_rect = QRectF(cx - 28, cy - 34, 56, 56)
        badge_bg = QColor(244, 63, 94, 48) if self._tokens.is_dark else QColor(225, 29, 72, 28)
        p.setBrush(QBrush(badge_bg))
        p.drawRoundedRect(badge_rect, 14, 14)

        arrow_pen = QPen(border_col, 3.0)
        p.setPen(arrow_pen)
        p.drawLine(QtCore.QPointF(cx, cy - 20), QtCore.QPointF(cx, cy + 4))

        arrow_head = QtGui.QPolygonF([
            QtCore.QPointF(cx - 9, cy - 4),
            QtCore.QPointF(cx, cy + 6),
            QtCore.QPointF(cx + 9, cy - 4),
        ])
        p.drawPolyline(arrow_head)

        # 底部托盘横线
        tray_line = QtGui.QPolygonF([
            QtCore.QPointF(cx - 14, cy + 6),
            QtCore.QPointF(cx - 14, cy + 12),
            QtCore.QPointF(cx + 14, cy + 12),
            QtCore.QPointF(cx + 14, cy + 6),
        ])
        p.drawPolyline(tray_line)

        # 主标题
        p.setPen(title_col)
        p.setFont(make_ui_font(12.5, bold=True))
        title_rect = QRectF(rect.left() + 24, cy + 32, rect.width() - 48, 30)
        p.drawText(title_rect, ALIGN_CENTER, self._title)

        # 副标题
        p.setPen(sub_col)
        p.setFont(make_ui_font(8.5, bold=False))
        sub_rect = QRectF(rect.left() + 24, cy + 62, rect.width() - 48, 24)
        p.drawText(sub_rect, ALIGN_CENTER, self._subtitle)

        p.end()