# -*- coding: utf-8 -*-
"""
Constants, palette, icon labels and Windows single-instance guard.
"""

import os
import sys
import ctypes
from ctypes import wintypes
from pathlib import Path

# ------------------------------------------------------------------------------
# Paths & Service Config
# ------------------------------------------------------------------------------
APP_DIR = Path(__file__).resolve().parent
SCRIPT_DIR = APP_DIR.parent
CONFIG_FILE = SCRIPT_DIR / "icon-layout_config.json"
LEGACY_CONFIG_FILE = SCRIPT_DIR / "icon_layout_config.json"

NOTIFICATION_PORT = 15057
DEFAULT_WINDOW_WIDTH = 1360
DEFAULT_WINDOW_HEIGHT = 860
DEFAULT_TRANSPARENCY = 0       # 0% = pure white (#FFFFFF), 1%~95% = dark glass

MUTEX_NAME = "Local\\Raymond_IconLayoutDesigner_Mutex"
WINDOW_TITLE = "Raymond Radial Cluster Layout Designer"

# ------------------------------------------------------------------------------
# RadialCluster Default Fallbacks (Overridden dynamically from radialcluster\*.ahk)
# ------------------------------------------------------------------------------
DEFAULT_BG_PADDING = 10
DEFAULT_BG_CORNER_RADIUS = 16
DEFAULT_BG_TRANSPARENCY = 95
DEFAULT_BG_COLOR_RGB = 0x808080
DEFAULT_HIDE_Y_THRESHOLD = 230
AHK_DEADZONE_R = 90

DEFAULT_IMAGE_MODE_IDS = {
    "prompt", "gemini", "claude", "openai",
    "wechat", "google_lens", "snipaste_paste", "paste_image", "padlock",
}
DEFAULT_PURE_FILE_MODE_IDS = {
    "prompt", "gemini", "claude", "openai", "padlock",
}
DEFAULT_KEEP_ALIVE_IDS = {
    "copy", "paste", "backspace", "undo", "close_session",
}

# ------------------------------------------------------------------------------
# Unified Accent Palette (Synced with window_list_server.py)
# ------------------------------------------------------------------------------
FONT_STYLE_BASE = 'font-family: "Consolas", "Microsoft YaHei UI", monospace;'
PALETTE_BLACK = "#18181B"
PALETTE_BLACK_SUB = "#52525B"
PALETTE_ROSE = "#E11D48"
PALETTE_ROSE_LIGHT = "#FB7185"
PALETTE_ROSE_DEEP = "#BE123C"
PALETTE_ORANGE = "#C2410C"
PALETTE_ORANGE_LIGHT = "#FB923C"
PALETTE_ORANGE_DEEP = "#9A3412"

# ------------------------------------------------------------------------------
# Human-friendly Display Labels (RadialCluster items)
# ------------------------------------------------------------------------------
FRIENDLY_LABELS = {
    "prompt_manager": "提示词库",
    "prompt": "Gemini Prompt",
    "snipaste_paste": "Snipaste 贴图(直达)",
    "openai": "ChatGPT 上传",
    "wechat": "微信 (Ctrl+Alt+W)",
    "gemini": "Gemini 上传",
    "claude": "Claude 上传",
    "padlock": "固定圆盘",
    "quick-all": "聚合全网搜索",
    "pixpin": "PixPin 截图",
    "snipaste": "Snipaste 截图/贴图",
    "ocr": "PowerToys OCR",
    "excerpt": "MarkText 摘抄",
    "douyin": "抖音搜索",
    "tiktok": "TikTok 搜索",
    "x": "X (Twitter)",
    "reddit": "Reddit 搜索",
    "zhihu": "知乎搜索",
    "bilibili": "Bilibili 搜索",
    "xiaohongshu": "小红书搜索",
    "youtube": "YouTube 搜索",
    "github": "GitHub 仓库搜索",
    "google": "Google 搜索",
    "google_image": "Google 图片搜索",
    "google_lens": "Google Lens",
    "google_scholar": "Google Scholar 学术",
    "edge": "Edge 搜索",
    "firefox": "Firefox 搜索",
    "shopping": "电商比价 (淘/闲/京)",
    "zlibrary": "Z-Library 电子书",
    "anna": "WeLib / Anna 电子书",
    "semiconductor": "硬件资料 (芯/立创)",
    "math": "CalcPlot3D 数学绘图",
    "pcb": "TI 参考设计 / PCB",
    "translate": "DeepSeek 翻译",
    "english_dict": "纯英英词典",
    "original": "生词本原句保存",
    "youglish": "YouGlish 发音",
    "kokoro_tts": "Kokoro TTS 朗读",
    "chat_tts": "ChatTTS 朗读",
    "everything": "Everything 搜索",
    "anytxt": "AnyTXT 全文搜索",
    "pwa": "Chrome / PWA 互转",
    "windows_list": "屏幕窗口列表",
    "find": "快速查找 (Ctrl+F)",
    "copy": "快速复制",
    "paste": "快速粘贴",
    "backspace": "退格删除",
    "undo": "撤销 / 重做",
    "copyq": "CopyQ 剪贴板历史",
    "wetype": "微信输入法",
    "pause": "脚本暂停控制",
    "maximize_win": "窗口最大化",
    "pin_window": "窗口固定置顶",
    "show_desktop": "显示桌面",
    "tile_1": "分屏 1 (全屏)",
    "tile_2": "分屏 2 (二分屏)",
    "tile_3": "分屏 3 (三分屏)",
    "tile_4": "分屏 4 (四分屏)",
    "tile_5": "分屏 5 (1/3 宽五叠)",
    "tile_6": "分屏 6 (居中六槽)",
    "vscode": "VS Code 打开目录",
    "powershell": "PowerShell 打开目录",
    "close_session": "关闭/恢复标签页",
    "baidunetdisk": "百度网盘 PWA",
    "kubo": "酷播影视搜索",
    "wps": "WPS 云盘",
    "wps_tingji": "WPS 听记",
    "az": "AZNude 搜索",
    "code_pack": "CodeContext 代码打包",
    "paste_image": "粘贴图片为 PNG",
}

# ------------------------------------------------------------------------------
# Single Instance Guard (Windows Named Mutex)
# ------------------------------------------------------------------------------
if os.name == "nt":
    _kernel32 = ctypes.WinDLL("kernel32", use_last_error=True)
    _user32 = ctypes.WinDLL("user32", use_last_error=True)

    _kernel32.CreateMutexW.argtypes = [wintypes.LPVOID, wintypes.BOOL, wintypes.LPCWSTR]
    _kernel32.CreateMutexW.restype = wintypes.HANDLE
    _user32.FindWindowW.argtypes = [wintypes.LPCWSTR, wintypes.LPCWSTR]
    _user32.FindWindowW.restype = wintypes.HWND
    _user32.ShowWindow.argtypes = [wintypes.HWND, ctypes.c_int]
    _user32.ShowWindow.restype = wintypes.BOOL
    _user32.SetForegroundWindow.argtypes = [wintypes.HWND]
    _user32.SetForegroundWindow.restype = wintypes.BOOL
    _user32.IsIconic.argtypes = [wintypes.HWND]
    _user32.IsIconic.restype = wintypes.BOOL
else:
    _kernel32 = None
    _user32 = None

_g_mutex = None


def enforce_single_instance():
    global _g_mutex
    if os.name != "nt" or _kernel32 is None:
        return
    _g_mutex = _kernel32.CreateMutexW(None, True, MUTEX_NAME)
    if ctypes.get_last_error() == 183:  # ERROR_ALREADY_EXISTS
        hwnd = _user32.FindWindowW(None, WINDOW_TITLE)
        if hwnd:
            if _user32.IsIconic(hwnd):
                _user32.ShowWindow(hwnd, 9)
            _user32.SetForegroundWindow(hwnd)
        sys.exit(0)