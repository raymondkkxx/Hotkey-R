# -*- coding: utf-8 -*-
import sys
import os
import json

# ==============================================================================
#                      【Qt 框架动态兼容层 (PyQt6 / PyQt5 / PySide6)】
# ==============================================================================
QT_LIB = None
try:
    from PyQt6.QtWidgets import (
        QApplication, QMainWindow, QWidget, QHBoxLayout, QVBoxLayout,
        QListWidget, QListWidgetItem, QLabel, QLineEdit, QRadioButton,
        QButtonGroup, QTextEdit, QTextBrowser, QPushButton, QMessageBox,
        QFrame, QSplitter
    )
    from PyQt6.QtCore import Qt
    from PyQt6.QtGui import QFont, QTextDocument
    QT_LIB = "PyQt6"
except ImportError:
    try:
        from PyQt5.QtWidgets import (
            QApplication, QMainWindow, QWidget, QHBoxLayout, QVBoxLayout,
            QListWidget, QListWidgetItem, QLabel, QLineEdit, QRadioButton,
            QButtonGroup, QTextEdit, QTextBrowser, QPushButton, QMessageBox,
            QFrame, QSplitter
        )
        from PyQt5.QtCore import Qt
        from PyQt5.QtGui import QFont, QTextDocument
        QT_LIB = "PyQt5"
    except ImportError:
        try:
            from PySide6.QtWidgets import (
                QApplication, QMainWindow, QWidget, QHBoxLayout, QVBoxLayout,
                QListWidget, QListWidgetItem, QLabel, QLineEdit, QRadioButton,
                QButtonGroup, QTextEdit, QTextBrowser, QPushButton, QMessageBox,
                QFrame, QSplitter
            )
            from PySide6.QtCore import Qt
            from PySide6.QtGui import QFont, QTextDocument
            QT_LIB = "PySide6"
        except ImportError:
            print("【错误】未检测到 PyQt6 / PyQt5 / PySide6，请运行: pip install PyQt6")
            sys.exit(1)

# ==============================================================================
#                      【常量与默认预设配置】
# ==============================================================================
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
PATH_PRESETS_JSON = os.path.join(BASE_DIR, "presets.json")
PATH_ACTIVE_PROMPT = os.path.join(BASE_DIR, "active_prompt.txt")

# 内置与截图一致的初始预设
DEFAULT_PRESETS = [
    {
        "name": "查词",
        "mode": "suffix",  # suffix: [划词内容] 在前, [提示词] 在后; prefix: [提示词] 在前
        "content": (
            "***已在首行给出需要解剖的内容，请自行解析\n\n"
            "# Role: 认知语言学极客 & 好莱坞顶级编剧\n"
            "# Tone: 冷峻、专业、毫无废话，像解剖刀一样精准剖析词汇，充满戏剧张力与画面感。\n\n"
            "## 核心理念\n"
            "通过“认知语言学”底层逻辑，摒弃传统死记硬背的中译英翻译腔。强制建立【形 - 物理画面 - 抽象语义】的直连神经回路。\n\n"
            "## 触发机制与输入处理\n"
            "1. **直接查词模式**: 用户输入单个或多个英文单词/词组。\n"
            "   - 若用户输入多个词，必须**逐一、分别**生成完整的词汇卡片，绝不可简略或合并。\n"
            "2. **模糊画面反查模式**: 用户输入以“画面：”或“Picture:”开头的描述。\n"
            "   - 响应动作：先输出“🎯 捕捉到你的画面感！契合你描述的最精准的 3 个高级表达是："
        )
    },
    {
        "name": "范文原文提取器",
        "mode": "suffix",
        "content": (
            "请作为高级英语研究员，从以下内容中深度提取核心范文句子与地道句式结构，"
            "逐句剖析其语法逻辑及可在写作中直接迁移的高分表达模板。"
        )
    },
    {
        "name": "表达是否正宗",
        "mode": "suffix",
        "content": (
            "请判断以下英语表达在母语者日常对话及正式语境中是否地道、正宗。\n"
            "如果有中式英语（Chinglish）痕迹，请给出地道的替代说法，并说明两者的细微语境差异（Nuance）。"
        )
    },
    {
        "name": "抖音实操教程",
        "mode": "suffix",
        "content": "教程 实操合集 零基础入门"
    },
    {
        "name": "深度评测与避坑",
        "mode": "suffix",
        "content": "测评 避坑指南 优缺点解析"
    }
]

# ==============================================================================
#                      【主窗口与业务逻辑】
# ==============================================================================
class DouYinPromptManager(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("抖音提示词管理器")
        self.resize(1020, 680)
        self.setMinimumSize(850, 560)
        self.presets = []
        self.active_index = 0
        self.is_loading_ui = False

        self.load_presets()
        self.setup_ui()
        self.apply_styles()
        
        # 初始选中激活项
        if self.presets:
            self.list_widget.setCurrentRow(self.active_index)
            self.on_item_selected(self.active_index)

    def setup_ui(self):
        central_widget = QWidget(self)
        self.setCentralWidget(central_widget)
        main_layout = QHBoxLayout(central_widget)
        main_layout.setContentsMargins(16, 16, 16, 16)
        main_layout.setSpacing(16)

        # ----------------------------------------------------------------------
        # 左侧边栏：预设库与新建/删除按钮
        # ----------------------------------------------------------------------
        left_panel = QWidget()
        left_layout = QVBoxLayout(left_panel)
        left_layout.setContentsMargins(0, 0, 0, 0)
        left_layout.setSpacing(12)
        left_panel.setFixedWidth(210)

        # 标题栏
        lbl_sidebar_title = QLabel("📚 提示词库")
        lbl_sidebar_title.setObjectName("lbl_sidebar_title")
        left_layout.addWidget(lbl_sidebar_title)

        # 预设列表
        self.list_widget = QListWidget()
        self.list_widget.setObjectName("preset_list")
        self.list_widget.currentRowChanged.connect(self.on_item_selected)
        left_layout.addWidget(self.list_widget)

        # 底部按钮组：新建与删除
        btn_layout = QHBoxLayout()
        btn_layout.setSpacing(8)

        self.btn_new = QPushButton("➕ 新建")
        self.btn_new.setObjectName("btn_secondary")
        self.btn_new.clicked.connect(self.on_new_preset)

        self.btn_delete = QPushButton("🗑 删除")
        self.btn_delete.setObjectName("btn_secondary")
        self.btn_delete.clicked.connect(self.on_delete_preset)

        btn_layout.addWidget(self.btn_new)
        btn_layout.addWidget(self.btn_delete)
        left_layout.addLayout(btn_layout)

        main_layout.addWidget(left_panel)

        # ----------------------------------------------------------------------
        # 右侧工作区：编辑、排版模式、实时渲染预览、激活保存
        # ----------------------------------------------------------------------
        right_panel = QWidget()
        right_layout = QVBoxLayout(right_panel)
        right_layout.setContentsMargins(0, 0, 0, 0)
        right_layout.setSpacing(10)

        # 1. 备注名输入行
        name_row = QHBoxLayout()
        name_row.setSpacing(10)
        lbl_name = QLabel("📌 备注名:")
        lbl_name.setObjectName("lbl_field_title")
        self.edt_name = QLineEdit()
        self.edt_name.setObjectName("edt_name")
        self.edt_name.textChanged.connect(self.on_name_changed)
        name_row.addWidget(lbl_name)
        name_row.addWidget(self.edt_name)
        right_layout.addLayout(name_row)

        # 2. 排版模式单选行
        mode_row = QHBoxLayout()
        mode_row.setSpacing(14)
        lbl_mode = QLabel("⚙️ 排版模式:")
        lbl_mode.setObjectName("lbl_field_title")
        mode_row.addWidget(lbl_mode)

        self.radio_prefix = QRadioButton("[提示词] 在前, [划词内容] 在后")
        self.radio_suffix = QRadioButton("[划词内容] 在前, [提示词] 在后")
        self.radio_suffix.setChecked(True)

        self.btn_group_mode = QButtonGroup(self)
        self.btn_group_mode.addButton(self.radio_prefix)
        self.btn_group_mode.addButton(self.radio_suffix)
        self.radio_prefix.toggled.connect(self.on_mode_changed)
        self.radio_suffix.toggled.connect(self.on_mode_changed)

        mode_row.addWidget(self.radio_prefix)
        mode_row.addWidget(self.radio_suffix)
        mode_row.addStretch()
        right_layout.addLayout(mode_row)

        # 3. 辅助说明文字
        lbl_hint = QLabel("✨ 直接输入提示词内容（无需任何占位符），右侧自动渲染预览:")
        lbl_hint.setObjectName("lbl_hint")
        right_layout.addWidget(lbl_hint)

        # 4. 双栏并排：左侧原始内容输入 + 右侧 Markdown 自动渲染
        splitter = QSplitter(Qt.Orientation.Horizontal if hasattr(Qt, 'Orientation') else Qt.Horizontal)
        splitter.setHandleWidth(8)

        # 左输入框
        self.txt_editor = QTextEdit()
        self.txt_editor.setObjectName("txt_editor")
        self.txt_editor.setPlaceholderText("在此直接输入提示词正文内容...")
        self.txt_editor.textChanged.connect(self.on_content_changed)

        # 右渲染预览框
        self.preview_browser = QTextBrowser()
        self.preview_browser.setObjectName("preview_browser")
        self.preview_browser.setOpenExternalLinks(True)

        splitter.addWidget(self.txt_editor)
        splitter.addWidget(self.preview_browser)
        splitter.setStretchFactor(0, 1)
        splitter.setStretchFactor(1, 1)
        right_layout.addWidget(splitter, 1)

        # 5. 底部主行动按钮：设为激活状态并关闭
        self.btn_activate = QPushButton("🚀 设为激活状态并关闭")
        self.btn_activate.setObjectName("btn_activate")
        self.btn_activate.clicked.connect(self.on_activate_and_close)
        right_layout.addWidget(self.btn_activate)

        main_layout.addWidget(right_panel, 1)

    def apply_styles(self):
        """注入高仿截图的现代 Windows 扁平样式"""
        qss = """
        QWidget {
            font-family: "Microsoft YaHei UI", "Segoe UI", sans-serif;
            background-color: #F8F9FA;
            color: #202124;
        }

        #lbl_sidebar_title {
            font-size: 15px;
            font-weight: bold;
            color: #1F2937;
            padding-left: 4px;
        }

        #preset_list {
            background-color: #FFFFFF;
            border: 1px solid #E5E7EB;
            border-radius: 8px;
            outline: none;
            padding: 6px;
        }

        #preset_list::item {
            height: 38px;
            padding-left: 14px;
            border-radius: 6px;
            margin: 2px 2px;
            color: #374151;
            font-size: 13px;
        }

        #preset_list::item:hover {
            background-color: #F1F5F9;
        }

        #preset_list::item:selected {
            background-color: #E8F0FE;
            color: #1A73E8;
            font-weight: bold;
            border-left: 4px solid #1A73E8;
        }

        #lbl_field_title {
            font-size: 13px;
            font-weight: 600;
            color: #374151;
        }

        #edt_name {
            background-color: #FFFFFF;
            border: 1px solid #D1D5DB;
            border-radius: 6px;
            padding: 6px 12px;
            font-size: 13px;
        }
        #edt_name:focus {
            border: 1.5px solid #1A73E8;
        }

        QRadioButton {
            font-size: 13px;
            color: #374151;
            spacing: 6px;
        }

        #lbl_hint {
            font-size: 12px;
            color: #D97706;
            margin-top: 2px;
            margin-bottom: 2px;
        }

        #txt_editor {
            background-color: #FFFFFF;
            border: 1px solid #D1D5DB;
            border-radius: 8px;
            padding: 8px;
            font-size: 13px;
            line-height: 1.4;
        }
        #txt_editor:focus {
            border: 1.5px solid #1A73E8;
        }

        #preview_browser {
            background-color: #FFFFFF;
            border: 1px solid #D1D5DB;
            border-radius: 8px;
            padding: 12px;
            font-size: 13px;
        }

        #btn_secondary {
            background-color: #FFFFFF;
            color: #374151;
            border: 1px solid #D1D5DB;
            border-radius: 6px;
            height: 32px;
            font-size: 13px;
        }
        #btn_secondary:hover {
            background-color: #F3F4F6;
            border-color: #9CA3AF;
        }

        #btn_activate {
            background-color: #3B82F6;
            color: #FFFFFF;
            font-size: 14px;
            font-weight: bold;
            border: none;
            border-radius: 8px;
            height: 44px;
        }
        #btn_activate:hover {
            background-color: #2563EB;
        }
        #btn_activate:pressed {
            background-color: #1D4ED8;
        }
        """
        self.setStyleSheet(qss)

    # --------------------------------------------------------------------------
    # 数据加载与持久化
    # --------------------------------------------------------------------------
    def load_presets(self):
        if os.path.exists(PATH_PRESETS_JSON):
            try:
                with open(PATH_PRESETS_JSON, "r", encoding="utf-8") as f:
                    data = json.load(f)
                    self.presets = data.get("presets", [])
                    self.active_index = data.get("active_index", 0)
            except Exception as e:
                self.presets = list(DEFAULT_PRESETS)
        else:
            self.presets = list(DEFAULT_PRESETS)
            self.save_presets()

        if not self.presets:
            self.presets = list(DEFAULT_PRESETS)

        if self.active_index >= len(self.presets):
            self.active_index = 0

    def save_presets(self):
        data = {
            "active_index": self.active_index,
            "presets": self.presets
        }
        try:
            with open(PATH_PRESETS_JSON, "w", encoding="utf-8") as f:
                json.dump(data, f, ensure_ascii=False, indent=2)
        except Exception as e:
            print(f"保存预设失败: {e}")

    # --------------------------------------------------------------------------
    # 界面数据联动与 Markdown 渲染
    # --------------------------------------------------------------------------
    def refresh_list(self, select_idx=None):
        self.is_loading_ui = True
        self.list_widget.clear()
        for p in self.presets:
            self.list_widget.addItem(p.get("name", "未命名"))

        target = select_idx if select_idx is not None else self.active_index
        if 0 <= target < self.list_widget.count():
            self.list_widget.setCurrentRow(target)
        self.is_loading_ui = False

    def on_item_selected(self, index):
        if self.is_loading_ui or index < 0 or index >= len(self.presets):
            return

        self.is_loading_ui = True
        item_data = self.presets[index]
        self.edt_name.setText(item_data.get("name", ""))

        mode = item_data.get("mode", "suffix")
        if mode == "prefix":
            self.radio_prefix.setChecked(True)
        else:
            self.radio_suffix.setChecked(True)

        self.txt_editor.setPlainText(item_data.get("content", ""))
        self.is_loading_ui = False

        self.update_preview()

    def on_name_changed(self, text):
        if self.is_loading_ui:
            return
        idx = self.list_widget.currentRow()
        if 0 <= idx < len(self.presets):
            self.presets[idx]["name"] = text
            self.list_widget.item(idx).setText(text)
            self.save_presets()

    def on_mode_changed(self):
        if self.is_loading_ui:
            return
        idx = self.list_widget.currentRow()
        if 0 <= idx < len(self.presets):
            self.presets[idx]["mode"] = "prefix" if self.radio_prefix.isChecked() else "suffix"
            self.save_presets()
            self.update_preview()

    def on_content_changed(self):
        if self.is_loading_ui:
            return
        idx = self.list_widget.currentRow()
        if 0 <= idx < len(self.presets):
            self.presets[idx]["content"] = self.txt_editor.toPlainText()
            self.save_presets()
            self.update_preview()

    def update_preview(self):
        """实时组合划词占位符并以 Markdown 渲染展示"""
        raw_text = self.txt_editor.toPlainText()
        placeholder = "... (此处将自动填入你鼠标划选的文本或代码) ...\n\n"

        if self.radio_suffix.isChecked():
            # [划词内容] 在前, [提示词] 在后
            preview_md = f"*{placeholder}*\n\n{raw_text}"
        else:
            # [提示词] 在前, [划词内容] 在后
            preview_md = f"{raw_text}\n\n*{placeholder}*"

        # 使用 Qt 内置 Markdown 引擎渲染
        self.preview_browser.setMarkdown(preview_md)

    def on_new_preset(self):
        new_item = {
            "name": f"新预设 {len(self.presets) + 1}",
            "mode": "suffix",
            "content": ""
        }
        self.presets.append(new_item)
        self.save_presets()
        self.refresh_list(select_idx=len(self.presets) - 1)
        self.edt_name.setFocus()
        self.edt_name.selectAll()

    def on_delete_preset(self):
        if len(self.presets) <= 1:
            QMessageBox.warning(self, "提示", "至少保留一个提示词预设！")
            return

        idx = self.list_widget.currentRow()
        name = self.presets[idx].get("name", "")
        if QMessageBox.question(self, "确认删除", f"确定要删除【{name}】吗？") == QMessageBox.StandardButton.Yes:
            self.presets.pop(idx)
            if self.active_index >= len(self.presets):
                self.active_index = len(self.presets) - 1
            self.save_presets()
            new_idx = max(0, idx - 1)
            self.refresh_list(select_idx=new_idx)

    # --------------------------------------------------------------------------
    # 激活并输出供 AHK / 浏览器调用的 active_prompt.txt
    # --------------------------------------------------------------------------
    def on_activate_and_close(self):
        idx = self.list_widget.currentRow()
        if idx < 0 or idx >= len(self.presets):
            self.close()
            return

        self.active_index = idx
        self.save_presets()

        current = self.presets[idx]
        mode = current.get("mode", "suffix")
        content = current.get("content", "").strip()

        # 生成与 AHK 无缝衔接的 {text} 模板
        if mode == "suffix":
            # 划词在前: 优先根据换行判断是否换行隔开
            if "\n" in content:
                final_template = f"{{text}}\n\n{content}"
            else:
                final_template = f"{{text}} {content}" if content else "{text}"
        else:
            # 提示词在前
            if "\n" in content:
                final_template = f"{content}\n\n{{text}}"
            else:
                final_template = f"{content} {{text}}" if content else "{text}"

        try:
            with open(PATH_ACTIVE_PROMPT, "w", encoding="utf-8") as f:
                f.write(final_template.strip())
        except Exception as e:
            QMessageBox.critical(self, "写入失败", f"写入 active_prompt.txt 失败:\n{e}")
            return

        self.close()

# ==============================================================================
#                               【程序主入口】
# ==============================================================================
if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = DouYinPromptManager()
    window.refresh_list()
    window.show()
    sys.exit(app.exec() if hasattr(app, 'exec') else app.exec_())