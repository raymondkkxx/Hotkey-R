# -*- coding: utf-8 -*-
"""
Ultra-lightweight resident clipboard-image-to-PNG service for Hotkey-R.
Path: Z-Modules/paste-image/paste_image_server.py
Port: 127.0.0.1:15062
Architecture:
  - Modular core lives in Z-Modules/paste-image/modules/
  - Pure stdlib + ctypes at idle (0% idle CPU, minimal RAM)
  - Both left-click (/paste) and right-click (/save_as) open native File Explorer
  - Default filename: 000-YYYYMMDD (continuous across dates, live-updated on folder switch)
"""

from __future__ import annotations

import atexit
import ctypes
from ctypes import wintypes
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
import json
import os
from pathlib import Path
import queue
import sys
import threading

SCRIPT_DIR = Path(__file__).resolve().parent
if str(SCRIPT_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPT_DIR))

from modules import (
    MAX_BODY_BYTES,
    MUTEX_NAME,
    PID_FILE,
    PORT,
    atomic_write_bytes,
    focus_owner_popup,
    load_config,
    make_default_stem,
    make_unique_path,
    notify_shell_created,
    notify_shell_dir_updated,
    read_clipboard_payload,
    resolve_valid_target_dir,
    save_config_key,
    save_image_file_as_png,
    send_toast,
    show_native_pick_folder_dialog,
    show_native_save_png_dialog,
    trim_working_set,
)

kernel32 = ctypes.WinDLL("kernel32", use_last_error=True)
user32 = ctypes.WinDLL("user32", use_last_error=True)

kernel32.CreateMutexW.argtypes = [wintypes.LPVOID, wintypes.BOOL, wintypes.LPCWSTR]
kernel32.CreateMutexW.restype = wintypes.HANDLE
kernel32.CloseHandle.argtypes = [wintypes.HANDLE]
kernel32.CloseHandle.restype = wintypes.BOOL

_g_mutex = None
_g_task_queue: queue.Queue = queue.Queue()
_g_busy_lock = threading.Lock()
_g_is_busy = False
_g_active_owner_hwnd = 0
_g_httpd: ThreadingHTTPServer | None = None


def _enable_dpi_awareness() -> None:
    try:
        shcore = ctypes.WinDLL("shcore", use_last_error=True)
        shcore.SetProcessDpiAwareness(2)
    except Exception:
        try:
            user32.SetProcessDPIAware()
        except Exception:
            pass


def _acquire_single_instance() -> bool:
    global _g_mutex
    handle = kernel32.CreateMutexW(None, True, MUTEX_NAME)
    if not handle:
        return True
    if ctypes.get_last_error() == 183:
        kernel32.CloseHandle(handle)
        return False
    _g_mutex = handle
    try:
        PID_FILE.write_text(str(os.getpid()), encoding="utf-8")
    except OSError:
        pass
    return True


def _cleanup_instance() -> None:
    global _g_mutex
    try:
        if PID_FILE.is_file() and PID_FILE.read_text(encoding="utf-8").strip() == str(os.getpid()):
            PID_FILE.unlink()
    except OSError:
        pass
    if _g_mutex:
        handle = _g_mutex
        _g_mutex = None
        try:
            kernel32.CloseHandle(handle)
        except Exception:
            pass


atexit.register(_cleanup_instance)


def _set_active_owner_hwnd(hwnd: int) -> None:
    global _g_active_owner_hwnd
    _g_active_owner_hwnd = int(hwnd or 0)


def _focus_existing_dialog() -> None:
    if _g_active_owner_hwnd:
        focus_owner_popup(_g_active_owner_hwnd)


def _set_busy(flag: bool) -> None:
    global _g_is_busy
    with _g_busy_lock:
        _g_is_busy = flag


def _try_acquire_busy() -> bool:
    global _g_is_busy
    with _g_busy_lock:
        if _g_is_busy:
            return False
        _g_is_busy = True
        return True


def _resolve_initial_dir(raw_target_dir: str, cfg: dict, mode: str) -> Path:
    if mode == "right":
        last_dir_raw = str(cfg.get("last_save_dir", "") or "").strip()
        if last_dir_raw:
            p = Path(last_dir_raw)
            try:
                if p.is_dir():
                    return p
            except OSError:
                pass
    target_dir, _used_desktop = resolve_valid_target_dir(raw_target_dir)
    return target_dir


def _build_default_stem(target_dir: Path, cfg: dict, extra_reserved: set[str] | None = None) -> str:
    return make_default_stem(
        target_dir=target_dir,
        date_format=cfg["name_date_format"],
        seq_digits=cfg["seq_digits"],
        seq_start=cfg["seq_start"],
        reset_daily=cfg["seq_reset_daily"],
        extra_reserved=extra_reserved,
    )


def _handle_explorer_save(raw_target_dir: str, ax: int, ay: int, mode: str = "left") -> None:
    cfg = load_config()
    init_dir = _resolve_initial_dir(raw_target_dir, cfg, mode)
    payload = read_clipboard_payload(
        compress_level=cfg["png_compress_level"],
        raw_png_passthrough=cfg["raw_png_passthrough"],
    )
    kind = payload["kind"]

    if kind == "empty":
        send_toast(payload["reason"], 1800, "error")
        return

    name_factory = lambda folder: _build_default_stem(folder, cfg)

    if kind == "files":
        src_paths: list[Path] = payload["paths"]
        if len(src_paths) == 1:
            src = src_paths[0]
            use_seq = bool(cfg["rename_copied_files"])
            default_stem = name_factory(init_dir) if use_seq else src.stem
            dest = show_native_save_png_dialog(
                initial_dir=init_dir,
                default_filename=default_stem,
                anchor_x=ax,
                anchor_y=ay,
                title="保存无损 PNG 图片",
                on_owner_created=_set_active_owner_hwnd,
                name_factory=name_factory if use_seq else None,
            )
            if dest is None:
                return
            try:
                wrote, note = save_image_file_as_png(
                    src,
                    dest,
                    compress_level=cfg["png_compress_level"],
                    raw_png_passthrough=cfg["raw_png_passthrough"],
                )
                save_config_key("last_save_dir", str(dest.parent))
                send_toast(note if not wrote else f"已保存到 [{dest.parent.name}]: {dest.name}", 1800, "info")
            except Exception as exc:
                send_toast(f"保存失败: {exc}", 2400, "error")
            return

        # Multiple image files -> open native Windows File Explorer folder picker
        chosen_dir = show_native_pick_folder_dialog(
            initial_dir=init_dir,
            title=f"选择保存 {len(src_paths)} 张 PNG 的目标文件夹",
            anchor_x=ax,
            anchor_y=ay,
            on_owner_created=_set_active_owner_hwnd,
        )
        if chosen_dir is None:
            return

        saved = 0
        errors = []
        reserved_stems: set[str] = set()
        for src in src_paths:
            try:
                if cfg["rename_copied_files"]:
                    stem = _build_default_stem(chosen_dir, cfg, extra_reserved=reserved_stems)
                    reserved_stems.add(stem)
                else:
                    stem = src.stem
                dest = make_unique_path(chosen_dir, stem, ".png")
                wrote, _ = save_image_file_as_png(
                    src,
                    dest,
                    compress_level=cfg["png_compress_level"],
                    raw_png_passthrough=cfg["raw_png_passthrough"],
                )
                if wrote:
                    saved += 1
            except Exception as exc:
                errors.append(str(exc))

        if saved > 1:
            notify_shell_dir_updated(chosen_dir)
        save_config_key("last_save_dir", str(chosen_dir))
        msg = f"已保存 {saved} 张 PNG 到 [{chosen_dir.name}]"
        if errors:
            msg += f"（失败 {len(errors)} 张）"
        send_toast(msg, 2200, "info" if not errors else "error")
        return

    # kind == "image" (clipboard raw PNG/DIB/bitmap) -> native Windows File Explorer Save As dialog
    default_stem = name_factory(init_dir)
    meta_parts = []
    if payload["width"] > 0 and payload["height"] > 0:
        meta_parts.append(f"{payload['width']}x{payload['height']}")
    if payload["source_fmt"]:
        meta_parts.append(payload["source_fmt"])
    title = f"保存无损 PNG 图片 ({' · '.join(meta_parts)})" if meta_parts else "保存无损 PNG 图片"

    dest = show_native_save_png_dialog(
        initial_dir=init_dir,
        default_filename=default_stem,
        anchor_x=ax,
        anchor_y=ay,
        title=title,
        on_owner_created=_set_active_owner_hwnd,
        name_factory=name_factory,
    )
    if dest is None:
        return

    try:
        atomic_write_bytes(dest, payload["png_bytes"])
        notify_shell_created(dest)
        save_config_key("last_save_dir", str(dest.parent))
        send_toast(f"已保存无损 PNG 到 [{dest.parent.name}]: {dest.name}", 1800, "info")
    except Exception as exc:
        send_toast(f"保存失败: {exc}", 2400, "error")


class ReusableThreadingHTTPServer(ThreadingHTTPServer):
    allow_reuse_address = True
    daemon_threads = True


class RequestHandler(BaseHTTPRequestHandler):
    def log_message(self, format, *args):
        pass

    def _send(self, body: str, content_type: str = "text/plain; charset=utf-8", status: int = 200) -> None:
        data = body.encode("utf-8")
        try:
            self.send_response(status)
            self.send_header("Content-Type", content_type)
            self.send_header("Content-Length", str(len(data)))
            self.end_headers()
            self.wfile.write(data)
        except OSError:
            pass

    def _read_json(self) -> dict:
        try:
            length = min(MAX_BODY_BYTES, max(0, int(self.headers.get("Content-Length", 0))))
        except ValueError:
            length = 0
        raw = self.rfile.read(length).decode("utf-8", errors="ignore") if length > 0 else "{}"
        try:
            obj = json.loads(raw)
            return obj if isinstance(obj, dict) else {}
        except Exception:
            return {}

    def do_GET(self):
        if self.path.startswith("/ping"):
            body = json.dumps({"status": "OK", "pid": os.getpid()})
            self._send(body, "application/json; charset=utf-8")
        else:
            self._send("READY")

    def do_POST(self):
        if self.path == "/shutdown":
            self._send("OK")
            _g_task_queue.put({"action": "shutdown"})
            return

        if self.path in ("/paste", "/save_as"):
            payload = self._read_json()
            if not _try_acquire_busy():
                _focus_existing_dialog()
                send_toast("请先完成当前的资源管理器保存窗口", 1400, "info")
                self._send("BUSY")
                return

            mode = "left" if self.path == "/paste" else "right"
            _g_task_queue.put({
                "action": mode,
                "target_dir": str(payload.get("target_dir", "") or ""),
                "x": int(payload.get("x", 0) or 0),
                "y": int(payload.get("y", 0) or 0),
            })
            self._send("OK")
            return

        self._send("OK")


def _run_http_server() -> None:
    global _g_httpd
    try:
        server = ReusableThreadingHTTPServer(("127.0.0.1", PORT), RequestHandler)
        _g_httpd = server
        server.serve_forever()
    except OSError:
        _g_task_queue.put({"action": "shutdown"})


def main() -> None:
    _enable_dpi_awareness()
    if not _acquire_single_instance():
        sys.exit(0)

    http_thread = threading.Thread(target=_run_http_server, daemon=True)
    http_thread.start()

    if load_config()["auto_trim_working_set"]:
        trim_working_set()

    try:
        while True:
            task = _g_task_queue.get()
            action = task.get("action")
            if action == "shutdown":
                break

            try:
                _handle_explorer_save(task["target_dir"], task["x"], task["y"], mode=action)
            except Exception as exc:
                send_toast(f"粘贴图片异常: {exc}", 2400, "error")
            finally:
                _set_active_owner_hwnd(0)
                _set_busy(False)
                task.clear()
                if load_config()["auto_trim_working_set"]:
                    trim_working_set()
    finally:
        srv = _g_httpd
        if srv is not None:
            try:
                srv.shutdown()
                srv.server_close()
            except Exception:
                pass
        _cleanup_instance()


if __name__ == "__main__":
    main()