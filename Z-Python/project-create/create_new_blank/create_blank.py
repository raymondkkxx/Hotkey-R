import os
import sys
import re
import ctypes
from ctypes import wintypes
import subprocess
from datetime import datetime

# Preset extension mapping (0-9)
EXT_MAP = {
    "0": "md",
    "1": "py",
    "2": "bat",
    "3": "sh",
    "4": "ahk",
    "5": "json",
    "6": "js",
    "7": "tsx",
    "8": "ts",
    "9": "c"
}

class DROPFILES(ctypes.Structure):
    """Windows Shell DROPFILES structure for CF_HDROP."""
    _fields_ = [
        ("pFiles", wintypes.DWORD),
        ("pt", wintypes.POINT),
        ("fNC", wintypes.BOOL),
        ("fWide", wintypes.BOOL),
    ]

def copy_file_to_clipboard(file_path: str) -> bool:
    """
    将文件对象 (CF_HDROP) 及完整路径 (CF_UNICODETEXT) 同时写入 Windows 剪贴板。
    支持在资源管理器/聊天窗口中直接 Ctrl+V 粘贴文件，或在编辑器中粘贴完整路径。
    """
    try:
        abs_path = os.path.abspath(file_path)

        kernel32 = ctypes.windll.kernel32
        user32 = ctypes.windll.user32

        # 显式声明 64 位类型，避免默认 c_int 导致的指针截断
        kernel32.GlobalAlloc.argtypes = [wintypes.UINT, ctypes.c_size_t]
        kernel32.GlobalAlloc.restype = wintypes.HGLOBAL
        kernel32.GlobalLock.argtypes = [wintypes.HGLOBAL]
        kernel32.GlobalLock.restype = ctypes.c_void_p
        kernel32.GlobalUnlock.argtypes = [wintypes.HGLOBAL]
        kernel32.GlobalUnlock.restype = wintypes.BOOL

        user32.OpenClipboard.argtypes = [wintypes.HWND]
        user32.OpenClipboard.restype = wintypes.BOOL
        user32.EmptyClipboard.argtypes = []
        user32.EmptyClipboard.restype = wintypes.BOOL
        user32.SetClipboardData.argtypes = [wintypes.UINT, wintypes.HANDLE]
        user32.SetClipboardData.restype = wintypes.HANDLE
        user32.CloseClipboard.argtypes = []
        user32.CloseClipboard.restype = wintypes.BOOL

        GMEM_MOVEABLE = 0x0002
        GMEM_ZEROINIT = 0x0040
        CF_UNICODETEXT = 13
        CF_HDROP = 15

        # 1. 构造 CF_HDROP 缓冲区 (DROPFILES 结构体 + 双空字符结尾的 UTF-16 路径)
        encoded_files = (abs_path + "\0").encode("utf-16le") + b"\x00\x00"
        df = DROPFILES()
        df.pFiles = ctypes.sizeof(DROPFILES)
        df.pt.x = 0
        df.pt.y = 0
        df.fNC = False
        df.fWide = True

        total_hdrop_size = df.pFiles + len(encoded_files)
        h_drop = kernel32.GlobalAlloc(GMEM_MOVEABLE | GMEM_ZEROINIT, total_hdrop_size)
        if not h_drop:
            return False

        ptr_drop = kernel32.GlobalLock(h_drop)
        if not ptr_drop:
            return False
        ctypes.memmove(ptr_drop, ctypes.byref(df), df.pFiles)
        ctypes.memmove(ptr_drop + df.pFiles, encoded_files, len(encoded_files))
        kernel32.GlobalUnlock(h_drop)

        # 2. 构造 CF_UNICODETEXT 缓冲区 (纯文本路径备用)
        encoded_text = (abs_path + "\0").encode("utf-16le")
        h_text = kernel32.GlobalAlloc(GMEM_MOVEABLE | GMEM_ZEROINIT, len(encoded_text))
        if h_text:
            ptr_text = kernel32.GlobalLock(h_text)
            if ptr_text:
                ctypes.memmove(ptr_text, encoded_text, len(encoded_text))
                kernel32.GlobalUnlock(h_text)

        # 3. 写入剪贴板
        if user32.OpenClipboard(None):
            user32.EmptyClipboard()
            user32.SetClipboardData(CF_HDROP, h_drop)
            if h_text:
                user32.SetClipboardData(CF_UNICODETEXT, h_text)
            user32.CloseClipboard()
            return True
    except Exception:
        pass
    return False

def sanitize_filename(name: str) -> str:
    """Sanitize invalid Windows filename characters."""
    return re.sub(r'[\\/*?:"<>|]', '_', name).strip()

def get_desktop_path() -> str:
    """Get the physical desktop directory for the current user."""
    return os.path.normpath(os.path.join(os.path.expanduser("~"), "Desktop"))

def resolve_target_dir() -> str:
    """Resolve target directory from arguments, safely falling back to Desktop."""
    if len(sys.argv) > 1 and sys.argv[1]:
        raw_dir = sys.argv[1].strip('"\'').rstrip('\\/')
        if os.path.isdir(raw_dir):
            return os.path.normpath(raw_dir)
    return get_desktop_path()

def hide_console_window():
    """Instantly hide the console window before launching external GUI."""
    try:
        hwnd = ctypes.windll.kernel32.GetConsoleWindow()
        if hwnd:
            ctypes.windll.user32.ShowWindow(hwnd, 0)  # 0 = SW_HIDE
    except Exception:
        pass

def show_toast(file_name: str, target_dir: str, editor_name: str, clipboard_copied: bool = True, duration_sec: float = 3.5):
    """Display a top-most, borderless toast notification for 3.5 seconds with save location and clipboard prompt."""
    try:
        import tkinter as tk
        root = tk.Tk()
        root.overrideredirect(True)
        root.attributes("-topmost", True)
        root.configure(bg="#1E1E2E")

        container = tk.Frame(root, bg="#1E1E2E", padx=22, pady=14)
        container.pack()

        row_count = 4 if clipboard_copied else 3
        lbl_icon = tk.Label(container, text="📄", font=("Segoe UI Emoji", 16), bg="#1E1E2E", fg="#A6E3A1")
        lbl_icon.grid(row=0, column=0, rowspan=row_count, padx=(0, 12), sticky="n")

        lbl_title = tk.Label(container, text=f"Created: {file_name}", font=("Segoe UI", 10, "bold"), bg="#1E1E2E", fg="#CDD6F4", anchor="w")
        lbl_title.grid(row=0, column=1, sticky="w")

        lbl_path = tk.Label(container, text=f"Location: {target_dir}", font=("Segoe UI", 8), bg="#1E1E2E", fg="#9399B2", anchor="w", wraplength=480, justify="left")
        lbl_path.grid(row=1, column=1, sticky="w", pady=(2, 2))

        lbl_sub = tk.Label(container, text=f"Opened in {editor_name}", font=("Segoe UI", 9), bg="#1E1E2E", fg="#A6ADC8", anchor="w")
        lbl_sub.grid(row=2, column=1, sticky="w")

        if clipboard_copied:
            lbl_clip = tk.Label(container, text="📋 已复制文件到剪贴板 (可直接 Ctrl+V 粘贴)", font=("Segoe UI", 8, "bold"), bg="#1E1E2E", fg="#A6E3A1", anchor="w")
            lbl_clip.grid(row=3, column=1, sticky="w", pady=(4, 0))

        root.update_idletasks()
        w = root.winfo_reqwidth()
        h = root.winfo_reqheight()
        sw = root.winfo_screenwidth()
        sh = root.winfo_screenheight()
        x = (sw - w) // 2
        y = int(sh * 0.12)
        root.geometry(f"{w}x{h}+{x}+{y}")

        root.after(int(duration_sec * 1000), root.destroy)
        root.mainloop()
    except Exception:
        pass

def open_in_editor(file_path: str, ext: str) -> str:
    """Launch the corresponding editor detached from current console."""
    if ext.lower() == "md":
        marktext_candidates = [
            r"C:\Program Files\marktext\marktext.exe",
            os.path.expandvars(r"%LOCALAPPDATA%\Programs\marktext\marktext.exe"),
            os.path.expandvars(r"%LOCALAPPDATA%\Programs\MarkText\MarkText.exe"),
            r"D:\Program Files\marktext\marktext.exe"
        ]
        for path in marktext_candidates:
            if os.path.exists(path):
                try:
                    subprocess.Popen([path, file_path], close_fds=True)
                    return "MarkText"
                except Exception:
                    break

    notepad_path = os.path.expandvars(r"%WINDIR%\notepad.exe")
    if not os.path.exists(notepad_path):
        notepad_path = "notepad.exe"
    try:
        subprocess.Popen([notepad_path, file_path], close_fds=True)
    except Exception:
        os.startfile(file_path)
    return "Notepad"

def main():
    target_dir = resolve_target_dir()

    print("\n" + "=" * 52)
    print("            RAYMOND QUICK BLANK CREATOR")
    print("=" * 52)
    print(f"Target: {target_dir}\n")
    print("Preset File Types:")
    print("  [0] md")
    print("  [1] py")
    print("  [2] bat")
    print("  [3] sh")
    print("  [4] ahk")
    print("  [5] json")
    print("  [6] js")
    print("  [7] tsx")
    print("  [8] ts")
    print("  [9] c")
    print("-" * 52)
    print("  [Enter] Default: md")
    print("-" * 52)

    # 1. Step 1: Select extension or input full filename directly
    ext_input = input("Select type [0-9 / ext / filename.ext / Enter]: ").strip()

    # 判定是否直接输入了带扩展名的全名（如 "test.py"、"notes.md"、"app.min.js"）
    root, ext_part = os.path.splitext(ext_input)
    if root.strip(".") and ext_part.lstrip("."):
        base_name = sanitize_filename(root)
        ext = ext_part.lstrip(".").lower()
        print(f"-> 自动识别全名: {base_name}.{ext} (跳过自定义名称步骤)")
    else:
        if ext_input == "":
            ext = "md"
        elif ext_input in EXT_MAP:
            ext = EXT_MAP[ext_input]
        else:
            ext = ext_input.lstrip(".").lower()

        # 2. Step 2: Enter filename
        now = datetime.now()
        default_name = f"new_{now.strftime('%H-%M')}"
        name_input = input(f"Enter filename [Enter for '{default_name}']: ").strip()
        base_name = sanitize_filename(name_input) if name_input != "" else default_name

    # Strip manually appended redundant extension
    if base_name.lower().endswith(f".{ext}"):
        base_name = base_name[:-len(f".{ext}")]

    # 3. Resolve filename conflicts (auto-increment suffix)
    final_filename = f"{base_name}.{ext}"
    final_full_path = os.path.join(target_dir, final_filename)
    counter = 1
    while os.path.exists(final_full_path):
        final_filename = f"{base_name}_{counter}.{ext}"
        final_full_path = os.path.join(target_dir, final_filename)
        counter += 1

    # 4. Create empty blank file with UTF-8 encoding
    try:
        with open(final_full_path, "w", encoding="utf-8") as f:
            pass
    except Exception as e:
        print(f"\n[Error] Failed to create file: {e}")
        input("Press Enter to exit...")
        return

    # 5. Copy file to clipboard (CF_HDROP + CF_UNICODETEXT)
    copied = copy_file_to_clipboard(final_full_path)

    # 6. Hide console, trigger editor and show 3.5s toast notification
    hide_console_window()
    used_editor = open_in_editor(final_full_path, ext)
    show_toast(final_filename, target_dir, used_editor, clipboard_copied=copied, duration_sec=3.5)

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        sys.exit(0)
    except Exception as e:
        print(f"\n[Fatal Error] {e}")
        import traceback
        traceback.print_exc()
        input("\nPress Enter to exit...")