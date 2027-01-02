# -*- coding: utf-8 -*-
"""
Google Lens Local Microservice & Modern Qt UI Service (Modular Entry Point)
Path: English-Learning/image/Google-Lens/lens_server.py
Port: 127.0.0.1:15056
"""

from __future__ import annotations

import os
import sys
import time
import subprocess
from pathlib import Path

from modules.config_store import (
    PORT, MAX_BYTES, SCRIPT_DIR, IMAGE_EXTENSIONS,
    CLIPBOARD_WATCH_TIMEOUT_SEC, CAPTURE_COOLDOWN_SEC, KEY_RELEASE_MAX_WAIT_SEC,
    log, install_global_exception_hooks,
    load_pause_lens_upload, save_pause_lens_upload,
    resolve_pause_save_dir_info, peek_next_pause_screenshot_name,
    record_recent_used_pause_dir,
    get_active_capture_status,
)
from modules.qt_compat import (
    QApplication, QTimer, QSystemTrayIcon, QMenu, QCursor, QPoint,
    TRAY_TRIGGER, FONT_STYLE_BASE, PALETTE_ROSE, PALETTE_ROSE_LIGHT,
    make_ui_font, g_bridge,
)
from modules.win32_browser import (
    user32, enforce_single_instance, cleanup_mutex,
    is_screenshot_overlay_active, trigger_alt_semicolon_hotkey,
    launch_lens_new_window_and_paste,
)
from modules.image_archive import (
    HAS_PIL, Image, ImageGrab, ArchiveManager,
    compress_image_if_needed, set_clipboard_image_clean, save_paused_screenshot,
)
from modules.http_api import register_toggle_pause_handler, start_http_server_thread
from modules.ui_widgets import (
    resolve_tray_icon, make_grayscale_icon, render_badged_tray_icon,
    ModernToastWidget, BatchLensMenuDialog, PauseSaveManagerDialog,
)

TRAY_MENU_QSS = f"""
    QMenu {{
        {FONT_STYLE_BASE}
        background-color: #181A1F;
        border: 1px solid rgba(255, 255, 255, 36);
        border-radius: 8px;
        padding: 4px;
    }}
    QMenu::item {{
        padding: 6px 18px;
        border-radius: 5px;
        color: #F4F4F5;
    }}
    QMenu::item:selected {{
        background-color: rgba(244, 63, 94, 42);
        color: {PALETTE_ROSE_LIGHT};
    }}
    QMenu::item:disabled {{
        color: #71717A;
    }}
    QMenu::separator {{
        height: 1px;
        background: rgba(255, 255, 255, 28);
        margin: 4px 6px;
    }}
    QMenu::indicator {{
        width: 14px;
        height: 14px;
        margin-left: 6px;
        border-radius: 3px;
        border: 1px solid rgba(255, 255, 255, 80);
        background-color: rgba(255, 255, 255, 16);
    }}
    QMenu::indicator:checked {{
        background-color: {PALETTE_ROSE};
        border: 1px solid {PALETTE_ROSE_LIGHT};
    }}
"""


def _elide_text(text: str, max_len: int = 34) -> str:
    return text if len(text) <= max_len else f"{text[:max_len - 3]}..."


class LensMainApp:
    def __init__(self):
        self.app = QApplication.instance() or QApplication(sys.argv)
        self.app.setQuitOnLastWindowClosed(False)
        self._base_tray_icon = resolve_tray_icon()
        self.app.setWindowIcon(self._base_tray_icon)

        self.archive_mgr = ArchiveManager()
        self._pause_lens_upload = load_pause_lens_upload()
        self._last_tray_state = None
        self.tray = None

        self.toast = ModernToastWidget()
        self.setup_tray()
        self.menu_dialog = BatchLensMenuDialog(self)
        self.pause_mgr_dialog = PauseSaveManagerDialog(self)

        self._watch_active = False
        self._watch_baseline_seq = 0
        self._watch_deadline = 0.0
        self._clip_check_scheduled = False
        self._last_capture_req_ts = 0.0
        self._capture_wait_deadline = 0.0

        self.capture_fire_timer = QTimer(self.app)
        self.capture_fire_timer.setSingleShot(True)
        self.capture_fire_timer.timeout.connect(self._prepare_and_fire_alt_semicolon)

        self.clip_watch_timer = QTimer(self.app)
        self.clip_watch_timer.setInterval(150)
        self.clip_watch_timer.timeout.connect(self._poll_clipboard_for_screenshot)

        self.tray_sync_timer = QTimer(self.app)
        self.tray_sync_timer.setInterval(3000)
        self.tray_sync_timer.timeout.connect(self.sync_tray_badge_from_disk)
        self.tray_sync_timer.start()

        g_bridge.show_toast_signal.connect(self.toast.display)
        g_bridge.show_center_toast_signal.connect(self.toast.display_center)
        g_bridge.hide_toast_signal.connect(self.toast.hide)
        g_bridge.show_menu_signal.connect(self.menu_dialog.open_menu)
        g_bridge.show_pause_mgr_signal.connect(self._open_pause_save_manager_at)
        g_bridge.pause_dir_changed_signal.connect(self._refresh_pause_mgr_if_visible)
        g_bridge.start_capture_signal.connect(self.start_alt_semicolon_capture)
        g_bridge.set_clipboard_signal.connect(self._set_clipboard_from_path_str)
        g_bridge.run_on_main_signal.connect(self._execute_on_main)

        register_toggle_pause_handler(lambda: self.toggle_pause_lens_upload(show_center_toast=True))
        self.sync_tray_badge_from_disk()

    def create_new_capture_folder(self) -> Path:
        return self.archive_mgr.create_new_capture_folder()

    def process_archive(self, *args, **kwargs):
        return self.archive_mgr.process_archive(*args, **kwargs)

    def _execute_on_main(self, fn):
        try:
            if callable(fn):
                fn()
        except Exception as e:
            log(f"_execute_on_main error: {e}")

    def _set_clipboard_from_path_str(self, path_str: str):
        set_clipboard_image_clean(Path(path_str))

    # --- System Tray & Pause-Mode Save Location Manager Trigger ---
    def setup_tray(self):
        self.tray = QSystemTrayIcon(self._base_tray_icon, self.app)
        self.tray.setToolTip(f"Google Lens Service (Port {PORT})\n左键点击：截图上传 & 视觉检索归档")

        self.tray_menu = QMenu()
        self.tray_menu.setFont(make_ui_font(9, bold=False))
        self.tray_menu.setStyleSheet(TRAY_MENU_QSS)
        self.tray_menu.aboutToShow.connect(self._refresh_pause_save_menu_entry)

        self.act_tray_capture = self.tray_menu.addAction("截图并立即上传 (Alt+;)")
        self.act_tray_pause_lens = self.tray_menu.addAction("暂停触发 Google Lens (仅截图保存)")
        self.act_tray_pause_lens.setCheckable(True)
        self.act_tray_pause_lens.setChecked(self._pause_lens_upload)
        self.act_tray_pause_save_mgr = self.tray_menu.addAction("暂停保存位置: 桌面根目录...")

        self.act_tray_batch = self.tray_menu.addAction("打开视觉检索面板 (长按 F8)")
        self.act_tray_open_dir = self.tray_menu.addAction("打开当前截图保存目录")
        self.act_tray_setting = self.tray_menu.addAction("Setting (目录 / 命名 / 透明度)")
        self.tray_menu.addSeparator()
        self.act_tray_ping = self.tray_menu.addAction("健康检查测试 (Health Check)")
        self.act_tray_reload = self.tray_menu.addAction("Reload Service")
        self.act_tray_exit = self.tray_menu.addAction("Exit Service")

        self.act_tray_capture.triggered.connect(self.start_alt_semicolon_capture)
        self.act_tray_pause_lens.toggled.connect(self.set_pause_lens_upload)
        self.act_tray_pause_save_mgr.triggered.connect(self._open_pause_save_manager_from_tray)
        self.act_tray_batch.triggered.connect(lambda: g_bridge.show_menu_signal.emit({}))
        self.act_tray_open_dir.triggered.connect(self._open_current_target_from_tray)
        self.act_tray_setting.triggered.connect(lambda: self.menu_dialog.open_with_setting_panel())
        self.act_tray_ping.triggered.connect(lambda: os.startfile(f"http://127.0.0.1:{PORT}/ping"))
        self.act_tray_reload.triggered.connect(self.reload_service)
        self.act_tray_exit.triggered.connect(self.exit_service)

        self._refresh_pause_save_menu_entry()
        self.tray.setContextMenu(self.tray_menu)
        self.tray.activated.connect(self.on_tray_activated)
        self.tray.show()

    def _refresh_pause_save_menu_entry(self):
        paused = self._pause_lens_upload
        self.act_tray_pause_save_mgr.setEnabled(True)
        info = resolve_pause_save_dir_info(create_if_missing=False)
        disp = _elide_text(info["display_name"], 20)
        if paused:
            self.act_tray_pause_save_mgr.setText(f"暂停保存位置: {disp} ...")
        else:
            self.act_tray_pause_save_mgr.setText(f"暂停保存位置(预设): {disp} ...")

    def _open_pause_save_manager_from_tray(self):
        click_pos = QCursor.pos()
        QTimer.singleShot(0, lambda p=click_pos: self.pause_mgr_dialog.open_panel(anchor_pos=p))

    def _open_pause_save_manager_at(self, payload: dict):
        try:
            anchor = None
            if isinstance(payload, dict) and ("x" in payload or "y" in payload):
                px = int(payload.get("x", 0))
                py = int(payload.get("y", 0))
                if px != 0 or py != 0:
                    anchor = QPoint(px, py)
            self.pause_mgr_dialog.open_panel(anchor_pos=anchor)
        except Exception as e:
            log(f"_open_pause_save_manager_at error: {e}")

    def _refresh_pause_mgr_if_visible(self):
        if hasattr(self, "pause_mgr_dialog") and self.pause_mgr_dialog.isVisible():
            self.pause_mgr_dialog.refresh_view(force=True)

    def on_pause_save_dir_changed(self):
        self._refresh_pause_save_menu_entry()
        self._last_tray_state = None
        self.sync_tray_badge_from_disk()

    def _open_current_target_from_tray(self):
        try:
            if self._pause_lens_upload:
                target = resolve_pause_save_dir_info(create_if_missing=True)["dir_path"]
                record_recent_used_pause_dir(target)
                self._refresh_pause_mgr_if_visible()
                os.startfile(str(target))
                return
            st = get_active_capture_status()
            target = st["dir_path"]
            os.startfile(str(target if (target is not None and target.is_dir()) else st["root_dir"]))
        except Exception as e:
            log(f"_open_current_target_from_tray error: {e}")

    def sync_tray_badge_from_disk(self):
        try:
            st = get_active_capture_status()
            self.update_tray_badge(st["count"], st["limit"], st["display_name"], st["full_path"])
        except Exception as e:
            log(f"sync_tray_badge_from_disk error: {e}")

    def toggle_pause_lens_upload(self, show_center_toast: bool = True) -> bool:
        new_paused = not self._pause_lens_upload
        self.set_pause_lens_upload(new_paused, show_toast=not show_center_toast)
        if show_center_toast:
            if new_paused:
                disp = resolve_pause_save_dir_info(create_if_missing=False)["display_name"]
                g_bridge.show_center_toast_signal.emit(f"已暂停 Google Lens · 截图保存至 [{disp}]", 3000, "pause")
            else:
                g_bridge.show_center_toast_signal.emit("已恢复 Google Lens 视觉检索", 3000, "success")
        return new_paused

    def set_pause_lens_upload(self, paused: bool, show_toast: bool = True):
        paused = bool(paused)
        if paused == self._pause_lens_upload:
            return
        self._pause_lens_upload = paused
        save_pause_lens_upload(paused)

        if hasattr(self, "act_tray_pause_lens"):
            self.act_tray_pause_lens.blockSignals(True)
            self.act_tray_pause_lens.setChecked(paused)
            self.act_tray_pause_lens.blockSignals(False)

        self._refresh_pause_mgr_if_visible()
        self._refresh_pause_save_menu_entry()
        self._last_tray_state = None
        self.sync_tray_badge_from_disk()

        if show_toast:
            if paused:
                disp = resolve_pause_save_dir_info(create_if_missing=False)["display_name"]
                g_bridge.show_toast_signal.emit(f"已暂停触发 Google Lens · 截图将保存至 [{disp}]", 2400, "pause")
            else:
                g_bridge.show_toast_signal.emit("已恢复触发 Google Lens 视觉检索", 2000, "success")

    def update_tray_badge(self, count: int, limit: int, folder_name: str, full_path: str):
        if self.tray is None:
            return
        p_info = resolve_pause_save_dir_info(create_if_missing=False) if self._pause_lens_upload else None
        p_next = peek_next_pause_screenshot_name(p_info["dir_path"]) if p_info else ""
        p_key = (p_info["full_path"], p_info["fallback"], p_next) if p_info else None

        state = (count, limit, folder_name, full_path, self._pause_lens_upload, p_key)
        if state == self._last_tray_state:
            return
        self._last_tray_state = state

        try:
            if self._pause_lens_upload and p_info is not None:
                self.tray.setIcon(make_grayscale_icon(self._base_tray_icon))
                disp = _elide_text(p_info["display_name"], 26)
                tip = f"Google Lens [已暂停]\n位置: {disp}\n下次: {p_next}\n右键可改位置/恢复"
                self.tray.setToolTip(tip[:120])
            else:
                self.tray.setIcon(render_badged_tray_icon(self._base_tray_icon, count, limit))
                short_name = folder_name.replace("photos-archive-", "")
                self.tray.setToolTip(
                    f"Google Lens Service (Port {PORT})\n"
                    f"目标目录: {short_name} ({count}/{limit} 张)\n"
                    f"路径: {full_path}\n"
                    f"左键点击：打开控制面板"
                )
        except Exception as e:
            log(f"update_tray_badge error: {e}")

    def on_tray_activated(self, reason):
        if reason == TRAY_TRIGGER:
            g_bridge.show_menu_signal.emit({})

    # --- Alt+; Screenshot Capture & Clipboard Watcher ---
    def start_alt_semicolon_capture(self):
        try:
            now = time.monotonic()
            if (now - self._last_capture_req_ts) < CAPTURE_COOLDOWN_SEC:
                log("[Capture] Duplicate /capture request ignored within cooldown.")
                return
            if is_screenshot_overlay_active():
                log("[Capture] Screenshot overlay already active; ignoring /capture.")
                return

            self._last_capture_req_ts = now
            self.capture_fire_timer.stop()
            self.clip_watch_timer.stop()
            self._watch_active = False
            self._clip_check_scheduled = False

            if self.menu_dialog.isVisible():
                self.menu_dialog.hide()

            self._capture_wait_deadline = now + KEY_RELEASE_MAX_WAIT_SEC
            self.capture_fire_timer.start(110)
        except Exception as e:
            log(f"start_alt_semicolon_capture error: {e}")

    def _prepare_and_fire_alt_semicolon(self):
        try:
            lbtn_down = bool(user32.GetAsyncKeyState(0x01) & 0x8000)
            home_down = bool(user32.GetAsyncKeyState(0x24) & 0x8000)
            if (lbtn_down or home_down) and time.monotonic() < self._capture_wait_deadline:
                self.capture_fire_timer.start(20)
                return
            if is_screenshot_overlay_active():
                log("[Capture] Screenshot overlay became active before firing Alt+;.")
                return
            self._fire_alt_semicolon_and_watch()
        except Exception as e:
            log(f"_prepare_and_fire_alt_semicolon error: {e}")

    def _fire_alt_semicolon_and_watch(self):
        try:
            self._watch_baseline_seq = int(user32.GetClipboardSequenceNumber())
            self._watch_deadline = time.monotonic() + CLIPBOARD_WATCH_TIMEOUT_SEC
            self._watch_active = True
            self._clip_check_scheduled = False
            trigger_alt_semicolon_hotkey()
            self.clip_watch_timer.start()
        except Exception as e:
            log(f"_fire_alt_semicolon_and_watch error: {e}")

    def _poll_clipboard_for_screenshot(self):
        try:
            if not self._watch_active:
                self.clip_watch_timer.stop()
                return
            if time.monotonic() > self._watch_deadline:
                self._watch_active = False
                self._clip_check_scheduled = False
                self.clip_watch_timer.stop()
                return
            cur_seq = int(user32.GetClipboardSequenceNumber())
            if cur_seq != self._watch_baseline_seq:
                self._watch_baseline_seq = cur_seq
                if not self._clip_check_scheduled:
                    self._clip_check_scheduled = True
                    QTimer.singleShot(160, self._handle_clipboard_updated)
        except Exception as e:
            log(f"_poll_clipboard_for_screenshot error: {e}")

    def _handle_clipboard_updated(self):
        try:
            self._clip_check_scheduled = False
            if not self._watch_active:
                return
            if HAS_PIL:
                try:
                    c = ImageGrab.grabclipboard()
                    if isinstance(c, list):
                        valid_imgs = [
                            Path(str(x))
                            for x in c
                            if Path(str(x)).is_file() and Path(str(x)).suffix.lower() in IMAGE_EXTENSIONS
                        ]
                        if valid_imgs:
                            self._watch_active = False
                            self.clip_watch_timer.stop()
                            self._dispatch_captured_screenshot(img_paths=[valid_imgs[0]])
                            return
                    elif isinstance(c, Image.Image):
                        self._watch_active = False
                        self.clip_watch_timer.stop()
                        self._dispatch_captured_screenshot(clip_bitmap=c)
                        return
                except Exception as e:
                    log(f"ImageGrab.grabclipboard check warning: {e}")

            qimg = QApplication.clipboard().image()
            if not qimg.isNull():
                self._watch_active = False
                self.clip_watch_timer.stop()
                self._dispatch_captured_screenshot(qimage_capture=qimg)
        except Exception as e:
            log(f"_handle_clipboard_updated error: {e}")

    def _dispatch_captured_screenshot(self, img_paths=None, clip_bitmap=None, qimage_capture=None):
        if self._pause_lens_upload:
            self._save_captured_paused(img_paths, clip_bitmap, qimage_capture)
        else:
            self._archive_and_upload_captured(img_paths, clip_bitmap, qimage_capture)

    def _save_captured_paused(self, img_paths=None, clip_bitmap=None, qimage_capture=None):
        try:
            saved_path, dir_info = save_paused_screenshot(
                img_paths=img_paths, clip_bitmap=clip_bitmap, qimage_capture=qimage_capture
            )
            if saved_path is None:
                g_bridge.show_toast_signal.emit("暂停截图保存失败", 1800, "error")
                return

            record_recent_used_pause_dir(dir_info["dir_path"])
            self._last_tray_state = None
            self.sync_tray_badge_from_disk()
            if self.pause_mgr_dialog.isVisible():
                self.pause_mgr_dialog.refresh_view(force=True)
            if dir_info["fallback"]:
                msg = f"原自定义目录不可用，已存至桌面 · {saved_path.name}"
            elif dir_info["is_default"]:
                msg = f"已截图保存至桌面 · {saved_path.name}"
            else:
                msg = f"已保存至 [{dir_info['display_name']}] · {saved_path.name}"
            g_bridge.show_toast_signal.emit(msg, 2200, "success")
        except Exception as e:
            log(f"_save_captured_paused error: {e}")
            g_bridge.show_toast_signal.emit("暂停截图保存异常", 1800, "error")

    def _archive_and_upload_captured(self, img_paths=None, clip_bitmap=None, qimage_capture=None):
        try:
            saved_paths, archive_dir, rolled_over = self.archive_mgr.process_archive(
                img_paths or [],
                clip_bitmap=clip_bitmap,
                qimage_capture=qimage_capture,
                open_markdown=False,
                use_shared_capture_folder=True,
                return_meta=True,
            )
            if not saved_paths:
                g_bridge.show_toast_signal.emit("截图归档失败", 1800, "error")
                return

            captured_path = saved_paths[0]
            upload_target, _ = compress_image_if_needed(captured_path, MAX_BYTES)
            if not set_clipboard_image_clean(upload_target):
                log("Warning: clipboard image verification returned false.")

            launch_lens_new_window_and_paste(min_delay_sec=1.15)
            self.menu_dialog.refresh_active_folder_badge(force_tray=True)
            st = get_active_capture_status()
            folder_disp = (archive_dir.name if archive_dir else st["display_name"]).replace("photos-archive-", "")
            if rolled_over:
                toast_msg = f"已满自动顺延至 [{folder_disp}] · {captured_path.name} (共 {st['count']}/{st['limit']} 张)"
            else:
                toast_msg = f"已存 {captured_path.name} 至 [{folder_disp}] (共 {st['count']}/{st['limit']} 张)"
            g_bridge.show_toast_signal.emit(toast_msg, 2400, "success")
        except Exception as e:
            log(f"_archive_and_upload_captured error: {e}")
            g_bridge.show_toast_signal.emit("截图上传异常", 1800, "error")

    def reload_service(self):
        cleanup_mutex()
        pyw = sys.executable
        if pyw.lower().endswith("python.exe"):
            cand = Path(pyw).with_name("pythonw.exe")
            if cand.exists():
                pyw = str(cand)
        flags = getattr(subprocess, "CREATE_NO_WINDOW", 0x08000000)
        subprocess.Popen([pyw, str(Path(__file__).resolve())], cwd=str(SCRIPT_DIR), creationflags=flags)
        self.tray.hide()
        self.app.quit()

    def exit_service(self):
        self.tray.hide()
        cleanup_mutex()
        self.app.quit()


def main():
    install_global_exception_hooks()
    enforce_single_instance()
    log("=== Google Lens Modern UI Service Started (Modular Edition) ===")
    main_app = LensMainApp()
    start_http_server_thread()
    exit_code = main_app.app.exec() if hasattr(main_app.app, "exec") else main_app.app.exec_()
    log(f"=== Google Lens Modern UI Service Exited (code={exit_code}) ===")
    sys.exit(exit_code)


if __name__ == "__main__":
    main()