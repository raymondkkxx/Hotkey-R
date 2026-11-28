import os
import subprocess
import sys
import time
import urllib.request

from PyQt6.QtCore import QThread, pyqtSignal

ACTIVE_PUSH_THREADS: set["SendToKokoroPlayerThread"] = set()


class SendToKokoroPlayerThread(QThread):
    """Push text silently to standalone Kokoro TTS player without showing its UI panel."""

    success_signal = pyqtSignal()
    error_signal = pyqtSignal(str)

    def __init__(self, text: str, script_path: str, port: int = 54322, silent: bool = True):
        super().__init__()
        self.text = text
        self.script_path = script_path
        self.port = port
        self.silent = silent

        ACTIVE_PUSH_THREADS.add(self)
        self.finished.connect(self._cleanup_ref)

    def _cleanup_ref(self):
        ACTIVE_PUSH_THREADS.discard(self)

    def run(self):
        query_suffix = "?silent=1" if self.silent else ""
        url = f"http://127.0.0.1:{self.port}/tts{query_suffix}"
        data = self.text.encode("utf-8")
        headers = {"Content-Type": "text/plain; charset=utf-8"}
        if self.silent:
            headers["X-Silent"] = "1"
            headers["X-No-Show"] = "1"

        def try_send() -> bool:
            req = urllib.request.Request(url, data=data, headers=headers, method="POST")
            with urllib.request.urlopen(req, timeout=1.0) as resp:
                return resp.status == 200

        try:
            if try_send():
                self.success_signal.emit()
                return
        except Exception:
            pass

        if not os.path.exists(self.script_path):
            self.error_signal.emit(f"Player script not found:\n{self.script_path}")
            return

        try:
            python_exe = sys.executable.replace("python.exe", "pythonw.exe")
            if not os.path.exists(python_exe):
                python_exe = sys.executable

            cmd = [python_exe, self.script_path]
            if self.silent:
                cmd.append("--silent")

            creation_flags = subprocess.CREATE_NO_WINDOW if sys.platform == "win32" else 0
            subprocess.Popen(
                cmd,
                cwd=os.path.dirname(self.script_path),
                creationflags=creation_flags,
            )
        except Exception as e:
            self.error_signal.emit(f"Failed to start player: {e}")
            return

        for _ in range(25):
            time.sleep(0.3)
            try:
                if try_send():
                    self.success_signal.emit()
                    return
            except Exception:
                continue

        self.error_signal.emit("Player launched, but connection timed out.")