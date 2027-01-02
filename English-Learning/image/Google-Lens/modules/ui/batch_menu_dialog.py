# -*- coding: utf-8 -*-
"""
Main control panel (BatchLensMenuDialog) with collapsible Setting drawer,
custom root/folder naming, quick location switcher, and Plan-A reset.
"""

from __future__ import annotations

import os
import ctypes
from ctypes import wintypes
from pathlib import Path

from ..config_store import (
    IMAGE_EXTENSIONS,
    log,
    clamp_transparency,
    clamp_max_images,
    sanitize_folder_name,
    update_config_dict,
    load_saved_transparency,
    load_max_images_per_md,
    get_pictures_dir,
    load_capture_root_dir_raw,
    get_capture_root_dir,
    save_capture_root_dir,
    load_custom_folder_name,
    save_custom_folder_name,
    save_active_capture_dir,
    reset_capture_defaults_plan_a,
    count_images_in_archive,
    find_or_prepare_custom_named_dir,
    get_active_capture_status,
)
from ..qt_compat import (
    QTimer,
    QPoint,
    QApplication,
    QWidget,
    QPushButton,
    QFileDialog,
    QSlider,
    QAbstractSpinBox,
    QLineEdit,
    QFontMetrics,
    QCursor,
    FLAG_FRAMELESS_TOOL,
    WA_TRANSLUCENT,
    ELIDE_MIDDLE,
    ELIDE_RIGHT,
    KEY_1,
    KEY_2,
    KEY_3,
    KEY_4,
    KEY_5,
    KEY_ESC,
    g_bridge,
)
from ..win32_browser import user32
from ..image_archive import HAS_PIL, Image, ImageGrab
from .common_widgets import FramelessPopupHelper
from .batch_menu_theme import (
    build_batch_menu_ui,
    update_target_count_pill_style,
    apply_batch_menu_theme,
    show_switch_location_menu,
)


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
        self._last_live_signature = None

        self.setWindowFlags(FLAG_FRAMELESS_TOOL)
        self.setAttribute(WA_TRANSLUCENT)
        self.setMouseTracking(True)

        self.save_config_timer = QTimer(self)
        self.save_config_timer.setSingleShot(True)
        self.save_config_timer.timeout.connect(self._flush_saved_settings)

        self.live_refresh_timer = QTimer(self)
        self.live_refresh_timer.setInterval(900)
        self.live_refresh_timer.timeout.connect(self._poll_live_target_count)

        self._popup_helper = FramelessPopupHelper(
            self,
            drag_ignore_types=(QPushButton, QSlider, QAbstractSpinBox, QLineEdit),
            block_outside_fn=lambda: self.is_file_dialog_open or self.is_popup_menu_open,
        )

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
        build_batch_menu_ui(self)

    def keyPressEvent(self, event):
        # Allow typing digits inside QLineEdit / QSpinBox without firing 1-5 shortcuts
        focus_w = QApplication.focusWidget()
        if isinstance(focus_w, (QLineEdit, QAbstractSpinBox)):
            super().keyPressEvent(event)
            return

        k = event.key()
        if k == KEY_1:
            self.act_capture_and_upload()
        elif k == KEY_2:
            self.act_explorer_selected()
        elif k == KEY_3:
            self.act_folder_all()
        elif k == KEY_4:
            self.act_clipboard()
        elif k == KEY_5:
            self.act_browse()
        elif k == KEY_ESC:
            self.hide()
        else:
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
        if self.isVisible():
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
            self.target_name_lbl.setText(f"📁 {fm_bar.elidedText(short_name, ELIDE_RIGHT, 155)}")
            self.target_name_lbl.setToolTip(f"当前截图保存位置:\n{full_path}\n已添加 {cur_cnt} / {limit} 张")
            self.target_count_lbl.setText(f"{cur_cnt}/{limit}")

            fm_set = QFontMetrics(self.active_folder_lbl.font())
            self.active_folder_lbl.setText(f"当前: {fm_set.elidedText(short_name, ELIDE_RIGHT, 125)} ({cur_cnt}/{limit})")
            self.active_folder_lbl.setToolTip(full_path)

            shown_cnt = cur_cnt if st["dir_path"] is not None else 0
            self.btn_capture.setText(f"[1] 截图并立即上传 ({shown_cnt}/{limit})  ↗")
            self._update_target_count_pill_style(cur_cnt, limit)

            sig = (full_path, cur_cnt, limit)
            if force_tray or sig != self._last_live_signature:
                self._last_live_signature = sig
                self.main_app.update_tray_badge(cur_cnt, limit, disp_name, full_path)
        except Exception as e:
            log(f"refresh_active_folder_badge error: {e}")

    def _update_target_count_pill_style(self, cur_cnt: int, limit: int):
        update_target_count_pill_style(self, cur_cnt, limit)

    def apply_transparency_theme(self, transparency: int, save: bool = True):
        apply_batch_menu_theme(self, transparency, save=save)

    def show_switch_location_menu(self, anchor_btn: QPushButton):
        show_switch_location_menu(self, anchor_btn)

    def act_choose_root_dir(self):
        self.is_file_dialog_open = True
        try:
            picked = QFileDialog.getExistingDirectory(
                self, "选择截图归档的自定义父目录", str(get_capture_root_dir())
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
        cleaned = sanitize_folder_name(self.custom_name_edit.text().strip())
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
            os.startfile(str(target if (target is not None and target.is_dir()) else st["root_dir"]))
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
                f"已切换保存位置: {folder_path.name} ({cnt}/{limit} 张)", 1800, "success"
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
            picked = QFileDialog.getExistingDirectory(self, "选择要切换到的图片保存目录", start_dir)
            if picked:
                self.switch_to_existing_folder(Path(picked))
        finally:
            self.is_file_dialog_open = False
            if self.isVisible():
                self.raise_()
                self.activateWindow()

    # --- Visibility, Drag & Outside-Click ---
    def hideEvent(self, event):
        self._popup_helper.stop()
        self.live_refresh_timer.stop()
        super().hideEvent(event)

    def eventFilter(self, obj, event):
        res = self._popup_helper.handle_event(obj, event)
        if res is not None:
            return res
        return super().eventFilter(obj, event)

    def open_menu(self, context: dict):
        try:
            self.context_data = context or {}
            target_dir = self.context_data.get("dir", str(get_pictures_dir()))
            self.dir_label.setText(Path(target_dir).name or target_dir)

            self.sync_setting_inputs()
            self.refresh_active_folder_badge(force_tray=True)
            self.apply_transparency_theme(self.transparency, save=False)

            selected_files = self.context_data.get("selected", [])
            self.btn1.setText(f"[2] 选中项 ({len(selected_files)} 张)" if selected_files else "[2] 资源管理器选中项")

            folder_imgs = []
            try:
                target_p = Path(target_dir)
                if target_p.is_dir():
                    with os.scandir(target_p) as it:
                        for entry in it:
                            if entry.is_file():
                                _, ext = os.path.splitext(entry.name)
                                if ext.lower() in IMAGE_EXTENSIONS:
                                    folder_imgs.append(Path(entry.path))
                    folder_imgs.sort(key=lambda p: p.name.lower())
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

            self.show()
            self.raise_()
            self.activateWindow()
            self._popup_helper.start()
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
            ext_patterns = " ".join(f"*{ext}" for ext in IMAGE_EXTENSIONS)
            files, _ = QFileDialog.getOpenFileNames(
                None,
                "选择需要 Google Lens 归档的图片",
                str(get_pictures_dir()),
                f"Images ({ext_patterns})",
            )
            if files:
                self.main_app.process_archive([Path(x) for x in files], open_markdown=True)
        finally:
            self.is_file_dialog_open = False