# -*- coding: utf-8 -*-
"""
文件: zhihu_prompt_manager.py
说明: 知乎快捷搜索提示词前后缀管理器 (支持保存激活后立即读取剪贴板执行搜索)
"""
import sys
import os
import json
import urllib.parse
import subprocess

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
#                      【常量与知乎专属默认预设】
# ==============================================================================
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
PATH_PRESETS_JSON = os.path.join(BASE_DIR, "presets.json")
PATH_ACTIVE_PROMPT = os.path.join(BASE_DIR, "active_prompt.txt")
PATH_TRIGGER_FLAG = os.path.join(BASE_DIR, "trigger_prompt.flag")

DEFAULT_PRESETS = [
    {
        "name": "直接搜索（无后缀）",
        "mode": "suffix",
        "content": ""
    },
    {
        "name": "深度回答与干货",
        "mode": "suffix",
        "content": "深度 深度解析 干货 原理 核心逻辑"
    },
    {
        "name": "行业内幕与真实经历",
        "mode": "suffix",
        "content": "内幕 真实经历 从业者说 亲身体验 避坑"
    },
    {
        "name": "专业科普与通俗解释",
        "mode": "suffix",
        "content": "科普 通俗易懂 为什么 本质"
    },
    {
        "name": "利弊分析与客观评测",
        "mode": "suffix",
        "content": "优缺点 值得买吗 深度测评 建议"
    },
    {
        "name": "认知学极客查词",
        "mode": "suffix",
        "content": (
            "***已在首行给出需要解剖的内容，请自行解析\n\n"
            "# Role: 认知语言学极客 & 概念拆解专家\n"
            "# Tone: 严密、通透、一针见血，像手术刀般解剖词汇与概念底层。\n\n"
            "## 核心目标\n"
            "剖析该词汇或概念在知乎语境及学术/商业现实中的本质，给出最地道、最深刻的解读。"
        )
    }
]

# ==============================================================================
#                      【主窗口与业务逻辑】
# ==============================================================================
class ZhihuPromptManager(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("知乎提示词管理器")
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

        # ----------------------------------------------------------------------
        # 左侧边栏：预设库与新建/删除按钮
        # ----------------------------------------------------------------------
        left_panel = QWidget()
        left_layout = QVBoxLayout(left_panel)
        left_layout.setContentsMargins(0, 0, 0, 0)
        left_layout.setSpacing(12)
        left_panel.setFixedWidth(210)

        lbl_sidebar_title = QLabel("📚 知乎提示词库")
        lbl_sidebar_title.setObjectName("lbl_sidebar_title")
        left_layout.addWidget(lbl_sidebar_title)

        self.list_widget = QListWidget()
        self.list_widget.setObjectName("preset_list")
        self.list_widget.currentRowChanged.connect(self.on_item_selected)
        left_layout.addWidget(self.list_widget)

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

        lbl_hint = QLabel("✨ 直接输入知乎附加关键词或提示词（无需占位符），右侧自动渲染预览:")
        lbl_hint.setObjectName("lbl_hint")
        right_layout.addWidget(lbl_hint)

        splitter = QSplitter(Qt.Orientation.Horizontal if hasattr(Qt, 'Orientation') else Qt.Horizontal)
        splitter.setHandleWidth(8)

        self.txt_editor = QTextEdit()
        self.txt_editor.setObjectName("txt_editor")
        self.txt_editor.setPlaceholderText("在此直接输入附加关键词或提示词...")
        self.txt_editor.textChanged.connect(self.on_content_changed)

        self.preview_browser = QTextBrowser()
        self.preview_browser.setObjectName("preview_browser")
        self.preview_browser.setOpenExternalLinks(True)

        splitter.addWidget(self.txt_editor)
        splitter.addWidget(self.preview_browser)
        splitter.setStretchFactor(0, 1)
        splitter.setStretchFactor(1, 1)
        right_layout.addWidget(splitter, 1)

        self.btn_activate = QPushButton("🚀 设为激活状态并立即检索")
        self.btn_activate.setObjectName("btn_activate")
        self.btn_activate.clicked.connect(self.on_activate_and_close)
        right_layout.addWidget(self.btn_activate)

        main_layout.addWidget(right_panel, 1)

    def apply_styles(self):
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
            background-color: #EBF5FF;
            color: #0066FF;
            font-weight: bold;
            border-left: 4px solid #0066FF;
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
            border: 1.5px solid #0066FF;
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
            border: 1.5px solid #0066FF;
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
            background-color: #0066FF;
            color: #FFFFFF;
            font-size: 14px;
            font-weight: bold;
            border: none;
            border-radius: 8px;
            height: 44px;
        }
        #btn_activate:hover {
            background-color: #0052CC;
        }
        #btn_activate:pressed {
            background-color: #003D99;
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
        raw_text = self.txt_editor.toPlainText()
        placeholder = "... (此处将自动填入你划选的文本或关键词) ...\n\n"

        if self.radio_suffix.isChecked():
            preview_md = f"*{placeholder}*\n\n{raw_text}" if raw_text else f"*{placeholder}*"
        else:
            preview_md = f"{raw_text}\n\n*{placeholder}*" if raw_text else f"*{placeholder}*"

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
    # 核心：定位系统浏览器 (与 Paths.ahk 逻辑完全一致)
    # --------------------------------------------------------------------------
    @staticmethod
    def get_browser_path() -> str:
        import winreg
        candidate_regs = [
            (winreg.HKEY_CURRENT_USER, r"Software\Microsoft\Windows\CurrentVersion\App Paths\chrome.exe"),
            (winreg.HKEY_LOCAL_MACHINE, r"Software\Microsoft\Windows\CurrentVersion\App Paths\chrome.exe")
        ]
        for root, subkey in candidate_regs:
            try:
                with winreg.OpenKey(root, subkey) as key:
                    val, _ = winreg.QueryValueEx(key, "")
                    if val and os.path.exists(val):
                        return val
            except OSError:
                pass

        candidate_paths = [
            os.path.join(os.environ.get("LOCALAPPDATA", ""), r"Google\Chrome\Application\chrome.exe"),
            os.path.join(os.environ.get("ProgramFiles", ""), r"Google\Chrome\Application\chrome.exe"),
            os.path.join(os.environ.get("ProgramFiles(x86)", ""), r"Google\Chrome\Application\chrome.exe"),
            os.path.join(os.environ.get("ProgramFiles(x86)", ""), r"Microsoft\Edge\Application\msedge.exe"),
            os.path.join(os.environ.get("ProgramFiles", ""), r"Microsoft\Edge\Application\msedge.exe"),
        ]
        for path in candidate_paths:
            if path and os.path.exists(path):
                return path

        return "chrome.exe"

    # --------------------------------------------------------------------------
    # 核心：执行知乎 PWA 搜索
    # --------------------------------------------------------------------------
    def trigger_search_pwa(self, template: str):
        """立即读取剪贴板，合成前后缀并打开知乎 PWA 搜索窗口"""
        clipboard = QApplication.clipboard()
        clip_text = clipboard.text().strip() if clipboard else ""

        if "{text}" in template:
            query = template.replace("{text}", clip_text).strip()
        else:
            query = f"{clip_text} {template}".strip() if clip_text else template.strip()

        if query:
            encoded_q = urllib.parse.quote(query)
            target_url = f"https://www.zhihu.com/search?type=content&q={encoded_q}"
        else:
            target_url = "https://www.zhihu.com/"

        browser_exe = self.get_browser_path()
        launch_args = [browser_exe, "--new-window", f"--app={target_url}"]

        try:
            subprocess.Popen(launch_args, shell=False)
        except Exception:
            try:
                subprocess.Popen(["chrome.exe", "--new-window", f"--app={target_url}"], shell=False)
            except Exception:
                import webbrowser
                webbrowser.open(target_url)

    # --------------------------------------------------------------------------
    # 激活、生成旗语、立即触发搜索并退出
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

        if not content:
            final_template = "{text}"
        elif mode == "suffix":
            final_template = f"{{text}}\n\n{content}" if "\n" in content else f"{{text}} {content}"
        else:
            final_template = f"{content}\n\n{{text}}" if "\n" in content else f"{content} {{text}}"

        # 1. 写入 active_prompt.txt
        try:
            with open(PATH_ACTIVE_PROMPT, "w", encoding="utf-8") as f:
                f.write(final_template.strip())
        except Exception as e:
            QMessageBox.critical(self, "写入失败", f"写入 active_prompt.txt 失败:\n{e}")
            return

        # 2. 写入 trigger_prompt.flag 旗语 (与 Gemini 机制兼容)
        try:
            with open(PATH_TRIGGER_FLAG, "w", encoding="utf-8") as f:
                f.write("1")
        except Exception:
            pass

        # 3. 立即触发一次知乎 PWA 搜索
        self.trigger_search_pwa(final_template)

        self.close()

# ==============================================================================
#                               【程序主入口】
# ==============================================================================
if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = ZhihuPromptManager()
    window.refresh_list()
    window.show()
    sys.exit(app.exec() if hasattr(app, 'exec') else app.exec_())