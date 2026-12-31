# -*- coding: utf-8 -*-
import sys
import os
import json
from urllib.parse import quote

try:
    from PyQt6.QtWidgets import (
        QApplication, QMainWindow, QWidget, QHBoxLayout, QVBoxLayout,
        QListWidget, QLabel, QLineEdit, QRadioButton,
        QButtonGroup, QTextEdit, QTextBrowser, QPushButton, QMessageBox,
        QSplitter
    )
    from PyQt6.QtCore import Qt
    from PyQt6.QtGui import QIcon
except ImportError:
    try:
        from PyQt5.QtWidgets import (
            QApplication, QMainWindow, QWidget, QHBoxLayout, QVBoxLayout,
            QListWidget, QLabel, QLineEdit, QRadioButton,
            QButtonGroup, QTextEdit, QTextBrowser, QPushButton, QMessageBox,
            QSplitter
        )
        from PyQt5.QtCore import Qt
        from PyQt5.QtGui import QIcon
    except ImportError:
        from PySide6.QtWidgets import (
            QApplication, QMainWindow, QWidget, QHBoxLayout, QVBoxLayout,
            QListWidget, QLabel, QLineEdit, QRadioButton,
            QButtonGroup, QTextEdit, QTextBrowser, QPushButton, QMessageBox,
            QSplitter
        )
        from PySide6.QtCore import Qt
        from PySide6.QtGui import QIcon

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
PATH_PRESETS_JSON = os.path.join(BASE_DIR, "presets.json")
PATH_ACTIVE_PROMPT = os.path.join(BASE_DIR, "active_prompt.txt")
PATH_TRIGGER_FLAG = os.path.join(BASE_DIR, "trigger_prompt.flag")
PATH_ICON = os.path.normpath(
    os.path.join(BASE_DIR, "..", "..", "..", "..", "Z-Resources", "photo", "google-scholar.png")
)
SCHOLAR_SEARCH_PREFIX = "https://scholar.google.com/scholar?hl=en&as_sdt=0%2C5&q="

DEFAULT_PRESETS = [
    {"name": "PDF全文论文", "mode": "suffix", "content": "filetype:pdf"},
    {"name": "综述论文 (Review/Survey)", "mode": "suffix", "content": "review OR survey"},
    {"name": "arXiv 预印本", "mode": "suffix", "content": "site:arxiv.org"},
    {"name": "IEEE Xplore", "mode": "suffix", "content": "site:ieeexplore.ieee.org"},
    {"name": "ACM 数字图书馆", "mode": "suffix", "content": "site:dl.acm.org"},
    {"name": "Nature / Science 期刊", "mode": "suffix", "content": "(site:nature.com OR site:science.org)"},
    {"name": "仅检索标题 (allintitle)", "mode": "prefix", "content": "allintitle:"},
    {"name": "无后缀常规搜索", "mode": "suffix", "content": ""}
]

DEFAULT_ACTIVE_INDEX = len(DEFAULT_PRESETS) - 1


class GoogleScholarPromptManager(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Google Scholar 学术搜索前后缀管理器")
        if os.path.isfile(PATH_ICON):
            self.setWindowIcon(QIcon(PATH_ICON))
        self.resize(1020, 680)
        self.setMinimumSize(850, 560)
        self.presets = []
        self.active_index = DEFAULT_ACTIVE_INDEX
        self.is_loading_ui = False

        self.load_presets()
        self.setup_ui()
        self.apply_styles()

        if self.presets:
            self.refresh_list(select_idx=self.active_index)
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
        left_layout.setSpacing(12)
        left_panel.setFixedWidth(220)

        lbl_sidebar = QLabel("🎓 学术搜索语法库")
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

        self.radio_prefix = QRadioButton("[前后缀内容] 在前, [划词内容] 在后")
        self.radio_suffix = QRadioButton("[划词内容] 在前, [前后缀内容] 在后")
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

        lbl_hint = QLabel("✨ 直接输入 Google Scholar 修饰语法或前后缀（无需占位符），右侧自动渲染拼接预览与目标链接:")
        lbl_hint.setObjectName("lbl_hint")
        right_layout.addWidget(lbl_hint)

        orient = Qt.Orientation.Horizontal if hasattr(Qt, "Orientation") else Qt.Horizontal
        splitter = QSplitter(orient)
        splitter.setHandleWidth(8)

        self.txt_editor = QTextEdit()
        self.txt_editor.setObjectName("txt_editor")
        self.txt_editor.setPlaceholderText("输入学术搜索修饰符，例如: filetype:pdf 或 site:arxiv.org")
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
        #btn_activate { background-color: #1A73E8; color: #FFFFFF; font-size: 14px; font-weight: bold; border: none; border-radius: 8px; height: 44px; }
        #btn_activate:hover { background-color: #1557B0; }
        """)

    def load_presets(self):
        if os.path.exists(PATH_PRESETS_JSON):
            try:
                with open(PATH_PRESETS_JSON, "r", encoding="utf-8") as f:
                    data = json.load(f)
                    self.presets = data.get("presets", [])
                    self.active_index = data.get("active_index", 0)
            except Exception:
                self.presets = [dict(p) for p in DEFAULT_PRESETS]
                self.active_index = DEFAULT_ACTIVE_INDEX
        else:
            self.presets = [dict(p) for p in DEFAULT_PRESETS]
            self.active_index = DEFAULT_ACTIVE_INDEX
            self.save_presets()

        if not self.presets:
            self.presets = [dict(p) for p in DEFAULT_PRESETS]
            self.active_index = DEFAULT_ACTIVE_INDEX
        if not (0 <= self.active_index < len(self.presets)):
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
        raw = self.txt_editor.toPlainText().strip()
        sample = "写字机"
        placeholder = "... (此处将自动填入你鼠标划选的关键词) ..."
        if self.radio_suffix.isChecked():
            preview_query = f"*{placeholder}* {raw}".strip() if raw else f"*{placeholder}*"
            sample_query = f"{sample} {raw}".strip() if raw else sample
        else:
            preview_query = f"{raw} *{placeholder}*".strip() if raw else f"*{placeholder}*"
            sample_query = f"{raw} {sample}".strip() if raw else sample

        encoded_sample = quote(sample_query, safe="-_.~")
        preview_md = (
            f"**拼接效果：**\n\n{preview_query}\n\n"
            f"---\n\n"
            f"**示例检索词：** `{sample_query}`\n\n"
            f"**生成地址：**\n\n`{SCHOLAR_SEARCH_PREFIX}{encoded_sample}`"
        )
        self.preview_browser.setMarkdown(preview_md)

    def on_new_preset(self):
        new_item = {"name": f"新学术规则 {len(self.presets) + 1}", "mode": "suffix", "content": ""}
        self.presets.append(new_item)
        self.save_presets()
        self.refresh_list(select_idx=len(self.presets) - 1)
        self.edt_name.setFocus()
        self.edt_name.selectAll()

    def on_delete_preset(self):
        if len(self.presets) <= 1:
            QMessageBox.warning(self, "提示", "至少保留一个搜索预设！")
            return
        idx = self.list_widget.currentRow()
        name = self.presets[idx].get("name", "")
        yes_btn = QMessageBox.StandardButton.Yes if hasattr(QMessageBox, "StandardButton") else QMessageBox.Yes
        if QMessageBox.question(self, "确认删除", f"确定删除【{name}】吗？") == yes_btn:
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
    win = GoogleScholarPromptManager()
    win.show()
    sys.exit(app.exec() if hasattr(app, "exec") else app.exec_())