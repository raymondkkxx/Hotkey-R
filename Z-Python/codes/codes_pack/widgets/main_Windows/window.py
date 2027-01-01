# -*- coding: utf-8 -*-
"""
CodeContext 主窗口装配器 (CodePackMainWindow):
协调 UI 构建 (ui_builder)、业务动作 (pack_actions)、无边框外框 (window_chrome)
与拖放控制器 (drag_drop)，管理信号绑定、快捷键、主题切换与窗口生命周期。
"""

from __future__ import annotations

from pathlib import Path
from typing import Optional

from modules.config import (
    APP_NAME,
    APP_SUBTITLE,
    DEFAULT_WINDOW_HEIGHT,
    DEFAULT_WINDOW_WIDTH,
    MIN_WINDOW_HEIGHT,
    MIN_WINDOW_WIDTH,
    AppConfig,
    clamp_transparency,
    load_app_config,
    save_app_config,
)
from modules.packager import CodePackagerEngine
from modules.qt_compat import (
    EV_RESIZE,
    EV_WIN_STATE,
    FLAG_FRAMELESS,
    FLAG_MIN_BTN,
    FLAG_TOPMOST,
    FLAG_WINDOW,
    KEY_ESC,
    KEY_F5,
    WA_TRANSLUCENT,
    QApplication,
    QCheckBox,
    QComboBox,
    QKeySequence,
    QLineEdit,
    QPushButton,
    QShortcut,
    QSlider,
    QTimer,
    QWidget,
)
from modules.theme import ThemeTokens, build_app_icon, build_theme_tokens
from modules.win_utils import get_desktop_path, is_process_elevated, send_toast_notification
from widgets.main_Windows.drag_drop import DragDropController
from widgets.main_Windows.pack_actions import PackActionsController
from widgets.main_Windows.ui_builder import (
    MainWindowUI,
    apply_main_window_theme,
    apply_status_style,
    build_main_window_ui,
    refresh_metrics_and_target,
    refresh_workspace_labels,
    update_pin_button_style,
    update_setting_button_style,
)
from widgets.main_Windows.window_chrome import (
    WindowChromeController,
    center_window_on_cursor_screen,
    set_win32_topmost,
)


def _resolve_output_dir(configured_dir: str) -> Path:
    """解析导出目录：优先使用配置值，无效或不可创建时回退真实桌面"""
    if configured_dir:
        try:
            cand = Path(configured_dir).expanduser()
            if cand.is_dir():
                return cand.resolve()
            if cand.parent.is_dir():
                cand.mkdir(parents=True, exist_ok=True)
                return cand.resolve()
        except Exception:
            pass
    return get_desktop_path()


class CodePackMainWindow(QWidget):
    def __init__(
        self,
        project_root: Path,
        initial_imports: Optional[list[Path]] = None,
        config: Optional[AppConfig] = None,
    ):
        super().__init__()
        self.config = config if config is not None else load_app_config()

        output_dir = _resolve_output_dir(self.config.output_dir)
        self.config.output_dir = str(output_dir)

        self.engine = CodePackagerEngine(project_root=project_root, output_dir=output_dir)
        self.tokens: ThemeTokens = build_theme_tokens(self.config.transparency)
        self.is_setting_open = False
        self._is_closing = False
        self._is_elevated = is_process_elevated()
        self._shortcuts: list[QShortcut] = []

        # 防抖保存定时器
        self.save_timer = QTimer(self)
        self.save_timer.setSingleShot(True)
        self.save_timer.timeout.connect(lambda: save_app_config(self.config))

        self._configure_window()
        self.ui: MainWindowUI = build_main_window_ui(self, self.config, self.engine)

        # 子控制器装配
        self.chrome = WindowChromeController(
            window=self,
            min_width=MIN_WINDOW_WIDTH,
            min_height=MIN_WINDOW_HEIGHT,
            interactive_check=self._is_interactive_widget,
            on_toggle_maximize=self.toggle_maximize,
            on_size_committed=self._on_window_size_committed,
        )
        self.chrome.set_header_bar(self.ui.header_bar)

        self.actions = PackActionsController(
            window=self,
            engine=self.engine,
            config=self.config,
            tree=self.ui.tree,
            on_status=self._set_status,
            on_refresh_workspace=self._refresh_workspace_labels,
            on_refresh_metrics=self._refresh_metrics_and_target,
            on_schedule_save=self._schedule_save,
            on_notify=self._notify,
        )

        self.drag_drop = DragDropController(
            window=self,
            overlay=self.ui.drop_overlay,
            parent_card=self.ui.card,
            is_elevated=self._is_elevated,
            on_paths_dropped=self._on_paths_dropped,
            on_elevated_ready=self._on_elevated_drop_ready,
            is_closing_getter=lambda: self._is_closing,
        )
        self.drag_drop.configure_targets()

        self._connect_signals()
        self._init_shortcuts()
        self._apply_theme(self.config.transparency, save=False)

        self.setMinimumSize(MIN_WINDOW_WIDTH, MIN_WINDOW_HEIGHT)
        init_w = max(MIN_WINDOW_WIDTH, self.config.window_width or DEFAULT_WINDOW_WIDTH)
        init_h = max(MIN_WINDOW_HEIGHT, self.config.window_height or DEFAULT_WINDOW_HEIGHT)
        self.resize(init_w, init_h)
        center_window_on_cursor_screen(self, MIN_WINDOW_WIDTH, MIN_WINDOW_HEIGHT)

        self._refresh_workspace_labels()
        self._refresh_metrics_and_target()

        app = QApplication.instance()
        if app is not None:
            app.installEventFilter(self)

        if initial_imports:
            QTimer.singleShot(
                80,
                lambda p=list(initial_imports): self.actions.import_paths(p, source_label="命令行导入"),
            )

    # -------------------- 初始化与绑定 --------------------
    def _configure_window(self) -> None:
        self.setWindowTitle(f"{APP_NAME} — {APP_SUBTITLE}")
        self.setWindowIcon(build_app_icon())

        flags = FLAG_WINDOW | FLAG_FRAMELESS | FLAG_MIN_BTN
        if self.config.always_on_top:
            flags |= FLAG_TOPMOST
        self.setWindowFlags(flags)
        self.setAttribute(WA_TRANSLUCENT, True)
        self.setAcceptDrops(not self._is_elevated)
        self.setMouseTracking(True)

    def _connect_signals(self) -> None:
        ui = self.ui
        # 标题栏
        ui.btn_pin.clicked.connect(self._toggle_always_on_top)
        ui.btn_setting.clicked.connect(self.toggle_setting_panel)
        ui.btn_min.clicked.connect(self.showMinimized)
        ui.btn_max.clicked.connect(self.toggle_maximize)
        ui.btn_close.clicked.connect(self.close)

        # 工作区与导出目录
        ui.btn_change_root.clicked.connect(self.actions.change_root_directory)
        ui.btn_change_out.clicked.connect(self.actions.change_output_directory)

        # Setting 设置面板
        ui.setting_panel.transparency_changed.connect(self._on_transparency_changed)
        ui.setting_panel.option_changed.connect(self._on_option_changed)

        # 搜索框与树视图
        ui.search_input.textChanged.connect(ui.tree.set_filter)
        ui.tree.state_changed.connect(self._on_tree_state_changed)
        ui.tree.reveal_requested.connect(self.actions.reveal_target)
        ui.tree.import_folder_requested.connect(self.actions.select_folder_dialog)
        ui.tree.import_files_requested.connect(self.actions.select_files_dialog)

        # 工具栏
        ui.btn_add_dir.clicked.connect(self.actions.select_folder_dialog)
        ui.btn_add_files.clicked.connect(self.actions.select_files_dialog)
        ui.btn_expand.clicked.connect(ui.tree.expand_all_nodes)
        ui.btn_collapse.clicked.connect(ui.tree.collapse_all_nodes)
        ui.btn_sel_all.clicked.connect(self.actions.select_all)
        ui.btn_desel_all.clicked.connect(self.actions.deselect_all)
        ui.btn_invert.clicked.connect(self.actions.invert_selection)
        ui.btn_clear.clicked.connect(self.actions.clear_all)

        # 底部执行栏
        ui.btn_reveal.clicked.connect(self.actions.reveal_latest_pack)
        ui.btn_copy_latest.clicked.connect(self.actions.copy_latest_pack_manual)
        ui.btn_pack.clicked.connect(self.actions.generate_and_copy_pack)

    def _init_shortcuts(self) -> None:
        bindings = [
            ("Ctrl+O", self.actions.select_folder_dialog),
            ("Ctrl+Shift+O", self.actions.select_files_dialog),
            ("Ctrl+Return", self.actions.generate_and_copy_pack),
            ("Ctrl+Enter", self.actions.generate_and_copy_pack),
            ("Ctrl+S", self.actions.generate_and_copy_pack),
            ("Ctrl+F", self._focus_filter),
            ("Ctrl+Shift+C", self.actions.copy_latest_pack_manual),
        ]
        for seq, handler in bindings:
            sc = QShortcut(QKeySequence(seq), self)
            sc.activated.connect(handler)
            self._shortcuts.append(sc)

    # -------------------- 内部回调 --------------------
    def _is_interactive_widget(self, widget: Optional[QWidget]) -> bool:
        curr = widget
        while curr is not None and curr is not self:
            if isinstance(curr, (QPushButton, QLineEdit, QSlider, QCheckBox, QComboBox)):
                return True
            if curr is self.ui.tree:
                return True
            curr = curr.parentWidget()
        return False

    def _on_window_size_committed(self, width: int, height: int) -> None:
        self.config.window_width = max(MIN_WINDOW_WIDTH, width)
        self.config.window_height = max(MIN_WINDOW_HEIGHT, height)
        self._schedule_save()

    def _on_paths_dropped(self, paths: list[Path]) -> None:
        if not self._is_closing and paths:
            self.actions.import_paths(paths, source_label="拖放导入")

    def _on_elevated_drop_ready(self) -> None:
        if not self.engine.entries:
            self._set_status("管理员模式已启用 WM_DROPFILES 兼容拖放 · 直接松开即可导入", "orange")

    def _schedule_save(self) -> None:
        self.save_timer.start(220)

    def _set_status(self, message: str, accent: str = "normal") -> None:
        apply_status_style(self.ui, self.tokens, message, accent=accent)

    def _notify(self, text: str, tip_type: str = "info") -> None:
        if self.config.toast_enabled:
            send_toast_notification(text, duration=1800, tip_type=tip_type)

    def _refresh_workspace_labels(self) -> None:
        refresh_workspace_labels(self.ui, self.engine.project_root, self.engine.output_dir)

    def _refresh_metrics_and_target(self) -> None:
        refresh_metrics_and_target(self.ui, self.engine)

    def _focus_filter(self) -> None:
        self.ui.search_input.setFocus()
        self.ui.search_input.selectAll()

    def _on_tree_state_changed(self, note: str) -> None:
        self._refresh_metrics_and_target()
        if note:
            self._set_status(note, "primary")

    # -------------------- 主题、设置与窗口状态 --------------------
    def _apply_theme(self, transparency: int, save: bool = True) -> None:
        t = clamp_transparency(transparency)
        self.config.transparency = t
        self.tokens = build_theme_tokens(t)
        apply_main_window_theme(
            ui=self.ui,
            tokens=self.tokens,
            always_on_top=self.config.always_on_top,
            is_setting_open=self.is_setting_open,
            is_maximized=self.isMaximized(),
        )
        if save:
            self._schedule_save()

    def toggle_setting_panel(self) -> None:
        self.is_setting_open = not self.is_setting_open
        self.ui.setting_panel.setVisible(self.is_setting_open)
        update_setting_button_style(self.ui, self.tokens, self.is_setting_open)

    def _on_transparency_changed(self, value: int) -> None:
        self._apply_theme(value, save=True)

    def _on_option_changed(self, key: str, value: bool) -> None:
        if hasattr(self.config, key):
            setattr(self.config, key, bool(value))
            if key == "always_on_top":
                self._apply_always_on_top(bool(value))
            self._schedule_save()

    def _toggle_always_on_top(self) -> None:
        new_state = not self.config.always_on_top
        self.config.always_on_top = new_state
        self.ui.setting_panel.sync_from_config(self.config)
        self._apply_always_on_top(new_state)
        self._schedule_save()

    def _apply_always_on_top(self, on_top: bool) -> None:
        update_pin_button_style(self.ui, self.tokens, on_top)
        hwnd = 0
        try:
            hwnd = int(self.winId())
        except Exception:
            hwnd = 0

        if not set_win32_topmost(hwnd, on_top):
            was_max = self.isMaximized()
            geom = self.geometry()
            flags = FLAG_WINDOW | FLAG_FRAMELESS | FLAG_MIN_BTN
            if on_top:
                flags |= FLAG_TOPMOST
            self.drag_drop.reset_native_state()
            self.setWindowFlags(flags)
            self.setAttribute(WA_TRANSLUCENT, True)
            self.drag_drop.configure_targets()
            if was_max:
                self.showMaximized()
            else:
                self.setGeometry(geom)
                self.show()
            self.raise_()
            if self._is_elevated:
                QTimer.singleShot(80, self.drag_drop.install_elevated_support)

        self._set_status("已开启窗口置顶" if on_top else "已取消窗口置顶", "orange" if on_top else "normal")

    def toggle_maximize(self) -> None:
        if self.isMaximized():
            self.showNormal()
        else:
            self.showMaximized()

    def _sync_window_state_ui(self) -> None:
        if self.isMaximized():
            self.ui.outer_layout.setContentsMargins(0, 0, 0, 0)
            self.ui.btn_max.setText("❐")
            self.ui.shadow_effect.setEnabled(False)
        else:
            self.ui.outer_layout.setContentsMargins(10, 10, 10, 10)
            self.ui.btn_max.setText("□")
            self.ui.shadow_effect.setEnabled(not self.tokens.is_dark)

    # -------------------- 拖放与全局事件分发 --------------------
    def dragEnterEvent(self, event) -> None:
        self.drag_drop.handle_drag_enter(event)

    def dragMoveEvent(self, event) -> None:
        self.drag_drop.handle_drag_move(event)

    def dragLeaveEvent(self, event) -> None:
        if not self._is_elevated:
            self.drag_drop.schedule_hide_overlay()
        event.accept()

    def dropEvent(self, event) -> None:
        self.drag_drop.handle_drop(event)

    def eventFilter(self, obj, event):
        if self._is_closing:
            return super().eventFilter(obj, event)

        ev_type = event.type()
        if obj is self.ui.card and ev_type == EV_RESIZE:
            self.drag_drop.sync_overlay_geometry()
            return super().eventFilter(obj, event)

        if self.drag_drop.handle_event(ev_type, obj, event):
            return True

        if self.chrome.handle_mouse_event(ev_type, obj, event):
            return True

        return super().eventFilter(obj, event)

    # -------------------- 键盘与生命周期 --------------------
    def showEvent(self, event) -> None:
        super().showEvent(event)
        if self._is_elevated:
            self.drag_drop.install_elevated_support()
            QTimer.singleShot(120, self.drag_drop.install_elevated_support)

    def keyPressEvent(self, event) -> None:
        key = event.key()
        if key == KEY_ESC:
            if self.ui.search_input.text():
                self.ui.search_input.clear()
                return
            if self.is_setting_open:
                self.toggle_setting_panel()
                return
        elif key == KEY_F5:
            self.ui.tree.rebuild()
            self._refresh_metrics_and_target()
            self._set_status("已刷新目录树与统计", "normal")
            return
        super().keyPressEvent(event)

    def changeEvent(self, event) -> None:
        if event.type() == EV_WIN_STATE:
            self._sync_window_state_ui()
        super().changeEvent(event)

    def resizeEvent(self, event) -> None:
        super().resizeEvent(event)
        self.drag_drop.sync_overlay_geometry()

    def closeEvent(self, event) -> None:
        self._is_closing = True
        self.save_timer.stop()
        self.chrome.reset()
        self.drag_drop.cleanup()

        app = QApplication.instance()
        if app is not None:
            try:
                app.removeEventFilter(self)
            except Exception:
                pass

        if not self.isMaximized():
            self.config.window_width = max(MIN_WINDOW_WIDTH, self.width())
            self.config.window_height = max(MIN_WINDOW_HEIGHT, self.height())
        save_app_config(self.config)
        super().closeEvent(event)