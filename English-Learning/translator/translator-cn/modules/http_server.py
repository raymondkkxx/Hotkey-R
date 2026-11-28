# -*- coding: utf-8 -*-
"""
本地 HTTP 监听服务 (127.0.0.1:54321)
支持端点:
  - POST /              : 接收划词文本并触发翻译浮窗
  - POST /save_original : 接收语境原句并高亮关联待记录单词
  - GET/POST /reload    : 触发配置热重载
  - GET /ping           : 健康检查
"""
import threading
from http.server import BaseHTTPRequestHandler, HTTPServer

from PyQt6.QtCore import QThread, pyqtSignal

from .vocab_manager import VocabManager


class RequestHandler(BaseHTTPRequestHandler):
    def do_POST(self):
        content_length = int(self.headers.get("Content-Length", 0))
        raw_data = self.rfile.read(content_length)
        try:
            post_data = raw_data.decode("utf-8")
        except UnicodeDecodeError:
            post_data = raw_data.decode("gbk", errors="ignore")

        if self.path == "/reload":
            self.send_response(200)
            self.send_header("Content-Type", "text/plain; charset=utf-8")
            self.end_headers()
            self.wfile.write(b"RELOADED")
            if hasattr(self.server, "reload_signal"):
                self.server.reload_signal.emit()
            return

        if self.path == "/save_original":
            ok, msg, saved_word, highlighted = self.server.vocab_mgr.save_original_sentence(post_data)
            self.send_response(200)
            self.send_header("Content-Type", "text/plain; charset=utf-8")
            self.end_headers()
            self.wfile.write(msg.encode("utf-8"))
            if ok and hasattr(self.server, "original_saved_signal"):
                self.server.original_saved_signal.emit(saved_word, highlighted)
            return

        self.send_response(200)
        self.end_headers()
        self.wfile.write(b"OK")
        self.server.app_signal.emit(post_data)

    def do_GET(self):
        if self.path == "/reload":
            self.send_response(200)
            self.send_header("Content-Type", "text/plain; charset=utf-8")
            self.end_headers()
            self.wfile.write(b"RELOADED")
            if hasattr(self.server, "reload_signal"):
                self.server.reload_signal.emit()
            return
        if self.path == "/ping":
            self.send_response(200)
            self.end_headers()
            self.wfile.write(b"PONG")
            return
        self.send_response(404)
        self.end_headers()

    def log_message(self, format, *args):
        pass


class ReusableHTTPServer(HTTPServer):
    allow_reuse_address = True


class HttpServerThread(QThread):
    app_signal = pyqtSignal(str)
    original_saved_signal = pyqtSignal(str, str)
    reload_signal = pyqtSignal()

    def __init__(self, vocab_mgr: VocabManager, host: str = "127.0.0.1", port: int = 54321):
        super().__init__()
        self.vocab_mgr = vocab_mgr
        self.host = host
        self.port = port
        self.httpd = None

    def run(self):
        self.httpd = ReusableHTTPServer((self.host, self.port), RequestHandler)
        self.httpd.vocab_mgr = self.vocab_mgr
        self.httpd.app_signal = self.app_signal
        self.httpd.original_saved_signal = self.original_saved_signal
        self.httpd.reload_signal = self.reload_signal
        self.httpd.serve_forever()

    def stop(self):
        if self.httpd:
            try:
                threading.Thread(target=self.httpd.shutdown, daemon=True).start()
                self.httpd.server_close()
            except Exception:
                pass