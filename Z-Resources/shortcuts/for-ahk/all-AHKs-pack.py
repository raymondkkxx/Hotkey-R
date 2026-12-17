import os
import re
import sys
import time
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
ROOT_DIR = SCRIPT_DIR if (SCRIPT_DIR / "Hotkey-R.ahk").exists() else DEFAULT_ROOT

# 分卷输出配置（生成 3 个带后缀的 Markdown 文件）
OUTPUT_PREFIX = "all-AHKs"
OUTPUT_EXT = ".md"
NUM_PARTS = 3
OUTPUT_FILES = [
    ROOT_DIR / f"{OUTPUT_PREFIX}-part{i}{OUTPUT_EXT}"
    for i in range(1, NUM_PARTS + 1)
]

# 扫描目标（严格按优先级顺序排列）
TARGET_PATHS = [
    ROOT_DIR / "Hotkey-R.ahk",
    ROOT_DIR / "Z-Config",
    ROOT_DIR / "Z-Lib",
    ROOT_DIR / "Z-Modules"
]

# 允许纳入打包的代码与文本扩展名
ALLOWED_EXTENSIONS = {
    ".ahk", ".json", ".py", ".bat", ".cmd", ".vbs", ".ps1", ".ini", ".txt"
}

# 自动忽略的目录名（匹配任意层级文件夹与子文件夹，不区分大小写）
EXCLUDED_DIRS = {
    "__pycache__"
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
# 2. Windows 原生多文件对象剪贴板引擎 (PowerShell STA .NET 驱动)
# ==============================================================================
def copy_files_to_clipboard(file_paths: list[Path], retries: int = 3) -> bool:
    """
    通过 Windows 内置 PowerShell 调用 .NET WinForms 原生 Clipboard 引擎。
    将多个文件作为标准文件对象列表 (CF_HDROP 及 DropEffect 标识) 注入剪贴板。
    完全等同于在资源管理器中同时选中多个文件按 Ctrl + C。
    """
    valid_paths = [p.resolve() for p in file_paths if p.exists()]
    if not valid_paths:
        return False

    add_lines = []
    for p in valid_paths:
        escaped = str(p).replace("'", "''")
        add_lines.append(f"[void]$files.Add('{escaped}');")

    expected_count = len(valid_paths)
    ps_cmd = (
        "Add-Type -AssemblyName System.Windows.Forms; "
        "$files = New-Object System.Collections.Specialized.StringCollection; "
        + " ".join(add_lines)
        + " [System.Windows.Forms.Clipboard]::SetFileDropList($files); "
        + "if ([System.Windows.Forms.Clipboard]::ContainsFileDropList() "
        + f"-and ([System.Windows.Forms.Clipboard]::GetFileDropList().Count -eq {expected_count})) "
        + "{ exit 0 } else { exit 1 }"
    )

    creation_flags = 0x08000000 if sys.platform == "win32" else 0
    last_err = ""

    for attempt in range(1, retries + 1):
        try:
            proc = subprocess.run(
                ["powershell", "-NoProfile", "-Sta", "-Command", ps_cmd],
                capture_output=True,
                text=True,
                errors="replace",
                creationflags=creation_flags
            )
            if proc.returncode == 0:
                return True
            last_err = (proc.stderr or proc.stdout).strip()
        except Exception as e:
            last_err = str(e)

        if attempt < retries:
            time.sleep(0.2)

    if last_err:
        print(f"[!] 剪贴板调用异常详情: {last_err}")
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
def collect_code_files(targets, allowed_exts, excluded_dirs=None, base_dir=None):
    file_list = []
    seen_paths = set()
    excluded_lower = {d.lower() for d in (excluded_dirs or set())}

    for target in targets:
        if not target.exists():
            print(f"[!] 警告：路径未找到，已跳过 -> {target}")
            continue

        # 仅检查相对于项目根目录的路径段（若不在根目录下则检查完整路径段）
        if base_dir is not None:
            try:
                check_parts = target.relative_to(base_dir).parts
            except ValueError:
                check_parts = target.parts
        else:
            check_parts = target.parts

        if any(part.lower() in excluded_lower for part in check_parts):
            print(f"[!] 提示：路径位于忽略目录内，已跳过 -> {target}")
            continue

        if target.is_file():
            if target.suffix.lower() in allowed_exts and target not in seen_paths:
                file_list.append(target)
                seen_paths.add(target)
        elif target.is_dir():
            for root, dirs, files in os.walk(target):
                # 原地过滤并排序 dirs，阻止 os.walk 递归进入 __pycache__ 等忽略目录
                dirs[:] = [d for d in sorted(dirs) if d.lower() not in excluded_lower]
                for f in sorted(files):
                    fpath = Path(root) / f
                    if fpath.suffix.lower() in allowed_exts and fpath not in seen_paths:
                        file_list.append(fpath)
                        seen_paths.add(fpath)

    return file_list


# ==============================================================================
# 5. 按体积均衡分卷引擎（保持原顺序、不拆断单个源码文件）
# ==============================================================================
def get_code_fence(content: str) -> str:
    """根据内容中最长连续反引号数量动态生成外层代码块围栏，至少 4 个反引号。"""
    matches = re.findall(r"`+", content)
    max_len = max((len(m) for m in matches), default=0)
    return "`" * max(4, max_len + 1)


def render_record_block(r: dict) -> str:
    """渲染单个文件对应的 Markdown 正文块。"""
    lines = [
        f"### {r['idx']:02d}. `{r['rel']}`",
        "",
        f"* **文件名**：`{r['name']}`",
        f"* **相对路径**：`{r['rel']}`",
        f"* **绝对路径**：`{r['path']}`",
        f"* **文件类型**：{r['type_desc']} (`{r['ext']}`)",
        f"* **代码行数**：{r['lines']} 行",
        "",
        f"{r['fence']}{r['lang']}",
        r["content"],
        r["fence"],
        "",
        "---",
        ""
    ]
    return "\n".join(lines)


def split_records_balanced(records: list[dict], num_parts: int) -> list[list[dict]]:
    """
    将文件列表按原始顺序连续切分为 num_parts 份，保证单个源码文件不被截断。
    采用两阶段精确算法：
      1. 二分查找最小可行的最大分卷体积上限 M（避免某一卷过大触发 AI 截断）；
      2. 在每卷不超过 M 的约束下，通过 DP 最小化各卷体积平方和（使各卷尽可能均衡）。
    """
    n = len(records)
    if num_parts <= 1:
        return [records]

    # 文件数少于分卷数时，每卷最多 1 个文件，多余分卷留空占位以保持输出文件数固定
    if n <= num_parts:
        parts = [[r] for r in records]
        parts.extend([[] for _ in range(num_parts - n)])
        return parts

    weights = [r["md_bytes"] for r in records]
    prefix = [0] * (n + 1)
    for i, w in enumerate(weights):
        prefix[i + 1] = prefix[i] + w

    def can_split_with_limit(limit: int) -> bool:
        count = 1
        cur = 0
        for w in weights:
            if cur + w > limit:
                count += 1
                cur = w
                if count > num_parts:
                    return False
            else:
                cur += w
        return True

    # 阶段 1：二分求解全局最小峰值容量 M
    lo, hi = max(weights), sum(weights)
    while lo < hi:
        mid = (lo + hi) // 2
        if can_split_with_limit(mid):
            hi = mid
        else:
            lo = mid + 1
    max_limit = lo

    # 阶段 2：在每卷 <= max_limit 约束下，DP 最小化各卷容量平方和
    INF = 10 ** 30
    dp = [[INF] * (n + 1) for _ in range(num_parts + 1)]
    prev = [[-1] * (n + 1) for _ in range(num_parts + 1)]

    for i in range(1, n + 1):
        if prefix[i] <= max_limit:
            dp[1][i] = prefix[i] * prefix[i]
            prev[1][i] = 0

    for p in range(2, num_parts + 1):
        for i in range(p, n + 1):
            for j in range(p - 1, i):
                if dp[p - 1][j] == INF:
                    continue
                seg = prefix[i] - prefix[j]
                if seg > max_limit:
                    continue
                cand = dp[p - 1][j] + seg * seg
                if cand < dp[p][i]:
                    dp[p][i] = cand
                    prev[p][i] = j

    # 回溯切分边界
    ranges = []
    cur = n
    for p in range(num_parts, 0, -1):
        j = prev[p][cur]
        ranges.append((j, cur))
        cur = j
    ranges.reverse()

    return [records[start:end] for start, end in ranges]


def build_part_markdown(
    part_idx: int,
    parts: list[list[dict]],
    output_files: list[Path],
    now_str: str,
    total_files: int,
    total_lines: int,
    total_size_kb: float
) -> str:
    """生成单个分卷的完整 Markdown 内容（含分卷总览与本卷文件索引）。"""
    part_records = parts[part_idx - 1]
    num_parts = len(parts)
    part_lines = sum(r["lines"] for r in part_records)
    part_raw_kb = round(sum(r["size_bytes"] for r in part_records) / 1024, 2)

    if part_records:
        idx_range = f"{part_records[0]['idx']:02d} ~ {part_records[-1]['idx']:02d}"
    else:
        idx_range = "无"

    md_lines = [
        f"# Hotkey-R Codebase — 第 {part_idx}/{num_parts} 卷 (完整模块化代码归档)",
        "",
        f"> **生成时间**：{now_str}  ",
        f"> **根目录位置**：`{ROOT_DIR}`  ",
        f"> **当前分卷**：`{output_files[part_idx - 1].name}`（序号 **{idx_range}** | **{len(part_records)}** 个文件 | **{part_lines}** 行 | 源码大小 **{part_raw_kb} KB**）  ",
        f"> **全局总计**：共 **{num_parts}** 卷 | **{total_files}** 个模块与脚本 | 总行数：**{total_lines}** 行 | 源码总大小：**{total_size_kb} KB**  ",
        "",
        "---",
        "",
        "## 📦 分卷总览 (Volume Map)",
        "",
        "| 分卷 | 文件名 | 序号范围 | 文件数 | 代码行数 | 源码大小 (KB) |",
        "| :---: | :--- | :---: | :---: | :---: | :---: |"
    ]

    for i, p_recs in enumerate(parts, 1):
        p_lines = sum(r["lines"] for r in p_recs)
        p_kb = round(sum(r["size_bytes"] for r in p_recs) / 1024, 2)
        p_range = f"{p_recs[0]['idx']:02d} ~ {p_recs[-1]['idx']:02d}" if p_recs else "无"
        marker = " **(当前卷)**" if i == part_idx else ""
        md_lines.append(
            f"| {i}/{num_parts} | `{output_files[i - 1].name}`{marker} | {p_range} | {len(p_recs)} | {p_lines} | {p_kb} |"
        )

    md_lines.extend([
        "",
        "---",
        "",
        f"## 📑 本卷模块与文件索引 (Part {part_idx}/{num_parts})",
        ""
    ])

    if part_records:
        md_lines.extend([
            "| 序号 | 文件名 | 相对路径 | 文件类型 | 大小 (KB) | 代码行数 |",
            "| :---: | :--- | :--- | :---: | :---: | :---: |"
        ])
        for r in part_records:
            md_lines.append(
                f"| {r['idx']:02d} | `{r['name']}` | `{r['rel']}` | {r['type_desc']} | {r['size_kb']} | {r['lines']} |"
            )
    else:
        md_lines.append("*本卷无分配文件（代码文件总数少于分卷数）。*")

    md_lines.extend([
        "",
        "---",
        "",
        f"## 💻 本卷代码正文详情 (Part {part_idx}/{num_parts})",
        ""
    ])

    if part_records:
        for r in part_records:
            md_lines.append(r["block_md"])
    else:
        md_lines.append("*无代码正文。*\n")

    return "\n".join(md_lines)


# ==============================================================================
# 6. Markdown 分卷打包写入主流程
# ==============================================================================
def main():
    print("=" * 65)
    print(f"    Hotkey-R 模块化代码库分卷打包器 -> {NUM_PARTS} 个 Markdown 文件")
    print("=" * 65)
    print(f"[*] 项目根目录: {ROOT_DIR}")
    print("[*] 目标输出文件:")
    for out_file in OUTPUT_FILES:
        print(f"    - {out_file}")

    # 1. 强行解除占用并关闭锁定目标文件的进程
    for out_file in OUTPUT_FILES:
        force_close_and_release(out_file)

    # 2. 收集代码文件（自动忽略 __pycache__）
    files = collect_code_files(
        TARGET_PATHS,
        ALLOWED_EXTENSIONS,
        EXCLUDED_DIRS,
        base_dir=ROOT_DIR
    )
    if not files:
        print("[x] 错误：未检索到任何符合条件的代码文件！")
        return

    print(f"[*] 共检索到 {len(files)} 个代码文件，正在读取内容并计算分卷大小...")

    # 3. 解析与缓冲文件内容
    records = []
    total_lines = 0
    total_size_bytes = 0

    for idx, fpath in enumerate(files, 1):
        rel_path = fpath.relative_to(ROOT_DIR)
        ext = fpath.suffix.lower()
        size_bytes = fpath.stat().st_size
        size_kb = round(size_bytes / 1024, 2)
        total_size_bytes += size_bytes

        try:
            content = fpath.read_text(encoding="utf-8")
        except UnicodeDecodeError:
            try:
                content = fpath.read_text(encoding="utf-8-sig")
            except UnicodeDecodeError:
                content = fpath.read_text(encoding="gbk", errors="replace")

        line_count = len(content.splitlines())
        total_lines += line_count

        record = {
            "idx": idx,
            "path": fpath,
            "rel": str(rel_path),
            "name": fpath.name,
            "ext": ext,
            "type_desc": TYPE_DESC_MAP.get(ext, "其他文本代码"),
            "lang": LANG_TAG_MAP.get(ext, "text"),
            "size_bytes": size_bytes,
            "size_kb": size_kb,
            "lines": line_count,
            "content": content,
            "fence": get_code_fence(content)
        }
        record["block_md"] = render_record_block(record)
        record["md_bytes"] = len(record["block_md"].encode("utf-8"))
        records.append(record)

    # 4. 均衡切分为 NUM_PARTS 份并逐卷写入
    parts = split_records_balanced(records, NUM_PARTS)
    now_str = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    total_size_kb = round(total_size_bytes / 1024, 2)

    print("-" * 65)
    for part_idx, (out_file, part_recs) in enumerate(zip(OUTPUT_FILES, parts), 1):
        part_md = build_part_markdown(
            part_idx=part_idx,
            parts=parts,
            output_files=OUTPUT_FILES,
            now_str=now_str,
            total_files=len(records),
            total_lines=total_lines,
            total_size_kb=total_size_kb
        )
        out_file.write_text(part_md, encoding="utf-8")
        md_kb = round(out_file.stat().st_size / 1024, 2)
        idx_info = (
            f"{part_recs[0]['idx']:02d}~{part_recs[-1]['idx']:02d}"
            if part_recs else "无"
        )
        print(
            f"[√] 分卷 {part_idx}/{NUM_PARTS} 已写入: {out_file.name} "
            f"(包含 {len(part_recs)} 个文件 [{idx_info}] | 文档大小 {md_kb} KB)"
        )

    print("=" * 65)
    print(f"[√] 全部 {NUM_PARTS} 个 Markdown 分卷打包完成！")

    # 5. 将生成的 3 个 Markdown 文件对象同时置入系统剪贴板 (CF_HDROP)
    if copy_files_to_clipboard(OUTPUT_FILES):
        print(f"[√] 剪贴板注入成功：已将以下 {len(OUTPUT_FILES)} 个【文件实体】同时存入剪贴板：")
        for out_file in OUTPUT_FILES:
            print(f"    -> {out_file.name}")
        print("    -> 现在可直接在任意文件夹、微信、QQ、支持多文件粘贴的聊天框中按 Ctrl + V 粘贴。")
    else:
        print("[x] 警告：未能将文件列表放入剪贴板，请检查是否有后台剪贴板监听程序锁定了通道。")
    print("=" * 65)


if __name__ == "__main__":
    main()
