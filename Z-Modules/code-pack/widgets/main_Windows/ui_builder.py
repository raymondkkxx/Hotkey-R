# -*- coding: utf-8 -*-
"""
主窗口界面构建与主题应用模块:
- 装配无边框卡片、标题栏、工作区信息条、Setting 面板、筛选栏、树视图、工具栏与底栏
- 统一管理 ThemeTokens -> QSS 样式映射与状态文案/统计胶囊刷新
"""

from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path

from modules.config import APP_NAME, APP_SUBTITLE, AppConfig
from modules.packager import CodePackagerEngine, format_size
from modules.qt_compat import (
    CURSOR_POINTER,
    CURSOR_SIZEALL,
    FOCUS_NO,
    SP_EXPANDING,
    SP_PREFERRED,
    QColor,
    QFrame,
    QGraphicsDropShadowEffect,
    QHBoxLayout,
    QLabel,
    QLineEdit,
    QPushButton,
    QVBoxLayout,
    QWidget,
    make_ui_font,
)
from modules.theme import (
    ThemeTokens,
    button_qss,
    card_qss,
    path_tag_qss,
    pill_badge_qss,
    search_input_qss,
)
from widgets.drop_overlay import DropOverlay
from widgets.file_tree import FileTreeWidget
from widgets.setting_panel import SettingPanel


def elide_middle(text: str, max_len: int = 38) -> str:
    """长路径中间省略，保留盘符头部与末端目录名"""
    if len(text) <= max_len:
        return text
    keep = max(8, (max_len - 5) // 2)
    return f"{text[:keep]} ... {text[-keep:]}"


@dataclass
class MainWindowUI:
    outer_layout: QVBoxLayout
    card: QWidget
    shadow_effect: QGraphicsDropShadowEffect

    header_bar: QWidget
    lbl_title: QLabel
    lbl_subtitle: QLabel
    pill_target: QLabel
    btn_pin: QPushButton
    btn_setting: QPushButton
    btn_min: QPushButton
    btn_max: QPushButton
    btn_close: QPushButton

    workspace_bar: QWidget
    lbl_root_key: QLabel
    lbl_root_val: QLabel
    btn_change_root: QPushButton
    lbl_out_key: QLabel
    lbl_out_val: QLabel
    btn_change_out: QPushButton

    setting_panel: SettingPanel

    search_input: QLineEdit
    pill_count: QLabel
    pill_lines: QLabel
    pill_tokens: QLabel
    pill_images: QLabel

    tree_frame: QFrame
    tree: FileTreeWidget

    btn_add_dir: QPushButton
    btn_add_files: QPushButton
    btn_expand: QPushButton
    btn_collapse: QPushButton
    btn_sel_all: QPushButton
    btn_desel_all: QPushButton
    btn_invert: QPushButton
    btn_clear: QPushButton

    bottom_divider: QFrame
    lbl_status: QLabel
    btn_reveal: QPushButton
    btn_copy_latest: QPushButton
    btn_pack: QPushButton

    drop_overlay: DropOverlay


def build_main_window_ui(
    window: QWidget,
    config: AppConfig,
    engine: CodePackagerEngine,
) -> MainWindowUI:
    """构建主窗口全部子控件与布局，返回集中引用容器"""
    outer_layout = QVBoxLayout(window)
    outer_layout.setContentsMargins(10, 10, 10, 10)

    card = QWidget(window)
    card.setObjectName("mainCard")
    card.setMouseTracking(True)

    shadow_effect = QGraphicsDropShadowEffect(window)
    shadow_effect.setBlurRadius(26)
    shadow_effect.setOffset(0, 6)
    shadow_effect.setColor(QColor(24, 24, 27, 48))
    card.setGraphicsEffect(shadow_effect)

    card_layout = QVBoxLayout(card)
    card_layout.setContentsMargins(14, 12, 14, 12)
    card_layout.setSpacing(8)

    # ---------------- 1. 顶部可拖动标题栏 ----------------
    header_bar = QWidget(card)
    header_bar.setMouseTracking(True)
    header_bar.setCursor(CURSOR_SIZEALL)
    header_row = QHBoxLayout(header_bar)
    header_row.setContentsMargins(2, 0, 0, 0)
    header_row.setSpacing(7)

    lbl_title = QLabel(APP_NAME, header_bar)
    lbl_title.setFont(make_ui_font(12, bold=True))

    lbl_subtitle = QLabel(APP_SUBTITLE, header_bar)
    lbl_subtitle.setFont(make_ui_font(8, bold=False))

    pill_target = QLabel("", header_bar)
    pill_target.setFont(make_ui_font(8, bold=True))

    btn_pin = QPushButton("Pin" if config.always_on_top else "Unpin", header_bar)
    btn_pin.setCursor(CURSOR_POINTER)
    btn_pin.setFocusPolicy(FOCUS_NO)
    btn_pin.setFont(make_ui_font(8, bold=True))
    btn_pin.setToolTip("切换窗口置顶状态 (默认置顶，方便连续拖放文件)")

    btn_setting = QPushButton("setting", header_bar)
    btn_setting.setCursor(CURSOR_POINTER)
    btn_setting.setFocusPolicy(FOCUS_NO)
    btn_setting.setFont(make_ui_font(8, bold=True))
    btn_setting.setToolTip("展开/收起透明度与偏好设置")

    btn_min = QPushButton("—", header_bar)
    btn_min.setFixedSize(28, 24)
    btn_min.setCursor(CURSOR_POINTER)
    btn_min.setFocusPolicy(FOCUS_NO)
    btn_min.setFont(make_ui_font(9, bold=True))
    btn_min.setToolTip("最小化")

    btn_max = QPushButton("□", header_bar)
    btn_max.setFixedSize(28, 24)
    btn_max.setCursor(CURSOR_POINTER)
    btn_max.setFocusPolicy(FOCUS_NO)
    btn_max.setFont(make_ui_font(9.5, bold=True))
    btn_max.setToolTip("最大化 / 还原")

    btn_close = QPushButton("×", header_bar)
    btn_close.setFixedSize(30, 24)
    btn_close.setCursor(CURSOR_POINTER)
    btn_close.setFocusPolicy(FOCUS_NO)
    btn_close.setFont(make_ui_font(12, bold=True))
    btn_close.setToolTip("退出")

    header_row.addWidget(lbl_title)
    header_row.addWidget(lbl_subtitle)
    header_row.addStretch(1)
    header_row.addWidget(pill_target)
    header_row.addWidget(btn_pin)
    header_row.addWidget(btn_setting)
    header_row.addWidget(btn_min)
    header_row.addWidget(btn_max)
    header_row.addWidget(btn_close)
    card_layout.addWidget(header_bar)

    # ---------------- 2. 工作区与导出目录信息条 ----------------
    workspace_bar = QWidget(card)
    ws_row = QHBoxLayout(workspace_bar)
    ws_row.setContentsMargins(2, 0, 2, 0)
    ws_row.setSpacing(6)

    lbl_root_key = QLabel("Root:", workspace_bar)
    lbl_root_key.setFont(make_ui_font(8, bold=True))
    lbl_root_val = QLabel("", workspace_bar)
    lbl_root_val.setFont(make_ui_font(8, bold=False))

    btn_change_root = QPushButton("Switch", workspace_bar)
    btn_change_root.setCursor(CURSOR_POINTER)
    btn_change_root.setFocusPolicy(FOCUS_NO)
    btn_change_root.setFont(make_ui_font(7.5, bold=True))
    btn_change_root.setToolTip("切换工作区基准目录 (影响相对路径计算)")

    lbl_out_key = QLabel("Export:", workspace_bar)
    lbl_out_key.setFont(make_ui_font(8, bold=True))
    lbl_out_val = QLabel("", workspace_bar)
    lbl_out_val.setFont(make_ui_font(8, bold=False))

    btn_change_out = QPushButton("Change", workspace_bar)
    btn_change_out.setCursor(CURSOR_POINTER)
    btn_change_out.setFocusPolicy(FOCUS_NO)
    btn_change_out.setFont(make_ui_font(7.5, bold=True))
    btn_change_out.setToolTip("更改生成的 Markdown 导出目录")

    ws_row.addWidget(lbl_root_key)
    ws_row.addWidget(lbl_root_val)
    ws_row.addWidget(btn_change_root)
    ws_row.addSpacing(10)
    ws_row.addWidget(lbl_out_key)
    ws_row.addWidget(lbl_out_val)
    ws_row.addWidget(btn_change_out)
    ws_row.addStretch(1)
    card_layout.addWidget(workspace_bar)

    # ---------------- 3. 可折叠 Setting 设置面板 ----------------
    setting_panel = SettingPanel(config, card)
    card_layout.addWidget(setting_panel)

    # ---------------- 4. 无边框搜索框 + 统计胶囊 ----------------
    filter_row = QHBoxLayout()
    filter_row.setContentsMargins(0, 0, 0, 0)
    filter_row.setSpacing(6)

    search_input = QLineEdit(card)
    search_input.setFont(make_ui_font(8.8, bold=False))
    search_input.setPlaceholderText("filter files or folders (Ctrl+F)")
    search_input.setClearButtonEnabled(True)

    pill_count = QLabel("Selected: 0 / 0", card)
    pill_count.setFont(make_ui_font(8, bold=True))

    pill_lines = QLabel("Lines: 0", card)
    pill_lines.setFont(make_ui_font(8, bold=True))

    pill_tokens = QLabel("Tokens: ~0", card)
    pill_tokens.setFont(make_ui_font(8, bold=True))

    pill_images = QLabel("Images: 0", card)
    pill_images.setFont(make_ui_font(8, bold=True))

    filter_row.addWidget(search_input, 1)
    filter_row.addWidget(pill_count)
    filter_row.addWidget(pill_lines)
    filter_row.addWidget(pill_tokens)
    filter_row.addWidget(pill_images)
    card_layout.addLayout(filter_row)

    # ---------------- 5. 多级可折叠三态勾选树 ----------------
    tree_frame = QFrame(card)
    tree_frame.setObjectName("treeContainer")
    tree_box = QVBoxLayout(tree_frame)
    tree_box.setContentsMargins(4, 4, 4, 4)

    tree = FileTreeWidget(engine, tree_frame)
    tree_box.addWidget(tree)
    card_layout.addWidget(tree_frame, 1)

    # ---------------- 6. 快捷导入与树操作工具栏 ----------------
    toolbar_row = QHBoxLayout()
    toolbar_row.setContentsMargins(0, 0, 0, 0)
    toolbar_row.setSpacing(6)

    btn_add_dir = QPushButton("导入文件夹", card)
    btn_add_dir.setToolTip("选择目录递归扫描 (Ctrl+O) · 也支持直接拖入多个文件夹")

    btn_add_files = QPushButton("添加文件", card)
    btn_add_files.setToolTip("多选添加任意文本/代码文件 (Ctrl+Shift+O)")

    btn_expand = QPushButton("展开", card)
    btn_collapse = QPushButton("折叠", card)
    btn_sel_all = QPushButton("全选", card)
    btn_desel_all = QPushButton("全不选", card)
    btn_invert = QPushButton("反选", card)
    btn_clear = QPushButton("清空", card)

    for btn in (
        btn_add_dir,
        btn_add_files,
        btn_expand,
        btn_collapse,
        btn_sel_all,
        btn_desel_all,
        btn_invert,
        btn_clear,
    ):
        btn.setCursor(CURSOR_POINTER)
        btn.setFocusPolicy(FOCUS_NO)
        btn.setFont(make_ui_font(8, bold=True))

    toolbar_row.addWidget(btn_add_dir)
    toolbar_row.addWidget(btn_add_files)
    toolbar_row.addSpacing(4)
    toolbar_row.addWidget(btn_expand)
    toolbar_row.addWidget(btn_collapse)
    toolbar_row.addSpacing(4)
    toolbar_row.addWidget(btn_sel_all)
    toolbar_row.addWidget(btn_desel_all)
    toolbar_row.addWidget(btn_invert)
    toolbar_row.addStretch(1)
    toolbar_row.addWidget(btn_clear)
    card_layout.addLayout(toolbar_row)

    # ---------------- 7. 底部状态与打包执行栏 ----------------
    bottom_divider = QFrame(card)
    bottom_divider.setFixedHeight(1)
    card_layout.addWidget(bottom_divider)

    footer_row = QHBoxLayout()
    footer_row.setContentsMargins(2, 0, 0, 0)
    footer_row.setSpacing(8)

    lbl_status = QLabel("就绪 · 可直接拖入文件夹或文件导入", card)
    lbl_status.setFont(make_ui_font(8.2, bold=False))
    lbl_status.setSizePolicy(SP_EXPANDING, SP_PREFERRED)
    lbl_status.setMinimumWidth(100)

    btn_reveal = QPushButton("定位文件", card)
    btn_reveal.setToolTip("在资源管理器中选中最近生成的 .md 文件")

    btn_copy_latest = QPushButton("复制文件", card)
    btn_copy_latest.setToolTip("将最近生成的 .md 文件对象重新写入剪贴板 (Ctrl+Shift+C)")

    btn_pack = QPushButton("打包并复制文件", card)
    btn_pack.setToolTip("生成 Markdown 归档并自动将文件对象写入剪贴板 (Ctrl+Enter)")

    for btn in (btn_reveal, btn_copy_latest, btn_pack):
        btn.setCursor(CURSOR_POINTER)
        btn.setFocusPolicy(FOCUS_NO)
    btn_reveal.setFont(make_ui_font(8.2, bold=True))
    btn_copy_latest.setFont(make_ui_font(8.2, bold=True))
    btn_pack.setFont(make_ui_font(8.8, bold=True))

    footer_row.addWidget(lbl_status, 1)
    footer_row.addWidget(btn_reveal)
    footer_row.addWidget(btn_copy_latest)
    footer_row.addWidget(btn_pack)
    card_layout.addLayout(footer_row)

    outer_layout.addWidget(card)

    # 全局拖拽高亮遮罩层 (覆盖在 mainCard 上，不拦截鼠标事件)
    drop_overlay = DropOverlay(card)
    drop_overlay.setGeometry(card.rect())

    return MainWindowUI(
        outer_layout=outer_layout,
        card=card,
        shadow_effect=shadow_effect,
        header_bar=header_bar,
        lbl_title=lbl_title,
        lbl_subtitle=lbl_subtitle,
        pill_target=pill_target,
        btn_pin=btn_pin,
        btn_setting=btn_setting,
        btn_min=btn_min,
        btn_max=btn_max,
        btn_close=btn_close,
        workspace_bar=workspace_bar,
        lbl_root_key=lbl_root_key,
        lbl_root_val=lbl_root_val,
        btn_change_root=btn_change_root,
        lbl_out_key=lbl_out_key,
        lbl_out_val=lbl_out_val,
        btn_change_out=btn_change_out,
        setting_panel=setting_panel,
        search_input=search_input,
        pill_count=pill_count,
        pill_lines=pill_lines,
        pill_tokens=pill_tokens,
        pill_images=pill_images,
        tree_frame=tree_frame,
        tree=tree,
        btn_add_dir=btn_add_dir,
        btn_add_files=btn_add_files,
        btn_expand=btn_expand,
        btn_collapse=btn_collapse,
        btn_sel_all=btn_sel_all,
        btn_desel_all=btn_desel_all,
        btn_invert=btn_invert,
        btn_clear=btn_clear,
        bottom_divider=bottom_divider,
        lbl_status=lbl_status,
        btn_reveal=btn_reveal,
        btn_copy_latest=btn_copy_latest,
        btn_pack=btn_pack,
        drop_overlay=drop_overlay,
    )


def update_pin_button_style(ui: MainWindowUI, tokens: ThemeTokens, on_top: bool) -> None:
    ui.btn_pin.setText("Pin" if on_top else "Unpin")
    variant = "pin_active" if on_top else "neutral"
    ui.btn_pin.setStyleSheet(button_qss(tokens, variant=variant, padding="3px 9px", radius=6))


def update_setting_button_style(ui: MainWindowUI, tokens: ThemeTokens, is_open: bool) -> None:
    variant = "toggle_active" if is_open else "neutral"
    ui.btn_setting.setStyleSheet(button_qss(tokens, variant=variant, padding="3px 9px", radius=6))


def apply_status_style(
    ui: MainWindowUI,
    tokens: ThemeTokens,
    message: str,
    accent: str = "normal",
) -> None:
    ui.lbl_status.setText(message)
    ui.lbl_status.setToolTip(message)
    if accent == "rose":
        col = tokens.rose
    elif accent == "orange":
        col = tokens.orange
    elif accent == "primary":
        col = tokens.text_primary
    else:
        col = tokens.text_secondary
    ui.lbl_status.setStyleSheet(f"color: {col}; background: transparent; border: none;")


def apply_main_window_theme(
    ui: MainWindowUI,
    tokens: ThemeTokens,
    always_on_top: bool,
    is_setting_open: bool,
    is_maximized: bool,
) -> None:
    """将 ThemeTokens 应用至主窗口全部控件与子组件"""
    ui.shadow_effect.setEnabled((not tokens.is_dark) and (not is_maximized))
    ui.card.setStyleSheet(card_qss(tokens, "mainCard"))

    ui.lbl_title.setStyleSheet(f"color: {tokens.text_primary}; background: transparent; border: none;")
    ui.lbl_subtitle.setStyleSheet(f"color: {tokens.text_muted}; background: transparent; border: none;")
    ui.pill_target.setStyleSheet(pill_badge_qss(tokens, variant="dark"))

    ui.lbl_root_key.setStyleSheet(f"color: {tokens.text_secondary}; background: transparent; border: none;")
    ui.lbl_root_val.setStyleSheet(path_tag_qss(tokens, variant="neutral"))
    ui.lbl_out_key.setStyleSheet(f"color: {tokens.text_secondary}; background: transparent; border: none;")
    ui.lbl_out_val.setStyleSheet(path_tag_qss(tokens, variant="orange"))

    ui.btn_change_root.setStyleSheet(button_qss(tokens, variant="neutral", padding="2px 7px", radius=5))
    ui.btn_change_out.setStyleSheet(button_qss(tokens, variant="neutral", padding="2px 7px", radius=5))

    update_pin_button_style(ui, tokens, always_on_top)
    update_setting_button_style(ui, tokens, is_setting_open)

    ui.btn_min.setStyleSheet(button_qss(tokens, variant="ghost", padding="2px 4px", radius=5))
    ui.btn_max.setStyleSheet(button_qss(tokens, variant="ghost", padding="2px 4px", radius=5))
    ui.btn_close.setStyleSheet(button_qss(tokens, variant="win_close", padding="2px 4px", radius=5))

    ui.search_input.setStyleSheet(search_input_qss(tokens))
    ui.pill_count.setStyleSheet(pill_badge_qss(tokens, variant="neutral"))
    ui.pill_lines.setStyleSheet(pill_badge_qss(tokens, variant="orange"))
    ui.pill_tokens.setStyleSheet(pill_badge_qss(tokens, variant="rose"))
    ui.pill_images.setStyleSheet(pill_badge_qss(tokens, variant="dark"))

    ui.tree_frame.setStyleSheet(
        f"QFrame#treeContainer {{ background-color: {tokens.panel_bg}; "
        f"border: {tokens.panel_border}; border-radius: 9px; }}"
    )

    ui.btn_add_dir.setStyleSheet(button_qss(tokens, variant="soft_orange", padding="5px 12px", radius=6))
    ui.btn_add_files.setStyleSheet(button_qss(tokens, variant="neutral", padding="5px 12px", radius=6))
    for btn in (ui.btn_expand, ui.btn_collapse, ui.btn_sel_all, ui.btn_desel_all, ui.btn_invert):
        btn.setStyleSheet(button_qss(tokens, variant="neutral", padding="5px 10px", radius=6))
    ui.btn_clear.setStyleSheet(button_qss(tokens, variant="soft_rose", padding="5px 11px", radius=6))

    ui.bottom_divider.setStyleSheet(f"background-color: {tokens.divider}; border: none;")
    ui.lbl_status.setStyleSheet(f"color: {tokens.text_secondary}; background: transparent; border: none;")
    ui.btn_reveal.setStyleSheet(button_qss(tokens, variant="neutral", padding="6px 12px", radius=7))
    ui.btn_copy_latest.setStyleSheet(button_qss(tokens, variant="soft_orange", padding="6px 12px", radius=7))
    ui.btn_pack.setStyleSheet(button_qss(tokens, variant="primary_rose", padding="7px 16px", radius=7))

    ui.setting_panel.apply_theme(tokens)
    ui.drop_overlay.apply_theme(tokens)
    ui.tree.apply_theme(tokens)


def refresh_workspace_labels(ui: MainWindowUI, project_root: Path, output_dir: Path) -> None:
    root_str = str(project_root)
    ui.lbl_root_val.setText(elide_middle(root_str, 34))
    ui.lbl_root_val.setToolTip(root_str)

    out_str = str(output_dir)
    ui.lbl_out_val.setText(elide_middle(out_str, 34))
    ui.lbl_out_val.setToolTip(out_str)


def refresh_metrics_and_target(ui: MainWindowUI, engine: CodePackagerEngine) -> None:
    m = engine.calculate_metrics()
    ui.pill_count.setText(f"Selected: {m.included_files} / {m.total_files}")
    ui.pill_lines.setText(f"Lines: {m.total_lines:,}")
    ui.pill_tokens.setText(f"Tokens: ~{m.est_tokens:,}")
    ui.pill_images.setText(f"Images: {m.total_images}")

    if m.total_images > 0:
        sorted_imgs = sorted(
            engine.image_entries.values(),
            key=lambda e: (e.rel_path.lower(), e.name.lower()),
        )
        preview_limit = 15
        tip_lines = [f"已索引图片: {m.total_images} 张 ({format_size(m.image_bytes)})"]
        for img in sorted_imgs[:preview_limit]:
            tip_lines.append(f"• {img.rel_path} ({img.size_label})")
        if m.total_images > preview_limit:
            tip_lines.append(f"... 其余 {m.total_images - preview_limit} 张")
        ui.pill_images.setToolTip("\n".join(tip_lines))
    else:
        ui.pill_images.setToolTip("当前未扫描到图片资源（导入或拖入时自动索引，含 .svg）")

    next_name = engine.calculate_next_filename()
    ui.pill_target.setText(f"Target: {next_name}")
    ui.pill_target.setToolTip(str(engine.output_dir / next_name))