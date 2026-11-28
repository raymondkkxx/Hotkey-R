import os
import re
import shutil
import sys
import tempfile
from datetime import datetime


class VocabManager:
    """Manage word, sentence, and contextual vocabulary notebooks."""

    def __init__(self, base_dir: str, data_dir: str):
        self.base_dir = base_dir
        self.data_dir = data_dir
        os.makedirs(self.data_dir, exist_ok=True)

        self.word_book_file = os.path.join(self.data_dir, "words.txt")
        self.sentence_book_file = os.path.join(self.data_dir, "sentences.txt")
        self.original_book_file = os.path.join(self.data_dir, "vocabulary_in_context.txt")
        self.record_flag_file = os.path.join(
            os.environ.get("TEMP", tempfile.gettempdir()),
            "ahk_vocab_en_record.flag",
        )
        self.pending_record_word = ""

        self._migrate_legacy_files()

    def _migrate_legacy_files(self):
        """Migrate legacy notebook files from root directory into data/ if present."""
        legacy_map = {
            "words.txt": self.word_book_file,
            "sentences.txt": self.sentence_book_file,
            "vocabulary_in_context.txt": self.original_book_file,
        }
        for filename, target_path in legacy_map.items():
            old_path = os.path.join(self.base_dir, filename)
            if os.path.exists(old_path) and not os.path.exists(target_path):
                try:
                    shutil.move(old_path, target_path)
                except Exception as e:
                    sys.stderr.write(f"Failed to migrate {filename}: {e}\n")

    @staticmethod
    def is_word_entry(text: str) -> bool:
        return len(text.strip().split()) <= 4

    def record_history(self, source_text: str):
        cleaned = source_text.strip()
        if not cleaned:
            return

        target_file = self.word_book_file if self.is_word_entry(cleaned) else self.sentence_book_file
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        record_line = f"[{timestamp}] {cleaned}\n"

        try:
            with open(target_file, "a", encoding="utf-8") as f:
                f.write(record_line)
        except Exception as e:
            sys.stderr.write(f"History logging failed: {e}\n")

    def set_pending_record_word(self, word: str):
        self.pending_record_word = word.strip()
        try:
            with open(self.record_flag_file, "w", encoding="utf-8") as f:
                f.write(self.pending_record_word)
        except Exception as e:
            sys.stderr.write(f"Failed to write record flag: {e}\n")

    def save_original_sentence(self, target_sentence: str) -> tuple[bool, str, str, str]:
        sentence = target_sentence.strip()
        if not sentence:
            return False, "Target sentence is empty.", "", ""

        word = self.pending_record_word.strip()
        if not word and os.path.exists(self.record_flag_file):
            try:
                with open(self.record_flag_file, "r", encoding="utf-8") as f:
                    word = f.read().strip()
            except Exception:
                pass

        if not word:
            return False, "No target word linked. Click 'Context' on translator window first.", "", ""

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
            f"[Target Word]: {word}\n"
            f"[Context]: {highlighted}\n"
            "----------------------------------------------------------------------\n"
        )

        try:
            with open(self.original_book_file, "a", encoding="utf-8") as f:
                f.write(entry)
        except Exception as e:
            return False, f"Failed to write to file: {e}", "", ""

        if os.path.exists(self.record_flag_file):
            try:
                os.remove(self.record_flag_file)
            except Exception:
                pass

        saved_word = word
        self.pending_record_word = ""
        return True, "OK", saved_word, highlighted

    @staticmethod
    def _count_non_empty_lines(file_path: str) -> int:
        if not os.path.exists(file_path):
            return 0
        try:
            with open(file_path, "r", encoding="utf-8", errors="ignore") as f:
                return sum(1 for line in f if line.strip())
        except Exception:
            return 0

    def count_words(self) -> int:
        return self._count_non_empty_lines(self.word_book_file)

    def count_sentences(self) -> int:
        return self._count_non_empty_lines(self.sentence_book_file)

    def count_contexts(self) -> int:
        if not os.path.exists(self.original_book_file):
            return 0
        try:
            with open(self.original_book_file, "r", encoding="utf-8") as f:
                return sum(1 for line in f if line.startswith("[Target Word]:"))
        except Exception:
            return 0