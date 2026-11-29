# -*- coding: utf-8 -*-
"""
Source Code Workspace Preparation & Dependency Scanning (via pipreqs).
"""

import importlib.util
import os
import subprocess
import sys
import tempfile
import threading
from typing import Callable, List, Optional, Tuple

from .config import DEFAULT_MIRROR_KEY, PIP_MIRRORS
from .env_detector import (
    EXCLUDED_SELF_PACKAGES,
    detect_python_env,
    extract_pkg_name_from_line,
    normalize_pkg_name,
)
from .models import PackageEntry

_NO_WINDOW_FLAGS = subprocess.CREATE_NO_WINDOW if sys.platform == "win32" else 0

IGNORE_DIR_NAMES = {
    ".venv",
    "venv",
    "env",
    ".env",
    "lib",
    "site-packages",
    "scripts",
    "include",
    "dlls",
    "tcl",
    ".git",
    "__pycache__",
    "node_modules",
    "build",
    "dist",
    ".mypy_cache",
    ".pytest_cache",
    ".ruff_cache",
}


def decode_bytes_safely(raw_bytes: bytes) -> Tuple[str, str]:
    """Try common encodings in priority order before falling back to replacement."""
    for enc in ("utf-8", "utf-8-sig", "cp950", "gb18030", "latin-1"):
        try:
            return raw_bytes.decode(enc), enc
        except UnicodeDecodeError:
            continue
    return raw_bytes.decode("utf-8", errors="replace"), "utf-8(replace)"


def ensure_pipreqs_installed(
    mirror_key: str = DEFAULT_MIRROR_KEY,
    log_cb: Optional[Callable[[str], None]] = None,
) -> bool:
    if importlib.util.find_spec("pipreqs") is not None:
        return True

    if log_cb:
        log_cb("⏳ 正在自动安装依赖扫描组件 pipreqs...")

    cmd = [sys.executable, "-m", "pip", "install", "pipreqs"]
    _, index_url, trusted_host = PIP_MIRRORS.get(mirror_key, ("", "", ""))
    if index_url:
        cmd.extend(["-i", index_url])
        if trusted_host:
            cmd.extend(["--trusted-host", trusted_host])

    proc = subprocess.run(
        cmd,
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="replace",
        timeout=90,
        creationflags=_NO_WINDOW_FLAGS,
    )
    if proc.returncode != 0:
        if log_cb:
            log_cb(f"❌ pipreqs 安装失败：\n{proc.stderr or proc.stdout}")
        return False
    return True


def prepare_clean_utf8_workspace(
    source_dir: str,
    temp_dir: str,
    ignore_venv: bool = True,
    log_cb: Optional[Callable[[str], None]] = None,
    cancel_event: Optional[threading.Event] = None,
) -> Tuple[int, List[str]]:
    """
    Copy .py and .pyw files safely transcoded as UTF-8 into temp_dir for pipreqs scanning.
    Returns: (copied_file_count, skipped_env_dirs)
    """
    py_count = 0
    skipped_envs: List[str] = []

    for root_dir, dirs, files in os.walk(source_dir):
        if cancel_event and cancel_event.is_set():
            break

        if ignore_venv:
            valid_dirs = []
            for d in dirs:
                if d.lower() in IGNORE_DIR_NAMES:
                    continue
                sub_path = os.path.join(root_dir, d)
                sub_env = detect_python_env(sub_path)
                if sub_env.is_env:
                    skipped_envs.append(d)
                    if log_cb:
                        log_cb(f"⏭️ 自动跳过内嵌 Python 环境目录: {d}/")
                    continue
                valid_dirs.append(d)
            dirs[:] = valid_dirs

        for fname in files:
            if cancel_event and cancel_event.is_set():
                break
            lower = fname.lower()
            if not (lower.endswith(".py") or lower.endswith(".pyw")):
                continue

            src_file = os.path.join(root_dir, fname)
            rel_path = os.path.relpath(src_file, source_dir)
            if lower.endswith(".pyw"):
                # pipreqs only scans .py files; mirror .pyw as a unique .py file in temp workspace
                base, _ = os.path.splitext(rel_path)
                rel_path = f"{base}__pyw__.py"

            dst_file = os.path.join(temp_dir, rel_path)
            os.makedirs(os.path.dirname(dst_file), exist_ok=True)

            with open(src_file, "rb") as f:
                raw_bytes = f.read()

            text, _ = decode_bytes_safely(raw_bytes)
            with open(dst_file, "w", encoding="utf-8") as f:
                f.write(text)

            py_count += 1

    return py_count, skipped_envs


def scan_project_dependencies(
    source_dir: str,
    ignore_venv: bool = True,
    mirror_key: str = DEFAULT_MIRROR_KEY,
    log_cb: Optional[Callable[[str], None]] = None,
    cancel_event: Optional[threading.Event] = None,
) -> Tuple[List[PackageEntry], int, List[str]]:
    """
    Scan a Python source project directory using pipreqs in a sanitized UTF-8 workspace.
    Returns: (package_entries, py_file_count, skipped_envs)
    """
    if not ensure_pipreqs_installed(mirror_key=mirror_key, log_cb=log_cb):
        return [], 0, []

    if cancel_event and cancel_event.is_set():
        return [], 0, []

    with tempfile.TemporaryDirectory() as temp_dir:
        py_count, skipped_envs = prepare_clean_utf8_workspace(
            source_dir=source_dir,
            temp_dir=temp_dir,
            ignore_venv=ignore_venv,
            log_cb=log_cb,
            cancel_event=cancel_event,
        )
        if cancel_event and cancel_event.is_set():
            return [], py_count, skipped_envs
        if py_count == 0:
            return [], 0, skipped_envs

        if log_cb:
            log_cb(f"⏳ 共发现 {py_count} 个业务 Python 文件，正在匹配依赖...")

        temp_req = os.path.join(temp_dir, "req.txt")
        cmd = [
            sys.executable,
            "-c",
            "from pipreqs.pipreqs import main; main()",
            temp_dir,
            "--encoding=utf8",
            "--force",
            "--savepath",
            temp_req,
        ]
        env = os.environ.copy()
        env["PYTHONIOENCODING"] = "utf-8"

        proc = subprocess.run(
            cmd,
            capture_output=True,
            text=True,
            encoding="utf-8",
            errors="replace",
            env=env,
            timeout=60,
            creationflags=_NO_WINDOW_FLAGS,
        )
        if proc.returncode != 0:
            raise RuntimeError(proc.stderr or proc.stdout or "pipreqs 扫描失败")

        entries: List[PackageEntry] = []
        seen = set()
        if os.path.exists(temp_req):
            with open(temp_req, "r", encoding="utf-8") as f:
                for raw in f:
                    line = raw.strip()
                    if not line:
                        continue
                    pkg_name = extract_pkg_name_from_line(line)
                    norm = normalize_pkg_name(pkg_name)
                    if norm in EXCLUDED_SELF_PACKAGES or norm in seen:
                        continue
                    seen.add(norm)
                    entries.append(
                        PackageEntry(
                            raw_line=line,
                            line=line,
                            name=pkg_name,
                            status="pending",
                        )
                    )

        entries.sort(key=lambda e: e.name.lower())
        return entries, py_count, skipped_envs
