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
