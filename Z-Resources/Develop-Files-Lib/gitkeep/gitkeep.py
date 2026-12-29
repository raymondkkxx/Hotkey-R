#!/usr/bin/env python3
"""为目标目录及其子目录中的必要空文件夹创建 .gitkeep 占位文件（纯本地版，不检查 Git）。

设计要点：
1. 完全不调用 git 命令，也不读取任何 .gitignore 规则。
2. 自底向上判定“有效叶子空目录”，只创建保留目录结构所需的最小占位集。
3. 使用内置默认忽略名单跳过 .git、__pycache__、node_modules 等目录及系统垃圾文件。
4. 兼容 Python 3.7+ 与 Windows NTFS 联接点、拖拽盘符、非交互终端与无控制台环境。
5. 全生命周期异常捕获 + 退出前暂停，避免双击运行时闪退或来不及查看反馈。
"""

from __future__ import annotations

import argparse
from dataclasses import dataclass, field
from datetime import datetime
import os
from pathlib import Path
import stat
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
    dry_run: bool = False
    verbose: bool = False
    log_file: Optional[Path] = None
    pause: bool = True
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
    rule_status: str
    dry_run: bool
    started_at: datetime
    cwd: Optional[Path] = None
    elapsed_sec: float = 0.0
    scanned_dirs: int = 0
    created: list[Path] = field(default_factory=list)
    already_exists: list[Path] = field(default_factory=list)
    ignored_dirs: list[Path] = field(default_factory=list)
    nested_repos: list[Path] = field(default_factory=list)
    existing_placeholder_dirs: list[Path] = field(default_factory=list)
    other_preserved_dirs: list[Path] = field(default_factory=list)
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


def is_same_name(a: str, b: str) -> bool:
    return a.lower() == b.lower() if os.name == "nt" else a == b


def is_git_dir_name(name: str) -> bool:
    return is_same_name(name, ".git")


def is_default_ignore_dir(name: str) -> bool:
    if os.name == "nt":
        return name.lower() in _DEFAULT_IGNORE_DIRS_LOWER
    return name in DEFAULT_IGNORE_DIRS


def is_default_ignore_file(name: str) -> bool:
    if os.name == "nt":
        return name.lower() in _DEFAULT_IGNORE_FILES_LOWER
    return name in DEFAULT_IGNORE_FILES


def inspect_entry(entry_path: Path) -> tuple[bool, bool]:
    """单次 lstat 返回 (是否为符号链接/目录联接, 是否为常规目录)。"""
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
# 核心扫描与创建器
# ---------------------------------------------------------------------------

class GitKeepScanner:
    """自上而下按层扫描目录，再自底向上仅在必要空目录创建占位文件（不依赖 Git）。"""

    def __init__(
        self,
        root: Path,
        placeholder_name: str = ".gitkeep",
        dry_run: bool = False,
        startup_warnings: Optional[list[str]] = None,
        cwd: Optional[Path] = None,
    ) -> None:
        self.root = root
        self.placeholder_name = placeholder_name
        self.dry_run = dry_run
        self.startup_warnings = list(startup_warnings) if startup_warnings else []
        self.cwd = cwd

    def scan(self) -> RunReport:
        started_at = datetime.now()
        start_perf = time.perf_counter()

        report = RunReport(
            root=self.root,
            placeholder_name=self.placeholder_name,
            rule_status="纯本地模式（不检查 Git / .gitignore，仅使用内置默认忽略名单）",
            dry_run=self.dry_run,
            started_at=started_at,
            cwd=self.cwd,
            warnings=list(self.startup_warnings),
        )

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
        child_dirs_map: dict[Path, list[Path]] = {}
        dirs_with_placeholder: set[Path] = set()
        read_error_dirs: set[Path] = set()

        current_level: list[Path] = [self.root]

        # 阶段一：BFS 按层遍历并按默认名单过滤
        while current_level:
            levels.append(current_level)
            next_level: list[Path] = []

            for parent in current_level:
                has_direct_entry[parent] = False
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
                        continue

                    if is_regular_dir:
                        if is_default_ignore_dir(name):
                            report.ignored_dirs.append(entry_path)
                            continue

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
                            continue

                        if is_nested_repo:
                            report.nested_repos.append(entry_path)
                            has_direct_entry[parent] = True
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
                            continue

                        if st.st_ino != 0:
                            dir_id = (st.st_dev, st.st_ino)
                            if dir_id in visited_dir_ids:
                                report.warnings.append(
                                    "检测到重复或循环目录引用，已跳过："
                                    f"{format_rel(entry_path, self.root, is_dir=True)}"
                                )
                                has_direct_entry[parent] = True
                                continue
                            visited_dir_ids.add(dir_id)

                        child_dirs_map[parent].append(entry_path)
                        next_level.append(entry_path)
                    else:
                        if is_default_ignore_file(name):
                            continue
                        has_direct_entry[parent] = True
                        if (
                            is_same_name(name, self.placeholder_name)
                            and parent != self.root
                        ):
                            dirs_with_placeholder.add(parent)

            current_level = next_level

        # 阶段二：自底向上判定并创建最小必要占位文件
        preserved: dict[Path, bool] = {}

        for level in reversed(levels):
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
                else:
                    target = directory / self.placeholder_name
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
                        preserved[directory] = True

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
                f"检测规则：{report.rule_status}",
                f"占位文件：{report.placeholder_name}",
                f"执行耗时：{report.elapsed_sec:.3f} 秒",
                sub_sep,
                "统计汇总：",
                f"  扫描子目录数     ：{report.scanned_dirs}",
                f"  [+] {create_label} ：{len(report.created)}",
                f"  [=] 已有占位文件 ：{len(report.existing_placeholder_dirs)}",
                f"  [=] 其他无需处理 ：{len(report.other_preserved_dirs)}",
            ]
        )

        if report.already_exists:
            lines.append(f"  [=] 并发已存在   ：{len(report.already_exists)}")

        lines.extend(
            [
                f"  [!] 忽略跳过目录 ：{len(report.ignored_dirs)}",
                f"  [!] 嵌套 Git 仓库：{len(report.nested_repos)}",
                f"  [X] 异常/错误数  ：{len(report.errors)}",
            ]
        )

        lines.append(sub_sep)
        lines.append("修改记录明细：")
        if report.created:
            for path in sorted(report.created):
                lines.append(f"  {create_prefix}：{format_rel(path, report.root)}")
        else:
            lines.append(
                "  （本次未产生任何新增文件；所有必要目录均已有文件、已有占位文件或被默认名单跳过）"
            )

        for path in sorted(report.already_exists):
            lines.append(
                f"  [=] 跳过（执行期间已存在）：{format_rel(path, report.root)}"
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
            if report.ignored_dirs:
                lines.append("  被默认名单忽略的目录：")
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
            lines.append("  存在读写异常，请检查上方 [X] 列出的路径权限或状态后重试。")
        elif report.dry_run and report.created:
            lines.append(
                "  当前为预览模式，未改动磁盘；确认明细无误后去掉 --dry-run 重新运行即可。"
            )
        elif report.created:
            lines.append("  已完成占位文件创建。")
        else:
            lines.append("  无需执行额外操作。")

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
        description="纯本地模式：仅在保留目录结构所必需的空文件夹中创建 .gitkeep 文件（不检查 Git）。"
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
        "--dry-run",
        action="store_true",
        help="仅预览将要创建的文件与统计反馈，不实际写入磁盘。",
    )
    parser.add_argument(
        "--verbose",
        action="store_true",
        help="额外输出已有占位文件、已忽略目录、无需处理目录等详细扫描记录。",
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
        dry_run=args.dry_run,
        verbose=args.verbose,
        log_file=log_file,
        pause=not args.no_pause,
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
            dry_run=config.dry_run,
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