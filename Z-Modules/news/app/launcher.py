# -*- coding: utf-8 -*-
"""
Browser executable resolution (with cache), multi-tab normal-window launcher,
companion toast notifier, folder opener and background self-respawn helper.
"""

import json
import os
import subprocess
import sys
import threading
import urllib.request
from pathlib import Path

from .constants import (
    DEFAULT_BROWSER,
    ENTRY_SCRIPT,
    NOTIFICATION_PORT,
    SCRIPT_DIR,
    VALID_BROWSERS,
    log,
)
from .store import (
    load_category,
    normalize_browser,
    resolve_effective_browser,
    sanitize_url,
)

if os.name == "nt":
    import winreg
else:
    winreg = None

_browser_exe_cache = {}


def _read_app_path_reg(exe_name: str) -> str:
    if winreg is None:
        return ""
    subkey = rf"Software\Microsoft\Windows\CurrentVersion\App Paths\{exe_name}"
    for root in (winreg.HKEY_CURRENT_USER, winreg.HKEY_LOCAL_MACHINE):
        try:
            with winreg.OpenKey(root, subkey) as k:
                val, _ = winreg.QueryValueEx(k, "")
                if val:
                    cleaned = str(val).strip().strip('"')
                    if os.path.isfile(cleaned):
                        return cleaned
        except OSError:
            continue
    return ""


def _find_single_browser(cand: str) -> str:
    local_app = os.environ.get("LOCALAPPDATA", "")
    pf = os.environ.get("ProgramFiles", r"C:\Program Files")
    pf86 = os.environ.get("ProgramFiles(x86)", r"C:\Program Files (x86)")

    if cand == "chrome":
        reg_path = _read_app_path_reg("chrome.exe")
        if reg_path:
            return reg_path
        candidates = (
            os.path.join(local_app, "Google", "Chrome", "Application", "chrome.exe"),
            os.path.join(pf, "Google", "Chrome", "Application", "chrome.exe"),
            os.path.join(pf86, "Google", "Chrome", "Application", "chrome.exe"),
        )
    elif cand == "edge":
        reg_path = _read_app_path_reg("msedge.exe")
        if reg_path:
            return reg_path
        candidates = (
            os.path.join(pf86, "Microsoft", "Edge", "Application", "msedge.exe"),
            os.path.join(pf, "Microsoft", "Edge", "Application", "msedge.exe"),
            os.path.join(local_app, "Microsoft", "Edge", "Application", "msedge.exe"),
        )
    else:
        reg_path = _read_app_path_reg("firefox.exe")
        if reg_path:
            return reg_path
        candidates = (
            os.path.join(pf, "Mozilla Firefox", "firefox.exe"),
            os.path.join(pf86, "Mozilla Firefox", "firefox.exe"),
            os.path.join(local_app, "Mozilla Firefox", "firefox.exe"),
        )

    for path in candidates:
        if path and os.path.isfile(path):
            return path
    return ""


def resolve_browser_exe(browser_name: str = DEFAULT_BROWSER) -> str:
    b = normalize_browser(browser_name)
    cached = _browser_exe_cache.get(b)
    if cached and os.path.isfile(cached):
        return cached

    order = [b] + [x for x in VALID_BROWSERS if x != b]
    for cand in order:
        found = _find_single_browser(cand)
        if found:
            _browser_exe_cache[cand] = found
            _browser_exe_cache[b] = found
            return found
    return ""


def open_urls_in_normal_window(urls: list, browser_pref: str = DEFAULT_BROWSER) -> tuple:
    safe_urls = [u for u in (sanitize_url(x) for x in urls) if u]
    if not safe_urls:
        return False, "没有可打开的有效网址（请确认至少有一条已启用）"

    exe = resolve_browser_exe(browser_pref)
    if not exe:
        return False, "未在系统中找到可用的 Chrome / Edge / Firefox 浏览器"

    flag = "-new-window" if "firefox.exe" in os.path.basename(exe).lower() else "--new-window"
    try:
        subprocess.Popen([exe, flag, *safe_urls], close_fds=True)
        return True, ""
    except Exception as e:
        log(f"Failed to launch browser: {e}")
        return False, str(e)


def open_category_sites(cat_id: str, default_browser: str = DEFAULT_BROWSER) -> tuple:
    data = load_category(cat_id)
    if data is None:
        return False, f"未找到分类文件夹: {cat_id}"
    if data.get("_load_error"):
        return False, f"分类 [{data['name']}] 的 sites.json 解析失败"
    urls = [s["url"] for s in data["sites"] if s.get("enabled", True)]
    if not urls:
        return False, f"分类 [{data['name']}] 下没有已启用的网站"
    browser = resolve_effective_browser(data.get("browser", "default"), default_browser)
    ok, err = open_urls_in_normal_window(urls, browser)
    if ok:
        return True, f"已在普通网页窗口打开 [{data['name']}] 的 {len(urls)} 个网站"
    return False, err


def send_toast_notification(text: str, duration: int = 1600, tip_type: str = "info"):
    def _worker():
        payload = json.dumps({
            "text": text,
            "duration": duration,
            "type": tip_type,
        }, ensure_ascii=False).encode("utf-8")
        url = f"http://127.0.0.1:{NOTIFICATION_PORT}/toast"
        req = urllib.request.Request(
            url,
            data=payload,
            headers={"Content-Type": "application/json; charset=utf-8"},
            method="POST",
        )
        try:
            with urllib.request.urlopen(req, timeout=0.35):
                pass
        except Exception:
            pass

    threading.Thread(target=_worker, daemon=True).start()


def open_folder_in_explorer(folder_path: Path):
    try:
        if not folder_path.exists():
            return
        if os.name == "nt":
            os.startfile(str(folder_path))
        else:
            subprocess.Popen(["xdg-open", str(folder_path)])
    except Exception:
        try:
            subprocess.Popen(["explorer.exe", str(folder_path)])
        except Exception as e:
            log(f"Failed to open folder {folder_path}: {e}")


def spawn_background_self(script_path: Path = ENTRY_SCRIPT, cwd_dir: Path = SCRIPT_DIR):
    pyw = sys.executable
    if pyw.lower().endswith("python.exe"):
        cand = Path(pyw).with_name("pythonw.exe")
        if cand.exists():
            pyw = str(cand)
    creation_flags = getattr(subprocess, "CREATE_NO_WINDOW", 0x08000000)
    subprocess.Popen(
        [pyw, str(script_path.resolve()), "--background"],
        cwd=str(cwd_dir),
        creationflags=creation_flags,
    )