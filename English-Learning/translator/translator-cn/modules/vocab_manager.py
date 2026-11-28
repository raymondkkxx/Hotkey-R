# -*- coding: utf-8 -*-
"""
生词本 (words.txt)、句子本 (sentences.txt) 与语境原句词汇本 (vocabulary_in_original_sentence.txt) 管理器
"""
import os
import re
import tempfile
import threading
from datetime import datetime
from pathlib import Path
from typing import Tuple

from .i18n import tr


class VocabManager:
    """管理词汇/句子历史沉淀与 AHK 跨进程原句关联旗语"""

    def __init__(self, service_dir: Path, data_dir: Path):
        self.service_dir = service_dir
        self.data_dir = data_dir
        self._lock = threading.Lock()
        self._pending_record_word: str = ""

        # 若根目录已有历史词库文件则直接沿用，否则统一存放在 data/ 目录下
        self.word_book_file = self._resolve_book_path("words.txt")
        self.sentence_book_file = self._resolve_book_path("sentences.txt")
        self.original_book_file = self._resolve_book_path("vocabulary_in_original_sentence.txt")

        # 保持与 AHK (Z-Config/Settings.ahk -> PATH_RecordFlag) 完全一致的临时旗语路径
        temp_dir = os.environ.get("TEMP", tempfile.gettempdir())
        self.record_flag_file = os.path.join(temp_dir, "ahk_vocab_record.flag")

    def _resolve_book_path(self, filename: str) -> str:
        legacy_path = self.service_dir / filename
        if legacy_path.exists():
            return str(legacy_path)
        return str(self.data_dir / filename)

    def record_lookup(self, source_text: str):
        clean = source_text.strip()
        if not clean:
            return

        is_word = len(clean.split()) <= 3
        target_file = self.word_book_file if is_word else self.sentence_book_file
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        record_line = f"[{timestamp}] {clean}\n"

        with self._lock:
            try:
                os.makedirs(os.path.dirname(target_file), exist_ok=True)
                with open(target_file, "a", encoding="utf-8") as f:
                    f.write(record_line)
            except Exception as exc:
                import sys
                sys.stderr.write(f"记录历史失败: {exc}\n")

    def set_pending_record_word(self, word: str):
        clean = word.strip()
        with self._lock:
            self._pending_record_word = clean
            try:
                with open(self.record_flag_file, "w", encoding="utf-8") as f:
                    f.write(clean)
            except Exception as exc:
                import sys
                sys.stderr.write(f"写入原句标记文件失败: {exc}\n")

    def save_original_sentence(self, target_sentence: str, lang: str = "zh_CN") -> Tuple[bool, str, str, str]:
        sentence = target_sentence.strip()
        if not sentence:
            return False, tr("vocab_empty_sentence", lang), "", ""

        with self._lock:
            word = self._pending_record_word.strip()
            if not word and os.path.exists(self.record_flag_file):
                try:
                    with open(self.record_flag_file, "r", encoding="utf-8") as f:
                        word = f.read().strip()
                except Exception:
                    pass

            if not word:
                return False, tr("vocab_no_pending_word", lang), "", ""

            pattern_word = re.compile(rf"\b({re.escape(word)})\b", re.IGNORECASE)
            if pattern_word.search(sentence):
                highlighted = pattern_word.sub(r"**\1**", sentence)
            else:
                pattern_sub = re.compile(rf"({re.escape(word)})", re.IGNORECASE)
                if pattern_sub.search(sentence):
                    highlighted = pattern_sub.sub(r"**\1**", sentence, count=1)
                else:
                    highlighted = sentence

            timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            entry = (
                "----------------------------------------------------------------------\n"
                f"[{timestamp}]\n"
                f"【词汇短语】: {word}\n"
                f"【语境原句】: {highlighted}\n"
                "----------------------------------------------------------------------\n"
            )

            try:
                os.makedirs(os.path.dirname(self.original_book_file), exist_ok=True)
                with open(self.original_book_file, "a", encoding="utf-8") as f:
                    f.write(entry)
            except Exception as exc:
                return False, tr("vocab_write_fail", lang, err=exc), "", ""

            if os.path.exists(self.record_flag_file):
                try:
                    os.remove(self.record_flag_file)
                except Exception:
                    pass

            saved_word = word
            self._pending_record_word = ""
            return True, "OK", saved_word, highlighted

    def get_counts(self) -> Tuple[int, int, int]:
        return (
            self._count_non_empty_lines(self.word_book_file),
            self._count_non_empty_lines(self.sentence_book_file),
            self._count_original_records(self.original_book_file),
        )

    @staticmethod
    def _count_non_empty_lines(file_path: str) -> int:
        if not os.path.exists(file_path):
            return 0
        try:
            with open(file_path, "r", encoding="utf-8", errors="ignore") as f:
                return sum(1 for line in f if line.strip())
        except Exception:
            return 0

    @staticmethod
    def _count_original_records(file_path: str) -> int:
        if not os.path.exists(file_path):
            return 0
        try:
            with open(file_path, "r", encoding="utf-8", errors="ignore") as f:
                return sum(1 for line in f if line.startswith("【词汇短语】:"))
        except Exception:
            return 0

    @staticmethod
    def open_book_file(file_path: str):
        os.makedirs(os.path.dirname(file_path), exist_ok=True)
        if not os.path.exists(file_path):
            open(file_path, "w", encoding="utf-8").close()
        os.startfile(file_path)