# -*- coding: utf-8 -*-
"""
Independent Notification & Toast Service for Hotkey-R Project
Path: Z-Modules/notification_server.py
Port: 127.0.0.1:15057
"""

import os
import sys
import re
import json
import math
import time
import wave
import socket
import struct
import atexit
import tempfile
import winsound
import subprocess
import threading
from pathlib import Path
from http.server import HTTPServer, BaseHTTPRequestHandler

import ctypes
from ctypes import wintypes

PORT = 15057
SCRIPT_DIR = Path(__file__).resolve().parent
PROJECT_DIR = SCRIPT_DIR.parent
LOG_FILE = SCRIPT_DIR / "notification_server.log"
MUTEX_NAME = "Local\\Raymond_NotificationService_Mutex_15057"

# ------------------------------------------------------------------------------
# 1. Strictly-typed Win32 API & Pre-emptive Single-Instance Guard
# ------------------------------------------------------------------------------
kernel32 = ctypes.WinDLL("kernel32", use_last_error=True)
user32 = ctypes.WinDLL("user32", use_last_error=True)

class MONITORINFOEXW(ctypes.Structure):
    _fields_ = [
        ("cbSize", wintypes.DWORD),
        ("rcMonitor", wintypes.RECT),
        ("rcWork", wintypes.RECT),
        ("dwFlags", wintypes.DWORD),
        ("szDevice", wintypes.WCHAR * 32),
    ]

kernel32.CreateMutexW.argtypes = [wintypes.LPVOID, wintypes.BOOL, wintypes.LPCWSTR]
kernel32.CreateMutexW.restype = wintypes.HANDLE
kernel32.CloseHandle.argtypes = [wintypes.HANDLE]
kernel32.CloseHandle.restype = wintypes.BOOL

user32.SetWindowPos.argtypes = [wintypes.HWND, wintypes.HWND, ctypes.c_int, ctypes.c_int, ctypes.c_int, ctypes.c_int, wintypes.UINT]
user32.SetWindowPos.restype = wintypes.BOOL
user32.MonitorFromPoint.argtypes = [wintypes.POINT, wintypes.DWORD]
user32.MonitorFromPoint.restype = wintypes.HMONITOR
user32.GetMonitorInfoW.argtypes = [wintypes.HMONITOR, ctypes.POINTER(MONITORINFOEXW)]
user32.GetMonitorInfoW.restype = wintypes.BOOL

g_mutex = None

def enforce_strict_single_instance():
    global g_mutex
    try:
        with socket.create_connection(("127.0.0.1", PORT), timeout=0.25) as s:
            s.sendall(b"GET /ping HTTP/1.1\r\nHost: 127.0.0.1\r\nConnection: close\r\n\r\n")
            resp = s.recv(512)
            if b"OK" in resp:
                sys.exit(0)
    except Exception:
        pass

    ERROR_ALREADY_EXISTS = 183
    g_mutex = kernel32.CreateMutexW(None, True, MUTEX_NAME)
    if ctypes.get_last_error() == ERROR_ALREADY_EXISTS:
        sys.exit(0)

enforce_strict_single_instance()

def cleanup_mutex():
    global g_mutex
    if g_mutex:
        kernel32.CloseHandle(g_mutex)
        g_mutex = None

atexit.register(cleanup_mutex)

# ------------------------------------------------------------------------------
# 2. Dynamic Qt Framework Detection & Adaptive Import
# ------------------------------------------------------------------------------
try:
    from PySide6 import QtCore, QtGui, QtWidgets
    from PySide6.QtCore import Qt, QTimer, Signal
    from PySide6.QtWidgets import (QApplication, QWidget, QVBoxLayout, QHBoxLayout,
                                   QLabel, QGraphicsDropShadowEffect,
                                   QSystemTrayIcon, QMenu)
    from PySide6.QtGui import QIcon, QFont, QCursor, QColor, QPixmap, QPainter, QBrush, QPen
    QT_FRAMEWORK = "PySide6"
except ImportError:
    try:
        from PyQt6 import QtCore, QtGui, QtWidgets
        from PyQt6.QtCore import Qt, QTimer, pyqtSignal as Signal
        from PyQt6.QtWidgets import (QApplication, QWidget, QVBoxLayout, QHBoxLayout,
                                       QLabel, QGraphicsDropShadowEffect,
                                       QSystemTrayIcon, QMenu)
        from PyQt6.QtGui import QIcon, QFont, QCursor, QColor, QPixmap, QPainter, QBrush, QPen
        QT_FRAMEWORK = "PyQt6"
    except ImportError:
        try:
            from PyQt5 import QtCore, QtGui, QtWidgets
            from PyQt5.QtCore import Qt, QTimer, pyqtSignal as Signal
            from PyQt5.QtWidgets import (QApplication, QWidget, QVBoxLayout, QHBoxLayout,
                                           QLabel, QGraphicsDropShadowEffect,
                                           QSystemTrayIcon, QMenu)
            from PyQt5.QtGui import QIcon, QFont, QCursor, QColor, QPixmap, QPainter, QBrush, QPen
            QT_FRAMEWORK = "PyQt5"
        except ImportError:
            sys.exit(1)

if hasattr(Qt, "WindowType"):
    FLAG_FRAMELESS_TOOL = Qt.WindowType.FramelessWindowHint | Qt.WindowType.WindowStaysOnTopHint | Qt.WindowType.Tool
    WA_TRANSLUCENT = Qt.WidgetAttribute.WA_TranslucentBackground
    WA_SHOW_NO_ACTIVATE = Qt.WidgetAttribute.WA_ShowWithoutActivating
    TRAY_TRIGGER = QSystemTrayIcon.ActivationReason.Trigger
else:
    FLAG_FRAMELESS_TOOL = Qt.FramelessWindowHint | Qt.WindowStaysOnTopHint | Qt.Tool
    WA_TRANSLUCENT = Qt.WA_TranslucentBackground
    WA_SHOW_NO_ACTIVATE = Qt.WA_ShowWithoutActivating
    TRAY_TRIGGER = QSystemTrayIcon.Trigger

def log(msg: str):
    ts = time.strftime("%Y-%m-%d %H:%M:%S")
    line = f"[{ts}] {msg}"
    try:
        with open(LOG_FILE, "a", encoding="utf-8") as f:
            f.write(line + "\n")
    except Exception:
        pass

def normalize_hex_color(raw: str) -> str:
    if not raw or not isinstance(raw, str):
        return ""
    val = raw.strip().lstrip("#")
    if re.fullmatch(r"[0-9a-fA-F]{6}", val):
        return f"#{val.upper()}"
    return ""

def resolve_notification_icon() -> QIcon:
    candidates = [
        Path(r"C:\Users\raymond\Desktop\Hotkey-R\Z-Resources\photo\notification.png"),
        PROJECT_DIR / "Z-Resources" / "photo" / "notification.png",
        PROJECT_DIR / "photo" / "notification.png",
        SCRIPT_DIR / "notification.png",
    ]
    for p in candidates:
        if p.exists():
            ico = QIcon(str(p))
            if not ico.isNull():
                return ico

    pm = QPixmap(32, 32)
    pm.fill(Qt.GlobalColor.transparent if hasattr(Qt, "GlobalColor") else Qt.transparent)
    painter = QPainter(pm)
    painter.setRenderHint(QPainter.RenderHint.Antialiasing if hasattr(QPainter, "RenderHint") else QPainter.Antialiasing)
    painter.setBrush(QBrush(QColor("#0EA5E9")))
    painter.setPen(Qt.PenStyle.NoPen if hasattr(Qt, "PenStyle") else Qt.NoPen)
    painter.drawEllipse(3, 3, 26, 26)
    painter.setBrush(QBrush(QColor("#FFFFFF")))
    painter.drawEllipse(13, 8, 6, 10)
    painter.drawEllipse(13, 20, 6, 4)
    painter.end()
    return QIcon(pm)

# ------------------------------------------------------------------------------
# 3. Crisp Notification Sound Synthesizer & Non-Blocking Player
# ------------------------------------------------------------------------------
class SoundPlayer:
    WAV_PATH = Path(tempfile.gettempdir()) / "hotkey_r_notification_ding_v3.wav"
    _lock = threading.Lock()

    @staticmethod
    def parse_sound_name(raw_sound) -> str:
        if isinstance(raw_sound, bool):
            return "ding" if raw_sound else ""
        if raw_sound is None:
            return ""
        name = str(raw_sound).strip().lower()
        if name in ("", "none", "false", "0"):
            return ""
        if name in ("true", "1", "default"):
            return "ding"
        return name

    @staticmethod
    def _synthesize_ding_pcm(sample_rate: int = 44100, duration: float = 0.36) -> bytes:
        total_samples = int(sample_rate * duration)
        attack_samples = max(1, int(sample_rate * 0.0022))
        tail_samples = max(1, int(sample_rate * 0.035))
        f0 = 1318.51  # E6: crisp, clear, pleasant iOS-style celesta/glass chime
        two_pi = 2.0 * math.pi

        left_buf = [0.0] * total_samples
        right_buf = [0.0] * total_samples

        for i in range(total_samples):
            t = i / sample_rate

            # Smooth raised-cosine strike prevents digital click while keeping crisp attack
            att = 0.5 * (1.0 - math.cos(math.pi * i / attack_samples)) if i < attack_samples else 1.0
            tail = 0.5 * (1.0 + math.cos(math.pi * (i - (total_samples - tail_samples)) / tail_samples)) if i >= total_samples - tail_samples else 1.0
            win = att * tail

            # Dual-stage amplitude envelope: snappy percussive hit + silky crystal tail
            amp_env = (0.52 * math.exp(-26.0 * t) + 0.48 * math.exp(-9.5 * t)) * win

            # FM modulation index sweeps down rapidly: bright glassy strike -> pure warm ring
            fm_idx_2 = 1.65 * math.exp(-48.0 * t)
            fm_idx_1 = 0.55 * math.exp(-28.0 * t)

            # Soft woody/felt mallet body at sub-octave (eliminates harsh electronic beep feel)
            mallet_body = 0.22 * math.exp(-55.0 * t) * math.sin(two_pi * (f0 * 0.5) * t)

            # Subtle stereo detune (±0.6 Hz) for Apple-like spatial richness
            f_l = f0 - 0.6
            f_r = f0 + 0.6
            mod_l = fm_idx_2 * math.sin(two_pi * (f_l * 2.0) * t) + fm_idx_1 * math.sin(two_pi * f_l * t)
            mod_r = fm_idx_2 * math.sin(two_pi * (f_r * 2.0) * t) + fm_idx_1 * math.sin(two_pi * f_r * t)

            core_l = 0.78 * math.sin(two_pi * f_l * t + mod_l) + 0.16 * math.exp(-22.0 * t) * math.sin(two_pi * (f_l * 2.0) * t)
            core_r = 0.78 * math.sin(two_pi * f_r * t + mod_r) + 0.16 * math.exp(-22.0 * t) * math.sin(two_pi * (f_r * 2.0) * t)

            left_buf[i] = (core_l * amp_env) + (mallet_body * win)
            right_buf[i] = (core_r * amp_env) + (mallet_body * win)

        # Subtle stereo early-reflection ambience (11ms / 17ms)
        d1 = int(sample_rate * 0.011)
        d2 = int(sample_rate * 0.017)
        frames = bytearray(total_samples * 4)
        gain = 0.44 * 32767.0

        for i in range(total_samples):
            s_l = left_buf[i] + (0.14 * right_buf[i - d1] if i >= d1 else 0.0) + (0.08 * left_buf[i - d2] if i >= d2 else 0.0)
            s_r = right_buf[i] + (0.14 * left_buf[i - d1] if i >= d1 else 0.0) + (0.08 * right_buf[i - d2] if i >= d2 else 0.0)
            val_l = int(max(-32767, min(32767, s_l * gain)))
            val_r = int(max(-32767, min(32767, s_r * gain)))
            struct.pack_into("<hh", frames, i * 4, val_l, val_r)

        return bytes(frames)

    @classmethod
    def ensure_ding_wav(cls) -> Path:
        with cls._lock:
            if cls.WAV_PATH.exists() and cls.WAV_PATH.stat().st_size > 44:
                return cls.WAV_PATH
            pcm_data = cls._synthesize_ding_pcm()
            tmp_path = cls.WAV_PATH.with_suffix(".tmp")
            with wave.open(str(tmp_path), "wb") as wf:
                wf.setnchannels(2)
                wf.setsampwidth(2)
                wf.setframerate(44100)
                wf.writeframes(pcm_data)
            os.replace(tmp_path, cls.WAV_PATH)
            return cls.WAV_PATH

    @classmethod
    def play(cls, sound_name: str = "ding"):
        parsed = cls.parse_sound_name(sound_name)
        if not parsed:
            return
        try:
            wav_path = cls.ensure_ding_wav()
            flags = winsound.SND_FILENAME | winsound.SND_ASYNC | winsound.SND_NODEFAULT
            winsound.PlaySound(str(wav_path), flags)
        except Exception as e:
            log(f"Sound playback failed ({parsed}): {e}")
            try:
                winsound.MessageBeep(winsound.MB_OK)
            except Exception:
                pass


# ------------------------------------------------------------------------------
# 4. Modern White-Card Toast with Optional Per-Call Style Overrides
# ------------------------------------------------------------------------------
class NotificationBridge(QtCore.QObject):
    show_toast_signal = Signal(dict)
    hide_toast_signal = Signal()
    play_sound_signal = Signal(str)

g_bridge = NotificationBridge()

class ModernWhiteToast(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowFlags(FLAG_FRAMELESS_TOOL)
        self.setAttribute(WA_TRANSLUCENT)
        self.setAttribute(WA_SHOW_NO_ACTIVATE)

        self.layout_outer = QVBoxLayout(self)
        self.layout_outer.setContentsMargins(16, 16, 16, 16)

        self.card = QWidget(self)
        self.card.setObjectName("toastCard")
        self.card_layout = QHBoxLayout(self.card)
        self.card_layout.setContentsMargins(16, 10, 18, 10)
        self.card_layout.setSpacing(10)

        self.icon_label = QLabel(self.card)
        self.icon_label.setFont(QFont("Segoe UI Emoji", 12))

        self.text_label = QLabel(self.card)
        self.text_label.setFont(QFont("Microsoft YaHei UI", 10, QFont.Weight.Medium if hasattr(QFont, "Weight") else 57))
        self.text_label.setWordWrap(False)

        self.card_layout.addWidget(self.icon_label)
        self.card_layout.addWidget(self.text_label)
        self.layout_outer.addWidget(self.card)

        shadow = QGraphicsDropShadowEffect(self)
        shadow.setBlurRadius(24)
        shadow.setOffset(0, 6)
        shadow.setColor(QColor(15, 23, 42, 42))
        self.card.setGraphicsEffect(shadow)

        self.hide_timer = QTimer(self)
        self.hide_timer.setSingleShot(True)
        self.hide_timer.timeout.connect(self.hide_toast)

    def show_toast(self, data: dict):
        sound_name = SoundPlayer.parse_sound_name(data.get("sound"))
        if sound_name:
            SoundPlayer.play(sound_name)

        text = str(data.get("text", "")).strip()
        if not text:
            return
        duration = int(data.get("duration", 1600))
        if duration <= 0:
            duration = 1600

        font_name = str(data.get("font", "Microsoft YaHei UI")).strip() or "Microsoft YaHei UI"
        font_size = float(data.get("fontSize", 10))
        font_bold = bool(data.get("fontBold", False))
        weight = (QFont.Weight.Bold if font_bold else QFont.Weight.Medium) if hasattr(QFont, "Weight") else (75 if font_bold else 57)

        text_color = normalize_hex_color(data.get("textColor", "")) or "#1E293B"
        bg_color = normalize_hex_color(data.get("bgColor", "")) or "#FFFFFF"
        border_color = normalize_hex_color(data.get("borderColor", "")) or "#E2E8F0"
        pad_x = int(data.get("paddingX", 16))
        pad_y = int(data.get("paddingY", 10))
        radius = int(data.get("radius", 12))

        self.card_layout.setContentsMargins(pad_x, pad_y, pad_x + 2, pad_y)
        self.card.setStyleSheet(f"""
            QWidget#toastCard {{
                background-color: {bg_color};
                border: 1px solid {border_color};
                border-radius: {radius}px;
            }}
        """)

        self.icon_label.hide()
        self.text_label.setFont(QFont(font_name, round(font_size), weight))
        self.text_label.setStyleSheet(f"color: {text_color}; background: transparent;")
        self.text_label.setText(text)

        self.adjustSize()

        anchor = str(data.get("anchor", "")).strip()
        if anchor == "caret" and "x" in data and "y" in data:
            ref_x = int(data["x"])
            ref_y = int(data["y"])
            caret_h = int(data.get("caretHeight", 20))
        else:
            cur = QCursor.pos()
            ref_x, ref_y = cur.x(), cur.y()
            caret_h = 0

        pt = wintypes.POINT(ref_x, ref_y)
        hmon = user32.MonitorFromPoint(pt, 2)
        mi = MONITORINFOEXW()
        mi.cbSize = ctypes.sizeof(MONITORINFOEXW)
        if user32.GetMonitorInfoW(hmon, ctypes.byref(mi)):
            wL, wT, wR, wB = mi.rcWork.left, mi.rcWork.top, mi.rcWork.right, mi.rcWork.bottom
        else:
            wL, wT, wR, wB = 0, 0, 1920, 1080

        gw, gh = self.width(), self.height()
        if anchor == "caret":
            pos_x = max(wL + 8, min(ref_x, wR - gw - 8))
            pos_y = ref_y + 6
            if pos_y + gh > wB:
                pos_y = max(wT + 8, (ref_y - caret_h) - gh - 6)
        else:
            pos_x = ref_x + 14
            pos_y = ref_y + 14
            if pos_x + gw > wR:
                pos_x = ref_x - gw - 8
            if pos_y + gh > wB:
                pos_y = ref_y - gh - 8
            pos_x = max(wL + 8, min(pos_x, wR - gw - 8))
            pos_y = max(wT + 8, min(pos_y, wB - gh - 8))

        self.move(pos_x, pos_y)
        self.show()

        hwnd = int(self.winId())
        # HWND_TOPMOST (-1), SWP_NOSIZE | SWP_NOMOVE | SWP_NOACTIVATE | SWP_SHOWWINDOW = 0x0053
        user32.SetWindowPos(hwnd, -1, 0, 0, 0, 0, 0x0053)

        self.hide_timer.start(duration)

    def hide_toast(self):
        self.hide_timer.stop()
        self.hide()


class NotificationTrayController:
    def __init__(self, app: QApplication, toast: ModernWhiteToast):
        self.app = app
        self.toast = toast
        self.tray = QSystemTrayIcon(resolve_notification_icon(), self.app)
        self.tray.setToolTip("Raymond 独立通知中心 (端口 15057)")

        self.menu = QMenu()
        self.menu.setStyleSheet("""
            QMenu {
                background-color: #FFFFFF;
                border: 1px solid #CBD5E1;
                border-radius: 8px;
                padding: 4px;
            }
            QMenu::item {
                padding: 6px 18px;
                border-radius: 5px;
                color: #1E293B;
            }
            QMenu::item:selected {
                background-color: #EFF6FF;
                color: #1D4ED8;
            }
        """)

        act_test = self.menu.addAction("🔔 测试通知气泡")
        act_test_ding = self.menu.addAction("🔊 测试提示音 (叮)")
        act_reload = self.menu.addAction("🔄 重载通知中心")
        self.menu.addSeparator()
        act_exit = self.menu.addAction("❌ 退出通知中心")

        act_test.triggered.connect(self.test_toast)
        act_test_ding.triggered.connect(self.test_ding)
        act_reload.triggered.connect(self.reload_service)
        act_exit.triggered.connect(self.exit_service)

        self.tray.setContextMenu(self.menu)
        self.tray.activated.connect(self.on_tray_activated)
        self.tray.show()

    def on_tray_activated(self, reason):
        if reason == TRAY_TRIGGER:
            self.test_toast()

    def test_toast(self):
        self.toast.show_toast({
            "text": "✅ Raymond 独立通知中心 (127.0.0.1:15057) 运行正常！",
            "duration": 1800,
            "type": "info"
        })

    def test_ding(self):
        self.toast.show_toast({
            "text": "🔔 提示音测试 (叮)",
            "duration": 1400,
            "type": "info",
            "sound": "ding"
        })

    def reload_service(self):
        cleanup_mutex()
        pyw = sys.executable
        if pyw.lower().endswith("python.exe"):
            cand = Path(pyw).with_name("pythonw.exe")
            if cand.exists():
                pyw = str(cand)
        creation_flags = getattr(subprocess, "CREATE_NO_WINDOW", 0x08000000)
        subprocess.Popen([pyw, str(Path(__file__).resolve())], cwd=str(SCRIPT_DIR), creationflags=creation_flags)
        self.tray.hide()
        self.app.quit()

    def exit_service(self):
        self.tray.hide()
        cleanup_mutex()
        self.app.quit()


# ------------------------------------------------------------------------------
# 5. Local HTTP Control Server (127.0.0.1:15057)
# ------------------------------------------------------------------------------
class NotificationHandler(BaseHTTPRequestHandler):
    def log_message(self, format, *args):
        pass

    def _send_ok(self, body: str = "OK"):
        data = body.encode("utf-8")
        self.send_response(200)
        self.send_header("Content-Type", "text/plain; charset=utf-8")
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)

    def do_GET(self):
        if self.path == "/ping":
            self._send_ok("OK")
        else:
            self._send_ok("READY")

    def do_POST(self):
        content_len = int(self.headers.get("Content-Length", 0))
        raw = self.rfile.read(content_len).decode("utf-8", errors="ignore") if content_len > 0 else "{}"
        if self.path == "/toast":
            try:
                data = json.loads(raw)
                if isinstance(data, dict):
                    g_bridge.show_toast_signal.emit(data)
            except Exception as e:
                log(f"Invalid toast json: {e}")
            self._send_ok("OK")
        elif self.path == "/sound":
            sound_name = "ding"
            try:
                data = json.loads(raw) if raw.strip() else {}
                if isinstance(data, dict):
                    parsed = SoundPlayer.parse_sound_name(data.get("sound", "ding"))
                    sound_name = parsed or "ding"
            except Exception as e:
                log(f"Invalid sound json: {e}")
            g_bridge.play_sound_signal.emit(sound_name)
            self._send_ok("OK")
        elif self.path == "/hide_toast":
            g_bridge.hide_toast_signal.emit()
            self._send_ok("OK")
        else:
            self._send_ok("OK")


def run_http_server():
    server = HTTPServer(("127.0.0.1", PORT), NotificationHandler)
    server.serve_forever()


def main():
    try:
        SoundPlayer.ensure_ding_wav()
    except Exception as e:
        log(f"Failed to prebuild ding wav: {e}")

    app = QApplication(sys.argv)
    app.setQuitOnLastWindowClosed(False)
    app.setWindowIcon(resolve_notification_icon())

    toast = ModernWhiteToast()
    g_bridge.show_toast_signal.connect(toast.show_toast)
    g_bridge.hide_toast_signal.connect(toast.hide_toast)
    g_bridge.play_sound_signal.connect(SoundPlayer.play)

    tray_ctrl = NotificationTrayController(app, toast)

    t = threading.Thread(target=run_http_server, daemon=True)
    t.start()

    sys.exit(app.exec())


if __name__ == "__main__":
    main()