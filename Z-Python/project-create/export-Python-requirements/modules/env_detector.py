# -*- coding: utf-8 -*-
"""
Python Environment Detection & Installed Package Extraction.
"""

import importlib.metadata
import json
import os
import re
import subprocess
import sys
from typing import Callable, List, Optional, Tuple

from .models import EnvDetectResult, PackageEntry

# Packages excluded from requirements.txt to avoid pip self-lock errors on Windows
EXCLUDED_SELF_PACKAGES = {
    "pip",
    "setuptools",
    "wheel",
    "distribute",
    "pkg-resources",
}

_NO_WINDOW_FLAGS = subprocess.CREATE_NO_WINDOW if sys.platform == "win32" else 0


def normalize_pkg_name(name: str) -> str:
    return re.sub(r"[-_.]+", "-", name).lower()


def extract_pkg_name_from_line(line: str) -> str:
    text = line.strip()
    if " @ " in text:
        return text.split(" @ ", 1)[0].strip()
    for sep in ("==", ">=", "<=", "~=", "!=", ">", "<"):
        if sep in text:
            return text.split(sep, 1)[0].strip()
    return text


def detect_python_env(target_dir: str) -> EnvDetectResult:
    """Detect whether target_dir itself is an independent Python runtime / venv / conda env."""
    if not target_dir or not os.path.isdir(target_dir):
        return EnvDetectResult()

    py_candidates = [
        os.path.join(target_dir, "python.exe"),
        os.path.join(target_dir, "Scripts", "python.exe"),
        os.path.join(target_dir, "bin", "python"),
        os.path.join(target_dir, "bin", "python3"),
    ]
    python_exe = next((p for p in py_candidates if os.path.isfile(p)), "")

    sp_candidates = [
        os.path.join(target_dir, "Lib", "site-packages"),
        os.path.join(target_dir, "site-packages"),
    ]
    lib_dir = os.path.join(target_dir, "lib")
    if os.path.isdir(lib_dir):
        try:
            for sub in os.listdir(lib_dir):
                if sub.startswith("python"):
                    sp_candidates.append(os.path.join(lib_dir, sub, "site-packages"))
        except OSError:
            pass

    site_packages = next((p for p in sp_candidates if os.path.isdir(p)), "")
    has_pyvenv = os.path.isfile(os.path.join(target_dir, "pyvenv.cfg"))
    has_conda = os.path.isdir(os.path.join(target_dir, "conda-meta"))

    is_env = bool(python_exe or site_packages or has_pyvenv or has_conda)
    env_kind = ""
    if has_conda:
        env_kind = "conda"
    elif has_pyvenv:
        env_kind = "venv"
    elif is_env:
        env_kind = "portable"

    py_ver_hint = ""
    if is_env:
        try:
            for fname in os.listdir(target_dir):
                m = re.match(r"^python3(\d+)\.dll$", fname, re.IGNORECASE)
                if m:
                    py_ver_hint = f"3.{m.group(1)}"
                    break
        except OSError:
            pass

        if not py_ver_hint and has_pyvenv:
            try:
                with open(
                    os.path.join(target_dir, "pyvenv.cfg"),
                    "r",
                    encoding="utf-8",
                    errors="ignore",
                ) as f:
                    for line in f:
                        if line.lower().startswith("version"):
                            py_ver_hint = line.split("=", 1)[1].strip()
                            break
            except Exception:
                pass

        if not py_ver_hint and python_exe:
            try:
                out = subprocess.check_output(
                    [python_exe, "--version"],
                    stderr=subprocess.STDOUT,
                    text=True,
                    timeout=5,
                    creationflags=_NO_WINDOW_FLAGS,
                )
                py_ver_hint = out.strip().replace("Python ", "")
            except Exception:
                pass

    return EnvDetectResult(
        is_env=is_env,
        python_exe=python_exe,
        site_packages=site_packages,
        py_ver_hint=py_ver_hint,
        env_kind=env_kind,
    )


def format_distribution_line(dist) -> Tuple[str, str, str]:
    """
    Format a distribution into a pip requirement line.
    Returns: (formatted_line, pkg_name, cuda_tag)
    """
    name = (dist.metadata.get("Name") or "").strip()
    version = (dist.version or "").strip()
    if not name:
        return "", "", ""

    norm_pkg = normalize_pkg_name(name)
    if norm_pkg in EXCLUDED_SELF_PACKAGES:
        return "", "", ""

    cuda_tag = ""
    if norm_pkg in ("torch", "torchvision", "torchaudio") and "+" in version:
        match = re.search(r"\+(cu\d+|rocm[\d.]+|cpu)", version)
        if match:
            cuda_tag = match.group(1)

    # 1. PEP 610 direct_url.json (preserve GitHub / custom wheel URLs)
    try:
        direct_url_raw = dist.read_text("direct_url.json")
        if direct_url_raw:
            info = json.loads(direct_url_raw)
            url = info.get("url", "")
            if (
                url.startswith(("http://", "https://"))
                and "pypi.org" not in url
                and "files.pythonhosted.org" not in url
            ):
                vcs_info = info.get("vcs_info")
                if vcs_info and vcs_info.get("vcs") == "git":
                    commit = vcs_info.get("commit_id", "")
                    git_url = f"git+{url}@{commit}" if commit else f"git+{url}"
                    return f"{name} @ {git_url}", name, cuda_tag
                return f"{name} @ {url}", name, cuda_tag
    except Exception:
        pass

    # 2. Auto-detect spaCy language models
    spacy_name = name.replace("-", "_")
    if re.match(
        r"^[a-z]{2}_(core|ent|dep|sent)_(web|news|wiki|ud)_(sm|md|lg|trf)$",
        spacy_name,
    ):
        spacy_url = (
            f"https://github.com/explosion/spacy-models/releases/download/"
            f"{spacy_name}-{version}/{spacy_name}-{version}-py3-none-any.whl"
        )
        return f"{spacy_name} @ {spacy_url}", spacy_name, cuda_tag

    return f"{name}=={version}", name, cuda_tag


def extract_env_packages(
    env_info: EnvDetectResult,
    log_cb: Optional[Callable[[str], None]] = None,
) -> Tuple[List[PackageEntry], str]:
    """Extract installed packages from a Python runtime / venv / conda directory."""
    seen_norms = set()
    entries: List[PackageEntry] = []
    cuda_tag = ""

    if env_info.site_packages and os.path.isdir(env_info.site_packages):
        for dist in importlib.metadata.distributions(path=[env_info.site_packages]):
            line, pkg_name, detected_cuda = format_distribution_line(dist)
            if detected_cuda and not cuda_tag:
                cuda_tag = detected_cuda
            if not line:
                continue
            norm = normalize_pkg_name(pkg_name)
            if norm in seen_norms:
                continue
            seen_norms.add(norm)
            entries.append(
                PackageEntry(
                    raw_line=line,
                    line=line,
                    name=pkg_name,
                    cuda_tag=detected_cuda,
                    status="pending",
                )
            )

    if not entries and env_info.python_exe and os.path.isfile(env_info.python_exe):
        if log_cb:
            log_cb("🔄 site-packages 未直接命中，调用目标 Python 解释器读取元数据...")
        code = (
            "import importlib.metadata as m;"
            "print('\\n'.join(f\"{d.metadata['Name']}=={d.version}\" "
            "for d in m.distributions() if d.metadata.get('Name')))"
        )
        proc = subprocess.run(
            [env_info.python_exe, "-c", code],
            capture_output=True,
            text=True,
            encoding="utf-8",
            errors="replace",
            timeout=20,
            creationflags=_NO_WINDOW_FLAGS,
        )
        if proc.returncode == 0 and proc.stdout.strip():
            for raw_line in proc.stdout.strip().splitlines():
                text = raw_line.strip()
                if "==" not in text:
                    continue
                pkg_n = text.split("==", 1)[0].strip()
                norm = normalize_pkg_name(pkg_n)
                if norm in EXCLUDED_SELF_PACKAGES or norm in seen_norms:
                    continue
                seen_norms.add(norm)
                ver = text.split("==", 1)[1].strip()
                det_cuda = ""
                if norm in ("torch", "torchvision", "torchaudio") and "+" in ver:
                    m = re.search(r"\+(cu\d+|rocm[\d.]+|cpu)", ver)
                    if m:
                        det_cuda = m.group(1)
                        if not cuda_tag:
                            cuda_tag = det_cuda
                entries.append(
                    PackageEntry(
                        raw_line=text,
                        line=text,
                        name=pkg_n,
                        cuda_tag=det_cuda,
                        status="pending",
                    )
                )

    entries.sort(key=lambda e: e.name.lower())
    return entries, cuda_tag
