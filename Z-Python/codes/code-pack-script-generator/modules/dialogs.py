# -*- coding: utf-8 -*-
"""统一文件/文件夹同时勾选对话框（兼仅目录忽略选择器）与批量粘贴路径对话框。"""

import os
from pathlib import Path

from .config import (
    DEFAULT_TRANSPARENCY,
    FONT_STYLE_BASE,
    PALETTE_BLACK,
    PALETTE_BLACK_SUB,
    PALETTE_ORANGE,
    PALETTE_ORANGE_LIGHT,
    PALETTE_ROSE,
    PALETTE_ROSE_DEEP,
    PALETTE_ROSE_LIGHT,
    clamp_transparency,
    make_ui_font,
)
from .qt_compat import (
    ALIGN_RIGHT,
    CHECK_CHECKED,
    CHECK_PARTIAL,
    CHECK_UNCHECKED,
    CURSOR_POINTER,
    FLAG_DIALOG,
    HEADER_RESIZE_CONTENTS,
    HEADER_STRETCH,
    ITEM_FLAG_CHECKABLE,
    ITEM_FLAG_ENABLED,
    ITEM_FLAG_SELECTABLE,
    QColor,
    QDialog,
    QFileIconProvider,
    QFileInfo,
    QGraphicsDropShadowEffect,
    QHBoxLayout,
    QLabel,
    QLineEdit,
    QPlainTextEdit,
    QPushButton,
    QSize,
    QTreeWidget,
    QTreeWidgetItem,
    QVBoxLayout,
    QWidget,
    ROLE_USER,
    WA_TRANSLUCENT,
)
from .win_utils import get_system_drives, get_windows_desktop


class UnifiedFileFolderPickerDialog(QDialog):
    """
    单一入口资源树选择器：
    - 默认模式：文件夹与文件同屏展示，可一次性混合勾选
    - dirs_only 模式：仅显示文件夹，用于快速勾选需要忽略的目录（可预设 initial_dirs）
    """

    def __init__(
        self,
        parent=None,
        transparency: int = DEFAULT_TRANSPARENCY,
        dirs_only: bool = False,
        initial_dirs: list[Path] | None = None,
    ):
        super().__init__(parent)
        self.setWindowFlags(FLAG_DIALOG)
        self.setAttribute(WA_TRANSLUCENT)
        self.resize(700, 560)
        self.dirs_only = dirs_only
        self.initial_dirs = [
            Path(d) for d in (initial_dirs or []) if Path(d).exists() and Path(d).is_dir()
        ]
        self.selected_paths: list[str] = []
        self._updating_checks = False
        self.icon_provider = QFileIconProvider()

        self.is_dark = (clamp_transparency(transparency) > 0)
        outer = QVBoxLayout(self)
        outer.setContentsMargins(10, 10, 10, 10)

        card = QWidget(self)
        card.setObjectName("pickerCard")
        shadow = QGraphicsDropShadowEffect(self)
        shadow.setBlurRadius(26)
        shadow.setOffset(0, 6)
        shadow.setColor(QColor(0, 0, 0, 110))
        card.setGraphicsEffect(shadow)

        bg_card = "#181A1F" if self.is_dark else "#FFFFFF"
        bd_card = "1px solid rgba(255, 255, 255, 36)" if self.is_dark else "1px solid #E4E4E7"
        fg_main = "#F4F4F5" if self.is_dark else PALETTE_BLACK
        fg_sub = "#A1A1AA" if self.is_dark else PALETTE_BLACK_SUB
        bg_ctrl = "rgba(255, 255, 255, 16)" if self.is_dark else "#F4F4F5"
        bg_ctrl_hv = "rgba(255, 255, 255, 28)" if self.is_dark else "#E4E4E7"
        rose = PALETTE_ROSE_LIGHT if self.is_dark else PALETTE_ROSE
        orange = PALETTE_ORANGE_LIGHT if self.is_dark else PALETTE_ORANGE
        scroll_col = "rgba(255, 255, 255, 58)" if self.is_dark else "rgba(24, 24, 27, 70)"

        card.setStyleSheet(f"""
            QWidget#pickerCard {{
                {FONT_STYLE_BASE} background-color: {bg_card};
                border: {bd_card}; border-radius: 12px;
            }}
        """)

        vbox = QVBoxLayout(card)
        vbox.setContentsMargins(14, 12, 14, 12)
        vbox.setSpacing(8)

        nav_bar = QHBoxLayout()
        nav_bar.setSpacing(6)
        quick_btn_style = f"""
            QPushButton {{
                {FONT_STYLE_BASE} background-color: {bg_ctrl}; color: {fg_main};
                border: none; border-radius: 6px; padding: 4px 10px;
            }}
            QPushButton:hover {{ background-color: {bg_ctrl_hv}; color: {rose}; }}
        """

        if self.initial_dirs:
            btn_targets = QPushButton("待打包目录", card)
            btn_targets.setCursor(CURSOR_POINTER)
            btn_targets.setFont(make_ui_font(8, bold=True))
            btn_targets.setStyleSheet(quick_btn_style)
            btn_targets.clicked.connect(self.load_initial_dirs)
            nav_bar.addWidget(btn_targets)

        btn_root_all = QPushButton("全部位置", card)
        btn_root_all.setCursor(CURSOR_POINTER)
        btn_root_all.setFont(make_ui_font(8, bold=True))
        btn_root_all.setStyleSheet(quick_btn_style)
        btn_root_all.clicked.connect(self.load_all_system_roots)

        btn_desktop = QPushButton("桌面", card)
        btn_desktop.setCursor(CURSOR_POINTER)
        btn_desktop.setFont(make_ui_font(8, bold=True))
        btn_desktop.setStyleSheet(quick_btn_style)
        btn_desktop.clicked.connect(lambda: self.navigate_to_directory(get_windows_desktop()))

        btn_home = QPushButton("用户目录", card)
        btn_home.setCursor(CURSOR_POINTER)
        btn_home.setFont(make_ui_font(8, bold=True))
        btn_home.setStyleSheet(quick_btn_style)
        btn_home.clicked.connect(lambda: self.navigate_to_directory(Path.home()))

        close_x = QPushButton("×", card)
        close_x.setFixedSize(26, 24)
        close_x.setCursor(CURSOR_POINTER)
        close_x.setFont(make_ui_font(12, bold=True))
        close_x.setStyleSheet(f"""
            QPushButton {{
                {FONT_STYLE_BASE} background: transparent; color: {fg_sub};
                border: none; border-radius: 6px;
            }}
            QPushButton:hover {{ background-color: rgba(244, 63, 94, 42); color: {rose}; }}
        """)
        close_x.clicked.connect(self.reject)

        nav_bar.addWidget(btn_root_all)
        nav_bar.addWidget(btn_desktop)
        nav_bar.addWidget(btn_home)
        for drv in get_system_drives():
            b_drv = QPushButton(str(drv).rstrip("\\"), card)
            b_drv.setCursor(CURSOR_POINTER)
            b_drv.setFont(make_ui_font(8, bold=True))
            b_drv.setStyleSheet(quick_btn_style)
            b_drv.clicked.connect(lambda checked=False, p=drv: self.navigate_to_directory(p))
            nav_bar.addWidget(b_drv)
        nav_bar.addStretch(1)
        nav_bar.addWidget(close_x)
        vbox.addLayout(nav_bar)

        search_bar = QHBoxLayout()
        search_bar.setSpacing(6)
        input_css = f"""
            QLineEdit {{
                {FONT_STYLE_BASE} background-color: {bg_ctrl}; color: {fg_main};
                border: none; outline: none; border-radius: 6px; padding: 5px 9px;
            }}
            QLineEdit:focus {{ background-color: {bg_ctrl_hv}; }}
        """

        self.path_input = QLineEdit(card)
        self.path_input.setFont(make_ui_font(8.5, bold=False))
        self.path_input.setPlaceholderText("输入或粘贴任意文件夹路径后按 Enter 直达...")
        self.path_input.setStyleSheet(input_css)
        self.path_input.returnPressed.connect(self._on_path_entered)

        self.filter_input = QLineEdit(card)
        self.filter_input.setFixedWidth(190)
        self.filter_input.setFont(make_ui_font(8.5, bold=False))
        self.filter_input.setPlaceholderText("过滤名称...")
        self.filter_input.setClearButtonEnabled(True)
        self.filter_input.setStyleSheet(input_css)
        self.filter_input.textChanged.connect(self._apply_filter)

        search_bar.addWidget(self.path_input, 1)
        search_bar.addWidget(self.filter_input)
        vbox.addLayout(search_bar)

        self.tree = QTreeWidget(card)
        if self.dirs_only:
            self.tree.setHeaderLabels(["勾选要忽略的文件夹（连同其所有子目录一并忽略）", "类型"])
        else:
            self.tree.setHeaderLabels(["勾选文件夹或文件（文件夹自动包含所有子目录）", "类型 / 大小"])
        self.tree.header().setStretchLastSection(False)
        self.tree.header().setSectionResizeMode(0, HEADER_STRETCH)
        self.tree.header().setSectionResizeMode(1, HEADER_RESIZE_CONTENTS)
        self.tree.setFont(make_ui_font(8.8, bold=False))
        self.tree.setIconSize(QSize(18, 18))
        self.tree.setUniformRowHeights(True)
        self.tree.setAnimated(False)
        self.tree.setIndentation(20)
        self.tree.itemExpanded.connect(self._on_item_expanded)
        self.tree.itemChanged.connect(self._on_item_changed)

        sel_bg = "rgba(244, 63, 94, 38)" if self.is_dark else "rgba(225, 29, 72, 22)"
        sel_fg = "#FFE4E6" if self.is_dark else PALETTE_ROSE_DEEP
        hdr_bg = "rgba(255, 255, 255, 10)" if self.is_dark else "#EFEFF1"

        self.tree.setStyleSheet(f"""
            QTreeWidget {{
                {FONT_STYLE_BASE} background-color: {bg_ctrl}; color: {fg_main};
                border: none; outline: none; border-radius: 8px; padding: 4px;
            }}
            QTreeWidget::item {{ height: 26px; border-radius: 5px; padding: 1px 4px; }}
            QTreeWidget::item:hover {{ background-color: {bg_ctrl_hv}; }}
            QTreeWidget::item:selected {{ background-color: {sel_bg}; color: {sel_fg}; }}
            QHeaderView::section {{
                {FONT_STYLE_BASE} background-color: {hdr_bg}; color: {fg_sub};
                border: none; padding: 4px 8px; font-size: 8pt;
            }}
            QScrollBar:vertical {{ width: 6px; background: transparent; }}
            QScrollBar::handle:vertical {{ background: {scroll_col}; border-radius: 3px; min-height: 24px; }}
            QScrollBar::add-line:vertical, QScrollBar::sub-line:vertical {{ height: 0px; }}
        """)
        vbox.addWidget(self.tree, 1)

        bottom_bar = QHBoxLayout()
        bottom_bar.setSpacing(8)

        self.summary_lbl = QLabel("", card)
        self.summary_lbl.setFont(make_ui_font(8.3, bold=True))
        self.summary_lbl.setStyleSheet(f"{FONT_STYLE_BASE} color: {orange}; background: transparent;")

        btn_cancel = QPushButton("取消", card)
        btn_cancel.setCursor(CURSOR_POINTER)
        btn_cancel.setFont(make_ui_font(8.5, bold=True))
        btn_cancel.setStyleSheet(quick_btn_style)
        btn_cancel.clicked.connect(self.reject)

        confirm_text = "✔ 确认忽略已选文件夹" if self.dirs_only else "✔ 确认添加已勾选项"
        btn_confirm = QPushButton(confirm_text, card)
        btn_confirm.setCursor(CURSOR_POINTER)
        btn_confirm.setFont(make_ui_font(8.5, bold=True))
        btn_confirm.setStyleSheet(f"""
            QPushButton {{
                {FONT_STYLE_BASE} background-color: {PALETTE_ROSE}; color: #FFFFFF;
                border: none; border-radius: 6px; padding: 6px 16px;
            }}
            QPushButton:hover {{ background-color: {PALETTE_ROSE_DEEP}; }}
        """)
        btn_confirm.clicked.connect(self._on_confirm)

        bottom_bar.addWidget(self.summary_lbl, 1)
        bottom_bar.addWidget(btn_cancel)
        bottom_bar.addWidget(btn_confirm)
        vbox.addLayout(bottom_bar)
        outer.addWidget(card)

        self.load_default_roots()

    def _format_size(self, size_bytes: int) -> str:
        if size_bytes < 1024:
            return f"{size_bytes} B"
        if size_bytes < 1024 * 1024:
            return f"{size_bytes / 1024:.1f} KB"
        return f"{size_bytes / (1024 * 1024):.1f} MB"

    def _create_fs_item(self, path_obj: Path, display_name: str = None, checked: bool = False) -> QTreeWidgetItem:
        is_dir = path_obj.is_dir()
        label = display_name if display_name else (path_obj.name or str(path_obj))
        if is_dir and not label.endswith(("/", "\\")):
            label = f"{label}/"

        if is_dir:
            type_str = "文件夹"
        else:
            try:
                type_str = self._format_size(path_obj.stat().st_size)
            except Exception:
                type_str = "文件"

        item = QTreeWidgetItem([label, type_str])
        item.setFlags(ITEM_FLAG_ENABLED | ITEM_FLAG_SELECTABLE | ITEM_FLAG_CHECKABLE)
        item.setCheckState(0, CHECK_CHECKED if checked else CHECK_UNCHECKED)
        item.setTextAlignment(1, ALIGN_RIGHT)
        item.setToolTip(0, str(path_obj))
        item.setIcon(0, self.icon_provider.icon(QFileInfo(str(path_obj))))

        if is_dir:
            dir_fg = QColor(PALETTE_ORANGE_LIGHT if self.is_dark else PALETTE_ORANGE)
            item.setForeground(0, dir_fg)
            item.setForeground(1, dir_fg)
            item.setData(0, ROLE_USER, {"path": str(path_obj), "is_dir": True, "loaded": False})
            dummy = QTreeWidgetItem(["加载中...", ""])
            dummy.setData(0, ROLE_USER, None)
            item.addChild(dummy)
        else:
            item.setData(0, ROLE_USER, {"path": str(path_obj), "is_dir": False, "loaded": True})
        return item

    def load_default_roots(self):
        if self.dirs_only and self.initial_dirs:
            self.load_initial_dirs()
        else:
            self.load_all_system_roots()

    def load_initial_dirs(self):
        self._updating_checks = True
        self.tree.clear()
        self.path_input.clear()
        items = []
        for d in self.initial_dirs:
            it = self._create_fs_item(d, display_name=f"[待打包目录] {d.name or str(d)}")
            self.tree.addTopLevelItem(it)
            items.append(it)
        self._updating_checks = False
        for it in items[:3]:
            it.setExpanded(True)
        self._update_summary()

    def load_all_system_roots(self):
        self._updating_checks = True
        self.tree.clear()
        self.path_input.clear()

        desktop = get_windows_desktop()
        desktop_item = self._create_fs_item(desktop, display_name=f"桌面 ({desktop.name})")
        self.tree.addTopLevelItem(desktop_item)

        home = Path.home()
        if home.resolve() != desktop.resolve():
            home_item = self._create_fs_item(home, display_name=f"用户目录 ({home.name})")
            self.tree.addTopLevelItem(home_item)

        for drv in get_system_drives():
            drv_item = self._create_fs_item(drv, display_name=f"本地磁盘 ({str(drv).rstrip(chr(92))})")
            self.tree.addTopLevelItem(drv_item)

        self._updating_checks = False
        desktop_item.setExpanded(True)
        self._update_summary()

    def navigate_to_directory(self, target_dir: Path):
        if not target_dir.exists() or not target_dir.is_dir():
            return
        self._updating_checks = True
        self.tree.clear()
        self.path_input.setText(str(target_dir.resolve()))
        root_item = self._create_fs_item(target_dir, display_name=f"[当前目录] {target_dir.name or str(target_dir)}")
        self.tree.addTopLevelItem(root_item)
        self._updating_checks = False
        root_item.setExpanded(True)
        self._update_summary()

    def _on_path_entered(self):
        raw = self.path_input.text().strip().strip('"').strip("'")
        if not raw:
            return
        p = Path(raw)
        if p.is_file():
            p = p.parent
        if p.exists() and p.is_dir():
            self.navigate_to_directory(p)

    def _on_item_expanded(self, item: QTreeWidgetItem):
        meta = item.data(0, ROLE_USER)
        if not meta or not meta.get("is_dir") or meta.get("loaded"):
            return

        self._updating_checks = True
        try:
            item.takeChildren()
            dir_path = Path(meta["path"])
            inherit_checked = (item.checkState(0) == CHECK_CHECKED)
            dirs, files = [], []
            try:
                with os.scandir(dir_path) as it:
                    for entry in it:
                        if entry.name in ("$RECYCLE.BIN", "System Volume Information"):
                            continue
                        p = Path(entry.path)
                        try:
                            if entry.is_dir(follow_symlinks=False):
                                dirs.append(p)
                            elif not self.dirs_only and entry.is_file(follow_symlinks=False):
                                files.append(p)
                        except OSError:
                            continue
            except PermissionError:
                pass

            dirs.sort(key=lambda x: x.name.lower())
            files.sort(key=lambda x: x.name.lower())
            for d in dirs:
                item.addChild(self._create_fs_item(d, checked=inherit_checked))
            for f in files:
                item.addChild(self._create_fs_item(f, checked=inherit_checked))

            meta["loaded"] = True
            item.setData(0, ROLE_USER, meta)
        finally:
            self._updating_checks = False

        if self.filter_input.text().strip():
            self._apply_filter(self.filter_input.text())

    def _set_descendants_state(self, item: QTreeWidgetItem, state):
        for i in range(item.childCount()):
            child = item.child(i)
            if child.data(0, ROLE_USER) is None:
                continue
            child.setCheckState(0, state)
            self._set_descendants_state(child, state)

    def _update_ancestors_state(self, item: QTreeWidgetItem):
        parent = item.parent()
        while parent is not None:
            valid_children = [
                parent.child(i) for i in range(parent.childCount())
                if parent.child(i).data(0, ROLE_USER) is not None
            ]
            if valid_children:
                checked_cnt = sum(1 for c in valid_children if c.checkState(0) == CHECK_CHECKED)
                unchecked_cnt = sum(1 for c in valid_children if c.checkState(0) == CHECK_UNCHECKED)
                if checked_cnt == len(valid_children):
                    parent.setCheckState(0, CHECK_CHECKED)
                elif unchecked_cnt == len(valid_children):
                    parent.setCheckState(0, CHECK_UNCHECKED)
                else:
                    parent.setCheckState(0, CHECK_PARTIAL)
            parent = parent.parent()

    def _on_item_changed(self, item: QTreeWidgetItem, column: int):
        if self._updating_checks or column != 0:
            return
        meta = item.data(0, ROLE_USER)
        if not meta:
            return

        self._updating_checks = True
        try:
            state = item.checkState(0)
            if meta.get("is_dir") and state in (CHECK_CHECKED, CHECK_UNCHECKED):
                self._set_descendants_state(item, state)
            self._update_ancestors_state(item)
        finally:
            self._updating_checks = False
        self._update_summary()

    def _collect_checked_entries(self) -> list[tuple[bool, str]]:
        collected: list[tuple[bool, str]] = []

        def walk(node: QTreeWidgetItem):
            meta = node.data(0, ROLE_USER)
            if not meta:
                return
            state = node.checkState(0)
            if state == CHECK_CHECKED:
                collected.append((bool(meta["is_dir"]), meta["path"]))
            elif state == CHECK_PARTIAL:
                for idx in range(node.childCount()):
                    walk(node.child(idx))

        for top_idx in range(self.tree.topLevelItemCount()):
            walk(self.tree.topLevelItem(top_idx))
        return collected

    def _update_summary(self):
        entries = self._collect_checked_entries()
        dir_cnt = sum(1 for is_d, _ in entries if is_d)
        if self.dirs_only:
            self.summary_lbl.setText(f"已勾选 {dir_cnt} 个要忽略的文件夹")
        else:
            file_cnt = len(entries) - dir_cnt
            self.summary_lbl.setText(f"已勾选 {dir_cnt} 个文件夹、{file_cnt} 个文件")

    def _apply_filter(self, text: str):
        kw = text.strip().lower()

        def filter_node(node: QTreeWidgetItem) -> bool:
            meta = node.data(0, ROLE_USER)
            if not meta:
                return True
            matched_self = (not kw) or (kw in node.text(0).lower())
            matched_child = False
            for i in range(node.childCount()):
                child = node.child(i)
                if child.data(0, ROLE_USER) is None:
                    continue
                if filter_node(child):
                    matched_child = True
            visible = matched_self or matched_child
            node.setHidden(not visible)
            return visible

        for idx in range(self.tree.topLevelItemCount()):
            filter_node(self.tree.topLevelItem(idx))

    def _on_confirm(self):
        entries = self._collect_checked_entries()
        if self.dirs_only:
            self.selected_paths = [p for is_d, p in entries if is_d]
        else:
            self.selected_paths = [p for _, p in entries]
        self.accept()


class PastePathsDialog(QDialog):
    """同风格无边框批量粘贴路径对话框。"""

    def __init__(self, parent=None, transparency: int = DEFAULT_TRANSPARENCY):
        super().__init__(parent)
        self.setWindowFlags(FLAG_DIALOG)
        self.setAttribute(WA_TRANSLUCENT)
        self.resize(580, 340)
        self.result_lines: list[str] = []

        is_dark = (clamp_transparency(transparency) > 0)
        outer = QVBoxLayout(self)
        outer.setContentsMargins(10, 10, 10, 10)

        card = QWidget(self)
        card.setObjectName("pasteCard")
        shadow = QGraphicsDropShadowEffect(self)
        shadow.setBlurRadius(24)
        shadow.setOffset(0, 6)
        shadow.setColor(QColor(0, 0, 0, 90))
        card.setGraphicsEffect(shadow)

        bg_card = "#181A1F" if is_dark else "#FFFFFF"
        bd_card = "1px solid rgba(255, 255, 255, 36)" if is_dark else "1px solid #E4E4E7"
        fg_main = "#F4F4F5" if is_dark else PALETTE_BLACK
        fg_sub = "#A1A1AA" if is_dark else PALETTE_BLACK_SUB
        bg_edit = "rgba(255, 255, 255, 16)" if is_dark else "#F4F4F5"
        rose = PALETTE_ROSE_LIGHT if is_dark else PALETTE_ROSE

        card.setStyleSheet(f"""
            QWidget#pasteCard {{
                {FONT_STYLE_BASE} background-color: {bg_card};
                border: {bd_card}; border-radius: 12px;
            }}
        """)

        vbox = QVBoxLayout(card)
        vbox.setContentsMargins(14, 12, 14, 12)
        vbox.setSpacing(8)

        hint_lbl = QLabel("每行粘贴一个文件或文件夹路径（自动识别类型并去除双引号）：", card)
        hint_lbl.setFont(make_ui_font(8.3, bold=False))
        hint_lbl.setStyleSheet(f"{FONT_STYLE_BASE} color: {fg_sub}; background: transparent;")
        vbox.addWidget(hint_lbl)

        self.editor = QPlainTextEdit(card)
        self.editor.setFont(make_ui_font(9, bold=False))
        self.editor.setPlaceholderText(
            '例如：\n"C:\\Users\\raymond\\Desktop\\Hotkey-R\\Z-Modules"\n'
            '"C:\\Users\\raymond\\Desktop\\Hotkey-R\\main.ahk"'
        )
        self.editor.setStyleSheet(f"""
            QPlainTextEdit {{
                {FONT_STYLE_BASE} background-color: {bg_edit}; color: {fg_main};
                border: none; border-radius: 8px; padding: 8px;
            }}
        """)
        vbox.addWidget(self.editor, 1)

        btn_row = QHBoxLayout()
        btn_row.setSpacing(8)
        btn_row.addStretch(1)

        btn_cancel = QPushButton("取消", card)
        btn_cancel.setCursor(CURSOR_POINTER)
        btn_cancel.setFont(make_ui_font(8.5, bold=True))
        btn_cancel.setStyleSheet(f"""
            QPushButton {{
                {FONT_STYLE_BASE} background-color: {bg_edit}; color: {fg_main};
                border: none; border-radius: 6px; padding: 6px 14px;
            }}
            QPushButton:hover {{ color: {rose}; }}
        """)
        btn_cancel.clicked.connect(self.reject)

        btn_ok = QPushButton("确认导入", card)
        btn_ok.setCursor(CURSOR_POINTER)
        btn_ok.setFont(make_ui_font(8.5, bold=True))
        btn_ok.setStyleSheet(f"""
            QPushButton {{
                {FONT_STYLE_BASE} background-color: {PALETTE_ROSE}; color: #FFFFFF;
                border: none; border-radius: 6px; padding: 6px 16px;
            }}
            QPushButton:hover {{ background-color: {PALETTE_ROSE_DEEP}; }}
        """)
        btn_ok.clicked.connect(self._on_confirm)

        btn_row.addWidget(btn_cancel)
        btn_row.addWidget(btn_ok)
        vbox.addLayout(btn_row)
        outer.addWidget(card)
        self.editor.setFocus()

    def _on_confirm(self):
        self.result_lines = self.editor.toPlainText().splitlines()
        self.accept()