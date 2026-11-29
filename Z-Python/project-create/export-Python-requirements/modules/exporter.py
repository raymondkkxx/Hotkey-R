# -*- coding: utf-8 -*-
"""
Requirements File & Windows Batch Installer Generator.
"""

import os
from typing import List, Tuple

from .config import DEFAULT_MIRROR_KEY, PIP_MIRRORS
from .models import PackageEntry


def build_requirements_lines(
    entries: List[PackageEntry],
    py_ver_hint: str = "",
    cuda_tag: str = "",
) -> Tuple[List[str], int, int]:
    """
    Assemble final requirements.txt lines from PackageEntry list.
    Returns: (lines, active_count, commented_count)
    """
    header_lines: List[str] = []
    if py_ver_hint:
        header_lines.append(f"# Exported from Python {py_ver_hint}")
    if cuda_tag:
        header_lines.append(
            f"--extra-index-url https://download.pytorch.org/whl/{cuda_tag}"
        )

    body_lines: List[str] = []
    active_count = 0
    commented_count = 0

    for entry in entries:
        if not entry.included:
            continue
        if entry.status == "warning":
            commented_count += 1
            body_lines.append(f"# [无法从公共源下载，需手动提供] {entry.line}")
        else:
            active_count += 1
            body_lines.append(entry.line)

    all_lines = header_lines + body_lines
    return all_lines, active_count, commented_count


def write_requirements_file(
    output_dir: str,
    req_filename: str,
    entries: List[PackageEntry],
    py_ver_hint: str = "",
    cuda_tag: str = "",
) -> Tuple[str, int, int]:
    """Write requirements file and return (output_path, active_count, commented_count)."""
    output_path = os.path.join(output_dir, req_filename)
    all_lines, active_count, commented_count = build_requirements_lines(
        entries=entries,
        py_ver_hint=py_ver_hint,
        cuda_tag=cuda_tag,
    )
    os.makedirs(output_dir, exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as f:
        f.write("\n".join(all_lines) + ("\n" if all_lines else ""))
    return output_path, active_count, commented_count


def generate_bat_installer(
    output_dir: str,
    req_filename: str,
    py_ver_hint: str = "",
    has_gpu: bool = False,
    mirror_key: str = DEFAULT_MIRROR_KEY,
) -> str:
    """Generate a high-compatibility Windows one-click pip install batch script (CRLF)."""
    bat_filename = (
        req_filename.replace("requirements.txt", "一键安装全部依赖.bat")
        if req_filename != "requirements.txt"
        else "一键安装全部依赖.bat"
    )
    bat_path = os.path.join(output_dir, bat_filename)

    ver_tip = (
        f"原环境 Python 版本为 {py_ver_hint}，建议确保当前环境版本一致以避免编译报错。"
        if py_ver_hint
        else "请确保当前 Python 版本与原项目要求一致。"
    )
    gpu_tip = "（包含 PyTorch GPU 版，体积较大请耐心等待）" if has_gpu else ""

    mirror_label, index_url, trusted_host = PIP_MIRRORS.get(
        mirror_key, PIP_MIRRORS[DEFAULT_MIRROR_KEY]
    )
    mirror_args = (
        f" -i {index_url} --trusted-host {trusted_host}"
        if index_url and trusted_host
        else (f" -i {index_url}" if index_url else "")
    )

    bat_content = f"""@echo off
chcp 65001 >nul
cd /d "%~dp0"
title Python 依赖一键安装脚本

echo ========================================================
echo   Python 依赖一键自动安装工具
echo   {ver_tip}
echo   当前配置下载源: {mirror_label}
echo ========================================================
echo.

set "PY_EXE="
if exist ".\\python\\python.exe" (
    set "PY_EXE=.\\python\\python.exe"
) else if exist ".\\venv\\Scripts\\python.exe" (
    set "PY_EXE=.\\venv\\Scripts\\python.exe"
) else if exist ".\\.venv\\Scripts\\python.exe" (
    set "PY_EXE=.\\.venv\\Scripts\\python.exe"
) else (
    where python >nul 2>nul
    if %errorlevel%==0 (
        set "PY_EXE=python"
    )
)

if "%PY_EXE%"=="" (
    echo [错误] 未在当前目录或系统环境变量中找到 Python！
    echo 请先安装 Python，或将本脚本与 {req_filename} 放入项目根目录后重试。
    pause
    exit /b 1
)

echo [信息] 使用的 Python 解释器: %PY_EXE%
"%PY_EXE%" --version
echo.

echo [1/2] 正在升级 pip...
"%PY_EXE%" -m pip install --upgrade pip{mirror_args}
echo.

echo [2/2] 正在从 {req_filename} 安装全部依赖{gpu_tip}...
"%PY_EXE%" -m pip install -r "{req_filename}"{mirror_args}

if %errorlevel% neq 0 (
    echo.
    echo [安装失败] 部分依赖下载出错，请检查网络或代理设置后重新双击本脚本继续安装（已下载的包会自动跳过）。
    pause
    exit /b 1
)

echo.
echo ========================================================
echo   [成功] 全部依赖已安装完成！
echo ========================================================
pause
"""
    os.makedirs(output_dir, exist_ok=True)
    with open(bat_path, "w", encoding="utf-8", newline="\r\n") as f:
        f.write(bat_content)
    return bat_path
