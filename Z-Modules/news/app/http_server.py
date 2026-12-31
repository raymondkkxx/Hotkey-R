# -*- coding: utf-8 -*-
"""
Local HTTP control server (127.0.0.1:15061) and thread-safe Qt signal bridge.
"""

import json
import threading
import urllib.parse
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

from .constants import MAX_HTTP_BODY_BYTES, PORT, log, safe_int
from .qt_compat import QtCore, Signal
from .store import list_categories


class NewsBridge(QtCore.QObject):
    show_signal = Signal(str, int, int)
    setting_signal = Signal(str)
    open_cat_signal = Signal(str)


class ReusableThreadingHTTPServer(ThreadingHTTPServer):
    allow_reuse_address = True
    daemon_threads = True


def _make_request_handler(bridge: NewsBridge):
    class RequestHandler(BaseHTTPRequestHandler):
        def log_message(self, format, *args):
            pass

        def _send_bytes(self, data: bytes, content_type: str, status: int = 200):
            try:
                self.send_response(status)
                self.send_header("Content-Type", content_type)
                self.send_header("Content-Length", str(len(data)))
                self.end_headers()
                self.wfile.write(data)
            except (BrokenPipeError, ConnectionResetError, OSError):
                pass

        def _send_text(self, body: str = "OK", status: int = 200):
            self._send_bytes(body.encode("utf-8"), "text/plain; charset=utf-8", status)

        def _send_json(self, obj, status: int = 200):
            payload = json.dumps(obj, ensure_ascii=False).encode("utf-8")
            self._send_bytes(payload, "application/json; charset=utf-8", status)

        def do_GET(self):
            parsed = urllib.parse.urlparse(self.path)
            qs = urllib.parse.parse_qs(parsed.query)
            cat = (qs.get("category", [""])[0] or "").strip().lower()

            if parsed.path == "/ping":
                self._send_text("OK")
            elif parsed.path == "/categories":
                summary = [
                    {
                        "id": c["id"],
                        "name": c["name"],
                        "icon": c["icon"],
                        "browser": c["browser"],
                        "total": len(c["sites"]),
                        "enabled": sum(1 for s in c["sites"] if s.get("enabled", True)),
                        "error": bool(c.get("_load_error")),
                    }
                    for c in list_categories()
                ]
                self._send_json(summary)
            elif parsed.path == "/show":
                bridge.show_signal.emit(cat, 0, 0)
                self._send_text("OK")
            elif parsed.path in ("/setting", "/control"):
                bridge.setting_signal.emit(cat)
                self._send_text("OK")
            elif parsed.path == "/open":
                bridge.open_cat_signal.emit(cat or "tech")
                self._send_text("OK")
            else:
                self._send_text("READY")

        def do_POST(self):
            parsed = urllib.parse.urlparse(self.path)
            qs = urllib.parse.parse_qs(parsed.query)
            qs_cat = (qs.get("category", [""])[0] or "").strip().lower()

            content_len = min(MAX_HTTP_BODY_BYTES, max(0, safe_int(self.headers.get("Content-Length", 0), 0)))
            raw = self.rfile.read(content_len).decode("utf-8", errors="ignore") if content_len > 0 else "{}"
            try:
                payload = json.loads(raw)
                if not isinstance(payload, dict):
                    payload = {}
            except Exception:
                payload = {}

            cat = str(payload.get("category", "") or qs_cat).strip().lower()
            mx = safe_int(payload.get("x", 0), 0)
            my = safe_int(payload.get("y", 0), 0)

            if parsed.path == "/show":
                bridge.show_signal.emit(cat, mx, my)
                self._send_text("OK")
            elif parsed.path in ("/setting", "/control"):
                bridge.setting_signal.emit(cat)
                self._send_text("OK")
            elif parsed.path == "/open":
                bridge.open_cat_signal.emit(cat or "tech")
                self._send_text("OK")
            else:
                self._send_text("OK")

    return RequestHandler


class LocalHttpController:
    def __init__(self, bridge: NewsBridge, host: str = "127.0.0.1", port: int = PORT):
        self.bridge = bridge
        self.host = host
        self.port = port
        self._server = None
        self._thread = None

    def start(self):
        if self._thread is not None and self._thread.is_alive():
            return
        self._thread = threading.Thread(target=self._serve, daemon=True)
        self._thread.start()

    def _serve(self):
        try:
            handler_cls = _make_request_handler(self.bridge)
            server = ReusableThreadingHTTPServer((self.host, self.port), handler_cls)
            self._server = server
            server.serve_forever()
        except OSError as e:
            log(f"HTTP server failed to bind {self.host}:{self.port}: {e}")

    def stop(self, timeout: float = 1.0):
        srv = self._server
        self._server = None
        if srv is not None:
            def _shut():
                try:
                    srv.shutdown()
                    srv.server_close()
                except Exception:
                    pass

            t = threading.Thread(target=_shut, daemon=True)
            t.start()
            t.join(timeout=timeout)