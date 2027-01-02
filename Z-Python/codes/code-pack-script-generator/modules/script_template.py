# -*- coding: utf-8 -*-
"""独立打包脚本代码模板与源码生成逻辑 (支持可配置忽略目录与图片资源索引)。"""

import json
import os
from pathlib import Path

from .config import DEFAULT_IGNORE_DIRS
from .win_utils import get_windows_desktop

STANDALONE_SCRIPT_TEMPLATE = r'''import os
import sys
import time
import ctypes
from ctypes import wintypes
import subprocess
from datetime import datetime
from pathlib import Path

# ==============================================================================
# 0. 强制 UTF-8 标准输出配置 (解决英文 Windows cp1252 代码页打印中文报错)
# ==============================================================================
if sys.platform == "win32":
    try:
        ctypes.windll.kernel32.SetConsoleOutputCP(65001)
        ctypes.windll.kernel32.SetConsoleCP(65001)
    except Exception:
        pass

for _stream in (sys.stdout, sys.stderr):
    if hasattr(_stream, "reconfigure"):
        try:
            _stream.reconfigure(encoding="utf-8", errors="replace")
        except Exception:
            pass

# ==============================================================================
# 1. 核心配置与目标定义
# ==============================================================================
PROJECT_TITLE = __PROJECT_TITLE__
OUTPUT_FILENAME = __OUTPUT_FILENAME__
ROOT_DIR = Path(__ROOT_DIR__)


def get_desktop_dir() -> Path:
    if sys.platform == "win32":
        try:
            shell32 = ctypes.windll.shell32
            shell32.SHGetFolderPathW.argtypes = [
                wintypes.HWND, ctypes.c_int, wintypes.HANDLE, wintypes.DWORD, wintypes.LPWSTR
            ]
            shell32.SHGetFolderPathW.restype = ctypes.c_long
            buf = ctypes.create_unicode_buffer(wintypes.MAX_PATH)
            if shell32.SHGetFolderPathW(None, 0x0000, None, 0, buf) == 0:
                p = Path(buf.value)
                if p.exists():
                    return p
        except Exception:
            pass
    return Path.home() / "Desktop"


OUTPUT_FILE = get_desktop_dir() / OUTPUT_FILENAME

# 扫描目标（严格按优先级顺序排列，文件夹自动包含所有子目录）
TARGET_PATHS = [
__TARGET_PATHS__
]

# 扫描时忽略的文件夹名称（匹配任意层级同名目录）
IGNORE_DIRS = __IGNORE_DIRS__

# 扫描时忽略的指定路径（支持相对路径与绝对路径，自动连同其子目录一并跳过）
IGNORE_PATH_RULES = __IGNORE_PATH_RULES__

# 明确跳过正文打包的二进制/非正文后缀（.svg 仅入图片索引；.psd 等设计源文件不入图片索引）
BINARY_EXTENSIONS = {
    ".exe", ".dll", ".so", ".dylib", ".bin", ".obj", ".o", ".a", ".lib",
    ".pyc", ".pyo", ".pyd", ".class", ".jar", ".war",
    ".zip", ".rar", ".7z", ".tar", ".gz", ".bz2", ".xz", ".iso",
    ".png", ".jpg", ".jpeg", ".gif", ".bmp", ".ico", ".webp", ".svg", ".psd",
    ".mp3", ".wav", ".flac", ".aac", ".ogg", ".mp4", ".avi", ".mkv", ".mov",
    ".pdf", ".doc", ".docx", ".xls", ".xlsx", ".ppt", ".pptx",
    ".db", ".sqlite", ".sqlite3", ".mdb", ".ttf", ".otf", ".woff", ".woff2"
}

IMAGE_EXTENSIONS = {".png", ".jpg", ".jpeg", ".gif", ".bmp", ".ico", ".webp", ".svg"}

INCLUDE_ALL_TEXT_FILES = __INCLUDE_ALL_TEXT__
ENABLE_IMAGE_INDEX = __ENABLE_IMAGE_INDEX__

ALLOWED_EXTENSIONS = {
__ALLOWED_EXTENSIONS__
}

IMAGE_TYPE_DESC_MAP = {
    ".png": "PNG 图片", ".jpg": "JPG 图片", ".jpeg": "JPEG 图片", ".gif": "GIF 图片",
    ".bmp": "BMP 图片", ".ico": "ICO 图标", ".webp": "WebP 图片", ".svg": "SVG 矢量图"
}

LANG_TAG_MAP = {
    ".ahk": "autohotkey", ".json": "json", ".py": "python", ".bat": "batch",
    ".cmd": "batch", ".vbs": "vbscript", ".ps1": "powershell", ".ini": "ini",
    ".txt": "text", ".md": "markdown", ".yaml": "yaml", ".yml": "yaml",
    ".xml": "xml", ".html": "html", ".css": "css", ".js": "javascript",
    ".ts": "typescript", ".tsx": "tsx", ".jsx": "jsx", ".c": "c", ".cpp": "cpp",
    ".h": "c", ".cs": "csharp", ".java": "java", ".go": "go", ".rs": "rust",
    ".sql": "sql", ".sh": "bash", ".toml": "toml", ".lua": "lua",
    ".php": "php", ".rb": "ruby"
}

TYPE_DESC_MAP = {
    ".ahk": "AutoHotkey 脚本", ".json": "JSON 配置文件", ".py": "Python 脚本",
    ".bat": "Windows 批处理", ".cmd": "Windows 批处理", ".vbs": "VBScript 脚本",
    ".ps1": "PowerShell 脚本", ".ini": "配置文件", ".txt": "文本文件",
    ".md": "Markdown 文档", ".yaml": "YAML 配置", ".yml": "YAML 配置",
    ".xml": "XML 数据文件", ".html": "HTML 网页", ".css": "CSS 样式表",
    ".js": "JavaScript 脚本", ".ts": "TypeScript 脚本", ".c": "C 源码",
    ".cpp": "C++ 源码", ".h": "C/C++ 头文件", ".cs": "C# 源码",
    ".java": "Java 源码", ".go": "Go 源码", ".rs": "Rust 源码",
    ".sql": "SQL 脚本", ".sh": "Shell 脚本", ".toml": "TOML 配置", ".lua": "Lua 脚本"
}


# ==============================================================================
# 2. Windows 原生文件对象剪贴板引擎 (PowerShell STA .NET 驱动)
# ==============================================================================
def copy_file_to_clipboard(file_path: Path) -> bool:
    if not file_path.exists():
        return False

    abs_path = str(file_path.resolve()).replace("'", "''")
    ps_cmd = (
        "Add-Type -AssemblyName System.Windows.Forms; "
        "$files = New-Object System.Collections.Specialized.StringCollection; "
        f"$files.Add('{abs_path}'); "
        "[System.Windows.Forms.Clipboard]::SetFileDropList($files); "
        "if ([System.Windows.Forms.Clipboard]::ContainsFileDropList()) { exit 0 } else { exit 1 }"
    )

    try:
        creation_flags = 0x08000000 if sys.platform == "win32" else 0
        proc = subprocess.run(
            ["powershell", "-NoProfile", "-Sta", "-Command", ps_cmd],
            capture_output=True, text=True, encoding="utf-8",
            errors="replace", creationflags=creation_flags
        )
        return proc.returncode == 0
    except Exception as e:
        print(f"[!] 剪贴板调用异常: {e}")
        return False


# ==============================================================================
# 3. Windows 句柄强制释放与进程强杀引擎 (调用系统 Restart Manager API)
# ==============================================================================
def force_close_and_release(file_path: Path):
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

    session_key = (wintypes.WCHAR * 33)()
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
            session_handle, ctypes.byref(n_proc_needed),
            ctypes.byref(n_proc), None, ctypes.byref(reboot_reasons)
        )
        if res == 234 or n_proc_needed.value > 0:
            class RM_UNIQUE_PROCESS(ctypes.Structure):
                _fields_ = [("dwProcessId", wintypes.DWORD), ("ProcessStartTime", wintypes.FILETIME)]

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
                session_handle, ctypes.byref(n_proc_needed),
                ctypes.byref(n_proc), proc_info, ctypes.byref(reboot_reasons)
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
# 4. 忽略规则匹配、递归文件与图片收集引擎
# ==============================================================================
_IS_WIN = (sys.platform == "win32")
_IGNORE_NAMES_CMP = {d.lower() if _IS_WIN else d for d in IGNORE_DIRS}


def _norm_posix_path(raw: str) -> str:
    p = raw.replace("\\", "/").rstrip("/")
    if len(p) == 2 and p[1] == ":":
        return p + "/"
    return p


def _prep_path_rules():
    abs_rules = []
    rel_rules = []
    for raw in IGNORE_PATH_RULES:
        norm = _norm_posix_path(str(raw).strip().strip('"').strip("'"))
        if not norm:
            continue
        is_abs = Path(norm).is_absolute() or (len(norm) >= 2 and norm[1] == ":")
        cmp_val = norm.lower() if _IS_WIN else norm
        if is_abs:
            abs_rules.append(cmp_val)
        else:
            rel_rules.append(cmp_val)
    return abs_rules, rel_rules


_ABS_IGNORE_RULES, _REL_IGNORE_RULES = _prep_path_rules()
_ROOT_DIR_RESOLVED = ROOT_DIR.resolve()


def _match_prefix(candidate: str, rule: str) -> bool:
    return candidate == rule or candidate.startswith(rule.rstrip("/") + "/")


def is_ignored_dir(dir_path: Path, dir_name: str, target: Path, is_root_target: bool = False) -> bool:
    if not is_root_target:
        name_cmp = dir_name.lower() if _IS_WIN else dir_name
        if name_cmp in _IGNORE_NAMES_CMP:
            return True

    if not _ABS_IGNORE_RULES and not _REL_IGNORE_RULES:
        return False

    try:
        abs_resolved = dir_path.resolve()
    except Exception:
        abs_resolved = dir_path
    abs_norm = _norm_posix_path(str(abs_resolved))
    abs_cmp = abs_norm.lower() if _IS_WIN else abs_norm

    for rule in _ABS_IGNORE_RULES:
        if _match_prefix(abs_cmp, rule):
            return True

    if _REL_IGNORE_RULES:
        rel_candidates = []
        try:
            r_root = _norm_posix_path(str(abs_resolved.relative_to(_ROOT_DIR_RESOLVED)))
            if r_root and r_root != ".":
                rel_candidates.append(r_root)
        except Exception:
            pass
        if not is_root_target:
            try:
                r_tgt = _norm_posix_path(str(abs_resolved.relative_to(target.resolve())))
                if r_tgt and r_tgt != ".":
                    rel_candidates.append(r_tgt)
                    rel_candidates.append(f"{target.name}/{r_tgt}")
            except Exception:
                pass
        for cand in rel_candidates:
            cand_cmp = cand.lower() if _IS_WIN else cand
            for rule in _REL_IGNORE_RULES:
                if _match_prefix(cand_cmp, rule):
                    return True
    return False


def is_text_file(fpath: Path) -> bool:
    if fpath.suffix.lower() in BINARY_EXTENSIONS:
        return False
    try:
        with open(fpath, "rb") as f:
            chunk = f.read(4096)
        return b"\x00" not in chunk
    except Exception:
        return False


def is_image_file(fpath: Path) -> bool:
    return fpath.suffix.lower() in IMAGE_EXTENSIONS


def is_allowed_file(fpath: Path, explicitly_selected: bool = False) -> bool:
    if fpath.resolve() == OUTPUT_FILE.resolve():
        return False
    if is_image_file(fpath):
        return False
    if explicitly_selected:
        return is_text_file(fpath)
    if INCLUDE_ALL_TEXT_FILES:
        return is_text_file(fpath)
    return fpath.suffix.lower() in ALLOWED_EXTENSIONS


def collect_target_files(targets):
    code_list = []
    image_list = []
    seen_code = set()
    seen_images = set()

    for target in targets:
        if not target.exists():
            print(f"[!] 警告：路径未找到，已跳过 -> {target}")
            continue

        if target.is_file():
            resolved = target.resolve()
            if ENABLE_IMAGE_INDEX and is_image_file(target):
                if resolved not in seen_images:
                    image_list.append((target, target))
                    seen_images.add(resolved)
            elif is_allowed_file(target, explicitly_selected=True) and resolved not in seen_code:
                code_list.append((target, target))
                seen_code.add(resolved)
        elif target.is_dir():
            if is_ignored_dir(target, target.name, target, is_root_target=True):
                print(f"[i] 已忽略目录 -> {target}")
                continue
            for root, dirs, files in os.walk(target):
                kept_dirs = []
                for d in sorted(dirs):
                    sub_path = Path(root) / d
                    if is_ignored_dir(sub_path, d, target):
                        continue
                    kept_dirs.append(d)
                dirs[:] = kept_dirs
                for f in sorted(files):
                    fpath = Path(root) / f
                    resolved = fpath.resolve()
                    if ENABLE_IMAGE_INDEX and is_image_file(fpath):
                        if resolved not in seen_images:
                            image_list.append((fpath, target))
                            seen_images.add(resolved)
                    elif is_allowed_file(fpath, explicitly_selected=False) and resolved not in seen_code:
                        code_list.append((fpath, target))
                        seen_code.add(resolved)

    return code_list, image_list


def format_relative_path(fpath: Path, target: Path) -> str:
    try:
        rel = fpath.relative_to(ROOT_DIR)
        if str(rel) != ".":
            return str(rel)
    except ValueError:
        pass
    if target.is_dir():
        return str(Path(target.name) / fpath.relative_to(target))
    return fpath.name


def read_text_smart(fpath: Path) -> str:
    raw = fpath.read_bytes()
    if raw.startswith((b"\xff\xfe", b"\xfe\xff")):
        text = raw.decode("utf-16", errors="replace")
    else:
        text = None
        for enc in ("utf-8-sig", "utf-8", "gbk"):
            try:
                text = raw.decode(enc)
                break
            except UnicodeDecodeError:
                continue
        if text is None:
            text = raw.decode("utf-8", errors="replace")
    return text.replace("\r\n", "\n").replace("\r", "\n")


def make_code_fence(content: str) -> str:
    max_ticks = 2
    cur_ticks = 0
    for ch in content:
        if ch == "`":
            cur_ticks += 1
            if cur_ticks > max_ticks:
                max_ticks = cur_ticks
        else:
            cur_ticks = 0
    return "`" * (max_ticks + 1)


# ==============================================================================
# 5. Markdown 打包写入主流程
# ==============================================================================
def main() -> bool:
    print("=" * 65)
    print(f"        {PROJECT_TITLE} -> {OUTPUT_FILE.name}")
    print("=" * 65)
    print(f"[*] 项目根目录: {ROOT_DIR}")
    print(f"[*] 目标保存至: {OUTPUT_FILE}")
    print(f"[*] 忽略规则: {len(IGNORE_DIRS)} 个目录名, {len(IGNORE_PATH_RULES)} 条路径")

    force_close_and_release(OUTPUT_FILE)

    files, image_files = collect_target_files(TARGET_PATHS)
    if not files and not image_files:
        print("[x] 错误：未检索到任何符合条件的代码文件或图片！")
        print("    -> 请检查目标文件夹是否为空，或忽略/过滤规则是否过严。")
        return False

    if ENABLE_IMAGE_INDEX and image_files:
        print(f"[*] 共检索到 {len(files)} 个代码文件、{len(image_files)} 张图片，正在读取内容与元数据...")
    else:
        print(f"[*] 共检索到 {len(files)} 个代码文件，正在读取内容与元数据...")

    records = []
    total_lines = 0
    total_size_bytes = 0
    for idx, (fpath, target) in enumerate(files, 1):
        rel_path = format_relative_path(fpath, target)
        ext = fpath.suffix.lower()
        fsize = fpath.stat().st_size
        total_size_bytes += fsize
        content = read_text_smart(fpath)
        line_count = len(content.splitlines())
        total_lines += line_count
        records.append({
            "idx": idx, "path": fpath, "rel": rel_path, "name": fpath.name,
            "ext": ext if ext else "(无后缀)",
            "type_desc": TYPE_DESC_MAP.get(ext, "其他文本代码"),
            "lang": LANG_TAG_MAP.get(ext, "text"),
            "size_kb": round(fsize / 1024, 2), "lines": line_count,
            "content": content.rstrip("\n")
        })

    image_records = []
    total_img_bytes = 0
    if ENABLE_IMAGE_INDEX and image_files:
        for idx, (fpath, target) in enumerate(image_files, 1):
            rel_path = format_relative_path(fpath, target)
            ext = fpath.suffix.lower()
            try:
                fsize = fpath.stat().st_size
            except OSError:
                fsize = 0
            total_img_bytes += fsize
            image_records.append({
                "idx": idx, "path": fpath.resolve(), "rel": rel_path, "name": fpath.name,
                "type_desc": IMAGE_TYPE_DESC_MAP.get(ext, "图片文件"),
                "size_kb": round(fsize / 1024, 2)
            })

    now_str = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    total_size_kb = round(total_size_bytes / 1024, 2)
    summary_parts = []
    if records:
        summary_parts.extend([
            f"共 **{len(records)}** 个模块与脚本",
            f"总行数：**{total_lines}** 行",
            f"代码大小：**{total_size_kb} KB**"
        ])
    if image_records:
        summary_parts.append(f"图片资源：**{len(image_records)}** 张（**{round(total_img_bytes / 1024, 2)} KB**）")

    md_lines = [
        f"# {PROJECT_TITLE} (完整模块化代码归档)", "",
        f"> **生成时间**：{now_str}  ",
        f"> **根目录位置**：`{ROOT_DIR}`  ",
        f"> **归档文件清单**：{' | '.join(summary_parts)}  ", "",
        "---", ""
    ]

    if records:
        md_lines.extend([
            "## 📑 模块与文件索引 (Table of Contents)", "",
            "| 序号 | 文件名 | 相对路径 | 文件类型 | 大小 (KB) | 代码行数 |",
            "| :---: | :--- | :--- | :---: | :---: | :---: |"
        ])
        for r in records:
            md_lines.append(
                f"| {r['idx']:02d} | `{r['name']}` | `{r['rel']}` | {r['type_desc']} | {r['size_kb']} | {r['lines']} |"
            )
        md_lines.extend(["", "---", ""])

    if image_records:
        md_lines.extend([
            "## 🖼️ 图片资源索引 (Image Assets)", "",
            "| 序号 | 文件名 | 相对路径 | 绝对路径 | 格式 | 大小 (KB) |",
            "| :---: | :--- | :--- | :--- | :---: | :---: |"
        ])
        for img in image_records:
            md_lines.append(
                f"| {img['idx']:02d} | `{img['name']}` | `{img['rel']}` | `{img['path']}` | {img['type_desc']} | {img['size_kb']} |"
            )
        md_lines.extend(["", "---", ""])

    if records:
        md_lines.extend(["## 💻 代码正文详情", ""])
        for r in records:
            print(f"[{r['idx']:02d}/{len(records):02d}] 正在打包: {r['rel']}")
            fence = make_code_fence(r["content"])
            md_lines.extend([
                f"### {r['idx']:02d}. `{r['rel']}`", "",
                f"* **文件名**：`{r['name']}`",
                f"* **相对路径**：`{r['rel']}`",
                f"* **绝对路径**：`{r['path']}`",
                f"* **文件类型**：{r['type_desc']} (`{r['ext']}`)",
                f"* **代码行数**：{r['lines']} 行", "",
                f"{fence}{r['lang']}", r["content"], fence, "", "---", ""
            ])

    OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)
    with open(OUTPUT_FILE, "w", encoding="utf-8", newline="\n") as out_f:
        out_f.write("\n".join(md_lines))
    print("=" * 65)
    print(f"[√] 成功打包完成！目标文件已保存至桌面：\n    -> {OUTPUT_FILE}")

    if copy_file_to_clipboard(OUTPUT_FILE):
        print(f"[√] 剪贴板注入成功：已将 {OUTPUT_FILE.name} 作为【文件实体】存入剪贴板！")
        print("    -> 现在可直接在任意文件夹、微信、QQ、浏览器或邮件中按 Ctrl + V 粘贴该文件。")
        print("=" * 65)
        return True
    else:
        print("[x] 警告：未能将文件放入剪贴板，请检查是否有后台剪贴板监听程序锁定了通道。")
        print("=" * 65)
        return False


if __name__ == "__main__":
    ok = False
    try:
        ok = main()
    except Exception as exc:
        print(f"\n[x] 运行发生异常: {exc}")
        ok = False

    if "--no-pause" not in sys.argv:
        if ok:
            print("窗口将在 3 秒后自动关闭...")
            time.sleep(3)
        else:
            input("按回车键退出...")
'''


def parse_ignore_rules(raw_text: str) -> tuple[list[str], list[str]]:
    """解析忽略文件夹输入，拆分为 (纯目录名列表, 路径规则列表)。支持中英文逗号、分号与换行分隔。"""
    names: list[str] = []
    paths: list[str] = []
    seen_names: set[str] = set()
    seen_paths: set[str] = set()

    normalized = (
        raw_text.replace("，", ",").replace("；", ",").replace(";", ",").replace("\n", ",")
    )
    for token in normalized.split(","):
        cleaned = token.strip().strip('"').strip("'")
        if not cleaned:
            continue
        if "/" in cleaned or "\\" in cleaned:
            norm_path = cleaned.replace("\\", "/").rstrip("/")
            if len(norm_path) == 2 and norm_path[1] == ":":
                norm_path += "/"
            if not norm_path:
                continue
            key = norm_path.lower()
            if key not in seen_paths:
                seen_paths.add(key)
                paths.append(norm_path)
        else:
            key = cleaned.lower()
            if key not in seen_names:
                seen_names.add(key)
                names.append(cleaned)
    return names, paths


def compute_common_root(target_paths: list[str]) -> str:
    if not target_paths:
        return str(get_windows_desktop())
    try:
        common = Path(os.path.commonpath(target_paths))
        if common.is_file():
            return str(common.parent)
        if len(target_paths) == 1 and common == Path(target_paths[0]):
            return str(common.parent)
        return str(common)
    except ValueError:
        return str(Path(target_paths[0]).parent)


def build_standalone_script_code(
    project_title: str,
    md_filename: str,
    target_paths: list[str],
    allowed_exts: list[str],
    include_all_text: bool,
    enable_image_index: bool = True,
    ignore_dirs: list[str] | None = None,
    ignore_paths: list[str] | None = None,
) -> str:
    if ignore_dirs is None or ignore_paths is None:
        def_names, def_paths = parse_ignore_rules(DEFAULT_IGNORE_DIRS)
        if ignore_dirs is None:
            ignore_dirs = def_names
        if ignore_paths is None:
            ignore_paths = def_paths

    root_dir = compute_common_root(target_paths)
    targets_block = ",\n".join(f"    Path({json.dumps(p, ensure_ascii=False)})" for p in target_paths)
    exts_block = ",\n".join(f"    {json.dumps(e, ensure_ascii=False)}" for e in sorted(set(allowed_exts)))

    if ignore_dirs:
        ignore_dirs_block = "{\n" + ",\n".join(f"    {json.dumps(n, ensure_ascii=False)}" for n in ignore_dirs) + "\n}"
    else:
        ignore_dirs_block = "set()"

    if ignore_paths:
        ignore_paths_block = "[\n" + ",\n".join(f"    {json.dumps(p, ensure_ascii=False)}" for p in ignore_paths) + "\n]"
    else:
        ignore_paths_block = "[]"

    code = STANDALONE_SCRIPT_TEMPLATE
    code = code.replace("__PROJECT_TITLE__", json.dumps(project_title, ensure_ascii=False))
    code = code.replace("__OUTPUT_FILENAME__", json.dumps(md_filename, ensure_ascii=False))
    code = code.replace("__ROOT_DIR__", json.dumps(root_dir, ensure_ascii=False))
    code = code.replace("__TARGET_PATHS__", targets_block)
    code = code.replace("__ALLOWED_EXTENSIONS__", exts_block)
    code = code.replace("__INCLUDE_ALL_TEXT__", repr(include_all_text))
    code = code.replace("__ENABLE_IMAGE_INDEX__", repr(enable_image_index))
    code = code.replace("__IGNORE_DIRS__", ignore_dirs_block)
    code = code.replace("__IGNORE_PATH_RULES__", ignore_paths_block)
    return code