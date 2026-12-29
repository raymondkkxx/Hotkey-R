#!/usr/bin/env python3
"""为同目录及其子目录中的必要空文件夹创建 .gitkeep 占位文件。

设计要点：
1. 自底向上判定“有效叶子空目录”，只创建保留目录结构所需的最小占位集。
2. 全生命周期异常捕获 + 退出前暂停，避免双击运行时闪退或来不及查看反馈。
3. 自动识别 Git 仓库并应用 .gitignore 规则，不可用时退回内置默认忽略名单。
"""

from __future__ import annotations

import argparse
from dataclasses import dataclass, field
from datetime import datetime
from pathlib import Path
import subprocess
import sys
import time
import traceback
from typing import Optional

# 非 Git 仓库（或 git 命令不可用）时的默认忽略名单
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
    use_git: bool
    rule_status: str
    dry_run: bool
    started_at: datetime
    elapsed_sec: float = 0.0
    scanned_dirs: int = 0
    created: list[Path] = field(default_factory=list)
    already_exists: list[Path] = field(default_factory=list)
    skipped_ignored: list[Path] = field(default_factory=list)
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
        reconfigure = getattr(stream, "reconfigure", None)
        if callable(reconfigure):
            try:
                reconfigure(errors="replace")
            except (OSError, ValueError):
                pass


def pause_before_exit(prompt: str = "\n按回车键退出...") -> None:
    """在交互式终端中等待用户确认后退出，防止结果一闪而过。"""
    if sys.stdin is None or not sys.stdin.isatty():
        return
    try:
        sys.stdout.flush()
        sys.stderr.flush()
        input(prompt)
    except (EOFError, KeyboardInterrupt, OSError):
        pass


def get_default_root() -> Path:
    """获取默认目标目录（兼容普通脚本与打包后的可执行文件）。"""
    if getattr(sys, "frozen", False):
        return Path(sys.executable).resolve().parent
    return Path(__file__).resolve().parent


def is_link_or_junction(entry: Path) -> bool:
    """判断是否为符号链接或 Windows NTFS 目录联接（Junction），防止循环遍历。"""
    if entry.is_symlink():
        return True
    is_junction = getattr(entry, "is_junction", None)
    if callable(is_junction):
        return bool(is_junction())
    return False


def format_rel(path: Path, root: Path, is_dir: bool = False) -> str:
    """格式化为相对 POSIX 路径，目录末尾补斜杠。"""
    try:
        rel = path.relative_to(root).as_posix()
    except ValueError:
        rel = str(path)
    if rel == ".":
        return "./"
    return f"{rel}/" if is_dir else rel


# ---------------------------------------------------------------------------
# Git 忽略规则封装
# ---------------------------------------------------------------------------

class GitIgnoreHelper:
    """封装 Git 仓库检测与批量 check-ignore 查询，屏蔽底层调用异常。"""

    def __init__(self, root: Path, warnings: list[str]) -> None:
        self.root = root
        self.warnings = warnings
        self.enabled = False
        self.status_note = "非 Git 仓库（使用内置默认忽略名单）"
        self._detect()

    def _detect(self) -> None:
        try:
            result = subprocess.run(
                ["git", "rev-parse", "--is-inside-work-tree"],
                cwd=self.root,
                stdin=subprocess.DEVNULL,
                stdout=subprocess.PIPE,
                stderr=subprocess.PIPE,
                check=False,
            )
        except FileNotFoundError:
            self.status_note = "未检测到 git 命令（使用内置默认忽略名单）"
            return
        except OSError as exc:
            self.status_note = f"调用 git 失败，已退回默认忽略名单（{exc}）"
            return

        if result.returncode == 0 and result.stdout.strip().lower() == b"true":
            self.enabled = True
            self.status_note = "Git 仓库（已结合 .gitignore 规则）"
            return

        err_msg = result.stderr.decode("utf-8", errors="replace").strip()
        if "dubious ownership" in err_msg.lower():
            self.status_note = "Git 提示仓库所有权受限（已退回默认忽略名单）"
            self.warnings.append(
                "检测到 Git dubious ownership 限制；如需按 .gitignore 判定，"
                f'可执行：git config --global --add safe.directory "{self.root.as_posix()}"'
            )

    def get_ignored(self, rel_paths: list[str], chunk_size: int = 1000) -> set[str]:
        """批量返回被 Git 忽略的相对路径集合（去除末尾斜杠）。"""
        ignored: set[str] = set()
        if not self.enabled or not rel_paths:
            return ignored

        for i in range(0, len(rel_paths), chunk_size):
            chunk = rel_paths[i : i + chunk_size]
            payload = (
                b"\x00".join(
                    p.encode("utf-8", errors="surrogateescape") for p in chunk
                )
                + b"\x00"
            )
            try:
                result = subprocess.run(
                    [
                        "git",
                        "-c",
                        "core.quotepath=false",
                        "check-ignore",
                        "--stdin",
                        "-z",
                    ],
                    cwd=self.root,
                    input=payload,
                    stdout=subprocess.PIPE,
                    stderr=subprocess.PIPE,
                    check=False,
                )
            except OSError as exc:
                self.warnings.append(f"执行 git check-ignore 失败：{exc}")
                break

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
                self.warnings.append(
                    f"git check-ignore 返回异常状态码 {result.returncode}{detail}"
                )

        return ignored


# ---------------------------------------------------------------------------
# 核心扫描与创建器
# ---------------------------------------------------------------------------

class GitKeepScanner:
    """自上而下按层扫描目录，再自底向上仅在必要空目录创建占位文件。"""

    def __init__(
        self,
        root: Path,
        placeholder_name: str = ".gitkeep",
        dry_run: bool = False,
    ) -> None:
        self.root = root
        self.placeholder_name = placeholder_name
        self.dry_run = dry_run

    def scan(self) -> RunReport:
        started_at = datetime.now()
        start_perf = time.perf_counter()

        warnings: list[str] = []
        git_helper = GitIgnoreHelper(self.root, warnings)

        report = RunReport(
            root=self.root,
            placeholder_name=self.placeholder_name,
            use_git=git_helper.enabled,
            rule_status=git_helper.status_note,
            dry_run=self.dry_run,
            started_at=started_at,
            warnings=warnings,
        )

        levels: list[list[Path]] = []
        has_direct_entry: dict[Path, bool] = {}
        child_dirs_map: dict[Path, list[Path]] = {}
        dirs_with_placeholder: set[Path] = set()
        read_error_dirs: set[Path] = set()

        current_level: list[Path] = [self.root]

        # 阶段一：BFS 按层遍历并批量过滤忽略项
        while current_level:
            levels.append(current_level)
            level_entries: list[tuple[Path, Path, bool, str]] = []

            for parent in current_level:
                has_direct_entry[parent] = False
                child_dirs_map[parent] = []

                try:
                    entries = list(parent.iterdir())
                except OSError as exc:
                    read_error_dirs.add(parent)
                    report.errors.append(
                        ErrorRecord(parent, f"无法读取目录：{exc}", is_dir=True)
                    )
                    has_direct_entry[parent] = True  # 视作非空，防止父目录误建
                    continue

                for entry in entries:
                    if entry.name == ".git":
                        continue

                    try:
                        is_link = is_link_or_junction(entry)
                        is_regular_dir = (not is_link) and entry.is_dir()
                    except OSError as exc:
                        report.errors.append(
                            ErrorRecord(entry, f"无法读取属性：{exc}", is_dir=False)
                        )
                        has_direct_entry[parent] = True
                        continue

                    if not git_helper.enabled:
                        if is_regular_dir and entry.name in DEFAULT_IGNORE_DIRS:
                            report.ignored_dirs.append(entry)
                            continue
                        if (not is_regular_dir) and entry.name in DEFAULT_IGNORE_FILES:
                            continue

                    rel = entry.relative_to(self.root).as_posix()
                    if is_regular_dir:
                        rel += "/"
                    level_entries.append((parent, entry, is_regular_dir, rel))

            ignored_set = git_helper.get_ignored(
                [item[3] for item in level_entries]
            )

            next_level: list[Path] = []
            for parent, entry, is_regular_dir, rel in level_entries:
                if rel.rstrip("/") in ignored_set:
                    if is_regular_dir:
                        report.ignored_dirs.append(entry)
                    continue

                if is_regular_dir:
                    try:
                        is_nested_repo = (entry / ".git").exists()
                    except OSError as exc:
                        report.errors.append(
                            ErrorRecord(entry, f"无法检查子目录：{exc}", is_dir=True)
                        )
                        has_direct_entry[parent] = True
                        continue

                    if is_nested_repo:
                        report.nested_repos.append(entry)
                        has_direct_entry[parent] = True
                        continue

                    child_dirs_map[parent].append(entry)
                    next_level.append(entry)
                else:
                    has_direct_entry[parent] = True
                    if entry.name == self.placeholder_name and parent != self.root:
                        dirs_with_placeholder.add(parent)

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
                else:
                    target = directory / self.placeholder_name
                    rel = target.relative_to(self.root).as_posix()
                    candidates.append((directory, target, rel))

            if not candidates:
                continue

            ignored_targets = git_helper.get_ignored([c[2] for c in candidates])

            for directory, target, rel in candidates:
                if rel in ignored_targets:
                    report.skipped_ignored.append(target)
                    preserved[directory] = False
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

        if report.already_exists:
            lines.append(f"  [=] 并发已存在    ：{len(report.already_exists)}")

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
                "  （本次未产生任何新增文件；所有必要目录已可被追踪，或已被规则跳过）"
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
                "      提示：如需保留上述目录，可在 .gitignore 中添加对应的 "
                f"!路径/{report.placeholder_name} 放行规则。"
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
        if report.dry_run and report.created:
            lines.append(
                "  当前为预览模式，未改动磁盘；确认明细无误后去掉 --dry-run 重新运行即可。"
            )
        elif report.created and report.use_git:
            lines.append(
                "  运行 git status 查看变更，确认无误后执行 git add 与 git commit 提交。"
            )
        elif report.errors:
            lines.append("  存在读写异常，请检查上方 [X] 列出的路径权限或状态后重试。")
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
    return None


def build_config(argv: list[str]) -> Config:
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

    if args.target_dir and args.dir:
        parser.error("请不要同时指定位置参数目录和 --dir。")

    filename_err = validate_filename(args.filename)
    if filename_err:
        parser.error(filename_err)

    raw_dir = args.dir or args.target_dir
    root = Path(raw_dir).expanduser().resolve() if raw_dir else get_default_root()
    if not root.is_dir():
        print(f"[X] 错误：目录不存在或不是文件夹 -> {root}", file=sys.stderr)
        raise SystemExit(1)

    log_file = Path(args.log_file).expanduser().resolve() if args.log_file else None

    return Config(
        root=root,
        placeholder_name=args.filename,
        dry_run=args.dry_run,
        verbose=args.verbose,
        log_file=log_file,
        pause=not args.no_pause,
    )


def main() -> int:
    configure_console()
    should_pause = not any(
        arg in ("--no-pause", "-h", "--help") for arg in sys.argv[1:]
    )
    exit_code = 0

    try:
        config = build_config(sys.argv[1:])
        should_pause = config.pause

        scanner = GitKeepScanner(
            root=config.root,
            placeholder_name=config.placeholder_name,
            dry_run=config.dry_run,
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