# -*- coding: utf-8 -*-
"""视觉样式常量、字体构造器与 UI 透明度配置持久化 (黑 / 玫红 / 深橙体系)。"""

import json
from pathlib import Path

from .qt_compat import QFont

FONT_STYLE_BASE = 'font-family: "Consolas", "Microsoft YaHei UI", monospace;'

PALETTE_BLACK = "#18181B"
PALETTE_BLACK_SUB = "#52525B"
PALETTE_ROSE = "#E11D48"
PALETTE_ROSE_LIGHT = "#FB7185"
PALETTE_ROSE_DEEP = "#BE123C"
PALETTE_ORANGE = "#C2410C"
PALETTE_ORANGE_LIGHT = "#FB923C"
PALETTE_ORANGE_DEEP = "#9A3412"

DEFAULT_PANEL_WIDTH = 760
DEFAULT_PANEL_HEIGHT = 760
DEFAULT_TRANSPARENCY = 12  # 0% = 纯白不透明卡片, 1%~95% = 深色半透明玻璃
RESIZE_MARGIN = 12
DEFAULT_EXTENSIONS = (
    ".ahk, .json, .py, .bat, .cmd, .vbs, .ps1, .ini, "
    ".txt, .md, .yaml, .yml, .html, .css, .js, .ts"
)
DEFAULT_IGNORE_DIRS = (
    ".git, .svn, .hg, __pycache__, .venv, venv, "
    "node_modules, .idea, .vscode, .vs"
)

# 指向根目录（主入口脚本所在位置），保证配置文件位置与重构前一致
SCRIPT_DIR = Path(__file__).resolve().parent.parent
UI_CONFIG_FILE = SCRIPT_DIR / "codepacker_ui_config.json"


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
    if UI_CONFIG_FILE.exists():
        try:
            data = json.loads(UI_CONFIG_FILE.read_text(encoding="utf-8"))
            if isinstance(data, dict) and "transparency" in data:
                return clamp_transparency(data["transparency"])
        except Exception:
            pass
    return DEFAULT_TRANSPARENCY


def save_transparency_config(transparency: int):
    try:
        data = {}
        if UI_CONFIG_FILE.exists():
            try:
                old = json.loads(UI_CONFIG_FILE.read_text(encoding="utf-8"))
                if isinstance(old, dict):
                    data = old
            except Exception:
                pass
        data["transparency"] = clamp_transparency(transparency)
        with open(UI_CONFIG_FILE, "w", encoding="utf-8", newline="\n") as f:
            f.write(json.dumps(data, indent=2, ensure_ascii=False))
    except Exception:
        pass