# -*- coding: utf-8 -*-
"""
Toast Notification Helpers:
1. Non-blocking Hotkey-R notification_server integration (127.0.0.1:15057)
2. Standalone dark-themed floating toast fallback (shows copied template & items)
"""

import json
import os
import threading
import tkinter as tk
import urllib.request
from typing import List

from .config import NOTIFICATION_PORT


def send_companion_toast(text: str, duration: int = 2000, tip_type: str = "success") -> bool:
    """Send toast to Hotkey-R notification_server if available. Returns True on HTTP 200."""
    payload = json.dumps(
        {"text": text, "duration": duration, "type": tip_type},
        ensure_ascii=False,
    ).encode("utf-8")
    req = urllib.request.Request(
        f"http://127.0.0.1:{NOTIFICATION_PORT}/toast",
        data=payload,
        headers={"Content-Type": "application/json; charset=utf-8"},
        method="POST",
    )
    try:
        with urllib.request.urlopen(req, timeout=0.25) as resp:
            return resp.status == 200
    except Exception:
        return False


def send_companion_toast_async(text: str, duration: int = 2000, tip_type: str = "success") -> None:
    threading.Thread(
        target=send_companion_toast,
        args=(text, duration, tip_type),
        daemon=True,
    ).start()


def show_floating_toast(
    title: str,
    root_name: str,
    items_list: List[str],
    timeout_ms: int = 2600,
) -> None:
    """Centered dark-themed floating toast listing copied template items."""
    root = tk.Tk()
    root.overrideredirect(True)
    root.attributes("-topmost", True)
    root.attributes("-alpha", 0.96)

    c_bg_main = "#18181B"
    c_bg_panel = "#111116"
    c_border = "#E11D48"
    c_title = "#FB7185"
    c_template = "#FB923C"
    c_count = "#A1A1AA"
    c_file_text = "#F4F4F5"
    c_dir_icon = "#FBBF24"
    c_file_icon = "#93C5FD"

    outer_frame = tk.Frame(
        root,
        bg=c_bg_main,
        highlightbackground=c_border,
        highlightthickness=1,
        padx=20,
        pady=15,
    )
    outer_frame.pack(fill="both", expand=True)

    lbl_title = tk.Label(
        outer_frame,
        text=f"\U0001F4CB  {title}",
        font=("Consolas", 11, "bold"),
        fg=c_title,
        bg=c_bg_main,
        anchor="w",
    )
    lbl_title.pack(fill="x")

    lbl_root = tk.Label(
        outer_frame,
        text=f"Template: {root_name}",
        font=("Consolas", 11, "bold"),
        fg=c_template,
        bg=c_bg_main,
        anchor="w",
    )
    lbl_root.pack(fill="x", pady=(6, 2))

    lbl_count = tk.Label(
        outer_frame,
        text=f"Items copied: {len(items_list)}",
        font=("Consolas", 9),
        fg=c_count,
        bg=c_bg_main,
        anchor="w",
    )
    lbl_count.pack(fill="x")

    div_line = tk.Frame(outer_frame, height=1, bg="#27272A")
    div_line.pack(fill="x", pady=(8, 8))

    list_panel = tk.Frame(
        outer_frame,
        bg=c_bg_panel,
        padx=12,
        pady=10,
        highlightbackground="#27272A",
        highlightthickness=1,
    )
    list_panel.pack(fill="both", expand=True)

    icon_dir = "\U0001F4C1"
    icon_file = "\U0001F4C4"

    for item in items_list[:7]:
        is_dir = os.path.isdir(item)
        name = os.path.basename(item) or item
        icon_str = icon_dir if is_dir else icon_file
        icon_color = c_dir_icon if is_dir else c_file_icon

        row = tk.Frame(list_panel, bg=c_bg_panel)
        row.pack(fill="x", pady=1)

        lbl_icon = tk.Label(
            row,
            text=icon_str,
            font=("Segoe UI Emoji", 9),
            fg=icon_color,
            bg=c_bg_panel,
        )
        lbl_icon.pack(side="left")

        lbl_name = tk.Label(
            row,
            text=f" {name}",
            font=("Consolas", 9),
            fg=c_file_text,
            bg=c_bg_panel,
            anchor="w",
        )
        lbl_name.pack(side="left", fill="x", expand=True)

    if len(items_list) > 7:
        lbl_more = tk.Label(
            list_panel,
            text=f"... and {len(items_list) - 7} more items",
            font=("Consolas", 8, "italic"),
            fg="#71717A",
            bg=c_bg_panel,
            anchor="w",
        )
        lbl_more.pack(fill="x", pady=(4, 0))

    root.bind("<Button-1>", lambda _e: root.destroy())
    root.bind("<Escape>", lambda _e: root.destroy())

    root.update_idletasks()
    win_w = root.winfo_reqwidth()
    win_h = root.winfo_reqheight()
    screen_w = root.winfo_screenwidth()
    screen_h = root.winfo_screenheight()
    pos_x = (screen_w - win_w) // 2
    pos_y = (screen_h - win_h) // 2
    root.geometry(f"{win_w}x{win_h}+{pos_x}+{pos_y}")

    root.after(timeout_ms, root.destroy)
    root.mainloop()
