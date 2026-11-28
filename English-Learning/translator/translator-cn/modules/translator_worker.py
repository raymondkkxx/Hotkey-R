# -*- coding: utf-8 -*-
"""
OpenAI 兼容协议流式翻译后台线程 (区分单词/短语模式与长句/段落模式)
"""
from typing import Dict, Any

from PyQt6.QtCore import QThread, pyqtSignal
from openai import OpenAI

from .i18n import tr, normalize_lang, DEFAULT_WORD_PROMPT_ZH, DEFAULT_SENTENCE_PROMPT_ZH


class TranslatorThread(QThread):
    chunk_signal = pyqtSignal(str)
    error_signal = pyqtSignal(str)

    def __init__(self, text: str, config: Dict[str, Any]):
        super().__init__()
        self.text = text
        self.config = config
        self.is_cancelled = False

    def cancel(self):
        self.is_cancelled = True

    def run(self):
        lang = normalize_lang(self.config.get("ui_lang", "zh_CN"))
        api_key = str(self.config.get("api_key", "")).strip()
        if not api_key:
            self.error_signal.emit(tr("err_missing_key", lang))
            return

        base_url = str(self.config.get("base_url", "https://api.deepseek.com")).strip() or "https://api.deepseek.com"
        model = str(self.config.get("model", "deepseek-chat")).strip() or "deepseek-chat"

        client = OpenAI(api_key=api_key, base_url=base_url)
        word_count = len(self.text.strip().split())
        is_word = word_count <= 3

        system_prompt = (
            self.config.get("word_prompt", DEFAULT_WORD_PROMPT_ZH)
            if is_word
            else self.config.get("sentence_prompt", DEFAULT_SENTENCE_PROMPT_ZH)
        )

        try:
            response = client.chat.completions.create(
                model=model,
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
        except Exception as exc:
            if not self.is_cancelled:
                self.error_signal.emit(tr("err_translate", lang, err=exc))