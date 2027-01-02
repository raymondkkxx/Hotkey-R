# -*- coding: utf-8 -*-
"""
核心业务引擎 (无 GUI 依赖):
1. 混合文件/文件夹导入与跨盘符层级保留 (代码与图片独立登记)
2. 二进制检测、元数据统计与 Token 估算
3. Trie 多级目录树构建与 Markdown 混合目录树渲染 (A-Z)
4. 动态围栏 Markdown 打包、图片资产索引与序号命名
"""

import os
import re
from dataclasses import dataclass, field
from datetime import datetime
from pathlib import Path, PurePosixPath
from typing import Iterable, Optional

from modules.config import IGNORE_DIRS, IMAGE_EXTS, LANG_MAP, SPECIAL_FILENAMES

_PACK_SEQ_RE = re.compile(r"^codes_pack_(\d+)")
_IGNORE_DIRS_LOWER = {d.lower() for d in IGNORE_DIRS}
_IMAGE_EXTS_LOWER = {ext.lower() for ext in IMAGE_EXTS}


@dataclass
class CodeFileEntry:
    path: Path
    name: str
    rel_path: str
    lines: int
    size_bytes: int
    size_label: str
    chars: int
    ext: str
    included: bool = True


@dataclass
class ImageFileEntry:
    path: Path
    name: str
    rel_path: str
    size_bytes: int
    size_label: str
    ext: str


@dataclass
class TrieNode:
    name: str
    node_key: str
    dirs: dict[str, "TrieNode"] = field(default_factory=dict)
    files: list[CodeFileEntry] = field(default_factory=list)
    descendants: list[Path] = field(default_factory=list)


@dataclass
class _RenderTreeNode:
    dirs: dict[str, "_RenderTreeNode"] = field(default_factory=dict)
    items: list[tuple[str, str]] = field(default_factory=list)  # (sort_name, display_label)


@dataclass
class ImportResult:
    added_count: int = 0
    added_images_count: int = 0
    skipped_count: int = 0
    ignored_count: int = 0
    added_files: list[Path] = field(default_factory=list)
    added_images: list[Path] = field(default_factory=list)


@dataclass
class PackMetrics:
    total_files: int = 0
    included_files: int = 0
    total_images: int = 0
    total_lines: int = 0
    total_chars: int = 0
    total_bytes: int = 0
    est_tokens: int = 0
    image_bytes: int = 0


@dataclass
class PackResult:
    success: bool
    target_path: Optional[Path] = None
    file_count: int = 0
    image_count: int = 0
    total_lines: int = 0
    content_bytes: int = 0
    error: str = ""


def format_size(size_bytes: int) -> str:
    """将字节数格式化为紧凑文本"""
    if size_bytes < 1024:
        return f"{size_bytes} B"
    if size_bytes < 1024 * 1024:
        return f"{size_bytes / 1024:.1f} KB"
    return f"{size_bytes / (1024 * 1024):.2f} MB"


def is_probably_binary(path: Path, sample_size: int = 2048) -> bool:
    """采样检测文件是否包含空字节，过滤常见二进制文件"""
    try:
        with path.open("rb") as f:
            chunk = f.read(sample_size)
        return b"\x00" in chunk
    except OSError:
        return True


def is_image_file(path: Path) -> bool:
    """判断文件后缀是否属于常见图片资源（含 .svg）"""
    return path.suffix.lower() in _IMAGE_EXTS_LOWER


def detect_language(path: Path) -> str:
    """根据后缀或工程文件名推断 Markdown 代码块语言标签"""
    ext = path.suffix.lower()
    if ext in LANG_MAP:
        return LANG_MAP[ext]
    return SPECIAL_FILENAMES.get(path.name.lower(), "")


def is_supported_code_file(path: Path, scan_all_text: bool = False) -> bool:
    """判断目录扫描时是否收录该代码文件（排除图片后缀，确保 .svg 仅走索引）"""
    if is_image_file(path):
        return False
    ext = path.suffix.lower()
    name_lower = path.name.lower()
    if ext in LANG_MAP or name_lower in SPECIAL_FILENAMES:
        return not is_probably_binary(path)
    if scan_all_text:
        return not is_probably_binary(path)
    return False


def choose_markdown_fence(content: str) -> str:
    """动态计算反引号围栏长度，避免被打包的 .md 等文件破坏外层代码块"""
    matches = re.findall(r"`{3,}", content)
    if not matches:
        return "```"
    return "`" * (max(len(m) for m in matches) + 1)


def build_directory_tree_text(
    code_entries: Iterable[CodeFileEntry],
    image_entries: Iterable[ImageFileEntry] = (),
) -> str:
    """
    构建用于 Markdown 展示的 Unicode 混合目录树（目录优先、同级 A-Z）：
    - 代码文件直接显示文件名
    - 图片文件附加 [IMG, 大小] 标识
    - 自动折叠顶层单一空目录链路，避免冗余缩进
    """
    root = _RenderTreeNode()
    has_any = False

    def _insert(rel_path: str, sort_name: str, label: str) -> None:
        nonlocal has_any
        normalized = rel_path.replace("\\", "/")
        parts = [p for p in PurePosixPath(normalized).parts if p not in ("", "/", ".")]
        if not parts:
            parts = [sort_name]
        curr = root
        for folder in parts[:-1]:
            if folder not in curr.dirs:
                curr.dirs[folder] = _RenderTreeNode()
            curr = curr.dirs[folder]
        curr.items.append((sort_name, label))
        has_any = True

    for entry in code_entries:
        _insert(entry.rel_path, entry.name, entry.name)

    for img in image_entries:
        _insert(img.rel_path, img.name, f"{img.name}  [IMG, {img.size_label}]")

    if not has_any:
        return ""

    curr = root
    prefix_parts: list[str] = []
    while len(curr.dirs) == 1 and not curr.items:
        only_dir_name, only_dir_node = next(iter(curr.dirs.items()))
        prefix_parts.append(only_dir_name)
        curr = only_dir_node

    root_label = f"{'/'.join(prefix_parts)}/" if prefix_parts else "."
    lines: list[str] = [root_label]

    def _walk(node: _RenderTreeNode, prefix: str = "") -> None:
        children: list[tuple[str, str, Optional[_RenderTreeNode]]] = []
        for d_name in sorted(node.dirs.keys(), key=str.lower):
            children.append(("dir", f"{d_name}/", node.dirs[d_name]))
        for _s_name, disp in sorted(node.items, key=lambda x: (x[0].lower(), x[1].lower())):
            children.append(("file", disp, None))

        total = len(children)
        for idx, (kind, disp, sub_node) in enumerate(children):
            is_last = idx == total - 1
            connector = "└── " if is_last else "├── "
            lines.append(f"{prefix}{connector}{disp}")
            if kind == "dir" and sub_node is not None:
                ext_prefix = "    " if is_last else "│   "
                _walk(sub_node, prefix + ext_prefix)

    _walk(curr)
    return "\n".join(lines)


class CodePackagerEngine:
    def __init__(self, project_root: Path, output_dir: Path):
        self.project_root = Path(project_root).resolve()
        self.output_dir = Path(output_dir).resolve()
        self.output_dir.mkdir(parents=True, exist_ok=True)

        self.entries: dict[Path, CodeFileEntry] = {}
        self.image_entries: dict[Path, ImageFileEntry] = {}
        self.last_generated_file: Optional[Path] = None

    def set_project_root(self, new_root: Path) -> None:
        self.project_root = Path(new_root).resolve()

    def set_output_dir(self, new_dir: Path) -> None:
        resolved = Path(new_dir).resolve()
        resolved.mkdir(parents=True, exist_ok=True)
        self.output_dir = resolved

    def _is_own_pack_output(self, path: Path) -> bool:
        """避免拖入桌面等输出目录时误打包先前生成的 codes_pack_*.md"""
        try:
            return (
                path.parent.resolve() == self.output_dir
                and path.suffix.lower() == ".md"
                and _PACK_SEQ_RE.match(path.stem) is not None
            )
        except Exception:
            return False

    def _resolve_rel_path(self, file_path: Path, anchor_dir: Optional[Path] = None) -> str:
        """
        生成稳定的相对层级路径:
        1. 若位于 project_root 内，使用相对 project_root 的路径
        2. 若来自拖入的外部文件夹，保留该文件夹名称作为顶层目录，防止扁平化
        3. 独立外部文件优先用文件名，重名时逐级补全父目录
        """
        try:
            return file_path.relative_to(self.project_root).as_posix()
        except ValueError:
            pass

        if anchor_dir is not None:
            try:
                base = anchor_dir.parent if anchor_dir.parent != anchor_dir else anchor_dir
                return file_path.relative_to(base).as_posix()
            except ValueError:
                pass

        candidate = file_path.name
        existing_rels = {
            e.rel_path for p, e in self.entries.items() if p != file_path
        } | {
            e.rel_path for p, e in self.image_entries.items() if p != file_path
        }
        if candidate not in existing_rels:
            return candidate

        parent_candidate = f"{file_path.parent.name}/{file_path.name}" if file_path.parent.name else candidate
        if parent_candidate not in existing_rels:
            return parent_candidate

        return file_path.as_posix().replace(":", "")

    def _register_image(
        self,
        file_path: Path,
        anchor_dir: Optional[Path] = None,
    ) -> str:
        """
        注册单个图片资源（轻量版，仅记录路径、格式与大小，不读取文件内容）。
        返回值: "added" | "skipped" | "ignored"
        """
        try:
            resolved = file_path.resolve()
        except Exception:
            return "ignored"

        if not resolved.is_file():
            return "ignored"
        if not is_image_file(resolved):
            return "ignored"
        if resolved in self.image_entries:
            return "skipped"

        try:
            size_bytes = resolved.stat().st_size
        except OSError:
            return "ignored"

        rel_path = self._resolve_rel_path(resolved, anchor_dir=anchor_dir)
        self.image_entries[resolved] = ImageFileEntry(
            path=resolved,
            name=resolved.name,
            rel_path=rel_path,
            size_bytes=size_bytes,
            size_label=format_size(size_bytes),
            ext=resolved.suffix.lower(),
        )
        return "added"

    def _register_file(
        self,
        file_path: Path,
        anchor_dir: Optional[Path] = None,
        allow_unknown_ext: bool = False,
        scan_all_text: bool = False,
    ) -> str:
        """
        注册单个代码/文本文件。
        返回值: "added" | "skipped" | "ignored"
        """
        try:
            resolved = file_path.resolve()
        except Exception:
            return "ignored"

        if not resolved.is_file():
            return "ignored"
        if is_image_file(resolved):
            return "ignored"
        if resolved in self.entries:
            return "skipped"
        if self._is_own_pack_output(resolved):
            return "ignored"

        if allow_unknown_ext:
            if is_probably_binary(resolved):
                return "ignored"
        else:
            if not is_supported_code_file(resolved, scan_all_text=scan_all_text):
                return "ignored"

        try:
            stat = resolved.stat()
            size_bytes = stat.st_size
            content = resolved.read_text(encoding="utf-8", errors="ignore")
            lines = len(content.splitlines())
            chars = len(content)
        except Exception:
            return "ignored"

        rel_path = self._resolve_rel_path(resolved, anchor_dir=anchor_dir)
        ext = resolved.suffix.lower() if resolved.suffix else "file"

        self.entries[resolved] = CodeFileEntry(
            path=resolved,
            name=resolved.name,
            rel_path=rel_path,
            lines=lines,
            size_bytes=size_bytes,
            size_label=format_size(size_bytes),
            chars=chars,
            ext=ext,
            included=True,
        )
        return "added"

    def import_paths(
        self,
        paths: Iterable[Path],
        scan_all_text: bool = False,
    ) -> ImportResult:
        """统一处理对话框选择或拖入的任意文件与文件夹混合列表"""
        res = ImportResult()

        for item in paths:
            try:
                target = Path(item).resolve()
            except Exception:
                res.ignored_count += 1
                continue

            if not target.exists():
                res.ignored_count += 1
                continue

            if target.is_file():
                if is_image_file(target):
                    status = self._register_image(target, anchor_dir=None)
                    if status == "added":
                        res.added_images_count += 1
                        res.added_images.append(target)
                    elif status == "skipped":
                        res.skipped_count += 1
                    else:
                        res.ignored_count += 1
                else:
                    status = self._register_file(
                        target,
                        anchor_dir=None,
                        allow_unknown_ext=True,
                    )
                    if status == "added":
                        res.added_count += 1
                        res.added_files.append(target)
                    elif status == "skipped":
                        res.skipped_count += 1
                    else:
                        res.ignored_count += 1

            elif target.is_dir():
                for root_str, dirs, files in os.walk(target):
                    # 过滤忽略目录 (大小写不敏感)
                    dirs[:] = sorted(
                        (d for d in dirs if d.lower() not in _IGNORE_DIRS_LOWER),
                        key=str.lower,
                    )
                    root_path = Path(root_str)
                    for fname in sorted(files, key=str.lower):
                        f_path = root_path / fname
                        if is_image_file(f_path):
                            status = self._register_image(f_path, anchor_dir=target)
                            if status == "added":
                                res.added_images_count += 1
                                res.added_images.append(f_path.resolve())
                            elif status == "skipped":
                                res.skipped_count += 1
                            else:
                                res.ignored_count += 1
                        else:
                            status = self._register_file(
                                f_path,
                                anchor_dir=target,
                                allow_unknown_ext=False,
                                scan_all_text=scan_all_text,
                            )
                            if status == "added":
                                res.added_count += 1
                                res.added_files.append(f_path.resolve())
                            elif status == "skipped":
                                res.skipped_count += 1
                            else:
                                res.ignored_count += 1

        return res

    def build_trie(self) -> TrieNode:
        """根据当前代码 entries 构建多级目录树数据结构 (供 UI 树形视图渲染)"""
        root = TrieNode(name="", node_key="")

        for p, entry in self.entries.items():
            parts = [part for part in PurePosixPath(entry.rel_path).parts if part not in ("", "/", ".")]
            if not parts:
                parts = [entry.name]

            curr = root
            curr.descendants.append(p)
            key_acc = ""

            for folder in parts[:-1]:
                key_acc = f"{key_acc}/{folder}" if key_acc else folder
                if folder not in curr.dirs:
                    curr.dirs[folder] = TrieNode(name=folder, node_key=f"dir:{key_acc}")
                curr = curr.dirs[folder]
                curr.descendants.append(p)

            curr.files.append(entry)

        return root

    def calculate_metrics(self) -> PackMetrics:
        """计算当前已选中代码文件的行数/字符/字节/Token 估算及图片统计"""
        inc = [e for e in self.entries.values() if e.included]
        total_lines = sum(e.lines for e in inc)
        total_chars = sum(e.chars for e in inc)
        total_bytes = sum(e.size_bytes for e in inc)
        image_bytes = sum(img.size_bytes for img in self.image_entries.values())
        return PackMetrics(
            total_files=len(self.entries),
            included_files=len(inc),
            total_images=len(self.image_entries),
            total_lines=total_lines,
            total_chars=total_chars,
            total_bytes=total_bytes,
            est_tokens=int(total_chars / 3.2),
            image_bytes=image_bytes,
        )

    def calculate_next_filename(self) -> str:
        """按 codes_pack_{序号}_{月-日}_{时.分}.md 动态递增序号"""
        max_seq = 0
        for f in self.output_dir.glob("codes_pack_*.md"):
            match = _PACK_SEQ_RE.match(f.stem)
            if match:
                try:
                    seq = int(match.group(1))
                    if seq > max_seq:
                        max_seq = seq
                except ValueError:
                    pass
        now = datetime.now()
        return f"codes_pack_{max_seq + 1}_{now.strftime('%m-%d')}_{now.strftime('%H.%M')}.md"

    def find_latest_pack(self) -> Optional[Path]:
        """定位最近生成的打包文件"""
        if self.last_generated_file and self.last_generated_file.exists():
            return self.last_generated_file
        existing = sorted(
            self.output_dir.glob("codes_pack_*.md"),
            key=lambda f: f.stat().st_mtime,
            reverse=True,
        )
        return existing[0] if existing else None

    def generate_markdown_pack(
        self,
        target_path: Optional[Path] = None,
        include_dir_tree: bool = True,
        include_image_index: bool = True,
    ) -> PackResult:
        """将所有已勾选代码文件与可选的目录树、图片索引打包为单个 Markdown 文件"""
        active = [e for e in self.entries.values() if e.included]
        if not active:
            return PackResult(success=False, error="当前未勾选任何文件。")

        self.output_dir.mkdir(parents=True, exist_ok=True)
        out_path = Path(target_path) if target_path else (self.output_dir / self.calculate_next_filename())

        sorted_active = sorted(active, key=lambda e: (e.rel_path.lower(), e.name.lower()))
        sorted_images = (
            sorted(self.image_entries.values(), key=lambda e: (e.rel_path.lower(), e.name.lower()))
            if include_image_index
            else []
        )
        metrics = self.calculate_metrics()

        summary_parts = [f"{metrics.included_files} files"]
        if sorted_images:
            summary_parts.append(f"{len(sorted_images)} images")
        summary_parts.append(f"{metrics.total_lines:,} lines")
        summary_parts.append(f"~{metrics.est_tokens:,} tokens")
        summary_line = " · ".join(summary_parts)

        try:
            parts: list[str] = [
                "# Project Code Context Aggregation\n\n",
                f"- **Generated At**: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n",
                f"- **Root Workspace**: `{self.project_root.as_posix()}`\n",
                f"- **Output Location**: `{out_path.as_posix()}`\n",
                f"- **Summary**: {summary_line}\n\n",
            ]

            if include_dir_tree:
                tree_text = build_directory_tree_text(sorted_active, sorted_images)
                if tree_text:
                    tree_fence = choose_markdown_fence(tree_text)
                    parts.append("## Directory Structure\n\n")
                    parts.append(f"{tree_fence}text\n{tree_text}\n{tree_fence}\n\n")

            if include_image_index and sorted_images:
                img_total_bytes = sum(img.size_bytes for img in sorted_images)
                parts.append("## Image Assets Index\n\n")
                parts.append(f"Total: {len(sorted_images)} images · {format_size(img_total_bytes)}\n\n")
                parts.append("| # | Relative Path | Format | Size |\n")
                parts.append("|---|---------------|--------|------|\n")
                for idx, img in enumerate(sorted_images, 1):
                    fmt = img.ext.lstrip(".").upper() or "IMAGE"
                    parts.append(f"| {idx} | `{img.rel_path}` | `{fmt}` | {img.size_label} |\n")
                parts.append("\n")

            parts.append("## Included Files Index (A-Z)\n")
            for entry in sorted_active:
                parts.append(f"- `{entry.rel_path}` ({entry.lines} lines, {entry.size_label})\n")

            parts.append("\n---\n\n## Source Code Contents\n\n")

            for idx, entry in enumerate(sorted_active, 1):
                lang = detect_language(entry.path)
                try:
                    code_str = entry.path.read_text(encoding="utf-8", errors="ignore").rstrip("\n")
                except Exception as read_err:
                    code_str = f"// Read Error: {read_err}"

                fence = choose_markdown_fence(code_str)
                parts.append(f"### [{idx}] `{entry.name}`\n")
                parts.append(f"- **Relative Path**: `{entry.rel_path}`\n")
                parts.append(f"- **Physical Path**: `{entry.path.as_posix()}`\n\n")
                parts.append(f"{fence}{lang}\n{code_str}\n{fence}\n\n")

            full_content = "".join(parts)
            out_path.write_text(full_content, encoding="utf-8")
            self.last_generated_file = out_path

            return PackResult(
                success=True,
                target_path=out_path,
                file_count=len(sorted_active),
                image_count=len(sorted_images),
                total_lines=metrics.total_lines,
                content_bytes=len(full_content.encode("utf-8")),
            )
        except Exception as exc:
            return PackResult(success=False, error=str(exc))

    # -------------------- 勾选与列表操作 --------------------
    def toggle_paths(self, paths: Iterable[Path], target_state: Optional[bool] = None) -> None:
        valid = [p for p in paths if p in self.entries]
        if not valid:
            return
        if target_state is None:
            all_on = all(self.entries[p].included for p in valid)
            target_state = not all_on
        for p in valid:
            self.entries[p].included = target_state

    def select_all(self) -> None:
        for entry in self.entries.values():
            entry.included = True

    def deselect_all(self) -> None:
        for entry in self.entries.values():
            entry.included = False

    def invert_selection(self) -> None:
        for entry in self.entries.values():
            entry.included = not entry.included

    def remove_paths(self, paths: Iterable[Path]) -> int:
        removed = 0
        for p in list(paths):
            if p in self.entries:
                del self.entries[p]
                removed += 1
        return removed

    def clear_all(self) -> None:
        self.entries.clear()
        self.image_entries.clear()