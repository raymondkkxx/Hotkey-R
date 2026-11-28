# -*- coding: utf-8 -*-
import sys
import os
import json
import webbrowser
import urllib.parse

try:
    from PyQt6.QtWidgets import (
        QApplication, QMainWindow, QWidget, QHBoxLayout, QVBoxLayout,
        QListWidget, QLabel, QLineEdit, QRadioButton,
        QButtonGroup, QTextEdit, QTextBrowser, QPushButton, QMessageBox,
        QSplitter
    )
    from PyQt6.QtCore import Qt
except ImportError:
    try:
        from PyQt5.QtWidgets import (
            QApplication, QMainWindow, QWidget, QHBoxLayout, QVBoxLayout,
            QListWidget, QLabel, QLineEdit, QRadioButton,
            QButtonGroup, QTextEdit, QTextBrowser, QPushButton, QMessageBox,
            QSplitter
        )
        from PyQt5.QtCore import Qt
    except ImportError:
        from PySide6.QtWidgets import (
            QApplication, QMainWindow, QWidget, QHBoxLayout, QVBoxLayout,
            QListWidget, QLabel, QLineEdit, QRadioButton,
            QButtonGroup, QTextEdit, QTextBrowser, QPushButton, QMessageBox,
            QSplitter
        )
        from PySide6.QtCore import Qt

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
PATH_PRESETS_JSON = os.path.join(BASE_DIR, "presets.json")
PATH_ACTIVE_PROMPT = os.path.join(BASE_DIR, "active_prompt.txt")

# 针对 YouTube 视频生态定制的默认预设词（涵盖实操、深度架构、评测、播客及无后缀模式）
DEFAULT_PRESETS = [
    {"name": "深度教程实操", "mode": "suffix", "content": "tutorial guide step by step walkthrough"},
    {"name": "底层原理剖析", "mode": "suffix", "content": "deep dive explained architecture internally"},
    {"name": "真实评测避坑", "mode": "suffix", "content": "review vs pros and cons comparison"},
    {"name": "访谈与高质量播客", "mode": "suffix", "content": "podcast interview talk"},
    {"name": "高清演示现场", "mode": "suffix", "content": "4K live presentation demo"},
    {"name": "无后缀纯搜", "mode": "suffix", "content": ""}
]

class YouTubePromptManager(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("YouTube 提示词管理器")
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

        # ------------------ 左侧边栏 ------------------
        left_panel = QWidget()
        left_layout = QVBoxLayout(left_panel)
        left_layout.setContentsMargins(0, 0, 0, 0)
        left_layout.setSpacing(12)
        left_panel.setFixedWidth(220)

        lbl_sidebar = QLabel("▶️ YouTube 提示词库")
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
        main_layout.addWidget(left_panel)

        # ------------------ 右侧操作区 ------------------
        right_panel = QWidget()
        right_layout = QVBoxLayout(right_panel)
        right_layout.setContentsMargins(0, 0, 0, 0)
        right_layout.setSpacing(10)

        # 备注名
        name_row = QHBoxLayout()
        lbl_name = QLabel("📌 预设备注:")
        lbl_name.setObjectName("lbl_field_title")
        self.edt_name = QLineEdit()
        self.edt_name.setObjectName("edt_name")
        self.edt_name.textChanged.connect(self.on_name_changed)
        name_row.addWidget(lbl_name)
        name_row.addWidget(self.edt_name)
        right_layout.addLayout(name_row)

        # 排版模式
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

        # 提示文案
        lbl_hint = QLabel("✨ 输入 YouTube 搜索附加词/关键词（无需占位符），右侧实时预览渲染结果:")
        lbl_hint.setObjectName("lbl_hint")
        right_layout.addWidget(lbl_hint)

        # 分割视窗：编辑区 + 预览区
        splitter = QSplitter(Qt.Orientation.Horizontal if hasattr(Qt, 'Orientation') else Qt.Horizontal)
        splitter.setHandleWidth(8)

        self.txt_editor = QTextEdit()
        self.txt_editor.setObjectName("txt_editor")
        self.txt_editor.setPlaceholderText("输入 YouTube 搜索附加词、过滤词或提示词...")
        self.txt_editor.textChanged.connect(self.on_content_changed)

        self.preview_browser = QTextBrowser()
        self.preview_browser.setObjectName("preview_browser")
        splitter.addWidget(self.txt_editor)
        splitter.addWidget(self.preview_browser)
        splitter.setStretchFactor(0, 1)
        splitter.setStretchFactor(1, 1)
        right_layout.addWidget(splitter, 1)

        # 底部应用激活按钮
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
        #preset_list::item:selected { background-color: #FEE2E2; color: #DC2626; font-weight: bold; border-left: 4px solid #DC2626; }
        #lbl_field_title { font-size: 13px; font-weight: 600; color: #374151; }
        #edt_name { background-color: #FFFFFF; border: 1px solid #D1D5DB; border-radius: 6px; padding: 6px 12px; font-size: 13px; }
        #edt_name:focus { border: 1.5px solid #DC2626; }
        QRadioButton { font-size: 13px; color: #374151; spacing: 6px; }
        #lbl_hint { font-size: 12px; color: #D97706; margin: 2px 0; }
        #txt_editor { background-color: #FFFFFF; border: 1px solid #D1D5DB; border-radius: 8px; padding: 8px; font-size: 13px; }
        #preview_browser { background-color: #FFFFFF; border: 1px solid #D1D5DB; border-radius: 8px; padding: 12px; font-size: 13px; }
        #btn_secondary { background-color: #FFFFFF; color: #374151; border: 1px solid #D1D5DB; border-radius: 6px; height: 32px; font-size: 13px; }
        #btn_secondary:hover { background-color: #F3F4F6; }
        #btn_activate { background-color: #DC2626; color: #FFFFFF; font-size: 14px; font-weight: bold; border: none; border-radius: 8px; height: 44px; }
        #btn_activate:hover { background-color: #B91C1C; }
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
        placeholder = "... (此处将自动填入你划选的搜索关键词) ...\n\n"
        if self.radio_suffix.isChecked():
            preview_md = f"*{placeholder}*\n\n{raw}"
        else:
            preview_md = f"{raw}\n\n*{placeholder}*"
        self.preview_browser.setMarkdown(preview_md)

    def on_new_preset(self):
        new_item = {"name": f"新预设 {len(self.presets) + 1}", "mode": "suffix", "content": ""}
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

        # ------------------ 读取剪贴板并立即触发一次 ------------------
        clipboard = QApplication.clipboard()
        clip_text = clipboard.text().strip()

        if clip_text:
            if mode == "suffix":
                combined_text = f"{clip_text} {content}".strip() if content else clip_text
            else:
                combined_text = f"{content} {clip_text}".strip() if content else clip_text

            # 整理为适合搜索栏的单行空格隔开格式
            search_query = " ".join(combined_text.split())

            # 1. 将格式化后的最终搜索词回写到系统剪贴板
            clipboard.setText(search_query)

            # 2. 自动调用默认浏览器发起 YouTube 搜索
            encoded_query = urllib.parse.quote_plus(search_query)
            target_url = f"https://www.youtube.com/results?search_query={encoded_query}"
            webbrowser.open(target_url)

        self.close()

if __name__ == "__main__":
    app = QApplication(sys.argv)
    win = YouTubePromptManager()
    win.refresh_list()
    win.show()
    sys.exit(app.exec() if hasattr(app, 'exec') else app.exec_())