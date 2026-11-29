# -*- coding: utf-8 -*-
"""
Custom Widgets for Developer Template Selector.
- ElidedLabel: prevents long filenames/titles from expanding grid columns off-screen
- TemplateCardWidget: clean, icon-free card aligned with Hotkey-R palette
- TemplateGridArea: strictly viewport-fitted multi-column grid with Up/Down/Left/Right & Enter/Space
"""

from typing import List, Optional

from .config import (
    DEFAULT_GRID_COLUMNS,
    DEFAULT_TRANSPARENCY,
    PALETTE_BLACK,
    PALETTE_BLACK_SUB,
    PALETTE_ORANGE,
    PALETTE_ORANGE_DEEP,
    PALETTE_ORANGE_LIGHT,
    PALETTE_ROSE,
    PALETTE_ROSE_DEEP,
    PALETTE_ROSE_LIGHT,
    clamp_grid_columns,
    clamp_transparency,
)
from .qt_compat import (
    ALIGN_CENTER,
    ALIGN_LEFT,
    ALIGN_VCENTER,
    CONTEXT_CUSTOM,
    CURSOR_POINTER,
    ELIDE_RIGHT,
    FOCUS_NO,
    FOCUS_STRONG,
    FONT_STYLE_BASE,
    KEY_DOWN,
    KEY_END,
    KEY_ENTER,
    KEY_HOME,
    KEY_LEFT,
    KEY_RETURN,
    KEY_RIGHT,
    KEY_SPACE,
    KEY_UP,
    MOUSE_LEFT,
    SCROLL_AS_NEEDED,
    SCROLL_OFF,
    WA_STYLED_BG,
    QFontMetrics,
    QGridLayout,
    QHBoxLayout,
    QLabel,
    QScrollArea,
    QSizePolicy,
    QVBoxLayout,
    QWidget,
    Signal,
    make_ui_font,
)
from .template_service import TemplateEntry


class ElidedLabel(QLabel):
    """QLabel that elides overflowing text without forcing parent column expansion."""

    def __init__(self, text: str = "", parent=None):
        super().__init__(parent)
        self._full_text = text
        sp_ignored = QSizePolicy.Policy.Ignored if hasattr(QSizePolicy, "Policy") else QSizePolicy.Ignored
        sp_fixed = QSizePolicy.Policy.Fixed if hasattr(QSizePolicy, "Policy") else QSizePolicy.Fixed
        self.setSizePolicy(sp_ignored, sp_fixed)
        self.setMinimumWidth(0)
        self.setAlignment(ALIGN_LEFT | ALIGN_VCENTER)
        self._apply_elide()

    def setText(self, text: str) -> None:
        self._full_text = text or ""
        self._apply_elide()

    def resizeEvent(self, event) -> None:
        super().resizeEvent(event)
        self._apply_elide()

    def _apply_elide(self) -> None:
        margins = self.contentsMargins()
        avail = max(24, self.width() - margins.left() - margins.right() - 2)
        metrics = QFontMetrics(self.font())
        elided = metrics.elidedText(self._full_text, ELIDE_RIGHT, avail)
        super().setText(elided)


class TemplateCardWidget(QWidget):
    """Clean, icon-free selectable template card."""

    clicked = Signal(int)
    double_clicked = Signal(int)
    context_requested = Signal(int, object)

    def __init__(
        self,
        index: int,
        entry: TemplateEntry,
        transparency: int = DEFAULT_TRANSPARENCY,
        compact: bool = False,
        parent=None,
    ):
        super().__init__(parent)
        self.index = index
        self.entry = entry
        self.transparency = clamp_transparency(transparency)
        self.is_selected = False

        self.setObjectName("templateCard")
        self.setAttribute(WA_STYLED_BG, True)
        self.setFocusPolicy(FOCUS_NO)
        self.setCursor(CURSOR_POINTER)
        self.setMinimumWidth(0)
        self.setContextMenuPolicy(CONTEXT_CUSTOM)
        self.customContextMenuRequested.connect(
            lambda pos: self.context_requested.emit(self.index, self.mapToGlobal(pos))
        )

        self.setFixedHeight(54 if not compact else 46)
        sp_exp = QSizePolicy.Policy.Expanding if hasattr(QSizePolicy, "Policy") else QSizePolicy.Expanding
        sp_fix = QSizePolicy.Policy.Fixed if hasattr(QSizePolicy, "Policy") else QSizePolicy.Fixed
        self.setSizePolicy(sp_exp, sp_fix)

        root_layout = QVBoxLayout(self)
        root_layout.setContentsMargins(10, 7, 10, 7)
        root_layout.setSpacing(3 if not compact else 2)

        # Top Row: Index Badge + Elided Name + Optional LAST Pill
        top_row = QHBoxLayout()
        top_row.setContentsMargins(0, 0, 0, 0)
        top_row.setSpacing(7)

        self.index_lbl = QLabel(f"{self.index + 1:02d}", self)
        self.index_lbl.setFixedSize(24, 18)
        self.index_lbl.setFont(make_ui_font(8.0, bold=True))
        self.index_lbl.setAlignment(ALIGN_CENTER)
        top_row.addWidget(self.index_lbl)

        self.title_lbl = ElidedLabel(entry.name, self)
        self.title_lbl.setFont(make_ui_font(9.0, bold=True))
        top_row.addWidget(self.title_lbl, 1)

        self.last_badge = QLabel("LAST", self)
        self.last_badge.setFont(make_ui_font(7.0, bold=True))
        self.last_badge.setAlignment(ALIGN_CENTER)
        self.last_badge.setVisible(entry.is_last_selected)
        top_row.addWidget(self.last_badge)

        root_layout.addLayout(top_row)

        # Bottom Row: Elided summary + item names
        preview_names = [name for name, _ in entry.preview_items[:3]]
        preview_str = ", ".join(preview_names)
        if entry.item_count > 3:
            preview_str += ", ..."
        sub_text = entry.summary_text if not preview_str else f"{entry.summary_text} · {preview_str}"

        self.sub_lbl = ElidedLabel(sub_text, self)
        self.sub_lbl.setFont(make_ui_font(7.5, bold=False))
        self.sub_lbl.setContentsMargins(31, 0, 0, 0)
        root_layout.addWidget(self.sub_lbl)

        self.update_style(False, self.transparency)

    def mousePressEvent(self, event):
        if event.button() == MOUSE_LEFT:
            self.clicked.emit(self.index)
            event.accept()
            return
        super().mousePressEvent(event)

    def mouseDoubleClickEvent(self, event):
        if event.button() == MOUSE_LEFT:
            self.double_clicked.emit(self.index)
            event.accept()
            return
        super().mouseDoubleClickEvent(event)

    def update_style(self, selected: bool, transparency: Optional[int] = None) -> None:
        self.is_selected = selected
        if transparency is not None:
            self.transparency = clamp_transparency(transparency)

        is_dark = self.transparency > 0

        if not is_dark:
            if selected:
                bg = "rgba(225, 29, 72, 22)"
                hover_bg = "rgba(225, 29, 72, 32)"
                border_css = f"1.5px solid {PALETTE_ROSE}"
                idx_bg = PALETTE_ROSE
                idx_col = "#FFFFFF"
                title_col = PALETTE_ROSE_DEEP
                sub_col = PALETTE_ROSE
            elif self.entry.is_last_selected:
                bg = "rgba(194, 65, 12, 12)"
                hover_bg = "rgba(194, 65, 12, 22)"
                border_css = "1px solid rgba(194, 65, 12, 80)"
                idx_bg = "rgba(194, 65, 12, 28)"
                idx_col = PALETTE_ORANGE_DEEP
                title_col = PALETTE_ORANGE_DEEP
                sub_col = PALETTE_ORANGE
            else:
                bg = "#F4F4F5"
                hover_bg = "#E4E4E7"
                border_css = "1px solid #E4E4E7"
                idx_bg = "rgba(24, 24, 27, 16)"
                idx_col = PALETTE_BLACK_SUB
                title_col = PALETTE_BLACK
                sub_col = PALETTE_BLACK_SUB

            last_bg = "rgba(194, 65, 12, 26)"
            last_fg = PALETTE_ORANGE
        else:
            if selected:
                bg = "rgba(244, 63, 94, 46)"
                hover_bg = "rgba(244, 63, 94, 60)"
                border_css = f"1.5px solid {PALETTE_ROSE_LIGHT}"
                idx_bg = PALETTE_ROSE
                idx_col = "#FFFFFF"
                title_col = "#FFF1F2"
                sub_col = "#FDA4AF"
            elif self.entry.is_last_selected:
                bg = "rgba(251, 146, 60, 26)"
                hover_bg = "rgba(251, 146, 60, 38)"
                border_css = "1px solid rgba(251, 146, 60, 110)"
                idx_bg = "rgba(251, 146, 60, 42)"
                idx_col = "#FFEDD5"
                title_col = "#FED7AA"
                sub_col = PALETTE_ORANGE_LIGHT
            else:
                bg = "rgba(255, 255, 255, 15)"
                hover_bg = "rgba(255, 255, 255, 28)"
                border_css = "1px solid rgba(255, 255, 255, 26)"
                idx_bg = "rgba(255, 255, 255, 22)"
                idx_col = "#D4D4D8"
                title_col = "#F4F4F5"
                sub_col = "#A1A1AA"

            last_bg = "rgba(251, 146, 60, 38)"
            last_fg = "#FED7AA"

        self.setStyleSheet(f"""
            QWidget#templateCard {{
                background-color: {bg};
                border: {border_css};
                border-radius: 8px;
            }}
            QWidget#templateCard:hover {{
                background-color: {hover_bg};
            }}
        """)
        self.index_lbl.setStyleSheet(
            f"{FONT_STYLE_BASE} color: {idx_col}; background: {idx_bg}; "
            f"border: none; border-radius: 4px;"
        )
        self.title_lbl.setStyleSheet(f"{FONT_STYLE_BASE} color: {title_col}; background: transparent; border: none;")
        self.sub_lbl.setStyleSheet(f"{FONT_STYLE_BASE} color: {sub_col}; background: transparent; border: none;")
        self.last_badge.setStyleSheet(
            f"{FONT_STYLE_BASE} color: {last_fg}; background: {last_bg}; "
            f"border: none; border-radius: 4px; padding: 1px 6px;"
        )


class TemplateGridArea(QScrollArea):
    """Viewport-locked multi-column grid supporting Up/Down/Left/Right & Enter/Space control."""

    selection_changed = Signal(int)
    confirm_requested = Signal(int)
    card_context_requested = Signal(int, object)

    def __init__(self, columns: int = DEFAULT_GRID_COLUMNS, parent=None):
        super().__init__(parent)
        self.columns = clamp_grid_columns(columns)
        self.transparency = DEFAULT_TRANSPARENCY
        self.cards: List[TemplateCardWidget] = []
        self.current_index: int = -1

        self.setWidgetResizable(True)
        self.setFocusPolicy(FOCUS_STRONG)
        self.setHorizontalScrollBarPolicy(SCROLL_OFF)
        self.setVerticalScrollBarPolicy(SCROLL_AS_NEEDED)
        self.setFrameShape(QScrollArea.Shape.NoFrame if hasattr(QScrollArea, "Shape") else QScrollArea.NoFrame)

        self.container = QWidget(self)
        self.container.setObjectName("gridContainer")
        self.grid_layout = QGridLayout(self.container)
        self.grid_layout.setContentsMargins(0, 2, 2, 2)
        self.grid_layout.setSpacing(7)
        self.setWidget(self.container)

        self.empty_label = QLabel("未找到匹配的模板文件夹", self.container)
        self.empty_label.setFont(make_ui_font(9.0, bold=False))
        self.empty_label.setAlignment(ALIGN_CENTER)
        self.empty_label.hide()

    def resizeEvent(self, event) -> None:
        super().resizeEvent(event)
        # Lock container width to viewport so columns always divide evenly without horizontal overflow
        vw = self.viewport().width()
        if vw > 0:
            self.container.setMaximumWidth(vw)

    def set_columns(self, columns: int) -> None:
        self.columns = clamp_grid_columns(columns)

    def set_entries(
        self,
        entries: List[TemplateEntry],
        transparency: int,
        preserve_path: str = "",
    ) -> None:
        self.transparency = clamp_transparency(transparency)

        while self.grid_layout.count():
            item = self.grid_layout.takeAt(0)
            w = item.widget()
            if w is not None and w is not self.empty_label:
                w.deleteLater()

        self.cards.clear()

        if not entries:
            self.current_index = -1
            self.empty_label.show()
            self.grid_layout.addWidget(self.empty_label, 0, 0)
            self.apply_theme(self.transparency)
            self.selection_changed.emit(-1)
            return

        self.empty_label.hide()
        cols = self.columns
        compact = (cols >= 3)

        target_idx = 0
        for idx, entry in enumerate(entries):
            card = TemplateCardWidget(
                index=idx,
                entry=entry,
                transparency=self.transparency,
                compact=compact,
                parent=self.container,
            )
            card.clicked.connect(self._on_card_clicked)
            card.double_clicked.connect(self._on_card_double_clicked)
            card.context_requested.connect(lambda i, gpos: self.card_context_requested.emit(i, gpos))

            self.grid_layout.addWidget(card, idx // cols, idx % cols)
            self.cards.append(card)

            if preserve_path and entry.path == preserve_path:
                target_idx = idx
            elif not preserve_path and entry.is_last_selected:
                target_idx = idx

        for c in range(3):
            self.grid_layout.setColumnStretch(c, 1 if c < cols else 0)

        total_rows = (len(entries) + cols - 1) // cols
        self.grid_layout.setRowStretch(total_rows, 1)

        vw = self.viewport().width()
        if vw > 0:
            self.container.setMaximumWidth(vw)

        self.apply_theme(self.transparency)
        self.select_index(target_idx, ensure_visible=True)

    def _on_card_clicked(self, idx: int) -> None:
        self.setFocus()
        if idx == self.current_index:
            self.confirm_requested.emit(idx)
        else:
            self.select_index(idx, ensure_visible=True)

    def _on_card_double_clicked(self, idx: int) -> None:
        self.setFocus()
        self.select_index(idx, ensure_visible=False)
        self.confirm_requested.emit(idx)

    def select_index(self, idx: int, ensure_visible: bool = True) -> None:
        if not self.cards:
            self.current_index = -1
            self.selection_changed.emit(-1)
            return

        clamped = max(0, min(len(self.cards) - 1, idx))
        self.current_index = clamped
        for i, card in enumerate(self.cards):
            card.update_style(i == clamped, self.transparency)

        if ensure_visible:
            self.ensureWidgetVisible(self.cards[clamped], 10, 10)

        self.selection_changed.emit(clamped)

    def move_selection(self, direction: str) -> bool:
        count = len(self.cards)
        if count == 0:
            return False

        cur = 0 if self.current_index < 0 else self.current_index
        cols = self.columns

        if direction == "home":
            nxt = 0
        elif direction == "end":
            nxt = count - 1
        elif direction == "left":
            nxt = (cur - 1) % count
        elif direction == "right":
            nxt = (cur + 1) % count
        elif direction == "up":
            if cur - cols >= 0:
                nxt = cur - cols
            else:
                col = cur % cols
                last_row = (count - 1) // cols
                candidate = last_row * cols + col
                if candidate >= count:
                    candidate = (last_row - 1) * cols + col
                nxt = max(0, min(count - 1, candidate))
        elif direction == "down":
            if cur + cols < count:
                nxt = cur + cols
            else:
                nxt = min(cur % cols, count - 1)
        else:
            return False

        self.select_index(nxt, ensure_visible=True)
        return True

    def keyPressEvent(self, event):
        key = event.key()
        if key == KEY_UP:
            self.move_selection("up")
            event.accept()
            return
        if key == KEY_DOWN:
            self.move_selection("down")
            event.accept()
            return
        if key == KEY_LEFT:
            self.move_selection("left")
            event.accept()
            return
        if key == KEY_RIGHT:
            self.move_selection("right")
            event.accept()
            return
        if key == KEY_HOME:
            self.move_selection("home")
            event.accept()
            return
        if key == KEY_END:
            self.move_selection("end")
            event.accept()
            return
        if key in (KEY_RETURN, KEY_ENTER, KEY_SPACE):
            if 0 <= self.current_index < len(self.cards):
                self.confirm_requested.emit(self.current_index)
            event.accept()
            return
        super().keyPressEvent(event)

    def apply_theme(self, transparency: int) -> None:
        self.transparency = clamp_transparency(transparency)
        is_dark = self.transparency > 0
        scroll_col = "rgba(255, 255, 255, 64)" if is_dark else "rgba(24, 24, 27, 70)"
        empty_col = "#A1A1AA" if is_dark else PALETTE_BLACK_SUB

        self.setStyleSheet(f"""
            QScrollArea {{
                background: transparent;
                border: none;
                outline: none;
            }}
            QWidget#gridContainer {{
                background: transparent;
                border: none;
            }}
            QScrollBar:vertical {{
                width: 5px;
                background: transparent;
            }}
            QScrollBar::handle:vertical {{
                background: {scroll_col};
                border-radius: 2px;
                min-height: 24px;
            }}
            QScrollBar::add-line:vertical, QScrollBar::sub-line:vertical {{
                height: 0px;
            }}
        """)
        self.container.setStyleSheet("background: transparent; border: none;")
        self.empty_label.setStyleSheet(f"{FONT_STYLE_BASE} color: {empty_col}; background: transparent;")

        for i, card in enumerate(self.cards):
            card.update_style(i == self.current_index, self.transparency)
