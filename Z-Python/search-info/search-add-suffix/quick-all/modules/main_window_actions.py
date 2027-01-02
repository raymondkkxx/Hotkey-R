# -*- coding: utf-8 -*-
"""
主窗口业务逻辑 Mixin：
负责搜索引擎增删改排、组合存档切换与持久化、前后缀模版管理、
实时预览、窗口置顶/透明度/尺寸状态保存，以及“设为激活状态并关闭”。
"""

from __future__ import annotations

import copy
import html

from .constants import (
    DEFAULT_ENGINES,
    DEFAULT_PANEL_HEIGHT,
    DEFAULT_PANEL_WIDTH,
    FONT_STYLE_BASE,
    clamp_transparency,
)
from .dialogs import EngineEditDialog, ProfileEditDialog
from .engine_row import EngineRowWidget
from .qt_compat import (
    MSG_NO,
    MSG_YES,
    QApplication,
    QMessageBox,
    clear_layout,
    exec_obj,
)
from .storage import (
    apply_profile_to_engines,
    build_unique_engine_id,
    compute_combo_stats,
    create_profile,
    get_active_profile,
    is_profile_dirty,
    prune_engine_id_from_profiles,
    save_engines_to_profile,
)
from .theme import build_palette


class QuickAllWindowActionsMixin:
    """与 QuickAllMainWindow 搭配使用的业务事件处理 Mixin。"""

    # ------------------------------------------------------------------
    # 状态读写与反馈
    # ------------------------------------------------------------------
    def _build_state_dict(self) -> dict:
        return {
            "engines": self.engines,
            "active_index": self.active_index,
            "presets": self.presets,
            "active_profile_id": self.active_profile_id,
            "profiles": self.profiles,
            "ui": {
                "transparency": self.transparency,
                "always_on_top": self.always_on_top,
                "width": int(self.ui_cfg.get("width", DEFAULT_PANEL_WIDTH)),
                "height": int(self.ui_cfg.get("height", DEFAULT_PANEL_HEIGHT)),
            },
        }

    def save_all(self, sync_tasks: bool = True, status_msg: str = "") -> bool:
        ok, err = self.store.save(self._build_state_dict(), sync_tasks=sync_tasks)
        if not ok:
            self.show_status(f"保存失败：{err}", level="rose", timeout_ms=5000)
            return False
        if status_msg:
            self.show_status(status_msg, level="orange", timeout_ms=3200)
        return True

    def schedule_config_save(self, sync_tasks: bool = False) -> None:
        self._pending_sync_tasks = self._pending_sync_tasks or bool(sync_tasks)
        self._save_config_timer.start(260)

    def _flush_scheduled_config_save(self) -> None:
        sync_tasks = self._pending_sync_tasks
        self._pending_sync_tasks = False
        self.save_all(sync_tasks=sync_tasks)

    def schedule_ui_save(self) -> None:
        self._save_ui_timer.start(260)

    def _flush_ui_save(self) -> None:
        self.save_all(sync_tasks=False)

    def show_status(self, message: str, level: str = "normal", timeout_ms: int = 3200) -> None:
        p = build_palette(self.transparency)
        if level == "rose":
            color = p["rose"]
        elif level == "orange":
            color = p["orange"]
        else:
            color = p["text_muted"]
        self.lbl_status.setText(message)
        self.lbl_status.setStyleSheet(
            f"{FONT_STYLE_BASE} color: {color}; background: transparent; border: none;"
        )
        if timeout_ms > 0:
            self._status_timer.start(timeout_ms)
        else:
            self._status_timer.stop()

    def _reset_status(self) -> None:
        stats = compute_combo_stats(self.engines)
        active = get_active_profile(self.profiles, self.active_profile_id)
        prof_name = active.get("name", "未选") if active else "未选"
        p = build_palette(self.transparency)
        self.lbl_status.setText(
            f"就绪 · 组合【{prof_name}】· 已启 {stats['enabled']}/{stats['total']} 项 · 配置实时同步"
        )
        self.lbl_status.setStyleSheet(
            f"{FONT_STYLE_BASE} color: {p['text_muted']}; background: transparent; border: none;"
        )

    def refresh_summary_badges(self) -> None:
        stats = compute_combo_stats(self.engines)
        total = stats["total"]
        enabled = stats["enabled"]

        self.lbl_header_count.setText(f"{enabled}/{total} 启用")
        self.lbl_engine_count.setText(f"{enabled}/{total}")
        self.lbl_preset_count.setText(f"{len(self.presets)}")

        active_profile = get_active_profile(self.profiles, self.active_profile_id)
        dirty = is_profile_dirty(self.engines, active_profile)
        stats_text = (
            f"{len(self.profiles)} 组 · "
            f"已启 {enabled} (PWA {stats['pwa_count']} / 网页 {stats['web_count']} / AI {stats['ai_count']})"
        )
        self.combo_bar.set_profiles(
            profiles=self.profiles,
            active_profile_id=self.active_profile_id,
            is_dirty=dirty,
            stats_text=stats_text,
        )

    # ------------------------------------------------------------------
    # 搜索引擎管理
    # ------------------------------------------------------------------
    def render_engine_list(self) -> None:
        self.is_loading_ui = True
        self.engine_rows = []
        clear_layout(self.scroll_layout)

        kw = self.edt_engine_filter.text().strip().lower()
        is_filtering = bool(kw)
        total_engines = len(self.engines)
        visible_count = 0

        for idx, eng in enumerate(self.engines):
            if is_filtering:
                name_val = str(eng.get("name", "")).lower()
                url_val = str(eng.get("url", "")).lower()
                if kw not in name_val and kw not in url_val:
                    continue

            can_up = (not is_filtering) and (idx > 0)
            can_down = (not is_filtering) and (idx < total_engines - 1)
            row = EngineRowWidget(
                index=idx,
                engine=eng,
                transparency=self.transparency,
                can_move_up=can_up,
                can_move_down=can_down,
                parent=self.scroll_widget,
            )
            row.toggled_changed.connect(self.on_engine_toggled)
            row.move_up_clicked.connect(lambda i: self.on_move_engine(i, -1))
            row.move_down_clicked.connect(lambda i: self.on_move_engine(i, 1))
            row.edit_clicked.connect(self.on_edit_engine)
            row.delete_clicked.connect(self.on_delete_engine)

            self.scroll_layout.addWidget(row)
            self.engine_rows.append(row)
            visible_count += 1

        if visible_count == 0:
            p = build_palette(self.transparency)
            from .qt_compat import ALIGN_CENTER, QLabel, make_ui_font

            empty_lbl = QLabel("未找到匹配的搜索项，可清空筛选词", self.scroll_widget)
            empty_lbl.setAlignment(ALIGN_CENTER)
            empty_lbl.setFont(make_ui_font(8.2, bold=False))
            empty_lbl.setStyleSheet(
                f"{FONT_STYLE_BASE} color: {p['text_muted']}; padding: 28px 8px; background: transparent;"
            )
            self.scroll_layout.addWidget(empty_lbl)

        self.scroll_layout.addStretch(1)
        self.is_loading_ui = False
        self.refresh_summary_badges()

    def sync_engine_check_states(self) -> None:
        self.is_loading_ui = True
        for row in self.engine_rows:
            if 0 <= row.index < len(self.engines):
                row.set_checked_silent(bool(self.engines[row.index].get("enabled", True)))
        self.is_loading_ui = False
        self.refresh_summary_badges()

    def on_engine_filter_changed(self, _text: str) -> None:
        self.render_engine_list()

    def on_engine_toggled(self, idx: int, is_checked: bool) -> None:
        if self.is_loading_ui or idx < 0 or idx >= len(self.engines):
            return
        self.engines[idx]["enabled"] = bool(is_checked)
        self.refresh_summary_badges()
        name = self.engines[idx].get("name", "")
        state_word = "启用" if is_checked else "跳过"
        self.save_all(sync_tasks=True, status_msg=f"已{state_word}【{name}】并同步任务清单")

    def on_move_engine(self, idx: int, delta: int) -> None:
        if self.edt_engine_filter.text().strip():
            return
        target = idx + delta
        if not (0 <= idx < len(self.engines) and 0 <= target < len(self.engines)):
            return
        self.engines[idx], self.engines[target] = self.engines[target], self.engines[idx]
        self.render_engine_list()
        self.save_all(sync_tasks=True, status_msg="已更新启动顺序并同步任务清单")

    def on_add_engine(self) -> None:
        dlg = EngineEditDialog(parent=self, engine=None, transparency=self.transparency)
        if not exec_obj(dlg):
            return
        data = dlg.get_data()
        new_eng = {
            "id": build_unique_engine_id(self.engines),
            "name": data["name"],
            "url": data["url"],
            "app": data["app"],
            "icon": data["icon"],
            "enabled": True,
            "is_gemini": False,
        }
        # 始终将新添加项目插入到 Gemini 之前，保持 Gemini 垫后启动
        gemini_idx = next((i for i, x in enumerate(self.engines) if x.get("is_gemini")), -1)
        if gemini_idx != -1:
            self.engines.insert(gemini_idx, new_eng)
        else:
            self.engines.append(new_eng)

        self.render_engine_list()
        self.save_all(sync_tasks=True, status_msg=f"已添加搜索【{new_eng['name']}】（如需保留请更新存档）")

    def on_edit_engine(self, idx: int) -> None:
        if idx < 0 or idx >= len(self.engines):
            return
        eng = self.engines[idx]
        if eng.get("is_gemini", False):
            return
        dlg = EngineEditDialog(parent=self, engine=eng, transparency=self.transparency)
        if not exec_obj(dlg):
            return
        data = dlg.get_data()
        eng["name"] = data["name"]
        eng["url"] = data["url"]
        eng["app"] = data["app"]
        eng["icon"] = data["icon"]
        self.render_engine_list()
        self.save_all(sync_tasks=True, status_msg=f"已修改搜索【{eng['name']}】并同步任务清单")

    def on_delete_engine(self, idx: int) -> None:
        if idx < 0 or idx >= len(self.engines):
            return
        eng = self.engines[idx]
        if eng.get("is_gemini", False):
            QMessageBox.information(self, "提示", "Gemini 条目受保护，无法删除。")
            return
        name = eng.get("name", "")
        ans = QMessageBox.question(
            self,
            "确认删除",
            f"确定删除常用搜索【{name}】吗？\n删除后将同步从所有组合存档中移除该引用。",
            MSG_YES | MSG_NO,
        )
        if ans != MSG_YES:
            return
        removed = self.engines.pop(idx)
        prune_engine_id_from_profiles(self.profiles, str(removed.get("id", "")))
        self.render_engine_list()
        self.save_all(sync_tasks=True, status_msg=f"已删除搜索【{name}】并清理组合引用")

    def select_all_engines(self) -> None:
        for eng in self.engines:
            eng["enabled"] = True
        self.sync_engine_check_states()
        self.save_all(sync_tasks=True, status_msg=f"已全选 {len(self.engines)} 项搜索")

    def deselect_all_engines(self) -> None:
        for eng in self.engines:
            eng["enabled"] = False
        self.sync_engine_check_states()
        self.save_all(sync_tasks=True, status_msg="已取消全部勾选")

    def reset_default_engines(self) -> None:
        default_count = len(DEFAULT_ENGINES)
        ans = QMessageBox.question(
            self,
            "确认重置",
            f"确定恢复为默认的 {default_count} 个常用搜索配置吗？",
            MSG_YES | MSG_NO,
        )
        if ans != MSG_YES:
            return
        self.engines = copy.deepcopy(DEFAULT_ENGINES)
        self.edt_engine_filter.clear()
        self.render_engine_list()
        self.save_all(sync_tasks=True, status_msg=f"已恢复默认的 {default_count} 个常用搜索")

    # ------------------------------------------------------------------
    # 常用 PWA 窗口组合存档管理
    # ------------------------------------------------------------------
    def _find_profile(self, profile_id: str) -> dict | None:
        target = str(profile_id or "").strip() or self.active_profile_id
        for prof in self.profiles:
            if str(prof.get("id", "")) == target:
                return prof
        return None

    def on_select_profile(self, profile_id: str) -> None:
        target = self._find_profile(profile_id)
        if not target:
            return
        self.active_profile_id = str(target["id"])
        apply_profile_to_engines(self.engines, target)
        self.sync_engine_check_states()
        stats = compute_combo_stats(self.engines)
        msg = (
            f"已切换组合【{target['name']}】· "
            f"启用 {stats['enabled']} 项 (PWA {stats['pwa_count']} / 网页 {stats['web_count']} / AI {stats['ai_count']})"
        )
        self.save_all(sync_tasks=True, status_msg=msg)

    def on_new_profile(self) -> None:
        stats = compute_combo_stats(self.engines)
        stats_text = (
            f"将保存当前勾选：{stats['enabled']} 项 "
            f"(PWA {stats['pwa_count']} / 网页 {stats['web_count']} / AI {stats['ai_count']})"
        )
        dlg = ProfileEditDialog(
            parent=self,
            profile=None,
            stats_text=stats_text,
            transparency=self.transparency,
        )
        if not exec_obj(dlg):
            return
        data = dlg.get_data()
        new_prof = create_profile(
            existing_profiles=self.profiles,
            name=data["name"],
            engines=self.engines,
            desc=data["desc"],
        )
        self.profiles.append(new_prof)
        self.active_profile_id = new_prof["id"]
        self.refresh_summary_badges()
        self.save_all(sync_tasks=True, status_msg=f"已创建组合存档【{new_prof['name']}】")

    def on_overwrite_profile(self, profile_id: str = "") -> None:
        target = self._find_profile(profile_id)
        if not target:
            return
        save_engines_to_profile(target, self.engines)
        self.active_profile_id = str(target["id"])
        self.refresh_summary_badges()
        self.save_all(
            sync_tasks=True,
            status_msg=f"已用当前勾选覆盖更新【{target['name']}】({len(target['enabled_ids'])} 项)",
        )

    def on_edit_profile(self, profile_id: str = "") -> None:
        target = self._find_profile(profile_id)
        if not target:
            return
        saved_stats = compute_combo_stats(self.engines, enabled_ids=target.get("enabled_ids", []))
        stats_text = (
            f"该存档原含 {saved_stats['enabled']} 项 "
            f"(PWA {saved_stats['pwa_count']} / 网页 {saved_stats['web_count']} / AI {saved_stats['ai_count']})"
        )
        dlg = ProfileEditDialog(
            parent=self,
            profile=target,
            stats_text=stats_text,
            transparency=self.transparency,
        )
        if not exec_obj(dlg):
            return
        data = dlg.get_data()
        target["name"] = data["name"]
        target["desc"] = data["desc"]
        if data["update_items"]:
            save_engines_to_profile(target, self.engines)
            self.active_profile_id = str(target["id"])
        self.refresh_summary_badges()
        self.save_all(sync_tasks=True, status_msg=f"已更新组合存档【{target['name']}】")

    def on_delete_profile(self, profile_id: str = "") -> None:
        if len(self.profiles) <= 1:
            QMessageBox.warning(self, "提示", "至少保留一个组合存档。")
            return
        target = self._find_profile(profile_id)
        if not target:
            return
        name = target.get("name", "")
        ans = QMessageBox.question(
            self,
            "确认删除",
            f"确定删除组合存档【{name}】吗？\n删除不会改变当前已勾选的搜索列表。",
            MSG_YES | MSG_NO,
        )
        if ans != MSG_YES:
            return
        idx = self.profiles.index(target)
        deleted_active = str(target.get("id", "")) == self.active_profile_id
        self.profiles.pop(idx)
        if deleted_active:
            next_idx = max(0, min(idx, len(self.profiles) - 1))
            self.active_profile_id = str(self.profiles[next_idx]["id"])
        self.refresh_summary_badges()
        self.save_all(sync_tasks=False, status_msg=f"已删除组合【{name}】，当前勾选保持不变")

    def on_profile_context_action(self, action: str, profile_id: str) -> None:
        if action == "overwrite":
            self.on_overwrite_profile(profile_id)
        elif action == "edit":
            self.on_edit_profile(profile_id)
        elif action == "delete":
            self.on_delete_profile(profile_id)

    # ------------------------------------------------------------------
    # 前后缀模版管理
    # ------------------------------------------------------------------
    def refresh_preset_list(self, select_idx: int | None = None) -> None:
        self.is_loading_ui = True
        self.preset_list.blockSignals(True)
        self.preset_list.clear()
        for preset in self.presets:
            self.preset_list.addItem(str(preset.get("name", "未命名模版")))

        target = select_idx if select_idx is not None else self.active_index
        if 0 <= target < self.preset_list.count():
            self.preset_list.setCurrentRow(target)
            self.active_index = target
        self.preset_list.blockSignals(False)
        self.is_loading_ui = False
        self.lbl_preset_count.setText(f"{len(self.presets)}")

    def on_preset_selected(self, index: int) -> None:
        if self.is_loading_ui or index < 0 or index >= len(self.presets):
            return
        self.is_loading_ui = True
        self.active_index = index
        item = self.presets[index]
        self.edt_preset_name.setText(str(item.get("name", "")))
        if item.get("mode", "suffix") == "prefix":
            self.radio_prefix.setChecked(True)
        else:
            self.radio_suffix.setChecked(True)
        self.txt_editor.setPlainText(str(item.get("content", "")))
        self.is_loading_ui = False
        self.update_preview()
        self.schedule_config_save(sync_tasks=False)

    def on_preset_name_changed(self, text: str) -> None:
        if self.is_loading_ui:
            return
        idx = self.preset_list.currentRow()
        if 0 <= idx < len(self.presets):
            self.presets[idx]["name"] = text
            list_item = self.preset_list.item(idx)
            if list_item is not None:
                list_item.setText(text)
            self.schedule_config_save(sync_tasks=False)

    def on_preset_mode_changed(self) -> None:
        if self.is_loading_ui:
            return
        idx = self.preset_list.currentRow()
        if 0 <= idx < len(self.presets):
            self.presets[idx]["mode"] = "prefix" if self.radio_prefix.isChecked() else "suffix"
            self.update_preview()
            self.schedule_config_save(sync_tasks=False)

    def on_preset_content_changed(self) -> None:
        if self.is_loading_ui:
            return
        idx = self.preset_list.currentRow()
        if 0 <= idx < len(self.presets):
            self.presets[idx]["content"] = self.txt_editor.toPlainText()
            self.update_preview()
            self.schedule_config_save(sync_tasks=False)

    def update_preview(self) -> None:
        raw = self.txt_editor.toPlainText().strip()
        placeholder = "... (划选的关键词) ..."
        sample = "FastAPI"

        if self.radio_suffix.isChecked():
            preview_md = f"**{placeholder}** {raw}" if raw else f"**{placeholder}**"
            sample_out = f"{sample} {raw}" if raw else sample
        else:
            preview_md = f"{raw} **{placeholder}**" if raw else f"**{placeholder}**"
            sample_out = f"{raw} {sample}" if raw else sample

        combined_md = f"{preview_md}\n\n---\n\n示例：{sample_out}"
        if hasattr(self.preview_browser, "setMarkdown"):
            self.preview_browser.setMarkdown(combined_md)
        else:
            esc_tpl = html.escape(preview_md.replace("**", ""))
            esc_sample = html.escape(sample_out)
            self.preview_browser.setHtml(
                f"<p><b>{esc_tpl}</b></p><hr/><p>示例：{esc_sample}</p>"
            )

    def on_new_preset(self) -> None:
        new_item = {
            "name": f"新前后缀规则 {len(self.presets) + 1}",
            "mode": "suffix",
            "content": "",
        }
        self.presets.append(new_item)
        new_idx = len(self.presets) - 1
        self.refresh_preset_list(select_idx=new_idx)
        self.on_preset_selected(new_idx)
        self.edt_preset_name.setFocus()
        self.edt_preset_name.selectAll()
        self.save_all(sync_tasks=False, status_msg=f"已新建模版【{new_item['name']}】")

    def on_delete_preset(self) -> None:
        if len(self.presets) <= 1:
            QMessageBox.warning(self, "提示", "至少保留一个模版。")
            return
        idx = self.preset_list.currentRow()
        if idx < 0 or idx >= len(self.presets):
            return
        name = self.presets[idx].get("name", "")
        ans = QMessageBox.question(
            self,
            "确认删除",
            f"确定删除【{name}】吗？",
            MSG_YES | MSG_NO,
        )
        if ans != MSG_YES:
            return
        self.presets.pop(idx)
        next_idx = max(0, min(idx, len(self.presets) - 1))
        self.active_index = next_idx
        self.refresh_preset_list(select_idx=next_idx)
        self.on_preset_selected(next_idx)
        self.save_all(sync_tasks=False, status_msg=f"已删除模版【{name}】")

    def on_activate_and_close(self) -> None:
        idx = self.preset_list.currentRow()
        if 0 <= idx < len(self.presets):
            self.active_index = idx

        self._save_config_timer.stop()
        self._save_ui_timer.stop()
        self._pending_sync_tasks = False
        self.save_all(sync_tasks=True)

        current = self.presets[self.active_index]
        ok, err = self.store.activate_prompt(current)
        if not ok:
            QMessageBox.critical(self, "错误", f"保存 active_prompt.txt 失败:\n{err}")
            return
        self.close()

    # ------------------------------------------------------------------
    # 外观设置与窗口状态
    # ------------------------------------------------------------------
    def on_transparency_changed(self, value: int) -> None:
        self.transparency = clamp_transparency(value)
        self.apply_theme(self.transparency, save=False)
        self.schedule_ui_save()

    def on_always_on_top_toggled(self, enabled: bool) -> None:
        self.always_on_top = bool(enabled)
        self.apply_window_topmost_flag(self.always_on_top)
        state_word = "开启" if self.always_on_top else "关闭"
        self.save_all(sync_tasks=False, status_msg=f"已{state_word}窗口置顶")

    def on_reset_window_size(self) -> None:
        if self.isMaximized():
            self.showNormal()
        self.ui_cfg["width"] = DEFAULT_PANEL_WIDTH
        self.ui_cfg["height"] = DEFAULT_PANEL_HEIGHT
        self.resize(DEFAULT_PANEL_WIDTH, DEFAULT_PANEL_HEIGHT)
        self.center_on_screen()
        self.save_all(sync_tasks=False, status_msg="已恢复默认窗口大小")

    def center_on_screen(self) -> None:
        screen = self.screen() if hasattr(self, "screen") else None
        if screen is None:
            screen = QApplication.primaryScreen()
        if screen is None:
            return
        avail = screen.availableGeometry()
        w = min(self.width(), max(self.minimumWidth(), avail.width() - 24))
        h = min(self.height(), max(self.minimumHeight(), avail.height() - 24))
        if w != self.width() or h != self.height():
            self.resize(w, h)
        pos_x = avail.left() + (avail.width() - w) // 2
        pos_y = avail.top() + (avail.height() - h) // 2
        self.move(pos_x, pos_y)