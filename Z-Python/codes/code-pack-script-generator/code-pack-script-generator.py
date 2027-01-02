# -*- coding: utf-8 -*-
"""CodePacker 独立打包脚本生成器主入口。"""

import os
import subprocess
import sys
from pathlib import Path

_ROOT_DIR = str(Path(__file__).resolve().parent)
if _ROOT_DIR not in sys.path:
    sys.path.insert(0, _ROOT_DIR)

from modules.config import (
    DEFAULT_IGNORE_DIRS,
    clamp_transparency,
    load_saved_transparency,
    make_ui_font,
    save_transparency_config,
)
from modules.dialogs import PastePathsDialog, UnifiedFileFolderPickerDialog
from modules.qt_compat import (
    FLAG_CARD_WINDOW,
    KEY_DELETE,
    KEY_DOWN,
    KEY_UP,
    KEY_V,
    MOD_ALT,
    MOD_CTRL,
    QApplication,
    QLineEdit,
    QListWidgetItem,
    QMenu,
    QMessageBox,
    QSize,
    QTimer,
    QWidget,
    WA_TRANSLUCENT,
)
from modules.script_template import build_standalone_script_code, parse_ignore_rules
from modules.theme import (
    apply_clear_btn_style,
    apply_status_style,
    apply_transparency_theme as theme_apply_transparency,
    build_context_menu_style,
    update_setting_btn_style,
    update_tab_buttons,
)
from modules.ui_builder import build_main_ui
from modules.widgets import TargetRowWidget
from modules.win_utils import (
    copy_file_to_clipboard,
    force_close_and_release,
    get_windows_desktop,
)
from modules.window_controller import FramelessWindowMixin


class CodePackerGeneratorPopup(FramelessWindowMixin, QWidget):
    """主悬浮面板：CodePacker 独立打包脚本生成器。"""

    def __init__(self):
        super().__init__()
        self.setWindowFlags(FLAG_CARD_WINDOW)
        self.setAttribute(WA_TRANSLUCENT)
        self.setAcceptDrops(True)
        self.setMouseTracking(True)

        self.selected_items: list[tuple[str, str]] = []
        self.desktop_dir = get_windows_desktop()
        self.transparency = load_saved_transparency()
        self.is_setting_open = False
        self.is_confirming_clear = False
        self.current_tab_idx = 0

        self.init_window_controller_state()

        self.clear_confirm_timer = QTimer(self)
        self.clear_confirm_timer.setSingleShot(True)
        self.clear_confirm_timer.timeout.connect(self.reset_clear_confirm)

        self.save_config_timer = QTimer(self)
        self.save_config_timer.setSingleShot(True)
        self.save_config_timer.timeout.connect(lambda: save_transparency_config(self.transparency))

        build_main_ui(self)
        self.apply_transparency_theme(self.transparency, save=False)
        QApplication.instance().installEventFilter(self)

    # ==========================================================================
    # 统一入口：一步同时勾选文件与文件夹 + 拖拽 + 批量粘贴
    # ==========================================================================
    def open_unified_picker(self):
        dlg = UnifiedFileFolderPickerDialog(self, transparency=self.transparency)
        if dlg.exec() and dlg.selected_paths:
            d, f = self._ingest_paths(dlg.selected_paths)
            self._report_added(d, f)

    def _ingest_paths(self, raw_paths: list[str]) -> tuple[int, int]:
        added_dirs = 0
        added_files = 0
        existing_set = {existing for _, existing in self.selected_items}

        for raw in raw_paths:
            cleaned = str(raw).strip().strip('"').strip("'")
            if not cleaned:
                continue
            p = Path(cleaned)
            if not p.exists():
                continue
            norm = str(p.resolve())
            if norm in existing_set:
                continue
            if p.is_dir():
                self.selected_items.append(("DIR", norm))
                existing_set.add(norm)
                added_dirs += 1
            elif p.is_file():
                self.selected_items.append(("FILE", norm))
                existing_set.add(norm)
                added_files += 1

        if added_dirs > 0 or added_files > 0:
            self.refresh_list()
        return added_dirs, added_files

    def _report_added(self, added_dirs: int, added_files: int):
        if added_dirs + added_files <= 0:
            self._set_status("未新增项目（路径不存在或已在列表中）", warn=True)
            return
        parts = []
        if added_dirs:
            parts.append(f"{added_dirs} 个文件夹")
        if added_files:
            parts.append(f"{added_files} 个文件")
        self._set_status(f"✔ 已添加 {'、'.join(parts)}")

    def open_paste_dialog(self):
        dlg = PastePathsDialog(self, transparency=self.transparency)
        if dlg.exec():
            d, f = self._ingest_paths(dlg.result_lines)
            self._report_added(d, f)

    def dragEnterEvent(self, event):
        mime = event.mimeData()
        if mime.hasUrls() or mime.hasText():
            event.acceptProposedAction()
        else:
            event.ignore()

    def dropEvent(self, event):
        mime = event.mimeData()
        paths = []
        if mime.hasUrls():
            paths.extend(u.toLocalFile() for u in mime.urls() if u.isLocalFile())
        elif mime.hasText():
            paths.extend(mime.text().splitlines())

        if paths:
            d, f = self._ingest_paths(paths)
            self._report_added(d, f)
            event.acceptProposedAction()

    # ==========================================================================
    # 列表渲染、排序与上下文操作
    # ==========================================================================
    def refresh_list(self):
        cur_row = self.list_widget.currentRow()
        self.list_widget.clear()

        for idx, (kind, path_str) in enumerate(self.selected_items):
            row_widget = TargetRowWidget(idx, kind, path_str, self.transparency, self.list_widget)
            row_widget.move_up_clicked.connect(lambda r: self.move_item(r, -1))
            row_widget.move_down_clicked.connect(lambda r: self.move_item(r, 1))
            row_widget.remove_clicked.connect(self.remove_item_at)

            item = QListWidgetItem(self.list_widget)
            item.setSizeHint(QSize(0, 42))
            self.list_widget.addItem(item)
            self.list_widget.setItemWidget(item, row_widget)

        total = len(self.selected_items)
        dir_cnt = sum(1 for k, _ in self.selected_items if k == "DIR")
        file_cnt = total - dir_cnt
        if total == 0:
            self.count_lbl.setText("0 项")
            self.list_stack.setCurrentIndex(0)
        else:
            self.count_lbl.setText(f"{total} 项 ({dir_cnt}目录/{file_cnt}文件)")
            self.list_stack.setCurrentIndex(1)
            target_row = max(0, min(cur_row if cur_row >= 0 else 0, total - 1))
            self.list_widget.setCurrentRow(target_row)

        if self.current_tab_idx == 1:
            self._update_preview_content()

    def on_row_selected(self, row: int):
        for i in range(self.list_widget.count()):
            item = self.list_widget.item(i)
            w = self.list_widget.itemWidget(item)
            if isinstance(w, TargetRowWidget):
                w.update_style(i == row, self.transparency)

    def move_item(self, idx: int, direction: int):
        new_idx = idx + direction
        if 0 <= idx < len(self.selected_items) and 0 <= new_idx < len(self.selected_items):
            self.selected_items[idx], self.selected_items[new_idx] = (
                self.selected_items[new_idx],
                self.selected_items[idx],
            )
            self.refresh_list()
            self.list_widget.setCurrentRow(new_idx)

    def move_item_to_top(self, idx: int):
        if 0 < idx < len(self.selected_items):
            entry = self.selected_items.pop(idx)
            self.selected_items.insert(0, entry)
            self.refresh_list()
            self.list_widget.setCurrentRow(0)

    def remove_item_at(self, idx: int):
        if 0 <= idx < len(self.selected_items):
            del self.selected_items[idx]
            self.refresh_list()
            self._set_status("已移除 1 项")

    def remove_selected_rows(self):
        rows = sorted({idx.row() for idx in self.list_widget.selectedIndexes()}, reverse=True)
        if not rows:
            cur = self.list_widget.currentRow()
            if cur >= 0:
                rows = [cur]
        if not rows:
            return
        for r in rows:
            if 0 <= r < len(self.selected_items):
                del self.selected_items[r]
        self.refresh_list()
        self._set_status(f"已移除 {len(rows)} 项")

    def on_clear_clicked(self):
        if not self.selected_items:
            return
        if not self.is_confirming_clear:
            self.is_confirming_clear = True
            self._apply_clear_btn_style()
            self.clear_confirm_timer.start(3500)
            return
        self.clear_confirm_timer.stop()
        self.reset_clear_confirm()
        self.selected_items.clear()
        self.refresh_list()
        self._set_status("已清空所有打包目标")

    def reset_clear_confirm(self):
        self.is_confirming_clear = False
        self._apply_clear_btn_style()

    def on_list_context_menu(self, pos):
        item = self.list_widget.itemAt(pos)
        if not item:
            return
        row = self.list_widget.row(item)
        if row < 0 or row >= len(self.selected_items):
            return
        _, path_str = self.selected_items[row]

        menu = QMenu(self)
        menu.setFont(make_ui_font(8.5, bold=False))
        menu.setStyleSheet(build_context_menu_style(self.transparency > 0))

        act_reveal = menu.addAction("在资源管理器中定位")
        menu.addSeparator()
        act_top = menu.addAction("移至最顶部")
        act_up = menu.addAction("上移一项")
        act_down = menu.addAction("下移一项")
        menu.addSeparator()
        act_del = menu.addAction("移除此项")

        chosen = menu.exec(self.list_widget.mapToGlobal(pos))
        if chosen == act_reveal and sys.platform == "win32":
            subprocess.Popen(["explorer", "/select,", str(Path(path_str))])
        elif chosen == act_top:
            self.move_item_to_top(row)
        elif chosen == act_up:
            self.move_item(row, -1)
        elif chosen == act_down:
            self.move_item(row, 1)
        elif chosen == act_del:
            self.remove_item_at(row)

    # ==========================================================================
    # 忽略文件夹配置
    # ==========================================================================
    def _toggle_ignore_input(self, checked: bool):
        self.input_ignore_dirs.setEnabled(checked)
        self.pick_ignore_btn.setEnabled(checked)
        self.reset_ignore_btn.setEnabled(checked)

    def open_ignore_picker(self):
        target_dirs = [Path(p) for k, p in self.selected_items if k == "DIR"]
        dlg = UnifiedFileFolderPickerDialog(
            self,
            transparency=self.transparency,
            dirs_only=True,
            initial_dirs=target_dirs,
        )
        if not dlg.exec() or not dlg.selected_paths:
            return

        names, paths = parse_ignore_rules(self.input_ignore_dirs.text())
        seen_paths = {p.lower() for p in paths}
        added = 0
        for raw in dlg.selected_paths:
            norm = str(Path(raw).resolve()).replace("\\", "/").rstrip("/")
            if len(norm) == 2 and norm[1] == ":":
                norm += "/"
            key = norm.lower()
            if key not in seen_paths:
                seen_paths.add(key)
                paths.append(norm)
                added += 1

        if added:
            merged = names + paths
            self.input_ignore_dirs.setText(", ".join(merged))
            self._set_status(f"✔ 已添加 {added} 个忽略文件夹", ok=True)
            if self.current_tab_idx == 1:
                self._update_preview_content()
        else:
            self._set_status("所选文件夹已在忽略列表中", warn=True)

    def reset_ignore_dirs(self):
        self.chk_ignore_dirs.setChecked(True)
        self.input_ignore_dirs.setText(DEFAULT_IGNORE_DIRS)
        self._set_status("已恢复默认忽略文件夹列表")
        if self.current_tab_idx == 1:
            self._update_preview_content()

    # ==========================================================================
    # 视图切换、预览、脚本生成与运行测试
    # ==========================================================================
    def switch_tab(self, idx: int):
        self.current_tab_idx = idx
        self.stack.setCurrentIndex(idx)
        self._update_tab_buttons()
        if idx == 1:
            self._update_preview_content()

    def _toggle_ext_input(self, checked: bool):
        self.input_exts.setEnabled(not checked)

    def _build_current_code(self) -> tuple[str, str, str]:
        script_name = self.input_script_name.text().strip() or "custom-pack.py"
        if not script_name.lower().endswith(".py"):
            script_name += ".py"

        md_name = self.input_md_name.text().strip() or "all-packed.md"
        if not md_name.lower().endswith(".md"):
            md_name += ".md"

        project_title = self.input_project_title.text().strip() or "Project Modular Codebase"
        raw_exts = [e.strip().lower() for e in self.input_exts.text().split(",") if e.strip()]
        allowed_exts = [e if e.startswith(".") else f".{e}" for e in raw_exts]
        target_paths = [p for _, p in self.selected_items]

        if self.chk_ignore_dirs.isChecked():
            ignore_dirs, ignore_paths = parse_ignore_rules(self.input_ignore_dirs.text())
        else:
            ignore_dirs, ignore_paths = [], []

        code = build_standalone_script_code(
            project_title=project_title,
            md_filename=md_name,
            target_paths=target_paths,
            allowed_exts=allowed_exts,
            include_all_text=self.chk_all_text.isChecked(),
            enable_image_index=self.chk_image_index.isChecked(),
            ignore_dirs=ignore_dirs,
            ignore_paths=ignore_paths,
        )
        return script_name, md_name, code

    def _update_preview_content(self):
        script_name, md_name, code = self._build_current_code()
        self.txt_preview.setPlainText(code)
        lines = len(code.splitlines())
        size_kb = round(len(code.encode("utf-8")) / 1024, 1)
        self.prv_info_lbl.setText(f"{script_name} → {md_name}  ({lines} 行 · {size_kb} KB)")

    def copy_preview_source(self):
        _, _, code = self._build_current_code()
        QApplication.clipboard().setText(code)
        self._set_status("✔ 已复制生成脚本源码到剪贴板")

    def _set_status(self, text: str, ok: bool = False, warn: bool = False, err: bool = False):
        apply_status_style(self, text, ok=ok, warn=warn, err=err)

    def generate_script(self, silent: bool = False) -> Path | None:
        if not self.selected_items:
            QMessageBox.warning(self, "提示", "请至少添加一个文件夹或文件！")
            return None

        script_name, md_name, script_code = self._build_current_code()
        output_script_path = self.desktop_dir / script_name

        try:
            compile(script_code, str(output_script_path), "exec")
        except SyntaxError as se:
            QMessageBox.critical(self, "脚本生成校验失败", f"生成的脚本存在语法错误：\n{se}")
            return None

        try:
            force_close_and_release(output_script_path)
            with open(output_script_path, "w", encoding="utf-8", newline="\n") as out_f:
                out_f.write(script_code)
        except Exception as e:
            QMessageBox.critical(self, "写入失败", f"无法保存脚本至桌面：\n{e}")
            return None

        idx_tip = "（含图片资源索引）" if self.chk_image_index.isChecked() else ""
        if copy_file_to_clipboard(output_script_path):
            self._set_status(f"✔ 已保存至桌面并复制文件实体：{script_name}", ok=True)
            if not silent:
                QMessageBox.information(
                    self,
                    "生成并复制成功",
                    f"定制打包脚本已保存至桌面：\n{output_script_path}\n\n"
                    f"✔ 该脚本【文件实体】已复制到剪贴板（可直接 Ctrl+V 粘贴发送）。\n"
                    f"✔ 运行此脚本后，会自动扫描所选文件及所有子目录{idx_tip}，将生成的 {md_name} 保存到桌面并复制文件到剪贴板。",
                )
        else:
            self._set_status(f"⚠ 脚本已保存至桌面，但剪贴板写入受阻：{script_name}", warn=True)
            if not silent:
                QMessageBox.warning(
                    self,
                    "已保存但剪贴板异常",
                    f"脚本已保存至桌面：\n{output_script_path}\n\n但未能写入系统剪贴板，请检查是否有剪贴板管理软件冲突。",
                )
        return output_script_path

    def run_generated_script(self):
        script_path = self.generate_script(silent=True)
        if not script_path or not script_path.exists():
            return
        self._set_status("正在执行打包测试...")
        QApplication.processEvents()
        try:
            creation_flags = 0x08000000 if sys.platform == "win32" else 0
            env = os.environ.copy()
            env["PYTHONUTF8"] = "1"
            env["PYTHONIOENCODING"] = "utf-8"
            proc = subprocess.run(
                [sys.executable, str(script_path), "--no-pause"],
                capture_output=True, text=True, encoding="utf-8",
                errors="replace", env=env, creationflags=creation_flags,
            )
            log_text = (proc.stdout or "") + ("\n[STDERR]\n" + proc.stderr if proc.stderr else "")
            if proc.returncode == 0:
                self._set_status("✔ 测试运行成功，Markdown 已保存至桌面并复制到剪贴板！", ok=True)
                QMessageBox.information(self, "测试运行成功", log_text.strip() or "打包完成！")
            else:
                self._set_status("✖ 测试运行出现异常", err=True)
                QMessageBox.critical(self, "运行输出异常", log_text.strip() or f"退出码: {proc.returncode}")
        except Exception as e:
            self._set_status("✖ 无法启动生成的脚本", err=True)
            QMessageBox.critical(self, "运行失败", f"无法启动生成的脚本：\n{e}")

    # ==========================================================================
    # Setting 透明度主题代理与键盘快捷键
    # ==========================================================================
    def toggle_setting_panel(self):
        self.is_setting_open = not self.is_setting_open
        self.setting_panel.setVisible(self.is_setting_open)
        self._update_setting_btn_style()

    def set_transparency_from_preset(self, value: int):
        clamped = clamp_transparency(value)
        if self.opacity_slider.value() != clamped:
            self.opacity_slider.setValue(clamped)
        else:
            self.apply_transparency_theme(clamped, save=True)

    def _update_tab_buttons(self):
        update_tab_buttons(self)

    def _update_setting_btn_style(self):
        update_setting_btn_style(self)

    def _apply_clear_btn_style(self):
        apply_clear_btn_style(self)

    def apply_transparency_theme(self, transparency: int, save: bool = True):
        theme_apply_transparency(self, transparency, save=save)

    def keyPressEvent(self, event):
        key = event.key()
        mods = event.modifiers()
        focus_w = QApplication.focusWidget()

        if key == KEY_DELETE and not isinstance(focus_w, QLineEdit):
            self.remove_selected_rows()
            return

        if (mods & MOD_CTRL) and key == KEY_V and not isinstance(focus_w, QLineEdit):
            mime = QApplication.clipboard().mimeData()
            paths = []
            if mime.hasUrls():
                paths.extend(u.toLocalFile() for u in mime.urls() if u.isLocalFile())
            elif mime.hasText():
                paths.extend(mime.text().splitlines())
            if paths:
                d, f = self._ingest_paths(paths)
                self._report_added(d, f)
            return

        if (mods & MOD_ALT) and key in (KEY_UP, KEY_DOWN):
            cur = self.list_widget.currentRow()
            if cur >= 0:
                self.move_item(cur, -1 if key == KEY_UP else 1)
            return

        super().keyPressEvent(event)


def main():
    app = QApplication(sys.argv)
    win = CodePackerGeneratorPopup()
    win.show()
    sys.exit(app.exec())


if __name__ == "__main__":
    main()