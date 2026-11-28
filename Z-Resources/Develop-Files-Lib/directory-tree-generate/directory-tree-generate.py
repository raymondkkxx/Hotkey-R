#!/usr/bin/env python3
"""
directory-tree-generate.py

Scans all files and directories in the script's root folder,
generates an ASCII tree structure inside a Markdown document,
overwrites 'directory-tree.markdown', and copies the generated file
(as an actual file object, not plain text) to the system clipboard.
"""

import os
import sys
import time
import platform
import subprocess
from datetime import datetime
from pathlib import Path

# Names to ignore during traversal
IGNORE_NAMES = {
    ".git",
    ".svn",
    ".hg",
    "__pycache__",
    ".DS_Store",
    "Thumbs.db",
    "directory-tree.markdown",  # Prevent self-inclusion
}


def build_ascii_tree(dir_path: Path, prefix: str = "") -> tuple[list[str], int, int]:
    """
    Recursively builds an ASCII directory tree representation.
    Returns:
        (lines, total_dirs_count, total_files_count)
    """
    try:
        entries = sorted(
            [e for e in dir_path.iterdir() if e.name not in IGNORE_NAMES],
            key=lambda p: (not p.is_dir(), p.name.lower()),
        )
    except PermissionError:
        return [f"{prefix}[Access Denied]"], 0, 0

    lines: list[str] = []
    dir_count = 0
    file_count = 0

    for index, entry in enumerate(entries):
        is_last = index == (len(entries) - 1)
        connector = "└── " if is_last else "├── "
        child_prefix = "    " if is_last else "│   "

        if entry.is_dir():
            dir_count += 1
            lines.append(f"{prefix}{connector}{entry.name}/")
            sub_lines, sub_dirs, sub_files = build_ascii_tree(entry, prefix + child_prefix)
            lines.extend(sub_lines)
            dir_count += sub_dirs
            file_count += sub_files
        else:
            file_count += 1
            lines.append(f"{prefix}{connector}{entry.name}")

    return lines, dir_count, file_count


def generate_markdown(root_dir: Path, output_file: Path) -> tuple[int, int]:
    """Generates the Markdown representation and writes it to disk."""
    tree_lines, total_dirs, total_files = build_ascii_tree(root_dir)

    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    root_name = root_dir.name or str(root_dir)

    content = [
        f"# Directory Tree: {root_name}",
        "",
        f"- **Generated At:** {timestamp}",
        f"- **Root Path:** `{root_dir.resolve()}`",
        f"- **Total Directories:** {total_dirs}",
        f"- **Total Files:** {total_files}",
        "",
        "## Structure",
        "",
        "```text",
        f"{root_name}/",
    ]
    content.extend(tree_lines)
    content.extend(["```", ""])

    # Overwrite existing markdown file
    output_file.write_text("\n".join(content), encoding="utf-8")
    return total_dirs, total_files


def copy_file_to_clipboard_windows(file_path: Path) -> tuple[bool, str]:
    """
    Copies a file to the Windows clipboard as a CF_HDROP / FileDrop object.
    Supports Windows File Explorer, WeChat, Slack, Teams, and file dialogs.
    """
    abs_path = str(file_path.resolve())

    # Strategy 1: PowerShell using .NET System.Windows.Forms (Standard on Windows 7/10/11)
    try:
        env = os.environ.copy()
        env["TARGET_FILE_FOR_CLIPBOARD"] = abs_path
        ps_code = (
            "Add-Type -AssemblyName System.Windows.Forms; "
            "$filePath = [System.Environment]::GetEnvironmentVariable('TARGET_FILE_FOR_CLIPBOARD'); "
            "if ([System.IO.File]::Exists($filePath)) { "
            "  $fileList = New-Object System.Collections.Specialized.StringCollection; "
            "  $fileList.Add($filePath); "
            "  [System.Windows.Forms.Clipboard]::SetFileDropList($fileList); "
            "  exit 0; "
            "} else { exit 1 }"
        )
        proc = subprocess.run(
            ["powershell", "-STA", "-NoProfile", "-NonInteractive", "-Command", ps_code],
            env=env,
            capture_output=True,
            text=True,
            timeout=8,
        )
        if proc.returncode == 0:
            return True, "PowerShell (.NET SetFileDropList)"
    except Exception:
        pass

    # Strategy 2: Native Win32 API with full 64-bit argument definitions
    try:
        import ctypes
        from ctypes import wintypes

        CF_HDROP = 15
        GHND = 0x0042  # GMEM_MOVEABLE | GMEM_ZEROINIT

        class DROPFILES(ctypes.Structure):
            _fields_ = [
                ("pFiles", wintypes.DWORD),
                ("pt", wintypes.POINT),
                ("fNC", wintypes.BOOL),
                ("fWide", wintypes.BOOL),
            ]

        kernel32 = ctypes.windll.kernel32
        user32 = ctypes.windll.user32

        # Explicitly configure 64-bit types to prevent handle truncation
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

        # Double null-terminated UTF-16LE string
        encoded_path = (abs_path + "\0\0").encode("utf-16le")
        total_size = ctypes.sizeof(DROPFILES) + len(encoded_path)

        h_global = kernel32.GlobalAlloc(GHND, total_size)
        if not h_global:
            return False, "Win32 GlobalAlloc allocation failed"

        ptr = kernel32.GlobalLock(h_global)
        if not ptr:
            kernel32.GlobalFree(h_global)
            return False, "Win32 GlobalLock failed"

        try:
            dropfiles = DROPFILES()
            dropfiles.pFiles = ctypes.sizeof(DROPFILES)
            dropfiles.pt = wintypes.POINT(0, 0)
            dropfiles.fNC = False
            dropfiles.fWide = True

            ctypes.memmove(ptr, ctypes.byref(dropfiles), ctypes.sizeof(DROPFILES))
            ctypes.memmove(ptr + ctypes.sizeof(DROPFILES), encoded_path, len(encoded_path))
        finally:
            kernel32.GlobalUnlock(h_global)

        # Retry opening clipboard in case another process holds a brief lock
        clipboard_opened = False
        for _ in range(10):
            if user32.OpenClipboard(None):
                clipboard_opened = True
                break
            time.sleep(0.05)

        if not clipboard_opened:
            kernel32.GlobalFree(h_global)
            return False, "Could not open Windows clipboard (locked by another app)"

        try:
            user32.EmptyClipboard()
            if not user32.SetClipboardData(CF_HDROP, h_global):
                kernel32.GlobalFree(h_global)
                return False, "SetClipboardData returned null"
            return True, "Win32 API (CF_HDROP)"
        finally:
            user32.CloseClipboard()

    except Exception as exc:
        return False, f"Win32 API error: {exc}"


def copy_file_to_clipboard_macos(file_path: Path) -> tuple[bool, str]:
    """Copies a file reference to macOS clipboard so Finder recognizes it."""
    abs_path = str(file_path.resolve())

    # Strategy 1: Swift / Cocoa NSPasteboard
    swift_cmd = f"""
    import AppKit
    let pb = NSPasteboard.general
    pb.clearContents()
    let url = NSURL(fileURLWithPath: "{abs_path}")
    pb.writeObjects([url])
    """
    try:
        proc = subprocess.run(["swift", "-e", swift_cmd], capture_output=True, text=True, timeout=5)
        if proc.returncode == 0:
            return True, "macOS Cocoa NSPasteboard (Swift)"
    except Exception:
        pass

    # Strategy 2: AppleScript with 'as alias'
    escaped_path = abs_path.replace("\\", "\\\\").replace('"', '\\"')
    apple_script = f'set the clipboard to (POSIX file "{escaped_path}" as alias)'
    try:
        proc = subprocess.run(["osascript", "-e", apple_script], capture_output=True, text=True, timeout=5)
        if proc.returncode == 0:
            return True, "macOS AppleScript (as alias)"
        return False, f"osascript error: {proc.stderr.strip()}"
    except Exception as exc:
        return False, f"AppleScript error: {exc}"


def copy_file_to_clipboard_linux(file_path: Path) -> tuple[bool, str]:
    """Copies a file reference to Linux clipboard using wl-copy or xclip."""
    uri = file_path.resolve().as_uri()
    gnome_data = f"copy\n{uri}\n".encode("utf-8")
    uri_data = f"{uri}\r\n".encode("utf-8")

    # Wayland: wl-copy
    try:
        proc = subprocess.Popen(["wl-copy", "--type", "x-special/gnome-copied-files"], stdin=subprocess.PIPE)
        proc.communicate(input=gnome_data, timeout=3)
        if proc.returncode == 0:
            return True, "Linux wl-copy (Wayland)"
    except Exception:
        pass

    # X11: xclip (GNOME / KDE)
    try:
        proc = subprocess.Popen(
            ["xclip", "-selection", "clipboard", "-t", "x-special/gnome-copied-files"],
            stdin=subprocess.PIPE,
        )
        proc.communicate(input=gnome_data, timeout=3)
        if proc.returncode == 0:
            return True, "Linux xclip (x-special/gnome-copied-files)"
    except Exception:
        pass

    try:
        proc = subprocess.Popen(
            ["xclip", "-selection", "clipboard", "-t", "text/uri-list"],
            stdin=subprocess.PIPE,
        )
        proc.communicate(input=uri_data, timeout=3)
        if proc.returncode == 0:
            return True, "Linux xclip (text/uri-list)"
    except Exception:
        pass

    return False, "Neither 'wl-copy' nor 'xclip' is available or responding"


def copy_file_to_clipboard(file_path: Path) -> tuple[bool, str]:
    """Dispatches to the correct clipboard handler based on OS."""
    current_os = platform.system()
    if current_os == "Windows":
        return copy_file_to_clipboard_windows(file_path)
    elif current_os == "Darwin":
        return copy_file_to_clipboard_macos(file_path)
    elif current_os == "Linux":
        return copy_file_to_clipboard_linux(file_path)
    else:
        return False, f"Unsupported OS: {current_os}"


def main():
    script_dir = Path(__file__).resolve().parent
    output_filename = "directory-tree.markdown"
    output_file_path = script_dir / output_filename

    print(f"[1/2] Scanning directory: {script_dir}")
    total_dirs, total_files = generate_markdown(script_dir, output_file_path)
    print(f"      -> Generated '{output_filename}' ({total_dirs} directories, {total_files} files).")

    print(f"[2/2] Copying file object '{output_filename}' to clipboard...")
    success, provider_or_reason = copy_file_to_clipboard(output_file_path)

    if success:
        print(f"      [SUCCESS] Copied via: {provider_or_reason}")
        print("      You can now paste the file directly (e.g., in File Explorer, Finder, or chat apps via Ctrl+V / Cmd+V).")
    else:
        print(f"      [FAILED] Reason: {provider_or_reason}")
        sys.exit(1)


if __name__ == "__main__":
    main()