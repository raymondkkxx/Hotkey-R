# -*- coding: utf-8 -*-
"""
多级可折叠三态勾选树组件:
- 自绘展开/折叠三角指示器 (明暗双主题清晰可见)
- 矢量文件夹/文件状态图标
- 单击 Include 列即时切换，双击文件切换 / 文件夹展开，Space 批量切换，Delete 移除
- 关键词过滤时不破坏原有展开/折叠状态
- 空状态直接在 viewport 内绘制拖拽引导文案
"""

from pathlib import Path
from typing import Iterable, Optional

from modules.packager import CodePackagerEngine, TrieNode
from modules.qt_compat import (
    ALIGN_CENTER,
    ALIGN_LEFT,
    ALIGN_RIGHT,
    ALIGN_VCENTER,
    CONTEXT_CUSTOM,
    KEY_DELETE,
    KEY_SPACE,
    MOUSE_LEFT,
    NO_DRAG_DROP,
    PEN_NONE,
    RENDER_AA,
    RESIZE_FIXED,
    RESIZE_STRETCH,
    ROLE_USER,
    SCROLL_PER_PIXEL,
    SCROLLBAR_OFF,
    SELECTION_EXTENDED,
    QBrush,
    QColor,
    QMenu,
    QPainter,
    QSize,
    QTreeWidget,
    QTreeWidgetItem,
    QtCore,
    QtGui,
    Signal,
    exec_menu,
    make_ui_font,
)
from modules.theme import ThemeTokens, make_tree_icon, menu_qss, tree_qss


class FileTreeWidget(QTreeWidget):
    # Signal 必须在类体定义阶段声明，供 Qt5/Qt6 元对象系统注册
    state_changed = Signal(str)
    reveal_requested = Signal(object)
    import_folder_requested = Signal()
    import_files_requested = Signal()

    def __init__(self, engine: CodePackagerEngine, parent=None):
        super().__init__(parent)
        self.engine = engine
        self._tokens: Optional[ThemeTokens] = None
        self._filter_text: str = ""
        self._expanded_states: dict[str, bool] = {}
        self._is_rebuilding: bool = False
        self._icon_cache: dict[tuple[str, bool, bool], QtGui.QIcon] = {}

        # 禁用内部节点拖拽，并放在其后开启外部拖放接收 (由主窗口 eventFilter 统一处理)
        self.setDragEnabled(False)
        self.setDragDropMode(NO_DRAG_DROP)
        self.setAcceptDrops(True)
        self.viewport().setAcceptDrops(True)

        self.setColumnCount(5)
        self.setHeaderLabels(["Folder & File Structure (A-Z)", "Include", "Lines", "Size", "Type"])
        self.setSelectionMode(SELECTION_EXTENDED)
        self.setVerticalScrollMode(SCROLL_PER_PIXEL)
        self.setHorizontalScrollBarPolicy(SCROLLBAR_OFF)
        self.setContextMenuPolicy(CONTEXT_CUSTOM)
        self.setUniformRowHeights(True)
        self.setAnimated(False)
        self.setIndentation(18)
        self.setIconSize(QSize(16, 16))
        self.setRootIsDecorated(True)
        self.setAllColumnsShowFocus(False)

        header = self.header()
        header.setStretchLastSection(False)
        header.setSectionResizeMode(0, RESIZE_STRETCH)
        for col, width in ((1, 98), (2, 78), (3, 84), (4, 72)):
            header.setSectionResizeMode(col, RESIZE_FIXED)
            self.setColumnWidth(col, width)
        header.setDefaultAlignment(ALIGN_CENTER)

        h_item = self.headerItem()
        if h_item is not None:
            h_item.setTextAlignment(0, ALIGN_LEFT | ALIGN_VCENTER)
            h_item.setTextAlignment(1, ALIGN_CENTER)
            h_item.setTextAlignment(2, ALIGN_RIGHT | ALIGN_VCENTER)
            h_item.setTextAlignment(3, ALIGN_RIGHT | ALIGN_VCENTER)
            h_item.setTextAlignment(4, ALIGN_CENTER)

        self.itemExpanded.connect(self._on_item_expanded)
        self.itemCollapsed.connect(self._on_item_collapsed)
        self.customContextMenuRequested.connect(self._on_context_menu)

    # -------------------- 主题与图标 --------------------
    def _get_icon(self, kind: str, is_dark: bool, active: bool = True) -> QtGui.QIcon:
        key = (kind, is_dark, active)
        if key not in self._icon_cache:
            self._icon_cache[key] = make_tree_icon(kind, is_dark=is_dark, active=active)
        return self._icon_cache[key]

    def apply_theme(self, tokens: ThemeTokens) -> None:
        self._tokens = tokens
        self.setStyleSheet(tree_qss(tokens))
        self.rebuild()

    # -------------------- 过滤与重建 --------------------
    def set_filter(self, keyword: str) -> None:
        new_kw = keyword.strip().lower()
        if new_kw == self._filter_text:
            return
        self._filter_text = new_kw
        self.rebuild()

    def _on_item_expanded(self, item: QTreeWidgetItem) -> None:
        if self._is_rebuilding or self._filter_text:
            return
        meta = item.data(0, ROLE_USER)
        if isinstance(meta, dict) and meta.get("type") == "dir":
            self._expanded_states[meta["key"]] = True

    def _on_item_collapsed(self, item: QTreeWidgetItem) -> None:
        if self._is_rebuilding or self._filter_text:
            return
        meta = item.data(0, ROLE_USER)
        if isinstance(meta, dict) and meta.get("type") == "dir":
            self._expanded_states[meta["key"]] = False

    def _node_has_match(self, node: TrieNode, kw: str) -> bool:
        if not kw:
            return True
        if kw in node.name.lower():
            return True
        for entry in node.files:
            if kw in entry.name.lower() or kw in entry.rel_path.lower():
                return True
        return any(self._node_has_match(sub, kw) for sub in node.dirs.values())

    def rebuild(self) -> None:
        """依据 engine.build_trie() 重建多级目录树并保持滚动与展开状态"""
        if self._tokens is None:
            return

        vscroll = self.verticalScrollBar().value()
        prev_keys = {
            item.data(0, ROLE_USER).get("key")
            for item in self.selectedItems()
            if isinstance(item.data(0, ROLE_USER), dict)
        }

        self._is_rebuilding = True
        self.setUpdatesEnabled(False)
        try:
            self.clear()
            trie_root = self.engine.build_trie()
            is_dark = self._tokens.is_dark
            kw = self._filter_text

            dir_font = make_ui_font(8.5, bold=True)
            file_font = make_ui_font(8.5, bold=False)
            status_font = make_ui_font(8.0, bold=True)

            col_primary = QColor(self._tokens.text_primary)
            col_secondary = QColor(self._tokens.text_secondary)
            col_muted = QColor(self._tokens.text_muted)
            col_rose = QColor(self._tokens.rose)
            col_orange = QColor(self._tokens.orange)

            def _insert_children(parent_widget, node: TrieNode, parent_matched: bool = False) -> None:
                # 1. 目录优先 A-Z 排序
                for d_name in sorted(node.dirs.keys(), key=str.lower):
                    dir_node = node.dirs[d_name]
                    dir_self_match = bool(kw) and (kw in d_name.lower())
                    if kw and not parent_matched and not self._node_has_match(dir_node, kw):
                        continue

                    desc = dir_node.descendants
                    inc_files = [p for p in desc if p in self.engine.entries and self.engine.entries[p].included]
                    total_cnt = len(desc)
                    inc_cnt = len(inc_files)

                    if total_cnt > 0 and inc_cnt == total_cnt:
                        status_txt = "[✔] All"
                        icon_kind = "folder_all"
                        status_col = col_orange
                        name_col = col_primary
                    elif inc_cnt == 0:
                        status_txt = "[ ] None"
                        icon_kind = "folder_none"
                        status_col = col_muted
                        name_col = col_secondary
                    else:
                        status_txt = f"[-] {inc_cnt}/{total_cnt}"
                        icon_kind = "folder_partial"
                        status_col = col_rose
                        name_col = col_primary

                    sum_lines = sum(self.engine.entries[p].lines for p in inc_files)
                    item = QTreeWidgetItem([
                        d_name,
                        status_txt,
                        f"{sum_lines:,}" if sum_lines > 0 else "-",
                        "-",
                        "Folder",
                    ])
                    item.setIcon(0, self._get_icon(icon_kind, is_dark))
                    item.setFont(0, dir_font)
                    item.setFont(1, status_font)
                    item.setFont(2, file_font)
                    item.setFont(3, file_font)
                    item.setFont(4, file_font)

                    item.setForeground(0, QBrush(name_col))
                    item.setForeground(1, QBrush(status_col))
                    item.setForeground(2, QBrush(col_secondary))
                    item.setForeground(3, QBrush(col_muted))
                    item.setForeground(4, QBrush(col_muted))

                    item.setTextAlignment(1, ALIGN_CENTER)
                    item.setTextAlignment(2, ALIGN_RIGHT | ALIGN_VCENTER)
                    item.setTextAlignment(3, ALIGN_RIGHT | ALIGN_VCENTER)
                    item.setTextAlignment(4, ALIGN_CENTER)

                    meta = {
                        "type": "dir",
                        "key": dir_node.node_key,
                        "name": d_name,
                        "descendants": list(desc),
                    }
                    item.setData(0, ROLE_USER, meta)
                    item.setToolTip(0, f"文件夹: {d_name} ({inc_cnt}/{total_cnt} 已选中)")

                    if isinstance(parent_widget, QTreeWidget):
                        parent_widget.addTopLevelItem(item)
                    else:
                        parent_widget.addChild(item)

                    should_expand = True if kw else self._expanded_states.get(dir_node.node_key, True)
                    item.setExpanded(should_expand)

                    if dir_node.node_key in prev_keys:
                        item.setSelected(True)

                    _insert_children(item, dir_node, parent_matched=(parent_matched or dir_self_match))

                # 2. 文件 A-Z 排序
                for entry in sorted(node.files, key=lambda e: e.name.lower()):
                    if kw and not parent_matched:
                        if kw not in entry.name.lower() and kw not in entry.rel_path.lower():
                            continue

                    inc = entry.included
                    status_txt = "[✔] Yes" if inc else "[ ] No"
                    item = QTreeWidgetItem([
                        entry.name,
                        status_txt,
                        f"{entry.lines:,}",
                        entry.size_label,
                        entry.ext,
                    ])
                    item.setIcon(0, self._get_icon("file", is_dark, active=inc))
                    item.setFont(0, file_font)
                    item.setFont(1, status_font)
                    item.setFont(2, file_font)
                    item.setFont(3, file_font)
                    item.setFont(4, file_font)

                    name_col = col_primary if inc else col_muted
                    status_col = col_rose if inc else col_muted
                    aux_col = col_secondary if inc else col_muted

                    item.setForeground(0, QBrush(name_col))
                    item.setForeground(1, QBrush(status_col))
                    item.setForeground(2, QBrush(aux_col))
                    item.setForeground(3, QBrush(aux_col))
                    item.setForeground(4, QBrush(aux_col))

                    item.setTextAlignment(1, ALIGN_CENTER)
                    item.setTextAlignment(2, ALIGN_RIGHT | ALIGN_VCENTER)
                    item.setTextAlignment(3, ALIGN_RIGHT | ALIGN_VCENTER)
                    item.setTextAlignment(4, ALIGN_CENTER)

                    f_key = f"file:{entry.path}"
                    item.setData(0, ROLE_USER, {
                        "type": "file",
                        "key": f_key,
                        "path": entry.path,
                        "descendants": [entry.path],
                    })
                    item.setToolTip(0, entry.rel_path)

                    if isinstance(parent_widget, QTreeWidget):
                        parent_widget.addTopLevelItem(item)
                    else:
                        parent_widget.addChild(item)

                    if f_key in prev_keys:
                        item.setSelected(True)

            _insert_children(self, trie_root)
            self.verticalScrollBar().setValue(vscroll)
        finally:
            self.setUpdatesEnabled(True)
            self._is_rebuilding = False
            self.viewport().update()

    # -------------------- 展开/折叠全部 --------------------
    def expand_all_nodes(self) -> None:
        self._expanded_states = {k: True for k in self._expanded_states}
        self._is_rebuilding = True
        try:
            self.expandAll()
            self._record_all_expanded(True)
        finally:
            self._is_rebuilding = False

    def collapse_all_nodes(self) -> None:
        self._is_rebuilding = True
        try:
            self.collapseAll()
            self._record_all_expanded(False)
        finally:
            self._is_rebuilding = False

    def _record_all_expanded(self, state: bool) -> None:
        def _walk(item: QTreeWidgetItem) -> None:
            meta = item.data(0, ROLE_USER)
            if isinstance(meta, dict) and meta.get("type") == "dir":
                self._expanded_states[meta["key"]] = state
            for i in range(item.childCount()):
                _walk(item.child(i))

        for idx in range(self.topLevelItemCount()):
            _walk(self.topLevelItem(idx))

    # -------------------- 自绘分支三角 & 空态提示 --------------------
    def drawBranches(self, painter: QPainter, rect: QtCore.QRect, index: QtCore.QModelIndex) -> None:
        if not self.model().hasChildren(index):
            return

        painter.save()
        painter.setRenderHint(RENDER_AA)
        painter.setPen(PEN_NONE)

        if self._tokens is not None:
            col = QColor(self._tokens.chevron_active if self.isExpanded(index) else self._tokens.chevron_color)
        else:
            col = QColor("#A1A1AA")
        painter.setBrush(QBrush(col))

        cx = float(rect.right()) - 8.0
        cy = float(rect.center().y()) + 0.5

        if self.isExpanded(index):
            tri = QtGui.QPolygonF([
                QtCore.QPointF(cx - 4.2, cy - 2.3),
                QtCore.QPointF(cx + 4.2, cy - 2.3),
                QtCore.QPointF(cx, cy + 3.1),
            ])
        else:
            tri = QtGui.QPolygonF([
                QtCore.QPointF(cx - 2.5, cy - 4.2),
                QtCore.QPointF(cx + 3.0, cy),
                QtCore.QPointF(cx - 2.5, cy + 4.2),
            ])
        painter.drawPolygon(tri)
        painter.restore()

    def paintEvent(self, event) -> None:
        super().paintEvent(event)
        if self.topLevelItemCount() > 0 or self._tokens is None:
            return

        p = QPainter(self.viewport())
        p.setRenderHint(RENDER_AA)
        rect = self.viewport().rect()

        if not self.engine.entries:
            title = "拖入文件夹或代码文件开始打包"
            sub = "支持多选混合拖放，或点击下方按钮导入"
        else:
            title = "未找到匹配的候选文件"
            sub = f"当前筛选关键词: {self._filter_text}"

        p.setPen(QColor(self._tokens.text_secondary))
        p.setFont(make_ui_font(10.5, bold=True))
        p.drawText(rect.adjusted(20, -18, -20, -18), ALIGN_CENTER, title)

        p.setPen(QColor(self._tokens.text_muted))
        p.setFont(make_ui_font(8.5, bold=False))
        p.drawText(rect.adjusted(20, 26, -20, 26), ALIGN_CENTER, sub)
        p.end()

    # -------------------- 鼠标与键盘交互 --------------------
    def _collect_paths(self, items: Iterable[QTreeWidgetItem]) -> list[Path]:
        seen: set[Path] = set()
        result: list[Path] = []
        for item in items:
            meta = item.data(0, ROLE_USER)
            if not isinstance(meta, dict):
                continue
            for p in meta.get("descendants", []):
                if p not in seen:
                    seen.add(p)
                    result.append(p)
        return result

    def mousePressEvent(self, event) -> None:
        if event.button() == MOUSE_LEFT:
            idx = self.indexAt(event.pos())
            if idx.isValid() and idx.column() == 1:
                item = self.itemFromIndex(idx)
                if item is not None:
                    self._toggle_item_and_notify(item)
                    return
        super().mousePressEvent(event)

    def mouseDoubleClickEvent(self, event) -> None:
        if event.button() == MOUSE_LEFT:
            idx = self.indexAt(event.pos())
            if idx.isValid():
                if idx.column() == 1:
                    return
                item = self.itemFromIndex(idx)
                if item is not None:
                    meta = item.data(0, ROLE_USER)
                    if isinstance(meta, dict) and meta.get("type") == "file":
                        self._toggle_item_and_notify(item)
                        return
        super().mouseDoubleClickEvent(event)

    def keyPressEvent(self, event) -> None:
        key = event.key()
        if key == KEY_SPACE:
            self.toggle_selected_items()
            return
        if key == KEY_DELETE:
            self.remove_selected_items()
            return
        super().keyPressEvent(event)

    def _toggle_item_and_notify(self, item: QTreeWidgetItem) -> None:
        paths = self._collect_paths([item])
        if paths:
            self.engine.toggle_paths(paths)
            self.rebuild()
            self._emit_changed()

    def toggle_selected_items(self) -> None:
        paths = self._collect_paths(self.selectedItems())
        if paths:
            self.engine.toggle_paths(paths)
            self.rebuild()
            self._emit_changed()

    def remove_selected_items(self) -> None:
        paths = self._collect_paths(self.selectedItems())
        if paths:
            removed = self.engine.remove_paths(paths)
            if removed > 0:
                self.rebuild()
                self._emit_changed(f"已从列表移除 {removed} 个文件")

    # -------------------- 右键菜单 --------------------
    def _on_context_menu(self, pos) -> None:
        if self._tokens is None:
            return
        item = self.itemAt(pos)
        menu = QMenu(self)
        menu.setFont(make_ui_font(8.5, bold=False))
        menu.setStyleSheet(menu_qss(self._tokens))

        if item is not None:
            if not item.isSelected():
                self.clearSelection()
                item.setSelected(True)
            selected_paths = self._collect_paths(self.selectedItems())
            meta = item.data(0, ROLE_USER) or {}
            is_file = meta.get("type") == "file"

            act_toggle = menu.addAction("切换勾选状态 (Space)")
            act_inc = menu.addAction("全部勾选")
            act_exc = menu.addAction("全部取消勾选")
            menu.addSeparator()
            act_reveal = menu.addAction("在资源管理器中定位")
            act_remove = menu.addAction(f"从列表中移除 ({len(selected_paths)})")
            menu.addSeparator()
            act_expand = menu.addAction("展开全部")
            act_collapse = menu.addAction("折叠全部")

            chosen = exec_menu(menu, self.viewport().mapToGlobal(pos))
            if chosen == act_toggle:
                self.engine.toggle_paths(selected_paths)
                self.rebuild()
                self._emit_changed()
            elif chosen == act_inc:
                self.engine.toggle_paths(selected_paths, target_state=True)
                self.rebuild()
                self._emit_changed()
            elif chosen == act_exc:
                self.engine.toggle_paths(selected_paths, target_state=False)
                self.rebuild()
                self._emit_changed()
            elif chosen == act_reveal and selected_paths:
                target = meta["path"] if is_file and "path" in meta else selected_paths[0].parent
                self.reveal_requested.emit(target)
            elif chosen == act_remove:
                removed = self.engine.remove_paths(selected_paths)
                self.rebuild()
                self._emit_changed(f"已从列表移除 {removed} 个文件")
            elif chosen == act_expand:
                self.expand_all_nodes()
            elif chosen == act_collapse:
                self.collapse_all_nodes()
        else:
            act_add_dir = menu.addAction("导入文件夹...")
            act_add_files = menu.addAction("添加文件...")
            menu.addSeparator()
            act_expand = menu.addAction("展开全部")
            act_collapse = menu.addAction("折叠全部")

            chosen = exec_menu(menu, self.viewport().mapToGlobal(pos))
            if chosen == act_add_dir:
                self.import_folder_requested.emit()
            elif chosen == act_add_files:
                self.import_files_requested.emit()
            elif chosen == act_expand:
                self.expand_all_nodes()
            elif chosen == act_collapse:
                self.collapse_all_nodes()

    # -------------------- 信号发射 --------------------
    def _emit_changed(self, note: str = "") -> None:
        self.state_changed.emit(note)