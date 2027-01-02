# -*- coding: utf-8 -*-
"""
Lightweight lazy-loaded tkinter naming popup for clipboard pixel images.
Only imported on demand when the user left-clicks paste-image.png with raw bitmap data.
Matches the Hotkey-R palette (Black / Rose / Orange, 0% white or 1%~95% dark glass).
"""

from __future__ import annotations

import base64
import ctypes
import io
import math
from pathlib import Path
import tkinter as tk

from paste_image_core import (
    get_monitor_work_area,
    make_unique_path,
    validate_stem,
)

user32 = ctypes.WinDLL("user32", use_last_error=True)
dwmapi = ctypes.WinDLL("dwmapi", use_last_error=True)

_active_root: tk.Tk | None = None


def focus_active_dialog() -> bool:
    """Bring an already-open naming dialog to the foreground."""
    root = _active_root
    if root is None:
        return False
    try:
        wid = root.winfo_id()
        parent = user32.GetParent(wid)
        hwnd = parent if parent else wid
        user32.SetForegroundWindow(hwnd)
        root.after(0, lambda: (root.lift(), root.focus_force()))
        return True
    except Exception:
        return False


def _elide_middle(text: str, max_len: int = 48) -> str:
    if len(text) <= max_len:
        return text
    keep = max(10, (max_len - 5) // 2)
    return f"{text[:keep]} ... {text[-keep:]}"


def _format_bytes(size: int) -> str:
    if size < 1024:
        return f"{size} B"
    if size < 1024 * 1024:
        return f"{size / 1024:.1f} KB"
    return f"{size / (1024 * 1024):.2f} MB"


def _apply_win11_round_corners(hwnd: int) -> None:
    try:
        pref = ctypes.c_int(2)  # DWMWCP_ROUND
        dwmapi.DwmSetWindowAttribute(hwnd, 33, ctypes.byref(pref), ctypes.sizeof(pref))
    except Exception:
        pass


def _build_thumbnail(master: tk.Misc, png_bytes: bytes, max_w: int = 396, max_h: int = 160):
    """Return a Tk PhotoImage thumbnail without mutating the saved full-resolution bytes."""
    try:
        from PIL import Image, ImageTk

        with Image.open(io.BytesIO(png_bytes)) as im:
            im.load()
            resample = getattr(getattr(Image, "Resampling", Image), "LANCZOS", Image.BICUBIC)
            im.thumbnail((max_w, max_h), resample)
            return ImageTk.PhotoImage(im, master=master)
    except Exception:
        pass

    try:
        raw_img = tk.PhotoImage(master=master, data=base64.b64encode(png_bytes))
        w, h = raw_img.width(), raw_img.height()
        if w > max_w or h > max_h:
            factor = max(1, math.ceil(max(w / max_w, h / max_h)))
            scaled = raw_img.subsample(factor, factor)
            del raw_img
            return scaled
        return raw_img
    except Exception:
        return None


def show_name_dialog(
    target_dir: Path,
    default_stem: str,
    png_bytes: bytes,
    img_width: int,
    img_height: int,
    source_fmt: str,
    anchor_x: int,
    anchor_y: int,
    transparency: int = 15,
    show_preview: bool = True,
) -> Path | None:
    """
    Display naming popup and return final destination Path (auto-deduplicated),
    or None if cancelled.
    """
    global _active_root

    is_dark = int(transparency) > 0
    if is_dark:
        bg_card = "#16181D"
        bg_panel = "#1F222A"
        bg_input = "#262A34"
        border_col = "#363B48"
        fg_main = "#F4F4F5"
        fg_sub = "#A1A1AA"
        rose = "#FB7185"
        orange = "#FB923C"
        btn_rose_bg = "#E11D48"
        btn_rose_hv = "#BE123C"
        btn_idle_bg = "#262A34"
        btn_idle_hv = "#323744"
        win_alpha = max(0.55, (100 - min(95, max(0, int(transparency)))) / 100.0)
    else:
        bg_card = "#FFFFFF"
        bg_panel = "#F4F4F5"
        bg_input = "#FFFFFF"
        border_col = "#D4D4D8"
        fg_main = "#18181B"
        fg_sub = "#52525B"
        rose = "#E11D48"
        orange = "#C2410C"
        btn_rose_bg = "#E11D48"
        btn_rose_hv = "#BE123C"
        btn_idle_bg = "#F4F4F5"
        btn_idle_hv = "#E4E4E7"
        win_alpha = 1.0

    result: list[Path | None] = [None]

    root = tk.Tk()
    _active_root = root
    root.withdraw()
    root.title("粘贴图片为 PNG")
    root.overrideredirect(True)
    root.attributes("-topmost", True)
    if win_alpha < 0.999:
        root.attributes("-alpha", win_alpha)
    root.configure(bg=border_col)

    card = tk.Frame(root, bg=bg_card, padx=16, pady=13)
    card.pack(fill="both", expand=True, padx=1, pady=1)

    drag_state = {"x": 0, "y": 0}

    def start_drag(ev):
        drag_state["x"] = ev.x_root - root.winfo_x()
        drag_state["y"] = ev.y_root - root.winfo_y()

    def do_drag(ev):
        root.geometry(f"+{ev.x_root - drag_state['x']}+{ev.y_root - drag_state['y']}")

    # --- Header Bar ---
    header = tk.Frame(card, bg=bg_card, cursor="fleur")
    header.pack(fill="x", pady=(0, 8))
    header.bind("<ButtonPress-1>", start_drag)
    header.bind("<B1-Motion>", do_drag)

    title_lbl = tk.Label(
        header,
        text="粘贴图片为 PNG",
        bg=bg_card,
        fg=fg_main,
        font=("Microsoft YaHei UI", 10, "bold"),
        cursor="fleur",
    )
    title_lbl.pack(side="left")
    title_lbl.bind("<ButtonPress-1>", start_drag)
    title_lbl.bind("<B1-Motion>", do_drag)

    dim_parts = []
    if img_width > 0 and img_height > 0:
        dim_parts.append(f"{img_width}×{img_height}")
    dim_parts.append(_format_bytes(len(png_bytes)))
    if source_fmt:
        dim_parts.append(source_fmt)
    meta_lbl = tk.Label(
        header,
        text="  ·  ".join(dim_parts),
        bg=bg_panel,
        fg=orange,
        font=("Consolas", 8, "bold"),
        padx=7,
        pady=2,
    )
    meta_lbl.pack(side="left", padx=(10, 0))

    def on_cancel(_ev=None):
        result[0] = None
        root.destroy()

    close_btn = tk.Label(
        header,
        text="×",
        bg=bg_card,
        fg=fg_sub,
        font=("Consolas", 13, "bold"),
        padx=6,
        cursor="hand2",
    )
    close_btn.pack(side="right")
    close_btn.bind("<Button-1>", on_cancel)
    close_btn.bind("<Enter>", lambda _e: close_btn.configure(fg=rose))
    close_btn.bind("<Leave>", lambda _e: close_btn.configure(fg=fg_sub))

    # --- Optional Thumbnail Preview ---
    thumb_ref = [None]
    if show_preview and png_bytes:
        thumb = _build_thumbnail(card, png_bytes)
        if thumb is not None:
            thumb_ref[0] = thumb
            preview_box = tk.Frame(card, bg=bg_panel, padx=6, pady=6)
            preview_box.pack(fill="x", pady=(0, 9))
            img_lbl = tk.Label(preview_box, image=thumb, bg=bg_panel, bd=0)
            img_lbl.pack(anchor="center")

    # --- Target Directory Info ---
    dir_frame = tk.Frame(card, bg=bg_panel, padx=9, pady=5)
    dir_frame.pack(fill="x", pady=(0, 9))
    tk.Label(
        dir_frame,
        text="保存目录:",
        bg=bg_panel,
        fg=fg_sub,
        font=("Microsoft YaHei UI", 8),
    ).pack(side="left")
    tk.Label(
        dir_frame,
        text=_elide_middle(str(target_dir), 46),
        bg=bg_panel,
        fg=fg_main,
        font=("Consolas", 8),
    ).pack(side="left", padx=(6, 0))

    # --- Filename Input Row ---
    input_wrap = tk.Frame(card, bg=border_col, padx=1, pady=1)
    input_wrap.pack(fill="x")
    input_inner = tk.Frame(input_wrap, bg=bg_input)
    input_inner.pack(fill="x")

    name_var = tk.StringVar(value=default_stem)
    entry = tk.Entry(
        input_inner,
        textvariable=name_var,
        bg=bg_input,
        fg=fg_main,
        insertbackground=rose,
        selectbackground="#E11D48",
        selectforeground="#FFFFFF",
        relief="flat",
        bd=0,
        font=("Consolas", 10),
    )
    entry.pack(side="left", fill="x", expand=True, padx=(10, 4), pady=7)

    tk.Label(
        input_inner,
        text=".png",
        bg=bg_input,
        fg=rose,
        font=("Consolas", 10, "bold"),
        padx=10,
    ).pack(side="right")

    # --- Live Validation Hint ---
    hint_lbl = tk.Label(
        card,
        text="输入名称后按 Enter 保存，Esc 取消",
        bg=bg_card,
        fg=fg_sub,
        font=("Microsoft YaHei UI", 8),
        anchor="w",
    )
    hint_lbl.pack(fill="x", pady=(5, 10))

    def refresh_hint(*_args):
        clean, err = validate_stem(name_var.get())
        if err:
            hint_lbl.configure(text=err, fg=rose)
            save_btn.configure(bg=btn_idle_bg, fg=fg_sub)
            return
        save_btn.configure(bg=btn_rose_bg, fg="#FFFFFF")
        dest_plain = target_dir / f"{clean}.png"
        if dest_plain.exists():
            dedup = make_unique_path(target_dir, clean, ".png")
            hint_lbl.configure(text=f"已存在同名文件，将自动保存为: {dedup.name}", fg=orange)
        else:
            hint_lbl.configure(text=f"将保存为: {dest_plain.name} (无损 PNG)", fg=fg_sub)

    name_var.trace_add("write", refresh_hint)

    def on_confirm(_ev=None):
        clean, err = validate_stem(name_var.get())
        if err:
            hint_lbl.configure(text=err, fg=rose)
            entry.focus_set()
            return
        result[0] = make_unique_path(target_dir, clean, ".png")
        root.destroy()

    # --- Footer Buttons ---
    footer = tk.Frame(card, bg=bg_card)
    footer.pack(fill="x")

    cancel_btn = tk.Label(
        footer,
        text="取消 (Esc)",
        bg=btn_idle_bg,
        fg=fg_main,
        font=("Microsoft YaHei UI", 9),
        padx=14,
        pady=5,
        cursor="hand2",
    )
    cancel_btn.pack(side="left")
    cancel_btn.bind("<Button-1>", on_cancel)
    cancel_btn.bind("<Enter>", lambda _e: cancel_btn.configure(bg=btn_idle_hv))
    cancel_btn.bind("<Leave>", lambda _e: cancel_btn.configure(bg=btn_idle_bg))

    save_btn = tk.Label(
        footer,
        text="保存 PNG (Enter)",
        bg=btn_rose_bg,
        fg="#FFFFFF",
        font=("Microsoft YaHei UI", 9, "bold"),
        padx=16,
        pady=5,
        cursor="hand2",
    )
    save_btn.pack(side="right")
    save_btn.bind("<Button-1>", on_confirm)
    save_btn.bind("<Enter>", lambda _e: save_btn.configure(bg=btn_rose_hv))
    save_btn.bind("<Leave>", lambda _e: refresh_hint())

    refresh_hint()

    root.bind("<Return>", on_confirm)
    root.bind("<Escape>", on_cancel)
    root.protocol("WM_DELETE_WINDOW", on_cancel)

    # Position on the target monitor work area
    root.update_idletasks()
    win_w = max(430, root.winfo_reqwidth())
    win_h = root.winfo_reqheight()
    ax, ay, (wL, wT, wR, wB) = get_monitor_work_area(anchor_x, anchor_y)
    pos_x = max(wL + 16, min(ax - win_w // 2, wR - win_w - 16))
    pos_y = max(wT + 16, min(ay - win_h // 2, wB - win_h - 16))
    root.geometry(f"{win_w}x{win_h}+{pos_x}+{pos_y}")

    root.deiconify()
    root.update_idletasks()

    try:
        wid = root.winfo_id()
        parent = user32.GetParent(wid)
        hwnd = parent if parent else wid
        _apply_win11_round_corners(hwnd)
        user32.SetForegroundWindow(hwnd)
    except Exception:
        pass

    root.lift()
    root.focus_force()
    entry.focus_set()
    entry.selection_range(0, "end")
    entry.icursor("end")

    try:
        root.mainloop()
    finally:
        thumb_ref[0] = None
        _active_root = None

    return result[0]