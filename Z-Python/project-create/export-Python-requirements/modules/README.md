# Modules Architecture

`export-Python-requirements` 采用模块化架构，入口文件为上级目录的 `requirements_exporter.py`：

- `models.py`：核心数据结构（`PackageEntry`、`EnvDetectResult`、`ScanSummary`）。
- `config.py`：主题色板常量（与 `Z-Modules/window_list_server.py` 一致）、pip 镜像预设、桌面路径探测及持久化配置读写（保存至 `%LOCALAPPDATA%\PythonRequirementsExporter\exporter_config.json`）。
- `env_detector.py`：独立 Python / venv / Conda 环境识别，基于 `importlib.metadata` 提取包清单（含 PEP 610 直链、Git 提交锁定、spaCy 模型与 PyTorch CUDA/ROCm 后缀识别）。
- `source_scanner.py`：源码目录多编码安全转码（支持 `.py` 与 `.pyw`）、内嵌虚拟环境自动跳过及 `pipreqs` 依赖扫描。
- `verifier.py`：多线程并发联网预检（PyPI JSON、PyTorch whl 索引、外部直链 HEAD/Range 探测），自动放宽失效版本并支持随时取消。
- `exporter.py`：生成 `requirements.txt` 与高兼容性 Windows `一键安装全部依赖.bat`（支持可配置国内镜像源）。
- `ui_widgets.py`：PySide6 / PyQt6 / PyQt5 自适应兼容层与自定义依赖行组件 `PackageRowWidget`。
- `ui_panel.py`：无边框双主题（0% 纯白实底 / 1%~95% 暗色毛玻璃半透）交互面板，支持四边缩放、拖拽移动、文件夹拖入、实时过滤、单项勾选/编辑与右键菜单。
