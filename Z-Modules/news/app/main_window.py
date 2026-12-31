# -*- coding: utf-8 -*-
"""
Main frameless translucent manager popup with inline site/category editors,
delete confirmation bar, JSON error guard, free drag/edge-resize and shortcuts.
Zero modal QDialog / QMessageBox windows.
"""

import re
import time

from .constants import (
    MIN_PANEL_HEIGHT,
    MIN_PANEL_WIDTH,
    OPEN_ALL_COOLDOWN_SEC,
    SCRIPT_DIR,
    WINDOW_TITLE,
    get_cursor_work_area,
)
from .launcher import (
    open_category_sites,
    open_folder_in_explorer,
    open_urls_in_normal_window,
    send_toast_notification,
)
from .qt_compat import (
    CONTEXT_CUSTOM,
    CURSOR_BDIAG,
    CURSOR_FDIAG,
    CURSOR_HOR,
    CURSOR_POINTER,
    CURSOR_SIZEALL,
    CURSOR_VER,
    EV_MOVE,
    EV_PRESS,
    EV_RELEASE,
    FLAG_POPUP,
    KEY_DELETE,
    KEY_ENTER,
    KEY_ESC,
    KEY_RETURN,
    KEY_S,
    MOD_CTRL,
    MOUSE_LEFT,
    ORIENT_HORIZONTAL,
    QAbstractButton,
    QAbstractSlider,
    QAbstractSpinBox,
    QApplication,
    QCheckBox,
    QColor,
    QComboBox,
    QFrame,
    QGraphicsDropShadowEffect,
    QGridLayout,
    QHBoxLayout,
    QLabel,
    QLineEdit,
    QListWidget,
    QListWidgetItem,
    QMenu,
    QPushButton,
    QRect,
    QSize,
    QSlider,
    QTimer,
    QVBoxLayout,
    QWidget,
    ROLE_USER,
    SCROLL_OFF,
    SCROLL_PER_PIXEL,
    WA_TRANSLUCENT,
    bring_window_topmost,
    event_global_pos,
    exec_menu,
    has_mod,
    make_ui_font,
)
from .store import (
    clamp_transparency,
    default_site_name_from_url,
    delete_category_folder,
    discover_icon_names,
    list_categories,
    load_category,
    load_ui_config,
    normalize_browser,
    normalize_category_browser,
    resolve_effective_browser,
    sanitize_url,
    save_category,
    save_ui_config,
    validate_category_id,
)
from .theme import (
    build_menu_css,
    build_popup_stylesheets,
    build_setting_btn_css,
    build_theme_tokens,
    format_opacity_label,
)
from .widgets import CategoryRowWidget, ElidedLabel, SiteRowWidget


class NewsManagerPopup(QWidget):
    RESIZE_MARGIN = 12
    OUTER_MARGIN = 10

    def __init__(self):
        super().__init__()
        self.setWindowTitle(WINDOW_TITLE)
        self.setWindowFlags(FLAG_POPUP)
        self.setAttribute(WA_TRANSLUCENT)
        self.setMouseTracking(True)

        self.cfg = load_ui_config()
        self.transparency = self.cfg["transparency"]
        self.default_browser = self.cfg["default_browser"]
        self.categories = []
        self.current_cat_id = self.cfg.get("last_category", "tech")

        self.is_setting_open = False
        self.is_context_menu_open = False
        self._editing_site_idx = None       # None = adding new site, int = editing real_idx
        self._editing_cat_mode = "new"      # "new" | "edit"
        self._pending_delete_cat_id = ""
        self._last_open_all_ts = 0.0
        self._flash_msg = ""

        self._is_dragging = False
        self._drag_offset = None
        self._resize_edges = ""
        self._resize_start_global = None
        self._resize_start_geom = None

        self.save_cfg_timer = QTimer(self)
        self.save_cfg_timer.setSingleShot(True)
        self.save_cfg_timer.timeout.connect(self.flush_ui_config)

        self.flash_timer = QTimer(self)
        self.flash_timer.setSingleShot(True)
        self.flash_timer.timeout.connect(self._clear_flash_status)

        self.init_ui()
        self.reload_categories(select_cat_id=self.current_cat_id, close_editors=True)
        self.apply_transparency_theme(self.transparency, save=False)
        QApplication.instance().installEventFilter(self)

    # ------------------------------------------------------------------
    # UI Construction
    # ------------------------------------------------------------------
    def init_ui(self):
        outer = QVBoxLayout(self)
        outer.setContentsMargins(self.OUTER_MARGIN, self.OUTER_MARGIN, self.OUTER_MARGIN, self.OUTER_MARGIN)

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
        card_layout.setSpacing(8)

        card_layout.addWidget(self._build_header_bar())
        card_layout.addWidget(self._build_setting_panel())
        card_layout.addLayout(self._build_body(), 1)
        card_layout.addLayout(self._build_footer())

        outer.addWidget(self.card)
        self.setMinimumSize(MIN_PANEL_WIDTH, MIN_PANEL_HEIGHT)
        self.resize(self.cfg["panel_width"], self.cfg["panel_height"])

    def _build_header_bar(self) -> QWidget:
        self.header_bar = QWidget(self.card)
        self.header_bar.setMouseTracking(True)
        self.header_bar.setCursor(CURSOR_SIZEALL)
        header = QHBoxLayout(self.header_bar)
        header.setContentsMargins(2, 0, 2, 0)
        header.setSpacing(7)

        self.count_lbl = QLabel("tech · 0 站", self.header_bar)
        self.count_lbl.setFont(make_ui_font(8.5, bold=True))

        self.header_title_lbl = QLabel("News Manager", self.header_bar)
        self.header_title_lbl.setFont(make_ui_font(9.0, bold=True))

        self.setting_btn = QPushButton("setting", self.header_bar)
        self.setting_btn.setCursor(CURSOR_POINTER)
        self.setting_btn.setToolTip("Setting (透明度与默认浏览器)")
        self.setting_btn.setFont(make_ui_font(8, bold=True))
        self.setting_btn.clicked.connect(self.toggle_setting_panel)

        self.hide_btn = QPushButton("×", self.header_bar)
        self.hide_btn.setFixedSize(26, 24)
        self.hide_btn.setCursor(CURSOR_POINTER)
        self.hide_btn.setToolTip("隐藏到系统托盘 (Esc)")
        self.hide_btn.setFont(make_ui_font(12, bold=True))
        self.hide_btn.clicked.connect(self.hide)

        header.addWidget(self.count_lbl)
        header.addWidget(self.header_title_lbl)
        header.addStretch(1)
        header.addWidget(self.setting_btn)
        header.addWidget(self.hide_btn)
        return self.header_bar

    def _build_setting_panel(self) -> QFrame:
        self.setting_panel = QFrame(self.card)
        self.setting_panel.setObjectName("settingPanel")
        self.setting_panel.setVisible(False)
        cp_layout = QVBoxLayout(self.setting_panel)
        cp_layout.setContentsMargins(10, 8, 10, 8)
        cp_layout.setSpacing(6)

        cp_top = QHBoxLayout()
        cp_top.setContentsMargins(0, 0, 0, 0)
        cp_top.setSpacing(6)

        self.cp_title_lbl = QLabel("Setting · 透明度", self.setting_panel)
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
        self.opacity_slider.setValue(self.transparency)
        self.opacity_slider.setCursor(CURSOR_POINTER)
        self.opacity_slider.valueChanged.connect(self.on_opacity_slider_changed)
        cp_layout.addWidget(self.opacity_slider)

        preset_row = QHBoxLayout()
        preset_row.setContentsMargins(0, 0, 0, 0)
        preset_row.setSpacing(5)
        self.preset_buttons = []
        for label_txt, preset_val in (
            ("0% 白底", 0),
            ("15%", 15),
            ("40%", 40),
            ("70%", 70),
            ("95% (最低5%)", 95),
        ):
            btn = QPushButton(label_txt, self.setting_panel)
            btn.setCursor(CURSOR_POINTER)
            btn.setFont(make_ui_font(7.5, bold=True))
            btn.clicked.connect(lambda _=False, v=preset_val: self.set_transparency_from_preset(v))
            preset_row.addWidget(btn)
            self.preset_buttons.append((btn, preset_val))

        preset_row.addStretch(1)

        self.def_browser_lbl = QLabel("默认浏览器:", self.setting_panel)
        self.def_browser_lbl.setFont(make_ui_font(8, bold=False))
        self.def_browser_combo = QComboBox(self.setting_panel)
        self.def_browser_combo.setFont(make_ui_font(8, bold=False))
        self.def_browser_combo.setCursor(CURSOR_POINTER)
        self.def_browser_combo.addItem("Chrome", "chrome")
        self.def_browser_combo.addItem("Edge", "edge")
        self.def_browser_combo.addItem("Firefox", "firefox")
        b_idx = self.def_browser_combo.findData(self.default_browser)
        self.def_browser_combo.setCurrentIndex(b_idx if b_idx >= 0 else 0)
        self.def_browser_combo.currentIndexChanged.connect(self.on_default_browser_changed)

        preset_row.addWidget(self.def_browser_lbl)
        preset_row.addWidget(self.def_browser_combo)
        cp_layout.addLayout(preset_row)
        return self.setting_panel

    def _build_body(self) -> QHBoxLayout:
        body = QHBoxLayout()
        body.setContentsMargins(0, 0, 0, 0)
        body.setSpacing(10)

        # Left: category folders
        left_col = QWidget(self.card)
        left_col.setFixedWidth(205)
        left_layout = QVBoxLayout(left_col)
        left_layout.setContentsMargins(0, 0, 0, 0)
        left_layout.setSpacing(6)

        cat_hdr = QHBoxLayout()
        cat_hdr.setContentsMargins(2, 0, 0, 0)
        cat_hdr.setSpacing(4)
        self.cat_hdr_lbl = QLabel("分类文件夹", left_col)
        self.cat_hdr_lbl.setFont(make_ui_font(8.0, bold=True))

        self.add_cat_btn = QPushButton("+", left_col)
        self.add_cat_btn.setFixedSize(24, 22)
        self.add_cat_btn.setCursor(CURSOR_POINTER)
        self.add_cat_btn.setToolTip("新建新闻分类文件夹")
        self.add_cat_btn.setFont(make_ui_font(10, bold=True))
        self.add_cat_btn.clicked.connect(self.open_add_category_panel)

        cat_hdr.addWidget(self.cat_hdr_lbl)
        cat_hdr.addStretch(1)
        cat_hdr.addWidget(self.add_cat_btn)
        left_layout.addLayout(cat_hdr)

        self.cat_list = QListWidget(left_col)
        self.cat_list.setVerticalScrollMode(SCROLL_PER_PIXEL)
        self.cat_list.setHorizontalScrollBarPolicy(SCROLL_OFF)
        self.cat_list.setSpacing(2)
        self.cat_list.setContextMenuPolicy(CONTEXT_CUSTOM)
        self.cat_list.currentItemChanged.connect(self.on_category_selected)
        self.cat_list.customContextMenuRequested.connect(self.on_category_context_menu)
        left_layout.addWidget(self.cat_list, 1)
        body.addWidget(left_col)

        # Right: info bar, inline panels, filter & site list
        right_col = QWidget(self.card)
        right_layout = QVBoxLayout(right_col)
        right_layout.setContentsMargins(0, 0, 0, 0)
        right_layout.setSpacing(6)

        info_row = QHBoxLayout()
        info_row.setContentsMargins(2, 0, 0, 0)
        info_row.setSpacing(6)

        self.cat_info_lbl = ElidedLabel("", right_col)
        self.cat_info_lbl.setFont(make_ui_font(8.0, bold=False))

        self.edit_cat_btn = QPushButton("编辑分类", right_col)
        self.edit_cat_btn.setCursor(CURSOR_POINTER)
        self.edit_cat_btn.setFont(make_ui_font(7.8, bold=True))
        self.edit_cat_btn.clicked.connect(self.open_edit_category_panel)

        self.open_dir_btn = QPushButton("打开目录", right_col)
        self.open_dir_btn.setCursor(CURSOR_POINTER)
        self.open_dir_btn.setFont(make_ui_font(7.8, bold=True))
        self.open_dir_btn.clicked.connect(self.open_current_category_dir)

        info_row.addWidget(self.cat_info_lbl, 1)
        info_row.addWidget(self.edit_cat_btn)
        info_row.addWidget(self.open_dir_btn)
        right_layout.addLayout(info_row)

        right_layout.addWidget(self._build_error_bar(right_col))
        right_layout.addWidget(self._build_confirm_bar(right_col))
        right_layout.addWidget(self._build_site_editor(right_col))
        right_layout.addWidget(self._build_cat_editor(right_col))

        self.search_input = QLineEdit(right_col)
        self.search_input.setFont(make_ui_font(9, bold=False))
        self.search_input.setPlaceholderText("filter")
        self.search_input.setClearButtonEnabled(True)
        self.search_input.textChanged.connect(lambda _t: self.render_sites(preserve_scroll=False))
        right_layout.addWidget(self.search_input)

        self.site_list = QListWidget(right_col)
        self.site_list.setVerticalScrollMode(SCROLL_PER_PIXEL)
        self.site_list.setHorizontalScrollBarPolicy(SCROLL_OFF)
        self.site_list.setSpacing(2)
        self.site_list.setContextMenuPolicy(CONTEXT_CUSTOM)
        self.site_list.currentRowChanged.connect(self.on_site_row_selected)
        self.site_list.itemDoubleClicked.connect(self.on_site_double_clicked)
        self.site_list.customContextMenuRequested.connect(self.on_site_context_menu)
        right_layout.addWidget(self.site_list, 1)

        body.addWidget(right_col, 1)
        return body

    def _build_error_bar(self, parent: QWidget) -> QFrame:
        self.load_error_bar = QFrame(parent)
        self.load_error_bar.setObjectName("errorBar")
        self.load_error_bar.setVisible(False)
        err_layout = QHBoxLayout(self.load_error_bar)
        err_layout.setContentsMargins(10, 6, 8, 6)
        err_layout.setSpacing(8)
        self.load_error_lbl = ElidedLabel("", self.load_error_bar)
        self.load_error_lbl.setFont(make_ui_font(8.0, bold=True))
        self.load_error_dir_btn = QPushButton("打开目录修复", self.load_error_bar)
        self.load_error_dir_btn.setCursor(CURSOR_POINTER)
        self.load_error_dir_btn.setFont(make_ui_font(7.8, bold=True))
        self.load_error_dir_btn.clicked.connect(self.open_current_category_dir)
        err_layout.addWidget(self.load_error_lbl, 1)
        err_layout.addWidget(self.load_error_dir_btn)
        return self.load_error_bar

    def _build_confirm_bar(self, parent: QWidget) -> QFrame:
        self.confirm_bar = QFrame(parent)
        self.confirm_bar.setObjectName("confirmBar")
        self.confirm_bar.setVisible(False)
        cf_layout = QHBoxLayout(self.confirm_bar)
        cf_layout.setContentsMargins(10, 7, 8, 7)
        cf_layout.setSpacing(8)
        self.confirm_lbl = ElidedLabel("", self.confirm_bar)
        self.confirm_lbl.setFont(make_ui_font(8.2, bold=True))
        self.confirm_cancel_btn = QPushButton("取消", self.confirm_bar)
        self.confirm_cancel_btn.setCursor(CURSOR_POINTER)
        self.confirm_cancel_btn.setFont(make_ui_font(7.8, bold=True))
        self.confirm_cancel_btn.clicked.connect(self._close_confirm_bar)
        self.confirm_ok_btn = QPushButton("确认删除", self.confirm_bar)
        self.confirm_ok_btn.setCursor(CURSOR_POINTER)
        self.confirm_ok_btn.setFont(make_ui_font(7.8, bold=True))
        self.confirm_ok_btn.clicked.connect(self._execute_pending_delete_category)
        cf_layout.addWidget(self.confirm_lbl, 1)
        cf_layout.addWidget(self.confirm_cancel_btn)
        cf_layout.addWidget(self.confirm_ok_btn)
        return self.confirm_bar

    def _build_site_editor(self, parent: QWidget) -> QFrame:
        self.site_editor_panel = QFrame(parent)
        self.site_editor_panel.setObjectName("editorPanel")
        self.site_editor_panel.setVisible(False)
        se_layout = QVBoxLayout(self.site_editor_panel)
        se_layout.setContentsMargins(12, 9, 12, 9)
        se_layout.setSpacing(6)

        se_hdr = QHBoxLayout()
        se_hdr.setContentsMargins(0, 0, 0, 0)
        self.se_title_lbl = QLabel("新增网站", self.site_editor_panel)
        self.se_title_lbl.setFont(make_ui_font(8.8, bold=True))
        self.se_close_btn = QPushButton("×", self.site_editor_panel)
        self.se_close_btn.setFixedSize(22, 20)
        self.se_close_btn.setCursor(CURSOR_POINTER)
        self.se_close_btn.setFont(make_ui_font(11, bold=True))
        self.se_close_btn.setToolTip("关闭编辑栏 (Esc)")
        self.se_close_btn.clicked.connect(self._close_site_editor)
        se_hdr.addWidget(self.se_title_lbl)
        se_hdr.addStretch(1)
        se_hdr.addWidget(self.se_close_btn)
        se_layout.addLayout(se_hdr)

        se_grid = QGridLayout()
        se_grid.setContentsMargins(0, 0, 0, 0)
        se_grid.setHorizontalSpacing(8)
        se_grid.setVerticalSpacing(5)

        url_lbl = QLabel("网址 URL:", self.site_editor_panel)
        url_lbl.setFont(make_ui_font(8.0, bold=False))
        url_row = QHBoxLayout()
        url_row.setContentsMargins(0, 0, 0, 0)
        url_row.setSpacing(5)
        self.se_url_edit = QLineEdit(self.site_editor_panel)
        self.se_url_edit.setFont(make_ui_font(8.5, bold=False))
        self.se_url_edit.setPlaceholderText("https://news.ycombinator.com")
        self.se_url_edit.returnPressed.connect(self._submit_site_editor)
        self.se_url_edit.textChanged.connect(lambda _t: self.se_err_lbl.setVisible(False))
        self.se_paste_btn = QPushButton("粘贴", self.site_editor_panel)
        self.se_paste_btn.setCursor(CURSOR_POINTER)
        self.se_paste_btn.setFont(make_ui_font(7.8, bold=True))
        self.se_paste_btn.setToolTip("从剪贴板填入网址")
        self.se_paste_btn.clicked.connect(self._paste_url_from_clipboard)
        url_row.addWidget(self.se_url_edit, 1)
        url_row.addWidget(self.se_paste_btn)

        name_lbl = QLabel("网站名称:", self.site_editor_panel)
        name_lbl.setFont(make_ui_font(8.0, bold=False))
        self.se_name_edit = QLineEdit(self.site_editor_panel)
        self.se_name_edit.setFont(make_ui_font(8.5, bold=False))
        self.se_name_edit.setPlaceholderText("留空则自动使用域名")
        self.se_name_edit.returnPressed.connect(self._submit_site_editor)

        note_lbl = QLabel("备注说明:", self.site_editor_panel)
        note_lbl.setFont(make_ui_font(8.0, bold=False))
        self.se_note_edit = QLineEdit(self.site_editor_panel)
        self.se_note_edit.setFont(make_ui_font(8.5, bold=False))
        self.se_note_edit.setPlaceholderText("可选备注说明")
        self.se_note_edit.returnPressed.connect(self._submit_site_editor)

        se_grid.addWidget(url_lbl, 0, 0)
        se_grid.addLayout(url_row, 0, 1)
        se_grid.addWidget(name_lbl, 1, 0)
        se_grid.addWidget(self.se_name_edit, 1, 1)
        se_grid.addWidget(note_lbl, 2, 0)
        se_grid.addWidget(self.se_note_edit, 2, 1)
        se_grid.setColumnStretch(1, 1)
        se_layout.addLayout(se_grid)

        self.se_err_lbl = QLabel("", self.site_editor_panel)
        self.se_err_lbl.setFont(make_ui_font(7.8, bold=True))
        self.se_err_lbl.setWordWrap(True)
        self.se_err_lbl.setVisible(False)
        se_layout.addWidget(self.se_err_lbl)

        se_foot = QHBoxLayout()
        se_foot.setContentsMargins(0, 2, 0, 0)
        se_foot.setSpacing(6)
        self.se_enabled_chk = QCheckBox("启用（点击悬浮图标时一同打开）", self.site_editor_panel)
        self.se_enabled_chk.setFont(make_ui_font(8.0, bold=False))
        self.se_enabled_chk.setCursor(CURSOR_POINTER)
        self.se_enabled_chk.setChecked(True)

        self.se_cancel_btn = QPushButton("取消", self.site_editor_panel)
        self.se_cancel_btn.setCursor(CURSOR_POINTER)
        self.se_cancel_btn.setFont(make_ui_font(8.0, bold=True))
        self.se_cancel_btn.clicked.connect(self._close_site_editor)

        self.se_save_btn = QPushButton("保存", self.site_editor_panel)
        self.se_save_btn.setCursor(CURSOR_POINTER)
        self.se_save_btn.setFont(make_ui_font(8.0, bold=True))
        self.se_save_btn.clicked.connect(self._submit_site_editor)

        se_foot.addWidget(self.se_enabled_chk)
        se_foot.addStretch(1)
        se_foot.addWidget(self.se_cancel_btn)
        se_foot.addWidget(self.se_save_btn)
        se_layout.addLayout(se_foot)
        return self.site_editor_panel

    def _build_cat_editor(self, parent: QWidget) -> QFrame:
        self.cat_editor_panel = QFrame(parent)
        self.cat_editor_panel.setObjectName("editorPanel")
        self.cat_editor_panel.setVisible(False)
        ce_layout = QVBoxLayout(self.cat_editor_panel)
        ce_layout.setContentsMargins(12, 9, 12, 9)
        ce_layout.setSpacing(6)

        ce_hdr = QHBoxLayout()
        ce_hdr.setContentsMargins(0, 0, 0, 0)
        self.ce_title_lbl = QLabel("新建分类文件夹", self.cat_editor_panel)
        self.ce_title_lbl.setFont(make_ui_font(8.8, bold=True))
        self.ce_close_btn = QPushButton("×", self.cat_editor_panel)
        self.ce_close_btn.setFixedSize(22, 20)
        self.ce_close_btn.setCursor(CURSOR_POINTER)
        self.ce_close_btn.setFont(make_ui_font(11, bold=True))
        self.ce_close_btn.setToolTip("关闭分类编辑栏 (Esc)")
        self.ce_close_btn.clicked.connect(self._close_cat_editor)
        ce_hdr.addWidget(self.ce_title_lbl)
        ce_hdr.addStretch(1)
        ce_hdr.addWidget(self.ce_close_btn)
        ce_layout.addLayout(ce_hdr)

        ce_grid = QGridLayout()
        ce_grid.setContentsMargins(0, 0, 0, 0)
        ce_grid.setHorizontalSpacing(8)
        ce_grid.setVerticalSpacing(5)

        id_lbl = QLabel("文件夹名:", self.cat_editor_panel)
        id_lbl.setFont(make_ui_font(8.0, bold=False))
        self.ce_id_edit = QLineEdit(self.cat_editor_panel)
        self.ce_id_edit.setFont(make_ui_font(8.5, bold=False))
        self.ce_id_edit.setPlaceholderText("finance / ai / world（英文小写）")
        self.ce_id_edit.textChanged.connect(lambda _t: self.ce_err_lbl.setVisible(False))
        self.ce_id_edit.returnPressed.connect(self._submit_cat_editor)

        name_lbl = QLabel("显示名称:", self.cat_editor_panel)
        name_lbl.setFont(make_ui_font(8.0, bold=False))
        self.ce_name_edit = QLineEdit(self.cat_editor_panel)
        self.ce_name_edit.setFont(make_ui_font(8.5, bold=False))
        self.ce_name_edit.setPlaceholderText("例如: 财经新闻")
        self.ce_name_edit.returnPressed.connect(self._submit_cat_editor)

        icon_lbl = QLabel("关联图标:", self.cat_editor_panel)
        icon_lbl.setFont(make_ui_font(8.0, bold=False))
        self.ce_icon_combo = QComboBox(self.cat_editor_panel)
        self.ce_icon_combo.setEditable(True)
        self.ce_icon_combo.setFont(make_ui_font(8.3, bold=False))
        self.ce_icon_combo.setCursor(CURSOR_POINTER)

        br_lbl = QLabel("打开浏览器:", self.cat_editor_panel)
        br_lbl.setFont(make_ui_font(8.0, bold=False))
        self.ce_browser_combo = QComboBox(self.cat_editor_panel)
        self.ce_browser_combo.setFont(make_ui_font(8.3, bold=False))
        self.ce_browser_combo.setCursor(CURSOR_POINTER)
        self.ce_browser_combo.addItem("跟随默认", "default")
        self.ce_browser_combo.addItem("Chrome", "chrome")
        self.ce_browser_combo.addItem("Edge", "edge")
        self.ce_browser_combo.addItem("Firefox", "firefox")

        desc_lbl = QLabel("分类描述:", self.cat_editor_panel)
        desc_lbl.setFont(make_ui_font(8.0, bold=False))
        self.ce_desc_edit = QLineEdit(self.cat_editor_panel)
        self.ce_desc_edit.setFont(make_ui_font(8.5, bold=False))
        self.ce_desc_edit.setPlaceholderText("可选分类描述")
        self.ce_desc_edit.returnPressed.connect(self._submit_cat_editor)

        ce_grid.addWidget(id_lbl, 0, 0)
        ce_grid.addWidget(self.ce_id_edit, 0, 1)
        ce_grid.addWidget(name_lbl, 0, 2)
        ce_grid.addWidget(self.ce_name_edit, 0, 3)
        ce_grid.addWidget(icon_lbl, 1, 0)
        ce_grid.addWidget(self.ce_icon_combo, 1, 1)
        ce_grid.addWidget(br_lbl, 1, 2)
        ce_grid.addWidget(self.ce_browser_combo, 1, 3)
        ce_grid.addWidget(desc_lbl, 2, 0)
        ce_grid.addWidget(self.ce_desc_edit, 2, 1, 1, 3)
        ce_grid.setColumnStretch(1, 1)
        ce_grid.setColumnStretch(3, 1)
        ce_layout.addLayout(ce_grid)

        self.ce_err_lbl = QLabel("", self.cat_editor_panel)
        self.ce_err_lbl.setFont(make_ui_font(7.8, bold=True))
        self.ce_err_lbl.setWordWrap(True)
        self.ce_err_lbl.setVisible(False)
        ce_layout.addWidget(self.ce_err_lbl)

        ce_foot = QHBoxLayout()
        ce_foot.setContentsMargins(0, 2, 0, 0)
        ce_foot.setSpacing(6)
        ce_foot.addStretch(1)
        self.ce_cancel_btn = QPushButton("取消", self.cat_editor_panel)
        self.ce_cancel_btn.setCursor(CURSOR_POINTER)
        self.ce_cancel_btn.setFont(make_ui_font(8.0, bold=True))
        self.ce_cancel_btn.clicked.connect(self._close_cat_editor)
        self.ce_save_btn = QPushButton("创建", self.cat_editor_panel)
        self.ce_save_btn.setCursor(CURSOR_POINTER)
        self.ce_save_btn.setFont(make_ui_font(8.0, bold=True))
        self.ce_save_btn.clicked.connect(self._submit_cat_editor)
        ce_foot.addWidget(self.ce_cancel_btn)
        ce_foot.addWidget(self.ce_save_btn)
        ce_layout.addLayout(ce_foot)
        return self.cat_editor_panel

    def _build_footer(self) -> QHBoxLayout:
        footer = QHBoxLayout()
        footer.setSpacing(6)

        self.add_site_btn = QPushButton("＋ 新增网站", self.card)
        self.add_site_btn.setCursor(CURSOR_POINTER)
        self.add_site_btn.setFont(make_ui_font(8, bold=True))
        self.add_site_btn.clicked.connect(self.open_add_site_panel)

        self.refresh_btn = QPushButton("Refresh", self.card)
        self.refresh_btn.setCursor(CURSOR_POINTER)
        self.refresh_btn.setFont(make_ui_font(8, bold=True))
        self.refresh_btn.clicked.connect(
            lambda _=False: self.reload_categories(select_cat_id=self.current_cat_id, close_editors=True)
        )

        self.open_all_btn = QPushButton("打开全部网站", self.card)
        self.open_all_btn.setCursor(CURSOR_POINTER)
        self.open_all_btn.setFont(make_ui_font(8, bold=True))
        self.open_all_btn.clicked.connect(self.open_current_category_all)

        footer.addWidget(self.add_site_btn)
        footer.addWidget(self.refresh_btn)
        footer.addStretch(1)
        footer.addWidget(self.open_all_btn)
        return footer

    # ------------------------------------------------------------------
    # State & Config Helpers
    # ------------------------------------------------------------------
    def _get_current_category(self):
        for c in self.categories:
            if c["id"] == self.current_cat_id:
                return c
        return None

    def _flash_status(self, msg: str, duration_ms: int = 2400):
        self._flash_msg = msg
        self._refresh_cat_info_text()
        self.flash_timer.start(duration_ms)

    def _clear_flash_status(self):
        self._flash_msg = ""
        self._refresh_cat_info_text()

    def _notify(self, msg: str, tip_type: str = "info", duration_ms: int = 1600):
        send_toast_notification(msg, duration_ms, tip_type)
        self._flash_status(msg, max(duration_ms, 2000))

    def _close_site_editor(self):
        self.site_editor_panel.setVisible(False)
        self.se_err_lbl.setVisible(False)
        self._editing_site_idx = None

    def _close_cat_editor(self):
        self.cat_editor_panel.setVisible(False)
        self.ce_err_lbl.setVisible(False)

    def _close_confirm_bar(self):
        self.confirm_bar.setVisible(False)
        self._pending_delete_cat_id = ""

    def _close_all_aux_panels(self, include_setting: bool = False):
        self._close_site_editor()
        self._close_cat_editor()
        self._close_confirm_bar()
        if include_setting:
            self.is_setting_open = False
            self.setting_panel.setVisible(False)
            self._update_setting_btn_style()

    def flush_ui_config(self):
        self.cfg["transparency"] = self.transparency
        self.cfg["default_browser"] = self.default_browser
        self.cfg["last_category"] = self.current_cat_id
        self.cfg["panel_width"] = max(MIN_PANEL_WIDTH, self.width())
        self.cfg["panel_height"] = max(MIN_PANEL_HEIGHT, self.height())
        save_ui_config(self.cfg)

    def _schedule_save_ui_config(self):
        self.save_cfg_timer.start(220)

    def _clamp_to_screen(self, anchor_x: int, anchor_y: int):
        ax, ay, (wL, wT, wR, wB) = get_cursor_work_area(anchor_x, anchor_y)
        panel_w = min(self.width(), max(MIN_PANEL_WIDTH, wR - wL - 24))
        panel_h = min(self.height(), max(MIN_PANEL_HEIGHT, wB - wT - 24))
        if panel_w != self.width() or panel_h != self.height():
            self.resize(panel_w, panel_h)
        pos_x = max(wL + 12, min(ax - panel_w // 2, wR - panel_w - 12))
        pos_y = max(wT + 12, min(ay - panel_h // 3, wB - panel_h - 12))
        self.move(pos_x, pos_y)

    # ------------------------------------------------------------------
    # Public Slots (Connected to LocalHttpController Bridge & Tray)
    # ------------------------------------------------------------------
    def show_panel(self, category: str = "", x: int = 0, y: int = 0):
        req_cat = category.strip().lower() if category else ""
        switching_cat = bool(req_cat and req_cat != self.current_cat_id)
        keep_editor = (
            not switching_cat
            and (self.site_editor_panel.isVisible() or self.cat_editor_panel.isVisible())
        )
        if not keep_editor:
            self.reload_categories(select_cat_id=(req_cat or self.current_cat_id), close_editors=switching_cat)
        self._clamp_to_screen(x, y)
        self.show()
        self.raise_()
        self.activateWindow()
        bring_window_topmost(self)

    def open_with_setting(self, category: str = ""):
        if not self.isVisible():
            self.show_panel(category=category, x=0, y=0)
        elif category:
            self.reload_categories(select_cat_id=category, close_editors=True)
        self._close_all_aux_panels(include_setting=False)
        self.is_setting_open = True
        self.setting_panel.setVisible(True)
        self._update_setting_btn_style()

    def open_category_and_toast(self, cat_id: str):
        now = time.monotonic()
        if now - self._last_open_all_ts < OPEN_ALL_COOLDOWN_SEC:
            return
        self._last_open_all_ts = now
        ok, msg = open_category_sites(cat_id, self.default_browser)
        self._notify(msg, "info" if ok else "error", 1800)

    # ------------------------------------------------------------------
    # Data Loading & Incremental Rendering
    # ------------------------------------------------------------------
    def reload_categories(self, select_cat_id: str = "", close_editors: bool = False):
        if close_editors:
            self._close_all_aux_panels(include_setting=False)

        self.categories = list_categories()
        ids = [c["id"] for c in self.categories]
        if select_cat_id and select_cat_id in ids:
            self.current_cat_id = select_cat_id
        elif self.current_cat_id not in ids:
            self.current_cat_id = ids[0] if ids else ""

        is_dark = self.transparency > 0
        self.cat_list.blockSignals(True)
        self.cat_list.clear()
        sel_row = -1
        for idx, cat in enumerate(self.categories):
            is_sel = (cat["id"] == self.current_cat_id)
            if is_sel:
                sel_row = idx
            rw = CategoryRowWidget(cat, is_dark=is_dark, selected=is_sel, parent=self.cat_list)
            item = QListWidgetItem(self.cat_list)
            item.setSizeHint(QSize(0, 46))
            item.setData(ROLE_USER, cat["id"])
            self.cat_list.addItem(item)
            self.cat_list.setItemWidget(item, rw)
        if sel_row >= 0:
            self.cat_list.setCurrentRow(sel_row)
        self.cat_list.blockSignals(False)

        self.render_sites(preserve_scroll=False)
        self._schedule_save_ui_config()

    def _update_active_category_row_in_place(self, cat: dict):
        is_dark = self.transparency > 0
        for i in range(self.cat_list.count()):
            it = self.cat_list.item(i)
            if it is not None and it.data(ROLE_USER) == cat["id"]:
                w = self.cat_list.itemWidget(it)
                if isinstance(w, CategoryRowWidget):
                    w.update_content(cat)
                    w.update_style(True, is_dark)
                break

    def _refresh_cat_info_text(self):
        if self._flash_msg:
            self.cat_info_lbl.setText(self._flash_msg)
            self.cat_info_lbl.setToolTip(self._flash_msg)
            return

        cat = self._get_current_category()
        if cat is None:
            self.cat_info_lbl.setText("请在左侧点击 + 新建分类文件夹")
            self.cat_info_lbl.setToolTip("")
            return

        cat_b = normalize_category_browser(cat.get("browser", "default"))
        b_label = f"默认({self.default_browser.capitalize()})" if cat_b == "default" else cat_b.capitalize()

        info_parts = [f"news\\{cat['id']}\\", f"图标: {cat.get('icon', '')}", f"浏览器: {b_label}"]
        if cat.get("description"):
            info_parts.append(cat["description"])
        full_txt = "  |  ".join(info_parts)
        self.cat_info_lbl.setText(full_txt)
        self.cat_info_lbl.setToolTip(full_txt)

    def render_sites(self, preserve_scroll: bool = True, select_real_idx=None):
        cat = self._get_current_category()
        is_dark = self.transparency > 0
        sb = self.site_list.verticalScrollBar()
        saved_scroll = sb.value() if preserve_scroll else 0

        if select_real_idx is None:
            cur_row = self.site_list.currentRow()
            if cur_row >= 0:
                cur_item = self.site_list.item(cur_row)
                if cur_item is not None:
                    select_real_idx = cur_item.data(ROLE_USER)

        self.site_list.blockSignals(True)
        self.site_list.clear()

        if cat is None:
            self.site_list.blockSignals(False)
            self.count_lbl.setText("0 分类")
            self.load_error_bar.setVisible(False)
            self._refresh_cat_info_text()
            self.add_site_btn.setEnabled(False)
            self.edit_cat_btn.setEnabled(False)
            self.open_dir_btn.setEnabled(False)
            self.open_all_btn.setEnabled(False)
            return

        load_err = cat.get("_load_error", "")
        self.load_error_bar.setVisible(bool(load_err))
        if load_err:
            self.load_error_lbl.setText(load_err)
            self.load_error_lbl.setToolTip(load_err)

        editable = not bool(load_err)
        self.add_site_btn.setEnabled(editable)
        self.edit_cat_btn.setEnabled(editable)
        self.open_dir_btn.setEnabled(True)

        sites = cat.get("sites", [])
        enabled_cnt = sum(1 for s in sites if s.get("enabled", True))
        self.open_all_btn.setEnabled(editable and enabled_cnt > 0)

        kw = self.search_input.text().strip().lower()
        filtered = [
            (real_idx, site)
            for real_idx, site in enumerate(sites)
            if not kw or kw in f"{site.get('name', '')} {site.get('url', '')} {site.get('note', '')}".lower()
        ]

        if kw and len(filtered) != len(sites):
            self.count_lbl.setText(f"{cat['id']} · {len(filtered)}/{len(sites)} 站")
        else:
            self.count_lbl.setText(f"{cat['id']} · {enabled_cnt}/{len(sites)} 站")

        self._refresh_cat_info_text()

        allow_reorder = (not kw) and editable
        target_row = 0
        for display_idx, (real_idx, site) in enumerate(filtered):
            rw = SiteRowWidget(
                display_idx + 1,
                real_idx,
                site,
                can_move_up=allow_reorder and (real_idx > 0),
                can_move_down=allow_reorder and (real_idx < len(sites) - 1),
                is_dark=is_dark,
                parent=self.site_list,
            )
            rw.toggle_clicked.connect(self.toggle_site_enabled)
            rw.move_up_clicked.connect(lambda idx: self.move_site(idx, -1))
            rw.move_down_clicked.connect(lambda idx: self.move_site(idx, 1))
            rw.open_clicked.connect(self.open_single_site)
            rw.edit_clicked.connect(self.open_edit_site_panel)
            rw.delete_clicked.connect(self.delete_site)

            item = QListWidgetItem(self.site_list)
            item.setSizeHint(QSize(0, 48))
            item.setData(ROLE_USER, real_idx)
            self.site_list.addItem(item)
            self.site_list.setItemWidget(item, rw)

            if select_real_idx is not None and real_idx == select_real_idx:
                target_row = display_idx

        if filtered:
            self.site_list.setCurrentRow(target_row)
            cur_item = self.site_list.item(target_row)
            if cur_item is not None:
                cur_w = self.site_list.itemWidget(cur_item)
                if isinstance(cur_w, SiteRowWidget):
                    cur_w.update_style(True, is_dark)

        self.site_list.blockSignals(False)
        if preserve_scroll:
            sb.setValue(min(saved_scroll, sb.maximum()))

    def _save_current_category(self, msg: str = "", select_real_idx=None, preserve_scroll: bool = True) -> bool:
        cat = self._get_current_category()
        if cat is None:
            return False
        ok, err = save_category(cat)
        if not ok:
            self._notify(err, "error", 2600)
            return False
        self._update_active_category_row_in_place(cat)
        self.render_sites(preserve_scroll=preserve_scroll, select_real_idx=select_real_idx)
        if msg:
            self._notify(msg, "info", 1400)
        return True

    # ------------------------------------------------------------------
    # Inline Site Editor
    # ------------------------------------------------------------------
    def open_add_site_panel(self):
        cat = self._get_current_category()
        if cat is None or cat.get("_load_error"):
            return
        self._close_all_aux_panels(include_setting=True)
        self._editing_site_idx = None
        self.se_title_lbl.setText(f"新增网站 · {cat['name']}")
        self.se_url_edit.clear()
        self.se_name_edit.clear()
        self.se_note_edit.clear()
        self.se_enabled_chk.setChecked(True)
        self.se_save_btn.setText("添加")
        self.se_err_lbl.setVisible(False)
        self.site_editor_panel.setVisible(True)
        self.se_url_edit.setFocus()

    def open_edit_site_panel(self, real_idx: int):
        cat = self._get_current_category()
        if cat is None or cat.get("_load_error") or not (0 <= real_idx < len(cat["sites"])):
            return
        site = cat["sites"][real_idx]
        self._close_all_aux_panels(include_setting=True)
        self._editing_site_idx = real_idx
        self.se_title_lbl.setText(f"编辑网站 · #{real_idx + 1:02d}")
        self.se_url_edit.setText(site.get("url", ""))
        self.se_name_edit.setText(site.get("name", ""))
        self.se_note_edit.setText(site.get("note", ""))
        self.se_enabled_chk.setChecked(bool(site.get("enabled", True)))
        self.se_save_btn.setText("保存")
        self.se_err_lbl.setVisible(False)
        self.site_editor_panel.setVisible(True)
        self.se_name_edit.setFocus()
        self.se_name_edit.selectAll()

    def _paste_url_from_clipboard(self):
        raw = QApplication.clipboard().text() or ""
        cleaned = re.sub(r"[\r\n\t]+", "", raw).strip()
        if cleaned:
            self.se_url_edit.setText(cleaned)
            if not self.se_name_edit.text().strip():
                sanitized = sanitize_url(cleaned)
                if sanitized:
                    self.se_name_edit.setPlaceholderText(f"留空则使用: {default_site_name_from_url(sanitized)}")
            self.se_url_edit.setFocus()

    def _submit_site_editor(self):
        cat = self._get_current_category()
        if cat is None or cat.get("_load_error"):
            return

        url = sanitize_url(self.se_url_edit.text())
        if not url:
            self.se_err_lbl.setText("请输入合法的 http:// 或 https:// 网址。")
            self.se_err_lbl.setVisible(True)
            self.se_url_edit.setFocus()
            return

        name = self.se_name_edit.text().strip() or default_site_name_from_url(url)
        note = self.se_note_edit.text().strip()
        enabled = self.se_enabled_chk.isChecked()

        sites = cat["sites"]
        is_duplicate = any(
            i != self._editing_site_idx and s.get("url", "").rstrip("/").lower() == url.rstrip("/").lower()
            for i, s in enumerate(sites)
        )

        if self._editing_site_idx is None:
            sites.append({"name": name, "url": url, "enabled": enabled, "note": note})
            target_idx = len(sites) - 1
            msg = f"已添加: {name}" + ("（网址与已有条目重复）" if is_duplicate else "")
            if self._save_current_category(msg, select_real_idx=target_idx, preserve_scroll=False):
                self._close_site_editor()
                self.site_list.scrollToBottom()
        else:
            idx = self._editing_site_idx
            if not (0 <= idx < len(sites)):
                self._close_site_editor()
                return
            updated = dict(sites[idx])
            updated.update({"name": name, "url": url, "enabled": enabled, "note": note})
            sites[idx] = updated
            msg = f"已保存: {name}" + ("（网址与已有条目重复）" if is_duplicate else "")
            if self._save_current_category(msg, select_real_idx=idx, preserve_scroll=True):
                self._close_site_editor()

    # ------------------------------------------------------------------
    # Inline Category Editor & Delete Confirmation
    # ------------------------------------------------------------------
    def _populate_icon_combo(self, current_icon: str, cat_id: str = ""):
        self.ce_icon_combo.clear()
        for fn in discover_icon_names(cat_id):
            self.ce_icon_combo.addItem(fn)
        self.ce_icon_combo.setEditText(current_icon)

    def open_add_category_panel(self):
        self._close_all_aux_panels(include_setting=True)
        self._editing_cat_mode = "new"
        self.ce_title_lbl.setText("新建分类文件夹")
        self.ce_id_edit.setReadOnly(False)
        self.ce_id_edit.setToolTip("")
        self.ce_id_edit.clear()
        self.ce_name_edit.clear()
        self._populate_icon_combo("", "")
        self.ce_browser_combo.setCurrentIndex(0)
        self.ce_desc_edit.clear()
        self.ce_save_btn.setText("创建")
        self.ce_err_lbl.setVisible(False)
        self.cat_editor_panel.setVisible(True)
        self.ce_id_edit.setFocus()

    def open_edit_category_panel(self):
        cat = self._get_current_category()
        if cat is None or cat.get("_load_error"):
            return
        self._close_all_aux_panels(include_setting=True)
        self._editing_cat_mode = "edit"
        self.ce_title_lbl.setText(f"编辑分类 · {cat['id']}")
        self.ce_id_edit.setText(cat["id"])
        self.ce_id_edit.setReadOnly(True)
        self.ce_id_edit.setToolTip("已有分类目录名固定，以防破坏 AHK 联动绑定")
        self.ce_name_edit.setText(cat.get("name", ""))
        self._populate_icon_combo(cat.get("icon", f"news-{cat['id']}.png"), cat["id"])
        b_idx = self.ce_browser_combo.findData(normalize_category_browser(cat.get("browser", "default")))
        self.ce_browser_combo.setCurrentIndex(b_idx if b_idx >= 0 else 0)
        self.ce_desc_edit.setText(cat.get("description", ""))
        self.ce_save_btn.setText("保存")
        self.ce_err_lbl.setVisible(False)
        self.cat_editor_panel.setVisible(True)
        self.ce_name_edit.setFocus()
        self.ce_name_edit.selectAll()

    def _submit_cat_editor(self):
        if self._editing_cat_mode == "new":
            cid, err = validate_category_id(self.ce_id_edit.text())
            if err:
                self.ce_err_lbl.setText(err)
                self.ce_err_lbl.setVisible(True)
                self.ce_id_edit.setFocus()
                return
            if (SCRIPT_DIR / cid).exists():
                self.ce_err_lbl.setText(f"Z-Modules\\news\\{cid} 已存在，请换一个名称。")
                self.ce_err_lbl.setVisible(True)
                self.ce_id_edit.setFocus()
                return

            new_cat = {
                "id": cid,
                "name": self.ce_name_edit.text().strip() or f"{cid.title()} 新闻",
                "icon": self.ce_icon_combo.currentText().strip() or f"news-{cid}.png",
                "browser": normalize_category_browser(self.ce_browser_combo.currentData()),
                "description": self.ce_desc_edit.text().strip(),
                "sites": [],
            }
            ok, save_err = save_category(new_cat)
            if not ok:
                self.ce_err_lbl.setText(save_err)
                self.ce_err_lbl.setVisible(True)
                return
            self._close_cat_editor()
            self.reload_categories(select_cat_id=cid, close_editors=False)
            self._notify(f"已创建分类文件夹: news\\{cid}", "info", 1600)
        else:
            cat = self._get_current_category()
            if cat is None or cat.get("_load_error"):
                return
            cat["name"] = self.ce_name_edit.text().strip() or cat["id"]
            cat["icon"] = self.ce_icon_combo.currentText().strip() or f"news-{cat['id']}.png"
            cat["browser"] = normalize_category_browser(self.ce_browser_combo.currentData())
            cat["description"] = self.ce_desc_edit.text().strip()
            if self._save_current_category(f"已更新分类 [{cat['name']}]"):
                self._close_cat_editor()

    def request_delete_category(self, cat_id: str):
        cat = load_category(cat_id)
        if cat is None:
            return
        self._close_all_aux_panels(include_setting=True)
        self._pending_delete_cat_id = cat_id
        self.confirm_lbl.setText(f"确认删除分类 [{cat['name']}]（news\\{cat_id}\\）及其全部配置？")
        self.confirm_bar.setVisible(True)

    def _execute_pending_delete_category(self):
        cat_id = self._pending_delete_cat_id
        self._close_confirm_bar()
        if not cat_id:
            return
        cat = load_category(cat_id)
        display_name = cat["name"] if cat else cat_id
        ok, err = delete_category_folder(cat_id)
        if not ok:
            self._notify(f"删除失败: {err}", "error", 2400)
            return
        self.reload_categories(close_editors=True)
        self._notify(f"已删除分类 [{display_name}]", "info", 1600)

    # ------------------------------------------------------------------
    # Category & Site Operations
    # ------------------------------------------------------------------
    def on_category_selected(self, cur_item, _prev_item):
        if cur_item is None:
            return
        new_id = cur_item.data(ROLE_USER)
        if not new_id or new_id == self.current_cat_id:
            return
        self._close_all_aux_panels(include_setting=False)
        self.current_cat_id = new_id
        self.search_input.blockSignals(True)
        self.search_input.clear()
        self.search_input.blockSignals(False)

        is_dark = self.transparency > 0
        for i in range(self.cat_list.count()):
            it = self.cat_list.item(i)
            w = self.cat_list.itemWidget(it)
            if isinstance(w, CategoryRowWidget):
                w.update_style(it.data(ROLE_USER) == new_id, is_dark)

        self.render_sites(preserve_scroll=False)
        self._schedule_save_ui_config()

    def open_current_category_dir(self):
        if self.current_cat_id:
            open_folder_in_explorer(SCRIPT_DIR / self.current_cat_id)

    def open_current_category_all(self):
        if self.current_cat_id:
            self.open_category_and_toast(self.current_cat_id)

    def delete_site(self, real_idx: int):
        cat = self._get_current_category()
        if cat is None or cat.get("_load_error") or not (0 <= real_idx < len(cat["sites"])):
            return
        if self.site_editor_panel.isVisible() and self._editing_site_idx is not None:
            if self._editing_site_idx == real_idx:
                self._close_site_editor()
            elif self._editing_site_idx > real_idx:
                self._editing_site_idx -= 1
        target_name = cat["sites"][real_idx]["name"]
        cat["sites"].pop(real_idx)
        next_idx = min(real_idx, len(cat["sites"]) - 1) if cat["sites"] else None
        self._save_current_category(f"已删除: {target_name}", select_real_idx=next_idx, preserve_scroll=True)

    def toggle_site_enabled(self, real_idx: int):
        cat = self._get_current_category()
        if cat is None or cat.get("_load_error") or not (0 <= real_idx < len(cat["sites"])):
            return
        cur = bool(cat["sites"][real_idx].get("enabled", True))
        cat["sites"][real_idx]["enabled"] = not cur
        state_txt = "已启用" if not cur else "已停用"
        self._save_current_category(
            f"{state_txt}: {cat['sites'][real_idx]['name']}",
            select_real_idx=real_idx,
            preserve_scroll=True,
        )

    def move_site(self, real_idx: int, delta: int):
        cat = self._get_current_category()
        if cat is None or cat.get("_load_error"):
            return
        sites = cat["sites"]
        new_idx = real_idx + delta
        if not (0 <= real_idx < len(sites) and 0 <= new_idx < len(sites)):
            return
        sites[real_idx], sites[new_idx] = sites[new_idx], sites[real_idx]
        if self._editing_site_idx == real_idx:
            self._editing_site_idx = new_idx
        elif self._editing_site_idx == new_idx:
            self._editing_site_idx = real_idx
        self._save_current_category("", select_real_idx=new_idx, preserve_scroll=True)

    def move_site_to_top(self, real_idx: int):
        cat = self._get_current_category()
        if cat is None or cat.get("_load_error"):
            return
        sites = cat["sites"]
        if not (0 < real_idx < len(sites)):
            return
        item = sites.pop(real_idx)
        sites.insert(0, item)
        self._close_site_editor()
        self._save_current_category(f"已置顶: {item['name']}", select_real_idx=0, preserve_scroll=False)

    def open_single_site(self, real_idx: int):
        cat = self._get_current_category()
        if cat is None or not (0 <= real_idx < len(cat["sites"])):
            return
        site = cat["sites"][real_idx]
        browser = resolve_effective_browser(cat.get("browser", "default"), self.default_browser)
        ok, err = open_urls_in_normal_window([site["url"]], browser)
        if ok:
            self._notify(f"已打开: {site['name']}", "info", 1300)
        else:
            self._notify(err, "error", 2000)

    def on_site_row_selected(self, row: int):
        is_dark = self.transparency > 0
        for i in range(self.site_list.count()):
            item = self.site_list.item(i)
            w = self.site_list.itemWidget(item)
            if isinstance(w, SiteRowWidget):
                w.update_style(i == row, is_dark)

    def on_site_double_clicked(self, item: QListWidgetItem):
        real_idx = item.data(ROLE_USER)
        if real_idx is not None:
            self.open_edit_site_panel(int(real_idx))

    # ------------------------------------------------------------------
    # Context Menus
    # ------------------------------------------------------------------
    def _build_menu(self) -> QMenu:
        menu = QMenu(self)
        menu.setFont(make_ui_font(9, bold=False))
        menu.setStyleSheet(build_menu_css(self.transparency > 0))
        return menu

    def on_category_context_menu(self, pos):
        item = self.cat_list.itemAt(pos)
        if not item:
            return
        cat_id = item.data(ROLE_USER)
        if not cat_id:
            return
        self.cat_list.setCurrentItem(item)

        self.is_context_menu_open = True
        menu = self._build_menu()
        act_open_all = menu.addAction("打开该分类全部网站")
        act_edit = menu.addAction("编辑分类信息")
        act_dir = menu.addAction("打开所在文件夹")
        menu.addSeparator()
        act_del = menu.addAction("删除分类文件夹")

        chosen = exec_menu(menu, self.cat_list.mapToGlobal(pos))
        self.is_context_menu_open = False

        if chosen == act_open_all:
            self.open_category_and_toast(cat_id)
        elif chosen == act_edit:
            self.open_edit_category_panel()
        elif chosen == act_dir:
            open_folder_in_explorer(SCRIPT_DIR / cat_id)
        elif chosen == act_del:
            self.request_delete_category(cat_id)

    def on_site_context_menu(self, pos):
        item = self.site_list.itemAt(pos)
        if not item:
            return
        real_idx = item.data(ROLE_USER)
        cat = self._get_current_category()
        if real_idx is None or cat is None or not (0 <= int(real_idx) < len(cat["sites"])):
            return
        real_idx = int(real_idx)
        site = cat["sites"][real_idx]
        editable = not bool(cat.get("_load_error"))

        self.is_context_menu_open = True
        menu = self._build_menu()
        act_open = menu.addAction("在浏览器打开此网站")
        act_copy = menu.addAction("复制网址")
        act_edit = menu.addAction("编辑网站信息")
        act_toggle = menu.addAction("停用" if site.get("enabled", True) else "启用")
        menu.addSeparator()
        act_top = menu.addAction("移到顶部")
        act_up = menu.addAction("上移")
        act_down = menu.addAction("下移")
        menu.addSeparator()
        act_del = menu.addAction("删除")

        is_filtering = bool(self.search_input.text().strip())
        for act in (act_edit, act_toggle, act_del):
            act.setEnabled(editable)
        act_top.setEnabled(editable and not is_filtering and real_idx > 0)
        act_up.setEnabled(editable and not is_filtering and real_idx > 0)
        act_down.setEnabled(editable and not is_filtering and real_idx < len(cat["sites"]) - 1)

        chosen = exec_menu(menu, self.site_list.mapToGlobal(pos))
        self.is_context_menu_open = False

        if chosen == act_open:
            self.open_single_site(real_idx)
        elif chosen == act_copy:
            QApplication.clipboard().setText(site["url"])
            self._notify(f"已复制网址: {site['name']}", "info", 1300)
        elif chosen == act_edit:
            self.open_edit_site_panel(real_idx)
        elif chosen == act_toggle:
            self.toggle_site_enabled(real_idx)
        elif chosen == act_top:
            self.move_site_to_top(real_idx)
        elif chosen == act_up:
            self.move_site(real_idx, -1)
        elif chosen == act_down:
            self.move_site(real_idx, 1)
        elif chosen == act_del:
            self.delete_site(real_idx)

    # ------------------------------------------------------------------
    # Settings & Theme Application
    # ------------------------------------------------------------------
    def toggle_setting_panel(self):
        new_state = not self.is_setting_open
        if new_state:
            self._close_all_aux_panels(include_setting=False)
        self.is_setting_open = new_state
        self.setting_panel.setVisible(self.is_setting_open)
        self._update_setting_btn_style()

    def on_opacity_slider_changed(self, value: int):
        self.apply_transparency_theme(value, save=True)

    def set_transparency_from_preset(self, value: int):
        clamped = clamp_transparency(value)
        if self.opacity_slider.value() != clamped:
            self.opacity_slider.setValue(clamped)
        else:
            self.apply_transparency_theme(clamped, save=True)

    def on_default_browser_changed(self):
        self.default_browser = normalize_browser(self.def_browser_combo.currentData())
        self._refresh_cat_info_text()
        self._schedule_save_ui_config()

    def _update_setting_btn_style(self):
        tokens = build_theme_tokens(self.transparency)
        self.setting_btn.setStyleSheet(build_setting_btn_css(tokens, self.is_setting_open))

    def apply_transparency_theme(self, transparency: int, save: bool = True):
        t = clamp_transparency(transparency)
        self.transparency = t
        tokens = build_theme_tokens(t)
        css = build_popup_stylesheets(tokens)

        self.opacity_val_lbl.setText(format_opacity_label(t))
        self.shadow_effect.setEnabled(not tokens.is_dark)

        self.card.setStyleSheet(css["main_card"])
        self.setting_panel.setStyleSheet(css["setting_panel"])
        self.cp_title_lbl.setStyleSheet(css["cp_title"])
        self.def_browser_lbl.setStyleSheet(css["def_browser_lbl"])
        self.opacity_val_lbl.setStyleSheet(css["opacity_val"])
        self.opacity_slider.setStyleSheet(css["slider"])

        for btn, p_val in self.preset_buttons:
            btn.setStyleSheet(css["preset_active"] if p_val == t else css["preset_idle"])

        self.load_error_bar.setStyleSheet(css["error_bar"])
        self.load_error_lbl.setStyleSheet(css["error_lbl"])
        self.confirm_bar.setStyleSheet(css["confirm_bar"])
        self.confirm_lbl.setStyleSheet(css["confirm_lbl"])

        self.site_editor_panel.setStyleSheet(css["editor_panel"])
        self.cat_editor_panel.setStyleSheet(css["editor_panel"])
        for lbl in (self.se_title_lbl, self.ce_title_lbl):
            lbl.setStyleSheet(css["editor_title"])
        for lbl in (self.se_err_lbl, self.ce_err_lbl):
            lbl.setStyleSheet(css["editor_err"])

        self.count_lbl.setStyleSheet(css["count_lbl"])
        self.header_title_lbl.setStyleSheet(css["header_title"])
        self.cat_hdr_lbl.setStyleSheet(css["cat_hdr_lbl"])
        self.cat_info_lbl.setStyleSheet(css["cat_info_lbl"])

        for b in (self.hide_btn, self.se_close_btn, self.ce_close_btn):
            b.setStyleSheet(css["close_icon_btn"])

        self.def_browser_combo.setStyleSheet(css["def_browser_combo"])
        self.search_input.setStyleSheet(css["search_input"])
        self.cat_list.setStyleSheet(css["list_widget"])
        self.site_list.setStyleSheet(css["list_widget"])

        for b in (
            self.add_cat_btn,
            self.edit_cat_btn,
            self.open_dir_btn,
            self.load_error_dir_btn,
            self.confirm_cancel_btn,
            self.se_paste_btn,
            self.se_cancel_btn,
            self.ce_cancel_btn,
            self.refresh_btn,
        ):
            b.setStyleSheet(css["subtle_btn"])

        for b in (self.se_save_btn, self.ce_save_btn, self.confirm_ok_btn):
            b.setStyleSheet(css["primary_rose_btn"])

        self.add_site_btn.setStyleSheet(css["add_site_btn"])
        self.open_all_btn.setStyleSheet(css["open_all_btn"])
        self.setting_btn.setStyleSheet(build_setting_btn_css(tokens, self.is_setting_open))

        for i in range(self.cat_list.count()):
            it = self.cat_list.item(i)
            w = self.cat_list.itemWidget(it)
            if isinstance(w, CategoryRowWidget):
                w.update_style(it.data(ROLE_USER) == self.current_cat_id, tokens.is_dark)

        cur_site_row = self.site_list.currentRow()
        for i in range(self.site_list.count()):
            it = self.site_list.item(i)
            w = self.site_list.itemWidget(it)
            if isinstance(w, SiteRowWidget):
                w.update_style(i == cur_site_row, tokens.is_dark)

        if save:
            self._schedule_save_ui_config()

    # ------------------------------------------------------------------
    # All-Edge Borderless Resize & Drag-to-Move
    # ------------------------------------------------------------------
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

    def _apply_edge_cursor(self, edges: str):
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

    def _is_interactive_child(self, child) -> bool:
        if child is None:
            return False
        if isinstance(child, (QAbstractButton, QComboBox, QLineEdit, QAbstractSlider, QAbstractSpinBox)):
            return True
        if child is self.site_list or child is self.cat_list:
            return True
        if self.site_list.isAncestorOf(child) or self.cat_list.isAncestorOf(child):
            return True
        return False

    def _is_in_outer_border(self, lpos) -> bool:
        m = self.OUTER_MARGIN
        return lpos.x() <= m or lpos.y() <= m or lpos.x() >= self.width() - m or lpos.y() >= self.height() - m

    def eventFilter(self, obj, event):
        if not self.isVisible():
            return super().eventFilter(obj, event)
        if not isinstance(obj, QWidget) or obj.window() is not self:
            return super().eventFilter(obj, event)

        ev_type = event.type()
        if ev_type in (EV_MOVE, EV_PRESS, EV_RELEASE):
            gpos = event_global_pos(event)
            lpos = self.mapFromGlobal(gpos)

            if ev_type == EV_MOVE:
                if (self._resize_edges or self._is_dragging) and not bool(event.buttons() & MOUSE_LEFT):
                    if self._resize_edges:
                        self._schedule_save_ui_config()
                    self._resize_edges = ""
                    self._resize_start_global = None
                    self._resize_start_geom = None
                    self._is_dragging = False
                    self._drag_offset = None
                    self.unsetCursor()
                    return super().eventFilter(obj, event)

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

                self._apply_edge_cursor(self._detect_resize_edges(lpos))

            elif ev_type == EV_PRESS and event.button() == MOUSE_LEFT:
                child = self.childAt(lpos)
                edges = self._detect_resize_edges(lpos)
                if edges and (self._is_in_outer_border(lpos) or not self._is_interactive_child(child)):
                    self._resize_edges = edges
                    self._resize_start_global = gpos
                    self._resize_start_geom = QRect(self.geometry())
                    return True

                if not self._is_interactive_child(child):
                    self._is_dragging = True
                    self._drag_offset = gpos - self.frameGeometry().topLeft()
                    return True

            elif ev_type == EV_RELEASE and event.button() == MOUSE_LEFT:
                if self._resize_edges:
                    self._resize_edges = ""
                    self._resize_start_global = None
                    self._resize_start_geom = None
                    self._schedule_save_ui_config()
                    return True
                if self._is_dragging:
                    self._is_dragging = False
                    self._drag_offset = None
                    return True

        return super().eventFilter(obj, event)

    # ------------------------------------------------------------------
    # Keyboard & Window Lifecycle Events
    # ------------------------------------------------------------------
    def keyPressEvent(self, event):
        key = event.key()
        if has_mod(event.modifiers(), MOD_CTRL) and key == KEY_S:
            if self.site_editor_panel.isVisible():
                self._submit_site_editor()
                return
            if self.cat_editor_panel.isVisible():
                self._submit_cat_editor()
                return

        if key == KEY_ESC:
            if self.confirm_bar.isVisible():
                self._close_confirm_bar()
            elif self.site_editor_panel.isVisible():
                self._close_site_editor()
            elif self.cat_editor_panel.isVisible():
                self._close_cat_editor()
            elif self.is_setting_open:
                self.is_setting_open = False
                self.setting_panel.setVisible(False)
                self._update_setting_btn_style()
            else:
                self.hide()
            return

        in_editor = (
            self.site_editor_panel.isVisible()
            or self.cat_editor_panel.isVisible()
            or self.search_input.hasFocus()
        )
        if not in_editor and key == KEY_DELETE:
            cur = self.site_list.currentItem()
            if cur is not None:
                real_idx = cur.data(ROLE_USER)
                if real_idx is not None:
                    self.delete_site(int(real_idx))
            return
        if not in_editor and key in (KEY_RETURN, KEY_ENTER):
            cur = self.site_list.currentItem()
            if cur is not None:
                real_idx = cur.data(ROLE_USER)
                if real_idx is not None:
                    self.open_edit_site_panel(int(real_idx))
            return

        super().keyPressEvent(event)

    def hideEvent(self, event):
        if self.save_cfg_timer.isActive():
            self.save_cfg_timer.stop()
            self.flush_ui_config()
        self._is_dragging = False
        self._drag_offset = None
        self._resize_edges = ""
        super().hideEvent(event)

    def closeEvent(self, event):
        event.ignore()
        self.hide()