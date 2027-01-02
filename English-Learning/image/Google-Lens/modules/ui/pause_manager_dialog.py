# -*- coding: utf-8 -*-
"""
Pause-mode save location & segmented MRU-5 / History-8 manager dialog
(PauseSaveManagerDialog, unified rose theme).
"""

from __future__ import annotations

import os
import ctypes
from ctypes import wintypes
from pathlib import Path

from ..config_store import (
    MAX_RECENT_PAUSE_DIRS,
    MAX_COMMON_PAUSE_DIRS,
    log,
    _norm_path,
    sanitize_folder_name,
    update_config_dict,
    load_saved_transparency,
    get_desktop_dir,
    load_recent_pause_save_dirs,
    load_recent_used_pause_dirs,
    record_recent_used_pause_dir,
    remove_recent_used_pause_dir,
    clear_recent_used_pause_dirs,
    save_pause_save_dir,
    reset_pause_save_dir,
    resolve_pause_save_dir_info,
    get_next_pause_image_index,
    peek_next_pause_screenshot_name,
)
from ..qt_compat import (
    QTimer,
    QPoint,
    QApplication,
    QWidget,
    QVBoxLayout,
    QHBoxLayout,
    QLabel,
    QPushButton,
    QGraphicsDropShadowEffect,
    QFileDialog,
    QFrame,
    QLineEdit,
    QFontMetrics,
    QCursor,
    QColor,
    QKeySequence,
    QShortcut,
    QPixmap,
    FLAG_FRAMELESS_TOOL,
    WA_TRANSLUCENT,
    CURSOR_POINTER,
    CURSOR_SIZEALL,
    ELIDE_MIDDLE,
    ELIDE_RIGHT,
    FONT_STYLE_BASE,
    PALETTE_BLACK,
    PALETTE_BLACK_SUB,
    PALETTE_ROSE,
    PALETTE_ROSE_LIGHT,
    make_ui_font,
    g_bridge,
)
from ..win32_browser import user32
from .common_widgets import (
    make_vec_icon,
    count_pause_seq_images,
    HeroFolderBadge,
    FramelessPopupHelper,
)
from .pause_manager_theme import (
    update_mode_badge_style,
    update_tab_styles,
    apply_pause_manager_theme,
    rebuild_common_rows,
    rebuild_recent_rows,
)


class PauseSaveManagerDialog(QWidget):
    CARD_WIDTH = 384

    def __init__(self, main_app):
        super().__init__()
        self.main_app = main_app
        self.transparency = load_saved_transparency()
        self.is_file_dialog_open = False
        self._active_tab = "common"  # "common" | "recent"
        self._last_view_sig = None
        self._last_common_sig = None
        self._last_recent_sig = None
        self._common_count = 0
        self._recent_count = 0

        self.setWindowFlags(FLAG_FRAMELESS_TOOL)
        self.setAttribute(WA_TRANSLUCENT)
        self.setMouseTracking(True)

        self.live_refresh_timer = QTimer(self)
        self.live_refresh_timer.setInterval(900)
        self.live_refresh_timer.timeout.connect(self._poll_live_status)

        self._popup_helper = FramelessPopupHelper(
            self,
            drag_ignore_types=(QPushButton, QLineEdit),
            block_outside_fn=lambda: self.is_file_dialog_open,
        )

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
        self.shadow.setBlurRadius(28)
        self.shadow.setColor(QColor(24, 24, 27, 50))
        self.shadow.setOffset(0, 7)
        self.card.setGraphicsEffect(self.shadow)

        self.card_layout = QVBoxLayout(self.card)
        self.card_layout.setContentsMargins(14, 12, 14, 11)
        self.card_layout.setSpacing(9)

        # --- 1. Draggable Minimal Header ---
        self.header_bar = QWidget(self.card)
        self.header_bar.setCursor(CURSOR_SIZEALL)
        hdr = QHBoxLayout(self.header_bar)
        hdr.setContentsMargins(2, 0, 0, 0)
        hdr.setSpacing(7)

        self.badge_lbl = QLabel("PAUSE", self.header_bar)
        self.badge_lbl.setFont(make_ui_font(7.6, bold=True))

        self.title_lbl = QLabel("暂停保存位置", self.header_bar)
        self.title_lbl.setFont(make_ui_font(9.2, bold=True))

        self.close_x_btn = QPushButton("×", self.header_bar)
        self.close_x_btn.setFixedSize(24, 24)
        self.close_x_btn.setCursor(CURSOR_POINTER)
        self.close_x_btn.setToolTip("关闭 (Esc)")
        self.close_x_btn.setFont(make_ui_font(12.5, bold=True))
        self.close_x_btn.clicked.connect(self.hide)

        hdr.addWidget(self.badge_lbl)
        hdr.addWidget(self.title_lbl)
        hdr.addStretch(1)
        hdr.addWidget(self.close_x_btn)
        self.card_layout.addWidget(self.header_bar)

        # --- 2. Hero Status Card ---
        self.info_box = QFrame(self.card)
        self.info_box.setObjectName("pauseInfoBox")
        hero_outer = QVBoxLayout(self.info_box)
        hero_outer.setContentsMargins(0, 0, 0, 0)
        hero_outer.setSpacing(0)

        hero_top_w = QWidget(self.info_box)
        hero_top = QHBoxLayout(hero_top_w)
        hero_top.setContentsMargins(11, 11, 11, 10)
        hero_top.setSpacing(10)

        self.hero_icon_box = HeroFolderBadge(hero_top_w)

        hero_text_col = QVBoxLayout()
        hero_text_col.setContentsMargins(0, 0, 0, 0)
        hero_text_col.setSpacing(2)

        hero_title_row = QHBoxLayout()
        hero_title_row.setContentsMargins(0, 0, 0, 0)
        hero_title_row.setSpacing(6)
        self.hero_name_lbl = QLabel("桌面根目录", hero_top_w)
        self.hero_name_lbl.setFont(make_ui_font(11.6, bold=True))
        self.mode_pill_lbl = QLabel("默认", hero_top_w)
        self.mode_pill_lbl.setFont(make_ui_font(6.9, bold=True))
        hero_title_row.addWidget(self.hero_name_lbl)
        hero_title_row.addWidget(self.mode_pill_lbl)
        hero_title_row.addStretch(1)

        self.cur_path_lbl = QLabel("", hero_top_w)
        self.cur_path_lbl.setFont(make_ui_font(7.2, bold=False))
        hero_text_col.addLayout(hero_title_row)
        hero_text_col.addWidget(self.cur_path_lbl)

        self.btn_open = QPushButton("打开", hero_top_w)
        self.btn_open.setFixedHeight(29)
        self.btn_open.setCursor(CURSOR_POINTER)
        self.btn_open.setToolTip("在文件资源管理器中打开当前目标文件夹")
        self.btn_open.setFont(make_ui_font(7.9, bold=True))
        self.btn_open.setIcon(make_vec_icon("open", "#FFFFFF"))
        self.btn_open.setIconSize(QPixmap(12, 12).size())
        self.btn_open.clicked.connect(self.act_open_current_dir)

        hero_top.addWidget(self.hero_icon_box)
        hero_top.addLayout(hero_text_col, 1)
        hero_top.addWidget(self.btn_open)
        hero_outer.addWidget(hero_top_w)

        self.fallback_warn_lbl = QLabel("", self.info_box)
        self.fallback_warn_lbl.setFont(make_ui_font(7.2, bold=False))
        self.fallback_warn_lbl.setContentsMargins(12, 0, 12, 6)
        self.fallback_warn_lbl.setVisible(False)
        hero_outer.addWidget(self.fallback_warn_lbl)

        self.hero_divider = QFrame(self.info_box)
        self.hero_divider.setFixedHeight(1)
        hero_outer.addWidget(self.hero_divider)

        hero_meta_w = QWidget(self.info_box)
        hero_meta = QHBoxLayout(hero_meta_w)
        hero_meta.setContentsMargins(12, 7, 11, 7)
        hero_meta.setSpacing(6)
        self.seq_count_lbl = QLabel("已存 0 张", hero_meta_w)
        self.seq_count_lbl.setFont(make_ui_font(7.4, bold=False))
        self.next_tag_lbl = QLabel("下次", hero_meta_w)
        self.next_tag_lbl.setFont(make_ui_font(7.2, bold=False))
        self.next_name_lbl = QLabel("001-20270101.png", hero_meta_w)
        self.next_name_lbl.setFont(make_ui_font(7.4, bold=True))
        hero_meta.addWidget(self.seq_count_lbl)
        hero_meta.addStretch(1)
        hero_meta.addWidget(self.next_tag_lbl)
        hero_meta.addWidget(self.next_name_lbl)
        hero_outer.addWidget(hero_meta_w)

        self.card_layout.addWidget(self.info_box)

        # --- 3. Compact Action Pair + Path Input ---
        action_row = QHBoxLayout()
        action_row.setContentsMargins(0, 0, 0, 0)
        action_row.setSpacing(6)

        self.btn_pick = QPushButton("更换目录", self.card)
        self.btn_pick.setFixedHeight(31)
        self.btn_pick.setCursor(CURSOR_POINTER)
        self.btn_pick.setToolTip("浏览并设置任意暂停保存目录")
        self.btn_pick.setFont(make_ui_font(8.0, bold=True))
        self.btn_pick.setIconSize(QPixmap(14, 14).size())
        self.btn_pick.clicked.connect(self.act_choose_folder)

        self.btn_reset = QPushButton("恢复默认", self.card)
        self.btn_reset.setFixedHeight(31)
        self.btn_reset.setCursor(CURSOR_POINTER)
        self.btn_reset.setToolTip("一键切回默认位置：桌面根目录")
        self.btn_reset.setFont(make_ui_font(8.0, bold=True))
        self.btn_reset.setIconSize(QPixmap(13, 13).size())
        self.btn_reset.clicked.connect(self.act_reset_default)

        action_row.addWidget(self.btn_pick, 1)
        action_row.addWidget(self.btn_reset, 1)
        self.card_layout.addLayout(action_row)

        path_row = QHBoxLayout()
        path_row.setContentsMargins(0, 0, 0, 0)
        path_row.setSpacing(5)
        self.path_edit = QLineEdit(self.card)
        self.path_edit.setFixedHeight(29)
        self.path_edit.setPlaceholderText("粘贴路径或输入新建子文件夹名...")
        self.path_edit.setFont(make_ui_font(7.7, bold=False))
        self.path_edit.returnPressed.connect(self.act_apply_path_input)
        self.btn_apply_path = QPushButton("应用", self.card)
        self.btn_apply_path.setFixedHeight(29)
        self.btn_apply_path.setCursor(CURSOR_POINTER)
        self.btn_apply_path.setToolTip("完整路径不存在将自动创建；纯名称将在当前目录下新建子文件夹")
        self.btn_apply_path.setFont(make_ui_font(7.7, bold=True))
        self.btn_apply_path.clicked.connect(self.act_apply_path_input)
        path_row.addWidget(self.path_edit, 1)
        path_row.addWidget(self.btn_apply_path)
        self.card_layout.addLayout(path_row)

        # --- 4. Unified Segmented Tabs: 常用 (MRU-5) | 历史 (Custom-8) ---
        tab_bar_row = QHBoxLayout()
        tab_bar_row.setContentsMargins(0, 2, 0, 0)
        tab_bar_row.setSpacing(6)

        self.tab_bar = QFrame(self.card)
        self.tab_bar.setObjectName("pauseTabBar")
        tab_bar_layout = QHBoxLayout(self.tab_bar)
        tab_bar_layout.setContentsMargins(2, 2, 2, 2)
        tab_bar_layout.setSpacing(2)

        self.tab_common_btn = QPushButton(f"常用 0/{MAX_COMMON_PAUSE_DIRS}", self.tab_bar)
        self.tab_common_btn.setFixedHeight(24)
        self.tab_common_btn.setCursor(CURSOR_POINTER)
        self.tab_common_btn.setFont(make_ui_font(7.6, bold=True))
        self.tab_common_btn.clicked.connect(lambda: self._switch_tab("common"))

        self.tab_recent_btn = QPushButton(f"历史 0/{MAX_RECENT_PAUSE_DIRS}", self.tab_bar)
        self.tab_recent_btn.setFixedHeight(24)
        self.tab_recent_btn.setCursor(CURSOR_POINTER)
        self.tab_recent_btn.setFont(make_ui_font(7.6, bold=True))
        self.tab_recent_btn.clicked.connect(lambda: self._switch_tab("recent"))

        tab_bar_layout.addWidget(self.tab_common_btn)
        tab_bar_layout.addWidget(self.tab_recent_btn)

        self.btn_clear_tab = QPushButton("清空", self.card)
        self.btn_clear_tab.setCursor(CURSOR_POINTER)
        self.btn_clear_tab.setFont(make_ui_font(7.4, bold=True))
        self.btn_clear_tab.clicked.connect(self.act_clear_active_tab)

        tab_bar_row.addWidget(self.tab_bar)
        tab_bar_row.addStretch(1)
        tab_bar_row.addWidget(self.btn_clear_tab)
        self.card_layout.addLayout(tab_bar_row)

        self.list_panel = QFrame(self.card)
        self.list_panel.setObjectName("pauseListPanel")
        list_panel_layout = QVBoxLayout(self.list_panel)
        list_panel_layout.setContentsMargins(6, 6, 6, 6)
        list_panel_layout.setSpacing(0)

        self.common_container = QWidget(self.list_panel)
        self.common_list_layout = QVBoxLayout(self.common_container)
        self.common_list_layout.setContentsMargins(0, 0, 0, 0)
        self.common_list_layout.setSpacing(3)

        self.recent_container = QWidget(self.list_panel)
        self.recent_list_layout = QVBoxLayout(self.recent_container)
        self.recent_list_layout.setContentsMargins(0, 0, 0, 0)
        self.recent_list_layout.setSpacing(3)
        self.recent_container.setVisible(False)

        list_panel_layout.addWidget(self.common_container)
        list_panel_layout.addWidget(self.recent_container)
        self.card_layout.addWidget(self.list_panel)

        # --- 5. Whisper-Quiet Footer Strip ---
        footer = QHBoxLayout()
        footer.setContentsMargins(3, 0, 3, 0)
        footer.setSpacing(6)
        self.hint_lbl = QLabel("点击行打开 · Esc 关闭", self.card)
        self.hint_lbl.setFont(make_ui_font(7.1, bold=False))
        self.footer_rule_lbl = QLabel("全局编号 · .png", self.card)
        self.footer_rule_lbl.setFont(make_ui_font(7.1, bold=False))
        footer.addWidget(self.hint_lbl)
        footer.addStretch(1)
        footer.addWidget(self.footer_rule_lbl)
        self.card_layout.addLayout(footer)

        self.layout_outer.addWidget(self.card)
        QShortcut(QKeySequence("Esc"), self, self.hide)

    def _switch_tab(self, tab_name: str):
        if tab_name not in ("common", "recent"):
            return
        self._active_tab = tab_name
        is_common = (tab_name == "common")
        self.common_container.setVisible(is_common)
        self.recent_container.setVisible(not is_common)
        update_tab_styles(self)
        self._update_footer_hint()
        if self.card.layout() is not None:
            self.card.layout().activate()
        self.adjustSize()

    def _update_footer_hint(self):
        is_paused = bool(getattr(self.main_app, "_pause_lens_upload", False))
        self.hint_lbl.setText(
            "点击行打开 · Esc 关闭" if self._active_tab == "common" else "点击行设为保存位置 · ↗ 打开"
        )
        self.footer_rule_lbl.setText("全局编号 · .png" if is_paused else "未暂停 · 预设模式")

    def _notify_main_app_changed(self):
        if hasattr(self.main_app, "on_pause_save_dir_changed"):
            self.main_app.on_pause_save_dir_changed()

    def _poll_live_status(self):
        if self.isVisible():
            self.refresh_view(force=False)

    def apply_theme(self):
        apply_pause_manager_theme(self)

    def refresh_view(self, force: bool = False):
        is_dark = (self.transparency > 0)
        is_paused = bool(getattr(self.main_app, "_pause_lens_upload", False))
        info = resolve_pause_save_dir_info(create_if_missing=False)
        cur_dir: Path = info["dir_path"]
        next_name = peek_next_pause_screenshot_name(cur_dir)
        seq_cnt = count_pause_seq_images(cur_dir)
        active_norm = _norm_path(cur_dir)
        desktop_norm = _norm_path(get_desktop_dir())

        common_entries = [(r, Path(r), Path(r).is_dir()) for r in load_recent_used_pause_dirs()]
        recent_entries = []
        for raw_p in load_recent_pause_save_dirs():
            p = Path(raw_p)
            if _norm_path(p) == desktop_norm:
                continue
            exists = p.is_dir()
            recent_entries.append((raw_p, p, exists, get_next_pause_image_index(p) if exists else 0))

        common_sig = tuple((r, ex, _norm_path(p) == active_norm) for r, p, ex in common_entries)
        recent_sig = tuple((r, ex, ni, _norm_path(p) == active_norm) for r, p, ex, ni in recent_entries)
        view_sig = (
            is_paused, info["full_path"], info["configured_raw"], info["is_default"],
            info["fallback"], next_name, seq_cnt, common_sig, recent_sig, self.transparency,
        )
        if not force and view_sig == self._last_view_sig:
            return
        self._last_view_sig = view_sig

        rose_accent = PALETTE_ROSE_LIGHT if is_dark else PALETTE_ROSE
        rose_soft_bg = "rgba(244, 63, 94, 30)" if is_dark else "rgba(225, 29, 72, 18)"
        neutral_pill_bg = "rgba(255, 255, 255, 20)" if is_dark else "rgba(24, 24, 27, 12)"
        sub_fg = "#A1A1AA" if is_dark else PALETTE_BLACK_SUB
        title_fg = "#F4F4F5" if is_dark else PALETTE_BLACK
        disabled_fg = "#71717A" if is_dark else "#A1A1AA"

        update_mode_badge_style(self, is_paused, is_dark)

        hero_disp = "桌面根目录" if info["is_default"] else (cur_dir.name or str(cur_dir))
        fm_name = QFontMetrics(self.hero_name_lbl.font())
        self.hero_name_lbl.setText(fm_name.elidedText(hero_disp, ELIDE_RIGHT, 142))
        self.hero_name_lbl.setToolTip(info["full_path"])

        if info["fallback"]:
            self.mode_pill_lbl.setText("回退")
            self.mode_pill_lbl.setStyleSheet(
                f"{FONT_STYLE_BASE} color: {rose_accent}; background: {rose_soft_bg}; border-radius: 4px; padding: 1px 5px;"
            )
            self.fallback_warn_lbl.setVisible(True)
            fm_w = QFontMetrics(self.fallback_warn_lbl.font())
            self.fallback_warn_lbl.setText(
                fm_w.elidedText(f"原路径不可用: {info['configured_raw']}", ELIDE_MIDDLE, 326)
            )
            self.fallback_warn_lbl.setToolTip(info["configured_raw"])
        elif info["is_default"]:
            self.mode_pill_lbl.setText("默认")
            self.mode_pill_lbl.setStyleSheet(
                f"{FONT_STYLE_BASE} color: {sub_fg}; background: {neutral_pill_bg}; border-radius: 4px; padding: 1px 5px;"
            )
            self.fallback_warn_lbl.setVisible(False)
        else:
            self.mode_pill_lbl.setText("自定义")
            self.mode_pill_lbl.setStyleSheet(
                f"{FONT_STYLE_BASE} color: {rose_accent}; background: {rose_soft_bg}; border-radius: 4px; padding: 1px 5px;"
            )
            self.fallback_warn_lbl.setVisible(False)

        fm_p = QFontMetrics(self.cur_path_lbl.font())
        self.cur_path_lbl.setText(fm_p.elidedText(info["full_path"], ELIDE_MIDDLE, 200))
        self.cur_path_lbl.setToolTip(info["full_path"])

        self.seq_count_lbl.setText(
            f'<span style="color:{sub_fg};">已存 </span>'
            f'<span style="color:{title_fg};font-weight:700;">{seq_cnt}</span>'
            f'<span style="color:{sub_fg};"> 张</span>'
        )
        self.next_name_lbl.setText(next_name)

        is_clean_default = info["is_default"] and not info["fallback"]
        self.btn_reset.setEnabled(not is_clean_default)
        self.btn_reset.setText("已为默认" if is_clean_default else "恢复默认")
        self.btn_reset.setIcon(make_vec_icon("reset", disabled_fg if is_clean_default else title_fg))

        self._common_count = len(common_entries)
        self._recent_count = len(recent_entries)
        self.tab_common_btn.setText(f"常用 {self._common_count}/{MAX_COMMON_PAUSE_DIRS}")
        self.tab_recent_btn.setText(f"历史 {self._recent_count}/{MAX_RECENT_PAUSE_DIRS}")
        update_tab_styles(self)
        self._update_footer_hint()

        need_adjust = force
        common_key = (common_sig, is_dark, active_norm)
        if force or common_key != self._last_common_sig:
            prev_len = len(self._last_common_sig[0]) if self._last_common_sig else -1
            self._last_common_sig = common_key
            rebuild_common_rows(self, common_entries, active_norm, desktop_norm, is_dark)
            if prev_len != len(common_entries) and self._active_tab == "common":
                need_adjust = True

        recent_key = (recent_sig, is_dark, active_norm)
        if force or recent_key != self._last_recent_sig:
            prev_len = len(self._last_recent_sig[0]) if self._last_recent_sig else -1
            self._last_recent_sig = recent_key
            rebuild_recent_rows(self, recent_entries, active_norm, desktop_norm, is_dark)
            if prev_len != len(recent_entries) and self._active_tab == "recent":
                need_adjust = True

        if need_adjust:
            if self.card.layout() is not None:
                self.card.layout().activate()
            self.adjustSize()

    # --- Actions ---
    def _apply_directory(self, folder_path: Path):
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
            msg = (
                f"已切回默认桌面根目录 · 下次 {next_name}"
                if info["is_default"]
                else f"已设为 [{info['display_name']}] · 下次 {next_name}"
            )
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
        reset_pause_save_dir(record_recent=True)
        self.refresh_view(force=True)
        self._notify_main_app_changed()
        next_name = peek_next_pause_screenshot_name(get_desktop_dir())
        g_bridge.show_toast_signal.emit(f"已一键恢复默认桌面根目录 · 下次 {next_name}", 2100, "success")

    def act_open_current_dir(self):
        try:
            target = resolve_pause_save_dir_info(create_if_missing=True)["dir_path"]
            record_recent_used_pause_dir(target)
            os.startfile(str(target))
            self.refresh_view(force=True)
        except Exception as e:
            log(f"PauseSaveManagerDialog.act_open_current_dir error: {e}")
            g_bridge.show_toast_signal.emit("打开目录失败", 1600, "error")

    def act_open_common_dir(self, folder_path: Path):
        try:
            if not folder_path.is_dir():
                g_bridge.show_toast_signal.emit("目标目录不存在", 1800, "error")
                self.refresh_view(force=True)
                return
            record_recent_used_pause_dir(folder_path)
            os.startfile(str(folder_path))
            self.refresh_view(force=True)
            is_desk = _norm_path(folder_path) == _norm_path(get_desktop_dir())
            disp = "桌面根目录" if is_desk else (folder_path.name or str(folder_path))
            g_bridge.show_toast_signal.emit(f"已打开常用目录: {disp}", 1600, "success")
        except Exception as e:
            log(f"PauseSaveManagerDialog.act_open_common_dir error: {e}")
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
            target = resolve_pause_save_dir_info(create_if_missing=False)["dir_path"] / clean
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

    def act_clear_active_tab(self):
        if self._active_tab == "common":
            self.act_clear_common_dirs()
        else:
            self.act_clear_recent_dirs()

    def act_remove_common_dir(self, raw_path: str):
        remove_recent_used_pause_dir(raw_path)
        self.refresh_view(force=True)

    def act_clear_common_dirs(self):
        clear_recent_used_pause_dirs()
        self.refresh_view(force=True)
        g_bridge.show_toast_signal.emit("已清空常用文件夹记录", 1600, "success")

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

        self.show()
        self.raise_()
        self.activateWindow()
        self._popup_helper.start()
        self.live_refresh_timer.start()

    def hideEvent(self, event):
        self._popup_helper.stop()
        self.live_refresh_timer.stop()
        super().hideEvent(event)

    def eventFilter(self, obj, event):
        res = self._popup_helper.handle_event(obj, event)
        if res is not None:
            return res
        return super().eventFilter(obj, event)