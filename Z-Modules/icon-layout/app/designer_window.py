# -*- coding: utf-8 -*-
"""
Main window UI for the RadialCluster visual layout designer.
"""

from .ahk_sync import CodebaseSyncEngine
from .config_store import load_ui_config, normalize_preview_mode, save_ui_config, send_toast_notification
from .constants import (
    DEFAULT_WINDOW_HEIGHT,
    DEFAULT_WINDOW_WIDTH,
    PALETTE_BLACK_SUB,
    PALETTE_ORANGE,
    PALETTE_ROSE,
    WINDOW_TITLE,
)
from .layout_canvas import LayoutCanvas
from .qt_compat import (
    KEY_DOWN,
    KEY_ESC,
    KEY_LEFT,
    KEY_RIGHT,
    KEY_S,
    KEY_UP,
    KEY_Y,
    KEY_Z,
    MOD_CTRL,
    MOD_SHIFT,
    QComboBox,
    QFrame,
    QHBoxLayout,
    QIcon,
    QLabel,
    QLineEdit,
    QListWidget,
    QListWidgetItem,
    QPushButton,
    QPointF,
    QSize,
    QSpinBox,
    QTimer,
    QVBoxLayout,
    QWidget,
    ROLE_USER,
    SCROLL_PER_PIXEL,
    SHAPE_HLINE,
    has_mod,
    make_ui_font,
)


class LayoutDesigner(QWidget):
    def __init__(self):
        super().__init__()
        self.cfg = load_ui_config()
        self.engine = CodebaseSyncEngine()
        self.items = []
        self.undo_stack = []
        self.redo_stack = []
        self.dirty = False
        self._syncing_ui = False
        self._press_snapshot = None

        self.setWindowTitle(WINDOW_TITLE)
        self.resize(DEFAULT_WINDOW_WIDTH, DEFAULT_WINDOW_HEIGHT)
        icon_path = self.engine.photo_dir / "quick-all.png"
        if icon_path.is_file():
            self.setWindowIcon(QIcon(str(icon_path)))

        self.save_timer = QTimer(self)
        self.save_timer.setSingleShot(True)
        self.save_timer.timeout.connect(self.save)

        self._build_ui()
        self.reload_items()

    # --- UI Construction ------------------------------------------------------
    def _build_ui(self):
        root = QHBoxLayout(self)
        root.setContentsMargins(10, 10, 10, 10)
        root.setSpacing(10)

        # Left: search + list
        left = QVBoxLayout()
        self.search = QLineEdit()
        self.search.setPlaceholderText("搜索图标 (id / 名称)...")
        self.search.textChanged.connect(self.refresh_list)
        self.list = QListWidget()
        self.list.setIconSize(QSize(24, 24))
        self.list.setVerticalScrollMode(SCROLL_PER_PIXEL)
        self.list.currentItemChanged.connect(self.on_list_selected)
        self.list.setFixedWidth(270)
        left.addWidget(self.search)
        left.addWidget(self.list)
        root.addLayout(left)

        # Center: interactive canvas
        self.canvas = LayoutCanvas()
        self.canvas.lock_aspect = bool(self.cfg.get("lock_aspect", True))
        self.canvas.show_grid = bool(self.cfg.get("show_polar_grid", True))
        self.canvas.show_panel_bounds = bool(self.cfg.get("show_panel_bounds", True))
        self.canvas.snap = bool(self.cfg.get("snap_guides", True))
        self.canvas.preview_mode = normalize_preview_mode(self.cfg.get("preview_mode", "full"))
        self.canvas.dark = self.cfg.get("transparency", 0) > 0

        self.canvas.selectionChanged.connect(self.on_canvas_selected)
        self.canvas.dragStarted.connect(self._capture_press_snapshot)
        self.canvas.itemsEditing.connect(self.sync_editor)
        self.canvas.itemsEdited.connect(self.on_edit_committed)
        root.addWidget(self.canvas, 1)

        # Right: property & settings panel
        right = QVBoxLayout()
        right.setSpacing(6)
        self.lbl_title = QLabel("未选择图标")
        self.lbl_title.setFont(make_ui_font(11, True))
        self.lbl_title.setWordWrap(True)
        self.lbl_info = QLabel("")
        self.lbl_info.setWordWrap(True)
        self.lbl_info.setStyleSheet(f"color:{PALETTE_BLACK_SUB};")
        right.addWidget(self.lbl_title)
        right.addWidget(self.lbl_info)

        def make_spin(lo, hi):
            s = QSpinBox()
            s.setRange(lo, hi)
            s.valueChanged.connect(self.on_spin_changed)
            return s

        self.sp_x, self.sp_y = make_spin(-2000, 2000), make_spin(-2000, 2000)
        self.sp_w, self.sp_h = make_spin(16, 400), make_spin(16, 400)
        for label, widget in (("X 偏移", self.sp_x), ("Y 偏移", self.sp_y), ("宽 W", self.sp_w), ("高 H", self.sp_h)):
            row = QHBoxLayout()
            lb = QLabel(label)
            lb.setFixedWidth(56)
            row.addWidget(lb)
            row.addWidget(widget)
            right.addLayout(row)

        self.btn_hide = QPushButton("隐藏 / 显示该图标")
        self.btn_hide.clicked.connect(self.toggle_hidden)
        right.addWidget(self.btn_hide)

        # Preview mode selector (Full / Image Mode / Pure File Mode)
        mode_row = QHBoxLayout()
        mode_lbl = QLabel("预览")
        mode_lbl.setFixedWidth(40)
        self.mode_combo = QComboBox()
        self.mode_combo.addItem("完整面板 (Full)", "full")
        self.mode_combo.addItem("图片模式 (Image)", "image")
        self.mode_combo.addItem("纯文件模式 (Pure File)", "pure_file")
        init_idx = self.mode_combo.findData(self.canvas.preview_mode)
        self.mode_combo.setCurrentIndex(init_idx if init_idx >= 0 else 0)
        self.mode_combo.currentIndexChanged.connect(self.on_preview_mode_changed)
        mode_row.addWidget(mode_lbl)
        mode_row.addWidget(self.mode_combo, 1)
        right.addLayout(mode_row)

        line = QFrame()
        line.setFrameShape(SHAPE_HLINE)
        right.addWidget(line)

        def make_toggle(text, key, attr=None):
            b = QPushButton()
            b.setCheckable(True)
            b.setChecked(bool(self.cfg.get(key, True)))

            def upd():
                b.setText(f"{text}: {'开' if b.isChecked() else '关'}")
                self.cfg[key] = b.isChecked()
                if attr:
                    setattr(self.canvas, attr, b.isChecked())
                    self.canvas.update()
                save_ui_config(self.cfg)

            b.toggled.connect(lambda _: upd())
            upd()
            right.addWidget(b)
            return b

        make_toggle("圆角面板框预览", "show_panel_bounds", "show_panel_bounds")
        make_toggle("锁定宽高比", "lock_aspect", "lock_aspect")
        make_toggle("网格/极坐标", "show_polar_grid", "show_grid")
        make_toggle("5px 吸附 (Shift 关闭)", "snap_guides", "snap")
        make_toggle("自动保存", "auto_save")
        make_toggle("保存后重载 AHK", "auto_reload_ahk")

        self.btn_theme = QPushButton("切换深色 / 浅色画布")
        self.btn_theme.clicked.connect(self.toggle_theme)
        right.addWidget(self.btn_theme)

        right.addStretch(1)
        for text, fn in (
            ("撤销 (Ctrl+Z)", self.undo),
            ("重做 (Ctrl+Y)", self.redo),
            ("重新读取 AHK 配置", self.reload_items),
            ("居中视图", self.reset_view),
            ("保存 (Ctrl+S)", self.save),
        ):
            b = QPushButton(text)
            b.clicked.connect(fn)
            right.addWidget(b)

        self.lbl_status = QLabel("")
        self.lbl_status.setWordWrap(True)
        right.addWidget(self.lbl_status)

        hint = QLabel("拖动=移动 · 拖右下角=缩放 · 方向键=微调 (Shift×10)\n滚轮=缩放画布 · 中键拖动=平移 · Esc=退出")
        hint.setWordWrap(True)
        hint.setStyleSheet(f"color:{PALETTE_BLACK_SUB};")
        right.addWidget(hint)

        panel = QWidget()
        panel.setLayout(right)
        panel.setFixedWidth(258)
        root.addWidget(panel)

    # --- Data & Persistence ---------------------------------------------------
    def reload_items(self):
        sel = self.canvas.selected_id
        self.items = self.engine.load_all_items()
        self.canvas.set_items(self.items, self.engine.spec)
        if sel:
            self.canvas.select(sel)
        self.undo_stack.clear()
        self.redo_stack.clear()
        self.dirty = False
        self.refresh_list()
        self.sync_editor()
        if not self.items:
            self.status(f"未读取到图标: 请检查 {self.engine.path_cluster}", error=True)
        else:
            spec = self.engine.spec
            self.status(
                f"已加载 {len(self.items)} 个图标 (pad={spec.bg_padding}, r={spec.bg_corner_radius}, y≥{spec.hide_y_threshold} 隐藏)"
            )

    def _capture_press_snapshot(self):
        self._press_snapshot = self.snapshot()

    def snapshot(self):
        return [(it["x"], it["y"], it["w"], it["h"]) for it in self.items]

    def restore(self, snap):
        for it, (x, y, w, h) in zip(self.items, snap):
            it["x"], it["y"], it["w"], it["h"] = x, y, w, h
        self.canvas.update()
        self.sync_editor()
        self.refresh_list()
        self.mark_dirty()

    def push_undo(self, snap):
        if snap is None or snap == self.snapshot():
            return
        self.undo_stack.append(snap)
        self.undo_stack = self.undo_stack[-200:]
        self.redo_stack.clear()

    def undo(self):
        if self.undo_stack:
            self.redo_stack.append(self.snapshot())
            self.restore(self.undo_stack.pop())

    def redo(self):
        if self.redo_stack:
            self.undo_stack.append(self.snapshot())
            self.restore(self.redo_stack.pop())

    def mark_dirty(self):
        self.dirty = True
        self.status("有未保存的修改" + (" (将自动保存)" if self.cfg.get("auto_save") else ""))
        if self.cfg.get("auto_save"):
            self.save_timer.start(1200)

    def save(self):
        self.save_timer.stop()
        if not self.items:
            return
        ok, err = self.engine.save_items(self.items, self.cfg.get("lock_aspect", True))
        if not ok:
            self.status(f"保存失败: {err}", error=True)
            send_toast_notification(f"图标布局保存失败: {err}", 2500, "error")
            return
        self.dirty = False
        self.status("已保存到 Settings.ahk / RadialCluster.ahk")
        if self.cfg.get("auto_reload_ahk"):
            self.engine.trigger_safe_ahk_reload(
                lambda ok2, msg: send_toast_notification(
                    "图标布局已保存并重载" if ok2 else f"重载失败: {msg}",
                    1600,
                    "info" if ok2 else "error",
                )
            )
        else:
            send_toast_notification("图标布局已保存", 1400, "info")

    # --- UI Sync & Handlers ---------------------------------------------------
    def status(self, text: str, error: bool = False):
        self.lbl_status.setText(text)
        self.lbl_status.setStyleSheet(f"color:{PALETTE_ROSE if error else PALETTE_ORANGE};")

    def refresh_list(self):
        kw = self.search.text().strip().lower()
        hide_y = self.engine.spec.hide_y_threshold
        self._syncing_ui = True
        self.list.clear()
        for it in self.items:
            if kw and kw not in it["id"].lower() and kw not in it["title"].lower():
                continue
            tags = []
            if it["y"] >= hide_y:
                tags.append("隐藏")
            if it.get("is_keep_alive"):
                tags.append("保活")
            suffix = f"  [{'/'.join(tags)}]" if tags else ""
            li = QListWidgetItem(f"{it['title']}{suffix}")
            li.setData(ROLE_USER, it["id"])
            pm = it.get("pixmap")
            if pm is not None and not pm.isNull():
                li.setIcon(QIcon(pm))
            self.list.addItem(li)
            if it["id"] == self.canvas.selected_id:
                self.list.setCurrentItem(li)
        self._syncing_ui = False

    def sync_editor(self):
        it = self.canvas.selected()
        self._syncing_ui = True
        for w in (self.sp_x, self.sp_y, self.sp_w, self.sp_h, self.btn_hide):
            w.setEnabled(it is not None)
        if it:
            src_name = it["source_file"].name if it.get("source_file") else "RadialCluster.ahk"
            mode_tags = []
            if it.get("in_image_mode"):
                mode_tags.append("图片模式")
            if it.get("in_pure_file_mode"):
                mode_tags.append("纯文件")
            if it.get("is_keep_alive"):
                mode_tags.append("保活")
            if it.get("is_special_align"):
                mode_tags.append("右对齐")
            tags_line = ("模式: " + " · ".join(mode_tags)) if mode_tags else "模式: 完整面板"
            self.lbl_title.setText(it["title"])
            self.lbl_info.setText(
                f"id: {it['id']}\n"
                f"定义: {src_name}\n"
                f"变量: {it['offx_var']} / {it['offy_var']}\n"
                f"尺寸: {it['size_opt']}\n"
                f"{tags_line}"
            )
            self.sp_x.setValue(it["x"])
            self.sp_y.setValue(it["y"])
            self.sp_w.setValue(it["w"])
            self.sp_h.setValue(it["h"])
        else:
            self.lbl_title.setText("未选择图标")
            self.lbl_info.setText("")
        self._syncing_ui = False

    def on_preview_mode_changed(self):
        mode = normalize_preview_mode(self.mode_combo.currentData())
        self.canvas.preview_mode = mode
        self.cfg["preview_mode"] = mode
        save_ui_config(self.cfg)
        self.canvas.update()

    def on_list_selected(self, cur, _prev):
        if self._syncing_ui or cur is None:
            return
        self.canvas.select(cur.data(ROLE_USER))
        self.sync_editor()

    def on_canvas_selected(self, _id):
        self.refresh_list()
        self.sync_editor()

    def on_edit_committed(self):
        self.push_undo(self._press_snapshot)
        self._press_snapshot = None
        self.sync_editor()
        self.refresh_list()
        self.mark_dirty()

    def on_spin_changed(self, _v):
        if self._syncing_ui:
            return
        it = self.canvas.selected()
        if not it:
            return
        snap = self.snapshot()
        sender = self.sender()
        if sender is self.sp_w and self.canvas.lock_aspect:
            it["w"] = self.sp_w.value()
            it["h"] = max(16, int(round(it["w"] / max(0.1, it["aspect_ratio"]))))
        elif sender is self.sp_h and self.canvas.lock_aspect:
            it["h"] = self.sp_h.value()
            it["w"] = max(16, int(round(it["h"] * it["aspect_ratio"])))
        else:
            it["x"], it["y"] = self.sp_x.value(), self.sp_y.value()
            it["w"], it["h"] = self.sp_w.value(), self.sp_h.value()
        self.push_undo(snap)
        self.canvas.update()
        self.sync_editor()
        self.mark_dirty()

    def toggle_hidden(self):
        it = self.canvas.selected()
        if not it:
            return
        hide_y = self.engine.spec.hide_y_threshold
        snap = self.snapshot()
        if it["y"] >= hide_y:
            it["y"] = hide_y - 100
        else:
            it["y"] = hide_y + 20
        self.push_undo(snap)
        self.canvas.update()
        self.sync_editor()
        self.refresh_list()
        self.mark_dirty()

    def toggle_theme(self):
        self.canvas.dark = not self.canvas.dark
        self.cfg["transparency"] = 15 if self.canvas.dark else 0
        save_ui_config(self.cfg)
        self.canvas.update()

    def reset_view(self):
        self.canvas.zoom = 1.6
        self.canvas.pan = QPointF(0, 0)
        self.canvas.update()

    # --- Keyboard Shortcuts ---------------------------------------------------
    def keyPressEvent(self, e):
        k, mods = e.key(), e.modifiers()
        ctrl = has_mod(mods, MOD_CTRL)
        if ctrl and k == KEY_S:
            self.save()
        elif ctrl and k == KEY_Z:
            self.undo()
        elif ctrl and k == KEY_Y:
            self.redo()
        elif k == KEY_ESC:
            self.close()
        elif k in (KEY_LEFT, KEY_RIGHT, KEY_UP, KEY_DOWN) and self.canvas.selected() and not self.search.hasFocus():
            it = self.canvas.selected()
            step = 10 if has_mod(mods, MOD_SHIFT) else 1
            snap = self.snapshot()
            if k == KEY_LEFT:
                it["x"] -= step
            elif k == KEY_RIGHT:
                it["x"] += step
            elif k == KEY_UP:
                it["y"] -= step
            else:
                it["y"] += step
            self.push_undo(snap)
            self.canvas.update()
            self.sync_editor()
            self.mark_dirty()
        else:
            super().keyPressEvent(e)

    def closeEvent(self, e):
        if self.dirty:
            self.save()
        save_ui_config(self.cfg)
        super().closeEvent(e)