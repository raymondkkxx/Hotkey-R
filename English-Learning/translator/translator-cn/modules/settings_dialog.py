# -*- coding: utf-8 -*-
"""
PyQt6 设置面板对话框 (支持 API Key、Base URL、Model、双语切换、自动朗读开关与自定义 Prompt)
"""
from typing import Callable, Optional

from PyQt6.QtWidgets import (
    QDialog,
    QFormLayout,
    QLineEdit,
    QTextEdit,
    QPushButton,
    QMessageBox,
    QComboBox,
    QCheckBox,
    QHBoxLayout,
)

from .config_manager import ConfigManager, DEFAULT_CONFIG
from .i18n import (
    tr,
    normalize_lang,
    DEFAULT_WORD_PROMPT_ZH,
    DEFAULT_SENTENCE_PROMPT_ZH,
    DEFAULT_WORD_PROMPT_EN,
    DEFAULT_SENTENCE_PROMPT_EN,
)


class SettingsDialog(QDialog):
    def __init__(self, config_mgr: ConfigManager, on_saved_cb: Optional[Callable[[], None]] = None):
        super().__init__()
        self.config_mgr = config_mgr
        self.on_saved_cb = on_saved_cb
        self.config = self.config_mgr.snapshot
        self.lang = normalize_lang(self.config.get("ui_lang", "zh_CN"))

        self.setWindowTitle(tr("settings_title", self.lang))
        self.setMinimumSize(560, 540)

        layout = QFormLayout()

        self.key_input = QLineEdit(str(self.config.get("api_key", "")))
        self.key_input.setEchoMode(QLineEdit.EchoMode.PasswordEchoOnEdit)
        layout.addRow(tr("lbl_api_key", self.lang), self.key_input)

        self.base_url_input = QLineEdit(str(self.config.get("base_url", DEFAULT_CONFIG["base_url"])))
        layout.addRow(tr("lbl_base_url", self.lang), self.base_url_input)

        self.model_input = QLineEdit(str(self.config.get("model", DEFAULT_CONFIG["model"])))
        layout.addRow(tr("lbl_model", self.lang), self.model_input)

        self.lang_combo = QComboBox()
        self.lang_combo.addItem("简体中文 (zh_CN)", "zh_CN")
        self.lang_combo.addItem("English (en_US)", "en_US")
        idx = self.lang_combo.findData(self.lang)
        if idx >= 0:
            self.lang_combo.setCurrentIndex(idx)
        layout.addRow(tr("lbl_lang", self.lang), self.lang_combo)

        self.auto_kokoro_chk = QCheckBox(tr("chk_auto_kokoro", self.lang))
        self.auto_kokoro_chk.setChecked(bool(self.config.get("auto_kokoro", True)))
        layout.addRow(tr("lbl_auto_kokoro", self.lang), self.auto_kokoro_chk)

        self.word_prompt_input = QTextEdit(str(self.config.get("word_prompt", DEFAULT_WORD_PROMPT_ZH)))
        layout.addRow(tr("lbl_word_prompt", self.lang), self.word_prompt_input)

        self.sentence_prompt_input = QTextEdit(str(self.config.get("sentence_prompt", DEFAULT_SENTENCE_PROMPT_ZH)))
        layout.addRow(tr("lbl_sentence_prompt", self.lang), self.sentence_prompt_input)

        btn_row = QHBoxLayout()
        reset_btn = QPushButton(tr("btn_reset_prompts", self.lang))
        reset_btn.clicked.connect(self.reset_default_prompts)
        btn_row.addWidget(reset_btn)

        save_btn = QPushButton(tr("btn_save_settings", self.lang))
        save_btn.clicked.connect(self.save_settings)
        btn_row.addWidget(save_btn)

        layout.addRow(btn_row)
        self.setLayout(layout)

    def reset_default_prompts(self):
        selected_lang = self.lang_combo.currentData() or self.lang
        if selected_lang == "en_US":
            self.word_prompt_input.setPlainText(DEFAULT_WORD_PROMPT_EN)
            self.sentence_prompt_input.setPlainText(DEFAULT_SENTENCE_PROMPT_EN)
        else:
            self.word_prompt_input.setPlainText(DEFAULT_WORD_PROMPT_ZH)
            self.sentence_prompt_input.setPlainText(DEFAULT_SENTENCE_PROMPT_ZH)

    def save_settings(self):
        selected_lang = self.lang_combo.currentData() or "zh_CN"
        self.config_mgr.save_partial(
            {
                "api_key": self.key_input.text().strip(),
                "base_url": self.base_url_input.text().strip() or DEFAULT_CONFIG["base_url"],
                "model": self.model_input.text().strip() or DEFAULT_CONFIG["model"],
                "ui_lang": selected_lang,
                "auto_kokoro": self.auto_kokoro_chk.isChecked(),
                "word_prompt": self.word_prompt_input.toPlainText().strip(),
                "sentence_prompt": self.sentence_prompt_input.toPlainText().strip(),
            }
        )
        if self.on_saved_cb:
            self.on_saved_cb()
        QMessageBox.information(
            self,
            tr("msg_saved_title", selected_lang),
            tr("msg_saved_desc", selected_lang),
        )
        self.close()