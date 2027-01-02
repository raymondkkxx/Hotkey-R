# -*- coding: utf-8 -*-
"""
全局常量定义：路径、默认配置、调色板与透明度参数。
视觉色彩体系与 window_list_server.py 保持一致（黑 / 玫红 / 深橙）。
"""

from __future__ import annotations

from pathlib import Path

APP_TITLE = "聚合悬浮搜索管理器"

# --- 路径定义 ---
MODULES_DIR = Path(__file__).resolve().parent
BASE_DIR = MODULES_DIR.parent  # quick-all/

# 保留原脚本的 ../../ 层级，同时兼容 Hotkey-R/Z-Python/search-info/search-add-suffix/quick-all
PROJECT_ROOT_LEGACY = BASE_DIR.parent.parent if len(BASE_DIR.parents) > 1 else BASE_DIR
PROJECT_ROOT_HOTKEY = BASE_DIR.parent.parent.parent.parent if len(BASE_DIR.parents) > 3 else PROJECT_ROOT_LEGACY

PATH_CONFIG_JSON = BASE_DIR / "config.json"
PATH_TASKS_TXT = BASE_DIR / "quick_all_tasks.txt"
PATH_ACTIVE_PROMPT = BASE_DIR / "active_prompt.txt"
PATH_TRIGGER_FLAG = BASE_DIR / "trigger_prompt.flag"
PATH_ERROR_LOG = BASE_DIR / "manager_error.log"


def _build_icon_search_dirs() -> list[Path]:
    """按优先级去重生成图标搜索目录。"""
    raw = [
        PROJECT_ROOT_HOTKEY / "Z-Resources" / "photo",
        PROJECT_ROOT_HOTKEY / "photo",
        PROJECT_ROOT_LEGACY / "Z-Resources" / "photo",
        PROJECT_ROOT_LEGACY / "photo",
        PROJECT_ROOT_LEGACY,
        BASE_DIR / "icons",
        BASE_DIR,
    ]
    seen: set[str] = set()
    result: list[Path] = []
    for p in raw:
        key = str(p).lower()
        if key not in seen:
            seen.add(key)
            result.append(p)
    return result


ICON_SEARCH_DIRS = _build_icon_search_dirs()

# --- 窗口与透明度默认值（参考 window_list_server.py） ---
DEFAULT_PANEL_WIDTH = 1140
DEFAULT_PANEL_HEIGHT = 750
MIN_PANEL_WIDTH = 940
MIN_PANEL_HEIGHT = 600
RESIZE_MARGIN = 10

DEFAULT_TRANSPARENCY = 50   # 0% = 纯白不透明，1%~95% = 黑灰通透玻璃（最低 5% 可见度）
MIN_TRANSPARENCY = 0
MAX_TRANSPARENCY = 95
DEFAULT_ALWAYS_ON_TOP = False

TRANSPARENCY_PRESETS = [
    ("0% 白底", 0),
    ("20%", 20),
    ("40%", 40),
    ("70%", 70),
    ("95% (最低5%)", 95),
]

# --- 双字体与统一强调色板（Black / Rose / Dark Orange） ---
FONT_STYLE_BASE = 'font-family: "Consolas", "Microsoft YaHei UI", monospace;'

PALETTE_BLACK = "#18181B"
PALETTE_BLACK_SUB = "#52525B"
PALETTE_ROSE = "#E11D48"
PALETTE_ROSE_LIGHT = "#FB7185"
PALETTE_ROSE_DEEP = "#BE123C"
PALETTE_ORANGE = "#C2410C"
PALETTE_ORANGE_LIGHT = "#FB923C"
PALETTE_ORANGE_DEEP = "#9A3412"

# --- 常用图标候选 ---
KNOWN_ICONS = [
    "search.png",
    "google.png",
    "google_image.png",
    "douyin.png",
    "bilibili.png",
    "zhihu.png",
    "x.png",
    "reddit.png",
    "youtube.png",
    "github.png",
    "gemini.png",
    "semiconductor.png",
    "xiaohongshu.png",
]

# --- 默认搜索引擎列表 ---
DEFAULT_ENGINES = [
    {
        "id": "douyin",
        "name": "抖音搜索",
        "url": "https://www.douyin.com/search/{q}",
        "app": True,
        "enabled": True,
        "icon": "douyin.png",
        "is_gemini": False,
    },
    {
        "id": "x",
        "name": "X (Twitter)",
        "url": "https://x.com/search?q={q}",
        "app": True,
        "enabled": True,
        "icon": "x.png",
        "is_gemini": False,
    },
    {
        "id": "bilibili",
        "name": "Bilibili",
        "url": "https://search.bilibili.com/all?keyword={q}",
        "app": True,
        "enabled": True,
        "icon": "bilibili.png",
        "is_gemini": False,
    },
    {
        "id": "reddit",
        "name": "Reddit",
        "url": "https://www.reddit.com/search/?q={q}",
        "app": True,
        "enabled": True,
        "icon": "reddit.png",
        "is_gemini": False,
    },
    {
        "id": "zhihu",
        "name": "知乎搜索",
        "url": "https://www.zhihu.com/search?type=content&q={q}",
        "app": True,
        "enabled": True,
        "icon": "zhihu.png",
        "is_gemini": False,
    },
    {
        "id": "google",
        "name": "Google",
        "url": "https://www.google.com/search?q={q}",
        "app": False,
        "enabled": True,
        "icon": "google.png",
        "is_gemini": False,
    },
    {
        "id": "google_image",
        "name": "Google 图片",
        "url": "https://www.google.com/search?tbm=isch&q={q}",
        "app": False,
        "enabled": True,
        "icon": "google_image.png",
        "is_gemini": False,
    },
    {
        "id": "youtube",
        "name": "YouTube",
        "url": "https://www.youtube.com/results?search_query={q}",
        "app": True,
        "enabled": True,
        "icon": "youtube.png",
        "is_gemini": False,
    },
    {
        "id": "github",
        "name": "GitHub",
        "url": "https://github.com/search?q={q}&type=repositories",
        "app": True,
        "enabled": True,
        "icon": "github.png",
        "is_gemini": False,
    },
    {
        "id": "21dianyuan",
        "name": "世纪电源网",
        "url": "https://search.21dianyuan.com/index/topic/w/{q}",
        "app": True,
        "enabled": False,
        "icon": "semiconductor.png",
        "is_gemini": False,
    },
    {
        "id": "mps",
        "name": "MPS (Monolithic Power)",
        "url": "https://www.monolithicpower.com/en/catalogsearch/result/?q={q}",
        "app": True,
        "enabled": False,
        "icon": "semiconductor.png",
        "is_gemini": False,
    },
    {
        "id": "dianyuan",
        "name": "电源网",
        "url": "https://www.dianyuan.com/search/bbs?keyword={q}",
        "app": True,
        "enabled": False,
        "icon": "semiconductor.png",
        "is_gemini": False,
    },
    {
        "id": "chongdiantou",
        "name": "充电头网",
        "url": "https://www.chongdiantou.com/search?s={q}",
        "app": True,
        "enabled": False,
        "icon": "semiconductor.png",
        "is_gemini": False,
    },
    {
        "id": "elecfans",
        "name": "电子发烧友",
        "url": "https://s.elecfans.com/s?type=1&keyword={q}",
        "app": True,
        "enabled": False,
        "icon": "semiconductor.png",
        "is_gemini": False,
    },
    {
        "id": "21ic",
        "name": "21IC电子网",
        "url": "https://search.21ic.com/so.php?type=bbs&keyword={q}&sc=",
        "app": True,
        "enabled": False,
        "icon": "semiconductor.png",
        "is_gemini": False,
    },
    {
        "id": "gemini",
        "name": "Gemini",
        "url": "https://gemini.google.com/app",
        "app": True,
        "enabled": True,
        "icon": "gemini.png",
        "is_gemini": True,
    },
]

# --- 默认常用 PWA 窗口组合存档 ---
DEFAULT_PROFILES = [
    {
        "id": "profile_all",
        "name": "全平台聚合",
        "enabled_ids": [
            "douyin",
            "x",
            "bilibili",
            "reddit",
            "zhihu",
            "google",
            "google_image",
            "youtube",
            "github",
            "gemini",
        ],
        "desc": "开启全部常用搜索窗口",
    },
    {
        "id": "profile_dev",
        "name": "开发排查组",
        "enabled_ids": ["google", "github", "reddit", "youtube", "gemini"],
        "desc": "适合源码排查与技术文档检索",
    },
    {
        "id": "profile_cn",
        "name": "中文社区组",
        "enabled_ids": ["douyin", "bilibili", "zhihu", "gemini"],
        "desc": "国内体验评测与视频教程聚合",
    },
    {
        "id": "profile_global",
        "name": "海外资讯组",
        "enabled_ids": ["x", "reddit", "google", "youtube", "gemini"],
        "desc": "关注海外实时动态与口碑讨论",
    },
    {
        "id": "profile_electronics",
        "name": "电子",
        "enabled_ids": [
            "21dianyuan",
            "mps",
            "dianyuan",
            "chongdiantou",
            "elecfans",
            "21ic",
        ],
        "desc": "电子电源、硬件设计与充电技术社区检索",
    },
]

# --- 默认前后缀预设 ---
DEFAULT_PRESETS = [
    {"name": "全网原生检索 (无前后缀)", "mode": "suffix", "content": ""},
    {"name": "真实评测与口碑", "mode": "suffix", "content": "真实评价 体验 优缺点"},
    {"name": "深度解析与前沿", "mode": "suffix", "content": "深入解析 原理 源码 最佳实践"},
    {"name": "最新2026进展", "mode": "suffix", "content": "最新动态 进展 2026"},
]


def clamp_transparency(val) -> int:
    """将透明度限制在 0%–95% 区间（保证至少 5% 不透明度）。"""
    try:
        num = int(val)
    except Exception:
        num = DEFAULT_TRANSPARENCY
    return max(MIN_TRANSPARENCY, min(MAX_TRANSPARENCY, num))


def clamp_dimension(val, min_val: int, max_val: int, default_val: int) -> int:
    """将窗口宽高限制在合理范围。"""
    try:
        num = int(val)
    except Exception:
        return default_val
    return max(min_val, min(max_val, num))