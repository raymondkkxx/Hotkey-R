# -*- coding: utf-8 -*-
"""
全局配置、常量映射、配色体系与 JSON 持久化管理
配置文件位置: 项目根目录 / code_pack_config.json
"""

import json
from dataclasses import asdict, dataclass, fields
from pathlib import Path

APP_NAME = "CodeContext"
APP_SUBTITLE = "Hierarchy Code Pack Studio"
CONFIG_FILENAME = "code_pack_config.json"

MODULES_DIR = Path(__file__).resolve().parent
ROOT_DIR = MODULES_DIR.parent
CONFIG_FILE = ROOT_DIR / CONFIG_FILENAME

# 与 window_list_server.py 对齐的伴随通知服务端口
NOTIFICATION_PORT = 15057

# 窗口几何默认值
DEFAULT_WINDOW_WIDTH = 980
DEFAULT_WINDOW_HEIGHT = 720
MIN_WINDOW_WIDTH = 740
MIN_WINDOW_HEIGHT = 500
RESIZE_MARGIN = 12

# 透明度: 0% = 纯白实体, 1%~95% = 黑灰通透玻璃 (最低保留 5% 可见度)
DEFAULT_TRANSPARENCY = 50

# 双字体设置: Consolas 渲染英文/数字/符号，Microsoft YaHei UI 回退中文
FONT_FAMILY_PRIMARY = "Consolas"
FONT_FAMILY_CJK = "Microsoft YaHei UI"
FONT_STYLE_BASE = 'font-family: "Consolas", "Microsoft YaHei UI", monospace;'

# 统一强调色板: 黑 / 玫红 / 深橙 (参考 window_list_server.py)
PALETTE_BLACK = "#18181B"
PALETTE_BLACK_SUB = "#52525B"
PALETTE_ROSE = "#E11D48"
PALETTE_ROSE_LIGHT = "#FB7185"
PALETTE_ROSE_DEEP = "#BE123C"
PALETTE_ORANGE = "#C2410C"
PALETTE_ORANGE_LIGHT = "#FB923C"
PALETTE_ORANGE_DEEP = "#9A3412"

# 目录扫描默认忽略名单 (统一小写比对)
IGNORE_DIRS = {
    ".git",
    "node_modules",
    "dist",
    "build",
    "__pycache__",
    ".venv",
    "venv",
    ".idea",
    ".vscode",
    "target",
    "codes_pack",
    ".next",
    ".nuxt",
    "bin",
    "obj",
    ".turbo",
    "coverage",
    ".pytest_cache",
    ".mypy_cache",
}

# 常见图片资源后缀 (统一小写比对；.svg 强制仅归入图片索引，不作为代码打包)
IMAGE_EXTS = {
    ".png",
    ".jpg",
    ".jpeg",
    ".webp",
    ".gif",
    ".ico",
    ".bmp",
    ".tif",
    ".tiff",
    ".avif",
    ".svg",
}

# 扩展名 -> Markdown 代码块语言映射
LANG_MAP = {
    ".py": "python",
    ".js": "javascript",
    ".mjs": "javascript",
    ".cjs": "javascript",
    ".ts": "typescript",
    ".tsx": "tsx",
    ".jsx": "jsx",
    ".vue": "vue",
    ".svelte": "svelte",
    ".astro": "astro",
    ".html": "html",
    ".css": "css",
    ".scss": "scss",
    ".go": "go",
    ".java": "java",
    ".kt": "kotlin",
    ".kts": "kotlin",
    ".swift": "swift",
    ".cs": "csharp",
    ".php": "php",
    ".rb": "ruby",
    ".lua": "lua",
    ".dart": "dart",
    ".r": "r",
    ".c": "c",
    ".h": "c",
    ".cpp": "cpp",
    ".hpp": "cpp",
    ".rs": "rust",
    ".sql": "sql",
    ".sh": "bash",
    ".json": "json",
    ".jsonc": "jsonc",
    ".yaml": "yaml",
    ".yml": "yaml",
    ".md": "markdown",
    ".xml": "xml",
    ".toml": "toml",
    ".ini": "ini",
    ".cfg": "ini",
    ".conf": "conf",
    ".env": "dotenv",
    ".txt": "text",
    ".proto": "protobuf",
    ".graphql": "graphql",
    ".gradle": "gradle",
    ".cmake": "cmake",
    ".ahk": "autohotkey",
    ".bat": "bat",
    ".cmd": "bat",
    ".vbs": "vbscript",
    ".ps1": "powershell",
    ".reg": "ini",
}

# 无常见后缀的常见工程文件名 -> 语言映射
SPECIAL_FILENAMES = {
    "dockerfile": "dockerfile",
    "makefile": "makefile",
    "cmakelists.txt": "cmake",
    "readme": "markdown",
    "license": "text",
    ".gitignore": "gitignore",
    ".gitattributes": "text",
    ".editorconfig": "ini",
    ".env": "dotenv",
    ".env.example": "dotenv",
}


def clamp_transparency(val) -> int:
    """将透明度限制在 0% ~ 95% 区间"""
    try:
        v = int(val)
    except Exception:
        v = DEFAULT_TRANSPARENCY
    return max(0, min(95, v))


@dataclass
class AppConfig:
    transparency: int = DEFAULT_TRANSPARENCY
    always_on_top: bool = True
    auto_copy_file: bool = True
    toast_enabled: bool = True
    scan_all_text: bool = False
    reveal_prompt: bool = False
    include_dir_tree: bool = True
    include_image_index: bool = True
    output_dir: str = ""
    window_width: int = DEFAULT_WINDOW_WIDTH
    window_height: int = DEFAULT_WINDOW_HEIGHT


def load_app_config(config_path: Path = CONFIG_FILE) -> AppConfig:
    """从 JSON 读取配置，缺失或异常字段自动回退默认值"""
    cfg = AppConfig()
    if not config_path.exists():
        return cfg

    try:
        raw = json.loads(config_path.read_text(encoding="utf-8"))
        if not isinstance(raw, dict):
            return cfg

        valid_keys = {f.name for f in fields(AppConfig)}
        for key, value in raw.items():
            if key not in valid_keys:
                continue
            if key == "transparency":
                cfg.transparency = clamp_transparency(value)
            elif key in (
                "always_on_top",
                "auto_copy_file",
                "toast_enabled",
                "scan_all_text",
                "reveal_prompt",
                "include_dir_tree",
                "include_image_index",
            ):
                setattr(cfg, key, bool(value))
            elif key == "output_dir":
                cfg.output_dir = str(value).strip() if value else ""
            elif key == "window_width":
                try:
                    cfg.window_width = max(MIN_WINDOW_WIDTH, int(value))
                except Exception:
                    pass
            elif key == "window_height":
                try:
                    cfg.window_height = max(MIN_WINDOW_HEIGHT, int(value))
                except Exception:
                    pass
    except Exception:
        pass

    return cfg


def save_app_config(cfg: AppConfig, config_path: Path = CONFIG_FILE) -> bool:
    """将配置安全写入 JSON 文件"""
    try:
        data = asdict(cfg)
        data["transparency"] = clamp_transparency(cfg.transparency)
        config_path.write_text(
            json.dumps(data, indent=2, ensure_ascii=False),
            encoding="utf-8",
        )
        return True
    except Exception:
        return False