# -*- coding: utf-8 -*-
"""
AI 划词/输入替换翻译后端服务主入口 (Modular Edition)
默认监听: 127.0.0.1:15051
"""
import os
import re
import sys
import time
import signal
import logging
import subprocess
from pathlib import Path

import requests
from flask import Flask, request, jsonify, Response

from modules import (
    tr,
    WindowsPlatform,
    PathResolver,
    ConfigManager,
    PresetManager,
    DeepSeekTranslateEngine,
    SettingsDialog,
    SystemTrayService,
    MultiFileWatcher,
    ServerThread,
)

# 强制标准输出采用 UTF-8 编码，杜绝 Windows 终端中文乱码
if sys.stdout and hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")

BASE_DIR = PathResolver.get_service_dir()
LOG_FILE = BASE_DIR / "backend.log"

logging.basicConfig(
    filename=str(LOG_FILE),
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s",
    encoding="utf-8",
)


class ReplaceTranslateApp:
    """划词与输入框翻译后台服务主控装配类"""

    PORT = 15051
    MUTEX_NAME = "Local\\DeepSeek_Translate_Service_Mutex"

    def __init__(self):
        WindowsPlatform.init_dpi_awareness()

        self.script_path = Path(__file__).resolve()
        self.base_dir = self.script_path.parent
        self.config_dir = PathResolver.get_config_dir()
        self.config_path = self.config_dir / "config.json"
        self.secrets_path = self.config_dir / "secrets.json"
        self.example_config_path = self.config_dir / "config.example.json"
        self.example_secrets_path = self.config_dir / "secrets.example.json"
        self.presets_path = self.config_dir / "presets.json"

        # 1. 初始化配置与预设管理器
        self.config_mgr = ConfigManager(
            config_path=str(self.config_path),
            secrets_path=str(self.secrets_path),
            example_path=str(self.example_config_path),
            secrets_example_path=str(self.example_secrets_path),
        )
        self.preset_mgr = PresetManager(presets_path=str(self.presets_path))

        # 2. 单实例内核互斥锁检测（若已运行则发送热重载信号后退出）
        if not WindowsPlatform.acquire_single_instance_mutex(self.MUTEX_NAME):
            self._handle_existing_instance_and_exit()

        # 3. 初始化翻译引擎与 Web 服务
        self.engine = DeepSeekTranslateEngine(self.config_mgr)
        self.app = Flask(__name__)
        self._setup_routes()

        # 4. 启动本地 HTTP 监听线程
        try:
            self.server_thread = ServerThread(self.app, "127.0.0.1", self.PORT)
            self.server_thread.start()
        except OSError as err:
            lang = self.config_mgr.lang
            WindowsPlatform.show_message_box(
                tr("port_occupied_title", lang),
                tr("port_occupied_msg", lang, port=self.PORT, err=err),
            )
            WindowsPlatform.release_mutex()
            sys.exit(1)

        # 5. 初始化系统托盘与多文件源码热重载监听
        self.tray = SystemTrayService(
            port=self.PORT,
            config_mgr=self.config_mgr,
            on_open_settings_cb=self.open_settings,
            on_reload_config_cb=self.reload_config,
            on_restart_service_cb=self.restart_self,
            on_switch_lang_cb=self.toggle_language,
            on_exit_cb=self.shutdown,
        )

        watch_targets = [self.script_path]
        modules_dir = self.base_dir / "modules"
        if modules_dir.is_dir():
            watch_targets.extend(sorted(modules_dir.glob("*.py")))

        self.watcher = MultiFileWatcher(watch_targets, self.restart_self)

    def _handle_existing_instance_and_exit(self):
        reloaded = False
        try:
            resp = requests.post(f"http://127.0.0.1:{self.PORT}/reload", timeout=1.5)
            if resp.status_code == 200:
                reloaded = True
        except Exception:
            pass

        if not reloaded:
            lang = self.config_mgr.lang
            WindowsPlatform.show_ahk_bubble(
                tr("bubble_already_running", lang, port=self.PORT)
            )
        sys.exit(0)

    @staticmethod
    def _extract_text_payload(req) -> str:
        try:
            data = req.get_json(force=False, silent=True)
            if isinstance(data, dict) and "text" in data:
                return str(data["text"])
        except Exception:
            pass

        if req.form and "text" in req.form:
            return str(req.form.get("text", ""))

        raw_bytes = req.get_data()
        if not raw_bytes:
            return ""

        raw_str = ""
        for encoding in ("utf-8", "gbk", "utf-16"):
            try:
                raw_str = raw_bytes.decode(encoding).strip()
                break
            except UnicodeDecodeError:
                continue
        else:
            raw_str = raw_bytes.decode("utf-8", errors="ignore").strip()

        if raw_str.startswith("{") and '"text"' in raw_str:
            match = re.search(r'"text"\s*:\s*"(.*?)"(?:\s*[,}])', raw_str, re.DOTALL)
            if match:
                return match.group(1).replace(r'\"', '"').replace(r"\n", "\n")

        return raw_str

    def _setup_routes(self):
        @self.app.after_request
        def add_cors(resp):
            resp.headers["Access-Control-Allow-Origin"] = "*"
            resp.headers["Access-Control-Allow-Headers"] = "Content-Type, Authorization"
            resp.headers["Access-Control-Allow-Methods"] = "GET, POST, OPTIONS"
            return resp

        @self.app.route("/translate", methods=["POST", "OPTIONS"])
        def translate_route():
            if request.method == "OPTIONS":
                return Response(status=200)

            lang = self.config_mgr.lang
            try:
                raw_text = self._extract_text_payload(request)
                if not raw_text.strip():
                    return jsonify({"error": tr("err_empty_payload", lang), "status": "error"}), 400

                result = self.engine.translate(raw_text)
                return jsonify({"result": result, "status": "success"})

            except ValueError as val_err:
                logging.error(f"配置错误: {val_err}")
                return jsonify({"error": str(val_err), "status": "error"}), 400
            except ConnectionError as conn_err:
                logging.error(f"网络连接异常: {conn_err}")
                return jsonify({"error": str(conn_err), "status": "error"}), 502
            except Exception as exc:
                logging.error(f"翻译执行异常: {exc}")
                return jsonify({"error": str(exc), "status": "error"}), 500

        @self.app.route("/reload", methods=["GET", "POST"])
        def reload_route():
            success = self.config_mgr.reload_if_changed(force=True)
            self.tray.refresh_menu()
            WindowsPlatform.show_ahk_bubble(
                tr("bubble_reloaded_ext", self.config_mgr.lang)
            )
            return jsonify({"status": "ok", "reloaded": success})

        @self.app.route("/ping", methods=["GET"])
        def ping_route():
            return jsonify({
                "status": "running",
                "service": "replace",
                "port": self.PORT,
                "model": self.config_mgr.get("model_translate", "deepseek-chat"),
                "lang": self.config_mgr.lang,
            })

    def open_settings(self):
        SettingsDialog.open_dialog(
            config_mgr=self.config_mgr,
            preset_mgr=self.preset_mgr,
            port=self.PORT,
            on_saved_cb=self.tray.refresh_menu,
        )

    def reload_config(self):
        success = self.config_mgr.reload_if_changed(force=True)
        lang = self.config_mgr.lang
        if success:
            self.tray.refresh_menu()
            WindowsPlatform.show_ahk_bubble(tr("bubble_reloaded", lang))
        else:
            WindowsPlatform.show_ahk_bubble(tr("bubble_reload_fail", lang))

    def toggle_language(self):
        new_lang = "en_US" if self.config_mgr.lang == "zh_CN" else "zh_CN"
        self.config_mgr.save_settings(new_ui_lang=new_lang)
        self.tray.refresh_menu()
        WindowsPlatform.show_ahk_bubble(tr("bubble_saved", new_lang))

    def restart_self(self):
        WindowsPlatform.show_ahk_bubble(
            tr("bubble_restarting", self.config_mgr.lang)
        )
        self.tray.stop()
        self.server_thread.shutdown()
        WindowsPlatform.release_mutex()
        time.sleep(0.3)

        python_exe = sys.executable
        args = [python_exe, str(self.script_path)] + sys.argv[1:]
        try:
            creation_flags = 0x08000000 if sys.platform == "win32" else 0
            subprocess.Popen(args, cwd=str(self.base_dir), creationflags=creation_flags)
        except Exception:
            os.execl(python_exe, python_exe, f'"{self.script_path}"', *sys.argv[1:])

        os._exit(0)

    def shutdown(self):
        self.tray.stop()
        self.server_thread.shutdown()
        WindowsPlatform.release_mutex()
        os._exit(0)

    def start(self):
        werkzeug_log = logging.getLogger("werkzeug")
        werkzeug_log.setLevel(logging.ERROR)

        signal.signal(signal.SIGINT, lambda s, f: self.shutdown())
        signal.signal(signal.SIGTERM, lambda s, f: self.shutdown())

        self.watcher.start()
        print(f"[OK] Replace Translate Service running on 127.0.0.1:{self.PORT}")

        try:
            self.tray.run()
        except KeyboardInterrupt:
            self.shutdown()


if __name__ == "__main__":
    app = ReplaceTranslateApp()
    app.start()