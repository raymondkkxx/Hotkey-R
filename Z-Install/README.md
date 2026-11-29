# Hotkey-R 全环境引导式部署中心 (`Z-Install`)

本目录包含 `Hotkey-R` 项目在一台新电脑（或裸机）上运行所需的**全部环境引导安装器与依赖清单**，覆盖 **AutoHotkey v2.0+ 全局环境**、**Python 3.11.9 全局环境（自动注入系统 `PATH` 与 `Tkinter`）**、**Python 全量依赖库 (`requirements.txt`)**、**`pywin32` 底层 DLL 自愈**以及 **AI 翻译密钥初始化**。

---

## 📂 极简目录结构

```text
Z-Install/
├── setup.exe                 # 【方式一 · 推荐】AutoIt 经典向导风格原生 GUI 安装程序 (IronMan 图标)
├── setup-cli.bat             # 【方式二】命令行交互式全环境引导安装器 (五合一菜单)
├── requirements.txt          # Python 3.11.9 全量第三方依赖库清单
├── README.md                 # 安装说明文档
├── installers/               # 本地离线安装包缓存目录 (零流量极速部署)
│   ├── ahk-v2.exe            # AutoHotkey v2 官方离线安装包 (~3.7 MB)
│   └── python-3.11.9-amd64.exe # Python 3.11.9 官方离线安装包 (~25.0 MB)
└── src/                      # setup.exe 的 C# 源码、图标、清单与一键重编译脚本
    ├── SetupWizard.cs
    ├── setup.manifest
    ├── ironman.ico
    └── build_setup_exe.bat
```

---

## 🚀 两种引导安装方式（任选其一即可）

### 方式一：双击 [`setup.exe`](./setup.exe)（AutoIt 经典多步图形向导 · 推荐）
- **零前置依赖**：采用项目 `ironman.png` 作为图标，自带 UAC 管理员提权，在未安装 Python / AutoHotkey 的裸机上可直接运行。
- **5 步标准向导流程**：
  1. **Welcome（欢迎页）**：AutoIt 风格左侧深蓝同心圆海报 + IronMan 徽章，右侧向导说明。
  2. **Choose Components（组件选择与环境实时探测页）**：实时显示当前机器的 AHK v2、Python 3.11.9、核心依赖库以及本地离线包缓存状态，支持自由勾选要安装或修复的组件。
  3. **Configuration & API Key（安装源与翻译密钥设置页）**：支持优先调用 `installers/` 本地离线包、切换 PyPI 镜像源（清华源 / 阿里云源 / 官方源），并可填入 DeepSeek API Key 一次性同步到 3 个翻译模块。
  4. **Installing（安装进度与实时控制台页）**：进度条 + 深色流式控制台实时展示每一步安装与 `pywin32` 自愈输出。
  5. **Completing the Setup Wizard（完成与闭环体检页）**：输出 6 项核心生产环境 `[PASS]` 闭环体检报告，并可勾选 **[立即启动 Hotkey-R.ahk 主程序]**。

### 方式二：双击 [`setup-cli.bat`](./setup-cli.bat)（命令行五合一交互向导）
- 启动后提供 5 项清晰菜单：
  - `[1] 全自动一键引导安装`（自动检测缺失项并一气呵成完成部署）
  - `[2] 分步交互确认式安装`（每一步操作前均询问 `[Y/n]`，可自由跳过）
  - `[3] 仅部署 Python 依赖池与 pywin32 自愈`（适用于已装好 Python 的机器单独修复依赖）
  - `[4] 预下载/更新本地离线安装包`（下载 AHK v2 与 Python 3.11.9 到 `installers/`）
  - `[5] 仅运行全环境诊断体检`（只检查当前电脑环境状态，不执行任何安装）
