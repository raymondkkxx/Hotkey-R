# -*- coding: utf-8 -*-
"""
Local HTTP Backend Microservice (127.0.0.1:15056).
Handles AHK bridge endpoints: /ping, /show_menu, /capture, /toggle_pause,
/compress_clipboard, /lens, /toast, and /hide_toast.
"""

from __future__ import annotations

import json
import threading
import urllib.parse
from pathlib import Path
from http.server import HTTPServer, BaseHTTPRequestHandler

from .config_store import PORT, MAX_BYTES, log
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

    def do_GET(self):
        parsed = urllib.parse.urlparse(self.path)
        if parsed.path in ("/ping", "/health"):
            self._send_ok("OK")
            return

        if parsed.path == "/show_menu":
            g_bridge.show_menu_signal.emit({})
            self._send_ok("OK")
            return

        if parsed.path in ("/capture", "/screenshot"):
            g_bridge.start_capture_signal.emit()
            self._send_ok("OK")
            return

        if parsed.path == "/toggle_pause":
            self._handle_toggle_pause()
            return

        if parsed.path == "/compress_clipboard":
            query = urllib.parse.parse_qs(parsed.query)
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
            query = urllib.parse.parse_qs(parsed.query)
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