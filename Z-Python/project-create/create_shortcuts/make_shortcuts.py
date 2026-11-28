import os
import sys
import time
import struct
import msvcrt
import ctypes
import hashlib
import winreg
import tkinter as tk
from tkinter import filedialog
from PIL import Image
import win32com.client
import win32clipboard
import pythoncom
from win32com.shell import shell

# 开启 Windows 进程级 DPI 感知，避免高分屏缩放导致坐标错位
try:
    ctypes.windll.shcore.SetProcessDpiAwareness(2)
except Exception:
    try:
        ctypes.windll.user32.SetProcessDPIAware()
    except Exception:
        pass

# 强制终端 I/O 运行在 UTF-8 编码下
if sys.platform == "win32":
    try:
        sys.stdin.reconfigure(encoding="utf-8")
        sys.stdout.reconfigure(encoding="utf-8")
    except AttributeError:
        pass


def set_terminal_appearance():
    """设置控制台标题"""
    os.system("title Shortcut Creator")


def to_extended_path(path: str) -> str:
    """转换为 Windows 长路径前缀格式 (\\\\?\\)"""
    norm = os.path.normpath(path)
    if norm.startswith("\\\\?\\"):
        return norm
    if norm.startswith("\\\\"):
        return "\\\\?\\UNC\\" + norm[2:]
    if len(norm) >= 2 and norm[1] == ":":
        return "\\\\?\\" + norm
    return norm


def safe_exists(path: str) -> bool:
    """兼容常规路径与虚拟盘路径的存在性检查"""
    if not path:
        return False
    if os.path.exists(path):
        return True
    try:
        return os.path.exists(to_extended_path(path))
    except Exception:
        return False


def safe_isdir(path: str) -> bool:
    """兼容常规路径与虚拟盘路径的目录判断"""
    if not path:
        return False
    if os.path.isdir(path):
        return True
    try:
        return os.path.isdir(to_extended_path(path))
    except Exception:
        return False


def check_via_explorer_shell(path: str) -> tuple:
    """
    通过桌面 Explorer COM 接口跨 UAC 权限会话校验路径。
    即使当前 Python 是管理员权限而 O:\\ 挂载在普通用户会话，也能准确识别。
    返回: (是否存在: bool, 是否为文件夹: bool)
    """
    try:
        norm = os.path.normpath(path)
        parent = os.path.dirname(norm)
        name = os.path.basename(norm)
        shell_app = win32com.client.Dispatch("Shell.Application")

        if not name:  # 盘符根目录，如 O:\
            ns = shell_app.NameSpace(norm)
            return (ns is not None), (ns is not None)

        ns = shell_app.NameSpace(parent)
        if ns is not None:
            item = ns.ParseName(name)
            if item is not None:
                return True, bool(item.IsFolder)
    except Exception:
        pass
    return False, False


def is_virtual_or_cloud_path(path: str) -> bool:
    """检测路径是否位于 CloudDrive2 (WinFsp) 等虚拟文件系统、网络路径或挂载点"""
    try:
        norm_path = os.path.normpath(path)
        if norm_path.startswith("\\\\"):
            return True

        drive, _ = os.path.splitdrive(norm_path)
        if drive:
            root = drive + "\\"
            # 若当前进程直接看不到该盘符（跨会话挂载），必定按虚拟/云盘代理方式处理
            if not safe_exists(root):
                return True

            # 1. 检测驱动器类型 (0=UNKNOWN, 1=NO_ROOT_DIR, 4=REMOTE)
            drive_type = ctypes.windll.kernel32.GetDriveTypeW(ctypes.c_wchar_p(root))
            if drive_type in (0, 1, 4):
                return True

            # 2. 检测底层文件系统名称（CloudDrive2 在 Windows 上通常为 WinFsp / FUSE）
            fs_name_buf = ctypes.create_unicode_buffer(256)
            ok = ctypes.windll.kernel32.GetVolumeInformationW(
                ctypes.c_wchar_p(root), None, 0, None, None, None, fs_name_buf, 256
            )
            if not ok:
                return True
            fs_name = fs_name_buf.value.upper()
            if any(tag in fs_name for tag in ("WINFSP", "DOKAN", "FUSE", "WEBDAV", "CLOUD")):
                return True

        # 3. 检测路径或其父目录是否为文件夹挂载点/重解析点 (Reparse Point)
        INVALID_FILE_ATTRIBUTES = 0xFFFFFFFF
        FILE_ATTRIBUTE_REPARSE_POINT = 0x0400
        curr = norm_path
        while curr and curr != os.path.dirname(curr):
            attrs = ctypes.windll.kernel32.GetFileAttributesW(ctypes.c_wchar_p(curr))
            if attrs not in (-1, INVALID_FILE_ATTRIBUTES) and (attrs & FILE_ATTRIBUTE_REPARSE_POINT):
                return True
            curr = os.path.dirname(curr)
    except Exception:
        return True
    return False


def resolve_target_path(raw_arg: str) -> tuple:
    """
    解析命令行传入的目标路径，支持跨 UAC 会话的虚拟盘路径。
    返回: (规范路径, 是否为文件夹, 提示信息)
    """
    clean = raw_arg.strip('\"\'')
    if not clean:
        return None, False, "参数为空"

    norm = os.path.normpath(clean)

    # 1. 当前进程直接可见
    if safe_exists(norm):
        return norm, safe_isdir(norm), None

    # 2. 当前进程不可见（如管理员终端 vs 普通用户挂载的 O:\），尝试通过 Explorer COM 跨会话查询
    exists_in_shell, is_dir_in_shell = check_via_explorer_shell(norm)
    if exists_in_shell:
        return norm, is_dir_in_shell, "检测到跨权限会话挂载盘，已通过 Explorer 接口识别目标。"

    # 3. 兜底：若确实是合法盘符格式（如右键菜单直接传入的 O:\...），按虚拟盘路径放行
    drive, _ = os.path.splitdrive(norm)
    if drive and len(norm) >= 3 and norm[1:3] == ":\\":
        guessed_is_dir = (os.path.splitext(norm)[1] == "")
        return norm, guessed_is_dir, f"当前进程与 [{drive}\\] 处于不同权限会话，已自动启用 Explorer 代理模式。"

    return None, False, "指定路径不存在"


def get_active_explorer_path() -> tuple:
    """按窗口 Z 轴层级优先匹配当前或最近激活的资源管理器窗口路径，返回 (路径, 是否为文件夹)"""
    def get_z_rank(hwnd: int) -> int:
        rank = 0
        curr = ctypes.windll.user32.GetTopWindow(0)
        while curr:
            if curr == hwnd:
                return rank
            curr = ctypes.windll.user32.GetWindow(curr, 2)  # GW_HWNDNEXT = 2
            rank += 1
        return 999999

    try:
        shell_app = win32com.client.Dispatch("Shell.Application")
        candidates = []

        for window in shell_app.Windows():
            try:
                doc = getattr(window, "Document", None)
                if doc is None:
                    continue

                sel = doc.SelectedItems()
                item_path = None
                is_dir = False
                if sel.Count > 0:
                    for item in sel:
                        if item.Path:
                            item_path = os.path.normpath(item.Path)
                            is_dir = bool(item.IsFolder)
                            break

                if not item_path:
                    folder = doc.Folder
                    if folder and hasattr(folder, "Self") and folder.Self.Path:
                        item_path = os.path.normpath(folder.Self.Path)
                        is_dir = True

                if item_path:
                    candidates.append((get_z_rank(window.HWND), item_path, is_dir))
            except Exception:
                continue

        if candidates:
            candidates.sort(key=lambda x: x[0])
            return candidates[0][1], candidates[0][2]
    except Exception:
        pass
    return None, False


def get_safe_base_name(target_path: str, is_dir: bool = False) -> str:
    """提取干净安全的文件名，妥善处理点文件（.gitignore、.env 等）与非法字符"""
    if is_dir:
        raw_name = os.path.basename(os.path.normpath(target_path)) or "Folder"
    else:
        filename = os.path.basename(target_path)
        if filename.startswith(".") and filename.count(".") == 1:
            raw_name = filename[1:] or "File"
        else:
            raw_name = os.path.splitext(filename)[0] or "File"

    invalid_chars = '<>:"/\\|?*'
    safe_name = "".join(c for c in raw_name if c not in invalid_chars).strip(" .\t\r\n")
    return safe_name or "Shortcut"


def resolve_default_icon(target_path: str, is_dir: bool = False) -> tuple:
    """
    智能解析目标文件的默认图标 (icon_path, icon_index)
    避免云盘上的 .exe/.ico 触发资源管理器强制下载整个文件
    """
    sys_root = os.environ.get("SystemRoot", r"C:\Windows")
    default_doc_icon = (os.path.join(sys_root, r"System32\shell32.dll"), 0)
    default_exe_icon = (os.path.join(sys_root, r"System32\shell32.dll"), 2)
    folder_icon = (os.path.join(sys_root, r"System32\shell32.dll"), 3)

    if is_dir:
        return folder_icon

    ext = os.path.splitext(target_path)[1].lower()
    if ext in (".exe", ".ico"):
        if is_virtual_or_cloud_path(target_path):
            return default_exe_icon
        return (target_path, 0)

    # 从注册表查询关联程序的 DefaultIcon
    if ext:
        try:
            with winreg.OpenKey(winreg.HKEY_CLASSES_ROOT, ext) as key:
                prog_id, _ = winreg.QueryValueEx(key, "")
            if prog_id:
                with winreg.OpenKey(winreg.HKEY_CLASSES_ROOT, f"{prog_id}\\DefaultIcon") as icon_key:
                    icon_val, _ = winreg.QueryValueEx(icon_key, "")
                    if icon_val:
                        icon_val = os.path.expandvars(icon_val.strip('\"'))
                        if "," in icon_val:
                            p, idx = icon_val.rsplit(",", 1)
                            return (p.strip(), int(idx.strip()))
                        return (icon_val.strip(), 0)
        except Exception:
            pass

    return default_doc_icon


def convert_image_to_ico(source_image_path: str, target_ico_path: str) -> None:
    """将 PNG/JPG/JPEG 转换为包含 Windows 标准多尺寸的 ICO 文件"""
    with Image.open(source_image_path) as img:
        img = img.convert("RGBA")
        max_dim = max(img.size)
        padded = Image.new("RGBA", (max_dim, max_dim), (0, 0, 0, 0))
        offset = ((max_dim - img.width) // 2, (max_dim - img.height) // 2)
        padded.paste(img, offset)

        resolutions = [
            (256, 256),
            (128, 128),
            (64, 64),
            (48, 48),
            (32, 32),
            (16, 16),
        ]
        padded.save(target_ico_path, format="ICO", sizes=resolutions)


def create_single_shortcut(
    target_path: str,
    dest_dir: str,
    safe_name: str,
    is_dir: bool = False,
    icon_tuple: tuple = None,
    is_start_menu: bool = False
) -> str:
    """
    创建单个 .lnk 快捷方式（自动兼容 CloudDrive2 等虚拟挂载盘及跨会话盘符）
    """
    os.makedirs(dest_dir, exist_ok=True)
    lnk_path = os.path.join(dest_dir, f"{safe_name}.lnk")

    ext = os.path.splitext(target_path)[1].lower()
    is_executable = ext in (".exe", ".bat", ".cmd", ".msc", ".cpl", ".ps1") or is_dir
    is_cloud_target = is_virtual_or_cloud_path(target_path)

    # 开始菜单非可执行文件，或位于 CloudDrive2 虚拟盘/跨会话盘符上的目标，均通过 explorer.exe 代理
    if (is_start_menu and not is_executable) or is_cloud_target:
        final_target = os.path.expandvars(r"%SystemRoot%\explorer.exe")
        final_args = f'"{target_path}"'
        work_dir = os.path.expandvars("%USERPROFILE%")
    else:
        final_target = target_path
        final_args = ""
        work_dir = target_path if is_dir else os.path.dirname(target_path)

    icon_path, icon_index = icon_tuple if icon_tuple else (None, 0)

    # 引擎 1：优先采用 IShellLink 原生接口
    try:
        sl = pythoncom.CoCreateInstance(
            shell.CLSID_ShellLink,
            None,
            pythoncom.CLSCTX_INPROC_SERVER,
            shell.IID_IShellLink
        )
        sl.SetPath(final_target)
        if final_args:
            sl.SetArguments(final_args)
        if work_dir:
            sl.SetWorkingDirectory(work_dir)
        if icon_path and os.path.isfile(icon_path):
            sl.SetIconLocation(icon_path, icon_index)

        pf = sl.QueryInterface(pythoncom.IID_IPersistFile)
        pf.Save(lnk_path, True)
        return lnk_path
    except Exception:
        pass

    # 引擎 2：回退至 WScript.Shell
    ws_shell = win32com.client.Dispatch("WScript.Shell")
    shortcut = ws_shell.CreateShortcut(lnk_path)
    shortcut.TargetPath = final_target
    if final_args:
        shortcut.Arguments = final_args
    if work_dir:
        shortcut.WorkingDirectory = work_dir
    if icon_path and os.path.isfile(icon_path):
        shortcut.IconLocation = f"{icon_path},{icon_index}"

    shortcut.Save()
    return lnk_path


def create_shortcuts_in_targets(
    target_path: str,
    shortcut_name: str,
    is_dir: bool = False,
    custom_icon_path: str = None
) -> list:
    """在当前用户的桌面和开始菜单两个位置同时创建快捷方式"""
    safe_name = get_safe_base_name(shortcut_name, is_dir=False) or get_safe_base_name(target_path, is_dir=is_dir)

    if custom_icon_path and os.path.isfile(custom_icon_path):
        effective_icon = (custom_icon_path, 0)
    else:
        effective_icon = resolve_default_icon(target_path, is_dir=is_dir)

    ws_shell = win32com.client.Dispatch("WScript.Shell")
    desktop_dir = ws_shell.SpecialFolders("Desktop")
    start_menu_dir = ws_shell.SpecialFolders("Programs")

    target_dirs = [
        ("桌面", desktop_dir, False),
        ("开始菜单", start_menu_dir, True),
    ]

    created_paths = []
    for label, folder, is_sm in target_dirs:
        try:
            lnk = create_single_shortcut(
                target_path, folder, safe_name, is_dir=is_dir, icon_tuple=effective_icon, is_start_menu=is_sm
            )
            created_paths.append(lnk)
            print(f" [+] 成功创建至 [{label}]: {lnk}")
        except Exception as e:
            print(f" [!] 写入 [{label}] 失败 ({e})")

    return created_paths


def copy_files_to_clipboard(file_paths: list):
    """将文件以 CF_HDROP 格式放入 Windows 剪贴板，支持直接 Ctrl+V 粘贴文件"""
    if not file_paths:
        return

    offset = 20
    files_bytes = ("\0".join(file_paths) + "\0\0").encode("utf-16le")
    dropfiles_header = struct.pack("IIIII", offset, 0, 0, 0, 1)
    hdrop_data = dropfiles_header + files_bytes

    for _ in range(5):
        is_opened = False
        try:
            win32clipboard.OpenClipboard()
            is_opened = True
            win32clipboard.EmptyClipboard()
            win32clipboard.SetClipboardData(win32clipboard.CF_HDROP, hdrop_data)
            win32clipboard.SetClipboardText("\r\n".join(file_paths), win32clipboard.CF_UNICODETEXT)
            break
        except Exception:
            time.sleep(0.1)
        finally:
            if is_opened:
                win32clipboard.CloseClipboard()


def show_mouse_toast(shortcut_name: str, created_files: list):
    """在鼠标指针旁弹窗展示创建结果"""
    class POINT(ctypes.Structure):
        _fields_ = [("x", ctypes.c_long), ("y", ctypes.c_long)]

    pt = POINT()
    ctypes.windll.user32.GetCursorPos(ctypes.byref(pt))

    root = tk.Tk()
    root.withdraw()
    root.overrideredirect(True)
    root.attributes("-topmost", True)
    root.attributes("-alpha", 0.94)

    BG_COLOR = "#181a20"
    BOX_BG = "#131418"
    BORDER_COLOR = "#2c2e3e"
    ACCENT_BLUE = "#58a6ff"
    HIGHLIGHT_GREEN = "#7ee787"
    TEXT_MUTED = "#8b949e"
    TEXT_MAIN = "#c9d1d9"
    DIVIDER_COLOR = "#282a36"

    container = tk.Frame(root, bg=BG_COLOR, highlightthickness=1, highlightbackground=BORDER_COLOR, padx=14, pady=12)
    container.pack(fill="both", expand=True)

    header_frame = tk.Frame(container, bg=BG_COLOR)
    header_frame.pack(fill="x", anchor="w", pady=(0, 6))

    icon_label = tk.Label(header_frame, text="📋", font=("Segoe UI Emoji", 11), bg=BG_COLOR, fg=ACCENT_BLUE)
    icon_label.pack(side="left", padx=(0, 6))

    title_label = tk.Label(header_frame, text="Quick Copied (Last Used)", font=("Consolas", 11, "bold"), bg=BG_COLOR, fg=ACCENT_BLUE)
    title_label.pack(side="left")

    name_frame = tk.Frame(container, bg=BG_COLOR)
    name_frame.pack(fill="x", anchor="w", pady=(0, 2))

    lbl_prefix = tk.Label(name_frame, text="Shortcut: ", font=("Consolas", 10, "bold"), bg=BG_COLOR, fg=HIGHLIGHT_GREEN)
    lbl_prefix.pack(side="left")

    lbl_val = tk.Label(name_frame, text=shortcut_name, font=("Consolas", 10, "bold"), bg=BG_COLOR, fg=HIGHLIGHT_GREEN)
    lbl_val.pack(side="left")

    count_label = tk.Label(container, text=f"Items copied: {len(created_files)}", font=("Consolas", 9), bg=BG_COLOR, fg=TEXT_MUTED)
    count_label.pack(anchor="w", pady=(0, 8))

    divider = tk.Frame(container, bg=DIVIDER_COLOR, height=1)
    divider.pack(fill="x", pady=(0, 8))

    list_box = tk.Frame(container, bg=BOX_BG, highlightthickness=1, highlightbackground=BORDER_COLOR, padx=10, pady=8)
    list_box.pack(fill="both", expand=True)

    for path in created_files:
        row = tk.Frame(list_box, bg=BOX_BG)
        row.pack(fill="x", anchor="w", pady=2)

        file_icon = tk.Label(row, text="📄", font=("Segoe UI Emoji", 9), bg=BOX_BG, fg=ACCENT_BLUE)
        file_icon.pack(side="left", padx=(0, 6))

        parent_tag = "Desktop" if "Desktop" in path else "StartMenu"
        display_text = f"[{parent_tag}] {os.path.basename(path)}"

        item_txt = tk.Label(row, text=display_text, font=("Consolas", 9), bg=BOX_BG, fg=TEXT_MAIN)
        item_txt.pack(side="left")

    root.bind("<Button-1>", lambda e: root.destroy())

    root.update_idletasks()
    win_w = root.winfo_reqwidth()
    win_h = root.winfo_reqheight()
    screen_w = root.winfo_screenwidth()
    screen_h = root.winfo_screenheight()

    pos_x = pt.x + 16
    pos_y = pt.y + 16

    if pos_x + win_w > screen_w:
        pos_x = pt.x - win_w - 10
    if pos_y + win_h > screen_h:
        pos_y = pt.y - win_h - 10

    root.geometry(f"{win_w}x{win_h}+{pos_x}+{pos_y}")
    root.deiconify()
    root.after(3000, root.destroy)
    root.mainloop()


def select_custom_icon_file(initial_dir: str):
    """弹出原生文件选择框并强制前台获取焦点"""
    root = tk.Tk()
    root.withdraw()
    root.wm_attributes("-topmost", 1)

    safe_init_dir = initial_dir if (initial_dir and safe_exists(initial_dir)) else os.path.expanduser("~")
    file_path = filedialog.askopenfilename(
        parent=root,
        initialdir=safe_init_dir,
        title="选择快捷方式图标图片",
        filetypes=[
            ("图像文件", "*.ico;*.png;*.jpg;*.jpeg"),
            ("所有文件", "*.*"),
        ],
    )
    root.destroy()
    return file_path


def main():
    set_terminal_appearance()

    target_path = None
    is_dir = False
    info_msg = None

    if len(sys.argv) > 1:
        full_arg = " ".join(sys.argv[1:])
        target_path, is_dir, info_msg = resolve_target_path(full_arg)
        if not target_path:
            target_path, is_dir, _ = resolve_target_path(sys.argv[1])

    if not target_path:
        target_path, is_dir = get_active_explorer_path()

    if not target_path:
        print("\n [!] 错误：未检测到有效的文件或文件夹。")
        if len(sys.argv) > 1:
            print(f"     接收到的参数: {' '.join(sys.argv[1:])}")
        if info_msg:
            print(f"     诊断信息: {info_msg}")
        print("\n 请按任意键退出终端...")
        msvcrt.getch()
        sys.exit(1)

    item_type_label = "文件夹" if is_dir else "文件"
    icon_emoji = "📁" if is_dir else "📄"

    default_name = get_safe_base_name(target_path, is_dir=is_dir)

    script_dir = os.path.dirname(os.path.abspath(__file__))
    cache_dir = os.path.join(script_dir, "icon_cache")
    os.makedirs(cache_dir, exist_ok=True)

    print("\n" + "=" * 80)
    print("                              SHORTCUT CREATOR                                  ")
    print("=" * 80)
    print(f"\n {icon_emoji} 目标{item_type_label}:\n    {target_path}")
    if info_msg:
        print(f"    ({info_msg})")
    print()

    # Step 1: 命名
    print(" [Step 1/2] 快捷方式命名")
    print(f'   默认名称: "{default_name}" (直接按 Enter 保留默认名称)')
    try:
        user_input = input("   自定义名称 > ").strip()
    except (KeyboardInterrupt, EOFError):
        print("\n\n [!] 用户已取消操作。")
        sys.exit(0)

    final_name = user_input if user_input else default_name
    print(f'   --> 快捷方式将命名为: "{final_name}.lnk"\n')

    # Step 2: 图标选择模式
    print(" [Step 2/2] 图标类型选择")
    print(f"   [ Tab ]   使用系统默认{item_type_label}图标")
    print("   [ Enter ] 选择自定义图片 (PNG / JPG / ICO)")
    print("   [ Esc ]   取消操作")
    print("\n 等待键盘按键中...")

    selected_icon_path = None
    open_dialog_dir = target_path if is_dir else os.path.dirname(target_path)

    while True:
        key = msvcrt.getch()

        if key in (b"\x00", b"\xe0"):
            msvcrt.getch()
            continue

        if key == b"\t":
            print(f"\n [*] 已选择：系统默认{item_type_label}快捷方式图标")
            selected_icon_path = None
            break

        elif key in (b"\r", b"\n"):
            print("\n [*] 正在打开文件选择窗口...")
            picked_file = select_custom_icon_file(open_dialog_dir)

            if not picked_file:
                print(f" [!] 未选择图片，自动回退为默认{item_type_label}图标。")
                selected_icon_path = None
                break

            ext = os.path.splitext(picked_file)[1].lower()
            if ext == ".ico":
                selected_icon_path = picked_file
            else:
                file_hash = hashlib.md5(picked_file.encode("utf-8", errors="ignore")).hexdigest()[:8]
                cached_ico = os.path.join(cache_dir, f"{default_name}_{file_hash}.ico")
                try:
                    convert_image_to_ico(picked_file, cached_ico)
                    selected_icon_path = cached_ico
                    print(" [*] 图片已高清无损转换为多阶 ICO 缓存文件。")
                except Exception as err:
                    print(f" [!] 转换失败 ({err})，将使用默认{item_type_label}图标。")
                    selected_icon_path = None
            break

        elif key in (b"\x1b", b"\x03"):
            print("\n [!] 操作已取消。")
            time.sleep(0.8)
            sys.exit(0)

    print("\n" + "-" * 80)
    created_shortcuts = create_shortcuts_in_targets(
        target_path, final_name, is_dir=is_dir, custom_icon_path=selected_icon_path
    )
    print("-" * 80)

    if created_shortcuts:
        copy_files_to_clipboard(created_shortcuts)
        print(" [√] 快捷方式已同步复制到剪贴板 (可直接在任意窗口 Ctrl+V 粘贴文件)。")
        show_mouse_toast(final_name, created_shortcuts)


if __name__ == "__main__":
    main()