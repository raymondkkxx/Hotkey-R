# -*- coding: utf-8 -*-
"""
Main Interactive Qt Panel for Developer Template Selector.
UI design & interaction aligned with Hotkey-R (window_list_server.py):
- Strict single-instance IPC server (brings open panel to front on re-launch)
- Frameless rounded card with 0% pure white solid / 1%~95% crystal-clear dark glass theme
- All-edge borderless resize + header/empty-area drag-to-move
- Collapsible Setting Panel (opacity slider, presets, columns 1/2/3, copy mode)
- Full keyboard navigation (Up/Down/Left/Right/Home/End) & confirmation (Enter/Space)
"""

import sys
from typing import List, Optional

from .config import (
    APP_TITLE,
    IPC_SERVER_NAME,
    PALETTE_BLACK,
    PALETTE_ORANGE,
    PALETTE_ORANGE_LIGHT,
    PALETTE_ROSE,
    PALETTE_ROSE_LIGHT,
    TEMPLATE_ROOT,
    AppConfig,
    clamp_grid_columns,
    clamp_transparency,
    load_app_config,
    normalize_sort_mode,
    save_app_config,
)
from .notifier import send_companion_toast_async, show_floating_toast
from .qt_compat import (
    ALIGN_CENTER,
    CURSOR_BDIAG,
    CURSOR_FDIAG,
    CURSOR_HOR,
    CURSOR_POINTER,
    CURSOR_SIZEALL,
    CURSOR_VER,
    EV_KEY,
    EV_MOVE,
    EV_PRESS,
    EV_RELEASE,
    EV_TOOLTIP,
    FLAG_PANEL_BASE,
    FOCUS_NO,
    FONT_STYLE_BASE,
    KEY_DOWN,
    KEY_END,
    KEY_ENTER,
    KEY_ESC,
    KEY_F,
    KEY_HOME,
    KEY_LEFT,
    KEY_RETURN,
    KEY_RIGHT,
    KEY_R,
    KEY_SLASH,
    KEY_SPACE,
    KEY_TAB,
    KEY_UP,
    MOD_CTRL,
    MOUSE_LEFT,
    ORIENT_HORIZONTAL,
    WA_TRANSLUCENT,
    QApplication,
    QColor,
    QComboBox,
    QFrame,
    QGraphicsDropShadowEffect,
    QHBoxLayout,
    QLabel,
    QLineEdit,
    QLocalServer,
    QMenu,
    QPushButton,
    QRect,
    QSlider,
    QTimer,
    QVBoxLayout,
    QWidget,
    make_ui_font,
)
from .template_service import (
    TemplateEntry,
    copy_template_to_clipboard,
    discover_templates,
    filter_and_sort_templates,
    get_last_selected_folder,
    open_in_explorer,
)
from .ui_widgets import TemplateGridArea
from .win32_utils import (
    force_foreground_window,
    get_cursor_pos,
    get_work_area_for_point,
)


class TemplateSelectorPanel(QWidget):
    RESIZE_MARGIN = 12

    def __init__(self):
        super().__init__()
        self.cfg: AppConfig = load_app_config()
        self.all_entries: List[TemplateEntry] = []
        self.visible_entries: List[TemplateEntry] = []
        self.is_setting_open: bool = False
        self.is_context_menu_open: bool = False
        self._pending_toast: Optional[tuple] = None

        # Drag & Edge-Resize state
        self._is_dragging = False
        self._drag_offset = None
        self._resize_edges = ""
        self._resize_start_global = None
        self._resize_start_geom = None

        self.save_config_timer = QTimer(self)
        self.save_config_timer.setSingleShot(True)
        self.save_config_timer.timeout.connect(lambda: save_app_config(self.cfg))

        self.setWindowTitle(APP_TITLE)
        self.setWindowFlags(FLAG_PANEL_BASE)
        self.setAttribute(WA_TRANSLUCENT)
        self.setMouseTracking(True)

        self.init_ui()
        self.apply_transparency_theme(self.cfg.transparency, save=False)
        self.reload_templates(preserve_selection=False)
        self.position_on_active_monitor()

        self._ipc_server = self._start_ipc_server()
        QApplication.instance().installEventFilter(self)

    def _start_ipc_server(self) -> Optional[QLocalServer]:
        """Listen for secondary launch requests and bring this panel to front."""
        try:
            QLocalServer.removeServer(IPC_SERVER_NAME)
            server = QLocalServer(self)
            if server.listen(IPC_SERVER_NAME):
                server.newConnection.connect(self._on_ipc_connection)
                return server
        except Exception:
            pass
        return None

    def _on_ipc_connection(self) -> None:
        if not self._ipc_server:
            return
        while self._ipc_server.hasPendingConnections():
            sock = self._ipc_server.nextPendingConnection()
            if sock is not None:
                sock.waitForReadyRead(100)
                sock.close()
                sock.deleteLater()
        self.bring_to_front()

    def bring_to_front(self) -> None:
        self.reload_templates(preserve_selection=True)
        self.show()
        try:
            force_foreground_window(int(self.winId()))
        except Exception:
            pass
        self.focus_grid()

    def init_ui(self) -> None:
        outer = QVBoxLayout(self)
        outer.setContentsMargins(10, 10, 10, 10)

        self.card = QWidget(self)
        self.card.setObjectName("mainCard")
        self.card.setMouseTracking(True)

        self.shadow_effect = QGraphicsDropShadowEffect(self)
        self.shadow_effect.setBlurRadius(26)
        self.shadow_effect.setOffset(0, 6)
        self.shadow_effect.setColor(QColor(24, 24, 27, 48))
        self.card.setGraphicsEffect(self.shadow_effect)

        card_layout = QVBoxLayout(self.card)
        card_layout.setContentsMargins(12, 10, 12, 10)
        card_layout.setSpacing(7)

        # --- Minimal Draggable Header Bar (aligned with window_list_server.py) ---
        self.header_bar = QWidget(self.card)
        self.header_bar.setMouseTracking(True)
        self.header_bar.setCursor(CURSOR_SIZEALL)
        header = QHBoxLayout(self.header_bar)
        header.setContentsMargins(2, 0, 2, 0)
        header.setSpacing(8)

        self.count_lbl = QLabel("0 tpl", self.header_bar)
        self.count_lbl.setFont(make_ui_font(8.5, bold=True))

        self.sort_combo = QComboBox(self.header_bar)
        self.sort_combo.setFont(make_ui_font(8, bold=False))
        self.sort_combo.setCursor(CURSOR_POINTER)
        self.sort_combo.addItem("Sort: Recent", "recent")
        self.sort_combo.addItem("Sort: Name A-Z", "name_asc")
        self.sort_combo.addItem("Sort: Name Z-A", "name_desc")
        self.sort_combo.addItem("Sort: Items", "items_desc")
        init_sort_idx = self.sort_combo.findData(self.cfg.sort_mode)
        self.sort_combo.setCurrentIndex(init_sort_idx if init_sort_idx >= 0 else 0)
        self.sort_combo.currentIndexChanged.connect(self.on_sort_mode_changed)

        self.setting_btn = QPushButton("setting", self.header_bar)
        self.setting_btn.setCursor(CURSOR_POINTER)
        self.setting_btn.setToolTip("Setting (\u900f\u660e\u5ea6\u4e0e\u5e03\u5c40)")
        self.setting_btn.setFont(make_ui_font(8, bold=True))
        self.setting_btn.clicked.connect(self.toggle_setting_panel)

        self.close_btn = QPushButton("\u00d7", self.header_bar)
        self.close_btn.setFixedSize(26, 24)
        self.close_btn.setCursor(CURSOR_POINTER)
        self.close_btn.setToolTip("\u5173\u95ed (Esc)")
        self.close_btn.setFont(make_ui_font(12, bold=True))
        self.close_btn.clicked.connect(self.close)

        header.addWidget(self.count_lbl)
        header.addStretch(1)
        header.addWidget(self.sort_combo)
        header.addWidget(self.setting_btn)
        header.addWidget(self.close_btn)
        card_layout.addWidget(self.header_bar)

        # --- Collapsible Setting Panel ---
        self.setting_panel = QFrame(self.card)
        self.setting_panel.setObjectName("settingPanel")
        self.setting_panel.setVisible(False)
        cp_layout = QVBoxLayout(self.setting_panel)
        cp_layout.setContentsMargins(10, 8, 10, 8)
        cp_layout.setSpacing(6)

        cp_top = QHBoxLayout()
        cp_top.setContentsMargins(0, 0, 0, 0)
        cp_top.setSpacing(6)

        self.cp_title_lbl = QLabel("Setting \u00b7 \u900f\u660e\u5ea6", self.setting_panel)
        self.cp_title_lbl.setFont(make_ui_font(8.5, bold=True))

        self.opacity_val_lbl = QLabel("", self.setting_panel)
        self.opacity_val_lbl.setFont(make_ui_font(8, bold=True))

        cp_top.addWidget(self.cp_title_lbl)
        cp_top.addStretch(1)
        cp_top.addWidget(self.opacity_val_lbl)
        cp_layout.addLayout(cp_top)

        self.opacity_slider = QSlider(ORIENT_HORIZONTAL, self.setting_panel)
        self.opacity_slider.setRange(0, 95)
        self.opacity_slider.setSingleStep(1)
        self.opacity_slider.setPageStep(5)
        self.opacity_slider.setValue(self.cfg.transparency)
        self.opacity_slider.setCursor(CURSOR_POINTER)
        self.opacity_slider.valueChanged.connect(self.on_opacity_slider_changed)
        cp_layout.addWidget(self.opacity_slider)

        preset_row = QHBoxLayout()
        preset_row.setContentsMargins(0, 0, 0, 0)
        preset_row.setSpacing(5)

        presets = [
            ("0% \u767d\u5e95", 0),
            ("12%", 12),
            ("25%", 25),
            ("50%", 50),
            ("85%", 85),
        ]
        self.preset_buttons = []
        for label_txt, preset_val in presets:
            btn = QPushButton(label_txt, self.setting_panel)
            btn.setCursor(CURSOR_POINTER)
            btn.setFont(make_ui_font(7.5, bold=True))
            btn.clicked.connect(lambda checked=False, v=preset_val: self.set_transparency_from_preset(v))
            preset_row.addWidget(btn)
            self.preset_buttons.append((btn, preset_val))

        cp_layout.addLayout(preset_row)

        # Layout columns & copy mode row inside Setting
        prefs_row = QHBoxLayout()
        prefs_row.setContentsMargins(0, 2, 0, 0)
        prefs_row.setSpacing(5)

        self.col_title_lbl = QLabel("\u5217\u6570", self.setting_panel)
        self.col_title_lbl.setFont(make_ui_font(7.5, bold=True))
        prefs_row.addWidget(self.col_title_lbl)

        self.col_buttons = []
        for col_val in (1, 2, 3):
            c_btn = QPushButton(f"{col_val}\u5217", self.setting_panel)
            c_btn.setCursor(CURSOR_POINTER)
            c_btn.setFont(make_ui_font(7.5, bold=True))
            c_btn.clicked.connect(lambda checked=False, c=col_val: self.set_grid_columns(c))
            prefs_row.addWidget(c_btn)
            self.col_buttons.append((c_btn, col_val))

        prefs_row.addStretch(1)

        self.copy_mode_btn = QPushButton("", self.setting_panel)
        self.copy_mode_btn.setCursor(CURSOR_POINTER)
        self.copy_mode_btn.setFont(make_ui_font(7.5, bold=True))
        self.copy_mode_btn.setToolTip("\u5207\u6362\u590d\u5236\u5230\u526a\u8d34\u677f\u7684\u5185\u5bb9\uff1a\u4ec5\u590d\u5236\u5b50\u9879 vs \u590d\u5236\u6574\u4e2a\u6587\u4ef6\u5939")
        self.copy_mode_btn.clicked.connect(self.toggle_copy_mode)
        prefs_row.addWidget(self.copy_mode_btn)

        cp_layout.addLayout(prefs_row)
        card_layout.addWidget(self.setting_panel)

        # --- Borderless Clean Search Box ---
        self.search_input = QLineEdit(self.card)
        self.search_input.setFont(make_ui_font(9, bold=False))
        self.search_input.setPlaceholderText("filter")
        self.search_input.setClearButtonEnabled(True)
        self.search_input.textChanged.connect(lambda: self.render_grid(preserve_selection=True))
        card_layout.addWidget(self.search_input)

        # --- Multi-Column Keyboard-First Template Grid ---
        self.grid_area = TemplateGridArea(columns=self.cfg.grid_columns, parent=self.card)
        self.grid_area.selection_changed.connect(self.on_selection_changed)
        self.grid_area.confirm_requested.connect(self.confirm_index_and_close)
        self.grid_area.card_context_requested.connect(self.on_card_context_menu)
        card_layout.addWidget(self.grid_area, 1)

        # --- Clean Footer Bar ---
        footer = QHBoxLayout()
        footer.setSpacing(6)

        self.refresh_btn = QPushButton("Refresh", self.card)
        self.refresh_btn.setCursor(CURSOR_POINTER)
        self.refresh_btn.setToolTip("\u5237\u65b0\u6a21\u677f\u5217\u8868 (Ctrl+R)")
        self.refresh_btn.setFont(make_ui_font(8, bold=True))
        self.refresh_btn.clicked.connect(lambda: self.reload_templates(preserve_selection=True))

        self.open_dir_btn = QPushButton("Open", self.card)
        self.open_dir_btn.setCursor(CURSOR_POINTER)
        self.open_dir_btn.setToolTip("\u5728\u8d44\u6e90\u7ba1\u7406\u5668\u4e2d\u6253\u5f00\u9009\u4e2d\u6a21\u677f")
        self.open_dir_btn.setFont(make_ui_font(8, bold=True))
        self.open_dir_btn.clicked.connect(self.open_selected_folder)

        self.hint_lbl = QLabel("\u2191\u2193\u2190\u2192 \u9009\u62e9 \u00b7 Enter/Space \u786e\u8ba4", self.card)
        self.hint_lbl.setFont(make_ui_font(7.5, bold=False))
        self.hint_lbl.setAlignment(ALIGN_CENTER)

        self.confirm_btn = QPushButton("Copy", self.card)
        self.confirm_btn.setCursor(CURSOR_POINTER)
        self.confirm_btn.setToolTip("\u590d\u5236\u9009\u4e2d\u6a21\u677f\u5e76\u5173\u95ed (Enter / Space)")
        self.confirm_btn.setFont(make_ui_font(8.5, bold=True))
        self.confirm_btn.clicked.connect(self.confirm_current_and_close)

        footer.addWidget(self.refresh_btn)
        footer.addWidget(self.open_dir_btn)
        footer.addStretch(1)
        footer.addWidget(self.hint_lbl)
        footer.addStretch(1)
        footer.addWidget(self.confirm_btn)
        card_layout.addLayout(footer)

        # Keep keyboard focus dedicated to grid_area (or search_input when searching)
        for ctrl in (
            self.sort_combo,
            self.setting_btn,
            self.close_btn,
            self.opacity_slider,
            self.copy_mode_btn,
            self.refresh_btn,
            self.open_dir_btn,
            self.confirm_btn,
        ):
            ctrl.setFocusPolicy(FOCUS_NO)
        for btn, _ in self.preset_buttons:
            btn.setFocusPolicy(FOCUS_NO)
        for btn, _ in self.col_buttons:
            btn.setFocusPolicy(FOCUS_NO)

        outer.addWidget(self.card)

        self.setMinimumSize(440, 340)
        self.resize(self.cfg.panel_width, self.cfg.panel_height)

    # --- Positioning & Focus ---
    def position_on_active_monitor(self) -> None:
        cx, cy = get_cursor_pos()
        wL, wT, wR, wB = get_work_area_for_point(cx, cy)
        avail_w = max(440, wR - wL - 24)
        avail_h = max(340, wB - wT - 24)

        panel_w = min(self.width(), avail_w)
        panel_h = min(self.height(), avail_h)
        if panel_w != self.width() or panel_h != self.height():
            self.resize(panel_w, panel_h)

        pos_x = wL + max(0, (wR - wL - panel_w) // 2)
        pos_y = wT + max(0, (wB - wT - panel_h) // 2)
        self.move(pos_x, pos_y)

    def showEvent(self, event) -> None:
        super().showEvent(event)
        QTimer.singleShot(0, self.focus_grid)

    def focus_grid(self) -> None:
        self.activateWindow()
        self.raise_()
        self.grid_area.setFocus()

    # --- Data Loading, Filtering & Rendering ---
    def reload_templates(self, preserve_selection: bool = True) -> None:
        last_folder = get_last_selected_folder(TEMPLATE_ROOT)
        self.all_entries = discover_templates(TEMPLATE_ROOT, last_folder=last_folder)
        self.render_grid(preserve_selection=preserve_selection)

    def render_grid(self, preserve_selection: bool = True) -> None:
        preserve_path = ""
        if preserve_selection:
            cur = self.get_selected_entry()
            if cur is not None:
                preserve_path = cur.path

        kw = self.search_input.text()
        self.visible_entries = filter_and_sort_templates(
            self.all_entries,
            keyword=kw,
            sort_mode=self.cfg.sort_mode,
        )
        self.grid_area.set_columns(self.cfg.grid_columns)
        self.grid_area.set_entries(
            self.visible_entries,
            transparency=self.cfg.transparency,
            preserve_path=preserve_path,
        )

        total_all = len(self.all_entries)
        shown = len(self.visible_entries)
        if kw.strip() and shown != total_all:
            self.count_lbl.setText(f"{shown}/{total_all} tpl")
        else:
            self.count_lbl.setText(f"{total_all} tpl")

    def get_selected_entry(self) -> Optional[TemplateEntry]:
        idx = self.grid_area.current_index
        if 0 <= idx < len(self.visible_entries):
            return self.visible_entries[idx]
        return None

    def on_selection_changed(self, idx: int) -> None:
        has_sel = 0 <= idx < len(self.visible_entries)
        self.confirm_btn.setEnabled(has_sel)
        self.open_dir_btn.setEnabled(has_sel)

    # --- Actions ---
    def execute_copy(self, idx: int, keep_open: bool = False, force_copy_contents: Optional[bool] = None) -> None:
        if not (0 <= idx < len(self.visible_entries)):
            return
        entry = self.visible_entries[idx]
        use_contents = self.cfg.copy_contents if force_copy_contents is None else force_copy_contents

        success, targets = copy_template_to_clipboard(
            entry.path,
            copy_contents=use_contents,
            record_last=True,
        )
        if not success:
            send_companion_toast_async(f"\u590d\u5236\u5931\u8d25: {entry.name}", 2200, "error")
            return

        if keep_open:
            send_companion_toast_async(f"\u5df2\u590d\u5236\u6a21\u677f: {entry.name} ({len(targets)} items)", 2200, "success")
            self.reload_templates(preserve_selection=True)
        else:
            self._pending_toast = ("Template Copied to Clipboard", entry.name, targets)
            self.save_panel_size()
            self.close()

    def confirm_index_and_close(self, idx: int) -> None:
        self.execute_copy(idx, keep_open=False)

    def confirm_current_and_close(self) -> None:
        self.execute_copy(self.grid_area.current_index, keep_open=False)

    def open_selected_folder(self) -> None:
        entry = self.get_selected_entry()
        if entry is not None:
            open_in_explorer(entry.path)

    def on_card_context_menu(self, idx: int, global_pos) -> None:
        if not (0 <= idx < len(self.visible_entries)):
            return
        self.grid_area.select_index(idx, ensure_visible=False)
        entry = self.visible_entries[idx]

        is_dark = self.cfg.transparency > 0
        menu_bg = "#181A1F" if is_dark else "#FAFAFA"
        menu_bd = "1px solid rgba(255, 255, 255, 36)" if is_dark else "1px solid #D4D4D8"
        menu_fg = "#F4F4F5" if is_dark else PALETTE_BLACK
        menu_sel_bg = "rgba(244, 63, 94, 42)" if is_dark else "rgba(225, 29, 72, 26)"
        menu_sel_fg = PALETTE_ROSE_LIGHT if is_dark else PALETTE_ROSE

        self.is_context_menu_open = True
        menu = QMenu(self)
        menu.setFont(make_ui_font(9, bold=False))
        menu.setStyleSheet(f"""
            QMenu {{
                {FONT_STYLE_BASE}
                background-color: {menu_bg};
                border: {menu_bd};
                border-radius: 8px;
                padding: 4px;
            }}
            QMenu::item {{
                padding: 6px 18px;
                border-radius: 5px;
                color: {menu_fg};
            }}
            QMenu::item:selected {{
                background-color: {menu_sel_bg};
                color: {menu_sel_fg};
            }}
        """)

        act_copy_close = menu.addAction("\u590d\u5236\u6a21\u677f\u5185\u5bb9\u5e76\u5173\u95ed (Enter)")
        act_copy_keep = menu.addAction("\u590d\u5236\u6a21\u677f\u5185\u5bb9 (\u4fdd\u6301\u9762\u677f)")
        act_copy_folder = menu.addAction("\u590d\u5236\u6574\u4e2a\u6a21\u677f\u6587\u4ef6\u5939")
        menu.addSeparator()
        act_open = menu.addAction("\u5728\u8d44\u6e90\u7ba1\u7406\u5668\u4e2d\u6253\u5f00")
        act_open_root = menu.addAction("\u6253\u5f00\u6a21\u677f\u5e93\u6839\u76ee\u5f55")
        menu.addSeparator()
        act_setting = menu.addAction("Setting (\u900f\u660e\u5ea6\u4e0e\u5e03\u5c40)")

        chosen = menu.exec(global_pos)
        self.is_context_menu_open = False

        if chosen == act_copy_close:
            self.execute_copy(idx, keep_open=False, force_copy_contents=True)
        elif chosen == act_copy_keep:
            self.execute_copy(idx, keep_open=True, force_copy_contents=True)
        elif chosen == act_copy_folder:
            self.execute_copy(idx, keep_open=False, force_copy_contents=False)
        elif chosen == act_open:
            open_in_explorer(entry.path)
        elif chosen == act_open_root:
            open_in_explorer(str(TEMPLATE_ROOT))
        elif chosen == act_setting:
            if not self.is_setting_open:
                self.toggle_setting_panel()

    # --- Settings, Layout Columns & Transparency Theme ---
    def on_sort_mode_changed(self) -> None:
        self.cfg.sort_mode = normalize_sort_mode(self.sort_combo.currentData())
        self.save_config_timer.start(180)
        self.render_grid(preserve_selection=True)
        self.focus_grid()

    def set_grid_columns(self, cols: int) -> None:
        self.cfg.grid_columns = clamp_grid_columns(cols)
        self.save_config_timer.start(180)
        self.apply_transparency_theme(self.cfg.transparency, save=False)
        self.render_grid(preserve_selection=True)
        self.focus_grid()

    def toggle_copy_mode(self) -> None:
        self.cfg.copy_contents = not self.cfg.copy_contents
        self._update_copy_mode_btn()
        self.save_config_timer.start(180)

    def _update_copy_mode_btn(self) -> None:
        if self.cfg.copy_contents:
            self.copy_mode_btn.setText("\u6a21\u5f0f: \u4ec5\u590d\u5236\u5b50\u9879")
        else:
            self.copy_mode_btn.setText("\u6a21\u5f0f: \u590d\u5236\u6587\u4ef6\u5939")

    def toggle_setting_panel(self) -> None:
        self.is_setting_open = not self.is_setting_open
        self.setting_panel.setVisible(self.is_setting_open)
        self._update_setting_btn_style()

    def on_opacity_slider_changed(self, value: int) -> None:
        self.apply_transparency_theme(value, save=True)

    def set_transparency_from_preset(self, value: int) -> None:
        clamped = clamp_transparency(value)
        if self.opacity_slider.value() != clamped:
            self.opacity_slider.setValue(clamped)
        else:
            self.apply_transparency_theme(clamped, save=True)

    def _update_setting_btn_style(self) -> None:
        is_dark = self.cfg.transparency > 0
        if self.is_setting_open:
            bg = "rgba(244, 63, 94, 42)" if is_dark else "rgba(225, 29, 72, 26)"
            fg = PALETTE_ROSE_LIGHT if is_dark else PALETTE_ROSE
            hover_bg = "rgba(244, 63, 94, 62)" if is_dark else "rgba(225, 29, 72, 42)"
            self.setting_btn.setStyleSheet(f"""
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
            self.setting_btn.setStyleSheet(f"""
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

    def apply_transparency_theme(self, transparency: int, save: bool = True) -> None:
        t = clamp_transparency(transparency)
        self.cfg.transparency = t
        opacity_pct = 100 - t
        is_dark = t > 0

        if t == 0:
            self.opacity_val_lbl.setText("0% (\u767d\u5e95)")
        elif t == 95:
            self.opacity_val_lbl.setText("95% (\u6700\u4f4e5%\u53ef\u89c1)")
        else:
            self.opacity_val_lbl.setText(f"{t}% (\u53ef\u89c1{opacity_pct}%)")

        rose_accent = PALETTE_ROSE_LIGHT if is_dark else PALETTE_ROSE
        rose_pill_bg = "rgba(244, 63, 94, 34)" if is_dark else "rgba(225, 29, 72, 24)"
        label_col = "#F4F4F5" if is_dark else PALETTE_BLACK
        self.cp_title_lbl.setStyleSheet(f"{FONT_STYLE_BASE} color: {label_col}; background: transparent; border: none;")
        self.col_title_lbl.setStyleSheet(f"{FONT_STYLE_BASE} color: {label_col}; background: transparent; border: none;")
        self.opacity_val_lbl.setStyleSheet(
            f"{FONT_STYLE_BASE} color: {rose_accent}; background: {rose_pill_bg}; "
            f"border-radius: 5px; padding: 2px 7px;"
        )

        groove_bg = "rgba(255, 255, 255, 34)" if is_dark else "rgba(24, 24, 27, 38)"
        handle_bg = "#18181B" if is_dark else "#FFFFFF"
        self.opacity_slider.setStyleSheet(f"""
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
                border: 2px solid {PALETTE_ORANGE_LIGHT if is_dark else PALETTE_ORANGE};
            }}
        """)

        def _style_pill_group(btn_pairs, current_val):
            for btn, val in btn_pairs:
                if val == current_val:
                    btn.setStyleSheet(f"""
                        QPushButton {{
                            {FONT_STYLE_BASE}
                            background-color: {PALETTE_ROSE};
                            color: #FFFFFF;
                            border: none;
                            border-radius: 5px;
                            padding: 3px 7px;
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
                            padding: 3px 7px;
                        }}
                        QPushButton:hover {{
                            background-color: {p_hv};
                            color: {rose_accent};
                        }}
                    """)

        _style_pill_group(self.preset_buttons, t)
        _style_pill_group(self.col_buttons, self.cfg.grid_columns)

        if not is_dark:
            self.shadow_effect.setEnabled(True)
            self.card.setStyleSheet(f"""
                QWidget#mainCard {{
                    {FONT_STYLE_BASE}
                    background-color: #FFFFFF;
                    border: none;
                    border-radius: 12px;
                }}
            """)
            ctrl_bg = "#F4F4F5"
            ctrl_hover = "#E4E4E7"
            text_fg = PALETTE_BLACK
            sub_fg = "#71717A"
            cp_bg = "#FAFAFA"
            cp_border = "1px solid #E4E4E7"
            count_bg = PALETTE_BLACK
            count_fg = "#FFFFFF"
            count_border = "none"
            combo_popup_bg = "#FAFAFA"
            combo_popup_border = "1px solid #D4D4D8"
            combo_popup_fg = PALETTE_BLACK
        else:
            self.shadow_effect.setEnabled(False)
            card_alpha = max(13, int(round(255 * opacity_pct / 100.0)))
            edge_alpha = max(16, min(52, int(card_alpha * 0.22)))

            self.card.setStyleSheet(f"""
                QWidget#mainCard {{
                    {FONT_STYLE_BASE}
                    background-color: rgba(18, 20, 24, {card_alpha});
                    border: 1px solid rgba(255, 255, 255, {edge_alpha});
                    border-radius: 12px;
                }}
            """)
            sub_alpha = max(12, min(30, int(card_alpha * 0.14)))
            sub_hover = max(22, min(48, int(card_alpha * 0.24)))
            ctrl_bg = f"rgba(255, 255, 255, {sub_alpha})"
            ctrl_hover = f"rgba(255, 255, 255, {sub_hover})"
            text_fg = "#F4F4F5"
            sub_fg = "#A1A1AA"
            cp_bg = f"rgba(255, 255, 255, {max(14, min(34, int(card_alpha * 0.16)))})"
            cp_border = f"1px solid rgba(255, 255, 255, {max(16, min(46, int(card_alpha * 0.20)))})"
            count_bg = f"rgba(255, 255, 255, {max(18, min(42, int(card_alpha * 0.18)))})"
            count_fg = "#F4F4F5"
            count_border = f"1px solid rgba(255, 255, 255, {max(16, min(44, int(card_alpha * 0.20)))})"
            combo_popup_bg = "#181A1F"
            combo_popup_border = "1px solid rgba(255, 255, 255, 36)"
            combo_popup_fg = "#F4F4F5"

        self.setting_panel.setStyleSheet(f"""
            QFrame#settingPanel {{
                background-color: {cp_bg};
                border: {cp_border};
                border-radius: 8px;
            }}
        """)
        self.hint_lbl.setStyleSheet(f"{FONT_STYLE_BASE} color: {sub_fg}; background: transparent; border: none;")

        self.count_lbl.setStyleSheet(
            f"{FONT_STYLE_BASE} color: {count_fg}; background: {count_bg}; "
            f"border: {count_border}; border-radius: 5px; padding: 2px 8px;"
        )

        self.sort_combo.setStyleSheet(f"""
            QComboBox {{
                {FONT_STYLE_BASE}
                background-color: {ctrl_bg};
                color: {text_fg};
                border: none;
                border-radius: 6px;
                padding: 3px 9px;
                min-width: 132px;
            }}
            QComboBox:hover {{
                background-color: {ctrl_hover};
            }}
            QComboBox::drop-down {{
                border: none;
            }}
            QComboBox QAbstractItemView {{
                background-color: {combo_popup_bg};
                color: {combo_popup_fg};
                border: {combo_popup_border};
                selection-background-color: rgba(244, 63, 94, 42);
                selection-color: {rose_accent};
                outline: none;
            }}
        """)

        for btn in (self.refresh_btn, self.open_dir_btn):
            btn.setStyleSheet(f"""
                QPushButton {{
                    {FONT_STYLE_BASE}
                    background-color: {ctrl_bg};
                    color: {text_fg};
                    border: none;
                    border-radius: 6px;
                    padding: 5px 12px;
                }}
                QPushButton:hover {{
                    background-color: {ctrl_hover};
                    color: {rose_accent};
                }}
            """)

        self.copy_mode_btn.setStyleSheet(f"""
            QPushButton {{
                {FONT_STYLE_BASE}
                background-color: {ctrl_bg};
                color: {PALETTE_ORANGE_LIGHT if is_dark else PALETTE_ORANGE};
                border: none;
                border-radius: 5px;
                padding: 3px 8px;
            }}
            QPushButton:hover {{
                background-color: {ctrl_hover};
            }}
        """)
        self._update_copy_mode_btn()

        self.close_btn.setStyleSheet(f"""
            QPushButton {{
                {FONT_STYLE_BASE}
                background-color: {ctrl_bg};
                color: {sub_fg};
                border: none;
                border-radius: 6px;
            }}
            QPushButton:hover {{
                background-color: rgba(244, 63, 94, 48);
                color: {rose_accent};
            }}
        """)

        search_border = "1px solid rgba(24, 24, 27, 20)" if not is_dark else "1px solid rgba(255, 255, 255, 24)"
        self.search_input.setStyleSheet(f"""
            QLineEdit {{
                {FONT_STYLE_BASE}
                background-color: {ctrl_bg};
                color: {text_fg};
                border: {search_border};
                outline: none;
                border-radius: 7px;
                padding: 6px 10px;
            }}
            QLineEdit:focus {{
                background-color: {ctrl_hover};
                border: 1px solid {rose_accent};
                outline: none;
            }}
        """)

        act_bg = "rgba(225, 29, 72, 220)" if not is_dark else "rgba(244, 63, 94, 210)"
        self.confirm_btn.setStyleSheet(f"""
            QPushButton {{
                {FONT_STYLE_BASE}
                background-color: {act_bg};
                color: #FFFFFF;
                border: none;
                border-radius: 6px;
                padding: 5px 16px;
            }}
            QPushButton:hover {{
                background-color: {PALETTE_ROSE};
            }}
            QPushButton:disabled {{
                background-color: {ctrl_bg};
                color: {sub_fg};
            }}
        """)

        self._update_setting_btn_style()
        self.grid_area.apply_theme(t)

        if save:
            self.save_config_timer.start(220)

    # --- All-Edge Borderless Resize, Drag-to-Move & Unified Keyboard Shortcuts ---
    def _detect_resize_edges(self, local_pos) -> str:
        x, y = local_pos.x(), local_pos.y()
        w, h = self.width(), self.height()
        m = self.RESIZE_MARGIN
        edges = ""
        if y <= m:
            edges += "T"
        elif y >= h - m:
            edges += "B"
        if x <= m:
            edges += "L"
        elif x >= w - m:
            edges += "R"
        return edges

    def _apply_edge_cursor(self, edges: str) -> None:
        if edges in ("TL", "BR"):
            self.setCursor(CURSOR_FDIAG)
        elif edges in ("TR", "BL"):
            self.setCursor(CURSOR_BDIAG)
        elif edges in ("L", "R"):
            self.setCursor(CURSOR_HOR)
        elif edges in ("T", "B"):
            self.setCursor(CURSOR_VER)
        else:
            self.unsetCursor()

    def _handle_global_key(self, obj, event) -> bool:
        if self.is_context_menu_open or self.sort_combo.view().isVisible():
            return False

        key = event.key()
        mods = event.modifiers()

        if key == KEY_ESC:
            if self.search_input.hasFocus() or self.search_input.text():
                if self.search_input.text():
                    self.search_input.clear()
                self.focus_grid()
                return True
            self.close()
            return True

        if (mods & MOD_CTRL) and key == KEY_F:
            self.search_input.setFocus()
            self.search_input.selectAll()
            return True

        if (mods & MOD_CTRL) and key == KEY_R:
            self.reload_templates(preserve_selection=True)
            return True

        if obj is self.search_input:
            if key == KEY_UP:
                self.grid_area.move_selection("up")
                return True
            if key == KEY_DOWN:
                self.grid_area.move_selection("down")
                return True
            if key == KEY_LEFT and not self.search_input.text():
                self.grid_area.move_selection("left")
                return True
            if key == KEY_RIGHT and not self.search_input.text():
                self.grid_area.move_selection("right")
                return True
            if key in (KEY_RETURN, KEY_ENTER):
                self.confirm_current_and_close()
                return True
            if key == KEY_SPACE and not self.search_input.text():
                self.confirm_current_and_close()
                return True
            if key == KEY_TAB:
                self.focus_grid()
                return True
            return False

        if key == KEY_UP:
            self.grid_area.move_selection("up")
            return True
        if key == KEY_DOWN:
            self.grid_area.move_selection("down")
            return True
        if key == KEY_LEFT:
            self.grid_area.move_selection("left")
            return True
        if key == KEY_RIGHT:
            self.grid_area.move_selection("right")
            return True
        if key == KEY_HOME:
            self.grid_area.move_selection("home")
            return True
        if key == KEY_END:
            self.grid_area.move_selection("end")
            return True
        if key in (KEY_RETURN, KEY_ENTER, KEY_SPACE):
            self.confirm_current_and_close()
            return True
        if key in (KEY_SLASH, KEY_TAB):
            self.search_input.setFocus()
            return True

        txt = event.text()
        if txt and txt.isprintable() and txt != " " and not (mods & MOD_CTRL):
            self.search_input.setFocus()
            self.search_input.insert(txt)
            return True

        return False

    def eventFilter(self, obj, event):
        if not self.isVisible():
            return super().eventFilter(obj, event)

        ev_type = event.type()
        if isinstance(obj, QWidget) and (obj is self or self.isAncestorOf(obj)):
            # Suppress native QToolTip / QRollEffect popups which render as solid black boxes
            # under WA_TranslucentBackground on Qt6 Windows 11.
            if ev_type == EV_TOOLTIP:
                event.accept()
                return True

            if ev_type == EV_KEY:
                if self._handle_global_key(obj, event):
                    return True

            if ev_type in (EV_MOVE, EV_PRESS, EV_RELEASE):
                gpos = event.globalPosition().toPoint() if hasattr(event, "globalPosition") else event.globalPos()
                lpos = self.mapFromGlobal(gpos)

                if ev_type == EV_MOVE:
                    if self._resize_edges and self._resize_start_geom is not None:
                        dx = gpos.x() - self._resize_start_global.x()
                        dy = gpos.y() - self._resize_start_global.y()
                        geom = QRect(self._resize_start_geom)
                        min_w, min_h = self.minimumWidth(), self.minimumHeight()

                        if "L" in self._resize_edges:
                            geom.setLeft(min(geom.right() - min_w + 1, geom.left() + dx))
                        if "R" in self._resize_edges:
                            geom.setWidth(max(min_w, geom.width() + dx))
                        if "T" in self._resize_edges:
                            geom.setTop(min(geom.bottom() - min_h + 1, geom.top() + dy))
                        if "B" in self._resize_edges:
                            geom.setHeight(max(min_h, geom.height() + dy))

                        self.setGeometry(geom)
                        return True

                    if self._is_dragging and self._drag_offset is not None:
                        self.move(gpos - self._drag_offset)
                        return True

                    edges = self._detect_resize_edges(lpos)
                    self._apply_edge_cursor(edges)

                elif ev_type == EV_PRESS and event.button() == MOUSE_LEFT:
                    edges = self._detect_resize_edges(lpos)
                    if edges:
                        self._resize_edges = edges
                        self._resize_start_global = gpos
                        self._resize_start_geom = QRect(self.geometry())
                        return True

                    child = self.childAt(lpos)
                    if not isinstance(child, (QPushButton, QComboBox, QLineEdit, QSlider)) and not self.grid_area.isAncestorOf(child):
                        self._is_dragging = True
                        self._drag_offset = gpos - self.frameGeometry().topLeft()
                        return True

                elif ev_type == EV_RELEASE and event.button() == MOUSE_LEFT:
                    if self._resize_edges:
                        self._resize_edges = ""
                        self._resize_start_global = None
                        self._resize_start_geom = None
                        self.save_panel_size()
                        return True
                    if self._is_dragging:
                        self._is_dragging = False
                        self._drag_offset = None
                        return True

        return super().eventFilter(obj, event)

    def save_panel_size(self) -> None:
        self.cfg.panel_width = self.width()
        self.cfg.panel_height = self.height()
        save_app_config(self.cfg)

    def closeEvent(self, event) -> None:
        self.save_panel_size()
        if self._ipc_server is not None:
            try:
                self._ipc_server.close()
            except Exception:
                pass
        super().closeEvent(event)


def notify_existing_instance() -> bool:
    """Ask an already-running GUI instance to come to foreground."""
    from .qt_compat import QLocalSocket
    sock = QLocalSocket()
    sock.connectToServer(IPC_SERVER_NAME)
    if sock.waitForConnected(250):
        sock.write(b"ACTIVATE")
        sock.waitForBytesWritten(150)
        sock.disconnectFromServer()
        return True
    return False


def run_selector_panel() -> int:
    app = QApplication(sys.argv)
    from .qt_compat import Qt
    if hasattr(Qt, "UIEffect"):
        app.setEffectEnabled(Qt.UIEffect.UI_AnimateTooltip, False)
        app.setEffectEnabled(Qt.UIEffect.UI_FadeTooltip, False)
    panel = TemplateSelectorPanel()
    panel.show()
    exit_code = app.exec()

    if panel._pending_toast is not None:
        toast_title, root_name, targets = panel._pending_toast
        show_floating_toast(toast_title, root_name, targets, timeout_ms=2600)

    return exit_code
