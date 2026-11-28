import os
import sys
from typing import Callable

from PyQt6.QtCore import QObject, QTimer


class AutoReloader(QObject):
    """Watch entry script and module files for syntax-validated hot restarts."""

    def __init__(self, watch_paths: list[str], restart_callback: Callable[[], None], interval_ms: int = 350):
        super().__init__()
        self.watch_paths = watch_paths
        self.restart_callback = restart_callback
        self.is_reloading = False
        self.mtimes: dict[str, float] = {}

        for fpath in self._collect_python_files():
            try:
                self.mtimes[fpath] = os.path.getmtime(fpath)
            except OSError:
                pass

        self.timer = QTimer(self)
        self.timer.timeout.connect(self.check_files)
        self.timer.start(interval_ms)

    def _collect_python_files(self) -> list[str]:
        py_files = []
        for target in self.watch_paths:
            if os.path.isfile(target) and target.endswith(".py"):
                py_files.append(os.path.abspath(target))
            elif os.path.isdir(target):
                for root, _, files in os.walk(target):
                    for name in files:
                        if name.endswith(".py"):
                            py_files.append(os.path.abspath(os.path.join(root, name)))
        return py_files

    def check_files(self):
        if self.is_reloading:
            return

        for fpath in self._collect_python_files():
            try:
                mtime = os.path.getmtime(fpath)
                prev_mtime = self.mtimes.get(fpath)

                if prev_mtime is None:
                    self.mtimes[fpath] = mtime
                    continue

                if mtime > prev_mtime:
                    with open(fpath, "r", encoding="utf-8") as f:
                        content = f.read()
                    if not content.strip():
                        continue
                    compile(content, fpath, "exec")

                    self.mtimes[fpath] = mtime
                    self.is_reloading = True
                    sys.stdout.write(f"🔄 Code modification detected ({os.path.basename(fpath)}). Safe restart triggered...\n")
                    self.restart_callback()
                    return
            except Exception:
                pass