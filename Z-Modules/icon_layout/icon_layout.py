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
    "tile_1": "分屏 1 (全屏)",
    "tile_2": "分屏 2 (二分屏)",
    "tile_3": "分屏 3 (三分屏)",
    "tile_4": "分屏 4 (四分屏)",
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
            m = re.search(r'(?:this\.)?AddItem\s*\(', line)
            if not m:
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

                if not has_x or not has_y:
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