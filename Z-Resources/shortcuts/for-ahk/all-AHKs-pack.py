import os
import sys
import ctypes
from ctypes import wintypes
import subprocess
from datetime import datetime
from pathlib import Path

# ==============================================================================
# 1. 核心配置与目标定义
# ==============================================================================
DEFAULT_ROOT = Path(r"C:\Users\raymond\Desktop\Hotkey-R")
SCRIPT_DIR = Path(__file__).resolve().parent if "__file__" in locals() else DEFAULT_ROOT
ROOT_DIR = SCRIPT_DIR if (SCRIPT_DIR / "raymond_hotkey.ahk").exists() else DEFAULT_ROOT

OUTPUT_FILE = ROOT_DIR / "all-AHKs.md"

# 扫描目标（严格按优先级顺序排列）
TARGET_PATHS = [
    ROOT_DIR / "raymond_hotkey.ahk",
    ROOT_DIR / "Z-Config",
    ROOT_DIR / "Z-Lib",
    ROOT_DIR / "Z-Modules"
]

# 允许纳入打包的代码与文本扩展名
ALLOWED_EXTENSIONS = {
    ".ahk", ".json", ".py", ".bat", ".cmd", ".vbs", ".ps1", ".ini", ".txt"
}

# 语言高亮标签映射
LANG_TAG_MAP = {
    ".ahk": "autohotkey",
    ".json": "json",
    ".py": "python",
    ".bat": "batch",
    ".cmd": "batch",
    ".vbs": "vbscript",
    ".ps1": "powershell",
    ".ini": "ini",
    ".txt": "text"
}

# 文件类型中文描述
TYPE_DESC_MAP = {
    ".ahk": "AutoHotkey 脚本",
    ".json": "JSON 配置文件",
    ".py": "Python 脚本",
    ".bat": "Windows 批处理",
    ".cmd": "Windows 批处理",
    ".vbs": "VBScript 脚本",
    ".ps1": "PowerShell 脚本",
    ".ini": "配置文件",
    ".txt": "文本文件"
}


# ==============================================================================
# 2. Windows 原生文件对象剪贴板引擎 (PowerShell STA .NET 驱动)
# ==============================================================================
def copy_file_to_clipboard(file_path: Path) -> bool:
    """
    通过 Windows 内置 PowerShell 调用 .NET WinForms 原生 Clipboard 引擎。
    将文件作为标准文件对象 (CF_HDROP 及 DropEffect 标识) 注入剪贴板。
    完全等同于在资源管理器中选中文件按 Ctrl + C。
    """
    if not file_path.exists():
        return False

    abs_path = str(file_path.resolve()).replace("'", "''")

    # 1. 载入 Windows Forms 核心库
    # 2. 构造 StringCollection 路径列表
    # 3. 注入系统剪贴板并即时校验是否设置成功
    ps_cmd = (
        "Add-Type -AssemblyName System.Windows.Forms; "
        "$files = New-Object System.Collections.Specialized.StringCollection; "
        f"$files.Add('{abs_path}'); "
        "[System.Windows.Forms.Clipboard]::SetFileDropList($files); "
        "if ([System.Windows.Forms.Clipboard]::ContainsFileDropList()) { exit 0 } else { exit 1 }"
    )

    try:
        # 0x08000000 = CREATE_NO_WINDOW，防止在后台被 AHK 调用时闪烁黑框
        creation_flags = 0x08000000 if sys.platform == "win32" else 0
        proc = subprocess.run(
            ["powershell", "-NoProfile", "-Sta", "-Command", ps_cmd],
            capture_output=True,
            text=True,
            creationflags=creation_flags
        )
        return proc.returncode == 0
    except Exception as e:
        print(f"[!] 剪贴板调用异常: {e}")
        return False


# ==============================================================================
# 3. Windows 句柄强制释放与进程强杀引擎 (调用系统 Restart Manager API)
# ==============================================================================
def force_close_and_release(file_path: Path):
    """
    检查目标文件是否被占用。如果被占用，使用 Windows 原生 Restart Manager
    检测锁定该文件的具体进程，并强行关闭该进程以完成覆盖。
    """
    if not file_path.exists():
        return

    try:
        with open(file_path, "a", encoding="utf-8"):
            pass
        return
    except PermissionError:
        print(f"[!] 检测到 {file_path.name} 正在被其他程序占用，正在执行强制关闭...")
    except Exception:
        pass

    try:
        rstrtmgr = ctypes.WinDLL("rstrtmgr")
    except Exception:
        subprocess.run(["taskkill", "/F", "/IM", "Typora.exe"], capture_output=True)
        return

    CCH_RM_SESSION_KEY = 32
    session_key = (wintypes.WCHAR * (CCH_RM_SESSION_KEY + 1))()
    session_handle = wintypes.DWORD()

    if rstrtmgr.RmStartSession(ctypes.byref(session_handle), 0, session_key) != 0:
        return

    try:
        file_paths = (wintypes.LPCWSTR * 1)(str(file_path.resolve()))
        if rstrtmgr.RmRegisterResources(session_handle, 1, file_paths, 0, None, 0, None) != 0:
            return

        n_proc_needed = wintypes.UINT(0)
        n_proc = wintypes.UINT(0)
        reboot_reasons = wintypes.DWORD()

        res = rstrtmgr.RmGetList(
            session_handle,
            ctypes.byref(n_proc_needed),
            ctypes.byref(n_proc),
            None,
            ctypes.byref(reboot_reasons)
        )

        if res == 234 or n_proc_needed.value > 0:
            class RM_UNIQUE_PROCESS(ctypes.Structure):
                _fields_ = [
                    ("dwProcessId", wintypes.DWORD),
                    ("ProcessStartTime", wintypes.FILETIME)
                ]

            class RM_PROCESS_INFO(ctypes.Structure):
                _fields_ = [
                    ("Process", RM_UNIQUE_PROCESS),
                    ("strAppName", wintypes.WCHAR * 256),
                    ("strServiceShortName", wintypes.WCHAR * 64),
                    ("ApplicationType", wintypes.DWORD),
                    ("AppStatus", wintypes.DWORD),
                    ("TSSessionId", wintypes.DWORD),
                    ("bRestartable", wintypes.BOOL)
                ]

            n_proc = wintypes.UINT(n_proc_needed.value)
            proc_info = (RM_PROCESS_INFO * n_proc.value)()

            if rstrtmgr.RmGetList(
                session_handle,
                ctypes.byref(n_proc_needed),
                ctypes.byref(n_proc),
                proc_info,
                ctypes.byref(reboot_reasons)
            ) == 0:
                for i in range(n_proc.value):
                    pid = proc_info[i].Process.dwProcessId
                    app_name = proc_info[i].strAppName
                    print(f"[*] 发现锁定进程: {app_name} (PID: {pid})，正在强制终止...")
                    subprocess.run(["taskkill", "/F", "/PID", str(pid)], capture_output=True)
    finally:
        rstrtmgr.RmEndSession(session_handle)

    try:
        if file_path.exists():
            file_path.unlink()
    except Exception:
        pass


# ==============================================================================
# 4. 递归文件收集与排序引擎
# ==============================================================================
def collect_code_files(targets, allowed_exts):
    file_list = []
    seen_paths = set()

    for target in targets:
        if not target.exists():
            print(f"[!] 警告：路径未找到，已跳过 -> {target}")
            continue

        if target.is_file():
            if target.suffix.lower() in allowed_exts and target not in seen_paths:
                file_list.append(target)
                seen_paths.add(target)
        elif target.is_dir():
            for root, _, files in os.walk(target):
                for f in sorted(files):
                    fpath = Path(root) / f
                    if fpath.suffix.lower() in allowed_exts and fpath not in seen_paths:
                        file_list.append(fpath)
                        seen_paths.add(fpath)

    return file_list


# ==============================================================================
# 5. Markdown 打包写入主流程
# ==============================================================================
def main():
    print("=" * 65)
    print("        Hotkey-R 模块化代码库打包器 -> all-AHKs.md")
    print("=" * 65)
    print(f"[*] 项目根目录: {ROOT_DIR}")
    print(f"[*] 目标保存至: {OUTPUT_FILE}")

    # 1. 强行解除占用并关闭锁定目标文件的进程
    force_close_and_release(OUTPUT_FILE)

    # 2. 收集代码文件
    files = collect_code_files(TARGET_PATHS, ALLOWED_EXTENSIONS)
    if not files:
        print("[x] 错误：未检索到任何符合条件的代码文件！")
        return

    print(f"[*] 共检索到 {len(files)} 个代码文件，正在读取内容与元数据...")

    # 3. 解析与缓冲文件内容
    records = []
    total_lines = 0
    total_size_bytes = 0

    for idx, fpath in enumerate(files, 1):
        rel_path = fpath.relative_to(ROOT_DIR)
        ext = fpath.suffix.lower()
        size_kb = round(fpath.stat().st_size / 1024, 2)
        total_size_bytes += fpath.stat().st_size

        try:
            content = fpath.read_text(encoding="utf-8")
        except UnicodeDecodeError:
            try:
                content = fpath.read_text(encoding="utf-8-sig")
            except UnicodeDecodeError:
                content = fpath.read_text(encoding="gbk", errors="replace")

        line_count = len(content.splitlines())
        total_lines += line_count

        records.append({
            "idx": idx,
            "path": fpath,
            "rel": str(rel_path),
            "name": fpath.name,
            "ext": ext,
            "type_desc": TYPE_DESC_MAP.get(ext, "其他文本代码"),
            "lang": LANG_TAG_MAP.get(ext, "text"),
            "size_kb": size_kb,
            "lines": line_count,
            "content": content
        })

    # 4. 组装 Markdown 结构
    now_str = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    total_size_kb = round(total_size_bytes / 1024, 2)

    md_lines = [
        "# Hotkey-R Codebase (完整模块化代码归档)",
        "",
        f"> **生成时间**：{now_str}  ",
        f"> **根目录位置**：`{ROOT_DIR}`  ",
        f"> **归档文件清单**：共 **{len(records)}** 个模块与脚本 | 总行数：**{total_lines}** 行 | 总大小：**{total_size_kb} KB**  ",
        "",
        "---",
        "",
        "## 📑 模块与文件索引 (Table of Contents)",
        "",
        "| 序号 | 文件名 | 相对路径 | 文件类型 | 大小 (KB) | 代码行数 |",
        "| :---: | :--- | :--- | :---: | :---: | :---: |"
    ]

    for r in records:
        md_lines.append(
            f"| {r['idx']:02d} | `{r['name']}` | `{r['rel']}` | {r['type_desc']} | {r['size_kb']} | {r['lines']} |"
        )

    md_lines.extend([
        "",
        "---",
        "",
        "## 💻 代码正文详情",
        ""
    ])

    for r in records:
        print(f"[{r['idx']:02d}/{len(records):02d}] 正在打包: {r['rel']}")
        md_lines.extend([
            f"### {r['idx']:02d}. `{r['rel']}`",
            "",
            f"* **文件名**：`{r['name']}`",
            f"* **相对路径**：`{r['rel']}`",
            f"* **绝对路径**：`{r['path']}`",
            f"* **文件类型**：{r['type_desc']} (`{r['ext']}`)",
            f"* **代码行数**：{r['lines']} 行",
            "",
            f"````{r['lang']}",
            r["content"],
            "````",
            "",
            "---",
            ""
        ])

    # 5. 直接强制覆盖写入目标文件（UTF-8 纯净写入）
    OUTPUT_FILE.write_text("\n".join(md_lines), encoding="utf-8")
    print("=" * 65)
    print(f"[√] 成功打包完成！目标文件已替换更新：\n    -> {OUTPUT_FILE}")

    # 6. 将生成的 Markdown 文件对象直接置入系统剪贴板 (CF_HDROP)
    if copy_file_to_clipboard(OUTPUT_FILE):
        print(f"[√] 剪贴板注入成功：已将 {OUTPUT_FILE.name} 作为【文件实体】存入剪贴板！")
        print(f"    -> 现在可直接在任意文件夹、微信、QQ、浏览器或邮件中按 Ctrl + V 粘贴该文件。")
    else:
        print(f"[x] 警告：未能将文件放入剪贴板，请检查是否有后台剪贴板监听程序锁定了通道。")
    print("=" * 65)


if __name__ == "__main__":
    main()