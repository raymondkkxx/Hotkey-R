# -*- coding: utf-8 -*-
"""
业务交互动作控制器:
- 文件夹/文件导入与树刷新 (同步展示图片索引数)
- 工作区根目录与导出目录切换
- 批量全选 / 全不选 / 反选 / 清空
- Markdown 打包、CF_HDROP 文件对象自动写入剪贴板与资源管理器定位
"""

from __future__ import annotations

from pathlib import Path
from typing import Callable

from modules.config import AppConfig
from modules.packager import CodePackagerEngine, ImportResult
from modules.qt_compat import MSG_NO, MSG_YES, QFileDialog, QMessageBox, QWidget
from modules.win_utils import copy_file_object_to_clipboard, reveal_in_explorer
from widgets.file_tree import FileTreeWidget


class PackActionsController:
    def __init__(
        self,
        window: QWidget,
        engine: CodePackagerEngine,
        config: AppConfig,
        tree: FileTreeWidget,
        on_status: Callable[[str, str], None],
        on_refresh_workspace: Callable[[], None],
        on_refresh_metrics: Callable[[], None],
        on_schedule_save: Callable[[], None],
        on_notify: Callable[[str, str], None],
    ):
        self._window = window
        self._engine = engine
        self._config = config
        self._tree = tree
        self._on_status = on_status
        self._on_refresh_workspace = on_refresh_workspace
        self._on_refresh_metrics = on_refresh_metrics
        self._on_schedule_save = on_schedule_save
        self._on_notify = on_notify

    # -------------------- 导入与目录切换 --------------------
    def import_paths(self, paths: list[Path], source_label: str = "导入") -> None:
        res: ImportResult = self._engine.import_paths(
            paths,
            scan_all_text=self._config.scan_all_text,
        )
        self._tree.rebuild()
        self._on_refresh_metrics()

        parts: list[str] = []
        if res.added_count > 0 or res.added_images_count == 0:
            parts.append(f"{source_label}新增 {res.added_count} 个文件")
        if res.added_images_count > 0:
            parts.append(f"索引图片 {res.added_images_count} 张")
        if res.skipped_count > 0:
            parts.append(f"跳过重复 {res.skipped_count}")
        if res.ignored_count > 0:
            parts.append(f"忽略不支持/二进制 {res.ignored_count}")
        msg = " · ".join(parts)

        accent = "primary" if (res.added_count > 0 or res.added_images_count > 0) else "orange"
        self._on_status(msg, accent)
        if res.added_count > 0 and res.added_images_count > 0:
            self._on_notify(f"已导入 {res.added_count} 个文件 · 索引 {res.added_images_count} 张图片", "success")
        elif res.added_count > 0:
            self._on_notify(f"已导入 {res.added_count} 个文件", "success")
        elif res.added_images_count > 0:
            self._on_notify(f"已索引 {res.added_images_count} 张图片", "info")

    def select_folder_dialog(self) -> None:
        target = QFileDialog.getExistingDirectory(
            self._window,
            "选择要导入的文件夹",
            str(self._engine.project_root),
        )
        if not target:
            return
        self.import_paths([Path(target)], source_label="目录扫描")

    def select_files_dialog(self) -> None:
        files, _ = QFileDialog.getOpenFileNames(
            self._window,
            "选择要添加的文件",
            str(self._engine.project_root),
        )
        if not files:
            return
        self.import_paths([Path(f) for f in files], source_label="手动添加")

    def change_root_directory(self) -> None:
        target = QFileDialog.getExistingDirectory(
            self._window,
            "切换 Root 工作区基准目录",
            str(self._engine.project_root),
        )
        if not target:
            return
        new_root = Path(target).resolve()
        self._engine.set_project_root(new_root)
        # 对落在新基准目录内的代码与图片条目重算相对路径，外部目录保留原有层级
        for p, entry in self._engine.entries.items():
            try:
                entry.rel_path = p.relative_to(new_root).as_posix()
            except ValueError:
                pass
        for p, img_entry in self._engine.image_entries.items():
            try:
                img_entry.rel_path = p.relative_to(new_root).as_posix()
            except ValueError:
                pass
        self._on_refresh_workspace()
        self._tree.rebuild()
        self._on_refresh_metrics()
        self._on_status(f"已切换基准目录: {new_root.name}", "primary")

    def change_output_directory(self) -> None:
        target = QFileDialog.getExistingDirectory(
            self._window,
            "选择 Markdown 导出目录",
            str(self._engine.output_dir),
        )
        if not target:
            return
        new_dir = Path(target).resolve()
        self._engine.set_output_dir(new_dir)
        self._config.output_dir = str(new_dir)
        self._on_schedule_save()
        self._on_refresh_workspace()
        self._on_refresh_metrics()
        self._on_status(f"导出目录已更新: {new_dir.name}", "orange")

    # -------------------- 勾选操作 --------------------
    def select_all(self) -> None:
        self._engine.select_all()
        self._tree.rebuild()
        self._on_refresh_metrics()
        self._on_status("已全选全部候选文件", "primary")

    def deselect_all(self) -> None:
        self._engine.deselect_all()
        self._tree.rebuild()
        self._on_refresh_metrics()
        self._on_status("已取消全部勾选", "normal")

    def invert_selection(self) -> None:
        self._engine.invert_selection()
        self._tree.rebuild()
        self._on_refresh_metrics()
        self._on_status("已反转勾选状态", "primary")

    def clear_all(self) -> None:
        if not self._engine.entries and not self._engine.image_entries:
            return
        self._engine.clear_all()
        self._tree.rebuild()
        self._on_refresh_metrics()
        self._on_status("列表与图片索引已清空 · 可继续拖入新文件或文件夹", "normal")

    # -------------------- 打包、剪贴板文件复制与定位 --------------------
    def generate_and_copy_pack(self) -> None:
        result = self._engine.generate_markdown_pack(
            include_dir_tree=self._config.include_dir_tree,
            include_image_index=self._config.include_image_index,
        )
        if not result.success or result.target_path is None:
            msg = result.error or "未知错误"
            self._on_status(f"打包失败: {msg}", "rose")
            QMessageBox.warning(self._window, "无法打包", msg)
            return

        target = result.target_path
        copied = False
        if self._config.auto_copy_file:
            copied = copy_file_object_to_clipboard(target, hwnd=0)

        self._on_refresh_metrics()
        img_suffix = f", {result.image_count} images" if result.image_count > 0 else ""

        if self._config.auto_copy_file:
            if copied:
                msg = f"已生成并复制 .md 文件对象: {target.name} ({result.file_count} files{img_suffix}) · 可直接 Ctrl+V"
                self._on_status(msg, "rose")
                self._on_notify(f"已打包并复制文件: {target.name}", "success")
            else:
                msg = f"已保存 {target.name}，但剪贴板文件写入失败"
                self._on_status(msg, "orange")
                self._on_notify(msg, "warning")
        else:
            msg = f"已保存: {target.name} ({result.file_count} files{img_suffix})"
            self._on_status(msg, "primary")
            self._on_notify(msg, "info")

        if self._config.reveal_prompt:
            copy_note = (
                "已将 Markdown 文件对象本身写入剪贴板，可在资源管理器、微信或 AI 对话框直接 Ctrl+V 粘贴附件。"
                if copied
                else ("已关闭自动复制文件对象。" if not self._config.auto_copy_file else "文件已保存，但剪贴板写入失败。")
            )
            img_line = f"索引图片: {result.image_count} 张\n" if result.image_count > 0 else ""
            ans = QMessageBox.question(
                self._window,
                "打包完成",
                f"生成文件: {target.name}\n"
                f"保存路径: {target.parent}\n"
                f"包含文件: {result.file_count} 个 · {result.total_lines:,} 行\n"
                f"{img_line}\n"
                f"{copy_note}\n\n"
                "是否在资源管理器中定位并选中该文件？",
                MSG_YES | MSG_NO,
                MSG_NO,
            )
            if ans == MSG_YES:
                reveal_in_explorer(target)

    def copy_latest_pack_manual(self) -> None:
        target = self._engine.find_latest_pack()
        if target is None:
            self._on_status("尚未生成打包文件，请先点击“打包并复制文件”", "orange")
            return

        if copy_file_object_to_clipboard(target, hwnd=0):
            self._engine.last_generated_file = target
            self._on_status(f"已复制文件对象到剪贴板: {target.name} · Ctrl+V 直接粘贴", "rose")
            self._on_notify(f"已复制文件对象: {target.name}", "success")
        else:
            self._on_status(f"复制失败: {target.name}", "rose")
            QMessageBox.warning(self._window, "复制失败", f"无法将文件对象写入剪贴板:\n{target}")

    def reveal_latest_pack(self) -> None:
        target = self._engine.find_latest_pack()
        if target is not None:
            reveal_in_explorer(target)
            self._on_status(f"已在资源管理器中定位: {target.name}", "primary")
        else:
            reveal_in_explorer(self._engine.output_dir)
            self._on_status("已打开导出目录", "normal")

    def reveal_target(self, target) -> None:
        if isinstance(target, Path):
            reveal_in_explorer(target)