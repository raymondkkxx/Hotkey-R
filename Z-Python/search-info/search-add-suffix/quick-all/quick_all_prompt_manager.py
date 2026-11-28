# -*- coding: utf-8 -*-
import sys
import os
import json
import traceback

# --- 全局未捕获异常拦截器：防止任何错误导致窗口静默闪退 ---
def global_exception_handler(exctype, value, tb):
    err_msg = "".join(traceback.format_exception(exctype, value, tb))
    print(f"Error captured:\n{err_msg}")
    try:
        log_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "manager_error.log")
        with open(log_path, "a", encoding="utf-8") as f:
            f.write(err_msg + "\n" + "="*50 + "\n")
    except Exception:
        pass

sys.excepthook = global_exception_handler

try:
    from PyQt6.QtWidgets import (
        QApplication, QMainWindow, QWidget, QHBoxLayout, QVBoxLayout,
        QListWidget, QLabel, QLineEdit, QRadioButton, QCheckBox,
        QButtonGroup, QTextEdit, QTextBrowser, QPushButton, QMessageBox,
        QSplitter, QDialog, QDialogButtonBox, QComboBox, QScrollArea, QFrame
    )
    from PyQt6.QtCore import Qt
    from PyQt6.QtGui import QIcon, QPixmap
except ImportError:
    try:
        from PyQt5.QtWidgets import (
            QApplication, QMainWindow, QWidget, QHBoxLayout, QVBoxLayout,
            QListWidget, QLabel, QLineEdit, QRadioButton, QCheckBox,
            QButtonGroup, QTextEdit, QTextBrowser, QPushButton, QMessageBox,
            QSplitter, QDialog, QDialogButtonBox, QComboBox, QScrollArea, QFrame
        )
        from PyQt5.QtCore import Qt
        from PyQt5.QtGui import QIcon, QPixmap
    except ImportError:
        from PySide6.QtWidgets import (
            QApplication, QMainWindow, QWidget, QHBoxLayout, QVBoxLayout,
            QListWidget, QLabel, QLineEdit, QRadioButton, QCheckBox,
            QButtonGroup, QTextEdit, QTextBrowser, QPushButton, QMessageBox,
            QSplitter, QDialog, QDialogButtonBox, QComboBox, QScrollArea, QFrame
        )
        from PySide6.QtCore import Qt
        from PySide6.QtGui import QIcon, QPixmap

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
PROJECT_ROOT = os.path.abspath(os.path.join(BASE_DIR, "..", ".."))

PATH_CONFIG_JSON = os.path.join(BASE_DIR, "config.json")
PATH_TASKS_TXT = os.path.join(BASE_DIR, "quick_all_tasks.txt")
PATH_ACTIVE_PROMPT = os.path.join(BASE_DIR, "active_prompt.txt")
PATH_TRIGGER_FLAG = os.path.join(BASE_DIR, "trigger_prompt.flag")

DEFAULT_ENGINES = [
    {"id": "douyin",       "name": "抖音搜索",      "url": "https://www.douyin.com/search/{q}",                               "app": True,  "enabled": True, "icon": "douyin.png",       "is_gemini": False},
    {"id": "x",            "name": "X (Twitter)",   "url": "https://x.com/search?q={q}",                                      "app": True,  "enabled": True, "icon": "x.png",            "is_gemini": False},
    {"id": "bilibili",     "name": "Bilibili",     "url": "https://search.bilibili.com/all?keyword={q}",                     "app": True,  "enabled": True, "icon": "bilibili.png",     "is_gemini": False},
    {"id": "reddit",       "name": "Reddit",       "url": "https://www.reddit.com/search/?q={q}",                            "app": True,  "enabled": True, "icon": "reddit.png",       "is_gemini": False},
    {"id": "zhihu",        "name": "知乎搜索",      "url": "https://www.zhihu.com/search?type=content&q={q}",                 "app": True,  "enabled": True, "icon": "zhihu.png",        "is_gemini": False},
    {"id": "google",       "name": "Google",       "url": "https://www.google.com/search?q={q}",                             "app": False, "enabled": True, "icon": "google.png",       "is_gemini": False},
    {"id": "google_image", "name": "Google 图片",   "url": "https://www.google.com/search?tbm=isch&q={q}",                    "app": False, "enabled": True, "icon": "google_image.png", "is_gemini": False},
    {"id": "youtube",      "name": "YouTube",      "url": "https://www.youtube.com/results?search_query={q}",                "app": True,  "enabled": True, "icon": "youtube.png",      "is_gemini": False},
    {"id": "github",       "name": "GitHub",       "url": "https://github.com/search?q={q}&type=repositories",               "app": True,  "enabled": True, "icon": "github.png",       "is_gemini": False},
    {"id": "gemini",       "name": "Gemini",       "url": "https://gemini.google.com/app",                                   "app": True,  "enabled": True, "icon": "gemini.png",       "is_gemini": True}
]

DEFAULT_PRESETS = [
    {"name": "全网原生检索 (无前后缀)", "mode": "suffix", "content": ""},
    {"name": "真实评测与口碑",        "mode": "suffix", "content": "真实评价 体验 优缺点"},
    {"name": "深度解析与前沿",        "mode": "suffix", "content": "深入解析 原理 源码 最佳实践"},
    {"name": "最新2026进展",         "mode": "suffix", "content": "最新动态 进展 2026"}
]

def find_icon_path(icon_name):
    if not icon_name:
        return ""
    candidates = [
        os.path.join(PROJECT_ROOT, "Z-Resources", "photo", icon_name),
        os.path.join(PROJECT_ROOT, "photo", icon_name),
        os.path.join(PROJECT_ROOT, icon_name),
        icon_name
    ]
    for p in candidates:
        if os.path.exists(p) and not os.path.isdir(p):
            return p
    return ""

class EngineEditDialog(QDialog):
    def __init__(self, parent=None, engine=None):
        super().__init__(parent)
        self.setWindowTitle("编辑常用搜索" if engine else "添加常用搜索")
        self.resize(460, 270)
        self.engine = engine or {}
        self.setup_ui()

    def setup_ui(self):
        layout = QVBoxLayout(self)
        layout.setSpacing(12)

        r1 = QHBoxLayout()
        r1.addWidget(QLabel("搜索名称:"))
        self.edt_name = QLineEdit(self.engine.get("name", ""))
        self.edt_name.setPlaceholderText("例如: 百度搜索 / V2EX")
        r1.addWidget(self.edt_name)
        layout.addLayout(r1)

        r2 = QVBoxLayout()
        r2.addWidget(QLabel("搜索网址 (使用 {q} 作为关键词占位符):"))
        self.edt_url = QLineEdit(self.engine.get("url", ""))
        self.edt_url.setPlaceholderText("例如: https://www.baidu.com/s?wd={q}")
        r2.addWidget(self.edt_url)
        layout.addLayout(r2)

        r3 = QHBoxLayout()
        r3.addWidget(QLabel("打开方式:"))
        self.combo_type = QComboBox()
        self.combo_type.addItem("独立 PWA / 应用窗口 (--app)", True)
        self.combo_type.addItem("常规网页标签 / 窗口", False)
        if not self.engine.get("app", True):
            self.combo_type.setCurrentIndex(1)
        r3.addWidget(self.combo_type)
        layout.addLayout(r3)

        r4 = QHBoxLayout()
        r4.addWidget(QLabel("关联图标文件名:"))
        self.combo_icon = QComboBox()
        self.combo_icon.setEditable(True)
        known_icons = ["search.png", "google.png", "douyin.png", "bilibili.png", "zhihu.png", "x.png", "reddit.png", "youtube.png", "github.png", "gemini.png"]
        for ic in known_icons:
            self.combo_icon.addItem(ic)
        cur_icon = self.engine.get("icon", "search.png")
        self.combo_icon.setEditText(cur_icon)
        r4.addWidget(self.combo_icon)
        layout.addLayout(r4)

        btn_box = QDialogButtonBox(QDialogButtonBox.StandardButton.Ok | QDialogButtonBox.StandardButton.Cancel)
        btn_box.accepted.connect(self.on_accept)
        btn_box.rejected.connect(self.reject)
        layout.addWidget(btn_box)

    def on_accept(self):
        name = self.edt_name.text().strip()
        url = self.edt_url.text().strip()
        if not name:
            QMessageBox.warning(self, "提示", "请输入搜索名称！")
            return
        if not url:
            QMessageBox.warning(self, "提示", "请输入搜索网址 URL！")
            return
        self.accept()

    def get_data(self):
        return {
            "name": self.edt_name.text().strip(),
            "url": self.edt_url.text().strip(),
            "app": self.combo_type.currentData(),
            "icon": self.combo_icon.currentText().strip()
        }

class QuickAllPromptManager(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("聚合悬浮搜索管理器 (多平台勾选 & 前后缀配置)")
        self.resize(1180, 740)
        self.setMinimumSize(980, 600)

        self.engines = []
        self.presets = []
        self.active_index = 0
        self.is_loading_ui = False
        self.engine_checkboxes = []

        self.load_config()
        self.setup_ui()
        self.apply_styles()

        self.render_engine_list()
        if self.presets:
            self.list_widget.setCurrentRow(self.active_index)
            self.on_item_selected(self.active_index)

    def setup_ui(self):
        central_widget = QWidget(self)
        self.setCentralWidget(central_widget)
        main_layout = QHBoxLayout(central_widget)
        main_layout.setContentsMargins(16, 16, 16, 16)
        main_layout.setSpacing(16)

        # ----------------- 左侧：搜索应用管理区 (使用原生 CheckBox 杜绝崩溃) -----------------
        left_panel = QFrame()
        left_panel.setObjectName("panel_frame")
        left_panel.setFixedWidth(340)
        left_layout = QVBoxLayout(left_panel)
        left_layout.setContentsMargins(12, 12, 12, 12)
        left_layout.setSpacing(8)

        lbl_engines = QLabel("🌐 勾选与管理常用搜索")
        lbl_engines.setObjectName("lbl_section_title")
        left_layout.addWidget(lbl_engines)

        tip_engine = QLabel("勾选的项目将在左键点击时批量启动。\n未勾选项目彻底跳过，点击实时同步生效。")
        tip_engine.setObjectName("lbl_sub_hint")
        tip_engine.setWordWrap(True)
        left_layout.addWidget(tip_engine)

        self.scroll_area = QScrollArea()
        self.scroll_area.setObjectName("engine_scroll")
        self.scroll_area.setWidgetResizable(True)
        self.scroll_widget = QWidget()
        self.scroll_layout = QVBoxLayout(self.scroll_widget)
        self.scroll_layout.setContentsMargins(2, 2, 2, 2)
        self.scroll_layout.setSpacing(4)
        self.scroll_area.setWidget(self.scroll_widget)
        left_layout.addWidget(self.scroll_area, 1)

        # 控制按钮行
        btn_row_manage = QHBoxLayout()
        self.btn_add_eng = QPushButton("➕ 添加搜索")
        self.btn_add_eng.setObjectName("btn_secondary_sm")
        self.btn_add_eng.clicked.connect(self.on_add_engine)

        btn_select_all = QPushButton("全选")
        btn_select_all.setObjectName("btn_secondary_sm")
        btn_select_all.clicked.connect(self.select_all_engines)

        btn_deselect_all = QPushButton("全部取消")
        btn_deselect_all.setObjectName("btn_secondary_sm")
        btn_deselect_all.clicked.connect(self.deselect_all_engines)

        btn_reset_default = QPushButton("重置")
        btn_reset_default.setObjectName("btn_secondary_sm")
        btn_reset_default.clicked.connect(self.reset_default_engines)

        btn_row_manage.addWidget(self.btn_add_eng)
        btn_row_manage.addWidget(btn_select_all)
        btn_row_manage.addWidget(btn_deselect_all)
        btn_row_manage.addWidget(btn_reset_default)
        left_layout.addLayout(btn_row_manage)

        main_layout.addWidget(left_panel)

        # ----------------- 中侧：前后缀预设列表 -----------------
        mid_panel = QFrame()
        mid_panel.setObjectName("panel_frame")
        mid_panel.setFixedWidth(230)
        mid_layout = QVBoxLayout(mid_panel)
        mid_layout.setContentsMargins(12, 12, 12, 12)
        mid_layout.setSpacing(10)

        lbl_presets = QLabel("📑 前后缀模版库")
        lbl_presets.setObjectName("lbl_section_title")
        mid_layout.addWidget(lbl_presets)

        self.list_widget = QListWidget()
        self.list_widget.setObjectName("preset_list")
        self.list_widget.currentRowChanged.connect(self.on_item_selected)
        mid_layout.addWidget(self.list_widget)

        btn_box_preset = QHBoxLayout()
        self.btn_new = QPushButton("➕ 新建")
        self.btn_new.setObjectName("btn_secondary")
        self.btn_new.clicked.connect(self.on_new_preset)

        self.btn_delete = QPushButton("🗑 删除")
        self.btn_delete.setObjectName("btn_secondary")
        self.btn_delete.clicked.connect(self.on_delete_preset)

        btn_box_preset.addWidget(self.btn_new)
        btn_box_preset.addWidget(self.btn_delete)
        mid_layout.addLayout(btn_box_preset)

        main_layout.addWidget(mid_panel)

        # ----------------- 右侧：前后缀编辑与预览 -----------------
        right_panel = QFrame()
        right_panel.setObjectName("panel_frame")
        right_layout = QVBoxLayout(right_panel)
        right_layout.setContentsMargins(14, 14, 14, 14)
        right_layout.setSpacing(10)

        name_row = QHBoxLayout()
        lbl_name = QLabel("📌 模版备注:")
        lbl_name.setObjectName("lbl_field_title")
        self.edt_name = QLineEdit()
        self.edt_name.setObjectName("edt_name")
        self.edt_name.textChanged.connect(self.on_name_changed)
        name_row.addWidget(lbl_name)
        name_row.addWidget(self.edt_name)
        right_layout.addLayout(name_row)

        mode_row = QHBoxLayout()
        lbl_mode = QLabel("⚙️ 拼接规则:")
        lbl_mode.setObjectName("lbl_field_title")
        mode_row.addWidget(lbl_mode)

        self.radio_suffix = QRadioButton("[划词文本] 在前, [附加修饰词] 在后")
        self.radio_prefix = QRadioButton("[附加修饰词] 在前, [划词文本] 在后")
        self.radio_suffix.setChecked(True)
        self.btn_group_mode = QButtonGroup(self)
        self.btn_group_mode.addButton(self.radio_suffix)
        self.btn_group_mode.addButton(self.radio_prefix)
        self.radio_suffix.toggled.connect(self.on_mode_changed)
        self.radio_prefix.toggled.connect(self.on_mode_changed)

        mode_row.addWidget(self.radio_suffix)
        mode_row.addWidget(self.radio_prefix)
        mode_row.addStretch()
        right_layout.addLayout(mode_row)

        lbl_hint = QLabel("✨ 输入前后缀文本 (无需占位符)，右侧将自动模拟生成效果:")
        lbl_hint.setObjectName("lbl_hint")
        right_layout.addWidget(lbl_hint)

        splitter = QSplitter(Qt.Orientation.Horizontal if hasattr(Qt, 'Orientation') else Qt.Horizontal)
        splitter.setHandleWidth(8)

        self.txt_editor = QTextEdit()
        self.txt_editor.setObjectName("txt_editor")
        self.txt_editor.setPlaceholderText("例如输入：最新评测 2026")
        self.txt_editor.textChanged.connect(self.on_content_changed)

        self.preview_browser = QTextBrowser()
        self.preview_browser.setObjectName("preview_browser")
        splitter.addWidget(self.txt_editor)
        splitter.addWidget(self.preview_browser)
        splitter.setStretchFactor(0, 1)
        splitter.setStretchFactor(1, 1)
        right_layout.addWidget(splitter, 1)

        self.btn_activate = QPushButton("🚀 设为激活状态并关闭")
        self.btn_activate.setObjectName("btn_activate")
        self.btn_activate.clicked.connect(self.on_activate_and_close)
        right_layout.addWidget(self.btn_activate)

        main_layout.addWidget(right_panel, 1)

    def apply_styles(self):
        self.setStyleSheet("""
        QWidget { font-family: "Microsoft YaHei UI", sans-serif; background-color: #F8F9FA; color: #202124; }
        #panel_frame { background-color: #FFFFFF; border: 1px solid #E5E7EB; border-radius: 8px; }
        #lbl_section_title { font-size: 14px; font-weight: bold; color: #1F2937; }
        #lbl_sub_hint { font-size: 11px; color: #6B7280; line-height: 14px; }
        #engine_scroll { border: 1px solid #E5E7EB; border-radius: 6px; background-color: #FAFAFA; }
        .engine-card { background-color: #FFFFFF; border: 1px solid #E5E7EB; border-radius: 6px; padding: 4px; }
        .engine-card:hover { border-color: #93C5FD; background-color: #F8FAFC; }
        #preset_list { background-color: #FAFAFA; border: 1px solid #E5E7EB; border-radius: 6px; outline: none; padding: 4px; }
        #preset_list::item { height: 36px; padding-left: 10px; border-radius: 4px; margin: 2px; color: #374151; font-size: 12px; }
        #preset_list::item:hover { background-color: #F3F4F6; }
        #preset_list::item:selected { background-color: #EFF6FF; color: #2563EB; font-weight: bold; border-left: 3px solid #2563EB; }
        #lbl_field_title { font-size: 13px; font-weight: 600; color: #374151; }
        #edt_name { background-color: #FFFFFF; border: 1px solid #D1D5DB; border-radius: 6px; padding: 6px 10px; font-size: 13px; }
        #edt_name:focus { border: 1.5px solid #2563EB; }
        QRadioButton { font-size: 12px; color: #374151; spacing: 6px; }
        #lbl_hint { font-size: 12px; color: #D97706; margin: 2px 0; }
        #txt_editor { background-color: #FAFAFA; border: 1px solid #D1D5DB; border-radius: 6px; padding: 8px; font-size: 13px; }
        #preview_browser { background-color: #FAFAFA; border: 1px solid #D1D5DB; border-radius: 6px; padding: 10px; font-size: 13px; }
        #btn_secondary { background-color: #FFFFFF; color: #374151; border: 1px solid #D1D5DB; border-radius: 6px; height: 30px; font-size: 12px; }
        #btn_secondary:hover { background-color: #F3F4F6; }
        #btn_secondary_sm { background-color: #FFFFFF; color: #4B5563; border: 1px solid #E5E7EB; border-radius: 4px; height: 26px; font-size: 11px; padding: 0 6px; }
        #btn_secondary_sm:hover { background-color: #F3F4F6; }
        #btn_activate { background-color: #2563EB; color: #FFFFFF; font-size: 14px; font-weight: bold; border: none; border-radius: 6px; height: 42px; }
        #btn_activate:hover { background-color: #1D4ED8; }
        """)

    def load_config(self):
        if os.path.exists(PATH_CONFIG_JSON):
            try:
                with open(PATH_CONFIG_JSON, "r", encoding="utf-8") as f:
                    data = json.load(f)
                    self.engines = data.get("engines", DEFAULT_ENGINES)
                    self.presets = data.get("presets", DEFAULT_PRESETS)
                    self.active_index = data.get("active_index", 0)
            except Exception:
                self.engines = list(DEFAULT_ENGINES)
                self.presets = list(DEFAULT_PRESETS)
        else:
            self.engines = list(DEFAULT_ENGINES)
            self.presets = list(DEFAULT_PRESETS)

        if not self.engines:
            self.engines = list(DEFAULT_ENGINES)
        if not self.presets:
            self.presets = list(DEFAULT_PRESETS)
        if self.active_index >= len(self.presets):
            self.active_index = 0

    # --- 核心数据安全写入 (双保险：JSON + AHK极速任务清单) ---
    def save_all(self, *args):
        data = {
            "engines": self.engines,
            "active_index": self.active_index,
            "presets": self.presets
        }
        try:
            # 1. 保存完整 JSON
            with open(PATH_CONFIG_JSON, "w", encoding="utf-8") as f:
                json.dump(data, f, ensure_ascii=False, indent=2)
                f.flush()
                os.fsync(f.fileno())

            # 2. 同步导出 AHK 专用精简清单 quick_all_tasks.txt
            tasks_lines = []
            for eng in self.engines:
                if eng.get("enabled", True):
                    mode_flag = "gemini" if eng.get("is_gemini", False) else ("app" if eng.get("app", True) else "web")
                    tasks_lines.append(f"{mode_flag}|{eng.get('url', '')}")

            with open(PATH_TASKS_TXT, "w", encoding="utf-8") as f:
                f.write("\n".join(tasks_lines))
                f.flush()
                os.fsync(f.fileno())
        except Exception as e:
            print(f"Save error: {e}")

    def closeEvent(self, event):
        self.save_all()
        super().closeEvent(event)

    # --- 渲染独立 CheckBox 列表 (彻底杜绝任何 Qt 枚举转换 Bug) ---
    def render_engine_list(self):
        self.is_loading_ui = True
        self.engine_checkboxes = []

        # 清理旧子组件
        while self.scroll_layout.count():
            item = self.scroll_layout.takeAt(0)
            w = item.widget()
            if w:
                w.deleteLater()

        for idx, eng in enumerate(self.engines):
            card = QFrame()
            card.setProperty("class", "engine-card")
            card_layout = QHBoxLayout(card)
            card_layout.setContentsMargins(6, 4, 6, 4)
            card_layout.setSpacing(8)

            # 复选框：直接使用 bool 响应
            chk = QCheckBox()
            chk.setChecked(bool(eng.get("enabled", True)))
            chk.toggled.connect(lambda checked, i=idx: self.on_engine_toggled(i, checked))
            self.engine_checkboxes.append(chk)
            card_layout.addWidget(chk)

            # 图标
            lbl_icon = QLabel()
            lbl_icon.setFixedSize(20, 20)
            icon_file = find_icon_path(eng.get("icon", ""))
            if icon_file:
                pix = QPixmap(icon_file).scaled(20, 20, Qt.AspectRatioMode.KeepAspectRatio if hasattr(Qt, 'AspectRatioMode') else Qt.KeepAspectRatio, Qt.TransformationMode.SmoothTransformation if hasattr(Qt, 'TransformationMode') else Qt.SmoothTransformation)
                lbl_icon.setPixmap(pix)
            else:
                lbl_icon.setText("🔍")
            card_layout.addWidget(lbl_icon)

            # 名称与类型
            lbl_name = QLabel(eng.get("name", "未命名"))
            lbl_name.setStyleSheet("font-size: 12px; font-weight: bold; color: #1E293B;")
            card_layout.addWidget(lbl_name)

            type_text = "[PWA]" if eng.get("app", True) else "[网页]"
            lbl_type = QLabel(type_text)
            lbl_type.setStyleSheet("font-size: 10px; color: #64748B;")
            card_layout.addWidget(lbl_type)

            card_layout.addStretch()

            # 编辑与删除（Gemini 保护不可删除，确保稳定性）
            if not eng.get("is_gemini", False):
                btn_edit = QPushButton("✏️")
                btn_edit.setFixedSize(22, 22)
                btn_edit.setToolTip("编辑此搜索")
                btn_edit.clicked.connect(lambda _, i=idx: self.on_edit_engine(i))
                card_layout.addWidget(btn_edit)

                btn_del = QPushButton("×")
                btn_del.setFixedSize(22, 22)
                btn_del.setToolTip("删除此搜索")
                btn_del.clicked.connect(lambda _, i=idx: self.on_delete_engine(i))
                card_layout.addWidget(btn_del)

            self.scroll_layout.addWidget(card)

        self.scroll_layout.addStretch()
        self.is_loading_ui = False
        self.save_all()

    def on_engine_toggled(self, idx, is_checked):
        if self.is_loading_ui:
            return
        if 0 <= idx < len(self.engines):
            self.engines[idx]["enabled"] = bool(is_checked)
            self.save_all()

    def on_add_engine(self, *args):
        dlg = EngineEditDialog(self)
        if dlg.exec():
            data = dlg.get_data()
            new_eng = {
                "id": f"custom_{len(self.engines) + 1}",
                "name": data["name"],
                "url": data["url"],
                "app": data["app"],
                "icon": data["icon"],
                "enabled": True,
                "is_gemini": False
            }
            # 始终将新添加的项目插入到 Gemini 之前，保持 Gemini 垫后启动
            gemini_idx = next((i for i, x in enumerate(self.engines) if x.get("is_gemini")), -1)
            if gemini_idx != -1:
                self.engines.insert(gemini_idx, new_eng)
            else:
                self.engines.append(new_eng)

            self.render_engine_list()

    def on_edit_engine(self, idx):
        if idx < 0 or idx >= len(self.engines):
            return
        eng = self.engines[idx]
        dlg = EngineEditDialog(self, eng)
        if dlg.exec():
            data = dlg.get_data()
            eng["name"] = data["name"]
            eng["url"] = data["url"]
            eng["app"] = data["app"]
            eng["icon"] = data["icon"]
            self.render_engine_list()

    def on_delete_engine(self, idx):
        if idx < 0 or idx >= len(self.engines):
            return
        eng = self.engines[idx]
        name = eng.get("name", "")
        if QMessageBox.question(self, "确认删除", f"确定删除常用搜索【{name}】吗？") == QMessageBox.StandardButton.Yes:
            self.engines.pop(idx)
            self.render_engine_list()

    def select_all_engines(self, *args):
        self.is_loading_ui = True
        for chk in self.engine_checkboxes:
            chk.setChecked(True)
        for eng in self.engines:
            eng["enabled"] = True
        self.is_loading_ui = False
        self.save_all()

    def deselect_all_engines(self, *args):
        self.is_loading_ui = True
        for chk in self.engine_checkboxes:
            chk.setChecked(False)
        for eng in self.engines:
            eng["enabled"] = False
        self.is_loading_ui = False
        self.save_all()

    def reset_default_engines(self, *args):
        if QMessageBox.question(self, "确认重置", "确定恢复为默认的 10 个常用搜索配置吗？") == QMessageBox.StandardButton.Yes:
            self.engines = json.loads(json.dumps(DEFAULT_ENGINES))
            self.render_engine_list()

    # --- 前后缀模板管理 ---
    def refresh_list(self, select_idx=None):
        self.is_loading_ui = True
        self.list_widget.clear()
        for p in self.presets:
            self.list_widget.addItem(p.get("name", "未命名模版"))
        target = select_idx if select_idx is not None else self.active_index
        if 0 <= target < self.list_widget.count():
            self.list_widget.setCurrentRow(target)
        self.is_loading_ui = False

    def on_item_selected(self, index):
        if self.is_loading_ui or index < 0 or index >= len(self.presets):
            return
        self.is_loading_ui = True
        item = self.presets[index]
        self.edt_name.setText(item.get("name", ""))
        if item.get("mode", "suffix") == "prefix":
            self.radio_prefix.setChecked(True)
        else:
            self.radio_suffix.setChecked(True)
        self.txt_editor.setPlainText(item.get("content", ""))
        self.is_loading_ui = False
        self.update_preview()

    def on_name_changed(self, text):
        if self.is_loading_ui:
            return
        idx = self.list_widget.currentRow()
        if 0 <= idx < len(self.presets):
            self.presets[idx]["name"] = text
            self.list_widget.item(idx).setText(text)
            self.save_all()

    def on_mode_changed(self):
        if self.is_loading_ui:
            return
        idx = self.list_widget.currentRow()
        if 0 <= idx < len(self.presets):
            self.presets[idx]["mode"] = "prefix" if self.radio_prefix.isChecked() else "suffix"
            self.save_all()
            self.update_preview()

    def on_content_changed(self):
        if self.is_loading_ui:
            return
        idx = self.list_widget.currentRow()
        if 0 <= idx < len(self.presets):
            self.presets[idx]["content"] = self.txt_editor.toPlainText()
            self.save_all()
            self.update_preview()

    def update_preview(self):
        raw = self.txt_editor.toPlainText().strip()
        placeholder = "... (划选的关键词) ..."
        if self.radio_suffix.isChecked():
            preview_md = f"**{placeholder}** {raw}" if raw else f"**{placeholder}**"
        else:
            preview_md = f"{raw} **{placeholder}**" if raw else f"**{placeholder}**"
        self.preview_browser.setMarkdown(preview_md)

    def on_new_preset(self, *args):
        new_item = {"name": f"新前后缀规则 {len(self.presets) + 1}", "mode": "suffix", "content": ""}
        self.presets.append(new_item)
        self.refresh_list(select_idx=len(self.presets) - 1)
        self.edt_name.setFocus()
        self.edt_name.selectAll()
        self.save_all()

    def on_delete_preset(self, *args):
        if len(self.presets) <= 1:
            QMessageBox.warning(self, "提示", "至少保留一个模版！")
            return
        idx = self.list_widget.currentRow()
        name = self.presets[idx].get("name", "")
        if QMessageBox.question(self, "确认删除", f"确定删除【{name}】吗？") == QMessageBox.StandardButton.Yes:
            self.presets.pop(idx)
            self.active_index = max(0, min(self.active_index, len(self.presets) - 1))
            self.refresh_list(select_idx=max(0, idx - 1))
            self.save_all()

    def on_activate_and_close(self, *args):
        idx = self.list_widget.currentRow()
        if idx >= 0 and idx < len(self.presets):
            self.active_index = idx

        self.save_all()

        current = self.presets[self.active_index]
        mode = current.get("mode", "suffix")
        content = current.get("content", "").strip()

        if mode == "suffix":
            final_tpl = f"{{text}} {content}" if content else "{text}"
        else:
            final_tpl = f"{content} {{text}}" if content else "{text}"

        try:
            with open(PATH_ACTIVE_PROMPT, "w", encoding="utf-8") as f:
                f.write(final_tpl.strip())
            with open(PATH_TRIGGER_FLAG, "w", encoding="utf-8") as f:
                f.write("1")
        except Exception as e:
            QMessageBox.critical(self, "错误", f"保存 active_prompt.txt 失败:\n{e}")
            return
        self.close()

if __name__ == "__main__":
    app = QApplication(sys.argv)
    win = QuickAllPromptManager()
    win.refresh_list()
    win.show()
    sys.exit(app.exec() if hasattr(app, 'exec') else app.exec_())