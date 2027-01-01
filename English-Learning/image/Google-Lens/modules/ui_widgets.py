# -*- coding: utf-8 -*-
"""
Modern Qt UI Components & Tray Badge Renderer:
  - Tray icon loader, grayscale pause-mode icon & dynamic numeric badge painter
  - ModernToastWidget (frameless non-activating toast near cursor or screen center)
  - BatchLensMenuDialog (compact main bar, collapsible Setting panel,
    custom root/folder naming, quick location switcher, Plan-A reset)
  - PauseSaveManagerDialog (dedicated pause-mode save location management panel)
"""

from __future__ import annotations

import os
import ctypes
from ctypes import wintypes
from pathlib import Path

from .config_store import (
    SCRIPT_DIR,
    PROJECT_DIR,
    HOTKEY_ROOT_DIR,
    IMAGE_EXTENSIONS,
    PAUSE_IMG_SEQ_RE,
    log,
    _norm_path,
    clamp_transparency,
    clamp_max_images,
    sanitize_folder_name,
    update_config_dict,
    load_saved_transparency,
    load_max_images_per_md,
    get_pictures_dir,
    get_desktop_dir,
    load_capture_root_dir_raw,
    get_capture_root_dir,
    save_capture_root_dir,
    load_custom_folder_name,
    save_custom_folder_name,
    load_recent_capture_dirs,
    save_active_capture_dir,
    reset_capture_defaults_plan_a,
    count_images_in_archive,
    find_or_prepare_custom_named_dir,
    get_active_capture_status,
    list_archive_folders_in_root,
    load_recent_pause_save_dirs,
    save_pause_save_dir,
    reset_pause_save_dir,
    resolve_pause_save_dir_info,
    get_next_pause_image_index,
    peek_next_pause_screenshot_name,
)
from .qt_compat import (
    QTimer,
    QPoint,
    QRectF,
    QApplication,
    QWidget,
    QVBoxLayout,
    QHBoxLayout,
    QLabel,
    QPushButton,
    QGraphicsDropShadowEffect,
    QMenu,
    QFileDialog,
    QSlider,
    QFrame,
    QSpinBox,
    QAbstractSpinBox,
    QLineEdit,
    QIcon,
    QFont,
    QFontMetrics,
    QCursor,
    QColor,
    QKeySequence,
    QShortcut,
    QPixmap,
    QPainter,
    QBrush,
    QPen,
    FLAG_FRAMELESS_TOOL,
    WA_TRANSLUCENT,
    WA_SHOW_NO_ACTIVATE,
    CURSOR_POINTER,
    CURSOR_SIZEALL,
    MOUSE_LEFT,
    ORIENT_HORIZONTAL,
    PEN_NONE,
    COLOR_TRANSPARENT,
    RENDER_AA,
    RENDER_TEXT_AA,
    RENDER_SMOOTH,
    ALIGN_CENTER,
    ELIDE_MIDDLE,
    ELIDE_RIGHT,
    IMG_FORMAT_ARGB32,
    IMG_FORMAT_GRAYSCALE8,
    COMP_SOURCE_OVER,
    COMP_DEST_IN,
    EV_MOUSE_MOVE,
    EV_MOUSE_PRESS,
    EV_MOUSE_RELEASE,
    KEY_1,
    KEY_2,
    KEY_3,
    KEY_4,
    KEY_5,
    KEY_ESC,
    FONT_STYLE_BASE,
    PALETTE_BLACK,
    PALETTE_BLACK_SUB,
    PALETTE_ROSE,
    PALETTE_ROSE_LIGHT,
    PALETTE_ROSE_DEEP,
    PALETTE_ORANGE,
    PALETTE_ORANGE_LIGHT,
    PALETTE_ORANGE_DEEP,
    make_ui_font,
    g_bridge,
)
from .win32_browser import user32
from .image_archive import HAS_PIL, Image, ImageGrab


# ------------------------------------------------------------------------------
# 1. Tray Icon Loader, Grayscale Converter & Dynamic Numeric Badge Renderer
# ------------------------------------------------------------------------------
def create_fallback_icon() -> QIcon:
    pix = QPixmap(64, 64)
    pix.fill(COLOR_TRANSPARENT)
    p = QPainter(pix)
    p.setRenderHint(RENDER_AA)
    p.setBrush(QBrush(QColor(PALETTE_BLACK)))
    p.setPen(PEN_NONE)
    p.drawRoundedRect(6, 12, 52, 42, 12, 12)
    p.setBrush(QBrush(QColor(PALETTE_ROSE)))
    p.drawEllipse(20, 21, 24, 24)
    p.setBrush(QBrush(QColor("#FFFFFF")))
    p.drawEllipse(26, 27, 12, 12)
    p.end()
    return QIcon(pix)


def resolve_tray_icon() -> QIcon:
    candidates = [
        SCRIPT_DIR / "google-lens.png",
        SCRIPT_DIR / "google_lens.png",
        HOTKEY_ROOT_DIR / "Z-Resources" / "photo" / "google-lens.png",
        HOTKEY_ROOT_DIR / "Z-Resources" / "photo" / "google_lens.png",
        PROJECT_DIR / "Z-Resources" / "photo" / "google-lens.png",
        PROJECT_DIR / "Z-Resources" / "photo" / "google_lens.png",
    ]
    for p in candidates:
        if p.is_file():
            ic = QIcon(str(p))
            if not ic.isNull():
                return ic
    return create_fallback_icon()


def make_grayscale_icon(base_icon: QIcon) -> QIcon:
    """Convert base_icon to a crisp grayscale QIcon while preserving alpha."""
    size = 64
    base_pix = base_icon.pixmap(size, size)
    if base_pix.isNull():
        return base_icon

    gray_img = (
        base_pix.toImage()
        .convertToFormat(IMG_FORMAT_GRAYSCALE8)
        .convertToFormat(IMG_FORMAT_ARGB32)
    )
    canvas = QPixmap(size, size)
    canvas.fill(COLOR_TRANSPARENT)

    painter = QPainter(canvas)
    painter.setRenderHint(RENDER_AA, True)
    painter.setRenderHint(RENDER_SMOOTH, True)
    painter.setCompositionMode(COMP_SOURCE_OVER)
    painter.drawImage(0, 0, gray_img)
    painter.setCompositionMode(COMP_DEST_IN)
    painter.drawPixmap(0, 0, size, size, base_pix)
    painter.end()
    return QIcon(canvas)


def render_badged_tray_icon(base_icon: QIcon, count: int, limit: int) -> QIcon:
    """
    Overlay a crisp high-contrast numeric badge onto the bottom-right of the tray icon.
    Returns clean base icon when count <= 0.
    """
    if count <= 0:
        return base_icon

    size = 64
    canvas = QPixmap(size, size)
    canvas.fill(COLOR_TRANSPARENT)

    painter = QPainter(canvas)
    painter.setRenderHint(RENDER_AA, True)
    painter.setRenderHint(RENDER_TEXT_AA, True)
    painter.setRenderHint(RENDER_SMOOTH, True)

    base_pix = base_icon.pixmap(size, size)
    if not base_pix.isNull():
        painter.drawPixmap(0, 0, size, size, base_pix)

    text = "999+" if count > 999 else str(count)
    n_chars = len(text)

    if n_chars == 1:
        badge_w, badge_h, font_px = 34, 34, 23
    elif n_chars == 2:
        badge_w, badge_h, font_px = 42, 34, 21
    elif n_chars == 3:
        badge_w, badge_h, font_px = 52, 32, 17
    else:
        badge_w, badge_h, font_px = 58, 30, 14

    margin = 1.5
    rect = QRectF(size - badge_w - margin, size - badge_h - margin, badge_w, badge_h)

    # Orange badge when folder reaches limit (signals next shot will rollover to _2)
    bg_color = QColor("#EA580C") if count >= limit else QColor(PALETTE_ROSE)
    painter.setBrush(QBrush(bg_color))
    painter.setPen(QPen(QColor("#FFFFFF"), 2.5))
    painter.drawRoundedRect(rect, badge_h / 2.0, badge_h / 2.0)

    font = QFont()
    font.setFamilies(["Segoe UI", "Arial", "Consolas"])
    font.setPixelSize(font_px)
    font.setBold(True)
    painter.setFont(font)
    painter.setPen(QPen(QColor("#FFFFFF")))
    painter.drawText(rect, ALIGN_CENTER, text)
    painter.end()

    return QIcon(canvas)


# ------------------------------------------------------------------------------
# 2. Modern Floating Toast Notification Widget
# ------------------------------------------------------------------------------
class ModernToastWidget(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowFlags(FLAG_FRAMELESS_TOOL)
        self.setAttribute(WA_TRANSLUCENT)
        self.setAttribute(WA_SHOW_NO_ACTIVATE)

        self.layout_outer = QVBoxLayout(self)
        self.layout_outer.setContentsMargins(12, 12, 12, 12)

        self.card = QWidget(self)
        self.card.setObjectName("toastCard")
        self.card_layout = QHBoxLayout(self.card)
        self.card_layout.setContentsMargins(14, 9, 16, 9)
        self.card_layout.setSpacing(8)

        self.badge_label = QLabel(self.card)
        self.badge_label.setFont(make_ui_font(8.5, bold=True))

        self.text_label = QLabel(self.card)
        self.text_label.setFont(make_ui_font(9, bold=True))
        self.text_label.setWordWrap(False)

        self.card_layout.addWidget(self.badge_label)
        self.card_layout.addWidget(self.text_label)
        self.layout_outer.addWidget(self.card)

        shadow = QGraphicsDropShadowEffect(self)
        shadow.setBlurRadius(22)
        shadow.setColor(QColor(24, 24, 27, 45))
        shadow.setOffset(0, 5)
        self.card.setGraphicsEffect(shadow)

        self.timer = QTimer(self)
        self.timer.setSingleShot(True)
        self.timer.timeout.connect(self.hide)

    def display_center(self, text: str, duration_ms: int = 3000, tip_type: str = "info"):
        self.display(text, duration_ms, tip_type, center=True)

    def display(self, text: str, duration_ms: int = 1600, tip_type: str = "info", center: bool = False):
        try:
            self.timer.stop()

            if tip_type == "pause":
                accent = "#71717A"
                pill_bg = "#F4F4F5"
                tag = "PAUSE"
            elif tip_type == "success" or "成功" in text or "已" in text:
                accent = PALETTE_ORANGE
                pill_bg = "rgba(194, 65, 12, 24)"
                tag = "OK"
            elif tip_type == "error" or "失败" in text or "取消" in text:
                accent = PALETTE_ROSE
                pill_bg = "rgba(225, 29, 72, 24)"
                tag = "!"
            else:
                accent = PALETTE_BLACK
                pill_bg = "#F4F4F5"
                tag = "LENS"

            self.card.setStyleSheet(f"""
                QWidget#toastCard {{
                    {FONT_STYLE_BASE}
                    background-color: #FFFFFF;
                    border: 1px solid #E4E4E7;
                    border-radius: 10px;
                }}
            """)
            self.badge_label.setStyleSheet(
                f"{FONT_STYLE_BASE} color: {accent}; background: {pill_bg}; "
                f"border-radius: 5px; padding: 2px 6px;"
            )
            self.badge_label.setText(tag)
            self.text_label.setStyleSheet(f"{FONT_STYLE_BASE} color: {PALETTE_BLACK};")
            self.text_label.setText(text)

            self.adjustSize()

            cursor_pos = QCursor.pos()
            sc = QApplication.screenAt(cursor_pos) or QApplication.primaryScreen()
            if sc is not None:
                screen = sc.availableGeometry()
                if center:
                    target_x = screen.center().x() - self.width() // 2
                    target_y = screen.center().y() - self.height() // 2
                else:
                    target_x = cursor_pos.x() + 16
                    target_y = cursor_pos.y() + 16

                    if target_x + self.width() > screen.right():
                        target_x = cursor_pos.x() - self.width() - 8
                    if target_y + self.height() > screen.bottom():
                        target_y = cursor_pos.y() - self.height() - 8

                self.move(target_x, target_y)

            self.show()
            self.timer.start(max(800, duration_ms))
        except Exception as e:
            log(f"ModernToastWidget.display error: {e}")


# ------------------------------------------------------------------------------
# 3. Main Control Panel & Collapsible Setting Dialog (Non-Paused Unchanged)
# ------------------------------------------------------------------------------
class BatchLensMenuDialog(QWidget):
    CARD_BTN_WIDTH = 336

    def __init__(self, main_app):
        super().__init__()
        self.main_app = main_app
        self.context_data = {}
        self.transparency = load_saved_transparency()
        self.max_images_per_md = load_max_images_per_md()
        self.is_setting_open = False
        self.is_file_dialog_open = False
        self.is_popup_menu_open = False
        self._is_dragging = False
        self._drag_offset = None
        self._prev_mouse_down = False
        self._last_live_signature = None

        self.setWindowFlags(FLAG_FRAMELESS_TOOL)
        self.setAttribute(WA_TRANSLUCENT)
        self.setMouseTracking(True)

        self.save_config_timer = QTimer(self)
        self.save_config_timer.setSingleShot(True)
        self.save_config_timer.timeout.connect(self._flush_saved_settings)

        self.outside_click_timer = QTimer(self)
        self.outside_click_timer.setInterval(35)
        self.outside_click_timer.timeout.connect(self._check_outside_click)

        # Live disk count refresh while panel is visible
        self.live_refresh_timer = QTimer(self)
        self.live_refresh_timer.setInterval(900)
        self.live_refresh_timer.timeout.connect(self._poll_live_target_count)

        self.init_ui()
        self.apply_transparency_theme(self.transparency, save=False)
        self.refresh_active_folder_badge(force_tray=True)
        QApplication.instance().installEventFilter(self)

    def _flush_saved_settings(self):
        update_config_dict(
            transparency=clamp_transparency(self.transparency),
            max_images_per_md=clamp_max_images(self.max_images_per_md),
        )

    def init_ui(self):
        self.layout_outer = QVBoxLayout(self)
        self.layout_outer.setContentsMargins(12, 12, 12, 12)

        self.card = QWidget(self)
        self.card.setObjectName("menuCard")
        self.card.setMouseTracking(True)

        self.shadow = QGraphicsDropShadowEffect(self)
        self.shadow.setBlurRadius(26)
        self.shadow.setColor(QColor(24, 24, 27, 48))
        self.shadow.setOffset(0, 6)
        self.card.setGraphicsEffect(self.shadow)

        self.card_layout = QVBoxLayout(self.card)
        self.card_layout.setContentsMargins(14, 12, 14, 12)
        self.card_layout.setSpacing(7)

        # --- Draggable Header Bar ---
        self.header_bar = QWidget(self.card)
        self.header_bar.setCursor(CURSOR_SIZEALL)
        header_layout = QHBoxLayout(self.header_bar)
        header_layout.setContentsMargins(2, 0, 2, 0)
        header_layout.setSpacing(6)

        self.badge_lbl = QLabel("Google Lens", self.header_bar)
        self.badge_lbl.setFont(make_ui_font(8.5, bold=True))

        self.dir_label = QLabel("Pictures", self.header_bar)
        self.dir_label.setFont(make_ui_font(8, bold=False))

        self.setting_btn = QPushButton("setting", self.header_bar)
        self.setting_btn.setCursor(CURSOR_POINTER)
        self.setting_btn.setToolTip("Setting (透明度 / 上限 / 保存目录与命名 / 还原默认)")
        self.setting_btn.setFont(make_ui_font(8, bold=True))
        self.setting_btn.clicked.connect(self.toggle_setting_panel)

        self.close_x_btn = QPushButton("×", self.header_bar)
        self.close_x_btn.setFixedSize(24, 24)
        self.close_x_btn.setCursor(CURSOR_POINTER)
        self.close_x_btn.setToolTip("Close (Esc)")
        self.close_x_btn.setFont(make_ui_font(12, bold=True))
        self.close_x_btn.clicked.connect(self.hide)

        header_layout.addWidget(self.badge_lbl)
        header_layout.addWidget(self.dir_label)
        header_layout.addStretch(1)
        header_layout.addWidget(self.setting_btn)
        header_layout.addWidget(self.close_x_btn)
        self.card_layout.addWidget(self.header_bar)

        # --- Collapsible Setting Panel ---
        self.setting_panel = QFrame(self.card)
        self.setting_panel.setObjectName("settingPanel")
        self.setting_panel.setFixedWidth(self.CARD_BTN_WIDTH)
        self.setting_panel.setVisible(False)
        cp_layout = QVBoxLayout(self.setting_panel)
        cp_layout.setContentsMargins(10, 8, 10, 9)
        cp_layout.setSpacing(6)

        # 1) Opacity Controls
        cp_top = QHBoxLayout()
        cp_top.setContentsMargins(0, 0, 0, 0)
        cp_top.setSpacing(6)

        self.cp_title_lbl = QLabel("Setting · 透明度", self.setting_panel)
        self.cp_title_lbl.setFont(make_ui_font(8, bold=True))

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
        preset_row.setSpacing(4)
        presets = [
            ("0%白", 0),
            ("20%", 20),
            ("40%", 40),
            ("70%", 70),
            ("95%", 95),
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

        self.cp_divider = QFrame(self.setting_panel)
        self.cp_divider.setFixedHeight(1)
        cp_layout.addWidget(self.cp_divider)

        # 2) Max Images Per Folder Controls
        limit_top = QHBoxLayout()
        limit_top.setContentsMargins(0, 0, 0, 0)
        limit_top.setSpacing(6)

        self.limit_title_lbl = QLabel("单文件夹图片上限", self.setting_panel)
        self.limit_title_lbl.setFont(make_ui_font(8, bold=True))

        self.limit_val_lbl = QLabel("", self.setting_panel)
        self.limit_val_lbl.setFont(make_ui_font(8, bold=True))

        limit_top.addWidget(self.limit_title_lbl)
        limit_top.addStretch(1)
        limit_top.addWidget(self.limit_val_lbl)
        cp_layout.addLayout(limit_top)

        limit_ctrl_row = QHBoxLayout()
        limit_ctrl_row.setContentsMargins(0, 0, 0, 0)
        limit_ctrl_row.setSpacing(4)

        self.max_img_spin = QSpinBox(self.setting_panel)
        self.max_img_spin.setRange(1, 9999)
        self.max_img_spin.setSingleStep(5)
        self.max_img_spin.setSuffix(" 张")
        self.max_img_spin.setValue(self.max_images_per_md)
        self.max_img_spin.setFont(make_ui_font(8, bold=True))
        self.max_img_spin.setFixedWidth(84)
        self.max_img_spin.valueChanged.connect(self.on_max_images_changed)
        limit_ctrl_row.addWidget(self.max_img_spin)

        self.limit_preset_buttons = []
        for count_val in (20, 50, 100, 200):
            l_btn = QPushButton(f"{count_val}", self.setting_panel)
            l_btn.setCursor(CURSOR_POINTER)
            l_btn.setFont(make_ui_font(7.5, bold=True))
            l_btn.clicked.connect(lambda checked=False, v=count_val: self.set_max_images_from_preset(v))
            limit_ctrl_row.addWidget(l_btn)
            self.limit_preset_buttons.append((l_btn, count_val))

        cp_layout.addLayout(limit_ctrl_row)

        self.cp_divider2 = QFrame(self.setting_panel)
        self.cp_divider2.setFixedHeight(1)
        cp_layout.addWidget(self.cp_divider2)

        # 3) Custom Save Root Directory, Custom Folder Name & Plan-A Reset
        save_top = QHBoxLayout()
        save_top.setContentsMargins(0, 0, 0, 0)
        save_top.setSpacing(6)

        self.save_title_lbl = QLabel("截图保存目录与命名", self.setting_panel)
        self.save_title_lbl.setFont(make_ui_font(8, bold=True))

        self.reset_default_btn = QPushButton("还原默认", self.setting_panel)
        self.reset_default_btn.setCursor(CURSOR_POINTER)
        self.reset_default_btn.setToolTip("一键还原默认保存位置、目录名和上限（保留透明度与历史目录）")
        self.reset_default_btn.setFont(make_ui_font(7.5, bold=True))
        self.reset_default_btn.clicked.connect(self.act_reset_defaults)

        save_top.addWidget(self.save_title_lbl)
        save_top.addStretch(1)
        save_top.addWidget(self.reset_default_btn)
        cp_layout.addLayout(save_top)

        root_row = QHBoxLayout()
        root_row.setContentsMargins(0, 0, 0, 0)
        root_row.setSpacing(5)

        self.root_tag_lbl = QLabel("父目录", self.setting_panel)
        self.root_tag_lbl.setFont(make_ui_font(7.5, bold=False))
        self.root_tag_lbl.setFixedWidth(40)

        self.root_path_lbl = QLabel("", self.setting_panel)
        self.root_path_lbl.setFont(make_ui_font(7.5, bold=False))

        self.browse_root_btn = QPushButton("浏览", self.setting_panel)
        self.browse_root_btn.setCursor(CURSOR_POINTER)
        self.browse_root_btn.setToolTip("选择截图归档的自定义父目录")
        self.browse_root_btn.setFont(make_ui_font(7.5, bold=True))
        self.browse_root_btn.clicked.connect(self.act_choose_root_dir)

        root_row.addWidget(self.root_tag_lbl)
        root_row.addWidget(self.root_path_lbl, 1)
        root_row.addWidget(self.browse_root_btn)
        cp_layout.addLayout(root_row)

        name_row = QHBoxLayout()
        name_row.setContentsMargins(0, 0, 0, 0)
        name_row.setSpacing(5)

        self.name_tag_lbl = QLabel("目录名", self.setting_panel)
        self.name_tag_lbl.setFont(make_ui_font(7.5, bold=False))
        self.name_tag_lbl.setFixedWidth(40)

        self.custom_name_edit = QLineEdit(self.setting_panel)
        self.custom_name_edit.setPlaceholderText("留空=默认时间戳 (满额自动 _2)")
        self.custom_name_edit.setFont(make_ui_font(7.8, bold=False))
        self.custom_name_edit.setText(load_custom_folder_name())
        self.custom_name_edit.returnPressed.connect(self.act_apply_custom_folder_name)

        self.apply_name_btn = QPushButton("应用", self.setting_panel)
        self.apply_name_btn.setCursor(CURSOR_POINTER)
        self.apply_name_btn.setToolTip("应用自定义归档文件夹名（Markdown 自动同名）")
        self.apply_name_btn.setFont(make_ui_font(7.5, bold=True))
        self.apply_name_btn.clicked.connect(self.act_apply_custom_folder_name)

        name_row.addWidget(self.name_tag_lbl)
        name_row.addWidget(self.custom_name_edit, 1)
        name_row.addWidget(self.apply_name_btn)
        cp_layout.addLayout(name_row)

        active_row = QHBoxLayout()
        active_row.setContentsMargins(0, 0, 0, 0)
        active_row.setSpacing(5)

        self.active_folder_lbl = QLabel("", self.setting_panel)
        self.active_folder_lbl.setFont(make_ui_font(7.5, bold=False))

        self.setting_switch_btn = QPushButton("切换", self.setting_panel)
        self.setting_switch_btn.setCursor(CURSOR_POINTER)
        self.setting_switch_btn.setToolTip("切换已有保存目录或选择任意文件夹")
        self.setting_switch_btn.setFont(make_ui_font(7.5, bold=True))
        self.setting_switch_btn.clicked.connect(lambda: self.show_switch_location_menu(self.setting_switch_btn))

        self.new_folder_btn = QPushButton("新建目录", self.setting_panel)
        self.new_folder_btn.setCursor(CURSOR_POINTER)
        self.new_folder_btn.setToolTip("立即创建新的截图归档文件夹（同名自动顺延 _2）")
        self.new_folder_btn.setFont(make_ui_font(7.5, bold=True))
        self.new_folder_btn.clicked.connect(self.act_force_new_capture_folder)

        active_row.addWidget(self.active_folder_lbl, 1)
        active_row.addWidget(self.setting_switch_btn)
        active_row.addWidget(self.new_folder_btn)
        cp_layout.addLayout(active_row)

        self.card_layout.addWidget(self.setting_panel)

        # --- Primary Immediate Action [1]: Trigger Alt+; & Upload ---
        self.btn_capture = QPushButton("[1] 截图并立即上传 (Alt+;)  ↗", self.card)
        self.btn_capture.setFixedWidth(self.CARD_BTN_WIDTH)
        self.btn_capture.setCursor(CURSOR_POINTER)
        self.btn_capture.setFont(make_ui_font(9, bold=True))
        self.card_layout.addWidget(self.btn_capture)

        # --- Always-Visible Compact Target Status & Quick Switch Bar ---
        self.target_bar = QFrame(self.card)
        self.target_bar.setObjectName("targetBar")
        self.target_bar.setFixedWidth(self.CARD_BTN_WIDTH)
        tb_layout = QHBoxLayout(self.target_bar)
        tb_layout.setContentsMargins(9, 5, 7, 5)
        tb_layout.setSpacing(6)

        self.target_name_lbl = QLabel("", self.target_bar)
        self.target_name_lbl.setFont(make_ui_font(7.8, bold=False))

        self.target_count_lbl = QLabel("0/50", self.target_bar)
        self.target_count_lbl.setFont(make_ui_font(7.8, bold=True))

        self.bar_switch_btn = QPushButton("切换", self.target_bar)
        self.bar_switch_btn.setCursor(CURSOR_POINTER)
        self.bar_switch_btn.setToolTip("切换图片保存位置")
        self.bar_switch_btn.setFont(make_ui_font(7.5, bold=True))
        self.bar_switch_btn.clicked.connect(lambda: self.show_switch_location_menu(self.bar_switch_btn))

        self.bar_open_btn = QPushButton("打开", self.target_bar)
        self.bar_open_btn.setCursor(CURSOR_POINTER)
        self.bar_open_btn.setToolTip("在资源管理器中打开当前截图保存目录")
        self.bar_open_btn.setFont(make_ui_font(7.5, bold=True))
        self.bar_open_btn.clicked.connect(self.act_open_active_folder)

        tb_layout.addWidget(self.target_name_lbl, 1)
        tb_layout.addWidget(self.target_count_lbl)
        tb_layout.addWidget(self.bar_switch_btn)
        tb_layout.addWidget(self.bar_open_btn)
        self.card_layout.addWidget(self.target_bar)

        self.divider = QFrame(self.card)
        self.divider.setFixedHeight(1)
        self.card_layout.addWidget(self.divider)

        # --- Batch Archive Actions [2] ~ [5] (Independent flow) ---
        self.btn1 = QPushButton("[2] 资源管理器选中项", self.card)
        self.btn2 = QPushButton("[3] 当前目录全部 (0 张)", self.card)
        self.btn3 = QPushButton("[4] 剪贴板 (空)", self.card)
        self.btn4 = QPushButton("[5] 浏览本地文件...", self.card)

        self.archive_buttons = [self.btn1, self.btn2, self.btn3, self.btn4]
        for b in self.archive_buttons:
            b.setFixedWidth(self.CARD_BTN_WIDTH)
            b.setCursor(CURSOR_POINTER)
            b.setFont(make_ui_font(8.5, bold=False))
            self.card_layout.addWidget(b)

        # --- Footer Bar ---
        footer = QHBoxLayout()
        footer.setContentsMargins(2, 2, 2, 0)
        footer.setSpacing(6)

        self.hint_lbl = QLabel("Keys: 1-5 · Esc", self.card)
        self.hint_lbl.setFont(make_ui_font(7.5, bold=False))

        self.btn_cancel = QPushButton("Cancel", self.card)
        self.btn_cancel.setCursor(CURSOR_POINTER)
        self.btn_cancel.setFont(make_ui_font(8, bold=True))

        footer.addWidget(self.hint_lbl)
        footer.addStretch(1)
        footer.addWidget(self.btn_cancel)
        self.card_layout.addLayout(footer)

        self.layout_outer.addWidget(self.card)

        # Connections
        self.btn_capture.clicked.connect(self.act_capture_and_upload)
        self.btn1.clicked.connect(self.act_explorer_selected)
        self.btn2.clicked.connect(self.act_folder_all)
        self.btn3.clicked.connect(self.act_clipboard)
        self.btn4.clicked.connect(self.act_browse)
        self.btn_cancel.clicked.connect(self.hide)

        QShortcut(QKeySequence("Esc"), self, self.hide)

    def keyPressEvent(self, event):
        # Allow typing digits inside QLineEdit / QSpinBox without firing 1-5 shortcuts
        focus_w = QApplication.focusWidget()
        if isinstance(focus_w, (QLineEdit, QAbstractSpinBox)):
            super().keyPressEvent(event)
            return

        k = event.key()
        if k == KEY_1:
            self.act_capture_and_upload()
            return
        elif k == KEY_2:
            self.act_explorer_selected()
            return
        elif k == KEY_3:
            self.act_folder_all()
            return
        elif k == KEY_4:
            self.act_clipboard()
            return
        elif k == KEY_5:
            self.act_browse()
            return
        elif k == KEY_ESC:
            self.hide()
            return
        super().keyPressEvent(event)

    # --- Setting Panel & Save Location Controls ---
    def toggle_setting_panel(self):
        try:
            self.is_setting_open = not self.is_setting_open
            self.setting_panel.setVisible(self.is_setting_open)
            self.sync_setting_inputs()
            self.refresh_active_folder_badge()
            self.apply_transparency_theme(self.transparency, save=False)
            self.adjustSize()
        except Exception as e:
            log(f"toggle_setting_panel error: {e}")

    def sync_setting_inputs(self):
        self.max_images_per_md = load_max_images_per_md()
        self.max_img_spin.blockSignals(True)
        self.max_img_spin.setValue(self.max_images_per_md)
        self.max_img_spin.blockSignals(False)

        custom_name = load_custom_folder_name()
        if self.custom_name_edit.text() != custom_name:
            self.custom_name_edit.setText(custom_name)

        raw_root = load_capture_root_dir_raw()
        root_dir = get_capture_root_dir()
        root_disp = f"默认 ({root_dir.name})" if not raw_root else str(root_dir)
        fm = QFontMetrics(self.root_path_lbl.font())
        self.root_path_lbl.setText(fm.elidedText(root_disp, ELIDE_MIDDLE, 200))
        self.root_path_lbl.setToolTip(str(root_dir))

    def on_opacity_slider_changed(self, value: int):
        self.apply_transparency_theme(value, save=True)

    def set_transparency_from_preset(self, value: int):
        clamped = clamp_transparency(value)
        if self.opacity_slider.value() != clamped:
            self.opacity_slider.setValue(clamped)
        else:
            self.apply_transparency_theme(clamped, save=True)

    def on_max_images_changed(self, value: int):
        self.max_images_per_md = clamp_max_images(value)
        update_config_dict(max_images_per_md=self.max_images_per_md)
        self.refresh_active_folder_badge(force_tray=True)
        self.apply_transparency_theme(self.transparency, save=True)

    def set_max_images_from_preset(self, value: int):
        clamped = clamp_max_images(value)
        if self.max_img_spin.value() != clamped:
            self.max_img_spin.setValue(clamped)
        else:
            self.on_max_images_changed(clamped)

    def _poll_live_target_count(self):
        if not self.isVisible():
            return
        self.refresh_active_folder_badge(force_tray=True)

    def refresh_active_folder_badge(self, force_tray: bool = False):
        try:
            st = get_active_capture_status()
            cur_cnt = st["count"]
            limit = st["limit"]
            disp_name = st["display_name"]
            full_path = st["full_path"]

            self.limit_val_lbl.setText(f"{limit} 张/MD")

            short_name = disp_name.replace("photos-archive-", "")
            fm_bar = QFontMetrics(self.target_name_lbl.font())
            elided_bar = fm_bar.elidedText(short_name, ELIDE_RIGHT, 155)
            self.target_name_lbl.setText(f"📁 {elided_bar}")
            self.target_name_lbl.setToolTip(f"当前截图保存位置:\n{full_path}\n已添加 {cur_cnt} / {limit} 张")
            self.target_count_lbl.setText(f"{cur_cnt}/{limit}")

            fm_set = QFontMetrics(self.active_folder_lbl.font())
            elided_set = fm_set.elidedText(short_name, ELIDE_RIGHT, 125)
            self.active_folder_lbl.setText(f"当前: {elided_set} ({cur_cnt}/{limit})")
            self.active_folder_lbl.setToolTip(full_path)

            if st["dir_path"] is not None:
                self.btn_capture.setText(f"[1] 截图并立即上传 ({cur_cnt}/{limit})  ↗")
            else:
                self.btn_capture.setText(f"[1] 截图并立即上传 (0/{limit})  ↗")

            self._update_target_count_pill_style(cur_cnt, limit)

            sig = (full_path, cur_cnt, limit)
            if force_tray or sig != self._last_live_signature:
                self._last_live_signature = sig
                self.main_app.update_tray_badge(cur_cnt, limit, disp_name, full_path)
        except Exception as e:
            log(f"refresh_active_folder_badge error: {e}")

    def _update_target_count_pill_style(self, cur_cnt: int, limit: int):
        is_dark = (self.transparency > 0)
        if cur_cnt >= limit:
            fg = PALETTE_ROSE_LIGHT if is_dark else PALETTE_ROSE
            bg = "rgba(244, 63, 94, 40)" if is_dark else "rgba(225, 29, 72, 24)"
        elif cur_cnt > 0:
            fg = PALETTE_ORANGE_LIGHT if is_dark else PALETTE_ORANGE
            bg = "rgba(251, 146, 60, 34)" if is_dark else "rgba(194, 65, 12, 22)"
        else:
            fg = "#A1A1AA" if is_dark else PALETTE_BLACK_SUB
            bg = "rgba(255, 255, 255, 16)" if is_dark else "rgba(24, 24, 27, 12)"

        self.target_count_lbl.setStyleSheet(
            f"{FONT_STYLE_BASE} color: {fg}; background: {bg}; "
            f"border-radius: 5px; padding: 2px 6px;"
        )

    def act_choose_root_dir(self):
        self.is_file_dialog_open = True
        try:
            cur_root = str(get_capture_root_dir())
            picked = QFileDialog.getExistingDirectory(
                self,
                "选择截图归档的自定义父目录",
                cur_root,
            )
            if picked:
                new_root = Path(picked)
                save_capture_root_dir(str(new_root))
                custom_name = load_custom_folder_name()
                if custom_name:
                    target = find_or_prepare_custom_named_dir(new_root, custom_name, load_max_images_per_md())
                    save_active_capture_dir(target, record_recent=target.is_dir())
                else:
                    save_active_capture_dir(None)
                self.sync_setting_inputs()
                self.refresh_active_folder_badge(force_tray=True)
                g_bridge.show_toast_signal.emit(f"已切换保存父目录: {new_root.name}", 1800, "success")
        finally:
            self.is_file_dialog_open = False
            if self.isVisible():
                self.raise_()
                self.activateWindow()

    def act_apply_custom_folder_name(self):
        raw_txt = self.custom_name_edit.text().strip()
        cleaned = sanitize_folder_name(raw_txt)
        save_custom_folder_name(cleaned)
        self.custom_name_edit.setText(cleaned)

        root_dir = get_capture_root_dir()
        limit = load_max_images_per_md()

        if cleaned:
            target = find_or_prepare_custom_named_dir(root_dir, cleaned, limit)
            save_active_capture_dir(target, record_recent=target.is_dir())
            cnt = count_images_in_archive(target) if target.is_dir() else 0
            msg = f"目标目录已设为: {target.name} ({cnt}/{limit})"
        else:
            save_active_capture_dir(None)
            msg = "已恢复默认时间戳目录命名"

        self.custom_name_edit.clearFocus()
        self.refresh_active_folder_badge(force_tray=True)
        g_bridge.show_toast_signal.emit(msg, 1800, "success")

    def act_force_new_capture_folder(self):
        try:
            if self.is_setting_open:
                cleaned = sanitize_folder_name(self.custom_name_edit.text().strip())
                save_custom_folder_name(cleaned)
                self.custom_name_edit.setText(cleaned)

            new_dir = self.main_app.create_new_capture_folder()
            self.sync_setting_inputs()
            self.refresh_active_folder_badge(force_tray=True)
            g_bridge.show_toast_signal.emit(f"已新建归档目录: {new_dir.name}", 1800, "success")
        except Exception as e:
            log(f"act_force_new_capture_folder error: {e}")

    def act_reset_defaults(self):
        try:
            reset_capture_defaults_plan_a()
            self.sync_setting_inputs()
            self.refresh_active_folder_badge(force_tray=True)
            self.apply_transparency_theme(self.transparency, save=False)
            g_bridge.show_toast_signal.emit("已一键还原默认保存设置（已保留透明度）", 2000, "success")
        except Exception as e:
            log(f"act_reset_defaults error: {e}")

    def act_open_active_folder(self):
        try:
            st = get_active_capture_status()
            target = st["dir_path"]
            if target is not None and target.is_dir():
                os.startfile(str(target))
            else:
                os.startfile(str(st["root_dir"]))
        except Exception as e:
            log(f"act_open_active_folder error: {e}")
            g_bridge.show_toast_signal.emit("打开目录失败", 1600, "error")

    def switch_to_existing_folder(self, folder_path: Path):
        try:
            if not folder_path.is_dir():
                g_bridge.show_toast_signal.emit("目标目录不存在", 1600, "error")
                return
            save_active_capture_dir(folder_path, record_recent=True)
            self.sync_setting_inputs()
            self.refresh_active_folder_badge(force_tray=True)
            cnt = count_images_in_archive(folder_path)
            limit = load_max_images_per_md()
            g_bridge.show_toast_signal.emit(
                f"已切换保存位置: {folder_path.name} ({cnt}/{limit} 张)",
                1800,
                "success",
            )
        except Exception as e:
            log(f"switch_to_existing_folder error: {e}")

    def act_pick_any_target_folder(self):
        self.is_file_dialog_open = True
        try:
            st = get_active_capture_status()
            start_dir = (
                str(st["dir_path"])
                if (st["dir_path"] and st["dir_path"].is_dir())
                else str(st["root_dir"])
            )
            picked = QFileDialog.getExistingDirectory(
                self,
                "选择要切换到的图片保存目录",
                start_dir,
            )
            if picked:
                self.switch_to_existing_folder(Path(picked))
        finally:
            self.is_file_dialog_open = False
            if self.isVisible():
                self.raise_()
                self.activateWindow()

    def show_switch_location_menu(self, anchor_btn: QPushButton):
        self.is_popup_menu_open = True
        try:
            menu = QMenu(self)
            menu.setFont(make_ui_font(8.2, bold=False))
            is_dark = (self.transparency > 0)
            if is_dark:
                menu.setStyleSheet(f"""
                    QMenu {{
                        {FONT_STYLE_BASE}
                        background-color: #181A1F;
                        border: 1px solid rgba(255, 255, 255, 42);
                        border-radius: 8px;
                        padding: 4px;
                        color: #F4F4F5;
                    }}
                    QMenu::item {{
                        padding: 5px 14px;
                        border-radius: 5px;
                    }}
                    QMenu::item:selected {{
                        background-color: rgba(251, 146, 60, 36);
                        color: {PALETTE_ORANGE_LIGHT};
                    }}
                    QMenu::separator {{
                        height: 1px;
                        background: rgba(255, 255, 255, 26);
                        margin: 4px 6px;
                    }}
                """)
            else:
                menu.setStyleSheet(f"""
                    QMenu {{
                        {FONT_STYLE_BASE}
                        background-color: #FFFFFF;
                        border: 1px solid #E4E4E7;
                        border-radius: 8px;
                        padding: 4px;
                        color: {PALETTE_BLACK};
                    }}
                    QMenu::item {{
                        padding: 5px 14px;
                        border-radius: 5px;
                    }}
                    QMenu::item:selected {{
                        background-color: rgba(194, 65, 12, 20);
                        color: {PALETTE_ORANGE_DEEP};
                    }}
                    QMenu::separator {{
                        height: 1px;
                        background: #E4E4E7;
                        margin: 4px 6px;
                    }}
                """)

            st = get_active_capture_status()
            active_norm = (
                os.path.normcase(os.path.normpath(str(st["dir_path"])))
                if st["dir_path"] is not None
                else ""
            )
            limit = st["limit"]
            root_dir = st["root_dir"]

            shown_norms = set()

            # 1) Existing archive folders in current root directory
            root_folders = list_archive_folders_in_root(root_dir, max_items=10)
            if root_folders:
                hdr = menu.addAction(f"── {root_dir.name} 下的归档 ──")
                hdr.setEnabled(False)
                for p in root_folders:
                    norm_p = os.path.normcase(os.path.normpath(str(p)))
                    shown_norms.add(norm_p)
                    cnt = count_images_in_archive(p)
                    mark = "✓ " if norm_p == active_norm else "   "
                    act = menu.addAction(f"{mark}{p.name}  ({cnt}/{limit})")
                    act.triggered.connect(lambda checked=False, target=p: self.switch_to_existing_folder(target))

            # 2) Recent folders from other parent directories
            recent_others = []
            for raw_p in load_recent_capture_dirs():
                p = Path(raw_p)
                if not p.is_dir():
                    continue
                norm_p = os.path.normcase(os.path.normpath(str(p)))
                if norm_p in shown_norms:
                    continue
                shown_norms.add(norm_p)
                recent_others.append(p)

            if recent_others:
                menu.addSeparator()
                hdr2 = menu.addAction("── 最近使用过的其他位置 ──")
                hdr2.setEnabled(False)
                for p in recent_others[:6]:
                    norm_p = os.path.normcase(os.path.normpath(str(p)))
                    cnt = count_images_in_archive(p)
                    mark = "✓ " if norm_p == active_norm else "   "
                    parent_lbl = p.parent.name or str(p.parent)
                    act = menu.addAction(f"{mark}{parent_lbl}/{p.name}  ({cnt}/{limit})")
                    act.triggered.connect(lambda checked=False, target=p: self.switch_to_existing_folder(target))

            if root_folders or recent_others:
                menu.addSeparator()

            act_pick = menu.addAction("📂 选择任意文件夹作为保存位置...")
            act_pick.triggered.connect(self.act_pick_any_target_folder)

            act_root = menu.addAction("📁 更改默认保存父目录...")
            act_root.triggered.connect(self.act_choose_root_dir)

            act_new = menu.addAction("✨ 立即新建归档目录")
            act_new.triggered.connect(self.act_force_new_capture_folder)

            pos = anchor_btn.mapToGlobal(QPoint(0, anchor_btn.height() + 4))
            if hasattr(menu, "exec"):
                menu.exec(pos)
            else:
                menu.exec_(pos)
        finally:
            self.is_popup_menu_open = False
            self._prev_mouse_down = False

    def apply_transparency_theme(self, transparency: int, save: bool = True):
        try:
            t = clamp_transparency(transparency)
            self.transparency = t
            opacity_pct = 100 - t
            is_dark = (t > 0)

            if t == 0:
                self.opacity_val_lbl.setText("0% (白底)")
            elif t == 95:
                self.opacity_val_lbl.setText("95% (最低5%)")
            else:
                self.opacity_val_lbl.setText(f"{t}% (可见{opacity_pct}%)")

            rose_accent = PALETTE_ROSE_LIGHT if is_dark else PALETTE_ROSE
            orange_accent = PALETTE_ORANGE_LIGHT if is_dark else PALETTE_ORANGE
            rose_pill_bg = "rgba(244, 63, 94, 34)" if is_dark else "rgba(225, 29, 72, 24)"
            orange_pill_bg = "rgba(251, 146, 60, 34)" if is_dark else "rgba(194, 65, 12, 22)"

            title_fg = "#F4F4F5" if is_dark else PALETTE_BLACK
            self.cp_title_lbl.setStyleSheet(f"{FONT_STYLE_BASE} color: {title_fg}; background: transparent;")
            self.limit_title_lbl.setStyleSheet(f"{FONT_STYLE_BASE} color: {title_fg}; background: transparent;")
            self.save_title_lbl.setStyleSheet(f"{FONT_STYLE_BASE} color: {title_fg}; background: transparent;")

            self.opacity_val_lbl.setStyleSheet(
                f"{FONT_STYLE_BASE} color: {rose_accent}; background: {rose_pill_bg}; "
                f"border-radius: 5px; padding: 2px 6px;"
            )
            self.limit_val_lbl.setStyleSheet(
                f"{FONT_STYLE_BASE} color: {orange_accent}; background: {orange_pill_bg}; "
                f"border-radius: 5px; padding: 2px 6px;"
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
                    border: 2px solid {orange_accent};
                }}
            """)

            p_bg = "rgba(255, 255, 255, 18)" if is_dark else "rgba(24, 24, 27, 14)"
            p_fg = "#E4E4F7" if is_dark else PALETTE_BLACK
            p_hv = "rgba(244, 63, 94, 34)" if is_dark else "rgba(225, 29, 72, 24)"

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
                    btn.setStyleSheet(f"""
                        QPushButton {{
                            {FONT_STYLE_BASE}
                            background-color: {p_bg};
                            color: {p_fg};
                            border: none;
                            border-radius: 5px;
                            padding: 3px 6px;
                        }}
                        QPushButton:hover {{
                            background-color: {p_hv};
                            color: {rose_accent};
                        }}
                    """)

            for l_btn, c_val in self.limit_preset_buttons:
                if c_val == self.max_images_per_md:
                    l_btn.setStyleSheet(f"""
                        QPushButton {{
                            {FONT_STYLE_BASE}
                            background-color: {PALETTE_ORANGE};
                            color: #FFFFFF;
                            border: none;
                            border-radius: 5px;
                            padding: 3px 6px;
                        }}
                    """)
                else:
                    l_btn.setStyleSheet(f"""
                        QPushButton {{
                            {FONT_STYLE_BASE}
                            background-color: {p_bg};
                            color: {p_fg};
                            border: none;
                            border-radius: 5px;
                            padding: 3px 6px;
                        }}
                        QPushButton:hover {{
                            background-color: {orange_pill_bg};
                            color: {orange_accent};
                        }}
                    """)

            input_bg = "rgba(255, 255, 255, 22)" if is_dark else "#FFFFFF"
            input_border = "rgba(255, 255, 255, 42)" if is_dark else "#D4D4D8"

            self.max_img_spin.setStyleSheet(f"""
                QSpinBox {{
                    {FONT_STYLE_BASE}
                    background-color: {input_bg};
                    color: {title_fg};
                    border: 1px solid {input_border};
                    border-radius: 5px;
                    padding: 2px 6px;
                }}
                QSpinBox:focus {{
                    border: 1px solid {orange_accent};
                }}
            """)

            self.custom_name_edit.setStyleSheet(f"""
                QLineEdit {{
                    {FONT_STYLE_BASE}
                    background-color: {input_bg};
                    color: {title_fg};
                    border: 1px solid {input_border};
                    border-radius: 5px;
                    padding: 2px 6px;
                }}
                QLineEdit:focus {{
                    border: 1px solid {orange_accent};
                }}
            """)

            orange_btn_style = f"""
                QPushButton {{
                    {FONT_STYLE_BASE}
                    background-color: {orange_pill_bg};
                    color: {orange_accent};
                    border: none;
                    border-radius: 5px;
                    padding: 2px 8px;
                }}
                QPushButton:hover {{
                    background-color: {PALETTE_ORANGE};
                    color: #FFFFFF;
                }}
            """
            subtle_btn_style = f"""
                QPushButton {{
                    {FONT_STYLE_BASE}
                    background-color: {p_bg};
                    color: {p_fg};
                    border: none;
                    border-radius: 5px;
                    padding: 2px 7px;
                }}
                QPushButton:hover {{
                    background-color: {orange_pill_bg};
                    color: {orange_accent};
                }}
            """
            rose_btn_style = f"""
                QPushButton {{
                    {FONT_STYLE_BASE}
                    background-color: {rose_pill_bg};
                    color: {rose_accent};
                    border: none;
                    border-radius: 5px;
                    padding: 2px 8px;
                }}
                QPushButton:hover {{
                    background-color: {PALETTE_ROSE};
                    color: #FFFFFF;
                }}
            """

            self.new_folder_btn.setStyleSheet(orange_btn_style)
            self.apply_name_btn.setStyleSheet(orange_btn_style)
            self.browse_root_btn.setStyleSheet(subtle_btn_style)
            self.setting_switch_btn.setStyleSheet(subtle_btn_style)
            self.bar_switch_btn.setStyleSheet(subtle_btn_style)
            self.bar_open_btn.setStyleSheet(subtle_btn_style)
            self.reset_default_btn.setStyleSheet(rose_btn_style)

            if not is_dark:
                self.shadow.setEnabled(True)
                self.card.setStyleSheet(f"""
                    QWidget#menuCard {{
                        {FONT_STYLE_BASE}
                        background-color: #FFFFFF;
                        border: none;
                        border-radius: 12px;
                    }}
                """)
                badge_bg = PALETTE_BLACK
                badge_fg = "#FFFFFF"
                dir_fg = PALETTE_BLACK_SUB
                ctrl_bg = "#F4F4F5"
                ctrl_hv = "#E4E4E7"
                text_fg = PALETTE_BLACK
                cp_bg = "#FAFAFA"
                cp_border = "1px solid #E4E4E7"
                tb_bg = "#FAFAFA"
                tb_border = "1px solid #E4E4E7"
                div_col = "#E4E4E7"
                cap_bg = "rgba(225, 29, 72, 22)"
                cap_hv = "rgba(225, 29, 72, 38)"
                cap_fg = PALETTE_ROSE_DEEP
                btn_bg = "#F4F4F5"
                btn_hv = "rgba(194, 65, 12, 22)"
                btn_hv_fg = PALETTE_ORANGE_DEEP
            else:
                self.shadow.setEnabled(False)
                card_alpha = max(13, int(round(255 * opacity_pct / 100.0)))
                edge_alpha = max(16, min(52, int(card_alpha * 0.22)))
                sub_alpha = max(14, min(32, int(card_alpha * 0.16)))
                sub_hv = max(24, min(52, int(card_alpha * 0.26)))

                self.card.setStyleSheet(f"""
                    QWidget#menuCard {{
                        {FONT_STYLE_BASE}
                        background-color: rgba(18, 20, 24, {card_alpha});
                        border: 1px solid rgba(255, 255, 255, {edge_alpha});
                        border-radius: 12px;
                    }}
                """)
                badge_bg = f"rgba(255, 255, 255, {max(20, min(46, int(card_alpha * 0.20)))})"
                badge_fg = "#F4F4F5"
                dir_fg = "#A1A1AA"
                ctrl_bg = f"rgba(255, 255, 255, {sub_alpha})"
                ctrl_hv = f"rgba(255, 255, 255, {sub_hv})"
                text_fg = "#F4F4F5"
                cp_bg = f"rgba(255, 255, 255, {max(14, min(34, int(card_alpha * 0.16)))})"
                cp_border = f"1px solid rgba(255, 255, 255, {max(16, min(46, int(card_alpha * 0.20)))})"
                tb_bg = f"rgba(255, 255, 255, {max(12, min(28, int(card_alpha * 0.13)))})"
                tb_border = f"1px solid rgba(255, 255, 255, {max(14, min(38, int(card_alpha * 0.18)))})"
                div_col = "rgba(255, 255, 255, 28)"
                cap_bg = "rgba(244, 63, 94, 42)"
                cap_hv = "rgba(244, 63, 94, 64)"
                cap_fg = "#FFE4E6"
                btn_bg = ctrl_bg
                btn_hv = "rgba(251, 146, 60, 32)"
                btn_hv_fg = PALETTE_ORANGE_LIGHT

            self.badge_lbl.setStyleSheet(
                f"{FONT_STYLE_BASE} color: {badge_fg}; background: {badge_bg}; "
                f"border-radius: 5px; padding: 2px 8px;"
            )
            self.dir_label.setStyleSheet(f"{FONT_STYLE_BASE} color: {dir_fg}; background: transparent;")
            self.active_folder_lbl.setStyleSheet(f"{FONT_STYLE_BASE} color: {dir_fg}; background: transparent;")
            self.root_tag_lbl.setStyleSheet(f"{FONT_STYLE_BASE} color: {dir_fg}; background: transparent;")
            self.name_tag_lbl.setStyleSheet(f"{FONT_STYLE_BASE} color: {dir_fg}; background: transparent;")
            self.root_path_lbl.setStyleSheet(f"{FONT_STYLE_BASE} color: {text_fg}; background: transparent;")
            self.target_name_lbl.setStyleSheet(f"{FONT_STYLE_BASE} color: {text_fg}; background: transparent;")
            self.hint_lbl.setStyleSheet(f"{FONT_STYLE_BASE} color: {dir_fg}; background: transparent;")

            if self.is_setting_open:
                s_bg = "rgba(244, 63, 94, 42)" if is_dark else "rgba(225, 29, 72, 26)"
                s_fg = rose_accent
            else:
                s_bg = ctrl_bg
                s_fg = text_fg

            self.setting_btn.setStyleSheet(f"""
                QPushButton {{
                    {FONT_STYLE_BASE}
                    background-color: {s_bg};
                    color: {s_fg};
                    border: none;
                    border-radius: 6px;
                    padding: 3px 8px;
                }}
                QPushButton:hover {{
                    background-color: {ctrl_hv};
                    color: {rose_accent};
                }}
            """)

            self.close_x_btn.setStyleSheet(f"""
                QPushButton {{
                    {FONT_STYLE_BASE}
                    background-color: transparent;
                    color: {dir_fg};
                    border: none;
                    border-radius: 6px;
                }}
                QPushButton:hover {{
                    background-color: rgba(225, 29, 72, 32);
                    color: {rose_accent};
                }}
            """)

            self.setting_panel.setStyleSheet(f"""
                QFrame#settingPanel {{
                    background-color: {cp_bg};
                    border: {cp_border};
                    border-radius: 8px;
                }}
            """)

            self.target_bar.setStyleSheet(f"""
                QFrame#targetBar {{
                    background-color: {tb_bg};
                    border: {tb_border};
                    border-radius: 7px;
                }}
            """)

            self.cp_divider.setStyleSheet(f"background-color: {div_col}; border: none;")
            self.cp_divider2.setStyleSheet(f"background-color: {div_col}; border: none;")
            self.divider.setStyleSheet(f"background-color: {div_col}; border: none;")

            self.btn_capture.setStyleSheet(f"""
                QPushButton {{
                    {FONT_STYLE_BASE}
                    background-color: {cap_bg};
                    border: none;
                    border-radius: 8px;
                    padding: 9px 12px;
                    text-align: left;
                    color: {cap_fg};
                }}
                QPushButton:hover {{
                    background-color: {cap_hv};
                }}
            """)

            archive_style = f"""
                QPushButton {{
                    {FONT_STYLE_BASE}
                    background-color: {btn_bg};
                    border: none;
                    border-radius: 7px;
                    padding: 8px 12px;
                    text-align: left;
                    color: {text_fg};
                }}
                QPushButton:hover {{
                    background-color: {btn_hv};
                    color: {btn_hv_fg};
                }}
            """
            for b in self.archive_buttons:
                b.setStyleSheet(archive_style)

            cancel_bg = "rgba(244, 63, 94, 32)" if is_dark else "rgba(225, 29, 72, 20)"
            cancel_hv = "rgba(244, 63, 94, 52)" if is_dark else "rgba(225, 29, 72, 38)"
            self.btn_cancel.setStyleSheet(f"""
                QPushButton {{
                    {FONT_STYLE_BASE}
                    background-color: {cancel_bg};
                    border: none;
                    border-radius: 6px;
                    color: {rose_accent};
                    padding: 4px 12px;
                }}
                QPushButton:hover {{
                    background-color: {cancel_hv};
                }}
            """)

            st = get_active_capture_status()
            self._update_target_count_pill_style(st["count"], st["limit"])

            if save:
                self.save_config_timer.start(220)
        except Exception as e:
            log(f"apply_transparency_theme error: {e}")

    # --- Drag-to-Move & Outside-Click Dismissal ---
    def _check_outside_click(self):
        try:
            if not self.isVisible() or self.is_file_dialog_open or self.is_popup_menu_open:
                self._prev_mouse_down = False
                return

            l_down = bool(user32.GetAsyncKeyState(0x01) & 0x8000)
            r_down = bool(user32.GetAsyncKeyState(0x02) & 0x8000)
            m_down = bool(user32.GetAsyncKeyState(0x04) & 0x8000)
            any_down = l_down or r_down or m_down

            if any_down and not self._prev_mouse_down:
                self._prev_mouse_down = True
                if not self.frameGeometry().contains(QCursor.pos()):
                    self.hide()
                    return
            elif not any_down:
                self._prev_mouse_down = False
        except Exception:
            pass

    def hideEvent(self, event):
        self.outside_click_timer.stop()
        self.live_refresh_timer.stop()
        self._is_dragging = False
        self._drag_offset = None
        self._prev_mouse_down = False
        super().hideEvent(event)

    def eventFilter(self, obj, event):
        try:
            if not self.isVisible():
                return super().eventFilter(obj, event)

            ev_type = event.type()
            if ev_type in (EV_MOUSE_MOVE, EV_MOUSE_PRESS, EV_MOUSE_RELEASE):
                if isinstance(obj, QWidget) and (obj is self or self.isAncestorOf(obj)):
                    gpos = event.globalPosition().toPoint() if hasattr(event, "globalPosition") else event.globalPos()
                    lpos = self.mapFromGlobal(gpos)

                    if ev_type == EV_MOUSE_PRESS and event.button() == MOUSE_LEFT:
                        child = self.childAt(lpos)
                        if not isinstance(child, (QPushButton, QSlider, QAbstractSpinBox, QLineEdit)):
                            self._is_dragging = True
                            self._drag_offset = gpos - self.frameGeometry().topLeft()
                            return True
                    elif ev_type == EV_MOUSE_MOVE and self._is_dragging and self._drag_offset is not None:
                        self.move(gpos - self._drag_offset)
                        return True
                    elif ev_type == EV_MOUSE_RELEASE and event.button() == MOUSE_LEFT and self._is_dragging:
                        self._is_dragging = False
                        self._drag_offset = None
                        return True
        except Exception:
            pass

        return super().eventFilter(obj, event)

    def open_menu(self, context: dict):
        try:
            self.context_data = context or {}
            target_dir = self.context_data.get("dir", str(get_pictures_dir()))
            folder_name = Path(target_dir).name or target_dir
            self.dir_label.setText(folder_name)

            self.sync_setting_inputs()
            self.refresh_active_folder_badge(force_tray=True)
            self.apply_transparency_theme(self.transparency, save=False)

            selected_files = self.context_data.get("selected", [])
            if selected_files:
                self.btn1.setText(f"[2] 选中项 ({len(selected_files)} 张)")
            else:
                self.btn1.setText("[2] 资源管理器选中项")

            folder_imgs = []
            try:
                for ext in ("*.png", "*.jpg", "*.jpeg", "*.webp", "*.bmp"):
                    folder_imgs.extend(Path(target_dir).glob(ext))
            except Exception:
                pass
            self.btn2.setText(f"[3] 当前目录全部 ({len(folder_imgs)} 张)")
            self.context_data["folder_imgs"] = [str(x) for x in folder_imgs]

            clip_desc = "空"
            if HAS_PIL:
                try:
                    c = ImageGrab.grabclipboard()
                    if isinstance(c, list):
                        clip_desc = f"{len(c)} 张"
                    elif isinstance(c, Image.Image):
                        clip_desc = "截图"
                except Exception:
                    pass
            self.btn3.setText(f"[4] 剪贴板 ({clip_desc})")

            self.adjustSize()

            pt = wintypes.POINT()
            if user32.GetCursorPos(ctypes.byref(pt)):
                cx, cy = pt.x, pt.y
            else:
                cpos = QCursor.pos()
                cx, cy = cpos.x(), cpos.y()

            target_screen = QApplication.screenAt(QPoint(cx, cy)) or QApplication.primaryScreen()
            if target_screen is not None:
                avail = target_screen.availableGeometry()
                pos_x = max(avail.left() + 10, min(cx - self.width() // 2, avail.right() - self.width() - 10))
                pos_y = max(avail.top() + 10, min(cy - self.height() - 16, avail.bottom() - self.height() - 10))
                if pos_y < avail.top() + 10:
                    pos_y = avail.top() + 10
                self.move(pos_x, pos_y)

            self._prev_mouse_down = bool(
                (user32.GetAsyncKeyState(0x01) & 0x8000)
                or (user32.GetAsyncKeyState(0x02) & 0x8000)
                or (user32.GetAsyncKeyState(0x04) & 0x8000)
            )

            self.show()
            self.raise_()
            self.activateWindow()
            self.outside_click_timer.start()
            self.live_refresh_timer.start()
        except Exception as e:
            log(f"open_menu error: {e}")

    def open_with_setting_panel(self):
        if not self.isVisible():
            self.open_menu({})
        self.is_setting_open = True
        self.setting_panel.setVisible(True)
        self.sync_setting_inputs()
        self.refresh_active_folder_badge(force_tray=True)
        self.apply_transparency_theme(self.transparency, save=False)
        self.adjustSize()

    # --- Menu Actions ---
    def act_capture_and_upload(self):
        self.hide()
        self.main_app.start_alt_semicolon_capture()

    def act_explorer_selected(self):
        self.hide()
        sel = self.context_data.get("selected", [])
        if sel:
            self.main_app.process_archive([Path(x) for x in sel], open_markdown=True)
        else:
            self.act_browse()

    def act_folder_all(self):
        self.hide()
        imgs = self.context_data.get("folder_imgs", [])
        if imgs:
            self.main_app.process_archive([Path(x) for x in imgs], open_markdown=True)
        else:
            g_bridge.show_toast_signal.emit("当前目录未发现图片", 1800, "error")

    def act_clipboard(self):
        self.hide()
        if HAS_PIL:
            try:
                c = ImageGrab.grabclipboard()
                if isinstance(c, list):
                    valid = [Path(str(x)) for x in c if Path(str(x)).is_file()]
                    if valid:
                        self.main_app.process_archive(valid, open_markdown=True)
                        return
                elif isinstance(c, Image.Image):
                    self.main_app.process_archive([], clip_bitmap=c, open_markdown=True)
                    return
            except Exception as e:
                log(f"act_clipboard error: {e}")
        g_bridge.show_toast_signal.emit("剪贴板未检测到有效图像", 1800, "error")

    def act_browse(self):
        self.is_file_dialog_open = True
        self.hide()
        try:
            files, _ = QFileDialog.getOpenFileNames(
                None,
                "选择需要 Google Lens 归档的图片",
                str(get_pictures_dir()),
                "Images (*.png *.jpg *.jpeg *.webp *.bmp *.gif)",
            )
            if files:
                self.main_app.process_archive([Path(x) for x in files], open_markdown=True)
        finally:
            self.is_file_dialog_open = False


# ------------------------------------------------------------------------------
# 4. Dedicated Pause-Mode Save Location Manager Panel (Gray Icon Only)
# ------------------------------------------------------------------------------
def _count_pause_seq_images(target_dir: Path) -> int:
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


class PauseSaveManagerDialog(QWidget):
    CARD_WIDTH = 368

    def __init__(self, main_app):
        super().__init__()
        self.main_app = main_app
        self.transparency = load_saved_transparency()
        self.is_file_dialog_open = False
        self._is_dragging = False
        self._drag_offset = None
        self._prev_mouse_down = False
        self._last_view_sig = None
        self._last_recent_sig = None

        self.setWindowFlags(FLAG_FRAMELESS_TOOL)
        self.setAttribute(WA_TRANSLUCENT)
        self.setMouseTracking(True)

        self.outside_click_timer = QTimer(self)
        self.outside_click_timer.setInterval(35)
        self.outside_click_timer.timeout.connect(self._check_outside_click)

        self.live_refresh_timer = QTimer(self)
        self.live_refresh_timer.setInterval(900)
        self.live_refresh_timer.timeout.connect(self._poll_live_status)

        self.init_ui()
        self.apply_theme()
        QApplication.instance().installEventFilter(self)

    def init_ui(self):
        self.layout_outer = QVBoxLayout(self)
        self.layout_outer.setContentsMargins(12, 12, 12, 12)

        self.card = QWidget(self)
        self.card.setObjectName("pauseMgrCard")
        self.card.setFixedWidth(self.CARD_WIDTH)
        self.card.setMouseTracking(True)

        self.shadow = QGraphicsDropShadowEffect(self)
        self.shadow.setBlurRadius(26)
        self.shadow.setColor(QColor(24, 24, 27, 48))
        self.shadow.setOffset(0, 6)
        self.card.setGraphicsEffect(self.shadow)

        self.card_layout = QVBoxLayout(self.card)
        self.card_layout.setContentsMargins(14, 12, 14, 12)
        self.card_layout.setSpacing(8)

        # --- Draggable Header ---
        self.header_bar = QWidget(self.card)
        self.header_bar.setCursor(CURSOR_SIZEALL)
        header_layout = QHBoxLayout(self.header_bar)
        header_layout.setContentsMargins(2, 0, 2, 0)
        header_layout.setSpacing(7)

        self.badge_lbl = QLabel("PAUSE", self.header_bar)
        self.badge_lbl.setFont(make_ui_font(8.0, bold=True))

        self.title_lbl = QLabel("暂停保存位置管理", self.header_bar)
        self.title_lbl.setFont(make_ui_font(8.8, bold=True))

        self.close_x_btn = QPushButton("×", self.header_bar)
        self.close_x_btn.setFixedSize(24, 24)
        self.close_x_btn.setCursor(CURSOR_POINTER)
        self.close_x_btn.setToolTip("关闭 (Esc)")
        self.close_x_btn.setFont(make_ui_font(12, bold=True))
        self.close_x_btn.clicked.connect(self.hide)

        header_layout.addWidget(self.badge_lbl)
        header_layout.addWidget(self.title_lbl)
        header_layout.addStretch(1)
        header_layout.addWidget(self.close_x_btn)
        self.card_layout.addWidget(self.header_bar)

        # --- Current Target Status Card ---
        self.info_box = QFrame(self.card)
        self.info_box.setObjectName("pauseInfoBox")
        info_layout = QVBoxLayout(self.info_box)
        info_layout.setContentsMargins(10, 9, 10, 9)
        info_layout.setSpacing(5)

        info_top = QHBoxLayout()
        info_top.setContentsMargins(0, 0, 0, 0)
        info_top.setSpacing(6)

        self.mode_pill_lbl = QLabel("默认 · 桌面根目录", self.info_box)
        self.mode_pill_lbl.setFont(make_ui_font(7.5, bold=True))

        self.seq_count_lbl = QLabel("已有 0 张", self.info_box)
        self.seq_count_lbl.setFont(make_ui_font(7.5, bold=False))

        self.next_name_lbl = QLabel("001-20270101.png", self.info_box)
        self.next_name_lbl.setFont(make_ui_font(7.6, bold=True))

        info_top.addWidget(self.mode_pill_lbl)
        info_top.addWidget(self.seq_count_lbl)
        info_top.addStretch(1)
        info_top.addWidget(self.next_name_lbl)
        info_layout.addLayout(info_top)

        self.cur_path_lbl = QLabel("", self.info_box)
        self.cur_path_lbl.setFont(make_ui_font(7.9, bold=False))
        info_layout.addWidget(self.cur_path_lbl)

        self.fallback_warn_lbl = QLabel("", self.info_box)
        self.fallback_warn_lbl.setFont(make_ui_font(7.4, bold=False))
        self.fallback_warn_lbl.setVisible(False)
        info_layout.addWidget(self.fallback_warn_lbl)

        self.card_layout.addWidget(self.info_box)

        # --- Primary Action Buttons ---
        action_row = QHBoxLayout()
        action_row.setContentsMargins(0, 0, 0, 0)
        action_row.setSpacing(6)

        self.btn_pick = QPushButton("选择文件夹...", self.card)
        self.btn_pick.setCursor(CURSOR_POINTER)
        self.btn_pick.setToolTip("浏览并设置任意保存目录")
        self.btn_pick.setFont(make_ui_font(8.0, bold=True))
        self.btn_pick.clicked.connect(self.act_choose_folder)

        self.btn_reset = QPushButton("恢复桌面默认", self.card)
        self.btn_reset.setCursor(CURSOR_POINTER)
        self.btn_reset.setToolTip("一键切回默认位置：桌面根目录")
        self.btn_reset.setFont(make_ui_font(8.0, bold=True))
        self.btn_reset.clicked.connect(self.act_reset_default)

        self.btn_open = QPushButton("打开目录", self.card)
        self.btn_open.setCursor(CURSOR_POINTER)
        self.btn_open.setToolTip("在资源管理器中打开当前暂停保存位置")
        self.btn_open.setFont(make_ui_font(8.0, bold=False))
        self.btn_open.clicked.connect(self.act_open_current_dir)

        action_row.addWidget(self.btn_pick, 1)
        action_row.addWidget(self.btn_reset, 1)
        action_row.addWidget(self.btn_open)
        self.card_layout.addLayout(action_row)

        # --- Quick Path / Subfolder Input Row ---
        path_row = QHBoxLayout()
        path_row.setContentsMargins(0, 0, 0, 0)
        path_row.setSpacing(5)

        self.path_edit = QLineEdit(self.card)
        self.path_edit.setPlaceholderText("粘贴完整路径，或输入新建子文件夹名")
        self.path_edit.setFont(make_ui_font(7.8, bold=False))
        self.path_edit.returnPressed.connect(self.act_apply_path_input)

        self.btn_apply_path = QPushButton("应用", self.card)
        self.btn_apply_path.setCursor(CURSOR_POINTER)
        self.btn_apply_path.setToolTip("完整路径不存在将自动创建；纯名称将在当前目录下新建子文件夹")
        self.btn_apply_path.setFont(make_ui_font(7.8, bold=True))
        self.btn_apply_path.clicked.connect(self.act_apply_path_input)

        path_row.addWidget(self.path_edit, 1)
        path_row.addWidget(self.btn_apply_path)
        self.card_layout.addLayout(path_row)

        self.divider = QFrame(self.card)
        self.divider.setFixedHeight(1)
        self.card_layout.addWidget(self.divider)

        # --- Recent Custom Locations Section ---
        recent_hdr = QHBoxLayout()
        recent_hdr.setContentsMargins(2, 0, 2, 0)
        recent_hdr.setSpacing(6)

        self.recent_title_lbl = QLabel("最近自定义位置", self.card)
        self.recent_title_lbl.setFont(make_ui_font(8.0, bold=True))

        self.recent_count_lbl = QLabel("0", self.card)
        self.recent_count_lbl.setFont(make_ui_font(7.4, bold=False))

        self.btn_clear_recent = QPushButton("清空", self.card)
        self.btn_clear_recent.setCursor(CURSOR_POINTER)
        self.btn_clear_recent.setToolTip("清空最近自定义位置记录（不影响当前生效目录）")
        self.btn_clear_recent.setFont(make_ui_font(7.4, bold=True))
        self.btn_clear_recent.clicked.connect(self.act_clear_recent_dirs)

        recent_hdr.addWidget(self.recent_title_lbl)
        recent_hdr.addWidget(self.recent_count_lbl)
        recent_hdr.addStretch(1)
        recent_hdr.addWidget(self.btn_clear_recent)
        self.card_layout.addLayout(recent_hdr)

        self.recent_panel = QFrame(self.card)
        self.recent_panel.setObjectName("pauseRecentPanel")
        self.recent_list_layout = QVBoxLayout(self.recent_panel)
        self.recent_list_layout.setContentsMargins(6, 6, 6, 6)
        self.recent_list_layout.setSpacing(4)
        self.card_layout.addWidget(self.recent_panel)

        # --- Footer ---
        footer = QHBoxLayout()
        footer.setContentsMargins(2, 2, 2, 0)
        footer.setSpacing(6)

        self.hint_lbl = QLabel("全局累计编号 · 固定 .png · Esc 关闭", self.card)
        self.hint_lbl.setFont(make_ui_font(7.4, bold=False))

        self.btn_close = QPushButton("关闭", self.card)
        self.btn_close.setCursor(CURSOR_POINTER)
        self.btn_close.setFont(make_ui_font(8.0, bold=True))
        self.btn_close.clicked.connect(self.hide)

        footer.addWidget(self.hint_lbl)
        footer.addStretch(1)
        footer.addWidget(self.btn_close)
        self.card_layout.addLayout(footer)

        self.layout_outer.addWidget(self.card)
        QShortcut(QKeySequence("Esc"), self, self.hide)

    def _clear_recent_rows(self):
        while self.recent_list_layout.count():
            item = self.recent_list_layout.takeAt(0)
            w = item.widget()
            if w is not None:
                w.deleteLater()

    def _notify_main_app_changed(self):
        if hasattr(self.main_app, "on_pause_save_dir_changed"):
            self.main_app.on_pause_save_dir_changed()

    def _poll_live_status(self):
        if not self.isVisible():
            return
        if not getattr(self.main_app, "_pause_lens_upload", False):
            self.hide()
            return
        self.refresh_view(force=False)

    def apply_theme(self):
        self.transparency = load_saved_transparency()
        t = clamp_transparency(self.transparency)
        opacity_pct = 100 - t
        is_dark = (t > 0)

        rose_accent = PALETTE_ROSE_LIGHT if is_dark else PALETTE_ROSE
        orange_accent = PALETTE_ORANGE_LIGHT if is_dark else PALETTE_ORANGE
        rose_pill_bg = "rgba(244, 63, 94, 34)" if is_dark else "rgba(225, 29, 72, 24)"
        orange_pill_bg = "rgba(251, 146, 60, 34)" if is_dark else "rgba(194, 65, 12, 22)"
        neutral_bg = "rgba(255, 255, 255, 18)" if is_dark else "#F4F4F5"
        neutral_hv = "rgba(255, 255, 255, 30)" if is_dark else "#E4E4E7"
        disabled_fg = "#71717A" if is_dark else "#A1A1AA"

        if not is_dark:
            self.shadow.setEnabled(True)
            self.card.setStyleSheet(f"""
                QWidget#pauseMgrCard {{
                    {FONT_STYLE_BASE}
                    background-color: #FFFFFF;
                    border: none;
                    border-radius: 12px;
                }}
            """)
            title_fg = PALETTE_BLACK
            sub_fg = PALETTE_BLACK_SUB
            box_bg = "#FAFAFA"
            box_border = "1px solid #E4E4E7"
            div_col = "#E4E4E7"
            input_bg = "#FFFFFF"
            input_border = "#D4D4D8"
            badge_bg = "#E4E4E7"
            badge_fg = PALETTE_BLACK
        else:
            self.shadow.setEnabled(False)
            card_alpha = max(13, int(round(255 * opacity_pct / 100.0)))
            edge_alpha = max(16, min(52, int(card_alpha * 0.22)))
            sub_alpha = max(14, min(34, int(card_alpha * 0.16)))
            self.card.setStyleSheet(f"""
                QWidget#pauseMgrCard {{
                    {FONT_STYLE_BASE}
                    background-color: rgba(18, 20, 24, {card_alpha});
                    border: 1px solid rgba(255, 255, 255, {edge_alpha});
                    border-radius: 12px;
                }}
            """)
            title_fg = "#F4F4F5"
            sub_fg = "#A1A1AA"
            box_bg = f"rgba(255, 255, 255, {sub_alpha})"
            box_border = f"1px solid rgba(255, 255, 255, {max(16, min(44, int(card_alpha * 0.20)))})"
            div_col = "rgba(255, 255, 255, 28)"
            input_bg = "rgba(255, 255, 255, 22)"
            input_border = "rgba(255, 255, 255, 42)"
            badge_bg = "rgba(161, 161, 170, 48)"
            badge_fg = "#F4F4F5"

        self.badge_lbl.setStyleSheet(
            f"{FONT_STYLE_BASE} color: {badge_fg}; background: {badge_bg}; "
            f"border-radius: 5px; padding: 2px 7px;"
        )
        self.title_lbl.setStyleSheet(f"{FONT_STYLE_BASE} color: {title_fg}; background: transparent;")
        self.cur_path_lbl.setStyleSheet(f"{FONT_STYLE_BASE} color: {title_fg}; background: transparent;")
        self.seq_count_lbl.setStyleSheet(f"{FONT_STYLE_BASE} color: {sub_fg}; background: transparent;")
        self.recent_title_lbl.setStyleSheet(f"{FONT_STYLE_BASE} color: {title_fg}; background: transparent;")
        self.recent_count_lbl.setStyleSheet(f"{FONT_STYLE_BASE} color: {sub_fg}; background: transparent;")
        self.hint_lbl.setStyleSheet(f"{FONT_STYLE_BASE} color: {sub_fg}; background: transparent;")
        self.fallback_warn_lbl.setStyleSheet(f"{FONT_STYLE_BASE} color: {rose_accent}; background: transparent;")

        self.next_name_lbl.setStyleSheet(
            f"{FONT_STYLE_BASE} color: {orange_accent}; background: {orange_pill_bg}; "
            f"border-radius: 5px; padding: 2px 6px;"
        )

        self.info_box.setStyleSheet(f"""
            QFrame#pauseInfoBox {{
                background-color: {box_bg};
                border: {box_border};
                border-radius: 8px;
            }}
        """)
        self.recent_panel.setStyleSheet(f"""
            QFrame#pauseRecentPanel {{
                background-color: {box_bg};
                border: {box_border};
                border-radius: 8px;
            }}
        """)
        self.divider.setStyleSheet(f"background-color: {div_col}; border: none;")

        self.close_x_btn.setStyleSheet(f"""
            QPushButton {{
                {FONT_STYLE_BASE}
                background-color: transparent;
                color: {sub_fg};
                border: none;
                border-radius: 6px;
            }}
            QPushButton:hover {{
                background-color: rgba(225, 29, 72, 32);
                color: {rose_accent};
            }}
        """)

        self.btn_pick.setStyleSheet(f"""
            QPushButton {{
                {FONT_STYLE_BASE}
                background-color: {orange_pill_bg};
                color: {orange_accent};
                border: none;
                border-radius: 7px;
                padding: 6px 10px;
            }}
            QPushButton:hover {{
                background-color: {PALETTE_ORANGE};
                color: #FFFFFF;
            }}
        """)
        self.btn_reset.setStyleSheet(f"""
            QPushButton {{
                {FONT_STYLE_BASE}
                background-color: {rose_pill_bg};
                color: {rose_accent};
                border: none;
                border-radius: 7px;
                padding: 6px 10px;
            }}
            QPushButton:hover {{
                background-color: {PALETTE_ROSE};
                color: #FFFFFF;
            }}
            QPushButton:disabled {{
                background-color: {neutral_bg};
                color: {disabled_fg};
            }}
        """)
        self.btn_open.setStyleSheet(f"""
            QPushButton {{
                {FONT_STYLE_BASE}
                background-color: {neutral_bg};
                color: {title_fg};
                border: none;
                border-radius: 7px;
                padding: 6px 10px;
            }}
            QPushButton:hover {{
                background-color: {orange_pill_bg};
                color: {orange_accent};
            }}
        """)
        self.path_edit.setStyleSheet(f"""
            QLineEdit {{
                {FONT_STYLE_BASE}
                background-color: {input_bg};
                color: {title_fg};
                border: 1px solid {input_border};
                border-radius: 6px;
                padding: 4px 8px;
            }}
            QLineEdit:focus {{
                border: 1px solid {orange_accent};
            }}
        """)
        self.btn_apply_path.setStyleSheet(f"""
            QPushButton {{
                {FONT_STYLE_BASE}
                background-color: {neutral_bg};
                color: {title_fg};
                border: none;
                border-radius: 6px;
                padding: 4px 11px;
            }}
            QPushButton:hover {{
                background-color: {orange_pill_bg};
                color: {orange_accent};
            }}
        """)
        self.btn_clear_recent.setStyleSheet(f"""
            QPushButton {{
                {FONT_STYLE_BASE}
                background-color: transparent;
                color: {sub_fg};
                border: none;
                border-radius: 5px;
                padding: 2px 6px;
            }}
            QPushButton:hover {{
                background-color: {rose_pill_bg};
                color: {rose_accent};
            }}
            QPushButton:disabled {{
                color: {disabled_fg};
            }}
        """)
        self.btn_close.setStyleSheet(f"""
            QPushButton {{
                {FONT_STYLE_BASE}
                background-color: {neutral_bg};
                color: {title_fg};
                border: none;
                border-radius: 6px;
                padding: 4px 14px;
            }}
            QPushButton:hover {{
                background-color: {neutral_hv};
            }}
        """)

    def refresh_view(self, force: bool = False):
        is_dark = (self.transparency > 0)
        info = resolve_pause_save_dir_info(create_if_missing=False)
        cur_dir: Path = info["dir_path"]
        next_name = peek_next_pause_screenshot_name(cur_dir)
        seq_cnt = _count_pause_seq_images(cur_dir)
        active_norm = _norm_path(cur_dir)
        desktop_norm = _norm_path(get_desktop_dir())

        recent_entries = []
        for raw_p in load_recent_pause_save_dirs():
            p = Path(raw_p)
            if _norm_path(p) == desktop_norm:
                continue
            exists = p.is_dir()
            nxt_idx = get_next_pause_image_index(p) if exists else 0
            recent_entries.append((raw_p, p, exists, nxt_idx))

        recent_sig = tuple((r, ex, ni, _norm_path(p) == active_norm) for r, p, ex, ni in recent_entries)
        view_sig = (
            info["full_path"], info["configured_raw"], info["is_default"],
            info["fallback"], next_name, seq_cnt, recent_sig, self.transparency,
        )
        if not force and view_sig == self._last_view_sig:
            return
        self._last_view_sig = view_sig

        rose_accent = PALETTE_ROSE_LIGHT if is_dark else PALETTE_ROSE
        orange_accent = PALETTE_ORANGE_LIGHT if is_dark else PALETTE_ORANGE
        rose_pill_bg = "rgba(244, 63, 94, 34)" if is_dark else "rgba(225, 29, 72, 24)"
        orange_pill_bg = "rgba(251, 146, 60, 34)" if is_dark else "rgba(194, 65, 12, 22)"
        neutral_pill_bg = "rgba(255, 255, 255, 20)" if is_dark else "rgba(24, 24, 27, 14)"
        sub_fg = "#A1A1AA" if is_dark else PALETTE_BLACK_SUB
        title_fg = "#F4F4F5" if is_dark else PALETTE_BLACK

        if info["fallback"]:
            self.mode_pill_lbl.setText("已回退桌面")
            self.mode_pill_lbl.setStyleSheet(
                f"{FONT_STYLE_BASE} color: {rose_accent}; background: {rose_pill_bg}; "
                f"border-radius: 5px; padding: 2px 6px;"
            )
            self.fallback_warn_lbl.setVisible(True)
            fm_w = QFontMetrics(self.fallback_warn_lbl.font())
            self.fallback_warn_lbl.setText(
                fm_w.elidedText(f"原路径不可用: {info['configured_raw']}", ELIDE_MIDDLE, 315)
            )
            self.fallback_warn_lbl.setToolTip(info["configured_raw"])
        elif info["is_default"]:
            self.mode_pill_lbl.setText("默认 · 桌面根目录")
            self.mode_pill_lbl.setStyleSheet(
                f"{FONT_STYLE_BASE} color: {sub_fg}; background: {neutral_pill_bg}; "
                f"border-radius: 5px; padding: 2px 6px;"
            )
            self.fallback_warn_lbl.setVisible(False)
        else:
            self.mode_pill_lbl.setText("自定义目录")
            self.mode_pill_lbl.setStyleSheet(
                f"{FONT_STYLE_BASE} color: {orange_accent}; background: {orange_pill_bg}; "
                f"border-radius: 5px; padding: 2px 6px;"
            )
            self.fallback_warn_lbl.setVisible(False)

        self.seq_count_lbl.setText(f"已有 {seq_cnt} 张编号图")
        self.next_name_lbl.setText(f"下次 {next_name}")
        fm_p = QFontMetrics(self.cur_path_lbl.font())
        self.cur_path_lbl.setText(fm_p.elidedText(info["full_path"], ELIDE_MIDDLE, 316))
        self.cur_path_lbl.setToolTip(info["full_path"])

        is_clean_default = info["is_default"] and not info["fallback"]
        self.btn_reset.setEnabled(not is_clean_default)
        self.btn_reset.setText("已在桌面默认" if is_clean_default else "恢复桌面默认")

        self.recent_count_lbl.setText(f"({len(recent_entries)}/8)")
        self.btn_clear_recent.setEnabled(bool(recent_entries))

        rebuild_key = (recent_sig, is_dark, active_norm)
        if force or rebuild_key != self._last_recent_sig:
            prev_len = len(self._last_recent_sig[0]) if self._last_recent_sig else -1
            self._last_recent_sig = rebuild_key
            self._rebuild_recent_rows(recent_entries, active_norm, is_dark)
            if prev_len != len(recent_entries) or force:
                self.adjustSize()
        elif force:
            self.adjustSize()

    def _rebuild_recent_rows(self, entries: list, active_norm: str, is_dark: bool):
        self._clear_recent_rows()
        sub_fg = "#A1A1AA" if is_dark else PALETTE_BLACK_SUB
        title_fg = "#F4F4F5" if is_dark else PALETTE_BLACK
        orange_accent = PALETTE_ORANGE_LIGHT if is_dark else PALETTE_ORANGE
        rose_accent = PALETTE_ROSE_LIGHT if is_dark else PALETTE_ROSE
        orange_bg = "rgba(251, 146, 60, 32)" if is_dark else "rgba(194, 65, 12, 20)"
        rose_bg = "rgba(244, 63, 94, 32)" if is_dark else "rgba(225, 29, 72, 20)"
        row_bg = "rgba(255, 255, 255, 12)" if is_dark else "#FFFFFF"
        row_border = "rgba(255, 255, 255, 20)" if is_dark else "#E4E4E7"

        if not entries:
            empty_lbl = QLabel("暂无历史自定义目录，选择后会自动记录在此", self.recent_panel)
            empty_lbl.setFont(make_ui_font(7.6, bold=False))
            empty_lbl.setAlignment(ALIGN_CENTER)
            empty_lbl.setStyleSheet(f"{FONT_STYLE_BASE} color: {sub_fg}; padding: 10px 4px; background: transparent;")
            self.recent_list_layout.addWidget(empty_lbl)
            return

        fm = QFontMetrics(make_ui_font(7.8, bold=False))
        for raw_p, p, exists, nxt_idx in entries:
            is_active = exists and (_norm_path(p) == active_norm)
            row_w = QWidget(self.recent_panel)
            row_l = QHBoxLayout(row_w)
            row_l.setContentsMargins(0, 0, 0, 0)
            row_l.setSpacing(4)

            parent_lbl = p.parent.name or str(p.parent).rstrip("\\/")
            name_lbl = p.name or str(p)
            base_text = f"{parent_lbl}/{name_lbl}" if parent_lbl and parent_lbl != name_lbl else name_lbl
            mark = "✓ " if is_active else ""
            btn_text = fm.elidedText(f"{mark}{base_text}", ELIDE_RIGHT, 224)

            btn_item = QPushButton(btn_text, row_w)
            btn_item.setFont(make_ui_font(7.8, bold=is_active))
            btn_item.setEnabled(exists)
            btn_item.setCursor(CURSOR_POINTER)
            btn_item.setToolTip(f"{raw_p}\n" + (f"下次序号: {nxt_idx:03d}" if exists else "目录已不存在"))

            if is_active:
                btn_item.setStyleSheet(f"""
                    QPushButton {{
                        {FONT_STYLE_BASE}
                        background-color: {orange_bg};
                        color: {orange_accent};
                        border: 1px solid {orange_accent};
                        border-radius: 6px;
                        padding: 5px 8px;
                        text-align: left;
                    }}
                """)
            else:
                btn_item.setStyleSheet(f"""
                    QPushButton {{
                        {FONT_STYLE_BASE}
                        background-color: {row_bg};
                        color: {title_fg};
                        border: 1px solid {row_border};
                        border-radius: 6px;
                        padding: 5px 8px;
                        text-align: left;
                    }}
                    QPushButton:hover {{
                        background-color: {orange_bg};
                        color: {orange_accent};
                        border: 1px solid {orange_accent};
                    }}
                    QPushButton:disabled {{
                        color: {sub_fg};
                    }}
                """)

            btn_item.clicked.connect(lambda checked=False, target=p: self._apply_directory(target))

            tag_lbl = QLabel(f"#{nxt_idx:03d}" if exists else "失效", row_w)
            tag_lbl.setFont(make_ui_font(7.2, bold=True))
            tag_lbl.setFixedWidth(40)
            tag_lbl.setAlignment(ALIGN_CENTER)
            if exists:
                tag_lbl.setStyleSheet(
                    f"{FONT_STYLE_BASE} color: {sub_fg}; background: transparent;"
                )
            else:
                tag_lbl.setStyleSheet(
                    f"{FONT_STYLE_BASE} color: {rose_accent}; background: {rose_bg}; "
                    f"border-radius: 4px; padding: 2px 3px;"
                )

            btn_del = QPushButton("×", row_w)
            btn_del.setFixedSize(22, 22)
            btn_del.setCursor(CURSOR_POINTER)
            btn_del.setToolTip("从历史记录中移除")
            btn_del.setFont(make_ui_font(9.5, bold=True))
            btn_del.setStyleSheet(f"""
                QPushButton {{
                    {FONT_STYLE_BASE}
                    background-color: transparent;
                    color: {sub_fg};
                    border: none;
                    border-radius: 5px;
                }}
                QPushButton:hover {{
                    background-color: {rose_bg};
                    color: {rose_accent};
                }}
            """)
            btn_del.clicked.connect(lambda checked=False, rp=raw_p: self.act_remove_recent_dir(rp))

            row_l.addWidget(btn_item, 1)
            row_l.addWidget(tag_lbl)
            row_l.addWidget(btn_del)
            self.recent_list_layout.addWidget(row_w)

    # --- Actions ---
    def _apply_directory(self, folder_path: Path):
        if not getattr(self.main_app, "_pause_lens_upload", False):
            g_bridge.show_toast_signal.emit("仅在暂停状态（灰标）下可修改保存位置", 1800, "error")
            self.hide()
            return
        try:
            if not folder_path.is_dir():
                g_bridge.show_toast_signal.emit("目标目录不存在", 1800, "error")
                self.refresh_view(force=True)
                return
            save_pause_save_dir(str(folder_path), record_recent=True)
            self.refresh_view(force=True)
            self._notify_main_app_changed()
            info = resolve_pause_save_dir_info(create_if_missing=False)
            next_name = peek_next_pause_screenshot_name(info["dir_path"])
            if info["is_default"]:
                msg = f"已切回默认桌面根目录 · 下次 {next_name}"
            else:
                msg = f"已设为 [{info['display_name']}] · 下次 {next_name}"
            g_bridge.show_toast_signal.emit(msg, 2100, "success")
        except Exception as e:
            log(f"PauseSaveManagerDialog._apply_directory error: {e}")
            g_bridge.show_toast_signal.emit("修改保存位置失败", 1800, "error")

    def act_choose_folder(self):
        self.is_file_dialog_open = True
        try:
            info = resolve_pause_save_dir_info(create_if_missing=False)
            start_dir = str(info["dir_path"]) if info["dir_path"].is_dir() else str(get_desktop_dir())
            picked = QFileDialog.getExistingDirectory(self, "选择暂停模式截图保存目录", start_dir)
            if picked:
                self._apply_directory(Path(picked))
        finally:
            self.is_file_dialog_open = False
            if self.isVisible():
                self.raise_()
                self.activateWindow()

    def act_reset_default(self):
        if not getattr(self.main_app, "_pause_lens_upload", False):
            self.hide()
            return
        reset_pause_save_dir()
        self.refresh_view(force=True)
        self._notify_main_app_changed()
        next_name = peek_next_pause_screenshot_name(get_desktop_dir())
        g_bridge.show_toast_signal.emit(f"已一键恢复默认桌面根目录 · 下次 {next_name}", 2100, "success")

    def act_open_current_dir(self):
        try:
            target = resolve_pause_save_dir_info(create_if_missing=True)["dir_path"]
            os.startfile(str(target))
        except Exception as e:
            log(f"PauseSaveManagerDialog.act_open_current_dir error: {e}")
            g_bridge.show_toast_signal.emit("打开目录失败", 1600, "error")

    def act_apply_path_input(self):
        raw = self.path_edit.text().strip().strip('"')
        if not raw:
            g_bridge.show_toast_signal.emit("请输入完整目录路径或新子文件夹名", 1800, "error")
            return

        cand = Path(raw)
        if cand.is_absolute():
            target = cand
        elif not any(ch in raw for ch in ("\\", "/", ":")):
            clean = sanitize_folder_name(raw)
            if not clean:
                g_bridge.show_toast_signal.emit("文件夹名称无效", 1800, "error")
                return
            base_dir = resolve_pause_save_dir_info(create_if_missing=False)["dir_path"]
            target = base_dir / clean
        else:
            g_bridge.show_toast_signal.emit("请输入完整绝对路径或纯子文件夹名", 1900, "error")
            return

        try:
            if target.exists() and not target.is_dir():
                g_bridge.show_toast_signal.emit("该路径已存在但不是文件夹", 1800, "error")
                return
            target.mkdir(parents=True, exist_ok=True)
        except Exception as e:
            log(f"PauseSaveManagerDialog mkdir failed for {target}: {e}")
            g_bridge.show_toast_signal.emit("创建或访问目录失败", 1800, "error")
            return

        self.path_edit.clear()
        self.path_edit.clearFocus()
        self._apply_directory(target)

    def act_remove_recent_dir(self, raw_path: str):
        norm_del = _norm_path(raw_path)
        kept = [p for p in load_recent_pause_save_dirs() if _norm_path(p) != norm_del]
        update_config_dict(recent_pause_save_dirs=kept)
        self.refresh_view(force=True)

    def act_clear_recent_dirs(self):
        update_config_dict(recent_pause_save_dirs=[])
        self.refresh_view(force=True)
        g_bridge.show_toast_signal.emit("已清空历史自定义位置", 1600, "success")

    # --- Open, Drag & Outside-Click Dismissal ---
    def open_panel(self, anchor_pos: QPoint | None = None):
        if not getattr(self.main_app, "_pause_lens_upload", False):
            g_bridge.show_toast_signal.emit("仅在暂停状态（灰标）下可修改保存位置", 1800, "error")
            return

        self.apply_theme()
        self._last_view_sig = None
        self.refresh_view(force=True)
        self.adjustSize()

        if anchor_pos is not None:
            cx, cy = anchor_pos.x(), anchor_pos.y()
        else:
            pt = wintypes.POINT()
            if user32.GetCursorPos(ctypes.byref(pt)):
                cx, cy = pt.x, pt.y
            else:
                cpos = QCursor.pos()
                cx, cy = cpos.x(), cpos.y()

        sc = QApplication.screenAt(QPoint(cx, cy)) or QApplication.primaryScreen()
        if sc is not None:
            avail = sc.availableGeometry()
            pos_x = max(avail.left() + 10, min(cx - self.width() // 2, avail.right() - self.width() - 10))
            if (cy - avail.top()) < (avail.bottom() - cy):
                pos_y = max(avail.top() + 10, min(cy - 18, avail.bottom() - self.height() - 10))
            else:
                pos_y = max(avail.top() + 10, min(cy - self.height() + 18, avail.bottom() - self.height() - 10))
            self.move(pos_x, pos_y)

        self._prev_mouse_down = bool(
            (user32.GetAsyncKeyState(0x01) & 0x8000)
            or (user32.GetAsyncKeyState(0x02) & 0x8000)
            or (user32.GetAsyncKeyState(0x04) & 0x8000)
        )

        self.show()
        self.raise_()
        self.activateWindow()
        self.outside_click_timer.start()
        self.live_refresh_timer.start()

    def _check_outside_click(self):
        try:
            if not self.isVisible() or self.is_file_dialog_open:
                self._prev_mouse_down = False
                return

            l_down = bool(user32.GetAsyncKeyState(0x01) & 0x8000)
            r_down = bool(user32.GetAsyncKeyState(0x02) & 0x8000)
            m_down = bool(user32.GetAsyncKeyState(0x04) & 0x8000)
            any_down = l_down or r_down or m_down

            if any_down and not self._prev_mouse_down:
                self._prev_mouse_down = True
                if not self.frameGeometry().contains(QCursor.pos()):
                    self.hide()
                    return
            elif not any_down:
                self._prev_mouse_down = False
        except Exception:
            pass

    def hideEvent(self, event):
        self.outside_click_timer.stop()
        self.live_refresh_timer.stop()
        self._is_dragging = False
        self._drag_offset = None
        self._prev_mouse_down = False
        super().hideEvent(event)

    def eventFilter(self, obj, event):
        try:
            if not self.isVisible():
                return super().eventFilter(obj, event)

            ev_type = event.type()
            if ev_type in (EV_MOUSE_MOVE, EV_MOUSE_PRESS, EV_MOUSE_RELEASE):
                if isinstance(obj, QWidget) and (obj is self or self.isAncestorOf(obj)):
                    gpos = event.globalPosition().toPoint() if hasattr(event, "globalPosition") else event.globalPos()
                    lpos = self.mapFromGlobal(gpos)

                    if ev_type == EV_MOUSE_PRESS and event.button() == MOUSE_LEFT:
                        child = self.childAt(lpos)
                        if not isinstance(child, (QPushButton, QLineEdit)):
                            self._is_dragging = True
                            self._drag_offset = gpos - self.frameGeometry().topLeft()
                            return True
                    elif ev_type == EV_MOUSE_MOVE and self._is_dragging and self._drag_offset is not None:
                        self.move(gpos - self._drag_offset)
                        return True
                    elif ev_type == EV_MOUSE_RELEASE and event.button() == MOUSE_LEFT and self._is_dragging:
                        self._is_dragging = False
                        self._drag_offset = None
                        return True
        except Exception:
            pass

        return super().eventFilter(obj, event)