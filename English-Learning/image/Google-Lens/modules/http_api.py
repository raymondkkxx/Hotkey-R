# -*- coding: utf-8 -*-
"""
Local HTTP Backend Microservice (127.0.0.1:15056).
Handles AHK bridge endpoints: /ping, /show_menu, /capture, /toggle_pause,
/show_pause_mgr, /pause_save_dir, /open_pause_dir,
/compress_clipboard, /lens, /toast, and /hide_toast.
"""

from __future__ import annotations

import os
import json
import threading
import urllib.parse
from pathlib import Path
from http.server import HTTPServer, BaseHTTPRequestHandler

from .config_store import (
    PORT,
    MAX_BYTES,
    log,
    load_pause_lens_upload,
    load_recent_used_pause_dirs,
    record_recent_used_pause_dir,
    resolve_pause_save_dir_info,
)
from .qt_compat import g_bridge, run_on_main_sync
from .win32_browser import launch_lens_new_window_and_paste
from .image_archive import (
    compress_image_if_needed,
    set_clipboard_image_clean,
    compress_clipboard_or_path_on_main,
)

_toggle_pause_handler = None


def register_toggle_pause_handler(handler):
    """Register main-thread callback invoked by /toggle_pause (avoids circular imports)."""
    global _toggle_pause_handler
    _toggle_pause_handler = handler


def _is_truthy(val) -> bool:
    if isinstance(val, bool):
        return val
    return str(val or "").strip().lower() in ("1", "true", "yes", "on")


def _safe_int(val, default: int = 0) -> int:
    try:
        return int(val)
    except Exception:
        return default


class ReusableHTTPServer(HTTPServer):
    allow_reuse_address = True


class LensHttpHandler(BaseHTTPRequestHandler):
    def log_message(self, format, *args):
        pass

    def _send_text(self, status_code: int, body: str):
        data = body.encode("utf-8")
        self.send_response(status_code)
        self.send_header("Content-Type", "text/plain; charset=utf-8")
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)

    def _send_json(self, status_code: int, payload: dict, ensure_ascii: bool = True):
        data = json.dumps(payload, ensure_ascii=ensure_ascii).encode("utf-8")
        self.send_response(status_code)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)

    def _send_html(self, status_code: int, html: str):
        data = html.encode("utf-8")
        self.send_response(status_code)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)

    def _send_ok(self, body: str = "OK"):
        self._send_text(200, body)

    def _handle_toggle_pause(self):
        try:
            handler = _toggle_pause_handler
            new_paused = run_on_main_sync(
                lambda: handler() if callable(handler) else False,
                timeout=3.0,
            )
            self._send_ok(json.dumps({"ok": True, "paused": bool(new_paused)}))
        except Exception as e:
            log(f"/toggle_pause error: {e}")
            self._send_text(500, "ERROR")

    def _build_pause_dir_payload(self, create_if_missing: bool = False, record_used: bool = False) -> dict:
        info = resolve_pause_save_dir_info(create_if_missing=create_if_missing)
        dir_path: Path = info["dir_path"]
        if record_used and dir_path.is_dir():
            record_recent_used_pause_dir(dir_path)
            g_bridge.pause_dir_changed_signal.emit()
        return {
            "ok": True,
            "path": str(dir_path),
            "display_name": info["display_name"],
            "configured_raw": info["configured_raw"],
            "is_default": bool(info["is_default"]),
            "fallback": bool(info["fallback"]),
            "paused": bool(load_pause_lens_upload()),
            "recent_used": load_recent_used_pause_dirs(),
        }

    def _handle_open_pause_dir(self, raw_target: str = ""):
        try:
            target: Path | None = None
            clean_raw = str(raw_target or "").strip()
            if clean_raw:
                cand = Path(clean_raw)
                if cand.is_dir():
                    target = cand
            if target is None:
                info = resolve_pause_save_dir_info(create_if_missing=True)
                target = info["dir_path"]
            record_recent_used_pause_dir(target)
            g_bridge.pause_dir_changed_signal.emit()
            os.startfile(str(target))
            self._send_json(200, {"ok": True, "path": str(target)}, ensure_ascii=True)
        except Exception as e:
            log(f"/open_pause_dir error: {e}")
            self._send_json(500, {"ok": False, "error": str(e)}, ensure_ascii=True)

    def do_GET(self):
        parsed = urllib.parse.urlparse(self.path)
        query = urllib.parse.parse_qs(parsed.query)

        if parsed.path in ("/ping", "/health"):
            self._send_ok("OK")
            return

        if parsed.path == "/show_menu":
            g_bridge.show_menu_signal.emit({})
            self._send_ok("OK")
            return

        if parsed.path == "/show_pause_mgr":
            payload = {}
            if "x" in query or "y" in query:
                payload["x"] = _safe_int((query.get("x") or ["0"])[0], 0)
                payload["y"] = _safe_int((query.get("y") or ["0"])[0], 0)
            g_bridge.show_pause_mgr_signal.emit(payload)
            self._send_ok("OK")
            return

        if parsed.path == "/pause_save_dir":
            try:
                create_flag = _is_truthy((query.get("create") or ["0"])[0])
                record_flag = _is_truthy((query.get("record") or ["0"])[0])
                payload = self._build_pause_dir_payload(
                    create_if_missing=create_flag,
                    record_used=record_flag,
                )
                self._send_json(200, payload, ensure_ascii=True)
            except Exception as e:
                log(f"/pause_save_dir error: {e}")
                self._send_json(500, {"ok": False, "error": str(e)}, ensure_ascii=True)
            return

        if parsed.path == "/open_pause_dir":
            raw_path = (query.get("path") or [""])[0]
            self._handle_open_pause_dir(raw_path)
            return

        if parsed.path in ("/capture", "/screenshot"):
            g_bridge.start_capture_signal.emit()
            self._send_ok("OK")
            return

        if parsed.path == "/toggle_pause":
            self._handle_toggle_pause()
            return

        if parsed.path == "/compress_clipboard":
            max_kb_raw = (query.get("max_kb") or ["1024"])[0]
            try:
                max_kb = max(64, min(10240, int(max_kb_raw)))
            except Exception:
                max_kb = 1024
            max_bytes = max_kb * 1024

            p_list = query.get("path") or query.get("file") or [""]
            target_path = p_list[0] if p_list else ""

            try:
                ok, mode, size_str = run_on_main_sync(
                    lambda: compress_clipboard_or_path_on_main(target_path, max_bytes),
                    timeout=6.0,
                )
                if ok:
                    self._send_ok(f"OK|{mode}|{size_str}")
                    return
            except Exception as e:
                log(f"/compress_clipboard error: {e}")

            self._send_text(404, "NO_IMAGE")
            return

        if parsed.path == "/lens":
            p_list = query.get("path") or query.get("file")
            if p_list:
                img_path = Path(p_list[0])
                if img_path.is_file():
                    upload_target, _ = compress_image_if_needed(img_path, MAX_BYTES)
                    try:
                        run_on_main_sync(
                            lambda: set_clipboard_image_clean(upload_target),
                            timeout=4.0,
                        )
                    except Exception as e:
                        log(f"/lens set_clipboard sync warning: {e}")

                    launch_lens_new_window_and_paste(min_delay_sec=1.05)

                    close_html = (
                        "<!doctype html><html><head><meta charset='utf-8'>"
                        "<title>Google Lens Launched</title></head>"
                        "<body style='font-family:Segoe UI,Microsoft YaHei UI,sans-serif;"
                        "display:flex;align-items:center;justify-content:center;height:100vh;"
                        "margin:0;background:#f8fafc;color:#334155;'>"
                        "<div style='text-align:center;'>"
                        "<div style='font-size:15px;font-weight:600;'>"
                        "已在新的独立 Chrome 窗口中打开 Google Lens"
                        "</div>"
                        "<div style='font-size:12px;color:#64748b;margin-top:6px;'>"
                        "此过渡标签页可直接关闭"
                        "</div></div>"
                        "<script>setTimeout(function(){window.close();},120);</script>"
                        "</body></html>"
                    )
                    self._send_html(200, close_html)
                    return

            self._send_text(404, "NOT_FOUND")
            return

        self._send_text(404, "NOT_FOUND")

    def do_POST(self):
        parsed = urllib.parse.urlparse(self.path)
        content_len = int(self.headers.get("Content-Length", 0))
        post_body = (
            self.rfile.read(content_len).decode("utf-8", errors="ignore")
            if content_len > 0
            else "{}"
        )

        if parsed.path == "/toast":
            try:
                data = json.loads(post_body)
                text = data.get("text", "")
                dur = data.get("duration", 1600)
                t_type = data.get("type", "info")
                if text:
                    g_bridge.show_toast_signal.emit(text, dur, t_type)
            except Exception:
                pass
            self._send_ok("OK")
            return

        if parsed.path == "/hide_toast":
            g_bridge.hide_toast_signal.emit()
            self._send_ok("OK")
            return

        if parsed.path == "/show_menu":
            try:
                data = json.loads(post_body)
                g_bridge.show_menu_signal.emit(data)
            except Exception:
                g_bridge.show_menu_signal.emit({})
            self._send_ok("OK")
            return

        if parsed.path == "/show_pause_mgr":
            try:
                data = json.loads(post_body)
                if not isinstance(data, dict):
                    data = {}
            except Exception:
                data = {}
            g_bridge.show_pause_mgr_signal.emit(data)
            self._send_ok("OK")
            return

        if parsed.path == "/pause_save_dir":
            try:
                data = json.loads(post_body)
                if not isinstance(data, dict):
                    data = {}
            except Exception:
                data = {}
            try:
                payload = self._build_pause_dir_payload(
                    create_if_missing=_is_truthy(data.get("create", False)),
                    record_used=_is_truthy(data.get("record", False)),
                )
                self._send_json(200, payload, ensure_ascii=True)
            except Exception as e:
                log(f"/pause_save_dir POST error: {e}")
                self._send_json(500, {"ok": False, "error": str(e)}, ensure_ascii=True)
            return

        if parsed.path == "/open_pause_dir":
            try:
                data = json.loads(post_body)
                raw_path = data.get("path", "") if isinstance(data, dict) else ""
            except Exception:
                raw_path = ""
            self._handle_open_pause_dir(raw_path)
            return

        if parsed.path in ("/capture", "/screenshot"):
            g_bridge.start_capture_signal.emit()
            self._send_ok("OK")
            return

        if parsed.path == "/toggle_pause":
            self._handle_toggle_pause()
            return

        self._send_text(404, "NOT_FOUND")


def run_http_server():
    try:
        server = ReusableHTTPServer(("127.0.0.1", PORT), LensHttpHandler)
        server.serve_forever()
    except Exception as e:
        log(f"HTTP server error on port {PORT}: {e}")


def start_http_server_thread() -> threading.Thread:
    t = threading.Thread(target=run_http_server, name="LensHttpServer", daemon=True)
    t.start()
    return t