# -*- coding: utf-8 -*-
"""
Persistent JSON configuration store, category/site validation, atomic writes,
URL sanitization and news-*.png icon auto-discovery.
"""

import json
import os
import re
import shutil
import urllib.parse
from pathlib import Path

from .constants import (
    CONFIG_FILE,
    DEFAULT_BROWSER,
    DEFAULT_PANEL_HEIGHT,
    DEFAULT_PANEL_WIDTH,
    DEFAULT_TECH_SITES,
    DEFAULT_TRANSPARENCY,
    MIN_PANEL_HEIGHT,
    MIN_PANEL_WIDTH,
    PROJECT_DIR,
    RESERVED_CATEGORY_IDS,
    RESERVED_WIN_NAMES,
    SCRIPT_DIR,
    VALID_BROWSERS,
    VALID_CATEGORY_BROWSERS,
    log,
    safe_int,
)


def clamp_transparency(val) -> int:
    return max(0, min(95, safe_int(val, DEFAULT_TRANSPARENCY)))


def normalize_browser(val) -> str:
    b = str(val or "").strip().lower()
    return b if b in VALID_BROWSERS else DEFAULT_BROWSER


def normalize_category_browser(val) -> str:
    b = str(val or "").strip().lower()
    return b if b in VALID_CATEGORY_BROWSERS else "default"


def resolve_effective_browser(cat_browser: str, default_browser: str = DEFAULT_BROWSER) -> str:
    cb = normalize_category_browser(cat_browser)
    if cb == "default":
        return normalize_browser(default_browser)
    return cb


def sanitize_url(raw: str) -> str:
    u = re.sub(r"[\r\n\t]+", "", str(raw or "")).strip()
    if not u:
        return ""
    if u.startswith("//"):
        u = "https:" + u
    elif "://" not in u:
        u = "https://" + u
    u = u.replace(" ", "%20").replace('"', "%22")
    try:
        parsed = urllib.parse.urlparse(u)
        if parsed.scheme.lower() not in ("http", "https") or not parsed.netloc:
            return ""
    except Exception:
        return ""
    return u


def default_site_name_from_url(url: str) -> str:
    try:
        host = urllib.parse.urlparse(url).netloc
        return host[4:] if host.lower().startswith("www.") else (host or url)
    except Exception:
        return url


def _atomic_write_json(path: Path, data):
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_suffix(path.suffix + ".tmp")
    tmp.write_text(json.dumps(data, indent=2, ensure_ascii=False), encoding="utf-8")
    os.replace(str(tmp), str(path))


def load_ui_config() -> dict:
    cfg = {
        "transparency": DEFAULT_TRANSPARENCY,
        "default_browser": DEFAULT_BROWSER,
        "last_category": "tech",
        "panel_width": DEFAULT_PANEL_WIDTH,
        "panel_height": DEFAULT_PANEL_HEIGHT,
    }
    if CONFIG_FILE.is_file():
        try:
            old = json.loads(CONFIG_FILE.read_text(encoding="utf-8-sig"))
            if isinstance(old, dict):
                cfg.update(old)
        except Exception as e:
            log(f"Failed to read news_config.json: {e}")

    cfg["transparency"] = clamp_transparency(cfg.get("transparency", DEFAULT_TRANSPARENCY))
    cfg["default_browser"] = normalize_browser(cfg.get("default_browser", DEFAULT_BROWSER))
    cfg["panel_width"] = max(MIN_PANEL_WIDTH, safe_int(cfg.get("panel_width"), DEFAULT_PANEL_WIDTH))
    cfg["panel_height"] = max(MIN_PANEL_HEIGHT, safe_int(cfg.get("panel_height"), DEFAULT_PANEL_HEIGHT))
    cfg["last_category"] = str(cfg.get("last_category") or "tech").strip().lower()
    return cfg


def save_ui_config(cfg: dict):
    try:
        out = dict(cfg)
        out["transparency"] = clamp_transparency(out.get("transparency", DEFAULT_TRANSPARENCY))
        out["default_browser"] = normalize_browser(out.get("default_browser", DEFAULT_BROWSER))
        out["panel_width"] = max(MIN_PANEL_WIDTH, safe_int(out.get("panel_width"), DEFAULT_PANEL_WIDTH))
        out["panel_height"] = max(MIN_PANEL_HEIGHT, safe_int(out.get("panel_height"), DEFAULT_PANEL_HEIGHT))
        _atomic_write_json(CONFIG_FILE, out)
    except Exception as e:
        log(f"Failed to save news_config.json: {e}")


def validate_category_id(raw_id: str) -> tuple:
    cid = str(raw_id or "").strip().lower()
    if not cid:
        return "", "文件夹名称不能为空"
    if not re.fullmatch(r"[a-z0-9][a-z0-9_-]*", cid):
        return "", "仅支持小写字母、数字、中划线(-)和下划线(_)，且须以字母或数字开头"
    if cid in RESERVED_WIN_NAMES:
        return "", f"'{cid}' 是 Windows 系统保留名称，请换一个"
    if cid in RESERVED_CATEGORY_IDS:
        return "", f"'{cid}' 是程序保留目录名，请换一个"
    return cid, ""


def ensure_default_tech_category():
    tech_file = SCRIPT_DIR / "tech" / "sites.json"
    if not tech_file.is_file():
        try:
            _atomic_write_json(tech_file, DEFAULT_TECH_SITES)
        except Exception as e:
            log(f"Failed to seed tech/sites.json: {e}")


def normalize_category_data(cat_id: str, raw) -> dict:
    if isinstance(raw, list):
        sites_raw = raw
        meta = {}
    elif isinstance(raw, dict):
        sites_raw = raw.get("sites", [])
        meta = raw
    else:
        sites_raw = []
        meta = {}

    sites = []
    if isinstance(sites_raw, list):
        for item in sites_raw:
            if not isinstance(item, dict):
                continue
            url = sanitize_url(item.get("url", ""))
            if not url:
                continue
            name = str(item.get("name", "")).strip() or default_site_name_from_url(url)
            clean_site = dict(item)
            clean_site["name"] = name
            clean_site["url"] = url
            clean_site["enabled"] = bool(item.get("enabled", True))
            clean_site["note"] = str(item.get("note", "")).strip()
            sites.append(clean_site)

    known_meta = {"id", "name", "icon", "description", "browser", "sites"}
    extra_meta = {k: v for k, v in meta.items() if k not in known_meta and not str(k).startswith("_")}

    out = dict(extra_meta)
    out.update({
        "id": cat_id,
        "name": str(meta.get("name", "")).strip() or cat_id,
        "icon": str(meta.get("icon", "")).strip() or f"news-{cat_id}.png",
        "description": str(meta.get("description", "")).strip(),
        "browser": normalize_category_browser(meta.get("browser", "default")),
        "sites": sites,
    })
    return out


def list_categories() -> list:
    ensure_default_tech_category()
    cats = []
    if not SCRIPT_DIR.is_dir():
        return cats

    for entry in sorted(SCRIPT_DIR.iterdir(), key=lambda p: p.name.lower()):
        if not entry.is_dir() or entry.name.startswith(".") or entry.name.lower() in RESERVED_CATEGORY_IDS:
            continue
        sites_file = entry / "sites.json"
        if not sites_file.is_file():
            continue
        data = load_category(entry.name)
        if data is not None:
            cats.append(data)
    return cats


def load_category(cat_id: str):
    cid, err = validate_category_id(cat_id)
    if err:
        return None
    sites_file = SCRIPT_DIR / cid / "sites.json"
    if not sites_file.is_file():
        return None
    try:
        raw = json.loads(sites_file.read_text(encoding="utf-8-sig"))
        return normalize_category_data(cid, raw)
    except Exception as e:
        log(f"Failed to load {sites_file}: {e}")
        broken = normalize_category_data(cid, {"name": cid, "sites": []})
        broken["_load_error"] = f"sites.json 解析失败（已锁定写入防丢数据）：{e}"
        return broken


def save_category(cat_data: dict) -> tuple:
    if cat_data.get("_load_error"):
        return False, "当前分类的 sites.json 存在语法错误，请先手动修复后再保存，以免覆盖原数据。"
    cid, err = validate_category_id(cat_data.get("id", ""))
    if err:
        return False, err
    clean = normalize_category_data(cid, cat_data)
    sites_file = SCRIPT_DIR / cid / "sites.json"
    try:
        _atomic_write_json(sites_file, clean)
        return True, ""
    except Exception as e:
        log(f"Failed to save {sites_file}: {e}")
        return False, str(e)


def delete_category_folder(cat_id: str) -> tuple:
    cid, err = validate_category_id(cat_id)
    if err:
        return False, err
    target = SCRIPT_DIR / cid
    if not target.exists() and not target.is_symlink():
        return False, "目录不存在"
    try:
        if target.is_symlink():
            target.unlink()
            return True, ""
        resolved = target.resolve()
        if resolved.parent != SCRIPT_DIR.resolve():
            return False, "非法目录路径，已拦截删除"
        shutil.rmtree(str(resolved))
        return True, ""
    except Exception as e:
        log(f"Failed to delete {target}: {e}")
        return False, str(e)


def discover_icon_names(cat_id: str = "") -> list:
    names = []
    seen = set()

    def _add(fn: str):
        low = fn.lower()
        if low not in seen:
            seen.add(low)
            names.append(fn)

    scan_dirs = [
        (PROJECT_DIR / "Z-Resources" / "photo", "news-*.png"),
        (PROJECT_DIR / "photo", "news-*.png"),
        (SCRIPT_DIR, "news-*.png"),
    ]
    if cat_id:
        scan_dirs.append((SCRIPT_DIR / cat_id, "*.png"))

    for folder, pat in scan_dirs:
        if not folder.is_dir():
            continue
        try:
            for p in sorted(folder.glob(pat), key=lambda x: x.name.lower()):
                if p.is_file():
                    _add(p.name)
        except Exception:
            continue

    if not any(n.lower() == "news-tech.png" for n in names):
        _add("news-tech.png")
    return names