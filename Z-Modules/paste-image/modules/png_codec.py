# -*- coding: utf-8 -*-
"""
Lossless PNG encoder (pure stdlib fast-path for 24/32-bit DIBs) and lazy Pillow
converter for non-PNG image files or exotic DIB color formats.
"""

from __future__ import annotations

import io
from pathlib import Path
import struct
import zlib

from .config import (
    BI_ALPHABITFIELDS,
    BI_BITFIELDS,
    BI_RGB,
    PNG_SIGNATURE,
)
from .naming import (
    atomic_write_bytes,
    copy_file_atomic,
    notify_shell_created,
)


def _png_chunk(chunk_type: bytes, data: bytes) -> bytes:
    crc = zlib.crc32(chunk_type)
    crc = zlib.crc32(data, crc) & 0xFFFFFFFF
    return struct.pack(">I", len(data)) + chunk_type + data + struct.pack(">I", crc)


def get_png_dimensions(png_bytes: bytes) -> tuple[int, int]:
    if len(png_bytes) >= 24 and png_bytes[:8] == PNG_SIGNATURE and png_bytes[12:16] == b"IHDR":
        return struct.unpack(">II", png_bytes[16:24])
    return 0, 0


def _encode_png_raw(width: int, height: int, scanlines: bytes, color_type: int, compress_level: int) -> bytes:
    ihdr = struct.pack(">IIBBBBB", width, height, 8, color_type, 0, 0, 0)
    compressed = zlib.compress(scanlines, level=max(0, min(9, int(compress_level))))
    return PNG_SIGNATURE + _png_chunk(b"IHDR", ihdr) + _png_chunk(b"IDAT", compressed) + _png_chunk(b"IEND", b"")


def _dib_to_png_stdlib(dib_bytes: bytes, compress_level: int) -> tuple[bytes, int, int] | None:
    """Fast pure-Python lossless encoder for 24-bit/32-bit BI_RGB and standard BGRA BI_BITFIELDS DIBs."""
    if len(dib_bytes) < 40:
        return None
    bi_size, width, raw_height, _planes, bit_count, compression = struct.unpack_from("<IiiHHI", dib_bytes, 0)
    clr_used = struct.unpack_from("<I", dib_bytes, 32)[0]
    if bi_size < 40 or width <= 0 or raw_height == 0:
        return None

    top_down = raw_height < 0
    height = abs(raw_height)

    a_mask = 0
    if compression == BI_RGB:
        palette_bytes = (clr_used * 4) if clr_used > 0 else 0
        if bit_count <= 8:
            return None
        pixel_offset = bi_size + palette_bytes
    elif compression in (BI_BITFIELDS, BI_ALPHABITFIELDS) and bit_count == 32:
        if bi_size == 40:
            mask_count = 4 if compression == BI_ALPHABITFIELDS else 3
            if len(dib_bytes) < 40 + mask_count * 4:
                return None
            r_mask, g_mask, b_mask = struct.unpack_from("<III", dib_bytes, 40)
            a_mask = struct.unpack_from("<I", dib_bytes, 52)[0] if mask_count == 4 else 0
            pixel_offset = 40 + mask_count * 4 + (clr_used * 4 if clr_used > 0 else 0)
        elif bi_size >= 56:
            r_mask, g_mask, b_mask, a_mask = struct.unpack_from("<IIII", dib_bytes, 40)
            pixel_offset = bi_size + (clr_used * 4 if clr_used > 0 else 0)
        else:
            return None
        if (r_mask, g_mask, b_mask) != (0x00FF0000, 0x0000FF00, 0x000000FF) or a_mask not in (0, 0xFF000000):
            return None
    else:
        return None

    if bit_count not in (24, 32):
        return None

    row_stride = ((width * bit_count + 31) // 32) * 4
    expected_pixels = row_stride * height
    if bi_size >= 124 and len(dib_bytes) >= 120:
        prof_data, prof_size = struct.unpack_from("<II", dib_bytes, 112)
        if prof_data == pixel_offset and prof_size > 0:
            if pixel_offset + prof_size + expected_pixels <= len(dib_bytes):
                pixel_offset += prof_size

    if pixel_offset + expected_pixels > len(dib_bytes):
        return None

    mv = memoryview(dib_bytes)
    row_indices = range(height) if top_down else range(height - 1, -1, -1)

    if bit_count == 24:
        row_px_bytes = width * 3
        scanline_len = 1 + row_px_bytes
        out = bytearray(scanline_len * height)
        for dst_y, src_y in enumerate(row_indices):
            s_off = pixel_offset + src_y * row_stride
            d_off = dst_y * scanline_len
            row_view = mv[s_off : s_off + row_px_bytes]
            out[d_off] = 0
            out[d_off + 1 : d_off + scanline_len : 3] = row_view[2::3]
            out[d_off + 2 : d_off + scanline_len : 3] = row_view[1::3]
            out[d_off + 3 : d_off + scanline_len : 3] = row_view[0::3]
        png_bytes = _encode_png_raw(width, height, bytes(out), color_type=2, compress_level=compress_level)
        return png_bytes, width, height

    has_alpha = False
    if compression == BI_RGB or (compression == BI_BITFIELDS and a_mask == 0xFF000000) or compression == BI_ALPHABITFIELDS:
        zero_row = b"\x00" * width
        row_px_bytes = width * 4
        for src_y in row_indices:
            s_off = pixel_offset + src_y * row_stride
            if bytes(mv[s_off + 3 : s_off + row_px_bytes : 4]) != zero_row:
                has_alpha = True
                break

    row_px_bytes = width * 4
    if has_alpha:
        scanline_len = 1 + width * 4
        out = bytearray(scanline_len * height)
        for dst_y, src_y in enumerate(row_indices):
            s_off = pixel_offset + src_y * row_stride
            d_off = dst_y * scanline_len
            row_view = mv[s_off : s_off + row_px_bytes]
            out[d_off] = 0
            out[d_off + 1 : d_off + scanline_len : 4] = row_view[2::4]
            out[d_off + 2 : d_off + scanline_len : 4] = row_view[1::4]
            out[d_off + 3 : d_off + scanline_len : 4] = row_view[0::4]
            out[d_off + 4 : d_off + scanline_len : 4] = row_view[3::4]
        png_bytes = _encode_png_raw(width, height, bytes(out), color_type=6, compress_level=compress_level)
        return png_bytes, width, height

    scanline_len = 1 + width * 3
    out = bytearray(scanline_len * height)
    for dst_y, src_y in enumerate(row_indices):
        s_off = pixel_offset + src_y * row_stride
        d_off = dst_y * scanline_len
        row_view = mv[s_off : s_off + row_px_bytes]
        out[d_off] = 0
        out[d_off + 1 : d_off + scanline_len : 3] = row_view[2::4]
        out[d_off + 2 : d_off + scanline_len : 3] = row_view[1::4]
        out[d_off + 3 : d_off + scanline_len : 3] = row_view[0::4]
    png_bytes = _encode_png_raw(width, height, bytes(out), color_type=2, compress_level=compress_level)
    return png_bytes, width, height


def _build_bmp_file_bytes(dib_bytes: bytes) -> bytes:
    bi_size = struct.unpack_from("<I", dib_bytes, 0)[0]
    bit_count = struct.unpack_from("<H", dib_bytes, 14)[0]
    compression = struct.unpack_from("<I", dib_bytes, 16)[0]
    clr_used = struct.unpack_from("<I", dib_bytes, 32)[0]

    if clr_used > 0:
        palette_bytes = clr_used * 4
    elif bit_count <= 8:
        palette_bytes = (1 << bit_count) * 4
    elif bi_size == 40 and compression == BI_BITFIELDS:
        palette_bytes = 12
    elif bi_size == 40 and compression == BI_ALPHABITFIELDS:
        palette_bytes = 16
    else:
        palette_bytes = 0

    pixel_offset = 14 + bi_size + palette_bytes
    file_size = 14 + len(dib_bytes)
    bfh = struct.pack("<2sIHHI", b"BM", file_size, 0, 0, pixel_offset)
    return bfh + dib_bytes


def dib_bytes_to_png(dib_bytes: bytes, compress_level: int = 1) -> tuple[bytes, int, int]:
    """Decode CF_DIB / CF_DIBV5 to lossless PNG bytes."""
    fast = _dib_to_png_stdlib(dib_bytes, compress_level)
    if fast is not None:
        return fast

    from PIL import Image

    bmp_bytes = _build_bmp_file_bytes(dib_bytes)
    with Image.open(io.BytesIO(bmp_bytes)) as img:
        img.load()
        icc = img.info.get("icc_profile")
        if img.mode == "RGBA":
            if img.getextrema()[3] == (0, 0):
                img = img.convert("RGB")
        elif img.mode not in ("RGB", "RGBA", "L", "LA"):
            img = img.convert("RGBA" if "A" in img.mode or "transparency" in img.info else "RGB")

        buf = io.BytesIO()
        kwargs = {"format": "PNG", "compress_level": max(0, min(9, int(compress_level)))}
        if icc:
            kwargs["icc_profile"] = icc
        img.save(buf, **kwargs)
        return buf.getvalue(), img.width, img.height


def convert_image_file_to_png_bytes(src: Path, compress_level: int = 1) -> tuple[bytes, int, int]:
    """Convert a non-PNG image file to lossless PNG bytes while preserving orientation & ICC."""
    from PIL import Image, ImageOps

    with Image.open(str(src)) as raw_img:
        raw_img.load()
        img = ImageOps.exif_transpose(raw_img)
        icc = img.info.get("icc_profile") or raw_img.info.get("icc_profile")
        dpi = img.info.get("dpi") or raw_img.info.get("dpi")

        if img.mode in ("RGBA", "LA", "RGB", "L", "I;16", "I;16B", "I;16L", "I;16N"):
            out_img = img
        elif img.mode == "P":
            out_img = img.convert("RGBA" if "transparency" in img.info else "RGB")
        elif "A" in img.mode:
            out_img = img.convert("RGBA")
        else:
            out_img = img.convert("RGB")

        buf = io.BytesIO()
        kwargs = {"format": "PNG", "compress_level": max(0, min(9, int(compress_level)))}
        if icc:
            kwargs["icc_profile"] = icc
        if dpi:
            kwargs["dpi"] = dpi
        out_img.save(buf, **kwargs)
        return buf.getvalue(), out_img.width, out_img.height


def save_image_file_as_png(
    src: Path,
    dest: Path,
    compress_level: int = 1,
    raw_png_passthrough: bool = True,
) -> tuple[bool, str]:
    """Save an existing image file to dest as lossless PNG."""
    if src.suffix.lower() == ".png" and raw_png_passthrough:
        copied = copy_file_atomic(src, dest)
        if not copied:
            return False, "源文件与目标路径相同，已保留原文件"
        notify_shell_created(dest)
        return True, f"已保存原画质 PNG: {dest.name}"

    png_bytes, _w, _h = convert_image_file_to_png_bytes(src, compress_level=compress_level)
    atomic_write_bytes(dest, png_bytes)
    notify_shell_created(dest)
    return True, f"已无损转为 PNG: {dest.name}"