# -*- coding: utf-8 -*-
"""
Warm Cream 暖调配置中心面板 (GUI)
支持中英双语即时切换、API Key 管理与连通性测试、自定义提示词模板持久化
"""
import threading
import tkinter as tk
from tkinter import ttk, messagebox, scrolledtext, simpledialog
from typing import Callable, Optional

import requests

from .config_manager import ConfigManager, PresetManager, DEFAULT_CONFIG
from .i18n import tr, DEFAULT_PROMPT_ZH, DEFAULT_PROMPT_EN
from .platform_utils import WindowsPlatform


class SettingsDialog:
    """Warm Cream 暖白卡片风格配置中心"""

    _active_window: Optional[tk.Tk] = None

    BG_WINDOW = "#FAF7F0"
    BG_CARD = "#FFFFFF"
    BORDER_COL = "#E8E2D5"
    TEXT_MAIN = "#2E2A25"
    TEXT_MUTED = "#78716C"

    ACCENT_GOLD_BG = "#F5B838"
    ACCENT_GOLD_FG = "#382400"

    BADGE_BG_GOLD = "#FEF3C7"
    BADGE_FG_GOLD = "#92400E"
    BADGE_BG_PURPLE = "#F3E8FF"
    BADGE_FG_PURPLE = "#6B21A8"
    BADGE_BG_GREEN = "#DCFCE7"
    BADGE_FG_GREEN = "#166534"

    @classmethod
    def open_dialog(
        cls,
        config_mgr: ConfigManager,
        preset_mgr: PresetManager,
        port: int,
        on_saved_cb: Optional[Callable[[], None]] = None,
    ):
        if cls._active_window:
            try:
                cls._active_window.deiconify()
                cls._active_window.lift()
                cls._active_window.focus_force()
                return
            except Exception:
                cls._active_window = None

        threading.Thread(
            target=cls._build_gui,
            args=(config_mgr, preset_mgr, port, on_saved_cb),
            daemon=True,
        ).start()

    @classmethod
    def _build_gui(
        cls,
        config_mgr: ConfigManager,
        preset_mgr: PresetManager,
        port: int,
        on_saved_cb: Optional[Callable[[], None]] = None,
    ):
        lang = config_mgr.lang
        root = tk.Tk()
        cls._active_window = root

        root.title(tr("window_title", lang))
        root.attributes("-topmost", True)
        root.configure(bg=cls.BG_WINDOW)

        win_w, win_h = 760, 720
        sw = root.winfo_screenwidth()
        sh = root.winfo_screenheight()
        pos_x = (sw - win_w) // 2
        pos_y = (sh - win_h) // 2
        root.geometry(f"{win_w}x{win_h}+{pos_x}+{pos_y}")
        root.minsize(640, 580)

        # --- 顶部标题栏与语言切换 ---
        header_frame = tk.Frame(root, bg=cls.BG_WINDOW)
        header_frame.pack(fill=tk.X, padx=22, pady=(18, 12))

        tk.Label(
            header_frame,
            text="Replace Studio",
            font=("Georgia", 16, "bold"),
            bg=cls.BG_WINDOW,
            fg=cls.TEXT_MAIN,
        ).pack(side=tk.LEFT)

        tk.Label(
            header_frame,
            text=tr("studio_subtitle", lang),
            font=("Microsoft YaHei UI", 9),
            bg=cls.BG_WINDOW,
            fg=cls.TEXT_MUTED,
        ).pack(side=tk.LEFT, padx=(8, 0), pady=(4, 0))

        def switch_ui_language():
            next_lang = "en_US" if lang == "zh_CN" else "zh_CN"
            config_mgr.save_settings(new_ui_lang=next_lang)
            if on_saved_cb:
                on_saved_cb()
            cls._active_window = None
            root.destroy()
            cls.open_dialog(config_mgr, preset_mgr, port, on_saved_cb)

        tk.Button(
            header_frame,
            text=tr("lang_toggle_btn", lang),
            command=switch_ui_language,
            font=("Microsoft YaHei UI", 8, "bold"),
            bg=cls.BG_CARD,
            fg=cls.TEXT_MAIN,
            relief=tk.SOLID,
            bd=1,
            padx=8,
            pady=2,
            cursor="hand2",
        ).pack(side=tk.RIGHT, padx=(6, 0))

        tk.Label(
            header_frame,
            text=f"Port: {port}",
            font=("Segoe UI", 8, "bold"),
            bg=cls.BADGE_BG_GOLD,
            fg=cls.BADGE_FG_GOLD,
            padx=10,
            pady=3,
        ).pack(side=tk.RIGHT)

        tk.Label(
            header_frame,
            text=str(config_mgr.get("model_translate", "deepseek-chat")),
            font=("Segoe UI", 8, "bold"),
            bg=cls.BADGE_BG_PURPLE,
            fg=cls.BADGE_FG_PURPLE,
            padx=10,
            pady=3,
        ).pack(side=tk.RIGHT, padx=6)

        # ======================================================================
        # 【卡片一：API 凭据与端点配置】
        # ======================================================================
        api_card = tk.Frame(root, bg=cls.BG_CARD, highlightthickness=1, highlightbackground=cls.BORDER_COL)
        api_card.pack(fill=tk.X, padx=20, pady=(0, 10))

        api_header = tk.Frame(api_card, bg=cls.BG_CARD)
        api_header.pack(fill=tk.X, padx=14, pady=(10, 6))

        tk.Label(
            api_header,
            text=tr("api_card_title", lang),
            font=("Microsoft YaHei UI", 9, "bold"),
            bg=cls.BG_CARD,
            fg=cls.TEXT_MAIN,
        ).pack(side=tk.LEFT)

        tk.Label(
            api_header,
            text=tr("api_sync_hint", lang),
            font=("Microsoft YaHei UI", 8),
            bg=cls.BG_CARD,
            fg=cls.TEXT_MUTED,
        ).pack(side=tk.RIGHT)

        # Row 1: API Key
        api_input_frame = tk.Frame(api_card, bg=cls.BG_CARD)
        api_input_frame.pack(fill=tk.X, padx=14, pady=(0, 8))

        tk.Label(
            api_input_frame,
            text=tr("api_key_label", lang),
            font=("Microsoft YaHei UI", 8, "bold"),
            bg=cls.BG_CARD,
            fg=cls.TEXT_MUTED,
            width=9,
            anchor="w",
        ).pack(side=tk.LEFT)

        cur_key = str(config_mgr.get("api_key", "")).strip()
        api_entry = tk.Entry(
            api_input_frame,
            font=("Segoe UI", 9),
            bg="#FAF9F6",
            fg=cls.TEXT_MAIN,
            relief=tk.SOLID,
            bd=1,
            show="•",
        )
        api_entry.insert(0, cur_key)
        api_entry.pack(side=tk.LEFT, fill=tk.X, expand=True, ipady=4, padx=(0, 8))

        is_masked = [True]

        def toggle_key_mask():
            if is_masked[0]:
                api_entry.config(show="")
                btn_mask.config(text=tr("btn_hide", lang))
                is_masked[0] = False
            else:
                api_entry.config(show="•")
                btn_mask.config(text=tr("btn_show", lang))
                is_masked[0] = True

        btn_mask = tk.Button(
            api_input_frame,
            text=tr("btn_show", lang),
            command=toggle_key_mask,
            font=("Microsoft YaHei UI", 8),
            bg=cls.BG_CARD,
            fg=cls.TEXT_MAIN,
            relief=tk.SOLID,
            bd=1,
            padx=8,
            cursor="hand2",
        )
        btn_mask.pack(side=tk.LEFT, padx=(0, 6))

        def test_api_connection():
            test_key = api_entry.get().strip()
            if not test_key:
                messagebox.showwarning(tr("warn_title", lang), tr("warn_empty_key", lang), parent=root)
                return

            btn_test.config(text=tr("btn_testing", lang), state=tk.DISABLED)
            raw_base = base_url_entry.get().strip() or "https://api.deepseek.com"
            test_model = model_entry.get().strip() or "deepseek-chat"

            def _async_test():
                base = raw_base.rstrip("/")
                if base.endswith("/chat/completions"):
                    endpoint = base
                elif base.endswith("/v1"):
                    endpoint = f"{base}/chat/completions"
                else:
                    endpoint = f"{base}/chat/completions"

                headers = {"Authorization": f"Bearer {test_key}", "Content-Type": "application/json"}
                payload = {
                    "model": test_model,
                    "messages": [{"role": "user", "content": "hi"}],
                    "max_tokens": 1,
                }
                try:
                    r = requests.post(endpoint, headers=headers, json=payload, timeout=6)
                    if r.status_code == 200:
                        root.after(0, lambda: messagebox.showinfo(tr("ok_title", lang), tr("test_ok_msg", lang), parent=root))
                    elif r.status_code == 401:
                        root.after(0, lambda: messagebox.showerror(tr("err_title", lang), tr("test_401_msg", lang), parent=root))
                    elif r.status_code == 402:
                        root.after(0, lambda: messagebox.showerror(tr("err_title", lang), tr("test_402_msg", lang), parent=root))
                    else:
                        root.after(
                            0,
                            lambda: messagebox.showerror(
                                tr("err_title", lang),
                                tr("test_err_status", lang, code=r.status_code, detail=r.text),
                                parent=root,
                            ),
                        )
                except Exception as err:
                    root.after(
                        0,
                        lambda: messagebox.showerror(
                            tr("err_title", lang),
                            tr("test_net_err", lang, err=err),
                            parent=root,
                        ),
                    )
                finally:
                    root.after(0, lambda: btn_test.config(text=tr("btn_test_api", lang), state=tk.NORMAL))

            threading.Thread(target=_async_test, daemon=True).start()

        btn_test = tk.Button(
            api_input_frame,
            text=tr("btn_test_api", lang),
            command=test_api_connection,
            font=("Microsoft YaHei UI", 8, "bold"),
            bg="#FAF9F6",
            fg=cls.TEXT_MAIN,
            relief=tk.SOLID,
            bd=1,
            padx=10,
            cursor="hand2",
        )
        btn_test.pack(side=tk.LEFT)

        # Row 2: Base URL & Model
        endpoint_frame = tk.Frame(api_card, bg=cls.BG_CARD)
        endpoint_frame.pack(fill=tk.X, padx=14, pady=(0, 12))

        tk.Label(
            endpoint_frame,
            text=tr("base_url_label", lang),
            font=("Microsoft YaHei UI", 8, "bold"),
            bg=cls.BG_CARD,
            fg=cls.TEXT_MUTED,
            width=9,
            anchor="w",
        ).pack(side=tk.LEFT)

        base_url_entry = tk.Entry(
            endpoint_frame,
            font=("Segoe UI", 9),
            bg="#FAF9F6",
            fg=cls.TEXT_MAIN,
            relief=tk.SOLID,
            bd=1,
        )
        base_url_entry.insert(0, str(config_mgr.get("base_url", DEFAULT_CONFIG["base_url"])))
        base_url_entry.pack(side=tk.LEFT, fill=tk.X, expand=True, ipady=3, padx=(0, 12))

        tk.Label(
            endpoint_frame,
            text=tr("model_label", lang),
            font=("Microsoft YaHei UI", 8, "bold"),
            bg=cls.BG_CARD,
            fg=cls.TEXT_MUTED,
        ).pack(side=tk.LEFT, padx=(0, 6))

        model_entry = tk.Entry(
            endpoint_frame,
            font=("Segoe UI", 9),
            bg="#FAF9F6",
            fg=cls.TEXT_MAIN,
            relief=tk.SOLID,
            bd=1,
            width=22,
        )
        model_entry.insert(0, str(config_mgr.get("model_translate", DEFAULT_CONFIG["model_translate"])))
        model_entry.pack(side=tk.LEFT, ipady=3)

        # ======================================================================
        # 【卡片二：系统提示词工作台】
        # ======================================================================
        prompt_card = tk.Frame(root, bg=cls.BG_CARD, highlightthickness=1, highlightbackground=cls.BORDER_COL)
        prompt_card.pack(fill=tk.BOTH, expand=True, padx=20, pady=(0, 10))

        p_header = tk.Frame(prompt_card, bg=cls.BG_CARD)
        p_header.pack(fill=tk.X, padx=14, pady=(10, 6))

        tk.Label(
            p_header,
            text=tr("prompt_card_title", lang),
            font=("Microsoft YaHei UI", 9, "bold"),
            bg=cls.BG_CARD,
            fg=cls.TEXT_MAIN,
        ).pack(side=tk.LEFT)

        char_count_lbl = tk.Label(
            p_header,
            text=tr("char_count", lang, count=0),
            font=("Microsoft YaHei UI", 8),
            bg=cls.BADGE_BG_GREEN,
            fg=cls.BADGE_FG_GREEN,
            padx=6,
            pady=2,
        )
        char_count_lbl.pack(side=tk.RIGHT)

        tools_frame = tk.Frame(prompt_card, bg=cls.BG_CARD)
        tools_frame.pack(fill=tk.X, padx=14, pady=(0, 6))

        tk.Label(
            tools_frame,
            text=tr("preset_label", lang),
            font=("Microsoft YaHei UI", 9),
            bg=cls.BG_CARD,
            fg=cls.TEXT_MUTED,
        ).pack(side=tk.LEFT)

        all_presets = preset_mgr.load_all_presets(lang)
        preset_cb = ttk.Combobox(
            tools_frame,
            values=list(all_presets.keys()),
            state="readonly",
            font=("Segoe UI", 9),
        )
        preset_cb.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=(6, 8))
        preset_cb.set(tr("preset_placeholder", lang))

        editor_container = tk.Frame(prompt_card, bg=cls.BG_CARD)
        editor_container.pack(fill=tk.BOTH, expand=True, padx=14, pady=(0, 10))

        text_editor = scrolledtext.ScrolledText(
            editor_container,
            wrap=tk.WORD,
            font=("Segoe UI", 10),
            bg="#FFFDF8",
            fg=cls.TEXT_MAIN,
            relief=tk.SOLID,
            bd=1,
            padx=12,
            pady=10,
            insertbackground="#000000",
        )
        text_editor.pack(fill=tk.BOTH, expand=True)

        default_prompt_for_lang = DEFAULT_PROMPT_EN if lang == "en_US" else DEFAULT_PROMPT_ZH
        current_prompt = config_mgr.get("prompt_translate", default_prompt_for_lang)
        text_editor.insert(tk.END, current_prompt)

        def update_char_counter(event=None):
            cnt = len(text_editor.get("1.0", tk.END).strip())
            char_count_lbl.config(text=tr("char_count", lang, count=cnt))

        text_editor.bind("<KeyRelease>", update_char_counter)
        update_char_counter()

        def on_preset_change(event):
            name = preset_cb.get()
            cur_presets = preset_mgr.load_all_presets(lang)
            if name in cur_presets:
                text_editor.delete("1.0", tk.END)
                text_editor.insert(tk.END, cur_presets[name])
                update_char_counter()

        preset_cb.bind("<<ComboboxSelected>>", on_preset_change)

        def refresh_preset_dropdown():
            cur = preset_mgr.load_all_presets(lang)
            preset_cb["values"] = list(cur.keys())

        def save_as_custom_preset():
            content = text_editor.get("1.0", tk.END).strip()
            if not content:
                messagebox.showwarning(tr("warn_title", lang), tr("warn_empty_preset", lang), parent=root)
                return
            name = simpledialog.askstring(tr("ask_preset_title", lang), tr("ask_preset_prompt", lang), parent=root)
            if name and name.strip():
                if preset_mgr.save_user_preset(name.strip(), content):
                    refresh_preset_dropdown()
                    preset_cb.set(f"⭐ {name.strip()}")
                    messagebox.showinfo(tr("ok_title", lang), tr("preset_saved_msg", lang, name=name.strip()), parent=root)

        def delete_selected_preset():
            curr = preset_cb.get()
            if not curr.startswith("⭐ "):
                messagebox.showwarning(tr("warn_title", lang), tr("warn_builtin_readonly", lang), parent=root)
                return
            if messagebox.askyesno(tr("confirm_del_title", lang), tr("confirm_del_msg", lang, name=curr), parent=root):
                if preset_mgr.delete_user_preset(curr):
                    refresh_preset_dropdown()
                    preset_cb.set(tr("preset_placeholder", lang))
                    messagebox.showinfo(tr("ok_title", lang), tr("preset_deleted_msg", lang), parent=root)

        tk.Button(
            tools_frame,
            text=tr("btn_add_preset", lang),
            command=save_as_custom_preset,
            font=("Microsoft YaHei UI", 8),
            bg=cls.BG_CARD,
            fg=cls.TEXT_MAIN,
            relief=tk.SOLID,
            bd=1,
            padx=8,
            cursor="hand2",
        ).pack(side=tk.LEFT, padx=(0, 4))

        tk.Button(
            tools_frame,
            text=tr("btn_del_preset", lang),
            command=delete_selected_preset,
            font=("Microsoft YaHei UI", 8),
            bg=cls.BG_CARD,
            fg="#B91C1C",
            relief=tk.SOLID,
            bd=1,
            padx=6,
            cursor="hand2",
        ).pack(side=tk.LEFT, padx=(0, 4))

        def reset_default():
            text_editor.delete("1.0", tk.END)
            text_editor.insert(tk.END, default_prompt_for_lang)
            update_char_counter()

        tk.Button(
            tools_frame,
            text=tr("btn_reset_default", lang),
            command=reset_default,
            font=("Microsoft YaHei UI", 8),
            bg=cls.BG_CARD,
            fg=cls.TEXT_MUTED,
            relief=tk.SOLID,
            bd=1,
            padx=6,
            cursor="hand2",
        ).pack(side=tk.LEFT)

        # ======================================================================
        # 【底部：操作栏】
        # ======================================================================
        action_frame = tk.Frame(root, bg=cls.BG_WINDOW)
        action_frame.pack(fill=tk.X, padx=22, pady=(0, 16))

        tk.Label(
            action_frame,
            text=tr("shortcut_hint", lang),
            font=("Microsoft YaHei UI", 8),
            bg=cls.BG_WINDOW,
            fg=cls.TEXT_MUTED,
        ).pack(side=tk.LEFT)

        def on_close():
            cls._active_window = None
            root.destroy()

        def do_save(event=None):
            new_k = api_entry.get().strip()
            new_u = base_url_entry.get().strip()
            new_m = model_entry.get().strip()
            new_p = text_editor.get("1.0", tk.END).strip()

            if not new_p:
                messagebox.showwarning(tr("warn_title", lang), tr("warn_empty_prompt", lang), parent=root)
                return

            if config_mgr.save_settings(
                new_api_key=new_k,
                new_prompt=new_p,
                new_base_url=new_u,
                new_model=new_m,
            ):
                if on_saved_cb:
                    on_saved_cb()
                WindowsPlatform.show_ahk_bubble(tr("bubble_saved", lang))
                on_close()
            else:
                messagebox.showerror(tr("err_title", lang), tr("err_save_failed", lang), parent=root)

        tk.Button(
            action_frame,
            text=tr("btn_save", lang),
            command=do_save,
            font=("Microsoft YaHei UI", 9, "bold"),
            bg=cls.ACCENT_GOLD_BG,
            fg=cls.ACCENT_GOLD_FG,
            relief=tk.FLAT,
            padx=18,
            pady=6,
            cursor="hand2",
        ).pack(side=tk.RIGHT, padx=(8, 0))

        tk.Button(
            action_frame,
            text=tr("btn_close", lang),
            command=on_close,
            font=("Microsoft YaHei UI", 9),
            bg=cls.BG_CARD,
            fg=cls.TEXT_MAIN,
            relief=tk.SOLID,
            bd=1,
            padx=14,
            pady=5,
            cursor="hand2",
        ).pack(side=tk.RIGHT)

        root.bind("<Control-Return>", do_save)
        root.bind("<Control-s>", do_save)
        root.bind("<Escape>", lambda e: on_close())
        root.protocol("WM_DELETE_WINDOW", on_close)

        text_editor.focus_set()
        root.mainloop()