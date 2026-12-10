import re
import sys
from typing import Callable

from PyQt6.QtWidgets import (
    QApplication,
    QWidget,
    QVBoxLayout,
    QHBoxLayout,
    QLabel,
    QPushButton,
    QMessageBox,
    QGraphicsDropShadowEffect,
    QSizePolicy,
    QScrollArea,
    QFrame,
    QToolTip,
)
from PyQt6.QtCore import Qt, QPoint, QTimer, QEvent, QRect
from PyQt6.QtGui import QFont, QColor

from modules.i18n import tr
from modules.platform_utils import open_file_in_os
from modules.config_manager import ConfigManager
from modules.vocab_manager import VocabManager
from modules.translator_worker import DeepSeekThread
from modules.tts_engine import SendToKokoroPlayerThread


class EnglishCardWindow(QWidget):
    """Fixed-aspect-ratio, scrollable, and proportionally resizable floating English-to-English card window."""

    SHADOW_MARGIN = 15
    CARD_ASPECT_RATIO = 1.45  # Fixed width : height ratio for the card container
    BASE_WORD_WIDTH = 560
    BASE_SENTENCE_WIDTH = 620
    MIN_SCALE = 0.75
    MAX_SCALE = 1.85
    RESIZE_GRIP_SIZE = 18

    _session_scale: float | None = None

    def __init__(
        self,
        text: str,
        config: dict,
        vocab_manager: VocabManager,
        tts_player_script: str,
        on_close_callback: Callable[["EnglishCardWindow"], None] | None = None,
        config_manager: ConfigManager | None = None,
    ):
        super().__init__()
        self.setWindowFlags(
            Qt.WindowType.FramelessWindowHint
            | Qt.WindowType.WindowStaysOnTopHint
            | Qt.WindowType.Tool
        )
        self.setAttribute(Qt.WidgetAttribute.WA_TranslucentBackground)
        self.setMouseTracking(True)

        self.config = config
        self.config_manager = config_manager
        self.vocab_manager = vocab_manager
        self.tts_player_script = tts_player_script
        self.on_close_callback = on_close_callback
        self.source_text = text.strip()

        self.is_word = len(self.source_text.split()) <= 4
        self._base_card_width = self.BASE_WORD_WIDTH if self.is_word else self.BASE_SENTENCE_WIDTH

        raw_scale = (
            self._session_scale
            if self._session_scale is not None
            else self.config.get("card_scale", 1.0)
        )
        try:
            parsed_scale = float(raw_scale)
        except (TypeError, ValueError):
            parsed_scale = 1.0
        self._scale = max(self.MIN_SCALE, min(self.MAX_SCALE, parsed_scale))

        self._is_tracking = False
        self._is_resizing = False
        self._start_pos = QPoint()
        self._resize_start_global = QPoint()
        self._resize_start_card_width = self._base_card_width
        self._user_moved = False
        self._anchor_pos = QPoint()
        self._flip_x = False
        self._flip_y = False
        self.is_pinned = False
        self.query_thread: DeepSeekThread | None = None
        self.send_thread: SendToKokoroPlayerThread | None = None

        self._save_scale_timer = QTimer(self)
        self._save_scale_timer.setSingleShot(True)
        self._save_scale_timer.setInterval(400)
        self._save_scale_timer.timeout.connect(self._persist_scale)

        self.vocab_manager.record_history(self.source_text)
        self.init_ui()
        self.apply_scale(self._scale, persist=False)
        self.update_book_badges()
        self.start_query()

        if re.search(r"[a-zA-Z]", self.source_text):
            QTimer.singleShot(100, lambda: self.send_to_kokoro_player(silent_error=True))

    def _compute_card_dimensions(self, scale: float) -> tuple[int, int]:
        """Return (outer_window_width, outer_window_height) locking CARD_ASPECT_RATIO."""
        clamped = max(self.MIN_SCALE, min(self.MAX_SCALE, scale))
        screen = (
            QApplication.screenAt(self.geometry().center())
            or QApplication.screenAt(self._anchor_pos)
            or QApplication.primaryScreen()
        )
        if screen:
            avail = screen.availableGeometry()
            max_card_w = max(360, avail.width() - 2 * self.SHADOW_MARGIN - 24)
            max_card_h = max(250, avail.height() - 2 * self.SHADOW_MARGIN - 24)
            max_allowed_w = min(max_card_w, int(max_card_h * self.CARD_ASPECT_RATIO))
            max_scale_by_screen = max(self.MIN_SCALE, max_allowed_w / self._base_card_width)
            clamped = min(clamped, max_scale_by_screen)

        card_w = int(round(self._base_card_width * clamped))
        card_h = int(round(card_w / self.CARD_ASPECT_RATIO))
        win_w = card_w + 2 * self.SHADOW_MARGIN
        win_h = card_h + 2 * self.SHADOW_MARGIN
        return win_w, win_h

    def apply_scale(self, new_scale: float, persist: bool = True, anchor_bottom_right: bool = False):
        """Apply proportional scaling while maintaining the fixed card aspect ratio."""
        clamped = max(self.MIN_SCALE, min(self.MAX_SCALE, new_scale))
        win_w, win_h = self._compute_card_dimensions(clamped)
        effective_scale = (win_w - 2 * self.SHADOW_MARGIN) / self._base_card_width

        self._scale = round(effective_scale, 4)
        EnglishCardWindow._session_scale = self._scale
        self.config["card_scale"] = self._scale

        self.setFixedSize(win_w, win_h)

        # Proportionally scale reading typography for comfortable zoom levels
        body_pt = round(10.0 * (0.85 + 0.15 * self._scale), 1)
        target_font = self.target_label.font()
        target_font.setPointSizeF(body_pt)
        self.target_label.setFont(target_font)

        if hasattr(self, "resize_grip"):
            self._position_resize_grip()

        if anchor_bottom_right:
            self.ensure_within_screen()

        if persist and self.config_manager is not None:
            self._save_scale_timer.start()

    def adjust_scale(self, delta: float):
        self.apply_scale(self._scale + delta, persist=True, anchor_bottom_right=True)

    def _persist_scale(self):
        if self.config_manager is None:
            return
        try:
            latest = self.config_manager.load()
            latest["card_scale"] = self._scale
            self.config_manager.save(latest)
        except Exception:
            pass

    def _position_resize_grip(self):
        c_w = self.container.width()
        c_h = self.container.height()
        if c_w > 0 and c_h > 0:
            self.resize_grip.move(
                c_w - self.RESIZE_GRIP_SIZE - 4,
                c_h - self.RESIZE_GRIP_SIZE - 3,
            )
            self.resize_grip.raise_()

    def resizeEvent(self, event):
        super().resizeEvent(event)
        if hasattr(self, "resize_grip"):
            self._position_resize_grip()

    def auto_position(self, cursor_pos: QPoint):
        self._anchor_pos = cursor_pos
        win_w, win_h = self._compute_card_dimensions(self._scale)
        self.setFixedSize(win_w, win_h)

        screen = QApplication.screenAt(cursor_pos) or QApplication.primaryScreen()
        if not screen:
            self.move(cursor_pos.x() + 15, cursor_pos.y() + 15)
            return

        avail = screen.availableGeometry()
        avail_x, avail_y = avail.x(), avail.y()
        avail_right = avail_x + avail.width()
        avail_bottom = avail_y + avail.height()

        OFFSET_X = 15
        OFFSET_Y = 15
        MARGIN = 12

        cx = cursor_pos.x()
        if cx + OFFSET_X + win_w > avail_right - MARGIN:
            target_x = cx - OFFSET_X - win_w
            self._flip_x = True
        else:
            target_x = cx + OFFSET_X
            self._flip_x = False

        cy = cursor_pos.y()
        if cy + OFFSET_Y + win_h > avail_bottom - MARGIN:
            target_y = cy - OFFSET_Y - win_h
            self._flip_y = True
        else:
            target_y = cy + OFFSET_Y
            self._flip_y = False

        target_x = max(avail_x + MARGIN, min(target_x, avail_right - MARGIN - win_w))
        target_y = max(avail_y + MARGIN, min(target_y, avail_bottom - MARGIN - win_h))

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
        MARGIN = 12
        OFFSET_X = 15
        OFFSET_Y = 15

        curr_x = self.x()
        curr_y = self.y()

        if not self._user_moved:
            if self._flip_y:
                curr_y = self._anchor_pos.y() - OFFSET_Y - cur_h
            if self._flip_x:
                curr_x = self._anchor_pos.x() - OFFSET_X - cur_w

        if curr_y + cur_h > avail_bottom - MARGIN:
            curr_y = avail_bottom - MARGIN - cur_h
        if curr_y < avail_y + MARGIN:
            curr_y = avail_y + MARGIN

        if curr_x + cur_w > avail_right - MARGIN:
            curr_x = avail_right - MARGIN - cur_w
        if curr_x < avail_x + MARGIN:
            curr_x = avail_x + MARGIN

        if curr_x != self.x() or curr_y != self.y():
            self.move(int(curr_x), int(curr_y))

    def update_book_badges(self):
        self.word_badge.setText(str(self.vocab_manager.count_words()))
        self.sentence_badge.setText(str(self.vocab_manager.count_sentences()))
        self.orig_badge.setText(str(self.vocab_manager.count_contexts()))

    def init_ui(self):
        self.main_layout = QVBoxLayout(self)
        self.main_layout.setContentsMargins(
            self.SHADOW_MARGIN,
            self.SHADOW_MARGIN,
            self.SHADOW_MARGIN,
            self.SHADOW_MARGIN,
        )

        self.container = QWidget()
        self.container.setMouseTracking(True)
        self.container.setStyleSheet("""
            QWidget#MainContainer {
                background-color: #FFFFFF;
                border-radius: 12px;
            }
            QPushButton {
                background: transparent;
                border: none;
                border-radius: 4px;
                color: #666666;
                font-weight: bold;
                font-size: 12px;
                padding: 4px 6px;
            }
            QPushButton:hover { background-color: #F0F0F0; color: #111111; }
            QScrollArea {
                background: transparent;
                border: none;
            }
            QScrollArea > QWidget > QWidget {
                background: transparent;
            }
            QScrollBar:vertical {
                background: transparent;
                width: 6px;
                margin: 2px 0px 2px 0px;
            }
            QScrollBar::handle:vertical {
                background: rgba(156, 163, 175, 0.55);
                border-radius: 3px;
                min-height: 28px;
            }
            QScrollBar::handle:vertical:hover {
                background: rgba(107, 114, 128, 0.85);
            }
            QScrollBar::add-line:vertical, QScrollBar::sub-line:vertical {
                height: 0px;
            }
            QScrollBar::add-page:vertical, QScrollBar::sub-page:vertical {
                background: none;
            }
        """)
        self.container.setObjectName("MainContainer")

        shadow = QGraphicsDropShadowEffect()
        shadow.setBlurRadius(20)
        shadow.setColor(QColor(0, 0, 0, 45))
        shadow.setOffset(0, 4)
        self.container.setGraphicsEffect(shadow)

        container_layout = QVBoxLayout(self.container)
        container_layout.setContentsMargins(18, 16, 14, 16)
        container_layout.setSpacing(10)

        word_count = len(self.source_text.split())

        self.source_label = QLabel(self.source_text)
        self.source_label.setWordWrap(True)
        self.source_label.setTextInteractionFlags(Qt.TextInteractionFlag.TextSelectableByMouse)

        source_font = QFont("Segoe UI")
        if self.is_word:
            source_font.setPointSize(12)
            source_font.setBold(True)
            self.source_label.setStyleSheet("color: #111827; line-height: 1.4;")
        else:
            source_font.setPointSizeF(10)
            source_font.setBold(False)
            self.source_label.setStyleSheet("color: #374151; line-height: 1.45;")
        self.source_label.setFont(source_font)

        self.kokoro_btn = QPushButton(tr("btn_kokoro"))
        self.kokoro_btn.setToolTip(tr("tip_kokoro"))
        self.kokoro_btn.clicked.connect(lambda: self.send_to_kokoro_player(silent_error=False))

        self.record_btn = QPushButton(tr("btn_context"))
        self.record_btn.setToolTip(tr("tip_context"))
        self.record_btn.setStyleSheet("color: #0288D1; font-weight: bold; padding: 4px 6px;")
        self.record_btn.clicked.connect(self.enable_record_original)

        word_container, self.word_badge, self.word_btn = self._create_badge_button(
            "W", tr("tip_word_book"), self.open_word_book
        )
        sentence_container, self.sentence_badge, self.sentence_btn = self._create_badge_button(
            "S", tr("tip_sentence_book"), self.open_sentence_book
        )
        orig_container, self.orig_badge, self.orig_btn = self._create_badge_button(
            "C", tr("tip_orig_book"), self.open_original_book
        )

        self.zoom_out_btn = QPushButton("−")
        self.zoom_out_btn.setToolTip(tr("tip_zoom_out"))
        self.zoom_out_btn.setStyleSheet("padding: 3px 5px; font-size: 13px; color: #6B7280;")
        self.zoom_out_btn.clicked.connect(lambda: self.adjust_scale(-0.10))

        self.zoom_in_btn = QPushButton("+")
        self.zoom_in_btn.setToolTip(tr("tip_zoom_in"))
        self.zoom_in_btn.setStyleSheet("padding: 3px 5px; font-size: 13px; color: #6B7280;")
        self.zoom_in_btn.clicked.connect(lambda: self.adjust_scale(0.10))

        self.pin_btn = QPushButton("📌")
        self.pin_btn.setToolTip(tr("tip_pin"))
        self.pin_btn.clicked.connect(self.toggle_pin)

        self.copy_btn = QPushButton("📋")
        self.copy_btn.setToolTip(tr("tip_copy"))
        self.copy_btn.clicked.connect(self.copy_result)

        self.close_btn = QPushButton("✕")
        self.close_btn.setToolTip(tr("tip_close"))
        self.close_btn.clicked.connect(self.close_window)

        if self.is_word:
            header_layout = QHBoxLayout()
            header_layout.setContentsMargins(0, 0, 4, 0)
            header_layout.setSpacing(3)
            header_layout.setAlignment(Qt.AlignmentFlag.AlignVCenter)
            self.source_label.setSizePolicy(QSizePolicy.Policy.MinimumExpanding, QSizePolicy.Policy.Minimum)

            header_layout.addWidget(self.source_label)
            header_layout.addStretch()
            header_layout.addWidget(self.kokoro_btn)
            header_layout.addWidget(self.record_btn)
            header_layout.addWidget(word_container)
            header_layout.addWidget(sentence_container)
            header_layout.addWidget(orig_container)
            header_layout.addWidget(self.zoom_out_btn)
            header_layout.addWidget(self.zoom_in_btn)
            header_layout.addWidget(self.pin_btn)
            header_layout.addWidget(self.copy_btn)
            header_layout.addWidget(self.close_btn)

            container_layout.addLayout(header_layout)
        else:
            top_bar_layout = QHBoxLayout()
            top_bar_layout.setContentsMargins(0, 0, 4, 0)
            top_bar_layout.setSpacing(3)
            top_bar_layout.setAlignment(Qt.AlignmentFlag.AlignVCenter)

            meta_label = QLabel(tr("meta_words", count=word_count))
            meta_label.setStyleSheet("color: #9CA3AF; font-size: 11px; font-weight: bold;")
            top_bar_layout.addWidget(meta_label)
            top_bar_layout.addStretch()
            top_bar_layout.addWidget(self.kokoro_btn)
            top_bar_layout.addWidget(self.record_btn)
            top_bar_layout.addWidget(word_container)
            top_bar_layout.addWidget(sentence_container)
            top_bar_layout.addWidget(orig_container)
            top_bar_layout.addWidget(self.zoom_out_btn)
            top_bar_layout.addWidget(self.zoom_in_btn)
            top_bar_layout.addWidget(self.pin_btn)
            top_bar_layout.addWidget(self.copy_btn)
            top_bar_layout.addWidget(self.close_btn)

            container_layout.addLayout(top_bar_layout)

            self.source_label.setSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Preferred)
            if len(self.source_text) > 160:
                source_scroll = QScrollArea()
                source_scroll.setWidgetResizable(True)
                source_scroll.setFrameShape(QFrame.Shape.NoFrame)
                source_scroll.setHorizontalScrollBarPolicy(Qt.ScrollBarPolicy.ScrollBarAlwaysOff)
                source_scroll.setMaximumHeight(90)
                source_scroll.setWidget(self.source_label)
                container_layout.addWidget(source_scroll)
            else:
                container_layout.addWidget(self.source_label)

        line = QWidget()
        line.setFixedHeight(1)
        line.setStyleSheet("background-color: #E5E7EB;")
        container_layout.addWidget(line)

        self.content_scroll = QScrollArea()
        self.content_scroll.setWidgetResizable(True)
        self.content_scroll.setFrameShape(QFrame.Shape.NoFrame)
        self.content_scroll.setHorizontalScrollBarPolicy(Qt.ScrollBarPolicy.ScrollBarAlwaysOff)
        self.content_scroll.setVerticalScrollBarPolicy(Qt.ScrollBarPolicy.ScrollBarAsNeeded)
        self.content_scroll.setMouseTracking(True)

        self.target_label = QLabel(tr("consulting_status"))
        target_font = QFont("Segoe UI")
        target_font.setPointSizeF(10)
        self.target_label.setStyleSheet("color: #1F2937; line-height: 1.55; padding-right: 6px;")
        self.target_label.setFont(target_font)
        self.target_label.setWordWrap(True)
        self.target_label.setAlignment(Qt.AlignmentFlag.AlignTop | Qt.AlignmentFlag.AlignLeft)
        self.target_label.setTextInteractionFlags(Qt.TextInteractionFlag.TextSelectableByMouse)
        self.target_label.setTextFormat(Qt.TextFormat.MarkdownText)
        self.target_label.setMouseTracking(True)

        self.content_scroll.setWidget(self.target_label)
        container_layout.addWidget(self.content_scroll, stretch=1)

        # Subtle corner resize indicator inside the bottom-right of the card
        self.resize_grip = QLabel("◢", self.container)
        self.resize_grip.setFixedSize(self.RESIZE_GRIP_SIZE, self.RESIZE_GRIP_SIZE)
        self.resize_grip.setAlignment(Qt.AlignmentFlag.AlignBottom | Qt.AlignmentFlag.AlignRight)
        self.resize_grip.setStyleSheet("color: #CBD5E1; font-size: 11px; background: transparent;")
        self.resize_grip.setToolTip(tr("tip_resize_grip"))
        self.resize_grip.setCursor(Qt.CursorShape.SizeFDiagCursor)
        self.resize_grip.setMouseTracking(True)

        self.main_layout.addWidget(self.container)

        self.installEventFilter(self)
        self.container.installEventFilter(self)
        self.content_scroll.installEventFilter(self)
        self.content_scroll.viewport().installEventFilter(self)
        self.target_label.installEventFilter(self)
        self.source_label.installEventFilter(self)
        self.resize_grip.installEventFilter(self)

    @staticmethod
    def _create_badge_button(label_text: str, tooltip: str, callback) -> tuple[QWidget, QLabel, QPushButton]:
        wrapper = QWidget()
        layout = QVBoxLayout(wrapper)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(0)
        layout.setAlignment(Qt.AlignmentFlag.AlignCenter)

        badge = QLabel("0")
        badge.setAlignment(Qt.AlignmentFlag.AlignCenter)
        badge.setStyleSheet("color: #E53935; font-size: 9px; font-weight: bold; padding: 0; margin: 0;")

        btn = QPushButton(label_text)
        btn.setToolTip(tooltip)
        btn.setStyleSheet("padding: 2px 5px; font-size: 11px;")
        btn.clicked.connect(callback)

        layout.addWidget(badge)
        layout.addWidget(btn)
        return wrapper, badge, btn

    def enable_record_original(self):
        self.vocab_manager.set_pending_record_word(self.source_text)
        self.record_btn.setText(tr("btn_waiting"))
        self.record_btn.setStyleSheet("color: #F59E0B; font-weight: bold;")

        tip_pos = self.record_btn.mapToGlobal(QPoint(0, self.record_btn.height() + 6))
        QToolTip.showText(tip_pos, tr("tip_context_guide"), self, QRect(), 2500)

    def on_original_saved_event(self, word: str, sentence: str):
        if word.strip().lower() == self.source_text.strip().lower():
            self.record_btn.setText(tr("btn_saved"))
            self.record_btn.setStyleSheet("color: #10B981; font-weight: bold;")
            QTimer.singleShot(2500, self.reset_record_btn)
        self.update_book_badges()

    def reset_record_btn(self):
        self.record_btn.setText(tr("btn_context"))
        self.record_btn.setStyleSheet("color: #0288D1; font-weight: bold; padding: 4px 6px;")

    def send_to_kokoro_player(self, silent_error: bool = False):
        if not self.source_text:
            return
        if self.send_thread and self.send_thread.isRunning():
            return

        self.kokoro_btn.setText("...")
        self.send_thread = SendToKokoroPlayerThread(
            text=self.source_text,
            script_path=self.tts_player_script,
            silent=True,
        )

        def on_success():
            try:
                self.kokoro_btn.setText("✔")
                QTimer.singleShot(1500, lambda: self.kokoro_btn.setText(tr("btn_kokoro")))
            except RuntimeError:
                pass

        def on_error(err_msg: str):
            sys.stderr.write(f"Kokoro silent push error: {err_msg}\n")
            try:
                self.kokoro_btn.setText(tr("btn_kokoro"))
                if not silent_error:
                    QMessageBox.warning(self, tr("comm_failed_title"), err_msg)
            except RuntimeError:
                pass

        self.send_thread.success_signal.connect(on_success)
        self.send_thread.error_signal.connect(on_error)
        self.send_thread.start()

    def open_word_book(self):
        open_file_in_os(self.vocab_manager.word_book_file)

    def open_sentence_book(self):
        open_file_in_os(self.vocab_manager.sentence_book_file)

    def open_original_book(self):
        open_file_in_os(self.vocab_manager.original_book_file)

    def start_query(self):
        self.query_thread = DeepSeekThread(self.source_text, self.config)
        self.query_thread.chunk_signal.connect(self.update_result)
        self.query_thread.error_signal.connect(self.on_query_error)
        self.query_thread.start()

    def update_result(self, result_text: str):
        raw_lines = result_text.replace("\r\n", "\n").split("\n")
        clean_lines = [line.strip() for line in raw_lines if line.strip()]
        formatted_markdown = "\n\n".join(clean_lines)
        self.target_label.setText(formatted_markdown)

    def on_query_error(self, err: str):
        self.target_label.setText(err)

    def _is_in_resize_zone(self, global_pos: QPoint) -> bool:
        local_pos = self.container.mapFromGlobal(global_pos)
        return (
            local_pos.x() >= self.container.width() - self.RESIZE_GRIP_SIZE - 6
            and local_pos.y() >= self.container.height() - self.RESIZE_GRIP_SIZE - 6
            and local_pos.x() <= self.container.width() + 4
            and local_pos.y() <= self.container.height() + 4
        )

    def eventFilter(self, obj, event):
        etype = event.type()

        # Ctrl + Mouse Wheel zooms card proportionally; plain wheel scrolls content normally
        if etype == QEvent.Type.Wheel:
            if event.modifiers() & Qt.KeyboardModifier.ControlModifier:
                delta = event.angleDelta().y()
                if delta > 0:
                    self.adjust_scale(0.08)
                elif delta < 0:
                    self.adjust_scale(-0.08)
                return True

        # Corner resize grip mouse handling
        if obj is self.resize_grip:
            if etype == QEvent.Type.MouseButtonPress and event.button() == Qt.MouseButton.LeftButton:
                self._is_resizing = True
                self._user_moved = True
                self._resize_start_global = event.globalPosition().toPoint()
                self._resize_start_card_width = self.container.width()
                return True
            elif etype == QEvent.Type.MouseMove and self._is_resizing:
                delta_x = event.globalPosition().toPoint().x() - self._resize_start_global.x()
                target_w = self._resize_start_card_width + delta_x
                self.apply_scale(target_w / self._base_card_width, persist=True, anchor_bottom_right=True)
                return True
            elif etype == QEvent.Type.MouseButtonRelease and self._is_resizing:
                self._is_resizing = False
                return True

        if etype == QEvent.Type.MouseButtonDblClick:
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
                    self.zoom_out_btn,
                    self.zoom_in_btn,
                    self.pin_btn,
                    self.copy_btn,
                    self.close_btn,
                    self.resize_grip,
                )
                if obj not in safe_widgets:
                    self.close_window()
                    return True

        return super().eventFilter(obj, event)

    def toggle_pin(self):
        self.is_pinned = not self.is_pinned
        if self.is_pinned:
            self.pin_btn.setStyleSheet("color: #EF4444; font-weight: bold;")
        else:
            self.pin_btn.setStyleSheet("color: #666666; font-weight: bold;")

    def copy_result(self):
        QApplication.clipboard().setText(self.target_label.text())
        self.copy_btn.setText("✔")

    def close_window(self):
        if self._save_scale_timer.isActive():
            self._save_scale_timer.stop()
            self._persist_scale()
        if self.query_thread and self.query_thread.isRunning():
            self.query_thread.cancel()
        if self.on_close_callback:
            self.on_close_callback(self)
        self.close()

    def mousePressEvent(self, event):
        if event.button() == Qt.MouseButton.LeftButton:
            global_pt = event.globalPosition().toPoint()
            if self._is_in_resize_zone(global_pt):
                self._is_resizing = True
                self._user_moved = True
                self._resize_start_global = global_pt
                self._resize_start_card_width = self.container.width()
            else:
                self._is_tracking = True
                self._user_moved = True
                self._start_pos = global_pt - self.frameGeometry().topLeft()

    def mouseMoveEvent(self, event):
        global_pt = event.globalPosition().toPoint()
        if self._is_resizing:
            delta_x = global_pt.x() - self._resize_start_global.x()
            target_w = self._resize_start_card_width + delta_x
            self.apply_scale(target_w / self._base_card_width, persist=True, anchor_bottom_right=True)
        elif self._is_tracking:
            self.move(global_pt - self._start_pos)
        else:
            if self._is_in_resize_zone(global_pt):
                self.setCursor(Qt.CursorShape.SizeFDiagCursor)
            else:
                self.unsetCursor()

    def mouseReleaseEvent(self, event):
        if event.button() == Qt.MouseButton.LeftButton:
            self._is_tracking = False
            self._is_resizing = False

    def keyPressEvent(self, event):
        if event.key() == Qt.Key.Key_Escape:
            self.close_window()
            return
        if event.modifiers() & Qt.KeyboardModifier.ControlModifier:
            if event.key() in (Qt.Key.Key_Equal, Qt.Key.Key_Plus):
                self.adjust_scale(0.10)
                return
            elif event.key() == Qt.Key.Key_Minus:
                self.adjust_scale(-0.10)
                return
            elif event.key() == Qt.Key.Key_0:
                self.apply_scale(1.0, persist=True, anchor_bottom_right=True)
                return
        super().keyPressEvent(event)

    def focusOutEvent(self, event):
        if not self.is_pinned:
            self.close_window()
        super().focusOutEvent(event)