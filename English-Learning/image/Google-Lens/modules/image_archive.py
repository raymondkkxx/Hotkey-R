# -*- coding: utf-8 -*-
"""
Image normalization, dynamic JPEG compression, clean Qt OLE clipboard writing,
pause-mode PNG screenshot saver (<NNN>-<YYYYMMDD>.png, atomic write + EXIF/ICC),
and ArchiveManager handling both [1] shared capture archiving (with custom folder,
001.png naming, <folder>.md, _2 rollover) and [2]~[5] independent batch archiving.
"""

from __future__ import annotations

import os
import io
import time
import tempfile
import subprocess
import urllib.parse
from pathlib import Path

try:
    from PIL import Image, ImageGrab, ImageOps
    HAS_PIL = True
except ImportError:
    Image = None
    ImageGrab = None
    ImageOps = None
    HAS_PIL = False

from .config_store import (
    PORT,
    MAX_BYTES,
    IMAGE_EXTENSIONS,
    NUMERIC_IMG_RE,
    LEGACY_SCREENSHOT_IMG_RE,
    ROLLOVER_SUFFIX_RE,
    log,
    format_bytes_human,
    get_pictures_dir,
    get_capture_root_dir,
    load_max_images_per_md,
    load_custom_folder_name,
    load_active_capture_dir,
    save_active_capture_dir,
    get_archive_md_path,
    count_images_in_archive,
    extract_markdown_table_rows,
    allocate_next_folder_path,
    find_or_prepare_custom_named_dir,
    resolve_pause_save_dir_info,
    allocate_pause_screenshot_path,
)
from .qt_compat import QApplication, QImage, IMG_FORMAT_RGB888, g_bridge


def _atomic_write_bytes(dest: Path, data: bytes) -> None:
    tmp_path = dest.with_name(f".{dest.name}.{os.getpid()}.tmp")
    try:
        with open(tmp_path, "wb") as f:
            f.write(data)
            f.flush()
        os.replace(str(tmp_path), str(dest))
    except Exception:
        _cleanup_tmp(tmp_path)
        raise


def _cleanup_tmp(tmp_path: Path) -> None:
    try:
        if tmp_path.exists():
            tmp_path.unlink()
    except OSError:
        pass


# ------------------------------------------------------------------------------
# 1. Image Normalization & Compression
# ------------------------------------------------------------------------------
def normalize_pil_rgb(im):
    if im.mode in ("RGBA", "LA", "P"):
        bg = Image.new("RGB", im.size, (255, 255, 255))
        if im.mode == "P":
            im = im.convert("RGBA")
        mask = im.split()[-1] if im.mode in ("RGBA", "LA") else None
        bg.paste(im, mask=mask)
        return bg
    elif im.mode != "RGB":
        return im.convert("RGB")
    return im.copy()


def compress_pil_to_jpeg_file(im, out_path: Path, max_bytes: int = MAX_BYTES) -> Path:
    work_im = normalize_pil_rgb(im)
    orig_w, orig_h = work_im.size
    quality = 92
    scale = 1.0

    data = b""
    for _ in range(14):
        cur_w = max(300, int(orig_w * scale))
        cur_h = max(300, int(orig_h * scale))
        resized = work_im.resize((cur_w, cur_h), Image.Resampling.LANCZOS) if scale < 0.99 else work_im
        buf = io.BytesIO()
        resized.save(buf, format="JPEG", quality=quality, optimize=True)
        data = buf.getvalue()

        if len(data) < max_bytes or (quality <= 45 and scale <= 0.4):
            out_path.write_bytes(data)
            return out_path

        if quality > 62:
            quality -= 6
        else:
            scale *= 0.85
            quality = 86

    if data:
        out_path.write_bytes(data)
    return out_path


def compress_image_if_needed(orig_path: Path, max_bytes: int = MAX_BYTES) -> tuple[Path, bool]:
    if not orig_path.is_file():
        return orig_path, False

    if orig_path.stat().st_size < max_bytes:
        return orig_path, False

    cache_dir = Path(tempfile.gettempdir()) / "lens_compressed_cache"
    cache_dir.mkdir(parents=True, exist_ok=True)
    out_path = cache_dir / f"lens_upload_{orig_path.stem}.jpg"

    if HAS_PIL:
        try:
            with Image.open(orig_path) as im:
                return compress_pil_to_jpeg_file(im, out_path, max_bytes), True
        except Exception as e:
            log(f"Pillow compress failed: {e}")

    return orig_path, False


# ------------------------------------------------------------------------------
# 2. Clean Qt OLE Clipboard Writer & Compressor (Qt Main Thread Only)
# ------------------------------------------------------------------------------
def set_clipboard_image_clean(image_path: Path) -> bool:
    """Write clean PNG + CF_DIB image data to Windows clipboard. MUST run on Qt main thread."""
    abs_path = str(image_path.resolve())
    try:
        qimg = QImage(abs_path)
        if qimg.isNull() and HAS_PIL:
            with Image.open(image_path) as im:
                rgb = normalize_pil_rgb(im)
                w, h = rgb.size
                raw = rgb.tobytes("raw", "RGB")
                qimg = QImage(raw, w, h, w * 3, IMG_FORMAT_RGB888).copy()

        if qimg.isNull():
            log(f"set_clipboard_image_clean failed: could not load {abs_path}")
            return False

        cb = QApplication.clipboard()
        cb.clear()
        cb.setImage(qimg)
        QApplication.processEvents()

        return not cb.image().isNull()
    except Exception as e:
        log(f"set_clipboard_image_clean error: {e}")
    return False


def compress_clipboard_or_path_on_main(target_path_str: str = "", max_bytes: int = MAX_BYTES) -> tuple[bool, str, str]:
    """
    Compress target file or current clipboard image if >= max_bytes,
    then write clean bitmap back to Windows clipboard. MUST run on Qt main thread.
    """
    cache_dir = Path(tempfile.gettempdir()) / "lens_compressed_cache"
    cache_dir.mkdir(parents=True, exist_ok=True)

    if target_path_str:
        p = Path(target_path_str)
        if p.is_file():
            final_p, compressed = compress_image_if_needed(p, max_bytes)
            if set_clipboard_image_clean(final_p):
                sz = format_bytes_human(final_p.stat().st_size)
                return True, ("COMPRESSED" if compressed else "ORIGINAL"), sz
            return False, "", ""

    if HAS_PIL:
        try:
            clip_obj = ImageGrab.grabclipboard()
            if isinstance(clip_obj, list):
                for raw_item in clip_obj:
                    cand = Path(str(raw_item))
                    if cand.is_file() and cand.suffix.lower() in IMAGE_EXTENSIONS:
                        final_p, compressed = compress_image_if_needed(cand, max_bytes)
                        if set_clipboard_image_clean(final_p):
                            sz = format_bytes_human(final_p.stat().st_size)
                            return True, ("COMPRESSED" if compressed else "ORIGINAL"), sz
                        return False, "", ""
            elif isinstance(clip_obj, Image.Image):
                rgb = normalize_pil_rgb(clip_obj)
                png_buf = io.BytesIO()
                rgb.save(png_buf, format="PNG")
                orig_len = len(png_buf.getvalue())
                if orig_len < max_bytes:
                    tmp_png = cache_dir / "lens_clip_orig.png"
                    tmp_png.write_bytes(png_buf.getvalue())
                    if set_clipboard_image_clean(tmp_png):
                        return True, "ORIGINAL", format_bytes_human(orig_len)
                else:
                    tmp_jpg = cache_dir / "lens_clip_compressed.jpg"
                    out_p = compress_pil_to_jpeg_file(rgb, tmp_jpg, max_bytes)
                    if set_clipboard_image_clean(out_p):
                        return True, "COMPRESSED", format_bytes_human(out_p.stat().st_size)
        except Exception as e:
            log(f"compress_clipboard_or_path_on_main PIL warning: {e}")

    try:
        cb = QApplication.clipboard()
        qimg = cb.image()
        if not qimg.isNull():
            tmp_png = cache_dir / "lens_qt_clip.png"
            if qimg.save(str(tmp_png), "PNG") and tmp_png.is_file():
                final_p, compressed = compress_image_if_needed(tmp_png, max_bytes)
                if set_clipboard_image_clean(final_p):
                    sz = format_bytes_human(final_p.stat().st_size)
                    return True, ("COMPRESSED" if compressed else "ORIGINAL"), sz
    except Exception as e:
        log(f"compress_clipboard_or_path_on_main Qt fallback warning: {e}")

    return False, "", ""


# ------------------------------------------------------------------------------
# 3. Pause-Mode Screenshot Saver (Gray Tray Icon Only)
# ------------------------------------------------------------------------------
def save_paused_screenshot(
    img_paths: list[Path] | None = None,
    clip_bitmap=None,
    qimage_capture: QImage | None = None,
) -> tuple[Path | None, dict]:
    """
    Save a paused-mode screenshot to the configured pause_save_dir (default: Desktop root)
    using sequential date naming: '<NNN>-<YYYYMMDD>.png'.
    Uses atomic temp-file replacement and preserves EXIF orientation / ICC profile.
    Returns (saved_path_or_None, dir_info).
    """
    dir_info = resolve_pause_save_dir_info(create_if_missing=True)
    target_dir: Path = dir_info["dir_path"]
    dest = allocate_pause_screenshot_path(target_dir)
    tmp_path = dest.with_name(f".{dest.name}.{os.getpid()}.tmp")
    saved_path: Path | None = None

    try:
        if qimage_capture is not None and not qimage_capture.isNull():
            if qimage_capture.save(str(tmp_path), "PNG") and tmp_path.is_file():
                os.replace(str(tmp_path), str(dest))
                saved_path = dest
        elif clip_bitmap is not None:
            work_im = (
                clip_bitmap.convert("RGBA" if "A" in clip_bitmap.mode else "RGB")
                if clip_bitmap.mode not in ("RGB", "RGBA", "L", "LA", "P", "1")
                else clip_bitmap
            )
            icc = work_im.info.get("icc_profile")
            save_kwargs = {"format": "PNG"}
            if icc:
                save_kwargs["icc_profile"] = icc
            work_im.save(tmp_path, **save_kwargs)
            if tmp_path.is_file():
                os.replace(str(tmp_path), str(dest))
                saved_path = dest
        elif img_paths:
            src = img_paths[0]
            if src.is_file():
                if src.suffix.lower() == ".png":
                    _atomic_write_bytes(dest, src.read_bytes())
                    saved_path = dest
                else:
                    if HAS_PIL:
                        try:
                            with Image.open(src) as raw_im:
                                raw_im.load()
                                im = ImageOps.exif_transpose(raw_im)
                                icc = im.info.get("icc_profile") or raw_im.info.get("icc_profile")
                                if im.mode not in ("RGB", "RGBA", "L", "LA", "P", "1"):
                                    im = im.convert("RGBA" if "A" in im.mode else "RGB")
                                save_kwargs = {"format": "PNG"}
                                if icc:
                                    save_kwargs["icc_profile"] = icc
                                im.save(tmp_path, **save_kwargs)
                                os.replace(str(tmp_path), str(dest))
                                saved_path = dest
                        except Exception as e:
                            _cleanup_tmp(tmp_path)
                            log(f"save_paused_screenshot PIL convert warning: {e}")
                    if saved_path is None:
                        qimg = QImage(str(src.resolve()))
                        if not qimg.isNull() and qimg.save(str(tmp_path), "PNG") and tmp_path.is_file():
                            os.replace(str(tmp_path), str(dest))
                            saved_path = dest
    finally:
        _cleanup_tmp(tmp_path)

    return saved_path, dir_info


# ------------------------------------------------------------------------------
# 4. ArchiveManager ([1] Capture Archive & [2]~[5] Independent Batch Archive)
# ------------------------------------------------------------------------------
class ArchiveManager:
    def create_new_capture_folder(
        self,
        root_override: Path | None = None,
        base_override: str | None = None,
    ) -> Path:
        """
        Create a fresh capture archive folder using custom folder name (auto _2, _3...)
        or default timestamp naming inside root_dir, and persist as active capture dir.
        """
        root_dir = root_override if root_override is not None else get_capture_root_dir()
        base_name = base_override if base_override is not None else load_custom_folder_name()
        archive_dir = allocate_next_folder_path(root_dir, base_name)
        archive_dir.mkdir(parents=True, exist_ok=True)
        (archive_dir / "photo").mkdir(parents=True, exist_ok=True)
        save_active_capture_dir(archive_dir, record_recent=True)
        return archive_dir

    def resolve_capture_archive_dir(self) -> tuple[Path, list[str], bool]:
        """
        Resolve active archive folder for [1] screenshot capture.
        Auto-rolls over to <base>_2, <base>_3... when image count >= max_limit.
        Returns (archive_dir, existing_md_rows, rolled_over).
        """
        max_limit = load_max_images_per_md()
        root_dir = get_capture_root_dir()
        custom_name = load_custom_folder_name()
        active_dir = load_active_capture_dir()

        if active_dir is not None:
            if active_dir.is_dir():
                cur_img_count = count_images_in_archive(active_dir)
                md_path = get_archive_md_path(active_dir)
                existing_rows = extract_markdown_table_rows(md_path)
                if cur_img_count < max_limit:
                    (active_dir / "photo").mkdir(parents=True, exist_ok=True)
                    return active_dir, existing_rows, False

                rollover_root = active_dir.parent if active_dir.parent.is_dir() else root_dir
                if custom_name and os.path.normcase(str(rollover_root)) == os.path.normcase(str(root_dir)):
                    rollover_base = custom_name
                elif active_dir.name.startswith("photos-archive-"):
                    rollover_root = root_dir
                    rollover_base = custom_name
                else:
                    m = ROLLOVER_SUFFIX_RE.match(active_dir.name)
                    rollover_base = m.group(1) if m else active_dir.name

                new_dir = self.create_new_capture_folder(
                    root_override=rollover_root,
                    base_override=rollover_base,
                )
                return new_dir, [], True
            else:
                if custom_name:
                    active_dir.mkdir(parents=True, exist_ok=True)
                    (active_dir / "photo").mkdir(parents=True, exist_ok=True)
                    save_active_capture_dir(active_dir, record_recent=True)
                    return active_dir, [], False

        if custom_name:
            target = find_or_prepare_custom_named_dir(root_dir, custom_name, max_limit)
            existed = target.is_dir()
            target.mkdir(parents=True, exist_ok=True)
            (target / "photo").mkdir(parents=True, exist_ok=True)
            save_active_capture_dir(target, record_recent=True)
            md_path = get_archive_md_path(target)
            existing_rows = extract_markdown_table_rows(md_path) if existed else []
            return target, existing_rows, False

        new_dir = self.create_new_capture_folder()
        return new_dir, [], False

    def _next_unique_filename(self, photo_dir: Path, base_name: str) -> str:
        stem = Path(base_name).stem
        suffix = Path(base_name).suffix or ".png"
        cand = f"{stem}{suffix}"
        counter = 1
        while (photo_dir / cand).exists():
            cand = f"{stem}_{counter:02d}{suffix}"
            counter += 1
        return cand

    def _next_numeric_capture_filename(self, photo_dir: Path, suffix: str = ".png") -> str:
        """
        Clean sequential numeric filenames without 'screenshot' prefix:
        001.png, 002.png, 003.png, ...
        Strictly ignores non-image files and >6 digit stems.
        """
        ext = suffix.lower() if suffix else ".png"
        if not ext.startswith("."):
            ext = "." + ext

        max_num = 0
        try:
            with os.scandir(photo_dir) as it:
                for entry in it:
                    if not entry.is_file():
                        continue
                    stem, entry_ext = os.path.splitext(entry.name)
                    if entry_ext.lower() not in IMAGE_EXTENSIONS:
                        continue
                    m = NUMERIC_IMG_RE.match(stem) or LEGACY_SCREENSHOT_IMG_RE.match(stem)
                    if m:
                        val = int(m.group(1))
                        if val > max_num:
                            max_num = val
        except Exception:
            pass

        next_idx = max_num + 1
        while (photo_dir / f"{next_idx:03d}{ext}").exists():
            next_idx += 1
        return f"{next_idx:03d}{ext}"

    def process_archive(
        self,
        img_paths: list[Path],
        clip_bitmap=None,
        qimage_capture: QImage | None = None,
        open_markdown: bool = True,
        use_shared_capture_folder: bool = False,
        return_meta: bool = False,
    ):
        rolled_over = False
        if use_shared_capture_folder:
            archive_dir, existing_rows, rolled_over = self.resolve_capture_archive_dir()
            md_path = get_archive_md_path(archive_dir)
        else:
            # [2]~[5] Batch Archive flow: independent behavior in Pictures
            time_tag = time.strftime("photos-archive-%y-%m%d-%H%M")
            pictures_dir = get_pictures_dir()
            archive_dir = pictures_dir / time_tag
            idx = 1
            while archive_dir.exists():
                archive_dir = pictures_dir / f"{time_tag}_{idx}"
                idx += 1
            archive_dir.mkdir(parents=True, exist_ok=True)
            existing_rows = []
            md_path = archive_dir / "archive.md"

        photo_dir = archive_dir / "photo"
        photo_dir.mkdir(parents=True, exist_ok=True)

        start_index = len(existing_rows) + 1
        copied_items = []

        if qimage_capture is not None and not qimage_capture.isNull():
            fname = (
                self._next_numeric_capture_filename(photo_dir, ".png")
                if use_shared_capture_folder
                else self._next_unique_filename(photo_dir, f"screenshot_{start_index:03d}.png")
            )
            dest_img = photo_dir / fname
            if qimage_capture.save(str(dest_img), "PNG"):
                copied_items.append({"name": fname, "path": dest_img})
        elif clip_bitmap is not None:
            fname = (
                self._next_numeric_capture_filename(photo_dir, ".png")
                if use_shared_capture_folder
                else self._next_unique_filename(photo_dir, f"screenshot_{start_index:03d}.png")
            )
            dest_img = photo_dir / fname
            clip_bitmap.save(dest_img, format="PNG")
            copied_items.append({"name": fname, "path": dest_img})
        else:
            for p in img_paths:
                if p.is_file():
                    fname = (
                        self._next_numeric_capture_filename(photo_dir, p.suffix or ".png")
                        if use_shared_capture_folder
                        else self._next_unique_filename(photo_dir, p.name)
                    )
                    target = photo_dir / fname
                    _atomic_write_bytes(target, p.read_bytes())
                    copied_items.append({"name": fname, "path": target})

        if not copied_items:
            g_bridge.show_toast_signal.emit("归档失败：未成功处理图像", 2000, "error")
            return ([], archive_dir, rolled_over) if return_meta else []

        now_str = time.strftime("%Y-%m-%d %H:%M:%S")
        total_count = len(existing_rows) + len(copied_items)

        new_rows = []
        for offset, item in enumerate(copied_items):
            row_idx = start_index + offset
            enc_path = urllib.parse.quote(str(item["path"]))
            lens_link = f"http://127.0.0.1:{PORT}/lens?path={enc_path}"
            f_size = item["path"].stat().st_size / 1024.0
            size_str = f"{f_size:.1f} KB" if f_size < 1024 else f"{f_size / 1024:.2f} MB"
            new_rows.append(
                f"| **{row_idx:02d}** | <img src='photo/{item['name']}' width='120'> | `{item['name']}` | {size_str} | [🚀 **Search Lens**]({lens_link}) |"
            )

        all_rows = existing_rows + new_rows

        md = "# 🔍 Google Lens Visual Search Archive\n\n"
        md += f"> **Last Updated**: `{now_str}`  \n"
        md += f"> **Local Archive Directory**: `{archive_dir}`  \n"
        md += f"> **Total Images**: **{total_count}** items\n\n---\n\n"
        md += "| Index | Thumbnail | File Name | Size | Quick Action |\n| :---: | :---: | :--- | :---: | :--- |\n"
        md += "\n".join(all_rows) + "\n"

        md_path.write_text(md, encoding="utf-8")

        if open_markdown:
            try:
                subprocess.Popen(["marktext.exe", str(md_path)])
            except Exception:
                os.startfile(str(md_path))
            g_bridge.show_toast_signal.emit(
                f"已归档 {len(copied_items)} 张图片并在 MarkText 中打开",
                2200,
                "success",
            )

        saved_list = [item["path"] for item in copied_items]
        return (saved_list, archive_dir, rolled_over) if return_meta else saved_list