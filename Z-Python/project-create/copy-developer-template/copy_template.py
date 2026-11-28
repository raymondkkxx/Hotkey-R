# -*- coding: utf-8 -*-
import os
import sys
import time
import struct
import ctypes
from ctypes import wintypes
import tkinter as tk

# ==============================================================================
# Configuration & Paths
# ==============================================================================
SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
TEMPLATE_ROOT = os.path.abspath(os.path.join(SCRIPT_DIR, "..", "..", "..", "Z-Resources", "Develop-Files-Lib"))
LAST_RECORD_FILE = os.path.join(SCRIPT_DIR, "last_selected_template.txt")

# ==============================================================================
# Win32 API Definitions with Strict 64-bit Type Declarations
# ==============================================================================
GMEM_MOVEABLE = 0x0002
GMEM_ZEROINIT = 0x0040
GHND = GMEM_MOVEABLE | GMEM_ZEROINIT
CF_HDROP = 15
DROPEFFECT_COPY = 1
SW_HIDE = 0

kernel32 = ctypes.windll.kernel32
user32 = ctypes.windll.user32

# 必须显式声明 64 位指针类型，严禁默认截断为 32 位 c_int
kernel32.GlobalAlloc.argtypes = [wintypes.UINT, ctypes.c_size_t]
kernel32.GlobalAlloc.restype = wintypes.HGLOBAL

kernel32.GlobalLock.argtypes = [wintypes.HGLOBAL]
kernel32.GlobalLock.restype = ctypes.c_void_p

kernel32.GlobalUnlock.argtypes = [wintypes.HGLOBAL]
kernel32.GlobalUnlock.restype = wintypes.BOOL

kernel32.GlobalFree.argtypes = [wintypes.HGLOBAL]
kernel32.GlobalFree.restype = wintypes.HGLOBAL

kernel32.GetConsoleWindow.argtypes = []
kernel32.GetConsoleWindow.restype = wintypes.HWND

user32.ShowWindow.argtypes = [wintypes.HWND, ctypes.c_int]
user32.ShowWindow.restype = wintypes.BOOL

user32.OpenClipboard.argtypes = [wintypes.HWND]
user32.OpenClipboard.restype = wintypes.BOOL

user32.EmptyClipboard.argtypes = []
user32.EmptyClipboard.restype = wintypes.BOOL

user32.SetClipboardData.argtypes = [wintypes.UINT, wintypes.HANDLE]
user32.SetClipboardData.restype = wintypes.HANDLE

user32.CloseClipboard.argtypes = []
user32.CloseClipboard.restype = wintypes.BOOL

user32.RegisterClipboardFormatW.argtypes = [wintypes.LPCWSTR]
user32.RegisterClipboardFormatW.restype = wintypes.UINT

user32.IsClipboardFormatAvailable.argtypes = [wintypes.UINT]
user32.IsClipboardFormatAvailable.restype = wintypes.BOOL


def hide_console_window():
    """Hides the console window immediately."""
    hwnd = kernel32.GetConsoleWindow()
    if hwnd:
        user32.ShowWindow(hwnd, SW_HIDE)


def set_clipboard_files(file_paths):
    """
    Directly writes a list of file/folder paths to the Windows Clipboard
    as CF_HDROP format using 64-bit compatible Win32 API.
    """
    if not file_paths:
        return False

    # 1. 构造双 Null 结尾的 UTF-16LE 绝对路径流
    path_bytes = bytearray()
    for path in file_paths:
        abs_path = os.path.abspath(path)
        path_bytes.extend(abs_path.encode('utf-16le'))
        path_bytes.extend(b'\x00\x00')
    path_bytes.extend(b'\x00\x00')

    # 2. 构造严格 20 字节的标准 DROPFILES 结构体头 (pFiles=20, pt=(0,0), fNC=0, fWide=1)
    dropfiles_header = struct.pack('<IIIII', 20, 0, 0, 0, 1)
    total_data = dropfiles_header + bytes(path_bytes)

    # 3. 分配全局可移动内存并拷贝数据
    h_drop = kernel32.GlobalAlloc(GHND, len(total_data))
    if not h_drop:
        return False

    p_drop = kernel32.GlobalLock(h_drop)
    if not p_drop:
        kernel32.GlobalFree(h_drop)
        return False

    ctypes.memmove(p_drop, total_data, len(total_data))
    kernel32.GlobalUnlock(h_drop)

    # 4. 构造 Preferred DropEffect 确保 Windows Explorer 明确识别为“复制”模式
    h_effect = None
    cf_effect = user32.RegisterClipboardFormatW("Preferred DropEffect")
    if cf_effect:
        h_effect = kernel32.GlobalAlloc(GHND, 4)
        if h_effect:
            p_effect = kernel32.GlobalLock(h_effect)
            if p_effect:
                ctypes.memmove(p_effect, struct.pack('<I', DROPEFFECT_COPY), 4)
                kernel32.GlobalUnlock(h_effect)

    # 5. 独占打开剪贴板并载入数据
    opened = False
    for _ in range(20):
        if user32.OpenClipboard(None):
            opened = True
            break
        time.sleep(0.04)

    if not opened:
        kernel32.GlobalFree(h_drop)
        if h_effect:
            kernel32.GlobalFree(h_effect)
        return False

    try:
        user32.EmptyClipboard()
        # 注入原生文件句柄 (CF_HDROP)
        if not user32.SetClipboardData(CF_HDROP, h_drop):
            kernel32.GlobalFree(h_drop)
            return False

        # 注入复制动作指示标志
        if h_effect and cf_effect:
            if not user32.SetClipboardData(cf_effect, h_effect):
                kernel32.GlobalFree(h_effect)

        return True
    finally:
        user32.CloseClipboard()


# ==============================================================================
# Floating Toast Notification (Centered & Dark-themed, 3.0s Auto-destroy)
# ==============================================================================
def show_floating_toast(title, root_name, items_list, timeout_ms=3000):
    root = tk.Tk()
    root.overrideredirect(True)
    root.attributes("-topmost", True)
    root.attributes("-alpha", 0.96)

    # 极客深色配色方案 (杜绝任何亮白色色块)
    c_bg_main     = "#181825"  # 主背景深黑
    c_bg_panel    = "#11111B"  # 列表内衬下沉面板黑
    c_border      = "#45475A"  # 边界线灰色
    c_title       = "#89B4FA"  # 标题蓝
    c_template    = "#A6E3A1"  # 模板名称柔和薄荷绿
    c_count       = "#BAC2DE"  # 数量次级灰白
    c_file_text   = "#CDD6F4"  # 文件名高可读白
    c_dir_icon    = "#F9E2AF"  # 目录图标暖黄

    # 外层卡片
    outer_frame = tk.Frame(root, bg=c_bg_main, highlightbackground=c_border, highlightthickness=2, padx=20, pady=16)
    outer_frame.pack(fill="both", expand=True)

    # 顶部标题栏
    icon_clip = "\U0001F4CB"
    lbl_title = tk.Label(outer_frame, text=f"{icon_clip}  {title}", font=("Consolas", 12, "bold"), fg=c_title, bg=c_bg_main, anchor="w")
    lbl_title.pack(fill="x")

    lbl_root = tk.Label(outer_frame, text=f"Template: {root_name}", font=("Consolas", 11, "bold"), fg=c_template, bg=c_bg_main, anchor="w")
    lbl_root.pack(fill="x", pady=(6, 2))

    lbl_count = tk.Label(outer_frame, text=f"Items copied: {len(items_list)}", font=("Consolas", 9), fg=c_count, bg=c_bg_main, anchor="w")
    lbl_count.pack(fill="x")

    # 分割线
    div_line = tk.Frame(outer_frame, height=1, bg="#313244")
    div_line.pack(fill="x", pady=(8, 8))

    # 文件列表专用暗色面板容器 (彻底消除白色背景)
    list_panel = tk.Frame(outer_frame, bg=c_bg_panel, padx=12, pady=10, highlightbackground="#313244", highlightthickness=1)
    list_panel.pack(fill="both", expand=True)

    icon_dir  = "\U0001F4C1"
    icon_file = "\U0001F4C4"

    for idx, item in enumerate(items_list[:7]):
        is_dir = os.path.isdir(item)
        name = os.path.basename(item)
        icon_str = icon_dir if is_dir else icon_file
        icon_color = c_dir_icon if is_dir else c_title

        row = tk.Frame(list_panel, bg=c_bg_panel)
        row.pack(fill="x", pady=1)

        lbl_icon = tk.Label(row, text=icon_str, font=("Segoe UI Emoji", 9), fg=icon_color, bg=c_bg_panel)
        lbl_icon.pack(side="left")

        lbl_name = tk.Label(row, text=f" {name}", font=("Consolas", 9), fg=c_file_text, bg=c_bg_panel, anchor="w")
        lbl_name.pack(side="left", fill="x", expand=True)

    if len(items_list) > 7:
        lbl_more = tk.Label(list_panel, text=f"... and {len(items_list) - 7} more items", font=("Consolas", 8, "italic"), fg="#6C7086", bg=c_bg_panel, anchor="w")
        lbl_more.pack(fill="x", pady=(4, 0))

    # 计算窗口尺寸并严格居中屏幕
    root.update_idletasks()
    win_w = root.winfo_reqwidth()
    win_h = root.winfo_reqheight()

    screen_w = root.winfo_screenwidth()
    screen_h = root.winfo_screenheight()
    pos_x = (screen_w - win_w) // 2
    pos_y = (screen_h - win_h) // 2
    root.geometry(f"{win_w}x{win_h}+{pos_x}+{pos_y}")

    # 3.0 秒（3000ms）后自动销毁
    root.after(timeout_ms, root.destroy)
    root.mainloop()


def save_last_selected_folder(folder_path):
    """持久化记录最后一次被选中的文件夹路径。"""
    try:
        with open(LAST_RECORD_FILE, "w", encoding="utf-8") as f:
            f.write(os.path.abspath(folder_path))
    except Exception:
        pass


def get_last_selected_folder():
    """读取上次记录，若无记录则回退至 TEMPLATE_ROOT 下最近修改的目录。"""
    if os.path.exists(LAST_RECORD_FILE):
        try:
            with open(LAST_RECORD_FILE, "r", encoding="utf-8") as f:
                saved = f.read().strip()
                if saved and os.path.isdir(saved):
                    return saved
        except Exception:
            pass

    if os.path.exists(TEMPLATE_ROOT):
        subdirs = [os.path.join(TEMPLATE_ROOT, d) for d in os.listdir(TEMPLATE_ROOT) if os.path.isdir(os.path.join(TEMPLATE_ROOT, d))]
        if subdirs:
            subdirs.sort(key=lambda p: os.path.getmtime(p), reverse=True)
            return subdirs[0]

    return None


def execute_copy_folder(selected_folder, toast_title="Template Copied to Clipboard"):
    """收集子文件/文件夹，直接注入剪贴板并弹出悬浮窗。"""
    sub_items = [os.path.join(selected_folder, item) for item in os.listdir(selected_folder)]
    if not sub_items:
        sub_items = [selected_folder]

    success = set_clipboard_files(sub_items)
    if not success:
        time.sleep(0.1)
        set_clipboard_files(sub_items)

    root_name = os.path.basename(selected_folder)
    show_floating_toast(toast_title, root_name, sub_items, timeout_ms=3000)


# ==============================================================================
# Interactive Terminal & Direct Mode Flow
# ==============================================================================
def main():
    # --- 快捷模式：接收 --last 参数时完全静默直达，免除终端与人工选择 ---
    if len(sys.argv) > 1 and sys.argv[1] == "--last":
        hide_console_window()
        last_folder = get_last_selected_folder()
        if not last_folder:
            show_floating_toast("Template Error", "None", ["未找到可用模板，请先按 \\+c 选择一次"], timeout_ms=3000)
            sys.exit(0)

        execute_copy_folder(last_folder, toast_title="Quick Copied (Last Used)")
        sys.exit(0)

    # --- 终端交互选择模式 ---
    os.system("title Developer Template Selector")
    os.system("cls" if os.name == "nt" else "clear")

    print("=" * 60)
    print("                DEVELOPER TEMPLATE SELECTOR                ")
    print("=" * 60)

    if not os.path.exists(TEMPLATE_ROOT):
        print(f"\n[ERROR] Template directory not found:\n{TEMPLATE_ROOT}")
        input("\nPress Enter to exit...")
        sys.exit(1)

    entries = [e for e in os.listdir(TEMPLATE_ROOT) if os.path.isdir(os.path.join(TEMPLATE_ROOT, e))]
    entries.sort()

    if not entries:
        print(f"\n[WARNING] No template folders found in:\n{TEMPLATE_ROOT}")
        input("\nPress Enter to exit...")
        sys.exit(0)

    print("\nAvailable Templates:\n")
    for i, name in enumerate(entries, start=1):
        print(f"  [{i}] {name}")

    print("\n  [Q] Cancel & Exit")
    print("-" * 60)

    selected_folder = None
    while True:
        try:
            choice = input("Select a template (1-{} or Q): ".format(len(entries))).strip()
        except (KeyboardInterrupt, EOFError):
            sys.exit(0)

        if choice.lower() == "q" or not choice:
            sys.exit(0)

        if choice.isdigit():
            idx = int(choice)
            if 1 <= idx <= len(entries):
                selected_folder = os.path.join(TEMPLATE_ROOT, entries[idx - 1])
                break
        else:
            matched = [e for e in entries if choice.lower() in e.lower()]
            if len(matched) == 1:
                selected_folder = os.path.join(TEMPLATE_ROOT, matched[0])
                break

        print("[!] Invalid selection. Please try again.")

    # 1. 记录被选中的目录，作为下一次快捷复制的目标
    save_last_selected_folder(selected_folder)

    # 2. 用户选择完毕，瞬间隐藏黑框终端
    hide_console_window()

    # 3. 注入剪贴板并弹出悬浮提示
    execute_copy_folder(selected_folder, toast_title="Template Copied to Clipboard")


if __name__ == "__main__":
    main()