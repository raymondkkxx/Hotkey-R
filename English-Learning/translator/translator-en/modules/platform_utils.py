import os
import sys
import time
import ctypes
import subprocess
import urllib.request


class SafeStream:
    """Redirect stdout/stderr safely to file when running detached without a console."""

    def __init__(self, original_stream, log_path: str):
        self.original_stream = original_stream
        self.log_path = log_path

    def write(self, s: str):
        if not s:
            return
        if self.original_stream is not None:
            try:
                self.original_stream.write(s)
                self.original_stream.flush()
                return
            except Exception:
                self.original_stream = None
        try:
            os.makedirs(os.path.dirname(self.log_path), exist_ok=True)
            with open(self.log_path, "a", encoding="utf-8", errors="ignore") as f:
                f.write(s)
        except Exception:
            pass

    def flush(self):
        if self.original_stream is not None:
            try:
                self.original_stream.flush()
            except Exception:
                self.original_stream = None

    def isatty(self) -> bool:
        return False


def get_base_dir() -> str:
    """Return the project root directory (parent of modules/)."""
    return os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def get_config_dir(base_dir: str | None = None) -> str:
    """Return and ensure the configuration directory exists."""
    root = base_dir or get_base_dir()
    config_dir = os.path.join(root, "config")
    os.makedirs(config_dir, exist_ok=True)
    return config_dir


def get_data_dir(base_dir: str | None = None) -> str:
    """Return and ensure the runtime data directory exists."""
    root = base_dir or get_base_dir()
    data_dir = os.path.join(root, "data")
    os.makedirs(data_dir, exist_ok=True)
    return data_dir


def setup_console_streams(log_path: str):
    """Wrap stdout and stderr with SafeStream."""
    sys.stdout = SafeStream(sys.stdout, log_path)
    sys.stderr = SafeStream(sys.stderr, log_path)


def find_icon_path(base_dir: str) -> str:
    """Auto-detect tray icon across standard relative hierarchies."""
    candidates = [
        os.path.abspath(os.path.join(base_dir, "translator-English.png")),
        os.path.abspath(os.path.join(base_dir, "photo", "translator-English.png")),
        os.path.abspath(os.path.join(base_dir, "Z-Resources", "photo", "translator-English.png")),
        os.path.abspath(os.path.join(base_dir, "..", "Z-Resources", "photo", "translator-English.png")),
        os.path.abspath(os.path.join(base_dir, "..", "photo", "translator-English.png")),
        os.path.abspath(os.path.join(base_dir, "..", "..", "Z-Resources", "photo", "translator-English.png")),
        os.path.abspath(os.path.join(base_dir, "..", "..", "..", "Z-Resources", "photo", "translator-English.png")),
        os.path.abspath(os.path.join(base_dir, "..", "..", "..", "photo", "translator-English.png")),
        os.path.abspath(os.path.join(base_dir, "..", "Z-Resources", "photo", "translator.png")),
        os.path.abspath(os.path.join(base_dir, "..", "..", "..", "Z-Resources", "photo", "translator.png")),
    ]
    for path in candidates:
        if os.path.exists(path):
            return path
    return ""


def find_tts_player_script(base_dir: str) -> str:
    """Locate standalone Kokoro TTS player script across known installation paths."""
    candidates = [
        r"C:\ProgramData\Microsoft\Windows\Start Menu\Programs\KokoroTTS\tts_player.py",
        r"C:\Users\raymond\Desktop\Hotkey-R\kokoro_tts\tts_player.py",
        os.path.normpath(os.path.join(base_dir, "..", "kokoro_tts", "tts_player.py")),
        os.path.normpath(os.path.join(base_dir, "..", "..", "kokoro_tts", "tts_player.py")),
        os.path.normpath(os.path.join(base_dir, "..", "..", "..", "kokoro_tts", "tts_player.py")),
    ]
    for path in candidates:
        if os.path.exists(path):
            return path
    return candidates[0]


def open_file_in_os(file_path: str):
    """Create file if missing and open with default system editor."""
    os.makedirs(os.path.dirname(file_path), exist_ok=True)
    if not os.path.exists(file_path):
        with open(file_path, "w", encoding="utf-8"):
            pass
    if sys.platform == "win32":
        os.startfile(file_path)
    elif sys.platform == "darwin":
        subprocess.Popen(["open", file_path])
    else:
        subprocess.Popen(["xdg-open", file_path])


class SingleInstanceMutex:
    """Windows native single-instance mutex manager."""

    def __init__(self, mutex_name: str):
        self.mutex_name = mutex_name
        self.handle = None

    def acquire(self, retries: int = 2, delay: float = 0.2) -> bool:
        if sys.platform != "win32":
            return True

        kernel32 = ctypes.windll.kernel32
        ERROR_ALREADY_EXISTS = 183

        for i in range(retries + 1):
            self.handle = kernel32.CreateMutexW(None, False, self.mutex_name)
            last_error = kernel32.GetLastError()
            if last_error != ERROR_ALREADY_EXISTS:
                return True

            if self.handle:
                kernel32.CloseHandle(self.handle)
                self.handle = None

            if i < retries:
                time.sleep(delay)

        return False

    def release(self):
        if sys.platform == "win32" and self.handle:
            try:
                ctypes.windll.kernel32.CloseHandle(self.handle)
            except Exception:
                pass
            self.handle = None

    @staticmethod
    def notify_existing_instance_and_exit(port: int):
        try:
            req = urllib.request.Request(
                f"http://127.0.0.1:{port}/reload",
                data=b"",
                method="POST",
            )
            with urllib.request.urlopen(req, timeout=1.5):
                pass
        except Exception:
            pass
        sys.exit(0)