#!/usr/bin/env python3
"""为目标目录及其子目录中的必要空文件夹创建 .gitkeep 占位文件（加固版）。

设计要点：
1. 自底向上判定“有效叶子空目录”，只创建保留目录结构所需的最小占位集。
2. 自动识别 Git 仓库并应用 .gitignore 规则；Git 不可用时退回内置默认忽略名单，
   Git 运行中途异常时安全回退并阻止未校验写入。
3. 兼容 Python 3.7+ 与 Windows NTFS 联接点、拖拽盘符、非交互终端与无控制台环境。
4. 全生命周期异常捕获 + 退出前暂停，避免双击运行时闪退或来不及查看反馈。
"""

from __future__ import annotations

import argparse
from dataclasses import dataclass, field
from datetime import datetime
import math
import os
from pathlib import Path
import stat
import subprocess
import sys
import time
import traceback
from typing import Optional

# 内置默认忽略名单
DEFAULT_IGNORE_DIRS = {
    ".git",
    "__pycache__",
    ".venv",
    "venv",
    "node_modules",
    ".idea",
    ".vscode",
}
DEFAULT_IGNORE_FILES = {
    ".DS_Store",
    "Thumbs.db",
    "desktop.ini",
}
_DEFAULT_IGNORE_DIRS_LOWER = {name.lower() for name in DEFAULT_IGNORE_DIRS}
_DEFAULT_IGNORE_FILES_LOWER = {name.lower() for name in DEFAULT_IGNORE_FILES}
_WINDOWS_INVALID_CHARS = set('<>:"|?*')
_WINDOWS_RESERVED_NAMES = {
    "CON",
    "PRN",
    "AUX",
    "NUL",
    *(f"COM{i}" for i in range(1, 10)),
    *(f"LPT{i}" for i in range(1, 10)),
}
_IGNORE_MODES = ("auto", "git", "hybrid", "default")
_REPARSE_POINT_FLAG = getattr(stat, "FILE_ATTRIBUTE_REPARSE_POINT", 0x0400)
_REPARSE_TAG_MOUNT_POINT = getattr(stat, "IO_REPARSE_TAG_MOUNT_POINT", 0xA0000003)
_REPARSE_TAG_SYMLINK = getattr(stat, "IO_REPARSE_TAG_SYMLINK", 0xA000000C)


# ---------------------------------------------------------------------------
# 数据结构
# ---------------------------------------------------------------------------

@dataclass
class Config:
    """脚本运行配置。"""

    root: Path
    placeholder_name: str = ".gitkeep"
    ignore_mode: str = "auto"
    dry_run: bool = False
    verbose: bool = False
    log_file: Optional[Path] = None
    pause: bool = True
    git_timeout: float = 15.0
    startup_warnings: list[str] = field(default_factory=list)


@dataclass
class ErrorRecord:
    """单条异常记录（缓存路径类型，渲染阶段不再二次访问磁盘）。"""

    path: Path
    message: str
    is_dir: bool = False


@dataclass
class RunReport:
    """单次运行的统计数据与修改记录。"""

    root: Path
    placeholder_name: str
    ignore_mode: str
    use_git: bool
    rule_status: str
    dry_run: bool
    started_at: datetime
    cwd: Optional[Path] = None
    elapsed_sec: float = 0.0
    scanned_dirs: int = 0
    created: list[Path] = field(default_factory=list)
    already_exists: list[Path] = field(default_factory=list)
    skipped_ignored: list[Path] = field(default_factory=list)
    ignored_dirs: list[Path] = field(default_factory=list)
    nested_repos: list[Path] = field(default_factory=list)
    existing_placeholder_dirs: list[Path] = field(default_factory=list)
    other_preserved_dirs: list[Path] = field(default_factory=list)
    junk_only_dirs: list[Path] = field(default_factory=list)
    errors: list[ErrorRecord] = field(default_factory=list)
    warnings: list[str] = field(default_factory=list)


# ---------------------------------------------------------------------------
# 控制台与路径辅助
# ---------------------------------------------------------------------------

def configure_console() -> None:
    """保留控制台原有编码，仅将无法编码的字符替换为占位符，防止输出崩溃。"""
    for stream in (sys.stdout, sys.stderr):
        if stream is None:
            continue
        reconfigure = getattr(stream, "reconfigure", None)
        if callable(reconfigure):
            try:
                reconfigure(errors="replace")
            except (OSError, ValueError):
                pass


def pause_before_exit(prompt: str = "\n按回车键退出...") -> None:
    """在交互式终端中等待用户确认后退出，防止结果一闪而过。"""
    stdin = sys.stdin
    if stdin is None:
        return
    try:
        if not stdin.isatty():
            return
        if sys.stdout is not None:
            sys.stdout.flush()
        if sys.stderr is not None:
            sys.stderr.flush()
        input(prompt)
    except (AttributeError, EOFError, KeyboardInterrupt, OSError):
        pass


def get_default_root() -> Path:
    """获取默认目标目录（兼容普通脚本与打包后的可执行文件）。"""
    if getattr(sys, "frozen", False):
        return Path(sys.executable).resolve().parent
    return Path(__file__).resolve().parent


def safe_getcwd() -> Optional[Path]:
    """安全获取当前工作目录。"""
    try:
        return Path.cwd().resolve()
    except OSError:
        return None


def is_git_dir_name(name: str) -> bool:
    return name.lower() == ".git" if os.name == "nt" else name == ".git"


def is_default_ignore_dir(name: str) -> bool:
    if os.name == "nt":
        return name.lower() in _DEFAULT_IGNORE_DIRS_LOWER
    return name in DEFAULT_IGNORE_DIRS


def is_default_ignore_file(name: str) -> bool:
    if os.name == "nt":
        return name.lower() in _DEFAULT_IGNORE_FILES_LOWER
    return name in DEFAULT_IGNORE_FILES


def inspect_entry(entry_path: Path) -> tuple[bool, bool]:
    """单次 lstat 返回 (是否为符号链接/目录联接, 是否为常规目录)。

    在 Windows 上通过重解析点标签识别 Junction 与 Symlink，降低误判
    OneDrive 按需文件等云占位符的风险，并兼容 Python 3.7–3.11。
    """
    st = os.lstat(entry_path)
    mode = st.st_mode
    if stat.S_ISLNK(mode):
        return True, False

    is_reparse_link = False
    if os.name == "nt":
        attrs = getattr(st, "st_file_attributes", 0)
        if attrs & _REPARSE_POINT_FLAG:
            reparse_tag = getattr(st, "st_reparse_tag", 0)
            if reparse_tag in (_REPARSE_TAG_MOUNT_POINT, _REPARSE_TAG_SYMLINK):
                is_reparse_link = True
            elif reparse_tag == 0:
                isjunction_fn = getattr(os.path, "isjunction", None)
                if callable(isjunction_fn):
                    try:
                        is_reparse_link = bool(isjunction_fn(entry_path))
                    except OSError:
                        is_reparse_link = bool(stat.S_ISDIR(mode))
                elif stat.S_ISDIR(mode):
                    is_reparse_link = True

    if is_reparse_link:
        return True, False
    return False, stat.S_ISDIR(mode)


def format_rel(path: Path, root: Path, is_dir: bool = False) -> str:
    """格式化为相对 POSIX 路径，目录末尾补斜杠。"""
    try:
        rel = path.relative_to(root).as_posix()
    except ValueError:
        rel = str(path)
    if rel == ".":
        return "./"
    return f"{rel}/" if is_dir else rel


def normalize_raw_path(raw: str) -> tuple[str, Optional[str]]:
    """修复 Windows 拖拽盘符根目录（如 D:\\）时末尾反斜杠转义引号导致的路径损坏。"""
    warning: Optional[str] = None
    cleaned = raw.strip()
    if os.name == "nt" and cleaned.endswith('"'):
        try:
            exists_as_is = Path(cleaned).exists()
        except OSError:
            exists_as_is = False
        if not exists_as_is:
            stripped = cleaned[:-1]
            if (
                len(stripped) == 2
                and stripped[0].isalpha()
                and stripped[1] == ":"
            ):
                stripped += "\\"
            cleaned = stripped
            warning = (
                "检测到命令行路径可能因末尾反斜杠转义引号受损，"
                f"已按 {cleaned!r} 尝试解析。"
            )
    return cleaned, warning


# ---------------------------------------------------------------------------
# Git 忽略规则封装
# ---------------------------------------------------------------------------

class GitIgnoreHelper:
    """封装 Git 仓库检测与批量 check-ignore 查询，支持超时与安全回退。"""

    def __init__(
        self,
        root: Path,
        warnings: list[str],
        mode: str = "auto",
        timeout_sec: float = 15.0,
    ) -> None:
        self.root = root
        self.warnings = warnings
        self.mode = mode
        self.timeout_sec = timeout_sec
        self.active = False
        self.runtime_failed = False
        self.status_note = "内置默认忽略名单"
        self._env = self._build_env()
        self._detect()

    @staticmethod
    def _build_env() -> dict[str, str]:
        env = os.environ.copy()
        env["GIT_TERMINAL_PROMPT"] = "0"
        env["GIT_OPTIONAL_LOCKS"] = "0"
        env["LC_MESSAGES"] = "C"
        return env

    def _run_git(
        self,
        args: list[str],
        cwd: Path,
        input_bytes: Optional[bytes] = None,
    ) -> subprocess.CompletedProcess:
        cmd = [
            "git",
            "-c",
            "core.fsmonitor=false",
            "-c",
            "core.quotepath=false",
            *args,
        ]
        kwargs: dict[str, object] = {
            "cwd": cwd,
            "stdout": subprocess.PIPE,
            "stderr": subprocess.PIPE,
            "check": False,
            "timeout": self.timeout_sec,
            "env": self._env,
        }
        if input_bytes is not None:
            kwargs["input"] = input_bytes
        else:
            kwargs["stdin"] = subprocess.DEVNULL
        if os.name == "nt":
            kwargs["creationflags"] = getattr(subprocess, "CREATE_NO_WINDOW", 0)
        return subprocess.run(cmd, **kwargs)  # type: ignore[arg-type]

    def _handle_detect_failure(self, note: str, warn_msg: Optional[str] = None) -> None:
        if self.mode == "git":
            self.runtime_failed = True
            self.status_note = f"{note}（--ignore-mode git 下已终止写入）"
        else:
            self.status_note = f"{note}（使用内置默认忽略名单）"
        if warn_msg:
            self.warnings.append(warn_msg)

    def _detect(self) -> None:
        if self.mode == "default":
            self.status_note = "内置默认忽略名单（由 --ignore-mode default 指定）"
            return

        try:
            result = self._run_git(
                ["rev-parse", "--is-inside-work-tree"],
                cwd=self.root,
            )
        except FileNotFoundError:
            warn = (
                "未检测到 git 命令，无法按 .gitignore 校验。"
                if self.mode == "git"
                else None
            )
            self._handle_detect_failure("未检测到 git 命令", warn)
            return
        except (OSError, subprocess.SubprocessError) as exc:
            self._handle_detect_failure(
                "调用 git 失败",
                f"调用 git 检测仓库状态失败：{exc}",
            )
            return

        if result.returncode == 0 and result.stdout.strip().lower() == b"true":
            self.active = True
            if self.mode == "hybrid":
                self.status_note = "Git 仓库（.gitignore + 内置默认忽略规则）"
            else:
                self.status_note = "Git 仓库（已结合 .gitignore 规则）"
            self._check_root_ignored()
            return

        err_msg = result.stderr.decode("utf-8", errors="replace").strip()
        err_low = err_msg.lower()
        if "dubious ownership" in err_low or "safe.directory" in err_low:
            self._handle_detect_failure(
                "Git 提示仓库所有权受限",
                "检测到 Git dubious ownership 限制；如需按 .gitignore 判定，"
                f'可执行：git config --global --add safe.directory "{self.root.as_posix()}"',
            )
            return

        warn = (
            "当前目录不是有效 Git 仓库，且已指定 --ignore-mode git。"
            if self.mode == "git"
            else None
        )
        self._handle_detect_failure("非 Git 仓库", warn)

    def _check_root_ignored(self) -> None:
        """若目标目录本身是仓库子目录且被上级 .gitignore 覆盖，发出明显提醒。"""
        try:
            top_res = self._run_git(
                ["rev-parse", "--show-toplevel"],
                cwd=self.root,
            )
        except (OSError, subprocess.SubprocessError):
            return
        if top_res.returncode != 0 or not top_res.stdout:
            return

        top_str = top_res.stdout.decode("utf-8", errors="surrogateescape").strip()
        if not top_str:
            return
        try:
            toplevel = Path(top_str).resolve()
            rel_root = self.root.relative_to(toplevel)
        except (OSError, ValueError):
            return

        if rel_root == Path("."):
            return

        payload = (rel_root.as_posix() + "/").encode(
            "utf-8", errors="surrogateescape"
        ) + b"\x00"
        try:
            ignore_res = self._run_git(
                ["check-ignore", "-q", "--stdin", "-z"],
                cwd=toplevel,
                input_bytes=payload,
            )
        except (OSError, subprocess.SubprocessError):
            return
        if ignore_res.returncode == 0:
            self.warnings.append(
                f"目标目录本身（{rel_root.as_posix()}/）已被上级 .gitignore 规则覆盖，"
                "其内部新增占位文件通常也会被跳过。"
            )

    def get_ignored(
        self,
        rel_paths: list[str],
        chunk_size: int = 1000,
    ) -> tuple[set[str], bool]:
        """批量返回 (被 Git 忽略的相对路径集合, 本次查询是否成功)。"""
        ignored: set[str] = set()
        if not self.active:
            return ignored, not self.runtime_failed
        if not rel_paths:
            return ignored, True

        for i in range(0, len(rel_paths), chunk_size):
            chunk = rel_paths[i : i + chunk_size]
            payload = (
                b"\x00".join(
                    p.encode("utf-8", errors="surrogateescape") for p in chunk
                )
                + b"\x00"
            )
            try:
                result = self._run_git(
                    ["check-ignore", "--stdin", "-z"],
                    cwd=self.root,
                    input_bytes=payload,
                )
            except (OSError, subprocess.SubprocessError) as exc:
                self._trip_runtime_failure(f"执行 git check-ignore 失败：{exc}")
                return ignored, False

            if result.returncode in (0, 1):
                if result.stdout:
                    for raw in result.stdout.split(b"\x00"):
                        if raw:
                            decoded = raw.decode(
                                "utf-8", errors="surrogateescape"
                            ).rstrip("/")
                            ignored.add(decoded)
            else:
                err_msg = result.stderr.decode("utf-8", errors="replace").strip()
                detail = f"：{err_msg}" if err_msg else ""
                self._trip_runtime_failure(
                    f"git check-ignore 返回异常状态码 {result.returncode}{detail}"
                )
                return ignored, False

        return ignored, True

    def _trip_runtime_failure(self, message: str) -> None:
        self.runtime_failed = True
        self.active = False
        if self.mode == "git":
            self.status_note = "Git 校验异常中断（已停止未校验写入）"
        else:
            self.status_note = (
                "Git 校验异常中断（扫描已回退默认忽略名单，已跳过未校验写入）"
            )
        self.warnings.append(message)


# ---------------------------------------------------------------------------
# 核心扫描与创建器
# ---------------------------------------------------------------------------

class GitKeepScanner:
    """自上而下按层扫描目录，再自底向上仅在必要空目录创建占位文件。"""

    def __init__(
        self,
        root: Path,
        placeholder_name: str = ".gitkeep",
        ignore_mode: str = "auto",
        dry_run: bool = False,
        git_timeout: float = 15.0,
        startup_warnings: Optional[list[str]] = None,
        cwd: Optional[Path] = None,
    ) -> None:
        self.root = root
        self.placeholder_name = placeholder_name
        self.ignore_mode = ignore_mode
        self.dry_run = dry_run
        self.git_timeout = git_timeout
        self.startup_warnings = list(startup_warnings) if startup_warnings else []
        self.cwd = cwd

    def scan(self) -> RunReport:
        started_at = datetime.now()
        start_perf = time.perf_counter()

        warnings = list(self.startup_warnings)
        git_helper = GitIgnoreHelper(
            self.root,
            warnings,
            mode=self.ignore_mode,
            timeout_sec=self.git_timeout,
        )

        report = RunReport(
            root=self.root,
            placeholder_name=self.placeholder_name,
            ignore_mode=self.ignore_mode,
            use_git=git_helper.active,
            rule_status=git_helper.status_note,
            dry_run=self.dry_run,
            started_at=started_at,
            cwd=self.cwd,
            warnings=warnings,
        )

        if self.ignore_mode == "git" and git_helper.runtime_failed:
            report.errors.append(
                ErrorRecord(
                    self.root,
                    "已指定 --ignore-mode git，但 Git 环境不可用，已中止操作。",
                    is_dir=True,
                )
            )
            report.elapsed_sec = time.perf_counter() - start_perf
            return report

        visited_dir_ids: set[tuple[int, int]] = set()
        try:
            root_st = os.stat(self.root)
            if root_st.st_ino != 0:
                visited_dir_ids.add((root_st.st_dev, root_st.st_ino))
        except OSError as exc:
            report.errors.append(
                ErrorRecord(self.root, f"无法读取目标根目录状态：{exc}", is_dir=True)
            )
            report.elapsed_sec = time.perf_counter() - start_perf
            return report

        levels: list[list[Path]] = []
        has_direct_entry: dict[Path, bool] = {}
        direct_non_junk: dict[Path, bool] = {}
        direct_junk_seen: dict[Path, bool] = {}
        child_dirs_map: dict[Path, list[Path]] = {}
        dirs_with_placeholder: set[Path] = set()
        read_error_dirs: set[Path] = set()

        current_level: list[Path] = [self.root]

        # 阶段一：BFS 按层遍历并批量过滤忽略项
        while current_level:
            levels.append(current_level)
            level_entries: list[tuple[Path, Path, str, bool, str]] = []
            use_default_filter = (
                (not git_helper.active) or (self.ignore_mode == "hybrid")
            )

            for parent in current_level:
                has_direct_entry[parent] = False
                direct_non_junk[parent] = False
                direct_junk_seen[parent] = False
                child_dirs_map[parent] = []

                try:
                    with os.scandir(parent) as it:
                        raw_entries = list(it)
                except OSError as exc:
                    read_error_dirs.add(parent)
                    report.errors.append(
                        ErrorRecord(parent, f"无法读取目录：{exc}", is_dir=True)
                    )
                    has_direct_entry[parent] = True
                    direct_non_junk[parent] = True
                    continue

                for dir_entry in raw_entries:
                    name = dir_entry.name
                    if is_git_dir_name(name):
                        continue

                    entry_path = Path(dir_entry.path)
                    try:
                        _is_link, is_regular_dir = inspect_entry(entry_path)
                    except OSError as exc:
                        report.errors.append(
                            ErrorRecord(
                                entry_path,
                                f"无法读取属性：{exc}",
                                is_dir=False,
                            )
                        )
                        has_direct_entry[parent] = True
                        direct_non_junk[parent] = True
                        continue

                    if use_default_filter:
                        if is_regular_dir and is_default_ignore_dir(name):
                            report.ignored_dirs.append(entry_path)
                            continue
                        if (not is_regular_dir) and is_default_ignore_file(name):
                            continue

                    rel = entry_path.relative_to(self.root).as_posix()
                    if is_regular_dir:
                        rel += "/"
                    level_entries.append((parent, entry_path, name, is_regular_dir, rel))

            ignored_set, git_ok = git_helper.get_ignored(
                [item[4] for item in level_entries]
            )

            next_level: list[Path] = []
            for parent, entry_path, name, is_regular_dir, rel in level_entries:
                if rel.rstrip("/") in ignored_set:
                    if is_regular_dir:
                        report.ignored_dirs.append(entry_path)
                    continue

                if not git_ok and self.ignore_mode != "git":
                    # Git 中途异常时对当前层立即启用默认忽略名单，避免误钻大型依赖目录
                    if is_regular_dir and is_default_ignore_dir(name):
                        report.ignored_dirs.append(entry_path)
                        continue
                    if (not is_regular_dir) and is_default_ignore_file(name):
                        continue

                if is_regular_dir:
                    git_marker = entry_path / ".git"
                    try:
                        os.lstat(git_marker)
                        is_nested_repo = True
                    except (FileNotFoundError, NotADirectoryError):
                        is_nested_repo = False
                    except OSError as exc:
                        report.errors.append(
                            ErrorRecord(
                                entry_path,
                                f"无法检查子目录 .git：{exc}",
                                is_dir=True,
                            )
                        )
                        has_direct_entry[parent] = True
                        direct_non_junk[parent] = True
                        continue

                    if is_nested_repo:
                        report.nested_repos.append(entry_path)
                        has_direct_entry[parent] = True
                        direct_non_junk[parent] = True
                        continue

                    try:
                        st = os.stat(entry_path)
                    except OSError as exc:
                        report.errors.append(
                            ErrorRecord(
                                entry_path,
                                f"无法读取目录状态：{exc}",
                                is_dir=True,
                            )
                        )
                        has_direct_entry[parent] = True
                        direct_non_junk[parent] = True
                        continue

                    if st.st_ino != 0:
                        dir_id = (st.st_dev, st.st_ino)
                        if dir_id in visited_dir_ids:
                            report.warnings.append(
                                "检测到重复或循环目录引用，已跳过："
                                f"{format_rel(entry_path, self.root, is_dir=True)}"
                            )
                            has_direct_entry[parent] = True
                            direct_non_junk[parent] = True
                            continue
                        visited_dir_ids.add(dir_id)

                    child_dirs_map[parent].append(entry_path)
                    next_level.append(entry_path)
                else:
                    has_direct_entry[parent] = True
                    if name == self.placeholder_name and parent != self.root:
                        dirs_with_placeholder.add(parent)
                        direct_non_junk[parent] = True
                    elif is_default_ignore_file(name):
                        direct_junk_seen[parent] = True
                    else:
                        direct_non_junk[parent] = True

            current_level = next_level

        # 阶段二：自底向上判定并创建最小必要占位文件
        preserved: dict[Path, bool] = {}

        for level in reversed(levels):
            candidates: list[tuple[Path, Path, str]] = []
            for directory in level:
                if directory == self.root:
                    preserved[directory] = True
                    continue

                report.scanned_dirs += 1

                if directory in read_error_dirs:
                    preserved[directory] = True
                    continue

                has_kept_child = any(
                    preserved.get(child, False)
                    for child in child_dirs_map[directory]
                )
                if directory in dirs_with_placeholder:
                    report.existing_placeholder_dirs.append(directory)
                    preserved[directory] = True
                elif has_direct_entry[directory] or has_kept_child:
                    report.other_preserved_dirs.append(directory)
                    preserved[directory] = True
                    if (
                        not has_kept_child
                        and direct_junk_seen[directory]
                        and not direct_non_junk[directory]
                    ):
                        report.junk_only_dirs.append(directory)
                else:
                    target = directory / self.placeholder_name
                    rel = target.relative_to(self.root).as_posix()
                    candidates.append((directory, target, rel))

            if not candidates:
                continue

            if git_helper.runtime_failed:
                for directory, target, _rel in candidates:
                    report.errors.append(
                        ErrorRecord(
                            target,
                            "Git 忽略规则校验中断，为防止误建已跳过创建",
                            is_dir=False,
                        )
                    )
                    preserved[directory] = True
                continue

            ignored_targets, git_ok = git_helper.get_ignored([c[2] for c in candidates])

            for directory, target, rel in candidates:
                if rel in ignored_targets:
                    report.skipped_ignored.append(target)
                    preserved[directory] = False
                    continue

                if not git_ok:
                    report.errors.append(
                        ErrorRecord(
                            target,
                            "Git 忽略规则校验失败，为防止误建已跳过创建",
                            is_dir=False,
                        )
                    )
                    preserved[directory] = True
                    continue

                if self.dry_run:
                    report.created.append(target)
                    preserved[directory] = True
                    continue

                try:
                    # 独占创建模式，避免误覆写已有文件
                    with target.open("xb"):
                        pass
                    report.created.append(target)
                    preserved[directory] = True
                except FileExistsError:
                    report.already_exists.append(target)
                    preserved[directory] = True
                except OSError as exc:
                    report.errors.append(
                        ErrorRecord(target, f"创建失败：{exc}", is_dir=False)
                    )
                    preserved[directory] = False

        if self.ignore_mode == "auto" and report.junk_only_dirs:
            report.warnings.append(
                f"发现 {len(report.junk_only_dirs)} 个目录仅含系统垃圾文件"
                "（如 .DS_Store / Thumbs.db / desktop.ini）且未被 .gitignore 忽略；"
                "如需一并忽略这些文件，可使用 --ignore-mode hybrid 重新运行。"
            )

        # 回写最终检测状态（可能在中途发生了异常回退）
        report.rule_status = git_helper.status_note
        report.elapsed_sec = time.perf_counter() - start_perf
        return report


# ---------------------------------------------------------------------------
# 报告渲染与日志落盘
# ---------------------------------------------------------------------------

class ReportRenderer:
    """生成终端反馈报告和修改记录，并支持追加写入日志文件。"""

    @staticmethod
    def render(report: RunReport, verbose: bool = False) -> str:
        sep = "=" * 60
        sub_sep = "-" * 60
        mode_label = (
            "预览模式（未修改磁盘）"
            if report.dry_run
            else "正式写入（已应用修改）"
        )
        create_label = "将新增占位文件" if report.dry_run else "新增占位文件"
        create_prefix = "[~] 预览新增" if report.dry_run else "[+] 新建"

        lines: list[str] = [
            sep,
            "运行反馈与修改记录",
            sep,
            f"执行时间：{report.started_at.strftime('%Y-%m-%d %H:%M:%S')}",
            f"运行模式：{mode_label}",
            f"目标目录：{report.root}",
        ]
        if report.cwd is not None and report.cwd != report.root:
            lines.append(f"当前目录：{report.cwd}（与目标目录不同）")

        lines.extend(
            [
                f"忽略模式：{report.ignore_mode}",
                f"检测规则：{report.rule_status}",
                f"占位文件：{report.placeholder_name}",
                f"执行耗时：{report.elapsed_sec:.3f} 秒",
                sub_sep,
                "统计汇总：",
                f"  扫描子目录数      ：{report.scanned_dirs}",
                f"  [+] {create_label}  ：{len(report.created)}",
                f"  [=] 已有占位文件  ：{len(report.existing_placeholder_dirs)}",
                f"  [=] 其他无需处理  ：{len(report.other_preserved_dirs)}",
            ]
        )

        if report.already_exists:
            lines.append(f"  [=] 并发已存在    ：{len(report.already_exists)}")
        if report.junk_only_dirs:
            lines.append(f"  [!] 仅含系统文件  ：{len(report.junk_only_dirs)}")

        lines.extend(
            [
                f"  [!] 忽略跳过目录  ：{len(report.ignored_dirs)}",
                f"  [!] 嵌套 Git 仓库 ：{len(report.nested_repos)}",
                f"  [!] 被规则覆盖未建：{len(report.skipped_ignored)}",
                f"  [X] 异常/错误数   ：{len(report.errors)}",
            ]
        )

        lines.append(sub_sep)
        lines.append("修改记录明细：")
        if report.created:
            for path in sorted(report.created):
                lines.append(f"  {create_prefix}：{format_rel(path, report.root)}")
        else:
            lines.append(
                "  （本次未产生任何新增文件；所有必要目录已可被追踪，或已被规则/异常跳过）"
            )

        for path in sorted(report.already_exists):
            lines.append(
                f"  [=] 跳过（执行期间已存在）：{format_rel(path, report.root)}"
            )

        if report.skipped_ignored:
            lines.append("")
            lines.append(
                f"规则跳过明细（{report.placeholder_name} 本身被 .gitignore 覆盖）："
            )
            for path in sorted(report.skipped_ignored):
                lines.append(f"  [!] 跳过：{format_rel(path, report.root)}")
            lines.append(
                "      提示：若被忽略的是“目录/*”，可在 .gitignore 中添加 "
                f"!路径/{report.placeholder_name}；若整个目录被忽略，单加该放行规则通常不会生效。"
            )

        if report.warnings:
            lines.append("")
            lines.append("警告信息：")
            for msg in report.warnings:
                lines.append(f"  [!] {msg}")

        if report.errors:
            lines.append("")
            lines.append("异常/错误明细：")
            for err in report.errors:
                rel = format_rel(err.path, report.root, is_dir=err.is_dir)
                lines.append(f"  [X] {rel} -> {err.message}")

        if verbose:
            lines.append("")
            lines.append("详细扫描记录（--verbose）：")
            if report.existing_placeholder_dirs:
                lines.append(f"  已存在 {report.placeholder_name} 的目录：")
                for path in sorted(report.existing_placeholder_dirs):
                    lines.append(
                        f"    [=] {format_rel(path, report.root, is_dir=True)}"
                    )
            if report.junk_only_dirs:
                lines.append("  仅含系统垃圾文件（未忽略）的目录：")
                for path in sorted(report.junk_only_dirs):
                    lines.append(
                        f"    [!] {format_rel(path, report.root, is_dir=True)}"
                    )
            if report.ignored_dirs:
                lines.append("  被忽略未进入的目录：")
                for path in sorted(report.ignored_dirs):
                    lines.append(
                        f"    [!] {format_rel(path, report.root, is_dir=True)}"
                    )
            if report.nested_repos:
                lines.append("  已跳过的嵌套 Git 仓库：")
                for path in sorted(report.nested_repos):
                    lines.append(
                        f"    [!] {format_rel(path, report.root, is_dir=True)}"
                    )
            if report.other_preserved_dirs:
                lines.append("  无需创建占位文件的目录（已有非忽略文件或保留子目录）：")
                for path in sorted(report.other_preserved_dirs):
                    lines.append(
                        f"    [=] {format_rel(path, report.root, is_dir=True)}"
                    )

        lines.append(sub_sep)
        lines.append("后续建议：")
        if report.errors:
            lines.append("  存在读写或 Git 校验异常，请检查上方 [X] 与警告信息后重试。")
        elif report.dry_run and report.created:
            lines.append(
                "  当前为预览模式，未改动磁盘；确认明细无误后去掉 --dry-run 重新运行即可。"
            )
        elif report.created and report.use_git:
            lines.append(
                "  运行 git status 查看变更，确认无误后执行 git add 与 git commit 提交。"
            )
        else:
            lines.append("  无需执行额外提交操作。")

        lines.append(sep)
        return "\n".join(lines)

    @staticmethod
    def append_to_file(log_path: Path, content: str) -> None:
        log_path.parent.mkdir(parents=True, exist_ok=True)
        with log_path.open("a", encoding="utf-8") as f:
            f.write(content + "\n\n")


# ---------------------------------------------------------------------------
# 参数解析与生命周期入口
# ---------------------------------------------------------------------------

def validate_filename(name: str) -> Optional[str]:
    if (
        not name
        or "/" in name
        or "\\" in name
        or "\x00" in name
        or name in (".", "..")
    ):
        return f"非法的占位文件名：{name!r}（不能包含路径分隔符或为 . / ..）"
    if os.name == "nt":
        if any(ch in _WINDOWS_INVALID_CHARS for ch in name) or name.endswith(
            (" ", ".")
        ):
            return f"非法的占位文件名（Windows 限制）：{name!r}"
        if name.split(".", 1)[0].upper() in _WINDOWS_RESERVED_NAMES:
            return f"非法的占位文件名（Windows 保留设备名）：{name!r}"
    return None


def build_config(argv: list[str]) -> tuple[Config, Optional[Path]]:
    parser = argparse.ArgumentParser(
        description="仅在保留目录结构所必需的空文件夹中创建 .gitkeep 文件，并输出反馈与修改记录。"
    )
    parser.add_argument(
        "target_dir",
        nargs="?",
        default=None,
        help="可选位置参数：目标根目录（支持直接将文件夹拖拽到脚本上）。",
    )
    parser.add_argument(
        "--dir",
        type=str,
        default=None,
        help="指定目标根目录（默认：脚本所在目录）。",
    )
    parser.add_argument(
        "--cwd",
        action="store_true",
        help="将终端当前工作目录作为目标根目录。",
    )
    parser.add_argument(
        "--filename",
        type=str,
        default=".gitkeep",
        help="占位文件名（默认：.gitkeep）。",
    )
    parser.add_argument(
        "--ignore-mode",
        choices=_IGNORE_MODES,
        default="auto",
        help=(
            "忽略规则模式：auto（默认，Git 优先并在不可用时回退默认名单）、"
            "hybrid（Git 与默认忽略名单同时生效）、git（强制使用 Git 规则）、"
            "default（仅使用内置默认忽略名单）。"
        ),
    )
    parser.add_argument(
        "--git-timeout",
        type=float,
        default=15.0,
        help="单次 git 命令超时秒数（默认：15）。",
    )
    parser.add_argument(
        "--dry-run",
        action="store_true",
        help="仅预览将要创建的文件与统计反馈，不实际写入磁盘。",
    )
    parser.add_argument(
        "--verbose",
        action="store_true",
        help="额外输出已有占位文件、已忽略目录、仅含系统文件目录等详细扫描记录。",
    )
    parser.add_argument(
        "--log-file",
        type=str,
        default=None,
        help="可选：将本次反馈和修改记录追加保存到指定日志文件（UTF-8 编码）。",
    )
    parser.add_argument(
        "--no-pause",
        action="store_true",
        help="运行结束后不等待回车确认直接退出（适用于脚本串联或自动化任务）。",
    )

    args = parser.parse_args(argv)

    specified_count = (
        int(args.target_dir is not None)
        + int(args.dir is not None)
        + int(bool(args.cwd))
    )
    if specified_count > 1:
        parser.error("请不要同时指定位置参数目录、--dir 和 --cwd。")

    filename_err = validate_filename(args.filename)
    if filename_err:
        parser.error(filename_err)

    if not math.isfinite(args.git_timeout) or args.git_timeout <= 0:
        parser.error("--git-timeout 必须是大于 0 的有限数值。")

    cwd = safe_getcwd()
    startup_warnings: list[str] = []

    raw_dir = args.dir if args.dir is not None else args.target_dir
    if args.cwd:
        if cwd is None:
            print("[X] 错误：无法获取当前工作目录。", file=sys.stderr)
            raise SystemExit(1)
        root = cwd
    elif raw_dir is not None:
        cleaned_dir, warn = normalize_raw_path(raw_dir)
        if warn:
            startup_warnings.append(warn)
        if not cleaned_dir:
            print("[X] 错误：目标目录参数不能为空。", file=sys.stderr)
            raise SystemExit(1)
        try:
            root = Path(cleaned_dir).expanduser().resolve()
        except OSError as exc:
            print(f"[X] 错误：无法解析目标目录 {cleaned_dir!r}：{exc}", file=sys.stderr)
            raise SystemExit(1)
    else:
        root = get_default_root()
        if cwd is not None and cwd != root:
            startup_warnings.append(
                f"未指定目录参数，默认扫描脚本所在目录（{root}），"
                f"而非当前终端目录（{cwd}）；如需扫描当前目录请加 --cwd。"
            )

    try:
        is_valid_dir = root.is_dir()
    except OSError as exc:
        print(f"[X] 错误：无法访问目录 {root}：{exc}", file=sys.stderr)
        raise SystemExit(1)

    if not is_valid_dir:
        print(f"[X] 错误：目录不存在或不是文件夹 -> {root}", file=sys.stderr)
        if os.name == "nt" and raw_dir is not None and '"' in raw_dir:
            print(
                "    提示：Windows 命令行下末尾带 \\\" 会触发引号转义；"
                "请去掉末尾反斜杠或改用 D:/ 这类正斜杠写法。",
                file=sys.stderr,
            )
        raise SystemExit(1)

    log_file: Optional[Path] = None
    if args.log_file is not None:
        cleaned_log, log_warn = normalize_raw_path(args.log_file)
        if log_warn:
            startup_warnings.append(log_warn)
        if not cleaned_log:
            parser.error("--log-file 不能为空。")
        log_file = Path(cleaned_log).expanduser().resolve()

    config = Config(
        root=root,
        placeholder_name=args.filename,
        ignore_mode=args.ignore_mode,
        dry_run=args.dry_run,
        verbose=args.verbose,
        log_file=log_file,
        pause=not args.no_pause,
        git_timeout=args.git_timeout,
        startup_warnings=startup_warnings,
    )
    return config, cwd


def main() -> int:
    configure_console()
    should_pause = not any(
        arg in ("--no-pause", "-h", "--help") for arg in sys.argv[1:]
    )
    exit_code = 0

    try:
        config, cwd = build_config(sys.argv[1:])
        should_pause = config.pause

        scanner = GitKeepScanner(
            root=config.root,
            placeholder_name=config.placeholder_name,
            ignore_mode=config.ignore_mode,
            dry_run=config.dry_run,
            git_timeout=config.git_timeout,
            startup_warnings=config.startup_warnings,
            cwd=cwd,
        )
        report = scanner.scan()
        report_text = ReportRenderer.render(report, verbose=config.verbose)
        print(report_text)

        if config.log_file is not None:
            try:
                ReportRenderer.append_to_file(config.log_file, report_text)
                print(f"[记录已保存] 已追加写入日志文件：{config.log_file}")
            except OSError as exc:
                print(
                    f"[X] 无法写入日志文件 {config.log_file}：{exc}",
                    file=sys.stderr,
                )
                exit_code = 1

        if report.errors:
            exit_code = 1

    except SystemExit as exc:
        if isinstance(exc.code, int):
            exit_code = exc.code
        else:
            exit_code = 1 if exc.code else 0
    except KeyboardInterrupt:
        print("\n[!] 用户已中断执行。", file=sys.stderr)
        exit_code = 130
    except Exception:
        print("\n" + "=" * 60, file=sys.stderr)
        print("[X] 脚本运行期间发生未预期错误：", file=sys.stderr)
        print(traceback.format_exc().rstrip(), file=sys.stderr)
        print("=" * 60, file=sys.stderr)
        exit_code = 1
    finally:
        if should_pause:
            pause_before_exit()

    return exit_code


if __name__ == "__main__":
    sys.exit(main())