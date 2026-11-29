# -*- coding: utf-8 -*-
"""
Template Model, Discovery, Filtering, Sorting, Persistence & Copy Service.
"""

import os
import time
from dataclasses import dataclass, field
from pathlib import Path
from typing import List, Optional, Tuple

from .config import LAST_RECORD_FILE, TEMPLATE_ROOT, normalize_sort_mode
from .win32_utils import set_clipboard_files


@dataclass
class TemplateEntry:
    name: str
    path: str
    mtime: float
    item_count: int = 0
    dir_count: int = 0
    file_count: int = 0
    preview_items: List[Tuple[str, bool]] = field(default_factory=list)
    is_last_selected: bool = False

    @property
    def summary_text(self) -> str:
        if self.item_count == 0:
            return "empty"
        parts = []
        if self.dir_count:
            parts.append(f"{self.dir_count}d")
        if self.file_count:
            parts.append(f"{self.file_count}f")
        return "/".join(parts) if parts else f"{self.item_count}"


def save_last_selected_folder(folder_path: str) -> None:
    try:
        LAST_RECORD_FILE.write_text(os.path.abspath(folder_path), encoding="utf-8")
    except Exception:
        pass


def get_last_selected_folder(template_root: Path = TEMPLATE_ROOT) -> Optional[str]:
    if LAST_RECORD_FILE.is_file():
        try:
            saved = LAST_RECORD_FILE.read_text(encoding="utf-8").strip()
            if saved and os.path.isdir(saved):
                return os.path.abspath(saved)
        except Exception:
            pass

    if template_root.is_dir():
        subdirs = [
            os.path.join(str(template_root), d)
            for d in os.listdir(str(template_root))
            if os.path.isdir(os.path.join(str(template_root), d))
        ]
        if subdirs:
            subdirs.sort(key=lambda p: os.path.getmtime(p), reverse=True)
            return os.path.abspath(subdirs[0])

    return None


def discover_templates(
    template_root: Path = TEMPLATE_ROOT,
    last_folder: Optional[str] = None,
) -> List[TemplateEntry]:
    if not template_root.is_dir():
        return []

    norm_last = os.path.normcase(os.path.abspath(last_folder)) if last_folder else ""
    entries: List[TemplateEntry] = []

    for name in os.listdir(str(template_root)):
        full_path = os.path.join(str(template_root), name)
        if not os.path.isdir(full_path):
            continue

        abs_path = os.path.abspath(full_path)
        try:
            mtime = os.path.getmtime(abs_path)
        except OSError:
            mtime = 0.0

        dir_count = 0
        file_count = 0
        preview: List[Tuple[str, bool]] = []

        try:
            children = sorted(
                os.listdir(abs_path),
                key=lambda item: (not os.path.isdir(os.path.join(abs_path, item)), item.lower()),
            )
            for child in children:
                is_dir = os.path.isdir(os.path.join(abs_path, child))
                if is_dir:
                    dir_count += 1
                else:
                    file_count += 1
                if len(preview) < 8:
                    preview.append((child, is_dir))
        except OSError:
            pass

        is_last = bool(norm_last and os.path.normcase(abs_path) == norm_last)
        entries.append(
            TemplateEntry(
                name=name,
                path=abs_path,
                mtime=mtime,
                item_count=dir_count + file_count,
                dir_count=dir_count,
                file_count=file_count,
                preview_items=preview,
                is_last_selected=is_last,
            )
        )

    return entries


def filter_and_sort_templates(
    entries: List[TemplateEntry],
    keyword: str = "",
    sort_mode: str = "recent",
) -> List[TemplateEntry]:
    kw = keyword.strip().lower()
    if kw:
        filtered = [
            e for e in entries
            if kw in e.name.lower()
            or any(kw in item_name.lower() for item_name, _ in e.preview_items)
        ]
    else:
        filtered = list(entries)

    mode = normalize_sort_mode(sort_mode)
    if mode == "name_asc":
        filtered.sort(key=lambda e: e.name.lower())
    elif mode == "name_desc":
        filtered.sort(key=lambda e: e.name.lower(), reverse=True)
    elif mode == "items_desc":
        filtered.sort(key=lambda e: (-e.item_count, e.name.lower()))
    else:
        filtered.sort(key=lambda e: (not e.is_last_selected, -e.mtime, e.name.lower()))

    return filtered


def collect_template_copy_targets(folder_path: str, copy_contents: bool = True) -> List[str]:
    abs_folder = os.path.abspath(folder_path)
    if not os.path.isdir(abs_folder):
        return []
    if not copy_contents:
        return [abs_folder]

    sub_items = [os.path.join(abs_folder, item) for item in os.listdir(abs_folder)]
    return sub_items if sub_items else [abs_folder]


def copy_template_to_clipboard(
    folder_path: str,
    copy_contents: bool = True,
    record_last: bool = True,
) -> Tuple[bool, List[str]]:
    targets = collect_template_copy_targets(folder_path, copy_contents=copy_contents)
    if not targets:
        return False, []

    success = set_clipboard_files(targets)
    if not success:
        time.sleep(0.1)
        success = set_clipboard_files(targets)

    if success and record_last:
        save_last_selected_folder(folder_path)

    return success, targets


def open_in_explorer(folder_path: str) -> None:
    abs_path = os.path.abspath(folder_path)
    if os.path.exists(abs_path):
        try:
            os.startfile(abs_path)
        except Exception:
            pass
