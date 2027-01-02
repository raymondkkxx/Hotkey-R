# -*- coding: utf-8 -*-
"""主悬浮面板控件树构建与页面装配模块。"""

from .config import (
    DEFAULT_EXTENSIONS,
    DEFAULT_IGNORE_DIRS,
    DEFAULT_PANEL_HEIGHT,
    DEFAULT_PANEL_WIDTH,
    make_ui_font,
)
from .qt_compat import (
    ALIGN_CENTER,
    CONTEXT_CUSTOM,
    CURSOR_POINTER,
    CURSOR_SIZEALL,
    LINE_WRAP_NONE,
    ORIENT_HORIZONTAL,
    QCheckBox,
    QColor,
    QFrame,
    QGraphicsDropShadowEffect,
    QGridLayout,
    QHBoxLayout,
    QLabel,
    QLineEdit,
    QListWidget,
    QPlainTextEdit,
    QPushButton,
    QSlider,
    QStackedWidget,
    QVBoxLayout,
    QWidget,
    SCROLLBAR_OFF,
    SCROLL_PER_PIXEL,
    SELECT_EXTENDED,
)


def _build_header_bar(win) -> QWidget:
    header_bar = QWidget(win.card)
    header_bar.setMouseTracking(True)
    header_bar.setCursor(CURSOR_SIZEALL)
    header = QHBoxLayout(header_bar)
    header.setContentsMargins(2, 0, 2, 0)
    header.setSpacing(6)

    win.tab_config_btn = QPushButton("pack-script-generator", header_bar)
    win.tab_config_btn.setCursor(CURSOR_POINTER)
    win.tab_config_btn.setFont(make_ui_font(8, bold=True))
    win.tab_config_btn.clicked.connect(lambda: win.switch_tab(0))

    win.tab_preview_btn = QPushButton("previw", header_bar)
    win.tab_preview_btn.setCursor(CURSOR_POINTER)
    win.tab_preview_btn.setFont(make_ui_font(8, bold=True))
    win.tab_preview_btn.clicked.connect(lambda: win.switch_tab(1))

    win.setting_btn = QPushButton("setting", header_bar)
    win.setting_btn.setCursor(CURSOR_POINTER)
    win.setting_btn.setToolTip("Setting (透明度与明暗底色调节)")
    win.setting_btn.setFont(make_ui_font(8, bold=True))
    win.setting_btn.clicked.connect(win.toggle_setting_panel)

    win.min_btn = QPushButton("—", header_bar)
    win.min_btn.setFixedSize(26, 24)
    win.min_btn.setCursor(CURSOR_POINTER)
    win.min_btn.setToolTip("最小化")
    win.min_btn.setFont(make_ui_font(8.5, bold=True))
    win.min_btn.clicked.connect(win.showMinimized)

    win.win_close_btn = QPushButton("×", header_bar)
    win.win_close_btn.setFixedSize(26, 24)
    win.win_close_btn.setCursor(CURSOR_POINTER)
    win.win_close_btn.setToolTip("关闭窗口")
    win.win_close_btn.setFont(make_ui_font(12, bold=True))
    win.win_close_btn.clicked.connect(win.close)

    header.addWidget(win.tab_config_btn)
    header.addWidget(win.tab_preview_btn)
    header.addStretch(1)
    header.addWidget(win.setting_btn)
    header.addWidget(win.min_btn)
    header.addWidget(win.win_close_btn)
    return header_bar


def _build_setting_panel(win) -> QFrame:
    panel = QFrame(win.card)
    panel.setObjectName("settingPanel")
    panel.setVisible(False)
    cp_layout = QVBoxLayout(panel)
    cp_layout.setContentsMargins(10, 8, 10, 8)
    cp_layout.setSpacing(6)

    cp_top = QHBoxLayout()
    cp_top.setContentsMargins(0, 0, 0, 0)
    cp_top.setSpacing(6)

    win.cp_title_lbl = QLabel("Setting · 面板透明度", panel)
    win.cp_title_lbl.setFont(make_ui_font(8.5, bold=True))

    win.opacity_val_lbl = QLabel("", panel)
    win.opacity_val_lbl.setFont(make_ui_font(8, bold=True))

    cp_top.addWidget(win.cp_title_lbl)
    cp_top.addStretch(1)
    cp_top.addWidget(win.opacity_val_lbl)
    cp_layout.addLayout(cp_top)

    win.opacity_slider = QSlider(ORIENT_HORIZONTAL, panel)
    win.opacity_slider.setRange(0, 95)
    win.opacity_slider.setSingleStep(1)
    win.opacity_slider.setPageStep(5)
    win.opacity_slider.setValue(win.transparency)
    win.opacity_slider.setCursor(CURSOR_POINTER)
    win.opacity_slider.valueChanged.connect(lambda v: win.apply_transparency_theme(v, save=True))
    cp_layout.addWidget(win.opacity_slider)

    preset_row = QHBoxLayout()
    preset_row.setContentsMargins(0, 0, 0, 0)
    preset_row.setSpacing(5)

    presets = [
        ("0% 白底", 0),
        ("12%", 12),
        ("30%", 30),
        ("60%", 60),
        ("85%", 85),
    ]
    win.preset_buttons = []
    for label_txt, preset_val in presets:
        btn = QPushButton(label_txt, panel)
        btn.setCursor(CURSOR_POINTER)
        btn.setFont(make_ui_font(7.5, bold=True))
        btn.clicked.connect(lambda checked=False, v=preset_val: win.set_transparency_from_preset(v))
        preset_row.addWidget(btn)
        win.preset_buttons.append((btn, preset_val))

    cp_layout.addLayout(preset_row)
    return panel


def _build_config_page(win) -> QWidget:
    page_config = QWidget(win.stack)
    cfg_layout = QVBoxLayout(page_config)
    cfg_layout.setContentsMargins(0, 0, 0, 0)
    cfg_layout.setSpacing(8)

    # 区块 1: 基本命名配置
    win.sec_naming = QFrame(page_config)
    win.sec_naming.setObjectName("subSection")
    naming_grid = QGridLayout(win.sec_naming)
    naming_grid.setContentsMargins(10, 8, 10, 8)
    naming_grid.setHorizontalSpacing(10)
    naming_grid.setVerticalSpacing(6)
    naming_grid.setColumnStretch(1, 1)
    naming_grid.setColumnStretch(3, 1)

    win.lbl_script_name = QLabel("脚本名", win.sec_naming)
    win.lbl_script_name.setFont(make_ui_font(8, bold=True))
    win.input_script_name = QLineEdit("custom-pack.py", win.sec_naming)
    win.input_script_name.setFont(make_ui_font(8.8, bold=False))

    win.lbl_md_name = QLabel("输出名", win.sec_naming)
    win.lbl_md_name.setFont(make_ui_font(8, bold=True))
    win.input_md_name = QLineEdit("all-packed.md", win.sec_naming)
    win.input_md_name.setFont(make_ui_font(8.8, bold=False))

    win.lbl_title = QLabel("归档标题", win.sec_naming)
    win.lbl_title.setFont(make_ui_font(8, bold=True))
    win.input_project_title = QLineEdit("Project Modular Codebase", win.sec_naming)
    win.input_project_title.setFont(make_ui_font(8.8, bold=False))

    naming_grid.addWidget(win.lbl_script_name, 0, 0)
    naming_grid.addWidget(win.input_script_name, 0, 1)
    naming_grid.addWidget(win.lbl_md_name, 0, 2)
    naming_grid.addWidget(win.input_md_name, 0, 3)
    naming_grid.addWidget(win.lbl_title, 1, 0)
    naming_grid.addWidget(win.input_project_title, 1, 1, 1, 3)
    cfg_layout.addWidget(win.sec_naming)

    # 区块 2: 统一文件与文件夹列表区
    win.sec_targets = QFrame(page_config)
    win.sec_targets.setObjectName("subSection")
    tgt_layout = QVBoxLayout(win.sec_targets)
    tgt_layout.setContentsMargins(10, 8, 10, 8)
    tgt_layout.setSpacing(6)

    toolbar = QHBoxLayout()
    toolbar.setContentsMargins(0, 0, 0, 0)
    toolbar.setSpacing(6)

    win.add_unified_btn = QPushButton("+ 添加文件 / 文件夹", win.sec_targets)
    win.add_unified_btn.setCursor(CURSOR_POINTER)
    win.add_unified_btn.setFont(make_ui_font(8.5, bold=True))
    win.add_unified_btn.setToolTip("打开统一选择器，一步同时勾选文件夹和文件")
    win.add_unified_btn.clicked.connect(win.open_unified_picker)

    win.paste_btn = QPushButton("粘贴路径", win.sec_targets)
    win.paste_btn.setCursor(CURSOR_POINTER)
    win.paste_btn.setFont(make_ui_font(8, bold=True))
    win.paste_btn.setToolTip("批量粘贴多行路径，或直接在列表按 Ctrl+V")
    win.paste_btn.clicked.connect(win.open_paste_dialog)

    win.clear_btn = QPushButton("清空", win.sec_targets)
    win.clear_btn.setCursor(CURSOR_POINTER)
    win.clear_btn.setFont(make_ui_font(8, bold=True))
    win.clear_btn.clicked.connect(win.on_clear_clicked)

    win.count_lbl = QLabel("0 项", win.sec_targets)
    win.count_lbl.setFont(make_ui_font(8, bold=True))

    toolbar.addWidget(win.add_unified_btn)
    toolbar.addWidget(win.paste_btn)
    toolbar.addWidget(win.clear_btn)
    toolbar.addStretch(1)
    toolbar.addWidget(win.count_lbl)
    tgt_layout.addLayout(toolbar)

    win.list_stack = QStackedWidget(win.sec_targets)
    win.empty_drop_lbl = QLabel(
        "点击上方「+ 添加文件 / 文件夹」一步同时勾选文件与文件夹\n"
        "也支持直接从资源管理器拖拽混合文件/文件夹到此区域或 Ctrl+V 粘贴",
        win.list_stack,
    )
    win.empty_drop_lbl.setAlignment(ALIGN_CENTER)
    win.empty_drop_lbl.setFont(make_ui_font(8.5, bold=False))

    win.list_widget = QListWidget(win.list_stack)
    win.list_widget.setVerticalScrollMode(SCROLL_PER_PIXEL)
    win.list_widget.setHorizontalScrollBarPolicy(SCROLLBAR_OFF)
    win.list_widget.setSelectionMode(SELECT_EXTENDED)
    win.list_widget.setSpacing(2)
    win.list_widget.setContextMenuPolicy(CONTEXT_CUSTOM)
    win.list_widget.currentRowChanged.connect(win.on_row_selected)
    win.list_widget.customContextMenuRequested.connect(win.on_list_context_menu)

    win.list_stack.addWidget(win.empty_drop_lbl)
    win.list_stack.addWidget(win.list_widget)
    tgt_layout.addWidget(win.list_stack, 1)
    cfg_layout.addWidget(win.sec_targets, 1)

    # 区块 3: 文件扫描过滤规则与忽略目录配置
    win.sec_filter = QFrame(page_config)
    win.sec_filter.setObjectName("subSection")
    flt_layout = QVBoxLayout(win.sec_filter)
    flt_layout.setContentsMargins(10, 8, 10, 8)
    flt_layout.setSpacing(5)

    win.chk_all_text = QCheckBox("自动打包文件夹内所有可读文本文件", win.sec_filter)
    win.chk_all_text.setChecked(True)
    win.chk_all_text.setCursor(CURSOR_POINTER)
    win.chk_all_text.setFont(make_ui_font(8.2, bold=False))
    win.chk_all_text.toggled.connect(win._toggle_ext_input)

    win.input_exts = QLineEdit(DEFAULT_EXTENSIONS, win.sec_filter)
    win.input_exts.setFont(make_ui_font(8.2, bold=False))
    win.input_exts.setEnabled(False)

    win.chk_image_index = QCheckBox("在目录中生成图片资源索引（仅索引，不嵌入图片）", win.sec_filter)
    win.chk_image_index.setChecked(True)
    win.chk_image_index.setCursor(CURSOR_POINTER)
    win.chk_image_index.setFont(make_ui_font(8.2, bold=False))

    ignore_row = QHBoxLayout()
    ignore_row.setContentsMargins(0, 0, 0, 0)
    ignore_row.setSpacing(6)

    win.chk_ignore_dirs = QCheckBox("忽略指定文件夹（同时排除其下的代码与图片）", win.sec_filter)
    win.chk_ignore_dirs.setChecked(True)
    win.chk_ignore_dirs.setCursor(CURSOR_POINTER)
    win.chk_ignore_dirs.setFont(make_ui_font(8.2, bold=False))
    win.chk_ignore_dirs.toggled.connect(win._toggle_ignore_input)

    win.pick_ignore_btn = QPushButton("+ 选择忽略目录", win.sec_filter)
    win.pick_ignore_btn.setCursor(CURSOR_POINTER)
    win.pick_ignore_btn.setFont(make_ui_font(7.8, bold=True))
    win.pick_ignore_btn.setToolTip("打开目录树，从已添加的待打包目录或磁盘中勾选要忽略的文件夹")
    win.pick_ignore_btn.clicked.connect(win.open_ignore_picker)

    win.reset_ignore_btn = QPushButton("恢复默认", win.sec_filter)
    win.reset_ignore_btn.setCursor(CURSOR_POINTER)
    win.reset_ignore_btn.setFont(make_ui_font(7.8, bold=True))
    win.reset_ignore_btn.setToolTip("恢复默认的常见缓存/版本控制忽略目录列表")
    win.reset_ignore_btn.clicked.connect(win.reset_ignore_dirs)

    ignore_row.addWidget(win.chk_ignore_dirs)
    ignore_row.addStretch(1)
    ignore_row.addWidget(win.pick_ignore_btn)
    ignore_row.addWidget(win.reset_ignore_btn)

    win.input_ignore_dirs = QLineEdit(DEFAULT_IGNORE_DIRS, win.sec_filter)
    win.input_ignore_dirs.setFont(make_ui_font(8.2, bold=False))
    win.input_ignore_dirs.setPlaceholderText("输入文件夹名、相对路径或绝对路径（中英文逗号/分号分隔），如: node_modules, dist, logs/tmp")
    win.input_ignore_dirs.setToolTip(
        "支持三种规则（中英文逗号、分号分隔）：\n"
        "1. 文件夹名（如 node_modules、build）：忽略所有层级同名目录\n"
        "2. 相对路径（如 assets/cache）：忽略指定子路径\n"
        "3. 绝对路径（可点击右侧「+ 选择忽略目录」选取）：仅忽略该特定目录"
    )

    flt_layout.addWidget(win.chk_all_text)
    flt_layout.addWidget(win.input_exts)
    flt_layout.addSpacing(2)
    flt_layout.addWidget(win.chk_image_index)
    flt_layout.addSpacing(2)
    flt_layout.addLayout(ignore_row)
    flt_layout.addWidget(win.input_ignore_dirs)
    cfg_layout.addWidget(win.sec_filter)
    return page_config


def _build_preview_page(win) -> QWidget:
    page_preview = QWidget(win.stack)
    prv_layout = QVBoxLayout(page_preview)
    prv_layout.setContentsMargins(0, 0, 0, 0)
    prv_layout.setSpacing(6)

    win.sec_preview = QFrame(page_preview)
    win.sec_preview.setObjectName("subSection")
    prv_inner = QVBoxLayout(win.sec_preview)
    prv_inner.setContentsMargins(10, 8, 10, 8)
    prv_inner.setSpacing(6)

    prv_bar = QHBoxLayout()
    prv_bar.setContentsMargins(0, 0, 0, 0)
    win.prv_info_lbl = QLabel("实时生成的独立打包脚本源码", win.sec_preview)
    win.prv_info_lbl.setFont(make_ui_font(8, bold=True))

    win.copy_code_btn = QPushButton("复制脚本源码", win.sec_preview)
    win.copy_code_btn.setCursor(CURSOR_POINTER)
    win.copy_code_btn.setFont(make_ui_font(8, bold=True))
    win.copy_code_btn.clicked.connect(win.copy_preview_source)

    prv_bar.addWidget(win.prv_info_lbl)
    prv_bar.addStretch(1)
    prv_bar.addWidget(win.copy_code_btn)
    prv_inner.addLayout(prv_bar)

    win.txt_preview = QPlainTextEdit(win.sec_preview)
    win.txt_preview.setReadOnly(True)
    win.txt_preview.setFont(make_ui_font(8.5, bold=False))
    win.txt_preview.setLineWrapMode(LINE_WRAP_NONE)
    prv_inner.addWidget(win.txt_preview, 1)

    prv_layout.addWidget(win.sec_preview, 1)
    return page_preview


def _build_footer_bar(win) -> QHBoxLayout:
    footer = QHBoxLayout()
    footer.setContentsMargins(2, 0, 2, 0)
    footer.setSpacing(6)

    win.status_lbl = QLabel("", win.card)
    win.status_lbl.setFont(make_ui_font(8, bold=False))

    win.test_run_btn = QPushButton("▶ test", win.card)
    win.test_run_btn.setCursor(CURSOR_POINTER)
    win.test_run_btn.setFont(make_ui_font(8.5, bold=True))
    win.test_run_btn.clicked.connect(win.run_generated_script)

    win.generate_btn = QPushButton("🚀 generate", win.card)
    win.generate_btn.setCursor(CURSOR_POINTER)
    win.generate_btn.setFont(make_ui_font(8.5, bold=True))
    win.generate_btn.clicked.connect(lambda: win.generate_script(silent=False))

    footer.addWidget(win.status_lbl, 1)
    footer.addWidget(win.test_run_btn)
    footer.addWidget(win.generate_btn)
    return footer


def build_main_ui(win):
    """构建主窗口全部子控件并挂接到 win 实例属性上。"""
    outer = QVBoxLayout(win)
    outer.setContentsMargins(10, 10, 10, 10)

    win.card = QWidget(win)
    win.card.setObjectName("mainCard")
    win.card.setMouseTracking(True)

    win.shadow_effect = QGraphicsDropShadowEffect(win)
    win.shadow_effect.setBlurRadius(26)
    win.shadow_effect.setOffset(0, 6)
    win.shadow_effect.setColor(QColor(24, 24, 27, 48))
    win.card.setGraphicsEffect(win.shadow_effect)

    card_layout = QVBoxLayout(win.card)
    card_layout.setContentsMargins(14, 12, 14, 12)
    card_layout.setSpacing(8)

    win.header_bar = _build_header_bar(win)
    card_layout.addWidget(win.header_bar)

    win.setting_panel = _build_setting_panel(win)
    card_layout.addWidget(win.setting_panel)

    win.stack = QStackedWidget(win.card)
    win.stack.addWidget(_build_config_page(win))
    win.stack.addWidget(_build_preview_page(win))
    card_layout.addWidget(win.stack, 1)

    card_layout.addLayout(_build_footer_bar(win))
    outer.addWidget(win.card)

    win.setMinimumSize(620, 620)
    win.resize(DEFAULT_PANEL_WIDTH, DEFAULT_PANEL_HEIGHT)
    win._update_tab_buttons()