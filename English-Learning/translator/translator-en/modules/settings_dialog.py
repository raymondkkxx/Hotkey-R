from PyQt6.QtWidgets import (
    QDialog,
    QFormLayout,
    QLineEdit,
    QTextEdit,
    QPushButton,
    QMessageBox,
)

from modules.config_manager import ConfigManager
from modules.i18n import tr


class SettingsDialog(QDialog):
    def __init__(self, config_manager: ConfigManager):
        super().__init__()
        self.config_manager = config_manager
        self.config = self.config_manager.load()

        self.setWindowTitle(tr("settings_title"))
        self.setFixedSize(540, 480)
        layout = QFormLayout()

        self.key_input = QLineEdit(self.config.get("api_key", ""))
        self.key_input.setEchoMode(QLineEdit.EchoMode.PasswordEchoOnEdit)
        layout.addRow(tr("settings_api_key"), self.key_input)

        self.word_prompt_input = QTextEdit(self.config.get("word_prompt", ""))
        layout.addRow(tr("settings_word_prompt"), self.word_prompt_input)

        self.sentence_prompt_input = QTextEdit(self.config.get("sentence_prompt", ""))
        layout.addRow(tr("settings_sentence_prompt"), self.sentence_prompt_input)

        save_btn = QPushButton(tr("settings_save_btn"))
        save_btn.clicked.connect(self.save_settings)
        layout.addRow(save_btn)
        self.setLayout(layout)

    def save_settings(self):
        self.config["api_key"] = self.key_input.text().strip()
        self.config["word_prompt"] = self.word_prompt_input.toPlainText().strip()
        self.config["sentence_prompt"] = self.sentence_prompt_input.toPlainText().strip()
        self.config_manager.save(self.config)
        QMessageBox.information(self, tr("settings_saved_title"), tr("settings_saved_msg"))
        self.close()