# -*- coding: utf-8 -*-
"""
自适应划词翻译悬浮窗 (四象限防遮挡定位、流式渲染、Kokoro TTS 自动单次直读与生词本徽章交互)
"""
import re
from typing import Dict, Any, List, Optional

from PyQt6.QtWidgets import (
    QApplication,
    QWidget,
    QVBoxLayout,
    QLabel,
    QPushButton,
    QMessageBox,
    QGraphicsDropShadowEffect,
    QHBoxLayout,
    QSizePolicy,
    QScrollArea,
    QFrame,
    QToolTip,
)
from PyQt6.QtCore import Qt, QPoint, QTimer, QEvent, QRect
from PyQt6.QtGui import QFont, QColor

from .config_manager import ConfigManager
from .i18n import tr, normalize_lang
from .translator_worker import TranslatorThread
from .tts_engine import SendToKokoroPlayerThread
from .vocab_manager import VocabManager


class TranslatorWindow(QWidget):
    def __init__(
        self,
        text: str,
        config_mgr: ConfigManager,
        config_snapshot: Dict[str, Any],
        vocab_mgr: VocabManager,
        active_windows: List["TranslatorWindow"],
    ):
        super().__init__()
        self.setWindowFlags(
            Qt.WindowType.FramelessWindowHint
            | Qt.WindowType.WindowStaysOnTopHint
            | Qt.WindowType.Tool
        )
        self.setAttribute(Qt.WidgetAttribute.WA_TranslucentBackground)

        self.config_mgr = config_mgr
        self.config = config_snapshot
        self.lang = normalize_lang(self.config.get("ui_lang", "zh_CN"))
        self.vocab_mgr = vocab_mgr
        self.active_windows = active_windows
        self.source_text = text.strip()

        self._is_tracking = False
        self._start_pos = QPoint()
        self._user_moved = False
        self._anchor_pos = QPoint()
        self._flip_x = False
        self._flip_y = False
        self.is_pinned = False
        self._auto_kokoro_triggered = False
        self.send_thread: Optional[SendToKokoroPlayerThread] = None

        self.vocab_mgr.record_lookup(self.source_text)
        self.init_ui()
        self.update_book_badges()
        self.start_translation()

        # 划词弹窗后自动触发一次后台 Kokoro 朗读
        if self.config.get("auto_kokoro", True) and re.search(r"[a-zA-Z]", self.source_text):
            QTimer.singleShot(150, self._trigger_auto_kokoro_once)

    def _trigger_auto_kokoro_once(self):
        if self._auto_kokoro_triggered:
            return
        self._auto_kokoro_triggered = True
        self.send_to_kokoro_player()

    def auto_position(self, cursor_pos: QPoint):
        self._anchor_pos = cursor_pos
        self.adjustSize()

        screen = QApplication.screenAt(cursor_pos) or QApplication.primaryScreen()
        if not screen:
            self.move(cursor_pos.x() + 15, cursor_pos.y() + 15)
            return

        avail = screen.availableGeometry()
        avail_x, avail_y = avail.x(), avail.y()
        avail_right = avail_x + avail.width()
        avail_bottom = avail_y + avail.height()

        geo = self.frameGeometry()
        win_w = geo.width()
        win_h = geo.height()

        offset_x = 15
        offset_y = 15
        margin = 12

        cx = cursor_pos.x()
        if cx + offset_x + win_w > avail_right - margin:
            target_x = cx - offset_x - win_w
            self._flip_x = True
        else:
            target_x = cx + offset_x
            self._flip_x = False

        cy = cursor_pos.y()
        if cy + offset_y + win_h > avail_bottom - margin:
            target_y = cy - offset_y - win_h
            self._flip_y = True
        else:
            target_y = cy + offset_y
            self._flip_y = False

        target_x = max(avail_x + margin, min(target_x, avail_right - margin - win_w))
        target_y = max(avail_y + margin, min(target_y, avail_bottom - margin - win_h))

        self.move(int(target_x), int(target_y))

    def ensure_within_screen(self):
        screen = (
            QApplication.screenAt(self.geometry().center())
            or QApplication.screenAt(self._anchor_pos)
            or QApplication.primaryScreen()
        )
        if not screen:
            return

        avail = screen.availableGeometry()
        avail_x, avail_y = avail.x(), avail.y()
        avail_right = avail_x + avail.width()
        avail_bottom = avail_y + avail.height()

        geo = self.frameGeometry()
        cur_w, cur_h = geo.width(), geo.height()
        margin = 12
        offset_x = 15
        offset_y = 15

        curr_x = self.x()
        curr_y = self.y()

        if not self._user_moved:
            if self._flip_y:
                curr_y = self._anchor_pos.y() - offset_y - cur_h
            if self._flip_x:
                curr_x = self._anchor_pos.x() - offset_x - cur_w

        if curr_y + cur_h > avail_bottom - margin:
            curr_y = avail_bottom - margin - cur_h
        if curr_y < avail_y + margin:
            curr_y = avail_y + margin

        if curr_x + cur_w > avail_right - margin:
            curr_x = avail_right - margin - cur_w
        if curr_x < avail_x + margin:
            curr_x = avail_x + margin

        if curr_x != self.x() or curr_y != self.y():
            self.move(int(curr_x), int(curr_y))

    def update_book_badges(self):
        w_count, s_count, o_count = self.vocab_mgr.get_counts()
        self.word_badge.setText(str(w_count))
        self.sentence_badge.setText(str(s_count))
        self.orig_badge.setText(str(o_count))

    def init_ui(self):
        self.main_layout = QVBoxLayout(self)
        self.main_layout.setContentsMargins(15, 15, 15, 15)

        self.container = QWidget()
        self.container.setStyleSheet(
            """
            QWidget#MainContainer {
                background-color: #FFFFFF;
                border-radius: 12px;
            }
            QPushButton {
                background: transparent;
                border: none;
                border-radius: 4px;
                color: #888888;
                font-weight: bold;
                font-size: 12px;
                padding: 4px 6px;
            }
            QPushButton:hover { background-color: #EEEEEE; color: #333333; }
            """
        )
        self.container.setObjectName("MainContainer")

        shadow = QGraphicsDropShadowEffect()
        shadow.setBlurRadius(20)
        shadow.setColor(QColor(0, 0, 0, 40))
        shadow.setOffset(0, 4)
        self.container.setGraphicsEffect(shadow)

        container_layout = QVBoxLayout(self.container)
        container_layout.setContentsMargins(18, 16, 18, 18)
        container_layout.setSpacing(10)

        word_count = len(self.source_text.strip().split())
        is_word = word_count <= 3

        self.source_label = QLabel(self.source_text)
        self.source_label.setWordWrap(True)
        self.source_label.setTextInteractionFlags(Qt.TextInteractionFlag.TextSelectableByMouse)

        source_font = QFont("Microsoft YaHei")
        if is_word:
            source_font.setPointSize(12)
            source_font.setBold(True)
            self.source_label.setStyleSheet("color: #1a1a1a; line-height: 1.45;")
        else:
            source_font.setPointSizeF(9.5)
            source_font.setBold(False)
            self.source_label.setStyleSheet("color: #2b2b2b; line-height: 1.45;")
        self.source_label.setFont(source_font)

        self.kokoro_btn = QPushButton("Kokoro")
        self.kokoro_btn.setToolTip(tr("tip_kokoro", self.lang))
        self.kokoro_btn.clicked.connect(self.send_to_kokoro_player)

        self.record_btn = QPushButton("Original")
        self.record_btn.setToolTip(tr("tip_original", self.lang))
        self.record_btn.setStyleSheet("color: #0288D1; font-weight: bold; padding: 4px 6px;")
        self.record_btn.clicked.connect(self.enable_record_original)

        word_container = self._build_badge_button(
            badge_attr="word_badge",
            btn_attr="word_btn",
            label="W",
            tooltip=tr("tip_word_book", self.lang),
            callback=lambda: self.vocab_mgr.open_book_file(self.vocab_mgr.word_book_file),
        )
        sentence_container = self._build_badge_button(
            badge_attr="sentence_badge",
            btn_attr="sentence_btn",
            label="S",
            tooltip=tr("tip_sentence_book", self.lang),
            callback=lambda: self.vocab_mgr.open_book_file(self.vocab_mgr.sentence_book_file),
        )
        orig_container = self._build_badge_button(
            badge_attr="orig_badge",
            btn_attr="orig_btn",
            label="O",
            tooltip=tr("tip_original_book", self.lang),
            callback=lambda: self.vocab_mgr.open_book_file(self.vocab_mgr.original_book_file),
        )

        self.pin_btn = QPushButton("📌")
        self.pin_btn.setToolTip(tr("tip_pin", self.lang))
        self.pin_btn.clicked.connect(self.toggle_pin)

        self.copy_btn = QPushButton("📋")
        self.copy_btn.setToolTip(tr("tip_copy", self.lang))
        self.copy_btn.clicked.connect(self.copy_result)

        self.close_btn = QPushButton("✕")
        self.close_btn.setToolTip(tr("tip_close", self.lang))
        self.close_btn.clicked.connect(self.close_window)

        if is_word:
            header_layout = QHBoxLayout()
            header_layout.setContentsMargins(0, 0, 0, 0)
            header_layout.setSpacing(4)
            header_layout.setAlignment(Qt.AlignmentFlag.AlignVCenter)
            self.source_label.setSizePolicy(
                QSizePolicy.Policy.MinimumExpanding, QSizePolicy.Policy.Minimum
            )

            header_layout.addWidget(self.source_label)
            header_layout.addStretch()
            header_layout.addWidget(self.kokoro_btn)
            header_layout.addWidget(self.record_btn)
            header_layout.addWidget(word_container)
            header_layout.addWidget(sentence_container)
            header_layout.addWidget(orig_container)
            header_layout.addWidget(self.pin_btn)
            header_layout.addWidget(self.copy_btn)
            header_layout.addWidget(self.close_btn)

            container_layout.addLayout(header_layout)
            self.setMinimumSize(460, 240)
            self.setMaximumWidth(680)
        else:
            top_bar_layout = QHBoxLayout()
            top_bar_layout.setContentsMargins(0, 0, 0, 0)
            top_bar_layout.setSpacing(4)
            top_bar_layout.setAlignment(Qt.AlignmentFlag.AlignVCenter)

            meta_label = QLabel(tr("source_meta", self.lang, count=word_count))
            meta_label.setStyleSheet("color: #9E9E9E; font-size: 11px; font-weight: bold;")
            top_bar_layout.addWidget(meta_label)
            top_bar_layout.addStretch()
            top_bar_layout.addWidget(self.kokoro_btn)
            top_bar_layout.addWidget(self.record_btn)
            top_bar_layout.addWidget(word_container)
            top_bar_layout.addWidget(sentence_container)
            top_bar_layout.addWidget(orig_container)
            top_bar_layout.addWidget(self.pin_btn)
            top_bar_layout.addWidget(self.copy_btn)
            top_bar_layout.addWidget(self.close_btn)

            container_layout.addLayout(top_bar_layout)

            self.source_label.setSizePolicy(
                QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Preferred
            )
            if len(self.source_text) > 200:
                source_scroll = QScrollArea()
                source_scroll.setWidgetResizable(True)
                source_scroll.setFrameShape(QFrame.Shape.NoFrame)
                source_scroll.setHorizontalScrollBarPolicy(Qt.ScrollBarPolicy.ScrollBarAlwaysOff)
                source_scroll.setStyleSheet("background: transparent; border: none;")
                source_scroll.setMaximumHeight(115)
                source_scroll.setWidget(self.source_label)
                container_layout.addWidget(source_scroll)
            else:
                container_layout.addWidget(self.source_label)

            self.setMinimumSize(520, 250)
            self.setMaximumWidth(740)

        line = QWidget()
        line.setFixedHeight(1)
        line.setStyleSheet("background-color: #EEEEEE;")
        container_layout.addWidget(line)

        self.target_label = QLabel(tr("calling_llm", self.lang))
        target_font = QFont("Microsoft YaHei")
        if is_word:
            target_font.setPointSize(11)
            self.target_label.setStyleSheet("color: #333333; line-height: 1.6;")
        else:
            target_font.setPointSizeF(9.5)
            self.target_label.setStyleSheet("color: #333333; line-height: 1.5;")
        self.target_label.setFont(target_font)
        self.target_label.setWordWrap(True)
        self.target_label.setAlignment(Qt.AlignmentFlag.AlignTop | Qt.AlignmentFlag.AlignLeft)
        self.target_label.setTextInteractionFlags(Qt.TextInteractionFlag.TextSelectableByMouse)
        self.target_label.setTextFormat(Qt.TextFormat.MarkdownText)

        container_layout.addWidget(self.target_label)
        container_layout.addStretch()
        self.main_layout.addWidget(self.container)

        self.installEventFilter(self)
        self.container.installEventFilter(self)
        self.target_label.installEventFilter(self)
        self.source_label.installEventFilter(self)

    def _build_badge_button(self, badge_attr: str, btn_attr: str, label: str, tooltip: str, callback) -> QWidget:
        wrapper = QWidget()
        layout = QVBoxLayout(wrapper)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(0)
        layout.setAlignment(Qt.AlignmentFlag.AlignCenter)

        badge = QLabel("0")
        badge.setAlignment(Qt.AlignmentFlag.AlignCenter)
        badge.setStyleSheet(
            "color: #E53935; font-size: 9px; font-weight: bold; padding: 0; margin: 0;"
        )

        btn = QPushButton(label)
        btn.setToolTip(tooltip)
        btn.setStyleSheet("padding: 2px 5px; font-size: 11px;")
        btn.clicked.connect(callback)

        layout.addWidget(badge)
        layout.addWidget(btn)
        setattr(self, badge_attr, badge)
        setattr(self, btn_attr, btn)
        return wrapper

    def enable_record_original(self):
        self.vocab_mgr.set_pending_record_word(self.source_text)
        self.record_btn.setText("Waiting...")
        self.record_btn.setStyleSheet("color: #FF9800; font-weight: bold;")

        tip_pos = self.record_btn.mapToGlobal(QPoint(0, self.record_btn.height() + 6))
        QToolTip.showText(tip_pos, tr("tip_original_waiting", self.lang), self, QRect(), 2500)

    def on_original_saved_event(self, word: str, sentence: str):
        if word.strip().lower() == self.source_text.strip().lower():
            self.record_btn.setText("✔Saved")
            self.record_btn.setStyleSheet("color: #4CAF50; font-weight: bold;")
            QTimer.singleShot(2500, self.reset_record_btn)
        self.update_book_badges()

    def reset_record_btn(self):
        self.record_btn.setText("Original")
        self.record_btn.setStyleSheet("color: #0288D1; font-weight: bold; padding: 4px 6px;")

    def send_to_kokoro_player(self):
        if self.send_thread is not None and self.send_thread.isRunning():
            return

        self.kokoro_btn.setText("...")
        silent_mode = bool(self.config.get("kokoro_silent", True))
        self.send_thread = SendToKokoroPlayerThread(
            self.source_text,
            lang=self.lang,
            silent=silent_mode,
        )

        def on_success():
            self.kokoro_btn.setText("✔")
            QTimer.singleShot(1500, lambda: self.kokoro_btn.setText("Kokoro"))

        def on_error(err_msg: str):
            self.kokoro_btn.setText("Kokoro")
            QMessageBox.warning(self, tr("kokoro_comm_fail_title", self.lang), err_msg)

        self.send_thread.success_signal.connect(on_success)
        self.send_thread.error_signal.connect(on_error)
        self.send_thread.start()

    def start_translation(self):
        self.thread = TranslatorThread(self.source_text, self.config)
        self.thread.chunk_signal.connect(self.update_result)
        self.thread.error_signal.connect(self.on_translate_error)
        self.thread.start()

    def update_result(self, result_text: str):
        raw_lines = result_text.replace("\r\n", "\n").split("\n")
        clean_lines = [line.strip() for line in raw_lines if line.strip()]
        formatted_markdown = "\n\n".join(clean_lines)
        self.target_label.setText(formatted_markdown)
        self.adjustSize()
        self.ensure_within_screen()

    def on_translate_error(self, err: str):
        self.target_label.setText(err)
        self.adjustSize()
        self.ensure_within_screen()

    def eventFilter(self, obj, event):
        if event.type() == QEvent.Type.MouseButtonDblClick:
            if event.button() == Qt.MouseButton.LeftButton:
                safe_widgets = (
                    self.kokoro_btn,
                    self.record_btn,
                    self.word_btn,
                    self.sentence_btn,
                    self.orig_btn,
                    self.word_badge,
                    self.sentence_badge,
                    self.orig_badge,
                    self.pin_btn,
                    self.copy_btn,
                    self.close_btn,
                )
                if obj not in safe_widgets:
                    self.close_window()
                    return True
        return super().eventFilter(obj, event)

    def toggle_pin(self):
        self.is_pinned = not self.is_pinned
        if self.is_pinned:
            self.pin_btn.setStyleSheet("color: #FF5722; font-weight: bold;")
        else:
            self.pin_btn.setStyleSheet("color: #888888; font-weight: bold;")

    def copy_result(self):
        QApplication.clipboard().setText(self.target_label.text())
        self.copy_btn.setText("✔")

    def close_window(self):
        if hasattr(self, "thread") and self.thread.isRunning():
            self.thread.cancel()
        if self in self.active_windows:
            self.active_windows.remove(self)
        self.close()

    def mousePressEvent(self, event):
        if event.button() == Qt.MouseButton.LeftButton:
            self._is_tracking = True
            self._user_moved = True
            self._start_pos = event.globalPosition().toPoint() - self.frameGeometry().topLeft()

    def mouseMoveEvent(self, event):
        if self._is_tracking:
            self.move(event.globalPosition().toPoint() - self._start_pos)

    def mouseReleaseEvent(self, event):
        if event.button() == Qt.MouseButton.LeftButton:
            self._is_tracking = False

    def keyPressEvent(self, event):
        if event.key() == Qt.Key.Key_Escape:
            self.close_window()
        super().keyPressEvent(event)

    def focusOutEvent(self, event):
        if not self.is_pinned:
            self.close_window()
        super().focusOutEvent(event)