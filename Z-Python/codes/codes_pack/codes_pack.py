import os
import sys
import re
import time
import struct
import subprocess
from pathlib import Path
from datetime import datetime
import tkinter as tk
from tkinter import ttk, filedialog, messagebox
import tkinter.font as tkfont

# ==================== 1. Windows 高清 DPI 缩放适配 ====================
try:
    import ctypes
    ctypes.windll.shcore.SetProcessDpiAwareness(2)
except Exception:
    try:
        ctypes.windll.user32.SetProcessDPIAware()
    except Exception:
        pass

# ==================== 2. 真实桌面与初始基准目录解析 ====================
def get_desktop_path() -> Path:
    """获取 Windows 真实桌面路径（适配 OneDrive 重定向与多语言路径）"""
    try:
        import winreg
        key = winreg.OpenKey(
            winreg.HKEY_CURRENT_USER,
            r"Software\Microsoft\Windows\CurrentVersion\Explorer\User Shell Folders"
        )
        desktop_val, _ = winreg.QueryValueEx(key, "Desktop")
        desktop_path = Path(os.path.expandvars(desktop_val))
        if desktop_path.exists():
            return desktop_path
    except Exception:
        pass

    for p in [Path.home() / "Desktop", Path.home() / "桌面"]:
        if p.exists():
            return p
    return Path.home() / "Desktop"

def get_initial_dir() -> Path:
    """获取初始根路径：优先读取命令行参数（如 AHK 传递），其次默认为系统桌面"""
    if len(sys.argv) > 1 and sys.argv[1].strip():
        raw_arg = sys.argv[1].strip().strip('"\'')
        candidate = Path(raw_arg).resolve()
        if candidate.is_dir():
            return candidate
        elif candidate.is_file():
            return candidate.parent
    return get_desktop_path()

# ==================== 3. 剪贴板文件对象写入 (CF_HDROP, 修复 64 位指针截断) ====================
def copy_file_object_to_clipboard(file_path: Path) -> bool:
    """
    将文件路径对象以 CF_HDROP 格式打包写入 Windows 系统剪贴板。
    显式声明 64 位 ctypes 签名，防止 64 位内存句柄截断，并添加多进程冲突重试机制。
    """
    if not file_path.exists():
        return False
    try:
        import ctypes
        from ctypes import wintypes

        CF_HDROP = 15
        GHND = 0x0042  # GMEM_MOVEABLE (0x0002) | GMEM_ZEROINIT (0x0040)

        user32 = ctypes.windll.user32
        kernel32 = ctypes.windll.kernel32

        # 显式定义 64 位 API 签名
        kernel32.GlobalAlloc.argtypes = [wintypes.UINT, ctypes.c_size_t]
        kernel32.GlobalAlloc.restype = wintypes.HGLOBAL

        kernel32.GlobalLock.argtypes = [wintypes.HGLOBAL]
        kernel32.GlobalLock.restype = ctypes.c_void_p

        kernel32.GlobalUnlock.argtypes = [wintypes.HGLOBAL]
        kernel32.GlobalUnlock.restype = wintypes.BOOL

        kernel32.GlobalFree.argtypes = [wintypes.HGLOBAL]
        kernel32.GlobalFree.restype = wintypes.HGLOBAL

        user32.OpenClipboard.argtypes = [wintypes.HWND]
        user32.OpenClipboard.restype = wintypes.BOOL

        user32.EmptyClipboard.argtypes = []
        user32.EmptyClipboard.restype = wintypes.BOOL

        user32.SetClipboardData.argtypes = [wintypes.UINT, wintypes.HANDLE]
        user32.SetClipboardData.restype = wintypes.HANDLE

        user32.CloseClipboard.argtypes = []
        user32.CloseClipboard.restype = wintypes.BOOL

        resolved_path = str(file_path.resolve())
        # DROPFILES 结构体: DWORD pFiles=20, POINT pt=(0,0), BOOL fNC=0, BOOL fWide=1
        header = struct.pack("<5I", 20, 0, 0, 0, 1)
        file_bytes = header + (resolved_path + "\0\0").encode("utf-16-le")

        # 重试获取剪贴板占用权
        opened = False
        for _ in range(6):
            if user32.OpenClipboard(None):
                opened = True
                break
            time.sleep(0.04)

        if not opened:
            return False

        try:
            user32.EmptyClipboard()
            h_mem = kernel32.GlobalAlloc(GHND, len(file_bytes))
            if not h_mem:
                return False

            p_mem = kernel32.GlobalLock(h_mem)
            if not p_mem:
                kernel32.GlobalFree(h_mem)
                return False

            ctypes.memmove(p_mem, file_bytes, len(file_bytes))
            kernel32.GlobalUnlock(h_mem)

            if not user32.SetClipboardData(CF_HDROP, h_mem):
                kernel32.GlobalFree(h_mem)
                return False
            return True
        finally:
            user32.CloseClipboard()
    except Exception:
        return False

# ==================== 4. 配色与风格系统 (Warm Minimalist & Natural) ====================
COLOR_BG = "#F9F6F0"            # 柔和暖奶油色底色
COLOR_CARD = "#FFFFFF"          # 纯白卡片底色
COLOR_BORDER = "#EDE7DE"        # 柔润边框色

COLOR_YELLOW = "#F7C948"        # 暖金黄
COLOR_YELLOW_HOVER = "#ECC03F"  # 暖金黄悬浮态
COLOR_DARK = "#211E1C"          # 杂志深炭黑
COLOR_MUTED = "#7A736C"         # 暖灰石褐次要文字

COLOR_PEACH_BG = "#FDF0EA"      # 陶土桃粉底色
COLOR_PEACH_TXT = "#CB5A38"     # 陶土橙红文字
COLOR_MINT_BG = "#EBF4EF"       # 鼠尾草薄荷底色
COLOR_MINT_TXT = "#3C7A5E"      # 薄荷绿文字
COLOR_LAVENDER_BG = "#F3EDF9"   # 丁香淡紫底色
COLOR_LAVENDER_TXT = "#734D9E"  # 丁香紫文字

IGNORE_DIRS = {
    ".git", "node_modules", "dist", "build", "__pycache__",
    ".venv", "venv", ".idea", ".vscode", "target", "codes_pack",
    ".next", ".nuxt", "bin", "obj", ".turbo", "coverage"
}

LANG_MAP = {
    ".py": "python", ".js": "javascript", ".ts": "typescript",
    ".tsx": "tsx", ".jsx": "jsx", ".vue": "vue", ".html": "html",
    ".css": "css", ".scss": "scss", ".go": "go", ".java": "java",
    ".c": "c", ".cpp": "cpp", ".rs": "rust", ".sql": "sql",
    ".sh": "bash", ".json": "json", ".yaml": "yaml", ".yml": "yaml",
    ".md": "markdown", ".xml": "xml", ".toml": "toml", ".txt": "text",
    ".ahk": "autohotkey", ".bat": "bat", ".cmd": "bat", ".ps1": "powershell"
}

FONT_SERIF = "Times New Roman"
FONT_CODE = "Consolas"

# ==================== 5. 简约圆角交互控件 ====================
class SmoothButton(tk.Canvas):
    """自绘制圆角按钮，支持边框与悬浮渐变"""
    def __init__(self, parent, text, command=None, width=120, height=32, radius=8,
                 bg_color=COLOR_YELLOW, hover_color=COLOR_YELLOW_HOVER, fg_color=COLOR_DARK,
                 outline_color=None, font=(FONT_SERIF, 9, "bold"), **kwargs):
        super().__init__(parent, width=width, height=height, bg=parent["bg"],
                         highlightthickness=0, **kwargs)
        self.command = command
        self.radius = radius
        self.bg_color = bg_color
        self.hover_color = hover_color
        self.fg_color = fg_color
        self.outline_color = outline_color
        self.text = text
        self.font = font
        self.w = width
        self.h = height

        self.bind("<Enter>", lambda e: self.draw(self.hover_color))
        self.bind("<Leave>", lambda e: self.draw(self.bg_color))
        self.bind("<Button-1>", lambda e: self.command() if self.command else None)
        self.config(cursor="hand2")
        self.draw(self.bg_color)

    def draw(self, fill):
        self.delete("all")
        r, w, h = self.radius, self.w, self.h
        outline = self.outline_color or fill
        self._render_rect(0, 0, w, h, r, outline)
        if self.outline_color and self.outline_color != fill:
            self._render_rect(1, 1, w - 1, h - 1, max(1, r - 1), fill)
        self.create_text(w / 2, h / 2, text=self.text, fill=self.fg_color, font=self.font)

    def _render_rect(self, x1, y1, x2, y2, r, fill):
        d = 2 * r
        self.create_arc(x1, y1, x1 + d, y1 + d, start=90, extent=90, fill=fill, outline=fill)
        self.create_arc(x2 - d, y1, x2, y1 + d, start=0, extent=90, fill=fill, outline=fill)
        self.create_arc(x1, y2 - d, x1 + d, y2, start=180, extent=90, fill=fill, outline=fill)
        self.create_arc(x2 - d, y2 - d, x2, y2, start=270, extent=90, fill=fill, outline=fill)
        self.create_rectangle(x1 + r, y1, x2 - r, y2, fill=fill, outline=fill)
        self.create_rectangle(x1, y1 + r, x2, y2 - r, fill=fill, outline=fill)


class PillBadge(tk.Canvas):
    """状态与统计胶囊标签 (Pill Badges)"""
    def __init__(self, parent, text="", bg_color=COLOR_YELLOW, fg_color=COLOR_DARK,
                 outline_color=None, font=(FONT_SERIF, 9, "bold"), radius=8, height=26, **kwargs):
        super().__init__(parent, bg=parent["bg"], highlightthickness=0, **kwargs)
        self.bg_color = bg_color
        self.fg_color = fg_color
        self.outline_color = outline_color
        self.font = font
        self.radius = radius
        self.h = height
        self.render(text)

    def render(self, text):
        self.delete("all")
        f = tkfont.Font(font=self.font)
        tw = f.measure(text)
        w = max(50, tw + 20)
        self.config(width=w, height=self.h)

        r = self.radius
        fill = self.bg_color
        outline = self.outline_color or fill
        self._render_rect(0, 0, w, self.h, r, outline)
        if self.outline_color and self.outline_color != fill:
            self._render_rect(1, 1, w - 1, self.h - 1, max(1, r - 1), fill)
        self.create_text(w / 2, self.h / 2, text=text, fill=self.fg_color, font=self.font)

    def _render_rect(self, x1, y1, x2, y2, r, fill):
        d = 2 * r
        self.create_arc(x1, y1, x1 + d, y1 + d, start=90, extent=90, fill=fill, outline=fill)
        self.create_arc(x2 - d, y1, x2, y1 + d, start=0, extent=90, fill=fill, outline=fill)
        self.create_arc(x1, y2 - d, x1 + d, y2, start=180, extent=90, fill=fill, outline=fill)
        self.create_arc(x2 - d, y2 - d, x2, y2, start=270, extent=90, fill=fill, outline=fill)
        self.create_rectangle(x1 + r, y1, x2 - r, y2, fill=fill, outline=fill)
        self.create_rectangle(x1, y1 + r, x2, y2 - r, fill=fill, outline=fill)

# ==================== 6. 主程序工作台 ====================
class AlfreadCodePacker:
    def __init__(self, root):
        self.root = root
        self.root.title("CodeContext — Multi-Level Hierarchy Code Pack Studio")
        self.root.geometry("1020x730")
        self.root.minsize(860, 580)

        self.project_root = get_initial_dir()
        self.output_dir = get_desktop_path()
        self.output_dir.mkdir(parents=True, exist_ok=True)

        self.file_candidates = {}
        self.tree_nodes = {}

        self.last_generated_file = None
        self.next_file_name = self.calculate_next_filename()

        self.setup_ui()
        self.rebuild_tree_hierarchy()

    def calculate_next_filename(self) -> str:
        """根据当前 output_dir 动态计算序号：codes_pack_{序号}_{月-日}_{时.分}.md"""
        existing = list(self.output_dir.glob("codes_pack_*.md"))
        max_seq = 0
        pattern = re.compile(r"^codes_pack_(\d+)")
        for f in existing:
            match = pattern.match(f.stem)
            if match:
                try:
                    seq = int(match.group(1))
                    if seq > max_seq:
                        max_seq = seq
                except ValueError:
                    pass
        next_seq = max_seq + 1
        now = datetime.now()
        date_str = now.strftime("%m-%d")
        time_str = now.strftime("%H.%M")
        return f"codes_pack_{next_seq}_{date_str}_{time_str}.md"

    def setup_ui(self):
        self.root.configure(bg=COLOR_BG)

        # ---------------- TOP HEADER CARD ----------------
        top_card = tk.Frame(self.root, bg=COLOR_CARD, padx=18, pady=14,
                            highlightthickness=1, highlightbackground=COLOR_BORDER)
        top_card.pack(fill=tk.X, padx=18, pady=(16, 10))

        row1 = tk.Frame(top_card, bg=COLOR_CARD)
        row1.pack(fill=tk.X, pady=(0, 8))

        title_label = tk.Label(
            row1,
            text="Context Packager",
            font=(FONT_SERIF, 15, "bold"),
            fg=COLOR_DARK,
            bg=COLOR_CARD
        )
        title_label.pack(side=tk.LEFT)

        self.pill_target = PillBadge(
            row1,
            text=f"Target: {self.next_file_name}",
            bg_color=COLOR_YELLOW,
            fg_color=COLOR_DARK,
            radius=10,
            font=(FONT_SERIF, 9, "bold")
        )
        self.pill_target.pack(side=tk.RIGHT)

        row2 = tk.Frame(top_card, bg=COLOR_CARD)
        row2.pack(fill=tk.X, pady=(2, 0))

        tk.Label(row2, text="Root Workspace:", font=(FONT_SERIF, 9, "bold"), fg=COLOR_MUTED, bg=COLOR_CARD).pack(side=tk.LEFT)
        disp_root = str(self.project_root)
        if len(disp_root) > 40:
            disp_root = disp_root[:18] + " ... " + disp_root[-19:]
        self.lbl_root = tk.Label(row2, text=f" {disp_root} ", font=(FONT_CODE, 9), fg=COLOR_DARK, bg="#F5F1EB")
        self.lbl_root.pack(side=tk.LEFT, padx=(4, 16))

        tk.Label(row2, text="Export To:", font=(FONT_SERIF, 9, "bold"), fg=COLOR_MUTED, bg=COLOR_CARD).pack(side=tk.LEFT)
        self.lbl_output_dir = tk.Label(row2, text="", font=(FONT_CODE, 9), fg=COLOR_PEACH_TXT, bg=COLOR_PEACH_BG)
        self.lbl_output_dir.pack(side=tk.LEFT, padx=(4, 8))
        self.update_output_dir_label()

        SmoothButton(row2, text="Change", command=self.change_output_directory,
                     bg_color=COLOR_CARD, hover_color="#FAF3E6", fg_color=COLOR_DARK,
                     outline_color=COLOR_BORDER, width=68, height=24, radius=6,
                     font=(FONT_SERIF, 8, "bold")).pack(side=tk.LEFT)

        # ---------------- CENTER TREEVIEW CARD ----------------
        center_card = tk.Frame(self.root, bg=COLOR_CARD, padx=16, pady=12,
                               highlightthickness=1, highlightbackground=COLOR_BORDER)
        center_card.pack(fill=tk.BOTH, expand=True, padx=18, pady=0)

        stats_bar = tk.Frame(center_card, bg=COLOR_CARD)
        stats_bar.pack(fill=tk.X, pady=(0, 10))

        sub_title = tk.Label(
            stats_bar,
            text="Directory & File Hierarchy (Collapsible)",
            font=(FONT_SERIF, 11, "bold"),
            fg=COLOR_DARK,
            bg=COLOR_CARD
        )
        sub_title.pack(side=tk.LEFT)

        self.pill_tokens = PillBadge(stats_bar, text="Tokens: ~0", bg_color=COLOR_PEACH_BG, fg_color=COLOR_PEACH_TXT, outline_color=COLOR_BORDER)
        self.pill_tokens.pack(side=tk.RIGHT, padx=(4, 0))

        self.pill_lines = PillBadge(stats_bar, text="Lines: 0", bg_color=COLOR_MINT_BG, fg_color=COLOR_MINT_TXT, outline_color=COLOR_BORDER)
        self.pill_lines.pack(side=tk.RIGHT, padx=(4, 0))

        self.pill_count = PillBadge(stats_bar, text="Selected: 0 / 0", bg_color=COLOR_LAVENDER_BG, fg_color=COLOR_LAVENDER_TXT, outline_color=COLOR_BORDER)
        self.pill_count.pack(side=tk.RIGHT, padx=(4, 0))

        style = ttk.Style()
        style.theme_use("clam")
        style.configure("Treeview.Heading",
                        background="#FAF7F2",
                        foreground=COLOR_DARK,
                        font=(FONT_SERIF, 9, "bold"),
                        relief="flat")
        style.configure("Treeview",
                        rowheight=26,
                        background=COLOR_CARD,
                        fieldbackground=COLOR_CARD,
                        foreground=COLOR_DARK,
                        font=(FONT_CODE, 9),
                        borderwidth=0)
        style.map("Treeview",
                  background=[('selected', "#F4ECE1")],
                  foreground=[('selected', COLOR_DARK)])

        cols = ("status", "lines", "size", "type")
        self.tree = ttk.Treeview(center_card, columns=cols, show="tree headings", selectmode="extended")

        self.tree.heading("#0", text="  Folder & File Structure (A-Z)", anchor="w")
        self.tree.heading("status", text="Include", anchor="center")
        self.tree.heading("lines", text="Lines", anchor="e")
        self.tree.heading("size", text="Size", anchor="e")
        self.tree.heading("type", text="Type", anchor="center")

        self.tree.column("#0", width=460, anchor="w")
        self.tree.column("status", width=95, anchor="center")
        self.tree.column("lines", width=75, anchor="e")
        self.tree.column("size", width=80, anchor="e")
        self.tree.column("type", width=75, anchor="center")

        self.tree.tag_configure("dir", font=(FONT_SERIF, 9, "bold"), foreground=COLOR_DARK)
        self.tree.tag_configure("file_included", foreground=COLOR_DARK, font=(FONT_CODE, 9))
        self.tree.tag_configure("file_excluded", foreground="#A8A199", font=(FONT_CODE, 9))

        scrollbar_y = ttk.Scrollbar(center_card, orient=tk.VERTICAL, command=self.tree.yview)
        self.tree.configure(yscrollcommand=scrollbar_y.set)
        self.tree.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        scrollbar_y.pack(side=tk.RIGHT, fill=tk.Y)

        self.tree.bind("<Button-1>", self.on_tree_click)
        self.tree.bind("<Double-1>", self.on_tree_double_click)
        self.tree.bind("<space>", lambda e: self.toggle_selected_items())

        # ---------------- ACTION TOOLBAR ----------------
        action_bar = tk.Frame(self.root, bg=COLOR_BG)
        action_bar.pack(fill=tk.X, padx=18, pady=(8, 8))

        SmoothButton(action_bar, text="📁 Select Folder(s)", command=self.select_directories,
                     bg_color=COLOR_YELLOW, hover_color=COLOR_YELLOW_HOVER, fg_color=COLOR_DARK,
                     width=135, radius=8).pack(side=tk.LEFT, padx=(0, 6))

        SmoothButton(action_bar, text="➕ Add File(s)", command=self.select_individual_files,
                     bg_color=COLOR_CARD, hover_color="#FAF3E6", fg_color=COLOR_DARK,
                     outline_color=COLOR_BORDER, width=105, radius=8).pack(side=tk.LEFT, padx=(0, 8))

        SmoothButton(action_bar, text="Expand All", command=self.expand_all,
                     bg_color=COLOR_CARD, hover_color="#FAF7F2", fg_color=COLOR_DARK,
                     outline_color=COLOR_BORDER, width=88, radius=8).pack(side=tk.LEFT, padx=(0, 5))

        SmoothButton(action_bar, text="Collapse All", command=self.collapse_all,
                     bg_color=COLOR_CARD, hover_color="#FAF7F2", fg_color=COLOR_DARK,
                     outline_color=COLOR_BORDER, width=92, radius=8).pack(side=tk.LEFT, padx=(0, 8))

        SmoothButton(action_bar, text="Select All", command=self.select_all_candidates,
                     bg_color=COLOR_CARD, hover_color="#FAF7F2", fg_color=COLOR_MUTED,
                     outline_color=COLOR_BORDER, width=80, radius=8).pack(side=tk.LEFT, padx=(0, 5))

        SmoothButton(action_bar, text="Deselect All", command=self.deselect_all_candidates,
                     bg_color=COLOR_CARD, hover_color="#FAF7F2", fg_color=COLOR_MUTED,
                     outline_color=COLOR_BORDER, width=90, radius=8).pack(side=tk.LEFT, padx=(0, 5))

        SmoothButton(action_bar, text="Invert", command=self.invert_candidate_selection,
                     bg_color=COLOR_CARD, hover_color="#FAF7F2", fg_color=COLOR_MUTED,
                     outline_color=COLOR_BORDER, width=65, radius=8).pack(side=tk.LEFT, padx=(0, 5))

        SmoothButton(action_bar, text="Clear All", command=self.clear_all_candidates,
                     bg_color=COLOR_CARD, hover_color="#FBEBE6", fg_color=COLOR_PEACH_TXT,
                     outline_color=COLOR_BORDER, width=78, radius=8).pack(side=tk.RIGHT)

        # ---------------- BOTTOM GENERATE & REVEAL CARD ----------------
        bottom_card = tk.Frame(self.root, bg=COLOR_CARD, padx=18, pady=12,
                               highlightthickness=1, highlightbackground=COLOR_BORDER)
        bottom_card.pack(fill=tk.X, padx=18, pady=(0, 16))

        self.lbl_status = tk.Label(
            bottom_card,
            text="Ready. Select folders or files to organize.",
            font=(FONT_SERIF, 9),
            fg=COLOR_MUTED,
            bg=COLOR_CARD
        )
        self.lbl_status.pack(side=tk.LEFT)

        SmoothButton(bottom_card, text="⚡ Package & Copy File", command=self.generate_and_copy_pack,
                     bg_color=COLOR_YELLOW, hover_color=COLOR_YELLOW_HOVER, fg_color=COLOR_DARK,
                     width=185, height=36, radius=9, font=(FONT_SERIF, 10, "bold")).pack(side=tk.RIGHT, padx=(8, 0))

        SmoothButton(bottom_card, text="📋 Copy Target File", command=self.copy_target_to_clipboard_manual,
                     bg_color=COLOR_CARD, hover_color="#FAF7F2", fg_color=COLOR_DARK,
                     outline_color=COLOR_BORDER, width=145, height=36, radius=9).pack(side=tk.RIGHT, padx=(8, 0))

        SmoothButton(bottom_card, text="🔍 Reveal in Explorer", command=self.reveal_in_explorer,
                     bg_color=COLOR_CARD, hover_color="#FAF7F2", fg_color=COLOR_DARK,
                     outline_color=COLOR_BORDER, width=150, height=36, radius=9).pack(side=tk.RIGHT)

    # ==================== 7. 保存目录修改 ====================
    def update_output_dir_label(self):
        disp = str(self.output_dir)
        if len(disp) > 34:
            disp = disp[:15] + " ... " + disp[-16:]
        self.lbl_output_dir.config(text=f" {disp} ")

    def change_output_directory(self):
        selected_dir = filedialog.askdirectory(
            title="Select Export Directory",
            initialdir=str(self.output_dir)
        )
        if not selected_dir:
            return

        new_path = Path(selected_dir).resolve()
        if new_path.is_dir():
            self.output_dir = new_path
            self.update_output_dir_label()
            self.next_file_name = self.calculate_next_filename()
            self.pill_target.render(f"Target: {self.next_file_name}")
            self.lbl_status.config(
                text=f"Export location updated to: {self.output_dir.name}",
                fg=COLOR_DARK
            )

    # ==================== 8. 多级树状数据组织与 A-Z 排序构建 ====================
    def select_directories(self):
        target_dir = filedialog.askdirectory(
            title="Select Target Folder to Scan",
            initialdir=str(self.project_root)
        )
        if not target_dir:
            return

        added_count = 0
        for root, dirs, files in os.walk(target_dir):
            dirs[:] = [d for d in dirs if d not in IGNORE_DIRS]
            for file in files:
                f_path = Path(root) / file
                if f_path.suffix.lower() in LANG_MAP:
                    if self._register_file(f_path.resolve()):
                        added_count += 1

        self.rebuild_tree_hierarchy()
        self.lbl_status.config(
            text=f"Indexed {added_count} file(s) into directory tree.",
            fg=COLOR_DARK
        )

    def select_individual_files(self):
        files = filedialog.askopenfilenames(
            title="Select Code Files",
            initialdir=str(self.project_root)
        )
        if not files:
            return

        added_count = 0
        for f in files:
            if self._register_file(Path(f).resolve()):
                added_count += 1

        self.rebuild_tree_hierarchy()
        self.lbl_status.config(
            text=f"Added {added_count} candidate file(s).",
            fg=COLOR_DARK
        )

    def _register_file(self, p: Path) -> bool:
        if p in self.file_candidates or not p.is_file():
            return False

        try:
            rel = p.relative_to(self.project_root).as_posix()
        except ValueError:
            rel = str(p)

        try:
            content = p.read_text(encoding="utf-8", errors="ignore")
            lines = len(content.splitlines())
            size_kb = f"{p.stat().st_size / 1024:.1f} KB"
            chars = len(content)
        except Exception:
            lines, size_kb, chars = 0, "0 KB", 0

        self.file_candidates[p] = {
            "name": p.name,
            "rel_path": rel,
            "lines": lines,
            "size": size_kb,
            "chars": chars,
            "included": True
        }
        return True

    def rebuild_tree_hierarchy(self):
        expanded_states = {}
        for item in self.tree.get_children():
            self._save_expanded(item, expanded_states)

        self.tree.delete(*self.tree.get_children())
        self.tree_nodes.clear()

        if not self.file_candidates:
            self.recalculate_metrics()
            return

        trie_root = {"dirs": {}, "files": [], "descendants": []}

        for p, meta in self.file_candidates.items():
            try:
                rel = p.relative_to(self.project_root)
                parts = list(rel.parts)
            except ValueError:
                parts = [p.name]

            curr = trie_root
            curr["descendants"].append(p)

            for folder in parts[:-1]:
                if folder not in curr["dirs"]:
                    curr["dirs"][folder] = {"dirs": {}, "files": [], "descendants": []}
                curr = curr["dirs"][folder]
                curr["descendants"].append(p)

            curr["files"].append((p.name, p, meta))

        def _insert_level(parent_iid, node, current_path=""):
            sorted_dir_names = sorted(node["dirs"].keys(), key=lambda s: s.lower())
            for d_name in sorted_dir_names:
                dir_node = node["dirs"][d_name]
                dir_iid = f"dir:{current_path}/{d_name}" if current_path else f"dir:{d_name}"
                
                desc_files = dir_node["descendants"]
                inc_files = [f for f in desc_files if self.file_candidates[f]["included"]]
                if len(inc_files) == len(desc_files) and len(desc_files) > 0:
                    status_text = "[✔] All"
                elif len(inc_files) == 0:
                    status_text = "[   ] None"
                else:
                    status_text = f"[-] {len(inc_files)}/{len(desc_files)}"

                total_lines = sum(self.file_candidates[f]["lines"] for f in inc_files)

                self.tree_nodes[dir_iid] = {
                    "type": "dir",
                    "name": d_name,
                    "descendants": desc_files
                }

                is_open = expanded_states.get(dir_iid, True)

                self.tree.insert(
                    parent_iid,
                    tk.END,
                    iid=dir_iid,
                    text=f" 📁 {d_name}",
                    values=(status_text, f"{total_lines:,}" if total_lines > 0 else "-", "-", "Folder"),
                    open=is_open,
                    tags=("dir",)
                )

                _insert_level(dir_iid, dir_node, dir_iid)

            sorted_files = sorted(node["files"], key=lambda item: item[0].lower())
            for f_name, p, meta in sorted_files:
                file_iid = f"file:{str(p)}"
                self.tree_nodes[file_iid] = {
                    "type": "file",
                    "path": p,
                    "descendants": [p]
                }

                status_text = "[✔] Yes" if meta["included"] else "[   ] No"
                tag = "file_included" if meta["included"] else "file_excluded"
                ext = p.suffix.lower() if p.suffix else "file"

                self.tree.insert(
                    parent_iid,
                    tk.END,
                    iid=file_iid,
                    text=f" 📄 {f_name}",
                    values=(status_text, f"{meta['lines']:,}", meta["size"], ext),
                    tags=(tag,)
                )

        _insert_level("", trie_root)
        self.recalculate_metrics()

    def _save_expanded(self, item, states):
        states[item] = self.tree.item(item, "open")
        for child in self.tree.get_children(item):
            self._save_expanded(child, states)

    def recalculate_metrics(self):
        total_all = len(self.file_candidates)
        included_files = [d for d in self.file_candidates.values() if d["included"]]
        included_count = len(included_files)
        total_lines = sum(d["lines"] for d in included_files)
        total_chars = sum(d["chars"] for d in included_files)
        est_tokens = int(total_chars / 3.2)

        self.pill_count.render(f"Selected: {included_count} / {total_all}")
        self.pill_lines.render(f"Lines: {total_lines:,}")
        self.pill_tokens.render(f"Tokens: ~{est_tokens:,}")

    # ==================== 9. 展开/折叠与交互勾选 ====================
    def expand_all(self):
        def _open(item):
            self.tree.item(item, open=True)
            for child in self.tree.get_children(item):
                _open(child)
        for root_item in self.tree.get_children(""):
            _open(root_item)

    def collapse_all(self):
        def _close(item):
            self.tree.item(item, open=False)
            for child in self.tree.get_children(item):
                _close(child)
        for root_item in self.tree.get_children(""):
            _close(root_item)

    def on_tree_click(self, event):
        region = self.tree.identify("region", event.x, event.y)
        if region == "cell":
            col = self.tree.identify_column(event.x)
            if col == "#1":
                item = self.tree.identify_row(event.y)
                if item:
                    self.toggle_single_item(item)
                    return "break"

    def on_tree_double_click(self, event):
        region = self.tree.identify("region", event.x, event.y)
        if region == "cell":
            item = self.tree.focus()
            if item:
                self.toggle_single_item(item)

    def toggle_selected_items(self):
        selected_iids = self.tree.selection()
        if not selected_iids:
            return
        for iid in selected_iids:
            self.toggle_single_item(iid, refresh_tree=False)
        self.rebuild_tree_hierarchy()

    def toggle_single_item(self, iid, refresh_tree=True):
        if iid not in self.tree_nodes:
            return

        node_info = self.tree_nodes[iid]
        if node_info["type"] == "dir":
            descendants = node_info["descendants"]
            all_included = all(self.file_candidates[p]["included"] for p in descendants)
            new_target = not all_included
            for p in descendants:
                self.file_candidates[p]["included"] = new_target
        else:
            p = node_info["path"]
            self.file_candidates[p]["included"] = not self.file_candidates[p]["included"]

        if refresh_tree:
            self.rebuild_tree_hierarchy()

    def select_all_candidates(self):
        for p in self.file_candidates:
            self.file_candidates[p]["included"] = True
        self.rebuild_tree_hierarchy()

    def deselect_all_candidates(self):
        for p in self.file_candidates:
            self.file_candidates[p]["included"] = False
        self.rebuild_tree_hierarchy()

    def invert_candidate_selection(self):
        for p in self.file_candidates:
            self.file_candidates[p]["included"] = not self.file_candidates[p]["included"]
        self.rebuild_tree_hierarchy()

    def clear_all_candidates(self):
        self.file_candidates.clear()
        self.rebuild_tree_hierarchy()

    # ==================== 10. 打包、剪贴板文件复制与定位 ====================
    def generate_and_copy_pack(self):
        active_items = {p: meta for p, meta in self.file_candidates.items() if meta["included"]}
        if not active_items:
            messagebox.showwarning("Notice", "No files selected. Please include at least one candidate file!")
            return

        self.next_file_name = self.calculate_next_filename()
        target_path = self.output_dir / self.next_file_name

        try:
            parts = []
            parts.append("# Project Code Context Aggregation\n\n")
            parts.append(f"- **Generated At**: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
            parts.append(f"- **Root Workspace**: `{self.project_root.as_posix()}`\n")
            parts.append(f"- **Output Location**: `{target_path.as_posix()}`\n\n")

            parts.append("## Included Files Index (A-Z)\n")
            sorted_active = sorted(
                active_items.keys(),
                key=lambda p: (active_items[p]["rel_path"].lower(), active_items[p]["name"].lower())
            )
            for p in sorted_active:
                meta = active_items[p]
                parts.append(f"- `{meta['rel_path']}` ({meta['lines']} lines, {meta['size']})\n")
            parts.append("\n---\n\n## Source Code Contents\n\n")

            for idx, p in enumerate(sorted_active, 1):
                meta = active_items[p]
                lang = LANG_MAP.get(p.suffix.lower(), "")
                parts.append(f"### [{idx}] `{p.name}`\n")
                parts.append(f"- **Relative Path**: `{meta['rel_path']}`\n")
                parts.append(f"- **Physical Path**: `{p.as_posix()}`\n\n")
                parts.append(f"```{lang}\n")
                try:
                    code_str = p.read_text(encoding="utf-8", errors="ignore")
                    parts.append(code_str.rstrip("\n"))
                except Exception as read_err:
                    parts.append(f"// Read Error: {read_err}")
                parts.append("\n```\n\n")

            full_content = "".join(parts)
            target_path.write_text(full_content, encoding="utf-8")
            self.last_generated_file = target_path

            # 将生成的目标文件对象写入剪贴板 (CF_HDROP)
            copied = copy_file_object_to_clipboard(target_path)

            status_msg = f"Saved: {target_path.name} (File copied to clipboard!)" if copied else f"Saved: {target_path.name}"
            self.lbl_status.config(text=status_msg, fg=COLOR_DARK)

            # 更新下一次归档文件名
            self.next_file_name = self.calculate_next_filename()
            self.pill_target.render(f"Target: {self.next_file_name}")

            copy_prompt = (
                "✔ The file itself has been copied to your clipboard.\n"
                "You can directly press Ctrl + V in File Explorer, WeChat, or Web AI chats to attach it!"
                if copied else
                "⚠ File written, but clipboard write encountered an issue."
            )

            resp = messagebox.askyesno(
                "Package Completed",
                f"Generated archive file:\n{target_path.name}\n\n"
                f"Saved to: {self.output_dir}\n\n"
                f"{copy_prompt}\n\n"
                f"Would you like to reveal and select it in Windows Explorer now?"
            )
            if resp:
                self.reveal_in_explorer()

        except Exception as e:
            messagebox.showerror("Export Failed", f"An error occurred while generating pack: {e}")

    def copy_target_to_clipboard_manual(self):
        target = self.last_generated_file
        if not target or not target.exists():
            existing = sorted(self.output_dir.glob("codes_pack_*.md"), key=lambda f: f.stat().st_mtime, reverse=True)
            if existing:
                target = existing[0]
            else:
                messagebox.showinfo("Notice", "No archive has been generated yet. Please click 'Package & Copy File' first.")
                return

        copied = copy_file_object_to_clipboard(target)
        if copied:
            self.last_generated_file = target
            self.lbl_status.config(text=f"Copied file to clipboard: {target.name}", fg=COLOR_DARK)
            messagebox.showinfo("Success", f"File '{target.name}' is now copied to clipboard!\nPress Ctrl + V to paste it anywhere.")
        else:
            messagebox.showwarning("Failed", "Unable to copy file to clipboard.")

    def reveal_in_explorer(self):
        target = self.last_generated_file
        if not target or not target.exists():
            existing = sorted(self.output_dir.glob("codes_pack_*.md"), key=lambda f: f.stat().st_mtime, reverse=True)
            if existing:
                target = existing[0]
            else:
                os.startfile(self.output_dir)
                return

        try:
            subprocess.run(f'explorer /select,"{target.resolve()}"', check=False)
        except Exception:
            os.startfile(target.parent)

# ==================== 11. 程序入口 ====================
if __name__ == "__main__":
    root = tk.Tk()
    app = AlfreadCodePacker(root)
    root.mainloop()