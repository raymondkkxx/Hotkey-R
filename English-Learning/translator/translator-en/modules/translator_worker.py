from PyQt6.QtCore import QThread, pyqtSignal
from openai import OpenAI

from modules.i18n import tr


class DeepSeekThread(QThread):
    """Stream English-to-English explanations from DeepSeek API."""

    chunk_signal = pyqtSignal(str)
    error_signal = pyqtSignal(str)

    def __init__(self, text: str, config: dict):
        super().__init__()
        self.text = text
        self.config = config
        self.is_cancelled = False

    def cancel(self):
        self.is_cancelled = True

    def run(self):
        api_key = self.config.get("api_key", "").strip()
        if not api_key:
            self.error_signal.emit(tr("err_no_api_key"))
            return

        client = OpenAI(api_key=api_key, base_url="https://api.deepseek.com")
        word_count = len(self.text.strip().split())
        is_word = word_count <= 4
        system_prompt = self.config["word_prompt"] if is_word else self.config["sentence_prompt"]

        try:
            response = client.chat.completions.create(
                model="deepseek-chat",
                messages=[
                    {"role": "system", "content": system_prompt},
                    {"role": "user", "content": self.text},
                ],
                stream=True,
            )
            accumulated = ""
            for chunk in response:
                if self.is_cancelled:
                    break
                if chunk.choices and len(chunk.choices) > 0:
                    delta = chunk.choices[0].delta.content or ""
                    if delta:
                        accumulated += delta
                        self.chunk_signal.emit(accumulated)
        except Exception as e:
            if not self.is_cancelled:
                self.error_signal.emit(tr("err_query", err=str(e)))