# -*- coding: utf-8 -*-
"""
Interactive Qt Panel for Shortcut Creator (PySide6 / PyQt6 / PyQt5 adaptive)
- Visual & interaction style aligned with Hotkey-R (window_list_server.py)
- Remembers last opened directory when picking custom icon images
- Fixed destination checkbox for Hotkey-R (<Hotkey-R>\\Z-Resources\\shortcuts)
- Multi-directory custom destination manager with direct new-folder creation
- Built-in User-Dependency Converter view: scans & converts .lnk shortcuts tied to a
  specific username (e.g. raymond) into portable user-independent shortcuts
"""

import os
import sys
import json
import getpass
import urllib.request
from pathlib import Path
from typing import Optional, List, Tuple

# ------------------------------------------------------------------------------
# 1. Qt Adaptive Import (PySide6 / PyQt6 / PyQt5)
# ------------------------------------------------------------------------------
try:
    from PySide6 import QtCore, QtGui, QtWidgets
    from PySide6.QtCore import Qt, QTimer, QRect
    from PySide6.QtWidgets import (
        QApplication,
        QWidget,
        QVBoxLayout,
        QHBoxLayout,
        QLabel,
        QPushButton,
        QLineEdit,
        QCheckBox,
        QFrame,
        QFileDialog,
        QInputDialog,
        QScrollArea,
        QStackedWidget,
        QGraphicsDropShadowEffect,
        QMenu,
    )
    from PySide6.QtGui import QFont, QCursor, QColor, QPixmap
except ImportError:
    try:
        from PyQt6 import QtCore, QtGui, QtWidgets
        from PyQt6.QtCore import Qt, QTimer, QRect
        from PyQt6.QtWidgets import (
            QApplication,
            QWidget,
            QVBoxLayout,
            QHBoxLayout,
            QLabel,
            QPushButton,
            QLineEdit,
            QCheckBox,
            QFrame,
            QFileDialog,
            QInputDialog,
            QScrollArea,
            QStackedWidget,
            QGraphicsDropShadowEffect,
            QMenu,
        )
        from PyQt6.QtGui import QFont, QCursor, QColor, QPixmap
    except ImportError:
        from PyQt5 import QtCore, QtGui, QtWidgets
        from PyQt5.QtCore import Qt, QTimer, QRect
        from PyQt5.QtWidgets import (
            QApplication,
            QWidget,
            QVBoxLayout,
            QHBoxLayout,
            QLabel,
            QPushButton,
            QLineEdit,
            QCheckBox,
            QFrame,
            QFileDialog,
            QInputDialog,
            QScrollArea,
            QStackedWidget,
            QGraphicsDropShadowEffect,
            QMenu,
        )
        from PyQt5.QtGui import QFont, QCursor, QColor, QPixmap

from .config import (
    AppConfig,
    CustomDirEntry,
    NOTIFICATION_PORT,
    PALETTE_BLACK,
    PALETTE_BLACK_SUB,
    PALETTE_ROSE,
    PALETTE_ROSE_LIGHT,
    PALETTE_ROSE_DEEP,
    PALETTE_ORANGE,
    PALETTE_ORANGE_LIGHT,
    clamp_transparency,
    load_app_config,
    save_app_config,
    find_hotkey_r_root,
    get_hotkey_r_shortcuts_dir,
    should_use_hotkey_r_icon_cache,
)
from .path_resolver import (
    resolve_target_path,
    get_active_explorer_path,
    is_virtual_or_cloud_path,
    get_safe_base_name,
)
from .icon_engine import (
    resolve_default_icon,
    extract_icon_png_bytes,
)
from .shortcut_builder import (
    get_special_folders,
    create_shortcuts_in_destinations,
    copy_files_to_clipboard,
)
from .lnk_converter import (
    ShortcutInspection,
    scan_shortcuts_for_user_dependency,
    apply_shortcut_conversion,
)

if hasattr(Qt, "WindowType"):
    FLAG_PANEL = Qt.WindowType.FramelessWindowHint | Qt.WindowType.WindowStaysOnTopHint
    FLAG_TOAST = Qt.WindowType.FramelessWindowHint | Qt.WindowType.WindowStaysOnTopHint | Qt.WindowType.Tool
    WA_TRANSLUCENT = Qt.WidgetAttribute.WA_TranslucentBackground
    KEY_ESC = Qt.Key.Key_Escape
    KEY_RETURN = Qt.Key.Key_Return
    KEY_ENTER = Qt.Key.Key_Enter
    CURSOR_POINTER = Qt.CursorShape.PointingHandCursor
    CURSOR_SIZEALL = Qt.CursorShape.SizeAllCursor
    CURSOR_HOR = Qt.CursorShape.SizeHorCursor
    CURSOR_VER = Qt.CursorShape.SizeVerCursor
    CURSOR_FDIAG = Qt.CursorShape.SizeFDiagCursor
    CURSOR_BDIAG = Qt.CursorShape.SizeBDiagCursor
    MOUSE_LEFT = Qt.MouseButton.LeftButton
    ALIGN_CENTER = Qt.AlignmentFlag.AlignCenter
    SCROLL_OFF = Qt.ScrollBarPolicy.ScrollBarAlwaysOff
else:
    FLAG_PANEL = Qt.FramelessWindowHint | Qt.WindowStaysOnTopHint
    FLAG_TOAST = Qt.FramelessWindowHint | Qt.WindowStaysOnTopHint | Qt.Tool
    WA_TRANSLUCENT = Qt.WA_TranslucentBackground
    KEY_ESC = Qt.Key_Escape
    KEY_RETURN = Qt.Key_Return
    KEY_ENTER = Qt.Key_Enter
    CURSOR_POINTER = Qt.PointingHandCursor
    CURSOR_SIZEALL = Qt.SizeAllCursor
    CURSOR_HOR = Qt.SizeHorCursor
    CURSOR_VER = Qt.SizeVerCursor
    CURSOR_FDIAG = Qt.SizeFDiagCursor
    CURSOR_BDIAG = Qt.SizeBDiagCursor
    MOUSE_LEFT = Qt.LeftButton
    ALIGN_CENTER = Qt.AlignCenter
    SCROLL_OFF = Qt.ScrollBarAlwaysOff

FONT_STYLE_BASE = 'font-family: "Consolas", "Microsoft YaHei UI", monospace;'
IMAGE_EXTS = {".ico", ".png", ".jpg", ".jpeg", ".bmp", ".webp"}


def make_ui_font(pt_size: float, bold: bool = False) -> QFont:
    f = QFont()
    f.setFamilies(["Consolas", "Microsoft YaHei UI"])
    f.setPointSizeF(pt_size)
    if bold:
        f.setBold(True)
    return f


def send_companion_toast(text: str, duration: int = 1800, tip_type: str = "success") -> bool:
    payload = json.dumps(
        {"text": text, "duration": duration, "type": tip_type},
        ensure_ascii=False,
    ).encode("utf-8")
    url = f"http://127.0.0.1:{NOTIFICATION_PORT}/toast"
    req = urllib.request.Request(
        url,
        data=payload,
        headers={"Content-Type": "application/json; charset=utf-8"},
        method="POST",
    )
    try:
        with urllib.request.urlopen(req, timeout=0.35) as resp:
            return resp.status == 200
    except Exception:
        return False


class FallbackToastPopup(QWidget):
    """Built-in frameless toast shown when companion notification_server (15057) is offline."""

    def __init__(self, title: str, items: List[str], storage_note: str, on_finished):
        super().__init__()
        self._on_finished = on_finished
        self._closed = False
        self.setWindowFlags(FLAG_TOAST)
        self.setAttribute(WA_TRANSLUCENT)

        outer = QVBoxLayout(self)
        outer.setContentsMargins(8, 8, 8, 8)

        card = QWidget(self)
        card.setObjectName("toastCard")
        card.setStyleSheet(f"""
            QWidget#toastCard {{
                {FONT_STYLE_BASE}
                background-color: #181A20;
                border: 1px solid rgba(255, 255, 255, 42);
                border-radius: 10px;
            }}
        """)
        shadow = QGraphicsDropShadowEffect(self)
        shadow.setBlurRadius(22)
        shadow.setOffset(0, 5)
        shadow.setColor(QColor(0, 0, 0, 110))
        card.setGraphicsEffect(shadow)

        lay = QVBoxLayout(card)
        lay.setContentsMargins(14, 10, 14, 10)
        lay.setSpacing(5)

        t_lbl = QLabel(title, card)
        t_lbl.setFont(make_ui_font(9.5, bold=True))
        t_lbl.setStyleSheet(f"{FONT_STYLE_BASE} color: {PALETTE_ROSE_LIGHT}; background: transparent;")
        lay.addWidget(t_lbl)

        for line in items:
            row_lbl = QLabel(line, card)
            row_lbl.setFont(make_ui_font(8.5, bold=False))
            row_lbl.setStyleSheet(f"{FONT_STYLE_BASE} color: #F4F4F5; background: transparent;")
            lay.addWidget(row_lbl)

        note_lbl = QLabel(storage_note, card)
        note_lbl.setFont(make_ui_font(7.8, bold=False))
        note_lbl.setStyleSheet(f"{FONT_STYLE_BASE} color: {PALETTE_ORANGE_LIGHT}; background: transparent;")
        lay.addWidget(note_lbl)

        outer.addWidget(card)
        self.adjustSize()

        cursor_pos = QCursor.pos()
        screen = QApplication.screenAt(cursor_pos) or QApplication.primaryScreen()
        avail = screen.availableGeometry() if screen else QRect(0, 0, 1920, 1080)

        px = cursor_pos.x() + 14
        py = cursor_pos.y() + 14
        if px + self.width() > avail.right() - 8:
            px = cursor_pos.x() - self.width() - 10
        if py + self.height() > avail.bottom() - 8:
            py = cursor_pos.y() - self.height() - 10
        px = max(avail.left() + 8, px)
        py = max(avail.top() + 8, py)
        self.move(px, py)

        QTimer.singleShot(1600, self._close_and_exit)

    def mousePressEvent(self, event):
        self._close_and_exit()

    def _close_and_exit(self):
        if self._closed:
            return
        self._closed = True
        self.hide()
        if callable(self._on_finished):
            self._on_finished()


class ShortcutCreatorPanel(QWidget):
    RESIZE_MARGIN = 10

    def __init__(
        self,
        initial_target: Optional[str] = None,
        initial_is_dir: bool = False,
        initial_info: Optional[str] = None,
        is_admin: bool = False,
        override_desktop: Optional[str] = None,
        override_programs: Optional[str] = None,
    ):
        super().__init__()
        self.setWindowFlags(FLAG_PANEL)
        self.setAttribute(WA_TRANSLUCENT)
        self.setAcceptDrops(True)
        self.setMouseTracking(True)

        self.is_admin: bool = bool(is_admin)
        self.cfg: AppConfig = load_app_config()
        self.target_path: str = initial_target or ""
        self.is_dir: bool = bool(initial_is_dir)
        self.target_info_msg: str = initial_info or ""
        self.custom_image_path: Optional[str] = None

        hints = [self.cfg.hotkey_r_custom_root, self.target_path, *(d.path for d in self.cfg.custom_dirs)]
        self.hotkey_r_root: Optional[Path] = self._resolve_hotkey_r_root(hints)

        self._desktop_dir, self._start_menu_dir = get_special_folders(
            override_desktop=override_desktop,
            override_programs=override_programs,
        )
        self._user_edited_name: bool = False
        self._fallback_toast: Optional[FallbackToastPopup] = None
        self._is_completing: bool = False

        # Converter page state
        self._scanned_inspections: List[ShortcutInspection] = []
        self._conv_row_checks: List[QCheckBox] = []

        # Drag & Edge-Resize state
        self._is_dragging = False
        self._drag_offset = None
        self._resize_edges = ""
        self._resize_start_global = None
        self._resize_start_geom = None

        self._build_ui()
        self._load_config_into_ui()
        self._apply_theme(self.cfg.transparency)
        self._sync_target_state(reset_name=True)

        QApplication.instance().installEventFilter(self)

    def _resolve_hotkey_r_root(self, extra_hints: List[str]) -> Optional[Path]:
        if self.cfg.hotkey_r_custom_root:
            p = Path(os.path.expandvars(self.cfg.hotkey_r_custom_root))
            if p.exists() and p.is_dir():
                return p.resolve()
        return find_hotkey_r_root(extra_hints)

    # --------------------------------------------------------------------------
    # UI Construction
    # --------------------------------------------------------------------------
    def _build_ui(self):
        outer = QVBoxLayout(self)
        outer.setContentsMargins(10, 10, 10, 10)

        self.card = QWidget(self)
        self.card.setObjectName("mainCard")
        self.card.setMouseTracking(True)

        self.shadow_effect = QGraphicsDropShadowEffect(self)
        self.shadow_effect.setBlurRadius(28)
        self.shadow_effect.setOffset(0, 6)
        self.shadow_effect.setColor(QColor(24, 24, 27, 54))
        self.card.setGraphicsEffect(self.shadow_effect)

        root_lay = QVBoxLayout(self.card)
        root_lay.setContentsMargins(16, 13, 16, 14)
        root_lay.setSpacing(9)

        # === Header Bar ===
        self.header_bar = QWidget(self.card)
        self.header_bar.setCursor(CURSOR_SIZEALL)
        header_lay = QHBoxLayout(self.header_bar)
        header_lay.setContentsMargins(0, 0, 0, 0)
        header_lay.setSpacing(6)

        self.title_badge = QLabel("SHORTCUT CREATOR", self.header_bar)
        self.title_badge.setFont(make_ui_font(8.5, bold=True))

        self.type_badge = QLabel("FILE", self.header_bar)
        self.type_badge.setFont(make_ui_font(7.8, bold=True))

        self.priv_badge = QLabel("ADMIN" if self.is_admin else "USER", self.header_bar)
        self.priv_badge.setFont(make_ui_font(7.6, bold=True))
        self.priv_badge.setToolTip(
            "当前以系统管理员权限运行" if self.is_admin else "当前以普通用户权限运行"
        )

        self.cloud_badge = QLabel("CLOUD / VIRTUAL", self.header_bar)
        self.cloud_badge.setFont(make_ui_font(7.6, bold=True))
        self.cloud_badge.setVisible(False)

        self.btn_mode_convert = QPushButton("转换旧快捷方式", self.header_bar)
        self.btn_mode_convert.setCursor(CURSOR_POINTER)
        self.btn_mode_convert.setFont(make_ui_font(7.8, bold=True))
        self.btn_mode_convert.setToolTip(
            "将依赖特定用户名（如 raymond）的 .lnk 快捷方式批量或单个转换为通用便携快捷方式"
        )
        self.btn_mode_convert.clicked.connect(self._toggle_converter_view)

        self.theme_btn = QPushButton("外观", self.header_bar)
        self.theme_btn.setCursor(CURSOR_POINTER)
        self.theme_btn.setFont(make_ui_font(7.8, bold=True))
        self.theme_btn.setToolTip("切换纯白底色 / 暗色毛玻璃透明模式")
        self.theme_btn.clicked.connect(self._toggle_theme_mode)

        self.close_btn = QPushButton("×", self.header_bar)
        self.close_btn.setFixedSize(26, 24)
        self.close_btn.setCursor(CURSOR_POINTER)
        self.close_btn.setFont(make_ui_font(12, bold=True))
        self.close_btn.setToolTip("取消并退出 (Esc)")
        self.close_btn.clicked.connect(self._cancel_and_quit)

        header_lay.addWidget(self.title_badge)
        header_lay.addWidget(self.type_badge)
        header_lay.addWidget(self.priv_badge)
        header_lay.addWidget(self.cloud_badge)
        header_lay.addStretch(1)
        header_lay.addWidget(self.btn_mode_convert)
        header_lay.addWidget(self.theme_btn)
        header_lay.addWidget(self.close_btn)
        root_lay.addWidget(self.header_bar)

        # === Stacked Body: Page 0 (Create Shortcut) & Page 1 (User-Dependency Converter) ===
        self.body_stack = QStackedWidget(self.card)
        self.page_create = self._build_create_page()
        self.page_convert = self._build_converter_page()
        self.body_stack.addWidget(self.page_create)
        self.body_stack.addWidget(self.page_convert)
        root_lay.addWidget(self.body_stack, 1)

        outer.addWidget(self.card)
        self.setMinimumSize(570, 535)
        self.resize(610, 580)

    def _build_create_page(self) -> QWidget:
        page = QWidget(self.card)
        lay = QVBoxLayout(page)
        lay.setContentsMargins(0, 0, 0, 0)
        lay.setSpacing(9)

        # === Section 1: Target Path ===
        sec_target = self._make_section_box(page)
        t_lay = QVBoxLayout(sec_target)
        t_lay.setContentsMargins(11, 8, 11, 8)
        t_lay.setSpacing(5)

        t_top = QHBoxLayout()
        t_top.setSpacing(6)
        self.lbl_sec_target = QLabel("1. 目标文件 / 文件夹", sec_target)
        self.lbl_sec_target.setFont(make_ui_font(8.3, bold=True))

        self.btn_recapture = QPushButton("重抓当前窗口", sec_target)
        self.btn_recapture.setCursor(CURSOR_POINTER)
        self.btn_recapture.setFont(make_ui_font(7.8, bold=True))
        self.btn_recapture.setToolTip("从当前最顶层资源管理器窗口重新获取选中项")
        self.btn_recapture.clicked.connect(self._on_recapture_explorer)

        self.btn_browse_target = QPushButton("浏览目标...", sec_target)
        self.btn_browse_target.setCursor(CURSOR_POINTER)
        self.btn_browse_target.setFont(make_ui_font(7.8, bold=True))
        self.btn_browse_target.clicked.connect(self._on_browse_target)

        t_top.addWidget(self.lbl_sec_target)
        t_top.addStretch(1)
        t_top.addWidget(self.btn_recapture)
        t_top.addWidget(self.btn_browse_target)
        t_lay.addLayout(t_top)

        self.target_path_lbl = QLabel("", sec_target)
        self.target_path_lbl.setFont(make_ui_font(8.4, bold=False))
        self.target_path_lbl.setWordWrap(True)
        self.target_path_lbl.setTextInteractionFlags(
            Qt.TextInteractionFlag.TextSelectableByMouse
            if hasattr(Qt, "TextInteractionFlag")
            else Qt.TextSelectableByMouse
        )
        t_lay.addWidget(self.target_path_lbl)

        self.target_hint_lbl = QLabel("", sec_target)
        self.target_hint_lbl.setFont(make_ui_font(7.6, bold=False))
        self.target_hint_lbl.setWordWrap(True)
        self.target_hint_lbl.setVisible(False)
        t_lay.addWidget(self.target_hint_lbl)

        lay.addWidget(sec_target)

        # === Section 2: Shortcut Name ===
        sec_name = self._make_section_box(page)
        n_lay = QVBoxLayout(sec_name)
        n_lay.setContentsMargins(11, 8, 11, 8)
        n_lay.setSpacing(5)

        self.lbl_sec_name = QLabel("2. 快捷方式名称 (.lnk)", sec_name)
        self.lbl_sec_name.setFont(make_ui_font(8.3, bold=True))
        n_lay.addWidget(self.lbl_sec_name)

        self.name_input = QLineEdit(sec_name)
        self.name_input.setFont(make_ui_font(9.2, bold=True))
        self.name_input.setPlaceholderText("输入快捷方式名称 (Enter 立即创建)...")
        self.name_input.setClearButtonEnabled(True)
        self.name_input.textEdited.connect(self._on_name_edited)
        self.name_input.textChanged.connect(lambda _: self._update_icon_preview_and_policy())
        n_lay.addWidget(self.name_input)

        lay.addWidget(sec_name)

        # === Section 3: Fixed Destinations + Multi Custom Dirs ===
        sec_dest = self._make_section_box(page)
        d_lay = QVBoxLayout(sec_dest)
        d_lay.setContentsMargins(11, 8, 11, 8)
        d_lay.setSpacing(7)

        self.lbl_sec_dest = QLabel("3. 保存位置 (固定目录 + 多指定目录)", sec_dest)
        self.lbl_sec_dest.setFont(make_ui_font(8.3, bold=True))
        d_lay.addWidget(self.lbl_sec_dest)

        fixed_row = QHBoxLayout()
        fixed_row.setSpacing(12)

        self.chk_desktop = QCheckBox("桌面 (Desktop)", sec_dest)
        self.chk_desktop.setFont(make_ui_font(8.2, bold=False))
        self.chk_desktop.setCursor(CURSOR_POINTER)
        self.chk_desktop.stateChanged.connect(self._on_destination_changed)

        self.chk_start_menu = QCheckBox("开始菜单 (Start Menu)", sec_dest)
        self.chk_start_menu.setFont(make_ui_font(8.2, bold=False))
        self.chk_start_menu.setCursor(CURSOR_POINTER)
        self.chk_start_menu.stateChanged.connect(self._on_destination_changed)

        self.chk_hotkey_r = QCheckBox("Hotkey-R", sec_dest)
        self.chk_hotkey_r.setFont(make_ui_font(8.2, bold=True))
        self.chk_hotkey_r.setCursor(CURSOR_POINTER)
        self.chk_hotkey_r.setToolTip("保存到 <Hotkey-R>\\Z-Resources\\shortcuts")
        self.chk_hotkey_r.stateChanged.connect(self._on_hotkey_r_toggled)

        self.btn_locate_hotkey_r = QPushButton("定位", sec_dest)
        self.btn_locate_hotkey_r.setCursor(CURSOR_POINTER)
        self.btn_locate_hotkey_r.setFont(make_ui_font(7.5, bold=True))
        self.btn_locate_hotkey_r.setToolTip("自动重新探测或手动指定 Hotkey-R 根目录")
        self.btn_locate_hotkey_r.clicked.connect(self._on_locate_hotkey_r_clicked)

        fixed_row.addWidget(self.chk_desktop)
        fixed_row.addWidget(self.chk_start_menu)
        fixed_row.addWidget(self.chk_hotkey_r)
        fixed_row.addWidget(self.btn_locate_hotkey_r)
        fixed_row.addStretch(1)
        d_lay.addLayout(fixed_row)

        self.hotkey_r_path_lbl = QLabel("", sec_dest)
        self.hotkey_r_path_lbl.setFont(make_ui_font(7.5, bold=False))
        self.hotkey_r_path_lbl.setWordWrap(True)
        d_lay.addWidget(self.hotkey_r_path_lbl)

        add_dir_row = QHBoxLayout()
        add_dir_row.setSpacing(6)

        self.new_dir_input = QLineEdit(sec_dest)
        self.new_dir_input.setFont(make_ui_font(8.1, bold=False))
        self.new_dir_input.setPlaceholderText("输入新指定目录路径（支持直接新建多级目录），或点右侧按钮...")
        self.new_dir_input.setClearButtonEnabled(True)

        self.btn_create_add_dir = QPushButton("新建目录", sec_dest)
        self.btn_create_add_dir.setCursor(CURSOR_POINTER)
        self.btn_create_add_dir.setFont(make_ui_font(7.7, bold=True))
        self.btn_create_add_dir.setToolTip(
            "若输入框已填路径则直接创建该目录并加入列表；若为空则选择父目录后新建子文件夹"
        )
        self.btn_create_add_dir.clicked.connect(self._on_create_and_add_custom_dir)

        self.btn_browse_add_dir = QPushButton("添加目录...", sec_dest)
        self.btn_browse_add_dir.setCursor(CURSOR_POINTER)
        self.btn_browse_add_dir.setFont(make_ui_font(7.7, bold=True))
        self.btn_browse_add_dir.setToolTip("浏览并添加已有文件夹到指定目录列表")
        self.btn_browse_add_dir.clicked.connect(self._on_browse_and_add_custom_dir)

        add_dir_row.addWidget(self.new_dir_input, 1)
        add_dir_row.addWidget(self.btn_create_add_dir)
        add_dir_row.addWidget(self.btn_browse_add_dir)
        d_lay.addLayout(add_dir_row)

        self.custom_dirs_scroll = QScrollArea(sec_dest)
        self.custom_dirs_scroll.setObjectName("customDirsScroll")
        self.custom_dirs_scroll.setWidgetResizable(True)
        self.custom_dirs_scroll.setHorizontalScrollBarPolicy(SCROLL_OFF)
        self.custom_dirs_scroll.setMaximumHeight(92)
        self.custom_dirs_scroll.setVisible(False)

        self.custom_dirs_container = QWidget()
        self.custom_dirs_container.setObjectName("customDirsContainer")
        self.custom_dirs_list_lay = QVBoxLayout(self.custom_dirs_container)
        self.custom_dirs_list_lay.setContentsMargins(4, 3, 4, 3)
        self.custom_dirs_list_lay.setSpacing(3)
        self.custom_dirs_scroll.setWidget(self.custom_dirs_container)
        d_lay.addWidget(self.custom_dirs_scroll)

        lay.addWidget(sec_dest)

        # === Section 4: Icon Selection & Storage Policy Preview ===
        sec_icon = self._make_section_box(page)
        i_lay = QVBoxLayout(sec_icon)
        i_lay.setContentsMargins(11, 8, 11, 8)
        i_lay.setSpacing(6)

        self.lbl_sec_icon = QLabel("4. 快捷方式图标 (支持直接拖入 PNG / JPG / ICO，自动记忆上次目录)", sec_icon)
        self.lbl_sec_icon.setFont(make_ui_font(8.2, bold=True))
        i_lay.addWidget(self.lbl_sec_icon)

        preview_row = QHBoxLayout()
        preview_row.setSpacing(10)

        self.icon_preview_lbl = QLabel(sec_icon)
        self.icon_preview_lbl.setFixedSize(46, 46)
        self.icon_preview_lbl.setAlignment(ALIGN_CENTER)
        preview_row.addWidget(self.icon_preview_lbl)

        info_col = QVBoxLayout()
        info_col.setSpacing(4)

        self.icon_source_lbl = QLabel("当前图标: 系统默认关联图标", sec_icon)
        self.icon_source_lbl.setFont(make_ui_font(8.1, bold=True))
        self.icon_source_lbl.setWordWrap(True)

        icon_btn_row = QHBoxLayout()
        icon_btn_row.setSpacing(6)

        self.btn_pick_icon = QPushButton("选择自定义图片...", sec_icon)
        self.btn_pick_icon.setCursor(CURSOR_POINTER)
        self.btn_pick_icon.setFont(make_ui_font(7.8, bold=True))
        self.btn_pick_icon.clicked.connect(self._on_pick_custom_icon)

        self.btn_reset_icon = QPushButton("恢复默认图标", sec_icon)
        self.btn_reset_icon.setCursor(CURSOR_POINTER)
        self.btn_reset_icon.setFont(make_ui_font(7.8, bold=True))
        self.btn_reset_icon.clicked.connect(self._on_reset_custom_icon)

        icon_btn_row.addWidget(self.btn_pick_icon)
        icon_btn_row.addWidget(self.btn_reset_icon)
        icon_btn_row.addStretch(1)

        info_col.addWidget(self.icon_source_lbl)
        info_col.addLayout(icon_btn_row)
        preview_row.addLayout(info_col, 1)
        i_lay.addLayout(preview_row)

        self.storage_policy_lbl = QLabel("", sec_icon)
        self.storage_policy_lbl.setFont(make_ui_font(7.7, bold=True))
        self.storage_policy_lbl.setWordWrap(True)
        i_lay.addWidget(self.storage_policy_lbl)

        lay.addWidget(sec_icon)

        # === Feedback Banner ===
        self.feedback_lbl = QLabel("", page)
        self.feedback_lbl.setFont(make_ui_font(8.0, bold=True))
        self.feedback_lbl.setWordWrap(True)
        self.feedback_lbl.setVisible(False)
        lay.addWidget(self.feedback_lbl)

        # === Footer Actions ===
        footer = QHBoxLayout()
        footer.setSpacing(8)

        self.btn_cancel = QPushButton("取消 (Esc)", page)
        self.btn_cancel.setCursor(CURSOR_POINTER)
        self.btn_cancel.setFont(make_ui_font(8.3, bold=True))
        self.btn_cancel.clicked.connect(self._cancel_and_quit)

        self.btn_create = QPushButton("创建并复制快捷方式 (Enter)", page)
        self.btn_create.setCursor(CURSOR_POINTER)
        self.btn_create.setFont(make_ui_font(8.6, bold=True))
        self.btn_create.clicked.connect(self._on_create_clicked)

        footer.addWidget(self.btn_cancel)
        footer.addStretch(1)
        footer.addWidget(self.btn_create)
        lay.addLayout(footer)

        return page

    def _build_converter_page(self) -> QWidget:
        """Built-in view for stripping specific usernames (e.g. raymond) from existing .lnk files."""
        page = QWidget(self.card)
        lay = QVBoxLayout(page)
        lay.setContentsMargins(0, 0, 0, 0)
        lay.setSpacing(9)

        # === Converter Section 1: Source Path & Quick Presets ===
        sec_src = self._make_section_box(page)
        s_lay = QVBoxLayout(sec_src)
        s_lay.setContentsMargins(11, 8, 11, 8)
        s_lay.setSpacing(6)

        s_top = QHBoxLayout()
        s_top.setSpacing(6)
        self.lbl_conv_src = QLabel("1. 选择要转换的快捷方式 (.lnk 文件或文件夹)", sec_src)
        self.lbl_conv_src.setFont(make_ui_font(8.3, bold=True))
        s_top.addWidget(self.lbl_conv_src)
        s_top.addStretch(1)
        s_lay.addLayout(s_top)

        path_row = QHBoxLayout()
        path_row.setSpacing(6)
        self.conv_path_input = QLineEdit(sec_src)
        self.conv_path_input.setFont(make_ui_font(8.1, bold=False))
        self.conv_path_input.setPlaceholderText("输入或拖入 .lnk 文件 / 包含快捷方式的文件夹路径...")
        self.conv_path_input.setClearButtonEnabled(True)

        self.btn_conv_pick_file = QPushButton("选文件...", sec_src)
        self.btn_conv_pick_file.setCursor(CURSOR_POINTER)
        self.btn_conv_pick_file.setFont(make_ui_font(7.7, bold=True))
        self.btn_conv_pick_file.clicked.connect(self._on_conv_pick_file)

        self.btn_conv_pick_dir = QPushButton("选文件夹...", sec_src)
        self.btn_conv_pick_dir.setCursor(CURSOR_POINTER)
        self.btn_conv_pick_dir.setFont(make_ui_font(7.7, bold=True))
        self.btn_conv_pick_dir.clicked.connect(self._on_conv_pick_dir)

        path_row.addWidget(self.conv_path_input, 1)
        path_row.addWidget(self.btn_conv_pick_file)
        path_row.addWidget(self.btn_conv_pick_dir)
        s_lay.addLayout(path_row)

        preset_row = QHBoxLayout()
        preset_row.setSpacing(6)
        self.lbl_conv_quick = QLabel("快速填充:", sec_src)
        self.lbl_conv_quick.setFont(make_ui_font(7.7, bold=False))

        self.btn_conv_preset_hkr = QPushButton("Hotkey-R 快捷方式目录", sec_src)
        self.btn_conv_preset_hkr.setCursor(CURSOR_POINTER)
        self.btn_conv_preset_hkr.setFont(make_ui_font(7.6, bold=True))
        self.btn_conv_preset_hkr.clicked.connect(lambda: self._fill_and_scan_conv("hotkey_r"))

        self.btn_conv_preset_desk = QPushButton("当前桌面", sec_src)
        self.btn_conv_preset_desk.setCursor(CURSOR_POINTER)
        self.btn_conv_preset_desk.setFont(make_ui_font(7.6, bold=True))
        self.btn_conv_preset_desk.clicked.connect(lambda: self._fill_and_scan_conv("desktop"))

        self.btn_conv_preset_sm = QPushButton("开始菜单", sec_src)
        self.btn_conv_preset_sm.setCursor(CURSOR_POINTER)
        self.btn_conv_preset_sm.setFont(make_ui_font(7.6, bold=True))
        self.btn_conv_preset_sm.clicked.connect(lambda: self._fill_and_scan_conv("start_menu"))

        preset_row.addWidget(self.lbl_conv_quick)
        preset_row.addWidget(self.btn_conv_preset_hkr)
        preset_row.addWidget(self.btn_conv_preset_desk)
        preset_row.addWidget(self.btn_conv_preset_sm)
        preset_row.addStretch(1)
        s_lay.addLayout(preset_row)

        lay.addWidget(sec_src)

        # === Converter Section 2: Username Filter & Options ===
        sec_opt = self._make_section_box(page)
        o_lay = QVBoxLayout(sec_opt)
        o_lay.setContentsMargins(11, 8, 11, 8)
        o_lay.setSpacing(6)

        self.lbl_conv_opt = QLabel("2. 要剥离的用户名与转换选项", sec_opt)
        self.lbl_conv_opt.setFont(make_ui_font(8.3, bold=True))
        o_lay.addWidget(self.lbl_conv_opt)

        opt_row = QHBoxLayout()
        opt_row.setSpacing(8)

        self.lbl_conv_user = QLabel("用户名:", sec_opt)
        self.lbl_conv_user.setFont(make_ui_font(8.1, bold=True))

        self.conv_username_input = QLineEdit(sec_opt)
        self.conv_username_input.setFont(make_ui_font(8.3, bold=True))
        self.conv_username_input.setFixedWidth(145)
        try:
            default_user = getpass.getuser()
        except Exception:
            default_user = os.environ.get("USERNAME", "")
        self.conv_username_input.setText(default_user)
        self.conv_username_input.setPlaceholderText("留空=匹配任意用户名")
        self.conv_username_input.setToolTip(
            "填写要替换的系统用户名（如 raymond）；若留空，则自动匹配任意 \\Users\\<用户名>\\"
        )

        self.chk_conv_recursive = QCheckBox("包含子文件夹", sec_opt)
        self.chk_conv_recursive.setFont(make_ui_font(8.0, bold=False))
        self.chk_conv_recursive.setChecked(True)
        self.chk_conv_recursive.setCursor(CURSOR_POINTER)

        self.chk_conv_backup = QCheckBox("保留 .bak 备份", sec_opt)
        self.chk_conv_backup.setFont(make_ui_font(8.0, bold=False))
        self.chk_conv_backup.setChecked(True)
        self.chk_conv_backup.setCursor(CURSOR_POINTER)

        self.btn_conv_scan = QPushButton("扫描检测", sec_opt)
        self.btn_conv_scan.setCursor(CURSOR_POINTER)
        self.btn_conv_scan.setFont(make_ui_font(7.9, bold=True))
        self.btn_conv_scan.clicked.connect(self._on_conv_scan_clicked)

        opt_row.addWidget(self.lbl_conv_user)
        opt_row.addWidget(self.conv_username_input)
        opt_row.addWidget(self.chk_conv_recursive)
        opt_row.addWidget(self.chk_conv_backup)
        opt_row.addStretch(1)
        opt_row.addWidget(self.btn_conv_scan)
        o_lay.addLayout(opt_row)

        lay.addWidget(sec_opt)

        # === Converter Section 3: Scan Preview List ===
        sec_list = self._make_section_box(page)
        l_lay = QVBoxLayout(sec_list)
        l_lay.setContentsMargins(11, 8, 11, 8)
        l_lay.setSpacing(6)

        l_top = QHBoxLayout()
        l_top.setSpacing(6)
        self.lbl_conv_list = QLabel("3. 待转换快捷方式预览 (0 项)", sec_list)
        self.lbl_conv_list.setFont(make_ui_font(8.3, bold=True))

        self.btn_conv_select_all = QPushButton("全选 / 反选", sec_list)
        self.btn_conv_select_all.setCursor(CURSOR_POINTER)
        self.btn_conv_select_all.setFont(make_ui_font(7.6, bold=True))
        self.btn_conv_select_all.clicked.connect(self._on_conv_toggle_all)

        l_top.addWidget(self.lbl_conv_list)
        l_top.addStretch(1)
        l_top.addWidget(self.btn_conv_select_all)
        l_lay.addLayout(l_top)

        self.conv_scroll = QScrollArea(sec_list)
        self.conv_scroll.setObjectName("convScrollArea")
        self.conv_scroll.setWidgetResizable(True)
        self.conv_scroll.setHorizontalScrollBarPolicy(SCROLL_OFF)

        self.conv_list_container = QWidget()
        self.conv_list_container.setObjectName("convListContainer")
        self.conv_list_lay = QVBoxLayout(self.conv_list_container)
        self.conv_list_lay.setContentsMargins(6, 5, 6, 5)
        self.conv_list_lay.setSpacing(5)
        self.conv_scroll.setWidget(self.conv_list_container)
        l_lay.addWidget(self.conv_scroll, 1)

        lay.addWidget(sec_list, 1)

        # === Converter Feedback Banner ===
        self.conv_feedback_lbl = QLabel("", page)
        self.conv_feedback_lbl.setFont(make_ui_font(8.0, bold=True))
        self.conv_feedback_lbl.setWordWrap(True)
        self.conv_feedback_lbl.setVisible(False)
        lay.addWidget(self.conv_feedback_lbl)

        # === Converter Footer Actions ===
        c_footer = QHBoxLayout()
        c_footer.setSpacing(8)

        self.btn_conv_back = QPushButton("← 返回创建面板", page)
        self.btn_conv_back.setCursor(CURSOR_POINTER)
        self.btn_conv_back.setFont(make_ui_font(8.2, bold=True))
        self.btn_conv_back.clicked.connect(lambda: self._switch_page(0))

        self.btn_conv_execute = QPushButton("一键转换为通用快捷方式", page)
        self.btn_conv_execute.setCursor(CURSOR_POINTER)
        self.btn_conv_execute.setFont(make_ui_font(8.5, bold=True))
        self.btn_conv_execute.clicked.connect(self._on_conv_execute_clicked)

        c_footer.addWidget(self.btn_conv_back)
        c_footer.addStretch(1)
        c_footer.addWidget(self.btn_conv_execute)
        lay.addLayout(c_footer)

        return page

    def _make_section_box(self, parent: QWidget) -> QFrame:
        box = QFrame(parent)
        box.setObjectName("sectionBox")
        return box

    def _switch_page(self, index: int):
        self.body_stack.setCurrentIndex(index)
        if index == 1:
            self.btn_mode_convert.setText("返回创建")
            if not self.conv_path_input.text().strip():
                if self.hotkey_r_root:
                    self.conv_path_input.setText(str(get_hotkey_r_shortcuts_dir(self.hotkey_r_root)))
                elif self._desktop_dir:
                    self.conv_path_input.setText(self._desktop_dir)
                self._on_conv_scan_clicked()
        else:
            self.btn_mode_convert.setText("转换旧快捷方式")

    def _toggle_converter_view(self):
        next_idx = 0 if self.body_stack.currentIndex() == 1 else 1
        self._switch_page(next_idx)

    def _cancel_and_quit(self):
        self.hide()
        QApplication.instance().quit()

    def closeEvent(self, event):
        if not self._is_completing:
            QApplication.instance().quit()
        super().closeEvent(event)

    # --------------------------------------------------------------------------
    # Converter Page Logic
    # --------------------------------------------------------------------------
    def _fill_and_scan_conv(self, preset: str):
        if preset == "hotkey_r":
            if self.hotkey_r_root:
                self.conv_path_input.setText(str(get_hotkey_r_shortcuts_dir(self.hotkey_r_root)))
            else:
                self._show_conv_feedback("未自动定位到 Hotkey-R 目录。", is_error=True)
                return
        elif preset == "desktop" and self._desktop_dir:
            self.conv_path_input.setText(self._desktop_dir)
        elif preset == "start_menu" and self._start_menu_dir:
            self.conv_path_input.setText(self._start_menu_dir)
        self._on_conv_scan_clicked()

    def _on_conv_pick_file(self):
        init_dir = self._desktop_dir or str(Path.home())
        picked, _ = QFileDialog.getOpenFileName(
            self, "选择要转换的快捷方式 (.lnk)", init_dir, "快捷方式 (*.lnk);;所有文件 (*.*)"
        )
        if picked:
            self.conv_path_input.setText(os.path.normpath(picked))
            self._on_conv_scan_clicked()

    def _on_conv_pick_dir(self):
        init_dir = self._desktop_dir or str(Path.home())
        picked = QFileDialog.getExistingDirectory(self, "选择包含快捷方式的文件夹", init_dir)
        if picked:
            self.conv_path_input.setText(os.path.normpath(picked))
            self._on_conv_scan_clicked()

    def _on_conv_scan_clicked(self):
        self.conv_feedback_lbl.setVisible(False)
        raw_path = self.conv_path_input.text().strip("\"' ")
        if not raw_path or not os.path.exists(raw_path):
            self._show_conv_feedback("请输入或选择有效的 .lnk 文件或文件夹路径。", is_error=True)
            return

        target_user = self.conv_username_input.text().strip()
        recursive = self.chk_conv_recursive.isChecked()
        self._scanned_inspections = scan_shortcuts_for_user_dependency(
            scan_path=raw_path,
            target_username=target_user or None,
            recursive=recursive,
        )
        self._rebuild_conv_preview_list()

        if not self._scanned_inspections:
            u_desc = f"用户名 [{target_user}]" if target_user else "任何特定用户名"
            self._show_conv_feedback(f"扫描完成：未发现依赖{u_desc}的快捷方式。", is_error=False)

    def _rebuild_conv_preview_list(self):
        while self.conv_list_lay.count():
            child = self.conv_list_lay.takeAt(0)
            if child.widget():
                child.widget().deleteLater()
        self._conv_row_checks.clear()

        total = len(self._scanned_inspections)
        self.lbl_conv_list.setText(f"3. 待转换快捷方式预览 ({total} 项)")

        is_dark = self.cfg.transparency > 0
        title_fg = "#F4F4F5" if is_dark else PALETTE_BLACK
        detail_fg = PALETTE_ORANGE_LIGHT if is_dark else PALETTE_ORANGE

        for item in self._scanned_inspections:
            box = QWidget(self.conv_list_container)
            b_lay = QVBoxLayout(box)
            b_lay.setContentsMargins(2, 2, 2, 4)
            b_lay.setSpacing(2)

            users_tag = ", ".join(item.matched_usernames)
            chk = QCheckBox(f"{item.lnk_name}  [依赖用户: {users_tag}]", box)
            chk.setChecked(True)
            chk.setFont(make_ui_font(8.1, bold=True))
            chk.setCursor(CURSOR_POINTER)
            chk.setToolTip(item.lnk_path)
            chk.setStyleSheet(f"{FONT_STYLE_BASE} color: {title_fg}; background: transparent;")
            b_lay.addWidget(chk)
            self._conv_row_checks.append(chk)

            for chg in item.change_summary:
                d_lbl = QLabel(f"   • {chg}", box)
                d_lbl.setFont(make_ui_font(7.4, bold=False))
                d_lbl.setWordWrap(True)
                d_lbl.setStyleSheet(f"{FONT_STYLE_BASE} color: {detail_fg}; background: transparent;")
                b_lay.addWidget(d_lbl)

            self.conv_list_lay.addWidget(box)

        self.conv_list_lay.addStretch(1)

    def _on_conv_toggle_all(self):
        if not self._conv_row_checks:
            return
        any_unchecked = any(not c.isChecked() for c in self._conv_row_checks)
        for c in self._conv_row_checks:
            c.setChecked(any_unchecked)

    def _on_conv_execute_clicked(self):
        self.conv_feedback_lbl.setVisible(False)
        selected_items: List[ShortcutInspection] = []
        for chk, item in zip(self._conv_row_checks, self._scanned_inspections):
            if chk.isChecked():
                selected_items.append(item)

        if not selected_items:
            self._show_conv_feedback("请先扫描并勾选至少一个待转换的快捷方式。", is_error=True)
            return

        create_bak = self.chk_conv_backup.isChecked()
        ok_count = 0
        errors: List[str] = []

        for item in selected_items:
            ok, msg = apply_shortcut_conversion(item, create_backup=create_bak)
            if ok:
                ok_count += 1
            else:
                errors.append(msg)

        # Re-scan to refresh remaining list
        self._on_conv_scan_clicked()

        if errors:
            self._show_conv_feedback(
                f"成功转换 {ok_count} 项，失败 {len(errors)} 项: {errors[0]}", is_error=True
            )
        else:
            bak_note = "（已保留 .bak 备份）" if create_bak else ""
            done_msg = f"已成功将 {ok_count} 个快捷方式转换为不依赖特定用户名的通用格式{bak_note}！"
            self._show_conv_feedback(done_msg, is_error=False)
            send_companion_toast(f"已转换 {ok_count} 个通用快捷方式", duration=1800, tip_type="success")

    def _show_conv_feedback(self, msg: str, is_error: bool = True):
        self.conv_feedback_lbl.setText(msg)
        self.conv_feedback_lbl.setStyleSheet(
            f"{FONT_STYLE_BASE} color: {PALETTE_ROSE if is_error else PALETTE_ORANGE}; "
            f"background: transparent; padding: 2px 4px;"
        )
        self.conv_feedback_lbl.setVisible(True)

    # --------------------------------------------------------------------------
    # State, Config & Multi-Custom-Dir Synchronization
    # --------------------------------------------------------------------------
    def _load_config_into_ui(self):
        self.chk_desktop.blockSignals(True)
        self.chk_start_menu.blockSignals(True)
        self.chk_hotkey_r.blockSignals(True)

        self.chk_desktop.setChecked(self.cfg.save_desktop)
        self.chk_start_menu.setChecked(self.cfg.save_start_menu)
        self.chk_hotkey_r.setChecked(self.cfg.save_hotkey_r)

        self.chk_desktop.blockSignals(False)
        self.chk_start_menu.blockSignals(False)
        self.chk_hotkey_r.blockSignals(False)

        self._update_hotkey_r_label()
        self._rebuild_custom_dirs_list()

    def _persist_current_config(self):
        self.cfg.save_desktop = self.chk_desktop.isChecked()
        self.cfg.save_start_menu = self.chk_start_menu.isChecked()
        self.cfg.save_hotkey_r = self.chk_hotkey_r.isChecked()
        self.cfg.hotkey_r_custom_root = str(self.hotkey_r_root) if self.hotkey_r_root else ""
        save_app_config(self.cfg)

    def _update_hotkey_r_label(self):
        if self.hotkey_r_root:
            sc_dir = get_hotkey_r_shortcuts_dir(self.hotkey_r_root)
            self.hotkey_r_path_lbl.setText(f"Hotkey-R 固定路径: {sc_dir}")
        else:
            self.hotkey_r_path_lbl.setText("Hotkey-R 固定路径: 未自动检测到，请点击 [定位] 手动指定")

    def _rebuild_custom_dirs_list(self):
        while self.custom_dirs_list_lay.count():
            child = self.custom_dirs_list_lay.takeAt(0)
            if child.widget():
                child.widget().deleteLater()

        if not self.cfg.custom_dirs:
            self.custom_dirs_scroll.setVisible(False)
            return

        self.custom_dirs_scroll.setVisible(True)
        is_dark = self.cfg.transparency > 0
        row_fg = "#F4F4F5" if is_dark else PALETTE_BLACK
        del_fg = PALETTE_ROSE_LIGHT if is_dark else PALETTE_ROSE

        for idx, entry in enumerate(self.cfg.custom_dirs):
            row_w = QWidget(self.custom_dirs_container)
            row_lay = QHBoxLayout(row_w)
            row_lay.setContentsMargins(2, 1, 2, 1)
            row_lay.setSpacing(6)

            chk = QCheckBox(entry.path, row_w)
            chk.setChecked(entry.enabled)
            chk.setFont(make_ui_font(7.9, bold=False))
            chk.setCursor(CURSOR_POINTER)
            chk.setToolTip(entry.path)
            chk.setStyleSheet(f"{FONT_STYLE_BASE} color: {row_fg}; background: transparent;")
            chk.stateChanged.connect(
                lambda state, i=idx: self._on_custom_dir_entry_toggled(i, bool(state))
            )

            btn_del = QPushButton("×", row_w)
            btn_del.setFixedSize(20, 20)
            btn_del.setCursor(CURSOR_POINTER)
            btn_del.setFont(make_ui_font(9.5, bold=True))
            btn_del.setToolTip("从指定目录列表中移除")
            btn_del.setStyleSheet(f"""
                QPushButton {{
                    {FONT_STYLE_BASE}
                    background: transparent;
                    color: {del_fg};
                    border: none;
                    border-radius: 4px;
                }}
                QPushButton:hover {{
                    background-color: rgba(225, 29, 72, 34);
                }}
            """)
            btn_del.clicked.connect(lambda _=False, i=idx: self._on_remove_custom_dir(i))

            row_lay.addWidget(chk, 1)
            row_lay.addWidget(btn_del)
            self.custom_dirs_list_lay.addWidget(row_w)

        visible_rows = min(3, len(self.cfg.custom_dirs))
        self.custom_dirs_scroll.setFixedHeight(visible_rows * 26 + 10)

    def _add_or_enable_custom_dir(self, dir_path: str):
        norm_p = os.path.normpath(dir_path.strip())
        if not norm_p:
            return
        key = os.path.normcase(os.path.abspath(norm_p))
        for entry in self.cfg.custom_dirs:
            if os.path.normcase(os.path.abspath(entry.path)) == key:
                entry.path = norm_p
                entry.enabled = True
                self._persist_current_config()
                self._rebuild_custom_dirs_list()
                self._update_icon_preview_and_policy()
                return

        self.cfg.custom_dirs.append(CustomDirEntry(path=norm_p, enabled=True))
        self._persist_current_config()
        self._rebuild_custom_dirs_list()
        self._update_icon_preview_and_policy()

    def _on_custom_dir_entry_toggled(self, index: int, enabled: bool):
        if 0 <= index < len(self.cfg.custom_dirs):
            self.cfg.custom_dirs[index].enabled = enabled
            self._persist_current_config()
            self._clear_feedback()
            self._update_icon_preview_and_policy()

    def _on_remove_custom_dir(self, index: int):
        if 0 <= index < len(self.cfg.custom_dirs):
            self.cfg.custom_dirs.pop(index)
            self._persist_current_config()
            self._rebuild_custom_dirs_list()
            self._clear_feedback()
            self._update_icon_preview_and_policy()

    def _sync_target_state(self, reset_name: bool = False):
        if self.target_path:
            self.target_path_lbl.setText(self.target_path)
            self.target_path_lbl.setToolTip(self.target_path)
            self.type_badge.setText("FOLDER" if self.is_dir else "FILE")
            self.cloud_badge.setVisible(is_virtual_or_cloud_path(self.target_path))

            if reset_name or not self._user_edited_name:
                default_name = get_safe_base_name(self.target_path, is_dir=self.is_dir)
                self.name_input.setText(default_name)
                self._user_edited_name = False
        else:
            self.target_path_lbl.setText("未检测到活动目标 — 请点击上方 [浏览目标...] 或直接将文件拖入此窗口")
            self.type_badge.setText("NONE")
            self.cloud_badge.setVisible(False)

        if self.target_info_msg:
            self.target_hint_lbl.setText(self.target_info_msg)
            self.target_hint_lbl.setVisible(True)
        else:
            self.target_hint_lbl.setVisible(False)

        hints = [self.cfg.hotkey_r_custom_root, self.target_path, *(d.path for d in self.cfg.custom_dirs)]
        self.hotkey_r_root = self._resolve_hotkey_r_root(hints)
        self._update_hotkey_r_label()
        self._update_icon_preview_and_policy()

    def _collect_active_save_dirs(self) -> List[str]:
        dirs: List[str] = []
        if self.chk_desktop.isChecked() and self._desktop_dir:
            dirs.append(self._desktop_dir)
        if self.chk_start_menu.isChecked() and self._start_menu_dir:
            dirs.append(self._start_menu_dir)
        if self.chk_hotkey_r.isChecked() and self.hotkey_r_root:
            dirs.append(str(get_hotkey_r_shortcuts_dir(self.hotkey_r_root)))
        for entry in self.cfg.custom_dirs:
            if entry.enabled and entry.path.strip():
                dirs.append(entry.path.strip())
        return dirs

    def _update_icon_preview_and_policy(self):
        png_bytes: Optional[bytes] = None
        if self.custom_image_path and os.path.isfile(self.custom_image_path):
            png_bytes = extract_icon_png_bytes(self.custom_image_path, 0, size=40)
            self.icon_source_lbl.setText(f"自定义图片: {os.path.basename(self.custom_image_path)}")
            self.btn_reset_icon.setEnabled(True)
        else:
            if self.target_path:
                ico_path, ico_idx = resolve_default_icon(self.target_path, is_dir=self.is_dir)
                png_bytes = extract_icon_png_bytes(ico_path, ico_idx, size=40)
            self.icon_source_lbl.setText("当前图标: 系统默认关联图标")
            self.btn_reset_icon.setEnabled(False)

        if png_bytes:
            pm = QPixmap()
            if pm.loadFromData(png_bytes, "PNG"):
                self.icon_preview_lbl.setPixmap(pm)
            else:
                self.icon_preview_lbl.clear()
        else:
            self.icon_preview_lbl.clear()

        is_dark = self.cfg.transparency > 0
        if not self.custom_image_path:
            self.storage_policy_lbl.setText("存储策略: 使用系统默认图标 (自动使用便携环境变量，兼容所有用户)")
            pill_bg = "rgba(255, 255, 255, 16)" if is_dark else "rgba(24, 24, 27, 12)"
            pill_fg = "#A1A1AA" if is_dark else PALETTE_BLACK_SUB
        else:
            save_dirs = self._collect_active_save_dirs()
            hints = [self.cfg.hotkey_r_custom_root, self.target_path, *save_dirs]
            hk_root = self._resolve_hotkey_r_root(hints)
            self.hotkey_r_root = hk_root
            if hk_root and should_use_hotkey_r_icon_cache(self.target_path, save_dirs, hk_root):
                self.storage_policy_lbl.setText(
                    "存储策略: Hotkey-R 项目独立 .ico → %USERPROFILE%\\...\\shortcuts-icon"
                )
                pill_bg = "rgba(251, 146, 60, 30)" if is_dark else "rgba(194, 65, 12, 22)"
                pill_fg = PALETTE_ORANGE_LIGHT if is_dark else PALETTE_ORANGE
            else:
                self.storage_policy_lbl.setText(
                    "存储策略: 模仿系统单文件资源库 → %LOCALAPPDATA%\\ShortcutCreator\\IconLibrary.dll"
                )
                pill_bg = "rgba(244, 63, 94, 30)" if is_dark else "rgba(225, 29, 72, 20)"
                pill_fg = PALETTE_ROSE_LIGHT if is_dark else PALETTE_ROSE

        self.storage_policy_lbl.setStyleSheet(
            f"{FONT_STYLE_BASE} background-color: {pill_bg}; color: {pill_fg}; "
            f"border-radius: 6px; padding: 5px 8px;"
        )

    # --------------------------------------------------------------------------
    # Event Handlers (Create Page)
    # --------------------------------------------------------------------------
    def _on_name_edited(self, _text: str):
        self._user_edited_name = True
        self._clear_feedback()

    def _on_destination_changed(self):
        self._clear_feedback()
        self._persist_current_config()
        self._update_icon_preview_and_policy()

    def _on_hotkey_r_toggled(self):
        self._clear_feedback()
        if self.chk_hotkey_r.isChecked() and not self.hotkey_r_root:
            self._on_locate_hotkey_r_clicked()
        self._persist_current_config()
        self._update_icon_preview_and_policy()

    def _on_locate_hotkey_r_clicked(self):
        self._clear_feedback()
        found = find_hotkey_r_root(
            [self.target_path, *(d.path for d in self.cfg.custom_dirs)]
        )
        if not found:
            picked = QFileDialog.getExistingDirectory(
                self, "手动选择 Hotkey-R 项目根目录", str(Path.home())
            )
            if picked and os.path.isdir(picked):
                found = Path(picked).resolve()

        if found:
            self.hotkey_r_root = found
            self.cfg.hotkey_r_custom_root = str(found)
            self.chk_hotkey_r.setChecked(True)
            self._update_hotkey_r_label()
            self._persist_current_config()
            self._update_icon_preview_and_policy()
            self._show_feedback(f"已绑定 Hotkey-R 目录: {found}", is_error=False)
        else:
            self.chk_hotkey_r.setChecked(False)
            self._update_hotkey_r_label()
            self._show_feedback("未找到 Hotkey-R 目录。", is_error=True)

    def _on_create_and_add_custom_dir(self):
        self._clear_feedback()
        raw_text = self.new_dir_input.text().strip("\"' ")

        if raw_text:
            expanded = os.path.expandvars(os.path.expanduser(raw_text))
            if not os.path.isabs(expanded):
                base_anchor = (
                    str(get_hotkey_r_shortcuts_dir(self.hotkey_r_root))
                    if self.hotkey_r_root
                    else (self._desktop_dir or str(Path.home()))
                )
                target_new_dir = os.path.normpath(os.path.join(base_anchor, expanded))
            else:
                target_new_dir = os.path.normpath(expanded)
        else:
            start_parent = (
                self.cfg.custom_dirs[-1].path
                if (self.cfg.custom_dirs and os.path.isdir(self.cfg.custom_dirs[-1].path))
                else (
                    str(get_hotkey_r_shortcuts_dir(self.hotkey_r_root))
                    if self.hotkey_r_root
                    else (self._desktop_dir or str(Path.home()))
                )
            )
            parent_dir = QFileDialog.getExistingDirectory(
                self, "1/2 选择新建目录所在的父文件夹", start_parent
            )
            if not parent_dir:
                return

            folder_name, ok = QInputDialog.getText(
                self,
                "2/2 新建指定目录",
                f"父目录: {parent_dir}\n请输入新文件夹名称:",
            )
            if not ok or not folder_name.strip():
                return

            clean_sub = folder_name.strip().strip("\\/")
            target_new_dir = os.path.normpath(os.path.join(parent_dir, clean_sub))

        try:
            os.makedirs(target_new_dir, exist_ok=True)
        except Exception as exc:
            self._show_feedback(f"创建目录失败 ({exc})", is_error=True)
            return

        self.new_dir_input.clear()
        self._add_or_enable_custom_dir(target_new_dir)
        self._show_feedback(f"已新建并添加目录: {target_new_dir}", is_error=False)

    def _on_browse_and_add_custom_dir(self):
        self._clear_feedback()
        init_dir = (
            self.cfg.custom_dirs[-1].path
            if (self.cfg.custom_dirs and os.path.isdir(self.cfg.custom_dirs[-1].path))
            else (self._desktop_dir or str(Path.home()))
        )
        picked = QFileDialog.getExistingDirectory(self, "添加指定保存目录", init_dir)
        if picked:
            self._add_or_enable_custom_dir(picked)

    def _on_recapture_explorer(self):
        self._clear_feedback()
        path, is_dir = get_active_explorer_path()
        if path:
            self.target_path = path
            self.is_dir = is_dir
            self.target_info_msg = "已从当前最顶层资源管理器窗口更新目标。"
            self._sync_target_state(reset_name=True)
        else:
            self._show_feedback("未检测到打开的资源管理器窗口或选中项。", is_error=True)

    def _on_browse_target(self):
        self._clear_feedback()
        menu = QMenu(self)
        menu.setFont(make_ui_font(8.5, bold=False))
        act_file = menu.addAction("选择目标文件...")
        act_folder = menu.addAction("选择目标文件夹...")
        chosen = menu.exec(QCursor.pos())
        if not chosen:
            return

        init_dir = (
            self.target_path
            if (self.target_path and self.is_dir and os.path.exists(self.target_path))
            else (os.path.dirname(self.target_path) if self.target_path else str(Path.home()))
        )

        if chosen == act_file:
            picked, _ = QFileDialog.getOpenFileName(self, "选择快捷方式目标文件", init_dir, "所有文件 (*.*)")
            if picked:
                resolved, is_d, msg = resolve_target_path(picked)
                if resolved:
                    self.target_path = resolved
                    self.is_dir = is_d
                    self.target_info_msg = msg or ""
                    self._sync_target_state(reset_name=True)
        elif chosen == act_folder:
            picked = QFileDialog.getExistingDirectory(self, "选择快捷方式目标文件夹", init_dir)
            if picked:
                resolved, _, msg = resolve_target_path(picked)
                if resolved:
                    self.target_path = resolved
                    self.is_dir = True
                    self.target_info_msg = msg or ""
                    self._sync_target_state(reset_name=True)

    def _get_initial_icon_dialog_dir(self) -> str:
        if self.cfg.last_icon_dir and os.path.isdir(self.cfg.last_icon_dir):
            return self.cfg.last_icon_dir
        if self.custom_image_path and os.path.isfile(self.custom_image_path):
            parent = os.path.dirname(self.custom_image_path)
            if os.path.isdir(parent):
                return parent
        if self.target_path:
            cand = self.target_path if self.is_dir else os.path.dirname(self.target_path)
            if cand and os.path.isdir(cand):
                return cand
        return str(Path.home())

    def _on_pick_custom_icon(self):
        self._clear_feedback()
        init_dir = self._get_initial_icon_dialog_dir()
        picked, _ = QFileDialog.getOpenFileName(
            self,
            "选择快捷方式图标图片",
            init_dir,
            "图像文件 (*.ico *.png *.jpg *.jpeg *.bmp *.webp);;所有文件 (*.*)",
        )
        if picked and os.path.isfile(picked):
            norm_picked = os.path.normpath(picked)
            self.custom_image_path = norm_picked
            self.cfg.last_icon_dir = os.path.dirname(norm_picked)
            self._persist_current_config()
            self._update_icon_preview_and_policy()

    def _on_reset_custom_icon(self):
        self._clear_feedback()
        self.custom_image_path = None
        self._update_icon_preview_and_policy()

    def _on_create_clicked(self):
        self._clear_feedback()
        if not self.target_path:
            self._show_feedback("请先选择有效的目标文件或文件夹。", is_error=True)
            return

        shortcut_name = self.name_input.text().strip()
        if not shortcut_name:
            shortcut_name = get_safe_base_name(self.target_path, is_dir=self.is_dir)

        destinations: List[Tuple[str, str, bool]] = []
        if self.chk_desktop.isChecked() and self._desktop_dir:
            destinations.append(("桌面", self._desktop_dir, False))
        if self.chk_start_menu.isChecked() and self._start_menu_dir:
            destinations.append(("开始菜单", self._start_menu_dir, True))
        if self.chk_hotkey_r.isChecked():
            if not self.hotkey_r_root:
                self._show_feedback("已勾选 [Hotkey-R]，但未定位到项目目录，请先点击 [定位]。", is_error=True)
                return
            destinations.append(("Hotkey-R", str(get_hotkey_r_shortcuts_dir(self.hotkey_r_root)), False))

        for entry in self.cfg.custom_dirs:
            if entry.enabled and entry.path.strip():
                destinations.append(("指定目录", os.path.normpath(entry.path.strip()), False))

        if not destinations:
            self._show_feedback("请至少勾选一个保存位置（桌面 / 开始菜单 / Hotkey-R / 指定目录）。", is_error=True)
            return

        self._persist_current_config()

        try:
            created_paths, errors, storage_mode = create_shortcuts_in_destinations(
                target_path=self.target_path,
                shortcut_name=shortcut_name,
                destinations=destinations,
                is_dir=self.is_dir,
                custom_image_path=self.custom_image_path,
                hotkey_r_root=self.hotkey_r_root,
            )
        except Exception as exc:
            self._show_feedback(f"创建过程发生异常: {exc}", is_error=True)
            return

        if not created_paths:
            err_detail = "; ".join(errors) if errors else "未能生成任何快捷方式"
            self._show_feedback(err_detail, is_error=True)
            return

        copy_files_to_clipboard(created_paths)

        summary_lines = [
            f"[{os.path.basename(os.path.dirname(p))}] {os.path.basename(p)}"
            for p in created_paths
        ]
        toast_msg = f"已创建并复制: {os.path.basename(created_paths[0])} ({len(created_paths)} 处)"
        companion_ok = send_companion_toast(toast_msg, duration=1800, tip_type="success")

        self._is_completing = True
        self.hide()

        if companion_ok:
            QTimer.singleShot(120, QApplication.instance().quit)
        else:
            self._fallback_toast = FallbackToastPopup(
                title=f"已创建并复制到剪贴板 ({len(created_paths)} 项)",
                items=summary_lines,
                storage_note=storage_mode,
                on_finished=QApplication.instance().quit,
            )
            self._fallback_toast.show()

    def _show_feedback(self, msg: str, is_error: bool = True):
        self.feedback_lbl.setText(msg)
        self.feedback_lbl.setStyleSheet(
            f"{FONT_STYLE_BASE} color: {PALETTE_ROSE if is_error else PALETTE_ORANGE}; "
            f"background: transparent; padding: 2px 4px;"
        )
        self.feedback_lbl.setVisible(True)

    def _clear_feedback(self):
        self.feedback_lbl.setVisible(False)

    # --------------------------------------------------------------------------
    # Drag & Drop Support (Supports Images, Targets, and .lnk Files for Conversion)
    # --------------------------------------------------------------------------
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

        ext = os.path.splitext(local_path)[1].lower()
        if ext == ".lnk" and os.path.isfile(local_path):
            self._switch_page(1)
            self.conv_path_input.setText(os.path.normpath(local_path))
            self._on_conv_scan_clicked()
            return

        if self.body_stack.currentIndex() == 1:
            self.conv_path_input.setText(os.path.normpath(local_path))
            self._on_conv_scan_clicked()
            return

        if ext in IMAGE_EXTS and os.path.isfile(local_path) and self.target_path:
            norm_picked = os.path.normpath(local_path)
            self.custom_image_path = norm_picked
            self.cfg.last_icon_dir = os.path.dirname(norm_picked)
            self._persist_current_config()
            self._clear_feedback()
            self._update_icon_preview_and_policy()
        else:
            resolved, is_d, msg = resolve_target_path(local_path)
            if resolved:
                self.target_path = resolved
                self.is_dir = is_d
                self.target_info_msg = msg or ""
                self._clear_feedback()
                self._sync_target_state(reset_name=True)

    # --------------------------------------------------------------------------
    # Theme & Styling
    # --------------------------------------------------------------------------
    def _toggle_theme_mode(self):
        new_t = 25 if self.cfg.transparency == 0 else 0
        self.cfg.transparency = clamp_transparency(new_t)
        self._persist_current_config()
        self._apply_theme(self.cfg.transparency)
        self._rebuild_custom_dirs_list()
        self._rebuild_conv_preview_list()
        self._update_icon_preview_and_policy()

    def _apply_theme(self, transparency: int):
        t = clamp_transparency(transparency)
        is_dark = t > 0
        opacity_pct = 100 - t

        if not is_dark:
            self.shadow_effect.setEnabled(True)
            self.card.setStyleSheet(f"""
                QWidget#mainCard {{
                    {FONT_STYLE_BASE}
                    background-color: #FFFFFF;
                    border: 1px solid #E4E4E7;
                    border-radius: 12px;
                }}
            """)
            sec_bg = "#FAFAFA"
            sec_bd = "1px solid #E4E4E7"
            text_fg = PALETTE_BLACK
            sub_fg = PALETTE_BLACK_SUB
            ctrl_bg = "#F4F4F5"
            ctrl_hv = "#E4E4E7"
            input_bg = "#FFFFFF"
            input_bd = "1px solid #D4D4D8"
            preview_bg = "#FFFFFF"
            preview_bd = "1px dashed #D4D4D8"
            scroll_bg = "#FFFFFF"
            self.theme_btn.setText("浅色白底")
        else:
            self.shadow_effect.setEnabled(False)
            card_alpha = max(180, int(round(255 * opacity_pct / 100.0)))
            self.card.setStyleSheet(f"""
                QWidget#mainCard {{
                    {FONT_STYLE_BASE}
                    background-color: rgba(18, 20, 24, {card_alpha});
                    border: 1px solid rgba(255, 255, 255, 36);
                    border-radius: 12px;
                }}
            """)
            sec_bg = "rgba(255, 255, 255, 14)"
            sec_bd = "1px solid rgba(255, 255, 255, 26)"
            text_fg = "#F4F4F5"
            sub_fg = "#A1A1AA"
            ctrl_bg = "rgba(255, 255, 255, 22)"
            ctrl_hv = "rgba(255, 255, 255, 38)"
            input_bg = "rgba(0, 0, 0, 65)"
            input_bd = "1px solid rgba(255, 255, 255, 34)"
            preview_bg = "rgba(0, 0, 0, 55)"
            preview_bd = "1px dashed rgba(255, 255, 255, 42)"
            scroll_bg = "rgba(0, 0, 0, 45)"
            self.theme_btn.setText("暗色半透")

        rose_accent = PALETTE_ROSE_LIGHT if is_dark else PALETTE_ROSE
        orange_accent = PALETTE_ORANGE_LIGHT if is_dark else PALETTE_ORANGE

        self.setStyleSheet(f"""
            QFrame#sectionBox {{
                background-color: {sec_bg};
                border: {sec_bd};
                border-radius: 9px;
            }}
            QScrollArea#customDirsScroll, QScrollArea#convScrollArea {{
                background-color: {scroll_bg};
                border: {input_bd};
                border-radius: 6px;
            }}
            QWidget#customDirsContainer, QWidget#convListContainer {{
                background-color: transparent;
            }}
            QCheckBox {{
                {FONT_STYLE_BASE}
                color: {text_fg};
                spacing: 6px;
                background: transparent;
            }}
            QCheckBox::indicator {{
                width: 15px;
                height: 15px;
                border-radius: 4px;
                border: {input_bd};
                background-color: {input_bg};
            }}
            QCheckBox::indicator:checked {{
                background-color: {PALETTE_ROSE};
                border: 1px solid {PALETTE_ROSE};
            }}
        """)

        self.title_badge.setStyleSheet(
            f"{FONT_STYLE_BASE} background-color: {PALETTE_BLACK}; color: #FFFFFF; "
            f"border-radius: 5px; padding: 3px 8px;"
        )
        self.type_badge.setStyleSheet(
            f"{FONT_STYLE_BASE} background-color: {'rgba(244,63,94,34)' if is_dark else 'rgba(225,29,72,20)'}; "
            f"color: {rose_accent}; border-radius: 5px; padding: 3px 7px;"
        )
        if self.is_admin:
            self.priv_badge.setStyleSheet(
                f"{FONT_STYLE_BASE} background-color: {'rgba(251,146,60,36)' if is_dark else 'rgba(194,65,12,24)'}; "
                f"color: {orange_accent}; border-radius: 5px; padding: 3px 7px;"
            )
        else:
            self.priv_badge.setStyleSheet(
                f"{FONT_STYLE_BASE} background-color: {ctrl_bg}; "
                f"color: {sub_fg}; border-radius: 5px; padding: 3px 7px;"
            )
        self.cloud_badge.setStyleSheet(
            f"{FONT_STYLE_BASE} background-color: {'rgba(251,146,60,34)' if is_dark else 'rgba(194,65,12,20)'}; "
            f"color: {orange_accent}; border-radius: 5px; padding: 3px 7px;"
        )

        for lbl in (
            self.lbl_sec_target,
            self.lbl_sec_name,
            self.lbl_sec_dest,
            self.lbl_sec_icon,
            self.lbl_conv_src,
            self.lbl_conv_opt,
            self.lbl_conv_list,
            self.lbl_conv_quick,
        ):
            lbl.setStyleSheet(f"{FONT_STYLE_BASE} color: {sub_fg}; background: transparent;")

        self.lbl_conv_user.setStyleSheet(f"{FONT_STYLE_BASE} color: {text_fg}; background: transparent;")
        self.target_path_lbl.setStyleSheet(f"{FONT_STYLE_BASE} color: {text_fg}; background: transparent;")
        self.target_hint_lbl.setStyleSheet(f"{FONT_STYLE_BASE} color: {orange_accent}; background: transparent;")
        self.hotkey_r_path_lbl.setStyleSheet(f"{FONT_STYLE_BASE} color: {orange_accent}; background: transparent;")
        self.icon_source_lbl.setStyleSheet(f"{FONT_STYLE_BASE} color: {text_fg}; background: transparent;")

        self.icon_preview_lbl.setStyleSheet(
            f"background-color: {preview_bg}; border: {preview_bd}; border-radius: 8px;"
        )

        line_edit_style = f"""
            QLineEdit {{
                {FONT_STYLE_BASE}
                background-color: {input_bg};
                color: {text_fg};
                border: {input_bd};
                border-radius: 6px;
                padding: 5px 9px;
            }}
            QLineEdit:focus {{
                border: 1px solid {rose_accent};
            }}
        """
        for le in (self.name_input, self.new_dir_input, self.conv_path_input, self.conv_username_input):
            le.setStyleSheet(line_edit_style)

        neutral_btn_style = f"""
            QPushButton {{
                {FONT_STYLE_BASE}
                background-color: {ctrl_bg};
                color: {text_fg};
                border: none;
                border-radius: 6px;
                padding: 4px 10px;
            }}
            QPushButton:hover {{
                background-color: {ctrl_hv};
                color: {rose_accent};
            }}
            QPushButton:disabled {{
                color: {sub_fg};
                opacity: 0.5;
            }}
        """
        for btn in (
            self.theme_btn,
            self.btn_recapture,
            self.btn_browse_target,
            self.btn_browse_add_dir,
            self.btn_pick_icon,
            self.btn_reset_icon,
            self.btn_cancel,
            self.btn_conv_pick_file,
            self.btn_conv_pick_dir,
            self.btn_conv_preset_hkr,
            self.btn_conv_preset_desk,
            self.btn_conv_preset_sm,
            self.btn_conv_select_all,
            self.btn_conv_back,
        ):
            btn.setStyleSheet(neutral_btn_style)

        self.close_btn.setStyleSheet(f"""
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

        accent_orange_btn = f"""
            QPushButton {{
                {FONT_STYLE_BASE}
                background-color: {'rgba(251,146,60,34)' if is_dark else 'rgba(194,65,12,24)'};
                color: {orange_accent};
                border: none;
                border-radius: 6px;
                padding: 4px 9px;
            }}
            QPushButton:hover {{
                background-color: {'rgba(251,146,60,54)' if is_dark else 'rgba(194,65,12,42)'};
            }}
        """
        for btn in (
            self.btn_mode_convert,
            self.btn_locate_hotkey_r,
            self.btn_create_add_dir,
            self.btn_conv_scan,
        ):
            btn.setStyleSheet(accent_orange_btn)

        primary_rose_btn = f"""
            QPushButton {{
                {FONT_STYLE_BASE}
                background-color: {PALETTE_ROSE};
                color: #FFFFFF;
                border: none;
                border-radius: 7px;
                padding: 7px 16px;
            }}
            QPushButton:hover {{
                background-color: {PALETTE_ROSE_DEEP};
            }}
        """
        self.btn_create.setStyleSheet(primary_rose_btn)
        self.btn_conv_execute.setStyleSheet(primary_rose_btn)

    # --------------------------------------------------------------------------
    # Frameless Drag-to-Move, Edge-Resize & Keyboard Shortcuts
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
                    if not isinstance(child, (QPushButton, QLineEdit, QCheckBox)):
                        self._is_dragging = True
                        self._drag_offset = gpos - self.frameGeometry().topLeft()
                        return True

                elif ev_type == t_release and event.button() == MOUSE_LEFT:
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

    def keyPressEvent(self, event):
        key = event.key()
        if key == KEY_ESC:
            if self.body_stack.currentIndex() == 1:
                self._switch_page(0)
            else:
                self._cancel_and_quit()
            return
        if key in (KEY_RETURN, KEY_ENTER):
            if self.body_stack.currentIndex() == 1:
                self._on_conv_scan_clicked()
                return
            if self.new_dir_input.hasFocus() and self.new_dir_input.text().strip():
                self._on_create_and_add_custom_dir()
                return
            self._on_create_clicked()
            return
        super().keyPressEvent(event)

    def show_centered_near_cursor(self):
        cursor_pos = QCursor.pos()
        screen = QApplication.screenAt(cursor_pos) or QApplication.primaryScreen()
        avail = screen.availableGeometry() if screen else QRect(0, 0, 1920, 1080)

        px = cursor_pos.x() - self.width() // 2
        py = cursor_pos.y() - self.height() // 3
        px = max(avail.left() + 16, min(px, avail.right() - self.width() - 16))
        py = max(avail.top() + 16, min(py, avail.bottom() - self.height() - 16))
        self.move(px, py)

        self.show()
        self.raise_()
        self.activateWindow()
        self.name_input.setFocus()
        self.name_input.selectAll()


def run_shortcut_panel(
    target_path: Optional[str] = None,
    is_dir: bool = False,
    info_msg: Optional[str] = None,
    is_admin: bool = False,
    override_desktop: Optional[str] = None,
    override_programs: Optional[str] = None,
) -> int:
    app = QApplication.instance() or QApplication(sys.argv)
    app.setQuitOnLastWindowClosed(False)
    panel = ShortcutCreatorPanel(
        initial_target=target_path,
        initial_is_dir=is_dir,
        initial_info=info_msg,
        is_admin=is_admin,
        override_desktop=override_desktop,
        override_programs=override_programs,
    )
    panel.show_centered_near_cursor()
    return app.exec()