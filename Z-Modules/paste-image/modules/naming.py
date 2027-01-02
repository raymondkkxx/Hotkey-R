# -*- coding: utf-8 -*-
"""
Sequential filename generator (000-YYYYMMDD, continuous across dates by default),
filename sanitization, atomic file writes/copies and Windows Shell change notices.
"""

from __future__ import annotations

import datetime
import os
from pathlib import Path
import re
import shutil

from .config import (
    IMAGE_EXTENSIONS,
    INVALID_FILENAME_RE,
    SHCNE_CREATE,
    SHCNE_UPDATEDIR,
    SHCNF_PATHW,
    shell32,
)

_STRFTIME_REGEX_MAP = {
    "%Y": r"(?:19|20)\d{2}",
    "%y": r"\d{2}",
    "%m": r"(?:0[1-9]|1[0-2])",
    "%d": r"(?:0[1-9]|[12]\d|3[01])",
    "%H": r"(?:[01]\d|2[0-3])",
    "%M": r"[0-5]\d",
    "%S": r"[0-5]\d",
    "%%": r"%",
}


def _build_date_regex(date_format: str) -> str:
    """Convert a strftime format string into a matching regex pattern."""
    parts: list[str] = []
    i = 0
    fmt = date_format or "%Y%m%d"
    length = len(fmt)
    while i < length:
        if fmt[i] == "%" and i + 1 < length:
            token = fmt[i : i + 2]
            if token in _STRFTIME_REGEX_MAP:
                parts.append(_STRFTIME_REGEX_MAP[token])
                i += 2
                continue
        parts.append(re.escape(fmt[i]))
        i += 1
    return "".join(parts)


def sanitize_stem(raw_name: str) -> str:
    name = str(raw_name or "").strip()
    if name.lower().endswith(".png"):
        name = name[:-4]
    return INVALID_FILENAME_RE.sub("_", name).strip(" .")


def ensure_png_extension(dest: Path) -> Path:
    low_ext = dest.suffix.lower()
    if low_ext == ".png":
        return dest
    if low_ext in IMAGE_EXTENSIONS:
        return dest.with_suffix(".png")
    return Path(f"{dest}.png")


def _scan_max_seq(
    target_dir: Path | None,
    pat: re.Pattern[str],
    initial_max: int,
    extra_reserved: set[str] | None = None,
) -> int:
    max_seq = initial_max
    if target_dir is not None:
        try:
            if target_dir.is_dir():
                for entry in os.scandir(str(target_dir)):
                    if not entry.is_file():
                        continue
                    stem, ext = os.path.splitext(entry.name)
                    if ext.lower() not in IMAGE_EXTENSIONS:
                        continue
                    m = pat.match(stem)
                    if m:
                        seq = int(m.group(1))
                        if seq > max_seq:
                            max_seq = seq
        except OSError:
            pass

    if extra_reserved:
        for stem in extra_reserved:
            m = pat.match(stem)
            if m:
                seq = int(m.group(1))
                if seq > max_seq:
                    max_seq = seq

    return max_seq


def make_default_stem(
    target_dir: Path | None = None,
    date_format: str = "%Y%m%d",
    seq_digits: int = 3,
    seq_start: int = 0,
    reset_daily: bool = False,
    extra_reserved: set[str] | None = None,
) -> str:
    """
    Build default stem in format 000-YYYYMMDD (e.g. 036-20270103).
    When reset_daily=False (default), continues numbering from existing
    NNN-<any date> images in target_dir instead of resetting to 000 on a new day.
    """
    effective_fmt = date_format or "%Y%m%d"
    date_str = datetime.datetime.now().strftime(effective_fmt)
    digits = max(1, min(6, int(seq_digits)))
    max_digits = max(digits, 6)
    start_num = max(0, int(seq_start))

    if reset_daily:
        date_pat = re.escape(date_str)
    else:
        date_pat = _build_date_regex(effective_fmt)

    pat = re.compile(rf"^(\d{{{digits},{max_digits}}})-{date_pat}(?:$|[^0-9])")
    max_seq = _scan_max_seq(target_dir, pat, start_num - 1, extra_reserved=extra_reserved)
    next_seq = max(start_num, max_seq + 1)
    return f"{next_seq:0{digits}d}-{date_str}"


def make_unique_path(target_dir: Path, stem: str, ext: str = ".png") -> Path:
    safe_stem = sanitize_stem(stem) or make_default_stem(target_dir)
    if not ext.startswith("."):
        ext = "." + ext
    candidate = target_dir / f"{safe_stem}{ext}"
    if not candidate.exists():
        return candidate
    idx = 1
    while True:
        candidate = target_dir / f"{safe_stem}_{idx}{ext}"
        if not candidate.exists():
            return candidate
        idx += 1


def atomic_write_bytes(dest: Path, data: bytes) -> None:
    dest.parent.mkdir(parents=True, exist_ok=True)
    tmp = dest.parent / f".{dest.name}.{os.getpid()}.tmp"
    try:
        with open(tmp, "wb") as f:
            f.write(data)
            f.flush()
        os.replace(str(tmp), str(dest))
    except Exception:
        try:
            if tmp.exists():
                tmp.unlink()
        except OSError:
            pass
        raise


def copy_file_atomic(src: Path, dest: Path) -> bool:
    """Lossless byte-exact copy. Returns False if src and dest refer to the same path."""
    try:
        if os.path.normcase(os.path.abspath(str(src))) == os.path.normcase(os.path.abspath(str(dest))):
            return False
    except OSError:
        pass
    dest.parent.mkdir(parents=True, exist_ok=True)
    tmp = dest.parent / f".{dest.name}.{os.getpid()}.tmp"
    try:
        shutil.copy2(str(src), str(tmp))
        os.replace(str(tmp), str(dest))
        return True
    except Exception:
        try:
            if tmp.exists():
                tmp.unlink()
        except OSError:
            pass
        raise


def notify_shell_created(file_path: Path) -> None:
    try:
        shell32.SHChangeNotify(SHCNE_CREATE, SHCNF_PATHW, str(file_path), None)
    except Exception:
        pass


def notify_shell_dir_updated(dir_path: Path) -> None:
    try:
        shell32.SHChangeNotify(SHCNE_UPDATEDIR, SHCNF_PATHW, str(dir_path), None)
    except Exception:
        pass