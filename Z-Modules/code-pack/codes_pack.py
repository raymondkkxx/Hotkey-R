# -*- coding: utf-8 -*-
"""
CodeContext 启动入口

用法:
  python codes_pack.py                        # 启动工作台，默认工作区为真实桌面
  python codes_pack.py D:\\MyProject          # 指定 Root 工作区基准目录
  python codes_pack.py --import D:\\MyProject # 指定工作区并立即扫描导入该目录
  python codes_pack.py a.py b.py              # 自动将传入的文件导入列表
"""

from __future__ import annotations

import faulthandler
import sys
import traceback
from pathlib import Path

# 启用 faulthandler，便于在控制台调试时捕获 C 层段错误/访问冲突堆栈
try:
    if sys.stderr is not None and hasattr(sys.stderr, "fileno"):
        faulthandler.enable(file=sys.stderr, all_threads=True)
except Exception:
    pass

# 确保无论从哪个工作目录启动（如 AHK / run.vbs / 快捷方式），模块导入都能正确解析
SCRIPT_DIR = Path(__file__).resolve().parent
if str(SCRIPT_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPT_DIR))


def _show_fatal_error(message: str, title: str = "CodeContext 启动失败") -> None:
    """致命错误时的控制台 + Windows 弹窗提示（run.vbs 静默模式下也可见）"""
    try:
        if sys.stderr is not None:
            print(message, file=sys.stderr, flush=True)
    except Exception:
        pass
    if sys.platform == "win32":
        try:
            import ctypes
            ctypes.windll.user32.MessageBoxW(None, message, title, 0x10)
        except Exception:
            pass


def _log_info(message: str) -> None:
    try:
        if sys.stdout is not None:
            print(message, flush=True)
    except Exception:
        pass


def parse_startup_args(argv: list[str]) -> tuple[Path, list[Path]]:
    """
    解析启动参数:
    - 无参数: project_root=真实桌面, initial_imports=[]
    - 传入文件: 自动把文件加入导入列表，基准目录取首个文件的父目录
    - 传入目录: 设为 project_root；如携带 --import / -i，则一并递归扫描导入
    """
    force_import = False
    raw_paths: list[Path] = []

    for arg in argv[1:]:
        cleaned = str(arg).strip().strip('"\'')
        if not cleaned:
            continue
        if cleaned in ("--import", "-i"):
            force_import = True
            continue
        candidate = Path(cleaned)
        if candidate.exists():
            raw_paths.append(candidate.resolve())

    if not raw_paths:
        from modules.win_utils import get_desktop_path
        return get_desktop_path(), []

    first = raw_paths[0]
    project_root = first if first.is_dir() else first.parent

    if force_import:
        return project_root, raw_paths

    # 未带 --import 时：仅自动导入直接传入的文件，目录作为 Root 工作区（兼容旧版 AHK 参数习惯）
    file_imports = [p for p in raw_paths if p.is_file()]
    return project_root, file_imports


def main() -> None:
    # 1. 加载 Qt 兼容层
    try:
        from modules.qt_compat import QT_BINDING, QApplication, Qt, run_qt_app
    except ImportError as exc:
        top_mod = (getattr(exc, "name", "") or "").split(".")[0]
        if top_mod in ("PySide6", "PyQt6", "PyQt5"):
            _show_fatal_error(
                "缺少 Qt 运行依赖，无法启动 CodeContext。\n\n"
                f"错误详情: {exc}\n\n"
                "请安装以下任意一种 Qt 绑定:\n"
                "  pip install PySide6\n"
                "  (或 PyQt6 / PyQt5)"
            )
        else:
            _show_fatal_error(
                "本地模块导入失败，请检查 modules/ 目录与文件名。\n\n"
                f"当前启动目录: {SCRIPT_DIR}\n"
                f"错误详情: {exc}"
            )
        sys.exit(1)
    except Exception:
        tb = traceback.format_exc()
        _show_fatal_error(
            "加载 Qt 兼容层时发生语法或运行时异常：\n\n"
            f"当前启动目录: {SCRIPT_DIR}\n\n{tb}"
        )
        sys.exit(1)

    # 2. 加载本地模块与主窗口包（捕获全部 Exception，防止 SyntaxError 等被 run.vbs 吞掉）
    try:
        from modules.config import APP_NAME, load_app_config
        from modules.theme import build_app_icon
        from modules.win_utils import is_process_elevated
        from widgets.main_Windows import CodePackMainWindow
    except ImportError as exc:
        _show_fatal_error(
            "本地模块导入失败，请检查 modules/ 与 widgets/main_Windows/ 目录下的文件是否完整且拼写正确。\n\n"
            f"当前启动目录: {SCRIPT_DIR}\n"
            f"错误详情: {exc}"
        )
        sys.exit(1)
    except Exception:
        tb = traceback.format_exc()
        _show_fatal_error(
            "导入本地模块时发生异常（可能是文件截断或语法错误）：\n\n"
            f"当前启动目录: {SCRIPT_DIR}\n\n{tb}"
        )
        sys.exit(1)

    # 3. 创建应用并进入事件循环
    try:
        elevated = is_process_elevated()
        _log_info(f"[INFO] Qt Binding : {QT_BINDING}")
        _log_info(f"[INFO] Elevated   : {elevated}")

        # 仅在 Qt 5 (PyQt5) 下显式开启 High DPI 属性；
        # Qt 6 (PySide6 / PyQt6) 默认已启用 DPI_AWARENESS_CONTEXT_PER_MONITOR_AWARE_V2。
        if QT_BINDING == "PyQt5":
            for attr_name in ("AA_EnableHighDpiScaling", "AA_UseHighDpiPixmaps"):
                attr = getattr(Qt, attr_name, None)
                if attr is not None:
                    QApplication.setAttribute(attr, True)

        app = QApplication(sys.argv)
        app.setApplicationName(APP_NAME)
        app.setWindowIcon(build_app_icon())
        app.setStyle("Fusion")

        project_root, initial_imports = parse_startup_args(sys.argv)
        cfg = load_app_config()

        _log_info(f"[INFO] Root Dir   : {project_root}")
        _log_info(f"[INFO] Drop Mode  : {'WM_DROPFILES (elevated)' if elevated else 'Qt OLE'}")

        window = CodePackMainWindow(
            project_root=project_root,
            initial_imports=initial_imports,
            config=cfg,
        )
        window.show()
        _log_info("[INFO] Main window shown, entering Qt event loop...")
        exit_code = run_qt_app(app)
        _log_info(f"[INFO] Event loop exited with code {exit_code}")
        sys.exit(exit_code)
    except Exception:
        tb = traceback.format_exc()
        _show_fatal_error(
            "CodeContext 运行时发生未捕获异常：\n\n"
            f"{tb}",
            title="CodeContext 运行错误",
        )
        sys.exit(1)


if __name__ == "__main__":
    main()