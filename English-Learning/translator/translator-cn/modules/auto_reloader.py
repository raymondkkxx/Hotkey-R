# -*- coding: utf-8 -*-
"""
多文件源码保存语法自检与安全热重载监听器
"""
import os
import sys
from typing import Callable, Iterable, List

from PyQt6.QtCore import QObject, QTimer


class AutoReloader(QObject):
    def __init__(self, watch_paths: Iterable[str], restart_callback: Callable[[], None], interval_ms: int = 350):
        super().__init__()
        self.watch_paths: List[str] = [os.path.abspath(p) for p in watch_paths]
        self.restart_callback = restart_callback
        self.is_reloading = False
        self.mtimes = {
            p: (os.path.getmtime(p) if os.path.exists(p) else 0.0)
            for p in self.watch_paths
        }

        self.timer = QTimer(self)
        self.timer.timeout.connect(self.check_files)
        self.timer.start(interval_ms)

    def check_files(self):
        if self.is_reloading:
            return

        for file_path in self.watch_paths:
            try:
                if not os.path.exists(file_path):
                    continue
                mtime = os.path.getmtime(file_path)
                if mtime > self.mtimes.get(file_path, 0.0):
                    with open(file_path, "r", encoding="utf-8") as f:
                        content = f.read()
                    if not content.strip():
                        continue
                    # 内存预编译语法自检，防止保存残缺代码导致崩溃
                    compile(content, file_path, "exec")

                    self.mtimes[file_path] = mtime
                    self.is_reloading = True
                    sys.stdout.write(f"🔄 检测到模块修改 ({os.path.basename(file_path)})，正在安全重启...\n")
                    self.restart_callback()
                    return
            except Exception:
                pass