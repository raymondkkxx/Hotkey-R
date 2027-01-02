# -*- coding: utf-8 -*-
"""
主窗口装配模块（参考 window_list_server.py 的无边框圆角卡片、双字体与透明度主题风格）
包含：可拖拽标题栏、可折叠 Setting 面板、组合存档快捷切换栏、三栏分屏编辑区与全边缘缩放。
"""

from __future__ import annotations

from .combo_bar import ComboBar
from .constants import (
    APP_TITLE,
    DEFAULT_PANEL_HEIGHT,
    DEFAULT_PANEL_WIDTH,
    FONT_STYLE_BASE,
    MIN_PANEL_HEIGHT,
    MIN_PANEL_WIDTH,
    RESIZE_MARGIN,
    clamp_dimension,
    clamp_transparency,
)
from .main_window_actions import QuickAllWindowActionsMixin
from .qt_compat import (
    ALIGN_CENTER,
    ASPECT_KEEP,
    CURSOR_BDIAG,
    CURSOR_FDIAG,
    CURSOR_HOR,
    CURSOR_POINTER,
    CURSOR_SIZEALL,
    CURSOR_VER,
    EV_MOUSE_MOVE,
    EV_MOUSE_PRESS,
    EV_MOUSE_RELEASE,
    FLAG_FRAMELESS_WIN,
    FLAG_STAYS_ON_TOP,
    KEY_ESC,
    KEY_S,
    MOD_CTRL,
    MOUSE_LEFT,
    ORIENT_HORIZONTAL,
    SCROLLBAR_ALWAYS_OFF,
    SCROLLBAR_AS_NEEDED,
    TRANSFORM_SMOOTH,
    WA_STYLED_BG,
    WA_TRANSLUCENT,
    QApplication,
    QButtonGroup,
    QColor,
    QFrame,
    QGraphicsDropShadowEffect,
    QHBoxLayout,
    QLabel,
    QLineEdit,
    QListWidget,
    QMainWindow,
    QPixmap,
    QPushButton,
    QRadioButton,
    QRect,
    QScrollArea,
    QSplitter,
    QtCore,
    QTextBrowser,
    QTextEdit,
    QTimer,
    QVBoxLayout,
    QWidget,
    global_pos_from_event,
    make_ui_font,
)
from .setting_panel import SettingPanel
from .storage import ConfigStore, find_icon_path
from .theme import (
    build_button_qss,
    build_line_edit_qss,
    build_list_widget_qss,
    build_main_card_qss,
    build_palette,
    build_pill_label_qss,
    build_radio_qss,
    build_scroll_area_qss,
    build_section_panel_qss,
    build_splitter_qss,
    build_text_area_qss,
)

_EV_DBLCLICK = (
    QtCore.QEvent.Type.MouseButtonDblClick
    if hasattr(QtCore.QEvent, "Type")
    else QtCore.QEvent.MouseButtonDblClick
)
_EV_WIN_STATE = (
    QtCore.QEvent.Type.WindowStateChange
    if hasattr(QtCore.QEvent, "Type")
    else QtCore.QEvent.WindowStateChange
)


class QuickAllMainWindow(QuickAllWindowActionsMixin, QMainWindow):
    """聚合悬浮搜索管理器无边框主窗口。"""

    def __init__(self) -> None:
        super().__init__()
        self.setWindowTitle(APP_TITLE)
        self.setMinimumSize(MIN_PANEL_WIDTH, MIN_PANEL_HEIGHT)
        self.setMouseTracking(True)

        # 读取配置与初始化状态
        self.store = ConfigStore()
        state = self.store.load()
        self.engines: list[dict] = state["engines"]
        self.profiles: list[dict] = state["profiles"]
        self.active_profile_id: str = state["active_profile_id"]
        self.presets: list[dict] = state["presets"]
        self.active_index: int = state["active_index"]
        self.ui_cfg: dict = state["ui"]
        self.transparency: int = clamp_transparency(self.ui_cfg.get("transparency"))
        self.always_on_top: bool = bool(self.ui_cfg.get("always_on_top", False))

        self.is_loading_ui = False
        self.is_setting_open = False
        self.engine_rows = []
        self._ui_ready = False
        self._pending_sync_tasks = False

        # 无边框拖拽与边缘缩放状态
        self._is_dragging = False
        self._drag_offset = None
        self._resize_edges = ""
        self._resize_start_global = None
        self._resize_start_geom = None

        # 防抖定时器
        self._save_ui_timer = QTimer(self)
        self._save_ui_timer.setSingleShot(True)
        self._save_ui_timer.timeout.connect(self._flush_ui_save)

        self._save_config_timer = QTimer(self)
        self._save_config_timer.setSingleShot(True)
        self._save_config_timer.timeout.connect(self._flush_scheduled_config_save)

        self._status_timer = QTimer(self)
        self._status_timer.setSingleShot(True)
        self._status_timer.timeout.connect(self._reset_status)

        # 无边框透明底窗口标志
        flags = FLAG_FRAMELESS_WIN | (FLAG_STAYS_ON_TOP if self.always_on_top else FLAG_FRAMELESS_WIN)
        self.setWindowFlags(flags)
        self.setAttribute(WA_TRANSLUCENT, True)

        self.setup_ui()
        self.apply_theme(self.transparency, save=False)

        # 初次渲染与 AHK 任务同步
        self.render_engine_list()
        self.refresh_preset_list(select_idx=self.active_index)
        if self.presets:
            self.on_preset_selected(self.active_index)
        self.save_all(sync_tasks=True)
        self._reset_status()

        init_w = clamp_dimension(self.ui_cfg.get("width"), MIN_PANEL_WIDTH, 3200, DEFAULT_PANEL_WIDTH)
        init_h = clamp_dimension(self.ui_cfg.get("height"), MIN_PANEL_HEIGHT, 2000, DEFAULT_PANEL_HEIGHT)
        self.resize(init_w, init_h)
        self.center_on_screen()

        self._ui_ready = True
        app = QApplication.instance()
        if app is not None:
            app.installEventFilter(self)

    # ------------------------------------------------------------------
    # UI 装配
    # ------------------------------------------------------------------
    def setup_ui(self) -> None:
        self.central_widget = QWidget(self)
        self.central_widget.setObjectName("centralRoot")
        self.central_widget.setMouseTracking(True)
        self.central_widget.setStyleSheet("QWidget#centralRoot { background: transparent; border: none; }")
        self.setCentralWidget(self.central_widget)
        self.setStyleSheet("QMainWindow { background: transparent; }")

        self.outer_layout = QVBoxLayout(self.central_widget)
        self.outer_layout.setContentsMargins(10, 10, 10, 10)

        self.card = QWidget(self.central_widget)
        self.card.setObjectName("mainCard")
        self.card.setAttribute(WA_STYLED_BG, True)
        self.card.setMouseTracking(True)

        self.shadow_effect = QGraphicsDropShadowEffect(self)
        self.shadow_effect.setBlurRadius(26)
        self.shadow_effect.setOffset(0, 6)
        self.shadow_effect.setColor(QColor(24, 24, 27, 48))
        self.card.setGraphicsEffect(self.shadow_effect)

        card_layout = QVBoxLayout(self.card)
        card_layout.setContentsMargins(14, 11, 14, 11)
        card_layout.setSpacing(10)

        card_layout.addWidget(self._build_header_bar())

        # 可折叠外观设置面板
        self.setting_panel = SettingPanel(
            initial_transparency=self.transparency,
            always_on_top=self.always_on_top,
            parent=self.card,
        )
        self.setting_panel.setVisible(False)
        self.setting_panel.transparency_changed.connect(self.on_transparency_changed)
        self.setting_panel.always_on_top_toggled.connect(self.on_always_on_top_toggled)
        self.setting_panel.reset_window_size_clicked.connect(self.on_reset_window_size)
        card_layout.addWidget(self.setting_panel)

        # 常用组合存档快捷切换栏
        self.combo_bar = ComboBar(transparency=self.transparency, parent=self.card)
        self.combo_bar.profile_selected.connect(self.on_select_profile)
        self.combo_bar.profile_save_clicked.connect(lambda: self.on_overwrite_profile(""))
        self.combo_bar.profile_new_clicked.connect(self.on_new_profile)
        self.combo_bar.profile_edit_clicked.connect(lambda: self.on_edit_profile(""))
        self.combo_bar.profile_delete_clicked.connect(lambda: self.on_delete_profile(""))
        self.combo_bar.profile_context_action.connect(self.on_profile_context_action)
        card_layout.addWidget(self.combo_bar)

        # 三栏主内容区
        self.splitter_main = QSplitter(ORIENT_HORIZONTAL, self.card)
        self.splitter_main.setHandleWidth(8)
        self.splitter_main.setChildrenCollapsible(False)
        self.splitter_main.addWidget(self._build_engines_panel())
        self.splitter_main.addWidget(self._build_presets_panel())
        self.splitter_main.addWidget(self._build_editor_panel())
        self.splitter_main.setStretchFactor(0, 38)
        self.splitter_main.setStretchFactor(1, 20)
        self.splitter_main.setStretchFactor(2, 42)
        self.splitter_main.setSizes([410, 220, 460])
        card_layout.addWidget(self.splitter_main, 1)

        # 底部状态栏
        card_layout.addLayout(self._build_status_bar())

        self.outer_layout.addWidget(self.card)

    def _build_header_bar(self) -> QWidget:
        self.header_bar = QWidget(self.card)
        self.header_bar.setMouseTracking(True)
        self.header_bar.setCursor(CURSOR_SIZEALL)
        header = QHBoxLayout(self.header_bar)
        header.setContentsMargins(2, 0, 0, 0)
        header.setSpacing(8)

        self.lbl_app_icon = QLabel(self.header_bar)
        self.lbl_app_icon.setFixedSize(20, 20)
        self.lbl_app_icon.setAlignment(ALIGN_CENTER)
        icon_file = find_icon_path("search.png") or find_icon_path("google.png") or find_icon_path("windows.png")
        if icon_file:
            pix = QPixmap(icon_file)
            if not pix.isNull():
                self.lbl_app_icon.setPixmap(pix.scaled(18, 18, ASPECT_KEEP, TRANSFORM_SMOOTH))
            else:
                self.lbl_app_icon.setText("◆")
        else:
            self.lbl_app_icon.setText("◆")
        header.addWidget(self.lbl_app_icon)

        self.lbl_app_title = QLabel(APP_TITLE, self.header_bar)
        self.lbl_app_title.setFont(make_ui_font(10.0, bold=True))
        header.addWidget(self.lbl_app_title)

        self.lbl_header_count = QLabel("0/0 启用", self.header_bar)
        self.lbl_header_count.setFont(make_ui_font(7.6, bold=True))
        header.addWidget(self.lbl_header_count)

        header.addStretch(1)

        # 与 window_list_server.py 一致的 "setting" 文本按钮
        self.btn_setting = QPushButton("setting", self.header_bar)
        self.btn_setting.setCursor(CURSOR_POINTER)
        self.btn_setting.setFont(make_ui_font(8.2, bold=True))
        self.btn_setting.setToolTip("Setting (透明度与窗口置顶)")
        self.btn_setting.clicked.connect(self.toggle_setting_panel)
        header.addWidget(self.btn_setting)

        self.btn_min = QPushButton("—", self.header_bar)
        self.btn_min.setFixedSize(30, 26)
        self.btn_min.setCursor(CURSOR_POINTER)
        self.btn_min.setFont(make_ui_font(9.0, bold=True))
        self.btn_min.setToolTip("最小化")
        self.btn_min.clicked.connect(self.showMinimized)
        header.addWidget(self.btn_min)

        self.btn_max = QPushButton("□", self.header_bar)
        self.btn_max.setFixedSize(30, 26)
        self.btn_max.setCursor(CURSOR_POINTER)
        self.btn_max.setFont(make_ui_font(9.2, bold=True))
        self.btn_max.setToolTip("最大化 / 还原")
        self.btn_max.clicked.connect(self.toggle_maximize_restore)
        header.addWidget(self.btn_max)

        self.btn_close = QPushButton("×", self.header_bar)
        self.btn_close.setFixedSize(32, 26)
        self.btn_close.setCursor(CURSOR_POINTER)
        self.btn_close.setFont(make_ui_font(12.5, bold=True))
        self.btn_close.setToolTip("保存并关闭")
        self.btn_close.clicked.connect(self.close)
        header.addWidget(self.btn_close)

        return self.header_bar

    def _build_engines_panel(self) -> QFrame:
        self.panel_engines = QFrame(self.card)
        self.panel_engines.setObjectName("panelEngines")
        self.panel_engines.setMinimumWidth(330)
        layout = QVBoxLayout(self.panel_engines)
        layout.setContentsMargins(12, 11, 12, 11)
        layout.setSpacing(8)

        title_row = QHBoxLayout()
        title_row.setContentsMargins(0, 0, 0, 0)
        self.lbl_engines_title = QLabel("常用搜索管理", self.panel_engines)
        self.lbl_engines_title.setFont(make_ui_font(9.2, bold=True))
        title_row.addWidget(self.lbl_engines_title)

        title_row.addStretch(1)

        self.lbl_engine_count = QLabel("0/0", self.panel_engines)
        self.lbl_engine_count.setFont(make_ui_font(7.5, bold=True))
        title_row.addWidget(self.lbl_engine_count)
        layout.addLayout(title_row)

        self.edt_engine_filter = QLineEdit(self.panel_engines)
        self.edt_engine_filter.setFont(make_ui_font(8.5, bold=False))
        self.edt_engine_filter.setPlaceholderText("filter 搜索名称或域名")
        self.edt_engine_filter.setClearButtonEnabled(True)
        self.edt_engine_filter.textChanged.connect(self.on_engine_filter_changed)
        layout.addWidget(self.edt_engine_filter)

        self.scroll_area = QScrollArea(self.panel_engines)
        self.scroll_area.setWidgetResizable(True)
        self.scroll_area.setHorizontalScrollBarPolicy(SCROLLBAR_ALWAYS_OFF)
        self.scroll_area.setVerticalScrollBarPolicy(SCROLLBAR_AS_NEEDED)
        self.scroll_widget = QWidget(self.scroll_area)
        self.scroll_layout = QVBoxLayout(self.scroll_widget)
        self.scroll_layout.setContentsMargins(0, 1, 3, 1)
        self.scroll_layout.setSpacing(5)
        self.scroll_area.setWidget(self.scroll_widget)
        layout.addWidget(self.scroll_area, 1)

        btn_row = QHBoxLayout()
        btn_row.setSpacing(6)
        self.btn_add_eng = QPushButton("＋ 添加搜索", self.panel_engines)
        self.btn_add_eng.setCursor(CURSOR_POINTER)
        self.btn_add_eng.setFont(make_ui_font(7.8, bold=True))
        self.btn_add_eng.clicked.connect(self.on_add_engine)

        self.btn_sel_all = QPushButton("全选", self.panel_engines)
        self.btn_sel_all.setCursor(CURSOR_POINTER)
        self.btn_sel_all.setFont(make_ui_font(7.8, bold=True))
        self.btn_sel_all.clicked.connect(self.select_all_engines)

        self.btn_desel_all = QPushButton("全部取消", self.panel_engines)
        self.btn_desel_all.setCursor(CURSOR_POINTER)
        self.btn_desel_all.setFont(make_ui_font(7.8, bold=True))
        self.btn_desel_all.clicked.connect(self.deselect_all_engines)

        self.btn_reset_eng = QPushButton("重置", self.panel_engines)
        self.btn_reset_eng.setCursor(CURSOR_POINTER)
        self.btn_reset_eng.setFont(make_ui_font(7.8, bold=True))
        self.btn_reset_eng.clicked.connect(self.reset_default_engines)

        btn_row.addWidget(self.btn_add_eng)
        btn_row.addWidget(self.btn_sel_all)
        btn_row.addWidget(self.btn_desel_all)
        btn_row.addWidget(self.btn_reset_eng)
        layout.addLayout(btn_row)

        return self.panel_engines

    def _build_presets_panel(self) -> QFrame:
        self.panel_presets = QFrame(self.card)
        self.panel_presets.setObjectName("panelPresets")
        self.panel_presets.setMinimumWidth(190)
        layout = QVBoxLayout(self.panel_presets)
        layout.setContentsMargins(12, 11, 12, 11)
        layout.setSpacing(8)

        title_row = QHBoxLayout()
        title_row.setContentsMargins(0, 0, 0, 0)
        self.lbl_presets_title = QLabel("前后缀模版库", self.panel_presets)
        self.lbl_presets_title.setFont(make_ui_font(9.2, bold=True))
        title_row.addWidget(self.lbl_presets_title)

        title_row.addStretch(1)

        self.lbl_preset_count = QLabel("0", self.panel_presets)
        self.lbl_preset_count.setFont(make_ui_font(7.5, bold=True))
        title_row.addWidget(self.lbl_preset_count)
        layout.addLayout(title_row)

        self.preset_list = QListWidget(self.panel_presets)
        self.preset_list.setFont(make_ui_font(8.4, bold=False))
        self.preset_list.setHorizontalScrollBarPolicy(SCROLLBAR_ALWAYS_OFF)
        self.preset_list.currentRowChanged.connect(self.on_preset_selected)
        layout.addWidget(self.preset_list, 1)

        btn_row = QHBoxLayout()
        btn_row.setSpacing(6)
        self.btn_new_preset = QPushButton("＋ 新建", self.panel_presets)
        self.btn_new_preset.setCursor(CURSOR_POINTER)
        self.btn_new_preset.setFont(make_ui_font(7.9, bold=True))
        self.btn_new_preset.clicked.connect(self.on_new_preset)

        self.btn_del_preset = QPushButton("删除", self.panel_presets)
        self.btn_del_preset.setCursor(CURSOR_POINTER)
        self.btn_del_preset.setFont(make_ui_font(7.9, bold=True))
        self.btn_del_preset.clicked.connect(self.on_delete_preset)

        btn_row.addWidget(self.btn_new_preset)
        btn_row.addWidget(self.btn_del_preset)
        layout.addLayout(btn_row)

        return self.panel_presets

    def _build_editor_panel(self) -> QFrame:
        self.panel_editor = QFrame(self.card)
        self.panel_editor.setObjectName("panelEditor")
        self.panel_editor.setMinimumWidth(340)
        layout = QVBoxLayout(self.panel_editor)
        layout.setContentsMargins(14, 11, 14, 11)
        layout.setSpacing(9)

        # 模版备注
        name_row = QHBoxLayout()
        name_row.setSpacing(8)
        self.lbl_field_name = QLabel("模版备注", self.panel_editor)
        self.lbl_field_name.setFont(make_ui_font(8.6, bold=True))
        self.edt_preset_name = QLineEdit(self.panel_editor)
        self.edt_preset_name.setFont(make_ui_font(9.0, bold=False))
        self.edt_preset_name.setPlaceholderText("例如: 真实评测与口碑")
        self.edt_preset_name.textChanged.connect(self.on_preset_name_changed)
        name_row.addWidget(self.lbl_field_name)
        name_row.addWidget(self.edt_preset_name, 1)
        layout.addLayout(name_row)

        # 拼接规则
        mode_row = QHBoxLayout()
        mode_row.setSpacing(10)
        self.lbl_field_mode = QLabel("拼接规则", self.panel_editor)
        self.lbl_field_mode.setFont(make_ui_font(8.6, bold=True))
        mode_row.addWidget(self.lbl_field_mode)

        self.radio_suffix = QRadioButton("[划词文本] 在前, [修饰词] 在后", self.panel_editor)
        self.radio_prefix = QRadioButton("[修饰词] 在前, [划词文本] 在后", self.panel_editor)
        self.radio_suffix.setFont(make_ui_font(8.0, bold=False))
        self.radio_prefix.setFont(make_ui_font(8.0, bold=False))
        self.radio_suffix.setCursor(CURSOR_POINTER)
        self.radio_prefix.setCursor(CURSOR_POINTER)
        self.radio_suffix.setChecked(True)

        self.btn_group_mode = QButtonGroup(self)
        self.btn_group_mode.addButton(self.radio_suffix)
        self.btn_group_mode.addButton(self.radio_prefix)
        self.radio_suffix.toggled.connect(self.on_preset_mode_changed)
        self.radio_prefix.toggled.connect(self.on_preset_mode_changed)

        mode_row.addWidget(self.radio_suffix)
        mode_row.addWidget(self.radio_prefix)
        mode_row.addStretch(1)
        layout.addLayout(mode_row)

        self.lbl_editor_hint = QLabel(
            "输入前后缀文本（无需占位符），右侧自动模拟拼接结果：",
            self.panel_editor,
        )
        self.lbl_editor_hint.setFont(make_ui_font(7.8, bold=False))
        layout.addWidget(self.lbl_editor_hint)

        self.splitter_editor = QSplitter(ORIENT_HORIZONTAL, self.panel_editor)
        self.splitter_editor.setHandleWidth(7)
        self.splitter_editor.setChildrenCollapsible(False)

        self.txt_editor = QTextEdit(self.splitter_editor)
        self.txt_editor.setFont(make_ui_font(9.2, bold=False))
        self.txt_editor.setPlaceholderText("例如输入：最新评测 2026")
        self.txt_editor.textChanged.connect(self.on_preset_content_changed)

        self.preview_browser = QTextBrowser(self.splitter_editor)
        self.preview_browser.setFont(make_ui_font(9.2, bold=False))

        self.splitter_editor.addWidget(self.txt_editor)
        self.splitter_editor.addWidget(self.preview_browser)
        self.splitter_editor.setStretchFactor(0, 1)
        self.splitter_editor.setStretchFactor(1, 1)
        layout.addWidget(self.splitter_editor, 1)

        self.btn_activate = QPushButton("设为激活状态并关闭", self.panel_editor)
        self.btn_activate.setCursor(CURSOR_POINTER)
        self.btn_activate.setFont(make_ui_font(9.5, bold=True))
        self.btn_activate.setFixedHeight(40)
        self.btn_activate.clicked.connect(self.on_activate_and_close)
        layout.addWidget(self.btn_activate)

        return self.panel_editor

    def _build_status_bar(self) -> QHBoxLayout:
        row = QHBoxLayout()
        row.setContentsMargins(2, 0, 2, 0)
        row.setSpacing(8)

        self.lbl_status = QLabel("", self.card)
        self.lbl_status.setFont(make_ui_font(7.6, bold=False))
        row.addWidget(self.lbl_status, 1)

        self.lbl_footer_hint = QLabel("双击标题栏最大化 · Ctrl+S 保存 · 实时同步 quick_all_tasks.txt", self.card)
        self.lbl_footer_hint.setFont(make_ui_font(7.4, bold=False))
        row.addWidget(self.lbl_footer_hint)
        return row

    # ------------------------------------------------------------------
    # 主题与无边框外壳切换
    # ------------------------------------------------------------------
    def toggle_setting_panel(self) -> None:
        self.is_setting_open = not self.is_setting_open
        self.setting_panel.setVisible(self.is_setting_open)
        self._update_setting_btn_style(build_palette(self.transparency))

    def _update_setting_btn_style(self, p: dict) -> None:
        variant = "rose" if self.is_setting_open else "neutral"
        self.btn_setting.setStyleSheet(
            build_button_qss(p, variant=variant, padding="4px 11px", radius=6)
        )

    def _sync_chrome_layout(self) -> None:
        is_max = self.isMaximized()
        p = build_palette(self.transparency)
        radius = 0 if is_max else 12
        margin = 0 if is_max else 10

        self.outer_layout.setContentsMargins(margin, margin, margin, margin)
        self.shadow_effect.setEnabled((not p["is_dark"]) and (not is_max))
        self.card.setStyleSheet(build_main_card_qss(p, object_name="mainCard", radius=radius))
        self.btn_max.setText("❐" if is_max else "□")

    def apply_theme(self, transparency: int, save: bool = False) -> None:
        t = clamp_transparency(transparency)
        self.transparency = t
        p = build_palette(t)

        self._sync_chrome_layout()

        # 标题栏
        self.lbl_app_icon.setStyleSheet(
            f"{FONT_STYLE_BASE} color: {p['rose']}; background: transparent; border: none;"
        )
        self.lbl_app_title.setStyleSheet(
            f"{FONT_STYLE_BASE} color: {p['text_primary']}; background: transparent; border: none;"
        )
        self.lbl_header_count.setStyleSheet(
            build_pill_label_qss(p, variant="count", padding="2px 8px", radius=5)
        )
        self._update_setting_btn_style(p)
        self.btn_min.setStyleSheet(build_button_qss(p, variant="ghost", padding="0px", radius=6))
        self.btn_max.setStyleSheet(build_button_qss(p, variant="ghost", padding="0px", radius=6))
        self.btn_close.setStyleSheet(build_button_qss(p, variant="ghost_rose", padding="0px", radius=6))

        # 子面板容器
        self.panel_engines.setStyleSheet(build_section_panel_qss(p, "panelEngines", radius=10))
        self.panel_presets.setStyleSheet(build_section_panel_qss(p, "panelPresets", radius=10))
        self.panel_editor.setStyleSheet(build_section_panel_qss(p, "panelEditor", radius=10))

        # 分割条
        split_qss = build_splitter_qss(p)
        self.splitter_main.setStyleSheet(split_qss)
        self.splitter_editor.setStyleSheet(split_qss)

        # 左栏：搜索管理
        self.lbl_engines_title.setStyleSheet(
            f"{FONT_STYLE_BASE} color: {p['text_primary']}; background: transparent; border: none;"
        )
        self.lbl_engine_count.setStyleSheet(
            build_pill_label_qss(p, variant="rose", padding="2px 7px", radius=5)
        )
        self.edt_engine_filter.setStyleSheet(build_line_edit_qss(p, padding="6px 10px"))
        self.scroll_area.setStyleSheet(build_scroll_area_qss(p))
        self.scroll_widget.setStyleSheet("background: transparent; border: none;")

        self.btn_add_eng.setStyleSheet(build_button_qss(p, variant="rose", padding="5px 9px", radius=6))
        neutral_sm = build_button_qss(p, variant="neutral", padding="5px 8px", radius=6)
        self.btn_sel_all.setStyleSheet(neutral_sm)
        self.btn_desel_all.setStyleSheet(neutral_sm)
        self.btn_reset_eng.setStyleSheet(neutral_sm)

        for row in self.engine_rows:
            row.update_style(t)

        # 中栏：前后缀模版库
        self.lbl_presets_title.setStyleSheet(
            f"{FONT_STYLE_BASE} color: {p['text_primary']}; background: transparent; border: none;"
        )
        self.lbl_preset_count.setStyleSheet(
            build_pill_label_qss(p, variant="neutral", padding="2px 7px", radius=5)
        )
        self.preset_list.setStyleSheet(build_list_widget_qss(p))
        self.btn_new_preset.setStyleSheet(build_button_qss(p, variant="neutral", padding="5px 10px", radius=6))
        self.btn_del_preset.setStyleSheet(build_button_qss(p, variant="rose", padding="5px 10px", radius=6))

        # 右栏：编辑与预览
        field_lbl_qss = f"{FONT_STYLE_BASE} color: {p['text_secondary']}; background: transparent; border: none;"
        self.lbl_field_name.setStyleSheet(field_lbl_qss)
        self.lbl_field_mode.setStyleSheet(field_lbl_qss)
        self.edt_preset_name.setStyleSheet(build_line_edit_qss(p, padding="6px 10px"))
        radio_qss = build_radio_qss(p)
        self.radio_suffix.setStyleSheet(radio_qss)
        self.radio_prefix.setStyleSheet(radio_qss)
        self.lbl_editor_hint.setStyleSheet(
            f"{FONT_STYLE_BASE} color: {p['hint_fg']}; background: transparent; border: none;"
        )
        text_qss = build_text_area_qss(p)
        self.txt_editor.setStyleSheet(text_qss)
        self.preview_browser.setStyleSheet(text_qss)
        self.btn_activate.setStyleSheet(build_button_qss(p, variant="rose_solid", padding="0px 18px", radius=8))

        # 底栏与子模块
        self.lbl_status.setStyleSheet(
            f"{FONT_STYLE_BASE} color: {p['text_muted']}; background: transparent; border: none;"
        )
        self.lbl_footer_hint.setStyleSheet(
            f"{FONT_STYLE_BASE} color: {p['text_dim']}; background: transparent; border: none;"
        )
        self.setting_panel.apply_theme(t)
        self.combo_bar.apply_theme(t)

        if save:
            self.schedule_ui_save()

    def apply_window_topmost_flag(self, enabled: bool) -> None:
        was_visible = self.isVisible()
        was_max = self.isMaximized()
        geom = self.geometry()
        flags = FLAG_FRAMELESS_WIN | (FLAG_STAYS_ON_TOP if enabled else FLAG_FRAMELESS_WIN)
        self.setWindowFlags(flags)
        self.setAttribute(WA_TRANSLUCENT, True)
        if was_visible:
            if was_max:
                self.showMaximized()
            else:
                self.show()
                self.setGeometry(geom)
            self.raise_()
            self.activateWindow()
        self._sync_chrome_layout()

    def toggle_maximize_restore(self) -> None:
        if self.isMaximized():
            self.showNormal()
        else:
            self.showMaximized()
        self._sync_chrome_layout()

    # ------------------------------------------------------------------
    # 无边框拖拽与全边缘缩放（参考 window_list_server.py）
    # ------------------------------------------------------------------
    def _detect_resize_edges(self, local_pos) -> str:
        if self.isMaximized():
            return ""
        x, y = local_pos.x(), local_pos.y()
        w, h = self.width(), self.height()
        m = RESIZE_MARGIN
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

    def _is_header_drag_target(self, widget: QWidget | None) -> bool:
        return widget in (
            self.header_bar,
            self.lbl_app_icon,
            self.lbl_app_title,
            self.lbl_header_count,
        )

    def eventFilter(self, obj, event):
        if not self.isVisible():
            return super().eventFilter(obj, event)

        ev_type = event.type()
        if ev_type not in (EV_MOUSE_MOVE, EV_MOUSE_PRESS, EV_MOUSE_RELEASE, _EV_DBLCLICK):
            return super().eventFilter(obj, event)

        if not (isinstance(obj, QWidget) and (obj is self or self.isAncestorOf(obj))):
            return super().eventFilter(obj, event)

        gpos = global_pos_from_event(event)
        lpos = self.mapFromGlobal(gpos)

        if ev_type == EV_MOUSE_MOVE:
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
            return False

        if ev_type == EV_MOUSE_PRESS and event.button() == MOUSE_LEFT:
            edges = self._detect_resize_edges(lpos)
            if edges:
                self._resize_edges = edges
                self._resize_start_global = gpos
                self._resize_start_geom = QRect(self.geometry())
                return True

            if (not self.isMaximized()) and self._is_header_drag_target(self.childAt(lpos)):
                self._is_dragging = True
                self._drag_offset = gpos - self.frameGeometry().topLeft()
                return True
            return False

        if ev_type == _EV_DBLCLICK and event.button() == MOUSE_LEFT:
            if self._is_header_drag_target(self.childAt(lpos)):
                self.toggle_maximize_restore()
                return True
            return False

        if ev_type == EV_MOUSE_RELEASE and event.button() == MOUSE_LEFT:
            if self._resize_edges:
                self._resize_edges = ""
                self._resize_start_global = None
                self._resize_start_geom = None
                return True
            if self._is_dragging:
                self._is_dragging = False
                self._drag_offset = None
                return True

        return super().eventFilter(obj, event)

    # ------------------------------------------------------------------
    # 快捷键与生命周期
    # ------------------------------------------------------------------
    def keyPressEvent(self, event) -> None:
        key = event.key()
        if (event.modifiers() & MOD_CTRL) and key == KEY_S:
            self._save_config_timer.stop()
            self._pending_sync_tasks = False
            self.save_all(sync_tasks=True, status_msg="已手动保存配置并同步任务清单")
            return
        if key == KEY_ESC and self.is_setting_open:
            self.toggle_setting_panel()
            return
        super().keyPressEvent(event)

    def changeEvent(self, event) -> None:
        if event.type() == _EV_WIN_STATE:
            self._sync_chrome_layout()
        super().changeEvent(event)

    def resizeEvent(self, event) -> None:
        super().resizeEvent(event)
        if self._ui_ready and (not self.isMaximized()):
            self.ui_cfg["width"] = clamp_dimension(self.width(), MIN_PANEL_WIDTH, 3200, DEFAULT_PANEL_WIDTH)
            self.ui_cfg["height"] = clamp_dimension(self.height(), MIN_PANEL_HEIGHT, 2000, DEFAULT_PANEL_HEIGHT)
            self.schedule_ui_save()

    def closeEvent(self, event) -> None:
        self._save_ui_timer.stop()
        self._save_config_timer.stop()
        self._status_timer.stop()
        self._pending_sync_tasks = False

        if not self.isMaximized():
            self.ui_cfg["width"] = clamp_dimension(self.width(), MIN_PANEL_WIDTH, 3200, DEFAULT_PANEL_WIDTH)
            self.ui_cfg["height"] = clamp_dimension(self.height(), MIN_PANEL_HEIGHT, 2000, DEFAULT_PANEL_HEIGHT)
        self.save_all(sync_tasks=True)

        app = QApplication.instance()
        if app is not None:
            app.removeEventFilter(self)
        super().closeEvent(event)