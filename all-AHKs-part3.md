# Hotkey-R Codebase — 第 3/3 卷 (完整模块化代码归档)

> **生成时间**：2026-12-21 03:04:05  
> **根目录位置**：`C:\Users\raymond\Desktop\Hotkey-R`  
> **当前分卷**：`all-AHKs-part3.md`（序号 **27 ~ 38** | **12** 个文件 | **7005** 行 | 源码大小 **263.04 KB**）  
> **全局总计**：共 **3** 卷 | **38** 个模块与脚本 | 总行数：**23825** 行 | 源码总大小：**902.91 KB**  

---

## 📦 分卷总览 (Volume Map)

| 分卷 | 文件名 | 序号范围 | 文件数 | 代码行数 | 源码大小 (KB) |
| :---: | :--- | :---: | :---: | :---: | :---: |
| 1/3 | `all-AHKs-part1.md` | 01 ~ 15 | 15 | 6676 | 280.16 |
| 2/3 | `all-AHKs-part2.md` | 16 ~ 26 | 11 | 10144 | 359.71 |
| 3/3 | `all-AHKs-part3.md` **(当前卷)** | 27 ~ 38 | 12 | 7005 | 263.04 |

---

## 📑 本卷模块与文件索引 (Part 3/3)

| 序号 | 文件名 | 相对路径 | 文件类型 | 大小 (KB) | 代码行数 |
| :---: | :--- | :--- | :---: | :---: | :---: |
| 27 | `notification_server.py` | `Z-Modules\notification_server.py` | Python 脚本 | 21.82 | 576 |
| 28 | `pinned_cluster_config.json` | `Z-Modules\pinned_cluster_config.json` | JSON 配置文件 | 0.03 | 3 |
| 29 | `pinned_cluster_server.py` | `Z-Modules\pinned_cluster_server.py` | Python 脚本 | 44.63 | 1215 |
| 30 | `window_list_config.json` | `Z-Modules\window_list_config.json` | JSON 配置文件 | 0.05 | 4 |
| 31 | `window_list_server.py` | `Z-Modules\window_list_server.py` | Python 脚本 | 93.93 | 2398 |
| 32 | `icon_layout.py` | `Z-Modules\icon_layout\icon_layout.py` | Python 脚本 | 53.15 | 1386 |
| 33 | `icon_layout_config.json` | `Z-Modules\icon_layout\icon_layout_config.json` | JSON 配置文件 | 0.15 | 8 |
| 34 | `run_test_Python.bat` | `Z-Modules\icon_layout\run_test_Python.bat` | Windows 批处理 | 2.01 | 75 |
| 35 | `run_symbol.vbs` | `Z-Modules\symbol-input\run_symbol.vbs` | VBScript 脚本 | 0.4 | 13 |
| 36 | `run_test_Python.bat` | `Z-Modules\symbol-input\run_test_Python.bat` | Windows 批处理 | 1.8 | 70 |
| 37 | `symbol_input.py` | `Z-Modules\symbol-input\symbol_input.py` | Python 脚本 | 42.82 | 1111 |
| 38 | `symbols_config.json` | `Z-Modules\symbol-input\symbols_config.json` | JSON 配置文件 | 2.26 | 146 |

---

## 💻 本卷代码正文详情 (Part 3/3)

### 27. `Z-Modules\notification_server.py`

* **文件名**：`notification_server.py`
* **相对路径**：`Z-Modules\notification_server.py`
* **绝对路径**：`C:\Users\raymond\Desktop\Hotkey-R\Z-Modules\notification_server.py`
* **文件类型**：Python 脚本 (`.py`)
* **代码行数**：576 行

````python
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
````

---

### 28. `Z-Modules\pinned_cluster_config.json`

* **文件名**：`pinned_cluster_config.json`
* **相对路径**：`Z-Modules\pinned_cluster_config.json`
* **绝对路径**：`C:\Users\raymond\Desktop\Hotkey-R\Z-Modules\pinned_cluster_config.json`
* **文件类型**：JSON 配置文件 (`.json`)
* **代码行数**：3 行

````json
{
  "transparency": 95
}
````

---

### 29. `Z-Modules\pinned_cluster_server.py`

* **文件名**：`pinned_cluster_server.py`
* **相对路径**：`Z-Modules\pinned_cluster_server.py`
* **绝对路径**：`C:\Users\raymond\Desktop\Hotkey-R\Z-Modules\pinned_cluster_server.py`
* **文件类型**：Python 脚本 (`.py`)
* **代码行数**：1215 行

````python
# -*- coding: utf-8 -*-
"""
Pinned Radial Cluster Window Service for Hotkey-R Project
Path: Z-Modules/pinned_cluster_server.py
Port: 127.0.0.1:15060
"""

import os
import re
import sys
import json
import time
import socket
import atexit
import subprocess
import threading
from pathlib import Path
from http.server import HTTPServer, BaseHTTPRequestHandler

import ctypes
from ctypes import wintypes

PORT = 15060
DEFAULT_TRANSPARENCY = 30      # Default 30% transparency (70% opacity)
EDGE_PADDING = 10              # Strict 10px padding around icon bounding box
WINDOW_TITLE = "RaymondPinnedCluster"
ACTION_MSG_NAME = "RAYMOND_PINNED_CLUSTER_ACTION"

SCRIPT_DIR = Path(__file__).resolve().parent
PROJECT_DIR = SCRIPT_DIR.parent
CONFIG_FILE = SCRIPT_DIR / "pinned_cluster_config.json"
ACTION_FILE = SCRIPT_DIR / "pinned_action.json"
MUTEX_NAME = "Local\\Raymond_PinnedClusterService_Mutex_15060"

# ------------------------------------------------------------------------------
# 1. Win32 API & Single Instance Guard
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

user32.MonitorFromPoint.argtypes = [wintypes.POINT, wintypes.DWORD]
user32.MonitorFromPoint.restype = wintypes.HMONITOR
user32.GetMonitorInfoW.argtypes = [wintypes.HMONITOR, ctypes.POINTER(MONITORINFOEXW)]
user32.GetMonitorInfoW.restype = wintypes.BOOL
user32.GetCursorPos.argtypes = [ctypes.POINTER(wintypes.POINT)]
user32.GetCursorPos.restype = wintypes.BOOL
user32.SetWindowPos.argtypes = [
    wintypes.HWND, wintypes.HWND,
    ctypes.c_int, ctypes.c_int, ctypes.c_int, ctypes.c_int,
    wintypes.UINT
]
user32.SetWindowPos.restype = wintypes.BOOL
user32.GetWindowLongPtrW.argtypes = [wintypes.HWND, ctypes.c_int]
user32.GetWindowLongPtrW.restype = ctypes.c_ssize_t
user32.SetWindowLongPtrW.argtypes = [wintypes.HWND, ctypes.c_int, ctypes.c_ssize_t]
user32.SetWindowLongPtrW.restype = ctypes.c_ssize_t
user32.RegisterWindowMessageW.argtypes = [wintypes.LPCWSTR]
user32.RegisterWindowMessageW.restype = wintypes.UINT
user32.PostMessageW.argtypes = [wintypes.HWND, wintypes.UINT, wintypes.WPARAM, wintypes.LPARAM]
user32.PostMessageW.restype = wintypes.BOOL
user32.IsWindow.argtypes = [wintypes.HWND]
user32.IsWindow.restype = wintypes.BOOL

WM_PINNED_ACTION = user32.RegisterWindowMessageW(ACTION_MSG_NAME)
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

    g_mutex = kernel32.CreateMutexW(None, True, MUTEX_NAME)
    if ctypes.get_last_error() == 183:
        sys.exit(0)


enforce_strict_single_instance()


def cleanup_mutex():
    global g_mutex
    if g_mutex:
        kernel32.CloseHandle(g_mutex)
        g_mutex = None


atexit.register(cleanup_mutex)


# ------------------------------------------------------------------------------
# 2. Qt Adaptive Import (PySide6 / PyQt6 / PyQt5)
# ------------------------------------------------------------------------------
try:
    from PySide6 import QtCore, QtGui, QtWidgets
    from PySide6.QtCore import Qt, QTimer, Signal, QRect
    from PySide6.QtWidgets import (
        QApplication, QWidget, QVBoxLayout, QHBoxLayout, QLabel,
        QPushButton, QMenu, QSystemTrayIcon, QSlider, QFrame
    )
    from PySide6.QtGui import QIcon, QFont, QCursor, QColor, QPixmap, QPainter, QBrush
except ImportError:
    try:
        from PyQt6 import QtCore, QtGui, QtWidgets
        from PyQt6.QtCore import Qt, QTimer, pyqtSignal as Signal, QRect
        from PyQt6.QtWidgets import (
            QApplication, QWidget, QVBoxLayout, QHBoxLayout, QLabel,
            QPushButton, QMenu, QSystemTrayIcon, QSlider, QFrame
        )
        from PyQt6.QtGui import QIcon, QFont, QCursor, QColor, QPixmap, QPainter, QBrush
    except ImportError:
        from PyQt5 import QtCore, QtGui, QtWidgets
        from PyQt5.QtCore import Qt, QTimer, pyqtSignal as Signal, QRect
        from PyQt5.QtWidgets import (
            QApplication, QWidget, QVBoxLayout, QHBoxLayout, QLabel,
            QPushButton, QMenu, QSystemTrayIcon, QSlider, QFrame
        )
        from PyQt5.QtGui import QIcon, QFont, QCursor, QColor, QPixmap, QPainter, QBrush

if hasattr(Qt, "WindowType"):
    FLAG_POPUP = (
        Qt.WindowType.FramelessWindowHint
        | Qt.WindowType.WindowStaysOnTopHint
        | Qt.WindowType.Tool
    )
    if hasattr(Qt.WindowType, "WindowDoesNotAcceptFocus"):
        FLAG_POPUP |= Qt.WindowType.WindowDoesNotAcceptFocus
    WA_TRANSLUCENT = Qt.WidgetAttribute.WA_TranslucentBackground
    CURSOR_POINTER = Qt.CursorShape.PointingHandCursor
    CURSOR_SIZEALL = Qt.CursorShape.SizeAllCursor
    MOUSE_LEFT = Qt.MouseButton.LeftButton
    MOUSE_RIGHT = Qt.MouseButton.RightButton
    TRAY_TRIGGER = QSystemTrayIcon.ActivationReason.Trigger
    ORIENT_HORIZONTAL = Qt.Orientation.Horizontal
    ALIGN_CENTER = Qt.AlignmentFlag.AlignCenter
    SMOOTH_TRANSFORM = Qt.TransformationMode.SmoothTransformation
    KEEP_ASPECT = Qt.AspectRatioMode.KeepAspectRatio
else:
    FLAG_POPUP = Qt.FramelessWindowHint | Qt.WindowStaysOnTopHint | Qt.Tool
    if hasattr(Qt, "WindowDoesNotAcceptFocus"):
        FLAG_POPUP |= Qt.WindowDoesNotAcceptFocus
    WA_TRANSLUCENT = Qt.WA_TranslucentBackground
    CURSOR_POINTER = Qt.PointingHandCursor
    CURSOR_SIZEALL = Qt.SizeAllCursor
    MOUSE_LEFT = Qt.LeftButton
    MOUSE_RIGHT = Qt.RightButton
    TRAY_TRIGGER = QSystemTrayIcon.Trigger
    ORIENT_HORIZONTAL = Qt.Horizontal
    ALIGN_CENTER = Qt.AlignCenter
    SMOOTH_TRANSFORM = Qt.SmoothTransformation
    KEEP_ASPECT = Qt.KeepAspectRatio

FONT_STYLE_BASE = 'font-family: "Consolas", "Microsoft YaHei UI", monospace;'
PALETTE_BLACK = "#18181B"
PALETTE_ROSE = "#E11D48"
PALETTE_ROSE_LIGHT = "#FB7185"
PALETTE_ORANGE = "#C2410C"
PALETTE_ORANGE_LIGHT = "#FB923C"
BLOOD_ORANGE = "#FF4500"
BLOOD_ORANGE_HOVER = "#FF6A33"
BLOOD_ORANGE_ACTIVE = "#DC2626"


def make_ui_font(pt_size: float, bold: bool = False) -> QFont:
    f = QFont()
    f.setFamilies(["Consolas", "Microsoft YaHei UI"])
    f.setPointSizeF(pt_size)
    if bold:
        f.setBold(True)
    return f


def clamp_transparency(val: int) -> int:
    try:
        v = int(val)
    except Exception:
        v = DEFAULT_TRANSPARENCY
    return max(0, min(95, v))


def load_saved_transparency() -> int:
    if CONFIG_FILE.exists():
        try:
            data = json.loads(CONFIG_FILE.read_text(encoding="utf-8"))
            if isinstance(data, dict) and "transparency" in data:
                return clamp_transparency(data["transparency"])
        except Exception:
            pass
    return DEFAULT_TRANSPARENCY


def save_transparency_config(transparency: int):
    try:
        data = {}
        if CONFIG_FILE.exists():
            try:
                old = json.loads(CONFIG_FILE.read_text(encoding="utf-8"))
                if isinstance(old, dict):
                    data = old
            except Exception:
                pass
        data["transparency"] = clamp_transparency(transparency)
        CONFIG_FILE.write_text(json.dumps(data, indent=2, ensure_ascii=False), encoding="utf-8")
    except Exception:
        pass


def resolve_tray_icon() -> QIcon:
    candidates = [
        PROJECT_DIR / "Z-Resources" / "photo" / "padlock.png",
        PROJECT_DIR / "photo" / "padlock.png",
        PROJECT_DIR / "Z-Resources" / "photo" / "raymond.png",
    ]
    for p in candidates:
        if p.exists():
            ico = QIcon(str(p))
            if not ico.isNull():
                return ico

    pm = QPixmap(32, 32)
    pm.fill(Qt.GlobalColor.transparent if hasattr(Qt, "GlobalColor") else Qt.transparent)
    painter = QPainter(pm)
    painter.setRenderHint(
        QPainter.RenderHint.Antialiasing if hasattr(QPainter, "RenderHint") else QPainter.Antialiasing
    )
    painter.setBrush(QBrush(QColor(PALETTE_BLACK)))
    painter.setPen(Qt.PenStyle.NoPen if hasattr(Qt, "PenStyle") else Qt.NoPen)
    painter.drawRoundedRect(4, 12, 24, 16, 4, 4)
    painter.setBrush(QBrush(QColor(PALETTE_ROSE)))
    painter.drawRoundedRect(10, 4, 12, 10, 5, 5)
    painter.end()
    return QIcon(pm)


def _resolve_icon_candidate(raw_token: str) -> str:
    """Resolve an AHK icon filename or relative path fragment to an existing image file."""
    cleaned = raw_token.strip().strip('"').strip("'").lstrip("\\/")
    if not cleaned:
        return ""

    # Normalize relative fragments such as "Z-Resources\photo\foo.png" or "photo\foo.png"
    rel_path = Path(cleaned)
    candidates = []
    if rel_path.is_absolute():
        candidates.append(rel_path)
    else:
        candidates.append(PROJECT_DIR / rel_path)
        name_only = rel_path.name
        candidates.extend([
            PROJECT_DIR / "Z-Resources" / "photo" / name_only,
            PROJECT_DIR / "photo" / name_only,
            PROJECT_DIR / name_only,
        ])

    for cand in candidates:
        if cand.is_file():
            return str(cand)
    return ""


def _parse_ahk_icon_map(site_cfg_path: Path) -> dict:
    """Parse ICON_* definitions (both ResolveIconPath(...) and direct paths) from SiteConfigs.ahk."""
    icons_map = {}
    if not site_cfg_path.exists():
        return icons_map

    text = site_cfg_path.read_text(encoding="utf-8", errors="ignore")
    # Strip single-line ';' comments so commented paths don't interfere
    text_no_comments = re.sub(r'(?m)(?:^|\s);[^\r\n]*', '', text)

    # 1. Match single-line or multi-line ResolveIconPath("a.png", ... "b.png")
    resolve_pat = re.compile(
        r'(?:global\s+)?(ICON_[A-Za-z0-9_]+)\s*:=\s*ResolveIconPath\s*\((.*?)\)',
        re.DOTALL,
    )
    for m in resolve_pat.finditer(text_no_comments):
        var_name = m.group(1)
        args_body = m.group(2)
        for qm in re.finditer(r'"([^"\r\n]+)"', args_body):
            resolved = _resolve_icon_candidate(qm.group(1))
            if resolved:
                icons_map[var_name] = resolved
                break

    # 2. Fallback: direct path assignments containing image filenames (e.g. A_ScriptDir "\...\foo.png")
    direct_pat = re.compile(
        r'(?:global\s+)?(ICON_[A-Za-z0-9_]+)\s*:=\s*([^\r\n]+)'
    )
    for m in direct_pat.finditer(text_no_comments):
        var_name = m.group(1)
        if var_name in icons_map:
            continue
        rhs = m.group(2)
        for qm in re.finditer(r'"([^"\r\n]+\.(?:png|ico|jpg|jpeg|bmp|webp))"', rhs, re.IGNORECASE):
            resolved = _resolve_icon_candidate(qm.group(1))
            if resolved:
                icons_map[var_name] = resolved
                break

    return icons_map


# ------------------------------------------------------------------------------
# 3. Fallback AHK Cluster Definition Loader (Syncs with Settings/SiteConfigs/RadialCluster)
# ------------------------------------------------------------------------------
def load_cluster_items_from_ahk() -> list:
    settings_path = PROJECT_DIR / "Z-Config" / "Settings.ahk"
    site_cfg_path = PROJECT_DIR / "Z-Config" / "SiteConfigs.ahk"
    cluster_path = PROJECT_DIR / "Z-Lib" / "RadialCluster.ahk"

    vars_map = {}
    if settings_path.exists():
        text = settings_path.read_text(encoding="utf-8", errors="ignore")
        for m in re.finditer(r'global\s+(CFG_[A-Za-z0-9_]+)\s*:=\s*([^\r\n;]+)', text):
            name = m.group(1)
            raw_val = m.group(2).strip()
            if raw_val.startswith('"') and raw_val.endswith('"'):
                vars_map[name] = raw_val.strip('"')
            else:
                try:
                    vars_map[name] = int(raw_val)
                except ValueError:
                    vars_map[name] = raw_val

    icons_map = _parse_ahk_icon_map(site_cfg_path)

    items = []
    if cluster_path.exists():
        text = cluster_path.read_text(encoding="utf-8", errors="ignore")
        pattern = re.compile(
            r'this\.AddItem\(\s*"([^"]+)"\s*,\s*"([^"]+)"\s*,\s*(ICON_[A-Za-z0-9_]+)\s*,'
            r'\s*(CFG_[A-Za-z0-9_]+)\s*,\s*(CFG_[A-Za-z0-9_]+)\s*,\s*"([^"]*)"\s*,'
            r'\s*"([^"]*)"\s*(?:,\s*"([^"]*)")?\s*(?:,\s*"([^"]*)")?\s*(?:,\s*(true|false))?'
        )
        for m in pattern.finditer(text):
            item_id = m.group(1)
            if item_id == "original":
                continue
            title = m.group(2)
            icon_var = m.group(3)
            off_x = vars_map.get(m.group(4), 0)
            off_y = vars_map.get(m.group(5), 0)
            size_opt = m.group(8) or "h44 w-1"
            fallback = m.group(9) or item_id
            is_special = (m.group(10) == "true")

            if not isinstance(off_x, int) or not isinstance(off_y, int):
                continue
            if off_y >= 230:
                continue

            h_match = re.search(r'h(\d+)', size_opt)
            target_h = int(h_match.group(1)) if h_match else 44
            icon_path = icons_map.get(icon_var, "")

            w, h = target_h, target_h
            if icon_path and os.path.exists(icon_path):
                pm = QPixmap(icon_path)
                if not pm.isNull() and pm.height() > 0:
                    w = max(16, int(round(pm.width() * (target_h / pm.height()))))
                    h = target_h

            rel_x = off_x - w if is_special else off_x
            rel_y = off_y - (h // 2) if is_special else off_y

            items.append({
                "id": item_id,
                "title": title,
                "icon_path": icon_path,
                "x": rel_x,
                "y": rel_y,
                "w": w,
                "h": h,
                "fallback": fallback,
            })

    if not any(it["id"] == "padlock" for it in items):
        pad_path = ""
        for base in (PROJECT_DIR / "Z-Resources" / "photo", PROJECT_DIR / "photo"):
            cand = base / "padlock.png"
            if cand.exists():
                pad_path = str(cand)
                break
        items.append({
            "id": "padlock",
            "title": "Unpin Cluster",
            "icon_path": pad_path,
            "x": 182,
            "y": -162,
            "w": 42,
            "h": 42,
            "fallback": "Lock",
        })

    return items


# ------------------------------------------------------------------------------
# 4. Interactive Cluster Icon Widget
# ------------------------------------------------------------------------------
class ClusterIconButton(QLabel):
    clicked = Signal(str, str)  # (item_id, "left" | "right")

    def __init__(self, item: dict, is_dark: bool = True, parent=None):
        super().__init__(parent)
        self.item_id = item["id"]
        self.item_title = item.get("title", self.item_id)
        self.icon_path = item.get("icon_path", "")
        self.fallback = item.get("fallback", self.item_id)
        self.target_w = max(16, int(item.get("w", 44)))
        self.target_h = max(16, int(item.get("h", 44)))
        self.is_dark = is_dark

        self.setFixedSize(self.target_w, self.target_h)
        self.setAlignment(ALIGN_CENTER)
        self.setCursor(CURSOR_POINTER)
        self.setToolTip(
            "取消固定并关闭窗口" if self.item_id == "padlock" else self.item_title
        )

        self._load_visual()
        self.update_theme(is_dark)

    def _load_visual(self):
        resolved_path = self.icon_path
        if not (resolved_path and os.path.exists(resolved_path)) and resolved_path:
            resolved_path = _resolve_icon_candidate(os.path.basename(resolved_path))

        if resolved_path and os.path.exists(resolved_path):
            pm = QPixmap(resolved_path)
            if not pm.isNull():
                scaled = pm.scaled(
                    self.target_w,
                    self.target_h,
                    KEEP_ASPECT,
                    SMOOTH_TRANSFORM,
                )
                self.setPixmap(scaled)
                return
        self.setText(self.fallback)
        self.setFont(make_ui_font(8.0, bold=True))
        self.setMaximumWidth(16777215)
        self.adjustSize()
        self.setFixedSize(max(self.target_w, self.width() + 6), self.target_h)

    def update_theme(self, is_dark: bool):
        self.is_dark = is_dark
        fg = "#F4F4F5" if is_dark else PALETTE_BLACK
        hover_bg = (
            "rgba(244, 63, 94, 48)"
            if self.item_id == "padlock"
            else ("rgba(255, 255, 255, 32)" if is_dark else "rgba(24, 24, 27, 20)")
        )
        self.setStyleSheet(f"""
            QLabel {{
                {FONT_STYLE_BASE}
                color: {fg};
                background-color: transparent;
                border-radius: 7px;
            }}
            QLabel:hover {{
                background-color: {hover_bg};
            }}
        """)

    def mousePressEvent(self, event):
        btn = event.button()
        if btn in (MOUSE_LEFT, MOUSE_RIGHT):
            event.accept()
            return
        super().mousePressEvent(event)

    def mouseReleaseEvent(self, event):
        btn = event.button()
        if btn == MOUSE_LEFT:
            event.accept()
            if self.rect().contains(event.pos()):
                self.clicked.emit(self.item_id, "left")
            return
        if btn == MOUSE_RIGHT:
            event.accept()
            if self.rect().contains(event.pos()):
                self.clicked.emit(self.item_id, "right")
            return
        super().mouseReleaseEvent(event)


# ------------------------------------------------------------------------------
# 5. Thread-Safe HTTP Bridge & Pinned Cluster Window
# ------------------------------------------------------------------------------
class PinnedBridge(QtCore.QObject):
    show_signal = Signal(dict)
    move_signal = Signal(dict)
    hide_signal = Signal()
    toggle_setting_signal = Signal()


g_bridge = PinnedBridge()


class PinnedClusterWindow(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle(WINDOW_TITLE)
        self.setWindowFlags(FLAG_POPUP)
        self.setAttribute(WA_TRANSLUCENT)
        self.setMouseTracking(True)

        self.transparency = load_saved_transparency()
        self.is_setting_open = False
        self.ahk_hwnd = 0
        self.icon_widgets = []

        self._is_dragging = False
        self._drag_offset = None

        self.save_config_timer = QTimer(self)
        self.save_config_timer.setSingleShot(True)
        self.save_config_timer.timeout.connect(
            lambda: save_transparency_config(self.transparency)
        )

        self.init_ui()
        self.apply_transparency_theme(self.transparency, save=False)

    def init_ui(self):
        outer = QVBoxLayout(self)
        outer.setContentsMargins(0, 0, 0, 0)
        outer.setSpacing(0)

        self.card = QWidget(self)
        self.card.setObjectName("mainCard")
        self.card.setMouseTracking(True)
        outer.addWidget(self.card)

        # Top-right borderless "setting" text button in blood-orange color
        self.setting_btn = QPushButton("setting", self.card)
        self.setting_btn.setFlat(True)
        self.setting_btn.setCursor(CURSOR_POINTER)
        self.setting_btn.setToolTip("Setting (\u900f\u660e\u5ea6\u8c03\u8282)")
        self.setting_btn.setFont(make_ui_font(8.5, bold=True))
        self.setting_btn.adjustSize()
        self.setting_btn.setFixedSize(max(48, self.setting_btn.width() + 2), 20)
        self.setting_btn.clicked.connect(self.toggle_setting_panel)

        # Collapsible Setting Panel (opens right below the top-right "setting" text)
        self.setting_panel = QFrame(self.card)
        self.setting_panel.setObjectName("settingPanel")
        self.setting_panel.setVisible(False)
        self.setting_panel.setFixedSize(256, 92)

        cp_layout = QVBoxLayout(self.setting_panel)
        cp_layout.setContentsMargins(10, 8, 10, 8)
        cp_layout.setSpacing(6)

        cp_top = QHBoxLayout()
        cp_top.setContentsMargins(0, 0, 0, 0)
        cp_top.setSpacing(6)

        self.cp_title_lbl = QLabel("Setting \u00b7 \u900f\u660e\u5ea6", self.setting_panel)
        self.cp_title_lbl.setFont(make_ui_font(8.5, bold=True))

        self.opacity_val_lbl = QLabel("", self.setting_panel)
        self.opacity_val_lbl.setFont(make_ui_font(8.0, bold=True))

        cp_top.addWidget(self.cp_title_lbl)
        cp_top.addStretch(1)
        cp_top.addWidget(self.opacity_val_lbl)
        cp_layout.addLayout(cp_top)

        self.opacity_slider = QSlider(ORIENT_HORIZONTAL, self.setting_panel)
        self.opacity_slider.setRange(0, 95)
        self.opacity_slider.setSingleStep(1)
        self.opacity_slider.setPageStep(5)
        self.opacity_slider.setValue(self.transparency)
        self.opacity_slider.setCursor(CURSOR_POINTER)
        self.opacity_slider.valueChanged.connect(self.on_opacity_slider_changed)
        cp_layout.addWidget(self.opacity_slider)

        preset_row = QHBoxLayout()
        preset_row.setContentsMargins(0, 0, 0, 0)
        preset_row.setSpacing(4)

        presets = [
            ("0%\u767d", 0),
            ("20%", 20),
            ("30%", 30),
            ("50%", 50),
            ("80%", 80),
        ]
        self.preset_buttons = []
        for label_txt, preset_val in presets:
            btn = QPushButton(label_txt, self.setting_panel)
            btn.setCursor(CURSOR_POINTER)
            btn.setFont(make_ui_font(7.5, bold=True))
            btn.clicked.connect(
                lambda checked=False, v=preset_val: self.set_transparency_from_preset(v)
            )
            preset_row.addWidget(btn)
            self.preset_buttons.append((btn, preset_val))

        cp_layout.addLayout(preset_row)

    def _apply_noactivate_topmost(self):
        hwnd = int(self.winId()) if self.winId() else 0
        if not hwnd:
            return
        GWL_EXSTYLE = -20
        WS_EX_TOPMOST = 0x00000008
        WS_EX_TOOLWINDOW = 0x00000080
        WS_EX_NOACTIVATE = 0x08000000
        ex_style = user32.GetWindowLongPtrW(hwnd, GWL_EXSTYLE)
        new_style = ex_style | WS_EX_TOPMOST | WS_EX_TOOLWINDOW | WS_EX_NOACTIVATE
        if new_style != ex_style:
            user32.SetWindowLongPtrW(hwnd, GWL_EXSTYLE, new_style)
        # HWND_TOPMOST (-1), SWP_NOSIZE(0x01) | SWP_NOMOVE(0x02) | SWP_NOACTIVATE(0x10) | SWP_SHOWWINDOW(0x40) = 0x0053
        user32.SetWindowPos(hwnd, -1, 0, 0, 0, 0, 0x0053)

    def _clamp_to_cursor_screen(self, desired_x: int, desired_y: int, card_w: int, card_h: int):
        """
        Strictly clamp the window rect within the available work area of the monitor
        where the mouse cursor is currently located, preventing any edge overflow.
        """
        q_pos = QCursor.pos()
        screen = QApplication.screenAt(q_pos) or QApplication.primaryScreen()
        if screen is not None:
            avail = screen.availableGeometry()
            wL = avail.left()
            wT = avail.top()
            wR = avail.left() + avail.width()
            wB = avail.top() + avail.height()
        else:
            pt = wintypes.POINT()
            user32.GetCursorPos(ctypes.byref(pt))
            hmon = user32.MonitorFromPoint(pt, 2)
            mi = MONITORINFOEXW()
            mi.cbSize = ctypes.sizeof(MONITORINFOEXW)
            if user32.GetMonitorInfoW(hmon, ctypes.byref(mi)):
                wL, wT, wR, wB = mi.rcWork.left, mi.rcWork.top, mi.rcWork.right, mi.rcWork.bottom
            else:
                wL, wT, wR, wB = 0, 0, 1920, 1080

        margin = 6
        max_x = max(wL + margin, wR - card_w - margin)
        max_y = max(wT + margin, wB - card_h - margin)
        clamped_x = max(wL + margin, min(desired_x, max_x))
        clamped_y = max(wT + margin, min(desired_y, max_y))
        return clamped_x, clamped_y

    def rebuild_icons(self, items: list):
        for w in self.icon_widgets:
            w.hide()
            w.deleteLater()
        self.icon_widgets.clear()

        if not items:
            items = load_cluster_items_from_ahk()

        valid_items = [
            it for it in items
            if int(it.get("w", 0)) > 0 and int(it.get("h", 0)) > 0
        ]
        if not valid_items:
            return None

        min_x = min(int(it["x"]) for it in valid_items)
        min_y = min(int(it["y"]) for it in valid_items)
        max_x = max(int(it["x"]) + int(it["w"]) for it in valid_items)
        max_y = max(int(it["y"]) + int(it["h"]) for it in valid_items)

        content_w = max_x - min_x
        content_h = max_y - min_y

        card_w = content_w + EDGE_PADDING * 2
        card_h = content_h + EDGE_PADDING * 2

        is_dark = (self.transparency > 0)
        placed_rects = []

        for it in valid_items:
            lx = EDGE_PADDING + (int(it["x"]) - min_x)
            ly = EDGE_PADDING + (int(it["y"]) - min_y)
            btn = ClusterIconButton(it, is_dark=is_dark, parent=self.card)
            btn.move(lx, ly)
            btn.clicked.connect(self.on_icon_clicked)
            btn.show()
            self.icon_widgets.append(btn)
            placed_rects.append(QRect(lx, ly, btn.width(), btn.height()))

        # Place borderless blood-orange "setting" text in top-right corner (10px from top & right edges)
        sb_w = self.setting_btn.width()
        sb_h = self.setting_btn.height()
        sb_x = card_w - EDGE_PADDING - sb_w
        sb_y = EDGE_PADDING
        sb_rect = QRect(sb_x - 3, sb_y - 3, sb_w + 6, sb_h + 6)

        # If top-right corner ever collides with an icon, shift left to nearest free slot
        if any(sb_rect.intersects(r) for r in placed_rects):
            for step_x in range(sb_x - 8, EDGE_PADDING, -8):
                cand_rect = QRect(step_x - 3, sb_y - 3, sb_w + 6, sb_h + 6)
                if not any(cand_rect.intersects(r) for r in placed_rects):
                    sb_x = step_x
                    break

        self.setting_btn.move(sb_x, sb_y)
        self.setting_btn.raise_()

        # Position collapsible setting panel directly below the top-right "setting" button
        sp_w = self.setting_panel.width()
        sp_x = max(EDGE_PADDING, min(card_w - EDGE_PADDING - sp_w, sb_x + sb_w - sp_w))
        sp_y = sb_y + sb_h + 6
        self.setting_panel.move(sp_x, sp_y)
        self.setting_panel.raise_()

        self.card.setFixedSize(card_w, card_h)
        self.setFixedSize(card_w, card_h)

        return min_x, min_y, card_w, card_h

    def show_cluster(self, payload: dict):
        if "ahk_hwnd" in payload:
            try:
                self.ahk_hwnd = int(payload["ahk_hwnd"])
            except Exception:
                pass

        items = payload.get("items") or []
        anchor_x = int(payload.get("anchor_x", 0))
        anchor_y = int(payload.get("anchor_y", 0))

        # Toggle off if already visible and user clicks padlock again
        if payload.get("toggle", False) and self.isVisible():
            self.hide_cluster()
            return

        bounds = self.rebuild_icons(items)
        if not bounds:
            return
        min_x, min_y, card_w, card_h = bounds

        if anchor_x == 0 and anchor_y == 0:
            q_pos = QCursor.pos()
            desired_x = q_pos.x() - (card_w // 2)
            desired_y = q_pos.y() - (card_h // 2)
        else:
            desired_x = anchor_x + min_x - EDGE_PADDING
            desired_y = anchor_y + min_y - EDGE_PADDING

        target_x, target_y = self._clamp_to_cursor_screen(desired_x, desired_y, card_w, card_h)
        self.move(target_x, target_y)
        self.show()
        self._apply_noactivate_topmost()

    def move_near_mouse(self, payload: dict):
        """
        When already pinned, move the pinned window near the current mouse position
        and clamp strictly within the mouse's current monitor work area.
        """
        if "ahk_hwnd" in payload:
            try:
                self.ahk_hwnd = int(payload["ahk_hwnd"])
            except Exception:
                pass

        items = payload.get("items") or []
        if items:
            bounds = self.rebuild_icons(items)
            if not bounds:
                return
            _, _, card_w, card_h = bounds
        else:
            if not self.icon_widgets:
                bounds = self.rebuild_icons([])
                if not bounds:
                    return
            card_w = self.width()
            card_h = self.height()

        q_pos = QCursor.pos()
        desired_x = q_pos.x() - (card_w // 2)
        desired_y = q_pos.y() - (card_h // 2)

        target_x, target_y = self._clamp_to_cursor_screen(desired_x, desired_y, card_w, card_h)
        self.move(target_x, target_y)
        if not self.isVisible():
            self.show()
        self._apply_noactivate_topmost()

    def hide_cluster(self):
        self.is_setting_open = False
        self.setting_panel.setVisible(False)
        self._update_setting_btn_style()
        self.hide()

    def on_icon_clicked(self, item_id: str, button: str):
        if item_id == "padlock":
            self.hide_cluster()
            self._dispatch_to_ahk("padlock", "unpin")
            return

        # Keep pinned window visible & topmost, execute AHK action in background
        self._dispatch_to_ahk(item_id, button)
        QTimer.singleShot(40, self._apply_noactivate_topmost)

    def _dispatch_to_ahk(self, item_id: str, button: str):
        try:
            tmp_file = ACTION_FILE.with_suffix(".tmp")
            data = json.dumps(
                {"id": item_id, "button": button, "ts": time.time()},
                ensure_ascii=False,
            )
            tmp_file.write_text(data, encoding="utf-8")
            os.replace(str(tmp_file), str(ACTION_FILE))
        except Exception:
            pass

        if WM_PINNED_ACTION:
            target_hwnd = self.ahk_hwnd if (self.ahk_hwnd and user32.IsWindow(self.ahk_hwnd)) else 0xFFFF
            user32.PostMessageW(target_hwnd, WM_PINNED_ACTION, 0, 0)

    # --- Setting Panel & Borderless Blood-Orange "setting" Text ---
    def toggle_setting_panel(self):
        self.is_setting_open = not self.is_setting_open
        self.setting_panel.setVisible(self.is_setting_open)
        if self.is_setting_open:
            self.setting_panel.raise_()
        self._update_setting_btn_style()

    def _update_setting_btn_style(self):
        text_col = BLOOD_ORANGE_ACTIVE if self.is_setting_open else BLOOD_ORANGE
        self.setting_btn.setStyleSheet(f"""
            QPushButton {{
                {FONT_STYLE_BASE}
                background-color: transparent;
                color: {text_col};
                border: none;
                outline: none;
                padding: 0px 2px;
            }}
            QPushButton:hover {{
                background-color: transparent;
                color: {BLOOD_ORANGE_HOVER};
                border: none;
            }}
            QPushButton:pressed {{
                background-color: transparent;
                color: {BLOOD_ORANGE_ACTIVE};
                border: none;
            }}
        """)

    def on_opacity_slider_changed(self, value: int):
        self.apply_transparency_theme(value, save=True)

    def set_transparency_from_preset(self, value: int):
        clamped = clamp_transparency(value)
        if self.opacity_slider.value() != clamped:
            self.opacity_slider.setValue(clamped)
        else:
            self.apply_transparency_theme(clamped, save=True)

    def apply_transparency_theme(self, transparency: int, save: bool = True):
        t = clamp_transparency(transparency)
        self.transparency = t
        opacity_pct = 100 - t
        is_dark = (t > 0)

        if t == 0:
            self.opacity_val_lbl.setText("0% (\u767d\u5e95)")
        elif t == 95:
            self.opacity_val_lbl.setText("95% (\u6700\u4f4e5%)")
        else:
            self.opacity_val_lbl.setText(f"{t}% (\u53ef\u89c1{opacity_pct}%)")

        rose_pill_bg = "rgba(255, 69, 0, 34)" if is_dark else "rgba(255, 69, 0, 22)"
        self.cp_title_lbl.setStyleSheet(
            f"{FONT_STYLE_BASE} color: {BLOOD_ORANGE}; background: transparent; border: none;"
        )
        self.opacity_val_lbl.setStyleSheet(
            f"{FONT_STYLE_BASE} color: {BLOOD_ORANGE}; background: {rose_pill_bg}; "
            f"border-radius: 5px; padding: 2px 6px;"
        )

        groove_bg = "rgba(255, 255, 255, 34)" if is_dark else "rgba(24, 24, 27, 38)"
        handle_bg = "#18181B" if is_dark else "#FFFFFF"
        self.opacity_slider.setStyleSheet(f"""
            QSlider::groove:horizontal {{
                height: 5px;
                background: {groove_bg};
                border-radius: 2px;
            }}
            QSlider::sub-page:horizontal {{
                background: {BLOOD_ORANGE};
                border-radius: 2px;
            }}
            QSlider::handle:horizontal {{
                background: {handle_bg};
                border: 2px solid {BLOOD_ORANGE};
                width: 13px;
                height: 13px;
                margin: -4px 0;
                border-radius: 7px;
            }}
            QSlider::handle:horizontal:hover {{
                border: 2px solid {BLOOD_ORANGE_HOVER};
            }}
        """)

        for btn, p_val in self.preset_buttons:
            is_cur = (p_val == t)
            if is_cur:
                btn.setStyleSheet(f"""
                    QPushButton {{
                        {FONT_STYLE_BASE}
                        background-color: {BLOOD_ORANGE};
                        color: #FFFFFF;
                        border: none;
                        border-radius: 5px;
                        padding: 3px 5px;
                    }}
                """)
            else:
                p_bg = "rgba(255, 255, 255, 18)" if is_dark else "rgba(24, 24, 27, 14)"
                p_fg = "#E4E4E7" if is_dark else PALETTE_BLACK
                p_hv = "rgba(255, 69, 0, 34)" if is_dark else "rgba(255, 69, 0, 22)"
                btn.setStyleSheet(f"""
                    QPushButton {{
                        {FONT_STYLE_BASE}
                        background-color: {p_bg};
                        color: {p_fg};
                        border: none;
                        border-radius: 5px;
                        padding: 3px 5px;
                    }}
                    QPushButton:hover {{
                        background-color: {p_hv};
                        color: {BLOOD_ORANGE};
                    }}
                """)

        if not is_dark:
            # 0% Transparency -> Pure White Solid Background (#FFFFFF)
            self.card.setStyleSheet(f"""
                QWidget#mainCard {{
                    {FONT_STYLE_BASE}
                    background-color: #FFFFFF;
                    border: 1px solid #E4E4E7;
                    border-radius: 12px;
                }}
            """)
            cp_bg = "#FAFAFA"
            cp_border = "1px solid #E4E4E7"
        else:
            # >0% Transparency -> Crystal-Clear Dark Black-Gray Glass (Default 30% -> alpha 179)
            card_alpha = max(13, int(round(255 * opacity_pct / 100.0)))
            edge_alpha = max(16, min(52, int(card_alpha * 0.22)))
            self.card.setStyleSheet(f"""
                QWidget#mainCard {{
                    {FONT_STYLE_BASE}
                    background-color: rgba(18, 20, 24, {card_alpha});
                    border: 1px solid rgba(255, 255, 255, {edge_alpha});
                    border-radius: 12px;
                }}
            """)
            cp_bg = "rgba(24, 26, 32, 236)"
            cp_border = "1px solid rgba(255, 255, 255, 42)"

        self.setting_panel.setStyleSheet(f"""
            QFrame#settingPanel {{
                background-color: {cp_bg};
                border: {cp_border};
                border-radius: 8px;
            }}
        """)

        self._update_setting_btn_style()
        for w in self.icon_widgets:
            w.update_theme(is_dark)

        if save:
            self.save_config_timer.start(220)

    # --- Drag-to-Move & Double-Click Empty Area to Close ---
    def _is_empty_area_at(self, local_pos) -> bool:
        child = self.childAt(local_pos)
        if isinstance(child, (ClusterIconButton, QPushButton, QSlider)):
            return False
        if child is not None and (child is self.setting_panel or self.setting_panel.isAncestorOf(child)):
            return False
        return True

    def mousePressEvent(self, event):
        if event.button() == MOUSE_LEFT:
            gpos = event.globalPosition().toPoint() if hasattr(event, "globalPosition") else event.globalPos()
            lpos = self.mapFromGlobal(gpos)
            if self._is_empty_area_at(lpos):
                self._is_dragging = True
                self._drag_offset = gpos - self.frameGeometry().topLeft()
                self.setCursor(CURSOR_SIZEALL)
                event.accept()
                return
        super().mousePressEvent(event)

    def mouseDoubleClickEvent(self, event):
        if event.button() == MOUSE_LEFT:
            gpos = event.globalPosition().toPoint() if hasattr(event, "globalPosition") else event.globalPos()
            lpos = self.mapFromGlobal(gpos)
            if self._is_empty_area_at(lpos):
                self._is_dragging = False
                self._drag_offset = None
                self.unsetCursor()
                self.hide_cluster()
                self._dispatch_to_ahk("padlock", "unpin")
                event.accept()
                return
        super().mouseDoubleClickEvent(event)

    def mouseMoveEvent(self, event):
        if self._is_dragging and self._drag_offset is not None:
            gpos = event.globalPosition().toPoint() if hasattr(event, "globalPosition") else event.globalPos()
            self.move(gpos - self._drag_offset)
            event.accept()
            return
        super().mouseMoveEvent(event)

    def mouseReleaseEvent(self, event):
        if event.button() == MOUSE_LEFT and self._is_dragging:
            self._is_dragging = False
            self._drag_offset = None
            self.unsetCursor()
            event.accept()
            return
        super().mouseReleaseEvent(event)

    def closeEvent(self, event):
        event.ignore()
        self.hide_cluster()


# ------------------------------------------------------------------------------
# 6. System Tray Controller
# ------------------------------------------------------------------------------
class PinnedClusterTrayController:
    def __init__(self, app: QApplication, window: PinnedClusterWindow):
        self.app = app
        self.window = window
        self.tray = QSystemTrayIcon(resolve_tray_icon(), self.app)
        self.tray.setToolTip("Raymond Pinned Cluster Service (Port 15060)")

        self.menu = QMenu()
        self.menu.setFont(make_ui_font(9, bold=False))
        self.menu.setStyleSheet(f"""
            QMenu {{
                {FONT_STYLE_BASE}
                background-color: #181A1F;
                border: 1px solid rgba(255, 255, 255, 36);
                border-radius: 8px;
                padding: 4px;
            }}
            QMenu::item {{
                padding: 6px 18px;
                border-radius: 5px;
                color: #F4F4F5;
            }}
            QMenu::item:selected {{
                background-color: rgba(255, 69, 0, 42);
                color: {BLOOD_ORANGE};
            }}
        """)

        act_show = self.menu.addAction("Show Pinned Cluster")
        act_hide = self.menu.addAction("Hide Pinned Cluster")
        self.menu.addSeparator()
        act_reload = self.menu.addAction("Reload Service")
        act_exit = self.menu.addAction("Exit Service")

        act_show.triggered.connect(lambda: self.window.show_cluster({}))
        act_hide.triggered.connect(self.window.hide_cluster)
        act_reload.triggered.connect(self.reload_service)
        act_exit.triggered.connect(self.exit_service)

        self.tray.setContextMenu(self.menu)
        self.tray.activated.connect(self.on_tray_activated)
        self.tray.show()

    def on_tray_activated(self, reason):
        if reason == TRAY_TRIGGER:
            if self.window.isVisible():
                self.window.hide_cluster()
            else:
                self.window.show_cluster({})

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
# 7. Local HTTP Control Server (127.0.0.1:15060)
# ------------------------------------------------------------------------------
class RequestHandler(BaseHTTPRequestHandler):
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
        elif self.path == "/show":
            g_bridge.show_signal.emit({})
            self._send_ok("OK")
        elif self.path == "/move":
            g_bridge.move_signal.emit({})
            self._send_ok("OK")
        elif self.path == "/hide":
            g_bridge.hide_signal.emit()
            self._send_ok("OK")
        elif self.path == "/setting":
            g_bridge.toggle_setting_signal.emit()
            self._send_ok("OK")
        else:
            self._send_ok("READY")

    def do_POST(self):
        content_len = int(self.headers.get("Content-Length", 0))
        raw = self.rfile.read(content_len).decode("utf-8", errors="ignore") if content_len > 0 else "{}"
        try:
            payload = json.loads(raw)
            if not isinstance(payload, dict):
                payload = {}
        except Exception:
            payload = {}

        if self.path == "/show":
            g_bridge.show_signal.emit(payload)
            self._send_ok("OK")
        elif self.path == "/move":
            g_bridge.move_signal.emit(payload)
            self._send_ok("OK")
        elif self.path == "/hide":
            g_bridge.hide_signal.emit()
            self._send_ok("OK")
        elif self.path == "/setting":
            g_bridge.toggle_setting_signal.emit()
            self._send_ok("OK")
        else:
            self._send_ok("OK")


def run_http_server():
    server = HTTPServer(("127.0.0.1", PORT), RequestHandler)
    server.serve_forever()


def main():
    app = QApplication(sys.argv)
    app.setQuitOnLastWindowClosed(False)
    app.setWindowIcon(resolve_tray_icon())

    win = PinnedClusterWindow()
    g_bridge.show_signal.connect(win.show_cluster)
    g_bridge.move_signal.connect(win.move_near_mouse)
    g_bridge.hide_signal.connect(win.hide_cluster)
    g_bridge.toggle_setting_signal.connect(win.toggle_setting_panel)

    tray_ctrl = PinnedClusterTrayController(app, win)

    t = threading.Thread(target=run_http_server, daemon=True)
    t.start()

    sys.exit(app.exec())


if __name__ == "__main__":
    main()
````

---

### 30. `Z-Modules\window_list_config.json`

* **文件名**：`window_list_config.json`
* **相对路径**：`Z-Modules\window_list_config.json`
* **绝对路径**：`C:\Users\raymond\Desktop\Hotkey-R\Z-Modules\window_list_config.json`
* **文件类型**：JSON 配置文件 (`.json`)
* **代码行数**：4 行

````json
{
  "transparency": 15,
  "sort_mode": "app_group"
}
````

---

### 31. `Z-Modules\window_list_server.py`

* **文件名**：`window_list_server.py`
* **相对路径**：`Z-Modules\window_list_server.py`
* **绝对路径**：`C:\Users\raymond\Desktop\Hotkey-R\Z-Modules\window_list_server.py`
* **文件类型**：Python 脚本 (`.py`)
* **代码行数**：2398 行

````python
# -*- coding: utf-8 -*-
"""
Independent Monitor Window List Manager for Hotkey-R Project
Path: Z-Modules/window_list_server.py
Port: 127.0.0.1:15058
Architecture: 100% Pure ASCII source code (immune to GBK/ANSI/UTF-8 encoding mismatches).
"""

import os
import sys
import json
import time
import socket
import atexit
import subprocess
import threading
import urllib.request
from pathlib import Path
from http.server import HTTPServer, BaseHTTPRequestHandler

import ctypes
from ctypes import wintypes

PORT = 15058
NOTIFICATION_PORT = 15057
DEFAULT_PANEL_WIDTH = 500
DEFAULT_PANEL_HEIGHT = 809
DEFAULT_TRANSPARENCY = 50      # 0% = pure white opaque, 1%~95% = dark black-gray translucent (5% min opacity)
DEFAULT_SORT_MODE = "recent"   # Default sort: most recently used window order
VALID_SORT_MODES = {"recent", "left_to_right", "app_group"}
INACTIVITY_TIMEOUT_MS = 8000   # Auto-hide after 8 seconds of inactivity

SCRIPT_DIR = Path(__file__).resolve().parent
PROJECT_DIR = SCRIPT_DIR.parent
LOG_FILE = SCRIPT_DIR / "window_list_server.log"
CONFIG_FILE = SCRIPT_DIR / "window_list_config.json"
MUTEX_NAME = "Local\\Raymond_WindowListService_Mutex_15058"

# ------------------------------------------------------------------------------
# 1. Win32 API & Single Instance Guard
# ------------------------------------------------------------------------------
kernel32 = ctypes.WinDLL("kernel32", use_last_error=True)
user32 = ctypes.WinDLL("user32", use_last_error=True)
dwmapi = ctypes.WinDLL("dwmapi", use_last_error=True)
gdi32 = ctypes.WinDLL("gdi32", use_last_error=True)
shell32 = ctypes.WinDLL("shell32", use_last_error=True)

class MONITORINFOEXW(ctypes.Structure):
    _fields_ = [
        ("cbSize", wintypes.DWORD),
        ("rcMonitor", wintypes.RECT),
        ("rcWork", wintypes.RECT),
        ("dwFlags", wintypes.DWORD),
        ("szDevice", wintypes.WCHAR * 32),
    ]

class WINDOWPLACEMENT(ctypes.Structure):
    _fields_ = [
        ("length", wintypes.UINT),
        ("flags", wintypes.UINT),
        ("showCmd", wintypes.UINT),
        ("ptMinPosition", wintypes.POINT),
        ("ptMaxPosition", wintypes.POINT),
        ("rcNormalPosition", wintypes.RECT),
    ]

class ICONINFO(ctypes.Structure):
    _fields_ = [
        ("fIcon", wintypes.BOOL),
        ("xHotspot", wintypes.DWORD),
        ("yHotspot", wintypes.DWORD),
        ("hbmMask", wintypes.HBITMAP),
        ("hbmColor", wintypes.HBITMAP),
    ]

class BITMAP(ctypes.Structure):
    _fields_ = [
        ("bmType", wintypes.LONG),
        ("bmWidth", wintypes.LONG),
        ("bmHeight", wintypes.LONG),
        ("bmWidthBytes", wintypes.LONG),
        ("bmPlanes", wintypes.WORD),
        ("bmBitsPixel", wintypes.WORD),
        ("bmBits", wintypes.LPVOID),
    ]

class BITMAPINFOHEADER(ctypes.Structure):
    _fields_ = [
        ("biSize", wintypes.DWORD),
        ("biWidth", wintypes.LONG),
        ("biHeight", wintypes.LONG),
        ("biPlanes", wintypes.WORD),
        ("biBitCount", wintypes.WORD),
        ("biCompression", wintypes.DWORD),
        ("biSizeImage", wintypes.DWORD),
        ("biXPelsPerMeter", wintypes.LONG),
        ("biYPelsPerMeter", wintypes.LONG),
        ("biClrUsed", wintypes.DWORD),
        ("biClrImportant", wintypes.DWORD),
    ]

WNDENUMPROC = ctypes.WINFUNCTYPE(wintypes.BOOL, wintypes.HWND, wintypes.LPARAM)

kernel32.CreateMutexW.argtypes = [wintypes.LPVOID, wintypes.BOOL, wintypes.LPCWSTR]
kernel32.CreateMutexW.restype = wintypes.HANDLE
kernel32.CloseHandle.argtypes = [wintypes.HANDLE]
kernel32.CloseHandle.restype = wintypes.BOOL
kernel32.OpenProcess.argtypes = [wintypes.DWORD, wintypes.BOOL, wintypes.DWORD]
kernel32.OpenProcess.restype = wintypes.HANDLE
kernel32.QueryFullProcessImageNameW.argtypes = [wintypes.HANDLE, wintypes.DWORD, wintypes.LPWSTR, ctypes.POINTER(wintypes.DWORD)]
kernel32.QueryFullProcessImageNameW.restype = wintypes.BOOL
kernel32.GetCurrentThreadId.argtypes = []
kernel32.GetCurrentThreadId.restype = wintypes.DWORD

user32.MonitorFromPoint.argtypes = [wintypes.POINT, wintypes.DWORD]
user32.MonitorFromPoint.restype = wintypes.HMONITOR
user32.MonitorFromWindow.argtypes = [wintypes.HWND, wintypes.DWORD]
user32.MonitorFromWindow.restype = wintypes.HMONITOR
user32.MonitorFromRect.argtypes = [ctypes.POINTER(wintypes.RECT), wintypes.DWORD]
user32.MonitorFromRect.restype = wintypes.HMONITOR
user32.GetMonitorInfoW.argtypes = [wintypes.HMONITOR, ctypes.POINTER(MONITORINFOEXW)]
user32.GetMonitorInfoW.restype = wintypes.BOOL
user32.EnumWindows.argtypes = [WNDENUMPROC, wintypes.LPARAM]
user32.EnumWindows.restype = wintypes.BOOL
user32.IsWindow.argtypes = [wintypes.HWND]
user32.IsWindow.restype = wintypes.BOOL
user32.IsWindowVisible.argtypes = [wintypes.HWND]
user32.IsWindowVisible.restype = wintypes.BOOL
user32.IsIconic.argtypes = [wintypes.HWND]
user32.IsIconic.restype = wintypes.BOOL
user32.IsZoomed.argtypes = [wintypes.HWND]
user32.IsZoomed.restype = wintypes.BOOL
user32.GetWindowTextLengthW.argtypes = [wintypes.HWND]
user32.GetWindowTextLengthW.restype = ctypes.c_int
user32.GetWindowTextW.argtypes = [wintypes.HWND, wintypes.LPWSTR, ctypes.c_int]
user32.GetWindowTextW.restype = ctypes.c_int
user32.GetClassNameW.argtypes = [wintypes.HWND, wintypes.LPWSTR, ctypes.c_int]
user32.GetClassNameW.restype = ctypes.c_int
user32.GetWindowLongPtrW.argtypes = [wintypes.HWND, ctypes.c_int]
user32.GetWindowLongPtrW.restype = ctypes.c_ssize_t
user32.GetWindow.argtypes = [wintypes.HWND, wintypes.UINT]
user32.GetWindow.restype = wintypes.HWND
user32.GetWindowRect.argtypes = [wintypes.HWND, ctypes.POINTER(wintypes.RECT)]
user32.GetWindowRect.restype = wintypes.BOOL
user32.GetWindowPlacement.argtypes = [wintypes.HWND, ctypes.POINTER(WINDOWPLACEMENT)]
user32.GetWindowPlacement.restype = wintypes.BOOL
user32.GetWindowThreadProcessId.argtypes = [wintypes.HWND, ctypes.POINTER(wintypes.DWORD)]
user32.GetWindowThreadProcessId.restype = wintypes.DWORD
user32.GetForegroundWindow.argtypes = []
user32.GetForegroundWindow.restype = wintypes.HWND
user32.SetForegroundWindow.argtypes = [wintypes.HWND]
user32.SetForegroundWindow.restype = wintypes.BOOL
user32.BringWindowToTop.argtypes = [wintypes.HWND]
user32.BringWindowToTop.restype = wintypes.BOOL
user32.ShowWindow.argtypes = [wintypes.HWND, ctypes.c_int]
user32.ShowWindow.restype = wintypes.BOOL
user32.PostMessageW.argtypes = [wintypes.HWND, wintypes.UINT, wintypes.WPARAM, wintypes.LPARAM]
user32.PostMessageW.restype = wintypes.BOOL
user32.SendMessageTimeoutW.argtypes = [wintypes.HWND, wintypes.UINT, wintypes.WPARAM, wintypes.LPARAM, wintypes.UINT, wintypes.UINT, ctypes.POINTER(ctypes.c_size_t)]
user32.SendMessageTimeoutW.restype = ctypes.c_ssize_t
user32.GetClassLongPtrW.argtypes = [wintypes.HWND, ctypes.c_int]
user32.GetClassLongPtrW.restype = ctypes.c_ssize_t
user32.GetIconInfo.argtypes = [wintypes.HICON, ctypes.POINTER(ICONINFO)]
user32.GetIconInfo.restype = wintypes.BOOL
user32.DestroyIcon.argtypes = [wintypes.HICON]
user32.DestroyIcon.restype = wintypes.BOOL
user32.GetDC.argtypes = [wintypes.HWND]
user32.GetDC.restype = wintypes.HDC
user32.ReleaseDC.argtypes = [wintypes.HWND, wintypes.HDC]
user32.ReleaseDC.restype = ctypes.c_int
user32.AttachThreadInput.argtypes = [wintypes.DWORD, wintypes.DWORD, wintypes.BOOL]
user32.AttachThreadInput.restype = wintypes.BOOL
user32.GetCursorPos.argtypes = [ctypes.POINTER(wintypes.POINT)]
user32.GetCursorPos.restype = wintypes.BOOL
user32.SetWindowPos.argtypes = [wintypes.HWND, wintypes.HWND, ctypes.c_int, ctypes.c_int, ctypes.c_int, ctypes.c_int, wintypes.UINT]
user32.SetWindowPos.restype = wintypes.BOOL
user32.GetAsyncKeyState.argtypes = [ctypes.c_int]
user32.GetAsyncKeyState.restype = ctypes.c_short

dwmapi.DwmGetWindowAttribute.argtypes = [wintypes.HWND, wintypes.DWORD, wintypes.LPVOID, wintypes.DWORD]
dwmapi.DwmGetWindowAttribute.restype = ctypes.HRESULT

gdi32.GetObjectW.argtypes = [wintypes.HGDIOBJ, ctypes.c_int, wintypes.LPVOID]
gdi32.GetObjectW.restype = ctypes.c_int
gdi32.GetDIBits.argtypes = [wintypes.HDC, wintypes.HBITMAP, wintypes.UINT, wintypes.UINT, wintypes.LPVOID, ctypes.POINTER(BITMAPINFOHEADER), wintypes.UINT]
gdi32.GetDIBits.restype = ctypes.c_int
gdi32.DeleteObject.argtypes = [wintypes.HGDIOBJ]
gdi32.DeleteObject.restype = wintypes.BOOL

shell32.ExtractIconExW.argtypes = [wintypes.LPCWSTR, ctypes.c_int, ctypes.POINTER(wintypes.HICON), ctypes.POINTER(wintypes.HICON), wintypes.UINT]
shell32.ExtractIconExW.restype = wintypes.UINT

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

    g_mutex = kernel32.CreateMutexW(None, True, MUTEX_NAME)
    if ctypes.get_last_error() == 183:
        sys.exit(0)

enforce_strict_single_instance()

def cleanup_mutex():
    global g_mutex
    if g_mutex:
        kernel32.CloseHandle(g_mutex)
        g_mutex = None

atexit.register(cleanup_mutex)

# ------------------------------------------------------------------------------
# 2. Qt Adaptive Import (PySide6 / PyQt6 / PyQt5)
# ------------------------------------------------------------------------------
try:
    from PySide6 import QtCore, QtGui, QtWidgets
    from PySide6.QtCore import Qt, QTimer, Signal, QSize, QRectF, QRect
    from PySide6.QtWidgets import (
        QApplication, QWidget, QVBoxLayout, QHBoxLayout, QLabel,
        QPushButton, QListWidget, QListWidgetItem, QGraphicsDropShadowEffect,
        QMenu, QComboBox, QLineEdit, QAbstractItemView, QSystemTrayIcon,
        QSlider, QFrame
    )
    from PySide6.QtGui import QIcon, QFont, QCursor, QColor, QPixmap, QImage, QPainter, QBrush
except ImportError:
    try:
        from PyQt6 import QtCore, QtGui, QtWidgets
        from PyQt6.QtCore import Qt, QTimer, pyqtSignal as Signal, QSize, QRectF, QRect
        from PyQt6.QtWidgets import (
            QApplication, QWidget, QVBoxLayout, QHBoxLayout, QLabel,
            QPushButton, QListWidget, QListWidgetItem, QGraphicsDropShadowEffect,
            QMenu, QComboBox, QLineEdit, QAbstractItemView, QSystemTrayIcon,
            QSlider, QFrame
        )
        from PyQt6.QtGui import QIcon, QFont, QCursor, QColor, QPixmap, QImage, QPainter, QBrush
    except ImportError:
        from PyQt5 import QtCore, QtGui, QtWidgets
        from PyQt5.QtCore import Qt, QTimer, pyqtSignal as Signal, QSize, QRectF, QRect
        from PyQt5.QtWidgets import (
            QApplication, QWidget, QVBoxLayout, QHBoxLayout, QLabel,
            QPushButton, QListWidget, QListWidgetItem, QGraphicsDropShadowEffect,
            QMenu, QComboBox, QLineEdit, QAbstractItemView, QSystemTrayIcon,
            QSlider, QFrame
        )
        from PyQt5.QtGui import QIcon, QFont, QCursor, QColor, QPixmap, QImage, QPainter, QBrush

if hasattr(Qt, "WindowType"):
    FLAG_POPUP = Qt.WindowType.FramelessWindowHint | Qt.WindowType.WindowStaysOnTopHint | Qt.WindowType.Tool
    WA_TRANSLUCENT = Qt.WidgetAttribute.WA_TranslucentBackground
    KEY_ESC = Qt.Key.Key_Escape
    KEY_RETURN = Qt.Key.Key_Return
    KEY_ENTER = Qt.Key.Key_Enter
    KEY_DELETE = Qt.Key.Key_Delete
    CONTEXT_CUSTOM = Qt.ContextMenuPolicy.CustomContextMenu
    SCROLL_PER_PIXEL = QAbstractItemView.ScrollMode.ScrollPerPixel
    CURSOR_POINTER = Qt.CursorShape.PointingHandCursor
    CURSOR_SIZEALL = Qt.CursorShape.SizeAllCursor
    CURSOR_HOR = Qt.CursorShape.SizeHorCursor
    CURSOR_VER = Qt.CursorShape.SizeVerCursor
    CURSOR_FDIAG = Qt.CursorShape.SizeFDiagCursor
    CURSOR_BDIAG = Qt.CursorShape.SizeBDiagCursor
    CURSOR_ARROW = Qt.CursorShape.ArrowCursor
    MOUSE_LEFT = Qt.MouseButton.LeftButton
    TRAY_TRIGGER = QSystemTrayIcon.ActivationReason.Trigger
    ORIENT_HORIZONTAL = Qt.Orientation.Horizontal
else:
    FLAG_POPUP = Qt.FramelessWindowHint | Qt.WindowStaysOnTopHint | Qt.Tool
    WA_TRANSLUCENT = Qt.WA_TranslucentBackground
    KEY_ESC = Qt.Key_Escape
    KEY_RETURN = Qt.Key_Return
    KEY_ENTER = Qt.Key_Enter
    KEY_DELETE = Qt.Key_Delete
    CONTEXT_CUSTOM = Qt.CustomContextMenu
    SCROLL_PER_PIXEL = QAbstractItemView.ScrollPerPixel
    CURSOR_POINTER = Qt.PointingHandCursor
    CURSOR_SIZEALL = Qt.SizeAllCursor
    CURSOR_HOR = Qt.SizeHorCursor
    CURSOR_VER = Qt.SizeVerCursor
    CURSOR_FDIAG = Qt.SizeFDiagCursor
    CURSOR_BDIAG = Qt.SizeBDiagCursor
    CURSOR_ARROW = Qt.ArrowCursor
    MOUSE_LEFT = Qt.LeftButton
    TRAY_TRIGGER = QSystemTrayIcon.Trigger
    ORIENT_HORIZONTAL = Qt.Horizontal

# Dual-font helper: Consolas for English/Numbers/Symbols, Microsoft YaHei UI for Chinese fallback
FONT_STYLE_BASE = 'font-family: "Consolas", "Microsoft YaHei UI", monospace;'

# Unified Accent Palette: Black, Rose Red, Dark Orange
PALETTE_BLACK = "#18181B"
PALETTE_BLACK_SUB = "#52525B"
PALETTE_ROSE = "#E11D48"
PALETTE_ROSE_LIGHT = "#FB7185"
PALETTE_ROSE_DEEP = "#BE123C"
PALETTE_ORANGE = "#C2410C"
PALETTE_ORANGE_LIGHT = "#FB923C"
PALETTE_ORANGE_DEEP = "#9A3412"

def make_ui_font(pt_size: float, bold: bool = False) -> QFont:
    f = QFont()
    f.setFamilies(["Consolas", "Microsoft YaHei UI"])
    f.setPointSizeF(pt_size)
    if bold:
        f.setBold(True)
    return f

def clamp_transparency(val: int) -> int:
    try:
        v = int(val)
    except Exception:
        v = DEFAULT_TRANSPARENCY
    # 0% = pure white opaque (#FFFFFF); max 95% = minimum 5% remaining opacity
    return max(0, min(95, v))

def normalize_sort_mode(mode) -> str:
    if isinstance(mode, str) and mode in VALID_SORT_MODES:
        return mode
    return DEFAULT_SORT_MODE

def load_saved_transparency() -> int:
    if CONFIG_FILE.exists():
        try:
            data = json.loads(CONFIG_FILE.read_text(encoding="utf-8"))
            if isinstance(data, dict) and "transparency" in data:
                return clamp_transparency(data["transparency"])
        except Exception:
            pass
    return DEFAULT_TRANSPARENCY

def load_saved_sort_mode() -> str:
    if CONFIG_FILE.exists():
        try:
            data = json.loads(CONFIG_FILE.read_text(encoding="utf-8"))
            if isinstance(data, dict) and "sort_mode" in data:
                return normalize_sort_mode(data["sort_mode"])
        except Exception:
            pass
    return DEFAULT_SORT_MODE

def save_transparency_config(transparency: int):
    try:
        data = {}
        if CONFIG_FILE.exists():
            try:
                old = json.loads(CONFIG_FILE.read_text(encoding="utf-8"))
                if isinstance(old, dict):
                    data = old
            except Exception:
                pass
        data["transparency"] = clamp_transparency(transparency)
        CONFIG_FILE.write_text(json.dumps(data, indent=2, ensure_ascii=False), encoding="utf-8")
    except Exception:
        pass

def save_sort_mode_config(sort_mode: str):
    try:
        data = {}
        if CONFIG_FILE.exists():
            try:
                old = json.loads(CONFIG_FILE.read_text(encoding="utf-8"))
                if isinstance(old, dict):
                    data = old
            except Exception:
                pass
        data["sort_mode"] = normalize_sort_mode(sort_mode)
        CONFIG_FILE.write_text(json.dumps(data, indent=2, ensure_ascii=False), encoding="utf-8")
    except Exception:
        pass

SLOT_ACTIVE_COLORS = {
    "top_left":     PALETTE_ROSE,
    "top_right":    PALETTE_ROSE,
    "bottom_right": PALETTE_ROSE,
    "bottom_left":  PALETTE_ROSE,
    "left":         PALETTE_ROSE,
    "center":       PALETTE_ROSE,
    "right":        PALETTE_ROSE,
    "top":          PALETTE_ROSE,
    "bottom":       PALETTE_ROSE,
    "full":         PALETTE_ORANGE,
}

# ------------------------------------------------------------------------------
# 3. Companion Notification Service Integration (127.0.0.1:15057)
# ------------------------------------------------------------------------------
def send_toast_notification(text: str, duration: int = 1600, tip_type: str = "info", ensure_server: bool = False):
    def _worker():
        payload = json.dumps({
            "text": text,
            "duration": duration,
            "type": tip_type
        }, ensure_ascii=False).encode("utf-8")

        url = f"http://127.0.0.1:{NOTIFICATION_PORT}/toast"
        req = urllib.request.Request(url, data=payload, headers={"Content-Type": "application/json; charset=utf-8"}, method="POST")
        try:
            with urllib.request.urlopen(req, timeout=0.35) as resp:
                if resp.status == 200:
                    return
        except Exception:
            pass

        if ensure_server:
            notif_script = SCRIPT_DIR / "notification_server.py"
            if notif_script.exists():
                pyw = sys.executable
                if pyw.lower().endswith("python.exe"):
                    cand = Path(pyw).with_name("pythonw.exe")
                    if cand.exists():
                        pyw = str(cand)
                creation_flags = getattr(subprocess, "CREATE_NO_WINDOW", 0x08000000)
                try:
                    subprocess.Popen([pyw, str(notif_script)], cwd=str(SCRIPT_DIR), creationflags=creation_flags)
                    time.sleep(0.45)
                    req2 = urllib.request.Request(url, data=payload, headers={"Content-Type": "application/json; charset=utf-8"}, method="POST")
                    with urllib.request.urlopen(req2, timeout=0.5):
                        pass
                except Exception:
                    pass

    threading.Thread(target=_worker, daemon=True).start()


def resolve_tray_icon() -> QIcon:
    candidates = [
        Path(r"C:\Users\raymond\Desktop\Hotkey-R\Z-Resources\photo\windows.png"),
        PROJECT_DIR / "Z-Resources" / "photo" / "windows.png",
        PROJECT_DIR / "photo" / "windows.png",
        SCRIPT_DIR / "windows.png",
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
    painter.setBrush(QBrush(QColor(PALETTE_BLACK)))
    painter.setPen(Qt.PenStyle.NoPen if hasattr(Qt, "PenStyle") else Qt.NoPen)
    painter.drawRoundedRect(2, 4, 28, 24, 6, 6)
    painter.setBrush(QBrush(QColor(PALETTE_ROSE)))
    painter.drawRoundedRect(5, 10, 10, 6, 2, 2)
    painter.setBrush(QBrush(QColor(PALETTE_ORANGE)))
    painter.drawRoundedRect(17, 10, 10, 6, 2, 2)
    painter.setBrush(QBrush(QColor("#FFFFFF")))
    painter.drawRoundedRect(5, 18, 10, 6, 2, 2)
    painter.drawRoundedRect(17, 18, 10, 6, 2, 2)
    painter.end()
    return QIcon(pm)

# ------------------------------------------------------------------------------
# 4. Win32 Window Inspection, Icon Extraction & Activation Utilities
# ------------------------------------------------------------------------------
IGNORE_CLASSES = {
    "Progman",
    "WorkerW",
    "Shell_TrayWnd",
    "Shell_SecondaryTrayWnd",
    "Windows.UI.Core.CoreWindow",
    "Shell_InputSwitchTopLevelWindow",
    "TopLevelWindowForOverflowXamlIsland",
    "XamlExplorerHostIslandWindow",
    "MultitaskingViewFrame",
    "ForegroundStaging",
}

def get_window_text(hwnd: int) -> str:
    length = user32.GetWindowTextLengthW(hwnd)
    if length <= 0:
        return ""
    buf = ctypes.create_unicode_buffer(length + 1)
    user32.GetWindowTextW(hwnd, buf, length + 1)
    return buf.value.strip()

def get_window_class(hwnd: int) -> str:
    buf = ctypes.create_unicode_buffer(256)
    user32.GetClassNameW(hwnd, buf, 256)
    return buf.value

def get_process_path(pid: int) -> str:
    if not pid:
        return ""
    PROCESS_QUERY_LIMITED_INFORMATION = 0x1000
    h_proc = kernel32.OpenProcess(PROCESS_QUERY_LIMITED_INFORMATION, False, pid)
    if not h_proc:
        return ""
    try:
        buf_len = wintypes.DWORD(1024)
        buf = ctypes.create_unicode_buffer(1024)
        if kernel32.QueryFullProcessImageNameW(h_proc, 0, buf, ctypes.byref(buf_len)):
            return buf.value
        return ""
    finally:
        kernel32.CloseHandle(h_proc)

def hicon_to_pixmap(hicon: int) -> QPixmap:
    if not hicon:
        return QPixmap()
    icon_info = ICONINFO()
    if not user32.GetIconInfo(hicon, ctypes.byref(icon_info)):
        return QPixmap()
    try:
        hbmp = icon_info.hbmColor if icon_info.hbmColor else icon_info.hbmMask
        if not hbmp:
            return QPixmap()
        bmp = BITMAP()
        if not gdi32.GetObjectW(hbmp, ctypes.sizeof(BITMAP), ctypes.byref(bmp)):
            return QPixmap()

        w = bmp.bmWidth
        h = abs(bmp.bmHeight)
        if w <= 0 or h <= 0 or w > 256 or h > 256:
            return QPixmap()

        bmi = BITMAPINFOHEADER()
        bmi.biSize = ctypes.sizeof(BITMAPINFOHEADER)
        bmi.biWidth = w
        bmi.biHeight = -h
        bmi.biPlanes = 1
        bmi.biBitCount = 32
        bmi.biCompression = 0

        buf_size = w * h * 4
        pixel_buf = ctypes.create_string_buffer(buf_size)
        hdc = user32.GetDC(0)
        try:
            res = gdi32.GetDIBits(hdc, hbmp, 0, h, pixel_buf, ctypes.byref(bmi), 0)
        finally:
            user32.ReleaseDC(0, hdc)

        if not res:
            return QPixmap()

        fmt = QImage.Format.Format_ARGB32 if hasattr(QImage, "Format") else QImage.Format_ARGB32
        img = QImage(pixel_buf.raw, w, h, w * 4, fmt).copy()
        return QPixmap.fromImage(img)
    finally:
        if icon_info.hbmColor:
            gdi32.DeleteObject(icon_info.hbmColor)
        if icon_info.hbmMask:
            gdi32.DeleteObject(icon_info.hbmMask)

_icon_cache = {}

def get_window_icon(hwnd: int, proc_path: str) -> QIcon:
    hicon = 0
    result = ctypes.c_size_t(0)
    for icon_type in (1, 0, 2):
        if user32.SendMessageTimeoutW(hwnd, 0x007F, icon_type, 0, 0x0002, 40, ctypes.byref(result)):
            if result.value:
                hicon = result.value
                break

    if not hicon:
        hicon = user32.GetClassLongPtrW(hwnd, -14)
    if not hicon:
        hicon = user32.GetClassLongPtrW(hwnd, -34)

    if hicon:
        pm = hicon_to_pixmap(hicon)
        if not pm.isNull():
            return QIcon(pm)

    if proc_path:
        key = proc_path.lower()
        if key in _icon_cache:
            return _icon_cache[key]
        large_icon = wintypes.HICON()
        small_icon = wintypes.HICON()
        cnt = shell32.ExtractIconExW(proc_path, 0, ctypes.byref(large_icon), ctypes.byref(small_icon), 1)
        if cnt > 0:
            target_h = large_icon.value or small_icon.value
            pm = hicon_to_pixmap(target_h)
            if large_icon.value:
                user32.DestroyIcon(large_icon.value)
            if small_icon.value:
                user32.DestroyIcon(small_icon.value)
            if not pm.isNull():
                ico = QIcon(pm)
                _icon_cache[key] = ico
                return ico

    pm = QPixmap(20, 20)
    pm.fill(Qt.GlobalColor.transparent if hasattr(Qt, "GlobalColor") else Qt.transparent)
    painter = QPainter(pm)
    painter.setRenderHint(QPainter.RenderHint.Antialiasing if hasattr(QPainter, "RenderHint") else QPainter.Antialiasing)
    painter.setBrush(QBrush(QColor("#A1A1AA")))
    painter.setPen(Qt.PenStyle.NoPen if hasattr(Qt, "PenStyle") else Qt.NoPen)
    painter.drawRoundedRect(2, 2, 16, 16, 4, 4)
    painter.end()
    return QIcon(pm)

def detect_ratio_class(rect_tuple, work_rect, is_maximized: bool) -> str:
    if is_maximized:
        return "1/1"
    wL, wT, wR, wB = work_rect
    work_w = max(1, wR - wL)
    work_h = max(1, wB - wT)

    x1, y1, x2, y2 = rect_tuple
    ww = max(1, x2 - x1)
    wh = max(1, y2 - y1)

    ratio_w = ww / work_w
    ratio_h = wh / work_h
    area_ratio = (ww * wh) / (work_w * work_h)
    is_vertical = work_w < work_h

    if ratio_w >= 0.85 and ratio_h >= 0.85:
        return "1/1"

    if not is_vertical:
        if (abs(ratio_w - 0.5) <= 0.14 and abs(ratio_h - 0.5) <= 0.16) or (ratio_w <= 0.28 and ratio_h >= 0.70):
            return "1/4"
        if abs(ratio_w - 0.333) <= 0.09 and ratio_h >= 0.70:
            return "1/3"
        if abs(ratio_w - 0.5) <= 0.14 and ratio_h >= 0.70:
            return "1/2"
    else:
        if (abs(ratio_w - 0.5) <= 0.14 and abs(ratio_h - 0.5) <= 0.16) or (ratio_h <= 0.28 and ratio_w >= 0.70):
            return "1/4"
        if abs(ratio_h - 0.333) <= 0.09 and ratio_w >= 0.70:
            return "1/3"
        if abs(ratio_h - 0.5) <= 0.14 and ratio_w >= 0.70:
            return "1/2"

    if area_ratio >= 0.75:
        return "1/1"
    elif area_ratio >= 0.42:
        return "1/2"
    elif area_ratio >= 0.28:
        return "1/3"
    else:
        return "1/4"

def compute_slot_layout_info(mid_x: int, mid_y: int, work_rect, ratio_class: str, dominant_mode: int):
    wL, wT, wR, wB = work_rect
    work_w = max(1, wR - wL)
    work_h = max(1, wB - wT)
    is_vertical = work_w < work_h

    center_x = (wL + wR) / 2.0
    center_y = (wT + wB) / 2.0
    is_right = mid_x >= center_x
    is_bottom = mid_y >= center_y

    if not is_bottom and not is_right:
        cw_idx = 0
        quad_name = "\u5de6\u4e0a"
        quad_theme = "top_left"
        a_row, a_col = 0, 0
    elif not is_bottom and is_right:
        cw_idx = 1
        quad_name = "\u53f3\u4e0a"
        quad_theme = "top_right"
        a_row, a_col = 0, 1
    elif is_bottom and is_right:
        cw_idx = 2
        quad_name = "\u53f3\u4e0b"
        quad_theme = "bottom_right"
        a_row, a_col = 1, 1
    else:
        cw_idx = 3
        quad_name = "\u5de6\u4e0b"
        quad_theme = "bottom_left"
        a_row, a_col = 1, 0

    effective_mode = ratio_class if ratio_class in ("1/1", "1/2", "1/3", "1/4") else (
        "1/1" if dominant_mode == 1 else ("1/2" if dominant_mode == 2 else ("1/3" if dominant_mode == 3 else "1/4"))
    )

    if effective_mode == "1/1":
        return cw_idx, "\u5168\u5c4f (1/1)", "full", {"rows": 1, "cols": 1, "active_row": 0, "active_col": 0}

    if effective_mode == "1/2":
        if not is_vertical:
            pos_name = "\u53f3" if is_right else "\u5de6"
            order_idx = 1 if is_right else 0
            theme_key = "right" if is_right else "left"
            return order_idx, f"{pos_name} (1/2)", theme_key, {"rows": 1, "cols": 2, "active_row": 0, "active_col": order_idx}
        else:
            pos_name = "\u4e0b" if is_bottom else "\u4e0a"
            order_idx = 1 if is_bottom else 0
            theme_key = "bottom" if is_bottom else "top"
            return order_idx, f"{pos_name} (1/2)", theme_key, {"rows": 2, "cols": 1, "active_row": order_idx, "active_col": 0}

    if effective_mode == "1/3":
        if not is_vertical:
            rel = (mid_x - wL) / work_w
            if rel < 1.0 / 3.0:
                return 0, "\u5de6 (1/3)", "left", {"rows": 1, "cols": 3, "active_row": 0, "active_col": 0}
            elif rel < 2.0 / 3.0:
                return 1, "\u4e2d (1/3)", "center", {"rows": 1, "cols": 3, "active_row": 0, "active_col": 1}
            else:
                return 2, "\u53f3 (1/3)", "right", {"rows": 1, "cols": 3, "active_row": 0, "active_col": 2}
        else:
            rel = (mid_y - wT) / work_h
            if rel < 1.0 / 3.0:
                return 0, "\u4e0a (1/3)", "top", {"rows": 3, "cols": 1, "active_row": 0, "active_col": 0}
            elif rel < 2.0 / 3.0:
                return 1, "\u4e2d (1/3)", "center", {"rows": 3, "cols": 1, "active_row": 1, "active_col": 0}
            else:
                return 2, "\u4e0b (1/3)", "bottom", {"rows": 3, "cols": 1, "active_row": 2, "active_col": 0}

    return cw_idx, f"{quad_name} (1/4)", quad_theme, {"rows": 2, "cols": 2, "active_row": a_row, "active_col": a_col}

def rects_intersect(r1, r2) -> bool:
    l1, t1, r1_x, b1 = r1[0] + 6, r1[1] + 6, r1[2] - 6, r1[3] - 6
    l2, t2, r2_x, b2 = r2[0] + 6, r2[1] + 6, r2[2] - 6, r2[3] - 6
    if l1 >= r1_x or t1 >= b1 or l2 >= r2_x or t2 >= b2:
        return False
    return not (r1_x <= l2 or r2_x <= l1 or b1 <= t2 or b2 <= t1)

def get_monitor_windows(pt_x: int, pt_y: int, exclude_hwnd: int = 0):
    pt = wintypes.POINT(pt_x, pt_y)
    hmon = user32.MonitorFromPoint(pt, 2)
    mi = MONITORINFOEXW()
    mi.cbSize = ctypes.sizeof(MONITORINFOEXW)
    if not user32.GetMonitorInfoW(hmon, ctypes.byref(mi)):
        return [], (0, 0, 1920, 1080), (0, 0, 1920, 1080)

    mon_rect = (mi.rcMonitor.left, mi.rcMonitor.top, mi.rcMonitor.right, mi.rcMonitor.bottom)
    work_rect = (mi.rcWork.left, mi.rcWork.top, mi.rcWork.right, mi.rcWork.bottom)

    my_pid = os.getpid()
    raw_items = []
    z_counter = [0]

    def enum_cb(hwnd, lparam):
        if hwnd == exclude_hwnd:
            return True
        if not user32.IsWindowVisible(hwnd):
            return True

        cloaked = wintypes.DWORD(0)
        dwmapi.DwmGetWindowAttribute(hwnd, 14, ctypes.byref(cloaked), ctypes.sizeof(cloaked))
        if cloaked.value != 0:
            return True

        cls_name = get_window_class(hwnd)
        if cls_name in IGNORE_CLASSES or "Popup" in cls_name:
            return True

        title = get_window_text(hwnd)
        if not title:
            return True

        ex_style = user32.GetWindowLongPtrW(hwnd, -20)
        WS_EX_TOOLWINDOW = 0x00000080
        WS_EX_APPWINDOW = 0x00040000
        WS_EX_TOPMOST = 0x00000008
        if (ex_style & WS_EX_TOOLWINDOW) and not (ex_style & WS_EX_APPWINDOW):
            return True

        owner = user32.GetWindow(hwnd, 4)
        if owner != 0 and user32.IsWindowVisible(owner):
            return True

        pid = wintypes.DWORD(0)
        user32.GetWindowThreadProcessId(hwnd, ctypes.byref(pid))
        if not pid.value or pid.value == my_pid:
            return True

        is_minimized = bool(user32.IsIconic(hwnd))
        is_maximized = bool(user32.IsZoomed(hwnd))
        is_topmost = bool(ex_style & WS_EX_TOPMOST)

        if is_minimized:
            wp = WINDOWPLACEMENT()
            wp.length = ctypes.sizeof(WINDOWPLACEMENT)
            if not user32.GetWindowPlacement(hwnd, ctypes.byref(wp)):
                return True
            rc = wp.rcNormalPosition
            if (rc.right - rc.left) < 60 or (rc.bottom - rc.top) < 60:
                return True
            win_hmon = user32.MonitorFromRect(ctypes.byref(rc), 2)
            rect_tuple = (rc.left, rc.top, rc.right, rc.bottom)
        else:
            rc = wintypes.RECT()
            if not user32.GetWindowRect(hwnd, ctypes.byref(rc)):
                return True
            if (rc.right - rc.left) < 60 or (rc.bottom - rc.top) < 60:
                return True
            win_hmon = user32.MonitorFromWindow(hwnd, 2)
            rect_tuple = (rc.left, rc.top, rc.right, rc.bottom)

        if win_hmon != hmon:
            return True

        proc_path = get_process_path(pid.value)
        proc_name = os.path.basename(proc_path) if proc_path else "unknown.exe"
        proc_display = os.path.splitext(proc_name)[0]

        mid_x = (rect_tuple[0] + rect_tuple[2]) // 2
        mid_y = (rect_tuple[1] + rect_tuple[3]) // 2
        ratio_class = detect_ratio_class(rect_tuple, work_rect, is_maximized)

        raw_items.append({
            "hwnd": hwnd,
            "pid": pid.value,
            "title": title,
            "class_name": cls_name,
            "proc_path": proc_path,
            "proc_name": proc_name,
            "proc_display": proc_display,
            "rect": rect_tuple,
            "mid_x": mid_x,
            "mid_y": mid_y,
            "is_minimized": is_minimized,
            "is_maximized": is_maximized,
            "is_topmost": is_topmost,
            "ratio_class": ratio_class,
            "size_label": "",
            "badge_theme": "top_left",
            "grid_spec": {"rows": 2, "cols": 2, "active_row": 0, "active_col": 0},
            "cw_slot": 0,
            "z_order": z_counter[0],
            "is_screen_top": False,
        })
        z_counter[0] += 1
        return True

    user32.EnumWindows(WNDENUMPROC(enum_cb), 0)

    mode_counts = {1: 0, 2: 0, 3: 0, 4: 0}
    for it in raw_items:
        rc_str = it["ratio_class"]
        if rc_str == "1/1":
            mode_counts[1] += 1
        elif rc_str == "1/2":
            mode_counts[2] += 1
        elif rc_str == "1/3":
            mode_counts[3] += 1
        else:
            mode_counts[4] += 1

    dominant_mode = 4
    best_cnt = 0
    for m in (4, 3, 2, 1):
        if mode_counts[m] > best_cnt:
            best_cnt = mode_counts[m]
            dominant_mode = m

    for it in raw_items:
        cw_idx, tip_lbl, theme_key, grid_spec = compute_slot_layout_info(
            it["mid_x"], it["mid_y"], work_rect, it["ratio_class"], dominant_mode
        )
        it["cw_slot"] = cw_idx
        it["size_label"] = tip_lbl
        it["badge_theme"] = theme_key
        it["grid_spec"] = grid_spec

    normal_above_rects = []
    topmost_above_rects = []
    primary_top_assigned = False

    for item in raw_items:
        if item["is_minimized"]:
            continue
        r = item["rect"]
        if item["is_topmost"]:
            topmost_above_rects.append(r)
            continue

        covered_by_normal = any(rects_intersect(r, above) for above in normal_above_rects)
        covered_by_topmost = any(rects_intersect(r, above) for above in topmost_above_rects)

        if not covered_by_normal and not covered_by_topmost and not primary_top_assigned:
            item["is_screen_top"] = True
            primary_top_assigned = True

        normal_above_rects.append(r)

    return raw_items, mon_rect, work_rect

def activate_window_force(hwnd: int):
    if not hwnd or not user32.IsWindow(hwnd):
        return
    if user32.IsIconic(hwnd):
        user32.ShowWindow(hwnd, 9)

    cur_thread = kernel32.GetCurrentThreadId()
    fg_hwnd = user32.GetForegroundWindow()
    fg_thread = user32.GetWindowThreadProcessId(fg_hwnd, None) if fg_hwnd else 0

    if fg_thread and fg_thread != cur_thread:
        user32.AttachThreadInput(cur_thread, fg_thread, True)

    user32.BringWindowToTop(hwnd)
    user32.SetForegroundWindow(hwnd)

    if fg_thread and fg_thread != cur_thread:
        user32.AttachThreadInput(cur_thread, fg_thread, False)

def close_window_safe(hwnd: int):
    if not hwnd or not user32.IsWindow(hwnd):
        return
    user32.PostMessageW(hwnd, 0x0010, 0, 0)

# ------------------------------------------------------------------------------
# 5. Miniature Layout Grid Icon & Transparent Window List Row
# ------------------------------------------------------------------------------
class SlotLayoutIconWidget(QWidget):
    def __init__(self, grid_spec: dict, active_hex: str, tooltip_text: str, is_dark: bool = True, parent=None):
        super().__init__(parent)
        self.rows = max(1, int(grid_spec.get("rows", 2)))
        self.cols = max(1, int(grid_spec.get("cols", 2)))
        self.active_row = int(grid_spec.get("active_row", 0))
        self.active_col = int(grid_spec.get("active_col", 0))
        self.active_color = QColor(active_hex)
        self.inactive_color = QColor(255, 255, 255, 42) if is_dark else QColor(24, 24, 27, 36)

        self.setFixedSize(32, 22)
        self.setToolTip(tooltip_text)

    def set_theme_colors(self, active_hex: str, is_dark: bool):
        self.active_color = QColor(active_hex)
        self.inactive_color = QColor(255, 255, 255, 42) if is_dark else QColor(24, 24, 27, 36)
        self.update()

    def paintEvent(self, event):
        painter = QPainter(self)
        painter.setRenderHint(QPainter.RenderHint.Antialiasing if hasattr(QPainter, "RenderHint") else QPainter.Antialiasing)
        painter.setPen(Qt.PenStyle.NoPen if hasattr(Qt, "PenStyle") else Qt.NoPen)

        pad = 1.5
        gap = 2.0
        avail_w = self.width() - pad * 2 - gap * (self.cols - 1)
        avail_h = self.height() - pad * 2 - gap * (self.rows - 1)
        cell_w = max(2.0, avail_w / self.cols)
        cell_h = max(2.0, avail_h / self.rows)

        for r in range(self.rows):
            for c in range(self.cols):
                x = pad + c * (cell_w + gap)
                y = pad + r * (cell_h + gap)
                is_active = (r == self.active_row and c == self.active_col)
                painter.setBrush(QBrush(self.active_color if is_active else self.inactive_color))
                painter.drawRoundedRect(QRectF(x, y, cell_w, cell_h), 2.2, 2.2)

        painter.end()


class WindowRowWidget(QWidget):
    activate_clicked = Signal(int)
    close_clicked = Signal(int)

    def __init__(self, index: int, info: dict, icon: QIcon, transparency: int = DEFAULT_TRANSPARENCY, parent=None):
        super().__init__(parent)
        self.index = index
        self.hwnd = info["hwnd"]
        self.info = info
        self.is_selected = False
        self.is_screen_top = info["is_screen_top"]
        self.transparency = clamp_transparency(transparency)

        self.setObjectName("windowRow")
        self.setFixedHeight(38)
        self.setAttribute(Qt.WidgetAttribute.WA_StyledBackground if hasattr(Qt, "WidgetAttribute") else Qt.WA_StyledBackground, True)

        layout = QHBoxLayout(self)
        layout.setContentsMargins(6, 3, 4, 3)
        layout.setSpacing(6)

        # Sequential Index Number (01, 02, ...)
        self.index_lbl = QLabel(f"{self.index:02d}", self)
        self.index_lbl.setFixedWidth(22)
        self.index_lbl.setFont(make_ui_font(8.5, bold=True))
        self.index_lbl.setAlignment(Qt.AlignmentFlag.AlignCenter if hasattr(Qt, "AlignmentFlag") else Qt.AlignCenter)
        layout.addWidget(self.index_lbl)

        self.icon_lbl = QLabel(self)
        self.icon_lbl.setFixedSize(20, 20)
        self.icon_lbl.setPixmap(icon.pixmap(QSize(20, 20)))
        self.icon_lbl.setAlignment(Qt.AlignmentFlag.AlignCenter if hasattr(Qt, "AlignmentFlag") else Qt.AlignCenter)
        layout.addWidget(self.icon_lbl)

        text_box = QVBoxLayout()
        text_box.setContentsMargins(0, 0, 0, 0)
        text_box.setSpacing(1)

        title_text = info["title"]
        if info["is_minimized"]:
            title_text = f"[MIN] {title_text}"

        self.title_lbl = QLabel(title_text, self)
        self.title_lbl.setFont(make_ui_font(8.5, bold=True))
        self.title_lbl.setToolTip(info["title"])

        proc_str = f"{info['proc_display']} ({info['proc_name']})"
        self.proc_lbl = QLabel(proc_str, self)
        self.proc_lbl.setFont(make_ui_font(7.5, bold=False))

        text_box.addWidget(self.title_lbl)
        text_box.addWidget(self.proc_lbl)
        layout.addLayout(text_box, 1)

        is_dark = (self.transparency > 0)
        active_hex = self._resolve_slot_hex(is_dark)
        self.slot_icon = SlotLayoutIconWidget(info["grid_spec"], active_hex, info["size_label"], is_dark=is_dark, parent=self)
        layout.addWidget(self.slot_icon)

        # Direct Activate Button (keeps panel visible)
        self.activate_btn = QPushButton("\u2197", self)
        self.activate_btn.setFixedSize(30, 30)
        self.activate_btn.setCursor(CURSOR_POINTER)
        self.activate_btn.setToolTip("Activate Window (Keep Panel Open)")
        self.activate_btn.setFont(make_ui_font(12, bold=True))
        self.activate_btn.clicked.connect(lambda: self.activate_clicked.emit(self.hwnd))
        layout.addWidget(self.activate_btn)

        # Close Button
        self.close_btn = QPushButton("\u00d7", self)
        self.close_btn.setFixedSize(32, 32)
        self.close_btn.setCursor(CURSOR_POINTER)
        self.close_btn.setToolTip("Close Window")
        self.close_btn.setFont(make_ui_font(16, bold=True))
        self.close_btn.clicked.connect(lambda: self.close_clicked.emit(self.hwnd))
        layout.addWidget(self.close_btn)

        self.update_style(False, self.transparency)

    def _resolve_slot_hex(self, is_dark: bool) -> str:
        theme_key = self.info.get("badge_theme", "top_left")
        if self.is_screen_top or theme_key == "full":
            return PALETTE_ORANGE_LIGHT if is_dark else PALETTE_ORANGE
        return PALETTE_ROSE_LIGHT if is_dark else PALETTE_ROSE

    def update_style(self, selected: bool, transparency: int = None):
        self.is_selected = selected
        if transparency is not None:
            self.transparency = clamp_transparency(transparency)

        is_dark = (self.transparency > 0)
        self.slot_icon.set_theme_colors(self._resolve_slot_hex(is_dark), is_dark)

        if not is_dark:
            # 0% Transparency -> Light Mode on Pure White Background (#FFFFFF)
            if selected:
                bg = "rgba(225, 29, 72, 22)"
                hover_bg = "rgba(225, 29, 72, 34)"
                idx_col = PALETTE_ROSE
                title_col = PALETTE_ROSE_DEEP
                proc_col = PALETTE_ROSE
            elif self.is_screen_top:
                bg = "transparent"
                hover_bg = "rgba(194, 65, 12, 20)"
                idx_col = PALETTE_ORANGE
                title_col = PALETTE_ORANGE_DEEP
                proc_col = PALETTE_ORANGE
            else:
                bg = "transparent"
                hover_bg = "rgba(24, 24, 27, 14)"
                idx_col = PALETTE_BLACK_SUB
                title_col = PALETTE_BLACK
                proc_col = PALETTE_BLACK_SUB

            btn_base_col = PALETTE_BLACK_SUB
            act_hover_bg = "rgba(194, 65, 12, 28)"
            act_hover_col = PALETTE_ORANGE
            cls_hover_bg = "rgba(225, 29, 72, 28)"
            cls_hover_col = PALETTE_ROSE
        else:
            # >0% Transparency -> Crystal-Clear Dark Black-Gray Glass Mode
            if selected:
                bg = "rgba(244, 63, 94, 38)"
                hover_bg = "rgba(244, 63, 94, 54)"
                idx_col = PALETTE_ROSE_LIGHT
                title_col = "#FFE4E6"
                proc_col = PALETTE_ROSE_LIGHT
            elif self.is_screen_top:
                bg = "transparent"
                hover_bg = "rgba(251, 146, 60, 28)"
                idx_col = PALETTE_ORANGE_LIGHT
                title_col = "#FED7AA"
                proc_col = PALETTE_ORANGE_LIGHT
            else:
                bg = "transparent"
                hover_bg = "rgba(255, 255, 255, 22)"
                idx_col = "#A1A1AA"
                title_col = "#F4F4F5"
                proc_col = "#A1A1AA"

            btn_base_col = "#A1A1AA"
            act_hover_bg = "rgba(251, 146, 60, 38)"
            act_hover_col = PALETTE_ORANGE_LIGHT
            cls_hover_bg = "rgba(244, 63, 94, 38)"
            cls_hover_col = PALETTE_ROSE_LIGHT

        self.setStyleSheet(f"""
            QWidget#windowRow {{
                background-color: {bg};
                border: none;
                border-radius: 7px;
            }}
            QWidget#windowRow:hover {{
                background-color: {hover_bg};
                border: none;
            }}
        """)
        self.index_lbl.setStyleSheet(f"{FONT_STYLE_BASE} color: {idx_col}; background: transparent; border: none;")
        self.title_lbl.setStyleSheet(f"{FONT_STYLE_BASE} color: {title_col}; background: transparent; border: none;")
        self.proc_lbl.setStyleSheet(f"{FONT_STYLE_BASE} color: {proc_col}; background: transparent; border: none;")

        self.activate_btn.setStyleSheet(f"""
            QPushButton {{
                {FONT_STYLE_BASE}
                background-color: transparent;
                color: {btn_base_col};
                border: none;
                border-radius: 7px;
            }}
            QPushButton:hover {{
                background-color: {act_hover_bg};
                color: {act_hover_col};
            }}
        """)

        self.close_btn.setStyleSheet(f"""
            QPushButton {{
                {FONT_STYLE_BASE}
                background-color: transparent;
                color: {btn_base_col};
                border: none;
                border-radius: 7px;
            }}
            QPushButton:hover {{
                background-color: {cls_hover_bg};
                color: {cls_hover_col};
            }}
        """)


class PanelBridge(QtCore.QObject):
    show_signal = Signal(int, int)
    show_control_signal = Signal()

g_bridge = PanelBridge()


class MonitorWindowListPopup(QWidget):
    RESIZE_MARGIN = 12

    def __init__(self):
        super().__init__()
        self.setWindowFlags(FLAG_POPUP)
        self.setAttribute(WA_TRANSLUCENT)
        self.setMouseTracking(True)

        self.anchor_x = 0
        self.anchor_y = 0
        self.all_windows = []
        self.selected_hwnd = 0
        self.is_confirming_close_all = False
        self.is_context_menu_open = False
        self.has_initialized_size = False
        self._keep_open_guard_until = 0.0
        self._prev_mouse_down = False

        # Transparency state: 0% = pure white opaque, 1%~95% = clear black-gray translucent
        self.transparency = load_saved_transparency()
        self.sort_mode = load_saved_sort_mode()
        self.is_setting_open = False

        # Drag & Edge-Resize state
        self._is_dragging = False
        self._drag_offset = None
        self._resize_edges = ""
        self._resize_start_global = None
        self._resize_start_geom = None

        self.confirm_reset_timer = QTimer(self)
        self.confirm_reset_timer.setSingleShot(True)
        self.confirm_reset_timer.timeout.connect(self.reset_close_all_confirm)

        self.save_config_timer = QTimer(self)
        self.save_config_timer.setSingleShot(True)
        self.save_config_timer.timeout.connect(lambda: save_transparency_config(self.transparency))

        # 8-second inactivity auto-hide timer
        self.inactivity_timer = QTimer(self)
        self.inactivity_timer.setSingleShot(True)
        self.inactivity_timer.setInterval(INACTIVITY_TIMEOUT_MS)
        self.inactivity_timer.timeout.connect(self._on_inactivity_timeout)

        # Outside-click immediate dismissal watcher
        self.outside_click_timer = QTimer(self)
        self.outside_click_timer.setInterval(30)
        self.outside_click_timer.timeout.connect(self._check_outside_click)

        self.init_ui()
        self.apply_transparency_theme(self.transparency, save=False)
        QApplication.instance().installEventFilter(self)

    def init_ui(self):
        outer = QVBoxLayout(self)
        outer.setContentsMargins(10, 10, 10, 10)

        self.card = QWidget(self)
        self.card.setObjectName("mainCard")
        self.card.setMouseTracking(True)

        self.shadow_effect = QGraphicsDropShadowEffect(self)
        self.shadow_effect.setBlurRadius(26)
        self.shadow_effect.setOffset(0, 6)
        self.shadow_effect.setColor(QColor(24, 24, 27, 48))
        self.card.setGraphicsEffect(self.shadow_effect)

        card_layout = QVBoxLayout(self.card)
        card_layout.setContentsMargins(12, 10, 12, 10)
        card_layout.setSpacing(7)

        # --- Draggable Header Bar (Total Count + Sort + "setting" button) ---
        self.header_bar = QWidget(self.card)
        self.header_bar.setMouseTracking(True)
        self.header_bar.setCursor(CURSOR_SIZEALL)
        header = QHBoxLayout(self.header_bar)
        header.setContentsMargins(2, 0, 2, 0)
        header.setSpacing(6)

        self.count_lbl = QLabel("0 win", self.header_bar)
        self.count_lbl.setFont(make_ui_font(8.5, bold=True))

        self.sort_combo = QComboBox(self.header_bar)
        self.sort_combo.setFont(make_ui_font(8, bold=False))
        self.sort_combo.setCursor(CURSOR_POINTER)
        self.sort_combo.addItem("Sort: Recent", "recent")
        self.sort_combo.addItem("Sort: Left to Right", "left_to_right")
        self.sort_combo.addItem("Sort: App Group", "app_group")

        init_sort_idx = self.sort_combo.findData(self.sort_mode)
        self.sort_combo.setCurrentIndex(init_sort_idx if init_sort_idx >= 0 else 0)
        self.sort_combo.currentIndexChanged.connect(self.on_sort_mode_changed)

        # Text "setting" Toggle Button (replaces gear button)
        self.setting_btn = QPushButton("setting", self.header_bar)
        self.setting_btn.setCursor(CURSOR_POINTER)
        self.setting_btn.setToolTip("Setting (\u900f\u660e\u5ea6\u8c03\u8282)")
        self.setting_btn.setFont(make_ui_font(8, bold=True))
        self.setting_btn.clicked.connect(self.toggle_setting_panel)

        header.addWidget(self.count_lbl)
        header.addStretch(1)
        header.addWidget(self.sort_combo)
        header.addWidget(self.setting_btn)
        card_layout.addWidget(self.header_bar)

        # --- Collapsible Setting Panel (0% Solid White / >0% Clear Black-Gray Translucent) ---
        self.setting_panel = QFrame(self.card)
        self.setting_panel.setObjectName("settingPanel")
        self.setting_panel.setVisible(False)
        cp_layout = QVBoxLayout(self.setting_panel)
        cp_layout.setContentsMargins(10, 8, 10, 8)
        cp_layout.setSpacing(6)

        cp_top = QHBoxLayout()
        cp_top.setContentsMargins(0, 0, 0, 0)
        cp_top.setSpacing(6)

        self.cp_title_lbl = QLabel("Setting \u00b7 \u900f\u660e\u5ea6", self.setting_panel)
        self.cp_title_lbl.setFont(make_ui_font(8.5, bold=True))

        self.opacity_val_lbl = QLabel("", self.setting_panel)
        self.opacity_val_lbl.setFont(make_ui_font(8, bold=True))

        cp_top.addWidget(self.cp_title_lbl)
        cp_top.addStretch(1)
        cp_top.addWidget(self.opacity_val_lbl)
        cp_layout.addLayout(cp_top)

        self.opacity_slider = QSlider(ORIENT_HORIZONTAL, self.setting_panel)
        self.opacity_slider.setRange(0, 95)
        self.opacity_slider.setSingleStep(1)
        self.opacity_slider.setPageStep(5)
        self.opacity_slider.setValue(self.transparency)
        self.opacity_slider.setCursor(CURSOR_POINTER)
        self.opacity_slider.valueChanged.connect(self.on_opacity_slider_changed)
        cp_layout.addWidget(self.opacity_slider)

        # Quick Transparency Presets
        preset_row = QHBoxLayout()
        preset_row.setContentsMargins(0, 0, 0, 0)
        preset_row.setSpacing(5)

        presets = [
            ("0% \u767d\u5e95", 0),
            ("20%", 20),
            ("40%", 40),
            ("70%", 70),
            ("95% (\u6700\u4f4e5%)", 95),
        ]
        self.preset_buttons = []
        for label_txt, preset_val in presets:
            btn = QPushButton(label_txt, self.setting_panel)
            btn.setCursor(CURSOR_POINTER)
            btn.setFont(make_ui_font(7.5, bold=True))
            btn.clicked.connect(lambda checked=False, v=preset_val: self.set_transparency_from_preset(v))
            preset_row.addWidget(btn)
            self.preset_buttons.append((btn, preset_val))

        cp_layout.addLayout(preset_row)
        card_layout.addWidget(self.setting_panel)

        # --- Borderless Clean Search Box (No Focus Border Highlight) ---
        self.search_input = QLineEdit(self.card)
        self.search_input.setFont(make_ui_font(9, bold=False))
        self.search_input.setPlaceholderText("filter")
        self.search_input.setClearButtonEnabled(True)
        self.search_input.textChanged.connect(self.render_list)
        card_layout.addWidget(self.search_input)

        # --- Transparent Window List ---
        self.list_widget = QListWidget(self.card)
        self.list_widget.setVerticalScrollMode(SCROLL_PER_PIXEL)
        self.list_widget.setHorizontalScrollBarPolicy(Qt.ScrollBarPolicy.ScrollBarAlwaysOff if hasattr(Qt, "ScrollBarPolicy") else Qt.ScrollBarAlwaysOff)
        self.list_widget.setSpacing(2)
        self.list_widget.setContextMenuPolicy(CONTEXT_CUSTOM)
        self.list_widget.currentRowChanged.connect(self.on_row_selected)
        self.list_widget.itemClicked.connect(self.on_item_clicked)
        self.list_widget.itemDoubleClicked.connect(self.on_item_double_clicked)
        self.list_widget.customContextMenuRequested.connect(self.on_context_menu)
        card_layout.addWidget(self.list_widget, 1)

        # --- Footer Bar ---
        footer = QHBoxLayout()
        footer.setSpacing(6)

        self.refresh_btn = QPushButton("Refresh", self.card)
        self.refresh_btn.setCursor(CURSOR_POINTER)
        self.refresh_btn.setFont(make_ui_font(8, bold=True))
        self.refresh_btn.clicked.connect(lambda: self.refresh_windows(reposition=False))

        self.activate_selected_btn = QPushButton("Activate", self.card)
        self.activate_selected_btn.setCursor(CURSOR_POINTER)
        self.activate_selected_btn.setFont(make_ui_font(8, bold=True))
        self.activate_selected_btn.clicked.connect(self.activate_current_selected_keep_open)

        self.close_all_btn = QPushButton("Close All", self.card)
        self.close_all_btn.setCursor(CURSOR_POINTER)
        self.close_all_btn.setFont(make_ui_font(8, bold=True))
        self.close_all_btn.clicked.connect(self.on_close_all_clicked)

        footer.addWidget(self.refresh_btn)
        footer.addWidget(self.activate_selected_btn)
        footer.addStretch(1)
        footer.addWidget(self.close_all_btn)
        card_layout.addLayout(footer)

        outer.addWidget(self.card)

        self.setMinimumSize(360, 280)
        self.resize(DEFAULT_PANEL_WIDTH, DEFAULT_PANEL_HEIGHT)

    # --- Inactivity Auto-Hide & Outside Click Immediate Dismissal ---
    def reset_inactivity_timer(self):
        if self.isVisible():
            self.inactivity_timer.start(INACTIVITY_TIMEOUT_MS)

    def _on_inactivity_timeout(self):
        if not self.isVisible():
            return
        if self.is_context_menu_open or self._is_dragging or self._resize_edges:
            self.reset_inactivity_timer()
            return
        self.hide()

    def _check_outside_click(self):
        if not self.isVisible() or self.is_context_menu_open:
            self._prev_mouse_down = False
            return

        l_down = bool(user32.GetAsyncKeyState(0x01) & 0x8000)
        r_down = bool(user32.GetAsyncKeyState(0x02) & 0x8000)
        m_down = bool(user32.GetAsyncKeyState(0x04) & 0x8000)
        any_down = l_down or r_down or m_down

        if any_down and not self._prev_mouse_down:
            self._prev_mouse_down = True
            if not self.frameGeometry().contains(QCursor.pos()):
                self.hide()
                return
        elif not any_down:
            self._prev_mouse_down = False

    def hideEvent(self, event):
        self.inactivity_timer.stop()
        self.outside_click_timer.stop()
        self._prev_mouse_down = False
        super().hideEvent(event)

    # --- Setting Panel & 0% White / >0% Crystal-Clear Black-Gray Glass Theme ---
    def toggle_setting_panel(self):
        self.reset_inactivity_timer()
        self.is_setting_open = not self.is_setting_open
        self.setting_panel.setVisible(self.is_setting_open)
        self._update_setting_btn_style()

    def open_with_setting_panel(self):
        if not self.isVisible():
            pt = wintypes.POINT()
            if user32.GetCursorPos(ctypes.byref(pt)):
                self.show_at(pt.x, pt.y)
            else:
                pos = QCursor.pos()
                self.show_at(pos.x(), pos.y())
        self.is_setting_open = True
        self.setting_panel.setVisible(True)
        self._update_setting_btn_style()
        self.reset_inactivity_timer()

    def _update_setting_btn_style(self):
        is_dark = (self.transparency > 0)
        if self.is_setting_open:
            bg = "rgba(244, 63, 94, 42)" if is_dark else "rgba(225, 29, 72, 26)"
            fg = PALETTE_ROSE_LIGHT if is_dark else PALETTE_ROSE
            hover_bg = "rgba(244, 63, 94, 62)" if is_dark else "rgba(225, 29, 72, 42)"
            self.setting_btn.setStyleSheet(f"""
                QPushButton {{
                    {FONT_STYLE_BASE}
                    background-color: {bg};
                    color: {fg};
                    border: none;
                    border-radius: 6px;
                    padding: 3px 9px;
                }}
                QPushButton:hover {{
                    background-color: {hover_bg};
                }}
            """)
        else:
            bg = "rgba(255, 255, 255, 18)" if is_dark else "#F4F4F5"
            fg = "#E4E4E7" if is_dark else PALETTE_BLACK
            hover_bg = "rgba(255, 255, 255, 34)" if is_dark else "#E4E4E7"
            hover_fg = PALETTE_ROSE_LIGHT if is_dark else PALETTE_ROSE
            self.setting_btn.setStyleSheet(f"""
                QPushButton {{
                    {FONT_STYLE_BASE}
                    background-color: {bg};
                    color: {fg};
                    border: none;
                    border-radius: 6px;
                    padding: 3px 9px;
                }}
                QPushButton:hover {{
                    background-color: {hover_bg};
                    color: {hover_fg};
                }}
            """)

    def on_opacity_slider_changed(self, value: int):
        self.reset_inactivity_timer()
        self.apply_transparency_theme(value, save=True)

    def set_transparency_from_preset(self, value: int):
        self.reset_inactivity_timer()
        clamped = clamp_transparency(value)
        if self.opacity_slider.value() != clamped:
            self.opacity_slider.setValue(clamped)
        else:
            self.apply_transparency_theme(clamped, save=True)

    def apply_transparency_theme(self, transparency: int, save: bool = True):
        t = clamp_transparency(transparency)
        self.transparency = t
        opacity_pct = 100 - t
        is_dark = (t > 0)

        # Update status label inside Setting Panel
        if t == 0:
            self.opacity_val_lbl.setText("0% (\u767d\u5e95)")
        elif t == 95:
            self.opacity_val_lbl.setText("95% (\u6700\u4f4e5%\u53ef\u89c1)")
        else:
            self.opacity_val_lbl.setText(f"{t}% (\u53ef\u89c1{opacity_pct}%)")

        rose_accent = PALETTE_ROSE_LIGHT if is_dark else PALETTE_ROSE
        rose_pill_bg = "rgba(244, 63, 94, 34)" if is_dark else "rgba(225, 29, 72, 24)"
        self.cp_title_lbl.setStyleSheet(
            f"{FONT_STYLE_BASE} color: {'#F4F4F5' if is_dark else PALETTE_BLACK}; background: transparent; border: none;"
        )
        self.opacity_val_lbl.setStyleSheet(
            f"{FONT_STYLE_BASE} color: {rose_accent}; background: {rose_pill_bg}; "
            f"border-radius: 5px; padding: 2px 7px;"
        )

        # Update slider styling
        groove_bg = "rgba(255, 255, 255, 34)" if is_dark else "rgba(24, 24, 27, 38)"
        handle_bg = "#18181B" if is_dark else "#FFFFFF"
        self.opacity_slider.setStyleSheet(f"""
            QSlider::groove:horizontal {{
                height: 5px;
                background: {groove_bg};
                border-radius: 2px;
            }}
            QSlider::sub-page:horizontal {{
                background: {rose_accent};
                border-radius: 2px;
            }}
            QSlider::handle:horizontal {{
                background: {handle_bg};
                border: 2px solid {rose_accent};
                width: 13px;
                height: 13px;
                margin: -4px 0;
                border-radius: 7px;
            }}
            QSlider::handle:horizontal:hover {{
                border: 2px solid {PALETTE_ORANGE_LIGHT if is_dark else PALETTE_ORANGE};
            }}
        """)

        # Update preset pill highlights
        for btn, p_val in self.preset_buttons:
            is_cur = (p_val == t)
            if is_cur:
                btn.setStyleSheet(f"""
                    QPushButton {{
                        {FONT_STYLE_BASE}
                        background-color: {PALETTE_ROSE};
                        color: #FFFFFF;
                        border: none;
                        border-radius: 5px;
                        padding: 3px 6px;
                    }}
                """)
            else:
                p_bg = "rgba(255, 255, 255, 18)" if is_dark else "rgba(24, 24, 27, 14)"
                p_fg = "#E4E4E7" if is_dark else PALETTE_BLACK
                p_hv = "rgba(244, 63, 94, 34)" if is_dark else "rgba(225, 29, 72, 24)"
                btn.setStyleSheet(f"""
                    QPushButton {{
                        {FONT_STYLE_BASE}
                        background-color: {p_bg};
                        color: {p_fg};
                        border: none;
                        border-radius: 5px;
                        padding: 3px 6px;
                    }}
                    QPushButton:hover {{
                        background-color: {p_hv};
                        color: {rose_accent};
                    }}
                """)

        if not is_dark:
            # 0% Transparency -> Pure White Solid Background (#FFFFFF)
            self.shadow_effect.setEnabled(True)
            self.card.setStyleSheet(f"""
                QWidget#mainCard {{
                    {FONT_STYLE_BASE}
                    background-color: #FFFFFF;
                    border: none;
                    border-radius: 12px;
                }}
            """)
            ctrl_bg = "#F4F4F5"
            ctrl_hover = "#E4E4E7"
            text_fg = PALETTE_BLACK
            cp_bg = "#FAFAFA"
            cp_border = "1px solid #E4E4E7"
            count_bg = PALETTE_BLACK
            count_fg = "#FFFFFF"
            count_border = "none"
            scroll_col = "rgba(24, 24, 27, 70)"
            combo_popup_bg = "#FAFAFA"
            combo_popup_border = "1px solid #D4D4D8"
            combo_popup_fg = PALETTE_BLACK
        else:
            # >0% Transparency -> Crystal-Clear Dark Black-Gray Glass (rgba(18, 20, 24, alpha))
            self.shadow_effect.setEnabled(False)
            card_alpha = max(13, int(round(255 * opacity_pct / 100.0)))
            edge_alpha = max(16, min(52, int(card_alpha * 0.22)))

            self.card.setStyleSheet(f"""
                QWidget#mainCard {{
                    {FONT_STYLE_BASE}
                    background-color: rgba(18, 20, 24, {card_alpha});
                    border: 1px solid rgba(255, 255, 255, {edge_alpha});
                    border-radius: 12px;
                }}
            """)
            sub_alpha = max(12, min(30, int(card_alpha * 0.14)))
            sub_hover = max(22, min(48, int(card_alpha * 0.24)))
            ctrl_bg = f"rgba(255, 255, 255, {sub_alpha})"
            ctrl_hover = f"rgba(255, 255, 255, {sub_hover})"
            text_fg = "#F4F4F5"
            cp_bg = f"rgba(255, 255, 255, {max(14, min(34, int(card_alpha * 0.16)))})"
            cp_border = f"1px solid rgba(255, 255, 255, {max(16, min(46, int(card_alpha * 0.20)))})"
            count_bg = f"rgba(255, 255, 255, {max(18, min(42, int(card_alpha * 0.18)))})"
            count_fg = "#F4F4F5"
            count_border = f"1px solid rgba(255, 255, 255, {max(16, min(44, int(card_alpha * 0.20)))})"
            scroll_col = "rgba(255, 255, 255, 58)"
            combo_popup_bg = "#181A1F"
            combo_popup_border = "1px solid rgba(255, 255, 255, 36)"
            combo_popup_fg = "#F4F4F5"

        self.setting_panel.setStyleSheet(f"""
            QFrame#settingPanel {{
                background-color: {cp_bg};
                border: {cp_border};
                border-radius: 8px;
            }}
        """)

        self.count_lbl.setStyleSheet(
            f"{FONT_STYLE_BASE} color: {count_fg}; background: {count_bg}; "
            f"border: {count_border}; border-radius: 5px; padding: 2px 8px;"
        )

        self.sort_combo.setStyleSheet(f"""
            QComboBox {{
                {FONT_STYLE_BASE}
                background-color: {ctrl_bg};
                color: {text_fg};
                border: none;
                border-radius: 6px;
                padding: 3px 9px;
                min-width: 142px;
            }}
            QComboBox:hover {{
                background-color: {ctrl_hover};
            }}
            QComboBox::drop-down {{
                border: none;
            }}
            QComboBox QAbstractItemView {{
                background-color: {combo_popup_bg};
                color: {combo_popup_fg};
                border: {combo_popup_border};
                selection-background-color: rgba(244, 63, 94, 42);
                selection-color: {rose_accent};
                outline: none;
            }}
        """)

        # Borderless search box with zero focus border highlight
        self.search_input.setStyleSheet(f"""
            QLineEdit {{
                {FONT_STYLE_BASE}
                background-color: {ctrl_bg};
                color: {text_fg};
                border: none;
                outline: none;
                border-radius: 7px;
                padding: 6px 10px;
            }}
            QLineEdit:focus {{
                background-color: {ctrl_hover};
                border: none;
                outline: none;
            }}
        """)

        self.list_widget.setStyleSheet(f"""
            QListWidget {{
                background-color: transparent;
                border: none;
                outline: none;
            }}
            QListWidget::item {{
                background-color: transparent;
                border: none;
                padding: 0px;
            }}
            QScrollBar:vertical {{
                width: 5px;
                background: transparent;
            }}
            QScrollBar::handle:vertical {{
                background: {scroll_col};
                border-radius: 2px;
                min-height: 24px;
            }}
            QScrollBar::add-line:vertical, QScrollBar::sub-line:vertical {{
                height: 0px;
            }}
        """)

        self.refresh_btn.setStyleSheet(f"""
            QPushButton {{
                {FONT_STYLE_BASE}
                background-color: {ctrl_bg};
                color: {text_fg};
                border: none;
                border-radius: 6px;
                padding: 5px 12px;
            }}
            QPushButton:hover {{
                background-color: {ctrl_hover};
                color: {rose_accent};
            }}
        """)

        act_bg = "rgba(251, 146, 60, 32)" if is_dark else "rgba(194, 65, 12, 26)"
        act_hv = "rgba(251, 146, 60, 52)" if is_dark else "rgba(194, 65, 12, 46)"
        act_fg = PALETTE_ORANGE_LIGHT if is_dark else PALETTE_ORANGE
        self.activate_selected_btn.setStyleSheet(f"""
            QPushButton {{
                {FONT_STYLE_BASE}
                background-color: {act_bg};
                color: {act_fg};
                border: none;
                border-radius: 6px;
                padding: 5px 14px;
            }}
            QPushButton:hover {{
                background-color: {act_hv};
            }}
        """)

        if self.is_confirming_close_all:
            self.apply_close_all_confirm_style()
        else:
            self.apply_close_all_normal_style()

        self._update_setting_btn_style()

        # Update all existing list rows immediately
        cur_row = self.list_widget.currentRow()
        for i in range(self.list_widget.count()):
            item = self.list_widget.item(i)
            widget = self.list_widget.itemWidget(item)
            if isinstance(widget, WindowRowWidget):
                widget.update_style(i == cur_row, t)

        if save:
            self.save_config_timer.start(220)

    # --- All-Edge Borderless Resize, Drag-to-Move & Activity Reset Event Filter ---
    def _detect_resize_edges(self, local_pos) -> str:
        x, y = local_pos.x(), local_pos.y()
        w, h = self.width(), self.height()
        m = self.RESIZE_MARGIN
        edges = ""
        if y <= m:
            edges += "T"
        elif y >= h - m:
            edges += "B"
        if x <= m:
            edges += "L"
        elif x >= w - m:
            edges += "R"
        return edges

    def _apply_edge_cursor(self, edges: str):
        if edges in ("TL", "BR"):
            self.setCursor(CURSOR_FDIAG)
        elif edges in ("TR", "BL"):
            self.setCursor(CURSOR_BDIAG)
        elif edges in ("L", "R"):
            self.setCursor(CURSOR_HOR)
        elif edges in ("T", "B"):
            self.setCursor(CURSOR_VER)
        else:
            self.unsetCursor()

    def eventFilter(self, obj, event):
        if not self.isVisible():
            return super().eventFilter(obj, event)

        ev_type = event.type()
        t_move = QtCore.QEvent.Type.MouseMove if hasattr(QtCore.QEvent, "Type") else QtCore.QEvent.MouseMove
        t_press = QtCore.QEvent.Type.MouseButtonPress if hasattr(QtCore.QEvent, "Type") else QtCore.QEvent.MouseButtonPress
        t_release = QtCore.QEvent.Type.MouseButtonRelease if hasattr(QtCore.QEvent, "Type") else QtCore.QEvent.MouseButtonRelease
        t_wheel = QtCore.QEvent.Type.Wheel if hasattr(QtCore.QEvent, "Type") else QtCore.QEvent.Wheel
        t_key = QtCore.QEvent.Type.KeyPress if hasattr(QtCore.QEvent, "Type") else QtCore.QEvent.KeyPress

        if ev_type in (t_move, t_press, t_release, t_wheel, t_key):
            if isinstance(obj, QWidget) and (obj is self or self.isAncestorOf(obj)):
                self.reset_inactivity_timer()

                if ev_type in (t_move, t_press, t_release):
                    gpos = event.globalPosition().toPoint() if hasattr(event, "globalPosition") else event.globalPos()
                    lpos = self.mapFromGlobal(gpos)

                    if ev_type == t_move:
                        if self._resize_edges and self._resize_start_geom is not None:
                            dx = gpos.x() - self._resize_start_global.x()
                            dy = gpos.y() - self._resize_start_global.y()
                            geom = QRect(self._resize_start_geom)
                            min_w, min_h = self.minimumWidth(), self.minimumHeight()

                            if "L" in self._resize_edges:
                                new_left = min(geom.right() - min_w + 1, geom.left() + dx)
                                geom.setLeft(new_left)
                            if "R" in self._resize_edges:
                                new_w = max(min_w, geom.width() + dx)
                                geom.setWidth(new_w)
                            if "T" in self._resize_edges:
                                new_top = min(geom.bottom() - min_h + 1, geom.top() + dy)
                                geom.setTop(new_top)
                            if "B" in self._resize_edges:
                                new_h = max(min_h, geom.height() + dy)
                                geom.setHeight(new_h)

                            self.setGeometry(geom)
                            return True

                        if self._is_dragging and self._drag_offset is not None:
                            self.move(gpos - self._drag_offset)
                            return True

                        edges = self._detect_resize_edges(lpos)
                        self._apply_edge_cursor(edges)

                    elif ev_type == t_press and event.button() == MOUSE_LEFT:
                        edges = self._detect_resize_edges(lpos)
                        if edges:
                            self._resize_edges = edges
                            self._resize_start_global = gpos
                            self._resize_start_geom = QRect(self.geometry())
                            return True

                        child = self.childAt(lpos)
                        if not isinstance(child, (QPushButton, QComboBox, QLineEdit, QSlider)) and not self.list_widget.isAncestorOf(child):
                            self._is_dragging = True
                            self._drag_offset = gpos - self.frameGeometry().topLeft()
                            return True

                    elif ev_type == t_release and event.button() == MOUSE_LEFT:
                        if self._resize_edges:
                            self._resize_edges = ""
                            self._resize_start_global = None
                            self._resize_start_geom = None
                            return True
                        if self._is_dragging:
                            self._is_dragging = False
                            self._drag_offset = None
                            return True

        return super().eventFilter(obj, event)

    def apply_close_all_normal_style(self):
        is_dark = (self.transparency > 0)
        bg = "rgba(244, 63, 94, 32)" if is_dark else "rgba(225, 29, 72, 24)"
        hv = "rgba(244, 63, 94, 52)" if is_dark else "rgba(225, 29, 72, 44)"
        fg = PALETTE_ROSE_LIGHT if is_dark else PALETTE_ROSE
        self.close_all_btn.setText("Close All")
        self.close_all_btn.setStyleSheet(f"""
            QPushButton {{
                {FONT_STYLE_BASE}
                background-color: {bg};
                color: {fg};
                border: none;
                border-radius: 6px;
                padding: 5px 12px;
            }}
            QPushButton:hover {{
                background-color: {hv};
            }}
        """)

    def apply_close_all_confirm_style(self):
        self.close_all_btn.setText("Confirm Close All?")
        self.close_all_btn.setStyleSheet(f"""
            QPushButton {{
                {FONT_STYLE_BASE}
                background-color: {PALETTE_ROSE};
                color: #FFFFFF;
                border: none;
                border-radius: 6px;
                padding: 5px 12px;
            }}
            QPushButton:hover {{
                background-color: {PALETTE_ROSE_DEEP};
            }}
        """)

    def reset_close_all_confirm(self):
        self.is_confirming_close_all = False
        self.apply_close_all_normal_style()

    def schedule_multi_stage_refresh(self):
        for delay_ms in (180, 480, 950):
            QTimer.singleShot(delay_ms, lambda: self.refresh_windows(reposition=False))

    def show_at(self, x: int, y: int):
        if x == 0 and y == 0:
            pt = wintypes.POINT()
            if user32.GetCursorPos(ctypes.byref(pt)):
                x, y = pt.x, pt.y
        self.anchor_x = x
        self.anchor_y = y
        self.selected_hwnd = 0
        self.search_input.clear()
        self.reset_close_all_confirm()

        if not self.has_initialized_size:
            self.resize(DEFAULT_PANEL_WIDTH, DEFAULT_PANEL_HEIGHT)
            self.has_initialized_size = True

        self.refresh_windows(reposition=True)

        self._prev_mouse_down = bool(
            (user32.GetAsyncKeyState(0x01) & 0x8000)
            or (user32.GetAsyncKeyState(0x02) & 0x8000)
            or (user32.GetAsyncKeyState(0x04) & 0x8000)
        )

        self.show()
        self.raise_()
        self.activateWindow()
        self.search_input.setFocus()

        self.reset_inactivity_timer()
        self.outside_click_timer.start()

    def refresh_windows(self, reposition: bool = False):
        self.reset_inactivity_timer()
        my_hwnd = int(self.winId()) if self.winId() else 0
        wins, mon_rect, work_rect = get_monitor_windows(self.anchor_x, self.anchor_y, exclude_hwnd=my_hwnd)
        self.all_windows = wins

        kw = self.search_input.text().strip().lower()
        if kw and len(wins) > 0:
            has_match = any(
                kw in it["title"].lower() or kw in it["proc_name"].lower() or kw in it["proc_display"].lower()
                for it in wins
            )
            if not has_match:
                self.search_input.blockSignals(True)
                self.search_input.clear()
                self.search_input.blockSignals(False)

        self.render_list()

        if reposition:
            wL, wT, wR, wB = work_rect
            avail_w = max(360, wR - wL - 24)
            avail_h = max(280, wB - wT - 24)
            panel_w = min(self.width(), avail_w)
            panel_h = min(self.height(), avail_h)
            if panel_w != self.width() or panel_h != self.height():
                self.resize(panel_w, panel_h)

            pos_x = max(wL + 12, min(self.anchor_x - panel_w // 2, wR - panel_w - 12))
            pos_y = max(wT + 12, min(self.anchor_y - 40, wB - panel_h - 12))
            self.move(pos_x, pos_y)

    def on_sort_mode_changed(self):
        mode = normalize_sort_mode(self.sort_combo.currentData())
        self.sort_mode = mode
        save_sort_mode_config(mode)
        self.render_list()

    def sort_windows(self, items: list) -> list:
        mode = normalize_sort_mode(self.sort_combo.currentData())
        if mode == "left_to_right":
            # 1. Left-to-right, then top-to-bottom (20px tolerance prevents DWM shadow border jitter)
            return sorted(
                items,
                key=lambda it: (round(it["rect"][0] / 20), round(it["rect"][1] / 20), it["z_order"]),
            )
        elif mode == "app_group":
            # 3. Group identical applications together (groups & items ordered by most recent usage)
            app_min_z = {}
            for it in items:
                key = (it["proc_display"].lower(), it["proc_name"].lower())
                if key not in app_min_z or it["z_order"] < app_min_z[key]:
                    app_min_z[key] = it["z_order"]
            return sorted(
                items,
                key=lambda it: (
                    app_min_z[(it["proc_display"].lower(), it["proc_name"].lower())],
                    it["proc_display"].lower(),
                    it["proc_name"].lower(),
                    it["z_order"],
                ),
            )
        else:
            # 2. Default (recent): Most recently used window order (Z-Order)
            return sorted(items, key=lambda it: it["z_order"])

    def render_list(self):
        self.reset_inactivity_timer()
        prev_hwnd = self.selected_hwnd
        if not prev_hwnd:
            cur_item = self.list_widget.currentItem()
            if cur_item:
                prev_hwnd = cur_item.data(Qt.ItemDataRole.UserRole if hasattr(Qt, "ItemDataRole") else Qt.UserRole) or 0

        kw = self.search_input.text().strip().lower()
        filtered = []
        for it in self.all_windows:
            if kw:
                if kw not in it["title"].lower() and kw not in it["proc_name"].lower() and kw not in it["proc_display"].lower():
                    continue
            filtered.append(it)

        sorted_items = self.sort_windows(filtered)
        self.list_widget.clear()

        target_row = 0
        for idx, info in enumerate(sorted_items):
            ico = get_window_icon(info["hwnd"], info["proc_path"])
            row_widget = WindowRowWidget(idx + 1, info, ico, self.transparency, self.list_widget)
            row_widget.activate_clicked.connect(self.activate_window_keep_open)
            row_widget.close_clicked.connect(self.close_single_window)

            item = QListWidgetItem(self.list_widget)
            item.setSizeHint(QSize(0, 40))
            item.setData(Qt.ItemDataRole.UserRole if hasattr(Qt, "ItemDataRole") else Qt.UserRole, info["hwnd"])
            self.list_widget.addItem(item)
            self.list_widget.setItemWidget(item, row_widget)

            if prev_hwnd and info["hwnd"] == prev_hwnd:
                target_row = idx
            elif not prev_hwnd and info["is_screen_top"]:
                target_row = idx

        total_all = len(self.all_windows)
        if kw and len(sorted_items) != total_all:
            self.count_lbl.setText(f"{len(sorted_items)}/{total_all} win")
        else:
            self.count_lbl.setText(f"{total_all} win")

        if len(sorted_items) > 0:
            self.list_widget.setCurrentRow(target_row)
            cur = self.list_widget.item(target_row)
            if cur:
                self.selected_hwnd = cur.data(Qt.ItemDataRole.UserRole if hasattr(Qt, "ItemDataRole") else Qt.UserRole) or 0
        else:
            self.selected_hwnd = 0

    def on_row_selected(self, row: int):
        self.reset_inactivity_timer()
        for i in range(self.list_widget.count()):
            item = self.list_widget.item(i)
            widget = self.list_widget.itemWidget(item)
            if isinstance(widget, WindowRowWidget):
                widget.update_style(i == row, self.transparency)

    def on_item_clicked(self, item: QListWidgetItem):
        self.reset_inactivity_timer()
        hwnd = item.data(Qt.ItemDataRole.UserRole if hasattr(Qt, "ItemDataRole") else Qt.UserRole) or 0
        if not hwnd:
            return
        if hwnd == self.selected_hwnd:
            self.activate_window_and_hide(hwnd)
        else:
            self.selected_hwnd = hwnd

    def on_item_double_clicked(self, item: QListWidgetItem):
        hwnd = item.data(Qt.ItemDataRole.UserRole if hasattr(Qt, "ItemDataRole") else Qt.UserRole) or 0
        if hwnd:
            self.activate_window_and_hide(hwnd)

    def activate_window_and_hide(self, hwnd: int):
        if hwnd:
            self.hide()
            activate_window_force(hwnd)

    def activate_window_keep_open(self, hwnd: int):
        """
        Activate target window in foreground while keeping this panel visible and topmost.
        """
        if not hwnd:
            return
        self.reset_inactivity_timer()
        self.selected_hwnd = hwnd
        self._keep_open_guard_until = time.monotonic() + 0.65

        activate_window_force(hwnd)

        def _reassert_topmost():
            if not self.isVisible():
                self.show()
            my_hwnd = int(self.winId()) if self.winId() else 0
            if my_hwnd:
                # HWND_TOPMOST (-1), SWP_NOSIZE | SWP_NOMOVE | SWP_NOACTIVATE | SWP_SHOWWINDOW = 0x0053
                user32.SetWindowPos(my_hwnd, -1, 0, 0, 0, 0, 0x0053)
            self.raise_()
            self.refresh_windows(reposition=False)

        QTimer.singleShot(60, _reassert_topmost)
        QTimer.singleShot(200, _reassert_topmost)

    def activate_current_selected_keep_open(self):
        cur = self.list_widget.currentItem()
        if cur:
            hwnd = cur.data(Qt.ItemDataRole.UserRole if hasattr(Qt, "ItemDataRole") else Qt.UserRole) or 0
            if hwnd:
                self.activate_window_keep_open(hwnd)

    def close_single_window(self, hwnd: int):
        self.reset_inactivity_timer()
        close_window_safe(hwnd)
        self.schedule_multi_stage_refresh()

    def close_same_app_windows(self, proc_name: str, proc_path: str, proc_display: str):
        self.reset_inactivity_timer()
        target_proc = proc_name.lower()
        target_path = proc_path.lower() if proc_path else ""
        targets = []
        for it in self.all_windows:
            same_proc = (it["proc_name"].lower() == target_proc)
            same_path = (target_path != "" and it["proc_path"].lower() == target_path)
            if same_proc or same_path:
                targets.append(it["hwnd"])

        for h in targets:
            close_window_safe(h)

        send_toast_notification(f"Closed {len(targets)} {proc_display} windows", 1500)
        self.schedule_multi_stage_refresh()

    def on_close_all_clicked(self):
        self.reset_inactivity_timer()
        if not self.all_windows:
            return
        if not self.is_confirming_close_all:
            self.is_confirming_close_all = True
            self.apply_close_all_confirm_style()
            self.confirm_reset_timer.start(3500)
            return

        self.confirm_reset_timer.stop()
        self.reset_close_all_confirm()
        total = len(self.all_windows)
        for it in self.all_windows:
            close_window_safe(it["hwnd"])
        send_toast_notification(f"Closed all {total} windows on display", 1600)
        self.schedule_multi_stage_refresh()

    def on_context_menu(self, pos):
        self.reset_inactivity_timer()
        item = self.list_widget.itemAt(pos)
        if not item:
            return
        widget = self.list_widget.itemWidget(item)
        if not isinstance(widget, WindowRowWidget):
            return

        info = widget.info
        hwnd = info["hwnd"]
        proc_name = info["proc_name"]
        proc_path = info["proc_path"]
        proc_display = info["proc_display"]
        same_count = sum(1 for it in self.all_windows if it["proc_name"].lower() == proc_name.lower())

        is_dark = (self.transparency > 0)
        menu_bg = "#181A1F" if is_dark else "#FAFAFA"
        menu_bd = "1px solid rgba(255, 255, 255, 36)" if is_dark else "1px solid #D4D4D8"
        menu_fg = "#F4F4F5" if is_dark else PALETTE_BLACK
        menu_sel_bg = "rgba(244, 63, 94, 42)" if is_dark else "rgba(225, 29, 72, 26)"
        menu_sel_fg = PALETTE_ROSE_LIGHT if is_dark else PALETTE_ROSE

        self.is_context_menu_open = True
        menu = QMenu(self)
        menu.setFont(make_ui_font(9, bold=False))
        menu.setStyleSheet(f"""
            QMenu {{
                {FONT_STYLE_BASE}
                background-color: {menu_bg};
                border: {menu_bd};
                border-radius: 8px;
                padding: 4px;
            }}
            QMenu::item {{
                padding: 6px 18px;
                border-radius: 5px;
                color: {menu_fg};
            }}
            QMenu::item:selected {{
                background-color: {menu_sel_bg};
                color: {menu_sel_fg};
            }}
        """)

        act_activate = menu.addAction("Activate Window")
        act_close = menu.addAction("Close Window")
        act_close_same = menu.addAction(f"Close All {proc_display} ({same_count})")
        menu.addSeparator()
        act_min = menu.addAction("Minimize Window")
        act_max = menu.addAction("Maximize / Restore")
        menu.addSeparator()
        act_setting = menu.addAction("Setting (\u900f\u660e\u5ea6\u8c03\u8282)")

        chosen = menu.exec(self.list_widget.mapToGlobal(pos))
        self.is_context_menu_open = False
        self.reset_inactivity_timer()

        if chosen == act_activate:
            self.activate_window_keep_open(hwnd)
        elif chosen == act_close:
            self.close_single_window(hwnd)
        elif chosen == act_close_same:
            self.close_same_app_windows(proc_name, proc_path, proc_display)
        elif chosen == act_min:
            user32.ShowWindow(hwnd, 6)
            self.schedule_multi_stage_refresh()
        elif chosen == act_max:
            if user32.IsZoomed(hwnd):
                user32.ShowWindow(hwnd, 9)
            else:
                user32.ShowWindow(hwnd, 3)
            self.schedule_multi_stage_refresh()
        elif chosen == act_setting:
            self.open_with_setting_panel()

    def keyPressEvent(self, event):
        self.reset_inactivity_timer()
        key = event.key()
        if key == KEY_ESC:
            self.hide()
            return
        if key in (KEY_RETURN, KEY_ENTER):
            cur = self.list_widget.currentItem()
            if cur:
                hwnd = cur.data(Qt.ItemDataRole.UserRole if hasattr(Qt, "ItemDataRole") else Qt.UserRole) or 0
                if hwnd:
                    self.activate_window_and_hide(hwnd)
            return
        if key == KEY_DELETE:
            cur = self.list_widget.currentItem()
            if cur:
                hwnd = cur.data(Qt.ItemDataRole.UserRole if hasattr(Qt, "ItemDataRole") else Qt.UserRole)
                if hwnd:
                    self.close_single_window(hwnd)
            return
        super().keyPressEvent(event)

    def changeEvent(self, event):
        ev_type = event.type()
        act_change = QtCore.QEvent.Type.ActivationChange if hasattr(QtCore.QEvent, "Type") else QtCore.QEvent.ActivationChange
        if ev_type == act_change:
            if time.monotonic() < self._keep_open_guard_until:
                return
            if not self.isActiveWindow() and not self.is_context_menu_open:
                self.hide()
        super().changeEvent(event)


# ------------------------------------------------------------------------------
# 6. System Tray Controller (Left-Click Show List, Setting, Test Toast, Reload, Exit)
# ------------------------------------------------------------------------------
class WindowListTrayController:
    def __init__(self, app: QApplication, popup: MonitorWindowListPopup):
        self.app = app
        self.popup = popup
        self.tray = QSystemTrayIcon(resolve_tray_icon(), self.app)
        self.tray.setToolTip("Raymond Window List Manager (Click to Open)")

        self.menu = QMenu()
        self.menu.setFont(make_ui_font(9, bold=False))
        self.menu.setStyleSheet(f"""
            QMenu {{
                {FONT_STYLE_BASE}
                background-color: #181A1F;
                border: 1px solid rgba(255, 255, 255, 36);
                border-radius: 8px;
                padding: 4px;
            }}
            QMenu::item {{
                padding: 6px 18px;
                border-radius: 5px;
                color: #F4F4F5;
            }}
            QMenu::item:selected {{
                background-color: rgba(244, 63, 94, 42);
                color: {PALETTE_ROSE_LIGHT};
            }}
        """)

        act_open = self.menu.addAction("Open Window List")
        act_setting = self.menu.addAction("Setting (Opacity)")
        act_test_toast = self.menu.addAction("Test Toast Notification")
        self.menu.addSeparator()
        act_reload = self.menu.addAction("Reload Service")
        act_exit = self.menu.addAction("Exit Service")

        act_open.triggered.connect(self.open_at_cursor)
        act_setting.triggered.connect(self.open_setting_panel)
        act_test_toast.triggered.connect(self.test_notification)
        act_reload.triggered.connect(self.reload_service)
        act_exit.triggered.connect(self.exit_service)

        self.tray.setContextMenu(self.menu)
        self.tray.activated.connect(self.on_tray_activated)
        self.tray.show()

    def open_at_cursor(self):
        pt = wintypes.POINT()
        if user32.GetCursorPos(ctypes.byref(pt)):
            self.popup.show_at(pt.x, pt.y)
        else:
            pos = QCursor.pos()
            self.popup.show_at(pos.x(), pos.y())

    def open_setting_panel(self):
        self.popup.open_with_setting_panel()

    def on_tray_activated(self, reason):
        if reason == TRAY_TRIGGER:
            self.open_at_cursor()

    def test_notification(self):
        send_toast_notification("Window List Service (Port 15058) is running.", 2000, "info", ensure_server=True)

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
# 7. Local HTTP Control Server (127.0.0.1:15058)
# ------------------------------------------------------------------------------
class RequestHandler(BaseHTTPRequestHandler):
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
        elif self.path == "/show":
            g_bridge.show_signal.emit(0, 0)
            self._send_ok("OK")
        elif self.path in ("/control", "/setting"):
            g_bridge.show_control_signal.emit()
            self._send_ok("OK")
        else:
            self._send_ok("READY")

    def do_POST(self):
        content_len = int(self.headers.get("Content-Length", 0))
        raw = self.rfile.read(content_len).decode("utf-8", errors="ignore") if content_len > 0 else "{}"
        if self.path == "/show":
            try:
                payload = json.loads(raw)
                mx = int(payload.get("x", 0))
                my = int(payload.get("y", 0))
            except Exception:
                mx, my = 0, 0
            g_bridge.show_signal.emit(mx, my)
            self._send_ok("OK")
        elif self.path in ("/control", "/setting"):
            g_bridge.show_control_signal.emit()
            self._send_ok("OK")
        else:
            self._send_ok("OK")


def run_http_server():
    server = HTTPServer(("127.0.0.1", PORT), RequestHandler)
    server.serve_forever()


def main():
    app = QApplication(sys.argv)
    app.setQuitOnLastWindowClosed(False)
    app.setWindowIcon(resolve_tray_icon())

    popup = MonitorWindowListPopup()
    g_bridge.show_signal.connect(popup.show_at)
    g_bridge.show_control_signal.connect(popup.open_with_setting_panel)

    tray_ctrl = WindowListTrayController(app, popup)

    t = threading.Thread(target=run_http_server, daemon=True)
    t.start()

    sys.exit(app.exec())


if __name__ == "__main__":
    main()
````

---

### 32. `Z-Modules\icon_layout\icon_layout.py`

* **文件名**：`icon_layout.py`
* **相对路径**：`Z-Modules\icon_layout\icon_layout.py`
* **绝对路径**：`C:\Users\raymond\Desktop\Hotkey-R\Z-Modules\icon_layout\icon_layout.py`
* **文件类型**：Python 脚本 (`.py`)
* **代码行数**：1386 行

````python
# -*- coding: utf-8 -*-
"""
Visual Radial Cluster Layout Designer for Hotkey-R Project
Target Path: C:/Users/raymond/Desktop/Hotkey-R/icon_layout.py
Companion Style: Z-Modules/window_list_server.py (Frameless Glass / Pure White Dual Theme, Rose & Orange Accents)
"""

import os
import re
import sys
import json
import math
import time
import subprocess
import threading
import urllib.request
from pathlib import Path

import ctypes
from ctypes import wintypes

# ------------------------------------------------------------------------------
# 1. Constants, Palette & Single Instance Guard
# ------------------------------------------------------------------------------
NOTIFICATION_PORT = 15057
DEFAULT_WINDOW_WIDTH = 1340
DEFAULT_WINDOW_HEIGHT = 860
DEFAULT_TRANSPARENCY = 0       # 0% = pure white opaque (#FFFFFF), 1%~95% = dark black-gray translucent
AHK_CANVAS_W = 640             # Matches RadialCluster.ahk canvasW
AHK_CANVAS_H = 460             # Matches RadialCluster.ahk canvasH
AHK_ORIGIN_X = 320             # Matches RadialCluster.ahk originX
AHK_ORIGIN_Y = 230             # Matches RadialCluster.ahk originY
AHK_DEADZONE_R = 90            # Center deadzone radius (px)

SCRIPT_DIR = Path(__file__).resolve().parent
CONFIG_FILE = SCRIPT_DIR / "icon_layout_config.json"
MUTEX_NAME = "Local\\Raymond_IconLayoutDesigner_Mutex"
WINDOW_TITLE = "Raymond Radial Cluster Layout Designer"

# Unified Accent Palette (Synced with window_list_server.py)
FONT_STYLE_BASE = 'font-family: "Consolas", "Microsoft YaHei UI", monospace;'
PALETTE_BLACK = "#18181B"
PALETTE_BLACK_SUB = "#52525B"
PALETTE_ROSE = "#E11D48"
PALETTE_ROSE_LIGHT = "#FB7185"
PALETTE_ROSE_DEEP = "#BE123C"
PALETTE_ORANGE = "#C2410C"
PALETTE_ORANGE_LIGHT = "#FB923C"
PALETTE_ORANGE_DEEP = "#9A3412"

IMAGE_MODE_IDS = {"prompt", "gemini", "google_lens", "snipaste_paste", "wechat"}

# Human-friendly display names for all 45 RadialCluster items
FRIENDLY_LABELS = {
    "prompt": "Gemini Prompt",
    "snipaste_paste": "Snipaste 贴图(直达)",
    "gemini": "Gemini 上传",
    "quick-all": "聚合全网搜索",
    "pixpin": "PixPin 截图",
    "snipaste": "Snipaste 截图/贴图",
    "ocr": "PowerToys OCR",
    "excerpt": "MarkText 摘抄",
    "ai": "AI 意图翻译顾问",
    "douyin": "抖音搜索",
    "tiktok": "TikTok 搜索",
    "x": "X (Twitter)",
    "reddit": "Reddit 搜索",
    "zhihu": "知乎搜索",
    "bilibili": "Bilibili 搜索",
    "youtube": "YouTube 搜索",
    "github": "GitHub 仓库搜索",
    "google": "Google 搜索",
    "google_image": "Google 图片搜索",
    "google_lens": "Google Lens",
    "edge": "Edge 搜索",
    "firefox": "Firefox 搜索",
    "shopping": "电商比价 (淘/闲/京)",
    "translate": "DeepSeek 翻译",
    "english_dict": "纯英英词典",
    "original": "生词本原句保存",
    "youglish": "YouGlish 发音",
    "kokoro_tts": "Kokoro TTS 朗读",
    "chat_tts": "ChatTTS 朗读",
    "everything": "Everything 搜索",
    "anytxt": "AnyTXT 全文搜索",
    "windows_list": "屏幕窗口列表",
    "copy": "快速复制",
    "paste": "快速粘贴",
    "backspace": "退格删除",
    "undo": "撤销 / 重做",
    "copyq": "CopyQ 剪贴板历史",
    "wetype": "微信输入法",
    "wechat": "微信 (Ctrl+Alt+W)",
    "pause": "脚本暂停控制",
    "pin_window": "窗口固定置顶",
    "maximize_win": "窗口最大化",
    "show_desktop": "显示桌面",
    "padlock": "固定圆盘",
    "openai": "ChatGPT 上传",
    "xiaohongshu": "小红书搜索",
    "prompt_manager": "提示词库",
    "tile_1": "分屏 1 (全屏)",
    "tile_2": "分屏 2 (二分屏)",
    "tile_3": "分屏 3 (三分屏)",
    "tile_4": "分屏 4 (四分屏)",
    "tile_5": "分屏 5 (1/3 宽五叠)",
    "vscode": "VS Code 打开目录",
}

if os.name == "nt":
    kernel32 = ctypes.WinDLL("kernel32", use_last_error=True)
    user32 = ctypes.WinDLL("user32", use_last_error=True)

    kernel32.CreateMutexW.argtypes = [wintypes.LPVOID, wintypes.BOOL, wintypes.LPCWSTR]
    kernel32.CreateMutexW.restype = wintypes.HANDLE
    user32.FindWindowW.argtypes = [wintypes.LPCWSTR, wintypes.LPCWSTR]
    user32.FindWindowW.restype = wintypes.HWND
    user32.ShowWindow.argtypes = [wintypes.HWND, ctypes.c_int]
    user32.ShowWindow.restype = wintypes.BOOL
    user32.SetForegroundWindow.argtypes = [wintypes.HWND]
    user32.SetForegroundWindow.restype = wintypes.BOOL
    user32.IsIconic.argtypes = [wintypes.HWND]
    user32.IsIconic.restype = wintypes.BOOL
else:
    kernel32 = None
    user32 = None

g_mutex = None


def enforce_single_instance():
    global g_mutex
    if os.name != "nt" or kernel32 is None:
        return
    g_mutex = kernel32.CreateMutexW(None, True, MUTEX_NAME)
    if ctypes.get_last_error() == 183:  # ERROR_ALREADY_EXISTS
        hwnd = user32.FindWindowW(None, WINDOW_TITLE)
        if hwnd:
            if user32.IsIconic(hwnd):
                user32.ShowWindow(hwnd, 9)
            user32.SetForegroundWindow(hwnd)
        sys.exit(0)


# ------------------------------------------------------------------------------
# 2. Qt Adaptive Import (PySide6 / PyQt6 / PyQt5)
# ------------------------------------------------------------------------------
try:
    from PySide6 import QtCore, QtGui, QtWidgets
    from PySide6.QtCore import Qt, QTimer, Signal, QSize, QRectF, QRect, QPointF
    from PySide6.QtWidgets import (
        QApplication, QWidget, QVBoxLayout, QHBoxLayout, QLabel,
        QPushButton, QListWidget, QListWidgetItem, QGraphicsDropShadowEffect,
        QLineEdit, QAbstractItemView, QSlider, QFrame, QSpinBox, QFileDialog
    )
    from PySide6.QtGui import (
        QIcon, QFont, QColor, QPixmap, QPainter, QBrush, QPen
    )
except ImportError:
    try:
        from PyQt6 import QtCore, QtGui, QtWidgets
        from PyQt6.QtCore import Qt, QTimer, pyqtSignal as Signal, QSize, QRectF, QRect, QPointF
        from PyQt6.QtWidgets import (
            QApplication, QWidget, QVBoxLayout, QHBoxLayout, QLabel,
            QPushButton, QListWidget, QListWidgetItem, QGraphicsDropShadowEffect,
            QLineEdit, QAbstractItemView, QSlider, QFrame, QSpinBox, QFileDialog
        )
        from PyQt6.QtGui import (
            QIcon, QFont, QColor, QPixmap, QPainter, QBrush, QPen
        )
    except ImportError:
        from PyQt5 import QtCore, QtGui, QtWidgets
        from PyQt5.QtCore import Qt, QTimer, pyqtSignal as Signal, QSize, QRectF, QRect, QPointF
        from PyQt5.QtWidgets import (
            QApplication, QWidget, QVBoxLayout, QHBoxLayout, QLabel,
            QPushButton, QListWidget, QListWidgetItem, QGraphicsDropShadowEffect,
            QLineEdit, QAbstractItemView, QSlider, QFrame, QSpinBox, QFileDialog
        )
        from PyQt5.QtGui import (
            QIcon, QFont, QColor, QPixmap, QPainter, QBrush, QPen
        )

if hasattr(Qt, "WindowType"):
    FLAG_FRAMELESS = Qt.WindowType.FramelessWindowHint
    WA_TRANSLUCENT = Qt.WidgetAttribute.WA_TranslucentBackground
    WA_STYLED_BG = Qt.WidgetAttribute.WA_StyledBackground
    KEY_ESC = Qt.Key.Key_Escape
    KEY_SPACE = Qt.Key.Key_Space
    KEY_UP = Qt.Key.Key_Up
    KEY_DOWN = Qt.Key.Key_Down
    KEY_LEFT = Qt.Key.Key_Left
    KEY_RIGHT = Qt.Key.Key_Right
    KEY_PLUS = Qt.Key.Key_Plus
    KEY_EQUAL = Qt.Key.Key_Equal
    KEY_MINUS = Qt.Key.Key_Minus
    KEY_Z = Qt.Key.Key_Z
    KEY_Y = Qt.Key.Key_Y
    KEY_S = Qt.Key.Key_S
    KEY_A = Qt.Key.Key_A
    MOD_CTRL = Qt.KeyboardModifier.ControlModifier
    MOD_SHIFT = Qt.KeyboardModifier.ShiftModifier
    MOUSE_LEFT = Qt.MouseButton.LeftButton
    MOUSE_MID = Qt.MouseButton.MiddleButton
    SCROLL_PER_PIXEL = QAbstractItemView.ScrollMode.ScrollPerPixel
    SCROLL_OFF = Qt.ScrollBarPolicy.ScrollBarAlwaysOff
    ALIGN_CENTER = Qt.AlignmentFlag.AlignCenter
    ALIGN_RIGHT = Qt.AlignmentFlag.AlignRight
    ALIGN_VCENTER = Qt.AlignmentFlag.AlignVCenter
    ORIENT_H = Qt.Orientation.Horizontal
    PEN_DASH = Qt.PenStyle.DashLine
    PEN_DOT = Qt.PenStyle.DotLine
    PEN_SOLID = Qt.PenStyle.SolidLine
    NO_BRUSH = Qt.BrushStyle.NoBrush
    ANTIALIAS = QPainter.RenderHint.Antialiasing
    SMOOTH_PIXMAP = QPainter.RenderHint.SmoothPixmapTransform
    TRANSFORM_SMOOTH = Qt.TransformationMode.SmoothTransformation
    ASPECT_KEEP = Qt.AspectRatioMode.KeepAspectRatio
    ASPECT_IGNORE = Qt.AspectRatioMode.IgnoreAspectRatio
    CURSOR_POINTER = Qt.CursorShape.PointingHandCursor
    CURSOR_SIZEALL = Qt.CursorShape.SizeAllCursor
    CURSOR_OPENHAND = Qt.CursorShape.OpenHandCursor
    CURSOR_CLOSEDHAND = Qt.CursorShape.ClosedHandCursor
    CURSOR_HOR = Qt.CursorShape.SizeHorCursor
    CURSOR_VER = Qt.CursorShape.SizeVerCursor
    CURSOR_FDIAG = Qt.CursorShape.SizeFDiagCursor
    CURSOR_BDIAG = Qt.CursorShape.SizeBDiagCursor
else:
    FLAG_FRAMELESS = Qt.FramelessWindowHint
    WA_TRANSLUCENT = Qt.WA_TranslucentBackground
    WA_STYLED_BG = Qt.WA_StyledBackground
    KEY_ESC = Qt.Key_Escape
    KEY_SPACE = Qt.Key_Space
    KEY_UP = Qt.Key_Up
    KEY_DOWN = Qt.Key_Down
    KEY_LEFT = Qt.Key_Left
    KEY_RIGHT = Qt.Key_Right
    KEY_PLUS = Qt.Key_Plus
    KEY_EQUAL = Qt.Key_Equal
    KEY_MINUS = Qt.Key_Minus
    KEY_Z = Qt.Key_Z
    KEY_Y = Qt.Key_Y
    KEY_S = Qt.Key_S
    KEY_A = Qt.Key_A
    MOD_CTRL = Qt.ControlModifier
    MOD_SHIFT = Qt.ShiftModifier
    MOUSE_LEFT = Qt.LeftButton
    MOUSE_MID = Qt.MiddleButton
    SCROLL_PER_PIXEL = QAbstractItemView.ScrollPerPixel
    SCROLL_OFF = Qt.ScrollBarAlwaysOff
    ALIGN_CENTER = Qt.AlignCenter
    ALIGN_RIGHT = Qt.AlignRight
    ALIGN_VCENTER = Qt.AlignVCenter
    ORIENT_H = Qt.Horizontal
    PEN_DASH = Qt.DashLine
    PEN_DOT = Qt.DotLine
    PEN_SOLID = Qt.SolidLine
    NO_BRUSH = Qt.NoBrush
    ANTIALIAS = QPainter.Antialiasing
    SMOOTH_PIXMAP = QPainter.SmoothPixmapTransform
    TRANSFORM_SMOOTH = Qt.SmoothTransformation
    ASPECT_KEEP = Qt.KeepAspectRatio
    ASPECT_IGNORE = Qt.IgnoreAspectRatio
    CURSOR_POINTER = Qt.CursorShape.PointingHandCursor
    CURSOR_SIZEALL = Qt.SizeAllCursor
    CURSOR_OPENHAND = Qt.OpenHandCursor
    CURSOR_CLOSEDHAND = Qt.ClosedHandCursor
    CURSOR_HOR = Qt.SizeHorCursor
    CURSOR_VER = Qt.SizeVerCursor
    CURSOR_FDIAG = Qt.SizeFDiagCursor
    CURSOR_BDIAG = Qt.SizeBDiagCursor


def make_ui_font(pt_size: float, bold: bool = False) -> QFont:
    f = QFont()
    f.setFamilies(["Consolas", "Microsoft YaHei UI"])
    f.setPointSizeF(pt_size)
    if bold:
        f.setBold(True)
    return f


def clamp_transparency(val: int) -> int:
    try:
        v = int(val)
    except Exception:
        v = DEFAULT_TRANSPARENCY
    return max(0, min(95, v))


def load_ui_config() -> dict:
    defaults = {
        "transparency": DEFAULT_TRANSPARENCY,
        "lock_aspect": True,
        "auto_save": True,
        "auto_reload_ahk": True,
        "show_polar_grid": True,
        "snap_guides": True,
    }
    if CONFIG_FILE.exists():
        try:
            data = json.loads(CONFIG_FILE.read_text(encoding="utf-8"))
            if isinstance(data, dict):
                defaults.update(data)
        except Exception:
            pass
    defaults["transparency"] = clamp_transparency(defaults.get("transparency", DEFAULT_TRANSPARENCY))
    return defaults


def save_ui_config(cfg: dict):
    try:
        CONFIG_FILE.write_text(json.dumps(cfg, indent=2, ensure_ascii=False), encoding="utf-8")
    except Exception:
        pass


# ------------------------------------------------------------------------------
# 3. Companion Notification Service (127.0.0.1:15057 - Non-Blocking Toasts)
# ------------------------------------------------------------------------------
def send_toast_notification(text: str, duration: int = 1600, tip_type: str = "info"):
    def _worker():
        payload = json.dumps({
            "text": text,
            "duration": duration,
            "type": tip_type
        }, ensure_ascii=False).encode("utf-8")
        url = f"http://127.0.0.1:{NOTIFICATION_PORT}/toast"
        req = urllib.request.Request(
            url, data=payload,
            headers={"Content-Type": "application/json; charset=utf-8"},
            method="POST"
        )
        try:
            with urllib.request.urlopen(req, timeout=0.35):
                pass
        except Exception:
            pass

    threading.Thread(target=_worker, daemon=True).start()


# ------------------------------------------------------------------------------
# 4. Modular AHK Codebase Sync Engine (SiteConfigs + Settings + RadialCluster)
# ------------------------------------------------------------------------------
class CodebaseSyncEngine:
    def __init__(self, project_root: Path = None):
        self.project_root = self.detect_project_root(project_root)
        self.update_paths(self.project_root)
        self._reload_lock = threading.Lock()
        self._is_reloading = False

    @staticmethod
    def detect_project_root(hint: Path = None) -> Path:
        candidates = []
        if hint:
            candidates.append(Path(hint))
        candidates.extend([
            SCRIPT_DIR,
            SCRIPT_DIR.parent,
            SCRIPT_DIR.parent.parent,
            Path(r"C:\Users\raymond\Desktop\Hotkey-R"),
            Path.cwd(),
        ])
        for c in candidates:
            try:
                c_res = c.resolve()
                if (c_res / "Hotkey-R.ahk").is_file() or (c_res / "Z-Config").is_dir():
                    return c_res
            except Exception:
                continue
        return Path(r"C:\Users\raymond\Desktop\Hotkey-R")

    def update_paths(self, root: Path):
        self.project_root = Path(root).resolve()
        self.path_main_ahk = self.project_root / "Hotkey-R.ahk"
        self.path_settings = self.project_root / "Z-Config" / "Settings.ahk"
        self.path_site_configs = self.project_root / "Z-Config" / "SiteConfigs.ahk"
        self.path_cluster = self.project_root / "Z-Lib" / "RadialCluster.ahk"
        self.photo_dir = self.project_root / "Z-Resources" / "photo"

    def resolve_icon_map(self) -> dict:
        """
        Parse Z-Config/SiteConfigs.ahk to map ICON_* variable names to actual PNG files.
        Eliminates missing icons and broken aspect ratios.
        """
        var_to_candidates = {}
        if self.path_site_configs.is_file():
            try:
                text = self.path_site_configs.read_text(encoding="utf-8")
                for m in re.finditer(r'(?:global\s+)?(ICON_\w+)\s*:=\s*(.+)', text):
                    var_name = m.group(1)
                    rhs = m.group(2)
                    pngs = re.findall(r'([^\\/"\']+\.png)', rhs, flags=re.IGNORECASE)
                    if pngs:
                        var_to_candidates.setdefault(var_name, []).extend(pngs)
            except Exception:
                pass

        search_dirs = [
            self.photo_dir,
            self.project_root / "photo",
            self.project_root / "translator-en" / "photo",
            self.project_root / "translator-en",
            self.project_root,
        ]

        resolved = {}
        for var_name, filenames in var_to_candidates.items():
            found_path = ""
            for fn in filenames:
                for d in search_dirs:
                    if not d.is_dir():
                        continue
                    cand = d / fn
                    if cand.is_file():
                        found_path = str(cand)
                        break
                    alt_fn = fn.replace("_", "-") if "_" in fn else fn.replace("-", "_")
                    alt_cand = d / alt_fn
                    if alt_cand.is_file():
                        found_path = str(alt_cand)
                        break
                if found_path:
                    break
            resolved[var_name] = found_path
        return resolved

    def find_fallback_icon(self, item_id: str) -> str:
        search_dirs = [self.photo_dir, self.project_root / "photo", self.project_root]
        names = [f"{item_id}.png", f"{item_id.replace('_', '-')}.png", f"{item_id.replace('-', '_')}.png"]
        for d in search_dirs:
            if not d.is_dir():
                continue
            for fn in names:
                p = d / fn
                if p.is_file():
                    return str(p)
        return ""

    @staticmethod
    def parse_args_respecting_quotes(s: str) -> list:
        args = []
        cur = []
        in_quote = False
        quote_char = ""
        for ch in s:
            if not in_quote:
                if ch in ('"', "'"):
                    in_quote = True
                    quote_char = ch
                    cur.append(ch)
                elif ch == ",":
                    args.append("".join(cur).strip())
                    cur = []
                else:
                    cur.append(ch)
            else:
                cur.append(ch)
                if ch == quote_char:
                    in_quote = False
        if cur:
            args.append("".join(cur).strip())
        return args

    def load_all_items(self) -> list:
        """
        Dynamically loads all items registered in RadialCluster.ahk, paired with
        exact coordinates from Settings.ahk and real PNG assets from SiteConfigs.ahk.
        """
        if not self.path_settings.is_file() or not self.path_cluster.is_file():
            return []

        settings_text = self.path_settings.read_text(encoding="utf-8")
        cluster_lines = self.path_cluster.read_text(encoding="utf-8").splitlines()
        icon_map = self.resolve_icon_map()

        offset_vars = {}
        for m in re.finditer(r'global\s+(CFG_\w+Offset[XY])\s*:=\s*(-?\d+)', settings_text):
            offset_vars[m.group(1)] = int(m.group(2))

        size_vars = {}
        for m in re.finditer(r'global\s+(CFG_\w+Size)\s*:=\s*"([^"]*)"', settings_text):
            size_vars[m.group(1)] = m.group(2)

        items = []
        for line in cluster_lines:
            stripped = line.strip()
            if stripped.startswith(";"):
                continue
            m = re.search(r'(?:this\.)?AddItem\s*\(\s*(?=["\'])', line)
            if not m or re.search(r'\bstatic\s+AddItem', line):
                continue
            start_idx = m.end()
            end_idx = line.rfind(")")
            if end_idx == -1:
                continue
            args = self.parse_args_respecting_quotes(line[start_idx:end_idx])
            if len(args) < 6:
                continue

            item_id = args[0].strip("'\"")
            raw_title = args[1].strip("'\"")
            icon_var = args[2].strip()
            offx_var = args[3].strip()
            offy_var = args[4].strip()
            action = args[5].strip("'\"")
            r_action = args[6].strip("'\"") if len(args) > 6 else ""
            size_opt = args[7].strip("'\"") if len(args) > 7 else "h44 w-1"
            fallback_text = args[8].strip("'\"") if len(args) > 8 else item_id
            is_special = (args[9].strip().lower() == "true") if len(args) > 9 else False

            if size_opt in size_vars:
                size_opt = size_vars[size_opt]

            x_val = offset_vars.get(offx_var, 0)
            y_val = offset_vars.get(offy_var, 0)

            img_path = icon_map.get(icon_var, "") or self.find_fallback_icon(item_id)
            pixmap = QPixmap()
            orig_w, orig_h = 44, 44
            if img_path and os.path.isfile(img_path):
                pm = QPixmap(img_path)
                if not pm.isNull():
                    pixmap = pm
                    orig_w, orig_h = pm.width(), pm.height()

            aspect_ratio = orig_w / max(1, orig_h)
            w, h = self.compute_dimensions_from_size_opt(size_opt, aspect_ratio)
            size_var = offx_var.replace("OffsetX", "Size") if offx_var.endswith("OffsetX") else ""

            items.append({
                "index": len(items) + 1,
                "id": item_id,
                "title": FRIENDLY_LABELS.get(item_id, raw_title or item_id),
                "raw_title": raw_title,
                "icon_var": icon_var,
                "img_path": img_path,
                "pixmap": pixmap,
                "offx_var": offx_var,
                "offy_var": offy_var,
                "size_var": size_var,
                "x": x_val,
                "y": y_val,
                "w": w,
                "h": h,
                "aspect_ratio": aspect_ratio,
                "size_opt": size_opt,
                "fallback_text": fallback_text,
                "is_special_align": is_special,
                "action": action,
                "r_action": r_action,
            })

        return items

    @staticmethod
    def compute_dimensions_from_size_opt(size_opt: str, aspect_ratio: float) -> tuple:
        mh_w1 = re.search(r'h(\d+)\s+w-1', size_opt)
        mw_h1 = re.search(r'w(\d+)\s+h-1', size_opt)
        mwh = re.search(r'w(\d+)\s+h(\d+)', size_opt)
        mhw = re.search(r'h(\d+)\s+w(\d+)', size_opt)

        if mh_w1:
            h_val = max(16, int(mh_w1.group(1)))
            w_val = max(16, int(round(h_val * aspect_ratio)))
            return w_val, h_val
        elif mw_h1:
            w_val = max(16, int(mw_h1.group(1)))
            h_val = max(16, int(round(w_val / max(0.1, aspect_ratio))))
            return w_val, h_val
        elif mwh:
            return max(16, int(mwh.group(1))), max(16, int(mwh.group(2)))
        elif mhw:
            return max(16, int(mhw.group(2))), max(16, int(mhw.group(1)))
        return 44, 44

    @staticmethod
    def update_item_size_in_line(line: str, new_size_opt: str) -> str:
        m = re.search(r'(?:this\.)?AddItem\s*\(', line)
        if not m:
            return line
        start_idx = m.end()
        end_idx = line.rfind(")")
        if end_idx == -1:
            return line
        inside = line[start_idx:end_idx]

        args_spans = []
        cur_start = 0
        in_quote = False
        quote_char = ""
        for i, ch in enumerate(inside):
            if not in_quote:
                if ch in ('"', "'"):
                    in_quote = True
                    quote_char = ch
                elif ch == ",":
                    args_spans.append((cur_start, i))
                    cur_start = i + 1
            else:
                if ch == quote_char:
                    in_quote = False
        args_spans.append((cur_start, len(inside)))

        if len(args_spans) > 7:
            s_pos, e_pos = args_spans[7]
            arg_str = inside[s_pos:e_pos]
            lead_ws = re.match(r'^\s*', arg_str).group(0)
            trail_ws = re.search(r'\s*$', arg_str).group(0)
            new_arg_str = f'{lead_ws}"{new_size_opt}"{trail_ws}'
            new_inside = inside[:s_pos] + new_arg_str + inside[e_pos:]
            return line[:start_idx] + new_inside + line[end_idx:]
        return line

    def save_items(self, items: list, lock_aspect: bool = True) -> tuple:
        """
        Safely writes updated coordinates to Settings.ahk and sizes to RadialCluster.ahk.
        Returns (success: bool, error_msg: str).
        """
        if not self.path_settings.is_file() or not self.path_cluster.is_file():
            return False, "Missing Settings.ahk or RadialCluster.ahk"

        try:
            settings_text = self.path_settings.read_text(encoding="utf-8")
            items_by_id = {}

            for it in items:
                items_by_id[it["id"]] = it
                offx_var = it["offx_var"]
                offy_var = it["offy_var"]
                size_var = it.get("size_var", "")

                if lock_aspect:
                    orig_opt = it.get("size_opt", "h44 w-1")
                    if "h-1" in orig_opt:
                        new_opt = f"w{it['w']} h-1"
                    else:
                        new_opt = f"h{it['h']} w-1"
                else:
                    new_opt = f"w{it['w']} h{it['h']}"
                it["size_opt"] = new_opt

                pat_x = rf'(global\s+{re.escape(offx_var)}\s*:=\s*)-?\d+'
                pat_y = rf'(global\s+{re.escape(offy_var)}\s*:=\s*)-?\d+'

                has_x = bool(re.search(pat_x, settings_text))
                has_y = bool(re.search(pat_y, settings_text))

                if has_x:
                    settings_text = re.sub(pat_x, rf'\g<1>{int(it["x"])}', settings_text)
                if has_y:
                    settings_text = re.sub(pat_y, rf'\g<1>{int(it["y"])}', settings_text)

                if size_var:
                    pat_sz = rf'(global\s+{re.escape(size_var)}\s*:=\s*)"[^"]*"'
                    if re.search(pat_sz, settings_text):
                        settings_text = re.sub(pat_sz, rf'\g<1>"{new_opt}"', settings_text)

                # Only append missing globals for genuine CFG_*Offset variables (never for parsed junk)
                valid_vars = all(re.fullmatch(r'CFG_\w+Offset[XY]', v or "") for v in (offx_var, offy_var))
                if (not has_x or not has_y) and valid_vars:
                    safe_x_var = re.sub(r'[^a-zA-Z0-9_]', '_', offx_var)
                    safe_y_var = re.sub(r'[^a-zA-Z0-9_]', '_', offy_var)
                    safe_sz_var = re.sub(r'[^a-zA-Z0-9_]', '_', size_var or f"CFG_{it['id']}Size")
                    snippet = (
                        f"\nglobal {safe_x_var} := {int(it['x'])}\n"
                        f"global {safe_y_var} := {int(it['y'])}\n"
                        f"global {safe_sz_var} := \"{new_opt}\"\n"
                    )
                    settings_text += snippet

            self.path_settings.write_text(settings_text, encoding="utf-8")

            cluster_lines = self.path_cluster.read_text(encoding="utf-8").splitlines(keepends=True)
            new_cluster_lines = []
            for line in cluster_lines:
                m_id = re.search(r'(?:this\.)?AddItem\s*\(\s*"([^"]+)"', line)
                if m_id and m_id.group(1) in items_by_id:
                    it = items_by_id[m_id.group(1)]
                    line = self.update_item_size_in_line(line, it["size_opt"])
                new_cluster_lines.append(line)

            self.path_cluster.write_text("".join(new_cluster_lines), encoding="utf-8")
            return True, ""
        except Exception as e:
            return False, str(e)

    @staticmethod
    def resolve_ahk_exe() -> str:
        candidates = [
            r"C:\Program Files\AutoHotkey\v2\AutoHotkey64.exe",
            r"C:\Program Files\AutoHotkey\v2\AutoHotkey32.exe",
            os.path.join(os.environ.get("ProgramFiles", r"C:\Program Files"), "AutoHotkey", "v2", "AutoHotkey64.exe"),
            os.path.join(os.environ.get("LOCALAPPDATA", ""), "Programs", "AutoHotkey", "v2", "AutoHotkey64.exe"),
        ]
        for c in candidates:
            if c and os.path.isfile(c):
                return c
        return "AutoHotkey64.exe"

    def trigger_safe_ahk_reload(self, on_done=None):
        """
        Validates syntax first (/validate /ErrorStdOut) with CREATE_NO_WINDOW,
        then performs a single coalesced /restart without shell=True to prevent AHK popup storms.
        """
        if not self.path_main_ahk.is_file():
            return

        def _worker():
            with self._reload_lock:
                if self._is_reloading:
                    return
                self._is_reloading = True
            try:
                ahk_exe = self.resolve_ahk_exe()
                creation_flags = getattr(subprocess, "CREATE_NO_WINDOW", 0x08000000)

                val_proc = subprocess.run(
                    [ahk_exe, "/validate", "/ErrorStdOut", str(self.path_main_ahk)],
                    cwd=str(self.project_root),
                    capture_output=True,
                    text=True,
                    encoding="utf-8",
                    errors="ignore",
                    creationflags=creation_flags,
                    timeout=5
                )
                if val_proc.returncode != 0:
                    err_msg = (val_proc.stderr or "Syntax validation failed").strip()[:120]
                    send_toast_notification(f"AHK Reload Aborted: {err_msg}", 3000, "error")
                    if on_done:
                        on_done(False, err_msg)
                    return

                flag_path = Path(os.environ.get("TEMP", "")) / "ahk_reload_success.flag"
                try:
                    flag_path.write_text("1", encoding="utf-8")
                except Exception:
                    pass

                subprocess.Popen(
                    [ahk_exe, "/restart", str(self.path_main_ahk)],
                    cwd=str(self.project_root),
                    creationflags=creation_flags
                )
                if on_done:
                    on_done(True, "AHK Reloaded")
            except Exception as e:
                if on_done:
                    on_done(False, str(e))
            finally:
                time.sleep(0.35)
                with self._reload_lock:
                    self._is_reloading = False

        threading.Thread(target=_worker, daemon=True).start()



# ------------------------------------------------------------------------------
# 5. Qt helpers
# ------------------------------------------------------------------------------
HIDE_Y_THRESHOLD = 230   # RadialCluster.ahk: items with offY >= 230 are hidden


def evt_pos(e) -> QPointF:
    if hasattr(e, "position"):
        return QPointF(e.position())
    return QPointF(e.pos())


def evt_mods(e):
    return e.modifiers()


def has_mod(mods, flag) -> bool:
    try:
        return bool(mods & flag)
    except TypeError:
        return bool(int(mods) & int(flag))


def item_top_left(it: dict) -> tuple:
    """Mirror RadialCluster.ahk anchor logic (offset = icon top-left relative to cursor)."""
    x, y = it["x"], it["y"]
    if it.get("is_special_align"):
        x -= it["w"]
        y -= it["h"] // 2
    return x, y


def set_item_top_left(it: dict, tlx: int, tly: int):
    if it.get("is_special_align"):
        tlx += it["w"]
        tly += it["h"] // 2
    it["x"], it["y"] = int(round(tlx)), int(round(tly))


# ------------------------------------------------------------------------------
# 6. Layout canvas
# ------------------------------------------------------------------------------
class LayoutCanvas(QWidget):
    selectionChanged = Signal(object)      # emits item id (str) or None
    itemsEdited = Signal()                 # emitted after a finished drag / resize
    itemsEditing = Signal()                # emitted continuously while dragging

    HANDLE = 8

    def __init__(self, parent=None):
        super().__init__(parent)
        self.items = []
        self.selected_id = None
        self.zoom = 1.6
        self.pan = QPointF(0, 0)
        self.dark = False
        self.show_grid = True
        self.snap = True
        self.lock_aspect = True
        self._drag_mode = None             # "move" / "resize" / "pan"
        self._drag_start = QPointF()
        self._drag_orig = None
        self._moved = False
        self.setMouseTracking(True)
        self.setFocusPolicy(Qt.FocusPolicy.StrongFocus if hasattr(Qt, "FocusPolicy") else Qt.StrongFocus)
        self.setMinimumSize(600, 500)

    # --- coordinate transforms ------------------------------------------------
    def origin_px(self) -> QPointF:
        return QPointF(self.width() / 2 + self.pan.x(), self.height() / 2 + self.pan.y())

    def to_screen(self, x, y) -> QPointF:
        o = self.origin_px()
        return QPointF(o.x() + x * self.zoom, o.y() + y * self.zoom)

    def to_layout(self, p: QPointF) -> QPointF:
        o = self.origin_px()
        return QPointF((p.x() - o.x()) / self.zoom, (p.y() - o.y()) / self.zoom)

    def item_rect(self, it) -> QRectF:
        tlx, tly = item_top_left(it)
        tl = self.to_screen(tlx, tly)
        return QRectF(tl.x(), tl.y(), it["w"] * self.zoom, it["h"] * self.zoom)

    def selected(self):
        for it in self.items:
            if it["id"] == self.selected_id:
                return it
        return None

    def set_items(self, items):
        self.items = items
        if not self.selected():
            self.selected_id = None
        self.update()

    def select(self, item_id):
        self.selected_id = item_id
        self.update()

    def hit_test(self, p: QPointF):
        sel = self.selected()
        if sel:
            r = self.item_rect(sel)
            h = QRectF(r.right() - self.HANDLE, r.bottom() - self.HANDLE, self.HANDLE * 2, self.HANDLE * 2)
            if h.contains(p):
                return sel, "resize"
        for it in reversed(self.items):
            if self.item_rect(it).contains(p):
                return it, "move"
        return None, None

    # --- painting -------------------------------------------------------------
    def paintEvent(self, _):
        p = QPainter(self)
        p.setRenderHint(ANTIALIAS)
        p.setRenderHint(SMOOTH_PIXMAP)
        bg = QColor("#1F1F23") if self.dark else QColor("#FFFFFF")
        fg = QColor("#E4E4E7") if self.dark else QColor(PALETTE_BLACK)
        grid = QColor(255, 255, 255, 28) if self.dark else QColor(0, 0, 0, 22)
        p.fillRect(self.rect(), bg)
        o = self.origin_px()

        # Grid (10px layout units) + polar rings
        if self.show_grid:
            p.setPen(QPen(grid, 1))
            step = 10 * self.zoom
            if step >= 6:
                x = o.x() % step
                while x < self.width():
                    p.drawLine(QPointF(x, 0), QPointF(x, self.height()))
                    x += step
                y = o.y() % step
                while y < self.height():
                    p.drawLine(QPointF(0, y), QPointF(self.width(), y))
                    y += step
            p.setPen(QPen(QColor(PALETTE_ORANGE_LIGHT), 1, PEN_DOT))
            p.setBrush(QBrush(NO_BRUSH))
            for r in (50, 100, 150, 200):
                p.drawEllipse(o, r * self.zoom, r * self.zoom)

        # Deadzone, axes, hidden line
        p.setPen(QPen(QColor(PALETTE_ROSE_LIGHT), 1, PEN_DASH))
        p.drawEllipse(o, AHK_DEADZONE_R * self.zoom, AHK_DEADZONE_R * self.zoom)
        p.setPen(QPen(QColor(PALETTE_ROSE), 1))
        p.drawLine(QPointF(o.x() - 12, o.y()), QPointF(o.x() + 12, o.y()))
        p.drawLine(QPointF(o.x(), o.y() - 12), QPointF(o.x(), o.y() + 12))
        hy = self.to_screen(0, HIDE_Y_THRESHOLD).y()
        p.setPen(QPen(QColor(PALETTE_BLACK_SUB), 1, PEN_DASH))
        p.drawLine(QPointF(0, hy), QPointF(self.width(), hy))
        p.setFont(make_ui_font(8))
        p.drawText(QPointF(6, hy - 4), f"y >= {HIDE_Y_THRESHOLD}: 隐藏区 (不显示在圆盘中)")

        # Items
        p.setFont(make_ui_font(8, True))
        for it in self.items:
            r = self.item_rect(it)
            hidden = it["y"] >= HIDE_Y_THRESHOLD
            p.setOpacity(0.35 if hidden else 1.0)
            pm = it.get("pixmap")
            if pm is not None and not pm.isNull():
                p.drawPixmap(r.toRect(), pm)
            else:
                p.setPen(QPen(fg, 1))
                p.setBrush(QBrush(QColor(PALETTE_ORANGE_LIGHT)))
                p.drawRoundedRect(r, 6, 6)
                p.drawText(r, int(ALIGN_CENTER), it.get("fallback_text") or it["id"])
            p.setOpacity(1.0)
            if it["id"] == self.selected_id:
                p.setPen(QPen(QColor(PALETTE_ROSE), 2))
                p.setBrush(QBrush(NO_BRUSH))
                p.drawRect(r.adjusted(-2, -2, 2, 2))
                p.setBrush(QBrush(QColor(PALETTE_ROSE)))
                p.drawRect(QRectF(r.right() - 4, r.bottom() - 4, 8, 8))
                p.setPen(QPen(fg, 1))
                p.drawText(QPointF(r.left(), r.top() - 6),
                           f"{it['title']}  ({it['x']}, {it['y']})  {it['w']}x{it['h']}")
        p.end()

    # --- mouse ----------------------------------------------------------------
    def mousePressEvent(self, e):
        self.setFocus()
        pos = evt_pos(e)
        if e.button() == MOUSE_MID:
            self._drag_mode = "pan"
            self._drag_start = pos
            self._drag_orig = QPointF(self.pan)
            self.setCursor(CURSOR_CLOSEDHAND)
            return
        if e.button() != MOUSE_LEFT:
            return
        it, mode = self.hit_test(pos)
        self.selected_id = it["id"] if it else None
        self.selectionChanged.emit(self.selected_id)
        if it:
            self._drag_mode = mode
            self._drag_start = pos
            self._drag_orig = dict(x=it["x"], y=it["y"], w=it["w"], h=it["h"], tl=item_top_left(it))
            self._moved = False
        self.update()

    def mouseMoveEvent(self, e):
        pos = evt_pos(e)
        if self._drag_mode == "pan":
            d = pos - self._drag_start
            self.pan = QPointF(self._drag_orig.x() + d.x(), self._drag_orig.y() + d.y())
            self.update()
            return
        it = self.selected()
        if self._drag_mode and it:
            dx = (pos.x() - self._drag_start.x()) / self.zoom
            dy = (pos.y() - self._drag_start.y()) / self.zoom
            grid = 5 if (self.snap and not has_mod(evt_mods(e), MOD_SHIFT)) else 1
            if self._drag_mode == "move":
                tlx = round((self._drag_orig["tl"][0] + dx) / grid) * grid
                tly = round((self._drag_orig["tl"][1] + dy) / grid) * grid
                set_item_top_left(it, tlx, tly)
            else:
                tl = self._drag_orig["tl"]
                if self.lock_aspect:
                    nh = max(16, int(round(self._drag_orig["h"] + dy)))
                    nw = max(16, int(round(nh * it["aspect_ratio"])))
                else:
                    nw = max(16, int(round(self._drag_orig["w"] + dx)))
                    nh = max(16, int(round(self._drag_orig["h"] + dy)))
                it["w"], it["h"] = nw, nh
                set_item_top_left(it, tl[0], tl[1])
            self._moved = True
            self.itemsEditing.emit()
            self.update()
            return
        _, mode = self.hit_test(pos)
        self.setCursor(CURSOR_FDIAG if mode == "resize" else CURSOR_SIZEALL if mode == "move" else Qt.CursorShape.ArrowCursor if hasattr(Qt, "CursorShape") else Qt.ArrowCursor)

    def mouseReleaseEvent(self, e):
        was = self._drag_mode
        self._drag_mode = None
        self.unsetCursor()
        if was in ("move", "resize") and self._moved:
            self.itemsEdited.emit()

    def wheelEvent(self, e):
        delta = e.angleDelta().y()
        if delta == 0:
            return
        factor = 1.12 if delta > 0 else 1 / 1.12
        new_zoom = max(0.5, min(5.0, self.zoom * factor))
        # keep the layout point under the cursor fixed
        pos = evt_pos(e)
        before = self.to_layout(pos)
        self.zoom = new_zoom
        after = self.to_screen(before.x(), before.y())
        self.pan = QPointF(self.pan.x() + pos.x() - after.x(), self.pan.y() + pos.y() - after.y())
        self.update()


# ------------------------------------------------------------------------------
# 7. Main window
# ------------------------------------------------------------------------------
class LayoutDesigner(QWidget):
    def __init__(self):
        super().__init__()
        self.cfg = load_ui_config()
        self.engine = CodebaseSyncEngine()
        self.items = []
        self.undo_stack = []
        self.redo_stack = []
        self.dirty = False
        self._syncing_ui = False

        self.setWindowTitle(WINDOW_TITLE)
        self.resize(DEFAULT_WINDOW_WIDTH, DEFAULT_WINDOW_HEIGHT)
        icon_path = self.engine.photo_dir / "quick-all.png"
        if icon_path.is_file():
            self.setWindowIcon(QIcon(str(icon_path)))

        self.save_timer = QTimer(self)
        self.save_timer.setSingleShot(True)
        self.save_timer.timeout.connect(self.save)

        self._build_ui()
        self.reload_items()

    # --- UI -------------------------------------------------------------------
    def _build_ui(self):
        root = QHBoxLayout(self)
        root.setContentsMargins(10, 10, 10, 10)
        root.setSpacing(10)

        # Left: search + list
        left = QVBoxLayout()
        self.search = QLineEdit()
        self.search.setPlaceholderText("搜索图标 (id / 名称)...")
        self.search.textChanged.connect(self.refresh_list)
        self.list = QListWidget()
        self.list.setIconSize(QSize(24, 24))
        self.list.setVerticalScrollMode(SCROLL_PER_PIXEL)
        self.list.currentItemChanged.connect(self.on_list_selected)
        self.list.setFixedWidth(260)
        left.addWidget(self.search)
        left.addWidget(self.list)
        root.addLayout(left)

        # Center: canvas
        self.canvas = LayoutCanvas()
        self.canvas.lock_aspect = bool(self.cfg.get("lock_aspect", True))
        self.canvas.show_grid = bool(self.cfg.get("show_polar_grid", True))
        self.canvas.snap = bool(self.cfg.get("snap_guides", True))
        self.canvas.dark = self.cfg.get("transparency", 0) > 0
        self.canvas.selectionChanged.connect(self.on_canvas_selected)
        self.canvas.itemsEditing.connect(self.sync_editor)
        self.canvas.itemsEdited.connect(self.on_edit_committed)
        self._press_snapshot = None
        orig_press = self.canvas.mousePressEvent

        def press_with_snapshot(e):
            self._press_snapshot = self.snapshot()
            orig_press(e)
        self.canvas.mousePressEvent = press_with_snapshot
        root.addWidget(self.canvas, 1)

        # Right: editor panel
        right = QVBoxLayout()
        right.setSpacing(6)
        self.lbl_title = QLabel("未选择图标")
        self.lbl_title.setFont(make_ui_font(11, True))
        self.lbl_title.setWordWrap(True)
        self.lbl_info = QLabel("")
        self.lbl_info.setWordWrap(True)
        self.lbl_info.setStyleSheet(f"color:{PALETTE_BLACK_SUB};")
        right.addWidget(self.lbl_title)
        right.addWidget(self.lbl_info)

        def spin(lo, hi):
            s = QSpinBox()
            s.setRange(lo, hi)
            s.valueChanged.connect(self.on_spin_changed)
            return s
        self.sp_x, self.sp_y = spin(-2000, 2000), spin(-2000, 2000)
        self.sp_w, self.sp_h = spin(16, 400), spin(16, 400)
        for label, w in (("X 偏移", self.sp_x), ("Y 偏移", self.sp_y), ("宽 W", self.sp_w), ("高 H", self.sp_h)):
            row = QHBoxLayout()
            lb = QLabel(label)
            lb.setFixedWidth(60)
            row.addWidget(lb)
            row.addWidget(w)
            right.addLayout(row)

        self.btn_hide = QPushButton("隐藏 / 显示该图标")
        self.btn_hide.clicked.connect(self.toggle_hidden)
        right.addWidget(self.btn_hide)

        line = QFrame()
        line.setFrameShape(QFrame.Shape.HLine if hasattr(QFrame, "Shape") else QFrame.HLine)
        right.addWidget(line)

        def toggle(text, key, attr=None):
            b = QPushButton()
            b.setCheckable(True)
            b.setChecked(bool(self.cfg.get(key, True)))

            def upd():
                b.setText(f"{text}: {'开' if b.isChecked() else '关'}")
                self.cfg[key] = b.isChecked()
                if attr:
                    setattr(self.canvas, attr, b.isChecked())
                    self.canvas.update()
                save_ui_config(self.cfg)
            b.toggled.connect(lambda _: upd())
            upd()
            right.addWidget(b)
            return b
        toggle("锁定宽高比", "lock_aspect", "lock_aspect")
        toggle("网格/极坐标", "show_polar_grid", "show_grid")
        toggle("5px 吸附 (Shift 临时关闭)", "snap_guides", "snap")
        toggle("自动保存", "auto_save")
        toggle("保存后重载 AHK", "auto_reload_ahk")

        self.btn_theme = QPushButton("切换深色 / 浅色画布")
        self.btn_theme.clicked.connect(self.toggle_theme)
        right.addWidget(self.btn_theme)

        right.addStretch(1)
        for text, fn in (("撤销 (Ctrl+Z)", self.undo), ("重做 (Ctrl+Y)", self.redo),
                         ("重新读取 AHK 配置", self.reload_items), ("居中视图", self.reset_view),
                         ("保存 (Ctrl+S)", self.save)):
            b = QPushButton(text)
            b.clicked.connect(fn)
            right.addWidget(b)
        self.lbl_status = QLabel("")
        self.lbl_status.setWordWrap(True)
        right.addWidget(self.lbl_status)
        hint = QLabel("拖动=移动 · 拖右下角=缩放 · 方向键=微调 (Shift×10)\n滚轮=缩放画布 · 中键拖动=平移 · Esc=退出")
        hint.setWordWrap(True)
        hint.setStyleSheet(f"color:{PALETTE_BLACK_SUB};")
        right.addWidget(hint)

        panel = QWidget()
        panel.setLayout(right)
        panel.setFixedWidth(250)
        root.addWidget(panel)

    # --- data -----------------------------------------------------------------
    def reload_items(self):
        sel = self.canvas.selected_id
        self.items = self.engine.load_all_items()
        self.canvas.set_items(self.items)
        if sel:
            self.canvas.select(sel)
        self.undo_stack.clear()
        self.redo_stack.clear()
        self.dirty = False
        self.refresh_list()
        self.sync_editor()
        if not self.items:
            self.status(f"未读取到图标: 请检查 {self.engine.path_cluster}", error=True)
        else:
            self.status(f"已加载 {len(self.items)} 个图标")

    def snapshot(self):
        return [(it["x"], it["y"], it["w"], it["h"]) for it in self.items]

    def restore(self, snap):
        for it, (x, y, w, h) in zip(self.items, snap):
            it["x"], it["y"], it["w"], it["h"] = x, y, w, h
        self.canvas.update()
        self.sync_editor()
        self.mark_dirty()

    def push_undo(self, snap):
        if snap is None or snap == self.snapshot():
            return
        self.undo_stack.append(snap)
        self.undo_stack = self.undo_stack[-200:]
        self.redo_stack.clear()

    def undo(self):
        if self.undo_stack:
            self.redo_stack.append(self.snapshot())
            self.restore(self.undo_stack.pop())

    def redo(self):
        if self.redo_stack:
            self.undo_stack.append(self.snapshot())
            self.restore(self.redo_stack.pop())

    def mark_dirty(self):
        self.dirty = True
        self.status("有未保存的修改" + (" (将自动保存)" if self.cfg.get("auto_save") else ""))
        if self.cfg.get("auto_save"):
            self.save_timer.start(1200)

    def save(self):
        self.save_timer.stop()
        if not self.items:
            return
        ok, err = self.engine.save_items(self.items, self.cfg.get("lock_aspect", True))
        if not ok:
            self.status(f"保存失败: {err}", error=True)
            send_toast_notification(f"图标布局保存失败: {err}", 2500, "error")
            return
        self.dirty = False
        self.status("已保存到 Settings.ahk / RadialCluster.ahk")
        if self.cfg.get("auto_reload_ahk"):
            self.engine.trigger_safe_ahk_reload(
                lambda ok2, msg: send_toast_notification(
                    "图标布局已保存并重载" if ok2 else f"重载失败: {msg}", 1600, "info" if ok2 else "error"))
        else:
            send_toast_notification("图标布局已保存", 1400, "info")

    # --- UI sync --------------------------------------------------------------
    def status(self, text, error=False):
        self.lbl_status.setText(text)
        self.lbl_status.setStyleSheet(f"color:{PALETTE_ROSE if error else PALETTE_ORANGE};")

    def refresh_list(self):
        kw = self.search.text().strip().lower()
        self._syncing_ui = True
        self.list.clear()
        for it in self.items:
            if kw and kw not in it["id"].lower() and kw not in it["title"].lower():
                continue
            hidden = "  [隐藏]" if it["y"] >= HIDE_Y_THRESHOLD else ""
            li = QListWidgetItem(f"{it['title']}{hidden}")
            li.setData(Qt.ItemDataRole.UserRole if hasattr(Qt, "ItemDataRole") else Qt.UserRole, it["id"])
            pm = it.get("pixmap")
            if pm is not None and not pm.isNull():
                li.setIcon(QIcon(pm))
            self.list.addItem(li)
            if it["id"] == self.canvas.selected_id:
                self.list.setCurrentItem(li)
        self._syncing_ui = False

    def sync_editor(self):
        it = self.canvas.selected()
        self._syncing_ui = True
        for s in (self.sp_x, self.sp_y, self.sp_w, self.sp_h, self.btn_hide):
            s.setEnabled(it is not None)
        if it:
            self.lbl_title.setText(it["title"])
            self.lbl_info.setText(f"id: {it['id']}\n变量: {it['offx_var']} / {it['offy_var']}\n尺寸: {it['size_opt']}")
            self.sp_x.setValue(it["x"])
            self.sp_y.setValue(it["y"])
            self.sp_w.setValue(it["w"])
            self.sp_h.setValue(it["h"])
        else:
            self.lbl_title.setText("未选择图标")
            self.lbl_info.setText("")
        self._syncing_ui = False

    def on_list_selected(self, cur, _prev):
        if self._syncing_ui or cur is None:
            return
        role = Qt.ItemDataRole.UserRole if hasattr(Qt, "ItemDataRole") else Qt.UserRole
        self.canvas.select(cur.data(role))
        self.sync_editor()

    def on_canvas_selected(self, _id):
        self.refresh_list()
        self.sync_editor()

    def on_edit_committed(self):
        self.push_undo(self._press_snapshot)
        self.sync_editor()
        self.refresh_list()
        self.mark_dirty()

    def on_spin_changed(self, _v):
        if self._syncing_ui:
            return
        it = self.canvas.selected()
        if not it:
            return
        snap = self.snapshot()
        sender = self.sender()
        if sender is self.sp_w and self.canvas.lock_aspect:
            it["w"] = self.sp_w.value()
            it["h"] = max(16, int(round(it["w"] / max(0.1, it["aspect_ratio"]))))
        elif sender is self.sp_h and self.canvas.lock_aspect:
            it["h"] = self.sp_h.value()
            it["w"] = max(16, int(round(it["h"] * it["aspect_ratio"])))
        else:
            it["x"], it["y"] = self.sp_x.value(), self.sp_y.value()
            it["w"], it["h"] = self.sp_w.value(), self.sp_h.value()
        self.push_undo(snap)
        self.canvas.update()
        self.sync_editor()
        self.mark_dirty()

    def toggle_hidden(self):
        it = self.canvas.selected()
        if not it:
            return
        snap = self.snapshot()
        if it["y"] >= HIDE_Y_THRESHOLD:
            it["y"] = HIDE_Y_THRESHOLD - 100
        else:
            it["y"] = HIDE_Y_THRESHOLD + 20
        self.push_undo(snap)
        self.canvas.update()
        self.sync_editor()
        self.refresh_list()
        self.mark_dirty()

    def toggle_theme(self):
        self.canvas.dark = not self.canvas.dark
        self.cfg["transparency"] = 15 if self.canvas.dark else 0
        save_ui_config(self.cfg)
        self.canvas.update()

    def reset_view(self):
        self.canvas.zoom = 1.6
        self.canvas.pan = QPointF(0, 0)
        self.canvas.update()

    # --- keyboard -------------------------------------------------------------
    def keyPressEvent(self, e):
        k, mods = e.key(), e.modifiers()
        ctrl = has_mod(mods, MOD_CTRL)
        if ctrl and k == KEY_S:
            self.save()
        elif ctrl and k == KEY_Z:
            self.undo()
        elif ctrl and k == KEY_Y:
            self.redo()
        elif k == KEY_ESC:
            self.close()
        elif k in (KEY_LEFT, KEY_RIGHT, KEY_UP, KEY_DOWN) and self.canvas.selected() and not self.search.hasFocus():
            it = self.canvas.selected()
            step = 10 if has_mod(mods, MOD_SHIFT) else 1
            snap = self.snapshot()
            if k == KEY_LEFT:
                it["x"] -= step
            elif k == KEY_RIGHT:
                it["x"] += step
            elif k == KEY_UP:
                it["y"] -= step
            else:
                it["y"] += step
            self.push_undo(snap)
            self.canvas.update()
            self.sync_editor()
            self.mark_dirty()
        else:
            super().keyPressEvent(e)

    def closeEvent(self, e):
        if self.dirty:
            self.save()
        save_ui_config(self.cfg)
        super().closeEvent(e)


# ------------------------------------------------------------------------------
# 8. Entry point
# ------------------------------------------------------------------------------
def main():
    enforce_single_instance()
    app = QApplication.instance() or QApplication(sys.argv)
    app.setFont(make_ui_font(9))
    win = LayoutDesigner()
    win.show()
    sys.exit(app.exec() if hasattr(app, "exec") else app.exec_())


if __name__ == "__main__":
    main()

````

---

### 33. `Z-Modules\icon_layout\icon_layout_config.json`

* **文件名**：`icon_layout_config.json`
* **相对路径**：`Z-Modules\icon_layout\icon_layout_config.json`
* **绝对路径**：`C:\Users\raymond\Desktop\Hotkey-R\Z-Modules\icon_layout\icon_layout_config.json`
* **文件类型**：JSON 配置文件 (`.json`)
* **代码行数**：8 行

````json
{
  "transparency": 15,
  "lock_aspect": true,
  "auto_save": true,
  "auto_reload_ahk": true,
  "show_polar_grid": true,
  "snap_guides": true
}
````

---

### 34. `Z-Modules\icon_layout\run_test_Python.bat`

* **文件名**：`run_test_Python.bat`
* **相对路径**：`Z-Modules\icon_layout\run_test_Python.bat`
* **绝对路径**：`C:\Users\raymond\Desktop\Hotkey-R\Z-Modules\icon_layout\run_test_Python.bat`
* **文件类型**：Windows 批处理 (`.bat`)
* **代码行数**：75 行

````batch
@echo off
chcp 65001 >nul
cd /d "%~dp0"
setlocal enabledelayedexpansion

set "py_count=0"

:: 遍历当前目录下的所有 .py 文件并记录编号
for %%f in (*.py) do (
    set /a py_count+=1
    set "py_!py_count!=%%f"
)

:: 判断文件数量
if !py_count! equ 0 goto :no_py
if !py_count! equ 1 (
    set "target_py=!py_1!"
    goto :run_py
)

:: 存在多个 Python 文件时，进入交互选择菜单
:select_py
cls
echo ========================================================
echo 检测到当前目录下存在 !py_count! 个 Python 脚本，请选择：
echo ========================================================
for /l %%i in (1, 1, !py_count!) do (
    echo   [%%i] !py_%%i!
)
echo ========================================================
echo.

set "choice="
set /p "choice=请输入要运行的脚本序号 (1-!py_count!): "

:: 校验输入有效性
if not defined choice goto :invalid_choice
for /f "delims=0123456789" %%a in ("!choice!") do goto :invalid_choice
if !choice! lss 1 goto :invalid_choice
if !choice! gtr !py_count! goto :invalid_choice

set "target_py=!py_%choice%!"
goto :run_py

:invalid_choice
echo.
echo [错误] 输入的序号无效，按任意键重新选择...
pause >nul
goto :select_py

:run_py
echo.
echo ========================================================
echo [已选定] !target_py!
echo [运行中] 正在启动 Python 脚本...
echo ========================================================
echo.

:: 运行选定的 Python 脚本
python "!target_py!"

echo.
echo ========================================================
echo [提示] 脚本执行完毕。终端保持就绪状态，可继续输入命令。
echo ========================================================
goto :keep_terminal

:no_py
echo ========================================================
echo [错误] 当前目录下未找到任何 .py 文件！
echo ========================================================
goto :keep_terminal

:keep_terminal
cmd /k
````

---

### 35. `Z-Modules\symbol-input\run_symbol.vbs`

* **文件名**：`run_symbol.vbs`
* **相对路径**：`Z-Modules\symbol-input\run_symbol.vbs`
* **绝对路径**：`C:\Users\raymond\Desktop\Hotkey-R\Z-Modules\symbol-input\run_symbol.vbs`
* **文件类型**：VBScript 脚本 (`.vbs`)
* **代码行数**：13 行

````vbscript
Set WshShell = CreateObject("WScript.Shell")
Set fso = CreateObject("Scripting.FileSystemObject")

scriptDir = fso.GetParentFolderName(WScript.ScriptFullName)
pyScript = Chr(34) & scriptDir & "\symbol_input.py" & Chr(34)

pageArg = "0"
If WScript.Arguments.Count > 0 Then
    pageArg = WScript.Arguments(0)
End If

cmd = "pythonw.exe " & pyScript & " --page " & pageArg
WshShell.Run cmd, 0, False
````

---

### 36. `Z-Modules\symbol-input\run_test_Python.bat`

* **文件名**：`run_test_Python.bat`
* **相对路径**：`Z-Modules\symbol-input\run_test_Python.bat`
* **绝对路径**：`C:\Users\raymond\Desktop\Hotkey-R\Z-Modules\symbol-input\run_test_Python.bat`
* **文件类型**：Windows 批处理 (`.bat`)
* **代码行数**：70 行

````batch
@echo off
chcp 65001 >nul
cd /d "%~dp0"
setlocal enabledelayedexpansion

set "py_count=0"

:: 遍历当前目录下的所有 .py 文件并记录编号
for %%f in (*.py) do (
    set /a py_count+=1
    set "py_!py_count!=%%f"
)

:: 判断文件数量
if !py_count! equ 0 goto :no_py
if !py_count! equ 1 (
    set "target_py=!py_1!"
    goto :run_py
)

:: 存在多个 Python 文件时，进入交互选择菜单
:select_py
cls
echo ========================================================
echo 检测到当前目录下存在 !py_count! 个 Python 脚本，请选择：
echo ========================================================
for /l %%i in (1, 1, !py_count!) do (
    echo   [%%i] !py_%%i!
)
echo ========================================================
echo.

set "choice="
set /p "choice=请输入要运行的脚本序号 (1-!py_count!): "

:: 校验输入有效性
if not defined choice goto :invalid_choice
for /f "delims=0123456789" %%a in ("!choice!") do goto :invalid_choice
if !choice! lss 1 goto :invalid_choice
if !choice! gtr !py_count! goto :invalid_choice

set "target_py=!py_%choice%!"
goto :run_py

:invalid_choice
echo.
echo [错误] 输入的序号无效，按任意键重新选择...
pause >nul
goto :select_py

:run_py
echo.
echo ========================================================
echo [已选定] !target_py!
echo [运行中] 正在启动 Python 脚本...
echo ========================================================
echo.

:: 运行选定的 Python 脚本
python "!target_py!"

:: 执行完毕后立即退出并关闭窗口
exit

:no_py
echo ========================================================
echo [错误] 当前目录下未找到任何 .py 文件！
echo ========================================================
timeout /t 2 >nul
exit
````

---

### 37. `Z-Modules\symbol-input\symbol_input.py`

* **文件名**：`symbol_input.py`
* **相对路径**：`Z-Modules\symbol-input\symbol_input.py`
* **绝对路径**：`C:\Users\raymond\Desktop\Hotkey-R\Z-Modules\symbol-input\symbol_input.py`
* **文件类型**：Python 脚本 (`.py`)
* **代码行数**：1111 行

````python
# -*- coding: utf-8 -*-
"""
Hotkey-R - Iridescent Light Acrylic Symbol Input Palette
高透亮色亚克力单页符号面板 (独立钩子线程防失灵 + 64位指针安全 + 单实例互斥版)
"""

import sys
import os
import time
import json
import queue
import atexit
import argparse
import threading
import ctypes
from ctypes import wintypes
import tkinter as tk
import tkinter.font as tkFont

# ==============================================================================
# 0. 全局异常防护与日志记录
# ==============================================================================
def handle_fatal_exception(exc_type, exc_value, exc_traceback):
    import traceback
    err_msg = "".join(traceback.format_exception(exc_type, exc_value, exc_traceback))
    log_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "symbol_error.log")
    try:
        with open(log_path, "a", encoding="utf-8") as f:
            f.write(f"[{time.strftime('%Y-%m-%d %H:%M:%S')}]\n{err_msg}\n{'-'*60}\n")
    except Exception:
        pass
    ctypes.windll.user32.MessageBoxW(0, f"Symbol Input error:\n\n{err_msg[:600]}", "Symbol Input Error", 0x10)

sys.excepthook = handle_fatal_exception

# ==============================================================================
# 1. 核心 Unicode 上下角标字典
# ==============================================================================
SUPERSCRIPT_MAP = {
    '0': '⁰', '1': '¹', '2': '²', '3': '³', '4': '⁴',
    '5': '⁵', '6': '⁶', '7': '⁷', '8': '⁸', '9': '⁹',
    '+': '⁺', '-': '⁻', '=': '⁼', '(': '⁽', ')': '⁾',
    'n': 'ⁿ', 'i': 'ⁱ', 'x': 'ˣ', 'y': 'ʸ', 'z': 'ᶻ',
    'a': 'ᵃ', 'b': 'ᵇ', 'c': 'ᶜ', 'd': 'ᵈ', 'e': 'ᵉ',
    'f': 'ᶠ', 'g': 'ᵍ', 'h': 'ʰ', 'j': 'ʲ', 'k': 'ᵏ',
    'l': 'ˡ', 'm': 'ᵐ', 'o': 'ᵒ', 'p': 'ᵖ', 'r': 'ʳ',
    's': 'ˢ', 't': 'ᵗ', 'u': 'ᵘ', 'v': 'ᵛ', 'w': 'ʷ',
    'A': 'ᴬ', 'B': 'ᴮ', 'D': 'ᴰ', 'E': 'ᴱ', 'G': 'ᴳ',
    'H': 'ᴴ', 'I': 'ᴵ', 'J': 'ᴶ', 'K': 'ᴷ', 'L': 'ᴸ',
    'M': 'ᴹ', 'N': 'ᴺ', 'O': 'ᴼ', 'P': 'ᴾ', 'R': 'ᴿ',
    'T': 'ᵀ', 'U': 'ᵁ', 'V': 'ⱽ', 'W': 'ᵂ'
}

SUBSCRIPT_MAP = {
    '0': '₀', '1': '₁', '2': '₂', '3': '₃', '4': '₄',
    '5': '₅', '6': '₆', '7': '₇', '8': '₈', '9': '₉',
    '+': '₊', '-': '₋', '=': '₌', '(': '₍', ')': '₎',
    'a': 'ₐ', 'e': 'ₑ', 'h': 'ₕ', 'i': 'ᵢ', 'j': 'ⱼ',
    'k': 'ₖ', 'l': 'ₗ', 'm': 'ₘ', 'n': 'ₙ', 'o': 'ₒ',
    'p': 'ₚ', 'r': 'ᵣ', 's': 'ₛ', 't': 'ₜ', 'u': 'ᵤ',
    'v': 'ᵥ', 'x': 'ₓ'
}

def convert_to_superscript(text: str) -> str:
    return "".join(SUPERSCRIPT_MAP.get(ch, ch) for ch in text)

def convert_to_subscript(text: str) -> str:
    return "".join(SUBSCRIPT_MAP.get(ch, ch) for ch in text)

# ==============================================================================
# 2. 默认 32 个精选单页符号排布 (4行 x 8列) 与配置管理
# ==============================================================================
CONFIG_FILE_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "symbols_config.json")

DEFAULT_SINGLE_PAGE_CONFIG = [
    [
        [{"disp": "“ ”", "out": "“”", "offset": 1}, {"disp": "‘ ’", "out": "‘’", "offset": 1}, {"disp": "《》", "out": "《》", "offset": 1}, {"disp": "【】", "out": "【】", "offset": 1}, {"disp": "—", "out": "—"}, {"disp": "•", "out": "•"}, {"disp": "§", "out": "§"}, {"disp": "℃", "out": "℃"}],
        [{"disp": "→", "out": "→"}, {"disp": "←", "out": "←"}, {"disp": "↑", "out": "↑"}, {"disp": "↓", "out": "↓"}, {"disp": "↔", "out": "↔"}, {"disp": "⇒", "out": "⇒"}, {"disp": "⇐", "out": "⇐"}, {"disp": "►", "out": "►"}],
        [{"disp": "✓", "out": "✓"}, {"disp": "✗", "out": "✗"}, {"disp": "±", "out": "±"}, {"disp": "×", "out": "×"}, {"disp": "÷", "out": "÷"}, {"disp": "≠", "out": "≠"}, {"disp": "≈", "out": "≈"}, {"disp": "°", "out": "°"}],
        [{"disp": "≤", "out": "≤"}, {"disp": "≥", "out": "≥"}, {"disp": "√", "out": "√"}, {"disp": "²", "out": "²"}, {"disp": "³", "out": "³"}, {"disp": "ⁿ", "out": "ⁿ"}, {"disp": "xⁿ", "act": "custom_super"}, {"disp": "xₙ", "act": "custom_sub"}]
    ]
]

def load_pages_config():
    if os.path.exists(CONFIG_FILE_PATH):
        try:
            with open(CONFIG_FILE_PATH, "r", encoding="utf-8") as f:
                data = json.load(f)
                if isinstance(data, list) and len(data) == 1 and len(data[0]) == 4 and len(data[0][0]) == 8:
                    return data
        except Exception:
            pass
    save_pages_config(DEFAULT_SINGLE_PAGE_CONFIG)
    return DEFAULT_SINGLE_PAGE_CONFIG

def save_pages_config(config_data):
    try:
        with open(CONFIG_FILE_PATH, "w", encoding="utf-8") as f:
            json.dump(config_data, f, ensure_ascii=False, indent=2)
    except Exception:
        pass

COLUMN_COLORS = [
    "#E65100",  # 列 0: 暖阳琥珀橙
    "#E91E63",  # 列 1: 珊瑚粉红
    "#8E24AA",  # 列 2: 晶石紫晶
    "#0288D1",  # 列 3: 电光天青
    "#00897B",  # 列 4: 冰透翡翠
    "#F57C00",  # 列 5: 耀金琥珀
    "#D81B60",  # 列 6: 玫瑰晶红
    "#0097A7"   # 列 7: 孔雀深青
]

# ==============================================================================
# 3. Windows 底层 API 严格 64 位类型绑定与穿透激活引擎
# ==============================================================================
user32 = ctypes.WinDLL("user32", use_last_error=True)
kernel32 = ctypes.WinDLL("kernel32", use_last_error=True)

LRESULT = ctypes.c_ssize_t
ULONG_PTR = ctypes.c_size_t

class GUITHREADINFO(ctypes.Structure):
    _fields_ = [
        ("cbSize", wintypes.DWORD),
        ("flags", wintypes.DWORD),
        ("hwndActive", wintypes.HWND),
        ("hwndFocus", wintypes.HWND),
        ("hwndCapture", wintypes.HWND),
        ("hwndMenuOwner", wintypes.HWND),
        ("hwndMoveSize", wintypes.HWND),
        ("hwndCaret", wintypes.HWND),
        ("rcCaret", wintypes.RECT)
    ]

class MOUSEINPUT(ctypes.Structure):
    _fields_ = [
        ("dx", wintypes.LONG),
        ("dy", wintypes.LONG),
        ("mouseData", wintypes.DWORD),
        ("dwFlags", wintypes.DWORD),
        ("time", wintypes.DWORD),
        ("dwExtraInfo", ULONG_PTR)
    ]

class KEYBDINPUT(ctypes.Structure):
    _fields_ = [
        ("wVk", wintypes.WORD),
        ("wScan", wintypes.WORD),
        ("dwFlags", wintypes.DWORD),
        ("time", wintypes.DWORD),
        ("dwExtraInfo", ULONG_PTR)
    ]

class HARDWAREINPUT(ctypes.Structure):
    _fields_ = [
        ("uMsg", wintypes.DWORD),
        ("wParamL", wintypes.WORD),
        ("wParamH", wintypes.WORD)
    ]

class INPUT_UNION(ctypes.Union):
    _fields_ = [
        ("mi", MOUSEINPUT),
        ("ki", KEYBDINPUT),
        ("hi", HARDWAREINPUT)
    ]

class INPUT(ctypes.Structure):
    _fields_ = [
        ("type", wintypes.DWORD),
        ("u", INPUT_UNION)
    ]

class KBDLLHOOKSTRUCT(ctypes.Structure):
    _fields_ = [
        ("vkCode", wintypes.DWORD),
        ("scanCode", wintypes.DWORD),
        ("flags", wintypes.DWORD),
        ("time", wintypes.DWORD),
        ("dwExtraInfo", ULONG_PTR)
    ]

INPUT_KEYBOARD = 1
KEYEVENTF_KEYUP = 0x0002
KEYEVENTF_UNICODE = 0x0004
VK_LEFT = 0x25

WH_KEYBOARD_LL = 13
WM_KEYDOWN = 0x0100
WM_KEYUP = 0x0101
WM_SYSKEYDOWN = 0x0104
WM_SYSKEYUP = 0x0105
WM_QUIT = 0x0012
WM_CLOSE = 0x0010

HOOKPROC = ctypes.WINFUNCTYPE(LRESULT, ctypes.c_int, wintypes.WPARAM, wintypes.LPARAM)

# Kernel32 64-bit safe prototypes
kernel32.GetModuleHandleW.argtypes = [wintypes.LPCWSTR]
kernel32.GetModuleHandleW.restype = wintypes.HMODULE
kernel32.GetCurrentThreadId.argtypes = []
kernel32.GetCurrentThreadId.restype = wintypes.DWORD
kernel32.CreateMutexW.argtypes = [wintypes.LPVOID, wintypes.BOOL, wintypes.LPCWSTR]
kernel32.CreateMutexW.restype = wintypes.HANDLE
kernel32.CloseHandle.argtypes = [wintypes.HANDLE]
kernel32.CloseHandle.restype = wintypes.BOOL

# User32 64-bit safe prototypes
user32.SendInput.argtypes = [wintypes.UINT, ctypes.POINTER(INPUT), ctypes.c_int]
user32.SendInput.restype = wintypes.UINT
user32.CallNextHookEx.argtypes = [wintypes.HHOOK, ctypes.c_int, wintypes.WPARAM, wintypes.LPARAM]
user32.CallNextHookEx.restype = LRESULT
user32.SetWindowsHookExW.argtypes = [ctypes.c_int, HOOKPROC, wintypes.HINSTANCE, wintypes.DWORD]
user32.SetWindowsHookExW.restype = wintypes.HHOOK
user32.UnhookWindowsHookEx.argtypes = [wintypes.HHOOK]
user32.UnhookWindowsHookEx.restype = wintypes.BOOL
user32.GetMessageW.argtypes = [ctypes.POINTER(wintypes.MSG), wintypes.HWND, wintypes.UINT, wintypes.UINT]
user32.GetMessageW.restype = wintypes.BOOL
user32.TranslateMessage.argtypes = [ctypes.POINTER(wintypes.MSG)]
user32.TranslateMessage.restype = wintypes.BOOL
user32.DispatchMessageW.argtypes = [ctypes.POINTER(wintypes.MSG)]
user32.DispatchMessageW.restype = LRESULT
user32.PostThreadMessageW.argtypes = [wintypes.DWORD, wintypes.UINT, wintypes.WPARAM, wintypes.LPARAM]
user32.PostThreadMessageW.restype = wintypes.BOOL
user32.GetForegroundWindow.argtypes = []
user32.GetForegroundWindow.restype = wintypes.HWND
user32.IsWindow.argtypes = [wintypes.HWND]
user32.IsWindow.restype = wintypes.BOOL
user32.SetForegroundWindow.argtypes = [wintypes.HWND]
user32.SetForegroundWindow.restype = wintypes.BOOL
user32.BringWindowToTop.argtypes = [wintypes.HWND]
user32.BringWindowToTop.restype = wintypes.BOOL
user32.GetWindowThreadProcessId.argtypes = [wintypes.HWND, ctypes.POINTER(wintypes.DWORD)]
user32.GetWindowThreadProcessId.restype = wintypes.DWORD
user32.AttachThreadInput.argtypes = [wintypes.DWORD, wintypes.DWORD, wintypes.BOOL]
user32.AttachThreadInput.restype = wintypes.BOOL
user32.GetGUIThreadInfo.argtypes = [wintypes.DWORD, ctypes.POINTER(GUITHREADINFO)]
user32.GetGUIThreadInfo.restype = wintypes.BOOL
user32.ClientToScreen.argtypes = [wintypes.HWND, ctypes.POINTER(wintypes.POINT)]
user32.ClientToScreen.restype = wintypes.BOOL
user32.GetCursorPos.argtypes = [ctypes.POINTER(wintypes.POINT)]
user32.GetCursorPos.restype = wintypes.BOOL
user32.GetParent.argtypes = [wintypes.HWND]
user32.GetParent.restype = wintypes.HWND
user32.GetWindowLongW.argtypes = [wintypes.HWND, ctypes.c_int]
user32.GetWindowLongW.restype = wintypes.LONG
user32.SetWindowLongW.argtypes = [wintypes.HWND, ctypes.c_int, wintypes.LONG]
user32.SetWindowLongW.restype = wintypes.LONG
user32.FindWindowW.argtypes = [wintypes.LPCWSTR, wintypes.LPCWSTR]
user32.FindWindowW.restype = wintypes.HWND
user32.PostMessageW.argtypes = [wintypes.HWND, wintypes.UINT, wintypes.WPARAM, wintypes.LPARAM]
user32.PostMessageW.restype = wintypes.BOOL

WINDOW_TITLE = "RaymondSymbolPalette"
MUTEX_NAME = "Local\\Raymond_SymbolPalette_SingleInstance_Mutex"
g_instance_mutex = None

def acquire_single_instance_and_close_previous():
    """清理可能残留的旧符号面板实例并建立单实例互斥锁，防止钩子冲突"""
    global g_instance_mutex
    old_hwnd = user32.FindWindowW(None, WINDOW_TITLE)
    if old_hwnd and user32.IsWindow(old_hwnd):
        user32.PostMessageW(old_hwnd, WM_CLOSE, 0, 0)
        time.sleep(0.04)

    g_instance_mutex = kernel32.CreateMutexW(None, True, MUTEX_NAME)

def release_single_instance_mutex():
    global g_instance_mutex
    if g_instance_mutex:
        try:
            kernel32.CloseHandle(g_instance_mutex)
        except Exception:
            pass
        g_instance_mutex = None

atexit.register(release_single_instance_mutex)

def focus_target_window(target_hwnd: int):
    if not target_hwnd or not user32.IsWindow(target_hwnd):
        return
    fg = user32.GetForegroundWindow()
    if fg == target_hwnd:
        return

    cur_tid = kernel32.GetCurrentThreadId()
    fg_tid = user32.GetWindowThreadProcessId(fg, None) if fg else 0
    tgt_tid = user32.GetWindowThreadProcessId(target_hwnd, None)

    attached_fg = False
    attached_tgt = False
    try:
        if fg_tid and fg_tid != cur_tid:
            attached_fg = bool(user32.AttachThreadInput(cur_tid, fg_tid, True))
        if tgt_tid and tgt_tid != cur_tid:
            attached_tgt = bool(user32.AttachThreadInput(cur_tid, tgt_tid, True))

        user32.BringWindowToTop(target_hwnd)
        user32.SetForegroundWindow(target_hwnd)
    finally:
        if attached_fg:
            user32.AttachThreadInput(cur_tid, fg_tid, False)
        if attached_tgt:
            user32.AttachThreadInput(cur_tid, tgt_tid, False)

def send_text_and_offset(text_to_send: str, target_hwnd: int, cursor_offset: int = 0):
    if not text_to_send:
        return

    if target_hwnd and user32.GetForegroundWindow() != target_hwnd and user32.IsWindow(target_hwnd):
        focus_target_window(target_hwnd)
        time.sleep(0.025)

    # 1. 注入 Unicode 字符串
    inputs_list = []
    for ch in text_to_send:
        code = ord(ch)
        inp_down = INPUT(type=INPUT_KEYBOARD)
        inp_down.u.ki = KEYBDINPUT(wVk=0, wScan=code, dwFlags=KEYEVENTF_UNICODE, time=0, dwExtraInfo=0)
        inp_up = INPUT(type=INPUT_KEYBOARD)
        inp_up.u.ki = KEYBDINPUT(wVk=0, wScan=code, dwFlags=KEYEVENTF_UNICODE | KEYEVENTF_KEYUP, time=0, dwExtraInfo=0)
        inputs_list.extend([inp_down, inp_up])

    c_inputs = (INPUT * len(inputs_list))(*inputs_list)
    user32.SendInput(len(inputs_list), c_inputs, ctypes.sizeof(INPUT))

    # 2. 成对符号回退光标（左退格）
    if cursor_offset > 0:
        time.sleep(0.02)
        left_inputs = []
        for _ in range(cursor_offset):
            k_down = INPUT(type=INPUT_KEYBOARD)
            k_down.u.ki = KEYBDINPUT(wVk=VK_LEFT, wScan=0, dwFlags=0, time=0, dwExtraInfo=0)
            k_up = INPUT(type=INPUT_KEYBOARD)
            k_up.u.ki = KEYBDINPUT(wVk=VK_LEFT, wScan=0, dwFlags=KEYEVENTF_KEYUP, time=0, dwExtraInfo=0)
            left_inputs.extend([k_down, k_up])

        c_left = (INPUT * len(left_inputs))(*left_inputs)
        user32.SendInput(len(left_inputs), c_left, ctypes.sizeof(INPUT))

def get_caret_anchor() -> tuple:
    fg_hwnd = user32.GetForegroundWindow()
    try:
        gui_info = GUITHREADINFO()
        gui_info.cbSize = ctypes.sizeof(GUITHREADINFO)
        fg_thread = user32.GetWindowThreadProcessId(fg_hwnd, None)

        if fg_thread and user32.GetGUIThreadInfo(fg_thread, ctypes.byref(gui_info)):
            if gui_info.hwndCaret:
                pt = wintypes.POINT(gui_info.rcCaret.left, gui_info.rcCaret.bottom + 4)
                user32.ClientToScreen(gui_info.hwndCaret, ctypes.byref(pt))
                if pt.x > 0 or pt.y > 0:
                    return pt.x, pt.y, fg_hwnd
    except Exception:
        pass

    pt_cursor = wintypes.POINT()
    user32.GetCursorPos(ctypes.byref(pt_cursor))
    return pt_cursor.x + 14, pt_cursor.y + 18, fg_hwnd

# ==============================================================================
# 4. 独立低级键盘钩子线程 (彻底隔离 UI 渲染延迟，杜绝 Windows 超时摘除钩子)
# ==============================================================================
g_hook_capture_grid = False
g_hook_event_queue = queue.SimpleQueue()
g_swallowed_vks = set()

INTERCEPT_VKS = {
    0x1B: "esc",    # Escape
    0x0D: "enter",  # Return
    0x20: "space",  # Space
    0x26: "up",     # Up
    0x28: "down",   # Down
    0x25: "left",   # Left
    0x27: "right",  # Right
}

def _low_level_keyboard_proc(nCode, wParam, lParam):
    global g_hook_capture_grid, g_swallowed_vks
    if nCode >= 0:
        kb = KBDLLHOOKSTRUCT.from_address(lParam)
        vk = kb.vkCode

        if vk in INTERCEPT_VKS:
            if wParam in (WM_KEYDOWN, WM_SYSKEYDOWN):
                if g_hook_capture_grid:
                    g_swallowed_vks.add(vk)
                    g_hook_event_queue.put(INTERCEPT_VKS[vk])
                    return 1
            elif wParam in (WM_KEYUP, WM_SYSKEYUP):
                if vk in g_swallowed_vks:
                    g_swallowed_vks.discard(vk)
                    return 1

    return user32.CallNextHookEx(None, nCode, wParam, lParam)

# 保持全局强引用防止 C 回调函数被 Python GC 回收
HOOK_PROC_DELEGATE = HOOKPROC(_low_level_keyboard_proc)

class KeyboardHookWorker:
    def __init__(self):
        self.thread = None
        self.thread_id = 0
        self.hook_handle = None
        self._ready_event = threading.Event()

    def start(self):
        if self.thread and self.thread.is_alive():
            return
        self._ready_event.clear()
        self.thread = threading.Thread(target=self._run_loop, name="SymbolHookThread", daemon=True)
        self.thread.start()
        self._ready_event.wait(timeout=0.5)

    def _run_loop(self):
        self.thread_id = kernel32.GetCurrentThreadId()
        # 对于 WH_KEYBOARD_LL (dwThreadId=0)，hMod 传入 None 最安全且完全免疫 ASLR 基址问题
        self.hook_handle = user32.SetWindowsHookExW(WH_KEYBOARD_LL, HOOK_PROC_DELEGATE, None, 0)
        if not self.hook_handle:
            h_mod = kernel32.GetModuleHandleW(None)
            self.hook_handle = user32.SetWindowsHookExW(WH_KEYBOARD_LL, HOOK_PROC_DELEGATE, h_mod, 0)

        self._ready_event.set()
        if not self.hook_handle:
            return

        msg = wintypes.MSG()
        try:
            while user32.GetMessageW(ctypes.byref(msg), None, 0, 0) > 0:
                user32.TranslateMessage(ctypes.byref(msg))
                user32.DispatchMessageW(ctypes.byref(msg))
        finally:
            if self.hook_handle:
                user32.UnhookWindowsHookEx(self.hook_handle)
                self.hook_handle = None

    def stop(self):
        global g_hook_capture_grid
        g_hook_capture_grid = False
        if self.thread_id:
            try:
                user32.PostThreadMessageW(self.thread_id, WM_QUIT, 0, 0)
            except Exception:
                pass
            self.thread_id = 0

# ==============================================================================
# 5. 亮色亚克力水晶单页面板管理器
# ==============================================================================
class SymbolPaletteApp:
    def __init__(self, target_hwnd: int = 0, caret_x=None, caret_y=None):
        global g_hook_capture_grid

        try:
            ctypes.windll.shcore.SetProcessDpiAwareness(1)
        except Exception:
            pass

        self.root = tk.Tk()
        self.root.title(WINDOW_TITLE)
        self.root.overrideredirect(True)
        self.root.attributes("-topmost", True)
        self.root.attributes("-alpha", 0.94)
        self.root.protocol("WM_DELETE_WINDOW", self.safe_destroy)

        self.pages_config = load_pages_config()
        self.current_page = 0
        self.selected_row = 0
        self.selected_col = 0
        self.mode = "grid"             # "grid", "custom_script", "edit_mode", "closing"
        self.script_target = "super"

        self.swap_source = None
        self.editing_slot = None
        self._destroyed = False

        # 4行 x 8列 几何尺寸
        self.cell_w = 46
        self.cell_h = 40
        self.spacing = 6
        self.pad_x = 14
        self.pad_top = 44
        self.pad_bottom = 28

        self.grid_rows = 4
        self.grid_cols = 8

        self.win_w = self.pad_x * 2 + (self.grid_cols * self.cell_w) + ((self.grid_cols - 1) * self.spacing)
        self.win_h = self.pad_top + self.pad_bottom + (self.grid_rows * self.cell_h) + ((self.grid_rows - 1) * self.spacing)

        # 捕获启动时的真实目标输入窗口与锚点坐标
        detected_x, detected_y, detected_hwnd = get_caret_anchor()
        self.target_hwnd = target_hwnd if (target_hwnd and user32.IsWindow(target_hwnd)) else detected_hwnd
        anchor_x = caret_x if caret_x is not None else detected_x
        anchor_y = caret_y if caret_y is not None else detected_y

        screen_w = self.root.winfo_screenwidth()
        screen_h = self.root.winfo_screenheight()

        pos_x = anchor_x
        pos_y = anchor_y
        if pos_x + self.win_w > screen_w - 12:
            pos_x = screen_w - self.win_w - 12
        if pos_x < 12:
            pos_x = 12

        if pos_y + self.win_h > screen_h - 12:
            pos_y = anchor_y - self.win_h - 26
        if pos_y < 12:
            pos_y = 12

        self.root.geometry(f"{self.win_w}x{self.win_h}+{pos_x}+{pos_y}")
        self.root.configure(bg="#F1F3F9")

        # 设置 WS_EX_NOACTIVATE 避免点击抢占输入框焦点
        self.apply_no_activate()

        self.canvas = tk.Canvas(
            self.root,
            width=self.win_w,
            height=self.win_h,
            bg="#F1F3F9",
            highlightthickness=0
        )
        self.canvas.pack(fill="both", expand=True)

        # 字体
        self.font_btn = tkFont.Font(family="Segoe UI", size=8, weight="bold")
        self.font_title = tkFont.Font(family="Segoe UI", size=9, weight="bold")
        self.font_symbol = tkFont.Font(family="Segoe UI Symbol", size=14, weight="bold")
        self.font_symbol_pair = tkFont.Font(family="Segoe UI Symbol", size=10, weight="bold")
        self.font_symbol_sel = tkFont.Font(family="Segoe UI Symbol", size=15, weight="bold")
        self.font_tip = tkFont.Font(family="Segoe UI", size=8)

        # 自定义角标输入框
        self.entry_var = tk.StringVar()
        self.entry_var.trace_add("write", self.on_custom_input_change)
        self.custom_entry = tk.Entry(
            self.root,
            textvariable=self.entry_var,
            font=("Segoe UI", 12, "bold"),
            justify="center",
            bg="#FFFFFF",
            fg="#1E293B",
            relief="solid",
            bd=1,
            highlightcolor="#0288D1",
            highlightthickness=2
        )
        self.custom_entry.bind("<Return>", lambda e: self.commit_selection())
        self.custom_entry.bind("<Escape>", lambda e: self.exit_custom_mode())

        # 详细修改卡片
        self.edit_frame = tk.Frame(self.root, bg="#FFFFFF", bd=1, relief="solid", highlightthickness=1, highlightbackground="#0288D1")
        self.init_edit_frame_widgets()

        # 事件监听
        self.root.bind("<Key>", self.on_key_press)
        self.canvas.bind("<Motion>", self.on_mouse_move)
        self.canvas.bind("<Button-1>", self.on_mouse_click)
        self.canvas.bind("<Button-3>", self.on_mouse_right_click)

        # 启动独立后台钩子线程并激活 grid 拦截
        self.hook_worker = KeyboardHookWorker()
        self.hook_worker.start()
        g_hook_capture_grid = True
        atexit.register(self.hook_worker.stop)

        # 10ms 高频轮询无锁按键事件队列
        self.root.after(10, self.poll_hook_queue)

        # 10秒无操作自毁定时器
        self.auto_close_id = self.root.after(10000, self.safe_destroy)

        self.render()

    def apply_no_activate(self):
        self.root.update_idletasks()
        hwnd = user32.GetParent(self.root.winfo_id())
        if not hwnd:
            hwnd = self.root.winfo_id()
        self.panel_hwnd = hwnd
        GWL_EXSTYLE = -20
        WS_EX_NOACTIVATE = 0x08000000
        WS_EX_TOPMOST = 0x00000008
        WS_EX_TOOLWINDOW = 0x00000080
        style = user32.GetWindowLongW(hwnd, GWL_EXSTYLE)
        user32.SetWindowLongW(hwnd, GWL_EXSTYLE, style | WS_EX_NOACTIVATE | WS_EX_TOPMOST | WS_EX_TOOLWINDOW)

    def set_hook_enabled(self, enabled: bool):
        global g_hook_capture_grid
        g_hook_capture_grid = enabled

    def poll_hook_queue(self):
        if self._destroyed:
            return
        try:
            while True:
                action = g_hook_event_queue.get_nowait()
                if self.mode != "grid":
                    continue
                if action == "esc":
                    self.safe_destroy()
                    return
                elif action in ("enter", "space"):
                    self.commit_selection()
                    return
                elif action == "up":
                    self.move_selection(-1, 0)
                elif action == "down":
                    self.move_selection(1, 0)
                elif action == "left":
                    self.move_selection(0, -1)
                elif action == "right":
                    self.move_selection(0, 1)
        except queue.Empty:
            pass

        if not self._destroyed:
            self.root.after(10, self.poll_hook_queue)

    def reset_timer(self):
        if self.mode in ("edit_mode", "closing") or self._destroyed:
            return
        if self.auto_close_id:
            try:
                self.root.after_cancel(self.auto_close_id)
            except Exception:
                pass
        self.auto_close_id = self.root.after(10000, self.safe_destroy)

    def safe_destroy(self):
        if self._destroyed:
            return
        self._destroyed = True
        self.mode = "closing"
        self.set_hook_enabled(False)
        if getattr(self, "hook_worker", None):
            self.hook_worker.stop()
        release_single_instance_mutex()
        try:
            self.root.destroy()
        except Exception:
            pass

    def move_selection(self, dr, dc):
        if self.mode != "grid":
            return
        self.reset_timer()
        self.selected_row = (self.selected_row + dr) % self.grid_rows
        self.selected_col = (self.selected_col + dc) % self.grid_cols
        self.render()

    def init_edit_frame_widgets(self):
        title_lbl = tk.Label(self.edit_frame, text="Customize Symbol", font=("Segoe UI", 9, "bold"), bg="#FFFFFF", fg="#1E293B")
        title_lbl.pack(pady=(6, 4))

        form_frame = tk.Frame(self.edit_frame, bg="#FFFFFF")
        form_frame.pack(padx=10, pady=2)

        tk.Label(form_frame, text="Display Name:", font=("Segoe UI", 8), bg="#FFFFFF", fg="#64748B").grid(row=0, column=0, sticky="w", pady=2)
        self.edit_disp_entry = tk.Entry(form_frame, font=("Segoe UI", 9), width=14, bd=1, relief="solid")
        self.edit_disp_entry.grid(row=0, column=1, pady=2, padx=(4, 0))

        tk.Label(form_frame, text="Output Text:", font=("Segoe UI", 8), bg="#FFFFFF", fg="#64748B").grid(row=1, column=0, sticky="w", pady=2)
        self.edit_out_entry = tk.Entry(form_frame, font=("Segoe UI", 9), width=14, bd=1, relief="solid")
        self.edit_out_entry.grid(row=1, column=1, pady=2, padx=(4, 0))

        tk.Label(form_frame, text="Cursor Offset:", font=("Segoe UI", 8), bg="#FFFFFF", fg="#64748B").grid(row=2, column=0, sticky="w", pady=2)
        self.edit_offset_entry = tk.Entry(form_frame, font=("Segoe UI", 9), width=14, bd=1, relief="solid")
        self.edit_offset_entry.grid(row=2, column=1, pady=2, padx=(4, 0))

        btn_box = tk.Frame(self.edit_frame, bg="#FFFFFF")
        btn_box.pack(pady=(6, 8))

        save_btn = tk.Button(btn_box, text="Save", font=("Segoe UI", 8, "bold"), bg="#0288D1", fg="#FFFFFF", relief="flat", padx=10, command=self.save_slot_edit)
        save_btn.pack(side="left", padx=4)

        cancel_btn = tk.Button(btn_box, text="Cancel", font=("Segoe UI", 8), bg="#E2E8F0", fg="#475569", relief="flat", padx=8, command=self.close_slot_edit)
        cancel_btn.pack(side="left", padx=4)

    def draw_round_rect(self, x1, y1, x2, y2, radius=10, **kwargs):
        points = [
            x1 + radius, y1,
            x2 - radius, y1,
            x2, y1,
            x2, y1 + radius,
            x2, y2 - radius,
            x2, y2,
            x2 - radius, y2,
            x1 + radius, y2,
            x1, y2,
            x1, y2 - radius,
            x1, y1 + radius,
            x1, y1
        ]
        return self.canvas.create_polygon(points, smooth=True, **kwargs)

    def render(self):
        if self._destroyed:
            return
        self.canvas.delete("all")
        w, h = self.win_w, self.win_h

        # 1. 冰晶浅色亚克力底板
        self.draw_round_rect(2, 2, w - 2, h - 2, radius=16, fill="#FBFBFE", outline="#DCE2EE", width=1.5)

        # 2. 顶部棱镜折射渐变光条
        seg = (w - 48) / 3
        x_start = 24
        self.canvas.create_line(x_start, 2, x_start + seg, 2, fill="#FFA726", width=2)
        self.canvas.create_line(x_start + seg, 2, x_start + seg * 2, 2, fill="#FF4081", width=2)
        self.canvas.create_line(x_start + seg * 2, 2, x_start + seg * 3, 2, fill="#00E5FF", width=2)

        if self.mode == "custom_script":
            self.render_custom_mode()
        else:
            self.render_grid_mode()

    def render_grid_mode(self):
        w, h = self.win_w, self.win_h
        self.custom_entry.place_forget()

        if self.mode == "edit_mode":
            self.draw_round_rect(12, 13, 62, 31, radius=5, fill="#E0F2FE", outline="#0288D1", width=1)
            self.canvas.create_text(37, 22, text="✓ Done", font=self.font_btn, fill="#0288D1")

            self.draw_round_rect(68, 13, 114, 31, radius=5, fill="#F1F5F9", outline="#CBD5E1", width=1)
            self.canvas.create_text(91, 22, text="+ Add", font=self.font_btn, fill="#475569")

            self.canvas.create_text(122, 22, text="Edit Mode", font=self.font_title, fill="#E65100", anchor="w")
        else:
            self.draw_round_rect(12, 13, 60, 31, radius=5, fill="#F1F5F9", outline="#CBD5E1", width=1)
            self.canvas.create_text(36, 22, text="⚙ Edit", font=self.font_btn, fill="#64748B")

            self.canvas.create_text(68, 22, text="Symbol Palette", font=self.font_title, fill="#374151", anchor="w")

        page_items = self.pages_config[0]

        for r in range(self.grid_rows):
            for c in range(self.grid_cols):
                item = page_items[r][c]
                disp_text = item["disp"]
                cx = self.pad_x + c * (self.cell_w + self.spacing)
                cy = self.pad_top + r * (self.cell_h + self.spacing)

                is_cursor_selected = (r == self.selected_row and c == self.selected_col)
                is_swap_source = (self.swap_source == (r, c))
                col_accent = COLUMN_COLORS[c % len(COLUMN_COLORS)]

                font_to_use = self.font_symbol_pair if len(disp_text) > 1 else self.font_symbol
                if is_cursor_selected:
                    font_to_use = self.font_symbol_sel

                if is_swap_source:
                    self.draw_round_rect(
                        cx, cy, cx + self.cell_w, cy + self.cell_h,
                        radius=8,
                        fill="#FCE4EC",
                        outline="#E91E63",
                        width=2.5
                    )
                    self.canvas.create_text(
                        cx + self.cell_w // 2, cy + self.cell_h // 2,
                        text=disp_text,
                        font=font_to_use,
                        fill="#E91E63"
                    )
                elif is_cursor_selected:
                    self.draw_round_rect(
                        cx, cy, cx + self.cell_w, cy + self.cell_h,
                        radius=8,
                        fill="#FFF3E0",
                        outline=col_accent,
                        width=2.5
                    )
                    self.canvas.create_text(
                        cx + self.cell_w // 2, cy + self.cell_h // 2,
                        text=disp_text,
                        font=font_to_use,
                        fill=col_accent
                    )
                else:
                    self.draw_round_rect(
                        cx, cy, cx + self.cell_w, cy + self.cell_h,
                        radius=8,
                        fill="#EEF2F6",
                        outline="#E2E8F0",
                        width=1
                    )
                    self.canvas.create_text(
                        cx + self.cell_w // 2, cy + self.cell_h // 2,
                        text=disp_text,
                        font=font_to_use,
                        fill=col_accent
                    )

        if self.mode == "edit_mode":
            bottom_hint = "Click 2 to Swap | Right-Click to Edit | '+ Add' Top"
        else:
            bottom_hint = "Enter / Space Confirm  |  Click to Send  |  10s Auto Close"

        self.canvas.create_text(
            w // 2, h - 14,
            text=bottom_hint,
            font=self.font_tip,
            fill="#94A3B8",
            anchor="center"
        )

    def render_custom_mode(self):
        w, h = self.win_w, self.win_h
        title_text = "Custom Superscript (xⁿ)" if self.script_target == "super" else "Custom Subscript (xₙ)"
        accent_color = "#E65100" if self.script_target == "super" else "#00897B"

        self.canvas.create_text(
            self.pad_x + 4, 22,
            text=title_text,
            font=self.font_title,
            fill=accent_color,
            anchor="w"
        )

        self.canvas.create_text(
            w // 2, 54,
            text="Type characters below (e.g. 2, 3, +, -, n):",
            font=self.font_tip,
            fill="#64748B",
            anchor="center"
        )

        entry_w = 170
        entry_h = 30
        self.custom_entry.place(x=(w - entry_w) // 2, y=72, width=entry_w, height=entry_h)
        focus_target_window(self.panel_hwnd)
        self.custom_entry.focus_set()

        raw_val = self.entry_var.get()
        converted = convert_to_superscript(raw_val) if self.script_target == "super" else convert_to_subscript(raw_val)
        preview_text = converted if converted else "(empty)"

        self.draw_round_rect(
            (w - 200) // 2, 118, (w + 200) // 2, 170,
            radius=9, fill="#EEF2F6", outline="#CBD5E1", width=1
        )
        self.canvas.create_text(
            w // 2, 132,
            text="Real-time Preview",
            font=self.font_tip,
            fill="#94A3B8",
            anchor="center"
        )
        self.canvas.create_text(
            w // 2, 154,
            text=preview_text,
            font=("Segoe UI Symbol", 16, "bold"),
            fill=accent_color,
            anchor="center"
        )

        self.canvas.create_text(
            w // 2, h - 14,
            text="Enter Send  |  Esc Cancel",
            font=self.font_tip,
            fill="#94A3B8",
            anchor="center"
        )

    def on_custom_input_change(self, *args):
        self.reset_timer()
        if self.mode == "custom_script":
            self.render()

    def enter_custom_mode(self, target_type: str):
        self.mode = "custom_script"
        self.set_hook_enabled(False)
        self.script_target = target_type
        self.entry_var.set("")
        self.render()

    def exit_custom_mode(self):
        self.mode = "grid"
        self.set_hook_enabled(True)
        self.reset_timer()
        self.render()

    def toggle_edit_mode(self):
        if self.mode == "edit_mode":
            self.mode = "grid"
            self.set_hook_enabled(True)
            self.swap_source = None
            self.close_slot_edit()
            self.reset_timer()
        else:
            self.mode = "edit_mode"
            self.set_hook_enabled(False)
            self.swap_source = None
            if self.auto_close_id:
                try:
                    self.root.after_cancel(self.auto_close_id)
                except Exception:
                    pass
        self.render()

    def open_slot_edit(self, r, c):
        self.editing_slot = (r, c)
        item = self.pages_config[0][r][c]

        self.edit_disp_entry.delete(0, tk.END)
        self.edit_disp_entry.insert(0, item.get("disp", ""))

        self.edit_out_entry.delete(0, tk.END)
        self.edit_out_entry.insert(0, item.get("out", item.get("disp", "")))

        self.edit_offset_entry.delete(0, tk.END)
        self.edit_offset_entry.insert(0, str(item.get("offset", 0)))

        frame_w = 210
        frame_h = 138
        self.edit_frame.place(x=(self.win_w - frame_w) // 2, y=(self.win_h - frame_h) // 2, width=frame_w, height=frame_h)
        focus_target_window(self.panel_hwnd)
        self.edit_disp_entry.focus_set()

    def close_slot_edit(self):
        self.edit_frame.place_forget()
        self.editing_slot = None

    def save_slot_edit(self):
        if not self.editing_slot:
            return
        r, c = self.editing_slot
        disp = self.edit_disp_entry.get().strip()
        out = self.edit_out_entry.get().strip()
        try:
            offset = int(self.edit_offset_entry.get().strip())
        except Exception:
            offset = 0

        if disp:
            self.pages_config[0][r][c] = {
                "disp": disp,
                "out": out if out else disp,
                "offset": offset
            }
            save_pages_config(self.pages_config)

        self.close_slot_edit()
        self.render()

    def commit_selection(self):
        if self.mode == "closing" or self._destroyed:
            return

        saved_hwnd = self.target_hwnd

        if self.mode == "custom_script":
            self.mode = "closing"
            self.set_hook_enabled(False)
            raw_val = self.entry_var.get()
            converted = convert_to_superscript(raw_val) if self.script_target == "super" else convert_to_subscript(raw_val)
            self.root.withdraw()
            self.root.update()
            if converted:
                send_text_and_offset(converted, saved_hwnd, 0)
            self.safe_destroy()
            return

        item = self.pages_config[0][self.selected_row][self.selected_col]
        if "act" in item:
            if item["act"] == "custom_super":
                self.enter_custom_mode("super")
                return
            elif item["act"] == "custom_sub":
                self.enter_custom_mode("sub")
                return

        self.mode = "closing"
        self.set_hook_enabled(False)
        out_text = item["out"]
        offset = item.get("offset", 0)

        self.root.withdraw()
        self.root.update()
        send_text_and_offset(out_text, saved_hwnd, offset)
        self.safe_destroy()

    def on_key_press(self, event):
        self.reset_timer()
        k = event.keysym

        if self.mode == "custom_script":
            if k == "Escape":
                self.exit_custom_mode()
                return
            elif k in ("Return", "KP_Enter"):
                self.commit_selection()
                return
            return

        if self.mode == "edit_mode":
            if k == "Escape":
                if self.edit_frame.winfo_ismapped():
                    self.close_slot_edit()
                else:
                    self.toggle_edit_mode()
                return

        if k == "Escape":
            self.safe_destroy()
            return
        elif k in ("Return", "KP_Enter", "space"):
            self.commit_selection()
            return
        elif k == "Up":
            self.move_selection(-1, 0)
        elif k == "Down":
            self.move_selection(1, 0)
        elif k == "Left":
            self.move_selection(0, -1)
        elif k == "Right":
            self.move_selection(0, 1)

    def on_mouse_move(self, event):
        self.reset_timer()
        if self.mode not in ("grid", "edit_mode"):
            return
        mx, my = event.x, event.y
        for r in range(self.grid_rows):
            for c in range(self.grid_cols):
                cx = self.pad_x + c * (self.cell_w + self.spacing)
                cy = self.pad_top + r * (self.cell_h + self.spacing)
                if cx <= mx <= cx + self.cell_w and cy <= my <= cy + self.cell_h:
                    if self.selected_row != r or self.selected_col != c:
                        self.selected_row = r
                        self.selected_col = c
                        self.render()
                    return

    def on_mouse_click(self, event):
        mx, my = event.x, event.y

        if 12 <= mx <= 62 and 13 <= my <= 31:
            self.toggle_edit_mode()
            return

        if self.mode == "edit_mode" and 68 <= mx <= 114 and 13 <= my <= 31:
            self.open_slot_edit(self.selected_row, self.selected_col)
            return

        for r in range(self.grid_rows):
            for c in range(self.grid_cols):
                cx = self.pad_x + c * (self.cell_w + self.spacing)
                cy = self.pad_top + r * (self.cell_h + self.spacing)
                if cx <= mx <= cx + self.cell_w and cy <= my <= cy + self.cell_h:
                    self.selected_row = r
                    self.selected_col = c

                    if self.mode == "edit_mode":
                        if self.swap_source is None:
                            self.swap_source = (r, c)
                        elif self.swap_source == (r, c):
                            self.swap_source = None
                        else:
                            sr, sc = self.swap_source
                            self.pages_config[0][sr][sc], self.pages_config[0][r][c] = (
                                self.pages_config[0][r][c],
                                self.pages_config[0][sr][sc]
                            )
                            save_pages_config(self.pages_config)
                            self.swap_source = None
                        self.render()
                        return

                    elif self.mode == "grid":
                        self.commit_selection()
                        return

    def on_mouse_right_click(self, event):
        if self.mode != "edit_mode":
            return
        mx, my = event.x, event.y
        for r in range(self.grid_rows):
            for c in range(self.grid_cols):
                cx = self.pad_x + c * (self.cell_w + self.spacing)
                cy = self.pad_top + r * (self.cell_h + self.spacing)
                if cx <= mx <= cx + self.cell_w and cy <= my <= cy + self.cell_h:
                    self.open_slot_edit(r, c)
                    return

    def run(self):
        self.root.mainloop()

# ==============================================================================
# 6. 启动入口
# ==============================================================================
if __name__ == "__main__":
    parser = argparse.ArgumentParser(add_help=False)
    parser.add_argument("--page", type=int, default=0)
    parser.add_argument("--target-hwnd", type=int, default=0)
    parser.add_argument("--caret-x", type=int, default=None)
    parser.add_argument("--caret-y", type=int, default=None)
    args, _ = parser.parse_known_args()

    acquire_single_instance_and_close_previous()
    app = SymbolPaletteApp(
        target_hwnd=args.target_hwnd,
        caret_x=args.caret_x,
        caret_y=args.caret_y
    )
    app.run()
````

---

### 38. `Z-Modules\symbol-input\symbols_config.json`

* **文件名**：`symbols_config.json`
* **相对路径**：`Z-Modules\symbol-input\symbols_config.json`
* **绝对路径**：`C:\Users\raymond\Desktop\Hotkey-R\Z-Modules\symbol-input\symbols_config.json`
* **文件类型**：JSON 配置文件 (`.json`)
* **代码行数**：146 行

````json
[
  [
    [
      {
        "disp": "，cn",
        "out": "，",
        "offset": 0
      },
      {
        "disp": "。cn",
        "out": "。",
        "offset": 0
      },
      {
        "disp": "、cn",
        "out": "、",
        "offset": 0
      },
      {
        "disp": "《》",
        "out": "《》",
        "offset": 1
      },
      {
        "disp": "—",
        "out": "—"
      },
      {
        "disp": "•",
        "out": "•"
      },
      {
        "disp": "≥",
        "out": "≥"
      },
      {
        "disp": "≤",
        "out": "≤"
      }
    ],
    [
      {
        "disp": "⇒",
        "out": "⇒"
      },
      {
        "disp": "⇐",
        "out": "⇐"
      },
      {
        "disp": "↔",
        "out": "↔"
      },
      {
        "disp": "←",
        "out": "←"
      },
      {
        "disp": "↑",
        "out": "↑"
      },
      {
        "disp": "↓",
        "out": "↓"
      },
      {
        "disp": "→",
        "out": "→"
      },
      {
        "disp": "℃",
        "out": "℃"
      }
    ],
    [
      {
        "disp": "xⁿ",
        "act": "custom_super"
      },
      {
        "disp": "xₙ",
        "act": "custom_sub"
      },
      {
        "disp": "ⁿ",
        "out": "ⁿ"
      },
      {
        "disp": "²",
        "out": "²"
      },
      {
        "disp": "³",
        "out": "³"
      },
      {
        "disp": "§",
        "out": "§"
      },
      {
        "disp": "✓",
        "out": "✓"
      },
      {
        "disp": "✗",
        "out": "✗"
      }
    ],
    [
      {
        "disp": "“ ”",
        "out": "“”",
        "offset": 1
      },
      {
        "disp": "‘ ’",
        "out": "‘’",
        "offset": 1
      },
      {
        "disp": "×",
        "out": "×"
      },
      {
        "disp": "±",
        "out": "±"
      },
      {
        "disp": "°",
        "out": "°"
      },
      {
        "disp": "√",
        "out": "√"
      },
      {
        "disp": "≈",
        "out": "≈"
      },
      {
        "disp": "≠",
        "out": "≠"
      }
    ]
  ]
]
````

---
