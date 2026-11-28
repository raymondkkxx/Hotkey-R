# -*- coding: utf-8 -*-
import sys
import os
import json

try:
    from PyQt6.QtWidgets import (
        QApplication, QMainWindow, QWidget, QHBoxLayout, QVBoxLayout,
        QListWidget, QLabel, QLineEdit, QRadioButton,
        QButtonGroup, QTextEdit, QTextBrowser, QPushButton, QMessageBox,
        QSplitter, QDialog
    )
    from PyQt6.QtCore import Qt
except ImportError:
    try:
        from PyQt5.QtWidgets import (
            QApplication, QMainWindow, QWidget, QHBoxLayout, QVBoxLayout,
            QListWidget, QLabel, QLineEdit, QRadioButton,
            QButtonGroup, QTextEdit, QTextBrowser, QPushButton, QMessageBox,
            QSplitter, QDialog
        )
        from PyQt5.QtCore import Qt
    except ImportError:
        from PySide6.QtWidgets import (
            QApplication, QMainWindow, QWidget, QHBoxLayout, QVBoxLayout,
            QListWidget, QLabel, QLineEdit, QRadioButton,
            QButtonGroup, QTextEdit, QTextBrowser, QPushButton, QMessageBox,
            QSplitter, QDialog
        )
        from PySide6.QtCore import Qt

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
PATH_PRESETS_JSON = os.path.join(BASE_DIR, "presets.json")
PATH_ACTIVE_PROMPT = os.path.join(BASE_DIR, "active_prompt.txt")
PATH_HISTORY_LOG = os.path.join(BASE_DIR, "prompt_history.txt")
PATH_TRIGGER_FLAG = os.path.join(BASE_DIR, "trigger_prompt.flag")

# 内置预设内容
DEFAULT_PRESETS = [
    {
        "name": "查词",
        "mode": "suffix",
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
        "name": "代码重构与审查",
        "mode": "prefix",
        "content": "请对以下代码进行深度 Code Review，指出潜在 Bug、性能瓶颈，并重构为符合工程最佳实践的高性能代码：\n"
    },
    {
        "name": "中文地道润色",
        "mode": "prefix",
        "content": "请将以下文本润色为地道、精炼、自然的中文表达，彻底去除机器翻译腔，保持专业语气：\n"
    }
]

class HistoryDialog(QDialog):
    """提问历史记录查看窗口"""
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setWindowTitle("📜 提问历史记录")
        self.resize(760, 540)
        layout = QVBoxLayout(self)
        layout.setContentsMargins(14, 14, 14, 14)
        layout.setSpacing(10)

        self.browser = QTextBrowser()
        self.browser.setObjectName("history_browser")
        self.browser.setStyleSheet("""
            QTextBrowser {
                background-color: #FFFFFF;
                border: 1px solid #D1D5DB;
                border-radius: 8px;
                padding: 10px;
                font-family: Consolas, 'Microsoft YaHei UI', monospace;
                font-size: 13px;
                line-height: 1.5;
            }
        """)
        layout.addWidget(self.browser)

        self.load_history_content()

        btn_row = QHBoxLayout()
        self.btn_clear = QPushButton("🗑 清空记录")
        self.btn_clear.setObjectName("btn_secondary")
        self.btn_clear.clicked.connect(self.on_clear_history)

        self.btn_close = QPushButton("关闭")
        self.btn_close.setObjectName("btn_secondary")
        self.btn_close.clicked.connect(self.close)

        btn_row.addWidget(self.btn_clear)
        btn_row.addStretch()
        btn_row.addWidget(self.btn_close)
        layout.addLayout(btn_row)

    def load_history_content(self):
        if os.path.exists(PATH_HISTORY_LOG):
            try:
                with open(PATH_HISTORY_LOG, "r", encoding="utf-8") as f:
                    content = f.read()
                self.browser.setPlainText(content if content.strip() else "暂无提问历史记录。")
                self.browser.moveCursor(self.browser.textCursor().MoveOperation.End)
            except Exception as e:
                self.browser.setPlainText(f"读取历史记录失败: {e}")
        else:
            self.browser.setPlainText("暂无提问历史记录。")

    def on_clear_history(self):
        if QMessageBox.question(self, "确认清空", "确定清空全部提问历史吗？") == QMessageBox.StandardButton.Yes:
            try:
                with open(PATH_HISTORY_LOG, "w", encoding="utf-8") as f:
                    f.write("")
                self.browser.setPlainText("暂无提问历史记录。")
            except Exception as e:
                QMessageBox.warning(self, "错误", f"清空历史失败: {e}")


class GeminiPromptManager(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Gemini 提示词管理器")
        self.resize(1020, 680)
        self.setMinimumSize(850, 560)
        self.presets = []
        self.active_index = 0
        self.is_loading_ui = False

        self.load_presets()
        self.setup_ui()
        self.apply_styles()

        if self.presets:
            self.list_widget.setCurrentRow(self.active_index)
            self.on_item_selected(self.active_index)

    def setup_ui(self):
        central_widget = QWidget(self)
        self.setCentralWidget(central_widget)
        main_layout = QHBoxLayout(central_widget)
        main_layout.setContentsMargins(16, 16, 16, 16)
        main_layout.setSpacing(16)

        left_panel = QWidget()
        left_layout = QVBoxLayout(left_panel)
        left_layout.setContentsMargins(0, 0, 0, 0)
        left_layout.setSpacing(10)
        left_panel.setFixedWidth(210)

        lbl_sidebar = QLabel("💡 提示词库")
        lbl_sidebar.setObjectName("lbl_sidebar_title")
        left_layout.addWidget(lbl_sidebar)

        self.list_widget = QListWidget()
        self.list_widget.setObjectName("preset_list")
        self.list_widget.currentRowChanged.connect(self.on_item_selected)
        left_layout.addWidget(self.list_widget)

        btn_box = QHBoxLayout()
        self.btn_new = QPushButton("➕ 新建")
        self.btn_new.setObjectName("btn_secondary")
        self.btn_new.clicked.connect(self.on_new_preset)

        self.btn_delete = QPushButton("🗑 删除")
        self.btn_delete.setObjectName("btn_secondary")
        self.btn_delete.clicked.connect(self.on_delete_preset)

        btn_box.addWidget(self.btn_new)
        btn_box.addWidget(self.btn_delete)
        left_layout.addLayout(btn_box)

        # 提问记录查看面板入口
        self.btn_history = QPushButton("📜 提问历史")
        self.btn_history.setObjectName("btn_secondary")
        self.btn_history.clicked.connect(self.on_open_history)
        left_layout.addWidget(self.btn_history)

        main_layout.addWidget(left_panel)

        right_panel = QWidget()
        right_layout = QVBoxLayout(right_panel)
        right_layout.setContentsMargins(0, 0, 0, 0)
        right_layout.setSpacing(10)

        name_row = QHBoxLayout()
        lbl_name = QLabel("📌 备注名:")
        lbl_name.setObjectName("lbl_field_title")
        self.edt_name = QLineEdit()
        self.edt_name.setObjectName("edt_name")
        self.edt_name.textChanged.connect(self.on_name_changed)
        name_row.addWidget(lbl_name)
        name_row.addWidget(self.edt_name)
        right_layout.addLayout(name_row)

        mode_row = QHBoxLayout()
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

        lbl_hint = QLabel("✨ 直接输入提示词内容（无需任何占位符），右侧自动渲染预览:")
        lbl_hint.setObjectName("lbl_hint")
        right_layout.addWidget(lbl_hint)

        splitter = QSplitter(Qt.Orientation.Horizontal if hasattr(Qt, 'Orientation') else Qt.Horizontal)
        splitter.setHandleWidth(8)

        self.txt_editor = QTextEdit()
        self.txt_editor.setObjectName("txt_editor")
        self.txt_editor.setPlaceholderText("在此直接输入 Gemini 提示词正文...")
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
        #lbl_sidebar_title { font-size: 15px; font-weight: bold; color: #1F2937; padding-left: 4px; }
        #preset_list { background-color: #FFFFFF; border: 1px solid #E5E7EB; border-radius: 8px; outline: none; padding: 6px; }
        #preset_list::item { height: 38px; padding-left: 14px; border-radius: 6px; margin: 2px; color: #374151; font-size: 13px; }
        #preset_list::item:hover { background-color: #F1F5F9; }
        #preset_list::item:selected { background-color: #E8F0FE; color: #1A73E8; font-weight: bold; border-left: 4px solid #1A73E8; }
        #lbl_field_title { font-size: 13px; font-weight: 600; color: #374151; }
        #edt_name { background-color: #FFFFFF; border: 1px solid #D1D5DB; border-radius: 6px; padding: 6px 12px; font-size: 13px; }
        #edt_name:focus { border: 1.5px solid #1A73E8; }
        QRadioButton { font-size: 13px; color: #374151; spacing: 6px; }
        #lbl_hint { font-size: 12px; color: #D97706; margin: 2px 0; }
        #txt_editor { background-color: #FFFFFF; border: 1px solid #D1D5DB; border-radius: 8px; padding: 8px; font-size: 13px; }
        #preview_browser { background-color: #FFFFFF; border: 1px solid #D1D5DB; border-radius: 8px; padding: 12px; font-size: 13px; }
        #btn_secondary { background-color: #FFFFFF; color: #374151; border: 1px solid #D1D5DB; border-radius: 6px; height: 32px; font-size: 13px; }
        #btn_secondary:hover { background-color: #F3F4F6; }
        #btn_activate { background-color: #3B82F6; color: #FFFFFF; font-size: 14px; font-weight: bold; border: none; border-radius: 8px; height: 44px; }
        #btn_activate:hover { background-color: #2563EB; }
        """)

    def load_presets(self):
        if os.path.exists(PATH_PRESETS_JSON):
            try:
                with open(PATH_PRESETS_JSON, "r", encoding="utf-8") as f:
                    data = json.load(f)
                    self.presets = data.get("presets", [])
                    self.active_index = data.get("active_index", 0)
            except Exception:
                self.presets = list(DEFAULT_PRESETS)
        else:
            self.presets = list(DEFAULT_PRESETS)
            self.save_presets()

        if not self.presets:
            self.presets = list(DEFAULT_PRESETS)
        if self.active_index >= len(self.presets):
            self.active_index = 0

    def save_presets(self):
        data = {"active_index": self.active_index, "presets": self.presets}
        try:
            with open(PATH_PRESETS_JSON, "w", encoding="utf-8") as f:
                json.dump(data, f, ensure_ascii=False, indent=2)
        except Exception as e:
            print(f"Error saving: {e}")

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
        raw = self.txt_editor.toPlainText()
        placeholder = "... (此处将自动填入你鼠标划选的文本或代码) ...\n\n"
        if self.radio_suffix.isChecked():
            preview_md = f"*{placeholder}*\n\n{raw}"
        else:
            preview_md = f"{raw}\n\n*{placeholder}*"
        self.preview_browser.setMarkdown(preview_md)

    def on_new_preset(self):
        new_item = {"name": f"新提示词 {len(self.presets) + 1}", "mode": "suffix", "content": ""}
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
        if QMessageBox.question(self, "确认删除", f"确定删除【{name}】吗？") == QMessageBox.StandardButton.Yes:
            self.presets.pop(idx)
            self.active_index = max(0, min(self.active_index, len(self.presets) - 1))
            self.save_presets()
            self.refresh_list(select_idx=max(0, idx - 1))

    def on_open_history(self):
        dlg = HistoryDialog(self)
        dlg.exec()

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

        # 生成适用于 AI 多行 Markdown 提示词的标准格式
        if mode == "suffix":
            final_tpl = f"{{text}}\n\n{content}" if "\n" in content else (f"{{text}} {content}" if content else "{text}")
        else:
            final_tpl = f"{content}\n\n{{text}}" if "\n" in content else (f"{content} {{text}}" if content else "{text}")

        try:
            with open(PATH_ACTIVE_PROMPT, "w", encoding="utf-8") as f:
                f.write(final_tpl.strip())
        except Exception as e:
            QMessageBox.critical(self, "错误", f"保存 active_prompt.txt 失败:\n{e}")
            return

        # 写入触发旗语：通知 AHK 立即使用当前剪贴板内容触发一次提问
        try:
            with open(PATH_TRIGGER_FLAG, "w", encoding="utf-8") as f:
                f.write("1")
        except Exception as e:
            print(f"写入触发旗语失败: {e}")

        self.close()

if __name__ == "__main__":
    app = QApplication(sys.argv)
    win = GeminiPromptManager()
    win.refresh_list()
    win.show()
    sys.exit(app.exec() if hasattr(app, 'exec') else app.exec_())