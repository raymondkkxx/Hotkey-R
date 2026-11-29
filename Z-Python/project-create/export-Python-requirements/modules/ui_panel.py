# -*- coding: utf-8 -*-
"""
Main Interactive Qt Panel for Python Requirements Exporter.
UI design & interaction aligned with Hotkey-R (window_list_server.py):
- Frameless rounded card with 0% crisp white solid / 1%~95% crystal-clear dark glass theme
- All-edge borderless resize + header/empty-area drag-to-move + drag-and-drop folder support
- Collapsible Setting Panel (opacity slider, presets, pip mirror selector, always-on-top toggle)
- Interactive package list with live filter, status badges, inline edit, batch toggle, & log tab
"""

import json
import os
import platform
import subprocess
import threading
import urllib.request
from pathlib import Path
from typing import List, Optional

from .config import (
    DEFAULT_MIRROR_KEY,
    DEFAULT_TRANSPARENCY,
    NOTIFICATION_PORT,
    PALETTE_BLACK,
    PALETTE_BLACK_SUB,
    PALETTE_ORANGE,
    PALETTE_ORANGE_LIGHT,
    PALETTE_ROSE,
    PALETTE_ROSE_DEEP,
    PALETTE_ROSE_LIGHT,
    PIP_MIRRORS,
    AppConfig,
    clamp_transparency,
    get_desktop_path,
    load_app_config,
    normalize_mirror_key,
    save_app_config,
)
from .env_detector import detect_python_env, extract_env_packages
from .exporter import generate_bat_installer, write_requirements_file
from .models import EnvDetectResult, PackageEntry, ScanSummary
from .source_scanner import scan_project_dependencies
from .ui_widgets import (
    ALIGN_CENTER,
    CONTEXT_CUSTOM,
    CURSOR_BDIAG,
    CURSOR_FDIAG,
    CURSOR_HOR,
    CURSOR_POINTER,
    CURSOR_SIZEALL,
    CURSOR_VER,
    FLAG_PANEL_BASE,
    FLAG_TOPMOST,
    FONT_STYLE_BASE,
    KEY_ESC,
    MOUSE_LEFT,
    ORIENT_HORIZONTAL,
    SCROLL_OFF,
    SCROLL_PER_PIXEL,
    USER_ROLE,
    WA_TRANSLUCENT,
    PackageRowWidget,
    QApplication,
    QCheckBox,
    QComboBox,
    QCursor,
    QColor,
    QDesktopServices,
    QFileDialog,
    QFrame,
    QGraphicsDropShadowEffect,
    QHBoxLayout,
    QInputDialog,
    QLabel,
    QLineEdit,
    QListWidget,
    QListWidgetItem,
    QMenu,
    QPlainTextEdit,
    QProgressBar,
    QPushButton,
    QRect,
    QSize,
    QSlider,
    QStackedWidget,
    QTimer,
    QUrl,
    QVBoxLayout,
    QGridLayout,
    QWidget,
    Qt,
    QtCore,
    Signal,
    make_ui_font,
)
from .verifier import verify_packages_parallel


def send_companion_toast(text: str, duration: int = 2200, tip_type: str = "success") -> bool:
    """Send non-blocking toast to Hotkey-R notification_server (127.0.0.1:15057)."""
    payload = json.dumps(
        {"text": text, "duration": duration, "type": tip_type},
        ensure_ascii=False,
    ).encode("utf-8")
    req = urllib.request.Request(
        f"http://127.0.0.1:{NOTIFICATION_PORT}/toast",
        data=payload,
        headers={"Content-Type": "application/json; charset=utf-8"},
        method="POST",
    )
    try:
        with urllib.request.urlopen(req, timeout=0.35) as resp:
            return resp.status == 200
    except Exception:
        return False


class WorkerBridge(QtCore.QObject):
    log_signal = Signal(str)
    progress_signal = Signal(int, int)
    scan_ready_signal = Signal(object)
    finished_signal = Signal(bool, bool, str)  # (ok, auto_wrote, message)


class RequirementsExporterPanel(QWidget):
    RESIZE_MARGIN = 12

    def __init__(self, initial_source: str = ""):
        super().__init__()
        self.cfg: AppConfig = load_app_config()
        self.is_topmost: bool = True
        self._apply_window_flags(initial=True)
        self.setAttribute(WA_TRANSLUCENT)
        self.setAcceptDrops(True)
        self.setMouseTracking(True)

        # Runtime state
        self.entries: List[PackageEntry] = []
        self.current_py_ver_hint: str = ""
        self.current_cuda_tag: str = ""
        self.last_source_dir: str = ""
        self.is_setting_open: bool = False
        self.active_view: str = "list"  # "list" | "log"
        self.is_running: bool = False
        self._cancel_event: Optional[threading.Event] = None
        self._worker_thread: Optional[threading.Thread] = None

        # Drag & Edge-Resize state
        self._is_dragging = False
        self._drag_offset = None
        self._resize_edges = ""
        self._resize_start_global = None
        self._resize_start_geom = None

        # Debounced config save timer
        self.save_config_timer = QTimer(self)
        self.save_config_timer.setSingleShot(True)
        self.save_config_timer.timeout.connect(self._persist_config)

        # Signal bridge
        self.bridge = WorkerBridge()
        self.bridge.log_signal.connect(self._append_log)
        self.bridge.progress_signal.connect(self._on_progress_update)
        self.bridge.scan_ready_signal.connect(self._on_scan_ready)
        self.bridge.finished_signal.connect(self._on_worker_finished)

        self._build_ui()
        self._load_config_into_ui(initial_source)
        self._apply_transparency_theme(self.cfg.transparency, save=False)
        self._inspect_source_badge()

        QApplication.instance().installEventFilter(self)

    def _apply_window_flags(self, initial: bool = False):
        flags = FLAG_PANEL_BASE | FLAG_TOPMOST if self.is_topmost else FLAG_PANEL_BASE
        self.setWindowFlags(flags)
        if not initial:
            self.show()

    # --------------------------------------------------------------------------
    # UI Construction (Modeled on window_list_server.py)
    # --------------------------------------------------------------------------
    def _build_ui(self):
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
        card_layout.setContentsMargins(14, 11, 14, 12)
        card_layout.setSpacing(8)

        # === 1. Draggable Header Bar ===
        self.header_bar = QWidget(self.card)
        self.header_bar.setMouseTracking(True)
        self.header_bar.setCursor(CURSOR_SIZEALL)
        header = QHBoxLayout(self.header_bar)
        header.setContentsMargins(2, 0, 2, 0)
        header.setSpacing(6)

        self.title_badge = QLabel("PY REQS", self.header_bar)
        self.title_badge.setFont(make_ui_font(8.4, bold=True))

        self.count_lbl = QLabel("0 pkg", self.header_bar)
        self.count_lbl.setFont(make_ui_font(8.2, bold=True))

        self.mode_badge = QLabel("READY", self.header_bar)
        self.mode_badge.setFont(make_ui_font(7.6, bold=True))

        self.cuda_badge = QLabel("", self.header_bar)
        self.cuda_badge.setFont(make_ui_font(7.6, bold=True))
        self.cuda_badge.setVisible(False)

        self.setting_btn = QPushButton("setting", self.header_bar)
        self.setting_btn.setCursor(CURSOR_POINTER)
        self.setting_btn.setFont(make_ui_font(8.0, bold=True))
        self.setting_btn.setToolTip("设置（透明度 / 下载镜像 / 置顶）")
        self.setting_btn.clicked.connect(self.toggle_setting_panel)

        self.min_btn = QPushButton("−", self.header_bar)
        self.min_btn.setFixedSize(24, 24)
        self.min_btn.setCursor(CURSOR_POINTER)
        self.min_btn.setFont(make_ui_font(11.0, bold=True))
        self.min_btn.setToolTip("最小化")
        self.min_btn.clicked.connect(self.showMinimized)

        self.close_btn = QPushButton("×", self.header_bar)
        self.close_btn.setFixedSize(24, 24)
        self.close_btn.setCursor(CURSOR_POINTER)
        self.close_btn.setFont(make_ui_font(12.0, bold=True))
        self.close_btn.setToolTip("关闭 (Esc)")
        self.close_btn.clicked.connect(self._close_app)

        header.addWidget(self.title_badge)
        header.addWidget(self.count_lbl)
        header.addWidget(self.mode_badge)
        header.addWidget(self.cuda_badge)
        header.addStretch(1)
        header.addWidget(self.setting_btn)
        header.addWidget(self.min_btn)
        header.addWidget(self.close_btn)
        card_layout.addWidget(self.header_bar)

        # === 2. Collapsible Setting Panel (Exact window_list_server.py Pattern) ===
        self.setting_panel = QFrame(self.card)
        self.setting_panel.setObjectName("settingPanel")
        self.setting_panel.setVisible(False)
        cp_layout = QVBoxLayout(self.setting_panel)
        cp_layout.setContentsMargins(10, 8, 10, 8)
        cp_layout.setSpacing(6)

        cp_top = QHBoxLayout()
        cp_top.setContentsMargins(0, 0, 0, 0)
        cp_top.setSpacing(6)

        self.cp_title_lbl = QLabel("Setting · 透明度与镜像", self.setting_panel)
        self.cp_title_lbl.setFont(make_ui_font(8.4, bold=True))

        self.opacity_val_lbl = QLabel("", self.setting_panel)
        self.opacity_val_lbl.setFont(make_ui_font(7.9, bold=True))

        cp_top.addWidget(self.cp_title_lbl)
        cp_top.addStretch(1)
        cp_top.addWidget(self.opacity_val_lbl)
        cp_layout.addLayout(cp_top)

        self.opacity_slider = QSlider(ORIENT_HORIZONTAL, self.setting_panel)
        self.opacity_slider.setRange(0, 95)
        self.opacity_slider.setSingleStep(1)
        self.opacity_slider.setPageStep(5)
        self.opacity_slider.setCursor(CURSOR_POINTER)
        self.opacity_slider.valueChanged.connect(self._on_opacity_slider_changed)
        cp_layout.addWidget(self.opacity_slider)

        preset_row = QHBoxLayout()
        preset_row.setContentsMargins(0, 0, 0, 0)
        preset_row.setSpacing(5)
        presets = [
            ("0% 白底", 0),
            ("20%", 20),
            ("40%", 40),
            ("70%", 70),
            ("95% (最低5%)", 95),
        ]
        self.preset_buttons = []
        for label_txt, preset_val in presets:
            btn = QPushButton(label_txt, self.setting_panel)
            btn.setCursor(CURSOR_POINTER)
            btn.setFont(make_ui_font(7.5, bold=True))
            btn.clicked.connect(lambda checked=False, v=preset_val: self._set_transparency_from_preset(v))
            preset_row.addWidget(btn)
            self.preset_buttons.append((btn, preset_val))
        cp_layout.addLayout(preset_row)

        extra_cfg_row = QHBoxLayout()
        extra_cfg_row.setContentsMargins(0, 2, 0, 0)
        extra_cfg_row.setSpacing(8)

        self.mirror_lbl = QLabel("安装源:", self.setting_panel)
        self.mirror_lbl.setFont(make_ui_font(7.9, bold=True))

        self.mirror_combo = QComboBox(self.setting_panel)
        self.mirror_combo.setFont(make_ui_font(7.9, bold=False))
        self.mirror_combo.setCursor(CURSOR_POINTER)
        for m_key, (m_label, _, _) in PIP_MIRRORS.items():
            self.mirror_combo.addItem(m_label, m_key)
        self.mirror_combo.currentIndexChanged.connect(self._on_mirror_changed)

        self.chk_topmost = QCheckBox("窗口置顶", self.setting_panel)
        self.chk_topmost.setFont(make_ui_font(7.9, bold=False))
        self.chk_topmost.setCursor(CURSOR_POINTER)
        self.chk_topmost.setChecked(self.is_topmost)
        self.chk_topmost.stateChanged.connect(self._on_topmost_toggled)

        extra_cfg_row.addWidget(self.mirror_lbl)
        extra_cfg_row.addWidget(self.mirror_combo, 1)
        extra_cfg_row.addWidget(self.chk_topmost)
        cp_layout.addLayout(extra_cfg_row)

        card_layout.addWidget(self.setting_panel)

        # === 3. Paths & Options Section ===
        self.paths_box = QFrame(self.card)
        self.paths_box.setObjectName("sectionBox")
        p_lay = QVBoxLayout(self.paths_box)
        p_lay.setContentsMargins(10, 8, 10, 8)
        p_lay.setSpacing(6)

        # Source directory row
        src_row = QHBoxLayout()
        src_row.setSpacing(6)
        self.lbl_src = QLabel("源目录", self.paths_box)
        self.lbl_src.setFixedWidth(44)
        self.lbl_src.setFont(make_ui_font(8.1, bold=True))

        self.source_input = QLineEdit(self.paths_box)
        self.source_input.setFont(make_ui_font(8.4, bold=False))
        self.source_input.setPlaceholderText("选择或直接拖入 Python 项目 / 便携环境目录...")
        self.source_input.setClearButtonEnabled(True)
        self.source_input.textChanged.connect(self._on_source_text_changed)

        self.btn_browse_src = QPushButton("选择...", self.paths_box)
        self.btn_browse_src.setCursor(CURSOR_POINTER)
        self.btn_browse_src.setFont(make_ui_font(7.8, bold=True))
        self.btn_browse_src.clicked.connect(self._choose_source_dir)

        src_row.addWidget(self.lbl_src)
        src_row.addWidget(self.source_input, 1)
        src_row.addWidget(self.btn_browse_src)
        p_lay.addLayout(src_row)

        # Output directory row
        dst_row = QHBoxLayout()
        dst_row.setSpacing(6)
        self.lbl_dst = QLabel("导出至", self.paths_box)
        self.lbl_dst.setFixedWidth(44)
        self.lbl_dst.setFont(make_ui_font(8.1, bold=True))

        self.output_input = QLineEdit(self.paths_box)
        self.output_input.setFont(make_ui_font(8.4, bold=False))
        self.output_input.setPlaceholderText("导出保存目录（默认桌面）...")
        self.output_input.setClearButtonEnabled(True)
        self.output_input.textChanged.connect(self._on_output_text_changed)

        self.btn_dst_desktop = QPushButton("桌面", self.paths_box)
        self.btn_dst_desktop.setCursor(CURSOR_POINTER)
        self.btn_dst_desktop.setFont(make_ui_font(7.6, bold=True))
        self.btn_dst_desktop.setToolTip("快速设为系统桌面")
        self.btn_dst_desktop.clicked.connect(self._set_output_desktop)

        self.btn_dst_same = QPushButton("同源", self.paths_box)
        self.btn_dst_same.setCursor(CURSOR_POINTER)
        self.btn_dst_same.setFont(make_ui_font(7.6, bold=True))
        self.btn_dst_same.setToolTip("导出到与源项目相同的目录")
        self.btn_dst_same.clicked.connect(self._set_output_same_as_source)

        self.btn_browse_dst = QPushButton("更改...", self.paths_box)
        self.btn_browse_dst.setCursor(CURSOR_POINTER)
        self.btn_browse_dst.setFont(make_ui_font(7.8, bold=True))
        self.btn_browse_dst.clicked.connect(self._choose_output_dir)

        dst_row.addWidget(self.lbl_dst)
        dst_row.addWidget(self.output_input, 1)
        dst_row.addWidget(self.btn_dst_desktop)
        dst_row.addWidget(self.btn_dst_same)
        dst_row.addWidget(self.btn_browse_dst)
        p_lay.addLayout(dst_row)

        # Compact 2x2 Options Grid
        opt_grid = QGridLayout()
        opt_grid.setContentsMargins(0, 2, 0, 0)
        opt_grid.setHorizontalSpacing(12)
        opt_grid.setVerticalSpacing(3)

        self.chk_gen_bat = QCheckBox("同步生成《一键安装全部依赖.bat》", self.paths_box)
        self.chk_gen_bat.setFont(make_ui_font(7.9, bold=False))
        self.chk_gen_bat.setCursor(CURSOR_POINTER)
        self.chk_gen_bat.stateChanged.connect(self._on_option_changed)

        self.chk_verify_online = QCheckBox("联网预检包与直链（自动修复失效版本）", self.paths_box)
        self.chk_verify_online.setFont(make_ui_font(7.9, bold=False))
        self.chk_verify_online.setCursor(CURSOR_POINTER)
        self.chk_verify_online.stateChanged.connect(self._on_option_changed)

        self.chk_prefix_name = QCheckBox("文件名加项目前缀 (Proj_requirements.txt)", self.paths_box)
        self.chk_prefix_name.setFont(make_ui_font(7.9, bold=False))
        self.chk_prefix_name.setCursor(CURSOR_POINTER)
        self.chk_prefix_name.stateChanged.connect(self._on_option_changed)

        self.chk_ignore_venv = QCheckBox("扫描源码时自动跳过 venv / .git / site-packages", self.paths_box)
        self.chk_ignore_venv.setFont(make_ui_font(7.9, bold=False))
        self.chk_ignore_venv.setCursor(CURSOR_POINTER)
        self.chk_ignore_venv.stateChanged.connect(self._on_option_changed)

        opt_grid.addWidget(self.chk_gen_bat, 0, 0)
        opt_grid.addWidget(self.chk_verify_online, 0, 1)
        opt_grid.addWidget(self.chk_prefix_name, 1, 0)
        opt_grid.addWidget(self.chk_ignore_venv, 1, 1)
        p_lay.addLayout(opt_grid)

        card_layout.addWidget(self.paths_box)

        # === 4. Filter Bar & View Switcher ===
        toolbar = QHBoxLayout()
        toolbar.setSpacing(6)

        self.filter_input = QLineEdit(self.card)
        self.filter_input.setFont(make_ui_font(8.8, bold=False))
        self.filter_input.setPlaceholderText("filter package...")
        self.filter_input.setClearButtonEnabled(True)
        self.filter_input.textChanged.connect(self._render_package_list)

        self.btn_toggle_all = QPushButton("全选/反选", self.card)
        self.btn_toggle_all.setCursor(CURSOR_POINTER)
        self.btn_toggle_all.setFont(make_ui_font(7.7, bold=True))
        self.btn_toggle_all.setToolTip("批量切换当前过滤列表的勾选状态")
        self.btn_toggle_all.clicked.connect(self._toggle_all_filtered)

        self.btn_view_list = QPushButton("依赖清单", self.card)
        self.btn_view_list.setCursor(CURSOR_POINTER)
        self.btn_view_list.setFont(make_ui_font(7.8, bold=True))
        self.btn_view_list.clicked.connect(lambda: self._switch_view("list"))

        self.btn_view_log = QPushButton("执行日志", self.card)
        self.btn_view_log.setCursor(CURSOR_POINTER)
        self.btn_view_log.setFont(make_ui_font(7.8, bold=True))
        self.btn_view_log.clicked.connect(lambda: self._switch_view("log"))

        toolbar.addWidget(self.filter_input, 1)
        toolbar.addWidget(self.btn_toggle_all)
        toolbar.addWidget(self.btn_view_list)
        toolbar.addWidget(self.btn_view_log)
        card_layout.addLayout(toolbar)

        # Sleek Progress Bar
        self.progress_bar = QProgressBar(self.card)
        self.progress_bar.setFixedHeight(4)
        self.progress_bar.setTextVisible(False)
        self.progress_bar.setRange(0, 100)
        self.progress_bar.setValue(0)
        self.progress_bar.setVisible(False)
        card_layout.addWidget(self.progress_bar)

        # === 5. Stacked Content: Interactive Package List / Execution Log ===
        self.stack = QStackedWidget(self.card)

        self.list_widget = QListWidget(self.stack)
        self.list_widget.setVerticalScrollMode(SCROLL_PER_PIXEL)
        self.list_widget.setHorizontalScrollBarPolicy(SCROLL_OFF)
        self.list_widget.setSpacing(2)
        self.list_widget.setContextMenuPolicy(CONTEXT_CUSTOM)
        self.list_widget.currentRowChanged.connect(self._on_row_selected)
        self.list_widget.itemDoubleClicked.connect(self._on_item_double_clicked)
        self.list_widget.customContextMenuRequested.connect(self._on_list_context_menu)

        self.log_box = QPlainTextEdit(self.stack)
        self.log_box.setReadOnly(True)
        self.log_box.setFont(make_ui_font(8.3, bold=False))
        self.log_box.setPlaceholderText("执行日志将在这里实时显示...")

        self.stack.addWidget(self.list_widget)
        self.stack.addWidget(self.log_box)
        card_layout.addWidget(self.stack, 1)

        # Inline status feedback banner
        self.feedback_lbl = QLabel("", self.card)
        self.feedback_lbl.setFont(make_ui_font(8.0, bold=True))
        self.feedback_lbl.setWordWrap(True)
        self.feedback_lbl.setVisible(False)
        card_layout.addWidget(self.feedback_lbl)

        # === 6. Footer Action Bar ===
        footer = QHBoxLayout()
        footer.setSpacing(6)

        self.scan_only_btn = QPushButton("仅扫描预览", self.card)
        self.scan_only_btn.setCursor(CURSOR_POINTER)
        self.scan_only_btn.setFont(make_ui_font(8.0, bold=True))
        self.scan_only_btn.setToolTip("只分析与校验依赖，先预览/编辑清单再决定何时写入")
        self.scan_only_btn.clicked.connect(lambda: self._start_pipeline(auto_write=False))

        self.write_now_btn = QPushButton("写入当前清单", self.card)
        self.write_now_btn.setCursor(CURSOR_POINTER)
        self.write_now_btn.setFont(make_ui_font(8.0, bold=True))
        self.write_now_btn.setToolTip("按当前勾选和编辑后的清单直接生成文件")
        self.write_now_btn.setEnabled(False)
        self.write_now_btn.clicked.connect(self._write_current_entries)

        self.open_dir_btn = QPushButton("打开目录", self.card)
        self.open_dir_btn.setCursor(CURSOR_POINTER)
        self.open_dir_btn.setFont(make_ui_font(8.0, bold=True))
        self.open_dir_btn.clicked.connect(self._open_output_dir)

        self.export_btn = QPushButton("🚀 一键导出并校验", self.card)
        self.export_btn.setCursor(CURSOR_POINTER)
        self.export_btn.setFont(make_ui_font(8.4, bold=True))
        self.export_btn.clicked.connect(self._on_primary_clicked)

        footer.addWidget(self.scan_only_btn)
        footer.addWidget(self.write_now_btn)
        footer.addWidget(self.open_dir_btn)
        footer.addStretch(1)
        footer.addWidget(self.export_btn)
        card_layout.addLayout(footer)

        outer.addWidget(self.card)
        self.setMinimumSize(540, 520)
        self.resize(self.cfg.panel_width, self.cfg.panel_height)

    # --------------------------------------------------------------------------
    # Config & State Synchronization
    # --------------------------------------------------------------------------
    def _load_config_into_ui(self, initial_source: str = ""):
        src = initial_source.strip() if initial_source else self.cfg.last_source_dir
        if src and os.path.isdir(src):
            self.source_input.setText(os.path.normpath(src))
        self.output_input.setText(self.cfg.output_dir or get_desktop_path())

        for chk, val in (
            (self.chk_gen_bat, self.cfg.gen_bat),
            (self.chk_verify_online, self.cfg.verify_online),
            (self.chk_prefix_name, self.cfg.prefix_name),
            (self.chk_ignore_venv, self.cfg.ignore_venv),
        ):
            chk.blockSignals(True)
            chk.setChecked(val)
            chk.blockSignals(False)

        m_idx = self.mirror_combo.findData(normalize_mirror_key(self.cfg.mirror_key))
        self.mirror_combo.blockSignals(True)
        self.mirror_combo.setCurrentIndex(m_idx if m_idx >= 0 else 0)
        self.mirror_combo.blockSignals(False)

        self.opacity_slider.blockSignals(True)
        self.opacity_slider.setValue(self.cfg.transparency)
        self.opacity_slider.blockSignals(False)

    def _persist_config(self):
        src = self.source_input.text().strip()
        if src and os.path.isdir(src):
            self.cfg.last_source_dir = os.path.normpath(src)
        dst = self.output_input.text().strip()
        if dst and os.path.isdir(dst):
            self.cfg.output_dir = os.path.normpath(dst)
        self.cfg.gen_bat = self.chk_gen_bat.isChecked()
        self.cfg.verify_online = self.chk_verify_online.isChecked()
        self.cfg.prefix_name = self.chk_prefix_name.isChecked()
        self.cfg.ignore_venv = self.chk_ignore_venv.isChecked()
        self.cfg.mirror_key = normalize_mirror_key(self.mirror_combo.currentData())
        self.cfg.panel_width = self.width()
        self.cfg.panel_height = self.height()
        save_app_config(self.cfg)

    def _schedule_config_save(self):
        self.save_config_timer.start(260)

    def _on_source_text_changed(self, _text: str):
        self._inspect_source_badge()
        self._schedule_config_save()

    def _on_output_text_changed(self, _text: str):
        self._schedule_config_save()

    def _on_option_changed(self):
        self._schedule_config_save()

    def _on_mirror_changed(self):
        self.cfg.mirror_key = normalize_mirror_key(self.mirror_combo.currentData())
        self._schedule_config_save()

    def _on_topmost_toggled(self):
        self.is_topmost = self.chk_topmost.isChecked()
        self._apply_window_flags(initial=False)

    def _inspect_source_badge(self):
        src = self.source_input.text().strip()
        if not src:
            self.mode_badge.setText("READY")
            self.mode_badge.setToolTip("请选择或拖入项目文件夹")
            return
        if not os.path.isdir(src):
            self.mode_badge.setText("INVALID")
            self.mode_badge.setToolTip("源目录不存在")
            return
        env_info: EnvDetectResult = detect_python_env(src)
        if env_info.is_env:
            kind_map = {"venv": "VENV", "conda": "CONDA", "portable": "ENV"}
            kind_tag = kind_map.get(env_info.env_kind, "ENV")
            ver_part = f" · Py {env_info.py_ver_hint}" if env_info.py_ver_hint else ""
            self.mode_badge.setText(f"{kind_tag}{ver_part}")
            self.mode_badge.setToolTip("已识别为独立 Python 运行环境，将直接提取精确包版本")
        else:
            self.mode_badge.setText("PROJECT")
            self.mode_badge.setToolTip("已识别为 Python 代码项目，将自动扫描源码 import 依赖")

    # --------------------------------------------------------------------------
    # Setting Panel & Dual-Theme Engine (0% White vs >0% Dark Glass)
    # --------------------------------------------------------------------------
    def toggle_setting_panel(self):
        self.is_setting_open = not self.is_setting_open
        self.setting_panel.setVisible(self.is_setting_open)
        self._update_setting_btn_style()

    def _on_opacity_slider_changed(self, value: int):
        self._apply_transparency_theme(value, save=True)

    def _set_transparency_from_preset(self, value: int):
        clamped = clamp_transparency(value)
        if self.opacity_slider.value() != clamped:
            self.opacity_slider.setValue(clamped)
        else:
            self._apply_transparency_theme(clamped, save=True)

    def _update_setting_btn_style(self):
        is_dark = self.cfg.transparency > 0
        if self.is_setting_open:
            bg = "rgba(244, 63, 94, 42)" if is_dark else "rgba(225, 29, 72, 26)"
            fg = PALETTE_ROSE_LIGHT if is_dark else PALETTE_ROSE
            hv = "rgba(244, 63, 94, 62)" if is_dark else "rgba(225, 29, 72, 42)"
            self.setting_btn.setStyleSheet(f"""
                QPushButton {{
                    {FONT_STYLE_BASE}
                    background-color: {bg};
                    color: {fg};
                    border: none;
                    border-radius: 6px;
                    padding: 3px 9px;
                }}
                QPushButton:hover {{ background-color: {hv}; }}
            """)
        else:
            bg = "rgba(255, 255, 255, 18)" if is_dark else "#F4F4F5"
            fg = "#E4E4E7" if is_dark else PALETTE_BLACK
            hv = "rgba(255, 255, 255, 34)" if is_dark else "#E4E4E7"
            hv_fg = PALETTE_ROSE_LIGHT if is_dark else PALETTE_ROSE
            self.setting_btn.setStyleSheet(f"""
                QPushButton {{
                    {FONT_STYLE_BASE}
                    background-color: {bg};
                    color: {fg};
                    border: none;
                    border-radius: 6px;
                    padding: 3px 9px;
                }}
                QPushButton:hover {{ background-color: {hv}; color: {hv_fg}; }}
            """)

    def _update_view_tab_styles(self):
        is_dark = self.cfg.transparency > 0
        rose_accent = PALETTE_ROSE_LIGHT if is_dark else PALETTE_ROSE
        ctrl_bg = "rgba(255, 255, 255, 18)" if is_dark else "#F4F4F5"
        ctrl_hv = "rgba(255, 255, 255, 34)" if is_dark else "#E4E4E7"
        text_fg = "#F4F4F5" if is_dark else PALETTE_BLACK
        active_bg = "rgba(244, 63, 94, 38)" if is_dark else "rgba(225, 29, 72, 22)"

        for btn, key in ((self.btn_view_list, "list"), (self.btn_view_log, "log")):
            if self.active_view == key:
                btn.setStyleSheet(f"""
                    QPushButton {{
                        {FONT_STYLE_BASE}
                        background-color: {active_bg};
                        color: {rose_accent};
                        border: none;
                        border-radius: 6px;
                        padding: 5px 10px;
                    }}
                """)
            else:
                btn.setStyleSheet(f"""
                    QPushButton {{
                        {FONT_STYLE_BASE}
                        background-color: {ctrl_bg};
                        color: {text_fg};
                        border: none;
                        border-radius: 6px;
                        padding: 5px 10px;
                    }}
                    QPushButton:hover {{ background-color: {ctrl_hv}; color: {rose_accent}; }}
                """)

    def _apply_transparency_theme(self, transparency: int, save: bool = True):
        t = clamp_transparency(transparency)
        self.cfg.transparency = t
        opacity_pct = 100 - t
        is_dark = t > 0

        if t == 0:
            self.opacity_val_lbl.setText("0% (白底)")
        elif t == 95:
            self.opacity_val_lbl.setText("95% (最低5%可见)")
        else:
            self.opacity_val_lbl.setText(f"{t}% (可见{opacity_pct}%)")

        rose_accent = PALETTE_ROSE_LIGHT if is_dark else PALETTE_ROSE
        orange_accent = PALETTE_ORANGE_LIGHT if is_dark else PALETTE_ORANGE
        rose_pill_bg = "rgba(244, 63, 94, 34)" if is_dark else "rgba(225, 29, 72, 24)"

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
            ctrl_hv = "#E4E4E7"
            text_fg = PALETTE_BLACK
            sub_fg = PALETTE_BLACK_SUB
            sec_bg = "#FAFAFA"
            sec_bd = "1px solid #E4E4E7"
            input_bg = "#FFFFFF"
            input_bd = "1px solid #D4D4D8"
            count_bg = PALETTE_BLACK
            count_fg = "#FFFFFF"
            count_bd = "none"
            scroll_col = "rgba(24, 24, 27, 70)"
            combo_popup_bg = "#FAFAFA"
            combo_popup_bd = "1px solid #D4D4D8"
            combo_popup_fg = PALETTE_BLACK
            groove_bg = "rgba(24, 24, 27, 38)"
            handle_bg = "#FFFFFF"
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
            sub_alpha = max(14, min(32, int(card_alpha * 0.16)))
            sub_hover = max(24, min(50, int(card_alpha * 0.26)))
            ctrl_bg = f"rgba(255, 255, 255, {sub_alpha})"
            ctrl_hv = f"rgba(255, 255, 255, {sub_hover})"
            text_fg = "#F4F4F5"
            sub_fg = "#A1A1AA"
            sec_bg = f"rgba(255, 255, 255, {max(12, min(28, int(card_alpha * 0.14)))})"
            sec_bd = f"1px solid rgba(255, 255, 255, {max(16, min(46, int(card_alpha * 0.20)))})"
            input_bg = f"rgba(0, 0, 0, {max(35, min(110, int(card_alpha * 0.45)))})"
            input_bd = f"1px solid rgba(255, 255, 255, {max(18, min(46, int(card_alpha * 0.22)))})"
            count_bg = f"rgba(255, 255, 255, {max(18, min(42, int(card_alpha * 0.18)))})"
            count_fg = "#F4F4F5"
            count_bd = f"1px solid rgba(255, 255, 255, {max(16, min(44, int(card_alpha * 0.20)))})"
            scroll_col = "rgba(255, 255, 255, 58)"
            combo_popup_bg = "#181A1F"
            combo_popup_bd = "1px solid rgba(255, 255, 255, 36)"
            combo_popup_fg = "#F4F4F5"
            groove_bg = "rgba(255, 255, 255, 34)"
            handle_bg = "#18181B"

        self.setting_panel.setStyleSheet(f"""
            QFrame#settingPanel {{
                background-color: {sec_bg};
                border: {sec_bd};
                border-radius: 8px;
            }}
        """)
        self.paths_box.setStyleSheet(f"""
            QFrame#sectionBox {{
                background-color: {sec_bg};
                border: {sec_bd};
                border-radius: 9px;
            }}
        """)

        self.cp_title_lbl.setStyleSheet(f"{FONT_STYLE_BASE} color: {text_fg}; background: transparent; border: none;")
        self.mirror_lbl.setStyleSheet(f"{FONT_STYLE_BASE} color: {sub_fg}; background: transparent; border: none;")
        self.opacity_val_lbl.setStyleSheet(
            f"{FONT_STYLE_BASE} color: {rose_accent}; background: {rose_pill_bg}; "
            f"border-radius: 5px; padding: 2px 7px;"
        )

        self.opacity_slider.setStyleSheet(f"""
            QSlider::groove:horizontal {{ height: 5px; background: {groove_bg}; border-radius: 2px; }}
            QSlider::sub-page:horizontal {{ background: {rose_accent}; border-radius: 2px; }}
            QSlider::handle:horizontal {{
                background: {handle_bg}; border: 2px solid {rose_accent};
                width: 13px; height: 13px; margin: -4px 0; border-radius: 7px;
            }}
            QSlider::handle:horizontal:hover {{ border: 2px solid {orange_accent}; }}
        """)

        for btn, p_val in self.preset_buttons:
            if p_val == t:
                btn.setStyleSheet(f"""
                    QPushButton {{
                        {FONT_STYLE_BASE}
                        background-color: {PALETTE_ROSE};
                        color: #FFFFFF;
                        border: none;
                        border-radius: 5px;
                        padding: 3px 6px;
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
                        padding: 3px 6px;
                    }}
                    QPushButton:hover {{ background-color: {p_hv}; color: {rose_accent}; }}
                """)

        self.mirror_combo.setStyleSheet(f"""
            QComboBox {{
                {FONT_STYLE_BASE}
                background-color: {ctrl_bg};
                color: {text_fg};
                border: none;
                border-radius: 6px;
                padding: 3px 9px;
            }}
            QComboBox:hover {{ background-color: {ctrl_hv}; }}
            QComboBox::drop-down {{ border: none; }}
            QComboBox QAbstractItemView {{
                background-color: {combo_popup_bg};
                color: {combo_popup_fg};
                border: {combo_popup_bd};
                selection-background-color: rgba(244, 63, 94, 42);
                selection-color: {rose_accent};
                outline: none;
            }}
        """)

        self.title_badge.setStyleSheet(
            f"{FONT_STYLE_BASE} background-color: {PALETTE_BLACK}; color: #FFFFFF; "
            f"border-radius: 5px; padding: 3px 8px;"
        )
        self.count_lbl.setStyleSheet(
            f"{FONT_STYLE_BASE} color: {count_fg}; background: {count_bg}; "
            f"border: {count_bd}; border-radius: 5px; padding: 2px 8px;"
        )
        self.mode_badge.setStyleSheet(
            f"{FONT_STYLE_BASE} background-color: {'rgba(244,63,94,34)' if is_dark else 'rgba(225,29,72,20)'}; "
            f"color: {rose_accent}; border-radius: 5px; padding: 3px 7px;"
        )
        self.cuda_badge.setStyleSheet(
            f"{FONT_STYLE_BASE} background-color: {'rgba(251,146,60,34)' if is_dark else 'rgba(194,65,12,22)'}; "
            f"color: {orange_accent}; border-radius: 5px; padding: 3px 7px;"
        )

        self.lbl_src.setStyleSheet(f"{FONT_STYLE_BASE} color: {sub_fg}; background: transparent;")
        self.lbl_dst.setStyleSheet(f"{FONT_STYLE_BASE} color: {sub_fg}; background: transparent;")

        checkbox_style = f"""
            QCheckBox {{
                {FONT_STYLE_BASE}
                color: {text_fg};
                spacing: 6px;
                background: transparent;
            }}
            QCheckBox::indicator {{
                width: 14px;
                height: 14px;
                border-radius: 4px;
                border: {input_bd};
                background-color: {input_bg};
            }}
            QCheckBox::indicator:checked {{
                background-color: {PALETTE_ROSE};
                border: 1px solid {PALETTE_ROSE};
            }}
        """
        for chk in (
            self.chk_gen_bat,
            self.chk_verify_online,
            self.chk_prefix_name,
            self.chk_ignore_venv,
            self.chk_topmost,
        ):
            chk.setStyleSheet(checkbox_style)

        path_edit_style = f"""
            QLineEdit {{
                {FONT_STYLE_BASE}
                background-color: {input_bg};
                color: {text_fg};
                border: {input_bd};
                border-radius: 6px;
                padding: 4px 8px;
            }}
            QLineEdit:focus {{ border: 1px solid {rose_accent}; }}
        """
        self.source_input.setStyleSheet(path_edit_style)
        self.output_input.setStyleSheet(path_edit_style)

        self.filter_input.setStyleSheet(f"""
            QLineEdit {{
                {FONT_STYLE_BASE}
                background-color: {ctrl_bg};
                color: {text_fg};
                border: none;
                outline: none;
                border-radius: 7px;
                padding: 5px 10px;
            }}
            QLineEdit:focus {{
                background-color: {ctrl_hv};
                border: none;
                outline: none;
            }}
        """)

        self.progress_bar.setStyleSheet(f"""
            QProgressBar {{
                background-color: {ctrl_bg};
                border: none;
                border-radius: 2px;
            }}
            QProgressBar::chunk {{
                background-color: {rose_accent};
                border-radius: 2px;
            }}
        """)

        self.list_widget.setStyleSheet(f"""
            QListWidget {{
                background-color: transparent;
                border: none;
                outline: none;
            }}
            QListWidget::item {{
                background-color: transparent;
                border: none;
                padding: 0px;
            }}
            QScrollBar:vertical {{ width: 5px; background: transparent; }}
            QScrollBar::handle:vertical {{ background: {scroll_col}; border-radius: 2px; min-height: 24px; }}
            QScrollBar::add-line:vertical, QScrollBar::sub-line:vertical {{ height: 0px; }}
        """)

        self.log_box.setStyleSheet(f"""
            QPlainTextEdit {{
                {FONT_STYLE_BASE}
                background-color: {sec_bg};
                color: {text_fg};
                border: {sec_bd};
                border-radius: 8px;
                padding: 8px;
            }}
            QScrollBar:vertical {{ width: 5px; background: transparent; }}
            QScrollBar::handle:vertical {{ background: {scroll_col}; border-radius: 2px; min-height: 24px; }}
            QScrollBar::add-line:vertical, QScrollBar::sub-line:vertical {{ height: 0px; }}
        """)

        neutral_btn_style = f"""
            QPushButton {{
                {FONT_STYLE_BASE}
                background-color: {ctrl_bg};
                color: {text_fg};
                border: none;
                border-radius: 6px;
                padding: 5px 10px;
            }}
            QPushButton:hover {{ background-color: {ctrl_hv}; color: {rose_accent}; }}
            QPushButton:disabled {{ color: {sub_fg}; opacity: 0.45; }}
        """
        for btn in (
            self.btn_browse_src,
            self.btn_dst_desktop,
            self.btn_dst_same,
            self.btn_browse_dst,
            self.btn_toggle_all,
            self.scan_only_btn,
            self.open_dir_btn,
        ):
            btn.setStyleSheet(neutral_btn_style)

        write_bg = "rgba(251, 146, 60, 32)" if is_dark else "rgba(194, 65, 12, 24)"
        write_hv = "rgba(251, 146, 60, 52)" if is_dark else "rgba(194, 65, 12, 42)"
        self.write_now_btn.setStyleSheet(f"""
            QPushButton {{
                {FONT_STYLE_BASE}
                background-color: {write_bg};
                color: {orange_accent};
                border: none;
                border-radius: 6px;
                padding: 5px 11px;
            }}
            QPushButton:hover {{ background-color: {write_hv}; }}
            QPushButton:disabled {{ background-color: {ctrl_bg}; color: {sub_fg}; opacity: 0.45; }}
        """)

        for btn in (self.min_btn, self.close_btn):
            btn.setStyleSheet(f"""
                QPushButton {{
                    {FONT_STYLE_BASE}
                    background-color: transparent;
                    color: {sub_fg};
                    border: none;
                    border-radius: 6px;
                }}
                QPushButton:hover {{
                    background-color: {'rgba(244,63,94,38)' if is_dark else 'rgba(225,29,72,22)'};
                    color: {rose_accent};
                }}
            """)

        self._update_primary_btn_style()
        self._update_setting_btn_style()
        self._update_view_tab_styles()

        cur_row = self.list_widget.currentRow()
        for i in range(self.list_widget.count()):
            item = self.list_widget.item(i)
            widget = self.list_widget.itemWidget(item)
            if isinstance(widget, PackageRowWidget):
                widget.update_style(i == cur_row, t)

        if save:
            self._schedule_config_save()

    def _update_primary_btn_style(self):
        if self.is_running:
            self.export_btn.setText("■ 停止任务")
            self.export_btn.setStyleSheet(f"""
                QPushButton {{
                    {FONT_STYLE_BASE}
                    background-color: {PALETTE_ROSE_DEEP};
                    color: #FFFFFF;
                    border: none;
                    border-radius: 7px;
                    padding: 6px 15px;
                }}
                QPushButton:hover {{ background-color: {PALETTE_ROSE}; }}
            """)
        else:
            self.export_btn.setText("🚀 一键导出并校验")
            self.export_btn.setStyleSheet(f"""
                QPushButton {{
                    {FONT_STYLE_BASE}
                    background-color: {PALETTE_ROSE};
                    color: #FFFFFF;
                    border: none;
                    border-radius: 7px;
                    padding: 6px 15px;
                }}
                QPushButton:hover {{ background-color: {PALETTE_ROSE_DEEP}; }}
            """)

    # --------------------------------------------------------------------------
    # Path Selection & Drag-and-Drop
    # --------------------------------------------------------------------------
    def _choose_source_dir(self):
        init_dir = self.source_input.text().strip()
        if not init_dir or not os.path.isdir(init_dir):
            init_dir = get_desktop_path()
        folder = QFileDialog.getExistingDirectory(self, "请选择 Python 项目或环境文件夹", init_dir)
        if folder:
            self.source_input.setText(os.path.normpath(folder))
            self._clear_feedback()

    def _choose_output_dir(self):
        init_dir = self.output_input.text().strip()
        if not init_dir or not os.path.isdir(init_dir):
            init_dir = get_desktop_path()
        folder = QFileDialog.getExistingDirectory(self, "请选择导出保存位置", init_dir)
        if folder:
            self.output_input.setText(os.path.normpath(folder))
            self._clear_feedback()

    def _set_output_desktop(self):
        self.output_input.setText(get_desktop_path())
        self._clear_feedback()

    def _set_output_same_as_source(self):
        src = self.source_input.text().strip()
        if src and os.path.isdir(src):
            self.output_input.setText(os.path.normpath(src))
            self._clear_feedback()
        else:
            self._show_feedback("请先选择有效的源项目文件夹。", is_error=True)

    def _open_output_dir(self):
        target_dir = self.output_input.text().strip()
        if not target_dir or not os.path.isdir(target_dir):
            self._show_feedback("目标导出目录不存在！", is_error=True)
            return
        system = platform.system()
        if system == "Windows":
            os.startfile(target_dir)
        elif system == "Darwin":
            subprocess.run(["open", target_dir])
        else:
            subprocess.run(["xdg-open", target_dir])

    def dragEnterEvent(self, event):
        if event.mimeData().hasUrls():
            event.acceptProposedAction()
        else:
            super().dragEnterEvent(event)

    def dropEvent(self, event):
        urls = event.mimeData().urls()
        if not urls:
            return
        local_path = urls[0].toLocalFile()
        if not local_path:
            return
        target_dir = local_path if os.path.isdir(local_path) else os.path.dirname(local_path)
        if target_dir and os.path.isdir(target_dir):
            self.source_input.setText(os.path.normpath(target_dir))
            self._clear_feedback()
            self._show_feedback(f"已载入拖入目录: {os.path.normpath(target_dir)}", is_error=False)

    # --------------------------------------------------------------------------
    # Pipeline Execution (Thread-Safe via WorkerBridge)
    # --------------------------------------------------------------------------
    def _on_primary_clicked(self):
        if self.is_running:
            if self._cancel_event:
                self._cancel_event.set()
            self._append_log("⏹️ 正在请求停止当前任务...")
            return
        self._start_pipeline(auto_write=True)

    def _start_pipeline(self, auto_write: bool):
        if self.is_running:
            return

        source_dir = self.source_input.text().strip()
        output_dir = self.output_input.text().strip()

        if not source_dir or not os.path.isdir(source_dir):
            self._show_feedback("请先选择一个有效的 Python 项目或环境目录！", is_error=True)
            return
        if auto_write and (not output_dir or not os.path.isdir(output_dir)):
            self._show_feedback("请选择一个有效的导出保存目录！", is_error=True)
            return

        self._persist_config()
        self._clear_feedback()
        self.log_box.clear()
        self.entries = []
        self._render_package_list()

        self.is_running = True
        self._cancel_event = threading.Event()
        self.scan_only_btn.setEnabled(False)
        self.write_now_btn.setEnabled(False)
        self.progress_bar.setRange(0, 0)  # Indeterminate while scanning
        self.progress_bar.setVisible(True)
        self._update_primary_btn_style()

        params = {
            "source_dir": source_dir,
            "output_dir": output_dir,
            "auto_write": auto_write,
            "verify_online": self.chk_verify_online.isChecked(),
            "ignore_venv": self.chk_ignore_venv.isChecked(),
            "prefix_name": self.chk_prefix_name.isChecked(),
            "gen_bat": self.chk_gen_bat.isChecked(),
            "mirror_key": normalize_mirror_key(self.mirror_combo.currentData()),
        }
        self._worker_thread = threading.Thread(
            target=self._run_worker, args=(params, self._cancel_event), daemon=True
        )
        self._worker_thread.start()

    def _run_worker(self, params: dict, cancel_event: threading.Event):
        source_dir = params["source_dir"]
        output_dir = params["output_dir"]
        auto_write = params["auto_write"]

        def log(msg: str):
            self.bridge.log_signal.emit(msg)

        try:
            log(f"🔍 正在分析文件夹: {source_dir}")
            env_info = detect_python_env(source_dir)
            if env_info.py_ver_hint:
                log(f"🐍 检测到原环境 Python 版本: {env_info.py_ver_hint}")

            summary = ScanSummary(
                mode="env" if env_info.is_env else "project",
                py_ver_hint=env_info.py_ver_hint,
            )

            if env_info.is_env:
                log("📦 检测到独立 Python 运行环境，正在提取所有依赖并转换特殊链接...")
                entries, cuda_tag = extract_env_packages(env_info, log_cb=log)
                summary.packages = entries
                summary.cuda_tag = cuda_tag
            else:
                entries, py_count, skipped = scan_project_dependencies(
                    source_dir=source_dir,
                    ignore_venv=params["ignore_venv"],
                    mirror_key=params["mirror_key"],
                    log_cb=log,
                    cancel_event=cancel_event,
                )
                summary.packages = entries
                summary.py_file_count = py_count
                summary.skipped_envs = skipped

                if cancel_event.is_set():
                    self.bridge.finished_signal.emit(False, False, "已取消扫描。")
                    return
                if py_count == 0:
                    log("⚠️ 未在该文件夹下找到任何业务 .py / .pyw 文件。")
                    self.bridge.finished_signal.emit(False, False, "未找到任何 .py / .pyw 文件。")
                    return

            if cancel_event.is_set():
                self.bridge.finished_signal.emit(False, False, "任务已取消。")
                return

            if params["verify_online"] and summary.packages:
                log(f"🔎 正在并行联网预检 {len(summary.packages)} 个依赖包的下载可用性...")
                self.bridge.progress_signal.emit(0, len(summary.packages))

                def on_progress(done: int, total: int, entry: PackageEntry):
                    self.bridge.progress_signal.emit(done, total)
                    if entry.status == "fixed":
                        log(f"🔧 自动修复: {entry.message}")
                    elif entry.status == "warning":
                        log(f"⚠️ 不可下载项（已标记注释）: {entry.line} -> {entry.message}")

                fixed_cnt, warn_cnt = verify_packages_parallel(
                    entries=summary.packages,
                    default_cuda_tag=summary.cuda_tag,
                    progress_cb=on_progress,
                    cancel_event=cancel_event,
                )
                if cancel_event.is_set():
                    self.bridge.scan_ready_signal.emit(summary)
                    self.bridge.finished_signal.emit(False, False, "已中止联网预检（已保留扫描结果）。")
                    return
                log(f"📋 预检完成：自动修复 {fixed_cnt} 项，不可下载警告 {warn_cnt} 项。")
            else:
                for entry in summary.packages:
                    entry.status = "skipped"
                    entry.message = "未启用联网预检"

            self.bridge.scan_ready_signal.emit(summary)

            if not auto_write:
                log(f"\n👀 扫描预览完成，共识别 {len(summary.packages)} 个依赖项，请在清单中确认后点击 [写入当前清单]。")
                self.bridge.finished_signal.emit(
                    True, False, f"扫描完成：共 {len(summary.packages)} 个依赖项（待写入）。"
                )
                return

            project_name = os.path.basename(os.path.abspath(source_dir))
            req_filename = (
                f"{project_name}_requirements.txt"
                if params["prefix_name"]
                else "requirements.txt"
            )
            out_path, active_cnt, warn_cnt = write_requirements_file(
                output_dir=output_dir,
                req_filename=req_filename,
                entries=summary.packages,
                py_ver_hint=summary.py_ver_hint,
                cuda_tag=summary.cuda_tag,
            )
            if summary.cuda_tag:
                log(f"⚡ 检测到 PyTorch GPU ({summary.cuda_tag})，已自动注入专用下载源！")
            log(f"\n✅ 依赖清单已生成: {out_path}（有效 {active_cnt} 项，注释 {warn_cnt} 项）")

            bat_path = ""
            if params["gen_bat"]:
                bat_path = generate_bat_installer(
                    output_dir=output_dir,
                    req_filename=req_filename,
                    py_ver_hint=summary.py_ver_hint,
                    has_gpu=bool(summary.cuda_tag),
                    mirror_key=params["mirror_key"],
                )
                log(f"✅ 配套安装脚本已生成: {bat_path}")

            msg = f"已导出 {req_filename}（{active_cnt} 项有效）" + (
                f" + {os.path.basename(bat_path)}" if bat_path else ""
            )
            self.bridge.finished_signal.emit(True, True, msg)

        except subprocess.TimeoutExpired:
            log("❌ 操作超时（超过时间限制）。")
            self.bridge.finished_signal.emit(False, False, "操作超时，请重试。")
        except Exception as exc:
            log(f"❌ 发生错误：{exc}")
            self.bridge.finished_signal.emit(False, False, f"发生错误：{exc}")

    def _on_progress_update(self, done: int, total: int):
        if total > 0:
            self.progress_bar.setRange(0, total)
            self.progress_bar.setValue(done)

    def _on_scan_ready(self, summary: ScanSummary):
        self.entries = summary.packages
        self.current_py_ver_hint = summary.py_ver_hint
        self.current_cuda_tag = summary.cuda_tag
        self.last_source_dir = self.source_input.text().strip()

        if summary.cuda_tag:
            self.cuda_badge.setText(summary.cuda_tag.upper())
            self.cuda_badge.setVisible(True)
        else:
            self.cuda_badge.setVisible(False)

        self._render_package_list()
        self.write_now_btn.setEnabled(len(self.entries) > 0)

    def _on_worker_finished(self, ok: bool, auto_wrote: bool, message: str):
        self.is_running = False
        self._cancel_event = None
        self.progress_bar.setVisible(False)
        self.scan_only_btn.setEnabled(True)
        self.write_now_btn.setEnabled(len(self.entries) > 0)
        self._update_primary_btn_style()
        self._show_feedback(message, is_error=not ok)

        if ok and auto_wrote:
            send_companion_toast(message, duration=2400, tip_type="success")

    def _write_current_entries(self):
        if self.is_running or not self.entries:
            return
        output_dir = self.output_input.text().strip()
        source_dir = self.last_source_dir or self.source_input.text().strip()
        if not output_dir or not os.path.isdir(output_dir):
            self._show_feedback("请选择一个有效的导出保存目录！", is_error=True)
            return

        project_name = os.path.basename(os.path.abspath(source_dir)) if source_dir else "Project"
        req_filename = (
            f"{project_name}_requirements.txt"
            if self.chk_prefix_name.isChecked()
            else "requirements.txt"
        )
        try:
            out_path, active_cnt, warn_cnt = write_requirements_file(
                output_dir=output_dir,
                req_filename=req_filename,
                entries=self.entries,
                py_ver_hint=self.current_py_ver_hint,
                cuda_tag=self.current_cuda_tag,
            )
            self._append_log(f"\n💾 已按当前清单重新写入: {out_path}（有效 {active_cnt} 项，注释 {warn_cnt} 项）")

            bat_path = ""
            if self.chk_gen_bat.isChecked():
                bat_path = generate_bat_installer(
                    output_dir=output_dir,
                    req_filename=req_filename,
                    py_ver_hint=self.current_py_ver_hint,
                    has_gpu=bool(self.current_cuda_tag),
                    mirror_key=normalize_mirror_key(self.mirror_combo.currentData()),
                )
                self._append_log(f"✅ 已同步更新安装脚本: {bat_path}")

            msg = f"已写入 {req_filename}（{active_cnt} 项有效）" + (
                f" + {os.path.basename(bat_path)}" if bat_path else ""
            )
            self._show_feedback(msg, is_error=False)
            send_companion_toast(msg, duration=2200, tip_type="success")
        except Exception as exc:
            self._show_feedback(f"写入文件失败: {exc}", is_error=True)

    # --------------------------------------------------------------------------
    # Interactive Package List & Log View
    # --------------------------------------------------------------------------
    def _switch_view(self, view_name: str):
        self.active_view = view_name
        self.stack.setCurrentIndex(0 if view_name == "list" else 1)
        self._update_view_tab_styles()

    def _append_log(self, message: str):
        self.log_box.appendPlainText(message)

    def _filtered_entry_indices(self) -> List[int]:
        kw = self.filter_input.text().strip().lower()
        result: List[int] = []
        for idx, entry in enumerate(self.entries):
            if kw:
                hay = f"{entry.line} {entry.name} {entry.message} {entry.status}".lower()
                if kw not in hay:
                    continue
            result.append(idx)
        return result

    def _render_package_list(self):
        self.list_widget.clear()
        indices = self._filtered_entry_indices()

        for display_num, entry_idx in enumerate(indices, start=1):
            entry = self.entries[entry_idx]
            row_w = PackageRowWidget(
                entry_idx=entry_idx,
                display_num=display_num,
                entry=entry,
                transparency=self.cfg.transparency,
                parent=self.list_widget,
            )
            row_w.toggle_requested.connect(self._toggle_entry_included)
            row_w.edit_requested.connect(self._edit_entry_line)

            item = QListWidgetItem(self.list_widget)
            item.setSizeHint(QSize(0, 44))
            item.setData(USER_ROLE, entry_idx)
            self.list_widget.addItem(item)
            self.list_widget.setItemWidget(item, row_w)

        total = len(self.entries)
        included_cnt = sum(1 for e in self.entries if e.included)
        if len(indices) != total and total > 0:
            self.count_lbl.setText(f"{len(indices)}/{total} pkg")
        else:
            self.count_lbl.setText(f"{included_cnt}/{total} pkg" if total else "0 pkg")

    def _on_row_selected(self, row: int):
        for i in range(self.list_widget.count()):
            item = self.list_widget.item(i)
            widget = self.list_widget.itemWidget(item)
            if isinstance(widget, PackageRowWidget):
                widget.update_style(i == row, self.cfg.transparency)

    def _toggle_entry_included(self, entry_idx: int):
        if 0 <= entry_idx < len(self.entries):
            self.entries[entry_idx].included = not self.entries[entry_idx].included
            self._render_package_list()

    def _toggle_all_filtered(self):
        indices = self._filtered_entry_indices()
        if not indices:
            return
        all_checked = all(self.entries[i].included for i in indices)
        target_state = not all_checked
        for i in indices:
            self.entries[i].included = target_state
        self._render_package_list()

    def _edit_entry_line(self, entry_idx: int):
        if not (0 <= entry_idx < len(self.entries)):
            return
        entry = self.entries[entry_idx]
        new_text, ok = QInputDialog.getText(
            self,
            "编辑依赖条目",
            f"包名: {entry.name}\n修改导出写入的依赖声明：",
            text=entry.line,
        )
        if ok and new_text.strip():
            entry.line = new_text.strip()
            entry.included = True
            if entry.status == "warning":
                entry.status = "fixed"
                entry.message = "已手动修改条目"
            self._render_package_list()

    def _on_item_double_clicked(self, item: QListWidgetItem):
        entry_idx = item.data(USER_ROLE)
        if isinstance(entry_idx, int):
            self._edit_entry_line(entry_idx)

    def _on_list_context_menu(self, pos):
        item = self.list_widget.itemAt(pos)
        if not item:
            return
        entry_idx = item.data(USER_ROLE)
        if not isinstance(entry_idx, int) or not (0 <= entry_idx < len(self.entries)):
            return

        entry = self.entries[entry_idx]
        menu = QMenu(self)
        menu.setFont(make_ui_font(8.5, bold=False))
        act_toggle = menu.addAction("排除此项" if entry.included else "重新包含此项")
        act_edit = menu.addAction("编辑依赖条目...")
        act_copy = menu.addAction("复制包声明")
        act_pypi = menu.addAction(f"在 PyPI 查看 {entry.name}")

        chosen = menu.exec(self.list_widget.mapToGlobal(pos))
        if chosen == act_toggle:
            self._toggle_entry_included(entry_idx)
        elif chosen == act_edit:
            self._edit_entry_line(entry_idx)
        elif chosen == act_copy:
            QApplication.clipboard().setText(entry.line)
            self._show_feedback(f"已复制: {entry.line}", is_error=False)
        elif chosen == act_pypi:
            QDesktopServices.openUrl(QUrl(f"https://pypi.org/project/{entry.name}/"))

    def _show_feedback(self, msg: str, is_error: bool = False):
        is_dark = self.cfg.transparency > 0
        fg = (
            (PALETTE_ROSE_LIGHT if is_dark else PALETTE_ROSE)
            if is_error
            else (PALETTE_ORANGE_LIGHT if is_dark else PALETTE_ORANGE)
        )
        self.feedback_lbl.setText(msg)
        self.feedback_lbl.setStyleSheet(f"{FONT_STYLE_BASE} color: {fg}; background: transparent; padding: 2px 4px;")
        self.feedback_lbl.setVisible(True)

    def _clear_feedback(self):
        self.feedback_lbl.setVisible(False)

    # --------------------------------------------------------------------------
    # All-Edge Borderless Resize, Drag-to-Move & Shortcuts
    # --------------------------------------------------------------------------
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

    def eventFilter(self, obj, event):
        if not self.isVisible():
            return super().eventFilter(obj, event)

        ev_type = event.type()
        t_move = QtCore.QEvent.Type.MouseMove if hasattr(QtCore.QEvent, "Type") else QtCore.QEvent.MouseMove
        t_press = QtCore.QEvent.Type.MouseButtonPress if hasattr(QtCore.QEvent, "Type") else QtCore.QEvent.MouseButtonPress
        t_release = QtCore.QEvent.Type.MouseButtonRelease if hasattr(QtCore.QEvent, "Type") else QtCore.QEvent.MouseButtonRelease

        if ev_type in (t_move, t_press, t_release):
            if isinstance(obj, QWidget) and (obj is self or self.isAncestorOf(obj)):
                gpos = event.globalPosition().toPoint() if hasattr(event, "globalPosition") else event.globalPos()
                lpos = self.mapFromGlobal(gpos)

                if ev_type == t_move:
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

                elif ev_type == t_press and event.button() == MOUSE_LEFT:
                    edges = self._detect_resize_edges(lpos)
                    if edges:
                        self._resize_edges = edges
                        self._resize_start_global = gpos
                        self._resize_start_geom = QRect(self.geometry())
                        return True

                    child = self.childAt(lpos)
                    interactive = (QPushButton, QComboBox, QLineEdit, QSlider, QCheckBox)
                    in_content = self.list_widget.isAncestorOf(child) or self.log_box.isAncestorOf(child)
                    if not isinstance(child, interactive) and not in_content:
                        self._is_dragging = True
                        self._drag_offset = gpos - self.frameGeometry().topLeft()
                        return True

                elif ev_type == t_release and event.button() == MOUSE_LEFT:
                    if self._resize_edges:
                        self._resize_edges = ""
                        self._resize_start_global = None
                        self._resize_start_geom = None
                        self._schedule_config_save()
                        return True
                    if self._is_dragging:
                        self._is_dragging = False
                        self._drag_offset = None
                        return True

        return super().eventFilter(obj, event)

    def keyPressEvent(self, event):
        if event.key() == KEY_ESC:
            if self.is_setting_open:
                self.toggle_setting_panel()
                return
            self._close_app()
            return
        super().keyPressEvent(event)

    def _close_app(self):
        if self._cancel_event:
            self._cancel_event.set()
        self._persist_config()
        self.close()
        QApplication.instance().quit()

    def show_centered(self):
        cursor_pos = QCursor.pos()
        screen = QApplication.screenAt(cursor_pos) or QApplication.primaryScreen()
        avail = screen.availableGeometry() if screen else QRect(0, 0, 1920, 1080)

        px = avail.left() + (avail.width() - self.width()) // 2
        py = avail.top() + (avail.height() - self.height()) // 2
        self.move(max(avail.left() + 12, px), max(avail.top() + 12, py))
        self.show()
        self.raise_()
        self.activateWindow()


def run_exporter_panel(initial_source: str = "") -> int:
    app = QApplication.instance() or QApplication([])
    panel = RequirementsExporterPanel(initial_source=initial_source)
    panel.show_centered()
    return app.exec()
