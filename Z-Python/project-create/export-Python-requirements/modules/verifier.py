# -*- coding: utf-8 -*-
"""
Online Parallel Verification & Auto-Repair for Requirements Entries.
"""

import concurrent.futures
import threading
import urllib.error
import urllib.request
from typing import Callable, List, Optional, Tuple

from .models import PackageEntry


def verify_single_requirement(line: str, cuda_tag: str = "") -> Tuple[str, str, str]:
    """
    Verify a single requirement line against PyPI / PyTorch wheel index / direct URL.
    Returns: (status, updated_line, detail_message)
      status in {"ok", "fixed", "warning"}
    """
    headers = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)"}

    # Case A: Direct URL or Git VCS dependency
    if " @ " in line:
        _, url = line.split(" @ ", 1)
        check_url = url.strip()
        if check_url.startswith("git+"):
            check_url = check_url[4:].split("@")[0]
        try:
            req = urllib.request.Request(check_url, headers=headers, method="HEAD")
            with urllib.request.urlopen(req, timeout=8) as resp:
                if resp.status < 400:
                    return "ok", line, "直链可访问"
        except urllib.error.HTTPError as e:
            if e.code in (403, 405):
                try:
                    req_get = urllib.request.Request(
                        check_url, headers={**headers, "Range": "bytes=0-0"}
                    )
                    with urllib.request.urlopen(req_get, timeout=8) as resp2:
                        if resp2.status < 400:
                            return "ok", line, "直链可访问"
                except Exception:
                    pass
            return "warning", line, f"外部链接无法访问 (HTTP {e.code})"
        except Exception as e:
            return "warning", line, f"网络校验异常: {e}"

    # Case B: Standard name==version package
    if "==" in line:
        pkg_name, pkg_ver = line.split("==", 1)
        pkg_name = pkg_name.strip()
        pkg_ver = pkg_ver.strip()

        # PyTorch CUDA/ROCm wheel index verification
        if "+" in pkg_ver and cuda_tag:
            pt_url = f"https://download.pytorch.org/whl/{cuda_tag}/{pkg_name.lower()}/"
            try:
                req = urllib.request.Request(pt_url, headers=headers)
                with urllib.request.urlopen(req, timeout=8) as resp:
                    html = resp.read().decode("utf-8", errors="ignore")
                    if pkg_ver in html:
                        return "ok", line, f"PyTorch {cuda_tag} 源校验通过"
                    return (
                        "warning",
                        line,
                        f"PyTorch {cuda_tag} 源未找到精确版本 {pkg_ver}",
                    )
            except Exception:
                return "ok", line, "网络波动跳过"

        # Standard PyPI verification
        pypi_ver_url = f"https://pypi.org/pypi/{pkg_name}/{pkg_ver}/json"
        try:
            req = urllib.request.Request(pypi_ver_url, headers=headers)
            with urllib.request.urlopen(req, timeout=8) as resp:
                if resp.status == 200:
                    return "ok", line, "PyPI 精确版本可下载"
        except urllib.error.HTTPError as e:
            if e.code == 404:
                try:
                    req_pkg = urllib.request.Request(
                        f"https://pypi.org/pypi/{pkg_name}/json", headers=headers
                    )
                    with urllib.request.urlopen(req_pkg, timeout=8) as resp_pkg:
                        if resp_pkg.status == 200:
                            return (
                                "fixed",
                                pkg_name,
                                f"原版本 {pkg_ver} 已下架，已自动放宽为 {pkg_name} 以防安装中断",
                            )
                except Exception:
                    return (
                        "warning",
                        line,
                        f"PyPI 不存在包 '{pkg_name}'（可能是本地私有编译包）",
                    )
        except Exception:
            return "ok", line, "网络波动跳过"

    return "ok", line, ""


def verify_packages_parallel(
    entries: List[PackageEntry],
    default_cuda_tag: str = "",
    max_workers: int = 16,
    progress_cb: Optional[Callable[[int, int, PackageEntry], None]] = None,
    cancel_event: Optional[threading.Event] = None,
) -> Tuple[int, int]:
    """
    Verify all PackageEntry items in parallel, updating them in place.
    Returns: (fixed_count, warning_count)
    """
    total = len(entries)
    if total == 0:
        return 0, 0

    fixed_count = 0
    warning_count = 0
    completed = 0

    with concurrent.futures.ThreadPoolExecutor(max_workers=max_workers) as executor:
        future_map = {
            executor.submit(
                verify_single_requirement,
                entry.raw_line,
                entry.cuda_tag or default_cuda_tag,
            ): entry
            for entry in entries
        }

        for future in concurrent.futures.as_completed(future_map):
            if cancel_event and cancel_event.is_set():
                for pending_f in future_map:
                    pending_f.cancel()
                break

            entry = future_map[future]
            try:
                status, fixed_line, msg = future.result()
            except Exception as exc:
                status, fixed_line, msg = "warning", entry.raw_line, f"校验异常: {exc}"

            entry.status = status
            entry.line = fixed_line
            entry.message = msg
            if status == "fixed":
                fixed_count += 1
            elif status == "warning":
                warning_count += 1

            completed += 1
            if progress_cb:
                progress_cb(completed, total, entry)

    return fixed_count, warning_count
